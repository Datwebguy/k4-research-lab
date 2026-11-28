#include "common.h"
#define MAXG 400
typedef struct{int W,H,Np;int*seq[64];int*pos[64];}Grid; // seq: route index -> cell ; pos: cell->route index
static int ROUTES=64;
static void base(int b,int W,int H,int*cells){ // fills cells[] with full W*H sequence (cell=r*W+c)
 int n=0;
 if(b==0)for(int r=0;r<H;r++)for(int c=0;c<W;c++)cells[n++]=r*W+c;
 else if(b==1)for(int r=0;r<H;r++)for(int j=0;j<W;j++){int c=(r&1)?W-1-j:j;cells[n++]=r*W+c;}
 else if(b==2)for(int c=0;c<W;c++)for(int r=0;r<H;r++)cells[n++]=r*W+c;
 else if(b==3)for(int c=0;c<W;c++)for(int j=0;j<H;j++){int r=(c&1)?H-1-j:j;cells[n++]=r*W+c;}
 else if(b==4||b==5){ // spiral from top-left: 4 right-first cw, 5 down-first ccw
  int vis[512];memset(vis,0,sizeof vis);int r=0,c=0;int dr[4],dc[4];
  if(b==4){int a[4]={0,1,0,-1},d[4]={1,0,-1,0};memcpy(dr,a,16);memcpy(dc,d,16);}else{int a[4]={1,0,-1,0},d[4]={0,1,0,-1};memcpy(dr,a,16);memcpy(dc,d,16);}
  int dir=0;for(int i=0;i<W*H;i++){cells[n++]=r*W+c;vis[r*W+c]=1;int nr=r+dr[dir],nc=c+dc[dir];
   if(nr<0||nr>=H||nc<0||nc>=W||vis[nr*W+nc]){dir=(dir+1)&3;nr=r+dr[dir];nc=c+dc[dir];}r=nr;c=nc;}}
 else if(b==6){for(int s=0;s<W+H-1;s++)for(int r=0;r<H;r++){int c=s-r;if(c>=0&&c<W)cells[n++]=r*W+c;}}
 else if(b==7){for(int s=0;s<W+H-1;s++){if(s&1){for(int r=0;r<H;r++){int c=s-r;if(c>=0&&c<W)cells[n++]=r*W+c;}}else{for(int r=H-1;r>=0;r--){int c=s-r;if(c>=0&&c<W)cells[n++]=r*W+c;}}}}
}
static void mkgrid(Grid*g,int W,int H,int Np){g->W=W;g->H=H;g->Np=Np;int full[512];
 for(int b=0;b<8;b++)for(int f=0;f<4;f++){base(b,W,H,full);
  for(int rv=0;rv<2;rv++){int id=b*8+f*2+rv;int*s=malloc(sizeof(int)*Np),*p=malloc(sizeof(int)*Np);int n=0;
   int tmp[512];int tn=0;
   for(int i=0;i<W*H;i++){int cell=full[i];int r=cell/W,c=cell%W;if(f&1)r=H-1-r;if(f&2)c=W-1-c;int cc=r*W+c;
    if(cc<Np)tmp[tn++]=cc;}
   // note: ragged validity defined in unflipped coordinates would differ; we flip first then filter (grid with holes anywhere is fine)
   for(int i=0;i<tn;i++)s[i]=rv?tmp[tn-1-i]:tmp[i];n=tn;
   for(int i=0;i<n;i++)p[s[i]]=i;g->seq[id]=s;g->pos[id]=p;}}}
int main(){initc();static Grid G[MAXG];int ng=0;int NpOf[MAXG];
 for(int W=2;W<=96;W++){int H=(97+W-1)/W;mkgrid(&G[ng],W,H,97);ng++;}
 for(int Np=98;Np<=110;Np++)for(int W=2;W<=Np/2;W++)if(Np%W==0){mkgrid(&G[ng],W,Np/W,Np);ng++;}
 printf("grids %d\n",ng);
 // fix ragged: for ragged flipped grids cells<Np filtering after flip is ok but seq must be a permutation of 0..Np-1? ragged flips make holes elsewhere; need valid-cell set = {cc<Np}; ok since we filter cc<Np after flip.
 long total=0;
 for(int a=0;a<ng;a++)for(int b=0;b<ng;b++){if(G[a].Np!=G[b].Np)continue;int Np=G[a].Np;
  for(int ra=0;ra<64;ra++)for(int rb=0;rb<64;rb++){
   // cipher index i -> cell via seq of in-grid; plaintext p <- cell seq_out[p]; need same cell identity across grids -> map via in-grid: cipher i at in-grid cell seqA[i]; the "rotation" step: text read in A-route is written into grid B along B-route
   // i.e. string s (output of reading A) ; plaintext = reading grid B by route rb after writing s along route ra of grid A? K3: write ct in rows of grid A, read out by route (rotated) -> new string; write that into grid B rows... model generally: step1 permutation P1: out1[j]=ct[inv...].
   int src[110];int ok=1;
   // model: write ct along route ra in grid A (cell seqA[ra][i]=ct[i]); then read grid A row-major -> intermediate string t[k]=ct at cell k of A (k=cell index)
   // then write t along row-major into grid B, read along route rb -> plain[p]=t[cellB seq_rb[p]]
   for(int p=0;p<Np;p++){int cell=G[b].seq[rb][p];int k=cell; // t[k]; k is cell index in B row-major == position in t (t length Np)
    // t[k]=ct at cell k of A => ct index i with G[a].seq[ra][i]==k
    int i=G[a].pos[ra][k]; src[p]=i;}
   // require pad positions (>=97) only at output tail
   for(int p=0;p<97&&ok;p++)if(src[p]>=97)ok=0;
   if(!ok)continue;total++;char tag[100];sprintf(tag,"A%dx%d/%d ra=%d B%dx%d rb=%d",G[a].W,G[a].H,Np,ra,G[b].W,G[b].H,rb);test(src,tag); if(Np==97){int inv[97];for(int p=0;p<97;p++)inv[src[p]]=p;strcat(tag," INV");test(inv,tag);}}
 }
 printf("DONE perms_passing_pad=%ld tested=%ld mono=%ld per=%ld\n",total,ntested,nmono,nper);}
