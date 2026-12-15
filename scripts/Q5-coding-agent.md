# Q5: Work with a coding agent

Tier: quickstart 5. Length: 10:00. Pairs with `docs/get-started/coding-agents.md`. Names next: Q6.
Names why: X4 (the component kinds the agent chooses between).
Takeaway: a coding agent writes a correct ankka service when it has the docs of your version as
skills and a way to act, `ankka mcp`; the template gives it both, and the inspect skill checks the
result against what you asked for.
Starts from: Q4 committed. Claude Code installed. The project's `.mcp.json` trusted once, off
camera, so the trust prompt is not the episode. An `ANTHROPIC_API_KEY` is not needed for the
service; Claude Code's own login is.
Visuals: CD-01, SC-08, DG-18, CD-02, CD-04.

The request to the agent is fixed in `steps.sh` so takes are comparable: "Add a way to remove a
quantity of an item. Removing more than the item holds is refused. Expose it as a route. Keep the
tests at three levels." A model's output differs between takes; the clean take uses whichever run
is clearest, and the voice never claims the agent always does this.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | SC-08: the inspect skill's report, every scenario met | At the end, a coding agent has added a feature to the orders service, run its tests, exercised it through the local console's tools and reported each acceptance scenario as met. Ten minutes. |
| 2 | CD-01 | |
| 3 | DG-18 builds: skills column, then the MCP column | A coding agent writes a correct ankka service when it has two things. The documentation of the ankka version you are using. And a way to act on the platform and on the services running on your machine. The template gave it both. |
| 4 | SC-08: `ls .claude/skills`, `cat .mcp.json` | Eighteen skills, one per kind of task or language, rendered from the docs of the version the project was created with. The entities skill, the views skill, the deploy skill. And `.mcp.json`, which starts `ankka mcp`, a Model Context Protocol server built into the CLI. |
| 5 | CD-02 "Ask"; SC-08: Claude Code opens, the request pasted | The request. Remove a quantity; refuse removing more than the item holds; a route; tests at three levels. |
| 6 | SC-08: the agent loading `ankka-entities`, reading the events | It loads the entity skill, not the deployment guide. The samples in the skill are copied from code the ankka build compiles and tests, so it writes current signatures. |
| 7 | SC-08: the diff: event, handler, wire name, route, tests; sped up | The same shape as the change you made by hand: domain rule, event, handler under a wire name, route, test. |
| 8 | SC-08: `sbt test` from the agent, green | It runs the tests. |
| 9 | CD-02 "Act"; SC-08: the agent calls `list_local_services`, `call_local_endpoint`, `local_traces` | Then it acts. Through `ankka mcp` it finds the service on this machine, calls the new route, and reads the trace of the call. These tools act on your machine as you; the control plane tools act on deployed services as the logged-in user. |
| 10 | SC-08: the inspect skill, scenario by scenario | The inspect skill checks the running service against the request: each scenario through the real endpoints, the resulting state through the declared queries, met or not met, with the evidence. The one it could not prove, it says it could not prove. |
| 11 | SC-08: `git diff --stat`, then the commit | Read the diff before committing. The agent proposed; you decide. |
| 12 | terminal: `ankka mcp install`, `--dry-run` | For a project not made from the template, the Claude Code plugin from the ankka marketplace carries the same skills, and `ankka mcp install` configures a client; `--dry-run` shows what it would change. |
| 13 | CD-04: Q6 "Deploy to a local platform", X4 | Next, deploy: a whole ankka platform in a kind cluster on your machine, and this service `Ready` in it. The components the agent chose between are the explainer. |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 680 words; ten minutes of video, most
of it the agent working, which the edit time-lapses. Talk around it where the take needs it; the
transcript of what was actually said replaces this. A model's output varies: nothing here says the
agent always does what this run did.

**1** [SC-08: the inspect skill's report, every scenario met]
By the end of this, a coding agent has added a feature to the orders service, run its tests, called the new route on the running service, read the trace, and reported each acceptance scenario as met. Ten minutes.

**2** [title card]

**3** [DG-18 builds: the skills column, then the MCP column]
A coding agent writes a correct ankka service when it has two things. The documentation of the ankka version you are using. And a way to act, on the platform and on the services running on your machine. ankka ships both. The documentation comes as skills. The actions come as a Model Context Protocol server built into the command-line tool. The template gave this project both.

**4** [ls .claude/skills, then cat .mcp.json]
Eighteen skills, one per kind of task or language. An agent writing an entity loads the entity rules, not the deployment guide. Each one holds the rules for that task and the pages of the documentation it needs, for the version this project was created with. The samples in those pages are copied from code the ankka build compiles and tests, so an agent that reads them writes current signatures and imports. And the mcp file. It names one server, ankka mcp. Claude Code loads both with no configuration. It asked once whether to trust this file, because a repository that could start programs without asking could start any. I answered that before we started.

**5** [CD-02 "Ask"; the service running in the other pane; Claude Code opens, the request pasted]
The service is running on this machine, so the agent has something to act on. The request, the same one every take. Add a way to remove a quantity of an item. Removing more than the item holds is refused. Expose it as a route. Keep the tests at three levels.

**6** [the agent loading ankka-entities, reading the events]
It reads the entity skill first. Not the whole documentation, the rules for the thing it is about to write, and the entity page from the version we are on.

**7** [the diff: event, handler, wire name, route, tests; hold: the edit time-lapses this]
What comes out is the same shape as the change made by hand last episode. A rule in the domain. An event. A handler under a wire name. A route. And the tests beside them.

**8** [sbt test from the agent, green; hold: the edit time-lapses this]
It runs the tests itself.

**9** [CD-02 "Act"; the agent calls list_local_services, call_local_endpoint, local_traces]
Then it acts. Through ankka mcp it lists the services running on this machine, finds orders, calls the new route, and reads the trace of that call. The local tools see what the local console sees. The call is an ordinary HTTP request to the service's own port, so the endpoint's access rules apply to the agent exactly as they apply to curl. The other group of tools does what the matching commands do against a platform, as you, with your saved login. An agent cannot do anything through ankka mcp that you could not type. And creating organizations and projects, inviting people, deleting an organization: none of that is offered to it. Those are a person's decision, and a tool that exists is a tool a model may choose.

**10** [the inspect skill, scenario by scenario; hold: the edit time-lapses this]
Now the check. The inspect skill holds the running service against what was asked. Each acceptance scenario, through the real endpoints. The state each one left, through the queries the components declare. The trace, to see which components the request went through. It reports each scenario as met or not met, with the evidence. When it cannot prove one, it says so.

**11** [git diff --stat, then the commit]
Before committing, read the diff. The agent proposed. You decide.

**12** [ankka mcp install --dry-run]
This project came from the template, so the skills and the server were already there. For any other project, the Claude Code plugin from the ankka marketplace carries the same skills, and it registers ankka mcp as a server. The marketplace is published on every release, so the plugin's version is the platform version whose documentation it holds. ankka mcp install configures a client for you. Claude Code for every project, or one project, or Claude Desktop. With dry-run it prints what it would change and changes nothing. Nothing it writes overwrites another server in the file.

**13** [end card: Q6 Deploy to a local platform; X4 Components]
Next, deploy. A whole ankka platform in a kind cluster on this machine, and this service Ready in it. The kinds of component the agent was choosing between are the components explainer.

## Cut points (shorts)
- S-09: beats 3 and 4, "the template gives the agent the docs of your version and hands", 40 s.
- S-10: beat 10, "the inspect skill: met, not met, with evidence", 35 s.

## Tangents
- Spec-kit and the specify, clarify, plan, tasks, implement workflow: its own episode later, outside this series.
- Claude Desktop (`ankka mcp install --client desktop`): description.

## Pinned comment
```
ls .claude/skills            # eighteen skills, one per kind of task or language
cat .mcp.json                # starts `ankka mcp`
# in any other project:
# /plugin marketplace add thinkmorestupidless/ankka-marketplace
# /plugin install ankka@ankka
ankka mcp install --dry-run
```
Recorded with ankka 0.20.0 and Claude Code. A model's output varies; what you see is one run.
