# Q4: Change the domain

Tier: quickstart 4. Length: 7:00. Pairs with `first-service-scala.md`, "Change the domain".
Names next: Q5. Names why: X3.
Takeaway: a change touches each layer once: a domain rule, an event, a handler under a wire name,
a route, a test.
Starts from: Q3 finished, the service stopped, the console closed.
Visuals: CD-01, SC-07, DG-04, CD-02, CD-04.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | SC-07's end: `curl` renaming an item, then reading the new name | Add a way to rename an item. The change touches each layer once, which is the usual shape of a change to an ankka service. Seven minutes. |
| 2 | CD-01 | |
| 3 | CD-02 "The domain"; SC-07: `domain/Item.scala`, `Renamed` added, `onRenamed` added | The domain first: a new event, and the rule for applying it. No ankka types here. |
| 4 | CD-02 "The entity"; SC-07: `applyEvent` case added | The entity applies the event. The compiler asks for this: the match is exhaustive. |
| 4b | SC-07: `application/ItemRows.scala`, a `Renamed` case in the view's match | The view projects the same events, so its match needs the new case too; the compiler says so. |
| 5 | SC-07: `rename` handler added, returning `persist(Renamed(...)).thenReply` | The handler. Validate, persist, reply. Same shape as `addItem`. |
| 6 | SC-07: companion, `val rename = command("rename")(_.rename)` | Declare it under a wire name. `"rename"`. |
| 7 | DG-04: the two columns | The wire name is separate from the method name on purpose. The method is yours; the wire name is the protocol, used for routing, stored with timers, shown in the console. The explainer says what each name is used for and which renames are safe. |
| 8 | CD-02 "The route"; SC-07: `ItemEndpoint.scala`, `postBody("/{id}/name")` and the `Rename` codec | The route calls the handler through the component client. The client is typed by the companion's declaration, so a wrong request type is a compile error. |
| 9 | CD-02 "The test"; SC-07: `ItemEntitySuite`, a rename case, `sbt test` | A test at the entity level: no runtime, milliseconds. Run the suite. |
| 10 | SC-07: `sbt run`, `curl` the rename, `curl` the read | Run it, rename, read. |
| 11 | SC-07: the journal query or the console's state, both events present | The journal now holds two events for this item. Replaying both gives the renamed state. Nothing was updated in place. |
| 12 | terminal: `git add -A && git commit -m "feat: rename an item"` | Commit it. The next episode hands this project to a coding agent. |
| 13 | CD-04: Q5 "Work with a coding agent", X3 | Next, work with a coding agent: the skills and the MCP server the template already gave you. Why the wire name is not the method name is the explainer. |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 450 words, which with the held test
run fills seven minutes at the reading pace in `plan/production.md`. Talk around it where the take
needs it; the transcript of what was actually said replaces this.

**1** [curl renaming an item, then reading the new name]
Add a way to rename an item. The change touches each layer once, and that is the usual shape of a change to an ankka service. Seven minutes.

**2** [title card]

**3** [section card: The domain. domain/Item.scala: Renamed and onRenamed added]
The domain first. A new event, Renamed, carrying the new name. And the rule for applying it: onRenamed copies the item with the name replaced. No ankka types in this file. It is plain data and plain rules.

**4** [section card: The entity. the applyEvent case added]
The entity applies the event. One new case in applyEvent: Renamed gives you the current state with onRenamed applied. The compiler asks for this, because the match over the event type has to be exhaustive.

**4b** [application/ItemRows.scala, a Renamed case in the view's match]
The view projects the same events into rows, so its match needs the new case as well. Renamed updates the row's name. If you forget this, the compiler reports the missing case.

**5** [the rename handler, persist Renamed then reply]
The handler. A blank name returns an error effect. Otherwise persist Renamed and reply with Done. Validate, persist, reply. The same shape as addItem.

**6** [the companion: given Serializer for Rename, val rename = command("rename")]
Declare it under a wire name. A serializer for the request body, named rename, and then the handler itself: command, rename, pointing at the method. The serializers are declared above the handlers because an object initialises in order, and command needs the serializer for its argument.

**7** [DG-04: the two columns]
The wire name is separate from the method name on purpose. The method is yours to rename. The wire name is the protocol: the platform routes by it and stores by it. The explainer on wire names says what each name is used for and which renames are safe.

**8** [section card: The route. api/ItemEndpoint.scala: the Rename codec and postBody("/{id}/name")]
The route. A codec for the body, beside the others. Then postBody on items, id, name, which takes the id and a Rename and calls the handler through the component client. Import Rename at the top alongside AddItem.

**9** [section card: The test. ItemEntitySuite: a rename case, sbt test. hold: the edit time-lapses this]
And the test, at the entity level: no runtime, milliseconds. Add an item, rename it, and check two things: the one event recorded is Renamed with Sprocket, and the state's name is Sprocket. Run the suite.

**10** [sbt run in the other pane, curl the rename, curl the read]
Start the service. Rename i1 to Sprocket. Read it. Sprocket, count two.

**11** [the local console: i1's state, both events behind it]
The item's earlier events are still in the journal. Behind this state there are now two of them, ItemAdded and Renamed, and replaying both gives the renamed item. Nothing was updated in place. Adding a new event type is always safe, because no stored event has to change. The changes that are not safe are on the serialisation page, not in this series.

**12** [git add -A, git commit -m "feat: rename an item"]
Commit it. The next episode hands this project to a coding agent, and it should start from a clean tree.

**13** [end card]
Next, work with a coding agent: the skills and the MCP server the template already gave you. Why the wire name is not the method name is the explainer.

## Cut points (shorts)
- S-08: beats 6 and 7, "rename the method, not the wire name", 30 s.

## Tangents
- Evolving a stored event type (adding a field, a manifest change): `build/serialization.md`, not this series.

## Pinned comment
```
# domain/Item.scala:        case Renamed(name: String); def onRenamed(name: String): Item = copy(name = name)
# application/ItemEntity.scala:  case Renamed(name) => currentState.onRenamed(name); def rename(request: Rename)
# application/ItemRows.scala:    case Renamed(name) => effects.updateRow(current.copy(name = name))   (the view's match must stay exhaustive)
#                                 given Serializer[Rename] = Codecs.serializer[Rename]("rename")
#                                 val rename = command("rename")(_.rename)
# api/ItemEndpoint.scala:  postBody("/{id}/name") { (id: String, request: Rename) => item(id).call(ItemEntity.rename).invoke(request) }
sbt test
sbt run
curl -XPOST localhost:9000/items/i1/name -H 'content-type: application/json' -d '{"name":"Sprocket"}'
curl localhost:9000/items/i1
```
The full diff is in the docs page, "Change the domain". Recorded with ankka 0.20.0.
