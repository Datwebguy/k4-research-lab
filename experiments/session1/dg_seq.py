import itertools, math
C="OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR"
cr={}
for s,p in ((21,"EASTNORTHEAST"),(63,"BERLINCLOCK")):
    for i,ch in enumerate(p): cr[s+i]=ch
def keyed(w):
    a=""
    for ch in w+"ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        if ch not in a:a+=ch
    return a
alphs={"AZ":keyed(""),"KRYPTOS":keyed("KRYPTOS"),"ZA":keyed("")[::-1],"KRYPTOS-rev":keyed("KRYPTOS")[::-1]}
modes={"vig":lambda c,p:(c-p)%26,"beau":lambda c,p:(c+p)%26,"var":lambda c,p:(p-c)%26}
pos=sorted(cr)
def ks(al,mode):
    idx={c:i for i,c in enumerate(al)}
    return {i:modes[mode](idx[C[i]],idx[cr[i]]) for i in pos}
# sequences
def primes(n):
    r=[];x=2
    while len(r)<n:
        if all(x%q for q in range(2,int(x**.5)+1)): r.append(x)
        x+=1
    return r
N=400
seqs={}
seqs["prime"]=primes(N)
f=[1,1]
for i in range(N):f.append(f[-1]+f[-2])
seqs["fib"]=f
seqs["lucas"]=[2,1]
for i in range(N):seqs["lucas"].append(seqs["lucas"][-1]+seqs["lucas"][-2])
seqs["sq"]=[i*i for i in range(N)]; seqs["cube"]=[i**3 for i in range(N)]
seqs["tri"]=[i*(i+1)//2 for i in range(N)]; seqs["pow2"]=[pow(2,i,26*13) for i in range(N)]
seqs["fact"]=[math.factorial(i) for i in range(N)]
seqs["lin"]=list(range(N))
seqs["catalan"]=[math.comb(2*i,i)//(i+1) for i in range(60)]
# digits of pi,e,sqrt2
def digits_pi():
    # spigot
    q,r,t,k,m,x=1,0,1,1,3,3; out=[]
    while len(out)<N:
        if 4*q+r-t<m*t: out.append(m); q,r,m=10*q,10*(r-m*t),(10*(3*q+r))//t-10*m
        else: q,r,t,k,m,x=q*k,(2*q+r)*x,t*x,k+1,(q*(7*k+2)+r*x)//(t*x),x+2
    return out
seqs["pidig"]=digits_pi()
from decimal import Decimal,getcontext
getcontext().prec=500
seqs["e"]=[int(c) for c in str(Decimal(1).exp())[0:].replace(".","")][:N]
seqs["sqrt2"]=[int(c) for c in str(Decimal(2).sqrt()).replace(".","")][:N]
seqs["sqrt3"]=[int(c) for c in str(Decimal(3).sqrt()).replace(".","")][:N]
best=[]
for an,al in alphs.items():
  for md in modes:
    k=ks(al,md)
    # S1 polynomial in position, 0/1-based already via offset search
    for off in (0,1):
      for a,b,c in itertools.product(range(26),repeat=3):
        m=sum(1 for i in pos if (a*(i+off)**2+b*(i+off)+c)%26==k[i])
        if m>=14: best.append((m,an,md,"quad",off,a,b,c))
    import numpy as np
    kv=np.array([k[i] for i in pos]); pv=np.array(pos)
    for sn,g in seqs.items():
      g=np.array([x%26 for x in g],dtype=np.int64)
      for o in range(0,len(g)-100):
        gv=g[pv+o]
        for a in range(1,26):
          cc=(kv-a*gv)%26
          m=np.bincount(cc,minlength=26).max()
          if m>=13: best.append((int(m),an,md,sn,o,a))
best.sort(reverse=True)
print(len(best)); 
for b in best[:15]: print(b)
