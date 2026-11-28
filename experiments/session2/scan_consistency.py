import json, collections
from common import *
cf = class_functions()
res = {nm: (len(set(c)), consistent(c)) for nm, c in cf.items()}
cons = {nm: k for nm, (k, ok) in res.items() if ok}
print("class functions (deduped partitions, >=3 classes):", len(cf))
print("consistent with free alphabets & 24 cribs:", len(cons))
fam = collections.Counter(nm.split("|")[0].split("_")[0].rstrip("0123456789") for nm in cf)
famc = collections.Counter(nm.split("|")[0].split("_")[0].rstrip("0123456789") for nm in cons)
for f in fam: print(f"  {f:8s} total {fam[f]:5d} consistent {famc.get(f,0):5d}")
byk = collections.Counter(cons.values())
print("consistent by #classes:", sorted(byk.items()))
# smallest-k inconsistent mod m
print("mod m consistency:", {m: consistent(canon([i % m for i in range(N)])) for m in range(3, 17)})
json.dump({"consistent": cons, "classes": {nm: list(cf[nm]) for nm in cons}}, open("consistent_classes.json", "w"))
