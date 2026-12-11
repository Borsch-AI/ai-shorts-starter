# ai-shorts-starter

A small Claude Code skill for making YouTube Shorts with an AI, from the Borsch Lab video
**"Can an AI-Made Channel Actually Make Money?"**

It is the smaller version I would build if I started over: four things, not my whole setup.

1. **A rules file** the AI reads on every run (`templates/CLAUDE.md`).
2. **Every video as a file**: lines, title, sources and post texts in their own fields, so code can check it
   (`templates/script.example.json`).
3. **A gate before anything slow**: a few lines of Python that read the script before voicing or rendering
   (`scripts/gate.py`). Too many words, a fact without a source, a still first frame, a repeated opening: it
   fails, and the AI fixes the script. The AI is not allowed to touch the gate.
4. **The real numbers, once a week**: views and how many people stayed, back to the AI, which turns them into
   at most one rule change (`weekly_numbers.md`).

Voice, video rendering and publishing are not included. Use whatever you like; the gate only needs the script
file.

## Install

Copy the skill folder into your Claude Code skills:

```
git clone https://github.com/Borsch-AI/ai-shorts-starter
cp -r ai-shorts-starter/skills/ai-shorts-starter ~/.claude/skills/
```

(or into `.claude/skills/` of one project). Then, in your channel's folder, ask Claude Code:
"Set up the ai-shorts-starter project", and after that "Make today's Short".

The gate also works on its own, Python 3, no packages:

```
python gate.py scripts/2026-12-10-atari-chess.json
```

## What is in here

```
skills/ai-shorts-starter/
  SKILL.md                    how Claude runs the workflow
  templates/CLAUDE.md         the rules file, edit the top for your channel
  templates/script.example.json
  scripts/gate.py             the gate; change the limits at the top
  weekly_numbers.md           the weekly numbers table and prompt
```

MIT licence. A starting point, not a finished product: change the rules and the gate to fit your channel.
