"""Dark Souls 3: a promessa do Cebolão (productions/dark-souls-3-cebolao)"""
import pecas,cv2
from truques import *
from duelo import chapeu,letras,microfone
from gigantes import poeirao,colosso,g_pe,g_anda,g_senta,chave
from objetos import bate,faiscas
from pistas import etiqueta
from povo import corre,luzt,rumo,chama,lampiao,morador,aventureiro,vive,faz
from lugares import chao,praca
from catarina import *
from siegward import *
from siegward import _canecao
from truques import _texto
from moderno import balao_fala,quarto,na_tv,nota_musical
from cenas.dark_souls_cebola import J_,FILL,kav,nk,k_sentado,Y_S,pe,flash,claro,masmorra_c,tochas_m,cebola_,ceu_c,cabe
from cenas.dark_souls_patches import no_tronco,som_,loja_p
from cenas.dark_souls_2_elevador import dk
G.update(
 frio_c=dict(sun=(.45,.72,.50),sunc=(.30,.42,.74,.7),amb=((.034,.042,.070),(.075,.10,.17)),fog=((.050,.070,.125),.0105,(.014,.020,.048),.9),expo=1.34,bloom=.55),
 ash_f=dict(sun=(.30,.85,.40),sunc=(.46,.52,.68,.7),amb=((.060,.064,.085),(.13,.14,.185)),fog=((.085,.098,.14),.0070,(.022,.026,.046),.9),expo=1.34,bloom=.5),
 lembra=dict(sun=(-.5,.55,.6),sunc=(1.30,.92,.52,.8),amb=((.13,.10,.08),(.21,.175,.16)),fog=((.66,.40,.20),.0062,(.20,.12,.11),.95),expo=1.20,bloom=.6),
 trono=dict(sun=(-.35,.75,.55),sunc=(.34,.40,.58,.7),amb=((.042,.046,.070),(.10,.112,.165)),fog=((.055,.066,.105),.0060,(.016,.018,.034),.9),expo=1.36,bloom=.6))
def clima(a,b,k):
    """mistura dois climas de G"""
    f=lambda x,y:tuple(f(p,q) for p,q in zip(x,y)) if isinstance(x,tuple) else x*(1-k)+y*k;A,B=[x if isinstance(x,dict) else G[x] for x in(a,b)];return {n:f(A[n],B[n]) for n in A}
def traj(u,K):
    """ponto que passa por K=[(instante, ponto), ...] com partida e chegada suaves"""
    if u<=K[0][0]: return V(*K[0][1])
    for (a,p),(b,q) in zip(K,K[1:]):
        if u<b: return mix(p,q,sm((u-a)/(b-a)))
    return V(*K[-1][1])
def _segura(k,lado,P,pul):
    k['hand']=((lado,P),)+tuple(k.get('hand',()));k['maos']={**{'L':'solta','R':'solta'},**k.get('maos',{}),lado:'segurar'};k['pulso']={**k.get('pulso',{}),lado:pul};return k
def kc(pose,o,yaw,t,C,lado='R',h=(1,0,0),s=1.35,espuma=1,Rc=None,**k):
    """o cavaleiro com o canecao: C e o centro da caneca no mundo, h a direcao da caneca para a mao"""
    _segura(k,lado,nk(pose,V(*C)+NZ(h)*.72*s,o,yaw),pulso_c(h,yaw));k.setdefault('espada',None);k.setdefault('escudo',None);q,I_=kav(pose,o,yaw,t,**k);return J_(q,canecao(I_['mao'][lado],h,s,espuma,Rc)),I_
def dc(pose,face,o,yaw,t,C,lado='L',h=(-1,0,0),s=1.,espuma=1,Rc=None,**k):
    """o Donecker com o canecao"""
    _segura(k,lado,no_tronco(pose,V(*C)+NZ(h)*.72*s,o,yaw),pulso_c(h,yaw));q,W=dk(pose,face,tuple(o),yaw,t,**k);return J_(q,canecao(palma(W,lado,.14)[0],h,s,espuma,Rc)),W
def caneca_chao(P,yaw=0,s=1.35,tomba=1.): return put(_canecao(0 if tomba>.5 else 1),V(*P)+V(0,(.60 if tomba>.5 else .64)*s,0),0,s,rot('y',yaw)@rot('x',88*tomba))
def espuma_(W,k=1.,seed=3):
    """a espuma que ficou no chapeu"""
    if k<=.02: return None
    r=np.random.default_rng(seed);R_,b=W['head'];m=M()
    for i in range(13): a=2.4*i;q=.95*math.sqrt(i/12);lathe(m,[(-.24,.16),(0,.36),(.22,.24),(.34,.05)],'x',srgb('#fff3d8')*r.uniform(.9,1.05),(q*math.sin(a),9.95-.25*q+r.uniform(0,.16),q*math.cos(a)-.1),seg=7)
    for a,l in((.3,1.0),(1.9,.7),(3.6,.9),(5.1,.6)): lathe(m,[(-l,.07),(0,.15)],'x',srgb('#fff3d8'),(1.05*math.sin(a),9.85,1.05*math.cos(a)),seg=6)
    q=static(m);return q[0]*V(1,1,1)@R_.T+b,q[1],q[2]
# ---------------------------------------------------------------- 1 o brinde (o gancho, que volta no fim)
@unico
def clareira():
    """parede velha de pedra atras, tronco comprido para sentar (altura Y_S) e cinza no chao"""
    semente(61);r=don.rng;m=M();blocos(m,-30,30,0,30,-9,'#6f6259',7,None,(1.7,2.5),(2.8,5.0));c=srgb('#6b4a33')
    for x in(-13,14):
        for k in range(12): box(m,(x,1.25+2.5*k,-8.2),(3.4,2.42,2.2),'x',srgb('#6a5d55')*r.uniform(.82,1.08))
    n=12
    for i in range(n):
        a,b=2*math.pi*i/n,2*math.pi*(i+1)/n
        for j in range(8): x0,x1=-7.5+2.1*j,-7.5+2.1*(j+1);P=lambda x,q:V(x,1.22+1.22*math.cos(q),-.3+1.22*math.sin(q));m.quad(P(x0,b),P(x1,b),P(x1,a),P(x0,a),c*r.uniform(.78,1.12),'x',v=.06)
    for s,x in((-1,-7.5),(1,9.3)): lathe(m,[(-.03,1.22),(.03,1.2)],'x',srgb('#c79a63'),(x,1.22,-.3),rot('z',90),seg=12);lathe(m,[(-.05,.7),(.05,.68)],'x',srgb('#a87a48'),(x,1.22,-.3),rot('z',90),seg=12)
    for x,z in((-6,4),(7,5),(6.2,-5),(-7.5,-4)): rock(m,(x,0,z),r.uniform(.6,1.2),'#5d5450')
    return join(forno(),static(m))
KG,DG,FG=V(1.35,0,.75),V(-2.75,0,.55),V(-.9,0,-4.6)
def gancho(u,som=1):
    """os quadros do gancho. u pode ser negativo: o fim do video chega aqui"""
    t=u+7;T1,T2,T3=1.20,2.36,em('brinde','só')-.05;fr=rampa(u,T3,T3+.9)
    # ---- o cavaleiro
    h=NZ(mix((.62,0,-.9),(1,0,-.12),rampa(u,.45,.95)));C=traj(u,[(-.7,(.2,5.8,3.4)),(-.05,(-.25,6.5,5.5)),(.50,(-.15,6.35,5.3)),(.92,(-.2,8.4,2.7)),(T1,(-1.35,6.25,3.3)),(1.42,(-1.2,6.5,3.3)),(1.80,(.55,7.35,3.3)),(2.3,(.55,7.35,3.3))]);br=rampa(u,1.52,1.86)
    ca=rampa(u,T2,T2+.38)**1.6;qu=.05*math.sin((u-T2-.38)*20)*math.exp(-6*max(0,u-T2-.38))*(u>T2+.38);rs=abs(math.sin(t*9.5))*(1-br);av=rampa(u,-.7,-.05)*(1-rampa(u,.5,.9));yw=-12+6*av+8*ca
    p=senta(t,2.0,spine=(4+20*av-14*br*(1-ca)+3*rs,10*av,(-56-4*math.sin(t*2.2)*.6)*(ca+qu)),head=(-12*(1-ca)-6*rs-14*br*(1-ca),-8*av,-16*ca));Rk=rot('z',-15*ca);o=KG+V(0,0,0);pv=V(1.3,2.5,0);o=KG+pv-Rk@pv
    solto=u>T2+.10
    if not solto: k,I_=kc(p,o,yw,t,C,'R',h,1.7,1 if br<.5 else 0,rot('x',-62*br) if br>.01 else None,hand=(('L',no_joelho(p,'L')),),pulso={'L':PJ['L']},R=Rk)
    else: k,I_=kav(p,o,yw,t,espada=None,escudo=None,hand=(('L',(1.9,4.3,1.9)),('R',(-.6,4.2,2.3))),maos='solta',R=Rk)
    # a caneca vazia cai e rola
    x=u-T2-.10;cx=None
    if solto: yq=max(.0,6.3-16*x*x-.6*x);cx=put(_canecao(0),V(.6-.9*min(x,1.1),yq+1.02,4.2+.5*min(x,1.)),0,1.7,rot('y',30)@rot('x',min(88,260*x))) if yq>0 else caneca_chao((.6-.9*min(x,1.1),0,4.2+.5*min(x,1.)),30,1.7)
    # ---- o Donecker
    x=u-T1;g=1-(1-min(1,max(0,x)/.80))**2;oD=mix(DG,(-2.35,0,5.0),g);pulo=1.5*math.sin(math.pi*min(1,max(0,x)/.62)) if x>0 else 0;ol=rampa(u,T3+.25,T3+.75);yD=22+360*g+ol*78
    if x<=0:
        pD=no_banco(t,Y_S,oD,22,1.65,.85,spine=(4+3*rs,10,0),head=(-5-4*rs,8,0));q,W=dc(pD,expr('feliz',ab=.35+.2*rs),oD,22,t,(-2.0,5.75,3.1) if u<.9 else mix((-2.0,5.75,3.1),(-2.15,6.1,3.25),rampa(u,.9,T1)),'L',(-.75,0,-.65),1.15,fala=False,hand=(('R',(-.95,3.9,1.9)),))
    else:
        w=min(1,x/.45);ab=math.sin(math.pi*min(1,x/.9));a=no_banco(t,Y_S,DG,22);b=no_piso(t,(oD[0],0,oD[2]),yD,2.75,1.0,spine=(-8+6*ol,0,0),head=(6-34*ol,34*ol,0));pD=pm(a,b,sm(w)) if w<1 else b
        q,W=dk(pD,'surpreso' if ol<.3 else expr('medo',ab=.25),(oD[0],pulo,oD[2]),yD,t,fala=False,wind=.25+ab,hand=(('L',mix((1.5,3.0,-.9),(3.0,6.6,.6),ab)),('R',mix((-1.5,3.0,-.9),(-3.0,6.6,.6),ab))),maos='aberta');q=J_(q,espuma_(W))
        cy=max(0,6.1+4*x-15*x*x);q=J_(q,put(_canecao(0),V(-2.9-2.2*min(x,.9),cy+.66,3.4+1.2*min(x,.9)),0,1.1,rot('y',50)@rot('x',min(88,400*x))))
    H=V(-1.75,6.4,3.3);g1=burst(H,u-T1,70,'#fff0cf',3,9,.20,.75);g2=burst(H+V(0,.4,0),u-T1,26,'#ffb84e',5,7,.12,.6)
    gotas=burst(C+V(0,1.1,.3),(u+.12)%.5,16,'#fff0cf',9,5,.13,.5) if u<.55 and u>-.3 else None
    if fr>.01: sy=yhorm(y_pe(t,bL=(-10,0,16),bR=(-10,0,-16)),(0,0,0),0,.20+.34*rampa(u,T3,em('brinde','descobrir')+.9),t);sb=som_(put(sy[0],(.8,-3.2,0)),-8.35,'#07070d')
    else: sb=None
    c1=rampa(u,.42,1.0);c2=rampa(u,2.0,2.75);eye=mix(mix((.55,6.5,13.4),(-.75,7.0,19.6),c1),(.85,8.5,34.5),c2);at=mix(mix((.45,6.15,0),(-.75,6.0,0),c1),(.85,7.7,-2),c2);f=1-.72*fr
    im=tela(J_(clareira(),bacia(tuple(FG)),fogueira(t,1.15*f,FG),k,q,cx,g1,g2,gotas,sb,poeirao((-2.35,0,5),u-T1-.60,22,4,.30,1.2,'#b8a590'),poeirao((3.8,0,1),u-T2-.38,20,5,.30,1.2,'#b8a590'),zzz(I_['cab']+V(-5.0,1.9,1.5),t,rampa(u,T2+.35,T2+.6),2.0),motes(t,26,(0,7,2),(14,13,10),8,'#ff9a40',.05,2.2)),eye,at,42,clima('forno','frio_c',fr) if fr>.01 else 'forno',[luzf(t,1.25*f,FG+V(0,0,1.2)),FILL(3,8,12,1.5*(1-.75*fr),17),FILL(-6,7,9,1.0*(1-.7*fr),14),FILL(2,11,2,1.0*fr,20,(.40,.55,.95))],t=t,shake=.5*flash(u-T1,.3)+.3*flash(u-T2-.38,.25))
    return im
def s_brinde(u,D,t): return gancho(u)
# ---------------------------------------------------------------- 2 feliz demais
@unico
def cinzas():
    """planicie de cinza com torres quebradas, arcos e fumaca no horizonte"""
    semente(62);r=don.rng;m=ground('#8b8884',150,50,6,.10,8);c='#77746f'
    for x,z,h,q,s_ in((-26,-44,30,4.2,3),(22,-52,42,4.6,4),(38,-66,34,5,7),(-44,-70,46,5.5,5),(6,-84,38,5,8)): torre(m,x,z,h,q,s_,c)
    for i in range(34): a=r.uniform(0,6.28);d=r.uniform(15,60);x,z=d*math.sin(a),-abs(d*math.cos(a))-3;rock(m,(x,0,z),r.uniform(.5,2.2),'#6c6864')
    for x in(-15,-9.5): 
        for k in range(5): box(m,(x,1.2+2.4*k,-19),(2.4,2.3,2.4),'x',srgb(c)*r.uniform(.8,1.1),rot('y',r.uniform(-5,5)))
    for k in range(5): a=math.pi*(k+.5)/6;box(m,(-12.25-3.0*math.cos(a),12.2+2.2*math.sin(a),-19),(2.0,1.8,2.2),'x',srgb(c)*r.uniform(.8,1.1),rot('z',math.degrees(a)-90))
    return static(m)
@unico
def topo_torre(): semente(63);m=M();torre(m,0,0,22,4.4,4,'#7d7973');return static(m)
def cai_torre(t0,u,o=(-12,0,-46)):
    """a torre do meio quebra e a parte de cima tomba"""
    x=max(0,u-t0);a=min(82,46*x*x);y=17-max(0,3.2*(x-.9))**2;m=M();semente(64);torre(m,0,0,17,4.8,4,'#77746f');q=put(static(m),o);tp=put(topo_torre(),V(*o)+V(4.5*(1-math.cos(math.radians(a))),max(-6,y),0),R=rot('z',-a));return J_(q,tp,poeirao(V(*o)+V(0,16,3),u-t0-.1,40,6,.8,2.8,'#a19c96',1.4),poeirao(V(*o)+V(18,0,4),u-t0-1.35,46,7,1.0,2.8,'#a19c96',1.6))
def pegadas_c(P,Q,n,y=.03,cor='#4c4846',s=1.):
    """pegadas pontudas, da armadura, de P ate Q"""
    m=M();P,Q=V(*P),V(*Q);d=NZ(Q-P);l=V(d[2],0,-d[0]);c=srgb(cor)
    for i in range(n):
        o=mix(P,Q,i/(n-1))+l*(.85 if i%2 else -.85)*s+V(0,y,0);a,b,g,h=o-d*1.1*s-l*.42*s,o-d*1.1*s+l*.42*s,o+d*.35*s+l*.62*s,o+d*.35*s-l*.62*s;m.quad(a,b,g,h,c,'x',v=.03);m.tri(h,g,o+d*1.75*s,c,'x')
    q=static(m);T=q[0];n_=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0])[:,1]<0;T[n_]=T[n_][:,::-1];return q
@unico
def _fiel():
    """estatua de um guerreiro de pedra num pedestal, com a mao estendida"""
    p=idle(0,armL=(0,0,6),spine=(0,0,0),head=(4,0,0));q,_=aventureiro('velho','guerreiro',p,'serio',(0,0,0),0,0,1.05,hand=(('R',(-.9,6.1,2.4)),),maos={'R':'punho','L':'solta'});q=tint(q,'#8f8f8b',1.,0.);semente(65);m=M();r=don.rng
    for k,(w,y,h) in enumerate(((5.4,.5,1.0),(4.4,1.6,1.3))): box(m,(0,y,0),(w,h,w),'x',srgb('#77757a')*r.uniform(.9,1.1))
    return join(static(m),put(q,(0,2.2,0)))
def s_feliz_demais(u,D,t):
    e=em_('feliz-demais');b1,b2,b3,b4=e('ri')-.12,e('brinda')-.10,e('dorme')-.55,e('mas')-.14;luz=[FILL(-5,9,12,1.0,18,(.80,.76,.70)),FILL(6,8,10,.7,15,(.80,.74,.66))]
    if u<b1:   # passeia no meio do fim do mundo
        ph=u*6.0;x=-4.6+1.75*u;zz=-1+.9*u;p=walk(ph,.95,head=(-10+3*math.sin(t*6),10*math.sin(t*1.4),4*math.sin(t*3)));k,I_=kc(p,(x,.05,zz),58,t,(x+1.6,5.7+.15*math.sin(ph*2),zz+2.6),'R',(-.8,0,-.3),1.25,hand=(),espada='costas',escudo='costas')
        return tela(J_(cinzas(),cai_torre(.55,u,(3,0,-46)),k,put(pegadas_c((-16,0,-7),(x-1.6,0,zz-.8),12),(0,0,0)),cinza(t,(0,9,0),110)),(x*.8+.9,6.2,23.5-1.0*u/b1),(x*.8+1.3,7.4,0),44,'ash',luz,t=t,shake=.18*flash(u-1.9,.6))
    if u<b2:   # a gargalhada
        k,_=kav(ri(t,1.2),(0,0,0),-8,t,hand=BARRIGA,pulso=PB,maos='aberta',espada=None,escudo=None);return tela(J_(cinzas(),k,cinza(t,(0,9,0),70)),(-.6,7.4,17.0),(-.1,7.3,0),42,'ash',luz,t=t)
    if u<b3:   # o brinde com a estatua
        x=u-b2;b=rampa(x,.10,.34)*(1-.5*rampa(x,.55,.9))+.5*rampa(x,1.35,1.55)*(1-rampa(x,1.75,2.0))*1.;of=V(-2.9,0,-.4);ok=V(2.4,0,.6);rs=rampa(x,.55,.8)*abs(math.sin(t*9.5));p=pe(idle(t,spine=(5-6*rs,-6,0),head=(-4-9*rs,-22*(1-rs),0)),ok,-52,.75)
        k,_=kc(p,ok,-52,t,mix((.9,6.1,2.6),(-.25,8.0,2.0),b),'R',(.8,0,.35),1.35,espada='costas',escudo='costas');cp=put(_canecao(0),(-1.35,8.15,1.75),0,1.2,rot('y',180));cp=tint(cp,'#8f8f8b',.9,0.)
        return tela(J_(cinzas(),put(_fiel(),of,48),cp,k,burst((-.75,8.9,1.95),x-.32,40,'#fff0cf',4,6,.13,.6),cinza(t,(0,9,0),80)),(-.2,7.4,23.0-.8*sm(x/(b3-b2))),(-.2,7.1,0),42,'ash',luz,t=t)
    if u<b4:   # o cochilo, com a torre caindo atras
        x=u-b3;of=V(-3.3,0,-.8);k,I_=k_sentado(t,(.9,0,1.6),-6,cai_=.9,h=1.0,p=dict(spine=(6,0,16)));m=M();box(m,(.9,.61,1.1),(6,1.22,3.4),'x',srgb('#77757a'));box(m,(-3.3,.5,-.8),(1,.9,1),'x',srgb('#77757a'))
        return tela(J_(cinzas(),static(m),put(_fiel(),of,48),cai_torre(b3-.5,u,(7,0,-44)),k,caneca_chao((3.9,0,3.6),40,1.35),zzz(I_['topo']+V(0,.4,0),t,1.,1.5),cinza(t,(0,9,0),90)),(-.1,6.8,23.0),(-.1,7.0,0),42,'ash',luz,t=t,shake=.16)
    # as pegadas que vao sempre para o mesmo lado
    x=u-b4;z=sm(x/(D-b4));vi=rampa(u,e('indo')-.05,e('indo')+.4);A,B=V(1.9,0,9),V(9.5,0,-62);p=pe(idle(t,spine=(3,0,0),head=(-2,24-70*vi,0)),(-2.5,0,2.6),150-46*vi,.8);q,_=dk(p,expr('curioso'),(-2.5,0,2.6),150-46*vi,t)
    kk,_=kav(walk(t*6,.9),mix(A,B,.80+.06*z),rumo(A,B),t,s=ST*1.0);fm=M();r=np.random.default_rng(5)
    for i in range(64):
        f=((i/64+t*.03)%1);a=r.uniform(-1,1);b=r.uniform(-1,1);w=(2.0+7.5*f)*(1-.35*max(0,f-.8)/.2);lathe(fm,[(-w*.8,w*.55),(-.1*w,w),(w*.55,w*.7),(w*.85,w*.15)],'x',mix(srgb('#3b3533'),srgb('#8c8a87'),min(1,f*1.25)),(13+10*f*f+a*(1+4.5*f),1+40*f**.9,-98+b*3),rot('y',60*a),seg=7)
    for i in range(7): x0=-9+7.4*i;spike(fm,(x0,-1,-92+2*(i%3)),(x0+1.5*(i%2),5.5+3.2*(i%3),-93),7.5,'x',srgb('#57514e'),5,.5)
    br=lum(static(fm),.16);gl=M();lathe(gl,[(-.5,15),(.2,13.5),(5.0,5),(8.0,1)],'x',srgb('#ff6a24'),(13,0,-97),seg=12);return tela(J_(cinzas(),pegadas_c(A,mix(A,B,.80),26),q,kk,br,lum(static(gl),1.1),motes(t,40,(13,10,-88),(26,22,4),6,'#ff8a3a',.30,3.0),cinza(t,(0,9,0),90)),(.1,8.2,23-1.4*z),(1.1,6.6,0),43,'ash',luz+[luzt(V(13,6,-88),t,3.0,2,34)],t=t)
# ---------------------------------------------------------------- 3 o poco
@unico
def poco_dentro():
    """o poco visto de dentro, em corte: a parede de tras em meia-lua, agua rasa no fundo e a boca la em cima (y=27)"""
    semente(66);r=don.rng;m=M();R_=6.4;c=srgb('#5f5d66')
    for k in range(15):
        for i in range(13): a=math.radians(-112+224*(i+.5*(k%2))/12);box(m,((R_+.6)*math.sin(a),.9+1.8*k,-(R_+.6)*math.cos(a)),(2.55,1.72,1.3),'x',c*r.uniform(.66,1.1)*(1 if k<13 else 1.25),rot('y',-math.degrees(a)))
    for i in range(16): a=r.uniform(-1.6,1.6);y=r.uniform(2,20);lathe(m,[(0,.9),(.14,.5)],'x',srgb('#56663c')*r.uniform(.7,1.1),(R_*.985*math.sin(a),y,-R_*.985*math.cos(a)),align(Y_,V(-math.sin(a),0,math.cos(a))),seg=6)
    n=26
    for i in range(n): a,b=2*math.pi*i/n,2*math.pi*(i+1)/n;m.tri(V(0,.35,0),V(R_*math.sin(a),.35,R_*math.cos(a)),V(R_*math.sin(b),.35,R_*math.cos(b)),srgb('#2c4650')*r.uniform(.85,1.2),'x')
    return static(m)
@unico
def poco_tubo():
    """o mesmo poco, redondo inteiro, para olhar de baixo para cima"""
    semente(67);r=don.rng;m=M();c=srgb('#5f5d66')
    for k in range(13):
        for i in range(16): a=2*math.pi*(i+.5*(k%2))/16;box(m,(5.6*math.sin(a),.9+1.8*k,5.6*math.cos(a)),(2.15,1.72,1.2),'x',c*r.uniform(.66,1.1),rot('y',math.degrees(a)))
    return static(m)
def s_ceroula(u,D,t):
    e=em_('ceroula');b1,b2=e('eu')-.12,e('quase')-.14
    if u<b1:   # o ladrao foge com a armadura no saco
        ph=u*11;x=-6.2+3.9*u;ol=rampa(u,e('roubaram')-.1,e('roubaram')+.25);q,I_=patches(corre(ph,.85,head=(-6,-52*ol,0)),'malandro',(x,.05,.4),84,t,sacola=1.25,vento=.5);R_,b=I_['W']['spine'];el=elmo_c();el=(el[0]@rot('x',-38).T*.80+V(-.1,8.15,-2.75),el[1]*1.25,el[2]);el=(el[0]@R_.T+b+V(x,.05,.4),el[1],el[2])
        es=put(escudo_c(),(0,0,0),0,.72,rot('y',150));es=((es[0]+V(1.15,7.7,-3.1))@R_.T+b+V(x,.05,.4),es[1]*1.2,es[2])
        return tela(J_(clareira_noite(),q,el,es,*[poeirao((x-1.6-1.3*i,0,.4),(u*1.1+i*.33)%1.,9,i,.14,1.,'#8d8a92') for i in range(3)],motes(t,24,(0,6,2),(16,10,8),5,'#dfe8ff',.05,1.0)),(x*.75+.6,6.4,21.5),(x*.75+.6,6.3,0),42,'sen_noite',[FILL(x+5,9,10,1.25,17,(.62,.72,1.0)),FILL(x-5,6,8,.8,12,(.95,.72,.45))],t=t)
    if u<b2:   # de dentro do poco: o Donecker se debruca com a lanterna
        x=u-b1;d=rampa(x,.05,.55);o=V(0,21.9-.2*d,-7.6);p=idle(t,spine=(70*d+4*math.sin(t*2)*d,0,0),head=(18*d,8*math.sin(t*1.7),0),thighL=(-8,0,0),thighR=(-8,0,0));lh=V(2.9,20.9-.2*math.sin(t*2),-2.6+.2*math.sin(t*1.7));q,W=dk(p,expr('curioso',ab=.18),tuple(o),0,t,fala=False,hand=(('L',no_tronco(p,lh+V(0,.3,0),o,0)),('R',(-1.9,4.4,2.0))),maos={'L':'punho','R':'aberta'},sem=('sword',));pl=palma(W,'L',.14)[0];lp=lampiao()
        m=M()
        for i in range(24): a,b=2*math.pi*i/24,2*math.pi*(i+1)/24;m.tri(V(0,60,-4),V(40*math.sin(b),60,-4+40*math.cos(b)),V(40*math.sin(a),60,-4+40*math.cos(a)),srgb('#3c4f86'),'x')
        return tela(J_(poco_tubo(),lum(static(m),.35),q,put(lp[0],pl+V(0,-.1,0),0,1.7),estrelas(.8)),(0,7.2,3.4),(0,20.6,-3.1),40,'sen_noite',[(0,16,2.5,.95,.72,.46,13),luzt(pl+V(0,-5,1.5),t,.55,4,12)],t=t)
    x=u-b2;z=sm(x/(D-b2));ac=math.sin(t*8.5)*rampa(x,.35,.6);cm=rampa(x,.1,.3);p=idle(t,spine=(3,0,2),head=(-16*cm,5*math.sin(t*2),6));q,I_=sem_armadura(p,(0,0,0),6,t,hand=(('R',(-2.35+.55*ac,8.1,1.0)),('L',(.30,4.0,2.62))),maos='aberta',pulso={'R':((.25*ac,1,0),(0,0,1)),'L':((-1,-.15,.1),(0,0,-1))})
    m=M();r=np.random.default_rng(3)
    for i in range(9): a=2*math.pi*i/9+.3;lathe(m,[(0,.55),(.16,.62),(.2,.3)],'x',srgb('#6b6a72'),(4.9*math.sin(a),.3,4.9*math.cos(a)-1.2),seg=6)
    an=M()
    for j in range(2):
        rr=1.3+((t*.8+j*.5)%1)*2.6
        for i in range(26): a,b=2*math.pi*i/26,2*math.pi*(i+1)/26;an.quad(V(rr*math.sin(a),.40,rr*math.cos(a)),V((rr+.12)*math.sin(a),.40,(rr+.12)*math.cos(a)),V((rr+.12)*math.sin(b),.40,(rr+.12)*math.cos(b)),V(rr*math.sin(b),.40,rr*math.cos(b)),srgb('#9fc4cc'),'x')
    return tela(J_(poco_dentro(),static(m),static(an),q,motes(t,26,(0,9,0),(9,16,7),5,'#ffe2a8',.05,-.5)),(0,8.0,23.5-2.2*z),(0,6.6,0),42,'masmorra',[(0,17,2.5,1.9,1.4,.85,16),FILL(-3,8,10,.62,14,(.95,.80,.58)),FILL(4,6,9,.7,12,(.55,.72,.95))],t=t,luz=[([V(-2.3,27,-1),V(2.3,27,-1),V(5.2,.4,1),V(-5.2,.4,1)],(1.,.86,.58),.15,.9)])
@unico
def clareira_noite():
    """estrada de noite, com muro baixo, arvores secas e lua"""
    semente(68);r=don.rng;m=ground('#4c5060',120,46,9,.12,8);c=srgb('#575a68')
    for i in range(26):
        for k in range(2): box(m,(-38+3.0*i+1.4*(k%2),.8+1.6*k,-7),(2.9,1.52,1.6),'x',c*r.uniform(.7,1.1))
    for x,z in((-22,-16),(-11,-20),(3,-15),(13,-21),(24,-17),(34,-22)):
        h=r.uniform(13,19);lathe(m,[(0,.9),(h*.5,.55),(h,.1)],'x',srgb('#2b2a33'),(x,0,z),eul(r.uniform(-5,5),0,r.uniform(-6,6)),seg=6)
        for j in range(7): y=h*r.uniform(.4,.92);a=r.uniform(0,6.28);spike(m,(x,y,z),(x+4*math.sin(a),y+r.uniform(1.5,3.5),z+2*math.cos(a)),.34,'x',srgb('#2b2a33'),4)
    l=M();lathe(l,[(-.1,4.2),(.1,4.2)],'x',srgb('#e9edff'),(9,20,-70),rot('x',90),seg=22);return join(static(m),lum(static(l),1.5))
# ---------------------------------------------------------------- 4 a plaquinha
@unico
def placa_peito(txt='SIEGWARD',cor='#a8743f'):
    """plaquinha de madeira pendurada no pescoco: centro na origem, frente para +z"""
    semente(70);m=M();box(m,(0,0,0),(4.3,1.35,.20),'x',srgb(cor));box(m,(0,0,-.03),(4.6,1.6,.16),'x',srgb(cor)*.62)
    for s in(-1,1): a,b=V(s*1.9,.6,-.05),V(s*.75,2.35,-1.0);d=b-a;box(m,(a+b)/2,(.13,np.linalg.norm(d),.13),'x',srgb('#d8bd8a'),align(Y_,d))
    return join(static(m),lum(put(_texto(txt,3.9,.95,'#fff0cc'),(0,0,.12)),.35))
def com_placa(txt,k=1.): return ((put(placa_peito(txt),(0,5.0,2.55),0,k,rot('x',-9)),'spine'),)
@unico
def caixote(w=5.4,h=1.5): semente(71);m=M();r=don.rng;[box(m,(0,h*(.17+.33*i),0),(w,h*.30,w*.8),'x',srgb('#8a5d3a')*r.uniform(.82,1.12)) for i in range(3)];[box(m,(s*w*.44,h/2,w*.41),(.5,h,.16),'x',srgb('#6d4629')) for s in(-1,1)];return static(m)
@unico
def banquinho(h=3.0): m=M();c=srgb('#8a5d3a');lathe(m,[(h-.35,1.35),(h,1.35)],'x',c*1.1,seg=12);[box(m,(.85*math.sin(a),h/2-.15,.85*math.cos(a)),(.28,h-.2,.28),'x',c*.8) for a in(.5,2.6,4.7)];return static(m)
def viajante_c(nome,traje,o,yaw,t,i,maos_=None,pose=None,caneca=None,face='feliz',**k):
    """gente da praca. caneca: (ponto no espaco do peito): levanta uma caneca na mao direita"""
    if caneca is not None: k.update(hand=(('R',caneca),),maos={'R':'segurar','L':'punho'},pulso={'R':((0,.25,1),(1,0,0))})
    q,I_=aventureiro(nome,traje,pose,face,o,yaw,t,k=i,**k)
    if caneca is not None: W=I_['W'];P=I_['g'](palma(W,'R',.14)[0]);q=J_(q,canecao(P,rot('y',yaw)@V(-1,0,0),1.05))
    return q
GENTE=(('jovem','ladino'),('mulher','cacador'),('ferreiro','guerreiro'),('moca','mago'),('velho','xama'))
def bandeira_br(w=5.2,h=3.5):
    m=M();box(m,(0,0,0),(w,h,.12),'x',srgb('#1f9a48'));y=srgb('#ffd028');a,b=w*.42,h*.40;m.quad(V(-a,0,.08),V(0,-b,.08),V(a,0,.08),V(0,b,.08),y,'x',v=0);lathe(m,[(0,h*.235),(.06,h*.235)],'x',srgb('#1f3f96'),(0,0,.09),rot('x',90),seg=18);box(m,(0,0,.18),(h*.44,.20,.03),'x',srgb('#f4f4ee'),rot('z',-9));return static(m)
def varal(x0,x1,y,z,n,t,cores=('#1f9a48','#ffd028'),cai=1.6):
    """varal de bandeirinhas de festa"""
    m=M();P=lambda f:V(mix(x0,x1,f),y-cai*4*f*(1-f),z)
    for i in range(n):
        a,b=P(i/n),P((i+1)/n);d=b-a;box(m,(a+b)/2,(.07,np.linalg.norm(d),.07),'x',srgb('#e9dfc8'),align(Y_,d));c=srgb(cores[i%len(cores)]);o=(a+b)/2;w=np.linalg.norm(d)*.42;s=.25*math.sin(t*3+i);m.tri(o+V(-w,0,.03),o+V(0,-1.5,.03+s),o+V(w,0,.03),c,'x');m.tri(o+V(w,0,-.03),o+V(0,-1.5,-.03+s),o+V(-w,0,-.03),c*.8,'x')
    return static(m)
def s_plaquinha(u,D,t):
    e=em_('plaquinha');b1,b2,b3,b4=e('mas')-.12,e('cebolão')-.42,e('causa')-.42,e('aqui')-.12;pr=praca();fl=[FILL(-5,10,14,.55,18,(1.0,.84,.62)),FILL(6,8,12,.35,16,(.9,.85,.8))]
    if u<b1:   # o nome de verdade
        x=u/b1;yw=-24+34*sm(x);k,_=kav(idle(t,spine=(1,0,0),head=(-4,8*math.sin(t*1.3),0)),(0,1.5,0),yw,t,hand=(('R',(-2.35,3.35,.8)),('L',(2.35,3.35,.8))),maos='punho',extra=com_placa('SIEGWARD'));return tela(J_(*pr,caixote(),k),(1.6-2.2*x,6.6,23.6-2.2*x),(0,8.0,0),42,'dia',fl,t=t)
    if u<b2:   # ninguem sabe quem e
        x=u-b1;L=[]
        for i,(o,yw) in enumerate((((.1,0,-3.4),-22),((2.5,0,-.9),-34),((5.0,0,-3.2),-40))):
            d=rampa(x,e('ninguém')-b1-.25+.14*i,e('ninguém')-b1+.1+.14*i);n,tr_=GENTE[i];L.append(aventureiro(n,tr_,vive(n,t,i,spine=(-3*d,0,0),head=(2,16*math.sin(t*6.5+i)*d,7*d),bob=.16*d),'curioso' if i!=2 else 'neutro',o,yw,t,k=i,hand=(('L',mix((1.5,3.6,.9),(2.25,5.3,1.35),d)),('R',mix((-1.5,3.6,.9),(-2.25,5.3,1.35),d))),maos='aberta',pulso={'L':((.9,.05,.5),(0,1,.15),d),'R':((-.9,.05,.5),(0,1,.15),d)})[0])
            if d>.05: L.append(put(lum(letras('?',1.7,.3,'#ffd76a'),.7),V(*o)+V(0,11.2+.2*math.sin(t*3+i),0),0,d))
        oD=V(-3.5,0,1.4);p=pe(idle(t,spine=(5,0,0),head=(-4,-8,0)),oD,48,.75);q,_=dk(p,None,oD,48,t,hand=(('R',(-.55,5.9,2.5)),('L',(1.3,4.2,1.5))),maos={'R':'aberta','L':'solta'},pulso={'R':((.2,.5,1),(.3,1,-.3))});by=V(-.9,13.6,1.2);bl=put(balao_fala(7.6,2.3),by,0,min(1,rampa(x,.15,.35)*1.0)) if x>.15 else None;tx=put(_texto('SIEGWARD',6.6,1.35,'#8f2a20'),by+V(0,0,.25),0,rampa(x,.15,.35)) if x>.17 else None
        return tela(J_(*pr,q,*L,bl,tx),(.2,7.8,27.5),(.3,7.7,0),42,'dia',fl,t=t)
    if u<b3:   # Cebolao, todo mundo sabe
        x=u-b2;h=e('cebolão')-b2;pu=1+.45*flash(x-h,.35);vb=rampa(x,h-.05,h+.2);rs=abs(math.sin(t*9.5));k,_=kc(ri(t,1.*vb,bob=.0),(0,1.5,-1.0),0,t,(-1.9,9.6+1.0*vb+.4*rs*vb,1.9),'R',(.8,0,-.5),1.4,espada='costas',escudo='costas',hand=(('L',(1.35,4.75,2.05)),),pulso={'L':PB['L']},extra=com_placa('CEBOLÃO' if x>h else 'SIEGWARD',pu));L=[]
        for i,(o,yw) in enumerate((((-3.9,0,1.9),38),((4.0,0,2.1),-38),((-4.9,0,-2.6),30),((5.0,0,-2.8),-30),((2.5,0,-4.6),-14))):
            b=abs(math.sin(t*7.5+i*1.1))*vb;n,tr_=GENTE[i];L.append(viajante_c(n,tr_,V(*o)+V(0,.9*b,0),yw,t,i,pose=vive(n,t,i,spine=(-4,0,0),head=(-10,0,0)),caneca=(-1.25,6.1+2.3*vb+.3*b,1.7)))
        return tela(J_(*pr,caixote(),k,*L,burst((0,13.5,0),x-h,60,'#ffd24a',7,10,.20,.9)),(-.1,6.8,25.2-1.0*rampa(x,h,h+.6)),(0,7.9,0),42,'dia',fl,t=t,shake=.25*flash(x-h,.3))
    if u<b4:   # a cebola de verdade ao lado
        x=u-b3;z=rampa(x,.1,b4-b3);ok=V(1.9,0,-.3);bb=.06*math.sin(t*5);p=pe(idle(t,spine=(16,-14,3),head=(12,-20,4)),ok,-28,.8);C=V(-2.0,3.0,1.2);tp=C+V(0,3.6,0);k,_=kav(p,ok,-28,t,hand=(('R',nk(p,tp+V(.75,.28+.18*abs(math.sin(t*5)),.1),ok,-28)),('L',(1.5,4.4,1.9))),maos={'R':'aberta','L':'solta'},pulso={'R':((-.6,-.1,1),(0,-1,0)),'L':PB['L']},espada='costas',escudo='costas')
        oD=V(-4.6,0,-2.2);pD=pe(idle(t,head=(2,10+8*math.sin(t*2),6)),oD,38,.75);q,_=dk(pD,None,oD,38,t,hand=(('L',(1.3,5.3,2.1)),('R',(-.35,6.6,1.9))),maos={'L':'aberta','R':'solta'},pulso={'L':((.3,.1,1),(0,1,0))});ce=put(cebola_(),C+V(0,1.5,0),-20,1.62)
        return tela(J_(*pr,put(banquinho(),(C[0],0,C[2])),ce,k,q),mix((-.6,7.6,22.0),(-.3,7.2,18.6),z),mix((-.4,6.9,0),(-.3,7.0,0),z),41,'dia',fl,t=t)
    # no Brasil: amigos na frente da televisao
    x=u-b4;z=sm(x/(D-b4));g=rampa(x,e('chama')-b4-.1,e('chama')-b4+.25);L=[]
    def tv(): k,_=kav(ri(t+1),(0,0,0),-6,t,hand=BARRIGA,pulso=PB,maos='aberta',espada=None,escudo=None);return tela(J_(forno(),ceu_c(t),k),(-.3,6.9,17.5),(0,6.6,0),42,'aurora_c',[FILL(-4,8,11,1.7,16)],t=t)
    for i,(n,o,yw) in enumerate((('jogador',(-3.7,0,3.4),58),('prog5',(.2,0,1.2),196),('prog2',(3.7,0,3.2),214))):
        b=abs(math.sin(t*8+i*1.3))*g;L.append(morador(n,vive(n,t,i,spine=(-3,0,0),head=(-8,(28,-10,-34)[i],0)),'feliz',V(*o)+V(0,.8*b,0),yw,t,k=i,hand=(('L',mix((1.3,4.6,1.7),(2.1,8.6+.5*b,.5),g)),('R',mix((-1.3,4.6,1.7),(-2.1,8.6+.5*b,.5),g))),maos=('punho','aberta','punho')[i]));Q,Iq=L[-1];L[-1]=Q
        if i==1: bq=put(bandeira_br(3.1,2.2),(0,5.1,-1.62),180);Wa,Wb=Iq['W']['spine'];L.append((Iq['g'](bq[0]@Wa.T+Wb),bq[1],bq[2]))
    by=V(.2,17.9,1.5);bs=rampa(x,e('chama')-b4,e('chama')-b4+.16)*(1+.10*flash(x-e('chama')+b4-.16,.3))
    return tela(J_(quarto(),(lambda q:(q[0],np.clip(q[1]*1.7,0,1),q[2]*1.25))(na_tv(tv)),*L,varal(-15,15,23.6,-7.6,20,t),varal(-16,13,21.6,-4.5,18,t+2,('#ffd028','#1f9a48','#2f5fc0'),1.1),*( [put(balao_fala(9.0,2.7),by,0,bs),put(_texto('CEBOLÃO!',7.9,1.6,'#8f2a20'),by+V(0,0,.25),0,bs)] if bs>.04 else [])),(-.3+.4*z,10.6,29.5-1.6*z),(0,10.9,-2),43,'cara',[(0,13,-3,1.0,.95,.85,13),FILL(-6,13,13,2.6,22,(1.0,.80,.55)),FILL(7,12,12,1.5,20,(1.0,.84,.66))],t=t)
# ---------------------------------------------------------------- 5 os dois
ROXO_C=('#8a63b8',.62)
@unico
def duas_portas():
    """fundo de feira: lona listrada com duas portas iguais, 1 e 3, e assoalho"""
    semente(73);m=M();r=don.rng
    for i in range(-12,13):
        c=srgb('#8c3a2a') if i%2 else srgb('#d2bd90');x=i*1.7
        for y0,y1 in((0,13.6),(13.6,26)):
            if y0==0 and 1.5<abs(x)<5.0: continue
            m.quad(V(x-.85,y0,-5+.25*(i%2)),V(x+.85,y0,-5-.25*(i%2)),V(x+.85,y1,-5-.25*(i%2)),V(x-.85,y1,-5+.25*(i%2)),c*r.uniform(.85,1.05),'x')
    for i in range(-16,17): box(m,(i*1.5,-.15,2),(1.44,.3,26),'x',srgb('#7a5236')*r.uniform(.8,1.12))
    for s in(-1,1):
        x=s*3.25;md=srgb('#9a6a3c')
        for q in(-1,1): box(m,(x+q*2.15,6.8,-4.7),(.55,13.6,.7),'x',md)
        box(m,(x,13.5,-4.7),(5.4,.7,.8),'x',md*1.1);box(m,(x,6.5,-8.4),(4.6,13.6,.2),'x',srgb('#1a1218'));box(m,(x,15.3,-4.4),(2.6,2.6,.35),'x',srgb('#3a2018'));L_=lathe(m,[(0,1.55),(.25,1.5)],'x',srgb('#e0a63c'),(x,15.3,-4.3),rot('x',90),seg=16)
    a=[put(lum(letras(n,1.9,.25,'#5a1f16'),.05),(s*3.25,14.35,-3.95)) for s,n in((-1,'1'),(1,'3'))];return join(static(m),*a)
def s_dois_ceboloes(u,D,t):
    e=em_('dois-ceboloes');T_=e('terra')-.12;A=e('armadura')-.10;R_=e('risada')-.12;b1,b2=e('dublador')-.50,e('mas')-.12;fl=[(-3.2,13,7,1.05,.80,.54,13),(3.2,13,7,1.05,.80,.54,13),FILL(0,5,13,.62,14,(.95,.78,.60))];cn=(0,7,0)
    def par(pf,xs=3.0,z0=.3,**kk):
        L=[]
        for s in(-1,1): p,o,yw,a=pf(s);L.append(kav(p,o,yw,t,cor=ROXO_C if s<0 else None,**{**dict(espada='costas',escudo='costas'),**a,**kk})[0])
        return L
    if u<b1:
        an=rampa(u,.15,1.35);fr_=rampa(u,e('aquele')-.1,e('aquele')+.35)*(1-rampa(u,T_-.25,T_+.1));tr_=rampa(u,T_,T_+.25);rs=rampa(u,R_,R_+.15);br=rampa(u,A,A+.18)
        def f(s):
            o=V(s*(3.1+.15*fr_),.02,mix(-7.2,.2,an)+(1.9*fr_ if s<0 else -.8*fr_));ph=u*7.5;w=(1-an)*min(1,1);yw=mix(0,-s*34,tr_*(1-.7*br)) if s else 0
            p=pm(walk(ph,.9),idle(t,spine=(1,0,0),head=(-3,-s*22*tr_*(1-br),0)),sm(min(1,an*1.15)));
            if an>.98: p=pe(p,o,yw,.8) if rs<.02 else pm(p,ri(t,1.1),rs)
            hb=(('R',mix((-1.75,3.5,.9),(-1.35,4.75,2.05),br)),('L',mix((1.75,3.5,.9),(1.35,4.75,2.05),br)));
            if fr_>.02 and s<0: hb=(('R',mix((-1.75,3.5,.9),(-2.3,8.3,1.2),fr_)),hb[1])
            return p,o,yw,dict(hand=hb,maos='aberta' if br>.5 else {'R':'aberta','L':'solta'},pulso=PB if br>.5 else {'R':((0,1,.1),(0,0,1),fr_*(s<0))})
        z=sm(u/b1);ex=-1.5*fr_;return tela(J_(duas_portas(),*par(f)),(ex,7.2,25.0-3.4*fr_),(ex*1.1,7.3,0),42,'forno',fl,t=t,cen=cn)
    if u<b2:   # o mesmo dublador: os dois no mesmo microfone
        x=u-b1;h=abs(math.sin(t*8.2));m=M();lathe(m,[(0,1.5),(.25,1.4),(.35,.2),(7.0,.15)],'x',srgb('#3a3338'),(0,0,2.4),seg=10)
        def f(s): o=V(s*3.35,.02,.5);yw=-s*48;p=pe(idle(t,spine=(13+3*h,0,0),head=(-7-9*h,0,0)),o,yw,.8);return p,o,yw,dict(hand=(('R',(-1.5,4.3,1.7)),('L',(1.5,4.3,1.7))),maos='solta')
        nt=[put(lum(nota_musical(i%2),.6),(s*(1.0+.5*i)+.2*math.sin(t*3+i),12.0+((t*1.5+i*.9)%3.2),2.0),0,.8) for i,s in enumerate((-1,1,-1,1))]
        return tela(J_(duas_portas(),static(m),put(microfone(),(0,7.6,2.4),0,1.15),*par(f),*nt),(0,8.6,17.6-.8*sm(x/(b2-b1))),(0,8.6,0),42,'forno',fl,t=t,cen=cn)
    x=u-b2;h=e('dois')-b2;et=[rampa(x,h-.30+.22*i,h-.08+.22*i) for i in(0,1)];vr=rampa(x,.0,.25)
    def f(s):
        i=0 if s<0 else 1;o=V(s*3.15,.02,1.0);p=pe(idle(t,head=(10*et[i],-s*16*(1-et[i]),0)),o,-s*6,.8);return p,o,-s*6,dict(hand=(('R',(-1.9,3.3,1.0)),('L',(1.9,3.3,1.0))),maos='punho',extra=((put(etiqueta('1' if s<0 else '3',2.3,1.0,'#c9b27c'),(0,6.0,2.35),0,1.15*et[i],rot('x',-8)),'spine'),) if et[i]>.03 else ())
    oD=V(0,2.7,-1.6);p=pe(idle(t,bob=.0,head=(0,14*math.sin(t*2.2)*(1-et[1]),0)),oD,0,.75);q,_=dk(p,None,oD,0,t,hand=(('R',mix((-1.3,4.4,1.5),(-2.0,5.2,2.0),et[0])),('L',mix((1.3,4.4,1.5),(2.0,5.2,2.0),et[1]))),maos='apontar')
    return tela(J_(duas_portas(),put(caixote(3.6,2.7),(0,0,-1.6)),*par(f),q),(0,8.0,25.4-.8*x),(0,7.6,0),42,'forno',fl,t=t,cen=cn)
# ---------------------------------------------------------------- 6 o elevador e o demonio
@unico
def poco_elev():
    """patamar de pedra na frente de um poco de elevador aberto (x de -1.4 a 6.4, atras de z=-2)"""
    semente(74);m=M();r=don.rng;c='#746a62';blocos(m,-22,22,0,34,-2.2,c,9,(-1.6,6.6,0,34),(1.8,2.6),(3.0,5.0));chao(m,-22,22,-1.4,24,'#7d7168',2.1,5,.18)
    for s,x in((-1,-2.0),(1,7.0)):
        for k in range(13): box(m,(x,1.3+2.6*k,-1.6),(1.6,2.5,1.9),'x',srgb('#83776c')*r.uniform(.85,1.1))
    for k in range(-5,13): 
        for i in range(4): box(m,(-.7+2.2*i,1.3+2.6*k,-10.4),(2.15,2.5,1.2),'x',srgb('#4b4650')*r.uniform(.75,1.1))
    for x in(-.9,5.9): box(m,(x,8,-9.5),(.4,60,.4),'x',srgb('#5b3d29'))
    for s in(-1,1): box(m,(2.5+s*5.0,8,-6),(.8,60,8),'x',srgb('#4b4650'))
    return static(m)
@unico
def plataforma():
    """a plataforma de madeira do elevador, com correntes; piso em y=0"""
    semente(75);m=M();r=don.rng
    for i in range(7): box(m,(-3.0+1.0*i,-.22,0),(.95,.44,6.0),'x',srgb('#8a5d3a')*r.uniform(.8,1.15))
    box(m,(0,-.6,2.6),(7.2,.5,.5),'x',srgb('#5b3d29'));box(m,(0,-.6,-2.6),(7.2,.5,.5),'x',srgb('#5b3d29'))
    for x in(-3.3,3.3):
        for z in(-2.6,):
            for k in range(28): box(m,(x,.3+1.0*k,z),(.16,.72,.34) if k%2 else (.34,.72,.16),'x',srgb('#7c7f86'))
    box(m,(0,.72,-.6),(3.4,1.44,2.6),'x',srgb('#7a5236'));return static(m)
def demonio_f(t,ab=0.,o=(0,0,0),s=.66,yaw=0):
    """o demonio de fogo: corpo de pedra em carvao com rachaduras acesas, chifres e labaredas"""
    b=math.sin(t*2);q,I_=colosso(g_pe(t,bL=(-22-58*ab,0,34+26*ab),bR=(-22-58*ab,0,-34-26*ab),fL=(-44+10*ab,0,0),fR=(-44+10*ab,0,0),tronco=(14-16*ab,3*b,0),cab=(-4+6*ab,0,0)),o,yaw,s,0,t,arv=False);q=carvao(q,1,t,3,.30,False,'#6a4634');m=M();g=I_['g'];H=srgb('#2a1b1a')
    for x in(-1,1):
        P=[g('cab',(x*1.4,33.0,2.2)),g('cab',(x*4.6,35.6,2.8)),g('cab',(x*6.0,39.6,4.4))]
        for a,c,w in((P[0],P[1],1.5),(P[1],P[2],1.1)): d=c-a;box(m,(a+c)/2,(w*s,np.linalg.norm(d)*1.12,w*s),'x',H*1.3,align(Y_,d),tap=(.62,.62))
    ol=M();[lathe(ol,[(-.3,.1),(0,.62),(.3,.1)],'x',srgb('#ffe27a'),g('cab',(x*1.35,31.2,5.6)),seg=7) for x in(-1,1)]
    F=[g('tronco',(x,28.6,-1.5)) for x in(-7.5,-5,5,7.5)]+[g('mL',(10,6,1)),g('mR',(-10,6,1))]
    return J_(q,static(m),lum(static(ol),3.2),fogo(np.repeat(np.array(F),7,0)+np.random.default_rng(4).normal(size=(42,3))*.6,t,1.45,4.2,1.2,5)),I_
def s_demonio(u,D,t):
    e=em_('demonio');b1,b2=e('depois')-.12,e('quando')-.34
    if u<b1:   # o elevador passa, e ele nem nota
        h=8.2*math.cos(2*math.pi*(u-.10)/2.45);ok=V(2.5,h,-5.9);o2=ok+V(0,0,1.5);p=senta(t,1.18,pe=1.7,head=(8,10*math.sin(t*.9),9),spine=(12,0,0));k,I_=kav(p,tuple(o2),-4,t,hand=(('R',(-.25,6.15,2.55)),('L',no_joelho(p,'L'))),maos={'R':'punho','L':'solta'},pulso={'R':((.3,1,.1),(0,0,-1)),'L':PJ['L']},espada=None,escudo=None)
        oD=V(-3.1,0,2.0);al=math.degrees(math.atan2(h+6-8,8.5));pD=pe(idle(t,spine=(3,0,0),head=(-al*.75,16,0)),oD,112,.75);q,_=dk(pD,None,oD,112,t)
        it=put(lum(letras('?',2.0,.3,'#ffd76a'),.8),I_['topo']+V(.3,.5+.2*math.sin(t*3),0))
        return tela(J_(poco_elev(),put(plataforma(),tuple(ok)),k,q,it,chama(V(-3.0,11,-.9),t,1.1,3)),(.2,7.6,25.5),(.7,7.4,0),42,'masmorra',[luzt(V(-3,11,.6),t,1.5,3,12),FILL(3,10,3,1.4,15),FILL(-5,7,12,1.0,14),(2.5,h+6,-1.5,1.2,.95,.65,9)],t=t)
    if u<b2:   # o demonio de fogo
        x=u-b1;hf=e('fogo')-b1;ab=rampa(x,.3,1.1)*(1-rampa(x,hf-.30,hf-.06));ph=u*13;zz=9.5-6.6*x;de,I_=demonio_f(t,ab,(0,0,-34),.72);pk=corre(ph*.92,.9);ok=V(2.5,.05,zz-1.2);k,Ik=kav(pk,tuple(ok),183,t,espada='mao',eixo=(-.25,1,.20),hand=(('R',(-1.9,7.4,1.4)),('L',(1.6,5.0,1.6))),escudo='costas');pD=corre(ph+1,1.);q,_=dk(pD,'bravo',(-2.2,.05,zz),177,t,wind=1.4,back=.8,fala=False,hand=(('R',(-1.3,7.9,1.2)),))
        im=tela(J_(cinzas(),de,k,q,motes(t,110,(0,12,-16),(34,30,26),8,'#ff8a30',.13,5,2.8,.6),poeirao((0,0,zz+1.5),.5+(x%1)*.3,26,int(t*5)%50,.3,2.0,'#6b4a40')),(.2,8.6,zz+23.5),(0,12.0,-12),47,'cova',[(0,24,-18,4.6,2.4,1.0,34),(0,8,-12,2.0,.85,.28,18),FILL(0,11,zz+15,1.1,18,(.95,.66,.48))],t=t,shake=.10+.5*flash(x-hf+.06,.4))
        return claro(im,.95*flash(x-hf+.10,.50)+.9*rampa(x,hf-.22,hf-.10)*(x<hf-.10),(255,214,140))
    x=u-b2;cs=e('brinde')-.06;h=e('cochilo')-.04;P0=V(-.35,6.35,3.0);b=rampa(u,cs-.55,cs+.02)*(1-.55*rampa(u,cs+.15,cs+.5));do=rampa(u,h,h+.35);ok,oD=V(1.95,0,.95),V(-2.35,0,.9)
    p=senta(t,2.0,spine=(6,-6*(1-do),30*do),head=(2+10*do,-14*(1-do),22*do));k,I_=kc(p,ok,-8,t,mix(mix((1.1,5.1,3.3),P0+V(.55,0,0),b),(.9,4.0,3.4),do),'R',(1,0,-.15),1.35,hand=(('L',no_joelho(p,'L')),),pulso={'L':PJ['L']});pD=no_banco(t,Y_S,oD,8,1.65,.85,spine=(5,4,-3*do),head=(-3,16-24*do,-3*do));q,_=dc(pD,'feliz' if do<.5 else expr('ironico'),oD,8,t,mix((-1.5,5.1,2.9),P0-V(.42,0,0),b),'L',(-1,0,-.25),1.1,hand=(('R',(-.95,3.9,1.9)),))
    m=M();semente(76);r=don.rng
    for i in range(7): box(m,(-6.0+2.0*i,Y_S/2,-.5),(1.95,Y_S*r.uniform(.96,1.0),3.0),'x',srgb('#4a3a38')*r.uniform(.8,1.1))
    for i in range(16): rock(m,(r.uniform(-11,11),0,r.uniform(-9,-3)),r.uniform(.9,2.6),'#33201c')
    br=carvao(static(m),.75,t,4,.16,False,'#3a2622');P=np.array([(-6.5,1.5,-6),(-4,1.2,-7.5),(5.5,1.4,-6.5),(8,1.4,-5.5)]);return claro(tela(J_(cinzas(),br,fogo(np.repeat(P,6,0)+np.random.default_rng(2).normal(size=(24,3))*.5,t,1.0,2.6,1.1,3),k,q,burst(P0+V(.1,.9,0),u-cs,46,'#fff0cf',5,7,.15,.6),zzz(I_['topo']+V(-.5,-.3,.6),t,rampa(u,h+.2,h+.45),1.1),poeirao((0,0,-7),.5+x*.9,40,3,.75,2.6,'#8a6a5c'),motes(t,50,(0,8,-2),(18,16,12),8,'#ff8a30',.07,2.0)),(0,7.0,23.2-.7*x),(-.1,6.3,0),41,'cova',[FILL(-4,9,12,1.5,16,(1.0,.72,.48)),FILL(5,7,11,1.2,15,(1.0,.66,.42)),(0,4,-5,2.0,.8,.25,12)],t=t),.95*flash(x,.35),(255,214,140))
# ---------------------------------------------------------------- 7 a barraquinha
@unico
def moeda(): m=M();lathe(m,[(0,.34),(.11,.34)],'x',srgb('#f2c14a'),seg=12);lathe(m,[(.11,.22),(.13,.22)],'x',srgb('#c98f2a'),seg=10);return static(m)
def armadura_vazia(o,yaw,t,s=ST*.86):
    """a armadura no cabide: pendurada numa trave, bracos soltos, sem ninguem dentro"""
    b=2.0*math.sin(t*1.4);k,I_=kav(dict(bob=0,spine=(0,0,b),head=(7,0,b),armL=(0,0,9),armR=(0,0,-9),foreL=(-6,0,0),foreR=(-6,0,0),thighL=(-2,0,2),thighR=(-2,0,-2),shinL=(4,0,0),shinR=(4,0,0),footL=(26,0,0),footR=(26,0,0)),o,yaw,t,s=s,espada=None,escudo=None,maos='solta');return k,I_
def s_barraquinha(u,D,t):
    e=em_('barraquinha');b1=e('joguei')-.16
    if u<b1:   # paga moeda por moeda
        ar,Ia=armadura_vazia((-.75,.15,-2.1),8,t,1.0);m=M();tp=Ia['topo'];box(m,(-.4,9.95,-2.3),(7.6,.26,.26),'x',srgb('#5b3d29'));ld=rampa(u,e('ladrão')-.15,e('ladrão')+.15);pP=idle(t,spine=(8,-10,0),head=(2-5*ld,-14+10*ld,4*ld));P_x=V(2.75,0,-1.1);g=abs(math.sin(t*5.5));pt,_=patches(pP,'malandro',tuple(P_x),-22,t,hand=(('R',(-.35,5.0+.12*g,2.1)),('L',(.35,4.9-.12*g,2.25))),maos='aberta',pulso={'R':((.3,.5,1),(1,0,0)),'L':((-.3,.5,1),(-1,0,0))})
        n=u/.44;i=int(n);f=n-i;B=V(-.2,3.99,1.35);L=[put(moeda(),B+V(.06*((j*7)%3-1),.13*j,.05*((j*5)%3-1))) for j in range(i)];oD=V(-3.65,0,3.5);yw=126;sol=f<.55;mp=mix(B+V(-.5,1.4+.13*i,.6),B+V(-1.9,1.1,1.5),sm(f*1.5-.6) if f>.4 else 1-sm(f/.4));pD=pe(idle(t,spine=(9,0,0),head=(3,18,0)),oD,yw,.75);q,W=dk(pD,None,oD,yw,t,hand=(('R',no_tronco(pD,mp,oD,yw)),),maos={'R':'pinca','L':'solta'},pulso={'R':((.35,-.35,1),(.2,-1,0))});gp=palma(W,'R',.14)[0]
        y0=B[1]+.13*i;L.append(put(moeda(),mix(gp,B+V(0,.13*i,0),min(1,(f/.5)**2)) if sol else gp+V(0,-.1,0)))
        tg=put(etiqueta('1 000',2.5,.8,'#cdb888'),Ia['sp']((.55,7.0,2.45)),8,.95)
        return tela(J_(clareira_noite(),loja_p(),ar,static(m),tg,pt,q,*L,put(lampiao()[0],(3.6,9.6,2.2),0,1.3)),(.5,8.0,25.2-.9*u/b1),(-.45,7.0,0),41,'sen_noite',[luzt(V(3.4,8.6,4.2),t,.62,2,12),FILL(-3,8,10,1.0,14,(1.0,.78,.52)),FILL(4,6,11,.8,13,(.60,.70,1.0))],t=t)
    # joga no poco, e a risada sobe
    x=u-b1;ou=e('ouvir')-b1-.1;ri_=e('risada')-b1-.05;Pw=V(2.0,0,-.4);oD=V(-2.3,0,1.2);yw=58;ar=rampa(x,.0,.16)*(1-rampa(x,.55,.9));es=rampa(x,ou-.15,ou+.2);so=rampa(x,ri_,ri_+.18);p=pe(idle(t,spine=(4+16*es+8*ar-14*so,0,0),head=(4+6*es-14*so,0,16*es*(1-so)),),oD,yw,.8)
    hd=(('R',mix(mix((-1.5,3.7,.8),(-.9,7.0,2.3),ar),(-1.55,7.75,.55),es)),('L',mix(mix((1.5,3.7,.8),(.9,6.6,2.5),ar),(1.2,4.3,1.5),es)));q,W=dk(p,expr('curioso') if es>.3 and so<.3 else 'feliz' if so>.3 else None,oD,yw,t,hand=hd,maos='aberta',wind=.25+1.2*so,sem=('hat',) if so>.05 else ())
    L=[]
    for i,(pc,t0,ss) in enumerate(((elmo_c(),.06,1.0),(escudo_c(),.28,.95))):
        y=x-t0
        if y<0: L.append(put(pc,V(-.6+.5*i,7.3-1.6*i,2.6-.4*i),20,ss));continue
        f=y/.50
        if f<1.6: c=mix((-.6+.5*i,7.3-1.6*i,2.6-.4*i),(2.0,2.2,-.4),min(1,f))+V(0,2.6*math.sin(math.pi*min(1,f)),0)-V(0,9*max(0,f-1),0);L.append(put(pc,c,0,ss*(1-.18*min(1,f)),rot('x',260*y)@rot('z',200*y*(1-2*i))))
    if so>.05: z_=x-ri_;hp=W['head'][0]@V(0,8.9,0)+W['head'][1];L.append(put(chapeu(),hp+V(-1.2*z_,6.2*z_-3.2*z_*z_,-.3*z_),R=rot('y',300*z_)@rot('z',28*math.sin(z_*6))))
    for i in range(3):
        f=(x-ri_)*1.15-.22*i
        if 0<f<1.5: L.append(put(lum(letras('HA',1.15,.24,'#ffd24a'),.9),Pw+V((-.9,.35,-.5)[i]*(.4+f)-.35,3.4+5.0*f,3.1),0,min(1,f*5)*(1-.6*max(0,f-1)*2)*(.95+.35*f),rot('z',(12,-10,4)[i])))
    vt=vento_e(Pw+V(0,1.6,0),(-.10,1,0),t,so*(1-rampa(x,ri_+1.0,ri_+1.5)),9.5,1.5,5,'#fff0c8')
    return tela(J_(cinzas(),put(poco_pedra(),tuple(Pw)),q,*L,vt),(.0,7.4,22.6-.8*rampa(x,ou-.2,ou+.4)),(-.1,7.1,0),42,'sen',[FILL(-5,9,12,1.0,16),FILL(5,8,11,.7,14)],t=t,shake=.16*so*(x<ri_+.8))
# ---------------------------------------------------------------- 8 a sopa
@unico
def cozinha():
    """cozinha de pedra da cidade congelada: janela com neve, prateleira, banco do Donecker; o caldeirao fica em CALD"""
    semente(80);m=M();r=don.rng;c='#6d6771';blocos(m,-20,20,0,28,-7,c,11,(-6.6,-2.6,7.2,13.6),(1.7,2.4),(2.6,4.6));chao(m,-20,20,-7,22,'#6b6268',2.3,6,.18)
    for x,w,y,h in((-4.6,4.9,6.95,.55),(-4.6,4.9,13.85,.55)): box(m,(x,y,-6.7),(w,h,1.5),'x',srgb('#857d86'))
    for x in(-5.27,-3.93): box(m,(x,10.4,-7.1),(.16,6.4,.16),'x',srgb('#2b2a30'))
    for y in(9.3,11.5): box(m,(-4.6,y,-7.1),(4.0,.16,.16),'x',srgb('#2b2a30'))
    for i in range(7): box(m,(-15+5*i,20,-3),(.9,1.1,14),'x',srgb('#4a3222'))
    for y in(9.0,12.2):
        box(m,(4.6,y,-6.1),(5.6,.28,1.7),'x',srgb('#6b452c'))
        for k in range(4): x=2.6+1.35*k;lathe(m,[(0,.42),(.5,.56),(1.0,.44),(1.25,.30)],'x',(srgb('#8a4a34'),srgb('#5e6a72'),srgb('#a78a56'))[(k+int(y))%3]*r.uniform(.8,1.1),(x,y+.14,-6.1),seg=9)
    for k in range(5): x=2.5+1.0*k;box(m,(x,15.9,-6.3),(.09,1.5,.09),'x',srgb('#7c7f86'));lathe(m,[(-.35,.10),(0,.42),(.3,.34)],'x',srgb('#7c7f86')*.9,(x,14.9,-6.3),rot('x',80),seg=8)
    for i in range(3): box(m,(-4.1+1.2*i,Y_S/2,-.1),(1.16,Y_S,2.4),'x',srgb('#6b452c')*r.uniform(.85,1.1))
    f=M();box(f,(-4.6,10.4,-8.6),(4.3,6.7,.1),'x',srgb('#5d7fb8'));return join(static(m),lum(static(f),.55),put(banquinho(Y_S),(3.15,0,.1)))
CALD=V(.35,0,2.0)
@unico
def caldeirao():
    """panelao de ferro em tres pes, com a sopa em y=3.15"""
    m=M();c=srgb('#35343b');lathe(m,[(1.0,.9),(1.35,1.55),(2.2,1.85),(3.0,1.68),(3.35,1.50)],'x',c,seg=14,cap=(1,0));lathe(m,[(3.30,1.72),(3.52,1.72)],'x',c*1.4,seg=14,cap=(0,0));lathe(m,[(3.1,1.52),(3.15,1.50)],'x',srgb('#d98a3c'),seg=14)
    for a in(.5,2.6,4.7): spike(m,(1.25*math.sin(a),1.5,1.25*math.cos(a)),(1.7*math.sin(a),0,1.7*math.cos(a)),.36,'x',c,5,1.)
    for x,z,q in((.5,.3,'#e8b85a'),(-.6,.5,'#c65a34'),(-.2,-.7,'#7f9a4a'),(.7,-.5,'#c65a34'),(-.9,-.3,'#e8b85a')): lathe(m,[(3.12,.24),(3.26,.16)],'x',srgb(q),(x,0,z),seg=6)
    return static(m)
@unico
def tigela_s(): m=M();c=srgb('#8a5d3a');lathe(m,[(-.42,.34),(-.30,.62),(.12,.84),(.30,.86)],'x',c,seg=12,cap=(1,0));lathe(m,[(.14,.76),(.18,.75)],'x',srgb('#d98a3c'),seg=12);return static(m)
def concha(H,tip):
    m=M();H,tip=V(*H),V(*tip);d=NZ(H-tip);a,b=tip,H+d*.9;box(m,(a+b)/2,(.17,np.linalg.norm(b-a),.17),'x',srgb('#b98a4a'),align(Y_,d));return static(m)
def vapor(P,t,k=1.,n=7,s=1.):
    """fios finos de vapor que sobem ondulando e somem"""
    m=M();c=srgb('#c9b39c')
    for i in range(n):
        a=i*2.4;r=.62*s*((i*37%10)/10);f=(t*.34+i/n)%1;y0=2.9*s*f;w=.075*s*k*math.sin(math.pi*f);q=lambda j:V(*P)+V(r*math.cos(a)+.20*s*math.sin((y0+.26*s*j)*2.1+a+t*1.3),y0+.26*s*j,r*math.sin(a))
        for j in range(6): e0,e1=w*math.sin(math.pi*j/6)+.004,w*math.sin(math.pi*(j+1)/6)+.004;A,B=q(j),q(j+1);x=V(1,0,0);m.quad(A-x*e0,A+x*e0,B+x*e1,B-x*e1,c,'x',v=.02)
    return lum(static(m),.42)
def s_sopa(u,D,t):
    e=em_('sopa');pa=e('parou')-.05;b2,b3=e('falou')-.14,e('aí')-.12;ok,oD,yk,yD=V(3.15,0,1.15),V(-2.95,0,.95),-34,32;S=V(CALD[0],3.15,CALD[2]);nv=motes(t,34,(-4.6,10.4,-7.9),(3.8,6.4,.8),7,'#f2f6ff',.11,-1.5,1.0,.3)
    lz=lambda k=1.:[(CALD[0],1.6,CALD[2]+1.4,2.0*k*(1+.1*math.sin(t*11)),.95*k,.30*k,8),FILL(-3,8,11,1.15*k,15,(1.0,.76,.50)),FILL(5,8,10,.9*k,14,(1.0,.76,.52)),(-4.6,10,-4.5,.55,.78,1.25,9)]
    base=[cozinha(),put(caldeirao(),tuple(CALD)),fogueira(t,.55,V(CALD[0],-.1,CALD[2])),nv]
    def dom(pose,face,lev=0.,**k):
        q,W=dk(pose,face,oD,yD,t,hand=(('L',(.86,4.55+1.5*lev,2.35)),('R',(-.86,4.55+1.5*lev,2.35))),maos='segurar',pulso={'L':((-.15,.15,1),(-1,.1,0)),'R':((.15,.15,1),(1,.1,0))},**k);a,_=palma(W,'L',.10);b,_=palma(W,'R',.10);Pt=(a+b)/2+V(0,.10,0);return J_(q,put(tigela_s(),Pt,yD,.95)),W
    def cav(pose,mexe=True,ang=0.,**k):
        H=S+V(1.45+.42*math.cos(ang),2.75,.10+.42*math.sin(ang));tip=S+V(.75*math.cos(ang),-.5,.75*math.sin(ang));q,I_=kav(pose,ok,yk,t,hand=(('R',nk(pose,H,ok,yk)),('L',no_joelho(pose,'L'))),maos={'R':'punho','L':'solta'},pulso={'R':((.5,-.15,1),(1,0,-.5)),'L':PJ['L']},espada=None,escudo=None,**k);Hm=I_['mao']['R'];return J_(q,concha(Hm,tip)),I_
    if u<b2:
        ang=4.2*min(u,pa);pd=rampa(u,pa,pa+.5);rs=abs(math.sin(t*9.5))*(1-rampa(u,pa-.25,pa))*rampa(u,e('sopa')-.3,e('sopa'));p=senta(t*(1-.0),2.0,spine=(9+2.5*rs,4,0),head=(4-9*rs+15*pd,-6-4*pd,3*math.sin(t*2)*(1-pd)));k,I_=cav(p,True,ang);go=rampa(u,.9,1.3)*(1-rampa(u,1.9,2.3));pD=no_banco(t,Y_S,oD,yD,1.65,.85,spine=(7,0,0),head=(5+10*go-3*pd,12*pd,0));q,_=dom(pD,None if pd<.5 else expr('curioso'),.75*go)
        z=sm(u/pa) if u<pa else 1;w=rampa(u,pa+.1,b2);return tela(J_(*base,k,q,vapor(S+V(0,.4,0),t,1.,9,1.)),mix(mix((-1.2,8.0,26.5),(.3,7.4,23.8),z),(1.6,7.2,19.0),w),mix(mix((-.3,7.9,0),(.45,6.4,0),z),(1.75,6.3,0),w),42,'masmorra',lz(1-.22*w),t=t)
    if u<b3:   # sem rir: so o elmo e a luz do fogo
        x=u-b2;lv=rampa(u,e('promessa')-.25,e('promessa')+.45);p=senta(t,2.0,spine=(11-4*lv,2,0),head=(20-22*lv,-10+4*lv,0));k,I_=cav(p,False,4.2*pa);c=I_['cab'];z=sm(x/(b3-b2));return tela(J_(*base,k,vapor(S+V(0,.4,0),t,.8,9,1.)),c+mix((-3.9,.1,11.2),(-3.2,-.3,9.6),z),c+V(-.35,-.55,0),40,'masmorra',lz(.80),t=t)
    x=u-b3;ds=rampa(u,e('desculpa')-.25,e('desculpa')+.05)*(1-rampa(u,e('desculpa')+.75,e('desculpa')+1.05));cs=e('brindou')+.02;br=rampa(u,cs-.60,cs)*(1-.5*rampa(u,cs+.12,cs+.4));so=rampa(u,e('dormiu')-.08,e('dormiu')+.28);P0=V(-.42,6.20,3.1);p=senta(t,2.0,cai_=.95*so,spine=(8+10*so,2,0));p['head']=(p['head'][0]-6*ds,-10*(1-so)+9*math.sin(t*9)*ds,p['head'][2]-8*ds)
    hL=mix(no_joelho(p,'L'),(2.30,8.55,.95),ds);k,I_=kc(p,ok,yk,t,mix(mix((1.9,5.3,3.5),P0+V(.62,0,0),br),(2.3,4.1,3.8),so),'R',(1,0,-.1),1.35,1,hand=(('L',hL),),pulso={'L':PJ['L']} if ds<.3 else {});pD=no_banco(t,Y_S,oD,yD,1.65,.85,spine=(6,0,0),head=(0-3*so,14*so,0));q,W=dom(pD,'feliz' if so<.5 else expr('serio'),1.35*br)
    return tela(J_(*base,k,q,vapor(S+V(0,.4,0),t,1.,9,1.),burst(P0+V(.2,.8,0),u-cs,36,'#fff0cf',5,6,.13,.6),zzz(I_['topo']+V(-1.5,.2,.4),t,rampa(u,e('dormiu')+.15,e('dormiu')+.4),1.1)),(.10,7.5,26.6-.7*x/(D-b3)),(.25,6.9,0),42,'masmorra',lz(1),t=t)
# ---------------------------------------------------------------- 9 a cela
@unico
def grade_c(w=4.5,h=12.):
    """grade de ferro em pe, do x=0 ao x=w, pe em y=0"""
    semente(81);m=M();c=srgb('#4a4c55');n=int(w/.72)
    for i in range(n+1): lathe(m,[(0,.14),(h,.14)],'x',c*don.rng.uniform(.85,1.15),(w*i/n,0,0),seg=6)
    for y in(.5,h*.45,h-.5): box(m,(w/2,y,0),(w+.3,.42,.30),'x',c*1.1)
    return static(m)
@unico
def prisao():
    semente(82);m=M();r=don.rng;blocos(m,-24,24,0,30,-1,'#5f6068',13,(-2.2,6.2,0,12.4),(1.8,2.5),(2.8,4.8));chao(m,-24,24,-11,24,'#5d5c64',2.3,8,.18);blocos(m,-4,8,0,14,-10.5,'#4b4c55',14,None,(1.8,2.5),(2.8,4.4))
    for s,x in((-1,-3.0),(1,7.0)):
        for k in range(6): box(m,(x,1.1+2.2*k,-5.5),(1.5,2.1,9),'x',srgb('#50515b')*r.uniform(.8,1.1))
    for k in range(6): box(m,(-2.6,1.1+2.2*k,-.7),(.9,2.1,1.3),'x',srgb('#74747c')*r.uniform(.85,1.1));box(m,(6.6,1.1+2.2*k,-.7),(.9,2.1,1.3),'x',srgb('#74747c')*r.uniform(.85,1.1))
    box(m,(2,12.9,-.7),(10.4,1.2,1.3),'x',srgb('#74747c'));box(m,(.6,Y_S/2,-7.2),(6.0,Y_S,2.6),'x',srgb('#57432f'))
    for i in range(40): x,z=r.uniform(-1.8,5.8),r.uniform(-9.5,-2);box(m,(x,.07,z),(r.uniform(.8,1.6),.06,.08),'x',srgb('#9a8350')*r.uniform(.7,1.1),rot('y',r.uniform(0,180)))
    return static(m)
@unico
def encruzilhada():
    """o fim do corredor: a direita a saida para o sol (x 1.2 a 6.4), a esquerda a escada que desce (x -6.4 a -1.2)"""
    semente(83);m=M();r=don.rng;c='#5f6068';blocos(m,-24,0,0,30,-7,c,15,(-6.4,-1.3,0,12.2),(1.8,2.5),(2.6,4.4));blocos(m,0,24,0,30,-7,c,16,(1.3,6.4,0,12.2),(1.8,2.5),(2.6,4.4));chao(m,-24,24,-7,24,'#5d5c64',2.3,8,.18)
    for x in(-6.9,-.85,.85,6.9):
        for k in range(6): box(m,(x,1.05+2.1*k,-6.6),(1.0,2.0,1.4),'x',srgb('#77777f')*r.uniform(.85,1.1))
    for x in(-3.87,3.87): box(m,(x,12.9,-6.6),(7.2,1.3,1.4),'x',srgb('#77777f'))
    for i in range(12):
        box(m,(-3.85,-.45-.85*i,-8.0-1.7*i),(5.3,.9,1.8),'x',srgb('#57565f')*(1-.04*i)*r.uniform(.9,1.1))
        for s in(-1,1): box(m,(-3.85+s*3.1,3-.85*i,-8.0-1.7*i),(1.0,20,1.75),'x',srgb('#4b4a53')*(1-.03*i)*r.uniform(.85,1.1))
    for s in(-1,1): box(m,(3.85+s*3.1,6,-10),(1.0,13,5.6),'x',srgb('#8a7a62'))
    for x0,x1,y0,y1 in((6.9,26,0,32),(-26,-6.9,0,32),(-7.2,7.2,13.4,32),(-.9,.9,0,13.5)): box(m,((x0+x1)/2,(y0+y1)/2,-8.1),(x1-x0,y1-y0,.3),'x',srgb('#3c3b42'))
    L=[static(m)]
    f=M();box(f,(16,10,-46),(34,44,.1),'x',srgb('#eeb566'));lathe(f,[(-.1,3.0),(.1,3.0)],'x',srgb('#fff6d8'),(8.6,15.5,-45.5),rot('x',90),seg=18);L.append(lum(static(f),.85));e_=M()
    for i in range(16): e_.quad(V(3.0-.0*i+.55*i*.35,.04,-8.-2.1*i),V(5.0+.55*i*.35,.04,-8.-2.1*i),V(5.0+.55*(i+1)*.35,.04,-10.-2.1*i),V(3.0+.55*(i+1)*.35,.04,-10.-2.1*i),srgb('#d6b67c')*r.uniform(.9,1.08),'x')
    gv=M();box(gv,(-5.0,-2,-30),(9,24,.1),'x',srgb('#d8481c'));L.append(lum(static(gv),.75));L.append(static(e_));return join(*L)
def s_cela(u,D,t):
    e=em_('cela');b1=e('mas')-.14;ab=e('abri')-.05
    if u<b1:
        x=u-ab;gira=rampa(u,ab-.55,ab-.10);op=rampa(u,ab,ab+.75);le=rampa(u,ab+.45,ab+1.05);an=rampa(u,ab+.95,ab+1.9);ol=rampa(u,e('embora')-.45,e('embora')-.05);ok=V(.55,.02*le,mix(-5.25,.55,an));yk=mix(-10,26,ol);ps=senta(t,2.0,head=(12+3*math.sin(t*1.5),8*math.sin(t*.9),8),spine=(13,0,0));pw=pm(idle(t),walk(u*7,.9),1-abs(2*an-1)) if 0<an<1 else pe(idle(t,head=(-6*ol,20*ol,0)),ok,yk,.8);p=pm(ps,pw,le) if le<1 else pw
        hs=(('R',(-.25,6.15,2.55)),('L',no_joelho(ps,'L')));hd=(('R',mix(hs[0][1],(-1.9,3.5,.9),le)),('L',mix(hs[1][1],(1.9,3.5,.9),le)));k,I_=kav(p,ok,yk,t,hand=hd,maos={'R':'punho','L':'solta'},pulso={'R':((.3,1,.1),(0,0,-1),1-le),'L':(*PJ['L'],1-le)},espada=None,escudo=None,cor=('#77736c',.45*(1-ol)))
        oD,yD=V(-3.95,0,1.7),118;lk=V(-1.95,5.3,-.55);p=pe(idle(t,spine=(6,0,0),head=(0,14-20*an,0)),oD,yD,.75);mk=mix(mix(oD+V(1.5,4.6,.9),lk+V(-.45,0,.75),rampa(u,ab-1.0,ab-.6)),oD+V(1.3,4.0,1.0),rampa(u,ab+.1,ab+.6));iv=rot('y',-yD);q,W=dk(p,None,oD,yD,t,hand=(('R',no_tronco(p,mk,oD,yD)),),maos={'R':'pinca','L':'solta'},pulso={'R':(tuple(iv@V(.75,0,-.65)),tuple(iv@V(0,-1,0)))});gp=palma(W,'R',.10)[0];cv=put(chave(),gp+V(.25,.1,-.25),0,.85,rot('y',-46)@rot('z',95*gira)) if u>ab-1.1 and u<ab+1.0 else None
        pt=put(grade_c(),(2.35,0,-.9),180+100*op);fx=put(grade_c(3.7),(2.55,0,-.9));return tela(J_(prisao(),pt,fx,k,q,cv,chama(V(-7.0,9.5,.2),t,1.1,3),motes(t,18,(1.5,6,-3),(9,11,9),5,'#e9d9b0',.045,-.4)),(-.3,7.4,23.6-1.4*sm(u/b1)),(.1,6.7,0),42,'masmorra',[luzt(V(-6.2,9.5,2.0),t,1.5,3,12),(1.5,11,-4.5,.50,.58,.85,10),FILL(-2,8,11,.85,14,(1.0,.80,.58)),FILL(8,8,5,1.9*ol,16,(1.0,.80,.48))],t=t)
    # o caminho se divide
    x=u-b1;dv=e('dever')-b1-.12;ds=e('desceu')-b1-.30;vi=rampa(x,dv,dv+.35);ac=rampa(x,.45,.75)*(1-rampa(x,dv-.30,dv+.02));an=max(0,x-ds);zf=max(0,an*5.4);P=traj(an,[(0,(-1.1,0,-1.0)),(.75,(-3.2,0,-5.6)),(.95,(-3.6,0,-7.0))]) if an<.95 else V(-3.85,-.5*(an-.95)*4.4,-7.0-(an-.95)*4.4);wk=rampa(x,ds,ds+.15);yk=mix(150,mix(208,184,rampa(an,.55,.95)),vi);p=pm(pe(idle(t,head=(-4,10-16*vi,0),spine=(2+4*vi,0,0)),(0,0,0),yk,.8),walk(x*7.5,.95,head=(8,0,0)),wk)
    k,_=kav(p,P+V(0,.02,0),yk,t,hand=(('R',mix((-1.9,3.5,.9),(-2.2+.45*math.sin(t*9)*ac,8.6,.9),ac)),),maos={'R':'aberta' if ac>.2 else 'solta','L':'solta'},espada='costas',escudo='costas');oD,yD=V(3.95,0,4.4),196;q,_=dk(pe(idle(t,head=(0,-6+26*rampa(x,ds,ds+.6),0)),oD,yD,.75),None,oD,yD,t)
    fm=M();r=np.random.default_rng(6)
    for i in range(16): f=(t*.22+i/16)%1;w=(.9+1.9*f)*math.sin(math.pi*min(1,f*1.1));lathe(fm,[(-w*.7,w*.5),(0,w),(w*.7,w*.4)],'x',mix(srgb('#5a2a1e'),srgb('#4a4448'),f),(-3.85+r.uniform(-1.8,1.8),-7+15*f,-22+9*f+r.uniform(-1,1)),seg=7)
    return tela(J_(encruzilhada(),k,q,lum(static(fm),.12),motes(t,26,(-3.85,1,-15),(5,14,12),8,'#ff7a30',.08,2.6),motes(t,20,(4,6,-5),(6,10,10),5,'#ffe7b0',.05,-.3)),(0,8.6,25.0-1.2*x/(D-b1)),(0,6.5,-4),42,'masmorra',[(4.5,8,-4.5,2.3,1.75,.95,12),(3.6,3,2,1.2,.9,.48,9),(-3.85,-2,-15,3.6,1.15,.34,16),(-3.85,4,-5.5,1.1,.36,.14,8),FILL(0,9,12,.75,15,(.80,.78,.86))],t=t,luz=[([V(1.6,12,-7),V(6.2,12,-7),V(5.2,0,4),V(-.5,0,4)],(1.,.84,.52),.10,1.1)])
# ---------------------------------------------------------------- 10 o gigante
TR=V(0,0,-40)
def loc_y(P,o,yaw=0,s=1.): return tuple(rot('y',-yaw)@(V(*P)-V(*o))/s)
EX_F,EX_A=(.16,1,-.34),(-.12,-1,.06)
def y_facao(pose,o,t,hr,ex=EX_F,lado=(-1,0,.25),**k):
    """o Yhorm com as duas maos no facao, de ponta para o chao, como no jogo: a direita no furo (hr, no espaco dele) e a esquerda no pomo"""
    g=giro_facao(ex,lado);a=dict(cabo={'L':ex},arma=('R',ex,g),maos='punho');L=V(*hr)+no_facao(ex,g,8.0)
    for _ in range(2): I_=yhorm(pose,o,0,1.,t,alvo={'R':tuple(hr),'L':tuple(L)},**a)[1];L=L+I_['mao']['R']+no_facao(ex,g,8.0)-I_['mao']['L']   # o alvo e o pulso: acerta pela palma
    return yhorm(pose,o,0,1.,t,alvo={'R':tuple(hr),'L':tuple(L)},**a,**k)
def y_trono(t,**k): return y_facao(y_senta(t),TR,t,(1.2,16.2,11.5),**k)
def luz_y(t,k=1.,z=-31): p=1+.14*math.sin(t*2.6);return [(0,21,z,3.0*k*p,1.05*k*p,.34*k*p,26),(-13,4,-14,1.5,.85,.34,17),(13,4,-14,1.5,.85,.34,17),(0,34,-26,.55,.72,1.25,34)]
@unico
def cruzados(): return dict(hand=(('R',(.75,4.95,1.95)),('L',(-.75,5.35,1.75))),maos='solta',pulso={'R':((1,.15,.1),(0,0,-1)),'L':((-1,.15,.1),(0,0,-1))})
def s_gigante(u,D,t):
    e=em_('gigante');b1,b2,b3=e('yhorm')-.12,e('um',1)-.10,e('voltou')-.42
    if u<b1:   # a sala imensa
        z=sm(u/b1);y,I_=y_trono(t,brasa=.35+.65*rampa(u,e('gigante')-.3,e('gigante')+.2),olhos=rampa(u,e('gigante')-.15,e('gigante')+.15));oD=V(-4.2,0,-9-1.2*u);q,_=dk(walk(u*5.5,.7),None,oD,180,t);return tela(J_(sala_y(),put(trono(),TR),y,brasas_y(I_,t),q,motes(t,60,(0,14,-20),(34,30,40),5,'#ffb86a',.08,.9)),mix((1.2,7.0,27),(.5,6.0,21),z),mix((0,10,-30),(0,15.5,-34),z),47,'trono',luz_y(t,.55+.6*rampa(u,1.2,1.7))+[FILL(-3,9,2,.9,16,(.62,.72,1.0))],t=t,luz=[([V(-5,58,-42),V(5,58,-42),V(12,0,-34),V(-12,0,-34)],(.62,.74,1.),.16,1.)])
    if u<b2:   # o rosto
        x=u-b1;z=sm(x/(b2-b1));y,I_=y_trono(t);c=I_['cab'];return tela(J_(sala_y(),put(trono(),TR),y,motes(t,40,tuple(c+V(0,0,3)),(14,16,6),5,'#ff8a3a',.06,2.4)),c+mix((5.5,-3.2,19),(3.6,-2.6,15.5),z),c+V(0,-.9,0),42,'trono',[(c[0]+2,c[1]-7,c[2]+7,3.2,1.15,.38,16),(c[0]-8,c[1]+6,c[2]+6,.6,.8,1.35,18)],t=t)
    if u<b3:   # a lembranca: ele anda para o fogo, e o povo de costas para ele
        x=u-b2;z=rampa(u,e('povo')-.9,e('povo')+.1);ph=x*3.1;gz=-24-4.6*x;y,I_=yhorm(g_anda(ph,.9),(0,0,gz),180,.86,t,.0,0.,1.,maos='punho');r=np.random.default_rng(8);n=60;P=np.stack([r.normal(0,5.5,n),r.uniform(0,2,n),-80+r.normal(0,3,n)],1);L=[];go=rampa(u,e('gostava')-.2,e('gostava')+.15)
        for i,(x_,z_,yw) in enumerate(((-3.9,3.2,16),(-.2,1.6,-8),(3.8,3.4,-18),(-6.6,-1.0,24),(6.7,-.8,-26))):
            n_,tr_=GENTE[i];L.append(aventureiro(n_,tr_,vive(n_,t,i,spine=(-2,0,0),head=(-3+5*go,(34,-38,-30,20,-20)[i]*go+6*math.sin(t*1.3+i)*(1-go),4*go)),('serio','bravo','serio','bravo','serio')[i],(x_,0,z_),yw,t,k=i,**cruzados())[0])
        return tela(J_(cinzas(),y,*L,fogo(P,t,8.5,30,1.1,4),motes(t,70,(0,20,-50),(60,44,50),8,'#ffb050',.28,6,2.8,.8)),mix((0,15,27),(0,8.6,26),z),mix((0,17,-30),(0,10.2,-10),z),46,'aurora_c',[(0,18,-58,5.5,2.6,.85,60),FILL(-5,10,15,1.1,18),FILL(6,9,14,.9,16)],t=t)
    # ele se levanta
    x=u-b3;k=rampa(x,.10,1.35);ps=pm({'o':(0,0,0),**y_senta(t)},{'o':(0,0,0),**y_pe(t,tronco=(10,0,0),cab=(16,0,0))},k);o=TR+V(0,0,13*k);y,I_=y_facao(ps,o,t,mix((1.2,16.2,11.5),(-2.4,17.4,11.5),k),tuple(mix(EX_F,(.12,1,-.14),k)),brasa=1.15,olhos=1.2);oD=V(3.1,0,4.5);p=pe(idle(t,spine=(-2-5*k,0,0),head=(-4-22*k,-26*k,0)),oD,238,.85);tr_=.05*math.sin(t*31)
    q,_=dk(p,expr('medo',ab=.1),oD,238,t,wind=.5,sword=((-.55,5.5+tr_,1.95),(.05,1,.42)));return tela(J_(sala_y(),put(trono(),TR),y,brasas_y(I_,t,44,1.3),q,poeirao(tuple(TR+V(0,0,8)),x-.15,90,4,.85,2.8,'#6d6a78',.62)),(1.9,6.0,27.5-.6*x),(0,13.5+1.5*k,-20),48,'trono',luz_y(t,1.15,o[2]+9)+[FILL(-4,9,15,.95,15,(.70,.76,1.0))],t=t,shake=.34*rampa(x,.1,.3)*(1-rampa(x,1.3,1.6))+.10)
# ---------------------------------------------------------------- 11 o velho amigo
@unico
def entrada_y():
    """a parede da entrada da sala, com o vao das portas grandes (x -5 a 5, 18 de altura) em z=-16 e a luz la fora"""
    semente(90);m=M();r=don.rng;c='#555766';chao(m,-30,30,-16,26,'#454653',3.2,47,.20);blocos(m,-30,30,0,44,-16,c,21,(-5,5,0,18),(2.2,3.2),(3.6,6.0))
    for s in(-1,1):
        for k in range(8): box(m,(s*5.9,1.25+2.5*k,-15.4),(2.0,2.4,2.0),'x',srgb('#74768a')*r.uniform(.82,1.1))
        for k in range(7): box(m,(s*15,3+6*k,-13),(4.6,5.8,4.6),'x',srgb('#4d4f5c')*r.uniform(.75,1.05))
    box(m,(0,19.6,-15.4),(14,2.6,2.0),'x',srgb('#74768a'));[box(m,(s*18,22,-17.2),(25.6,46,.3),'x',srgb('#33353f')) for s in(-1,1)];box(m,(0,33,-17.2),(12,29,.3),'x',srgb('#33353f'));f=M();box(f,(0,9,-30),(30,40,.1),'x',srgb('#ffca6e'));chao(m,-6,6,-30,-16,'#8a7350',3.0,48,.12);return join(static(m),lum(static(f),1.0))
@unico
def folha_p():
    """uma folha da porta: dobradica em x=0, vai ate x=5, 18 de altura"""
    semente(91);m=M();r=don.rng
    for i in range(5): box(m,(.5+i,9,0),(.97,18,.5),'x',srgb('#54402f')*r.uniform(.85,1.15))
    for y in(3,9,15): box(m,(2.5,y,.05),(5,.7,.62),'x',srgb('#3a3c44'))
    for y in(3,9,15):
        for i in range(5): lathe(m,[(0,.17),(.12,.06)],'x',srgb('#8a8d96'),(.5+i,y,.36),rot('x',90),seg=6)
    return static(m)
def portas_y(a): return [put(folha_p(),(-5,0,-15.6),88*a),put((lambda q:(q[0][:,::-1]*V(-1,1,1),q[1],q[2]))(folha_p()),(5,0,-15.6),-88*a)]
def com_espada(p,o,yaw,t,mR,eixo,k=1.,l=8.2,**a):
    """o cavaleiro com a Storm Ruler na mao direita (mR no espaco do peito, eixo no espaco dele) e vento em volta da lamina"""
    a.setdefault('escudo',None);h=(('R',mR),)+tuple(a.pop('hand',()));q,I_=kav(p,o,yaw,t,hand=h,espada='mao',eixo=eixo,arma=tempestade,**a);ex=rot('y',yaw)@NZ(V(*eixo));return J_(q,vento_e(I_['mao']['R']+ex*1.6,ex,t,k,l,.85,4)),I_
def s_velho_amigo(u,D,t):
    e=em_('velho-amigo');b1,b2,b3,b4=e('era')-.10,e('olhou')-.20,e('velho')-.10,e('disse')-.28
    if u<b1:   # a porta se abre atras dele
        a=rampa(u,e('porta')-.15,e('porta')+.95);gi=rampa(u,e('porta')+.30,e('porta')+.85);oD=V(-.4,0,4.5);p=pe(idle(t,spine=(3,26*gi,0),head=(-3,46*gi,0)),oD,-8+40*gi,.85);q,_=dk(p,'medo' if gi<.4 else expr('surpreso'),oD,-8+40*gi,t,fala=True,hand=(('L',mix((1.35,3.8,.9),(1.7,4.9,1.6),gi)),('R',mix((-1.35,3.8,.9),(-1.6,4.6,1.5),gi))),maos='aberta')
        return tela(J_(entrada_y(),*portas_y(a),q,motes(t,40,(0,8,-8),(16,16,16),5,'#ffdf9a',.07,.6)),(1.0-.4*u,7.0,20.5-.8*u),(0,7.4,0),44,'trono',[(0,9,-12,4.2*a,2.9*a,1.35*a,22),FILL(-4,8,13,1.0,14,(.72,.76,1.0)),FILL(4,6,12,.6,12,(1.0,.62,.40))],t=t,luz=[([V(-5*a-.1,18,-15),V(5*a+.1,18,-15),V(9*a+.2,0,6),V(-9*a-.2,0,6)],(1.,.82,.48),.30*a,1.2)])
    if u<b2:   # o Cebolao
        x=u-b1;z=sm(x/(b2-b1));o=V(0,0,-9.5+1.2*x);p=pe(idle(t,spine=(-2,0,0),head=(3,0,0)),o,0,.9);k,_=com_espada(p,o,0,t,(-2.25,4.9,1.9),(-.30,1,.22),.9,maos={'L':'punho'});return tela(J_(entrada_y(),*portas_y(1),k,motes(t,50,(0,8,-6),(16,16,14),5,'#ffdf9a',.07,.6)),(.9-.5*z,3.4,10.5-2.2*z),(-.3,8.2,-10),46,'trono',[(0,10,-14,3.6,2.5,1.15,16),FILL(-5,8,2,1.35,13,(.95,.85,.72)),FILL(5,6,2,.7,12,(.60,.72,1.0))],t=t,luz=[([V(-5,18,-15),V(5,18,-15),V(8,0,2),V(-8,0,2)],(1.,.82,.48),.20,1.2)])
    if u<b3:   # de costas, diante do gigante
        x=u-b2;z=sm(x/(b3-b2));an=min(x,1.25);o=V(1.9-.35*an,0,7.5-4.6*an);w=1-rampa(x,1.05,1.3);yw=184;p=pm(pe(idle(t,spine=(-3,0,0),head=(-16,2,0)),(0,0,0),yw,.9),walk(x*6.4,.9,head=(-10,0,0)),w);k,_=com_espada(p,o,yw,t,(-2.2,4.6,1.5),(-.35,1,.30),.8);pr=rampa(u,e('olhou')-.1,e('olhou')+.12);yr=mix(23.0,20.0,pr)+.25*math.sin(t*2.2);y,I_=yhorm(y_pe(t,tronco=(12,8,0),cab=(20,-6,0),bL=(-20,0,14)),(3.2,0,-40),0,1.,t,1.,1.,alvo={'R':(-10.5,yr,8.5)},arma=('R',EX_A,giro_facao(EX_A,(-1,0,.2))))
        oD=V(-3.6,0,4.5);q,_=dk(pe(idle(t,head=(-10,-20+34*rampa(x,.5,1.1),0)),oD,176,.8),None,oD,176,t);return tela(J_(sala_y(),y,brasas_y(I_,t,30),k,q),mix((.4,6.2,25.5),(.2,5.4,22.5),z),(-.2,14.0,-18),48,'trono',luz_y(t,1.1,-24)+[FILL(2,9,16,1.0,15,(1.0,.82,.56)),FILL(-5,8,14,.7,14,(.66,.74,1.0))],t=t)
    if u<b4:   # o gigante reconhece
        x=u-b3;z=sm(x/(b4-b3));am=rampa(u,e('amigo')-.15,e('amigo')+.35);y,I_=yhorm(y_pe(t*.6,tronco=(14,0,0),cab=(16+9*am,-8*am,-7*am)),(0,0,-30),0,1.,t,1.-.35*am,1.-.45*am,alvo={'R':(-11.5,20,8.5)},arma=('R',EX_A,giro_facao(EX_A,(-1,0,.2))));c=I_['cab'];return tela(J_(sala_y(),y,motes(t,30,tuple(c+V(0,0,3)),(14,16,6),5,'#ff8a3a',.06,1.6)),c+mix((-4.5,-4.5,19),(-3.4,-4.0,16.5),z),c+V(-.2,-1.0,0),42,'trono',[(c[0]+1,c[1]-7,c[2]+8,2.6,1.05,.40,17),(c[0]-7,c[1]+2,c[2]+10,.9*(.4+am),.72*(.4+am),.48*(.4+am),16),(c[0]+9,c[1]+7,c[2]+4,.55,.75,1.25,18)],t=t)
    x=u-b4;z=sm(x/(D-b4));so=rampa(u,e('eu')-.1,e('eu')+.55);pr=rampa(u,e('promessa')-.15,e('promessa')+.20);p=pe(idle(t,spine=(-2-3*pr,-8,0),head=(-2-5*pr,6,0)),(0,0,0),10,.95);k,I_=com_espada(p,(0,0,0),10,t,tuple(mix((-2.25,4.8,1.9),(-2.0,8.3,1.5),so)),tuple(mix((-.35,1,.35),(-.06,1,.10),so)),.7+.9*pr,8.2+1.5*pr,hand=(('L',mix((1.9,3.7,1.1),(.45,6.0,2.30),so)),),maos={'L':'aberta'},pulso={'L':((-1,.25,.1),(0,0,-1),so)})
    oD=V(3.7,0,-5.5);q,_=dk(pe(idle(t,head=(-6,-8,0)),oD,-18,.8),None,oD,-18,t,wind=.3+.9*pr);pt=V(-1.8,13.5,1.5);return tela(J_(entrada_y(),*portas_y(1),k,q,motes(t,50,(0,8,-4),(18,18,14),5,'#ffdf9a',.07,.8+2*pr),burst(pt,u-e('promessa')+.05,50,'#dcefff',6,11,.14,.9)),mix((-2.2,4.6,18.5),(-1.3,5.0,24.5),z),mix((-.1,7.4,0),(-.3,9.5,0),z),45,'trono',[(0,10,-13,3.4,2.4,1.1,17),FILL(-5,9,11,1.25,15,(.98,.86,.70)),FILL(5,8,9,.9,13,(.58,.74,1.0)),(pt[0],pt[1],pt[2]+1,.55*pr,.85*pr,1.3*pr,12)],t=t,shake=.16*pr)
# ---------------------------------------------------------------- 12 as duas espadas
def corte_v(c,r,t,k=1.,giro=-28,w=1.5,cor='#d5ecfb'):
    """a lamina de vento: uma foice clara, de frente para a camera"""
    m=M();c_=srgb(cor);R=rot('z',giro);n=16
    for j in range(3):
        q=r*(1-.17*j)
        for i in range(n):
            a,b=math.radians(-74+148*i/n),math.radians(-74+148*(i+1)/n);f=lambda x,d:V(*c)+R@V((q+d*math.cos(x*1.15))*math.sin(x),(q+d*math.cos(x*1.15))*math.cos(x)-r*.6,-.4*j);e0=w*(1-.28*j);m.quad(f(a,0),f(b,0),f(b,e0),f(a,e0),c_,'x',v=.05);m.quad(f(b,0),f(a,0),f(a,e0),f(b,e0),c_,'x',v=.05)
    return lum(static(m),1.3*k)
def na_palma(I_,yaw,f=(.55,-.10,1),sobe=.85): d=rot('y',yaw)@NZ(f);return I_['mao']['R']+d*1.0+V(0,sobe,0)
def deitada(P,yaw=0,s=1.,t=0,k=.7):
    """a Storm Ruler deitada, com um fio de vento em volta"""
    R=rot('y',yaw)@rot('z',-90);q=tempestade();return J_(((q[0]-V(0,2.0,0))*s@R.T+V(*P),q[1],q[2]),vento_e(V(*P)-R@V(0,1.0*s,0),R@V(0,1,0),t,k,5.5*s,.6*s,3))
def FA_CHAO():
    """o facao caido na frente do gigante, com a lamina virada para a camera"""
    c,s_=math.cos(math.radians(38)),math.sin(math.radians(38));return put(facao(),(-4.2,4.3,-14),0,1.,rot('y',-10)@np.array([(0,-s_,c),(-1,0,0),(0,-c,-s_)]).T)
def s_duas_espadas(u,D,t):
    e=em_('duas-espadas');c1,c2,c3,c4,c5,c6=e('yhorm')-.42,e('uma')-.14,e('outra')-.30,e('amigo')-.30,e('jogo')-.24,e('mas')-.14
    Q=dict(inteiro=1.,brasa=0.,olhos=.28);quente=[FILL(-7,16,14,1.5,26),FILL(8,10,12,1.2,20),(0,20,-6,1.6,1.1,.55,26)]
    if u<c1:   # o golpe de vento
        h=e('gigante')-.02;s0=h-.52;sw=rampa(u,s0-.05,s0+.16);ar=rampa(u,.0,s0-.1);o,yw=V(-1.9,0,5.0),168;p=pe(idle(t,spine=(-10*ar+34*sw,14*ar-34*sw,0),head=(-8,0,0)),o,yw,1.0);k,_=com_espada(p,o,yw,t,tuple(mix(mix((-2.0,6.5,1.6),(-1.5,9.2,.4),ar),(.6,4.6,2.9),sw)),tuple(mix(mix((-.2,1,.2),(-.25,1,-.55),ar),(.75,-.10,1),sw)),.9*(1-.5*sw),hand=(('L',mix((1.6,5.2,1.6),(1.2,4.6,1.8),sw)),))
        f=(u-s0-.10)/max(.05,h-s0-.10);im=rampa(u,h,h+.45);y,I_=yhorm(pm({'o':(0,0,0),**y_pe(t)},{'o':(0,0,0),**y_joelho(t,tronco=(8,0,0),cab=(-4,0,0),bL=(-30,0,24),bR=(-10,0,-34))},im),(1.5,0,-30-2.5*im),0,1.,t,1.-.25*im,1.,alvo=None if im>.05 else {'R':(-7.6,16.5,9)},arma=('R',EX_A,giro_facao(EX_A,(-1,0,.2))) if im<.05 else None)
        on=corte_v(mix((-1.2,8,1),(1.5,19,-25),min(1,f)),mix(3.2,10.5,min(1,f)),t) if 0<f<1.12 else None;fa=FA_CHAO() if im>.05 else None
        return claro(tela(J_(sala_y(),y,brasas_y(I_,t,40),k,on,fa,burst((1.5,20,-25),u-h,110,'#d5ecfb',5,30,.55,1.),poeirao((1.5,0,-28),u-h-.25,90,4,.85,2.6,'#6d6a78',.62)),(2.6,6.4,24.5),(0,13.0,-18),48,'trono',luz_y(t,1.1,-22)+[FILL(-4,9,15,1.1,15,(.80,.84,1.0))],t=t,shake=.6*flash(u-h,.5)+.06),.55*flash(u-h,.25),(225,242,255))
    if u<c2:   # as duas na palma
        x=u-c1;o=V(1.5,0,-12);y,I_=yhorm(y_joelho(t),o,0,1.,t,alvo={'R':(-2.6,14.5,15.5),'L':(8.5,13.0,7.0)},palma_={'R':((.25,-.05,1),(0,1,0))},maos={'R':'aberta','L':'aberta'},**Q);P=I_['mao']['R'];z=sm(x/(c2-c1));b=.16*math.sin(t*2);return tela(J_(sala_y(),y,deitada(P+V(0,1.3+b,-.7),14,.92,t),deitada(P+V(0,1.9-b,1.5),-6,.92,t+2),motes(t,50,(0,16,0),(20,22,14),5,'#ffdf9a',.08,1.0)),mix((-1.0,17.2,27.5),(-1.0,16.4,24.0),z),(-.3,17.0,-2),45,'lembra',quente,t=t)
    if u<c3:   # uma para o povo, que recua
        x=u-c2;de=rampa(u,e('desconfiava')-.25,e('desconfiava')+.20);o,yw=V(-9.5,0,-15),42;P=mix((-5.0,11.4,-4),(-3.4,8.2,-1.2),rampa(x,.05,.75));y,I_=yhorm(y_joelho(t,tronco=(24,0,0),cab=(18,0,0)),o,yw,.86,t,alvo={'R':loc_y(P,o,yw,.86)},palma_={'R':((.55,-.10,1),(0,1,0))},maos='aberta',**Q);L=[]
        for i,(x_,z_,yy) in enumerate(((2.0,2.4,-84),(3.5,-2.6,-76),(5.0,1.8,-86))):
            n_,tr_=GENTE[(2,0,1,4)[i]];d=de*(1.0+.15*i);L.append(aventureiro(n_,tr_,vive(n_,t,i,spine=(4-16*de,0,0),head=(-8+6*de,10*math.sin(t*5+i)*de,0)),'serio' if de<.4 else 'medo',(x_+d*.45,0,z_+d*.3),yy,t,k=i,hand=(('R',mix((-1.2,4.2,1.6),(-1.0,6.4,2.3),de)),('L',mix((1.2,4.2,1.6),(1.0,6.0,2.4),de))),maos='aberta',pulso={'R':((0,1,.2),(0,0,1),de),'L':((0,1,.2),(0,0,1),de)})[0])
        return tela(J_(sala_y(),y,deitada(na_palma(I_,yw,sobe=.95+.1*math.sin(t*2)),-28,.92,t),*L,motes(t,40,(0,12,0),(24,22,14),5,'#ffdf9a',.08,1.0)),(1.4,9.6,28.5-.8*x),(.1,10.2,-4),45,'lembra',quente,t=t)
    if u<c4:   # a outra para um amigo so
        x=u-c3;pg=rampa(u,e('outra')+.25,e('outra')+.75);o,yw=V(-7.5,0,-14),36;ok,yk=V(2.9,0,1.6),-72;P0=V(-2.6,8.0,-.6);y,I_=yhorm(y_joelho(t,tronco=(26,0,0),cab=(24,0,0)),o,yw,.86,t,alvo={'R':loc_y(P0,o,yw,.86)},palma_={'R':((.55,-.10,1),(0,1,0))},maos='aberta',**Q);pk=pe(idle(t,spine=(8-9*pg,0,0),head=(-16+6*pg,0,0)),ok,yk,.85);fk=rot('y',yk);Sg=mix(na_palma(I_,yw),ok+fk@V(0,6.9,3.3),pg);ys=mix(-28,-22,pg);lt=rot('y',ys)@V(1,0,0);ha=[(n,nk(pk,Sg+rot('y',yk)@V(s_*1.25,-.40,-.25),ok,yk)) for n,s_ in(('L',1),('R',-1))]
        k,_=kav(pk,ok,yk,t,hand=tuple(ha),maos='aberta',pulso={'L':((-.3,.2,1),(0,1,0)),'R':((.3,.2,1),(0,1,0))},espada=None,escudo='costas');return tela(J_(sala_y(),y,deitada(Sg,ys,.92,t),k,motes(t,40,(0,12,0),(24,22,14),5,'#ffdf9a',.08,1.0)),(1.9,9.4,26.5-.8*x),(-.1,10.4,-4),45,'lembra',quente,t=t)
    if u<c5:   # o brinde, com a caneca do tamanho de um barril
        x=u-c4;h=e('amigo')+.10;b=rampa(u,h-.34,h)*(1-.45*rampa(u,h+.10,h+.4));o,yw=V(-7.5,0,-13),34;ok,yk=V(3.5,0,1.6),-52;P0=V(.15,9.4,2.6);rs=abs(math.sin(t*9))*rampa(u,h,h+.15);s_=.86
        Cg=mix((-3.6,8.0,1.4),P0+V(-2.6,0,-.4),b);hg=NZ(V(-1,0,-.3));y,I_=yhorm(y_joelho(t,tronco=(24-4*rs,0,0),cab=(18-8*rs,0,0)),o,yw,s_,t,alvo={'R':loc_y(Cg+hg*3.2+V(0,1.6,0),o,yw,s_)},cabo={'R':(0,1,0)},maos={'R':'punho','L':'aberta'},**Q);cg=canecao(I_['mao']['R'],hg,3.6,1)
        pk=pe(idle(t,spine=(-3-4*rs,-8,0),head=(-14-6*rs,-10,0)),ok,yk,.85);k,_=kc(pk,ok,yk,t,mix((1.9,7.6,3.0),P0+V(.75,-.1,.3),b),'R',(1,0,.15),1.45,escudo='costas');return tela(J_(sala_y(),y,cg,k,burst(P0+V(-.3,1.6,.3),u-h,60,'#fff0cf',5,9,.20,.7),motes(t,40,(0,12,0),(24,22,14),5,'#ffdf9a',.08,1.0)),(1.2,9.0,26.0),(-.3,10.4,-4),45,'lembra',quente,t=t,shake=.15*flash(u-h,.3))
    if u<c6:   # a conversa que o jogo nao conta
        x=u-c5;z=sm(x/(c6-c5));m=M();box(m,(4.6,.7,-3.0),(5,1.4,4),'x',srgb('#77757a'));sl=M();lathe(sl,[(-.1,11),(.1,11)],'x',srgb('#ffd88a'),(0,13,-88),rot('x',90),seg=30);y,_=yhorm(g_senta(t,o=(0,-12.3,0),tronco=(10,0,0),cab=(6,-20,0)),(-5.2,0,-12),180,.80,t,**Q);k,_=k_sentado(t,(4.4,0,-3.2),180,h=1.1,p=dict(head=(-16,26,0),spine=(4,0,0)));return tela(J_(cinzas(),static(m),lum(static(sl),1.9),y,k,caneca_chao((7.3,0,-1.6),20,1.35,0.),put(_canecao(0),(1.2,2.2,-9),0,3.2,rot('y',200)),motes(t,40,(0,10,0),(24,20,14),5,'#ffdf9a',.08,1.0)),(.2,8.6,30-1.2*z),(0,11.0,-10),45,'aurora_c',[FILL(-6,12,12,.55,20),FILL(7,9,12,.5,16)],t=t)
    d1,d2,d3=e('perder')-.42,e('você')-.26,e('para')-.16
    if u<d1:   # a espada conta
        x=u-c6;z=sm(x/(d1-c6));o=V(0,0,0);p=pe(idle(t,spine=(2,0,0),head=(6,0,0)),o,0,.9);k,I_=com_espada(p,o,0,t,(-.35,5.3,3.2),(.02,1,.06),.9,7.8,hand=(('L',(.30,4.5,3.1)),),maos={'L':'punho'},pulso={'L':((-.8,.1,.5),(-.3,0,-1))});c=I_['mao']['R'];return tela(J_(sala_y(),k,motes(t,30,(0,10,2),(12,16,8),5,'#dcefff',.05,1.2)),mix(c+V(2.6,1.0,10.0),c+V(1.2,4.6,11.0),z),mix(c+V(.2,1.2,0),c+V(0,4.3,0),z),42,'trono',[FILL(-5,10,10,1.3,14,(.66,.80,1.0)),FILL(5,7,9,1.0,13,(1.0,.66,.40)),(c[0],c[1]+5,c[2]+2,.5,.8,1.2,8)],t=t)
    if u<d2:   # se eu me perder
        x=u-d1;y,I_=yhorm(y_pe(t,tronco=(4,10*math.sin(t*3),0),cab=(-6,8*math.sin(t*4),5),bL=(-60,0,40),bR=(-60,0,-40),fL=(-50,0,0),fR=(-50,0,0)),(0,0,-30),0,1.,t,1.35,1.35);c=I_['cab'];P=np.array([I_['g']('tronco',(a,27.5,-1)) for a in(-5,-3,0,3,5)]);return tela(J_(sala_y(),y,fogo(np.repeat(P,7,0)+np.random.default_rng(4).normal(size=(35,3))*.8,t,2.2,7,1.3,5),brasas_y(I_,t,60,1.5)),c+V(3.5-1.2*x,-4.5,22-2.2*x),c+V(0,-2.0,0),44,'trono',[(c[0],c[1]-8,c[2]+9,4.6,1.5,.42,20),(c[0]-9,c[1]+6,c[2]+6,.5,.7,1.2,18)],t=t,shake=.22)
    if u<d3:   # e voce
        x=u-d2;p=pe(idle(t,spine=(6,0,0),head=(-4,0,0)),(0,0,0),-14,.95);k,I_=com_espada(p,(0,0,0),-14,t,(-1.6,6.0,2.5),(.35,1,.25),1.,8.0,hand=(('L',(-.9,5.2,2.7)),),maos={'L':'punho'},pulso={'L':((-.8,.1,.5),(-.3,0,-1))});c=I_['cab'];return tela(J_(sala_y(),k,motes(t,40,(0,10,2),(12,16,8),5,'#dcefff',.05,2.2)),c+V(1.4,-.6,13.5-1.6*x),c+V(.3,-.6,0),42,'trono',[FILL(-5,10,10,1.2,14,(.66,.80,1.0)),FILL(5,7,9,1.7,13,(1.0,.58,.30))],t=t,shake=.10)
    # me para: o ultimo golpe
    x=u-d3;h=.36;sw=rampa(x,.10,.34);im=rampa(x,h,h+.9);o,yw=V(-1.5,2.2*math.sin(math.pi*min(1,x/.5)),mix(3,-1.5,min(1,x/.4))),166;p=idle(t,spine=(-12+46*sw,20-36*sw,0),head=(-12,0,0),thighL=(-40+30*sw,0,0),shinL=(40-26*sw,0,0),thighR=(14*(1-sw),0,0));p=p if x<.5 else pe(p,(0,0,0),yw,1.1);k,_=com_espada(p,o,yw,t,tuple(mix((-1.4,9.3,.3),(.6,4.4,2.9),sw)),tuple(mix((-.2,1,-.6),(.75,-.25,1),sw)),1.,hand=(('L',mix((.2,8.6,.6),(1.2,4.4,2.2),sw)),))
    y,I_=yhorm(pm({'o':(0,0,0),**y_pe(t,tronco=(16,0,0))},{'o':(0,0,0),**y_joelho(t*.5,tronco=(34,0,0),cab=(34,0,0),bL=(-34,0,4),bR=(-34,0,-4))},im),(1.5,0,-26),0,1.,t,1.1-.75*im,1.1-.6*im);f=(x-.18)/.18;on=corte_v(mix((-1.2,9,1),(1.5,20,-20),min(1,f)),mix(4,13,min(1,f)),t,1.2,24) if 0<f<1.3 else None
    return claro(tela(J_(sala_y(),y,brasas_y(I_,t,50*(1-.6*im)),FA_CHAO(),k,on,burst((1.5,20,-20),x-h,130,'#e6f5ff',5,34,.60,1.),poeirao((1.5,0,-24),x-h-.45,90,4,.9,2.6,'#6d6a78',.62)),(2.4,6.8,27.0),(.2,13.0,-16),48,'trono',luz_y(t,1.1-.5*im,-18)+[FILL(-4,9,15,1.1,15,(.80,.84,1.0))],t=t,shake=.8*flash(x-h,.6)),.9*flash(x-h,.45),(232,244,255))
# ---------------------------------------------------------------- 13 cumpriu
def y_fim(t,o,yaw,br=.5,ol=.5): return yhorm(g_senta(t*.5,o=(0,-12.3,0),tronco=(40,0,5),cab=(4,10,8),bL=(-44,0,8),bR=(-44,0,-10),fL=(-20,0,0),fR=(-20,0,0)),o,yaw,.72,t,br,ol)
def despedida(t,br,ol,toca=1.,o=(4.6,0,-5.5),yaw=-24):
    """o Siegward do lado do Yhorm caido, com a mao no rosto de ferro dele"""
    y,I_=y_fim(t,o,yaw,br,ol);F=I_['g']('cab',(-2.5,30.2,2.6));Rg=rot('y',yaw);ok=V(F[0],0,F[2])+Rg@V(-3.5,0,1.3);yk=rumo(ok,F)+4;p=pe(idle(t*.6,spine=(4+9*toca,-30*toca,0),head=(-6+4*toca,26*toca,0)),ok,yk,.85);iv=rot('y',-yk);d=iv@Rg
    k,Ik=kav(p,ok,yk,t,hand=(('L',nk(p,mix(ok+rot('y',yk)@V(2.2,4.6,1.2),F+Rg@V(-.30,-.10,.10),toca),ok,yk)),),maos={'L':'aberta','R':'solta'},pulso={'L':(tuple(d@V(.45,.75,-.1)),tuple(d@V(1,0,-.45)),toca)},espada=None,escudo='costas');return J_(y,k),F,Ik
def s_nome(u,D,t):
    e=em_('nome');b1,f2,f3,b2=e('cada')-.06,e('brinde')-.22,e('sopa')-.22,e('caminho')-.42
    if u<b1:   # as brasas se apagam
        z=sm(u/b1);br=.62-.50*rampa(u,.3,2.3);ol=.9-.55*rampa(u,.5,2.2);q,F,_=despedida(t,br,ol,rampa(u,.15,.95));return tela(J_(sala_y(),q,motes(t,26,tuple(F+V(0,2,0)),(12,14,10),5,'#ff8a3a',.05,1.0)),F+mix((-.9,.6,25),(-1.2,-.2,21.0),z),F+mix((-1.6,-.9,0),(-1.5,-.4,0),z),42,'trono',[(F[0]-1,F[1]-2.5,F[2]+4,1.9*br,.75*br,.28*br,10),FILL(F[0]-7,F[1]+4,F[2]+10,1.0,15,(.70,.78,1.0)),FILL(F[0]+5,F[1]+6,F[2]+9,.75,15,(1.0,.80,.58))],t=t)
    if u<b2:   # cada risada, cada brinde, cada sopa
        if u<f2: im=s_feliz_demais(em('feliz-demais','ri')-.10+.6*min(1,(u-b1)/(f2-b1)),11.,t)
        elif u<f3: im=gancho(.86+(u-f2)*.62)
        else: im=s_sopa(em('sopa','pra')-.5+(u-f3),13.,t)
        x=min(abs(u-c) for c in(b1,f2,f3) if u>=c);return claro(im,.55*flash(x,.22),(255,226,170))
    x=u-b2;z=sm(x/(D-b2));q,F,_=despedida(t,.10,.30,1.,(11.4,0,-33),-24);ol=rampa(u,e('ele')-.15,e('ele')+.35);oD=V(-2.35,0,5.6);p=pe(idle(t,spine=(2,0,0),head=(2+5*ol,54-50*ol,0)),oD,8,.8);qd,_=dk(p,None,oD,8,t);return tela(J_(sala_y(),q,qd,motes(t,30,(0,8,-4),(16,16,14),5,'#ffb86a',.05,.6)),(.4,7.6,20.6-1.6*z),(.35,7.5,0),42,'trono',[FILL(-5,9,14,1.2,14,(1.0,.80,.58)),FILL(5,8,12,.8,13,(.64,.74,1.0)),(F[0],F[1]+10,F[2]+4,1.0,1.25,1.9,22),(F[0]-4,F[1],F[2]+8,1.1,.8,.5,14)],t=t)
# ---------------------------------------------------------------- 14 o ultimo brinde
@unico
def degrau_y():
    """o degrau comprido de pedra no mesmo lugar do tronco do gancho"""
    semente(92);m=M();r=don.rng
    for i in range(12): box(m,(-15.4+2.8*i,Y_S/2,-.9),(2.74,Y_S,3.6),'x',srgb('#5d5f6e')*r.uniform(.85,1.12));box(m,(-14+2.8*i,Y_S+.9,-4.2),(2.74,1.9,3.2),'x',srgb('#53555f')*r.uniform(.85,1.12))
    return static(m)
@unico
def casca():
    """a armadura vazia no degrau: o corpo sentado e caido para a frente, sem ninguem, e o elmo no chao do lado"""
    p=senta(0,2.0,spine=(26,0,10),armL=(8,0,14),armR=(8,0,-14),foreL=(-10,0,0),foreR=(-10,0,0));k,I_=catarina(p,tuple(KG),-10,0,elmo=False,espada=None,escudo=None,hand=(('R',(-1.7,2.6,1.9)),('L',(1.8,2.5,1.7))),maos='solta');j=I_['juntas'];ok=~np.isin(j,['handL','handR','sword']);q=(k[0][ok],k[1][ok],k[2][ok]);P=I_['sp']((0,7.05,.1));m=M();lathe(m,[(-.1,1.05),(.02,1.0)],'x',srgb('#0c0a0d'),P,I_['Rs'],seg=14)
    e=elmo_c();lo=e[0].reshape(-1,3).min(0);return join(q,static(m),put(e,V(3.15,1.50,3.7),s=.92,R=rot('y',-20)@rot('z',-34)))
@unico
def _caido(): return yhorm(g_senta(0,o=(0,-12.3,0),tronco=(36,0,5),cab=(6,8,10),bL=(-34,0,8),bR=(-34,0,-10),fL=(-26,0,0),fR=(-26,0,0)),(4.5,0,-31),-10,1.,0,0.,0.)[0]
def y_caido(t): return _caido()
def s_ultimo_brinde(u,D,t):
    e=em_('ultimo-brinde');b1=e('quando')-.20;vl=.78;tl=D-vl-.62
    if u>=D-vl: return gancho(u-D)   # o laco: a luz esquenta e a caneca vem de novo
    if u<b1:
        h1=e('brinde')+.10;gi=rampa(u,e('velho')-.30,e('velho')+.15)*(1-rampa(u,e('amigo')+.45,e('amigo')+.95));so=rampa(u,e('cochilo')-.10,e('cochilo')+.95);b=rampa(u,h1-.75,h1)*(1-rampa(u,h1+.12,h1+.5));P0=V(-.85,6.3,3.1);p=senta(t,2.0,spine=(5+9*so-3*gi,16*gi,4*so),head=(0+25*so-8*gi,34*gi,5*so));C=mix(mix(mix((.55,5.1,3.2),P0+V(.55,0,0),b),(.35,8.6,2.2),gi),(.75,3.95,3.0),so);k,_=kc(p,KG,-10,t,C,'R',(1,0,-.12),1.35,1 if u<e('amigo')+.6 else 0,hand=(('L',no_joelho(p,'L')),),pulso={'L':PJ['L']})
        ol=rampa(u,e('cochilo')+.55,e('cochilo')+1.0);pD=no_banco(t,Y_S,DG,20,1.65,.85,spine=(5,0,0),head=(0-6*gi,14+10*ol+6*gi,0));q,_=dc(pD,None,DG,20,t,mix((-1.95,5.0,2.9),P0-V(.42,0,0),b),'L',(-1,0,-.25),1.15,hand=(('R',(-.95,3.9,1.9)),))
        return tela(J_(sala_y(),degrau_y(),y_caido(t),k,q,burst(P0+V(0,.8,0),u-h1,16,'#fff0cf',5,4,.10,.5),motes(t,36,(0,10,-6),(26,20,24),5,'#ffb86a',.06,.5)),mix((-.55,7.6,24.5),(-.65,7.2,22.6),sm(u/b1)),(-.65,6.9,0),42,'trono',[FILL(-5,8,12,1.15,15,(1.0,.78,.54)),FILL(5,7,11,1.0,14,(1.0,.74,.48)),(2,26,-20,1.5,1.9,3.0,30),(-13,4,-10,1.2,.66,.26,14)],t=t)
    x=u-b1;qz=rampa(u,tl,tl+.60);s0=b1+.05;ch=rampa(u,s0,e('armadura')-.1);sn=rampa(u,e('chão')+.45,e('chão')+1.25);br=rampa(u,tl-1.05,tl-.05);p0=V(-6.6,0,4.4);o=mix(p0,(-2.75,0,3.0),ch);w=(1-abs(2*ch-1))**.5 if 0<ch<1 else 0;oD=mix(o,DG,sn);yD=mix(mix(62,40,ch),24,sn);a=pm(pe(idle(t,head=(10,14,0)),(0,0,0),yD,.8),walk(x*6.0,.85,head=(6,10,0)),w);b=no_banco(t,Y_S,DG,24,1.65,.85,spine=(8,0,0),head=(12-6*br,24,0));pD=pm(a,b,sn) if sn<1 else b
    Cm=V(-.12,Y_S+.87,1.45);P1=Cm+V(-1.02,.62,.55);face='triste'
    if br>.01: q,_=dc(pD,face,oD,yD,t,mix((-1.95,4.6,2.9),P1,br),'L',(-1,0,-.2),1.15,fala=False,hand=(('R',(-.95,3.9,1.9)),))
    else: q,_=dk(pD,face if u>e('só')-.2 else None,tuple(oD),yD,t,hand=(('L',mix((1.35,3.8,.9),(1.05,4.2,1.8),sn)),('R',mix((-1.35,3.8,.9),(-.95,3.9,1.9),sn))),maos={'L':'segurar' if sn>.9 else 'solta','R':'solta'})
    cl=clima('ash_f','forno',qz) if qz>0 else 'ash_f';return tela(J_(sala_y(),degrau_y(),y_caido(0),casca(),put(_canecao(0),Cm,0,1.35,rot('y',-24)),q,motes(t,44,(0,10,-4),(24,20,20),5,'#dfe6f4',.06,.25),burst(P1+V(.6,.7,0),u-tl,14,'#ffd98a',5,3,.09,.5)),mix((.35,7.5,27.0),(.50,7.1,25.2),sm(x/(D-b1))),mix((.35,7.0,0),(.50,6.3,0),sm(x/(D-b1))),42,cl,[FILL(-5,9,12,.85+.6*qz,16,tuple(mix((.72,.80,1.0),(1.0,.72,.42),qz))),FILL(5,8,11,.70+.7*qz,15,tuple(mix((.66,.76,1.0),(1.0,.72,.42),qz))),(2,26,-20,1.5,1.8,2.6,30)],t=t,luz=[([V(-3,40,-6),V(7,40,-6),V(7,0,5),V(-5,0,5)],(.74,.84,1.),.16*(1-qz),1.2)])
# cena pronta: cada momento e o comeco da palavra que dispara a acao, ou uma fracao da cena (0 a 1). Ver usa() em pecas.py
SC={
 'brinde':s_brinde,
 'feliz-demais':s_feliz_demais,
 'ceroula':s_ceroula,
 'plaquinha':s_plaquinha,
 'dois-ceboloes':s_dois_ceboloes,
 'demonio':s_demonio,
 'barraquinha':s_barraquinha,
 'sopa':s_sopa,
 'cela':s_cela,
 'gigante':s_gigante,
 'velho-amigo':s_velho_amigo,
 'duas-espadas':s_duas_espadas,
 'nome':s_nome,   # rosto de um encapuzado sem vida que, por um instante, volta a ter cor. Somar com "com": no lugar do encapuzado, o rosto do gigante de pedra caído, as brasas se apagando, e os olhos dele reconhecendo o Cebolão, que está com a mão na testa dele
 'ultimo-brinde':s_ultimo_brinde,
}
EMO={'brinde':'feliz serio','feliz-demais':'feliz feliz curioso','ceroula':'surpreso curioso ironico','plaquinha':'confiante ironico feliz confiante feliz','dois-ceboloes':'serio serio feliz surpreso confiante','demonio':'feliz determinado feliz feliz','barraquinha':'bravo feliz','sopa':'feliz curioso serio feliz','cela':'curioso feliz serio triste','gigante':'medo serio medo','velho-amigo':'surpreso surpreso serio determinado','duas-espadas':'determinado curioso serio sereno serio triste','nome':'triste serio sereno triste','ultimo-brinde':'sereno sereno triste'}
# ---------------------------------------------------------------- textos na tela
CLARO,OURO_T,FOGO_T=(255,240,214),(255,206,92),(255,122,44)
def titulos(a,name,u,D,t):
    b=lambda tx,cy,tam,x,cor,al,e0=.12:np.clip(bate(a.astype(np.float32),tx,cy,tam,x,cor,al,.16,e0),0,255).astype(np.uint8);e=em_(name)
    if name=='plaquinha':
        h,f=e('dark')-.05,e('mas')-.16
        if h<=u<f: return b('DARK SOULS 3',270,cabe('DARK SOULS 3',210,900),u-h,CLARO,1-rampa(u,f-.16,f))
    if name=='gigante':
        h,f=e('yhorm')-.02,e('um',1)-.12
        if h<=u<f: return b('YHORM',290,cabe('YHORM',270,860),u-h,FOGO_T,1-rampa(u,f-.16,f),.2)
    return a
# ---------------------------------------------------------------- sons
CORTE=.35
P_=lambda n,a,passo=.34,v=.30,s='3d/bota_pisa':[(s,a+passo*i,v) for i in range(n)]
def _ev_brinde(d):
    h=em('brinde','só')-.05;return [('whoosh',.0,.40),('3d/tchibum',.05,.30,.5),('whoosh',.95,.42),('3d/toc',1.18,.95),('impact',1.20,.72),('3d/tchibum',1.22,.44,.7),('whoosh',1.30,.55),('3d/tomba',1.95,.55),('3d/lata',2.72,.75),('3d/tomba',2.70,.70),('3d/toc',3.0,.34),('3d/ronquinho',3.02,.62,1.0),('3d/golpe_luz',h+.35,.20,.8),('3d/passo_gigante',h+.55,.85),('3d/vento',h,.32,d-h),('3d/ronquinho',4.35,.30,1.0)]
def _ev_feliz(d):
    e=em_('feliz-demais');c2,c3,c4=e('brinda')-.10,e('dorme')-.55,e('mas')-.14;return [('3d/vento',0,.28,c4),('3d/assobio',.15,.50,2.4),*P_(6,.15,.52,.28),('3d/racha',.55,.44,.7),('3d/ruir',1.35,.62,1.6),('3d/lata',e('ri')+.02,.40),('3d/toc',c2+.32,.85),('3d/tchibum',c2+.34,.30,.5),('3d/toc',c2+1.52,.50),('3d/lata',c3+.05,.44),('3d/ronquinho',e('dorme')-.05,.55,.9),('3d/tombo_longe',c3+.4,.50),('3d/vento',c4,.34,d-c4),*P_(4,c4+.3,.52,.16)]
def _ev_ceroula(d):
    e=em_('ceroula');c1,c2=e('eu')-.12,e('quase')-.14;return [*P_(10,.05,.285,.40),('3d/lata_treme',.1,.44,1.2),('3d/lata_treme',1.5,.40,1.2),('whoosh',e('roubaram')-.1,.35),('3d/grilos',0,.20,c1),('3d/rangido',c1+.3,.24,.6),('3d/vento',c1,.20,c2-c1),('3d/plim',c2+.10,.50),('3d/tchibum',c2+.12,.36,.6),('3d/duvida',c2+.55,.30)]
def _ev_plaquinha(d):
    e=em_('plaquinha');h=e('cebolão');b=e('aqui')-.12;c=e('chama');return [('3d/rangido',.05,.24,.6),('3d/toc',e('siegward')-.05,.60),('impact',e('dark')-.05,.55),('3d/feira',e('mas')-.1,.16,h-e('mas')),('3d/duvida',e('ninguém')-.15,.44),('3d/toc',h-.02,.85),('impact',h,.52),('3d/turba',h+.05,.42,2.0),('3d/toc',h+.45,.45),('3d/toc',h+.80,.45),('3d/plim',e('formato')-.3,.46),('3d/toc',e('formato')+.1,.30),('3d/liga',b+.02,.44),('3d/turba',c-.05,.36,1.6),('3d/confete_',c,.34)]
def _ev_dois(d):
    e=em_('dois-ceboloes');c=e('dublador')-.50;h=e('dois');return [('3d/porta',.0,.50),*P_(5,.10,.27,.34),('3d/lata',1.25,.34),('impact',e('siegmeyer')-.05,.46),('whoosh',e('terra')-.1,.30),('3d/lata',e('armadura')-.05,.60),('3d/lata_treme',e('risada')-.1,.46,.9),('3d/liga',c+.05,.44),('3d/plim',e('dublador'),.40),('3d/carimbo',h-.12,.66),('3d/carimbo',h+.10,.66)]
def _ev_demonio(d):
    e=em_('demonio');b1,b2=e('depois')-.12,e('quando')-.34;h=e('fogo');cs=e('brinde')-.06;co=e('cochilo');return [('3d/elevador',0,.55,b1),('3d/corrente',.2,.36,1.0),('3d/corrente',1.5,.36,1.0),('3d/duvida',e('perdido')-.2,.34),('3d/rosnado',b1+.05,.85,1.4),*P_(8,b1+.05,.24,.40),('3d/lava_ronca',b1,.44,b2-b1),('blade',h-.42,.72),('3d/explode',h-.22,.85),('impact',h-.16,.70),('3d/ruir',b2,.34,1.0),('3d/toc',cs,.85),('3d/tchibum',cs+.03,.34,.5),('3d/lata',co+.10,.48),('3d/ronquinho',co+.25,.60,.9)]
def _ev_barraquinha(d):
    e=em_('barraquinha');b=e('joguei')-.16;r=e('risada')-.05;return [*[('3d/moeda_cai',.22+.44*i,.55) for i in range(6)],('3d/grilos',0,.18,b),('whoosh',b+.05,.50),('3d/lata',b+.62,.60),('whoosh',b+.30,.40),('3d/lata',b+.90,.52),('3d/tchibum',b+1.05,.30,.5),('3d/lata_treme',e('ouvir')-.25,.30,.7),('3d/sopro',r-.02,.72,1.0),('whoosh',r+.02,.55),('3d/lata_treme',r+.05,.46,1.0)]
def _ev_sopa(d):
    e=em_('sopa');p=e('parou')-.05;h=e('brindou')+.02;z=e('dormiu');return [('3d/vento',0,.26,5.),('3d/vento',5.,.30,e('aí')-5.),('3d/tchibum',.3,.16,.6),('3d/tchibum',1.4,.16,.6),('3d/tchibum',2.6,.16,.6),('3d/lata',e('sopa'),.28),('3d/toc',p,.40),('3d/coracao',e('promessa')-.3,.40,1.5),('3d/lata',e('desculpa')-.1,.34),('3d/toc',h,.66),('3d/lata',z+.10,.40),('3d/ronquinho',z+.25,.42,.9)]
def _ev_cela(d):
    e=em_('cela');a=e('abri')-.05;b=e('mas')-.14;s_=e('desceu')-.30;return [('3d/vento',0,.16,a),('3d/chave',a-.62,.66),('3d/toc',a-.10,.50),('3d/rangido',a,.62,.8),('3d/lata',a+.5,.40),*P_(4,a+.95,.26,.32),('3d/vento',b,.24,d-b),('3d/lata',b+.5,.26),*P_(6,s_,.33,.36),('3d/lava_ronca',s_,.24,d-s_)]
def _ev_gigante(d):
    e=em_('gigante');b1,b2,b3=e('yhorm')-.12,e('um',1)-.10,e('voltou')-.42;return [('3d/vento',0,.34,b1),*P_(4,.15,.42,.24),('3d/colosso_geme',e('gigante')-.1,.55,1.2),('impact',b1+.08,.72),('3d/lava_ronca',b1,.44,b2-b1),*[('3d/passo_gigante',b2+.25+1.01*i,.60-.07*i) for i in range(4)],('3d/fumaca_',e('fogo')-.2,.36,1.4),('3d/sopro',e('gostava')-.2,.30),('3d/ruir',b3+.10,.60,1.4),('3d/colosso_geme',b3+.25,.75,1.4),('3d/passo_gigante',b3+1.25,.95)]
def _ev_velho(d):
    e=em_('velho-amigo');b1,b2,b3,b4=e('era')-.10,e('olhou')-.20,e('velho')-.10,e('disse')-.28;p=e('promessa');return [('3d/porta',e('porta')-.15,.85),('3d/rangido',e('porta')+.05,.55,1.0),('3d/luz_desce',e('porta')+.3,.34),('impact',b1+.04,.55),('3d/vento',b1,.50,b3-b1),('blade',b1+.10,.55),*P_(4,b2+.05,.34,.36),('3d/colosso_geme',b3-.1,.34,1.2),('blade',e('eu')-.1,.62),('3d/vento',b4,.44,d-b4),('3d/golpe_luz',p-.12,.44,.9),('whoosh',p-.10,.60)]
def _ev_duas(d):
    e=em_('duas-espadas');h=e('gigante')-.02;c1,c2,c3,c4,c5,c6=e('yhorm')-.42,e('uma')-.14,e('outra')-.30,e('amigo')-.30,e('jogo')-.24,e('mas')-.14;d1,d2,d3=e('perder')-.42,e('você')-.26,e('para')-.16
    return [('3d/vento',0,.44,c1),('blade',h-.56,.72),('whoosh',h-.46,.75),('impact',h,.80),('3d/passo_gigante',h+.35,.90),('3d/ruir',h+.3,.40,.8),('3d/vento',c1,.24,c4-c1),('3d/sininho',c1+.1,.30),('blade',c2+.5,.30),('3d/turba',e('desconfiava')-.2,.28,1.0),('3d/plim',e('outra')+.45,.40),('3d/toc',e('amigo')+.10,.80),('3d/tchibum',e('amigo')+.13,.36,.6),('3d/vento',c6,.34,d-c6),('blade',c6+.1,.34),('3d/lava_ronca',d1,.62,d2-d1),('3d/colosso_geme',d1,.72,.8),('3d/coracao',d2,.44,.7),('blade',d3+.06,.80),('whoosh',d3+.12,.80),('impact',d3+.36,.95),('3d/passo_gigante',d3+1.0,.90)]
def _ev_nome(d):
    e=em_('nome');b1,f2,f3,b2=e('cada')-.06,e('brinde')-.22,e('sopa')-.22,e('caminho')-.42;return [('3d/apaga',.5,.36),('3d/lata',.9,.20),('3d/vento',0,.20,b1),('3d/lata_treme',b1+.02,.34,.7),('3d/toc',f2+.55,.66),('3d/tchibum',f3+.05,.20,.6),('3d/vento',b2,.24,d-b2)]
def _ev_ultimo(d):
    e=em_('ultimo-brinde');b1=e('quando')-.20;tl=d-.78-.62;return [('3d/toc',e('brinde')+.10,.44),('3d/lata',e('cochilo')+.35,.26),('3d/vento',0,.09,b1),('3d/vento',b1,.15,d-.8-b1),*P_(3,b1+.15,.36,.20),('3d/toc',tl,.56),('3d/sininho',tl+.02,.34),('3d/sobe',d-1.3,.30,.6),('whoosh',d-.72,.42)]
EV={'brinde':_ev_brinde,'feliz-demais':_ev_feliz,'ceroula':_ev_ceroula,'plaquinha':_ev_plaquinha,'dois-ceboloes':_ev_dois,'demonio':_ev_demonio,'barraquinha':_ev_barraquinha,'sopa':_ev_sopa,'cela':_ev_cela,'gigante':_ev_gigante,'velho-amigo':_ev_velho,'duas-espadas':_ev_duas,'nome':_ev_nome,'ultimo-brinde':_ev_ultimo}
def curvas(S,tot):
    """trilha leve na comedia; some quando ele para de rir; cresce no gigante e na promessa; piano nas lembrancas e do adeus ate o brinde; o fim volta ao volume do comeco"""
    a=lambda c,*k:S[c][0]+em(c,*k);f=lambda c:S[c][0];z=lambda c:sum(S[c]);U='ultimo-brinde';Q='duas-espadas';Vb='velho-amigo'
    T=[(0,.42),(a('brinde','só')-.05,.40),(a('brinde','só')+.3,.14),(z('brinde'),.16),(f('feliz-demais')+.5,.34),(a('feliz-demais','mas')-.3,.34),(a('feliz-demais','mas')+.2,.18),(f('ceroula')+.3,.34),(f('plaquinha')+.4,.34),(z('plaquinha'),.38),(f('dois-ceboloes')+.4,.30),(z('dois-ceboloes'),.32),(f('demonio')+.4,.30),(a('demonio','depois'),.46),(a('demonio','quando')-.3,.44),(a('demonio','quando')+.2,.26),(f('barraquinha')+.4,.32),(z('barraquinha'),.32),(f('sopa')+.5,.28),(a('sopa','parou')-.15,.28),(a('sopa','parou')+.12,.02),(a('sopa','aí')-.1,.02),(a('sopa','aí')+.5,.20),(z('sopa')-.2,.14),(f('cela')+.5,.16),(a('cela','desceu'),.10),(f('gigante')+.3,.28),(a('gigante','voltou'),.44),(z('gigante'),.40),(f(Vb)+.2,.10),(a(Vb,'era')-.15,.10),(a(Vb,'era')+.1,.42),(a(Vb,'velho')-.3,.34),(a(Vb,'amigo')+.1,.12),(a(Vb,'eu'),.36),(z(Vb),.46),(a(Q,'gigante'),.44),(a(Q,'yhorm')-.45,.03),(a(Q,'mas')-.2,.03),(a(Q,'perder'),.34),(a(Q,'para'),.46),(z(Q)-.4,.10),(f('nome')+.3,.0),(z(U)-1.35,.0),(tot-.70,.28),(tot,.42)]
    fo=[(0,.26),(z('brinde')-.1,.20),(z('brinde')+.1,0),(f('sopa')-.05,0),(f('sopa')+.2,.20),(z('sopa')-.1,.20),(z('sopa')+.1,0),(tot-.8,0),(tot-.6,.26),(tot,.26)]
    trecho=lambda p,q,v:(p,q,[(0,v*.8),(1.6,v),(q-p-1.6,v*.95),(q-p,0)]);return sorted(T,key=lambda k:k[0]),fo,[trecho(a(Q,'yhorm')-.40,a(Q,'mas')+.5,.34),trecho(f('nome')-.1,f(U)+.3,.36),trecho(f(U)-.2,f(U)+a(U,'quando')-f(U)+5.6,.27)],.03
MOMENTO={
 'brinde':dict(descobrir='a sombra acaba de crescer',cebolão='a caneca bate na do Donecker e ele sai girando',inteiro='o cavaleiro tomba e ronca',só='a luz esfria',fim='a sombra do gigante cresce na parede'),
 'feliz-demais':dict(ri='corte: a gargalhada de perto',brinda='corte: o brinde com a estátua',dorme='corte: cochila ao pé da estátua',mas='corte: as pegadas',indo='o Donecker olha para nós'),
 'ceroula':dict(roubaram='o ladrão olha para trás e ri',eu='corte: de dentro do poço, olhando para cima',quase='corte: o fundo do poço'),
 'plaquinha':dict(siegward='toque seco na plaquinha',formato='a mão dele na cebola de verdade',dark='texto: DARK SOULS 3',mas='corte: os viajantes',ninguém='os três dão de ombros',cebolão='a plaquinha troca de nome',causa='corte: a cebola no banquinho',aqui='corte: a sala de hoje',chama='o balão CEBOLÃO!'),
 'dois-ceboloes':dict(siegmeyer='batida no nome',aquele='o de tom roxo dá um passo e acena',terra='os dois se olham',armadura='batem na barriga',risada='riem juntos',dublador='corte: o mesmo microfone',mas='corte: o Donecker no meio',dois='as etiquetas 1 e 3'),
 'demonio':dict(perdido='som de dúvida, com o ponto de interrogação',elevador='o elevador desce com ele',depois='corte: o demônio',fogo='o clarão do golpe',quando='corte: sentados nos escombros',brinde='o brinde',cochilo='ele dorme no ombro'),
 'barraquinha':dict(ladrão='o ladrão olha de lado',joguei='corte: o poço',ouvir='o Donecker põe a mão na orelha',risada='o HA HA sobe e leva o chapéu'),
 'sopa':dict(pra='só marca o trecho que volta na cena nome',sopa='ele ri mexendo o panelão',parou='a colher para e a trilha some',falou='corte: o elmo de perto',promessa='ele levanta o rosto',aí='corte: os dois',desculpa='a mão atrás da cabeça',brindou='caneca com tigela',dormiu='dorme na hora'),
 'cela':dict(abri='a grade abre',embora='ele olha para a luz',mas='corte: os dois caminhos',dever='ele vira para a escada',desceu='desce os degraus'),
 'gigante':dict(fogo='sobe o barulho do fogo',gigante='as brasas e os olhos acendem',yhorm='corte: o rosto, com o nome',um_1='corte: a lembrança',povo='a câmera desce até o povo de costas',gostava='eles viram o rosto',voltou='corte: ele se levanta'),
 'velho-amigo':dict(porta='a porta abre com luz dourada',era='corte: o cavaleiro na porta, com a espada do vento',olhou='corte: o gigante segura o braço no ar',velho='corte: o rosto do gigante',amigo='os olhos dele abrandam',disse='corte: o cavaleiro de frente',eu='ergue a espada e põe a mão no peito',promessa='o vento sobe'),
 'duas-espadas':dict(gigante='a lâmina de vento acerta',yhorm='corte: as duas espadas na palma',uma='corte: uma para o povo',desconfiava='o povo recua',outra='corte: a outra para ele',amigo='corte: o brinde com a caneca-barril',jogo='corte: os dois no pôr do sol',mas='corte: a espada de perto',perder='corte: o gigante em chamas',você='corte: o elmo de perto',para='corte: o último golpe'),
 'nome':dict(cada='corte: a gargalhada',brinde='corte: o brinde do começo',sopa='corte: a cozinha',caminho='corte: o Donecker, com os dois ao fundo',ele='ele olha para nós'),
 'ultimo-brinde':dict(amigo='ele abaixa a caneca',só='o Donecker fica triste',armadura='o Donecker chega na armadura vazia',brinde='o brinde, de leve',velho='ergue a caneca para o gigante caído',cochilo='ele se encosta e dorme, sem roncar',quando='corte: outro dia, a armadura vazia',chão='o Donecker se senta do lado')}
DESC={
 'brinde':'Na fogueira, à noite, o cavaleiro-cebola gargalha e estende o canecão para a câmera. Brinda com tanta força que o Donecker sai girando e cai sentado, com espuma no chapéu. Ele tomba no tronco e ronca. A luz esfria, e a sombra de um gigante de coroa cresce na parede.',
 'feliz-demais':'Num mundo cinza, com uma torre caindo, ele passeia com a caneca na mão. Ri, brinda com uma estátua e dorme ao pé dela. Pegadas pontudas seguem até um clarão com fumaça, e o Donecker olha para lá.',
 'ceroula':'O Patches foge de noite com a armadura no saco. De dentro do poço, vemos o Donecker se debruçar com a lanterna. No fundo, o cavaleiro de ceroula de bolinha, com um balde na cabeça, dá tchauzinho.',
 'plaquinha':'O cavaleiro num caixote, com a plaquinha SIEGWARD. Os viajantes dão de ombros. A plaquinha vira CEBOLÃO, e a praça inteira levanta a caneca. Ao lado dele, uma cebola de verdade parece filha. Na sala de hoje, três amigos gritam para a televisão.',
 'dois-ceboloes':'De duas portas de feira, 1 e 3, saem dois cavaleiros iguais, um deles de tom roxo. Viram a cabeça, batem na barriga e riem juntos, falam no mesmo microfone, e o Donecker põe uma etiqueta em cada um.',
 'demonio':'Um elevador de madeira sobe e desce com ele sentado, pensando. Os dois correm para um demônio de pedra em brasa, e um clarão toma tudo. Nos escombros, eles brindam, e ele dorme no ombro do Donecker.',
 'barraquinha':'O Patches vende a armadura no cabide, e o Donecker paga moeda por moeda. Depois joga o elmo e o escudo no poço e escuta. O HA HA sobe com um vento que leva o chapéu.',
 'sopa':'Numa cozinha de pedra, com neve na janela, ele mexe o panelão enquanto o Donecker segura a tigela. A colher para. Só o elmo na luz do fogo. Depois ele pede desculpa, brinda e dorme.',
 'cela':'O Donecker gira a chave, e a grade abre. O cavaleiro sai e olha para a luz. No fim do corredor, à direita o sol, à esquerda uma escada com brilho de fogo. Ele acena para o sol e desce.',
 'gigante':'Uma sala imensa, e o Yhorm no trono de leões. O rosto de brasa, de perto. Na lembrança, ele anda para o fogo enquanto o povo vira as costas. Depois se levanta, e a espada do Donecker parece um palito.',
 'velho-amigo':'A porta abre atrás do Donecker, com luz dourada. É o cavaleiro, com uma espada envolta em vento. O gigante segura o facão no ar, e os olhos abrandam. O cavaleiro ergue a espada, com a mão no peito.',
 'duas-espadas':'Um golpe de vento dobra o gigante. Na lembrança, ele ainda inteiro tem duas espadas na palma: uma vai para o povo, que recua, a outra para o cavaleiro. Eles brindam e veem o sol se pôr. De volta, a espada de perto, o gigante em chamas e o último golpe.',
 'nome':'O cavaleiro com a mão na testa do gigante caído, e as brasas se apagando. Três lembranças rápidas: a risada, o brinde e a sopa. O Donecker de perto, com os dois ao fundo.',
 'ultimo-brinde':'No mesmo enquadramento do começo, num degrau da sala do trono, um brinde de leve. Ele ergue a caneca para o gigante caído e dorme sem roncar. Depois, só a armadura vazia e a caneca. O Donecker se senta, encosta a caneca na dele, e a luz esquenta até o quadro do começo.'}
