"""Write DG-26 to DG-29 and AN-12 for I1, in the grammar of visuals/style.md.

Usage: python3 make_i1_visuals.py <visuals/src dir>
"""
import sys, pathlib

SRC = pathlib.Path(sys.argv[1])

STYLE = """
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&amp;family=JetBrains+Mono:wght@400;500&amp;display=swap');
    .sans { font-family: "Inter Variable", Inter, system-ui, -apple-system, "Segoe UI", sans-serif; }
    .mono { font-family: "JetBrains Mono", "SF Mono", Menlo, Consolas, monospace; }
    .title { font-size: 64px; font-weight: 600; fill: #f5f8f7; }
    .subtitle { font-size: 44px; fill: #ccd9d6; }
    .label { font-size: 56px; font-weight: 500; fill: #f5f8f7; }
    .sub { font-size: 44px; fill: #ccd9d6; }
    .code { font-size: 48px; fill: #f5f8f7; }
    .note { font-size: 44px; fill: #ccd9d6; }
    .pill { font-size: 40px; font-weight: 600; fill: #13343b; }
    .glassbox { fill: rgba(255,255,255,0.05); stroke: rgba(255,255,255,0.20); stroke-width: 3; }
    .slatebox { fill: #1e2e3a; stroke: rgba(255,255,255,0.20); stroke-width: 3; }
    .store { fill: none; stroke: rgba(255,255,255,0.20); stroke-width: 3; }
    .focus { stroke: #f0b83c; stroke-width: 4; }
    .boundary { fill: none; stroke: #ccd9d6; stroke-width: 3; stroke-dasharray: 14 10; }
    .line { fill: none; stroke: #dfe8e6; stroke-width: 4; }
    .dotted { fill: none; stroke: #dfe8e6; stroke-width: 4; stroke-dasharray: 4 14; stroke-linecap: round; }
    .refusal { fill: none; stroke: #ffc4bc; stroke-width: 4; }
    .rule { stroke: rgba(255,255,255,0.20); stroke-width: 3; }
    text { dominant-baseline: middle; }"""

DEFS = """  <defs>
    <pattern id="mesh" width="32" height="32" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1.5" fill="rgba(255,255,255,0.08)"/></pattern>
    <radialGradient id="glow" cx="0.5" cy="0.1" r="0.6"><stop offset="0" stop-color="#d48058" stop-opacity="0.09"/><stop offset="1" stop-color="#d48058" stop-opacity="0"/></radialGradient>
    <radialGradient id="peach" cx="0.9" cy="0.9" r="0.5"><stop offset="0" stop-color="#deaa84" stop-opacity="0.05"/><stop offset="1" stop-color="#deaa84" stop-opacity="0"/></radialGradient>
    <marker id="arrow" viewBox="0 0 20 20" refX="18" refY="10" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M2 2 L18 10 L2 18 Z" fill="#dfe8e6"/></marker>
    <marker id="arrow-red" viewBox="0 0 20 20" refX="18" refY="10" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M2 2 L18 10 L2 18 Z" fill="#ffc4bc"/></marker>
  </defs>

  <!-- background -->
  <rect width="3840" height="2160" fill="#111f26"/>
  <rect width="3840" height="2160" fill="url(#mesh)"/>
  <rect width="3840" height="2160" fill="url(#glow)"/>
  <rect width="3840" height="2160" fill="url(#peach)"/>
"""


def svg(title, desc, titles, body, extra_style=""):
    t = "\n".join(
        f'  <text class="sans {"title" if i == 0 else "subtitle"}" x="160" y="{300 + (0 if i == 0 else 80 + (i - 1) * 60)}" dominant-baseline="auto">{line}</text>'
        for i, line in enumerate(titles)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 3840 2160" width="3840" height="2160" role="img" aria-labelledby="t d">
  <title id="t">{title}</title>
  <desc id="d">{desc}</desc>
  <style>{STYLE}{extra_style}
  </style>
{DEFS}
{t}

{body}
</svg>
"""


def box(cls, x, y, w, h, lines, gid=None, extra=""):
    """A box with centred text lines: (class, text) pairs, laid out around the middle."""
    cx = x + w / 2
    sizes = {"label": 78, "sub": 62, "code": 68, "note": 62}
    total = sum(sizes[c.split()[-1]] for c, _ in lines)
    cy = y + h / 2 - total / 2
    out = [f'  <g{f" id={chr(34)}{gid}{chr(34)}" if gid else ""}{extra}>',
           f'    <rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="18"/>']
    for c, text in lines:
        s = sizes[c.split()[-1]]
        cy += s / 2
        out.append(f'    <text class="{c}" x="{cx:g}" y="{cy:g}" text-anchor="middle">{text}</text>')
        cy += s / 2
    out.append("  </g>")
    return "\n".join(out)


def arrow(d, cls="line", marker="arrow", extra=""):
    return f'  <path class="{cls}" d="{d}" marker-end="url(#{marker})"{extra}/>'


def note(x, y, text, anchor="middle", anim=""):
    return f'  <text class="sans note{" a " + anim if anim else ""}" x="{x}" y="{y}" text-anchor="{anchor}">{text}</text>'


# ───────────────────────────── DG-26: the two places AI enters software
def dg26():
    b = []
    b.append(box("glassbox", 1020, 240, 860, 900, [], gid="building-frame"))
    b.append('  <g id="building">')
    b.append('    <text class="sans label" x="1450" y="330" text-anchor="middle">building it</text>')
    b.append('    <text class="sans sub" x="1450" y="410" text-anchor="middle">a model writes the software</text>')
    b.append('    <line class="rule" x1="1080" y1="490" x2="1820" y2="490"/>')
    b.append('    <text class="sans note" x="1450" y="560" text-anchor="middle">what needs managing</text>')
    b.append("  </g>")
    b.append(box("store", 1080, 630, 740, 200, [("sans sub", "the tokens it spends")], gid="tokens"))
    b.append(box("store", 1080, 870, 740, 200, [("sans sub", "whether it does"), ("sans sub", "what you asked for")], gid="faithful"))

    b.append(box("glassbox", 1960, 240, 860, 900, [], gid="running-frame"))
    b.append('  <g id="running">')
    b.append('    <text class="sans label" x="2390" y="330" text-anchor="middle">running in it</text>')
    b.append('    <text class="sans sub" x="2390" y="410" text-anchor="middle">a model does part of the work</text>')
    b.append('    <line class="rule" x1="2020" y1="490" x2="2760" y2="490"/>')
    b.append('    <text class="sans note" x="2390" y="560" text-anchor="middle">what needs managing</text>')
    b.append("  </g>")
    b.append(box("store", 2020, 630, 740, 130, [("sans sub", "answers it made up")], gid="invented"))
    b.append(box("store", 2020, 790, 740, 130, [("sans sub", "instructions hidden in its input")], gid="hidden"))
    b.append(box("store", 2020, 950, 740, 130, [("sans sub", "replies nobody checked")], gid="unchecked"))

    b.append(arrow("M1450 1140 L1450 1336"))
    b.append(arrow("M2390 1140 L2390 1336"))

    b.append('  <g id="ankka">')
    b.append('    <rect class="slatebox" x="1020" y="1340" width="1800" height="560" rx="18"/>')
    b.append('    <text class="sans label" x="1920" y="1430" text-anchor="middle">ankka</text>')
    b.append('    <line class="rule" x1="1920" y1="1520" x2="1920" y2="1840"/>')
    for i, t in enumerate(["bigger pieces to build with", "its documentation as skills", "scenarios to check against"]):
        b.append(f'    <text class="sans sub" x="1470" y="{1580 + i * 100}" text-anchor="middle">{t}</text>')
    for i, t in enumerate(["guardrails, in and out", "typed answers", "your rules, a person's approval"]):
        b.append(f'    <text class="sans sub" x="2370" y="{1580 + i * 100}" text-anchor="middle">{t}</text>')
    b.append("  </g>")
    return svg(
        "AI in software, in two places",
        "Two panels side by side over one wide panel. Left, building it: a model writes the software, and what needs managing is the tokens it spends and whether it does what you asked for. Right, running in it: a model does part of the work inside the running service, and what needs managing is answers it made up, instructions hidden in its input, and replies nobody checked. An arrow from each panel leads down to ankka, which gives the building side bigger pieces to build with, its documentation as skills and scenarios to check against, and the running side guardrails in and out, typed answers, your own rules and a person's approval.",
        ["AI in software,", "in two places;", "both need managing"],
        "\n".join(b),
    )


# ───────────────────────────── DG-27 / AN-12: one feature built two ways
PLUMBING = ["persistence", "retries", "locking", "serialisation", "queues", "idempotency"]


def columns(animated):
    """The two columns. With `animated`, each block carries its place on AN-12's timeline."""
    def cls(name):
        return f' class="a {name}"' if animated else ""

    b = []
    # left: the feature at the bottom, the plumbing piled on it
    b.append(box("glassbox", 1100, 1450, 740, 150, [("sans label", "the feature")], gid="left-feature", extra=cls("f1")))
    for i, name in enumerate(PLUMBING):
        y = 1280 - i * 170
        b.append(box("glassbox", 1100, y, 740, 150, [("sans sub", name)], gid=f"plumbing-{name}", extra=cls(f"p{i + 1}")))
    b.append(note(1470, 370, "mostly plumbing", anim="n1" if animated else ""))
    b.append('  <text class="sans label" x="1470" y="1700" text-anchor="middle">written from scratch</text>')
    b.append('  <text class="sans sub" x="1470" y="1780" text-anchor="middle">in a general-purpose language</text>')

    # right: the runtime is there already; the feature is two components on it
    b.append(box("slatebox", 2000, 1280, 740, 320, [("sans label", "ankka runtime"), ("sans sub", "the plumbing, already there")], gid="runtime"))
    b.append(box("glassbox", 2000, 1110, 740, 150, [("sans label", "an entity")], gid="right-entity", extra=cls("r1")))
    b.append(box("glassbox", 2000, 940, 740, 150, [("sans label", "a workflow")], gid="right-workflow", extra=cls("r2")))
    b.append(note(2370, 880, "mostly the feature", anim="n2" if animated else ""))
    b.append('  <text class="sans label" x="2370" y="1700" text-anchor="middle">written on ankka</text>')
    b.append('  <text class="sans sub" x="2370" y="1780" text-anchor="middle">as components</text>')
    b.append('  <line class="rule" x1="1920" y1="320" x2="1920" y2="1820"/>')
    return "\n".join(b)


DESC27 = ("Two columns of blocks standing on one baseline. Left, written from scratch in a general-purpose language: one block for the feature, with six blocks of plumbing piled on it, persistence, retries, locking, serialisation, queues and idempotency; the column is mostly plumbing. Right, written on ankka as components: the ankka runtime is one block that is already there and holds the plumbing, and the feature is two blocks on it, an entity and a workflow; the column is mostly the feature. No figures are shown.")


def dg27():
    return svg("One feature, built two ways", DESC27,
               ["One feature,", "built two ways:", "what the model writes"], columns(False))


def an12():
    # 12 s; 1% = 120 ms. Left builds block by block, then the right, then two seconds held.
    def fade(name, start, rise=True):
        a, b_ = start, start + 3.5
        move0 = "; transform: translateY(24px)" if rise else ""
        move1 = "; transform: translateY(0)" if rise else ""
        return (f"    .{name} {{ animation-name: {name}; }} @keyframes {name} "
                f"{{ 0%,{a:g}% {{ opacity:0{move0} }} {b_:g}%,100% {{ opacity:1{move1} }} }}")

    rules = ["",
             "    /* timeline: 12 s, looping for the preview; 1% = 120 ms */",
             "    .a { animation-duration: 12s; animation-iteration-count: infinite; animation-timing-function: ease-out; animation-fill-mode: both; }",
             fade("f1", 4)]
    for i in range(6):
        rules.append(fade(f"p{i + 1}", 10 + i * 6.5))
    rules += [fade("n1", 50, rise=False), fade("r1", 60), fade("r2", 67), fade("n2", 75, rise=False)]
    return svg("AN-12: the build comparison",
               "Animated DG-27. Both headings and the ankka runtime are there from the start. On the left the feature appears, then the plumbing piles on it one block at a time, persistence, retries, locking, serialisation, queues, idempotency, and the column is named mostly plumbing. Then on the right an entity and a workflow land on the runtime, and that column is named mostly the feature. Twelve seconds, the last three held. No counter: no figure has been measured.",
               ["One feature,", "built two ways:", "what the model writes"], columns(True), "\n".join(rules))


# ───────────────────────────── DG-28: a guarded agent
def dg28():
    b = []
    b.append(box("glassbox", 1620, 200, 600, 200, [("sans label", "model"), ("sans sub", "outside your service")], gid="model"))
    b.append('  <rect class="boundary" x="1020" y="500" width="1800" height="1340" rx="20"/>')
    b.append(note(1070, 560, "your service, on ankka", anchor="start"))

    # the row a message travels
    b.append(box("slatebox focus", 1080, 640, 480, 240, [("sans label", "guardrail"), ("sans sub", "on the way in")], gid="input-guardrail"))
    b.append(box("glassbox", 1680, 640, 480, 240, [("sans label", "agent"), ("sans sub", "the model loop")], gid="agent"))
    b.append(box("slatebox focus", 2280, 640, 480, 240, [("sans label", "guardrail"), ("sans sub", "on the way out")], gid="output-guardrail"))
    b.append(arrow("M1560 760 L1676 760"))
    b.append(arrow("M2160 760 L2276 760"))
    b.append(arrow("M1880 640 L1880 404"))
    b.append(arrow("M1960 400 L1960 636"))

    # what the model asks for goes through a person, or through an entity's own rule
    b.append(box("slatebox focus", 1080, 1080, 480, 240, [("sans label", "approval"), ("sans sub", "a person says yes")], gid="approval"))
    b.append(box("glassbox focus", 2280, 1080, 480, 240, [("sans label", "entity"), ("sans sub", "its own rule decides")], gid="entity"))
    b.append(arrow("M1860 880 L1860 1160 L1564 1160"))
    b.append(note(1710, 1110, "waits for"))
    b.append(arrow("M1980 880 L1980 1160 L2276 1160"))
    b.append(note(2130, 1110, "a tool call"))
    b.append(arrow("M2276 1250 L1920 1250 L1920 884", cls="refusal", marker="arrow-red"))
    b.append('  <g id="refused">')
    b.append('    <rect x="2020" y="1290" width="220" height="72" rx="36" fill="#ffc4bc"/>')
    b.append('    <text class="mono pill" x="2130" y="1328" text-anchor="middle">refused</text>')
    b.append("  </g>")

    b.append(box("slatebox focus", 1080, 1520, 1680, 240, [("sans label", "typed answers"), ("sans sub", "a choice, a score, a yes or no, where free text would be a risk")], gid="typed"))
    b.append(note(1920, 1920, "the runtime runs the model loop; your code never holds the model's key"))
    return svg(
        "A guarded agent",
        "Inside a dashed boundary, your service on ankka, a message passes left to right through a guardrail on the way in, the agent, and a guardrail on the way out. The agent talks to a model that sits outside the service. Below, two things can happen to what the model asks for: a tool that needs it waits for a person's approval, and a tool call goes to an entity, whose own rule decides and here refuses it, the refusal returning to the agent. At the bottom, typed answers: a choice, a score, or a yes or no, where free text would be a risk. The checks are amber: both guardrails, the approval, the entity's rule and the typed answers. The runtime runs the model loop and your code never holds the model's key.",
        ["A guarded agent:", "a check on the way in,", "and on the way out"],
        "\n".join(b),
    )


# ───────────────────────────── DG-29: parity
def dg29():
    b = []
    b.append(box("store", 1560, 220, 720, 180, [("sans label", "one request")], gid="request"))
    b.append(arrow("M1560 310 L1320 310 L1320 556"))
    b.append(arrow("M2280 310 L2520 310 L2520 556"))

    b.append(box("glassbox", 1020, 560, 600, 300, [("sans label", "the original"), ("sans sub", "the system you have")], gid="original"))
    b.append(box("glassbox", 2220, 560, 600, 200, [("sans label", "the rebuild")], gid="rebuild"))
    b.append(box("slatebox", 2220, 760, 600, 100, [("sans sub", "ankka runtime")], gid="runtime"))

    b.append(arrow("M1320 860 L1320 1230 L1616 1230", cls="dotted"))
    b.append(note(1320, 1300, "recorded once"))
    b.append(arrow("M2520 860 L2520 1230 L2224 1230"))
    b.append(note(2520, 1300, "compared every run"))

    b.append(box("store focus", 1620, 1090, 600, 280, [("sans label", "recorded answer"), ("sans sub", "what the original"), ("sans sub", "really said")], gid="recorded"))
    b.append(arrow("M1920 1370 L1920 1546"))

    b.append('  <g id="test">')
    b.append('    <rect class="glassbox" x="1320" y="1550" width="1200" height="300" rx="18"/>')
    b.append('    <text class="sans label" x="1820" y="1640" text-anchor="middle">parity test</text>')
    b.append('    <rect x="2040" y="1604" width="200" height="72" rx="36" fill="#8fe0ad"/>')
    b.append('    <text class="mono pill" x="2140" y="1642" text-anchor="middle">same</text>')
    b.append('    <text class="sans sub" x="1920" y="1760" text-anchor="middle">keeps running after the original has gone</text>')
    b.append("  </g>")
    return svg(
        "Parity",
        "One request goes to two systems: the original, the system you have, on the left, and the rebuild, standing on the ankka runtime, on the right. The original's answer is recorded once, along a dotted line, as the recorded answer in the middle: what the original really said. The rebuild's answer is compared with it on every run. Below, a parity test holds the two to the same answer, shown passing, and keeps running after the original has gone.",
        ["Parity:", "the rebuild is held to", "what the original answered"],
        "\n".join(b),
    )


# DG-26 with one half at rest, for the beats that are about the other: the same drawing, dimmed by rule.
def dg26_half(lit):
    rest = {"building": "#running-frame, #running, #invented, #hidden, #unchecked",
            "running": "#building-frame, #building, #tokens, #faithful"}[lit]
    rule = f"\n    {rest}, #ankka, path.line {{ opacity: 0.22; }}"
    return dg26().replace("    text { dominant-baseline: middle; }", "    text { dominant-baseline: middle; }" + rule, 1)


for half in ("building", "running"):
    (SRC / "diagrams" / f"DG-26-{half}.svg").write_text(dg26_half(half))
    print("wrote diagrams", f"DG-26-{half}")

for name, text, sub in [("DG-26", dg26(), "diagrams"), ("DG-27", dg27(), "diagrams"),
                        ("DG-28", dg28(), "diagrams"), ("DG-29", dg29(), "diagrams")]:   # AN-12 is written further down, as code being typed
    (SRC / sub / f"{name}.svg").write_text(text)
    print("wrote", sub, name)


# ═════════════════════════════ second set, 2026-12-06: code being written, a deployment, replication
import html, re

# The left panel: add-item written by hand. Illustrative Scala, not from a tested source: it is what
# the runtime's persistence, locking, retries, idempotency, serialisation and publishing look like
# when a model has to write them. `# chip` marks the line where a kind of plumbing starts.
LEFT = r'''
def addItem(cartId: String, item: LineItem, requestId: String): Result =
  retry(times = 5, backoff = 50.millis):                        # retries
    db.transaction: tx =>
      // one writer at a time for this cart
      tx.execute("SELECT pg_advisory_xact_lock(hashtext(?))", cartId)  # locking

      // has this request been handled already?
      val seen = tx.query(                                      # idempotency
        "SELECT 1 FROM handled_requests WHERE id = ?", requestId)
      if seen.nonEmpty then Result.Done
      else
        // load the cart: the latest snapshot, then the events after it
        val snapshot = tx.query(                                # persistence
          "SELECT seq, state FROM snapshots WHERE cart_id = ? " +
          "ORDER BY seq DESC LIMIT 1", cartId).headOption
        val from = snapshot.map(_.long("seq")).getOrElse(0L)
        val start = snapshot
          .map(row => decode[ShoppingCart](row.string("state")))  # serialisation
          .getOrElse(ShoppingCart.empty(cartId))
        val rows = tx.query(
          "SELECT seq, manifest, payload FROM journal " +
          "WHERE cart_id = ? AND seq > ? ORDER BY seq", cartId, from)
        val cart = rows.foldLeft(start): (state, row) =>
          applyEvent(state, decodeEvent(row))

        // the rule itself
        if cart.checkedOut then
          Result.Refused("cart is already checked out")
        else if item.quantity <= 0 then
          Result.Refused("quantity must be greater than zero")
        else
          val seq = from + rows.size + 1
          val event = ItemAdded(item)
          tx.execute(
            "INSERT INTO journal (cart_id, seq, manifest, payload) " +
            "VALUES (?, ?, ?, ?)", cartId, seq, "item-added", encode(event))
          tx.execute(
            "INSERT INTO handled_requests (id) VALUES (?)", requestId)
          // tell whatever reacts to carts, once this commits
          tx.execute(                                           # queues
            "INSERT INTO outbox (topic, key, payload) VALUES (?, ?, ?)",
            "cart-events", cartId, encode(event))
          if seq % 100 == 0 then
            val next = encode(applyEvent(cart, event))
            tx.execute(
              "INSERT INTO snapshots (cart_id, seq, state) " +
              "VALUES (?, ?, ?)", cartId, seq, next)
          Result.Done

def retry[A](times: Int, backoff: FiniteDuration)(body: => A): A =
  def attempt(n: Int): A =
    try body
    catch
      case _: SQLTransientException if n < times =>
        Thread.sleep(backoff.toMillis * (1L << n))
        attempt(n + 1)
  attempt(0)

def decodeEvent(row: Row): ShoppingCartEvent =
  row.string("manifest") match
    case "item-added"   => decode[ItemAdded](row.string("payload"))
    case "item-removed" => decode[ItemRemoved](row.string("payload"))
    case "checked-out"  => CheckedOut
    case other          => throw IllegalStateException(s"unknown $other")

// still to write: the outbox relay, the view of carts, the timers,
// and routing a cart to the instance that has it in memory
'''.strip("\n").split("\n")

# The right panel: ankka's tested cart entity at v0.20.0, an excerpt
# (samples/shopping-cart/.../ShoppingCartEntity.scala): the class, its fold and add-item. The one
# change is layout: the two long `if ... then effects.error(...)` lines are broken after `then`.
RIGHT = r'''
final class ShoppingCartEntity(context: EventSourcedEntityContext)
    extends EventSourcedEntity[ShoppingCart, ShoppingCartEvent]:

  private val cartId: String = context.entityId

  def emptyState: ShoppingCart = ShoppingCart.empty(cartId)

  def applyEvent(event: ShoppingCartEvent): ShoppingCart = event match
    case ItemAdded(item)        => currentState.addItem(item)
    case ItemRemoved(productId) => currentState.removeItem(productId)
    case CheckedOut             => currentState.onCheckedOut
    case Discarded              => currentState

  def addItem(item: LineItem): Effect[Done] =
    if currentState.checkedOut then
      effects.error("cart is already checked out", ErrorCode.Conflict)
    else if item.quantity <= 0 then
      effects.error(s"quantity must be greater than zero, was ${item.quantity}")
    else effects.persist(ItemAdded(item)).thenReply(_ => Done)
'''.strip("\n").split("\n")

CHIPS = ["retries", "locking", "idempotency", "persistence", "serialisation", "queues"]
AN12_SECONDS, AN12_SPLIT = 32.0, 18.6          # beat 4 takes the first part, beat 5 the rest
LH, FS, CW = 60, 34, 20.4                      # line height, mono size and its advance, at 4K


KEYWORDS = {"def", "val", "if", "then", "else", "match", "case", "try", "catch", "throw", "final", "class",
            "extends", "private", "import", "new"}
TOKEN = re.compile(r'''(?P<comment>//.*)|(?P<string>s?"(?:[^"\\\\]|\\\\.)*")|(?P<number>\b\d+L?\b)|(?P<word>[A-Za-z_][A-Za-z0-9_]*)|(?P<other>.)''', re.S)
# an editor's colours, from the palette where it has one: keywords amber, strings green, numbers red,
# types a pale blue the palette lacks, the name being defined bright, comments dim
COLOUR = {"keyword": "#f0b83c", "string": "#8fe0ad", "number": "#ffc4bc", "type": "#9fd0f0", "comment": "#8fa3a0"}


def highlight(text):
    out, after_def = [], False
    for m in TOKEN.finditer(text):
        kind, tok = m.lastgroup, m.group()
        if kind == "word":
            kind = ("keyword" if tok in KEYWORDS else "defname" if after_def else
                    "type" if tok[0].isupper() else "plain")
            after_def = tok == "def"
        esc = html.escape(tok)
        if kind in COLOUR:
            out.append(f'<tspan fill="{COLOUR[kind]}">{esc}</tspan>')
        elif kind == "defname":
            out.append(f'<tspan fill="#ffffff" font-weight="600">{esc}</tspan>')
        else:
            out.append(esc)
    return "".join(out)


def an12_code():
    left_x, left_w, right_x, right_w = 140, 1700, 1900, 1800
    top, height = 330, 1380
    visible = height // LH - 1                 # lines a panel shows
    lines_l = []
    chip_at = {}
    for i, raw in enumerate(LEFT):
        text, _, chip = raw.partition("  # ") if raw.rstrip().split("# ")[-1] in CHIPS else (raw, "", "")
        if chip.strip() in CHIPS:
            chip_at[chip.strip()] = i
        lines_l.append(text.rstrip())
    assert set(chip_at) == set(CHIPS), chip_at
    assert max(map(len, lines_l)) * CW < left_w - 100, max(map(len, lines_l))
    assert max(map(len, RIGHT)) * CW < right_w - 100, max(map(len, RIGHT))

    t0, t1 = 0.5, 17.4                         # the left is written between these
    per = (t1 - t0) / len(lines_l)
    r0, r1 = 19.4, 27.6                        # and the right between these
    rper = (r1 - r0) / len(RIGHT)

    def line(i, text, x, y, start, dur):
        cls = "mono ln"
        return (f'      <text xml:space="preserve" class="{cls}" x="{x}" y="{y}" '
                f'style="animation-delay:{start:.3f}s; animation-duration:{dur:.3f}s">{highlight(text)}</text>')

    css = f"""
    .ln {{ font-size: {FS}px; fill: #dfe8e6; animation-name: type; animation-timing-function: steps(24, end); animation-fill-mode: both; }}
    .dim {{ fill: #ccd9d6; opacity: 0.75; }}
    @keyframes type {{ from {{ clip-path: inset(-20% 100% -20% 0); }} to {{ clip-path: inset(-20% -2% -20% 0); }} }}
    .panel {{ fill: rgba(255,255,255,0.05); stroke: rgba(255,255,255,0.20); stroke-width: 3; }}
    .chip {{ animation-name: appear; animation-duration: 0.4s; animation-timing-function: ease-out; animation-fill-mode: both; }}
    @keyframes appear {{ from {{ opacity: 0; transform: translateY(16px); }} to {{ opacity: 1; transform: translateY(0); }} }}
    #scroll {{ animation-name: scroll; animation-timing-function: linear; animation-fill-mode: both;
              animation-delay: {t0 + visible * per:.3f}s; animation-duration: {(len(lines_l) - visible) * per:.3f}s; }}
    @keyframes scroll {{ from {{ transform: translateY(0); }} to {{ transform: translateY(-{(len(lines_l) - visible) * LH}px); }} }}"""

    b = ['  <clipPath id="left-window"><rect x="140" y="{0}" width="1700" height="{1}"/></clipPath>'.format(top + 10, height - 20)]
    b.append('  <text class="sans label" x="140" y="240">written from scratch</text>')
    b.append('  <text class="sans sub" x="1840" y="244" text-anchor="end">in a general-purpose language</text>')
    b.append('  <text class="sans label" x="1900" y="240">written on ankka</text>')
    b.append('  <text class="sans sub" x="3700" y="244" text-anchor="end">as components</text>')
    b.append(f'  <rect class="panel" x="{left_x}" y="{top}" width="{left_w}" height="{height}" rx="20"/>')
    b.append(f'  <rect class="panel" x="{right_x}" y="{top}" width="{right_w}" height="{height}" rx="20"/>')
    b.append('  <g clip-path="url(#left-window)">')
    b.append('    <g id="scroll">')
    for i, text in enumerate(lines_l):
        if text:
            b.append(line(i, text, left_x + 50, top + 70 + i * LH, t0 + i * per, per * 0.85))
    b.append("    </g>")
    b.append("  </g>")
    b.append('  <g id="right-code">')
    for i, text in enumerate(RIGHT):
        if text:
            b.append(line(i, text, right_x + 50, top + 70 + i * LH, r0 + i * rper, rper * 0.85))
    b.append("  </g>")

    # under the left panel, each kind of plumbing as the code for it starts
    x = left_x
    for name in CHIPS:
        w = int(len(name) * 22 + 56)
        at = t0 + chip_at[name] * per
        b.append(f'  <g class="chip" style="animation-delay:{at:.3f}s">'
                 f'<rect class="glassbox" x="{x}" y="1770" width="{w}" height="100" rx="14"/>'
                 f'<text class="sans sub" x="{x + w / 2:g}" y="1822" text-anchor="middle">{name}</text></g>')
        x += w + 16
    b.append(f'  <text class="sans note chip" x="{left_x}" y="1950" style="animation-delay:{t1:.3f}s">mostly plumbing, and there is more to write</text>')

    # under the right panel, what the runtime already holds
    b.append('  <g id="runtime">')
    b.append(f'    <rect class="slatebox" x="{right_x}" y="1770" width="{right_w}" height="100" rx="14"/>')
    b.append(f'    <text class="sans sub" x="{right_x + right_w / 2:g}" y="1822" text-anchor="middle">ankka runtime: the plumbing, already there</text>')
    b.append("  </g>")
    b.append(f'  <text class="sans note chip" x="{right_x}" y="1950" style="animation-delay:{r1:.3f}s">the feature, and nothing else</text>')

    desc = ("Two editor panels side by side. On the left, written from scratch in a general-purpose language, add-item for a shopping cart is typed line by line and scrolls: a retry loop, an advisory lock, a table of handled requests, loading a snapshot and replaying a journal, decoding and encoding JSON, the rule itself, then inserts into the journal and an outbox, and helper functions, ending with a comment listing what is still to write. Under it, a chip appears as each kind of plumbing starts: retries, locking, idempotency, persistence, serialisation, queues. On the right, written on ankka as components, the cart entity is typed in nineteen lines: the class, its event fold and add-item, over a bar reading ankka runtime, the plumbing, already there. Thirty-two seconds; the left is written in the first eighteen. The left code is illustrative; the right is an excerpt of ankka's tested sample.")
    out = svg("AN-12: the same feature, written twice", desc, [], "\n".join(b), css)
    return out.replace("\n\n\n", "\n")


# ───────────────────────────── DG-30 / AN-13: a deployment, from a sentence to Ready
def deployment(animated):
    def cls(name):
        return f' class="a {name}"' if animated else ""

    b = []
    b.append('  <rect class="boundary" x="1020" y="200" width="1800" height="420" rx="20"/>')
    b.append(note(1070, 256, "your machine", anchor="start"))
    b.append(f'  <g id="prompt"{cls("d1")}>')
    b.append('    <rect class="glassbox" x="1080" y="320" width="860" height="240" rx="18"/>')
    b.append('    <text class="sans label" x="1510" y="395" text-anchor="middle">a coding agent</text>')
    b.append('    <text class="mono code" x="1510" y="480" text-anchor="middle">"deploy the orders service"</text>')
    b.append("  </g>")
    b.append(f'  <g id="mcp"{cls("d2")}>')
    b.append('    <rect class="slatebox" x="2100" y="320" width="660" height="240" rx="18"/>')
    b.append('    <text class="mono code" x="2430" y="400" text-anchor="middle" style="font-size:56px">ankka mcp</text>')
    b.append('    <text class="sans sub" x="2430" y="480" text-anchor="middle">the CLI\'s MCP server</text>')
    b.append('    <path class="line" d="M1940 440 L2096 440" marker-end="url(#arrow)"/>')
    b.append("  </g>")

    b.append('  <rect class="boundary" x="1020" y="800" width="1800" height="1100" rx="20"/>')
    b.append(note(2770, 856, "the platform, on Kubernetes", anchor="end"))
    b.append(f'  <g id="control-plane"{cls("d3")}>')
    b.append('    <path class="line" d="M2430 560 L2430 710 L1450 710 L1450 916" marker-end="url(#arrow)"/>')
    b.append('    <text class="mono code" x="1940" y="760" text-anchor="middle">apply_service</text>')
    b.append('    <rect class="slatebox" x="1080" y="920" width="740" height="240" rx="18"/>')
    b.append('    <text class="sans label" x="1450" y="1000" text-anchor="middle">control plane</text>')
    b.append('    <text class="sans sub" x="1450" y="1080" text-anchor="middle">records what you want</text>')
    b.append("  </g>")
    b.append(f'  <g id="operator"{cls("d4")}>')
    b.append('    <path class="line" d="M1820 1040 L2016 1040" marker-end="url(#arrow)"/>')
    b.append('    <rect class="slatebox" x="2020" y="920" width="740" height="240" rx="18"/>')
    b.append('    <text class="sans label" x="2390" y="1000" text-anchor="middle">operator</text>')
    b.append('    <text class="sans sub" x="2390" y="1080" text-anchor="middle">makes it so</text>')
    b.append("  </g>")
    b.append(f'  <g id="database"{cls("d5")}>')
    b.append('    <path class="line" d="M2390 1160 L2390 1396" marker-end="url(#arrow)"/>')
    b.append('    <rect class="store" x="2020" y="1400" width="740" height="180" rx="18"/>')
    b.append('    <text class="sans sub" x="2390" y="1490" text-anchor="middle">its own database</text>')
    b.append("  </g>")
    b.append(f'  <g id="account"{cls("d6")}>')
    b.append('    <rect class="store" x="2020" y="1620" width="740" height="180" rx="18"/>')
    b.append('    <text class="sans sub" x="2390" y="1710" text-anchor="middle">its account, its address in the cluster</text>')
    b.append("  </g>")
    b.append(f'  <g id="service"{cls("d7")}>')
    b.append('    <path class="line" d="M2200 1160 L2200 1270 L1450 1270 L1450 1396" marker-end="url(#arrow)"/>')
    b.append('    <rect class="glassbox" x="1080" y="1400" width="740" height="400" rx="18"/>')
    b.append('    <text class="mono code" x="1450" y="1500" text-anchor="middle" style="font-size:56px">orders</text>')
    b.append('    <text class="sans sub" x="1450" y="1580" text-anchor="middle">your service, running</text>')
    b.append("  </g>")
    b.append(f'  <g id="ready"{cls("d8")}>')
    b.append('    <rect x="1340" y="1660" width="220" height="72" rx="36" fill="#8fe0ad"/>')
    b.append('    <text class="mono pill" x="1450" y="1698" text-anchor="middle">Ready</text>')
    b.append("  </g>")
    return "\n".join(b)


DESC30 = ("Two dashed regions. Above, your machine: a coding agent is told to deploy the orders service and calls ankka mcp, the MCP server built into the ankka CLI. An arrow labelled apply_service leads down into the second region, the platform on Kubernetes, to the control plane, which records what you want. The control plane leads to the operator, which makes it so: it creates the service's own database, its service account and its address inside the cluster, and the orders service itself, your service, running, which is marked Ready last.")


def dg30():
    return svg("A deployment", DESC30, ["A deployment:", "from a sentence", "to Ready"], deployment(False))


def keyframes(seconds, steps, rise=True):
    """`.a` and one fade per (name, start second): the convention tall-all.sh reads the length from."""
    rules = ["", f"    /* timeline: {seconds:g} s, looping for the preview */",
             f"    .a {{ animation-duration: {seconds:g}s; animation-iteration-count: infinite; animation-timing-function: ease-out; animation-fill-mode: both; }}"]
    for name, start in steps:
        a, b_ = start / seconds * 100, (start + 0.45) / seconds * 100
        m0, m1 = ("; transform: translateY(20px)", "; transform: translateY(0)") if rise else ("", "")
        rules.append(f"    .{name} {{ animation-name: {name}; }} @keyframes {name} "
                     f"{{ 0%,{a:.2f}% {{ opacity:0{m0} }} {b_:.2f}%,100% {{ opacity:1{m1} }} }}")
    return "\n".join(rules)


def an13():
    steps = [("d1", 0.4), ("d2", 3.0), ("d3", 6.2), ("d4", 9.6), ("d7", 12.2), ("d5", 13.8), ("d6", 14.5), ("d8", 16.0)]
    return svg("AN-13: a deployment", "Animated DG-30. " + DESC30 + " The parts appear in the order they are said: the agent, ankka mcp, the control plane, the operator, the service, its database and account, then Ready. Twenty seconds.",
               ["A deployment:", "from a sentence", "to Ready"], deployment(True), keyframes(20, steps))


# ───────────────────────────── DG-31 / AN-14: an entity replicated across regions
def replication(animated):
    def cls(name):
        return f' class="a {name}"' if animated else ""

    names = [("arrakis", "home", 1020), ("caladan", "follower", 1640), ("giedi prime", "follower", 2260)]
    b = []
    for i, (name, role, x) in enumerate(names):
        cx = x + 280
        g = "r1" if i == 0 else "r2"
        b.append(f'  <g id="{name.replace(" ", "-")}"{cls(g)}>')
        b.append(f'    <rect class="boundary" x="{x}" y="620" width="560" height="850" rx="20"/>')
        b.append(f'    <text class="mono code" x="{x + 50}" y="1420">{name}</text>')
        b.append(f'    <rect class="glassbox{" focus" if role == "home" else ""}" x="{x + 50}" y="700" width="460" height="300" rx="18"/>')
        b.append(f'    <text class="sans label" x="{cx}" y="790" text-anchor="middle">the entity</text>')
        fill = "#f0b83c" if role == "home" else "#ccd9d6"
        b.append(f'    <rect x="{cx - 120}" y="870" width="240" height="72" rx="36" fill="{fill}"/>')
        b.append(f'    <text class="mono pill" x="{cx}" y="908" text-anchor="middle">{role}</text>')
        b.append(f'    <rect class="store" x="{x + 50}" y="1160" width="460" height="220" rx="18"/>')
        b.append(f'    <text class="sans sub" x="{cx}" y="1240" text-anchor="middle">its journal:</text>')
        b.append(f'    <text class="sans sub" x="{cx}" y="1300" text-anchor="middle">the same history</text>')
        b.append(f'    <path class="line" d="M{cx} 1000 L{cx} 1156" marker-end="url(#write)"/>' if role == "home" else
                 f'    <path class="dotted" d="M{cx} 1156 L{cx} 1004" marker-end="url(#arrow)"/>')
        b.append("  </g>")
    # the home's records reach the followers
    b.append(f'  <g id="records"{cls("r2")}>')
    b.append('    <path class="dotted" d="M1530 1270 L1686 1270" marker-end="url(#arrow)"/>')
    b.append('    <path class="dotted" d="M2150 1270 L2306 1270" marker-end="url(#arrow)"/>')
    b.append("  </g>")
    # every installation is read where it is
    b.append(f'  <g id="reads"{cls("r3")}>')
    for _, _, x in names:
        cx = x + 280
        b.append(f'    <text class="sans note" x="{cx}" y="330" text-anchor="middle">a reader here</text>')
        b.append(f'    <path class="line" d="M{cx} 380 L{cx} 696" marker-end="url(#arrow)"/>')
    b.append('    <text class="sans note" x="1920" y="240" text-anchor="middle">every installation answers reads from its own copy</text>')
    b.append("  </g>")
    # a write anywhere goes to the home
    b.append(f'  <g id="writes"{cls("r4")}>')
    b.append('    <path class="line" d="M2490 1460 L2490 1600 L1300 1600 L1300 1464" marker-end="url(#arrow)"/>')
    b.append('    <text class="sans note" x="1900" y="1660" text-anchor="middle">a write anywhere is forwarded to the home</text>')
    b.append("  </g>")
    b.append(f'  <g id="apart"{cls("r5")}>')
    b.append('    <text class="sans note" x="1920" y="1900" text-anchor="middle">a follower keeps answering reads when the home cannot be reached;</text>')
    b.append('    <text class="sans note" x="1920" y="1970" text-anchor="middle">nothing is ever written in two places</text>')
    b.append("  </g>")
    b.append(f'  <g id="handover"{cls("r6")}>')
    b.append('    <text class="sans note" x="1920" y="1780" text-anchor="middle" style="fill:#f0b83c">the home can move: the entity hands it over to another installation</text>')
    b.append("  </g>")
    return "\n".join(b)


DESC31 = ("Three installations side by side, arrakis, caladan and giedi prime, each a dashed region holding a copy of the same entity over its own journal, the same history in each. The copy at arrakis is the home, in amber, and writes its journal; the other two are followers, and the home's records reach their journals along dotted lines. Every installation answers reads from its own copy, with a reader shown at each. A write made anywhere, here at giedi prime, is forwarded to the home. The home can move: the entity hands it over to another installation. A follower keeps answering reads when the home cannot be reached, and nothing is ever written in two places.")


def with_write_marker(s):
    return s.replace('    <marker id="arrow-red"', '    <marker id="write" viewBox="0 0 20 20" refX="18" refY="10" markerWidth="6" markerHeight="6" orient="auto"><rect x="4" y="4" width="12" height="12" fill="#dfe8e6"/></marker>\n    <marker id="arrow-red"', 1)


def dg31():
    return with_write_marker(svg("A replicated entity", DESC31, ["A replicated entity:", "read everywhere,", "written at one home"], replication(False)))


def an14():
    steps = [("r1", 0.4), ("r2", 3.0), ("r3", 8.0), ("r4", 14.0), ("r6", 18.0), ("r5", 22.0)]
    return with_write_marker(svg("AN-14: a replicated entity", "Animated DG-31. " + DESC31 + " The home appears first, then the followers and the records reaching them, then the readers, then the forwarded write, then the line about the home moving, then the last line. Twenty-eight seconds.",
               ["A replicated entity:", "read everywhere,", "written at one home"], replication(True), keyframes(28, steps)))



# ───────────────────────────── DG-32 / AN-15: the specification is the source of truth
# The scenario is ankka's own, samples/shopping-cart/features/cart/items.feature#merge at v0.20.0,
# its title broken over two lines.
GHERKIN = [("Scenario:", " adding a product the cart already holds"),
           ("", "          adds to that product's quantity"),
           ("  Given", ' a cart holding 2 of "Widget"'),
           ("  When", ' the customer adds 3 of "Widget"'),
           ("  Then", ' the cart holds 5 of "Widget"'),
           ("  And", " the cart holds 5 items in total")]


def specification(animated):
    def cls(name):
        return f' class="a {name}"' if animated else ""

    b = []
    b.append(f'  <g id="spec"{cls("s1")}>')
    b.append('    <rect class="glassbox focus" x="1020" y="200" width="1800" height="640" rx="20"/>')
    b.append('    <text class="sans label" x="1080" y="290">the specification</text>')
    b.append('    <text class="sans sub" x="2760" y="292" text-anchor="end">the source of truth</text>')
    b.append("  </g>")
    b.append(f'  <g id="scenario"{cls("s2")}>')
    for i, (kw, rest) in enumerate(GHERKIN):
        b.append(f'    <text xml:space="preserve" class="mono" x="1080" y="{410 + i * 72}" style="font-size:40px; fill:#dfe8e6">'
                 f'<tspan fill="#f0b83c">{kw}</tspan>{html.escape(rest)}</text>')
    b.append("  </g>")
    b.append(f'  <g id="code"{cls("s3")}>')
    b.append('    <path class="line" d="M1440 840 L1440 1056" marker-end="url(#arrow)"/>')
    b.append('    <rect class="glassbox" x="1020" y="1060" width="840" height="300" rx="18"/>')
    b.append('    <text class="sans label" x="1440" y="1170" text-anchor="middle">the code</text>')
    b.append('    <text class="sans sub" x="1440" y="1250" text-anchor="middle">a projection of the specification,</text>')
    b.append('    <text class="sans sub" x="1440" y="1310" text-anchor="middle">written by the coding agent</text>')
    b.append("  </g>")
    b.append(f'  <g id="compact"{cls("s4")}>')
    b.append(note(1480, 960, "compact: little of the agent's context", anchor="start"))
    b.append("  </g>")
    b.append(f'  <g id="tests"{cls("s5")}>')
    b.append('    <path class="line" d="M2400 840 L2400 1056" marker-end="url(#arrow)"/>')
    b.append(note(2440, 960, "the basis for a test", anchor="start"))
    b.append('    <rect class="glassbox" x="1980" y="1060" width="840" height="300" rx="18"/>')
    b.append('    <text class="sans label" x="2400" y="1170" text-anchor="middle">the tests</text>')
    b.append('    <text class="sans sub" x="2400" y="1250" text-anchor="middle">written from the scenarios,</text>')
    b.append('    <text class="sans sub" x="2400" y="1310" text-anchor="middle">in the scenarios\' words</text>')
    b.append("  </g>")
    b.append(f'  <g id="service"{cls("s6")}>')
    b.append('    <path class="line" d="M1440 1360 L1440 1576" marker-end="url(#arrow)"/>')
    b.append('    <path class="line" d="M2400 1360 L2400 1576" marker-end="url(#arrow)"/>')
    b.append('    <rect class="slatebox" x="1020" y="1580" width="1800" height="260" rx="18"/>')
    b.append('    <text class="sans label" x="1920" y="1690" text-anchor="middle">the running service</text>')
    b.append('    <text class="sans sub" x="1920" y="1770" text-anchor="middle">checked against every scenario</text>')
    b.append("  </g>")
    b.append(f'  <g id="met"{cls("s7")}>')
    b.append('    <rect x="2500" y="1672" width="220" height="72" rx="36" fill="#8fe0ad"/>')
    b.append('    <text class="mono pill" x="2610" y="1710" text-anchor="middle">met</text>')
    b.append(note(1920, 1940, "the tests say when the specification has been built"))
    b.append("  </g>")
    return "\n".join(b)


DESC32 = ("At the top, in amber, the specification, the source of truth, holding one scenario in Gherkin: adding a product the cart already holds adds to that product's quantity; given a cart holding 2 of Widget, when the customer adds 3 of Widget, then the cart holds 5 of Widget, and the cart holds 5 items in total. Two arrows lead down from it. One goes to the code, a projection of the specification, written by the coding agent, beside the note that the specification is compact and takes little of the agent's context. The other goes to the tests, written from the scenarios in the scenarios' words, beside the note that each scenario is the basis for a test. Both lead down to the running service, checked against every scenario and marked met. The tests say when the specification has been built.")


def dg32():
    return svg("The specification is the source", DESC32, ["The specification", "is the source;", "the code follows it"], specification(False))


def an15():
    steps = [("s1", 0.4), ("s2", 4.0), ("s3", 13.0), ("s4", 19.0), ("s5", 22.0), ("s6", 26.0), ("s7", 27.5)]
    return svg("AN-15: the specification is the source", "Animated DG-32. " + DESC32 + " The specification appears, then its scenario, then the code, then the note on context, then the tests, then the service and met. Thirty-two seconds.",
               ["The specification", "is the source;", "the code follows it"], specification(True), keyframes(32, steps))


# ───────────────────────────── DG-33 / AN-16: messages inside a service, between services, and outside
def messages(animated):
    def cls(name):
        return f' class="a {name}"' if animated else ""

    b = []
    b.append(f'  <g id="orders"{cls("m1")}>')
    b.append('    <rect class="boundary" x="1020" y="220" width="860" height="560" rx="20"/>')
    b.append(note(1070, 276, "a service: orders", anchor="start"))
    b.append('    <rect class="glassbox" x="1070" y="360" width="320" height="220" rx="18"/>')
    b.append('    <text class="sans label" x="1230" y="455" text-anchor="middle">entity</text>')
    b.append('    <text class="sans sub" x="1230" y="525" text-anchor="middle">a change</text>')
    b.append("  </g>")
    b.append(f'  <g id="consumer"{cls("m2")}>')
    b.append('    <path class="line" d="M1390 470 L1506 470" marker-end="url(#arrow)"/>')
    b.append('    <rect class="glassbox" x="1510" y="360" width="320" height="220" rx="18"/>')
    b.append('    <text class="sans label" x="1670" y="455" text-anchor="middle">consumer</text>')
    b.append('    <text class="sans sub" x="1670" y="525" text-anchor="middle">reacts to it</text>')
    b.append(note(1070, 700, "inside a service: every change", anchor="start"))
    b.append("  </g>")
    b.append(f'  <g id="broker"{cls("m3")}>')
    b.append('    <rect class="slatebox" x="1020" y="1020" width="1800" height="330" rx="20"/>')
    b.append('    <text class="sans label" x="1080" y="1150">the broker</text>')
    b.append('    <text class="sans sub" x="1080" y="1220">Kafka, provided</text>')
    b.append('    <text class="sans sub" x="1080" y="1280">as the database is</text>')
    b.append('    <rect x="1560" y="1130" width="800" height="110" rx="55" fill="#111f26" stroke="#f0b83c" stroke-width="4"/>')
    b.append('    <text class="mono code" x="1960" y="1188" text-anchor="middle">topic: order-events</text>')
    b.append('    <path class="line" d="M1670 580 L1670 1126" marker-end="url(#arrow)"/>')
    b.append(note(1710, 900, "publishes", anchor="start"))
    b.append("  </g>")
    b.append(f'  <g id="shipping"{cls("m4")}>')
    b.append('    <rect class="boundary" x="2020" y="220" width="800" height="560" rx="20"/>')
    b.append(note(2070, 276, "another service: shipping", anchor="start"))
    b.append('    <rect class="glassbox" x="2180" y="360" width="480" height="220" rx="18"/>')
    b.append('    <text class="sans label" x="2420" y="455" text-anchor="middle">consumer or view</text>')
    b.append('    <text class="sans sub" x="2420" y="525" text-anchor="middle">reads the topic</text>')
    b.append('    <path class="line" d="M2250 1130 L2250 900 L2420 900 L2420 584" marker-end="url(#arrow)"/>')
    b.append(note(2460, 920, "between services", anchor="start"))
    b.append("  </g>")
    b.append(f'  <g id="outside"{cls("m5")}>')
    b.append('    <path class="line" d="M1960 1240 L1960 1596" marker-end="url(#arrow)"/>')
    b.append('    <rect class="store" x="1470" y="1600" width="900" height="220" rx="18"/>')
    b.append('    <text class="sans label" x="1920" y="1695" text-anchor="middle">a system outside ankka</text>')
    b.append('    <text class="sans sub" x="1920" y="1765" text-anchor="middle">reads the same topic, or publishes to one</text>')
    b.append(note(2000, 1480, "and beyond ankka", anchor="start"))
    b.append("  </g>")
    return "\n".join(b)


DESC33 = ("Top left, a dashed region, a service called orders: an entity records a change and a consumer reacts to each one; inside a service a consumer sees every change, in order. The consumer publishes down to a topic, order-events, outlined in amber, on a wide slate bar: the broker, Kafka, provided as the database is. Top right, another service, shipping, where a consumer or view reads the topic: this is how messages pass between services. Below the broker, outside everything, a system outside ankka reads the same topic, or publishes to one.")


def dg33():
    return svg("Messages", DESC33, ["Messages:", "inside a service,", "between services, beyond"], messages(False))


def an16():
    steps = [("m1", 0.4), ("m2", 2.2), ("m3", 5.5), ("m4", 10.5), ("m5", 13.0)]
    return svg("AN-16: messages", "Animated DG-33. " + DESC33 + " The entity appears, then the consumer, then the broker and its topic, then the second service, then the system outside. Seventeen seconds.",
               ["Messages:", "inside a service,", "between services, beyond"], messages(True), keyframes(17, steps))

for name, text, sub in [("AN-12", an12_code(), "motion"), ("DG-30", dg30(), "diagrams"), ("AN-13", an13(), "motion"),
                        ("DG-31", dg31(), "diagrams"), ("AN-14", an14(), "motion"),
                        ("DG-32", dg32(), "diagrams"), ("AN-15", an15(), "motion"),
                        ("DG-33", dg33(), "diagrams"), ("AN-16", an16(), "motion")]:
    (SRC / sub / f"{name}.svg").write_text(text)
    print("wrote", sub, name)
