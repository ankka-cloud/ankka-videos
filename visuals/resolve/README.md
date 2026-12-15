# The Resolve template

One DaVinci Resolve project per episode, each started from the template project `ankka-video`
so the card system, the background and the caption style are already there. Resolve's project
files are binary, so the template is made once by hand from this page and saved as a project
template; everything it imports is generated here.

## Build the template once

1. `visuals/resolve/collect.sh` gathers the renders into `visuals/render/resolve-bin/`:
   `cards/` (CD-01 both examples, CD-02, CD-03 with alpha, CD-04, CD-05), `backgrounds/`
   (bg-wide, bg-tall), `diagrams/` (every DG at 4K), `motion/` (every AN as MP4, wide), and
   `tall/` (the 9:16 set). Rerun it after any render; the bins relink by name.
2. New project `ankka-video`. Project Settings:
   - Timeline resolution 3840 × 2160, 30 fps, square pixels; playback 1920 × 1080 proxies.
   - Colour science DaVinci YRGB, timeline colour space Rec.709 Gamma 2.4, output Rec.709.
   - Audio 48 kHz, mono timeline tracks.
3. Media pool bins named as the directories in step 1, each importing that directory. Import from
   the Media page's Media Storage browser with its options menu set to show individual frames:
   numbered stills such as `DG-01.png … DG-18.png` are otherwise read as one image sequence. Before
   importing, Preferences > User > Editing: standard still duration 3 s, standard transition
   duration 10 frames, so a card lands at its length and a fade at 300 ms.
4. A timeline `episode` with tracks, bottom to top: `V1 background` (bg-wide stretched the whole
   length), `V2 screen` (the capture), `V3 diagrams` (stills and animations), `V4 cards`
   (title, section, end), `V5 lower-third` (CD-03 clips), `V6 captions` (shorts only);
   `A1 voice`, `A2 room` (silence bed, see below). `V1` holds one bg-wide still stretched to ten
   minutes (Change Clip Duration) and is locked; the project template carries the timeline, so every
   episode's project starts with it.
   A second timeline `shorts`, 1080 × 1920 at 30 fps with "Use Project Settings" off and mismatched
   resolution set to centre crop with no resizing, has the same tracks and bg-tall on `V1`; the
   `caption` title is built and checked on it against CD-05's band.
5. Three Fusion titles, saved to the Power Bin (`Edit → Power Bins`, so every project sees them):
   - `caption` for shorts: Inter 600 at 64 px on a 1080 × 1920 frame, the base colour at 70%
     under it, two lines, bottom third at y 1540..1760 (the band CD-05 marks), colour ink.
   - `pointer`: one word in Inter 500 at 56 px with an amber underline, for the rare on-screen
     label the voice needs and the capture does not carry.
   - `version`: `ankka 0.20.0` in JetBrains Mono 48, ink-3, bottom right, for a screen take that
     has no title card before it.
6. Colour page, after the first batch 1 take, once there is a capture to look at: one node on the capture clips, the `screen` grade, a mild lift of the shadows to
   the base colour (#111f26) so the terminal's black and the background agree; save as a still
   in the gallery, album `ankka-video`.
7. Fairlight, after the first batch 1 take, once room tone exists: `A1` with the voice chain (Adobe Podcast already applied; here only a -1 dB limiter
   and a 60 Hz high-pass); `A2` with the thirty-second room-tone loop recorded on the voice
   microphone, at -45 dB, so cuts between sentences never go to digital silence.
8. Deliver presets: `youtube` H.264 3840 × 2160 30 fps, 40 Mb/s, AAC 192 k; `shorts` 1080 × 1920
   same codec, 20 Mb/s; `linkedin` 1920 × 1080, 16 Mb/s. Save each as a render preset.
9. Resolve has no template command. The project `ankka-video` is the template: never cut an episode
   in it. New episodes: Project Manager, right-click `ankka-video`, Duplicate, rename to the episode
   id. Once the template is finished, `File → Export Project` to `visuals/resolve/ankka-video.drp`
   as the copy that survives a project library; re-export after any change to the template.
   The `.drp` carries the bins, the timelines and the project settings only. Render presets and
   Power Bins belong to this machine's Resolve, not to the project: on a new machine, export the
   three presets from the Deliver page's preset menu and rebuild the three titles from step 5.

## Per episode

- Import the clean screen take to `screen/`, the voice-over to `voice/`, the transcript as
  subtitles (`File → Import → Subtitle`) for chapters and the shorts' captions.
- Title card: CD-01 with the episode's title, 3 s, a 300 ms fade in. Section cards 2 s, cut in.
  Lower-thirds slide up 400 ms, ease out, hold while the command is typed, cut out when its
  output appears. End card 8 s; the voice's last sentence lands in its first second.
- Diagrams sit on `V3` over the background, never over the screen; a screen take ends on a cut
  to the background before a diagram enters.
- Shorts: copy the cut from `episode` into `shorts`, swap each diagram clip for its `tall/` sibling,
  add captions from the subtitles with the `caption` title.

## What the template never has

Transitions other than cuts and 300 to 500 ms fades. Zooms other than Screen Studio's own. A music
track; the episodes have none. Anything from the real machine in a bin.
