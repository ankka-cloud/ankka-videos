# D1: ankka: a service from nothing to deployed, in five minutes

Tier: demo. Length: 5:00. Pairs with `README.md`. Follows I1, which names it. Names next: Q1. Names why: X1.
Takeaway: you write components; ankka runs them, locally and in a cluster, from one descriptor.
Starts from: the CLI installed, `~/demo` empty, the local platform up and logged in with project
`checkout` (the demo skips install and platform setup; Q1 and Q6 show them). `visuals/src/demo/d1/`:
`platform.sh` stands the platform up off camera, `reset.sh` makes the starting state, `steps.sh`
drives the take.
Visuals: CD-01, SC-02, SC-03, SC-04, SC-06, SC-11, SC-12, DG-01, AN-03, CD-04.

The demo is almost all screen. No section cards. Speed comes from cutting, not from talking fast.

## Beats

The Voice column is the read-out; in this episode they are the same words.

| # | Screen | Voice |
|---|---|---|
| 1 | the last frame of beat 12: `curl https://orders-checkout.<base>/items/i1` returning the item | This is a service with an event sourced entity, a view and an HTTP API. It's running in a cluster, with a database of its own, over HTTPS, and five minutes ago it didn't exist. So here's the whole five minutes. |
| 2 | CD-01 title, two seconds, version in the corner |  |
| 3 | SC-02: `ankka init orders`, `cd orders`, the tree | One command makes the project. The template's domain is small, an item with a name and a count, but its shape is the shape of every ankka service, which is a domain, an application layer, an API, and three test suites. |
| 4 | SC-02: `Main.scala` | Main is the complete inventory. You register every component yourself, so if you forget one it fails at startup and not at its first request. There are two components and two extensions here, and nothing gets scanned. |
| 5 | SC-02: `ItemEntity.scala`, the `addItem` handler highlighted | Here's a handler, and what it returns is an effect. That's a description of what should happen, which here is to persist this event and then reply. The handler itself does no I/O. That one idea is most of what makes the rest possible, and there's a whole episode on it. |
| 6 | SC-03: `sbt test`, sped up to green | Now the tests. There are three suites, and the entity suite runs with no actor system, no cluster and no database, so it takes milliseconds. The other two start a throwaway Postgres in Docker and run the real runtime against it. |
| 7 | SC-04: `sbt schema`, `docker compose up -d`, `sbt run` | To run it, I extract the database schema from the runtime library, start Postgres with it, and then start the service, which listens on port 9000. |
| 8 | SC-04: four `curl` calls, the 400 last | I'll write an item, read it back, and list them. And this last one is a refusal, because the count is zero. The entity returned an error effect, so nothing was persisted, and the caller got a 400 with the reason and no exception anywhere. |
| 9 | SC-06: `ankka local console`, the trace tree in the browser | The local console finds every ankka service running on this machine by itself. Here's that first request as a trace, and you can see how little of it is the entity and how much is the journal write. |
| 10 | SC-11: `sbt Docker/publishLocal`, `kind load`, `service.json` on screen | Now to deploy it. I build the image and load it into the cluster, and then there's the descriptor, which is a name, an image and the runtime version. That's the whole deployment, with nothing in it about databases or ports. |
| 11 | SC-11: `ankka services apply -f service.json`, `ankka services list` coming up; AN-03 cut in; the list again at `Ready` | I apply it, and the platform gives the service a Postgres database of its own with the schema applied, an address inside the cluster, and a cluster of instances. It only says Ready once the instance has joined that cluster and bound its HTTP port. |
| 12 | SC-12: `ankka services expose orders`, then the write and the read at the hostname | A service is private until you expose it. That's one command, and then it answers at a hostname the platform derives from the service and the project, over HTTPS, with a certificate. |
| 13 | DG-01 builds: inside the service, around it | So what you saw is two halves. Inside the service there are your components, and a runtime built on Apache Pekko that supplies persistence, distribution and scheduling. Around the services there's a control plane and an operator, which deploy and operate them on Kubernetes. And the same code ran on the laptop and in the cluster, with nothing changed between the two. |
| 14 | CD-04: Q1 "Install the tools", X1 "ankka in two minutes" | To do this yourself, start with installing the tools, which is the next video. And if you'd like ankka explained in two minutes, that's the other one. This was ankka 0.20.0. |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 530 words, which with the cuts is the
five minutes: the demo is almost all screen, so most beats are a few sentences over output. Written for
the ear by `.claude/skills/spoken-script`. Beat 9 names no figure for the trace, so it is true of any take.

**1** [the curl against the exposed hostname returns the item]
This is a service with an event sourced entity, a view and an HTTP API. It's running in a cluster, with a database of its own, over HTTPS, and five minutes ago it didn't exist. So here's the whole five minutes.

**2** [title card, the version in the corner]

**3** [ankka init orders, cd orders, the tree]
One command makes the project. The template's domain is small, an item with a name and a count, but its shape is the shape of every ankka service, which is a domain, an application layer, an API, and three test suites.

**4** [Main.scala]
Main is the complete inventory. You register every component yourself, so if you forget one it fails at startup and not at its first request. There are two components and two extensions here, and nothing gets scanned.

**5** [ItemEntity.scala, the addItem handler]
Here's a handler, and what it returns is an effect. That's a description of what should happen, which here is to persist this event and then reply. The handler itself does no I/O. That one idea is most of what makes the rest possible, and there's a whole episode on it.

**6** [sbt test, sped up to green]
Now the tests. There are three suites, and the entity suite runs with no actor system, no cluster and no database, so it takes milliseconds. The other two start a throwaway Postgres in Docker and run the real runtime against it.

**7** [sbt schema, docker compose up -d, sbt run]
To run it, I extract the database schema from the runtime library, start Postgres with it, and then start the service, which listens on port 9000.

**8** [four curl calls, the 400 last]
I'll write an item, read it back, and list them. And this last one is a refusal, because the count is zero. The entity returned an error effect, so nothing was persisted, and the caller got a 400 with the reason and no exception anywhere.

**9** [ankka local console, the trace tree]
The local console finds every ankka service running on this machine by itself. Here's that first request as a trace, and you can see how little of it is the entity and how much is the journal write.

**10** [sbt Docker/publishLocal, kind load, service.json]
Now to deploy it. I build the image and load it into the cluster, and then there's the descriptor, which is a name, an image and the runtime version. That's the whole deployment, with nothing in it about databases or ports.

**11** [ankka services apply, ankka services list coming up, then the list at Ready]
I apply it, and the platform gives the service a Postgres database of its own with the schema applied, an address inside the cluster, and a cluster of instances. It only says Ready once the instance has joined that cluster and bound its HTTP port.

**12** [ankka services expose orders, then curl the hostname]
A service is private until you expose it. That's one command, and then it answers at a hostname the platform derives from the service and the project, over HTTPS, with a certificate.

**13** [DG-01 builds: inside the service, then around it]
So what you saw is two halves. Inside the service there are your components, and a runtime built on Apache Pekko that supplies persistence, distribution and scheduling. Around the services there's a control plane and an operator, which deploy and operate them on Kubernetes. And the same code ran on the laptop and in the cluster, with nothing changed between the two.

**14** [end card: Q1, X1]
To do this yourself, start with installing the tools, which is the next video. And if you'd like ankka explained in two minutes, that's the other one. This was ankka 0.20.0.

## Cut points (shorts)
- S-01: beats 10 to 12, "one descriptor to `Ready` to HTTPS", 45 s, vertical: terminal zoom then AN-03's tall frame.
- S-02: beats 7 to 9, "write, read, refuse, trace", 40 s.

## Tangents
- Why the console refuses to run a command (Q3).
- Why `Ready` waits for cluster membership (X7).

## Pinned comment
```
brew install thinkmorestupidless/tap/ankka
ankka init orders && cd orders
sbt test
sbt schema && docker compose up -d && sbt run
ankka local console
sbt Docker/publishLocal && kind load docker-image orders:latest --name ankka
ankka services apply -f service.json && ankka services list
ankka services expose orders
curl --cacert ~/.ankka/local-ca.crt https://orders-checkout.127.0.0.1.sslip.io:8443/items/i1
```
Recorded with ankka 0.20.0. The local platform used here is set up in episode 6.
