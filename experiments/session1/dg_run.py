exec(open('dg_seq.py').read().split("# sequences")[0])
from score import K
srcs={"Kplain":K,"AZ":"ABCDEFGHIJKLMNOPQRSTUVWXYZ"*8,"KRYP":keyed("KRYPTOS")*8,
 "KRYPtab":"".join(keyed("KRYPTOS")[i:]+keyed("KRYPTOS")[:i] for i in range(26)),
 "CT":C, "CTrev":C[::-1],"Krev":K[::-1],"PTcribs":"EASTNORTHEASTBERLINCLOCK"}
best=[]
for an,al in alphs.items():
  idx={c:i for i,c in enumerate(al)}
  for md in modes:
    k=ks(al,md)
    for sn,s in srcs.items():
      sv=[idx[c] for c in s]
      for sg in (1,-1):
        for off in range(len(sv)-97):   # key[i]=sg*s[off+i]+c  (aligned to position, i.e. text is full-length key)
          cnt={}
          for i in pos:
            c=(k[i]-sg*sv[off+i])%26; cnt[c]=cnt.get(c,0)+1
          m=max(cnt.values())
          if m>=10: best.append((m,an,md,sn,sg,off))
        # per-block independent windows
        for blk,(s0,L) in enumerate(((21,13),(63,11))):
          for off in range(len(sv)-L):
            cnt={}
            for j in range(L):
              c=(k[s0+j]-sg*sv[off+j])%26; cnt[c]=cnt.get(c,0)+1
            m=max(cnt.values())
            if m>=L-1: best.append((m,L,"blk",blk,an,md,sn,sg,off))
best.sort(reverse=True)
print(len(best));print(best[:20])
