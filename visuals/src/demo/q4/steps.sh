#!/usr/bin/env bash
# Q4 Change the domain: every command the episode types, in beat order.
# Follows docs/get-started/first-service-scala.md, "Change the domain", ankka 0.20.0.
#
# The code changes are not typed: the rough take edits by hand in the editor, the clean take applies
# patches/<n>-<file>.diff, generated from the template and the docs by make-patches.py. Both takes end
# with the same files. Run from anywhere; it works in ~/demo/orders.
set -euo pipefail
. "$(cd "$(dirname "$0")/.." && pwd)/lib.sh"
PATCHES="$(cd "$(dirname "$0")" && pwd)/patches"
cd "$ORDERS"

# beat 3: CD-02 "The domain"; domain/Item.scala: Renamed added, onRenamed added
step git apply "$PATCHES/1-domain-Item.scala.diff"

# beats 4 to 6: CD-02 "The entity"; applyEvent case, the rename handler, the wire name "rename"
step git apply "$PATCHES/2-application-ItemEntity.scala.diff"

# (the docs' step the script's beats skip) application/ItemRows.scala: the view's match is no longer
# exhaustive without a Renamed case; the compiler reports it if you forget
step git apply "$PATCHES/3-application-ItemRows.scala.diff"

# beat 8: CD-02 "The route"; api/ItemEndpoint.scala: the Rename codec and postBody("/{id}/name")
step git apply "$PATCHES/4-api-ItemEndpoint.scala.diff"

# beat 9: CD-02 "The test"; ItemEntitySuite: a rename case, then the suite
step git apply "$PATCHES/5-test-ItemEntitySuite.scala.diff"
step sbt test

# beat 10: run it, rename, read (the service was stopped at the start of the episode)
pane1 sbt run
wait_for_port 9000
step "curl -XPOST localhost:9000/items/i1 -H 'content-type: application/json' -d '{\"name\":\"Sprocket\"}'"
step curl localhost:9000/items/i1

# beat 11: the journal holds two events for i1; shown in the local console's state for i1 (get-item)
note "ankka local console: open i1's state; both events are behind it. Nothing was updated in place."

# beat 12: commit; the next episode hands the project to a coding agent
step git add -A
step 'git commit -m "feat: rename an item"'

# a dry run stops the service it started; a take leaves pane 1 to the person
[ -n "$PANE1_PID" ] && kill "$PANE1_PID" 2>/dev/null || true
