"""criatura com a cabeca fiel ao jogo: casulo em grade, muitos olhos, espinhos e tentaculos. Roda na copia do motor."""
import sys,os;sys.path.insert(0,os.getcwd());sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from pecas import M,box,lathe,spike,static,join,put,rot,srgb,align
from pecas_codigo import tubo,V
PELE='#454b5a'
def mangueira(m,P,r,c,seg=5):
    """tubo curvo sem emenda: cada anel e dividido com o seguinte"""
    P=np.array(P,float);T=np.gradient(P,axis=0);A=[[p+align(V(0,1,0),t)@V(q*np.sin(a),0,q*np.cos(a)) for a in np.linspace(0,2*np.pi,seg,endpoint=False)] for p,t,q in zip(P,T,r)]
    for a,b in zip(A,A[1:]):
        for i in range(seg): j=(i+1)%seg;m.quad(a[i],a[j],b[j],b[i],c,'x')
def cabeca(acesos=1.,semente=5):
    """origem no pescoco. acesos: 0 a 1, fracao dos olhos ja acesos (acendem um por um)"""
    m=M();r=np.random.default_rng(semente);c=srgb(PELE);N=9;L=8;O=V(0,.3,2.5)
    def P(u,f,k=1.): w=np.cos(f)*(1+.26*np.sin(f));return O+V(2.25*w*np.sin(u),3.7*np.sin(f),2.05*w*np.cos(u))*k
    F=np.radians(np.linspace(-66,70,L));no=[[(2*np.pi*(j+.5*(i%2))/N+r.uniform(-.19,.19),F[i]+r.uniform(-.1,.1)*(0<i<L-1)) for j in range(N)] for i in range(L)]
    lathe(m,[(3.7*np.sin(f)*.84,2.1*np.cos(f)*(1+.26*np.sin(f))*.84) for f in np.radians(np.linspace(-80,82,7))],'x',srgb('#141922'),O,seg=10,cap=(1,1))
    for i in range(L-1):
        for j in range(N):
            for q in(j,(j+(1 if i%2 else -1))%N):
                if 0<i<L-2 and r.random()<.13: continue
                tubo(m,[P(*no[i][j]),P(*no[i+1][q])],[r.uniform(.2,.4),r.uniform(.2,.4)],c*r.uniform(.75,1.2),5)
    for f,s in((F[-1],1),(F[0],-1)): lathe(m,[(0,1.05),(.42,.5)],'x',c*.9,P(0,f)*V(0,1,0)+V(0,-.1*s,O[2]),align(V(0,1,0),V(0,s,0)),seg=8,cap=(0,1))
    H=[(i,j) for i in range(1,L-1) for j in range(N)];H=[h for h in H if abs((2*np.pi*(h[1]+.5*(h[0]%2)+.5)/N+np.pi)%(2*np.pi)-np.pi)<1.95 and r.random()<.86];r.shuffle(H)
    for n,(i,j) in enumerate(H):
        u=2*np.pi*(j+.5*(i%2)+.5)/N;p=P(u,F[i],.83);d=P(u,F[i])-O;d=d/np.linalg.norm(d);R=align(V(0,1,0),d);u+=r.uniform(-.1,.1);q=r.uniform(.28,.68)*(.72+.28*np.cos(F[i]));a=n<acesos*len(H)
        z0=len(m.e);lathe(m,[(0,q),(q*.62,q*.78),(q*.95,q*.3)],'x',srgb('#ffd98a' if n%3 else '#f2b75a') if a else srgb('#4a4f58'),p,R,seg=7,cap=(0,1));m.e[z0:]=[.85 if a else 0]*(len(m.e)-z0)
        lathe(m,[(q*.9,q*.36),(q*1.07,q*.28)],'x',srgb('#1d130c'),p,R,seg=6,cap=(0,1))
    for _ in range(64):
        u=r.uniform(-np.pi,np.pi);f=r.uniform(-.15,1.35) if abs(u)>.9 else r.uniform(.75,1.35);p=P(u,f);d=p-O;d=d/np.linalg.norm(d)+V(0,.25,-.15);spike(m,p,p+d*r.uniform(.7,1.7),.075,'x',c*.6)
    for k in range(15):
        u=-2.2+4.4*k/14+r.uniform(-.12,.12);f=r.uniform(-1.15,-.75);p=P(u,f,.97);l=r.uniform(4.5,8.5);s,z=np.sin(u),np.cos(u);w=r.uniform(-.9,.9);a=r.uniform(1.6,4.2);Q=[p+V(s*a*t+w*np.sin(4.8*t),-l*(t-.16*a/4.2*t**3),(1.1+1.3*max(z,0))*t+.45*np.sin(5*t+k)) for t in np.linspace(0,1,8)]
        mangueira(m,Q,[.42,.34,.28,.23,.18,.13,.08,.02],c*r.uniform(.72,1.05))
    return static(m)
def criatura(bracos=range(6),giro=0,R=4.6,acesos=1.,inclina=10):
    """agarrada na frente de uma torre de meia largura R. bracos: quais aparecem; giro e inclina: cabeca; acesos: olhos"""
    m=M();c=srgb(PELE);r=np.random.default_rng(3);lathe(m,[(0,.9),(2,1.5),(5,1.1),(8,1.7),(11,2.3),(13,1.5),(14.2,.9)],'x',c,(0,8,1.6),seg=8,sz=.75)
    for i in range(6): box(m,(0,11+1.9*i,2.95+.1*i),(.5,1.1,.7),'x',c*1.25,rot('x',-12))
    tubo(m,[(0,20.6,1.5),(0,21.8,2.6),(0,22.,3.6)],[1.15,1.,.9],c*.9)
    for _ in range(26): p=V(r.uniform(-1.6,1.6),r.uniform(15,21.5),2.4);spike(m,p,p+V(p[0]*.45,r.uniform(.3,1.2),r.uniform(.6,1.5)),.08,'x',c*.6)
    for s in(-1,1): tubo(m,[(s*.8,8.6,1.4),(s*3.6,5.4,2.4),(s*3.4,1.2,.6),(s*3.9,.2,1.8)],[.75,.6,.45,.3],c*.95)
    for i in bracos:
        s=1 if i%2 else -1;k=i//2;y=20.2-3.1*k;e=V(s*(R+2.6+.5*k),y+3.2-2.6*k,1.2);p=V(s*(R+.7),y+.6-3.4*k,-R*.9)
        tubo(m,[(s*(1.5-.45*k),y,1.5),e,p],[.62,.45,.34],c*(1.08-.07*k))
        for f in(-1,-.5,0,.5,1): tubo(m,[p,p+V(-s*.1,1.1*f,-1.3),p+V(-s*1.7,1.6*f-.3,-2.5)],[.22,.16,.04],c*.85,4)
    return join(static(m),put(cabeca(acesos),(0,22.3,2.6),s=1.12,R=rot('y',giro)@rot('x',inclina)))
if __name__=='__main__':
    o=sys.argv[1]
    for n,q in(('criatura_jogo',criatura()),('cabeca_jogo',cabeca())): np.savez_compressed(o+f'/{n}.npz',T=q[0],C=q[1],E=q[2]);print(n,len(q[2]),np.ptp(q[0].reshape(-1,3),axis=0).round(1))