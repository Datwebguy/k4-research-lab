"""Registry rows for session 4 (run from repo root). Idempotent via registry.seen()."""
import sys; sys.path.insert(0, "src")
from k4lab import registry as R
c = R.connect(); A = "session4-lead"
rows = [
 ("controls", "positive-control retrofit of session1 searches (q.py, k4b.py, ak.py, mask_a/a2/b/b2/d, t.c, t2.c, tr/col.c single)",
  {"runs": "session3/controls/runs/*"},
  "PASS 41/41 for q, k4b, mask_*, t, t2; ak.py PTAK/running-key PASS 7/7 but CTAK FAIL for primer L=22,40,59 (bug: required i-L>=0 at all cribs, so L>=22 never tested); tr/col.c col_1 FAIL was a checker bug (tag shared by 192 hits, checker read only the first) -> PASS after fix",
  "completed", "experiments/session3/controls/ctl_lead.py,ctl_mask.py,ctl_t.py,ctl_tr.py"),
 ("autokey", "ciphertext autokey k_i = A.index(C[i-L]), corrected to use only crib positions i>=L (fixes ak.py L>=22 gap)",
  {"L": "1-96 (>=6 constraints)", "alphabets": "10 keyed (as ak.py)", "modes": "vig/beau/var"},
  "0 hits; planted controls L=22,30,40,50,59 PASS 5/5", "rejected", "experiments/session4/ctak_fixed.py"),
 ("layout transposition+periodic", "K4 = OBKR + 3x31 carved lines: 384 distinct grid-route permutations (3x31/31x3, 16 routes, inverses, pairwise compositions) of the 93-letter body, OBKR fixed or dropped, key indexed by plain or cipher position",
  {"periods": "2-26", "tableaux": "vig/beau/var x AZ/KA 4 combos", "arb": "arbitrary alphabet per residue"},
  "Known-tableau hits only at P=23,25,26 with <=1 crib equation (185 vs null 170/205 on random perms) -> none meaningful; arbitrary-alphabet pass counts match random-permutation null. Control 6/6 PASS",
  "rejected", "experiments/session4/layout_grid.py"),
 ("running key", "KRYPTOS tableau text as running key: rows/mirrored/columns up/down, with and without labels, extra-L row N alone, all reversed",
  {"readings": 18, "alphabets": "{AZ,KA}^3", "modes": 3, "offsets": "all covering cribs"},
  "307,968 configs: 0 full fits, none >=8/24 (shuffle null max 7-8). Control 4/4 PASS", "rejected", "experiments/session4/tableau_runkey.py"),
 ("progressive quagmire", "X[c_i] = Y[p_i] +- (a*i + b*i^2) with one ARBITRARY alphabet (Y free & X in {AZ,KA}, or X free & Y in {AZ,KA}); the family that would produce the crib parity pattern",
  {"a": "0-25", "b": "0-25", "signs": "vig/beau"},
  "0 of 5408 consistent (null on 200 shuffles: 0). Control 8/8 PASS", "rejected", "experiments/session4/progressive_quag.py"),
 ("indicator/primer", "OBKR as 4-letter periodic key, Gromark/Vimark primer, or autokey primer (lead L2)", {},
  "Already covered: period 4 impossible for any alphabet (conflict diff 4); Gromark primers L2-8 exhaustive (#20); CTAK L=4 (#5 and session4 fix); no new run", "rejected", "reports/CRIB_STRUCTURE.md; registry #20"),
]
n = 0
for fam, h, p, res, st, sc in rows:
    if R.seen(c, fam, h, p): continue
    R.record(c, A, fam, h, p, res, st, script=sc); n += 1
print("added", n)
