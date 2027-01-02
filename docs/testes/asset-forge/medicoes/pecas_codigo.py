"""as mesmas tres pecas pelo fluxo atual (codigo), so para comparar. Roda na copia do motor."""
import sys,os,math;sys.path.insert(0,os.getcwd())
import numpy as np
from pecas import M,box,lathe,spike,static,join,put,rot,srgb,align
V=lambda *a:np.array(a,float)
def tubo(m,P,r,c,seg=6):
    for i,(a,b) in enumerate(zip(P,P[1:])): a,b=V(*a),V(*b);lathe(m,[(0,r[i]),(np.linalg.norm(b-a),r[i+1])],'x',c,a,align(V(0,1,0),b-a),seg=seg)
def vitrola():
    m=M();w=srgb('#4f2f24');b=srgb('#b9772f');g=srgb('#8b8790');k=srgb('#1b181a')
    for y,h,l,f in((.2,.4,3.7,1.2),(1.25,1.8,3.1,1.),(2.28,.3,3.6,1.3)): box(m,(0,y,0),(l,h,l),'x',w*f)
    for x in(-1,1):
        for z in(-1,1): box(m,(x*1.5,1.25,z*1.5),(.32,1.8,.32),'x',w*1.35)
    lathe(m,[(2.43,1.4),(2.53,1.4)],'x',g,seg=14);lathe(m,[(2.53,1.3),(2.62,1.3)],'x',k,seg=14);lathe(m,[(2.62,.42),(2.65,.42)],'x',srgb('#a8342a'),seg=10)
    tubo(m,[(1.5,1.3,.3),(2.1,1.3,.3),(2.1,.8,.3),(2.45,.8,.3)],[.09]*4,g,5);tubo(m,[(1.25,2.4,-1.2),(1.25,2.95,-1.1),(.5,2.8,.25)],[.13,.1,.08],g,5)
    tubo(m,[(0,2.4,-1.45),(0,3.2,-1.6),(0,3.75,-1.25)],[.24,.2,.22],b);R=align(V(0,1,0),V(-.12,.42,1));P=[(0,.2),(.9,.34),(1.7,.72),(2.3,1.3),(2.62,1.95)]
    lathe(m,P,'x',b,(0,3.7,-1.3),R,seg=11,cap=(0,0));lathe(m,[(y+.05,r*.93) for y,r in P],'x',b*.55,(0,3.7,-1.3),R,seg=11,cap=(1,0));return static(m)
def cabeca():
    m=M();c=srgb('#57525c');P=[(0,2.7),(.45,2.35),(1.3,1.95),(2.7,1.65),(3.5,1.15),(3.9,.35)];lathe(m,P,'x',c,seg=10,cap=(0,1));lathe(m,[(.1,2.5),(2.6,1.4)],'x',c*.22,seg=10,cap=(0,1))
    r=lambda y:np.interp(y,*zip(*P))*1.0
    for a,ys,w in((.25,(.3,.9,1.5,2.1,2.8,3.3),.16),(-.75,(.2,.8,1.3,1.9,2.4),.13),(1.25,(1.,1.6,2.2,2.9),.12),(2.9,(.4,1.1,1.8,2.6),.14)):
        for s,co,e,q in((1.9,c*.15,0,1.012),(.8,srgb('#ffc24a'),1.15,1.03)):
            p=[V(r(y)*q*math.sin(a+.13*(-1)**i),y,r(y)*q*math.cos(a+.13*(-1)**i)) for i,y in enumerate(ys)];d=V(math.cos(a),0,-math.sin(a))*w*s
            for i in range(len(p)-1): u,v=(d*(.35 if j in(0,len(p)-1) else 1) for j in(i,i+1));m.quad(p[i]-u,p[i]+u,p[i+1]+v,p[i+1]-v,co,'x',e)
    return static(m)
def criatura(bracos=range(6),giro=0,R=4.6):
    """agarrada na frente de uma torre de meia largura R. bracos: quais aparecem; giro: cabeca"""
    m=M();c=srgb('#57525c');lathe(m,[(0,.9),(2,1.5),(5,1.1),(8,1.7),(11,2.3),(13,1.5),(14.2,.7)],'x',c,(0,8,1.6),seg=8,sz=.75)
    for i in range(6): box(m,(0,11+1.9*i,2.95+.1*i),(.5,1.1,.7),'x',c*1.2,rot('x',-12))
    for s in(-1,1): tubo(m,[(s*.8,8.6,1.4),(s*3.6,5.4,2.4),(s*3.4,1.2,.6),(s*3.9,.2,1.8)],[.75,.6,.45,.3],c*.95)
    for i in bracos:
        s=1 if i%2 else -1;k=i//2;y=20.2-3.1*k;e=V(s*(R+2.6+.5*k),y+3.2-2.6*k,1.2);p=V(s*(R+.7),y+.6-3.4*k,-R*.9)
        tubo(m,[(s*(1.5-.45*k),y,1.5),e,p],[.62,.45,.34],c*(1.08-.07*k))
        for f in(-1,0,1): tubo(m,[p,p+V(-s*.1,.9*f,-1.3),p+V(-s*1.5,1.3*f-.3,-2.3)],[.24,.18,.05],c*.85,4)
    return join(static(m),put(cabeca(),(0,21.6,1.9),giro,1.15))
def igreja():
    m=M();c=srgb('#6a6174');d=srgb('#3a4152');w=srgb('#3a2620');r=np.random.default_rng(4);box(m,(0,9,-9),(17,18,18),'x',c*.8)
    for i in range(12):
        for j in range(7):
            x0=max(-8.5,-8.5+2.7*j-1.35*(i%2));x1=min(8.5,-8.5+2.7*(j+1)-1.35*(i%2))
            if x1-x0>.3: box(m,((x0+x1)/2,.75+1.5*i,.1),(x1-x0-.08,1.42,.5),'x',c*r.uniform(.82,1.16))
    m.tri(V(-9.4,17.2,.3),V(9.4,17.2,.3),V(0,28.7,.3),c*.95,'x')
    for s in(-1,1): m.quad(V(s*9.6,17,1.2),V(0,28.8,1.2),V(0,28.8,-18.6),V(s*9.6,17,-18.6),d,'x');box(m,(s*8.7,7,.6),(1.6,14,2),'x',c*1.1);spike(m,(s*8.7,14,.6),(s*8.7,17,.6),1.1,'x',d)
    def arco(x,y,l,h,z,co,e=0): P=[(-l,0),(l,0),(l,h*.6),(l*.6,h*.85),(0,h),(-l*.6,h*.85),(-l,h*.6)];[m.tri(V(x,y+h*.4,z),V(x+a[0],y+a[1],z),V(x+b[0],y+b[1],z),co,'x',e) for a,b in zip(P,P[1:]+P[:1])]
    arco(0,0,2.5,7.4,.42,c*.55);arco(0,0,2.,6.7,.5,w);arco(0,10.4,2.5,10.2,.42,c*.5);arco(0,10.8,2.,9.3,.5,srgb('#ffb347'),.9)
    for x in(-.7,.7): box(m,(x,15,.56),(.22,8.4,.12),'x',w)
    for y in(13.2,15.8): box(m,(0,y,.56),(3.9,.22,.12),'x',w)
    X=13.6;box(m,(X,21,-4),(9,42,9),'x',c*.92)
    for y in(13,27,41.5): box(m,(X,y,-4),(10,1.2,10),'x',c*1.15)
    for i in range(26):
        for s,z in((0,.55),(1,0)): q=r.uniform(-3.2,3.2);y=1.5+1.5*i;box(m,(X+q,y,z+.02) if not s else (X+4.55,y,-4+q),(2.3,1.3,.14) if not s else (.14,1.3,2.3),'x',c*r.uniform(.8,1.12))
    arco(X,32,1.7,7,.72,srgb('#15131a'));lathe(m,[(42,7.4),(58,.2)],'x',d,(X,0,-4),seg=4);return static(m)
if __name__=='__main__':
    for n,q in(('vitrola',vitrola()),('criatura',criatura()),('igreja',igreja()),('criatura_3bracos',criatura((0,3,4),35))): np.savez_compressed(sys.argv[1]+f'/{n}.npz',T=q[0],C=q[1],E=q[2]);print(n,len(q[2]),np.ptp(q[0].reshape(-1,3),axis=0).round(1))