"""Exact CP-SAT: do shifts of ONE mixed alphabet (arbitrary permutation) per position class fit the 24 cribs?
 modes: vigS  pos[C]=pos[P]+d_c ; beauS pos[C]=d_c-pos[P] (same permutation S for plain & cipher index)
        vig2  pos2[C]=pos1[P]+d_c with independent permutations S1 (plain) , S2 (cipher)  (Quagmire-like, arbitrary alphabets)
        beau2 pos2[C]=d_c-pos1[P]"""
import json, sys, time
from ortools.sat.python import cp_model
from common import *
def solve(cls, mode, tl=20):
    k = max(cls) + 1
    m = cp_model.CpModel()
    p1 = [m.NewIntVar(0, 25, f"a{i}") for i in range(26)]; m.AddAllDifferent(p1)
    if mode.endswith("S"): p2 = p1
    else: p2 = [m.NewIntVar(0, 25, f"b{i}") for i in range(26)]; m.AddAllDifferent(p2)
    d = [m.NewIntVar(0, 25, f"d{c}") for c in range(k)]
    used = set()
    for i, p in PT_CRIB.items():
        c = cls[i]; key = (c, p, CT[i])
        if key in used: continue
        used.add(key)
        q = m.NewIntVar(-60, 60, ""); 
        if mode.startswith("vig"): m.Add(p2[CT[i]] - p1[p] - d[c] == 26 * q) 
        else: m.Add(p2[CT[i]] + p1[p] - d[c] == 26 * q)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 1
    st = s.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return "SAT", ([s.Value(v) for v in p1], [s.Value(v) for v in p2], [s.Value(v) for v in d])
    return ("UNSAT" if st == cp_model.INFEASIBLE else "UNKNOWN"), None
if __name__ == "__main__":
    d = json.load(open("consistent_classes.json"))
    allc = class_functions()
    out = {}
    import collections
    tally = collections.Counter(); sat = collections.defaultdict(list)
    t0 = time.time()
    for nm, cls in allc.items():   # all 3128, not only free-consistent (shift model is stricter)
        if not consistent(cls): tally["freeinconsistent"] += 1; continue
        k = max(cls) + 1
        if k > 26: continue
        for mode in ("vigS", "beauS", "vig2", "beau2"):
            st, sol = solve(cls, mode, tl=10)
            tally[(mode, st)] += 1
            if st != "UNSAT": sat[mode].append((nm, k, st))
            out[f"{nm}:{mode}"] = st
    print("time", round(time.time() - t0)); print(dict(tally))
    for mode in sat: print(mode, "not-UNSAT:", len(sat[mode]), sat[mode][:20])
    json.dump(out, open("shift_cpsat_results.json", "w"))
