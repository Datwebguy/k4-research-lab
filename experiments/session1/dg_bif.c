// SA over squares for Bifid(d=2,s=5/6) and Trifid(d=3,s=3): maximize crib matches, per period
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
const char *C="OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR";
int cp[24],cl[24],ncr=0;
int d,s,NS,P; int cipher[97]; int cellof[64]; int symat[64]; // cellof[sym]=cell ; symat[cell]=sym
static unsigned long long rs=88172645463325252ULL;
static inline unsigned rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (unsigned)(rs>>11);}
int sym_of_letter(int l){ if(NS==25){ if(l==9) l=8; return l>9? l-1:l;} return l; }
int coords[97][3];
int score_sq(){ // decrypt, count crib matches
  int pt[97]; int match=0;
  for(int st=0;st<97;st+=P){ int L=P; if(st+L>97)L=97-st;
    int seq[3*97]; int n=0;
    for(int i=0;i<L;i++){ int c=cellof[cipher[st+i]]; int cc[3]; int t=c; for(int k=d-1;k>=0;k--){cc[k]=t%s;t/=s;} for(int k=0;k<d;k++) seq[n++]=cc[k]; }
    for(int i=0;i<L;i++){ int cell=0; for(int k=0;k<d;k++) cell=cell*s+seq[k*L+i]; pt[st+i]=symat[cell]; }
  }
  for(int i=0;i<ncr;i++){ int l=sym_of_letter(cl[i]); if(pt[cp[i]]==l) match++; }
  return match;
}
int main(int argc,char**argv){
  d=atoi(argv[1]); s=atoi(argv[2]); NS=1; for(int k=0;k<d;k++)NS*=s; int iters=atoi(argv[3]); int restarts=atoi(argv[4]);
  rs^=atoi(argv[5]);
  const char*e="EASTNORTHEAST",*b="BERLINCLOCK";
  for(int i=0;i<13;i++){cp[ncr]=21+i;cl[ncr++]=e[i]-'A';} for(int i=0;i<11;i++){cp[ncr]=63+i;cl[ncr++]=b[i]-'A';}
  for(int i=0;i<97;i++) cipher[i]=sym_of_letter(C[i]-'A');
  int pmin=2; 
  for(P=pmin;P<=97;P++){
    int gbest=0; int bestsq[64];
    for(int r=0;r<restarts;r++){
      int perm[64]; for(int i=0;i<NS;i++)perm[i]=i; for(int i=NS-1;i>0;i--){int j=rnd()%(i+1);int t=perm[i];perm[i]=perm[j];perm[j]=t;}
      for(int i=0;i<NS;i++){symat[i]=perm[i];cellof[perm[i]]=i;}
      int cur=score_sq(); double T=1.0;
      for(int it=0;it<iters;it++){
        T=1.5*(1.0-(double)it/iters)+0.05;
        int a=rnd()%NS,bb=rnd()%NS; if(a==bb)continue;
        int sa=symat[a],sb=symat[bb]; symat[a]=sb;symat[bb]=sa;cellof[sb]=a;cellof[sa]=bb;
        int ns=score_sq();
        if(ns>=cur|| (double)(rnd()%10000)/10000.0<exp((ns-cur)/T)){cur=ns;} else {symat[a]=sa;symat[bb]=sb;cellof[sa]=a;cellof[sb]=bb;}
        if(cur>gbest){gbest=cur;memcpy(bestsq,symat,sizeof(int)*NS);}
        if(cur==24)break;
      }
    }
    printf("d%d s%d P%d best %d/24",d,s,P,gbest);
    if(gbest>=22){printf(" sq:");for(int i=0;i<NS;i++)printf("%c",bestsq[i]<26?'A'+(NS==25?(bestsq[i]>=9?bestsq[i]+1:bestsq[i]):bestsq[i]):'0'+bestsq[i]%10);}
    printf("\n");fflush(stdout);
  }
}
