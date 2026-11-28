"""SA over free per-class alphabets (cipher->plain perms with crib entries fixed), maximising crib-free quadgram mean."""
import numpy as np, numba as nb, json, sys, time
from common import *

@nb.njit(cache=True)
def score_pt(pt, wins, table):
    s = 0.0
    for w in wins:
        s += table[((pt[w] * 26 + pt[w + 1]) * 26 + pt[w + 2]) * 26 + pt[w + 3]]
    return s / len(wins)

@nb.njit(cache=True)
def sa(ct, cls, fixed, D0, wins, table, iters, T0, T1, seed):
    np.random.seed(seed)
    k = D0.shape[0]; n = len(ct)
    D = D0.copy()
    # free cipher letters per class
    pt = np.empty(n, np.int64)
    for i in range(n): pt[i] = D[cls[i], ct[i]]
    cur = score_pt(pt, wins, table); best = cur; bestD = D.copy()
    nfree = np.zeros(k, np.int64); freel = np.zeros((k, 26), np.int64)
    for c in range(k):
        for x in range(26):
            if not fixed[c, x]: freel[c, nfree[c]] = x; nfree[c] += 1
    cand = np.where(nfree >= 2)[0]
    for it in range(iters):
        T = T0 * (T1 / T0) ** (it / iters)
        c = cand[np.random.randint(len(cand))]
        a = freel[c, np.random.randint(nfree[c])]; b = freel[c, np.random.randint(nfree[c])]
        if a == b: continue
        D[c, a], D[c, b] = D[c, b], D[c, a]
        for i in range(n):
            if cls[i] == c: pt[i] = D[c, ct[i]]
        new = score_pt(pt, wins, table)
        if new >= cur or np.random.random() < np.exp((new - cur) / T):
            cur = new
            if cur > best: best = cur; bestD = D.copy()
        else:
            D[c, a], D[c, b] = D[c, b], D[c, a]
            for i in range(n):
                if cls[i] == c: pt[i] = D[c, ct[i]]
    return best, bestD

def setup(ct, cls, crib):
    """crib: dict pos->plain idx. returns fixed mask and random initial D."""
    k = max(cls) + 1
    fixed = np.zeros((k, 26), np.bool_); D0 = np.zeros((k, 26), np.int64)
    rng = np.random.default_rng(0)
    for c in range(k):
        usedp = set()
        for i, p in crib.items():
            if cls[i] == c: D0[c, ct[i]] = p; fixed[c, ct[i]] = True; usedp.add(p)
        pool = [p for p in range(26) if p not in usedp]; rng.shuffle(pool)
        for x in range(26):
            if not fixed[c, x]: D0[c, x] = pool.pop()
    return fixed, D0

def decrypt(ct, cls, D): return np.array([D[cls[i], ct[i]] for i in range(len(ct))])
def tostr(a): return "".join(chr(65 + int(x)) for x in a)

def run(ct, cls, crib, restarts=8, iters=300000, T0=0.05, T1=0.002, seed0=1):
    cls = np.array(cls, np.int64); ct = np.array(ct, np.int64)
    fixed, D0 = setup(ct, cls, crib)
    best = (-99, None)
    for r in range(restarts):
        rng = np.random.default_rng(seed0 * 1000 + r)
        D1 = D0.copy()
        for c in range(len(D1)):   # randomize free part
            fr = [x for x in range(26) if not fixed[c, x]]; vals = D1[c, fr].copy(); rng.shuffle(vals); D1[c, fr] = vals
        s, D = sa(ct, cls, fixed, D1, NONCRIB_WIN, TABLE, iters, T0, T1, seed0 * 1000 + r)
        if s > best[0]: best = (s, D)
    return best[0], tostr(decrypt(ct, cls, best[1]))
