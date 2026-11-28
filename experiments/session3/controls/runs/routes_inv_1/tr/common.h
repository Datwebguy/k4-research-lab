#include <stdio.h>
#include <string.h>
#include <stdlib.h>
static const char*C="IVYTZEHRPRQVLNVPZRPLVHLPSPMHKKZPJJESYYBZDERWKPXYEUEZRYNFJNDQJDVECBMDTEFYHTLQEICCDFZCEQFCJEAHVKFKY";
#define N 97
static int cpos[24];static char cp[24];
static char AL[8][27];static int INV[8][26];static int NA=0;
static long nmono=0,nper=0,ntested=0;
static void initc(){int i=0;const char*a1="EASTNORTHEAST",*a2="BERLINCLOCK";
 for(int j=0;a1[j];j++){cpos[i]=21+j;cp[i++]=a1[j];}for(int j=0;a2[j];j++){cpos[i]=63+j;cp[i++]=a2[j];}
 const char*w[]={"","KRYPTOS","PALIMPSEST","ABSCISSA","BERLIN","CLOCK","EGYPT","SHADOW",0};
 for(int a=0;w[a];a++){char b[60];strcpy(b,w[a]);strcat(b,"ABCDEFGHIJKLMNOPQRSTUVWXYZ");int l=0;AL[NA][0]=0;
  for(int j=0;b[j];j++)if(!strchr(AL[NA],b[j])&&l<26){AL[NA][l++]=b[j];AL[NA][l]=0;}
  for(int j=0;j<26;j++)INV[NA][AL[NA][j]-'A']=j;NA++;}}
// src[p] = ciphertext index for plaintext position p (p<97). returns nothing; prints hits
static void test(const int*src,const char*tag){
 ntested++;
 int m1[26],m2[26];memset(m1,-1,sizeof m1);memset(m2,-1,sizeof m2);int ok=1;
 for(int i=0;i<24;i++){int c=C[src[cpos[i]]]-'A',q=cp[i]-'A';
  if(m1[c]<0)m1[c]=q;else if(m1[c]!=q){ok=0;break;}
  if(m2[q]<0)m2[q]=c;else if(m2[q]!=c){ok=0;break;}}
 if(ok){nmono++;char out[N+1];for(int p=0;p<N;p++){int c=C[src[p]]-'A';out[p]=m1[c]>=0?'a'+m1[c]:'?';}out[N]=0;
  printf("MONOHIT %s %s\n",tag,out);fflush(stdout);}
 for(int a=0;a<NA;a++)for(int m=0;m<3;m++)for(int model=0;model<2;model++){
  int ks[24],ki[24];
  for(int i=0;i<24;i++){int p=cpos[i];int c=INV[a][C[src[p]]-'A'],q=INV[a][cp[i]-'A'];
   int k=m==0?c-q:m==1?c+q:q-c;ks[i]=((k%26)+26)%26;ki[i]=model?src[p]:p;}
  for(int L=1;L<=12;L++){int key[12];for(int j=0;j<L;j++)key[j]=-1;int g=1;
   for(int i=0;i<24&&g;i++){int s=ki[i]%L;if(key[s]<0)key[s]=ks[i];else if(key[s]!=ks[i])g=0;}
   if(g){nper++;printf("PERHIT %s alph=%d mode=%d model=%d L=%d\n",tag,a,m,model,L);fflush(stdout);break;}}
 }
}
