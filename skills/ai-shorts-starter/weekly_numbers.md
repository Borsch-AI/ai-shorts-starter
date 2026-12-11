# Once a week: give the AI the real numbers

The step I skipped for way too long. Copy the numbers from YouTube Studio (each Short → Analytics → Engagement)
into `numbers.csv`, then paste this prompt to Claude.

`numbers.csv`:

```
id,date,views,stayed_to_watch_pct,avg_view_pct,subs_gained,frame0,first_line
2026-12-10-atari-chess,2026-12-10,212,17.6,41,0,still card,"An Atari from 1979 just beat ChatGPT at chess"
```

"Stayed to watch" is the share of viewers who did not swipe away in the first second ("Viewed vs. swiped away").

## The prompt

> Here are the real numbers for every video so far (numbers.csv) and my rules (CLAUDE.md).
>
> 1. Which videos kept people and which lost them in the first second? What do the good ones have in common
>    that the bad ones do not? Look at frame 0 and the first line first.
> 2. Propose at most one rule change. Say which numbers it comes from.
> 3. Write it into CLAUDE.md, and add a check for it to gate.py if a check is possible.
> 4. Add an entry to changelog.md: the date, what changed, why, and how we will know it worked
>    (for example: "the next 5 videos beat 30% stayed to watch").
> 5. If last week's entry set a test like that, say whether it passed.
