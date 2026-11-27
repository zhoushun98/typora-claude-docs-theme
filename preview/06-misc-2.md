## Mermaid 流程图

图表块不画代码卡片，也不显示语言标签栏：

```mermaid
flowchart LR
    A[发送请求] --> B{前缀已缓存？}
    B -- 是 --> C[读取缓存]
    B -- 否 --> D[完整处理并写入缓存]
    C --> E[返回响应]
    D --> E
```

## 折叠块 details

默认收起：

<details>
<summary>展开查看：缓存命中的判定条件</summary>
<p>只有当请求前缀与已缓存内容<strong>逐字节一致</strong>时才会命中，<code>tools</code>、<code>system</code>、<code>messages</code> 按顺序参与比较。</p>
</details>

默认展开：

<details open>
<summary>Why is my cache not being hit?</summary>
<p>Check that the prefix is identical across requests and that the request starts within the cache lifetime. See <a href="https://platform.claude.com/docs/en/build-with-claude/prompt-caching">Prompt caching</a>.</p>
</details>
