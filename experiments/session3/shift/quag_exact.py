"""Exact crib-consistency of periodic Quagmire-family ciphers with ARBITRARY mixed alphabets (session3).
Model (0-based position i, class j = i mod m, letters as A=0..Z=25):
  vig : X[c_i] - Y[p_i] == k_j (mod 26)      beau: X[c_i] + Y[p_i] == k_j (mod 26)
  Q1 : Y = S (arbitrary perm, plaintext side), X = identity (straight cipher alphabet)
  Q2 : Y = identity, X = S (ciphertext side)
  Q3 : X = Y = S (one alphabet indexes both)
  Q4 : X, Y independent arbitrary permutations
Variant-Beaufort = vig with negated key, so covered. Two independent solvers: CP-SAT (ortools) and z3.
Usage: python quag_exact.py real | control"""
import sys, json, time
import numpy as np
from ortools.sat.python import cp_model
import z3
sys.path.insert(0, "/home/user/k4-research-lab/src")
from k4lab.core import CIPHERTEXT, CRIBS, N
CT = [ord(c) - 65 for c in CIPHERTEXT]
CRIB = {}
for (a, b), v in CRIBS.items():
    for j, ch in enumerate(v): CRIB[a - 1 + j] = ord(ch) - 65
MODELS = [(q, s) for q in ("Q1", "Q2", "Q3", "Q4") for s in ("vig", "beau")]

def eqs(ct, crib, m):
    return sorted({(i % m, crib[i], ct[i]) for i in crib})

def cpsat(ct, crib, m, q, sign, tl=60, want_sol=False):
    md = cp_model.CpModel()
    ident = list(range(26))
    S = [md.NewIntVar(0, 25, f"s{l}") for l in range(26)]; md.AddAllDifferent(S)
    md.Add(S[0] == 0) if q == "Q3" else None   # rotation symmetry of a single alphabet (S+t gives same cipher) - WLOG
    if q == "Q4":
        T = [md.NewIntVar(0, 25, f"t{l}") for l in range(26)]; md.AddAllDifferent(T); md.Add(T[0] == 0)  # common rotation WLOG
    X = {"Q1": ident, "Q2": S, "Q3": S, "Q4": S}[q]
    Y = {"Q1": S, "Q2": ident, "Q3": S, "Q4": T if q == "Q4" else None}[q]
    k = [md.NewIntVar(0, 25, f"k{j}") for j in range(m)]
    for j, p, c in eqs(ct, crib, m):
        qv = md.NewIntVar(-3, 3, "")
        md.Add((X[c] - Y[p] if sign == "vig" else X[c] + Y[p]) - k[j] == 26 * qv)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 4
    st = s.Solve(md)
    r = {cp_model.OPTIMAL: "SAT", cp_model.FEASIBLE: "SAT", cp_model.INFEASIBLE: "UNSAT"}.get(st, "UNKNOWN")
    if r == "SAT" and want_sol:
        val = lambda v: v if isinstance(v, int) else s.Value(v)
        return r, ([val(v) for v in X], [val(v) for v in Y], [s.Value(v) for v in k])
    return r, None

def z3solve(ct, crib, m, q, sign, tl=120):
    so = z3.Solver(); so.set("timeout", tl * 1000)
    S = [z3.Int(f"s{l}") for l in range(26)]
    T = [z3.Int(f"t{l}") for l in range(26)]
    for v in S + T: so.add(v >= 0, v <= 25)
    so.add(z3.Distinct(*S), z3.Distinct(*T))
    ident = [z3.IntVal(l) for l in range(26)]
    X = {"Q1": ident, "Q2": S, "Q3": S, "Q4": S}[q]
    Y = {"Q1": S, "Q2": ident, "Q3": S, "Q4": T}[q]
    k = [z3.Int(f"k{j}") for j in range(m)]
    for v in k: so.add(v >= 0, v <= 25)
    for j, p, c in eqs(ct, crib, m):
        e = (X[c] - Y[p]) if sign == "vig" else (X[c] + Y[p])
        so.add((e - k[j]) % 26 == 0)
    r = so.check()
    return "SAT" if r == z3.sat else ("UNSAT" if r == z3.unsat else "UNKNOWN")

# ---------------- planted controls ----------------
PASSAGE = open("/home/user/k4-research-lab/experiments/session2/passage.py").read().split('"')[1]
def plant(q, sign, m, seed):
    """random arbitrary alphabets + random periodic key + English plaintext with the K4 cribs inserted."""
    rng = np.random.default_rng(seed)
    off = int(rng.integers(0, len(PASSAGE) - N))
    pt = [ord(ch) - 65 for ch in PASSAGE[off:off + N]]
    for i, p in CRIB.items(): pt[i] = p
    S = rng.permutation(26); T = rng.permutation(26); I = np.arange(26)
    X = {"Q1": I, "Q2": S, "Q3": S, "Q4": S}[q]; Y = {"Q1": S, "Q2": I, "Q3": S, "Q4": T}[q]
    k = rng.integers(0, 26, m); Xinv = np.argsort(X)
    ct = [int(Xinv[(Y[pt[i]] + k[i % m]) % 26 if sign == "vig" else (k[i % m] - Y[pt[i]]) % 26]) for i in range(N)]
    return pt, ct, (X, Y, k)

def perturb(ct, m, seed):
    """genuinely inconsistent: pick two crib positions in the same class with the SAME plain letter and make their
    cipher letters differ (or with different plain letters and make cipher letters equal) -> contradicts any
    per-position-class bijection, hence every model above. Returns None if no such pair exists for this m."""
    rng = np.random.default_rng(seed); ct = list(ct)
    pairs = [(a, b) for a in CRIB for b in CRIB if a < b and a % m == b % m]
    if not pairs: return None
    a, b = pairs[int(rng.integers(len(pairs)))]
    if CRIB[a] == CRIB[b]: ct[b] = (ct[a] + 1 + int(rng.integers(25))) % 26
    else: ct[b] = ct[a]
    return ct

if __name__ == "__main__":
    what = sys.argv[1]
    out = {}
    if what == "real":
        for q, sign in MODELS:
            row = []
            for m in range(1, 27):
                t0 = time.time(); r1, _ = cpsat(CT, CRIB, m, q, sign); r2 = z3solve(CT, CRIB, m, q, sign)
                row.append((m, r1, r2)); out[f"{q}-{sign}-{m}"] = (r1, r2)
                if r1 != r2 and "UNKNOWN" not in (r1, r2): print("SOLVER DISAGREEMENT", q, sign, m, r1, r2)
            print(q, sign, "SAT periods (cpsat/z3):", [m for m, a, b in row if a == "SAT"], [m for m, a, b in row if b == "SAT"],
                  "UNKNOWN:", [m for m, a, b in row if "UNKNOWN" in (a, b)], flush=True)
        json.dump(out, open("quag_exact_real.json", "w"), indent=0)
    else:
        import collections; tally = collections.Counter()
        for q, sign in MODELS:
            for m in range(1, 27):
                pt, ct, _ = plant(q, sign, m, seed=1000 * m + MODELS.index((q, sign)))
                r1, sol = cpsat(ct, CRIB, m, q, sign, want_sol=True); r2 = z3solve(ct, CRIB, m, q, sign)
                tally[("planted", r1, r2)] += 1
                if sol:   # independent check of the returned witness by direct re-encryption of the cribs
                    X, Y, k = sol; Xinv = np.argsort(X)
                    ok = all(int(Xinv[(Y[CRIB[i]] + k[i % m]) % 26 if sign == "vig" else (k[i % m] - Y[CRIB[i]]) % 26]) == ct[i] for i in CRIB)
                    tally[("witness_ok", ok)] += 1
                pc = perturb(ct, m, seed=m)
                if pc is not None:
                    r1, _ = cpsat(pc, CRIB, m, q, sign); r2 = z3solve(pc, CRIB, m, q, sign)
                    tally[("perturbed", r1, r2)] += 1
        print(dict(tally))
