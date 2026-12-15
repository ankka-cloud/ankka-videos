# X5: One journal, seven languages

Tier: explainer. Length: 6:00. Pairs with `docs/concepts/polyglot.md`. Seen in: L1 to L5.
Names next: X6.
Takeaway: whatever the language, the runtime owns everything durable and distributed; a service
is hosted in its own JVM, as a process beside a sidecar, or as a WebAssembly module loaded into
the runtime, and the division of work is the same in all three.
Visuals: CD-01, DG-09, AN-07, CD-04.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | DG-09: three columns, one journal below | Three ways to host a service. One journal under all of them. |
| 2 | CD-01 | |
| 3 | DG-09 column one: embedded | Scala, Java and Kotlin run in the runtime's own JVM. The Java and Kotlin SDKs are facades over the Scala libraries. One container, the runtime and your code together. |
| 4 | DG-09 column two: process beside the sidecar, the protocol line between | Python and TypeScript run as a process. The platform puts the runtime beside it in a second container, the sidecar, and the two talk over a protocol on gRPC. Your image holds only your process. |
| 5 | AN-07: a command crosses to the process, the effect comes back, the runtime writes | A command arrives at the sidecar. It asks your process what to do. Your handler returns an effect, as a message. The sidecar carries it out: writes the journal, replies. The process decided; the runtime did everything durable. |
| 6 | DG-09 column two, the sidecar's ports amber | The sidecar carries the service's outward face: the HTTP and management ports, the readiness probe, the database credential, the cluster membership. Your process has no ports and no probe. Scaling, restarting, exposing and pausing behave exactly as for a Scala service. The descriptor's variables are split by name: model keys and database settings go to the sidecar, so your process never sees them. |
| 7 | DG-09 column three: the module inside the runtime | Rust is built to a WebAssembly module, and the runtime loads it into its own process. Same division, same messages, carried across the module's memory instead of a socket. Deployed, it is one container: the platform copies your module out of your image and runs its own runtime with it loaded. |
| 8 | DG-09 column three, the boundary amber | A module reaches nothing but the runtime. No network, no file system, no clock of its own. What it needs, the runtime lends it. |
| 9 | the descriptor fields: `hosting: embedded | process | wasm`, `protocol` | The descriptor says which: `hosting`, and for a process or a module, the `protocol` version the SDK speaks. The platform adds the sidecar or the runtime at the version that matches itself. |
| 10 | DG-09, the journal amber | What this buys. The journal, the sharding, the projections, the timers, the agent loop and the console are built once, in the runtime, and every language gets the same ones. An SDK is compatible when it passes one conformance suite; that suite is the definition. |
| 11 | a text card of what is not the same | What differs is what the docs say differs: a Python or TypeScript route reads its body whole; a module's objects are bounded in size. The limitations page lists these. |
| 12 | CD-04: X6, L1 | Next, how the control plane and the operator keep a deployment honest. To write the Python version of the first service, the language episodes start with L1. |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 770 words, six minutes at the reading
pace in `plan/production.md`. Every fact is a sentence on `docs/concepts/polyglot.md` at 0.20.0, and
beat 11's on `docs/reference/limitations.md`. The page counts seven languages, and the spoken words
say seven. Talk around it where the take needs it; the transcript of what
was actually said replaces this.

**1** [DG-09: three columns, one journal below]
Three ways to host a service. One journal under all of them.

**2** [title card]

**3** [DG-09 column one: the JVM]
Scala, Java and Kotlin run in the runtime's own JVM. One container, the runtime and your code in one process. The Java SDK is a layer over the Scala SDK, and the Kotlin SDK a layer over the Java one. When the service starts, the SDK reads every registered class once and hands the runtime the same descriptors a Scala service registers. No sidecar, no protocol, no discovery. A call to a handler is a method call.

**4** [DG-09 column two: the process beside the sidecar, the protocol line between]
Python, TypeScript and Go run as a process. The platform puts the runtime beside it in a second container, the sidecar, and the two speak a protobuf protocol over gRPC on loopback inside one pod. Your code never sees it; the SDK does. Your image holds only your process. The platform adds the sidecar at the version that matches itself.

**5** [AN-07: a command crosses to the process, the effect comes back, the runtime writes]
When the sidecar starts, it asks the process to discover itself: which components it hosts, their handlers and wire names, which are read-only, the routes of its endpoints. It validates all of that and reports every problem at once. Then a command arrives. The sidecar asks the process: handle this command. Your handler answers with an effect, as a message. The sidecar writes the journal and sends the reply. The process decided. The runtime did everything durable. And because the process holds no durable state, it can be restarted, redeployed or crash without losing anything.

**6** [DG-09 column two, the sidecar's ports amber]
The sidecar carries the service's outward face. Its HTTP and management ports, the readiness probe, the database credential, the cluster membership. Your container has no ports, no probe, and small fixed resources. So scaling, restarting, exposing and pausing behave exactly as for a Scala service. The descriptor's environment is split by name. Anything starting ANTHROPIC, OPENAI, ANKKA_MODEL or ANKKA_DB goes to the sidecar, everything else to your process. A model key is supplied in the descriptor as usual, and your process never sees it, or the database.

**7** [DG-09 column three: the module inside the runtime]
Rust is built to a WebAssembly module, and the runtime loads it into its own process. The division of work is the same: the module decides, the runtime does everything durable and distributed. The conversation is the same too, the same messages, carried across the module's memory through the functions it exports and the ones the runtime lends it, instead of over gRPC. Deployed, it is one container. The platform runs your image once, as an init container that copies the module into a shared volume, then runs its own runtime image with the module loaded.

**8** [DG-09 column three, the boundary amber]
A module reaches nothing but the runtime. No network, no file system, no clock of its own. It calls other components, sets timers and asks for the time through the runtime. It reads its configuration through a config call that answers the descriptor's variables and withholds the platform's own: the model key, the database credentials. What it saves is the round trip to a process and the second container. What it costs is that a running call cannot be interrupted, a route cannot stream, and a deployed module cannot be debugged the way a process can.

**9** [the descriptor fields: hosting process or wasm, protocol]
The descriptor says which. hosting process or hosting wasm, and the protocol version the SDK speaks. The protocol is versioned major dot minor, and the platform accepts a declaration with the same major and a minor no higher than its own. A Scala, Java or Kotlin descriptor names no hosting at all.

**10** [DG-09, the journal amber]
What this buys. Sharding, the journal, projections, timers, the workflow engine, the agent loop, HTTP, cluster formation and observability. Built once, in the runtime, and every language gets the same ones. And stored data does not record which language wrote it. Every SDK's default encoding produces the JSON the Scala SDK does, so a cart written by a Scala service can be read by a Go one on the same database, and the reverse. Field names are the contract. A language is compatible when it passes one conformance suite, one case per behaviour. That suite is the definition, and the platform needs no change to host a language that passes it.

**11** [a text card of what is not the same]
What differs is what the limitations page says differs. A Python, TypeScript or Go route reads its body whole. Only a Scala, Java or Kotlin service calls another service's gRPC endpoint. A module cannot stream, and its objects are at most four million bytes. Seven languages, one journal, and one honest list.

**12** [end card: X6, L1]
Next, how the control plane and the operator keep a deployment honest. To write the first service in Python, the language episodes start with L1.

## Cut points (shorts)
- S-31: beats 4 and 5, "your image holds only your process; the runtime is the sidecar", 40 s.
- S-32: beats 7 and 8, "Rust as a WebAssembly module: no network, no clock, only the runtime", 35 s.

## Tangents
- The protocol's version and the conformance suite: `reference/sidecar-protocol.md`, `reference/wasm-abi.md`.

## Pinned comment
Docs: concepts/polyglot.md. Recorded with ankka 0.20.0.
