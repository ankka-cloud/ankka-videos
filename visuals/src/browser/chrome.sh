#!/usr/bin/env bash
# The recording browser: a dedicated Chrome profile with no extensions, no bookmarks bar, no
# sign-in, at the capture size, opened on the page the episode needs.
#
#   visuals/src/browser/chrome.sh [url]          # default: the local console
#   visuals/src/browser/chrome.sh --reset        # forget the profile (cookies, history) and exit
#
# The profile lives in ~/Library/Application Support/ankka-video-chrome, apart from the real one,
# so nothing personal (accounts, history, autofill) can appear, and Keycloak's dev / dev login
# in Q6 and Q8 stays in it. Window: the recording display, 1280 x 720 logical in its HiDPI mode
# (frame.py), which is the capture frame in style.md.
set -euo pipefail

profile="$HOME/Library/Application Support/ankka-video-chrome"
chrome="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
url="${1:-http://localhost:9000/console}"

if [ "${1:-}" = "--reset" ]; then
  echo "removing $profile"
  rm -rf "$profile"
  exit 0
fi

mkdir -p "$profile"
# first run: a Preferences file that hides the bookmarks bar and the home button, and never
# offers to make Chrome the default browser or to sign in
if [ ! -f "$profile/Default/Preferences" ]; then
  mkdir -p "$profile/Default"
  cat > "$profile/Default/Preferences" <<'JSON'
{
  "bookmark_bar": { "show_on_all_tabs": false },
  "browser": { "show_home_button": false, "has_seen_welcome_page": true, "check_default_browser": false },
  "signin": { "allowed": false },
  "profile": { "name": "ankka-video", "password_manager_enabled": false },
  "credentials_enable_service": false,
  "autofill": { "profile_enabled": false, "credit_card_enabled": false },
  "translate": { "enabled": false },
  "search": { "suggest_enabled": false },
  "safebrowsing": { "enabled": true },
  "distribution": { "skip_first_run_ui": true, "suppress_first_run_default_browser_prompt": true }
}
JSON
fi

# detached, and its output dropped: Chrome and the Google Updater it wakes write pages of
# VERBOSE and crashpad lines to stderr, which would otherwise land in the recording terminal
read -r fx fy fw fh < <(python3 "$(dirname "$0")/frame.py")
nohup "$chrome" \
  --user-data-dir="$profile" \
  --no-first-run --no-default-browser-check \
  --disable-extensions --disable-sync --disable-features=Translate,MediaRouter \
  --window-size="$fw,$fh" --window-position="$fx,$fy" \
  --force-device-scale-factor=1 \
  --new-window "$url" >/dev/null 2>&1 &
disown
echo "Chrome (profile ankka-video): $url"
