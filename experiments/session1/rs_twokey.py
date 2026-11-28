# researcher test: key k_i = A[i mod p] + B[i mod q] (two superimposed periodic keys) vs 24 crib equations.
ct="OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR"
pt={}
for i,c in enumerate("EASTNORTHEAST"):pt[21+i]=c
for i,c in enumerate("BERLINCLOCK"):pt[63+i]=c
K="KRYPTOSABCDEFGHIJLMNQUVWXZ"
alphas={"AZ":{chr(65+i):i for i in range(26)},"KRY":{c:i for i,c in enumerate(K)}}
def consistent(ks,p,q):
    # nodes: ('a',r) ('b',r); edge weight: A[r1]+B[r2]=k  -> potentials with sign: use A and -B
    par={}; off={}
    def find(x):
        if par.setdefault(x,x)==x: off.setdefault(x,0); return x,0
        r,o=find(par[x]); par[x]=r; off[x]=(off[x]+o)%26; return r,off[x]
    for i,k in ks.items():
        a=('a',i%p); b=('b',i%q)
        ra,oa=find(a); rb,ob=find(b)
        # A[a]=oa+X[ra]; B[b]=ob+X[rb]; want A+B=k.. use B'=-B: A - B' = k
        # represent B' offset: B'=-B ; treat node b stores B' = -B => A-B'=k  => oa+Xra -(ob+Xrb)=k
        if ra==rb:
            if (oa-ob)%26!=k%26: return False
        else:
            par[rb]=ra; off[rb]=(oa-ob-k-0)%26  # X[rb]=X[ra]+ (oa-ob-k)
    return True
# careful: sign handling above treats b-node as B' ; B=-B' so consistency check on sums is equivalent.
hits=[]
for an,al in alphas.items():
  for mode in ("vig","beau","var"):
    ks={}
    for i,p in pt.items():
        c=al[ct[i]];q=al[p]
        ks[i]={"vig":c-q,"beau":c+q,"var":q-c}[mode]%26
    for p in range(1,27):
      for q in range(p+1,27):
        if p+q>24: continue
        if consistent(ks,p,q): hits.append((an,mode,p,q))
print(len(hits)); print(hits[:50])
