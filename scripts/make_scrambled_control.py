"""Build a scrambled-script control from the bundled corpus, in reading order.

Every sign code is replaced by another code, via one fixed random permutation
of the code inventory. Frequencies and sequence lengths are kept; sign identity
is destroyed. Seed fixed and output hashed so it cannot be re-drawn after a run.
"""
import csv, random, hashlib, sys
sys.path.insert(0, '.')
from indus_workbench.data import orient

SEED = 20261228
rows = list(csv.DictReader(open('data/indus_website_real_corpus.csv')))
seqs = [orient(r['sign_sequence'].split(), r['reading_direction']) for r in rows]
inventory = sorted({t for s in seqs for t in s})
shuffled = inventory[:]
random.Random(SEED).shuffle(shuffled)
perm = dict(zip(inventory, shuffled))
out = 'results/scrambled_control_2026-12-28.csv'
with open(out, 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['inscription_id', 'scrambled_sequence_reading_order'])
    for r, s in zip(rows, seqs):
        w.writerow([r['inscription_id'], ' '.join(perm[t] for t in s)])
print('codes:', len(inventory), 'texts:', len(seqs))
print('sha256:', hashlib.sha256(open(out, 'rb').read()).hexdigest())
print('seed:', SEED)
