exec(open('dg_seq.py').read().split("# sequences")[0])
out=[]
for an,al in alphs.items():
  for md in modes:
    k=ks(al,md)
    for p in range(2,49):
      for a in range(26):
        for b in range(26):
          cls={}
          bad=0
          for i in pos:
            v=(k[i]-a*(i//p)-b*i)%26
            r=i%p
            if r in cls and cls[r]!=v: bad+=1
            cls.setdefault(r,v)
          # number of residue classes with >=2 constraints (non-trivial)
          out.append((bad,p,an,md,a,b))
out.sort()
# nontrivial: count constraints = 24 - distinct classes
print([o for o in out if o[0]==0 and o[1]<=13][:20])
print("zero-bad count p<=13:",sum(1 for o in out if o[0]==0 and o[1]<=13), "total",len(out))
print(out[:5])
