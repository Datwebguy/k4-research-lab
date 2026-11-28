"""Real K4 through shift-model SA+projection (control only partly successful -> result is INCONCLUSIVE, see log_control_shift.txt)."""
import json, numpy as np, time
from multiprocessing import Pool
from common import *
from sa_shift import run_shift2
res = json.load(open("shift_cpsat_results.json")); allc = class_functions()
jobs = [(k.split(":")[0], k.split(":")[1]) for k, v in res.items() if v == "SAT" and k.split(":")[1] != "beau2"]
def job(a):
    nm, mode = a; cls = list(allc[nm])
    s, pt, st = run_shift2(CT, cls, mode, rounds=15, iters=60000, seed0=3)
    return nm, mode, max(cls) + 1, s, pt
if __name__ == "__main__":
    t0 = time.time()
    with Pool(4) as p: out = p.map(job, jobs, chunksize=3)
    out = [o for o in out if o[3] is not None]; out.sort(key=lambda o: -o[3])
    json.dump(out, open("run_shift_results.json", "w"))
    print("jobs", len(jobs), "time", round(time.time() - t0), "best:", [(o[0], o[1], o[2], round(o[3], 3)) for o in out[:5]])
    for o in out[:5]: print(o[4])
    print("# with crib-free score > -4.8:", sum(o[3] > -4.8 for o in out), " > -5.2:", sum(o[3] > -5.2 for o in out))
