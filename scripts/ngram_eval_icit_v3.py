"""Order control: shuffle sign order within each text (train and holdout).

If real order predicts better than within-text shuffles, the sign sequences carry
ordering structure. Relabelling alone cannot show this, since a bigram model is
invariant under relabelling (see v2). Internal research only; outputs to results/.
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
rng = random.Random(SEED)

def shuffled(seqs):
    out = []
    for s in seqs:
        t = s[:]
        rng.shuffle(t)
        out.append(t)
    return out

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

real = ppl(fit(train), test)[0]
shuf_model = fit(shuffled(train))
shuf = ppl(shuf_model, shuffled(test))[0]
out = {
    'source': 'data/icit_merged_paragorth/merged-corpus-canonical.json (internal research only)',
    'holdout_texts': len(test), 'codes': V, 'seed': SEED,
    'real_order_ppl': round(real, 2),
    'within_text_shuffled_order_ppl': round(shuf, 2),
    'uniform_baseline_ppl': V,
}
path = 'results/ngram_eval_icit_v3_2026-12-29.json'
json.dump(out, open(path, 'w'), indent=2)
print(json.dumps(out, indent=2))
print('sha256:', hashlib.sha256(open(path, 'rb').read()).hexdigest())
