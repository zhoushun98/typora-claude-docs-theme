## 提示框（GitHub alert）

> [!NOTE]
> 提示缓存对**所有在售 Claude 模型**可用，详见 [Supported models](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#supported-models)。在请求顶层加上 `cache_control` 即可开启自动缓存。

> [!TIP]
> 想让多轮对话自动受益，可以这样做：
>
> - 使用自动缓存，断点会随对话增长自动后移
> - 把不变的 `system` 提示和 `tools` 放在最前面
> - 用 `usage.cache_read_input_tokens` 确认是否命中

> [!IMPORTANT]
> 缓存键基于完整前缀：`tools` → `system` → `messages`。**任何一处改动**都会让其后的缓存失效，请把会变化的内容放在最后。

> [!WARNING]
> 默认生命周期只有 **5 分钟**，并且从请求开始时计时。若需要更长时间，请改用 [1 小时缓存](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#1-hour-cache-duration)：
>
> - 写入价格为基础输入价格的 2 倍
> - 读取价格不变

> [!CAUTION]
> 不要在缓存前缀里放入时间戳、随机 ID 等每次都会变化的内容，例如 `datetime.now()`，否则每次请求都会重新写入缓存并按 ~~0.1 倍~~ **1.25 倍**计费。
