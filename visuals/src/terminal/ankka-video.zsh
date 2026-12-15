# The recording shell. Sourced by the ankka-video terminal profile at start.
#
# One amber chevron, nothing else: no path, no git branch, no clock, no right prompt. The
# episode's screen column says where we are; the voice says what is happening. History is
# kept apart from the real shell's so a recording never shows a real command, and nothing
# written here leaks back.

export ANKKA_VIDEO=1
export HISTFILE="$HOME/.ankka-video-history"
export HISTSIZE=2000
export SAVEHIST=2000
export LANG=en_GB.UTF-8
export TERM=xterm-256color

# no oh-my-zsh, starship or powerlevel in this shell
unset RPROMPT RPS1
precmd() { :; }
preexec() { :; }
PROMPT='%F{#f0b83c}❯%f '

# the demo's tools, nothing from the real machine's dotfiles
export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin:$HOME/.local/bin"
# the JDK the series records with: Homebrew's openjdk@21, not jenv's shims or the newest JDK
export JAVA_HOME="/opt/homebrew/opt/openjdk@21/libexec/openjdk.jdk/Contents/Home"
export PATH="$JAVA_HOME/bin:$PATH"
# Homebrew with nothing on screen but the install: no auto-update banner (reset.sh updates), no
# environment hints, no analytics line; the tap-trust and Command Line Tools warnings are the
# machine's, see src/demo/README.md
export HOMEBREW_NO_AUTO_UPDATE=1
export HOMEBREW_NO_ENV_HINTS=1
export HOMEBREW_NO_ANALYTICS=1
# no "ankka version Y is available" line, should a newer release exist on recording day
export ANKKA_NO_UPDATE_CHECK=1
export PAGER=cat
export GIT_PAGER=cat
export CLICOLOR=1
export LSCOLORS=gxfxcxdxbxegedabagacad

# one command per line, no autosuggestions or syntax colouring
unsetopt share_history
setopt no_beep

cd "$HOME/demo" 2>/dev/null || cd "$HOME"
