# Production

The workflow for one episode, the tooling, the demo environment, and what never appears on
screen. The point of the workflow is that the voice is recorded last, to a script, so Trevor is
never on camera and there is no lip to sync.

## The six steps

### 1. Rough take

Do the episode once, for real, talking as you go. Record the screen and the microphone together
(Screen Studio, or OBS). Do not stop for mistakes; say what went wrong and carry on. This take is
never published. Its job is to find out what you say when you are not reading, where the
explanations want to go, and how long the thing takes.

Before the take: run the episode's reset steps (below) so the machine is in the starting state,
and open the script's "screen" column as a checklist.

### 2. Transcript to script

Transcribe the rough take (Screen Studio exports one; Descript, MacWhisper or `whisper` do too).
Turn the transcript into the two-column script in `scripts/<id>.md`: spoken words on the right,
what is on screen at that moment on the left. Cut everything that is not the one takeaway or a
step toward it; tangents go on the script's tangent list. Apply `ankka-brain/voice.md` to every
sentence. Read it aloud once and time it; the target lengths in `episodes.md` are for the edit.

A model can draft the script from the transcript. It does not get the last word: a sentence that
is not true of ankka 0.20.0 is cut, whatever it sounds like.

### 3. Clean screen take

Reset again. Re-perform the screen column silently, slowly, with deliberate pauses after each
command returns. Slow is right: the edit speeds up and cuts; it cannot slow down. Where a step is
long (a kind cluster coming up, the first `sbt test`), keep recording; the edit time-lapses it and
the voice says how long it really took.

Every command comes from the episode's `steps.sh` (below), typed or pasted, so two takes are
identical and a retake of one section drops in.

### 4. Voice-over

Read the script, standing, about 15 percent faster than feels natural, in the treated space. Record
each section as its own file, named after the script's section. Record a wrong sentence again
immediately, after a clap, and carry on; the edit keeps the last one. Clean the files with Adobe
Podcast's enhance or the equivalent. Audio is the thing viewers will not forgive; the research is
unanimous.

### 5. Assembly

Lay the voice down first. Cut the screen take to the voice: hold a frame while a sentence
finishes, speed through typing, time-lapse waits with the real duration shown. Drop in the
diagrams and animations where the script's screen column names them. Add the title card, the
section cards, lower-thirds for commands, the end card. Burn no captions into the long form
(YouTube's are fine and searchable); burn them into every short.

### 6. Shorts

From the finished edit, cut the shorts the script's "cut points" section names. Reframe to
vertical using the diagram's vertical variant or a terminal zoom (`visuals/style.md`, "Two
frames"). Burn captions. Record a two-second spoken pointer to the source episode if the cut does
not already end on one.

## Why voice last, and the cost of it

Recording the voice to a script after the screen means no face, no lip sync, a tighter script,
and any sentence re-recordable in a minute without touching the footage. The cost is energy: a
read script flattens. Standing, speaking faster, and recording section by section recover most
of it; the two-second rule (if a take sounds read, do it again at once) recovers the rest. A face
is not needed for trust on YouTube when the screen is doing real work; it is on LinkedIn, where a
one-line text post from the person carries that instead.

## Tooling

| Need | Tool | Notes |
|---|---|---|
| Screen capture | Screen Studio | 4K capture, auto-zoom on clicks and cursor, window framing; export 16:9 masters and the 9:16 reframes |
| Fallback capture | OBS | when a take needs more than one source |
| Terminal | Ghostty or iTerm2 with the `ankka-video` profile in `visuals/src/terminal/` | the console palette, 20 pt mono, no transparency, no tabs, prompt reduced to `❯` |
| Editor | the usual one, with the `ankka-video` settings in `visuals/src/editor/` | file tree, minimap, breadcrumbs and status bar hidden; same palette; 18 pt |
| Browser | a dedicated Chrome profile, no extensions, no bookmarks bar | for the console, Keycloak and the web template |
| Diagrams | SVG, hand-authored from the tokens in `visuals/style.md`, kept in `visuals/src/diagrams/` | one source, two themes, two frames; see the style guide |
| Animations | one SVG per scene with CSS keyframes in `visuals/src/motion/`, rendered frame by frame by `render.mjs` (puppeteer-core, Chrome, ffmpeg); `tall.mjs` derives the 9:16 scene; `AN-06.sh` composes the montage from finished stills | the still and the scene are one source; tokens as CSS; repeatable renders in both frames |
| Transcription | Screen Studio, Descript or `whisper` | |
| Voice | a dynamic USB or XLR microphone, Adobe Podcast enhance | record 48 kHz mono WAV |
| Edit | DaVinci Resolve (already installed) | one project per episode, from a template with the card system loaded |
| Captions for shorts | Resolve's subtitles or CapCut | the `style.md` caption style |
| Scheduling | YouTube Studio, TikTok's scheduler, LinkedIn's native scheduler | from the batch |

## Screen Studio, for every take

Found on the first rough take (Q1, 2026-11-12): the recording's source and the project's defaults
are both wrong for this plan unless set.

- Display: the Dell U2520D in its 1280 × 720 HiDPI mode for the sitting (System Settings →
  Displays, the Dell, "Show all resolutions", pick 1280 × 720; it stays 2560 × 1440 pixels). The
  menu bar hidden on external displays (Control Center → "Automatically hide and show the menu
  bar") and the Dock hidden, so a window can fill the display. `window.sh` and `chrome.sh` find
  that display (`frame.py`) and fill it; the built-in display is never recorded (1512 × 982, not
  16:9).
- Source: the window (iTerm2, Chrome, Code), not a display. Screen Studio records the window's
  region, so a Chrome window at the same frame is in the take when it is in front.
- Project defaults, saved once as the Screen Studio preset `ankka-video`: padding 0, background
  none, no device mockup, border radius 0, shadow 0, cursor size default. Zooms stay on (the
  style guide relies on them) but are checked per take. Export: 3840 × 2160, 30 fps, 16:9, the
  microphone track, no captions burnt in.
- Transcript: `takes/transcribe.sh <project>.screenstudio/cache/audio-render/*.m4a <id> rough`
  writes `takes/<id>/rough-<date>.{srt,txt}` with Whisper; or export Screen Studio's own.
- Export without a licence: Screen Studio's free tier records but does not export. The recording
  is HLS under `<project>.screenstudio/recording/`, and `takes/master.sh <project> <id> clean`
  joins it without re-encoding and writes a constant 30 fps copy, `~/Movies/ankka-videos/<id>/
  <id>-clean.mp4`. That is the bare window, which is what the masters are anyway; what is lost is
  Screen Studio's zooms and cursor smoothing, so a zoom a beat needs is keyframed in Resolve
  (Inspector → Transform, 200 percent, 300 ms ease). OBS records the same window to MP4 directly
  if Screen Studio's free tier stops recording.

## The demo environment

Every quickstart runs against the same `orders` service, so the series is one story. Each
episode in `scripts/` lists its starting state. The reset and step scripts live in
`visuals/src/demo/<id>/`: `reset.sh` puts the machine in the starting state and `steps.sh`
holds every command the episode runs, in order, as the only source of the typed commands.

Starting states, in series order:

| Episode | Starts from |
|---|---|
| Q1 | a machine without the CLI (`brew uninstall ankka`), Docker running, sbt installed |
| Q2 | `~/demo` empty; the CLI installed; no `orders` database volume |
| Q3 | `Q2` finished: `orders` running on `:9000` with `i1` written |
| Q4 | `Q3` finished, service stopped |
| Q5 | `Q4` finished, committed; Claude Code installed, the project's `.mcp.json` trusted once |
| Q6 | `Q4`'s service; no kind cluster named `ankka`; `~/.ankka/config.json` moved aside |
| Q7 | `Q6` finished: the local platform up, `orders` deployed as `backend` |
| Q8 | an installation on GKE reachable, logged out, no project |
| Q9 | `Q8` finished; a GitHub repository for `orders` with no workflow |
| L1 to L5 | as `Q2`, with the language's prerequisites from `Q1` installed |

A Mac that sleeps pauses Docker while deadlines count. Record long steps under `caffeinate -i`.

## What never appears on screen

- An address, token, password or hostname of a real installation. `Q8` records against an
  installation whose base domain is a stand-in configured for the recording, or blurs it, and the
  `ankka login` browser step is cut to its result.
- `~/.ankka/config.json` contents, `.env` files, shell history, notification banners, the dock,
  the menu bar clock (the recording window hides them all).
- The hosted product, by name or address.
- A real person's words in an agent session; `Q5` and `X9` use the `orders` domain only.
- Anything `docs/reference/limitations.md` says ankka does not do, presented as if it did. If a
  limitation is relevant, the voice says so.

## Checklist before publishing an episode

- Every command in the pinned comment was run from `steps.sh` on a reset machine and worked.
- The title card carries the recorded version.
- The description names the docs page, the previous and next episodes and the paired explainer.
- Chapters match the script's sections.
- The transcript is published.
- The shorts listed for it are cut and scheduled, or listed as owed in `shorts/inventory.md`.
