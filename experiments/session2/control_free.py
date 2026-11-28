"""Positive control: plant English (cribs overwritten) through a class fn + random free alphabets; does SA recover it?"""
import sys, json, numpy as np, time
from common import *
from sa_free import *
from passage import PASSAGE
def plant(offset, rng):
    pt = [ord(c) - 65 for c in PASSAGE[offset:offset + N]]
    for i, p in PT_CRIB.items(): pt[i] = p
    cls = None
    return pt
def control(clsname, cls, offsets=(0, 120, 250), restarts=8, iters=300000):
    cls = list(cls); k = max(cls) + 1; out = []
    for off in offsets:
        rng = np.random.default_rng(off + k)
        pt = plant(off, rng)
        alph = [rng.permutation(26) for _ in range(k)]   # plain->cipher per class
        ct = [int(alph[cls[i]][pt[i]]) for i in range(N)]
        s, rec = run(ct, cls, PT_CRIB, restarts=restarts, iters=iters, seed0=off + 7)
        true = tostr(pt)
        nonc = [i for i in range(N) if i not in PT_CRIB]
        acc = sum(rec[i] == true[i] for i in nonc) / len(nonc)
        out.append((off, round(s, 3), round(quad_score(true), 3), round(acc, 3)))
    return out
if __name__ == "__main__":
    t0 = time.time()
    for m in (3, 4, 5, 6, 8, 11, 13):
        cls = [i % m for i in range(N)]
        if not consistent(cls) and m < 8: pass  # control plants consistent by construction; cribs make real classes inconsistent for m<8 but control cribs are planted so fine
        print("mod", m, "(offset, found_score, true_score, nonCribAcc):", control(f"mod{m}", cls), f"{time.time()-t0:.0f}s", flush=True)
