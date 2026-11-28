import sys
from score import score
C="OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR"
p=sys.argv[1]
ok=len(p)==97 and p.isalpha() and p.isupper() and p[21:34]=="EASTNORTHEAST" and p[63:74]=="BERLINCLOCK"
print("format+cribs:",ok,"len",len(p),"score",round(score(p),3),"(English ~ -4..-4.5; need > -5.2)")
print("LETTER MULTISET same as ciphertext:",sorted(p)==sorted(C),"(true only for pure transposition)")
