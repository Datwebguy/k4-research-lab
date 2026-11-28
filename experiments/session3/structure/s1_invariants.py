"""Section 1: alphabet-free crib invariants, impossible periods, minimum alphabets / tableau rows.
Run: python experiments/session3/structure/s1_invariants.py  (from repo root, venv active)."""
import sys, json, random, itertools
sys.path.insert(0, "/home/user/k4-research-lab/experiments/session3/structure")
from common import *
from ortools.sat.python import cp_model

R = {}
pairs = list(itertools.combinations(POS, 2))
P = lambda i: PT[i]; C = lambda i: CT[i - 1]

# --- 1a self-encipherment
selfenc = [i for i in POS if P(i) == C(i)]
# --- 1b equal (p,c) pairs (key equalities under ANY Latin-square tableau), conflicts (key inequalities)
eq = [(a, b) for a, b in pairs if P(a) == P(b) and C(a) == C(b)]
samep_diffc = [(a, b) for a, b in pairs if P(a) == P(b) and C(a) != C(b)]
samec_diffp = [(a, b) for a, b in pairs if C(a) == C(b) and P(a) != P(b)]
conf = samep_diffc + samec_diffp
R["self_encipherment"] = [(i, P(i)) for i in selfenc]
R["key_equalities"] = [(a, b, P(a), C(a), b - a) for a, b in eq]
R["samep_diffc"] = [(a, b, P(a), C(a), C(b), b - a) for a, b in samep_diffc]
R["samec_diffp"] = [(a, b, C(a), P(a), P(b), b - a) for a, b in samec_diffp]
R["conflict_diffs"] = sorted({b - a for a, b in conf})

# --- null: expected counts if ciphertext at crib positions were random (shuffled K4 letters)
rng = random.Random(1)
def counts(ct):
    s = sum(PT[i] == ct[i - 1] for i in POS)
    e = sum(PT[a] == PT[b] and ct[a - 1] == ct[b - 1] for a, b in pairs)
    c = sum((PT[a] == PT[b]) != (ct[a - 1] == ct[b - 1]) for a, b in pairs)
    return s, e, c
obs = counts(CT); sims = []
L = list(CT)
for _ in range(20000):
    rng.shuffle(L); sims.append(counts(L))
R["counts_obs(self,eq,conflict)"] = obs
R["null_shuffle_p(self>=obs)"] = sum(s[0] >= obs[0] for s in sims) / len(sims)
R["null_shuffle_p(eq>=obs)"] = sum(s[1] >= obs[1] for s in sims) / len(sims)
R["null_shuffle_p(conf<=obs)"] = sum(s[2] <= obs[2] for s in sims) / len(sims)
R["null_mean(self,eq,conf)"] = [round(sum(s[k] for s in sims) / len(sims), 3) for k in range(3)]

# --- 1c impossible periods for ANY periodic polyalphabetic substitution (arbitrary alphabet per residue class).
# Period P impossible <=> some conflict pair (a,b) has P | (b-a). Same criterion for any Latin-square tableau
# with a period-P key (key equality forced at i==j mod P; conflict pairs force key inequality).
imp = [p for p in range(1, 97) if any((b - a) % p == 0 for a, b in conf)]
R["periods_possible_1_96_any_alphabets"] = [p for p in range(1, 97) if p not in imp]
R["periods_impossible_1_30"] = [p for p in imp if p <= 30]
# witness per period
R["period_witness"] = {p: next(((a, b) for a, b in conf if (b - a) % p == 0), None) for p in range(1, 31)}
# For KNOWN-tableau keys (key value fixed per position): period P impossible if two positions i==j mod P have different key
for name, (pa, ca) in ALPHS.items():
    for cv in CONVS:
        k = dict(zip(POS, keystream(cv, pa, ca)))
        ok = [p for p in range(1, 97) if all(k[a] == k[b] for a, b in pairs if (b - a) % p == 0)]
        R[f"periods_possible_{name}_{cv}"] = ok

# --- 1d minimum number of alphabets
def solve(m, t=60):
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    r = s.Solve(m); return {cp_model.OPTIMAL: "SAT", cp_model.FEASIBLE: "SAT", cp_model.INFEASIBLE: "UNSAT"}.get(r, "UNKNOWN"), s

def arbitrary_alphabets(k, pt=PT, ct=CT, latin=False):
    """k permutations; each crib position chooses one. latin=True: the k permutations must form a Latin
    rectangle (no two share any p->c), which by Hall's theorem always completes to a 26x26 Latin square."""
    m = cp_model.CpModel()
    M = [[m.NewIntVar(0, 25, f"M{r}_{x}") for x in range(26)] for r in range(k)]
    for r in range(k): m.AddAllDifferent(M[r])
    if latin:
        for x in range(26): m.AddAllDifferent([M[r][x] for r in range(k)])
    for i in POS:
        b = [m.NewBoolVar("") for r in range(k)]; m.AddExactlyOne(b)
        p = ord(pt[i]) - 65; c = ord(ct[i - 1]) - 65
        for r in range(k): m.Add(M[r][p] == c).OnlyEnforceIf(b[r])
    m.Add(M[0][ord(pt[POS[0]]) - 65] == ord(ct[POS[0] - 1]) - 65)  # symmetry break
    return solve(m)[0]

def cyclic_tableau(k, kind, pt=PT, ct=CT):
    """Rows of a cyclic (shift) tableau with UNKNOWN alphabets; min # distinct shifts.
    kind QI: c = AZ[S1^-1(p)+s]  QII: c = S2[AZ^-1(p)+s]  QIII: c = S[S^-1(p)+s]  QIV: c = S2[S1^-1(p)+s].
    (Beaufort/variant conventions are the same model family with relabelled shifts/alphabets.)"""
    m = cp_model.CpModel()
    def perm(name):
        v = [m.NewIntVar(0, 25, f"{name}{x}") for x in range(26)]; m.AddAllDifferent(v); return v
    if kind == "QI": X = perm("x"); Y = list(range(26))
    elif kind == "QII": X = list(range(26)); Y = perm("y")
    elif kind == "QIII": X = perm("x"); Y = X
    else: X = perm("x"); Y = perm("y")
    # X[letter] = position of letter in plain alphabet, Y[letter] = position in cipher alphabet
    sh = [m.NewIntVar(0, 25, f"s{r}") for r in range(k)]
    for r in range(k - 1): m.Add(sh[r] < sh[r + 1])
    for i in POS:
        p = ord(pt[i]) - 65; c = ord(ct[i - 1]) - 65
        b = [m.NewBoolVar("") for r in range(k)]; m.AddExactlyOne(b)
        for r in range(k):
            q = m.NewIntVar(-50, 50, ""); m.Add(q * 1 == 0).OnlyEnforceIf(b[r].Not()) if False else None
            t = m.NewIntVar(-2, 2, "")
            xp = X[p] if not isinstance(X[p], int) else X[p]
            yc = Y[c] if not isinstance(Y[c], int) else Y[c]
            m.Add(yc == xp + sh[r] + 26 * t).OnlyEnforceIf(b[r])
    if kind in ("QIII", "QIV", "QI"):  # shifts can be renormalised: fix smallest = 0 (shift relabel absorbed by Y or X)
        pass
    return solve(m, 120)[0]

R["min_arbitrary"] = {k: arbitrary_alphabets(k) for k in (2, 3)}
R["min_latin_rows"] = {k: arbitrary_alphabets(k, latin=True) for k in (2, 3, 4)}
R["distinct_keys_known_tableau"] = {f"{n}_{cv}": len(set(keystream(cv, *ALPHS[n]))) for n in ALPHS for cv in CONVS}
cyc = {}
for kind in ("QI", "QII", "QIII", "QIV"):
    for k in range(3, 9):
        r = cyclic_tableau(k, kind); cyc[f"{kind}_k{k}"] = r
        print(kind, k, r, flush=True)
        if r == "SAT": break
R["min_cyclic_unknown_alphabet"] = cyc

# --- positive controls: plant solutions with known structure and confirm the solver finds SAT
def plant(kind, k, seed):
    g = random.Random(seed)
    S1 = list(AZ); S2 = list(AZ)
    if kind in ("QI", "QIII", "QIV"): g.shuffle(S1)
    if kind in ("QII", "QIV"): g.shuffle(S2)
    if kind == "QIII": S2 = S1
    shifts = g.sample(range(26), k)
    ct = list(CT)
    for i in POS:
        s = g.choice(shifts); ct[i - 1] = S2[(S1.index(PT[i]) + s) % 26]
    return "".join(ct)
ctrl = {}
for kind in ("QI", "QII", "QIII", "QIV"):
    k = 4
    ctrl[kind] = [cyclic_tableau(k, kind, ct=plant(kind, k, s)) for s in range(3)]
# arbitrary-alphabet control: 3 random alphabets
def plant_arb(k, seed, latin):
    g = random.Random(seed)
    if latin:
        base = list(range(26)); g.shuffle(base); rows = [[AZ[(base[x] + r * 7) % 26] for x in range(26)] for r in range(k)]
    else:
        rows = [g.sample(AZ, 26) for _ in range(k)]
    ct = list(CT)
    for i in POS: ct[i - 1] = g.choice(rows)[ord(PT[i]) - 65]
    return "".join(ct)
ctrl["arb3"] = [arbitrary_alphabets(3, ct=plant_arb(3, s, False)) for s in range(3)]
ctrl["latin3"] = [arbitrary_alphabets(3, ct=plant_arb(3, s, True), latin=True) for s in range(3)]
R["positive_controls(all should be SAT)"] = ctrl
print(json.dumps(R, indent=1, default=str))
json.dump(R, open("/home/user/k4-research-lab/experiments/session3/structure/s1_results.json", "w"), indent=1, default=str)
