#!/usr/bin/env bash
# Q6 Deploy to a local platform: put the machine in the episode's starting state and nothing more.
#
# Starting state (plan/production.md): Q4's service committed; no kind cluster named `ankka`;
# ~/.ankka/config.json moved aside; the ankka repository checked out beside the project.
#
# Touches:
#   kind cluster `ankka`              deleted if present (asks first); nothing else in kind or Docker
#   ~/.ankka/config.json              moved to ~/.ankka/config.json.<date>.bak (asks first), never deleted
#   ~/.ankka/credentials.json         moved beside it the same way: a saved login for this URL from a
#                                     previous cluster would be presented and rejected on camera
#   ~/demo/ankka                      cloned at tag v0.20.0 if absent (asks first); left alone if present
#   ~/demo/orders                     checked only: must be clean and contain Q4's commit
# Refuses unless ~/demo/.ankka-demo exists. Idempotent.
set -euo pipefail
. "$(cd "$(dirname "$0")/.." && pwd)/lib.sh"
require_marker
ANKKA_REPO="$DEMO/ankka"
ANKKA_TAG="v0.20.0"
STAMP="$(date +%Y%m%d-%H%M%S)"

echo "Q6 reset: no kind cluster 'ankka'; the CLI's settings moved aside; ankka $ANKKA_TAG checked out at $ANKKA_REPO."

# 1. the project is where Q4 left it
cd "$ORDERS"
if [ -n "$(git status --porcelain)" ]; then
  echo "refusing: ~/demo/orders has uncommitted changes; finish Q4 (or run q5's reset) first" >&2
  exit 1
fi
if ! git log --format=%s | grep '^feat: rename an item' >/dev/null; then
  echo "refusing: ~/demo/orders has no commit 'feat: rename an item'; run Q4 to its end first" >&2
  exit 1
fi

# 2. the ankka repository beside it, at the recorded version
if [ ! -d "$ANKKA_REPO/.git" ]; then
  confirm "- Clone https://github.com/thinkmorestupidless/ankka at $ANKKA_TAG into $ANKKA_REPO?"
  git clone -q --depth 1 --branch "$ANKKA_TAG" https://github.com/thinkmorestupidless/ankka "$ANKKA_REPO"
else
  echo "- $ANKKA_REPO exists; at $(git -C "$ANKKA_REPO" describe --tags --always)"
fi

# 3. no kind cluster named ankka
if kind get clusters 2>/dev/null | grep -x ankka >/dev/null; then
  confirm "- A kind cluster 'ankka' exists. Delete it? Every service and database in it goes."
  kind delete cluster --name ankka
fi

# 4. the CLI's saved settings and logins moved aside, never deleted
for f in config.json credentials.json; do
  if [ -f "$HOME/.ankka/$f" ]; then
    confirm "- Move ~/.ankka/$f to ~/.ankka/$f.$STAMP.bak?"
    mv "$HOME/.ankka/$f" "$HOME/.ankka/$f.$STAMP.bak"
  fi
done

echo "Q6 reset done. Record under: caffeinate -i $(dirname "$0")/steps.sh"
