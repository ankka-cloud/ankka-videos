# L4: Your first service in Java

Tier: language variant of Q2. Length: 6:00. Pairs with `docs/get-started/first-service-java.md`.
Names next: L5. Names why: X5 and X3 (the annotation's string is the wire name).
Takeaway: a Java service is made by `ankka init --language java`, is a class with annotated
handlers and the annotation's string as the wire name, and runs in the runtime's own JVM.
Starts from: the CLI; a JDK 21; Docker; `~/demo` empty. No Maven needed: the project carries the
wrapper.
Visuals: CD-01, SC-20, DG-06 (Java labels), DG-09, CD-02, CD-04.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | SC-20: `./mvnw exec:java` starting, then a `curl` | Java, from the template, in six minutes. |
| 2 | CD-01 | |
| 3 | CD-02 "Create the project"; SC-20: `ankka init cart --language java`, the tree | `ankka init` with a language. The project carries the Maven wrapper, so nothing else is installed. The package is `com.example.cart` unless you say otherwise. |
| 4 | CD-02 "An entity"; SC-20: the entity with `@ComponentId`, `@Command("add-item")`, `effects().persist(...).thenReply(...)` | The entity is a class with annotated handlers. The first thing to notice: the annotation's string is the wire name, separate from the method, for the reasons in the wire-names explainer. `@ComponentId` names a component; it does not find one. Registration is still explicit. |
| 5 | SC-20: the endpoint, a method reference call | The endpoint calls the handler by method reference, resolved through the service's registry, so a handler that does not exist is a compile error. |
| 6 | SC-20: `Main`, the registrations | Registered in `Main`, as everywhere. |
| 7 | CD-02 "Run it"; SC-20: `./mvnw generate-resources`, `docker compose up -d`, `./mvnw exec:java` | The schema from the runtime into `target/ddl`, Postgres initialised from it, the service on 9000. One JVM: your code and the runtime together. |
| 8 | SC-20: the two `curl` calls | Write and read. |
| 9 | CD-02 "Test it"; SC-20: `./mvnw test -Dtest=ShoppingCartTest`, then `./mvnw test` | The entity test in milliseconds, calling the handler by method reference; a refused command answers a result whose `isError()` is true. The full suite runs the service against a throwaway Postgres, and `restartService()` proves the state is durable. |
| 10 | SC-20: `ankka local console` | The console. |
| 11 | DG-09 column one | Deployed, one container, `hosting: embedded`, the default: a Java service needs no sidecar. |
| 12 | CD-04: L5, X5 | Next, Kotlin, with suspend handlers and Gradle. How a Java service shares one journal with the other languages is the seven-languages explainer. |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 650 words, five minutes at the
reading pace in `plan/production.md`, with the Maven steps time-lapsed. Every fact is a sentence on
`docs/get-started/first-service-java.md` at 0.20.0. Talk around it where the take needs it; the
transcript of what was actually said replaces this.

**1** [./mvnw exec:java starting, then a curl]
Java, from the template, in six minutes. Same cart, same journal, your code in the runtime's own JVM.

**2** [title card]

**3** [ankka init cart --language java, the tree]
ankka init with a language. Java needs a JDK 21 or later and Docker, and that is all. Maven is not needed, because the project carries the wrapper, and the wrapper fetches the version it names. The package is com.example.cart unless you pass another. You get the domain, the entity, the endpoint, a Main that registers them, two tests at two levels, a compose file for Postgres, a Dockerfile, the descriptor, and the GitHub workflows.

**4** [the entity: ComponentId, Command("add-item"), effects().persist(...).thenDone()]
The entity is a class that extends its kind's base class, and the handlers are annotated. Five things here are true of every ankka component in Java. The component id names the component. A handler returns an effect, a description of what should happen, and performs no I/O. The wire name is the annotation's string: add-item is what the platform stores and routes by, so renaming the method changes nothing, and renaming the string is a protocol change. A query returns a read-only effect, and one that returns a plain effect stops the service at start, naming the method. And a refusal is a value. effects dot error persists nothing and answers the caller with a status: 400 for a message alone, or the status of the problem you give it, so a conflict is a 409.

**5** [the endpoint, a method reference call]
The endpoint is a class with a method per route, each annotated with its verb and path. A parameter named like a segment of the path is bound to it, and Body reads the request body. The call names the handler by method reference, ShoppingCart colon colon addItem, so the compiler checks the input and the reply types, and the SDK resolves the reference to the wire name. A refusal from the entity reaches the HTTP caller as its status with nothing written in the endpoint. One thing is required: the acl method. An endpoint without one does not compile, because an access rule nobody chose is not a default worth having.

**6** [Main, the registrations]
Registered in Main, as everywhere. A component that is not registered does not exist. Start reads every registered class once, and a declaration it cannot use, a handler with no wire name or two handlers with one, stops the start with every problem listed before anything listens.

**7** [./mvnw generate-resources, docker compose up -d, ./mvnw exec:java] [hold: the edit time-lapses this]
The schema comes out of the runtime library into target slash ddl. Postgres starts initialised from it. Then the service, on 9000. One JVM, your code and the runtime together. No sidecar, no protocol between your code and the platform.

**8** [the two curl calls]
Write an item. 204, no body. Read the cart back.

**9** [./mvnw test -Dtest=ShoppingCartTest, then ./mvnw test] [hold: the edit time-lapses the full suite]
The entity test drives one entity with no runtime, cluster or database, in milliseconds. It calls the handler by method reference, as the endpoint does. A refused command answers a result whose isError is true and whose problem carries the status. The full suite starts the whole service against a throwaway Postgres in Docker, and restartService stops it and starts it again on the same database, so what the test reads back was recorded, not remembered. The first run downloads the Postgres image, so it is slower than the ones after.

**10** [ankka local console]
The console finds the service by itself. The entity, a form for each route, and a trace of every request, with the add-item call under the endpoint that made it. It will read a cart through get-cart and refuses to run add-item, because a command can persist and the console only runs queries.

**11** [DG-09 column one]
Deployed, a Java service is one container. The runtime and your classes in one JVM, so the descriptor names no hosting and there is no sidecar. The template builds the image with Jib, with no Dockerfile needed.

**12** [end card: L5, X5]
Next, Kotlin: the same cart with suspending handlers, a Gradle build, and the first view built by hand in this series. How a Java service shares one journal with the other languages is the seven-languages explainer.

## Cut points (shorts)
- S-21: beat 4, "annotated handlers; the string is the wire name", 30 s.

## Tangents
- The record codec and suspend handlers: `sdk-java` reference.

## Pinned comment
```
ankka init cart --language java && cd cart
./mvnw generate-resources
docker compose up -d
./mvnw exec:java
curl -X POST localhost:9000/carts/c1/items -H 'content-type: application/json' -d '{"productId":"p1","name":"Pen","quantity":2}'
curl localhost:9000/carts/c1
./mvnw test
```
Recorded with ankka 0.20.0.
