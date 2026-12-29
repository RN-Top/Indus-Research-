"""Per-sign crosswalk check between our G-codes and ICIT numbers, reading order.

Matched by CISI number, same length only, paired position by position.
"""
import csv, json, sys, collections
sys.path.insert(0, '.')
from indus_workbench.data import orient

merged = json.load(open('data/icit_merged_paragorth/merged-corpus-canonical.json'))
by_cisi = {o['cisi']: o for o in merged if o.get('cisi') not in (None, '-', '')}
ours = list(csv.DictReader(open('data/indus_website_real_corpus.csv')))

pairs = collections.Counter()
for r in ours:
    o = by_cisi.get(r.get('cisi_number', ''))
    if not o:
        continue
    g = orient(r['sign_sequence'].split(), r['reading_direction'])
    n = [str(x) for x in o['seq_raw']]
    if len(g) != len(n):
        continue
    for gc, ic in zip(g, n):
        pairs[(gc, ic)] += 1

by_g = collections.defaultdict(list)
for (gc, ic), k in pairs.items():
    by_g[gc].append((k, ic))
totals = collections.Counter(gc for gc, _ in pairs.elements()) if False else None
g_total = collections.Counter()
for (gc, ic), k in pairs.items():
    g_total[gc] += k
rows = []
for gc, lst in by_g.items():
    k, ic = max(lst)
    share = k / g_total[gc]
    rows.append((gc, ic, k, round(share, 3)))
rows.sort(key=lambda x: -x[2])
with open('results/icit_crosswalk_check_2026-12-28.csv', 'w') as f:
    f.write('g_code,best_icit,pairs,share\n')
    for row in rows:
        f.write(','.join(map(str, row)) + '\n')
print('G-codes checked:', len(rows))
print('top 15 by pairs:')
for row in rows[:15]:
    print(' ', row)
print('share of G-codes with a single ICIT partner >= 0.9:', sum(1 for r in rows if r[3] >= 0.9))
