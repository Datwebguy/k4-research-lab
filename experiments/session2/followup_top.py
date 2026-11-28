"""Re-test top-z class functions with 40 shuffled-ciphertext nulls and 2x search effort."""
import json, numpy as np
from multiprocessing import Pool
from common import *
from sa_free import run
rows = json.load(open("run_free_results.json")); d = json.load(open("consistent_classes.json"))
top = [r[0] for r in rows[:8]]
nonc = [i for i in range(N) if i not in PT_CRIB]
def one(args):
    nm, j = args; cls = d["classes"][nm]
    if j < 0: return run(CT, cls, PT_CRIB, restarts=16, iters=600000, seed0=21)[0]
    rng = np.random.default_rng(5000 + j); c2 = list(CT); sh = [c2[i] for i in nonc]; rng.shuffle(sh)
    for i, v in zip(nonc, sh): c2[i] = v
    return run(c2, cls, PT_CRIB, restarts=16, iters=600000, seed0=21)[0]
if __name__ == "__main__":
    with Pool(4) as p:
        for nm in top:
            r = p.map(one, [(nm, j) for j in range(-1, 40)])
            real, nulls = r[0], np.array(r[1:])
            print(nm, "k", max(d["classes"][nm]) + 1, "real", round(real, 3), "null mean/sd/max", round(nulls.mean(), 3), round(nulls.std(), 3), round(nulls.max(), 3), "z", round((real - nulls.mean()) / nulls.std(), 2), "nulls>=real:", int((nulls >= real).sum()), flush=True)
