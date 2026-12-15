# Q6: Deploy to a local platform

Tier: quickstart 6. Length: 10:00. Pairs with `docs/get-started/deploy-locally.md`. Names next: Q7.
Names why: X6.
Takeaway: the descriptor is the whole deployment; the platform supplies the database, the address
and the cluster, and reports `Ready` only when it is true.
Starts from: Q4's service committed; no kind cluster named `ankka`; `~/.ankka/config.json` moved
aside; the ankka repository checked out beside the project.
Visuals: CD-01, SC-09, SC-10, SC-11, SC-12, SC-13, DG-07, DG-16, AN-03, CD-02, CD-03, CD-04.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | SC-12: `curl` the HTTPS hostname, the item returned | By the end, the orders service is deployed on an ankka platform running in a kind cluster on this machine, exposed over HTTPS, and you have read its logs, restarted it and read who did what. Ten minutes of video; about twenty of wall clock, most of it waiting. |
| 2 | CD-01 | |
| 3 | CD-02 "Create the platform"; SC-09: `kind create cluster --name ankka --config kustomization/kind.yaml`, then `./kustomization/deploy-local.sh`, time-lapse with counter | From the ankka repository: create the cluster from this config, because it publishes the gateway's ports, 8080 and 8443, and kind can only do that at creation. Then the deploy script. It installs what the platform stands on: CloudNativePG for databases, cert-manager for certificates, Envoy Gateway for routing, Keycloak for identity. It builds the platform's images, loads them, deploys the operator and the control plane, and makes a development user, `dev`. Eleven minutes here. It refuses any kubectl context other than `kind-ankka`, so it can never touch a real cluster by accident. |
| 4 | CD-02 "Point the CLI at it"; SC-10: `ankka config set url`, `ankka config set ca ~/.ankka/local-ca.crt` | Tell the CLI where the control plane is and where the local certificate authority's root is. Nothing on your machine is asked to trust it, and there is no option to skip verification. |
| 5 | SC-10: `ankka login`, cut to `ankka whoami` | `ankka login` prints an address and a code. Sign in as `dev`. The CLI saves a renewable login for this control plane. |
| 6 | SC-10: `organizations create acme`, `projects create checkout -O acme`, `config set project checkout` | A service lives in a project, and a project belongs to an organization. Set the project once. |
| 7 | CD-02 "Build and load"; SC-11: `sbt Docker/publishLocal`, `kind load docker-image orders:latest --name ankka` | Build the image into Docker, then copy it into the cluster. The local platform has no registry; `kind load` puts the image on the node, and the platform runs with `IfNotPresent`. |
| 8 | CD-02 "Apply"; SC-11: `service.json` on screen | The template made the descriptor: a name, an image, the runtime version the service was built against. The platform refuses a version outside its supported range. |
| 9 | SC-11: `ankka services apply -f service.json`, `ankka services list` showing `UpdateInProgress 0/1` | Apply it. Applying records the desired state and returns; it waits for nothing. |
| 10 | AN-03 over DG-07: the pill to `Ready`; SC-11: `list` again, `Ready 1/1` | A minute later. The platform gave the service a Postgres database of its own with ankka's schema applied, an address inside the cluster, and a cluster of instances. It reports `Ready` only once the instance has joined that cluster and bound its HTTP port. |
| 11 | SC-11: `ankka services get orders` | `get` shows the full status, including the database the platform provisioned and a `detail` line that says why something is not yet `Ready`. |
| 12 | CD-02 "Expose"; SC-12: `ankka services expose orders`; DG-16 | Expose it. The hostname is derived: service, hyphen, project, dot, base domain. One label deep, so one wildcard certificate covers every service. |
| 13 | SC-12: `curl --cacert ~/.ankka/local-ca.crt -XPOST https://orders-checkout.127.0.0.1.sslip.io:8443/items/i1 ...`, then the read | Write and read over HTTPS. `127.0.0.1.sslip.io` is public DNS that resolves to your machine, so nothing is configured. |
| 14 | CD-02 "Operate"; SC-13: `ankka services logs orders` | The logs. |
| 15 | SC-13: `ankka services restart orders`, `list` with `GEN 2` | A restart. The generation went up by one: every apply and every restart does that, and every status report says which generation it describes, so a late report about an old deployment can never overwrite a newer one. |
| 16 | SC-13: `ankka services history orders` | History: who did what, when, as which user. |
| 17 | CD-04: Q7 "Your first interface", X6 | Next, an interface: a web app from the template, run beside this service and deployed as a web-hosted service with the backend mounted under its own address. How the control plane and the operator keep the status honest is the explainer. |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 810 words; ten minutes of video, with
the platform coming up and the service starting time-lapsed. Talk around it where the take needs it;
the transcript of what was actually said replaces this. Everything typed is from `deploy-locally.md`
at 0.20.0 and runs against a kind cluster on this machine; no real installation appears.

**1** [SC-12: curl the HTTPS hostname, the item returned]
By the end of this, the orders service is deployed on an ankka platform running in a kind cluster on this machine, exposed over HTTPS, and you have read its logs, restarted it and read who did what. Ten minutes of video. Most of the real time is waiting.

**2** [title card]

**3** [CD-02 "Create the platform"; kind create cluster, then deploy-local.sh; hold: the edit time-lapses this]
From the root of the ankka repository, two commands. First the cluster, from this config file. It publishes the gateway's ports on your machine, 8080 and 8443, and kind can only do that when a cluster is created. Then the deploy script. It installs what the platform stands on. CloudNativePG for databases. cert-manager for certificates. Envoy Gateway for routing. Keycloak for identity. It builds the platform's images, loads them into the cluster, and deploys the operator and the control plane. It makes a development user called dev, and it writes the local certificate authority's root to a file under your home directory. The first run takes several minutes. Two refusals are built in. It refuses a cluster without those ports. And it refuses any kubectl context other than kind-ankka, so it can never touch a real cluster by accident.

**4** [CD-02 "Point the CLI at it"; ankka config set url, ankka config set ca]
Tell the command-line tool two things. Where the control plane is. And where the local root certificate is. It trusts the platform because you told it where the root is. Nothing else on your machine is asked to trust it, and there is no option to skip verification. The address ends in sslip.io. That is public DNS that resolves any name ending in an address to that address, so nothing on your machine is configured.

**5** [ankka login; cut to ankka whoami]
Log in. It prints an address and a code. Open the address, enter the code, sign in as dev. The tool saves a renewable login for this control plane, and whoami shows who you are.

**6** [organizations create acme, projects create checkout, config set project checkout]
A service lives in a project, and a project belongs to an organization. Make one of each. Then set the project once, so you never pass it on a service command again.

**7** [CD-02 "Build and load"; sbt Docker/publishLocal, kind load docker-image; hold: the edit time-lapses this]
In the orders project now. Build the image into your local Docker, then copy it into the cluster. The local platform has no image registry. kind load puts the image on the cluster's node, and the platform runs everything with pull policy IfNotPresent, so the node uses the loaded image rather than trying to pull it.

**8** [CD-02 "Apply"; cat service.json]
The template wrote the descriptor. A name. An image. And runtime, the ankka version the service was built against, which the template filled in from the version it was created with. The platform refuses a version outside its supported range. That is the whole file.

**9** [ankka services apply, ankka services list showing UpdateInProgress 0/1]
Apply it. The command returns at once. The list says UpdateInProgress, zero of one instance.

**10** [AN-03 over DG-07, the pill turning to Ready; list again, Ready 1/1; hold: the edit time-lapses this]
A minute later, Ready. Look at what the descriptor did not say. Nothing about a database, nothing about ports. The platform gave the service a Postgres database of its own with ankka's schema applied, an address inside the cluster, and a place in its own cluster of instances. And it reports Ready only once the instance has joined that cluster and bound its HTTP port.

**11** [ankka services get orders]
get shows the full status, including the database the platform provisioned.

**12** [CD-02 "Expose"; ankka services expose orders; DG-16]
A service is private by default. Reachable inside the cluster and nowhere else. Exposing it is a separate decision. The hostname is derived by the platform: the service name, a hyphen, the project, then the base domain. One thing to hold onto. Exposure changes who can reach an endpoint, not who is allowed to call it. The template's endpoint allows everyone, which is fine here and means anyone on the internet on a real installation. Decide each endpoint's access rule before you expose it.

**13** [curl -XPOST with the local root, then the read]
Write an item and read it back, over HTTPS, with the local root. The deployed service has its own, empty database, so the item is written first.

**14** [CD-02 "Operate"; ankka services logs orders]
The logs. The tool reads what Kubernetes holds for the service's instances at the moment you ask. It is not a log store. No search, and nothing kept beyond the current and the previous container.

**15** [ankka services restart orders, then list]
A restart replaces every instance, one at a time. Each new instance joins the running cluster and takes over its share of entities before an old one stops, so the address keeps answering throughout. And the item is the same item. Its events are in the service's database, not in the instance.

**16** [ankka services history orders]
History. Every change to a service is recorded with who asked for it and when. The apply, the expose, the restart. The control plane keeps its own state as event sourced entities, so its journal is the audit trail.

**17** [end card: Q7 Your first interface; X6 Desired and observed state]
Next, an interface. A web app from the template, run beside this service on your machine, then deployed as a web-hosted service with the backend mounted under its own address. How the control plane and the operator keep that status line honest is the explainer.

## Cut points (shorts)
- S-11: beats 8 to 10, "a descriptor is a name, an image and a version; everything else the platform decides", 45 s.
- S-12: beat 15, "why the generation number exists", 30 s.
- S-13: beat 3's refusal line, "the deploy script refuses any context but `kind-ankka`", 20 s.

## Tangents
- Networking and TLS when a resolver blocks sslip.io: description.
- A Python service's descriptor (`hosting: process`, `protocol`): L1.

## Pinned comment
```
# from the ankka repository
kind create cluster --name ankka --config kustomization/kind.yaml
./kustomization/deploy-local.sh                 # or: just up
ankka config set url https://api.127.0.0.1.sslip.io:8443
ankka config set ca ~/.ankka/local-ca.crt
ankka login                                     # dev / dev
ankka whoami
ankka organizations create acme --name "Acme Corp"
ankka projects create checkout --name Checkout -O acme
ankka config set project checkout
# from the orders project
sbt Docker/publishLocal
kind load docker-image orders:latest --name ankka
ankka services apply -f service.json
ankka services list
ankka services get orders
ankka services expose orders
curl --cacert ~/.ankka/local-ca.crt -XPOST https://orders-checkout.127.0.0.1.sslip.io:8443/items/i1 \
  -H 'content-type: application/json' -d '{"name":"Widget","count":3}'   # the deployed service has its own, empty database
curl --cacert ~/.ankka/local-ca.crt https://orders-checkout.127.0.0.1.sslip.io:8443/items/i1
ankka services logs orders
ankka services restart orders
ankka services history orders
```
Recorded with ankka 0.20.0. The platform needs several gigabytes of memory for Docker.
