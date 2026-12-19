# ankka videos

The plan for ankka's video tutorials: what gets made, for which channel, how the pieces relate,
the visual material they share, and a rough script for every episode. This directory is not a
family repository; nothing here is published by a tag. It is the working file for making the
videos.

*As of 2026-11-16. Recorded against ankka v0.20.0 unless an episode says otherwise.*

## Layout

| Path | Holds |
|---|---|
| `plan/strategy.md` | the three tiers, how they map onto the developer journey, how every piece links to every other |
| `plan/channels.md` | what each channel gets, in what shape, at what cadence, with what call to action |
| `plan/episodes.md` | the full episode list: id, tier, length, docs page, visuals used, shorts derived |
| `plan/production.md` | the recording workflow (rough take, script, clean take, voice-over, assembly), tooling, the demo environment and its reset steps |
| `plan/schedule.md` | the order of making, in batches, and the publishing order |
| `plan/treatments/` | one page per long-form episode (`B`, `P`) before its dry run and script: the application, the sections, the rules specific to it, what must exist first |
| `visuals/style.md` | the one style every diagram, animation, screen capture and card follows |
| `visuals/inventory.md` | every diagram (`DG-`), animation (`AN-`), screen capture (`SC-`) and card (`CD-`), keyed, with the episodes that use each |
| `visuals/src/` | the sources once made: SVG diagrams (`diagrams/`, with `light/` and `tall/` variants), cards, Motion Canvas scenes (`motion/`), backgrounds, terminal, editor and browser profiles, `tokens.json` |
| `visuals/src/profile/` | the family diagram for the organisation's GitHub page, dark and light; `publish/I2.md` says how it goes there |
| `visuals/src/demo/` | one directory per quickstart demo: `reset.sh` to put the machine back, `steps.sh` to drive the take |
| `visuals/resolve/` | the DaVinci Resolve template project and `collect.sh`, which gathers renders into the bins it imports |
| `scripts/` | one rough script per episode, two columns, screen beside voice; `scripts/README.md` gives the shape, `retired/` keeps replaced versions |
| `shorts/inventory.md` | every short: source episode, hook, cut points, call to action, channels |
| `takes/` | the transcript of every take, rough and clean, each episode's `visuals.json`, and the tools that turn a recording into a video: `cut.py`, `voice.py`, `tts.py`, `assemble.py`, `transcribe.sh`, `master.sh` (see `takes/README.md`) |
| `publish/` | each episode's upload sheet and `chapters.py` (see Publishing below) |
| `.claude/skills/` | `spoken-script`, the rules for writing words that are said aloud |

Not in git (`.gitignore`): the renders in `visuals/render/`, every `.mp4` and `.mov`, and `node_modules/`.
Recordings and exports live in `~/Movies/ankka-videos/<id>/`. Render a source again to get its picture
back. This repository is public, so nothing goes into it that should not be read by anyone.

## Ids

- `I1` and `I2` the introductions, `D1` the demo, `Q1`.. the quickstart series, `L1`.. the language variants, `X1`.. the
  explainers, `B1`.. build it, `P1`.. patterns. An episode id is stable once a script exists; retitle freely, never renumber.
- `DG-nn` diagram, `AN-nn` animation, `SC-nn` screen capture, `CD-nn` card. `S-nn` short.

## The five sentences

1. A five-minute demo shows the outcome and almost nothing else.
2. A numbered quickstart series does one thing per episode and points at the explainer for its why.
3. Explainers teach one idea each, mostly diagrams, and are what the shorts are cut from.
4. A build-it episode makes a whole recognisable application in one timed sitting and ends with the
   bill and what it does not do.
5. A patterns episode shows one way of building a kind of system properly, over a real codebase.

## Rules that carry over from the family

ankka's `ankka-brain/voice.md` governs every spoken and on-screen word: plain, declarative, specific;
lowercase `ankka`; exact versions; British spelling in prose; no exclamation marks, no "simply",
"just" or "easily"; honest about limits. A video promises nothing `docs/reference/limitations.md`
does not allow. Nothing installation-specific (an address, a credential, a cluster's values) is
shown on screen; see `plan/production.md`, "What never appears on screen".

## Publishing

`publish/<id>.md` is an episode's upload sheet: the title, description, chapter titles, pinned comment,
settings and tags for YouTube, and where the video, thumbnail and captions are. After assembling,
`publish/chapters.py <id>` times the chapters from the captions and writes the description ready to
paste to `publish/<id>-description.txt`. A new episode's sheet starts as a copy of `publish/I1.md`.
