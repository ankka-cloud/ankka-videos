---
name: spoken-script
description: Write or rewrite the spoken words of an ankka video (the Voice column and the Read-out of a file in scripts/, a short's hook, a voice-over line) so they sound like a person talking to one developer - direct, technical, simple, friendly. Use whenever drafting, revising or reviewing words that will be said aloud in this repository, and when asked why a script sounds stiff, written or AI-generated. Not for docs pages, READMEs, plan files or on-screen text; those follow ankka-brain/voice.md.
---

# Spoken script

The words in a script's Voice column and Read-out are said aloud, once, at speaking pace, to
someone who cannot re-read them. `ankka-brain/voice.md` is the voice of ankka's written pages
("closer to a good commit message"). This skill is the voice of a person explaining ankka across a
desk. Where the two disagree about a spoken sentence, this one wins. Everything on screen (cards,
diagrams, lower-thirds, the pinned comment) stays with `voice.md`.

## Who is talking, and to whom

One developer who knows the thing well, showing it to another developer they like and respect. The
listener is clever, busy, and new to ankka. The speaker is not selling, not lecturing and not
performing. They are pleased to show how it works, and they say what it does not do.

Three words for it: **direct, simple, warm.**

- Direct: say the thing. The point comes first in the sentence and first in the beat.
- Simple: the plainest word that is still exact. Technical terms are used, and each is explained
  once, in passing, the first time it is said.
- Warm: "you", "I" and "we"; contractions; the odd aside a person would make. Warmth is in how the
  listener is treated, not in adjectives or enthusiasm.

## If there is a sample of the speaker, it comes first

Look in `takes/` for a file named `unscripted-*.txt`: the speaker explaining something with no
script, transcribed. If one exists, read it before writing and match it: sentence length, favourite
connectives, how they start a thought, how they hand over to the screen. A habit in the sample
overrides any rule below except the ones under "What does not bend". A transcript of a take that was
read from a script is not a sample; it is the script.

## Rules for the ear

1. **Contractions, always.** it's, that's, there's, you'll, we've, doesn't, isn't. Uncontracted
   forms are for emphasis only: "it does not compile" may be said once, when that is the point.
2. **I, we, you.** "I" for what the speaker does on screen ("I'll start the service"). "We" for
   ankka's choices ("we don't scan the classpath") and for speaker and listener together ("let's
   run it"). "You" for what the listener gets or does. Never "the user", "one", or a sentence with
   nobody in it ("the schema is extracted").
3. **Join the sentences.** Speech is held together by so, and, but, now, then, because, which
   means, here's, that's why. A beat where every sentence starts cold is a list, and sounds read.
   Do not start three sentences running with the same word.
4. **Vary the length.** Mostly medium sentences, some short, an occasional long one that carries a
   whole thought through. Never three short ones in a row. A short sentence is for a result
   ("And it's still there."), not for drama.
5. **One idea a breath.** If it cannot be said in one breath, it is two sentences. No brackets, no
   colons that introduce a list, no "respectively", no slashes.
6. **Lists are said, not shown.** "There's a domain folder, which is plain data and rules; an
   application folder, where the components live; and the API" - not "Domain: plain data.
   Application: the components." Two or four items are as good as three; do not pad to three.
7. **Point at the screen.** "Here", "this line", "down at the bottom", "watch the second pane". The
   voice and the picture are one explanation; the voice does not read out what the viewer can see.
8. **Say the reason in the same breath.** "…so it has to be lowercase", "…because the tests start
   a real Postgres". A fact with its reason attached sounds like someone thinking.
9. **Introduce a term by using it.** "…it persists an event - that's a record that something
   happened - and replies." Then use the term plainly from then on.
10. **Numbers and names as they are spoken.** "port nine thousand", "version zero sixteen three",
    "sbt test". A command's name is said once as typed; its flags are on screen.
11. **Hand over, don't announce.** "Let's run the tests" - not "In this section we will run the
    tests." No "as you can see", no "it's worth noting", no "let's dive in".
12. **Questions, sparingly.** One real question a script that the listener is actually asking
    ("So where did the item go?") is good. A rhetorical question before every point is a tic.

## Patterns to take out

These are what make a script sound generated. Each has been found in this repository's scripts.

| Pattern | Sounds like | Say instead |
|---|---|---|
| Not X. It is Y. | "That is not an exception. The entity returned a value." | Say Y. Mention X only if the listener really expects X: "You might expect an exception there. What you get is a value." |
| The dramatic fragment | "One model call." "Nothing polls." "That is the design." | A whole sentence with a subject: "and there's only one model call." |
| The one-line closer | a beat that ends on a short quotable line | End on the last useful fact. The shorts take their line from a real sentence. |
| The staged run-up | "Here is what goes wrong without a check." | Start with what goes wrong. |
| Label, colon, definition | "Domain: plain data and rules." | A sentence: "The domain folder is plain data and rules." |
| The forced three | three adjectives, three parallel clauses, three fragments | As many as there are. |
| No one in the sentence | "The schema is extracted first." | "You extract the schema first." |
| The same opening | "The entity…", "The handler…", "The runtime…" in a row | Join them, or turn one round. |
| The summary nobody asked for | "So: libraries, a tool, and a platform." after saying exactly that | Cut it, unless it is the takeaway at the end. |
| Inflated weight | "That is the one idea under all of ankka." | Keep at most one such claim an episode, and only where it is true. |
| Stiff connectives | however, therefore, in order to, as well as, upon | but, so, to, and, when |
| Written words | performs, utilises, obtain, prior to, within, ensure | does, uses, get, before, in, make sure |

## What does not bend

From `voice.md` and `scripts/README.md`. These hold in every spoken sentence.

- **True at the recorded version.** Every fact is on a docs page at the version the episode names.
  Rewriting for voice never adds, drops or softens a fact. If a sentence is easier to say when it
  is less exact, find another sentence.
- **Nothing past the limitations page.** Limits are said plainly, in the same friendly voice.
- **`ankka` is lowercase**, exact versions and dates, British spelling.
- **No "simply", "easily", "obviously", "of course".** They tell the listener they are slow.
  "Just" is allowed only where it means "only" or "a moment ago" ("you've just written an entity"),
  never to make a step sound small.
- **No exclamation marks, no hype words** (powerful, seamless, robust, magic, blazing).
- **No greeting, no sign-off, no "in today's video".** The first sentence says or shows what the
  viewer will have. The last two say what is next and where the why lives.
- **No joke that needs a culture or a meme.** Dry asides are fine; they are the speaker's.

## How to work

1. **Read the beat's facts first.** Note every fact, number, name and limit in the existing words.
   That list must come out the other side whole.
2. **Explain it aloud in your head to one person,** without looking at the old words. Write that
   down. Do not edit the old sentences one by one; a patched sentence keeps its shape.
3. **Check the facts back** against the list from step 1.
4. **Read it aloud, at pace.** Anything you stumble on, or would not say to a colleague's face, is
   rewritten. Listen for three short sentences in a row, for a beat with no "so" or "and" in it,
   and for a sentence with no person in it.
5. **Check the patterns table.** "Not X, it is Y" and the dramatic fragment survive most rewrites;
   search for them by name.
6. **Count the words.** Spoken English with contractions runs a little longer in words and the same
   in time. Update the read-out's word count and keep the length target in `plan/episodes.md`.
7. **Keep table and read-out in step.** The Voice column is the read-out, shortened, in the same
   voice. Cut-point quotes in "Cut points" and `shorts/inventory.md` are real sentences from it.

## A beat, before and after

Before (correct, and read):

> Stop the service with ctrl-c. Start it again. Read i1. The item is still there. Its state was
> never stored. Only its events were. When the request arrived, the entity rebuilt itself by
> replaying them, and then answered.

After (the same facts, said):

> Now I'll stop the service, start it again, and ask for i1. And it's still there. Here's the part
> I like: we never stored that item. All we stored were its events, so when the request came in,
> the entity replayed them, rebuilt itself, and then answered.

What changed: someone is doing it ("I'll"), the three commands are one sentence joined by commas,
the result is the short sentence, the "never stored / only events" contrast is said as one thought
instead of two fragments, and "so" carries the reason.

## Sources

Adapted, not copied. The pattern list draws on the MIT-licensed `blader/humanizer` skill and
Wikipedia's "Signs of AI writing"; the voice on Google's developer documentation style guide ("a
knowledgeable friend") and Microsoft's ("warm and relaxed, crisp and clear, ready to lend a hand");
the case for "you" and a conversational register on Mayer's personalization principle.
