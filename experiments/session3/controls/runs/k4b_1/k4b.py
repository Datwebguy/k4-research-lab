import itertools
C="AZQKPPVFUKMQNOGOIKKQZZIYKIZFBVMTMSSACHKKLDRNEWJEKQTGHHKLHKLAQDKZYASVEBFILJEZMZYXLBSUPENFLYEMBSKJY"
cr={}
for s,p in ((21,"EASTNORTHEAST"),(63,"BERLINCLOCK")):
    for i,ch in enumerate(p): cr[s+i]=ch
def keyed(w):
    a="";
    for ch in w+"ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        if ch not in a:a+=ch
    return a
words=["","KRYPTOS","PALIMPSEST","ABSCISSA","BERLIN","CLOCK","SANBORN","SHADOW","LUCID","MEMORY","VIRTUALLY","INVISIBLE","DIGETAL","INTERPRETATION","LANGLEY","CIA","EGYPT","TUTANKHAMUN","COMPASS","LODESTONE","ENIGMA","IQLUSION","UNDERGRUUND","DESPARATLY","SLOWLY","WALL","HOROLOGE","KOMPASS"]
res=[]
for w in words:
  A=keyed(w)
  for mode in("vig","beau","var"):
    ks={}
    for i,p in cr.items():
      c=A.index(C[i]);q=A.index(p)
      ks[i]={"vig":c-q,"beau":c+q,"var":q-c}[mode]%26
    for L in range(1,40):
      by={}
      ok=0;tot=0
      for i,k in ks.items():
        by.setdefault(i%L,[]).append(k)
      bad=sum(len(v)-max(v.count(x) for x in set(v)) for v in by.values())
      res.append((bad,L,w,mode))
res.sort()
print(res[:15])
# L>=24 trivially fine; list conflict-free with L<=20
print([r for r in res if r[0]==0 and r[1]<=20][:20])
