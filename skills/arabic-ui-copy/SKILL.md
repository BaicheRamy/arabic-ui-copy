---
name: arabic-ui-copy
description: Review, fix, write or translate the Arabic in an app's interface. Reads the Arabic next to its English to find lost or changed meaning, one term translated two ways, wrong plural forms and broken placeholders, and keeps one term list for the project. Use when asked to check, review, audit, clean up or improve Arabic translations or locale files (ar.json, values-ar, ar.lproj), and whenever a button, label, error, empty state, dialog, notification or any other UI string is in Arabic or must be, for any product with lang="ar", dir="rtl" or an Arabic version of an English app.
license: MIT
metadata:
  version: "2.1.0"
  author: BaicheRamy
---

# Arabic UI copy

Arabic can read well line by line and still be wrong for the app: a word that means something else in this product, a search field that no longer says what it searches, a tag called وسم on one page and علامة on the next. Those mistakes show only next to the English and across the whole app, so that is how to work.

| The job | Go to |
| --- | --- |
| The app already has Arabic: check it, fix it, clean it up | Review |
| New strings to write or translate | Write |

## Rules for both, in any style

1. **Keep the meaning.** Every fact, option, scope and reason in the English stays, and nothing is added. "Search order number, customer or city" is ابحث برقم الطلب أو العميل أو المدينة, not ابحث.
2. **Keep the action.** Two Arabic verbs can look alike and do different things: reset is إعادة ضبط, reassign is إعادة إسناد. When a label moves to another place in the sentence, it still names the same action.
3. **Keep the cause.** A problem with the user's file, link, key or access is not a system error: تعذّرت قراءة الملف, then what to check, not حدث خطأ. Finding nothing is not a failure either.
4. **One meaning, one term.** And if the English uses one word for two things, each gets its own term: in a support tool, "agent" can be وكيل for the AI and عضو الفريق for the person.
5. **One reading.** Vowel marks get missed, so a verb must be clear without them. تعلّم الكلمة on a finished word reads as the command "learn the word"; لم تُعَدّ reads as لم تعد, "no longer".
6. **Ago or for.** Five minutes ago is قبل 5 دقائق or منذ 5 دقائق. Waiting for five minutes is بانتظار منذ 5 دقائق, never قبل.
7. **Numbers change the noun**: ملف واحد · ملفان · 3 ملفات · 15 ملفًا · 100 ملف. One fixed noun after a number ({days} أيام) is wrong for most values. Read [references/plurals.md](references/plurals.md) for any string with a count.
8. **Code stays code.** Placeholders, tags, ICU syntax and keys stay exactly as they are. A placeholder can move, never change. One exception: words or a language code inside it that the reader sees, like `timeString('en-US')` or `link("wallet extension")`. Change those if the app's other languages do; if you can't tell, report them.
9. **One way of addressing the reader** in the whole app: one person, with the same gender choice everywhere. Text to all users at once, like release notes, uses the plural from start to end.
10. **Punctuation and spelling**: ، ؛ ؟ with no space before them. No hamza on اسم، استخدام، اتصال، انتظار. Progress is جارٍ الحفظ, not جاري. No stretching with ـ.

Payments, deleting, permissions, or text someone pasted: read [references/sensitive-states.md](references/sensitive-states.md) first. After a payment timeout, for example, never tell the user to pay again.

## Review

Copy this list and tick it off:

```
- [ ] 1. Files, product, readers, existing style
- [ ] 2. Check, terms and suspects scripts
- [ ] 3. Term list saved
- [ ] 4. Every pair read
- [ ] 5. Fixes applied and re-read, every suspect settled (only if fixing was asked)
- [ ] 6. Report
```

**1. Learn the app.** Find the English and Arabic files, what the product does, who its Arabic readers are, and any style sheet or term list it already has. That one wins over everything here except rules 1 to 8.

**2. Run the scripts** from this skill's folder. They take two files or two folders:

```bash
python3 scripts/compare.py check  <english> <arabic>   # missing, untranslated, placeholders, plurals, same English written two ways, no English
python3 scripts/compare.py terms  <english> <arabic>   # how each repeated word is translated, with counts
python3 scripts/compare.py suspects --all <english> <arabic>   # look again: the usual term is missing, "not", "only" or "or" lost, a likely typo
python3 scripts/check_copy.py     <arabic>             # punctuation, hamza, number agreement
```

What `check` prints is nearly always wrong. What `suspects` prints is usually wrong, not always: read each one, and keep the list for step 5. The scripts can't judge meaning, so most mistakes are still found by reading.

**3. Settle the terms before you read.** From the terms output, take each product noun and action that repeats:

- One meaning with two Arabic terms (وسم 18 · علامة 4): the one the app uses more wins, unless it is wrong.
- One English word for two things: look at the keys, decide which strings mean which, and give each its own row.

Keep the app's own words. Its تنزيل stays تنزيل; swapping a correct term for one you prefer is not a fix. If you think a term used everywhere is wrong, say so in the report and leave it: changing it in every string is the owner's decision. Save the result as `arabic-terms.md` in the project, outside any folder the app loads, so the next session starts from it:

```markdown
| English | Use | Avoid | Note |
| --- | --- | --- | --- |
| Tag | وسم | علامة | |
| Agent (the AI) | وكيل | | |
| Agent (a person) | عضو الفريق | | "Invite agents", "3 agents online" |
```

Ask the person only what the app can't tell you, in one message, each question with your suggestion. If they can't answer now, go on with your suggestion and mark the row "to confirm".

**4. Read every pair.** `python3 scripts/compare.py pairs <english> <arabic> --start 1` prints them 150 at a time and says where to go next. Read them all yourself, to the end; no sampling. Write the fixes for each page before you open the next one: a mistake seen on page 2 is forgotten by page 9. Strings marked (no English) are read too: their key says what they are for. For each pair ask:

- Is anything lost, added or changed? Read the English to its last word: what goes missing is often the end of the sentence.
- Is each term the one in the list, for the meaning it has here?
- Is it the same action, by the same person, with the same cause? If it tells the reader what to do next, would that work? "This email is taken, try again" would not.
- Is it correct Arabic: spelling, hamza, gender, agreement, the case after a number?
- Does it read one way without vowel marks?
- Would a person in this market stop at it and read it again?

Note each mistake as you meet it. Fix mistakes, not taste. It is a mistake when a reader is misled, loses information, meets two names for one thing, sees broken grammar, or meets a word-for-word phrase that says nothing in Arabic. If the reader would get the same thing from both versions, leave it. [references/review.md](references/review.md) shows each kind of mistake with its fix, and what looks like a mistake but isn't. Read it before you start reading pairs.

**5. Fix, then check the fixes.** Change values only, in place, and leave the rest of the file as it was. Fix a mistake in every string that has it. Then read each fix against the English with the same questions, because cleanup breaks strings too, and run:

```bash
python3 scripts/compare.py check <english> <arabic> --terms arabic-terms.md
python3 scripts/check_copy.py --terms arabic-terms.md <arabic>
python3 scripts/compare.py suspects --all <english> <arabic>
```

Settle every suspect that is left: read the whole pair, then fix it, or know why it is right.

**6. Report** in the format in references/review.md: what you found by kind, worst first, each with the English, the old and the new Arabic and the reason; terms to confirm; what you left alone.

## Write

1. **Find the style**, in this order: the project's `arabic-terms.md` or style sheet; the terms and forms its Arabic already uses (run `compare.py terms`); and only for a product with no Arabic yet, [references/house-style.md](references/house-style.md) with [references/glossary.md](references/glossary.md), with [its Gulf terms](references/profiles/gulf.md) when the readers are in Saudi Arabia or the Gulf. Say which one you used.
2. **Decide what the string is** (button, label, error, empty state…) and write it the way that style writes that type. Say what the English means, not its words in order.
3. **Look up every product term.** A new term goes into `arabic-terms.md`.
4. With the house style, read [references/examples.md](references/examples.md) before a full screen or many strings. Read [references/feedback-and-messages.md](references/feedback-and-messages.md) for ratings, surveys, support replies, SMS, push and email, and [references/flows.md](references/flows.md) for undo, onboarding, paywalls, subscriptions and screen-reader labels.
5. **Read your Arabic next to the English** with the questions in Review step 4, then run `python3 scripts/check_copy.py <files>`, with `--terms arabic-terms.md` or `--style house` (or `gulf`, `maghreb`, `egypt`).
