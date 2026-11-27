# Claude Docs 风格 Typora 主题设计规格（Typora 1.14.15 / macOS）

> 依据：文档内容页（prompt-caching）中 `div[data-cds=Prose][data-prose-font=sans][data-prose-heading-font=serif][data-prose-spacing=lg].prose.docs-prose` 这条样式分支，以及页面实际生效的「未主题化」token 块 `.cds-root:not(:is([data-cds-theme],…))`。站点 html 上的 `data-theme="claude"` 在 4 份 CSS 里都没有匹配规则，所以页面实际是**中性灰**配色，不是 Claude 暖米色。
> 数值约定：「原值」指站点 CSS 原文（多为 hex8 或 rgba），「hex」指叠在对应底色上压平后的结果。写主题时，叠在可变底色上的边框和填充建议直接用原值；`--bg-color` 这类必须不透明的变量用 hex。凡标「推测」的项，站点上没有实例或属于设计取舍。

---

## a. 设计意图

整体是克制的中性灰白阅读界面：白底（暗色 #191919），正文用中灰无衬线，标题用近黑衬线，链接是蓝色并配半透明下划线。callout、表头、行内代码用无边框的 5% 灰填充，代码块是 12px 圆角加 1px 发丝边框的白卡片，品牌陶土色基本不出现。

---

## b. 主题变量表（亮色 / 暗色）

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

## c. 排版规格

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

## d. 语法高亮映射（站点 Shiki → Typora CodeMirror 5 的 `.cm-s-inner .cm-*`）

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

## e. Callout → Typora alert 映射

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

## f. Typora UI 配色建议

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

## g. 字体方案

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

## h. Typora 必须覆盖的选择器与坑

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

## i. Typora 中无法还原的部分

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
