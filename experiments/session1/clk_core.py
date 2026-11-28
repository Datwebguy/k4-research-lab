# core tests for generator-vs-crib keystream (BERLIN-CLOCK agent)
import numpy as np
CT="OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR"
PT={}
for i,c in enumerate("EASTNORTHEAST"):PT[21+i]=c
for i,c in enumerate("BERLINCLOCK"):PT[63+i]=c
POS=sorted(PT)
B1=[p for p in POS if p<40]; B2=[p for p in POS if p>40]
KRY="KRYPTOSABCDEFGHIJLMNQUVWXZ"
AZ="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
def idx(al): return {c:i for i,c in enumerate(al)}
ALS={"AZ":idx(AZ),"KRY":idx(KRY)}
def keys(pos,alc,alp,mode):
    c=np.array([ALS[alc][CT[p]] for p in pos]);p=np.array([ALS[alp][PT[q]] for q in pos])
    return ((c-p) if mode=="vig" else (c+p))%26
def pairs_same(vals):
    return [(j,l) for j in range(len(vals)) for l in range(j+1,len(vals)) if vals[j]==vals[l]]
def test_affine(G,K):
    """G (N,L) ints; K (L,) keys. returns indices where exists m in 1..25 and c: K=m*G+c mod 26"""
    N,L=G.shape; Kd=(K[1:]-K[0])%26; D=(G[:,1:]-G[:,[0]])%26
    hit=np.zeros(N,bool); res=[]
    for m in range(1,26):
        ok=np.ones(N,bool)
        for t in range(L-1):
            idxs=np.nonzero(ok)[0]
            if len(idxs)==0:break
            bad=((m*D[idxs,t]-Kd[t])%26)!=0
            ok[idxs[bad]]=False
        for i in np.nonzero(ok)[0]: res.append((int(i),m))
    return res
def test_func(G,K):
    """K function of G (arbitrary map). returns idx where consistent (needs repeated G)"""
    N,L=G.shape; ok=np.ones(N,bool)
    for j in range(L):
        for l in range(j+1,L):
            ok&=~((G[:,j]==G[:,l])&(K[j]!=K[l]))
    return np.nonzero(ok)[0]
def test_freeP(G,cvals,pl):
    """c - m*G is function of plaintext letter (free plain alphabet)"""
    prs=pairs_same(pl); N=G.shape[0]; res=[]
    if not prs: return res
    for m in range(1,26):
        ok=np.ones(N,bool)
        for (j,l) in prs:
            ok&=((cvals[j]-cvals[l]-m*(G[:,j]-G[:,l]))%26==0)
        for i in np.nonzero(ok)[0]: res.append((int(i),m))
    return res
def test_freeC(G,pvals,cl):
    """p + m*G is function of cipher letter"""
    prs=pairs_same(cl); N=G.shape[0]; res=[]
    if not prs: return res
    for m in range(1,26):
        ok=np.ones(N,bool)
        for (j,l) in prs:
            ok&=((pvals[j]-pvals[l]+m*(G[:,j]-G[:,l]))%26==0)
        for i in np.nonzero(ok)[0]: res.append((int(i),m))
    return res
def all_tests(G,pos,small=False):
    """run all model tests on G (N,len(pos)); returns dict name->hits. G may be reused for sub-blocks."""
    out={}
    pl=[PT[p] for p in pos]; cl=[CT[p] for p in pos]
    for alc in ALS:
        for alp in ALS:
            for mode in ("vig","beau"):
                K=keys(pos,alc,alp,mode)
                h=test_affine(G,K)
                if h: out[("aff",alc,alp,mode)]=h
                if small:
                    h=test_func(G,K)
                    if len(h): out[("func",alc,alp,mode)]=list(map(int,h))
    for alc in ALS:
        cv=np.array([ALS[alc][x] for x in cl])
        h=test_freeP(G,cv,pl)
        if h: out[("freeP",alc)]=h
    for alp in ALS:
        pv=np.array([ALS[alp][x] for x in pl])
        h=test_freeC(G,pv,cl)
        if h: out[("freeC",alp)]=h
    return out
if __name__=="__main__":
    print(len(POS),"crib positions; repeated-plain pairs",len(pairs_same([PT[p] for p in POS])),"repeated-cipher pairs",len(pairs_same([CT[p] for p in POS])))
    print("B1 cipher repeats",len(pairs_same([CT[p] for p in B1])),"B2",len(pairs_same([CT[p] for p in B2])))
    # synthetic validation: key = 3*G+5, G=random
    rng=np.random.default_rng(1)
    G=rng.integers(0,26,(1000,24)); K=(3*G[17]+5)%26
    # fabricate cipher consistent test via test_affine directly
    print(test_affine(G,K))
