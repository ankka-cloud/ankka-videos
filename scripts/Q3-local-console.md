# Q3: Watch it in the local console

Tier: quickstart 3. Length: 5:00. Pairs with `docs/operate/local-console.md` and the console
section of `first-service-scala.md`. Names next: Q4. Names why: X10.
Takeaway: the local console shows what a service registered, lets you call its routes, shows
every request as a trace attributed to components, and reads entity state through declared
queries only.
Starts from: Q2 finished, `orders` running on 9000 with `i1` written.
Visuals: CD-01, SC-06, DG-13, CD-04.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | SC-06: the trace tree open | This is the request from the last episode, as the platform saw it: which component took how long. Here is how to get there. |
| 2 | CD-01 | |
| 3 | SC-06: `ankka local console`, the browser opens on 9889 | One command. The console finds every ankka service running on your machine by itself; nothing is configured. |
| 4 | SC-06: the service's components | The two components the service registered, as the runtime sees them. If a component is missing here, it was not registered in `Main`. |
| 5 | SC-06: the route form, `POST /items/i1` sent | A form for each HTTP route. Send the write again from here. |
| 6 | SC-06: the trace; DG-13 beside it | The trace. The route took 41 milliseconds. The entity took one. The rest is unattributed: time the platform could not assign to a component, and here it is mostly the journal write. |
| 7 | SC-06: the entity's state via `get-item` | The console reads an item's state through the entity's own declared query. |
| 8 | SC-06: `add-item` refused | It refuses to run `add-item`. A command can persist; the console only runs queries. The thing that makes that refusal possible is the `query` declaration from the last episode. |
| 9 | SC-06: the components list again, briefly | The console also shows agent sessions and view rows, for services that have them; the agents episode uses it. |
| 10 | CD-04: Q4 "Change the domain", X10 | Next, change the domain: a new event, a new handler, a new wire name, and the shape of every change to an ankka service. Where the unattributed time went is in "Where every piece of state lives". |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 500 words, five minutes at the reading
pace in `plan/production.md`. Talk around it where the take needs it; the transcript of what was
actually said replaces this.

**1** [the trace tree open]
This is the request from the last episode, as the platform saw it. Which component took how long, and where the rest of the time went. Here is how to get there.

**2** [title card]

**3** [ankka local console, the browser opens on 9889]
One command. ankka local console is part of the CLI, and it opens a browser at localhost 9889. It finds every ankka service running on your machine by itself. No configuration, no login, no control plane. Every service run outside Kubernetes announces itself in a file under your home directory, and the console reads that. You can start it before or after your services, and it stays running while you restart them.

**4** [Components: the two registered components]
The Components tab lists what the service registered, as the runtime sees it: each component's kind and id, and the queries it declares. Here are the two from the template, the item entity and the item rows view. If a component is missing from this list, it was not registered in Main.

**5** [Invoke: POST /{id} with id i1, send]
The Invoke tab has a form for each HTTP route. Pick the route, fill in the path and the body, and send. I am sending the same write as last time, i1, Widget, count two. The request goes to the service's own HTTP port as an ordinary client request. There is no privileged path from the console into a handler, so an endpoint's access rules refuse the console exactly as they would refuse curl.

**6** [Traces: the POST opened; DG-13 beside it]
The Traces tab lists the recent requests the service handled. Open the POST. The route took 41 milliseconds. The entity's add-item handler took one. The rest is marked unattributed: time inside the request that no component accounts for. Here it is mostly the journal write. Unattributed time is often where the answer is when something is slow. Traces come from the service's own memory, so they disappear when it restarts.

**7** [Components: item, entity id i1, run get-item]
Back in Components, choose the entity, type an entity id, i1, and run get-item. That is the item's state, read through the entity's own declared query. The console never reads a journal behind a component's back. A component that declares no queries shows none.

**8** [the same form, add-item refused]
Now ask it to run add-item. Refused, with a 405: the handler is a command, not a query. A command can persist, and the console runs queries only. That guarantee comes from the component, not from the console. A handler declared with query can only return a read-only effect, and the console refuses every handler not declared that way. That is the query declaration from the last episode, doing its second job.

**9** [Components again, the Agents tab, empty for this service]
Two more tabs for later. Topology draws the service's endpoints, components and topics, and the calls between them. Agents shows a session's conversation and the tokens it used, for a service that has agents. This one has none. The agents episode uses it.

**10** [end card]
Next, change the domain: a new event, a new handler under a new wire name, a route and a test. The shape of every change to an ankka service. And where that unattributed time went is in the explainer Where every piece of state lives.

## Cut points (shorts)
- S-07: beats 3 to 6, "one command, every service on the machine, every request as a trace", 40 s.

## Tangents
- `ankka local web` for an interface: Q7.
- The deployed console (`docs/operate/console.md`): Q8.

## Pinned comment
```
ankka local console        # http://localhost:9889
```
Recorded with ankka 0.20.0.
