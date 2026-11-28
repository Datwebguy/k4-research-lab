#include "common.h"
// single columnar all orders width 2..W1, both directions; and double columnar widths <=D
static int perm[16],used[16];
static void mapping(int w,int*pm,int dir,int*out){ // out[p]=src
 int s[N],si[N];int ci=0;for(int k=0;k<w;k++){int col=pm[k];for(int r=0;r*w+col<N;r++){int p=r*w+col;s[p]=ci;si[ci]=p;ci++;}}
 memcpy(out,dir?si:s,sizeof s);}
static int MAXW;
static void rec(int w,int d){if(d==w){int src[N];char t[64];for(int dir=0;dir<2;dir++){mapping(w,perm,dir,src);sprintf(t,"col w=%d dir=%d",w,dir);test(src,t);}return;}
 for(int i=0;i<w;i++)if(!used[i]){used[i]=1;perm[d]=i;rec(w,d+1);used[i]=0;}}
// double
static int p1[8],p2[8];
int main(int argc,char**argv){initc();MAXW=atoi(argv[1]);int D=atoi(argv[2]);
 for(int w=2;w<=MAXW;w++){rec(w,0);printf("single w=%d done tested=%ld mono=%ld per=%ld\n",w,ntested,nmono,nper);fflush(stdout);}
 // double columnar: widths w1,w2<=D, all orders
 for(int w1=2;w1<=D;w1++)for(int w2=w1;w2<=D;w2++){
  // enumerate perms via next_permutation-ish: use index lists
  int a[8],b[8];int fa=1;for(int i=2;i<=w1;i++)fa*=i;int fb=1;for(int i=2;i<=w2;i++)fb*=i;
  for(int ia=0;ia<fa;ia++){ // decode perm
   int pool[8];for(int i=0;i<w1;i++)pool[i]=i;int x=ia;for(int i=0;i<w1;i++){int f=1;for(int j=2;j<=w1-1-i;j++)f*=j;int k=x/f;x%=f;a[i]=pool[k];for(int j=k;j<w1-1-i;j++)pool[j]=pool[j+1];}
   int sa[N],sai[N];mapping(w1,a,0,sa);
   for(int ib=0;ib<fb;ib++){int pool2[8];for(int i=0;i<w2;i++)pool2[i]=i;int y=ib;for(int i=0;i<w2;i++){int f=1;for(int j=2;j<=w2-1-i;j++)f*=j;int k=y/f;y%=f;b[i]=pool2[k];for(int j=k;j<w2-1-i;j++)pool2[j]=pool2[j+1];}
    int sb[N],src[N];char t[80];
    for(int d1=0;d1<2;d1++)for(int d2=0;d2<2;d2++){int s1[N],s2[N];mapping(w1,a,d1,s1);mapping(w2,b,d2,s2);
     for(int p=0;p<N;p++)src[p]=s1[s2[p]];sprintf(t,"dbl w1=%d w2=%d ia=%d ib=%d d=%d%d",w1,w2,ia,ib,d1,d2);test(src,t);
     for(int p=0;p<N;p++)src[p]=s2[s1[p]]; // other order
     sprintf(t,"dblB w1=%d w2=%d ia=%d ib=%d d=%d%d",w1,w2,ia,ib,d1,d2);test(src,t);}
   }}
  printf("dbl %d %d done tested=%ld mono=%ld per=%ld\n",w1,w2,ntested,nmono,nper);fflush(stdout);}
 printf("DONE\n");}
