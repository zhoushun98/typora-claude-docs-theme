| Name | Input | Output | 5m writes | 1h writes | Hits and refreshes |
|---|---|---|---|---|---|
| [Claude Fable 5.2](https://platform.claude.com/docs/en/models/fable-5-2/overview)<br>For demanding reasoning and long-horizon agentic work | \$8 / MTok | \$40 / MTok | \$10 / MTok | \$16 / MTok | \$0.20 / MTok<sup>1</sup> |
| [Claude Opus 5.5](https://platform.claude.com/docs/en/models/opus-5-5/overview)<br>For long-running agentic coding and knowledge work | \$4 / MTok | \$20 / MTok | \$5 / MTok | \$8 / MTok | \$0.20 / MTok<sup>2</sup> |
| [Claude Sonnet 5.5](https://platform.claude.com/docs/en/models/sonnet-5-5/overview)<br>The best combination of speed and intelligence | \$2 / MTok | \$10 / MTok | \$2.50 / MTok | \$4 / MTok | \$0.10 / MTok<sup>2</sup> |
| [Claude Haiku 5.5](https://platform.claude.com/docs/en/models/haiku-5-5/overview)<br>For high-volume, latency-sensitive tasks such as classification, extraction, and routing | \$0.10 / MTok<br>for prompts up to 100,000 tokens | \$0.50 / MTok | \$0.125 / MTok | \$0.20 / MTok | \$0.01 / MTok |
|  | \$0.50 / MTok<br>for prompts over 100,000 tokens | \$2.50 / MTok | \$0.625 / MTok | \$1 / MTok | \$0.05 / MTok |

> [!NOTE]
> The previous table reflects the following pricing multipliers for prompt caching:
>
> - Cache write tokens with a 5-minute TTL are 1.25 times the base input tokens price.
> - Cache write tokens with a 1-hour TTL are 2 times the base input tokens price.
> - Cache read tokens are 0.1 times the base input tokens price (see the table footnote for per-model exceptions).
>
> These multipliers stack with other pricing modifiers such as the Batch API discount, [long context pricing](https://platform.claude.com/docs/en/about-claude/pricing#long-context-pricing), and data residency. On a model priced by prompt length, cache reads and cache writes count toward a request’s prompt length. See [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) for full details.
