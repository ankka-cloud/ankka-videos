# Sourced by a steps.sh. Writes when each beat and each command of a take happened, so
# takes/cut.py can cut the screen recording into one clip per beat with no editing by hand.
#
#   BEAT_EP=Q2            set by the steps.sh before sourcing
#   beat N                the screen now shows beat N; the clip runs until the next beat or offscreen
#   mark N                beat N is also cut from here to the end of the current beat (a cold open)
#   offscreen             what follows is not on the recording (a diagram beat); ends the current clip
#   beatlog show|run|done <command>    called by step(): printed, Enter pressed, finished
#
#   cue <text>           something for the person driving the take, never for the viewer; see below
#
# The log is ~/Movies/ankka-videos/<id>/beats-<start>.log (ANKKA_VIDEO_OUT moves the root), one line
# per event: seconds since the epoch, the event, its text.

BEAT_LOG="${ANKKA_VIDEO_OUT:-$HOME/Movies/ankka-videos}/${BEAT_EP:?set BEAT_EP}/beats-$(date +%Y%m%d-%H%M%S).log"
mkdir -p "$(dirname "$BEAT_LOG")"

beatlog() {
  local kind="$1"; shift
  printf '%s %s %s\n' "$(python3 -c 'import time; print(f"{time.time():.3f}")')" "$kind" "$*" >> "$BEAT_LOG"
}
beat() { beatlog beat "$1"; }
mark() { beatlog mark "$1"; }
offscreen() { beatlog off; }
trap 'beatlog end' EXIT
beatlog start "$BEAT_EP"

# A cue is for whoever drives the take ("run it in pane 1, then press Enter"). It must not land in
# the recorded terminal, so by default it is spoken; the voice-over is recorded separately and the
# assembly takes no sound from the screen recording. STEPS_CUE picks another place:
#   say        spoken (the default)
#   /dev/ttysNNN   written to that terminal, one that is not being captured (`tty` prints its name)
#   print      printed dim in this terminal, as before; for a rough take or a dry run
#   off        nowhere
cue() {
  beatlog cue "$*"
  case "${STEPS_CUE:-say}" in
    say)   say -r 210 -- "$*" >/dev/null 2>&1 & ;;
    print) printf '\033[2m# %s\033[0m\n' "$*" ;;
    off)   ;;
    *)     printf '\033[2m# %s\033[0m\n' "$*" > "$STEPS_CUE" ;;
  esac
}
