# 一级标题：Claude Docs 风格排版

Claude Docs 的正文以中性灰为基调：标题用衬线体，正文用无衬线体，中文回落到苹方（PingFang SC）。我们在 Typora 里复刻这套“克制而清晰”的风格——行高 1.6、段间距约 17px，代码块是 12px 圆角的白卡片……英文单词如 prompt caching、context window 夹在中文里，也要保持舒适的节奏；数字 1,024 tokens 与 15px、1.25× 混排时同样如此。正如一句老话所说：“Don't repeat yourself.” It’s simple, but it works.

第二段用来观察段间距：标点挤压是否正常，例如「直角引号」、『双直角引号』、《书名号》、（全角括号）以及顿号、分号；冒号：和问号？感叹号！

## 二级标题与 `cache_control` 行内代码

行内样式：*中文强调 emphasis*、**中文加粗 bold**、***粗斜体 bold italic***、~~删除线 strikethrough~~、==高亮 highlight==，以及快捷键 <kbd>⌘</kbd> + <kbd>K</kbd>、<kbd>⌥</kbd> + <kbd>⇧</kbd> + <kbd>F</kbd>。代码与强调的组合：**加粗里的 `max_tokens`**、*斜体里的 `ttl`*。

### 三级标题：链接 `links`

普通链接：[Claude 开发者文档](https://platform.claude.com/docs)；链接内含代码：[`cache_control` 参数说明](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)；英文链接：[Prompt caching guide](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#how-prompt-caching-works)。

#### 四级标题与 **加粗**

符号与希腊字母：A → B，x ≤ y，α/λ，以及 a ≠ b、n ≥ 0、± 0.5、−1、×2、°C。

##### 五级标题 Heading 5

五级标题字号为 .875rem，与六级相同，颜色为 text-strong。

###### 六级标题 Heading 6

六级标题的颜色回到正文灰（`--claude-text`），用来和五级做对比。
