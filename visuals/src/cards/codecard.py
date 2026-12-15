#!/usr/bin/env python3
"""Write a code card as a 4K SVG, for a beat that reads code and has no screen capture.

    codecard.py <spec.json> <out.svg>

The spec: {"title": "...", "note": "...", "panels": [{"label": "ItemEntity.scala", "lines": [...]}]}.
A panel is code (mono) unless it has "prose": true, in which case its label is a heading and its
lines are sentences (sans). A line that starts with "»" is the one the voice is about: it gets the
amber bar, and the rest of the line keeps its indentation. Several panels sit side by side. The type shrinks until the longest line fits.
takes/assemble.py calls this for a visuals.json entry {"code": {...}}.
"""
import json, os, sys
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
LEFT, RIGHT, GAP, PAD = 320, 3520, 80, 90


def build(spec):
    head = open(os.path.join(HERE, "CD-06.svg"), encoding="utf-8").read()
    head = head[:head.index('  <rect class="glassbox"')]
    head = head.replace("text { dominant-baseline: middle; }", "text { dominant-baseline: middle; font-variant-ligatures: none; }")
    head = head.replace("CD-06 command card", escape(spec.get("title") or "code card"))
    panels = spec["panels"]
    n = len(panels)
    longest = max((len(l.removeprefix("»")) for p in panels if not p.get("prose") for l in p["lines"]), default=0)
    prose_longest = max((len(l.removeprefix("»")) for p in panels if p.get("prose") for l in p["lines"]), default=0)
    room = (RIGHT - LEFT - GAP * (n - 1)) / n
    size = int(min(80, (room - 2 * PAD) / (0.6 * longest))) if longest else 64
    psize = int(min(76, (room - 2 * PAD) / (0.5 * prose_longest))) if prose_longest else 56
    widths = []
    for p in panels:
        chars = max(len(l.removeprefix("»")) for l in p["lines"])
        w = chars * (0.5 * psize if p.get("prose") else 0.6 * size) + 2 * PAD
        widths.append(room if n > 1 else max(w, 1500))
    total = sum(widths) + GAP * (n - 1)
    step = lambda p: (psize if p.get("prose") else size) * 1.6
    heights = [PAD * 2 + (130 if p.get("label") else 0) + step(p) * len(p["lines"]) for p in panels]
    h = max(heights)
    top = 1100 - h / 2 + (40 if spec.get("title") else 0)
    x0 = 1920 - total / 2
    out = [head]
    if spec.get("title"):
        out.append(f'  <text class="sans w600 ink" x="{x0:.0f}" y="{top - 120:.0f}" font-size="84">{escape(spec["title"])}</text>')
    x = x0
    for p, w in zip(panels, widths):
        prose = p.get("prose")
        out.append(f'  <rect class="glassbox" x="{x:.0f}" y="{top:.0f}" width="{w:.0f}" height="{h:.0f}" rx="24"/>')
        y = top + PAD
        if p.get("label"):
            cls, fs = ("sans w500 ink", 80) if prose else ("mono w400 ink3", 48)
            out.append(f'  <text class="{cls}" x="{x + PAD:.0f}" y="{y + 20:.0f}" font-size="{fs}">{escape(p["label"])}</text>')
            y += 130
        s = step(p)
        for line in p["lines"]:
            mark = line.startswith("»")
            text = line.removeprefix("»")
            mid = y + s / 2
            if mark:
                out.append(f'  <rect x="{x + 30:.0f}" y="{y:.0f}" width="{w - 60:.0f}" height="{s:.0f}" rx="10" fill="rgba(240,184,60,0.13)"/>')
                out.append(f'  <rect x="{x + 30:.0f}" y="{y:.0f}" width="10" height="{s:.0f}" rx="5" fill="#f0b83c"/>')
            cls = ("sans w400 " if prose else "mono w400 ") + ("ink" if mark or not prose else "ink2")
            out.append(f'  <text xml:space="preserve" class="{cls}" x="{x + PAD:.0f}" y="{mid:.0f}" font-size="{psize if prose else size}">{escape(text)}</text>')
            y += s
        x += w + GAP
    if spec.get("note"):
        out.append(f'  <text class="sans w400 ink3" x="1920" y="{top + h + 130:.0f}" font-size="60" text-anchor="middle">{escape(spec["note"])}</text>')
    out.append("</svg>\n")
    return "\n".join(out)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    open(sys.argv[2], "w", encoding="utf-8").write(build(json.load(open(sys.argv[1], encoding="utf-8"))))
