# X1: ankka in two minutes

Tier: explainer. Length: 2:20 (the title says two minutes; the words run about two, the end card takes it past). Pairs with
`docs/index.md`. Names next: D1. Also published whole as a vertical short (S-23).
Takeaway: ankka is built in Scala 3 on Apache Pekko, Apache 2.0 throughout: you write components,
the platform runs them on Kubernetes, in Scala, Java, Kotlin, Python, TypeScript or Rust.
Visuals: CD-01, AN-06 (DG-01, DG-02, DG-09, DG-14 resolving in turn), CD-04.

Written to the word. Every sentence is timed; at about 150 words a minute the voice column is
250 words. Cut words before cutting ideas.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | CD-01, the mark, half a second | ankka. |
| 2 | DG-01 builds: a service, components inside, the runtime under them | ankka is a serverless application platform for agentic AI, on the actor model. It is built in Scala 3 on Apache Pekko, Apache 2.0 throughout, so no licence constrains who runs it. |
| 3 | DG-02: the component kinds appear one by one | You write components. Entities, views, consumers, workflows, timed actions and agents, behind HTTP, gRPC and MCP endpoints. Each handler returns a description of what should happen and performs no I/O. |
| 4 | DG-01: the runtime lights | The runtime does the rest: sharding across instances, persistence to a journal, projections, durable orchestration, timers, the agent loop. Your unit tests need none of it. |
| 5 | DG-20: deterministic and model-driven parts, the two kinds of agent, guardrails and judgments, where the model runs | Deterministic and model-driven parts compose: a workflow step calls an agent, and an agent's tool calls an entity. A request agent answers while its caller waits. An autonomous agent works a task until it is done. Guardrails check what goes in and what comes out, and judgments return typed answers: a choice, a score, a yes or no. The model is a vendor's API, one of your own, or one running in the cluster. |
| 6 | DG-01: the platform region lights: control plane, operator; then DG-19, erasure | Around services, a control plane and an operator deploy them on Kubernetes from one descriptor: a name, an image, a version. The platform provisions the database, Kafka topics, object storage, the hostname and mutual TLS, and reports `Ready` only when it is true. Personal data is encrypted under a key for each person. Erasing someone destroys that key, backups and all. |
| 7 | DG-09: three hosting columns | A service is Scala, Java or Kotlin in a JVM; Python or TypeScript beside a sidecar; or Rust as a WebAssembly module. One journal, seven languages. |
| 8 | DG-14: laptop and cloud, one command | The same service runs on a laptop with `sbt run`, on a kind cluster, and on GKE, with the same CLI. A local console shows every service on your machine and every request as a trace. |
| 9 | terminal: `brew install thinkmorestupidless/tap/ankka`, `ankka init` | Install it with Homebrew. `ankka init` makes a service with tests, a descriptor and the documentation as Claude Code skills. |
| 10 | CD-04: D1, Q1 | The five-minute demo is next. |

## Read-out

The words to say, beat by beat. Screen cues in brackets. 305 words: about 2:00 of speech at the
reading pace, which is what the title promises. Cut words before cutting ideas.

**1** [the mark, half a second]
ankka.

**2** [DG-01 builds: a service, components inside, the runtime under them]
ankka is a serverless application platform for agentic AI, on the actor model. It is built in Scala 3 on Apache Pekko, Apache 2.0 throughout, so no licence says who may run it.

**3** [DG-02: the component kinds appear one by one]
You write components. Entities, views, consumers, workflows, timed actions and agents, behind HTTP, gRPC and MCP endpoints. Every handler returns a description of what should happen. It performs no I/O.

**4** [DG-01: the runtime lights]
The runtime does the rest. Sharding, persistence, replay, projections, timers, the agent loop. Your unit tests need none of it.

**5** [DG-20: deterministic and model-driven parts, the two kinds of agent, guardrails and judgments, where the model runs]
Deterministic and model-driven parts compose: a workflow step calls an agent, and an agent's tool calls an entity. A request agent answers while its caller waits. An autonomous agent works a task until it is done. Guardrails check what goes in and what comes out, and judgments return typed answers: a choice, a score, a yes or no. The model is a vendor's API, one of your own, or one running in the cluster.

**6** [DG-01: the platform region lights: control plane, operator]
Around services, a control plane and an operator deploy them on Kubernetes from an image and a short descriptor. The platform provisions the database, Kafka topics, object storage, the hostname and mutual TLS, and reports Ready only when it is true. Personal data is encrypted under a key for each person. Erasing someone destroys that key, backups and all.

**7** [DG-09: three hosting columns]
Scala, Java and Kotlin run in the runtime's JVM. Python, TypeScript and Go run beside it as a sidecar. Rust is a WebAssembly module loaded into it. Seven languages.

**8** [DG-14: laptop and cloud, one command]
The same service runs on your laptop, on a kind cluster, or on any Kubernetes cluster that has the platform, with one CLI. A local console shows every request on your machine as a trace.

**9** [terminal: brew install thinkmorestupidless/tap/ankka, ankka init]
Install it with Homebrew. ankka init makes a service with tests, a descriptor and the docs as agent skills.

**10** [end card: D1, Q1]
The five-minute demo is next.

## Cut points (shorts)
- S-23: the whole episode, re-framed to 9:16 with each diagram's tall variant.

## Tangents
- Everything. This episode names things; the other nine explain them.

## Pinned comment
```
brew install thinkmorestupidless/tap/ankka
ankka init orders
```
Docs: https://docs.ankka.cloud. Limitations: docs/reference/limitations.md. Recorded with ankka 0.20.0.
