#!/usr/bin/env bash
# 把 src/ 下的分片拼成两个单文件主题（放在 Typora 主题目录根部）：
#   dist/claude-docs.css       = 字体 + 亮色 token + 分片
#   dist/claude-docs-dark.css  = 字体 + 暗色 token + 分片 + @media print { 亮色 token }
# 不用 @import：Typora 导出 HTML 时会内联 @import，但会丢掉 media 条件。
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SRC="$ROOT/src"
DIST="$ROOT/dist"
# 分片清单在 src/parts.txt（每行一个，check_css.py 也读它）。macOS 自带 bash 3.2 没有 mapfile。
PARTS=()
while IFS= read -r p; do [ -n "$p" ] && PARTS+=("$p"); done < "$SRC/parts.txt"
[ "${#PARTS[@]}" -gt 0 ] || { echo "src/parts.txt 为空" >&2; exit 1; }

mkdir -p "$DIST/claude-docs/fonts"

banner() {
  printf '/* Claude Docs for Typora（%s）\n' "$1"
  printf '   还原 platform.claude.com/docs 的阅读样式。本文件由 scripts/build.sh 生成，请修改 src/ 下的源码。\n'
  printf '   字体：Inter、Source Serif 4、IBM Plex Mono（SIL OFL 1.1，见 claude-docs/fonts/）。 */\n\n'
}

emit_parts() {
  local p
  for p in "${PARTS[@]}"; do
    [ -f "$SRC/$p.css" ] || { echo "缺少分片：$SRC/$p.css" >&2; exit 1; }
    printf '\n'
    cat "$SRC/$p.css"
  done
}

{
  banner "亮色"
  cat "$SRC/00-fonts.css"
  printf '\n'
  cat "$SRC/tokens-light.css"
  emit_parts
} > "$DIST/claude-docs.css"

{
  banner "暗色"
  cat "$SRC/00-fonts.css"
  printf '\n'
  cat "$SRC/tokens-dark.css"
  emit_parts
  printf '\n/* 打印 / 导出 PDF 时切回亮色 token（mermaid 变量除外，见下）*/\n@media print {\n'
  # 去掉 --mermaid-* 和 --claude-print-* 声明：Typora 取导出主题里最后一个 --mermaid-theme，亮色的空串会盖掉 night；
  # 暗色导出的 mermaid 仍按 night 渲染，再由 50-print 的 --claude-print-mermaid-filter 反相成浅底深字。
  grep -vE '^[[:space:]]*--(mermaid-|claude-print-)' "$SRC/tokens-light.css"
  printf '}\n'
} > "$DIST/claude-docs-dark.css"

echo "built: dist/claude-docs.css ($(wc -c < "$DIST/claude-docs.css" | tr -d ' ') B), dist/claude-docs-dark.css ($(wc -c < "$DIST/claude-docs-dark.css" | tr -d ' ') B)"
