#!/usr/bin/env bash
# Q4 Change the domain: put the machine in the episode's starting state and nothing more.
#
# Starting state (plan/production.md): Q3 finished, the service stopped, the console closed.
# That is: ~/demo/orders as `ankka init orders` made it, committed; its Postgres up with ankka's
# schema; item i1 written as Widget, count 2; nothing listening on :9000 or :9889.
#
# Touches:
#   ~/demo/orders            git: makes a repository with a baseline commit tagged q4-start if there is
#                            none; resets the working tree and HEAD to q4-start (asks first)
#   the orders Postgres      `docker compose down -v`, `sbt schema`, `docker compose up -d`, then the
#                            service is started once to write i1 and stopped (asks first)
#   processes on :9000/:9889 stopped (asks first)
# Refuses unless ~/demo/.ankka-demo exists. Idempotent.
set -euo pipefail
. "$(cd "$(dirname "$0")/.." && pwd)/lib.sh"
require_marker
cd "$ORDERS"

echo "Q4 reset: ~/demo/orders back to the template, committed; a fresh journal holding i1; nothing running."

# 1. a git repository with a baseline to come back to
if [ ! -d .git ]; then
  echo "- git init and a baseline commit of the template, tagged q4-start"
  git init -q
  git add -A
  git -c user.name=demo -c user.email=demo@example.com commit -qm "chore: the template"
  git tag q4-start
elif ! git rev-parse -q --verify q4-start >/dev/null; then
  echo "- tagging the current HEAD as q4-start (first run against an existing repository)"
  git tag q4-start
fi

# 2. the working tree and HEAD at the baseline
if [ -n "$(git status --porcelain)" ] || [ "$(git rev-parse HEAD)" != "$(git rev-parse q4-start)" ]; then
  confirm "- ~/demo/orders has changes beyond q4-start (a previous take). Reset the working tree and HEAD to q4-start? Untracked files go too; target/ stays."
  git reset -q --hard q4-start
  git clean -fdq
fi
git tag -d q5-start >/dev/null 2>&1 || true

# 3. nothing listening where the episode will listen
for port in 9000 9889; do
  pids="$(lsof -ti tcp:"$port" || true)"
  if [ -n "$pids" ]; then
    confirm "- something is listening on :$port (pids $pids). Stop it?"
    kill $pids
    sleep 2
  fi
done

# 4. a fresh journal with i1 in it. A previous take may have left a Renamed event the template's
#    entity cannot replay, so the volume is recreated, not reused.
confirm "- Recreate the orders Postgres volume (docker compose down -v, sbt schema, docker compose up -d) and write i1 by running the service once?"
docker compose down -v
sbt -batch schema
docker compose up -d
wait_for_port 5432
sleep 3
sbt -batch run >/tmp/q4-reset-run.log 2>&1 &
run_pid=$!
wait_for_port 9000
curl -sf -XPOST localhost:9000/items/i1 -H 'content-type: application/json' -d '{"name":"Widget","count":2}'
curl -sf localhost:9000/items/i1; echo
kill "$run_pid"
wait "$run_pid" 2>/dev/null || true
# sbt forks the service; make sure nothing is left on :9000
pids="$(lsof -ti tcp:9000 || true)"; [ -n "$pids" ] && kill $pids || true

echo "Q4 reset done: the template at q4-start, Postgres up with i1, nothing on :9000."
