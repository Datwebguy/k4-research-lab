import itertools
exec(open('dg_seq.py').read().split("# sequences")[0])
res=[]
for an,al in alphs.items():
  idx={c:i for i,c in enumerate(al)}
  for md in modes:
    k=ks(al,md)
    cn=[idx[c] for c in C]
    # lag relation to ciphertext / plaintext(known only in cribs): k[i]=s*X[i-L]+c
    for L in range(1,97):
      for src in ("C","P"):
        for sgn in (1,-1):
          cnt={}
          tot=0
          for i in pos:
            j=i-L
            if j<0: continue
            if src=="C": x=cn[j]
            else:
              if j not in cr: continue
              x=idx[cr[j]]
            c=(k[i]-sgn*x)%26; cnt[c]=cnt.get(c,0)+1; tot+=1
          if cnt:
            m=max(cnt.values()); res.append((m,tot,an,md,L,src,sgn))
    # recurrence k[i]=a k[i-1]+b k[i-2]+c within blocks (both blocks same coefficients)
    for a,b,c in itertools.product(range(26),repeat=3):
      m=0;t=0
      for i in pos:
        if i-1 in k and i-2 in k:
          t+=1
          if (a*k[i-1]+b*k[i-2]+c)%26==k[i]: m+=1
      if m>=t-1: res.append((m,t,an,md,"lfsr2",a,b,c))
    for a,b,c,d in itertools.product(range(26),repeat=4):
      m=0;t=0
      for i in pos:
        if i-1 in k and i-2 in k and i-3 in k:
          t+=1
          if (a*k[i-1]+b*k[i-2]+c*k[i-3]+d)%26==k[i]: m+=1
      if m>=t-1: res.append((m,t,an,md,"lfsr3",a,b,c,d))
res.sort(key=lambda r:(-(r[0]/max(r[1],1)),-r[1]))
res2=[r for r in res if (isinstance(r[4],int) and r[1]>=8) or isinstance(r[4],str)]
res2.sort(key=lambda r:-r[0]/r[1])
for r in res2[:12]: print(r)
print("n",len(res))
