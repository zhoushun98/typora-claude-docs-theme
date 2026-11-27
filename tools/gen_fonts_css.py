r"""根据 src/fonts.json 生成 src/00-fonts.css。

要点：
- url 以 Typora 主题目录为基准（构建产物是放在主题目录根部的单文件）："claude-docs/fonts/<file>"。
- 拉丁字体的 unicode-range 排除中文常用标点 “ ” … — ·（U+201C、U+201D、U+2026、U+2014、U+00B7），
  让它们回落到苹方；保留 ‘ ’ 给英文撇号。
- 额外声明 "ClaudeDocs CJK Quote"：用本机苹方 + fwid 特性，把 “ ” 渲染成全角。
- 额外声明 "ClaudeDocs CJK Strong"：正文加粗里的中文固定用苹方 Semibold（拉丁按站点用 500 / 460）。
- 每个 @font-face 块以 "}\n" 结尾：Typora 导出 HTML 时用 /@font-face\s*{[^}]+}\s*\n/ 剥离字体声明，
  不换行会导致本机绝对路径被写进导出文件。

用法：uv run --no-project python -I tools/gen_fonts_css.py
"""

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
META = json.loads((ROOT / "src" / "fonts.json").read_text())
OUT = ROOT / "src" / "00-fonts.css"
URL_BASE = "claude-docs/fonts/"

# Inter 用的是完整字体：覆盖拉丁、希腊、西里尔、箭头、数学符号等，只挖掉中文标点和 CJK 区段
INTER_RANGE = (
    "U+0000-00B6, U+00B8-2013, U+2015-201B, U+201E-2025, U+2027-2E7F, "
    "U+FB00-FB06, U+FEFF, U+FFFD"
)
# Google Fonts latin 子集的原始范围，去掉 · — “ ” …
LATIN_RANGE = (
    "U+0000-00B6, U+00B8-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, "
    "U+0304, U+0308, U+0329, U+2000-2013, U+2015-201B, U+201E-2025, U+2027-206F, U+20AC, "
    "U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD"
)

# 中文加粗 face 的范围：· — … 、CJK 部首与符号、扩展 A、基本汉字、兼容汉字、全角字符
CJK_STRONG_RANGE = (
    "U+00B7, U+2014, U+2026, U+2E80-2FDF, U+3000-303F, U+3400-4DBF, U+4E00-9FFF, "
    "U+F900-FAFF, U+FF00-FFEF"
)

SIZE_ADJUST = {"inter": "96%", "source-serif-4": "107%"}


def face(family, file, style, weight, urange, size_adjust=None, extra=None):
    lines = [
        "@font-face {",
        f'  font-family: "{family}";',
        f'  src: url("{URL_BASE}{file}") format("woff2");',
        f"  font-style: {style};",
        f"  font-weight: {weight};",
        "  font-display: swap;",
        f"  unicode-range: {urange};",
    ]
    if size_adjust:
        lines.append(f"  size-adjust: {size_adjust};")
    for item in extra or []:
        lines.append(f"  {item}")
    lines.append("}")
    return "\n".join(lines) + "\n"


def main():
    parts = [
        "/* ==========================================================================\n"
        "   字体声明（由 tools/gen_fonts_css.py 生成，请勿手改）\n"
        "   Inter / Source Serif 4 / IBM Plex Mono 均为 SIL OFL 1.1，授权文本见 claude-docs/fonts/OFL-*.txt\n"
        "   ========================================================================== */\n"
    ]

    parts.append("\n/* 中文引号：用本机苹方的全角字形（fwid），只接管 U+201C-201D */\n")
    for local_name, weight in (
        ("PingFangSC-Regular", "1 449"),
        ("PingFangSC-Medium", "450 549"),
        ("PingFangSC-Semibold", "550 1000"),
    ):
        parts.append(
            face(
                "ClaudeDocs CJK Quote",
                None,
                "normal",
                weight,
                "U+201C-201D",
                extra=['font-feature-settings: "fwid" 1;'],
            ).replace(f'url("{URL_BASE}None") format("woff2")', f'local("{local_name}")')
        )

    # 正文加粗：拉丁按站点用 500 / 460，中文 500 与 400 几乎没差别，单独固定为苹方 Semibold。
    # 只在 --claude-font-strong 字体栈里出现（排在 Inter 之后），覆盖汉字、中文标点和 · — …
    parts.append("\n/* 中文加粗：正文 strong 的中文部分固定用苹方 Semibold，与拉丁字重解耦 */\n")
    parts.append(
        face(
            "ClaudeDocs CJK Strong",
            None,
            "normal",
            "1 1000",
            CJK_STRONG_RANGE,
        ).replace(f'url("{URL_BASE}None") format("woff2")', 'local("PingFangSC-Semibold")')
    )

    parts.append("\n/* 正文：Inter（完整可变字体，opsz + wght） */\n")
    for m in META["inter"]:
        parts.append(face("ClaudeDocs Inter", m["file"], m["style"], m["weight"], INTER_RANGE, SIZE_ADJUST["inter"]))

    parts.append("\n/* 标题：Source Serif 4（可变 opsz + wght） */\n")
    for m in META["source-serif-4"]:
        urange = LATIN_RANGE if m["subset"] == "latin" else m["unicode_range"]
        parts.append(
            face("ClaudeDocs Source Serif", m["file"], m["style"], "200 900", urange, SIZE_ADJUST["source-serif-4"])
        )

    parts.append("\n/* 代码：IBM Plex Mono（静态 400/500/600 + 400 斜体；代码里引号保持等宽，不挖标点） */\n")
    for m in META["ibm-plex-mono"]:
        parts.append(face("ClaudeDocs Plex Mono", m["file"], m["style"], m["weight"], m["unicode_range"]))

    OUT.write_text("".join(parts))
    print(f"wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
