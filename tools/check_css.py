"""主题静态检查（由 scripts/check.sh 调用）。

检查项：
  1. 语法：tinycss2 解析 src/*.css 与 dist/*.css，不允许有解析错误。
  2. 分片（src/10…50）不写字面颜色：#hex、rgb()/rgba()/hsl()/hsla()、常见颜色关键字。
  3. .cm-<token> 规则必须限定在 .cm-s-inner 或 .cm-s-typora-default 下。
  4. 编辑区分片（10-base / 20-code / 30-blocks）的选择器必须以 #write 开头（少数根级选择器除外）。
  5. 分片里禁止 font-variation-settings；#write 上禁止 white-space:pre-wrap；#write 的 padding-top 禁止 !important；
     pre.md-fences 禁止 overflow:hidden。
  6. 分片引用的 var(--claude-*) 必须在亮色、暗色 token 中都有定义；两套 token 的变量名必须一致。
  7. fill / border / *-bg 类 token 的取值必须带 alpha（rgba），不透明底面例外。
  8. dist 中每个 @font-face 块都以 "}" 加换行结尾（Typora 导出 HTML 剥离字体声明的正则依赖这一点）。
  9. dist 中每个 url() 都能在主题目录基准下（即 dist/ 下）找到对应文件。

用法：uv run --no-project --with tinycss2 python -I tools/check_css.py
"""

import pathlib
import re
import sys

import tinycss2

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
DIST = ROOT / "dist"
PARTS = (SRC / "parts.txt").read_text(encoding="utf-8").split()  # 与 scripts/build.sh 共用
EDITOR_PARTS = {"10-base", "20-code", "30-blocks"}
# 备用 token：design-spec 里列为备用，当前没有规则读取
RESERVED_TOKENS = {"--claude-success-bg", "--claude-success-text", "--claude-brand"}

# 编辑区分片里允许的、不以 #write 开头的根级选择器
ROOT_SELECTOR_ALLOW = re.compile(
    r"^(html|body|:root|::selection|\.typora-export\b.*|content\b.*|\.md-fences-advanced\b.*|"
    r"\.on-focus-mode\b.*#write\b.*|\.typora-export-content\b.*)$"
)
COLOR_KEYWORDS = (
    "white|black|red|green|blue|gray|grey|yellow|orange|purple|pink|brown|silver|navy|teal|"
    "maroon|olive|lime|aqua|fuchsia|cyan|magenta|lightgray|lightgrey|darkgray|darkgrey|whitesmoke"
)
LITERAL_COLOR = re.compile(
    r"(#[0-9a-fA-F]{3,8}\b|\b(?:rgba?|hsla?|hwb|lab|lch|oklab|oklch)\s*\(|"
    r"(?<![-\w])(?:" + COLOR_KEYWORDS + r")(?![-\w]))"
)
ALPHA_TOKEN = re.compile(
    r"^--claude-(fill-(subtle|hover|selected)|border(-card|-line|-strong)?|"
    r"(accent|warning|danger|success|mark|search-hit)-bg)$"
)

errors = []
warnings = []


def err(msg):
    errors.append(msg)


def strip_comments(text):
    return re.sub(r"/\*.*?\*/", "", text, flags=re.S)


def parse(path):
    text = path.read_text()
    rules = tinycss2.parse_stylesheet(text, skip_comments=True, skip_whitespace=True)
    for r in rules:
        if r.type == "error":
            err(f"{path.name}: 解析错误 {r.message} (line {r.source_line})")
    return text, rules


def iter_qualified(rules, at_prefix=""):
    """遍历普通规则（包括 @media / @supports 内部的）。返回 (selector_text, declarations_text, context)。"""
    for r in rules:
        if r.type == "qualified-rule":
            yield tinycss2.serialize(r.prelude).strip(), tinycss2.serialize(r.content), at_prefix
        elif r.type == "at-rule" and r.content is not None and r.lower_at_keyword in ("media", "supports", "layer"):
            inner = tinycss2.parse_rule_list(r.content, skip_comments=True, skip_whitespace=True)
            for e in inner:
                if e.type == "error":
                    err(f"@{r.lower_at_keyword} 内解析错误 {e.message} (line {e.source_line})")
            yield from iter_qualified(inner, at_prefix + "@" + r.lower_at_keyword + " ")


def split_selectors(sel):
    """按顶层逗号拆分选择器列表（忽略 :is()/:not() 括号内的逗号）。"""
    out, depth, cur = [], 0, ""
    for ch in sel:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if ch == "," and depth == 0:
            out.append(cur.strip())
            cur = ""
        else:
            cur += ch
    if cur.strip():
        out.append(cur.strip())
    return out


def token_defs(path):
    text = strip_comments(path.read_text())
    return dict(re.findall(r"(--[\w-]+)\s*:\s*([^;]+);", text))


def main():
    light = token_defs(SRC / "tokens-light.css")
    dark = token_defs(SRC / "tokens-dark.css")
    for name in sorted(set(light) ^ set(dark)):
        err(f"token 不对称：{name} 只在{'亮色' if name in light else '暗色'}中定义")
    for name, val in list(light.items()) + list(dark.items()):
        if ALPHA_TOKEN.match(name) and not re.match(r"\s*rgba\(", val):
            err(f"token {name} 应写带 alpha 的 rgba() 原值，当前为 {val.strip()}")

    for tok in ("tokens-light", "tokens-dark", "00-fonts"):
        parse(SRC / f"{tok}.css")

    # 反向检查：定义了却没有任何地方用 var() 读取的 --claude-* token（备用色显式豁免）
    used = set()
    for path in [SRC / "tokens-light.css", SRC / "tokens-dark.css"] + [SRC / f"{p}.css" for p in PARTS]:
        if path.exists():
            used.update(re.findall(r"var\(\s*(--claude-[\w-]+)", strip_comments(path.read_text())))
    for name in sorted(n for n in light if n.startswith("--claude-")):
        if name not in used and name not in RESERVED_TOKENS:
            err(f"token {name} 已定义但没有被任何 var() 读取（确属备用请加入 RESERVED_TOKENS）")

    for part in PARTS:
        path = SRC / f"{part}.css"
        if not path.exists():
            err(f"{path.name} 不存在")
            continue
        text, rules = parse(path)
        body = strip_comments(text)

        for m in LITERAL_COLOR.finditer(body):
            line = body[: m.start()].count("\n") + 1
            ctx = body[max(0, m.start() - 40): m.end() + 10].replace("\n", " ")
            err(f"{path.name}:{line} 出现字面颜色 {m.group(0)!r} …{ctx}…")

        for used in sorted(set(re.findall(r"var\(\s*(--claude-[\w-]+)", body))):
            if used not in light or used not in dark:
                err(f"{path.name} 引用了未定义的 token {used}")

        if re.search(r"font-variation-settings", body):
            err(f"{path.name} 使用了 font-variation-settings（字重请直接写 font-weight）")

        for sel, decls, ctx in iter_qualified(rules):
            for s in split_selectors(sel):
                if re.search(r"\.cm-(?!s-)[\w-]", s) and not re.search(r"\.cm-s-(inner|typora-default)\b", s):
                    err(f"{path.name}: .cm-* 未限定作用域：{s}")
                if part in EDITOR_PARTS and "#write" not in s and not ROOT_SELECTOR_ALLOW.match(s):
                    err(f"{path.name}: 编辑区选择器应以 #write 开头：{s}")
                if re.fullmatch(r"#write", s.strip()):
                    if re.search(r"white-space\s*:\s*pre-wrap", decls):
                        err(f"{path.name}: #write 上禁止 white-space:pre-wrap")
                    if re.search(r"padding(-top)?\s*:[^;]*!important", decls):
                        err(f"{path.name}: #write 的 padding 禁止 !important")
                if re.search(r"pre\.md-fences\b", s) and "::" not in s and re.search(r"overflow\s*:\s*hidden", decls):
                    err(f"{path.name}: 代码卡片禁止 overflow:hidden：{s}")

    for name in ("claude-docs.css", "claude-docs-dark.css"):
        path = DIST / name
        if not path.exists():
            err(f"缺少构建产物 {name}，先运行 scripts/build.sh")
            continue
        text, _ = parse(path)
        n_face = len(re.findall(r"@font-face", text))
        n_ok = len(re.findall(r"@font-face\s*\{[^}]+\}\s*\n", text))
        if n_face != n_ok:
            err(f"{name}: {n_face - n_ok} 个 @font-face 块没有以 '}}' + 换行结尾")
        for url in re.findall(r"url\(\s*['\"]?([^'\")]+)['\"]?\s*\)", strip_comments(text)):
            if url.startswith(("data:", "http:", "https:")):
                continue
            if not (DIST / url).is_file():
                err(f"{name}: url({url}) 在主题目录基准下找不到文件")

    for w in warnings:
        print(f"  warn {w}")
    for e in errors:
        print(f"  FAIL {e}")
    if errors:
        print(f"静态检查失败：{len(errors)} 项")
        sys.exit(1)
    print("静态检查通过")


if __name__ == "__main__":
    main()
