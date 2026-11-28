"""Diagnose session2 shift control failure: reproduce one planted run of run_shift2 and test
(a) found vs true crib-free score (search failure vs objective failure),
(b) whether SA started AT the truth stays there (objective sanity),
(c) how destructive the CP-SAT Hamming projection step is (letters changed / score after projection),
(d) acceptance rate of single moves from a feasible state (feasible-region connectivity)."""
import sys, numpy as np, time
sys.path.insert(0, "/home/user/k4-research-lab/experiments/session2")
from common import *
import sa_shift
from sa_shift import sa, project, score_state, run_shift2
from passage import PASSAGE
mode, m, off = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
rng = np.random.default_rng(off + m)
pt = [ord(c) - 65 for c in PASSAGE[off:off + N]]
for i, p in PT_CRIB.items(): pt[i] = p
cls = [i % m for i in range(N)]
S1 = rng.permutation(26); S2 = S1 if mode.endswith("S") else rng.permutation(26)
d = rng.integers(0, 26, m); inv2 = np.argsort(S2)
ct = [int(inv2[(S1[pt[i]] + d[cls[i]]) % 26 if mode.startswith("vig") else (d[cls[i]] - S1[pt[i]]) % 26]) for i in range(N)]
tied = mode.endswith("S"); beau = mode.startswith("beau")
sa_shift.CT = list(ct)
import shift_cpsat; shift_cpsat.CT = list(ct)
ct_a = np.array(ct, np.int64); cls_a = np.array(cls, np.int64)
ts, tb, ttxt = score_state(ct_a, cls_a, S1.astype(np.int64), S2.astype(np.int64), d.astype(np.int64), tied, beau)
print("truth score", round(ts, 3), "crib mismatches", tb, "decrypt==pt", ttxt == "".join(chr(65+p) for p in pt))
# (b) SA started at truth, same params as run_shift2 inner loop
P1 = S1.astype(np.int64).copy(); P2 = P1 if tied else S2.astype(np.int64).copy(); dd = d.astype(np.int64).copy()
sa(ct_a, cls_a, P1, P2, dd, tied, beau, NONCRIB_WIN, TABLE, CRIBPOS := sa_shift.CRIBPOS, sa_shift.CRIBP, 60000, 0.01, 0.01, 7, 0.5)
fs, fb, ftxt = score_state(ct_a, cls_a, P1, P2, dd, tied, beau)
acc = np.mean([ftxt[i] == chr(65 + pt[i]) for i in range(N) if i not in PT_CRIB])
print("(b) SA from truth, final state: score", round(fs, 3), "crib mismatches", fb, "noncrib acc", round(acc, 3))
prj = project(cls, mode, (P1, P2 if not tied else P1, dd))
ps, pb, ptxt = score_state(ct_a, cls_a, *prj, tied, beau)
acc2 = np.mean([ptxt[i] == chr(65 + pt[i]) for i in range(N) if i not in PT_CRIB])
print("(c) after projection: score", round(ps, 3), "mismatches", pb, "acc", round(acc2, 3),
      "alphabet entries changed", int((prj[0] != P1).sum()) + (0 if tied else int((prj[1] != P2).sum())), "shifts changed", int((prj[2] != dd).sum()))
t0 = time.time(); s, rec, st = run_shift2(ct, cls, mode, seed0=off + 3)
acc3 = np.mean([rec[i] == chr(65 + pt[i]) for i in range(N) if i not in PT_CRIB])
print("(a) run_shift2: found", round(s, 3), "vs truth", round(ts, 3), "acc", round(acc3, 3), "time", round(time.time() - t0))
