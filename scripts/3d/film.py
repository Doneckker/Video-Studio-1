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
SC={'queda':s_queda,'contador':s_contador,'despertar':s_despertar,'fogueira':s_fogueira,'maldicao':s_maldicao,'preco':s_preco,'vazios':s_vazios,'nome':s_nome,'pergunta':s_pergunta,'motivo':s_motivo,'guerreiro':s_guerreiro,'tela':s_tela,'parado':s_parado,'neve':s_neve,'sumiram':s_sumiram,'ajuda':s_ajuda,'mensagem':s_mensagem,'quarenta-e-oito':s_48,'final':s_final}
EMO={'fogueira':'curioso serio triste','maldicao':'serio medo bravo bravo triste','preco':'ironico','vazios':'medo serio','pergunta':'curioso serio','motivo':'curioso sereno serio sereno confiante','guerreiro':'curioso bravo ironico triste triste','despertar':'curioso','ajuda':'determinado','mensagem':'serio sereno feliz determinado','quarenta-e-oito':'determinado','final':'curioso curioso feliz'}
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
def timeline(slug):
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
    P=[];cur=[];si=lambda t:max(i for i,(a,_) in enumerate(sc) if t>=a-1e-6)
    def fl():
        if cur: P.append(list(cur));cur.clear()
    for w in ws:
        if cur and (si(w[1])!=si(cur[0][1]) or len(cur)>=4 or sum(len(x[0])+1 for x in cur)+len(w[0])>20): fl()
        cur.append(w)
        if re.search(r'[.!?…:;]$',w[0]) or (w[0].endswith(',') and len(cur)>1): fl()
    fl();return [(p,p[0][1],min(p[-1][2]+.5,P[i+1][0][1] if i+1<len(P) else 1e9)) for i,p in enumerate(P)]
FT=lambda n,s:ImageFont.truetype(os.path.join(ROOT,'public/fonts',n),int(s*W/1080))
def text(im,lines,cy,font,colors,stroke=7,alpha=1):
    lay=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(lay);k=W/1080;sp=font.getlength(' ');hh=font.size*1.05;y=cy*k-hh*len(lines)/2+hh/2;n=0
    for L in lines:
        x=W/2-(sum(font.getlength(w) for w in L)+sp*(len(L)-1))/2
        for w in L: d.text((x+2*k,y+5*k),w,font=font,fill=(0,0,0,200),anchor='lm',stroke_width=int(stroke*k),stroke_fill=(0,0,0,200));d.text((x,y),w,font=font,fill=colors[n],anchor='lm',stroke_width=int(stroke*k*.7),stroke_fill=(10,5,3,255));x+=font.getlength(w)+sp;n+=1
        y+=hh
    if alpha<1: lay.putalpha(lay.getchannel('A').point(lambda v:int(v*alpha)))
    im.alpha_composite(lay)
def overlay(a,name,u,D,t,PG):
    im=Image.fromarray(a).convert('RGBA');k=W/1080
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
