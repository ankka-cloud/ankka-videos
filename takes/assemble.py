#!/usr/bin/env python3
"""Assemble an episode from its beats: the voice sets each beat's length, the script names its picture.

    takes/assemble.py X1            a 1080p draft, ~/Movies/ankka-videos/X1/X1-draft.mp4
    takes/assemble.py X1 --final    the 4K master, ~/Movies/ankka-videos/X1/X1.mp4
    takes/assemble.py X1 --plan     what each beat will show and what is missing; renders nothing
    takes/assemble.py --plan        the same for every episode

Per beat, the voice is ~/Movies/ankka-videos/<id>/voice/bNN.wav (takes/voice.py). The picture is,
in this order:
  1. takes/<id>/visuals.json, {"5": "DG-03", "6": "/path/to/clip.mp4"}: an id or a file.
     "DG-01@0.5,0.3,1.5" zooms 1.5 times on a point (fractions of the frame).
     {"card": "CD-06", "edits": ["line1=ankka init orders"]} renders a card template.
     {"1": "DG-02", "3": "DG-03"} changes the picture inside the beat: DG-03 from sentence 3.
  2. ~/Movies/ankka-videos/<id>/screen/bNN.(mp4|mov|mkv): that beat's screen capture, fitted to the
     voice (sped up when it is longer, its last frame held when it is shorter)
  3. the first AN-, DG- or CD- id the script's cue names; "title card", "section card: ..." and
     "end card: ..." are rendered from the card templates with this episode's words
  4. otherwise the previous beat's picture is held, and the beat is reported as missing one

Also written: <id>.srt (the read-out, timed by beat) and <id>-chapters.txt.
"""
import glob, json, os, re, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RENDER = os.path.join(ROOT, "visuals", "render")
CARDS = os.path.join(ROOT, "visuals", "src", "cards")
MOTION = os.path.join(ROOT, "visuals", "src", "motion")
BASE = "0x111f26"                      # style.md's base colour: fades go through it
LEAD, TAIL, FADE = 0.15, 0.45, 0.3     # silence before and after a beat's words; the fade between pictures
SILENT = {"title": 3.0, "section": 2.0, "end": 8.0, "other": 2.0}


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode:
        sys.exit(f"failed: {' '.join(cmd[:6])} ...\n{r.stderr[-2000:]}")
    return r


def header(ep):
    text = open(voice.script_path(ep), encoding="utf-8").read()
    title = re.search(r"^# \w+: (.+)$", text, re.M).group(1).strip()
    docs = re.search(r"Pairs with\s+`([^`]+)`", text)
    return title, (docs.group(1).replace("docs/", "") if docs else "")


def table(ep):
    """{beat: the Screen cell of the Beats table}"""
    text = open(voice.script_path(ep), encoding="utf-8").read()
    m = re.search(r"^## Beats\s*$(.*?)(?=^## |\Z)", text, re.S | re.M)
    out = {}
    for line in (m.group(1) if m else "").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 2 and re.match(r"\d+", cells[0]):
            out[int(re.match(r"\d+", cells[0]).group())] = cells[1].replace("`", "")
    return out


def version():
    readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
    m = re.search(r"Recorded against ankka v([\d.]+\d)", readme)
    return os.environ.get("ANKKA_VIDEO_VERSION") or (m.group(1) if m else "")


def numbered(ep):
    title, _ = header(ep)
    return f"{ep[1:]}. {title}" if ep[0] == "Q" else title


def card(ep, out, kind, cue):
    """Render this episode's title, section or end card; returns the PNG's path."""
    cards = os.path.join(out, "cards")
    os.makedirs(cards, exist_ok=True)
    v = f"ankka {version()}"
    if kind == "title":
        title, _ = header(ep)
        series = {"Q": "build on ankka", "X": "how ankka works", "L": "build on ankka"}.get(ep[0], "")
        png, tpl = os.path.join(cards, "title.png"), "CD-01.svg"
        edits = [f"series={series}", f"number={ep[1:] if ep[0] == 'Q' else ''}", f"title={title}", f"version={v}"]
    elif kind == "section":
        m = re.search(r'section card: ([^.]+)\.|CD-02 "([^"]+)"', cue)
        name = (m.group(1) or m.group(2)) if m else cue
        png, tpl = os.path.join(cards, re.sub(r"\W+", "-", name.lower()).strip("-") + ".png"), "CD-02.svg"
        edits = [f"section={name}"]
    else:
        ids = [i for i in re.findall(r"\b([DQLXBP]\d+)\b", cue.split("card", 1)[-1]) if glob.glob(
            os.path.join(voice.SCRIPTS, f"{i}-*.md"))]
        png, tpl, edits = os.path.join(cards, "end.png"), "CD-04.svg", [f"version={v}"]
        for k, base in enumerate((0, 3)):          # CD-04's texts: label, title, page; twice
            if k < len(ids):
                label = "next" if k == 0 else ("the why" if ids[k][0] == "X" else "then")
                edits += [f"text:{base}={label}", f"text:{base + 1}={numbered(ids[k])}", f"text:{base + 2}={header(ids[k])[1]}"]
            else:
                edits.append(f"hide-g:{k}")
    stamp = png + ".txt"
    if not (os.path.exists(png) and os.path.exists(stamp) and open(stamp).read() == "\n".join(edits)):
        run(["node", os.path.join(MOTION, "card.mjs"), os.path.join(CARDS, tpl), png, *edits])
        open(stamp, "w").write("\n".join(edits))
    return png


def by_id(vid):
    for p in (os.path.join(RENDER, vid, f"{vid}.mp4"), os.path.join(RENDER, f"{vid}.png")):
        if os.path.exists(p):
            return p
    return None


def continues(path, held):
    """Whether path is the next cut of the animation already on screen: AN-17-2.mp4 after AN-17-1.mp4."""
    a, b = (re.match(r"(AN-\d+)-\d+\.mp4$", os.path.basename(p or "")) for p in (path, held))
    return bool(a and b and a.group(1) == b.group(1))


def label(spec):
    """A visuals.json entry in a few words, for the plan."""
    if isinstance(spec, dict):
        return spec["card"] if "card" in spec else "code card: " + (spec["code"].get("title") or "")
    return spec


def named(ep, out, spec, plan):
    """(path, zoom, note) for one entry of visuals.json."""
    if isinstance(spec, dict) and "code" in spec:
        import hashlib
        key = hashlib.sha1(json.dumps(spec, sort_keys=True).encode()).hexdigest()[:12]
        png = os.path.join(out, "cards", f"code-{key}.png")
        if not plan and not os.path.exists(png):
            os.makedirs(os.path.dirname(png), exist_ok=True)
            json.dump(spec["code"], open(png[:-4] + ".json", "w"))
            run([sys.executable, os.path.join(CARDS, "codecard.py"), png[:-4] + ".json", png[:-4] + ".svg"])
            run(["node", os.path.join(MOTION, "card.mjs"), png[:-4] + ".svg", png])
        return png, None, "code card: " + (spec["code"].get("title") or spec["code"]["panels"][0].get("label", ""))
    if isinstance(spec, dict):
        png = os.path.join(out, "cards", re.sub(r"\W+", "-", "-".join([spec["card"]] + spec.get("edits", [])))[:80] + ".png")
        if not plan and not os.path.exists(png):
            os.makedirs(os.path.dirname(png), exist_ok=True)
            run(["node", os.path.join(MOTION, "card.mjs"), os.path.join(CARDS, spec["card"] + ".svg"), png, *spec.get("edits", [])])
        return png, None, spec["card"]
    name, _, zoom = spec.partition("@")
    p = os.path.expanduser(name) if os.path.exists(os.path.expanduser(name)) else by_id(name)
    if not p:
        sys.exit(f"{ep}: visuals.json names {name}, which is neither a file nor a rendered id")
    return p, ([float(x) for x in zoom.split(",")] if zoom else None), spec


def screen_clip(ep, out, n):
    """The beat's screen clip: beside this voice, or in the default root when the voice is a generated one."""
    for root in (out, os.path.join(os.path.expanduser("~/Movies/ankka-videos"), ep)):
        for ext in ("mp4", "mov", "mkv"):
            p = os.path.join(root, "screen", f"b{n:02d}.{ext}")
            if os.path.exists(p):
                return p
    return None


def picture(ep, out, n, cue, overrides, plan):
    """(path or None, kind, note) for one beat."""
    p = screen_clip(ep, out, n)
    if p:
        return p, "screen", os.path.basename(p)
    low = cue.lower()
    kind = ("title" if re.search(r"title card|cd-01|^the mark", low) else
            "section" if re.search(r"section card|cd-02", low) else
            "end" if re.search(r"end card|cd-04", low) else None)
    m = re.search(r"\b((?:AN|DG)-\d+(?:-(?:python|typescript|rust|java|kotlin))?)\b", cue)
    if kind == "section" and re.search(r"\bSC-\d+|: .*\.\s+\S", cue) and not m:
        # a section card followed by a screen capture: the card opens the beat, the capture is owed
        return (None if plan else card(ep, out, kind, cue)), "section", "section card only; the screen capture is missing"
    if kind and not (kind == "section" and m):
        return (None if plan else card(ep, out, kind, cue)), kind, f"{kind} card"
    if m:
        p = by_id(m.group(1))
        return (p, "render", m.group(1)) if p else (None, "missing", f"{m.group(1)} is not rendered")
    return None, "missing", "no picture"


def clean(src, dst, total):
    """One beat's voice: trimmed, lightly denoised, LEAD of silence before it, padded to the beat."""
    trim = "silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.05"
    af = (f"highpass=f=70,afftdn=nr=8:nf=-52,{trim},areverse,{trim},areverse,"
          f"adelay={int(LEAD * 1000)}:all=1,apad=whole_dur={total:.3f}")
    run(["ffmpeg", "-y", "-v", "error", "-i", src, "-af", af, "-t", f"{total:.3f}", "-ar", "48000", "-ac", "1", dst])


TRIM = "silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.05"


def length(src, af):
    r = run(["ffmpeg", "-v", "error", "-i", src, "-af", f"{af},ashowinfo", "-f", "null", "-"])
    pts = re.findall(r"pts_time:([\d.]+).*?nb_samples:(\d+)", r.stderr)
    return (float(pts[-1][0]) + int(pts[-1][1]) / 48000) if pts else voice.duration(src)


def spoken(src):
    """(silence cut from the front, length of the words) for a beat's file."""
    return voice.duration(src) - length(src, TRIM), length(src, f"{TRIM},areverse,{TRIM},areverse")


def timings(wav, words, cut, words_len):
    """[(start, end)] of each sentence, in seconds from the start of the beat."""
    parts, js = voice.sentences(words), wav[:-4] + ".json"
    if os.path.exists(js) and os.path.getmtime(js) >= os.path.getmtime(wav) - 5:
        spans = json.load(open(js))
        if len(spans) == len(parts):
            return [(LEAD + max(a - cut, 0), LEAD + max(b - cut, 0)) for a, b in spans]
    total, at, out = sum(len(s) for s in parts), LEAD, []
    for s in parts:                                   # no alignment: share the time out by length
        out.append((at, at + words_len * len(s) / total))
        at = out[-1][1]
    return out


def stamp(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def assemble(ep, final=False, plan=False):
    out = os.path.join(voice.OUT, ep)
    work = os.path.join(out, "work")
    screens = table(ep)
    ov_path = os.path.join(HERE, ep, "visuals.json")
    overrides = json.load(open(ov_path)) if os.path.exists(ov_path) else {}
    w, h = (3840, 2160) if final else (1920, 1080)
    rows, held, t = [], None, 0.0
    assemble.zoom = None
    for n, cue, words in voice.beats(ep):
        cue_all = cue if re.search(r"(AN|DG|CD)-\d|card|^the mark", cue) else f"{cue} | {screens.get(n, '')}"
        path, kind, note = picture(ep, out, n, cue_all, overrides, plan)
        if str(n) in overrides:
            o = overrides[str(n)]
            path, kind, note = None, "override", ("; ".join(f"{k}: {label(v)}" for k, v in o.items()) if isinstance(o, dict) and "card" not in o and "code" not in o
                                                   else label(o))
        wav = voice.wav(ep, n)
        has_voice = bool(words) and os.path.exists(wav)
        rows.append(dict(n=n, cue=cue, words=words, path=path, kind=kind, note=note, wav=wav if has_voice else None,
                         owed=bool(words) and not has_voice))
    if plan:
        miss = [r for r in rows if r["kind"] == "missing" or "missing" in r["note"]]
        owed = [r for r in rows if r["owed"]]
        print(f"\n{ep}  {header(ep)[0]}: {len(rows)} beats, {len(owed)} without voice, {len(miss)} without a picture")
        for r in rows:
            flag = "!" if r in miss else " "
            print(f"  {flag} {r['n']:2}  {'voice' if r['wav'] else '-----'}  {r['note'][:44]:44}  {r['cue'][:70]}")
        return
    if any(r["owed"] for r in rows):
        print(f"{ep}: no voice yet for beats {[r['n'] for r in rows if r['owed']]}; they are left out")
        rows = [r for r in rows if not r["owed"]]
    os.makedirs(work, exist_ok=True)
    segs, wavs, subs, chapters, missing = [], [], [], [], []
    fit = f"scale={w}:{h}:force_original_aspect_ratio=decrease:flags=lanczos,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:color={BASE},setsar=1,fps=30"
    for r in rows:
        n = r["n"]
        o = overrides.get(str(n))
        # the beat's shots: [(first sentence, path, zoom, note)]
        own = screen_clip(ep, out, n)
        if isinstance(o, dict) and "card" not in o and "code" not in o:
            if "screen" in o.values() and not own:
                sys.exit(f"{ep}: beat {n} names its screen clip in visuals.json and there is none; run takes/cut.py {ep}")
            shots = [(int(k), *((own, None, "screen") if v == "screen" else named(ep, out, v, False)))
                     for k, v in sorted(o.items(), key=lambda kv: int(kv[0]))]
            r["kind"] = "override"
        elif o is not None:
            shots, r["kind"] = [(1, *named(ep, out, o, False))], "override"
        else:
            if r["path"] is None and r["kind"] == "missing":
                missing.append(n)
            shots = [(1, r["path"], None, r["note"])]
        cut, words_len = spoken(r["wav"]) if r["wav"] else (0.0, 0.0)
        times = timings(r["wav"], r["words"], cut, words_len) if r["wav"] else []
        first = shots[0][1] or held or os.path.join(RENDER, "bg-wide.png")
        first_clip = voice.duration(first) if not first.endswith(".png") else 0.0
        if r["wav"]:
            d = LEAD + words_len + TAIL + (5.0 if r["kind"] == "end" else 0.0)   # the end card stays up
            if first_clip and r["kind"] != "screen" and len(shots) == 1:
                d = max(d, first_clip)                # an animation always plays through
        else:
            d = first_clip or SILENT.get(r["kind"], SILENT["other"])
        if r["kind"] in ("title", "section"):
            d = max(d, SILENT[r["kind"]])             # a card is never up for less than its own length
        d = round(d * 30) / 30
        # each shot starts a moment before its sentence
        starts = [0.0] + [round(max(times[k - 1][0] - 0.2, 0) * 30) / 30 for k, *_ in shots[1:]]
        if r["kind"] == "screen" and re.search(r"section card|cd-02", r["cue"].lower()):
            # a section card opens the beat, then the capture
            shots = [(0, card(ep, out, "section", r["cue"]), None, "section card")] + shots
            starts = [0.0, SILENT["section"]]
        for i, (k, path, zoom, note) in enumerate(shots):
            path = path or held or os.path.join(RENDER, "bg-wide.png")
            same = (path, zoom) == (held, assemble.zoom) or continues(path, held)   # no fade: it is one picture
            held, assemble.zoom = path, zoom
            sd = (starts[i + 1] if i + 1 < len(shots) else d) - starts[i]
            is_clip = not path.endswith(".png")
            clip_len = voice.duration(path) if is_clip else 0.0
            pre = ""
            if zoom:
                cx, cy, z = zoom
                pre = (f"crop=iw/{z}:ih/{z}:min(max(iw*{cx}-iw/{2 * z}\\,0)\\,iw-iw/{z})"
                       f":min(max(ih*{cy}-ih/{2 * z}\\,0)\\,ih-ih/{z}),")
            fade = "" if same else f",fade=t=in:st=0:d={FADE}:color={BASE}"
            if not is_clip:
                src, vf = ["-loop", "1", "-framerate", "30", "-i", path], pre + fit + fade
            elif (r["kind"] == "screen" or note == "screen") and clip_len > sd:
                src, vf = ["-i", path], f"setpts=PTS*{sd / clip_len:.5f},{pre}{fit}{fade}"
            else:
                src, vf = ["-i", path], f"{pre}{fit},tpad=stop_mode=clone:stop_duration={max(sd - clip_len, 0) + 1:.2f}{fade}"
            seg = os.path.join(work, f"b{n:02d}-{i}.mp4")
            run(["ffmpeg", "-y", "-v", "error", *src, "-an", "-vf", vf, "-t", f"{sd:.3f}", "-c:v", "libx264",
                 "-preset", "slow" if final else "veryfast", "-crf", "16" if final else "20", "-pix_fmt", "yuv420p", seg])
            segs.append(seg)
            print(f"  beat {n:2}{'.' + str(k) if len(shots) > 1 else '  '}  {sd:5.1f} s  {note}")
        aud = os.path.join(work, f"b{n:02d}.wav")
        if r["wav"]:
            clean(r["wav"], aud, d)
            subs += [(t + a, t + b, s) for (a, b), s in zip(times, voice.sentences(r["words"]))]
        else:
            run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", f"{d:.3f}", aud])
        if r["kind"] == "section":
            m = re.search(r'section card: ([^.]+)\.|CD-02 "([^"]+)"', r["cue"] + " | " + screens.get(n, ""))
            chapters.append((t, (m.group(1) or m.group(2)) if m else f"beat {n}"))
        wavs.append(aud)
        t += d
    vlist, alist = os.path.join(work, "video.txt"), os.path.join(work, "audio.txt")
    open(vlist, "w").write("".join(f"file '{s}'\n" for s in segs))
    open(alist, "w").write("".join(f"file '{s}'\n" for s in wavs))
    name = os.path.join(out, f"{ep}.mp4" if final else f"{ep}-draft.mp4")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", vlist, "-f", "concat", "-safe", "0", "-i", alist,
         "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k",
         "-movflags", "+faststart", "-shortest", name])
    with open(os.path.join(out, f"{ep}.srt"), "w", encoding="utf-8") as f:
        for i, (a, b, s) in enumerate(subs, 1):
            f.write(f"{i}\n{stamp(a)} --> {stamp(b)}\n{s}\n\n")
    with open(os.path.join(out, f"{ep}-chapters.txt"), "w", encoding="utf-8") as f:
        for a, s in [(0.0, "Start")] + [c for c in chapters if c[0] > 0]:
            f.write(f"{int(a) // 60}:{int(a) % 60:02d} {s}\n")
    print(f"{name}\n{int(t) // 60}:{int(t) % 60:02d}, {len(segs)} beats"
          + (f"; beats {missing} have no picture and hold the one before" if missing else ""))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    plan, final = "--plan" in sys.argv, "--final" in sys.argv
    eps = args or sorted(os.path.basename(f).split("-")[0] for f in glob.glob(os.path.join(voice.SCRIPTS, "[A-Z]*-*.md"))
                         if not f.endswith("README.md"))
    if not args and not plan:
        sys.exit(__doc__)
    for ep in eps:
        assemble(ep, final=final, plan=plan)


if __name__ == "__main__":
    main()
