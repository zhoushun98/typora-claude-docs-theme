-- 给指定的 Typora 窗口发送视图快捷键，用于截图检查交互状态（不修改文档内容）。
-- 用法：osascript tools/typora_keys.applescript <窗口标题> <动作>
-- 动作：source（⌘/ 源码模式切换）、focus（F8 专注模式切换）、typewriter（F9）、
--       find:<文本>（⌘F 后输入文本）、esc、outline（⌃⌘1）、files（⌃⌘3 文件树）
-- 每次按键前都确认 Typora 在最前，避免按键落到其他程序里。
on run argv
	set winName to item 1 of argv
	set act to item 2 of argv
	tell application "Typora" to activate
	delay 0.6
	tell application "System Events"
		tell process "Typora"
			set frontmost to true
			perform action "AXRaise" of window winName
		end tell
		delay 0.6
		set fp to name of first process whose frontmost is true
		if fp is not "Typora" then error "Typora 不在最前（当前是 " & fp & "），中止"
		tell process "Typora"
			if act is "source" then
				keystroke "/" using command down
			else if act is "focus" then
				key code 100
			else if act is "typewriter" then
				key code 101
			else if act starts with "find:" then
				keystroke "f" using command down
				delay 0.4
				keystroke (text 6 thru -1 of act)
				delay 0.3
				key code 36
			else if act is "esc" then
				key code 53
			else if act is "outline" then
				keystroke "1" using {control down, command down}
			else if act is "files" then
				keystroke "3" using {control down, command down}
			else
				error "未知动作：" & act
			end if
		end tell
	end tell
	delay 1.2
end run
