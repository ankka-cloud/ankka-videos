# Schedule

The order of making, in batches, and the order of publishing. Batches are chosen so that
everything recorded in one sitting shares a machine state, and so that every visual is made
once, before the first episode that needs it.

## Batch 0: the shared material

Before any episode is edited. Everything here is reused by every later batch, which is why it
comes first and is made together.

1. `visuals/style.md` agreed, including the two frames and the two themes.
2. The terminal and editor profiles, the Chrome profile, the Resolve template with the card
   system (`CD-01` to `CD-05`).
3. The whole diagram set, `DG-01` to `DG-18`, as SVG in both themes and both frames. Twenty
   diagrams from one token file take a few days; made one at a time across months they would not
   match.
4. The animations the first two batches need: `AN-01`, `AN-02`, `AN-03`, `AN-05`, `AN-06`, and
   `AN-12` with the four diagrams `I1` adds, `DG-26` to `DG-29`.
5. `visuals/src/demo/*/reset.sh` and `steps.sh` for `Q1` to `Q6`.

## Batch 1: the story on one machine

Record in one sitting, in series order, so the `orders` service carries through. Rough takes for
all of them first, then scripts, then clean takes in the same order.

- `Q1` Install the tools
- `Q2` Your first service in Scala
- `Q3` Watch it in the local console
- `Q4` Change the domain
- `D1` the demo, recorded last in the sitting because by then the sequence is practised. It
  also needs `Q6`'s cluster, so it is recorded after batch 2's screen takes or against a cluster
  stood up for the purpose.
- `X1` ankka in two minutes and `X2` Effects are data, scripted from the material of `Q2`.
- `I1` What is ankka? No screen take, so it does not need the sitting, and like `X1` it has no
  quickstart before it. It is published first, so it is finished first: it waits only on DG-26 to
  DG-29 and AN-12, and on a decision about measuring the build comparison (`scripts/I1-what-is-ankka.md`).

## Batch 2: deploy

- `Q6` Deploy to a local platform
- `Q5` Work with a coding agent (after `Q4` is committed)
- `X6` Desired and observed state
- `X3` Wire names
- `X10` Where every piece of state lives

## Batch 3: beyond the laptop

- `Q7` Your first interface
- `Q8` The same commands against a cloud installation (needs `AN-04`, and an installation set up
  for recording)
- `Q9` Deploy from CI
- `X7` Clusters and instances (needs `SC-22`, the two-terminal cluster, and `AN-04`)
- `X8` What the runtime is built on
- `X4` The components

## Batch 3a: the design check

Blocked on a release: ankka PR #321 (the protocol-model guide and the design and workflows skills)
has to merge and ship, and the `orders` project's skills have to be the ones of that release. These
two are the first episodes not recorded against v0.20.0.

- `Q10` Check the design before you build it. Starts from `Q5` committed. The dry run comes before
  anything else, unrecorded: the fixed request on a reset project, to see whether the design skill
  raises the protocol-model question unprompted, whether the model it writes finds the charged and
  cancelled order, and whether it puts the two fixes to the person. If it does not, the finding goes
  back to ankka as a change to the skill, and the episode waits. Needs Node and a JDK on the
  recording machine, `visuals/src/demo/q10/reset.sh` and `steps.sh`, DG-23 and SC-31.
- `X11` The orders nobody tested, scripted from `Q10`'s clean take: the trace it animates (AN-11) is
  the one that take printed.

## Batch 4: the other languages, and agents

- `X5` One journal, seven languages (needs `AN-07`)
- `L1` to `L5`
- `X9` Agents and sessions (needs `AN-09`)

## Batch 5: the long form beyond the quickstarts

Neither episode is scheduled until batch 1 is published; both are prepared in parallel with it.

- `P1` Evidence you can trace. Recorded first of the two: the code exists, the replay tier makes
  every take deterministic, and the visuals (DG-25, DG-21, AN-10) come from the service's own
  diagrams. The service is shown as Mammalian Biotech's Bench, so its rebrand
  (`specs/003-mammalian-bench` in its repository) comes before any screen capture. The reference request may appear as it is: the customer has ceased trading (2026-10-30).
- `B1` papercast. The dry run comes before anything else: an unrecorded full build on a reset
  machine, which fixes the length, the split and the three implement stops worth full speed. The
  repository is ready (`thinkmorestupidless/ankka-papercast`, the spec and its features on `main`).
  The deploy half still needs an installation with a stand-in domain, a model preset, a
  text-to-speech credential, an OpenID Connect issuer and a bucket.

One `B` or `P` a month once they start, in the long-form slot of that week.

## Publishing order

One long-form episode a week; shorts two or three a week from the episodes already published.
The introduction goes first, then the demo and the two-minute explainer: they are what everything
else points at, in the order a new viewer needs them (why, then the outcome, then what it is made of).

| Week | Long form | Shorts from |
|---|---|---|
| 1 | I1 | I1 |
| 2 | D1 | D1 |
| 3 | X1 | X1 (the vertical whole), D1 |
| 4 | Q1 | X1 |
| 5 | Q2 | Q2 |
| 6 | X2 | Q2, X2 |
| 7 | Q3 | X2 |
| 8 | Q4 | Q3, Q4 |
| 9 | X3 | X3 |
| 10 | Q5 | Q4, X3 |
| 11 | Q6 | Q5, Q6 |
| 12 | X6 | Q6, X6 |
| 13 | X10 | X6, X10 |
| 14 | Q7 | X10 |
| 15 | X8 | X8 |
| 16 | Q8 | Q7, Q8 |
| 17 | X7 | X7, Q8 |
| 18 | Q9 | X7 |
| 19 | X4 | X4 |
| 20 | Q10 | X4, Q10 |
| 21 | X11 | Q10, X11 |
| 22 | X5 | X11, X5 |
| 23 to 27 | L1 to L5 | X5, each L |
| 28 | X9 | X9 |
| 29 | P1 | P1 |
| 33 | B1 | B1, the buyer cut to LinkedIn |

`Q10` and `X11` take weeks 20 and 21, straight after `X4`, and everything after them moved two
weeks. If the release they need has not shipped by week 18, they move to after `X9` and the later
weeks move back.

Twenty-two weeks before the first language variant is deliberate: the Scala story has to exist
before the variants mean anything. If the TikTok experiment is dropped at week eight, nothing
else changes.

## Re-recording policy

An episode is re-recorded when a command in it no longer works on the current release, or when
a screen it shows (the console, the CLI's output) has changed enough to mislead. The version
number moving is not a reason. The description carries "recorded with ankka 0.20.0; still
current at 0.x" and is updated on each release, which is a five-minute job and the honest list.
