# Parity pruning of lagged-Fibonacci key families (even base or base 26; parity of an integer key digit follows k_n = k_{n-a}+k_{n-b} mod 2 for +,-,rev-).
# Invariant (log_researcher.md): for each plaintext letter repeated in the cribs, (cipher AZ index + 0-based position) mod 2 is constant.
# For a C=AZ cipher (any P alphabet, any of Vig/Beau/Var) this means: k_i + i mod 2 equal for all crib positions with the same plaintext letter.
# GF(2) test: is there ANY initial parity state (b bits, primer at pos 0) for recurrence lags (a,b) meeting all those equalities?
C="OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR"
cr={}
for s,p in ((21,"EASTNORTHEAST"),(63,"BERLINCLOCK")):
    for i,ch in enumerate(p): cr[s+i]=ch
# check invariant on data itself
grp={}
for i,ch in cr.items(): grp.setdefault(ch,[]).append(i)
ok=all(len({(ord(C[i])-65+i)%2 for i in v})==1 for v in grp.values()); print("invariant holds on cribs (std AZ cipher index):",ok)
eqs=[(i,j) for v in grp.values() for i,j in zip(v,v[1:])]
print("independent equalities:",len(eqs))
def lin(a,b):
    # represent k_n as bitmask over state bits 0..b-1 (primer at positions 0..b-1)
    k=[1<<i for i in range(b)]
    for n in range(b,74): k.append(k[n-a]^k[n-b])
    return k
def solvable(a,b):
    k=lin(a,b); rows=[]
    for i,j in eqs: rows.append((k[i]^k[j], (i+j)&1))
    # gaussian elimination over GF(2): rows as (mask,rhs)
    basis={}
    for m,r in rows:
        while m:
            h=m.bit_length()-1
            if h in basis: bm,br=basis[h]; m^=bm; r^=br
            else: basis[h]=(m,r); break
        else:
            if r: return False
    return True
res={}
for b in range(2,41):
    dead=[a for a in range(1,b) if not solvable(a,b)]
    res[b]=(b-1,len(dead),dead)
    print("max lag b=%2d: lag pairs (a,b) %2d, eliminated by parity %2d %s"%(b,b-1,len(dead),dead if len(dead)<12 else ""))
