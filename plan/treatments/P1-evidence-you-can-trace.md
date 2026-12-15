# P1: Evidence you can trace: what a lab cloud needs before it runs an experiment

Tier: patterns (`P`). Length: 25:00 edited. Pairs with `concepts/agents.md`,
`concepts/designing-agents.md` and `build/workflows.md` in ankka's docs, and `concepts/motivation.md`
and `concepts/evidence.md` on the experiment proposals service's site. Names next: `X9` for the
agent model underneath, and the next Mammalian episode once it has an id. Names why: `X2` (a gate
is a pure function because the effect is data), `X10` (provenance is a read of the journal).
Recorded against ankka 0.20.0 and the experiment proposals service at the tag the description names.

Takeaway: a model's answer is a proposal. Treat it as evidence only after a deterministic check
and an independent model check, keep every attempt, record what each stage read and produced, and
pause for a named person where the checks cannot settle it. On ankka the shape of that is a
workflow between agents, and the lineage is the journal you already have.

Audience: builders who have a retrieval-augmented system, or are about to, and have been burned
by a confident answer with no source. The clips travel to LinkedIn because each is a claim with a
reason.

## The company

Mammalian Biotech sells laboratory capacity. The offering is Bench: an organisation with a
biological question and no laboratory sends the question, and Mammalian's laboratories do the work.
Bench time is the scarce resource; it is metered and billed, and an experiment occupies it for
weeks. Bench's first customers are Mammalian's own programmes. The reference request came to Pure
Culture, its cultivated-meat programme, from a restaurant group: "Can you make foie gras?"

The company's own account is `brain/projects/bench/overview.md` in the mammalian-biotech
repository. The episode says nothing that page does not.

The episode is organised by what Mammalian needed, not by what the service has. Every one of the
five ideas is first a constraint of selling bench time, then the behaviour that answers it, then
the place on ankka where that behaviour lives.

## The application

Bench's proposal system (the repository is still `ankka-experiment-proposals`): it turns the
request into reviewable requirement facets, scientific questions, reproducible searches, findings
verified against the original text, evidence assessments with claim-relative sufficiency, at least
two candidate experimental approaches, and a typed experimental design that a named scientific
reviewer approves or rejects. It can answer "insufficient evidence".

It is not a build video. The code exists and its docs site carries the architecture. The camera is
on the method and on the five places where the platform makes the method natural rather than
heroic. The search step, which `B1` also has, is one box here.

## The shape of every section

Four moves, in this order, so a viewer learns the rhythm by the second section:

1. **The constraint**, in Mammalian's terms. One sentence, over DG-22 with that line lit.
2. **What goes wrong without it.** One concrete failure, shown or said.
3. **What is seen.** The interface or the API, on the reference request.
4. **The platform sentence.** One, from the list below.

## The five requirements, each with the place it is seen

| # | Mammalian's constraint | Requirement | Seen as | Minutes |
|---|---|---|---|---|
| 1 | A wrong experiment costs weeks of metered bench time. | **A model proposes; a rule checks before anything is recorded.** | the deterministic gate: a finding whose quotation is not in the source at the offsets it names is quarantined without a second model call; the `rules` package is pure Scala a workflow step calls | 4 |
| 2 | The customer is billed on the strength of the evidence. | **Verification is independent of extraction.** | the negation check, shown: the label says "entailed", the check fails, the record is rejected. The other four checks (scope, species, treatment, endpoint) are named on DG-21 and not walked. A retryable defect re-extracts from the source, never edits the attempt; every attempt kept on the record | 4 |
| 3 | Saying yes to everything burns capacity. | **Insufficient evidence is an answer.** | a coverage gap is not evidence of absence; the supplemental search is bounded at two; the sufficiency judgement names the gap and the package carries it; the candidates are the experiments that close it, which is what Bench sells | 3 |
| 4 | A named scientist is accountable for what runs in a laboratory. | **A person decides, and the workflow waits with no timeout.** | Dr. Samuel Ivić's three decisions (facets, approach, design) on their cards, and the queue for records the checks leave in doubt; the workflow `Paused` on `GET /api/v1/workflows/{kind}/{id}`; the design entity refusing approval of a version not under review | 4 |
| 5 | A paper is retracted after a design is approved. | **Lineage is a read, not a feature.** | `GET /api/v1/runs/{id}`: what every stage read, produced and which checks ran; a source changes and the impact walk flags every dependent assessment, package, approach and design without rewriting an approved version; DG-25 built from the dependency view | 4 |

Opening (3 minutes). The request arrives: one sentence, in the Bench interface. Cut to the
finished, approved design, one claim in it clicked through to the exact passage in the source
paper. Then the same request answered by a plain chat model with a confident paragraph and no
source; the voice says which one you would commit three weeks of a laboratory to. Then who is
asking: Mammalian sells bench time, and DG-22 lists the five things that had to be true before any
is committed. The diagram returns at the head of each section with the next line lit.

Closing (3 minutes): how it is tested. Every model call is keyed by its prompt version and its
case; the replay tier answers from recorded replies and fails loudly on a missing one; the living
features run with no key and no network; a scenario that passes in replay and fails live is drift,
not a pass. Then the honest list from the service's own limitations page: abstract-only PDFs, one
instance, a reviewer is a name from a list and not a login. Then what Mammalian needs next, as the
bridge to later episodes: customers who sign in and see only their own requests, the record of the
runs themselves, scheduling capacity across laboratories. End card: `X9`, and the next Mammalian
episode when it exists.

## The platform, said once each

These are the sentences that connect the method to ankka. One each, at the beat where it is seen,
never a tour.

- An agent handler builds a prompt and decodes a typed reply. It decides nothing. (`X9`)
- A gate is a pure function because the effect it checks is a value, not an action already taken. (`X2`)
- A workflow pauses with no timeout and resumes on a command; the reviewer's card and the
  operator's API send the same command, so the same entity checks both.
- Every record is an event sourced entity, so every attempt and every version is already kept.
  Provenance is a read of the journal, not a second system. (`X10`)
- A consumer starts verification when a record is proposed and the impact walk when a source
  changes. Nothing polls.

## Rules specific to this episode

- **Two voices, never mixed.** ankka's voice narrates and follows `ankka-brain/voice.md`,
  including honesty about limits. Mammalian appears only through artefacts: the request, the Bench
  interface, a name on a decision, a frame of its site. Mammalian's own register (controlled
  opacity, nothing explained) is never the narrator's.
- **The company is spoken of as a company.** The episode does not say Mammalian Biotech is
  fictional and does not say it is real. No sentence asserts a fact about it that would only matter
  if it were real: no revenue, no customer names, no locations, no claims of results. The narrator
  says what Mammalian needed and what the system does.
- **Only Bench.** Mammalian's other programmes are not named, except Pure Culture as the source of
  the reference request. Nothing from a programme its own pages mark internal or restricted.
- **The interface is light, the explanation is dark.** Screen captures of Bench are in Mammalian's
  look; every diagram, animation and card stays in the video style (`visuals/style.md`). The
  change of ground tells the viewer which world they are in. DG-22 is in the video style.
- **The replay tier records the episode.** Every model call on screen answers from a cassette, so
  the take is deterministic and needs no key. The voice says so at the closing, not before, so the
  viewer first sees the behaviour and then learns why it could be shown exactly.
- **The chat model's paragraph is a real one.** The unsourced answer in the opening is one
  recorded reply from a named model on a stated date, shown whole. The description says which.
- **The request on screen is the reference case,** which has cassettes. Its text does not change.
- **One claim, one passage, really resolved.** The span resolution on screen is live against the
  parsed source, not a mock. If it does not resolve, that take is the one to keep.
- **Nothing past the service's limitations page.** No graph store, no PDF parsing, no login; the
  closing names them.
- **Diagrams, not scrolling code.** DG-25 (the investigation, the service's own diagram redrawn in
  the grammar) builds across the episode; code appears only for the gate (a few lines) and the
  pause (one effect).

## Before this can be recorded

1. Done 2026-10-30: the reference case and the service may appear publicly.
2. The rebrand: `specs/003-mammalian-bench/spec.md` in the service's repository, implemented and
   merged, so every screen capture is of Bench. SC-27 to SC-30 cannot be captured before it.
3. Pin the tag of the service the recording uses; its description names it beside the ankka version.
4. DG-25, DG-21 and DG-22, SC-27 to SC-30 (see `visuals/inventory.md`); AN-10, the impact walk
   flagging dependents one by one.
5. A reset script that restores the journal to the state before the reference run, so the pause
   and the impact walk can be recorded more than once. The restored state includes a design that
   has been waiting at the reviewer's pause for three days, for S-49.
6. The chat model's reply for the opening, recorded with its model and date.

## Cut points (shorts)

- S-46: requirement 1, "the quotation is not in the paper; nothing is recorded; no second model call".
- S-47: requirement 2, "the verifier said entailed; the negation check said no; the record is rejected".
- S-48: requirement 3, "insufficient evidence is an answer, with the gap named".
- S-49: requirement 4, "the workflow has been paused for three days; that is the design".
- S-50: requirement 5, "change one source; watch everything built on it get flagged".
- S-51: closing, "every model call keyed; replay without a key; a pass in replay and a fail live is drift".

Each short opens on its constraint, not on the mechanism: a short is the four moves in forty
seconds.

## Later Mammalian episodes (candidates, not yet ids)

Each is one of Bench's next requirements, taken from the service's limitations page. None is
checked against ankka's docs yet; each needs that before it gets a treatment.

- Customers sign in and see only their own requests; a reviewer is a person, not a name from a list.
- The runs themselves: an experiment scheduled, run and observed, and the design compared with
  what happened.
- Bench capacity across laboratories: scheduling, and what runs where.
- Metering: bench time as a read of what was run.
- The evidence as a graph.

## Tangents (for other episodes)

- Judgments, typed questions answered by a System One model: the service deliberately uses none
  (its verification is a text model with its own prompt, checked by rules); `X9` beat 10 names
  them; a `P` episode on guardrails could compare the two.
- Reciprocal rank fusion of lexical and semantic retrieval: a retrieval episode, not this one.
- The thin endpoint: the API and the reviewer's cards sending the same commands. `X4` territory.
