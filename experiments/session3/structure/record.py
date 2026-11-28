"""Record session3 crib-structure facts in the append-only registry. Run from repo root."""
import sys; sys.path.insert(0, "src")
from k4lab import registry as R
c = R.connect(); A = "session3-structure"; F = "structure"; S = "experiments/session3/structure/"
rows = [
 ("alphabet-free crib invariants: self-encipherment, key equalities, key inequalities",
  {"cribs": 24, "null": "20000 shuffles of K4"}, "24 positions, 276 pairs (exact)",
  "Self-enc at 33(S),74(K) [null p=0.27]; ONE equal-(p,c) pair 28/66 R->P diff 38 [p=0.38]; 22 conflict pairs [p=0.60], diffs {1,3,4,5,7,9,34,42,43,45,50}. Counts indistinguishable from random pairing.",
  "s1_invariants.py"),
 ("impossible periods for any periodic substitution (arbitrary alphabet per residue / any Latin-square tableau)",
  {"periods": "1-96"}, "96 periods, exact",
  "Impossible: 1-7,9,10,14,15,17,21,25,34,42,43,45,50. Constrained-but-possible: 8,11,12,13,16,18-20,22-24,26,30-33,35-41,44,46-49,51,52. Vacuous (no congruent crib pair): 27-29, >=53. With any of 12 KNOWN tableaux (vig/beau/var x AZ/KA combos) every non-vacuous period 1-96 is impossible.",
  "s1_invariants.py"),
 ("min alphabets: arbitrary, Latin-square rows, known tableau rows, cyclic tableaux with unknown alphabets",
  {"models": "arb, latin, 12 known tableaux, QI,QII,QIII(vig/beau),QIV", "controls": "planted, 3 per model"}, "exact CP-SAT",
  "arbitrary 3 (2 UNSAT); Latin-square rows 3; known tableau rows = distinct keys: AZ 12-14, KA 13-16; unknown-alphabet cyclic: QIV 3, QIII-vig 4, QI 5, QII 5, QIII-beau 5 (smaller k proved UNSAT). Planted controls all SAT. Null: 81% of shuffled ciphertexts also need exactly 3 alphabets, so '>=3' is not K4-specific.",
  "s1_invariants.py; s1b_quagmire3_beaufort.py; s4_blocks.py"),
 ("parity invariant significance: (c_AZ + i) mod 2 constant per repeated crib letter; mod 3/13 and KA analogues",
  {"tests": 36, "null": "1e6 shuffles and 1e6 iid K4-freq"}, "36 (alphabet,m,a) tests",
  "AZ m2 13/13 pairs (11 independent constraints): exact iid P=4.76e-4, shuffle P=4.77e-4; family-wise over 36 tests P=0.0020. KA index 6/13 (chance); mod 3, mod 13: chance. Only 3 of 5550 crib placements satisfy it (incl. true one). Not explained by AZ or KA plain alphabet with alternating key parity; none of 29 thematic keyword alphabets compatible. Positive control 5/5.",
  "s2_parity.py; s4_blocks.py"),
 ("keystream fragment structure under 12 vig/beau/var x alphabet variants",
  {"stats": 8, "null": "20000 shuffles, max over variants"}, "12 variants x 8 statistics",
  "No significant structure: repeats p=0.034 (AZ beau, 22 equal pairs), offset-42 sum mode 5 (KA/AZ beau) p=0.006, all others p>0.1; with 8 statistics these do not survive correction. Words (KORN etc.) p=0.9995; APs/tableau lines/mirrors chance. Positive controls detect period-7, progressive, offset-42-linked keys.",
  "s3_keystream.py"),
]
for hyp, params, space, res, scr in rows:
    if R.seen(c, F, hyp, params): print("seen:", hyp); continue
    R.record(c, A, F, hyp, params, res, "completed", space_size=space, script=S + scr,
             notes="reports/CRIB_STRUCTURE.md")
    print("recorded:", hyp)
