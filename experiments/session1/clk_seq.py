import numpy as np, time, math, pickle
from fractions import Fraction
from clk_core import *
import mpmath
mpmath.mp.dps=6000
def digs(x,n=5000):
    s=mpmath.nstr(x,n+10,strip_zeros=False).replace('.','').replace('-','')
    s=s.lstrip('0') if s.startswith('0') and False else s
    return [int(ch) for ch in s if ch.isdigit()][:n]
S={}
S['pi']=digs(mpmath.pi);S['e']=digs(mpmath.e);S['sqrt2']=digs(mpmath.sqrt(2));S['sqrt3']=digs(mpmath.sqrt(3))
S['sqrt5']=digs(mpmath.sqrt(5));S['phi']=digs((1+mpmath.sqrt(5))/2);S['ln2']=digs(mpmath.log(2));S['sqrt7']=digs(mpmath.sqrt(7))
# integer sequences (kept raw then mod 26 and mod 10)
def primes(n):
    sv=bytearray([1])*(n+1);sv[0:2]=b'\0\0'
    for i in range(2,int(n**.5)+1):
        if sv[i]:sv[i*i::i]=bytearray(len(sv[i*i::i]))
    return [i for i in range(n+1) if sv[i]]
L=6000
P=primes(80000)[:L]
S['primes']=P; S['primes_gap']=[P[i+1]-P[i] for i in range(L-1)]
f=[0,1]
for i in range(L):f.append(f[-1]+f[-2])
S['fib_mod26']=[x%26 for x in f[:L]]; S['fib_mod10']=[x%10 for x in f[:L]]
S['squares']=[i*i for i in range(L)];S['cubes']=[i**3 for i in range(L)];S['tri']=[i*(i+1)//2 for i in range(L)]
S['pow2']=[pow(2,i,26) for i in range(L)];S['pow3']=[pow(3,i,26) for i in range(L)]
S['fact']=[math.factorial(i)%26 for i in range(L)]
S['lucas']=[]
a,b=2,1
for i in range(L):S['lucas'].append(a);a,b=b,(a+b)
S['lucas']=[x%26 for x in S['lucas']]
S['catalan']=[(math.comb(2*i,i)//(i+1))%26 for i in range(300)]
S['collatz1989']=[]
x=1989
for i in range(L):
    S['collatz1989'].append(x);x=x//2 if x%2==0 else 3*x+1
    if x==1:x=1989
# themed digit strings (tiled)
themes={'d1':'9111989','d2':'1191989','d3':'11989','d4':'19891109','d5':'09111989','d6':'1986','d7':'1990','d8':'198919901986','d9':'3857065','d10':'38570650077084400','d11':'385706577844','d12':'3857651774844','d13':'19861989','d14':'19891990','d15':'1986198919','d16':'11091989','d17':'9111986','d18':'19110989','d19':'1989','d20':'1961','d21':'113989','d22':'3857','d23':'7784','d24':'6.5'.replace('.',''),'d25':'38577784465','d26':'975','d27':'19970','d28':'4.1.9.8.9'.replace('.','')}
for k,v in themes.items(): S[k]=[int(ch) for ch in v]*(4000//len(v)+2)
# ordinal letter strings
for w in ['EGYPT','BERLIN','WELTZEITUHR','ALEXANDERPLATZ','KRYPTOS','SANBORN','BERLINCLOCK','EASTNORTHEAST','NORTHEAST','SCHEIDT','PALIMPSEST','ABSCISSA','MENGENLEHREUHR','WORLDCLOCK','UHR','TIME','WALL','BERLINWALL','CAIRO','NEFERTITI','CAIROEGYPT','LANGLEY','CIA','UNIVERSALCLOCK']:
    S['w_'+w]=[ord(ch)-65 for ch in w]*(4000//len(w)+2)
# cumulative sums versions of digit sequences
for k in list(S):
    if k in ('pi','e','sqrt2','sqrt3','sqrt5','phi','ln2','sqrt7') or k.startswith('d'):
        c=np.cumsum(np.array(S[k][:4000]));S['cum_'+k]=list(map(int,c))
# digit pairs of pi etc as two-digit numbers
for k in ('pi','e','sqrt2'):
    S['pair_'+k]=[S[k][2*i]*10+S[k][2*i+1] for i in range(2000)]
# differences / alternate
print(len(S),"base sequences",flush=True)
res=[];t0=time.time();ntr=0
strides=list(range(1,41))+[-s for s in range(1,41)]
posarr=np.array(POS)
for name,seq in S.items():
    seq=np.array(seq,dtype=np.int64)
    rng_small=(seq.min()>=0 and seq.max()<=11) if seq.max()<10**6 else False
    for mod in (26,):
        sm=seq%26
        for stv in strides:
            for p0 in (0,1):
                span=abs(stv)*(posarr.max()+p0)+1
                n=len(sm)-span
                if n<=0: continue
                offs=np.arange(0,n)
                if stv>0: ix=offs[:,None]+stv*(posarr[None,:]+p0)
                else: ix=offs[:,None]+span-1+stv*(posarr[None,:]+p0)
                G=sm[ix]
                Graw=seq[ix]
                for blk,pp in (("full",POS),("B1",B1),("B2",B2)):
                    cols=[POS.index(q) for q in pp]
                    use=Graw if rng_small else G
                    r=all_tests(use[:,cols],pp,small=rng_small)
                    ntr+=len(offs)
                    for k,v in r.items():
                        res.append((name,stv,p0,blk,k,len(v),v[:3]))
    if True: print(name,"trials",ntr,"hits",len(res),round(time.time()-t0),flush=True)
pickle.dump(res,open("clk_seq_hits.pkl","wb"))
print("TOTAL series tested (x3 blocks counted separately)",ntr)
for x in res:
    if x[3]=="full": print("FULL",x)
