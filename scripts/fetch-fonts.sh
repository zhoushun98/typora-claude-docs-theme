#!/usr/bin/env bash
# 下载主题打包用的开源字体（均为 SIL OFL 1.1），输出到 dist/claude-docs/fonts/
#   - Inter：rsms/inter 最新 release 的完整可变字体（含 opsz、wght 轴）
#   - Source Serif 4：Google Fonts CSS2 API 的 latin / latin-ext 子集（可变 opsz、wght）
#   - IBM Plex Mono：Google Fonts CSS2 API 的 400/500/600 正体 + 400 斜体，latin / latin-ext
# 同时写出 fonts.json（各文件的 unicode-range 等元数据），供 tools/gen_fonts_css.py 生成 src/00-fonts.css。
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/dist/claude-docs/fonts"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
mkdir -p "$OUT"

UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
fetch() { curl -fsSL --connect-timeout 8 --max-time 120 -A "$UA" "$@"; }

echo "==> Inter：查询最新 release"
fetch -o "$TMP/inter-release.json" https://api.github.com/repos/rsms/inter/releases/latest
INTER_ZIP_URL="$(uv run --no-project python -I - "$TMP/inter-release.json" <<'PY'
import json, sys
rel = json.load(open(sys.argv[1]))
assets = [a["browser_download_url"] for a in rel.get("assets", []) if a["name"].endswith(".zip")]
if not assets:
    sys.exit("找不到 Inter release zip")
print(assets[0])
PY
)"
echo "    $INTER_ZIP_URL"
fetch -o "$TMP/inter.zip" "$INTER_ZIP_URL"
for name in InterVariable.woff2 InterVariable-Italic.woff2 LICENSE.txt; do
  path="$(unzip -Z1 "$TMP/inter.zip" | grep -E "(^|/)${name}\$" | head -n 1)"
  [ -n "$path" ] || { echo "zip 中找不到 $name" >&2; exit 1; }
  unzip -p "$TMP/inter.zip" "$path" > "$TMP/$name"
done
cp "$TMP/InterVariable.woff2" "$OUT/inter-roman.woff2"
cp "$TMP/InterVariable-Italic.woff2" "$OUT/inter-italic.woff2"
cp "$TMP/LICENSE.txt" "$OUT/OFL-Inter.txt"

echo "==> Google Fonts：Source Serif 4 / IBM Plex Mono"
fetch -o "$TMP/ss4.css" 'https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,200..900;1,8..60,200..900&display=swap'
fetch -o "$TMP/plex.css" 'https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:ital,wght@0,400;0,500;0,600;1,400&display=swap'

# 解析 CSS，挑出 latin / latin-ext 子集，生成下载清单与元数据
uv run --no-project python -I - "$TMP/ss4.css" "$TMP/plex.css" "$TMP/list.tsv" "$ROOT/src/fonts.json" <<'PY'
import json, re, sys
ss4_css, plex_css, list_path, meta_path = sys.argv[1:5]
block_re = re.compile(r"/\*\s*([\w-]+)\s*\*/\s*@font-face\s*\{([^}]*)\}", re.S)
def prop(body, name):
    m = re.search(name + r"\s*:\s*([^;]+);", body)
    return m.group(1).strip() if m else ""
rows, meta = [], {"inter": [
    {"file": "inter-roman.woff2", "style": "normal", "weight": "100 900"},
    {"file": "inter-italic.woff2", "style": "italic", "weight": "100 900"},
]}
for key, path in (("source-serif-4", ss4_css), ("ibm-plex-mono", plex_css)):
    meta[key] = []
    for subset, body in block_re.findall(open(path).read()):
        if subset not in ("latin", "latin-ext"):
            continue
        style = prop(body, "font-style")
        weight = prop(body, "font-weight")
        url = re.search(r"url\(([^)]+)\)", prop(body, "src")).group(1).strip("'\"")
        urange = prop(body, "unicode-range")
        if key == "source-serif-4":
            fname = f"ss4-{style}-{subset}.woff2"
        else:
            fname = f"plexmono-{weight}-{style}-{subset}.woff2"
        rows.append(f"{fname}\t{url}")
        meta[key].append({"file": fname, "style": style, "weight": weight,
                          "subset": subset, "unicode_range": urange})
expect = {"source-serif-4": 4, "ibm-plex-mono": 8}
for k, n in expect.items():
    if len(meta[k]) != n:
        sys.exit(f"{k} 解析到 {len(meta[k])} 个子集文件，预期 {n}")
open(list_path, "w").write("\n".join(rows) + "\n")
json.dump(meta, open(meta_path, "w"), ensure_ascii=False, indent=1)
PY

while IFS=$'\t' read -r fname url; do
  [ -n "$fname" ] || continue
  echo "    $fname"
  fetch -o "$OUT/$fname" "$url"
done < "$TMP/list.tsv"

echo "==> OFL 授权文本"
fetch -o "$OUT/OFL-SourceSerif4.txt" https://raw.githubusercontent.com/google/fonts/main/ofl/sourceserif4/OFL.txt
fetch -o "$OUT/OFL-IBMPlexMono.txt" https://raw.githubusercontent.com/google/fonts/main/ofl/ibmplexmono/OFL.txt

echo "==> 校验"
uv run --no-project --with fonttools --with brotli python -I - "$OUT" "$ROOT/src/fonts.json" <<'PY'
import json, os, sys
from fontTools.ttLib import TTFont
out, meta_path = sys.argv[1:3]
meta = json.load(open(meta_path))
ok = True
def check(cond, msg):
    global ok
    print(("  ok   " if cond else "  FAIL ") + msg)
    ok &= bool(cond)
for fam in ("inter", "source-serif-4"):
    for m in meta[fam]:
        f = TTFont(os.path.join(out, m["file"]))
        axes = {a.axisTag for a in f["fvar"].axes} if "fvar" in f else set()
        check({"wght", "opsz"} <= axes, f"{m['file']} fvar 轴 {sorted(axes)}")
        check(ord("A") in f.getBestCmap(), f"{m['file']} 覆盖 Basic Latin")
for m in meta["ibm-plex-mono"]:
    f = TTFont(os.path.join(out, m["file"]))
    check(f["OS/2"].usWeightClass == int(m["weight"]), f"{m['file']} usWeightClass={f['OS/2'].usWeightClass}")
total = sum(os.path.getsize(os.path.join(out, n)) for n in os.listdir(out) if n.endswith(".woff2"))
print(f"  字体总体积 {total/1024:.0f} KB")
sys.exit(0 if ok else 1)
PY
echo "完成：$OUT"
