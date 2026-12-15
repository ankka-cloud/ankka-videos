#!/usr/bin/env bash
# Q3 "Watch it in the local console": every command the episode types, in beat order.
# Source: scripts/Q3-local-console.md, docs/operate/local-console.md and the console section of
# docs/get-started/first-service-scala.md (ankka 0.20.0).
#
# One typed command. Pane 1 holds `sbt run` from Q2; the console runs in a third pane or in pane 2
# after this script, because it stays in the foreground until ctrl-c. The rest of the episode is in
# the browser; those beats are printed as notes so the take follows the same order.
# Beat 1 (the cold open: the trace tree) is beat 6's screen, cut to the front.
set -euo pipefail

# no "ankka version Y is available" line in a take, should a newer release exist on the day
export ANKKA_NO_UPDATE_CHECK=1

step() {
  printf '\n\033[33m❯\033[0m %s\n' "$*"
  [ "${STEPS_AUTO:-}" = 1 ] || read -r -s
  eval "$@"
}
note() { printf '\n\033[2m# %s\033[0m\n' "$*"; }

curl -sf -o /dev/null localhost:9000/items/ || { echo "orders is not answering on :9000; run reset.sh" >&2; exit 1; }

# beat 3: SC-06: `ankka local console`, the browser opens on 9889
if [ "${STEPS_AUTO:-}" = 1 ]; then
  # dry run: start it, prove it answers, stop it
  step "ankka local console --no-open & console_pid=\$!"
  for _ in $(seq 1 30); do curl -sf -o /dev/null localhost:9889/ && break; sleep 1; done
  curl -sf -o /dev/null localhost:9889/ || { echo "the console did not answer on :9889" >&2; exit 1; }
  kill "$console_pid"; wait "$console_pid" 2>/dev/null || true
else
  note "this stays in the foreground; the browser opens at http://localhost:9889"
  step ankka local console
fi

# beat 4: SC-06: the service's components
note "browser: Components, the two registered components (item, item-rows)"

# beat 5: SC-06: the route form, `POST /items/i1` sent
note "browser: Invoke, POST /{id} with id i1 and body {\"name\":\"Widget\",\"count\":2}, send"

# beat 6: SC-06: the trace; DG-13 beside it
note "browser: Traces, open the POST; diagram DG-13 beside it"

# beat 7: SC-06: the entity's state via `get-item`
note "browser: Components, item, entity id i1, run get-item"

# beat 8: SC-06: `add-item` refused
note "browser: the same form, add-item: refused, 405, a command not a query"

# beat 9: SC-06: the components list again, briefly
note "browser: Components again; the Agents tab, empty for this service"

# beat 10: CD-04
note "end card: Q4 Change the domain; X10 Where every piece of state lives"
note "leave sbt run in pane 1 and stop the console: Q4 starts from Q3 finished, service stopped"
