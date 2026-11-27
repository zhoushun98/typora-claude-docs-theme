"""用 Playwright WebKit 加载 dist/*.css，找出被引擎静默丢弃的规则和声明。

WebKit 遇到不认识的选择器会丢掉整条规则，遇到不支持的属性或值会丢掉单条声明，
两种情况都不会报错。本工具把 tinycss2 的解析结果与 WebKit 的 CSSOM 逐条对比：
  - 普通规则数量是否一致（不一致 → 有选择器被丢弃）；
  - 每条源码声明在 WebKit 的 rule.style 里能否取到值（取不到 → 属性或值不被支持）。

用法：uv run --no-project --with playwright==1.62.0 --with tinycss2 python -I tools/webkit_rulecount.py
"""

import json
import os
import pathlib
import sys

import tinycss2
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = pathlib.Path(os.environ.get("CHECK_DIST", ROOT / "dist"))
GROUPING = ("media", "supports")


def flatten(rules, out):
    for r in rules:
        if r.type == "qualified-rule":
            decls = tinycss2.parse_declaration_list(r.content, skip_comments=True, skip_whitespace=True)
            names = [d.lower_name for d in decls if d.type == "declaration"]
            out.append({"selector": " ".join(tinycss2.serialize(r.prelude).split()), "decls": names})
        elif r.type == "at-rule" and r.lower_at_keyword in GROUPING and r.content is not None:
            flatten(tinycss2.parse_rule_list(r.content, skip_comments=True, skip_whitespace=True), out)
    return out


JS = """
(src) => {
  const out = [];
  const walk = (rules) => {
    for (const r of rules) {
      if (r.constructor.name === 'CSSStyleRule') out.push(r);
      else if (r.cssRules && (r.constructor.name === 'CSSMediaRule' || r.constructor.name === 'CSSSupportsRule')) walk(r.cssRules);
    }
  };
  walk(document.styleSheets[0].cssRules);
  const problems = [];
  if (out.length !== src.length) problems.push(`规则数不一致：源码 ${src.length}，WebKit ${out.length}`);
  // 按选择器对齐（WebKit 会规范化选择器文本，所以只比较去空白后的结果）
  const norm = (s) => s.replace(/\\s+/g, '').replace(/"/g, "'");
  let j = 0;
  for (const s of src) {
    const r = out[j];
    if (!r || norm(r.selectorText) !== norm(s.selector)) {
      problems.push(`规则被丢弃（选择器不被支持？）：${s.selector}`);
      continue;
    }
    j++;
    for (const name of s.decls) {
      if (r.style.getPropertyValue(name) === '') {
        problems.push(`声明被丢弃：${s.selector} { ${name} }`);
      }
    }
  }
  return problems;
}
"""


def main():
    total = 0
    with sync_playwright() as p:
        browser = p.webkit.launch()
        page = browser.new_page()
        for name in ("claude-docs.css", "claude-docs-dark.css"):
            text = (DIST / name).read_text()
            src = flatten(tinycss2.parse_stylesheet(text, skip_comments=True, skip_whitespace=True), [])
            page.set_content("<!doctype html><html><head></head><body></body></html>")
            page.evaluate("(css) => { const s = document.createElement('style'); s.textContent = css; document.head.appendChild(s); }", text)
            problems = page.evaluate(JS, src)
            print(f"{name}: {len(src)} 条规则，{len(problems)} 个问题")
            for pr in problems:
                print(f"  - {pr}")
            total += len(problems)
        browser.close()
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
