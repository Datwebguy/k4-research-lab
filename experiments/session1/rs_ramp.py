# researcher test: additive ramp key k_i = a*i + R[i mod m] over crib positions (consistency only)
ct="OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR"
pt={}
for i,c in enumerate("EASTNORTHEAST"):pt[21+i]=c
for i,c in enumerate("BERLINCLOCK"):pt[63+i]=c
K="KRYPTOSABCDEFGHIJLMNQUVWXZ"
alphas={"AZ":{chr(65+i):i for i in range(26)},"KRY":{c:i for i,c in enumerate(K)}}
res=[]
for an,al in alphas.items():
  for mode in ("vig","beau","var"):
    for a in range(26):
      for m in range(1,27):
        slots={}
        ok=True
        for i,p in pt.items():
            c=al[ct[i]];q=al[p]
            k={"vig":c-q,"beau":c+q,"var":q-c}[mode]
            r=(k-a*i)%26
            if slots.setdefault(i%m,r)!=r: ok=False;break
        if ok and m<=13: res.append((an,mode,a,m))
print(len(res)); print(res[:40])
