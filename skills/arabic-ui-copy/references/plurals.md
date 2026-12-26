# Counts and plurals

Read this when a string has a number in it, when the check reports plural forms, or when you add Arabic plural forms to a file.

Arabic has six plural forms, chosen by the number. A single string like "{n} ملفات" is wrong for most numbers. With digits, the noun changes as follows (CLDR categories, as returned by `Intl.PluralRules('ar')`):

| Category | Numbers | Pattern | ملف (file) | رسالة (message) |
| --- | --- | --- | --- | --- |
| zero | 0 | A sentence, no digit | لا توجد ملفات | لا توجد رسائل |
| one | 1 | Singular + واحد, no digit | ملف واحد | رسالة واحدة |
| two | 2 | Dual, no digit | ملفان (subject) · ملفين (after a verbal noun or preposition) | رسالتان · رسالتين |
| few | 3-10, 103-110… | Digit + plural | 3 ملفات | 3 رسائل |
| many | 11-99, 111-199… | Digit + singular with tanween; nothing added after ة | 15 ملفًا | 15 رسالة |
| other | 100-102, 200, 1000… and decimals | Digit + singular | 100 ملف | 100 رسالة |

- 101 and 102 are "other" too: 101 ملف, 102 ملف.
- Never write a number in words except واحد and the dual; digits avoid the gender agreement of ثلاثة/ثلاث.
- **Adjectives agree with the form the number chose.** A non-human plural takes a feminine singular adjective: 3 إشعارات غير مقروءة. With 11-99 the adjective follows the singular: 15 ملفًا جديدًا · 11 إشعارًا غير مقروء. The dual takes a dual adjective: إشعاران غير مقروءين. واحد comes last: رسالة جديدة واحدة.
- **People take the genitive plural after 3-10**: 3 مستخدمين, not 3 مستخدمون; then 15 مستخدمًا and 100 مستخدم.
- Never use a bracketed ending such as ملف(ات) or رسالة/رسائل.
- **Live counts** (followers, posts, views) need the same forms. If the code can't choose one, write the count as a label: المتابعون: 11, not 11 متابع.
- In code, keep six forms per message, not per noun: the dual and plural change with their place in the sentence (حُدِّد ملفان · جارٍ رفع ملفين). Pick the form with `new Intl.PluralRules('ar').select(n)`:

```js
const selected = { zero: 'لم يُحدَّد أي ملف', one: 'حُدِّد ملف واحد', two: 'حُدِّد ملفان', few: 'حُدِّد {n} ملفات', many: 'حُدِّد {n} ملفًا', other: 'حُدِّد {n} ملف' };
const label = (n) => selected[new Intl.PluralRules('ar').select(n)].replace('{n}', n.toLocaleString('en-US'));
```

ICU MessageFormat does the same: `{count, plural, zero {لم يُحدَّد أي ملف} one {حُدِّد ملف واحد} two {حُدِّد ملفان} few {حُدِّد # ملفات} many {حُدِّد # ملفًا} other {حُدِّد # ملف}}`. Format `#` with a Latin-digit locale (see "In code" in [house-style.md](house-style.md)).

## Which keys a file needs

The English has two forms and Arabic needs up to six, so an Arabic file usually has more keys than the English one.

| Library or format | How the forms are written |
| --- | --- |
| i18next | `files_zero`, `files_one`, `files_two`, `files_few`, `files_many`, `files_other` |
| ICU (react-intl, next-intl, Flutter .arb) | branches in one message, as above |
| Android | `<plurals>` with `<item quantity="few">` and the others |
| iOS | `.stringsdict` or a string catalog, with `few` and `many` |

- `other` is required everywhere, and it also takes decimals and 100, so it can't stand in for `few` or `many`.
- An exact form such as `=0` or `=1` wins over its category, so `=0 {لا توجد ملفات}` needs no `zero`.
- **When the code sends a plain number with no plural support** (`{days} أيام`), no fixed noun is right for every value. Write the number as a label that needs no agreement (عدد الأيام منذ آخر تغيير: {days}) or ask for plural support, and say so in your report.
- A string with two numbers ({current} of {max}) agrees with the number next to the noun. A label is safer: وكلاء الذكاء الاصطناعي: {current} من {max}.
