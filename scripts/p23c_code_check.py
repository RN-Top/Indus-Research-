"""Verification only (no counts for the test): compare repo sign codes with the merged ICIT copy.

Holdout = bundled-corpus texts not on the registered exclusion list.
Match on cisi_number. Reading order from indus_workbench.data.orient on both sides.
"""
import csv, json, sys
sys.path.insert(0, '.')
from indus_workbench.data import orient

STROKE = {f'G{n}' for n in list(range(1, 8)) + list(range(13, 20)) + [27, 28, 29] + list(range(31, 38)) + [55]}
excl = {l.strip() for l in open('results/numeral_base_P23c_exclusion_ids_2026-11-27.txt') if l.startswith('S')}
merged = json.load(open('data/icit_merged_paragorth/merged-corpus-canonical.json'))
by_cisi = {o['cisi']: o for o in merged if o.get('cisi') not in (None, '-', '')}

hold_stroke = []
for r in csv.DictReader(open('data/indus_website_real_corpus.csv')):
    if r['inscription_id'] in excl:
        continue
    seq = orient(r['sign_sequence'].split(), r['reading_direction'])
    if any(s in STROKE for s in seq):
        hold_stroke.append((r, seq))

checked = agree = no_icit = len_diff = 0
mismatch = []
for r, seq in hold_stroke:
    o = by_cisi.get(r.get('cisi_number', ''))
    if not o:
        no_icit += 1
        continue
    icit = ['G' + str(x) for x in o['seq_raw']]
    checked += 1
    if len(icit) != len(seq):
        len_diff += 1
        mismatch.append((r['inscription_id'], r['cisi_number'], ' '.join(seq), ' '.join(icit)))
    elif icit == seq:
        agree += 1
    else:
        mismatch.append((r['inscription_id'], r['cisi_number'], ' '.join(seq), ' '.join(icit)))

print('holdout texts with a stroke sign:', len(hold_stroke))
print('found in merged ICIT copy by CISI:', checked, '| no CISI match:', no_icit)
print('identical sign codes:', agree, '| different length:', len_diff, '| other differences:', checked - agree - len_diff)
with open('results/p23c_code_check_2026-12-29.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['inscription_id', 'cisi', 'repo_codes', 'icit_codes'])
    w.writerows(mismatch)
print('differences written to results/p23c_code_check_2026-12-29.csv:', len(mismatch))
