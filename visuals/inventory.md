# Visual inventory

Every diagram, animation, screen capture and card, with what it shows and which episodes use it.
All diagrams are made in batch 0 (`../plan/schedule.md`) from `src/tokens.json`, in both themes
and both frames. Sources go in `src/diagrams/<id>.svg`, `src/motion/<id>/`, and recordings in
`src/screens/<id>/` (not committed; large).

## Diagrams

| Id | Shows | Elements | Used by |
|---|---|---|---|
| DG-01 | the two halves of ankka: inside a service (your components, the runtime), around it (control plane, operator, the infrastructure they manage, Kubernetes) | two dashed regions; components as glass boxes; runtime as slate; control plane and operator as slate with "an ankka application" / "not one" labels | D1, X1, X6, I1 |
| DG-02 | the component map: callers to an endpoint, the component client routing to entities, workflows, agents by id; projections to views and consumers; timers; topics | the docs' `components.svg` redrawn in the grammar; must crop to a square core | X1, X4, Q5 |
| DG-03 | an effect's life: handler returns a value; the runtime reads it; journal write; reply | four stations left to right; the value drawn as a small card with `persist(ItemAdded) thenReply` on it | Q2, X2 |
| DG-04 | wire name beside method name: `"add-item"` fixed, `addItem` free; what each name is used for (routing, the journal manifest, timers, the console) | two columns, the wire name amber; a list of consumers of the name | Q4, X3 |
| DG-05 | event sourcing: a journal of events, replay into state, a restart arrow | a strip of event cards, an arrow folding them into one state card | Q2, X10 |
| DG-06 | the anatomy of a template project: the tree from `first-service-scala.md` with each layer named (domain, application, api, test) | the tree in mono with four brackets | Q2, L1 to L5 (relabelled per language) |
| DG-07 | desired and observed state: `service.json` to the control plane to an `AnkkaService` to the operator to the namespace, and status flowing back with a generation | left to right, the generation counter on the descriptor and on every status card | Q6, Q9, X6 |
| DG-08 | a service's cluster: three instances, entities spread by id, one journal; a fourth instance joining during a rollout | three dashed instance boxes, entity dots, a shared journal below | Q8, X7, I1 |
| DG-09 | the three hosting modes: JVM (Scala, Java, Kotlin in one JVM), process beside the sidecar (Python, TypeScript, Go: two containers, the protocol between), WebAssembly module loaded into the runtime (Rust) | three columns, the runtime slate in each, the journal below all three | L1 to L5, X1, X5 |
| DG-10 | an agent session: sharded by session id, one request at a time, the session's memory as an entity, the model loop, tools and guardrails run by the platform | the agent as a glass box, its session entity below, the model provider outside the dashed region | X9 |
| DG-11 | where every piece of state lives: one Postgres per service with journal, snapshots, durable state, view rows, projection offsets, timers; and what is memory only | a database box with six labelled tables; a greyed "memory" region beside it. For X10 beats 12 to 14, three more builds: a personal field as ciphertext in the journal, a view, a topic and a backup; the keyring outside with its own database; one key struck out and every copy greyed | Q3, X4, X10 |
| DG-12 | what the runtime is built on: your components, the ankka runtime, Apache Pekko, Postgres, with "Apache 2.0" down the side; each component kind over what hosts it (a sharded actor, a projection, a swept table, a route tree); the component client between them; three instances as one cluster | a stack that builds in the order X8 names it; no logos. Redrawn 2026-11-16: the drawn DG-12 is a licence timeline and is not used | X8, I1 |
| DG-13 | a request trace as a tree: `POST /{id}` 41 ms, `item#add-item` 1.2 ms, `unattributed` 40 ms | the console's trace redrawn, the unattributed bar amber | Q3 |
| DG-14 | one CLI, two installations: a kind cluster on a laptop and a GKE installation, the same `ankka services apply` arrow into each | two dashed regions, the laptop one small, the cloud one large, one command in the middle | Q1, Q8, X1 |
| DG-15 | the journey map: discover, understand, play, build, with the series' episodes placed on it | for the channel trailer and this plan only | channel art |
| DG-16 | hostname derivation: `<service>-<project>.<base>`, one label deep, and why (one wildcard certificate) | the hostname built from three coloured parts | Q6 |
| DG-17 | a web-hosted interface: the proxy, the static app, a mount `/api` to `backend`, the request path with `/api` removed | the proxy as slate, two arrows, the stripped prefix shown | Q7 |
| DG-18 | what a coding agent gets: the skills (the docs of this version, one per kind of task) and `ankka mcp` (control plane, this machine, the docs) | two columns of mono names feeding one agent box | Q5, I1 |
| DG-19 | erasure: one record held in four stores (the journal, view rows, topics, backups), the keyring outside with its own database, and the record after its key is destroyed, every copy reading as erased | four stores in a row, the personal field as ciphertext in each; the key struck out, the copies greyed. Drawn 2026-12-01, wide, tall and light | X1 |
| DG-20 | deterministic and model-driven parts of one service: a workflow step calls an agent, an agent's tool calls an entity; the two kinds of agent; guardrails and judgments; where the model runs | workflow and entity marked deterministic, the agent model-driven, the model provider outside. Drawn 2026-12-01, wide, tall and light | X1, I1 |
| DG-21 | how one piece of evidence earns its place: fetch, hash, parse, extract with quotations, the deterministic gate, the five verification checks, the review queue, and the impact walk | the service's own `evidence.svg` redrawn; the gate and the checks amber | P1 |
| DG-22 | what had to be true before bench time is committed: Mammalian's five constraints, each beside the requirement it makes; one line lit at a time | new; five rows, the lit row amber, built in the order the episode takes them | P1 |
| DG-23 | three parties around one order: the `order` entity in the middle, the `checkout` workflow with its charge and confirm steps, the `order-timeouts` timed action, and the payment provider outside the service; what each holds written under it | the entity as a glass box; the workflow's steps as two stations; the provider outside the dashed region; the timed action with no clock drawn, on purpose | Q10, X11 |
| DG-24 | papercast's component map: account and schedule entities, the schedules-by-owner view, the recurring timer, the podcast workflow's four steps, two agents, the endpoint behind `Authenticate`, the bucket, the web-hosted interface | DG-02's grammar with this application's boxes; builds in the order the agent's plan names them | B1 |
| DG-25 | the investigation: request to approved design, with the model stages, the deterministic gates, the three reviewer pauses and the kept outcomes in four colours | the service's own `investigation.svg` redrawn in the grammar; must build in five parts, one per idea | P1 |
| DG-26 | the two places AI enters software: building it (a model in the development process, writing the code) and running in it (a model inside the service, doing work ordinary code cannot); under each, what needs managing: tokens and faithfulness to the request on one side, invented answers, hidden instructions and unchecked replies on the other; ankka under both | two halves, one lit at a time, then both; the frame `I1` hangs on, returned to at its production beat. No product is named or drawn | I1 |
| DG-27 | one feature built two ways: a model writing it in a general-purpose language, where most of what it writes is plumbing (retries, locking, serialisation, queues, idempotency); and a model writing ankka components, where what it writes is the domain | two columns of blocks, plumbing grey and domain glass, the left tall and mostly grey, the right short and mostly glass. A figure appears on it only if it has been measured | I1 |
| DG-28 | a guarded agent: text in through an input guardrail, the model loop, a tool call passing through an entity's own rule (and refused by it), a typed answer in place of free text, an output guardrail, and a person's approval before a tool that needs one | the agent as a glass box inside the service's dashed region, the model provider outside; each check amber; the refused call returns along its own arrow | I1 |
| DG-29 | parity: one request sent to the original system and to the rebuild, the answer the original was recorded giving between them, and a test holding the rebuild to it; the original then greyed, the test staying | two systems left and right, the recorded answer as a card in the middle; no named technology on the original | I1 |
| DG-30 | a deployment from a sentence to Ready: on your machine a coding agent and `ankka mcp`, the CLI's MCP server; on the platform the control plane, which records what you want, and the operator, which makes it so: the service, its own database, its account and its address in the cluster | two dashed regions, slate for the platform's parts, glass for the agent and the service, a green Ready pill | I1 |
| DG-31 | a replicated entity across three installations (arrakis, caladan, giedi prime): the same journal in each, one home (amber) that writes, followers that answer reads from their own copy, a write anywhere forwarded to the home; the home can be handed over; a follower keeps answering reads when the home cannot be reached and nothing is written in two places | three dashed installations side by side, dotted lines for records travelling | I1, a later replication explainer |
| DG-32 | the specification is the source of truth: one Gherkin scenario from the shopping cart's features (amber, the thing explained), the code under it as a projection written by the coding agent, the tests written from the scenarios, and the running service checked against every scenario and marked met; two notes, that the specification is compact and that each scenario is the basis for a test. "Source of truth", "projection" and "compact" are this episode's words, with no figure | one amber box over two glass boxes over a slate bar | I1, Q5 |
| DG-33 | messages inside a service, between services and beyond: in one service an entity's change reaches a consumer; the consumer publishes to a topic (amber) on the broker, Kafka, provided as the database is; a consumer or view in another service reads the topic; a system outside ankka reads the same topic or publishes to one | two dashed services over a slate broker bar, an outside system as a store box below | I1, a topics explainer |
| DG-34 | the public ankka repositories: ankka in the middle, ankka-flow beside it, two libraries and then two applications above, and below, in a dashed region, what a coding agent reads: the marketplace and the brain | slate for the two platforms, glass for the rest, ankka amber; a dotted arrow both ways for the topics ankka-flow shares, a solid one from ankka-reasoning to the integration it uses | I2 |

Numbering, corrected 2026-12-06: DG-19 and DG-20 are the two diagrams drawn under those ids for X1
(erasure; deterministic and model-driven). The papercast map and the investigation, which this table
had listed under the same ids before either was drawn, are DG-24 and DG-25. `I1` is the "What is
ankka?" introduction (`../scripts/I1-what-is-ankka.md`).

## Animations

| Id | Animates | Built from | Used by |
|---|---|---|---|
| AN-01 | the effect value travelling: handler to runtime to journal to reply, each station lighting in turn | DG-03 | X2, Q2 |
| AN-02 | replay: the service stops, memory empties, events fold back into state on restart | DG-05 | Q2, X10 |
| AN-03 | a descriptor becoming `Ready`: the generation ticks, the status pill goes `UpdateInProgress` to `Ready`, the database and address appear | DG-07 | D1, Q6, X6 |
| AN-04 | a rolling update: a new instance joins, entities hand over, an old one leaves, readiness waits for membership | DG-08 | Q8, X7, I1 |
| AN-05 | the card system: title in, section cards, lower-third slide, end card tiles | CD-01 to CD-05 | every episode |
| AN-06 | the 100-second montage: DG-01, DG-02, DG-09, DG-14 resolving in turn, each held two seconds | the four diagrams | X1 |
| AN-07 | the sidecar protocol: a command arriving at the runtime container, crossing to the process, the effect coming back, the runtime writing | DG-09 (process column) | L1, X5 |
| AN-08 | a rename: `addItem` becomes `add`, nothing breaks; `"add-item"` becomes `"add"`, the in-flight request and the stored timer break | DG-04 | X3 |
| AN-09 | a session: three requests queue, one runs at a time, memory grows as an entity's events | DG-10 | X9 |
| AN-10 | the impact walk: one source changes status, and every dependent assessment, package, approach and design is flagged in turn; the approved version stays | DG-21 (the dependency graph below it) | P1 |
| AN-11 | the trace, one state at a time: the checkout starts on a placed order, the timer cancels it, the charge step charges anyway, the confirm step is refused; the order ends cancelled and charged, in amber. Then the same steps with the order holding, and the timer's arrow refused | DG-23; the states are the ones `Q10`'s clean take printed | X11, Q10 |
| AN-12 | the build comparison as code being written: on the left one feature (add an item to a cart) typed by hand in a general-purpose language and scrolling, with a chip for each kind of plumbing as its code starts (retries, locking, idempotency, persistence, serialisation, queues); on the right the same feature typed as ankka's cart entity, nineteen lines, over the runtime. The left is an illustration and was never compiled; the right is the tested sample. Both are coloured as an editor would (keywords amber, strings green, types pale blue, comments dim), a departure from amber meaning the thing being explained. No figures | DG-27 | I1 |
| AN-13 | a deployment, each part as it is named: the sentence to a coding agent, `ankka mcp`, `apply_service` to the control plane, the operator, the service with its database, its account and its address in the cluster, then Ready | DG-30 | I1 |
| AN-14 | a replicated entity: the home, then the followers and the records reaching them, a reader at each installation, a write at a follower forwarded to the home, that the home can be handed over, and what holds when the home cannot be reached | DG-31 | I1 |
| AN-15 | the specification as the source: the specification, its Gherkin scenario, the code as a projection of it, the note that it is compact, the tests written from the scenarios, the running service marked met | DG-32 | I1 |
| AN-16 | messages: an entity's change, the consumer that reacts to it, the topic it publishes to on the broker, a second service reading the topic, then a system outside ankka | DG-33 | I1 |
| AN-17 | the family built one repository at a time, amber on the one being named, ending on the whole picture with ankka lit; a version for GitHub plays once on no background | DG-34 | I2 |
| AN-18 to AN-25 | what each project does, one scene each: components dropping into a service, the service in a project, the project as pods on Kubernetes (AN-18); two streamlets with typed ends wired by a blueprint, checked, then run as a Deployment and a FlinkDeployment (AN-19); a phone and a television on one surface entity (AN-20); a topic, the graph sink, Neo4j (AN-21); evidence, claims and a belief revised from 38% to 61% (AN-22); two vans' routes improving under three constraints (AN-23); plugins connecting to a coding agent, and the skills in one (AN-24); the brain pointing at six repositories, read first by an agent (AN-25) | new, no still | I2 |

## Screen captures

Recorded in the clean take of the episode named first; reused by the others. Profile and
window rules in `style.md`.

| Id | Captures | Recorded in | Reused by |
|---|---|---|---|
| SC-01 | `brew install thinkmorestupidless/tap/ankka`, `ankka version`, the prerequisite checks | Q1 | |
| SC-02 | `ankka init orders`, the tree, `Main.scala` | Q2 | D1 |
| SC-03 | `sbt test` to green, the three suites and their timings | Q2 | D1, X2 |
| SC-04 | `sbt schema`, `docker compose up -d`, `sbt run`, the four `curl` calls including the 400 | Q2 | D1 |
| SC-05 | ctrl-c, `sbt run` again, `curl` reads the item back | Q2 | X10 |
| SC-06 | `ankka local console`: components, the route form, sending `POST /items/i1`, the trace, the state query, the refused command | Q3 | D1 |
| SC-07 | the domain change: the event, the handler, the wire name, the test, the run | Q4 | |
| SC-08 | Claude Code in the project: skills loading, `ankka mcp` tools used, the inspect pass | Q5 | |
| SC-09 | `kind create cluster`, `deploy-local.sh` (time-lapse, counter) | Q6 | |
| SC-10 | `ankka config set`, `ankka login` (cut to result), `ankka whoami`, organization and project | Q6 | |
| SC-11 | `sbt Docker/publishLocal`, `kind load`, `ankka services apply`, `list` going `UpdateInProgress` to `Ready`, `get` | Q6 | D1 |
| SC-12 | `ankka services expose orders`, `curl` the HTTPS hostname | Q6 | D1 |
| SC-13 | `ankka services logs`, `restart`, `history` | Q6 | |
| SC-14 | `ankka init shop-web --language web`, `ankka local web`, the browser, the deploy with a mount | Q7 | |
| SC-15 | the same `apply`, `list`, `get`, `expose` against the cloud installation; the hosted console | Q8 | |
| SC-16 | a GitHub Actions run using the ankka action, the deploy token as a secret, the service's history showing the token | Q9 | |
| SC-17 | `ankka init --language python`, `uv run pytest`, run beside the sidecar | L1 | |
| SC-18 | the TypeScript equivalent | L2 | |
| SC-19 | the Rust equivalent, `cargo build --target wasm32-unknown-unknown` | L3 | |
| SC-20 | the Java equivalent, the Maven wrapper | L4 | |
| SC-21 | the Kotlin equivalent, the Gradle wrapper | L5 | |
| SC-22 | two terminals, two nodes of `orders` as one cluster, a write on `:9000` read on `:9001` | X7 | |
| SC-23 | the papercast implement run as a time-lapse with the elapsed clock in the corner; three stops at full speed (the recurring timer, the audio step's recovery, the ACL) | B1 | |
| SC-24 | the local console during a scheduled run: the timer row, the workflow mid-step with the model call attributed, stop and start, the step resumes | B1 | |
| SC-25 | the papercast interface: a schedule, its run history, an episode playing | B1 | |
| SC-26 | the morning after: a run nobody watched, its trace, and the bill for it | B1 | |
| SC-27 | the request arriving in the Bench interface; an approved design, one claim clicked through to the passage in the source, beside a chat model's unsourced paragraph for the same request | P1 | |
| SC-28 | a finding quarantined by the gate: the quotation not found at its offsets, no second model call in the trace | P1 | |
| SC-29 | a verification in the Bench interface: label `entailed`, the negation check failed, the record rejected; the attempts kept on the record | P1 | |
| SC-30 | a workflow `Paused` with no timeout at the reviewer's step, three days old; Dr. Samuel Ivić's decision card and the API sending the same command; `GET /api/v1/runs/{id}` | P1 | |
| SC-31 | the agent given the checkout request: the design's one line saying a protocol model is needed and why; the `.qnt` file; `quint run` printing the trace to the charged and cancelled order; the two fixes put to the person; `quint verify` reporting no violation for the chosen one; the scenario written from the trace | Q10 | X11 (the trace alone) |

## Cards

See `style.md`, "Cards": CD-01 title and thumbnail, CD-02 section, CD-03 command lower-third,
CD-04 end card, CD-05 short frame.

## Backgrounds

| Id | Source | Used by |
|---|---|---|
| BG-wide | `src/backgrounds/bg-wide.svg` | every 16:9 surface: diagrams, animations, CD-01 to CD-04, behind screen captures that do not fill the frame |
| BG-tall | `src/backgrounds/bg-tall.svg` | every 9:16 surface: CD-05 and the tall diagram variants |

## Made so far

Batch 0's set, all made 2026-10-24. Every wide source renders to `render/<id>.png` (4K) or
`render/<id>/<id>.mp4` (1080p, 30 fps); every tall variant is derived by `src/motion/tall.mjs`
and rendered by `src/motion/tall-all.sh` to `render/tall/<id>.png` or `render/tall/<id>/<id>.mp4`
(1080 × 1920). `render/` is not committed; rerun the scripts.

| Id | Source | Length | Tall | Note |
|---|---|---|---|---|
| DG-01 to DG-18 | `src/diagrams/DG-NN.svg` | still | yes | DG-15 is the journey map for the plan and trailer only |
| AN-01 | `src/motion/AN-01.svg` | 9 s | yes | from DG-03 |
| AN-02 | `src/motion/AN-02.svg` | 8 s | yes | from DG-05 |
| AN-03 | `src/motion/AN-03.svg` | 10 s | yes | from DG-07 |
| AN-04 | `src/motion/AN-04.svg` | 10 s | yes | from DG-08; instance 3 leaves, not instance 1, so the handover is one movement |
| AN-05 | `src/motion/AN-05.svg` | 8 s | no, the cards are 16:9; CD-05 is the tall card | the card system in motion |
| AN-06 | `src/motion/AN-06.sh` | 10.4 s | yes | ffmpeg montage of DG-01, DG-02, DG-09, DG-14, each fading through the background |
| AN-07 | `src/motion/AN-07.svg` | 8 s | yes | DG-09's process column, widened |
| AN-08 | `src/motion/AN-08.svg` | 8 s | yes | from DG-04 |
| AN-09 | `src/motion/AN-09.svg` | 9 s | yes | from DG-10, the caller box dropped for the queue |
| AN-12 | `src/motion/AN-12.svg` | 32 s | yes | from DG-27, remade 2026-12-06 as code being typed; cut at 18.6 s into `AN-12-a.mp4` (the left panel) and `AN-12-b.mp4` (the right) |
| AN-13 | `src/motion/AN-13.svg` | 20 s | yes | from DG-30, made 2026-12-06 for I1; timed to beat 9's words |
| AN-14 | `src/motion/AN-14.svg` | 28 s | yes | from DG-31, made 2026-12-06 for I1; timed to beat 12's words |
| AN-15 | `src/motion/AN-15.svg` | 32 s | yes | from DG-32, made 2026-12-06 for I1; timed to beat 6's words |
| AN-16 | `src/motion/AN-16.svg` | 17 s | yes | from DG-33, made 2026-12-06 for I1; timed to beat 10's words |
| DG-19, DG-20 | `src/diagrams/DG-NN.svg` | still | yes | made 2026-12-01 for X1: erasure; deterministic and model-driven |
| DG-26 to DG-29 | `src/diagrams/DG-NN.svg`, generated with AN-12 by `src/diagrams/make-i1-visuals.py` | still | yes | made 2026-12-06 for I1; light variants too |
| DG-30 to DG-33 | `src/diagrams/DG-NN.svg`, by the same generator | still | yes | made 2026-12-06 for I1; light variants too |
| DG-34, AN-17 | `src/diagrams/DG-34.svg`, `src/motion/AN-17.svg`, `src/profile/`, all by `src/diagrams/make-i2-visuals.py` | still; 23 s | DG-34 only | made 2026-12-19 for I2; `src/motion/AN-17.sh` renders it and cuts one clip a beat; light variants of DG-34 and the profile version by `light.mjs` |
| AN-18 to AN-25 | `src/motion/AN-NN.svg`, all by `src/diagrams/make-i2-scenes.py` | as long as the voice takes: 22.5, 27.1, 15.9, 6.9, 26.8, 11.7, 18.4 and 14.2 s in `dez` | no | made 2026-12-19 for I2; `src/motion/I2-scenes.sh` renders them; `src/motion/frame.mjs` takes one frame of a scene for checking; timed to the voice in `ANKKA_VIDEO_OUT` |
| CD-01 | `src/cards/CD-01.svg`, `CD-01-explainer-example.svg` | still | n/a | template: `<text>` ids `title`, `number`, `series`, `version` |
| CD-02 to CD-04 | `src/cards/CD-0N.svg` | still | n/a | CD-03 renders on a transparent background |
| CD-05 | `src/cards/CD-05.svg` | still | is tall | marks the core square the tall diagrams land in, y 420..1428 |
| BG-wide, BG-tall | `src/backgrounds/` | still | | |
| DG-06-python, -typescript, -rust, -java, -kotlin | `src/diagrams/DG-06-<lang>.svg`, generated by `src/diagrams/make-dg06-variants.py` | still | yes | the trees the language pages end with (Python, TypeScript and Rust build `cart` by hand; Java and Kotlin from the template) |
| light variants | `src/diagrams/light/DG-*.svg`, derived by `src/motion/light.mjs` | still | no | for the docs only; rendered to `render/light/` |

Departures from the descriptions above, decided while drawing: DG-04 omits the journal manifest
from the wire name's consumers (the docs give the wire name three uses and the manifest is a
separate name); DG-11's title is "Where state lives"; DG-14 shows base domains rather than
control plane addresses and adds `ankka-gcp`; DG-16 colours the service amber and the project
green; DG-18 lists four control plane tools "and ten more"; DG-12 names the Business Source
License, which the public docs do not (ankka-brain decision 0002 does).

Departures in the I1 set (2026-12-06): DG-27 draws the plumbing a model writes as glass, because
the model wrote it, and the same plumbing on the right as one slate block, because the runtime
supplies it; nothing in it is amber. DG-28 has five amber elements, one for each check, where the
rule is one amber thing at a time: light them one at a time in the edit. DG-29 names no technology
on the original. Statements these make that no docs page states in those words: DG-26's two lists
of what needs managing, and DG-27's six kinds of plumbing (the README names retries, locking,
serialisation and idempotency). DG-21 to DG-25 are not drawn.

Also made for batch 0: the terminal, editor and browser profiles (`src/terminal/`, `src/editor/`,
`src/browser/`), the Resolve template guide and bin collector (`../resolve/`), and the demo
scripts for Q1 to Q6 (`src/demo/`). Fonts Inter and JetBrains Mono are installed locally.

Statements a diagram makes that no docs page states in those words: DG-01's runtime list is the
family thesis; DG-08's "one pod" per instance; DG-09's embedded runtime contents are the sidecar's
ownership table applied to the embedded case; DG-14's "images pulled from a registry". Each is
true of ankka 0.14.0 as built. They have not been checked against 0.16.3, which the series now
records with; check them before the first take that shows them.

## Order of making

All `DG-` first, as one job, then `AN-01` to `AN-03`, `AN-05`, `AN-06` for batches 1 and 2,
then the rest as their batch comes. `SC-` are made in the clean takes. Nothing is published until
the diagram it needs exists; a diagram is never redrawn for one episode.

## Follow-ups from the read-outs (2026-10-25)

The read-outs in `scripts/` were written against the 0.14.0 docs, and the series records with
0.14.0 (released 2026-10-25; the tap installs it). Each writer checked every beat against its page;
what the pages do not support was dropped from the words, and these beats now need a visual the plan
did not have, or a changed one:

- DG-09 relabelled: column one `JVM` (was `embedded`, a word no docs page uses), column two adds Go.
  Re-rendered wide, tall, light; AN-06 rebuilt in both frames. DG-09's `desc` updated.
- X5 is "One journal, seven languages" (`concepts/polyglot.md` at 0.14.0 counts seven). The plan has no
  Go first-service episode (an L6); the Go page `get-started/first-service-go.md` exists.
- X6 beat 10's text card: the page's "what reconciliation does not do" is no autoscaling, no
  cross-entity transactions, no respect for `kubectl` changes. Not "never deletes a database".
- X5 beat 11's text card, from `reference/limitations.md`: process routes read bodies whole; only
  Scala, Java and Kotlin call another service's gRPC; a module cannot stream; module objects at most
  4,000,000 bytes; no agents in Java or Kotlin yet.
- X2 beat 10: an `applyEvent` code card replaces the operator `Action` card (the operator is not on
  `concepts/effects.md`).
- Q3: the 0.14.0 console has a Topology view, not in SC-* or any DG; beat 9 names it.
- L3 beat 3 shows `.cargo/config.toml` beside `Cargo.toml`; L1 and L2 beat 6 show `main.py` /
  `main.ts` before the compose command.
- X8 and DG-12 name the Business Source License; no public page at 0.14.0 does (README: "Apache 2.0
  from top to bottom"). Trevor decides.
- Q5: check on the take that `ls .claude/skills` shows fourteen, as the 0.14.0 page says.
- Q6 pinned comment writes three items, `steps.sh` two; align before the clean take.


## Follow-ups from the move to 0.16.3 (2026-11-16)

The series now records with ankka 0.16.3. Every script's paired pages were compared between the
tags `v0.14.0` and `v0.16.3` of the ankka repository, and each version string in `scripts/`,
`plan/`, the cards and `src/demo/` was changed. No beat in Q2 to Q9, D1, L1 to L5, X1 to X7, X9 or
X10 states a fact its pages contradict at 0.16.3, so only the version strings changed. Nothing was
run: no command, no template, no take. What is left:

- **Akka is no longer named** (decided 2026-11-16), as in the docs at 0.16.3. X8 is rewritten as
  "What the runtime is built on" from `concepts/architecture.md` and the README, a first draft with
  no rough take. X1's takeaway and beat 2, L4's takeaway and beats 4 and 12, X7's hand-off, S-21, S-37
  and S-38 are reworded. DG-12 must be redrawn; the drawn one is a licence timeline. L4 now names
  X5 and X3 as its why, not X8.
- X5 beat 11: the sentence "Agents are not offered in Java or Kotlin yet" is removed; it was false
  (`reference/java-sdk.md` documents them). The rest of the beat is true and stays.
  `concepts/polyglot.md` still says it, so that page is stale.
- A newer release than 0.16.3 on recording day would print "ankka version Y is available".
  `ANKKA_NO_UPDATE_CHECK=1` is now set in `src/demo/lib.sh`, in Q1 to Q3's scripts and in the
  recording shell (`src/terminal/ankka-video.zsh`). Not tried on a take.
- Q6: an `orders` project made by the 0.14.0 CLI shows `runtime` 0.14.0 in `service.json`; make it
  again with the 0.16.3 CLI. `q6/reset.sh` now clones `v0.16.3`; an existing `~/demo/ankka` is left
  alone and must be moved to that tag by hand.
- Q5 now says eighteen skills, which is what the template's `.claude/skills` holds at `v0.16.3`;
  `get-started/coding-agents.md` still says fourteen. 0.16.3 also adds
  `get-started/design-and-build.md`, which Q5 does not mention.
- New in 0.16.3 and in no script: projects of several services (`ankka init --project`, service
  tags; Q9 beat 7), an erasable agent session (X9 beats 6 and 10). Personal data and erasure are now X10 beats 12 to
  15, a first draft, with S-52 and three new builds of DG-11.
- Table and read-out disagree, from before the move: X4 beat 1 (nine kinds, eight kinds), X1 beats 3,
  6 and 7, X2 beat 10, X6 beat 10; X5's note that "the title still says six".
- The cards' sources (CD-01, CD-04, AN-05) say `ankka 0.16.3`; `render/` has not been rendered again.
- DG-01, DG-08, DG-09 and DG-14's statements (above) are not checked at 0.16.3.
- B1's treatment now says 0.16.3; the papercast service is on 0.14.2.
- P1's script is a draft (`scripts/P1-evidence-you-can-trace.md`); every screen beat is pending.

## Follow-ups from the first assembled draft (2026-12-01)

X1 was assembled by `takes/assemble.py` and each beat's picture compared with its words.

- DG-12 is redrawn as the stack the table above describes (wide, tall, light). The licence timeline is
  kept in `src/diagrams/retired/` and is not rendered. Not drawn: the three instances as one cluster.
- CD-06, a command card, is new (`src/cards/CD-06.svg`): up to two commands with one line each on what
  they give you, for a beat that names a command and has no screen capture. Text ids `line1`,
  `note1`, `line2`, `note2`; rendered per episode by `src/motion/card.mjs`.
- A script's Screen column names one picture a beat. Where the words move on inside a beat, the
  picture now changes on the sentence, and `takes/<id>/visuals.json` is the record of it. X1's:
  beat 2 ends on DG-12, beat 3 on DG-03, beat 4 is DG-01 zoomed on the service, beat 5 is AN-03,
  beat 7 ends on DG-13, beat 8 is CD-06.

## Follow-ups from the move to 0.19.0 (2026-12-01)

Every current version string in `scripts/`, `plan/`, `README.md`, the cards (CD-01, CD-04, AN-05) and
`visuals/src/demo/` now says 0.19.0, including the package pins in L1, L2 and L3 and `q6/reset.sh`'s
tag. Only the strings changed.

- No script's paired docs pages were compared between `v0.16.3` and `v0.19.0`, so no spoken fact is
  checked at 0.19.0 yet.
- The CLI on the recording machine is 0.18.0; upgrade it before any screen take.
- `render/` still holds AN-05 as rendered at 0.16.3. Title and end cards are rendered per episode
  at assembly and pick the version up from `README.md`.
- X1's closing sentence about the limitations page is cut; its pinned comment still links the page.
- X1 was checked against the docs at `v0.19.0` (index, components, architecture, the build pages,
  limitations). Beat 3 now names HTTP, gRPC and MCP endpoints; beat 5 adds Kafka topics, object
  storage and erasure. DG-02 and DG-12 say "HTTP, gRPC, MCP". New: **DG-19, erasure** (four stores
  holding one record, the keyring, the record after the key is destroyed), wide, tall and light.
- Docs disagreements found at `v0.19.0`, not ours to settle here: `index.md`'s table says agents are
  "not yet" in Java and Kotlin while `build/agents.md` documents both; `build/grpc-endpoints.md` is
  marked Scala, Java, Kotlin but its body says "for services written in Scala";
  `get-started/coding-agents.md` still says fourteen skills (DG-18 follows it).
- **Code cards.** `src/cards/codecard.py` writes a card of code or of short prose panels from a spec,
  for a beat that reads code and has no screen capture; `takes/assemble.py` builds one from a
  `{"code": {...}}` entry in an episode's `visuals.json`. X2 uses ten (`takes/X2/visuals.json`), with
  code copied from the template (`ankka.g8`) and `concepts/effects.md` at `v0.19.0`. They stand in
  for SC-03 and the editor captures the script names; a real capture in `screen/bNN.*` replaces one.
- X2 was read against `concepts/effects.md` at `v0.19.0`: every spoken claim is on the page.

## The move to 0.20.0 (2026-12-02)

Every current mention of 0.19.0 in scripts, plan, README, cards and `visuals/src/demo/` now says
0.20.0. 0.20.0 carries the fix that drops the three `SLF4J:` lines `sbt new` printed under
`ankka init`, so Q2's `steps.sh` no longer filters them. Checked with the Homebrew 0.20.0 binary:
`ankka init orders` writes nothing to stderr and the template pins `ankkaVersion = "0.20.0"`.

- Not done: no script was re-read against the 0.20.0 docs. What changed between the tags is feature
  069 (a merge policy), the `init` fix and dependency updates.
- AN-05's render still shows the older version, as before.

