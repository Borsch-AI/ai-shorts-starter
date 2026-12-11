"""A small gate: it reads a script before anything slow (voice, render) runs.

    python gate.py scripts/<id>.json

No problems: it prints "go" and exits 0. Problems: it lists them and exits 1, and the AI fixes the script.
The AI may edit the script, never this file. Change the limits below to fit your channel.
"""
import json
import re
import sys
from pathlib import Path

MAX_WORDS = 90          # about 40 seconds of speech
MAX_HOOK_WORDS = 7      # the words on frame 0
MAX_TITLE_CHARS = 60
SAME_OPENING = 0.45     # share of words two first lines may have in common
HISTORY = 10            # how many earlier scripts to compare with


def words(text: str) -> list:
    return re.findall(r"[a-z0-9$%']+", text.lower())


def overlap(a: str, b: str) -> float:
    x, y = set(words(a)), set(words(b))
    return len(x & y) / len(x | y) if x and y else 0.0


def check(path: Path) -> list:
    s = json.loads(path.read_text(encoding="utf-8"))
    lines = s.get("lines") or []
    sources = s.get("sources") or {}
    problems = []

    if not lines:
        return ["no lines"]
    n = sum(len(words(l.get("text", ""))) for l in lines)
    if n > MAX_WORDS:
        problems.append(f"too many words: {n}, at most {MAX_WORDS}")

    for i, l in enumerate(lines, 1):
        key = l.get("fact")
        if key and not str(sources.get(key, "")).startswith("http"):
            problems.append(f"line {i} states a fact ('{key}') with no source link")
    if not sources:
        problems.append("no sources at all: every fact needs its primary source")

    if s.get("frame0") != "moving":
        problems.append('frame0 must be "moving": a still title card on frame 0 loses most viewers in second 1')
    if lines[0].get("text", "").rstrip().endswith("?"):
        problems.append("line 1 is a question: say the news itself")
    hook = len(words(s.get("hook_title", "")))
    if hook > MAX_HOOK_WORDS:
        problems.append(f"hook_title has {hook} words, at most {MAX_HOOK_WORDS}")
    title = (s.get("posts") or {}).get("youtube_title", "")
    if not title:
        problems.append("posts.youtube_title missing")
    elif len(title) > MAX_TITLE_CHARS:
        problems.append(f"title has {len(title)} characters, at most {MAX_TITLE_CHARS}")

    earlier = sorted(p for p in path.parent.glob("*.json") if p != path)[-HISTORY:]
    for p in earlier:
        try:
            first = json.loads(p.read_text(encoding="utf-8"))["lines"][0]["text"]
        except (KeyError, IndexError, ValueError):
            continue
        if overlap(lines[0].get("text", ""), first) > SAME_OPENING:
            problems.append(f"line 1 repeats the opening of {p.name}: \"{first[:60]}\"")
            break
    return problems


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    found = check(Path(sys.argv[1]))
    for p in found:
        print("FAIL ", p)
    print("go" if not found else f"{len(found)} problem(s): fix the script and run the gate again")
    sys.exit(1 if found else 0)
