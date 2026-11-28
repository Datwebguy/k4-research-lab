"""Re-derive: minimum number of simple-substitution alphabets needed to explain the 24 crib pairs.
Two crib positions CONFLICT if they cannot share one (injective) substitution alphabet:
 same plaintext letter -> different cipher letters, or different plaintext letters -> same cipher letter.
Min alphabets = chromatic number of the conflict graph (solved exactly with OR-Tools CP-SAT)."""
from ortools.sat.python import cp_model
C=open("datasets/ciphertext/k4.txt").read().strip()
cr={}
for s,w in ((21,"EASTNORTHEAST"),(63,"BERLINCLOCK")):
    for i,p in enumerate(w): cr[s+i]=p
pos=sorted(cr)
conf=[(a,b) for ai,a in enumerate(pos) for b in pos[ai+1:]
      if (cr[a]==cr[b])!=(C[a]==C[b])]
print("crib positions",len(pos),"conflict edges",len(conf))
def feasible(k):
    m=cp_model.CpModel(); col={p:m.NewIntVar(0,k-1,f"c{p}") for p in pos}
    for a,b in conf: m.Add(col[a]!=col[b])
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=30
    r=s.Solve(m); return r in (cp_model.OPTIMAL,cp_model.FEASIBLE), r==cp_model.INFEASIBLE
for k in range(1,6):
    ok,inf=feasible(k); print(f"{k} alphabets: {'feasible' if ok else 'INFEASIBLE (proved)' if inf else 'unknown'}")
    if ok: break
# which pairs force it (a triangle?)
adj={p:set() for p in pos}
for a,b in conf: adj[a].add(b); adj[b].add(a)
tri=[(a,b,c) for a,b in conf for c in adj[a]&adj[b] if c>b]
print("conflict triangles:",len(tri),"example:",[(p+1,cr[p],C[p]) for p in tri[0]] if tri else None)
