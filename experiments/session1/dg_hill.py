import numpy as np, itertools, sys
from score import score
C="OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR"
cr={}
for s,p in ((21,"EASTNORTHEAST"),(63,"BERLINCLOCK")):
    for i,ch in enumerate(p): cr[s+i]=ch
def keyed(w):
    a=""
    for ch in w+"ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        if ch not in a:a+=ch
    return a
alphs={"AZ":keyed(""),"KRYPTOS":keyed("KRYPTOS"),"rev":keyed("")[::-1]}
tot=0
for an,al in alphs.items():
    idx={c:i for i,c in enumerate(al)}
    cn=np.array([idx[c] for c in C]); 
    for direction in ("enc","dec"):   # enc: C=K P ; dec: P=K C
        for n in (2,3,4):
            for aff in (0,1):
                if aff and n==4: continue
                for off in range(n):
                    blocks=[]
                    for s in range(off,97-n+1,n):
                        if all((s+j) in cr for j in range(n)):
                            blocks.append((np.array([idx[cr[s+j]] for j in range(n)]),cn[s:s+n]))
                    if len(blocks)<1: continue
                    X=np.array([b[0] if direction=="enc" else b[1] for b in blocks])
                    Y=np.array([b[1] if direction=="enc" else b[0] for b in blocks])
                    m=n+aff
                    if aff: X=np.hstack([X,np.ones((len(X),1),int)])
                    cand=np.array(list(itertools.product(range(26),repeat=m)))  # 26^m
                    rows=[]
                    prod=(cand@X.T)%26   # (26^m, nb)
                    for j in range(n):
                        ok=(prod==Y[:,j][None,:]).all(1)
                        rows.append(cand[ok])
                    ncomb=1
                    for r in rows: ncomb*=len(r)
                    tot+=ncomb
                    best=-99;bp=None
                    if ncomb<=200000:
                        for comb in itertools.product(*rows):
                            M=np.array(comb)
                            K=M[:,:n]; b=M[:,n] if aff else np.zeros(n,int)
                            # invert mod 26
                            d=int(round(np.linalg.det(K)))%26
                            if np.gcd(d,26)!=1: continue
                            dinv=pow(d,-1,26)
                            import sympy
                            Ki=np.array(sympy.Matrix(K.tolist()).inv_mod(26).tolist(),dtype=int)
                            out=[]
                            for s in range(off):
                                out.append("?")
                            # apply to blocks
                            txt=""
                            data=cn if direction=="dec" else cn
                            full=list(range(97))
                            res=[None]*97
                            for s in range(off,97-n+1,n):
                                v=cn[s:s+n]
                                if direction=="enc": pv=(Ki@((v-b)%26))%26
                                else: pv=(K@v+b)%26
                                for j in range(n): res[s+j]=al[pv[j]]
                            t="".join(x if x else "?" for x in res)
                            t2="".join(x for x in t if x!="?" )
                            sc=score(t2)
                            if sc>best: best=sc;bp=t
                    print(an,direction,"n",n,"aff",aff,"off",off,"blocks",len(blocks),"rowcands",[len(r) for r in rows],"best",round(best,2),bp if best>-6.5 else "",flush=True)
print("total key combos consistent",tot)
