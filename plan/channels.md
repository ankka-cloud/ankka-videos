# Channels

What each channel gets, in what shape, how often, and what it asks the viewer to do next. The
long-form video is the product; everything else is a route to it.

## YouTube, long form

The home of every `D`, `Q`, `L` and `X` episode.

- **Playlists**: "Start here" (`I1`, `D1`, `X1`, `X8`), "Build on ankka" (`Q1` to `Q9`, in order),
  "How ankka works" (`X2` to `X10`), "First service in ..." (`L1` to `L5`). A viewer who lands
  on any episode sees where it sits.
- **Chapters** on every video over four minutes, named after the script's sections.
- **Description**: one line saying what the viewer will have at the end; the docs page; the
  repository; the recorded version ("recorded with ankka 0.20.0"); the previous and next episode;
  the paired explainer or quickstart; the transcript published in full.
- **Title**: what the viewer gets, in the voice of the docs. "Your first ankka service in Scala",
  not "ankka tutorial part 2". Series number as a prefix on the quickstarts only ("2. Your first
  service").
- **Thumbnail**: the card system in `visuals/style.md` (`CD-01`), never a face, never an arrow.
- **End screen**: the next episode and the paired explainer, nothing else.
- **Cadence**: one long-form video a week once the first batch exists. Long-form developer video
  keeps earning views for years, so consistency beats speed.
- **Pinned comment**: the commands from the episode, copy-pasteable, with the version.

## YouTube Shorts

Cut from the explainers first, the quickstarts second. Uploaded natively, never cross-posted
with another platform's watermark.

- **Shape**: one claim or one trick, 30 to 60 seconds, vertical, captions burned in, the
  diagram's vertical variant or a zoomed terminal.
- **Ending**: a spoken pointer to the source episode, and the episode linked as the related
  video. Shorts are shown mostly to people who watch Shorts, so the job is to bring new people to
  the long form, not to serve subscribers.
- **Cadence**: two or three a week, scheduled from a batch. One long-form episode yields three to
  six shorts; the inventory in `shorts/inventory.md` says which.

## TikTok

The experiment. Nothing found in the research is specific to developer audiences on TikTok, so
this runs for eight weeks and is kept or dropped on what the numbers say.

- **Same vertical cuts as Shorts**, re-uploaded natively, with a TikTok-native caption and the
  Series feature used to group them (one series per explainer, one for "build on ankka").
- **Process-first framing** on TikTok: "building a serverless platform on the actor model, in
  public" works better there than "tutorial". Clips of the thing being made, a terminal going
  green, a deploy reaching `Ready`.
- **Measure**: follows and profile-link clicks to the YouTube playlist, not views.

## LinkedIn

Trevor's own profile, not a company page. The research is unanimous that LinkedIn now rewards
native, unpolished video from a person over brand video, and that most of it plays muted.

- **Shape**: native vertical or square video, 60 to 90 seconds, captions burned in, a visual
  hook in the first three seconds (a command returning, a diagram resolving), one solved
  problem per post.
- **Post text**: the claim in two or three sentences in the family's voice, then the question
  the video answers. The YouTube link goes in the first comment, not the post.
- **Which cuts**: the explainer shorts (`X2`, `X3`, `X6`, `X8` travel best: they are opinions
  with reasons) and the "`Ready` in one descriptor" cut from `Q6`.
- **Cadence**: two a week, Tuesday to Thursday mornings in the audience's timezone, tested for
  four weeks then fixed.

## The repository and the docs site

- `README.md` embeds `D1` at the top.
- Each docs page in the pairing table embeds its episode under the title, once the docs tool
  supports a `video:` frontmatter key (a follow-up in ankka).
- The ankka marketplace plugin's `ankka` skill gains a line pointing at the playlist, so a coding
  agent can send a person to the right video.

## X, Bluesky, Mastodon

Not planned. If used, the text post carries the claim and the short, and links the long form.
The research's advice applies: pick one platform and execute. YouTube is that platform; LinkedIn
is the second because the audience is there in a professional mood; TikTok is the experiment.

## The chain of calls to action

```
short (any platform) ──► explainer or quickstart on YouTube ──► next episode ──► the docs page
                                                            └──► the repository, `brew install`
```

Every piece names exactly one next step. A short names its source episode. An episode names the
next episode and the paired page. The demo names `Q1`. Nothing names more than that.
