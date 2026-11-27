# Claude Docs Typora 主题设计规格

本文件是实现的**唯一数值依据**。结构：
- §0：修订与决策（**优先级最高**，与后文冲突时以 §0 为准）
- §1：原始设计规格（研究 workflow 汇总，见 research/spec-original.md 的同文内容）
- §2：计划审查结论（Typora 源码取证，见 research/plan-review.txt）

变量名一律以 `src/tokens-light.css` / `src/tokens-dark.css` 为准，分片里不要新造颜色。

---

## §0 修订与决策（优先级最高）

### 0.0 用户修订（2026-11-28，优先于本文其余数值）
- 根字号 15px → **16px**（「字大一号」）。全部尺寸都是 rem，标题、代码、间距等比放大。
- 版心 896px → **64rem**（16px 下 1024px，正文列 960px，左右内边距各 2rem），「内容稍微宽一点」。用 rem 写，随 Typora「自定义字号」等比缩放。
- 下文出现的 15px、896px、832px、32px 均以这里为准。

### 0.1 构建与文件
- 源码分片在 `src/`。`scripts/build.sh` 把入口拼成**单文件**：
  - `dist/claude-docs.css` = `00-fonts` + `tokens-light` + `10-base` + `20-code` + `30-blocks` + `40-ui` + `50-print`
  - `dist/claude-docs-dark.css` = `00-fonts` + `tokens-dark` + `10`…`50` + `@media print { tokens-light 的 :root }`
- 原因：Typora 导出 HTML 时会把 `@import` 内联，但丢掉 media 条件；拼成单文件后不依赖 `@import`。
- 字体 url 以主题目录为基准：`url("claude-docs/fonts/x.woff2")`。`00-fonts.css` 由 `tools/gen_fonts_css.py` 生成。

### 0.2 硬性约束（所有分片）
1. 正文（编辑区）规则一律以 `#write` 开头。UI 规则用各自的根选择器（`#typora-sidebar`、`#md-searchpanel`、`.modal-content` 等）。
2. `.cm-*` 只能写在 `.cm-s-inner`（代码块、数学块和 HTML 块编辑器）或 `.cm-s-typora-default`（源码模式）之下。
3. 字号用 rem（`html{font-size:15px}`，Typora 的「自定义字号」会在 html 上写内联 font-size）。
4. 不给 `#write` 加 `white-space:pre-wrap`；`#write` 的 padding-top 不加 `!important`；代码卡片不设 `overflow:hidden`（语言输入框 `.code-tooltip` 挂在卡片右下角外侧）。
5. 分片里不出现字面颜色值（`#xxx`、`rgb()`、`hsl()`、颜色关键字），全部用 `var(--claude-*)` 或 Typora 原生变量。允许 `transparent`、`currentColor`、`inherit`，以及基于变量的 `color-mix()`。
6. 不使用 `font-variation-settings` 控制字重，直接写 `font-weight: var(--claude-weight-*)`。原因：WebKit 里苹方是连续字重，fvs 会同时作用到中文，并且会被继承。
7. `#write` 上设 `font-synthesis-weight: none`。**不要**设 `font-synthesis-style:none`：要保留中文 `*强调*` 的合成斜体。
8. 每条规则带简短中文注释，说明对应站点的哪个规则，或为什么这样写。

### 0.3 排版（行高 1.6 + flow 节奏）
- `html{font-size:15px}`；`#write`：`font-family: var(--claude-font-sans)`；`color: var(--claude-text)`；`line-height: var(--claude-line-height)`（1.6）；`-webkit-font-smoothing: var(--claude-font-smoothing)`；`max-width: 896px`（含左右各 32px padding，正文列 832px）。`font-feature-settings` 保持默认。
- 先清零 base.css 的下外边距：`#write :is(p,h1,h2,h3,h4,h5,h6,figure,blockquote,ul,ol,pre,.md-alert,.md-math-block,.md-rawblock,.md-htmlblock,.md-toc,.footnotes-area,details){margin-bottom:0}`。li 内的 p 也一样。
- 块的上间距（`--claude-flow` = 1.125rem）：
  - p、pre、figure、blockquote、.md-alert、.md-math-block、details 等：1×flow；
  - h1 3×flow、h2 2.5×flow、h3 2×flow、h4–h6 1.667×flow；
  - 标题后的第一个块（`:is(h1,…,h6) + :is(p,ul,ol,pre,figure,blockquote,.md-alert,.md-math-block,figure.md-table-fig,details)`）：.667×flow；
  - `#write :is(ul,ol,figure.md-table-fig,.md-hr) + *`：2×flow；但后面接的是标题时，取标题自身的系数与 2 中较大的那个；
  - alert 和 blockquote 内部块间距 .75×flow；盒内列表 / 表格 / hr 之后（以及 hr 自身）1.125×flow，盒内标题 1.25×flow（站点盒内 x-break 1.5、标题取 h4 的 1.667，再乘 .75）；
  - li 之间 .5rem；
  - `#write > :first-child`、`#write > pre.md-meta-block:first-child + *`：上间距 0。
- 标题：`font-family: var(--claude-font-serif)`；`font-weight: var(--claude-weight-heading)`；`color: var(--claude-text-strong)`；无下边线。
  - 字号：h1 1.75rem / 1.25、h2 1.375rem / 1.25、h3 1.125rem / 1.3、h4 1rem / 1.3、h5 .875rem / 1.3、h6 .875rem / 1.3。
  - h6 的颜色用 `var(--claude-text)`。
  - 标题里的 strong 用 `font-weight: 700`。
- strong / b：拉丁 `font-weight: var(--claude-weight-strong-latin)`（500 / 暗 460，站点 strong 实际渲染为 medium），`font-family: var(--claude-font-strong)`：中文经 "ClaudeDocs CJK Strong" face 固定为苹方 Semibold；`color: color-mix(in oklab, currentColor 50%, var(--claude-text-strong))`。th 里的 strong 字重、字体、颜色都 `inherit`（站点 `:not(th *)`）；标题里的 strong 保持衬线。（终审修订）
- 链接：`color: var(--claude-accent)`；`text-decoration: underline`；`text-underline-offset: 3px`；`text-decoration-thickness: 1px`；`text-decoration-color: color-mix(in srgb, currentColor 40%, transparent)`。hover 时下划线改为 `currentColor`；过渡 `color, text-decoration-color 60ms cubic-bezier(.165,.84,.44,1)`。
- 行内 code：`font-family: var(--claude-font-mono)`，`.9em`，`line-height: 1`（避免撑高行），`padding: 0 4px`（站点为 1px 4px；Plex Mono 内容区 1.3em 比站点字体高约 .19em，去掉上下 1px 抵消，终审修订），`border-radius: 4px`，`background: var(--claude-fill-hover)`，屏幕上无边框，`color: color-mix(in oklab, currentColor 50%, var(--claude-text-strong))`；关闭连字。彩色 alert 内改为 `currentColor`。
- 列表：padding-left 2em；li padding-left .5em；标记色 `var(--claude-text)`；ul 依次 disc → circle → square。
- blockquote：`border-left: 4px solid var(--claude-border-line)`，`padding-left: 1em`，`margin-left: .5em`，无背景，`color: var(--claude-text)`。
- hr（在 `div.md-hr` 里）：`border: 0; border-top: 1px solid var(--claude-border-line)`，覆盖 bootstrap 的 `#eee`。
- mark：背景 `var(--claude-mark-bg)`，`color: var(--claude-mark-text)`，`padding: 0 .125em`，圆角 2px。
- kbd：mono，.8125em，`padding: .0625em .375em`，1px `var(--claude-border)`，下边 2px，圆角 `var(--claude-radius)`，背景 `var(--claude-fill-subtle)`；覆盖 mac.css 的白底和阴影。
- del：`text-decoration-color: var(--claude-text-muted)`。
- img：`max-width: 100%`，无圆角、无边框。
- 选区：`::selection` 由 Typora 的 `--select-text-bg-color` 控制。

### 0.4 代码块
- 卡片画在 `#write pre.md-fences` 上（特异性要压过 base.css 和行号规则）：
  - `background: var(--claude-surface-code)`、`border: 1px solid var(--claude-border-card)`、`border-radius: var(--claude-radius-card)`（12px）、`padding: 16px`；
  - 字体 mono，`.8667rem`（13px），`line-height: 1.4615`（19px），`color: var(--claude-code-fg)`；
  - 关闭连字：`font-variant-ligatures: none`。
  - 在 `.mock-cm`（CodeMirror 初始化前）和初始化后两种状态下，文字起点和内边距都要一致。`.CodeMirror-lines` 默认上下各 4px，`.CodeMirror-line` 默认左右 4px，需要合并计算或清零。
- 语言标签栏：`#write pre.md-fences:not([lang=""]):not(.md-fences-advanced)::before`：
  - `display: block; margin: -16px -16px 16px; padding: 4px 16px; border-bottom: 1px solid var(--claude-border-card)`；
  - 字体：`font: 400 .8rem/1.8667rem var(--claude-font-sans)`（站点头部 py-1 内有 28px 的 h-control--sm 复制按钮 / tab，头部高 4+28+4+1；主题没有按钮，用行高还原，终审修订），`color: var(--claude-text-label)`；
  - 文案：`content: attr(lang)` 作回落。常见语言用 `[lang="python" i]` 这类选择器映射显示名：python → Python、typescript/ts → TypeScript、javascript/js → JavaScript、json → JSON、bash/sh/shell/zsh → Shell、yaml/yml → YAML、html → HTML、css → CSS、sql → SQL、go → Go、rust → Rust、java → Java、c → C、cpp/c++ → C++、markdown/md → Markdown、diff → Diff、toml → TOML、xml → XML、dockerfile → Dockerfile；
  - `[lang="text" i]`、`[lang="plaintext" i]`、`[lang="txt" i]` 不显示标签栏。
- 行号分支 `#write pre.md-fences.md-fences-with-lineno`：卡片 padding-left 改为 8px；gutter 背景透明、无右边线；行号右对齐，颜色 `var(--claude-code-linenumber)`；行号与代码间距约 1rem。标签栏的左右负 margin 随 padding 调整。
- `.md-fences-advanced`（mermaid / flow / sequence 图表、math）：不画卡片，也不显示标签栏。
- 语法高亮：每个 `.cm-s-inner .cm-<token>` 对应一个 `--claude-code-<token>` 变量。另外 `.cm-s-inner .cm-string.cm-property` 用于 JSON 键，取 `--claude-code-json-key`。
- 附属部件：
  - `.CodeMirror-gutters`：背景透明、无边线；
  - `.CodeMirror-gutter-filler`、`.CodeMirror-scrollbar-filler`：背景透明；
  - 光标：`border-left: 1px solid var(--claude-code-fg)`；
  - `.CodeMirror-selected`：`background: var(--claude-code-selection) !important`；
  - `.CodeMirror-matchingbracket`：`color: inherit !important; background: var(--claude-code-matching-bracket-bg)`；
  - `.CodeMirror-nonmatchingbracket`：`color: var(--claude-code-error)`。
- 语言输入框 `.code-tooltip`：`background: var(--claude-surface-popover)`，1px `var(--claude-border-card)`，圆角 `var(--claude-radius)`，去掉阴影；文字 `var(--claude-text)`。
- 自动换行关闭时（`#write.fences-no-line-wrapping`），长行横向滚动，卡片不溢出。

### 0.5 表格（`figure.md-table-fig > table.md-table`）
- table：`width: 100%`、`border: 1px solid var(--claude-border-card)`、`border-radius: var(--claude-radius)`、`border-collapse: separate`、`border-spacing: 0`。
- th / td：`padding: .4375em .75em`、`vertical-align: top`、`line-height: 1.5`、`border: 0`。
- th：背景 `var(--claude-fill-subtle)`，`font-weight: var(--claude-weight-th)`，`color: var(--claude-text-strong)`，`text-align` 保留 Typora 的对齐属性；四角跟随外框圆角（左上、右上 7px）。
- 线：thead 行下边线，以及 tbody 第二行起每行的上边线，都是 1px `var(--claude-border)`。无斑马纹。
- 单元格里的 kbd 背景透明，code 正常显示。
- 暗色下 `.ty-table-edit` 要有背景（`var(--claude-bg)`）和上边线。

### 0.6 Alert（`div.md-alert.md-alert-{note|tip|important|warning|caution}`）
- 覆盖 base.css：`border-left: 0`（base 默认 `.25em solid`）；`padding: 12px 16px`；`margin: var(--claude-flow) 0 0`；`border-radius: var(--claude-radius-card)`；`font-size: .9333rem`；`line-height: 1.6`；`background: var(--a-bg)`；`color: var(--a-text)`。
  - note、tip：`--a-bg: var(--claude-fill-subtle)`，`--a-text: var(--claude-text-strong)`，链接保持 accent；
  - warning：`--a-bg: var(--claude-warning-bg)`，`--a-text: var(--claude-warning-text)`；
  - important：`--a-bg: var(--claude-accent-bg)`，`--a-text: var(--claude-accent-text)`；
  - caution：`--a-bg: var(--claude-danger-bg)`，`--a-text: var(--claude-danger-text)`；
  - 彩色类型里，链接、行内 code、列表标记都用 `currentColor`。
- 标题行 `.md-alert-text`：样式写在这个 span 上，不写在 `::after` 上，因为导出 HTML 里标题是普通文本。
  - `font-size: .8667rem`、`font-weight: var(--claude-weight-strong)`、`color: inherit`、`letter-spacing: .01em`；
  - 覆盖 base.css 给 `.md-alert-text-{type}` 写死的 GitHub 五色，统一改为 `inherit`；
  - svg：`fill: currentColor`，尺寸约 16px，与文字间距 .5em；
  - `::after` 只调 margin。
- 内部块间距 .75×flow；列表 / 表格 / hr 之后 1.125×flow，盒内标题 1.25×flow（与 blockquote 一致）；内部第一个块的上边距为 0。

### 0.7 其他块
- YAML `pre.md-meta-block`：背景 `var(--claude-fill-subtle)`、mono、.8667rem、圆角 `var(--claude-radius)`、`padding: 12px 16px`、`color: var(--claude-text)`；覆盖 mac.css 的 #ccc。
- `[TOC]` `.md-toc`：仿站点 "On this page"。字号 .875rem，`color: var(--claude-text)`，hover 时 `var(--claude-text-strong)`；覆盖 mac.css 的 #4183c4。
- 脚注：`sup.md-footnote` 背景透明，颜色 `var(--claude-accent)`；`.footnotes-area` 字号 .875em、顶部 1px `var(--claude-border-line)`；`.footnote-line` 颜色 `var(--claude-text)`。
- 任务列表：li 无圆点。复选框 `accent-color: var(--claude-accent-fill)`，定位保持 Typora 默认（absolute，margin-left -1.2em），并与 1.6 行高的首行垂直居中。完成项 `.task-list-done` 加删除线，线色 `var(--claude-text-muted)`。
- details / summary：1px `var(--claude-border-card)`、圆角 `var(--claude-radius)`、`padding: 8px 16px`；summary 用 `var(--claude-weight-strong)` 和 `var(--claude-text-strong)`，cursor 为 pointer。
- 数学块 `.md-math-block`、`.md-rawblock`、`.md-htmlblock` 的编辑面板 `.md-mathblock-panel`、`.md-rawblock-control`：背景 `var(--claude-fill-subtle)`；面板内 CodeMirror 文字用 `--claude-code-fg`。
- mermaid `.md-diagram-panel`：背景透明，居中。

### 0.8 UI（侧栏、搜索、弹层、源码模式等）
- 按 §1 的 f 节配色，具体变量已写进 tokens（Typora 原生变量那一组）。
- 侧栏 `#typora-sidebar`：
  - 背景 `var(--side-bar-bg-color)`，`border-right: 1px solid var(--claude-border)`；
  - 文件树当前项 `.file-node-background` 去掉左竖条（`border-left-width: 0`），改为圆角 `var(--claude-radius)` 的行背景，左右内缩 8px；行高 28px，字号 14px；
  - 大纲 `.outline-item`：字号 14px，`color: var(--control-text-color)`，hover 背景 `var(--claude-fill-hover)`；
  - 大纲当前项 `.outline-item-active`（以 base-control.css 实际类名为准）：`color: var(--claude-text-strong)`、`font-weight: var(--claude-weight-ui-active)`，左侧 2px `var(--claude-fill-primary)` 指示条，用 inset box-shadow 或 `::before` 实现。
- 搜索：
  - `#md-searchpanel`：背景 `var(--bg-color)`，阴影改为下边 1px `var(--claude-border)`；
  - 命中 `.md-search-hit`、`::highlight(search-hit)`、`.cm-search-hit`：背景 `var(--claude-search-hit-bg)`，`color: var(--claude-search-hit-text)`；
  - 当前命中用 Typora 的 `--search-select-*` 变量。
- 弹层：`.modal-content`、`.popover`（含箭头）、`.dropdown-menu`、`#toc-dropmenu`、`.ty-editor-toolbar`、`#ty-preview-pill`、`#typora-quick-open`、`.auto-suggest-container`、`.context-menu`。背景 `var(--claude-surface-popover)`，1px `var(--claude-border-card)`，圆角 `var(--claude-radius)`，文字 `var(--text-color)`；激活项背景 `var(--claude-fill-selected)`。
- `.btn-primary`：背景 `var(--claude-fill-primary)`，文字 `var(--claude-on-primary)`，覆盖 mac.css 的 #007aff。
- 专注模式：Typora 用 `--blur-text-color` 处理非焦点块，tokens 已改为暗灰，分片只需检查是否有遗漏的写死颜色。
- 源码模式 `#typora-source .CodeMirror.cm-s-typora-default`：
  - 字体 mono，字号 .9333rem，`line-height: 1.6`，`color: var(--claude-text)`，`max-width: 896px`；
  - `.cm-header` 用 `var(--claude-text-strong)` 并加粗；`.cm-strong` 加粗；`.cm-em` 斜体；
  - `.cm-link` 用 `var(--claude-accent)`；`.cm-url`、`.cm-string` 用 `var(--claude-text-muted)`；
  - `.cm-comment` 和 `.cm-code`：`var(--claude-text-emphasis)`，背景 `var(--claude-fill-hover)`；
  - `.cm-tag` 用 `var(--claude-danger-text)`；`.cm-quote` 用 `var(--claude-text)`；
  - 光标 `border-left: 2px solid var(--claude-text-strong)`；当前行 `.CodeMirror-activeline-background` 用 `var(--claude-fill-hover)`；选区 `var(--claude-selection)`。
- 滚动条：`::-webkit-scrollbar` 宽 8px；thumb `var(--claude-scrollbar)`，圆角；轨道透明。

### 0.9 打印与导出
- `50-print.css`：`@media print` 下 `#write` 的 max-width 设为 none，padding 收窄；行内 code 加 .5px `var(--claude-border)`（站点打印时就有）；代码卡片和 alert 设 `break-inside: avoid`；隐藏标签栏之外的交互元素。
- 暗色主题的亮色打印 token 由 build.sh 追加，`50-print.css` 不需要处理颜色。
- `.typora-export #write`：保持同样的 max-width 和 padding；`.typora-export` 下 alert 标题是文本节点，样式已写在 `.md-alert-text` 上，无需额外处理。

---

## §1 原始设计规格（研究 workflow 汇总；与 §0 冲突处以 §0 为准）

> 已知错误：§1 g 节与 h 节第 15 条「直接写 520/360 会让苹方落到 Semibold/Light」与 WebKit 实测不符；字重策略以 §0.2 第 6 条为准。g 节里 url("./claude-docs/fonts/…") 的写法也以 §0.1 为准。

## Claude Docs 风格 Typora 主题设计规格（Typora 1.14.15 / macOS）

> 依据：文档内容页（prompt-caching）中 `div[data-cds=Prose][data-prose-font=sans][data-prose-heading-font=serif][data-prose-spacing=lg].prose.docs-prose` 这条样式分支，以及页面实际生效的「未主题化」token 块 `.cds-root:not(:is([data-cds-theme],…))`。站点 html 上的 `data-theme="claude"` 在 4 份 CSS 里都没有匹配规则，所以页面实际是**中性灰**配色，不是 Claude 暖米色。
> 数值约定：「原值」指站点 CSS 原文（多为 hex8 或 rgba），「hex」指叠在对应底色上压平后的结果。写主题时，叠在可变底色上的边框和填充建议直接用原值；`--bg-color` 这类必须不透明的变量用 hex。凡标「推测」的项，站点上没有实例或属于设计取舍。

---

### a. 设计意图

整体是克制的中性灰白阅读界面：白底（暗色 #191919），正文用中灰无衬线，标题用近黑衬线，链接是蓝色并配半透明下划线。callout、表头、行内代码用无边框的 5% 灰填充，代码块是 12px 圆角加 1px 发丝边框的白卡片，品牌陶土色基本不出现。

---

### b. 主题变量表（亮色 / 暗色）

暗色底色为 #191919，代码卡片为 #1f1f1f。

| 主题变量 | 亮色 hex（原值） | 暗色 hex（原值） | 站点来源 | 用途 |
|---|---|---|---|---|
| `--claude-bg` | #ffffff | #191919 | `--cds-surface-1`：未主题化块 `var(--cds-gray-0)` / 暗 `#191919` | 页面与写作区底色，同时用作 Typora `--bg-color` |
| `--claude-surface-code` | #ffffff | #1f1f1f | `--cds-surface-2`：gray-0 / `#1f1f1f` | 代码块卡片底色 |
| `--claude-surface-popover` | #ffffff | #303030 | `--cds-surface-popover` | 弹层、下拉、对话框 |
| `--claude-surface-sidebar`（备选） | #fafafa | #1f1f1f | `--cds-surface-sidebar`（文档页导航**未使用**） | 侧栏备选底色 |
| `--claude-text` | #666666（`#0009`） | #9c9c9c（`#ffffff91`） | `.docs-prose{color:var(--cds-text-secondary)}` | 正文、列表、td、blockquote、h6、列表标记 |
| `--claude-text-strong` | #191919（`#000000e6`） | #efefef（`#ffffffed`） | `--cds-text-primary` | h1–h5、th、dt、callout 文字 |
| `--claude-text-emphasis` | #404040（`#000000bf`） | #c5c5c5（`#ffffffbf`） | `color-mix(in oklab, currentColor, var(--cds-text-primary))`，即 secondary 与 primary 各半 | strong/b、行内代码文字 |
| `--claude-text-muted` | #888888（`#0007`） | #757575（`#fff6`） | `--cds-text-muted` | 行号、删除线的线色、语法字符 |
| `--claude-border` | #ebebeb（`#00000014`） | 页面上 #222222，代码卡片上 #282828（`#ffffff0a`） | `--cds-border` | 表格外框和行线、代码卡片边框、侧栏分割线、kbd |
| `--claude-border-line` | #e6e6e6（`rgba(0,0,0,.10)`） | #303030（`rgba(255,255,255,.10)`） | `--cds-border-line-muted: color-mix(in srgb, var(--cds-wash-ink) 10%, transparent)` | hr、blockquote 左线 |
| `--claude-border-strong` | #cecece（`rgba(11,11,11,.20)`） | #474747（`rgba(255,255,255,.20)`） | `--cds-border-strong: var(--cds-alpha-3)` | UI 虚线框、语法字符（推测用途） |
| `--claude-fill-subtle` | #f3f3f3（`rgba(11,11,11,.05)`） | #252525（`rgba(255,255,255,.05)`） | `--cds-alpha-1` / `--cds-bg-neutral` / `--cds-banner-neutral-tint` | 表头、neutral callout、kbd、YAML 块 |
| `--claude-fill-hover` | #f2f2f2（`#0000000d`） | #2a2a2a（`#ffffff13`） | `--cds-fill-ghost-hover` | 行内代码底色、导航与大纲 hover |
| `--claude-fill-selected` | #e5e5e5（`#0000001a`） | #3b3b3b（`#ffffff26`） | `--cds-fill-ghost-selected` | 文件树当前项、tab 激活 |
| `--claude-fill-primary` | #191919 | #efefef | `--cds-fill-primary`：未主题化 `#191919` / 暗 `var(--cds-gray-50)`=#efefef | 大纲当前项指示条、主按钮 |
| `--claude-accent` | #1757ac | #6aabf1 | `--cds-text-accent`：亮 `role-accent-600`→`--cds-blue-600`，暗 `role-accent-300`→`--cds-blue-300` | 链接 |
| `--claude-accent-underline` | #a2bcde（#1757ac 的 40%） | #39536f（#6aabf1 的 40%） | `--_text-link-line: color-mix(in srgb, currentColor 40%, …transparent)` | 链接下划线，hover 时改为 currentColor |
| `--claude-accent-fill` | #257de0 | #257de0 | `--cds-fill-accent`→`role-accent-fill`→`role-accent-450`→`--cds-blue-450` | 复选框 accent-color、焦点环、主色 |
| `--claude-accent-bg` | #e5effb（`rgba(37,125,224,.12)`） | #1a2531（同原值叠在 #191919 上） | `--cds-bg-accent: color-mix(in srgb, role-accent-450 12%, transparent)` | IMPORTANT alert（推测） |
| `--claude-mark-bg` | #fee6b2（`#fbb315` 的 33%） | #644c18（同原值叠在 #191919 上） | `--cds-bg-highlight: color-mix(in srgb, var(--cds-fill-warning) 33%, transparent)`，fill-warning 即 yellow-200 #fbb315 | `==高亮==`、搜索命中 |
| `--claude-warning-bg` | #fff6e3（#fbb315 的 12%） | #2b2519（#fbb315 的 8%） | `--cds-bg-warning`，亮 12% / 暗 8% | WARNING alert |
| `--claude-warning-text` | #895902 | #e49c06 | 未主题化 `--cds-text-warning`：`yellow-550` / 暗 `role-warning-300`→`yellow-300` | WARNING alert 的文字、图标、链接 |
| `--claude-danger-bg` | #fbe8e8（#dc3c3d 的 12%） | #402020（#dc3c3d 的 20%） | `--cds-bg-danger` | CAUTION alert（推测用途） |
| `--claude-danger-text` | #a42528 | #fa8080 | `--cds-text-danger`：`red-600` / 未主题化暗 `#fa8080` | 同上 |
| `--claude-success-bg` | #def2e0（#10a122 的 14%） | #18291a（#10a122 的 12%） | `--cds-bg-success` | 备用 |
| `--claude-success-text` | #006c10 | #53c556 | `--cds-text-success`：`green-600` / `green-300` | 备用 |
| `--claude-code-fg` | #1f2328 | #f3f7f6 | `.shiki{--shiki-light:#1f2328;--shiki-dark:#f3f7f6}` | 代码默认前景 |
| `--claude-brand` | #d97757 | #d97757 | `.cds-root{--cds-clay:#d97757}`（只用在 Spark logo 上） | 不建议用于正文，可选点缀 |
| `--claude-selection`（推测：设计选择） | #c9dff7（#257de0 的 25%） | #1d3755（#257de0 的 30%） | 站点**没有**自定义 `::selection` | 选区 |
| `--claude-scrollbar` | `rgba(11,11,11,.35)` | `rgba(255,255,255,.35)` | `html[data-docs-page] body{scrollbar-color:var(--cds-alpha-4) transparent}` | 滚动条滑块 |

---

### c. 排版规格

**基准**：`html{font-size:15px}`，即 1rem = 15px，对应站点 `--cds-font-size-prose:.9375rem`。所有正文尺寸都用 rem，这样 Typora 偏好设置里的「自定义字号」才能生效。站点上 `--_prose-flow` 是注册成 `<length>` 的 15px，下表把它直接换算成 rem。

| 元素 | 字体 | 字号 | 行高 | 字重（亮 / 暗） | 颜色 | 间距 | 其他 |
|---|---|---|---|---|---|---|---|
| `#write` 版心 | — | — | — | — | — | max-width 896px（正文列 832px，左右 padding 各 32px） | 站点 `article.lg:max-w-4xl.lg:p-8` |
| 正文 p | sans | 1rem（15px） | 1.4（21px）；站点中文规则为 1.4667（22px），见 user_decisions | 400 / 400 + `font-variation-settings:"wght" 360` | `--claude-text` | 上 1rem、下 0，首个子元素上 0 | `overflow-wrap:break-word`；`-webkit-font-smoothing:antialiased`；letter-spacing normal |
| h1 | serif | 1.75rem（26.25px） | 1.25 | 520 / 暗 wght 480 | `--claude-text-strong` | 上 3rem（45px）、下 0；文档首个 h1 上 0 | 没有下边线 |
| h2 | serif | 1.375rem（20.625px） | 1.25 | 同上 | 同上 | 上 2.5rem（37.5px） | 没有下边线 |
| h3 | serif | 1.125rem（16.875px） | 1.3 | 同上 | 同上 | 上 2rem（30px） | |
| h4 | serif | 1rem | 1.3 | 同上 | 同上 | 上 1.667rem（25px） | |
| h5 | serif | .875rem（13.125px） | 1.3 | 同上 | 同上 | 上 1.667rem | |
| h6 | serif | .875rem | 1.3 | 同上 | **`--claude-text`**（secondary） | 上 1.667rem | |
| 标题后的第一个块 | — | — | — | — | — | 上 .667rem（10px） | `h1~h6 + p/ul/ol/pre/figure/blockquote/.md-alert` |
| ul / ol | sans | 继承 | 继承 | — | 标记色 `--claude-text` | padding-left 2em；li padding-left .5em；li 上 .333rem（5px）；li>p 上 .333rem | ul 层级 disc → circle → square；ol 层级 decimal → lower-alpha → lower-roman |
| 列表、表格、hr 之后的块 | — | — | — | — | — | 上 2rem（30px）；后面接标题时取 max(2, 该标题系数) × 1rem | `--_prose-x-break:2` |
| 任务列表 | — | — | — | — | — | li 不显示圆点 | 复选框 `accent-color:#257de0`；已完成项删除线，线色 `--claude-text-muted`，文字 `--claude-text` |
| blockquote | 继承 | 继承 | 继承 | — | `--claude-text` | margin-left .5em、右 0；padding-left 1em；内部块间距 .75rem（11.25px） | `border-left:4px solid var(--claude-border-line)`；无背景 |
| hr | — | — | — | — | — | margin 2rem .375em 0（上 30px）；下一个块上 30px | `border:0; border-top:1px solid var(--claude-border-line)`（**1px**，见 conflicts） |
| 表格 | 继承 | 同正文 | 同正文 | th 600（拉丁 wght 580，暗 540） | th `--claude-text-strong`；td `--claude-text` | 表格后 2rem；单元格内块间距 .75rem | `width:100%; border:1px solid var(--claude-border); border-radius:8px; border-collapse:separate; border-spacing:0`；th 底色 `--claude-fill-subtle`，四角 7px；th/td padding `.4375em .75em`，`vertical-align:top`；thead 下边线和 tbody 第二行起的上边线都是 1px `--claude-border`；**没有斑马纹** |
| strong / b | 继承 | — | — | 600 + 拉丁 `"wght" 500`（暗 460） | `--claude-text-emphasis` | — | th 内的 strong 用 `--claude-text-strong` |
| em | 继承 | — | — | — | — | — | italic，需要真斜体文件 |
| del | — | — | — | — | `--claude-text` | — | `text-decoration-color: var(--claude-text-muted)` |
| a | 继承 | — | — | — | `--claude-accent` | — | `text-decoration:underline; text-underline-offset:3px; text-decoration-color:var(--claude-accent-underline)`；hover 时下划线改为 currentColor；`transition: color, text-decoration-color 60ms cubic-bezier(.165,.84,.44,1)`；border-radius 2px |
| 行内 code | mono | .9em | 1 | 400 | `--claude-text-emphasis` | padding 1px 4px | 背景 `--claude-fill-hover`；radius 4px；**屏幕上无边框**（打印时可加 .5px `--claude-border`）；`white-space:pre-wrap`；关闭连字 |
| 代码块 `pre.md-fences` | mono | .8667rem（13px） | 1.4615（19px） | 400 | `--claude-code-fg` | 上 1rem；内边距 16px | 背景 `--claude-surface-code`；`border:1px solid var(--claude-border)`；radius 12px；`font-variant-ligatures:none; font-feature-settings:"calt" 0,"liga" 0` |
| kbd | mono | .8125em | — | — | 继承 | padding .0625em .375em | 1px `--claude-border`，下边 2px；radius 8px；背景 `--claude-fill-subtle` |
| mark | — | — | — | — | inherit | padding 0 .125em | 背景 `--claude-mark-bg`；radius 2px |
| img | — | — | — | — | — | — | `max-width:100%; height:auto`；无圆角、无边框 |
| 脚注区 | — | .875em | — | — | `--claude-text` | — | sup/sub .75em，`line-height:0` |
| 导语（可选） | sans | 1.125em | 1.5 | 400 | `--claude-text` | 距 h1 .8rem（12px） | 站点 `.prose-lead`。Markdown 没有对应语义，可选地套在 `h1 + p` 上（见 user_decisions） |

---

### d. 语法高亮映射（站点 Shiki → Typora CodeMirror 5 的 `.cm-s-inner .cm-*`）

站点亮色主题是 GitHub Light，暗色是 VS Code Dark+，暗色默认前景改成了 #f3f7f6。CodeMirror 的 token 比 Shiki 粗，下表按「最常见语义」近似。所有规则都必须写在 `.cm-s-inner` 下。

| Typora 类 | 语义 | 亮 | 暗 | 站点依据（l = 亮色类，d = 暗色类） | 置信度 |
|---|---|---|---|---|---|
| `.CodeMirror.cm-s-inner`（默认前景） | 标点、未分类 | #1f2328 | #f3f7f6 | `.shiki` | 实测 |
| `.cm-keyword` | 关键字 | #cf222e | #569cd6 | `lk` / `d4`（声明类）。控制流 `dl` #c586c0 在 CM 里无法区分，取 d4 | 近似 |
| `.cm-operator` | 运算符 | #cf222e | #f3f7f6 | `lk`，没有暗色类 | 实测 |
| `.cm-string` | 字符串 | #0a3069 | #ce9178 | `l3 dn` | 实测 |
| `.cm-string-2` | 模板串、正则 | #0a3069 | #ce9178 | 正则在站点暗色为 `dp` #d16969，CM 无法区分 | 近似 |
| `.cm-number` | 数字 | #0550ae | #b5cea8 | `l1 di` | 实测 |
| `.cm-atom` | true / null / None | #0550ae | #569cd6 | `l1 d4` | 实测 |
| `.cm-comment` | 注释 | #6e7781 | #6a9955 | `lg d7` | 实测 |
| `.cm-def` | 函数、类的定义名 | #8250df | #dcdcaa | `li dt`。CM 也把 `const x` 里的 x 标成 def，站点对应的是 `l1 d3`（#0550ae / #4fc1ff） | 近似 |
| `.cm-variable` | 普通标识符 | #1f2328 | #9cdcfe | `dc`，无亮色类 | 实测 |
| `.cm-variable-2` | 局部变量、参数 | #1f2328 | #9cdcfe | `dc`。Python 关键字参数 `lj` #953800 在 CM 里无法区分 | 近似 |
| `.cm-variable-3`, `.cm-type` | 类型、类名 | #953800 | #4ec9b0 | `lj d2` | 实测 |
| `.cm-builtin` | 内置函数（print） | #0550ae | #dcdcaa | `l1 dt` | 实测 |
| `.cm-property` | 成员访问 | #1f2328 | #9cdcfe | `dc` | 近似 |
| `.cm-string.cm-property` | JSON 键（CM json 模式同时带这两个类） | #116329 | #9cdcfe | `l5 dc` | 实测颜色，类组合为推测 |
| `.cm-tag` | XML/HTML 标签名 | #116329 | #569cd6 | `l5 d4` | 实测 |
| `.cm-bracket` | `< > </` | #1f2328 | #808080 | `d9`（gray） | 实测 |
| `.cm-attribute` | 属性名 | #0550ae | #9cdcfe | `l1 dc` | 实测 |
| `.cm-meta` | 装饰器、预处理指令 | #8250df | #dcdcaa | 推测 | 推测 |
| `.cm-qualifier` | CSS 类选择器等 | #6639ba → 改用 #8250df | #d7ba7d | 推测（Dark+ 的选择器色） | 推测 |
| `.cm-header` | 代码块里 markdown 的标题 | #0550ae，加粗 | #569cd6，加粗 | 推测（GitHub Light / Dark+ 惯例） | 推测 |
| `.cm-quote` / `.cm-link` / `.cm-hr` | markdown 引用、链接、分割线 | #116329 / #0a3069 下划线 / #6e7781 | #6a9955 / #ce9178 / #808080 | 推测 | 推测 |
| `.cm-error`, `.cm-invalidchar` | 错误 | #82071e | #f44747 | CSS 中定义了 `lh` / `dw`，页面未见实例 | 推测 |
| `.cm-negative` / `.cm-positive` | diff 删除 / 新增 | #82071e / #116329 | #ce9178 / #b5cea8 | 推测 | 推测 |
| `.cm-punctuation` | 标点 | 默认前景 | 默认前景 | — | — |

编辑器附属部件：

| 部件 | 亮 | 暗 | 说明 |
|---|---|---|---|
| `.CodeMirror-linenumber` | `rgba(0,0,0,.467)` ≈ #888888 | `rgba(255,255,255,.4)`，叠 #1f1f1f 上 ≈ #797979 | 站点 `.line-numbers .line:before{color:var(--cds-text-muted)}` |
| `.CodeMirror-gutters` | `border-right:none; background:transparent` | 同左 | 覆盖 codemirror.css 默认的 `1px solid #ddd` |
| 光标 `.cm-s-inner .CodeMirror-cursor` | `border-left:1px solid #1f2328` | `#f3f7f6` | 推测，与前景同色 |
| `.CodeMirror-selected` | `--claude-selection`，需加 `!important` | 同左 | |
| `.CodeMirror-matchingbracket` | 文字色不变 + 背景 `--claude-fill-selected` | 同左 | 推测，替换默认的 #0f0 |
| `.CodeMirror-nonmatchingbracket` | #82071e | #f44747 | 推测 |
| `.CodeMirror-gutter-filler`, `.CodeMirror-scrollbar-filler` | transparent | transparent | 默认 #fff，暗色下会在右下角露出白块 |

站点上嵌在字符串里的 JSON/YAML token 用了 40% 原色 + 60% 字符串色的混色，Typora 无法复现。

---

### e. Callout → Typora alert 映射

Typora 把 `> [!NOTE]` 渲染成 `div.md-alert.md-alert-{note|tip|important|warning|caution}`，不是 blockquote，这已由 base.css 确认。标题行是 `span.md-alert-text.md-alert-text-{type} > span.md-alert-text-container[data-text]`（里面是 SVG 图标），标题文字由 `::after{content:attr(data-text)}` 输出。

**通用覆盖**，对应站点 `aside[data-cds=Aside]`：

- `#write .md-alert`：`border-left:0`（站点的描边宽度来自从未定义的 `--cds-flat-edge`，等于 0）；`border-radius:12px`；`padding:12px 16px`（px-lg 16 / py-md 12）；`margin:1rem 0 0`（覆盖 base.css 的 `margin-bottom:16px`）；`font-size:.9333rem`（14px）；`line-height:1.4286`（20px）；`background:var(--a-bg)`；`color:var(--a-text)`。
- 内部块间距：`#write .md-alert > * + *{margin-top:.75rem}`（11.25px），`> :first-child{margin-top:0}`。
- `.md-alert-text`、`.md-alert-text-{type}`：`color:inherit`，覆盖 base.css 里写死的 GitHub 五色；图标 `svg{fill:currentColor}` 保留，尺寸约 16–20px（站点图标 20px）。
- 内部的行内 code：neutral 类型用 `--claude-text-strong`，彩色类型用 currentColor。内部列表标记：neutral 用 `--claude-text`，彩色类型用 currentColor。

| Typora 类 | 站点对应 | 背景 亮 / 暗 | 文字和图标 亮 / 暗 | 链接 | 站点图标 | 置信度 |
|---|---|---|---|---|---|---|
| `.md-alert-note` | `<Note>`，neutral Aside | #f3f3f3 / #252525（surface-1 上叠 `--cds-bg-neutral`，即 alpha-1 5%） | #191919 / #efefef（text-primary，比正文深） | 保持蓝色 `--claude-accent`（`[--cds-text-link-color:initial]`） | 右下折角的便签（U+E0B3） | 实测 |
| `.md-alert-tip` | `<Tip>`，neutral Aside | 同 note | 同 note | 同 note | 灯泡（U+E097） | 实测 |
| `.md-alert-warning` | `<Warning>`，`ground-fill-warning layers-1-warning text-warning`，底为 bg-page | #fff6e3 / #2b2519 | #895902 / #e49c06 | 同文字色（`[--cds-text-link-color:var(--cds-text-warning)]`） | 带感叹号的三角（U+E109） | 实测（computer-use-tool 页） |
| `.md-alert-important` | 推测：accent 变体（CSS 中有 `ground-fill-accent` 和 `[--cds-text-link-color:var(--cds-text-accent)]`，页面未见实例） | #e5effb / #1a2531 | #1757ac / #6aabf1 | 同文字色 | — | 推测 |
| `.md-alert-caution` | 推测：danger 变体（CSS 中有 `layers-1-danger`，页面未见实例） | #fbe8e8 / #402020 | #a42528 / #fa8080 | 同文字色 | — | 推测 |

所有类型都**没有描边、没有左竖条**。站点 callout **没有标题行**，只有图标加正文；处理方式见 user_decisions 与 h 节。

---

### f. Typora UI 配色建议

| Typora 变量 / 选择器 | 亮 | 暗 | 依据或说明 |
|---|---|---|---|
| `--bg-color` | #ffffff | #191919 | 必须不透明。Typora 根据 body 背景亮度判定明暗，并据此设置窗口和标题栏颜色 |
| `--text-color` | #191919 | #efefef | 用于 UI、专注模式焦点块、mermaid 文字。正文另用 `#write{color:var(--claude-text)}` 设为 #666 / #9c9c9c |
| `--side-bar-bg-color` | #ffffff（备选 #fafafa） | #191919（备选 #1f1f1f） | 站点导航没有底色，只有右边线 |
| `#typora-sidebar` 右边线 | `1px solid #00000014` | `1px solid #ffffff0a`（≈#222） | 覆盖默认的 rgba(0,0,0,.07) |
| `--control-text-color` / `--control-text-hover-color` | #666666 / #191919 | #9c9c9c / #efefef | `.docs-nav-row{color:var(--cds-text-secondary)}` |
| `--item-hover-bg-color` / `--item-hover-text-color` | #f2f2f2 / inherit | #2a2a2a / inherit | 站点 hover 只改背景 |
| `--active-file-bg-color` / `--active-file-text-color` | #e5e5e5 / #191919 | #3b3b3b / #efefef | `.docs-nav-row[data-selected]` |
| `--active-file-border-color` | transparent | transparent | 站点当前项没有左竖条；也可以直接把 `.file-tree-node.active>.file-node-background` 的 border-left 宽度设为 0 |
| 文件树行 `.file-node-content` | 14px，行高 28px | 同 | 站点 nav-row 高 28px、圆角 8px、左右内缩 8px（圆角是可选的近似） |
| 大纲 `.outline-item` / hover | #666666 / 背景 #f2f2f2 | #9c9c9c / #2a2a2a | `[data-toc=rail] a` |
| 大纲当前项 `.pin-outline .outline-active` | #191919，字重 500（站点 435），左侧 2px #191919 竖条 | #efefef，竖条 #efefef | 站点运行时有 `bg-fill-primary w-0.5` 指示条。大纲项自带 ±28px 透明边框，竖条用 `::before` 或 inset box-shadow 实现 |
| `--window-border` | `1px solid #ebebeb` | `1px solid #222222` | 这是完整的 border 简写 |
| `--border-color`（必须显式定义） | #ebebeb | #303030 | 1.14 新增的预览胶囊和 TOC tooltip 会用到 |
| `--primary-color` | #257de0 | #257de0 | `--cds-fill-accent`，用于焦点和 outline |
| `.btn-primary`（mac.css 写死为 #007aff） | 背景 #191919，文字 #fff | 背景 #efefef，文字 #191919 | 站点主按钮是 fill-primary / on-primary |
| `--focus-ring-color` | #257de0 | #257de0 | |
| `--select-text-bg-color` / `--select-text-font-color` | #c9dff7 / inherit | #1d3755 / inherit | 设计选择，站点无对应 |
| `--md-char-color` / `--meta-content-color` | #888888 | #757575 | text-muted |
| `--heading-char-color` / `--blur-text-color` | #cecece | #474747 | border-strong 级别（推测用途）。暗色必须改 |
| 搜索命中 `::highlight(search-hit)`, `.md-search-hit`, `.cm-search-hit` | #fee6b2 | #644c18 | 与 mark 一致（推测用途） |
| `--search-select-bg-color` / `--search-select-text-color` | #fbb315 / #191919 | #fbb315 / #191919 | yellow-200 实色（推测用途） |
| `#md-searchpanel` | 背景 `--bg-color`，阴影改为 1px `--claude-border` 下边线 | 同 | 设计取舍 |
| 弹层 `.modal-content`、`.popover`（含箭头）、`.dropdown-menu`、`#toc-dropmenu`、`.ty-editor-toolbar`、`#ty-preview-pill` | #ffffff，边框 #ebebeb | **#303030**（surface-popover），箭头同色 | 暗色需要逐个检查 |
| `#typora-quick-open`、`.auto-suggest-container` | 跟随 `--side-bar-bg-color`；激活项 #e5e5e5 | #303030；激活项 #3b3b3b | |
| 代码语言输入框 `.code-tooltip` / `.ty-cm-lang-input` | 背景 `--claude-bg`，1px `--claude-border` | 背景 #252525 | 默认背景是 inherit 加阴影 |
| `.ty-table-edit` | 透明 | 背景 #191919，`border-top:1px solid #303030` | |
| `pre.md-meta-block`（YAML） | 背景 #f3f3f3，mono .8667rem，radius 8px | #252525 | 默认 #ccc，必须覆盖 |
| `sup.md-footnote` | 背景透明，颜色 `--claude-accent` | 同 | 默认灰底 #555 |
| `--rawblock-edit-panel-bd` | #f3f3f3 | #252525 | |
| `--panel-border-color` / `--drag-placeholder-color` / `--table-border-color` | #cecece | #474747 | |
| `--active-toggle-btn-color` | #e5e5e5 | #3b3b3b | |
| 源码模式 `.cm-s-typora-default` | 文字 #666；`.cm-header` #191919；`.cm-code`、`.cm-comment` #404040 等宽；`.cm-link` #1757ac；`.cm-string`（URL）#888；`.cm-tag` #a42528；光标 `border-left:2px solid #191919`（替换默认的粉色 3px）；当前行 #0000000d | 对应换成暗色值；光标 #efefef；当前行 #ffffff13 | 站点没有源码模式，全部是推测的设计映射 |
| `#typora-source .CodeMirror-lines` max-width | 896px（可选） | 同 | 默认 800px |
| 滚动条 `::-webkit-scrollbar-thumb` | `rgba(11,11,11,.35)`，轨道透明 | `rgba(255,255,255,.35)` | 站点用 `scrollbar-color`。WebKit 是否支持该属性未验证，稳妥起见用 `::-webkit-scrollbar` |
| `--mermaid-theme` | `neutral`（推测） | `dark`（推测） | 也可以设成列表外的值，再用 `--node-fill` 等变量自定义 |
| `--mermaid-font-family` | sans 字体栈 | 同 | |

---

### g. 字体方案

站点使用 Anthropic 专有字体：anthropicSans（Anthropic Interface）、anthropicSerif、anthropicMono，以及图标字体 Anthropicons。版权归 Anthropic PBC，**不能打包**。中文在站点上回落到 Hiragino Sans 或苹方，**标题也是黑体**。

**方案 B（推荐，最像）：打包开源 woff2（SIL OFL 1.1）**

- 放在 `themes/claude-docs/fonts/` 下，附 OFL.txt，用 `url("./claude-docs/fonts/…")` 引用。family 名加主题前缀，避免和用户本机安装的同名字体冲突。
- `--claude-font-sans`：`"ClaudeDocs Inter", "Inter", -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Noto Sans CJK SC", "Microsoft YaHei", sans-serif`
- `--claude-font-serif`：`"ClaudeDocs Source Serif", "Source Serif 4", ui-serif, "New York", Georgia, "PingFang SC", "Hiragino Sans GB", serif`
- `--claude-font-mono`（同时赋给 Typora `--monospace`）：`"ClaudeDocs Plex Mono", "IBM Plex Mono", ui-monospace, "SF Mono", Menlo, "PingFang SC", monospace`
- 文件：Inter 可变正体和斜体、Source Serif 4 可变（opsz + wght）、IBM Plex Mono 400/500/600。只要 latin 子集约 0.3MB，含 latin-ext 约 0.7MB。
- 选择理由：Inter 的 x 高与大写高之比和原字体一样都是 0.75，有 opsz 和 wght 轴；Source Serif 4 的字宽与原字体几乎一致，能精确做出 520/480；IBM Plex Mono 和原字体一样是双层 g、i/l 带底座、0 中间带点。
- `size-adjust` 建议值（推测，需要预览微调）：Inter 约 96%，Source Serif 4 约 108–110%。

**方案 A（零依赖）：纯系统字体**

- 正文 `-apple-system, system-ui`（SF Pro）；标题 `ui-serif`（New York）→ Georgia；代码 `ui-monospace`（SF Mono）→ Menlo；中文 PingFang SC。
- 体积为 0，但相似度最低：New York 偏传统，SF Mono 是单层 g、斜杠 0。

**方案 C（混合）**

- 正文 system-ui，或从本机 vercel 主题**复制**一份 Geist（不要跨目录引用）；标题打包 Source Serif 4（约 119–218K）；代码 SF Mono。
- 观感差距最大的是衬线标题，所以只打包衬线字体。

**字重实现（各方案通用）**

用 `font-weight` 控制中文（苹方是离散字重），用 `font-variation-settings` 微调拉丁可变字体轴。原因是：按 CSS 字重匹配规则，`font-weight:520` 会让苹方选 Semibold 600，`font-weight:360` 会选 Light 300。

| 元素 | 亮色 | 暗色 |
|---|---|---|
| 正文 | `font-weight:400` | `font-weight:400` + `font-variation-settings:"wght" 360` |
| 标题 | `font-weight:500`（中文 Medium）或 600（中文 Semibold）+ `font-variation-settings:"wght" 520` | 同左，轴值改为 `"wght" 480` |
| strong | `font-weight:600` + `"wght" 500` | `"wght" 460` |
| th | `font-weight:600` + `"wght" 580` | `"wght" 540` |

- code、pre、kbd 要重置 `font-variation-settings:normal`，避免把正文的轴值继承给可变等宽字体。
- 站点 sans 的 `"pnum" 1` 写在 @font-face 描述符里，WebKit 不一定生效，直接在元素上写 `font-feature-settings`。
- 导出 HTML 时 `@font-face` 会被剥离，只能靠用户本机安装的字体，或用 `@include-when-export` 引入远程字体。

---

### h. Typora 必须覆盖的选择器与坑

**选择器清单**

- **变量和外壳**：`:root`（Typora 原生变量 + `--claude-*`）、`html`（15px、字体、背景）、`body`、`content`、`#write`（max-width、padding、正文色和字体）。
- **正文**：`#write h1`…`h6`、`#write p`、`#write a`、`strong`、`em`、`del`、`mark`、`kbd`、`#write code`（行内）、`#write blockquote`、`#write ul`、`ol`、`li`、`li.md-task-list-item > input`、`.task-list-done`、`#write div.md-hr > hr`、`figure.md-table-fig`、`table.md-table`、`thead`、`th`、`td`、`tbody tr`、`img`、`.md-image`。
- **代码**：`pre.md-fences`、`.md-fences.mock-cm`、`.CodeMirror.cm-s-inner`、`.cm-s-inner .cm-*`、`.CodeMirror-gutters`、`.CodeMirror-linenumber`、`.CodeMirror-cursor`、`.CodeMirror-selected`、`.CodeMirror-selectedtext`、`.CodeMirror-matchingbracket`、`.CodeMirror-gutter-filler`、`.CodeMirror-scrollbar-filler`、`.code-tooltip`、`.ty-cm-lang-input`、`#write.fences-no-line-wrapping`。
- **Alert**：`.md-alert`、`.md-alert-{note,tip,important,warning,caution}`、`.md-alert-text`、`.md-alert-text-{type}`、`.md-alert-text-container::after`、`.md-alert-text svg`。
- **其他块**：`pre.md-meta-block`、`sup.md-footnote`、`.footnotes-area`、`.md-def-*`、`.md-toc`、`.md-toc-item`、`.md-math-block`、`.md-mathblock-panel`、`.md-diagram-panel`、`.md-htmlblock`、`.md-comment`、`.md-meta`、`.md-content`、`h3.md-focus:before`…`h6.md-focus:before`。
- **UI**：`#typora-sidebar`、`.sidebar-tabs`、`.file-tree-node`、`.file-node-background`、`.file-list-item`、`.outline-item`、`.outline-active`、`#md-searchpanel`、`::highlight(search-hit)`、`::highlight(search-select)`、`.on-focus-mode …`、`#typora-source`、`.cm-s-typora-default .cm-*`、`.ty-editor-toolbar`、`#ty-preview-pill`、`.modal-content`、`.popover`、`.dropdown-menu`、`#typora-quick-open`、`.ty-table-edit`。
- **输出**：`@media print`、`body.typora-export`、`.typora-export #write`。

**坑**

1. **文件名**必须匹配 `^[^\sA-Z]+\.css`：`claude-docs.css` 和 `claude-docs-dark.css`，菜单里分别显示为 "Claude Docs" 和 "Claude Docs Dark"。字体放在 `claude-docs/` 子目录。
2. **作用域**：正文规则一律以 `#write` 开头，否则会波及对话框里的 h4 等 UI 元素。`.cm-*` 必须限定在 `.cm-s-inner` 下，否则会污染源码模式（vercel 主题就踩了这个坑）。数学块和 HTML 块的编辑器也是 `.cm-s-inner`，暗色要单独检查 `.md-mathblock-panel`。
3. **rem**：字号放在 `html` 上，元素一律用 rem，否则偏好里的「自定义字号」不生效。**不要**给 `#write` 加 `white-space:pre-wrap`，否则 Tab 无法输入。**不要**给 `#write` 的 padding-top 加 `!important`，会和打字机模式冲突。
4. **h3–h6 获得焦点时的 `::before` 标签**（`left:-1.64rem`）：主题如果用 `::before` 做装饰，必须覆盖它；`#write` 左 padding 小于约 25px 时标签会被裁掉。
5. **Alert**：它不是 blockquote，blockquote 的规则作用不到它。`[!NOTE]` 标签和正文第一行在同一个 `<p>` 里，中间隔着 `<br>`（推测，需要用 Web Inspector 实测），所以**不能**写 `.md-alert>p:first-child{display:none}`。若要隐藏标题：
   - 导出时标题文字取自 `getComputedStyle(…'::after').content`，设成 `content:none` 有可能导出字面量 "none"（未验证）；
   - 导出 HTML 里的标题是直接写进去的文本，不是伪元素，屏幕样式隐藏不了，需要另写 `body.typora-export .md-alert-text{…}`。
6. **代码块**：CodeMirror 初始化前它只是 `pre.md-fences.mock-cm` 纯文本，所以背景、字体、颜色要写在 `.md-fences` 上，而不只是 `.CodeMirror` 上。**不要**设 `overflow:hidden`，会裁掉挂在底部的语言选择框。12px 圆角加边框画在 `pre.md-fences` 上。`.CodeMirror-lines` 默认有 4px 上下内边距，padding 要合并计算。`pre.md-fences[lang=mermaid|flow|sequence]` 是图表，要排除卡片样式或单独处理。
7. **CodeMirror 默认值**：gutter 右边线 #ddd（codemirror.css 在 base.css 之后加载）、filler 白块 #fff、光标 #000（暗色下看不见）、匹配括号 #0f0 / #f22，全部要覆盖。`.CodeMirror-selected` 带 `!important`。
8. **表格**：要做圆角外框，就得用 `border-collapse:separate; border-spacing:0`，并在 th/td 上逐个设上边线和下边线。外层 `figure.md-table-fig` 是 `overflow-x:auto`，四角裁切靠 th 的 7px 圆角。暗色下 `.ty-table-edit` 要给背景。
9. **hr** 在 `div.md-hr` 里；bootstrap 默认 `hr{border-top:1px solid #eee; margin:20px 0}`，要覆盖。
10. **任务列表**的 input 是 `position:absolute; margin-left:-1.2em`，站点的 `accent-color` 可以直接用。自绘复选框参考 night 主题的 `-webkit-appearance:none` 加 `::before`。
11. **暗色判定**：Typora 按 body 计算背景色的亮度判断明暗，所以 `--bg-color` 必须不透明。单文件自动切换时，`@media (prefers-color-scheme:dark)` 必须写在主题主文件的**顶层**；写在 @import 进来的子文件里推测不会被识别。
12. **`--sidebar-width`** 会被 JS 写成 html 的内联样式，不要假设它是 270px。
13. **专注模式**：非焦点块用 `--blur-text-color !important`，暗色必须改成暗灰。焦点块用 `--text-color`。
14. **没有 `:lang(zh)`**：Typora 不会给 `#write` 加 lang 属性，站点的中文行高规则不会自动生效，要直接写行高。
15. **字重回落**：见 g 节。不要用 `font-weight:360` 或 `520` 直接控制中文。
16. **导出与打印**：`@font-face` 会被剥离。macOS 下用暗色主题直接打印会被拒绝。`@media print` 里应切回亮色变量，行内代码可以加 .5px 边框（站点打印时就是这样）。勾选「不带背景」导出 PDF 时，暗色主题可能被替换成 github 主题（推测）。
17. **mac.css 写死的颜色**：`.btn-primary` #007aff、`.md-toc-item` #4183c4、`sup.md-footnote` 灰底、`pre.md-meta-block` #ccc、`kbd` 白底、`mark` #ff0，都要逐个覆盖。

---

### i. Typora 中无法还原的部分

- **专有字体**：Anthropic Sans/Serif/Mono 和 Anthropicons 图标字体只能找替代（见 g 节）。可变轴 GRAD、opsz 的细节和暗色细化，换成替代字体后只能近似。
- **代码块外壳**：多语言 pill tab、带语言名或 Output 字样的标题栏、悬停出现的复制按钮。标题栏可以用 `pre.md-fences[lang]::before{content:attr(lang)}` 加 border-bottom 粗略模拟（推测，与 CodeMirror 和语言输入框的定位可能冲突），tab 和复制按钮做不出来。
- **Shiki 的语义粒度**：区分控制流和声明关键字（#c586c0 / #569cd6）、Python 关键字参数色、字符串内嵌 token 的 40/60 混色、高亮行（`.line.highlighted`）、diff 注记，这些 CodeMirror 5 都做不到。
- **Callout 的「无标题、图标在首行左侧」布局**：需要绝对定位加隐藏 `<br>`，编辑态 DOM 不稳定，导出 HTML 结构也不同，只能近似。
- **专有组件**：Steps（序号圆加竖线）、内容 Tabs、Accordion、Card、Frame 图片容器、标题旁的锚点按钮，Markdown 都没有对应语法。
- **页面框架**：站点左侧导航和右侧 TOC 同时显示，Typora 侧栏一次只能显示文件树或大纲中的一个。顶栏、面包屑、导语（prose-lead，只能用 `h1 + p` 近似）也无法对应。
- **交互细节**：TOC 指示条的 clip-path 滑动动画、`data-mode` 加 localStorage 的三态主题切换（Typora 只能跟随系统，或在偏好里指定两个主题）。
- **导出一致性**：导出的 HTML 和 PDF 不带主题里的 @font-face，字体会回落到用户系统字体。

---

> **数值核实说明**：所有颜色都沿 var() 链解析到未主题化块和 `:where(:root)` 色阶。`prefers-contrast:more` 下的高对比度 token 已排除。暗色值取自 `[data-mode=dark]` 块，并已确认与 `prefers-color-scheme:dark` 块相同。各研究员结论之间的分歧及核实依据见 conflicts。

## §2 计划审查结论（Typora 源码取证）

```text
failed []

========= typora-internals

## [major/high] 暗色入口的 `@import ... print` 在 HTML/图片导出时会丢掉 media 限定，导出的暗色 HTML 整体变成亮色
FIX: 不要用带 media 的 @import。install.sh 构建时生成 `claude-docs/print-light.css`，内容为 `@media print{ :root{…亮色 token…} }`（可从 tokens-light.css 包一层得到），暗色入口改为 `@import "claude-docs/print-light.css";`，不带 media。也可以直接把两个入口构建成单文件，@media print 写在文件内。import 路径一律加引号：导出正则只认 `['"]…['"]`，`@import url(x.css)` 不会被内联。验证第 6 条要补上「暗色主题导出 HTML 仍为暗色」。

## [major/high] 系统当前是深色模式，Typora 实际显示的是 darkTheme；计划的截图切换方法对不上，亮色主题截不到
FIX: 按「当前生效的是 darkTheme」来改：截亮色时临时写 `darkTheme "Claude Docs"`（或 `useSeparateDarkTheme 0` 再配合 theme），截暗色时写 `darkTheme "Claude Docs Dark"`。截图前用 `defaults read -g AppleInterfaceStyle` 判断该改哪个键。回滚时写回 theme=Github、darkTheme=Night、useSeparateDarkTheme=1。

## [major/high] Typora 给每个代码块都设了 lang 属性，`pre.md-fences[lang]::before` 会给无语言的代码块也画一条空标签栏
FIX: 选择器改为 `#write pre.md-fences:not([lang=""]):not(.md-fences-advanced)::before`，用 Typora 自己加的类来排除图表和数学代码块，不再枚举 lang 值（枚举不覆盖大小写变体、尾随空格和 math）。sample.md 加一个带 info-string 选项的代码块和一个 math 代码块。

## [major/high] 规格 g 节的字体 url 写法放进计划的 claude-docs/fonts.css 后会解析成错误路径，字体静默回落
FIX: 步骤 1 修订规格时把字体路径改为相对 fonts.css 的 `url("fonts/<file>.woff2")`。静态检查增加一项：解析 fonts.css 中的每个 url，确认对应文件在 claude-docs/fonts/ 下存在。实测时在 Web Inspector 里查 `document.fonts`，确认各字体状态为 loaded。

## [major/medium] Typora 不会自动重载主题；重选同一个主题也不会重新加载，计划的「改 → install → 截图」循环缺少刷新步骤
FIX: 在计划里写明刷新方式：(a) 最可靠的是每轮退出并重开 Typora（可用 `osascript -e 'quit app "Typora"'`），开始迭代前一次性征得用户同意整个循环，不要每轮都问；(b) 让用户开启调试模式，用 Web Inspector 实时改样式，确定后再回写源码；(c) 如果用「切换主题再切回」，要先实测能不能拿到新内容，不能默认有效。

## [minor/high] HTML 导出剥离 @font-face 的正则要求右花括号后紧跟换行，否则会把本机绝对路径写进导出文件；PDF 实际会带上字体
FIX: fonts.css 每个 @font-face 单独成块，以 `}\n` 结尾，文件末尾保留换行，不要压缩到一行。静态检查加一条：`grep -c '}$'` 与 @font-face 数量一致。README 的「已知差异」写清楚：HTML 导出会回落到系统字体，PDF 会使用打包字体。

## [minor/high] --mermaid-theme 用 neutral/dark 时 --mermaid-font-family 完全不生效
FIX: 暗色用 `--mermaid-theme: night`（dark 配色，且读取字体变量）。亮色要么接受 neutral 加 sans-serif，要么用自定义值（如 `claude-docs`），同时用 hex 定义 --node-fill、--cluster-fill、--node-text-color；不定义 --node-fill 时 primaryColor 为空，可能报错并回落到 default。

## [minor/high] alert 标题在导出时是普通文本，不走 ::after；标题样式必须写在 .md-alert-text 上，并逐项覆盖 base.css
FIX: 标题的字号、字重、颜色、字距写在 `#write .md-alert-text` 上，`::after` 只调 margin，这样编辑态和导出一致。font-weight 700 按字重策略改为 600。验证中加一项：导出 HTML 里 alert 标题的样式与编辑态一致。

## [minor/high] 用户开着代码块行号（show_line_numbers_for_fence=1），计划的卡片、标签栏和验证都没有考虑行号
FIX: 卡片规则必须带 `#write`（如 `#write pre.md-fences`，特异性 1,1,1），否则左 padding 会被上面两条压掉，而且 mock-cm 状态和初始化后的状态不同，会产生位移。在当前开着行号的状态下实测，检查 gutter 背景和边线、行号颜色、标签栏与行号列的对齐；关闭行号的状态也测一遍。

## [minor/low] --bg-color 放在子文件里，可能赶不上 Typora 只做一次的背景亮度检测
FIX: 把 `:root{--bg-color:…}`（以及 html/body 的 background）直接写进两个入口文件，或者干脆把入口构建成单文件，这也能顺带解决第一条的 print 问题。实测时冷启动 Typora，检查暗色主题下标题栏是否为深色。

## [minor/high] 选择复制安装的理由不成立：WKWebView 可以读整个文件系统，软链接能用
FIX: 复制本身没有问题，可以保留，但要把理由改为「部署产物与源码隔离」。如果想缩短开发循环，可以把 themes/claude-docs、两个入口文件软链接到 项目目录，install 只负责拼 core.css；配合上面的刷新方式，省掉每轮的 rsync。

-- verified_ok:
  * 主题名映射：原生 readTheme 去掉 .css 后用 capitalizedString 处理并把 - 换成空格，claude-docs.css 显示为 "Claude Docs"，claude-docs-dark.css 显示为 "Claude Docs Dark"。偏好里存的是显示名（与现有的 Github/Night 一致）。JS setTheme 用 `replace(/\s*([A-Z])/g,"-$1").replace(/^-/,"").toLowerCase()` 还原为 claude-docs / claude-docs-dark，所以 defaults 写 "Claude Docs" / "Claude Docs Dark" 是对的。
  * 主题枚举不递归：原生用 contentsOfDirectoryAtPath:error: 加正则 `^[^\sA-Z]+\.css`，并用 hasSuffix 排除 .user.css。claude-docs/ 子目录里的 fonts.css、core.css 等不会出现在菜单里，old-themes/ 目录也印证了这一点。
  * 主题 CSS 通过 `<link id="theme_css" href="file://<currentThemeFolder>/<name>.css">` 加载，不是注入 <style>。@import 的相对路径以入口文件所在的主题目录为基准；子文件里的 url() 以子文件自身为基准。
  * 带 media 的 @import 在编辑器和 PDF 导出（forPrint 走 <link>）中都按规范生效，只有 HTML/图片导出的文本内联路径会丢掉 media（见第一条）。
  * pre.md-fences 的 ::before / ::after 没有被 Typora 占用（base/base-control/mac/codemirror.css 里都没有相关规则）。h3–h6 的 md-focus:before 只作用于标题。
  * 语言输入框 `.md-fences .code-tooltip{position:absolute;right:0;bottom:-2.5em;float:right;background:inherit}` 挂在代码块右下角外侧，与顶部的 ::before 标签栏不冲突；计划禁止 overflow:hidden 是正确的。
  * 加载顺序为 base.css → base-control.css → mac.css → codemirror.css → 主题 → base.user.css → {theme}.user.css，主题可以覆盖 codemirror.css 的 gutter 和 filler 默认值。
  * useCustomFontSize 开启时 setTheme 会把 html 的内联 font-size 设为 customFontSize，导出时也带 `font-size:… !important`，所以 html{font-size:15px} 配合 rem 的方案成立。
  * --mermaid-theme 确实存在，从 body 的计算样式读取，转成小写并去掉引号。

========= fidelity

## [major/high] strong、行内 code、链接下划线写死为压平色，在 alert、标题、链接里颜色出错（加粗比正文还浅）
FIX: core 里改用混色，不再引用固定 token：`#write :is(strong,b){color:color-mix(in oklab, currentColor 50%, var(--claude-text-strong))}`、`#write th :is(strong,b){color:inherit}`；`#write code{color:color-mix(in oklab, currentColor 50%, var(--claude-text-strong))}`，彩色 alert 里另外覆盖为 currentColor；`#write a{text-decoration-color:color-mix(in srgb, currentColor 40%, transparent)}`，hover 时改为 currentColor。macOS WebKit 从 Safari 16.2 起支持 color-mix，『core 无字面颜色』这条检查不受影响。`--claude-text-emphasis` 只保留作打印或导出时的回退值。sample.md 补齐对应用例：alert 内加粗、标题内 code、链接内 code、warning 内链接。

## [major/high] 填充和边框 token 若用压平 hex，叠加后会消失：alert 和表头里的行内 code 对比度只有 1.009
FIX: tokens 分两类写。会叠在其他面上的一律用原值 alpha：fill-subtle rgba(11,11,11,.05) / rgba(255,255,255,.05)、fill-hover #0000000d / #ffffff13、fill-selected #0000001a / #ffffff26、border #00000014 / #ffffff0a、border-line、border-strong、mark-bg、warning/danger/accent/success-bg。只有 --bg-color、--side-bar-bg-color、surface-code、surface-popover 用不透明 hex。补上 `#write th kbd{background:transparent}`。验证第 1 条的 grep 再加一条：fill-* 和 border-* 的取值必须带 alpha。

## [major/high] `pre.md-fences[lang]` 会命中所有代码块（无语言时 lang 为空串）；图表和数学块应按 class 排除；标签栏的字体与文案没给定
FIX: 选择器改为 `#write pre.md-fences:not([lang='']):not(.md-fences-advanced)::before`。卡片的排除条件也换成 `.md-fences-advanced`：关掉图表开关后 mermaid 会回到普通代码，此时仍应显示卡片。标签样式明确写出：`font:400 .8rem/1.0625rem var(--claude-font-sans); font-variation-settings:normal; color:var(--claude-text); padding:4px 16px; margin:-16px -16px 16px; border-bottom:1px solid var(--claude-border)`。常见语言用 content 做映射：python→Python、typescript/ts→TypeScript、javascript/js→JavaScript、json→JSON、bash/sh/shell→Shell、yaml→YAML、html→HTML、css→CSS、sql→SQL、go→Go；text 和 plaintext 不显示；其余回落到 attr(lang)。HTML 的 lang 属性选择器本身大小写不敏感。

## [major/high] 用户开着代码块行号，计划只给行号配了色，没处理行号对卡片内边距的影响；规格对 CodeMirror 内边距的描述也不对
FIX: 修正规格：上下方向不用扣 4px；左右方向要么把 `.cm-s-inner .CodeMirror-line` 的 padding 设为 0，要么卡片左右 padding 改为 12px，这样文字起点才是站点的 16px。core 里给 `.md-fences-with-lineno` 单写一支：卡片 padding-left 8px，gutter 右对齐、宽约 2rem，行号与代码间距约 1rem（用 linenumber 的 padding-right 或 gutters 的 margin-right 实现），并让 mock-cm 状态的左内边距与初始化后一致。验证时 sample 和截图在「行号开/关」×「自动换行开/关（#write.fences-no-line-wrapping）」四种组合下各跑一遍；只有「无行号」的截图能直接和原站比。

## [major/medium] `font-variation-settings` 会继承，暗色正文的 "wght" 360 会把 Typora 自带的粗体元素压细
FIX: 不要在 `#write` 或 p 这类容器上设 font-variation-settings。把每个粗体元素的轴值列出来单独写，例如 `#write :is(.md-alert-text,.md-def-name,.md-toc-h1 .md-toc-inner,dt,summary,b,strong){font-variation-settings:var(--claude-fvs-strong)}`，标题内的 strong 用标题轴值或更高的值。静态检查加一条：base.css 和 base-control.css 中所有作用于 #write 内、font-weight≥600 的选择器，在主题里都要有对应的轴值。sample.md 补 alert 标题、[TOC]、脚注定义，并在暗色下截图检查。

## [major/medium] 本机按家族名解析的苹方是可变字体（wght 100–600），「font-variation-settings 只影响拉丁字形」这个研究前提可能不成立
FIX: 在步骤 3 之前加一个小实测：临时主题里只放一段中文，分别设 font-weight 400/520/600 和 font-variation-settings "wght" 360/500，截图比较笔画粗细。如果中文确实跟着变，有两个选择。(a) 接受和原站一样的行为（原站也是这套轴值加苹方回落），但单独调高 strong 和 th 的轴值（例如亮 600 / 暗 560），保证中文强调看得出来。(b) 用 @font-face 别名把中文钉到静态面：`@font-face{font-family:'ClaudeDocs CJK';src:local('PingFangSC-Regular');font-weight:100 449;unicode-range:<CJK 与全角标点>}`，Medium 对应 450–549，Semibold 对应 550–900，在字体栈里排在 'PingFang SC' 之前。静态面不受 font-variation-settings 影响。

## [major/high] 漏了站点根元素上的 `font-synthesis:none`，中文 *强调* 会被合成伪斜体
FIX: 在 `html`（或 `#write` 和 `#typora-source .CodeMirror`）上设 `font-synthesis:none`，WebKit 支持这个属性。sample.md 增加中文 `*强调*`、`***粗斜***`、行内 code 加粗、斜体 code 等用例，截图确认中文保持直立。

## [major/medium] 行高放大到 1.6 后，其余间距照搬站点会把节奏压扁；建议数值如下
FIX: 引入一个变量 `--claude-flow`，建议取 1.125rem（≈16.9px，即 1rem × 1.6/1.4 取整），所有间距按站点系数从它派生。段落以及 pre、figure、blockquote、.md-alert 的上间距 = 1×flow = 1.125rem；h1 = 3×flow = 3.375rem，h2 = 2.5×flow = 2.8125rem，h3 = 2×flow = 2.25rem，h4–h6 = 1.667×flow ≈ 1.875rem；标题后第一个块 = .667×flow = .75rem；列表、表格、hr 之后 = 2×flow = 2.25rem；alert 和 blockquote 内部块间距 = .75×flow ≈ .85rem。列表项间距不套系数，取 .5rem（7.5px），可保持 1.83 的项间/行间比。alert 行高改为 1.6（14px 时为 22.4px）；表格 th/td 行高改为 1.5（22.5px，接近站点中文的 22px）。h1/h2 的 1.25 保持不变，如果中文标题常换行，可以放到 1.3。截图迭代时只调 --claude-flow 这一个值。

## [minor/high] 暗色对比度：代码卡片几乎看不出来，mark 和搜索命中上的正文不达标，代码里的选区偏弱
FIX: 只在暗色下做小幅偏离原站的调整：代码卡片外框、标签栏分割线、表格外框改用 #ffffff14（8%，对页面 1.24，对卡片 1.27），hr 等页面级细线保持原值；`#write mark` 和搜索命中加 `color:var(--claude-text-strong)`；`.cm-s-inner .CodeMirror-selected` 在暗色下用 #264f78，正文选区仍用 #1d3755。alert 底色保持原站值，只有截图里确实看不出边界时，才把暗色 neutral 底升到 #ffffff12。README 的「与原站差异」里写明这几处。

## [minor/high] base.css 默认带下外边距，Typora 又给 hr 和表格套了一层容器，规格里的相邻选择器需要按 Typora 结构重写
FIX: 在 10-base.css 开头统一把下外边距清零：`#write :is(p,h1,h2,h3,h4,h5,h6,figure,blockquote,ul,ol,pre,.md-alert,.md-math-block,.md-rawblock,.md-htmlblock,.md-toc,.footnotes-area){margin-bottom:0}`，li 内的 p 和 blockquote 也一起处理。「之后 2×flow」写成 `#write :is(ul,ol,figure.md-table-fig,.md-hr) + *`。首元素写成 `#write > :first-child, #write > pre.md-meta-block:first-child + *{margin-top:0}`，覆盖有 YAML front matter 的文档。标题后选择器里要包含 figure.md-table-fig、.md-alert、.md-math-block。

## [minor/medium] 漏了 `<details>`/`<summary>`：研究结果里有数值，规格没写进去
FIX: 在 30-blocks.css 加上 `#write details` 和 `summary` 的样式（边框用 alpha 形式的 border token，summary 的字重沿用 strong 的轴值处理），sample.md 加一个折叠块用例。

-- verified_ok:
  * 抓取 tool-use/overview 抽查，结果只在内存中分析：引用的 4 份 CSS 与 prompt-caching 页相同；Prose 同样是 data-prose-font=sans、data-prose-heading-font=serif、data-prose-spacing=lg，标题为衬线；html 只有 data-theme=claude、没有 data-cds-theme，确实走未主题化中性灰；2 个 callout 都是 neutral Aside（bg-surface-1、ground-fill-banner-neutral、无边框、无标题行，只有图标加正文）；4 个代码卡片都是 `overflow-hidden rounded-card border bg-surface-2`，都带头部（tab 或 Output、JSON 标签）。规格结论在这一页同样成立
  * 规格「行内 code 屏幕上无边框」正确：`--_inline-code-kept-line:.5px` 只在 `@media print,(forced-colors:active)` 下定义；facet-code 说屏幕上有 0.5px 边框是错的
  * hr 用 1px 正确：`--cds-toolbar-line:1px`，`max(1px,.5px)` 结果为 1px
  * 普通 Markdown 表格在站点上是不带 class 的 `<table>`，docs-table 只用于定价类特殊表格，规格的表格数值适用
  * Typora 中 alert 的 DOM：div.md-alert.md-alert-{type}；标题是首个 `<p>` 里的 span.md-alert-text，后面跟 md-softbreak（.md-p 为 pre-wrap，所以显示为换行）；导出时 div 额外带类型类（如 note），标题文字取自 `getComputedStyle(::after).content`
  * Typora 表格 DOM 是 figure.md-table-fig > table.md-table，首行放在 thead，单元格内容包在 span.td-span 里，单元格内没有块级间距问题
  * base.css 中 `*{box-sizing:border-box}`，所以 #write max-width 896px 已包含左右各 32px 内边距，正文列是 832px
  * 选区色和 mark 色的压平计算正确：#257de0 25% 叠白为 #c9dff7，30% 叠 #191919 为 #1d3755；#fbb315 33% 叠 #191919 为 #644c18
  * 正文和链接对比度都达标：亮色 #666/#fff 5.74，暗色 #9c9c9c/#191919 6.40，链接 7.01 / 7.29；各 alert 文字对各自底色都在 5.5 以上

========= cjk-fonts

## [major/high] 苹方在本机 WebKit 里是连续字重；font-weight:600 加 font-variation-settings 会把轴值同时作用到中文，并触发合成粗体
FIX: 有两种改法，任选其一：

(A) 最简：完全不用 font-variation-settings 调 wght，直接写目标字重：h 520 / 暗 480，strong 500 / 460，th 580 / 540，正文 400。拉丁字体精确落到这些值，中文按同一数值连续插值（520 介于 Medium 和 Semibold 之间）。这些值都小于 600，不会触发合成粗体。暗色正文想让拉丁用 360、中文保持 400，就用下面 B 的别名法。

(B) 想保留「中文 600、拉丁 520」：用同一个 woff2 声明「单值字重」的别名 family，再关掉字重合成。这个写法已在 WebKit 实测通过：拉丁墨量与 520 完全相同（6384.1），中文墨量与真 600 完全相同（9881.5），没有合成粗体。
@font-face{font-family:"ClaudeDocs Serif H520";src:url("./fonts/ss4-latin.woff2") format("woff2");font-weight:520;unicode-range:…}
@font-face{font-family:"ClaudeDocs Serif H480";…;font-weight:480}
@font-face{font-family:"ClaudeDocs Inter S500";…;font-weight:500}
#write h1{font-family:"ClaudeDocs Serif H520","PingFang SC",…;font-weight:600;font-synthesis-weight:none}
font-synthesis-weight:none 必须写：不写的话，拉丁字体会被合成加粗（实测拉丁墨量 8763、宽度多 5%）。只写这一个 longhand，不要写 font-synthesis:none，以免中文 em 失去合成斜体。亮色和暗色在 tokens 里切换 family 名即可，字体文件不增加。

另外，把「研究结论：直接写 520/360 会让苹方落到 Semibold/Light」从规格 g 节和 15 号坑里删掉。

## [major/high] font-variation-settings 会继承，并压过所有后代元素的 font-weight，Typora 自带的粗体元素会变细
FIX: 不要在 #write 或 body 上设 font-variation-settings。最好按上一条整体放弃用 wght 轴控制字重。如果坚持用轴，就只在叶子选择器（p、li、td 等）上设，并给所有 font-weight≥600 的元素统一回写：#write :is(strong,b,th,dt,summary,.md-alert-text,.md-toc-h1 .md-toc-inner,.md-blockmeta){font-variation-settings:var(--claude-wght-strong)}。同时在 grep 检查里加一条：core.css 中每个 font-weight 规则都要有对应的 fvs，否则报错。

## [major/high] 排除 unicode-range 不能让引号变成全角：苹方的“”‘’和 · 默认是比例宽度，排除 ‘’ 反而会把英文撇号弄坏
FIX: Inter 和 Source Serif 4（正体、斜体）latin 子集的最终 unicode-range 如下。它排除 · — “ ” …，保留 ‘ ’，好让英文撇号继续由拉丁字体渲染：
U+0000-00B6, U+00B8-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-2013, U+2015-201B, U+201E-2025, U+2027-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD

latin-ext 保持原样。

要让“”真正变成全角，需要再加一个专用 face（WebKit 支持 @font-face 的 font-feature-settings 描述符和 local()，实测 “ 宽度为 100）：
@font-face{font-family:"ClaudeDocs CJK Quote";src:local("PingFangSC-Regular");font-weight:400;unicode-range:U+201C-201D;font-feature-settings:"fwid" 1}
@font-face{…;src:local("PingFangSC-Medium");font-weight:500;…}
@font-face{…;src:local("PingFangSC-Semibold");font-weight:600;…}
把它放在 sans 和 serif 两个栈的最前面（mono 栈不放）。不要在元素上写 fwid，那样会作用到所有回落到苹方的字符。

在 README 里写明这个代价：英文里的“quoted”也会变成全角，开引号前会出现大空隙。如果用户不能接受，就只排除 …—（以及可选的 ·），接受“”约 0.54em 的苹方比例宽度。

## [minor/medium] 苹方排到 -apple-system 前面后，箭头、数学符号、希腊字母会落到苹方渲染，箭头变成 1em 宽
FIX: 有两种办法：
(1) 备选路径改成主路径：从 rsms/inter 上游的可变字体用 pyftsubset 自己做子集，在 latin 之外加上 U+0370-03FF、U+2190-21FF、U+2200-22FF（体积增加有限）。注意自做子集要保留 fvar 的 opsz 和 wght 轴。
(2) 或者在栈里苹方之后、-apple-system 之前插一个只覆盖这些区段的 @font-face，例如 src:local(".AppleSystemUIFont") 或 local("SF Pro Text")，unicode-range 设为 U+2190-21FF, U+2200-22FF, U+0370-03FF。这条要实测 local() 能否命中。
在样例文档里加一行「A → B，x ≤ y，α/λ」作为回归用例。

## [minor/medium] size-adjust 没进计划；按实测字高，Inter 建议 96%，Source Serif 4 建议 107%，不需要额外调基线
FIX: 在 fonts.css 的 Inter（正体和斜体、latin 和 latin-ext）@font-face 里加 size-adjust:96%，Source Serif 4 加 size-adjust:107%，Plex Mono 不加。在实测迭代步骤里加一项：中英混排标题和正文各截一张图，目视确认大写字母高度接近汉字字面的约 77%。注意 size-adjust 也会缩放 ascent/descent，凡是 line-height:normal 的地方（例如 Typora UI 中借用正文字体栈的部件），行高会跟着变。

## [minor/high] Plex Mono 是静态字体，会让「有 fvar 轴」的校验失败；字体总体积已接近 1MB
FIX: fetch-fonts.sh 的校验按家族区分：Inter 和 Source Serif 4 断言 fvar 同时含 wght 和 opsz，Plex Mono 断言 OS/2.usWeightClass 分别为 400/500/600。URL 从 CSS 响应里解析，不要写死（当前版本号分别是 v20、v15、v23）。如果想给体积留余量，可以去掉 Source Serif 4 斜体的 latin-ext（110 KB），标题里出现带变音符号的斜体字母概率很低。

## [minor/medium] antialiased 会让中文正文明显变细；Typora 的 base.css 已经全局设了 antialiased，计划里再写一遍并没有效果
FIX: 不改用户定下的色值，改用平滑方式补偿：亮色主题写 #write{-webkit-font-smoothing:auto}，必须显式覆盖 base.css；代码块和 UI 可以继续用 antialiased。暗色主题保留 antialiased，避免浅色字在深底上发虚，但把正文 token 提到约 #a8a8a8（WCAG 7.39，APCA −53.9）。如果坚持 #9c9c9c，就改用 auto。在验证步骤 4 的像素取样里加一项：对比中文段落笔画核心的灰度，不能只取背景和 token 色。

-- verified_ok:
  * Google Fonts CSS2 API 用 Chrome UA 可以访问（经本机代理）。Inter 的 ital、opsz、wght，Source Serif 4 的 ital、opsz、wght，以及 IBM Plex Mono 的 400/500/600 正体和 400 斜体都能拿到，latin 和 latin-ext 两个子集的 woff2 都能下载
  * 「PingFang SC 排在 -apple-system 之前」这个顺序是必要的。如果走 system-ui 回落链，中文会落到可变的 .PingFangUITextSC（wght 100–900），而它会响应 font-variation-settings：sys400 加 'wght' 200 时墨量从 8318 降到 4684。显式写 PingFang SC、且字重为 400 时，fvs 不会影响中文
  * 暗色正文用 400 加 "wght" 360 不会让中文变细：WebKit 在字重 400 时选中静态的 Regular（墨量相同，都是 8386.6 或 4932.2）。不过这依赖 AssetsV2 里的静态苹方资产存在
  * Inter 与苹方的 em dash 都是 1em 且首尾相接，「——」不会断开。按计划排除 U+2014 后，衬线标题里的「——」实测宽 2em
  * 这个 WebKit 版本支持以下特性：unicode-range、size-adjust（实测 1.5 倍）、@font-face 的 font-feature-settings 描述符、按 family 名或 PostScript 名的 local()、font-synthesis-weight。不支持 @font-face 的 font-variation-settings 描述符（解析时被丢弃）
  * 拉丁 web 字体（font-weight 描述符为 100 900 区间）在 font-weight 600 加 fvs 时不会被合成加粗，问题只出在苹方
  * 中英混排的基线和垂直居中不需要额外调整：Inter 和 Source Serif 4 的行盒中心与汉字中线（0.357em）相差都在 0.02em 以内
  * Typora 编辑页 index.html 写的是 <html lang="en">，所以 :lang(zh) 规则不会生效。计划直接写中文行高 1.6 是对的
  * 实验文件都在 /tmp/claude-docs-recon/extra/（t1.html、t2.html、pf-weights2.png、t1.png、gf/*.woff2），没有改动 Typora 偏好和主题目录

========= verification

## [major/high] 系统外观当前是深色，计划的亮/暗截图切换方法会截错主题
FIX: 按当前深色外观重写步骤：拍亮色图时临时设 `darkTheme "Claude Docs"`（或 `useSeparateDarkTheme -bool false` 加 `theme "Claude Docs"`）；拍暗色图时设 `darkTheme "Claude Docs Dark"`。每次切换都按「退出 → defaults write → 启动」执行。最终状态设为 theme="Claude Docs"、darkTheme="Claude Docs Dark"、useSeparateDarkTheme=1。回滚清单加上 useSeparateDarkTheme，原值为 1。执行前先用 `defaults read -g AppleInterfaceStyle` 确认外观，不要假设是亮色。

## [major/high] `@import ... print` 在 Typora 导出中会丢掉 media 条件，暗色主题导出的 HTML 会变成亮色
FIX: 不要用带 media 条件的 @import 来实现打印回退。改为由 install.sh 生成 `claude-docs/tokens-print.css`，内容是 `@media print { :root { …亮色 token… } }`（直接用 tokens-light.css 的声明体包一层），暗色入口用不带 media 条件的 `@import "claude-docs/tokens-print.css";` 引入。这样内联后 @media print 仍然保留：导出的 HTML 在屏幕上保持暗色，PDF 打印时是亮色。也可以直接在 install 时把入口构建成单文件，并把 print 块写在文件内。验证 6 增加一条：用暗色主题导出 HTML，在浏览器里确认屏幕上是暗色。

## [major/high] `screencapture -l` 只能截到窗口可见的第一屏，sample.md 的大部分内容截不到，且代码块是滚动到可见时才渲染
FIX: 把样例拆成若干个每个不超过一屏的文件（如 preview/01-typography.md、02-code.md、03-blocks.md、04-alerts.md、05-diagrams.md、06-prompt-caching.md），用一条 `open -a Typora preview/0*.md` 全部打开，再按窗口标题逐个截图。每次截图前等 2–3 秒，让 CodeMirror 模式、MathJax 和 mermaid 渲染完成。如果坚持用单文件，需要先征得用户同意，再用 System Events 或 CGEvent 发送 Page Down 或滚轮事件，每次滚动后等待再截图。

## [major/high] Typora 有多个 CG 窗口，并且会恢复上次的文档，按 owner 取窗口 ID 会截到空白条或别的文档
FIX: 选窗口时依次过滤：`kCGWindowOwnerName == "Typora"`、`kCGWindowLayer == 0`、`kCGWindowIsOnscreen` 为真、`kCGWindowName` 等于目标文件名（如 "02-code.md"），找不到就报错退出，不要退而取第一个。用 `kCGWindowListOptionOnScreenOnly` 来减少隐藏窗口。当前 `CGPreflightScreenCaptureAccess()` 返回 True，kCGWindowName 能拿到；如果以后权限丢失，标题字段会消失，这时应当报错，而不是去猜窗口。

## [major/high] 原站全页截图高约 22.7k px、DPR 为 1，没法用来目视对照，倍率也和 Typora 的 2x 截图对不上
FIX: 不再依赖全页图。写一个小脚本，最好用 Python，命令是 `uv run --with playwright==1.62.0`，复用缓存的 chromium-1234。设置 `deviceScaleFactor=2`、`viewport 1440×900`、`color_scheme`，对 h1 加首段、带链接的段落、第一个代码块、表格、callout 分别做 `locator.screenshot()`。如果只用 CLI，就加 `--device "Desktop Chrome HiDPI" --viewport-size "1440,900"`（device 先应用，viewport 随后覆盖，DPR 为 2），并去掉 `--full-page`。注意这个 device 的 UA 是 Windows，站点会因此去掉 `data-mac`，影响 `.mac:hidden` 元素，所以要再加 `--user-agent` 传 Mac Chrome UA。

## [minor/high] 迭代时重新 install 后正在运行的 Typora 不会重新加载主题，每轮都要重启
FIX: 开始时向用户一次性申请「迭代期间可以反复退出、重启 Typora」，或者请用户先关闭自己的文档。快速迭代改在 Playwright WebKit 中进行（下一条），Typora 只用来做阶段性确认，每次确认都按「退出 → install → 启动 → 等待 → 截图」执行。

## [minor/medium] 有比 screencapture 更可靠的路线：用 Playwright WebKit 搭测试页做快速迭代，再用 Typora 自带的 Web Inspector 精确核对
FIX: 在 preview/ 下放一个测试页 harness.html：按 Typora 的顺序 link 上述 app 自带 CSS 和主题入口，body 用 Typora 导出的 sample HTML 中的 `#write` 部分（去掉 `typora-export` class）。用 `uv run --with playwright==1.62.0` 驱动 WebKit 做 2x 元素截图，迭代时不需要屏幕录制权限，也不用重启 Typora。最终确认在 Typora 内完成，并请用户打开 Help 菜单中的 Enable Debug，用 Inspect Element 核对字体实际命中（苹方与 Inter 按 unicode-range 分流）、font-variation-settings 和颜色计算值，代替像素取样。

## [minor/medium] Pillow 直接读 screencapture 的 PNG，得到的是显示器色彩空间的值，与 sRGB token 对不上
FIX: 取样前先转换色彩空间：`sips -m "/System/Library/ColorSync/Profiles/sRGB Profile.icc" in.png --out in-srgb.png`，或在 Pillow 里用 `ImageCms.profileToProfile` 加嵌入的 icc_profile 转成 sRGB。颜色是否正确优先用 Web Inspector 的 computed value 判断，像素取样只做粗略检查。

## [minor/high] csstree-validator 对计划用到的现代语法没有误报，但对 @page margin 等会误报，也查不出选择器拼写错误
FIX: 运行 `timeout 60 npx -y csstree-validator -r json claude-docs/ claude-docs*.css`，用 allowlist 过滤上述已知误报后再判断失败。另外加一项真实引擎检查：用 Playwright WebKit 加载主题入口，遍历 styleSheets（包括 CSSImportRule.styleSheet），统计每个文件的 cssRules 数量，和源码里的规则数（或 csstree AST 的 Rule 节点数）对比，数量不一致就说明有规则被 WebKit 丢弃。

## [minor/high] Playwright 命令应固定版本：不带版本号会联网把 npx 缓存升级到 1.65.1
FIX: 固定版本，命令示例：`timeout 120 npx -y playwright@1.62.0 screenshot --device "Desktop Chrome HiDPI" --viewport-size "1440,900" --color-scheme dark --wait-for-timeout 2500 --user-agent "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36" https://platform.claude.com/docs/en/build-with-claude/prompt-caching /tmp/claude-docs-recon/shots/dark.png`。如果写脚本，用 Python：`uv run --with playwright==1.62.0`，用户 venv 中已有 1.62.0 驱动，对应 chromium-1234 和 webkit-2336。

-- verified_ok:
  * 原站在 headless 下可以正常访问：curl 使用 HeadlessChrome UA 返回 HTTP 200（server: cloudflare，cf-cache-status: BYPASS，没有 challenge）；用缓存的 chromium-1234 实测，status 200，没有 challenge iframe，也没有弹窗，document.fonts.status 为 loaded
  * --color-scheme dark 对原站有效：站点脚本在没有 localStorage 时设 data-mode=system，CSS 用 `@media screen and (prefers-color-scheme:dark){:where([data-mode=system]) …}`；实测 body 背景为 rgb(25,25,25)，即 #191919
  * 主题显示名映射正确：Preferences.js 用 `replace(/(^|-|_)(\w)/g,…)` 把 claude-docs 显示为 "Claude Docs"；main.js 的 setTheme 在 macOS 上用 `e.replace(/\s*([A-Z])/g,"-$1").replace(/^-/,"").toLowerCase()` 把 "Claude Docs Dark" 映射为 claude-docs-dark.css，入口以 `file://`+currentThemeFolder 加载，@import 的相对路径以主题目录为基准
  * 导出 HTML/PDF 时，@import 的 .css 会被递归读入并内联（问题只在丢掉 media 条件和剥掉 @font-face，见发现 2）
  * --bg-color 必须不透明的判断正确：setTheme 读取 `getComputedStyle(document.body).backgroundColor`，值全为 0 时回退为 [255,255,255,0]，再通过 window.setBackground 交给原生代码
  * 自定义字号会覆盖主题的 html 字号：setTheme 中 `document.body.parentElement.style.fontSize = customFontSize+"px"` 是内联样式，主题用 rem 时会跟着缩放
  * Typora 正在运行，并打开着用户正在编辑的文档，计划写的「先请用户保存并同意退出」是必要的；Typora 没有沙盒（偏好文件在 ~/Library/Preferences/abnerworks.Typora.plist），按「退出 → defaults write → 启动」的顺序修改是稳妥的
  * 截图权限已具备：终端宿主是 /System/Applications/Utilities/Terminal.app（父进程链为 zsh → claude → -zsh → login → Terminal），`CGPreflightScreenCaptureAccess()` 返回 True，CGWindowList 能拿到 kCGWindowNumber、owner 和 kCGWindowName；辅助功能 `AXIsProcessTrusted()` 也返回 True
  * Playwright 浏览器缓存可以复用：1.62.0 对应 chromium 和 headless-shell 1234 及 webkit-2336，1.65.1 对应 1255 及 webkit-2388，都已缓存，并带 INSTALLATION_COMPLETE 标记；screenshot 命令本身不会触发浏览器下载
  * csstree-validator 对 color-mix、oklab、:is、:where、@import print、var() 用在 font-variation-settings、::highlight 都没有误报，WebKit 26.5 中 CSS.supports 对这些特性也都返回 true（但 text-spacing-trim 返回 false）
```
