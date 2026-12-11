---
name: ai-shorts-starter
description: Run a small daily Shorts workflow with Claude Code. Set up a project with a rules file, write each video as a script file with a source for every fact, check it with a gate before voicing or rendering, and once a week turn the real YouTube numbers into a rule change. Use when the user wants to set up an AI-assisted Shorts channel, make today's Short script, run the gate on a script, or review the week's numbers.
---

# AI Shorts starter

A stripped-down version of the workflow from the Borsch Lab video "Can an AI-Made Channel Actually Make Money?".
It covers the script and the checks. Voice, video and publishing are yours to choose; this skill never publishes.

## Set up a project (once)

When the project has no `CLAUDE.md` with channel rules yet:

1. Copy `templates/CLAUDE.md` to the project root, `scripts/gate.py` to the project root as `gate.py`, and
   `templates/script.example.json` to `scripts/` in the project.
2. Ask the user two things and write the answers into the top of `CLAUDE.md`: the channel's topic, and the
   video length (the gate's `MAX_WORDS` is about 90 words for 40 seconds; set it to match).
3. Create an empty `changelog.md`.

## Make today's Short

1. Read `CLAUDE.md`. Its rules win over anything here.
2. Pick one topic and say in one line why it should travel.
3. Find the primary source for every fact: release notes, the official blog, the paper. If a fact has none,
   drop the fact.
4. Write the video into `scripts/<YYYY-MM-DD>-<slug>.json` in the shape of `script.example.json`. Mark each line
   that states a fact with `"fact": "<key>"` and put the link under `sources.<key>`.
5. Run `python gate.py scripts/<id>.json`. If it prints `FAIL` lines, fix the script, not the gate, and run it
   again until it prints `go`.
6. Show the user the script and the gate result. Voicing, rendering and publishing happen only after that, with
   whatever tools the user uses.

Never edit `gate.py` to make a script pass. If a check looks wrong, tell the user and let them change it.

## Once a week

Follow `weekly_numbers.md`: the user pastes the real numbers from YouTube Studio, you find what the videos that
kept people have in common, propose at most one rule change, add a check for it to `gate.py` if one is possible
(with the user's OK), and log it in `changelog.md` with how you will know it worked.
