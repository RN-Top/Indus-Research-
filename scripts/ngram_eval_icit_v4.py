"""Stronger exploratory model: interpolated trigram, same split and controls as v3.

Weights (0.1 unigram, 0.3 bigram, 0.6 trigram) are fixed in advance, not tuned on
holdout. Real order vs within-text shuffled order, both trained and tested alike.
Internal research only; outputs to results/; not committed.
"""
import json, math, random, sys, collections, hashlib
sys.path.insert(0, '.')
from indus_workbench.data import holdout_split

SEED = 20261229
W1, W2, W3 = 0.1, 0.3, 0.6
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
rng = random.Random(SEED)

def shuffled(seqs):
    out = []
    for s in seqs:
        t = s[:]
        rng.shuffle(t)
        out.append(t)
    return out

def fit(seqs):
    uni = collections.Counter(); bi = collections.Counter(); tri = collections.Counter()
    bictx = collections.Counter(); trictx = collections.Counter(); unictx = 0
    for s in seqs:
        p = ['<s>', '<s>'] + s + ['</s>']
        for i in range(2, len(p)):
            a, b, c = p[i-2], p[i-1], p[i]
            uni[c] += 1; unictx += 1
            bi[(b, c)] += 1; bictx[b] += 1
            tri[(a, b, c)] += 1; trictx[(a, b)] += 1
    return uni, bi, tri, bictx, trictx, unictx

def prob(model, a, b, c):
    uni, bi, tri, bictx, trictx, unictx = model
    pu = (uni[c] + K) / (unictx + K * (V + 1))
    pb = (bi[(b, c)] + K) / (bictx[b] + K * (V + 1))
    pt = (tri[(a, b, c)] + K) / (trictx[(a, b)] + K * (V + 1))
    return W1 * pu + W2 * pb + W3 * pt

def ppl(model, seqs):
    total = n = 0
    for s in seqs:
        p = ['<s>', '<s>'] + s + ['</s>']
        for i in range(2, len(p)):
            total += math.log(prob(model, p[i-2], p[i-1], p[i])); n += 1
    return math.exp(-total / n), n

real_ppl, n_tok = ppl(fit(train), test)
shuf_ppl, _ = ppl(fit(shuffled(train)), shuffled(test))
out = {
    'source': 'data/icit_merged_paragorth/merged-corpus-canonical.json (internal research only)',
    'model': 'interpolated trigram, weights fixed a priori', 'weights': [W1, W2, W3],
    'train_texts': len(train), 'holdout_texts': len(test), 'holdout_tokens': n_tok,
    'codes': V, 'smoothing_k': K, 'seed': SEED,
    'real_order_ppl': round(real_ppl, 2),
    'within_text_shuffled_order_ppl': round(shuf_ppl, 2),
    'uniform_baseline_ppl': V,
}
path = 'results/ngram_eval_icit_v4_2026-12-29.json'
json.dump(out, open(path, 'w'), indent=2)
print(json.dumps(out, indent=2))
print('sha256:', hashlib.sha256(open(path, 'rb').read()).hexdigest())
