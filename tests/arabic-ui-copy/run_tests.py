"""Checker tests, no dependencies: python3 run_tests.py

1. cases.tsv: expected message fragment (or "none"), file extension, text.
2. profile-cases.tsv: the same, with a regional profile first ("house" for none).
3. Every correct string in references/examples.md ("Write" column) must pass with no findings.
"""
import os, sys
sys.dont_write_bytecode = True  # keep __pycache__ out of the skill folder
HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.environ.get("SKILL_DIR", os.path.join(HERE, "..", "skill", "arabic-ui-copy"))
sys.path.insert(0, os.path.join(SKILL, "scripts"))
import check_copy as cc

fails = 0


def run(profile, expect, ext, text):
    global fails
    terms, allowed = cc.load_glossary(profile)
    off = cc.load_profile(profile)[1] if profile else []
    msgs = [m for _, _, m in cc.check_text("case" + ext, text, terms, allowed, rules_off=off)]
    ok = not msgs if expect == "none" else any(expect in m for m in msgs)
    if not ok:
        fails += 1
        print(f"FAIL  [{profile or 'house'}] {text}\n      expected: {expect}\n      got: {msgs or 'nothing'}")


def rows(name):
    for raw in open(os.path.join(HERE, name), encoding="utf-8"):
        if raw.strip() and not raw.startswith("#"):
            yield raw.rstrip("\n").split("\t")


n = 0
for expect, ext, text in rows("cases.tsv"):
    run(None, expect, ext, text); n += 1
for profile, expect, ext, text in rows("profile-cases.tsv"):
    run(None if profile == "house" else profile, expect, ext, text); n += 1
for line in open(os.path.join(SKILL, "references", "examples.md"), encoding="utf-8"):
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if line.startswith("|") and len(cells) >= 4 and cells[0] != "English" and not set(cells[0]) <= {"-"}:
        run(None, "none", ".txt", cells[2]); n += 1
# Options. Without --style, only what is wrong in any style is flagged.
import contextlib, io, tempfile


def temp(text, suffix):
    with tempfile.NamedTemporaryFile("w", suffix=suffix, encoding="utf-8", delete=False) as f:
        f.write(text)
    return f.name


def main_exit(args, text):
    path = temp(text, ".txt")
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            return cc.main(args + [path])
    finally:
        os.unlink(path)


own = temp("| English | Use | Avoid | Note |\n| --- | --- | --- | --- |\n| Tag | وسم | علامة | |\n"
           "| Agent (the AI) | وكيل | | |\n| Agent (a person) | عضو الفريق | وكيل | |\n| Password | كلمة المرور | كلمة السر | |\n", ".md")
HOUSE = ["--style", "house"]
for args, text, want in [
        ([], "أدخل كلمة المرور", 0), ([], "تم حفظ التغييرات", 0), ([], "تنزيل الفاتورة", 0),
        ([], "هل تريد المتابعة?", 1), ([], "أدخل إسمك", 1), ([], "15 ملفات", 1),
        ([], "جاري الحفظ…", 1), ([], "كشف الحساب الجاري", 0),
        (HOUSE, "أدخل كلمة المرور", 1), (HOUSE, "تم حفظ التغييرات", 1),
        (["--style", "gulf"], "أدخل كلمة المرور", 0), (["--profile", "gulf"], "أدخل الباسورد", 1),
        (HOUSE + ["--keep", "كلمة المرور"], "أدخل كلمة المرور", 0),
        (HOUSE + ["--keep=تنزيل,كلمة المرور"], "تنزيل الفاتورة بعد إدخال كلمة المرور", 0),
        (HOUSE + ["--keep", "كلمة المرور"], "تنزيل الفاتورة", 1),
        (["--terms", own], "إضافة علامة", 1), (["--terms", own], "إضافة وسم", 0), (["--terms", own], "تنزيل الفاتورة", 0),
        # A word that is right for one meaning and wrong for another can't be flagged without the English.
        (["--terms", own], "أضف وكيل", 0),
        # The project's list wins over the house glossary.
        (HOUSE + ["--terms", own], "أدخل كلمة المرور", 0), (HOUSE + ["--terms", own], "أدخل كلمة السر", 1)]:
    n += 1
    got = main_exit(args, text)
    if got != want:
        fails += 1
        print(f"FAIL  {args} {text}\n      expected exit {want}, got {got}")
os.unlink(own)
print(f"{n} checks, {fails} failure(s)")
sys.exit(1 if fails else 0)
