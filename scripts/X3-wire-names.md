# X3: Wire names: the method name is not the protocol

Tier: explainer. Length: 4:00. Pairs with `docs/concepts/wire-names.md`. Seen in: Q2, Q4.
Names next: X10.
Takeaway: ankka names components, handlers and stored types separately from your code's names,
because those names are a versioning boundary; renaming code is free, renaming a wire name breaks
in-flight requests and stored timers.
Visuals: CD-01, DG-04, AN-08, CD-04.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | `val addItem = command("add-item")(_.addItem)` | Two names on one line. One is yours. One is the platform's. |
| 2 | CD-01 | |
| 3 | DG-04: the two columns; `addItem` left, `"add-item"` right | The Scala method is `addItem`. The wire name is `"add-item"`. The wire name is what the platform routes by, stores with timers, and shows in traces. The method name is known to nothing outside your code. |
| 4 | DG-04: the list of names grows: component id, wire name, manifest, route path | There are four such names. The component id, which keys the journal, the view tables and the timers. The wire name, which addresses one handler. The manifest, stored with every event, snapshot, state and row to say how to read it. And the route path, your public HTTP API. |
| 5 | AN-08 first half: `addItem` becomes `add`; nothing breaks | Rename the method. Nothing happens. Rename the class, the package: nothing happens. |
| 6 | AN-08 second half: `"add-item"` becomes `"add"`; an in-flight request fails; a stored timer fails | Rename the wire name during a rolling deploy. The instance still on the old code sends `add-item` to the new one, which has never heard of it. A timer stored last week with the handler's name fires and fails, every time, forever. |
| 7 | DG-04: the "safe to change" table as pills: green, green, green, red, red, red, amber | What is safe: a code rename, adding a handler, removing one nothing calls. What is not: a wire name, a component id, a manifest. A route path is a breaking API change, which is a different kind of not. |
| 8 | text card: "add the new beside the old; move callers; remove the old when nothing can use it" | To change a name that is not safe: add the new one beside the old, move callers across, and remove the old only when no instance runs old code, no timer is scheduled against it, and no caller outside the service uses it. |
| 9 | the line again, held | Why not derive the wire name from the method with a macro? Because then a refactor would be a protocol change, and nobody would see it in review. The two names are separate so that the one that matters is written down. |
| 10 | CD-04: X10, Q4 | Next, where every piece of state lives. To watch a wire name being added, episode four, "Change the domain". |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 417 words, four minutes at the reading
pace.

**1** [val addItem = command("add-item")(_.addItem)]
Two names on one line. One is yours. One is the platform's.

**2** [title card]

**3** [DG-04: the two columns; addItem left, "add-item" right]
The Scala method is addItem. The wire name is add-item, a string. The wire name is what the platform routes by, stores inside timers, and shows in traces. The method name is known to nothing outside your code. It is yours to change at any time.

**4** [DG-04: the list of names grows: component id, wire name, manifest, route path]
There are four names like this. The component id, which addresses calls and keys the journal, the view tables and the timers. The wire name, which addresses one handler. The manifest, stored with every event, snapshot, state and row to say how to read it. And the route path, which is your public HTTP API. All four are strings you declare. All four are protocol.

**5** [AN-08 first half: addItem becomes add; nothing breaks]
Rename the method. Nothing happens. Rename the class, or the package. Nothing happens. Nothing outside the code knows those names.

**6** [AN-08 second half: "add-item" becomes "add"; an in-flight request fails; a stored timer fails]
Now change the wire name, during a rolling update. Old and new instances run side by side and call each other. The old instance sends add-item to the new one, which has never heard of it. And a timer stored last week holds the handler's name for a call it will make later. It fires, calls a name that no longer exists, and is retried forever.

**7** [DG-04: the "safe to change" table as pills]
What is safe. A code rename. Adding a handler, a component or a route. Removing a handler, once no caller and no timer uses it. What is not. A wire name: in-flight calls and timers use the old one. A component id: the journal and the tables are keyed by it, so the component would start empty. A manifest: stored data could no longer be read. A route path is a breaking API change, which is a different kind of no.

**8** [text card: add the new beside the old; move callers; remove the old when nothing can use it]
To change a name that is not safe to change: add the new one beside the old, move callers across, and remove the old one only when nothing can still use it. No instance running old code. No timer still scheduled. No caller outside the service.

**9** [the line again, held]
The two names could have been one. The platform could have taken the method name. Then a refactoring would be a protocol change, and it would not look like one in review. Declaring the name separately makes the boundary visible. Renaming a method is a refactoring. Changing that string is a protocol change, and it looks like one.

**10** [end card: X10, Q4]
Next, where every piece of state lives. To watch a wire name being added to a running service, episode four, Change the domain.

## Cut points (shorts)
- S-26: beats 5 and 6, "rename the method: fine. rename the wire name: a timer fails forever", 35 s.
- S-27: beat 9, "why not a macro", 25 s.

## Tangents
- Evolving a stored event's shape under one manifest: `build/serialization.md`.

## Pinned comment
Docs: concepts/wire-names.md. Recorded with ankka 0.20.0.
