"""Control for the exact shift test: plant cribs through a random shifted mixed alphabet by class fn; CP-SAT must say SAT."""
import numpy as np
from common import *
from shift_cpsat import solve
rng = np.random.default_rng(5)
for mode in ("vigS", "beauS", "vig2", "beau2"):
    for m in (3, 5, 8):
        cls = [i % m for i in range(N)]
        S1 = rng.permutation(26); S2 = S1 if mode.endswith("S") else rng.permutation(26)   # pos arrays: letter -> index
        d = rng.integers(0, 26, m)
        # build the synthetic ciphertext at crib positions with the planted plaintext (cribs)
        import common
        ct = {}
        for i, p in PT_CRIB.items():
            idx = (S1[p] + d[cls[i]]) % 26 if mode.startswith("vig") else (d[cls[i]] - S1[p]) % 26
            ct[i] = int(np.where(S2 == idx)[0][0])
        old = common.CT; 
        import shift_cpsat; shift_cpsat.CT = [ct.get(i, 0) for i in range(N)]
        st, _ = solve(cls, mode, 10); print(mode, "m", m, "planted ->", st)
        shift_cpsat.CT = old
