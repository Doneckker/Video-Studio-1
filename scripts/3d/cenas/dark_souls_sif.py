"""Dark Souls: o lobo que te reconhece (productions/dark-souls-sif)"""
import cv2,pecas
from pecas import *
from sif import *
from sif import _tubo,_solo,_mata,_relva,_espadas
from don import posed,mao,dedos
from duelo import letras,talho,petalas
from gigantes import poeirao,sombrio,brilhinho
from objetos import bate
from povo import corre,agachado,aventureiro,vive,rumo
J_=lambda *a:join(*[q for q in a if q is not None])
GUARD=((-.05,5.25,1.80),(-.12,.80,.55))   # a guarda de sempre, um pouco mais alta e longe do corpo: a mao esquerda nao entra no quadril
S_,ESP=1.7,1.35   # tamanho do Sif adulto e da espada com ele
pe=pes_no_chao
G.update(
 vidro=dict(sun=(.2,.7,.6),sunc=(.30,.28,.36,.6),amb=((.050,.046,.060),(.090,.088,.12)),fog=((.030,.028,.045),.010,(.010,.010,.018),.9),expo=1.30,bloom=.60),
 oolacile=dict(sun=(.50,.66,.46),sunc=(1.28,1.10,.74,.85),amb=((.135,.140,.115),(.235,.245,.235)),fog=((.56,.58,.42),.0068,(.34,.40,.36),.9),expo=1.02,bloom=.45),
 oola_triste=dict(sun=(-.60,.34,-.50),sunc=(1.12,.70,.40,.8),amb=((.090,.078,.080),(.165,.155,.19)),fog=((.44,.28,.19),.0085,(.17,.13,.17),.95),expo=1.15,bloom=.55),
 abismo=dict(sun=(-.2,.8,.5),sunc=(.20,.24,.38,.5),amb=((.030,.032,.048),(.060,.070,.11)),fog=((.016,.020,.038),.016,(.006,.008,.016),.85),expo=1.36,bloom=.62))
def escuro(q,k=.8,cor='#0a0d18'):
    """vira silhueta, guardando o que tem luz propria (os olhos)"""
    a=(q[2]<.2)[:,None];return q[0],np.where(a,q[1]*(1-k)+srgb(cor)*k,q[1]),q[2]
def junto(pose,alvo,yaw=0,s=S_,**k):
    """o lobo com o focinho em cima do ponto alvo (so x e z: as patas ficam no chao)"""
    I_=sif(pose,(0,0,0),yaw,s=s,**k)[1];f=I_['focinho'];return (alvo[0]-f[0],0,alvo[2]-f[2])
def na_altura(pose,y,s=S_):
    """sobe ou desce o corpo ate o focinho chegar na altura y"""
    d=dict(pose);d['y']=max(-4.,min(.5,pose['y']+(y-sif(pose,(0,0,0),0,s=s)[1]['focinho'][1])/s));return d
def circ(c,r,eye,n=28):
    """circulo virado para a camera, para luz suave"""
    f=un(V(*c)-V(*eye));x=un(np.cross(f,V(0,1,0)));y=np.cross(x,f);return np.array([V(*c)+r*(x*math.cos(a)+y*math.sin(a)) for a in np.linspace(0,2*math.pi,n+1)[:-1]])
def vagalumes(t,c=(0,5,-4),n=34,cor='#a9d4ff'): return motes(t,n,c,(30,10,24),17,cor,.05,.35,1.7,.9)
def treme(x,d=.5): return .42*(1-x/d)**2 if 0<=x<d else 0.
MAO_CHAPEU=('R',(-2.15,8.45,.55))
# ================================================================ 1. o gancho, com relogio proprio: a ultima cena termina em gancho(0)
@unico
def _naopassa():
    L=[]
    for tx,w,y in(('NÃO',13.,6.6),('PASSA',17.4,.0)): q=letras(tx,4.8,1.2,'#c9220c',e=.34,cor2='#2a0a08');k=w/np.ptp(q[0][...,0]);q=(q[0]*V(k,k,1),q[1],q[2]);L.append(put(q,(0,y,0)))
    return join(*L)
def cam_gancho(u): z=rampa(u,2.9,5.2);return mix(V(3.0,6.0,35),V(1.6,6.8,28),z),mix(V(.2,8.9,0),V(.2,8.7,0),z)
def gancho(u,t):
    """u: segundos desde o comeco do video. u<0: ele ergue a espada e arma o golpe. Devolve a imagem"""
    w=rampa(u,-.50,.90);gira=lambda a,b:mix(a,b,w);rs=1-rampa(u,-1.5,-.55)
    A=l_guarda(t,y=-.55,vira=gira(-58,8),pesc=(18-6*math.sin(math.pi*w),gira(-30,2),0),cab=(-12,gira(-44,2),1-3*math.sin(math.pi*w)),x=gira(5.0,.3),dentes=1.)
    R_=l_guarda(t,y=-1.0,vira=4,pesc=(24,0,0),cab=(-14,6,-62),dentes=.3,pal=.45,orL=.6,orR=.6,triste=.6)   # apoiado na espada fincada
    A=gmix(A,R_,rs);hh=math.sin(math.pi*rs)**.6 if 0<rs<1 else 0.   # na volta do fim ele levanta o pescoco, e a lamina passa por cima da cabeca do Donecker
    A['pesc']=(A['pesc'][0]-38*hh,*A['pesc'][1:]);A['cab']=(A['cab'][0]+14*hh,A['cab'][1],A['cab'][2]+62*hh)
    kc,lv=rampa(u,.92,1.36),rampa(u,2.35,3.75);B=l_cai(1.,t,vira=12,cab=(-10,4,-17),dentes=.4);tr=rampa(u,2.35,2.7)*(1-.55*rampa(u,3.6,5.))
    p=gmix(gmix(A,B,kc),R_,lv);n=math.sin(u*41)+.6*math.sin(u*29+1);p['inc']+=.55*n*tr;p['y']+=.05*n*tr;p['pesc']=(p['pesc'][0]+.8*n*tr,*p['pesc'][1:]);p['y']-=.55*math.sin(math.pi*rampa(u,2.9,3.35))*(u>2.9)
    lb,I_=sif(p,(0,0,-3),0,t,S_,espada=ESP,olho=.9)
    b=rampa(u,1.55,2.5);ol=rampa(u,2.6,3.2);ch=1-rampa(u,-.72,-.12);yw=mix(mix(28,112,b),172,ch);o=V(-2.9,0,8.6+2.6*(1-rampa(u,-1.9,-.9)));P_=pm(pm(agachado(t,1.,head=(14,-10,0)),agachado(t,.55,head=(-16,8,0)),b),pm(idle(t,head=(-14,0,0)),walk(u*6,.8,head=(-14,0,0)),1-rampa(u,-1.2,-.85)),ch);q=posed(P_,'medo' if u<1.5 else 'surpreso' if u<3.0 else 'triste',tuple(o),yw,t=t,wind=(.9*(1-b)+.3)*(1-.75*ch),hand=(('R',mix(V(*MAO_CHAPEU[1]),V(-1.85,3.65,.30),ch)),('L',mix(V(1.5,5.1,1.9),V(1.85,3.65,.30),ch))),fala=u>.05)
    L=[clareira(),lua_c(),lb,q[:3],vagalumes(t),poeirao((1.,0,5),u-1.28,60,4,.42,1.7,'#6b6a5c',.45)]
    if 0<=u<1.05: L.append(talho((-2.5,11.5,1.5),align(V(0,0,1),un(V(.04,1,.13))),15.5,190,410,u+.10,.95,'#bcd6ff',1.1,1.5))
    k=u-1.78
    if 0<=k and u<4.3: e=1+.9*max(0,1-k/.14)**2;d=rampa(u,3.6,4.25);L.append(put(_naopassa(),(-.3,10.6-24*d,-9.5),0,e))
    eye,at=cam_gancho(u)
    return tela(J_(*L),eye,at,48,'clareira',[FRENTE(5,12,22,1.3,30)],t=t,ext=40,shake=treme(u-1.28,.6)+.5*treme(k,.3))
def s_nao_passa(u,D,t): return gancho(u,t)
# ================================================================ 2. o tumulo
def anel_no(k,t,giro=18): return put(anel_a(.5),ANEL+V(0,.0,0),giro)
LUZ_ANEL=lambda t,k=1.:(ANEL[0],ANEL[1]+.5,ANEL[2]+1.2,.50*k*(1+.25*math.sin(t*2.2)),.85*k,1.35*k,5)
def s_tumulo(u,D,t):
    e=em_('tumulo');b1,b2=e('anel')-.35,e('só')-.12;ce=[clareira(),lua_c(),vagalumes(t),anel_no(1,t)]
    if u<b1:   # ele entra em silencio; atras da pedra ha um morro escuro
        z=u/b1;ph=u*3.6;o=(-1.7,0,6.5-2.9*u);m=escuro(sif(l_deita(t,pal=1.,pesc=(44,0,0),cab=(10,0,0),orL=1.,orR=1.),(-7.4,0,-25),18,t,S_*1.06)[0],.93)
        q=DN(walk(ph,.72,head=(-4,-10*math.sin(u),0)),None,o,180,t=t);return tela(J_(*ce,q,m),(3.6-1.2*z,6.4,28.5-6*z),(-.5,7.9,-6),44,'clareira',[FRENTE(3,10,18,.95,20),LUZ_ANEL(t,.8)],t=t,ext=40)
    if u<b2:   # o anel
        z=sm((u-b1)/(b2-b1));eye=ANEL+V(2.0-1.5*z,1.2-.2*z,6.4-1.9*z);L=[*ce,brilhinho(ANEL+V(.30,.42,.15),max(0,math.sin((u-b1)*2.6-.5)),eye,.75,'#dff0ff')]
        return tela(J_(*L),eye,ANEL+V(0,.35,0),38,'clareira',[LUZ_ANEL(t,1.1),FRENTE(3,6,-6,.55,9)],t=t,ext=24)
    x=u-b2;h=e('aconteceu')-.10;ab=rampa(u,h,h+.45);s=rampa(u,h+.1,D-.5);p=gmix(l_deita(t,pal=1.,pesc=(44,0,0),cab=(10,0,0),orL=1.,orR=1.),l_guarda(t,y=-.2,pal=.16,dentes=0.,orL=.0,orR=.0,pesc=(4,0,0),cab=(8,0,0)),s);p['pal']=mix(1.,.14,ab)
    m=escuro(sif(p,(-7.4,0,-25),18,t,S_*1.06,olho=.35+2.0*ab)[0],mix(.93,.58,s));z=sm(x/(D-b2));o=(3.9,0,-1.5);f='curioso' if u<h+.35 else 'surpreso'
    q=DN(pe(idle(t,spine=(6-10*s,0,0),head=(-4-6*s,-8+26*ab,0),armR=(-34*(1-s)-8,0,-8),foreR=(-46*(1-s)-16,0,0)),o,210),f,o,210,t=t)
    return tela(J_(*ce,q,m),(5.8-.8*z,6.0,22-2.*z),(-1.7,8.4+.5*z,-12),47,'clareira',[FRENTE(6,9,9,.95,15),LUZ_ANEL(t,.8)],t=t,ext=40)
# ================================================================ 3. o cheiro
def caido(t,k=0.,**a):
    """derrubado de costas, apoiado nas maos, olhando para cima. Usar com y=OC[1]: quadril, botas e maos encostam no chao"""
    d={'root':(-62,0,0),'spine':(14,0,0),'head':(20,0,0),'thighL':(-84,0,10),'shinL':(102,0,0),'footL':(44,0,0),'thighR':(-34,0,-9),'shinR':(18,0,0),'footR':(-8,0,0),'armL':(25,0,20),'armR':(25,0,-20),'foreL':(-63,0,0),'foreR':(-63,0,0)};d.update(a);return d
def faro(t): return max(0,math.sin(t*9.5))*(math.sin(t*1.7)>-.45)
OC=V(0,-1.16,1.0)   # os pes dele; a cabeca fica para +z
def s_cheiro(u,D,t):
    e=em_('cheiro');b1,b2,b3=e('chegou')-.10,e('aí')-.10,e('ele',1)-.12;ce=[clareira(),lua_c(),vagalumes(t)];LZ=[FRENTE(5,9,18,1.0,18)]
    if u<b1:   # a pata bate no chao ao lado, e ele cai de susto
        k=rampa(u,.05,.55);p=l_guarda(t,y=-.7,fR=(-1.6,2.6*(1-rampa(u,-.2,.16)),4.4),pesc=(24,0,0),cab=(-10,0,0));lb,_=sif(p,(1.9,0,-13.5),0,t,S_,olho=.8);b=abs(math.sin(math.pi*min(1,max(0,(u-.55)/.30))))*.5*(u>.55)
        q=posed(pm(stance(1),caido(t),k),'surpreso',(0,mix(0,OC[1],k)+1.6*math.sin(math.pi*k)+b,OC[2]-3+3*k),180,t=t,wind=.8,fala=True)
        return tela(J_(*ce,lb,q[:3],poeirao((-1,0,-5),u-.16,40,6,.30,1.3,'#6b6a5c',.22)),(1.3,2.7,-12.6+.5*u),(.15,4.8-1.9*k,0),58,'clareira',[FRENTE(-4,7,-7,1.2,17)],t=t,ext=40,shake=treme(u-.16,.45))
    f=faro(t) if u<b2 else 0.;ca=caido(t,head=(20-3*f,-6,0),hat=(-5*f,0,2*f));W=mats(ca,tuple(OC),180);cara=W['head'][0]@V(0,7.7,1.5)+W['head'][1]
    if u<b2:   # o focinho entra e para a um palmo do rosto
        z=rampa(u,b1,b1+1.3);p=gmix(l_guarda(t,dentes=.9),l_cheira(t,y=-2.0,inc=7,pesc=(46,0,0),cab=(-12-2.5*f,0,0),orL=.05,orR=.05,dentes=0.,boca=.05),z);a=cara+V(.0,.9,-2.3-7.*(1-z));p=na_altura(p,a[1]+2.5*(1-z));lb,I_=sif(p,junto(p,a),0,t,S_,olho=.7)
        q=posed(ca,'medo' if u<e('cheirou') else 'surpreso',tuple(OC),180,t=t,wind=.15+.7*f);w=sm((u-b1)/(b2-b1));L=[*ce,lb,q[:3]]
        if f>.1: L.append(motes(t*3,int(16*f),tuple(I_['focinho']*.5+cara*.5),(1.2,1.0,1.2),5,'#cfe2ff',.035,2.,.9,.2))
        return tela(J_(*L),(18.5-2.0*w,3.2+.5*w,-4.0),(0,3.7,4.2),42,'clareira',[FRENTE(10,8,-3,1.15,16)],t=t,ext=30)
    k=rampa(u,e('mudou')-.55,e('mudou')+.35);p=reconhece(l_cheira(t,y=-2.0,inc=7,pesc=(46,0,0),cab=(-14,0,0),pal=.10,boca=.05),k);p['oy']=-.5;a=cara+V(0,.9,-2.3);p=na_altura(p,a[1])
    lb,I_=sif(p,junto(p,a),0,t,S_,olho=.75);q=posed(ca,'surpreso',tuple(OC),180,t=t,wind=.15)
    if u<b3:   # os olhos dele mudam, e a orelha abaixa
        z=sm((u-b2)/(b3-b2));R=I_['Rc'];eye=I_['olho']+R@V(2.6-1.2*z,2.4,12.0-1.6*z);at=I_['olho']+R@V(.2,-.3,0);return tela(J_(*ce,lb),eye,at,40,'clareira',[(*(eye+V(1,3,0)),.62,.72,.95,17)],t=t,ext=30)
    z=rampa(u,b3,b3+.8);c2=caido(t,head=(14,0,0),spine=(24,0,0));q=posed(c2,'triste',tuple(OC),180,t=t,wind=.2,hand=(('R',mix(V(-1.9,4.6,1.0),V(*mao_em(c2,tuple(OC),180,I_['focinho']+V(-.5,-1.0,.40))),z)),),maos={'R':'aberta'})
    return tela(J_(*ce,lb,q[:3]),(-14.5+1.2*z,3.8,-6.0),(.1,3.6,4.0),42,'clareira',[FRENTE(-8,8,-3,1.15,15)],t=t,ext=34)
# ================================================================ 4. lembra de mim
PG=dict(y=-.3,pesc=(20,10,0),cab=(10,8,-80),dentes=0.)   # a boca no cabo da espada fincada
def s_lembra(u,D,t):
    e=em_('lembra-de-mim');b1,b2,b3=e('pegou')-.55,e('veio')-.15,e('por')-.12;ce=[clareira(),vagalumes(t)]
    if u<b1:   # silhueta contra a lua
        z=sm(u/b1);k=rampa(u,-.3,.35);p=gmix(l_pe(t),l_uiva(t),k);eye=V(-6,2.6,42-2*z);d=un(V(*LUA_O)-eye);al=eye+d*((42-2*z)/-d[2]);f=sif(p,(0,0,0),72,s=S_)[1]['focinho'];lb,_=sif(p,(al[0]-f[0]+.4,0,0),72,t,S_,vento=.9);esp,_=fincada((al[0]+5.2,0,3.0),ESP,4,70,3.0)
        return tela(J_(*ce,lua_c(),escuro(lb,.86),escuro(esp,.7)),eye,(al[0]-3.2,al[1]-3.6,0),48,'clareira',t=t,ext=40)
    pg=l_pe(0,**PG);OL=V(-2.5,0,-5);Ig=sif(pg,tuple(OL),14,0,S_,espada=ESP)[1];plant=put(espadona(),Ig['boca'],s=ESP,R=Ig['Rc']@rot('z',-90))
    if u<b2:   # olha para ele, olha para a espada, e puxa devagar
        h=b1+.62;a=rampa(u,b1,b1+.30);g=rampa(u,b1+.28,h);x=rampa(u,h+.05,b2+.5);p0=reconhece(l_pe(t,pesc=(18,-14,0),cab=(2,-16,0)),1.);p=gmix(gmix(l_pe(t,pesc=(4,0,0)),p0,a),{**pg,'triste':.9,'pal':.3,'orL':.9},g);p=gmix(p,l_guarda(t,y=-.3,pesc=(6,4,0),cab=(-6,4,-34),triste=.9,dentes=0.,orL=.8,orR=.3),x)
        lb,_=sif(p,tuple(OL),14,t,S_,espada=ESP if u>=h else 0.,olho=.7);o=(-2.0,0,9.5);q=posed(pe(idle(t,head=(-14,0,0),spine=(-3,0,0)),o,168),'triste',o,168,t=t,fala=False)
        return tela(J_(*ce,lua_c(),lb,None if u>=h else plant,q[:3]),(3.4-1.0*x,7.4,33-1.5*x),(-.3,8.8,0),46,'clareira',[FRENTE(5,12,18,1.15,24)],t=t,ext=40)
    if u<b3:   # vem para cima
        x=u-b2;d=3.+11.5*x;p=l_passo(d/S_,t,0.,pesc=(20,0,0),cab=(-12,10*math.sin(x*3),0),dentes=1.,pal=.28,orL=.6,orR=.6);lb,_=sif(p,(-1.7,0,-24+d),0,t,S_,espada=ESP,olho=1.);o=(2.2,0,10+1.2*x);q=posed(stance(1.,low=.1,head=(-18,0,0),spine=(14,0,0)),'serio',o,176,t=t,sword=GUARD,wind=.12)
        return tela(J_(*ce,lua_c(),lb,q[:3]),(-3.6,4.6,31+1.0*x),(.5,8.5,0),47,'clareira',[FRENTE(-4,10,15,1.2,22)],t=t,ext=40,shake=.10*abs(math.sin(x*9)))
    x=u-b3;z=sm(x/(D-b3));o=(0,0,6);q=DN(stance(.9,head=(-10+3*z,2+4*math.sin(x*1.3),3*math.sin(x*.9))),'surpreso' if u<e('lembra')-.1 else 'triste',o,-10,t=t,sword=((-.05,5.0+.05*math.sin(t*20)*(1-z),1.85),(-.55,.70,.50)),wind=.5)
    sd=(1-rampa(u,b3+.9,b3+1.7))   # a sombra do lobo passa por cima dele e fica
    f_=FRENTE(4,10,15,1.05*(.45+.55*sd),15);cl=join(_solo_m(),vagalumes(t,(0,6,-6),44));return tela(J_(cl,q),(2.3-1.2*z,7.6,20.6-2.8*z),(.1,7.1,6),40,'clareira',[f_],t=t,ext=30)
@unico
def _solo_m():
    return join(_solo(),_mata(r0=26,r1=44),_relva())
# ================================================================ 5. a lenda: o vitral
FL=-4.2   # o chao, mais baixo que a janela
VX,VY=6.6,20.5   # meia largura e altura do vitral
def _arco(x,y):   # dentro da janela ogival?
    if y<1.6: return False
    if y<12.5: return abs(x)<VX
    return (abs(x)+5.2)**2+(y-12.5)**2<(VX+5.2)**2 and y<VY
@unico
def _vidros():
    """os cacos do fundo: (T,C,regiao,centro). regiao 0: embaixo, do lobo; 1: meio, do cavaleiro; 2: em cima, a nuvem"""
    r=np.random.default_rng(8);nx,ny=11,17;P=np.zeros((ny+1,nx+1,2))
    for j in range(ny+1):
        for i in range(nx+1): P[j,i]=(-VX+2*VX*i/nx+(r.uniform(-.38,.38) if 0<i<nx else 0),1.6+(VY-1.6)*j/ny+(r.uniform(-.36,.36) if 0<j<ny else 0))
    T,C,Rg=[],[],[];pal=(('#1f4f7a','#2b6a8c','#1d3a66','#3a7f86','#274a80'),('#c98a2a','#e0a83c','#b8642a','#d9b45a','#a84a2c'),('#2a1a44','#1b1230','#3a2358','#150e24','#33204e'))
    for j in range(ny):
        for i in range(nx):
            q=[P[j,i],P[j,i+1],P[j+1,i+1],P[j+1,i]]
            for tr in((q[0],q[1],q[2]),(q[0],q[2],q[3])) if (i+j)%2 else ((q[0],q[1],q[3]),(q[1],q[2],q[3])):
                c=sum(tr)/3
                if not all(_arco(*(c+(p-c)*.98)) for p in tr): continue
                g=0 if c[1]<7.4+.6*math.sin(c[0]) else 1 if c[1]<14.6+.9*math.sin(c[0]*1.1+1) else 2;T.append([[*(c+(p-c)*.90),0] for p in tr]);C.append(srgb(pal[g][r.integers(0,5)])*r.uniform(.8,1.2));Rg.append(g)
    return np.array(T),np.array(C),np.array(Rg)
def _chapa(q,z,ganho=1.7,bo=.17):
    """achata um boneco em vidro colorido, com o contorno de chumbo em volta"""
    T=q[0].copy();d=T[...,2];T[...,2]=z+.05*(d-d.min())/max(1e-6,np.ptp(d));g=q[1].mean(1,keepdims=True);C=np.clip((g+(q[1]-g)*1.5)*ganho+.012,0,1.2);B=[]
    for a in range(8): b=q[0].copy();b[...,2]=z-.05;b[...,0]+=bo*math.cos(a*math.pi/4);b[...,1]+=bo*math.sin(a*math.pi/4);B.append(b)
    B=np.concatenate(B);return (T,C),(B,np.tile(srgb('#07070b'),(len(B),1)),np.zeros(len(B)))
@unico
def _figuras(quem='lenda'):
    """as figuras do vitral: o lobo, e o Artorias de espada erguida"""
    lb=sif(l_pe(1.,pesc=(10,-10,0),cab=(2,-34,0),orL=0.,orR=0.,pal=.1),(-2.9,2.0,0),66,1.,.52)[0]
    ar=artorias(idle(1.,spine=(-4,0,0),head=(15,-14,0),thighL=(-10,0,9),shinL=(10,0,0),thighR=(8,0,-9),shinR=(8,0,0),armL=(-10,0,26),foreL=(-30,0,0)),(1.9,2.0,0),-22,1.,1.02,espada=((-1.75,8.5,.5),(.02,1,.0)),vento=1.0,sao=1.,comp=.74)[0]
    return _chapa(lb,.22),_chapa(ar,.34)
@unico
def _parede_v(alt=30):
    """a parede em volta do vitral, o chao e dois bancos"""
    m=M();r=don.rng;c=srgb('#4a4650')
    for j in range(-3,20):
        y=-.1+1.5*j
        for i in range(-8,9):
            x=2.6*i+(1.3 if j%2 else 0)
            if _arco(x,y+.75) and (_arco(x-.9,y+.75) or _arco(x+.9,y+.75)): continue
            box(m,(x,y+.75,-.7),(2.54,1.44,1.3),'x',c*r.uniform(.75,1.1))
    for s in(-1,1):   # moldura de pedra
        Q=[V(s*VX,1.4,.15),V(s*VX,12.5,.15)]+[V(s*((VX+5.2)*math.cos(a)-5.2),12.5+(VX+5.2)*math.sin(a),.15) for a in np.linspace(.12,1.116,8)]
        for a,b in zip(Q,Q[1:]): d=b-a;box(m,(a+b)/2,(.75,np.linalg.norm(d)+.25,1.1),'x',c*1.5,align(V(0,1,0),d))
    box(m,(0,1.1,.3),(2*VX+1.6,.9,1.8),'x',c*1.5)
    for i in range(-6,7):
        for k in range(12): box(m,(3.2*i+(1.6 if k%2 else 0),FL-.15,.9+2.9*k),(3.12,.3,2.82),'x',srgb('#3c3842')*r.uniform(.8,1.15))
    for s in(-1,1): pillar(m,(s*10.5,FL,2.5),30,1.2,'#57525e')
    return static(m)
def vitral(k0,k1,k2,t,raio=0.,racha=-1.,fig=(1,1),nuvem=1.):
    """k0,k1,k2 0..1: quanto cada parte esta acesa (lobo, cavaleiro, nuvem). raio: a luz na ponta da espada. racha: segundos desde que quebrou"""
    T,C,Rg=_vidros();k=V(k0,k1,k2)[Rg];pi=1+.05*np.sin(t*2+np.arange(len(k)));C=C*(.10+.90*k)[:,None];E=.10+1.05*k*pi*np.where(Rg==2,.8,1.)
    if raio>0: d=np.linalg.norm(T.mean(1)[:,:2]-V(.4,15.4),axis=1);b=raio*np.exp(-(d/2.6)**2);C=C*(1-b[:,None])+srgb('#ffe9a8')*b[:,None];E=E+1.3*b
    L=[(T,C,E)]
    for (f,bo),kk,on in zip(_figuras() if any(fig) else ((0,0),)*2,(k0,k1),fig):
        if on: L+=[bo,(f[0],f[1]*(.08+.92*kk),np.full(len(f[0]),.06+.95*kk))]
    q=J_(*L);fu=slab((0,11,-.12),(2*VX+.4,20,.1),'#06060a')
    if racha>=0:   # tudo cai em pedacos, para a frente
        r=np.random.default_rng(4);c=q[0].mean(1);g=np.floor(c[:,0]/1.1)*31+np.floor(c[:,1]/1.1);_,ix=np.unique(g,return_inverse=True);n=ix.max()+1;ce=np.stack([np.bincount(ix,c[:,i])/np.bincount(ix) for i in range(3)],1);v=np.stack([ce[:,0]*.5+r.normal(0,1.2,n),r.uniform(-1,4,n),r.uniform(5,16,n)],1);x=max(0,racha-.22);R=np.stack([eul(*(r.uniform(-260,260,3)*x)) for _ in range(n)]);off=v*x+V(0,-11,0)*x*x+V(0,0,.10)*min(1,racha/.08)*r.random((n,1));T=np.einsum('tij,tvj->tvi',R[ix],q[0]-ce[ix][:,None])*(1-.05*min(1,racha/.08))+ce[ix][:,None]+off[ix][:,None];q=(T,q[1],q[2])
    return J_(q,fu)
@unico
def alaude():
    """o alaude do bardo: caixa na origem, braco para +y, tampo para +z"""
    m=M();c=srgb('#9a5f2e');elipsoide(m,V(0,0,-.12),V(.95,1.25,.62),'x',c*.8,6,12);n=14
    for i in range(n): a,b=2*math.pi*i/n,2*math.pi*(i+1)/n;m.tri(V(0,0,.30),V(.95*math.cos(a),1.25*math.sin(a),.28),V(.95*math.cos(b),1.25*math.sin(b),.28),c*1.35,'x')
    lathe(m,[(0,.30),(.03,.28)],'x',srgb('#2a1810'),V(0,.15,.31),rot('x',90),seg=10);box(m,(0,2.3,.18),(.30,2.6,.22),'x',c*.55);box(m,(0,3.75,-.12),(.42,.75,.20),'x',c*.5,rot('x',-38));[box(m,(x,1.3,.38),(.025,3.6,.02),'x',srgb('#e9dcc0')) for x in(-.10,-.03,.04,.11)];return static(m)
def bardo(t,o=(0,0,0),yaw=0):
    g=math.sin(t*9);P_=vive('jovem',t,3,spine=(2,6*math.sin(t*1.6),0),head=(-6+3*math.sin(t*3.2),10*math.sin(t*.8),6*math.sin(t*1.6)));q,I_=aventureiro('jovem','cacador',P_,'feliz',o,yaw,t,k=3,hand=(('R',(-.45,4.9+.16*g,1.75)),('L',(1.65,6.35,1.35))),maos={'R':'pinca','L':'garra'},voz=.5+.4*math.sin(t*6));R,b=I_['W']['spine']
    a=align(V(0,1,0),un(V(.80,.62,-.10)));p=I_['g'](R@V(-.25,4.75,1.25)+b);Y=rot('y',yaw);return J_(q,put(alaude(),p,R=Y@R@a))
def palmas(t,vel=10.,**k): g=.5+.5*math.cos(t*vel);return dict(hand=(('R',(-.16-.62*g,6.3,2.15)),('L',(.16+.62*g,6.3,2.15))),maos='reta',pulso={'R':((.25,1,.45),(1,0,0)),'L':((-.25,1,.45),(-1,0,0))},**k)
def s_lenda(u,D,t):
    e=em_('lenda');h0,h1,h2=e('sif')-.15,e('artorias')-.45,e('entrou')-.25;k0=.10+.90*rampa(u,.05,h0+.45);k1=rampa(u,h1,h1+.7);k2=.15+.85*rampa(u,h2,h2+.6);ra=rampa(u,e('venceu')-.18,e('venceu')+.2);b=e('um')-.14
    V_=[_parede_v(),vitral(k0,k1,k2*(1-.45*ra),t,ra),motes(t,40,(0,9,7),(16,18,12),6,'#ffd79a',.04,.3,1.4,.5)];LZ=[(-2.2,6,5,.55*k0,1.0*k0,1.5*k0,10),(1.5,10,5,1.7*k1,1.05*k1,.40*k1,12),(0,16,5,2.*ra,1.5*ra,.7*ra,11)]
    if u<b: z=rampa(u,.3,h1+.7);return tela(J_(*V_),(-2.6+3.4*z,6.2+2.2*z,21-1.6*u/b+2.*z),(-1.9+2.2*z,7.2+3.6*z,0),42,'vidro',LZ,t=t,ext=30)
    z=sm((u-b)/(D-b));o1,o2=(-4.5,FL,7.5),(4.4,FL,8.0);q=DN(idle(t,bob=.06*abs(math.sin(t*5)),spine=(-4,0,0),head=(-16,-6,0)),None,o2,-64,t=t,**palmas(t))
    return tela(J_(*V_,q,bardo(t,o1,52)),(.9-.9*z,4.6,36-2.2*z),(0,6.9+.5*z,0),47,'vidro',[*LZ,(0,5,19,1.05,.78,.50,14)],t=t,ext=30)
# ================================================================ 6. o passado
def braco_escuro(ponta,de,t,s=5.2,pose='garra',R=None,lado=-1):
    """o braco gigante do Abismo: a palma fica em ponta e o braco vem de dentro do rasgo (de)"""
    ponta,de=V(*ponta),V(*de);d=un(ponta-de);T,tp=mao(lado,dedos(pose,t,.2));c=T.mean((0,1));B=rot('z',lado*13)@V(0,-1,0);R_=align(B,d) if R is None else R;T=((T-c)*s)@R_.T+ponta;n=len(T);m=M();L=[de+(ponta-de)*k+V(0,1.3*math.sin(math.pi*k)+.12*math.sin(t*3+k*5),0) for k in np.linspace(0,.93,8)]
    _tubo(m,L,[1.9,1.6,1.35,1.25,1.15,1.05,.95,.85],[1.9,1.6,1.35,1.25,1.15,1.05,.95,.85],[V(0,1,.01)]*8,lambda i,a:srgb('#15101c')*(1+.5*((i+int(a*2))%3==0)),9)
    return J_((T,np.tile(srgb('#1a1422'),(n,1))*np.random.default_rng(2).uniform(.7,1.5,(n,1)),np.zeros(n)),static(m),fumaca([tuple(p) for p in L[::2]],t,46,.20,5,.5,'#0a0711',.9))
def rasgo(o,k,t,w=3.4,h=7.5,R=I):
    """rasgo no ar: negro por dentro, com a borda roxa acesa"""
    if k<=.01: return None
    n=18;r=np.random.default_rng(6);j=r.uniform(.62,1.25,n);m=M();l=M();P=[V(math.cos(a)*w*k*j[i]*(1+.05*math.sin(t*5+i)),math.sin(a)*h*(.35+.65*k)*(1.1-.35*(j[i]-.6)),0) for i,a in enumerate(np.linspace(0,2*math.pi,n+1)[:-1])]
    for i in range(n): a,b=P[i],P[(i+1)%n];m.tri(V(0,0,0),a,b,srgb('#030206'),'x');l.quad(a,b,b*1.10+V(0,0,-.05),a*1.10+V(0,0,-.05),srgb('#9a5cff'),'x',v=.2)
    q=static(l);q[2][:]=1.5;return put(join(static(m),q),o,R=R)
@unico
def arena_o():
    """as ruinas de Oolacile: arena redonda, arquibancada, arcos quebrados e mato"""
    m=ground('#6d7044',95,46,9,.20,22);r=don.rng;c=srgb('#9a927c')
    for k,(r0,r1) in enumerate(((0,5),(5.1,11),(11.1,17))):
        n=(8,16,24)[k]
        for i in range(n):
            if r.random()<.12: continue
            a,b=2*math.pi*(i+.03)/n,2*math.pi*(i+.97)/n;P=lambda q,A:V(q*math.sin(A),.03,q*math.cos(A));m.quad(P(r0,a),P(r1,a),P(r1,b),P(r0,b),c*r.uniform(.72,1.0),'x')
    for i in range(30):   # muro em degraus e arcos no alto
        a=math.radians(72+216*(i+.5)/30);o=V(math.sin(a),0,math.cos(a));R=rot('y',math.degrees(a))
        for j,(d,h) in enumerate(((23,2.2),(26,4.2),(29,6.2))): box(m,o*d+V(0,h/2-.1,0),(5.6+.6*j,h,3.0),'x',c*r.uniform(.62,.95),R)
        h=r.uniform(7,15)*(.35 if i%5==3 else 1);box(m,o*33+V(0,h/2+4,0),(1.9,h+4,2.0),'x',c*r.uniform(.7,1.),R,tap=(.9,.9))
        if i%5 not in(2,3): box(m,o*33+rot('y',math.degrees(a))@V(2.8,0,0)+V(0,h*.75+6,0),(5.5,1.6,1.9),'x',c*r.uniform(.7,.95),R)
    for i in range(18): a=r.uniform(1.3,5.);d=r.uniform(36,62);b=r.uniform(5,9);lathe(m,[(0,1.3),(b*2,.8)],'x',srgb('#5a4a36'),(d*math.sin(a),0,d*math.cos(a)),seg=6);[lathe(m,[(-b*.4,b*.4),(0,b),(b*.5,b*.6),(b*.8,.3)],'x',srgb(('#7f8a3f','#94953f','#6a7c3c')[j]),(d*math.sin(a)+r.uniform(-3,3),b*2+r.uniform(-2,3),d*math.cos(a)+r.uniform(-3,3)),seg=7) for j in range(3)]
    for i in range(12): a,d=r.uniform(0,6.28),r.uniform(12,20);rock(m,(d*math.sin(a),0,-abs(d*math.cos(a))),r.uniform(.5,1.3),'#8a8370')
    return static(m)
def relva_o():
    return _relva(260,('#7c8440','#8f9148','#66733a'),9,30,1.1)
def s_passado(u,D,t):
    e=em_('passado');b1,b2,b3,b4,b5=e('centenas')-.10,e('encontrei')-.42,e('braço')-.30,e('atacando')-.16,e('lenda')-.28
    if u<b1:   # a mao sai do rasgo e puxa
        k=rampa(u,-.1,.40);g=rampa(u,.25,.72);x=rampa(u,.86,b1+.1);ro=V(5.2,3.6,1.5);o=V(-2.0,FL,7.)+V(5.2,3.2,-4.6)*x;q=posed(pm(idle(t,head=(-8,24,0)),{**idle(t),'root':(0,0,-34),'armL':(-70,0,70),'armR':(-60,0,-60),'thighL':(-30,0,16),'thighR':(20,0,-14),'spine':(-12,0,0)},max(rampa(u,.45,.8),x)),'surpreso',tuple(o),24,t=t,wind=.9)
        W=q[3];cost=W['spine'][0]@V(.2,5.6,-1.2)+W['spine'][1];p=mix(ro+V(-1,0,1),cost+V(.6,.2,-.6),g);qq=put((q[0]-o,q[1],q[2]),o,s=1-.45*x);L=[_parede_v(),vitral(1,1,1,t,1.),qq,rasgo(ro,k,t,R=rot('y',-24)),braco_escuro(p,ro+V(1.5,0,-2.),t,4.6,('garra','punho',g)) if u>.1 else None]
        return tela(J_(*L),(-1.0,2.6,32-1.5*u),(.7,4.6,0),46,'vidro',[(0,5,19,1.1,.85,.65,16),(ro[0],ro[1],ro[2]+3,.9*k,.5*k,1.7*k,9),(0,11,5,1.0,.8,.5,12)],t=t,ext=30,shake=.10*rampa(u,.7,1.))
    if u<b2:   # o vitral volta no tempo e quebra
        x=u-b1;L_=b2-b1;h=L_*.52;kk=lambda a:1-rampa(x,a,a+.20);ra=x-h;return tela(J_(_parede_v(),vitral(kk(.26),kk(.13),kk(0.),t,kk(0.),ra)),(0,8.8,25-3*x/L_),(0,10,0),47,'vidro',[(0,9,8,.8,.75,.95,15)],t=t,ext=30,shake=treme(ra,.4))
    ce=[arena_o(),relva_o(),motes(t,36,(0,6,0),(34,12,26),9,'#fff0b0',.05,.25,1.3,.8)]
    if u<b3:   # de costas, ele se vira
        h=e('vivo')-.62;g=rampa(u,h,h+.85);yw=mix(196,14,g);A_,Ia=artorias(art_pe(t,head=(4+8*g,10*math.sin(g*3.1),0)),(1.9,0,-4.5),yw,t,1.55,vento=.5+.9*math.sin(math.pi*g));o=(-1.9,0,5.5);q=DN(pe(idle(t,head=(-8,-8,0)),o,164),None,o,164,t=t);z=sm((u-b2)/(b3-b2))
        return tela(J_(*ce,A_,escuridao(Ia,t,.35+.5*g),q),(3.0-.8*z,6.4,29-2.5*z),(.1,7.9,0),44,'oolacile',t=t,ext=44)
    A_,Ia=artorias(art_pe(t,**quebrado(t,1.5)),(0,0,0),12,t,1.55)
    if u<b4:   # o braco pendurado; depois a fumaca toma conta
        h=e('tomado')-.20;z=sm((u-b3)/(h-b3));w=rampa(u,h,h+.7);ma=Ia['maoL'];eye=mix(V(9.0-.8*z,5.8,11.),V(3.6,12.6,17.5-1.5*w),w);at=mix(V(ma[0]-.9,6.9,ma[2]),V(.1,10.0,0),w);return tela(J_(*ce,A_,escuridao(Ia,t,.35+1.4*w)),eye,at,40,clima('oolacile','oola_triste',.55*w),[(4,9,10,.55,.50,.42,13)],t=t,ext=34)
    if u<b5:   # ataca: a espada desce no chao, perto da camera, e nao acerta ninguem
        x=u-b4;L_=b5-b4;a=rampa(x,0,.42);h=.62;d=rampa(x,.50,h);v=rampa(x,1.15,L_);p=pm(art_pe(t),art_pe(t,bob=-.55,spine=(34,-12,0),thighL=(-52,0,8),shinL=(50,0,0),thighR=(26,0,-8),shinR=(18,0,0)),d*(1-.4*v));esp=(tuple(mix(mix(V(-1.5,4.5,1.0),V(-1.6,8.2,-.2),a),V(-.5,4.9,2.3),d)),tuple(mix(mix(V(-.35,-1,.62),V(.1,.75,-.85),a),V(.20,-.50,1.),d)));o=(0,0,-10+8*rampa(x,.15,h)-1.5*v)
        A2,I2=artorias(p,o,4,t,1.55,esp,vento=1.1);q=posed(pm(idle(t),{**stance(1.),'root':(-16,0,0)},rampa(x,.35,.6)),'medo',(-4.6,.0,8.0+2.0*rampa(x,.4,.75)),168,t=t,wind=.9,fala=True);ho=I2['ponta'];L=[*ce,A2,escuridao(I2,t,1.5),q[:3],poeirao((ho[0],0,ho[2]),x-h,40,5,.5,1.5,'#9a927c',.5)]
        return tela(J_(*L),(4.6,5.0,20.5),(-.3,7.0,0),47,clima('oolacile','oola_triste',.6),[(5,10,9,1.05,.92,.78,17)],t=t,ext=44,shake=treme(x-h,.5))
    x=u-b5;z=sm(x/(D-b5));A3,I3=artorias(art_pe(t,spine=(24+4*z,-6,0),head=(14+10*z,0,0),**quebrado(t,.7)),(2.6,0,-5),-16,t,1.55,((-1.4,4.3,1.1),(-.25,-1,.50)),vento=.35);o=(-1.9,0,4.5);q=DN(pe(idle(t,head=(4+6*z,16,0),spine=(3,0,0)),o,30),None,o,30,t=t)
    return tela(J_(*ce,A3,escuridao(I3,t,1.3),q),(-.4+.5*z,6.0,22.5-1.6*z),(.2,7.9,0),43,clima('oolacile','oola_triste',.6+.4*z),[(-4,8,14,.75,.66,.55,13)],t=t,ext=44)
# ================================================================ 7. eu venci
def manto_na(c,t,s=1.5,vento=.6):
    """a capa azul dele presa no cabo da espada fincada, balancando. c: ponto da guarda"""
    m=M();az=[srgb(x) for x in AZ];nx,ny=7,8;zz=(0.,.5,.15,.7,.25,.55,.1,.45);F=lambda i,l:V(*c)+V((i/nx-.5)*(.55+.36*l)*s-.12*l*s+vento*.55*(l/ny)**1.3*math.sin(t*2.1+l*.7+i*.4)+vento*1.5*(l/ny)**1.2,max(-c[1]+.10,(.30*math.sin(math.pi*i/nx)*(l<2)-.66*l-(zz[i] if l==ny else 0))*s+vento*.5*(l/ny)*abs(math.sin(t*1.5+i*.3))),.42+.22*math.sin(i*1.9+t*1.2)*(l/ny)+.04*l)
    for i in range(nx):
        for l in range(ny):
            if l>=5 and (i*5+l*3)%7 in(0,3): continue
            a,b,c_,d=F(i,l),F(i+1,l),F(i+1,l+1),F(i,l+1);co=az[1]*(1.15-.05*l+.12*(i%2));m.quad(a,b,c_,d,co,'x',v=.05);m.quad(b+V(0,0,-.05),a+V(0,0,-.05),d+V(0,0,-.05),c_+V(0,0,-.05),co*.5,'x',v=.03)
    return static(m)
def s_venci(u,D,t):
    e=em_('venci');b1,b2=e('eu')-.14,e('foi')-.20;ce=[arena_o(),relva_o()]
    if u<b2:   # as espadas travadas, um empurrando o outro
        g=rampa(u,b1,b1+.35);f=math.sin(u*2.6)*.35+.7*g;n=.05*math.sin(t*37);X=V(f+n,8.0,0);oa,od=V(-6.2+f*.8,0,-.2),V(4.1+f,0,.5)
        pa=art_pe(t,bob=-.35,spine=(20,-6,0),head=(0,8,0),thighL=(-30,0,8),shinL=(30,0,0),thighR=(22,0,-8),shinR=(16,0,0),**quebrado(t,1.3));Ra=rot('y',88);hp=V(-.8,5.7,2.0);Wa=mats(pa)['spine'];hw=Ra@(Wa[0]@hp+Wa[1])*1.55+oa;da=Wa[0].T@(Ra.T@un(X+V(0,.3,-.25)-hw));A_,Ia=artorias(pa,tuple(oa),88,t,1.55,(tuple(hp),tuple(da)),vento=.9)
        pd=stance(1.,low=.05,head=(-14,14,0));Wd=mats(pd,tuple(od),-94)['spine'];hd=V(0,5.1,1.9);dd=Wd[0].T@un(X+V(0,0,.25)-(Wd[0]@hd+Wd[1]));q=posed(pd,'bravo' if u<b1 else 'determinado',tuple(od),-94,t=t,sword=(tuple(hd),tuple(dd)),wind=.9)
        p=(u*1.9)%1;L=[*ce,A_,escuridao(Ia,t,1.3),q[:3],burst(tuple(X),p*.55,34,'#ffc468',int(u*1.9)+3,10,.12,.5),motes(t*2,18,tuple(X),(1.4,1.8,1.2),4,'#ffd98a',.05,2.5,2.6,.4)];w=u/b2;an=math.radians(-34+16*w);d=29.5-1.5*rampa(u,b1,b1+.5)
        return tela(J_(*L),(X[0]-.8+d*math.sin(an),6.2,d*math.cos(an)),(X[0]*.9-1.1,7.6,0),45,'oola_triste',[(X[0],8.4,2,1.0,.62,.25,6),(-5,9,15,.72,.62,.55,17)],t=t,ext=40,shake=.05+.16*max(0,1-p*4))
    x=u-b2;z=sm(x/(D-b2));es,c=fincada((1.5,0,-1.5),1.34,-5,24,3.6);g=es[0].reshape(-1,3);R=rot('y',24)@rot('x',180)@rot('z',-5);gu=c+R@V(0,1.5*1.34,0);o=(-2.7,0,3.4);q=DN(pe_joelho(t,head=(22+4*z,0,0),spine=(16,0,0)),None,o,128,t=t,wind=.35,fala=True)
    return tela(J_(*ce,es,manto_na(gu,t,1.45),q,motes(t,40,(0,7,0),(22,12,16),9,'#ffd9a0',.05,.3,1.5,.7)),(-1.2+1.0*z,6.0,20.5+1.5*z),(-.2,6.7+.3*z,0),42,'oola_triste',[(-5,8,13,.85,.70,.55,14)],t=t,ext=40)
def pe_joelho(t,**k):
    """de joelhos, maos caidas, sentado nos calcanhares"""
    d={'bob':-2.55,'thighL':(-10,0,6),'shinL':(100,0,0),'footL':(28,0,0),'thighR':(-10,0,-6),'shinR':(100,0,0),'footR':(28,0,0),'spine':(14+1.*math.sin(t*1.8),0,0),'head':(20,0,0),'armL':(-10,0,7),'armR':(-10,0,-7),'foreL':(-20,0,0),'foreR':(-20,0,0)};d.update(k);return d
# ================================================================ 8. a parede falsa e o filhote
@unico
def gruta_a():
    """a caverna do Abismo: chao liso, paredes de pedra em volta, aberta para +z"""
    m=M();r=don.rng;c=srgb('#3c4152');box(m,(0,-.36,1.5),(74,.4,56),'x',c*.50)   # o fundo das frestas do piso
    for i in range(-11,12):
        for k in range(-8,10): box(m,(3.3*i+r.uniform(-.2,.2),-.25,3.1*k+r.uniform(-.2,.2)),(3.25,.5,3.05),'x',c*r.uniform(.70,.95),rot('y',r.uniform(-3,3)))
    for i in range(54):
        a=math.radians(78+204*i/53);d=r.uniform(21,26);rock(m,(d*math.sin(a),r.uniform(0,3),d*math.cos(a)*.85),r.uniform(3.5,6.),'#3a4052');rock(m,(d*1.05*math.sin(a),r.uniform(7,18),d*.9*math.cos(a)),r.uniform(4,7),'#2c3142')
    for i in range(26): a=r.uniform(1.4,4.9);d=r.uniform(12,21);h=r.uniform(1.2,4.5);lathe(m,[(0,h*.34),(h*.5,h*.16),(h,.03)],'x',c*r.uniform(.8,1.3),(d*math.sin(a),0,d*math.cos(a)*.8),seg=6)
    return static(m)
def sombra_h(o,t,i=0,h=10.5,eye=(0,6,20),k=1.,baixa=0.):
    """as sombras do Abismo: vulto comprido, negro, de contorno e olhos brancos. baixa 0..1: afunda no chao"""
    if k<=.02: return None
    r=np.random.default_rng(i+40);v=r.uniform(.8,1.2);b=.35*math.sin(t*1.1*v+i*2);o=V(*o)+V(.25*math.sin(t*.8*v+i),0,0);H_=h*(1-.97*baixa);f=V(*eye)-o;f[1]=0;f=un(f);x=V(f[2],0,-f[0]);L=[]
    ys=V(0,.10,.30,.52,.66,.74,.80,.90,.97,1.);ws=V(1.55,1.25,1.05,1.15,1.20,.55,.74,.86,.62,.08)*k*h/10.5
    for cr,rec,co,e in((.0,0.,'#050509',0.),(.17,-.55,'#dfe8ff',.85)):
        m=M();n=10;C_=[o+V(0,y*H_+(cr if y>.5 else 0),0)+x*(b*y*y*1.6)+f*rec for y in ys];A=[[c+x*(w+cr)*math.cos(2*math.pi*q/n)+f*(w+cr)*.7*math.sin(2*math.pi*q/n) for q in range(n)] for c,w in zip(C_,ws)]
        for j in range(len(ys)-1):
            for q in range(n): m.quad(A[j][q],A[j][(q+1)%n],A[j+1][(q+1)%n],A[j+1][q],srgb(co),'x',e,v=.0)
        L.append(static(m))
    m=M();c=o+V(0,.90*H_,0)+x*(b*.81*1.6)+f*(.86*.72*k*h/10.5+.10);ab=1-max(0,1-abs((t*v+i)%3.3-.4)/.10)
    for s in(-1,1):
        for q in range(10): a1,a2=2*math.pi*q/10,2*math.pi*(q+1)/10;P=lambda a:c+x*(s*.33+.17*math.cos(a))*k+V(0,.24*ab*k*math.sin(a),0);m.tri(c+x*s*.33*k,P(a1),P(a2),srgb('#f4f8ff'),'x',1.7)
    return J_(*L,static(m))
RD=5.2   # raio da redoma
def redoma(o,t,k=1.,r=RD,livre=None):
    """os fios de luz da redoma; a luz suave vem de halo_r"""
    if k<.02: return None
    m=M();o=V(*o);c=srgb('#8fd4ff');fr=lambda p:livre is not None and un(p-o)@un(V(*livre)-o-V(0,1,0))>.42   # sem fio passando na frente do rosto
    for i in range(7):
        a=math.pi*i/7+t*.12;P=[o+V(r*math.cos(b)*math.cos(a),r*math.sin(b),r*math.cos(b)*math.sin(a)) for b in np.linspace(0,math.pi,15)]
        for p,q in zip(P,P[1:]):
            if fr((p+q)/2): continue
            d=q-p;box(m,(p+q)/2,(.035,np.linalg.norm(d),.035),'x',c,align(V(0,1,0),d))
    for y in(.25,.8,1.2):
        P=[o+V(r*math.cos(y)*math.cos(b),r*math.sin(y),r*math.cos(y)*math.sin(b)) for b in np.linspace(0,2*math.pi,25)]
        for p,q in zip(P,P[1:]):
            if fr((p+q)/2): continue
            d=q-p;box(m,(p+q)/2,(.03,np.linalg.norm(d),.03),'x',c,align(V(0,1,0),d))
    q=static(m);q[2][:]=(.55+.15*math.sin(t*2))*k;return J_((q[0],q[1]*k,q[2]),motes(t,30,(o[0],o[1]+r*.45,o[2]),(r*1.5,r*.9,r*1.5),12,'#c9ecff',.04,.7,2.2,.3))
def halo_r(o,eye,k=1.,r=RD): c=V(*o)+V(0,r*.34,0);return [(circ(c,r*.98,eye),(.30,.60,1.),.13*k,9),(circ(c,r*.6,eye),(.50,.78,1.),.12*k,42)]
ESC_=V(0,-.55,-2.3)   # o escudo fincado atras do filhote
def s_filhote(u,D,t):
    e=em_('filhote');b1,b2=e('atrás')-.16,e('filhote')-.55;OR=V(0,0,-6)
    if u<b1:   # a mao atravessa, e a parede se desfaz
        h=e('parede',1)-.42;g=rampa(u,h-.45,h+.1);a=rampa(u,h+.10,b1+.10);d=5.2*rampa(u,-.5,1.75);am=1-rampa(u,1.1,1.7);o=(-6.95+d,0,2.2);yw=98;pa=pm(pe(idle(t,spine=(5+5*g,0,0),head=(-4,-10+8*g,0)),o,yw),walk(d*1.15,.75,head=(-2,14*math.sin(u*3),0)),am);q=DN(pa,None,o,yw,t=t,hand=(('R',mix(V(-1.85,3.65,.30),V(-1.0,6.2,mix(1.55,2.75,g)),rampa(u,1.0,1.6))),),maos={'R':'reta'},pulso={'R':((0,1,.25),(0,0,1),rampa(u,1.0,1.6))} if u>1. else None)
        z=sm(u/b1);L=[gruta_a(),q,some(parede_f(),a,t,'#9fd8ff',3),redoma(OR+V(14,0,-6),t,.5*a)];return tela(J_(*L),(-11.0+1.7*z,6.0,24-2.0*z),(-1.0+1.6*z,6.4,1.0),43,'abismo',[(-3,9,13,1.15,1.05,.95,16),(5,6,0,.5*a,1.3*a,2.2*a,11)],t=t,ext=34)
    ab=rampa(u,e('dentro')-.45,b2+.2);SO=[(-7.6,-3.0),(-4.6,.6),(-1.6,2.0),(1.9,2.1),(4.9,.5),(7.6,-3.2),(-5.4,-10.5),(5.6,-10.8),(0,-13)]
    if u<b2:   # as sombras em volta da luz; elas se afastam
        z=sm((u-b1)/(b2-b1));eye=V(1.5-1.5*z,6.8-1.4*z,25-6*z);L=[gruta_a(),redoma(OR,t),put(escudo_a(1.),OR+ESC_,-8),filhote(l_guarda(t,pal=.2,dentes=.6),tuple(OR+V(.2,0,1.2)),8,t)[0]]+[sombra_h((x+(5.5*ab*np.sign(x) if z_>-5 else 0),0,OR[2]+6+z_-2.5*ab),t,i,10.2+.5*(i%3),eye) for i,(x,z_) in enumerate(SO)]
        return tela(J_(*L),eye,(0,5.6-1.0*z,-6),45,'abismo',[luz_esc((0,4,-4.5),t,1.25,13),(0,9,14,.16,.20,.34,16)],t=t,ext=34,luz=halo_r(OR,eye))
    x=u-b2;z=sm(x/(D-b2));tr=.05*math.sin(t*33);eye=OR+V(3.0-.9*z,2.6,12.0-1.6*z);f,_=filhote(l_guarda(t,y=-1.5+tr,pesc=(10,0,0),cab=(-20,8+4*math.sin(t*2),6),dentes=1.,boca=.28+.08*math.sin(t*13),pal=.10,orL=.75,orR=.75,rabo=(-34,0)),tuple(OR+V(0,0,1.0)),16,t,.34,olho=.8)
    L=[gruta_a(),redoma(OR,t,livre=eye),put(escudo_a(1.),OR+ESC_+V(-1.4,0,-1),4),f]+[sombra_h((sx,0,OR[2]+sz),t,i,10.5,eye) for i,(sx,sz) in enumerate(((-8.5,-5),(8.8,-5.5)))]
    return tela(J_(*L),eye,OR+V(.2,1.75,.6),38,'abismo',[luz_esc(OR+V(-1.5,3.4,4.2),t,.85,9)],t=t,ext=26,luz=halo_r(OR,eye,.7))
@unico
def parede_f():
    """a parede que nao e parede: blocos de pedra em x=1.2, de frente para -x"""
    m=M();r=don.rng;c=srgb('#565c70')
    for j in range(9):
        for k in range(8): box(m,(2.0,1.0+2.0*j,-9.5+2.7*k+(1.35 if j%2 else 0)),(1.5,1.94,2.64),'x',c*r.uniform(.72,1.08))
    return static(m)
# ================================================================ 9. o escudo
def no_peito(pose,o,yaw,s,p):
    """ponto do mundo no espaco do peito de quem esta em o, na escala s"""
    Rb,bb=mats(pose)['spine'];return tuple(Rb.T@((rot('y',yaw).T@(V(*p)-V(*o)))/s-bb))
def mao_em(pose,o,yaw,p): Rb,bb=mats(pose,tuple(o),yaw)['spine'];return tuple(Rb.T@(V(*p)-bb))
def fundo_ab(t): return J_(gruta_a(),motes(t,26,(0,6,-3),(24,12,20),8,'#8fc4ff',.04,.3,1.3,.6))
def s_escudo(u,D,t):
    e=em_('escudo');b1,b2,b3=e('na')-.16,e('largou')-.22,e('deixou')-.28;OR=V(0,0,-6)
    if u<b1:   # a camera desce da luz ate a base: e um escudo
        z=sm(u/(b1-.5));f,_=filhote(l_senta(t,pesc=(-8*z,16,0),cab=(-4,-20,0),orL=.1,orR=.1,pal=.1),tuple(OR+V(2.5,0,.8)),-46,t,.38,olho=.6);eye=OR+mix(V(1.4,10.2,8.5),V(.7,4.0,17.5),z);at=OR+mix(V(0,7.2,-2.2),V(.2,4.0,-1.6),z)
        return tela(J_(fundo_ab(t),redoma(OR,t,1-.5*z,livre=eye),put(escudo_a(1.),OR+ESC_,-4),f),eye,at,42,'abismo',[luz_esc(OR+V(0,4.2,1.8),t,1.15,12)],t=t,ext=26,luz=halo_r(OR,eye,.7))
    Ys=1.45
    if u<b2:   # a lembranca: ele finca o escudo na frente do filhote
        x=u-b1;q=rampa(x,.18,.55)**2;Es=V(.4,-.55+2.3*(1-q),.9);Ao,yw=(-3.0,0,-1.5),60;p=art_pe(t,spine=(20+8*q,-6,0),head=(18,0,0),bob=-.3,**quebrado(t,1.3));A_,_=artorias(p,Ao,yw,t,Ys,None,maoR=no_peito(p,Ao,yw,Ys,Es+V(-.9,7.2,-.35)),vento=.5)
        f,_=filhote(l_senta(t,pesc=(-10,0,0),cab=(-10,0,0),pal=.05,orL=.2,orR=.2),(3.1,0,1.3),-62,t,.36,olho=.6);es,_=fincada((-5.0,0,-4.5),1.25,-7,30,3.2);k=rampa(x,.5,.95);z=sm(x/(b2-b1))
        return tela(J_(fundo_ab(t),A_,put(escudo_a(k),Es,10),f,es,poeirao((.4,0,1.2),x-.55,24,3,.32,1.2,'#5d6a86',.4)),(1.6-.8*z,5.6,22-1.5*z),(-.2,5.9,0),46,'abismo',[luz_esc((1.5,4.5,4),t,.25+1.1*k,12),(-4,9,13,.50,.52,.60,15)],t=t,ext=26,shake=treme(x-.55,.35))
    So=V(3.0,-.55,-2.4)
    if u<b3:   # a mao dele na cabeca do filhote
        x=u-b2;z=sm(x/(b3-b2));g=math.sin(x*4.2);f,If=filhote(reconhece(l_senta(t,pesc=(4+3*g,0,0),cab=(-6+4*g,0,2*g),pal=.25,rabo=(-20,26+22*math.sin(t*11))),rampa(x,.35,.8)),(1.9,0,.9),-34,t,.42,olho=.5)
        Ao,yw=(-2.1,0,-.9),62;p=pe_joelho(t,spine=(30,0,0),head=(20,0,0),**quebrado(t,.5));A_,_=artorias(p,Ao,yw,t,Ys,None,maoR=no_peito(p,Ao,yw,Ys,If['testa']+V(-.25+.30*g,.55,-.1+.15*g)),vento=.35)
        return tela(J_(fundo_ab(t),A_,put(escudo_a(1.),So,-14),f),(2.6-.9*z,5.0,18.5-1.6*z),(.0,4.7,0),42,'abismo',[luz_esc((3.2,4.5,3.),t,1.1,11),(-4,8,11,.42,.44,.55,13)],t=t,ext=24)
    x=u-b3;z=sm(x/(D-b3));d=3.6*x;Ao=(-1.3-.15*d,0,-3.5-d);A_,Ia=artorias(art_passo(d*.52+.6,t),Ao,182,t,Ys,vento=.5)   # ele vai embora sem nada na frente do corpo
    f,_=filhote(l_senta(t,pesc=(-4,20,0),cab=(-4,6,0),orL=.1,orR=.1),(1.6,0,3.0),196,t,.40)
    return tela(J_(fundo_ab(t),escuro(A_,.55*z),escuridao(Ia,t,.25+.5*z),put(escudo_a(1.),(3.1,-.55,.2),-22),f),(1.1-.5*z,4.8,17.5+.8*z),(-.2,5.1,-6),44,'abismo',[luz_esc((2.6,4.5,4.5),t,1.15,12)],t=t,ext=30)
# ================================================================ 10. do meu lado
@unico
def _manus():
    """o monstro do fundo: massa de pelo escuro, chifres de galho. Base na origem, frente +z, uns 30 de altura"""
    m=M();r=don.rng;c=srgb('#2a2230');h=srgb('#5c5048');elipsoide(m,V(0,8,-2),V(11.5,11.5,8.5),'x',c*.7,8,14);elipsoide(m,V(0,17.5,4.5),V(5.2,5.0,5.0),'x',c*.8,7,12)
    for i in range(300):
        a,b=r.uniform(-1.9,1.9),r.uniform(-.25,1.35);cb=i%4==0;ce,ra=(V(0,17.5,4.5),V(5.1,4.9,4.9)) if cb else (V(0,8,-2),V(11.4,11.3,8.4));n_=V(math.sin(a)*math.cos(b),math.sin(b),math.cos(a)*math.cos(b))
        if cb and abs(a)<.75 and b<.75: continue
        q=ce+ra*n_*.96;spike(m,q,q+n_*r.uniform(1.,2.2)+V(0,-r.uniform(2.5,5.5),0),r.uniform(.7,1.3),'x',c*r.uniform(.8,1.9),4,.6)
    for s in(-1,1):
        P=[V(s*2.4,21.,4.5),V(s*5.2,24.2,4.0),V(s*8.6,26.0,4.4),V(s*10.6,30.,5.2),V(s*10.2,34,6.0)];_tubo(m,P,[.95,.8,.62,.42,.05],[.95,.8,.62,.42,.05],[V(0,0,1)]*5,lambda i,a:h*(1-.08*i),7)
        for a,b in((1,V(s*4.6,29.5,5)),(2,V(s*11.8,25.,6.2)),(2,V(s*7.4,31.,5)),(3,V(s*13.6,32.2,6)),(0,V(s*1.6,26.5,6.2))): spike(m,P[a],b,.52,'x',h*1.1,6,.9)
    for i in range(7): x=-2.4+.8*i;spike(m,V(x,15.0-.25*abs(x),9.0-.2*x*x*.4),V(x*.95,13.4+.3*(i%2),9.3-.2*x*x*.4),.30,'x',srgb('#b9a98e'),4,.8)
    return static(m)
def manus(o,t,k=1.,yaw=0):
    """k 0..1: os olhos vermelhos abrem, um par de cada vez"""
    L=M();i=0
    for x,y,z,r in((1.5,18.6,9.2,.72),(3.0,17.3,8.3,.50),(2.9,20.2,7.9,.46),(1.1,20.9,8.6,.38),(4.2,19.0,6.8,.36)):
        q=rampa(k,i*.14,i*.14+.3);i+=1
        for s in(-1,1): [L.tri(V(s*x,y,z+.1),V(s*x+r*math.cos(a),y+r*q*.8*math.sin(a),z),V(s*x+r*math.cos(a+.70),y+r*q*.8*math.sin(a+.70),z),srgb('#ff3a22'),'x') for a in np.arange(0,6.28,.698)]
    b=static(L);b[2][:]=2.1;g=.25*math.sin(t*1.6);return put(J_(_manus(),b),V(*o)+V(0,g,0),yaw)
G['abismo_m']=dict(G['abismo'],fog=((.030,.030,.055),.0055,(.008,.009,.022),.85),expo=1.5)
def s_juntos(u,D,t):
    e=em_('juntos');b1,b2,b3=e('pequeno')-.22,e('quando')-.10,e('adivinha')-.10
    if u<b1:   # a espada varre as sombras
        a=rampa(u,.20,.62);an=mix(-118,100,a);eye=V(1.6,6.6,27);o=(0,0,2.5);yw=mix(-34,30,a);q=DN(pe(stance(1.,spine=(10,mix(-26,24,a),0)),o,yw),None,o,yw,t=t,sword=((mix(-1.0,.9,a),4.9,1.75),(math.sin(math.radians(an)),.10,math.cos(math.radians(an)))),wind=.9);L=[fundo_ab(t),q]
        for i,(x,z_) in enumerate(((-4.9,3.4),(-5.6,-2.2),(-2.3,-4.6),(2.4,-4.4),(5.5,-2.0),(4.9,3.6))):
            h=.34+.05*i;k=rampa(u,h,h+.30);L+=[sombra_h((x*(1+.10*k),0,z_),t,i,9.6+.5*(i%3),eye,1-k,.9*k),burst((x,5.5,z_),(u-h)*.9,22,'#dfe8ff',i+3,7,.13,.5) if 0<u-h<.75 else None]
        return tela(J_(*L,talho((0,5.2,2.5),rot('x',90),7.2,165,15,u-.30,.42,'#cfe6ff',1.0,1.5)),eye,(0,5.9,0),46,'abismo',[(0,9,13,.95,.92,1.0,16),luz_esc((0,4,-8),t,.8,12)],t=t,ext=26,shake=treme(u-.42,.3))
    if u<b2:   # ele cheira a mao, abaixa a orelha e some num salto
        x=u-b1;ps=agachado(t,1.,head=(14,0,0));o=(2.5,0,-.4);Tm=V(-.15,3.0,.9);q=posed(ps,'feliz',o,-76,t=t,hand=(('L',mao_em(ps,o,-76,Tm)),),maos={'L':'aberta'});s_=.42;k=rampa(x,.16,.40);p=reconhece(l_cheira(t,y=-.6,pesc=(20,0,0),cab=(-12,0,0),rabo=(0,24*math.sin(t*13))),k);po=V(*junto(p,Tm+V(-.55,0,0),80,s_,filhote=1.));Tm=V(Tm[0],sif(p,tuple(po),80,t,s_,1.)[1]['focinho'][1]-.25,Tm[2]);q=posed(ps,'feliz',o,-76,t=t,hand=(('L',mao_em(ps,o,-76,Tm)),),maos={'L':'aberta'});j=rampa(x,.56,1.16);yp=80
        if j>0: p=gmix(p,l_pe(t,inc=-14,fL=(1.3,1.2,5.2),fR=(-1.3,1.6,5.0),tL=(1.3,-.2,-5.2),tR=(-1.3,-.2,-5.),pesc=(4,0,0),orL=.7,orR=.7),min(1,j*3));po=po+V(-6.5*j,6.2*math.sin(math.pi*min(1,j*.85)),7.5*j);yp=80-140*min(1,j*1.6)
        f,_=filhote(p,tuple(po),yp,t,s_,olho=.6);return tela(J_(fundo_ab(t),q[:3],f),(-1.1,4.6,20),(-.7,4.1,0),43,'abismo',[luz_esc((-2,5,6),t,1.0,13),(4,8,10,.6,.56,.5,13)],t=t,ext=26)
    if u<b3:   # o monstro do fundo abre os olhos
        x=u-b2;z=sm(x/(b3-b2));k=rampa(u,e('monstro')-.55,e('monstro')+.25);o=(3.4,0,1.5);q=DN(pe(stance(.9,head=(-22,16,0),spine=(14,0,0)),o,196),None,o,196,t=t,sword=GUARD,wind=.12);mo=(-2.2,-7+6*k,-21);pa=V(-6.2,1.9,-5.5+1.5*z)
        return tela(J_(gruta_m(),manus(mo,t,k),braco_escuro(pa,(-12,14,-20),t,6.6,'garra'),q,fumaca([(-8,2,-20),(0,2,-22),(8,2,-20)],t,60,.5,4,.8,'#0c0813',5.)),(1.6-.5*z,3.4,28-1.5*z),(-.6,9.8+1.4*z,-8),54,'abismo_m',[(-2,19,-6,2.4*k+.2,.55*k+.2,.42*k+.3,24),(7,9,13,.72,.74,.95,15),(-12,14,-4,.45,.50,.95,24)],t=t,ext=36,shake=.10*k)
    x=u-b3;h=e('voltou')-.36;j=rampa(u,h,h+.46);z=sm(x/(D-b3));ol=rampa(u,h+.25,h+.5)*(1-rampa(u,D-.75,D-.35));o=(1.75,0,0);q=DN(pe(stance(1.,head=(-6,10-46*ol,0)),o,-8),None,o,-8,t=t,sword=GUARD,wind=.7)
    v=min(1,(D-u)/.001);p=gmix(l_pe(t,inc=10,fL=(1.3,-.6,5.0),fR=(-1.3,-.3,5.2),tL=(1.3,.6,-5.0),tR=(-1.3,.9,-5.0)),l_guarda(t,cab=(-20,10*ol,0)),rampa(u,h+.30,h+.56));po=mix(V(-7.5,0,-9),V(-2.3,0,1.0),j);po[1]=5.0*math.sin(math.pi*j)
    f,_=filhote(p,tuple(po),14,t,.50,olho=.8);rb=.82+.18*math.sin(t*3)
    return tela(J_(fundo_ab(t),q,f if u>h else None,poeirao((-2.3,0,1.4),u-h-.44,18,5,.28,1.,'#5d6a86',.35)),(-.2,3.7,20.5-1.8*z),(-.15,3.6,0),44,'abismo',[(1,8,13,1.15*rb,.50*rb,.40*rb,16),(-6,7,7,.35,.55,.9,11)],t=t,ext=26,shake=treme(u-h-.44,.25))
@unico
def gruta_m():
    """o fundo do abismo: chao liso e escuro, sem paredes"""
    m=M();r=don.rng;c=srgb('#2c3040')
    for i in range(-12,13):
        for k in range(-13,11): box(m,(3.3*i+r.uniform(-.2,.2),-.25,3.1*k+r.uniform(-.2,.2)),(3.25,.5,3.05),'x',c*r.uniform(.70,1.),rot('y',r.uniform(-3,3)))
    return static(m)
# ================================================================ 11. quem levou a fama
def por_y(q,y0,y1): c=q[0].mean(1)[:,1];i=(c>=y0)&(c<y1);return q[0][i],q[1][i],q[2][i]
@unico
def _fig_nos():
    """o Donecker e o filhote, orgulhosos, em vidro"""
    d=posed(idle(1.,spine=(-6,0,0),head=(-8,-6,0)),'confiante',(0,0,0),10,t=1.,fala=False,hand=(('R',(-1.55,4.15,.75)),('L',(1.55,4.15,.75))),maos='punho')[:3];a,b=_chapa((d[0]*.98+V(-1.7,2.0,0),d[1],d[2]),.24,1.5);f=filhote(l_senta(1.,pesc=(0,0,0),cab=(-4,10,0),orL=0.,orR=0.,pal=.1),(2.5,2.0,0),-16,1.,.66)[0];c,e_=_chapa(f,.34,1.6)
    g=lambda q,e:(q[0],q[1],np.full(len(q[0]),e));return J_(b,g(a,.95),e_,g(c,.95))
@unico
def _fig_art():
    f,bo=_figuras()[1];x=V(-1.5,0,.25);return J_((bo[0]+x,bo[1],bo[2]),(f[0]+x,f[1],np.full(len(f[0]),.95)))
@unico
def _tinta():
    """as pinceladas azuis que cobrem os dois"""
    m=M();r=don.rng
    for j in range(24):
        y=1.7+.48*j;L_=5.0*(1 if y<8 else .78);x=-L_+r.uniform(-.5,.3)
        while x<L_: w=r.uniform(1.6,3.2);box(m,(x+w/2,y+.24,.44+r.uniform(0,.05)),(w,.60,.05),'x',srgb(('#2f6fc0','#2a62ad','#3a80d2','#245796')[r.integers(0,4)]),rot('z',r.uniform(-5,5)));x+=w*.9
    q=static(m);q[2][:]=.62;return q
def pintor(o,yaw,t,alvo,k=0,face='determinado'):
    """um frei do mundo do jogo, com um pincel de cabo comprido"""
    P_=vive('velho',t,2,spine=(4,0,0),head=(-10,0,0));Rb,bb=mats(P_)['spine'];R=rot('y',yaw);lo=Rb.T@(R.T@(V(*alvo)-V(*o))-bb);S=V(-2.3,5.0,.5);d=un(lo-S);h=S+d*1.25;q,I_=aventureiro('velho','sacerdote',P_,face,o,yaw,t,k=2,hand=(('R',tuple(h)),),maos={'R':'segurar'});a=I_['g'](Rb@h+bb);v=V(*alvo)-a;L=np.linalg.norm(v);A=align(V(0,1,0),v/L);m=M();lathe(m,[(-.7,.07),(L-.9,.08)],'x',srgb('#8a5a30'),a,A,seg=6);lathe(m,[(L-.95,.13),(L-.55,.15)],'x',srgb('#b9a04a'),a,A,seg=6);lathe(m,[(L-.55,.14),(L-.25,.20),(L+.05,.03)],'x',srgb('#3a80d2'),a,A,seg=6);return J_(q,static(m))
@unico
def _andaime(x,y,z):
    m=M();c=srgb('#6e4a2c');box(m,(x,y-.15,z),(5.6,.30,3.0),'x',c);[box(m,(x+sx*2.4,(y+FL)/2-.15,z+sz*1.2),(.30,y-FL,.30),'x',c*.8) for sx in(-1,1) for sz in(-1,1)];box(m,(x,(y+FL)/2,z+1.25),(5.2,.22,.14),'x',c*.7,rot('z',38));return static(m)
@unico
def _caixote():
    """o caixote em que o filhote sobe para aparecer na pose"""
    m=M();c=srgb('#7a5632');r=np.random.default_rng(3);box(m,(0,1.2,0),(2.9,2.2,2.9),'x',c*.55)
    for s in(-1,1):
        for i in range(4): k=c*r.uniform(.85,1.2);box(m,(-1.11+.74*i,1.2,s*1.48),(.70,2.36,.12),'x',k);box(m,(s*1.48,1.2,-1.11+.74*i),(.12,2.36,.70),'x',k)
        box(m,(0,1.2+s*1.0,1.58),(3.1,.34,.14),'x',c*1.25)
    for i in range(4): box(m,(-1.14+.76*i,2.36,0),(.72,.14,3.1),'x',c*r.uniform(.95,1.3))
    return static(m)
def s_fama(u,D,t):
    e=em_('fama');b1,b2=e('e')-.14,e('por')-.22;V_=[_parede_v(),vitral(1,1,1,t,.8,fig=(0,0)),motes(t,30,(0,9,7),(16,18,12),6,'#ffd79a',.04,.3,1.4,.5)];LZ=[(-2,7,6,.7,.85,1.1,11),(2,11,6,1.3,.9,.45,12)];AN=(5.0,1.2,3.4)
    if u<b1:   # os dois posam
        z=sm(u/b1);o=(-3.3,FL,8.0);q=DN(idle(t,spine=(-7,0,0),head=(-10,-4+6*math.sin(t*2),0)),None,o,14,t=t,hand=(('R',(-1.55,4.15,.75)),('L',(1.55,4.15,.75))),maos='punho',wind=.5);f,_=filhote(l_senta(t,pesc=(-10,0,0),cab=(-8,0,0),orL=0.,orR=0.,rabo=(-20,26+22*math.sin(t*11))),(.9,FL+1.46,8.5),-10,t,.46,olho=.5)
        return tela(J_(*V_,_fig_nos(),_andaime(*AN),put(_caixote(),(.9,FL,8.3),R=rot('y',-10)@np.diag((1.,.60,1.))),pintor((4.6,1.2,3.2),236,t,(2.9+.4*math.sin(t*7),8.2+.5*math.cos(t*5),.6)),q,f),(-.6,3.9,37-2*z),(.2,5.0,0),47,'vidro',[*LZ,(0,5,20,1.05,.80,.55,15)],t=t,ext=30)
    yc=mix(13.2,1.0,rampa(u,b1+.02,b1+.86));ya=mix(13.5,1.0,rampa(u,e('artorias')-.62,e('artorias')+.30));g=yc if u<b1+.86 else ya;ab=[por_y(_fig_nos(),0,yc),por_y(_tinta(),yc,ya if ya<13.4 else 99),por_y(_fig_art(),ya,99) if ya<13.4 else None]
    if u<b2:   # a tinta cobre os dois, e o Artorias aparece por cima
        z=sm((u-b1)/(b2-b1));px=(2.6*math.sin(t*15),max(g,1.8),.62);return tela(J_(*V_,*ab,_andaime(*AN),pintor((5.3,1.2,3.4),238,t,px)),(.8,8.2,26-2.5*z),(.45,7.5,0),46,'vidro',[*LZ,(3,9,14,.9,.72,.5,13)],t=t,ext=30)
    x=u-b2;z=sm(x/(D-b2));k=rampa(x,.45,.8)*(1-rampa(x,1.35,1.75));o1,o2=(2.4,FL,7.5),(-2.7,FL,8.0);q=DN(idle(t,head=(10,0,8*k),spine=(2,0,0)),None,o1,-52,t=t,hand=(('R',mix(V(-1.3,3.4,.9),V(-1.95,4.9,1.35),k)),('L',mix(V(1.3,3.4,.9),V(1.95,4.9,1.35),k))),maos='aberta');f,_=filhote(l_senta(t,pesc=(-14,0,0),cab=(-14,0,12*rampa(x,.9,1.3)),orL=.1,orR=.1,rabo=(-20,26+20*math.sin(t*9))),o2,54,t,.50,olho=.5)
    return tela(J_(*V_,_fig_art(),q,f),(0,2.2,31.5-2*z),(0,2.1,0),44,'vidro',[*LZ,(-1,3.5,17,1.05,.82,.58,13)],t=t,ext=30)
# ================================================================ 12. as estacoes
G.update(
 est_neve=dict(sun=(.5,.6,.5),sunc=(.92,1.0,1.18,.8),amb=((.19,.21,.26),(.30,.34,.43)),fog=((.62,.69,.80),.0085,(.42,.50,.64),.9),expo=1.0,bloom=.4),
 est_flor=dict(sun=(.5,.7,.45),sunc=(1.32,1.16,.86,.85),amb=((.15,.16,.13),(.25,.28,.29)),fog=((.66,.72,.62),.006,(.36,.55,.72),.9),expo=1.04,bloom=.45),
 est_chuva=dict(sun=(.3,.8,.4),sunc=(.52,.60,.70,.5),amb=((.12,.135,.155),(.20,.235,.28)),fog=((.30,.35,.41),.012,(.17,.205,.26),.9),expo=1.12,bloom=.4),
 est_folha=dict(sun=(-.6,.42,.5),sunc=(1.45,.86,.42,.85),amb=((.13,.10,.09),(.22,.19,.20)),fog=((.70,.44,.25),.007,(.44,.32,.32),.9),expo=1.06,bloom=.5))
@unico
def _flores(n=150,cores=('#f2a7c3','#f6d3e0','#f4e27a','#b9a2f0')):
    m=M();r=don.rng
    for i in range(n):
        x,z=r.uniform(-15,17),r.uniform(-14,7)
        if abs(x)<4.8 and z<-11: continue
        h=r.uniform(.5,1.1);c=srgb(cores[i%4]);box(m,(x,h/2,z),(.06,h,.06),'x',srgb('#4f7a3c'));[m.tri(V(x,h,z),V(x+.34*math.cos(a),h+.14,z+.34*math.sin(a)),V(x+.34*math.cos(a+.9),h+.14,z+.34*math.sin(a+.9)),c,'x') for a in np.arange(0,6.28,1.256)]
    return static(m)
@unico
def _gotas(n=260):
    r=np.random.default_rng(9);return r.random((n,3)),r.uniform(.8,1.3,n)
def chuva(t,c=(1,9,-4),z=(26,24,26)):
    p,v=_gotas();q=((p+np.stack([t*.06*v,-t*1.9*v,0*v],1))%1-.5)*V(*z)+V(*c);d=V(.10,-1.5,0);w=V(.035,0,0);T=np.stack([np.stack([q-w,q+w,q+d],1),np.stack([q+w,q+d+w,q+d],1)],1).reshape(-1,3,3);return T,np.tile(srgb('#c9dcf0'),(len(T),1)),np.full(len(T),.45)
EST=(('est_neve','#c9d3de','#dfe7ee',('#aebccb','#c3cfda','#98a8ba'),.15,.36,1.),('est_flor','#5f8446','#6fa04a',('#5f9440','#7db04e','#4d8238'),.45,.66,.55),('est_chuva','#3c4d3f','#34523f',('#3c5f45','#31513c','#4a6e4e'),.72,1.04,.2),('est_folha','#7a5a34','#c9722c',('#9a7a3a','#b0702e','#7f6a38'),.9,1.42,0.),('clareira','#3d4a40','#22382f',('#35523f','#2b4636','#48694a'),1.,S_,0.))
def estacao_s(i,u0,t,ab=0.,extra=(),olhar=0.):
    """uma estacao no mesmo lugar. u0: segundos desde que ela comecou; ab 0..1: ele escuta e levanta a cabeca"""
    cl,so,fo,re,mu,s,f=EST[i];s*=1+.06*min(1,u0/1.3);p=l_deita(t,pesc=(26,0,0),cab=(4,0,6),orL=.55,orR=.55,pal=.82);
    if ab>0: p=gmix(p,l_deita(t,pesc=(2,26*olhar,0),cab=(-2,40*olhar,0),orL=0.,orR=0.,pal=.14),ab)
    b=l_deita(0,pesc=(26,0,0),cab=(4,0,6));o=V(*junto(b,(3.3-.55*s,0,-10.9+.5*s),-64,s,filhote=f));w,_=sif(p,tuple(o),-64,t,s,f,olho=.25+.5*ab)
    L=[_solo(so),_mata(fo),_relva(420,re),_espadas(),put(tumulo_a(mu),TUM),anel_no(1,t),w,*extra]
    if i==0: L.append(petalas(t,420,(1,9,-4),(28,24,28),3,('#ffffff','#eef4fb'),.13,(.5,-2.2,.2),.25))
    if i==1: L+=[_flores(),petalas(t,90,(1,8,-4),(26,20,24),4,('#f7bcd2','#f2a0c0','#fde6ee'),.24,(1.2,-1.0,.3))]
    if i==2: L.append(chuva(t))
    if i==3: L.append(petalas(t,150,(1,9,-4),(28,22,26),6,('#d9762a','#c4521f','#e8a53a','#a8481e'),.34,(2.2,-1.8,.4)))
    if i==4: L+=[lua_c(),vagalumes(t)]
    return tela(J_(*L),(.2,6.6,18),(1.7,6.0,-14),46,cl,[FRENTE(4,10,6,1.15,24),LUZ_ANEL(t,.7)] if i==4 else [],t=t,ext=40)
def s_estacoes(u,D,t):
    e=em_('estacoes');tt=(0.,1.24,2.48,3.72,4.98);ab=rampa(u,e('chegou')-.05,e('alguém')+.35);ol=rampa(u,e('levar')-.1,e('anel')+.3);ex=()
    a0=e('anel')-.62
    if u>a0: x=u-a0;k=rampa(x,0,1.75);o=(-6.2+4.0*k,0,4.6-6.9*k);q=DN(pm(idle(t,head=(-6,-8,0)),walk(8.0*k*.9,.8,head=(-6,-8,0)),rampa(x,0,.15)*(1-rampa(x,1.35,1.75))),None,o,150+26*rampa(x,.8,1.75),t=t,wind=.3);ex=(q,)
    i=max(j for j in range(5) if u>=tt[j]);im=estacao_s(i,u-tt[i],t,ab if i==4 else 0,ex,ol)
    k=(u-tt[i])/.22
    if i and k<1: a=estacao_s(i-1,u-tt[i-1],t);im=(a*(1-sm(k))+im*sm(k)).astype(im.dtype)
    return im
# ================================================================ 13. o anel
def buraco(im,dentro,eye,at,fov,c,r,z,R,k=1.):
    """mostra outra imagem por dentro do aro: so onde o furo da frente e o de tras se cruzam na tela"""
    h,w=im.shape[:2];mk=None;A=np.linspace(0,2*math.pi,49)[:-1]
    for s in(-1,1): m=np.zeros((h,w),np.uint8);P=proj(eye,at,fov,[V(*c)+R@V(r*math.cos(a),r*math.sin(a),s*z) for a in A]);cv2.fillPoly(m,[np.round(P*8).astype(np.int32)],255,cv2.LINE_AA,3);mk=m if mk is None else np.minimum(mk,m)
    a=(mk.astype(np.float32)/255*k)[...,None];return (im*(1-a)+dentro*a).astype(im.dtype)
def vulto(q,z,k,cor='#05070d',borda='#7fa4e6',bo=.22):
    """sombra de pe atras dele: recorte preto com a borda de luz fria. k 0..1"""
    if k<=.01: return None
    f,b=_chapa(q,z,1.,bo);return J_((b[0],b[1]*0+srgb(borda)*k,np.full(len(b[0]),.75*k)),(f[0],f[1]*0+srgb(cor),np.zeros(len(f[0]))))
def s_anel(u,D,t):
    e=em_('o-anel');b1,b2,b3,b4=e('jogo')-.24,e('mas')-.14,e('ele',2)-.16,e('não')-.16
    if u<b1:   # o anel gira enorme; por dentro do aro, a escuridao
        h=e('entrar')-.20;f=rampa(u,-.4,h+.25);yw=-560*(1-f)**1.6+14*math.sin(max(0,u-h)*1.1);R=rot('y',yw)@rot('x',6*math.sin(t*1.3));c=V(0,8.2,0);S=10.6;z=rampa(u,h+.1,b1);eye=mix(V(0,7.7,30),V(.3,8.0,15.5),z);at=V(0,8.2,0)
        im=tela(J_(clareira(),lua_c(),vagalumes(t),(lambda q:(q[0]*S@R.T+c,q[1],q[2]))(anel_a(.5))),eye,at,44,'clareira',[(-7,13,12,1.5,1.8,2.3,18),(7,5,10,.7,.9,1.5,15)],t=t,ext=30,luz=[(circ(c,7.6,eye),(.35,.60,1.),.07,60)]);k=rampa(u,h,h+.45)
        if k>0:
            x=u-h;d=2.5*x;g=rampa(u,e('dono')-.35,b1);d*=.66;A_,Ia=artorias(art_passo(d*.92,t),(.2*math.sin(x),0,-.5-d),180,t,.90,vento=.6);ey2=V(0,5.6+.3*z,1.18*np.linalg.norm(eye-c));im2=tela(J_(gruta_m(),some(escuro(A_,.35*g),g*.95,t,'#2a2140',4),escuridao(Ia,t,.5+1.5*g),*[sombra_h((sx,0,sz),t,i+2,7.2,ey2,.7) for i,(sx,sz) in enumerate(((-5.2,-8),(5.0,-9),(-2.6,-13),(3.0,-14)))]),ey2,(0,5.2,-3),44,'abismo',[(0,8,8,1.0,1.15,1.5,18)],t=t,ext=34)
            im=buraco(im,im2,eye,at,44,c,.42*S,.13*S,R,k)
        return im
    ce=[clareira(),lua_c(),vagalumes(t)]
    if u<b2:   # a pata cobre o anel; a camera sobe ate o rosto dele
        x=u-b1;h=b1+.62;k=rampa(u,h-.30,h)**1.5;z=rampa(u,h+.45,b2-.2);ro=V(.15,.62,0);Lo=V(1.55,0,-2.6);al=((ro[0]-.1-Lo[0])/S_,2.6*(1-k),(ro[2]+2.0-Lo[2])/S_)
        p=l_pe(t,y=-.5-.5*(1-z),fR=al,pesc=(20-8*z,0,0),cab=(-10+22*z,-6*z,0),triste=.9,pal=.26,orL=.5,orR=.3,oy=-.5*z);lb,_=sif(p,tuple(Lo),-3,t,S_,olho=.6);rn=put(anel_a(.5),ro+V(0,.35,0),24+60*(1-rampa(x,0,.5)),2.0)
        return tela(J_(*ce,lb,rn,poeirao((0,0,2.2),u-h,16,5,.22,1.,'#6b6a5c',.3)),mix(V(-1.2,2.2,11.5),V(-1.6,5.0,24),z),mix(V(.1,1.7,0),V(.7,9.6,0),z),42,'clareira',[FRENTE(-3,7,12,1.15,17),(.2,1.2,1.6,.35*(1-k),.6*(1-k),1.0*(1-k),4)],t=t,ext=34,shake=treme(u-h,.3))
    if u<b4:   # atras dele, duas sombras; a do Artorias se apaga
        x=u-b2;en=rampa(x,.05,.9);ap=rampa(u,e('amigo')-.55,e('dentro')+.35);z=sm(x/(b4-b2));ol=rampa(u,b3+.1,b3+.7);p=reconhece(l_pe(t,y=-.2,pesc=(2,0,0),cab=(6,-30*ol,0),pal=.2,triste=.8),.0);lb,_=sif(p,(0,0,-5),0,t,S_*.80,olho=.6)
        sa=_vultos()[0];sd=_vultos()[1];hh=-16*(1-en)
        hh*=1.5;va=vulto((sa[0]+V(-7.0,hh,0),sa[1],sa[2]),-13,1.);vd=vulto((sd[0]+V(7.2,hh,0),sd[1],sd[2]),-13,1.,borda='#ffcf7a')
        foto=lambda A,m=0.:tela(J_(_solo(),_relva(),vagalumes(t),lb,A,vd,motes(t,int(70*m),(-7,9,-12),(7,18,2),8,'#7fa4e6',.09,2.2,1.6,.5) if m>.02 else None),(1.0-1.6*z,7.2,33-2*z),(0,10.2,-6),48,'clareira',[FRENTE(4,11,15,1.25,22)],t=t,ext=34,luz=[(circ((0,9,-15),15,(0,7,31)),(.20,.38,.80),.16*en,110)])
        if ap<=0: return foto(va)
        b=foto(None,math.sin(math.pi*min(1,ap*.9)));return b if ap>=1 else (foto(va,math.sin(math.pi*min(1,ap*.9)))*(1-ap)+b*ap).astype(b.dtype)
    x=u-b4;k=rampa(x,.25,.9);p=reconhece(l_pe(t,pesc=(6,0,0),cab=(2,4,0),pal=.16,triste=.9),k);lb,I_=sif(p,(0,0,0),0,t,S_,olho=.8);z=sm(x/(D-b4));R=I_['Rc'];a_=I_['olho'];eye=V(1.6-1.0*z,a_[1]-1.0,a_[2]+14.5-2.2*z)
    return tela(J_(*ce,lb),eye,(a_[0]+.1,a_[1]-.1,a_[2]),42,'clareira',[(*(eye+V(1,3,0)),.66,.76,1.0,19)],t=t,ext=30)
@unico
def _vultos():
    a=artorias(art_pe(1.,spine=(4,0,0),head=(0,0,0)),(0,0,0),-16,1.,2.35,((-1.75,4.3,.5),(-.22,-1,.10)),vento=.4,sao=1.)[0];d=posed(idle(1.,armR=(-4,0,-9),armL=(-4,0,9),foreR=(-6,0,0),foreL=(-6,0,0)),'neutro',(0,0,0),0,t=1.,fala=False,wind=0.)[:3];return a,(d[0]*2.1,d[1],d[2])
# ================================================================ 14. nao da para poupar
def no_chao(p,s=S_,esp=ESP,yaw=0,y=.10):
    """inclina a cabeca para a ponta da espada ficar encostada no chao, na altura y"""
    I_=sif(p,(0,0,0),yaw,s=s)[1];c0=p['cab'][2];M0=I_['Rc']@rot('z',-c0);h=I_['boca'][1]-y;A,B=M0[1,0],M0[1,1];r=math.hypot(A,B);q=max(-1,min(1,-h/(12.6*esp*r)));c=math.degrees(math.asin(q)-math.atan2(A,B));c=(c+180)%360-180;d=dict(p);d['cab']=(p['cab'][0],p['cab'][1],c);return d
def _volta(u,t):
    """o caminho do lobo na cena: manca, cai, levanta e fica na frente do tumulo. Devolve pose, lugar e giro"""
    e=em_('risco');c0,c1=e('manca')-.55,e('cai')-.02;l0=e('levanta')-.10;l1=e('volta')-.10;f=e('frente')+.1;a=4.0*max(0,min(u,c1+.1)-c0);b=7.9*rampa(u,l1,f);d=a+b;yw=-84+72*rampa(u,f-.75,f+.05)
    p=l_passo(d/S_+1.1,t,1.,pesc=(20,0,0),cab=(-4,0,0),dentes=.15,triste=.8,orL=.5,orR=.6,pal=.3);par=1-rampa(u,c0-.05,c0+.35);p=gmix(p,l_pe(t,pesc=(18,0,0),cab=(-2,0,0),triste=.7,orL=.4,orR=.4,pal=.26),max(par,rampa(u,f-.2,f+.15)))
    k=rampa(u,c1,c1+.38)*(1-rampa(u,l0,l0+.62));p=gmix(p,l_cai(1.,t,dentes=.2),k);return p,(16.2-d,0,-7.5),yw
@unico
def _sulco():
    """por onde a ponta da espada passa: (segundo, x, z)"""
    e=em_('risco');L=[]
    for u in np.linspace(e('manca')-.55,e('frente')+.2,46): p,o,y=_volta(u,u);p=no_chao(p,yaw=y);I_=sif(p,o,y,u,S_,espada=ESP)[1];L.append((u,I_['ponta'][0],I_['ponta'][2]))
    Q=np.array(L);Q=Q[Q[:,0]<e('frente')-.55];k=[0]
    for i in range(1,len(Q)):   # so o arrasto para a frente, alisado: um risco limpo
        if Q[i,1]<Q[k[-1],1]-.05: k.append(i)
    Q=Q[k];z=np.convolve(np.pad(Q[:,2],4,'edge'),np.ones(9)/9,'valid');Q[:,2]=z;return Q
def sulco(u):
    Q=_sulco();Q=Q[Q[:,0]<=u+.02]
    if len(Q)<2: return None
    m=M();r=np.random.default_rng(3)
    for a,b in zip(Q,Q[1:]):
        A,B=V(a[1],.13,a[2]),V(b[1],.13,b[2]);d=B-A;L=np.linalg.norm(d)
        if L<.03: continue
        n=V(d[2],0,-d[0])/L;m.quad(A-n*.26,A+n*.26,B+n*.26,B-n*.26,srgb('#120f0e'),'x',v=0)
        for s in(-1,1): w=r.uniform(.22,.42);m.quad(A+n*s*.26,B+n*s*.26,B+n*s*(.26+w)+V(0,.14,0),A+n*s*(.26+w)+V(0,.14,0),srgb('#6a5a48')*r.uniform(.8,1.1),'x');m.quad(A+n*s*(.26+w)+V(0,.14,0),B+n*s*(.26+w)+V(0,.14,0),B+n*s*(.26+w),A+n*s*(.26+w),srgb('#584a3c'),'x')
    return static(m)
def s_risco(u,D,t):
    e=em_('risco');b1,b2=e('sem')-.16,e('então')-.30;ce=[clareira(),lua_c(),vagalumes(t)]
    if u<b1:   # ele abaixa a espada e recua
        k=rampa(u,.15,.85);o=(0,0,1.0-1.1*rampa(u,.35,1.3));g=GUARD;h=mix(V(*g[0]),V(-.15,4.35,2.05),k);d=un(mix(V(*g[1]),V(-.45,-.62,.64),k));am=math.sin(math.pi*rampa(u,.35,1.3));q=DN(pm(stance(1.-k*.7,head=(-8+12*k,0,0)),walk(-u*4,.5),.6*am),None,o,-12,t=t,sword=(tuple(h),tuple(d)),wind=.5);z=sm(u/b1)
        return tela(J_(_solo_m(),vagalumes(t,(0,6,-4),40),q),(1.8-.8*z,6.8,21.5+.8*z),(0,6.3,0),42,'clareira',[FRENTE(4,10,13,1.15,17)],t=t,ext=30)
    if u<b2:   # o anel esta logo ali, sem ninguem na frente
        z=sm((u-b1)/(b2-b1));am=rampa(u,b1+.1,b1+.5)*(1-rampa(u,b2-.75,b2-.4));d=2.4*rampa(u,b1+.1,b2-.5);o=(-1.5,0,-1.5-d);q=DN(walk(d*1.3,.7*am,head=(4,-6,0)),None,o,176,t=t,hand=(('R',mix(V(-1.3,3.4,.8),V(-.9,5.2,2.2),rampa(u,b2-1.1,b2-.55))),),maos={'R':'aberta'})
        return tela(J_(*ce,anel_no(1,t),q,brilhinho(ANEL+V(.3,.4,.2),max(0,math.sin((u-b1)*3.0)),V(3,6.5,13),1.2,'#dff0ff')),(3.4-1.0*z,6.3,18.5-2*z),(-.4,6.3,-12),43,'clareira',[FRENTE(4,9,6,1.0,15),LUZ_ANEL(t,1.2)],t=t,ext=40)
    p,o,yw=_volta(u,t);p=no_chao(p,yaw=yw);lb,I_=sif(p,o,yw,t,S_,espada=ESP,olho=.7);z=sm((u-b2)/(D-b2));c1=e('cai')-.02;f=e('frente');x=u-b2;rc=.9*rampa(u,f-.8,f-.1);od=(-3.7,0,7.0+rc);q=DN(pe(idle(t,head=(-10,6-20*z,0)),od,160),None,od,160,t=t,wind=.3);pt=I_['ponta']
    an=(c1>u>e('manca')-.5) or (e('volta')<u<f+.05)
    return tela(J_(*ce,lb,q,sulco(u),poeirao((o[0]-3,0,-7.5),u-c1-.26,26,4,.34,1.4,'#6b6a5c',.4),motes(t*2,14,(pt[0],.4,pt[2]),(1.,.7,1.),4,'#8a7a60',.07,1.5,0.,.3) if an else None),(2.6-1.4*z,6.6,31-1.5*z),(-.1,7.4,-5),47,'clareira',[FRENTE(5,11,16,1.3,26)],t=t,ext=40,shake=treme(u-c1-.26,.35))
# ================================================================ 15. a bifurcacao
def alt_b(x,z): return 3.4*sm(min(1,max(0,(-z-12)/20)))*sm(min(1,max(0,(1-x)/7)))-6.5*sm(min(1,max(0,(-z-3)/19)))*sm(min(1,max(0,(x-1.2)/5.5)))*(1-sm(min(1,max(0,(x-17)/8))))
cam_e=lambda z:-1.0-8.2*sm(min(1,max(0,-z/34)))
cam_d=lambda z:1.0+7.4*sm(min(1,max(0,-z/22)))
PE_D=V(8.6,-6.5,-25)   # a boca da gruta, embaixo, a direita
PE_E=V(-9.2,3.4,-35)   # o tumulo, no alto, a esquerda
def _tapa_lua(x,z,h):
    """a copa ficaria entre a camera e a lua da bifurcacao?"""
    L=V(*LUA_O)+V(-50,-4,0)
    for ey in(V(.4,8.6,32),V(2.0,7.2,21)):
        d=L-ey;n=np.linalg.norm(d);d=d/n
        for y in(.45,.75,1.05):
            C=V(x,alt_b(x,z)+h*y,z)-ey;f=C@d
            if f>2 and np.linalg.norm(C-d*f)<LUA_R*f/n+5.5: return True
    return False
@unico
def bifurca():
    """a floresta com dois caminhos: o da esquerda sobe ate o tumulo; o da direita desce ate a gruta"""
    m=M();r=don.rng;gr=[srgb(x) for x in('#32463b','#2f4339','#364b3f')];te=srgb('#77664f');xs=np.arange(-46,47,2.3);zs=np.arange(-62,37,2.3);H_=np.array([[alt_b(x,z)+r.uniform(-.14,.14) for x in xs] for z in zs])
    for j in range(len(zs)-1):
        for i in range(len(xs)-1):
            x,z=xs[i]+1.15,zs[j]+1.15;d=min(abs(x-(cam_e(z) if z<2 else 0))-(1.9 if z<2 else 2.6),abs(x-(cam_d(z) if z<2 else 0))-(1.9 if z<2 else 2.6));co=te*r.uniform(.8,1.05) if d<0 and z>-40 else gr[r.integers(0,3)]*r.uniform(.85,1.15);P=lambda a,b:V(xs[a],H_[b,a],zs[b]);m.quad(P(i,j),P(i,j+1),P(i+1,j+1),P(i+1,j),co,'x',v=.05)
    def arv(x,z,h):
        y=alt_b(x,z);w=r.uniform(.9,1.6);R=eul(r.uniform(-4,4),0,r.uniform(-5,5));lathe(m,[(-.8,w*1.8),(1.4,w*1.1),(h*.55,w*.8),(h,w*.3)],'x',srgb('#2b2a30')*r.uniform(.8,1.3),(x,y,z),R,seg=7)
        for k in range(5): q=r.uniform(.45,1.05)*h;b=r.uniform(3.0,5.4)*(.7 if h<15 else 1);lathe(m,[(-b*.45,b*.35),(-b*.1,b),(b*.35,b*.7),(b*.7,.3)],'x',srgb('#22382f')*r.uniform(.75,1.25),(x+r.uniform(-3,3),y+q,z+r.uniform(-3,3)),eul(r.uniform(-12,12),r.uniform(0,360),r.uniform(-12,12)),seg=7)
    for x,z,h in((.2,-20,23),(-1.2,-27,19),(2.6,-31,25),(-19,-22,24),(-21,-34,27),(-24,-10,28),(20,-16,27),(23,-28,30),(18,-38,26),(-17,-48,15),(-3,-50,14),(9,-46,27),(27,-4,26),(-26,6,27),(26,12,28),(-24,20,27),(-20,32,26),(19,31,27),(8,36,28),(-7,36,26)):
        if not _tapa_lua(x,z,h): arv(x,z,h)
    rock(m,(.3,-.2,-9.5),2.6,'#4a505e');rock(m,(2.0,-1.0,-11.5),1.9,'#3f4552');rock(m,(-1.8,-.1,-11.5),1.7,'#525866')
    for i in range(9): a=math.pi*i/8;rock(m,PE_D+V(5.4*math.cos(a),6.6*math.sin(a)+.3,r.uniform(-.6,.6)),r.uniform(2.1,2.9),'#3b4150')   # a boca da gruta
    for i in range(8): a=math.pi*i/7;rock(m,PE_D+V(8.5*math.cos(a),9.4*math.sin(a),-2.5),r.uniform(3.,4.2),'#2f3542')
    box(m,PE_D+V(0,4,-8),(13,13,.6),'x',srgb('#0a0e18'));[box(m,PE_D+V(s*5.6,4,-4),(.6,13,8),'x',srgb('#10141f')) for s in(-1,1)]
    for i in range(260):
        x,z=r.uniform(-20,20),r.uniform(-34,16)
        if min(abs(x-cam_e(z)),abs(x-cam_d(z)))<2.4 or (z>0 and abs(x)<3) : continue
        y=alt_b(x,z)-.1;[spike(m,V(x+r.uniform(-.3,.3),y,z),V(x+r.uniform(-.5,.5),y+r.uniform(.6,1.4),z+r.uniform(-.4,.4)),.11,'x',srgb(('#35523f','#2b4636','#48694a')[k]),4,.5) for k in range(3)]
    return static(m)
@unico
def placa():
    m=M();box(m,(0,2.5,-6.4),(.42,5.6,.42),'x',srgb('#5a4330'));[(box(m,(s*1.15,4.5-.95*(s>0),-6.15),(2.5,.72,.22),'x',srgb('#7a5a3c'),rot('z',-8 if s<0 else -7)),m.tri(V(s*2.35,4.5-.95*(s>0)+.60,-6.15),V(s*3.05,4.5-.95*(s>0)+.05*s,-6.15),V(s*2.35,4.5-.95*(s>0)-.60,-6.15),srgb('#7a5a3c'),'x')) for s in(-1,1)];return put(static(m),(.3,.9,-3.9),0,.85)
@unico
def _lua_e():
    q=lua_c();return q[0]+V(-50,-4,0),q[1],q[2]
def longe_e(t,ol=0.,k=1.): lb=sif(l_pe(t,pesc=(-4,0,0),orL=0.,orR=0.,pal=.1),tuple(PE_E+V(2.4,0,5)),8,t,1.0,olho=.3+1.4*ol)[0] if k else None;return J_(put(tumulo_a(1.),PE_E,6,.95),_lua_e(),escuro(lb,.72) if k else None)
def longe_d(t,f=None,s=1.): return J_(put(escudo_a(1.),PE_D+V(-.8,-.4,-4.5),-6,s),f)
def luz_d(t,k=1.): return luz_esc(PE_D+V(0,3.5,-.5),t,1.7*k,12)
def halo_d(eye,k=1.): return [(circ(PE_D+V(0,3.4,-3),4.2,eye),(.30,.62,1.),.20*k,40)]
VB=lambda t:vagalumes(t,(0,4,-6),40)
def s_tanto(u,D,t):
    e=em_('tanto-faz');b1,b2,b3=e('ele')-.16,e('se',1)-.16,e('luta')-.34;ce=[bifurca(),placa(),VB(t)]
    if u<b1:   # os dois caminhos
        z=sm(u/b1);o=(0,0,6.5);q=DN(pe(idle(t,head=(-4,22*math.sin(u*2.4),0)),o,180),None,o,180,t=t);eye=V(.4,8.6,33-2.5*z);return tela(J_(*ce,longe_e(t),longe_d(t),q),eye,(-.2,4.6,-8),50,'clareira',[FRENTE(3,10,16,1.15,20),luz_d(t)],t=t,ext=44,luz=halo_d(eye))
    if u<b2:   # a direita: a luz azul, e o filhote nela
        x=u-b1;z=sm(x/(b2-b1));k=rampa(u,e('reconhece')-.25,e('reconhece')+.25);f,_=filhote(reconhece(l_senta(t,pesc=(-6,0,0),cab=(-6,8,0),orL=0.,orR=0.,rabo=(-20,26+18*math.sin(t*8))),k),tuple(PE_D+V(1.3,0,2.6)),-18,t,.52,olho=.8);ze=3.-7*z;eye=V(cam_d(ze)+.3,alt_b(cam_d(ze),ze)+4.6,ze)
        return tela(J_(bifurca(),longe_d(t,f),motes(t,30,tuple(PE_D+V(0,3,1)),(9,7,8),5,'#bfe4ff',.05,.5,2.,.4)),eye,tuple(PE_D+V(.2,3.0,0)),36-3*z,'clareira',[luz_d(t,1.1),(5,2,-12,.30,.42,.66,12)],t=t,ext=40,luz=halo_d(eye,.9))
    if u<b3:   # a esquerda: o tumulo, e ele olhando como se fosse um estranho
        x=u-b2;z=sm(x/(b3-b2));d=1.6*rampa(u,b2+.15,b2+1.1);o=(1.5-.35*d,0,2.5-d);am=rampa(u,b2+.15,b2+.4)*(1-rampa(u,b2+.9,b2+1.2));q=DN(walk(d*1.5,.7*am,head=(-6,0,0)),None,o,206,t=t,wind=.3);eye=V(2.4-.7*z,7.2,22-2.5*z);return tela(J_(*ce,longe_e(t,rampa(u,e('estranho')-.4,e('estranho')+.2)),q),eye,(-4.6,6.9,-20),42,'clareira',[FRENTE(2,10,12,1.1,17)],t=t,ext=44)
    x=u-b3;z=sm(x/(D-b3));v=rampa(u,e('menos')-.15,D);o=(-.4-.9*rampa(x,0,.8),0,1.5);q=DN(pm(walk(1.2+x*3,.6,head=(2,0,0)),pe(idle(t,head=(2,34*v,0)),o,-24),rampa(x,.35,.8)),None,o,-24+8*v,t=t,wind=.3);eye=V(.9-.5*z,6.9,18.5-1.2*z)
    return tela(J_(*ce,q),eye,(-.7,6.5,1.5),42,'clareira',[(-7,10,10,.72,.82,1.08,16),(9,4,8,.22*v,.55*v,1.1*v,13)],t=t,ext=30)
# ================================================================ 16. a decisao, e a volta ao comeco
def disco(im,c,r,k,cor=(196,216,248)):
    """a luz redonda que cresce, na tela: centro em pixels, raio em pixels, k 0..1 de forca"""
    h,w=im.shape[:2];y,x=np.mgrid[0:h,0:w];d=np.hypot(x-c[0],y-c[1]);a=(np.clip((r-d)/max(1.5,r*.05)+.5,0,1)+.45*np.exp(-np.maximum(0,d-r)/(r*.45+1))*(d>r))[...,None]*k;return (im*(1-np.clip(a,0,1))+np.array(cor,np.float32)*np.clip(a,0,1)).astype(im.dtype)
def s_decisao(u,D,t):
    e=em_('decisao');b1,b2,b3=e('antes')-.24,e('vai')-.22,e('mas')-.22;fim=em('decisao','ladrão',fim=True);f0=fim+.06;ce=[bifurca(),placa(),VB(t)]
    if u<b1:   # ajeita o chapeu e escolhe
        k=rampa(u,.10,.45)*(1-rampa(u,.95,1.3));v=rampa(u,1.0,b1);o=(-1.3,0,1.5);w=1-rampa(u,0,.45);yw=-16+56*v;q=DN(pe(idle(t,head=(8*k-2+4*w,34*w,0)),o,yw),None,o,yw,t=t,hand=(('R',mix(V(-1.85,3.65,.30),V(-1.75,8.35,1.55),k)),),maos={'R':'pinca'} if k>.3 else None,wind=.35);z=sm(u/b1);eye=V(.4-.4*z,6.9,17.3-1.1*z)
        return tela(J_(*ce,q),eye,(-.7-.4*z,6.5+.2*z,1.5),42,'clareira',[(-7,10,10,.72,.82,1.08,16),(9,4,8,.22,.55,1.1,13)],t=t,ext=30)
    if u<b2:   # desce pela direita, de costas para a lua
        x=u-b1;d=5.6*x;zz=1.-d;xd=cam_d(zz)+1.6*rampa(x,0,.5);o=(xd,alt_b(xd,zz),zz);q=DN(walk(d*.88,.85,head=(-2,0,0)),None,o,196,t=t,wind=.5);z=sm(x/(b2-b1));eye=V(.5+1.0*z,8.4-1.8*z,25-7.5*z);return tela(J_(*ce,longe_e(t,0,0),longe_d(t),q),eye,(3.6+1.2*z,1.8-1.6*z,-12),46,'clareira',[FRENTE(4,8,8-8*z,1.0,17),luz_d(t,1.1)],t=t,ext=44,luz=halo_d(eye,1.1))
    OR=V(0,0,-6)
    def dupla(k,ps,o,yd,Tm,face,s_=.46):   # os dois na luz do escudo
        p=reconhece(l_cheira(t,y=-.5,pesc=(18-10*k,0,0),cab=(-12,0,0),orL=.1,orR=.1,rabo=(-4,20*math.sin(t*9))),k);po=junto(p,Tm+V(-.50-.2*(1-k),0,.1),78,s_,filhote=1.);f,If=filhote(p,po,78,t,s_,olho=.6);Tm=V(Tm[0],If['focinho'][1]-.22,Tm[2]);return posed(ps,face,o,yd,t=t,hand=(('L',mao_em(ps,o,yd,Tm)),),maos={'L':'aberta'},wind=.2)[:3],f
    if u<b3:   # o filhote cheira a mao, e a orelha abaixa
        x=u-b2;z=sm(x/(b3-b2));k=rampa(u,e('mais')+.10,e('mais')+.55);o=(2.6,0,-.4);ps=agachado(t,1.,head=(14,0,0));q,f=dupla(k,ps,o,-76,V(-.2,3.5,.9),'triste');return tela(J_(fundo_ab(t),put(escudo_a(1.),(-1.9,-.55,-5.5),8),q,f),(-.9+.6*z,4.7,19.5-1.8*z),(.15,4.5,0),42,'abismo',[luz_esc((-3,5.5,5),t,1.15,13),(4.5,8,10,.62,.58,.52,13)],t=t,ext=26)
    if u<f0+.30:   # ele sorri, triste
        x=u-b3;z=sm(min(1,x/(fim-b3)));o=(1.55,0,-.2);ps=agachado(t,1.,head=(8-10*z,8-18*z,0),spine=(10,0,0));s1=rampa(u,e('achando')-.4,e('achando')+.3);p=reconhece(l_senta(t,pesc=(-6,0,0),cab=(-10,-8,10),pal=.3+.3*s1,rabo=(-20,20*math.sin(t*5))),1.);f,If=filhote(p,(-2.0,0,.9),30,t,.42,olho=.5);Tm=If['testa']+V(.10+.18*math.sin(t*3.2),.28,-.25);q=posed(ps,'triste' if s1<.5 else 'sereno',o,-26,t=t,hand=(('R',mao_em(ps,o,-26,Tm)),),maos={'R':'aberta'},wind=.2)[:3]
        eye=V(.3-.3*z,5.6,18.5-2.2*z);at=V(-.05,4.9,0);im=tela(J_(fundo_ab(t),put(escudo_a(1.),(-4.3,-.55,-5.),14),q,f),eye,at,42,'abismo',[luz_esc((-3.5,5.5,5),t,1.15,13),(5,8,9,.60,.55,.48,13)],t=t,ext=26)
        if u<f0: return im
        h,w=im.shape[:2];c=proj(eye,at,42,[(-4.3,4.0,-5.)])[0];k=sm((u-f0)/.30);return disco(im,c,h*(.03+.45*k**1.4),k)
    # a luz azul vira a lua, e ele ja esta na clareira do comeco. O ultimo quadro e gancho(0)
    g=u-D;im=gancho(g,g);x=u-(f0+.30);k=rampa(x,0,.50)
    if k<1:
        h,w=im.shape[:2];ey,at=cam_gancho(g);L_=proj(ey,at,48,[LUA_O])[0];r=abs(proj(ey,at,48,[V(*LUA_O)+V(0,LUA_R,0)])[0][1]-L_[1]);c0=V(w*.25,h*.45);im=disco(im,mix(c0,L_,k),mix(h*.80,r,k),1-rampa(x,.28,.62))
    return im
SC={
 'nao-passa':s_nao_passa,'tumulo':s_tumulo,'cheiro':s_cheiro,'lembra-de-mim':s_lembra,'lenda':s_lenda,'passado':s_passado,'venci':s_venci,'filhote':s_filhote,
 'escudo':s_escudo,'juntos':s_juntos,'fama':s_fama,'estacoes':s_estacoes,'o-anel':s_anel,'risco':s_risco,'tanto-faz':s_tanto,'decisao':s_decisao,
}
EMO={'nao-passa':'medo triste','tumulo':'serio curioso','cheiro':'medo surpreso triste','lembra-de-mim':'serio triste','lenda':'confiante serio feliz','passado':'surpreso curioso medo triste triste','venci':'serio bravo triste','filhote':'curioso surpreso feliz',
 'escudo':'serio serio triste','juntos':'bravo determinado','fama':'confiante ironico sereno','estacoes':'sereno sereno serio triste','o-anel':'curioso serio triste serio sereno triste triste','risco':'triste serio triste','tanto-faz':'serio curioso triste','decisao':'determinado confiante triste sereno'}
CLARO,OURO_T=(255,240,214),(255,206,92)
def cabe(txt,s,larg=960): return min(s,s*larg*pecas.W/1080/max(1,CZ(s).getlength(txt)))
def titulos(a,name,u,D,t):
    b=lambda im,tx,cy,tam,x,cor,al,e0=.14:np.clip(bate(im.astype(np.float32),tx,cy,tam,x,cor,al,.16,e0),0,255).astype(np.uint8)
    if name=='lenda':
        h=em('lenda','dark')-.06;c=em('lenda','artorias')-.50
        if h<=u<c: return b(a,'DARK SOULS',215,cabe('DARK SOULS',185,960),u-h,OURO_T,1-rampa(u,c-.25,c),.18)
    return a
# ---- som: EV[cena] = lambda duracao: [(arquivo em public/audio/sfx, instante na cena, volume[, segundos])]
def _passos(a,b,p,v,s='3d/bota_pisa'): return [(s,a+p*i,v) for i in range(int(max(0,(b-a)/p)))]
def _ev_naopassa(d): return [('whoosh',0,.62),('blade',.06,.40),('3d/rosnado',.10,.34,1.2),('3d/tomba',1.02,.46),('impact',1.26,.72),('3d/tombo_longe',1.30,.60),('3d/pedra_cai',1.42,.34),('impact',1.78,.52),('3d/toc',2.62,.55),('blade',2.66,.34),('3d/rosnado',3.0,.26,1.8),('3d/passo_gigante',3.28,.34),('3d/vento',3.,.18,d-3.)]
def _ev_tumulo(d):
    e=em_('tumulo');return [('3d/vento',0,.22,4.),('3d/grilos',.3,.10,1.9)]+_passos(.1,e('anel')-.5,.44,.22)+[('3d/plim',e('anel')+.45,.44),('3d/plim',e('tá')+.3,.24),('3d/olho',e('aconteceu')-.10,.46,2.6),('3d/rosnado',e('coisa'),.18,1.6),('3d/passo_gigante',e('não')-.1,.34),('3d/passo_gigante',e('minha'),.38)]
def _ev_cheiro(d):
    e=em_('cheiro');return [('3d/passo_gigante',.10,.70),('impact',.14,.50),('whoosh',.2,.34),('3d/tomba',.52,.50),('3d/arrasta',e('chegou')+.1,.24,.7),('3d/bufada',e('bem')-.05,.34),('3d/sopro',e('me',1)-.25,.48),('3d/sopro',e('cheirou')+.10,.50),('3d/duvida',e('mudou')-.45,.26),('3d/coracao',e('mudou'),.40),('3d/coracao',e('ele',1)-.1,.36),('3d/ganido',e('ele',1)+.1,.14)]
def _ev_lembra(d):
    e=em_('lembra-de-mim');v=e('veio')-.15;return [('3d/uivo',.06,.52,3.2),('3d/arrasta',e('pegou')+.15,.44,.9),('blade',e('espada')+.1,.34)]+_passos(v+.05,e('por')-.15,.36,.56,'3d/passo_gigante')+[('3d/rosnado',v+.1,.36,1.6),('whoosh',e('jeito'),.40),('3d/coracao',e('alguém'),.36),('3d/coracao',e('lembra')+.2,.36),('3d/coracao',e('querer'),.38)]
def _ev_lenda(d):
    e=em_('lenda');u=e('um')-.14;return [('3d/luz_desce',0,.24,1.4),('3d/liga',e('sif')-.12,.46),('impact',e('dark')-.06,.50),('3d/liga',e('artorias')-.45,.46),('3d/plim',e('artorias'),.28)]+[('3d/koto_curto',u+.35+.62*i,.24) for i in range(3)]+[('3d/batida',u+.2+.628*i,.16) for i in range(int((d-u-.3)/.628))]+[('3d/sopro',e('entrou')-.2,.30),('3d/golpe_luz',e('venceu')-.16,.50),('3d/sino_longe',e('venceu'),.34)]
def _ev_passado(d):
    e=em_('passado');c=e('centenas')-.10;a=e('atacando')-.16;return [('3d/rangido',.05,.40),('3d/fumaca_',.15,.36),('3d/toc',.62,.60),('whoosh',.86,.62),('3d/sobe',c,.30,.8),('3d/vidro',c+.60,.62),('3d/racha',c+.55,.56),('3d/vento',e('encontrei')-.3,.22,3.6),('3d/passo_gigante',e('vivo')-.45,.34),('3d/corrente',e('braço')-.05,.36),('3d/corrente',e('quebrado')+.1,.28),('3d/fumaca_',e('tomado')-.1,.42),('3d/olho',e('pela'),.26,1.2),('3d/arranha',a+.1,.30),('whoosh',a+.44,.62),('impact',a+.62,.76),('3d/pedra_cai',a+.72,.44),('3d/corrente',e('perdeu')-.2,.22)]
def _ev_venci(d):
    e=em_('venci');return [('blade',.02,.52),('3d/vidro',.05,.16)]+[('blade',.53+.526*i,.30) for i in range(5)]+[('3d/arrasta',e('eu')-.1,.36,1.),('whoosh',e('venci')-.15,.42),('blade',e('venci')+.1,.44),('3d/toc',e('foi')-.2,.50),('3d/vento',e('foi')-.15,.30,4.)]
def _ev_filhote(d):
    e=em_('filhote');h=e('parede',1)-.42;return _passos(.05,1.45,.42,.24)+[('3d/duvida',e('parede')-.1,.26),('3d/onda',h,.44),('3d/sopro',h+.2,.44),('3d/luz_desce',e('atrás')-.3,.30,1.6),('3d/lamento_curto',e('monte')-.1,.16,2.),('3d/sopro',e('sombras')-.1,.34),('3d/fumaca_',e('dentro')-.4,.34),('3d/ganido',e('filhote')-.35,.34),('3d/plim',e('filhote'),.34)]
def _ev_escudo(d):
    e=em_('escudo');b=e('na')-.16;return [('3d/luz_desce',0,.24,2.),('3d/plim',e('escudo')-.05,.30),('3d/arrasta',b,.24,.4),('3d/toc',b+.54,.66),('impact',b+.55,.50),('3d/cura',b+.60,.40),('3d/ganido',e('largou')+.35,.20),('3d/petalas_',e('única')-.1,.20)]+_passos(e('deixou')-.1,d-.3,.56,.34,'3d/passo_gigante')+[('3d/corrente',e('deixou')+.2,.18)]
def _ev_juntos(d):
    e=em_('juntos');m=e('monstro');v=e('voltou')-.36;return [('whoosh',.26,.62),('blade',.34,.46)]+[('3d/golpe_luz',.38+.07*i,.26) for i in range(4)]+[('3d/sopro',e('pequeno')-.1,.30),('3d/ganido',e('pequeno')+.1,.26),('whoosh',e('escapou')-.1,.38),('3d/olho',m-.5,.56,2.),('3d/colosso_geme',m-.2,.42,1.9),('3d/passo_gigante',m+.1,.46),('whoosh',v,.42),('3d/batida',v+.45,.56),('3d/rosnado',v+.6,.26,1.2),('3d/plim',v+.5,.26)]
def _ev_fama(d):
    e=em_('fama');b=e('e')-.14;return [('3d/plim',.1,.24),('3d/risca',.3,.22),('3d/risca',.75,.22)]+[('3d/risca',b+.05+.21*i,.40) for i in range(4)]+[('3d/petalas_',e('artorias')-.62,.34),('3d/liga',e('artorias')-.1,.44),('3d/duvida',e('por')-.15,.26),('3d/ganido',e('bem')+.15,.20)]
def _ev_estacoes(d):
    e=em_('estacoes');return [('3d/vento',0,.30,1.4),('3d/petalas_',1.24,.34),('3d/raposinha',1.5,.10),('3d/vento',2.44,.40,1.5),('3d/vento',2.9,.20,1.2),('3d/petalas_',3.70,.40),('3d/grilos',5.0,.12,1.9)]+_passos(e('chegou')-.05,e('anel')+1.0,.42,.34)+[('3d/rosnado',e('alguém')+.1,.16,1.4)]
def _ev_anel(d):
    e=em_('o-anel');h=e('entrar')-.20;j=e('jogo')-.24;return [('3d/sobe',0,.24,1.6),('3d/plim',.7,.34),('3d/onda',h,.42),('3d/sopro',h+.1,.34)]+_passos(h+.5,e('dono')-.1,.62,.24,'3d/passo_gigante')+[('3d/fumaca_',e('dono')-.35,.42),('3d/lamento_curto',e('dono'),.14,1.2),('3d/passo_gigante',j+.60,.66),('impact',j+.62,.44),('3d/luz_desce',e('mas'),.22,2.),('3d/sopro',e('amigo')-.4,.36),('3d/petalas_',e('dentro')-.3,.26),('3d/coracao',e('não')-.1,.36),('3d/coracao',e('perder'),.36),('3d/ganido',e('outro')+.1,.12)]
def _ev_risco(d):
    e=em_('risco');c=e('cai')-.02;v=e('volta')-.1;return [('blade',.2,.26),('3d/arrasta',.5,.18,.5),('3d/plim',e('anel')-.05,.38)]+_passos(e('sem'),e('jogo'),.42,.22)+[('3d/arrasta',e('manca')-.5,.42,1.1),('3d/passo_gigante',e('manca')-.3,.34),('3d/passo_gigante',e('manca')+.3,.34),('3d/tomba',c+.1,.52),('impact',c+.26,.60),('3d/pedra_cai',c+.4,.26),('3d/rosnado',e('levanta')-.1,.30,1.4),('3d/arrasta',v,.46,1.2),('3d/passo_gigante',v+.3,.38),('3d/passo_gigante',v+.8,.38)]
def _ev_tanto(d):
    e=em_('tanto-faz');return [('3d/vento',0,.22,3.),('3d/grilos',.6,.10,1.9),('3d/luz_desce',e('ele')-.1,.26,1.8),('3d/ganido',e('reconhece')+.1,.24),('3d/plim',e('filhote')-.1,.28),('3d/vento',e('se',1),.26,4.)]+_passos(e('se',1)-.05,e('você',1),.45,.22)+[('3d/rosnado',e('estranho')-.2,.24,1.4)]+_passos(e('luta')-.25,e('dói'),.40,.24)+[('3d/duvida',e('menos')-.1,.28)]
def _ev_decisao(d):
    e=em_('decisao');f=em('decisao','ladrão',fim=True);g=d-1.9;return [('3d/petalas_',.2,.26)]+_passos(e('antes')-.2,e('filhote')+.3,.44,.24)+[('3d/ganido',e('vai')-.05,.30),('3d/sopro',e('doer')-.1,.26),('3d/plim',e('mais')+.15,.24),('3d/luz_desce',f-.1,.40,1.6),('3d/sobe',f+.1,.24,1.),('3d/passo_gigante',g+.3,.36),('3d/rosnado',g+.5,.34,1.4),('blade',g+.75,.34),('riser',d-1.5,.30)]
EV={'nao-passa':_ev_naopassa,'tumulo':_ev_tumulo,'cheiro':_ev_cheiro,'lembra-de-mim':_ev_lembra,'lenda':_ev_lenda,'passado':_ev_passado,'venci':_ev_venci,'filhote':_ev_filhote,'escudo':_ev_escudo,'juntos':_ev_juntos,'fama':_ev_fama,'estacoes':_ev_estacoes,'o-anel':_ev_anel,'risco':_ev_risco,'tanto-faz':_ev_tanto,'decisao':_ev_decisao}
def curvas(S,tot):
    """forte no golpe; quieta no tumulo e no cheiro; cresce na lenda e quebra no passado; piano na vitoria triste, nas estacoes, no fim do anel e na decisao; termina no mesmo volume em que comeca"""
    a=lambda c,*k:S[c][0]+em(c,*k);f=lambda c:S[c][0];z=lambda c:sum(S[c])
    T=[(0,.44),(1.2,.42),(1.34,.16),(1.78,.40),(z('nao-passa')-.2,.30),(f('tumulo')+.4,.20),(a('tumulo','aconteceu')-.2,.20),(a('tumulo','aconteceu')+.3,.10),(z('tumulo'),.16),(f('cheiro')+.2,.34),(a('cheiro','chegou'),.16),(a('cheiro','cheirou'),.05),(z('cheiro'),.12),(f('lembra-de-mim')+.3,.20),(a('lembra-de-mim','veio')-.2,.24),(a('lembra-de-mim','veio')+.2,.42),(a('lembra-de-mim','por'),.18),(z('lembra-de-mim'),.18),(f('lenda')+.3,.28),(a('lenda','um'),.38),(z('lenda')-.1,.44),(f('passado')+.3,.38),(a('passado','centenas')+.5,.38),(a('passado','centenas')+.75,.08),(a('passado','vivo'),.20),(a('passado','tomado'),.30),(a('passado','atacando'),.44),(a('passado','lenda')-.2,.14),(z('passado'),.14),(f('venci')+.1,.44),(a('venci','venci')+.2,.40),(a('venci','foi')-.1,.0),(f('filhote')-.1,.0)]
    T+=[(f('filhote')+.6,.20),(a('filhote','atrás'),.16),(a('filhote','filhote')-.3,.24),(z('filhote'),.28),(f('escudo')+.5,.22),(a('escudo','na')-.2,.20),(a('escudo','na')+.3,.0),(z('escudo')-.2,.0),(f('juntos')+.15,.44),(a('juntos','pequeno'),.36),(a('juntos','monstro'),.26),(a('juntos','voltou')+.1,.46),(z('juntos'),.46),(f('fama')+.4,.34),(a('fama','por'),.22),(z('fama')-.1,.10),(f('estacoes')+.2,.0),(z('estacoes')-.1,.0),(f('o-anel')+.5,.24),(a('o-anel','dono'),.28),(a('o-anel','jogo'),.20),(a('o-anel','proteger'),.24),(a('o-anel','ele',2)-.1,.0),(z('o-anel')-.2,.0),(f('risco')+.5,.18),(a('risco','então'),.22),(z('risco'),.26),(f('tanto-faz')+.4,.20),(z('tanto-faz'),.20),(f('decisao')+.3,.28),(a('decisao','vai')-.3,.26),(a('decisao','vai')+.2,.0),(a('decisao','ladrão'),.0),(tot-1.6,.30),(tot-.6,.44),(tot,.44)]
    P=lambda d:[(0,.0),(.5,.34),(max(.6,d-1.1),.38),(d,.0)];p=[(a('venci','foi')-.25,z('venci')+.5),(a('escudo','na')-.1,z('escudo')+.1),(f('estacoes')-.2,z('estacoes')+.2),(a('o-anel','ele',2)-.3,z('o-anel')+.5),(a('decisao','vai')-.1,a('decisao','ladrão')+1.0)]
    return sorted(T,key=lambda k:k[0]),[(0,0),(tot,0)],[(x,min(y,x+14.6),P(min(y,x+14.6)-x)) for x,y in p],.03
DESC={'nao-passa':'na clareira, o lobo gigante varre a tela com a espada na boca por cima do Donecker agachado, a pata falha, ele desaba e se levanta tremendo apoiado na lamina; NAO PASSA em pedra atras dele',
 'tumulo':'ele entra na clareira de costas, o anel brilha na pedra, e o morro escuro atras do tumulo abre os olhos e fica de pe',
 'cheiro':'a pata gigante cai do lado e ele tomba; o focinho para a um palmo do rosto, a orelha abaixa e ele estende a mao sem encostar',
 'lembra-de-mim':'silhueta uivando contra a lua; o lobo olha para ele, olha para a espada fincada, puxa devagar e vem correndo; rosto dele',
 'lenda':'um vitral acende por partes: o lobo, o cavaleiro de capa azul e a luz na espada; um bardo toca e ele aplaude; texto DARK SOULS',
 'passado':'uma mao escura sai de um rasgo e puxa ele; o vitral apaga ao contrario e quebra; nas ruinas de dia o Artorias se vira, o braco balanca solto, e ataca o chao',
 'venci':'as duas espadas travadas com faiscas; depois, a espada fincada com a capa azul e ele de joelhos',
 'filhote':'a mao atravessa a parede falsa; sombras de olhos brancos cercam uma redoma azul, se afastam, e o filhote mostra os dentinhos',
 'escudo':'a camera desce da luz ate o escudo; na lembranca o Artorias finca o escudo, passa a mao no filhote e some no escuro',
 'juntos':'ele varre as sombras num giro; o filhote cheira a mao e some num salto; o monstro de chifres abre os olhos vermelhos; o filhote cai do lado dele',
 'fama':'os dois posam para o vitral, o pintor cobre tudo de azul e pinta o Artorias por cima; eles se olham',
 'estacoes':'camera parada no tumulo: neve, flores, chuva e folhas, e o filhote cresce ate nao caber no quadro; passos, e a cabeca dele levanta',
 'o-anel':'o anel gigante gira e por dentro do aro aparece o Artorias entrando no escuro; a pata cobre o anel; duas sombras atras do lobo, e uma se apaga',
 'risco':'ele abaixa a espada; da um passo ate o anel; o lobo vem mancando, cai, levanta e volta para a frente do tumulo, riscando o chao com a lamina',
 'tanto-faz':'bifurcacao na floresta: a esquerda a lua e o tumulo, a direita a gruta com a luz azul e o filhote',
 'decisao':'ele ajeita o chapeu e desce pela direita; o filhote cheira a mao e abaixa a orelha; a luz azul vira a lua e a cena termina no primeiro quadro do gancho'}
MOMENTO={'nao-passa':{'consegue':'a espada varre a tela','ficar':'a pata falha e ele desaba','pé':'NAO PASSA bate atras dele','mesmo':'comeca a se levantar apoiado na espada','deixa':'a camera chega perto'},
 'tumulo':{'anel':'corta para o anel','tá':'o anel brilha','só':'corta para ele diante da pedra','aconteceu':'o morro abre os olhos','coisa':'rosnado baixo','minha':'passo pesado do lobo de pe','não':'o lobo fica de pe'},
 'cheiro':{'derrubou':'ele cai de costas','chegou':'corta: o focinho entra','bem':'som da bufada','perto':'para a um palmo','me_1':'puxa o ar para cheirar','cheirou':'o chapeu balanca com o ar','aí':'corta para os olhos do lobo','mudou':'a orelha abaixa','ele_1':'ele estende a mao'},
 'lembra-de-mim':{'uivou':'silhueta contra a lua','pegou':'corta: olha para a espada','espada':'puxa a espada','veio':'vem correndo','jeito':'som do bote','por':'corta para o rosto dele','alguém':'coracao bate','querer':'coracao bate mais forte','lembra':'o rosto fica triste'},
 'lenda':{'sif':'o lobo acende','dark':'texto DARK SOULS','artorias':'o cavaleiro acende','um':'corta para o bardo e as palmas','entrou':'a nuvem acende','venceu':'luz na ponta da espada'},
 'passado':{'puxou':'a mao leva ele para o rasgo','centenas':'o vitral apaga e quebra','encontrei':'corta para as ruinas','vivo':'o Artorias se vira','braço':'corta para o braco solto','quebrado':'som de corrente','tomado':'a fumaca cresce','pela':'som dos olhos acendendo','atacando':'ele bate a espada no chao','lenda':'corta para os dois parados','perdeu':'a cabeca dele baixa'},
 'venci':{'salvar':'as espadas travadas','eu':'ele empurra','venci':'som do golpe final','foi':'corta para a espada fincada com a capa'},
 'filhote':{'parede':'ele encosta a mao','parede_1':'a mao atravessa e a parede some','atrás':'corta para as sombras','monte':'lamento baixo','sombras':'sopro','dentro':'elas se afastam','filhote':'corta para o filhote'},
 'escudo':{'luz':'a camera desce','escudo':'o escudo inteiro','na':'corta para a lembranca: finca o escudo','largou':'a mao na cabeca do filhote','única':'som suave de brilho','deixou':'ele vai embora para o escuro'},
 'juntos':{'acabei':'o giro da espada','pequeno':'corta: o filhote cheira a mao','escapou':'o salto','quando':'corta para o fundo do abismo','monstro':'os olhos vermelhos abrem','adivinha':'corta para ele de frente','voltou':'o filhote cai do lado dele'},
 'fama':{'venceu':'os dois posam','e':'a tinta azul desce','artorias':'o Artorias aparece por cima','por':'corta: os dois se olham','bem':'ganido do filhote'},
 'estacoes':{'séculos':'neve','filhote':'flores','gigante':'chuva','ali':'folhas','chegou':'passos; ele levanta a cabeca','alguém':'a cabeca ja esta erguida, rosnado baixo','levar':'vira a cabeca para quem chega','anel':'o Donecker entra andando pela esquerda','era':'os dois frente a frente'},
 'o-anel':{'serve':'o anel gira','entrar':'a escuridao aparece por dentro do aro','dono':'o Artorias some','jogo':'corta para o anel na grama','nunca':'a pata cobre o anel','luta':'a camera sobe ate o rosto','mas':'corta: as duas sombras sobem','ele_2':'olha para a sombra do Artorias','amigo':'a sombra do Artorias se apaga','dentro':'a sombra acaba de sumir','não':'corta para os olhos dele','perder':'coracao bate','outro':'ganido baixo'},
 'risco':{'poupar':'abaixa a espada e recua','sem':'corta: um passo ate o anel','anel':'o anel brilha','jogo':'os passos param','então':'corta: o lobo vem mancando','manca':'passos tortos, a espada arrasta','cai':'ele desaba','levanta':'fica de pe','volta':'volta para a frente do tumulo','frente':'parado entre os dois'},
 'tanto-faz':{'detalhe':'os dois caminhos','ele':'corta para a luz azul','reconhece':'a orelha do filhote abaixa','filhote':'som de brilho','se_1':'corta para o tumulo','você_1':'os passos param','estranho':'os olhos do lobo acendem','luta':'corta para o rosto dele','dói':'os passos param','menos':'quase vai, e olha para o outro lado'},
 'decisao':{'comecei':'ajeita o chapeu','antes':'corta: desce pela direita','filhote':'os passos somem','vai':'corta: o filhote cheira a mao','doer':'sopro do cheiro','mais':'a orelha abaixa','mas':'corta para os dois','achando':'o sorriso triste','ladrão_fim':'a luz azul cresce e vira a lua'}}
CORTE=.35
