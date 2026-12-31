/* Render das thumbs: tracado de raios com sombra suave, luz rebatida, reflexo e lente com foco.
   So as thumbs usam. O video continua no r.c, que nao muda. Ver luz.py. */
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef float F;typedef struct{F x,y,z;}V;
static inline V v(F a,F b,F c){V r={a,b,c};return r;}
static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}
static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,F k){return v(a.x*k,a.y*k,a.z*k);}
static inline V had(V a,V b){return v(a.x*b.x,a.y*b.y,a.z*b.z);}
static inline F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline V cross(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline V norm(V a){return mul(a,1/sqrtf(dot(a,a)+1e-20f));}
static inline V g3(const F*p){return v(p[0],p[1],p[2]);}
static inline F fmx(F a,F b){return a>b?a:b;}static inline F fmn(F a,F b){return a<b?a:b;}
typedef unsigned U;
static inline F rnd(U*s){U x=*s;x^=x<<13;x^=x>>17;x^=x<<5;*s=x;return (x>>8)*(1/16777216.f);}
static U mist(U a){a=(a^61)^(a>>16);a*=9;a^=a>>4;a*=0x27d4eb2d;a^=a>>15;return a|1;}
/* ---- arvore de caixas */
typedef struct{F a[3],b[3];int e,n;}No;   /* n>0: folha com n triangulos a partir de e; senao filhos e, e+1 */
typedef struct{V p,e1,e2;int id;}Tr;
static No*no;static int nn;static Tr*tr;static F(*cx)[6];static int*ix;
static void caixa(int k,int i0,int i1){No*q=no+k;for(int d=0;d<3;d++){q->a[d]=1e30f;q->b[d]=-1e30f;}
 for(int i=i0;i<i1;i++)for(int d=0;d<3;d++){F*c=cx[ix[i]];q->a[d]=fmn(q->a[d],c[d]);q->b[d]=fmx(q->b[d],c[d+3]);}}
static F ar(const F*a,const F*b){F x=b[0]-a[0],y=b[1]-a[1],z=b[2]-a[2];return x<0?0:x*y+y*z+z*x;}
static void parte(int k,int i0,int i1,int prof){caixa(k,i0,i1);int n=i1-i0;no[k].e=i0;no[k].n=n;if(n<=3||prof>58)return;
 F lo[3]={1e30f,1e30f,1e30f},hi[3]={-1e30f,-1e30f,-1e30f};for(int i=i0;i<i1;i++)for(int d=0;d<3;d++){F c=cx[ix[i]][d]+cx[ix[i]][d+3];lo[d]=fmn(lo[d],c);hi[d]=fmx(hi[d],c);}
 enum{B=12};F best=ar(no[k].a,no[k].b)*n;int bd=-1,bs=0;
 for(int d=0;d<3;d++){F w=hi[d]-lo[d];if(w<1e-9f)continue;F A[B][3],C[B][3];int q[B]={0};for(int i=0;i<B;i++)for(int j=0;j<3;j++){A[i][j]=1e30f;C[i][j]=-1e30f;}
  for(int i=i0;i<i1;i++){F*c=cx[ix[i]];int b=(int)((c[d]+c[d+3]-lo[d])/w*B);b=b>B-1?B-1:b;q[b]++;for(int j=0;j<3;j++){A[b][j]=fmn(A[b][j],c[j]);C[b][j]=fmx(C[b][j],c[j+3]);}}
  F ra[B],a[3]={1e30f,1e30f,1e30f},c[3]={-1e30f,-1e30f,-1e30f};int rn[B],m=0;
  for(int i=B-1;i>0;i--){for(int j=0;j<3;j++){a[j]=fmn(a[j],A[i][j]);c[j]=fmx(c[j],C[i][j]);}m+=q[i];ra[i]=m?ar(a,c):0;rn[i]=m;}
  for(int j=0;j<3;j++){a[j]=1e30f;c[j]=-1e30f;}m=0;
  for(int i=0;i<B-1;i++){for(int j=0;j<3;j++){a[j]=fmn(a[j],A[i][j]);c[j]=fmx(c[j],C[i][j]);}m+=q[i];if(!m||!rn[i+1])continue;F s=ar(a,c)*m+ra[i+1]*rn[i+1]+ar(no[k].a,no[k].b)*.6f;if(s<best){best=s;bd=d;bs=i;}}}
 if(bd<0){if(n<=8)return;bd=0;for(int d=1;d<3;d++)if(hi[d]-lo[d]>hi[bd]-lo[bd])bd=d;bs=-1;}
 int m=i0;if(bs>=0){F w=hi[bd]-lo[bd];for(int i=i0;i<i1;i++){F*c=cx[ix[i]];int b=(int)((c[bd]+c[bd+3]-lo[bd])/w*B);b=b>B-1?B-1:b;if(b<=bs){int t=ix[i];ix[i]=ix[m];ix[m++]=t;}}}
 if(m==i0||m==i1)m=(i0+i1)/2;
 int f=nn;nn+=2;no[k].e=f;no[k].n=0;parte(f,i0,m,prof+1);parte(f+1,m,i1,prof+1);}
typedef struct{F t,u,w;int i;}Hit;
static inline F bate(const No*q,V o,V iv,F t){F a=(q->a[0]-o.x)*iv.x,b=(q->b[0]-o.x)*iv.x,c=(q->a[1]-o.y)*iv.y,d=(q->b[1]-o.y)*iv.y,e=(q->a[2]-o.z)*iv.z,f=(q->b[2]-o.z)*iv.z;
 F lo=fmx(fmx(fmn(a,b),fmn(c,d)),fmx(fmn(e,f),0)),hi=fmn(fmn(fmx(a,b),fmx(c,d)),fmn(fmx(e,f),t));return lo<=hi*1.00001f?lo:1e30f;}
/* qual=0: o mais perto. qual=1: basta um na frente (sombra); quem brilha nao faz sombra */
static int raio(V o,V d,F tm,Hit*h,int qual,const F*em){V iv=v(1/(fabsf(d.x)<1e-9f?1e-9f:d.x),1/(fabsf(d.y)<1e-9f?1e-9f:d.y),1/(fabsf(d.z)<1e-9f?1e-9f:d.z));
 int p[128],s=0,k=0;h->t=tm;h->i=-1;if(bate(no,o,iv,tm)>1e29f)return 0;
 for(;;){No*q=no+k;
  if(q->n){for(int i=q->e;i<q->e+q->n;i++){const Tr*T=tr+i;V pv=cross(d,T->e2);F det=dot(T->e1,pv);if(fabsf(det)<1e-12f)continue;F id=1/det;V tv=sub(o,T->p);F u=dot(tv,pv)*id;if(u<0||u>1)continue;V qv=cross(tv,T->e1);F w=dot(d,qv)*id;if(w<0||u+w>1)continue;F t=dot(T->e2,qv)*id;
    if(t<1e-4f)continue;if(qual){if(t<tm&&em[T->id]<=0){h->i=T->id;return 1;}continue;}
    if(t<h->t*(1-2e-6f)||(t<h->t*(1+2e-6f)&&T->id>h->i)){h->t=t;h->u=u;h->w=w;h->i=T->id;}}
   if(!s)break;k=p[--s];continue;}
  F a=bate(no+q->e,o,iv,h->t),b=bate(no+q->e+1,o,iv,h->t);int A=q->e,B=q->e+1;if(b<a){F t=a;a=b;b=t;A=B;B=q->e;}
  if(a>1e29f){if(!s)break;k=p[--s];continue;}
  if(b<1e29f)p[s++]=B;k=A;}
 return h->i>=0;}
static V hemi(V n,F a,F b){F r=sqrtf(a),f=6.2831853f*b;V t=fabsf(n.y)<.9f?norm(cross(n,v(0,1,0))):norm(cross(n,v(1,0,0))),q=cross(t,n);return norm(add(add(mul(t,r*cosf(f)),mul(q,r*sinf(f))),mul(n,sqrtf(fmx(0,1-a)))));}
static V bola(U*s){F z=2*rnd(s)-1,f=6.2831853f*rnd(s),r=sqrtf(fmx(0,1-z*z));return v(r*cosf(f),r*sinf(f),z);}
/* ---- texturas: relevo e variacao de cor calculados no ponto, sem imagem. p vem no espaco da peca parada, entao a textura acompanha a pose */
static inline F hs(int x,int y,int z){U h=(U)x*374761393u+(U)y*668265263u+(U)z*1440662683u;h=(h^(h>>13))*1274126177u;return ((h^(h>>16))&0xffffff)*(1/16777216.f);}
static F rui(F x,F y,F z){F a=floorf(x),b=floorf(y),c=floorf(z);int i=(int)a,j=(int)b,k=(int)c;x-=a;y-=b;z-=c;x=x*x*(3-2*x);y=y*y*(3-2*y);z=z*z*(3-2*z);
 #define L_(p,q,t) ((p)+((q)-(p))*(t))
 return L_(L_(L_(hs(i,j,k),hs(i+1,j,k),x),L_(hs(i,j+1,k),hs(i+1,j+1,k),x),y),L_(L_(hs(i,j,k+1),hs(i+1,j,k+1),x),L_(hs(i,j+1,k+1),hs(i+1,j+1,k+1),x),y),z);}
static F fb(F x,F y,F z,int o){F s=0,a=.5f,t=0;for(int i=0;i<o;i++){s+=a*rui(x,y,z);t+=a;a*=.5f;x=x*2.03f+7.1f;y=y*2.01f+3.7f;z=z*2.02f+1.3f;}return s/t;}
static F cel(F x,F y,F z){int i=(int)floorf(x),j=(int)floorf(y),k=(int)floorf(z);F a=9,b=9;for(int u=-1;u<2;u++)for(int w=-1;w<2;w++)for(int q=-1;q<2;q++){int I=i+u,J=j+w,K=k+q;F dx=I+hs(I,J,K)-x,dy=J+hs(I,J,K+91)-y,dz=K+hs(I+57,J,K)-z,d=dx*dx+dy*dy+dz*dz;if(d<a){b=a;a=d;}else if(d<b)b=d;}return sqrtf(b)-sqrtf(a);}
static inline F deg(F a,F b,F x){x=(x-a)/(b-a);x=x<0?0:x>1?1:x;return x*x*(3-2*x);}
typedef struct{F h,c,r,q;}Tx;   /* relevo, cor (vezes), aspereza (vezes), puxa para o quente (+) ou frio (-) */
enum{NADA,PALHA,TECIDO,COURO,METAL,CABELO,PELE,PEDRA,TIJOLO,OURO,BARRO};
static const F TAM[]={1,.075f,.05f,.07f,.09f,.05f,.2f,.35f,.6f,.10f,.10f};   /* tamanho do detalhe: some de longe em vez de chiar */
static Tx tex(int id,V p){Tx t={0,1,1,0};
 if(id==PALHA){F r=hypotf(p.x,p.z),s,rr,ds=.088f;int aba=r>1.40f||p.y<.17f;F ph=atan2f(p.y-.12f,r);s=!aba?ph*1.32f:p.y>.10f?4.54f-r:r>2.08f?2.1f+p.y+.22f:r;F a=s/ds;int l=(int)floorf(a);F v_=a-l;rr=!aba?1.32f*cosf((l+.5f)*ds/1.32f):p.y>.10f?4.54f-(l+.5f)*ds:r>2.08f?2.2f:(l+.5f)*ds;int n=(int)(6.2832f*fmx(rr,.12f)/.19f+.5f);F u=(atan2f(p.x,p.z)/6.2831853f+.5f)*n+(l&1)*.5f;int k=(int)floorf(u);F f=u-k;
  F e=powf(fmx(0,4*v_*(1-v_)),.55f),g=powf(fmx(0,4*f*(1-f)),.38f),fi=rui(f*3+k*5.f,v_*7+l*9.f,1.5f),fr=rui(p.x*3,p.y*3,p.z*3);t.h=.021f*e*(.50f+.50f*g)+.005f*fi;t.c=(.40f+.66f*powf(e*(.35f+.65f*g),.7f))*(.80f+.36f*hs(l,k,3))*(.86f+.26f*fi)*(.86f+.28f*fr);t.q=.10f*(hs(l,k,8)-.5f);t.r=1.05f;}
 else if(id==TECIDO){F a=sinf((p.x+p.z*.6f)*96),b=sinf((p.y*1.1f+p.z*.5f)*96),g=fb(p.x*3.2f,p.y*3.2f,p.z*3.2f,4),fi=rui(p.x*42,p.y*42,p.z*42);t.h=.0030f*a*b+.0045f*fi+.020f*g;t.c=(.66f+.62f*g)*(.90f+.16f*fi)*(1+.07f*a*b);t.r=1.1f;}
 else if(id==COURO){F c=cel(p.x*34,p.y*34,p.z*34),g=fb(p.x*3.1f,p.y*3.1f,p.z*3.1f,4),d=fb(p.x*11,p.y*11,p.z*11,3),c2=deg(0,.45f,c),ru=1-fabsf(2*rui(p.x*5.5f+d,p.y*7.5f,p.z*5.5f)-1);ru=ru*ru*ru*ru;t.h=.0022f*c2+.016f*g+.007f*d-.006f*ru;t.c=(.88f+.13f*c2)*(.55f+.90f*g)*(.80f+.42f*d)*(1-.18f*ru);t.r=1.25f-.30f*g;}
 else if(id==METAL){F g=fb(p.x*2.6f,p.y*2.6f,p.z*2.6f,5),k=rui(p.x*46+p.y*9,p.y*5,p.z*5),k2=rui(p.x*4,p.y*4+p.x*30,p.z*30),pt=fb(p.x*17,p.y*17,p.z*17,2);F ri=deg(.80f,.93f,k)+.7f*deg(.84f,.95f,k2);t.h=.012f*g+.006f*pt-.0035f*ri;t.c=(.50f+.92f*g)*(.86f+.28f*pt)+.35f*ri;t.r=.72f+.75f*g;t.q=.12f*(g-.5f);}
 else if(id==CABELO){F g=rui(p.x*30,p.y*1.7f,p.z*17),g2=rui(p.x*84,p.y*3.5f,p.z*17+5);t.h=.013f*g+.006f*g2;t.c=.50f+.72f*g+.30f*g2;t.r=.80f+.4f*g2;}
 else if(id==PELE){F g=fb(p.x*2.4f,p.y*2.4f,p.z*2.4f,3);t.c=.955f+.09f*g;t.q=.05f*(g-.5f);t.h=.0016f*rui(p.x*34,p.y*34,p.z*34);}
 else if(id==PEDRA){F g=fb(p.x*.9f,p.y*.9f,p.z*.9f,5),d=fb(p.x*6,p.y*6,p.z*6,3),c=cel(p.x*.75f+g,p.y*.75f+g,p.z*.75f);F ra=1-deg(0,.06f,c);t.h=.10f*g+.035f*d-.05f*ra;t.c=(.48f+.80f*g)*(.72f+.5f*d)*(1-.45f*ra);t.r=1.05f;t.q=.10f*(g-.5f);}
 else if(id==TIJOLO){F al=1.05f,co=2.1f;int l=(int)floorf(p.y/al);F v_=p.y/al-l,s=fabsf(p.x)>fabsf(p.z)*3?p.x:p.x+p.z,u=s/co+(l&1)*.5f+.13f*hs(l,2,2);int k=(int)floorf(u);F f=u-k,d=fmn(fmn(v_,1-v_)*al,fmn(f,1-f)*co),m=deg(.02f,.13f,d),g=fb(p.x*1.1f,p.y*1.1f,p.z*1.1f,4),e=fb(p.x*7,p.y*7,p.z*7,3);t.h=.11f*m+.06f*g+.03f*e;t.c=(.35f+.65f*m)*(.62f+.55f*hs(l,k,5))*(.62f+.75f*g);t.q=.12f*(hs(l,k,9)-.5f);}
 else if(id==OURO){F g=fb(p.x*4,p.y*4,p.z*4,4),d=fb(p.x*19,p.y*19,p.z*19,2);t.h=.010f*g+.0045f*d;t.c=(.55f+.72f*g)*(.80f+.36f*d);t.r=.72f+.8f*g;}
 else if(id==BARRO){F g=fb(p.x*2.2f,p.y*2.2f,p.z*2.2f,4),a=sinf(p.y*34+g*3),d=rui(p.x*38,p.y*38,p.z*38);t.h=.0045f*a+.020f*g+.006f*d;t.c=(.60f+.72f*g)*(.88f+.2f*d)*(1+.05f*a);t.r=1.05f;t.q=.10f*(g-.5f);}
 return t;}
/* P,N,C: n*9 (ponto, normal e cor por canto); em: brilho proprio; mt: 4 por triangulo (aspereza, reflexo, metal, pele); gr: grupo -1..3
   luz: 8 por luz (pos3 cor3 alcance tamanho), as que recortam ja entram aqui; sol: dir3 cor3 abertura; ceu: baixo3 cima3; fundo: baixo3 cima3 peso da altura
   cam: olho3 direita3 cima3 frente3 foco(px) abertura distancia dx dy; out: 14 por pixel (luz3 cor3 normal3 fundura1 grupos4 fundo1)
   Q: n*9, o ponto de cada canto no espaco da peca; tx: textura por triangulo (0 = nenhuma) */
#define NC 15L
int traca(const F*P,const F*N,const F*C,const F*em,const F*mt,const signed char*gr,const F*Q,const signed char*tx,int n,int W,int H,int spp,int reb,const F*cam,const F*luz,int nl,const F*sol,const F*ceu,const F*fundo,U seed,F*out){
 no=malloc(sizeof(No)*(2L*n+2));tr=malloc(sizeof(Tr)*(long)n);cx=malloc(24L*n);ix=malloc(4L*n);if(!no||!tr||!cx||!ix)return 1;
 #pragma omp parallel for
 for(int i=0;i<n;i++){ix[i]=i;for(int d=0;d<3;d++){const F*p=P+9L*i+d;cx[i][d]=fmn(p[0],fmn(p[3],p[6]));cx[i][d+3]=fmx(p[0],fmx(p[3],p[6]));}}
 nn=1;parte(0,0,n,0);
 #pragma omp parallel for
 for(int i=0;i<n;i++){const F*p=P+9L*ix[i];tr[i].p=g3(p);tr[i].e1=sub(g3(p+3),g3(p));tr[i].e2=sub(g3(p+6),g3(p));tr[i].id=ix[i];}
 V E=g3(cam),R=g3(cam+3),Up=g3(cam+6),Fr=g3(cam+9);F fl=cam[12],ap=cam[13],fd=cam[14];V sd=g3(sol),sc=g3(sol+3);int tem=sc.x+sc.y+sc.z>0;
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){F*o=out+NC*(y*(long)W+x);memset(o,0,4*NC);U s=mist(seed+x*1973u+y*9277u*7u);F of1=rnd(&s),of2=rnd(&s);int nq=(int)ceilf(sqrtf(spp));
  for(int k=0;k<spp;k++){F jx=((k%nq)+rnd(&s))/nq,jy=((k/nq)%nq+rnd(&s))/nq;
   F px=(x+.5f+(jx-.5f)*1.3f-W/2.f+cam[15])/fl,py=-(y+.5f+(jy-.5f)*1.3f-H/2.f+cam[16])/fl;V d=add(Fr,add(mul(R,px),mul(Up,py))),O=E;
   if(ap>0){F l1=k*.754877666f+of1,l2=k*.569840291f+of2;l1-=floorf(l1);l2-=floorf(l2);F r=ap*sqrtf(l1),f=6.2831853f*l2;V q=add(mul(R,r*cosf(f)),mul(Up,r*sinf(f))),fo=mul(d,fd);d=sub(fo,q);O=add(E,q);}
   d=norm(d);V T=v(1,1,1),L=v(0,0,0),L0=L;int espelho=1;
   for(int b=0;b<=reb;b++){Hit h;
    if(!raio(O,d,1e9f,&h,0,em)){if(b==0){F t=fmx(0,fmn(1,.5f+d.y*fundo[6]));V g=add(mul(g3(fundo),1-t),mul(g3(fundo+3),t));L=add(L,g);o[3]+=1;o[4]+=1;o[5]+=1;o[9]+=400;o[14]+=1;}
     else{F t=.5f+.5f*d.y;L=add(L,had(T,add(mul(g3(ceu),1-t),mul(g3(ceu+3),t))));}break;}
    long i=h.i;const F*c=C+9*i,*m=N+9*i;F u=h.u,w=h.w,q=1-u-w;V al=add(add(mul(g3(c),q),mul(g3(c+3),u)),mul(g3(c+6),w)),ns=norm(add(add(mul(g3(m),q),mul(g3(m+3),u)),mul(g3(m+6),w)));
    const F*p=P+9*i;V ng=norm(cross(sub(g3(p+3),g3(p)),sub(g3(p+6),g3(p))));if(dot(ng,d)>0)ng=mul(ng,-1);if(dot(ns,ng)<0)ns=mul(ns,-1);F vd=dot(ns,d);if(vd>-.02f)ns=norm(sub(ns,mul(d,vd+.02f)));
    F as=mt[4*i],rf=mt[4*i+1],me=mt[4*i+2],pe=mt[4*i+3];
    if(tx[i]&&em[i]<=0){const F*z=Q+9*i;V z0=g3(z),d1=sub(g3(z+3),z0),d2=sub(g3(z+6),z0),lp=add(z0,add(mul(d1,u),mul(d2,w)));Tx t=tex(tx[i],lp);
     F som=TAM[(int)tx[i]]/(h.t/fl*2.2f)-.35f;som=som<0?0:som>1?1:som;F k_=1+(t.c-1)*(.35f+.65f*som);al=v(al.x*k_*(1+t.q*som),al.y*k_,al.z*k_*(1-t.q*som));al=v(fmn(al.x,1),fmn(al.y,1),fmn(al.z,1));as=fmn(1,fmx(.08f,as*(1+(t.r-1)*som)));
     if(b==0&&som>.01f){V e1=sub(g3(p+3),g3(p)),e2=sub(g3(p+6),g3(p));F l1=sqrtf(dot(e1,e1))+1e-9f;V t1=mul(e1,1/l1),t2=cross(ng,t1);F c1=dot(e2,t1),c2=dot(e2,t2);if(fabsf(c2)>1e-7f){V q1=mul(d1,1/l1),q2=mul(sub(d2,mul(q1,c1)),1/c2);F ep=fmx(.0035f,h.t/fl*.7f);F h1=tex(tx[i],add(lp,mul(q1,ep))).h,h2=tex(tx[i],add(lp,mul(q2,ep))).h;V gr_=add(mul(t1,(h1-t.h)/ep),mul(t2,(h2-t.h)/ep));F gm=sqrtf(dot(gr_,gr_));if(gm>1.1f)gr_=mul(gr_,1.1f/gm);V nb=norm(sub(ns,mul(gr_,som)));if(dot(nb,d)<-.03f)ns=nb;}}}
    if(b==0){V a2=em[i]>0?v(1,1,1):al;o[3]+=a2.x;o[4]+=a2.y;o[5]+=a2.z;o[6]+=ns.x;o[7]+=ns.y;o[8]+=ns.z;o[9]+=h.t*dot(d,Fr);if(gr[i]>=0)o[10+gr[i]]+=1;}
    if(em[i]>0){F e=em[i]>1?em[i]:1;if(!espelho)e=fmn(e,3.f)*.8f;L=add(L,had(T,mul(al,e)));break;}
    V X=add(O,mul(d,h.t));X=add(X,mul(ng,2e-3f+h.t*2e-5f));
    /* luzes: na primeira batida, todas; depois, uma sorteada */
    int l0=0,l1=nl+tem;F pw=1;if(b>0&&l1>1){l0=(int)(rnd(&s)*l1);l0=l0>=l1?l1-1:l0;pw=l1;l1=l0+1;}V dif=v(0,0,0),esp=v(0,0,0),vw=mul(d,-1);
    for(int l=l0;l<l1;l++){V ld,li;F dist;
     if(l<nl){const F*z=luz+8*l;V a=add(g3(z),mul(bola(&s),z[7]));ld=sub(a,X);dist=sqrtf(dot(ld,ld))+1e-6f;ld=mul(ld,1/dist);li=mul(g3(z+3),1/(1+dist*dist/(z[6]*z[6])));}
     else{ld=norm(add(sd,mul(bola(&s),sol[6])));dist=1e8f;li=sc;}
     F a=dot(ns,ld),w2=pe*.35f,k2=(a+w2)/(1+w2);if(k2<=0)continue;Hit g;V Xs=X;if(dot(ng,ld)<=0){if(pe<=0)continue;Xs=add(X,mul(ld,.25f));}
     if(raio(Xs,ld,dist-2e-3f,&g,1,em))continue;
     V kk=v(k2,k2*(1-pe*.18f*(1-k2)),k2*(1-pe*.32f*(1-k2)));dif=add(dif,had(li,kk));
     if(b==0&&a>0){V hv=norm(add(ld,vw));F nh=fmx(0,dot(ns,hv)),a2=as*as;a2=fmx(a2*a2,1e-3f);F dn=nh*nh*(a2-1)+1,D=a2/(3.14159f*dn*dn),fr=rf+(1-rf)*powf(1-fmx(0,dot(hv,vw)),5)*(1-as*.7f);F kv=(as+1)*(as+1)/8,vis=1/(4*(a*(1-kv)+kv)*(fmx(.05f,-dot(ns,d))*(1-kv)+kv));esp=add(esp,mul(li,fmn(D*fr*vis*a*3.14159f,6.f)));}}
    V sp=add(mul(v(1,1,1),1-me),mul(al,me*2.2f));L=add(L,had(T,mul(add(had(al,mul(dif,1-me*.55f)),had(sp,esp)),pw)));
    if(b==0)L0=L;   /* a luz direta passa inteira; a rebatida tem teto, senao um raio raro vira ponto branco */
    if(b==reb)break;
    F fr=rf+(1-rf)*powf(1-fmx(0,-dot(ns,d)),5)*(1-as)*(1-as),pr=fmn(.7f,fr*.9f+me*.35f*(1-as*.6f)+.02f);if(as>.36f&&me<.05f)pr=0;   /* fosco nao espelha: o reflexo raro dele so vira pontinho no escuro */
    if(rnd(&s)<pr){V rr=sub(d,mul(ns,2*dot(d,ns)));rr=norm(add(rr,mul(bola(&s),as*as*.9f)));if(dot(rr,ng)<=0)break;T=had(T,mul(sp,fmn(1.6f,(fr+me*.35f)/pr)));d=rr;espelho=as<.35f;}
    else{T=had(T,mul(al,(1-me*.55f)/(1-pr)));d=hemi(ns,rnd(&s),rnd(&s));if(dot(d,ng)<=0)break;espelho=0;}
    O=X;}
   {V D=sub(L,L0);F m=fmx(D.x,fmx(D.y,D.z));if(m>1.1f)L=add(L0,mul(D,1.1f/m));}F mx=fmx(L.x,fmx(L.y,L.z)),lim=14;if(mx>lim)L=mul(L,lim/mx);o[0]+=L.x;o[1]+=L.y;o[2]+=L.z;}
  for(int c=0;c<NC;c++)o[c]/=spp;}
 free(no);free(tr);free(cx);free(ix);return 0;}
/* tira o chiado: media dos vizinhos parecidos em cor, normal e fundura, com passo 1,2,4,8 */
void limpa(const F*in,int W,int H,int voltas,F forca,F*out){long NN=(long)W*H;F*a=malloc(NN*12),*b=malloc(NN*12);
 #pragma omp parallel for
 for(long i=0;i<NN;i++)for(int c=0;c<3;c++)a[3*i+c]=in[NC*i+c]/(in[NC*i+3+c]+.02f);
 /* ponto muito mais claro que todos os vizinhos parecidos: e chiado, desce ate o maior deles */
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){long i=(long)y*W+x;const F*g=in+NC*i;F l=a[3*i]*.3f+a[3*i+1]*.6f+a[3*i+2]*.1f,mx=0,sm=0;int n=0;
  for(int j=-1;j<=1;j++)for(int k=-1;k<=1;k++){int yy=y+j,xx=x+k;if((!j&&!k)||yy<0||xx<0||yy>=H||xx>=W)continue;long m=(long)yy*W+xx;const F*h=in+NC*m;if(fabsf(g[9]-h[9])>.05f*g[9]+.1f)continue;F q=a[3*m]*.3f+a[3*m+1]*.6f+a[3*m+2]*.1f;mx=fmx(mx,q);sm+=q;n++;}
  F f=1;if(n>3){F t=fmn(mx,sm/n*1.6f+.02f);if(l>t)f=t/l;}for(int c=0;c<3;c++)b[3*i+c]=a[3*i+c]*f;}
 {F*t=a;a=b;b=t;}
 static const F K[3]={.375f,.25f,.0625f};
 for(int v_=0;v_<voltas;v_++){int st=1<<v_;F sl=forca/(1+v_*.8f);
  #pragma omp parallel for schedule(dynamic,8)
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){long i=(long)y*W+x;const F*g=in+NC*i,*q=a+3*i;F l=q[0]*.3f+q[1]*.6f+q[2]*.1f,s0=0,s1=0,s2=0,sw=0;
   for(int j=-2;j<=2;j++){int yy=y+j*st;if(yy<0||yy>=H)continue;for(int k=-2;k<=2;k++){int xx=x+k*st;if(xx<0||xx>=W)continue;long m=(long)yy*W+xx;const F*h=in+NC*m,*r=a+3*m;
     F da=(g[3]-h[3])*(g[3]-h[3])+(g[4]-h[4])*(g[4]-h[4])+(g[5]-h[5])*(g[5]-h[5]),dn=(g[6]-h[6])*(g[6]-h[6])+(g[7]-h[7])*(g[7]-h[7])+(g[8]-h[8])*(g[8]-h[8]),dz=fabsf(g[9]-h[9])/(.02f*g[9]+.04f*st),lm=r[0]*.3f+r[1]*.6f+r[2]*.1f,dl=fabsf(lm-l)/(sl*(.12f+fmn(l,lm)));
     F w=K[abs(j)]*K[abs(k)]*expf(-da*220-dn*9-dz-dl*dl);s0+=r[0]*w;s1+=r[1]*w;s2+=r[2]*w;sw+=w;}}
   b[3*i]=s0/sw;b[3*i+1]=s1/sw;b[3*i+2]=s2/sw;}
  F*t=a;a=b;b=t;}
 #pragma omp parallel for
 for(long i=0;i<NN;i++)for(int c=0;c<3;c++)out[3*i+c]=a[3*i+c]*(in[NC*i+3+c]+.02f);
 free(a);free(b);}
