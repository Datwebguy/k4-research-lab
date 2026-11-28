import numpy as np
from clk_core import *
off=list(range(-11,13))
S={'wc_west_east':off,'wc_east_west':off[::-1],'wc_from_berlin':off[12:]+off[:12],'wc_from_berlin_rev':(off[12:]+off[:12])[::-1],
   'wc_abs':[abs(x) for x in off],'wc_mod24':[x%24 for x in off],
   'wc_pairs_ofs_utc_berlin':[(x-1) for x in off]}
posarr=np.array(POS);n=0;hits=[]
for nm,s in S.items():
    seq=np.array(s*400)%26
    for stv in list(range(1,41))+[-x for x in range(1,41)]:
        for p0 in (0,1):
            span=abs(stv)*(posarr.max()+p0)+1
            offs=np.arange(0,min(len(seq)-span,2000))
            ix=offs[:,None]+(stv*(posarr[None,:]+p0) if stv>0 else span-1+stv*(posarr[None,:]+p0))
            G=seq[ix]
            for blk,pp in (("full",POS),("B1",B1),("B2",B2)):
                cols=[POS.index(q) for q in pp]
                r=all_tests(G[:,cols],pp,small=True); n+=len(offs)
                for k,v in r.items():
                    if blk=="full" or k[0]=="aff": hits.append((nm,stv,p0,blk,k,len(v)))
print("series",n,"strong hits",hits)
