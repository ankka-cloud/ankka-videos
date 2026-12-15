# X8: What the runtime is built on

Tier: explainer. Length: 4:00. Pairs with `docs/concepts/architecture.md` (the runtime, "A service is
one cluster") and `README.md`. Seen in: D1. Names next: X9.
Takeaway: ankka is built in Scala 3 on Apache Pekko, Apache 2.0 from top to bottom; each component
you write is hosted as an actor or a projection you never see, and no licence says who may run it.
Visuals: CD-01, DG-12, CD-04.

Rewritten 2026-11-16 for ankka 0.16.3. The earlier script, "Why Pekko, not Akka", paired with
`reference/akka-divergences.md`, which the docs no longer have; no public page mentions Akka. This
one says only what `concepts/architecture.md` and the README say. It is a first draft: no rough take
has been made of it, and DG-12 as drawn (a licence timeline) no longer fits and is redrawn.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | an entity class from Q2, its handlers | You wrote a class with handlers. Here is what runs it. |
| 2 | CD-01 | |
| 3 | DG-12: the stack: your components, the ankka runtime, Apache Pekko, Postgres; "Apache 2.0" down the side | ankka is built in Scala 3 on Apache Pekko. Apache 2.0 from top to bottom. No licence condition on who runs the platform or what they run on it. |
| 4 | DG-12: entities, workflows and agents lit, each over an actor | An event sourced entity is a persistent actor in cluster sharding, one per entity id. A key value entity is a durable-state actor. A workflow is a persistent actor whose events are its step transitions. An agent is an actor per session id. |
| 5 | DG-12: views, consumers, timed actions, endpoints lit | A view and a consumer are projections of a source's changes. A timed action is a row in a table, swept by one instance. An HTTP endpoint is a route tree served by Pekko HTTP. |
| 6 | DG-12: the component client between the boxes | You never see an actor. Components call each other through the component client, which routes a call to wherever the target lives in the cluster. |
| 7 | DG-12: three instances, one cluster | A service is one or more instances, and they form one Pekko cluster. Each id lives on one instance at a time. Lose an instance and its entities move, rebuilt from the database. |
| 8 | a text card: virtual threads | Endpoints, workflow steps, consumers, timed actions and agent loops run on Java virtual threads. Waiting for a reply is ordinary sequential code. |
| 9 | the limitations page, briefly | What ankka does not do is a page, and the series promises nothing past it. |
| 10 | CD-04: X9, D1 | Next, agents and sessions. The five-minute demo shows all of this running. |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 420 words, 3 and a half minutes at the
reading pace in `plan/production.md`. Talk around it where the take needs it; the transcript of
what was actually said replaces this.

**1** [an entity class from Q2, its handlers]
You wrote a class with handlers, and a service appeared that keeps its state, survives a restart and scales. Here is what runs it.

**2** [title card]

**3** [DG-12: the stack, "Apache 2.0" down the side]
ankka is built in Scala 3 on Apache Pekko, an actor runtime that has carried production systems for more than a decade. It is Apache 2.0 from top to bottom. There is no licence condition on who runs the platform, or on what they run on it. ankka's own licence is Apache 2.0, matching Pekko's.

**4** [DG-12: entities, workflows and agents, each over an actor]
Each kind of component is hosted as something Pekko already does well. An event sourced entity is a persistent actor in cluster sharding, one for each entity id. A key value entity is a durable-state actor, sharded the same way. A workflow is a persistent actor whose events are its step transitions. An agent is an actor in cluster sharding too, one for each session id, handling one request at a time.

**5** [DG-12: views, consumers, timed actions, endpoints]
The rest are not actors. A view is a projection of a source's changes into a Postgres table. A consumer is a projection of a source's changes too. A timed action is a row in a Postgres table of due calls, swept by one instance in the cluster. An HTTP endpoint is a route tree served by Pekko HTTP, and a gRPC endpoint is served on a port of its own.

**6** [DG-12: the component client between the boxes]
You never see an actor, and you never send a message to one. Components do not call each other directly. They use the component client, which routes a call to wherever the target lives in the cluster. That is the whole surface: a class, its handlers, and a client.

**7** [DG-12: three instances, one cluster]
A service runs as one or more instances, and those instances form one Pekko cluster. Entities are spread across the instances by id, and each id lives on exactly one instance at a time. Work that must happen once per service, sweeping timers and running projections, runs on one instance and moves if that instance goes. Add an instance and you add capacity. Lose one and its entities move to the others, which rebuild their state from the database.

**8** [a text card: virtual threads]
Endpoints, workflow steps, consumers, timed actions and agent loops all run on Java virtual threads. So waiting for a reply is ordinary sequential code, and it costs no platform thread.

**9** [the limitations page, briefly]
What ankka does not do is a page too. Known gaps, not oversights, and the series promises nothing past it.

**10** [end card: X9, D1]
Next, agents and sessions. The five-minute demo shows all of this running.

## Cut points (shorts)
- S-37: beat 3, "Apache 2.0 from top to bottom: no licence says who may run it", 25 s. The LinkedIn one.
- S-38: beats 4 to 6, "every entity is an actor you never see", 40 s.

## Tangents
- How instances find each other, and a rolling update: X7.
- Where each of those actors' state is kept: X10.

## Pinned comment
Docs: concepts/architecture.md, reference/limitations.md. Apache Pekko: https://pekko.apache.org. Recorded with ankka 0.20.0.
