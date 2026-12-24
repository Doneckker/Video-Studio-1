#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef float F;
static void rast(const F*s,int n,int W,int H,F*z,int*id,int persp){
#pragma omp parallel for schedule(static,1)
 for(int band=0;band<8;band++){int y0=H*band/8,y1=H*(band+1)/8;
 for(int i=0;i<n;i++){const F*p=s+9*i;
  if(persp&&(p[2]<.15||p[5]<.15||p[8]<.15))continue;
  F x0=p[0],Y0=p[1],x1=p[3],Y1=p[4],x2=p[6],Y2=p[7];
  F a=(x1-x0)*(Y2-Y0)-(x2-x0)*(Y1-Y0); if(fabsf(a)<1e-7)continue;
  int ax=(int)floorf(fminf(x0,fminf(x1,x2))),bx=(int)ceilf(fmaxf(x0,fmaxf(x1,x2)));
  int ay=(int)floorf(fminf(Y0,fminf(Y1,Y2))),by=(int)ceilf(fmaxf(Y0,fmaxf(Y1,Y2)));
  if(ax<0)ax=0;if(bx>W-1)bx=W-1;if(ay<y0)ay=y0;if(by>y1-1)by=y1-1;
  F q0=persp?1/p[2]:p[2],q1=persp?1/p[5]:p[5],q2=persp?1/p[8]:p[8];
  for(int y=ay;y<=by;y++)for(int x=ax;x<=bx;x++){F X=x+.5f,Y=y+.5f;
   F w1=((X-x0)*(Y2-Y0)-(x2-x0)*(Y-Y0))/a,w2=((x1-x0)*(Y-Y0)-(X-x0)*(Y1-Y0))/a,w0=1-w1-w2;
   if(w0<0||w1<0||w2<0)continue;
   F q=w0*q0+w1*q1+w2*q2; F d=persp?1/q:q; long k=(long)y*W+x; if(d<z[k]){z[k]=d;if(id)id[k]=i;}
  }}}
}
/* tri: world n*9; col n*3; em n; cam: eye3 right3 up3 fwd3 focal(px); fire: pos3 col3 rad; */
void render(const F*tri,const F*col,const F*em,int n,int W,int H,const F*cam,const F*sun,const F*suncol,const F*amb,const F*fires,int nf,const F*fog,F*out){
 long N=(long)W*H; F*z=malloc(N*4);int*id=malloc(N*4);for(long i=0;i<N;i++){z[i]=1e9;id[i]=-1;}
 F*s=malloc((long)n*36);const F*e=cam,*r=cam+3,*u=cam+6,*f=cam+9;F fl=cam[12];
 for(int i=0;i<n*3;i++){F d[3]={tri[3*i]-e[0],tri[3*i+1]-e[1],tri[3*i+2]-e[2]};
  F a=d[0]*r[0]+d[1]*r[1]+d[2]*r[2],b=d[0]*u[0]+d[1]*u[1]+d[2]*u[2],c=d[0]*f[0]+d[1]*f[1]+d[2]*f[2];
  F cc=c<.15?.0001:c; s[3*i]=W/2.f+fl*a/cc;s[3*i+1]=H/2.f-fl*b/cc;s[3*i+2]=c;}
 rast(s,n,W,H,z,id,1);
 int M=2048;F ext=sun[3];F*sm=malloc((long)M*M*4);for(long i=0;i<(long)M*M;i++)sm[i]=1e9;
 F L[3]={sun[0],sun[1],sun[2]};F t[3]={L[2],0,-L[0]};F tl=sqrtf(t[0]*t[0]+t[2]*t[2]);t[0]/=tl;t[2]/=tl;
 F v[3]={L[1]*t[2]-L[2]*t[1],L[2]*t[0]-L[0]*t[2],L[0]*t[1]-L[1]*t[0]};
 #define PX(q) (((q)[0]-sun[4])*t[0]+((q)[1]-sun[5])*t[1]+((q)[2]-sun[6])*t[2])
 #define PY(q) (((q)[0]-sun[4])*v[0]+((q)[1]-sun[5])*v[1]+((q)[2]-sun[6])*v[2])
 #define PZ(q) (-((q)[0]*L[0]+(q)[1]*L[1]+(q)[2]*L[2]))
 for(int i=0;i<n*3;i++){const F*q=tri+3*i;s[3*i]=(PX(q)/ext+1)*M/2;s[3*i+1]=(PY(q)/ext+1)*M/2;s[3*i+2]=PZ(q);}
 for(int i=0;i<n;i++)if(em[i]>0)for(int k=0;k<9;k++)s[9*i+k]=-9;
 rast(s,n,M,M,sm,0,0);
#pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){long k=(long)y*W+x;F*o=out+3*k;
  F dx=(x+.5f-W/2.f)/fl,dy=-(y+.5f-H/2.f)/fl;int i=id[k];
  if(i<0){F h=fmaxf(0,fminf(1,.5f+dy*fog[8]+ (f[1])*.9f));for(int c=0;c<3;c++)o[c]=fog[c]*(1-h)+fog[4+c]*h;continue;}
  F d=z[k];F P[3];for(int c=0;c<3;c++)P[c]=e[c]+d*(f[c]+dx*r[c]+dy*u[c]);
  const F*q=tri+9*i;F a[3]={q[3]-q[0],q[4]-q[1],q[5]-q[2]},b[3]={q[6]-q[0],q[7]-q[1],q[8]-q[2]};
  F nn[3]={a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};F l=sqrtf(nn[0]*nn[0]+nn[1]*nn[1]+nn[2]*nn[2])+1e-12f;
  F V[3]={e[0]-P[0],e[1]-P[1],e[2]-P[2]};F vl=sqrtf(V[0]*V[0]+V[1]*V[1]+V[2]*V[2]);
  F sg=(nn[0]*V[0]+nn[1]*V[1]+nn[2]*V[2])<0?-1:1;for(int c=0;c<3;c++){nn[c]*=sg/l;V[c]/=vl;}
  F li[3];F hy=.5f+.5f*nn[1];
  for(int c=0;c<3;c++)li[c]=amb[c]*(1-hy)+amb[3+c]*hy;
  F nl=nn[0]*L[0]+nn[1]*L[1]+nn[2]*L[2];
  if(nl>0){F Q[3];for(int c=0;c<3;c++)Q[c]=P[c]+nn[c]*.06f;F mx=(PX(Q)/ext+1)*M/2,my=(PY(Q)/ext+1)*M/2,mz=PZ(Q);F sh=0;
   for(int j=-1;j<=1;j++)for(int g=-1;g<=1;g++){int X=mx+g*1.5f,Y=my+j*1.5f;if(X<0||Y<0||X>=M||Y>=M||sm[(long)Y*M+X]>mz-.04f)sh+=1;}
   for(int c=0;c<3;c++)li[c]+=suncol[c]*nl*sh/9;}
  for(int g=0;g<nf;g++){const F*p=fires+7*g;F D[3]={p[0]-P[0],p[1]-P[1],p[2]-P[2]};F dl=sqrtf(D[0]*D[0]+D[1]*D[1]+D[2]*D[2])+1e-6f;
   F w=(nn[0]*D[0]+nn[1]*D[1]+nn[2]*D[2])/dl;w=(w+.25f)/1.25f;if(w<0)w=0;F at=1/(1+dl*dl/(p[6]*p[6]));for(int c=0;c<3;c++)li[c]+=p[3+c]*w*at;}
  F rim=1-fmaxf(0,nn[0]*V[0]+nn[1]*V[1]+nn[2]*V[2]);rim=rim*rim*rim*suncol[3];
  F ff=1-expf(-powf(d*fog[3],1.6f));if(em[i]>=2)ff*=.25f;
  F h=fmaxf(0,fminf(1,.5f+dy*fog[8]+f[1]*.9f));
  for(int c=0;c<3;c++){F cc=em[i]>0?col[3*i+c]*fmaxf(1,em[i]):col[3*i+c]*(li[c]+rim*(c==0?.7f:c==1?.8f:1.f));F fg=fog[c]*(1-h)+fog[4+c]*h;o[c]=cc*(1-ff)+fg*ff;}
 }
 free(z);free(id);free(s);free(sm);
}
