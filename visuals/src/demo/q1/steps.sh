#!/usr/bin/env bash
# Q1 "Install the tools": every command the episode types, in beat order.
# Source: scripts/Q1-install.md and docs/get-started/install.md (ankka 0.20.0).
#
# Drive it: each step prints the command, waits for Enter, runs it. STEPS_AUTO=1 skips the waits.
# Beat 1 (the cold open, `ankka version` returning 0.20.0) is recorded after beat 5 and cut to the
# front; it is beat 5's second command.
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

step() {
  printf '\n\033[33m❯\033[0m %s\n' "$*"
  [ "${STEPS_AUTO:-}" = 1 ] || read -r -s
  eval "$@"
}
note() { printf '\n\033[2m# %s\033[0m\n' "$*"; }
# a step whose command exits non-zero by design (the CLI's help exits 2)
step_any() {
  printf '\n\033[33m❯\033[0m %s\n' "$*"
  [ "${STEPS_AUTO:-}" = 1 ] || read -r -s
  eval "$@" || true
}

clear   # the first frame is the prompt, not the path of this script

# beat 4: SC-01: `java -version`, `sbt --version`, `docker version`
step java -version
step sbt --version
step docker version

# beat 5: SC-01: `brew install thinkmorestupidless/tap/ankka`, `ankka version`
step brew install thinkmorestupidless/tap/ankka
step ankka version

# beat 6: the releases page, briefly, then the `curl`, `shasum`, `tar` lines
# Run for real in a scratch directory so the checksum check is seen passing. The lines are the
# docs' own, with this machine's platform and the recorded version.
note "the releases page: https://github.com/thinkmorestupidless/ankka/releases"
step 'cd "$(mktemp -d)"'
step version=0.20.0
step platform=macos-arm64
step 'base="https://github.com/thinkmorestupidless/ankka/releases/download/v$version"'
step 'curl -LO "$base/ankka-cli-$version-$platform.tar.gz" -LO "$base/ankka-cli-$version-$platform.tar.gz.sha256"'
step 'shasum -a 256 --check "ankka-cli-$version-$platform.tar.gz.sha256"'
step 'tar -xzf "ankka-cli-$version-$platform.tar.gz"'
step ./ankka version
scratch="$PWD"
step cd ~
rm -rf "$scratch"

# beat 7: the install page's prerequisites table, the other languages' rows (Python, TypeScript, Go, Rust, Java, Kotlin)
note "browser: docs.ankka.cloud, Install the tools, the prerequisites table"

# beat 8: terminal: `ankka --help`, the command list (no arguments prints the same list under an
# error line, and both exit 2)
step_any ankka --help

# beat 9: CD-04
note "end card: Q2 Your first service in Scala; X5 One journal, seven languages"
