"""Registered P23c holdout: bundled-corpus texts NOT on the exclusion list, stroke-only signs.

Exclusion list: results/numeral_base_P23c_exclusion_ids_2026-11-27.txt (1,523 S-numbers).
Sign codes: data/indus_website_real_corpus.csv in reading order (orient()).
Stroke set as registered: G1-G7, G13-G19, G27-G29, G31-G37, G55.
"""
import csv, sys
sys.path.insert(0, '.')
from indus_workbench.data import orient

STROKE = {f'G{n}' for n in list(range(1, 8)) + list(range(13, 20)) + [27, 28, 29] + list(range(31, 38)) + [55]}
excl = {l.strip() for l in open('results/numeral_base_P23c_exclusion_ids_2026-11-27.txt') if l.startswith('S')}
rows = []
for r in csv.DictReader(open('data/indus_website_real_corpus.csv')):
    tid = r['inscription_id']
    if tid in excl:
        continue
    seq = orient(r['sign_sequence'].split(), r['reading_direction'])
    if seq and all(s in STROKE for s in seq):
        rows.append([tid, r['site'], r['object_type'], ' '.join(seq)])
out = 'results/p23c_registered_holdout_stroke_2026-12-29.csv'
with open(out, 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['inscription_id', 'site', 'object_type', 'sign_codes_reading_order', 'icit_match (fill in)'])
    w.writerows(rows)
print('exclusion ids:', len(excl))
print('registered holdout, stroke-only texts:', len(rows))
