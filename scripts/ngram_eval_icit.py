"""Exploratory n-gram model on the merged ICIT copy, evaluated on holdout texts.

Internal research only (Fuls permission). Compares real holdout sequences with a
scrambled control built from the same sign-code permutation, so a model must do
better on real order than on shuffled identities to show any structure.
Outputs go to results/; nothing is published or committed.
"""
import json, math, random, sys, collections, hashlib
sys.path.insert(0, '.')
from indus_workbench.data import holdout_split

SEED = 20261229
K = 0.1  # add-k smoothing
merged = json.load(open('data/icit_merged_paragorth/merged-corpus-canonical.json'))

texts = []
for i, o in enumerate(merged):
    seq = [str(x) for x in o.get('seq_raw', [])]
    if len(seq) < 2:
        continue
    tid = str(o.get('cisi') or f'idx{i}')
    texts.append((tid, seq))

train = [s for t, s in texts if holdout_split(t) != 'holdout']
test = [s for t, s in texts if holdout_split(t) == 'holdout']

codes = sorted({c for s in train + test for c in s})
V = len(codes)
uni = collections.Counter(); bi = collections.Counter(); ctx = collections.Counter()
for s in train:
    p = ['<s>'] + s + ['</s>']
    for a, b in zip(p, p[1:]):
        bi[(a, b)] += 1; ctx[a] += 1
        uni[b] += 1

def logp(a, b):
    return math.log((bi[(a, b)] + K) / (ctx[a] + K * (V + 1)))

def perplexity(seqs):
    total = n = 0
    for s in seqs:
        p = ['<s>'] + s + ['</s>']
        for a, b in zip(p, p[1:]):
            total += logp(a, b); n += 1
    return math.exp(-total / n) if n else float('nan'), n

rnd = random.Random(SEED)
shuffled = codes[:]
rnd.shuffle(shuffled)
perm = dict(zip(codes, shuffled))
test_scr = [[perm[c] for c in s] for s in test]

real_ppl, n_tok = perplexity(test)
scr_ppl, _ = perplexity(test_scr)
out = {
    'source': 'data/icit_merged_paragorth/merged-corpus-canonical.json (internal research only)',
    'train_texts': len(train), 'holdout_texts': len(test), 'holdout_tokens': n_tok,
    'codes': V, 'smoothing_k': K, 'seed': SEED,
    'perplexity_real_holdout': round(real_ppl, 2),
    'perplexity_scrambled_holdout': round(scr_ppl, 2),
    'uniform_baseline_perplexity': V,
}
path = 'results/ngram_eval_icit_2026-12-29.json'
json.dump(out, open(path, 'w'), indent=2)
print(json.dumps(out, indent=2))
print('sha256:', hashlib.sha256(open(path, 'rb').read()).hexdigest())
