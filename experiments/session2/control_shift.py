"""Positive control for shift models: plant English via class fn + random S1,S2,shifts; run the SAME pipeline."""
import numpy as np, sys
from common import *
import common, shift_cpsat
from sa_shift import run_shift2
from passage import PASSAGE
for mode, m in (("vig2", 8), ("vig2", 13), ("vigS", 8), ("beauS", 13)):
    for off in (0, 120):
        rng = np.random.default_rng(off + m)
        pt = [ord(c) - 65 for c in PASSAGE[off:off + N]]
        for i, p in PT_CRIB.items(): pt[i] = p
        cls = [i % m for i in range(N)]
        S1 = rng.permutation(26); S2 = S1 if mode.endswith("S") else rng.permutation(26)   # letter -> index
        d = rng.integers(0, 26, m); inv2 = np.argsort(S2)
        ct = [int(inv2[(S1[pt[i]] + d[cls[i]]) % 26 if mode.startswith("vig") else (d[cls[i]] - S1[pt[i]]) % 26]) for i in range(N)]
        s, rec, st = run_shift2(ct, cls, mode, seed0=off + 3)
        true = "".join(chr(65 + p) for p in pt)
        nonc = [i for i in range(N) if i not in PT_CRIB]
        acc = sum(rec[i] == true[i] for i in nonc) / len(nonc) if rec else None
        print(mode, "m", m, "off", off, "found", None if s is None else round(s, 3), "true", round(quad_score(true), 3), "acc", acc, flush=True)
