# X9: Agents and sessions

Tier: explainer. Length: 6:00. Pairs with `docs/concepts/agents.md`. Seen in: Q5 (if the agent
episode adds an agent; otherwise the shopping cart sample). Names next: X10.
Takeaway: an agent is a component like the others: its handler returns a description of the
conversation to have, the platform runs the model loop, and the session's memory is an event
sourced entity sharded by session id.
Visuals: CD-01, DG-10, AN-09, CD-04. A screen of the local console's agent session view if one
is recorded.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | the agent handler: `effects.systemMessage("...").tools(getWeather).thenReply()` | This handler does not call a model. It says which conversation to have. |
| 2 | CD-01 | |
| 3 | DG-10: the agent box, the handler's card | An agent is a component that carries out a task by talking to a model. Like every other component, its handler returns a description: which instructions to send, which message, which tools the model may call, which guardrails apply, what shape the answer takes. The platform runs the conversation that description asks for: calls the model, dispatches tool calls, records the conversation, counts tokens. |
| 4 | DG-10: the session id on the box, instances behind it | An agent instance is identified by a session id. A session is one conversation. The platform shards agents by that id across the service's instances, exactly as it shards entities by theirs. |
| 5 | AN-09: three requests arrive, one runs, two wait | One request at a time per session. A second request to the same session waits for the first; two conversations never interleave. |
| 6 | DG-10: the session entity below the agent, events accumulating | Session memory is an event sourced entity. Every message and every tool result is an event in the service's own journal. Restart the instance, and the conversation is replayed from the journal, not lost. |
| 7 | DG-10: the loop: model, tool call, component call through the client, model again | The loop. The model answers or asks for a tool. A tool is ordinary code that may call other components through the component client, blocking freely on a virtual thread. The result goes back to the model. The loop ends when the model replies in the shape the handler asked for. |
| 8 | DG-10: the model provider outside the service boundary | Model providers are configured, not coded: Anthropic, OpenAI, a preset, or a local model server, named by environment variables the platform supplies. The key goes to the runtime; in a Python service the process never sees it. |
| 9 | the testkit's scripted provider, a test on screen | In tests, a scripted provider answers from a script and fails loudly when it runs out, so an agent is tested without a model and without a key. |
| 10 | a text card: judgments, compaction | Two more things the platform runs for you. Judgments: a second model asked to assess an answer, as a guardrail. Compaction: a long conversation summarised into its journal so the context stays within the model's window. |
| 11 | DG-10: a second box, "autonomous agent", greyed | ankka has a second kind of agent. An autonomous agent is handed a task rather than a request, works it over as many iterations as it needs with nobody waiting, and ends with a typed result. That is its own explainer. |
| 12 | CD-04: X10, Q5 | Next, where every piece of state lives, including this conversation. To see an agent built, episode five. |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 794 words, 6 and a half minutes at the
reading pace in `plan/production.md`. Talk around it where the take needs it; the transcript of
what was actually said replaces this.

**1** [the agent handler on screen]
This handler does not call a model. It says which conversation to have.

**2** [title card]

**3** [DG-10: the agent box, the handler's card]
An agent is a component that carries out a task by talking to a model. Like every other component, its handler returns a description rather than doing the work. Which instructions to send. Which message. Which tools the model may call. Which guardrails apply. What shape the answer takes. The platform runs the conversation that description asks for. It calls the model, dispatches the tool calls, records the conversation and counts the tokens.

**4** [DG-10: the session id on the box, instances behind it]
An agent instance is identified by a session id, not an entity id. A session is one conversation. Every request names the session it belongs to, and the platform shards agents by that id across the service's instances, exactly as it shards entities by theirs. Different sessions run concurrently, on any instance.

**5** [AN-09: three requests arrive, one runs, two wait]
Within a session, one request at a time. A second request that arrives while the first is still talking to the model waits in a queue. Without that rule, two overlapping requests would read the same history, both append to it, and neither turn would acknowledge the other. With it, a conversation is a sequence, however many callers it has.

**6** [DG-10: the session entity below the agent, events accumulating]
Session memory is an event sourced entity, one the platform registers for you. Each user message, model reply and tool result is an event in its journal, and the conversation is the fold of those events. Three things follow without being built separately. Durability: a conversation survives a restart, a rolling deployment and a crash, because it is a journal like any other. Collaboration: several agents share a conversation by addressing the same session id, and every message records which agent wrote it. Observation: memory events can be consumed like any entity's events. What an agent reads from memory, and whether it writes to it, is part of its effect. A routing agent typically reads and writes nothing, so its routing chatter never reaches the specialists.

**7** [DG-10: the loop: model, tool call, component call through the client, model again]
The loop is the platform's, not the agent's. Input guardrails run first, before any model is called, so a rejection costs nothing. Then the request is assembled: the instructions, as much of the conversation as memory allows, and the declared tools. The model is called. If it asks for tools, they run, their results go back, and the model is called again. A tool is a name, a description the model reads, typed parameters and a function. A tool that fails does not fail the request. Its error goes back to the model, which usually corrects its arguments. Output guardrails run against the final answer before anything is written to memory. Then the turn is written to the session with the tokens it used, and the reply goes back. A request may take at most a fixed number of tool round trips, a hundred by default.

**8** [DG-10: the model provider outside the service boundary]
All of that sits on a model provider. ankka speaks two wire protocols, Anthropic's and OpenAI's, and every provider is one of them pointed at an address. The two that ship speak to Anthropic and OpenAI, and the same two speak to Mistral, Groq, Gemini, a router, or a model on your own machine. A preset names an endpoint ankka has tested. The session is ankka's, so an agent on one provider continues what an agent on another began. In a Python service the loop runs in the sidecar. The model's key is configured there, and the Python process never holds it.

**9** [the testkit's scripted provider, a test on screen]
In a test, a scripted provider answers from a script, and fails loudly when the script runs out. A test whose model quietly returned a default cannot pass by accident. No model, no key.

**10** [a text card: judgments, compaction]
Two more things the platform runs for you. A judgment is the answer to a set of typed questions about a state, from a System One model that writes no text. A choice among options, a score, a yes or no, every question answered at once, with the probabilities behind it. It is for a decision with a bounded set of answers that code then acts on. A judged guardrail asks questions about the text going into or out of a model, instead of matching a pattern. Compaction replaces the oldest part of a long conversation with a summary and keeps the most recent messages verbatim. It runs as a consumer of the session's own events, so the request that pushes a session over the limit never waits for it.

**11** [DG-10: a second box, "autonomous agent", greyed]
ankka has a second kind of agent. An autonomous agent is handed a task rather than a request, works it over as many iterations as it needs with nobody waiting, and ends with a typed result. That is its own explainer.

**12** [end card: X10, Q5]
Next, where every piece of state lives, including this conversation. To see an agent built, episode five.

## Cut points (shorts)
- S-39: beats 4 to 6, "an agent's memory is an event sourced entity", 40 s.
- S-40: beat 9, "test an agent with no model and no key", 25 s.

## Tangents
- Autonomous agents: an explainer after the series.
- MCP endpoints a service exposes (`build/mcp-endpoints.md`): later.

## Pinned comment
Docs: concepts/agents.md, build/agents.md. Recorded with ankka 0.20.0.
