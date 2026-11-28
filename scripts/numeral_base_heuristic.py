"""Exploratory string-matching base rule. Rule: results/numeral_base_heuristic_RULE_2026-11-27.md"""
import csv, collections, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
C = ROOT / "data/numerals/numerals/cldf"
names = {r["ID"]: r["Name"] for r in csv.DictReader(open(C / "languages.csv", encoding="utf-8"))}
forms = collections.defaultdict(dict)
for r in csv.DictReader(open(C / "forms.csv", encoding="utf-8")):
    if r["Loan"].lower() == "true":
        continue
    p = r["Parameter_ID"]
    if p in ("10", "20", "100") and p not in forms[r["Language_ID"]]:
        forms[r["Language_ID"]][p] = r["Form"]
def base(f):
    t, tw, h = f.get("10"), f.get("20"), f.get("100")
    if not t:
        return "missing"
    if tw and t in tw:
        return "20"
    if h and t in h:
        return "10"
    return "unclear"
KNOWN = {"English": "10", "Hindi": "10", "Tamil": "10", "Japanese": "10", "Yucatec": "20"}
if "--known" in sys.argv:
    for lid, n in names.items():
        for k, v in KNOWN.items():
            if k.lower() in n.lower():
                print(f"{n:30} rule={base(forms[lid])}  known={v}")
else:
    c = collections.Counter(base(forms[l]) for l in names)
    print(len(names), dict(c))
