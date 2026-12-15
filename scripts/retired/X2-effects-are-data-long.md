# X2: Effects are data

Tier: explainer. Length: 5:00. Pairs with `docs/concepts/effects.md`. Seen in: Q2. Names next: X3.
Takeaway: every handler returns a value describing what should happen; the runtime carries it
out. That is why tests need no runtime, why a refusal is a value, and why the runtime is free to
decide how.
Visuals: CD-01, DG-03, AN-01, SC-03, CD-04.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | `addItem` from the orders service, the `effects.persist(...).thenReply(...)` line | This line does nothing. It builds a value. Everything in ankka follows from that. |
| 2 | CD-01 | |
| 3 | DG-03 station one: the handler, the value drawn as a card | Every handler returns an effect: a value that describes what should happen. Building one performs no I/O, reads no state, and calls no model. `persist this event, then reply with this`. |
| 4 | AN-01: the card travels to the runtime, the journal, the reply | The runtime receives the value and carries it out. It writes the events, stores the state, sends the reply, starts the next step. The handler described; the runtime did. |
| 5 | three cards side by side: an entity effect, a workflow step effect, an agent effect | Every component kind has its own vocabulary of effects. An entity persists and replies. A workflow step updates state and transitions. An agent sets a system message, names tools, and replies. All of them are inert values. |
| 6 | SC-03: `ItemEntitySuite`, milliseconds | The first consequence: unit tests need no runtime. The testkit calls the handler, reads the value, applies it to the state with the same function the runtime uses, and checks the result. Milliseconds, no database, and the testkit and the runtime cannot disagree about what an effect means, because they share one function. |
| 7 | the `effects.error("count must be greater than zero")` line; the 400 from Q2 | The second: a refusal is a value, not an exception. The handler returns an error effect with a message and a code; the runtime turns it into a 400 and persists nothing. The caller sees an answer, not a stack trace. |
| 8 | DG-03 with the runtime station amber, the stations behind it fading | The third: the runtime is free to decide how. The same effect is carried out in a JVM, in a sidecar beside a Python process, or for a WebAssembly module, by the same runtime code. The handler never knew. |
| 9 | `query("get-item")` and `ReadOnlyEffect` | And a fourth, small one. A query returns a read-only effect, a type that cannot contain a persist. "A query cannot write" is a compiler guarantee, not a convention. |
| 10 | the operator's `Action` values, briefly, as a code card | The idea does not stop at components. The operator that runs services on Kubernetes works the same way: a pure function renders a list of actions, and one executor is the only thing that touches the cluster. |
| 11 | DG-03 held | What a handler may do before returning: read its own current state, compute, validate. What it may not do: anything the runtime cannot replay. That line is the whole discipline. |
| 12 | CD-04: X3, Q2 | Next, why the wire name is not the method name. To see effects in a running service, episode two of the quickstart series. |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 611 words, five minutes at the reading
pace with the pauses the code needs.

**1** [addItem from the orders service, the effects.persist line]
This line does nothing. It builds a value. Everything in ankka follows from that.

**2** [title card]

**3** [DG-03 station one: the handler, the value drawn as a card]
Every handler returns an effect. An effect is a value that describes what should happen. Building one performs no I/O, reads no state, and calls no model. Read the line as a sentence: persist ItemAdded, then reply Done. When the handler returns, nothing has been written.

**4** [AN-01: the card travels to the runtime, the journal, the reply]
The runtime receives the value and carries it out. It writes the events, stores the state, sends the reply, starts the next step. The handler described. The runtime did.

**5** [three cards side by side: an entity effect, a workflow step effect, an agent effect]
Each component kind has its own vocabulary, because each has different things it can ask for. An entity persists events and replies. A workflow step updates its state and names the next step, or a pause, or the end. An agent sets the instructions, the message and the tools for a model call, and the shape of the reply. All of them are values. None of them does anything.

**6** [ItemEntitySuite, milliseconds]
The first consequence. A component's decisions can be tested with nothing running. A handler is a function from a command and the current state to an effect. A unit test calls it and inspects the effect: which events, which reply, which error. No actor system, no cluster, no database. Milliseconds.

**7** [the effects.error line; the 400 from Q2]
The second. A refusal is a value, not an exception. A command that breaks a rule returns an error effect with a message and a code. Nothing is persisted, and the caller gets a typed failure. An HTTP endpoint that lets it through answers with the matching status, 400 by default, 409 for a conflict, 404 for not found, with no error mapping of its own. A thrown exception is a fault, something the handler did not decide, and the runtime reports it as one. A refusal is a decision. It is never retried and never logged as a failure.

**8** [DG-03 with the runtime station amber, the stations behind it fading]
The third. The runtime is free to decide how. The handler only says what, so the runtime chooses where the entity lives, when events are written, how they are batched, and what happens on a retry. The same component runs unchanged in a unit test, on a laptop, and in a cluster of five instances. It runs unchanged when the handler is a Python process and the runtime is a sidecar, because an effect is data, and data crosses a process boundary as a message.

**9** [query("get-item") and ReadOnlyEffect]
A fourth, small one. A handler declared as a query must return a read-only effect: a reply or an error, nothing that changes state. In Scala the compiler checks it. A query cannot persist, and that is a type, not a convention. The local console relies on it. It will run a component's queries to show you an entity's state, and refuses to run a command.

**10** [replay, as a code card: applyEvent only]
Two more, briefly. Replay is safe. An entity's state is rebuilt by applying its events again, and only applyEvent runs during a replay, so rebuilding state has no side effects. And a handler cannot half-succeed. The runtime applies an effect as a whole: the events are written and the reply is sent, or nothing is written and the caller gets a failure.

**11** [DG-03 held]
What a handler may do before returning: compute whatever it needs from its input and its current state. What it must not do: reach outside. No database call, no HTTP call, no model call. A value that is not repeatable, like the current time, goes into the event, so a replay applies the recorded value instead of computing a new one. That line is the whole discipline.

**12** [end card: X3, Q2]
Next, why the wire name is not the method name. To watch effects in a running service, episode two of the quickstart series.

## Cut points (shorts)
- S-24: beats 3, 4 and 6, "this line does nothing; that is why the tests take milliseconds", 45 s.
- S-25: beat 7, "a refusal is a value, not an exception", 25 s.

## Tangents
- `materialise` shared by the runtime and the testkit: a line in the description with the code's path.
- Consistency and what may lag: `docs/concepts/consistency.md`, a later explainer if wanted.

## Pinned comment
Docs: concepts/effects.md. The orders service's entity: get-started/first-service-scala.md. Recorded with ankka 0.20.0.
