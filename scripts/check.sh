#!/usr/bin/env bash
# 静态检查：自定义规则（tools/check_css.py）+ csstree-validator 语法校验。
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"

uv run --no-project --with tinycss2 python -I "$ROOT/tools/check_css.py"

# csstree-validator：按 W3C 语法逐属性校验。它一次只接受一个文件（传两个会把第二个当成子命令，
# 报 "Unknown command" 后什么也不校验），所以逐个运行。allowlist 里是已确认的误报。
# 退出码：0 无问题；1 有问题（输出里有 "    * …" 条目）；其他值或 1 但没有条目，都说明它没跑起来，按失败处理。
command -v npx >/dev/null || { echo "找不到 npx，无法运行 csstree-validator" >&2; exit 1; }
ALLOW='(@page|-webkit-|::highlight|text-wrap|font-synthesis-weight|size-adjust|unicode-range|font-display|overflow-clip-margin|zoom)'
fail=0
for f in dist/claude-docs.css dist/claude-docs-dark.css; do
  rc=0
  out="$(cd "$ROOT" && timeout 90 npx -y csstree-validator@4.0.1 "$f" 2>&1)" || rc=$?
  if grep -q 'Unknown command' <<<"$out"; then
    echo "csstree-validator 调用方式有误：$out" >&2
    exit 1
  fi
  case $rc in
    0) ;;
    1) grep -qE '^[[:space:]]+\*' <<<"$out" || { echo "csstree-validator 异常退出：$out" >&2; exit 1; } ;;
    *) echo "csstree-validator 未能运行（rc=$rc）：$out" >&2; exit 1 ;;
  esac
  bad="$(grep -E '^[[:space:]]+\*' <<<"$out" | grep -vE "$ALLOW" || true)"
  if [ -n "$bad" ]; then
    printf '%s\n' "$out"
    echo "csstree-validator 在 $f 中发现问题（未在 allowlist 中）："
    printf '%s\n' "$bad"
    fail=1
  fi
done
[ "$fail" -eq 0 ] || exit 1
echo "csstree-validator 通过（2 个文件）"
