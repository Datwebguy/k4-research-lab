"""SA over shifted-mixed-alphabet models (vigS, beauS: same permutation; vig2: independent plain/cipher permutations),
 started from a CP-SAT solution satisfying all 24 cribs; objective = crib-free quadgram mean - W*(crib mismatches)."""
import numpy as np, numba as nb, json, sys
from common import *
from sa_free import tostr
from shift_cpsat import solve
CRIBPOS = np.array(CRIBSET, np.int64); CRIBP = np.array([PT_CRIB[i] for i in CRIBSET], np.int64)

@nb.njit(cache=True)
def decrypt(ct, cls, P2, inv1, d, beau, out):
    for i in range(len(ct)):
        x = P2[ct[i]]
        idx = (d[cls[i]] - x) % 26 if beau else (x - d[cls[i]]) % 26
        out[i] = inv1[idx]

@nb.njit(cache=True)
def obj(out, wins, table, cribpos, cribp, W):
    s = 0.0
    for w in wins: s += table[((out[w] * 26 + out[w + 1]) * 26 + out[w + 2]) * 26 + out[w + 3]]
    s /= len(wins); bad = 0
    for j in range(len(cribpos)):
        if out[cribpos[j]] != cribp[j]: bad += 1
    return s - W * bad, bad, s

@nb.njit(cache=True)
def sa(ct, cls, P1, P2, d, tied, beau, wins, table, cribpos, cribp, iters, T0, T1, seed, W):
    np.random.seed(seed)
    k = len(d); n = len(ct)
    inv1 = np.empty(26, np.int64)
    for l in range(26): inv1[P1[l]] = l
    out = np.empty(n, np.int64)
    if tied: P2 = P1
    decrypt(ct, cls, P2, inv1, d, beau, out)
    cur, bad, sc = obj(out, wins, table, cribpos, cribp, 0.0)
    cursc = sc; curbad = bad
    bestS = -99.0; bestP1 = P1.copy(); bestP2 = P2.copy(); bestd = d.copy()
    if bad == 0: bestS = sc
    for it in range(iters):
        T = T0 * (T1 / T0) ** (it / iters)
        Wc = W * min(1.0, 0.1 + 1.5 * it / iters) if W > 0 else 0.0
        cur = cursc - Wc * curbad
        r = np.random.randint(3)
        mv = 2 if r == 2 else (0 if (tied or r == 0) else 1)
        if mv == 0:   # swap in P1 (plain side; also cipher side when tied since P2 is P1)
            a = np.random.randint(26); b = np.random.randint(26)
            P1[a], P1[b] = P1[b], P1[a]; inv1[P1[a]] = a; inv1[P1[b]] = b
        elif mv == 1:  # swap in P2 (cipher side)
            a = np.random.randint(26); b = np.random.randint(26)
            P2[a], P2[b] = P2[b], P2[a]
        else:
            c = np.random.randint(k); old = d[c]; d[c] = np.random.randint(26)
            a = c; b = old
        decrypt(ct, cls, P2, inv1, d, beau, out)
        _, bad, sc = obj(out, wins, table, cribpos, cribp, 0.0)
        new = sc - Wc * bad
        if new >= cur or np.random.random() < np.exp((new - cur) / T):
            cursc = sc; curbad = bad
            if bad == 0 and sc > bestS: bestS = sc; bestP1 = P1.copy(); bestP2 = P2.copy(); bestd = d.copy()
        else:
            if mv == 0: P1[a], P1[b] = P1[b], P1[a]; inv1[P1[a]] = a; inv1[P1[b]] = b
            elif mv == 1: P2[a], P2[b] = P2[b], P2[a]
            else: d[a] = b
    return bestS, bestP1, bestP2, bestd

def run_shift(ct, cls, mode, restarts=12, iters=400000, seed0=1, T0=0.05, T1=0.002, W=3.0):
    """returns best (score, plaintext) with 24/24 cribs or (None, None). Starts: random CP-SAT solutions (random var order via seed)."""
    import shift_cpsat
    shift_cpsat.CT = list(ct)
    k = max(cls) + 1; cls_a = np.array(cls, np.int64); ct_a = np.array(ct, np.int64)
    tied = mode.endswith("S"); beau = mode.startswith("beau")
    st, sol = solve(cls, mode, 20)
    if st != "SAT": return None, None, st
    best = (-99, None)
    rng = np.random.default_rng(seed0)
    for r in range(restarts):
        P1 = np.array(sol[0], np.int64); P2 = P1 if tied else np.array(sol[1], np.int64); d = np.array(sol[2], np.int64)
        s, b1, b2, bd = sa(ct_a, cls_a, P1, P2, d, tied, beau, NONCRIB_WIN, TABLE, CRIBPOS, CRIBP, iters, T0, T1, seed0 * 100 + r, W)
        if s > best[0]:
            inv1 = np.empty(26, np.int64)
            for l in range(26): inv1[b1[l]] = l
            out = np.empty(N, np.int64); decrypt(ct_a, cls_a, b2 if not tied else b1, inv1, bd, beau, out)
            best = (s, tostr(out))
    return best[0], best[1], "SAT"

def project(cls, mode, tgt, tl=5):
    """CP-SAT: crib-consistent solution closest (Hamming over P1,P2,d) to tgt=(P1,P2,d)."""
    from ortools.sat.python import cp_model
    k = max(cls) + 1; tied = mode.endswith("S"); m = cp_model.CpModel()
    p1 = [m.NewIntVar(0, 25, "") for _ in range(26)]; m.AddAllDifferent(p1)
    p2 = p1 if tied else [m.NewIntVar(0, 25, "") for _ in range(26)]
    if not tied: m.AddAllDifferent(p2)
    d = [m.NewIntVar(0, 25, "") for _ in range(k)]
    seen = set()
    for i, p in PT_CRIB.items():
        key = (cls[i], p, CT[i])
        if key in seen: continue
        seen.add(key); q = m.NewIntVar(-60, 60, "")
        if mode.startswith("vig"): m.Add(p2[CT[i]] - p1[p] - d[cls[i]] == 26 * q)
        else: m.Add(p2[CT[i]] + p1[p] - d[cls[i]] - 26 * q == 0)
    eqs = []
    for vars_, vals in ((p1, tgt[0]), (p2, tgt[1]), (d, tgt[2])):
        if vars_ is p2 and tied: continue
        for v, t in zip(vars_, vals):
            b = m.NewBoolVar(""); m.Add(v == int(t)).OnlyEnforceIf(b); m.Add(v != int(t)).OnlyEnforceIf(b.Not()); eqs.append(b)
    m.Maximize(sum(eqs))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 1
    st = s.Solve(m)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return (np.array([s.Value(v) for v in p1], np.int64), np.array([s.Value(v) for v in p2], np.int64), np.array([s.Value(v) for v in d], np.int64))

def score_state(ct_a, cls_a, P1, P2, d, tied, beau):
    inv1 = np.empty(26, np.int64)
    for l in range(26): inv1[P1[l]] = l
    out = np.empty(N, np.int64); decrypt(ct_a, cls_a, P1 if tied else P2, inv1, d, beau, out)
    o, bad, sc = obj(out, NONCRIB_WIN, TABLE, CRIBPOS, CRIBP, 0.0)
    return sc, bad, tostr(out)

def run_shift2(ct, cls, mode, rounds=25, iters=60000, seed0=1, W=0.5, T=0.01):
    """basin hopping: penalty SA at fixed W from a feasible state, then project to nearest crib-consistent state; keep if better."""
    import shift_cpsat; shift_cpsat.CT = list(ct); import sys
    mod = sys.modules[__name__]; mod.CT = list(ct)
    k = max(cls) + 1; cls_a = np.array(cls, np.int64); ct_a = np.array(ct, np.int64)
    tied = mode.endswith("S"); beau = mode.startswith("beau")
    st, sol = solve(cls, mode, 20)
    if st != "SAT": return None, None, st
    cur = (np.array(sol[0], np.int64), np.array(sol[1], np.int64), np.array(sol[2], np.int64))
    cs, bad, txt = score_state(ct_a, cls_a, *cur, tied, beau); best = (cs, txt)
    for r in range(rounds):
        P1 = cur[0].copy(); P2 = P1 if tied else cur[1].copy(); d = cur[2].copy()
        # SA with constant W (W anneal inside sa is W*min(1,.1+1.5*it/iters); use W large=> ends at W)
        sa(ct_a, cls_a, P1, P2, d, tied, beau, NONCRIB_WIN, TABLE, CRIBPOS, CRIBP, iters, T, T, seed0 * 1000 + r, W)
        # sa returns best feasible only; we want its final state: P1,P2,d are mutated in place (final state)
        prj = project(cls, mode, (P1, P2 if not tied else P1, d))
        if prj is None: continue
        s2, bad2, txt2 = score_state(ct_a, cls_a, prj[0], prj[1], prj[2], tied, beau)
        if bad2 == 0 and s2 >= cs: cur, cs = prj, s2; best = (s2, txt2)
    return best[0], best[1], "SAT"
