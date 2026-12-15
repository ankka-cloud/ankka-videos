#!/usr/bin/env python3
"""Record an episode's voice-over one beat at a time.

    takes/voice.py X1            every beat, skipping the ones already recorded
    takes/voice.py X1 4          start at beat 4 (re-record it and carry on)
    takes/voice.py X1 4 --only   beat 4 and nothing else
    takes/voice.py --list        every episode, its beats and how many are recorded

The words come from the script's "## Read-out" section (`**N** [cue]` then the words), or from the
Voice column of its Beats table when it has no read-out (Q1). Each beat is written to
~/Movies/ankka-videos/<id>/voice/bNN.wav, 48 kHz mono, so a wrong sentence is one beat again and
the assembly needs no cutting. A beat with no words (a title card) is skipped.

Microphone: the first input whose name contains VOICE_MIC (default "Yeti"), else the system default.
"""
import os, re, shutil, subprocess, sys, textwrap, time, glob, termios, tty

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.join(HERE, "..", "scripts")
OUT = os.environ.get("ANKKA_VIDEO_OUT") or os.path.expanduser("~/Movies/ankka-videos")
DIM, BOLD, RED, GREEN, AMBER, OFF = "\033[2m", "\033[1m", "\033[31m", "\033[32m", "\033[33m", "\033[0m"


def script_path(ep):
    hits = glob.glob(os.path.join(SCRIPTS, f"{ep}-*.md"))
    if not hits:
        sys.exit(f"no script for {ep} in scripts/")
    return hits[0]


def beats(ep):
    """[(number, cue, words)] for an episode, in order."""
    text = open(script_path(ep), encoding="utf-8").read()
    out = []
    m = re.search(r"^## Read-out\s*$(.*?)(?=^## |\Z)", text, re.S | re.M)
    if m:
        parts = re.split(r"^\*\*(\d+)\*\*[ \t]*", m.group(1), flags=re.M)
        for n, body in zip(parts[1::2], parts[2::2]):
            cue = ""
            c = re.match(r"\[(.*?)\]\s*", body, re.S)
            if c:
                cue, body = c.group(1), body[c.end():]
            out.append((int(n), " ".join(cue.split()), " ".join(body.split())))
        return out
    m = re.search(r"^## Beats\s*$(.*?)(?=^## |\Z)", text, re.S | re.M)
    for line in (m.group(1) if m else "").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and re.match(r"\d+", cells[0]):
            n = int(re.match(r"\d+", cells[0]).group())
            out.append((n, cells[1].replace("`", ""), cells[-1].replace("`", "")))
    return out


def sentences(words):
    return [s for s in re.split(r"(?<=[.?])\s+", words) if s]


def wav(ep, n):
    return os.path.join(OUT, ep, "voice", f"b{n:02d}.wav")


def duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


def microphone():
    want = os.environ.get("VOICE_MIC", "Yeti").lower()
    r = subprocess.run(["ffmpeg", "-hide_banner", "-f", "avfoundation", "-list_devices", "true", "-i", ""],
                       capture_output=True, text=True)
    audio = r.stderr.split("AVFoundation audio devices:")[-1]
    names = re.findall(r"\[\d+\] (.+)", audio)
    for name in names:
        if want in name.lower():
            return name
    return "default"


def key():
    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)
    try:
        tty.setcbreak(fd)
        return sys.stdin.read(1)
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old)


def show(ep, n, total, cue, words, state):
    cols = min(shutil.get_terminal_size().columns - 8, 76)
    print("\033[2J\033[H", end="")
    print(f"{DIM}{ep}  beat {n} of {total}   {len(words.split())} words{OFF}\n")
    if cue:
        print(textwrap.fill(f"[{cue}]", cols, initial_indent="    ", subsequent_indent="    ").join([DIM, OFF]) + "\n")
    for sentence in sentences(words):
        print(textwrap.fill(sentence, cols, initial_indent="    ", subsequent_indent="    ").join([BOLD, OFF]) + "\n")
    print(state)


def record(path, mic):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".part.wav"
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "avfoundation", "-i", f":{mic}",
                          "-ac", "1", "-ar", "48000", "-c:a", "pcm_s24le", "-flush_packets", "1", tmp],
                         stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    t0 = time.time()
    while time.time() - t0 < 5:                       # the device takes a moment to open
        if p.poll() is not None:
            sys.exit("ffmpeg could not open the microphone:\n" + p.stderr.read().decode()
                     + "\nGive this terminal microphone access in System Settings, Privacy & Security.")
        if os.path.exists(tmp) and os.path.getsize(tmp) > 4096:
            break
        time.sleep(0.02)
    return p, tmp


def stop(p, tmp, path):
    time.sleep(0.25)                                  # keep the tail of the last word
    try:
        p.communicate(b"q", timeout=5)
    except subprocess.TimeoutExpired:
        p.kill()
    os.replace(tmp, path)


def listing():
    for f in sorted(glob.glob(os.path.join(SCRIPTS, "[A-Z]*-*.md"))):
        ep = os.path.basename(f).split("-")[0]
        if ep == "README.md":
            continue
        bs = [b for b in beats(ep) if b[2]]
        done = [b for b in bs if os.path.exists(wav(ep, b[0]))]
        words = sum(len(b[2].split()) for b in bs)
        secs = sum(duration(wav(ep, b[0])) for b in done)
        print(f"{ep:4} {len(done):2}/{len(bs):2} beats  {words:5} words  about {words / 150:4.1f} min to read"
              + (f"  recorded {secs / 60:4.1f} min" if done else ""))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--list" in sys.argv or not args:
        return listing()
    ep = args[0]
    start = int(args[1]) if len(args) > 1 else None
    only = "--only" in sys.argv
    spoken = [b for b in beats(ep) if b[2]]
    if not spoken:
        sys.exit(f"{ep}: no words found in its script")
    mic = microphone()
    total = max(b[0] for b in spoken)
    i = 0
    if start is not None:
        i = next((k for k, b in enumerate(spoken) if b[0] >= start), len(spoken))
    while 0 <= i < len(spoken):
        n, cue, words = spoken[i]
        path = wav(ep, n)
        if start is None and os.path.exists(path):   # resume: skip what is already there
            i += 1
            continue
        have = f"{GREEN}recorded, {duration(path):.1f} s{OFF}   " if os.path.exists(path) else ""
        show(ep, n, total, cue, words,
             f"{have}{DIM}microphone: {mic}{OFF}\n\n    enter  record     s  skip     b  back     q  quit")
        k = key()
        if k == "q":
            break
        if k == "b":
            i, start = max(i - 1, 0), spoken[max(i - 1, 0)][0]
            continue
        if k == "s":
            i += 1
            continue
        if k not in "\n\r":
            continue
        show(ep, n, total, cue, words, f"{AMBER}    opening the microphone...{OFF}")
        p, tmp = record(path, mic)
        show(ep, n, total, cue, words, f"{RED}    ● recording{OFF}     enter  stop")
        while key() not in "\n\r":
            pass
        stop(p, tmp, path)
        while True:
            show(ep, n, total, cue, words,
                 f"{GREEN}    kept, {duration(path):.1f} s{OFF}\n\n    enter  next     r  again     p  play     q  quit")
            k = key()
            if k == "p":
                subprocess.run(["afplay", path])
                continue
            break
        if k == "q":
            break
        if k == "r":
            start = n                                 # stay on this beat even though the file exists
            continue
        if only:
            break
        start = n if start is not None else None
        i += 1
    print("\033[2J\033[H", end="")
    done = [b for b in spoken if os.path.exists(wav(ep, b[0]))]
    print(f"{ep}: {len(done)} of {len(spoken)} beats recorded, "
          f"{sum(duration(wav(ep, b[0])) for b in done):.0f} s, in {os.path.join(OUT, ep, 'voice')}")


if __name__ == "__main__":
    main()
