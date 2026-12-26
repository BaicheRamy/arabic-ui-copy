"""Tests for compare.py, no dependencies: python3 test_compare.py"""
import contextlib, io, json, os, sys, tempfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.environ.get("SKILL_DIR", os.path.join(HERE, "..", "skill", "arabic-ui-copy"))
sys.path.insert(0, os.path.join(SKILL, "scripts"))
import compare as c

n = fails = 0


def ok(name, condition, got=""):
    global n, fails
    n += 1
    if not condition:
        fails += 1
        print(f"FAIL  {name}\n      got: {got}")


def run(args, en, ar, suffix=".json", extra=None):
    """Exit code and output of the script on two texts (or two dicts)."""
    with tempfile.TemporaryDirectory() as d:
        paths = []
        for name, body in (("en", en), ("ar", ar)):
            p = os.path.join(d, name + suffix)
            with open(p, "w", encoding="utf-8") as f:
                f.write(body if isinstance(body, str) else json.dumps(body, ensure_ascii=False))
            paths.append(p)
        if extra:
            t = os.path.join(d, "terms.md")
            with open(t, "w", encoding="utf-8") as f:
                f.write(extra)
            args = args + ["--terms", t]
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = c.main([args[0]] + paths + args[1:])
        return code, out.getvalue()


# check: (name, english, arabic, text the report must contain, or None for no findings)
CASES = [
    ("clean", {"a": "Save changes"}, {"a": "حفظ التغييرات"}, None),
    ("missing", {"a": "Save", "b": "Close"}, {"a": "حفظ"}, "## missing (1)"),
    ("empty", {"a": "Save", "b": "Close"}, {"a": "حفظ", "b": ""}, "## missing (1)"),
    ("untranslated", {"a": "Save", "b": "Toggle block"}, {"a": "حفظ", "b": "Toggle block"}, "## untranslated (1)"),
    ("a name stays Latin", {"a": "Save", "b": "GitHub"}, {"a": "حفظ", "b": "GitHub"}, None),
    ("lost placeholder", {"a": "Hello {{name}}"}, {"a": "مرحبًا"}, "lost {{name}}"),
    ("translated placeholder", {"a": "Publish {{title}}"}, {"a": "نشر {{العنوان}}"}, "lost {{title}}"),
    ("lost tag", {"a": "Try <b>again</b>"}, {"a": "حاول <b>مرة أخرى"}, "lost </b>"),
    ("moved placeholder", {"a": "{{count}} of {{total}}"}, {"a": "من {{total}} تم {{count}}"}, None),
    ("lost number", {"a": "At least 8 characters"}, {"a": "أحرف كافية على الأقل"}, "## lost number (1)"),
    ("Arabic-Indic digits count", {"a": "At least 8 characters"}, {"a": "٨ أحرف على الأقل"}, None),
    ("a dual needs no digit", {"a": "Wait 2 minutes"}, {"a": "انتظر دقيقتين"}, None),
    ("much shorter", {"a": "Search order number, customer or city"}, {"a": "ابحث"}, "## much shorter (1)"),
    ("web addresses are not content", {"a": "For example https://example.com or example.com/docs"}, {"a": "مثل https://example.com أو example.com/docs"}, None),
    ("same English, two versions", {"a": "Dark mode", "b": "Dark mode"}, {"a": "الوضع المظلم", "b": "الوضع الداكن"}, "## same English, two versions (1)"),
    ("vowel marks are the same version", {"a": "Active", "b": "Active"}, {"a": "مفعّل", "b": "مفعل"}, None),
    ("duplicate key", {"a": "Save"}, '{"a": "حفظ", "a": "احفظ"}', "## duplicate key (1)"),
    ("plural keys", {"f_one": "{{count}} file", "f_other": "{{count}} files"}, {"f_one": "ملف واحد", "f_other": "{{count}} ملف"}, "missing two, few, many"),
    ("all plural keys", {"f_one": "{{count}} file", "f_other": "{{count}} files"},
     {"f_zero": "لا ملفات", "f_one": "ملف واحد", "f_two": "ملفان", "f_few": "{{count}} ملفات", "f_many": "{{count}} ملفًا", "f_other": "{{count}} ملف"}, None),
    ("ICU plural", {"a": "{count, plural, one {# file} other {# files}}"}, {"a": "{count, plural, one {ملف واحد} other {# ملف}}"}, "missing two, few, many"),
    ("ICU plural, exact forms", {"a": "{count, plural, one {# file} other {# files}}"},
     {"a": "{count, plural, =0 {لا ملفات} =1 {ملف واحد} =2 {ملفان} few {# ملفات} many {# ملفًا} other {# ملف}}"}, None),
    ("Arabic with no English", {"a": "Save"}, {"a": "حفظ", "old": "رقم الهاتف مأخوذ"}, "## no English (1)"),
    ("plural forms only Arabic has are not strays", {"f_one": "{{count}} file", "f_other": "{{count}} files"},
     {"f_one": "ملف واحد", "f_two": "ملفان", "f_few": "{{count}} ملفات", "f_many": "{{count}} ملفًا", "f_other": "{{count}} ملف"}, None),
    ("nested keys", {"a": {"b": ["Save", "Close"]}}, {"a": {"b": ["حفظ", ""]}}, "a.b.1"),
]
for name, en, ar, want in CASES:
    code, out = run(["check"], en, ar)
    ok(name, (code == 0 and "0 finding(s)" in out) if want is None else (code == 1 and want in out), out)

TERMS = "| English | Use | Avoid | Note |\n| --- | --- | --- | --- |\n| Tag | وسم | علامة | |\n| Agent (the AI) | وكيل | | |\n| Agent (a person) | عضو الفريق | | |\n"
code, out = run(["check"], {"a": "Product tags", "b": "Add a tag", "c": "Invite agents", "d": "Train your agents"},
                {"a": "علامات المنتج", "b": "إضافة وسم", "c": "دعوة أعضاء الفريق", "d": "تدريب الوكلاء"}, extra=TERMS)
ok("term list: only the wrong term", "## term list (1)" in out and "a: “tag”" in out, out)

en = {f"k{i}": f"Add tag {w}" for i, w in enumerate("red blue green black white".split())}
ar = {k: "إضافة وسم" for k in en}
ar["k4"] = "إضافة علامة"
en.update({"x1": "Add member", "x2": "Add file"})
ar.update({"x1": "إضافة عضو", "x2": "إضافة ملف"})
code, out = run(["terms", "--min", "4"], en, ar)
ok("terms: the odd one out is named", "tag (5)" in out and "k4" in out, out)

code, out = run(["pairs", "--count", "2"], {"a": "One", "b": "Two", "c": "Three"}, {"a": "واحد", "b": "اثنان", "c": "ثلاثة"})
ok("pairs: says where to go next", "1 to 2 of 3. Next: --start 3" in out and "ثلاثة" not in out, out)
code, out = run(["pairs", "--start", "3"], {"a": "One", "b": "Two", "c": "Three"}, {"a": "واحد", "b": "اثنان", "c": "ثلاثة"})
ok("pairs: says when it ends", "3 to 3 of 3. End." in out, out)

code, out = run(["pairs"], {"a": "One"}, {"a": "واحد", "old": "اثنان"})
ok("pairs: Arabic with no English is shown too", "(no English)" in out and "1 to 2 of 2. End." in out, out)

xml = '<resources><string name="a">Save</string><string name="b">Close <b>it</b></string><plurals name="f"><item quantity="one">%d file</item><item quantity="other">%d files</item></plurals></resources>'
xar = '<resources><string name="a">حفظ</string><string name="b">إغلاق</string><plurals name="f"><item quantity="other">%d ملف</item></plurals></resources>'
code, out = run(["check"], xml, xar, ".xml")
ok("Android strings.xml", "lost" in out and "## plural forms (1)" in out, out)
code, out = run(["check"], '/* c */\n"a" = "Hello %@";', '"a" = "مرحبًا";', ".strings")
ok("iOS .strings", "lost %@" in out, out)

a, b = c.ar_root("وكلاء", {"وكيل"}), c.ar_root("وكيل", {"وكيل"})
ok("the first letter of a word is not a prefix", a.startswith("و") and b.startswith("و"), (a, b))
ok("broken plural", c.ar_root("الروابط") == c.ar_root("رابط"), (c.ar_root("الروابط"), c.ar_root("رابط")))

# suspects: (name, english, arabic, text the report must contain, or None for no findings)
SUSPECTS = [
    ("clean", "Delete only the selected file.", "احذف الملف المحدد فقط.", None),
    ("lost only", "Only admins can invite people", "يمكن للمشرفين دعوة الأشخاص", "only: "),
    ("only said another way", "Only admins can invite people", "لا يدعو الأشخاص إلا المشرفون", None),
    ("lost or", "Invite people by name or email", "ادعُ الأشخاص بالاسم", "or: "),
    ("lost permanently", "This will permanently delete the file", "سيؤدي هذا إلى حذف الملف", "permanently: "),
    ("lost may", "This may take a while", "يستغرق هذا بعض الوقت", "may: "),
    ("lost not", "Do not close this window", "أغلق هذه النافذة", "## not (1)"),
    ("not said by failure", "Could not save the file", "تعذّر حفظ الملف", None),
    ("not kept", "You can't undo this", "لا يمكنك التراجع عن هذا", None),
    ("change is not a negative", "Change password", "غيّر كلمة المرور", None),
    ("left is not a negative", "Move to the left", "انقل إلى اليسار", None),
    ("lost sentence", "File deleted. You can restore it for 30 days.", "حُذف الملف مع إمكانية استعادته لمدة 30 يومًا", "## sentence count (1)"),
    ("few takes the plural", "{n, plural, one {# file} other {# files}}",
     "{n, plural, zero {لا ملفات} one {ملف واحد} two {ملفان} few {# ملفًا} many {# ملفًا} other {# ملف}}", "3 to 10 has the same noun as 11 to 99"),
    ("100 takes the singular", "{n, plural, one {# file} other {# files}}",
     "{n, plural, zero {لا ملفات} one {ملف واحد} two {ملفان} few {# ملفات} many {# ملفًا} other {# ملفات}}", "100 has the same noun as 3 to 10"),
    ("right plurals", "{n, plural, one {# file} other {# files}}",
     "{n, plural, zero {لا ملفات} one {ملف واحد} two {ملفان} few {# ملفات} many {# ملفًا} other {# ملف}}", None),
]
for name, en, ar, want in SUSPECTS:
    code, out = run(["suspects"], {"a": en}, {"a": ar})
    ok("suspects: " + name, code == 0 and (want in out if want else "## " not in out), out)

nouns = ["ملف", "مجلد", "عضو", "فريق", "تقرير", "قالب", "رابط", "تطبيق"]
en = {f"k{i}": f"Delete {w}" for i, w in enumerate("file folder member team report template link app".split())}
ar = {f"k{i}": f"حذف {w}" for i, w in enumerate(nouns)}
code, out = run(["suspects"], en, ar)
ok("suspects: the usual word everywhere is quiet", "usual word" not in out, out)
ar["k3"] = "أرشفة فريق"
code, out = run(["suspects"], en, ar)
ok("suspects: the string without the usual word is named", "## usual word missing (1)" in out and "k3" in out, out)

en = {f"k{i}": f"Member {i}" for i in range(6)}
ar = {f"k{i}": "جميع الأعضاء المستخدمين" for i in range(5)}
ar["k5"] = "جميع المستخدمون"
code, out = run(["suspects"], en, ar)
ok("suspects: case ending after جميع", "probably المستخدمين" in out, out)

en = {f"k{i}": "Open the settings page" for i in range(6)}
ar = {f"k{i}": "افتح صفحة الإعدادات" for i in range(5)}
ar["k5"] = "افتح صفحة الاعدادات"
code, out = run(["suspects"], en, ar)
ok("suspects: a hamza unlike the rest of the app", "elsewhere" in out and "الاعدادات" in out, out)

# --since: only what changed since a commit
import subprocess
with tempfile.TemporaryDirectory() as d:
    git = lambda *a: subprocess.run(["git", "-C", d, "-c", "user.name=t", "-c", "user.email=t@example.com", *a], capture_output=True, check=True)
    folders = [os.path.join(d, "locales", x) for x in ("en", "ar")]

    def write(en, ar, name="app.json"):
        for folder, body in zip(folders, (en, ar)):
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, name), "w", encoding="utf-8") as f:
                json.dump(body, f, ensure_ascii=False)

    def since(command, paths=folders):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = c.main([command, *paths, "--since", "HEAD"])
        return code, out.getvalue()

    en = {"first": "Hello {name}", "f_one": "{{count}} file", "f_other": "{{count}} files", "a": "Do not close this page"}
    ar = {"first": "مرحبًا", "f_one": "ملف واحد", "f_other": "{{count}} ملف", "a": "لا تغلق هذه الصفحة"}
    write(en, ar)
    git("init", "-q"); git("add", "."); git("commit", "-qm", "x")
    code, out = since("check")
    ok("since: old mistakes are quiet", code == 0 and "0 finding" in out, out)
    write({**en, "new": "Save {n}"}, {**ar, "new": "حفظ", "a": "أغلق هذه الصفحة"})
    code, out = since("check")
    ok("since: a new mistake is reported alone", code == 1 and "app.json: new" in out and "first" not in out and "plural" not in out, out)
    code, out = since("suspects")
    ok("since: suspects in changed strings", code == 0 and "## not (1)" in out, out)
    write({"b": "Save"}, {}, "more.json")
    code, out = since("check")
    ok("since: a file that is new", "more.json: b" in out, out)
    code, out = since("check", [os.path.join(x, "app.json") for x in folders])
    ok("since: two files", code == 1 and "- new: lost {n}" in out and "first" not in out, out)
    try:
        c.main(["check", *folders, "--since", "no-such-branch"])
        ok("since: an unknown branch stops", False)
    except SystemExit as e:
        ok("since: an unknown branch stops", "no-such-branch" in str(e), e)

print(f"{n} checks, {fails} failure(s)")
sys.exit(1 if fails else 0)
