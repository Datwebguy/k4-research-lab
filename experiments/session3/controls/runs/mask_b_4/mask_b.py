# (b) key[i]=a[i%p]+b[i%q] mod 26, consistency on 24 crib keystream values, all modes, p<=q<=19, p+q<=24
from mask_a import C,AZ,alph
import sys
cr=[(21+i,ch) for i,ch in enumerate("EASTNORTHEAST")]+[(63+i,ch) for i,ch in enumerate("BERLINCLOCK")]
def ks(A,mode,sh1=0,sh2=0):
    idx={c:i for i,c in enumerate(A)}
    out=[]
    for pos,ch in cr:
        pos=pos+(sh1 if pos<50 else sh2)
        c=idx[C[pos]];q=idx[ch]
        out.append((pos,{"vig":c-q,"beau":c+q,"var":q-c}[mode]%26))
    return out
def consistent(K,p,q):
    # nodes a0..a(p-1), b0..b(q-1); edge a[i%p]+b[i%q]=k. potentials: a=x, b=k-x
    adj={}
    for pos,k in K:
        u=("a",pos%p);v=("b",pos%q)
        adj.setdefault(u,[]).append((v,k));adj.setdefault(v,[]).append((u,k))
    val={};comps=0
    for s in adj:
        if s in val:continue
        comps+=1;val[s]=0;st=[s]
        while st:
            u=st.pop()
            for v,k in adj[u]:
                w=(k-val[u])%26
                if v not in val:val[v]=w;st.append(v)
                elif val[v]!=w:return None
    return comps,len(adj)
n=0;res=[]
for ai,A in enumerate(alph):
  for mode in("vig","beau","var"):
    K=ks(A,mode)
    for p in range(2,20):
      for q in range(p,20):
        if p+q>24 or p==q:continue
        n+=1
        r=consistent(K,p,q)
        if r:res.append((p+q,p,q,ai,mode,r))
print("tested",n,"consistent",len(res))
for r in sorted(res)[:30]:print(r)
