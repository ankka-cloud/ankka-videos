# I1: What is ankka?

Tier: introduction. Length: 4:58, and never over 5:00. Pairs with `README.md` ("Why ankka") and `docs/index.md`. Names
next: D1. Published first: it is what the channel, the README and every short point a new viewer at.
Takeaway: AI is changing software in two places, building it and running inside it; both need
managing, and ankka is the platform that manages both, on something ready for production.
Starts from: nothing. No screen take; diagrams and six animations.
Visuals: CD-01, DG-26, DG-01, AN-12 (from DG-27), DG-18, AN-15 (from DG-32), DG-28, DG-20, AN-13 (from DG-30), AN-16 (from DG-33), AN-04
(from DG-08), AN-14 (from DG-31), DG-29, DG-12, CD-04.

All why and no commands; the one piece of code is AN-12, read as a shape and not line by line: `X1` is the list of what ankka has, `D1` shows it done. Each beat
answers one question a newcomer has, in the order they have it. It positions against a coding agent
working alone, against assembling the infrastructure yourself, against tools that turn a description
into an application, and against platforms with a licence on who runs them, and names none of them.

Six claims are held back on purpose, and the words below already follow each decision:

- **No figure for tokens or reliability.** `README.md` says "less code to generate, fewer tokens
  spent getting there" and gives no number, so beats 4 and 5 say "a lot" and "far less". If the same
  feature is built both ways and counted, the measured figure goes on AN-12 and into beat 5, and it
  would be the strongest ten seconds here.
- **Beat 11 says "ready for production", not "anyone can build it".** Everything public speaks to
  developers, and the design-then-build flow runs in a repository.
- **Beat 8 says ankka gives you the places to check**, never that it prevents a model being fooled.
  The docs' judged guardrail is the check for a message that tries to talk an agent out of its
  instructions.
- **AN-12's left panel is an illustration; its right panel is ankka's tested cart entity.** The left
  is written for this episode to show what the plumbing looks like, and was never compiled. The voice
  says "look at what it has to write" and makes no claim about a line count or a ratio.
- **Beat 12 says what replication does not do.** Reads are local and a cut-off region keeps
  answering them; it refuses writes until it reaches the home, there is no forced takeover, and only
  event sourced entities replicate. The episode does not mention how the transport between
  installations is licensed (decided 2026-12-06); beat 14 says "ankka itself is open source", which
  stays true without it.
- **Beat 6 says the specification is compact and gives no figure.** Nothing measured says how much of
  a model's context a Gherkin specification saves, so the voice says "very little" and stops there.
  "The source of truth" and "a projection" are this episode's words; the README's are that "the
  specification and the behaviour cannot drift apart". The scenarios run as tests directly in a Scala
  service (`GherkinSuite`); in the other languages a test is written from each, so the voice says "the
  basis for a test". The scenario on screen is the docs' own, from the shopping cart's features.
- **Beat 10 keeps messaging to what the docs say.** Inside a service a consumer follows an entity's
  changes with no broker; a topic on a broker is for other services and for systems outside ankka.
  The broker is Kafka, one per installation, provided for every project, and a service reaches its
  own project's topics. None of the limits are said aloud; the limitations page has them.
- **The deployment names no coding agent.** The screen says "a coding agent", as DG-18 does.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | CD-01 "What is ankka?" | |
| 2 | DG-26: the left half lights, "building it"; then the right, "running in it"; then ankka under both | AI is changing software in two places at once. It's writing the software, and it's running inside it. Both are big opportunities, and both need managing. ankka is a platform for managing both. |
| 3 | DG-01: your components, then the runtime under them, then the platform around | You decide what your system does. A coding agent builds it out of ankka's building blocks, which we call components. Then ankka runs it. |
| 4 | DG-26 with "building it" lit; then AN-12, the left panel: one feature typed out by hand, scrolling, a chip for each kind of plumbing | Ask a coding agent for a whole system in a general-purpose language and look at what it writes for one small feature: retries, locking, loading the history, the message that turns up twice. That's a lot of tokens, and nothing guarantees it does what you asked. |
| 5 | AN-12, the right panel: the same feature typed as an entity, nineteen lines, over the runtime; then DG-18 | On ankka the agent writes an entity, which is the rule and very little else, because the plumbing is already underneath. And it reads ankka's documentation, for your version, as skills. |
| 6 | AN-15: the specification, its Gherkin scenario, the code under it, the tests, the running service marked met | What you asked for is a specification, and that's the source of truth: scenarios like "given a cart holding two widgets, when the customer adds three, then the cart holds five". The code is a projection of it. Scenarios are compact, so they take little of the agent's context, and each is the basis for a test. |
| 7 | DG-26 with "running in it" lit: answers it made up, instructions hidden in its input | If a model is doing part of the work inside your system, you can't take what it says on trust. It can make things up, and someone can hide instructions in the text you hand it. |
| 8 | DG-28: the guardrails, the typed answer, the tool call refused by the entity, the approval; then DG-20 | ankka gives you the places to check: guardrails on the way in and out, typed answers, your own business rules in front of every change, and a person's approval where it matters. An agent is a component like the others, so the two kinds of part fit together. |
| 9 | DG-26, both halves lit; then AN-13: the sentence, `ankka mcp`, the control plane, the operator, the service and its database, Ready | There are tools that turn a description into a working application, but working is where the hard part starts. You ask the agent to deploy. It calls ankka's command line, which is also an MCP server, the control plane records what you want, and an operator in your cluster creates the service. |
| 10 | AN-16: an entity's change, a consumer reacting, a topic on the broker, a second service reading it, a system outside | A consumer reacts to each change an entity makes, and it can publish to a topic on a Kafka broker the platform provides, as it provides the database. Other services read that topic, and so can systems outside ankka. |
| 11 | AN-04: an instance joining and one leaving | What you get is meant for production from that first deploy: it scales by adding instances, carries on when one dies, and a new version replaces them one at a time. |
| 12 | AN-14: the home, the followers, a reader at each, a write forwarded to the home, the home moving | An event sourced entity can be replicated across regions. Each region answers reads from its own copy, writes go through one home, the home can move, and a region that's cut off keeps answering reads. |
| 13 | DG-29: the request to both systems, the recorded answer, the test; the original greys | You can bring an existing system across. Record what the original really answers, rebuild it, and tests hold the rebuild to those answers after the old system has gone. In seven languages. |
| 14 | DG-12: the stack, "Apache 2.0" down the side | ankka itself is open source, Apache 2.0 from top to bottom, on your own Kubernetes cluster or your laptop. |
| 15 | CD-04: D1, Q1 | The five-minute demo is next. The quickstarts build a service with you, and the explainers say why. |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 760 words: about 4:55 at the pace of
the generated draft, which ran 0.39 seconds a word with the cards. Written for the ear by
`.claude/skills/spoken-script`; no unscripted sample of the speaker exists yet in `takes/`, so the
rhythm is the skill's and not yet theirs. Cut words before cutting a question, and cut beat 12's
middle before anything else if a take runs past 5:00.

**1** [title card: What is ankka?]

**2** [DG-26: the left half lights, then the right, then ankka under both]
AI is changing software in two places at once. It's writing the software, and it's also running inside the software. Both of those are big opportunities, and both of them need managing. ankka is a platform for managing both.

**3** [DG-01: your components, the runtime under them, the platform around]
You decide what your system does. A coding agent builds it out of ankka's building blocks, which we call components. And then ankka runs it on Kubernetes.

**4** [DG-26, "building it" lit; from the third sentence AN-12, the left panel typing and scrolling]
Let's start with the building. You can ask a coding agent to write a whole system in a general-purpose language. But look at what it has to write for one small feature, like adding an item to a shopping cart. There's a retry loop, a lock, loading the cart's history back, and a check for the message that turns up twice. That's a lot of tokens, and nothing guarantees it does what you asked for.

**5** [AN-12, the right panel: the entity typed over the runtime; from the fourth sentence DG-18]
Here's the same feature on ankka. The agent writes an entity, and that's the rule with very little else, because the plumbing is already underneath it. So there's far less to generate and far fewer ways to get it wrong. And every project carries ankka's documentation, for the version you're on, as skills the agent reads.

**6** [AN-15: the specification, then its scenario, the code, the note on context, the tests, the service marked met]
What you asked for gets written down as a specification, and on ankka that's the source of truth. It's a set of scenarios like this one, which says that given a cart holding two widgets, when the customer adds three, then the cart holds five. The code is a projection of those scenarios, so when the specification changes, the code follows. They're compact, so they take up very little of the agent's context, and every scenario is the basis for a test, which is how you know when the specification's been built.

**7** [DG-26, "running in it" lit: answers it made up, instructions hidden in its input]
Now the running. If a model is doing part of the work inside your system, you can't take what it says on trust, because it can make things up, and someone can hide instructions in the text you hand it.

**8** [DG-28: the guardrails, the typed answer, the refused tool call, the approval; then DG-20]
ankka gives you places to check what goes in and what comes out. There are guardrails on the way in and on the way out. You can ask a model for a typed answer where free text would be a risk. When the model wants to change something, it goes through the same business rules as everybody else, and those rules can say no. And where it matters, a person approves it first. An agent is a component like all the others, which means the parts you can predict and the parts you can't fit together.

**9** [DG-26, both halves lit; from the second sentence AN-13, each part as it's named]
There are tools now that turn a description into a working application, but working is where the hard part starts, so here's what a deploy looks like. You ask the agent to deploy the service. It calls ankka's command line, which is also an MCP server, and that tells the control plane what you want. Then an operator inside your Kubernetes cluster makes it happen. It creates the service, gives it a database of its own, and reports back when it's ready.

**10** [AN-16: the entity, the consumer, the topic on the broker, the second service, the system outside]
Services exchange messages too. A consumer reacts to each change an entity makes, and it can publish to a topic on a Kafka broker that the platform provides, the same way it provides the database. Other services read that topic, and so can systems outside ankka.

**11** [AN-04: an instance joining and one leaving]
What you get is meant for production from that first deploy. It scales by adding instances, it carries on when one of them dies, and when you ship a new version the instances are replaced one at a time, so there's no downtime.

**12** [AN-14: the home, then the followers, then a reader at each, then the forwarded write]
And it doesn't have to live in one place. An entity that keeps its history as events can be replicated across regions. Every region answers reads from its own copy, so readers get a local answer wherever they are. Writes all go through one home, and the home can move, because the entity can hand it over to another region. If a region gets cut off it carries on answering reads, but it refuses writes until it can reach the home again.

**13** [DG-29: one request to both systems, the recorded answer, the test; the original greys]
You can bring an existing system across. You record what the original really answers, rebuild it on ankka, and tests hold the rebuild to those answers. And you can write it in Scala, Java, Kotlin, Python, TypeScript, Go or Rust.

**14** [DG-12: the stack, Apache 2.0 down the side]
ankka itself is open source, Apache 2.0 from top to bottom. It runs on your own Kubernetes cluster, or on your laptop, and there's no licence deciding who's allowed to run it.

**15** [end card: D1, Q1]
The five-minute demo is next, and after that the quickstarts build a service with you.

## Cut points (shorts)

- S-56: beats 4 and 5, "look at what it has to write for one small feature", 50 s. Vertical DG-27.
- S-57: beats 7 and 8, "you can't take what it says on trust", 45 s. Vertical DG-28.

## Tangents (for other episodes)

- Replication in full: handing the home over, what a follower's read is behind by, why there is no
  forced takeover. An `X` episode; DG-31 is its opening picture.
- The measured build: the same feature with and without ankka, tokens and passing scenarios counted.
  A `B` episode already times a real build; its numbers could serve here.
- Moving a system across one part at a time while the original keeps running. Not claimed here: the
  porting skill is about holding a rebuild to recorded answers, and nothing was checked beyond that.
- What ankka does not do. Cut from this episode to keep it to the questions; the pinned comment
  links the limitations page, and `D1` and the quickstarts say the limits where they are met.
- The component kinds by name, the two kinds of agent, the hosting modes: `X1`.

## Pinned comment

Why ankka: the README. What it is made of: docs.ankka.cloud. What it does not do yet:
reference/limitations.md. The cart entity on screen: samples/shopping-cart. The hand-written version beside it is an
illustration. Next: the five-minute demo. Recorded with ankka 0.20.0.
