# Claude Docs for Typora

一套 Typora 主题（亮色 + 暗色），还原 [Claude 开发者文档站](https://platform.claude.com/docs/en/home) 的阅读样式，针对中英混排的技术文档做了调整。

> 非官方项目，与 Anthropic 无关。主题不包含原站的专有字体和图形资源。

- **Claude Docs**（`claude-docs.css`）：白底，正文 `#666`，标题近黑，链接蓝色 `#1757ac`
- **Claude Docs Dark**（`claude-docs-dark.css`）：`#191919` 底，正文 `#9c9c9c`，标题 `#efefef`，链接 `#6aabf1`

与原站一致的要点：
- 正文用无衬线体、标题用衬线体；
- 代码块是 12px 圆角加发丝边框的卡片，顶部有语言标签栏；语法高亮亮色为 GitHub Light，暗色为 VS Code Dark+；
- 表格外框 8px 圆角，表头 5% 灰底，无斑马纹；
- 提示框（`> [!NOTE]` 等）无边框，12px 圆角；
- 侧栏当前文件是圆角灰底，大纲当前项左侧有 2px 指示条。

## 安装

**方式一：脚本（推荐）**

```bash
bash scripts/install.sh   # 构建 → 静态检查 → 复制到 Typora 主题目录
```

**方式二：手动**

把 `dist/` 下的三项复制到 Typora 主题目录（Typora 菜单「偏好设置 → 外观 → 打开主题文件夹」）：

```
claude-docs.css
claude-docs-dark.css
claude-docs/          ← 字体目录，必须和两个 css 放在同一层
```

然后重启 Typora，在「主题」菜单里选择 **Claude Docs** 或 **Claude Docs Dark**。

**跟随系统切换亮暗**：打开「偏好设置 → 外观」，勾选「在深色模式下使用独立的主题」：浅色主题选 Claude Docs，深色主题选 Claude Docs Dark。

> Typora 不会自动重新加载主题文件。重新安装后需要重启 Typora，或者切到别的主题再切回来。

## 字体

站点使用的 Anthropic Sans / Serif / Mono 是专有字体，不能分发。主题打包了外观相近的开源字体（均为 SIL OFL 1.1，授权文本在 `claude-docs/fonts/OFL-*.txt`）：

| 用途 | 原站 | 本主题 |
|---|---|---|
| 正文 | Anthropic Sans | Inter（可变字体） |
| 标题 | Anthropic Serif | Source Serif 4（可变字体） |
| 代码 | Anthropic Mono | IBM Plex Mono |
| 中文 | 苹方（回落） | 苹方 |

字体文件约 1.25 MB。如需重新下载，运行 `bash scripts/fetch-fonts.sh`，然后运行 `uv run --no-project python -I tools/gen_fonts_css.py`。

## 和原站有意不同的地方

| 项 | 原站 | 本主题 | 原因 |
|---|---|---|---|
| 正文行高 | 1.4 | 1.6，块间距按比例放大（`--claude-flow`） | 中文长段落在 1.4 下太挤 |
| 中文加粗 | 与拉丁同为 500（暗色 460） | 苹方 Semibold；拉丁仍按原站 500 / 460 | 苹方 500 和 400 差别太小 |
| 中文 `*强调*` | 保持直立 | 合成斜体 | 否则中文强调没有任何视觉区分 |
| 中文引号 `“”` | 比例宽度 | 全角 | 中文排版习惯。**代价**：英文里的 “quoted” 也会变成全角，英文请尽量用直引号 `"` |
| 提示框标题 | 只有图标 | 图标 + 小号标题（Note / Tip …） | Typora 的结构如此，强行隐藏会在编辑和导出时错位 |
| 暗色代码卡片、表格外框 | 4% 白边框 | 8% 白边框 | 原值在暗色下几乎看不见 |
| 暗色高亮 `==mark==` 和搜索命中 | 正文色 | 亮白文字；高亮里的链接用浅蓝 `#a8cff8` | 原值在黄色底上对比度不足 |
| 暗色代码选区 | `#1d3755` | `#264f78`（VS Code Dark+） | 原值在代码卡片上太弱 |
| 行内代码上下内边距 | 1px | 0 | IBM Plex Mono 的字框比原站字体高，去掉 1px 后底色块高度与原站一致 |
| 代码高亮 | Shiki（语义更细） | CodeMirror 5 | 区分不了控制流关键字和声明关键字、关键字参数等，按最常见语义近似 |

无法还原的部分：多语言代码 tab、复制按钮、Steps / Cards / Tabs 等站点专有组件，以及标题下方的导语样式（Markdown 里没有对应语义）。

复制代码：主题只有 CSS，做不了可点击的按钮。光标放进代码块后用菜单「段落 → 代码工具 → 复制代码块内容」，只复制代码本身；也可以在「系统设置 → 键盘 → 键盘快捷键 → App 快捷键」里给这个菜单项绑一个快捷键（Typora 默认没有）。

## 导出

- **PDF / 打印**：会使用打包字体。注意 Typora 本身不支持用深色主题导出 PDF 或打印（会提示「PDF 导出不支持深色主题」）。建议在「偏好设置 → 导出 → PDF」里把导出主题单独设为 **Claude Docs**，这样即使编辑时用暗色，导出的 PDF 也是本主题的亮色版。暗色主题文件里也带了打印用的亮色配色，作为兜底；其中 mermaid 图仍按暗色渲染，打印时整体反相成浅底深字。
- **HTML**：Typora 导出时会剥离主题里的 `@font-face`，字体回落到系统字体（SF Pro / New York / SF Mono + 苹方）。版式和配色不受影响；暗色主题导出的 HTML 在屏幕上仍是暗色。

## 开发

```
src/                  源码分片（改这里）
  parts.txt           分片清单（build.sh 与 check_css.py 共用）
  00-fonts.css        字体声明（由 tools/gen_fonts_css.py 生成）
  tokens-light.css    亮色变量
  tokens-dark.css     暗色变量（变量名与亮色一一对应）
  10-base.css         版心、正文、标题、列表、引用、链接等
  20-code.css         行内代码、代码卡片、语法高亮
  30-blocks.css       表格、提示框、任务列表、YAML、TOC、数学、mermaid
  40-ui.css           侧栏、搜索、弹层、源码模式、专注模式
  50-print.css        打印与导出
scripts/
  build.sh            拼接成 dist/ 下的两个单文件主题（不用 @import：Typora 导出 HTML 时会丢掉 @import 的 media 条件）
  check.sh            静态检查（规则约束 + csstree-validator）
  install.sh          build → check → 安装
  fetch-fonts.sh      下载字体
tools/                验证工具
  check_css.py        自定义静态检查：字面颜色、作用域、token 对称、字体路径等
  webkit_rulecount.py 用 WebKit 加载主题，找出被引擎静默丢弃的规则和声明
  site_shots.py       截原站参考图（Playwright）
  typora.py           重启 Typora、切换主题、截图（会改 Typora 偏好，见下文回滚）
  typora_keys.applescript  发送视图快捷键（源码模式、专注模式、查找等）
preview/              截图用样例文档
docs/design-spec.md   设计规格（数值依据）与研究记录
```

约定：
- 分片里不写字面颜色，全部引用 `tokens-*.css` 中的变量；
- 正文规则以 `#write` 开头，`.cm-*` 规则限定在 `.cm-s-inner` 或 `.cm-s-typora-default` 下；
- 字号用 rem，Typora 的「自定义字号」才能整体缩放；
- 不用 `font-variation-settings` 控制字重：WebKit 里苹方是连续字重，会被一起改掉。

## 回滚

1. 在「主题」菜单里切回原来的主题，例如 Github / Night。也可以在 Typora 退出后运行：
   ```bash
   defaults write abnerworks.Typora theme -string "Github"
   defaults write abnerworks.Typora darkTheme -string "Night"
   ```
2. 删除主题目录里的 `claude-docs.css`、`claude-docs-dark.css` 和 `claude-docs/`。

## 许可证

- 主题代码、脚本与文档：[MIT](LICENSE)。
- `dist/claude-docs/fonts/` 下的字体：SIL Open Font License 1.1，授权文本见同目录的 `OFL-*.txt`，不受 MIT 约束。
