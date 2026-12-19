# Episodes

Every episode, with its tier, target length, the docs page it pairs with, the visuals it uses and
the shorts cut from it. Scripts are in `../scripts/<id>-<slug>.md`. Visual ids are defined in
`../visuals/inventory.md`; shorts in `../shorts/inventory.md`.

Lengths are targets for the edited video. Recorded against ankka v0.20.0, except `Q10` and `X11`,
which need the first release that carries the protocol-model docs and skills (ankka PR #321).

## Introduction

The first thing a new viewer sees. All why: what ankka is for, answered as the questions a newcomer
has, with no command and no code.

| Id | Title | Length | Pairs with | Visuals | Shorts |
|---|---|---|---|---|---|
| I1 | What is ankka? | 4:58 | `README.md` ("Why ankka"), `docs/index.md`, `docs/concepts/control-plane.md`, `docs/concepts/replicated-entities.md`, `docs/build/testing.md`, `docs/build/topics.md` | CD-01, DG-26, DG-01, AN-12, DG-18, AN-15, DG-28, DG-20, AN-13, AN-16, AN-04, AN-14, DG-29, DG-12 | S-56, S-57 |
| I2 | The ankka family | 3:40 | the organisation's profile README (`ankka-cloud/.github`) | CD-01, AN-17, AN-18 to AN-25, CD-04 | none |

## Demo

| Id | Title | Length | Pairs with | Visuals | Shorts |
|---|---|---|---|---|---|
| D1 | ankka: a service from nothing to deployed, in five minutes | 5:00 | `README.md` | CD-01, SC-02, SC-03, SC-04, SC-06, SC-11, SC-12, DG-01, AN-03 | S-01, S-02 |

## Quickstart series: build on ankka

In the order of `docs/get-started/`. Each episode ends by naming the next and the explainer that
holds its why.

| Id | Title | Length | Pairs with | Why in | Visuals | Shorts |
|---|---|---|---|---|---|---|
| Q1 | Install the tools | 4:00 | `get-started/install.md` | X5 (what the sidecar image is for) | SC-01, DG-14 | S-03 |
| Q2 | Your first service in Scala | 10:00 | `get-started/first-service-scala.md` | X2, X3, X10 | SC-02, SC-03, SC-04, SC-05, DG-06, DG-03, DG-05, AN-02 | S-04, S-05, S-06 |
| Q3 | Watch it in the local console | 5:00 | `operate/local-console.md` | X10 (unattributed time, the journal) | SC-06, DG-13 | S-07 |
| Q4 | Change the domain | 7:00 | `first-service-scala.md` ("Change the domain") | X3 | SC-07, DG-04 | S-08 |
| Q5 | Work with a coding agent | 10:00 | `get-started/coding-agents.md` | X4 (the component table the agent fills) | SC-08, DG-18 | S-09, S-10 |
| Q6 | Deploy to a local platform | 10:00 | `get-started/deploy-locally.md` | X6 | SC-09, SC-10, SC-11, SC-12, SC-13, DG-07, DG-16, AN-03 | S-11, S-12, S-13 |
| Q7 | Your first interface | 7:00 | `get-started/first-interface.md` | X4 (web hosting is a hosting mode, not a component) | SC-14, DG-17 | S-14 |
| Q8 | The same commands against a cloud installation | 8:00 | `platform/install-gke.md`, `deploy/deploy-a-service.md`, `deploy/expose.md` | X7 | SC-15, DG-14, DG-08, AN-04 | S-15, S-16 |
| Q9 | Deploy from CI | 5:00 | `deploy/ci.md` | X6 (a deploy token is a member) | SC-16, DG-07 | S-17 |
| Q10 | Check the design before you build it | 9:00 | `build/protocol-models.md` | X11 (why the orders between components need searching) | SC-31, DG-23, AN-11 | S-55 |

`Q10` is outside `docs/get-started/` and keeps the `Q` prefix because it is follow-along and continues
the `orders` service from `Q5`. It is published after `X4`, where the viewer first meets workflows and
timers, not after `Q9`.

## Language variants: your first service in ...

Each follows `Q2`'s shape and is shorter, because the viewer has seen the shape. Recorded after
`Q2` is published and `X5` exists.

| Id | Title | Length | Pairs with | Why in | Visuals | Shorts |
|---|---|---|---|---|---|---|
| L1 | Your first service in Python | 8:00 | `first-service-python.md` | X5 | SC-17, DG-09, AN-07 | S-18 |
| L2 | Your first service in TypeScript | 7:00 | `first-service-typescript.md` | X5 | SC-18, DG-09 | S-19 |
| L3 | Your first service in Rust | 8:00 | `first-service-rust.md` | X5 | SC-19, DG-09 | S-20 |
| L4 | Your first service in Java | 6:00 | `first-service-java.md` | X5 | SC-20, DG-09 | S-21 |
| L5 | Your first service in Kotlin | 6:00 | `first-service-kotlin.md` | X5 | SC-21, DG-09 | S-22 |

## Explainers: how ankka works

One idea each. Mostly diagrams. Each names the quickstart where the idea is seen.

| Id | Title | Length | Pairs with | Seen in | Visuals | Shorts |
|---|---|---|---|---|---|---|
| X1 | ankka in two minutes | 2:20 | `docs/index.md` | D1 | DG-01, DG-02, DG-09, DG-14, DG-19, DG-20, AN-06 | the whole thing, vertical: S-23 |
| X2 | Effects are data | 2:30 | `concepts/effects.md` | Q2 (watched after it) | DG-03, AN-01, SC-03 | S-24, S-25 |
| X3 | Wire names: the method name is not the protocol | 4:00 | `concepts/wire-names.md` | Q2, Q4 | DG-04, AN-08 | S-26, S-27 |
| X4 | The components, and how the runtime hosts them | 7:00 | `concepts/components.md` | Q2, Q5 | DG-02, DG-11 | S-28, S-29, S-30 |
| X5 | One journal, seven languages | 6:00 | `concepts/polyglot.md` | L1 to L5 | DG-09, AN-07 | S-31, S-32 |
| X6 | Desired and observed state | 6:00 | `concepts/control-plane.md` | Q6, Q9 | DG-07, AN-03 | S-33, S-34 |
| X7 | Clusters and instances | 6:00 | `concepts/clustering.md` | Q8 | DG-08, AN-04, SC-22 | S-35, S-36 |
| X8 | What the runtime is built on | 4:00 | `concepts/architecture.md`, `README.md` | D1 | DG-12 | S-37, S-38 |
| X9 | Agents and sessions | 6:00 | `concepts/agents.md` | Q5 (if the agent episode adds an agent) | DG-10, AN-09 | S-39, S-40 |
| X10 | Where every piece of state lives | 6:00 | `concepts/architecture.md`, `build/personal-data.md`, `platform/erasure.md` | Q2, Q3 | DG-11, DG-05, AN-02 | S-41, S-42, S-52 |
| X11 | The orders nobody tested | 3:00 | `concepts/designing-services.md` ("Orders between components are checked with a protocol model") | Q10 (watched after it) | DG-23, AN-11 | S-53, S-54 |

## Build it: a whole application in one sitting

The tier the campaign page calls "build it, don't buy it". A recognisable application, built from
a spec-kit specification with a coding agent, run, deployed and costed, in one recording. Fifteen
to twenty-five minutes. Treatments in `treatments/`; a row moves to a script once its dry run has
been done. One a month, after batch 1 is published.

| Id | Title | Length | Pairs with | Why in | Visuals | Shorts |
|---|---|---|---|---|---|---|
| B1 | papercast: from a spec to a deployed service in one sitting | 25:00 (the dry run decides whether it splits into B1 and B2) | `get-started/coding-agents.md`, `concepts/designing-services.md` | X4, X9, X6 | CD-01, DG-18, DG-24, SC-23, SC-24, SC-25, SC-26, AN-03 | S-43, S-44, S-45, plus the 90-second buyer cut |

## Patterns: a real system, done properly

Long explainers over a real codebase: one way of building a kind of system, and the five places
the platform makes it natural. Twenty to thirty minutes, mostly diagrams and traces, a little
code. Not a build and not a tour. Each is cut into claims with reasons, which is what LinkedIn
takes. Treatments in `treatments/`.

| Id | Title | Length | Pairs with | Why in | Visuals | Shorts |
|---|---|---|---|---|---|---|
| P1 | Evidence you can trace: what a lab cloud needs before it runs an experiment (Mammalian Biotech's Bench) | 25:00 | `concepts/agents.md`, `concepts/designing-agents.md`, `build/workflows.md`; the experiment proposals service's `concepts/motivation.md` and `concepts/evidence.md` | X2, X9, X10 | CD-01, DG-25, DG-21, DG-22, AN-10, SC-27, SC-28, SC-29, SC-30 | S-46 to S-51 |

## Counts

| | Episodes | Edited minutes | Shorts |
|---|---|---|---|
| Introduction | 2 | 8 | 2 |
| Demo | 1 | 5 | 2 |
| Quickstarts | 10 | 75 | 16 |
| Languages | 5 | 35 | 5 |
| Explainers | 11 | 54 | 22 |
| Build it | 1 | 25 | 3 |
| Patterns | 1 | 25 | 6 |
| Total | 31 | 228 | 56 |

## Rules

- `I1` names no other product and no kind of product by a brand. It gives no figure for tokens or
  reliability that was not measured on a real build, and never says ankka prevents a model being
  fooled, only that it gives the places to check.
- An episode has one takeaway, written at the top of its script. If a second appears while
  recording, it goes on the tangent list in the script, for another episode.
- An episode never explains what its paired explainer explains. It says the one sentence and
  names the explainer.
- A quickstart shows every command it runs, in full, on screen, and the pinned comment repeats them.
- The recorded version appears on the title card and in the description. An episode is re-recorded
  when a command in it stops working, not when the version number moves.
- Nothing in `L1` to `L5` repeats `Q1`: each starts after install.
- `Q10` and `X11` say "protocol model", never "model" alone, which in every other episode is the
  model behind an agent. Neither says a protocol model proves anything about the code, and a result
  is never quoted without its bounds.
- A `B` episode shows a real, timed build. The elapsed clock stays on every time-lapse, the
  description states the wall-clock and the number of interventions, and a take is never edited to
  hide one. A `B` episode never shows or names an earlier version of the same application on
  another platform.
- A `P` episode records against a tagged version of the codebase it explains, named in the
  description beside the ankka version, and promises nothing past that codebase's own
  limitations page.
