# X6: Desired and observed state

Tier: explainer. Length: 6:00. Pairs with `docs/concepts/control-plane.md`. Seen in: Q6, Q9.
Names next: X7.
Takeaway: the control plane records what you asked for as a generation; the operator makes the
cluster match it; the status you read says which generation it describes and whether it was
confirmed, so a stale `Ready` can never look like a live one.
Visuals: CD-01, DG-07, AN-03, CD-04.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | `ankka services list` with `Ready (unconfirmed)` | This word exists because of one mistake the platform refuses to make. |
| 2 | CD-01 | |
| 3 | DG-07 station one: the descriptor, generation 1 | You apply a descriptor. The control plane records it as the service's desired state and stamps it with a generation. Applying returns at once; it waits for nothing. |
| 4 | DG-07 station two: the control plane, "an ankka application" | The control plane is itself an ankka application: organizations, projects and services are entities; Keycloak authenticates and the organization entity authorises. It projects the desired state into one Kubernetes resource per service, an `AnkkaService`. |
| 5 | DG-07 station three: the operator, "not an ankka application" | An operator in the cluster watches those resources and owns everything below them: the namespace, the database from CloudNativePG, the certificates, the deployment, the routes. It is deliberately not an ankka application and depends on nothing of the control plane, so "the operator cannot reach into the control plane" is a build-level fact. |
| 6 | AN-03: status flows back, the pill goes `UpdateInProgress` to `Ready`, generation 1 on the status | The operator reports what it observes, and the report names the generation it describes. `Ready` means every instance has joined the service's cluster and bound its port; the lifecycle states are a page. |
| 7 | DG-07: a second apply, generation 2, an old report with generation 1 arriving late and being dropped | Every apply and every restart raises the generation. A late report about generation one can never overwrite the status of generation two. That is why the number exists. |
| 8 | DG-07: the link to the cluster dashed out, the status greyed, the pill `Ready (unconfirmed)` | And when the control plane cannot reach the cluster, it restates what it last knew and marks it unconfirmed. A stale `Ready` that looks identical to a live one is exactly the mistake the field prevents. When a resource exists but no operator has ever reported on it, the status says so, which is how a missing operator shows itself. |
| 9 | the `detail` line from `ankka services get` | The `detail` line says why: what the platform is waiting for, or what went wrong. |
| 10 | a text card: "what reconciliation does not do" | What reconciliation does not do: it never deletes a database, it never destroys state, and it does not restart your instances for anything but a change of image or configuration, or an explicit restart. |
| 11 | DG-07: a deploy token card at the descriptor end | A CI job deploys through the same path, holding a deploy token, which is a member of one project and nothing more, and cannot manage tokens, including itself. The history records who applied each generation, person or token. |
| 12 | CD-04: X7, Q6 | Next, how instances form a cluster and what a rollout does. To watch a descriptor become `Ready`, episode six of the quickstart series. |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 680 words, five and a half minutes
at the reading pace in `plan/production.md`. Talk around it where the take needs it; the transcript of
what was actually said replaces this.

**1** [services list with Ready (unconfirmed)]
This word exists because of one mistake the platform refuses to make.

**2** [title card]

**3** [DG-07 station one: the descriptor, generation 1]
You apply a descriptor. The control plane records it as the service's desired state and stamps it with a generation. Apply validates the descriptor, persists it, and returns. It waits for nothing to start. That is deliberate. Asking for something and reaching it fail independently. A cluster you cannot reach is a reconciliation problem, not a lost request, and the apply is honoured as soon as the cluster can be reached again.

**4** [DG-07 station two: the control plane, "an ankka application"]
The control plane is built from the same components as the services it runs. Organizations, projects and services are event sourced entities. The listings are views. The API is a set of HTTP endpoints. The journal of a service's entity is its audit trail. Every apply, pause, restart, expose and delete is an event that records who asked and when, and that is what services history reads back. The service entity never talks to Kubernetes itself. A command handler that did I O could not be replayed, and the journal would stop being a faithful record. Instead the control plane projects the desired state into one Kubernetes resource per service, an AnkkaService.

**5** [DG-07 station three: the operator, "not an ankka application"]
An operator inside the cluster watches those resources and owns everything below them. The deployment, the service account and its role, the in-cluster service, the database, and the route when the service is exposed. That resource is the only thing the two sides share, and neither can reach into the other. The operator is deliberately small and depends on nothing but Kubernetes, so it keeps working while other things are broken. And the control plane holds no credential that could create a workload.

**6** [AN-03: status flows back, the pill goes UpdateInProgress to Ready, generation 1 on the status]
The operator writes what it sees into the resource's status, and the control plane folds that back into the service entity as an observation. An observation records the lifecycle, the ready and desired instance counts, a detail message, the state of the database, and which generation it describes. Two decisions people make directly win over any report. A service you paused reads Paused, and one whose organization is disabled reads Suspended, whatever the cluster said last.

**7** [DG-07: a second apply, generation 2, an old report with generation 1 arriving late and dropped]
Every apply raises the generation, and so does a restart, because a restart asks for new instances even when the descriptor has not changed. Now a slow report about generation one arrives after you applied generation two. It is dropped, and it cannot overwrite the newer state. That check happens where events are applied, not where commands are handled, so replaying the journal drops the same report every time. An observation identical to the one already recorded is refused too. The platform reconciles on a timer, and without that rule a service that never changes would grow its journal forever.

**8** [DG-07: the link to the cluster dashed out, the status greyed, Ready (unconfirmed)]
When the control plane cannot reach the cluster, it restates what it last knew and marks it unconfirmed. A stale Ready that looks identical to a live one is exactly the mistake this field prevents. And when a resource exists but no operator has ever reported on it, the status says so. That is how a missing or broken operator shows itself.

**9** [the detail line from services get]
The detail line says why. What the platform is waiting for, or what went wrong.

**10** [a text card: "what reconciliation does not do"]
Three things reconciliation does not do. It does not autoscale. minInstances is a fixed count, and the max and target fields are stored but nothing acts on them. It does not transact across entities. A check like a project with services cannot be deleted is made from a view, so it catches mistakes rather than enforcing a constraint. And it does not respect changes made behind its back. Scale a deployment with kubectl and the operator reverts it on its next pass, because the resource still says otherwise. To take a service down, pause it.

**11** [DG-07: a deploy token card at the descriptor end]
A CI job deploys through the same path, holding a deploy token. The history records who applied each generation, person or token, and the two are kept apart.

**12** [end card]
Next, how instances form a cluster and what a rollout does. To watch a descriptor become Ready for real, episode six of the quickstart series.

## Cut points (shorts)
- S-33: beats 7 and 8, "why `Ready (unconfirmed)` exists", 40 s.
- S-34: beat 5, "the operator is deliberately not an ankka application", 25 s.

## Tangents
- The control plane's own entities and authorisation rules: `concepts/tenancy-and-access.md`.

## Pinned comment
Docs: concepts/control-plane.md, reference/lifecycle-states.md. Recorded with ankka 0.20.0.
