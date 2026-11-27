#!/usr/bin/env bash
# 构建 → 静态检查 → 复制到 Typora 主题目录。
# 只动三项：claude-docs.css、claude-docs-dark.css、claude-docs/。不碰主题目录里的其他文件。
# 注意：Typora 不会自动重载主题，安装后需要重启 Typora 才能看到变化。
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
THEMES="${TYPORA_THEMES:-$HOME/Library/Application Support/abnerworks.Typora/themes}"

bash "$ROOT/scripts/build.sh"
bash "$ROOT/scripts/check.sh"

[ -d "$THEMES" ] || { echo "找不到 Typora 主题目录：$THEMES" >&2; exit 1; }
cp "$ROOT/dist/claude-docs.css" "$ROOT/dist/claude-docs-dark.css" "$THEMES/"
mkdir -p "$THEMES/claude-docs"
rsync -a --delete "$ROOT/dist/claude-docs/" "$THEMES/claude-docs/"
echo "installed to: $THEMES"
