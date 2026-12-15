# L2: Your first service in TypeScript

Tier: language variant of Q2. Length: 7:00. Pairs with
`docs/get-started/first-service-typescript.md`. Names next: L3. Names why: X5.
Takeaway: a TypeScript service runs from source on Node.js 22.22 or later with no build step, as
a process beside the sidecar.
Starts from: the CLI; Node.js 24; Docker; the ankka repository checked out; `~/demo` empty.
Visuals: CD-01, SC-18, DG-06 (TypeScript labels), DG-09, CD-02, CD-04.

Shorter than L1: the sidecar was explained there. Say once that the hosting is identical and
move on to what is TypeScript-shaped.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | SC-18: `node main.ts` starting, then a `curl` returning the cart | TypeScript, run from source, no build step. Seven minutes. |
| 2 | CD-01 | |
| 3 | CD-02 "Create the project"; SC-18: `npm init -y`, `npm pkg set type=module`, `npm install ankka@0.20.0`, the dev dependencies | An ES module project. The `ankka` package from npm at the platform's version; testcontainers for the integration testkit. |
| 4 | CD-02 "An entity"; SC-18: the entity with its command declared under `"add-item"` and the typed effect | The entity. The wire name declared beside the handler, the effect typed by state, event and reply. |
| 5 | SC-18: the endpoint | The route, calling through the component client. |
| 6 | CD-02 "Run it"; SC-18: `docker compose --profile polyglot up -d` in the ankka repository, `node main.ts` | Postgres and the sidecar as in the Python episode; then your process, on 9010, with Node's type stripping: no compiler, no bundler. |
| 7 | SC-18: the two `curl` calls | Write and read on 9000. |
| 8 | CD-02 "Test it"; SC-18: `node --test` | Node's own test runner; the testkits do not depend on it, so vitest works the same. Entity tests in milliseconds, round-tripping through your codecs. |
| 9 | SC-18: the integration test with testcontainers | The integration testkit starts Postgres and the sidecar image in containers. |
| 10 | SC-18: `ankka local console`, the service listed | The console lists it like any other. |
| 11 | DG-09 column two, briefly | Deployed, two containers: your process and the sidecar, `hosting: process` in the descriptor. |
| 12 | CD-04: L3, X5 | Next, Rust, which is hosted the third way. The why is "One journal, seven languages". |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 510 words, 3 and a half minutes at the
reading pace in `plan/production.md`, inside the episode's 7:00 once the held steps are
time-lapsed. Talk around it where the take needs it; the transcript of what was actually said
replaces this.

**1** [SC-18: node main.ts starting, then a curl returning the cart]
The cart in TypeScript. Node runs the source file as it is. Nothing is compiled before it runs. Seven minutes.

**2** [title card]

**3** [CD-02 "Create the project"; npm init -y, npm pkg set type=module, npm install ankka at 0.20.0, the dev dependencies, tsconfig.json]
An ES module project. The ankka package from npm, at the version of the platform you will deploy to. TypeScript, the Node types and testcontainers as development dependencies. TypeScript is here for the editor and the type checker; Node runs the .ts files directly, so there is no build step. Two settings in tsconfig matter. erasableSyntaxOnly refuses the syntax Node cannot run, such as enums and decorators. allowImportingTsExtensions lets you write the .ts extension in an import, which Node requires. As with Python, ankka init with language typescript gives you a complete project. This follows the page, one file at a time.

**4** [CD-02 "An entity"; cart.ts, the handlers table with add-item and its shapes]
The entity. A shape is declared once: s.record describes the JSON, and Infer gives you the TypeScript type. The events are a sum type with a type field, which is also what the journal holds, so the value in a handler is the JSON in the journal. The handlers sit in a table. Each names its wire name, add-item, the shape of its body and the shape of its reply. The handler returns an effect, persist then reply, and performs no I/O. A query must return a read-only effect, or the file does not compile.

**5** [SC-18: api.ts, the routes table]
The endpoint. A prefix, a routes table, and each route names its template, its body and reply shapes, and the function that runs it. The cart id is typed from the template. The call goes through the component client to the entity's handler. One difference from Python: the access rule is required. An endpoint without one does not compile, because an access rule nobody chose is not a default worth having. allowAll is fine on your machine.

**6** [CD-02 "Run it"; main.ts; docker compose --profile polyglot up -d in the ankka repository, node main.ts] [hold: the edit time-lapses this]
main.ts registers both components and listens on 9010. Postgres and the sidecar from the ankka repository's compose file, as in the Python episode. Then node main.ts. Your process, from source, with the sidecar beside it.

**7** [SC-18: the two curl calls]
Write and read, on 9000, the sidecar's port. Stop both, start both, and the cart is still there. Same journal, same records as a Scala service.

**8** [CD-02 "Test it"; cart.test.ts, node --test]
Node's own test runner, with no configuration. The testkits do not depend on it, so vitest works the same way. Two tests: adding an item persists one event, and a refused command persists nothing. Milliseconds, with no sidecar, and the values still round-trip through your codecs, so a shape the codec cannot express fails here.

**9** [SC-18: the integration test with testcontainers] [hold: the edit time-lapses this]
The integration testkit starts Postgres and the sidecar image in containers. Add an item, replace the sidecar on the same database, read it back. Durable, not cached.

**10** [SC-18: ankka local console, the service listed]
The console lists the sidecar like any other local service: its components, a form per route, the trace of each request.

**11** [DG-09 column two, briefly]
Deployed, it is two containers. Your process and the sidecar, with hosting process in the descriptor. The image holds only your process. A slim Node 24 image with node main.ts as its command is enough.

**12** [end card: L3, X5]
Next, Rust, which is hosted a third way. The why is One journal, seven languages.

## Cut points (shorts)
- S-19: beats 6 and 8, "run from source, test with `node --test`, no build step", 30 s.

## Tangents
- Connect and packing for the TypeScript SDK: not for this series.

## Pinned comment
```
mkdir cart && cd cart && npm init -y && npm pkg set type=module
npm install ankka@0.20.0
npm install -D typescript @types/node testcontainers @testcontainers/postgresql
docker compose --profile polyglot up -d        # in the ankka repository
node main.ts                                    # your process, on 9010
curl -X POST localhost:9000/carts/c1/items -H 'content-type: application/json' -d '{"productId":"p1","name":"Pen","quantity":2}'
curl localhost:9000/carts/c1
node --test
ankka local console
```
Recorded with ankka 0.20.0. Needs Node.js 22.22 or later; 24 recommended.
