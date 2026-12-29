"""Fair control: a model trained on scrambled training texts, tested on scrambled holdout.

Compares (a) model trained on real order, tested on real holdout, with
(b) model trained on scrambled order, tested on scrambled holdout.
Same permutation for both; internal research only; outputs to results/.
"""
import json, math, random, sys, collections, hashlib
sys.path.insert(0, '.')
from indus_workbench.data import holdout_split

SEED = 20261229
K = 0.1
merged = json.load(open('data/icit_merged_paragorth/merged-corpus-canonical.json'))
texts = []
for i, o in enumerate(merged):
    seq = [str(x) for x in o.get('seq_raw', [])]
    if len(seq) < 2:
        continue
    texts.append((str(o.get('cisi') or f'idx{i}'), seq))
train = [s for t, s in texts if holdout_split(t) != 'holdout']
test = [s for t, s in texts if holdout_split(t) == 'holdout']
codes = sorted({c for s in train + test for c in s})
V = len(codes)
shuffled = codes[:]
random.Random(SEED).shuffle(shuffled)
perm = dict(zip(codes, shuffled))

def fit(seqs):
    bi = collections.Counter(); ctx = collections.Counter()
    for s in seqs:
        p = ['<s>'] + s + ['</s>']
        for a, b in zip(p, p[1:]):
            bi[(a, b)] += 1; ctx[a] += 1
    return bi, ctx

def ppl(model, seqs):
    bi, ctx = model
    total = n = 0
    for s in seqs:
        p = ['<s>'] + s + ['</s>']
        for a, b in zip(p, p[1:]):
            total += math.log((bi[(a, b)] + K) / (ctx[a] + K * (V + 1))); n += 1
    return math.exp(-total / n), n

scr = lambda seqs: [[perm[c] for c in s] for s in seqs]
real_model = fit(train)
scr_model = fit(scr(train))
real_ppl, n_tok = ppl(real_model, test)
scr_ppl, _ = ppl(scr_model, scr(test))
out = {
    'source': 'data/icit_merged_paragorth/merged-corpus-canonical.json (internal research only)',
    'train_texts': len(train), 'holdout_texts': len(test), 'holdout_tokens': n_tok,
    'codes': V, 'smoothing_k': K, 'seed': SEED,
    'real_order_model_on_real_holdout_ppl': round(real_ppl, 2),
    'scrambled_model_on_scrambled_holdout_ppl': round(scr_ppl, 2),
    'uniform_baseline_ppl': V,
}
path = 'results/ngram_eval_icit_v2_2026-12-29.json'
json.dump(out, open(path, 'w'), indent=2)
print(json.dumps(out, indent=2))
print('sha256:', hashlib.sha256(open(path, 'rb').read()).hexdigest())
