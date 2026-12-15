# Q1: Install the tools

Tier: quickstart 1. Length: 4:00. Pairs with `docs/get-started/install.md`. Names next: Q2.
Names why: X5 (what the sidecar image is and why only three languages need it).
Takeaway: ankka is three things: libraries your service depends on, the `ankka` CLI, and a
platform to deploy to; this episode installs the first two.
Starts from: no `ankka` on the machine; Docker Desktop or OrbStack running; a JDK 21 and sbt present
(shown being checked, not installed).
Visuals: CD-01, SC-01, DG-14, CD-04.
Takes: rough 2026-11-12, 4:14 and a second at 3:39 (`takes/Q1/rough-2026-11-12-1312.srt`); the
voice column below is their transcript, corrected. Clean take 2026-11-12, 3:00, silent, 2560 × 1440.
Voice-over not yet recorded.

## Beats

Times are where each beat fell in the rough take.

| # | Screen | Voice |
|---|---|---|
| 1 (0:00) | terminal: `ankka version` returning `0.20.0`; recorded as beat 5's second command and cut to the front | At the end of this, you have the ankka command on your path, your build can resolve the libraries, and you can create a service. Four minutes. |
| 2 | CD-01 | |
| 3 (0:13) | DG-14 builds: libraries, CLI, platform (the platform region greyed) | ankka is used through three things. Libraries your service depends on. A command-line tool. And a platform to deploy to. The platform has its own episode, and you only need it when you deploy. This episode installs the first two. |
| 4 (0:31) | SC-01: `java -version`, `sbt --version`, `docker version` | First, what a Scala service needs on your machine. A JDK, version 21. sbt, because ankka init uses it to expand the template. And Docker. You need Docker even for a service you never deploy, because the test kit starts a throwaway Postgres in a container. There is no model API key anywhere in this. Nothing in the series calls a model until the agent episode. |
| 5 (1:02) | SC-01: `brew install thinkmorestupidless/tap/ankka`, then `ankka version` | On a Mac, or on Linux with Homebrew, the CLI comes from ankka's tap. One command. It installs a native executable, so there is no JVM to start and no pause when you run it. ankka version prints 0.20.0. That is the version this whole series records with. Later, brew upgrade ankka moves you to a newer release. |
| 6 (1:34) | the releases page, briefly, then `cd "$(mktemp -d)"`, the four `version`, `platform`, `base`, `curl` lines, `shasum`, `tar`, `./ankka version` | Without Homebrew, every release carries the CLI as one executable per platform. Linux and macOS, x64 and arm64, each beside a checksum file. Pick the version and the platform, download both files, check the checksum, and unpack. There is the OK. One file comes out, called ankka. Put it on your path and you are done. I am doing this in a scratch directory because the Homebrew one is already installed. Two notes. The Linux builds need glibc 2.35 or later, so they do not run on Alpine. And the macOS builds are not signed by Apple, so download them with curl, as here, not through a browser. Gatekeeper refuses a browser download until you clear the quarantine attribute. |
| 7 (2:51) | the docs install page, the prerequisites table, the other languages' rows | This series starts in Scala, and the install page lists the other languages. Python, TypeScript, Go, Rust, Java and Kotlin each have a row here, and each has its own first-service episode. You only need that row for that episode. Three of them, Python, TypeScript and Go, also pull a container image called the sidecar. What the sidecar is, and why those three need it, is the explainer called One journal, seven languages. Not this one. |
| 8 (3:37) | terminal: `ankka --help`, the command list | That is the install. This list is what the rest of the series uses. init makes a service from a template. local runs it on this machine and lets you look inside. login and services talk to a platform. And mcp gives an AI assistant the same tools you have here. So: libraries, a command-line tool, and a platform. Two of the three are on your machine now. |
| 9 (4:06) | CD-04: Q2 "Your first service in Scala", X5 | Next, your first service in Scala. Fifteen minutes, from a template to a running service you can change. |

Corrections from the rough take: "at least version 21" is "version 21" (the install page names
21, not a minimum); "everything in the series calls the model" was a slip for "nothing"; "usually in
the cloud but could really run anywhere" is cut (where a platform runs is Q6 and Q8).

## Cut points (shorts)
- S-03: beats 5 and 8, "one brew install, the whole CLI", 30 s.

## Tangents
- Where the platform runs (a laptop, a cloud): Q6, Q8, X7, not here.
- Installing from a checkout (`sbt cli/stage`) for a CLI newer than the release: a line in the description, not the video.
- Gatekeeper and the quarantine attribute for browser downloads: description.

## Pinned comment
```
brew install thinkmorestupidless/tap/ankka
ankka version
```
Other platforms: https://github.com/thinkmorestupidless/ankka/releases (one executable per platform, with a `.sha256`).
Recorded with ankka 0.20.0.
