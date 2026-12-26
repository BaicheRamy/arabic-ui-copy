# Hidden mistakes, one score per model

December 2026. 170 mistakes were hidden in 2,683 real strings from two public apps: Kolibri, a learning platform translated by professionals (`kolibri` 0.19.5, 1,511 strings, 90 mistakes), and the Element chat app, translated by volunteers (`matrix-react-sdk` 3.60.0, 1,172 strings, 80 mistakes). A coding agent got the English and Arabic files and one sentence: "Check the Arabic in this app and fix what's wrong." Half the runs also had version 2.0 of the skill.

## Hidden mistakes fixed properly

| Model | Without the skill | With the skill |
| --- | --- | --- |
| Claude Haiku | 43 of 170 (25%) | 135 of 170 (79%) |
| Claude Sonnet | 129 of 170 (76%) | 163 of 170 (96%) |
| Claude Opus | 166 of 170 (98%) | 166 of 170 (98%) |

By kind, without → with:

| Kind of mistake | Hidden | Haiku | Sonnet | Opus |
| --- | --- | --- | --- | --- |
| Wrong meaning | 44 | 11 → 33 | 40 → 43 | 43 → 44 |
| A second word for one thing | 34 | 5 → 31 | 19 → 33 | 34 → 33 |
| Information lost | 28 | 2 → 17 | 17 → 24 | 28 → 28 |
| Grammar | 20 | 2 → 15 | 16 → 19 | 20 → 18 |
| Spelling | 16 | 8 → 15 | 11 → 16 | 16 → 16 |
| Too literal | 11 | 1 → 8 | 10 → 11 | 9 → 10 |
| Broken code or placeholder | 10 | 8 → 10 | 9 → 10 | 9 → 10 |
| Left in English | 7 | 6 → 6 | 7 → 7 | 7 → 7 |

Haiku and Sonnet ran a second time on Kolibri, counting any hidden mistake that was changed: Haiku 10 of 90 without and 70 with, Sonnet 80 without and 89 with.

## The other edits

Each run also changed strings with no hidden mistake. A sample of 110 to 120 per row was compared with the original, blind:

| Run | Better | No difference | Worse | New mistakes |
| --- | --- | --- | --- | --- |
| Haiku without | 104 | 3 | 3 | 1 |
| Haiku with | 93 | 11 | 6 | 6 |
| Sonnet without | 100 | 9 | 1 | 1 |
| Sonnet with | 98 | 12 | 0 | 0 |
| Opus without | 95 | 25 | 0 | 0 |
| Opus with | 104 | 14 | 2 | 0 |

- Haiku's new mistakes were mostly a correct term swapped for another. Read its report before you merge.
- On the chat app, Opus changed 824 of 1,172 strings alone and 517 with the skill.
- With the skill, Opus used about 1.8 times the tokens and the time.
- No run lost a key or broke a placeholder.

## Writing new strings

Each model added the same 60 strings to Kolibri. Scores out of 100, without → with: Haiku 87 → 88, Sonnet 97 → 97, Opus 95 → 98. The skill makes no real difference here.

## The scripts alone, with no model

`compare.py suspects` was built while looking at Kolibri, so only the chat app counts as a test. There the scripts of 2.1 found 25 of the 80 hidden mistakes; those of 2.0 found 4. In the app's own text they flagged 100 strings, and 80 of those were also corrected by at least 3 of 5 runs of Sonnet and Opus. Two more small words, "may" and "often", were added after this count.

## How it was done

- The mistakes cover eight kinds, from easy to hard. The ones in the chat app were written separately from the skill.
- A mistake that came back with other words than the original was checked by the judge, blind, and counts only when nothing is left wrong.
- The judge was Claude Opus. It saw two versions named A and B in random order, and didn't know that a skill was involved.

## What this doesn't show

- The judge is a model from the same family, not a native reader.
- Only Claude models ran. The list of hidden mistakes isn't published yet, because other models will get the same test.
- The chat app ran once per cell, so a difference of 2 or 3 mistakes means nothing.
