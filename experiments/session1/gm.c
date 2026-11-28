// Generalised Gromark crib-consistency pruner. usage: gm base L mode alph start [maxprint] [parity]
// mode 0: P and C alphabets both free; 1: cipher alphabet fixed (alph) P free; 2: plain alphabet fixed, C free
// start 0: key stream begins with primer at ciphertext pos 0; 1: begins at first generated digit (index L)
// parity: 1 => also require crib parity invariant (k_i+i parity depends only on plaintext letter) [meaningful for mode 1 AZ]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
static const char *C="OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR";
static const char *E1="EASTNORTHEAST", *E2="BERLINCLOCK";
int pos[24],pp[24],px[24],pc[24]; // pc: cipher letter index in fixed alphabet (mode1); pp for mode2 uses fixed idx
int al[26],alinv[26];
int np; int pairA[400],pairB[400],pairT[400]; // T: 1 equal-required, 2 differ-required
int npairW1; // pairs entirely inside window1 come first
int ntree; int tfrom[60],tto[60],tedge[60],tsgn[60]; int nnon; int nonE[60];
int comp[52]; int nroot; int root[52];
int main(int argc,char**argv){
  int b=atoi(argv[1]),L=atoi(argv[2]),mode=atoi(argv[3]),alph=atoi(argv[4]),start=atoi(argv[5]);
  int maxprint=argc>6?atoi(argv[6]):20; int parity=argc>7?atoi(argv[7]):0;
  const char*A="ABCDEFGHIJKLMNOPQRSTUVWXYZ"; char kr[27]; {int n=0;const char*w="KRYPTOS";for(int i=0;w[i];i++)kr[n++]=w[i];for(int i=0;i<26;i++){if(!strchr(w,A[i]))kr[n++]=A[i];}kr[26]=0;}
  const char*S=alph?kr:A; for(int i=0;i<26;i++){al[S[i]-'A']=i;}
  for(int i=0;i<13;i++){pos[i]=21+i;pp[i]=E1[i]-'A';}
  for(int i=0;i<11;i++){pos[13+i]=63+i;pp[13+i]=E2[i]-'A';}
  for(int i=0;i<24;i++){px[i]=C[pos[i]]-'A';}
  np=0; int w1=0;
  for(int pass=0;pass<2;pass++)for(int i=0;i<24;i++)for(int j=i+1;j<24;j++){
    int inw1=(j<13); if((pass==0)!=inw1) continue;
    int sp=pp[i]==pp[j], sx=px[i]==px[j];
    if(sp&&sx){pairA[np]=i;pairB[np]=j;pairT[np]=1;np++;}
    else if(sp||sx){pairA[np]=i;pairB[np]=j;pairT[np]=2;np++;}
    if(pass==0)w1=np;
  }
  npairW1=w1;
  // forest for mode 0
  { int vis[52]={0}; int used[24]={0}; ntree=0; nroot=0;
    for(int s=0;s<52;s++){ // only nodes present
      int present=0; for(int e=0;e<24;e++) if(pp[e]==s||px[e]+26==s) present=1;
      if(!present||vis[s])continue; vis[s]=1; comp[s]=nroot; root[nroot++]=s;
      int q[52],qh=0,qt=0;q[qt++]=s;
      while(qh<qt){int u=q[qh++];
        for(int e=0;e<24;e++){ if(used[e])continue; int P=pp[e],X=px[e]+26;
          if(u==P&&!vis[X]){vis[X]=1;comp[X]=comp[s];used[e]=1;tfrom[ntree]=P;tto[ntree]=X;tedge[ntree]=e;tsgn[ntree]=1;ntree++;q[qt++]=X;}
          else if(u==X&&!vis[P]){vis[P]=1;comp[P]=comp[s];used[e]=1;tfrom[ntree]=X;tto[ntree]=P;tedge[ntree]=e;tsgn[ntree]=-1;ntree++;q[qt++]=P;}
        }}
    }
    nnon=0; for(int e=0;e<24;e++) if(!used[e]) nonE[nnon++]=e; }
  // rules
  int nrules=0; int ri[200],rj[200],rt[200];
  for(int i=1;i<=L;i++)for(int j=i+1;j<=L;j++)for(int t=0;t<3;t++){ri[nrules]=i;rj[nrules]=j;rt[nrules]=t;nrules++;}
  long long total=1; for(int i=0;i<L;i++) total*=b;
  int need=74+(start?L:0);
  long long grand=0; 
  for(int r=0;r<nrules;r++){
    long long cnt=0,cntpar=0; int printed=0;
    #pragma omp parallel for schedule(static,4096) reduction(+:cnt,cntpar)
    for(long long idx=0;idx<total;idx++){
      int k[200]; long long x=idx; for(int i=0;i<L;i++){k[i]=x%b;x/=b;}
      int n; int ii=ri[r],jj=rj[r],tt=rt[r];
      for(n=L;n<need;n++){int a=k[n-ii],c=k[n-jj]; int v= tt==0? a+c : tt==1? a-c : c-a; v%=b; if(v<0)v+=b; k[n]=v;}
      int off=start?L:0; int kk[24]; for(int e=0;e<24;e++)kk[e]=k[pos[e]+off];
      int ok=1;
      if(mode==0){
        for(int q=0;q<np&&ok;q++){int a=kk[pairA[q]],c=kk[pairB[q]]; if(pairT[q]==1){if(a!=c)ok=0;} else if(a==c)ok=0;}
        if(!ok)continue;
        int pot[52]; for(int c=0;c<nroot;c++)pot[root[c]]=0;
        for(int t=0;t<ntree;t++){int e=tedge[t]; pot[tto[t]]=((pot[tfrom[t]]+tsgn[t]*kk[e])%26+26)%26;}
        for(int t=0;t<nnon;t++){int e=nonE[t]; if(((pot[px[e]+26]-pot[pp[e]]-kk[e])%26+26)%26){ok=0;break;}}
        if(!ok)continue;
        // injectivity within component
        for(int u=0;u<52&&ok;u++){ if(u>=26&&0)break; }
        {int seen[52][26]; memset(seen,0,sizeof seen); // seen[comp*... ] heavy; use per-node scan
         for(int u=0;u<52&&ok;u++){int pu=(u<26)?0:0; (void)pu;}
        }
        for(int u=0;u<52&&ok;u++)for(int v=u+1;v<52&&ok;v++){
          if(((u<26)==(v<26)) && comp[u]==comp[v] && pot[u]==pot[v]){
            int pu=0,pv=0; for(int e=0;e<24;e++){int P=pp[e],X=px[e]+26; if(P==u||X==u)pu=1; if(P==v||X==v)pv=1;}
            if(pu&&pv)ok=0; }
        }
      } else {
        int val[26],inv[26]; for(int i=0;i<26;i++){val[i]=-1;inv[i]=-1;}
        for(int e=0;e<24&&ok;e++){
          int key_letter, v;
          if(mode==1){ key_letter=pp[e]; v=((al[px[e]]-kk[e])%26+26)%26; }
          else { key_letter=px[e]; v=(al[pp[e]]+kk[e])%26; }
          if(val[key_letter]==-1){ if(inv[v]!=-1)ok=0; else {val[key_letter]=v;inv[v]=key_letter;} }
          else if(val[key_letter]!=v)ok=0;
        }
      }
      if(!ok)continue;
      int par=1;
      for(int i=0;i<24&&par;i++)for(int j=i+1;j<24;j++) if(pp[i]==pp[j] && (((kk[i]+pos[i])^(kk[j]+pos[j]))&1)){par=0;break;}
      if(parity&&!par)continue;
      cnt++; cntpar+=par;
      #pragma omp critical
      { if(printed<maxprint){ printf("  r(%d,%d,t%d) primer:",ii,jj,tt); for(int i=0;i<L;i++)printf("%d%s",k[i],b>10?",":""); printf("\n"); printed++; } }
    }
    printf("base %d L %d mode %d alph %d start %d rule lag(%d,%d) type %d : survivors %lld (parity-ok %lld) of %lld\n",b,L,mode,alph,start,ri[r],rj[r],rt[r],cnt,cntpar,total);
    grand+=cnt;
  }
  printf("TOTAL base %d L %d mode %d alph %d start %d parity %d: rules %d trials %lld survivors %lld\n",b,L,mode,alph,start,parity,nrules,total*nrules,grand);
  return 0;
}
