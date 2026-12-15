# L5: Your first service in Kotlin

Tier: language variant of Q2, the last. Length: 6:00. Pairs with
`docs/get-started/first-service-kotlin.md`. Names next: X9. Names why: X5.
Takeaway: a Kotlin service is made by `ankka init --language kotlin`, builds with the Gradle
wrapper, adds a view to the cart, and runs in the runtime's own JVM.
Starts from: the CLI; a JDK 21; Docker; `~/demo` empty.
Visuals: CD-01, SC-21, DG-06 (Kotlin labels), DG-09, CD-02, CD-04.

The Kotlin page includes a view, which the Java page does not; that is this episode's one
addition, and it is the first view built by hand in the series.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | SC-21: `./gradlew run`, then a `curl` listing carts through the view | Kotlin, and the first view built by hand in this series. Six minutes. |
| 2 | CD-01 | |
| 3 | CD-02 "Create the project"; SC-21: `ankka init cart --language kotlin`, the tree | `ankka init` with Kotlin. The project carries the Gradle wrapper. |
| 4 | CD-02 "An entity"; SC-21: the entity, Kotlin-shaped, the wire name on the handler | The entity, the same shape as Java, in Kotlin. |
| 5 | CD-02 "A view"; SC-21: the view class, its row type, its SQL query | A view: one row per cart, fed by the entity's changes, queried with SQL over the rows. Views lag the entity by a little; that is what asking across ids costs, and the components explainer says when to reach for one. |
| 6 | SC-21: the endpoint, with a route calling the view's query | The endpoint, with one route through the entity and one through the view. |
| 7 | SC-21: `Main`, the registrations, `ProjectionRuntime` | Registered, with the projection runtime, which is what runs views. Without it every write succeeds and every listing stays empty. |
| 8 | CD-02 "Run it"; SC-21: `./gradlew schema`, `docker compose up -d`, `./gradlew run` | Schema into `build/ddl`, Postgres, the service on 9000. |
| 9 | SC-21: the `curl` calls, including the listing | Write, read, list: the listing is the view. |
| 10 | CD-02 "Test it"; SC-21: `./gradlew test --tests '*ShoppingCartTest' --tests '*CartViewTest'`, then `./gradlew test` | Entity and view tests in milliseconds; a refused command's `isError` and `problem()`. The full suite, with `restartService()`. |
| 11 | SC-21: `ankka local console`, the view's rows | The console shows the view's rows as well as the entity's state. |
| 12 | CD-04: X9, X5 | That is the last language in this series. Next, agents and sessions. The hosting that all seven share is "One journal, seven languages". |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 640 words, five minutes at the reading
pace in `plan/production.md`, with the Gradle steps time-lapsed. Every fact is a sentence on
`docs/get-started/first-service-kotlin.md` at 0.20.0. Talk around it where the take needs it; the
transcript of what was actually said replaces this.

**1** [./gradlew run, then a curl reading a cart's row through the view]
Kotlin, and the first view built by hand in this series. Six minutes.

**2** [title card]

**3** [ankka init cart --language kotlin, the tree]
ankka init with Kotlin. The project carries the Gradle wrapper, which fetches the Gradle it names, and a JDK 21 to compile with if the machine has none. The Kotlin SDK is a library over the Java SDK, so every Java type is usable as it is. It adds data classes in the codec, suspending handlers and calls, and builders for effects and routes. One file holds the domain and the entity, one the view, one the endpoint, and Main registers them.

**4** [the entity, the wire name on the handler, the effects builder]
The entity is the Java one in Kotlin. The same base class, the same annotations, the same wire names in the strings. The difference is the body: effects, a block, and inside it a when. Checked out, error. Quantity at or below zero, error. Otherwise persist and reply done. The data classes are the stored format. The codec reads a data class by its primary constructor and writes productId because the parameter is called that, and a Scala, Java, Python or TypeScript service reading the same journal expects the same names. Keep them once data exists.

**5** [the view class, its row type, onChange]
The view. A component id, a row type, and two things to say. source names the entity whose events it reads. onChange says what each event does to the row: update it, delete it, or ignore it. Here an item added adds to a count per product, checked out flips a flag, and a discarded cart's row is deleted when the cart is. The row is written shortly after the event, not in the same transaction. A view is eventually consistent with its source, and that is what asking across carts costs.

**6** [the endpoint, the route through the view]
The endpoint declares its routes in code, in a routes block. Each route is a suspending block on the request's own virtual thread. path reads a path parameter, post with a type reads the body. A call names the handler by function reference and invokeSuspending waits for the answer without holding a thread. One route goes to the view instead of the entity. It asks the view client for the cart's row, and answers 404 until the row exists. Routes can also be annotated functions, as in Java. And acl is required here too.

**7** [Main, the three registrations]
Three registrations: the entity, the view, the endpoint. Nothing is found by scanning. Start reads every class once and refuses with every problem it found listed, before anything listens.

**8** [./gradlew schema, docker compose up -d, ./gradlew run] [hold: the edit time-lapses this]
The schema into build slash ddl. The service keeps its journal and the view's rows in Postgres, so Postgres starts initialised from that. Then the service on 9000.

**9** [the curl calls, ending with /carts/c1/row]
Write. Read the cart through the entity. Then read the row through the view. The row is the view. Read it too soon and the route answers 404 until the row is written. Stop the service, start it again, read the cart: still there. Its events were stored, not its state.

**10** [./gradlew test for the two kits, then ./gradlew test] [hold: the edit time-lapses the full suite]
Two kits with nothing running. The entity kit calls a handler and gives you the reply, the events and the state. The view kit is handed the cart's events one at a time and gives you the row. Milliseconds, and still through the components' own serializers, so a type the encoding cannot express fails here and not on first deployment. The full suite runs the service against a throwaway Postgres, restarts it, reads the cart back, and reads the row inside eventually, which retries until the row has been written.

**11** [ankka local console]
The console shows the entity and the view, a form for each route, and the trace of each request. It reads a cart through get-cart and refuses add-item, because a command can persist and the console only runs queries.

**12** [end card: X9, X5]
That is the last language in this series. Next, agents and sessions. How every language shares one runtime, one journal and one console is the explainer One journal.

## Cut points (shorts)
- S-22: beats 5 and 7, "a view is a table the runtime keeps; forget `ProjectionRuntime` and it stays empty", 35 s.

## Tangents
- Suspend handlers and the Gradle build details: `sdk-java` reference.

## Pinned comment
```
ankka init cart --language kotlin && cd cart
./gradlew schema
docker compose up -d
./gradlew run
curl -X POST localhost:9000/carts/c1/items -H 'content-type: application/json' -d '{"productId":"p1","name":"Pen","quantity":2}'
curl localhost:9000/carts/c1
./gradlew test
```
Recorded with ankka 0.20.0.
