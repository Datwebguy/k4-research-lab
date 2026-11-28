import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from mask_a import C,AZ,alph,keyed
from mask_b import ks
from score import score
A=alph[7];best=[]
for mode in("vig","var"):
    K=ks(A,mode);p,q=11,13
    # solve with a0 free
    for a0 in range(26):
        val={("a",0):a0};ch=True
        while ch:
            ch=False
            for pos,k in K:
                u=("a",pos%p);v=("b",pos%q)
                if u in val and v not in val:val[v]=(k-val[u])%26;ch=True
                if v in val and u not in val:val[u]=(k-val[v])%26;ch=True
        # unknown remaining letters -> try 0 (unresolved)
        idx={c:i for i,c in enumerate(A)}
        pt=""
        miss=0
        for i in range(97):
            u=("a",i%p);v=("b",i%q)
            if u in val and v in val:
                k=(val[u]+val[v])%26
                c=idx[C[i]]
                x={"vig":c-k,"var":c+k}[mode]%26
                pt+=A[x]
            else:pt+="?";miss+=1
        best.append((miss,a0,mode,pt))
print(sorted(best)[:3])
