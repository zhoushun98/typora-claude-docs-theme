"""驱动 Typora 做实测截图（macOS）。

Typora 不会自动重载主题，所以每轮都要：退出 → 改偏好 → 启动 → 等渲染 → 截图。

子命令：
  apply  --mode light|dark [--lineno on|off]  退出 Typora，写入主题偏好，打开 preview/*.md，调整窗口大小
  shoot  --tag NAME                            给每个样例窗口截图，转成 sRGB，输出到 /tmp/claude-docs-recon/shots/typora/NAME/
  restore                                      最终状态：theme=Claude Docs、darkTheme=Claude Docs Dark、行号恢复为 1

偏好键：useSeparateDarkTheme=1 时，系统处于深色外观就用 darkTheme，否则用 theme。
所以本脚本按当前外观决定要改哪个键，达到「屏幕上显示指定主题」的效果。

用法：uv run --no-project --with pyobjc-framework-Quartz python -I tools/typora.py <子命令> ...
"""

import argparse
import pathlib
import subprocess
import sys
import time

import Quartz

ROOT = pathlib.Path(__file__).resolve().parent.parent
PREVIEW = ROOT / "preview"
SHOTS = pathlib.Path("/tmp/claude-docs-recon/shots/typora")
DOMAIN = "abnerworks.Typora"
THEME_NAME = {"light": "Claude Docs", "dark": "Claude Docs Dark"}
WINDOW_SIZE = (1280, 1000)
SRGB = "/System/Library/ColorSync/Profiles/sRGB Profile.icc"


def run(*args, check=True, timeout=60):
    return subprocess.run(args, check=check, capture_output=True, text=True, timeout=timeout)


def typora_running():
    return run("pgrep", "-x", "Typora", check=False).returncode == 0


def quit_typora():
    if not typora_running():
        return
    run("osascript", "-e", 'quit app "Typora"', check=False, timeout=30)
    for _ in range(40):
        if not typora_running():
            return
        time.sleep(0.5)
    sys.exit("Typora 没有退出（可能弹出了保存提示），请处理后重试")


def system_dark():
    r = run("defaults", "read", "-g", "AppleInterfaceStyle", check=False)
    return r.stdout.strip() == "Dark"


def write_pref(key, value):
    if isinstance(value, bool):
        run("defaults", "write", DOMAIN, key, "-bool", "YES" if value else "NO")
    else:
        run("defaults", "write", DOMAIN, key, "-string", value)


def samples():
    files = sorted(PREVIEW.glob("[0-9][0-9]-*.md"))
    if not files:
        sys.exit("preview/ 下没有样例文件")
    return files


def typora_windows():
    opts = Quartz.kCGWindowListOptionOnScreenOnly | Quartz.kCGWindowListExcludeDesktopElements
    out = {}
    for w in Quartz.CGWindowListCopyWindowInfo(opts, Quartz.kCGNullWindowID):
        if w.get("kCGWindowOwnerName") == "Typora" and w.get("kCGWindowLayer") == 0 and w.get("kCGWindowName"):
            out[w["kCGWindowName"]] = int(w["kCGWindowNumber"])
    return out


def apply(mode, lineno):
    quit_typora()
    key = "darkTheme" if system_dark() else "theme"
    write_pref(key, THEME_NAME[mode])
    write_pref("useSeparateDarkTheme", True)
    if lineno is not None:
        write_pref("show_line_numbers_for_fence", lineno == "on")
    files = samples()
    run("open", "-a", "Typora", *map(str, files))
    names = {f.name for f in files}
    for _ in range(60):
        if names <= set(typora_windows()):
            break
        time.sleep(0.5)
    else:
        sys.exit(f"等不到全部样例窗口，当前窗口：{sorted(typora_windows())}")
    w, h = WINDOW_SIZE
    script = (
        'tell application "System Events" to tell process "Typora"\n'
        "  repeat with win in windows\n"
        f"    set position of win to {{40, 40}}\n"
        f"    set size of win to {{{w}, {h}}}\n"
        "  end repeat\n"
        "end tell"
    )
    run("osascript", "-e", script, check=False)
    time.sleep(3)  # 等 CodeMirror、MathJax、mermaid 渲染
    print(f"已应用：{key}={THEME_NAME[mode]}，行号={lineno or '不变'}，窗口 {len(names)} 个")


def shoot(tag, only=None):
    out = SHOTS / tag
    out.mkdir(parents=True, exist_ok=True)
    wins = typora_windows()
    for f in samples():
        if only and f.stem not in only:
            continue
        wid = wins.get(f.name)
        if wid is None:
            sys.exit(f"找不到窗口：{f.name}（不猜窗口，请先运行 apply）")
        raw = out / f"{f.stem}.raw.png"
        dst = out / f"{f.stem}.png"
        run("screencapture", "-x", "-o", "-l", str(wid), str(raw))
        run("sips", "-m", SRGB, str(raw), "--out", str(dst))
        raw.unlink()
        print(f"  shot {dst}")


def restore():
    quit_typora()
    write_pref("theme", THEME_NAME["light"])
    write_pref("darkTheme", THEME_NAME["dark"])
    write_pref("useSeparateDarkTheme", True)
    write_pref("show_line_numbers_for_fence", True)
    print("偏好已设为 theme=Claude Docs、darkTheme=Claude Docs Dark、useSeparateDarkTheme=1、行号开")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("apply")
    a.add_argument("--mode", choices=["light", "dark"], required=True)
    a.add_argument("--lineno", choices=["on", "off"])
    s = sub.add_parser("shoot")
    s.add_argument("--tag", required=True)
    s.add_argument("--only", nargs="*", help="只截这些样例（不带 .md）")
    sub.add_parser("restore")
    args = ap.parse_args()
    if args.cmd == "apply":
        apply(args.mode, args.lineno)
    elif args.cmd == "shoot":
        shoot(args.tag, args.only)
    else:
        restore()


if __name__ == "__main__":
    main()
