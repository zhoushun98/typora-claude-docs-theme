## 代码块（二）

TypeScript：

```typescript
import Anthropic from "@anthropic-ai/sdk";

interface CacheUsage {
  cacheReadTokens: number;
  cacheWriteTokens?: number; // 可选：首次写入
}

export async function ask<T extends string>(prompt: T): Promise<CacheUsage> {
  const client = new Anthropic();
  const res = await client.messages.create({ model: "claude-opus-5-5", max_tokens: 1024, messages: [{ role: "user", content: `问：${prompt}` }] });
  return { cacheReadTokens: res.usage.cache_read_input_tokens ?? 0 };
}
```

无语言代码块（不显示标签栏）：

```
请求 1：System + User(1)            → 写入缓存
请求 2：System + User(1) + User(2)  → 读取前缀，写入增量
```

超过 120 字符的长行（自动换行开启时折行，关闭时横向滚动）：

```shell
curl https://api.anthropic.com/v1/messages -H "x-api-key: $ANTHROPIC_API_KEY" -H "anthropic-version: 2023-06-01" -H "content-type: application/json" -d @request.json
echo "done"
```
