# P1: Evidence you can trace: what a lab cloud needs before it runs an experiment

Tier: patterns. Length: 25:00. Pairs with `docs/concepts/agents.md`, `docs/concepts/designing-agents.md`
and `docs/build/workflows.md`; on the experiment proposals service's site, `concepts/motivation.md`,
`concepts/evidence.md`, `concepts/stages.md` and `reference/limitations.md`. Names next: X9. Names
why: X2, X10.
Takeaway: a model's answer is a proposal. It becomes evidence after a rule has checked it and a
second, independent model call has checked it; every attempt is kept; a named person decides what
the checks cannot; and what every stage read and produced is a read of the journal.
Starts from: the service at its pinned tag in the replay tier, the journal restored by the reset
script to the state before the reference run (a second restored state holds a design that has waited
three days for approval), the Bench interface signed in with the shared token, the demonstration
reviewers configured.
Visuals: CD-01, CD-02, CD-04, DG-25, DG-21, DG-22, AN-10, SC-27, SC-28, SC-29, SC-30.

**Draft status (2026-11-16).** The voice is a first draft, written before any rough take. No screen
beat can be recorded yet. Each is marked with what it waits for:

| Mark | Waits for |
|---|---|
| `003` | the service's `specs/003-mammalian-bench` implemented and merged: the interface as Bench, in Mammalian's look, on ankka 0.20.0, with Dr. Samuel Ivić in the reviewer list |
| `DG` | the diagram drawn (DG-25, DG-21, DG-22 are in `visuals/inventory.md`, none drawn) |
| `AN` | AN-10 animated |
| `CHAT` | the chat model's reply to the reference request, recorded whole with its model and date |
| `RESET` | the reset script and its two restored states |
| `TAG` | the service's tag pinned; code beats are cut from that tag |

Every sentence about the service was checked against its docs on the `002-chat-canvas-interface`
branch; none was checked against a running 0.20.0 service, because there is not one yet. Sentences
that describe what the interface shows are the likeliest to change at the take.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 (0:00) | **pending `003`** SC-27: the Bench interface, the request typed: "Can you make foie gras?" | One sentence arrives at a company that sells laboratory time. |
| 2 | **pending `003`** SC-27: the approved design; one claim clicked; the passage in the source paper, the quotation marked | Some time later there is an approved experimental design. Every claim in it opens the sentence it rests on. |
| 3 | **pending `CHAT`** SC-27: the same request in a chat model, its paragraph whole, model and date in the corner | The same question, asked of a chat model. A confident paragraph and no source. Which would you commit three weeks of a laboratory to? |
| 4 | CD-01 | |
| 5 | **pending `003`** a frame of Bench's rail and the request list | Who is asking. Mammalian Biotech sells laboratory capacity, as Bench. Bench time is the scarce thing. |
| 6 | **pending `DG`** DG-22: five rows, none lit | Five things had to be true before any bench time is committed. Each is a requirement, and each has a place on ankka. |
| 7 | **pending `DG`** DG-25: the whole investigation, dim | The application: request to approved design. It is built; this is how it is shaped, not how to type it. |
| 8 (3:00) | CD-02 "A rule checks first"; **pending `DG`** DG-22, row 1 lit | A wrong experiment costs weeks of metered bench time. So a model proposes, and a rule checks before anything is recorded. |
| 9 | **pending `DG`** DG-21: fetch, hash, parse, extract with quotations | A source is parsed once into sections with stable offsets. The model is asked for quotations, not offsets. |
| 10 | **pending `003`** SC-28: a finding quarantined; the quotation not found; the trace with one model call | A quotation that is not in the paper. The record is quarantined with the defect. No second model call. |
| 11 | **pending `TAG`** the gate: a few lines from the `rules` package | The gate is a function. It takes the proposal and the stored section and returns a result. |
| 12 | **pending `DG`** DG-25: the gates lit, amber | On ankka a handler returns a description of what should happen. The thing the gate checks is a value, not something already done. |
| 13 (7:00) | CD-02 "Two checks, two kinds"; **pending `DG`** DG-22, row 2 lit | The customer is billed on the strength of the evidence. So verification is independent of extraction. |
| 14 | **pending `DG`** DG-21: the five checks, amber | A second model call, with its own prompt, reads the record beside the passage. A label and five checks. |
| 15 | **pending `003`** SC-29: label `entailed`, negation failed, the record rejected | The label says entailed. The negation check failed. The record is rejected. |
| 16 | **pending `003`** SC-29: the record's attempts, one above the other | A retryable defect extracts again from the source. It never edits the failed attempt. Every attempt is kept. |
| 17 | **pending `DG`** DG-25: the agent boxes lit | An agent handler builds a prompt and decodes a typed reply. It decides nothing. |
| 18 (11:00) | CD-02 "Insufficient is an answer"; **pending `DG`** DG-22, row 3 lit | Saying yes to everything burns capacity. So insufficient evidence is an answer. |
| 19 | **pending `003`** the question's card: the search, the coverage gap, two supplemental rounds | A search that finds nothing eligible opens a coverage gap. A gap is not evidence of absence. Two more rounds, then it stops. |
| 20 | **pending `003`** an assessment card: "direct" rewritten to "indirect", the rule named | The model proposed "direct". The finding is in human cells; the question is about ducks. A rule rewrote it, and recorded that it did. |
| 21 | **pending `003`** the sufficiency card and the candidates card | The judgement names the gap. The candidates are the experiments that close it. That is what Bench sells. |
| 22 (14:00) | CD-02 "A person decides"; **pending `DG`** DG-22, row 4 lit | A named scientist is accountable for what runs in a laboratory. So a person decides, and the workflow waits. |
| 23 | **pending `003`** SC-30: the three decision cards in turn, "Dr. Samuel Ivić" chosen | Three decisions: what the request means, which approach, whether the design is approved. |
| 24 | **pending `003`, `RESET`** SC-30: `GET /api/v1/workflows/{kind}/{id}` returning `Paused`; the journey paused three days | This workflow has been paused for three days. That is the design. |
| 25 | **pending `TAG`** the pause: one effect in the investigation workflow | One effect. No timer behind it. |
| 26 | **pending `003`** SC-30: the card and a terminal sending the same command; then `409` for a version not under review | The card and the API send the same command. The entity checks both. |
| 27 | **pending `003`** the review queue: a record beside its passage | Records the checks cannot settle wait in a queue, beside the passage they cite. |
| 28 (18:00) | CD-02 "Lineage is a read"; **pending `DG`** DG-22, row 5 lit | A paper is retracted after a design is approved. So lineage has to be a read, not a feature. |
| 29 | **pending `003`** SC-30: `GET /api/v1/runs/{id}` | What every stage read, which prompt and model, what it produced, which checks ran. |
| 30 | **pending `003`** a source's status changed to retracted | One source changes. |
| 31 | **pending `AN`** AN-10: dependents flagged one by one; the approved version stays | Everything built on it is flagged for review. The approved version is not rewritten. |
| 32 | **pending `DG`** DG-25, complete | Every record is an event sourced entity. Provenance is the journal you already have. A consumer starts the walk. Nothing polls. |
| 33 (22:00) | CD-02 "How it is tested"; a terminal: the living features running with no key | Everything you saw answered from recorded replies. |
| 34 | **pending `TAG`** `evals/cassettes/`, one directory per prompt version; a missing cassette's error | Every model call is keyed. A missing reply fails loudly. Replay passing and live failing is drift. |
| 35 | the service's limitations page, scrolled once | What it does not do. |
| 36 | **pending `DG`** DG-22, all five lit, three new rows greyed below | What Bench needs next. |
| 37 | CD-04: X9, X2 | Next, the agent model underneath. Why a gate can be a pure function is the effects explainer. |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 2,900 words, 24 minutes at the reading
pace in `plan/production.md`. Talk around it where the take needs it; the transcript of what was
actually said replaces this.

**1** [the Bench interface; the request typed]
One sentence arrives at a company that sells laboratory time. Can you make foie gras?

**2** [the approved design; one claim clicked through to its passage]
Some time later there is an approved experimental design. It has twelve sections and a scientist's name on the approval. Pick any claim in it. It opens the paper it came from, at the sentence it rests on, with the quotation marked.

**3** [the same request in a chat model, the paragraph whole]
This is the same question asked of a chat model. A confident paragraph. No source. One of these two answers is about to occupy a laboratory for three weeks. This episode is about what it takes to be the first one.

**4** [title card]

**5** [Bench's rail and the request list]
Who is asking. Mammalian Biotech sells laboratory capacity. The offering is called Bench. An organisation with a biological question and no laboratory sends the question, and Mammalian's laboratories do the work. Bench time is the scarce thing. It is metered, it is billed, and an experiment holds it for weeks. This request came to Pure Culture, Mammalian's cultivated-meat programme, from a restaurant group.

**6** [DG-22: five rows, none lit]
Before any bench time is committed to a request, five things had to be true. A wrong experiment is expensive, so something checks the model before its answer is recorded. The customer pays on the strength of the evidence, so the evidence is checked twice, by two different kinds of check. Capacity is finite, so the system can say there is not enough evidence. A scientist is accountable, so a person decides and is named. And science changes, so when a source changes, everything built on it is found. Five constraints, five requirements. Each has a place on ankka where it lives, and this episode takes them in order.

**7** [DG-25: the whole investigation, dim]
This is the application. A request becomes facets, the things it must mean. Facets become scientific questions. Questions become searches, searches find sources, sources yield findings and claims, and those are assessed. Then candidate approaches, then a design, then an approval. It is built, it is public, and its own site carries the architecture. This is not a build video. It is the five places where the method stops being heroic.

**8** [section card; DG-22, row 1 lit]
The first constraint. A wrong experiment costs weeks of metered bench time. So a model proposes, and a rule checks, before anything is recorded.

**9** [DG-21: fetch, hash, parse, extract with quotations]
A source is fetched and parsed once, into sections whose text never changes. A new version of the paper is a new version of the source, and the old sections stay. Then a model reads the sections and proposes findings. It is asked for quotations, not for offsets. The service finds each quotation in its section and computes the offsets itself. So a finding is a claim about the paper, and the exact words of the paper it rests on.

**10** [a finding quarantined; the trace with one model call]
Here is what goes wrong without a check. A model writes a quotation that reads like the paper and is not in it. With a check, this happens. The quotation is looked for at the offsets it names. It is not there. The record is quarantined with the defect, and it never becomes evidence. Look at the trace. One model call. The check that caught this was not a second opinion from another model. It was a comparison of two strings.

**11** [the gate: a few lines]
This is the gate. It is a function. It takes the proposal and the stored section, and returns a result. No model, no database call, no clock. You can test it with a string.

**12** [DG-25: the gates lit]
It can be that plain because of how ankka is built. A handler on ankka does not do things. It returns a description of what should happen, and the runtime carries it out. So when the gate runs, the finding has not been written anywhere. It is a value, and a function can refuse a value. A step of a workflow calls the gate, and only a proposal that passes becomes a record.

**13** [section card; DG-22, row 2 lit]
The second constraint. The customer is billed on the strength of the evidence. A quotation that really is in the paper can still be misread. So verification is independent of extraction.

**14** [DG-21: the five checks]
A second model call reads the record beside the passages its quotations resolve to. It has its own prompt, and it did not write the record. It answers with a label, and with five checks, each passed or failed. Negation: "did not increase" recorded as an increase. Scope: a result stated more broadly than the passage supports. Species: "in human cells" dropped. Treatment: the wrong dose or condition. Endpoint: one measurement recorded as another.

**15** [label entailed, negation failed, the record rejected]
Here is one. The verifier's label says entailed. Its negation check says failed. A rule reads both, and a failed check forbids entailed, whatever the label says. Negation is a critical defect. The record is rejected. The model's summary of its own work did not get the last word. The rule over its answers did.

**16** [the record's attempts]
Some defects are retryable. A scope failure is one. The retry does not ask the model to fix its attempt. It extracts again from the source, because an edited mistake is still built on the mistake. There are two retries, and then the record is quarantined. And every attempt is still here, on the record: what was proposed, what failed, and why.

**17** [DG-25: the agent boxes lit]
On ankka each of these model calls is one handler of an agent. The handler builds a prompt and decodes a typed reply. It decides nothing. The deciding is in the rules, and the order is in the workflow. That split is the whole method.

**18** [section card; DG-22, row 3 lit]
The third constraint. Saying yes to everything burns capacity. A laboratory that runs every experiment it is asked for runs out of laboratory. So insufficient evidence is an answer.

**19** [the question's card: the search, the gap, two supplemental rounds]
Each scientific question gets a search plan, and the plan is run against the sources in the store. A retracted paper is not eligible, however well it ranks. When a search finds nothing eligible, the system opens a coverage gap. A gap means we looked and found nothing. It does not mean there is nothing. The gap gets a supplemental search, and a second. Then the budget is spent, and the gap stands.

**20** [an assessment: "direct" rewritten to "indirect"]
Then what was found is assessed against the question. This finding says oleate loading increased lipid in human liver cells. The question is about ducks. The model proposed that the finding supports the question directly. A rule compared the species, rewrote direct to indirect, and recorded that it did.

**21** [the sufficiency card and the candidates card]
So the sufficiency judgement has no direct avian evidence, and it says so. The evidence is insufficient to recommend production. A feasibility experiment is the justified next step. The gap is named, and the package for that question carries it forward. Then the candidates: at least two experimental approaches, compared on eight criteria. No approach may state a probability of success. The candidates are the experiments that would close the gap. For a company that sells bench time, that is not a failure to answer. It is the product.

**22** [section card; DG-22, row 4 lit]
The fourth constraint. A named scientist is accountable for what runs in a laboratory. So a person decides, and the workflow waits for them.

**23** [the three decision cards; "Dr. Samuel Ivić" chosen]
There are three decisions. What the request means: the reviewer confirms the facets. Which experiment: the reviewer chooses an approach, and gives a reason for each one rejected. And whether the design runs: the reviewer approves it, with a rationale. Each decision is recorded under a name.

**24** [the workflow Paused; the journey paused three days]
Between those decisions the investigation runs every stage by itself. At each one, it stops. This workflow has been paused for three days. Nothing is retrying. Nothing has timed out. Nothing is holding a thread or a connection open. It will be paused next week, if that is how long the decision takes. That is the design.

**25** [the pause: one effect]
In the workflow, it is one effect: pause. The workflow's state is in the journal, so the service can restart, or be redeployed, and the workflow is still paused at the same step.

**26** [the card and a terminal sending the same command; a 409]
It resumes on a command. The reviewer's card sends that command, and so does the API, and the same entity checks both. Ask it to approve a version that is not under review, and it refuses, whoever asks and however they ask. The rule is in one place.

**27** [the review queue]
One more place a person is needed. A record that verification cannot settle, an ambiguous label or thin support, is neither accepted nor thrown away. It waits in a queue, beside the passage it cites.

**28** [section card; DG-22, row 5 lit]
The fifth constraint. A paper is retracted after a design is approved. Somebody has to find out what rested on it. So lineage has to be a read, and not a feature somebody remembers to build.

**29** [GET /api/v1/runs/{id}]
This is one read. Every stage of the run: what it read, which prompt version and which model, what it produced, and which checks ran. Nothing here was assembled for an audit. It was written as the work was done.

**30** [a source's status changed to retracted]
Now the retraction. One source changes status.

**31** [AN-10: dependents flagged one by one]
Every record keeps the references it was made from. A walk follows them outward. The findings from that paper. The assessments that used them. The package. The approach. The design. Each is flagged for review. And the approved version of the design is not rewritten. It was approved on what was known then. What changes is that a person is told.

**32** [DG-25, complete]
On ankka this costs very little, and that is the point. Every record is an event sourced entity, so every attempt and every version is already kept. Provenance is a read of the journal, not a second system beside it. A consumer sees the source change and starts the walk. Another sees a record proposed and starts its verification. Nothing polls.

**33** [section card; the living features running with no key]
How it is tested. Everything you saw on screen answered from recorded replies. No model was called in this recording, and no key was configured.

**34** [the cassettes; a missing cassette's error]
Every model call is keyed: the version of its prompt, and a hash of its input. In the replay tier a recorded reply is looked up by that key. If there is none, the call fails and names the file it expected. So a changed prompt or a changed input is a precise failure, not a quiet difference. The service's specification is a set of scenarios, and all of them run this way, with no network. The same scenarios also run against the live model. One that passes in replay and fails live is drift. It is not a pass.

**35** [the limitations page]
What it does not do. A source that is only a PDF is kept as an abstract. It runs as one instance. A reviewer is a name from a configured list, not a login, so whoever holds the installation's token can act as any of them. Only the reference request has a full set of recorded replies. The list is on the service's site, and it is longer than this.

**36** [DG-22, five lit; three rows greyed below]
And it is the list of what Bench needs next. Customers who sign in and see only their own requests. A record of the runs themselves, to compare the design with what happened. Capacity scheduled across laboratories. Those are later episodes.

**37** [end card: X9, X2]
Next, the agent model underneath all of this: agents and sessions. Why a gate can be a pure function is in effects are data.

## Cut points (shorts)

- S-46: beats 8 to 10, requirement 1, "the quotation is not in the paper; nothing is recorded; no second model call".
- S-47: beats 13 to 15, requirement 2, "the verifier said entailed; the negation check said no; the record is rejected".
- S-48: beats 18 to 21, requirement 3, "insufficient evidence is an answer, with the gap named".
- S-49: beats 22 and 24, requirement 4, "the workflow has been paused for three days; that is the design".
- S-50: beats 28, 30 and 31, requirement 5, "change one source; watch everything built on it get flagged".
- S-51: beats 33 and 34, "every model call keyed; replay without a key; a pass in replay and a fail live is drift".

## Check at the take

- Beat 2: the design has twelve sections (`concepts/stages.md`); the claim chosen must resolve live.
- Beat 10: the trace shows one model call for the quarantined finding. If the scenario is made with
  `POST /api/v1/faults:inject` (the broken-span mutation), say so in the description.
- Beat 15: a record whose label is `entailed` with a failed negation check must exist in the replay
  tier; the flipped-negation fault may produce a different label. If it does, the voice changes to
  what is on screen.
- Beat 20: the human HepG2 finding and the duck question are the worked example on
  `concepts/motivation.md`; confirm the reference run shows that rewrite on a card.
- Beat 24: "three days" is true only of the restored state. If the reset script cannot age a pause,
  the line is cut and S-49 with it.
- Beat 25: confirm the effect's name at 0.20.0 before it is read aloud.
- Beat 35: every limit named is on the service's limitations page at the pinned tag.
- Beats 5 and 36 say nothing about Mammalian that `brain/projects/bench/overview.md` does not.

## Tangents (for other episodes)

- Judgments, typed questions answered by a System One model: the service uses none. `X9` beat 10.
- Reciprocal rank fusion of lexical and semantic retrieval: a retrieval episode.
- The assistant and its proposals in the interface: seen on screen, never explained here.
- The six named faults (`faults:inject`) as a test of the checks: a testing episode.

## Pinned comment

The service: github.com/thinkmorestupidless/ankka-experiment-proposals at the tag named here (pending).
Its docs: concepts/motivation.md, concepts/evidence.md, concepts/stages.md, reference/limitations.md.
ankka docs: concepts/agents.md, concepts/designing-agents.md, build/workflows.md.
The chat model's reply at 0:20: model and date (pending).
Recorded with ankka 0.20.0. Every model call on screen answers from a recorded reply.
