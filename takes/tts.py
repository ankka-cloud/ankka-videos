#!/usr/bin/env python3
"""Generate an episode's voice with ElevenLabs instead of the microphone, for comparison.

    ELEVENLABS_API_KEY=... takes/tts.py X1 george          every beat of X1 in that voice
    ELEVENLABS_API_KEY=... takes/tts.py X1 george 4        beat 4 again
    TTS_TAKES=4 ELEVENLABS_API_KEY=... takes/tts.py X1 george 4    four takes of beat 4 to choose from:
                                                           b04-take1.wav ... beside b04.wav, which is kept
    takes/tts.py X1 george 4 use 3                         make take 3 the beat (no key needed)
    ANKKA_VIDEO_OUT=~/Movies/ankka-videos/tts-george takes/assemble.py X1

Each voice gets its own root, ~/Movies/ankka-videos/tts-<voice>/<id>/voice/bNN.wav (and bNN.json, each
sentence's start and end in that file), so nothing
generated can overwrite a recorded take. The key is read from the environment and never written.
A voice is a name below or a voice id. TTS_MODEL picks the model (default eleven_multilingual_v2).
TTS_SAY="ankka=anka" respells a word for the model only; the script and the captions keep the word.
"""
import base64, json, os, subprocess, sys, urllib.request, urllib.error

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice

VOICES = {"george": "JBFqnCBsd6RMkjVDRZzb", "daniel": "onwK4e9ZLuTAKqWW03F9", "brian": "nPczCjzI2devNBz1zQrb",
          "dez": "yHx9q5iHmtVGKONrqrIf"}


def respell(text):
    for pair in filter(None, os.environ.get("TTS_SAY", "").split(",")):
        a, b = pair.split("=")
        text = text.replace(a, b)
    return text


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    ep, name = sys.argv[1], sys.argv[2]
    only = int(sys.argv[3]) if len(sys.argv) > 3 else None
    vid = VOICES.get(name.lower(), name)
    root = os.path.join(os.path.expanduser("~/Movies/ankka-videos"), f"tts-{name.lower()}")
    if len(sys.argv) > 5 and sys.argv[4] == "use":            # choose one of the takes made earlier
        base = os.path.join(root, ep, "voice", f"b{only:02d}")
        for ext in (".wav", ".json"):
            src = f"{base}-take{int(sys.argv[5])}{ext}"
            if os.path.exists(src):
                subprocess.run(["cp", src, base + ext], check=True)   # a new time, so the timings are read
            elif ext == ".wav":
                sys.exit(f"no {src}")
        return print(f"beat {only} is now take {sys.argv[5]}; assemble with ANKKA_VIDEO_OUT={root}")
    key = os.environ.get("ELEVENLABS_API_KEY") or sys.exit("set ELEVENLABS_API_KEY")
    takes = int(os.environ.get("TTS_TAKES", "1")) if only is not None else 1
    spoken = [b for b in voice.beats(ep) if b[2]]
    used = 0
    for i, (n, _, words) in enumerate(spoken):
        if only is not None and n != only:
            continue
        body = {"text": respell(words), "model_id": os.environ.get("TTS_MODEL", "eleven_multilingual_v2")}
        if i:
            body["previous_text"] = respell(spoken[i - 1][2])
        if i + 1 < len(spoken):
            body["next_text"] = respell(spoken[i + 1][2])
        for k in range(takes):
            tag = f"-take{k + 1}" if takes > 1 else ""
            req = urllib.request.Request(
                f"https://api.elevenlabs.io/v1/text-to-speech/{vid}/with-timestamps?output_format=mp3_44100_128",
                data=json.dumps(body).encode(), headers={"xi-api-key": key, "Content-Type": "application/json"})
            try:
                reply = json.load(urllib.request.urlopen(req, timeout=120))
            except urllib.error.HTTPError as e:
                sys.exit(f"beat {n}: {e.code} {e.read().decode()[:400]}")
            out = os.path.join(root, ep, "voice", f"b{n:02d}{tag}.wav")
            os.makedirs(os.path.dirname(out), exist_ok=True)
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "pipe:0", "-ar", "48000", "-ac", "1", out],
                           input=base64.b64decode(reply["audio_base64"]), check=True)
            # where each sentence starts and ends in the file, for pictures that change mid-beat and for captions
            al, spans, at = reply.get("alignment") or {}, [], 0
            if "".join(al.get("characters", [])) == body["text"]:
                for s in voice.sentences(body["text"]):
                    a = body["text"].index(s, at)
                    at = a + len(s)
                    spans.append([al["character_start_times_seconds"][a], al["character_end_times_seconds"][at - 1]])
                json.dump(spans, open(out[:-4] + ".json", "w"))
        used += len(body["text"]) * takes
        print(f"  beat {n:2}  {voice.duration(out):5.1f} s")
    print(f"{used} characters; assemble with ANKKA_VIDEO_OUT={root}")


if __name__ == "__main__":
    main()
