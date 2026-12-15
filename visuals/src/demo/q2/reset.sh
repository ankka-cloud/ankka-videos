#!/usr/bin/env bash
# Q2 "Your first service in Scala": put this machine in the episode's starting state.
#
# Starting state (plan/production.md): ~/demo empty; the CLI installed; no `orders` database volume.
#
# Touches:   ~/demo (emptied except ankka/ and the marker, after a `yes`; refused unless it is empty or carries ~/demo/.ankka-demo)
#            the compose project in ~/demo/orders (`docker compose down -v`, after the same `yes`)
#            the Docker volume orders_pgdata if it is left over without the project
# Checks:    `ankka version` is 0.20.0, Docker is running, nothing is bound to :9000 or :5432
# Leaves:    ~/.ankka, ~/.ivy2 and ~/.cache (so the first `sbt test` is as slow as a real first run
#            only if you clear those yourself), everything else
set -euo pipefail

# no "ankka version Y is available" line in a take, should a newer release exist on the day
export ANKKA_NO_UPDATE_CHECK=1

say() { printf '%s\n' "$*"; }
confirm() {
  local answer
  printf '%s [yes/no] ' "$1"
  read -r answer
  [ "$answer" = yes ] || { say "not done"; exit 1; }
}
port_in_use() { lsof -nP -iTCP:"$1" -sTCP:LISTEN >/dev/null 2>&1; }

demo="$HOME/demo"
say "Q2 reset: ~/demo empty, the CLI installed, no orders database volume."
say

command -v ankka >/dev/null || { say "the ankka CLI is not installed: run Q1's steps first"; exit 1; }
say "ankka $(ankka version)"
docker info >/dev/null 2>&1 || { say "Docker is not running"; exit 1; }

# ~/demo: ours, or empty, or not touched
if [ -d "$demo" ] && [ -n "$(ls -A "$demo")" ] && [ ! -f "$demo/.ankka-demo" ]; then
  say "$demo holds things these scripts did not make (no .ankka-demo marker); refusing to remove it"
  exit 1
fi

# everything in ~/demo goes except ~/demo/ankka, the platform checkout Q6's reset clones (slow to
# fetch, nothing of the episode in it) and the marker, which says the directory is ours
if [ -d "$demo" ] && [ -n "$(ls -A "$demo" | grep -vx -e ankka -e .ankka-demo)" ]; then
  say "About to:"
  [ -f "$demo/orders/docker-compose.yml" ] && say "  docker compose down -v   (in $demo/orders: Postgres and its volume)"
  say "  remove everything in $demo except ankka/ (the platform checkout) and the marker"
  confirm "Remove the demo service and its database?"
  if [ -f "$demo/orders/docker-compose.yml" ]; then
    (cd "$demo/orders" && docker compose down -v --remove-orphans)
  fi
  find "$demo" -mindepth 1 -maxdepth 1 ! -name ankka ! -name .ankka-demo -exec rm -rf {} +
fi

# a volume left over from a project that is already gone
if docker volume ls -q | grep -x orders_pgdata >/dev/null; then
  say "About to: docker volume rm orders_pgdata (left over)"
  confirm "Remove it?"
  docker volume rm orders_pgdata
fi

mkdir -p "$demo"

# an editor still open on the old project writes its .metals folder back within a second or two
sleep 3
if [ -e "$demo/orders" ]; then
  say "$demo/orders came back: a VS Code window still has it open. Close that window and run this again."
  exit 1
fi

# the ports the episode binds
for port in 9000 5432; do
  if port_in_use "$port"; then
    say "something is listening on :$port; stop it before recording (not done by this script):"
    lsof -nP -iTCP:"$port" -sTCP:LISTEN | tail -n +2
    exit 1
  fi
done

say
say "ready for Q2: $demo holds nothing of the episode, :9000 and :5432 are free"
