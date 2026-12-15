# X4: The components, and how the runtime hosts them

Tier: explainer. Length: 7:00. Pairs with `docs/concepts/components.md`. Seen in: Q2, Q5.
Names next: X5.
Takeaway: a service is built from a fixed set of component kinds, each answering one question,
each hosted by the runtime in a specific way; choosing is matching the question.
Visuals: CD-01, DG-02, DG-11, CD-04.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | DG-02 complete, half a second, then cleared | Nine kinds of component. Each answers one question. Here they are, in the order you reach for them. |
| 2 | CD-01 | |
| 3 | DG-02: the event sourced entity appears, hosted as a persistent actor in cluster sharding | An event sourced entity answers "what happened to this thing, and what is it now?". Its state is derived from its events. The runtime hosts one per id, as a persistent actor in cluster sharding: one place in the cluster holds it, so commands to it are serialised without a lock. |
| 4 | DG-02: the key value entity | A key value entity answers "what is this thing now?". Its latest value is stored, not its history. Same hosting, a durable-state actor. |
| 5 | DG-02: the view, fed by a dotted projection arrow, writing rows | A view answers "which things match this?". A projection of every change feeds it; it writes one row per source id to a table of its own and answers SQL queries. It lags the entity by a little; that is the price of asking across ids. |
| 6 | DG-02: the consumer | A consumer answers "when this changes, what else should happen?". Same feed as a view, no state: it calls components or publishes to a topic. |
| 7 | DG-02: the workflow | A workflow answers "how does this multi-step process proceed?". Its state and its current step are durable; its events are the step transitions; it pauses, times out, retries and compensates. |
| 8 | DG-02: the timer, the sweeper | A timed action answers "what should happen later?". Timers are rows in the service's database; a cluster singleton sweeps them and calls the handler by its wire name. |
| 9 | DG-02: the agent, the model provider outside | An agent answers "what does a model make of this, with these tools?". A conversation per session, sharded by session id. The explainer on agents has the rest. |
| 10 | DG-02: the HTTP and gRPC endpoints, callers outside | Endpoints answer "how does the outside world reach the service?". Routes, ACLs, server-sent events; or gRPC methods. They call everything else through the component client. |
| 11 | DG-11: the database with its tables | Every durable thing those components have is in one Postgres database that belongs to the service: journal, snapshots, durable state, view rows, projection offsets, timers. An instance holds entities in memory only as a cache. |
| 12 | a text card: the four questions | Choosing is matching the question. Is it one thing with a history? Entity. One thing, now? Key value. Many things, by a query? View. A reaction? Consumer. A process with steps? Workflow. Later? Timer. A model? Agent. |
| 13 | DG-02 held, the component client amber | One more thing. Nothing is found by scanning. Every component is registered in `Main`, and the component client is typed by those registrations, so a call to a handler that does not exist is a compile error. |
| 14 | CD-04: X5, Q5 | Next, how the same components run in Python, TypeScript and Rust. To see an agent choose between these kinds, episode five of the quickstart series. |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 946 words, 7 and a half minutes at the
reading pace in `plan/production.md`. Talk around it where the take needs it; the transcript of
what was actually said replaces this.

**1** [DG-02 complete, half a second, then cleared]
Eight kinds of component. Each one answers a single question. Here they are, in the order you reach for them.

**2** [title card]

**3** [DG-02: the event sourced entity appears, hosted in cluster sharding]
An event sourced entity answers: what happened to this thing, and what is it now. It holds the state of one thing with an id. A cart, an order, an account. Its command handlers decide what happened and persist events, and its state is the fold of those events, rebuilt by replaying them. The journal is the durable record, so the entity carries the full history of how it reached its state. The runtime hosts each id as one actor in cluster sharding. Exactly one instance of the service handles a given id at a time, and commands to it run one after another. That makes an entity a consistency boundary. A rule over one entity's state holds without locks.

**4** [DG-02: the key value entity]
A key value entity answers: what is this thing now. It holds the latest value and nothing else. A command replaces the value, and no history is kept. Same hosting, same one-at-a-time guarantee. Choose it for state whose history nobody needs. Preferences, a configuration, a cached summary.

**5** [DG-02: the view, fed by a dotted projection arrow, writing rows]
A view answers: which things match this. It is a projection of another component's changes. Its handler receives each change from its source, an entity's events, a key value entity's new values, or messages from a topic, and says what that change does to the row for that source id. The runtime stores the rows as JSON in a Postgres table, and you query them with SQL. A view exists to answer what an entity cannot. An entity can only be looked up by its id, and every cart containing product p1 is a question about all of them. The view is updated after the change it reflects, so it is eventually consistent. That is the price of asking across ids.

**6** [DG-02: the consumer]
A consumer answers: when this changes, what else should happen. Same feed as a view, but it keeps no rows. It either acts, by calling other components through the component client, or it publishes a message to a topic. Delivery is at least once, so whatever it does has to tolerate a repeat.

**7** [DG-02: the workflow]
A workflow answers: how does this multi-step process proceed. A transfer between two accounts. A checkout that reserves stock and takes payment. Commands start it and change its state. Steps run one at a time, call other components, and say what happens next. The runtime journals each transition before the next step starts, so a workflow survives a restart mid-flight and resumes where it was. Timeouts, retries and a failover step for compensation are settings you declare.

**8** [DG-02: the timer, the sweeper]
A timed action answers: what should happen later. A component schedules a timer by name, with a delay and the call to make. The runtime stores it in the database and calls the handler when it is due, retrying with backoff until the handler reports success. Timers survive restarts. One instance in the cluster sweeps the table. Use them for deadlines, reminders and expiry.

**9** [DG-02: the agent, the model provider outside]
An agent answers: what does a model make of this, with these tools. Its handler returns an effect naming the instructions, the user's message, the tools the model may call and the guardrails to apply. The runtime runs the loop, calling the model, running tools, feeding their results back, until the model answers. Conversation memory is kept per session, as an event sourced entity, so it survives restarts. Requests to one session are handled one at a time. The explainer on agents has the rest.

**10** [DG-02: the HTTP and gRPC endpoints, callers outside]
Endpoints answer: how does the outside world reach the service. An HTTP endpoint declares routes, turns requests into component calls, and states an access control list saying who may call it. It can also stream server-sent events, which is how an agent's answer reaches a browser token by token. A gRPC endpoint serves a service definition's methods on a port of its own. Both call everything else through the component client.

**11** [DG-11: the database with its tables]
Everything durable those components have is in one Postgres database that belongs to the service. Events go to the journal. A key value entity's value goes to durable state. View rows, projection offsets and timers have tables of their own. A view or a consumer never receives a call from the component that changed. It follows the changes after they are stored, through a projection that records how far it has read. So it sees every change at least once, and some time after it was stored.

**12** [a text card: the questions]
Choosing is matching the question. One thing, with its history: an event sourced entity. One thing, now: a key value entity. Many things, by a query: a view. A reaction: a consumer. Steps that must all complete or be compensated: a workflow. Later: a timer. A model: an agent. Two rules settle most of it. A rule that must always hold lives in one entity, because that is the only place where the check and the change happen together, one command at a time. And reads that are not by id go to a view. Do not keep a list inside an entity to make listing easy. It grows without bound and serialises every change through one entity.

**13** [DG-02 held, the component client amber]
One more thing. Nothing is found by scanning. Every component is registered on the service builder, so the registration is the complete inventory of what the service hosts, and a component that is not registered fails at startup rather than at its first request. Handlers are typed handles declared on the companion, so the compiler checks every call site.

**14** [end card: X5, Q5]
Next, how the same components run in the other languages. To see an agent choose between these kinds, episode five of the quickstart series.

## Cut points (shorts)
- S-28: beats 3 to 6, "entity, key value, view, consumer: four questions", 50 s.
- S-29: beat 12, "choosing a component is matching the question", 30 s.
- S-30: beat 13, "no scanning", 20 s.

## Tangents
- Autonomous agents (handed a task, not a request): their own explainer later.
- Web hosting as a hosting mode: mentioned in Q7; not a component.

## Pinned comment
Docs: concepts/components.md, concepts/designing-services.md. Recorded with ankka 0.20.0.
