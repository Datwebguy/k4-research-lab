import numpy as np, sys, time
from clk_core import *
t=np.arange(86400); h=t//3600; m=(t//60)%60; s=t%60
a=h//5; b=h%5; c=m//5; d=m%5; sec=(s%2==0).astype(int)
red=c//3
def mask(order):
    bits=[]
    # lamp layout: seconds, top hours(4), hours(4), top minutes(11), minutes(4)
    rows=[sec[:,None],(np.arange(4)[None,:]<a[:,None]).astype(int),(np.arange(4)[None,:]<b[:,None]).astype(int),(np.arange(11)[None,:]<c[:,None]).astype(int),(np.arange(4)[None,:]<d[:,None]).astype(int)]
    M=np.concatenate(rows,axis=1)
    if order=="rev": M=M[:,::-1]
    v=np.zeros(len(t),dtype=object)
    w=np.zeros(len(t),dtype=np.int64)
    for k in range(M.shape[1]): w=(w*2+M[:,k])%26
    return w
chan={"sec":sec,"a":a,"b":b,"c":c,"d":d,"a+b":a+b,"c+d":c+d,"tot":sec+a+b+c+d,"tot-sec":a+b+c+d,"red":red,
 "h":h,"m":m,"s":s,"hm":(h*60+m),"hms":t,"hhmm":h*100+m,"mask":mask("f"),"maskrev":mask("rev"),
 "aXb":a*5+b,"cXd":c*5+d,"a-b":a-b,"c-d":c-d,"rowsum_wt":a*1+b*2+c*3+d*4}
steps=[1,-1,5,-5,30,-30,60,-60,300,-300,3600,-3600]
tot=0; t0=time.time(); allhits=[]
T0=np.arange(86400)
for step in steps:
    for pos0 in (0,1):  # 0-based / 1-based position index
        idxm=(T0[:,None]+step*(np.array(POS)[None,:]+pos0))%86400
        for name,arr in chan.items():
            G=(arr[idxm])%26
            small= (arr.max()-arr.min())<=26
            for blk,pp in (("full",POS),("B1",B1),("B2",B2)):
                cols=[POS.index(q) for q in pp]
                Gs=G[:,cols]
                r=all_tests(Gs,pp,small=(small))
                tot+=1
                for k,v in r.items():
                    # filter: for single-block tests only report if strong (functional w/ many repeats handled by count)
                    allhits.append((step,pos0,name,blk,k,len(v),v[:3]))
    print("step",step,"done",round(time.time()-t0),"s hits so far",len(allhits),flush=True)
import pickle; pickle.dump(allhits,open("clk_meng_hits.pkl","wb"))
for x in allhits:
    if x[3]=="full": print("FULL",x)
print("block hits (count):",sum(1 for x in allhits if x[3]!='full'))
