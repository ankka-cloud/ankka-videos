#!/usr/bin/env bash
# Put a recording window at the capture frame: the whole recording display, which is the display in
# the 1280 x 720 HiDPI mode (2560 x 1440 pixels; frame.py finds it, falling back to the main display).
#
#   visuals/src/browser/window.sh iterm      # the front iTerm2 window
#   visuals/src/browser/window.sh code       # Visual Studio Code
#   visuals/src/browser/window.sh chrome     # Google Chrome
#   visuals/src/browser/window.sh "IntelliJ IDEA"
#
# Needs Accessibility permission for the terminal that runs it (System Settings → Privacy &
# Security → Accessibility), once. Screen Studio then records that window, and the frame is the
# same in every episode.
set -euo pipefail

case "${1:-}" in
  iterm) app="iTerm2" ;;
  code) app="Code" ;;
  chrome) app="Google Chrome" ;;
  "") echo "usage: window.sh iterm|code|chrome|<process name>" >&2; exit 2 ;;
  *) app="$1" ;;
esac

read -r fx fy fw fh < <(python3 "$(dirname "$0")/frame.py")
osascript - "$app" "$fx" "$fy" "$fw" "$fh" <<'APPLESCRIPT'
on run argv
  set appName to item 1 of argv
  set fx to (item 2 of argv) as integer
  set fy to (item 3 of argv) as integer
  set fw to (item 4 of argv) as integer
  set fh to (item 5 of argv) as integer
  tell application "System Events"
    tell process appName
      set frontmost to true
      if (count of windows) is 0 then error appName & " has no window"
      tell window 1
        set position to {fx, fy}
        set size to {fw, fh}
      end tell
    end tell
  end tell
end run
APPLESCRIPT
echo "$app: $fw x $fh at $fx,$fy"
