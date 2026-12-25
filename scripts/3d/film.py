"""Cenas 3D do Donecker. uso:
  python3 scripts/3d/film.py <slug> stills 540x960 1.5 saida.png cena:0.5 ...     (quadros de teste)
  python3 scripts/3d/film.py <slug> render 1080x1920 1.5 saida.mp4 1/1  (video)
Le productions/<slug>/video3d.json (voz pronta) ou plan.json (tempos estimados)."""
import sys,math,json,subprocess,os,re,numpy as np
from PIL import Image,ImageDraw,ImageFont
from eng import *;from don import *
import don
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'));FPS=30
sm=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
mix=lambda a,b,k:np.array(a,float)*(1-k)+np.array(b,float)*k
def static(m): return np.array(m.t),np.array(m.c),np.array(m.e,float)
def join(*a): a=[q for q in a if q is not None and len(q[2])];return [np.concatenate([q[i] for q in a]) for i in range(3)]
def put(q,o=(0,0,0),yaw=0,s=1,R=None): return (q[0]*s)@(rot('y',yaw) if R is None else R).T+np.array(o,float),q[1],q[2]
def tint(q,c,k,e=None):
    g=q[1].mean(1,keepdims=True)*1.5*srgb(c)*1.6;return q[0],q[1]*(1-k)+g*k,(q[2] if e is None else np.full(len(q[2]),e))
rg=np.random.default_rng(12)
def ground(c,ext=60,n=44,seed=1,amp=.28,flat=4,slope=0):
    r=np.random.default_rng(seed);u=np.linspace(-1,1,n);xs=np.sign(u)*np.abs(u)**1.5*ext;g=np.zeros((n,n,3));m=M()
    for i in range(n):
        for k in range(n):
            d=math.hypot(xs[i],xs[k]);j=(ext/n)*.22*min(1,d/20);g[i,k]=[xs[i]+r.uniform(-j,j),-.02+(r.uniform(-amp,amp)-amp)*min(1,d/flat)*(1+d/30)+slope*xs[k],xs[k]+r.uniform(-j,j)]
    for i in range(n-1):
        for k in range(n-1): m.quad(g[i,k],g[i+1,k],g[i+1,k+1],g[i,k+1],srgb(c),'x',v=.13)
    return m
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
    a=dict(G[mood]);a.update(k);s=np.array([math.sin(t*61),math.cos(t*53),math.sin(t*47)])*shake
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
DN=lambda *a,**k:posed(*a,**k)[:3]
def fallpose(k): return {'root':(-86*k,0,0),'armL':(-60*k,0,50*k),'armR':(-60*k,0,-50*k),'thighL':(-20*k,0,0),'shinL':(35*k,0,0),'head':(-14*k,0,0)}
# ---- cenas: f(tempo na cena, duracao, tempo total)
def s_queda(u,D,t):
    hit=.85;a=172-112*min(1,max(0,(u-.12)/(hit-.12)))**2.6;k=sm((u-hit)/.45);fly=max(0,u-hit);sl=min(1,fly/.7)
    y=max(0,7*sl*(1-sl))+.75*k;d=DN(stance() if u<hit else fallpose(k),('medo' if u<hit+.1 else 'dor'),(0,y,-2.5*sm(fly/.8)),t=t,wind=.5+.8*(u>hit),back=.4,sword=GUARD if u<hit else None)
    q=join(RUIN,d,put(giant(t,a),(-5.2,-.4,21)),MOON,burst((0,.5,1),u-hit,130,v=26,sz=.3),burst((0,.5,1),u-hit,60,'#8fa0c0',5,18,.5,1.2),motes(t,40,(0,8,6),(22,16,24),8,'#9fc0ff',.045,.35))
    fl=max(0,1-fly/.35) if u>hit else 0
    return cam(q,(4.5-4*sm(u/D),2.6+7*sm(fly/1.4),-15.5-6.5*sm(fly)),(-1.0,8.6-2.4*sm(fly/1.5),6),56,'lua',[(0,3,0,9*fl,5*fl,2*fl,9),(-5,28,12,1.6,.35,.12,5)],(0,6,4),26,.5*max(0,1-fly/.6)*(u>hit),t,expo=1.35+1.6*fl)
def s_contador(u,D,t):
    n=9;x=min(.9999,(u/(D*.80))**.8)*n;i=int(x);f=x-i;k=sm((f-.18)/.4) if u<D*.8 else 1;r=np.random.default_rng(i);y=r.uniform(-150,150);p=(r.uniform(-1.5,1.5),.75*k+5*k*(1-k),0)
    d=DN(fallpose(k),'dor' if k>.35 else ('surpreso','medo','bravo','medo','ironico')[i%5],p,y,t=t,wind=.8,fala=k<.35);ang=math.pi+[.0,.5,-.45,.25,-.7,.7,-.2,.35,0][i%9]
    q=join(GREY,MOON,put(giant(t,60+110*(1-min(1,f*5)) if u<D*.8 else 40),(p[0]-5,-.4,24)),d,burst((p[0],3,0),(f-.15)*D*.8/n,50,seed=i,v=16),motes(t,30,(0,6,0),(20,14,20),4,'#ff7a40',.05,.8))
    fl=max(0,1-abs(f-.2)/.12) if u<D*.8 else 0
    return cam(q,(15*math.sin(ang),3+r.uniform(1,5),15*math.cos(ang)),(p[0],4.6-1.6*k,2),50,'lua',[(p[0]+2,4,3,6*fl,2*fl,1*fl,8)],shake=.3*fl,t=t)
def s_despertar(u,D,t):
    k=sm((u-D*.42)/(D*.42));a=1-sm((u-D*.4)/(D*.3));p={'root':(-86*a,0,0),'bob':-3.05*math.sin(math.pi*k)*.55,'thighL':(-70*math.sin(math.pi*k),0,4),'thighR':(-60*math.sin(math.pi*k),0,-4),'shinL':(72*math.sin(math.pi*k),0,0),'shinR':(66*math.sin(math.pi*k),0,0),'spine':(16*math.sin(math.pi*k),0,0),'head':(4,30*k,0),'armL':(-20*a,0,25*a+4),'armR':(-20*a,0,-25*a-4)}
    q=join(CAMP,DN(p,mixe(expr('dormindo'),expr('surpreso') if u<D*.72 else VOZ['expr'],sm((u-D*.36)/.25)),(-.9,.75*a,1.2+3*a),25,t=t,wind=.12),flame((2.9,.35,2.2),t),motes(t,46,(2.4,5,1.5),(6,10,5),3))
    return cam(q,(-3+3*sm(u/D),2.2+3*k,16.5),(.8,2.2+2.4*k,1),42,'fogo',FIRE(t),(0,4,-1),expo=1.25*sm((u-D*.18)/(D*.2)))
def s_fogueira(u,D,t):
    k=sm(u/D);q=join(CAMP,DN(sitp(t,**gesto(t,.8,-42,-28)),None,(-.9,0,-1.0),38,t=t,wind=.08),flame((2.9,.35,2.2),t,1.1),motes(t,60,(2.4,5,1.5),(6,10,5),3));a=math.radians(48-52*k)
    return cam(q,(1+13.5*math.sin(a),4.6-.6*k,.6+13.5*math.cos(a)),(.6,3.5,.2),38,'fogo',FIRE(t,1.1),(0,4,-1))
def s_maldicao(u,D,t):
    c=D*.42;x=max(0,u-c)/(D-c)*3;f=x%1;k=0 if u<c else (sm(f/.35) if f<.5 else 1-sm((f-.55)/.4));gl=.5+.5*math.sin(t*5);m=M()
    for i in range(30):
        a=i*math.pi/15+t*.5;r=4.5+.18*math.sin(i*3+t*7);p=lambda r,a:np.array([r*math.cos(a),7.2+r*math.sin(a),-5.]);h=.55+.45*math.sin(i*2.3+t*9)
        m.tri(p(r-.16,a),p(r-.16,a+.22),p(r+h,a+.17),srgb('#ff6a1c'),'x',2.6)
    d=DN(idle(t,**gesto(t,.5)) if k<=0 else fallpose(k),mixe(VOZ['expr'],expr('dor'),sm(k*2)),(0,.75*k,0),t=t,wind=.4)
    z=sm(u/D);q=join(GREY,d,static(m),motes(t,60,(0,6,-2),(14,14,8),3,'#ff7a30',.06,2.4));return cam(q,(1.5-3*z,3.4,21-3.5*z),(0,5.4-.8*k,0),40,'breu',[(0,7.2,-3.5,2.6+gl,.9,.2,6),(-5,3,7,.55,.25,.12,7)])
def s_preco(u,D,t):
    k=u/D;L=[]
    for i in range(6):
        g=i/5;p=idle(t*(1-g*.7)+i,spine=(4+20*g,0,0),head=(6+26*g,8*math.sin(t*.6+i)*(1-g),0));L.append(tint(DN(p,('ironico','serio','triste','medo','vazio','vazio')[i],(-5.6*i,0,0),t=t+i,wind=.2*(1-g),fala=i<4),'#77757c',min(1,g*1.15)))
    x=1-29.5*sm(k*.98);q=join(GREY,*L,motes(t,90,(x,6,2),(22,14,14),5,'#a8a4a8',.07,-.9,.9));return cam(q,(x+4.5,5.4,14.5),(x-.8,5.2,0),40,'cinza',[(3,6,7,1.9,.9,.35,6)],(x,4,0))
def s_vazios(u,D,t):
    k=sm(u/D);L=[]
    for i in range(17):
        r=np.random.default_rng(i+40);a,R=r.uniform(0,6.28),r.uniform(6,24);v=r.uniform(.5,1.1);h=r.uniform(0,360);x=R*math.cos(a)+math.sin(math.radians(h))*v*(u-D/2);z=R*math.sin(a)-4+math.cos(math.radians(h))*v*(u-D/2)
        if math.hypot(x,z)<3.2 or (z>8 and abs(x)<5): continue
        L.append(put(VAZ[i%4],(x,.12*abs(math.sin(t*2.2+i)),z),0,R=rot('y',h)@rot('z',5*math.sin(t*2.2+i))))
    q=join(GREY,DN(idle(t,head=(-2,50*math.sin(u*.9),0)),None,t=t,wind=.25),*L,motes(t,80,(0,6,2),(26,14,20),5,'#a8a4a8',.06,-.7,.9));return cam(q,(-3+4*k,4.2+4.5*k,13+9*k),(0,4.8,0),46,'cinza',[(2,6,6,1.0,.55,.25,6)],ext=26)
def s_nome(u,D,t):
    k=sm((u-D*.42)/(D*.14))*(1-sm((u-D*.90)/(D*.08)));z=sm(u/D);n=put(DEAD if k<.5 else LIVE,(0,.03*math.sin(t*2),0),-14+5*math.sin(t*.7));n=(n[0],n[1],n[2])
    L=[put(VAZ[i%4],(-9+i*5,0,-9-3*(i%2)),30*i) for i in range(5)] if k<.5 else []
    q=join(GREY if k<.5 else CAMP,n,*L,motes(t,60,(0,6,2),(12,12,10),5,'#ffb060' if k>.5 else '#a8a4a8',.05,1 if k>.5 else -.7,2.2 if k>.5 else .9))
    fl=max(0,1-abs(k-.5)*3) if 0<k<1 else 0
    return cam(q,(2.2-1.2*z,7.4,11-2.8*z),(0,6.7,0),40,'fogo' if k>.5 else 'cinza',[(4,6,6,3.2,1.6,.6,7)] if k>.5 else [],expo=1.3+3*fl)
def s_pergunta(u,D,t):
    k=sm(u/D);q=join(GREY,DN(idle(t,head=(0,-34+38*sm(u/(D*.5)),0),**gesto(t,1)),None,t=t,wind=.25),*[put(VAZ[i%4],(-12+i*4.6,.1*abs(math.sin(t*2+i)),-10-4*(i%2)),40*i+t*6) for i in range(6)],motes(t,60,(0,7,2),(14,12,10),5,'#a8a4a8',.05,-.7,.9))
    return cam(q,(1.6-1.4*k,7.2,11.5-3*k),(0,7.5,0),42,'cinza',[(4,8,7,1.7,.85,.35,7)])
def s_motivo(u,D,t):
    k=sm((u-D*.5)/(D*.4));s=.16+.95*k;up=sm((u-D*.72)/(D*.24))
    p=sitp(t);b=idle(t,head=(4,24,0));p={j:tuple(mix(p.get(j,(0,0,0)),b.get(j,(0,0,0)),up)) if j!='bob' else p['bob']*(1-up) for j in set(p)|set(b)}
    q=join(CAMP,DN(p,None,(-.9,0,-1+.9*up),40,t=t,wind=.1+.2*up),flame((2.9,.35,2.2),t,s),motes(t,int(8+70*k),(2.4,5,1.5),(6,10,5),3));z=sm(u/D);return cam(q,(6-4*z,3.2+1.8*up,12.5+3*up),(1.1,2.7+1.9*up,.5),38,'fogo',FIRE(t,.22+1.0*k),(0,4,-1),expo=1.05+.25*k)
def s_guerreiro(u,D,t):
    if u<D*.66:
        k=u/(D*.66);laugh=.05*math.sin(t*19)*(1 if .28<k<.5 else 0)
        q=join(CAMP,put(SIT,(-.5,laugh,-1.0),38),DN(idle(t,head=(4,0,0),**gesto(t,.6)),None,(6.6,0,.2),-75,t=t,wind=.15),flame((2.9,.35,2.2),t),motes(t,46,(2.4,5,1.5),(6,10,5),3));return cam(q,(5.5-4*sm(k),5.0,27-2.5*k),(2.9,4.3,0),42,'fogo',FIRE(t),(1,4,-1))
    v=u-D*.66;Dd=D*.34;k=sm(v/Dd);q=join(RUIN,put(LOST,(0,.05*math.sin(t*3),4-2.5*k),180,R=rot('y',180)@rot('z',6*math.sin(t*1.7))),DN(idle(t,head=(-2,0,0)),'medo',(2.6,0,-6),t=t,wind=.3),motes(t,40,(0,6,2),(18,12,16),8,'#9fc0ff',.045,.35))
    return cam(q,(-2.6+1*k,7.2,-20+2.5*k),(.9,5.4,2),42,'lua',[(0,8,0,.9,.25,.1,4)],(0,4,0),expo=1.15)
def s_tela(u,D,t):
    off=u>D*.80;z=sm(u/(D*.8));m=M()
    box(m,(0,-.3,0),(40,.6,40),'x',srgb('#3a2c2a'));box(m,(0,9,-6),(40,20,.5),'x',srgb('#2c2734'));box(m,(0,3,-2.2),(11,.4,5),'x',srgb('#6a4630'))
    for x in(-5,5): box(m,(x,1.4,-2.2),(.4,2.8,4.4),'x',srgb('#4c3222'))
    box(m,(0,3.5,-2.6),(2.4,.6,1.2),'x',srgb('#17161b'));
    for x in(-4.05,4.05): box(m,(x,6.6,-2.6),(.4,5.4,1.6),'x',srgb('#17161b'))
    for y in(3.95,9.25): box(m,(0,y,-2.6),(8.5,.4,1.6),'x',srgb('#17161b'))
    for x,y,c in((-7.5,9.5,'#7a2c22'),(7.4,10,'#2d4c60')): box(m,(x,y,-5.6),(2.6,3.6,.1),'x',srgb(c))
    box(m,(1.4,3.35,-.6),(1.5,.28,.7),'x',srgb('#26242c'));box(m,(-4.4,3.7,-.9),(.7,1,.7),'x',srgb('#a4452c'))
    back=slab((0,6.6,-3.35),(7.8,5.2,.1),'#0a0a0e' if off else '#2a3654',0 if off else 1);L=[static(m),back]
    if not off:
        n=int(u*1.15);f=u*1.15-n;k=sm((f-.55)/.2);d=DN(fallpose(k) if k else walk(u*7),'dor' if k>.3 else 'determinado',(0,.75*k,0),62,t=t,wind=.3);L+=[put(d,(-1.6+f*2.6,4.2,-2.5),s=.42),put(flame((0,0,0),t,.6),(2.9,4.2,-2.5))]
    on=0 if off else 1;fl=1 if off and u<D*.80+.06 else 0
    q=join(*L);return cam(q,(4.5-4.4*z,8.2,31-11.5*z),(0,6.0,-2.5),40,'breu',[(0,6.6,1.0,.9*on,1.2*on,2.0*on,8),(9,14,8,1.0,.55,.32,14)],expo=1.5 if on else 1.5+2*fl)
def s_parado(u,D,t):
    k=sm(u/D);p=idle(1.0,spine=(9,0,0),head=(18,0,0));q=join(GREY,tint(DN(p,mixe(expr('triste'),expr('vazio'),sm(u/(D*.7))),t=1+.15*u,wind=.05,fala=u<D*.45),'#77757c',.35+.65*sm(u/(D*.6))),motes(t,150,(0,8,4),(26,18,26),5,'#b5b0b4',.075,-1.3,.9));l=1-sm((u-D*.35)/(D*.5));return cam(q,(1.5*k,6.2+3*k,12+17*k),(0,5.2,0),40,'cinza',[(3,8,6,1.5*l,.9*l,.4*l,7)],expo=1.2-.72*sm((u-D*.35)/(D*.6)))
def snow(t,c): return motes(t,190,c,(34,24,34),6,'#eef4ff',.09,-4,1.1,1.2)
def s_neve(u,D,t):
    a=D*.60;k=sm((u-a)/(D-a));z=-3+.12*math.sin(t*23)*(u<a)+7*k;Rc=rot('x',-math.degrees(math.atan(SL)));o=lambda z:(0,SL*z+.05,z);L=[put(CAR,o(z),R=Rc)];cm=sm((u-a+.6)/1.)
    for i in range(3 if cm>.01 else 0):
        zz=z-6.2-9*(1-cm)-.4*abs(i-1);L.append(put(HELP[i],(-2.1+2.1*i+(1-cm)*(i-1)*3,SL*zz+.12*abs(math.sin(t*6+i)),zz),R=rot('x',14*cm)))
    q=join(SNOW,TREES,*L,snow(t,(0,8,0)),motes(t,60,(0,SL*z+1.2,z-4.6),(4.5,2.4,3),3,'#ffffff',.13,7,1.1,.8) if u<a+.8 else None);v=sm(u/D)
    if u<a*.52: c=u/(a*.52);return cam(q,(9.5-3.5*c,5.6-1.2*c,z+17-3*c),(-.3,2.6+SL*z,z),40,'neve',[(0,2.5+SL*z,z+8,3,2.4,1.2,7)],(0,3,0),26,.05,t)
    return cam(q,(23-3*v,8.5+1*v,1-7*v),(0,3.2+SL*z,z-2.6*cm),42,'neve',[(0,2.5+SL*z,z+9,4.5,3.6,1.8,8),(0,2.5+SL*z,z-6,2.2,.35,.2,5)],(0,3,0),26,.05*(u<a),t)
def s_sumiram(u,D,t):
    k=sm(u/D);z=10+13*k;Rc=rot('x',-math.degrees(math.atan(SL)));L=[put(CAR,(0,SL*z+.05,z),R=Rc)];f=sm((u-D*.5)/(D*.45))
    for i in range(3):
        zz=-3-1.2*abs(i-1)-6*f;q=put(HELP[i],(-3+3*i,SL*zz,zz),180*sm((u-D*.42)/(D*.15)));L.append((q[0],q[1]*(1-f)+np.array([.20,.25,.36])*f*1.2,q[2]))
    if f>.93: L=L[:1]
    q=join(SNOW,TREES,*L,snow(t,(0,8,0)));return cam(q,(7.5-2*k,9.5+1.5*k,-25-2*k),(0,4.6,3),44,'neve',[(0,2.5+SL*z,z+9,4.5,3.6,1.8,8),(0,2.5+SL*z,z-6,2.6,.4,.2,6)],(0,3,0),28)
def s_ajuda(u,D,t):
    k=sm((u-D*.18)/(D*.12))*(1-sm((u-D*.80)/(D*.14)));L=[]
    if k>.02:
        for x,i in((-4.3,0),(4.3,1)):
            p=stance();d=tint(DN(p,'determinado',(x,.0,-1),t=t+i,wind=.4,back=.3,sword=GUARD,sem=('hat',),fala=False) if i==0 else put(HELP[1],(x,.06*math.sin(t*3),-1),8*math.sin(t)),'#ffc04a',1);L.append((d[0],d[1]*1.0*k+.001,np.full(len(d[2]),1.0+.35*k)))
    q=join(RUIN,DN(stance(head=(-14,16*math.sin(u*1.4),0)),None,(0,0,0),t=t,wind=.4,back=.3,sword=GUARD),*(L if k>.3 else []),put(giant(t),(5,-.4,33)),MOON,motes(t,int(30+80*k),(0,5,-1),(15,12,8),8,'#ffcf6a',.07,1.8));v=sm(u/D)
    return cam(q,(-2.5+3.5*v,4.8,-24+2*v),(.4,8.0,6),50,'lua',[(-4.6,5,-1,2.2*k,1.4*k,.4*k,6),(4.6,5,-1,2.2*k,1.4*k,.4*k,6),(5,28,26,1.6,.35,.12,5)],(0,6,4),26)
def s_mensagem(u,D,t):
    up=sm((u-D*.66)/(D*.16));dr=sm((u-D*.80)/(D*.14));p=sitp(t);b=idle(t,head=(0,0,0),spine=(0,0,0));p={j:tuple(mix(p.get(j,(0,0,0)),b.get(j,(0,0,0)),up)) if j!='bob' else p['bob']*(1-up) for j in set(p)|set(b)}
    gh=sm((u-D*.42)/(D*.08))*(1-sm((u-D*.86)/(D*.1)));L=[]
    if gh>.3: d=put(HELP[0],(-5.4,.05*math.sin(t*2),.2),62);d=tint(d,'#ffc04a',1);L=[(d[0],d[1]*gh,np.full(len(d[2]),1.25))]
    sw=(tuple(mix((-.2,5.2,1.5),(-.1,5.6,1.6),dr)),(-.62,1,.2)) if u>D*.80 else None
    q=join(CAMP,DN(p,None,(-.9,0,-1+.9*up),22-14*up,t=t,wind=.1+.25*up,sword=sw),flame((2.9,.35,2.2),t,1+.35*dr),*L,motes(t,60,(1,5,1.5),(11,10,6),3));v=sm(u/D);return cam(q,(-2+2.4*v,3.6+1.4*up,17+1.5*up),(-.2,3.4+1.9*up,0),42,'fogo',FIRE(t,1+.3*dr)+[(-5.4,5,1,1.3*gh,.8*gh,.2*gh,4)],(0,4,-1))
def s_48(u,D,t):
    C1=max(1.2,D-1.9)
    if u<C1:
        k=sm(u/C1);q=join(RUIN,DN(stance(.8,head=(-4,10,0)),None,(0,0,-14),0,t=t,wind=.5,back=.5,sword=((-.1,4.75,1.6),(-.75,.8,.35))),motes(t,40,(0,7,-12),(12,12,10),8,'#ffb060',.05,1.2))
        return cam(q,(1.9-1.1*k,7.4,-1.6-2.6*k),(-.1,7.35,-14),40,'cara',[(4,9,-7,2.2,1.0,.4,8)],(0,5,-14),t=t)
    u-=C1;D-=C1
    j=D*.52;run=min(u,j);ph=run*11;z=-9+7.5*run;fly=max(0,u-j)/(D-j);y=10*fly;z+=8*fly;a=60+110*sm(u/j)-75*sm((u-j)/(D-j))
    if fly<=0: d=DN(walk(ph,1.25,spine=(16,0,0),head=(-20,0,0)),'bravo',(0,0,z),t=t,wind=.6,back=1.6,sword=((-.5,4.9,1.3),(-.45,.45,-.75)))
    else:
        h=sm(fly*1.3);d=DN({'spine':(-14+34*h,0,0),'head':(-18,0,0),'thighL':(-60,0,0),'shinL':(70,0,0),'thighR':(10,0,0),'shinR':(60,0,0)},'bravo',(0,y,z),t=t,wind=.8,back=1.4,sword=((0,8.1-1.9*h,1.2+.7*h),tuple(mix((.22,1,-.25),(.1,.75,.8),h))))
    q=join(RUIN,d,put(giant(t,a),(-3,-.4,26)),MOON,motes(t,60,(0,8,z+4),(18,16,20),8,'#ffb060',.06,1.2));return cam(q,(8.5-2*sm(u/D),3.0+1.0*fly,z-17-2*fly),(-.6,8.5+4*fly,z+8),54,'lua',[(-3,28,18,1.8,.4,.14,6),(0,y+8,z+3,2.5*fly,1.5*fly,.6*fly,8)],(0,8,z+4),28,.05,t,expo=1.35+6*max(0,(fly-.86)/.14))
def s_final(u,D,t):
    k=sm(u/D);e=sm((u-D*.45)/(D*.3));m=M()
    for s in(-1,1): box(m,(-3.6+s*.8,15.2,-24),(.95,.34*e+.01,.3),'x',srgb('#ff4a22'),rot('z',-s*14))
    T,C,E=static(m);E[:]=6;q=join(CAMP,DN(idle(t,head=(0,-4+4*math.sin(t*.8),3*math.sin(t*2.2)),**gesto(t,.9)),None,(-.7,0,0),8,t=t,wind=.16,hand=('R',tuple(mix((-1.75,4.1,.4),(-2.35+.38*math.sin(t*9),8.0,.9),sm((u-D*.56)/.45)))) if u>D*.56 else None,sword=((-.05,4.9,1.6),(-.05,-1,.12)) if False else None),flame((2.9,.35,2.2),t,1.1),(T,C,E) if e>.02 else None,motes(t,60,(2.4,5,1.5),(8,10,6),3));return cam(q,(1.2-1.*k,5.6,19-3.4*k),(.3-.75*sm((u-D*.5)/.6),6.3,0),42,'fogo',FIRE(t,1.1),(0,4,-3))
# ==== Dark Souls: voce virou lenha ====
# ---- pecas comuns
from functools import lru_cache
unico=lru_cache(None)
FALAS={}   # cena -> [(palavra sem pontuacao, inicio, fim)], preenchido por timeline()
def em(cena,pref,n=0,fim=False):
    """segundo, dentro da cena, em que a n-esima palavra que comeca com pref e falada"""
    q=[w for w in FALAS.get(cena,[]) if w[0].startswith(pref)];return q[min(n,len(q)-1)][2 if fim else 1] if q else 0
def rampa(u,a,b): return sm((u-a)/(b-a))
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
    m=M()
    for s in(-1,1): box(m,F(s*.35,.14,.90),(.13,.12,.06),'x',srgb('#ffe2a8'),rot('y',s*14))
    K['olhos']=lum(static(m),1.4)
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
# ---- cenas de "voce virou lenha"
VIT=(2.72,8.35,1.05)   # mao erguida do gancho (o ultimo quadro do video termina nela)
CAM0=((3.0,6.9,7.4),(1.95,7.9,.7),38)
def tela(q,eye,at,fov,mood,fires=(),v=.42,luz=(),**k):
    """cam + luzes suaves + vinheta. luz: (poligono 3D, cor, forca, borda)"""
    G['_']=mood if isinstance(mood,dict) else G[mood];im=cam(q,eye,at,fov,'_',fires,**k)
    for P,c,a,b in luz:
        if a>.01: im=clarao(im,proj(eye,at,fov,P),c,a,b)
    return lente(im,v)
def s_lenha(u,D,t):
    ex=1.3;k=rampa(u,ex-.05,ex+.3);vi=em('lenha','virou');c=.25*rampa(u,2.2,3.6)+.75*rampa(u,vi-.25,vi+.45);z=sm(min(1,u/1.15))**.8;b=rampa(u,ex+.35,2.35)
    p=idle(t,spine=(-7*(1-b)+5*b,-10*(1-b),0),head=(-8*(1-b)+(20 if u<vi-.3 else 20-22*rampa(u,vi-.3,vi+.2))*b,16*(1-b),0),armR=(-4-34*b,0,-10-4*b),foreR=(-20-66*b,0,0))
    f=mixe(mixe(expr('feliz'),expr('surpreso'),rampa(u,.85,1.15)),expr('vazio') if u>vi else expr('medo'),rampa(u,2.0,2.5) if u<vi else 1)
    q=posed(p,f,t=t,wind=.35+.7*k*(1-b),hand=('L',tuple(mix(VIT,(1.55,5.5,2.1),b))));Wm=q[3];P,x=pele(Wm,BRACO,120);n=join(carvao(q[:3],c,t),forno(),bacia(),fogueira(t,1.1),fogo(P,t,.58+.1*k,1.7,1.5,1),ardendo(Wm,t,k,260,.62),burst((0,5,.5),u-ex,190,v=24,sz=.24,life=1.),burst((0,5,.5),u-ex,60,'#ff5a14',4,16,.42,.8),motes(t,90,(0,7,0),(15,14,12),8,'#ff9a40',.06,2.2))
    e0,a0,f0=CAM0;v=u-ex;fl=max(0,1-v/.32) if v>0 else 0;g=rampa(u,vi-.2,D);sk=.22*max(0,1-v/.7)*(v>0)
    return tela(n,mix(mix(e0,(1.6,6.4,20.5),z),(.7,7.6,17.5),g),mix(mix(a0,(.2,8.3,0),z),(.1,8.7,0),g),f0+4*z,'forno',[luzf(t,1.1),(1.4,7.5,3.2,2.6*(1-.3*k),1.1,.32,5),(0,5,5,(2.4+7*fl)*k,(1.0+4*fl)*k,(.3+1.6*fl)*k,7)],shake=sk+.012,t=t,expo=1.25+1.1*fl)
def s_festa(u,D,t):
    ac=em('festa','acendi')+.25;es=em('festa','fiquei');fs=em('festa','fogo');rb=1-min(1,u/.75);ag=rampa(u,1.0,1.9)*(1-rampa(u,ac+.35,es));ab=rampa(u,es,es+.55)*(1-rampa(u,fs-.7,fs-.15));x=(u-es-.6)
    k_=dict(bob=-2.15*ag,spine=(24*ag-8*ab,-14*ag,0),thighL=(-80*ag,0,6),shinL=(92*ag,0,0),thighR=(-12*ag,0,-4),shinR=(98*ag,0,0),footR=(20*ag,0,0));olha=(0 if x<.25 else -52*rampa(x,.25,.6)+104*rampa(x,1.0,1.45)-40*rampa(x,1.8,2.1))
    p=idle(t,**k_);p['head']=(-10*ab+16*ag+14*rampa(u,fs-.1,fs+.3),olha*(1-rampa(u,fs-.5,fs-.1))+26*rampa(u,fs-.1,fs+.3)-20*ag,0);p['armR']=(-6-10*ab,0,-8-88*ab);p['foreR']=(-14-26*ab,0,0)
    if rb>0: f='surpreso'
    elif u<es: f='confiante'
    elif u<fs-.1: f=mixe(expr('feliz'),mixe(expr('curioso'),expr('triste'),rampa(x,1.5,2.0)),rampa(x,.75,1.05))
    else: f=mixe(expr('triste'),expr('medo'),rampa(u,fs-.1,fs+.15))
    h=mix((1.75,4.2,.4),(1.0,4.6,2.6),ag);h=mix(h,(3.4,6.5,.5),ab);h=mix(h,(2.0,6.2,2.05),rampa(u,fs-.25,fs+.25));q=posed(p,f,(0,0,0),50*ag,t=t,wind=.18,hand=('L',tuple(h)));Wm=q[3];P,s=pele(Wm,BRACO,110,7);fr=1.05-1.15*rampa(u,fs-.1,D-.25);sz=.5*np.clip((s-fr)*5,0,1)
    fo=1.15*rampa(u,ac,ac+.35)+.9*rb;n=join(q[:3],forno(),bacia(),fogueira(t,fo),burst(BF+[0,1.2,0],u-ac,90,v=13),ardendo(Wm,t,rb,240,.6),burst((0,5,.5),.9*rb if rb<1 else -1,150,v=24,sz=.24,life=1.) if rb>0 else None,fogo(P,t,sz,1.3,1.5,1) if u>fs-.15 else None,cinza(t,(0,8,0),110),motes(t,40,(3.3,5,1),(5,9,5),3) if fo>.3 else None)
    g=rampa(u,0,1.0);w=rampa(u,es,es+1.3);c=rampa(u,fs-.45,fs+.1);eye=mix(mix((1.4,6.2,20),(4.6,4.6,16.5),g),(0.6,8.2,25),w);at=mix(mix((.2,7.8,0),(1.2,4.9,.4),g),(.5,7.4,0),w);eye,at=mix(eye,(2.6,7.2,12.2),c),mix(at,(.9,6.9,.6),c)
    return tela(n,eye,at,40,'forno',[luzf(t,fo),(-5,9,9,.9,.72,.62,9),(2.4,6.8,3.4,2.4*rampa(u,fs,fs+.5),1.0*rampa(u,fs,fs+.5),.3,5)],expo=1.2+1.0*rb**3,shake=.1*rb,t=t)
@unico
def terra():
    """mundo antes do fogo: pedra cinza, arvores de pedra gigantes"""
    global rg;rg=np.random.default_rng(5);don.rng=np.random.default_rng(5);m=ground('#8d9198',100,60,21,.42,6)
    for x,z in((-8,-15),(9,-20),(-15,-27),(17,-33),(-4,-38),(4,-55),(-24,-46),(27,-50),(-12,14),(15,8),(-20,-5),(22,-10),(-34,-24),(36,-28)):
        r=rg.uniform(1.3,2.6);h=rg.uniform(34,70);k=rg.uniform(-5,5);lathe(m,[(-2,r*2.2),(2,r*1.4),(h*.4,r),(h,r*.8)],'x',srgb('#7f838b'),(x,0,z),rot('z',k),seg=8)
        for j in range(3): b=rg.uniform(0,6.28);y=h*rg.uniform(.4,.75);spike(m,(x,y,z),(x+13*math.sin(b),y+9,z+13*math.cos(b)),r*.5,'x',srgb('#7f838b'),5,1)
    for i in range(70): a=rg.uniform(0,6.28);R=rg.uniform(5,48);rock(m,(R*math.sin(a),-.3,R*math.cos(a)),rg.uniform(.3,2.0),'#7c8088')
    T,C,E=static(m);d=np.hypot(T[...,0].mean(1),T[...,2].mean(1));r=np.random.default_rng(1);K=np.array([srgb(c) for c in('#8a5230','#a0662f','#6d6a34','#7b4327','#5d6b38','#b07a36')])[r.integers(0,6,len(d))];K=K*(C.mean(1,keepdims=True)/C.mean())*1.05;return T,C,E,d,K
def s_faisca(u,D,t):
    t0=em('faisca','nasceu');dz=em('faisca','virou');qm=em('faisca','quem');v=max(0,u-t0);R=17*v**1.25;T,C,E,d,K=terra();k=np.clip((R-d)/3,0,1)[:,None];E=E.copy();C=C*(1-k)+K*k;cr=(np.abs(d-R)<.45+.02*R)&(v>0)&(d<70);C[cr]=srgb('#ff6a18');E[cr]=2.2*max(.0,1-v/3.6)+.4;w=rampa(R,4,52);g=rampa(u,dz-.05,dz+.8)
    L=[(T,C,E)]
    for i,(a,r0) in enumerate(((-52,4.6),(48,5.2),(178,4.8),(118,5.6),(-125,5.4))):
        z=rampa(u,qm-.9-.1*i,qm+.6)
        if z<=0: continue
        r=r0+10*(1-z);a=math.radians(a);x=-62*rampa(u,qm+.2,qm+.8);h,_=gente(('#5a4a44','#4a4650','#5d5140','#54453a','#474a4e')[i],'#c08a62',i,False,True,10+6*z,(0,0,0),(-10+x,0,9),(-10+x,0,-9),(-20,0,0),(-20,0,0));L.append(put(h,(r*math.sin(a),.1*abs(math.sin(t*7+i))*(1-z),r*math.cos(a)),math.degrees(a)+180,.62))
    if u<t0-.6:
        co=em('faisca','começo');h=rampa(u,.5,1.0);c=rampa(u,co-.9,co+.1);p=idle(t,spine=(0,-16*h,0),head=(-3,-30*h,0));L.append(tint(DN(p,mixe(expr('curioso'),expr('surpreso'),c),(0,-.55,38),12,t=t,wind=.5,hand=('R',tuple(mix((-1.75,4.1,.4),(-2.9,6.9,-.6),h)))),'#8f949c',.92*c))
    if g>0: rq,I_=rei(t,(-4,0,0),(6,0,0),(-150*g,0,16),(-20,0,-24),(-14,0,0),(-30,0,0));L+=[put(rq,(0,-14*(1-g),-7),0,2.35*(.55+.45*g)),fogo(np.array(I_['L'])*2.35*(.55+.45*g)+[0,-14*(1-g)+1,-7]+np.random.default_rng(1).normal(0,.7,(26,3)),t,1.5*g,4.5)]
    s=.12*rampa(u,t0-.45,t0)+1.25*rampa(u,t0,t0+.7);cc=clima('nevoa','ouro',w);cc['expo']=1.1+.25*w+.9*max(0,1-abs(u-dz-.1)/.35);fl=max(0,1-v/.5)*(v>0)
    n=join(*L,fogo(np.random.default_rng(3).normal(0,1,(34,3))*[.55*s,.1,.55*s]+[0,.3,0],t,.95*s,2.9,1.2,2) if s>.05 else None,burst((0,.8,0),u-t0,120,v=18),motes(t,int(20+70*w),(0,8,3),(22,18,18),5,'#ffb060' if w>.2 else '#d8dbe0',.06,1.2 if w>.2 else .3,2.4 if w>.2 else .9))
    co=em('faisca','começo');a=rampa(u,co-.55,t0+.15);a0=rampa(u,co-.75,co+.5);b=rampa(u,t0+.2,qm+.3);eye=mix(mix((1.8,7.2,55-1.2*u),(-2.5,15,34),a0),(0,3.0,12),a);eye=mix(eye,(5,7.5,27),b);at=mix(mix((0,7.9,38),(0,9,0),a0),(0,1.8,0),a);at=mix(at,(0,5.0,0),b);eye=mix(eye,(2.5,4.5,31),g);at=mix(at,(0,16,-6),g)
    return tela(n,eye,at,44+8*g,cc,[(3.5,9.5,45,1.5*(1-rampa(u,.9,2.2)),1.0*(1-rampa(u,.9,2.2)),.62*(1-rampa(u,.9,2.2)),7),(0,2.5,0,(3.6*s+9*fl),(1.6*s+5*fl),(.45*s+2*fl),7+6*w),(3.5,32*g,-3,5*g,2.6*g,.9*g,16)],cen=(0,8,0),ext=34,t=t,shake=.12*fl)
@unico
def cidade():
    """torres do reino: lista (malha, janelas, atraso)"""
    don.rng=np.random.default_rng(14);r=np.random.default_rng(14);L=[];P=[(-15,-12,30,2.8),(15,-16,36,3.0),(-22,-28,46,3.6),(22,-30,42,3.4),(-10,-34,58,3.8),(11,-40,64,4.2),(-31,-46,60,4.4),(33,-50,66,4.6),(0,-62,88,5.6),(-19,-58,72,4.6),(20,-66,78,4.8),(-17,6,20,2.2),(18,4,22,2.3)]
    for i,(x,z,h,w) in enumerate(P):
        m,l=M(),M();torre(m,x,z,h,w,i+3,'#6a5a62',l)
        for s in(-1,1): torre(m,x+s*w*1.5,z+1.5,h*r.uniform(.35,.55),w*.55,i*7+s+20,'#5d4f5a',l)
        L.append((static(m),lum(static(l),2.2),i*.11,h))
    return L
@unico
def chao_reino(): return static(ground('#6b5546',130,50,33,.25,40))
def pisca_luz(x): return 1. if x<0 else (.05 if x<.14 else .9 if x<.30 else .05 if x<.52 else .6 if x<.62 else .02)
def s_reino(u,D,t):
    er=em('reino','fogo');ap=em('reino','ele',1)+.05;z=sm(u/D);cr=rampa(u,.25,1.75);b=rampa(u,er-.1,em('reino','ergueu')+.2);l=pisca_luz(u-ap);S=2.25;L=[chao_reino()]
    for q,j,a,h in cidade():
        k=rampa(u,er+.15+a,er+1.15+a);y=-(h*1.25+3)*(1-k)+.12*math.sin(t*40+h)*(0<k<1)
        if k>0: L+=[put(q,(0,y,0)),(j[0]+[0,y,0],j[1]*max(.10,l),j[2]*(.02+.98*l))]
    w=rampa(u,ap,ap+.5);rq,I_=rei(t,(-3*b+7*w,0,0),(-10*b+26*w,-14*w,0),(-10-150*b+30*w,0,14),(-10-38*b,0,-20-20*b),(-22+10*b,0,0),(-30,0,0),vento=.2);R=rot('y',180);L.append(put(rq,(0,0,0),180,S));m=(I_['L']*S)@R.T+[0,1.6,0];fk=(.35+.9*b)*(.25+.75*l)
    L+=[fogo(m+np.random.default_rng(1).normal(0,.75,(34,3)),t,1.5*fk,4.4,1.2)]
    for i in range(6): h,_=gente(('#5a4a44','#4a4650','#5d5140')[i%3],'#a87858',i,False,True,-6);L.append(put(h,(-9+3.5*i+(i>2)*.8,0,17+1.5*(i%2)),180+10*(i-2.5),.30))
    cc=clima('salao','ouro',.25+.75*l);cc['fog']=((.50*(.35+.65*l),.25*(.35+.65*l),.10*(.5+.5*l)),.0068,(.055,.045,.10),.95)
    dust=motes(t,70,(0,3,-6),(50,8,40),4,'#c9a06a',.16,2.5,.9) if er<u<er+3 else None
    return tela(join(*L,dust,motes(t,60,(0,14,16),(30,30,20),5,'#ffb060',.09,1.6)),mix((3.0,2.2,30),(9-6*z,3.0,41-3*z),cr),mix((-.5,3.4,4),(.5,17.5-1.0*z,-6),cr),44+12*cr,cc,[(*m,7*fk,3.3*fk,1.0*fk,16)],cen=(0,14,-6),ext=48,t=t,shake=.10*(er+.1<u<er+2.6))
@unico
def paredao():
    don.rng=np.random.default_rng(41);r=np.random.default_rng(41);m=M();c=srgb('#8a6f5e');y=0
    while y<46:
        h=r.uniform(2.4,3.4);x=-30+r.uniform(-2,0)
        while x<30: w=r.uniform(3.4,6.2);z=r.uniform(-.12,.0);a=np.array([x+.06,y+.06,-10+z]);m.quad(a,a+[w-.12,0,0],a+[w-.12,h-.12,0],a+[0,h-.12,0],c,'x',v=.12);x+=w
        y+=h
    m.quad(np.array([-30,0,-10.3]),np.array([30,0,-10.3]),np.array([30,46,-10.3]),np.array([-30,46,-10.3]),c*.3,'x')
    for i in range(-6,7):
        for k in range(-2,7): a=np.array([i*4.+.05,-.02,k*4.+.05]);m.quad(a,a+[3.9,0,0],a+[3.9,0,3.9],a+[0,0,3.9],c*.72,'x',v=.13)
    m.quad(np.array([-60,-.1,-12]),np.array([60,-.1,-12]),np.array([60,-.1,60]),np.array([-60,-.1,60]),c*.22,'x');return static(m)
def s_medo(u,D,t):
    en=em('medo-do-rei','então')-.12
    if u<en:
        pq=em('medo-do-rei','porque');no=em('medo-do-rei','nossa');k=rampa(u,.1,no+.35);S=1.22;rc=rampa(u,pq,no+.2);L=[paredao()];Lz=np.array([1.5,2.2,20.])
        for i,(x,a,c) in enumerate(((-12.5,.72,'#3a1c10'),(7.5,.84,'#3a1c10'),(-8.6,.86,'#1f0e08'),(1.6,.84,'#1f0e08'),(-3.6,1.,'#0b0403'))):
            mg=1.35+1.75*k**1.2*a;z=Lz[2]-(Lz[2]+9.8)/mg;h,_=gente('#4c4a50','#8a7060',i,False,i%2==1,6+4*math.sin(t*2.4+i),(0,8*math.sin(t+i),0),(-14+16*math.sin(t*4+i),0,12+(62*rampa(u,no-.35,no+.2) if i>2 else 0)),(-14-16*math.sin(t*4+i),0,-12-(62*rampa(u,no-.35,no+.2) if i==4 else 0)),(-26,0,0),(-26,0,0));h=put(h,(Lz[0]+(x*.9-Lz[0])/mg,.18*abs(math.sin(t*4+i)),z),180);L.append(sombra(h,Lz,(0,0,1),-9.75+.05*i,c))
        d=1-.8*rc;rq,_=rei(t,(-13*rc,0,0),(-14*rc,10*math.sin(t*1.3)*(1-rc),0),(-30-52*rc,0,20+16*rc),(-30-60*rc,0,-20-16*rc),(-50-30*rc,0,0),(-50-30*rc,0,0));L.append(put(rq,(4.3+.5*rc,0,-3.5+4.2*rc),200,S))
        f=1+.10*math.sin(t*11)+.07*math.sin(t*23);return tela(join(*L,motes(t,40,(0,8,4),(16,16,14),5,'#ff9a40',.05,1.4)),(4.4-1.6*k,5.4-2.0*k,25+3*k),(.2,10.4+3.0*k,-6),50,'salao',[(1.5,6,26,1.75*f,.92*f,.36*f,46)],v=.5,cen=(0,8,-2),t=t)
    v=u-en;DD=D-en;us=em('medo-do-rei','usou')-en;le=em('medo-do-rei','lenha')-en;vi=rampa(v,.35,us-.2);an=rampa(v,us-.35,le-.1);k=rampa(v,le-.25,le+.25);x=mix(-3.6,3.3,an);S=.95;rq,_=rei(t,(6-10*vi*(1-an)+4*an,0,0),(6*(1-vi)-6*an,(1-vi)*-14,0),(-20-52*an*(1-k),0,18+58*k),(-20-52*an*(1-k),0,-18-58*k),(-50+30*k,0,0),(-50+30*k,0,0),vento=.12+.25*an,medo=v<le)
    q=put(rq,(x,.85*rampa(v,us+.45,le-.1)+.10*abs(math.sin(v*7))*(0<an<1),1.0*an),12+74*vi-70*k,S);P=na_malha(q,170,4,lambda c:(c[:,1]<9.4)|(c[:,1]>12.6));q=carvao(q,.65*k,t,5,.14)
    fl=max(0,1-abs(v-le-.05)/.4);n=join(paredao(),bacia(),q,fogueira(t,.8+.75*k),fogo(P,t,.85*k,2.2,1.4,6) if k>.05 else None,burst((3.3,4,1.),v-le+.12,170,v=22,sz=.25,life=1.),motes(t,70,(2.4,6,1.5),(9,12,6),3))
    c=rampa(v,.35,us+.1);ax=mix(x+2.1,3.0,rampa(v,us,le));return tela(n,mix((-2.6,9.6,12.5),(ax+.4,6.4,25),c),mix((-3.4,9.9,0),(ax,7.9,0),c),40,'salao',[luzf(t,1.15+1.1*k),(3.3,8,5,2.2*k+3.5*fl,.95*k+1.7*fl,.28*k+.6*fl,9),(-6,9,9,.55,.42,.40,10)],t=t,shake=.2*fl,expo=1.3+.5*fl)
@unico
def ruir():
    """torres em blocos soltos, para desabar"""
    don.rng=np.random.default_rng(51);r=np.random.default_rng(51);L=[]
    for j,(x,z,h,w) in enumerate(((-9,-9,24,1.9),(9.5,-11,29,2.0),(-15,-22,36,2.6),(15.5,-24,40,2.7),(-6,-32,46,3.0),(6.5,-38,52,3.2),(-22,-36,44,3.0),(23,-38,48,3.2))):
        n=int(h/3.0)
        for k in range(n):
            m=M();y=h/n;q=w*(1-.22*k/n);lathe(m,[(-y/2,q),(y/2-.15,q*.97),(y/2,q*.92)],'x',srgb('#6d5d64'),seg=7)
            if k==n-1: lathe(m,[(y/2,q*1.15),(y/2+4.5,.05)],'x',srgb('#b07a30'),seg=7)
            elif k%2: box(m,(0,0,q*.93),(q*.4,1.1,.2),'x',srgb('#140d12'))
            L.append((static(m),np.array([x,y*(k+.5),z]),(1-(k+.5)/n)*.62+.05*j+r.uniform(0,.08) if k>r.integers(1,3) else 9,r.uniform(-1,1,3),q))
    return L
def disco(a,c,r,e,incl=0,R=165):
    o=np.array([-math.cos(a)*62,14+math.sin(a)*66,-R]);f=o/np.linalg.norm(o);x=np.cross(f,[0,1,0]);x/=np.linalg.norm(x);y=np.cross(x,f);m=M()
    for i in range(18): p,q=i*math.pi/9,(i+1)*math.pi/9;m.tri(o,o+r*(x*math.cos(p)+y*math.sin(p)),o+r*(x*math.cos(q)+y*math.sin(q)),srgb(c),'x',2)
    return lum(static(m),e)
def s_milanos(u,D,t):
    a0=em('mil-anos','ficou')-.35;v=max(0,u-a0);k=min(1,v/(D-a0-.35));e=k*k*(3-2*k);A=-.35+6.283*4.0*e+.9;dia=max(0,math.sin(A));L=[chao_reino()];z=sm(u/D)
    for q,o,ct,r,w in ruir():
        x=(e-ct)*5.2
        if x<=0: L.append((q[0]+o,q[1],q[2]));continue
        y=max(w*.45-.5,o[1]-7*x*x);f=min(1,x/.9);L.append(put(q,o*[1,0,1]+[r[0]*5*f,y,abs(r[2])*4*f],R=eul(r[0]*95*f,r[1]*80*f,r[2]*95*f)))
    rq,_=rei(0,(9,0,0),(24,0,0),(-26,0,24),(-26,0,-24),(-34,0,0),(-34,0,0),vento=.0);q=tint(put(rq,(0,1.5,0),0,1.0),'#1a100d',.93);P=na_malha(q,120,4,lambda c:c[:,1]<9.6);r=np.random.default_rng(6);an=r.uniform(0,6.28,60);ra=r.uniform(1.4,3.4,60);B=np.stack([ra*np.sin(an),r.uniform(.4,1.6,60),ra*np.cos(an)],1);m=M();lathe(m,[(-.4,4.6),(.6,4.0),(1.5,2.9)],'x',srgb('#4a3a34'),seg=11)
    f=.55+.45*rampa(u,em('mil-anos','fogo')-.1,em('mil-anos','voltou')+.2);fl=max(0,1-abs(u-em('mil-anos','voltou'))/.35)
    cc=clima('vigilia','ouro',.75*dia);cc['expo']=1.15+.7*fl;sd=np.array([math.cos(A),max(.15,abs(math.sin(A))),.35]);cc['sun']=tuple(sd)
    n=join(*L,q,static(m),fogo(P,t,.62*f,1.9,1.4,2),fogo(B,t,1.25*f,3.4,1.2,3),estrelas(1-.95*dia,A*57.3*.5),disco(A,'#ffb04a',9,1.5) if math.sin(A)>-.15 else None,disco(A+math.pi,'#cfd8ee',7,1.5) if math.sin(A)<.15 else None,motes(t,80,(0,9,2),(16,18,12),8,'#ff9a40',.07,2.4))
    return tela(n,(4.5-7*z,5.2+1.2*z,25+5*z),(0,11.2+.8*z,-2),50,cc,[(0,4,3.4,4.2*f+4*fl,1.8*f+2*fl,.5*f,8),(0,9,-4,2.6*f,1.1*f,.3*f,9)],cen=(0,8,-6),ext=40,t=t)
def s_proxima(u,D,t):
    b1=em('proxima','maldição')-.25;b2=em('proxima','fogo')-.22
    if u<b1:
        k=rampa(u,.1,b1);s=1.35*(1-k)+.16;n=join(forno('#5f5653'),bacia((0,0,0)),fogueira(t,s,np.array([0,0,0])),fogo(np.random.default_rng(2).normal(0,1,(9,3))*[.2,.04,.2]+[0,.98,0],t,.26,.8),motes(t,int(60*(1-k)+8),(0,5,0),(6,10,5),3),cinza(t,(0,6,2),90))
        cc=dict(clima('forno','vigilia',.4+.6*k));return tela(n,(2.4-1.6*k,4.8-1.6*k,13-5.4*k),(0,3.2-1.6*k,0),40,cc,[luzf(t,s,(0,0,0))],t=t)
    if u<b2:
        v=u-b1;mo=em('proxima','morre')-b1;lv=em('proxima','levanta')-b1;L=[GREY];z=sm(v/(b2-b1))
        for i,(x,zz) in enumerate(((0,2.5),(-3.6,-3.5),(3.8,-3),(-1.4,-9),(5.6,-10),(-6.6,-11),(2,-15),(-4,-19),(7.5,-18))):
            f=rampa(v,mo-.35-.05*i,mo+.12)-rampa(v,lv-.05+.04*i,lv+.55+.05*i);dep=v>lv-.05;h,_=gente(('#5f5a63','#525660','#665850','#55565e')[i%4],'#8f8078',i,False,i%3!=1,10,(8,18*math.sin(t+i),0),(-20-46*(1-f)*dep,0,9),(-20-30*(1-f)*dep,0,-9),(-26,0,0),(-26,0,0),'#ff5a1e' if dep else None)
            if dep: h=carvao(h,.75,t,i,.10,False,'#4a4040')
            sg=1 if i%2 else -1;L.append(put(h,(x,.55*f,zz),R=rot('y',-x*4)@rot('x',-84*f)@rot('z',sg*4*math.sin(t*3+i)*(1-f))))
        return tela(join(*L,motes(t,70,(0,6,0),(16,12,18),5,'#ff7a30' if v>lv else '#a8a4a8',.055,1.2 if v>lv else -.7,2.2 if v>lv else .9)),(1.8-2*z,3.2+1.0*z,18-3.0*z),(0,4.6,-2),44,dict(G['cinza'],fog=((.105,.095,.10),.022,(.035,.032,.042),.9),sunc=(.85,.80,.86,.9)),[(0,2,8,2.6,.95,.30,9)] if v>lv else [(4,8,8,1.5,1.15,.9,9)],t=t)
    v=u-b2;DD=D-b2;aq=em('proxima','aqui')-b2;vc=em('proxima','você')-b2;k=rampa(v,.15,1.5);g=rampa(v,1.05,aq-.1);h=rampa(v,vc-.35,vc+.05);o=np.array([2.7,0,3.4])
    p=idle(t,spine=(0,24*rampa(v,.7,1.3)*(1-g),0),head=(-3,62*rampa(v,.55,1.2)*(1-g)+(-10*math.sin((v-aq)*3))*g*(1-h),6*h));q=DN(p,mixe(expr('curioso'),expr('surpreso'),rampa(v,aq-.1,aq+.3)),(-.7,0,-1.0),188-180*g,t=t,wind=.2,hand=('L',tuple(mix((1.75,4.1,.4),(.35,5.75,1.62),h))) if h>0 else None)
    s=.18+.10*h;n=join(forno('#5f5653'),bacia(tuple(o)),q,fogueira(t,s,o,12),motes(t,14,o+[0,3,0],(2,6,2),3),cinza(t,(0,8,2),110));eye=mix((3.0,1.75,7.4),(.4,6.6,18.5),k);at=mix(o+[0,1.0,0],(.0,6.9,-.6),k);r=.6+.5*h
    return tela(n,mix(eye,(.0,7.2,14.5),rampa(v,aq,DD)),mix(at,(-.5,7.0,-.8),rampa(v,aq,DD)),40,clima('forno','vigilia',.55),[(o[0],2.4,o[2],2.3*r,.95*r,.28*r,7),(-5,9,7,.55,.55,.7,9)],t=t)
@unico
def templo():
    don.rng=np.random.default_rng(61);global rg;rg=np.random.default_rng(61);m=M();c=srgb('#7c716c')
    for k in range(7):
        r0,r1=k*3.2,(k+1)*3.2-.1;n=8+4*k
        for i in range(n): a,b=2*math.pi*i/n+.02,2*math.pi*(i+1)/n-.02;f=lambda r,a:np.array([r*math.sin(a),0,r*math.cos(a)]);m.quad(f(r0,a),f(r1,a),f(r1,b),f(r0,b),c,'x',v=.10)
    m.quad(np.array([-90,-.12,-90]),np.array([90,-.12,-90]),np.array([90,-.12,90]),np.array([-90,-.12,90]),c*.25,'x')
    for i in range(12):
        a=2*math.pi*(i+.5)/12
        if math.cos(a)>.55: continue
        pillar(m,(17*math.sin(a),-.2,17*math.cos(a)),30,1.5,'#6d625e')
    return static(m)
def coroa_no(q,Wm,y=0,s=1.32):
    """encaixa a coroa no chapeu (y = altura acima dele)"""
    T,C,E=_rei()['coroa'];T=(T-[0,11.22,.08])*[s,s*.72,s];T=T@rot('x',-11).T+[0,10.02+y,-.32];return T@Wm['head'][0].T+Wm['head'][1],C*1.15,E
def s_profecia(u,D,t):
    es=em('profecia','escolhido');rr=em('profecia','rei');bo=em('profecia','bonito');pr=em('profecia','preço');k=rampa(u,.1,1.7);cd=rampa(u,es-1.3,rr+.05);b=rampa(u,rr+.1,rr+.5)*(1-rampa(u,pr,pr+.6));up=rampa(u,pr-.35,pr+.85);L=np.array([-7.,27.,-15.])
    p=idle(t,spine=(-6*b-4*k*(1-b),0,0),head=(-20*k*(1-rampa(u,rr,rr+.4))-4*b+30*up,8*b,0),armL=(-6-22*k*(1-b),0,8+20*k*(1-b)+36*b),armR=(-6-22*k*(1-b),0,-8-20*k*(1-b)-36*b),foreL=(-24-82*b,0,0),foreR=(-24-82*b,0,0))
    f=VOZ['expr'] if u<bo-.1 else mixe(expr('ironico'),expr('curioso'),up);q=posed(p,f,t=t,wind=.22);Wm=q[3];P,_=pele(Wm,CORPO+('head',),330,8);fg=rampa(u,rr+.2,pr+.2);N=(0,1,0);cr=coroa_no(q,Wm,11*(1-cd)**1.4)
    F=fogo(P,t,.70,2.3,1.3,4);T=F[0]-L;kk=((.09-L[1])/np.minimum(T[...,1],-.5))[...,None];F2=L+T*kk;F2[...,1]+=.10*np.random.default_rng(1).random((len(F2),1));F2=(F2,F[1]*[1,.8,.7],F[2]*.75);hz=F2[0][...,2].mean(1);F2=[a[hz<3+fg*30] for a in F2]
    n=join(templo(),q[:3],cr,sombra(q[:3],L,N,0,'#0a0504'),sombra(cr,L,N,0,'#0a0504'),F2 if fg>.05 else None,motes(t,110,(0,9,0),(7,18,7),6,'#ffd98a',.055,-.8,2.2),burst(Wm['head'][0]@np.array([0,10.6,0])+Wm['head'][1],u-rr-.03,40,'#ffd070',3,7,.1,.6))
    z=sm(u/D);eye=mix(mix((2.2,3.0,17),(.4,5.4,19),rampa(u,0,rr)),(1.0,8.2,15.0),rampa(u,bo-.4,bo+.3));eye=mix(eye,(3.4,33,19),up);at=mix(mix((0,7.4,0),(0,8.6,0),rampa(u,0,rr)),(0,8.0,0),rampa(u,bo-.4,bo+.3));at=mix(at,(1.3,0,4.6),up)
    S=np.array(L);bm=[(-5.0,60,-24),(3.0,60,-24),(3.9,0,1.5),(-3.9,0,1.5)];bm2=[(-3.6,60,-24),(1.4,60,-24),(2.0,0,.8),(-2.0,0,.8)];a=k*(1-.75*up)
    return tela(n,eye,at,42,dict(G['salao'],sun=tuple(L),sunc=(2.7*k+.1,1.72*k+.1,.62*k+.12,1.0)),[(0,3,7+3*up,.5+1.6*fg,.22+.7*fg,.08+.2*fg,6),(-6,7,9,.35,.28,.30,9)],luz=[(bm,(1,.72,.30),.10*a,30),(bm2,(1,.84,.5),.06*a,18)],cen=(0,4,0),ext=20,t=t)
@unico
def poco():
    don.rng=np.random.default_rng(71);m=M();r=10.5;n=18
    for k in range(24):
        for i in range(n):
            a,b=2*math.pi*(i+.5*(k%2))/n,2*math.pi*(i+1+.5*(k%2))/n;y=k*3.;R=r+don.rng.uniform(-.35,.25);f=lambda q,y:np.array([R*math.sin(q),y,R*math.cos(q)])
            if math.cos((a+b)/2)>.35: continue
            m.quad(f(a+.01,y+.06),f(b-.01,y+.06),f(b-.01,y+2.94),f(a+.01,y+2.94),srgb('#6b6a78'),'x',v=.16)
    return static(m)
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
def s_outravoz(u,D,t):
    ca=1.15;ou=em('outra-voz','outra');pl=em('outra-voz','planos')-.55;qa=max(0,u-ca);k=rampa(u,ca,ca+.12)*(1-rampa(u,ca+.5,ca+1.1));cl=min(1,u/ca);sc=26*(1-cl)*2.2;ab=rampa(u,ou-.05,ou+.45)*(1-(abs(u-em('outra-voz','apagaram')+.1)<.07)*.9);pu=rampa(u,pl+.45,pl+.95);tw=pu*(1+.12*math.sin(t*5))
    if u<ca: p={'spine':(18,0,0),'head':(-20,0,0),'armL':(-110+18*math.sin(t*13),0,48),'armR':(-110-18*math.sin(t*12),0,-48),'foreL':(-30,0,0),'foreR':(-30,0,0),'thighL':(-50+12*math.sin(t*11),0,14),'thighR':(-22-12*math.sin(t*11),0,-14),'shinL':(66,0,0),'shinR':(46,0,0)};f='medo';y=2.6*(1-cl**2)+.4*0;yaw=26*(1-cl)
    else:
        p=pm(idle(t,head=(0,0,0)),{'bob':-1.75,'spine':(30,0,0),'head':(14,0,0),'thighL':(-74,0,10),'shinL':(80,0,0),'thighR':(-30,0,-10),'shinR':(86,0,0),'armL':(-40,0,20),'armR':(-10,0,-30),'foreL':(-20,0,0)},k);tr=rampa(u,ou+.35,ou+.9)*(1-rampa(u,ou+1.6,ou+2.1));p['spine']=(p['spine'][0],-26*tr,0);p['head']=(p['head'][0]-8*tr,-52*tr+8*math.sin(t*1.6)*(1-tr),4*math.sin(t*1.1));f=VOZ['expr'];y=0;yaw=0
    h=('L',tuple(mix((1.75,4.1,.4),(2.75,7.6,.9),tw))) if pu>0 else None;q=posed(p,f,(0,y,0),yaw,t=t,wind=.25 if u>ca else 1.1,back=0,hand=h);Wm=q[3]
    if pu>0:
        Wm=dict(Wm);mv=(0,0,0);T_=tuple(mix((-1.75,4.1,.4),(-2.75,7.2+.5*math.sin(t*2.3)*pu,.9),tw));T0,C0,Jn,E0=don._c['b'];n0=len(q[0]);W2=mats(p);reach(W2,'R',W2['spine'][0]@np.array(T_)+W2['spine'][1]);T=q[0].copy();
        for j in('armR','foreR','handR'): m_=np.where(Jn==j)[0];T[m_]=T0[m_]@W2[j][0].T+W2[j][1];Wm[j]=W2[j]
        q=(T,q[1],q[2],Wm)
    pun=lambda n,s:Wm['hand'+n][0]@np.array([s*1.52,4.55,0])+Wm['hand'+n][1];po=poco();po=(po[0]+[0,(sc%6)-9,0],po[1],po[2])
    if u>ca-.35: m=ground('#4b4854',30,22,6,.2,5);piso=static(m);piso=(piso[0]+[0,-9*(1-cl)*2.2 if u<ca else 0,0],piso[1],piso[2])
    else: piso=None
    lk=(.10*math.sin(t*.9),.0);L=[po,piso,q[:3]]
    if ab>.02: L+=[olho((s*4.0,14.9+.25*math.sin(t*1.1),-6.0),3.2,ab,-s*.16+lk[0]*.6,-.35,s,t) for s in(-1,1)]
    kk=rampa(u,pl,pl+.75);L+=[corrente(pun('L',1),(5.2,27,-3),kk,t),corrente(pun('R',-1),(-5.2,27,-3),kk,t,2)]
    L+=[motes(t,60,(0,8,0),(12,18,10),4,'#8f93b0',.05,14 if u<ca else .5,.9),burst((0,.3,0),u-ca,50,'#8a8694',5,9,.2,.7)];a=ab*(1+.1*math.sin(t*3));z=sm(u/D);v=rampa(u,ou-.2,ou+.9)
    eye=mix((1.2,13-9*cl,19),(1.4-2.2*z,4.2,21.5),v);at=mix((0,6.4,0),(0,9.0,-2),v);return tela(join(*L),eye,at,46,dict(G['vigilia'],fog=((.020,.020,.034),.012,(.006,.006,.012),.9),expo=1.4),[(0,13,-3.5,1.5*a,.5*a,.12*a,8),(-5,10,8,.42,.46,.62,9),(4,3,8,.35*a,.14*a,.05*a,8)],t=t,shake=.05*(u<ca)+.25*max(0,1-qa/.3)*(u>ca),v=.5)
def dirR(d,giro=0): d=np.array(d,float);return align(np.array([0,1.,0]),d)@rot('y',giro)
def velho(t,curva=30,cab=(-6,0,0),k=.9,**a):
    """o rei no fim: curvado, em brasa, espada quase caindo da mao"""
    b=1.2*math.sin(t*1.1);q,I_=rei(t,(curva+b,0,-3),cab,(-30-b,0,10),(-34-b,0,-14),(-20,0,0),(-14,0,0),vento=.10,espada=dirR((-.30+.03*math.sin(t*1.3),-.88,.42)),medo=1,**a);T,C,E=q;T[...,1]=np.maximum(T[...,1],.03);K=_rei();n0=sum(len(K[j][2]) for j in('saia','capa','tronco','gema'));n1=n0+sum(len(K[j][2]) for j in('cabeca','medo','olhos'));f=lambda i,j,*r:carvao((T[i:j],C[i:j],E[i:j]),*r)
    h=f(n0,n1,.80,t,18,.030,False,'#7d6b66');m=len(K['olhos'][2]);h[1][-m:]=srgb('#ffa23a');h[2][-m:]=2.0+.4*math.sin(t*2.1)
    return join(f(0,n0,k,t,17,.13,False,'#31272a'),h,f(n1,len(E),k,t,19,.10,False,'#3b2d28')),I_
@unico
def portal():
    don.rng=np.random.default_rng(81);m=M();c=srgb('#5d5250')
    for s in(-1,1):
        for y in range(16): box(m,(s*(13.2+.2*(y%2)),1.5+3*y,0),(14.6,2.9,3.4),'x',c)
        for k in range(8): box(m,(s*6.1,1.6+3.3*k,.9),(1.2,3.1,2.6),'x',c*1.35)
    for y in range(5): box(m,(0,28.6+3*y,0),(12.4,2.9,3.4),'x',c)
    box(m,(0,27.0,.9),(13.6,1.5,2.9),'x',c*1.4)
    for i in range(-5,6):
        for k in range(0,9): box(m,(i*4,-.25,k*4+.5),(3.9,.5,3.9),'x',c*.8)
    f=M()
    for s in(1,):
        for x in range(4): box(f,(s*(.7+1.36*x),13,0),(1.3,26,.5),'x',srgb('#4a3126'))
        for y in(2.5,9,16,23): box(f,(s*2.75,y,.1),(5.4,.7,.75),'x',srgb('#8b6a3e'));[lathe(f,[(0,.24),(.2,.1)],'x',srgb('#c08a34'),(s*(.7+1.36*x),y,.45),rot('x',90),seg=6) for x in range(4)]
        for i in range(8): a=i*math.pi/4;spike(f,(5.4*0+.05,14,.5),(.05+1.7*abs(math.cos(a)),14+2.6*math.sin(a),.45),.35,'x',srgb('#c08a34'),4,.3)
    return static(m),static(f)
def s_cinzas(u,D,t):
    en=em('cinzas','encontra',1)-.25;mu=em('cinzas','música')-.2
    if u<en:
        k=rampa(u,.25,2.1);z=sm(u/en);w,f=portal();L=[w];an=98*k**1.1
        for s in(1,-1): q=(f[0]*[-s,1,1],f[1],f[2]);L.append(put(q,(s*5.5,0,0),0,R=rot('y',0)@np.eye(3)) if False else (((q[0]-[0,0,0])@rot('y',s*an).T)+[s*5.5,0,-.4],q[1],q[2]))
        fo=forno();fk=fo[0][...,2].max(1)<43;L+=[(fo[0][fk]+[0,-.3,-46],fo[1][fk],fo[2][fk]),DN(walk(u*4.2,.55*(1-rampa(u,en-.9,en-.3)),head=(-10,-8,0)),'neutro',(-2.7,.02,12.5-3.2*z),180,t=t,wind=.35+.4*k,back=-.2),motes(t,120,(0,7,2),(16,16,26),7,'#d8c4b0',.06,-.8,1.1)]
        l=k;dz,_=rei(t,(-3,0,0),(0,0,0),(-8,0,26),(-8,0,-26),(-14,0,0),(-14,0,0),vento=.25);o=np.array([15.5,24,-165.]);m=M();[m.tri(o,o+15*np.array([math.cos(i*math.pi/14),math.sin(i*math.pi/14),0]),o+15*np.array([math.cos((i+1)*math.pi/14),math.sin((i+1)*math.pi/14),0]),srgb('#ffa040'),'x',2) for i in range(28)]
        L+=[put(tint(dz,'#1a0f0c',.96),(6.2,-.3,-40),0,1.3),lum(static(m),3.0)];cc=dict(clima('salao','forno',.35+.65*l),expo=1.25);P=[(-5.4*l,.1,0),(5.4*l,.1,0),(7.5*l,.1,20),(-7.5*l,.1,20)];V=[(-5.4*l,.1,0),(5.4*l,.1,0),(5.4*l,25,0),(-5.4*l,25,0)]
        return tela(join(*L),(1.6-.6*z,3.4,31-5*z),(.3,10.2,0),46,cc,[(0,9,-5,5.5*l,2.7*l,1.1*l,11),(0,2,-1.5,3.2*l,1.5*l,.6*l,8),(4,8,24,.8,.6,.6,10)],luz=[(V,(1,.62,.30),.07*l,40),(P,(1,.62,.32),.10*l,30)],cen=(0,8,6),ext=30,t=t)
    if u<mu:
        v=(u-en)/(mu-en);z=sm(v);q,I_=velho(t,36,(-12,0,0));P=na_malha(q,60,3);return tela(join(forno(),put(q,(1.2,0,0),-34),put(fogo(P,t,.24,1.4,.9,2),(1.2,0,0),-34),motes(t,60,(0,6,0),(6,12,6),8,'#ff8a30',.06,1.8),cinza(t,(0,8,4),170)),(3.0-2.6*z,3.8+.8*z,23-3.5*z),(-.6,6.9,0),42,dict(G['forno'],fog=((.17,.085,.05),.016,(.022,.014,.018),.95)),[(2.5,7.5,8,1.5,.85,.5,8),(-6,7,-4,1.6,.7,.3,8)],t=t)
    z=sm((u-mu)/(D-mu));q,_=velho(t);P=na_malha(q,40,3);d=DN(idle(t,head=(8,0,0),spine=(3,0,0)),'triste',(-5.0,0,0),84,t=t,wind=.22,fala=False);n=join(forno(),put(q,(4.6,0,0),-88),put(fogo(P,t,.22,1.3,.9,2),(4.6,0,0),-88),d,cinza(t,(0,9,4),260,(30,22,30),-.7),motes(t,30,(4.6,6,0),(5,12,5),8,'#ff8a30',.07,1.5),disco(math.pi*.5,'#c4431a',14,2.0))
    return tela(n,(1.4-1.4*z,3.6+.6*z,31-2.4*z),(0,7.8,0),44,dict(G['forno'],sunc=(.95,.50,.25,1.1)),[(0,5,6,.7,.45,.35,8)],t=t)
def cortina(eye,at,x,t,larg=.8,d=3.0,n=210,s=.42):
    """parede de fogo passando rente a camera; x = posicao na tela (-1..1)"""
    f,r,u=eixos(eye,at);g=np.random.default_rng(4);a=g.uniform(-1,1,(n,3));return fogo(np.array(eye)+f*d+(x*1.2+a[:,:1]*larg)*r+(a[:,1:2]*1.5-.5)*u+a[:,2:]*f*.3,t,s,1.0,2.2,4)
def s_espelho(u,D,t):
    a,b=em('espelho','futuro')-.42,em('espelho','esperando',fim=True)+.02;b=min(b,D-.42);z=sm(u/D);dn=a<=u<b;e=rampa(u,.1,a+.3)
    if not dn:
        q,I_=velho(t,24,(8-24*e,8*(1-e),0),.88,olhos=1);c=I_['cab'];P=na_malha(q,26,3);q=join(q,fogo(P,t,.16,1.1,.9,2))
    else:
        q=posed(idle(t,spine=(16,0,0),head=(-12,3*math.sin(t),0)),mixe(expr('triste'),expr('vazio'),.4),t=t,wind=.2,fala=False);c=q[3]['head'][0]@np.array([0,8.25,.2])+q[3]['head'][1];P,_=pele(q[3],('hat','armL','armR'),60,3);q=join(carvao(q[:3],.80,t,5,.09),fogo(P,t,.34,1.2,1.1,2))
    eye=c+[.9-.7*z,.35,10.0-1.3*z];at=c+[0,.35,0];L=[q,forno(),cinza(t,c+[0,0,2],60,(10,10,8)),motes(t,26,c,(6,8,5),8,'#ff8a30',.05,1.8)]
    for h in(a,b):
        if abs(u-h)<.36: L.append(cortina(eye,at,(h-u)/.36*1.7,t,.75))
    w=max(0,1-abs(u-a)/.3,1-abs(u-b)/.3);return tela(join(*L),eye,at,38,'forno',[(c[0]+3.4,c[1]+1.5,c[2]+3.6,(1.9+3*w),(.85+1.3*w),(.30+.4*w),6),(c[0]-4,c[1]+2,c[2]+2,.6,.38,.34,6)],cen=tuple(c),t=t,v=.55)
@unico
def sala2():
    """sala final: saida da esquerda para o fogo, saida da direita para o nada"""
    don.rng=np.random.default_rng(91);m=M();c=srgb('#6f625e');z=-9.
    for y in range(12):
        h=2.6;o=y*h+h/2
        if o<14: P=[(-13.4,9.2),(0,3.6),(13.4,9.2)]
        else: P=[(-15+5.0*i,4.94) for i in range(7)]
        for x,w in P:
            n=max(1,int(round(w/2.6)));[box(m,(x-w/2+w*(i+.5)/n,o,z),(w/n-.06,h-.06,2.4),'x',c) for i in range(n)]
    for s in(-1,1):
        for x in(1.7,8.9): box(m,(s*x,6.9,z+1.4),(.7,13.8,.8),'x',c*1.3)
        box(m,(s*5.3,14.1,z+1.4),(8.6,1.0,1.0),'x',c*1.35)
        for q in(1.8,8.8): m.quad(np.array([s*q,0,z]),np.array([s*q,0,z-26]),np.array([s*q,13,z-26]),np.array([s*q,13,z]),c*.8,'x')
        m.quad(np.array([s*1.8,13,z]),np.array([s*8.8,13,z]),np.array([s*8.8,13,z-26]),np.array([s*1.8,13,z-26]),c*.5,'x')
    for i in range(-5,6):
        for k in range(-10,7): box(m,(i*3.6,-.25,k*3.6),(3.52,.5,3.52),'x',c*.8)
    b=slab((5.3,6.5,z-9),(7.4,14,.1),'#020101',.001);return join(static(m),b)
def s_escolha(u,D,t):
    ac=em('escolha','acender')-.15;vi=em('escolha','ou')-.1;jg=em('escolha','jogo')-.25;f=rampa(u,ac,ac+.6)*(1-rampa(u,vi,vi+.7));e=rampa(u,vi,vi+.8)*(1-rampa(u,jg,jg+.6));b=rampa(u,jg,jg+.6);z=sm(u/D);s=1+.45*f-.62*e;o=np.array([-5.3,0,-15.])
    lk=26*math.sin((u-jg)*2.1)*b;p=idle(t,spine=(0,(16*f-16*e)+lk*.3,0),head=(-3,42*f-42*e+lk,0),armL=(-6-40*f,0,8+10*f),armR=(-6,0,-8));q=DN(p,None,(0,0,.5),180,t=t,wind=.2+.3*e)
    n=join(sala2(),q,bacia(tuple(o)),fogueira(t,1.25*s,o),motes(t,40,o+[0,4,3],(6,9,10),3),motes(t,40,(5.3,6,-3),(7,12,12),4,'#8890a8',.05,-.4,.9))
    fc=1-.55*e;eye=mix((0,5.6,27.5),(-1.6,5.4,24),f);eye=mix(eye,(1.8,5.4,24),e);eye=mix(eye,(0,7.2,30),b);at=mix((0,8.4,-6),(-1.5,8.0,-7),f);at=mix(at,(1.6,8.0,-7),e);at=mix(at,(0,9.0,-6),b);im=tela(n,eye,at,42,dict(G['salao'],expo=1.45*fc,amb=((.035,.026,.024),(.045,.04,.052)),fog=((.018,.012,.012),.010,(.008,.006,.009),.8)),[(-5.3,4.5,-12,6.2*s,2.7*s,.85*s,9),(-4.6,6,-4,1.7*s,.72*s,.22*s,9),(3,9,14,.42,.40,.52,12)],luz=[([(-8.6,.05,-8),(-1.9,.05,-8),(1.2,.05,6),(-8.2,.05,6)],(1,.55,.22),.13*s,26)],cen=(0,6,-4),t=t)
    return im
def parcial(q,k,seed=0): m=np.random.default_rng(seed).random(len(q[2]))<k;return q[0][m],q[1][m],q[2][m]
def brasao(q,e=1.,c='#f0560f',t=0): y=q[0].mean(1)[:,1];g=q[1].mean(1,keepdims=True)**.45;return q[0],srgb(c)*(.30+1.25*g)*(.75+.25*np.sin(y*1.1-t*5)[:,None]**2),np.full(len(q[2]),float(e))
def golpe(tp,x):
    """pose e arma do guerreiro no golpe tp, x de 0 (preparo) a 1 (fim)"""
    a=sm((x-.30)/.22);r=sm(x/.28)
    if tp=='espada': return stance(1,.25*a,spine=(8+16*a,-46*r*(1-a)+40*a,0),head=(-8,30*r*(1-a)-34*a,0)),(tp,mix((-.5,6.9,1.0),(.7,4.7,1.8),a),mix((-.55,1,-.75),(.95,-.12,.75),a))
    if tp=='lanca': return stance(1.1,.45*a,spine=(10+14*a,-34+22*a,0),head=(-10,30-20*a,0)),(tp,mix((-.9,5.3,.4),(-.1,5.5,2.1),a),(.12,.06+.02*x,1))
    return stance(.8,-.2+.5*a,spine=(-12*r+36*a,0,0),head=(6-14*a,0,0)),(tp,mix((-.1,7.4,1.0),(0,5.3,2.1),a),mix((0,1,-.25),(0,.55,.95),a))
def s_soma(u,D,t):
    pi=em('soma','sabe',fim=True);t1=em('soma','terceiro');so=em('soma','soma');al=em('soma','alimentou');g1=em('soma','troca')-.32;g2=em('soma','estilo')-.75;g3=em('soma','luta')-.22;S=1.75
    if u<g1:
        k=rampa(u,t1-.1,t1+1.5);ch=rampa(u,so-.6,al+.4);p=pm({'bob':-2.4,'spine':(44,0,0),'head':(26,0,0),'thighL':(-84,0,8),'shinL':(94,0,0),'thighR':(-20,0,-8),'shinR':(100,0,0),'footR':(20,0,0),'armL':(-30,0,16),'armR':(-20,0,-16),'foreL':(-30,0,0),'foreR':(-20,0,0)},idle(t,spine=(-4*ch,0,0),head=(-4,0,0),armL=(-8,0,22+16*ch),armR=(-8,0,-22-16*ch),foreL=(-30,0,0),foreR=(-30,0,0)),k)
        q,Wm,g,_=guerreiro(p,t,s=S);L=[q];pt=na_malha(q,int(70+90*ch),4,lambda c:(c[:,1]<11.5)|(c[:,1]>16));L.append(fogo(pt,t,.40+.35*ch,1.8,1.3,3))
        for i in range(12):
            a=math.radians(48+(i*5%12)*24);d0=so-1.5+.13*i;x=(u-d0)/1.75
            if x<=0 or x>=1: continue
            w=x**1.35;R=17*(1-w)+.6;y=8.6*sm((x-.62)/.38);sc=.82*(1-.72*sm((x-.6)/.4));o=(R*math.sin(a),y+.12*abs(math.sin(t*8+i)),R*math.cos(a)*.9);yw=math.degrees(a)+180
            h=DN(walk(t*8+i,1.),'serio',t=t+i,wind=.3,fala=False) if i%2==0 else gente('#5a5058','#8a7060',i,False,i%3==1,12,(0,0,0),(-20+25*math.sin(t*8+i),0,9),(-20-25*math.sin(t*8+i),0,-9))[0]
            L+=[put(parcial(brasao(h,1.,'#d8400c' if i%2 else '#f5701a',t),1-.5*sm((x-.7)/.3),i),o,yw,sc),fogo(np.array(o)+[0,5*sc,0]+np.random.default_rng(i).normal(0,1,(8,3))*[.5,2*sc,.5],t,.32*sc+.05,1.2,1.4,i)]
        gh=max(0,math.sin((u-al)*7.5))*rampa(u,al-.2,al)
        if gh>.45: L.append(put(brasao(DN(idle(t),'serio',t=t,fala=False),1.,'#ff8420',t),(0,0,1.7),0,S*.80))
        z=sm(u/g1);return tela(join(forno(),*L,motes(t,int(60+90*ch),(0,9,0),(18,20,16),8,'#ff8a30',.08,2.6)),(3.5-3.5*z,2.6+1.6*z,30+3*k),(0,6.5+4.2*k,0),46,'forno',[(0,8,7,1.6+2.6*ch,.65+1.1*ch,.2+.3*ch,9),(-9,8,4,.9,.5,.35,9)],cen=(0,7,0),ext=22,t=t)
    j=2 if u>=g3 else 1 if u>=g2 else 0;tp=('espada','lanca','cajado')[j];g0=(g1,g2,g3)[j];dur=((g2-g1),(g3-g2),(D-g3))[j];v=u-g0;xx=lambda v:min(1.,v/min(dur,1.15));p,arma=golpe(tp,xx(v));y0=[0,150,20][j]*0
    q,Wm,g,pt=guerreiro(p,t,(0,0,0),(-28,34,0)[j],S,arma,vento=.7);L=[q,fogo(na_malha(q,110,4,lambda c:(c[:,1]<11.5)|(c[:,1]>16)),t,.55,1.8,1.4,3)];Q=[]
    for i in range(9):
        w=v-.022*i
        if w<0: break
        pp,ar=golpe(tp,xx(w));_,_,gg,e=guerreiro(pp,t,(0,0,0),(-28,34,0)[j],S,ar);Q.append(e)
    if len(Q)>2 and np.linalg.norm(Q[0]-Q[-1])>1.2:
        m=M();c0=g(Wm['spine'][0]@np.array([0,5.5,.8])+Wm['spine'][1])
        for i in range(len(Q)-1): a,b=Q[i],Q[i+1];k=1-i/9;w0,w1=.30*k,.30*(k-1/9);m.quad(a,b,b+(c0-b)*w1,a+(c0-a)*w0,srgb('#ffc060' if i<3 else '#ff7a1c' if i<6 else '#d8340c'),'x',v=0)
        L.append(lum(static(m),2.0))
    im_=v-min(dur,1.15)*.50;hit=max(0,1-abs(im_)/.22)
    if j==1: L.append(burst(pt,im_,70,v=16));
    if j==2: L+=[fogo(pt+np.random.default_rng(1).normal(0,.5,(30,3)),t,1.0+1.2*rampa(im_,-.1,.1),2.6,1.6,5),burst(pt,im_,190,v=27,sz=.32,life=1.)]
    if j==0: L.append(burst(pt,im_,60,v=15))
    gh=max(0,1-abs(im_-.10)/.20)
    if gh>.35: pd={a:b for a,b in p.items()};d=DN(pd,'bravo',t=t,wind=.5,fala=False,sword=(tuple(arma[1]),tuple(arma[2])) if j==0 else None);L.append(put(brasao(d,1.,'#ff8420',t),np.array([math.sin(math.radians((-28,34,0)[j])),0,math.cos(math.radians((-28,34,0)[j]))])*1.7,(-28,34,0)[j],S*.86))
    z=sm(v/dur);eye=((-9+3*z,3.0,26),(10-4*z,4.2,25),(1.5-1.5*z,2.4,29-3*z))[j];return tela(join(forno(),*L,motes(t,120,(0,9,0),(18,20,16),8,'#ff8a30',.08,2.6)),eye,(0,9.9,0),(52,50,50)[j],'forno',[(0,8,8,3.0+3*hit,1.2+1.4*hit,.35+.4*hit,9),(*((pt+[0,1,1]) if j==2 else (-9,8,4)),(1.2 if j<2 else 4+7*hit),(.6 if j<2 else 2+3*hit),.5,9)],cen=(0,7,0),ext=22,shake=.32*hit,t=t,expo=1.25+.5*hit)
@unico
def meio_elmo(s): don.rng=np.random.default_rng(33);m=M();casco(m,s,'x');q=static(m);f=M();fenda(f,s,'x');return join(q,lum(static(f),3.))
@unico
def cabeca_brasa():
    """cabeca e chapeu do Donecker para dentro do elmo"""
    T,C,Jn,E=don._c['b'];k=np.isin(Jn,['head','hat']);return T[k],C[k],E[k],Jn[k]=='hat'
def s_chapeu(u,D,t):
    if 'b' not in don._c: posed({})
    ra=em('chapeu','fogueira')-.35;ab=em('chapeu','tem')-.08;k=rampa(u,.35,ab);o=min(1,max(0,(u-ab)/.95));o_=1-(1-o)**2.4;z=sm(u/D);S=1.45;p=idle(t,spine=(3,0,0),head=(0,0,0),armL=(-6,0,16),armR=(-6,0,-16));T,C,Jn,E=_brasa(False)
    q,Wm,g,_=guerreiro(p,t,s=S,elmo=False,vento=.2);A,b=Wm['head'];hd=lambda X:(X@A.T+b)*S;L=[q]
    for s in(-1,1):
        T,C,E=meio_elmo(s);pv=np.array([0,6.9,0]);R=eul(-8*o_,s*34*o_,-s*52*o_);T=(T-pv)@R.T+pv+np.array([s*2.3*o_,-.35*o_-2.6*max(0,o-.45)**2,.5*o_]);tr=.012*k*math.sin(t*70)*(o<=0);L.append((hd(T+[tr,0,0]),C,E))
    if o<.35:
        m=M();r=np.random.default_rng(6);pr=lambda y:np.interp(y,[6.75,7.05,7.7,8.5,9.1,9.5],[.72,1.05,1.2,1.15,.8,.2])
        P=lambda a,y:np.array([pr(y)*1.02*math.sin(a),y,1.08*pr(y)*1.02*math.cos(a)])+np.array([math.sin(a),0,math.cos(a)])*(.34*max(0,1-abs(a)/.16)+.03)
        for a0,y0,da,dy,n,at_ in((0,9.4,.0,-.27,10,0),(.05,8.9,.13,-.10,7,.25),(-.05,8.6,-.14,.05,6,.35),(.02,7.6,.13,-.09,6,.5),(-.02,7.4,-.12,-.04,6,.6)):
            a,y=a0,y0;kk=np.clip((k-at_)/(1-at_)*1.15,0,1)*n
            for i in range(n):
                a2=a+da+r.uniform(-.09,.09)*(1 if da else 1.4);y2=min(9.4,y+dy+r.uniform(-.12,.12)*(da!=0))
                if i<kk: w=.05*(1-.6*i/n)+.02;A_,B_=P(a,y),P(a2,y2);n_=np.array([y2-y,-(a2-a),0]);n_=n_/(np.linalg.norm(n_)+1e-6)*w;m.quad(A_-n_,A_+n_,B_+n_,B_-n_,srgb('#ffb040'),'x',v=0)
                a,y=a2,y2
        if m.t: e=lum(static(m),2.6);L.append((hd(e[0]),e[1],e[2]))
    if u>ab-.1:
        T,C,E,ht=cabeca_brasa();X=((T-[0,6.95,0])*.50+[0,6.95+.12*o_,0]);X=hd(X);qq=carvao((X,C,E),.72,t,23,.24,False,'#6a3f22');c=qq[1].copy();c[ht]=c[ht]*.6+C[ht]*np.array([.75,.38,.16])*.8;L.append((X,c,qq[2]))
        ft,fc=rosto(expr('vazio',pal=.25),0,0);h=(q_:=fc.min(1)>.72);fc=fc*.10;fc[h]=srgb('#ffb040');L.append((hd((ft-[0,6.95,0])*.50+[0,6.95+.12*o_,0]),fc,np.where(h,2.4,0)))
        r=np.random.default_rng(3);i=r.choice(np.where(ht)[0],80);Pp=X[i,0];L.append(fogo(Pp,t,.26*rampa(u,ab,ab+.5),1.2,1.3,3))
    c=hd(np.array([0,8.0,0]));L+=[burst(c+[0,.4,1.6],u-ab,130,v=17,sz=.18,life=1.),fogo(na_malha(q,60,4,lambda c:c[:,1]<9),t,.38,1.5,1.3,3),motes(t,70,c,(9,12,8),8,'#ff8a30',.05,2.2)];fl=max(0,1-abs(u-ab-.03)/.3)
    return tela(join(forno(),*L),mix((1.8,c[1]-.5,15),(0,c[1]+.9,11.6),z),c+[0,.1+.2*z,0],38,'forno',[(0,c[1]-.5,4.5,1.3+1.2*k+3*fl,.55+.5*k+1.5*fl,.2+.4*fl,6),(-6,c[1]+4,5,.8,.5,.4,7),(0,c[1],1.2,3*o_,1.2*o_,.3*o_,3)],cen=tuple(c),t=t,shake=.03*k*(o<=0)+.18*fl,expo=1.25+.5*fl)
def tralha(i):
    """as coisas que cada um joga no fogo"""
    don.rng=np.random.default_rng(i);m=M()
    if i==0: box(m,(0,0,0),(1.1,.28,1.5),'x',srgb('#8a2f28'));box(m,(.05,0,0),(1.05,.2,1.4),'x',srgb('#e6dac0'))
    elif i==1: box(m,(0,0,0),(1.3,1.6,.12),'x',srgb('#b0803a'));box(m,(0,0,.05),(1.0,1.3,.08),'x',srgb('#d8cbb0'))
    elif i==2: box(m,(0,0,0),(1.2,1.0,1.0),'x',srgb('#7a5634'));box(m,(0,.52,0),(1.3,.14,1.1),'x',srgb('#96703f'))
    elif i==3: lathe(m,[(-.12,.7),(.12,.7)],'x',srgb('#c9a03a'),R=rot('x',90),seg=10);lathe(m,[(.12,.56),(.14,.56)],'x',srgb('#efe6d0'),R=rot('x',90),seg=10)
    else: lathe(m,[(-1.0,.5),(-.3,.62),(.3,.4),(.9,.46),(1.0,.1)],'x',srgb('#a8642c'),seg=8,sz=.4);box(m,(0,1.9,0),(.22,1.9,.14),'x',srgb('#4a2c1a'))
    return static(m)
TRALHA=unico(tralha)
@unico
def campo():
    don.rng=np.random.default_rng(101);global rg;rg=np.random.default_rng(101);m=ground('#4a4653',90,48,101,.3,6)
    for x,z in PIRAS:
        for i in range(9): a=i*math.pi*2/9;rock(m,(x+1.9*math.cos(a),.05,z+1.9*math.sin(a)),.45,'#5a5560')
        for i in range(4): box(m,(x,.35,z),(.36,.36,2.5),'x',srgb('#1d1719'),eul(10,i*45,0))
    return static(m)
PIRAS=[(0,0),(-9.5,-11),(9,-14),(-2.5,-25),(16,-27),(-17,-26)]
def s_todomundo(u,D,t):
    b=em('todo-mundo','tentando')-.2;L=[campo()];r=np.random.default_rng(8);cs=('#5c4640','#464b58','#5f5344','#4a4d47','#4d4650');mood=dict(G['vigilia'],fog=((.084,.066,.074),.0125,(.018,.015,.026),.95),expo=1.72)
    if u<b:
        z=sm(u/b)
        for j,(x,zz) in enumerate(PIRAS):
            for i in range(4 if j<3 else 3):
                a=math.radians((205,150,60,-40)[i]+j*37 if j else (218,142,68,-70)[i]);R=4.3+.5*(i%2);jo=(i+j)%3==0;c=(t*.42+.27*i+.61*j)%1;th=sm((c-.30)/.16)*(1-sm((c-.62)/.2));ho=.5*(1-sm((c-.30)/.1));A=-40-70*ho+ -10*th;n=(i+2*j)%5
                h,I_=gente(cs[n],'#9a7a66',i+j*4,jo,i%2==0,10+16*th,(12,0,0),(A,0,6),(A,0,-6),(-60+44*th,0,0),(-60+44*th,0,0));yw=math.degrees(math.atan2(-math.sin(a),-math.cos(a)));o=np.array([x+R*math.sin(a),0,zz+R*math.cos(a)]);L.append(put(h,o,yw))
                Ry=rot('y',yw);p0=((I_['L']+I_['R'])/2+[0,.2,.5])@Ry.T+o;p1=np.array([x,.7,zz])
                if c<.40: L.append(put(TRALHA(n),p0,yw))
                elif c<.60: f=(c-.40)/.20;L.append(put(TRALHA(n),p0*(1-f)+p1*f+[0,5.2*f*(1-f),0],R=eul(260*f,yw,140*f)))
                elif c<.95: f=(c-.60)/.35;L.append(put(TRALHA(n),p1+[0,-.9*f,0],R=eul(260,yw,140)));L.append(burst(p1,(c-.60)*2.4,14,'#ff7a30',i,3.4,.07,.7))
            L.append(motes(t,34,(x,11,zz),(2.0,21,2.0),j,'#6a6472',.17,1.6,.9,.9))
        L.append(motes(t,8,(0,1.2,0),(1.4,1.6,1.4),4,'#ff7a30',.06,.6));return tela(join(*L),(6-5.5*z,9.4+1.0*z,27-3*z),(0,3.4,-6),42,mood,[(0,1.6,0,1.9,.70,.20,4.5),(-9.5,1.6,-11,1.6,.6,.18,4),(9,1.6,-14,1.6,.6,.18,4),(5,14,18,1.5,1.15,.95,15)],cen=(0,4,-6),ext=24,t=t)
    v=u-b;w=D-b;z=sm(v/w);k=rampa(v,.15,.9);h,I_=gente('#6a4a44','#a8826a',3,False,False,4+2*k,(10+16*k,0,0),(-40-14*k,0,2-9*k),(-40-14*k,0,-2+9*k),(-34-56*k,0,-16*k),(-34-56*k,0,16*k));c0=h[0].mean(1);o=np.array([-.4,0,2.2]);hm=(I_['L']+I_['R'])/2;m_=np.linalg.norm(c0-I_['L'],axis=1)<1.15;m_|=np.linalg.norm(c0-I_['R'],axis=1)<1.15;g=carvao(tuple(a[m_] for a in h),.95*k,t,3,.34,False);h=join(tuple(a[~m_] for a in h),g);Y=14;L.append(put(h,o,Y));R=rot('y',Y);hw=hm@R.T+o
    for i,(x,zz,yw) in enumerate(((-5.6,-5,60),(5.4,-6,-50),(1.5,-10,0),(-9,-14,40),(8.5,-15,-30))): L.append(put(gente(cs[(i+1)%5],'#9a7a66',i+30,i%2==0,i%2==1,18,(16,0,0),(-50,0,6),(-50,0,-6),(-30,0,0),(-30,0,0))[0],(x,0,zz),yw))
    L+=[motes(t,20,(0,5,-1.5),(2.5,10,2),2,'#77727e',.15,1.4,.9,.7),motes(t,14,hw+[0,.8,0],(1.4,2.2,1.),7,'#ff8a30',.045,.9)];return tela(join(*L),mix((2.4,7.4,14.0),(.9,7.0,11.4),z),mix((-.3,6.6,1.5),(-.2,6.6,2.2),z),42,mood,[(*(hw+[0,.5,.9]),1.9*k,.75*k,.22*k,2.6),(4,9,11,1.25,.95,.80,9),(-6,8,-5,.4,.5,.9,9)],cen=(0,4,0),t=t)
def s_coragem(u,D,t):
    dx=em('coragem','deixar')-.1;ds=em('coragem','descobrir');k=rampa(u,dx,dx+1.7);e=rampa(u,dx+.9,ds+.9);up=rampa(u,ds-.35,D-.35);s=1.1*(1-k)**1.3+.02;p=sitp(t,head=(4+2*math.sin(t*.8)-22*up,16*(1-up)+2,0),spine=(9-13*up,0,0),armR=(-34,0,-6),foreR=(-64+8*up,0,10));f=mixe(expr('sereno'),expr('surpreso',ab=.12,olho=1.06),rampa(u,ds-.2,ds+.5));f=mixe(f,expr('sereno',sorr=.9),rampa(u,D-1.0,D-.4))
    q=posed(p,f,(-.9,0,-1.0),22+4*up,t=t,wind=.08);Wm=q[3];m=M();lathe(m,[(-.32,.30),(.32,.34)],'x',srgb('#a4532c'),seg=9,cap=(1,0));lathe(m,[(.2,.29),(.21,.02)],'x',srgb('#3a1c10'),seg=9);box(m,(.42,0,0),(.12,.42,.1),'x',srgb('#a4532c'));cn=static(m);A,b=Wm['handR'];cn=(cn[0]+[-1.72,3.98,.52])@A.T+b,cn[1],cn[2]
    es=None
    if u>ds+.55: x=(u-ds-.55)/.75;P0,P1=np.array([60,92,-120.]),np.array([-34,58,-130.]);m=M();[m.tri(P0+(P1-P0)*max(0,x-.16*j)+[0,.5-.1*j,0],P0+(P1-P0)*max(0,x-.16*j)-[0,.5-.1*j,0],P0+(P1-P0)*max(0,x-.16*(j+1)),srgb('#fff4d8'),'x',3) for j in range(3)];es=static(m) if x<1.2 else None
    n=join(CAMP,q[:3],cn,fogueira(t,s,np.array([2.9,-.35,2.2]),40) if s>.05 else None,fogo(np.random.default_rng(2).normal(0,1,(6,3))*[.3,.03,.3]+[2.9,.42,2.2],t,.16,.5,.8),motes(t,int(6+50*(1-k)),(2.4,5,1.5),(6,10,5),3),estrelas(e,u*2.2,1100),es);z=sm(u/D);cc=clima('fogo','vigilia',e);cc['fog']=tuple(mix(cc['fog'][0],(.050,.062,.115),e)),.022,tuple(mix(cc['fog'][2],(.012,.016,.044),e)),.9;cc['sunc']=tuple(mix(cc['sunc'],(.42,.55,.95,1.1),e));cc['expo']=1.25+.25*e
    return tela(n,mix((4.6,3.9,15.5),(2.2,2.7,19.5),up),mix((.6,4.3,.2),(-.1,8.7,-3),up),40+5*up,cc,FIRE(t,1.1*(1-k)+.05),cen=(0,4,-1),t=t)
@unico
def mao_aberta():
    """mao esquerda aberta (mesmas cores do modelo), em coordenadas de repouso da junta handL"""
    don.rng=np.random.default_rng(3);m=M();Rz=rot('z',13);c=np.array([1.12,6.3,0])+Rz@np.array([0,-2.40,0]);f=lambda x,y,z:c+Rz@np.array([x,y,z]);box(m,f(0,-.02,0),(.30,.58,.62),'x','dark',Rz);box(m,f(.17,.02,0),(.07,.40,.44),'x','arm2',Rz)
    for i in range(4):
        z=-.23+i*.153;l=(.26,.31,.33,.27)[i];R=Rz@rot('x',(i-1.5)*-5)@rot('z',-7);p=f(0,-.30,z);box(m,p+R@np.array([0,-l/2,0]),(.20,l,.135),'x','dark',R);R2=R@rot('z',-16);q=p+R@np.array([0,-l,0]);box(m,q+R2@np.array([0,-l*.45,0]),(.165,l*.95,.118),'x','skin',R2,(1.05,1.05))
    R=Rz@rot('x',46);p=f(-.05,-.02,.30);box(m,p+R@np.array([0,-.14,.02]),(.19,.30,.17),'x','dark',R);R2=Rz@rot('x',24);q=p+R@np.array([0,-.28,.02]);box(m,q+R2@np.array([0,-.11,0]),(.16,.26,.14),'x','skin',R2);return static(m)
def s_volta(u,D,t):
    d1=em('volta','derrotei')-.14;d2=em('volta','piano')-.22;d3=em('volta','estendi')-.12;d4=em('volta','parei')-.30
    if u<d1: x=u/d1;q=DN(walk(u*6.2,.8,head=(4,0,0)),'serio',(-2.1,.02,7.5-3.2*u),180,t=t,wind=.35,back=-.1);v_,_=velho(t);return tela(join(forno(),bacia(),fogueira(t,1.0),q,put(v_,(1.0,0,-10),0),cinza(t,(0,8,4),170)),(3.6-1.0*x,4.2,24-1.5*x),(.4,6.4,0),42,'forno',[luzf(t,1.0),(1,8,-5,1.6,.7,.25,6)],t=t)
    if u<d2:
        v=u-d1;w=d2-d1;x=v/w;k=rampa(v,.18,w*.92);q,I_=velho(t,34+16*k,coroa=0,cab=(8+20*k,0,0));q=put(q,(1.4,-2.6*sm(k*1.2),-1),-14);c0=q[0].mean(1);r=np.random.default_rng(3);h=np.clip((1.25*k*13-(13-c0[:,1])*.75-r.random(len(c0))*3.2)/2.6,0,1)[:,None,None];T=q[0]*(1-h)+(c0[:,None]+(q[0]-c0[:,None])*.45)*h+h**1.4*np.stack([2.8+4*r.random(len(c0)),2.6*r.random(len(c0))+1,1.5*r.normal(size=len(c0))],1)[:,None]*1.4;m_=h[:,0,0]<.97;q=(T[m_],q[1][m_],q[2][m_])
        K=_rei()['coroa'];yc=min(1,max(0,v-.32)/.55);cr=((K[0]-[0,11.22,.08])*.98)@eul(74*yc+8,-14+120*yc,30*yc).T+[1.2-.4*yc,8.7*(1-yc**2)+1.02*yc**2+.5*abs(math.sin(max(0,v-.87)*9))*max(0,1-(v-.87)*2.2)*(yc>=1),1.0+2.6*yc],K[1],K[2]
        d=DN(idle(t,spine=(8,14,0),head=(8,-8,0)),'triste',(-3.0,0,-3.2),34,t=t,wind=.3,sword=((-.1,4.6,1.4),(.2,-1,.35)),fala=False);return tela(join(forno(),q,cr,d,burst((.8,.4,3.4),v-.87,24,'#c9b8a8',3,5,.10,.5),cinza(t,(0,8,4),150),motes(t,60,(2.5,7,0),(9,12,6),8,'#ff8a30',.07,1.4)),(2.2-1.0*x,4.0-.6*x,18.5-1.4*x),(.0,5.8-.6*x,0),42,'forno',[(3.5,6,5,1.7,.75,.28,7),(-7,8,2,.9,.6,.45,8)],t=t)
    if u<d3:
        v=u-d2;x=v/(d3-d2);tt=t-u+d2+.38*(1-math.exp(-v/.16));q=DN(idle(tt,head=(6,20,0)),'serio',(-.4,0,0),30,t=tt,wind=.2*(1-x),fala=False);K=_rei()['coroa'];cr=((K[0]-[0,11.22,.08])*.98)@eul(82,106,30).T+[-3.6,1.0,2.6],K[1],K[2];return tela(join(forno(),bacia(),fogueira(tt,.95),cr,q,cinza(tt,(0,8,5),300,(24,20,24)),motes(tt,40,(3,6,1),(6,12,6),8,'#ff8a30',.06,1.6)),(1.2-.5*x,6.0,21-1.0*x),(.5,7.0,0),40,dict(G['forno'],expo=1.12),[luzf(0,.95)],t=0)
    if u<d4:
        v=u-d3;w=d4-d3;x=rampa(v,.05,w*.80);T_=mix((1.9,5.0,1.5),(1.62,5.55,2.33),x);yw=52;q=posed(idle(t,head=(4,14,0),spine=(6*x,0,0)),'serio',(-.9,0,-.7),yw,t=t,wind=.15,hand=('L',tuple(T_)),sem=('handL',),fala=False);Wm=q[3];mo=mao_aberta();mo=(mo[0]@Wm['handL'][0].T+Wm['handL'][1],mo[1],mo[2]);h=Wm['handL'][0]@np.array([1.85,3.15,0])+Wm['handL'][1];o=np.array([h[0]*0+3.45,3.0,1.35]);f=fogo(o+np.random.default_rng(2).normal(0,1,(46,3))*[.42,.3,.42],t,.95,3.0,1.15,2)
        fl=1+.12*math.sin(t*11);return tela(join(forno(),q[:3],mo,bacia((3.45,1.2,1.35)),f,motes(t,40,(2.4,6,1.5),(5,6,4),3)),mix((2.6,6.6,11.8),(2.1,6.0,9.0),sm(v/w)),mix((1.4,5.7,.8),(2.0,5.35,1.1),sm(v/w)),38,dict(G['forno'],sunc=(.34,.22,.20,.7)),[(3.3,5.2,2.2,4.2*fl,1.8*fl,.5*fl,3.6)],cen=(1,5,1),t=t)
    v=u-d4;w=D-d4;x=v/w;VOZ['pisca']=0;q=posed(idle(t,head=(2,14,0),spine=(4,0,0)),expr('serio',ox=.07-.02*x,pal=.18,altL=.02,altR=.02,sorr=-.2),(-.9,0,-.7),20,t=t,wind=.05,fala=True);A,b=q[3]['head'];c=A@np.array([.05,8.16,1.2])+b;f=.85+.25*math.sin(t*13)+.12*math.sin(t*29)
    return tela(join(forno(),q[:3],motes(t,24,c+[1.2,0,1],(4,4,2),3,'#ff9a40',.022,1.)),c+[1.3-.3*x,-.05,6.4-.7*x],c+[.0,-.15,0],34,dict(G['forno'],sunc=(.16,.12,.14,.6),amb=((.05,.035,.035),(.08,.07,.09))),[(c[0]+3.0,c[1]-1.2,c[2]+1.8,3.6*f,1.5*f,.42*f,3.2)],cen=tuple(c),t=t,v=.55)
def s_fogoescuro(u,D,t):
    vo=em('fogo-ou-escuro','você');ac=em('fogo-ou-escuro','acende');va=em('fogo-ou-escuro','vai');eb=em('fogo-ou-escuro','aqui');fm=em('fogo-ou-escuro','embaixo',fim=True);tt=u-D;k=rampa(u,-.05,vo+.25);fo=rampa(u,fm-.02,D-.16);ig=rampa(u,fm+.10,D-.10);cl=rampa(u,fm+.02,D-.02)
    a=rampa(u,ac,ac+.35)*(1-rampa(u,va,va+.35));e=rampa(u,va,va+.35)*(1-rampa(u,va+1.0,va+1.5));ap=rampa(u,eb-.15,eb+.2)*(1-fo);s=1.0+.5*a-.55*e;s=s*(1-cl)+1.1*cl
    p0=idle(tt,spine=(0,0,0),head=(-2,(1-k)*18+20*a-24*e,4*a-4*e),armR=(-8-30*ap,0,-8-6*ap),foreR=(-20-30*ap,0,0));p=pm(p0,idle(tt,spine=(-7,-10,0),head=(-8,16,0)),fo);f=mixe(VOZ['expr'],expr('feliz'),fo);h=('L',tuple(mix((1.75,4.4,.6),VIT,fo))) if fo>0 else None
    q=posed(p,f,(0,0,0),58*(1-k),t=tt,wind=.35,hand=h);Wm=q[3];P,_=pele(Wm,BRACO,120);fr=fogo(P,tt,.58*ig,1.7,1.5,1) if ig>.02 else None;n=join(q[:3],forno(),bacia(),fogueira(tt,s),fr,motes(tt,90,(0,7,0),(15,14,12),8,'#ff9a40',.06,2.2))
    ec=dict(G['forno'],sun=(.75,.35,-.5),sunc=(.10,.07,.08,.5),amb=((.010,.008,.011),(.018,.018,.030)),fog=((.075,.036,.024),.0125,(.012,.008,.012),.95));G['_e']=ec;cc=clima('_e','forno',cl);sd=np.array([5.6,8.0,1.1]);l=(5.2*s)*(1+.10*math.sin(tt*11));z=sm(u/fm)
    e0=mix((1.0,7.9,17.0),(.3,8.1,14.2),z);a0=mix((.2,8.6,0),(0,8.9,0),z);C0,A0,F0=CAM0;fs=[tuple(mix((*sd,l,l*.42,l*.12,4.6),luzf(tt,1.1),cl)),(1.4,7.5,3.2,2.6*ig,1.1*ig,.32*ig,5),(-6,9,-4,.20*(1-cl),.26*(1-cl),.50*(1-cl),9)]
    return tela(n,mix(e0,C0,cl),mix(a0,A0,cl),40+(F0-40)*cl,cc,fs,shake=.012*cl,t=tt,expo=cc['expo'])
SC={'queda':s_queda,'contador':s_contador,'despertar':s_despertar,'fogueira':s_fogueira,'maldicao':s_maldicao,'preco':s_preco,'vazios':s_vazios,'nome':s_nome,'pergunta':s_pergunta,'motivo':s_motivo,'guerreiro':s_guerreiro,'tela':s_tela,'parado':s_parado,'neve':s_neve,'sumiram':s_sumiram,'ajuda':s_ajuda,'mensagem':s_mensagem,'quarenta-e-oito':s_48,'final':s_final}
SC.update({'lenha':s_lenha,'festa':s_festa,'faisca':s_faisca,'reino':s_reino,'medo-do-rei':s_medo,'mil-anos':s_milanos,'proxima':s_proxima,'profecia':s_profecia,'outra-voz':s_outravoz,'cinzas':s_cinzas,'espelho':s_espelho,'escolha':s_escolha,'soma':s_soma,'chapeu':s_chapeu,'todo-mundo':s_todomundo,'coragem':s_coragem,'volta':s_volta,'fogo-ou-escuro':s_fogoescuro})
EMO={'fogueira':'curioso serio triste','maldicao':'serio medo bravo bravo triste','preco':'ironico','vazios':'medo serio','pergunta':'curioso serio','motivo':'curioso sereno serio sereno confiante','guerreiro':'curioso bravo ironico triste triste','despertar':'curioso','ajuda':'determinado','mensagem':'serio sereno feliz determinado','quarenta-e-oito':'determinado','final':'curioso curioso feliz'}
EMO.update({'lenha':'serio','faisca':'curioso','profecia':'curioso confiante feliz ironico','outra-voz':'medo surpreso medo triste ironico','coragem':'sereno serio sereno','volta':'serio','fogo-ou-escuro':'curioso ironico sereno'})
GS=[0,0,0]   # [esquerda, direita, cabeca] do gesto da frase atual
def gesto(t,am,fore=-16,arm=-4):
    l,r_,_=[g*am for g in GS];return {'foreL':(fore-58*l,0,0),'foreR':(fore-58*r_,0,0),'armL':(arm-16*l,0,5+13*l),'armR':(arm-16*r_,0,-5-13*r_)}
def voz(t,sc,cs,ws,mouth):
    i=max(j for j,(a,_) in enumerate(sc) if t>=a-1e-6);a,D=sc[i];F=[];ini=None
    for w,b,e in ws:
        if a-1e-3<=b<a+D:
            if ini is None: ini=b
            if re.search(r'[.!?…]$',w): F.append((ini,e));ini=None
    F=F or [(a,a+D)];n=max([0]+[j for j,(b,_) in enumerate(F) if t>=b-.12]);L=EMO.get(cs[i],'neutro').split();g=lambda j:expr(L[min(j,len(L)-1)])
    VOZ['expr']=mixe(g(max(0,n-1)),g(n),sm((t-F[n][0]+.12)/.28))
    k=t*60;j=int(k);m=(mouth[j]*(1-k+j)+mouth[min(j+1,len(mouth)-1)]*(k-j)) if mouth and j<len(mouth) else 0
    fo=0
    for w,b,e in ws:
        if b<=t<e:
            q=re.sub(r'[^a-záàâãéêíóôõúç]','',w.lower());c=q[min(len(q)-1,int((t-b)/(e-b)*len(q)))] if q else 'a';fo={'o':-.9,'ó':-.7,'ô':-1,'õ':-.8,'u':-1,'ú':-1,'i':.8,'í':.8,'e':.6,'é':.5,'ê':.6,'s':.5,'z':.5}.get(c,0)
            if c in 'mbp': m*=.25
            elif c in 'fv': m*=.5
            break
    VOZ['ab']=.6*VOZ.get('_a',0)*(abs(t-VOZ.get('_t',-9))<.05)+(.4 if abs(t-VOZ.get('_t',-9))<.05 else 1)*m;VOZ['_a']=VOZ['ab'];VOZ['forma']=.6*VOZ['forma']+.4*fo;VOZ['_t']=t
    c=int(t/2.7);h=(math.sin(c*91.7)*.5+.5)*1.9+.2;VOZ['pisca']=max(0,1-abs(t-c*2.7-h)/.075)
    b,e=F[n];am=sm((t-b)/.3)*(1-sm((t-e+.1)/.35))*(.72+.28*math.sin(t*5.2));p=n%3;GS[:]=[am*(p!=1),am*(p!=0),0]
# ---- tempos e legendas
MOUTH=None
def falas(cs,sc,ws):
    for c,(a,d) in zip(cs,sc): FALAS[c]=[(re.sub(r'[^\w]','',w.lower()),b-a,e-a) for w,b,e in ws if a-1e-3<=b<a+d]
    return cs,sc,ws
def timeline(slug): return falas(*tempos(slug))
def tempos(slug):
    P=os.path.join(ROOT,'productions',slug);cs=re.findall(r'cena3d:\s*([\w-]+)',re.sub(r'<!--.*?-->','',open(P+'/roteiro.md').read(),flags=re.S))
    v=P+'/video3d.json'
    if os.path.exists(v): d=json.load(open(v));global MOUTH;MOUTH=d.get('mouth');return cs,[(s['start'],s['duration']) for s in d['scenes']],[(w['text'],w['start'],w['end']) for w in d['words']]
    t=0;sc=[];ws=[]
    for c,s in zip(cs,json.load(open(P+'/plan.json'))['scenes']):
        t0=t;t+=.12 if t0==0 else .3
        for w in s['text'].split():
            d=.105+.042*len(w);ws.append((w,t,t+d));t+=d+(.36 if re.search(r'[.!?…]$',w) else .16 if re.search(r'[,:;]$',w) else 0)
        t+={'quarenta-e-oito':1.3,'final':1.6,'parado':.7,'pergunta':.6}.get(c,.15);sc.append((t0,t-t0))
    return cs,sc,ws
def pages(ws,sc):
    fimc=lambda t:sum(sc[si(t)]);P=[];cur=[];si=lambda t:max(i for i,(a,_) in enumerate(sc) if t>=a-1e-6)
    def fl():
        if cur: P.append(list(cur));cur.clear()
    for w in ws:
        if cur and (si(w[1])!=si(cur[0][1]) or len(cur)>=4 or sum(len(x[0])+1 for x in cur)+len(w[0])>20): fl()
        cur.append(w)
        if re.search(r'[.!?…:;]$',w[0]) or (w[0].endswith(',') and len(cur)>1): fl()
    fl();return [(p,p[0][1],min(p[-1][2]+.5,P[i+1][0][1] if i+1<len(P) else 1e9,fimc(p[0][1]))) for i,p in enumerate(P)]
FT=lambda n,s:ImageFont.truetype(os.path.join(ROOT,'public/fonts',n),int(s*W/1080))
def text(im,lines,cy,font,colors,stroke=7,alpha=1):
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
    """aplica f numa camada e escala em volta de cy (para o texto 'bater')"""
    if abs(e-1)<.004: return f(im)
    k=W/1080;b=f(im);d=b-im;M_=np.array([[e,0,W/2*(1-e)],[0,e,cy*k*(1-e)]],np.float32);return np.clip(im+cv2.warpAffine(d.astype(np.float32),M_,(W,H)),0,255)
def titulos(a,name,u,D,t):
    """textos grandes de 'voce virou lenha', sincronizados com a fala"""
    im=a.astype(np.float32)
    if name=='lenha':
        v=em('lenha','venceu');le=em('lenha','lenha');q=v+.10
        if v-.02<=u: k=min(1,max(0,(u-q)/.95));
        else: return a
        if k<1: im=zoom(lambda i:queima(i,'VENCEU',400,198,t,k),im,1+.28*max(0,1-(u-v)/.12),400)
        if k>.25: b=max(0,1-(u-le)/.55) if u>=le-.02 else 0;im=zoom(lambda i:brasa_txt(i,'LENHA',400,236,t,min(1,(k-.25)/.75),b*1.1),im,1+.20*max(0,1-(u-le)/.14)*(u>=le-.02)+.03*rampa(u,q+1,D),400)
    elif name=='mil-anos':
        a0=em('mil-anos','ficou')-.35;k=min(1,max(0,u-a0)/(D-a0-.35));e=k*k*(3-2*k)
        if u<a0: return a
        n=int(round(1000*e));al=min(1,(u-a0)/.2);b=max(0,1-(u-(D-.35))/.3) if n>=1000 else 0;im=zoom(lambda i:pinta(pinta(i,mascara(f'{n}',330,190)[1],(12,5,3),.85*al),mascara(f'{n}',330,190)[0],(255,190,84),al),im,1+.16*b,330);im=pinta(pinta(im,mascara('ANOS',455,64)[1],(12,5,3),.85*al),mascara('ANOS',455,64)[0],(251,243,230),al)
        for j in[q for q in _mk if isinstance(q[0],str) and q[0].isdigit()]: _mk.pop(j)
    elif name=='escolha':
        ac=em('escolha','acender');vi=em('escolha','ou');jg=em('escolha','jogo');f1=rampa(u,ac-.1,ac+.25)*(1-rampa(u,vi-.25,vi));f2=rampa(u,vi+.25,vi+.7)*(1-rampa(u,jg-.5,jg-.2))
        if f1>.02: im=brasa_txt(im,'ACENDER',380,150,t,f1,0,min(1,f1*1.6))
        if f2>.02: o=mascara('DEIXAR APAGAR',380,104);im=pinta(pinta(im,o[1],(4,3,6),.85*f2),o[0],(150,158,186),f2*(.80+.2*math.sin(t*3)))
    elif name=='fogo-ou-escuro':
        fg=em(name,'fogo');es=em(name,'escuro');ou=em(name,'ou',1);fm=em(name,'embaixo',fim=True);al=1-rampa(u,fm-.05,fm+.22)
        if u<fg-.05 or al<=.01: return a
        k=rampa(u,fg-.05,fg+.18);im=zoom(lambda i:brasa_txt(i,'FOGO',300,196,t,k,.8*max(0,1-(u-fg)/.4),al),im,1+.2*max(0,1-(u-fg)/.15),300)
        if u>ou-.03: m=mascara('OU',412,66);im=pinta(pinta(im,m[1],(8,4,4),.85*al),m[0],(251,243,230),al)
        if u>es-.03: m=mascara('ESCURO?',526,168);z=al*rampa(u,es-.03,es+.15);im=zoom(lambda i:pinta(pinta(i,m[1],(4,3,8),.92*z),m[0],(148,158,192),z),im,1+.2*max(0,1-(u-es)/.15),526)
    else: return a
    return np.clip(im,0,255).astype(np.uint8)
def overlay(a,name,u,D,t,PG):
    im=Image.fromarray(titulos(a,name,u,D,t)).convert('RGBA');k=W/1080
    if name=='queda' and u>1.05 :
        f=ImageFont.truetype(os.path.join(ROOT,'public/fonts/Cinzel-Variable.ttf'),int((148+60*max(0,1-(u-1.05)/.15))*k));f.set_variation_by_axes([900]);al=min(1,(u-1.05)/.1)*(1 if u<D-.5 else max(0,(D-u)/.5))
        b=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(b).rectangle((0,int(430*k),W,int(830*k)),fill=(8,3,4,int(120*al)));im.alpha_composite(b);text(im,[['VOCÊ'],['MORREU']],630,f,[(206,28,30,255)]*2,8,al)
    if name=='contador':
        n=min(47,1+int(46*min(1,(u/(D*.80)))**1.5));p=1+.10*max(0,1-((u*9)%1)*3) if n<47 else 1+.35*max(0,1-(u-D*.8)/.18)
        f=ImageFont.truetype(os.path.join(ROOT,'public/fonts/Cinzel-Variable.ttf'),int(300*p*k));f.set_variation_by_axes([900]);text(im,[[str(n)]],470,f,[(255,190,80,255) if n<47 else (222,34,30,255)],10);g=ImageFont.truetype(os.path.join(ROOT,'public/fonts/Cinzel-Variable.ttf'),int(60*k));g.set_variation_by_axes([900]);text(im,[['MORTES']],655,g,[(251,243,230,255)],5)
    for p,a0,b0 in PG:
        if a0<=t<b0:
            pop=min(1,(t-a0)/.09);f=FT('AlegreyaSans-Black.ttf',84*(.88+.12*pop));W_=[w[0].upper() for w in p];cols=[(255,154,61,255) if w[1]<=t<(p[i+1][1] if i+1<len(p) else b0) else (251,243,230,255) for i,w in enumerate(p)]
            L=[[]]
            for w in W_:
                if L[-1] and f.getlength(' '.join(L[-1]+[w]))>820*k: L.append([])
                L[-1].append(w)
            text(im,L,1390,f,cols);break
    return np.array(im.convert('RGB'))
def main():
    global W,H,SS
    slug,mode=sys.argv[1:3];W,H=map(int,sys.argv[3].split('x'));SS=float(sys.argv[4]);cs,sc,ws=timeline(slug);PG=pages(ws,sc);tot=sc[-1][0]+sc[-1][1]
    def fr(t):
        i=max(j for j,(a,_) in enumerate(sc) if t>=a-1e-6);u=t-sc[i][0];voz(t,sc,cs,ws,MOUTH);return overlay(SC[cs[i]](u,sc[i][1],t),cs[i],u,sc[i][1],t,PG)
    if mode=='info': print(round(tot,2));print([(c,round(a,2),round(d,2)) for c,(a,d) in zip(cs,sc)]);return
    if mode=='stills':
        im=[]
        for q in sys.argv[6:]: c,x=q.split(':');i=cs.index(c);im.append(fr(sc[i][0]+float(x)*sc[i][1]))
        n=8;im+= [np.zeros_like(im[0])]*(-len(im)%n);cv2.imwrite(sys.argv[5],np.vstack([np.hstack(im[i:i+n]) for i in range(0,len(im),n)])[:,:,::-1]);return
    N=int(tot*FPS);a,b=map(int,sys.argv[6].split('/'));r=range(N*(a-1)//b,N*a//b)
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',sys.argv[5]],stdin=subprocess.PIPE)
    for i in r: p.stdin.write(fr(i/FPS).tobytes())
    p.stdin.close();p.wait()
if __name__=='__main__': main()
