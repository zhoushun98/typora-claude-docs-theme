---
title: Claude Docs 主题样例
author: Typora Theme
date: 2026-11-27
tags: [typora, theme, claude-docs]
---

## 杂项元素

[TOC]

### 脚注

提示缓存的生命周期从请求开始时计算[^ttl]，而不是从响应结束时计算。English footnote reference here[^note].

### 数学公式

行内公式：缓存读取成本为 $c_r = 0.1 \times p_{\text{in}}$，并且满足 $x \le y$、$\alpha / \lambda < 1$。

块级公式：

$$
C_{\text{total}} = \sum_{i=1}^{n} \left( t_i \cdot p_{\text{in}} \right) + 1.25\, t_w \cdot p_{\text{in}} + 0.1\, t_r \cdot p_{\text{in}}
$$

[^ttl]: 例如响应耗时 4 分钟时，后续请求需要在约 1 分钟内发出才能命中，参见 [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)。
[^note]: A footnote with **bold** text and `inline code`.
