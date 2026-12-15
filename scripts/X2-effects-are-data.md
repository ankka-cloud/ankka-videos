# X2: Effects are data

Tier: explainer. Length: 2:30. Pairs with `docs/concepts/effects.md`. Watched after: Q2. Names next: X3.
Takeaway: the `persist` line you wrote in the first service builds a value and writes nothing; the
runtime carries it out. That is why the entity's tests ran in milliseconds and why the 400 had no
exception behind it.
Visuals: CD-01, code cards (`takes/X2/visuals.json`), DG-03, AN-01, CD-04.

One idea, on the entity the viewer already has from Q2. Cut on 2026-12-01 from a five-minute version
that read the whole concept page (`scripts/retired/X2-effects-are-data-long.md`). What left, and where
it belongs: each component kind's own effects, X4; replay and the journal, X10; the same effect across
a sidecar, X5; a query's read-only effect and "a handler cannot half-succeed", shorts or nothing.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | CD-01 | |
| 2 | code card: `addItem` from the orders service, the `effects.persist(...).thenReply(...)` line | In the first service you read this line. It looks as if it saves an item. It builds a value, and saves nothing. |
| 3 | DG-03 station one: the handler, the value | Every handler returns an effect: a value that describes what should happen. `persist ItemAdded, then reply Done`. When the handler returns, nothing has been written. |
| 4 | AN-01: the value travels to the runtime, the journal, the reply | The runtime receives the value and carries it out: the event to the journal, then the reply. The handler described; the runtime did. |
| 5 | code card: `ItemEntitySuite`, the first test | You have seen what that buys. The entity's tests ran in milliseconds because a test calls the handler and inspects the value, with nothing running. |
| 6 | code card: the `effects.error` line; then the codes and their statuses | And the 400 for a count of zero had no exception behind it. The handler returned an error effect; nothing was persisted; the endpoint answered with the matching status. |
| 7 | card: what a handler may do, and must not | What it asks of you: a handler computes from its input and its current state, and does not reach outside. |
| 8 | CD-04: X3, Q3 | Next, why the wire name is not the method name. |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 250 words: two minutes at the reading
pace, two and a half with the cards.

**1** [title card]

**2** [code card: addItem from the orders service, the effects.persist line]
In the first service, you read this line. It looks as if it saves an item. It doesn't. It builds a value, and nothing is saved.

**3** [DG-03 station one: the handler, the value]
Every handler in ankka returns an effect. An effect is a value that describes what should happen. Read this one as a sentence: persist ItemAdded, then reply Done. Building it performs no I/O. When the handler returns, nothing has been written.

**4** [AN-01: the value travels to the runtime, the journal, the reply]
The runtime receives the value and carries it out. It writes the event to the journal, and then it sends the reply. The handler described. The runtime did.

**5** [code card: ItemEntitySuite, the first test]
You have already seen what that buys you. The entity's tests ran in milliseconds. A handler is a function from a command and the current state to an effect, so a test calls it and inspects the value: which events, which reply. No actor system, no cluster, no database.

**6** [code card: the effects.error line; then the codes and their statuses]
You have seen the other consequence too. A count of zero got a 400, and no exception was thrown. The handler returned an error effect, with a message and a code. Nothing was persisted, and the endpoint answered with the matching status, with no error mapping of its own. A refusal is a decision, so it is a value like any other.

**7** [card: what a handler may do, and must not]
This asks one thing of you. A handler computes whatever it needs from its input and its current state, and it does not reach outside. No database call, no HTTP call, no model call. Components whose job is to coordinate, like an endpoint or a workflow step, call other components through the component client. An entity's handler never does.

**8** [end card: X3, Q3]
Next, why the wire name is not the method name.

## Cut points (shorts)
- S-24: beats 2 to 5, "this line saves nothing; that is why the tests take milliseconds", 45 s.
- S-25: beat 6, "a 400 with no exception behind it", 25 s.

## Tangents
- `materialise` shared by the runtime and the testkit: a line in the description with the code's path.

## Pinned comment
Docs: concepts/effects.md. The orders service's entity: get-started/first-service-scala.md. Recorded with ankka 0.20.0.
