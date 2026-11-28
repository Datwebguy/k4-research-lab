C="OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR"
cr={}
for s,p in ((21,"EASTNORTHEAST"),(63,"BERLINCLOCK")):
    for i,ch in enumerate(p): cr[s+i]=ch
A="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
print("self-map positions:",[i for i in cr if C[i]==cr[i]])
for par in (0,1):
    pairs=[]
    for i in range(par,97-1,2):
        if i in cr and i+1 in cr: pairs.append((cr[i]+cr[i+1],C[i]+C[i+1]))
    print("parity",par,pairs)
    # playfair: doubled cipher pair; consistency
    d={}
    bad=0
    for p,c in pairs:
        if c[0]==c[1]: bad+=1
        if p in d and d[p]!=c: bad+=1
        d[p]=c
    print(" violations",bad)
print("cipher doubles at:",[i for i in range(96) if C[i]==C[i+1]])
# keystreams
for nm,f in (("vig",lambda c,p:(c-p)%26),("beau",lambda c,p:(c+p)%26),("var",lambda c,p:(p-c)%26)):
    for s,p in ((21,"EASTNORTHEAST"),(63,"BERLINCLOCK")):
        print(nm,s,"".join(A[f(A.index(C[s+i]),A.index(ch))] for i,ch in enumerate(p)),[f(A.index(C[s+i]),A.index(ch)) for i,ch in enumerate(p)])
