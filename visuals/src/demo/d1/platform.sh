#!/usr/bin/env bash
# D1 the demo: stand up the local platform the demo deploys to. Off camera, once; D1 starts with it up.
# It is Q6's beats 3 to 6 (docs/platform/install-local.md, ankka 0.20.0) without the take.
#
# Does, each only if it is not already so:
#   ~/demo/ankka                 cloned at v0.20.0 (asks first)
#   kind cluster `ankka`         created from kustomization/kind.yaml (publishes 8080 and 8443)
#   the platform                 ./kustomization/deploy-local.sh, about eleven minutes
#   the CLI                      url and ca set; `ankka login` (a browser: sign in as dev / dev)
#   organization acme, project checkout, and the project set as the default
#   kubectl                      a kubeconfig of its own, ~/.kube/ankka-demo.config; your current context is untouched
# Deletes nothing. Run it under `caffeinate -i`: a sleeping Mac pauses Docker while the waits count.
set -euo pipefail
. "$(cd "$(dirname "$0")/.." && pwd)/lib.sh"
ANKKA_REPO="$DEMO/ankka"
ANKKA_TAG="v0.20.0"
API="https://api.127.0.0.1.sslip.io:8443"
# kind and kubectl work from a kubeconfig of their own, so the machine's current context (which may be
# a real cluster) is never changed and nothing here can reach it
export KUBECONFIG="$HOME/.kube/ankka-demo.config"

mkdir -p "$DEMO"
[ -f "$MARKER" ] || { [ -z "$(ls -A "$DEMO")" ] && touch "$MARKER"; }
require_marker
docker info >/dev/null 2>&1 || { echo "Docker is not running" >&2; exit 1; }

if [ ! -d "$ANKKA_REPO/.git" ]; then
  confirm "- Clone https://github.com/thinkmorestupidless/ankka at $ANKKA_TAG into $ANKKA_REPO?"
  git clone -q --depth 1 --branch "$ANKKA_TAG" https://github.com/thinkmorestupidless/ankka "$ANKKA_REPO"
fi
echo "- $ANKKA_REPO at $(git -C "$ANKKA_REPO" describe --tags --always)"
cd "$ANKKA_REPO"

if ! kind get clusters 2>/dev/null | grep -x ankka >/dev/null; then
  echo "- creating the kind cluster 'ankka'"
  kind create cluster --name ankka --config kustomization/kind.yaml
fi

if ! curl -sk -o /dev/null --max-time 5 "$API"; then
  echo "- deploying the platform (about eleven minutes)"
  ./kustomization/deploy-local.sh
else
  echo "- the platform answers at $API"
fi

ankka config set url "$API"
ankka config set ca ~/.ankka/local-ca.crt
if ! ankka whoami >/dev/null 2>&1; then
  echo "- log in: a browser opens; sign in as dev / dev"
  ankka login
fi
ankka whoami
ankka organizations list 2>/dev/null | grep -w acme >/dev/null || ankka organizations create acme --name "Acme Corp"
ankka projects list 2>/dev/null | grep -w checkout >/dev/null || ankka projects create checkout --name Checkout -O acme
ankka config set project checkout
echo "the platform is up and the CLI is logged in, project checkout. Next: reset.sh"
