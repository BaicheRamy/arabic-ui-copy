# arabic-ui-copy

[العربية](README.ar.md)

An Agent Skill that reads all the Arabic in your app next to its English, finds what's wrong, fixes it, and keeps one list of terms so it stays fixed. It writes new strings too.

```bash
npx skills add BaicheRamy/arabic-ui-copy
```

Then ask your agent: **"Check the Arabic in this app."**

## What it finds

From the released versions of three public apps, December 2026:

| English | The app's Arabic | What the reader sees | Fixed |
| --- | --- | --- | --- |
| Already have an account? | ليس لديك حساب؟ | Don't have an account? | لديك حساب بالفعل؟ |
| Enter the verification code sent to … | أرسل رمز التحقق المرسل إلى … | Send the verification code | أدخل رمز التحقق المرسل إلى … |
| {phone} will be removed from this account. | سيتم حذف هذا الإيميل من حسابك | This email will be removed | سيتم حذف {phone} من هذا الحساب. |
| Restoring… | احترم معنى النص الأصلي في سياق … هنا قائمة بالمصطلحات | Someone's translation prompt | جارٍ الاستعادة… |
| Pick color from canvas | اختيار اللون من القماش | Canvas, as in cloth | اختيار اللون من اللوحة |

Each one is correct Arabic, or looks like it. You only see the mistake with the English beside it, and few teams have someone who reads both.

## How it works

1. **Terms first.** A script counts how your app translates each repeated word, so "tag" doesn't stay وسم on one page and علامة on the next. The choices are saved in your project as `arabic-terms.md`.
2. **Every pair read.** The agent reads each string next to its English for lost or changed meaning, the wrong action, the wrong cause and broken grammar.
3. **Fixes, then a second look.** It re-reads its own fixes, because cleanup breaks strings too.
4. **A report** with each mistake, the reason and the new text, worst first.

Your app's own words win. If you say كلمة المرور, it stays كلمة المرور. For a product with no Arabic yet, there is a complete [house style](skills/arabic-ui-copy/references/house-style.md) to start from.

Works with JSON, .arb, Android `strings.xml` and iOS `.strings`. The scripts need Python 3 and nothing else.

## A check for every pull request, with no AI

The scripts also run on their own, so new mistakes stop before they ship:

```yaml
- uses: actions/checkout@v4
- uses: BaicheRamy/arabic-ui-copy@v2.1.0
  with:
    english: locales/en.json
    arabic: locales/ar.json
```

It looks only at the strings the pull request changed, so old mistakes don't block anyone. A lost placeholder or a missing translation fails the check. A likely mistake is listed to look at again: your usual word for "session" is missing, "not" or "only" is gone, or a word is one letter away from one you use often. Add `fail: false` to report without failing.

A script can't judge meaning. On an app it wasn't built on, it found 25 of 80 hidden mistakes, and about 8 in 10 of the strings it flagged in the app's own text were also corrected by the strongest models. The rest needs a reader, which is what the skill is for.

## Does it help?

I hid 170 mistakes in 2,683 real strings from two public apps, then gave each model the prompt a normal user would type: "Check the Arabic in this app and fix what's wrong." This is how many it fixed properly:

| Model | Without the skill | With the skill |
| --- | --- | --- |
| Claude Haiku | 25% | **79%** |
| Claude Sonnet | 76% | **96%** |
| Claude Opus | 98% | 98% |

So it helps most with a smaller, cheaper model. With the strongest one, what you get is fewer needless edits (517 strings changed instead of 824 in one app), the term list and the report. It doesn't make models better at writing new strings: they already copy your app's words.

An earlier test on three other apps, without hidden mistakes, agrees: a clear win in a store admin of 3,183 strings and with Haiku, but not with Sonnet on small files, where it was level on one and worse on another.

The limits: the judge was a model, not a native reader, and only Claude models have been tested so far. [How both tests were done](evidence/arabic-ui-copy) is in the repository, with every string of the earlier one.

## What's in the repository

| Folder | What's there |
| --- | --- |
| [skills/arabic-ui-copy](skills/arabic-ui-copy) | The skill |
| [action.yml](action.yml) | The check for pull requests |
| [evidence/arabic-ui-copy/stress-test](evidence/arabic-ui-copy/stress-test) | The test with hidden mistakes: results by model and by kind of mistake |
| [evidence/arabic-ui-copy/public-apps](evidence/arabic-ui-copy/public-apps) | The earlier test on public apps: files, every finding, grades and what the test doesn't show |
| [evidence/arabic-ui-copy/strings.csv](evidence/arabic-ui-copy/strings.csv) | 438 live Arabic strings from Apple, Google, Microsoft, Gulf government services and others, with source and date. The house style comes from them |
| [evidence/arabic-ui-copy/evals](evidence/arabic-ui-copy/evals) | 38 writing cases on five models, with and without version 1.0 |
| [tests/arabic-ui-copy](tests/arabic-ui-copy) | Tests for the two scripts, run on every push |

By Ramy ([@BaicheRamy](https://github.com/BaicheRamy)), product designer. MIT licence.
