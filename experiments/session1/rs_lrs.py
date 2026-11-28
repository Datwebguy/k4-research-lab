# researcher test: does the crib-derived keystream (2 contiguous blocks, 13 and 11 symbols) obey ONE linear recurrence
# k_n = sum_{j=1..L} a_j k_{n-j} + c (mod 26), same coefficients in both blocks? Solved via GF(2) x GF(13) elimination.
ct="OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR"
pt={}
for i,c in enumerate("EASTNORTHEAST"):pt[21+i]=c
for i,c in enumerate("BERLINCLOCK"):pt[63+i]=c
K="KRYPTOSABCDEFGHIJLMNQUVWXZ"
alphas={"AZ":{chr(65+i):i for i in range(26)},"KRY":{c:i for i,c in enumerate(K)}}
def solvable(rows,p):
    # rows: list of (coeffs list, rhs) over GF(p); return True if consistent
    M=[[x%p for x in r]+[b%p] for r,b in rows]
    n=len(M[0])-1; r=0
    for c in range(n):
        piv=None
        for i in range(r,len(M)):
            if M[i][c]%p: piv=i;break
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]
        inv=pow(M[r][c],-1,p)
        M[r]=[x*inv%p for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]:
                f=M[i][c]; M[i]=[(x-f*y)%p for x,y in zip(M[i],M[r])]
        r+=1
    for i in range(r,len(M)):
        if M[i][n]%p: return False
    return True
hits=[]
blocks=[list(range(21,34)),list(range(63,74))]
for an,al in alphas.items():
  for mode in ("vig","beau","var"):
    k={}
    for i,p in pt.items():
        c=al[ct[i]];q=al[p]
        k[i]={"vig":c-q,"beau":c+q,"var":q-c}[mode]%26
    for L in range(1,7):
      for sign in (1,):
        rows=[]
        for b in blocks:
            for n in range(L,len(b)):
                rows.append(([k[b[n-j]] for j in range(1,L+1)]+[1], k[b[n]]))
        if solvable(rows,2) and solvable(rows,13): hits.append((an,mode,L))
print(hits)
