# Q7: Your first interface

Tier: quickstart 7. Length: 7:00. Pairs with `docs/get-started/first-interface.md`. Names next: Q8.
Names why: X4 (web hosting is a hosting mode of a service, not a component).
Takeaway: an interface is a web-hosted service: a static app, a small server, and a descriptor
whose mounts put a backend under its own address; a request under a mount never reaches your
server.
Starts from: Q6 finished: the local platform up, logged in, project set; `orders` deployed and
exposed. Node.js 24 installed.
Visuals: CD-01, SC-14, DG-17, CD-02, CD-04.

Note: the template mounts a service named `backend`. The clean take deploys `orders` a second time
as `backend` (a second descriptor with `"name": "backend"`) so the mount resolves, or edits the
mount to `orders`. Decide before the rough take; the docs page allows either.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | SC-14: the browser at the interface's HTTPS hostname, showing what the backend answered | By the end, a web interface from the template is deployed as a web-hosted service, with the orders service mounted under `/api` at the interface's own address. Seven minutes. |
| 2 | CD-01 | |
| 3 | CD-02 "Start from the template"; SC-14: `ankka init shop-web --language web`, `npm install`, `npm test` | The web template: a React app built by Vite, a small server that serves it, and a descriptor. Eight tests, green from the start. |
| 4 | SC-14: `service.json` with `"hosting": "web"` and the mount | The descriptor says how the platform runs it: hosting web, and a mount: path `/api`, service `backend`. |
| 5 | CD-02 "Run it beside a service"; SC-14: `ankka local web --service backend=http://127.0.0.1:9000 -- npm run dev` | Run any ankka service on your machine and name it `backend` for the interface, then run the interface behind the same proxy a cluster runs. |
| 6 | SC-14: the browser on 3000; DG-17 builds beside it | The page shows two things: what `backend` answered under the mount, and what it answered the server's own call through the calling address. A request under `/api` never reaches your server. The proxy passes it to `backend` with `/api` removed. |
| 7 | CD-02 "Deploy it"; SC-14: `npm run build`, `docker build -t shop-web:latest .`, `kind load`, `ankka services apply -f service.json` | Build, load, apply. The same three steps as a backend. |
| 8 | SC-14: `ankka services get shop-web`: `hosting web`, `database none`, `callers the internet`, `mounts /api → backend (no service)` | No database: an interface has nothing durable. Callers: the internet. And the mount says `no service` until a service named `backend` exists in the project; a request under it answers 503 until then. |
| 9 | SC-14: deploy `orders` as `backend` (or edit the mount), `apply` again, `get` shows the mount resolved | Give it one. A mount changes without a new image: apply the descriptor again. |
| 10 | SC-14: `ankka services expose shop-web`, the browser at the hostname | Expose it and open it. The interface at its hostname; the backend under `/api` at the same hostname, with its own certificate and its own route behind the proxy. |
| 11 | CD-04: Q8 "The same commands against a cloud installation", X4 | Next, the same commands against a real installation on Google Kubernetes Engine. Where web hosting sits among the ways a service can be hosted is the components explainer. |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 350 words, seven minutes. The commands
are `first-interface.md` at 0.20.0, in its order. Talk around it where the take needs it; the
transcript of what was actually said replaces this.

**1** [SC-14: the browser at the interface's HTTPS hostname, showing what the backend answered]
By the end of this, a web interface from the template is deployed as a web-hosted service, with the orders service mounted under slash api at the interface's own address. Seven minutes.

**2** [title card]

**3** [CD-02 "Start from the template"; ankka init shop-web --language web, cd, npm install, npm run typecheck, npm test]
The web template. ankka init with language web writes a project: a React app built by Vite, a small server that serves it, and a descriptor. Install, type-check, test. Eight tests, green from the start.

**4** [service.json: hosting web and the mount]
The descriptor says how the platform runs it. Hosting: web. And one mount: the path slash api, the service called backend. That is what makes it a web-hosted service rather than a backend of its own.

**5** [CD-02 "Run it beside a service"; ankka local web --service backend=http://127.0.0.1:9000 -- npm run dev]
Run any ankka service on your machine and name it backend for the interface. Here it is orders, on port 9000. Then run the interface behind the same proxy a cluster runs. It prints the mount, and the address it is serving on.

**6** [the browser on localhost 3000; DG-17 builds beside it]
The page shows two things. What backend answered a request under the mount. And what it answered the server's own call, at the calling address, through slash summary. A request under slash api never reaches your server. The proxy passes it to backend with slash api removed.

**7** [CD-02 "Deploy it"; npm run build, docker build, kind load, ankka services apply]
Deploying it is the same three steps as a backend. Build the image. Load it into the cluster. Apply the descriptor.

**8** [ankka services get shop-web: hosting web, database none, callers the internet, mounts /api → backend (no service)]
Read the status. Hosting web. Database: none. An interface has nothing durable. Callers: the internet. And the mount says no service, because nothing called backend is deployed in this project yet. A request under it is answered 503 until there is.

**9** [deploy orders as backend, or edit the mount to orders; apply again; get shows the mount resolved]
Give it one. Deploy your backend under the name backend, or change the mount in the descriptor to the name of a service you have, and apply again. A mount changes without a new image.

**10** [ankka services expose shop-web; the browser at the hostname]
Expose it and open the hostname it prints. The interface at its own address, and the backend under slash api at the same address. The backend itself is never exposed.

**11** [end card: Q8 The same commands against a cloud installation; X4 Components]
Next, the same commands against a real installation on Google Kubernetes Engine. Where web hosting sits among the ways a service can be hosted is the components explainer.

## Cut points (shorts)
- S-14: beats 4 and 6, "a mount: `/api` to `backend`, and your server never sees it", 35 s.

## Tangents
- The proxy's rules and `proxy-core`: `docs/deploy/web-hosting.md`, not this series.
- Custom hostnames: Q8.

## Pinned comment
```
ankka init shop-web --language web && cd shop-web
npm install && npm test
ankka local web --service backend=http://127.0.0.1:9000 -- npm run dev     # http://localhost:3000
npm run build
docker build -t shop-web:latest .
kind load docker-image shop-web:latest --name ankka
ankka services apply -f service.json
ankka services get shop-web
ankka services expose shop-web
```
Recorded with ankka 0.20.0. Needs Node.js 24.
