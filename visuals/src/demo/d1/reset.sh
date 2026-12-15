#!/usr/bin/env bash
# D1 the demo: put this machine in the episode's starting state and nothing more.
#
# Starting state (scripts/D1-demo.md): the CLI installed; ~/demo empty; the local platform up and
# logged in with project checkout (platform.sh does that, off camera); no service `orders` on it.
#
# Touches:   ~/demo (emptied except ankka/ and the marker, after a `yes`; refused unless it carries
#            ~/demo/.ankka-demo or is empty)
#            the compose project in ~/demo/orders (`docker compose down -v`, the same `yes`)
#            the service `orders` in project checkout, deleted if it is there (asks first)
# Checks:    `ankka version` is 0.20.0; Docker runs; the platform answers and the CLI is logged in;
#            nothing listens on :9000, :5432 or :9889 (it says what does, and stops nothing itself)
set -euo pipefail
. "$(cd "$(dirname "$0")/.." && pwd)/lib.sh"
port_in_use() { lsof -nP -iTCP:"$1" -sTCP:LISTEN >/dev/null 2>&1; }

echo "D1 reset: ~/demo empty, the platform up and logged in, no orders service deployed."
command -v ankka >/dev/null || { echo "the ankka CLI is not installed" >&2; exit 1; }
[ "$(ankka version)" = "0.20.0" ] || { echo "ankka is $(ankka version), the episode records 0.20.0" >&2; exit 1; }
docker info >/dev/null 2>&1 || { echo "Docker is not running" >&2; exit 1; }

if [ -d "$DEMO" ] && [ -n "$(ls -A "$DEMO")" ] && [ ! -f "$MARKER" ]; then
  echo "$DEMO holds things these scripts did not make (no .ankka-demo marker); refusing" >&2; exit 1
fi

# whatever still runs from an earlier take holds the ports; this script stops nothing it did not start
for port in 9000 9889; do
  if port_in_use "$port"; then
    echo "something is listening on :$port; stop it (ctrl-c in its pane), then run this again:" >&2
    lsof -nP -iTCP:"$port" -sTCP:LISTEN | tail -n +2 >&2
    exit 1
  fi
done

if [ -d "$DEMO" ] && [ -n "$(ls -A "$DEMO" | grep -vx -e ankka -e .ankka-demo)" ]; then
  echo "About to:"
  [ -f "$ORDERS/docker-compose.yml" ] && echo "  docker compose down -v   (in $ORDERS: Postgres and its volume)"
  echo "  remove everything in $DEMO except ankka/ (the platform checkout) and the marker"
  confirm "Remove the demo service and its database?"
  [ -f "$ORDERS/docker-compose.yml" ] && (cd "$ORDERS" && docker compose down -v --remove-orphans)
  find "$DEMO" -mindepth 1 -maxdepth 1 ! -name ankka ! -name .ankka-demo -exec rm -rf {} +
fi
if docker volume ls -q | grep -x orders_pgdata >/dev/null; then
  confirm "Remove the left-over Docker volume orders_pgdata?"
  docker volume rm orders_pgdata
fi
mkdir -p "$DEMO"; touch "$MARKER"
sleep 3
[ -e "$ORDERS" ] && { echo "$ORDERS came back: a VS Code window still has it open. Close it and run this again." >&2; exit 1; }
if port_in_use 5432; then
  echo "something is listening on :5432; stop it before recording:" >&2
  lsof -nP -iTCP:5432 -sTCP:LISTEN | tail -n +2 >&2; exit 1
fi

# the platform
kind get clusters 2>/dev/null | grep -x ankka >/dev/null || { echo "no kind cluster 'ankka': run platform.sh first" >&2; exit 1; }
ankka whoami >/dev/null 2>&1 || { echo "the CLI is not logged in to the platform: run platform.sh (or ankka login)" >&2; exit 1; }
ankka config set project checkout >/dev/null
if ankka services list 2>/dev/null | grep -E '^orders\b' >/dev/null; then
  confirm "- The service 'orders' is deployed in project checkout. Delete it, with its database?"
  ankka services delete orders
  until ! ankka services list 2>/dev/null | grep -E '^orders\b' >/dev/null; do sleep 3; done
fi
echo
echo "ready for D1. Two panes, pane 2 drives: caffeinate -i $(dirname "$0")/steps.sh"
