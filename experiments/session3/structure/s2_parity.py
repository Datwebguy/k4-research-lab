"""Section 2: parity invariant (c_i + i) mod 2 constant per repeated crib plaintext letter; exact chance
probability; analogues mod 3, mod 13, KA index. Nulls: (a) shuffle of K4's 97 letters, (b) iid K4 frequencies.
Positive control: planted Quagmire-I-like text with key parity locked to position must show the invariant."""
import sys, json, random, itertools
from collections import Counter
import numpy as np
sys.path.insert(0, "/home/user/k4-research-lab/experiments/session3/structure")
from common import *

groups = {}
for i in POS: groups.setdefault(PT[i], []).append(i)
groups = {p: v for p, v in groups.items() if len(v) > 1}
npairs = sum(len(v) * (len(v) - 1) // 2 for v in groups.values())
nconstr = sum(len(v) - 1 for v in groups.values())
R = {"groups": groups, "n_pairs": npairs, "n_independent_constraints": nconstr}

def table(alpha):
    return np.array([alpha.index(ch) for ch in AZ])
IDX = {"AZ": table(AZ), "KA": table(KA)}
gpos = [np.array(v) for v in groups.values()]
pos_arr = np.array(POS)

def pass_pairs(ct_idx, m, a):
    """ct_idx: array (..., 97) of alphabet indices. returns # passing pairs (..,)"""
    tot = 0
    for g in gpos:
        f = (ct_idx[..., g - 1] + a * g) % m
        for x, y in itertools.combinations(range(len(g)), 2):
            tot = tot + (f[..., x] == f[..., y])
    return tot

ct_num = np.array([ord(c) - 65 for c in CT])
TESTS = [(al, m, a) for al in ("AZ", "KA") for m in (2, 3, 13) for a in range(m)]
obs = {f"{al}_m{m}_a{a}": int(pass_pairs(IDX[al][ct_num], m, a)) for al, m, a in TESTS}
R["observed_pass_pairs(of %d)" % npairs] = obs
R["per_letter_parity_AZ (c+i mod 2)"] = {p: [int((ord(CT[i - 1]) - 65 + i) % 2) for i in v] for p, v in groups.items()}
R["per_letter_AZ: plain parity vs (c+i) parity"] = {p: (int((ord(p) - 65) % 2), int((ord(CT[v[0] - 1]) - 65 + v[0]) % 2)) for p, v in groups.items()}
# all 24 crib positions: is (k_i + i) mod 2 constant (AZ vig)?  k = c - p
R["AZ_vig_(k+i)mod2_all24"] = "".join(str((ord(CT[i - 1]) - ord(PT[i]) + i) % 2) for i in POS)

# exact probability under iid-K4-frequency null for the headline test (AZ, m=2, a=1)
freq = Counter(CT); pi_odd = sum(v for k, v in freq.items() if (ord(k) - 65) % 2) / 97
def exact_iid(pi):
    P = 1.0
    for g in groups.values():
        q = [pi if (i % 2 == 0) else 1 - pi for i in g]  # P(c_i + i odd): c odd & i even, or c even & i odd
        P *= np.prod(q) + np.prod([1 - x for x in q])
    return P
R["K4_fraction_odd_AZ_index"] = pi_odd
R["exact_P_iid_AZ_m2_a1"] = exact_iid(pi_odd)
R["exact_P_iid_uniform_m2"] = exact_iid(0.5)

# Monte Carlo nulls
rng = np.random.default_rng(12345)
NS = 1_000_000
def sims(kind):
    if kind == "shuffle":
        X = np.tile(ct_num, (NS, 1)); X = rng.permuted(X, axis=1)
    else:
        p = np.bincount(ct_num, minlength=26) / 97; X = rng.choice(26, size=(NS, 97), p=p)
    return X
for kind in ("shuffle", "iid"):
    X = sims(kind)
    full = {}
    anyfull = np.zeros(NS, bool); anyfull_m2 = np.zeros(NS, bool)
    for al, m, a in TESTS:
        pp = pass_pairs(IDX[al][X], m, a)
        key = f"{al}_m{m}_a{a}"
        full[key] = float(np.mean(pp >= obs[key]))
        f = pp == npairs; anyfull |= f
        if m == 2: anyfull_m2 |= f
    R[f"null_{kind}_P(pass>=obs) per test"] = full
    R[f"null_{kind}_P(any of {len(TESTS)} tests 13/13)"] = float(anyfull.mean())
    R[f"null_{kind}_P(any mod-2 test 13/13, AZ or KA, a=0/1)"] = float(anyfull_m2.mean())
    del X

# crib-shift robustness: does the AZ m2 a1 invariant hold if the cribs are placed elsewhere?
# (both blocks shifted by s1,s2; positions must stay within 1..97 and not overlap)
shift = {}
b1 = list(range(22, 35)); b2 = list(range(64, 75))
for s1 in range(-21, 64):
    for s2 in range(-63, 24):
        q1 = [i + s1 for i in b1]; q2 = [i + s2 for i in b2]
        if min(q1 + q2) < 1 or max(q1 + q2) > 97 or set(q1) & set(q2): continue
        mp = dict(zip(q1 + q2, [PT[i] for i in b1 + b2]))
        gg = {}
        for i, p in mp.items(): gg.setdefault(p, []).append(i)
        ok = all(len({(ord(CT[i - 1]) - 65 + i) % 2 for i in v}) == 1 for v in gg.values())
        shift[(s1, s2)] = ok
R["crib_placements_tested"] = len(shift)
R["crib_placements_with_full_parity"] = sum(shift.values())
R["full_parity_placements_list"] = [k for k, v in shift.items() if v][:60]
# block-wise: block1 alone, block2 alone
def block_ok(block, s):
    gg = {}
    for i in block: gg.setdefault(PT[i], []).append(i + s)
    return all(len({(ord(CT[j - 1]) - 65 + j) % 2 for j in v}) == 1 for v in gg.values())
R["block1_shifts_full_parity"] = [s for s in range(-21, 64) if block_ok(b1, s)]
R["block2_shifts_full_parity"] = [s for s in range(-63, 24) if block_ok(b2, s)]

# positive control: QI with random mixed plain alphabet, AZ cipher alphabet, key k_i = 2*r_i + (i mod 2)
g = random.Random(5); S1 = g.sample(AZ, 26); ctl = []
for trial in range(5):
    ct = [AZ[g.randrange(26)] for _ in range(97)]
    for i in range(1, 98):
        p = PT.get(i, AZ[g.randrange(26)]); k = 2 * g.randrange(13) + (i % 2)
        ct[i - 1] = AZ[(S1.index(p) + k) % 26]
    ctn = np.array([ord(c) - 65 for c in ct])
    ctl.append(int(pass_pairs(IDX["AZ"][ctn], 2, 1)))
R["positive_control_pass_pairs(expect 13)"] = ctl
print(json.dumps(R, indent=1, default=str))
json.dump(R, open("/home/user/k4-research-lab/experiments/session3/structure/s2_results.json", "w"), indent=1, default=str)
