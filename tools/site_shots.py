"""截取 platform.claude.com 文档页的参考图（亮 / 暗），并导出关键元素的计算样式。

用法：
  uv run --no-project --with playwright==1.62.0 python -I tools/site_shots.py [输出目录]
默认输出到 /tmp/claude-docs-recon/shots/site/。复用本机缓存的 chromium-1234（playwright 1.62.0）。
"""

import json
import pathlib
import sys

from playwright.sync_api import sync_playwright

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/claude-docs-recon/shots/site")
UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36"
)
PAGES = {
    "prompt-caching": "https://platform.claude.com/docs/en/build-with-claude/prompt-caching",
    "computer-use": "https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool",
}
# 元素截图：名称 → 选择器（取第一个匹配）
ELEMENTS = {
    "prompt-caching": {
        "h1": "article h1",
        "lead": ".docs-prose > p",
        "link-para": ".docs-prose p:has(a)",
        "h2": ".docs-prose h2",
        "code": ".docs-prose div.rounded-card.border.bg-surface-2",
        "table": ".docs-prose table:not(.docs-table)",
        "callout": ".docs-prose aside[data-cds=Aside]",
        "list": ".docs-prose > ul",
    },
    "computer-use": {
        "callout-warning": "aside[data-cds=Aside][class*=warning]",
    },
}
STYLE_PROPS = [
    "font-family", "font-size", "line-height", "font-weight", "color", "background-color",
    "margin-top", "margin-bottom", "padding-top", "padding-left", "border-radius",
    "border-top-width", "border-top-color", "letter-spacing", "text-decoration-color",
]
# 粘性顶栏会挡住滚动后的元素截图
UNSTICK = "header, [class*=sticky] { position: static !important; }"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    styles = {}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for mode in ("light", "dark"):
            ctx = browser.new_context(
                viewport={"width": 1440, "height": 900},
                device_scale_factor=2,
                color_scheme=mode,
                user_agent=UA,
            )
            page = ctx.new_page()
            for key, url in PAGES.items():
                page.goto(url, wait_until="networkidle", timeout=60000)
                page.evaluate("document.fonts.ready")
                page.wait_for_timeout(1500)
                if key == "prompt-caching":
                    page.screenshot(path=str(OUT / f"{mode}-viewport.png"))
                page.add_style_tag(content=UNSTICK)
                for name, sel in ELEMENTS[key].items():
                    loc = page.locator(sel + " >> visible=true").first
                    if loc.count() == 0:
                        print(f"  miss {mode}/{name}: {sel}")
                        continue
                    loc.screenshot(path=str(OUT / f"{mode}-{name}.png"), timeout=15000)
                    styles[f"{mode}/{name}"] = loc.evaluate(
                        "(el, props) => { const cs = getComputedStyle(el);"
                        " return Object.fromEntries(props.map(p => [p, cs.getPropertyValue(p)])); }",
                        STYLE_PROPS,
                    )
                    print(f"  shot {mode}/{name}")
            ctx.close()
        browser.close()
    (OUT / "styles.json").write_text(json.dumps(styles, ensure_ascii=False, indent=1))
    print(f"输出：{OUT}")


if __name__ == "__main__":
    main()
