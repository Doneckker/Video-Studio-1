""""Bloodborne: o monstro que você não vê" (productions/bloodborne-invisivel)"""
import pecas,cv2
from pecas import *
from pecas import _mk,_em
from invisivel import *
from don import posed,mats
from bichos import caveira,poeira
from objetos import bate
from truques import notas
from gigantes import poeirao,fumaca
from povo import rumo,lampiao,morador,vive
import cenas.dark_souls_3_gundyr as _G
from cenas.bloodborne_monstro import rasgado,cemiterio,tumba
def dn(pose,face=None,o=(0,0,0),yaw=0,t=0,**k): q=posed(pose,face,tuple(o),yaw,t,**k);return q[:3],q[3]   # malha e juntas dele
CAM_I=(V(-16,7,52),V(-5,25,0),56)   # a camera da igreja, igual em parede-vazia, quarenta e gastar
def cam_i(k=0.): e,a,f=CAM_I;return e+V(1.2,.5,-3.)*k,a,f   # k: a respiracao da camera parada
HATP=V(1.6,16.6,7.5)   # onde o chapeu fica, seguro por ninguem
def hat_no_ar(t,o=HATP): return put(chapeu(),V(*o)+V(0,.25*math.sin(t*1.7),0),R=rot('y',20*math.sin(t*.9))@rot('z',13+5*math.sin(t*1.3))@rot('x',-9))
# ---- 1. o gancho. u negativo: ele vindo pela rua (e assim que o video termina)
AG=V(0,0,9.)
def aperta(q,o,k,t):
    """capa e corpo espremidos por dedos que ninguem ve"""
    if k<.01: return q
    P=q[0].copy();y=P[...,1]-o[1];g=np.exp(-((y-4.4)/2.7)**2);f=1-k*g*(.24+.15*np.sin(y*3.5+.4));P[...,0]=o[0]+(P[...,0]-o[0])*f;P[...,2]=o[2]+(P[...,2]-o[2])*f;return P,q[1],q[2]
def telhas(x,o=(5.5,21,2.),n=9,seed=4):
    """telhas e lascas que se quebram sozinhas e caem. x: segundos"""
    if x<0 or x>1.7: return None
    r=np.random.default_rng(seed);m=M()
    for i in range(n):
        d=.07*i;y=x-d
        if y<0: continue
        v=r.uniform(-1,1,3)*V(3.4,1.5,1.2)+V(0,1.2,2.4);p=V(*o)+r.uniform(-1,1,3)*V(1.6,1.,.4)+v*y+V(0,-13*y*y,0)
        if p[1]>.1: box(m,p,(1.0,.16,.8),'x',srgb('#4b5266')*r.uniform(.8,1.3),eul(*(r.uniform(0,360,3)+y*r.uniform(-400,400,3))))
    return static(m) if len(m.t) else None
def gancho(u,t,D=6.46):
    e=em_('agarrado');q0=e('levanta')-.05;sq=e('te',2)-.05;b=e('ela')-.10;yaw=-62
    if u<b:
        y=.30*rampa(u,-.07,.0)+2.4*rampa(u,.0,.55)+1.3*rampa(u,.6,1.5)+10.8*rampa(u,q0,q0+1.1);k=rampa(u,.0,.25)*.55+.45*rampa(u,sq,sq+.3)+.10*max(0,math.sin((u-sq)*19))*(u>sq)
        a=walk(1.15+4.1*u,1.05);c=math.sin(u*15);f=rampa(u,.02,.3);ag=1-.85*rampa(u,sq,sq+.35)
        no={'root':(-7+5*math.sin(u*3.1),0,6*math.sin(u*2.3)),'spine':(-8,10*math.sin(u*4)*ag,0),'head':(-16*ag,24*math.sin(u*5)*ag,0),'thighL':(-34-34*c*ag,0,7),'thighR':(-34+34*c*ag,0,-7),'shinL':(46+30*c*ag,0,0),'shinR':(46-30*c*ag,0,0),'footL':(18,0,0),'footR':(18,0,0),
            'armL':(-34+40*math.sin(u*13+1)*ag,0,88*ag+24),'armR':(-34-40*math.sin(u*13)*ag,0,-88*ag-24),'foreL':(-34,0,0),'foreR':(-34,0,0)}
        tr=.10*rampa(u,sq,sq+.2)*V(math.sin(t*83),math.cos(t*71),0);o=AG+V(3.9*max(0,-u),y,0)+tr;w=mix([0,yaw,0],[0,-18,0],rampa(u,.1,1.0))[1]
        face='feliz' if u<.10 else 'surpreso' if u<q0 else 'medo' if u<sq else expr('dor',ab=.3);q,W=dn(pm(a,no,f),face,o,w,t,wind=.5,maos='solta' if u<.1 else 'aberta',fala=False);q=aperta(q,o,k,t)
        z=rampa(u,q0-.1,q0+1.15);eye=V(3.0+1.6*z,3.4+6.6*z+y*.10*(1-z),22.6+1.6*z);at=V(.3,5.0+y*(.82+.10*z)+1.5*rampa(u,2.55,3.05),8.);po=poeira(AG,u-.02,18,'#8d8796',3,1.1) if 0<u<.6 else None
        L=[rua_i(),q,po,telhas(u-.95),telhas(u-1.25,(-4.4,20,1.),7,9),telhas(u-q0-.5,(4.,26,1.5),8,5),telhas(u-sq-.1,(-3.6,24,1.2),8,6)]
        return tela(join(*L),eye,at,50,'rua_noite',luz_i(t)+[(4.5,y*.8+6,15.5,1.15,.80,.50,9)],shake=.16*rampa(u,sq,sq+.1),t=t,cen=(0,14,0),ext=46)
    x=u-b;ca=.46;y=13.2*(1-(x/ca)**2) if x<ca else 0;z=rampa(x,.5,D-b)
    if x<ca: p={'root':(-24*x/ca,0,10),'armL':(-24,0,132),'armR':(-24,0,-126),'foreL':(-20,0,0),'foreR':(-20,0,0),'thighL':(-70,0,8),'thighR':(-56,0,-8),'shinL':(60,0,0),'shinR':(74,0,0),'head':(-14,0,0)};o=AG+V(-2.,y,0)
    else: j=x-ca;v=math.exp(-5*j)*math.sin(16*j);o=AG+V(-2.,0,0);p=no_piso(t,o,-14,armL=(18,0,32),armR=(18,0,-32),foreL=(-6,0,0),foreR=(-6,0,0),spine=(-7+12*v,0,5*math.sin(j*4)),head=(6+20*v,0,11*math.sin(j*4+.6)))
    q,W=dn(p,'surpreso' if x<ca else expr('dor',ab=.1),o,-14,t,sem=('hat',),maos='aberta' if x<ca else 'solta',fala=False);c=W['head'][0]@V(0,9.3,0)+W['head'][1]
    L=[rua_i(),q,hat_no_ar(t),estrelinhas_i(c,x-ca-.12,5,1.9,3.),poeirao(o,x-ca,22,3,.16,1.1,'#8d8796') if x>ca else None]
    return tela(join(*L),(-7.-.8*z,3.4+.3*z,31.-1.*z),(-.4,5.4+.3*z,6.),62,'rua_noite',luz_i(t)+[(-5.5,6.5,17.5,1.25,.85,.5,10)],shake=.22*math.exp(-7*max(0,x-ca))*(x>ca),t=t,cen=(0,14,0),ext=46)
def s_agarrado(u,D,t):
    """Noite, rua de pedra, igreja alta. Ele vem assobiando e os pés saem do chão: sobe chutando o ar, sem nada em volta. Telhas quebram sozinhas, a capa se aperta em volta dele. Cai sentado, tonto. O chapéu continua lá em cima, flutuando sozinho."""
    return gancho(u,t,D)
def s_parede_vazia(u,D,t):
    """A parede da igreja enche a tela: torre, janela, telhado, nada. Ele joga uma pedrinha para cima, ela bate em alguma coisa no meio do ar e volta para a mão dele."""
    e=em_('parede-vazia');b1=e('você',1)-.12;b2=e('então')-.20
    if u<b1:
        k=rampa(u,.25,2.1);z=sm(u/b1);o=V(-7.5,0,19.5);li=rampa(u,0,.5);p=idle(t,spine=(10*(1-li),0,0),head=(-30*rampa(u,.3,.9),-10,0),armL=(-22-16*math.sin(u*17)*(1-rampa(u,.9,1.2)),0,10),armR=(-22+16*math.sin(u*17)*(1-rampa(u,.9,1.2)),0,-10),foreL=(-52*(1-rampa(u,.9,1.3))-14,0,0),foreR=(-52*(1-rampa(u,.9,1.3))-14,0,0))
        q,_=dn(p,'curioso',o,166,t,sem=('hat',));E,A,F=cam_i(.5*rampa(u,2.,b1));eye=mix((-10.5,5.4,37),E,k);at=mix((-5.5,8.6,10),A,k)
        return tela(join(rua_i(),q,hat_no_ar(t)),eye,at,mix([50]*3,[F]*3,k)[0],'rua_noite',luz_i(t)+[(-11,6,24,1.2,.8,.5,9)],t=t,cen=(0,22,0),ext=52)
    if u<b2:   # do alto: e daqui que ela olha
        x=u-b1;z=sm(x/(b2-b1));o=V(-1.2,0,15.);v=x*2.1;h=max(0,math.sin(min(v,3.1416*2)%3.1416))*1.5
        q,W=dn(idle(t,head=(-38,4*math.sin(u*2),0),spine=(-4,0,0)),None,o,176,t,sem=('hat',),hand=(('R',(-1.0,5.5,1.9)),),maos={'R':'segurar','L':'solta'},pulso={'R':((0,.1,1),(0,1,.1))});a,_=palma(W,'R',.28,.15)
        return tela(join(rua_i(),q,put(pedrinha(),a+V(0,h,0),R=rot('x',u*300))),(3.4-1.4*z,15.6-.8*z,5.0),(-1.,6.2,15.4),44,'rua_noite',luz_i(t,1.1)+[(2.5,11,9.5,1.0,.78,.6,9)],t=t,cen=(0,8,12),ext=30)
    x=u-b2;o=V(-1.4,0,16.);tk=e('foi')-.02-b2;T1=.18;vo=tk+.52;S=V(-2.4,17.8,6.8);p0=idle(t,head=(-34,-6,0),spine=(-5,0,0));ar=rampa(x,0,T1)*(1-rampa(x,tk+.1,vo-.1));hh=mix((-1.1,5.4,1.8),(-1.2,8.3,1.2),ar)
    q,W=dn(p0,'curioso' if x<tk else 'surpreso' if x<vo+.25 else 'medo',o,174,t,sem=('hat',),hand=(('R',tuple(hh)),),maos={'R':'aberta' if T1<x<vo else 'segurar','L':'solta'},pulso={'R':((0,.15,1),(0,1,.1))});a,_=palma(W,'R',.28,.15)
    if x<T1: P=a
    elif x<tk: k=(x-T1)/(tk-T1);P=mix(a,S,k**.8)
    elif x<vo: k=(x-tk)/(vo-tk);P=mix(S,a,k**1.5)+V(0,0,1.6*math.sin(k*3.14))
    else: P=a
    an=x-tk;m=M()
    if 0<an<.45:   # o toque no nada: um anel de ar que treme
        r=.5+6.5*an
        for i in range(26): w=.13*(1-an/.45);f=lambda a_,q_:S+V(q_*math.cos(a_),q_*math.sin(a_),-.3);a0,a1=6.283*i/26,6.283*(i+1)/26;m.quad(f(a0,r),f(a1,r),f(a1,r+w),f(a0,r+w),srgb('#cfd8f2'),'x',v=0,e=1.1)
    z=rampa(x,0,D-b2);return tela(join(rua_i(),q,hat_no_ar(t),put(pedrinha(s=.34),P,R=rot('x',u*400)),static(m) if len(m.t) else None),(-4.6+.5*z,4.6,31.4-1.4*z),(.1,11.2,5),54,'rua_noite',luz_i(t)+[(-6.5,7,22,1.25,.85,.5,10)],shake=.10*math.exp(-9*an)*(an>0),t=t,cen=(0,14,0),ext=46)
def s_um_ponto(u,D,t):
    """O chapéu despenca do céu na cabeça dele. Ele estende as mãos, e cai uma plaquinha: +1. No canto, um olho de luz se desenha e abre uma frestinha. Ele vira a placa atrás do resto do prêmio: não tem."""
    e=em_('um-ponto');h0=e('estranho')+.10;c1=e('ponto')-.39;c2=e('como')-.10;o=V(-1.6,0,17.);yaw=-4
    if u<c1:
        x=u-h0;y=12*max(0,1-((u-h0+.55)/.55)**2) if u<h0 else 0;am=math.exp(-6*max(0,x))*math.sin(20*max(0,x))*(x>0);pede=rampa(u,e('ganha')-.1,e('ganha')+.35);nao=rampa(u,e('não'),e('não')+.15)*(1-rampa(u,c1-.25,c1))
        p=idle(t,spine=(-3+9*am,0,0),head=(-26*(1-rampa(u,h0-.05,h0+.12))+9*am+10*pede,16*math.sin((u-e('não'))*7.5)*nao*.6,0));p['bob']=-.35*am if x>0 else 0;L=[]
        q,W=dn(p,None,o,yaw,t,sem=('hat',),hand=(('L',tuple(mix((1.9,4.6,.7),(.72,5.2,1.9),pede))),('R',tuple(mix((-1.9,4.6,.7),(-.72,5.2,1.9),pede)))) if pede>.01 else None,maos={'L':('solta','aberta',pede),'R':('solta','aberta',pede)},pulso={'L':((.1,.1,1),(0,1,.05),pede),'R':((-.1,.1,1),(0,1,.05),pede)} if pede>.01 else None)
        L=[q,no_chapeu(W,y,(0,0,0) if x>0 else (18*math.sin(u*13),0,12))];z=sm(u/c1);return tela(join(rua_i(),*L,poeira(o+V(0,8,0),x,8,'#b9b2a6',2,.6) if x>0 else None),(2.2-.9*z,6.8,30.4-1.8*z),(-1.5,7.3,15.5),46,'rua_noite',luz_i(t)+[(3.5,8.5,23.,1.25,.88,.55,10)],t=t,cen=(0,8,12),ext=30)
    if u<c2:
        x=u-c1;tc=.32;y=7*max(0,1-(x/tc)**2);gi=360*(1-min(1,x/tc))+0;am=math.exp(-7*max(0,x-tc))*math.sin(22*max(0,x-tc))*(x>tc);z=sm(x/(c2-c1))
        q,W=dn(idle(t,head=(17+6*am,0,0),spine=(3,0,0)),'surpreso' if x<.9 else 'feliz',o,yaw,t,hand=(('L',(1.15,5.45-.2*am,2.0)),('R',(-1.15,5.45-.2*am,2.0))),maos='segurar',pulso={'L':((-.35,.45,1),(-1,.2,.1)),'R':((.35,.45,1),(1,.2,.1))});a=(palma(W,'L',.1,.2)[0]+palma(W,'R',.1,.2)[0])/2+rot('y',yaw)@V(0,.75,.18)
        return tela(join(rua_i(),q,put(premio(),a+V(0,y,0),s=.98,R=rot('y',yaw)@rot('x',-8+gi))),(-.6-.4*z,7.7,28.9-.9*z),(-1.72,7.1,18.),52,'rua_noite',luz_i(t)+[(2.2,8.,23.4,1.3,.95,.6,9)],t=t,cen=(0,7,15),ext=18)
    x=u-c2;v1=.35;v2=e('agora')-c2-.1;v3=e('pouquinho')-c2;g=180*rampa(x,v1,v1+.35);sh=rampa(x,v1+.5,v1+.6)*(1-rampa(x,v2-.3,v2-.15));so=rampa(x,v2,v2+.35);sb=.35*sh*math.sin(x*34);z=sm(x/(D-c2));ol=rampa(x,v3,v3+.25)
    ph=(18*(1-so)-5*so,24*ol,0)
    if so<.02: ha=(('L',(1.15,5.45+sb,2.0)),('R',(-1.15,5.45+sb,2.0)));pu={'L':((-.35,.45,1),(-1,.2,.1)),'R':((.35,.45,1),(1,.2,.1))};ma='segurar'
    else: ha=(('L',tuple(mix((1.15,5.45,2.0),(2.25,5.5,1.0),so))),('R',tuple(mix((-1.15,5.45,2.0),(-2.2,5.5,1.1),so))));pu={'L':((.5,.2,1),(0,1,.1),so),'R':((-.3,.5,1),(.6,.5,.3),so)};ma={'L':('segurar','aberta',so),'R':'segurar'}
    q,W=dn(idle(t,head=ph,spine=(3-5*so,0,0)),None,o,yaw,t,hand=ha,maos=ma,pulso=pu);a=(palma(W,'L',.1,.2)[0]+palma(W,'R',.1,.2)[0])/2+rot('y',yaw)@V(0,.75,.18)
    if so>.01: b_=palma(W,'R',.16,.35,.25)[0]+V(-.35,.62,.10);a=mix(a,b_,so)
    return tela(join(rua_i(),q,put(premio(),a,s=.98,R=rot('y',yaw)@rot('z',18*so)@rot('x',-8)@rot('y',g))),(.5-1.3*z,7.7,29.4-.9*z),(-1.75,7.2,18.),52,'rua_noite',luz_i(t)+[(2.6,8.4,23.6,1.3,.92,.58,10)],t=t,cen=(0,7,15),ext=18)
# ---- 4. o numero sobe
@unico
def mirante():
    """parapeito no alto, com ameias, de onde ele ve a cidade"""
    m=M();c=srgb('#5f586b');box(m,(0,8,40),(15,17,7),'x',c*.8);box(m,(0,16.6,40),(16.4,1.2,8.4),'x',c*1.15)
    for i in range(5):
        if i!=2: box(m,(-6.8+3.4*i,18.2,36.4),(1.9,2.1,1.1),'x',c*1.1)
    return static(m)
@unico
def portao(furo=1):
    """parede de pedra alta (plano z=0) com vao de 10 por 17 e chao de laje"""
    m=M();r=np.random.default_rng(6);blocos(m,-26,26,0,34,0,'#5b5563',9,(-5,5,0,17) if furo else None);c=srgb('#4e4954')
    for s in(-1,1): box(m,(s*5.5,8.6,.35),(1.1,17.2,1.2),'x',c*1.5)
    box(m,(0,17.7,.35),(12.4,1.3,1.3),'x',c*1.5)
    for i in range(-9,10):
        for k in range(-9,9): a=V(i*3.-1.5,0,k*3.);m.quad(a,a+[2.9,0,0],a+[2.9,0,2.9],a+[0,0,2.9],c*r.uniform(.75,1.12),'x')
    return static(m)
@unico
def vulto_g():
    """sombra de um chefe enorme: ombros, chifres e bracos. 15 de altura, olhos em olhos_g()"""
    m=M();c=srgb('#0b070b');lathe(m,[(0,3.6),(5,3.0),(9,4.6),(10.6,3.4),(11.6,1.2)],'x',c,seg=9,sz=.6);elipsoide(m,(0,12.4,.6),(1.7,2.1,1.5),'x',c,6,9)
    for s in(-1,1): tubo(m,[(s*1.0,13.6,.5),(s*3.0,15.2,.3),(s*3.4,17.6,.6)],[.55,.38,.03],c,6);tubo(m,[(s*4.0,9.6,.2),(s*6.2,6.2,1.2),(s*5.0,2.4,3.0)],[1.2,.95,.7],c,7);[spike(m,V(s*5.0+.5*f,2.4,3.),V(s*4.8+1.0*f,.5,4.2),.3,'x',c) for f in(-1,0,1)]
    return static(m)
def olhos_g(k):
    m=M();[elipsoide(m,(s*.72,12.7,2.0),(.36,.17*k+.01,.14),'x',srgb('#ff3a22'),4,8,v=0) for s in(-1,1)];return lum(static(m),2.4)
@unico
def porta_f():
    """detalhe da porta: tabuas e o espelho de latao com o buraco da fechadura em (0,6.3), 1.0 por 2.0"""
    m=M();r=np.random.default_rng(3);w=srgb('#54372a')
    for i in range(9): box(m,(-9+2.2*i,9,-.9),(2.12,18,.5),'x',w*r.uniform(.8,1.15))
    for y in(1.6,11.4): box(m,(-.2,y,-.6),(20,.9,.4),'x',srgb('#2e2b30'));[lathe(m,[(0,.22),(.16,.10)],'x',srgb('#57525a'),(-8+2.2*i,y,-.4),rot('x',90),seg=6) for i in range(8)]
    P=[(.62*math.sin(a),6.9+.62*math.cos(a)) for a in np.linspace(-2.6,2.6,11)]+[(.52,5.3),(-.52,5.3)];B=[(1.9*math.sin(a),6.3+2.7*math.cos(a)) for a in np.linspace(-2.75,2.75,11)]+[(.72,3.8),(-.72,3.8)];c=srgb('#b0803a')
    for i in range(13):
        a,b,p,q=P[i],P[(i+1)%13],B[i],B[(i+1)%13];m.quad(V(*a,-.34),V(*p,-.34),V(*q,-.34),V(*b,-.34),c*(1.1 if i%2 else .95),'x');m.quad(V(*a,-.34),V(*b,-.34),V(*b,-1.0),V(*a,-1.0),c*.5,'x')
    for x,y in((0,8.5),(0,4.1)): lathe(m,[(0,.17),(.12,.08)],'x',c*.6,(x,y,-.34),rot('x',90),seg=6)
    for i in range(-5,6):
        for k in range(8): a=V(i*3.-1.5,0,k*3.-1);m.quad(a,a+[2.9,0,0],a+[2.9,0,2.9],a+[0,0,2.9],srgb('#4e4954')*r.uniform(.75,1.12),'x')
    return static(m)
def olho_f(ab,dx,t):
    """o olho de alguem do outro lado do buraco"""
    m=M();p=[V(x,y,-.98) for x,y in((-.7,5.2),(.7,5.2),(.7,7.6),(-.7,7.6))];m.quad(*p,srgb('#0a0709'),'x',v=0)
    if ab>.02:
        elipsoide(m,(0,6.72,-1.25),(.92,.92,.66),'x',srgb('#efe3cf'),7,12,v=.02);k0=len(m.e);o=V(dx*.22,6.72,-.62);lathe(m,[(0,.40),(.05,.36)],'x',srgb('#c9491f'),o,rot('x',90),seg=12);m.e[k0:]=[.6]*(len(m.e)-k0);lathe(m,[(.05,.20),(.09,.16)],'x',srgb('#120808'),o,rot('x',90),seg=10)
        for s,c in((1,'#6b4a44'),(-1,'#5c3f3b')): y=6.72+s*(.02+.72*ab);m.quad(V(-.9,y,-.45),V(.9,y,-.45),V(.9,y+s*1.1,-.45),V(-.9,y+s*1.1,-.45),srgb(c),'x',v=0)
    q=static(m);k=(q[0][...,2].min(1)>-.9)&(np.abs(q[0][...,1]-6.7).max(1)>.6)&(q[2]<.1);q[0][k,:,2]=-.96;return q
@unico
def papel(am=0):
    """bilhete de 2.2 x 2.8 com linhas tortas e um lacre; am=1: amassado numa bola"""
    m=M();c=srgb('#dccba4')
    if am:
        r=np.random.default_rng(2);elipsoide(m,(0,0,0),(.62,.56,.6),'x',c,6,8,v=.12);q=static(m);q=(q[0]+r.normal(0,.03,q[0].shape),q[1],q[2]);return q
    box(m,(0,0,0),(2.2,2.8,.05),'x',c)
    for i in range(6): box(m,(-.08+.05*(i%3),.95-.34*i,-.04),(1.5-.2*(i%2),.07,.02),'x',srgb('#4a3426'))
    lathe(m,[(0,.34),(.08,.26)],'x',srgb('#a02a22'),(0,-.55,.03),rot('x',90),seg=9);return static(m)
def s_numero_sobe(u,D,t):
    """BLOODBORNE sobre a cidade de torres. Ele abre uma porta enorme, dá com uma sombra gigante e fecha. Lê um bilhete e joga longe. Espia a fechadura, e um olho espia de volta. Põe um crânio no ouvido, e o crânio cochicha. Por último, a rua inteira muda de cor."""
    e=em_('numero-sobe');b1=e('ele')-.14;b2=e('ou')-.06;b3=e('melhor')-.14;b4=e('tem')-.16;b5=e('conforme')-.16
    if u<b1:
        z=sm(u/b1);q,_=dn(idle(t,head=(-4,14*math.sin(u*1.1),0),armL=(-6,0,11),armR=(-6,0,-11)),None,(0,17.2,39.5),176,t,wind=.9)
        return tela(join(cidade_i(),mirante(),q,motes(t,60,(0,26,30),(40,24,30),8,'#aeb6d8',.07,-.5,.5)),(-7+5*z,25.+2*z,58.5+3*z),(0,24.4,30),50,'rua_noite',[(-7,28,50,1.5,.95,.6,13)],t=t,cen=(0,20,20),ext=60)
    if u<b2:
        x=u-b1;ab=e('sobe')-b1;ch=e('chefe')+.02-b1;k=rampa(x,ab-.12,ab+.5)*(1-rampa(x,ch+.10,ch+.24));ol=rampa(x,e('encara')-b1+.02,e('encara')-b1+.20);su=rampa(x,ch-.14,ch+.02);z=sm(x/(b2-b1));cr=rampa(x,ab+.2,ch)
        o=V(.3,0,4.6+1.0*su);emp=1-rampa(x,ab+.35,ab+.6);p=idle(t,spine=(7*emp-10*su,0,0),head=(-20*cr+4*emp,0,0),armL=(-60*su,0,8+50*su),armR=(-60*su,0,-8-50*su));p['bob']=.5*math.sin(min(1,max(0,(x-ch+.14)/.25))*3.14)
        fe=rampa(x,ch+.02,ch+.16);ha=(('L',(1.0,5.5,2.1)),('R',(-1.0,5.5,2.1)));q,W=dn(p,'surpreso',o,180,t,hand=ha if emp>.5 or fe>.3 else None,maos='aberta',pulso={'L':((0,1,.8),(0,-.6,1)),'R':((0,1,.8),(0,-.6,1))} if emp>.5 or fe>.3 else None)
        an=86*k;m=M();c=srgb('#5b1712');m.quad(V(-40,-2,-30),V(40,-2,-30),V(40,40,-30),V(-40,40,-30),c,'x',v=0,e=.55)
        L=[portao(),q,put(folha(5.,17.),(-5,0,-.2),R=rot('y',an)),put(folha(5.,17.),(5,0,-.2),R=rot('y',180-an)),static(m),put(vulto_g(),(0,-8+8.5*cr,-15),s=1.25),put(olhos_g(ol),(0,-8+8.5*cr,-15),s=1.25),poeirao((0,0,1.5),x-ch-.24,20,4,.22,.9,'#8d8796')]
        return tela(join(*L),(6.4-1.2*z,6.2,25.5-2.*z),(.2,7.6,0),52,'breu_i',[(-9,9,15,2.2,1.25,.6,13),(0,10,-8,2.8*k,.55*k,.35*k,20)],shake=.25*math.exp(-9*max(0,x-ch-.2))*(x>ch+.2),t=t,cen=(0,8,0),ext=32)
    if u<b3:
        x=u-b2;am=e('era')-b2+.02;z=sm(x/(b3-b2));o=V(6.,0,13.);jo=rampa(x,am,am+.16);la=rampa(x,am+.16,am+.34);ler=1-rampa(x,am-.1,am)
        ha=(('L',tuple(mix(mix((1.12,5.9,2.0),(.35,5.8,1.9),jo),(1.4,4.8,1.0),la))),('R',tuple(mix(mix((-1.12,5.9,2.0),(-.35,5.8,1.9),jo),(-2.2,7.0,1.3),math.sin(min(1,max(0,(x-am-.16)/.3))*3.14)*.8+.2*la))))
        q,W=dn(idle(t,head=(15*ler-8*la,(7*math.sin(x*9)*ler),0),spine=(3-9*la,12*la,0)),'curioso' if x<am-.28 else 'surpreso' if x<am+.10 else 'bravo',o,8,t,hand=ha,maos='segurar' if la<.5 else {'L':'solta','R':'aberta'});a=(palma(W,'L',.1,.2)[0]+palma(W,'R',.1,.2)[0])/2
        if x<am: pp=put(papel(),a+V(.05,.25,.52),yaw=8,R=rot('y',8)@rot('x',-16))
        elif x<am+.18: pp=put(papel(1),a+V(0,.1,.3),s=.95-.2*jo,R=eul(x*700,x*500,0))
        else: y=x-am-.18;pp=put(papel(1),a+V(-7.5*y,1.+7*y-15*y*y,9.5*y),s=.75,R=eul(x*900,x*600,0))
        return tela(join(rua_i(),q,pp),(6.9-.5*z,7.7,25.3-.7*z),(6.1,7.5,13.4),51,'rua_noite',luz_i(t)+[(2.5,8.4,19,1.25,.9,.58,9)],t=t,cen=(6,7,12),ext=18)
    if u<b4:
        x=u-b3;ol=e('ter')-b3-.02;z=sm(x/(b4-b3));ab=rampa(x,ol,ol+.10);pu=rampa(x,ol+.16,ol+.32);o=V(3.4+1.0*pu,0,2.2+1.5*pu);p=idle(t,spine=(20*(1-pu)-12*pu,0,0),head=(4*(1-pu)-8*pu,0,-6*(1-pu)),armL=(-50*pu,0,10+60*pu),armR=(-50*pu,0,-10-60*pu));p['bob']=-.55*(1-pu)+.55*math.sin(min(1,max(0,(x-ol-.16)/.3))*3.14)
        q,W=dn(p,'curioso' if x<ol+.12 else 'medo',o,-118-16*pu,t,hand=(('R',(-.9,5.3,1.9)),) if pu<.3 else None,maos={'R':'aberta','L':'solta'} if pu<.3 else 'aberta',pulso={'R':((0,1,.8),(0,-.6,1))} if pu<.3 else None)
        return tela(join(porta_f(),olho_f(ab*(1-.9*(abs(x-ol-.55)<.05)),math.sin(x*6)*.5+.6*pu,t),q),(-2.9+.5*z,7.2,14.0-1.*z),(2.0,7.2,.8),54,'breu_i',[(-3.5,10,7,2.6,1.6,.8,11),(0,6.7,1.2,.5*ab,.3*ab,.15*ab,4)],t=t,cen=(1,6,2),ext=14)
    if u<b5:
        x=u-b4;us=e('usa')-.1-b4;qi=e('ideia')-.45-b4;b_=e('você',1)-.12-b4;z=sm(x/(b5-b4));o=V(-7.,0,13.5);ou=rampa(x,us-.35,us+.02)*(1-rampa(x,qi+.1,qi+.6));coc=(x>us)*(x<qi+.1)
        h=mix((-.95,5.35,2.0),(-2.42,6.55,.75),ou);q,W=dn(idle(t,head=(13*(1-ou)*(x<us),12*ou*0-14*(1-ou)*(x<us),-9*ou),spine=(2,0,0)),'curioso' if x<us+.45 else 'surpreso' if x<qi else 'ironico',o,6,t,hand=(('R',tuple(h)),),maos={'R':'aberta','L':'solta'},pulso={'R':(tuple(mix((.3,.1,1),(-.35,.1,1),ou)),(0,1,.05))})
        a,_=palma(W,'R',.10,.15);m=M();tr=coc*.05*math.sin(x*38);caveira(m,a+V(0,-.02+abs(tr),0),rot('y',mix([12]*3,[78]*3,ou)[0])@rot('x',5*coc*math.sin(x*38)),.92);L=[rua_i(),q,static(m)];ca=W['head'][0]@V(-1.62,8.0,.1)+W['head'][1]
        for i in range(4):
            k=((x-us)*1.25+i/4)%1
            if coc and x-us>k*.8: L.append(gota_c(mix(a+V(.25,.55,.45),ca,k)+V(0,.30*math.sin(k*3.14),.25*math.sin(k*6+i)),.20*math.sin(k*3.14)+.02))
        pt=x>b_;zz=rampa(x,b_,b5-b4)
        return tela(join(*L),(-5.6-.6*z,7.3,25.4-.7*z) if not pt else (-9.2+.5*zz,7.9,22.6-.5*zz),(-7.1,7.5,13.8) if not pt else (-7.9,8.2,13.8),51 if not pt else 51,'rua_noite',luz_i(t)+[(-3.2,8.6,19.8,1.25,.9,.58,9)],t=t,cen=(-6,7,12),ext=18)
    x=u-b5;mu=rampa(x,e('mundo')-b5-.05,e('muda',1)-b5+.25);z=sm(x/(D-b5));o=V(-5.5,0,19);q,_=dn(idle(t,head=(-14*mu,-34*math.sin(x*1.9)*(1-.4*mu),0)),'curioso' if mu<.3 else 'surpreso',o,20,t,wind=.3+.5*mu)
    return tela(join(rua_i(),q,motes(t,int(90*mu)+1,(-4,10,16),(34,24,30),8,'#b48aff',.10,1.3,1.6)),(-13.5+3*z,4.0,39.5-2.0*z),(-2.2,12.2,8),58,clima('rua_noite','rua_roxa',mu),luz_i(t,1.,tuple(mix((3.0,1.5,.55),(1.1,.9,3.2),mu)))+[(-9,7,27,*mix((1.25,.85,.5),(.95,.7,1.15),mu),10)],t=t,cen=(0,20,0),ext=50)
# ---- 5. a lanterna
@unico
def lamp_azul(k=1):
    q=lampiao()[0];c=q[1].copy();c[q[2]>.1]=srgb('#6fb7ff');return q[0],c,np.where(q[2]>.1,3.0,0)
def raio_az(a,b,x,dur=.26):
    """o tiro da lanterna: um risco azul de a ate b e o rastro que some"""
    if x<0 or x>dur+.35: return None
    a,b=V(*a),V(*b);k=min(1,x/dur);r=max(0,(x-.10)/dur);m=M();p=mix(a,b,min(1,r));q=mix(a,b,k);d=(b-a)/np.linalg.norm(b-a);w=.62*(1-max(0,x-dur)/.35)
    if np.linalg.norm(q-p)>.2: lathe(m,[(0,.03),(np.linalg.norm(q-p)*.8,w),(np.linalg.norm(q-p),.05)],'x',srgb('#8fd0ff'),p,align(V(0,1,0),d),seg=6)
    r_=np.random.default_rng(3)
    for i in range(14): kk=i/14;c=mix(a,b,kk)+r_.normal(0,.32,3)*(1+x*3);s=.16*max(0,1-abs(x-kk*dur)/.35);[box(m,c,(s,s,s),'x',srgb('#bfe4ff'),eul(i*40,x*500,0))] if s>.02 else None
    return lum(static(m),2.6) if len(m.t) else None
def hom_lant(x,z,yaw,t,azul=0,ergue=0.,anda=1):
    """o encapuzado da lanterna. Devolve malha, ponto da luz"""
    s=math.sin(t*5.2)*anda;q,I_=gente('#3f4250','#77695e',3,capuz=True,inc=7-5*ergue,br=(-26-62*ergue,0,-8),fr=(-34+22*ergue,0,0),bl=(-10+14*s,0,9),olhos='#8fd0ff' if azul else None);h=V(*I_['R']);l=lamp_azul() if azul else lampiao()[0];R=rot('y',yaw);P=V(x,.10*abs(s),z)
    return join(put(q,P,yaw,1.12),put(l,P+R@(h*1.12)+V(0,-.12,0),R=rot('z',7*s)@rot('x',6*math.sin(t*3)),s=1.12)),P+R@(h*1.12)+V(0,-1.25,0)
HL=V(7.2,0,9.6)
def s_lanterna(u,D,t):
    """O encapuzado da lanterna passa pela esquina de sempre, e ele acena. Hoje a lanterna acende azul, e um raio passa raspando no chapéu dele. Close: a mão continua no ar, e a aba solta fumaça."""
    e=em_('lanterna');b1=e('começa')-.14;b2=e('obrigado')-.14;tr=e('magia')+.06;o=V(-3.6,0,20.5)
    ac=V(1.75,7.9,.9)
    if u<b1:
        z=sm(u/b1);xh=16.5-3.1*u;q,W=dn(idle(t,head=(0,-8+10*z,4)),None,o,128,t,hand=(('R',(-2.55,7.8+.1*math.sin(u*9),.7)),),maos={'R':'aberta','L':'solta'},pulso={'R':((.45*math.sin(u*9)-.1,1,0),(0,0,1))});g,l=hom_lant(xh,HL[2],-90,u*1.1)
        return tela(join(rua_i(),q,g),(-9.0+.8*z,7.6,35.-.8*z),(1.3,7.3,13),50,'rua_noite',luz_i(t)+[(*l,2.2,1.2,.45,7),(-7.5,7,26,1.2,.82,.5,9)],t=t,cen=(2,7,13),ext=24)
    if u<b2:
        x=u-b1;k=rampa(x,.12,.55);az=x>.30;z=sm(x/(b2-b1));g,l=hom_lant(HL[0],HL[2],mix([-90]*3,[-42]*3,rampa(x,0,.35))[0],t,az,k,0);tx=u-tr;hp=o+V(.2,10.55,.3);gi=rampa(tx,.20,.5)
        q,W=dn(idle(t,head=(-10*math.sin(min(1,max(0,tx-.18)/.3)*3.14),0,0)),'feliz' if tx<.15 else 'surpreso',o,128,t,sem=('hat',),hand=(('R',(-2.55,7.8+.1*math.sin(u*9)*(tx<.1),.7)),),maos={'R':'aberta','L':'solta'},pulso={'R':((.45*math.sin(u*9)*(tx<.1)-.1,1,0),(0,0,1))})
        car=rampa(u,tr-.55,tr)*(tx<.04);bl=np.array([1.2,2.4,4.4])*(.5*az+1.3*car+2.0*max(0,1-abs(tx)/.14));L=[rua_i(),q,no_chapeu(W,.35*math.sin(min(1,max(0,tx-.16)/.32)*3.14),(0,70*gi,-9*rampa(tx,.16,.24))),g,raio_az(l,l+(hp-l)*1.9,tx)]
        if car>.05: L.append(motes(t*3,int(26*car),l,(3.2*(1.3-car),)*3,5,'#9fd6ff',.10,1.,2.6,.2))
        return tela(join(*L),(-7.0+.7*z,7.8,35.4-.9*z),(1.7,7.2,12),49,'rua_noite',luz_i(t,.8)+[(*(l if tx<0 else mix(l,hp,min(1,tx/.2))),*bl,12),(-7.5,7,27,1.1,.78,.5,9)],shake=.16*math.exp(-8*max(0,tx))*(tx>0),t=t,cen=(2,7,13),ext=24)
    x=u-b2;z=sm(x/(D-b2));q,W=dn(idle(t,head=(2,-4,-3),spine=(1,0,0)),'serio' if u<e('conhecimento')+.1 else 'ironico',o,128,t,sem=('hat',),hand=(('R',(-2.55,7.8,.7)),),maos={'R':'aberta','L':'solta'},pulso={'R':((-.1,1,0),(0,0,1))});R=rot('y',128);ab=W['head'][0]@V(1.55,9.12,1.7)+W['head'][1]
    br=M();elipsoide(br,ab,(.30,.12,.30),'x',srgb('#ff8a3a'),4,7);return tela(join(rua_i(),q,no_chapeu(W,0,(0,70,-9)),lum(static(br),1.5+.5*math.sin(t*14)),fumaca([ab,ab+V(.3,1.5,0),ab+V(-.5,3.4,.2),ab+V(.4,5.6,0)],t,46,.34,3,.75,'#8a8794',.45)),tuple(o+R@V(2.4-1.*z,8.3,12.4-.9*z)),tuple(o+R@V(-.5,8.7,0)),48,'rua_noite',luz_i(t)+[(*(o+R@V(4,8.6,7)),1.25,.9,.6,9)],t=t,cen=(0,7,16),ext=20)
# ---- 6. o canto
@unico
def corredor_i():
    """corredor de pedra (x de -6 a 6) que vira para a direita no fundo (z=-27)"""
    def par(a,b,seed,h=17): m=M();blocos(m,a,b,0,h,0,'#5a5866',seed);return static(m)
    m=M();r=np.random.default_rng(5);c=srgb('#4a4752')
    for i in range(-3,7):
        for k in range(-11,9): a=V(i*3.,0,k*3.);m.quad(a,a+[2.9,0,0],a+[2.9,0,2.9],a+[0,0,2.9],c*r.uniform(.75,1.15),'x')
    for k in range(-9,8,3): box(m,(0,16.4,k*3.),(13,1.2,1.4),'x',c*1.2);[box(m,(s*5.7,8,k*3.),(.9,16,1.3),'x',c*1.35) for s in((-1,1) if k>-6 else (-1,))]
    m.quad(V(-7,17,26),V(20,17,26),V(20,17,-30),V(-7,17,-30),c*.4,'x')
    return join(static(m),put(par(-27,24,3),(-6,0,0),90),put(par(-24,15.5,4),(6,0,0),-90),put(par(-7,22,5),(0,0,-27)))
def nota_torta(i,p,t,s=1.):
    """nota de fumaca, torta e meio desmanchada"""
    import moderno;q=moderno.nota_musical(i);P=q[0].copy();P[...,0]+=.22*np.sin(P[...,1]*3+t*3+i);P[...,2]+=.15*np.cos(P[...,1]*2.4+t*2+i);r=np.random.default_rng(i);k=r.uniform(.75,1.2,len(q[2]));return put((P,srgb('#8fb89a')[None]*k[:,None],np.full(len(q[2]),.55)),p,0,s,R=rot('z',26*math.sin(t*1.3+i*2)))
def notas_i(t,a,b,n,s,vel=.32,seed=0,ate=1.):
    L=[]
    for i in range(n):
        k=(t*vel+i/n)%1;q=mix(a,b,k)+V(1.3*math.sin(k*7+i*2+seed),.9*math.sin(k*9+i),0);L.append(nota_torta(i,q,t,s*min(1,k*6)*min(1,(1-k)*5)+1e-3))
    return join(*L)
def sombra_canta(t,k=1.):
    """a sombra comprida balancando na parede do fundo"""
    from povo import morador,vive
    q,_=morador('vulto',{'spine':(0,0,13*math.sin(t*3.1)),'head':(-22,0,16*math.sin(t*3.1+.5)),'armL':(-20,0,40+22*math.sin(t*3.1)),'armR':(-20,0,-40+22*math.sin(t*3.1)),'foreL':(-50,0,0),'foreR':(-50,0,0)},'neutro',(0,0,0),0,t);T=q[0]*V(1.25,1.95,1);T=T+V(2.6,-2.6,0);Z=T[...,2];T=T.copy();T[...,2]=-26.72+.05*(Z-Z.min())/max(1e-6,np.ptp(Z));n=len(q[2]);return T,np.tile(srgb('#07080c'),(n,1)),np.full(n,.001)
def ponta_pe(ph,am=1.):
    p=walk(ph,.55*am,spine=(13,0,0),head=(-8,0,0));p['bob']=-.18+.14*abs(math.sin(ph));p['footL']=(24,0,0);p['footR']=(24,0,0);return p
def s_canto(u,D,t):
    """Corredor escuro: ele anda na ponta dos pés, com uma vela. Notas tortas de fumaça vêm da curva. Ele tapa um ouvido. Uma sombra comprida balança na parede, no ritmo. Ele sopra a própria vela e volta de ré."""
    e=em_('canto');b1=e('desafinado')-.14;b2=e('antes')-.14;so=e('ver')+.02;luzf_=lambda p,k:(*p,2.9*k*(1+.06*math.sin(t*17)),1.5*k,.55*k,9);verde=(8.5,8,-19,.55,1.25,.75,17)
    def vela_(W,k): a,_=palma(W,'R',.16,.0,.05);return vela(a-V(0,.95,0),t,.62,k),a+V(0,1.0,0)
    if u<b1:
        z=u/b1;o=V(-.4,0,7.5-3.2*u);q,W=dn(ponta_pe(u*6.2),'curioso',o,172,t,hand=(('R',(-.95,5.5,1.95)),),maos={'R':'segurar','L':'solta'});v_,l=vela_(W,1)
        return tela(join(corredor_i(),q,v_,notas_i(u,(5,6.5,-22),(-2.5,9.5,4),4,1.05,.30)),(3.6-.8*z,6.4,21.5-2.6*z),(-.4,6.6,-4),54,'breu_i',[luzf_(l,1.1),verde,(3,8,13,.55,.45,.5,9)],t=t,cen=(0,7,0),ext=30)
    if u<b2:
        x=u-b1;z=sm(x/(b2-b1));o=V(-.4,0,-1.5);k=rampa(x,.10,.35);q,W=dn(idle(t,spine=(8,0,0),head=(-4,0,9*k)),'dor' if k>.5 else 'curioso',o,180-172,t,hand=(('R',(-.95,5.4,1.95)),('L',tuple(mix((1.7,4.8,.9),(1.55,7.45,.35),k)))),maos={'R':'segurar','L':'aberta'},pulso={'L':((-.15,1,-.1),(-1,0,0),k)});v_,l=vela_(W,1)
        return tela(join(corredor_i(),q,v_,notas_i(u+.3,(5.0,6.5,-18),(4.4,10.6,1.5),5,.80,.36,2)),(1.6-.7*z,7.5,11.0-.6*z),(.2,7.9,-1.5),52,'breu_i',[luzf_(l,.62),(3,8,-9,.5,1.1,.65,12),(3.4,8.5,5.5,.7,.5,.4,8)],t=t,cen=(0,7,0),ext=30)
    x=u-b2;s=so-b2;vk=1-rampa(x,s,s+.08);re=max(0,x-s-.25);o=V(-1.6,0,-3+4.6*re);z=rampa(x,0,D-b2);a=rampa(x,s-.28,s-.06)*(1-rampa(x,s+.1,s+.25));p=ponta_pe(-re*8.5,min(1,re*5)) if re>0 else idle(t,spine=(6+9*a,0,0),head=(4*a,0,0))
    q,W=dn(p,'medo' if vk>.5 else 'serio',o,162,t,hand=(('R',tuple(mix((-.95,5.4,1.95),(-.45,6.3,1.9),a))),),maos={'R':'segurar','L':'solta'});v_,l=vela_(W,vk)
    return tela(join(corredor_i(),q,v_,sombra_canta(t),notas_i(u,(5.,7.,-23),(-2.5,10,-2),5,1.,.34,1),fumaca([l,l+V(.2,1.2,0),l+V(-.3,2.8,0)],t,18,.16,3,.9,'#8a8794',.3) if vk<.5 else None),(2.9-.5*z,6.2,13.6),(-.2,7.6,-14),54,'breu_i',[luzf_(l,1.*vk),(7.5,7,-17.5,.80,1.75,1.05,20),(3.5,8,7,.42,.40,.52,9)],t=t,cen=(0,7,-8),ext=30)
# ---- 7. a virada
CRI=V(0,15,.2)
def no_alto(**k): q=criatura(**k);return put(q,CRI) if q else None
LC=[(-13,33,20,.62,.72,1.15,20),(9,27,16,.55,.42,.62,15)]   # a luz fria que desenha a criatura na torre
def s_quarenta(u,D,t):
    """A mesma rua, a mesma câmera da parede vazia. Ele chega olhando para o chão, uma gota cai no chapéu, ele levanta a cabeça e a câmera sobe junto: um braço fino na parede, outro, outro, a torre inteira abraçada. A cabeça vira, e os olhos dela acendem um por um."""
    e=em_('quarenta');b1=e('pendurada')-.12;go=e('olha')-.12;k0=e('parede')-.25
    if u<b1:
        an=rampa(u,0,go-.2);o=V(-15.5+8.*min(1,u/(go-.15)),0,19.5);ol=rampa(u,go+.05,go+.45);k=rampa(u,go+.30,e('lá')+.25);vi=rampa(u,go-.25,go+.1);andando=u<go-.15;p=walk(u*6.4,.85,head=(20,0,0)) if andando else idle(t,head=(20-50*ol,-8*ol,0),spine=(-4*ol,0,0))
        yaw=mix([90]*3,[162]*3,vi)[0];q,W=dn(p,'sereno' if u<go else 'surpreso',o,yaw,t);E,A,F=cam_i(.4*rampa(u,5.,b1));eye=mix((-11.5,5.0,38.5),E,k);at=mix((-7.,4.8,12),A,k);br={j:rampa(u,e('ela')-.05+.40*j,e('ela')+.30+.40*j) for j in range(6)};co=rampa(u,e('tamanho'),e('torre')+.3);cb=rampa(u,e('torre'),e('cheia')+.2)
        h=W['head'][0]@V(0,11.3,0)+W['head'][1];yg=h[1]+26*max(0,1-max(0,(u-go+.42)/.42)**1.6) if u<go else None;L=[rua_i(),q,no_alto(bracos=br,corpo_=co,cab=cb,acesos=0,giro=-52,inclina=6)]
        if yg: L.append(put(static(_pingo()),(h[0],yg,h[2])))
        elif u<go+.4: L.append(burst(h,u-go,16,'#b8c8e8',4,5,.13,.4))
        return tela(join(*L),eye,at,mix([50]*3,[F]*3,k)[0],'rua_noite',luz_i(t)+LC+[(-11,6,25,1.2,.8,.5,10)],t=t,cen=(0,22,0),ext=52)
    x=u-b1;z=sm(x/(D-b1));vi=rampa(x,e('olhando')-b1-.35,e('olhando')-b1+.35);ac=rampa(x,e('olhando')-b1-.1,D-b1-.12)
    return tela(join(rua_i(),no_alto(giro=-52+30*vi,inclina=6+26*vi,acesos=ac)),(-9.5+1.*z,25.5-.6*z,27.5-4.5*z),(.2,35.5,4),50,'rua_noite',[(-12,31,21,.72,.80,1.25,18),(8,30,15,.75,.45,.55,14),(-3,35.,13.5,1.0*ac,.75*ac,.35*ac,8)],t=t,cen=(0,32,0),ext=30)
def _pingo(): m=M();lathe(m,[(-.3,.02),(-.18,.20),(0,.22),(.5,.01)],'x',srgb('#b8c8e8'),seg=7);return m
# ---- 8. a volta no tempo, em preto e branco
def pb(im,u,t):
    """filme velho: preto e branco, grao, riscos e um tranco de rebobinar no comeco"""
    a=np.asarray(im,np.float32);g=a@np.array([.34,.50,.16],np.float32);g=np.clip((g-10)*1.16,0,255);r=np.random.default_rng(int(t*24));h,w=g.shape
    if u<.38: g=np.roll(g,int(h*.10*math.sin(u*40)*(1-u/.38)),0);y=np.arange(h)[:,None];g=g*(.72+.28*((y//max(2,h//90)+int(u*60))%3>0))+38*(1-u/.38)
    n=cv2.resize(r.normal(0,9,(h//3,w//3)).astype(np.float32),(w,h));g=g+n+5*math.sin(t*31)
    for _ in range(2): c=int(r.integers(w));g[:,c:c+max(1,w//540)]+=34
    return np.clip(g[...,None]*np.array([1.04,1.,.93],np.float32),0,255).astype(np.uint8)
def s_replay(u,D,t):
    """Volta no tempo, em preto e branco, com a criatura agora visível: ele passa embaixo dela assobiando. Passa de novo, comendo uma maçã. Encosta bem debaixo da mão dela para descansar, e um dedo enorme para a um palmo do chapéu e desiste."""
    e=em_('replay');b1=e('passou')+.36;b2=e('quando')-.14;L=[rua_i()]
    if u<b1:
        xx=-13.5+4.6*u;z=sm(u/b1);q,W=dn(walk(u*5.6,1.),'feliz',(xx,0,19),90,t,wind=.4);L+=[q,notas(W['head'][0]@V(0,7.6,1.9)+W['head'][1],u,4,'#ffffff',1.1,(-.8,1,.3)),no_alto(giro=max(-60,min(40,math.degrees(math.atan2(xx,19))*1.1)),inclina=30)]
        return pb(tela(join(*L),(-9+5*z,5.6,48.5-1.*z),(-3.+3.*z,19.2,0),60,'rua_noite',luz_i(t)+LC+[(xx-3,7,26,1.3,1.,.8,10)],t=t,cen=(0,20,0),ext=50),u,t)
    if u<b2:
        x=u-b1;xx=7.5-5.2*x;mo=max(0,math.sin(x*9))*(x<.9);q,W=dn(walk(x*6.,.9,spine=(3,0,0)),'feliz',(xx,0,12.5),-90,t,wind=.4,hand=(('L',tuple(mix((.9,6.5,1.9),(.45,7.25,1.9),mo))),),maos={'L':'segurar','R':'solta'});a_,_=palma(W,'L',.30,.12)
        L+=[q,put(maca(),a_,s=1.1),put(gaiola(.30),(1.,17.6,7.5),20),braco_g((-3,42,1),(9,31,9),(1,19.,7.5))]
        return pb(tela(join(*L),(4.6-4.2*x,6.2,34.),(4.6-4.6*x,8.4,10),50,'rua_noite',luz_i(t)+[(6,14,22,.8,.8,.9,14),(0,7,22,1.1,.9,.7,10)],t=t,cen=(0,9,10),ext=30),.5,t)
    x=u-b2;de=rampa(x,e('embaixo')-b2-.1,e('dela')-b2+.2);so=rampa(x,e('descansar')-b2-.02,e('descansar')-b2+.40);ex=3.0*de*(1-so)+.12*math.sin(x*3)*de;z=sm(x/(D-b2));o=V(-.4,0,2.9)
    q,W=dn(no_piso(t,o,0,head=(-5+2*math.sin(t*1.5),0,7),spine=(-8+1.2*math.sin(t*1.8),0,0),armL=(-14,0,20),armR=(-14,0,-20)),expr('dormindo'),o,0,t,maos='solta',fala=False)
    L+=[q,put(gaiola(.22,0,ex),(-.4,18.9+.15*math.sin(t*1.3),1.6),-30),braco_g((-5,40,1.5),(7.5,31,5),(-.4,20.4,1.6))]
    return pb(tela(join(*L),(4.6-1.4*z,6.4,24.6-1.2*z),(-.2,6.9,2),61,'rua_noite',luz_i(t)+[(5,14,13,1.,1.,1.1,14),(-5,5,12,1.1,.9,.7,9)],t=t,cen=(0,9,4),ext=28),.5,t)
# ---- 9. nao e so uma (cena pronta "vazios", com a cidade em volta)
TV=((-6.9,-14,24.5,2.9),(7.6,-18,27.5,2.9),(-.5,-33,35,2.9),(-17.5,-38,37,2.9),(17.5,-40,39,2.9))
@unico
def torres_v():
    m,l=M(),M();r=np.random.default_rng(3);c=srgb('#57505f')
    for x,z,h,w in TV:
        box(m,(x,h/2,z-w),(2*w,h,2*w),'x',c*r.uniform(.85,1.1))
        for i in range(int(h/1.8)):
            for j in range(3): box(m,(x-w+1.+1.95*j+(.25 if i%2 else -.15),.9+1.8*i,z+.02),(1.8,1.68,.12),'x',c*r.uniform(.78,1.14))
        for y in(.33,.74,.99): box(m,(x,h*y,z-w),(2*w+.8,.8,2*w+.8),'x',c*1.15)
        lathe(m,[(h,w*1.55),(h+w*3,.2)],'x',srgb('#343a4c'),(x,0,z-w),seg=4)
    L=[]
    for x,z,y_ in((-19,-17,0),(19.5,-20,0),(8.5,-42,0),(-9,-42,0),(31,-24,0),(-33,-22,0)): a,b=casa(8.6,12+abs(x)%5,int(abs(x*7))%90,1);L+=[put(a,(x,0,z))]+([lum(put(b,(x,0,z)),1.)] if len(b[2]) else [])
    for i in range(-9,10):
        for k in range(-9,9): a=V(i*5.-2.5,-.02,k*5.);m.quad(a,a+[4.9,0,0],a+[4.9,0,4.9],a+[0,0,4.9],srgb('#4d4956')*r.uniform(.78,1.1),'x')
    return join(static(m),*L)
def _com_v(s,q,f):
    e=lambda *a:_em(s.nome,*a);L=[torres_v()]
    for i,(x,z,h,w) in enumerate(TV):
        t0=e('tem')+.10+.34*i;k=rampa(s.u,t0,t0+.40)
        if k>.01: L.append(put(criatura({j:min(1,max(0,k*2-j*.15)) for j in range(6)},16*math.sin(s.t*.7+i*1.7)-x*.6,min(1,k*1.1),24,k,k),(x,h-22.6,z+.1),s=.64))
    return join(q,*L),[(-5,8,8,1.25,.85,.5,11),(7,24,-2,.55,.65,1.05,22),(-12,22,0,.45,.55,.9,20)]
def _ator_v(s,n,pose,rosto=None,*a,**k):
    if n!=0: return None
    e=lambda *a:_em(s.nome,*a);u=s.u;ap=rampa(u,e('várias')-.1,e('várias')+.25)*(1-rampa(u,e('ninguém')-.1,e('ninguém')+.25));cu=rampa(u,e('ninguém')-.05,e('ninguém')+.25)
    p=idle(s.t,head=(-24*ap,26*math.sin(u*1.5)*(1-cu)-20*ap,0),spine=(-4*ap,0,0));h=[('R',tuple(mix((-1.9,4.4,.7),(-2.35,8.0,1.0),ap)))];pu={'R':(tuple(mix((0,-1,.2),(-.25,1,.35),ap)),(0,.1,1),max(.02,ap))}
    if cu>.01: h=[('R',tuple(mix((-1.9,4.4,.7),(-2.1,5.3,1.2),cu))),('L',tuple(mix((1.9,4.4,.7),(2.1,5.3,1.2),cu)))];pu={'R':((-.4,.2,1),(0,1,.1),max(.02,cu)),'L':((.4,.2,1),(0,1,.1),max(.02,cu))}
    return posed(p,None,t=s.t,wind=.3,hand=tuple(h),maos={'R':'apontar' if ap>.3 else 'aberta','L':'aberta' if cu>.2 else 'solta'},pulso=pu)[:3]
# ---- 10. outra rua, outra pedra
@unico
def pedra_i():
    """a pedra estranha: preta, com um veio roxo aceso"""
    m=M();lathe(m,[(-.42,.22),(-.2,.52),(.12,.48),(.36,.20),(.44,.02)],'x',srgb('#2c2733'),seg=7);a=static(m);n=M();tubo(n,[(-.30,-.2,.42),(-.05,0,.50),(.10,.1,.44),(.28,.26,.24)],[.05,.07,.06,.03],srgb('#b58aff'),4);tubo(n,[(-.05,0,.50),(.06,-.22,.46)],[.06,.03],srgb('#b58aff'),4);return join(a,lum(static(n),2.2))
@unico
def campo_t():
    """o pesadelo: lapides tortas ate sumir na nevoa, pedras e arvores secas"""
    r=np.random.default_rng(21);m=ground('#6a6672',90,40,11,.5,9)
    for i in range(150):
        x,z=r.uniform(-52,52),r.uniform(-92,10)
        if math.hypot(x,z)<11.5 or (abs(x)<9 and z>0): continue
        tumba(m,x,z,r.uniform(-40,40),int(r.integers(4)),r.uniform(2.6,6.2),r)
    for i in range(16): a=r.uniform(0,6.28);rock(m,(r.uniform(14,40)*math.sin(a),0,r.uniform(-60,0)),r.uniform(1,3.2),'#5c5866')
    for x,z,h in((-17,-16,20),(19,-24,24),(-30,-44,28),(9,-52,26)):
        c=srgb('#3a3540');a=V(x,-.3,z);b=a+[r.uniform(-3,3),h*.55,0];spike(m,a,b+[0,h*.4,0],1.0,'x',c,6,1)
        for k in range(8): y=.3+.08*k;q=a*(1-y)+(b+[0,h*.3,0])*y;an=r.uniform(0,6.28);l=h*r.uniform(.2,.36);spike(m,q,q+[l*math.cos(an),l*.7,l*math.sin(an)],.34,'x',c,4,1)
    return static(m)
def encolhido(t,o,yaw=0,ab=0.,**k):
    """sentado, abracado aos proprios joelhos. ab: 0 fechado, 1 ja olhando em volta"""
    return dn(no_piso(t,o,yaw,z=2.15,abre=.62,spine=(20-16*ab,0,0),head=(20-24*ab,k.pop('vira',0),0)),k.pop('face','dormindo'),o,yaw,t,hand=(('L',(.42,5.55-.3*ab,2.25)),('R',(-.42,5.35-.3*ab,2.35))),maos='segurar',pulso={'L':((-1,-.1,.35),(0,0,-1)),'R':((1,-.1,.35),(0,0,-1))},**k)
def s_outra_rua(u,D,t):
    """Outra rua, outra torre: ele mostra uma pedra estranha na palma da mão. Dedos de pedra descem em volta dele, bem devagar, e a mão se fecha. Dentro dela, ele está abraçado aos joelhos; a mão abre, e embaixo não tem mais rua: só névoa e lápides tortas até onde a vista alcança."""
    e=em_('outra-rua');b1=e('delas')-.16;b2=e('você',2)-.14;o=V(.5,0,3.)
    if u<b1:
        z=sm(u/b1);k=rampa(u,e('tiver')-.25,e('tiver')+.20);q,W=dn(idle(t,head=(12*k,0,0),spine=(2,0,0)),'curioso',o,-10,t,hand=(('R',tuple(mix((-1.7,4.4,.9),(-.75,5.95,2.1),k))),),maos={'R':'aberta','L':'solta'},pulso={'R':((.25,.1,1),(0,1,.1),max(.02,k))});a,_=palma(W,'R',.42,.25);br=.8+.5*math.sin(u*7)
        return tela(join(cidade_i(),q,put(pedra_i(),a,R=rot('y',u*50)) if k>.15 else None),(-2.8+1.2*z,7.8,15.6-1.7*z),(.3,7.5,3),52,'rua_noite',[(-4.5,9,10,1.3,.9,.58,9),(*(a+V(0,.8,.9)),.75*br*k,.45*br*k,1.3*br*k,4.5),(8,12,-4,.6,.5,.8,14)],t=t,cen=(0,8,2),ext=22)
    if u<b2:
        x=u-b1;L_=b2-b1;de=rampa(x,0,.75);fe=rampa(x,.55,1.35);so=rampa(x,1.45,L_+.05);z=sm(x/L_);y=27-15.2*de+5.*so;oy=0+5.*so;me=rampa(x,.9,1.35);o2=o+V(0,oy,0);k=rampa(x,.0,.35)
        if me<.5: p=idle(t,head=(-30*k,0,0),spine=(-6*k,0,0),armL=(-20*k,0,14),armR=(-20*k,0,-14));q,W=dn(p,'surpreso',o2,-10,t,maos='aberta')
        else: q,W=encolhido(t,o2,-10,face='medo',ab=.15)
        return tela(join(cidade_i(),q,put(gaiola(fe*1.0),o+V(0,y-.2,0),-15),braco_g(o+V(-7,y+26,-10),o+V(8,y+15,-5),o+V(0,y+1.5,0)),poeira(o,x-1.30,20,'#8d8796',4,1.4) if x>1.3 else None),(-5.5+1.*z,6.6+2.*so,25.5),(.5,7.0+4.*so,3),57,'rua_noite',[(-6,9,13,1.3,.9,.58,12),(8,18,10,.6,.65,1.0,18)],shake=.14*math.exp(-8*max(0,x-1.3))*(x>1.3),t=t,cen=(0,10,2),ext=28)
    x=u-b2;ab=e('abre')-b2+.10;v=rampa(x,ab,ab+.18);op=rampa(x,e('olho')-b2+.10,e('dentro')-b2+.10);z=rampa(x,e('e',1)*0+op*0+e('olho')-b2+.1,D-b2);f=1-1.55*op;o3=V(0,1.15,0)
    q,W=encolhido(t,o3,0,face='dormindo' if v<.5 else 'surpreso',ab=.9*v,vira=32*math.sin(max(0,x-ab-.5)*2.2)*op)
    return tela(join(campo_t(),q,put(gaiola(f),V(0,.9,0),R=rot('y',5)@rot('x',180)),motes(t,70,(0,8,-4),(44,18,40),8,'#cfc8da',.07,-.35,.7)),(2.0+4.5*z,6.2+5.0*z,18.+10.5*z),(0,5.0+.9*z,-4.*z),54,clima('breu_i','pesadelo_i',.35+.65*op),[(5.5,9,11,1.5-.3*op,1.1-.1*op,.86,13),(-9,9,8,.55,.55,.80,14),(-10,20,-16,1.1*op,1.0*op,1.25*op,34)],t=t,cen=(0,5,0),ext=30)
# ---- 11. a vitrola e o berco
@unico
def jardim_i():
    """jardim tranquilo: flores claras, toco com a vitrola, muro liso da casa em z=-8 e lapidinhas"""
    r=np.random.default_rng(9);m=ground('#6f7a62',60,44,5,.16,16);p=srgb('#a29a94')
    m.quad(V(-30,-.2,-8),V(30,-.2,-8),V(30,22,-8),V(-30,22,-8),p*.92,'x',v=0)
    for i in range(-4,5): box(m,(i*7.,11,-8),(.7,22,.5),'x',srgb('#5a4a44'))
    for y in(1.2,16.5): box(m,(0,y,-8),(60,.8,.6),'x',srgb('#5a4a44'))
    lathe(m,[(-.3,2.9),(.3,2.5),(1.7,2.25),(1.75,2.2)],'x',srgb('#5f4636'),(-4.2,0,1.),seg=10)
    for i in range(420):
        x,z=r.uniform(-20,20),r.uniform(-7.4,13)
        if math.hypot(x+4.2,z-1)<2.9 or math.hypot(x-2.3,z-1.5)<1.3: continue
        h=r.uniform(.5,1.3);box(m,(x,h/2,z),(.05,h,.05),'x',srgb('#56684a'));lathe(m,[(0,.03),(.14,.22),(.22,.05)],'x',srgb(('#f2ece0','#e9d3e0','#f4e2b0')[i%3]),(x,h,z),seg=5)
    return static(m)
def sombra_d(pose,o,z,s,yaw,t,cor='#4b4550',**k):
    """a sombra dele (com chapeu) chapada na parede do plano z. o: x e y dos pes"""
    q=posed(pose,'neutro',(0,0,0),yaw,t,**k)[:3];T=q[0]*s;Z=T[...,2].copy();T=T+V(o[0],o[1],0);T[...,2]=z+.03+.05*(Z-Z.min())/max(1e-6,np.ptp(Z));n=len(q[2]);return T,np.tile(srgb(cor),(n,1)),np.full(n,.001)
@unico
def quarto_i():
    """quarto vazio: tabuas, papel de parede listrado, janela com luar e porta aberta a direita"""
    m,l=M(),M();r=np.random.default_rng(4)
    for i in range(-9,10):
        for k in range(-3,6): a=V(i*2.2,0,k*4.);m.quad(a,a+[2.14,0,0],a+[2.14,0,3.95],a+[0,0,3.95],srgb('#5b4336')*r.uniform(.72,1.15),'x')
    for i in range(-14,14): c=srgb('#5d6374') if i%2 else srgb('#50566a');m.quad(V(i*1.5,0,-9),V(i*1.5+1.5,0,-9),V(i*1.5+1.5,30,-9),V(i*1.5,30,-9),c*r.uniform(.94,1.06),'x',v=0)
    box(m,(0,.6,-8.8),(42,1.2,.4),'x',srgb('#3c2c28'));janela_(m,l,-5.5,10.5,5.2,7.2,-8.9,1,'#aebfe8');q=static(l);return join(static(m),lum(q,.85))
def s_berco(u,D,t):
    """Uma vitrola toca no meio de um jardim tranquilo; a agulha treme, e a sombra dele se mexe sozinha. Depois, um quarto vazio e um berço balançando sozinho. Ele chega com um chocalho, tentando ajudar. Olha dentro: vazio. O berço para, e o som vem de trás dele. Ele larga o chocalho e sai bem rápido."""
    e=em_('berco');b1=e('com',1)-.14;b2=e('procura')-.14
    if u<b1:
        z=sm(u/b1);mu=rampa(u,e('muda')-.1,e('música')+.1);vi=rampa(u,e('mais')-.15,e('mais')+.25);o=V(1.5,0,1.5);q,W=dn(idle(t,hips=(0,0,3*math.sin(u*3)*(1-vi)),head=(-3,-22*(1-vi)+46*vi*0-6*vi,6*math.sin(u*3)*(1-vi))),'sereno' if vi<.3 else 'surpreso',o,-28*(1-vi)-6*vi,t)
        d=rampa(u,e('música')-.1,e('música')+.4);a=u*6.2;ps=pm(idle(t),{'armL':(-10,0,112+34*math.sin(a)),'armR':(-10,0,-112+34*math.sin(a)),'foreL':(-34,0,0),'foreR':(-34,0,0),'spine':(0,0,13*math.sin(a)),'hips':(0,0,-8*math.sin(a)),'head':(0,0,15*math.sin(a+.6)),'thighL':(-10,0,10+10*math.sin(a)),'thighR':(-10,0,-10+10*math.sin(a)),'bob':0},d)
        vit=V(-4.2,1.75,1.);L=[jardim_i(),q,put(vitrola(),vit,18),xf(agulha(7*math.sin(u*29)*mu,5*abs(math.sin(u*23))*mu),rot('y',18),vit),sombra_d(ps,(8.2,-.2),-7.95,1.45,-10,t,maos='aberta'),notas(vit+V(.2,5.2,1.6),u,5,'#fff0c8' if mu<.5 else '#c9a0ff',1.15,(.35,1.,.5))]
        return tela(join(*L),(-2.4+1.2*z,7.8,27.5-1.2*z),(1.9,8.3,-1),53,clima('jardim_i','rua_roxa',.30*mu),[(-1,9,10,.9,.70,.50,13)],t=t,cen=(0,6,0),ext=24)
    ba=V(-1.9,0,-2.2);gz=(9*math.sin(u*3.2))*(1-rampa(u,e('não')-.05,e('não')+.22));R=rot('y',24)@rot('z',gz);be=put(berco(),ba+V(0,.12,0),R=R,s=1.05);luzq=[(-5.5,10,-5,.80,.95,1.5,13),(5,9,8,1.0,.72,.46,12)]
    if u<b2:
        x=u-b1;z=sm(x/(b2-b1));an=rampa(x,.9,2.3);o=V(9.2-5.2*an,0,1.6);ch=rampa(x,1.5,1.8);p=walk(an*8.5,.7*(0<an<1)) if 0<an<1 else idle(t,spine=(9,0,0),head=(8,0,0));q,W=dn(p,'triste' if x<2.9 else 'feliz',o,-84+10*an,t,hand=(('R',(-.8,6.1+.25*math.sin(x*21)*ch,2.0)),),maos={'R':'segurar','L':'solta'});a,_=palma(W,'R',.14,.0,.1)
        return tela(join(quarto_i(),be,q,put(chocalho(),a,R=rot('z',18*math.sin(x*21)*ch)@rot('x',14))),(-1.6+1.4*z,7.2,24.-1.6*z),(1.4,7.6,-1),54,'breu_i',luzq,t=t,cen=(0,5,0),ext=24)
    x=u-b2;su=e('bebê',1)-b2-.02;fo=rampa(x,su+.16,D-b2+.05);vr=rampa(x,su,su+.14);o=V(1.9+8.5*fo**1.3,0,-.9+2.0*fo);cai=max(0,x-su-.12);in_=rampa(x,0,.30)*(1-vr);z=sm(x/(D-b2));p=walk(fo*11.,1.1,spine=(12,0,0)) if fo>.02 else idle(t,spine=(25*in_,0,0),head=(20*in_-4*vr,-10*vr,0))
    yw=-128+100*vr+124*rampa(x,su+.15,su+.34);q,W=dn(p,'curioso' if vr<.3 else 'medo',o,yw,t,hand=(('R',(-.9,5.6,1.9)),) if cai<=0 else None,maos={'R':'segurar' if cai<=0 else 'aberta','L':'solta'});a,_=palma(W,'R',.14,.0,.1);c0=V(.1,5.4,.3);yc=max(.5,c0[1]-15*cai*cai);ck=put(chocalho(),a if cai<=0 else V(c0[0]+1.2*min(cai,.55),yc,c0[2]+1.4*min(cai,.55)),R=rot('x',14) if cai<=0 else rot('z',90*min(1,cai*3))@rot('x',cai*200*(cai<.5)+100*(cai>=.5)))
    k=rampa(x,.0,.35);return tela(join(quarto_i(),be,q,ck),mix((2.2,11.5,13.5),(.8,12.8,11.5),z),mix((.3,4.6,-1.6),(1.7,5.3,-.8),vr),52,'breu_i',luzq+[(-1.5,7.5,1.,.5,.5,.62,7)],t=t,cen=(0,5,0),ext=24)
# ---- 12. a cabeca como um copo
GY,GH,GR=8.72,3.7,2.12
def az_(W,eye): v=W['head'][0].T@(V(*eye)-W['head'][1]);return math.atan2(v[0],v[2])
def copo_i(n,t,rachas=(),az=0.):
    """o copo de vidro no lugar do alto da cabeca (coordenadas da cabeca dele). az: de que lado a camera esta (az_). n: 0..1 cheio; rachas: [(angulo, altura, 0..1)]"""
    v,l=M(),M();c=srgb('#dce8f6')
    for d,w,y0,h in((-88,.10,0,GH),(88,.10,0,GH),(-40,.26,.55,2.3),(-28,.08,.9,1.5),(47,.10,1.6,1.5)): a=az+math.radians(d);box(v,((GR+.02)*math.sin(a),GY+y0+h/2,(GR+.02)*math.cos(a)),(w,h,.03),'x',c,rot('y',math.degrees(a)))
    for y,r,h in((GY,GR,.14),(GY+GH,GR+.05,.20)): lathe(v,[(y-h/2,r-.06),(y-h/2,r+.07),(y+h/2,r+.07),(y+h/2,r-.06)],'x',c,seg=22,cap=(0,0))
    q=lum(static(v),.62);L=[q]
    if n>.01:
        y1=GY+.05+n*(GH-.35);w=.06*math.sin(t*5);lathe(l,[(GY+.04,GR-.10),(y1+w,GR-.10)],'x',srgb('#f0ab3e'),seg=18,cap=(0,0));lathe(l,[(y1+w,GR-.10),(y1+.03-w,.9),(y1,.02)],'x',srgb('#ffdf96'),seg=18,cap=(0,0));L.append(lum(static(l),.72))
    m=M()
    for j,(a0,y0,k) in enumerate(rachas):
        if k<.02: continue
        r=np.random.default_rng(j+3)
        for b in range(6):
            P=[(a0,y0)];an=b*1.05+r.uniform(-.3,.3)
            for s in range(4): P.append((P[-1][0]+.17*math.cos(an)*k+r.uniform(-.05,.05)*k,P[-1][1]+.38*math.sin(an)*k+r.uniform(-.10,.10)*k))
            for s,((a,y),(a_,y_)) in enumerate(zip(P,P[1:])):
                w=.075*(1-s*.2);f=lambda a,y,e:V((GR+.03)*math.sin(a),min(GY+GH-.1,max(GY+.1,y))+e,(GR+.03)*math.cos(a));m.quad(f(a,y,-w),f(a_,y_,-w*.7),f(a_,y_,w*.7),f(a,y,w),srgb('#3c1a0c' if y0<GY+n*GH else '#eef5ff'),'x',v=0)
    return join(*L,static(m) if len(m.t) else None)
def jato(a0,y0,x,W,n=14,f=1.):
    """a tinta que espirra de uma rachadura. x: segundos desde que abriu"""
    if x<0 or f<.02: return None
    L=[];R,b=W['head'];d=V(math.sin(a0),.35,math.cos(a0));p=V(GR*math.sin(a0),y0,GR*math.cos(a0))
    for i in range(n):
        k=(x*1.9+i/n)%1
        if x*1.9<k: continue
        s=k*.62;q=R@(p+d*5.2*s*f)+b+V(0,-11*s*s,0);L.append(gota_c(q,.30*(1-.5*k)*f,R=align(V(0,-1,0),R@d*5.2*f+V(0,-22*s,0))))
    return join(*L) if L else None
def s_copo(u,D,t):
    """A cabeça dele é um copo de vidro, e o conhecimento cai dentro, gota por gota, feito tinta brilhante. Ele fica todo orgulhoso. O vidro racha, ele tapa com um dedo, abre outra, usa o outro dedo, e espirra na testa. Depois, da quina de uma parede, só de espiar a sombra de um bicho, o copo racha mais, e ele cobre os olhos."""
    e=em_('copo');b1=e('tem')-.30;qd=[e('juntar')-.25,e('bastante')-.20,e('enxergar')-.32,e('enxergar')+.05,e('tudo')-.10];r1=e('não')-.02;r2=e('sabe')-.05;r3=e('cabeça')+.02;A1,A2,A3=(-.72,9.5),(.74,9.7),(.05,10.5)
    if u<b1:
        z=sm(u/b1);n=.06+sum(.17*rampa(u,q+.0,q+.22) for q in qd)-.10*rampa(u,r1,b1);k1=rampa(u,r1,r1+.12)*.8;t1=rampa(u,r1+.35,r1+.62);k2=rampa(u,r2,r2+.12)*.9;t2=rampa(u,r2+.30,r2+.55);k3=rampa(u,r3,r3+.15);o=V(0,0,6.);or_=rampa(u,.9,1.3)*(1-rampa(u,r1-.05,r1+.1));tr=.05*math.sin(t*41)*k3
        h=[('R',tuple(mix((-1.75,4.3,.7),(-1.75,8.5,1.35),t1))),('L',tuple(mix((1.75,4.3,.7),(1.75,8.6,1.35),t2)))];pu={'R':((.18,1,.1),(0,0,1),max(.02,t1)),'L':((-.18,1,.1),(0,0,1),max(.02,t2))};v_=-9*rampa(u,r1,r1+.15)*(1-t1)+9*rampa(u,r2,r2+.15)*(1-t2)
        q,W=dn(idle(t,head=(-7*or_+5*k3,18*(-rampa(u,r1,r1+.15)*(1-t1)+rampa(u,r2,r2+.15)*(1-t2)),tr*40),spine=(-7*or_,0,0)),'confiante' if u<r1 else 'surpreso' if u<r1+.5 or r2<u<r2+.45 else 'medo' if u>r3 else 'serio',o,0,t,sem=('hat',),hand=tuple(h),maos={'R':'um' if t1>.3 else 'solta','L':'um' if t2>.3 else 'solta'},pulso=pu);Rh,bh=W['head'];C=lambda m_:(m_[0]@Rh.T+bh,m_[1],m_[2])
        E_=(1.6-2.2*z,8.9,21.4-1.2*z);L=[portao(0),q,C(copo_i(n,t,[(*A1,k1),(*A2,k2),(*A3,k3)],az_(W,E_)))];topo=Rh@V(0,GY+GH,0)+bh
        for j,g in enumerate(qd):
            if g-.55<u<g+.10: k=(u-g+.55)/.65;L.append(gota_c(topo+V(.2*math.sin(j*2),11*(1-k)**1.3-2.6*(k>.85)*(k-.85)*4,0),1.15,R=I))
            if g+.04<u<g+.45: L.append(burst(topo+V(0,-1.2+.4*j,0),u-g-.04,12,'#ffdf96',j+2,6,.13,.4))
        L+=[jato(*A1,u-r1-.04,W,12,1-t1),jato(*A2,u-r2-.04,W,12,1-t2),jato(*A3,u-r3-.04,W,16)]
        return tela(join(*L),E_,(0,9.2,6),51,'breu_i',[(-5,10,13,1.7,1.15,.66,11),(6,13,10,.55,.60,.95,13),(0,13,9.5,.9*n+.15,.62*n+.1,.25*n,6)],t=t,cen=(0,8,4),ext=22)
    x=u-b1;ma=rampa(x,e('machuca')-b1-.03,e('machuca')-b1+.10);co=rampa(x,e('olhar')-b1-.16,e('olhar')-b1+.10);es=rampa(x,0,.45)*(1-.45*co);ol=rampa(x,e('ele')-b1-.02,e('ele')-b1+.14);z=sm(x/(D-b1));o=V(-1.9+1.9*es,0,10.);pu_=.5+.5*math.sin(x*5);so=.10*ma*(1-co)*V(math.sin(t*67),0,math.cos(t*59))
    h=[('R',tuple(mix((-1.1,5.6,1.7),(-.62,7.35-.55*ol,2.0),co))),('L',tuple(mix((1.75,4.3,.7),(.62,7.35,2.0),co)))];p_=dict(R=((.12,1,-.1),(0,0,-1)),L=((-.12,1,-.1),(0,0,-1)))
    q,W=dn(idle(t,spine=(4-10*ma*(1-co),0,-13*es*(1-co)),head=(0,26*(1-co),-6*es)),'curioso' if ma<.3 else 'dor' if co<.5 else 'medo',o+so,16,t,sem=('hat',),hand=tuple(h),maos='aberta',pulso={k:(*v,max(.02,co)) if k=='L' or co>.01 else ((.2,1,.3),(0,0,1)) for k,v in p_.items()});Rh,bh=W['head'];C=lambda m_:(m_[0]@Rh.T+bh,m_[1],m_[2]);w=M();r=np.random.default_rng(5)
    for i in range(12):
        for j in range(4): box(w,(-10.9+2.05*j+(.5 if i%2 else -.3),.8+1.6*i,11.4),(1.98,1.54,1.6),'x',srgb('#56505f')*r.uniform(.8,1.15))
    bi=put(cabeca_c(24),(0,0,0),R=rot('z',9*math.sin(x*2.4))@rot('y',14*math.sin(x*1.7)));T=bi[0]*V(1.5,1.35,1)+V(6.3,10.2,0);Z=T[...,2].copy();T[...,2]=.75+.05*(Z-Z.min())/np.ptp(Z);bi=(T,np.tile(srgb('#170a0e'),(len(bi[2]),1)),np.full(len(bi[2]),.001))
    L=[portao(0),q,static(w),bi,C(copo_i(.62-.16*ma,t,[(*A1,.9),(*A2,.9),(*A3,.6+.4*ma),(-.25,11.4,.9*ma),(.45,10.6,ma)],az_(W,(2.6-1.*z,8.6,26.-1.4*z)))),jato(*A3,x+.6,W,10,.55),jato(.45,10.6,x-(e('machuca')-b1),W,12,1.),jato(-.25,11.4,x-(e('machuca')-b1)-.1,W,12,.9)]
    return tela(join(*L),(2.6-1.*z,8.6,26.-1.4*z),(.5,9.1,9),51,'breu_i',[(11,8,15,1.15+.55*pu_,.36,.26,22),(-5,11,19,1.25,.92,.62,11)],shake=.12*ma*math.exp(-5*max(0,x-(e('machuca')-b1))),t=t,cen=(0,8,6),ext=24)
# ---- 13. quem nao sabe e quem sabe
@unico
def venda_():
    """pano amarrado nos olhos (coordenadas da cabeca)"""
    m=M();c=srgb('#e6dcc4');HC,HR=don.HC,don.HR;f=lambda y:max(.05,1-abs((y-HC[1])/HR[1])**2.3)**(1/2.3);A=np.linspace(0,2*math.pi,19)
    def P(a,y,q=1.09): s=f(y)*q;return (V(HC[0]+HR[0]*s*math.sin(a),y,HC[2]+HR[2]*s*math.cos(a))-V(0,6.95,0))*1.14+V(0,6.95,0)
    for a,b in zip(A,A[1:]): m.quad(P(a,7.62),P(b,7.62),P(b,7.95,1.12),P(a,7.95,1.12),c*.92,'x');m.quad(P(a,7.95,1.12),P(b,7.95,1.12),P(b,8.30),P(a,8.30),c,'x')
    n=P(math.pi,7.95,1.2);[m.tri(n,n+V(s*.35,-1.5,-.35),n+V(s*.85,-1.25,-.25),c,'x') for s in(-1,1)];elipsoide(m,n,(.24,.22,.18),'x',c*.95,4,7);return static(m)
def homem_v(p,o,yaw,t,k=0.,face='feliz',**a):
    """o viajante da venda. k: 0 nos olhos, 1 levantada na testa"""
    q,I_=morador('jovem',p,face,tuple(o),yaw,t,**a);v=venda_();A,b=I_['W']['head'];T=(v[0]+V(0,1.02*k,.10*k))@A.T+b;return join(q,(I_['g'](T.reshape(-1,3)).reshape(T.shape),v[1],v[2])),I_
def meio(a,b):
    """a tela dividida ao meio: o miolo de cada imagem"""
    w=a.shape[1];o=a.copy();o[:,:w//2]=a[:,w//4:w//4+w//2];o[:,w//2:]=b[:,w//4:w//4+w-w//2];l=max(2,w//180);o[:,w//2-l:w//2+l]=(255,206,116);return o
def treme_(t,am=1.): return .055*am*V(math.sin(t*71),.5*math.sin(t*83),math.cos(t*63))
def atras_do_poste(u,t,o,yaw,pb_,am=1.,**k):
    """ele abracado no poste (base em pb_), de olho arregalado, tremendo"""
    return dn(idle(t,spine=(5,0,7),head=(-20+2*math.sin(u*23),-16+18*math.sin(u*1.7),4),thighL=(-9,0,0),shinL=(16,0,0),thighR=(-9,0,0),shinR=(16,0,0),bob=-.10),k.pop('face','medo'),V(*o)+treme_(t,am),yaw,t,wind=.15,hand=(('L',(.95,5.9,1.7)),('R',(-.15,4.9,2.0))),maos='segurar',pulso={'L':((-.9,.2,.5),(-.3,0,-1)),'R':((.9,.1,.5),(.3,0,-1))},**k)
def s_vendado(u,D,t):
    """A tela dividida ao meio: de um lado, um viajante de olhos vendados, feliz; do outro, ele, de olho arregalado. O viajante passa assobiando embaixo da criatura, e uma telha cai bem onde ele estava. Ele treme atrás de um poste, e o viajante passa por ele, tranquilo."""
    e=em_('vendado');b1=e('quem')-.14;b2=e('quem',1)-.16;PB=V(-2.2,0,17.5)
    def lado_v(x0,eye,at,fov,**k):
        q,I_=homem_v(walk(u*5.4,1.,head=(-6,0,5*math.sin(u*3))),(x0,0,19),90,t,voz=.35*max(0,math.sin(u*7)));g=I_['g'](V(0,7.9,1.8)+V(0,0,0));L=[rua_i(),q,notas(g,u,4,'#ffe2a0',1.1,(-.9,1,.2)),no_alto(giro=max(-60,min(50,math.degrees(math.atan2(x0,19))*1.1)),inclina=32),*k.pop('mais',[])]
        return tela(join(*L),eye,at,fov,'rua_noite',luz_i(t)+LC+[(x0-3,7,26,1.35,.95,.6,10)],t=t,cen=(0,18,4),ext=48,**k)
    if u<b1:
        x0=-10.+2.4*u;A=lado_v(x0,(x0+1.5,6.4,42),(x0+.6,8.6,10),44);q,W=atras_do_poste(u,t,PB+V(-.3,0,-1.75),8,PB);B=tela(join(rua_i(),q,put(poste(11.2),PB)),(PB[0]+1.2,6.4,PB[2]+22.5),(PB[0]-.3,8.6,PB[2]-8),44,'rua_roxa',luz_i(t)+[(PB[0]-4,8,PB[2]+6,1.3,.95,.62,10)],t=t,cen=(0,8,14),ext=26);return meio(A,B)
    if u<b2:
        x=u-b1;z=sm(x/(b2-b1));x0=-12.5+4.0*x;tc=e('tranquilo')-b1+.12;m=M();y=max(.2,27-13*max(0,x-tc+1.35)**2*1.15);xq=-12.5+4.0*(tc-.42)
        if x>tc-1.35: box(m,(xq,y,19),(2.1,.3,1.7),'x',srgb('#4b5266'),eul(x*200*(y>.3),20,x*130*(y>.3)))
        return lado_v(x0,(-9+5*z,5.8,48.5-1.*z),(-3.5+3.*z,18.6,0),60,mais=[static(m) if len(m.t) else None,poeirao((xq,0,19),x-tc,18,3,.16,1.,'#8d8796')],shake=.10*math.exp(-8*max(0,x-tc))*(x>tc))
    x=u-b2;z=sm(x/(D-b2));q,W=atras_do_poste(u,t,PB+V(.2,0,-1.75),6,PB,1.25);x0=-13.+5.0*x;v_,_=homem_v(walk(x*5.6,1.),(x0,0,20.5),90,t,voz=.3*max(0,math.sin(u*7)))
    return tela(join(rua_i(),q,put(poste(11.2),PB),v_,notas((x0+1.,8.4,20.5),x+.5,4,'#ffe2a0',1.1,(-.6,1,.2))),(-4.0+.4*z,6.8,37.6-1.2*z),(-4.2,7.6,15),50,'rua_noite',luz_i(t)+[(-7,8,27,1.35,.95,.62,12)],t=t,cen=(-3,8,16),ext=26)
# ---- 14. a lua
@unico
def _lua_i():
    m=M();r=26.;k=srgb('#ffffff');P=lambda a,q,c=(0,0),z=0.:V(c[0]+q*math.cos(a),c[1]+q*math.sin(a),0)*r+V(0,0,z)
    for i in range(44): a,b=2*math.pi*i/44,2*math.pi*(i+1)/44;m.tri(V(0,0,0),P(a,1),P(b,1),k,'x',1.)
    for cx,cy,q in((-.35,.30,.24),(.10,.48,.13),(.34,.10,.19),(-.12,-.22,.15),(.22,-.45,.21),(-.52,-.20,.12),(.58,.42,.10)):
        for i in range(12): a,b=2*math.pi*i/12,2*math.pi*(i+1)/12;m.tri(P(0,0,(cx,cy),.6),P(a,q,(cx,cy),.6),P(b,q,(cx,cy),.6),k*.72,'x',1.)
    return static(m)
def lua_i(o,verm,e=1.5,s=1.65):
    q=_lua_i();c=mix(srgb('#dfe6f2'),srgb('#ff3a26'),verm);return put((q[0],q[1]*c,np.full(len(q[2]),e)),o,s=s)
def s_lua(u,D,t):
    """A lua enorme sobe atrás da cidade e fica vermelha. As criaturas aparecem uma por uma, em todas as torres, para todo mundo. O viajante levanta a venda, olha para cima e põe o pano de volta."""
    e=em_('lua');ve=rampa(u,e('muda')-.10,e('não')+.1);b1=e('querendo')-.16
    cl=dict(clima('rua_noite','lua_verm',ve))
    if u<b1:
        z=sm(u/b1);a0=e('elas')-.30;k=lambda i:rampa(u,a0+.17*i,a0+.17*i+.34);q,_=dn(idle(t,head=(-10,6*math.sin(u),0)),None,(0,17.2,39.5),176,t,wind=.9)
        return tela(join(cidade_i(),mirante(),q,lua_i((-4,44+56*rampa(u,-.5,2.3),-150),ve),nas_torres(k,t)),(-6.5+3.5*z,26.5+1.*z,62-4*z),(.5,29.6,30),54,cl,[(-7,28,50,1.35,.85-.25*ve,.55-.2*ve,13),(0,44,0,.5+1.3*ve,.5-.1*ve,.9-.5*ve,40)],t=t,cen=(0,22,10),ext=62)
    x=u-b1;L_=D-b1;up=rampa(x,.05,.28)*(1-rampa(x,L_-.34,L_-.10));z=sm(x/L_);o=V(-5.5,0,19);p=idle(t,head=(-26*up,-14,0),spine=(-5*up,0,0));q,I_=homem_v(p,o,10,t,up,'surpreso' if up>.4 else 'feliz',hand=(('R',(-1.55,7.3+.7*up,1.15)),('L',(1.55,7.3+.7*up,1.15))),maos='segurar')
    return tela(join(rua_i(),q,no_alto(giro=-22,inclina=32)),(-9.+.8*z,4.8,35.4-.8*z),(-3.0,15.4,8),68,cl,[(-9,8,25,1.25,.72,.5,10),(-13,33,20,1.3,.5,.5,20)],t=t,cen=(0,16,6),ext=44)
# ---- 15. a troca
SB=V(1.5,0,14.)
@unico
def banca():
    """a barraquinha do TROCO CONHECIMENTO POR COISAS, de frente para +z"""
    from lugares import barraca
    m=M();w=srgb('#6b4630');box(m,(0,9.5,2.0),(7.4,3.1,.26),'x',w*1.1)
    for s in(-1,1): box(m,(s*3.2,7.6,1.9),(.22,1.6,.2),'x',w*.8)
    for i,(x,c,h) in enumerate(((1.2,'#8a8d96',1.),(2.0,'#a8874a',.8),(2.7,'#5a6a70',1.1))): lathe(m,[(0,.28),(h*.5,.34),(h*.8,.14),(h,.18)],'x',srgb(c),(x,3.05,.5),seg=7)
    L=[put(letras(t_,h,.12,'#f0d9a6',e=.25),(0,y,2.16)) for t_,h,y in(('TROCO',.72,10.02),('CONHECIMENTO',.60,9.16),('POR COISAS',.60,8.32))];return join(barraca('nada','#4f3f73'),static(m),*L)
def vendedor(t,rec=0.): q,_=gente('#3d3550','#6f6a78',5,capuz=True,inc=12+4*math.sin(t*1.4),br=(-52-14*rec,0,-6),fr=(-30,0,0),bl=(-52,0,6),fl=(-30,0,0),olhos='#ffd27a');return put(q,SB+V(.2,0,-1.5),0,.84)
def s_gastar(u,D,t):
    """Uma barraquinha com a placa TROCO CONHECIMENTO POR COISAS: ele põe as gotas brilhantes no balcão, uma por uma. Na mesma câmera da igreja, a criatura some da parede, braço por braço. Ele segura a última gota entre os dedos, olha para ela e fecha os olhos, tentado."""
    e=em_('gastar');b1=e('se')-.14;b2=e('eu')-.16;o=SB+V(-6.8,0,3.6)
    if u<b1:
        z=sm(u/b1);T=[.55,1.15,1.75,2.45,3.10];L=[rua_i(),put(banca(),SB),vendedor(t,rampa(u,2.9,3.4))];ba=max(0,1-min(abs(u-g-.05) for g in T)/.20)
        q,W=dn(idle(t,spine=(8,0,0),head=(9,0,0)),None,o,112,t,hand=(('L',(.85,5.75+.35*ba,2.05)),('R',(-.6,5.2,1.7))),maos='aberta',pulso={'L':((0,.2,1),(0,1,.1)),'R':((.3,.1,1),(0,1,.1))});a,_=palma(W,'L',.45,.2);L.append(q)
        for i,g in enumerate(T):
            d=SB+V(-2.6+.72*i,3.55,1.25);k=(u-g)/.42
            L.append(gota_c(d+V(0,.10*math.exp(-6*max(0,u-g-.42))*math.sin(20*max(0,u-g-.42)),0),.72) if k>=1 else gota_c(mix(a,d,k)+V(0,2.1*math.sin(3.14*k),0),.72,R=rot('z',-50*math.sin(3.14*k))) if k>0 else gota_c(a+V(.28*((i*7)%3-1),.05+.42*(i-sum(u>h for h in T)),.15*((i*5)%3-1)),.55) if i-sum(u>h for h in T)<2 else None)
        return tela(join(*L),(-3.4+1.0*z,7.8,38.6-1.6*z),(-.35,7.7,13),57,'rua_noite',luz_i(t)+[(-4,10,24,1.4,.98,.62,12),(SB[0]-1,5,SB[2]+2.5,1.1,.75,.3,7)],t=t,cen=(0,7,12),ext=26)
    if u<b2:
        x=u-b1;g0=e('bastante')-b1-.25;g1=e('vazia')-b1+.25;br={j:1-rampa(x,g0+.20*(5-j),g0+.20*(5-j)+.34) for j in range(6)};co=1-rampa(x,g1-.45,g1-.05);cb=1-rampa(x,g1-.25,g1+.12);o2=V(-9.6,0,18.5);E,A,F=cam_i(.4*rampa(x,0,b2-b1))
        q,W=dn(idle(t,head=(-28,-12,0),spine=(-4,0,0)),'surpreso',o2,162,t);return tela(join(rua_i(),q,put(banca(),V(-.5,0,15),-16),no_alto(bracos=br,corpo_=co,cab=cb,acesos=1-rampa(x,g0,g1-.3),giro=-24,inclina=30),motes(t,int(70*(1-abs(2*rampa(x,g0,g1+.3)-1)))+1,(0,31,3),(13,24,5),4,'#ffd27a',.13,-3.0,2.)),E,A,F,'rua_noite',luz_i(t)+LC+[(-12,6,25,1.2,.8,.5,10)],t=t,cen=(0,22,0),ext=52)
    x=u-b2;fe=rampa(x,e('ver')-b2-.05,e('ver')-b2+.20)*(1-rampa(x,e('tranquilo')-b2+.28,e('tranquilo')-b2+.42));tor=rampa(x,e('pensei')-b2+.05,e('pensei')-b2+.4)*(1-rampa(x,e('nisso')-b2+.35,e('nisso')-b2+.65));z=sm(x/(D-b2));o3=V(-6.5,0,18.)
    q,W=dn(idle(t,head=(4-8*tor-7*fe,-12*(1-fe)+34*tor,5*math.sin(x*2.3)*fe),spine=(1,0,3.5*math.sin(x*2.3)*fe)),expr('sereno' if fe<.5 else 'dormindo') if fe>.02 else 'curioso',o3,4,t,hand=(('R',(-2.15,6.75,1.5)),),maos={'R':'pinca','L':'solta'},pulso={'R':((.15,1,.25),(.35,0,1))});a,_=palma(W,'R',.35,.52,.25)
    return tela(join(rua_i(),q,gota_c(a+V(0,.34+.05*math.sin(t*3),.05),.74)),(-8.6+1.2*z,7.7,30.2-1.*z),(-6.0,8.1,18),52,'rua_noite',luz_i(t)+[(*(a+V(0,.5,1.1)),1.3,.9,.38,5),(-3,9,25,1.0,.74,.50,10)],t=t,cen=(-3,10,12),ext=28)
# ---- 16. o outro caminho, que da no comeco
def cumprimento(pose,face,o,yaw,t,k,**a):
    """tira o chapeu com a mao direita e leva ao peito, sem passar do alcance do braco (o de_chapeu do Gundyr deixa .6 de folga entre a mao e a aba). k: 0 na cabeca, 1 no peito"""
    W=mats(pose);Rs,bs=W['spine'];Rh,bh=W['head'];c0=Rs.T@(Rh@V(0,8.92,-.02)+bh-bs);R0=Rs.T@Rh;c1=V(-.30,4.95,1.50);R1=eul(82,0,0);x=sm((k-.28)/.72);c=mix(c0,c1,x)+V(-.35,.35,.60)*math.sin(math.pi*x);R=_G.mistura_R(R0,R1,x);aba=c+R@V(-1.62,-.10,.35);m_=mix(V(-1.75,3.9,.6),aba,sm(k/.28)) if k<.28 else aba
    q=posed(pose,face,tuple(o),yaw,t=t,hand=(('R',tuple(m_)),),sem=('hat',),maos={'R':('solta','segurar',min(1,k/.28))},pulso={'R':(tuple(mix((-.1,-1,.2),(.35,-.5,.8),sm(k/.28))),(.3,.3,1),.8*max(.01,min(1,k/.28)))},**a);A,b=q[3]['spine']
    return join(q[:3],put(chapeu(),A@c+b,R=A@R)),q[3]
def s_outro_caminho(u,D,t):
    """As gotas voltam para ele, o olho abre, e a criatura volta inteira, com a cabeça inclinada, curiosa. Ele faz um cumprimento educado com o chapéu, dá meia-volta e pega a outra rua, assobiando. E os pés saem do chão: é o primeiro quadro do vídeo."""
    e=em_('outro-caminho');b1=e('ir')-.14
    if u<b1:
        z=sm(u/b1);o=V(-8.2,0,19.5);vo=rampa(u,-.05,.38);k=rampa(u,.52,.90)*(1-rampa(u,b1-.32,b1-.02));re=rampa(u,.84,1.05)*(1-rampa(u,b1-.45,b1-.15));ap=rampa(u,.10,.48)
        q,W=cumprimento(idle(t,spine=(17*re,0,0),head=(-20*(1-re)+4*re,0,0)),'ironico',o,158,t,k,wind=.3);c=W['head'][0]@V(0,9.5,0)+W['head'][1];L=[rua_i(),q,no_alto(bracos={j:rampa(u,.10+.05*j,.32+.05*j) for j in range(6)},corpo_=ap,cab=ap,acesos=rampa(u,.25,.6),giro=-30,inclina=32,tomba=22*rampa(u,.55,1.0))]
        for i in range(5):
            kk=rampa(u,-.10+.07*i,.20+.07*i)
            if .01<kk<.99: L.append(gota_c(mix(V(1,4+i*.6,18),c,kk)+V(0,2.4*math.sin(3.14*kk),0),.8*(1-.5*kk)))
        return tela(join(*[l for l in L if l is not None]),(-15.5+.8*z,4.4,37.5-1.*z),(-.8,17.2,6),62,'rua_noite',luz_i(t)+LC+[(-12.5,7,25,1.25,.85,.52,10)],t=t,cen=(0,20,4),ext=48)
    return gancho(u-D,t)# ---- textos e o olho do canto
def _sobe(u,passos):
    """passos: [(segundo, numero, abertura)]. Devolve numero, abertura e o pulso da troca"""
    n,ab,b=passos[0][1],passos[0][2],0
    for (a,n0,a0),(c,n1,a1) in zip(passos,passos[1:]):
        if u>=c: n=n1;ab=a0+(a1-a0)*rampa(u,c,c+.25);b=max(0,1-(u-c)/.35)
    return n,ab,b
def olhos_de(c,u,D):
    e=em_(c)
    if c=='um-ponto': x=u-e('conhecimento');return [dict(ab=.15*rampa(x,.35,.65),num=1 if x>.35 else None,al=rampa(x,-.05,.25),bate_=max(0,1-abs(x-.38)/.3))] if x>-.05 else []
    if c=='numero-sobe': n,ab,b=_sobe(u,[(0,1,.15),(e('chefe')+.05,2,.20),(e('coisa')+.05,3,.25),(e('ter')+.05,4,.31),(e('fica')+.05,5,.38)]);return [dict(num=n,ab=ab,bate_=b)]
    if c=='lanterna': x=u-e('quinze');k=rampa(x,-.2,.15);return [dict(num=int(round(5+10*k)),ab=.38+.12*k,bate_=max(0,1-abs(x-.15)/.3))]
    if c=='canto': x=u-e('trinta');k=rampa(x,-.2,.15);return [dict(num=int(round(15+15*k)),ab=.50+.16*k,bate_=max(0,1-abs(x-.15)/.3))]
    if c=='quarenta': x=u-e('quarenta');k=rampa(x,-.05,.12);return [dict(num=int(round(30+10*k)),ab=.66+.36*k,bate_=max(0,1-abs(x-.12)/.35),al=1-rampa(u,e('olhando')-.3,e('olhando')))]
    return []
def olhos_mais(c,u,D):
    e=em_(c)
    if c in('vazios','outra-rua'): return [dict(num=40,ab=1.,al=1-rampa(u,_em('vazios','várias')-.25,_em('vazios','várias')+.05))] if c=='vazios' else [dict(num=40,ab=1.,al=1-rampa(u,e('você',2)-.3,e('você',2)-.05))]
    if c=='berco':
        x=u-e('cinquenta');y=u-e('sessenta');k=rampa(x,-.1,.15);j=rampa(y,-.1,.15);return [dict(num=int(round(40+10*k+10*j)),ab=1.+.08*k+.14*j,veia=.25*k+.75*j,bate_=max(0,1-abs(x-.15)/.3,1-abs(y-.15)/.3),treme=2.5*j,olha=.8*math.sin(u*2.2)*j)]
    if c=='copo': k=rampa(u,e('machuca'),e('machuca')+.1);return [dict(num=60,ab=1.2,veia=1.,treme=2.5+7*k*math.exp(-3*max(0,u-e('machuca'))),olha=.3*math.sin(u*1.7))]
    if c=='vendado':
        b1=e('quem')-.14;b2=e('quem',1)-.16
        if u<b1: return [dict(num=0,ab=.02,cx=350,cy=212,s=150),dict(num=60,ab=1.2,veia=1.,cx=912,cy=212,s=150,treme=2.5)]
        return [dict(num=0,ab=.02)] if u<b2 else [dict(num=60,ab=1.2,veia=1.,treme=3.5,olha=.8*math.sin(u*5))]
    if c=='lua': k=rampa(u,e('elas')-.15,e('elas')+.15);return [dict(num=None,ab=.02+1.1*k,cor=tuple(mix((255,200,104),(255,92,70),k)),bate_=max(0,1-abs(u-e('elas')-.1)/.3),olha=.5*math.sin(u*3)*k)]
    if c=='gastar':
        b1=e('se')-.14;b2=e('eu')-.16;T=[.55,1.15,1.75,2.45,3.10]
        if u<b1: n,ab,b=_sobe(u,[(0,60,1.2)]+[(g+.42,55-4*i if i<4 else 41,1.08-.09*i) for i,g in enumerate(T)]);return [dict(num=n,ab=ab,bate_=.6*b,veia=max(0,1-u/2))]
        k=rampa(u,e('bastante')-.3,e('vazia')+.3);return [dict(num=int(round(41-40*k)),ab=.72-.60*k)]
    if c=='outro-caminho': k=rampa(u,.08,.42);return [dict(num=int(round(1+59*k)),ab=.12+1.0*k,bate_=max(0,1-abs(u-.42)/.3),al=1-rampa(u,e('ir')-.34,e('ir')-.16))]
    return []
def titulos(a,name,u,D,t):
    im=a.astype(np.float32)
    if name=='agarrado':
        t0=3.0;t1=em('agarrado','ela')-.10
        if t0<u<t1: im=bate(im,'NÃO TEM',170,150,u-t0,(251,243,230));im=bate(im,'NADA ALI',322,150,u-t0-.16,(255,196,104))
    if name=='numero-sobe':
        t0=em('numero-sobe','bloodborne')-.04;t1=em('numero-sobe','ele')-.14
        if t0<u<t1: x=u-t0;im=bate(im,'BLOODBORNE',520,116,x,(238,62,48))
    for k in olhos_de(name,u,D)+olhos_mais(name,u,D): im=olho_i(im,t=t,**k)
    return np.clip(im,0,255).astype(np.uint8)
SC={'agarrado':s_agarrado,'parede-vazia':s_parede_vazia,'um-ponto':s_um_ponto,'numero-sobe':s_numero_sobe,'lanterna':s_lanterna,'canto':s_canto,'quarenta':s_quarenta,'replay':s_replay,
 'vazios':usa('vazios',com=_com_v,ator=_ator_v,clima='rua_noite',alto=(-3.2,-5.6),perto=.74),
 'outra-rua':s_outra_rua,'berco':s_berco,'copo':s_copo,'vendado':s_vendado,'lua':s_lua,'gastar':s_gastar,'outro-caminho':s_outro_caminho}
EMO={'agarrado':'surpreso medo','parede-vazia':'curioso serio curioso surpreso','um-ponto':'surpreso triste surpreso curioso','numero-sobe':'determinado curioso surpreso ironico surpreso','lanterna':'feliz ironico','canto':'curioso medo','quarenta':'sereno surpreso','replay':'feliz sereno','vazios':'serio surpreso serio ironico',
 'outra-rua':'curioso surpreso','berco':'sereno triste curioso','copo':'confiante surpreso medo dor','vendado':'medo','lua':'serio','gastar':'determinado surpreso curioso sereno','outro-caminho':'ironico feliz'}
# ---- para o catalogo de cenas: o que aparece e o que cada palavra dispara
DESC={c:' '.join(f.__doc__.split()) for c,f in SC.items() if callable(f) and f.__doc__ and not isinstance(f,usa)}
MOMENTO={
 'agarrado':dict(levanta='sobe de uma vez ate o meio da torre',te_2='a capa se aperta em volta dele',ela='corte: despenca e cai sentado'),
 'parede-vazia':dict(olha='olha para cima',parede='a camera mostra a parede inteira',você_1='corte: visto do alto, com a pedrinha',então='corte: joga a pedrinha',foi='a pedrinha bate no nada'),
 'um-ponto':dict(não='vira as maos, vazias',estranho='o chapeu cai na cabeca',ganha='estende as maos',ponto='corte: a plaquinha +1 cai',conhecimento='o olho do canto se desenha',como='corte: vira a plaquinha',agora='abre os bracos',pouquinho='olha para o olho do canto'),
 'numero-sobe':dict(coisa='arregala os olhos com o bilhete',fica='o numero sobe para 5',bloodborne='BLOODBORNE',ele='corte: a porta enorme',sobe='empurra a porta',encara='os olhos da sombra acendem',chefe='fecha a porta',ou='corte: le o bilhete',era='amassa e joga longe',melhor='corte: a fechadura',ter='um olho espia de volta',tem='corte: o cranio',você_1='corte: mais perto',usa='o cranio cochicha',ideia='abaixa o cranio',conforme='corte: a rua',mundo='a rua muda de cor',muda_1='a rua ja mudou'),
 'lanterna':dict(conhecimento='continua com a mao no ar',quinze='numero 15',começa='corte: a lanterna fica azul',magia='o raio passa no chapeu',obrigado='corte: a mao no ar e a fumaca'),
 'canto':dict(canta='o canto comeca',trinta='numero 30',desafinado='corte: tapa o ouvido',antes='corte: a sombra na parede',ver='sopra a vela e volta de re'),
 'quarenta':dict(lá='mais bracos na parede',cheia='a criatura inteira',quarenta='numero 40',olha='a gota cai no chapeu',parede='a camera sobe',ela='o primeiro braco',tamanho='o corpo',torre='a cabeca',pendurada='corte: a cabeca de perto',olhando='vira e acende os olhos'),
 'replay':dict(passou='fim da primeira passada',quando='corte: descansando',embaixo='o dedo desce',dela='o dedo para',descansar='o dedo desiste'),
 'outra-rua':dict(certa='a pedra brilha',e_1='o dedo solta',pesadelo='nevoa e lapides ate o fundo',tiver='mostra a pedra',delas='corte: os dedos descem',você_2='corte: dentro da mao',abre='abre os olhos',olho='a mao comeca a abrir',dentro='a mao esta aberta'),
 'berco':dict(cinquenta='numero 50',sessenta='numero 60',escuta='ele entra com o chocalho',muda='a agulha treme',música='a sombra danca sozinha',mais='ele percebe',com_1='corte: o quarto do berco',procura='corte: olha dentro',não='o berco para',bebê_1='o som vem de tras'),
 'copo':dict(bastante='segunda gota',enxergar='terceira e quarta gotas',bicho='a sombra do bicho se mexe',juntar='primeira gota',tudo='ultima gota',não='racha',sabe='racha do outro lado',cabeça='espirra na testa',tem='corte: a quina da parede',machuca='o copo racha todo',olhar='cobre os olhos',ele='espia por cima da mao'),
 'vendado':dict(quem='corte: o viajante embaixo da criatura',tranquilo='a telha cai atras dele',quem_1='corte: ele atras do poste'),
 'lua':dict(muda='a lua comeca a ficar vermelha',não='a lua esta vermelha',elas='a primeira criatura aparece',querendo='corte: o viajante levanta a venda'),
 'gastar':dict(nisso='volta a olhar para a gota',se='corte: a parede da igreja',bastante='a criatura comeca a sumir',vazia='a parede fica vazia',eu='corte: a ultima gota',pensei='olha para a torre',ver='fecha os olhos',tranquilo='abre os olhos'),
 'outro-caminho':dict(ir='corte: vem pela outra rua, e emenda no gancho')}
# ---- som: EV[cena] = lambda duracao: [(arquivo em public/audio/sfx, instante na cena, volume)]
CORTE=.32   # sopro em cada troca de cena
def _ev_agarrado(d):
    e=em_('agarrado');q0=e('levanta')-.05;sq=e('te',2)-.05;b=e('ela')-.10
    return [('whoosh',0,.70),('impact',0,.55),('3d/barro',.03,.45),('3d/vento',0,.26,d),('3d/pedra_cai',.95,.40,1.2),('3d/ruir',q0-.02,.45,1.2),('whoosh',q0+.05,.55),('3d/rangido',sq,.50,.8),('3d/racha',sq+.12,.55),('3d/ossos',sq+.34,.40),('impact',2.98,.55),('whoosh',b,.45),('3d/tomba',b+.45,.48,.5),('3d/barro',b+.47,.28),('3d/sininho',b+.66,.34)]
def _ev_parede(d):
    e=em_('parede-vazia');b1=e('você',1)-.12;tk=e('foi')-.02;return [('3d/vento',0,.28,d),('3d/bota_pisa',.10,.32),('3d/arranha',.28,.14,.5),('3d/sino_longe',e('parede')-.1,.26,1.8),('3d/toc',b1+.25,.14),('3d/toc',b1+1.72,.14),('whoosh',e('então')-.04,.34),('3d/toc',tk,.75),('3d/vidro',tk+.01,.20,.5),('3d/toc',tk+.53,.34),('3d/duvida',tk+.56,.30)]
def _ev_ponto(d):
    e=em_('um-ponto');c=e('ponto')-.39;c2=e('como')-.10;return [('3d/vento',0,.22,d),('whoosh',e('estranho')-.35,.40),('3d/tomba',e('estranho')+.08,.50,.5),('3d/plim',c+.02,.30,.6),('3d/moeda_cai',c+.30,.50),('3d/plim',e('conhecimento')-.02,.42,1.0),('3d/olho',e('conhecimento')+.34,.46),('whoosh',c2+.36,.36),('3d/lata',c2+.88,.22),('3d/lata',c2+1.12,.18),('3d/duvida',e('agora'),.30)]
def _ev_numero(d):
    e=em_('numero-sobe');b1=e('ele')-.14;ch=e('chefe')+.02;b2=e('ou')-.06;us=e('usa')-.1;b5=e('conforme')-.16
    return [('3d/vento',0,.34,b1),('3d/sino_longe',.05,.30,2.0),('impact',e('bloodborne')-.04,.85),('3d/taiko',e('bloodborne')+.20,.55),('3d/porta',e('sobe')-.12,.55,1.0),('3d/passo_gigante',e('encara')-.25,.60),('3d/rosnado',e('encara')+.02,.45,.7),('3d/tomba',ch+.16,.90,.9),('3d/olho',e('chefe')+.05,.30),('3d/pagina',b2+.05,.45),('3d/papelada',e('era')+.02,.45,.4),('whoosh',e('era')+.20,.45),('3d/olho',e('coisa')+.05,.30),('3d/chave',e('melhor')-.05,.28,.6),('3d/olho',e('ter'),.55),('impact',e('ter')+.05,.34),('whoosh',e('ter')+.16,.40),
            ('3d/ossos',e('tem')-.05,.28),('3d/sopro',us+.05,.34),('3d/sopro',us+.65,.30),('3d/ossos',us+.25,.18),('3d/olho',e('fica')+.05,.30),('3d/vento',b5,.34,d-b5),('3d/luz_desce',e('mundo')-.10,.40,1.1),('3d/corte_luz',e('muda',1),.28)]
def _ev_lanterna(d):
    e=em_('lanterna');tr=e('magia')+.06;b1=e('começa')-.14;return [('3d/vento',0,.18,d),('3d/olho',e('quinze')-.05,.34)]+[('3d/bota_pisa',.15+.6*i,.26) for i in range(4)]+[('3d/rangido',.5,.16,.5),('3d/liga',b1+.30,.44),('riser',tr-.62,.34,.62),('3d/explode',tr-.02,.55),('3d/golpe_luz',tr,.55),('3d/ricochete',tr+.16,.50),('3d/fumaca_',e('obrigado')+.02,.34,1.3)]
def _ev_canto(d):
    e=em_('canto');so=e('ver')+.02;return [('3d/olho',e('trinta')-.05,.34),('3d/vento',0,.16,d)]+[('3d/pe_descalco',.20+.51*i,.24) for i in range(5)]+[('3d/lamento',e('canta')-.25,.30,so-e('canta')+.2),('3d/rangido',e('desafinado')+.05,.20,.6),('3d/sopro',so-.04,.60),('3d/apaga',so+.02,.50),('3d/pe_descalco',so+.32,.30),('3d/pe_descalco',so+.68,.30)]
def _ev_quarenta(d):
    e=em_('quarenta');go=e('olha')-.12;k=e('ela')-.05;o=e('olhando');return [('impact',e('quarenta')-.02,.42),('3d/olho',e('quarenta'),.50),('3d/vento',0,.28,d)]+[('3d/bota_pisa',.10+.5*i,.28) for i in range(4)]+[('3d/tchibum',go-.01,.30,.5),('3d/toc',go,.40),('riser',e('parede')-.2,.34,k-e('parede')+.25)]+[('3d/racha' if i%2 else '3d/pedra_cai',k+.40*i,.34,.5) for i in range(6)]+[('3d/passo_gigante',k,.50),('3d/passo_gigante',e('torre'),.65),('3d/colosso_geme',e('pendurada')-.15,.60,2.2),('3d/ossos',o-.3,.30)]+[('3d/plim',o-.05+.16*i,.18+.02*i,.5) for i in range(5)]
def _ev_replay(d):
    e=em_('replay');b1=e('passou')+.36;b2=e('quando')-.14;return [('3d/riscos_volta',0,.45,.6),('3d/vento',0,.16,d),('3d/assobio',.75,.34,1.6),('3d/assobio',2.35,.30,1.4),('3d/catraca',.4,.10,b1),('3d/mastiga',b1+.10,.45,.8),('3d/ronquinho',b2+.15,.36,1.6),('3d/rangido',e('embaixo')-.1,.40,.9),('3d/colosso_geme',e('descansar'),.28,.6)]
def _ev_vazios(d):
    e=em_('vazios');return [('3d/vento',0,.30,d),('3d/turba',0,.16,d)]+[('3d/pedra_cai',e('tem')+.14+.34*i,.34,.5) for i in range(5)]+[('3d/passo_gigante',e('tem')+.10,.50),('3d/passo_gigante',e('tem')+.78,.55),('3d/colosso_geme',e('agarradas')+.1,.40,1.5),('3d/duvida',e('ninguém')+.05,.34)]
def _ev_outra(d):
    e=em_('outra-rua');b1=e('delas')-.16;b2=e('você',2)-.14;return [('3d/vento',0,.24,b2),('3d/plim',e('tiver')-.02,.34,1.0),('3d/coracao',e('certa'),.30,.9),('3d/rangido',b1+.02,.50,1.0),('3d/ruir',b1+.45,.45,1.0),('3d/tomba',b1+1.28,.85,1.0),('whoosh',b1+1.45,.45),('3d/coracao',b2,.45,.9),('3d/rangido',e('olho')+.05,.45,1.0),('3d/uivo',e('dentro')-.1,.26,1.6),('3d/vento',e('olho'),.42,d-e('olho')),('3d/corvo',e('pesadelo')-.05,.20)]
def _ev_berco(d):
    e=em_('berco');b1=e('com',1)-.14;su=e('bebê',1)-.02;return [('3d/olho',e('cinquenta')-.05,.34),('3d/musica',.02,.34,e('música')),('3d/arranha',e('muda'),.26,.5),('3d/koto_triste',e('música')+.1,.30,b1-e('música')-.1),('3d/olho',e('sessenta')-.05,.44)]+[('3d/rangido',b1+.10+.98*i,.30,.7) for i in range(4)]+[('3d/lamento_curto',e('escuta')-.1,.22,1.8),('3d/lata_treme',b1+1.6,.20,.8),('3d/lata_treme',b1+2.9,.18,.7),('3d/apaga',e('não'),.28),('3d/lamento_curto',su-.02,.40,.9),('3d/lata',su+.52,.50),('3d/corrida',su+.20,.50,.6)]
def _ev_copo(d):
    e=em_('copo');r1=e('não')-.02;r2=e('sabe')-.05;r3=e('cabeça')+.02;m=e('machuca');G_=[e('juntar')-.25,e('bastante')-.20,e('enxergar')-.32,e('enxergar')+.05,e('tudo')-.10]
    return [('3d/olho',0,.20)]+[('3d/tchibum',g,.26+.02*i,.45) for i,g in enumerate(G_)]+[('3d/plim',g+.02,.20,.6) for g in G_]+[('3d/vidro',r1,.60),('3d/racha',r1,.60),('3d/toc',r1+.55,.34),('3d/vidro',r2,.55),('3d/racha',r2,.55),('3d/toc',r2+.5,.34),('3d/vidro',r3,.60),('3d/racha',r3,.60),('3d/onda',r3+.1,.24,.8),('3d/vento',e('tem')-.3,.24,d-e('tem')+.3),('3d/rosnado',e('bicho')-.05,.34,.8),('3d/coracao',e('bicho')+.2,.34,1.0),('impact',m-.03,.65),('3d/vidro',m,.75),('3d/racha',m+.05,.65),('whoosh',e('olhar')-.16,.34)]
def _ev_vendado(d):
    e=em_('vendado');b1=e('quem')-.14;b2=e('quem',1)-.16;tc=e('tranquilo')+.12;return [('3d/vento',0,.20,d),('3d/assobio',.10,.26,1.2),('3d/coracao',.2,.26,1.2),('3d/assobio',b1+.10,.34,1.5),('3d/assobio',b1+1.9,.30,1.3)]+[('3d/bota_pisa',b1+.1+.58*i,.26) for i in range(6)]+[('whoosh',tc-.45,.30),('3d/lata',tc,.45),('3d/pedra_cai',tc,.50,.7),('3d/lata_treme',b2,.34,1.3),('3d/coracao',b2+.05,.44,1.3),('3d/assobio',b2+.25,.22,1.1)]
def _ev_lua(d):
    e=em_('lua');a=e('elas')-.30;return [('3d/vento',0,.34,d),('3d/sobe',.1,.34,1.6),('3d/gongo' if False else '3d/taiko',e('muda')-.05,.70),('3d/uivo',e('muda')+.2,.28,1.6)]+[('3d/pedra_cai',a+.17*i,.30,.5) for i in range(7)]+[('3d/passo_gigante',a+.05,.60),('3d/passo_gigante',a+.55,.65),('3d/colosso_geme',a+.3,.46,1.3),('3d/papelada',e('querendo')-.05,.26,.3),('3d/papelada',d-.34,.30,.3)]
def _ev_gastar(d):
    e=em_('gastar');b2=e('eu')-.16;T=[.55,1.15,1.75,2.45,3.10];g0=e('bastante')-.25
    return [('3d/vento',0,.16,d)]+[('3d/plim',x+.42,.34,.7) for x in T]+[('3d/moeda_cai',x+.42,.22) for x in T]+[('3d/olho',e('se')-.1,.24),('3d/luz_desce',g0,.40,1.6)]+[('3d/apaga',g0+.20*i,.34) for i in range(6)]+[('3d/sopro',e('vazia')+.05,.40),('3d/plim',b2+.1,.26,1.0),('3d/grilos',e('ver')-.1,.14,d-e('ver'))]
def _ev_outro(d):
    e=em_('outro-caminho');b=e('ir')-.14;return [('3d/plim',0,.34,.7),('3d/plim',.14,.30,.7),('3d/olho',.20,.50),('3d/passo_gigante',.30,.45),('3d/colosso_geme',.75,.30,1.0),('whoosh',.55,.26),('3d/vento',0,.24,d),('3d/assobio',b+.10,.34,d-b-.16)]+[('3d/bota_pisa',b+.12+.38*i,.32) for i in range(3)]
EV={'agarrado':_ev_agarrado,'parede-vazia':_ev_parede,'um-ponto':_ev_ponto,'numero-sobe':_ev_numero,'lanterna':_ev_lanterna,'canto':_ev_canto,'quarenta':_ev_quarenta,'replay':_ev_replay,'vazios':_ev_vazios,'outra-rua':_ev_outra,'berco':_ev_berco,'copo':_ev_copo,'vendado':_ev_vendado,'lua':_ev_lua,'gastar':_ev_gastar,'outro-caminho':_ev_outro}
def curvas(S,tot):
    """trilha por cena: some na queda do gancho, no toque da pedrinha, na vela apagada e na parede vazia; cresce no BLOODBORNE, na criatura e na lua; termina no volume em que o gancho comeca"""
    a=lambda c,*k:S[c][0]+em(c,*k);f=lambda c:S[c][0];z=lambda c:sum(S[c])
    tr=[(0,.50),(a('agarrado','levanta'),.54),(a('agarrado','esmaga')+.3,.56),(a('agarrado','ela')+.30,.56),(a('agarrado','ela')+.42,.05),(z('agarrado'),.08),(f('parede-vazia')+.6,.22),(a('parede-vazia','parede'),.30),(a('parede-vazia','então'),.24),(a('parede-vazia','foi')-.1,.18),(a('parede-vazia','foi')+.05,.03),(z('parede-vazia')-.1,.04),(f('um-ponto')+.5,.26),(a('um-ponto','conhecimento'),.36),(a('um-ponto','pronto'),.30),(z('um-ponto')-.3,.26)]
    tr+=[(f('numero-sobe')+.3,.44),(a('numero-sobe','bloodborne'),.60),(a('numero-sobe','tudo'),.50),(a('numero-sobe','chefe'),.48),(a('numero-sobe','chefe')+.2,.18),(a('numero-sobe','coisa'),.30),(a('numero-sobe','ter')-.1,.16),(a('numero-sobe','tem'),.28),(a('numero-sobe','ideia'),.20),(a('numero-sobe','conforme'),.34),(a('numero-sobe','muda',1),.50),(f('lanterna')+.3,.34),(a('lanterna','magia')-.1,.44),(a('lanterna','magia')+.3,.08),(z('lanterna')-.3,.14),(f('canto')+.4,.14),(a('canto','ver'),.10),(a('canto','ver')+.1,.02),(z('canto'),.06)]
    tr+=[(f('quarenta')+.3,.24),(a('quarenta','parede'),.30),(a('quarenta','ela'),.42),(a('quarenta','torre'),.58),(a('quarenta','você',1),.62),(z('quarenta')-.1,.56),(f('replay')+.2,.20),(a('replay','quando'),.22),(z('replay')-.2,.20),(f('vazios')+.4,.36),(a('vazios','várias'),.50),(a('vazios','ninguém'),.30),(f('outra-rua')+.3,.28),(a('outra-rua','pega'),.46),(a('outra-rua','você',2),.10),(a('outra-rua','dentro'),.30),(a('outra-rua','pesadelo'),.44),(f('berco')+.2,.06),(a('berco','sessenta'),.05),(z('berco')-.5,.05)]
    tr+=[(f('copo')+.2,.34),(a('copo','tudo'),.42),(a('copo','não')-.05,.42),(a('copo','não')+.05,.14),(a('copo','cabeça'),.34),(a('copo','bicho'),.24),(a('copo','machuca'),.46),(z('copo')-.2,.30),(f('vendado')+.3,.34),(a('vendado','monstro'),.38),(a('vendado','treme'),.22),(f('lua')+.3,.40),(a('lua','muda'),.52),(a('lua','aparecem'),.62),(z('lua')-.2,.48),(f('gastar')+.4,.28),(a('gastar','bastante'),.32),(a('gastar','vazia'),.10),(a('gastar','pensei'),.14),(z('gastar')-.3,.16),(f('outro-caminho')+.3,.40),(tot-.05,.50)]
    return sorted(tr,key=lambda p:p[0]),[(0,0),(tot,0)],[],.03