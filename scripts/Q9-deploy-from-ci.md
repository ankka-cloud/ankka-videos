# Q9: Deploy from CI

Tier: quickstart 9, the last. Length: 5:00. Pairs with `docs/deploy/ci.md`. Names next: the
explainers playlist. Names why: X6 (a deploy token is a member, nothing more).
Takeaway: a CI job deploys with the same CLI a person uses, holding its own credential: an owner
creates a deploy token, the repository holds it as a secret, a tag deploys.
Starts from: Q8 finished; the `orders` project pushed to a GitHub repository with the template's
workflows and no secrets; the cloud installation from Q8.
Visuals: CD-01, SC-16, DG-07, CD-02, CD-04.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | SC-16: a green `deploy` run, and `ankka services history orders` showing the token's label as the actor | A tag was pushed; a workflow built the image, pushed it and deployed it; and the service's history names the token that did it. Five minutes to set up. |
| 2 | CD-01 | |
| 3 | SC-16: `.github/workflows/ci.yml` and `deploy.yml` in the project | A project created by `ankka init` already carries two workflows. `ci.yml` runs the tests on every push; it needs no secrets, so it is green from the first push. `deploy.yml` runs on a `v` tag: it builds the image, pushes it to the repository's container registry, and deploys. It declines to run while its secrets are absent, so a first push shows no failure. |
| 4 | CD-02 "A deploy token"; SC-16: `ankka organizations tokens create acme --label github-deploy --project checkout`, the secret shown once, blurred | An owner creates a deploy token for the project. The secret is shown once and stored only as a digest; a lost token is replaced, not recovered. |
| 5 | DG-07 with a token card at the descriptor end | It authenticates as a member of that project and of nothing else. It can apply, pause, resume, restart, expose and delete services and read their logs and history. It cannot invite members, rename the organization, or manage tokens, including itself, so a leaked credential cannot mint a replacement or revoke the one that would stop it. It expires in 90 days unless you say otherwise. |
| 6 | SC-16: the repository's secrets page, the three names the docs page gives, values hidden | Three repository secrets, named as the docs page says. |
| 7 | CD-02 "Tag"; SC-16: `git tag v0.1.0 && git push --tags`, the Actions page | Tag and push. Only a tag publishes anything, in every ankka repository, and the template keeps that rule. |
| 8 | SC-16: the run's steps: the ankka action installs and authenticates the CLI; build; push; `services apply`; sped up | The ankka action installs the CLI and authenticates it with the token. Then the same commands you typed last episode. |
| 9 | SC-16: `ankka services history orders`, the token's label | The history names the token. Who did what, whether a person or a job. |
| 10 | SC-16: the docs page's section on other CI systems, briefly | Any other CI system does the same with the environment variables the page lists; the CLI's exit codes and output formats are made for it. |
| 11 | CD-04: "How ankka works" playlist, X6 | That is the series: tools, a service, the console, a change, an agent, a local platform, an interface, a cloud installation, and CI. The explainers are what is underneath. Start with "Desired and observed state", which is the one this episode leaned on. |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 550 words, four and a half minutes at the
reading pace in `plan/production.md`; the CI run's hold makes up the rest. Talk around it where the take
needs it; the transcript of what was actually said replaces this.

**1** [a green deploy run; services history naming the token]
A tag was pushed. A workflow built the image, pushed it and deployed it. And the service's history names the token that did it, not a person. Five minutes to set up.

**2** [title card]

**3** [ci.yml and deploy.yml in the project]
A project made by ankka init already carries two workflows. The first runs the tests on every push and pull request. It needs no secrets, so it is green from the first push. The second runs on a version tag, or when you start it by hand. It builds the image, pushes it to the repository's container registry, and deploys. While its secrets are missing it declines to run, so a fresh repository shows no failure.

**4** [CD-02 "A deploy token"; tokens create, the secret shown once, blurred]
An owner of the organization creates a deploy token, for this one project. The secret is printed once. The platform keeps only a digest of it, so a lost token is replaced, not recovered.

**5** [DG-07 with a token card at the descriptor end]
The token is a member of that project and of no other. It can apply, pause, resume, restart, expose and delete services, and read their logs and history. It cannot invite members, rename or delete the organization, or manage deploy tokens. That includes itself. A leaked token cannot mint a replacement, and it cannot revoke the one that would stop it. It expires after ninety days unless you say otherwise.

**6** [the repository's secrets page, the names from the docs page, values hidden]
Three repository secrets. The control plane's address, the token, and the project. A fourth, the certificate authority, only for an installation whose certificate is not publicly trusted. The address and the project are not secret, but keeping all of them on one screen means one place to fill in and no workflow to edit.

**7** [CD-02 "Tag"; git tag and push, the Actions page]
Tag, and push the tag. That is the whole trigger. A new tag is a new image, a new descriptor generation, and a rolling update. Re-pushing the same tag gives the cluster nothing, because a node that already has the tag does not pull it again.

**8** [the run's steps: install and authenticate, build, push, services deploy; hold: the edit time-lapses this]
The ankka action installs the CLI, checks it against the checksum published with the release, and sets the environment for the rest of the job. No Java on the runner. After that every step runs ankka commands as you would in a terminal. The build pushes an image for both amd64 and arm64 under one tag. Then services deploy, with the image on the command line and everything else from the descriptor. The file in the repository is never rewritten. And if the descriptor names a different service, the command refuses rather than deploying the wrong thing.

**9** [services history, the token's label]
The history names the token. Every change on the platform says who asked, a person or a job, and the two are kept apart.

**10** [the docs page's section on other CI systems]
Nothing here needs GitHub beyond the action, which is a convenience. Any CI system sets three environment variables, the address, the token and the project, and installs the CLI with a download and an unzip. Prefer the variable to a token flag, because a flag's value ends up in process listings and job logs. Exit codes are zero for success, one for a refusal, two for a misused command, and dash o json gives output a script can read.

**11** [end card: the explainers playlist]
That is the series. Tools, a service, the console, a change, an agent, a local platform, an interface, a cloud installation, and CI. The explainers are what is underneath. Start with Desired and observed state, the one this episode leaned on.

## Cut points (shorts)
- S-17: beats 4 and 5, "a deploy token cannot revoke itself", 35 s.

## Tangents
- Rolling back by applying an older generation's descriptor: `docs/deploy/scaling-and-rollouts.md`.

## Pinned comment
```
ankka organizations tokens create acme --label github-deploy --project checkout
# store the secret as the repository secrets docs/deploy/ci.md names
git tag v0.1.0 && git push --tags
ankka services history orders
```
Recorded with ankka 0.20.0.
