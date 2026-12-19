#!/usr/bin/env python3
"""Write I2's eight scenes of what each project does, AN-18 to AN-25, into src/motion/.

    visuals/src/diagrams/make-i2-scenes.py

    ANKKA_VIDEO_OUT=~/Movies/ankka-videos/tts-dez visuals/src/diagrams/make-i2-scenes.py     timed to that voice

Each scene is one function below. `add(svg, at=...)` puts an element on the timeline: it arrives at `at`
seconds, can move, dim and leave. The times written here follow scripts/I2-the-ankka-family.md as the Mac's
`say` voice spoke it. A scene names its beat and where each sentence began in that draft (`anchors`); when the
beat's voice is in ANKKA_VIDEO_OUT, every time is moved to where that voice begins the same sentence, and the
scene lasts as long as its sentences do. Generate again after every new voice, then `src/motion/I2-scenes.sh`.
"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "takes"))
import assemble, voice

MOTION = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motion")
M = 0.45
INK, AMBER, GREEN, RED, BASE = "#f5f8f7", "#f0b83c", "#8fe0ad", "#ffc4bc", "#111f26"

HEAD = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 3840 2160" width="3840" height="2160" role="img" aria-labelledby="t d">
  <title id="t">{id}: {title}</title>
  <desc id="d">{desc}</desc>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&amp;family=JetBrains+Mono:wght@400;500&amp;display=swap');
    .sans {{ font-family: "Inter Variable", Inter, system-ui, -apple-system, "Segoe UI", sans-serif; }}
    .mono {{ font-family: "JetBrains Mono", "SF Mono", Menlo, Consolas, monospace; }}
    .title {{ font-size: 64px; font-weight: 600; fill: #f5f8f7; }}
    .subtitle {{ font-size: 44px; fill: #ccd9d6; }}
    .label {{ font-size: 56px; font-weight: 500; fill: #f5f8f7; }}
    .small {{ font-size: 48px; font-weight: 500; fill: #f5f8f7; }}
    .sub {{ font-size: 48px; fill: #ccd9d6; }}
    .code {{ font-size: 48px; fill: #f5f8f7; }}
    .note {{ font-size: 48px; fill: #ccd9d6; }}
    .hot {{ fill: #f0b83c; }}
    .pill {{ font-size: 40px; font-weight: 600; fill: #13343b; }}
    .glassbox {{ fill: rgba(255,255,255,0.05); stroke: rgba(255,255,255,0.20); stroke-width: 3; }}
    .slatebox {{ fill: #1e2e3a; stroke: rgba(255,255,255,0.20); stroke-width: 3; }}
    .store {{ fill: none; stroke: rgba(255,255,255,0.20); stroke-width: 3; }}
    .focus {{ fill: none; stroke: #f0b83c; stroke-width: 5; }}
    .failed {{ fill: none; stroke: #ffc4bc; stroke-width: 5; }}
    .boundary {{ fill: none; stroke: #ccd9d6; stroke-width: 3; stroke-dasharray: 14 10; }}
    .line {{ fill: none; stroke: #dfe8e6; stroke-width: 4; }}
    .dotted {{ fill: none; stroke: #dfe8e6; stroke-width: 4; stroke-dasharray: 4 14; stroke-linecap: round; }}
    .hotline {{ stroke: #f0b83c; }}
    .route {{ fill: none; stroke: #dfe8e6; stroke-width: 5; stroke-linejoin: round; }}
    .route2 {{ stroke-dasharray: 22 12; }}
    .best {{ stroke: #8fe0ad; }}
    text {{ dominant-baseline: middle; }}
    .a {{ animation-duration: {total:g}s; animation-iteration-count: infinite; animation-timing-function: ease-out; animation-fill-mode: both; }}
{css}
  </style>
  <defs>
    <pattern id="mesh" width="32" height="32" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1.5" fill="rgba(255,255,255,0.08)"/></pattern>
    <radialGradient id="glow" cx="0.5" cy="0.1" r="0.6"><stop offset="0" stop-color="#d48058" stop-opacity="0.09"/><stop offset="1" stop-color="#d48058" stop-opacity="0"/></radialGradient>
    <radialGradient id="peach" cx="0.9" cy="0.9" r="0.5"><stop offset="0" stop-color="#deaa84" stop-opacity="0.05"/><stop offset="1" stop-color="#deaa84" stop-opacity="0"/></radialGradient>
    <marker id="arrow" viewBox="0 0 20 20" refX="18" refY="10" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M2 2 L18 10 L2 18 Z" fill="#dfe8e6"/></marker>
    <marker id="arrow-hot" viewBox="0 0 20 20" refX="18" refY="10" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M2 2 L18 10 L2 18 Z" fill="#f0b83c"/></marker>
  </defs>

  <!-- background -->
  <rect width="3840" height="2160" fill="#111f26"/>
  <rect width="3840" height="2160" fill="url(#mesh)"/>
  <rect width="3840" height="2160" fill="url(#glow)"/>
  <rect width="3840" height="2160" fill="url(#peach)"/>

  <text class="sans title" x="160" y="300" dominant-baseline="auto">{title}</text>
  <text class="sans subtitle" x="160" y="380" dominant-baseline="auto">{sub1}</text>
  <text class="sans subtitle" x="160" y="440" dominant-baseline="auto">{sub2}</text>

{body}
</svg>
"""


def rect(x, y, w, h, cls, rx=18):
    return f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/>'


def text(x, y, s, cls="sans note", anchor="start"):
    return f'<text class="{cls}" x="{x}" y="{y}" text-anchor="{anchor}">{s}</text>'


def box(x, y, w, h, cls, label, sub=None, mono=False, lcls=None):
    lcls = lcls or ("mono code" if mono else "sans label")
    cx = x + w / 2
    if sub is None:
        return rect(x, y, w, h, cls) + text(cx, y + h / 2 + 2, label, lcls, "middle")
    return rect(x, y, w, h, cls) + text(cx, y + h * 0.36, label, lcls, "middle") + text(cx, y + h * 0.70, sub, "sans sub", "middle")


def path(d, cls="line", marker="arrow", start=False):
    m = f' marker-end="url(#{marker})"' if marker else ""
    m += f' marker-start="url(#{marker})"' if start and marker else ""
    return f'<path class="{cls}" d="{d}"{m}/>'


def pill(cx, cy, s, fill=GREEN):
    w = len(s) * 23 + 64
    return (f'<rect x="{cx - w / 2}" y="{cy - 36}" width="{w}" height="72" rx="36" fill="{fill}"/>'
            + text(cx, cy + 2, s, "sans pill", "middle"))


def voiced(beat, upto=None):
    """Where the beat's voice begins each sentence from the third, and ends, in seconds from the scene's start;
    the scene starts just before sentence 2 and runs to sentence `upto`, or to the end of the beat."""
    wav = voice.wav("I2", beat)
    if not os.path.exists(wav):
        return None
    words = dict((n, w) for n, _, w in voice.beats("I2"))[beat]
    cut, length = assemble.spoken(wav)
    times = assemble.timings(wav, words, cut, length)
    start = lambda k: round(max(times[k - 1][0] - 0.2, 0) * 30) / 30          # as assemble.py starts a shot
    end = start(upto) if upto else round((assemble.LEAD + length + assemble.TAIL) * 30) / 30
    return [start(k) - start(2) for k in range(3, (upto or len(times) + 1))] + [end - start(2)]


class Scene:
    def __init__(self, id, title, sub1, sub2, total, desc, beat=None, anchors=(), upto=None):
        new = voiced(beat, upto) if beat else None
        self.old, self.new = [0.0, *anchors, total], [0.0, *anchors, total]
        if new and len(new) == len(anchors) + 1:
            self.new = [0.0, *new]
            total = round(new[-1], 2)
        self.meta = dict(id=id, title=title, sub1=sub1, sub2=sub2, total=total, desc=desc)
        self.total, self.css, self.body = total, [], []

    def at(self, t):
        """A time of the say draft, as a time of the voice."""
        if t is None or t <= 0:
            return t
        for (a, b), (c, d) in zip(zip(self.old, self.old[1:]), zip(self.new, self.new[1:])):
            if t <= b:
                return round(c + (t - a) * (d - c) / (b - a), 2)
        return self.total

    def add(self, svg, at=0.0, until=None, frm=(0, 20), moves=(), dim=()):
        """svg arrives at `at` from the offset `frm`, moves to each (t, x, y[, seconds]), takes each opacity
        in dim (t, opacity) and leaves at `until`."""
        at, until = self.at(at), self.at(until)
        moves, dim = [(self.at(m[0]), *m[1:]) for m in moves], [(self.at(t), o) for t, o in dim]
        st = dict(o=1, x=0, y=0) if at <= 0 else dict(o=0, x=frm[0], y=frm[1])
        ev = [(at, M, dict(o=1, x=0, y=0))] if at > 0 else []
        ev += [(m[0], m[3] if len(m) > 3 else 0.5, dict(x=m[1], y=m[2])) for m in moves]
        ev += [(t, 0.3, dict(o=o)) for t, o in dim]
        if until is not None:
            ev.append((until, 0.3, dict(o=0)))
        if not ev:
            self.body.append(f"  <g>{svg}</g>")
            return
        pts = [(0.0, dict(st))]
        for t, d, ch in sorted(ev, key=lambda e: e[0]):
            pts.append((t, dict(st)))
            st.update(ch)
            pts.append((min(t + d, self.total), dict(st)))
        pts.append((self.total, dict(st)))
        frames = {}
        for t, s in pts:
            frames[f"{100 * t / self.total:.3f}%"] = f"opacity:{s['o']}; transform: translate({s['x']}px, {s['y']}px)"
        n = len(self.css)
        self.css.append(f"    .e{n} {{ animation-name: e{n}; }} @keyframes e{n} {{ "
                        + " ".join(f"{k} {{ {v} }}" for k, v in frames.items()) + " }")
        self.body.append(f'  <g class="a e{n}">{svg}</g>')

    def swap(self, old, new, t):
        """old until t, new from then, with no movement."""
        self.add(old, until=t)
        self.add(new, at=t + 0.3, frm=(0, 0))

    def write(self):
        p = os.path.join(MOTION, self.meta["id"] + ".svg")
        with open(p, "w", encoding="utf-8") as f:
            f.write(HEAD.format(css="\n".join(self.css), body="\n".join(self.body), **self.meta))
        print("wrote", os.path.relpath(p), f"{self.total:g} s")


def an18():
    s = Scene("AN-18", "ankka", "building blocks,", "then deployed and run", 19.8,
              "What ankka does. Components drop one by one into a service called orders: entity, view, consumer, workflow, timed action, "
              "agent, endpoint; the runtime appears under them. The service becomes one of three in a project called shop. ankka deploys "
              "the project to Kubernetes, where each service is a set of pods, beside Postgres, Kafka and the operator. A third orders pod "
              "is added; then one pod fails and is replaced while the others carry on.", beat=2, anchors=(5.0, 11.3), upto=5)
    A = 8.0                                                    # the service gives way to the project
    s.add(rect(1060, 300, 1720, 800, "boundary", 20) + text(1110, 356, "a service: orders"), at=0.3, until=A)
    names = ["entity", "view", "consumer", "workflow", "timed action", "agent", "endpoint"]
    spots = [(1100 + 420 * i, 430) for i in range(4)] + [(1310 + 420 * i, 580) for i in range(3)]
    for i, (name, (x, y)) in enumerate(zip(names, spots)):
        s.add(box(x, y, 380, 110, "glassbox", name, lcls="sans small"), at=0.9 + 0.5 * i, until=A, frm=(0, -240))
    s.add(box(1100, 770, 1640, 250, "slatebox", "the runtime", "sharding, persistence, timers, the agent loop"), at=5.2, until=A)

    s.add(box(1110, 400, 500, 230, "glassbox", "orders", "a service"), at=A + 0.4)
    s.add(rect(1110, 400, 500, 230, "focus"), at=A + 0.4, until=11.0)
    s.add(rect(1060, 240, 1720, 440, "boundary", 20) + text(1110, 296, "a project: shop"), at=9.2)
    s.add(box(1670, 400, 500, 230, "glassbox", "payments", "a service"), at=9.6)
    s.add(box(2230, 400, 500, 230, "glassbox", "shipping", "a service"), at=10.0)

    K = 11.3                                                   # "Then ankka deploys what it built"
    s.add(path("M1920 684 L1920 872") + text(1960, 780, "ankka deploys"), at=K)
    s.add(rect(1060, 880, 1720, 920, "boundary", 20) + text(1110, 936, "Kubernetes: pods"), at=K + 0.3)
    pod = lambda x, y, name: box(x, y, 280, 110, "slatebox", name, mono=True)
    s.add(pod(1110, 1000, "orders"), at=12.0)
    s.add(pod(1420, 1000, "orders"), at=12.0, until=17.6)
    s.add(pod(1110, 1140, "payments") + pod(1420, 1140, "payments"), at=12.4)
    s.add(pod(1110, 1280, "shipping") + pod(1420, 1280, "shipping"), at=12.8)
    for i, (name, sub) in enumerate([("Postgres", "a database each"), ("Kafka", "their topics"), ("the operator", "makes it so")]):
        s.add(box(1110 + 550 * i, 1500, 520, 240, "slatebox", name, sub), at=13.3 + 0.4 * i)
    s.add(pod(1730, 1000, "orders"), at=15.3)
    s.add(rect(1730, 1000, 280, 110, "focus"), at=15.3, until=16.6)
    s.add(text(2070, 1055, "scales by adding pods"), at=15.3)
    s.add(rect(1420, 1000, 280, 110, "failed"), at=17.0, until=17.6)
    s.add(text(2070, 1195, "one dies, the rest"), at=17.0)
    s.add(text(2070, 1257, "carry on"), at=17.0)
    s.add(pod(1420, 1000, "orders"), at=18.3)
    s.write()


def an19():
    s = Scene("AN-19", "ankka-flow", "stages with typed ends,", "wired, checked, then run", 23.0,
              "What ankka-flow does. A topic, cart-events.v1, feeds a streamlet, cart-cleaner, on Pekko Streams, whose outlet is typed "
              "clean-carts.v1. A second streamlet, cart-counter, on Apache Flink, has an inlet of the same type and an outlet typed "
              "cart-counts.v1. A blueprint called carts wires the outlet to the inlet, and the contracts are checked and match. On "
              "Kubernetes the cleaner runs as a Deployment of two pods and the counter as a FlinkDeployment, a jobmanager and a "
              "taskmanager, under the ankka-flow operator and the Flink Kubernetes operator.", beat=3, anchors=(7.4, 16.4))
    dot = lambda x: f'<circle cx="{x}" cy="780" r="16" fill="{BASE}" stroke="{INK}" stroke-width="4"/>'
    s.add(text(1060, 570, "cart-events.v1", "mono code") + path("M1060 780 L1220 780"), at=0.3)
    s.add(box(1240, 620, 580, 320, "glassbox", "cart-cleaner", "Pekko Streams", mono=True), at=2.0)
    s.add(dot(1240) + dot(1820) + text(1920, 570, "clean-carts.v1", "mono code", "middle"), at=3.2)
    s.add(box(2020, 620, 580, 320, "glassbox", "cart-counter", "Apache Flink", mono=True), at=4.5)
    s.add(dot(2020) + dot(2600) + text(2780, 570, "cart-counts.v1", "mono code", "end") + path("M2616 780 L2780 780"), at=5.4)
    s.add(rect(1030, 420, 1780, 660, "boundary", 20) + text(1080, 476, "a blueprint: carts"), at=7.4)
    s.add(path("M1836 780 L2000 780"), at=9.0)
    s.add(path("M1836 780 L2000 780", "line hotline", "arrow-hot") + text(1920, 570, "clean-carts.v1", "mono code hot", "middle"),
          at=9.0, until=12.6, frm=(0, 0))
    s.add(pill(1920, 1010, "contracts match"), at=12.0)
    K = 16.4
    s.add(rect(1030, 1130, 1780, 830, "boundary", 20) + text(1080, 1186, "Kubernetes: pods"), at=K)
    pod = lambda x, y, name: box(x, y, 420, 110, "slatebox", name, mono=True)
    s.add(pod(1320, 1250, "cart-cleaner") + pod(1320, 1390, "cart-cleaner") + text(1530, 1560, "a Deployment", "sans note", "middle"), at=K + 0.8)
    s.add(pod(2100, 1250, "jobmanager") + pod(2100, 1390, "taskmanager") + text(2310, 1560, "a FlinkDeployment", "sans note", "middle"), at=K + 1.6)
    s.add(box(1080, 1680, 800, 180, "slatebox", "ankka-flow operator", lcls="sans small"), at=K + 2.6)
    s.add(box(1940, 1680, 820, 180, "slatebox", "Flink Kubernetes operator", lcls="sans small"), at=K + 3.1)
    s.write()


def an20():
    s = Scene("AN-20", "ankka-surface", "one entity,", "every device", 13.0,
              "What ankka-surface does. In your service, a surface entity holds what was last asked for: shape home. A phone and a "
              "television both show home, each joined to the entity by a dotted stream. The person taps forecast on the phone; a request "
              "goes to the entity, whose state becomes shape forecast; the change is pushed down both streams, and the phone and the "
              "television both show forecast.", beat=4, anchors=(2.0, 9.4))
    T = 6.6                                                    # the entity changes
    s.add(rect(1320, 240, 1200, 460, "boundary", 20) + text(1370, 296, "your service")
          + rect(1520, 360, 800, 280, "glassbox") + text(1920, 440, "surface entity", "sans label", "middle"), at=0.3)
    s.swap(text(1920, 550, "shape: home", "mono code", "middle"), text(1920, 550, "shape: forecast", "mono code hot", "middle"), T)
    s.add(rect(1180, 1000, 420, 780, "store", 50) + text(1390, 1850, "a phone", "sans note", "middle")
          + box(1240, 1420, 300, 120, "glassbox", "forecast", lcls="sans small"), at=1.3)
    s.add(rect(1900, 1100, 860, 520, "store", 24) + path("M2180 1660 L2480 1660", marker=None)
          + text(2330, 1740, "a television", "sans note", "middle"), at=2.2)
    s.add(path("M1700 644 L1440 992", "dotted") + path("M2140 644 L2330 1092", "dotted"), at=3.0)
    s.add(rect(1240, 1420, 300, 120, "focus"), at=5.0, until=T)
    s.add(path("M1260 996 L1260 500 L1512 500") + text(1040, 760, "asks"), at=5.6)
    s.add(path("M1700 644 L1440 992", "dotted hotline", "arrow-hot") + path("M2140 644 L2330 1092", "dotted hotline", "arrow-hot"),
          at=7.6, until=9.4, frm=(0, 0))
    card = lambda x, y, w, h, word, cls: rect(x, y, w, h, "glassbox") + text(x + w / 2, y + h / 2, word, cls, "middle")
    s.add(card(1240, 1090, 300, 260, "home", "sans label"), at=1.3, until=8.2)
    s.add(card(1960, 1160, 740, 400, "home", "sans label"), at=2.2, until=8.2)
    s.add(card(1240, 1090, 300, 260, "forecast", "sans small hot") + card(1960, 1160, 740, 400, "forecast", "sans label hot"), at=8.4, frm=(0, 0))
    s.write()


def an21():
    s = Scene("AN-21", "ankka-contrib", "integrations,", "first for Neo4j", 6.5,
              "What ankka-contrib holds. A Kafka topic of graph deltas feeds the graph sink, which merges each delta into Neo4j, where "
              "nodes and the edges between them appear.", beat=5)
    s.add(box(1060, 820, 560, 240, "store", "a Kafka topic", "graph deltas"), at=0.3)
    s.add(path("M1620 940 L1736 940", "dotted") + box(1740, 820, 440, 240, "slatebox", "graph sink"), at=1.3)
    s.add(path("M2180 940 L2296 940") + rect(2300, 620, 480, 640, "store") + text(2540, 700, "Neo4j", "sans label", "middle"), at=2.4)
    node = lambda x, y: f'<circle cx="{x}" cy="{y}" r="34" fill="rgba(255,255,255,0.05)" stroke="{INK}" stroke-width="4"/>'
    s.add(node(2440, 900), at=3.2)
    s.add(path("M2474 892 L2606 868", marker=None) + node(2640, 860), at=3.7)
    s.add(path("M2452 932 L2520 1050", marker=None) + path("M2630 894 L2562 1050", marker=None) + node(2540, 1080), at=4.2)
    s.write()


def an22():
    s = Scene("AN-22", "ankka-reasoning", "how a belief formed,", "and what changed it", 19.5,
              "What ankka-reasoning does. A question, will X launch Y this year, with two hypotheses, yes and no. Evidence arrives, a "
              "press note; a claim is derived from it; a belief of 38% in yes rests on the claim. Later more evidence arrives, a filing; "
              "a second claim is derived from it; a new belief of 61% follows the old one, which stays and is not edited. Every record "
              "is published to a topic of graph deltas and kept in Neo4j.", beat=6, anchors=(5.0, 9.4, 16.6))
    node = lambda x, y, s_, cls="sans small": rect(x, y, 600, 160, "glassbox") + text(x + 300, y + 82, s_, cls, "middle")
    L, R = 1200, 2040
    s.add(rect(1470, 220, 900, 160, "glassbox") + text(1920, 302, "will X launch Y this year?", "sans small", "middle"), at=0.3)
    s.add(node(L, 500, "hypothesis: yes") + path("M1500 500 L1700 384"), at=1.2)
    s.add(node(R, 500, "hypothesis: no") + path("M2340 500 L2140 384"), at=1.7)
    s.add(node(L, 1380, "evidence: a press note"), at=4.5)
    s.add(node(L, 1090, "claim: a date is set") + path("M1500 1250 L1500 1372"), at=5.5)
    s.add(node(L, 800, "belief: 38%") + path("M1500 960 L1500 1082") + path("M1500 800 L1500 668"), at=6.8, dim=[(12.6, 0.45)])
    s.add(node(R, 1380, "evidence: a filing"), at=9.5)
    s.add(rect(R, 1380, 600, 160, "focus"), at=9.5, until=10.5)
    s.add(node(R, 1090, "claim: stock is ordered") + path("M2340 1250 L2340 1372"), at=10.5)
    s.add(rect(R, 1090, 600, 160, "focus"), at=10.5, until=11.8)
    s.add(node(R, 800, "belief: 61%") + path("M2340 960 L2340 1082") + path("M2100 800 L1780 664")
          + path("M2040 900 L1808 900", "dotted") + text(1920, 850, "follows", "sans note", "middle"), at=11.8)
    s.add(rect(R, 800, 600, 160, "focus"), at=11.8)
    s.add(box(L, 1700, 700, 200, "store", "a topic of graph deltas", lcls="sans small") + path("M1900 1800 L2036 1800", "dotted")
          + box(R, 1700, 600, 200, "store", "Neo4j"), at=16.6)
    s.write()


def an23():
    s = Scene("AN-23", "ankka-satisfaction", "a plan that keeps", "getting better", 10.5,
              "What ankka-satisfaction does. Three constraints: van capacity, delivery windows, shortest journeys. A depot and eight "
              "stops. Two vans' routes are drawn, tangled, with a total journey of 9 h 40; they are replaced by better routes, 7 h 05; "
              "and then by two tidy loops, 6 h 20, marked the best so far.", beat=7, anchors=(6.0,))
    s.add(text(1060, 330, "constraints"), at=0.3)
    for i, name in enumerate(["van capacity", "delivery windows", "shortest journeys"]):
        s.add(box(1060, 400 + 140 * i, 600, 110, "store", name, lcls="sans small"), at=0.3 + 0.5 * i)
    s.add(rect(1760, 240, 1020, 1300, "boundary", 20) + text(1810, 296, "two vans, eight stops"), at=1.8)
    depot, stops = (2270, 900), [(1900, 480), (2200, 440), (2600, 520), (2680, 880), (2560, 1280), (2200, 1400), (1880, 1220), (1860, 820)]
    marks = f'<rect x="{depot[0] - 36}" y="{depot[1] - 36}" width="72" height="72" rx="10" fill="#1e2e3a" stroke="{INK}" stroke-width="4"/>'
    marks += "".join(f'<circle cx="{x}" cy="{y}" r="22" fill="{BASE}" stroke="{INK}" stroke-width="4"/>' for x, y in stops)

    def routes(a, b, cls=""):
        d = lambda order: "M" + " L".join(f"{x} {y}" for x, y in [depot] + [stops[i - 1] for i in order] + [depot])
        return f'<path class="route {cls}" d="{d(a)}"/><path class="route route2 {cls}" d="{d(b)}"/>'

    plans = [(3.0, routes([1, 5, 2, 7], [3, 8, 4, 6]), "9 h 40"), (5.5, routes([1, 2, 8, 7], [3, 4, 6, 5]), "7 h 05"),
             (8.0, routes([8, 1, 2, 3], [4, 5, 6, 7], "best"), "6 h 20")]
    s.add(rect(1060, 1000, 600, 300, "glassbox") + text(1360, 1090, "total journey", "sans sub", "middle"), at=3.0)
    for i, (t, r, hours) in enumerate(plans):
        end = plans[i + 1][0] if i + 1 < len(plans) else None
        s.add(r, at=t, until=end, frm=(0, 0))
        s.add(text(1360, 1200, hours, "mono code" + (" hot" if end is None else ""), "middle"), at=t + (0.15 if i else 0), until=end, frm=(0, 0))
    s.add(marks, at=1.8, frm=(0, 0))
    s.add(pill(1360, 1400, "best so far"), at=8.0)
    s.write()


def an24():
    s = Scene("AN-24", "ankka-marketplace", "the documentation,", "as skills an agent reads", 15.0,
              "What ankka-marketplace does. A coding agent, Claude Code. Five plugins connect to it one by one: ankka, ankka-flow, "
              "ankka-reasoning, ankka-surface and pr-review. Inside the ankka plugin are skills: ankka-entities, ankka-workflows, "
              "ankka-agents, ankka-endpoints, ankka-deploy and 14 more. The agent reads ankka-entities first.", beat=8, anchors=(5.6, 13.4))
    s.add(box(1060, 700, 640, 400, "glassbox", "a coding agent", "Claude Code"), at=0.3)
    for i, name in enumerate(["ankka", "ankka-flow", "ankka-reasoning", "ankka-surface", "pr-review"]):
        y = 260 + 185 * i
        s.add(box(2000, y, 780, 130, "store", name, mono=True) + path(f"M2000 {y + 65} L1708 {780 + 60 * i}"), at=1.2 + 0.6 * i, frm=(120, 0))
    s.add(text(2390, 1240, "plugins", "sans note", "middle"), at=1.2)
    s.add(rect(1030, 1330, 1780, 470, "boundary", 20) + text(2760, 1386, "in the ankka plugin: skills", "sans note", "end"), at=6.5)
    chips = ["ankka-entities", "ankka-workflows", "ankka-agents", "ankka-endpoints", "ankka-deploy"]
    for i, name in enumerate(chips):
        s.add(box(1080 + 570 * (i % 3), 1470 + 150 * (i // 3), 540, 110, "store", name, mono=True), at=7.0 + 0.4 * i)
    s.add(text(2490, 1677, "and 14 more", "sans note", "middle"), at=9.0)
    s.add(rect(1080, 1470, 540, 110, "focus") + path("M1350 1466 L1350 1108", "line hotline", "arrow-hot") + text(1390, 1240, "reads it first"), at=10.5)
    s.write()


def an25():
    s = Scene("AN-25", "ankka-brain", "the context between", "the repositories", 12.5,
              "What ankka-brain holds. A repository of Markdown: family.md, principles.md, conventions.md, repos and decisions. It says "
              "what each project is for, what depends on what, and the decisions they share, and it points at six repositories: ankka, "
              "ankka-flow, ankka-surface, ankka-contrib, ankka-reasoning and ankka-satisfaction. A coding agent reads it first, then "
              "follows a pointer to ankka.", beat=9, anchors=(5.3,))
    s.add(rect(1500, 700, 700, 640, "store") + text(1850, 780, "ankka-brain", "mono code", "middle"), at=0.3)
    for i, name in enumerate(["family.md", "principles.md", "conventions.md", "repos/", "decisions/"]):
        s.add(text(1570, 900 + 82 * i, name, "mono code"), at=0.6 + 0.25 * i)
    tops, bottoms = ["ankka", "ankka-flow", "ankka-surface"], ["ankka-contrib", "ankka-reasoning", "ankka-satisfaction"]
    for row, y, edge, at in ((tops, 260, 700, 1.0), (bottoms, 1740, 1340, 1.5)):
        to = y + 144 if y < 700 else y - 4
        s.add("".join(box(1040 + 600 * i, y, 560, 140, "glassbox", n, mono=True) + path(f"M{1700 + 150 * i} {edge} L{1320 + 600 * i} {to}", "dotted")
                      for i, n in enumerate(row)), at=at)
    for i, (t, line) in enumerate([(1.8, "what each is for"), (3.0, "what depends on what"), (4.2, "decisions they share")]):
        s.add(text(2260, 940 + 82 * i, line), at=t)
    s.add(box(1040, 920, 400, 200, "glassbox", "a coding agent", lcls="sans small") + path("M1440 1020 L1496 1020")
          + text(1240, 1190, "reads it first", "sans note", "middle"), at=6.0)
    s.add(path("M1700 700 L1320 404", "dotted hotline", "arrow-hot") + rect(1040, 260, 560, 140, "focus"), at=8.5, frm=(0, 0))
    s.write()


for scene in (an18, an19, an20, an21, an22, an23, an24, an25):
    scene()
