# Takes

The transcripts of the recorded takes, one directory per episode, `rough-<date>` and `clean-<date>`.
The recordings themselves stay in Screen Studio's projects folder (`~/Screen Studio Projects/`) and
the exports in `~/Movies/ankka-videos/<id>/`; neither is in git (`.gitignore`). `transcribe.sh`
writes a transcript from a take's audio; `master.sh` writes the screen master from a Screen Studio
project without its export.

| Episode | Take | Date | Length | Source |
|---|---|---|---|---|
| Q1 | rough, 1 | 2026-11-12 12:52 | 4:14 | whole built-in display; project deleted, transcript folded into the script |
| Q1 | rough, 2 | 2026-11-12 13:12 | 3:39 | Screen Studio project `ITerm2 2026-11-12 13:12:30`; the iTerm window on the 1920 × 1200 display, 1920 × 1164, voiced; `rough-2026-11-12-1312.srt` |
| Q1 | clean | 2026-11-12 13:36 | 3:00 | Screen Studio project `ITerm2 2026-11-12 13:36:18`; the iTerm window on the 2560 × 1440 display, silent; master `~/Movies/ankka-videos/Q1/Q1-clean.mp4` by `master.sh` |
| I1 | stand-in, for timing only | 2026-12-06 | 3:20 | the read-out spoken by the Mac's `say -v Daniel`, not a voice take; `~/Movies/ankka-videos/say-daniel/I1/I1-draft.mp4`, pictures from `takes/I1/visuals.json` |
| I1 | generated voice, draft | 2026-12-06 | 3:47 | ElevenLabs voice `dez` by `takes/tts.py I1 dez`, with `TTS_SAY="ankka=anka"`; `~/Movies/ankka-videos/tts-dez/I1/I1-draft.mp4`, with `I1.srt` and `I1-chapters.txt` beside it |
| I1 | generated voice, second draft | 2026-12-06 | 4:29 | the revised thirteen beats in `dez`: code typed and highlighted (AN-12), the deployment (AN-13), replication (AN-14); same path, the 3:47 draft overwritten |
| I1 | generated voice, third draft | 2026-12-06 | 4:48 | fourteen beats in `dez`: the specification beat (AN-15), the home can move, regions renamed, code coloured; same path, the 4:29 draft overwritten |
| I1 | generated voice, fourth draft | 2026-12-06 | 4:52 | fifteen beats in `dez`, with the messaging beat (10, AN-16); same path, the 4:48 draft overwritten |
| I2 | generated voice, first draft | 2026-12-19 | 3:39 | ElevenLabs voice `dez` by `takes/tts.py I2 dez`, with `TTS_SAY="ankka=anka"`; `~/Movies/ankka-videos/tts-dez/I2/I2-draft.mp4`, with `I2.srt`, `I2-chapters.txt` and the thumbnail beside it; scenes AN-18 to AN-25 timed to it |

## From a recording to a video (OBS, since 2026-12-01)

Screen Studio is no longer used. A quickstart episode is one screen recording and a voice, joined by
script:

1. `visuals/src/demo/<id>/reset.sh`, then start recording in OBS (profile `ankka-video`, which writes
   to `~/Movies/ankka-videos/raw`). Record the whole take in one file.
2. Drive `visuals/src/demo/<id>/steps.sh`. It logs when each beat and each command happened
   (`~/Movies/ankka-videos/<id>/beats-*.log`). No need to hurry or to wait: dead time is cut.
   Stop the recording after the script ends.
3. `takes/cut.py <id>` cuts the recording into `screen/bNN.mp4`, one clip per beat (`--plan` lists
   them first; `--shift` moves every cut if the picture is early or late).
4. The voice: `takes/voice.py <id>` at the microphone, or `takes/tts.py <id> <voice>`.
5. `takes/assemble.py <id>` fits each clip to its beat's voice (faster if it is longer, held on its
   last frame if shorter), opens a section beat with its card, and puts diagrams where
   `takes/<id>/visuals.json` says. `"screen"` in that file names the beat's own clip.

Only Q2's `steps.sh` writes the log so far; the others need the same `beat N` lines
(`visuals/src/demo/beatlog.sh`).

2026-12-06, I1 revised after the dez draft: AN-12 remade as code being typed, a deployment (AN-13) added
to beat 8, the rolling update moved to its own beat 9, replication (AN-14) added as beat 10; thirteen
beats, about 730 words. Every beat's number or words changed, so the whole voice is generated again
before assembling.

2026-12-06, I1 revised again after the 4:29 draft: a specification beat (6, AN-15) with a Gherkin scenario,
the home can move (beat 11), the licensing line dropped, regions renamed, the code coloured; fourteen
beats, about 760 words. The whole voice is generated again. Beat 2's "software" twice: the first should
rise and the second fall; the model takes no direction for that, so generate beat 2 again until it does.

2026-12-06, I1: a messaging beat (10, AN-16) added after the deployment: consumers, topics, the broker.
Fifteen beats, about 770 words. The recorded files for old beats 10 to 14 were renamed 11 to 15, so only
beats 3, 4, 10 and 13 are generated again. Predicted 4:54.
