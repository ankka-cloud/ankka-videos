# B1: papercast, from a spec to a deployed service in one sitting

Tier: build it (`B`). Length: 25:00 edited; the dry run decides whether this is one episode or
two (the split point is marked below; if it splits, the second half is `B2` and nothing here is
renumbered). Pairs with `get-started/coding-agents.md` and `concepts/designing-services.md`. Names
next: `Q5` for the method, `P1` for what to do when the model's answer must be checked. Names why:
`X4` (every component kind at once), `X9` (the two agents), `X6` (the deploy).
Recorded against ankka 0.20.0; the papercast service is on 0.14.2 and is upgraded first.

Takeaway: a non-trivial application, with accounts, schedules, a durable pipeline and two model
calls, is one spec-kit run on ankka, and every part of it is a component the viewer has already
met.

Audience: builders first. The buyer cut (`B1-buyer`, 90 seconds, LinkedIn) is the opening and the
closing beats only: what it does, what it cost, what it does not do yet.

## The application

papercast. A person registers and signs in, saves a search ("black hole imaging", "cultivated
meat scaffolds"), gives it a cadence (daily, weekly, monthly, a time in UTC), and on that cadence
the service searches the open scientific archives, summarises each paper in plain language,
writes a podcast script from the summaries, and records it as audio. The person plays the episode
in the browser and sees the history of every run.

Why this one: it has both halves a real application has. The deterministic half (identity, saved
state, a recurring schedule, run history, a pipeline that must survive a restart) and the
non-deterministic half (two model calls whose output nobody can predict and a text-to-speech call
that can fail after the script exists). It is also small enough to say in one sentence and large
enough that nobody mistakes it for a shopping cart.

The specification is one spec-kit feature of six stories, written before recording and shown on
screen as the input, never as the output. It lives in `thinkmorestupidless/ankka-papercast`
(`specs/001-papercast/`, 34 scenarios in `features/`, the checker green). One feature rather than three
means one design run and one build run on camera, one branch and one pull request.

| Story | Says | Components it will likely need (the plan decides) |
|---|---|---|
| 1 an episode from a search | search three archives, deduplicate, summarise, script, record; every segment names a paper of its episode or the script is written again; the script is kept when the recording fails; survives a restart | workflow (search, summarise, script, record), two agents, an HTTP endpoint, an object store bucket for the audio |
| 2 accounts | an OpenID Connect token identifies the listener; an account on the first request; everything private to its owner | `Oidc.authenticate()`, an account entity |
| 3 a schedule | daily, weekly or monthly in UTC; at most ten; skip while running; no catch-up | a schedule entity, a recurring timer, a view of schedules by owner |
| 4 managing schedules | pause, resume, change, delete | the same entity's commands |
| 5 run history | every run with start, end, outcome; a link to its episode | run history as the schedule's events, or a view |
| 6 the browser interface | sign in, schedules, a one-off episode, read, play | a web-hosted service mounting the API |

Every row of the hosting table except gRPC and the autonomous agent appears. That is the point of
choosing it, and the voice says so once, at the component map.

## What the viewer sees, in order

| # | Section | Screen | Minutes |
|---|---|---|---|
| 1 | The outcome first | the finished interface: a schedule, a run, an episode playing; the voice says what it took and the real elapsed time | 1 |
| 2 | The spec | `git log`: three commits, `ankka init papercast`, spec-kit, the spec; the spec scrolled, not read; one feature file | 2 |
| 3 | What the agent has | the skills `ankka init` copied in and `ankka mcp`; DG-18 for a beat. `ankka init` refuses a directory that is not empty, so the scaffold is the repository's first commit and the spec sits on top of it; the voice says that in one sentence | 1 |
| 4 | Design from the plan | `/speckit-design --from plan`: the agent's component table (DG-24 builds as it names each), tasks, analyze; the one decision worth a sentence, likely where run history lives | 3 |
| 5 | Build, compressed | `/speckit-build`: time-lapse of the implement run with the clock visible; three stops at full speed: the recurring timer, the workflow's `record audio` step with its recovery, the ACL on the endpoint | 7 |
| 6 | The first failure | whatever breaks first, left in: likely the audio provider's error shape or a test the agent wrote that could pass while false. The fix on screen. | 2 |
| 7 | Run it locally | `ankka local web`, the console: a schedule's timer row, a workflow mid-run with the model call attributed, `restartService` style stop and start, the run continues | 3 |
| — | *Split point if two episodes* | | |
| 8 | Deploy | `service.json` with the bucket and the model preset; `ankka services apply`; AN-03 to `Ready`; `ankka services expose`; the interface on its hostname | 3 |
| 9 | The next morning | a scheduled run that happened with nobody watching: the run history, the episode; the trace | 1 |
| 10 | What it cost, what it does not do | the bill for the run (model tokens, text to speech, the installation's share) and the limitations the spec left: no time zones, no catch-up after downtime, one archive gives abstracts only | 1 |
| 11 | End card | `Q5` for the method, `P1` for when the answer must be checked | 0.5 |

## Rules specific to this episode

- **The build is real and timed.** The elapsed clock stays in the corner of every time-lapse. The
  description states the real wall-clock from `ankka init` to `Ready`, and the number of
  interventions. A take with more than two is still published; a take edited to hide one is not.
- **The original is never on screen.** papercast exists today as a Java service on another
  platform. The video builds from the specs; nothing of the earlier code, its build files or its
  deployment appears, and the voice never names it. The public docs compare with nothing since
  2026-10-27 and neither does this.
- **The spec is shown as input.** It was written before recording. The voice says so. "One shot"
  is never said; "one run" and the real duration are.
- **Keys and installations stay off screen** (production.md). The model preset and the
  text-to-speech key are secrets; the console shows their names. The archives' optional keys are
  not used.
- **Nothing is promised past `limitations.md`.** The audio is an object in the service's bucket;
  the browser fetches it through the endpoint. No signed URL on screen unless the installation's
  store signs them.
- **The agent session shows no real person's words.** The searches are the two above; the
  account is a recording persona.

## Before this can be scripted

1. A full dry run on a reset machine, unrecorded: a clone of `ankka-papercast`, a branch
   `001-papercast` from `main`, `/speckit-design --from plan`, `/speckit-build`. It answers: how
   long, where it stops, whether it is one episode or two, and which three implement stops are
   worth full speed. The dry run's pull request is closed, not merged, so `main` stays the starting
   point of every take.
2. Done 2026-10-30: `thinkmorestupidless/ankka-papercast`, private until it is made public, holds
   the scaffold, spec-kit with the `bdd`, `review` and `design-build` extensions, the spec, the
   features and the glossary. The name `papercast` on GitHub belongs to the earlier version on
   another platform, which the video never shows; the product is still called papercast.
3. The demo environment: an installation to deploy to with a stand-in base domain, a model
   preset, a text-to-speech credential, and the bucket. Reset and steps scripts beside `Q6`'s.
4. DG-24 (the component map of this application) and SC-23 to SC-26 (see `visuals/inventory.md`).
5. If the build is recorded on a release that carries the protocol-model skills (ankka PR #321):
   the schedule's "skip while running" is a recurring timer and a workflow sharing a schedule, so
   the dry run should expect the design stage to say a protocol model is needed. Decide at the dry
   run whether that earns one of the three full-speed stops or one sentence naming `Q10`; it is not
   added to the episode before the dry run shows what the agent does.

## Cut points (shorts)

- S-43: beat 4, "the run history is the schedule's events": a design decision in thirty seconds.
- S-44: beat 7, stop the service mid-pipeline, start it, the step resumes.
- S-45: beat 9, "a podcast nobody asked for this morning": the timer fired, the trace.
- B1-buyer: beats 1, 10 and 11 as one 90-second cut for LinkedIn.

## Tangents (for other episodes)

- Testing an agent whose answer changes every run: `TestModelProvider` and a script. `X9` beat 9
  already says it; a `P` episode could show it at length.
- Why the interface is a hosting mode and not a component: `Q7`, `X4`.
