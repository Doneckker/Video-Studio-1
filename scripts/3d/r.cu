/* O mesmo desenho do r.c, para a placa de video (CUDA). Mesmas contas de luz, sombra, contorno e nevoa.
   O z-buffer e feito em dois passos: 0 acha a menor distancia de cada pixel; 1 escolhe, entre as pecas empatadas nela, a ultima desenhada (a regra EMPATE do r.c). */
typedef float F;
#define M 2048
#define EMPATE 1e-6f
#define LADO 64      /* triangulo grande e repartido em ladrilhos de 64x64 */
#define PEQUENO 1024
struct Cena{F e[3],r[3],u[3],f[3],fl,sun[7],suncol[4],amb[6],fog[9],t[3],v[3];int W,H,n,nf;};
struct Item{int tri,tx,ty;};
struct Tri{F x0,Y0,x1,Y1,x2,Y2,q0,q1,q2,a;int ax,bx,ay,by;};
static __device__ __forceinline__ unsigned chave(F d){unsigned u=__float_as_uint(d);return u^((unsigned)(-(int)(u>>31))|0x80000000u);}
static __device__ __forceinline__ F valor(unsigned u){return __uint_as_float(u^(((u>>31)-1u)|0x80000000u));}
#define PX(a,b,d) (((a)-c.sun[4])*c.t[0]+((b)-c.sun[5])*c.t[1]+((d)-c.sun[6])*c.t[2])
#define PY(a,b,d) (((a)-c.sun[4])*c.v[0]+((b)-c.sun[5])*c.v[1]+((d)-c.sun[6])*c.v[2])
#define PZ(a,b,d) (-((a)*c.sun[0]+(b)*c.sun[1]+(d)*c.sun[2]))
#define I ((int)(blockIdx.x*blockDim.x+threadIdx.x))

extern "C" __global__ void limpa(unsigned*z,int*id,int n){int i=I;if(i<n){z[i]=chave(1e9f);if(id)id[i]=-1;}}
extern "C" __global__ void projeta(Cena c,const F*tri,F*s,F*l){
 int i=I;if(i>=c.n*3)return;F a=tri[3*i],b=tri[3*i+1],d=tri[3*i+2],d0=a-c.e[0],d1=b-c.e[1],d2=d-c.e[2];
 F x=d0*c.r[0]+d1*c.r[1]+d2*c.r[2],y=d0*c.u[0]+d1*c.u[1]+d2*c.u[2],q=d0*c.f[0]+d1*c.f[1]+d2*c.f[2],qq=q<.15f?.0001f:q;
 s[3*i]=c.W/2.f+c.fl*x/qq;s[3*i+1]=c.H/2.f-c.fl*y/qq;s[3*i+2]=q;
 F ext=c.sun[3];l[3*i]=(PX(a,b,d)/ext+1)*M/2;l[3*i+1]=(PY(a,b,d)/ext+1)*M/2;l[3*i+2]=PZ(a,b,d);
}
static __device__ __forceinline__ bool prepara(const F*p,int W,int H,int persp,Tri&t){
 if(persp&&(p[2]<.15f||p[5]<.15f||p[8]<.15f))return false;
 t.x0=p[0];t.Y0=p[1];t.x1=p[3];t.Y1=p[4];t.x2=p[6];t.Y2=p[7];
 t.a=(t.x1-t.x0)*(t.Y2-t.Y0)-(t.x2-t.x0)*(t.Y1-t.Y0);if(!(fabsf(t.a)>=1e-7f))return false;
 t.ax=max(0,(int)floorf(fminf(t.x0,fminf(t.x1,t.x2))));t.bx=min(W-1,(int)ceilf(fmaxf(t.x0,fmaxf(t.x1,t.x2))));
 t.ay=max(0,(int)floorf(fminf(t.Y0,fminf(t.Y1,t.Y2))));t.by=min(H-1,(int)ceilf(fmaxf(t.Y0,fmaxf(t.Y1,t.Y2))));
 if(t.ax>t.bx||t.ay>t.by)return false;
 t.q0=persp?1/p[2]:p[2];t.q1=persp?1/p[5]:p[5];t.q2=persp?1/p[8]:p[8];return true;
}
static __device__ __forceinline__ void ponto(const Tri&t,int i,int x,int y,int W,unsigned*z,int*id,int persp,int passo){
 F X=x+.5f,Y=y+.5f,w1=((X-t.x0)*(t.Y2-t.Y0)-(t.x2-t.x0)*(Y-t.Y0))/t.a,w2=((t.x1-t.x0)*(Y-t.Y0)-(X-t.x0)*(t.Y1-t.Y0))/t.a,w0=1-w1-w2;
 if(!(w0>=0&&w1>=0&&w2>=0))return;
 F q=w0*t.q0+w1*t.q1+w2*t.q2,d=persp?1/q:q;int k=y*W+x;
 if(!passo){unsigned u=chave(d);if(u<z[k])atomicMin(z+k,u);}
 else if(d*(1-EMPATE)<valor(z[k])&&id[k]<i)atomicMax(id+k,i);
}
/* todo o ladrilho fica do lado de fora de uma das arestas? com folga para o arredondamento */
static __device__ __forceinline__ bool fora(const Tri&t,F xa,F xb,F ya,F yb){
 F ex1=t.x1-t.x0,ey1=t.Y1-t.Y0,ex2=t.x2-t.x0,ey2=t.Y2-t.Y0,ia=1/t.a,m1=-1e30f,m2=-1e30f,m0=-1e30f;
 F dx=fmaxf(fabsf(xa-t.x0),fabsf(xb-t.x0)),dy=fmaxf(fabsf(ya-t.Y0),fabsf(yb-t.Y0));
 for(int k=0;k<4;k++){F X=(k&1?xb:xa)-t.x0,Y=(k&2?yb:ya)-t.Y0,w1=(X*ey2-ex2*Y)*ia,w2=(ex1*Y-X*ey1)*ia;m1=fmaxf(m1,w1);m2=fmaxf(m2,w2);m0=fmaxf(m0,1-w1-w2);}
 F g=2e-6f*(1+(dx*(fabsf(ey1)+fabsf(ey2))+dy*(fabsf(ex1)+fabsf(ex2)))*fabsf(ia));
 return m1<-g||m2<-g||m0<-g;
}
extern "C" __global__ void pequenos(const F*s,const F*em,int n,int W,int H,unsigned*z,int*id,int persp,int passo,Item*fila,int cap,int*conta){
 int i=I;if(i>=n)return;if(!persp&&em[i]>0)return;   /* o que brilha nao faz sombra */
 Tri t;if(!prepara(s+9*i,W,H,persp,t))return;
 if((long long)(t.bx-t.ax+1)*(t.by-t.ay+1)<=PEQUENO){for(int y=t.ay;y<=t.by;y++)for(int x=t.ax;x<=t.bx;x++)ponto(t,i,x,y,W,z,id,persp,passo);return;}
 if(passo)return;   /* a fila do passo 0 serve para os dois */
 for(int ty=t.ay/LADO;ty<=t.by/LADO;ty++)for(int tx=t.ax/LADO;tx<=t.bx/LADO;tx++){
  if(fora(t,tx*LADO,(tx+1)*LADO,ty*LADO,(ty+1)*LADO))continue;
  int k=atomicAdd(conta,1);if(k<cap){fila[k].tri=i;fila[k].tx=tx;fila[k].ty=ty;}}
}
extern "C" __global__ void grandes(const F*s,int W,int H,unsigned*z,int*id,int persp,int passo,const Item*fila){   /* um bloco por ladrilho, uma linha por thread */
 Item q=fila[blockIdx.x];Tri t;if(!prepara(s+9*q.tri,W,H,persp,t))return;
 int y=q.ty*LADO+threadIdx.x;if(y<t.ay||y>t.by)return;
 int a=max(t.ax,q.tx*LADO),b=min(t.bx,q.tx*LADO+LADO-1);for(int x=a;x<=b;x++)ponto(t,q.tri,x,y,W,z,id,persp,passo);
}
extern "C" __global__ void luz(Cena c,const F*tri,const F*col,const F*em,const F*fires,const unsigned*z,const int*id,const unsigned*sm,F*out){
 int i=I;if(i>=c.W*c.H)return;int x=i%c.W,y=i/c.W,k=id[i];F*o=out+3*i;
 F dy=-(y+.5f-c.H/2.f)/c.fl,h=fmaxf(0,fminf(1,.5f+dy*c.fog[8]+c.u[1]*0+c.f[1]*.9f)),g[3];for(int j=0;j<3;j++)g[j]=c.fog[j]*(1-h)+c.fog[4+j]*h;
 if(k<0){o[0]=g[0];o[1]=g[1];o[2]=g[2];return;}
 const F*q=tri+9*k;F a0=q[3]-q[0],a1=q[4]-q[1],a2=q[5]-q[2],b0=q[6]-q[0],b1=q[7]-q[1],b2=q[8]-q[2],n0=a1*b2-a2*b1,n1=a2*b0-a0*b2,n2=a0*b1-a1*b0,l=sqrtf(n0*n0+n1*n1+n2*n2)+1e-12f;n0/=l;n1/=l;n2/=l;
 F E=em[k]>0?em[k]:0,d=valor(z[i]),dx=(x+.5f-c.W/2.f)/c.fl;
 F g0=d*(c.f[0]+dy*c.u[0]+dx*c.r[0]),g1=d*(c.f[1]+dy*c.u[1]+dx*c.r[1]),g2=d*(c.f[2]+dy*c.u[2]+dx*c.r[2]),sg=n0*g0+n1*g1+n2*g2>0?-1.f:1.f;
 n0*=sg;n1*=sg;n2*=sg;F p0=c.e[0]+g0,p1=c.e[1]+g1,p2=c.e[2]+g2,ext=c.sun[3];
 F hy=.5f+.5f*n1,nl=n0*c.sun[0]+n1*c.sun[1]+n2*c.sun[2],qa=p0+n0*.06f,qb=p1+n1*.06f,qc=p2+n2*.06f,mx=(PX(qa,qb,qc)/ext+1)*M/2,my=(PY(qa,qb,qc)/ext+1)*M/2,mz=PZ(qa,qb,qc)-.04f,sh=0;
 int XX[3]={(int)(mx-1.5f),(int)mx,(int)(mx+1.5f)},YY[3]={(int)(my-1.5f),(int)my,(int)(my+1.5f)};
 for(int v=0;v<3;v++)for(int u=0;u<3;u++){int X=XX[u],Y=YY[v];sh+=(X>=0&&X<M&&Y>=0&&Y<M)?(valor(sm[Y*M+X])>mz?1.f:0.f):1.f;}
 F w=nl>0?nl*sh/9:0,lr=c.amb[0]*(1-hy)+c.amb[3]*hy+c.suncol[0]*w,lg=c.amb[1]*(1-hy)+c.amb[4]*hy+c.suncol[1]*w,lb=c.amb[2]*(1-hy)+c.amb[5]*hy+c.suncol[2]*w;
 for(int j=0;j<c.nf;j++){const F*p=fires+7*j;F d0=p[0]-p0,d1=p[1]-p1,d2=p[2]-p2,dl=sqrtf(d0*d0+d1*d1+d2*d2)+1e-6f,f=((n0*d0+n1*d1+n2*d2)/dl+.25f)/1.25f;f=f<0?0:f;f=f/(1+dl*dl/(p[6]*p[6]));lr+=p[3]*f;lg+=p[4]*f;lb+=p[5]*f;}
 F v0=c.e[0]-p0,v1=c.e[1]-p1,v2=c.e[2]-p2,vl=sqrtf(v0*v0+v1*v1+v2*v2),nv=(n0*v0+n1*v1+n2*v2)/vl,rim=1-(nv>0?nv:0);rim=rim*rim*rim*c.suncol[3];
 F ff=1-expf(-powf(d*c.fog[3],1.6f));ff=E>=2?ff*.25f:ff;F b=E>1?E:1;
 o[0]=col[3*k]*(E>0?b:lr+rim*.7f)*(1-ff)+g[0]*ff;o[1]=col[3*k+1]*(E>0?b:lg+rim*.8f)*(1-ff)+g[1]*ff;o[2]=col[3*k+2]*(E>0?b:lb+rim)*(1-ff)+g[2]*ff;
}
/* reduz pela media da area (INTER_AREA do OpenCV); corte: so o que passa dele, para o brilho */
extern "C" __global__ void reduz(const F*a,int w,int h,F*o,int W,int H,int usa,F corte){
 int i=I;if(i>=W*H)return;F sx=(F)w/W,sy=(F)h/H,xa=(i%W)*sx,xb=fminf(xa+sx,w),ya=(i/W)*sy,yb=fminf(ya+sy,h),t=0,r[3]={0,0,0};
 for(int y=(int)ya;y<h&&y<yb;y++){F wy=fminf(yb,y+1)-fmaxf(ya,y);if(wy<1e-3f)continue;
  for(int x=(int)xa;x<w&&x<xb;x++){F p=(fminf(xb,x+1)-fmaxf(xa,x));if(p<1e-3f)continue;p*=wy;const F*q=a+3*(y*w+x);t+=p;for(int k=0;k<3;k++)r[k]+=p*(usa?fmaxf(q[k]-corte,0):q[k]);}}
 for(int k=0;k<3;k++)o[3*i+k]=r[k]/t;
}
static __device__ __forceinline__ int espelha(int x,int n){if(n==1)return 0;while(x<0||x>=n)x=x<0?-x:2*n-2-x;return x;}
extern "C" __global__ void borra(const F*a,F*o,int W,int H,const F*g,int raio,int vert,F peso,const F*mais){
 int i=I;if(i>=W*H)return;int x=i%W,y=i/W;F r[3]={0,0,0};
 for(int j=-raio;j<=raio;j++){int k=vert?espelha(y+j,H)*W+x:y*W+espelha(x+j,W);for(int c=0;c<3;c++)r[c]+=g[j+raio]*a[3*k+c];}
 for(int c=0;c<3;c++)o[3*i+c]=peso*r[c]+(mais?mais[3*i+c]:0);
}
extern "C" __global__ void acaba(const F*a,const F*b,int bw,int bh,int W,int H,F bloom,F expo,unsigned char*out){
 int i=I;if(i>=W*H)return;F fx=((i%W)+.5f)*bw/W-.5f,fy=((i/W)+.5f)*bh/H-.5f;int x=(int)floorf(fx),y=(int)floorf(fy);fx-=x;fy-=y;
 int xa=min(max(x,0),bw-1),xb=min(max(x+1,0),bw-1),ya=min(max(y,0),bh-1),yb=min(max(y+1,0),bh-1);
 for(int c=0;c<3;c++){F v=a[3*i+c];
  if(b)v+=bloom*((b[3*(ya*bw+xa)+c]*(1-fx)+b[3*(ya*bw+xb)+c]*fx)*(1-fy)+(b[3*(yb*bw+xa)+c]*(1-fx)+b[3*(yb*bw+xb)+c]*fx)*fy);
  v*=expo;v=v*(1+v*.12f)/(1+v*.45f);v=v<0?0:v>1?1:v;out[3*i+c]=(unsigned char)(int)(powf(v,1/2.2f)*255+.5f);}
}
