# Q2: Your first service in Scala

Tier: quickstart 2. Length: 10:00. Pairs with `docs/get-started/first-service-scala.md` up to
"Watch it in the local console". Names next: Q3. Names why: X2 (effects), X3 (wire names),
X10 (where state lives).
Takeaway: a service is a set of components registered with the runtime; a handler returns a
description, and the runtime does the work, including surviving a restart.
Starts from: the CLI installed, `~/demo` empty, no `orders` Postgres volume.
Visuals: CD-01, SC-02, SC-03, SC-04, SC-05, DG-06, DG-03, DG-05, AN-02, CD-02, CD-03, CD-04.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | SC-05's end: `curl localhost:9000/items/i1` after a restart, the item still there | By the end you have a service running on your machine, with an event sourced entity, a view and an HTTP API, and you have watched it survive a restart with nothing but its events. About fifteen minutes with the tools installed. |
| 2 | CD-01 | |
| 3 | CD-02 "Create the service"; SC-02: `ankka init orders`, `cd orders` | `ankka init` expands the service template. The name becomes the directory, the image name, the descriptor's name and, later, part of the hostname, so it is lowercase letters, digits and hyphens. |
| 4 | SC-02: the tree; DG-06 brackets appear over it | The stub domain is an item with a name and a count. The shape is the shape of any ankka service. Domain: plain data and rules, no ankka types. Application: the components. API: the HTTP routes. And three tests at three levels. |
| 5 | SC-02: `Main.scala` | `Main` is the complete inventory. Two components registered, two extensions. There is no classpath scanning: a component you forget to register fails at startup, not at its first request. `ProjectionRuntime` is what runs views; without it every write succeeds and every listing stays empty. |
| 6 | SC-02: `ItemEntity.scala`, `addItem` selected | The entity decides what happens to an item. Each handler returns an effect and performs no I/O. A count of zero returns an error effect; a good one persists an event and replies. |
| 7 | DG-03 builds, four stations | The handler built a value. The runtime read it, wrote the event to the journal, and sent the reply. That is the one idea under all of ankka, and "Effects are data" is the episode about it. |
| 8 | SC-02: the companion object, `command("add-item")`, `query("get-item")` | In the companion, each handler is declared under a wire name. `"add-item"` is the name the platform routes and stores by. Rename the Scala method freely; changing the wire name is a protocol change. The explainer on wire names says why. `query` accepts only a read-only effect, so a query that persists does not compile. |
| 9 | CD-02 "Run the tests"; SC-03: `sbt test` | The entity suite runs the entity with no actor system, cluster or database, in milliseconds. The other two start a throwaway Postgres in Docker and run the real runtime against it. The first run downloads things; it took about two minutes here. |
| 10 | CD-02 "Run it"; SC-04: `sbt schema`, `docker compose up -d` | The service keeps its journal, view rows and timers in Postgres. The schema comes out of the runtime library, so extract it first, then start Postgres initialised from it. |
| 11 | SC-04: `sbt run`, the routes logged | HTTP on 9000. |
| 12 | SC-04: the four `curl` calls | Write an item. Read it. List them: that is the view. And a refusal: 400, count must be greater than zero. The entity returned a value saying no. |
| 13 | CD-02 "Stop it and start it again"; SC-05: ctrl-c, `sbt run`, `curl` | Stop the service. Start it again. The item is still there. Its state was never stored. |
| 14 | DG-05, then AN-02 | Only its events were. The entity rebuilt itself by replaying them. Where every piece of state lives is its own episode. |
| 15 | terminal: `docker compose down -v` typed but not run, as a note | One trap: Postgres applies its init directory only to an empty volume. After anything changes the schema, such as an ankka upgrade, recreate the volume: `down -v`, `sbt schema`, `up -d`. |
| 16 | CD-04: Q3 "Watch it in the local console", X2 | Next, the local console: the components, a form for every route, and the trace of the request you just sent. The why of what you saw today is in "Effects are data". |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 730 words, which with the held
steps fills ten minutes at the reading pace in `plan/production.md`. Talk around it where the take
needs it; the transcript of what was actually said replaces this.

**1** [curl localhost:9000/items/i1 after the restart, the item still there]
By the end of this you have a service running on your machine, with an event sourced entity, a view and an HTTP API, and you have watched it survive a restart with nothing stored but its events. About fifteen minutes with the tools installed.

**2** [title card]

**3** [section card: Create the service. ankka init orders, cd orders. hold: the edit time-lapses this]
ankka init expands the service template. It runs sbt new underneath, so the first time takes a moment. The name you give it, orders, becomes the directory, the image name, the name in the descriptor, and later part of the hostname. So it is lowercase letters, digits and hyphens, starting with a letter.

**4** [the tree, DG-06 brackets over it]
The stub domain is an item with a name and a count. Every file is named after the project, and the shape is the shape of any ankka service. Domain: plain data and rules, with no ankka types in it. Application: the components, here an entity and a view. API: the HTTP routes. And three tests, at three levels. One runs the entity on its own, one runs the routes over a real runtime, one runs the whole service end to end.

**5** [Main.scala]
Main is the complete inventory. Two components registered, two extensions. Registration is explicit, there is no classpath scanning, so a component you forget to register fails at startup rather than at its first request. ProjectionRuntime is what runs views. Without it every write succeeds and every listing stays empty.

**6** [ItemEntity.scala, addItem selected]
The entity decides what happens to an item. Each handler returns an effect and performs no I/O. Look at addItem. A count of zero or less returns an error effect. A good one persists an ItemAdded event and replies with Done. Nothing has been written yet. The handler has described what should happen.

**7** [DG-03 builds, four stations]
The handler built a value. The runtime read it, wrote the event to the journal, and sent the reply. That is the one idea under all of ankka, and there is an episode about it called Effects are data.

**8** [the companion object, command add-item, query get-item]
Down in the companion, each handler is declared under a wire name. add-item and get-item are the names the platform routes by and stores by. You can rename the Scala methods whenever you like. Changing a wire name is a protocol change, and the explainer on wire names says why. One more thing here: getItem is declared with query, and query only accepts a read-only effect. A query that tries to persist does not compile.

**9** [section card: Run the tests. sbt test. hold: the edit time-lapses this]
sbt test. The entity suite runs the entity with no actor system, no cluster and no database, so it takes milliseconds. The other two suites start a throwaway Postgres in Docker and run the real runtime against it. The first run downloads dependencies and the Postgres image, so it is slower than every run after it.

**10** [section card: Run it. sbt schema, docker compose up -d]
The service keeps its journal, its view rows and its timers in Postgres. The database schema comes out of the runtime library, so you extract it first, with sbt schema, into target/ddl. Then docker compose up starts Postgres on 5432, initialised from that directory.

**11** [sbt run in the other pane, the routes logged. hold: the edit time-lapses this]
sbt run. The service starts, and HTTP is on port 9000.

**12** [the four curl calls]
Write an item: a POST to items i1, with a name and a count of two. 204, no body. Read it back: there it is, Widget, count two. List them: that is the view, one row per item. And now a refusal. The same POST with a count of zero. 400, count must be greater than zero. That is not an exception. The entity returned a value that said no, and the route turned it into a 400.

**13** [section card: Stop it and start it again. ctrl-c, sbt run, curl]
Stop the service with ctrl-c. Start it again. Read i1. The item is still there. Its state was never stored.

**14** [DG-05, then AN-02]
Only its events were. When the request arrived, the entity rebuilt itself by replaying them, and then answered. Where every piece of state lives, the journal, the view rows, the timers, is its own episode.

**15** [typed, not run: docker compose down -v, sbt schema, docker compose up -d]
One trap before you go. Postgres applies its init directory only to an empty volume. After anything changes the schema, an ankka upgrade for instance, recreate it: docker compose down with minus v, sbt schema, docker compose up. I am not running it now, because the next episode needs this item.

**16** [end card]
Next, the local console: the components the service registered, a form for every route, and the trace of the request you sent a moment ago. The why behind what you saw today is in Effects are data.

## Cut points (shorts)
- S-04: beats 13 and 14, "restart it; the item is still there; its state was never stored", 35 s. The strongest short in the series.
- S-05: beat 5, "no classpath scanning: forget to register it and it fails at startup", 25 s.
- S-06: beat 12, "a 400 that is a return value, not an exception", 25 s.

## Tangents
- `sbt new thinkmorestupidless/ankka.g8 --name=orders` without the CLI: description.
- The `.claude/skills` and `.mcp.json` the template made: Q5.

## Pinned comment
```
ankka init orders && cd orders
sbt test
sbt schema
docker compose up -d
sbt run
curl -XPOST localhost:9000/items/i1 -H 'content-type: application/json' -d '{"name":"Widget","count":2}'
curl localhost:9000/items/i1
curl localhost:9000/items/
curl -XPOST localhost:9000/items/i2 -H 'content-type: application/json' -d '{"name":"Widget","count":0}'
```
After a schema change: `docker compose down -v && sbt schema && docker compose up -d`.
Recorded with ankka 0.16.3.
