#!/usr/bin/env bash
# Q2 "Your first service in Scala": every command the episode types, in beat order.
# Source: scripts/Q2-first-service-scala.md and docs/get-started/first-service-scala.md up to
# "Watch it in the local console" (ankka 0.20.0).
#
# Two panes. Pane 1 holds `sbt run`; pane 2 drives this script. A step for pane 1 is not run here:
# you are told to run it (a cue) and the script waits. STEPS_AUTO=1 skips every wait and runs the
# pane 1 commands itself in the background, for a dry run.
# Only commands appear in this terminal. Everything addressed to you (what to look at, what to do in
# pane 1, which diagram comes next) is a cue: spoken by default, see STEPS_CUE in ../beatlog.sh.
# Beat 1 (the cold open: `curl localhost:9000/items/i1` after the restart) is beat 13's last
# command, cut to the front.
set -euo pipefail

# no "ankka version Y is available" line in a take, should a newer release exist on the day
export ANKKA_NO_UPDATE_CHECK=1

BEAT_EP=Q2
source "$(dirname "$0")/../beatlog.sh"

step() {
  printf '\n\033[33m❯\033[0m %s\n' "$*"
  beatlog show "$*"
  [ "${STEPS_AUTO:-}" = 1 ] || read -r -s
  beatlog run "$*"
  eval "$@"
  beatlog done "$*"
}
# something to read or do by hand (an editor): the wait is part of the picture, so it is kept whole
look() {
  beatlog look "$*"
  [ "${STEPS_AUTO:-}" = 1 ] || { cue "$*. Press Enter when it has been on screen long enough."; read -r -s; }
  beatlog looked "$*"
}
note() { cue "$*"; }
# a command the viewer sees typed and that is never run
typed() {
  printf '\n\033[33m❯\033[0m %s\n' "$*"
  beatlog show "$*"
  [ "${STEPS_AUTO:-}" = 1 ] || read -r -s
}
# a command for pane 1: you type it there; the script waits until the service answers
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
  for i in $(seq 1 120); do
    curl -sf -o /dev/null localhost:9000/items/ && { beatlog done "pane1 sbt run"; return 0; }
    sleep 1
  done
  echo "the service did not answer on :9000 within two minutes" >&2; exit 1
}
stop_pane1() {
  if [ "${STEPS_AUTO:-}" = 1 ]; then
    [ -n "$pane1_pid" ] && { kill "$pane1_pid" 2>/dev/null || true; wait "$pane1_pid" 2>/dev/null || true; }
    while curl -sf -o /dev/null localhost:9000/items/; do sleep 1; done
  else
    cue "Pane 1: stop it with control C, then press Enter here."; read -r -s
  fi
}
editor="${DEMO_EDITOR:-code}"
# VS Code without its shell command installed: use the one inside the application
vscode="/Applications/Visual Studio Code.app/Contents/Resources/app/bin/code"
if ! command -v code >/dev/null && [ -x "$vscode" ]; then code() { "$vscode" "$@"; }; fi   # the take still shows `code`
pkg="com/example/orders"   # ankka init's default package, com.example.<name>

# beat 3: CD-02 "Create the service"; SC-02: `ankka init orders`, `cd orders`
beat 3
# an editor window left open on the last take's project puts its .metals folder back after the reset
if [ -e ~/demo/orders ]; then
  echo "~/demo/orders exists: close the VS Code window that has it open, then run reset.sh again" >&2
  exit 1
fi
step cd ~/demo
touch ~/demo/.ankka-demo          # the marker reset.sh looks for; not shown
step ankka init orders
step cd orders

# beat 4: SC-02: the tree; DG-06 brackets appear over it
beat 4
if command -v tree >/dev/null; then
  step "tree -I 'target|project' --noreport"
else
  step "find . -path ./target -prune -o -path ./project -prune -o -type f -print | sort"
fi

# beat 5: SC-02: `Main.scala`
beat 5
step "$editor" src/main/scala/$pkg/Main.scala
look "Main.scala: the two register calls and the two extensions"

# beat 6: SC-02: `ItemEntity.scala`, `addItem` selected
beat 6
step "$editor" src/main/scala/$pkg/application/ItemEntity.scala
look "ItemEntity.scala: select addItem"

# beat 7: DG-03 builds, four stations
offscreen
note "Next is a diagram, DG-03. Nothing to do on screen."

# beat 8: SC-02: the companion object, `command(\"add-item\")`, `query(\"get-item\")`
beat 8
look "ItemEntity.scala: scroll to object ItemEntity, the command and query lines"

# beat 9: CD-02 "Run the tests"; SC-03: `sbt test`
beat 9
step caffeinate -i sbt test

# beat 10: CD-02 "Run it"; SC-04: `sbt schema`, `docker compose up -d`
beat 10
step sbt schema
step docker compose up -d

# beat 11: SC-04: `sbt run`, the routes logged
beat 11
pane1 sbt run
wait_for_service

# beat 12: SC-04: the four `curl` calls
beat 12
step "curl -XPOST localhost:9000/items/i1 -H 'content-type: application/json' -d '{\"name\":\"Widget\",\"count\":2}'"
step curl localhost:9000/items/i1
step curl localhost:9000/items/
step "curl -XPOST localhost:9000/items/i2 -H 'content-type: application/json' -d '{\"name\":\"Widget\",\"count\":0}'"

# beat 13: CD-02 "Stop it and start it again"; SC-05: ctrl-c, `sbt run`, `curl`
beat 13
stop_pane1
pane1 sbt run
wait_for_service
mark 1                            # the cold open is this last command, cut to the front
step curl localhost:9000/items/i1
[ "${STEPS_AUTO:-}" = 1 ] || sleep 3   # hold the answer on screen

# beat 14: DG-05, then AN-02
offscreen
note "Next are two diagrams. Nothing to do on screen."

# beat 15: `docker compose down -v` typed but not run, as a note
beat 15
typed "docker compose down -v && sbt schema && docker compose up -d"

# beat 16: CD-04
[ "${STEPS_AUTO:-}" = 1 ] || sleep 3
offscreen
note "That is the end. Stop the recording, and leave s b t run going in pane 1 for Q3."
[ "${STEPS_AUTO:-}" = 1 ] && stop_pane1 || true
