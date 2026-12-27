"""Thumbs de "Em Sekiro, quem paga pela sua morte?". uso: python3 scripts/3d/thumbs/sekiro.py <pasta de saida> [escala] [shorts|tiktok]"""
from base import *
from povo import morador
NEVE='#c3d0e6'
def telhado(m,o,w,d,h,beira=1.3,c='#2c3346',neve=True):
    """telhado japones: quatro aguas concavas, com os cantos virados para cima, e neve por cima"""
    o=V_(o);n=6
    def P(i,k,dy=0):   # i volta no contorno (0..4), k 0 beira .. 1 cumeeira
        q=1-k;e=q**1.55;x=(w/2+beira)*(.10+.90*q)+w*.24*(1-q);z=(d/2+beira)*q;s=[(-1,1),(1,1),(1,-1),(-1,-1)];a=int(i)%4;f=i-int(i);A,B=np.array(s[a],float),np.array(s[(a+1)%4],float);c_=A*(1-f)+B*f;canto=abs(2*f-1)**3
        return o+np.array([c_[0]*x,h*(1-e)+q*q*canto*.62*h*.45+dy,c_[1]*z])
    for i in range(4*6):
        a,b=i/6,(i+1)/6-1e-6
        for k in range(n):
            k0,k1=k/n,(k+1)/n;cc=srgb(c)*(1.15 if i%2 else .9);m.quad(P(a,k0),P(b,k0),P(b,k1),P(a,k1),cc,'x')
            if neve and k>=1: m.quad(P(a,k0,.16),P(b,k0,.16),P(b,k1,.16),P(a,k1,.16),srgb(NEVE),'x',v=.03)
        m.quad(P(a,0),P(b,0),P(b,0,-.22),P(a,0,-.22),srgb('#7a4030'),'x')
    box(m,o+[0,h+.12,0],(w*.62,.4,.5),'x',srgb('#20263a'))
V_=lambda p:np.array(p,float)
def casa_jp(w=8,d=6,h=4.6,andares=1,acesa=True,cor='#ffb04a',seed=0):
    m=M();l=M();y=0
    for a in range(andares):
        k=1-.2*a;W_,D_=w*k,d*k;box(m,(0,y+h/2,0),(W_,h,D_),'x',srgb('#6b4a38'));n=4
        for i in range(n):
            x=(i-(n-1)/2)*W_*.23;on=acesa and (i+seed)%4!=3;box(l if on else m,(x,y+h*.46,D_/2+.04),(W_*.20,h*.62,.1),'x',srgb(cor) if on else srgb('#38405a'))
            for q in(-1,0,1): box(m,(x+q*W_*.10,y+h*.46,D_/2+.12),(.10,h*.64,.08),'x',srgb('#2a1a18'))
            for q in(-.2,0,.2): box(m,(x,y+h*.46+q*h,D_/2+.12),(W_*.2,.08,.08),'x',srgb('#2a1a18'))
        for s in(-1,1): box(m,(s*W_/2,y+h/2,D_/2),(.35,h,.35),'x',srgb('#32201d'))
        telhado(m,(0,y+h,0),W_,D_,h*.62);y+=h*1.42
    return join(static(m),lum(static(l),1.5))
def torii(w=11,h=12.5):
    m=M();r=srgb('#c22a20');k=srgb('#241a22')
    for s in(-1,1): lathe(m,[(0,.85),(.9,.8)],'x',k,(s*w/2,0,0),seg=8);lathe(m,[(.9,.62),(h,.52)],'x',r,(s*w/2,0,0),rot('z',s*2.),seg=8)
    box(m,(0,h*.80,0),(w*1.12,.75,.6),'x',r);box(m,(0,h*.90,0),(.8,1.3,.5),'x',r);n=8
    for i in range(n):
        f=lambda u:np.array([u*w*.72,h+.9*abs(u)**2.6,0]);a,b=f(2*i/n-1),f(2*(i+1)/n-1)
        for dy,al,z,c in((0,.8,.55,r),(.62,.42,.75,k),(.98,.28,.7,srgb(NEVE))):
            p=[a+[0,dy,z],b+[0,dy,z],b+[0,dy+al,z],a+[0,dy+al,z]];q=[v-[0,0,2*z] for v in p];m.quad(*p,c,'x');m.quad(*q,c,'x');m.quad(p[0],p[1],q[1],q[0],c,'x');m.quad(p[3],p[2],q[2],q[3],c,'x')
    return static(m)
def lanterna(o,s=1.,acesa=1.,c='#ff8f35'):
    m=M();l=M();o=V_(o);pr=[(-.75,.34),(-.5,.58),(0,.70),(.5,.58),(.75,.34)];lathe(l,[(y*s,r*s) for y,r in pr],'x',srgb(c if acesa else '#5d6270'),o,seg=10)
    for y,r in((-.85,.36),(.85,.36)): lathe(m,[((y-.09)*s,r*s),((y+.09)*s,r*s)],'x',srgb('#1d1518'),o,seg=8)
    for y in(-.5,0,.5): lathe(m,[((y-.025)*s,(.72-.45*y*y)*s),((y+.025)*s,(.72-.45*y*y)*s)],'x',srgb('#8a3417' if acesa else '#3a3d48'),o,seg=10,cap=(0,0))
    lathe(m,[(.9*s,.03),(2.2*s,.03)],'x',srgb('#1d1518'),o,seg=4);return join(static(m),lum(static(l),1.75*acesa) if acesa else static(l))
def fio(P,r=.05,cor='#ff2a18',e=2.0,n=70,voltas=2.2,seed=0):
    """vida saindo de alguem: tres filetes de luz que se enrolam pela curva P e afinam no comeco, com centelhas"""
    from scipy.interpolate import CubicSpline
    P=np.array(P,float);c=CubicSpline(np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))],P);L=c.x[-1];m=M();k=srgb(cor);q=srgb('#ffb060');u=np.linspace(0,1,n);Q=c(u*L)
    for f in range(3):
        a=u*6.28*voltas+f*2.09+seed;am=(.26*np.sin(u*3.14)**.7)[:,None];X=Q+am*np.stack([np.cos(a),np.sin(a),np.sin(a*.7)],1)
        for i in range(n-1):
            d=X[i+1]-X[i];lg=np.linalg.norm(d);w=r*(.5+1.1*u[i])*(1.25 if f==0 else .8);lathe(m,[(0,w),(lg*1.1,w)],'x',k*(1-u[i]**2)+q*u[i]**2,X[i],align(np.array([0,1.,0]),d),seg=5,cap=(0,0))
    g=np.random.default_rng(seed)
    for j in range(26): z=g.random();o=c(z*L)+g.normal(0,.26,3);w=.035+.05*g.random();lathe(m,[(-1.6*w,0),(0,w),(1.6*w,0)],'x',q,o,seg=4,cap=(0,0))
    return lum(static(m),e)
def bola(o,r=.30):
    """a vida roubada, acesa na palma da mao"""
    m=M();lathe(m,[(-r,0),(-r*.6,r*.8),(0,r),(r*.6,r*.8),(r,0)],'x',srgb('#ffc27a'),o,seg=9,cap=(0,0));return lum(static(m),2.)
def tosse(nome,x,z,yaw,t,curva=13,s=1.):
    """um doente: curvado, o punho na boca e a outra mao na barriga"""
    P={'spine':(curva,0,0),'head':(4,0,0),'bob':-.12,'thighL':(-8,0,3),'thighR':(-4,0,-3),'shinL':(12,0,0),'shinR':(10,0,0)}
    q,I=morador(nome,P,expr('dor',ab=.42),(x,0,z),yaw,t,s,hand=(('R',(-.30,6.55,1.75)),('L',(.35,5.0,1.25))),maos={'R':'punho','L':'solta'},voz=.4)
    q=tint(q,'#8d93a8',.22);W=I['W'];Rp,bp=W['spine'];return q,I['g'](Rp@V_((0,5.9,.95))+bp)
def cena(F):
    semente(7);Q=[static(ground(NEVE,90,46,3,.16,9))]
    for x,z,y,a,s,w in((-11.5,-13,24,1,0,8.5),(11.5,-13,-24,1,1,8.5),(-14,-27,16,2,2,10),(14,-28,-16,2,0,10),(-6,-44,6,1,1,10),(7,-46,-6,2,3,10)): Q.append(put(casa_jp(w,6.5,4.8,a,True,'#ffab45',s),(x,0,z),y))
    Q.append(put(torii(15,F['torii']),(0,0,-20)));Q.append(moon(F['lua'],F['lua_r'],1.7))
    luz=[]
    for x,y,z,ac in F['lant']: Q.append(lanterna((x,y,z),1.15,ac)); luz+= [(x,y,z+1,1.9,.80,.24,5.)] if ac else []
    pt=[tosse(*a) for a in F['doentes']];Q+=[p for p,_ in pt]
    d=posed(F['pose'],F['face'],t=.7,wind=.32,hand=F['mao'],maos=F['dedos'],pulso=F['pulso'],fala=False);W=d[3];R,b=W['spine'];Q.append(d[:3]);ps=[palma(W,n,.52,.12)[0] for n in 'RL'];Q+=[bola(p) for p in ps]
    for i,((_,p),meio) in enumerate(zip(pt,F['meio'])): Q.append(fio([p,*meio,ps[i]],seed=i))
    Q.append(motes(1.3,300,(0,9,-6),(34,26,44),5,'#eef4ff',.05,-1,1.1,.4));Q.append(motes(.4,22,(0,8,8),(11,15,6),8,'#ffffff',.05,-1,1.1,.4))
    luz+=[(p[0],p[1]+.5,p[2]+.5,1.5,.42,.16,2.4) for p in ps]+[(2.5,11,9,1.25,.86,.56,9.)]+[(p[0]*.8,p[1]+1.5,p[2]+3.0,1.15,.72,.50,3.6) for _,p in pt]
    im=cam(join(*Q),F['eye'],F['at'],F['fov'],'neve',luz,(0,4,-6),26,sun=(-.5,.75,.45),sunc=(.42,.48,.74,.5),amb=((.09,.09,.15),(.15,.17,.28)),fog=((.055,.085,.20),.0165,(.008,.013,.045),1.0),expo=1.32,bloom=.55)
    y=np.linspace(0,1,pecas.H)[:,None,None];return (lente(im,.35)*(1-.45*np.clip(1-y/.36,0,1)**.8)).astype(np.uint8)
POSE={'bob':0,'spine':(3,0,0),'head':(1,-3,3),'thighL':(-4,0,4),'thighR':(4,0,-4)}
D=dict(pose=POSE,face=expr('medo',angL=-.5,angR=-.5),mao=(('R',(-1.55,5.15,2.0)),('L',(1.55,5.15,2.0))),dedos='aberta',pulso={'R':((-.25,.25,1),(.15,1,-.15)),'L':((.25,.25,1),(-.15,1,-.15))})
FMT=dict(
 shorts=dict(D,eye=(0,12.8,24),at=(0,7.6,0),fov=37,lua=(16,52,-120),lua_r=11,torii=17,lant=((-4.7,9.6,-9,1),(4.7,9.6,-9,1),(-9,13.5,-16,1),(9,13.5,-16,1),(-3.1,11,-17,0),(3.1,11,-17,0)),
  doentes=(('velho',-3.95,-5.0,16,.3),('avo',3.95,-5.0,-16,.9)),meio=([(-3.6,4.7,-1.2),(-2.9,4.3,1.2)],[(3.6,4.7,-1.2),(2.9,4.3,1.2)]),nome=250,palavra=440,faixa=1590),
 tiktok=dict(D,pose=dict(POSE,spine=(3,-9,0),head=(1,5,-4)),eye=(0,12.9,25.6),at=(0,7.75,0),fov=37,lua=(16,52,-120),lua_r=11,torii=17,lant=((-5.0,9.5,-9,1),(5.0,9.5,-9,1),(-9,13.5,-16,1),(9,13.5,-16,1),(-3.1,11,-17,0),(3.1,11,-17,0)),
  doentes=(('velho',-3.95,-5.0,16,.3),('avo',3.95,-5.0,-16,.9)),meio=([(-3.6,4.7,-1.2),(-2.9,4.3,1.2)],[(3.6,4.7,-1.2),(2.9,4.3,1.2)]),nome=338,palavra=502,alto=1.18,faixa=1498))
def monta(r):
    F=FMT[r];im=Image.fromarray(cena(F));im,_=letreiro(im,'SEKIRO',F['nome'],560,120,(255,226,160),(232,150,60),True,8)
    im,b=letreiro(im,'CULPADO',F['palavra'],960,300,(255,250,238),(255,186,96),False,12,0,(1,.2,.06),F.get('alto',1.3));print(r,'palavra',b)
    return faixa(im,('VOCÊ LEVANTA.','ELES ADOECEM.'),F['faixa'],96)
if __name__=='__main__':
    sd=sys.argv[1];e=float(sys.argv[2]) if len(sys.argv)>2 else 1.;os.makedirs(sd,exist_ok=True);tela_(2 if e==1 else 1.5,e);q=sys.argv[3:] or list(FMT);A={r:f'{sd}/thumb-{r}.png' for r in q}
    for r in q: monta(r).save(A[r])
    if e==1: simula(A,sd+'/simulacao-cortes.png')
