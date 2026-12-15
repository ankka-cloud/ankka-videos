# L3: Your first service in Rust

Tier: language variant of Q2. Length: 8:00. Pairs with `docs/get-started/first-service-rust.md`.
Names next: L4. Names why: X5.
Takeaway: a Rust service is built to a WebAssembly module the runtime loads into its own process;
the module decides, the runtime does everything durable; the same code is tested natively.
Starts from: the CLI; rustup with the `wasm32-unknown-unknown` target; Docker; the ankka
repository checked out; `~/demo` empty.
Visuals: CD-01, SC-19, DG-06 (Rust labels), DG-09, CD-02, CD-04.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | SC-19: `cargo module` producing `cart.wasm`, then a `curl` returning the cart | The service is this file. The runtime loads it. Eight minutes. |
| 2 | CD-01 | |
| 3 | CD-02 "Create the project"; SC-19: `cargo new --lib cart`, `rustup target add wasm32-unknown-unknown`, `Cargo.toml` | A library crate declared as both a module and a library, so the same code is built for the runtime and tested natively. The `ankka` crate from crates.io at the platform's version, serde beside it. |
| 4 | CD-02 "The domain"; SC-19: the cart struct and its rules | Plain Rust: the state, the events, the rules. |
| 5 | CD-02 "An entity"; SC-19: the entity with its handlers and wire names | The entity. Handlers return effects; wire names declared beside them. |
| 6 | SC-19: the endpoint, then "Register it" in the module's entry | The route, and the registration: explicit, as in every language. |
| 7 | CD-02 "Run it"; SC-19: `cargo module`; `ANKKA_WASM_MODULE_PATH=... docker compose --profile wasm up -d` in the ankka repository | Build the module. Then the runtime, from the repository's compose file, told where the module is. One container: the runtime with your module loaded. |
| 8 | DG-09 column three | The module reaches nothing but the runtime: no network, no file system, no clock. What it needs, the runtime lends it. Same messages as the sidecar, carried across the module's memory. |
| 9 | SC-19: the two `curl` calls | Write and read on 9000. |
| 10 | CD-02 "Test it"; SC-19: `cargo test`, then `cargo test --features slow` | Native tests, milliseconds, round-tripping through the codecs. The slow feature builds the module and runs it through the real runtime; `restart()` replaces the runtime and keeps the database, which is how a test proves state is durable rather than cached. |
| 11 | SC-19: `ankka local console` | The console lists the module's service like any other. |
| 12 | the descriptor: `"hosting": "wasm"` | Deployed, the descriptor says `hosting: wasm`; the platform copies the module out of your image and runs its own runtime with it loaded. |
| 13 | CD-04: L4, X5 | Next, Java, which runs in the runtime's own JVM. The three hosting modes side by side are "One journal, seven languages". |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 720 words, 5 minutes at the
reading pace in `plan/production.md`, inside the episode's 8:00 once the held steps are
time-lapsed. Talk around it where the take needs it; the transcript of what was actually said
replaces this.

**1** [SC-19: cargo module producing cart.wasm, then a curl returning the cart]
In Rust, the service is this file. A WebAssembly module. The runtime loads it into its own process. Eight minutes.

**2** [title card]

**3** [CD-02 "Create the project"; cargo new --lib cart, rustup target add wasm32-unknown-unknown, Cargo.toml, .cargo/config.toml]
A library crate, and the wasm32 target. Cargo.toml declares the crate as both a cdylib and an rlib: the cdylib is the module, the rlib is what the tests link, so the same code is built for the runtime and tested natively. The ankka crate from crates.io at the version of the platform you will deploy to, serde beside it, and the testkit feature as a dev dependency. A cargo alias called module does the release build for the wasm target. The config file also sizes the module's stack at a quarter of Rust's default, because the runtime builds an instance of the module for some calls, and a smaller stack makes each one cheaper. The release profile says panic abort: a panic is a trap the runtime reports.

**4** [CD-02 "The domain"; domain.rs, the cart struct and the events enum]
The domain is plain Rust with serde's derives. The state, the events, and the rules for folding one into the other. The field names are the stored format, so product_id is renamed to productId, the spelling every other language stores. The events enum carries a type tag, which writes the case's name as the type field every ankka language stores. The codec refuses an enum without it.

**5** [CD-02 "An entity"; entity.rs, the handlers and their wire names]
The entity is a unit struct and a trait. The struct holds nothing. The trait's associated types and constants say what it is, and the handlers are ordinary functions that return effects. The handlers function lists them under their wire names: add-item, checkout, get-cart. query accepts only a handler returning a read-only effect; pass one that persists and the crate does not compile. Two manifests name the stored types, the same names the Scala cart stores under, which is what makes the journal shared.

**6** [SC-19: endpoint.rs, then lib.rs with build and the service macro]
The endpoint. Routes declared in a table, each with its handler. A handler takes the request and, for a post, the body decoded as its second argument. A refusal from the entity arrives as an error, and the question mark turns it into the HTTP status its code stands for. The access rule is required here too. Then registration, in lib.rs: list the components, and the service macro emits the module's exports once. A component that is not registered does not exist.

**7** [CD-02 "Run it"; cargo module; the compose command with ANKKA_WASM_MODULE_PATH and the wasm profile, in the ankka repository] [hold: the edit time-lapses this]
cargo module builds the module. Then Postgres and the runtime, from the ankka repository's compose file with the wasm profile, told where the module is. One container for the service: the runtime, with your module loaded. After a change, cargo module again and restart the runtime.

**8** [DG-09 column three]
The division of work is the same as with a process. The module decides; the runtime does everything durable and distributed. What differs is the conversation. The same messages, carried across the module's memory instead of over gRPC. And the module reaches nothing but the runtime. No network, no file system, no clock of its own. It asks the runtime for the time, for random bytes and for its configuration, and the runtime withholds its own secrets when it answers.

**9** [SC-19: the two curl calls]
Write and read on 9000. Stop the runtime, start it again, and the cart is still there, under the same records a Scala service writes.

**10** [CD-02 "Test it"; cargo test, then cargo test --features slow] [hold: the edit time-lapses the slow run]
cargo test builds for your machine, not for wasm. The unit testkit runs the entity natively, with no runtime and no module, in milliseconds, and the values round-trip through the codecs. The endpoint is tested the same way, with the entities answering in memory. The slow feature is the integration test. It builds the module, starts Postgres and the runtime image in Docker with the module loaded, adds an item, replaces the runtime on the same database, and reads the cart back. Durable, not cached.

**11** [SC-19: ankka local console]
The runtime is a local ankka service like any other, so the console lists it, with the trace of the post and the add-item call beneath it.

**12** [the descriptor: hosting wasm]
Deployed, the descriptor says hosting wasm and the protocol version the crate speaks. The image holds only the module. The platform runs it once to copy the module into a shared volume, then runs its own runtime image with the module loaded. One container.

**13** [end card: L4, X5]
Next, Java, which runs in the runtime's own JVM. No sidecar, no module. The three ways of hosting, side by side, are One journal, seven languages.

## Cut points (shorts)
- S-20: beats 7 and 8, "the service is a `.wasm` file; it has no network and no clock", 35 s.

## Tangents
- The WebAssembly ABI: `reference/wasm-abi.md`.
- Object size limits for modules: the limitations page.

## Pinned comment
```
cargo new --lib cart && cd cart
rustup target add wasm32-unknown-unknown
cargo add ankka@0.20.0 serde --features serde/derive
cargo add --dev ankka@0.20.0 --features testkit
cargo module
ANKKA_WASM_MODULE_PATH=$PWD/target/wasm32-unknown-unknown/release/cart.wasm docker compose --profile wasm up -d   # in the ankka repository
curl -X POST localhost:9000/carts/c1/items -H 'content-type: application/json' -d '{"productId":"p1","name":"Pen","quantity":2}'
curl localhost:9000/carts/c1
cargo test
cargo test --features slow
```
Recorded with ankka 0.20.0.
