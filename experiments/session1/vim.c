// Vimark / keyword-primed lagged-Fibonacci keystream (base 26) vs the 24 K4 cribs.
// primer = letters of keyword W (A=0 or A=1), k[n]=k[n-i] (+|-|rev-) k[n-j] (1<=i<j<=L), optional ciphertext-fed variant
// k[n]=k[n-i] +- Cidx[n-j'] ; stream starts at primer[0] (s=0) or first generated (s=L). modes vig/beau/var; P,C alphabets in {AZ,KRY,Wkeyed}.
// usage: vim wordsfile minprint
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static const char *C0="OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR";
static const char *C;
static const char *E1="EASTNORTHEAST", *E2="BERLINCLOCK";
int pos[24],pch[24],cch[24];
static void mk(const char*w,char*out){int n=0;for(int i=0;w[i];i++)if(!memchr(out,w[i],n))out[n++]=w[i];for(int i=0;i<26;i++){char c='A'+i;if(!memchr(out,c,n))out[n++]=c;}out[26]=0;}
int main(int argc,char**argv){
  C=C0; int minprint=atoi(argv[2]); if(argc>3) C=argv[3]; FILE*f=fopen(argv[1],"r"); char w[64];
  for(int i=0;i<13;i++){pos[i]=21+i;pch[i]=E1[i]-'A';} for(int i=0;i<11;i++){pos[13+i]=63+i;pch[13+i]=E2[i]-'A';}
  for(int i=0;i<24;i++)cch[i]=C[pos[i]]-'A';
  long long trials=0,full=0; int best=0; long long hist[25]={0};
  while(fscanf(f,"%63s",w)==1){
    int L=strlen(w); char alp[3][27]; mk("",alp[0]); mk("KRYPTOS",alp[1]); mk(w,alp[2]);
    int idx[3][26],inv[3][26]; for(int a=0;a<3;a++)for(int i=0;i<26;i++){idx[a][alp[a][i]-'A']=i;}
    for(int ob=0;ob<2;ob++)for(int st=0;st<2;st++){
     for(int fed=0;fed<2;fed++){
      for(int i=1;i<=L;i++)for(int j=(fed?1:i+1);j<=(fed?12:L);j++)for(int t=0;t<3;t++){
        if(fed&&t==2)continue;
        int k[200]; for(int q=0;q<L;q++)k[q]=(w[q]-'A'+ob)%26;
        int need=74+(st?L:0); int off=st?L:0;
        for(int n=L;n<need;n++){ int a=k[n-i]; int c; 
          if(!fed){c=k[n-j];} else {int src=n-off-j; c = src>=0? C[src]-'A' : 0; }  // fed: ciphertext letter (AZ index) at stream-pos-j
          int v= t==0? a+c : t==1? a-c : c-a; v%=26; if(v<0)v+=26; k[n]=v; }
        // for fed variant stream index n corresponds to ciphertext pos n-off
        for(int pa=0;pa<3;pa++)for(int ca=0;ca<3;ca++)for(int md=0;md<3;md++){
          trials++; int m=0;
          for(int e=0;e<24;e++){int kk=k[pos[e]+off]; int pi=idx[pa][pch[e]]; int ci=idx[ca][cch[e]]; int ok;
            if(md==0) ok=((pi+kk)%26==ci); else if(md==1) ok=(((kk-pi)%26+26)%26==ci); else ok=(((pi-kk)%26+26)%26==ci);
            if(ok)m++; else if(e<5 && m<e-1) {m=-100;break;} }
          if(m<0)continue; hist[m]++;
          if(m>=minprint){printf("%d/24 word=%s A=%d start=%s fed=%d lags(%d,%d) type=%d P=%d C=%d mode=%d\n",m,w,ob,st?"gen":"primer",fed,i,j,t,pa,ca,md); }
          if(m==24)full++; if(m>best)best=m; }
      }}}
  }
  printf("TRIALS %lld  best %d  full %lld\n",trials,best,full); for(int i=0;i<=24;i++)if(hist[i])printf("hist %d: %lld\n",i,hist[i]);
}
