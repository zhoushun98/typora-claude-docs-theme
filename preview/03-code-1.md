## 代码块（一）

Python、JSON 与 Bash，各自带语言标签栏：

```python
import anthropic
from dataclasses import dataclass

@dataclass
class CacheStats:
    """统计缓存命中情况"""
    hits: int = 0
    ratio: float = 0.1  # 读取价格倍率

def read_cost(tokens: int, price: float = 3.0) -> float:
    return tokens / 1_000_000 * price * CacheStats().ratio if tokens > 0 else None
```

```json
{
  "model": "claude-opus-5-5",
  "max_tokens": 1024,
  "cache_control": { "type": "ephemeral", "ttl": "1h" },
  "stream": false,
  "stop_sequences": null,
  "messages": [{ "role": "user", "content": "你好，Claude" }]
}
```

```bash
# 统计命中缓存的请求数
export LOG_DIR="$HOME/logs/api"
for f in "$LOG_DIR"/*.json; do
  jq -r '.usage.cache_read_input_tokens // 0' "$f"
done | awk '$1 > 0 { n++ } END { print n " hits" }'
```
