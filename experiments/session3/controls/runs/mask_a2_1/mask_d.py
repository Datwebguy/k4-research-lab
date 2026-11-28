import io,contextlib,itertools
from kdata import *
C="HSBINEELQARVADFHASUVCCMXZAKWRLDPDOOXLZLVDWASIMXZUIIEORIONWDLYFKVSZOUACMFWBDXLGFNCLJKYWWUQEDRSERTE"
AZ="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
KA="KRYPTOSABCDEFGHIJLMNQUVWXZ"
cr=[(21+i,ch) for i,ch in enumerate("EASTNORTHEAST")]+[(63+i,ch) for i,ch in enumerate("BERLINCLOCK")]
texts={"K1C":K1C,"K2C":K2C,"K3C":K3C,"K1P":K1P,"K2P":K2P,"K3P":K3P,"K123C":K1C+K2C+K3C,"K123P":K1P+K2P+K3P,"KALL":K1C+K1P+K2C+K2P+K3C+K3P}
for k in list(texts): texts[k+"_r"]=texts[k][::-1]
tot=0;best=[]
for name,T in texts.items():
  for PA,CA,KK in itertools.product((AZ,KA),repeat=3):
    for mode in("vig","beau","var"):
      for sh in range(-6,7):   # uniform crib-offset shift of plaintext vs ciphertext positions for 2nd crib only: also first
        kd=[]
        for pos,ch in cr:
            c=CA.index(C[pos]);q=PA.index(ch)
            kd.append({"vig":c-q,"beau":c+q,"var":q-c}[mode]%26)
        for off in range(-100,len(T)):
            m=0
            for j,(pos,ch) in enumerate(cr):
                t=off+pos+(sh if pos>50 else 0)
                if 0<=t<len(T) and KK.index(T[t])==kd[j]:m+=1
            tot+=1
            if m>=9:best.append((m,name,"AZ" if PA==AZ else "KA","AZ" if CA==AZ else "KA","AZ" if KK==AZ else "KA",mode,sh,off))
print("tested",tot,"(text,alph-triple,mode,shift,offset) configs")
print(sorted(best,reverse=True)[:15])
