"""Japao antigo de montanha (nasceu no video do Sekiro): vila de telhados curvos com neve, lanternas de papel que apagam e acendem, templo pequeno com
Budas de madeira, ponte vermelha, telhado, casa de cha; a tosse (pose, fumaca), o fio de luz, a bolsa, a pedra que pulsa, a gota e o vidrinho;
e os doentes: escultor e emma (parecidos com os do jogo), vendedor e velhinha (gente comum). Desenho original, feito em codigo."""
import pecas,don
from pistas import *
import povo
from povo import morador,vive,_mecha,rumo,luzt,na_mao
G.update(
 vila=dict(sun=(.40,.62,.50),sunc=(.46,.56,.95,.7),amb=((.06,.06,.10),(.13,.16,.27)),fog=((.085,.115,.22),.0095,(.022,.032,.085),.95),expo=1.30,bloom=.6),
 vila_alta=dict(sun=(.45,.70,.35),sunc=(.42,.52,.92,.7),amb=((.06,.06,.10),(.12,.15,.26)),fog=((.075,.10,.20),.0042,(.022,.032,.085),.95),expo=1.35,bloom=.65),
 templo=dict(sun=(-.35,.75,.6),sunc=(.22,.25,.40,.6),amb=((.05,.036,.032),(.075,.07,.095)),fog=((.035,.026,.034),.007,(.02,.018,.035),.8),expo=1.32,bloom=.55),
 memoria=dict(sun=(-.35,.75,.6),sunc=(.62,.46,.30,.6),amb=((.10,.07,.05),(.20,.15,.12)),fog=((.16,.10,.06),.010,(.05,.03,.02),.8),expo=1.30,bloom=.6))
MAD,MAD2,REB,PAP,NEVE_,TELHA='#4a3024','#33231e','#93877a','#ffc67c','#c3d0e6','#39404e'
ROSA='#ff9cc0'
# ---- telhado japones, casas, lanternas e arvores
def telhado(m,o,w,d,h,cor=TELHA,bei=1.5,lev=1.0,neve=.55,n=None,yaw=0,seed=1,cume=None,j='x'):
    """quatro aguas com a curva para cima nas pontas. o: centro na altura do beiral; w,d: tamanho da parede; bei: beiral; lev: quanto a ponta sobe; neve 0..1"""
    r=np.random.default_rng(seed);X,Z=w/2+bei,d/2+bei;R=rot('y',yaw);o=V(*o);r0=cume if cume is not None else max(.35,(w-d)/2+.5);c=srgb(cor);ne=srgb(NEVE_);vs=(0,.22,.48,.76,1.)
    def P(lado,u,v,dy=0):
        y=h*v**1.45+lev*abs(u)**3.2*(1-v)**2;a=u*(X*(1-v)+r0*v) if lado<2 else (1 if lado==2 else -1)*(X*(1-v)+r0*v);b=(1 if lado==0 else -1)*Z*(1-v) if lado<2 else u*Z*(1-v);return o+R@V(a,y+dy,b)
    for lado in range(4):
        L=2*(X if lado<2 else Z);k=n or max(5,int(L/1.15));k=k if lado<2 else max(4,int(k*Z/X))
        for i in range(k):
            u0,u1=2*i/k-1,2*(i+1)/k-1;f=neve*(.62+.76*r.random())
            for a,b in zip(vs,vs[1:]):
                cc=ne*(.86+.2*r.random()) if (a+b)/2>1-f and r.random()<.93 else c*(1.22 if i%2 else .82);m.quad(P(lado,u0,a),P(lado,u1,a),P(lado,u1,b),P(lado,u0,b),cc,j,v=.05)
            m.quad(P(lado,u0,0,-.30),P(lado,u1,0,-.30),P(lado,u1,0),P(lado,u0,0),(ne if r.random()<neve*.7 else c*1.5),j);q=o+R@V(0,.15,0);A,B=P(lado,u0,0,-.28),P(lado,u1,0,-.28);C_,D_=[mix(p,V(o[0],o[1]-.1,o[2]),.32) for p in(A,B)];m.quad(A,B,D_,C_,srgb(MAD2)*.8,j)
    box(m,o+R@V(0,h+.10,0),(2*r0+.7,.42,.55),j,c*1.2,R);box(m,o+R@V(0,h+.36,0),(2*r0+.5,.16,.5),j,ne,R)
    for s in(-1,1): spike(m,o+R@V(s*(r0+.2),h+.1,0),o+R@V(s*(r0+.85),h+.95,0),.24,j,c*1.3,4,.7)
def shoji(m,l,o,w,h,nx=3,ny=4,yaw=0,cor=PAP,fio=.10,j='x'):
    """painel de papel aceso (em l) com grade de madeira (em m); o: meio do pe do painel"""
    R=rot('y',yaw);o=V(*o);p=lambda x,y,z:o+R@V(x,y,z);l.quad(p(-w/2,0,0),p(w/2,0,0),p(w/2,h,0),p(-w/2,h,0),srgb(cor),j,v=.03)
    for i in range(nx+1): box(m,p(-w/2+w*i/nx,h/2,.03),(fio*(1.8 if i in(0,nx) else 1),h,.10),j,srgb(MAD2),R)
    for i in range(ny+1): box(m,p(0,h*i/ny,.03),(w,fio*(1.8 if i in(0,ny) else 1),.10),j,srgb(MAD2),R)
@unico
def casa_jp(w=9.,d=7.,h=5.,k=0,luz=1.):
    """casa de madeira e reboco, frente para +z, com portas de papel acesas. Devolve (malha, mascara das partes acesas)"""
    m,l=M(),M();r=np.random.default_rng(k+7);re_=srgb(('#8d8272','#7d7468','#968a78')[k%3]);ma=srgb(MAD)
    box(m,(0,.35,0),(w+.9,.7,d+.9),'x',srgb('#565a68'));box(m,(0,.7+h/2,0),(w,h,d),'x',re_)
    for x in np.linspace(-w/2,w/2,4):
        for z in(-d/2,d/2): box(m,(x,.7+h/2,z),(.34,h,.34),'x',ma)
    for y in(.95,.7+h*.92):
        for s in(-1,1): box(m,(0,y,s*(d/2+.02)),(w,.34,.24),'x',ma);box(m,(s*(w/2+.02),y,0),(.24,.34,d),'x',ma)
    if k%3!=2: shoji(m,l,(-w*.18,.95,d/2+.10),w*.30,h*.78,2,4);shoji(m,l,(w*.18,.95,d/2+.10),w*.30,h*.78,2,4)
    else: shoji(m,l,(0,.95,d/2+.10),w*.62,h*.78,5,4)
    for s in(-1,1): shoji(m,l,(s*(w/2+.10),.7+h*.38,0),d*.42,h*.36,3,2,90*s)
    telhado(m,(0,.7+h,0),w,d,3.1+.12*w,TELHA if k%2 else '#40363a',1.6,.95,.45+.25*r.random(),seed=k+3)
    if k%4==1: telhado(m,(0,.7+h*.62,d/2+.9),w*.7,1.2,.7,TELHA,.5,.25,.4,seed=k)
    a,b=static(m),static(l);b[2][:]=.95*luz;return join(a,b),np.r_[np.zeros(len(a[2]),bool),np.ones(len(b[2]),bool)]
@unico
def _lanterna(cor):
    m,l=M(),M();c=srgb(cor);ys=[-.95,-.62,-.22,.22,.62,.95];rs=[.40,.74,.90,.90,.74,.40]
    lathe(l,list(zip(ys,rs)),'x',c,seg=9,cap=(0,0),cols=[c*.82,c*.95,c*1.1,c*.95,c*.82])
    for y,q in((-.98,.42),(.98,.42)): lathe(m,[(y-.10,q),(y+.10,q)],'x',srgb('#241a18'),seg=9)
    for y,q in zip(ys[1:-1],rs[1:-1]): lathe(m,[(y-.025,q+.02),(y+.025,q+.02)],'x',c*.35,seg=9,cap=(0,0))
    lathe(m,[(1.05,.03),(1.7,.03)],'x',srgb('#241a18'),seg=4);a,b=static(m),static(l);return join(a,b),np.r_[np.zeros(len(a[2]),bool),np.ones(len(b[2]),bool)]
CZ_LUZ='#74757f'
def apaga(q,mk,ac,e=1.5):
    """acende (ac=1) ou deixa cinza (ac=0) as partes marcadas em mk; ac pode ser um valor por triangulo"""
    T,C,E=q;ac=np.broadcast_to(np.asarray(ac,float),(len(E),));C=C.copy();E=np.array(E,float);k=ac[mk][:,None];C[mk]=C[mk]*k+srgb(CZ_LUZ)*(.55+.5*C[mk].mean(1,keepdims=True))*(1-k);E[mk]=E[mk]*0+e*ac[mk]+.0;return T,C,E
def lanterna(ac=1.,cor='#ffab4c',e=1.5): q,mk=_lanterna(cor);return apaga(q,mk,ac,e)
def balanca(q,o,t,k=0,am=5.,s=1.):
    """lanterna pendurada em o (o gancho), balancando no vento"""
    R=rot('z',am*math.sin(t*1.3+k*1.7))@rot('x',am*.6*math.sin(t*1.0+k*2.3));return (q[0]*s-V(0,1.7*s,0))@R.T+V(*o),q[1],q[2]
def luz_l(o,ac=1.,t=0,k=0,r=6.,f=1.): a=ac*f*(1+.06*math.sin(t*7+k*3)+.04*math.sin(t*17+k));return (o[0],o[1],o[2],1.75*a,.86*a,.32*a,r)
@unico
def pinheiro_jp(h=9.,k=0):
    m=M();r=np.random.default_rng(k);lathe(m,[(0,.42),(h*.35,.32)],'x',srgb('#3a2a24'),seg=5)
    for i in range(4): y=h*(.20+.20*i);a=h*(.27-.055*i);lathe(m,[(y,a),(y+.3,a*.94),(y+h*.17,a*.55)],'x',srgb('#26403f'),(r.uniform(-.15,.15),0,0),seg=8);lathe(m,[(y+.32,a*.88),(y+h*.27,.05)],'x',srgb(NEVE_)*(.9 if i%2 else 1.05),seg=8)
    return static(m)
@unico
def cerejeira(k=0,neve=1):
    """arvore de galhos nus, torta, com neve em cima dos galhos"""
    m=M();r=np.random.default_rng(k+2)
    def ga(p,d,l,w,n):
        q=p+d*l;lathe(m,[(0,w),(l,w*.66)],'x',srgb('#3b2c2a'),p,align(V(0,1.,0),d),seg=5)
        if neve and abs(d[1])<.85: box(m,(p+q)/2+V(0,w*.8,0),(l*.8,.10+w*.35,w*1.3),'x',srgb(NEVE_),align(V(1.,0,0),d))
        if n:
            for _ in range(3 if n>1 else 2): e=d+r.normal(0,.55,3)+V(0,.18,0);ga(q,e/np.linalg.norm(e),l*r.uniform(.6,.8),w*.6,n-1)
    ga(V(0,0,0),V(.18,1.,0)/1.02,3.4,.55,3);return static(m)
@unico
def serra(z=-245.,n=13,seed=2):
    """montanhas com neve no alto, ao fundo"""
    m=M();r=np.random.default_rng(seed)
    for i in range(n):
        x=(i-(n-1)/2)*34*abs(z)/190+r.uniform(-9,9);e_=max(.6,abs(z)/190);h=e_*r.uniform(46,92)*(1.1 if abs(i-(n-1)/2)>2 else .72);w=e_*r.uniform(30,46);o=(x,-8,z+r.uniform(-24,14));lathe(m,[(0,w),(h*.30,w*.66),(h*.55,w*.40)],'x',srgb('#2c3850'),o,rot('y',r.uniform(0,90)),seg=7,cap=(0,0));lathe(m,[(h*.55,w*.40),(h*.80,w*.17),(h,.2)],'x',srgb('#a9b9d8'),o,rot('y',r.uniform(0,90)),seg=7,cap=(0,0))
    return static(m)
neva=lambda t,o=(0,9,0),box_=(40,26,34),n=170,sz=.085,seed=6: motes(t,n,o,box_,seed,'#e6eefc',sz,-2.6,.9,1.1)
@unico
def chao_neve(c='#8596ba',ext=70,n=40,seed=3): return static(ground(c,ext,n,seed,.22,7))
# ---- a vila: ruas de casas no vale. Cada casa tem uma lanterna grande na frente (LV) e um dono de luz
@unico
def _vila():
    r=np.random.default_rng(23);L,mk,dn,LV,CA=[],[],[],[],[]
    def poe(q,mm=None,d=-1): L.append(q);mk.append(np.zeros(len(q[2]),bool) if mm is None else mm);dn.append(np.full(len(q[2]),d))
    i=0
    for f in range(8):
        for x in(-41,-26,-11.5,11.5,26,41):
            if (f,x) in((3,-11.5),(6,26)): continue
            x_=x+r.uniform(-2.,2.);z=-10-17*f+r.uniform(-3,3)+(4 if abs(x)>30 else 0);y=.0+.0*f+.05*max(0,abs(x)-20)**1.25;s=r.uniform(.92,1.18);yw=(38 if x<0 else -38)+r.uniform(-16,16);q,m_=casa_jp((9.,10.5,8.2)[i%3],7.,(5.,5.6,4.6)[(i//2)%3],i%6,.8);o=V(x_,y,z);poe(put(q,o,yw,s),m_,i);p=o+rot('y',yw)@V(3.4,0,5.6)*s
            m=M();lathe(m,[(0,.14),(4.9,.11)],'x',srgb(MAD2),p,seg=5);box(m,p+V(0,4.9,0),(1.9,.16,.16),'x',srgb(MAD2),rot('y',yw));poe(static(m));g=p+rot('y',yw)@V(.75,4.8,0);ql,ml=_lanterna('#ffab4c');poe(put(ql,g-V(0,1.45,0),yw,.86),ml,i);LV.append(g-V(0,1.45,0));CA.append((o,yw,s));i+=1
    for k in range(46):
        x=r.uniform(-62,62);z=r.uniform(-150,14)
        if abs(x)<8 or any(np.hypot(x-c[0][0],z-c[0][2])<8.5 for c in CA): continue
        poe(put(pinheiro_jp(r.uniform(8,13),k%5),(x,.05*max(0,abs(x)-20)**1.25-.2,z),0,1.) if k%4 else put(cerejeira(k%4),(x,-.1,z),r.uniform(0,360),1.05))
    g=chao_neve('#8294ba',150,64,4);T=g[0].copy();T[...,1]+=.05*np.maximum(0,np.abs(T[...,0])-20)**1.25-.25;poe((T,g[1],g[2]));m=M()
    for k in range(60): z=8-2.7*k;box(m,(1.6*math.sin(z*.05)+r.uniform(-.3,.3),-.02,z),(r.uniform(3.2,4.4),.18,1.9),'x',srgb('#4d566e')*r.uniform(.85,1.15),rot('y',r.uniform(-9,9)))
    poe(static(m));return join(*L),np.concatenate(mk),np.concatenate(dn),np.array(LV),CA
NV=len(_vila()[3])   # quantas casas (e lanternas) a vila tem
def vila(ac=1.,e=1.5):
    """a vila de noite. ac: 1 acesa, 0 cinza, ou um valor por casa (NV)"""
    q,mk,dn,LV,_=_vila();a=np.broadcast_to(np.asarray(ac,float),(NV,));k=np.where(dn>=0,a[np.maximum(dn,0)],1.);T,C,E=apaga(q,mk,k,e);j=mk&(q[2]<.9);return T,C,E
def luzes_vila(eye,ac,t,n=8,r=7.,f=1.):
    """as n lanternas acesas mais perto da camera, como luzes de verdade"""
    LV=_vila()[3];a=np.broadcast_to(np.asarray(ac,float),(NV,));d=np.linalg.norm(LV-V(*eye),axis=1)+(a<.05)*999;return [luz_l(LV[i]+V(0,.2,.6),a[i],t,i,r,f) for i in np.argsort(d)[:n] if a[i]>.05]
# ---- o templo por fora: varanda, porta de correr, telhado. A porta fica no plano z=0
@unico
def _templo_fora(luz=1.):
    m,l=M(),M();ma=srgb(MAD);w=17.
    box(m,(0,.6,3.4),(w+3,1.2,6.8),'x',ma*.8);[box(m,(0,1.22,.35+.95*i),(w+3.2,.10,.86),'x',ma*(1.25 if i%2 else 1.05)) for i in range(7)]
    for i in range(3): box(m,(0,.98-.38*i,7.2+.8*i),(6.5,.40,.9),'x',srgb('#6c7183')*(1-.08*i));box(m,(0,1.20-.38*i,7.25+.8*i),(5.4,.07,.6),'x',srgb(NEVE_))
    for x in(-8.6,-4.1,4.1,8.6): lathe(m,[(1.2,.42),(13.2,.40)],'x',ma*1.15,(x,0,.0),seg=8)
    for x in(-9.6,-5.2,5.2,9.6): lathe(m,[(1.2,.36),(12.4,.34)],'x',ma*1.05,(x,0,6.4),seg=8)
    for s in(-1,1):
        box(m,(s*6.35,7.2,-.05),(4.2,12.,.4),'x',srgb(REB)*.9);shoji(m,l,(s*6.35,4.0,.20),3.3,6.4,3,4);box(m,(s*6.35,2.4,.2),(4.2,2.4,.3),'x',ma)
        box(m,(s*7.5,2.55,6.4),(4.2,.22,.22),'x',ma*1.3);[box(m,(s*(5.7+.9*i),1.9,6.4),(.14,1.4,.14),'x',ma*1.2) for i in range(5)]
    box(m,(0,12.75,.0),(w+1,1.1,.7),'x',ma);box(m,(0,12.2,6.4),(w+3,.6,.5),'x',ma);telhado(m,(0,12.7,1.5),w+1.,11.,7.2,TELHA,2.4,1.9,.6,22,seed=5);a,b=static(m),static(l);b[2][:]=.85*luz;return join(a,b)
@unico
def _folha_shoji(w,h,luz): m,l=M(),M();box(m,(0,h*.11,0),(w,h*.22,.16),'x',srgb(MAD)*1.2);shoji(m,l,(0,h*.22,.02),w,h*.78,3,5);l.quad(V(-w/2,h*.22,-.03),V(w/2,h*.22,-.03),V(w/2,h,-.03),V(-w/2,h,-.03),srgb(PAP),'x');a,b=static(m),static(l);b[2][:]=.85*luz;return join(a,b)
def portas(ab=0.,luz=1.,w=3.75,h=11.,y=1.22):
    """as duas folhas de correr; ab 0..1 abre para os lados"""
    f=_folha_shoji(w,h,round(float(luz),2));return join(*[put(f,(s*(w/2+ab*(w-.35)),y,-.10-.16*(s>0)),0) for s in(-1,1)])
def templo_fora(ab=0.,luz=1.,ac=1.,t=0):
    """frente do templo, com duas lanternas (LT). ab abre a porta; luz: papel aceso; ac: lanternas"""
    return join(_templo_fora(round(float(luz),2)),portas(ab,luz),*[balanca(lanterna(ac),p,t,i,4,1.25) for i,p in enumerate(LT)])
LT=(V(-4.3,11.9,6.3),V(4.3,11.9,6.3))
@unico
def patio():
    """o que ha em volta do templo: neve, pedras do caminho, lanterna de pedra, pinheiros e montanha"""
    m=M();r=np.random.default_rng(8)
    for k in range(12): box(m,(r.uniform(-.4,.4),.02,11.+2.5*k),(r.uniform(3.4,4.6),.2,1.9),'x',srgb('#525b73')*r.uniform(.85,1.15),rot('y',r.uniform(-8,8)))
    for s in(-1,1): put_=(s*8.5,0,14.);toro(m,put_)
    return join(static(m),chao_neve(),*[put(pinheiro_jp(h,i),(x,-.2,z)) for i,(x,z,h) in enumerate(((-17,2,13),(18,-1,15),(-22,14,12),(24,12,11),(-15,-12,17),(16,-13,16)))],serra(-120,9,4))
def toro(m,o):
    """lanterna de pedra com neve"""
    c=srgb('#7d8397');o=V(*o);lathe(m,[(0,1.1),(.5,1.0),(.6,.45),(3.0,.40),(3.2,.95),(3.6,.95)],'x',c,o,seg=6);[box(m,o+V(x,4.2,z),(.22,1.2,.22),'x',c) for x in(-.55,.55) for z in(-.55,.55)];box(m,o+V(0,4.2,0),(.7,.8,.7),'x',srgb('#ffb45a'));lathe(m,[(4.8,1.35),(5.2,1.0),(5.8,.25)],'x',c,o,seg=6);lathe(m,[(5.05,1.2),(5.4,.9),(5.95,.1)],'x',srgb(NEVE_),o,seg=6)
# ---- o templo por dentro. Parede do fundo no plano z=-7, virada para +z; assoalho; Budas entalhados
@unico
def buda(k=0,cor=None):
    """Buda de madeira sentado (altura 3), com cara fechada"""
    m=M();r=np.random.default_rng(k);c=srgb(cor or('#7a5334','#6a4630','#8a6240','#5c3f2e')[k%4]);lathe(m,[(0,1.15),(.22,1.2),(.42,.95)],'x',c*.75,seg=8);elipsoide(m,(0,.72,.12),(1.12,.36,.82),'x',c,4,9);lathe(m,[(.7,.72),(1.3,.62),(1.75,.70),(1.98,.30)],'x',c*1.05,seg=8,sz=.72)
    for s in(-1,1): lathe(m,[(-.95,.20),(0,.24)],'x',c*1.0,(s*.72,1.72,.05),rot('z',s*14)@rot('x',-28),seg=6)
    box(m,(0,.98,.62),(.62,.24,.34),'x',c*1.1);elipsoide(m,(0,2.36,.03),(.46,.50,.44),'x',c*1.12,6,9);elipsoide(m,(0,2.88,-.05),(.24,.20,.24),'x',c*.8,4,7)
    for s in(-1,1): box(m,(s*.18,2.46,.43),(.24,.07,.07),'x',c*.3,rot('z',s*24));box(m,(s*.17,2.34,.44),(.17,.05,.05),'x',c*.25,rot('z',s*8));elipsoide(m,(s*.47,2.3,0),(.07,.2,.1),'x',c,3,5)
    box(m,(0,2.10,.42),(.24,.05,.05),'x',c*.25);lathe(m,[(-.05,.09),(.08,.03)],'x',c*1.1,(0,2.27,.46),rot('x',90),seg=5);return static(m)
@unico
def salao_budas():
    m=M();ma=srgb(MAD);r=np.random.default_rng(3)
    box(m,(0,-.42,2),(30,.2,24),'x',ma*.35)
    for i in range(14):
        for k in range(5): box(m,(-13+2*i,-.15,-5.6+3.9*k+1.9*(i%2)),(1.92,.3,3.84),'x',ma*r.uniform(.95,1.3))
    box(m,(0,7,-7.6),(28,14.6,.6),'x',srgb('#4c3f3a'))
    for x in(-12,-6,0,6,12): box(m,(x,7,-7.1),(.62,14.4,.5),'x',ma*1.1)
    for y in(.4,9.6,13.8): box(m,(0,y,-7.05),(28,.55,.55),'x',ma)
    for y,z,d in((2.0,-5.9,2.2),(5.3,-6.4,1.4)): box(m,(0,y,z),(24,.28,d),'x',ma*1.35);[box(m,(x,y/2,z),(.3,y,.3),'x',ma) for x in(-11.5,-4,4,11.5)]
    L=[static(m)];i=0
    for y,z,s0,n in((2.14,-5.8,.82,9),(5.44,-6.35,.66,11)):
        for a in range(n): x=(a-(n-1)/2)*(22/(n))+r.uniform(-.25,.25);L.append(put(buda(i%7),(x,y,z),r.uniform(-14,14),s0*r.uniform(.85,1.12)));i+=1
    for x,z,s in((-9.5,-2.5,1.2),(-7.2,-3.6,.9),(9.4,-2.8,1.15),(7.6,-3.7,.85),(-10.6,1.2,1.0),(10.8,1.4,1.05),(-8.4,-.2,.6),(8.6,.2,.65)): L.append(put(buda(i%7),(x,0,z),-4*x,s));i+=1
    return join(*L)
VELAS_T=((-4.6,2.15,-4.9),(4.6,2.15,-4.9),(-6.0,0,1.),(6.2,0,1.4))
def velas_t(t,k=1.): return join(*[vela(p,t+i,.55,k) for i,p in enumerate(VELAS_T)])
def luzes_t(t,k=1.): return [luzt(V(*p)+V(0,2.0,.9),t,.72*k,i,7.) for i,p in enumerate(VELAS_T)]
@unico
def entalhe():
    """bloco de madeira com o Buda pela metade, e as lascas no chao"""
    m=M();c=srgb('#9a6f46');r=np.random.default_rng(2);lathe(m,[(0,.95),(1.25,.88)],'x',c,seg=8)
    for i in range(16): a=r.uniform(0,6.28);d=r.uniform(1.1,2.6);box(m,(d*math.sin(a),.05,d*math.cos(a)),(.34,.05,.14),'x',c*r.uniform(1.,1.4),eul(r.uniform(-20,20),r.uniform(0,360),0))
    q=buda(2,'#a87a4c');h=q[0].mean(1)[:,1]>1.0;return join(static(m),(q[0][h]+V(0,.1,0),q[1][h],q[2][h]))
@unico
def cinzel():
    """ferramenta de entalhar: cabo na origem, ponta para +y"""
    m=M();lathe(m,[(-.85,.15),(-.2,.17),(.35,.12)],'x',srgb('#8a5a34'),seg=7);box(m,(0,.95,0),(.20,1.25,.08),'x',srgb('#b9bcc8'),tap=(1.3,.5));return static(m)
# ---- telhado para correr em cima, ponte vermelha, parede do templo e mesa de cha
@unico
def telhado_grande():
    """telhado grande visto de cima dele: a cumeeira passa por y=0 no eixo x, e a agua da frente desce para +z"""
    m=M();telhado(m,(0,-9.3,0),44,17,9.,TELHA,2.2,2.2,.50,40,seed=9,cume=15.);return static(m)
@unico
def ponte_jp(l=34.):
    """ponte vermelha em arco sobre o eixo x; o piso no meio fica em y=0"""
    m=M();ve=srgb('#8f2f26');r=np.random.default_rng(1);n=26;Y=lambda x:-3.4*(2*x/l)**2
    for i in range(n): x=(i+.5)/n*l-l/2;a=math.degrees(math.atan(-3.4*8*x/l/l));box(m,(x,Y(x)-.18,0),(l/n*.94,.32,6.6),'x',srgb('#6a4332')*r.uniform(.85,1.15),rot('z',a));(box(m,(x,Y(x)+.04,r.uniform(-1,1)),(l/n*.9,.10,6.2),'x',srgb(NEVE_)*.95,rot('z',a)) if i%5==2 else None)
    for s in(-1,1):
        for i in range(n):
            a,b=i/n*l-l/2,(i+1)/n*l-l/2;p,q=V(a,Y(a),s*3.3),V(b,Y(b),s*3.3);d=q-p;L=np.linalg.norm(d)+.04
            for h,e in((2.6,.34),(1.5,.2)): box(m,(p+q)/2+V(0,h,0),(L,e,e),'x',ve,align(V(1.,0,0),d))
            box(m,(p+q)/2+V(0,2.80,0),(L,.10,.32),'x',srgb(NEVE_),align(V(1.,0,0),d));box(m,(p+q)/2+V(0,-.45,0),(L,.6,.4),'x',ve*.7,align(V(1.,0,0),d))
        for i in range(0,n+1,4): x=i/n*l-l/2;box(m,(x,Y(x)+1.4,s*3.3),(.46,3.4,.46),'x',ve*1.1);lathe(m,[(0,.34),(.35,.40),(.8,.05)],'x',srgb('#3a3442'),(x,Y(x)+3.1,s*3.3),seg=7)
    return static(m)
@unico
def parede_templo():
    """parede de tabuas escuras, plano z=0, para pendurar plaquinhas e pergaminho"""
    m=M();r=np.random.default_rng(5);c=srgb('#5a4034')
    box(m,(0,-.42,7),(32,.2,15),'x',srgb(MAD)*.35)
    for i in range(15): x=-14+2*i;[box(m,(x,1.5+4*k+(i%2)*1.6,-.2),(1.94,3.96,.3),'x',c*r.uniform(.78,1.15)) for k in range(5)]
    for y in(1.2,14.6): box(m,(0,y,.1),(30,.8,.6),'x',srgb(MAD)*1.1)
    for i in range(15):
        for k in range(4): box(m,(-14+2*i,-.15,1.7+3.4*k),(1.92,.3,3.34),'x',srgb(MAD)*r.uniform(.95,1.3))
    return static(m)
@unico
def _placa(txt,cor):
    m=M();c=srgb('#b98a56');w,h=2.1,1.35;P_=[V(-w,-h,0),V(w,-h,0),V(w,h*.62,0),V(0,h*1.30,0),V(-w,h*.62,0)];z=V(0,0,.17)
    for s in(-1,1): ce=V(0,-.05,.17*s);[m.tri(ce,P_[i]+z*s,P_[(i+1)%5]+z*s,c*(1 if s>0 else .8),'x') for i in range(5)]
    for i in range(5): m.quad(P_[i]-z,P_[(i+1)%5]-z,P_[(i+1)%5]+z,P_[i]+z,c*.6,'x')
    for i in(2,3): a,b=P_[i],P_[(i+1)%5];d=b-a;box(m,(a+b)/2+V(0,.10,0),(np.linalg.norm(d)+.3,.24,.62),'x',srgb('#5a2a22'),align(V(1.,0,0),d))
    q=[static(m)]
    if txt:
        for s in(1,-1): L=letras(txt,1.45,.10,cor);f=min(1,3.5/np.ptp(L[0][...,0]));q.append(put(L,V(0,-.98,.20*s),0 if s>0 else 180,f))
    return join(*q)
def placa(txt='',cor='#2a1410',vira_=0.):
    """plaquinha de madeira de templo, com telhadinho; vira_: graus em volta do eixo deitado"""
    q=_placa(txt,cor);return xf(q,rot('x',vira_)) if vira_ else q
@unico
def mesa_cha():
    m=M();c=srgb('#6a3f2a');lathe(m,[(1.55,2.9),(1.85,2.95)],'x',c,seg=14);[box(m,(x,.78,z),(.4,1.6,.4),'x',c*.7) for x in(-1.6,1.6) for z in(-1.6,1.6)]
    k=srgb('#3a3e4a');lathe(m,[(1.86,.55),(2.3,.85),(2.75,.62),(2.85,.2),(3.0,.14)],'x',k,(.1,0,-.2),seg=9);spike(m,(.8,2.35,-.1),(1.55,2.95,.0),.20,'x',k,5,.9);[box(m,(.1+s*.62,3.0,-.2),(.10,.75,.12),'x',k*1.4,rot('z',s*18)) for s in(-1,1)];box(m,(.1,3.38,-.2),(1.1,.12,.12),'x',k*1.4);return static(m)
@unico
def copo(cor='#a9b4a6'): m=M();lathe(m,[(-.35,.24),(-.28,.34),(.32,.40)],'x',srgb(cor),seg=8,cap=(1,0));lathe(m,[(.18,.36),(.20,.01)],'x',srgb('#6f8a3a'),seg=8,cap=(0,0));return static(m)
def vapor_cha(o,t,k=0): return fumaca([V(*o),V(*o)+V(.15*math.sin(t*1.3+k),.9,0),V(*o)+V(-.2*math.sin(t+k),2.0,.1)],t,7,.055,3+k,.45,'#b3a596',.12)
# ---- a tosse: sempre o mesmo som (3d/tosse), sempre a mesma batida
TOS=((0.,1.),(.36,.85),(.62,.55))   # quando cada "cof" comeca dentro do som, e a forca
def cof(x):
    """quanto o corpo dobra x segundos depois do comeco da tosse (0..1)"""
    return max([a*(rampa(x,b-.05,b+.05)*(1-rampa(x,b+.09,b+.30))) for b,a in TOS]) if -.1<x<1.1 else 0.
def tossindo(p,x,fica=.35,dobra=1.):
    """soma a tosse a uma pose: corpo dobra em cada cof. fica: quanto ele continua curvado entre um e outro; dobra: quanto se curva. Devolve (pose, abre a boca, mao na boca 0..1)"""
    k=cof(x);m_=rampa(x,-.22,-.02)*(1-rampa(x,1.0,1.4));q=dict(p);f=lambda j,d:q.update({j:tuple(np.array(q.get(j,(0,0,0)),float)+np.array(d,float))})
    f('spine',((7*fica*m_+17*k)*dobra,0,3*k));f('head',((3*m_+11*k)*dobra,0,-4*k));f('armL',(-6*k,0,8*k));q['bob']=q.get('bob',0)-.12*k;return q,k,m_
BOCA=(-.16,6.92,1.92)   # onde o punho para, na frente da boca
def bafo(o,d,x,s=1.,seed=1,n=26):
    """a fumacinha escura que sai da boca: o=boca, d=para onde, x=segundos desde o comeco da tosse"""
    L=[];d=V(*d)/np.linalg.norm(d);r=np.random.default_rng(seed);cs=[srgb(c) for c in('#120c18','#1d1424','#2c1a2c')]
    for j,(b,a) in enumerate(TOS):
        y=x-b
        if y<0 or y>1.7: continue
        for i in range(n):
            v=r.uniform(.55,1.25);k=y/(1.7*r.uniform(.7,1.));q=r.normal(0,1,3)
            if k>=1: continue
            p=V(*o)+d*s*(3.4*v*a*(1-math.exp(-y*3.0)))+q*s*(.08+.95*(1-math.exp(-y*1.6)))*.5+V(0,s*(.25*y+.55*y*y),0);w=s*(.07+.20*min(1,y*4))*(1-k)**.6*r.uniform(.5,1.3)*a;R=eul(*(q*90+y*80));X=[p+R@V(*z)*w for z in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))];f_=((0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5))
            L.append((np.array([[X[u] for u in z] for z in f_]),np.array([cs[i%3]*(.7+1.6*((sum(z)+i)%4==0)) for z in f_]),np.full(8,.001)))
            if i%5==0: L.append((np.array([[p+.05*s*V(*z) for z in((1,0,0),(-.5,.87,0),(-.5,-.87,0))]]),srgb('#d0405a')[None],np.array([1.3*(1-k)])))
        r=np.random.default_rng(seed+j+1)
    return join(*L) if L else None
def boca(I_): R,b=I_['W']['head'];d=R@V(0,0,1.);d[1]=d[1]*.25+.02;return I_['g'](R@V(0,7.35,1.45)+b),d
def tossidor(nome,pose,face,move,yaw,t,xs,s=1.,mao_='R',cor=None,fum=1.,**k):
    """morador que tosse. xs: segundos desde o comeco de cada tosse (lista). Devolve malha (com a fumacinha) e dict"""
    x=max([v for v in(xs if isinstance(xs,(list,tuple)) else [xs]) if v>-.25] or [-9]);x=min([v for v in(xs if isinstance(xs,(list,tuple)) else [xs]) if v>-.25] or [-9]);p,ab,mb=tossindo(pose,x,.35,k.pop('dobra',1.));h=list(k.pop('hand',None) or ());ms=dict(k.pop('maos',None) or {});pu=dict(k.pop('pulso',None) or {})
    if h and isinstance(h[0],str): h=[tuple(h)]
    if mb>.02 and mao_:
        a=[q for q in h if q[0]==mao_];de=V(*a[0][1]) if a else V(-1.55 if mao_=='R' else 1.55,4.2,1.0);b=V(*BOCA)*[1 if mao_=='R' else -1,1,1];h=[q for q in h if q[0]!=mao_]+[(mao_,tuple(mix(de,b,mb)))]
        if mb>.5: ms[mao_]='punho';pu[mao_]=((.9 if mao_=='R' else -.9,.45,-.1),(0,-.2,-1.))
    f=mixe(expr(face) if isinstance(face,str) else face,expr('dor'),min(1,mb*.45+ab*.55));q,I_=morador(nome,p,f,move,yaw,t,s,hand=tuple(h) or None,maos=ms or None,pulso=pu or None,voz=max(k.pop('voz',0),ab*.9),**k)
    if cor is not None: q=tint(q,cor[0],cor[1])
    if fum and x>-.1: o,d=boca(I_);q=join(q,bafo(o,d,x,s*fum))
    I_['x']=x;return q,I_
def seiza(t,**k):
    """ajoelhado, sentado nos calcanhares (move y=0)"""
    d={'bob':-3.42+.02*math.sin(t*1.9),'spine':(5+1.2*math.sin(t*1.9),0,0),'head':(2*math.sin(t*.9),0,0),'thighL':(-86,0,9),'thighR':(-86,0,-9),'shinL':(158,0,0),'shinR':(158,0,0),'footL':(40,0,0),'footR':(40,0,0),'armL':(-22,0,6),'armR':(-22,0,-6),'foreL':(-46,0,0),'foreR':(-46,0,0)};d.update(k);return d
@unico
def _colo(cor):
    """o pano do quimono em volta de quem esta sentado: joelhos na frente, barra em volta"""
    m=M();c=srgb(cor)
    for s in(-1,1): elipsoide(m,(s*.74,.60,.95),(.92,.62,1.55),'x',c*(1.08 if s>0 else .94),6,10,rot('y',s*16))
    elipsoide(m,(0,.62,.55),(1.0,.50,1.35),'x',c*1.0,5,9);elipsoide(m,(0,.42,-.45),(1.75,.50,1.45),'x',c*.90,4,11);return static(m)
def sentado(nome,pose,face,move,yaw,t,xs=-9,s=1.,**k):
    """tossidor sentado no chao, com o pano do quimono arrumado"""
    q,I_=tossidor(nome,pose,face,move,yaw,t,xs,s,**k);return join(q,put(_colo(povo.TIPOS[nome]['cor'][2 if nome=='emma' else 0]),move,yaw,s*povo.TIPOS[nome]['alt'])),I_
# ---- NPCs do jogo, com os tracos em productions/sekiro-tosse/checagem.md
def escultor(t,x=-9,move=(0,0,0),yaw=0,s=1.05,pose=None,face='serio',curva=17,**k):
    """o velho que entalha Budas: cabeleira e barba grisalhas e desgrenhadas, manto marrom gasto, manga esquerda vazia, sempre curvado e sentado"""
    k.setdefault('dobra',.6);return sentado('escultor',pose or seiza(t,spine=(curva,0,0),head=(6,0,0),armL=(4,0,2)),face,move,yaw,t,x,s,**k)
def emma(t,move=(0,0,0),yaw=0,s=1.,pose=None,face='sereno',x=-9,luz=None,**k):
    """a medica: cabelo preto preso atras com mechas dos lados, casaco verde-acinzentado por cima do quimono claro, gestos calmos. luz=ponto da mao: segura a lanterna"""
    if luz is not None: k.setdefault('hand',(('R',luz),));k.setdefault('maos',{'R':'punho'});k.setdefault('pulso',{'R':((0,-.15,1),(1,-.2,0))})
    q,I_=tossidor('emma',pose or vive('emma',t),face,move,yaw,t,x,s,mao_='L',**k)
    if luz is not None: p=I_['g'](palma(I_['W'],'R',.12,.10)[0]);I_['luz']=p-V(0,1.62*.62*s+.55*s,0);m=M();lathe(m,[(-.55*s,.03),(0,.03)],'x',srgb('#241a18'),p,seg=4);q=join(q,static(m),balanca(lanterna(1.,'#ffc070',1.35),p-V(0,.5*s,0),t,1,5,.62*s))
    return q,I_
# ---- objetos da historia
def braco_madeira(W,k=1.):
    """o braco de madeira por cima da manga esquerda do Donecker (o corpo dele nao muda). Somar a malha"""
    T,C,Jn=_braco();o=np.empty_like(T)
    for j in set(Jn): i=Jn==j;o[i]=T[i]@W[j][0].T+W[j][1]
    return o,C,np.zeros(len(o))
@unico
def _braco():
    m=M();Rz=rot('z',13);S=V(1.12,6.3,0);at=lambda t:S+Rz@V(0,-t,0);ma,m2,me,co=[srgb(c) for c in('#a87442','#7a4f2e','#b9995c','#3a2c26')]
    for i in range(6):   # ripas em volta do antebraco, presas por aros
        a=2*math.pi*i/6;R=Rz@rot('y',math.degrees(a));box(m,at(1.16)+R@V(0,-.58,.57),(.46,1.12,.13),'foreL',ma if i%2 else m2,R,(1.12,1))
    for y in(-.10,-.98): lathe(m,[(y-.09,.66),(y+.09,.66)],'foreL',me,at(1.16),Rz,seg=10)
    lathe(m,[(-.62,.64),(-.50,.64)],'foreL',co,at(1.16),Rz,seg=10,cap=(0,0))
    for i in range(5): a=2*math.pi*i/5+.3;R=Rz@rot('y',math.degrees(a));box(m,at(0)+R@V(0,-.72,.56),(.50,.80,.12),'armL',m2 if i%2 else ma,R)
    lathe(m,[(-1.16,.62),(-1.02,.62)],'armL',me,S,Rz,seg=10,cap=(0,0));spike(m,at(1.16)+Rz@V(.62,-.15,0),at(1.16)+Rz@V(1.25,.75,0),.22,'foreL',me,4,.4)
    box(m,at(2.42)+Rz@V(.34,.0,0),(.12,.56,.60),'handL',ma,Rz,(.9,.9));[box(m,at(2.76)+Rz@V(.27,-.02,-.22+.15*i),(.10,.30,.12),'handL',m2,Rz) for i in range(4)]
    return np.array(m.t),np.array(m.c),np.array(m.j)
def fio(P,t,a=0.,b=1.,r=.06,cor='#ffcf72',n=46,e=2.3,puxa=1.,nos=1.,onda=.10):
    """fio de luz pela curva P, do trecho a ate b (0..1). A luz corre de P[-1] para P[0] (puxa=1) ou ao contrario (-1)"""
    if b-a<.004: return None
    k=np.linspace(a,b,n);Q=np.array([poly(P,x) for x in k]);w=np.minimum(1,np.minimum(k,1-k)*12)[:,None];Q=Q+onda*w*np.stack([np.sin(k*31+t*5),np.cos(k*27+t*4.3),np.sin(k*23-t*3.7)],1);b_=.55+.45*np.sin(k*46+puxa*t*19);T,C=_mecha(Q,r*(.75+.65*b_**3),cor);E=np.repeat((e*(.55+.6*b_[:-1]**2)),2);E=np.tile(E,3)[:len(T)];C=np.maximum(C,srgb(cor)*.8);L=[(T,C,E)]
    if nos:
        z=(np.arange(7)/7-puxa*t*.8)%1;L_=[]
        for i,v in enumerate(z):
            if a<v<b: p=poly(P,v);s=r*2.3*nos;m=M();lathe(m,[(-s,.01),(0,s),(s,.01)],'x',srgb('#fff0c4'),p,eul(t*200+i*50,i*70,0),seg=5);L_.append(lum(static(m),2.8))
        L+=L_
    return join(*L)
@unico
def _bolsa(ab):
    """bolsa de pano com cordao, boca para cima; ab 0..1 abre a boca"""
    m=M();c=srgb('#7d4b36');f=.30+.62*ab;n=14;cs=lambda k:[c*k*(1.12 if i%2 else .88) for i in range(n)]
    pr=[(0,.62),(.22,.98),(.85,1.16),(1.45,1.02),(1.90,f),(2.02,f*.98),(2.42+.10*(1-ab),f*1.28)];P_=lambda y,r,i:V(r*math.sin(2*math.pi*i/n),y,r*math.cos(2*math.pi*i/n))
    for (y0,r0),(y1,r1) in zip(pr,pr[1:]):
        for i in range(n): g=1.+.06*(i%2)*(y0>.5);m.quad(P_(y0,r0*(1+.06*(i%2)*(y0>.2)),i),P_(y0,r0*(1+.06*((i+1)%2)*(y0>.2)),i+1),P_(y1,r1*(1+.07*((i+1)%2)),i+1),P_(y1,r1*(1+.07*(i%2)),i),c*(1.12 if i%2 else .86)*(1.15 if y0>1.95 else 1),'x')
    lathe(m,[(1.88,f*1.10),(2.04,f*1.10)],'x',srgb('#d8a03a'),seg=n,cap=(0,0))
    if ab>.05: lathe(m,[(2.40+.10*(1-ab),f*1.20),(2.0,f*.90),(1.5,f*.92),(.9,.8),(.8,.02)],'x',srgb('#241318'),seg=n,cap=(0,0))
    else: lathe(m,[(2.3,.3),(2.32,.02)],'x',c*.4,seg=n,cap=(0,0))
    for s in(-1,1): x=s*(f*1.1);lathe(m,[(-.80,.045),(0,.045)],'x',srgb('#d8a03a'),(x,1.96,.30),eul(-22,0,s*20),seg=5);lathe(m,[(-1.05,.13),(-.76,.09)],'x',srgb('#c23a2c'),(x,1.96,.30),eul(-22,0,s*20),seg=6)
    return static(m)
def bolsa(ab=0.,infla=0.): q=_bolsa(round(float(ab),2));k=1+.16*infla;return q[0]*[k,1-.10*infla,k],q[1],q[2]
@unico
def _pedra():
    m=M();r=np.random.default_rng(6);lathe(m,[(-.55,.12),(-.34,.44),(.02,.55),(.34,.40),(.58,.08)],'x',srgb('#3a2c3e'),R=eul(12,0,18),seg=7);n=len(m.t);g=[srgb('#ff3a4a'),srgb('#ff7a5a')]
    for i in range(9): a=r.uniform(0,6.28);y=r.uniform(-.38,.38);p=lambda a,y,k=.57:V(k*math.sin(a)*math.sqrt(max(.1,1-(y/.62)**2)),y,k*math.cos(a)*math.sqrt(max(.1,1-(y/.62)**2)));m.tri(p(a,y),p(a+.16,y+.05),p(a+.05,y+.34),g[i%2],'x');m.tri(p(a,y),p(a+.16,y+.05),p(a+.20,y-.26),g[i%2],'x')
    q=static(m);return q,np.arange(len(q[2]))>=n
def pedra(k): q,mk=_pedra();E=np.where(mk,.35+2.4*k,0);C=np.where(mk[:,None],q[1]*(.35+.65*k),q[1]*(1+.5*k));return q[0]*(1+.10*k),C,E
@unico
def _gota():
    m=M();lathe(m,[(-.62,.05),(-.50,.34),(-.18,.52),(.16,.42),(.50,.20),(.95,.015)],'x',srgb(ROSA),seg=9,cols=[srgb('#ff7fb0'),srgb('#ff8fb9'),srgb('#ffa8c9'),srgb('#ffc0d8'),srgb('#ffdcea')]);return static(m)
def gota(k=1.,s=.42): q=_gota();return q[0]*s,q[1],np.full(len(q[2]),.55+1.0*k)
def luz_g(p,k=1.,t=0,r=4.): f=k*(1+.08*math.sin(t*5));return (p[0],p[1],p[2],1.5*f,.62*f,.95*f,r)
@unico
def _vidro(rolha):
    m,l=M(),M();v=srgb('#9fb6bd');lathe(m,[(-.70,.34),(-.58,.42),(-.02,.42),(.22,.19),(.46,.19),(.52,.25)],'x',v,seg=9,cap=(1,0),cols=[v*.7,v*.5,v*.8,v,v*1.2])
    if rolha: lathe(m,[(.44,.17),(.80,.20)],'x',srgb('#a87a4c'),seg=7);lathe(m,[(.28,.23),(.38,.23)],'x',srgb('#c23a2c'),seg=8,cap=(0,0))
    for a in(.4,2.6): box(m,(.43*math.sin(a),-.3,.43*math.cos(a)),(.07,.42,.03),'x',srgb('#eef6f8'),rot('y',math.degrees(a)))
    n=len(m.t);lathe(m,[(-.60,.435),(-.12,.435)],'x',srgb('#7a1f3a'),seg=9,cap=(0,0));q=static(m);return q,np.arange(len(q[2]))>=n
def vidrinho(cheio=0.,k=1.,rolha=None):
    """vidro pequeno, em pe. cheio>0: brilho escuro dentro, com rolha"""
    q,mk=_vidro(bool(cheio>.5) if rolha is None else rolha)
    if cheio<=.02: return q[0][~mk],q[1][~mk],q[2][~mk]
    C=q[1].copy();E=q[2].copy();C[mk]=srgb('#6a1230')*(.45+.75*k)*cheio+C[mk]*(1-cheio);E[mk]=(.10+.70*k)*cheio;return q[0],C,E
# ---- parede de baloezinhos de mensagem (papel velho, nada de tela)
@unico
def _balao(w,h,txt,k):
    m=M();r=np.random.default_rng(k);c=srgb(('#e2cfa6','#d6bf92','#ead9b6')[k%3]);b=.45;P_=[]
    for cx,cy,a0 in((w/2-b,h/2-b,0),(-w/2+b,h/2-b,90),(-w/2+b,-h/2+b,180),(w/2-b,-h/2+b,270)): P_+=[V(cx+b*math.cos(math.radians(a0+30*i)),cy+b*math.sin(math.radians(a0+30*i)),0) for i in range(4)]
    z=V(0,0,.16);n=len(P_);s=1 if k%2 else -1
    for i in range(n): a,q=P_[i],P_[(i+1)%n];m.tri(z,a+z,q+z,c,'x');m.quad(a-z,q-z,q+z,a+z,c*.55,'x')
    m.tri(V(s*w*.18,-h/2+.05,.10),V(s*w*.40,-h/2+.05,.10),V(s*w*.44,-h/2-.62,.10),c*.95,'x');n0=len(m.t)
    if not txt:
        ln=max(1,int((h-.30)/.42))
        for i in range(ln): l=(w-.9)*r.uniform(.45,1.);box(m,(-(w-.9-l)/2,(ln-1)*.21-.42*i,.18),(l,.15,.05),'x',srgb('#6a4a34'))
    L=[static(m)]
    if txt: q=letras(txt,h*.56,.06,'#7a1f1a');f=min(1,(w-.7)/np.ptp(q[0][...,0]));L.append(put(q,(0,-h*.28*f,.20),0,f))
    q=join(*L);return q
def balao(w=3.4,h=1.9,txt='',k=0,ac=1.):
    """ac: 0 apagado no escuro, 1 aceso"""
    q=_balao(w,h,txt,k);return q[0]*(.6+.4*min(1,ac*1.2)),q[1]*(.12+.88*min(1,ac)),q[2]*0+.52*ac
# ---- lugares extras: torii, porta vista de dentro, barraca do vendedor e a casa com a silhueta na janela
@unico
def torii(h=15.):
    """portal vermelho com neve em cima; passa por ele quem anda no eixo z"""
    m=M();v=srgb('#a5362a');p=srgb('#2c2530')
    for s in(-1,1): lathe(m,[(0,.95),(.9,.9)],'x',p,(s*5.6,0,0),seg=9);lathe(m,[(.9,.72),(h,.58)],'x',v,(s*5.6,0,0),rot('z',s*2.2),seg=9)
    box(m,(0,h-2.7,0),(13.6,.85,.75),'x',v);box(m,(0,h-1.2,0),(.9,2.2,.6),'x',p)
    for i in range(10): a,b=-8.6+1.72*i,-8.6+1.72*(i+1);f=lambda x:h+.35+.022*abs(x)**2;P,Q=V(a,f(a),0),V(b,f(b),0);d=Q-P;R=align(V(1.,0,0),d);L=np.linalg.norm(d)+.06;box(m,(P+Q)/2,(L,1.0,1.1),'x',v*1.08,R);box(m,(P+Q)/2+V(0,.72,0),(L,.42,1.5),'x',p*1.2,R);box(m,(P+Q)/2+V(0,1.04,0),(L,.24,1.4),'x',srgb(NEVE_),R)
    return static(m)
@unico
def _parede_porta():
    m,l=M(),M();ma=srgb(MAD);r=np.random.default_rng(4)
    box(m,(0,-.42,7.4),(26,.2,15),'x',ma*.35)
    for i in range(12):
        for k in range(4): box(m,(-11+2*i,-.15,1.4+3.4*k+1.6*(i%2)),(1.92,.3,3.34),'x',ma*r.uniform(.95,1.3))
    for s in(-1,1):
        box(m,(s*8.2,7,-.1),(8.2,14.4,.3),'x',srgb('#51433d'));shoji(m,l,(s*6.3,3.6,.12),3.6,6.6,3,4,0,'#6f83b4')
        for x in(4.15,8.6): lathe(m,[(0,.42),(14.4,.40)],'x',ma*1.15,(s*x,0,.0),seg=8)
        box(m,(s*8.2,3.1,.15),(8.0,.4,.3),'x',ma)
    box(m,(0,12.6,.0),(26,1.6,.7),'x',ma);box(m,(0,.03,-.1),(8.4,.12,.8),'x',ma*1.3);a,b=static(m),static(l);b[2][:]=.42;return join(a,b)
def porta_dentro(ab=1.):
    """a mesma porta vista de dentro: parede no plano z=0, assoalho em z>0, noite e neve em z<0"""
    f=_folha_shoji(3.75,11.,.5);f=(f[0],np.where(f[2][:,None]>0,srgb('#7c90c0'),f[1]),np.where(f[2]>0,.42,0));return join(_parede_porta(),*[put(f,(s*(1.875+ab*3.4),.05,-.10-.16*(s>0)),0) for s in(-1,1)])
def la_fora(o=(0,-1.2,0)):
    """a noite que se ve pela porta: neve, pinheiros e montanha, virados para -z"""
    return put(_la_fora(),o)
@unico
def _la_fora(): return join(chao_neve(),*[put(pinheiro_jp(h,i),(x,-.2,z)) for i,(x,z,h) in enumerate(((-9,-17,12),(8,-20,14),(-15,-28,15),(15,-30,13),(1,-42,14)))],serra(-120,9,4),moon((-13,42,-150),11,2.0))
@unico
def _barraca():
    m=M();ma=srgb(MAD)*1.3;r=np.random.default_rng(9);cs=[srgb(c) for c in('#8f3a2c','#d8c49a')]
    for x in(-5,5):
        for z in(-2.6,1.2): box(m,(x,5.6,z),(.36,11.2,.36),'x',ma)
    for i in range(10): a,b=-5.8+1.16*i,-4.64+1.16*i;m.quad(V(a,11.9,-3.2),V(b,11.9,-3.2),V(b,10.2,2.6),V(a,10.2,2.6),cs[i%2],'x');m.quad(V(a,10.2,2.6),V(b,10.2,2.6),V(b-.08,9.1,2.75),V(a+.08,9.1,2.75),cs[i%2]*.85,'x')
    box(m,(0,3.0,-.6),(10.6,.4,3.2),'x',ma);[box(m,(-4.6+1.84*i,1.4,.9),(1.75,2.8,.2),'x',ma*r.uniform(.75,1.05)) for i in range(6)];box(m,(0,7.6,-2.7),(10,.3,1.),'x',ma)
    cv=[srgb(c) for c in('#7d8a5a','#a8643c','#5f6f8a','#b08a4a','#8a4a4a')]
    for i in range(9): x=-4.4+1.1*i;(lathe(m,[(3.2,.36),(3.6,.52),(4.2,.40),(4.35,.28)],'x',cv[i%5],(x,0,-.5+.5*(i%2)),seg=8) if i%3 else box(m,(x,3.6,-.4),(.85,.8,.85),'x',cv[i%5]));lathe(m,[(7.75,.30),(8.2,.42),(8.7,.24)],'x',cv[(i+2)%5]*.8,(x,0,-2.7),seg=7)
    return static(m)
def barraca(ac=1.,t=0): return join(_barraca(),balanca(lanterna(ac),(-3.9,9.8,3.),t,1,4,.95),balanca(lanterna(ac),(3.9,9.8,3.),t,2,4,.95))
@unico
def caixote_jp(): m=M();c=srgb('#a87846');box(m,(0,.9,0),(2.4,1.8,1.9),'x',c);[box(m,(0,y,0),(2.5,.18,2.0),'x',c*.65) for y in(.3,1.5)];[box(m,(s*.9,.9,0),(.18,1.85,2.02),'x',c*.7) for s in(-1,1)];return static(m)
@unico
def _janela():
    m,l=M(),M();ma=srgb(MAD);box(m,(0,5,-1.2),(21,10.,2.),'x',srgb('#7d7265'));box(m,(0,.4,-1),(22,.8,3.4),'x',srgb('#565a68'));l.quad(V(-5.2,1.5,.02),V(5.2,1.5,.02),V(5.2,9.4,.02),V(-5.2,9.4,.02),srgb('#ffcf8a'),'x',v=.01)
    for i in range(6): x=-5.2+2.08*i;box(m,(x,5.45,.34),(.24 if i in(0,5) else .13,7.9,.12),'x',srgb(MAD2))
    for i in range(5): box(m,(0,1.5+1.975*i,.34),(10.4,.24 if i in(0,4) else .13,.12),'x',srgb(MAD2))
    for x in(-10.2,-5.8,5.8,10.2): box(m,(x,5.2,.05),(.6,10.4,.6),'x',ma)
    box(m,(0,9.9,.05),(21,.7,.6),'x',ma);telhado(m,(0,10.2,-3.),21,9.,5.6,TELHA,2.6,1.9,.6,20,seed=4);a,b=static(m),static(l);b[2][:]=1.0;return join(a,b)
def janela_vulto(q,o=(0,0,0),ac=1.):
    """casa com uma janela grande de papel; q (malha de alguem virado de lado, pes em y=0) vira a silhueta de quem esta la dentro"""
    J_=_janela();J_=(J_[0],J_[1]*(.25+.75*ac),J_[2]*ac);T=q[0].copy();T[...,2]=.10+.012*np.clip(T[...,2],-6,6);return put(join(J_,(T+V(0,1.55,0),np.tile(srgb('#3a1a10'),(len(q[2]),1)),np.full(len(q[2]),.001))),o)
