## 列表

无序列表（三层嵌套，标记依次为 disc → circle → square）：

- 第一层：启用提示缓存后，系统会检查请求前缀是否已被缓存；这一项故意写得很长，用来观察换行后的悬挂缩进是否和首行文字对齐。
  - 第二层：命中缓存时直接读取 `cached prefix`
    - 第三层：读取价格为基础输入价格的 **0.1 倍**
    - 第三层：缓存生命周期默认为 5 minutes
  - 第二层：未命中时完整处理并写入缓存
- 第一层：English item with a [link](https://platform.claude.com/docs) and `inline code`

有序列表（decimal → lower-alpha → lower-roman）：

1. 准备请求体，确定 `tools`、`system`、`messages` 的顺序
2. 在需要缓存的位置添加断点
   1. 自动缓存：在请求顶层加一个字段
   2. 显式断点：在具体内容块上标注
      1. 最多 4 个断点
      2. 断点之前的内容必须完全一致
3. 发送请求并检查 `usage` 中的缓存字段

任务列表：

- [x] 编写 tokens-light.css 与 tokens-dark.css
- [x] 完成正文排版（标题、段落、行内元素）
- [ ] 代码块卡片与语法高亮
- [ ] 在 Typora 中截图并与原站逐项对照
