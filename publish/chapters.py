#!/usr/bin/env python3
"""Write an episode's YouTube chapters into its upload sheet, from the captions of the assembled draft.

    publish/chapters.py I1                    reads ~/Movies/ankka-videos/tts-dez/I1/I1.srt
    publish/chapters.py I1 <path to .srt>     or the captions of another take

The sheet, publish/<id>.md, names its chapters under "## Chapter titles" as `<beat>: <title>` lines.
Each chapter starts where its beat's first sentence starts in the captions, so run this again after
every assembly. The result replaces the block between the two chapter markers in the sheet, and the
description ready to paste, without the markers, is written to publish/<id>-description.txt.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "takes"))
import voice


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    ep = sys.argv[1]
    srt = sys.argv[2] if len(sys.argv) > 2 else os.path.expanduser(f"~/Movies/ankka-videos/tts-dez/{ep}/{ep}.srt")
    sheet = os.path.join(HERE, f"{ep}.md")
    text = open(sheet, encoding="utf-8").read()
    titles = dict(re.findall(r"^(\d+): (.+)$", text.split("## Chapter titles")[1].split("\n## ")[0], re.M))
    cues = re.findall(r"(\d\d):(\d\d):(\d\d),\d+ --> .*\n(.+)", open(srt, encoding="utf-8").read())
    starts = {line.strip(): int(h) * 3600 + int(m) * 60 + int(s) for h, m, s, line in reversed(cues)}
    lines = []
    for n, _, words in voice.beats(ep):
        if str(n) not in titles or not words:
            continue
        first = voice.sentences(words)[0].strip()
        if first not in starts:
            sys.exit(f"beat {n}: its first sentence is not in {srt}; assemble again")
        t = 0 if not lines else starts[first]
        lines.append(f"{t // 60}:{t % 60:02d} {titles[str(n)]}")
    block = "<!-- chapters:start -->\n" + "\n".join(lines) + "\n<!-- chapters:end -->"
    text = re.sub(r"<!-- chapters:start -->.*?<!-- chapters:end -->", lambda _: block, text, flags=re.S)
    open(sheet, "w", encoding="utf-8").write(text)
    # the description as it is pasted: the sheet's block, without the two marker lines
    body = text.split("## Description")[1].split("```text\n")[1].split("```")[0]
    body = re.sub(r"<!-- chapters:(start|end) -->\n", "", body)
    open(os.path.join(HERE, f"{ep}-description.txt"), "w", encoding="utf-8").write(body)
    print("\n".join(lines))


if __name__ == "__main__":
    main()
