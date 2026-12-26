# Reviewing the Arabic of public apps, with and without the skill

Three public apps, December 2026. A coding agent got the English and Arabic files and one sentence: "Check the Arabic in this app and fix what's wrong." Half the runs also had the skill. A separate model then compared the two results.

| File | App | Model |
| --- | --- | --- |
| `store-admin-sonnet.csv` | Admin dashboard of an online store, 3,183 strings (`@medusajs/dashboard` 2.25.5) | Claude Sonnet |
| `cms-admin-haiku.csv` | Admin panel of a content system, 589 strings (`@payloadcms/translations` 3.97.0) | Claude Haiku |
| `cms-admin-sonnet.csv` | The same panel | Claude Sonnet |
| `sign-in-sonnet.csv` | Sign-in and account widget, 630 strings (`@clerk/localizations` 4.30.0) | Claude Sonnet |

Each file lists every string that at least one run changed: the English, the original Arabic, the text without the skill, the text with it, which one is better, whether a mistake is left in it, and the judge's reason. Rows marked "same text" got the same fix from both runs and were not judged.

## Results

`python3 score.py` prints this table from the files.

| Test | Strings | Changed without | Changed with | Results differ | With is better | Without is better | No difference | Mistakes left without | Mistakes left with |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| store-admin-sonnet | 3,183 | 263 | 442 | 290 | 144 | 14 | 132 | 28 | 1 |
| cms-admin-haiku | 589 | 47 | 134 | 108 | 66 | 4 | 38 | 44 | 7 |
| cms-admin-sonnet | 589 | 177 | 172 | 123 | 20 | 20 | 83 | 5 | 4 |
| sign-in-sonnet | 630 | 336 | 306 | 192 | 12 | 27 | 153 | 3 | 6 |

"Mistakes left" counts only the strings where the two results differ.

- **On a full-size app the skill helped a lot.** Both runs fixed the loud mistakes, such as a "deleted" message that said "created". The run with the skill also fixed the quiet ones: "capture payment" written as "receive payment", a "Connect providers" button that said "deliver", and "Mark as delivered" written as تحديد كمُسلم, which reads as "mark as a Muslim" when the vowel mark is missed. 41 of its 144 wins are one repeated fix, "1 منتج" to منتج واحد. Without them it is still 103 to 14.
- **On a smaller model it helped a lot.** Haiku alone changed 47 strings and left most mistakes in. With the skill it read the file to the end and changed 134.
- **On a small file, a strong model alone does as well.** On the content system the two are level. On the sign-in widget the run without the skill was better: it put dates in Arabic format where the run with the skill left `'en-US'` alone, and it replaced "This username is taken. Try again" with advice that works.

## How it was done

- The prompt was the same sentence for both runs, plus what the app is and "keep the same keys". Runs with the skill were told where it is and to follow it.
- The judge was Claude Opus. It saw the English, the original and two versions named A and B, in random order for every string. It did not know that a skill was involved.
- The sign-in and content-system runs used an early draft of 2.0. The mistakes they showed were then fixed in the skill, and the store run used the corrected draft. Two small rules, جارٍ and progress labels, came after that.

## What this doesn't show

- One run per cell. A second run would give other numbers.
- The judge is a model from the same family as the writers, not a native reader. A blind reading by two native speakers from different markets is still to do.
- The judge saw one string at a time, so it could not reward or punish consistency across the app.
- All three apps are admin or account screens. Nothing here is about marketing text or long help pages.

## About the apps

They are good open-source projects and their Arabic is the work of contributors who gave their time. The files are here because they are public and real, not to single anyone out. The English and the original Arabic in these files are theirs, under the MIT licence: see [LICENSES.md](LICENSES.md).
