# Rules for my Shorts channel

Claude reads this file at the start of every run. Keep it short: every rule here costs attention on every run.

## What the channel is

One vertical Short a day (under 45 seconds) about <your topic>. The channel speaks English.

## Every run

1. Pick one topic. Say why it should travel (a number, a source, a small channel where it already worked).
2. Write the video into `scripts/<id>.json`, in the format of `script.example.json`. Nothing goes in chat only.
3. Run `python gate.py scripts/<id>.json`. If it prints problems, fix the script and run it again.
   You may change the script. You may not change `gate.py`.
4. Only when the gate passes: voice, render, send it to me. I publish.

## Rules

- Every fact needs a primary source: release notes, the official blog, the paper. A news article about a news
  article is not a source. A fact with no source is cut, or the episode is not made.
- No paid generation services. Everything runs on my subscription and local free tools.
- No real people's faces or voices except my own. No copyrighted music or footage.
- Frame 0 is moving and shows the result. No still title cards: that is where most viewers swipe away.
- The first line says the news itself in one sentence. It is not a question.
- Do not reuse an opening line or an opening shot from the last 10 videos.

## What changed and why

When the numbers make you change a rule, write it down in `changelog.md`: the date, what changed, the numbers
that made you change it, and how we will know it worked.
