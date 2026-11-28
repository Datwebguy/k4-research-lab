#include <stdio.h>
#include <string.h>
const char*C="VXRDKZVLIDEIHQWAPXHFNBFAVDYQKJVCVOZKVRDZJGIXJUNITLTPUCQELKPEZSNXYEUKRLXKVJCHBUUAMDXOPKPXORNPTESJX";
#define N 97
int cpos[24];char cp[24];
const char*words[]={"","KRYPTOS","PALIMPSEST","ABSCISSA","BERLIN","CLOCK","SANBORN","SHADOW","LUCID","MEMORY","LANGLEY","EGYPT","COMPASS","ENIGMA","WALL","NORTHEAST","URANIA","WELTZEITUHR","SCHEIDT","CARTER","HOWARDCARTER","TUTANKHAMUN","DESPARATLY","IQLUSION","UNDERGRUUND","VIRTUALLY","INVISIBLE",0};
char A[40][27];int inv[40][26];int na=0;
long hits=0;
void check(int*src,int w,int dir,int*perm){ // src[p]=ciphertext index for plaintext p
 for(int a=0;a<na;a++)for(int m=0;m<3;m++)for(int model=0;model<2;model++){
  int ks[24],ki[24];
  for(int i=0;i<24;i++){int p=cpos[i];int c=inv[a][C[src[p]]-'A'],q=inv[a][cp[i]-'A'];
   int k=m==0?c-q:m==1?c+q:q-c;ks[i]=((k%26)+26)%26;ki[i]=model?src[p]:p;}
  for(int L=1;L<=12;L++){int key[12];for(int j=0;j<L;j++)key[j]=-1;int ok=1;
   for(int i=0;i<24&&ok;i++){int s=ki[i]%L;if(key[s]<0)key[s]=ks[i];else if(key[s]!=ks[i])ok=0;}
   if(ok){hits++;if(hits<50){printf("HIT w=%d dir=%d alph=%s mode=%d model=%d L=%d perm=",w,dir,words[a],m,model,L);for(int j=0;j<w;j++)printf("%d",perm[j]);
     // decrypt
     char out[N+1];for(int p=0;p<N;p++){int ii=model?src[p]:p;int k=key[ii%L];int c=inv[a][C[src[p]]-'A'];int q;
       if(k<0){out[p]='?';continue;} q=m==0?c-k:m==1?k-c:c+k;out[p]=A[a][((q%26)+26)%26];}
     out[N]=0;printf(" %s\n",out);}
    break;}
  }}
}
void mapping(int w,int*perm,int dir){
 // columnar: plaintext rows of width w; ciphertext = columns read in order perm (perm[k]=column read k-th)
 int src[N],srcinv[N];int ci=0;
 for(int k=0;k<w;k++){int col=perm[k];for(int r=0;r*w+col<N;r++){int p=r*w+col;src[p]=ci;srcinv[ci]=p;ci++;}}
 if(dir==0)check(src,w,0,perm);else check(srcinv,w,1,perm);
}
int perm[20],used[20];
void rec(int w,int d){if(d==w){mapping(w,perm,0);mapping(w,perm,1);return;}
 for(int i=0;i<w;i++)if(!used[i]){used[i]=1;perm[d]=i;rec(w,d+1);used[i]=0;}}
int main(){
 int i=0;for(const char*s="EASTNORTHEAST";*s;s++){cpos[i]=21+(s-"EASTNORTHEAST");}
 const char*a1="EASTNORTHEAST",*a2="BERLINCLOCK";i=0;
 for(int j=0;a1[j];j++){cpos[i]=21+j;cp[i++]=a1[j];}for(int j=0;a2[j];j++){cpos[i]=63+j;cp[i++]=a2[j];}
 for(int w=0;words[w];w++){char b[60];strcpy(b,words[w]);strcat(b,"ABCDEFGHIJKLMNOPQRSTUVWXYZ");int l=0;
  for(int j=0;b[j];j++)if(!strchr(A[na],b[j])&&l<26){A[na][l++]=b[j];A[na][l]=0;}
  for(int j=0;j<26;j++)inv[na][A[na][j]-'A']=j;na++;}
 FILE*f=fopen("/tmp/claude-0/-home-user-MyportFolio/aaf7f17f-a9e7-5839-bc4c-2af39711e0b7/scratchpad/dl/words.txt","r");char wd[64];long nm=0;
 const char*extra[]={"KRYPTOS","PALIMPSEST","ABSCISSA","BERLINCLOCK","EASTNORTHEAST","SANBORN","SCHEIDT","WELTZEITUHR","TUTANKHAMUN","HOWARDCARTER","KRYPTOSABCDEFGHIJLMNQUVWXZ","LANGLEYVIRGINIA","BERLINWALL","NORTHEAST","IQLUSION","UNDERGRUUND","DESPARATLY",0};
 int ei=0;
 while(1){ if(extra[ei]){strcpy(wd,extra[ei++]);} else if(!fscanf(f,"%63s",wd))break; else if(feof(f))break;
  int w=strlen(wd);for(int j=0;j<w;j++)if(wd[j]>='a')wd[j]-=32;
  if(w<10||w>26)continue;
  int ord[30];int k=0;for(char ch='A';ch<='Z';ch++)for(int j=0;j<w;j++)if(wd[j]==ch)ord[k++]=j;
  // ord = columns in read order
  mapping(w,ord,0);mapping(w,ord,1);nm++;}
 printf("keywords %ld total hits %ld\n",nm,hits);
}
