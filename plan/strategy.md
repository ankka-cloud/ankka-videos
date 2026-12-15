# Strategy

## The problem the plan solves

One long walkthrough from install to a cluster on GCP mixes two things a viewer wants at
different moments: doing (install this, run that) and understanding (why handlers return
values, why the operator is not an ankka application). Diátaxis names the split: a tutorial
that stops to explain theory should become a tutorial plus a linked explanation. The projects
closest to ankka (Temporal, Dapr, Convex, Restate, Akka) all publish the two as different
videos. So does this plan. The long walkthrough is still recorded, once, as raw material.

## Three tiers

| Tier | Id prefix | Job | Length | Shape |
|---|---|---|---|---|
| Introduction | `I` | say what ankka is for and why, as the first questions a newcomer has | 3 to 4 min | diagrams, no commands, no code; the first thing published and what every short can point a stranger at |
| Demo | `D` | show the outcome: a service written, run, deployed and exposed, in one sitting | 5 min | screen capture, fast, almost no explanation; the top of the channel and the README |
| Quickstart series | `Q`, `L` | one thing per episode, in the order of `docs/get-started/`; the viewer follows along | 4 to 10 min | screen capture with a few diagram cut-ins; ends by naming the next episode and the explainer for its why |
| Explainers | `X` | one idea per episode from `docs/concepts/` | 2 to 7 min | diagrams and animations, a little screen; stands alone; cut into shorts |
| Build it | `B` | a whole recognisable application from a spec to deployed and costed, in one sitting | 15 to 25 min | a timed build with a coding agent, compressed; ends with the bill and the limitations; the buyer story's tier (campaign) |
| Patterns | `P` | one way of building a kind of system properly, over a real codebase | 20 to 30 min | long explainer: diagrams, traces, a little code; the source of the claims-with-reasons cuts |

## Where each tier sits on the developer journey

Tim Berglund's stages, and what serves each:

| Stage | What the viewer wants | Served by |
|---|---|---|
| Discover | to notice ankka and find it credible | `I1` (what it is for), `D1`, `X1` (two minutes), `X8` (what the runtime is built on), shorts |
| Understand | to know what it is and how it thinks | the `X` series |
| Play | to succeed once, quickly | `Q1` to `Q4`, the `L` variants |
| Build | to solve a real problem | `Q5` to `Q10`, then the docs; `B1` shows the whole of one; `P1` shows how to do one kind right |
| Advocate | to tell others | the shorts are made to be reshared; community recordings later |

Videos stop at Build on purpose; the `B` and `P` tiers go deeper into Build, not past it. The docs, the skills and `ankka mcp` carry the rest, and the
transcripts of every video are published so coding agents read them too.

## How the pieces link

Every quickstart names one explainer. Every explainer names the quickstart where the idea is
seen. Every short names its source episode. The introduction names the demo. The demo names the first quickstart.

```mermaid
flowchart LR
  I1[I1 what is ankka] --> D1
  D1[D1 demo] --> Q1
  subgraph Q[quickstart series]
    Q1 --> Q2 --> Q3 --> Q4 --> Q5 --> Q6 --> Q7 --> Q8 --> Q9
    Q5 --> Q10
  end
  subgraph L[language variants, after Q2]
    L1 & L2 & L3 & L4 & L5
  end
  Q2 -.-> L
  subgraph X[explainers]
    X1 & X2 & X3 & X4 & X5 & X6 & X7 & X8 & X9 & X10 & X11
  end
  Q2 -. why .-> X2 & X3
  Q3 -. why .-> X10
  Q4 -. why .-> X3
  Q6 -. why .-> X6
  Q8 -. why .-> X7
  Q10 -. why .-> X11
  L -. why .-> X5
  X --> S[shorts]
  S -- call to action --> X
  S -- call to action --> D1
```

The pairing in full is in `episodes.md`. The rule when adding an episode: it must sit in one tier,
pair with one docs page, and name at least one neighbour.

## What the videos pair with in the repository

| Video | Docs page |
|---|---|
| `I1` | `README.md` ("Why ankka"), `docs/index.md` |
| `D1` | `README.md`, `docs/index.md` |
| `Q1` | `docs/get-started/install.md` |
| `Q2`, `Q3`, `Q4` | `docs/get-started/first-service-scala.md`, `docs/operate/local-console.md` |
| `Q5` | `docs/get-started/coding-agents.md` |
| `Q6` | `docs/get-started/deploy-locally.md` |
| `Q7` | `docs/get-started/first-interface.md` |
| `Q8` | `docs/platform/install-gke.md`, `docs/deploy/deploy-a-service.md`, `docs/deploy/expose.md` |
| `Q9` | `docs/deploy/ci.md` |
| `Q10` | `docs/build/protocol-models.md` |
| `L1` to `L5` | `docs/get-started/first-service-{python,typescript,rust,java,kotlin}.md` |
| `X1` | `docs/index.md` |
| `X2` | `docs/concepts/effects.md` |
| `X3` | `docs/concepts/wire-names.md` |
| `X4` | `docs/concepts/components.md` |
| `X5` | `docs/concepts/polyglot.md` |
| `X6` | `docs/concepts/control-plane.md` |
| `X7` | `docs/concepts/clustering.md` |
| `X8` | `concepts/architecture.md`, `README.md` |
| `X9` | `docs/concepts/agents.md` |
| `X10` | `docs/concepts/architecture.md` ("where state lives") |
| `X11` | `docs/concepts/designing-services.md` ("Orders between components are checked with a protocol model") |

A follow-up in the ankka repository, not here: let a page's frontmatter name its video so the
docs tool renders an embed and the skill carries the link. That is a `tools/docs` change and
goes through ankka's own workflow.

## What is deliberately not in the plan

- A talking head. The voice carries the energy; the screen carries the attention. See
  `production.md`.
- Live streams. Edited video only until the series exists.
- A course platform with exercises (Temporal and Dapr do this). The docs are the exercises.
- Launch-week style stunts. Possible later, around a release, once the series is there to point at.
- Anything about the hosted product. It is private until it is live.
- An episode on how ankka's own handover is model-checked (`concepts/replicated-entities.md`, "What
  the handover is checked for"). No episode covers replicated entities yet; it is one beat of that
  explainer when it exists.
