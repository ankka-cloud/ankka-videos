#!/usr/bin/env python3
"""Cut a screen recording of a take into one clip per beat, from the log its steps.sh wrote.

    takes/cut.py Q2                      newest recording in ~/Movies/ankka-videos/raw, newest log
    takes/cut.py Q2 recording.mkv        that recording
    takes/cut.py Q2 --shift 0.4          the picture is 0.4 s late against the log: move every cut
    takes/cut.py Q2 --plan               list the clips and what would be trimmed; cut nothing

Record the whole take in one go (OBS, or anything that writes a file when recording starts), driving
visuals/src/demo/<id>/steps.sh; never stop the recording in between. The log
(~/Movies/ankka-videos/<id>/beats-*.log) says when each beat and each command happened; the recording's
creation time says when it started. Each beat becomes ~/Movies/ankka-videos/<id>/screen/bNN.mp4, with
no sound, which takes/assemble.py fits to that beat's voice.

Inside a clip, dead time goes: the wait before Enter is cut to a second, and a command that runs longer
than eight seconds keeps its first and last moments at speed and time-lapses the middle. A `look`
(reading an editor) is kept whole. --start <epoch seconds> overrides when the recording started.
"""
import glob, os, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice

ROOT = os.environ.get("ANKKA_VIDEO_OUT") or os.path.expanduser("~/Movies/ankka-videos")
WAIT, LONG, EDGE, LAPSE, PAD = 1.0, 8.0, 2.5, 3.0, 0.3


def events(path):
    out = []
    for line in open(path, encoding="utf-8"):
        t, kind, *text = line.rstrip("\n").split(" ", 2)
        out.append((float(t), kind, text[0] if text else ""))
    return out


def clips(ev):
    """{beat: (start, end)} from the log."""
    out, cur, marks = {}, None, {}
    for t, kind, text in ev:
        if kind in ("beat", "off", "end"):
            if cur:
                out[cur[0]] = (cur[1], t)
            for n, a in marks.items():
                out[n] = (a, t)
            cur, marks = ((int(text), t) if kind == "beat" else None), {}
        elif kind == "mark":
            marks[int(text)] = t
    return out


def pieces(ev, a, b):
    """[(from, to, speed)] covering a..b with the dead time taken out."""
    cuts = []                                   # (from, to, seconds it should take)
    inside = [e for e in ev if a <= e[0] <= b]
    for (t0, k0, _), (t1, k1, _) in zip(inside, inside[1:]):
        if k0 == "show" and k1 == "run" and t1 - t0 > WAIT:
            cuts.append((t0 + WAIT, t1, 0.0))
        elif k0 == "run" and t1 - t0 > LONG and k1 in ("done", "beat", "off", "end", "mark", "show"):
            cuts.append((t0 + EDGE, t1 - EDGE, LAPSE))
    out, at = [], a
    for c0, c1, secs in cuts:
        if c0 > at:
            out.append((at, c0, 1.0))
        if secs:
            out.append((c0, c1, (c1 - c0) / secs))
        at = c1
    if b > at:
        out.append((at, b, 1.0))
    return out


def main():
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    flag = lambda name: sys.argv[sys.argv.index(name) + 1] if name in sys.argv else None
    if not args:
        sys.exit(__doc__)
    ep, plan = args[0], "--plan" in sys.argv
    args = [x for x in args if x not in (flag("--shift"), flag("--start"))]
    logs = sorted(glob.glob(os.path.join(ROOT, ep, "beats-*.log")))
    if not logs:
        sys.exit(f"{ep}: no beats-*.log in {os.path.join(ROOT, ep)}; drive the take with its steps.sh")
    ev = events(logs[-1])
    recs = sorted(glob.glob(os.path.join(ROOT, "raw", "*.m[kpo][v4]")), key=os.path.getmtime)
    rec = args[1] if len(args) > 1 else (recs[-1] if recs else sys.exit(f"no recording in {os.path.join(ROOT, 'raw')}"))
    length = voice.duration(rec)
    start = float(flag("--start") or os.stat(rec).st_birthtime) + float(flag("--shift") or 0)
    first, last = ev[0][0], ev[-1][0]
    print(f"log        {os.path.basename(logs[-1])}  {len(ev)} events over {last - first:.0f} s")
    print(f"recording  {os.path.basename(rec)}  {length:.0f} s, started {first - start:.1f} s before the log")
    if first < start - 1 or last > start + length + 1:
        sys.exit("the recording does not cover the log: it must start before steps.sh and stop after it.\n"
                 "If it is the right file, give its start with --start <epoch seconds>.")
    found = clips(ev)
    if not found:
        sys.exit("the log names no beat")
    out = os.path.join(ROOT, ep, "screen")
    work = os.path.join(out, "work")
    os.makedirs(work, exist_ok=True)
    for n, (a, b) in sorted(found.items()):
        a, b = max(a - PAD, start), min(b, start + length)
        ps = pieces(ev, a, b)
        kept = sum((q - p) / s for p, q, s in ps)
        lapse = sum(1 for *_, s in ps if s > 1)
        print(f"  beat {n:2}  {b - a:6.1f} s recorded  {kept:6.1f} s kept" + (f"  {lapse} time-lapse" if lapse else ""))
        if plan:
            continue
        parts = []
        for i, (p, q, s) in enumerate(ps):
            part = os.path.join(work, f"b{n:02d}-{i}.mp4")
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{p - start:.3f}", "-t", f"{q - p:.3f}", "-i", rec, "-an",
                            "-vf", f"setpts=PTS/{s:.4f},fps=30", "-c:v", "libx264", "-preset", "fast", "-crf", "14",
                            "-pix_fmt", "yuv420p", part], check=True)
            parts.append(part)
        lst = os.path.join(work, f"b{n:02d}.txt")
        open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy",
                        os.path.join(out, f"b{n:02d}.mp4")], check=True)
    if not plan:
        print(f"clips in {out}; assemble with takes/assemble.py {ep}")


if __name__ == "__main__":
    main()
