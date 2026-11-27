## 引用与分隔线

引用块左侧是 4px 的浅灰竖线，没有背景色，文字保持正文灰：

> 提示缓存（prompt caching）让 API 从提示的特定前缀处继续处理，显著降低重复任务的耗时与成本。The cache has a 5-minute lifetime by default.
>
> 引用内的行内代码：把 `cache_control` 设为 `{"type": "ephemeral"}` 即可开启；引用内的**加粗**与[链接](https://platform.claude.com/docs)。
>
> > 嵌套引用：缓存命中要求前缀**逐字节一致**，哪怕只改了一个空格也会重新写入。
>
> 引用内的代码块：
>
> ```python
> response = client.messages.create(model="claude-opus-5-5", max_tokens=1024)
> print(response.usage.cache_read_input_tokens)
> ```

分隔线上方的段落。下面是一条 1px 的水平分隔线，它之后的块上间距为 2 倍 flow：

---

分隔线下方的段落：观察 hr 前后的间距是否对称、线色是否为 `--claude-border-line`。
