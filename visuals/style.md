# Visual style

One style for every diagram, animation, screen capture and card, so a short cut from an
explainer and a frame from a quickstart look like the same thing. The tokens are the local
console's, because the console is on screen in half the episodes and anything else would clash
with it.

## Tokens

From `console/package/src/theme.generated.css` in the ankka repository. Dark is the master
theme; light exists for the docs site's embeds and for LinkedIn, where feeds are light.

| Token | Dark | Light | Used for |
|---|---|---|---|
| `base` | `#111f26` | `#e6eeee` | backgrounds |
| `slate` | `#1e2e3a` | `#cfe0dc` | panels, the second layer |
| `ink` | `#f5f8f7` | `#13343b` | text, strokes |
| `ink-2` | `#dfe8e6` | `#2b4a52` | secondary text |
| `ink-3` | `#ccd9d6` | `#4f6b72` | muted text, dashed boundaries |
| `amber` | `#f0b83c` | `#e0a526` | the one thing being explained; never two things at once |
| `green` | `#8fe0ad` | `#2f8f5b` | success, `Ready`, a test passing |
| `red` | `#ffc4bc` | `#b3382c` | refusal, error, a test failing |
| `glass` | `rgba(255,255,255,0.05)` | `rgba(19,52,59,0.05)` | boxes |
| `glass-line` | `rgba(255,255,255,0.20)` | `rgba(19,52,59,0.20)` | box strokes |
| `glow` | `rgba(212,128,88,0.34)` | `rgba(224,165,38,0.30)` | the background's one radial glow, top centre |

## The background

One background for every surface in every video that needs one: diagrams, animations, title,
section and end cards, the shorts frame, the lower-third band's field, and the gap behind a
screen capture that does not fill the frame. Decided 2026-10-24 on the first samples.

It is the console's own field at a quarter of the console's intensity, so it reads as a field
and not a picture: the `base` colour; a mesh of dots every 16 px at 1x (32 px in the 4K
sources), `dot` white at 8 percent; one warm radial glow top centre (`#d48058` at 9 percent,
fading out by 60 percent of the frame); one peach wash bottom right (`#deaa84` at 5 percent).
Nothing else is ever added to it: no second glow, no vignette, no noise, no gradient inside it.

The sources are `src/backgrounds/bg-wide.svg` (3840 × 2160) and `src/backgrounds/bg-tall.svg`
(1080 × 1920). Every diagram and animation SVG carries the same four rects verbatim, so a
diagram placed on a card is seamless; the Resolve template and the cards load the rendered PNGs.
A light variant exists only for the docs site's embeds and LinkedIn, drawn from the light tokens
with the same geometry; the videos themselves are dark throughout.

Type: Inter Variable for prose and labels; the terminal's mono (SF Mono, Menlo or JetBrains Mono,
one of them, fixed for the whole series) for identifiers, commands, wire names and code. An
identifier in a diagram is always mono, as it is in the docs' backticks.

Radii: 20 px panels, 14 px cards, 10 px controls, as the console. Strokes: 1.5 px for the thing
being explained, 1.2 px otherwise, at 1x; in the 4K sources that is 4 px and 3 px.

## Diagram grammar

Fixed meanings, so a viewer who has seen two diagrams reads the third without a legend.

| Mark | Means |
|---|---|
| rounded box, `glass` fill | a component you wrote |
| rounded box, `slate` fill | something the runtime or platform supplies |
| box with a mono label and no fill | a stored thing: a table, a journal, an image, a descriptor |
| dashed boundary, `ink-3` | a cluster, a namespace, a machine, a container |
| solid arrow | a call, request or command |
| dotted arrow | an event, a projection, a stream of changes |
| arrow with a small square at the head | a write to storage |
| amber | the one element the current sentence is about |
| `green`/`red` pill | a state word: `Ready`, `UpdateInProgress`, `400` |

Labels are nouns from the glossary, lowercase, in the family's voice. No icons, no clip art, no
logos other than the ankka mark on cards. No gradients inside boxes.

## Two frames

Every diagram is designed on a square core so that it crops to both frames without redrawing:

- **16:9**, 3840 × 2160, for long form. The core sits centre; the margins carry labels and the
  title.
- **9:16**, 1080 × 1920, for shorts. The core sits in the middle third; the title above, the
  caption band below.

The tall frame is never drawn by hand. `src/motion/tall.mjs` derives it from the wide source:
it drops the wide background rects, lays the tall background under, moves the title block into
the band above, and wraps everything else in one transform that maps the core square onto
x 36..1044, y 420..1428 (scale 0.56), the core square CD-05 marks. The CSS animations come through untouched, so an `AN-` tall
scene is `node tall.mjs AN-01.svg tall/AN-01.svg` and then `render.mjs` as usual, which reads the
frame size from the `<svg>` element. CD-05's caption band, y 1540..1760, sits below it. This is why every wide
source keeps everything but the title inside the core: anything outside it is cropped off.

Text in the core is at least 48 px at 4K (so 24 px at 1080p and legible on a phone). A diagram
whose core cannot hold its labels at that size has too much in it: split it. The one exception is
a state pill (`Ready`, `gen 1`), set at 40 px: a word the viewer already knows, on a coloured field.

## Animation rules

- One movement at a time. The eye follows one thing; the voice names it as it moves.
- A move or a highlight lasts 300 to 500 ms, eased out. Nothing bounces.
- Build a diagram in the order the voice introduces its parts; never show the whole thing and
  then point.
- Amber moves with the sentence. When the voice moves on, the previous element returns to its
  resting colour.
- A state change (`UpdateInProgress` to `Ready`, a test from running to green) is a colour change
  on the pill plus the word, nothing else.
- Hold the finished diagram for at least two seconds before the cut, so a short can end on it.

An animation is the diagram's SVG with timed CSS keyframes added, in `src/motion/<id>.svg`: one
source is both the still and the scene. `src/motion/render.mjs` renders it to frames and an MP4
(`node render.mjs AN-01.svg ../../render/AN-01 9 30 0.5`): it pauses every animation on the page
and seeks each frame, because headless Chrome's virtual time does not advance opacity or transform
animations. Keynote Magic Move is acceptable for a one-off, exported at the same frames with the
same tokens. Motion Canvas is not needed.

## Screen captures

- A 2560 × 1440 pixel capture of a 1280 × 720 logical area: the recording display (the Dell U2520D)
  in its 1280 × 720 HiDPI mode, so every app renders at 2x and 20 pt text is 40 px. The 4K master
  is this upscaled 1.5x in Resolve. At the display's native 1x, the same 20 pt is 20 px and the
  terminal is unreadable on a phone (found on Q1's first clean take, 2026-11-12).
- Terminal: the `ankka-video` profile. Dark `base` background, `ink` text, 20 pt mono, the prompt
  `❯ ` and nothing else (no path, no git status, no time). Commands typed at a steady pace;
  Screen Studio's zoom follows the cursor. Output that scrolls is captured whole and the edit
  speeds it.
- Editor: file tree, minimap, breadcrumbs, status bar and extensions hidden. The one file on
  screen is the one being discussed. 18 pt. Highlight a line by selecting it, never by pointing.
- Browser: the dedicated profile, the window sized to the capture area, no tabs showing. The
  console is shown in its own dark theme.
- The desktop is never seen. The dock and menu bar are outside the capture.
- A long wait is shown as a time-lapse with a small mono counter of the real elapsed time in the
  corner; the voice says the real duration once.

## Cards

| Id | Card | Holds |
|---|---|---|
| CD-01 | title card and thumbnail | the ankka mark, the title in Inter at the series' size, the series number for quickstarts, the recorded version in mono bottom-right |
| CD-02 | section card | the section's name, two seconds, between chapters |
| CD-03 | command lower-third | the command in mono on a `slate` band at the bottom while it is typed; stays until it returns |
| CD-04 | end card | the next episode and the paired explainer, two tiles, with the docs page's path in mono |
| CD-05 | short frame | the 9:16 template: title band, core, caption band, the mark small at the bottom |

Thumbnails are `CD-01` with nothing added: no faces, no arrows, no circles, no red. The series is
recognisable by the mesh and the mark, and that is enough.

## Captions (shorts only)

Inter, 64 px at 1080 wide, `ink` on a `base` band at 70 percent, two lines at most, centred in the
caption band of `CD-05`. Words appear by phrase, not by word. Identifiers in mono.

## Voice on screen

Every word on screen follows `ankka-brain/voice.md`: sentence case, lowercase `ankka`, backticks
rendered as mono, exact versions, no exclamation marks. Nothing on screen says what the voice is
saying at the same moment (the redundancy principle): a label names, the voice explains.

## Sources

`src/tokens.json` is the one file the SVGs, the animation scenes, the terminal profile and
the Resolve template read. A colour that is not in it is wrong. Generated from it:

- `src/terminal/make-profiles.mjs` writes the iTerm2 colour preset, the iTerm2 dynamic profile
  and a Ghostty config (`ankka-video.*`); `ankka-video.zsh` is the recording shell's prompt.
- `src/editor/vscode/settings.json` is the editor profile, hand-kept against the tokens;
  `src/editor/README.md` says how it is used and what IntelliJ gets instead.
- `src/browser/chrome.sh` opens the recording Chrome profile at the capture size;
  `window.sh` puts any recording window at 2560 × 1440.
- `src/motion/light.mjs` derives a light-theme diagram from the dark source by swapping token
  values, into `src/diagrams/light/`. For the docs only: videos use the dark background.
- `resolve/README.md` is the Resolve template, built once by hand; `resolve/collect.sh` lays
  the renders out as its bins. The docs' existing SVGs
(`docs/assets/diagrams/*.svg`) are on a light GitHub-like palette; the video set does not reuse
them, but each `DG-` is drawn so its light variant could replace one in the docs later.
