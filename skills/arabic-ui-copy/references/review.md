# Review: kinds of mistake, what isn't one, and the report

Read this before you read the pairs.

Contents: Kinds of mistake · Not mistakes · Big files · The report

## Kinds of mistake

| Kind | English | In the app | Fix | How to see it |
| --- | --- | --- | --- | --- |
| Lost information | Search order number, customer or city | ابحث | ابحث برقم الطلب أو العميل أو المدينة | Tick off each noun of the English. |
| Lost information | Templates your team can reuse in any project | أنشئ قوالب جاهزة | قوالب يمكن لفريقك إعادة استخدامها في أي مشروع | The end of the sentence is gone, and a description became a command. |
| Added promise | We use your location to show stores nearby | نستخدم موقعك ولا نخزّنه أبدًا | نستخدم موقعك لعرض المتاجر القريبة منك | The English doesn't promise it. |
| Wrong action | Reassign this order to | إعادة ضبط الطلب إلى | إعادة إسناد الطلب إلى | إعادة ضبط is this app's word for reset. |
| Wrong cause | This link has expired. Ask for a new one. | حدث خطأ أثناء فتح الرابط | انتهت صلاحية الرابط. اطلب رابطًا جديدًا. | The English says it is the link. |
| Wrong cause | No flights match these dates | حدث خطأ أثناء البحث عن رحلات | لا توجد رحلات في هذه التواريخ | Nothing broke. |
| Two names | Tag / Product tags | وسم / علامات المنتج | وسم / وسوم المنتج | The terms output shows both. |
| One name for two things | 3 agents online (people) | 3 وكلاء متصلون | 3 من أعضاء الفريق متصلون | In this app وكيل is the AI. |
| Wrong sense | Pick color from canvas (a drawing app) | اختيار اللون من القماش | اختيار اللون من اللوحة | قماش is cloth. Ask what the word is in this product. |
| Word for word | …requires a platform authenticator | أداة مصادقة النظام الأساسي | أداة مصادقة مدمجة في الجهاز | Each word is translated and nobody knows what it is. |
| Advice that can't work | This username is taken | تم استخدام الاسم. حاول مرة أخرى | الاسم مستخدم بالفعل. جرّب اسمًا آخر | Do what it says: the same name fails again. |
| Two readings | Learned (on a finished word) | تعلّم الكلمة | كلمة محفوظة | Read it with no vowel marks. |
| Label read as an action | Invoice copies | نسخ الفواتير | صور من الفواتير | نسخ also means "copying". |
| Progress read as an action | Logging out… | تسجيل الخروج… | جارٍ تسجيل الخروج… | The button says تسجيل الخروج too. |
| Ago or for | Waiting {time} | بانتظار قبل {time} | بانتظار منذ {time} | How long, not when. |
| A label with no ال | Role, User (column headers) | دور · مستخدم | الدور · المستخدم | A label for one known thing is definite, like its neighbours. |
| Number and noun | Your trial ends in {days} days | تنتهي تجربتك بعد {days} أيام | the plural forms, or a label | Try it with 1, 2, 15 and 100. |
| Two addresses | Your plan · Your store | باقتك · متجركم | باقتك · متجرك | One person or many, not both. |
| Lost link or button | try <b>clearing the canvas</b> | حاول مرة أخرى | with the tag and its text back | The check reports the tag. |

## Not mistakes

- **A correct term you wouldn't choose**: كلمة السر or كلمة المرور, تنزيل or تحميل. Only a mix of the two in one app is a mistake.
- **A common form with a "you" in it**: وصلت إلى الحد الأقصى for "Limit reached". It is only worth changing if the app avoids addressing the user.
- **تم + noun** (تم حفظ التغييرات). Heavy, but correct and everywhere. Change it only if the app's style does.
- **A shorter Arabic string** that says the same thing, or a longer one that Arabic needs.
- **The same English in two forms for a reason**: حذف on a button and نعم، احذف in the dialog, or an adjective that agrees with a different noun (غير مفعّل, غير مفعّلة).
- **Latin names**, product names and code that stay as they are.

If you aren't sure that something is a mistake, put it under "To confirm" and leave the string alone.

## Big files

- Do one pass for terms over the whole app, then read file by file. Keep the notes in a file, not in your head: over 500 strings you will forget the first ones.
- Finish a batch, write its findings down, then print the next one.
- If you stop early, say exactly which strings you read. Never report a file you only sampled as reviewed.

## The report

```markdown
# Arabic review: <app>

Read <n> of <n> strings. <n> mistakes, <n> fixed. Reads well: <one honest sentence>.

## Mistakes
### <Kind> (<n>)
| Key | English | Was | Now | Why |

## Terms
<the choices made, and the rows still to confirm, each with your suggestion>

## Left alone
<style differences you noticed and did not change, in one or two lines>
```

- Worst first: wrong meaning, wrong cause and money or deleting, then lost information, then names, then grammar and punctuation.
- Group a mistake that repeats: one row and the list of keys.
- When only a review was asked for, "Now" is a proposal and the files stay untouched.
