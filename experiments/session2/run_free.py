"""Real K4 vs shuffled-noncrib-ciphertext nulls for every free-alphabet-consistent class function with k<=KMAX."""
import json, sys, numpy as np, time
from multiprocessing import Pool
from common import *
from sa_free import run, tostr
KMAX = 20; NNULL = 5
d = json.load(open("consistent_classes.json"))
names = [n for n, k in d["consistent"].items() if k <= KMAX]
def job(nm):
    cls = d["classes"][nm]
    s, pt = run(CT, cls, PT_CRIB, restarts=8, iters=300000, seed0=11)
    nonc = [i for i in range(N) if i not in PT_CRIB]
    nulls = []
    for j in range(NNULL):
        rng = np.random.default_rng(1000 + j)
        c2 = list(CT); sh = [c2[i] for i in nonc]; rng.shuffle(sh)
        for i, v in zip(nonc, sh): c2[i] = v
        # shuffled ct must keep crib consistency: crib positions untouched, so identical constraints
        nulls.append(run(c2, cls, PT_CRIB, restarts=8, iters=300000, seed0=11)[0])
    return nm, max(cls) + 1, s, pt, nulls
if __name__ == "__main__":
    t0 = time.time()
    with Pool(4) as p: res = p.map(job, names, chunksize=4)
    rows = []
    for nm, k, s, pt, nulls in res:
        mu, sd = np.mean(nulls), np.std(nulls) + 1e-9
        rows.append((nm, k, round(s, 3), round(mu, 3), round(sd, 3), round((s - mu) / sd, 2), pt))
    rows.sort(key=lambda r: -r[5])
    json.dump(rows, open("run_free_results.json", "w"))
    print("n class functions:", len(rows), "time", round(time.time() - t0))
    print("real score range", min(r[2] for r in rows), max(r[2] for r in rows), "| z>3:", sum(r[5] > 3 for r in rows), " z>2:", sum(r[5] > 2 for r in rows))
    print("count real > -4.8:", sum(r[2] > -4.8 for r in rows), "| null>-4.8 rate:", "see mu column")
    for r in rows[:15]: print(r[:6], r[6])
    print("mean null mu by k:"); 
    import collections; bk = collections.defaultdict(list)
    for r in rows: bk[r[1]].append((r[2], r[3]))
    for k in sorted(bk): print(k, len(bk[k]), "real", round(np.mean([a for a, b in bk[k]]), 3), "null", round(np.mean([b for a, b in bk[k]]), 3))
