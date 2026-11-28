"""Section 1 add-on: QIII-Beaufort (one unknown mixed alphabet S on both sides, X(c) + X(p) = s mod 26).
Min # distinct s. (QI/QII/QIV Beaufort reduce to the Vigenere forms by reversing an unknown alphabet; QIII does not.)"""
import sys, json, random
sys.path.insert(0, "/home/user/k4-research-lab/experiments/session3/structure")
from common import *
from ortools.sat.python import cp_model

def model(k, ct=CT):
    m = cp_model.CpModel()
    X = [m.NewIntVar(0, 25, f"x{i}") for i in range(26)]; m.AddAllDifferent(X)
    sh = [m.NewIntVar(0, 25, f"s{r}") for r in range(k)]
    for r in range(k - 1): m.Add(sh[r] < sh[r + 1])
    for i in POS:
        p = ord(PT[i]) - 65; c = ord(ct[i - 1]) - 65
        b = [m.NewBoolVar("") for _ in range(k)]; m.AddExactlyOne(b)
        for r in range(k):
            t = m.NewIntVar(-2, 2, "")
            m.Add(X[c] + X[p] == sh[r] + 26 * t).OnlyEnforceIf(b[r])
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 300; s.parameters.num_workers = 4
    r = s.Solve(m)
    return {cp_model.OPTIMAL: "SAT", cp_model.FEASIBLE: "SAT", cp_model.INFEASIBLE: "UNSAT"}.get(r, "UNKNOWN")

out = {}
for k in range(3, 9):
    out[k] = model(k); print(k, out[k], flush=True)
    if out[k] == "SAT": break
ctrl = []
for seed in range(3):
    g = random.Random(seed); S = g.sample(AZ, 26); sh = g.sample(range(26), 4); ct = list(CT)
    for i in POS: ct[i - 1] = S[(g.choice(sh) - S.index(PT[i])) % 26]
    ctrl.append(model(4, "".join(ct)))
out["positive_control_k4(should be SAT)"] = ctrl
print(out)
json.dump(out, open("/home/user/k4-research-lab/experiments/session3/structure/s1b_results.json", "w"))
