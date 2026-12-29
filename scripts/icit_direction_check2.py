"""Compare ICIT sequences with our G-code sequences in reading order.

Our CSV stores signs in storage order; indus_workbench.data.orient gives reading order.
For each CISI-matched seal of the same length, count agreements with the ICIT
sequence in forward and reversed order.
"""
import csv, json, sys
sys.path.insert(0, '.')
from indus_workbench.data import orient

merged = json.load(open('data/icit_merged_paragorth/merged-corpus-canonical.json'))
by_cisi = {o['cisi']: o for o in merged if o.get('cisi') not in (None, '-', '')}
ours = list(csv.DictReader(open('data/indus_website_real_corpus.csv')))

fwd = rev = total = 0
for r in ours:
    o = by_cisi.get(r.get('cisi_number', ''))
    if not o:
        continue
    g = orient(r['sign_sequence'].split(), r['reading_direction'])
    n = [str(x) for x in o['seq_raw']]
    if len(g) != len(n) or len(g) < 2:
        continue
    g_num = [s.lstrip('G') for s in g]
    total += 1
    fwd += sum(a == b for a, b in zip(g_num, n))
    rev += sum(a == b for a, b in zip(g_num, reversed(n)))
print('same-length matched seals:', total)
print('agreements, reading order vs ICIT forward:', fwd)
print('agreements, reading order vs ICIT reversed:', rev)
