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

## Does it help?

I tested it on three public apps, with the prompt a normal user would type: "Check the Arabic in this app and fix what's wrong." Half the runs had the skill, half didn't. A separate model then compared the two results string by string, without knowing which was which.

| App | Model | With the skill is better | Without is better | No difference |
| --- | --- | --- | --- | --- |
| Online store admin, 3,183 strings | Claude Sonnet | **144** | 14 | 132 |
| Content system admin, 589 strings | Claude Haiku | **66** | 4 | 38 |
| Content system admin, 589 strings | Claude Sonnet | 20 | 20 | 83 |
| Sign-in widget, 630 strings | Claude Sonnet | 12 | **27** | 153 |

So it helps most in a full-size app, or with a smaller model. On a small file, a strong model asked directly does as well or better, and what you get from the skill is the term list and the report.

The limits: one run each, and the judge was a model, not a native reader. [Every string, both results and the reasons](evidence/arabic-ui-copy/public-apps) are in the repository.

## What's in the repository

| Folder | What's there |
| --- | --- |
| [skills/arabic-ui-copy](skills/arabic-ui-copy) | The skill |
| [evidence/arabic-ui-copy/public-apps](evidence/arabic-ui-copy/public-apps) | The test on public apps: files, every finding, grades and what the test doesn't show |
| [evidence/arabic-ui-copy/strings.csv](evidence/arabic-ui-copy/strings.csv) | 438 live Arabic strings from Apple, Google, Microsoft, Gulf government services and others, with source and date. The house style comes from them |
| [evidence/arabic-ui-copy/evals](evidence/arabic-ui-copy/evals) | 38 writing cases on five models, with and without version 1.0 |
| [tests/arabic-ui-copy](tests/arabic-ui-copy) | Tests for the two scripts, run on every push |

By Ramy ([@BaicheRamy](https://github.com/BaicheRamy)), product designer. MIT licence.
