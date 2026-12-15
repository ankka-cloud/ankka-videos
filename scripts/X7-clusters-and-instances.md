# X7: Clusters and instances

Tier: explainer. Length: 6:00. Pairs with `docs/concepts/clustering.md`. Seen in: Q8.
Names next: X8.
Takeaway: a service's instances form one cluster that shares one set of entities and one
journal; readiness means membership; a rollout adds a new instance, hands entities over, then
removes an old one.
Visuals: CD-01, DG-08, AN-04, SC-22, CD-04.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | SC-22: an item written on `:9000`, read on `:9001` | Two processes on one laptop. Write on one port, read on the other. They are one service. |
| 2 | CD-01 | |
| 3 | SC-22: the two terminals, `ANKKA_CLUSTER_PORT=17355 sbt run` and the seed-node variant | Two copies of the orders service, the second told where the first is. They form a cluster. Both share one set of entities, sharded across them by id, and one journal. The service you run locally with one `sbt run` is a real single-node cluster, on the same code path. |
| 4 | DG-08: three instances, entity dots spread | Deployed, the instances find each other through Kubernetes, and in Kubernetes every port is mutual TLS with certificates from cert-manager, the caller read from its certificate. Each entity lives on exactly one instance at a time; a command for it is routed there. No locks, because there is nothing to contend. |
| 5 | DG-08: the `/ready` probe on an instance | An instance reports ready only when it has joined the cluster and every part of the runtime agrees, the HTTP server once it has bound its port. Traffic reaches an instance only once it is ready, so a request never lands on a node still joining. Readiness is membership, not health: it does not call your routes. There is no liveness probe, because entities rebuild from their journals and restarting a pod for a slow garbage collection costs more than the pause did. |
| 6 | AN-04: a fourth instance joins, entities hand over, an old one leaves | A rollout adds one new instance, never removing an old one first. It joins the existing cluster, entities are handed to it, and only then is an old instance stopped. At one instance the same thing happens: the new pod joins the old pod's cluster, takes its entities, the old pod leaves. |
| 7 | AN-04 held; a text card with the limitation | Honestly: a query lost while its entity moves is sent again; a command lost the same way is not, and times out. The limitations page says so. |
| 8 | DG-08: an instance leaving, a five-second counter | Before an instance shuts down, it waits five seconds while still serving, because Kubernetes takes a moment to stop routing to a leaving pod. |
| 9 | DG-08: instances three to four, nothing else moves | Changing only the instance count rolls nothing: three to four adds one pod and leaves three running. Only a restart replaces running instances without a change of image or configuration. |
| 10 | DG-08: a partition, the split-brain resolver | A partition is resolved so that one side keeps the cluster and the other stands down; what protects the cluster is on the docs page. One instance is the default, because for most services it is enough and the journal is what makes it safe. |
| 11 | CD-04: X8, Q8 | Next, what the runtime is built on. To watch `1/3`, `2/3`, `3/3` on a real installation, episode eight. |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 640 words, five and a quarter minutes at the
reading pace in `plan/production.md`. Talk around it where the take needs it; the transcript of what
was actually said replaces this.

**1** [SC-22: an item written on :9000, read on :9001]
Two processes on one laptop. Write on one port, read on the other. They are one service.

**2** [title card]

**3** [SC-22: the two terminals, the fixed cluster port and the seed-node variant]
Two copies of the orders service. The first has its cluster port fixed, and the second is told that address as its seed. They form a cluster. Both share one set of entities and one journal. Every ankka service runs this way. The instances are not independent copies behind a load balancer. They are members of one cluster, and the service you run locally with a single sbt run is a cluster of one, on the same code path as a service with five.

**4** [DG-08: three instances, entity dots spread]
Each entity, workflow and agent session lives on exactly one instance at a time, chosen by its id. A request arriving at any instance is routed to the one that holds the entity, so the caller never needs to know where that is. Because there is only ever one live copy, there is only one writer to an entity's journal, and its commands are processed one at a time. Background work runs once too. The timer sweeper and the projections behind views run on exactly one member, and another takes over when it leaves. Deployed, the instances find each other through the Kubernetes API. Every port between them is mutual TLS, with a certificate issued for the service, and a node accepts a peer only if its certificate names the same service.

**5** [DG-08: the /ready probe on an instance]
An instance reports ready only when it has joined its service's cluster and every part of the runtime agrees. The HTTP server agrees once it has bound its port. Traffic reaches an instance only once it is ready, so a request never lands on a node that is still joining. Readiness is membership, not health. It calls none of your routes. And there is no liveness probe, because entities rebuild from their journals, and restarting a pod for a slow garbage collection costs more than the pause did.

**6** [AN-04: a fourth instance joins, entities hand over, an old one leaves]
A rollout adds one new instance at a time, and never removes an old one first. The new instance joins the existing cluster, entities are handed over to it, and only then is an old instance stopped. This holds at one instance too. The new pod joins the old pod's cluster, takes its entities, and the old pod leaves.

**7** [AN-04 held; a text card with the limitation]
One honest limit. A query lost while its entity moves is sent again, so a reader sees no failed request. A command lost the same way is not sent again. It times out. The limitations page says so.

**8** [DG-08: an instance leaving, a five-second counter]
Before an instance begins shutting down, it waits five seconds while still serving. Kubernetes takes a moment to stop routing to a pod that is leaving, and the wait covers that moment, so nothing is sent to a port that has already closed.

**9** [DG-08: instances three to four, nothing else moves]
Changing only the instance count rolls nothing. Three to four adds one pod and leaves the three running. Only a restart replaces running instances without a change of image or configuration.

**10** [DG-08: a partition, the split-brain resolver]
When an instance crashes, the others notice, remove it, and take over its entities, which rebuild from their journals. The survivors wait about twenty seconds of silence first, so an entity the crashed instance held answers again within about a minute. When the network splits the cluster, only one part may carry on, or both would believe they own the same entities. ankka resolves it by majority. The side with more than half of the members stays up and the rest shut down, and Kubernetes restarts them so they rejoin cleanly. So use an odd number. Three survive the loss of one. Two leave one on each side, neither a majority, and both stop. One instance has no partition to survive, and one is the default.

**11** [end card]
Next, what the runtime is built on. To watch one of three, two of three, three of three on a real installation, episode eight.

## Cut points (shorts)
- S-35: beats 1 and 3, "two terminals, one service", 30 s.
- S-36: beat 5, "readiness is membership, not health; there is no liveness probe", 35 s.

## Tangents
- The move to mutual TLS, the one deployment that is not rolling: `deploy/upgrading.md`.
- Replicated entities across installations: `concepts/replicated-entities.md`, a later explainer.

## Pinned comment
```
ANKKA_CLUSTER_PORT=17355 sbt run
ANKKA_CLUSTER_SEED_NODES=pekko://ankka@127.0.0.1:17355 ANKKA_HTTP_PORT=9001 sbt run
```
Docs: concepts/clustering.md, deploy/scaling-and-rollouts.md. Recorded with ankka 0.20.0.
