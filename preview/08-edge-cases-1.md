## 边界用例（一）

### 标题后紧跟表格（只有表头）

| 只有表头、没有表体行的表格 | 第二列 |
| --- | --- |

### 标题后紧跟代码块

```text
lang 为 text：不显示语言标签栏，卡片仍保留
```

```python {.numberLines}
# info string 带选项：仍按 Python 显示标签
print("hello")
```

数学代码块（math 围栏，属于 .md-fences-advanced，不画卡片和标签栏）：

```math
C = 1.25\,t_w + 0.1\,t_r
```

上下标：H~2~O、x^2^；下面的图片按正文列宽缩放，无圆角、无边框：

![示意图](data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSI2NDAiIGhlaWdodD0iMTIwIiB2aWV3Qm94PSIwIDAgNjQwIDEyMCI+PHJlY3Qgd2lkdGg9IjY0MCIgaGVpZ2h0PSIxMjAiIGZpbGw9IiNkOTc3NTciLz48dGV4dCB4PSIzMjAiIHk9IjY4IiBmb250LWZhbWlseT0iSGVsdmV0aWNhLCBzYW5zLXNlcmlmIiBmb250LXNpemU9IjI0IiBmaWxsPSIjZmZmZmZmIiB0ZXh0LWFuY2hvcj0ibWlkZGxlIj5pbWc6IG1heC13aWR0aCAxMDAlLCBubyBib3JkZXIsIG5vIHJhZGl1czwvdGV4dD48L3N2Zz4=)
