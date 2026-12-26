"""Totals of the public-app test, from the four files here: python3 score.py"""
import collections, csv, glob, os
HERE = os.path.dirname(os.path.abspath(__file__))
STRINGS = {"store-admin-sonnet": 3183, "cms-admin-haiku": 589, "cms-admin-sonnet": 589, "sign-in-sonnet": 630}
print("| Test | Strings | Changed without | Changed with | Results differ | With is better | Without is better | No difference | Mistakes left without | Mistakes left with |")
print("| --- " * 10 + "|")
for name, total in STRINGS.items():
    rows = list(csv.DictReader(open(os.path.join(HERE, name + ".csv"), encoding="utf-8")))
    differ = [r for r in rows if r["better"] != "same text"]
    c = collections.Counter(r["better"] for r in differ)
    print(f"| {name} | {total:,} | {sum(r['without_skill'] != r['original'] for r in rows)} | {sum(r['with_skill'] != r['original'] for r in rows)}"
          f" | {len(differ)} | {c['with']} | {c['without']} | {c['tie']} | {sum(int(r['mistake_without']) for r in differ)} | {sum(int(r['mistake_with']) for r in differ)} |")
