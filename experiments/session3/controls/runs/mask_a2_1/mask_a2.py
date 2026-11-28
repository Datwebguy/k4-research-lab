# (a) independent crib shifts -6..6, families Vig/Beau/Var, periods 1..20, alphabets AZ + keyed
import itertools
from kdata import *
C="HSBINEELQARVADFHASUVCCMXZAKWRLDPDOOXLZLVDWASIMXZUIIEORIONWDLYFKVSZOUACMFWBDXLGFNCLJKYWWUQEDRSERTE"
AZ="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
def keyed(w):
    a=""
    for ch in w+AZ:
        if ch not in a:a+=ch
    return a
words=[l.strip().upper() for l in open("words.txt") if l.strip().isalpha()]
extra=["KRYPTOS","PALIMPSEST","ABSCISSA","BERLIN","CLOCK","SANBORN","SHADOW","LUCID","EGYPT","ENIGMA","COMPASS","LODESTONE","WELTZEITUHR","SCHEIDT","LANGLEY","CIA","MASKING","MASK"]
alph=[AZ]+[keyed(w) for w in extra]
def test(A,S1,S2,mode,L):
    # conflicts count over keystream residue classes
    idx={ch:i for i,ch in enumerate(A)}
    by={}
    for (s,p,sh) in ((21,"EASTNORTHEAST",S1),(63,"BERLINCLOCK",S2)):
        for i,ch in enumerate(p):
            pos=s+i+sh   # ciphertext position holding this plaintext letter
            if not 0<=pos<97: return 99
            c=idx[C[pos]];q=idx[ch]
            k={"vig":c-q,"beau":c+q,"var":q-c}[mode]%26
            # key index based on PLAINTEXT position (nulls removed => position in plaintext) vs cipher position; use cipher pos
            by.setdefault((pos-sh)%L,[]).append(k)
    return sum(len(v)-max(v.count(x) for x in set(v)) for v in by.values())
n=0;hits=[]
for ai,A in enumerate(alph):
  for mode in("vig","beau","var"):
    for L in range(1,21):
      for S1 in range(-6,7):
        for S2 in range(-6,7):
          n+=1
          b=test(A,S1,S2,mode,L)
          if b==0 and L<=13: hits.append((L,ai,mode,S1,S2))
print("tested",n,"configs; conflict-free with L<=13:",len(hits))
for h in sorted(hits)[:40]:print(h)
