#!/usr/bin/env bash
# D1 "ankka: a service from nothing to deployed, in five minutes": every command the demo types, in
# beat order. Source: scripts/D1-demo.md; the commands are Q2's and Q6's (ankka 0.20.0).
#
# Two panes and a browser. Pane 1 holds `sbt run`; pane 2 drives this script. Only commands appear in
# this terminal: everything addressed to you is a cue, spoken by default (STEPS_CUE in ../beatlog.sh).
# Beat 1, the cold open, is beat 12's last command cut to the front. STEPS_AUTO=1 is the dry run.
set -euo pipefail
export ANKKA_NO_UPDATE_CHECK=1

BEAT_EP=D1
source "$(dirname "$0")/../beatlog.sh"

step() {
  printf '\n\033[33m❯\033[0m %s\n' "$*"
  beatlog show "$*"
  [ "${STEPS_AUTO:-}" = 1 ] || read -r -s
  beatlog run "$*"
  eval "$@"
  beatlog done "$*"
}
look() {
  beatlog look "$*"
  [ "${STEPS_AUTO:-}" = 1 ] || { cue "$*. Press Enter when it has been on screen long enough."; read -r -s; }
  beatlog looked "$*"
}
note() { cue "$*"; }
pane1_pid=""
pane1() {
  if [ "${STEPS_AUTO:-}" = 1 ]; then
    eval "$@" >/tmp/ankka-demo-pane1.log 2>&1 &
    pane1_pid=$!
  else
    beatlog show "pane1 $*"
    cue "Pane 1: type $*, run it, then press Enter here."; read -r -s
  fi
  beatlog run "pane1 $*"
}
wait_for_service() {
  local i
  for i in $(seq 1 180); do
    curl -sf -o /dev/null localhost:9000/items/ && { beatlog done "pane1 sbt run"; return 0; }
    sleep 1
  done
  echo "the service did not answer on :9000 within three minutes" >&2; exit 1
}
stop_pane1() {
  if [ "${STEPS_AUTO:-}" = 1 ]; then
    [ -n "$pane1_pid" ] && { pkill -P "$pane1_pid" 2>/dev/null || true; kill "$pane1_pid" 2>/dev/null || true; wait "$pane1_pid" 2>/dev/null || true; }
    while curl -sf -o /dev/null localhost:9000/items/; do sleep 1; done
  else
    cue "Pane 1: stop it with control C, then press Enter here."; read -r -s
  fi
}
editor="${DEMO_EDITOR:-code}"
vscode="/Applications/Visual Studio Code.app/Contents/Resources/app/bin/code"
if ! command -v code >/dev/null && [ -x "$vscode" ]; then code() { "$vscode" "$@"; }; fi
[ "${STEPS_AUTO:-}" = 1 ] && editor=true          # the dry run opens no editor
pkg="com/example/orders"
HOST="orders-checkout.127.0.0.1.sslip.io:8443"
CA="--cacert ~/.ankka/local-ca.crt"

ankka whoami >/dev/null 2>&1 || { echo "the CLI is not logged in to the platform: run reset.sh" >&2; exit 1; }
[ -e ~/demo/orders ] && { echo "~/demo/orders exists: run reset.sh" >&2; exit 1; }

# beat 3: `ankka init orders`, `cd orders`, the tree
beat 3
step cd ~/demo
step ankka init orders
step cd orders
if command -v tree >/dev/null; then
  step "tree -I 'target|project' --noreport"
else
  step "find . -path ./target -prune -o -path ./project -prune -o -type f -print | sort"
fi

# beat 4: `Main.scala`
beat 4
step "$editor" src/main/scala/$pkg/Main.scala
look "Main.scala: the two register calls and the two extensions"

# beat 5: `ItemEntity.scala`, the addItem handler
beat 5
step "$editor" src/main/scala/$pkg/application/ItemEntity.scala
look "ItemEntity.scala: select addItem"

# beat 6: `sbt test`, sped up to green
beat 6
step caffeinate -i sbt test

# beat 7: `sbt schema`, `docker compose up -d`, `sbt run`
beat 7
step sbt schema
step docker compose up -d
pane1 sbt run
wait_for_service

# beat 8: four `curl` calls, the 400 last
beat 8
step "curl -XPOST localhost:9000/items/i1 -H 'content-type: application/json' -d '{\"name\":\"Widget\",\"count\":2}'"
step curl localhost:9000/items/i1
step curl localhost:9000/items/
step "curl -i -XPOST localhost:9000/items/i2 -H 'content-type: application/json' -d '{\"name\":\"Widget\",\"count\":0}'"

# beat 9: `ankka local console`, the trace tree. The console stays in the foreground, so the command
# is shown here and run behind the picture; the browser is the shot.
beat 9
printf '\n\033[33m❯\033[0m %s\n' "ankka local console"
beatlog show "ankka local console"
[ "${STEPS_AUTO:-}" = 1 ] || read -r -s
ankka local console --no-open >/dev/null 2>&1 &
console_pid=$!
for _ in $(seq 1 30); do curl -sf -o /dev/null localhost:9889/ && break; sleep 1; done
curl -sf -o /dev/null localhost:9889/ || { echo "the console did not answer on :9889" >&2; exit 1; }
[ "${STEPS_AUTO:-}" = 1 ] || open http://localhost:9889
look "Browser: Traces, open the POST to items i1, and show the trace tree"
kill "$console_pid" 2>/dev/null || true

# beat 10: `sbt Docker/publishLocal`, `kind load`, `service.json`. The local service is stopped
# first, off the picture: two sbt in one project wait on each other.
offscreen
stop_pane1
note "Bring the terminal back to the front."
beat 10
step caffeinate -i sbt Docker/publishLocal
step kind load docker-image orders:latest --name ankka
step cat service.json

# beat 11: apply, the list while it comes up, the list when Ready
beat 11
step ankka services apply -f service.json
step ankka services list
until ankka services list | grep 'orders *Ready' >/dev/null; do sleep 5; done
step ankka services list

# beat 12: expose, write, and the read that is also the cold open
beat 12
step ankka services expose orders
for _ in $(seq 1 60); do eval "curl -sf -o /dev/null $CA https://$HOST/items/" && break; sleep 2; done
step "curl $CA -XPOST https://$HOST/items/i1 -H 'content-type: application/json' -d '{\"name\":\"Widget\",\"count\":2}'"
mark 1
step "curl $CA https://$HOST/items/i1"
[ "${STEPS_AUTO:-}" = 1 ] || sleep 3

# beat 13: DG-01; beat 14: the end card
offscreen
note "That is the end. Stop the recording."
