#!/usr/bin/env bash
# Q5 Work with a coding agent: put the machine in the episode's starting state and nothing more.
#
# Starting state (plan/production.md): Q4 finished and committed; Claude Code installed; the project's
# .mcp.json trusted once. That is: ~/demo/orders at Q4's commit "feat: rename an item", clean; its
# Postgres up with a journal the Q4 code can replay (i1 added as Widget 2, then renamed Sprocket);
# nothing listening on :9000.
#
# Cannot be scripted: Claude Code's trust prompt for .mcp.json is answered by a person, once, in the
# project (`claude`, answer yes, leave). Claude Code's own login likewise. The script checks `claude`
# is on PATH and stops there.
#
# Touches:
#   ~/demo/orders            git: tags Q4's commit q5-start on first run; resets the working tree and
#                            HEAD to it (asks first)
#   the orders Postgres      `docker compose down -v`, `sbt schema`, `docker compose up -d`, then the
#                            service is started once to write and rename i1 and stopped (asks first)
#   processes on :9000       stopped (asks first)
# Refuses unless ~/demo/.ankka-demo exists, or if Q4 has not been committed. Idempotent.
set -euo pipefail
. "$(cd "$(dirname "$0")/.." && pwd)/lib.sh"
require_marker
cd "$ORDERS"

echo "Q5 reset: ~/demo/orders at Q4's commit, clean; a fresh journal holding i1 renamed; nothing running."

if ! command -v claude >/dev/null; then
  echo "refusing: claude is not on PATH; install Claude Code first" >&2
  exit 1
fi
if [ ! -f .mcp.json ]; then
  echo "refusing: no .mcp.json in ~/demo/orders; this is not a project ankka init made" >&2
  exit 1
fi

# 1. Q4's commit, tagged on first run
if ! git rev-parse -q --verify q5-start >/dev/null; then
  q4="$(git log --format=%H --grep='^feat: rename an item' | tail -1)"
  if [ -z "$q4" ]; then
    echo "refusing: no commit 'feat: rename an item'; run Q4 to its end first" >&2
    exit 1
  fi
  echo "- tagging Q4's commit as q5-start"
  git tag q5-start "$q4"
fi

# 2. the working tree and HEAD at Q4's commit
if [ -n "$(git status --porcelain)" ] || [ "$(git rev-parse HEAD)" != "$(git rev-parse q5-start)" ]; then
  confirm "- ~/demo/orders has changes beyond q5-start (a previous take's agent session). Reset the working tree and HEAD to q5-start? Untracked files go too; target/ stays."
  git reset -q --hard q5-start
  git clean -fdq
fi

# 3. nothing listening on :9000
pids="$(lsof -ti tcp:9000 || true)"
if [ -n "$pids" ]; then
  confirm "- something is listening on :9000 (pids $pids). Stop it?"
  kill $pids
  sleep 2
fi

# 4. a fresh journal Q4's code can replay. A previous take's agent may have persisted an event type
#    this code does not know, so the volume is recreated, not reused.
confirm "- Recreate the orders Postgres volume and write i1 (Widget 2, renamed Sprocket) by running the service once?"
docker compose down -v
sbt -batch schema
docker compose up -d
wait_for_port 5432
sleep 3
sbt -batch run >/tmp/q5-reset-run.log 2>&1 &
run_pid=$!
wait_for_port 9000
curl -sf -XPOST localhost:9000/items/i1 -H 'content-type: application/json' -d '{"name":"Widget","count":2}'
curl -sf -XPOST localhost:9000/items/i1/name -H 'content-type: application/json' -d '{"name":"Sprocket"}'
curl -sf localhost:9000/items/i1; echo
kill "$run_pid"
wait "$run_pid" 2>/dev/null || true
pids="$(lsof -ti tcp:9000 || true)"; [ -n "$pids" ] && kill $pids || true

echo "Q5 reset done. By hand, once: cd ~/demo/orders && claude, trust .mcp.json, leave."
