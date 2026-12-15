#!/usr/bin/env bash
# Q3 "Watch it in the local console": put this machine in the episode's starting state.
#
# Starting state (plan/production.md): Q2 finished, `orders` running on :9000 with `i1` written.
# Nothing may be listening on :9889 (the console is what the episode starts).
#
# Touches:   Postgres for ~/demo/orders (`docker compose up -d`, not destructive)
#            the item i1 (written only if it is not there)
# Checks:    ~/demo/orders exists with the marker, the service answers on :9000, :9889 is free
# Asks you:  to start `sbt run` in pane 1 if the service is not answering (it does not start it)
# Leaves:    everything else; nothing here needs a `yes`
set -euo pipefail

# no "ankka version Y is available" line in a take, should a newer release exist on the day
export ANKKA_NO_UPDATE_CHECK=1

say() { printf '%s\n' "$*"; }
port_in_use() { lsof -nP -iTCP:"$1" -sTCP:LISTEN >/dev/null 2>&1; }
answering() { curl -sf -o /dev/null localhost:9000/items/; }

demo="$HOME/demo"
say "Q3 reset: Q2 finished, orders on :9000 with i1 written, no console running."
say

[ -f "$demo/.ankka-demo" ] && [ -f "$demo/orders/docker-compose.yml" ] \
  || { say "$demo/orders is not the Q2 service; run q2/reset.sh and q2/steps.sh first"; exit 1; }
docker info >/dev/null 2>&1 || { say "Docker is not running"; exit 1; }

(cd "$demo/orders" && docker compose up -d --wait)

if ! answering; then
  if port_in_use 9000; then
    say "something that is not the service is listening on :9000; stop it before recording:"
    lsof -nP -iTCP:9000 -sTCP:LISTEN | tail -n +2
    exit 1
  fi
  say
  say "the service is not running. In pane 1:"
  say "    cd ~/demo/orders && sbt run"
  printf 'press Enter here once it logs its routes '
  read -r
  for _ in $(seq 1 120); do answering && break; sleep 1; done
  answering || { say "still no answer on :9000"; exit 1; }
fi

# i1: there from Q2, or written once (a second POST would add to the count)
if curl -sf localhost:9000/items/i1 | grep '"name":"Widget"' >/dev/null; then
  say "i1 is there: $(curl -sf localhost:9000/items/i1)"
else
  curl -sf -XPOST localhost:9000/items/i1 -H 'content-type: application/json' -d '{"name":"Widget","count":2}'
  say "i1 written: $(curl -sf localhost:9000/items/i1)"
fi

if port_in_use 9889; then
  say
  say "a console is already listening on :9889; stop it (ctrl-c in its pane) before recording:"
  lsof -nP -iTCP:9889 -sTCP:LISTEN | tail -n +2
  exit 1
fi

say
say "ready for Q3: orders answering on :9000, i1 present, :9889 free"
