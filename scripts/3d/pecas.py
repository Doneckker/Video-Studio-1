"""Pecas dos videos 3D: malhas, fogo, luz, cenarios, personagens originais, poses e textos grandes.
Tudo aqui serve para qualquer video; o que e de um video so fica em cenas/<slug>.py. Ver catalogo.png."""
import sys,math,json,subprocess,os,re,numpy as np
from PIL import Image,ImageDraw,ImageFont
from eng import *;from don import *
import don
from functools import wraps
from zlib import crc32
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'));FPS=30
sm=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
mix=lambda a,b,k:np.array(a,float)*(1-k)+np.array(b,float)*k
def static(m): return np.array(m.t),np.array(m.c),np.array(m.e,float)
def join(*a): a=[q for q in a if q is not None and len(q[2])];return [np.concatenate([q[i] for q in a]) for i in range(3)]
def put(q,o=(0,0,0),yaw=0,s=1,R=None): return (q[0]*s)@(rot('y',yaw) if R is None else R).T+np.array(o,float),q[1],q[2]
def tint(q,c,k,e=None):
    g=q[1].mean(1,keepdims=True)*1.5*srgb(c)*1.6;return q[0],q[1]*(1-k)+g*k,(q[2] if e is None else np.full(len(q[2]),e))
rg=np.random.default_rng(12)
def semente(n):
    """reinicia os sorteios de rocha, pilar e cor; use no comeco de todo cenario"""
    global rg;rg=np.random.default_rng(n);don.rng=np.random.default_rng(n);return rg
def ground(c,ext=60,n=44,seed=1,amp=.28,flat=4,slope=0):
    r=np.random.default_rng(seed);u=np.linspace(-1,1,n);xs=np.sign(u)*np.abs(u)**1.5*ext;g=np.zeros((n,n,3));m=M()
    for i in range(n):
        for k in range(n):
            d=math.hypot(xs[i],xs[k]);j=(ext/n)*.22*min(1,d/20);g[i,k]=[xs[i]+r.uniform(-j,j),-.02+(r.uniform(-amp,amp)-amp)*min(1,d/flat)*(1+d/30)+slope*xs[k],xs[k]+r.uniform(-j,j)]
    for i in range(n-1):
        for k in range(n-1): m.quad(g[i,k],g[i+1,k],g[i+1,k+1],g[i,k+1],srgb(c),'x',v=.13)
    return m
def unico(f):
    """faz a malha uma vez so e com sorteio proprio: a peca sai igual em qualquer cena, ordem ou processo"""
    g={}
    @wraps(f)
    def h(*a,**k):
        global rg
        c=(a,tuple(sorted(k.items())))
        if c not in g: v=rg,don.rng;semente(crc32(repr((f.__name__,c)).encode()));g[c]=f(*a,**k);rg,don.rng=v
        return g[c]
    return h
def rock(m,o,s,c='#4a4348'): lathe(m,[(-.3*s,s),(.25*s,s*rg.uniform(.75,1)),(.65*s,s*rg.uniform(.3,.6))],'x',srgb(c),o,eul(rg.uniform(-14,14),rg.uniform(0,360),rg.uniform(-14,14)),seg=6,sx=rg.uniform(.7,1.2),sz=rg.uniform(.7,1.1))
def pillar(m,o,h,r=1.3,c='#6a6068',lean=0):
    R=eul(lean,rg.uniform(0,45),lean*.6);lathe(m,[(0,r*1.4),(.8,r*1.4),(.8,r*1.1),(1.2,r)],'x',srgb(c),o,R,seg=8);y=1.2
    while y<h: k=min(h,y+rg.uniform(2,3.2));q=r*rg.uniform(.92,1.02);lathe(m,[(y,q),(k-.12,q),(k,q*.93)],'x',srgb(c),o,R,seg=8);y=k
    rock(m,np.array(o)+[r*2,.2,r],r*.7,c)
def flame(o,t,s=1):
    if s<.03: return None
    m=M()
    for k,(c,e,w,h) in enumerate((('#d8380c',1.7,.85,2.5),('#ff8a1e',2.2,.58,1.9),('#ffe08a',2.8,.32,1.2))):
        for a in range(4 if k<2 else 2):
            q=a*1.7+k;x,z=.42*w*math.cos(q),.42*w*math.sin(q);hh=h*s*(.75+.25*math.sin(t*9+a*2.1+k)+.1*math.sin(t*17+a));b=np.array(o)+[x*s,0,z*s];tp=b+[.25*s*math.sin(t*6+a+k)-x*.5*s,hh,-z*.4*s]
            r=[b+[w*.6*s*math.cos(i*math.pi*2/5+a),.35*hh,w*.6*s*math.sin(i*math.pi*2/5+a)] for i in range(5)];cc=srgb(c)
            for i in range(5): m.tri(b,r[i],r[(i+1)%5],cc,'x',e);m.tri(r[i],r[(i+1)%5],tp,cc*(.85+.1*(i%3)),'x',e)
    return static(m)
def motes(t,n,c0,size,seed,c='#ff8a30',sz=.05,up=1.6,e=2.6,drift=.4):
    r=np.random.default_rng(seed);T=[];h=size[1]
    for i in range(n):
        p=r.uniform(-.5,.5,3)*size;y=(p[1]+h/2+t*up*r.uniform(.5,1.2))%h
        q=np.array([c0[0]+p[0]+drift*math.sin(t*1.7+i),c0[1]-h/2+y,c0[2]+p[2]+drift*.7*math.cos(t*1.3+i)]);s=sz*r.uniform(.6,1.4);a=t*4+i
        T.append([q+[s*math.cos(a+j),s*math.sin(a+j),.3*s*(j==2)] for j in(0,2,4)])
    return np.array(T),np.tile(srgb(c),(n,1)),np.full(n,float(e))
def burst(o,t,n=60,c='#ffb050',seed=1,v=14,sz=.16,life=.9):
    if t<0 or t>life: return None
    r=np.random.default_rng(seed);T=[]
    for i in range(n):
        d=r.normal(size=3);d[1]=abs(d[1])+.3;d/=np.linalg.norm(d);q=np.array(o)+d*v*r.uniform(.3,1)*t+[0,-14*t*t,0];s=sz*(1-t/life)*r.uniform(.6,1.8);T.append([q+s*np.array([math.cos(a+i),math.sin(a+i),0]) for a in(0,2,4)])
    return np.array(T),np.tile(srgb(c),(n,1)),np.full(n,3.)
def giant(t,arm=None):
    """cavaleiro colossal original; arm = angulo do golpe (170 erguido, 55 no chao)"""
    don.rng=np.random.default_rng(7);m=M();a,b,c=srgb('#3b3f4d'),srgb('#565c6e'),srgb('#23283a');br=.25*math.sin(t*1.1)
    for s in(-1,1):
        lathe(m,[(0,1.6),(1.2,1.5),(1.3,1.15),(6.4,1.45),(6.9,1.75),(7.6,1.3),(13,1.9)],'x',a,(s*2.3,0,s*.7),seg=7);box(m,(s*2.3,.6,-1.6+s*.7),(2.4,1.2,4.2),'x',b,tap=(.8,.6),shift=(0,.6))
    lathe(m,[(9.8,4.2),(12.5,2.8),(14,2.5),(19,4.1),(21.4,4.0),(23,1.8)],'x',a,(0,br,0),seg=9,sz=.68);lathe(m,[(8.2,4.7),(12.8,2.95)],'x',c,(0,br,0),seg=11,sz=.75,cap=(0,0))
    lathe(m,[(22,2.6),(23.6,2.2),(25.6,1.95),(26.9,1.35),(27.7,.4)],'x',c,(0,br,-.7),rot('x',-13),seg=8);lathe(m,[(20.6,4.6),(22.4,3.8),(23.6,2.4)],'x',c,(0,br,0),seg=9,sz=.8,cap=(0,0))
    for s in(-1,1):
        sw=s<0 and arm is not None;q=eul(arm if sw else 0,0,s*(9 if s>0 else (2 if sw else 16)));o=np.array([s*4.7,21.2+br,0])
        lathe(m,[(-2.6,2.3),(-1.4,2.4),(.4,1.9),(1.2,.4)],'x',b,o,q,seg=8);lathe(m,[(-6.6,1.05),(-1,1.3)],'x',a,o,q,seg=7);o2=o+q@np.array([0,-6.6,0])
        q2=eul(arm+6,0,2) if sw else eul((4+5*math.sin(t*1.3)) if s>0 else 26,0,s*(-4 if s>0 else 6))
        lathe(m,[(-6,.95),(-.8,1.45),(.3,1.5)],'x',b,o2,q2,seg=7);h=o2+q2@np.array([0,-6.6,0]);box(m,h,(1.5,1.7,1.6),'x',c,q2)
        if s<0:
            R=eul(arm*1.35-42,0,0) if sw else eul(62,-24,0);f=lambda x,y,z:h+R@np.array([x,y,z])
            for z in(-1,1): m.quad(f(-1.1,-2,z*.3),f(1.1,-2,z*.3),f(.8,-15,z*.25),f(-.8,-15,z*.25),srgb('#7d8698'),'x');m.tri(f(-.8,-15,z*.25),f(.8,-15,z*.25),f(0,-17,0),srgb('#98a2b5'),'x')
            box(m,f(0,-1.8,0),(4.6,.7,1),'x',b,R);lathe(m,[(-1.8,.32),(2.6,.32)],'x',c,h,R,seg=6)
    for i in range(12):
        u0,u1=i/6-1,(i+1)/6-1;g=lambda u,v:np.array([u*(3.8+3.6*v),22-15*v+br,2.2+3.2*v-1.8*u*u*(1-v)+.5*math.sin(t*1.6+u*4-v*3)*v])
        for k in range(4): m.quad(g(u0,k/4),g(u1,k/4),g(u1,(k+1)/4),g(u0,(k+1)/4),c,'x',v=.12)
        m.tri(g(u0,1),g(u1,1),g((u0+u1)/2,1.2+.2*(i%2)),c,'x')
    for s in(-1,1): box(m,(s*.75,23.9+br,-8.35),(.85,.34,.5),'x',srgb('#ff4a22'),rot('z',s*14))
    T,C,E=static(m);E[-24:]=6;return T*1.12,C,E
def wanderer(robe='#4c4a50',skin='#7d756c',eye=None,seed=0,sit=False,hood=True,scarf=None):
    """pessoa encapuzada generica"""
    don.rng=np.random.default_rng(seed);m=M();c,k=srgb(robe),srgb(skin);y=-2.4 if sit else 0
    if sit:
        lathe(m,[(0,1.7),(1.1,1.55),(2.0,1.2)],'x',c,seg=9,sz=1.15)
        for s in(-1,1): box(m,(s*.6,1.75,1.3),(.85,.8,2.2),'x',c);box(m,(s*.6,.85,2.2),(.62,1.7,.62),'x',c*.8);box(m,(s*.6,.15,2.5),(.7,.3,1.2),'x',c*.5)
    else:
        lathe(m,[(.15,1.35),(2.2,1.1),(4.6,.85)],'x',c,seg=9,sz=.8)
        for i in range(9): a=i*2*math.pi/9;m.tri(np.array([1.36*math.sin(a),.2,1.08*math.cos(a)]),np.array([1.36*math.sin(a+.7),.2,1.08*math.cos(a+.7)]),np.array([1.45*math.sin(a+.35),-.3 if i%2 else .05,1.15*math.cos(a+.35)]),c*.8,'x')
    R=rot('x',16 if sit else 9);o=(0,4.4+y,0);F=lambda p:np.array(o)+R@np.array(p,float)
    lathe(m,[(-.3,.95),(1.3,1.15),(2.1,1.0),(2.5,.5)],'x',c*1.05,o,R,seg=9,sz=.72)
    if scarf: lathe(m,[(1.8,1.25),(2.2,1.2),(2.6,.8)],'x',srgb(scarf),o,R,seg=9,sz=.85)
    lathe(m,[(2.4,.6),(2.9,.95),(3.6,1.0),(4.3,.75),(4.6,.2)],'x',k,F((0,-.05,.1))-F((0,0,0))+np.array(o),R,seg=9)
    if hood: 
        for i in range(8):
            a,b=math.radians(48+i*33),math.radians(81+i*33);P=lambda r,h,a:F((r*math.sin(a),h,r*math.cos(a)))
            m.quad(P(1.25,2.3,a),P(1.25,2.3,b),P(1.22,3.7,b),P(1.22,3.7,a),c*.75,'x');m.quad(P(1.22,3.7,a),P(1.22,3.7,b),F((0,5.1,-.35)),F((0,5.1,-.35)),c*.75,'x')
        m.tri(F((.93,3.7,.82)),F((-.93,3.7,.82)),F((0,5.1,-.35)),c*.8,'x')
    else: lathe(m,[(3.6,1.08),(4.2,1.0),(4.8,.3)],'x',srgb('#3a2a20'),o,R,seg=8)
    for s in(-1,1):
        S=F((s*1.05,1.75,.1));q=eul(-38 if sit else -10,0,s*9);lathe(m,[(-2.6,.24),(-1.2,.36),(.2,.42)],'x',c,S,q,seg=6);box(m,S+q@np.array([0,-2.8,0]),(.34,.5,.4),'x',k,q)
    n=len(m.t)
    for s in(-1,1): box(m,F((s*.36,3.4,1.08)),(.22,.2,.08) if hood else (.17,.30,.08),'x',srgb(eye or '#1a1412'),R)
    n2=len(m.t)
    if not hood:
        for x,y in((-.22,2.98),(0,2.93),(.22,2.98)): box(m,F((x,y,1.07)),(.24,.07,.08),'x',srgb('#4a1a14'),R@rot('z',(x>0)*18-(x<0)*18))
        for q in(-1,1): box(m,F((q*.36,3.68,1.06)),(.36,.08,.1),'x',srgb('#3a2a20'),R)
    T,C,E=static(m)
    if eye: E[n:n2]=3
    return T,C,E
def car():
    m=M();c=srgb('#3f6f8f');box(m,(0,1.5,0),(4.2,1.5,9),'x',c,tap=(.95,.97));box(m,(0,3.0,-.5),(3.8,1.6,5),'x',srgb('#1d2733'),tap=(.82,.62));box(m,(0,3.85,-.5),(3.1,.16,3.1),'x',c)
    for s in(-1,1):
        for z in(-2.7,2.7): lathe(m,[(-.35,.9),(.35,.9)],'x',srgb('#15141a'),(s*2.05,.85,z),rot('z',90),seg=9)
    n=len(m.t)
    for s in(-1,1): box(m,(s*1.45,1.7,4.45),(.7,.45,.12),'x',srgb('#fff0c0'))
    k=len(m.t)
    for s in(-1,1): box(m,(s*1.5,1.8,-4.45),(.7,.35,.12),'x',srgb('#ff2a18'))
    T,C,E=static(m);E[n:k]=4;E[k:]=2.5;return T,C,E
def slab(o,sz,c,e=0,R=I): m=M();box(m,o,sz,'x',srgb(c),R);q=static(m);q[2][:]=e;return q
# ---- cenarios
m=ground('#4b3a35',44,34,2)
for a in range(9): q=a*math.pi*2/9;rock(m,(2.9+1.25*math.cos(q),.1,2.2+1.25*math.sin(q)),.42,'#5a5055')
for a in(0,60,120): box(m,(2.9,.42,2.2),(.38,.38,2.3),'x','wood',eul(14,a,0))
for x,z,h in((-6.5,-7,9),(-1,-13,13),(6.5,-9,7),(11,-15,14),(-12,-14,11),(-15,4,9),(14,3,10),(-10,13,8),(9,14,11)): pillar(m,(x,-.4,z),h)
for i in range(14): rock(m,(rg.uniform(-13,13),-.1,rg.uniform(-13,-4)),rg.uniform(.3,1))
lathe(m,[(-2.2,.75),(2.2,.75)],'x','wood',(-.9,.7,-1.1),rot('z',90),seg=8)
CAMP=static(m)
m=ground('#3e434f',95,50,5,.35,7)
for z in range(-24,46,9):
    for s in((-1,1) if z<8 else (-1,)): pillar(m,(s*(9.5+rg.uniform(-.8,1.6)),-.6,z+rg.uniform(-2,2)),rg.uniform(5,17),1.5,'#59606e',rg.uniform(-5,5))
for i in range(40): x=rg.uniform(-26,26);x+=math.copysign(4,x);rock(m,(x,-.3,rg.uniform(-20,46)),rg.uniform(.3,1.5),'#4d5361')
RUIN=static(m)
GREY=static(ground('#4a474b',70,40,8,.2,6))
SL=.17;SNOW=static(ground('#b9c6dc',80,44,9,.18,5,SL));m=M()
for i in range(26):
    x=rg.uniform(8,30)*(1 if i%4==0 else -1);z=rg.uniform(30,46) if x>0 else rg.uniform(-24,40);h=rg.uniform(7,13);lathe(m,[(0,.4),(h*.3,.4)],'x','wood',(x,SL*z-.5,z),seg=5)
    for k in range(3): lathe(m,[(h*(.2+.25*k),h*(.27-.06*k)),(h*(.52+.25*k),.05)],'x',srgb('#33505a' if k%2 else '#d5e0ee'),(x,SL*z-.5,z),seg=7)
TREES=static(m)
def moon(o=(25,46,120),r=19,e=2.6):
    m=M();o=np.array(o,float);k=srgb('#cfdcf2')
    for i in range(24): a,b=i*math.pi/12,(i+1)*math.pi/12;m.tri(o,o+r*np.array([math.cos(a),math.sin(a),0]),o+r*np.array([math.cos(b),math.sin(b),0]),k,'x',2)
    T,C,E=static(m);return T,C,np.full(len(E),e)
MOON=moon();CAR=car()
VAZ=[wanderer(c,'#8a8078',None,i) for i,c in enumerate(('#55525a','#4a4d4a','#5c5048','#474a57'))]
SIT=wanderer('#46505e','#b98d6a',None,3,True);LOST=wanderer('#46505e','#8a8078','#ff5a2a',3);LIVE=wanderer('#9a3a2a','#e0a070',None,5,False,False,'#d8a032');DEAD=wanderer('#55525a','#8a8078',None,5,False,False,'#4c484c')
HELP=[wanderer(c,'#e0a878',None,i+9,False,True,s) for i,(c,s) in enumerate((('#8f3b2e','#d8a032'),('#2f5f55','#c9c2b0'),('#6a4a80','#d86a3a')))]
G=dict(
 fogo=dict(sun=(-.6,.8,-.35),sunc=(.42,.48,.75,.5),amb=((.10,.06,.05),(.10,.11,.18)),fog=((.030,.018,.020),.030,(.016,.018,.036),.8),expo=1.25,bloom=.55),
 lua=dict(sun=(.25,.62,.8),sunc=(.62,.72,1.0,.75),amb=((.07,.07,.10),(.17,.20,.30)),fog=((.135,.175,.25),.0135,(.030,.042,.085),.95),expo=1.35,bloom=.5),
 cara=dict(sun=(-.6,.6,.5),sunc=(.70,.78,1.0,.6),amb=((.10,.10,.14),(.18,.20,.30)),fog=((.10,.13,.19),.028,(.030,.042,.085),.95),expo=1.35,bloom=.5),
 cinza=dict(sun=(.4,.8,-.5),sunc=(.62,.60,.62,.6),amb=((.08,.08,.09),(.20,.20,.23)),fog=((.17,.165,.175),.034,(.06,.058,.066),.9),expo=1.2,bloom=.4),
 breu=dict(sun=(-.4,.7,-.6),sunc=(.30,.32,.45,.9),amb=((.02,.015,.02),(.05,.045,.06)),fog=((.012,.008,.010),.03,(.004,.003,.006),.8),expo=1.3,bloom=.8),
 neve=dict(sun=(-.5,.7,-.3),sunc=(.45,.55,.85,.4),amb=((.14,.16,.22),(.22,.26,.38)),fog=((.20,.25,.36),.021,(.07,.09,.16),.9),expo=1.25,bloom=.55))
W=H=SS=0
def cam(q,eye,at,fov,mood,fires=(),cen=(0,4,0),ext=20,shake=0,t=0,**k):
    eye=olhar(eye,at);z=USO[-1] if USO else None;a=dict(G[z.clima if z and z.clima else mood]);a.update(k);
    if z and z.com: q,fires=z.com(z,q,fires)
    s=np.array([math.sin(t*61),math.cos(t*53),math.sin(t*47)])*shake
    return render(*q,W,H,np.array(eye,float)+s,np.array(at,float)+s*.7,fov,fires=fires,ext=ext,cen=cen,ss=SS,**a)
FIRE=lambda t,k=1:[(2.9,2.2,2.6,3.1*k*(1+.13*math.sin(t*11)+.08*math.sin(t*23+1)),1.35*k,.42*k,5.2)]
def idle(t,**k):
    b=.05*math.sin(t*2.6);d={'bob':b,'head':(-2+2*math.sin(t*1.2),6*math.sin(t*.7),2*math.sin(t*.9)),'armL':(-4,0,5+b*20),'armR':(-4,0,-5-b*20),'foreL':(-16,0,0),'foreR':(-16,0,0)};d.update(k);return d
def walk(ph,am=1,**k):
    L,Rr=math.sin(ph),math.sin(ph+math.pi);kn=lambda p:am*(8+34*max(0,math.cos(p)))
    d={'bob':-.10*am*abs(math.cos(ph))-.03,'hips':(0,5*L*am,0),'spine':(4*am,-7*L*am,0),'head':(-4,0,0),'thighL':(-27*L*am,0,0),'thighR':(-27*Rr*am,0,0),'shinL':(kn(ph),0,0),'shinR':(kn(ph+math.pi),0,0),'footL':(-7*am,0,0),'footR':(-7*am,0,0),'armL':(24*L*am,0,5),'armR':(24*Rr*am,0,-5),'foreL':(-24,0,0),'foreR':(-24,0,0)};d.update(k);return d
def stance(am=1,low=0,**k):
    d={'bob':-.45*am-low,'spine':(8*am,-14*am,0),'head':(-6,12*am,0),'thighL':(-38*am-low*14,0,8),'shinL':(38*am+low*22,0,0),'thighR':(20*am-low*8,0,-10),'shinR':(26*am+low*22,0,0),'footR':(-14*am,0,0)};d.update(k);return d
def sitp(t,**k):
    d={'bob':-3.05+.03*math.sin(t*2),'spine':(10,0,0),'head':(6+2*math.sin(t*.8),14,0),'thighL':(-78,0,7),'thighR':(-78,0,-7),'shinL':(74,0,0),'shinR':(74,0,0),'armL':(-28,0,3),'armR':(-28,0,-3),'foreL':(-42,0,0),'foreR':(-42,0,0)};d.update(k);return d
GUARD=((-.05,4.75,1.55),(-.12,.80,.55))
def DN(*a,**k):
    """malha do Donecker. Numa cena emprestada com usa(ator=...), quem entra no lugar dele vem de la"""
    if USO and USO[-1].ator:
        s=USO[-1];s.n+=1;q=s.ator(s,s.n-1,*a,**k)
        if q is not None: return q
    return posed(*a,**k)[:3]
def figurante(i,q,*a,**k):
    """put() de um figurante que usa(ator=...) pode trocar; no ator, o numero dele chega como 'f0', 'f1'..."""
    if USO and USO[-1].ator:
        s=USO[-1];x=s.ator(s,f'f{i}',q,*a,**k)
        if x is not None: return x
    return put(q,*a,**k)
def fallpose(k): return {'root':(-86*k,0,0),'armL':(-60*k,0,50*k),'armR':(-60*k,0,-50*k),'thighL':(-20*k,0,0),'shinL':(35*k,0,0),'head':(-14*k,0,0)}
# ---- tempo da fala, luz e fogo
FALAS={}   # cena -> [(palavra sem pontuacao, inicio, fim)], preenchido por timeline()
def em(cena,pref,n=0,fim=False):
    """segundo, dentro da cena, em que a n-esima palavra que comeca com pref e falada"""
    if USO and USO[-1].cena==cena: return USO[-1].quando(pref,n,fim)
    return _em(cena,pref,n,fim)
def _em(cena,pref,n=0,fim=False):
    q=[w for w in FALAS.get(cena,[]) if w[0].startswith(pref)]
    if not q and cena in FALAS: raise ValueError(f'cena "{cena}": nenhuma palavra da fala comeca com "{pref}"')
    return q[min(n,len(q)-1)][2 if fim else 1] if q else 0
def em_(c):
    """atalho: e=em_('cena'); e('fogo'), e('fogo',1), e('fogo',fim=True)"""
    return lambda p,n=0,fim=False:em(c,p,n,fim)
# ---- cenas prontas: reaproveitar em outro video uma cena que ja existe
PLANOS={}  # cena -> f, som, titulos, emo, video de origem, dur e fr (momento -> fracao da duracao); preenchido por film.carrega
USO=[]     # cena emprestada que esta sendo desenhada
class usa:
    """cena ja feita, com camera, acao, luz e som, dentro de outro video. Em SC:
      'caminhos':usa('escolha',acender='ficar',ou='partir',jogo=.8,textos={'ACENDER':'FICAR','DEIXAR APAGAR':'PARTIR'},giro=12,perto=1.1)
    Cada momento (lista em planos/README.md) recebe o comeco da palavra nova que dispara a acao, (palavra, repeticao, fim)
    ou uma fracao da cena, de 0 a 1. O que nao for dito fica na mesma proporcao da cena original.
    textos: troca os textos grandes; {} mantem os originais e None (padrao) nao mostra nenhum. giro (graus) e perto mudam a camera.
    ator(s,n,pose,rosto,lugar,giro,**k): poe outra malha no lugar do n-esimo Donecker da cena (com a mesma pose, por exemplo um morador()) ou do
    figurante 'f0', 'f1'...; None deixa como esta. com(s,malha,luzes): acrescenta coisas e luzes a cena pronta. clima: troca o clima. alto=(a,b): sobe a camera, de a no comeco ate b no fim. Em s: u, D e t."""
    def __init__(s,cena,textos=None,giro=0,perto=1,ator=None,com=None,clima=None,alto=(0,0),**m): s.ator,s.com,s.clima,s.alto,s.n,s.u,s.t=ator,com,clima,alto,0,0,0;s.chave,s.cena,s.textos,s.giro,s.perto,s.m,s.nome,s.D=cena,cena.split('/')[-1],textos,giro,perto,m,None,1   # 'video/cena' quando o nome se repete
    def liga(s,nome):
        if s.chave not in PLANOS: raise ValueError(f'"{nome}" usa a cena "{s.chave}", que nao existe (ver planos/README.md)')
        s.nome,s.p=nome,PLANOS[s.chave];x=set(s.m)-set(s.p['fr'])
        if x: raise ValueError(f'"{nome}": a cena "{s.cena}" nao tem o momento {", ".join(sorted(x))}. Momentos: {", ".join(s.p["fr"]) or "nenhum"}')
        return s
    def quando(s,pref,n=0,fim=False):
        k=pref+(f'_{n}' if n else '')+('_fim' if fim else '');v=s.m.get(k,s.p['fr'].get(k,0))
        return v*s.D if isinstance(v,(int,float)) else _em(s.nome,*((v,) if isinstance(v,str) else v))
    def tempos(s,D):
        """[(momento, segundo)] na ordem da cena original"""
        s.D=D;L=[]
        for k in sorted(s.p['fr'],key=s.p['fr'].get): q=re.fullmatch(r'(.+?)(?:_(\d+))?(_fim)?',k);L.append((k,s.quando(q[1],int(q[2] or 0),bool(q[3]))))
        return L
    def _faz(s,f,D,*a):
        s.D=D;USO.append(s)
        try: return f(*a)
        finally: USO.pop()
    def __call__(s,u,D,t): s.n,s.u,s.t=0,u,t;return s._faz(s.p['f'],D,u,D,t)
    def som(s,d): return s._faz(s.p['som'],d,d) if s.p['som'] else []
    def titulos(s,a,name,u,D,t): return a if s.textos is None or not s.p['titulos'] else s._faz(s.p['titulos'],D,a,s.cena,u,D,t)
def olhar(eye,at):
    """camera da cena emprestada: gira em volta do alvo e chega perto"""
    if not USO or (USO[-1].giro==0 and USO[-1].perto==1 and USO[-1].alto==(0,0)): return eye
    a=np.array(at,float);e=a+(np.array(eye,float)-a)@rot('y',USO[-1].giro).T/USO[-1].perto;a_,b_=USO[-1].alto;e[1]=max(e[1]+a_+(b_-a_)*sm(USO[-1].u/USO[-1].D),.6);return e
def rampa(u,a,b): return sm((u-a)/(b-a)) if a!=b else float(u>=a)
def pm(a,b,k): return {j:(a.get(j,0)*(1-k)+b.get(j,0)*k if j=='bob' else tuple(mix(a.get(j,(0,0,0)),b.get(j,(0,0,0)),k))) for j in set(a)|set(b)}
def clima(a,b,k):
    f=lambda x,y:x*(1-k)+y*k if isinstance(x,(int,float)) else tuple(f(p,q) for p,q in zip(x,y));return {q:f(G[a][q],G[b][q]) for q in G[a]}
def eixos(eye,at): f=np.array(at,float)-np.array(eye,float);f/=np.linalg.norm(f);r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);return f,r,np.cross(r,f)
def proj(eye,at,fov,P):
    f,r,u=eixos(eye,at);d=np.atleast_2d(np.array(P,float))-np.array(eye,float);z=np.maximum(d@f,.1);k=H/2/math.tan(math.radians(fov)/2);return np.stack([W/2+k*(d@r)/z,H/2-k*(d@u)/z],1)
def clarao(im,pol,c,a,bl):
    """soma luz em forma de poligono (pontos na tela), com borda suave"""
    q=8;m=np.zeros((H//q,W//q),np.float32);cv2.fillPoly(m,[np.round(np.array(pol)/q*16).astype(np.int32)],1.,cv2.LINE_AA,4);m=cv2.GaussianBlur(m,(0,0),max(.6,bl*W/1080/q));m=cv2.resize(m,(W,H))[...,None]*a
    return np.clip(im+(255-im)*m*np.array(c,np.float32),0,255).astype(np.uint8)
def lente(im,v=.42):
    y,x=np.mgrid[0:H,0:W].astype(np.float32);d=((x/W-.5)/.72)**2+((y/H-.47)/.66)**2;return (im*(1-v*np.clip(d-.25,0,1))[...,None]).astype(np.uint8)
def fogo(P,t,s=.5,alt=1.5,vel=1.35,seed=0,vento=0,cor=1.,bal=.18):
    """labaredas low poly que nascem nos pontos P, sobem e somem. s pode ser um valor por ponto"""
    P=np.atleast_2d(np.array(P,float));n=len(P);s=np.broadcast_to(np.array(s,float),(n,));r=np.random.default_rng(seed);a=r.uniform(0,1,(n,5));ph=(t*vel*(.7+.6*a[:,0])+a[:,1])%1
    z=s*(.65+.7*a[:,2])*np.clip(ph*7,0,1)*(1-ph)**.75;k=z>.03
    if not k.any(): return None
    P,ph,z,a,s=P[k],ph[k],z[k],a[k],s[k];n=len(P);w=6.28*a[:,3];c=P+np.stack([bal*np.sin(t*7+w)*ph+vento*ph*ph*alt,ph*alt*(s/.5)**.6,bal*np.cos(t*5.3+w)*ph],1)
    an=w[:,None]+t*2.2*(a[:,4:5]-.5)+np.arange(4)*math.pi/2;rg_=c[:,None]+np.stack([.56*z[:,None]*np.cos(an),np.zeros_like(an)-.05*z[:,None],.56*z[:,None]*np.sin(an)],2)
    tp=c+np.stack([.35*z*np.sin(t*9+w),1.75*z,.35*z*np.cos(t*8+w)],1);bt=c-np.stack([z*0,.62*z,z*0],1);T=[]
    for i in range(4): j=(i+1)%4;T+=[np.stack([rg_[:,i],rg_[:,j],tp],1),np.stack([rg_[:,j],rg_[:,i],bt],1)]
    K=[srgb(q) for q in('#ffd98c','#ffa02c','#ff6a14','#d42c08','#741005')];x=np.clip(ph*1.12,0,.999)*4;i=x.astype(int);f=(x-i)[:,None];K=np.array(K);cc=K[i]*(1-f)+K[np.minimum(i+1,4)]*f;e=(2.25-1.15*ph)*cor
    return np.concatenate(T),np.concatenate([cc*(.88+.12*(j%3)) for j in range(8)]),np.tile(e,8)
def pele(Wm,juntas,n,seed=1,filt=None):
    """pontos na superficie do Donecker ja posado, e a distancia (0..1) do ombro ate a mao"""
    T,C,Jn,E=don._c['b'];k=np.isin(Jn,list(juntas));q=T[:,0]
    if filt is not None: k&=filt(q)
    i=np.random.default_rng(seed).choice(np.where(k)[0],n);P=np.empty((n,3))
    for j in juntas: m=Jn[i]==j;P[m]=q[i][m]@Wm[j][0].T+Wm[j][1]
    return P,np.linalg.norm(q[i]-np.array([1.12,6.3,0])*np.where(q[i][:,:1]>0,[1,1,1],[-1,1,1]),axis=1)/2.75
BRACO=('armL','foreL','handL');CORPO=('hips','spine','armL','armR','foreL','foreR','handL','handR','thighL','thighR','shinL','shinR','hat')
def ardendo(Wm,t,k,n=230,s=.55,seed=5):
    """fogo no corpo todo do Donecker, deixando o rosto livre"""
    if k<=.02: return None
    P,_=pele(Wm,CORPO,n,seed,lambda q:~((q[:,2]>.35)&(q[:,1]>5.9)&(np.abs(q[:,0])<1.3)));return fogo(P,t,s*k,1.5,1.5,seed)
def carvao(q,k,t,seed=3,br=.10,olhos=True,cor='#2a1d19'):
    """queima a malha: tom de carvao com rachaduras em brasa. k 0..1"""
    if k<=0: return q
    n=len(q[2]);r=np.random.default_rng(seed).random((n,3));g=q[1].mean(1,keepdims=True);on=np.clip((k*1.3-r[:,:1]*.3)/1.,0,1);b=srgb(cor)*(.55+1.9*g**.7)*(.75+.5*r[:,2:3]);C=q[1]*(1-on)+b*on;E=q[2].copy()
    ar=np.linalg.norm(np.cross(q[0][:,1]-q[0][:,0],q[0][:,2]-q[0][:,0]),axis=1)/2;m=(r[:,1]<br*k*np.clip(.35/np.maximum(ar,1e-6),.25,1.6))&(E<=0);p=.5+.5*np.sin(t*2.6+r[:,0]*40);C[m]=srgb('#ff5a14')*(.35+.65*p[m,None]);E[m]=1.+1.3*p[m]*k
    if olhos and k>.5: m=(q[1].min(1)>.72)&(E<=0);C[m]=srgb('#ffb040');E[m]=2.2*k
    return q[0],C,E
def sombra(q,L,n,d,cor='#050304',e=.001,eps=.03):
    """sombra projetada: leva a malha q, vista da luz L, ate o plano n.p=d"""
    L=np.array(L,float);n=np.array(n,float);V=q[0]-L;a=V@n;k=((d+eps-L@n)/np.where(np.abs(a)<1e-4,1e-4,a));T=L+V*k[...,None];ok=(k>0).all(1)
    return T[ok],np.tile(srgb(cor),(ok.sum(),1)),np.full(ok.sum(),float(e))
def xf(q,R,o=(0,0,0),pv=(0,0,0)): pv=np.array(pv,float);return (q[0]-pv)@R.T+pv+np.array(o,float),q[1],q[2]
def lum(q,e): return q[0],q[1],np.full(len(q[2]),float(e))
def estrelas(k,giro=0,n=700,seed=5,R=170,sz=.5):
    """ceu estrelado; k = fracao acesa, giro em graus"""
    if k<=0: return None
    r=np.random.default_rng(seed);a=r.uniform(0,6.283,n);y=r.uniform(-.25,1,n);f=r.random(n)<.45;y=np.where(f,.62+.42*np.sin(a*1.0+.6)+r.normal(0,.075,n),y);y=np.clip(y,-.3,.995);h=np.sqrt(1-y*y)
    D=np.stack([h*np.sin(a),y,h*np.cos(a)],1)@(rot('x',35)@rot('y',giro)@rot('x',-35)).T;ac=np.clip((k*1.25-r.random(n))*5,0,1);m=(ac>0)&(D[:,1]>-.02);D,ac=D[m],ac[m];s=(sz*(.35+1.3*r.random(n)**3))[m]*ac;i=np.arange(len(D))
    u=np.cross(D,[0,1,.01]);u/=np.linalg.norm(u,axis=1,keepdims=True);v=np.cross(D,u);P=D*R;s=s[:,None];K=np.array([srgb(c) for c in('#fff4d8','#ffd9a0','#cfdcff')])[r.integers(0,3,n)[m]]
    T=np.concatenate([np.stack([P-u*s,P+u*s,P+v*s*1.5],1),np.stack([P-u*s,P+u*s,P-v*s*1.5],1)]);return T,np.tile(K,(2,1)),np.full(len(T),3.4)
def cinza(t,c,n=130,box_=(26,20,26),v=-1.0,sz=.07,c1='#b9aea6',seed=9): return motes(t,n,c,box_,seed,c1,sz,v,.9,.9)
# ---- o rei (desenho original): manto claro de penas, tunica azul-noite, coroa de labaredas douradas
@unico
def _rei():
    don.rng=np.random.default_rng(21);az,az2,ou,mf,br=[srgb(c) for c in('#343a5c','#262b47','#d79a34','#c9bda0','#7a5c3a')];K={}
    m=M();lathe(m,[(0,2.7),(.35,2.62),(.36,2.5),(2.6,2.0),(6.5,1.28)],'x',az,seg=14,sz=.86,cols=[ou,ou,az,az])
    for i in range(14):
        a=2*math.pi*i/14;b=a+.17;f=lambda r,y,q:np.array([r*math.sin(q),y,r*.86*math.cos(q)]);m.tri(f(2.72,.36,a),f(2.72,.36,b+.12),f(1.32,6.2,(a+b)/2),az2*(1+.2*(i%2)),'x')
    f=lambda x,y:np.array([x*(1.35-.09*y),y,(2.36-.185*y)]);m.quad(f(-.62,.5),f(.62,.5),f(.62,6.1),f(-.62,6.1),mf,'x')
    for s in(-1,1): m.quad(f(s*.62,.45)+[0,0,.03],f(s*.8,.45)+[0,0,-.02],f(s*.8,6.1)+[0,0,-.02],f(s*.62,6.1)+[0,0,.03],ou,'x')
    for k in range(4): y=1.2+k*1.25;m.tri(f(-.32,y)+[0,0,.06],f(.32,y)+[0,0,.06],f(0,y+.8)+[0,0,.06],ou*.8,'x')
    K['saia']=static(m)
    m=M();lathe(m,[(6.2,1.42),(6.65,1.42)],'x',ou,seg=12,sz=.84);lathe(m,[(6.5,1.3),(7.5,1.62),(8.6,1.72),(9.25,1.1),(9.6,.6)],'x',br,seg=11,sz=.76)
    for y,r0,r1,dy,n in((8.5,1.5,2.5,-1.5,17),(9.05,1.15,2.05,-1.1,15),(9.45,.7,1.45,-.75,12)):
        for i in range(n): a=2*math.pi*(i+.5*(n%2))/n;spike(m,(r0*math.sin(a),y,r0*.82*math.cos(a)),(r1*math.sin(a),y+dy,r1*.86*math.cos(a)),.46,'x',mf,4,.5)
    for s in(-1,1): lathe(m,[(-.35,.95),(.1,1.0),(.55,.6),(.75,.1)],'x',ou,(s*1.95,8.75,0),rot('z',-s*24),seg=8)
    K['tronco']=static(m);m=M();n0=(0,7.55,1.36);
    for i in range(4): a=i*math.pi/2;m.tri(np.array(n0)+[0,0,.12],np.array(n0)+[.34*math.cos(a),.5*math.sin(a),0],np.array(n0)+[.34*math.cos(a+1.571),.5*math.sin(a+1.571),0],srgb('#ff9a2a'),'x')
    K['gema']=lum(static(m),1.9)
    # capa: painel longo atras
    m=M();g=lambda u,v:np.array([u*(1.45+1.0*v),9.0-8.9*v,-.95-1.75*v+.35*abs(u)**2*(1-v)+.22*math.sin(u*11)*v])
    for i in range(12):
        for k in range(7): u0,u1=i/6-1,(i+1)/6-1;m.quad(g(u0,k/7),g(u1,k/7),g(u1,(k+1)/7),g(u0,(k+1)/7),(az2 if i%2 else az)*(1.5 if i%4==1 else 1.15) if i not in(0,11) else ou,'x',v=.12)
    f=lambda x,y:g(x/(1.45+1.0*(9-y)/8.9),(9-y)/8.9)+[0,0,-.24]   # labareda dourada bordada na capa
    for pts in([(-.95,3.1),(0,2.2),(.95,3.1),(.55,4.6),(0,6.4),(-.7,4.7)],): 
        for i in range(6): m.tri(f(0,3.5),f(*pts[i]),f(*pts[(i+1)%6]),ou*(1.1 if i%2 else .85),'x')
    m.tri(f(-.38,3.2),f(.38,3.2),f(0,4.7)+[0,0,-.05],az2,'x');K['capa']=static(m)
    # cabeca em torno de (0,10.7,.1)
    m=M();pl=srgb('#b98a63');cb=srgb('#cfc6b4');o=(0,10.7,.1)
    lathe(m,[(-1.3,.5),(-.8,.6)],'x',pl,o,seg=8);lathe(m,[(-.95,.52),(-.55,.80),(.05,.90),(.55,.88),(.95,.62),(1.15,.1)],'x',pl,o,seg=12,sz=1.04)
    F=lambda x,y,z:np.array([x,10.7+y,.1+z])
    for a,b,c,d in(((-.13,.30,.90),(.13,.30,.90),(.20,-.12,1.0),(0,.02,1.28)),): m.tri(F(*a),F(*b),F(*d),pl*1.1,'x');m.tri(F(*b),F(*c),F(*d),pl*.8,'x');m.tri(F(*a),F(-.2,-.12,1.0),F(*d),pl*.9,'x');m.tri(F(-.2,-.12,1.0),F(*c),F(*d),pl*.7,'x')
    for s in(-1,1):
        m.quad(F(s*.14,.27,.93),F(s*.58,.25,.80),F(s*.54,.01,.80),F(s*.16,.02,.94),srgb('#2a1712'),'x')
        m.quad(F(s*.2,-.08,.96),F(s*.62,.0,.80),F(s*.66,-.34,.68),F(s*.3,-.34,.92),pl*.85,'x')
        spike(m,F(s*.05,-.22,1.0),F(s*.62,-.62,.92),.17,'x',cb,4,.6)
    for i,(x,l) in enumerate(((-.7,1.5),(-.48,2.0),(-.24,2.5),(0,2.9),(.24,2.5),(.48,2.0),(.7,1.5))): spike(m,F(x,-.42,.80-.45*x*x),F(x*.62,-.42-l,.95-.35*x*x),.27,'x',cb,4,.7)
    for i in range(9): x=-.6+.15*i;spike(m,F(x,-.38,.86-.4*x*x),F(x*.8,-1.3-.25*(i%2),1.06-.3*x*x),.17,'x',cb*1.06,4,.7)
    for a in range(70,291,17): q=math.radians(a);spike(m,F(.86*math.sin(q),.55,.86*math.cos(q)),F(1.12*math.sin(q),-1.75-.3*(a%2),1.05*math.cos(q)-.15),.36,'x',cb*.93,4,.5)
    lathe(m,[(.35,.96),(.95,.80),(1.2,.3)],'x',cb*.9,(0,10.7,.02),seg=12,cap=(0,1));K['cabeca']=static(m)
    m=M()   # olhos em brasa: enchem a cavidade, em amendoa, com a pupila apagada
    for s in(-1,1):
        G=lambda a,b,d:F(s*(.35+a),.135+b+.10*a,.905-.33*a+d);am=[(-.205,-.01),(-.12,.075),(.0,.108),(.12,.085),(.205,.02),(.11,-.075),(.0,-.098),(-.12,-.075)]
        for ka,kb,d,c,b_ in((1,1,0,'#ffe2a8',1.4),(.36,.50,.022,'#1a0a06',0)):
            P=[G(a*ka,b*kb,d) for a,b in am];ce=G(0,0,d)
            for i in range(8): m.tri(ce,P[i],P[(i+1)%8],srgb(c),'x',b_)
    K['olhos']=static(m)
    for n,a,b in(('bravo',.30,.46),('medo',.60,.36)):
        m=M();[spike(m,F(s*.10,a,.97),F(s*.76,b,.74),.15,'x',cb,4,.6) for s in(-1,1)];K[n]=static(m)
    m=M();lathe(m,[(.52,1.0),(.86,1.04)],'x',ou,(0,10.7,.08),seg=14,cap=(0,0));lathe(m,[(.58,.94),(.86,.98)],'x',ou*.5,(0,10.7,.08),seg=14,cap=(0,0))
    for i in range(11):
        a=2*math.pi*i/11;h=(1.55,.8,1.15)[i%3];b=a+.22;P=lambda r,y,q:np.array([r*math.sin(q),11.22+y,.08+r*math.cos(q)]);w=.27;c=ou*(1.05 if i%2 else .85)
        for z in(0,-.09): m.quad(P(1.04+z,.3,a-w),P(1.04+z,.3,a+w),P(1.13+z,.3+h*.5,a+w*.75),P(1.10+z,.3+h*.45,a-w*.35),c*(1+z*5),'x');m.tri(P(1.10+z,.3+h*.45,a-w*.35),P(1.13+z,.3+h*.5,a+w*.75),P(1.2+z,.3+h,b*.25+a*.75),c*(1.1+z*5),'x')
    K['coroa']=static(m)
    m=M();lathe(m,[(-2.1,.62),(-1.0,.58),(.3,.66)],'x',az,seg=8);K['ub']=static(m)
    m=M();lathe(m,[(-1.95,.95),(-1.75,.93),(-1.0,.6),(.25,.56)],'x',az,seg=9,cols=[ou,az,az]);K['ab']=static(m)
    m=M();box(m,(0,-2.2,0),(.5,.62,.62),'x',pl,tap=(.9,.9))
    for i in range(4): box(m,(0,-2.66,-.24+i*.16),(.3,.46,.14),'x',pl)
    box(m,(0,-2.3,.42),(.24,.5,.2),'x',pl,rot('x',-18));K['mao']=static(m);return K
@unico
def espadao(cor='#8d8a94',fio='#b9b6c0'):
    """espada longa: punho na origem, lamina para +y"""
    don.rng=np.random.default_rng(3);m=M();a,b=srgb(cor),srgb(fio);lathe(m,[(-1.1,.12),(1.1,.12)],'x','wood',seg=6);lathe(m,[(-1.45,.05),(-1.3,.24),(-1.05,.1)],'x',srgb('#b8863a'),seg=7);box(m,(0,1.2,0),(1.9,.26,.36),'x',srgb('#b8863a'),tap=(.8,1))
    for z in(-1,1):
        for s in(-1,1): m.quad(np.array([0,1.3,z*.11]),np.array([s*.34,1.3,0]),np.array([s*.27,7.2,0]),np.array([0,7.2,z*.09]),a if s*z>0 else b,'x');m.tri(np.array([0,7.2,z*.09]),np.array([s*.27,7.2,0]),np.array([0,8.2,0]),b,'x')
    return static(m)
def rei(t,curva=(0,0,0),cab=(0,0,0),bl=(-8,0,14),br=(-8,0,-14),fl=(-22,0,0),fr=(-22,0,0),coroa=1,vento=.12,espada=None,olhos=1,medo=0):
    """rei em pe na origem, olhando para +z (altura ~12). devolve malha e posicoes uteis"""
    K=_rei();Rt=eul(*curva);pv=np.array([0,6.4,0]);up=lambda q:xf(q,Rt,pv=pv);L=[];T,C,E=K['saia'];T=T.copy();v=np.clip(1-T[...,1]/6.5,0,1);T[...,0]+=vento*v*np.sin(t*1.9+T[...,1]*.9+T[...,2]);T[...,2]+=vento*v*np.cos(t*1.5+T[...,1]*.7);L.append((T,C,E))
    T,C,E=up(K['capa']);T=T.copy();v=np.clip(1-T[...,1]/9,0,1)**1.3;T[...,2]-=v*(vento*4+vento*3*np.sin(t*2.2-T[...,1]*.8+T[...,0]*.8));T[...,1]=np.maximum(T[...,1],.08);L.append((T,C,E));L+=[up(K['tronco']),up(K['gema'])]
    Rh=Rt@eul(*cab);n0=np.array([0,9.5,0]);hp=Rt@(n0-pv)+pv;hd=lambda q:((q[0]-n0)@Rh.T+hp,q[1],q[2]);L+=[hd(K['cabeca']),hd(K['medo' if medo else 'bravo'])]
    if olhos: q=K['olhos'];o=np.array([0,10.84,1.0]);L.append(hd((((q[0]-o)*[1,1.7,1]+o) if medo else q[0],q[1],q[2])))
    if coroa: L.append(hd(K['coroa']))
    I_={'cab':Rh@(np.array([0,10.8,.1])-n0)+hp,'Rh':Rh}
    for s,b,f,n in((1,bl,fl,'L'),(-1,br,fr,'R')):
        S=Rt@(np.array([s*1.95,8.7,0])-pv)+pv;Ra=Rt@eul(*b);e=S+Ra@np.array([0,-2.05,0]);Rf=Ra@eul(*f);h=e+Rf@np.array([0,-2.35,0]);L+=[put(K['ub'],S,R=Ra),put(K['ab'],e,R=Rf),put(K['mao'],e,R=Rf)];I_[n]=h;I_['R'+n]=Rf
    if espada is not None: L.append(put(espadao(),I_['R'],R=espada))
    return join(*L),I_
def na_malha(q,n,seed=1,filt=None):
    c=q[0].mean(1);k=np.arange(len(c)) if filt is None else np.where(filt(c))[0];r=np.random.default_rng(seed);return c[r.choice(k,n)]
# ---- guerreiro de brasa (desenho original), nas mesmas juntas do Donecker
def casco(m,s,j='head'):
    """metade s do elmo fechado: fendas inclinadas, crista e coroa quebrada"""
    a,b=srgb('#4a3a38'),srgb('#6b5148');pr=[(6.75,.72),(7.05,1.05),(7.7,1.2),(8.5,1.15),(9.1,.8),(9.5,.12)];P=lambda y,r,i:np.array([s*r*math.sin(math.pi*i/6),y,1.08*r*math.cos(math.pi*i/6)])
    for k in range(5):
        for i in range(6): m.quad(P(*pr[k],i),P(*pr[k],i+1),P(*pr[k+1],i+1),P(*pr[k+1],i),a if (i+k)%3 else b,j,v=.12)
    m.quad(np.array([0,6.7,1.12]),np.array([s*.2,6.8,1.05]),np.array([s*.12,8.0,1.42]),np.array([0,8.0,1.5]),b,j);m.quad(np.array([0,8.0,1.5]),np.array([s*.12,8.0,1.42]),np.array([s*.1,9.7,.7]),np.array([0,9.9,.75]),b,j);m.quad(np.array([0,9.9,.75]),np.array([s*.1,9.7,.7]),np.array([s*.1,9.2,-.9]),np.array([0,9.5,-.95]),b,j)
    for i,h in((1.2,.9),(2.6,1.5),(4.1,.7),(5.2,1.2)): p=P(8.6,1.2,i);spike(m,p,p*[1.28,1,1.28]+[0,h,0],.24,j,srgb('#8a5a2c'),4,.4)
def fenda(m,s,j='head'): f=lambda x,y,z:np.array([s*x,y,z]);m.quad(f(.2,7.86,1.34),f(.86,8.10,1.0),f(.88,7.94,1.0),f(.22,7.66,1.36),srgb('#ffb347'),j)
@unico
def _brasa(elmo=True):
    don.rng=np.random.default_rng(31);m=M();a,b,d=srgb('#40312f'),srgb('#5e4640'),srgb('#241a1a')
    if elmo: casco(m,1);casco(m,-1)
    lathe(m,[(6.2,.6),(7.0,.6)],'spine',d,seg=8);lathe(m,[(4.4,.95),(5.1,.86),(5.9,1.22),(6.4,1.28),(6.8,.72)],'spine',a,seg=10,sz=.8)
    for i,(x,y,w,h,r) in enumerate(((-.45,6.0,.95,.9,8),(.5,5.95,.9,1.0,-6),(0,5.25,1.1,.5,3),(-.3,5.0,.7,.4,-9))): box(m,(x,y,.86+.05*i),(w,h,.2),'spine',b if i%2 else a,rot('z',r),(.9,1))
    lathe(m,[(4.0,1.15),(4.75,.95)],'hips',d,seg=10,sz=.8)
    for i in range(10): q=2*math.pi*i/10;spike(m,(1.0*math.sin(q),4.6,.8*math.cos(q)),(1.45*math.sin(q),2.5-.5*(i%3),1.2*math.cos(q)),.42,'hips',a if i%2 else d,4,.3)
    for s,n in((-1,'R'),(1,'L')):
        x=s*.56;k=s*.62;lathe(m,[(2.5,.46),(3.2,.62),(4.4,.52)],'thigh'+n,a,(x,0,0),seg=8);lathe(m,[(.8,.42),(2.2,.56),(2.7,.60),(2.75,.4)],'shin'+n,b,(k,0,0),seg=7);spike(m,(k,2.6,.4),(k,3.3,.75),.35,'shin'+n,b);box(m,(k,.35,.3),(.95,.7,1.8),'foot'+n,a,tap=(.8,.6),shift=(0,-.2))
        Rz=rot('z',s*13);S=np.array([s*1.12,6.3,0]);at=lambda t:S+Rz@np.array([0,-t,0]);lathe(m,[(-1.2,.40),(.1,.46)],'arm'+n,a,S,Rz,seg=8);lathe(m,[(-.55,.85),(-.1,.98),(.35,.55),(.4,.1)],'arm'+n,b,at(0),Rz@rot('z',s*10),seg=7)
        for q in range(3 if s>0 else 1): spike(m,at(-.15)+[s*.3*q,.1,0],at(-.15)+[s*(.5+.55*q),1.4-.25*q,-.1],.3,'arm'+n,b,4,.6)
        lathe(m,[(-1.05,.42),(-.2,.52),(0,.42)],'fore'+n,b,at(1.16),Rz,seg=7);box(m,at(2.46),(.58,.66,.62),'hand'+n,d,Rz)
    n0=len(m.t)
    if elmo: fenda(m,1);fenda(m,-1)
    T,C,E=static(m);E[n0:]=3.;return T,C,np.array(m.j),E
@unico
def lanca():
    don.rng=np.random.default_rng(5);m=M();lathe(m,[(-4.2,.11),(4.6,.11)],'x','wood',seg=6);a=srgb('#c9a27a')
    for s in(-1,1):
        for z in(-1,1): m.tri(np.array([0,4.5,z*.16]),np.array([s*.52,5.1,0]),np.array([0,7.4,0]),a*(1.1 if s*z>0 else .7),'x');m.tri(np.array([0,4.3,z*.1]),np.array([s*.52,5.1,0]),np.array([0,4.5,z*.16]),a*.8,'x')
    lathe(m,[(4.2,.2),(4.6,.24)],'x',srgb('#b8863a'),seg=7);return static(m)
@unico
def cajado():
    don.rng=np.random.default_rng(6);m=M();lathe(m,[(-3.6,.13),(3.4,.17)],'x','wood',seg=6)
    for i in range(5): a=2*math.pi*i/5;p=np.array([.75*math.sin(a),4.2,.75*math.cos(a)]);spike(m,(0,3.2,0),p,.2,'x','wood');spike(m,p,(.25*math.sin(a),5.3,.25*math.cos(a)),.17,'x','wood')
    return static(m)
def guerreiro(pose,t,move=(0,0,0),yaw=0,s=1.,arma=None,elmo=True,vento=.4):
    """arma=(tipo, punho, direcao) em coordenadas do peito"""
    T,C,Jn,E=_brasa(elmo);Wm=mats(pose);L=[];pt=None
    if arma:
        tp,hl,di=arma;Rs,bs=Wm['spine'];Rn=Rs@align(np.array([0,1.,0]),np.array(di,float));o=Rs@np.array(hl,float)+bs
        for n,y in(('R',.35),('L',-.75)): reach(Wm,n,o+Rn@np.array([0,y,0]))
        if tp: L.append(put({'espada':espadao,'lanca':lanca,'cajado':cajado}[tp](),o,R=Rn));pt=o+Rn@np.array([0,{'espada':7,'lanca':6.6,'cajado':4.4}[tp],0])
    o=np.empty_like(T)
    for j in Wm: k=Jn==j;o[k]=T[k]@Wm[j][0].T+Wm[j][1]
    cp=cape(Wm,t,vento,.6);cp=(cp[0],cp[1]*.0+srgb('#33201c')*(.7+.6*np.random.default_rng(2).random((len(cp[2]),1))),cp[2]);q=carvao(join((o,C,E),cp,*L),1,t,13,.20,False,'#4a3530');R=rot('y',yaw);g=lambda p:(np.array(p)*s)@R.T+np.array(move,float)
    return (g(q[0]),q[1],q[2]),Wm,g,(None if pt is None else g(pt))
# ---- gente comum (silhuetas), com bracos moveis
@unico
def _gente(robe,pl,seed,joelho,capuz=True):
    don.rng=np.random.default_rng(seed);m=M();c,k=srgb(robe),srgb(pl);y=-2.2 if joelho else 0
    if joelho: lathe(m,[(0,1.5),(.9,1.45),(2.4,1.0)],'x',c,seg=9,sz=1.25);[box(m,(s*.5,.35,-1.3),(.6,.6,1.6),'x',c*.7) for s in(-1,1)]
    else: lathe(m,[(.1,1.25),(2.2,1.05),(4.6,.85)],'x',c,seg=9,sz=.8);[box(m,(s*.5,.15,.5),(.6,.35,1.2),'x',c*.5) for s in(-1,1)]
    pb=static(m);m=M();lathe(m,[(4.1,.9),(5.6,1.08),(6.5,1.0),(6.95,.45)],'x',c*1.05,seg=9,sz=.72)
    if capuz: lathe(m,[(6.7,.95),(7.5,1.12),(8.4,1.0),(9.0,.55),(9.35,.05)],'x',c*.8,(0,0,-.12),seg=9)
    tr=static(m);m=M();dz=.18 if capuz else 0;lathe(m,[(6.9,.5),(7.2,.78),(7.75,.9),(8.4,.84),(8.8,.4)],'x',k,(0,0,dz),seg=10)
    m.tri(np.array([-.12,7.85,.86+dz]),np.array([.12,7.85,.86+dz]),np.array([0,7.55,1.10+dz]),k*1.1,'x');m.tri(np.array([-.12,7.85,.86+dz]),np.array([0,7.55,1.10+dz]),np.array([-.14,7.5,.86+dz]),k*.8,'x');m.tri(np.array([.12,7.85,.86+dz]),np.array([.14,7.5,.86+dz]),np.array([0,7.55,1.10+dz]),k*.8,'x')
    if not capuz:
        h_=srgb(('#3a251c','#54351f','#2a1c1a','#6b4a2c')[seed%4]);lathe(m,[(8.12,.99),(8.6,.95),(9.0,.62),(9.2,.08)],'x',h_,(0,0,-.10),seg=10)
        for i in range(9): q=math.radians(100+i*20);spike(m,(.9*math.sin(q),8.3,.9*math.cos(q)-.08),(1.0*math.sin(q),7.05-.2*(i%2),1.0*math.cos(q)-.1),.33,'x',h_,4,.5)
        for i in range(5): spike(m,(-.6+.3*i,8.55,.72-.25*abs(i-2)*.5),(-.66+.33*i,8.08,.96-.12*abs(i-2)),.2,'x',h_,4,.5)
    for s in(-1,1): spike(m,(s*.14,8.02,.94+dz),(s*.52,7.88,.78+dz),.055,'x',srgb('#241612'),4,.6)
    box(m,(0,7.26,.80+dz),(.30,.05,.06),'x',srgb('#5a2a22'))
    for s in(-1,1): box(m,(s*.31,7.72,.86+dz),(.15,.2,.08),'x',srgb('#120c0a'),rot('y',s*18))
    cb=static(m);m=M();lathe(m,[(-1.5,.32),(.2,.42)],'x',c,seg=6);ub=static(m);m=M();lathe(m,[(-1.35,.3),(.1,.33)],'x',c,seg=6);box(m,(0,-1.62,0),(.32,.5,.42),'x',k);return pb,tr,cb,ub,static(m),y
def gente(robe='#4c4a50',pl='#8a7060',seed=0,joelho=False,capuz=True,inc=8,cab=(0,0,0),bl=(-10,0,9),br=(-10,0,-9),fl=(-18,0,0),fr=(-18,0,0),olhos=None):
    pb,tr,cb,ub,ab,y=_gente(robe,pl,seed,joelho,capuz);Rt=rot('x',inc);pv=np.array([0,4.3,0]);o=np.array([0,y,0]);U=lambda p:Rt@(np.array(p,float)-pv)+pv+o;L=[pb,xf(tr,Rt,o,pv)];Rh=Rt@eul(*cab);n0=np.array([0,6.9,0]);q=((cb[0]-n0)@Rh.T+U(n0),cb[1],cb[2])
    if olhos: E=q[2].copy();E[-24:]=2.6;C=q[1].copy();C[-24:]=srgb(olhos);q=(q[0],C,E)
    L.append(q);I_={}
    for s,b,f,n in((1,bl,fl,'L'),(-1,br,fr,'R')): S=U((s*1.05,6.3,0));Ra=Rt@eul(*b);e=S+Ra@np.array([0,-1.5,0]);Rf=Ra@eul(*f);L+=[put(ub,S,R=Ra),put(ab,e,R=Rf)];I_[n]=e+Rf@np.array([0,-1.7,0]);I_['R'+n]=Rf
    return join(*L),I_
# ---- cenarios
BF=np.array([3.3,0,1.0])   # fogueira do forno
@unico
def bacia(o=(3.3,0,1.0)):
    """fogueira final: bacia de pedra rachada com troncos"""
    don.rng=np.random.default_rng(8);m=M();o=np.array(o);lathe(m,[(-.3,1.75),(.5,2.0),(.85,1.85),(.6,1.3)],'x',srgb('#6b5f5a'),o,seg=10)
    for i in range(5): R=eul(20,i*72,0);box(m,o+R@np.array([0,.95,.45]),(.36,.36,2.3),'x',srgb('#2c1c16'),R)
    for i in range(7): a=i*.9;rock(m,o+np.array([2.6*math.cos(a),.05,2.6*math.sin(a)]),.32,'#5e5450')
    return static(m)
@unico
def forno(cor='#75675f'):
    """deserto de cinzas com colunas quebradas e espadas fincadas"""
    global rg;rg=np.random.default_rng(77);m=ground(cor,110,54,12,.30,8);don.rng=np.random.default_rng(77)
    for i in range(13):
        a=2*math.pi*i/13+.24;R=rg.uniform(19,24);x,z=R*math.sin(a),R*math.cos(a);h=rg.uniform(4,19)
        if z>2: x=math.copysign(max(abs(x),17),x);h*=.8   # deixa livre o corredor das cameras
        pillar(m,(x,-.6,z),h,1.5,'#5d504d',rg.uniform(-6,6))
    for i in range(24): a=rg.uniform(0,6.28);R=rg.uniform(8,30);rock(m,(R*math.sin(a),-.3,R*math.cos(a)),rg.uniform(.3,1.3),'#584c4a')
    for i in range(16): a=2*math.pi*i/16;h=rg.uniform(10,30);spike(m,(98*math.sin(a),-2,98*math.cos(a)),(96*math.sin(a+.05),h,96*math.cos(a+.05)),rg.uniform(14,24),'x',srgb('#4a3b3a'),5,1)
    L=[static(m)]
    for i in range(15):
        a=rg.uniform(0,6.28);R=rg.uniform(6.5,20);x,z=R*math.sin(a),R*math.cos(a)
        if z>5 and abs(x)<7: continue
        L.append(put(tint(espadao(),'#6a5f60',.6),(x,3.1,z),s=.5,R=eul(rg.uniform(-16,16),rg.uniform(0,360),180+rg.uniform(-16,16))))
    return join(*L)
def fogueira(t,s=1,o=BF,n=46,seed=2):
    """fogo grande e vivo sobre a bacia"""
    if s<=.03: return None
    r=np.random.default_rng(seed);a=r.uniform(0,6.28,n);d=1.15*r.random(n)**.7*min(1,s)**.5;P=np.array(o)+np.stack([d*np.cos(a),.75+.2*r.random(n),d*np.sin(a)],1);return fogo(P,t,.95*s*(1.15-.45*d),2.9,1.15,seed)
def luzf(t,s=1,o=BF,k=1.): f=s*k*(1+.12*math.sin(t*11)+.08*math.sin(t*23+1));return (o[0],2.6+.6*s,o[2]+.3,3.4*f,1.45*f,.42*f,5.6)
def torre(m,x,z,h,r,seed,cor='#59506a',luz=None):
    """torre com janelas; devolve as janelas em luz"""
    q=np.random.default_rng(seed);c=srgb(cor)*q.uniform(.85,1.15);lathe(m,[(-2,r*1.25),(h*.12,r*1.1),(h*.14,r),(h*.8,r*.86),(h*.81,r*1.08),(h*.9,r*1.08)],'x',c,(x,0,z),seg=8)
    if seed%3: lathe(m,[(h*.9,r*.95),(h*1.18,.05)],'x',srgb('#c08a34') if seed%2 else c*.6,(x,0,z),seg=8)
    else:
        for i in range(8): a=2*math.pi*(i+.5)/8;box(m,(x+r*math.sin(a),h*.93,z+r*math.cos(a)),(r*.42,h*.07,r*.42),'x',c,rot('y',math.degrees(a)))
    if luz is not None:
        for y in np.arange(h*.2,h*.78,max(2.4,h*.085)):
            for i in range(8):
                if q.random()<.5: a=2*math.pi*(i+1)/8;R=r*(1.0-.14*(y/h-.14)/.66)*.94;box(luz,(x+R*math.sin(a),y,z+R*math.cos(a)),(r*.2,r*.42,.3),'x',srgb('#ffbe5a'),rot('y',math.degrees(a)))
G.update(
 forno=dict(sun=(.45,.42,-.75),sunc=(.70,.38,.20,.85),amb=((.10,.07,.06),(.17,.14,.15)),fog=((.235,.105,.052),.0125,(.030,.017,.020),.95),expo=1.25,bloom=.6),
 nevoa=dict(sun=(.3,.8,.4),sunc=(.30,.32,.35,.35),amb=((.16,.17,.18),(.30,.31,.33)),fog=((.21,.22,.24),.0195,(.10,.107,.125),.8),expo=1.1,bloom=.4),
 ouro=dict(sun=(-.55,.42,-.7),sunc=(1.0,.58,.26,.9),amb=((.10,.08,.09),(.20,.17,.22)),fog=((.50,.25,.10),.0068,(.055,.045,.10),.95),expo=1.2,bloom=.55),
 salao=dict(sun=(-.3,.8,.5),sunc=(.12,.12,.18,.4),amb=((.05,.035,.03),(.07,.06,.075)),fog=((.030,.018,.016),.010,(.012,.008,.012),.8),expo=1.3,bloom=.6),
 vigilia=dict(sun=(-.4,.7,-.5),sunc=(.26,.32,.50,.7),amb=((.045,.045,.065),(.09,.10,.15)),fog=((.055,.060,.090),.016,(.012,.014,.030),.9),expo=1.35,bloom=.6))
# ---- enquadramento e efeitos
def tela(q,eye,at,fov,mood,fires=(),v=.42,luz=(),**k):
    """cam + luzes suaves + vinheta. luz: (poligono 3D, cor, forca, borda)"""
    G['_']=mood if isinstance(mood,dict) else G[mood];im=cam(q,eye,at,fov,'_',fires,**k)
    for P,c,a,b in luz:
        if a>.01: im=clarao(im,proj(olhar(eye,at),at,fov,P),c,a,b)
    return lente(im,v)
def disco(a,c,r,e,incl=0,R=165):
    o=np.array([-math.cos(a)*62,14+math.sin(a)*66,-R]);f=o/np.linalg.norm(o);x=np.cross(f,[0,1,0]);x/=np.linalg.norm(x);y=np.cross(x,f);m=M()
    for i in range(18): p,q=i*math.pi/9,(i+1)*math.pi/9;m.tri(o,o+r*(x*math.cos(p)+y*math.sin(p)),o+r*(x*math.cos(q)+y*math.sin(q)),srgb(c),'x',2)
    return lum(static(m),e)
def coroa_no(q,Wm,y=0,s=1.32):
    """encaixa a coroa no chapeu (y = altura acima dele)"""
    T,C,E=_rei()['coroa'];T=(T-[0,11.22,.08])*[s,s*.72,s];T=T@rot('x',-11).T+[0,10.02+y,-.32];return T@Wm['head'][0].T+Wm['head'][1],C*1.15,E
def olho(o,w,ab,dx=0,dy=0,s=1,t=0):
    """olho gigante original: fenda em brasa"""
    m=M();o=np.array(o,float);xs=np.linspace(-1,1,15);T=lambda x,h,z:o+[w*x,h,z];h=lambda x,k:ab*w*.46*(1-x*x)**.8*k
    for (c,q,z) in(('#3a0c05',1.16,0),('#d8400c',1.,.05),('#ffa22e',.72,.1)):
        for i in range(14): a,b=xs[i],xs[i+1];lx=1.06 if q>1 else q;m.quad(T(a*lx,h(a,q)+s*a*w*.14,z),T(b*lx,h(b,q)+s*b*w*.14,z),T(b*lx,-h(b,q*.8)+s*b*w*.14,z),T(a*lx,-h(a,q*.8)+s*a*w*.14,z),srgb(c)*(1+.08*math.sin(i*2.1+t*3)),'x',v=0)
    H_=ab*w*.44
    for i in range(6):
        y0,y1=-1+i/3,-1+(i+1)/3;g=lambda y:.13*w*(1-y*y)**.6;m.quad(T(dx-g(y0)/w,dy+y0*H_*.85,.16),T(dx+g(y0)/w,dy+y0*H_*.85,.16),T(dx+g(y1)/w,dy+y1*H_*.85,.16),T(dx-g(y1)/w,dy+y1*H_*.85,.16),srgb('#060202'),'x',v=0)
    q=static(m);q[2][:]=2.3;q[2][:28]=.5;q[2][-12:]=.001;return q
def corrente(a,b,k,t,seed=0):
    """corrente fina de b (alto) ate a (pulso); k = quanto ja apareceu, a partir do pulso"""
    if k<=0: return None
    a,b=np.array(a,float),np.array(b,float);d=b-a;n=int(np.linalg.norm(d)/.42);R=align(np.array([0,1.,0]),d);m=M();c=srgb('#c98a4a')
    for i in range(int(n*k)):
        p=a+d*(i+.5)/n+[.12*math.sin(t*3+i*.5+seed)*min(1,i/6),0,.1*math.cos(t*2.6+i*.4)];Q=R@rot('y',90*(i%2))
        for x in(-.11,.11): box(m,p+Q@np.array([x,0,0]),(.05,.44,.05),'x',c,Q)
        for y in(-.21,.21): box(m,p+Q@np.array([0,y,0]),(.26,.05,.05),'x',c,Q)
    q=static(m);q[2][:]=.5;return q
def dirR(d,giro=0): d=np.array(d,float);return align(np.array([0,1.,0]),d)@rot('y',giro)
def velho(t,curva=30,cab=(-6,0,0),k=.9,**a):
    """o rei no fim: curvado, em brasa, espada quase caindo da mao"""
    b=1.2*math.sin(t*1.1);q,I_=rei(t,(curva+b,0,-3),cab,(-30-b,0,10),(-34-b,0,-14),(-20,0,0),(-14,0,0),vento=.10,espada=dirR((-.30+.03*math.sin(t*1.3),-.88,.42)),medo=1,**a);T,C,E=q;T[...,1]=np.maximum(T[...,1],.03);K=_rei();n0=sum(len(K[j][2]) for j in('saia','capa','tronco','gema'));n1=n0+sum(len(K[j][2]) for j in('cabeca','medo','olhos'));f=lambda i,j,*r:carvao((T[i:j],C[i:j],E[i:j]),*r)
    h=f(n0,n1,.80,t,18,.030,False,'#7d6b66');m=len(K['olhos'][2]);ac=K['olhos'][2]>0;h[1][-m:]=np.where(ac[:,None],srgb('#ffa23a'),K['olhos'][1]);h[2][-m:]=ac*(2.0+.4*math.sin(t*2.1))
    return join(f(0,n0,k,t,17,.13,False,'#31272a'),h,f(n1,len(E),k,t,19,.10,False,'#3b2d28')),I_
def cortina(eye,at,x,t,larg=.8,d=3.0,n=210,s=.42):
    """parede de fogo passando rente a camera; x = posicao na tela (-1..1)"""
    f,r,u=eixos(eye,at);g=np.random.default_rng(4);a=g.uniform(-1,1,(n,3));return fogo(np.array(eye)+f*d+(x*1.2+a[:,:1]*larg)*r+(a[:,1:2]*1.5-.5)*u+a[:,2:]*f*.3,t,s,1.0,2.2,4)
def parcial(q,k,seed=0): m=np.random.default_rng(seed).random(len(q[2]))<k;return q[0][m],q[1][m],q[2][m]
def brasao(q,e=1.,c='#f0560f',t=0): y=q[0].mean(1)[:,1];g=q[1].mean(1,keepdims=True)**.45;return q[0],srgb(c)*(.30+1.25*g)*(.75+.25*np.sin(y*1.1-t*5)[:,None]**2),np.full(len(q[2]),float(e))
@unico
def mao_aberta():
    """mao esquerda aberta (mesmas cores do modelo), em coordenadas de repouso da junta handL"""
    don.rng=np.random.default_rng(3);m=M();Rz=rot('z',13);c=np.array([1.12,6.3,0])+Rz@np.array([0,-2.40,0]);f=lambda x,y,z:c+Rz@np.array([x,y,z]);box(m,f(0,-.02,0),(.30,.58,.62),'x','dark',Rz);box(m,f(.17,.02,0),(.07,.40,.44),'x','arm2',Rz)
    for i in range(4):
        z=-.23+i*.153;l=(.26,.31,.33,.27)[i];R=Rz@rot('x',(i-1.5)*-5)@rot('z',-7);p=f(0,-.30,z);box(m,p+R@np.array([0,-l/2,0]),(.20,l,.135),'x','dark',R);R2=R@rot('z',-16);q=p+R@np.array([0,-l,0]);box(m,q+R2@np.array([0,-l*.45,0]),(.165,l*.95,.118),'x','skin',R2,(1.05,1.05))
    R=Rz@rot('x',46);p=f(-.05,-.02,.30);box(m,p+R@np.array([0,-.14,.02]),(.19,.30,.17),'x','dark',R);R2=Rz@rot('x',24);q=p+R@np.array([0,-.28,.02]);box(m,q+R2@np.array([0,-.11,0]),(.16,.26,.14),'x','skin',R2);return static(m)
FT=lambda n,s:ImageFont.truetype(os.path.join(ROOT,'public/fonts',n),int(s*W/1080))
def text(im,lines,cy,font,colors,stroke=7,alpha=1):
    if USO: lines=[[(USO[-1].textos or {}).get(w,w) for w in L] for L in lines]
    lay=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(lay);k=W/1080;sp=font.getlength(' ');hh=font.size*1.05;y=cy*k-hh*len(lines)/2+hh/2;n=0
    for L in lines:
        x=W/2-(sum(font.getlength(w) for w in L)+sp*(len(L)-1))/2
        for w in L: d.text((x+2*k,y+5*k),w,font=font,fill=(0,0,0,200),anchor='lm',stroke_width=int(stroke*k),stroke_fill=(0,0,0,200));d.text((x,y),w,font=font,fill=colors[n],anchor='lm',stroke_width=int(stroke*k*.7),stroke_fill=(10,5,3,255));x+=font.getlength(w)+sp;n+=1
        y+=hh
    if alpha<1: lay.putalpha(lay.getchannel('A').point(lambda v:int(v*alpha)))
    im.alpha_composite(lay)
CZ=lambda s:(lambda f:(f.set_variation_by_axes([900]),f)[1])(ImageFont.truetype(os.path.join(ROOT,'public/fonts/Cinzel-Variable.ttf'),max(4,int(s*W/1080))))
_mk={}
def mascara(txt,cy,s,larg=None):
    """texto Cinzel como mascara 0..1 do tamanho do quadro, e o contorno escuro"""
    if USO: txt=(USO[-1].textos or {}).get(txt,txt);s=min(s,s*980*W/1080/max(1,CZ(s).getlength(txt)))   # texto trocado: encolhe se nao couber
    k=(txt,cy,s,W)
    if k not in _mk:
        f=CZ(s);a=[]
        for st in(0,int(9*W/1080)): m=Image.new('L',(W,H),0);ImageDraw.Draw(m).text((W/2,cy*W/1080),txt,font=f,fill=255,anchor='mm',stroke_width=st,stroke_fill=255);a.append(np.asarray(m,np.float32)/255)
        _mk[k]=a
    return _mk[k]
def ruido(seed,q):
    k=('r',seed,q,W)
    if k not in _mk:
        r=np.random.default_rng(seed);n=sum(cv2.resize(r.random((max(2,H//(q*2**j)),max(2,W//(q*2**j)))).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*w for j,w in((0,.2),(1,.35),(2,.45)));lo,hi=np.percentile(n,[1,99]);_mk[k]=np.clip((n-lo)/(hi-lo),0,1)
    return _mk[k]
def pinta(im,m,c,a=1.): m=(m*a)[...,None];return im*(1-m)+np.array(c,np.float32)*m
def brilho(im,m,c,a,raio):
    q=8;b=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(W//q,H//q),interpolation=cv2.INTER_AREA),(0,0),raio*W/1080/q),(W,H))[...,None]*a;return im+(255-im)*np.clip(b*np.array(c,np.float32),0,1)
def brasa_txt(im,txt,cy,s,t,k=1.,quente=0.,al=1.):
    """letras em brasa viva; k = quanto ja apareceu (0..1), quente = clarao"""
    m,o=mascara(txt,cy,s);n=ruido(7,int(26*W/1080)+1);n2=ruido(9,int(40*W/1080)+1);ap=np.clip((k*1.25-n)*7,0,1)*al;im=pinta(im,o*ap,(12,4,3),.92);v=np.clip(.52+.42*np.sin(n2*9+t*3.2)+.6*quente,0,1)[...,None];cor=np.array([120,22,8],np.float32)*(1-v)+np.array([255,150,40],np.float32)*v;cor=cor+(np.array([255,236,190])-cor)*min(1,quente)*.8
    mm=(m*ap)[...,None];im=im*(1-mm)+cor*mm;return brilho(im,m*ap,(1,.42,.12),.55+.6*quente,26)
def queima(im,txt,cy,s,t,k,cor=(251,243,230)):
    """texto que queima de baixo para cima; k 0 inteiro, 1 consumido"""
    m,o=mascara(txt,cy,s);y=np.linspace(0,1,H,dtype=np.float32)[:,None];c0=cy*W/1080/H;h=s*W/1080/H;n=.55*ruido(7,int(26*W/1080)+1)+.45*np.clip(.5-(y-c0)/h*.9,0,1);kk=k*1.22-.08;viv=np.clip((n-kk)*14,0,1);bd=np.clip(1-np.abs(n-kk)*9,0,1)*(k>0)
    im=pinta(im,o*np.clip((n-kk+.05)*14,0,1),(10,5,3),.9);im=pinta(im,m*viv,cor);x=bd[...,None];e=np.array([255,96,18])*(1-x)+np.array([255,226,140])*x;mm=(m*bd)[...,None];im=im*(1-mm)+e*mm;return brilho(im,m*bd,(1,.45,.12),1.1,20)
def zoom(f,im,e,cy):
    """aplica f numa camada e escala em volta de cy (para o texto 'bater'). f so pinta por cima: a cobertura e a tinta saem de f no preto e no branco,
    e sao elas que escalam. Escalar a diferenca, como antes, deixava o desenho do fundo vazar dentro da letra"""
    if abs(e-1)<.004: return f(im)
    k=W/1080;M_=np.array([[e,0,W/2*(1-e)],[0,e,cy*k*(1-e)]],np.float32);w=lambda q:cv2.warpAffine(q.astype(np.float32),M_,(W,H));B=f(np.zeros((H,W,3),np.float32));A=1-(f(np.full((H,W,3),255,np.float32))-B)/255
    return np.clip(im*(1-w(A))+w(B),0,255)
GS=[0,0,0]   # [esquerda, direita, cabeca] do gesto da frase atual
def gesto(t,am,fore=-16,arm=-4):
    l,r_,_=[g*am for g in GS];return {'foreL':(fore-58*l,0,0),'foreR':(fore-58*r_,0,0),'armL':(arm-16*l,0,5+13*l),'armR':(arm-16*r_,0,-5-13*r_)}
# ---- casas, rua, mesa e sala (nasceram nos videos do Bloodborne e do jogador das 48 mortes)
def blocos(m,x0,x1,y0,y1,z,cor,seed=1,furo=None,h=(1.5,2.1),w=(2.4,4.2),junta=.05):
    """parede de pedra no plano z, virada para +z. furo=(x0,x1,y0,y1) fica aberto"""
    r=np.random.default_rng(seed);c=srgb(cor) if isinstance(cor,str) else cor;y=y0
    while y<y1-.05:
        H_=min(y1-y,r.uniform(*h));x=x0-r.uniform(0,1.5)
        while x<x1:
            W_=r.uniform(*w);a,b=max(x0,x),min(x1,x+W_);x+=W_
            P_=[(a,b,y,y+H_)]
            if furo and b>furo[0] and a<furo[1] and y+H_>furo[2] and y<furo[3]:
                P_=[(a,min(b,furo[0]),y,y+H_),(max(a,furo[1]),b,y,y+H_)]
                if y<furo[2]: P_.append((max(a,furo[0]),min(b,furo[1]),y,furo[2]))
                if y+H_>furo[3]: P_.append((max(a,furo[0]),min(b,furo[1]),furo[3],y+H_))
            k=c*r.uniform(.82,1.14);d=r.uniform(-.07,.05)
            for a_,b_,c_,d_ in P_:
                if b_-a_>.12 and d_-c_>.06: j=junta;m.quad(np.array([a_+j,c_+j,z+d]),np.array([b_-j,c_+j,z+d]),np.array([b_-j,d_-j,z+d]),np.array([a_+j,d_-j,z+d]),k,'x',v=.04)
        y+=H_
def janela_(m,l,x,y,w,h,z,acesa,cor='#ffb455',seed=0):
    """janela de casa: moldura, vidro e cruzeta"""
    mo=srgb('#2b2124');box(m,(x,y,z),(w+.4,h+.4,.22),'x',mo);v=l if acesa else m;box(v,(x,y,z+.10),(w,h,.08),'x',srgb(cor) if acesa else srgb('#20232f'))
    box(m,(x,y,z+.17),(.10,h,.08),'x',mo)
    for k in(-1,1): box(m,(x,y+k*h/6,z+.17),(w,.09,.08),'x',mo)
    box(m,(x,y-h/2-.28,z+.18),(w+.7,.18,.5),'x',mo*1.6)
@unico
def casa(w,h,seed,porta=0,cores=None,luz=.62):
    """sobrado com vigas, telhado em bico e chamine, virado para +z. porta: 1 fechada, 2 vao para folha() abrir. Devolve parede e janelas acesas
    cores=(pedra, reboco, viga, telhado): outras cores; luz: fracao de janelas acesas"""
    r=np.random.default_rng(seed);m,l=M(),M();pe=srgb(('#5d5862','#655c5c','#565a66')[seed%3]);pl=srgb(('#6b5f55','#5f5a60','#6e6350','#5a5355')[seed%4]);vi=srgb('#30262a');g=5.6;t_=srgb('#35333f')
    if cores: pe,pl,vi,t_=[srgb(c) for c in cores]
    box(m,(0,g/2,-2.2),(w,g,4),'x',pe*.45);blocos(m,-w/2,w/2,0,g,-.12,pe,seed,(porta*0-1.35,1.35,0,4.9) if porta else None)
    box(m,(0,(g+h)/2,-1.7),(w,h-g,4.6),'x',pl)
    for y in np.arange(g,h+.1,(h-g)/max(1,round((h-g)/4.2))): box(m,(0,y,.66),(w+.2,.36,.3),'x',vi)
    for x in(-w/2+.15,-w/6,w/6,w/2-.15): box(m,(x,(g+h)/2,.66),(.30,h-g,.24),'x',vi)
    n=max(1,round((h-g)/4.2));dy=(h-g)/n
    for i in range(n):
        for x in((-w/3,w/3) if r.random()<.6 else (0,)): janela_(m,l,x,g+dy*(i+.52),1.35,2.2,.62,r.random()<luz,('#ffb455','#ff9c40','#ffc878')[r.integers(3)])
        s=1 if r.random()<.5 else -1
        if n>1: a,b=np.array([-s*w/6,g+dy*i,.68]),np.array([s*w/6,g+dy*(i+1),.68]);d=b-a;box(m,(a+b)/2,(.24,np.linalg.norm(d),.16),'x',vi,align(np.array([0,1.,0]),d))
    H_=h+w*.85
    for s in(-1,1):
        for k in range(4): a,b=k/4,(k+1)/4;P_=lambda q,z:np.array([s*(w/2+.6)*(1-q),h-.5+(H_-h+.5)*q,z]);m.quad(P_(a,1.1+.12*(k%2)),P_(b,1.1),P_(b,-4.4),P_(a,-4.4),t_*r.uniform(.85,1.2),'x',v=.10)
    m.tri(np.array([-w/2,h-.1,.62]),np.array([w/2,h-.1,.62]),np.array([0,H_-.5,.62]),pl*.9,'x');janela_(m,l,0,h+w*.22,.9,1.4,.60,r.random()<.5)
    x=w*r.uniform(-.3,.3);box(m,(x,h+w*.6,-2.6),(1.1,w*.75,1.1),'x',pe*.8);box(m,(x,h+w*.98,-2.6),(1.4,.3,1.4),'x',pe)
    if porta:
        for s in(-1,1): box(m,(s*1.55,2.5,.05),(.42,5.0,.6),'x',pe*1.25)
        box(m,(0,5.15,.05),(3.6,.5,.7),'x',pe*1.3);box(m,(0,.1,.5),(3.4,.3,1.4),'x',pe*1.1)
        if porta==1: q=folha()[0:2];m.t+=[list(x+[-1.3,0,-.05]) for x in q[0]];m.c+=list(q[1]);m.j+=['x']*len(q[1]);m.e+=[0]*len(q[1])
    a,b=static(m),static(l);b[2][:]=1.7;return a,b
@unico
def folha(w=2.6,h=4.85):
    """folha de porta de madeira, dobradica em x=0"""
    m=M();c=srgb('#5a3a28')
    for i in range(4): box(m,(w*(i+.5)/4,h/2,0),(w/4-.05,h,.22),'x',c*don.rng.uniform(.8,1.15))
    for y in(.2,.78): box(m,(w/2,h*y,.0),(w,.22,.32),'x',srgb('#33292a'))
    lathe(m,[(-.05,.14),(.05,.14)],'x',srgb('#9a8455'),(w*.86,h*.48,.18),rot('x',90),seg=7);return static(m)
@unico
def mesa():
    m=M();c=srgb('#4a2f24')
    for i in range(-9,9): box(m,(i*1.6,-.25,0),(1.54,.5,16),'x',c*don.rng.uniform(.75,1.15))
    box(m,(0,-.9,8.1),(29,1.0,.4),'x',c*.8);return static(m)
def vela(o,t,s=1.,k=1.):
    m=M();lathe(m,[(0,.9),(.18,.95),(.26,.5)],'x',srgb('#8a6a34'),o,seg=9);lathe(m,[(.2,.36),(2.0,.34)],'x',srgb('#d9c9a6'),o,seg=8);p=np.array(o)+[0,2.1,0];return join(static(m),fogo(p+np.random.default_rng(1).normal(0,.03,(7,3)),t,.30*k,.95,1.5,1) if k>.05 else None)
def mao_acena(t,k=1):
    """dedos ondulando num tchau"""
    p=MAOS['aberta'].copy();q=np.arange(8)//2;p[:8]+=k*34*np.clip(np.sin(t*10.5-q*.95),0,1);return p
def sala_tv(m):
    """sala com a TV de tubo na mesa: a tela fica em (0,6.6,-3.35), 7.8 x 5.2, e o que aparece nela e montado na frente, em z -3.3 a -1.9"""
    box(m,(0,-.3,0),(40,.6,40),'x',srgb('#3a2c2a'));box(m,(0,9,-6),(40,20,.5),'x',srgb('#2c2734'));box(m,(0,3,-2.2),(11,.4,5),'x',srgb('#6a4630'))
    for x in(-5,5): box(m,(x,1.4,-2.2),(.4,2.8,4.4),'x',srgb('#4c3222'))
    box(m,(0,3.5,-2.6),(2.4,.6,1.2),'x',srgb('#17161b'));
    for x in(-4.05,4.05): box(m,(x,6.6,-2.6),(.4,5.4,1.6),'x',srgb('#17161b'))
    for y in(3.95,9.25): box(m,(0,y,-2.6),(8.5,.4,1.6),'x',srgb('#17161b'))
    for x,y,c in((-7.5,9.5,'#7a2c22'),(7.4,10,'#2d4c60')): box(m,(x,y,-5.6),(2.6,3.6,.1),'x',srgb(c))
    box(m,(1.4,3.35,-.6),(1.5,.28,.7),'x',srgb('#26242c'));box(m,(-4.4,3.7,-.9),(.7,1,.7),'x',srgb('#a4452c'))
# ---- do video do bichinho: curva, sumir em luz, corda e a mao do ceu
V=lambda *a:np.array(a,float)   # ponto
def poly(P,k):
    """ponto numa curva suave que passa por P; k de 0 a 1"""
    n=len(P)-1;x=min(.99999,max(0,k))*n;i=int(x);f=x-i;q=lambda j:np.array(P[min(n,max(0,j))],float);a,b,c,d=q(i-1),q(i),q(i+1),q(i+2);return .5*((2*b)+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3)
def livre(k): return 1-(1-min(1,max(0,k)))**3
def some(q,k,t,cor='#ffd98a',seed=0):
    """a pessoa vira pontinhos de luz que sobem (saiu do jogo). k 0..1; ao contrario, ela volta"""
    if k<=0: return q
    if k>=1: return None
    r=np.random.default_rng(seed).random((len(q[2]),3));c=q[0].mean(1);h=(c[:,1]-c[:,1].min())/max(1e-6,np.ptp(c[:,1]));v=np.clip((k*1.7-.55*(1-h)-.25*r[:,0])/.9,0,1);z=(1-v)**.8*np.where(v>0,1,1);up=np.stack([(r[:,1]-.5)*2.4*v,5.*v**1.5*(.5+r[:,0]),(r[:,2]-.5)*2.4*v],1);T=(q[0]-c[:,None])*z[:,None,None]+c[:,None]+up[:,None];m=v>.03;C=q[1].copy();E=q[2].copy();C[m]=C[m]*(1-np.clip(v[m,None]*3,0,1))+srgb(cor)*np.clip(v[m,None]*3,0,1);E[m]=np.maximum(E[m],2.6*np.clip(v[m]*3,0,1));i=z>.02;return T[i],C[i],E[i]
def corda(a,b,k,t,cai_=.9,c='#c9a56a'):
    """corda de a ate b, com fitas vermelhas; k = quanto ja esticou"""
    if k<=0: return None
    a,b=V(*a),V(*b);n=10;P=[a+(b-a)*k*j/n-[0,cai_*4*(j/n)*(1-j/n)*k*(1+.12*math.sin(t*3)),0] for j in range(n+1)];m=M()
    for j in range(n): d=P[j+1]-P[j];box(m,(P[j]+P[j+1])/2,(.16,np.linalg.norm(d)+.05,.16),'x',srgb(c),align(V(0,1,0),d))
    for j in range(1,n,2): w=.22+.1*math.sin(t*4+j);m.tri(P[j]+[-.3,0,.1],P[j]+[.3,0,.1],P[j]+[w-.2,-1.5,.15],srgb('#b8322a'),'x')
    return static(m)
def mao_do_ceu(o,t,pose='pinca',s=6.):
    """mao gigante que desce das nuvens: a ponta dos dedos fica em o. Manga azul com barra dourada"""
    T,tp=mao(-1,dedos(pose,t,.15));p0=(tp[3][0]+tp[4][0])/2;T=(T-p0)*s;q=(T,np.tile(srgb('#e9b48a'),(len(T),1))*(.9+.2*don.np.random.default_rng(1).random((len(T),1))),np.zeros(len(T)));m=M();c=(V(-1.12,6.3,0)+rot('z',-13)@V(0,-2.0,0)-p0)*s;az,ou=srgb('#34506e'),srgb('#d9a13c');lathe(m,[(0,2.3),(1.6,2.7),(30,5.4)],'x',az,c,rot('z',-13)@I,seg=10,cap=(1,0));lathe(m,[(-.2,2.5),(1.3,2.9)],'x',ou,c,rot('z',-13),seg=10,cap=(0,0));a=static(m);return join((q[0]+V(*o),q[1],q[2]),(a[0]+V(*o),a[1],a[2]))
def limpo(d,c): g=dict(G[c]);f=g['fog'];g['fog']=(f[0],d,f[2],f[3]);return g   # o mesmo clima com menos nevoa, para camera longe
def rota(L,u):
    """[(instante, valor)] com chegada macia"""
    if u<=L[0][0]: return np.array(L[0][1],float)
    for (a,p),(b,q) in zip(L,L[1:]):
        if u<b: return mix(p,q,sm((u-a)/(b-a)))
    return np.array(L[-1][1],float)
