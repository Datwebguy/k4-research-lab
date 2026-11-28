"""Corrected ciphertext-autokey test (fixes session1/ak.py, which required i-L>=0 at ALL crib positions and so
silently rejected every primer length L>=22). Model: c_i = E_A(p_i, k_i), k_i = A.index(C[i-L]) for i>=L (primer
unknown for i<L). Only crib positions i>=L constrain. Reports, per (alphabet, mode, L), number of constraints and pass/fail.
Also run on a planted control (argv[1] = 'control')."""
import sys, random, json
AZ="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
C="OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR"
cr={}
for s,p in ((21,"EASTNORTHEAST"),(63,"BERLINCLOCK")):
    for i,ch in enumerate(p): cr[s+i]=ch
def keyed(w):
    a=""
    for ch in w+AZ:
        if ch not in a:a+=ch
    return a
words=["","KRYPTOS","PALIMPSEST","ABSCISSA","BERLIN","CLOCK","SANBORN","SHADOW","EGYPT","LANGLEY"]
def ks(mode,c,q): return {"vig":c-q,"beau":c+q,"var":q-c}[mode]%26
def enc(mode,A,p,k):
    I=A.index(p); return A[{"vig":I+k,"beau":k-I,"var":I-k}[mode]%26]
def search(C):
    hits=[]
    for w in words:
        A=keyed(w); I={ch:i for i,ch in enumerate(A)}
        for mode in ("vig","beau","var"):
            K={i:ks(mode,I[C[i]],I[p]) for i,p in cr.items()}
            for L in range(1,97):
                cons=[i for i in cr if i>=L]
                if len(cons)<6: continue   # too few constraints to mean anything
                if all(K[i]==I[C[i-L]] for i in cons): hits.append((w,mode,L,len(cons)))
    return hits
if len(sys.argv)>1 and sys.argv[1]=="control":
    rng=random.Random(7); res=[]
    words_txt="THEQUICKBROWNFOXJUMPSOVERTHELAZYDOGANDKEEPSRUNNINGTOWARDTHEHILLSWHEREOLDMENSITANDTALKABOUTTHEWEATHER"
    for (w,mode,L) in (("SHADOW","var",22),("LANGLEY","vig",40),("EGYPT","beau",59),("","vig",30),("KRYPTOS","beau",50)):
        A=keyed(w); Pt=list(words_txt[:97])
        for i,ch in cr.items(): Pt[i]=ch
        prim=[rng.randrange(26) for _ in range(L)]; Ct=[]
        for i in range(97):
            k=prim[i] if i<L else A.index(Ct[i-L]); Ct.append(enc(mode,A,Pt[i],k))
        h=search("".join(Ct)); ok=any(x[:3]==(w,mode,L) for x in h)
        res.append(dict(w=w,mode=mode,L=L,PASS=ok,nhits=len(h))); print(json.dumps(res[-1]))
    print("ALL PASS" if all(r["PASS"] for r in res) else "CONTROL FAILURE")
else:
    h=search(C); print("tested words",len(words),"x3 modes x L=1..96 (>=6 constraints)"); print("hits",h)
