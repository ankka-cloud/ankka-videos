# L1: Your first service in Python

Tier: language variant of Q2. Length: 8:00. Pairs with `docs/get-started/first-service-python.md`.
Names next: L2. Names why: X5.
Takeaway: the same components in Python, as a process beside the sidecar; your code decides, the
runtime does everything durable.
Starts from: the CLI installed; `uv` and Python 3.12; Docker; the ankka repository checked out
(its compose file starts Postgres and the sidecar); `~/demo` empty.
Visuals: CD-01, SC-17, DG-06 (Python labels), DG-09, AN-07, CD-02, CD-04.

The docs page builds a `cart` by hand with `uv init`, not from `ankka init`; follow the page. Say
once that `ankka init --language python` also exists.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | SC-17: the console's trace of `POST /{cartId}/items` showing the endpoint, the entity, and the hop to the process | The same service, in Python. The trace shows the one new thing: a hop from the runtime to your process. Eight minutes. |
| 2 | CD-01 | |
| 3 | CD-02 "Create the project"; SC-17: `uv init cart`, `uv add "ankka[testkit]==0.20.0"`, `uv add --dev pytest pytest-asyncio` | A project with `uv`. The `ankka` package from PyPI, pinned to the platform version you will deploy to; the testkit extra brings the integration testkit's dependencies. |
| 4 | CD-02 "An entity"; SC-17: the entity class with `@command("add-item")` and `self.effects.persist(...).then_reply(...)` | The entity. A decorator declares the wire name; the handler returns an effect. Same words as Scala, Python's shape. |
| 5 | SC-17: the endpoint, `@post("/{cartId}/items")` | The endpoint, a route calling the entity through the component client. |
| 6 | CD-02 "Run it"; SC-17: `docker compose --profile polyglot up -d` in the ankka repository; `uv run python main.py` | Postgres and the sidecar from the ankka repository's compose file, then your process, on 9010. The sidecar listens on 9000 and talks to your process. |
| 7 | DG-09 column two; AN-07 | Your process decided; the sidecar wrote the journal and replied. Everything durable and distributed is the runtime's; your image will hold only your process. |
| 8 | SC-17: the two `curl` calls | Write and read, on 9000, the sidecar's port. |
| 9 | CD-02 "Test it"; SC-17: `uv run pytest -q`, the fast suite | The entity tests run without the sidecar, in milliseconds, and still round-trip through your codecs, so a type the codec cannot encode fails here, not on first deploy. |
| 10 | SC-17: the integration test starting Postgres and the sidecar in containers | The integration testkit starts Postgres and the sidecar image in containers and runs the service end to end. The sidecar image is public, tagged with the platform version. |
| 11 | SC-17: `ankka local console`, the trace | The sidecar is a local ankka service like any other, so the console lists it. |
| 12 | the Python descriptor: `"hosting": "process"`, `"protocol": "..."` | To deploy: the descriptor says `hosting: process` and the protocol version the SDK speaks. The platform adds the sidecar at its own version. The deploy episodes apply unchanged. |
| 13 | CD-04: L2, X5 | Next, the same in TypeScript. Why the runtime is a sidecar and what it owns is "One journal, seven languages". |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 630 words, 4 and a half minutes at the
reading pace in `plan/production.md`, inside the episode's 8:00 once the held steps are
time-lapsed. Talk around it where the take needs it; the transcript of what was actually said
replaces this.

**1** [SC-17: the console's trace of POST /{cartId}/items, the endpoint with the entity call beneath it]
The same cart, in Python. The trace looks like the Scala one, and the difference is where the code ran. Your handler ran in a Python process. Everything else ran in the runtime beside it. Eight minutes.

**2** [title card]

**3** [CD-02 "Create the project"; uv init cart, uv add ankka with the testkit extra at 0.20.0, the dev dependencies]
A project with uv. The ankka package comes from PyPI, pinned to the version of the platform you will deploy to, here 0.20.0. The testkit extra brings what the integration tests need. You could also run ankka init cart with language python and get a complete project, with a compose file, a Dockerfile and tests at both levels. This episode follows the docs page instead and builds it one file at a time, so each part gets explained.

**4** [CD-02 "An entity"; cart.py, the add-item decorator and persist then reply]
The entity. The state is a frozen dataclass, the events are dataclasses, and apply_event folds the events into the state. A decorator declares the wire name, add-item, which is what the platform stores and routes by. Renaming the method changes nothing; renaming the string is a protocol change. The handler returns an effect. It persists an event and replies, or returns an error effect when the quantity is zero. No I/O in here, same as Scala. One thing to watch: the field names are the stored format. productId is written exactly as declared, and a Scala service reading the same journal expects the same name.

**5** [SC-17: api.py, the route for POST /{cartId}/items]
The endpoint. A class with a prefix, a decorator per route, and a path parameter bound by name from the template. Each route calls the entity through the component client and names the reply type. Your process never binds an HTTP port. The sidecar serves the routes you declared and forwards each request. This endpoint sets no access control list, which allows every caller. Fine on your machine, and something to decide before the service is exposed.

**6** [CD-02 "Run it"; main.py; docker compose --profile polyglot up -d in the ankka repository; uv run python main.py] [hold: the edit time-lapses this]
main.py registers the two components and listens. Registration is explicit: a component that is not registered does not exist. Postgres and the sidecar come from the ankka repository's compose file, with the polyglot profile. Then your process. It listens on port 9010, on loopback, where the sidecar finds it.

**7** [DG-09 column two; AN-07]
Two things are running. Your process, and the runtime beside it as a sidecar. The sidecar owns the journal, sharding, projections, timers, HTTP and the agent loop. Your process owns the decisions: given this command and this state, what should happen. They talk over gRPC on loopback, and the SDK hides that. When you deploy, your image holds only your process.

**8** [SC-17: the two curl calls]
Write an item, read the cart. Both on 9000, the sidecar's port. Stop both and start both again, and the cart is still there. The journal lives in Postgres, under the same records a Scala service writes.

**9** [CD-02 "Test it"; uv run pytest -q, the fast suite]
Two unit tests. The testkit runs the entity with no sidecar and no network, in milliseconds. Inputs, events, state and replies still round-trip through your codecs, so a type the codec cannot encode fails here rather than on first deployment.

**10** [SC-17: the integration test starting Postgres and the sidecar in containers] [hold: the edit time-lapses this]
The integration testkit starts Postgres and the sidecar image in Docker, serves your components to it, and gives you an HTTP client for your routes. This test adds an item, replaces the sidecar on the same database, and reads the cart back. That is how a test proves state is durable rather than cached.

**11** [SC-17: ankka local console, the trace]
The sidecar is a local ankka service like any other, so the console lists it. Its components, a form per route, and a trace of each request. The trace of the post shows the endpoint and the add-item call beneath it.

**12** [the Python descriptor: hosting process, and the protocol version]
To deploy, the descriptor gains two fields. hosting process, and the protocol version the SDK speaks. The platform adds the sidecar at its own version. Everything in the deploy episodes applies unchanged.

**13** [end card: L2, X5]
Next, the same service in TypeScript. Why the runtime is a sidecar, and what it owns, is the explainer One journal, seven languages.

## Cut points (shorts)
- S-18: beats 6 and 7, "your process on 9010, the runtime on 9000, one journal", 40 s.

## Tangents
- `ankka init --language python` and what the template adds: description.
- The variables split by name between sidecar and process: X5.

## Pinned comment
```
uv init cart && cd cart
uv add "ankka[testkit]==0.20.0"
uv add --dev pytest pytest-asyncio
docker compose --profile polyglot up -d        # in the ankka repository
uv run python main.py                           # your process, on 9010
curl -X POST localhost:9000/carts/c1/items -H 'content-type: application/json' -d '{"productId":"p1","name":"Pen","quantity":2}'
curl localhost:9000/carts/c1
uv run pytest -q
ankka local console
```
Recorded with ankka 0.20.0.
