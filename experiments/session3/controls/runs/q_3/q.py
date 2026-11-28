import sys
C="HSCJKILIPDJRDFEEVUUINPMOOEJFBXPMOOLZMPENWCJFMCIAWKYLNXEJRRSYXNDNIAIKJNYJHOLDFWBVOFIIBUENGMDQRUXWU"
cr=[]
for s,p in ((21,"EASTNORTHEAST"),(63,"BERLINCLOCK")):
    for i,ch in enumerate(p): cr.append((s+i,ch))
def keyed(w):
    a=""
    for ch in w.upper()+"ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        if ch.isalpha() and ch not in a:a+=ch
    return a
W=[l.strip() for l in open(sys.argv[1]) if len(l.strip())>=3]+["KRYPTOS","PALIMPSEST","ABSCISSA","BERLINCLOCK","SANBORN","SCHEIDT","WELTZEITUHR","TUTANKHAMUN"]
PLAIN="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
alph=[keyed(w) for w in W]
hits=0
def test(PA,CA,tag):
  global hits
  Ip={c:i for i,c in enumerate(PA)}; Ic={c:i for i,c in enumerate(CA)}
  ks=[(i,(Ic[C[i]]-Ip[p])%26) for i,p in cr]   # Quagmire shift
  for L in range(1,13):
    d={}
    ok=True
    for i,k in ks:
      if d.setdefault(i%L,k)!=k: ok=False;break
    if ok:
      hits+=1; print(tag,L); return
for a,w in zip(alph,W):
  test(a,PLAIN,("Q1",w)); test(PLAIN,a,("Q2",w)); test(a,a,("Q3",w))
  test(a,alph[-8],("Q4-KRYPTOS",w)); test(alph[-8],a,("Q4r-KRYPTOS",w))
print("words",len(W),"hits",hits)
