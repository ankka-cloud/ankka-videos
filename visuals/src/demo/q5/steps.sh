#!/usr/bin/env bash
# Q5 Work with a coding agent: every command the episode types, in beat order.
# Follows docs/get-started/coding-agents.md, ankka 0.20.0.
#
# The Claude Code session is driven by hand. The prompts to type are the `note` lines, fixed so takes
# are comparable; a model's output differs between takes and the voice never claims otherwise.
# Run from anywhere; it works in ~/demo/orders.
set -euo pipefail
. "$(cd "$(dirname "$0")/.." && pwd)/lib.sh"
cd "$ORDERS"

# beat 4: what the template gave the agent
step ls .claude/skills
step cat .mcp.json

# the service runs during the session so the agent's local tools have something to act on
pane1 sbt run
wait_for_port 9000

# beat 5: CD-02 "Ask"; Claude Code opens, the request pasted (the .mcp.json trust prompt was answered
# off camera, see reset.sh)
step claude
note "type: Add a way to remove a quantity of an item. Removing more than the item holds is refused. Expose it as a route. Keep the tests at three levels."
# beats 6 to 8: the agent loads ankka-entities, writes the change, runs sbt test
# beat 9: CD-02 "Act"; the agent uses list_local_services, call_local_endpoint, local_traces
note "if the agent has not acted on the running service, type: The service is running on this machine. Call the new route and read its trace."
# beat 10: the inspect skill
note "type: Use the ankka-inspect skill to check the running service against the request, scenario by scenario."
# leave Claude Code (ctrl-d) before the next step

# beat 11: read the diff before committing; the agent proposed, you decide
step git diff --stat
step git add -A
step 'git commit -m "feat: remove a quantity of an item"'

# beat 12: for a project not made from the template
# /plugin marketplace add thinkmorestupidless/ankka-marketplace     (inside Claude Code)
# /plugin install ankka@ankka
step ankka mcp install --dry-run

[ -n "$PANE1_PID" ] && kill "$PANE1_PID" 2>/dev/null || true
