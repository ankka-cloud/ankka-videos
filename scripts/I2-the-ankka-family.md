# I2: The ankka family

Tier: introduction. Length: 3:39 in the `dez` voice. Pairs with `README.md` of the organisation's profile (`ankka-cloud/.github`).
Names next: D1, Q1.
Takeaway: people specify the software and AI does the rest. ankka gives a coding agent the building blocks and
the rules for using them, then deploys and runs what it built; the rest of the family adds specialist pieces
on the same idea.
Starts from: nothing. No screen take; the family diagram builds through the episode, and each project has a scene of what it does.
Visuals: CD-01, AN-17 (from DG-34), AN-18 to AN-25, CD-04.

The highest-level picture there is: what each public repository does, a few seconds each. `I1` is why ankka
exists, and `X1` is what is inside it; this episode says neither. Each beat from 2 to 9 opens on the family diagram, where
the repository being named arrives in amber, and from its second sentence shows that project's own scene: AN-18
ankka, AN-19 ankka-flow, AN-20 ankka-surface, AN-21 ankka-contrib, AN-22 ankka-reasoning, AN-23
ankka-satisfaction, AN-24 ankka-marketplace, AN-25 ankka-brain. `takes/I2/visuals.json` says which picture each
sentence gets; the Screen column below names the family step only. The scenes' times follow the Mac's `say`
voice and move when the final voice is recorded (`visuals/src/diagrams/make-i2-scenes.py`).

Decisions the words follow:

- **A coding agent builds it; ankka does not.** Beat 2 says "you say what you want built, and a coding agent
  builds it out of ankka's building blocks", as `I1` does. ankka supplies the blocks, the rules and the
  running, and the voice never says ankka writes the code.
- **"Quicker and cheaper" carries no figure**, for `I1`'s reason: nothing has been measured. The README's
  claim is "less code to generate, fewer tokens spent getting there", and beat 2 gives that as the reason.
- **"At scale, reliably" is said as what it does**: it scales by adding instances and carries on when one dies.
- **Every sibling is described by what it saves an agent writing**, or by how it helps a person check what an
  agent did. Beat 7's "an agent can call it as a tool" is ankka-satisfaction's `ankka-satisfactory` module.

- **Only public repositories in `ankka-cloud` that give you something to use.** What is produced from `ankka`
  on release (the template, the Go SDK, the GitHub action, the Homebrew tap, the Maven repository) is left out,
  and so are this repository and `.github`.
- **`ankka-gcp` is left out** because nothing in it is built (2026-12-19). It has a place beside ankka when it
  has a release.
- **`ankka-contrib` is said to hold one integration**, the Neo4j one, because it does.
- **The marketplace beat does not say every project has a plugin.** On 2026-12-19 it holds `ankka`,
  `ankka-flow`, `ankka-reasoning`, `ankka-surface` and `pr-review`; ankka-satisfaction's arrives with its next release.
- **AN-22 shows a belief revised, not a hypothesis disproved.** ankka-reasoning never edits or removes a
  record, so new evidence leads to a new claim and a new belief of 61% that follows the old 38%, which stays.
  Its kinds of record are questions, hypotheses, evidence, claims and beliefs; it has no "decision". The
  records are the service's own, published to a topic for the graph; it does not build its graph from other
  services' events.
- **AN-23's journey times are made up**, and so is AN-22's example, which is the documentation's own.
- **The brain is described as a pattern to copy**: plain Markdown, one repository, read by an agent before it works.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | CD-01 "The ankka family" | |
| 2 | AN-17: ankka alone | ankka makes it quicker and cheaper to build software with AI. You say what you want built, and a coding agent builds it out of ankka's building blocks, with the rules for when and how to use each one. Then ankka deploys it and runs it. The rest of the family is designed around the same idea: people specify the software and AI does the rest. |
| 3 | AN-17: ankka-flow arrives beside it, joined by a dotted arrow | ankka-flow is for streaming data. You describe a pipeline as stages wired together, and it checks every stage fits the next before anything runs. |
| 4 | AN-17: ankka-surface above ankka, "libraries built on ankka" | ankka-surface is for interfaces. It keeps what a person last asked for on the server, so every device shows the same thing. |
| 5 | AN-17: ankka-contrib beside it | ankka-contrib is where integrations go. The first is for Neo4j. |
| 6 | AN-17: ankka-reasoning above, with its arrow to ankka-contrib, "applications built on ankka" | ankka-reasoning is for when AI is doing the thinking and you need to see its working. Nothing in it is ever edited. |
| 7 | AN-17: ankka-satisfaction beside it | ankka-satisfaction solves planning problems. It's a constraint solver running as a service, and an agent can call it as a tool. |
| 8 | AN-17: "what a coding agent reads", with ankka-marketplace | ankka-marketplace is plugins for Claude Code, with the documentation as skills. That's where the rules come from. |
| 9 | AN-17: ankka-brain beside it | ankka-brain is the context that belongs to no one repository. You can copy the pattern. |
| 10 | AN-17: the finished picture, ankka lit again | It's all public, under ankka-cloud on GitHub. Start with ankka. |
| 11 | CD-04: D1, Q1 | The five-minute demo is next. |

## Read-out

The words to say, beat by beat. Screen cues in brackets. Written for the ear by
`.claude/skills/spoken-script`. Cut words before cutting a repository.

**1** [title card: The ankka family]

**2** [AN-17: ankka alone]
ankka makes it quicker and cheaper to build software with AI. You say what you want built, and a coding agent builds it out of ankka's building blocks. It also gets the rules for when and how to use each one, so there's far less for it to write, and far less for it to get wrong. Then ankka deploys what it built and runs it on Kubernetes, where it scales by adding instances and carries on when one of them dies. Everything else in the family adds something specialist to that, and it's all designed around the same idea, which is that people specify the software and AI does the rest.

**3** [AN-17: ankka-flow arrives beside it]
ankka-flow sits alongside, and it's for streaming data. Your services publish what happens to Kafka topics, and a pipeline cleans that up, reshapes it, or counts it by the minute. You describe the pipeline as stages wired together, and ankka-flow checks that every stage fits the next one before anything runs. So an agent can write the stages, on Pekko Streams or Apache Flink, and a mistake gets caught before it's deployed.

**4** [AN-17: ankka-surface, the first of the libraries]
Then there are two libraries your agent can build with. ankka-surface is for interfaces. It keeps what a person last asked for on the server, so they can ask on a laptop, pick up their phone, and find the same thing there. And since it's a library, nobody has to write that part again.

**5** [AN-17: ankka-contrib beside it]
ankka-contrib is where integrations go, so the platform doesn't have to carry them all. There's one so far, for Neo4j, and it keeps what your services publish as a graph you can query.

**6** [AN-17: ankka-reasoning, with its arrow to ankka-contrib]
On top of those are two applications, and they run on ankka the way a service of yours would. ankka-reasoning is for when AI is doing the thinking and you need to see its working. It records the evidence, the claims that came out of it, and how sure somebody was. Nothing in it is ever edited, which means you can go back and see why a person, or an agent, believed what they did. And it uses that Neo4j integration to keep its graph.

**7** [AN-17: ankka-satisfaction beside it]
ankka-satisfaction solves planning problems, like who works which shift, or which van goes where. It's a constraint solver running as a service, and an agent in your own service can call it as a tool. So you describe the problem, and you can follow the answers as they get better.

**8** [AN-17: what a coding agent reads, with ankka-marketplace]
The last two are how an agent learns all of this. ankka-marketplace is a set of plugins for Claude Code, and they carry the documentation as skills. That's where the rules come from, so when you ask for an entity or a pipeline, the agent reads how it's done before it writes anything. There's also one that reviews pull requests.

**9** [AN-17: ankka-brain beside it]
And ankka-brain holds the context that doesn't belong to any one repository. It says what each project is for, what depends on what, and which decisions they share. It's all plain Markdown that an agent reads before it starts work, and it's a pattern you can copy for projects of your own.

**10** [AN-17: the finished picture, ankka lit again]
All of it's public, under ankka-cloud on GitHub. If you're new here, start with ankka itself, and come back for the others when you need them.

**11** [end card: D1, Q1]
The five-minute demo is next, and after that the quickstarts build a service with you.

## Cut points (shorts)

None planned. Beats 8 and 9, "the last two are for your coding agent", would stand alone.

## Tangents (for other episodes)

- The brain pattern in full: what goes in it, what stays in each repository, how the `CLAUDE.md` above the
  checkouts loads it. An `X` episode.
- One question followed through ankka-reasoning, from evidence to belief to the graph.

## Pinned comment

Every repository here: github.com/ankka-cloud. Documentation: docs.ankka.cloud, flow.ankka.cloud,
surface.ankka.cloud, reasoning.ankka.cloud, satisfaction.ankka.cloud. The skills:
`/plugin marketplace add ankka-cloud/ankka-marketplace`. Next: the five-minute demo.
Made when ankka was at 0.21.0.
