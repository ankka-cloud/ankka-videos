# Shared by every episode's reset.sh and steps.sh. Source it; do not run it.
#
#   step <command...>      print the command as the terminal shows it, wait for Enter, run it
#   pane1 <command...>     a long-lived command for the other pane (sbt run): printed here and waited
#                          for, run there; under STEPS_AUTO=1 it runs here in the background ($PANE1_PID)
#   note <text>            print something the take does by hand (a browser, an editor, a prompt), wait
#   confirm <text>         ask for a literal `yes` before a destructive action; anything else aborts
#   wait_for_port <port>   block until something answers on localhost:<port> (up to 5 minutes)
#   require_marker         refuse unless ~/demo/.ankka-demo exists (Q2's steps write it)
#
# STEPS_AUTO=1 skips every wait, for a dry run of a steps.sh; it never skips a confirm.

# no "ankka version Y is available" line in a take, should a newer release exist on the day
export ANKKA_NO_UPDATE_CHECK=1

DEMO="${DEMO:-$HOME/demo}"
ORDERS="$DEMO/orders"
MARKER="$DEMO/.ankka-demo"

_pause() {
  if [ -z "${STEPS_AUTO:-}" ]; then
    read -r _ </dev/tty
  fi
}

step() {
  printf '\n\033[1;33m❯\033[0m %s\n' "$*"
  _pause
  eval "$@"
}

PANE1_PID=""
pane1() {
  printf '\n\033[36mpane 1 ❯\033[0m %s\n' "$*"
  if [ -n "${STEPS_AUTO:-}" ]; then
    eval "$@" >/tmp/ankka-demo-pane1.log 2>&1 &
    PANE1_PID=$!
  else
    printf '\033[2m# run it in pane 1, then press Enter here\033[0m\n'
    _pause
  fi
}

note() {
  printf '\n\033[2m# %s\033[0m\n' "$*"
  _pause
}

confirm() {
  printf '\n%s\n' "$*"
  printf 'type yes to continue: '
  local answer
  read -r answer </dev/tty
  if [ "$answer" != "yes" ]; then
    echo "aborted; nothing done"
    exit 1
  fi
}

wait_for_port() {
  local port="$1" tries=0
  until nc -z 127.0.0.1 "$port" 2>/dev/null; do
    tries=$((tries + 1))
    if [ "$tries" -gt 300 ]; then
      echo "nothing answered on :$port after five minutes" >&2
      return 1
    fi
    sleep 1
  done
}

require_marker() {
  if [ ! -f "$MARKER" ]; then
    echo "refusing: $MARKER is absent, so Q2 has not been run on this machine" >&2
    exit 1
  fi
}
