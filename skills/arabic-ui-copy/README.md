# arabic-ui-copy

An Agent Skill that reviews, fixes and writes the Arabic in an app's interface. It reads every Arabic string next to its English, finds lost or changed meaning, one term translated two ways, wrong plural forms and broken placeholders, and keeps one term list for the project.

See [CHANGELOG.md](CHANGELOG.md) for versions.

## Install

```bash
npx skills add BaicheRamy/arabic-ui-copy
```

Or copy the `arabic-ui-copy` folder into `.claude/skills/` (Claude Code) or your agent's skills folder.

Then ask: "Check the Arabic in this app", "Fix the Arabic in locales/ar.json", or "Write the Arabic for this screen".

## What's inside

| File | What it does |
| --- | --- |
| `SKILL.md` | Ten rules that hold in any style, the review steps and the writing steps |
| `references/review.md` | Each kind of mistake with its fix, what isn't a mistake, and the report format |
| `references/plurals.md` | Arabic plural forms, with the keys i18next, ICU, Android and iOS need |
| `references/sensitive-states.md` | Payments, deleting, permissions, pasted text |
| `references/house-style.md`, `glossary.md`, `examples.md` | A complete style for a product with no Arabic of its own yet |
| `references/feedback-and-messages.md`, `flows.md` | Ratings, support replies, SMS, push, email, onboarding, paywalls, screen-reader labels |
| `references/profiles/` | Versions of the house style for the Gulf, Egypt and the Maghreb |
| `scripts/compare.py` | Reads the English and Arabic files together |
| `scripts/check_copy.py` | Checks the Arabic alone: punctuation, hamza, numbers, placeholders |

The agent reads SKILL.md every time and a reference file only when the job needs it.

## The scripts on their own

They need Python 3 and nothing else, and take two files or two folders (JSON, .arb, Android strings.xml, iOS .strings):

```bash
python3 scripts/compare.py check locales/en.json locales/ar.json   # missing, untranslated, placeholders, plurals, same English two ways
python3 scripts/compare.py terms locales/en.json locales/ar.json   # how each repeated word is translated
python3 scripts/compare.py suspects locales/en.json locales/ar.json   # likely mistakes to look at again
python3 scripts/compare.py pairs locales/en.json locales/ar.json   # everything side by side, to read
python3 scripts/compare.py check locales/en.json locales/ar.json --since main   # only the strings this branch changed

python3 scripts/check_copy.py locales/ar.json                      # only what is wrong in any style
python3 scripts/check_copy.py --terms arabic-terms.md locales/     # your own term list
python3 scripts/check_copy.py --style house locales/ar.json        # the full house style (or gulf, egypt, maghreb)
```

`check` and `check_copy.py` exit with 1 when they find something, so they work in CI; `suspects` never fails. For GitHub there is a ready action: `uses: BaicheRamy/arabic-ui-copy@v2.1.0`. The scripts can't judge meaning: that needs a reader, which is what the skill is for.

## Scope

Modern Standard Arabic for product interfaces and the messages they send. The rules in SKILL.md hold in any style. The house style is one designer's choices, not the only correct Arabic, and it is used only when a project has no Arabic of its own or asks for it.

## Author

Ramy ([@BaicheRamy](https://github.com/BaicheRamy)), product designer. MIT licence, see [LICENSE](LICENSE).
