#!/usr/bin/env python3
"""Write I2's pictures of the ankka family, all from the one layout below.

    visuals/src/diagrams/make-i2-visuals.py

  src/diagrams/DG-34.svg             the still
  src/motion/AN-17.svg               the same picture, built one repository at a time
  src/profile/ankka-family-dark.svg  AN-17 for the organisation's GitHub page: cropped, no background,
                                     no web font, plays once, still for reduced motion

`light.mjs` derives the light variants. A step of AN-17 is STEP seconds, in the order of PARTS, which is
the order of the script's beats 2 to 9; the last HOLD seconds are the finished picture, beat 10.
"""
import os

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
STEP, HOLD = 2.5, 3.0
MOVE = 0.45

# id, box x y w h, box class, name, lines under it
PARTS = [
    ("ankka", (1020, 1040, 1180, 340), "slatebox", "ankka", ["building blocks for AI to build with,", "then it deploys and runs the result"]),
    ("flow", (2300, 1040, 520, 340), "slatebox", "ankka-flow", ["streaming pipelines", "over Kafka topics"]),
    ("surface", (1630, 620, 570, 340), "glassbox", "ankka-surface", ["what a person asked", "for, on every device"]),
    ("contrib", (1020, 620, 570, 340), "glassbox", "ankka-contrib", ["integrations, first a", "Neo4j graph store"]),
    ("reasoning", (1020, 200, 570, 340), "glassbox", "ankka-reasoning", ["how a belief formed,", "and on what evidence"]),
    ("satisfaction", (1630, 200, 570, 340), "glassbox", "ankka-satisfaction", ["planning problems:", "shifts, routes, rides"]),
    ("marketplace", (1070, 1610, 830, 320), "glassbox", "ankka-marketplace", ["plugins for Claude Code:", "the documentation as skills"]),
    ("brain", (1940, 1610, 830, 320), "glassbox", "ankka-brain", ["what each project is for,", "and the decisions they share"]),
]
# what arrives with a part: the arrow that joins it, or its group's name
EXTRA = {
    "flow": '<path class="dotted" d="M2212 1210 L2288 1210" marker-start="url(#arrow)" marker-end="url(#arrow)"/>',
    "surface": '<text class="sans note" x="2260" y="760">libraries</text><text class="sans note" x="2260" y="820">built on ankka</text>',
    "reasoning": '<text class="sans note" x="2260" y="340">applications</text><text class="sans note" x="2260" y="400">built on ankka</text>'
                 '<path class="line" d="M1305 540 L1305 612" marker-end="url(#arrow)"/>',
    "marketplace": '<rect class="boundary" x="1020" y="1480" width="1800" height="500" rx="20"/>'
                   '<text class="sans note" x="1070" y="1546">what a coding agent reads</text>',
}
DESC = ("The public ankka repositories and how they fit together. In the middle ankka: building blocks for AI to build with, "
        "then it deploys and runs the result. Beside it ankka-flow, streaming pipelines over Kafka topics, joined to it by a dotted arrow both ways. Above ankka, "
        "two libraries built on it: ankka-contrib, integrations, first a Neo4j graph store, and ankka-surface, what a person asked for, on "
        "every device. Above those, two applications built on it: ankka-reasoning, how a belief formed and on what evidence, with an arrow to "
        "ankka-contrib, whose graph store it uses, and ankka-satisfaction, planning problems such as shifts, routes and rides. Below, what a "
        "coding agent reads: ankka-marketplace, plugins for Claude Code that carry the documentation as skills, and ankka-brain, what each "
        "project is for and the decisions they share.")

IMPORT = "@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&amp;family=JetBrains+Mono:wght@400;500&amp;display=swap');"
STYLE = """
    .sans { font-family: "Inter Variable", Inter, system-ui, -apple-system, "Segoe UI", sans-serif; }
    .mono { font-family: "JetBrains Mono", "SF Mono", ui-monospace, Menlo, Consolas, monospace; }
    .title { font-size: 64px; font-weight: 600; fill: #f5f8f7; }
    .subtitle { font-size: 44px; fill: #ccd9d6; }
    .name { font-size: 48px; font-weight: 500; fill: #f5f8f7; }
    .root { font-size: 72px; }
    .sub { font-size: 48px; fill: #ccd9d6; }
    .note { font-size: 48px; fill: #ccd9d6; }
    .glassbox { fill: rgba(255,255,255,0.05); stroke: rgba(255,255,255,0.20); stroke-width: 3; }
    .slatebox { fill: #1e2e3a; stroke: rgba(255,255,255,0.20); stroke-width: 3; }
    .focus { fill: none; stroke: #f0b83c; stroke-width: 5; }
    .boundary { fill: none; stroke: #ccd9d6; stroke-width: 3; stroke-dasharray: 14 10; }
    .line { fill: none; stroke: #dfe8e6; stroke-width: 4; }
    .dotted { fill: none; stroke: #dfe8e6; stroke-width: 4; stroke-dasharray: 4 14; stroke-linecap: round; }
    text { dominant-baseline: middle; }"""
ARROW = ('<marker id="arrow" viewBox="0 0 20 20" refX="18" refY="10" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
         '<path d="M2 2 L18 10 L2 18 Z" fill="#dfe8e6"/></marker>')
BG_DEFS = """
    <pattern id="mesh" width="32" height="32" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1.5" fill="rgba(255,255,255,0.08)"/></pattern>
    <radialGradient id="glow" cx="0.5" cy="0.1" r="0.6"><stop offset="0" stop-color="#d48058" stop-opacity="0.09"/><stop offset="1" stop-color="#d48058" stop-opacity="0"/></radialGradient>
    <radialGradient id="peach" cx="0.9" cy="0.9" r="0.5"><stop offset="0" stop-color="#deaa84" stop-opacity="0.05"/><stop offset="1" stop-color="#deaa84" stop-opacity="0"/></radialGradient>"""
BG = """
  <!-- background -->
  <rect width="3840" height="2160" fill="#111f26"/>
  <rect width="3840" height="2160" fill="url(#mesh)"/>
  <rect width="3840" height="2160" fill="url(#glow)"/>
  <rect width="3840" height="2160" fill="url(#peach)"/>

  <text class="sans title" x="160" y="300" dominant-baseline="auto">The ankka family</text>
  <text class="sans subtitle" x="160" y="380" dominant-baseline="auto">people specify the software,</text>
  <text class="sans subtitle" x="160" y="440" dominant-baseline="auto">AI does the rest</text>
"""
TOTAL = STEP * len(PARTS) + HOLD


def timeline(once):
    pc = lambda t: f"{100 * t / TOTAL:.3f}%"
    css = [f"    .a {{ animation-duration: {TOTAL:g}s; animation-iteration-count: {1 if once else 'infinite'}; "
           "animation-timing-function: ease-out; animation-fill-mode: both; }"]
    for i in range(len(PARTS)):
        t = i * STEP
        hidden, shown = "opacity:0; transform: translateY(20px)", "opacity:1; transform: translateY(0)"
        if i:
            css.append(f"    .m{i} {{ animation-name: m{i}; }} @keyframes m{i} {{ 0%,{pc(t)} {{ {hidden} }} {pc(t + MOVE)},100% {{ {shown} }} }}")
        start = "0% { opacity:1 }" if i == 0 else f"0%,{pc(t)} {{ opacity:0 }} {pc(t + MOVE)} {{ opacity:1 }}"
        last = STEP * len(PARTS)                     # ankka is lit again on the finished picture
        end = (f"{pc(last)} {{ opacity:0 }} {pc(last + MOVE)},100% {{ opacity:1 }}" if i == 0 else "100% { opacity:0 }")
        css.append(f"    .f{i} {{ animation-name: f{i}; }} @keyframes f{i} {{ {start} {pc(t + STEP)} {{ opacity:1 }} "
                   f"{pc(t + STEP + 0.3)} {{ opacity:0 }} {end} }}")
    if once:
        css.append("    @media (prefers-reduced-motion: reduce) { .a { animation: none; } .off { opacity: 0; } }")
    return "\n" + "\n".join(css)


def part(i, animated):
    pid, (x, y, w, h), cls, name, lines = PARTS[i]
    cx, root = x + w / 2, " root" if pid == "ankka" else ""
    moving = f' class="a m{i}"' if animated and i else ""
    rect = f'x="{x}" y="{y}" width="{w}" height="{h}" rx="18"'
    out = [f'  <g id="{pid}"{moving}>']
    if pid in EXTRA:
        out.append("    " + EXTRA[pid])
    out += [f'    <rect class="{cls}" {rect}/>',
            f'    <text class="mono name{root}" x="{cx:g}" y="{y + 90}" text-anchor="middle">{name}</text>']
    out += [f'    <text class="sans sub" x="{cx:g}" y="{y + 190 + 62 * k}" text-anchor="middle">{s}</text>' for k, s in enumerate(lines)]
    if animated:
        out.append(f'    <rect class="focus a f{i}{" off" if i else ""}" {rect}/>')
    elif i == 0:
        out.append(f'    <rect class="focus" {rect}/>')
    return "\n".join(out + ["  </g>"])


def svg(path, title, animated, profile=False):
    frame = 'viewBox="1000 180 1840 1820" width="1840" height="1820"' if profile else 'viewBox="0 0 3840 2160" width="3840" height="2160"'
    css = ("" if profile else "\n    " + IMPORT) + STYLE + (timeline(profile) if animated else "")
    body = "\n".join(part(i, animated) for i in range(len(PARTS)))
    text = f"""<svg xmlns="http://www.w3.org/2000/svg" {frame} role="img" aria-labelledby="t d">
  <title id="t">{title}</title>
  <desc id="d">{DESC}</desc>
  <style>{css}
  </style>
  <defs>
    {ARROW}{"" if profile else BG_DEFS}
  </defs>
{"" if profile else BG}
{body}
</svg>
"""
    with open(os.path.join(SRC, path), "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote", path)


svg("diagrams/DG-34.svg", "DG-34: the ankka family", False)
svg("motion/AN-17.svg", "AN-17: the ankka family", True)
svg("profile/ankka-family-dark.svg", "The ankka family", True, profile=True)
