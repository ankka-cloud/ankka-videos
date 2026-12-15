# Q8: The same commands against a cloud installation

Tier: quickstart 8. Length: 8:00. Pairs with `docs/platform/install-gke.md`,
`docs/deploy/deploy-a-service.md`, `docs/deploy/expose.md`, `docs/deploy/custom-hostnames.md`,
`docs/operate/console.md`. Names next: Q9. Names why: X7.
Takeaway: the local platform is the same platform; against a cloud installation the only
differences are where the image comes from and that the hostname is public.
Starts from: an ankka installation on GKE, reachable, with a base domain set up for recording
(a stand-in domain or blurred). Logged out. No project. The `orders` image pushed to a registry
the installation can pull from, off camera, and named in a second descriptor.
Visuals: CD-01, SC-15, DG-14, DG-08, AN-04, CD-02, CD-04.

What never appears: the real base domain of a private installation, any token, the Keycloak
sign-in page beyond its result. See `plan/production.md`.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | SC-15: `curl https://orders-checkout.<base>/items/i1` from a phone's hotspot, or a browser | The orders service answering on the public internet, from a cluster on Google Kubernetes Engine. Here is how little changed from the laptop. |
| 2 | CD-01 | |
| 3 | DG-14: the laptop region and the cloud region, one command between them | The local platform was the same platform, with three local choices: images loaded into the node rather than pulled, certificates from a certificate authority inside the cluster, and a base domain that resolves to your machine. A cloud installation makes the other choice on all three. Installing one is the platform documentation's job, "Install on GKE"; this episode uses one that exists. |
| 4 | CD-02 "Point the CLI at it"; SC-15: `ankka config set url https://api.<base>`, `ankka login`, `ankka whoami` | The CLI needs the address. No certificate authority this time: the installation's certificates are public. Log in. |
| 5 | SC-15: `organizations create`, `projects create`, `config set project` | An organization and a project, as before. |
| 6 | CD-02 "The image"; SC-15: `service.json` with `"image": "ghcr.io/<owner>/orders:0.1.0"` | The one real difference. The cluster pulls the image from a registry, so the descriptor names a registry image instead of `orders:latest`. How the image got there is the CI episode; here it was pushed by hand. |
| 7 | SC-15: `ankka services apply -f service.json`, `list` to `Ready` | Apply. `UpdateInProgress`, then `Ready`. The same database provisioning, the same cluster membership, the same honest status. |
| 8 | SC-15: `ankka services expose orders`, `curl` the public hostname without `--cacert` | Expose. The hostname is public DNS now, and the certificate is one a browser trusts, so no `--cacert`. |
| 9 | SC-15: the descriptor with `"instances": 3` (or the field the descriptor uses), `apply`, `list` showing `1/3`, `2/3`, `3/3`; AN-04 cut in | Three instances. The service forms one cluster across them; entities are spread by id; readiness means membership. Watching a rollout do this without downtime is the clusters explainer. |
| 10 | SC-15: the deployed console at `console.<base>`, the service's page | The installation's console, at `console.` and the base domain: organizations, projects, members, deploy tokens, and every service's status, logs and history, without the CLI. |
| 11 | SC-15: `ankka services hostnames add orders shop.example.test` (the custom hostname command as the CLI names it), the DNS record shown abstractly | A custom hostname, if you want your own name on it: one command, and a DNS record the CLI tells you to make. |
| 12 | CD-04: Q9 "Deploy from CI", X7 | Next, let a GitHub workflow do the build, the push and the deploy with its own credential. How instances form a cluster and what a rollout does is the explainer. |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 740 words, six minutes at the
reading pace in `plan/production.md`; the holds make up the rest. Talk around it where the take needs it;
the transcript of what was actually said replaces this. The installation's real address never appears
or is spoken: say "the installation" and "your domain".

**1** [curl against the public hostname, from a phone's hotspot or a browser]
The orders service, answering on the public internet, from a cluster on Google Kubernetes Engine. This is how little changed from the laptop.

**2** [title card]

**3** [DG-14: the laptop region and the cloud region, one command between them]
The local platform you used two episodes ago is the same platform. It made three choices that suit a laptop. Images were loaded into the node instead of pulled from a registry. The certificate came from an authority created inside the cluster. And the base domain resolved to your own machine. A cloud installation makes the other choice on all three: a registry, a public certificate authority, and a real domain. Installing one is the platform documentation's job. Install on a cloud cluster, and then Install on GKE for what is Google's. This episode uses one that already exists.

**4** [CD-02 "Point the CLI at it"; config set url, login, whoami]
First the CLI needs the address. The control plane answers at api, dot, your domain. No certificate authority to set this time, because the installation's certificate comes from a public authority and your machine already trusts it. Log in. The browser opens the installation's identity provider, you sign in, and whoami says who the control plane thinks you are.

**5** [organizations create, projects create, config set project]
An organization and a project, as before. The project's id is permanent and it becomes part of every exposed service's address, so choose it with that in mind.

**6** [CD-02 "The image"; service.json naming a registry image]
Here is the one real difference. The cluster pulls the image, so the descriptor names an image in a registry, with a version tag, instead of orders latest loaded by hand. How the image gets to the registry is the next episode. Here I pushed it before recording. If the registry needs a login, you register one credential for the project, once. A package on GitHub's registry is private by default, so either make it public or register a token that can read packages.

**7** [services apply, then list, to Ready; hold: the edit time-lapses this]
Apply. It validates the descriptor, records it, and returns. UpdateInProgress, and then Ready. The same database provisioned for the service, the same cluster of instances forming, the same status. Ready means every instance has joined the service's cluster and bound its port. Nothing in the descriptor about databases, ports or namespaces. The platform decides those.

**8** [services expose, then curl the public hostname with no --cacert]
Expose. The hostname is the service name, a hyphen, the project, under your domain. It is public DNS now, and the certificate is one a browser trusts, so curl needs nothing extra. Plain HTTP to the same name is redirected to HTTPS. There is no HTTP-only mode anywhere.

**9** [the descriptor with minInstances 3; apply; list showing 1/3, 2/3, 3/3; AN-04 cut in; hold: the edit time-lapses this]
Three instances. The count is minInstances, under resources, in the descriptor, and it is honoured as a fixed count. Apply, and watch. One of three. Two of three. Three of three. The instances form one cluster. Entities are spread across them by id, and each lives on exactly one instance at a time. An instance counts as ready only once it has joined the cluster, so readiness means membership. Use an odd number: three instances survive the loss of one, and two cannot. What a rollout does to a running cluster is the clusters explainer.

**10** [the installation's console, the service's page]
The installation has a console too, at console, dot, your domain. It acts as you, through the same API the CLI uses. Organizations, projects, members and deploy tokens. And for every service, its state, its logs and its history, without the CLI. The state here is always what the control plane reported, never what the page expected.

**11** [services hostnames add, the DNS records shown abstractly]
If you want your own name on the service, add a custom hostname. Two DNS records at your provider. A TXT record that proves the project may use the name, which the platform reads once, and a CNAME pointing the name at the derived hostname. The first add is refused until the proof record exists, and the refusal tells you what to create. Within a few minutes the service answers at your name, with its own certificate, and still at the derived one.

**12** [end card]
Next, let a GitHub workflow do the build, the push and the deploy, with a credential of its own. And for how instances form a cluster and what a rollout does to it, the clusters explainer.

## Cut points (shorts)
- S-15: beats 3 and 6 to 8, "the laptop and the cloud: one line changed", 45 s.
- S-16: beat 9, "`1/3`, `2/3`, `3/3`: readiness means membership", 30 s.

## Tangents
- Workload Identity and buckets in Google Cloud Storage (`install-gke.md`): a platform episode outside this series.
- Scaling and rolling updates in depth: `docs/deploy/scaling-and-rollouts.md`.

## Pinned comment
```
ankka config set url https://api.<your base domain>
ankka login
ankka organizations create acme --name "Acme Corp"
ankka projects create checkout --name Checkout -O acme
ankka config set project checkout
# service.json names a registry image, e.g. ghcr.io/<owner>/orders:0.1.0
ankka services apply -f service.json
ankka services list
ankka services expose orders
```
Installing the platform on GKE: docs/platform/install-gke.md. Recorded with ankka 0.20.0.
