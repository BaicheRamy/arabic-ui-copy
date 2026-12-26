#!/usr/bin/env python3
"""Read an app's English and Arabic strings together. No dependencies.

Usage: python3 compare.py <command> <english> <arabic> [options]

  check   what a script can tell for sure, or nearly: missing and untranslated strings, changed
          placeholders, lost numbers, plural forms Arabic lacks, a duplicate key, the same English
          written two ways, strings much shorter than their English, and Arabic with no English
  terms   how each repeated English word is translated, with counts, to help you write the term list
  pairs   every Arabic string with its English, in order, to read. Use --start and --count to page through

<english> and <arabic> are two files, or two folders whose files share names or paths.
Formats: .json, .arb, Android strings.xml, iOS .strings.

Options:
  --all          check: list every finding (each kind stops at 40 otherwise)
  --terms FILE   check: the project's term list (a table: English | Use | Avoid | Note). Reports each
                 string whose English has the word and whose Arabic doesn't have the chosen term
  --min N        terms: only words found in N strings or more (default 4)
  --start N      pairs: first string to show (default 1)
  --count N      pairs: how many to show (default 150)

Exit code of check: 1 when anything is reported. A finding is a question, not a verdict: read the pair.
"""
import collections
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

# Enough to see what a kind is about without filling the screen: one app here lacked 1,080 strings.
LIST_MAX = 40
EXTS = (".json", ".arb", ".xml", ".strings")
PLURALS = ("zero", "one", "two", "few", "many", "other")
# Arabic needs these; zero is optional because "0" also has the fixed form =0 in ICU and often its own empty state.
NEEDED = ("one", "two", "few", "many", "other")
PLURAL_KEY = re.compile(r"[_.](" + "|".join(PLURALS) + r")$")
ICU_PLURAL = re.compile(r"\{\s*[\w.]+\s*,\s*plural\s*,")
ICU_BRANCH = re.compile(r"(?:^|[\s}])(=\d+|" + "|".join(PLURALS) + r")\s*\{")
PLACEHOLDER = re.compile(r"\{\{[^{}]*\}\}|\$t\([^)]*\)|\$?\{[\w.\s]+\}|%(?:\d+\$)?[sd@f]|%\w+%|:\w+:|</?[A-Za-z][^<>{}]*>|<\d+/?>|</\d+>")
URL = re.compile(r"\S*(?:://|www\.|@|\.(?:com|org|net|io)\b)\S*")
MARKS = re.compile("[\u064b-\u0652\u0670\u0640]")
AR_WORD = re.compile("[\u0621-\u064a]+")
EN_WORD = re.compile(r"[A-Za-z][A-Za-z'’]*")
DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")
# English words that carry no term of their own.
STOP = set("""a about after again all already also am an and another any are as at be because been before being below
both but by can can't could couldn't did do does doesn't don't done each either else even every for from get give go had
has have he her here him his how i if in into is isn't it it's its just let let's like made make many may me might more
most much must my need needs new no none not now of off on once one only or other our out over own per please same see
she should so some still such than thanks that the their them then there these they this those through to too try two up
us use used using very via want was we we'll we're we've were what when where which while who why will with within won't
would yes yet you you'll you're you've your yours e.g i.e etc""".split())


# ---------- reading files ----------

def json_strings(text):
    """(key path, value) for every string, duplicate keys kept, in file order."""
    out = []

    def walk(node, path):
        if isinstance(node, Pairs):
            for k, v in node.items:
                walk(v, path + [k])
        elif isinstance(node, list):
            for i, v in enumerate(node):
                walk(v, path + [str(i)])
        elif isinstance(node, str):
            out.append((".".join(path), node))

    walk(json.loads(text, object_pairs_hook=Pairs), [])
    # .arb metadata (@key, @@locale) is not copy.
    return [(k, v) for k, v in out if not k.startswith("@") and ".@" not in k]


class Pairs:
    """A JSON object that keeps duplicate keys."""

    def __init__(self, items):
        self.items = items


def xml_strings(text):
    out = []
    for el in ET.fromstring(text):
        name = el.get("name", "")
        body = lambda e: "".join([e.text or ""] + [ET.tostring(c, encoding="unicode") for c in e])
        if el.tag == "string" and el.get("translatable") != "false":
            out.append((name, body(el)))
        elif el.tag == "plurals":
            out += [(f"{name}.{i.get('quantity')}", body(i)) for i in el]
        elif el.tag == "string-array":
            out += [(f"{name}.{n}", body(i)) for n, i in enumerate(el)]
    return out


def ios_strings(text):
    return re.findall(r'^\s*"((?:[^"\\]|\\.)*)"\s*=\s*"((?:[^"\\]|\\.)*)"\s*;', text, re.M)


def read(path):
    try:
        with open(path, "rb") as f:
            raw = f.read()
    except OSError as e:
        sys.exit(f"Can't open {path}: {e.strerror}")
    text = raw.decode("utf-16") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8-sig")
    try:
        if path.endswith(".xml"):
            return xml_strings(text)
        return ios_strings(text) if path.endswith(".strings") else json_strings(text)
    except (ValueError, ET.ParseError) as e:
        sys.exit(f"Can't read {path}: {e}")


def load(en, ar):
    """Rows of (file label, key, english or None, arabic or None), and the duplicate keys of the Arabic."""
    if os.path.isdir(en) != os.path.isdir(ar):
        sys.exit("Give two files or two folders.")
    if os.path.isdir(en):
        def names(d):
            return {os.path.relpath(os.path.join(r, f), d) for r, _, fs in os.walk(d) for f in fs if f.endswith(EXTS)}
        both = sorted(names(en) | names(ar))
        if not names(en) & names(ar):
            sys.exit("The two folders share no file names. Pass the files one pair at a time.")
        files = [(n, os.path.join(en, n), os.path.join(ar, n)) for n in both]
    else:
        files = [("", en, ar)]
    rows, dupes = [], []
    for label, e, a in files:
        es = read(e) if os.path.exists(e) or not label else []
        as_ = read(a) if os.path.exists(a) or not label else []
        ed, ad = dict(es), {}
        for k, v in as_:
            if k in ad:
                dupes.append((label, k, ad[k], v))
            ad[k] = v
        order = list(dict.fromkeys([k for k, _ in es] + [k for k, _ in as_]))
        rows += [(label, k, ed.get(k), ad.get(k)) for k in order]
    return rows, dupes


# ---------- words ----------

def plain(s):
    return MARKS.sub("", s)


def bare(s):
    """Text without placeholders, ICU syntax, web addresses and emails."""
    return URL.sub(" ", PLACEHOLDER.sub(" ", ICU_BRANCH.sub(" ", ICU_PLURAL.sub(" ", s))))


def en_root(w):
    w = w.lower().replace("’", "'")
    w = re.sub(r"'s$|'$", "", w)
    for end, new in (("ies", "y"), ("sses", "ss"), ("xes", "x"), ("ches", "ch"), ("shes", "sh"), ("s", "")):
        if w.endswith(end) and len(w) - len(end) >= 3 and not w.endswith(("ss", "us", "is")):
            return w[:-len(end)] + new
    return w


def en_roots(s):
    return {en_root(w) for w in EN_WORD.findall(bare(s)) if w.lower().replace("’", "'") not in STOP and len(w) > 2}


def ar_root(w, vocabulary=(), short=False):
    """A rough root, so الروابط, رابط and روابطك count as one word: affixes off, long vowels out.
    A one-letter prefix comes off only when the rest is a word the app uses (لحذف, but not وكلاء).
    Roots under three letters mix up unrelated words, so they are left whole unless short is set."""
    for p in ("وال", "بال", "فال", "كال", "ولل", "لل", "ال"):
        if w.startswith(p) and len(w) - len(p) >= 2:
            w = w[len(p):]
            break
    else:
        if w[0] in "ولبفك" and len(w) >= 4 and (w[1:] in vocabulary or "ال" + w[1:] in vocabulary):
            w = w[1:]
    for e in ("هما", "كما", "تها", "تهم", "اتك", "اته", "ات", "ها", "هم", "كم", "نا", "ون", "ين", "ان", "تك", "ته", "ية", "ك", "ه", "ة"):
        if w.endswith(e) and len(w) - len(e) >= 3:
            w = w[:-len(e)]
            break
    w = re.sub("[أإآ]", "ا", w)
    r = re.sub("[اىويءئؤ]", "", w)
    return re.sub(r"(.)\1+", r"\1", r) if len(r) >= (1 if short else 3) else w


def ar_words(s):
    return [w for w in AR_WORD.findall(plain(bare(s))) if len(w) > 1]


def same(s):
    """Two strings with the same letters count as the same text."""
    return " ".join(re.sub("[أإآ]", "ا", plain(s)).split()).rstrip(" .…!:")


def show(s, n=110):
    s = " ".join(s.split())
    return s if len(s) <= n else s[:n - 1] + "…"


# ---------- commands ----------

def plural_findings(rows):
    """Plural sets (key_one, key_other) and ICU messages that lack a form Arabic needs."""
    sets, en_sets, out = collections.defaultdict(dict), set(), []
    for f, k, e, a in rows:
        m = PLURAL_KEY.search(k)
        if m:
            base = (f, k[:m.start()])
            if e is not None:
                en_sets.add(base)
            if a is not None:
                sets[base][m.group(1)] = a
    for base, forms in sets.items():
        missing = [p for p in NEEDED if p not in forms]
        if missing and len(forms) > 1 or missing and base in en_sets:
            out.append((base[0], base[1], "plural forms", f"has {', '.join(p for p in PLURALS if p in forms)}; missing {', '.join(missing)}"))
    for f, k, e, a in rows:
        if a and ICU_PLURAL.search(a):
            has = set(ICU_BRANCH.findall(a))
            missing = [p for p in NEEDED if p not in has and not (p == "one" and "=1" in has) and not (p == "two" and "=2" in has)]
            if missing:
                out.append((f, k, "plural forms", f"missing {', '.join(missing)}: {show(a)}"))
    return out


def check(rows, dupes, terms):
    out = [(f, k, "duplicate key", f"{show(a, 50)} / {show(b, 50)}: the app shows only the last one") for f, k, a, b in dupes if a != b]
    by_english = collections.defaultdict(lambda: collections.defaultdict(list))
    english_sets = {(f, PLURAL_KEY.sub("", k)) for f, k, e, _ in rows if e}
    for f, k, e, a in rows:
        plural = PLURAL_KEY.search(k)
        if e is None or not e.strip():
            # The plural forms only Arabic has (few, many) are not strays.
            if a and AR_WORD.search(a) and not (plural and (f, k[:plural.start()]) in english_sets):
                out.append((f, k, "no English", show(a)))
            continue
        if a is None or not a.strip():
            if not plural:
                out.append((f, k, "missing", show(e)))
            continue
        if not AR_WORD.search(a):
            # A name, a code or a URL stays in Latin; two or more plain words is probably untranslated copy.
            if len([w for w in EN_WORD.findall(bare(e)) if w.islower()]) >= 1 and same(a) == same(e):
                out.append((f, k, "untranslated", show(a)))
            continue
        icu = ICU_PLURAL.search(e) or ICU_PLURAL.search(a)
        if not plural and not icu:
            pe, pa = (collections.Counter(re.sub(r"\s", "", p) for p in PLACEHOLDER.findall(s)) for s in (e, a))
            if set(pe) != set(pa):
                lost, added = sorted(set(pe) - set(pa)), sorted(set(pa) - set(pe))
                out.append((f, k, "placeholders", "; ".join(x for x in (lost and "lost " + " ".join(lost), added and "added " + " ".join(added)) if x)))
        if not plural and not icu:
            ne = set(re.findall(r"\d+", bare(e)))
            na = set(re.findall(r"\d+", bare(a).translate(DIGITS)))
            # 1 and 2 are often written as a singular or a dual.
            if ne - na - {"1", "2"}:
                out.append((f, k, "lost number", f"{', '.join(sorted(ne - na))}: {show(e, 60)} | {show(a, 60)}"))
            we = [w for w in EN_WORD.findall(bare(e)) if w.lower() not in STOP and len(w) > 2]
            wa = [w for w in ar_words(a) if len(w) > 2]
            if len(we) >= 3 and len(wa) <= len(we) * 0.5:
                out.append((f, k, "much shorter", f"{show(e)} | {show(a)}"))
        if not plural and EN_WORD.search(bare(e)):
            by_english[same(e).lower()][same(a)].append((f, k, a))
    for e, versions in by_english.items():
        if len(versions) > 1:
            parts = [f"{show(v[0][2], 60)} ({len(v)}: {', '.join(k for _, k, _ in v[:3])}{'…' if len(v) > 3 else ''})"
                     for v in sorted(versions.values(), key=len, reverse=True)]
            out.append(("", f"“{show(e, 60)}”", "same English, two versions", " | ".join(parts)))
    out += plural_findings(rows)
    out += term_findings(rows, terms)
    return out


def load_terms(path):
    """English word or phrase -> chosen Arabic terms. Rows that share an English word (agent, the AI and
    agent, the person) accept either term: which one is right is for the reader."""
    chosen = collections.defaultdict(list)
    try:
        lines = open(path, encoding="utf-8").read().splitlines()
    except OSError as e:
        sys.exit(f"Can't open {path}: {e.strerror}")
    for line in lines:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.startswith("|") or len(cells) < 2 or cells[0].lower() in ("english", "concept") or set(cells[0]) <= {"-", ":", " "}:
            continue
        for word in re.sub(r"\([^)]*\)", "", cells[0]).split(","):
            for use in re.split(r" / | · ", re.sub(r"\([^)]*\)", "", cells[1])):
                if word.strip() and AR_WORD.search(use):
                    chosen[" ".join(en_root(w) for w in EN_WORD.findall(word))].append(use.strip())
    return chosen


def vocabulary(rows):
    return {w for _, _, _, a in rows if a for w in ar_words(a)}


def term_findings(rows, terms):
    out, vocab = [], vocabulary(rows) if terms else ()
    for f, k, e, a in rows if terms else []:
        if not e or not a or not AR_WORD.search(a):
            continue
        english = " " + " ".join(en_root(w) for w in EN_WORD.findall(bare(e))) + " "
        # Short roots here: a missed mistake is better than flagging أعضاء for the term عضو.
        roots = {ar_root(w, vocab, short=True) for w in ar_words(a)}
        for word, uses in terms.items():
            if f" {word} " in english and not any({ar_root(w, vocab, short=True) for w in ar_words(u)} <= roots for u in uses):
                out.append((f, k, "term list", f"“{word}” is {' or '.join(uses)}: {show(e, 60)} | {show(a, 60)}"))
    return out


def terms_table(rows, least):
    """For each repeated English word, the Arabic words that go with it, most common first. Words with no
    clear Arabic partner are left out."""
    vocab = vocabulary(rows)
    data = [(k, en_roots(e), {ar_root(w, vocab): w for w in ar_words(a)}) for _, k, e, a in rows if e and a and AR_WORD.search(a)]
    in_all, surface, where = collections.Counter(), collections.defaultdict(collections.Counter), collections.defaultdict(list)
    for i, (_, words, roots) in enumerate(data):
        in_all.update(roots.keys())
        for r, w in roots.items():
            surface[r][re.sub("^ال", "", w)] += 1
        for w in words:
            where[w].append(i)
    lines = []
    for word, ids in sorted(where.items(), key=lambda x: -len(x[1])):
        if len(ids) < least:
            continue
        left, found = list(ids), []
        while left and len(found) < 4:
            c = collections.Counter(r for i in left for r in data[i][2])
            # The Arabic word that goes with this English word and with little else.
            best = max(c, key=lambda r: (c[r] / (len(ids) + in_all[r] - c[r]), r), default=None)
            if best is None or c[best] < 2 or c[best] / in_all[best] < 0.3 or not found and c[best] / len(ids) < 0.3:
                break
            hit = [i for i in left if best in data[i][2]]
            found.append((surface[best].most_common(1)[0][0], len(hit), data[hit[0]][0]))
            left = [i for i in left if best not in data[i][2]]
        if found:
            line = f"{word} ({len(ids)}): " + " · ".join(f"{w} {n}" for w, n, _ in found)
            # A few odd ones out are worth a look by name: they are often the string that was missed.
            odd = [k for _, _, k in found[1:]] + ([data[i][0] for i in left] if len(left) <= 3 else [])
            lines.append(line + (f" · other {len(left)}" if left else "") + ("   see " + ", ".join(odd) if odd else ""))
    return lines


def main(argv):
    if not argv or argv[0] not in ("check", "terms", "pairs"):
        print(__doc__.strip())
        return 2
    flags = [a for a in argv if a == "--all"]
    argv = [a for a in argv if a != "--all"]
    command, paths, opt = argv[0], [], {"--terms": None, "--min": "4", "--start": "1", "--count": "150"}
    rest = iter(argv[1:])
    for a in rest:
        name, _, value = a.partition("=")
        if name in opt:
            opt[name] = value or next(rest, "")
        elif a.startswith("--"):
            sys.exit(f"Unknown option {a}. Options: --all, {', '.join(opt)}")
        else:
            paths.append(a)
    if len(paths) != 2:
        sys.exit("Give the English first, then the Arabic: two files or two folders.")
    rows, dupes = load(*paths)
    if not any(a for _, _, _, a in rows):
        sys.exit(f"No Arabic strings found in {paths[1]}.")
    label = lambda f, k: f"{f}: {k}" if f else k
    if command == "terms":
        print("\n".join(terms_table(rows, int(opt["--min"]))))
        return 0
    if command == "pairs":
        pairs = [r for r in rows if r[3]]
        start, count = int(opt["--start"]), int(opt["--count"])
        if start > len(pairs):
            sys.exit(f"There are only {len(pairs)} Arabic strings.")
        for n, (f, k, e, a) in enumerate(pairs[start - 1:start - 1 + count], start):
            print(f"{n}. {label(f, k)}\n   {' '.join((e or '(no English)').split())}\n   {' '.join(a.split())}")
        end = min(start - 1 + count, len(pairs))
        print(f"-- {start} to {end} of {len(pairs)}. " + ("End." if end >= len(pairs) else f"Next: --start {end + 1}"))
        return 0
    found = check(rows, dupes, load_terms(opt["--terms"]) if opt["--terms"] else {})
    for kind, group in collections.OrderedDict((k, [x for x in found if x[2] == k]) for k in dict.fromkeys(x[2] for x in found)).items():
        print(f"## {kind} ({len(group)})")
        shown = group if "--all" in flags else group[:LIST_MAX]
        for f, k, _, msg in shown:
            print(f"- {label(f, k)}: {msg}")
        if len(group) > len(shown):
            print(f"  … and {len(group) - len(shown)} more: run again with --all")
    print(f"{len(found)} finding(s) in {sum(1 for r in rows if r[3])} Arabic strings")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
