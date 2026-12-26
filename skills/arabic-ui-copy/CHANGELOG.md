# Changelog

Versions follow semantic versioning: a major version changes a house rule, a minor version adds rules or coverage, a patch fixes wording or the checker.

## 2.1.0 (2026-12-26)

- **New: `compare.py suspects`** lists likely mistakes to look at again: the word the app usually uses is missing, "not", "only", "or" and other small words lost or added, a word one letter or hamza away from a common one, جميع المستخدمون, the wrong noun after 3 to 10 or after 100, and a sentence more or less than the English. It never fails a build.
- **New: `--since main`** for `check` and `suspects` reports only the strings that changed since a commit or branch.
- **New: a GitHub action** (`uses: BaicheRamy/arabic-ui-copy@v2.1.0`) that runs both on the strings a pull request changed, with no AI and no API key.
- `check` no longer calls a string much shorter because of ICU arguments such as `{n, number}`.
- `check_copy.py`, any style: 10 ثانية for 10 ثوانٍ, and لايوجد for لا يوجد.
- SKILL.md: a term used everywhere that looks wrong goes in the report, not into every string; fixes are written page by page; every suspect is settled before the report.
- Evidence: 170 hidden mistakes in two public apps, scored for each model with and without the skill.

## 2.0.0 (2026-12-26)

The main job is now reviewing the Arabic an app already has, next to its English.

- **Review**: a six-step method in SKILL.md. The agent settles one term list for the project (`arabic-terms.md`), reads every pair of strings, fixes, re-reads its own fixes and reports. references/review.md shows each kind of mistake, and what looks like one but isn't.
- **New script, `scripts/compare.py`**, reads the English and Arabic files together. `check` finds missing and untranslated strings, Arabic with no English, changed placeholders, lost numbers, plural forms Arabic lacks, duplicate keys and the same English written two ways. `terms` shows how each repeated word is translated, with counts. `pairs` prints every string with its English. It reads JSON, .arb, Android strings.xml and iOS .strings.
- **The house style is a choice, not the default.** It moved from SKILL.md to references/house-style.md and is for products with no Arabic of their own yet. In any other project, the project's terms win.
- **Changed: `check_copy.py` flags only what is wrong in any style.** Add `--style house` (or `gulf`, `egypt`, `maghreb`) for the 1.x behaviour. `--terms arabic-terms.md` checks a project's own list. `--profile` still works; `--universal` is now the default.
- SKILL.md is less than half its old size. Plural rules moved to references/plurals.md, with the keys each library needs.
- The Egypt and Maghreb profiles no longer carry empty term tables.
- New checker rules: a hamza on the connecting alif in any noun of these patterns (أختيار, إشتراك, إستلام), and جاري الحفظ for جارٍ الحفظ, now in any style.
- Evidence: three public apps reviewed with and without the skill, with every string, both results and a blind comparison.

## 1.3.0 (2026-11-05)

- A project's own glossary or style sheet wins over this one. The agent keeps its terms and says where they differ; the checker skips them with `--keep "كلمة المرور,تنزيل"`.
- Failures: حدث خطأ أثناء when something broke on our side; تعذّر + verbal noun, then what to check, when the cause may be the user's file, link or access, or nothing was found.
- A verb that replaces تم + verbal noun must name what it is about and read one way without vowel marks (بلغت الباقة حدها, not بلغت الحد). If no verb does both, تم stays.
- One meaning, one term: when the English uses one word for two things, each gets its own Arabic term in every string.
- Nothing the source says is dropped. A search placeholder is ابحث alone only when the source is just "Search"; otherwise it keeps what it searches.
- Fix a flagged term only after reading the English: إعادة تعيين for Reassign becomes إعادة إسناد, not إعادة ضبط. Glossary: Assign, reassign is إسناد · إعادة إسناد.
- منذ stays for how long something has lasted (بانتظار منذ 5 دقائق); the checker no longer flags it after انتظار.
- Examples: dialog buttons are نعم، احذف / إلغاء everywhere (one row still said لا); new rows for a failure caused by the file, a full storage limit and a search field that names what it searches.

## 1.2.0 (2026-11-01)

- Text that speaks to all users at once (release notes, announcements, thanks to everyone) addresses them in the plural throughout: شكرًا على ملاحظاتكم.
- A product or plan whose name is an Arabic word, or has an official Arabic name, is written in Arabic (رفيد, not Rafeed). Other brand names stay in Latin script.

## 1.1.0 (2026-10-31)

- Quotation marks are now « » (were “ ”). Real Arabic products and the UAE Design System use « »; the checker now flags “ ” instead.
- New checker rules: a number ending in 11 to 99 before a noun with no tanween (11 متابع → 11 متابعًا), tatweel in UI text (تابــع), and a space before ؟ ، ؛.
- SKILL.md: live counts use the plural forms or a label (المتابعون: 11); no tatweel; no space before Arabic punctuation.
- Glossary: Follow (button) is متابعة.
- Examples: an Arabic-script name field, a live follower count, an FAQ question in the user's voice.
- Evidence: 36 strings from Thmanyah added to strings.csv (438 in total).

## 1.0.0 (2026-10-29)

First public release.

- House style built from about 430 live strings; 402 of them, with source and date, are in evidence/arabic-ui-copy/strings.csv in the repository.
- References: glossary, examples, feedback and messages, sensitive states (payments, deleting, permissions, untrusted text, locale files), flows (undo toast, onboarding, paywalls, subscriptions, screen-reader labels).
- Regional profiles for the checker: gulf, egypt, maghreb (`--profile`).
- Checker rules added in this release: تم/يتم + verbal noun, قم بـ, Latin glued to Arabic, Hebrew or CJK characters, placeholders written in Arabic, curly-quote punctuation; digits before month names, currencies and ranges are no longer flagged.
- House rules settled before release: جارٍ for progress, shadda on verbs and participles only, delete dialogs end in إلغاء and say whether the action can be undone, the assistant's first message says it is automated, a full-stop rule.

## Before 1.0.0

- 0.1 to 0.3 (2026-10-29): pre-release drafts.
