#!/usr/bin/env bash
# Q1 "Install the tools": put this machine in the episode's starting state.
#
# Starting state (plan/production.md): a machine without the CLI, Docker running, sbt installed.
#
# Touches:   the Homebrew formula `ankka` (uninstalled, after a `yes`)
# Checks:    java 21, sbt, a running Docker daemon, that no other `ankka` is left on the PATH
# Leaves:    ~/.ankka (the CLI's settings), ~/demo, Docker volumes, everything else
set -euo pipefail

# no "ankka version Y is available" line in a take, should a newer release exist on the day
export ANKKA_NO_UPDATE_CHECK=1

# the JDK the series records with, as the recording shell (terminal/ankka-video.zsh) selects it;
# a jenv or sdkman default elsewhere on this machine does not count
jdk21="/opt/homebrew/opt/openjdk@21/libexec/openjdk.jdk/Contents/Home"
if [ -x "$jdk21/bin/java" ]; then
  export JAVA_HOME="$jdk21"
  export PATH="$JAVA_HOME/bin:$PATH"
fi

say() { printf '%s\n' "$*"; }
confirm() {
  local answer
  printf '%s [yes/no] ' "$1"
  read -r answer
  [ "$answer" = yes ] || { say "not done"; exit 1; }
}

say "Q1 reset: a machine without the ankka CLI, Docker running, JDK 21 and sbt present."
say

# the prerequisites the episode shows being checked, not installed
if ! java -version 2>&1 | grep '"21' >/dev/null; then
  say "java 21 is not the JDK this shell runs:"; java -version 2>&1 | head -1
  say "install it with: brew install openjdk@21"; exit 1
fi
command -v sbt >/dev/null || { say "sbt is not on the PATH"; exit 1; }
docker info >/dev/null 2>&1 || { say "Docker is not running"; exit 1; }
say "java 21, sbt and Docker: present"

# the tap at its current formula now, so the take's `brew install` neither auto-updates on
# screen (the recording shell sets HOMEBREW_NO_AUTO_UPDATE) nor installs a stale version
brew update >/dev/null 2>&1 || { say "brew update failed"; exit 1; }
say "Homebrew updated"

# the CLI, if Homebrew installed it
if brew list --formula ankka >/dev/null 2>&1; then  # (not a grep -q pipe: pipefail turns SIGPIPE into "absent")
  say
  say "About to: brew uninstall ankka  (the formula from thinkmorestupidless/tap)"
  confirm "Uninstall the ankka CLI?"
  HOMEBREW_NO_AUTOREMOVE=1 brew uninstall ankka
else
  say "the Homebrew formula ankka is not installed"
fi

# anything else answering to `ankka` would spoil beat 1 and beat 5
if command -v ankka >/dev/null; then
  say
  say "an ankka is still on the PATH: $(command -v ankka)"
  say "it is not Homebrew's; move it aside by hand before recording (not done by this script)"
  exit 1
fi

say
say "ready for Q1: no ankka on the PATH"
