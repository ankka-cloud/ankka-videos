#!/usr/bin/env bash
# Q6 Deploy to a local platform: every command the episode types, in beat order.
# Follows docs/get-started/deploy-locally.md and docs/platform/install-local.md, ankka 0.20.0.
#
# Beats 3 to 6 run from the ankka repository checked out beside the project (~/demo/ankka at v0.20.0);
# beats 7 onwards from ~/demo/orders. Record the deploy under `caffeinate -i`: a sleeping Mac pauses
# Docker while the script's waits count.
set -euo pipefail
. "$(cd "$(dirname "$0")/.." && pwd)/lib.sh"
ANKKA_REPO="$DEMO/ankka"
HOST="orders-checkout.127.0.0.1.sslip.io:8443"
cd "$ANKKA_REPO"

# beat 3: CD-02 "Create the platform"; the cluster from this config (it publishes 8080 and 8443,
# which kind can only do at creation), then the deploy script; eleven minutes here
step kind create cluster --name ankka --config kustomization/kind.yaml
step ./kustomization/deploy-local.sh

# beat 4: CD-02 "Point the CLI at it"
step ankka config set url https://api.127.0.0.1.sslip.io:8443
step ankka config set ca ~/.ankka/local-ca.crt

# beat 5: login prints an address and a code; sign in as dev / dev in the browser; cut to whoami
step ankka login
step ankka whoami

# beat 6: an organization, a project, the project set once
step 'ankka organizations create acme --name "Acme Corp"'
step ankka projects create checkout --name Checkout -O acme
step ankka config set project checkout

# beat 7: CD-02 "Build and load"; from the orders project
cd "$ORDERS"
step sbt Docker/publishLocal
step kind load docker-image orders:latest --name ankka

# beat 8: CD-02 "Apply"; the descriptor on screen
step cat service.json

# beat 9: apply records the desired state and returns
step ankka services apply -f service.json
step ankka services list

# beat 10: AN-03 over DG-07 while it comes up; list again when Ready
until ankka services list | grep 'orders *Ready' >/dev/null; do sleep 5; done
step ankka services list

# beat 11: the full status, including the database the platform provisioned
step ankka services get orders

# beat 12: CD-02 "Expose"; DG-16: the hostname is <service>-<project>.<base domain>
step ankka services expose orders

# beat 13: write and read over HTTPS with the local root (the deployed service has its own, empty
# database, so the item is written first, as the docs do)
step "curl --cacert ~/.ankka/local-ca.crt -XPOST https://$HOST/items/i1 -H 'content-type: application/json' -d '{\"name\":\"Widget\",\"count\":2}'"
step "curl --cacert ~/.ankka/local-ca.crt https://$HOST/items/i1"

# beat 14: CD-02 "Operate"; the logs
step ankka services logs orders

# beat 15: a restart; GEN goes up by one
step ankka services restart orders
step ankka services list

# beat 16: who did what, when
step ankka services history orders
