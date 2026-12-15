# Q2: Your first service in Scala

Tier: quickstart 2. Length: 10:00. Pairs with `docs/get-started/first-service-scala.md` up to
"Watch it in the local console". Names next: Q3. Names why: X2 (effects), X3 (wire names),
X10 (where state lives).
Takeaway: a service is a set of components registered with the runtime; a handler returns a
description, and the runtime does the work, including surviving a restart.
Starts from: the CLI installed, `~/demo` empty, no `orders` Postgres volume.
Visuals: CD-01, SC-02, SC-03, SC-04, SC-05, DG-06, DG-03, DG-05, AN-02, CD-02, CD-03, CD-04.

## Beats

The Voice column is the read-out, shortened. Both were rewritten on 2026-11-16 with the
`spoken-script` skill, as its first test; the facts are those of the earlier version, which is kept
in `scripts/.before-voice/`. Not yet read aloud by the person who will say it.

| # | Screen | Voice |
|---|---|---|
| 1 | SC-05's end: `curl localhost:9000/items/i1` after a restart, the item still there | By the end of this you'll have a service running on your machine, with an event sourced entity, a view and an HTTP API, and you'll have watched it survive a restart with nothing stored but its events. About fifteen minutes once the tools are installed. |
| 2 | CD-01 | |
| 3 | CD-02 "Create the service"; SC-02: `ankka init orders`, `cd orders` | We start with `ankka init`, which expands the service template. The name goes a long way: the directory, the image, the descriptor and later the hostname. That's why it's lowercase letters, digits and hyphens. |
| 4 | SC-02: the tree; DG-06 brackets appear over it | You start with an item that has a name and a count, in the layout every ankka service has. A domain folder of plain data and rules, an application folder for the components, the API for the HTTP routes, and three tests at three levels. |
| 5 | SC-02: `Main.scala` | `Main` is the complete inventory: two components and two extensions, registered explicitly. We don't scan the classpath, so a component you forget fails when the service starts, not at its first request. `ProjectionRuntime` runs the views; leave it out and writes succeed but listings stay empty. |
| 6 | SC-02: `ItemEntity.scala`, `addItem` selected | The entity is where we decide what happens to an item. A count of zero or less returns an error effect; otherwise it persists an event and replies. And nothing's been written yet, because a handler only describes what should happen. |
| 7 | DG-03 builds, four stations | So the handler built a value, and the runtime read it, wrote the event to the journal and sent the reply. Every handler in ankka works this way, and "Effects are data" is the episode on it. |
| 8 | SC-02: the companion object, `command("add-item")`, `query("get-item")` | In the companion, each handler is declared under a wire name, which is what the platform routes and stores by. So you can rename the Scala method whenever you like, but changing the wire name is a protocol change. And `query` only accepts a read-only effect, so a query that persists doesn't compile. |
| 9 | CD-02 "Run the tests"; SC-03: `sbt test` | Let's run the tests. The entity suite needs no actor system, cluster or database, so it's done in milliseconds. The other two start a throwaway Postgres in Docker and run the real runtime against it. The first run has things to download, so it's the slow one. |
| 10 | CD-02 "Run it"; SC-04: `sbt schema`, `docker compose up -d` | The service keeps its journal, view rows and timers in Postgres, and the schema comes out of the runtime library. So you extract it first, then start Postgres initialised from it. |
| 11 | SC-04: `sbt run`, the routes logged | And it's serving HTTP on port nine thousand. |
| 12 | SC-04: the four `curl` calls | I'll write an item, read it back, and list them, which is the view answering. Then one it should refuse: a count of zero gets a 400. There's no exception behind that. The entity returned a value that said no. |
| 13 | CD-02 "Stop it and start it again"; SC-05: ctrl-c, `sbt run`, `curl` | Now I'll stop the service, start it again and read the item. And it's still there, though we never stored its state. |
| 14 | DG-05, then AN-02 | All we stored were its events, so the entity replayed them and rebuilt itself. Where every piece of state lives has its own episode. |
| 15 | terminal: `docker compose down -v` typed but not run, as a note | One trap: Postgres only applies its init directory to an empty volume. So after anything changes the schema, an ankka upgrade for instance, you recreate the volume: `down -v`, `sbt schema`, `up -d`. |
| 16 | CD-04: Q3 "Watch it in the local console", X2 | Next up is the local console: the components, a form for every route, and the trace of the request you sent a moment ago. The why behind today is in "Effects are data". |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 910 words, which with the held
steps fills ten minutes at the reading pace in `plan/production.md`. Talk around it where the take
needs it; the transcript of what was actually said replaces this.

**1** [curl localhost:9000/items/i1 after the restart, the item still there]
By the end of this you'll have a service running on your machine. It has an event sourced entity, a view and an HTTP API, and you'll have watched it survive a restart with nothing stored but its events. It takes about fifteen minutes once the tools are installed.

**2** [title card]

**3** [section card: Create the service. ankka init orders, cd orders. hold: the edit time-lapses this]
We start with ankka init, which expands the service template. It runs sbt new underneath, so the first time takes a moment. I've called this one orders, and that name goes a long way. It's the directory, it's the image name, it's the name in the descriptor, and later on it's part of the hostname. That's why it has to be lowercase letters, digits and hyphens, starting with a letter.

**4** [the tree, DG-06 brackets over it]
Here's what it made. The domain you start with is an item, which has a name and a count. Every file is named after the project, and the layout is the one you'll find in any ankka service. There's a domain folder, which is plain data and rules with no ankka types in it. There's an application folder where the components live, and here that's an entity and a view. Then there's the API, which is the HTTP routes. And you get three tests at three levels: one runs the entity on its own, one runs the routes over a real runtime, and one runs the whole service end to end.

**5** [Main.scala]
Main is the complete inventory of the service. It registers two components and two extensions, and that registration is explicit. We don't scan the classpath, so if you forget to register a component, the service fails when it starts and not at its first request. One of those extensions is ProjectionRuntime, and that's what runs views. Leave it out and every write still succeeds, but every listing stays empty.

**6** [ItemEntity.scala, addItem selected]
The entity is where we decide what happens to an item, so have a look at addItem. If the count is zero or less, it returns an error effect. Otherwise it persists an ItemAdded event and replies with Done. But notice that nothing's been written yet. Every handler returns an effect and does no I/O itself, so all this one has done is describe what should happen.

**7** [DG-03 builds, four stations]
So the handler built a value. The runtime read that value, wrote the event to the journal, and sent the reply. Every handler in ankka works this way, and there's a whole episode on it called Effects are data.

**8** [the companion object, command add-item, query get-item]
Down in the companion object, each handler is declared under a wire name. So add-item and get-item are the names the platform routes by and stores by. That means you can rename the Scala methods whenever you like, but changing a wire name is a protocol change, and the explainer on wire names goes into why. There's one more thing to see here. getItem is declared with query, and query only accepts a read-only effect, so a query that tries to persist doesn't compile.

**9** [section card: Run the tests. sbt test. hold: the edit time-lapses this]
Let's run the tests, with sbt test. The entity suite runs the entity with no actor system, no cluster and no database, so it's done in milliseconds. The other two suites start a throwaway Postgres in Docker and run the real runtime against it. This first run has to download the dependencies and the Postgres image, so it's slower than every run after it.

**10** [section card: Run it. sbt schema, docker compose up -d]
Now let's run the service itself. It keeps its journal, its view rows and its timers in Postgres, and the database schema comes out of the runtime library. So first you extract the schema with sbt schema, which puts it in target/ddl. Then docker compose up starts Postgres on port 5432, initialised from that directory.

**11** [sbt run in the other pane, the routes logged. hold: the edit time-lapses this]
And in the other pane, sbt run. The service starts, and it's serving HTTP on port nine thousand.

**12** [the four curl calls]
Let's give it something to do. I'll POST an item, i1, with a name and a count of two, and we get a 204 with no body. If I read it back, there's the Widget with its count of two. And if I list the items, that's the view answering, with one row per item. Now let's try one it should refuse, which is the same POST with a count of zero. We get a 400, saying count must be greater than zero. You might expect an exception behind that, but there isn't one. The entity returned a value that said no, and the route turned it into a 400.

**13** [section card: Stop it and start it again. ctrl-c, sbt run, curl]
Now I'll stop the service with ctrl-c, start it again, and read i1. And it's still there. Here's the part I like: we never stored that item's state.

**14** [DG-05, then AN-02]
All we stored were its events. So when the request came in, the entity replayed them, rebuilt itself, and then answered. Where every piece of state lives, so the journal, the view rows and the timers, has its own episode.

**15** [typed, not run: docker compose down -v, sbt schema, docker compose up -d]
There's one trap to know about before you go. Postgres only applies its init directory to an empty volume. So after anything changes the schema, an ankka upgrade for instance, you need to recreate the volume: docker compose down with minus v, then sbt schema, then docker compose up. I'm not going to run that now, because the next episode needs this item.

**16** [end card]
Next up is the local console, where you'll see the components the service registered, a form for every route, and the trace of the request you sent a moment ago. And if you want the why behind what you saw today, that's in Effects are data.

## Cut points (shorts)
- S-04: beats 13 and 14, "I'll stop it and start it again; it's still there; we never stored its state", 35 s. The strongest short in the series.
- S-05: beat 5, "no classpath scanning: forget to register it and it fails at startup", 25 s.
- S-06: beat 12, "a 400 with no exception behind it: the entity returned a value that said no", 25 s.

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
Recorded with ankka 0.20.0.
