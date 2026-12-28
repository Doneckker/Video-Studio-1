/* Desenha a malha: z-buffer, mapa de sombra, luz do ceu, sol, fogueiras, contorno e nevoa.
   Cada etapa trabalha na linha inteira, em funcao separada, para o compilador fazer 8 pixels por vez (-O3 -march=native -ffast-math).
   Ao mexer, conferir com "estudio.py compara" a imagem e o tempo. */
#include <math.h>
#include <stdlib.h>
#include <omp.h>
typedef float F;
enum{M=2048};   /* lado do mapa de sombra */
#define ETAPA static __attribute__((noinline)) void   /* juntas numa funcao so, o gcc deixa de vetorizar */

/* ---- triangulos no z-buffer */
/* encolhe [a,b] ao trecho da linha onde m*X+c>=0 pode valer, com folga para o arredondamento; o teste exato vem depois, pixel a pixel */
static inline void corta(double m,double c,double lim,int*a,int*b){
 if(fabs(m)<1e-12)return;
 double x=-c/m-.5,g=2+4e-7*(fabs(c)+fabs(m)*lim)/fabs(m);
 if(m>0){if(x-g>*a)*a=x-g>*b?*b+1:(int)(x-g);}else if(x+g<*b)*b=x+g<*a?*a-1:(int)(x+g)+1;
}
#define EMPATE 1e-6f   /* duas pecas no mesmo plano: vence a ultima desenhada. Sem isso o arredondamento escolhe pixel a pixel, e a imagem pisca. Maior que isso atrapalha as pecas finas: a perna passa por cima da roupa */
#define LINHA(QTD) for(int j=0;j<(QTD);j++){F X=l+j+.5f; \
  F w1=((X-x0)*(Y2-Y0)-(x2-x0)*(Y-Y0))/a,w2=((x1-x0)*(Y-Y0)-(X-x0)*(Y1-Y0))/a,w0=1-w1-w2; \
  F q=w0*q0+w1*q1+w2*q2,d=persp?1/q:q;int in=(w0>=0)&(w1>=0)&(w2>=0)&((persp?d*(1-EMPATE):d)<zl[j]); \
  zl[j]=in?d:zl[j];if(persp)il[j]=in?i:il[j];}
static inline __attribute__((always_inline)) void faixa(const F*restrict s,int n,int W,int y0,int y1,F*restrict z,int*restrict id,const int persp){
 for(int i=0;i<n;i++){const F*p=s+9*i;
  if(persp&&(p[2]<.15f||p[5]<.15f||p[8]<.15f))continue;
  F x0=p[0],Y0=p[1],x1=p[3],Y1=p[4],x2=p[6],Y2=p[7],lo=fminf(Y0,fminf(Y1,Y2)),hi=fmaxf(Y0,fmaxf(Y1,Y2));
  if(hi<y0-1||lo>y1+1)continue;
  F a=(x1-x0)*(Y2-Y0)-(x2-x0)*(Y1-Y0); if(fabsf(a)<1e-7f)continue;
  int ax=(int)floorf(fminf(x0,fminf(x1,x2))),bx=(int)ceilf(fmaxf(x0,fmaxf(x1,x2))),ay=(int)floorf(lo),by=(int)ceilf(hi);
  ax=ax<0?0:ax;bx=bx>W-1?W-1:bx;ay=ay<y0?y0:ay;by=by>y1-1?y1-1:by;
  if(ax>bx)continue;
  F q0=persp?1/p[2]:p[2],q1=persp?1/p[5]:p[5],q2=persp?1/p[8]:p[8];
  double sa=a>0?1:-1,m1=(double)(Y2-Y0)*sa,m2=-(double)(Y1-Y0)*sa,m0=-(m1+m2),A=fabs((double)a);int largo=bx-ax>12;
  for(int y=ay;y<=by;y++){F Y=y+.5f;int l=ax,r=bx;
   if(largo){double c1=-((double)x0*(Y2-Y0)+(double)(x2-x0)*(Y-Y0))*sa,c2=((double)(x1-x0)*(Y-Y0)+(double)x0*(Y1-Y0))*sa;
    corta(m1,c1,bx,&l,&r);corta(m2,c2,bx,&l,&r);corta(m0,A-c1-c2,bx,&l,&r);if(l>r)continue;}
   F*restrict zl=z+(long)y*W+l;int*restrict il=id?id+(long)y*W+l:0;int m=(r-l+8)&~7;
   if(l+m<=W){   /* sempre em blocos de 8: o que sobra do bloco cai fora do triangulo */
#pragma omp simd
    LINHA(m&~7)}
   else LINHA(r-l+1)
  }}
}
static void rast(const F*s,int n,int W,int H,F*z,int*id,int persp){
 int nb=omp_get_max_threads();if(nb>8)nb=8;
#pragma omp parallel for schedule(static,1)
 for(int b=0;b<nb;b++){int y0=(long)H*b/nb,y1=(long)H*(b+1)/nb;
  for(long k=(long)y0*W;k<(long)y1*W;k++)z[k]=1e9f;
  if(persp){for(long k=(long)y0*W;k<(long)y1*W;k++)id[k]=n;faixa(s,n,W,y0,y1,z,id,1);}
  else faixa(s,n,W,y0,y1,z,0,0);}
}

/* ---- luz, uma linha da tela por vez */
typedef struct{const F*e,*r,*u,*f,*sun,*suncol,*amb,*fog;F fl,t[3],v[3];int W,H;}Cena;   /* olho, eixos da camera, sol, ceu, nevoa e eixos do mapa de sombra */
typedef struct{F*restrict nx,*restrict ny,*restrict nz,*restrict cr,*restrict cg,*restrict cb,*restrict br,*restrict px,*restrict py,*restrict pz,*restrict lr,*restrict lg,*restrict lb;}Linha;   /* normal, cor, brilho, ponto e luz de cada pixel */
#define PX(a,b,c) (((a)-s4)*t0+((b)-s5)*t1+((c)-s6)*t2)
#define PY(a,b,c) (((a)-s4)*v0+((b)-s5)*v1+((c)-s6)*v2)
#define PZ(a,b,c) (-((a)*L0+(b)*L1+(c)*L2))
#define SOL const F L0=c->sun[0],L1=c->sun[1],L2=c->sun[2],ext=c->sun[3],s4=c->sun[4],s5=c->sun[5],s6=c->sun[6],t0=c->t[0],t1=c->t[1],t2=c->t[2],v0=c->v[0],v1=c->v[1],v2=c->v[2]
/* dados do triangulo de cada pixel; devolve 1 se a linha toda e ceu */
static __attribute__((noinline)) int junta(const F*restrict tr,const int*restrict il,int n,int W,Linha l){
 int ceu=1;for(int x=0;x<W;x++){const F*q=tr+8L*il[x];ceu&=il[x]==n;l.nx[x]=q[0];l.ny[x]=q[1];l.nz[x]=q[2];l.cr[x]=q[3];l.cg[x]=q[4];l.cb[x]=q[5];l.br[x]=q[6];}
 return ceu;
}
/* ponto no mundo, normal virada para a camera, luz do ceu e do sol, com sombra em 3x3 pontos do mapa */
ETAPA sol(const Cena*c,const F*restrict zl,const F*restrict sm,F dy,Linha l){
 SOL;const F e0=c->e[0],e1=c->e[1],e2=c->e[2],r0=c->r[0],r1=c->r[1],r2=c->r[2],b0=c->f[0]+dy*c->u[0],b1=c->f[1]+dy*c->u[1],b2=c->f[2]+dy*c->u[2],fl=c->fl;const int W=c->W;
 const F a0=c->amb[0],a1=c->amb[1],a2=c->amb[2],a3=c->amb[3],a4=c->amb[4],a5=c->amb[5],k0=c->suncol[0],k1=c->suncol[1],k2=c->suncol[2];
#pragma omp simd
 for(int x=0;x<W;x++){F d=l.br[x]<0?1:zl[x],dx=(x+.5f-W/2.f)/fl;
  F g0=d*(b0+dx*r0),g1=d*(b1+dx*r1),g2=d*(b2+dx*r2),sg=l.nx[x]*g0+l.ny[x]*g1+l.nz[x]*g2>0?-1.f:1.f,n0=l.nx[x]*sg,n1=l.ny[x]*sg,n2=l.nz[x]*sg,p0=e0+g0,p1=e1+g1,p2=e2+g2;
  l.nx[x]=n0;l.ny[x]=n1;l.nz[x]=n2;l.px[x]=p0;l.py[x]=p1;l.pz[x]=p2;
  F hy=.5f+.5f*n1,nl=n0*L0+n1*L1+n2*L2,qa=p0+n0*.06f,qb=p1+n1*.06f,qc=p2+n2*.06f,mx=(PX(qa,qb,qc)/ext+1)*M/2,my=(PY(qa,qb,qc)/ext+1)*M/2,mz=PZ(qa,qb,qc)-.04f;
  int X0=(int)(mx-1.5f),X1=(int)mx,X2=(int)(mx+1.5f),Y0=(int)(my-1.5f),Y1=(int)my,Y2=(int)(my+1.5f);
  int u0=(X0>=0)&(X0<M),u1=(X1>=0)&(X1<M),u2=(X2>=0)&(X2<M),w0=(Y0>=0)&(Y0<M),w1=(Y1>=0)&(Y1<M),w2=(Y2>=0)&(Y2<M);
  #define ABRE(X,Y,A,B) ((A)&(B)?(sm[(A)&(B)?(Y)*M+(X):0]>mz?1.f:0.f):1.f)   /* 1 se o sol chega; fora do mapa sempre chega */
  F sh=ABRE(X0,Y0,u0,w0)+ABRE(X1,Y0,u1,w0)+ABRE(X2,Y0,u2,w0)+ABRE(X0,Y1,u0,w1)+ABRE(X1,Y1,u1,w1)+ABRE(X2,Y1,u2,w1)+ABRE(X0,Y2,u0,w2)+ABRE(X1,Y2,u1,w2)+ABRE(X2,Y2,u2,w2);
  F k=nl>0?nl*sh/9:0;l.lr[x]=a0*(1-hy)+a3*hy+k0*k;l.lg[x]=a1*(1-hy)+a4*hy+k1*k;l.lb[x]=a2*(1-hy)+a5*hy+k2*k;}
}
ETAPA fogueira(const F*p,int W,Linha l){
 const F p0=p[0],p1=p[1],p2=p[2],c0=p[3],c1=p[4],c2=p[5],q=1/(p[6]*p[6]);
#pragma omp simd
 for(int x=0;x<W;x++){F d0=p0-l.px[x],d1=p1-l.py[x],d2=p2-l.pz[x],dl=sqrtf(d0*d0+d1*d1+d2*d2)+1e-6f;
  F w=((l.nx[x]*d0+l.ny[x]*d1+l.nz[x]*d2)/dl+.25f)/1.25f;w=w<0?0:w;w=w/(1+dl*dl*q);l.lr[x]+=c0*w;l.lg[x]+=c1*w;l.lb[x]+=c2*w;}
}
/* contorno, brilho proprio e nevoa; g = cor do ceu nesta linha */
ETAPA pinta(const Cena*c,const F*restrict zl,const F*g,Linha l,F*restrict o){
 const F e0=c->e[0],e1=c->e[1],e2=c->e[2],k=c->suncol[3],nv_=c->fog[3],g0=g[0],g1=g[1],g2=g[2];const int W=c->W;
#pragma omp simd
 for(int x=0;x<W;x++){F E=l.br[x],d=E<0?1:zl[x],v0=e0-l.px[x],v1=e1-l.py[x],v2=e2-l.pz[x],vl=sqrtf(v0*v0+v1*v1+v2*v2),nv=(l.nx[x]*v0+l.ny[x]*v1+l.nz[x]*v2)/vl;
  F rim=1-(nv>0?nv:0);rim=rim*rim*rim*k;
  F ff=1-expf(-powf(d*nv_,1.6f));ff=E>=2?ff*.25f:ff;ff=E<0?1:ff;
  F b=E>1?E:1,r_=E>0?b:l.lr[x]+rim*.7f,g_=E>0?b:l.lg[x]+rim*.8f,b_=E>0?b:l.lb[x]+rim;
  o[3*x]=l.cr[x]*r_*(1-ff)+g0*ff;o[3*x+1]=l.cg[x]*g_*(1-ff)+g1*ff;o[3*x+2]=l.cb[x]*b_*(1-ff)+g2*ff;}
}

/* tri: mundo n*9; col n*3; em n; cam: olho3 direita3 cima3 frente3 foco(px); fires: pos3 cor3 raio. Devolve 0, ou 1 se faltou memoria */
int render(const F*restrict tri,const F*restrict col,const F*restrict em,int n,int W,int H,const F*cam,const F*sun,const F*suncol,const F*amb,const F*fires,int nf,const F*fog,F*restrict out){
 long N=(long)W*H;F*z=malloc(N*4),*s=malloc((long)n*36+36),*sm=malloc((long)M*M*4),*tr=malloc(((long)n+1)*32);int*id=malloc(N*4),falta=0;
 if(!z||!s||!sm||!tr||!id){falta=1;goto fim;}
 Cena C={cam,cam+3,cam+6,cam+9,sun,suncol,amb,fog,cam[12],{sun[2],0,-sun[0]},{0},W,H};const Cena*c=&C;
 {const F*L=sun;F*t=C.t,tl=sqrtf(t[0]*t[0]+t[2]*t[2]);t[0]/=tl;t[2]/=tl;C.v[0]=L[1]*t[2]-L[2]*t[1];C.v[1]=L[2]*t[0]-L[0]*t[2];C.v[2]=L[0]*t[1]-L[1]*t[0];}
 {const F e0=cam[0],e1=cam[1],e2=cam[2],*r=cam+3,*u=cam+6,*f=cam+9,fl=cam[12];
 #pragma omp parallel for simd
 for(int i=0;i<n*3;i++){F d0=tri[3*i]-e0,d1=tri[3*i+1]-e1,d2=tri[3*i+2]-e2;
  F a=d0*r[0]+d1*r[1]+d2*r[2],b=d0*u[0]+d1*u[1]+d2*u[2],q=d0*f[0]+d1*f[1]+d2*f[2],qq=q<.15f?.0001f:q;
  s[3*i]=W/2.f+fl*a/qq;s[3*i+1]=H/2.f-fl*b/qq;s[3*i+2]=q;}}
 rast(s,n,W,H,z,id,1);
 {SOL;
 #pragma omp parallel for simd
 for(int i=0;i<n*3;i++){F a=tri[3*i],b=tri[3*i+1],d=tri[3*i+2];s[3*i]=(PX(a,b,d)/ext+1)*M/2;s[3*i+1]=(PY(a,b,d)/ext+1)*M/2;s[3*i+2]=PZ(a,b,d);}}
 for(int i=0;i<n;i++)if(em[i]>0)for(int k=0;k<9;k++)s[9*i+k]=-9;   /* o que brilha nao faz sombra */
 rast(s,n,M,M,sm,0,0);
 /* por triangulo: normal, cor e brilho. O de numero n e o ceu (brilho -1) */
 #pragma omp parallel for
 for(int i=0;i<n;i++){const F*q=tri+9*i;F a0=q[3]-q[0],a1=q[4]-q[1],a2=q[5]-q[2],b0=q[6]-q[0],b1=q[7]-q[1],b2=q[8]-q[2];
  F n0=a1*b2-a2*b1,n1=a2*b0-a0*b2,n2=a0*b1-a1*b0,l=sqrtf(n0*n0+n1*n1+n2*n2)+1e-12f;F*o=tr+8L*i;
  o[0]=n0/l;o[1]=n1/l;o[2]=n2/l;o[3]=col[3*i];o[4]=col[3*i+1];o[5]=col[3*i+2];o[6]=em[i]>0?em[i]:0;o[7]=0;}
 for(int k=0;k<8;k++)tr[8L*n+k]=k==6?-1:0;
#pragma omp parallel
 {F*b=malloc((long)W*4*13);
  if(!b){
#pragma omp atomic write
   falta=1;}
#pragma omp for
  for(int y=0;y<H;y++){if(!b)continue;
   Linha l={b,b+W,b+2*W,b+3*W,b+4*W,b+5*W,b+6*W,b+7*W,b+8*W,b+9*W,b+10*W,b+11*W,b+12*W};const F*zl=z+(long)y*W;F*restrict o=out+3L*W*y;
   F dy=-(y+.5f-H/2.f)/C.fl,h=fmaxf(0,fminf(1,.5f+dy*fog[8]+cam[10]*.9f)),g[3]={fog[0]*(1-h)+fog[4]*h,fog[1]*(1-h)+fog[5]*h,fog[2]*(1-h)+fog[6]*h};
   if(junta(tr,id+(long)y*W,n,W,l)){for(int x=0;x<W;x++){o[3*x]=g[0];o[3*x+1]=g[1];o[3*x+2]=g[2];}continue;}
   sol(c,zl,sm,dy,l);for(int k=0;k<nf;k++)fogueira(fires+7*k,W,l);pinta(c,zl,g,l,o);}
  free(b);}
fim: free(z);free(id);free(s);free(sm);free(tr);return falta;
}
/* acabamento: soma o brilho (b, ja no tamanho final), exposicao, curva de tom e gama 2.2 em 8 bits */
void acaba(const F*restrict o,const F*restrict b,long n,F bloom,F expo,unsigned char*restrict out){
#pragma omp parallel for simd
 for(long i=0;i<n;i++){F v=(o[i]+bloom*b[i])*expo;v=v*(1+v*.12f)/(1+v*.45f);v=v<0?0:v>1?1:v;out[i]=(unsigned char)(int)(powf(v,1/2.2f)*255+.5f);}
}
