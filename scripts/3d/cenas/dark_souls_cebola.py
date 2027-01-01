"""Dark Souls: nao ajude o cavaleiro-cebola (productions/dark-souls-cebola)"""
import pecas,cv2
from truques import *
from duelo import chapeu,letras,sol_branco,_raiz
from gigantes import poeirao,brilhinho,cabo
from objetos import bate,faiscas
from povo import corre,agachado,luzt,cavaleiro,_cavaleiro,lampiao,esqueleto,rumo,chama
from lugares import chao
from pistas import lago
from catarina import *
from catarina import _pisa,_gomos
from cenas.dark_souls_3_gundyr import assenta,ajo,mistura_R,de_chapeu
from cenas.dark_souls_patches import no_tronco,tranqueira
from cenas.dark_souls_2_elevador import dk
J_=lambda *a:join(*[q for q in a if q is not None])
FILL=lambda x,y,z,k=1.,r=14,c=(.70,.56,.40):(x,y,z,c[0]*k,c[1]*k,c[2]*k,r)
G.update(
 sen=dict(sun=(-.42,.66,.62),sunc=(1.22,1.00,.70,.85),amb=((.125,.112,.10),(.215,.225,.25)),fog=((.62,.50,.34),.0062,(.33,.32,.31),.9),expo=1.06,bloom=.42),
 sen_noite=dict(sun=(.40,.72,.50),sunc=(.34,.42,.68,.7),amb=((.045,.045,.065),(.10,.115,.18)),fog=((.075,.09,.15),.0085,(.022,.028,.062),.9),expo=1.34,bloom=.55),
 masmorra=dict(sun=(.30,.85,.45),sunc=(.34,.27,.20,.6),amb=((.055,.046,.04),(.095,.085,.085)),fog=((.060,.040,.028),.014,(.012,.010,.012),.9),expo=1.32,bloom=.55),
 giz=dict(sun=(.55,.60,.75),sunc=(.40,.30,.20,.6),amb=((.05,.042,.04),(.10,.09,.10)),fog=((.03,.022,.02),.012,(.012,.010,.014),.85),expo=1.34,bloom=.5),
 vazio_c=dict(sun=(-.3,.8,.5),sunc=(.16,.19,.30,.5),amb=((.025,.026,.04),(.055,.062,.10)),fog=((.012,.014,.026),.010,(.006,.007,.014),.8),expo=1.34,bloom=.62),
 anor=dict(sun=(.52,.58,.55),sunc=(1.34,1.10,.74,.85),amb=((.17,.15,.12),(.27,.26,.27)),fog=((.80,.62,.36),.0052,(.42,.36,.30),.9),expo=.98,bloom=.42),
 brejo=dict(sun=(-.35,.75,.50),sunc=(.36,.44,.26,.6),amb=((.050,.060,.038),(.10,.125,.085)),fog=((.085,.115,.060),.020,(.022,.032,.020),.9),expo=1.30,bloom=.5),
 cova=dict(sun=(.30,.80,.45),sunc=(.42,.26,.18,.6),amb=((.060,.032,.026),(.095,.070,.075)),fog=((.115,.040,.020),.012,(.020,.011,.014),.9),expo=1.32,bloom=.6),
 cova_fria=dict(sun=(.30,.80,.45),sunc=(.40,.42,.50,.6),amb=((.050,.052,.066),(.10,.108,.14)),fog=((.070,.076,.100),.013,(.020,.022,.034),.9),expo=1.30,bloom=.5),
 trilha=dict(sun=(.45,.62,.55),sunc=(.36,.44,.66,.7),amb=((.045,.048,.066),(.10,.112,.165)),fog=((.070,.084,.135),.013,(.018,.022,.048),.9),expo=1.34,bloom=.6),
 ash=dict(sun=(-.62,.66,.30),sunc=(.86,.84,.74,.8),amb=((.13,.128,.12),(.20,.21,.225)),fog=((.56,.58,.54),.0092,(.36,.39,.39),.9),expo=.98,bloom=.38),
 aurora_c=dict(sun=(-.50,.40,-.62),sunc=(1.30,.88,.44,.8),amb=((.115,.092,.075),(.19,.17,.18)),fog=((.74,.38,.15),.0066,(.15,.10,.15),.95),expo=1.14,bloom=.6))
def boca_d(W): return W['head'][0]@V(0,7.5,1.42)+W['head'][1]
def nk(pose,P,o=(0,0,0),yaw=0,s=ST):
    """ponto do mundo -> ponto que hand= do cavaleiro espera"""
    A,b=mats(pose,(0,0,0),yaw)['spine'];return tuple(A.T@((V(*P)-V(*o))/s-b))
pe=pes_no_chao
def kav(p,o,yaw,t,**k): return catarina(p,tuple(o),yaw,t,**k)
def k_sentado(t,o,yaw=0,cai_=0.,h=2.0,**k):
    """o cavaleiro sentado, com as maos nos joelhos"""
    p=senta(t,h,cai_=cai_);p.update(k.pop('p',{}));k.setdefault('hand',descansa_maos(p));k.setdefault('pulso',PJ);k.setdefault('escudo',None);k.setdefault('espada',None);return kav(p,o,yaw,t,**k)
def flash(x,d=.28): return max(0.,1-x/d)**2 if x>=0 else 0.
def claro(im,k,c=(255,240,205)):
    if k<=.01: return im
    return np.clip(im+(np.array(c,np.float32)-im)*min(1,k),0,255).astype(np.uint8)
# ---------------------------------------------------------------- o portao da Fortaleza de Sen
Y_S=2.0*ST   # altura do degrau onde ele senta
@unico
def _grade():
    """as tiras de ferro esverdeado do portao, com rebites e pontas embaixo; pe em y=0"""
    m=M();c=srgb('#5f6e60');r=don.rng
    for i in range(9):
        x=-6.0+1.5*i
        for j in range(5): box(m,(x,1.5+2.9*j+1.45,0),(.66,2.92,.20),'x',c*r.uniform(.85,1.12))
        spike(m,(x,1.55,0),(x,.05,0),.34,'x',c*.9,4,.35)
        for j in range(12): lathe(m,[(0,.15),(.08,.12),(.13,.02)],'x',c*1.35,(x,2.0+1.18*j,.10),rot('x',90),seg=6)
    for j in range(5):
        for i in range(4): box(m,(-4.9+3.3*i,3.0+2.75*j,.12),(3.28,.62,.18),'x',c*r.uniform(.9,1.15))
        for i in range(17): lathe(m,[(0,.13),(.10,.02)],'x',c*1.4,(-6.0+.75*i,3.0+2.75*j,.21),rot('x',90),seg=6)
    return static(m)
@unico
def patio_sen():
    r=don.rng;m=M();c='#8a765a';F=(-6.6,6.6,Y_S,14.6);blocos(m,-34,34,0,30,0,c,5,F,(1.8,2.6),(3.0,5.2))
    for s in(-1,1):   # ombreiras grossas e contrafortes
        for k in range(6): box(m,(s*7.7,1.25+2.5*k,.55),(2.2*r.uniform(.96,1.04),2.42,1.6),'x',srgb('#9a8567')*r.uniform(.85,1.1))
        for k in range(12): box(m,(s*19,1.3+2.6*k,1.2),(4.2,2.5,2.8),'x',srgb('#84715a')*r.uniform(.8,1.08))
    for i in range(7): box(m,(-7.2+2.4*i,15.9,.6),(2.32,2.4,1.8),'x',srgb('#9a8567')*r.uniform(.85,1.12))
    for i in range(12): box(m,(-33+6*i,31.2,.2),(3.4,2.6,2.0),'x',srgb(c)*r.uniform(.8,1.05))
    # o corredor de dentro, escuro
    for k in range(9):
        z=-3.-6*k
        for s in(-1,1): box(m,(s*7.4,8.,z),(1.6,16.5,5.9),'x',srgb('#5c4e3e')*r.uniform(.8,1.1))
        box(m,(0,15.6,z),(15,1.2,5.9),'x',srgb('#4e4235')*r.uniform(.8,1.1))
        for i in range(4): box(m,(-5.2+3.5*i,Y_S-.3,z),(3.42,.6,5.85),'x',srgb('#6d5e49')*r.uniform(.8,1.12))
    # o degrau onde ele senta, com musgo
    for i in range(6):
        for j in range(2): box(m,(-8.75+3.5*i,Y_S*(.25+.5*j),2.1),(3.44,Y_S*.49,4.2+.1*j),'x',srgb('#7d6b52')*r.uniform(.82,1.12))
    for i in range(26): x,z=r.uniform(-10,10),r.uniform(.8,4.1);w=r.uniform(.5,1.3);lathe(m,[(0,w),(.09,w*.7)],'x',srgb('#5d6a34')*r.uniform(.75,1.2),(x,Y_S+.03,z),rot('y',r.uniform(0,360)),seg=6,sz=.6)
    chao(m,-36,36,4.2,44,'#7c7058',2.6,8,.13)
    for i in range(46): a,b=r.uniform(-24,24),r.uniform(5.2,34);w=r.uniform(.5,1.6);lathe(m,[(0,w),(.07,w*.65)],'x',srgb('#566330')*r.uniform(.75,1.2),(a,.04,b),rot('y',r.uniform(0,360)),seg=6,sz=.7)
    for x,z,q in((-13,7,1.3),(13.5,6.5,1.6),(15.5,10,.8),(-16,12,1.0),(-10.5,5.4,.7)): rock(m,(x,.1,z),q,'#7a6a54')
    return static(m)
def portao_c(ab=0.,treme=0.): return put(_grade(),(treme,Y_S+12.2*ab,-1.0))
KO,KY=V(2.35,0,3.15),-12        # onde o cavaleiro senta no gancho, e o giro
AO,AY=V(-1.95,0,7.6),62         # o Donecker de antes
CAM_P=(V(-.45,5.9,28.6),V(-.05,5.35,4.2),36.)
def arma_no_degrau(o=(6.6,0,2.0)): return J_(put(espadona(),V(o[0],Y_S+1.60,o[2]-.3),R=rot('z',-13)@rot('x',-14)@rot('y',20)),put(escudo_c(),V(o[0]+.9,Y_S+1.30,o[2]+1.0),R=rot('y',16)@rot('x',-16)))
def oferece(t,o=None,yaw=None):
    """o Donecker de antes, inclinado, com a mao estendida para o cavaleiro"""
    o,yaw=(AO if o is None else o),(AY if yaw is None else yaw);p=idle(t,bob=-.55,spine=(15,0,0),head=(-10+1.5*math.sin(t*2.2),2*math.sin(t*1.7),4*math.sin(t*1.3)));return pe(p,o,yaw,.72,-.15,.75)
MAO_A=(1.05,5.55,2.25)
def gancho_c(t,face=None,extra=()):
    """o quadro que abre e fecha o video"""
    k,_=k_sentado(t,KO,KY);A,_=dk(oferece(t),face,tuple(AO),AY,t,hand=(('L',MAO_A),),maos={'L':'aberta','R':'solta'},pulso={'L':((.10,.12,1),(.25,1,-.10))},wind=.18)
    return J_(patio_sen(),portao_c(),arma_no_degrau(),k,A,motes(t,40,(0,7,8),(22,14,16),4,'#e8d8b0',.05,.35,.8,.6),*extra)
def luz_p(k=1.): return [FILL(-5,8,17,.95*k,17),FILL(5,7,14,.45*k,12)]
def s_portao(u,D,t):
    h=em('portao-dois','não')-.04;x=u-h
    if x<0:   # o primeiro quadro; o segundo Donecker entra correndo no fim
        z=sm(u/h);en=h-.62;L=[]
        if u>en: f=(u-en)/.62;o=mix((-10.8,0,4.9),(-4.65,0,6.6),f);p=corre(t*17,1.);p['spine']=(20,0,0);L.append(dk(p,expr('medo',ab=.55),tuple(o),74,t,wind=1.3,back=.7,fala=False,sem=('sword',),hand=(('L',(1.2,7.4,2.0)),('R',(-1.3,7.0,2.1))),maos='aberta')[0])
        q=gancho_c(t,'feliz',L);return tela(q,CAM_P[0]-V(0,0,.9*z),CAM_P[1],CAM_P[2],'sen',luz_p(),t=t,cen=(0,6,6),ext=26)
    # tapa a boca, os dois caem sentados, e o chapeu do de antes vai parar no elmo
    f=rampa(x,.10,.52);qd=min(1,max(0,(x-.10)/.42))**2;ao=AO+V(-.38*f,0,.35*f);ay=mix(AY,26,f);pa=pm(oferece(t),no_piso(t,ao,ay,head=(-4,-30,0)),qd);tr=max(0,1-x/2.2)
    if qd>=1: pa=no_piso(t,ao,ay,head=(-4+3*math.sin(t*15)*tr,-30+4*math.sin(t*11)*tr,0),spine=(-2,0,0))
    ea=expr('surpreso',olho=1.18,iris=.7);A,Wa=dk(pa,ea,tuple(ao),ay,t,fala=False,sem=('hat',),wind=.3,hand=(('L',(1.75,6.7+.3*math.sin(t*16)*tr,1.9)),('R',(-2.1,6.4+.3*math.sin(t*14)*tr,1.5))),maos='aberta')
    bo=boca_d(Wa);bo0=ao+mix(V(-2.7,0,-1.0),V(-1.02,0,-1.10),qd);by=float(mix(72,34,f));pb=pm(stance(.7,spine=(12,0,0)),pe(idle(t,bob=-.45,spine=(27,0,0),head=(-16,0,0)),bo0,by,.95,-.35,.9),qd);Rh=Wa['head'][0];fw=Rh@V(0,0,1);lt=Rh@V(1,0,0)
    if qd>=1: pb=pe(idle(t,bob=-.45,spine=(27,0,0),head=(-16,0,0)),bo0,by,.95,-.35,.9)
    pb['head']=(-14,-20*rampa(x,1.0,1.25),0);omb=Wa['spine'][0]@V(1.15,6.35,.35)+Wa['spine'][1];hn=lambda P:no_tronco(pb,P,bo0,by);iv=rot('y',-by)
    B,Wb=dk(pb,None if x<1.05 else mixe(VOZ['expr'],expr('bravo'),.3) if VOZ['expr'] else 'bravo',tuple(bo0),by,t,wind=.8*(1-f)+.2,sem=('sword',),hand=(('L',hn(omb)),('R',hn(bo+fw*.22-lt*.45+V(0,-.10,0)))),maos={'L':'aberta','R':'reta'},pulso={'L':(tuple(iv@(fw+V(0,-.3,0))),tuple(iv@V(0,-1,0)),1),'R':(tuple(iv@(lt+V(0,.22,0))),tuple(iv@-fw),1)})
    dr=rampa(x,1.05,1.45);k,Ik=k_sentado(t,KO,KY,cai_=dr);Hk=Ik['W']['head'];pc=Ik['g'](Hk[0]@V(0,8.80,0)+Hk[1]);v=min(1,x/.92)
    if v<1: W0=mats(oferece(t),tuple(AO),AY)['head'];p0=W0[0]@V(0,8.92,0)+W0[1];c=mix(p0,pc,v)+V(0,9.0*v*(1-v),2.4*v*(1-v));R=rot('z',-360*v)@rot('x',18*math.sin(v*6))
    else: q_=max(0,1-(x-.92)/.22);c=pc+V(0,.25*q_*abs(math.sin((x-.92)*22)),0);R=Ik['Rh']@rot('z',7)
    q=J_(patio_sen(),portao_c(),arma_no_degrau(),k,A,B,put(chapeu(),c,R=R),motes(t,40,(0,7,8),(22,14,16),4,'#e8d8b0',.05,.35,.8,.6),poeirao(ao+V(-.6,0,1),x-.45,26,3,.13,1.0,'#a8987a',2.2) if x>.45 else None,zzz(Ik['topo']+V(-1.7,1.0,.4),t,rampa(x,1.35,1.7),.85))
    z=sm((x-1.0)/1.6);return tela(q,mix(CAM_P[0]-V(0,0,.9),(-.75,6.0,27.0),z),mix(CAM_P[1],(-.45,5.6,4.4),z),CAM_P[2],'sen',luz_p(),t=t,cen=(0,6,6),ext=26,shake=.16*flash(x,.3)+.10*flash(x-.5,.3))
# ---------------------------------------------------------------- quatro riscos na parede
RISCOS=[(-3.1,6.35,4),(-2.15,6.25,-3),(-1.2,6.4,2),(-.25,6.3,-4)]
@unico
def parede_giz():
    m=M();blocos(m,-22,22,0,24,0,'#5f5449',9,None,(1.7,2.4),(2.8,4.8));chao(m,-22,22,0,30,'#5a5045',2.4,4,.12)
    for x in(-9.5,10.5): pillar(m,(x,0,1.2),24,1.6,'#5c5147')
    box(m,(5.6,1.0,1.5),(3.0,2.0,2.0),'x',srgb('#6a4a30'));box(m,(5.6,2.06,1.5),(3.2,.16,2.2),'x',srgb('#7d5a3a'));return static(m)
@unico
def _risco_g(seed=0):
    """um traco de giz, com falhas; 2.1 de altura, centro na origem"""
    m=M();r=np.random.default_rng(seed+3)
    for i in range(11):
        for k in range(3):
            if r.random()<.86: box(m,(.05*math.sin(i*.8+seed)+(k-1)*.085+r.uniform(-.02,.02),-1.0+.19*i,r.uniform(0,.02)),(.10,.20*r.uniform(.8,1.1),.03),'x',srgb('#f4efe2')*r.uniform(.8,1.05),rot('z',r.uniform(-14,14)))
    return static(m)
def parcial_y(q,k): c=q[0].mean(1)[:,1];i=c>1.05-2.15*k;return q[0][i],q[1][i],q[2][i]
def riscos_g(ks,e=.28): return [put(parcial_y(lum(_risco_g(i),e*(1.+1.6*max(0,k-1))),min(1,k)),(x,y,.10),R=rot('z',g),s=1.22) for i,((x,y,g),k) in enumerate(zip(RISCOS,ks)) if k>.02]
@unico
def masmorra_c():
    """corredor largo da fortaleza, comprido para o fundo (z de 14 a -70)"""
    r=don.rng;m=M()
    for k in range(17):
        z=15.-5*k
        for s in(-1,1):
            for j in range(4): box(m,(s*(8.6+.2*r.random()),2.2+4.4*j,z),(1.8,4.3,4.92),'x',srgb('#6b5a48')*r.uniform(.78,1.12))
            if k%3==1: box(m,(s*7.4,8.,z),(1.4,17,1.5),'x',srgb('#7a6751')*r.uniform(.9,1.1))
        if k%3==1: box(m,(0,16.6,z),(16.5,1.5,1.5),'x',srgb('#7a6751'))
        for i in range(5): box(m,(-6.8+3.4*i,-.2,z),(3.32,.4,4.9),'x',srgb('#6e5e4b')*r.uniform(.78,1.14))
    return static(m)
def tochas_m(t,zs=(4,-11,-26,-41)):
    L=[];F=[];m=M()
    for z in zs:
        for s in(-1,1):
            p=V(s*7.0,8.6,z);L.append(chama(p,t+z,1.1,int(abs(z))));box(m,(s*7.4,8.0,z),(.5,1.2,.5),'x',srgb('#33291f'))
            if s<0 or z>-20: F.append(luzt(p+V(-s*.9,.6,.4),t+z,1.15,int(abs(z)),9.))
    return J_(static(m),*L),F[:6]
def caneca_em(c,yaw=0): return put(tranqueira(0),V(*c)-V(0,.42,0),yaw,1.0)
def ceu_c(t,c=(0,8,0),n=70,cor='#ffd9a0'): return motes(t,n,c,(34,18,26),6,cor,.06,.5,1.6,.6)
def s_quatro(u,D,t):
    e=em_('quatro-vezes');c=[e('virou')-.10,e('amigo')-.10,e('mundo')-.10,e('eu')-.16]
    if u<c[0]:   # rindo
        k,_=kav(ri(t),(1.75,0,0),-10,t,hand=BARRIGA,pulso=PB,maos='aberta');h=abs(math.sin(t*8.8+.8));q,_=dk(pe(idle(t,bob=-.35,spine=(20+7*h,0,-3),head=(-14-6*h,10,0)),(-2.7,0,.8),18,.75),expr('feliz',ab=.42+.2*h,pal=.62,baixo=.42),(-2.7,0,.8),18,t,fala=False,hand=(('R',(-.75,4.75,1.75)),('L',(1.75,5.6,1.9))),maos={'R':'aberta','L':'solta'},pulso={'R':((.6,-.2,.2),(.2,0,-1))})
        z=u/c[0];return tela(J_(forno(),k,q,ceu_c(t)),(-.3,6.6,22.6-1.2*z),(-.3,6.3,0),41,'aurora_c',[FILL(-4,8,11,1.7,16),FILL(5,7,10,1.1,14)],t=t)
    if u<c[1]:   # fugindo da pedra
        x=u-c[0];ph=t*15;zz=-3+9*x;pk=corre(ph*.92,.9);k,_=kav(pk,(2.5,.05,zz-1.5),-3,t,hand=(('R',(-1.6,7.2,1.6)),('L',(1.6,7.4,1.5))),maos='aberta');p=corre(ph,1.);q,_=dk(p,'medo',(-2.3,.05,zz),5,t,fala=False,wind=1.3,back=.8,hand=(('R',(-1.5,7.4,1.5)),('L',(1.5,7.6,1.5))),maos='aberta');T_,F=tochas_m(t)
        pd=put(pedrona(5.6),(0,5.6,zz-14+2.0*x),R=rot('x',t*160));return tela(J_(masmorra_c(),T_,k,q,pd,poeirao((0,0,zz-9),.5+x*.4,34,int(t*5)%50,.35,2.2,'#8a7a66',1.0)),(-.2,5.0,zz+18.5),(.1,6.6,zz-2),45,'masmorra',[*F[:4],FILL(-2,7,zz+10,.75,16),FILL(4,6,zz+8,.45,12),(0,9.5,zz-4.5,2.6,1.5,.75,12)],t=t,shake=.12)
    if u<c[2]:   # brindando
        x=u-c[1];b=rampa(x,.02,.20)*(1-.25*rampa(x,.24,.5));cl=V(-.15,6.0,2.0);pk=idle(t,spine=(5,-8,0),head=(-4,-14,-4));ko=(3.1,0,-.2);p=pe(idle(t,spine=(5,8,0),head=(-6,16,3)),(-2.75,0,.6),16,.72);cd=mix((-1.55,4.9,2.5),cl-V(.52,0,0),b);ck=mix((1.75,4.9,2.5),cl+V(.52,0,0),b)
        k,_=kav(pk,ko,-24,t,hand=(('R',nk(pk,ck+V(.72,-.05,-.12),ko,-24)),),maos={'R':'segurar','L':'solta'},pulso={'R':((-.25,.0,1),(-1,0,-.1))});q,_=dk(p,'feliz',(-2.75,0,.6),16,t,fala=False,hand=(('L',no_tronco(p,cd+V(-.72,-.05,-.12),(-2.75,0,.6),16)),),maos={'L':'segurar','R':'solta'},pulso={'L':((.25,0,1),(1,0,-.1))});g=burst(cl+V(0,.6,0),x-.20,26,'#ffd98a',3,5,.09,.5)
        return tela(J_(forno(),bacia((0,0,-4.6)),fogueira(t,1.1,V(0,0,-4.6)),k,q,caneca_em(cd,180),caneca_em(ck,0),g),(.1,6.8,22.0),(.1,6.4,0),40,'forno',[luzf(t,1.2,V(0,0,-3.2)),FILL(0,8,10,1.5,15),FILL(-5,6,8,.8,12)],t=t)
    if u<c[3]:   # dormindo encostados
        x=u-c[2];k,Ik=k_sentado(t,(1.75,0,3.15),4,cai_=.75);h=Y_S;p=no_banco(t,h,(-1.95,0,3.25),-2,1.75,.8,spine=(8,0,-13),head=(12,0,-22));q,_=dk(p,'dormindo',(-1.95,0,3.25),-2,t,fala=False,wind=.05,sem=('sword','hat'),hand=(('L',(.62,3.75,2.2)),('R',(-.75,3.75,2.1))),maos='aberta',pulso={'L':((-.5,-.2,1),(0,-1,0)),'R':((.5,-.2,1),(0,-1,0))});q=J_(q,put(chapeu(),(-2.0,3.55,5.0),R=rot('y',-10)@rot('x',14)))
        return tela(J_(patio_sen(),portao_c(),arma_no_degrau((5.8,0,2.0)),k,q,zzz(Ik['topo']+V(0,.5,0),t,1.,.9)),(-.1,6.6,23.5-.5*x),(-.1,6.0,2.5),38,'sen_noite',[FILL(-4,8,12,1.15,16,(.55,.62,.85)),FILL(4,6,12,.7,12)],t=t,cen=(0,6,4))
    # a parede, e o quinto risco que nao sai
    qd=e('quatro')-.04;de=e('demorei')-.15;pa=e('fiz')-.05;ks=[1+flash(u-qd-.16*i,.45) for i in range(4)];o,yw=V(2.45,0,1.95),-60;sb=rampa(u,de,de+.55);ds=rampa(u,pa,pa+.35);tr=.05*math.sin(t*26)*ds;iv=rot('y',-yw)
    alvo=mix((1.5,4.3,2.6),(.72,6.2+tr,.42),sb);alvo=mix(alvo,(.95,5.75+tr,1.35),ds);p=pe(idle(t,spine=(2+4*sb,0,0),head=(-4+8*ds,-10*(1-ds)+52*rampa(u,pa+.12,pa+.5),0)),o,yw,.75);mr=no_tronco(p,alvo+V(.42,-.18,.42),o,yw)
    q,W=dk(p,None if u<pa else expr('triste',ab=0),tuple(o),yw,t,wind=.08,sem=('sword',),hand=(('R',mr),),maos={'R':'pinca','L':'solta'},pulso={'R':(tuple(iv@V(-.80,.18,-.60)),tuple(iv@V(-.35,-.90,.10)),1)});tp=mao(-1,W['maos']['R'])[1];Rh,bh=W['handR'];gz=Rh@((tp[3][0]+tp[4][0])/2)+bh;m=M();lathe(m,[(-.10,.075),(.42,.08)],'x',srgb('#f4efe2'),gz,align(Y_,V(-.75,.25,-.75)),seg=7)
    z=sm((u-c[3])/(D-c[3]));eye=mix((-.6,7.2,21.5),(-.2,7.2,19.6),z);return tela(J_(parede_giz(),q,static(m),*riscos_g(ks)),eye,mix((.35,6.4,1.0),(.45,6.6,1.2),z),40,'giz',[(6.5,10,9.5,2.6,1.75,.95,13),(-4,9,8,.9,.62,.40,11)],t=t,cen=(0,6,2))
# ---------------------------------------------------------------- as tres portas
CORP=[('#8fb0d8',(.50,.66,1.0)),('#ff5a3a',(1.0,.30,.16)),('#ffcf6a',(1.0,.74,.34))]   # fria, vermelha, dourada
@unico
def _porta_f():
    m=M();r=don.rng;f=M();c=srgb('#6e6a72')
    for s in(-1,1):
        for k in range(5): box(m,(s*3.15,1.05+2.1*k,0),(1.1*r.uniform(.95,1.05),2.04,1.5),'x',c*r.uniform(.82,1.12))
    for i in range(7): a=math.radians(-78+26*i);box(m,(3.15*math.sin(a),10.4+2.0*math.cos(a)*.75,0),(1.45,1.15,1.5),'x',c*r.uniform(.9,1.2),rot('z',-math.degrees(a)*.85))
    box(m,(0,-.12,0),(8.0,.24,2.6),'x',c*.8);w=srgb('#5b3d2a')
    for i in range(5): box(f,(.53+1.03*i,5.1,0),(1.0,10.0 if i in(1,2,3) else 9.6,.34),'x',w*r.uniform(.8,1.15))
    for y in(1.8,5.4,9.0):
        box(f,(2.6,y,0),(5.0,.42,.46),'x',srgb('#34313a'))
        for i in range(5): box(f,(.5+1.05*i,y,0),(.16,.16,.60),'x',srgb('#7c7884'))
    lathe(f,[(-.34,.20),(.34,.20)],'x',srgb('#b98f4a'),(4.55,5.2,0),rot('x',90),seg=8);return static(m),static(f)
def porta_f(ab=0.,i=0,o=(0,0,0),yaw=0,k=1.):
    """porta solta no escuro. ab 0..1; a folha abre para -z. A luz da cor i sai por baixo e pelo vao"""
    a,f=_porta_f();m=M();m.quad(V(-2.58,.02,1.6),V(2.58,.02,1.6),V(2.58,.02,-1.6),V(-2.58,.02,-1.6),srgb(CORP[i][0]),'x',v=0);return put(J_(a,put(f,(-2.6,.12,0),104*ab),lum(static(m),(.75+1.1*ab)*k)),o,yaw)
@unico
def casinha_c():
    m=M();w=srgb('#6a5648');box(m,(0,2.6,0),(8,5.2,6),'x',w);t_=srgb('#4a2c26')
    for s in(-1,1): box(m,(s*2.35,6.6,0),(6.2,.5,7.2),'x',t_,rot('z',-s*36))
    box(m,(2.6,8.0,-1),(1.1,3.2,1.1),'x',srgb('#5a4a42'));box(m,(-2.0,1.8,-3.1),(1.9,3.6,.2),'x',srgb('#3a261c'));m.tri(V(-4,5.1,-3),V(0,8.5,-3),V(4,5.1,-3),w,'x');m.tri(V(4,5.1,-3),V(0,8.5,-3),V(-4,5.1,-3),w,'x');lathe(m,[(-4.5,17),(-2.2,12.5),(-.6,8.2),(0,6.6)],'x',srgb('#2b2c38'),seg=14);return static(m)
def casa_longe(k,o=(-30,3.4,6.0),s=.98,yaw=-90):
    """a casinha acesa la atras (frente para -z); k: a janela, 1 acesa"""
    m=M();box(m,(1.6,2.9,-3.12),(2.0,1.9,.12),'x',mix(srgb('#1c1a22'),srgb('#ffbe5a'),min(1,k*1.2)));f=static(m);m=M();box(m,(1.6,2.9,-3.2),(.14,1.9,.1),'x',srgb('#2a1c16'));box(m,(1.6,2.9,-3.2),(2.0,.14,.1),'x',srgb('#2a1c16'));return put(J_(casinha_c(),lum(f,2.6*k+.001),static(m)),o,yaw,s)
@unico
def chao_v(): return static(ground('#2b2c38',90,34,5,.05,30))
XP=(-8.4,0,8.4)
def s_portas(u,D,t):
    """a camera esta do lado de la das portas: so se ve o rosto dele quando uma se abre"""
    e=em_('tres-portas');b1,b2=e('três')+.10,e('nenhum')-.08;ca=e('casa')+.06;ab=[0,0,0]
    if u<b1: i=0;x=u;ab[0]=rampa(x,.0,.34)*(1-rampa(x,b1-.42,b1-.06))*.92+.05
    elif u<b2: i=1;x=u-b1;d=b2-b1;ab[1]=rampa(x,.0,.30)*(1-rampa(x,d-.60,d-.02))*.80
    else: i=2;x=u-b2
    X=XP[i];o=V(X+.25,0,3.5 if i<2 else 2.75);yw=180 if i<2 else 158;ap=ab[i]
    if i<2: p=pe(idle(t,spine=(10*ap,0,0),head=(-4+4*(i==1),-8*ap,6*ap)),o,yw,.75);q,_=dk(p,('curioso','triste')[i] if ap>.3 else 'serio',tuple(o),yw,t,fala=False,hand=(('L',no_tronco(p,V(X+2.0,5.2,1.0),o,yw)),),maos={'L':'segurar','R':'solta'},wind=.1)
    else: en=rampa(x,.05,.5);p=pe(idle(t,spine=(5*en,0,0),head=(6*en+8*rampa(u,ca,ca+.5),-34*en,0)),o,yw,.75);q,_=dk(p,'triste',tuple(o),yw,t,fala=False,hand=(('R',no_tronco(p,V(X-.7,5.9,.62),o,yw)),),maos={'R':'aberta','L':'solta'},pulso={'R':((.05,1,.1),(0,-.1,1))},wind=.1)
    jn=1-rampa(u,ca,ca+.22);P_=[porta_f(ab[j],j,(XP[j],0,0)) for j in range(3)];c=CORP[i][1];fo=(2.6,1.35,2.6)[i]*(.25+ap);L=[(X,5.5,-2.2 if i<2 else -1.0,fo*c[0],fo*c[1],fo*c[2],9)]
    if i<2: z=sm(x/1.3);eye=(X+1.9-.5*z,6.6,-14.2+.9*z);at=(X+.15,6.5,2);fv=41
    else:   # de lado: a mao na ultima porta, e a casa acesa la longe
        z=sm(x/(D-b2));eye=mix((X+17.5,7.4,5.6),(X+15.6,7.2,5.4),z);at=(X,6.3,3.5);fv=42;L+=[FILL(X+6,8,7,1.5,13,(.62,.60,.72)),FILL(X+5,6,1,1.0,9,(1.,.74,.4))]
    return tela(J_(chao_v(),*P_,q,casa_longe(jn),estrelas(.25,8)),eye,at,fv,'vazio_c',[*L,(-24,6,7,2.4*jn,1.5*jn,.6*jn,14)],t=t,cen=(X,5,4),ext=22)
# ---------------------------------------------------------------- cebola
@unico
def cebola_():
    """a cebola de verdade: casca dourada com riscos, o broto seco em cima e a raiz embaixo; raio 1, centro na origem"""
    m=M();c=srgb('#c4813c');_gomos(m,[(-.86,.20),(-.74,.58),(-.42,.92),(-.05,1.02),(.34,.88),(.62,.54),(.82,.24),(1.12,.12)],'x',c,n=14)
    for i in range(5): a=1.257*i;spike(m,(0,1.05,0),(.20*math.sin(a),1.62-.1*(i%2),.20*math.cos(a)),.085,'x',srgb('#b99a5a'),4,.5)
    for i in range(9): a=.698*i;spike(m,(.08*math.sin(a),-.82,.08*math.cos(a)),(.26*math.sin(a),-1.12,.26*math.cos(a)),.035,'x',srgb('#d8c9a0'),3)
    return static(m)
def s_cebola(u,D,t):
    e=em_('cebola');a=e('todo')-.12;oh=e('olha')-.08;b=e('quase')-.10;c=e('só')-.34;r1=e('rir')-.10;r2=e('cochilar')-.08;r3=e('viver')-.08
    if u<a:   # a vitrine: ele gira inteiro
        yw=-26+26*u if u<1.55 else 14.3+(360*sm((u-1.55)/(a-1.62)));k,_=kav(idle(t,spine=(1,0,0)),(0,1.0,0),yw,t,hand=(('R',(-2.35,3.35,.8)),('L',(2.35,3.35,.8))),maos='punho');m=M();lathe(m,[(0,4.6),(.55,4.5),(.6,4.1),(1.0,4.0)],'x',srgb('#6d6058'),seg=14)
        z=sm(u/a);return tela(J_(forno(),static(m),k,bacia((-6.6,0,-6)),fogueira(t,1.5,V(-6.6,0,-6)),bacia((7.4,0,-8)),fogueira(t+3,1.5,V(7.4,0,-8)),faiscas((0,0,-3),t,46,1.4,9,14)),(1.5-1.5*z,6.0,24.6-1.6*z),(0,8.2,0),42,'forno',[FILL(-6,10,13,2.1,17),FILL(7,8,9,1.2,14),luzt(V(-6,2,-4),t,1.6,2,9),luzt(V(6,2,-5),t,1.6,5,9)],t=t)
    if u<b:   # a cebola ao lado do elmo
        x=u-a;sb=rampa(u,e('cavaleiro')-.30,e('cavaleiro')+.12);ol=rampa(u,oh,oh+.5);no=ol*max(0,math.sin((u-oh-.55)*6.2))*(u>oh+.55);o=V(-2.15,0,1.3);yw=14
        p=pe(idle(t,spine=(2,4,0),head=(-5*ol+9*no,8+26*ol,0)),o,yw,.75);ce=mix((-.2,3.4,2.3),(.10,8.35,3.35),sb);q,W=dk(p,None if u<oh+.5 else 'feliz',tuple(o),yw,t,wind=.1,hand=(('L',no_tronco(p,ce+V(-.12,-1.05,-.12),o,yw)),),maos={'L':'aberta','R':'solta'},pulso={'L':((.45,.10,1),(0,1,0))})
        c0,B=palma(W,'L',.98);k,_=kav(idle(t,spine=(0,-4,0),head=(-2,-16-8*ol,0)),(2.35,0,-.6),-6,t);z=sm((u-oh+.1)/.9);cx=put(cebola_(),c0,R=rot('y',20)@rot('z',-6),s=.92)
        return tela(J_(forno(),k,q,cx if sb>.02 or u>oh else None,faiscas((0,0,-3),t,30,1.2,9,12)),mix((.1,7.0,22.6),(.35,8.9,14.6),z),mix((.05,6.4,0),(.55,8.75,.6),z),42,'forno',[FILL(-3,9,12,2.0,16),FILL(6,8,10,1.5,14),luzt(V(-6,2,-5),t,1.5,2,9)],t=t)
    if u<c:   # quase tudo quer te matar
        x=u-b;p=pe(idle(t,bob=-.5,spine=(4,14*math.sin(t*5),0),head=(-2,38*math.sin(t*4.2),0)),(0,0,0),0,.85);q,_=dk(p,expr('medo',ab=0) if u<b+.0 else 'medo',(0,0,0),0,t,wind=.5,hand=(('L',(1.25,5.9,1.5)),('R',(-1.25,5.9,1.5))),maos='aberta');T_,F=tochas_m(t)
        ax=[put(machado_p(10.),(0,17.0,zz),R=rot('z',62*math.sin(t*3.3+f_))) for zz,f_ in((3.6,.4),(-4.2,2.3),(-10.5,.9),(-17.,3.4))];es=[put(espinhos(4,2),(sx*5.0,-3.3+3.3*rampa((t*1.4+sx*.25)%1.,.0,.16)*(1-rampa((t*1.4+sx*.25)%1.,.55,.95)),zz)) for sx,zz in((-1,1.6),(1,-.4),(-1,-7),(1,-8.5))]
        m=M()
        for i in range(7): X=-6+2.0*i;[box(m,(X+d_,5.2+1.6*(i%3),-27),(.42,.22,.1),'x',srgb('#ff4a26')) for d_ in(-.45,.45)]
        return tela(J_(masmorra_c(),T_,q,*ax,*es,lum(static(m),2.6)),(.6*math.sin(x*2),5.2,18.6-1.0*x),(0,6.6,0),44,'masmorra',[*F[:4],FILL(-3,7,9,1.0,14),FILL(4,6,8,.6,12)],t=t,shake=.05)
    if u<r2:   # ele so queria rir
        k,_=kav(ri(t,rampa(u,r1-.25,r1)),(1.55,0,0),-9,t,hand=BARRIGA,pulso=PB,maos='aberta');o=(-2.75,0,1.0);h=abs(math.sin(t*8.8+.8))*rampa(u,r1,r1+.2);p=pe(idle(t,spine=(3+6*h,4,0),head=(-8*h,24,0)),o,14,.75);q,_=dk(p,None if u<r1 else 'feliz',o,14,t,wind=.1);z=sm((u-c)/(r2-c))
        return tela(J_(forno(),bacia((0,0,-5)),fogueira(t,1.2,V(0,0,-5)),k,q),(-.2,6.8,23.0-1.4*z),(-.25,6.4,0),40,'forno',[luzf(t,1.3,V(0,0,-3.4)),FILL(-2,8,11,1.7,16),FILL(6,6,9,1.0,12)],t=t)
    if u<r3:   # cochilar
        k,Ik=k_sentado(t,(1.35,0,0),-6,cai_=.8);m=M();lathe(m,[(-4.6,1.22),(4.6,1.22)],'x',srgb('#5a3c28'),(0,1.22,-.2),rot('z',90),seg=10);o=(-3.05,0,.4);p=no_banco(t,Y_S,o,16,head=(2,30,-4));q,_=dk(p,None,o,16,t,wind=.05,sem=('sword',))
        return tela(J_(forno(),static(m),k,q,zzz(Ik['topo']+V(-.6,.6,.3),t,1.,.95),fogueira(t,1.0,V(-6.4,0,-5))),(-.4,6.0,21.4),(-.5,5.7,0),40,'sen_noite',[luzf(t,1.3,V(-6,0,-4)),FILL(-2,8,11,1.7,16),FILL(6,6,9,1.0,12)],t=t)
    # viver uma aventura
    x=u-r3;up=rampa(x,.05,.45);m=M()
    for i,(w,h,X,Z) in enumerate(((4.2,1.6,1.4,-.4),(3.0,.8,-2.6,1.6),(6.5,.5,0,-1.5))): lathe(m,[(-.4,w),(h-.25,w*.82),(h,w*.62)],'x',srgb('#6a5548')*(1+.08*i),(X,0,Z),rot('y',31*i),seg=7)
    pk=idle(t,spine=(-6*up,8,0),head=(-14*up,-6,0));k,Ik=kav(pk,(1.5,1.55,-.4),-10,t,hand=(('R',mix((-1.6,3.6,1.2),(-1.75,8.1,.5),up)),('L',(1.75,4.1,.6))),maos='punho',espada='mao',eixo=(-.10,1,.10),mao_='R')
    o=(-2.7,.75,1.6);p=idle(t,spine=(-3*up,6,0),head=(-10*up,16,0));q,_=dk(p,'feliz',o,14,t,fala=False,wind=.9,sword=(tuple(mix((-.9,5.2,1.5),(-1.75,7.75,.55),up)),(-.20,1,.06)),hand=(('L',(1.55,4.0,1.0)),),maos={'L':'punho','R':'punho'})
    return tela(J_(forno(),static(m),k,q,sol_branco((-10,20,-150),26,1.6,'#ffcf8a'),ceu_c(t,n=90)),(-.6,3.4,25.4-.9*sm(x/1.4)),(-.3,8.6,0),44,'aurora_c',[FILL(-4,7,13,2.0,18),FILL(6,8,11,1.2,15)],t=t)
# ---------------------------------------------------------------- espera
def teia_c(k,A):
    """a teia que cresce do elmo ate o portao e o degrau: A e o ponto do elmo (mundo); k 0..1"""
    if k<=.02: return None
    A=V(*A);F=[V(A[0]+1.6,13.6,-.75),V(A[0]+3.8,11.4,-.75),V(A[0]+4.4,7.6,-.75),V(A[0]+3.9,Y_S,.9),V(A[0]+2.7,Y_S,3.4)];m=M();c=srgb('#e9e6dc');li=lambda a,b,w=.030:box(m,(a+b)/2,(w,np.linalg.norm(b-a),w),'x',c,align(Y_,b-a)) if np.linalg.norm(b-a)>.02 else None
    for i,f in enumerate(F): li(A,A+(f-A)*min(1,max(0,k*2.2-.22*i)),.036)
    for j in range(7):
        q=min(1,max(0,(k-.34-.07*j)/.16));h=.16+.12*j
        for i in range(len(F)-1):
            a,b=A+(F[i]-A)*h,A+(F[i+1]-A)*(h-.02);md=(a+b)/2+(A-(a+b)/2)*.12;w=min(1,max(0,q*4-i))
            if w>0: li(a,a+(md-a)*min(1,w*2));w>.5 and li(md,md+(b-md)*(w*2-1))
    return lum(static(m),.10)
def ceu_dia_c(a):
    """o tempo passando: a em voltas; 0 = fim de tarde, .5 = noite"""
    k=.5-.5*math.cos(6.283*a);d=dict(clima('sen','sen_noite',k));f=(a*2+.5)%1.;d['sun']=(mix(-.95,.95,f),.62,.60);return d
def fio(a,b,w=.10,c='#7a5a34'): a,b=V(*a),V(*b);m=M();lathe(m,[(0,w),(np.linalg.norm(b-a),w)],'x',srgb(c),a,align(Y_,b-a),seg=6);return static(m)
def s_espera(u,D,t):
    e=em_('espera');c1=e('senta')-.33;c2=e('fui')-.32;c3=e('jeito')-.02;pt=e('primeiro')-.10
    if u<c1:   # empurrando o portao que nao abre
        f=math.sin(t*4.6);es=1-rampa(u,pt,pt+.3);o=V(.25,Y_S,1.05+.10*f*es);p={'bob':-.55*es,'spine':(26*es+3*f*es,0,0),'head':(-6*es-16*(1-es),0,0),'armL':(-60,0,0),'armR':(-60,0,0),'foreL':(-20,0,0),'foreR':(-20,0,0)};esc=.35*((t*1.3)%1.)*es;_pisa(p,'L',(.75,0,.15));_pisa(p,'R',(-.75,0,-1.75*es-esc))
        hd=[(n,nk(p,(o[0]-s_*1.75,Y_S+6.6+.8*(1-es)*(n=='R')*max(0,math.sin(t*13)),-.70),o,180)) for n,s_ in(('L',1),('R',-1))];k,_=kav(p,o,180,t,hand=hd,maos='aberta',pulso={n:((0,1,.1),(0,-.05,1)) for n in 'LR'})
        z=sm((u-pt+.1)/1.2);po=poeirao((0,14.0,-.6),(u%1.36)-.1,16,int(u/1.36)+4,.16,1.1,'#a8987a',.7) if es>.5 else None
        return tela(J_(patio_sen(),portao_c(0,.05*math.sin(t*31)*max(0,f)*es),k,po,motes(t,40,(0,9,8),(22,16,16),4,'#e8d8b0',.05,.35,.8,.6)),mix((6.6,8.2,20.6),(3.4,4.4,30.5),z),mix((.3,8.0,-.4),(0,9.2,-.6),z),42,'sen',[FILL(6,10,12,1.0,17),FILL(-6,9,11,.5,14)],t=t,cen=(0,8,2),ext=24)
    g=c1
    if u<c2:   # senta, pensa, e o tempo passa
        sn=rampa(u,g,g+.55);pn_=rampa(u,e('pensa')-.15,e('pensa')+.3)*(1-rampa(u,e('dorme')-.5,e('dorme')));dr=rampa(u,e('dorme')-.35,e('dorme')+.15);o=V(-.35,0,3.15);T0=e('pensa')+.1;a=2.5*sm(max(0,(u-T0)/(c2-T0-.15)));a=a if a<2.5 else 2.5
        ps=senta(t,2.0,cai_=dr*.9);ps['head']=(ps['head'][0]+5*pn_,10*pn_*math.sin(t*1.4),-7*pn_);p=pm(idle(t,bob=0.),ps,sn) if sn<1 else ps;h0=dict(descansa_maos(p)) if sn>.98 else {'L':(1.7,3.6+.4*sn,1.2+.5*sn),'R':(-1.7,3.6+.4*sn,1.2+.5*sn)};hd=(('L',h0['L']),('R',mix(h0['R'],(-.52,6.35,1.95),pn_)))
        ko=o+V(0,0,2.0*(1-sn));k,Ik=kav(p,ko,3,t,hand=hd,maos={'R':'pinca' if pn_>.5 else 'solta','L':'solta'},pulso=PJ if pn_<.5 and sn>.98 else {'L':PJ['L']} if sn>.98 else None,escudo=None,espada=None);tk=rampa(u,T0+.3,c2-.2);A=Ik['cab']+V(1.35,.55,-.1);z=sm((u-g)/(c2-g))
        return tela(J_(patio_sen(),portao_c(),arma_no_degrau((-6.0,0,2.0)),k,teia_c(tk,A),zzz(Ik['topo']+V(-1.2,.7,.4),t,dr,1.)),mix((-.3,5.8,24.6),(.5,6.6,21.6),z),mix((-.1,5.9,2.5),(.35,6.3,2.5),z),40,ceu_dia_c(a),[FILL(-4,8,14,1.1,17),FILL(5,7,13,.8,14)],t=t,cen=(0,6,4),ext=24)
    if u<c3:   # os dois sinos
        x=u-c2;w=26*math.sin(x*7.2);S=V(.8,17.6,-3.5);m=M();r=np.random.default_rng(4)
        for sx in(-1,1):
            for i in range(8): box(m,(sx*7.4,1.2+2.6*i,-3.5),(2.6,2.5,2.8),'x',srgb('#86755c')*r.uniform(.85,1.1))
        box(m,(0,20.4,-3.5),(20,1.8,3.2),'x',srgb('#86755c'))
        for i in range(8): box(m,(-9+2.6*i,-.3,-1),(2.5,.6,9),'x',srgb('#7a6a52')*r.uniform(.85,1.12))
        Rw=rot('z',w);bc=S+Rw@V(-3.3,-1.0,0);o=V(-3.6+.3*math.sin(x*7.2),2.4-1.5*math.sin(x*7.2),-1.0);p={'bob':0,'spine':(-6,0,w*.3),'head':(-26,14,0),'armL':(-150,0,0),'armR':(-150,0,0),'thighL':(-24+14*math.sin(t*9),0,0),'thighR':(-8-14*math.sin(t*9),0,0),'shinL':(38,0,0),'shinR':(52,0,0)};gp=o+V(1.15,8.6,1.35);q,_=dk(p,expr('determinado',ab=.3),tuple(o),24,t,fala=False,wind=.9,hand=(('L',no_tronco(p,gp+V(0,.3,0),o,24)),('R',no_tronco(p,gp-V(0,.35,0),o,24))),maos='punho')
        return tela(J_(static(m),put(sino_c(),S,R=Rw),fio(bc,gp-V(0,.5,0)),fio(gp-V(0,.5,0),gp-V(.5,6.4,-.2)),q,sol_branco((16,24,-150),20,1.4,'#ffdfa8')),(-1.4,6.6,24.4),(-.9,9.3,-2),46,'aurora_c',[FILL(-6,9,11,2.2,17),FILL(6,10,9,1.5,15)],t=t,shake=.10*max(0,math.cos(x*7.2)))
    # o portao sobe
    x=u-c3;ab=sm(max(0,x-.10)/1.25);ac=rampa(x,.45,.62);kp=senta(t,2.0,cai_=.9*(1-ac));kp['spine']=(kp['spine'][0]-4*ac,0,0);kp['head']=(kp['head'][0],(-42*math.sin(max(0,x-.6)*5.2)*math.exp(-.35*max(0,x-.6)))*ac,0);sus=ac*(1-rampa(x,1.5,1.9));hd=dict(descansa_maos(kp));hd=(('L',mix(hd['L'],(2.5,6.0,1.6),sus)),('R',mix(hd['R'],(-2.5,6.0,1.6),sus)))
    k,Ik=kav(kp,(2.0,0,3.15),-4,t,hand=hd,maos='aberta' if sus>.3 else 'solta',pulso=PJ if sus<.05 else None,escudo=None,espada=None);f=rampa(x,.50,1.42);o=mix((-3.0,Y_S,-13.),(-2.75,Y_S,1.5),f);an=f<.99;p=corre(t*13,.75) if an else pe(idle(t,spine=(4,0,0),head=(-2,10,0)),o,6,.75);ac2=math.sin(t*11)
    q,_=dk(p,'feliz',tuple(o),6,t,fala=False,wind=.6,hand=(('R',(-1.75+.45*ac2,8.0,.9)),),maos={'R':'aberta','L':'solta'},pulso={'R':((-.1+.25*ac2,1,.1),(0,-.1,1))})
    return tela(J_(patio_sen(),portao_c(ab,.05*math.sin(t*40)*(ab<1)),arma_no_degrau((6.2,0,2.0)),k,q,teia_c(.95,Ik['cab']+V(1.35,.55,-.1)) if ac<.5 else None,poeirao((0,Y_S,-.6),x-.12,30,5,.34,1.7,'#a8987a',.6)),mix((.4,6.6,27.0),(-.2,6.9,25.2),sm(x/2)),(-.2,6.6,1.5),42,'sen',[FILL(-5,9,15,1.2,18),FILL(5,7,13,.6,14),(-1.5,9,-5,1.9,1.35,.75,13)],t=t,cen=(0,7,2),ext=25)
@unico
def sino_c():
    """sino de igreja; pendura na origem"""
    m=M();c=srgb('#b98a3e');lathe(m,[(-6.2,3.5),(-5.8,3.3),(-4.4,2.5),(-2.4,2.05),(-1.2,1.75),(-.6,.8),(-.3,.4)],'x',c,seg=14,cap=(0,1),cols=[c*1.15,c,c*.92,c,c*.95,c*1.05]);lathe(m,[(-6.2,3.3),(-2.0,1.8)],'x',c*.28,seg=14,cap=(0,0));lathe(m,[(-7.0,.62),(-6.4,.75),(-5.8,.3),(-1.5,.14)],'x',srgb('#4a3a2a'),seg=8);box(m,(0,-.15,0),(.6,.9,.6),'x',srgb('#4a3a2a'));box(m,(-1.6,-.55,0),(3.6,.34,.4),'x',srgb('#6b4a30'),rot('z',12));return static(m)
# ---------------------------------------------------------------- pedras
INC=.26   # inclinacao da rampa
@unico
def rampa_sen():
    """a rampa das pedras: desce do fundo ate z=2, com paredes dos lados e um recuo na direita"""
    r=don.rng;m=M();Rx=rot('x',math.degrees(math.atan(INC)))
    for k in range(15):
        z=-.5-4.6*k;y=(2-z)*INC
        for i in range(5): box(m,(-7.2+3.6*i,y-.32,z),(3.5,.6,4.62),'x',srgb('#7c6a52')*r.uniform(.78,1.14),Rx)
        for s in(-1,1):
            for j in range(5): box(m,(s*(9.9+.2*r.random()),y+1.4+3.4*j,z),(1.9,3.3,4.5),'x',srgb('#86745a')*r.uniform(.78,1.1))
    chao(m,-12,12,2,30,'#75654f',2.6,6,.14)
    for k in range(6):
        for j in range(6): box(m,(9.9,1.6+3.4*j,4.4+4.6*k),(1.9,3.3,4.5),'x',srgb('#86745a')*r.uniform(.78,1.1));(k>1 or j>2) and box(m,(-9.9,1.6+3.4*j,4.4+4.6*k),(1.9,3.3,4.5),'x',srgb('#7d6b52')*r.uniform(.78,1.1))
    for i in range(20): x,z=r.uniform(-8,8),r.uniform(3,14);w=r.uniform(.3,.9);lathe(m,[(0,w),(.06,w*.6)],'x',srgb('#566330')*r.uniform(.75,1.2),(x,.04,z),rot('y',r.uniform(0,360)),seg=6,sz=.7)
    for z in(-26,-49): box(m,(0,(2-z)*INC+15,z),(21,2.4,2.4),'x',srgb('#8d7a5e'))
    return static(m)
def rola(z,x=0.,r=3.3,seed=3,x1=None): return put(pedrona(r,seed),(x,r+max(0.,(2-z)*INC),z),R=rot('x',math.degrees(z/r))@rot('y',40*seed))
@unico
def cunha_():
    """a cunha de pedra que sobe do chao e joga a pedra para o lado"""
    m=M();r=don.rng
    for i in range(5):
        for j in range(3): box(m,(-3.4+1.75*i,.8+1.55*j,0),(1.7,1.5,1.5),'x',srgb('#9a8a72')*r.uniform(.82,1.15))
    for i in range(6): spike(m,(-3.6+1.45*i,4.5,0),(-3.6+1.45*i,5.5,0),.42,'x',srgb('#6d7077'),4,.6)
    return static(m)
def alavanca_c(P,a):
    """alavanca de madeira e ferro; devolve a malha e o ponto do punho"""
    m=M();box(m,(0,.35,0),(2.2,.7,1.8),'x',srgb('#6d6058'));box(m,(-.55,.95,0),(.35,1.0,.9),'x',srgb('#3d3a40'));box(m,(.55,.95,0),(.35,1.0,.9),'x',srgb('#3d3a40'));b=M();lathe(b,[(0,.24),(3.9,.17)],'x',srgb('#6b4527'),seg=7);lathe(b,[(3.6,.22),(3.8,.24),(5.2,.20),(5.35,.28),(5.6,.10)],'x',srgb('#8a8d96'),seg=7);R=rot('z',a);c=V(*P)+V(0,.95,0);return J_(put(static(m),P),put(static(b),c,R=R)),c+R@V(0,4.5,0)
def s_pedras(u,D,t):
    e=em_('pedras');c=e('eu')-.12;T_=[FILL(5,9,16,1.1,17),FILL(-5,10,2,1.4,15),FILL(1,16,-14,1.7,16)]
    if u<c:
        g=e('gigantes');pz=lambda h: 5+ (u-h)*(26+7*(u-h))   # passa por ele em u=h
        H=(2.05,3.30);f=rampa(u,1.12,1.52);o=mix((-.1,0,5.2),(4.35,0,5.2),f)+V(0,2.4*math.sin(math.pi*f),0);prox=min((abs(u-h),h) for h in H)[1];zz=pz(prox);yk=mix(180,-90,f) if f<1 else -58
        if f<=0: p=idle(t*2.5,bob=-.2,spine=(-4,0,0),head=(-10,0,0));hd=(('L',(1.9,5.0,1.2)),('R',(-1.9,5.0,1.2)));mn='aberta'
        elif f<1: p={'bob':0,'spine':(16,0,0),'head':(-6,0,0),'thighL':(-50,0,8),'thighR':(18,0,-8),'shinL':(40,0,0),'shinR':(50,0,0)};hd=(('L',(1.8,7.6,1.4)),('R',(-1.8,7.6,1.4)));mn='aberta'
        else:
            q_=math.atan2(-3.2-o[0],zz-o[2]);h_=(math.degrees(q_)-yk+180)%360-180;p=idle(t,bob=-.15,spine=(-9,0,0),head=(-4,float(np.clip(h_,-62,62)),0));hd=(('L',(2.35,4.5,-.1)),('R',(-2.35,4.5,-.1)));mn='aberta'
        k,_=kav(p,tuple(o),yk,t,hand=hd,maos=mn,espada=None,escudo=None);B=[rola(pz(h),-3.2,3.3,3+i) for i,h in enumerate(H) if -62<pz(h)<34];pr=max(0,1-min(abs(u-h) for h in H)/.35)
        po=[poeirao((-3.2,(max(0,2-pz(h))*INC),pz(h)-3.6),.45,16,int(t*9)%40+i,.20,1.6,'#a8987a',1.0) for i,h in enumerate(H) if -40<pz(h)<20]
        return tela(J_(rampa_sen(),k,*B,*po,motes(t,30,(0,8,4),(18,14,20),4,'#e8d8b0',.05,.35,.8,.6)),mix((2.6,5.6,27.6),(2.0,5.8,26.0),u/c),(.9,6.5,2.5),45,'sen',T_,t=t,cen=(0,7,2),ext=28,shake=.05+.22*pr)
    # a alavanca, a cunha, e a pedra que muda de lado
    x=u-c;pu=rampa(x,.10,.42);a=mix(-24,16,pu);LP=(-.15,0,11.4);al,ph_=alavanca_c(LP,a);o=(-3.05,0,11.2);yw=72;p=pe(stance(.6,bob=-.35-.25*pu,spine=(16-16*pu,0,0),head=(-4+6*pu,-30*rampa(x,1.05,1.35),0)),o,yw,.75,-.2,.9);iv=rot('y',-yw);q,_=dk(p,'determinado' if x<1.05 else 'confiante',o,yw,t,fala=True,wind=.35,sem=(),hand=(('L',no_tronco(p,ph_+V(-.1,.30,.12),o,yw)),('R',no_tronco(p,ph_+V(-.1,-.42,.12),o,yw))),maos='punho')
    up=rampa(x,.32,.52);h=.74;zp=1.5+(x-h)*30 if x<h else 1.5;d=max(0,x-h);bx=1.4-15*d;bz=0.8+5.5*d;by=3.3+(max(0,(2-zp)*INC) if x<h else .9*abs(math.sin(d*5))*max(0,1-d));pd=put(pedrona(3.3,4),(1.4 if x<h else bx,by,zp if x<h else bz),R=rot('x',math.degrees(zp/3.3)) if x<h else rot('z',math.degrees(d*15/3.3)))
    kw=rampa(x,h+.15,h+.45);wv=math.sin(t*10);pk=idle(t,bob=.35*abs(math.sin(t*7))*kw,spine=(2,0,0),head=(-6*kw,-18,0));k,_=kav(pk,(4.9,0,3.0),-24,t,hand=(('L',mix((2.2,4.4,.4),(2.3,8.0+.4*wv,.4),kw)),('R',mix((-2.2,4.4,.4),(-2.3,8.0-.4*wv,.4),kw))),maos='aberta',espada=None,escudo=None)
    cu=put(cunha_(),(-.2,-5.6+5.6*up,-3.0+4.2),R=rot('y',24));return tela(J_(rampa_sen(),al,q,k,cu,pd if bx>-13 else None,poeirao((1.2,1.5,2.5),x-h,34,8,.24,1.1,'#a8987a',.65) if x>h else None,burst(V(1.0,3.4,3.2),x-h,40,'#ffd07a',3,9,.12,.5) if x>h else None),mix((-4.2,6.3,31.0),(-3.6,6.4,29.6),sm(x/2)),(.55,6.5,3.6),43,'sen',[*T_,FILL(-2,8,18,.9,10)],t=t,cen=(0,7,4),ext=26,shake=.30*flash(x-h,.4)+.05*(x<h))
# ---------------------------------------------------------------- plano
@unico
def _prata():
    """a armadura dos cavaleiros de prata: o corpo do cavaleiro do povo.py, prateado, com duas asas no elmo no lugar das pontas douradas"""
    T,C,E,Jn=_cavaleiro();c=T.mean(1);k=~((Jn=='head')&(c[:,1]>9.02)&(np.hypot(c[:,0],c[:,2])>1.12));T,C,E,Jn=T[k],C[k],E[k],Jn[k];L=C.mean(1,keepdims=True);qt=(C[:,:1]>1.35*C[:,2:]);C=np.where(L<.006,C,np.clip(L**.62*np.where(qt,1.35,1.15)*V(.92,.97,1.08)*1.15,0,.80));m=M();cc=srgb('#cfd6e2')
    for s in(-1,1):
        P=[V(s*1.15,8.35,-.05),V(s*1.75,9.05,-.25),V(s*2.05,10.0,-.5),V(s*1.75,11.2,-.8)];w=[.42,.50,.36,.03]
        for i in range(3): d=P[i+1]-P[i];lathe(m,[(-.04,w[i]),(np.linalg.norm(d),w[i+1])],'head',cc*(1-.06*i),P[i],align(Y_,d),seg=6,sz=.42)
        for i in range(3): q=mix(P[1],P[3],.15+.27*i);spike(m,q,q+V(s*.62,.10,-.25),.20,'head',cc*.9,4,.4)
    a,b,d=static(m);return np.concatenate([T,a]),np.concatenate([C,b]),np.concatenate([E,d]),np.concatenate([Jn,np.array(m.j)])
def prata(pose,o=(0,0,0),yaw=0,t=0,s=1.22,**k):
    k.setdefault('espada',('R',(-.1,1,.25)));k.setdefault('lamina',('#aeb7c6','#e2e8f2'));return cavaleiro(pose,'bravo',o,yaw,t,s,corpo=_prata,vento=None,olhos=0,comp=.92,**k)
@unico
def salao_anor(porta=True):
    """salao claro de Anor Londo: piso polido, colunas altas, o janelao dourado no fundo. porta: a parede com o vao, em z=2"""
    r=don.rng;m=M();c='#b8a684';chao(m,-26,26,-34,30,'#a8977a',3.2,6,.10)
    for s in(-1,1):
        for z in(-6,-15,-24): x=s*9.4;lathe(m,[(0,1.9),(.5,1.9),(.6,1.45),(1.4,1.30),(17,1.15),(17.8,1.7),(18.6,2.1)],'x',srgb('#cdbd9c'),(x,0,z),seg=10);[lathe(m,[(1.4,.16),(17,.14)],'x',srgb('#b3a17f'),(x+1.28*math.sin(a),0,z+1.28*math.cos(a)),seg=4) for a in np.linspace(0,6.283,9)[:-1]]
        for k in range(9): box(m,(s*14.6,10,2-4*k),(1.6,22,3.9),'x',srgb('#a39172')*r.uniform(.88,1.08))
    blocos(m,-16,16,0,26,-34,c,3,(-6.5,6.5,3.0,20),(2.4,3.2),(3.4,5.6));l=M()
    for i in range(6):
        for j in range(8): box(l,(-5.4+2.16*i,4.05+2.12*j,-34.3),(2.0,1.98,.2),'x',srgb('#ffe2a0')*(1.1 if (i+j)%2 else .9))
    for i in range(7): box(m,(-6.5+2.166*i,11.5,-34),(.22,17,.4),'x',srgb('#8a7446'))
    for j in range(9): box(m,(0,3.0+2.12*j,-34),(13,.22,.4),'x',srgb('#8a7446'))
    if porta:
        blocos(m,-16,16,0,24,2,c,7,(-4.3,4.3,0,15.2),(2.2,3.0),(3.0,4.8))
        for s in(-1,1): [box(m,(s*4.9,1.3+2.6*k,2.5),(1.7,2.5,2.2),'x',srgb('#d0c09e')*r.uniform(.92,1.06)) for k in range(6)]
        for i in range(5): box(m,(-4.4+2.2*i,16.2,2.5),(2.1,2.0,2.2),'x',srgb('#d0c09e')*r.uniform(.92,1.06))
    return J_(static(m),lum(static(l),1.5))
def s_plano(u,D,t):
    e=em_('plano');c1=e('ele')-.10;c2=e('plano')-.06;c3=e('terminou')-.10;ev=e('eu')-.12;LA=[FILL(-6,9,14,1.5,18,(.80,.74,.62)),FILL(6,8,13,1.0,16,(.80,.74,.62)),(0,12,-26,2.6,2.0,1.1,24)]
    if u<c1:   # os tres
        z=sm(u/c1);L=[];ar=rampa(u,e('prata')-.2,e('prata')+.1)
        for i,(x,zz,yw) in enumerate(((0,1.2,0),(-4.3,-2.4,9),(4.3,-2.4,-9))): p=stance(.8,spine=(3,0,0),head=(4,0,0));L.append(prata(p,(x,0,zz),yw,t+i,hand=(('R',mix((-1.5,4.2,1.5),(-1.7,5.9,1.6),ar)),('L',(1.5,4.0,1.2))),espada=('R',tuple(mix((-.15,1,.35),(.45,1,.55),ar))))[0])
        return tela(J_(salao_anor(False),*L,motes(t,50,(0,8,2),(20,16,20),4,'#ffe9b8',.05,.3,1.2,.5)),mix((0,3.4,25.0),(0,3.8,21.6),z),(0,8.0,0),44,'anor',LA,t=t,cen=(0,7,0),ext=26)
    # na porta, com o papel. ko: ele do lado de ca da parede; os tres la dentro
    ko,ky=V(2.15,0,6.6),-14;ab=rampa(u,e('bolando')-.35,e('bolando')+.25);R0=rot('y',ky)
    if c2<=u<c3:   # por cima do ombro: o desenho
        x=u-c2;z=sm(x/(c3-c2));lj=salao_anor(False)
        pp=put(papel_plano(.5),(0,7.0,2.35),R=rot('x',-12),s=1.25)
        k,_=kav(idle(t,spine=(8,0,0),head=(16,0,0)),(0,0,-.4),0,t,hand=(('L',(1.55,5.45,2.05)),('R',(-1.55,5.45,2.05))),maos='pinca',pulso={'L':((-.35,.5,.6),(-.7,-.3,-.4)),'R':((.35,.5,.6),(.7,-.3,-.4))},s=1.22)
        return tela(J_(lj,k,pp),mix((.3,7.9,12.4),(.1,7.6,10.8),z),(0,7.3,1.6),36,'anor',[FILL(-3,10,9,.95,14,(.8,.74,.62)),*LA[2:]],t=t,cen=(0,7,0),ext=20)
    x=u-ev;T3=[ev+.10,ev+.44,ev+.78];pf=rampa(u,D-.95,D-.35);chega=rampa(u,ev+1.05,ev+1.75);id_=rampa(u,c3+.30,c3+.55)*(1-rampa(u,ev+.55,ev+.9));vj=rampa(u,ev+.35,ev+.7);L=[]
    for i,(X,Z,yw) in enumerate(((-2.7,-12,12),(2.4,-15,-8),(-.4,-18,0))):
        f=max(0,min(1,(u-T3[i])/.42))**1.6 if u>T3[i] else 0;p=stance(.6,spine=(3,0,0)) if f<=0 else pm(stance(.6),fallpose(1.),f);L.append(prata(p,(X,.55*f,Z),yw+(35*(i-1) if f else 0)*f,t+i,espada=('R',(-.15,1,.3)) if f<=0 else ('R',(-.6,.5,.2)))[0])
    vb=1-pf;hl=(1.35,5.3,2.25);pk=idle(t,spine=(5,0,0),head=(14*(1-vj)-4*id_,-6*(1-vj)-44*vj*(1-pf)-20*pf*vj,0));hr=mix((-1.05,5.3,2.35),(-1.95,8.2,.9),id_);k,Ik=kav(pk,tuple(ko),ky,t,hand=(('L',hl),('R',hr)),maos={'L':'pinca','R':'apontar' if id_>.4 else 'pinca'},pulso={'L':((-.2,.6,.6),(-.8,0,-.3)),'R':((-.1,1,.1),(.3,0,1)) if id_>.4 else ((.2,.6,.6),(.8,0,-.3))},escudo=None)
    pm_=Ik['sp'](V(.15+.35*id_,5.75-.25*vj*(1-pf),2.75));pp=put(papel_plano(.5*ab*(1-.92*pf)),pm_,R=R0@rot('y',180)@rot('x',-22-18*vj*(1-pf)),s=.92);DO=None
    if chega>0:
        o=mix((-8.6,0,-7.5),(-2.75,0,5.2),chega);yw=mix(24,10,chega);p=walk(t*8.5,1.) if chega<1 else pe(idle(t,spine=(0,0,-2),head=(-2,14,0)),o,yw,.75);p['spine']=(0,0,-2);DO,_=dk(p,'confiante',tuple(o),yw,t,fala=True,wind=.2,sword=((-1.05,5.7,1.0),(-.30,.55,-.80)))
    fl=sum(flash(u-q,.22) for q in T3);bt=[burst(V(X,7,Z+1),u-T3[i],26,'#fff0c0',3+i,10,.16,.45) for i,(X,Z) in enumerate(((-2.7,-12),(2.4,-15),(-.4,-18))) if 0<u-T3[i]<.5]
    z=sm((u-c1)/2) if u<c2 else 1.;eye=mix((-1.9,7.2,27.0),(-.9,7.2,25.6),z);return tela(J_(salao_anor(),*L,k,pp,DO,*bt,motes(t,40,(0,8,2),(20,16,20),4,'#ffe9b8',.05,.3,1.2,.5)),eye,(-.1,6.7,4),40,'anor',[*LA,(0,9,-8,2.2*fl,1.9*fl,1.4*fl,18)],t=t,cen=(0,7,2),ext=26,shake=.10*min(1,fl))
# ---------------------------------------------------------------- fogueira
def fuma(o,t,n=18,c='#8d8a94',s=.16,k=1.): return motes(t,int(n*k),(o[0],o[1]+3.2,o[2]),(1.6,6.4,1.6),5,c,s,1.5,.10,.5) if n*k>=1 else None
def tora(x0,x1,z=0.,r=1.0,y=None):
    m=M();y=r if y is None else y;lathe(m,[(x0,r*.96),(x0+.25,r),(x1-.25,r*.98),(x1,r*.9)],'x',srgb('#5d3f2a'),(0,y,z),rot('z',-90),seg=9,cols=[srgb('#8a6a48'),srgb('#5d3f2a'),srgb('#543826'),srgb('#8a6a48')][:3]);return static(m)
@unico
def anel_o():
    m=M();c=srgb('#ffcf5a')
    for i in range(14): a,b=2*math.pi*i/14,2*math.pi*(i+1)/14;p,q=V(math.cos(a),math.sin(a),0)*.40,V(math.cos(b),math.sin(b),0)*.40;box(m,(p+q)/2,(.17,np.linalg.norm(q-p)+.04,.24),'x',c,align(Y_,q-p))
    lathe(m,[(-.02,.10),(.12,.19),(.26,.02)],'x',srgb('#ff7a3a'),(0,.44,0),seg=6);return static(m)
@unico
def rolo_o():
    """pergaminho enrolado do milagre, deitado em x"""
    m=M();c=srgb('#efe0b0');lathe(m,[(-.80,.21),(.80,.21)],'x',c,(0,0,0),rot('z',-90),seg=9)
    for s in(-1,1): lathe(m,[(-.16,.10),(-.12,.17),(0,.17),(.03,.08)],'x',srgb('#c9973a'),(s*.92,0,0),rot('z',-90),seg=8)
    box(m,(0,0,0),(.24,.47,.47),'x',srgb('#c23a26'));return static(m)
@unico
def musgo_o():
    """o musgo roxo que cura veneno"""
    m=M();r=np.random.default_rng(5)
    for i in range(16): a,b=r.uniform(0,6.28),r.uniform(-.3,1.2);p=V(math.cos(a)*math.cos(b)*.42,math.sin(b)*.36,math.sin(a)*math.cos(b)*.42);lathe(m,[(-.20,.05),(-.05,.24),(.16,.18),(.26,.02)],'x',srgb('#7b4aa6')*r.uniform(.75,1.35),p,align(Y_,p+V(0,.2,0)),seg=6)
    return static(m)
@unico
def pantano_c():
    """brejo de Blighttown: margens de lama, troncos mortos e cogumelos; a agua verde vai a parte"""
    r=don.rng;m=M();lama=srgb('#4a3d2a')
    for x,z,q,h in((-3.4,1.9,3.6,.62),(-12,-6,6,.9),(11,-9,6.5,1.0),(9.5,6,3.4,.5),(-10,9,4.5,.6),(1,-19,8,1.1)): lathe(m,[(-1.4,q*1.25),(-.1,q*1.05),(h*.8,q*.82),(h,q*.55)],'x',lama*r.uniform(.85,1.15),(x,0,z),rot('y',r.uniform(0,360)),seg=11,sz=.82)
    for x,z,h,d in((-11,-8,17,3),(9.5,-11,21,-4),(4,-20,24,2),(-4.5,-17,20,-2.5),(14,-3,16,-3),(-15,3,15,3.4)):
        c=srgb('#3a3226')*r.uniform(.8,1.15);P=[V(x,-1,z),V(x+d*.2,h*.35,z),V(x+d*.8,h*.7,z-.5),V(x+d*1.6,h,z)];_raiz(m,P,1.15,.32,c)
        for k in(.5,.68,.84):
            b=poly(P,k);s=1 if r.random()<.5 else -1;_raiz(m,[b,b+V(s*1.6,1.1,.3),b+V(s*3.2,1.4,.2),b+V(s*4.4,3.0,.5)],.38,.06,c,7,5)
        for a in range(5): q=a*1.257;_raiz(m,[V(x,.9,z),V(x+1.3*math.cos(q),.5,z+1.3*math.sin(q)),V(x+2.0*math.cos(q),.1,z+2.0*math.sin(q)),V(x+2.7*math.cos(q),-.6,z+2.7*math.sin(q))],.42,.12,c,5,5)
    for x,z in((-5.6,1.2),(-1.6,4.0),(9,5),(-9.5,8)):
        for i in range(3): p=V(x+r.uniform(-.6,.6),.35,z+r.uniform(-.5,.5));h=r.uniform(.5,1.1);lathe(m,[(0,.10),(h,.08)],'x',srgb('#b9ab84'),p,seg=5);lathe(m,[(h-.08,.42),(h+.12,.34),(h+.32,.06)],'x',srgb('#7d8a3a'),p,seg=7)
    return static(m)
def bolhas(t,n=16,seed=2,area=(9,7),c0=(0,0)):
    m=M();r=np.random.default_rng(seed)
    for i in range(n):
        x,z,f,v=c0[0]+r.uniform(-1,1)*area[0],c0[1]+r.uniform(-1,1)*area[1],r.random(),r.uniform(.5,1.1);k=(t*v+f)%1.;q=.34*min(1,k*2.5)*(k<.86)*r.uniform(.5,1.2)
        if q>.03: lathe(m,[(0,q),(q*.6,q*.8),(q*.95,.02)],'x',srgb('#8aa84a'),(x,.02,z),seg=7)
    return static(m) if m.t else None
def s_fogueira(u,D,t):
    e=em_('fogueira');c1=e('me')-.10;c2=e('só')-.10;c3=e('ele',1)-.10;h=[e('anel')-.12,e('milagre')-.12,e('escudo')-.10]
    if u<c2:   # os dois na fogueira, e os presentes
        do,dy=(-2.75,0,-.2),26;ko,ky=(2.55,0,-.5),-24;i=sum(u>=q for q in h)-1;kp=senta(t,2.0);hk=dict(descansa_maos(kp));no=.5+.5*math.sin(t*6);PT=V(.05,5.05,2.35);x=u-h[i] if i>=0 else -1;L=[];kr=hk['R'];lua_=0.
        alc=0.   # quanto a mao do cavaleiro esta estendida
        for q in h: alc=max(alc,rampa(u,q-.30,q)*(1-rampa(u,q+.34,q+.60)))
        if u<c1: kp['head']=(-6-8*no,-14,3*math.sin(t*3));gs=rampa(u,.2,.5)*(1-rampa(u,c1-.35,c1));kr=mix(hk['R'],(-1.9,6.3+.7*math.sin(t*6),1.9),gs)
        else: kp['head']=(2,-22,0);kr=mix(hk['R'],nk(kp,PT+V(.45,-.15,-.35),ko,ky),alc)
        k,Ik=kav(kp,ko,ky,t,hand=(('L',hk['L']),('R',kr)),maos={'R':'aberta' if alc>.2 or u<c1 else 'solta','L':'solta'},pulso={'L':PJ['L'],**({'R':((-.8,.1,.6),(0,1,.1))} if alc>.2 else {'R':PJ['R']} if u>=c1 else {})},escudo='costas' if u<h[2]-.30 else None,espada=None)
        dp=no_banco(t,1.95,do,dy,1.8,.85,head=(2,26 if u<c1 else 20,0));tem=rampa(u,h[0]+.1,h[0]+.3);PA=V(-2.35,3.95,2.25)   # o que ja ganhou fica no colo
        lv=0.
        for q in h[:2]: lv=max(lv,rampa(u,q-.05,q+.12)*(1-rampa(u,q+.28,q+.55)))
        es=rampa(u,h[2]-.05,h[2]+.15);abr=rampa(u,h[2]+.12,h[2]+.45);SP=mix(PT+V(0,.4,.35),(-2.15,3.85,3.0),abr);Rs=rot('y',mix(-10,20,abr));hL=mix(mix((-1.1,3.9,2.2),PT+V(-.30,-.25,.10),lv),SP+Rs@V(.95,-.35,-.12),es);hR=mix(PA+V(0,-.28,0),SP+Rs@V(-.95,-.35,-.12),es)
        fd=None if u<c1 else 'curioso' if u<h[0] else expr('surpreso',ab=.12) if h[2]-.05<u<h[2]+.40 else 'feliz'
        q,W=dk(dp,fd,do,dy,t,fala=u<c1 or u>h[2]+.4,wind=.08,sem=('sword',),hand=(('L',no_tronco(dp,hL,do,dy)),('R',no_tronco(dp,hR,do,dy))),maos='aberta' if u>c1 else 'solta',pulso={'L':((.7,.0,.6),(0,1,0)),'R':((.5,.0,.8),(0,1,0))} if u>c1 and es<.3 else None)
        pr=lambda j: mix(PT,PA+V(-.35+.7*j,.42 if j==0 else .28,.1),rampa(u,h[j]+.24,h[j]+.55))
        sai=lambda j: mix(Ik['mao']['R'],PT,rampa(u,h[j]-.18,h[j]))
        eye=mix((.3,6.6,22.6),(-.1,6.7,19.6),rampa(u,c1-.1,c1+.6))
        if h[0]-.18<u<h[2]+.05: p=pr(0)-V(0,.40,0) if u>h[0] else sai(0);L+=[lum(put(anel_o(),p+V(0,.35,0),t*150),.55),brilhinho(p+V(.3,.85,.3),.8*flash(u-h[0]-.02,.7)+.35,eye,.7)]
        if h[1]-.18<u<h[2]+.05: p=pr(1)-V(0,.34,0) if u>h[1] else sai(1);L+=[lum(put(rolo_o(),p+V(0,.28,0),18,.95),.75),motes(t,16,p+V(0,.8,0),(1.4,1.8,1.2),8,'#ffd77a',.05,1.2,2.4,.3)]
        if u>=h[2]-.30: L.append(put(escudo_c(),SP if u>h[2]-.02 else mix(Ik['mao']['R']+V(0,.8,.2),SP,rampa(u,h[2]-.30,h[2]-.02)),R=Rs,s=1.0))
        return tela(J_(forno(),tora(-5.2,-.7,-.4,.98),tora(.5,5.0,-.7,1.22),k,q,fogueira(t,.62,V(-.1,0,5.6)),bacia((-.1,0,5.6)),*L),eye,mix((-.1,5.6,0),(-.05,5.7,.6),rampa(u,c1-.1,c1+.6)),40,'fogo',[luzf(t,.85,V(-.1,.4,7.4)),FILL(-5,8,13,1.0,16),FILL(5,8,13,.95,16)],t=t)
    # o pantano
    ko=(2.1,-4.75,-.6);do,dy=(-3.0,.60,1.7),34;s1=u<c3;ag=lago(t,-34,34,-44,20,'#44591f',((ko[0],0,ko[2]),(t*1.1)%2.2));x=u-c2;fz=math.sin(t*5.2);an=rampa(u,e('antídoto')-.35,e('antídoto')-.05)
    if s1:
        kp=idle(t,bob=.20*max(0,fz),spine=(10*max(0,fz),0,5*math.sin(t*2.6)),head=(8,-8,0));hd=(('L',mix((1.9,5.2+.5*fz,1.7),(2.3,4.6,1.5),an)),('R',mix((-1.9,5.2-.5*fz,1.7),(-2.3,4.6,1.5),an)))
        k,_=kav(kp,ko,-20,t,hand=hd,maos='aberta',pulso={'L':((.5,.1,1),(0,1,.1)),'R':((-.5,.1,1),(0,1,.1))} if an>.5 else None);dp=pe(idle(t,spine=(8,0,0),head=(4,18,0)),do,dy,.75);q,_=dk(dp,'surpreso' if x<.9 else 'curioso',do,dy,t,fala=False,wind=.1);z=sm(x/(c3-c2));eye,at,fv=mix((-.6,8.2,25.6),(-.5,7.6,23.4),z),(-.45,5.2,0),41
    else:   # a vergonha
        y=u-c3;vg=rampa(u,e('vergonha')-.75,e('vergonha')-.2);of=rampa(u,e('pedir')-.45,e('pedir'));kp=idle(t,spine=(5+4*vg,14*vg,0),head=(14*vg,66*vg-22*of,8*vg));k,_=kav(kp,ko,-20,t,hand=(('L',(1.9,4.3,1.4)),('R',mix((-1.9,4.6,1.5),(.15,7.35,2.25),vg))),maos={'R':'aberta','L':'solta'},pulso={'R':((.5,.75,.2),(.1,0,-1))} if vg>.5 else None,espada='costas')
        dp=pe(idle(t,spine=(10,0,0),head=(2,26,10*vg*(1-of))),do,dy,.75);mu=V(-.95,5.35,3.35);q,W=dk(dp,'curioso' if of<.4 else 'sereno',do,dy,t,fala=True,wind=.1,hand=(('L',no_tronco(dp,mix((-1.6,3.9,2.9),mu,of),do,dy)),),maos={'L':'aberta','R':'solta'},pulso={'L':((.75,.05,.6),(0,1,0))} if of>.05 else None)
        if of>.02: q=J_(q,put(musgo_o(),palma(W,'L',.42)[0],s=.95*min(1,of*2.5)))
        z=sm(y/(D-c3));eye,at,fv=mix((-.9,7.6,21.6),(-.8,7.4,19.4),z),(-.75,5.9,.2),40
    return tela(J_(pantano_c(),ag,k,q,bolhas(t),bolhas(t,7,5,(2.4,1.6),(2.1,.2)),motes(t,46,(0,4,0),(26,9,20),4,'#c8e07a',.05,.5,1.4,.6)),eye,at,fv,'brejo',[FILL(-5,9,12,1.9,16,(.62,.70,.42)),FILL(6,8,9,1.5,14,(.62,.70,.42)),(0,5,-14,.9,1.1,.45,16)],t=t,cen=(0,5,0),ext=24)
# ---------------------------------------------------------------- pegadas
@unico
def pegada_(s=1.):
    """a marca funda de um sapato de ferro pontudo; aponta para +z"""
    m=M();P=[(-.34,-1.05),(-.40,-.45),(-.30,-.10),(-.46,.45),(-.30,1.15),(0,1.95),(.30,1.15),(.46,.45),(.30,-.10),(.40,-.45),(.34,-1.05)];c=srgb('#15161f')
    for i in range(len(P)):
        a,b=P[i],P[(i+1)%len(P)];m.tri(V(0,.035,.1),V(a[0],.035,a[1]),V(b[0],.035,b[1]),c,'x');m.tri(V(0,.035,.1),V(b[0],.035,b[1]),V(a[0],.035,a[1]),c,'x');d=V(b[0]-a[0],0,b[1]-a[1]);n=V(-d[2],0,d[0]);n/=np.linalg.norm(n);q=V(a[0]+b[0],0,a[1]+b[1])/2;n=n if n@q>0 else -n;box(m,q+n*.07+V(0,.04,0),(.09,.07,np.linalg.norm(d)+.05),'x',srgb('#525870'),rot('y',math.degrees(math.atan2(d[0],d[2]))))
    return put(static(m),s=s)
def trajeto(z): return V(1.7*math.sin(z*.085),0,z)
def rumo_t(z): return math.degrees(math.atan2(1.7*.085*math.cos(z*.085),1))
@unico
def pegadas_c():
    L=[]
    for i in range(34): z=-46+2.7*i;yw=rumo_t(z);p=trajeto(z)+rot('y',yw)@V(.85*(1 if i%2 else -1),0,0);L.append(put(pegada_(),p,yw))
    return join(*L)
@unico
def ermo_c():
    r=don.rng;m=M();m2=ground('#4a4f63',80,40,9,.10,20)
    for x,z,h,d in((-10,-14,18,4),(11,-20,21,-5),(-13,8,16,3.5),(13,3,19,-4),(-8.5,-34,22,3),(9,-42,20,-3),(-15,-52,24,5),(16,-60,24,-4)):
        c=srgb('#2e2c38')*r.uniform(.85,1.2);P=[V(x,-1,z),V(x+d*.2,h*.35,z),V(x+d*.8,h*.7,z-.5),V(x+d*1.6,h,z)];_raiz(m,P,.95,.25,c)
        for k in(.42,.58,.72,.86):
            b=poly(P,k);s=1 if r.random()<.5 else -1;_raiz(m,[b,b+V(s*1.4,1.2,.3),b+V(s*2.9,1.8,.2),b+V(s*4.0,3.6,.5)],.32,.05,c,7,5)
    for i in range(16): a=r.uniform(-1,1);rock(m,((1 if a>0 else -1)*(5+11*abs(a)),.05,r.uniform(-50,26)),r.uniform(.4,1.5),'#4d5066')
    return J_(static(m2),static(m))
def filha_anda(t,z,yaw_=None,lant=0.,passo=8.2,carta_=None,am=.85,**k):
    """a Sieglinde andando pela trilha, com o lampiao na mao esquerda. lant: quanto a mao sobe"""
    p=walk(t*passo,am);yw=rumo_t(z) if yaw_ is None else yaw_;hd=k.pop('hand',(('L',mix((1.75,4.55,1.7),(1.7,6.1,2.1),lant)),));q,I_=filha(p,tuple(trajeto(z)),yw,t,hand=hd,maos=k.pop('maos',{'L':'segurar','R':'solta'}),pulso=k.pop('pulso',{'L':((0,-.2,1),(-1,0,0))}),**k);l,lp=lampiao();c=I_['mao']['L']+V(0,-.10,0);return J_(q,put(l,c,yw,1.15)),I_,c+V(0,-1.2,0)
def s_pegadas(u,D,t):
    e=em_('pegadas');c1=e('filha')-.42;c2=e('com')+.42;c3=e('recado')-.62;L=[FILL(-7,10,10,.35,20,(.45,.52,.78))]
    ceu=[moon((-22,40,-120),11,2.0),estrelas(.5,4)]
    if u<c1:   # as marcas, e alguem que segue por elas
        z=-20+3.05*u;q,I_,lz=filha_anda(t,z,lant=.1);f=sm(u/c1);eye=trajeto(z)+mix(V(5.4,2.0,-13.5),V(3.8,4.2,-13.0),f);at=trajeto(z+6)+mix(V(-.6,2.6,0),V(-.2,5.4,0),f**1.1)
        return tela(J_(ermo_c(),pegadas_c(),q,*[put(x_) for x_ in ceu],motes(t,30,(0,5,z+8),(24,10,24),4,'#8fa0d0',.05,.4,1.0,.6)),eye,at,44,'trilha',[*L,(*lz,1.9,1.15,.46,11)],t=t,cen=tuple(trajeto(z)),ext=24)
    if u<c2:   # e a filha
        x=u-c1;z=-8+2.6*x;q,I_,lz=filha_anda(t,z,lant=rampa(x,.25,.75));o=trajeto(z);f=sm(x/1.2);return tela(J_(ermo_c(),pegadas_c(),q,estrelas(.5,4),motes(t,30,(0,5,z),(24,10,24),4,'#8fa0d0',.05,.4,1.0,.6)),o+mix(V(1.6,1.7,15.5),V(-.6,6.4,17.4),f),o+mix(V(.9,2.6,0),V(.2,6.1,0),f),40,'trilha',[*L,(*lz,1.6,1.0,.44,11),(o[0]-3,8,o[2]+8,.38,.31,.26,14)],t=t,cen=tuple(o),ext=22)
    if u<c3:   # o pe dela dentro da marca do pai
        x=u-c2;Z=-46+2.7*17;yw=rumo_t(Z);R=rot('y',yw);pg=trajeto(Z)+R@V(.85,0,0);ds=rampa(x,.12,.52);sF=SF
        p=idle(t,spine=(16,0,0),head=(26,0,0));o=pg-R@V((.80),0,.30);_pisa(p,'R',(-.75,0,-.5));_pisa(p,'L',(.80/sF,(1-ds)*1.25,mix(-1.0,.32,ds)/sF));q,I_=filha(p,tuple(o),yw,t,hand=(('L',(1.75,3.5,1.9)),),maos={'L':'segurar','R':'solta'},pulso={'L':((0,-.2,1),(-1,0,0))});l,lp=lampiao();c=I_['mao']['L']+V(0,-.1,0)
        return tela(J_(ermo_c(),pegadas_c(),q,put(l,c,yw,1.15),poeirao(pg,x-.50,14,3,.045,.8,'#7d829a',5.) if x>.5 else None),pg+mix(V(5.2,5.6,8.4),V(4.2,4.8,7.4),sm(x/(c3-c2))),pg+V(-.15,1.35,.1),38,'trilha',[*L,(*(c+V(0,-1.2,.3)),1.2,.75,.32,9),(pg[0]+3,5,pg[2]+5,.42,.35,.30,10)],t=t,cen=tuple(pg),ext=14)
    # a carta
    x=u-c3;w=e('últimas')-.10;m_=e('mãe')-.1;ve=rampa(x,.05,.40);pt=rampa(u,w+.10,w+.60);an=rampa(u,m_,m_+.35);z=6+.25*x+5.2*max(0,u-m_)**1.5;o=trajeto(z);yw=rumo_t(z)
    CP=mix((-.55,5.9,2.45),(-.15,5.55,2.02),pt);hd=(('L',(1.75,4.4+.5*an,1.7)),('R',(CP[0]-.55,CP[1]-.35,CP[2]-.05)));p=walk(t*(8.2+3*an),.95) if an>.02 else idle(t,spine=(4,0,0));p['head']=(16*ve*(1-an)-4*an,-6*(1-an),0);q,I_=filha(p,tuple(o),yw,t,hand=hd,maos={'L':'segurar','R':'pinca'},pulso={'L':((0,-.2,1),(-1,0,0)),'R':((.55,.5,.2),(.3,.1,-1)) if pt>.5 else ((.4,.7,.3),(.5,0,-1))});l,lp=lampiao();c=I_['mao']['L']+V(0,-.1,0);ct=put(carta(1.05),I_['sp'](V(CP[0]+.18,CP[1]+.05,CP[2]+.10+.12*pt)),R=I_['Rs']@rot('x',-14*(1-pt))@rot('z',-8*pt))
    f=sm(x/2.6);return tela(J_(ermo_c(),pegadas_c(),q,ct,put(l,c,yw,1.15),estrelas(.5,4),motes(t,30,(o[0],5,o[2]),(24,10,24),4,'#8fa0d0',.05,.4,1.0,.6)),o+mix(V(-1.2,6.6,15.0),V(-.4,6.6,13.2),f),o+V(.05,5.9,0),40,'trilha',[*L,(*(c+V(0,-1.2,.3)),1.4,.9,.40,11),(o[0]-3,8,o[2]+8,.36,.30,.26,14)],t=t,cen=tuple(o),ext=22)
# ---------------------------------------------------------------- buraco
RB=5.2
def cova_c(): return chao_furado(RB,'#5e4c42','#75624f',24.,80.,5)
@unico
def fundo_cova(aberto=False):
    """paredes de caverna em volta do buraco. aberto: sem as do lado de tras (-z), para a camera caber la"""
    r=don.rng;m=M()
    for i in range(26):
        a=2*math.pi*i/26
        if aberto and math.cos(a)<-.45: continue
        R=r.uniform(21,27);lathe(m,[(-1,r.uniform(3.4,5)),(r.uniform(6,10),r.uniform(2.6,3.8)),(r.uniform(15,24),r.uniform(.8,2.2)),(28,.3)],'x',srgb('#4a3a34')*r.uniform(.75,1.15),(R*math.sin(a),0,R*math.cos(a)),rot('y',r.uniform(0,360)),seg=7)
    for i in range(18): a=r.uniform(0,6.28);R=r.uniform(10,20);rock(m,(R*math.sin(a),.05,R*math.cos(a)),r.uniform(.4,1.6),'#5a4840')
    return static(m)
def comedor(o,d,t,i=0,h=6.,s=1.,vivo=1.,luz_=1.):
    """bicho comprido de Izalith: corpo de verme e uma boca redonda cheia de dentes no lugar da cara. o: base; d: para onde a boca aponta; vivo 0 = caido"""
    o,d=V(*o),V(*d)/np.linalg.norm(d);f=t*2.1+i*1.9;sw=V(.7*math.sin(f),.25*math.sin(f*1.7),.6*math.cos(f*.8))*vivo;c=srgb('#8a5a4c')*(1+.08*math.sin(i*5.));top=o+V(0,h,0)+sw;m=M();P=[o,o+V(sw[0]*-.3,h*.42,sw[2]*.2),top-d*1.6+V(0,-.5,0),top]
    q=[poly(P,k/8) for k in range(9)]
    for k in range(8): e_=q[k+1]-q[k];L=np.linalg.norm(e_);w=(1.05-.045*k)*s;lathe(m,[(0,w*.92),(L*.5,w*1.08),(L*1.04,w*.92)],'x',c*(1.12 if k%2 else .9),q[k],align(Y_,e_),seg=9,cap=(0,0))
    R=align(Y_,d);mo=.5+.5*math.sin(t*9+i*2.2)*vivo;ab=1.15+.35*mo;lathe(m,[(-.5,.85*s),(.3,1.25*s),(1.2,1.5*s*ab*.9),(1.75,1.42*s*ab*.9)],'x',c*1.08,top,R,seg=12,cap=(1,0));lathe(m,[(1.74,1.40*s*ab*.9),(1.5,1.15*s*ab*.9),(.5,.75*s)],'x',srgb('#4a1a18'),top,R,seg=12,cap=(0,0))
    for k in range(13):
        a=2*math.pi*k/13;rr=1.36*s*ab*.9;p=top+R@V(rr*math.sin(a),1.62,rr*math.cos(a));spike(m,p,p+R@V(-rr*(.28+.38*(1-mo))*math.sin(a),.80*s,-rr*(.28+.38*(1-mo))*math.cos(a)),.17*s,'x',srgb('#e8dcc0'),4,.5)
    g=M();lathe(g,[(.45,.80*s),(.62,.02)],'x',srgb('#ff6a24'),top,R,seg=10);E=M()
    for k in range(7): a=2*math.pi*k/7+.3;p=top+R@V(1.44*s*math.sin(a),.75,1.44*s*math.cos(a));lathe(E,[(-.13,.02),(0,.15),(.13,.02)],'x',srgb('#ffb23a'),p,seg=6)
    return J_(static(m),lum(static(g),2.4*luz_+.02),lum(static(E),2.2*luz_+.02))
LUZ_B=lambda t,k=1.: [(0,-5.5,0,3.0*k*(1+.10*math.sin(t*9)),1.0*k,.35*k,13),(0,1.0,.5,.55*k*(1+.12*math.sin(t*13)),.22*k,.09*k,10)]
def vai_e_vem(t,i): return .5+.5*math.sin(t*1.7+i*1.57)
def bichos_b(t,sobe=0.,n=4,luz_=1.,rr=2.5): return [comedor((rr*math.sin(1.57*i+.6),-9.5+sobe*(4.4+.9*vai_e_vem(t,i)),rr*math.cos(1.57*i+.6)),(.25*math.sin(1.57*i),1,.55+.25*math.cos(1.57*i)),t,i,5.4,.92,1.,luz_) for i in range(n)]
def s_buraco(u,D,t):
    e=em_('buraco');c1=e('ele')-.10;c2=e('pulou')-.12;c3=e('gritando')-.16;c4=e('pela')-.12;cv=J_(cova_c(),fundo_cova());br=motes(t,60,(0,2,0),(9,14,9),6,'#ff7a30',.07,2.2,2.6,.4)
    do,ko=V(-2.35,0,-7.6),V(2.35,0,-7.7);F_=[FILL(-6,9,10,.95,17),FILL(6,8,8,.75,16)]
    if u<c1:   # a beira
        sb=rampa(u,e('monstros')-.55,e('monstros')-.05);ch=min(1,u/(e('parou')+.1));rc=rampa(u,e('monstros')-.15,e('monstros')+.1);zz=mix(-5.4,0,sm(ch))
        d0=do+V(0,0,zz-.5*rc);k0=ko+V(0,0,zz-.4*rc);an=ch<1;ba=rampa(u,e('parou')+.1,e('parou')+.5);pd=walk(t*8,.9*(1-ch)+.02) if an else pm(walk(t*8,.02),pe(idle(t,spine=(8-12*rc,0,0),head=(14-10*rc,0,0)),d0,4,.75),ba);q,_=dk(pd,None if rc<.3 else 'medo',tuple(d0),4,t,fala=rc<.3,wind=.2,hand=(('L',(1.7,5.4,1.4)),('R',(-1.7,5.4,1.4))) if rc>.4 else None,maos='aberta' if rc>.4 else 'solta')
        pk=walk(t*8+1,.9*(1-ch)+.02) if an else pm(walk(t*8+1,.02),idle(t,spine=(8-10*rc,0,0),head=(18-8*rc,0,0)),ba);k,_=kav(pk,k0,-4,t,maos='solta');z=sm(u/c1);return tela(J_(cv,q,k,*bichos_b(t,sb),br),mix((.6,8.8,17.5),(0,12.0,16.0),sb),mix((0,5.6,-6),(0,3.9,-4.4),sb),45,'cova',[*LUZ_B(t),*F_],t=t,cen=(0,2,-2),ext=22,shake=.16*flash(u-e('monstros')+.1,.5))
    if u<c2:   # a ideia
        id_=rampa(u,e('ideia')-.35,e('ideia')-.05)*(1-rampa(u,e('distraía')-.1,e('distraía')+.15));ap=rampa(u,e('distraía')+.1,e('distraía')+.4)*(1-rampa(u,e('eu')-.35,e('eu')-.05));em_p=rampa(u,e('eu')-.25,e('eu')+.1);rq=rampa(u,e('eu')-.05,e('eu')+.45);d0=do+V(.35-.75*rq,0,.1-.5*rq)
        pk=idle(t,spine=(4+4*em_p,-26*em_p,0),head=(4+10*ap,-30+34*ap-10*em_p,0));pd=pe(idle(t,spine=(-7*rq,20,0),head=(2-4*rq,22+(10*math.sin(t*11) if .2<rq<.99 else 0),0)),d0,8,.8,-.1*rq,.2);W0=mats(pd,tuple(d0),8)['spine'];pt_=W0[0]@V(.35,5.05,1.45)+W0[1]
        hr=mix(mix(mix((-1.7,4.3,1.0),(-1.55,8.0,1.5),id_),(-1.0,4.1,2.6),ap),nk(pk,pt_+V(.35,0,.30),ko,-14),em_p);k,_=kav(pk,ko,-14,t,hand=(('R',hr),('L',mix((1.8,4.0,.9),(1.5,4.8,1.9),ap))),maos={'R':'apontar' if (id_>.3 or ap>.3) and em_p<.2 else 'aberta' if em_p>.2 else 'solta','L':'solta'},pulso={'R':((-.1,1,.1),(.3,0,1))} if id_>.4 else {'R':((.05,-.75,.7),(0,-.5,-1))} if ap>.4 else {'R':((-.35,.85,.1),(-1,-.2,.1))} if em_p>.5 else None)
        q,_=dk(pd,None if rq<.1 else 'medo',tuple(d0),8,t,fala=rq<.1,wind=.15,hand=(('L',mix((1.5,3.9,.9),(1.75,5.2,1.6),rq)),),maos={'L':'aberta' if rq>.3 else 'solta','R':'solta'});z=sm((u-c1)/(c2-c1))
        return tela(J_(cv,q,k,br),mix((-.35,7.8,14.6),(-.4,7.5,12.6),z),(-.4,6.3,-7.6),40,'cova',[*LUZ_B(t,.8),(-4,7,3,.85,.52,.33,14),(5,8,4,.80,.52,.36,14)],t=t,cen=(0,5,-6),ext=18)
    if u<c3:   # e pula
        x=u-c2;f=rampa(x,.12,.50);v=max(0,x-.44);ks=ko+V(-1.0,0,1.0*f)+V(0,8.5*v-13*v*v,9.0*v);sac=rampa(x,.0,.22);pk=pm(idle(t,spine=(8*f,0,0)),{'bob':0,'spine':(12,0,0),'head':(-10,0,0),'thighL':(-62,0,6),'thighR':(22,0,-6),'shinL':(50,0,0),'shinR':(44,0,0)},rampa(x,.38,.56));k,_=kav(pk,ks,4,t,hand=(('R',mix((-1.6,5.0,1.6),(-1.65,8.0,.6),sac)),('L',(1.9,5.6,1.2))),maos='punho',espada='mao',eixo=(-.15,1,.25),mao_='R',escudo=None)
        d0=do+V(.6,0,-3.0);pd=pe(idle(t,spine=(10*f,0,0),head=(0,20,0)),d0,30,.8,-.2,1.0*f);q,_=dk(pd,'surpreso',tuple(d0),30,t,fala=False,wind=.4,hand=(('L',mix((1.5,4,.9),(1.2,6.6,2.4),f)),),maos={'L':'aberta','R':'solta'});return tela(J_(cv,q,k,*bichos_b(t,.55),br),(18.0,7.6,-4.6),(.2,5.7,-7.3),48,'cova',[*LUZ_B(t,1.1),FILL(9,9,4,1.5,17),FILL(3,8,8,1.0,16)],t=t,cen=(0,3,-3),ext=22,shake=.05)
    if u<c4:   # caindo, visto la de baixo
        x=u-c3;f=x/(c4-c3);y=mix(-1.6,-7.0,f**1.3);pk={'bob':0,'root':(60+4*f,0,0),'spine':(6+3*math.sin(t*7),0,0),'head':(-10,0,0),'thighL':(30,0,12),'thighR':(-16,0,-12),'shinL':(38,0,0),'shinR':(66,0,0)};k,_=kav(pk,(-.1,y-2.6,-8.2+1.0*f),4,t,hand=(('R',(-1.75,8.1,.5)),('L',(2.3,6.8,1.2))),maos={'R':'punho','L':'garra'},espada='mao',eixo=(-.30,1,-.25),mao_='R',escudo=None)
        B=[comedor((s_*3.2,-18.4,z_),(-s_*.55,1,-.45),t,i,3.0+1.4*f,.72) for i,(s_,z_) in enumerate(((-1,-.6),(1,-1.0)))];return tela(J_(cv,k,*B,motes(t,70,(0,-10,0),(9,18,9),6,'#ff8a3a',.06,3.5,2.8,.4)),(.0,-15.4,4.7),(0,-4.9,-1.6),60,'cova',[(0,-16,2.0,1.7-.6*f,.85-.3*f,.42,13),(-4,-9,6.4,1.0-.4*f,.72-.3*f,.50-.2*f,12),(4,-9,6.4,.8-.3*f,.60-.25*f,.42-.2*f,12)],t=t,cen=(0,-8,0),ext=16,shake=.12)
    # na beira, com a mao estendida
    x=u-c4;d0=V(-.35,0,-7.25);fk=.5+.5*math.sin(t*23)*math.sin(t*7.3);lu=max(flash((x*1.45)%1.,.35)*(x<2.6),0);tr=rampa(u,e('salvar')-.35,e('salvar')+.1);p=pe(idle(t,bob=-1.35,spine=(26-6*tr,0,0),head=(4-18*tr,6*math.sin(t*1.3),0)),d0,4,.95,.55,-1.5);ea=mixe(expr('surpreso',ab=.0),expr('triste',pal=.16,sorr=-.2),rampa(x,.6,1.4))
    q,_=dk(p,ea,tuple(d0),4,t,fala=True,wind=.55,hand=(('L',mix((1.25,4.7,2.6),(.55,5.6,1.7),tr)),('R',(-1.55,3.9,1.7))),maos={'L':'aberta','R':'solta'},pulso={'L':((.1,-.35,1),(0,-1,-.2))} if tr<.5 else {'L':((-.6,.75,.2),(0,-.1,-1))});z=sm(x/(D-c4))
    return tela(J_(cv,q,motes(t,90,(0,3,-2),(9,13,8),6,'#ff8a3a',.07,3.0,2.8,.4),burst(V(.6,-1.2,.4),(x*1.45)%1.,24,'#ffe0a0',3+int(x*1.45),11,.10,.5) if x<2.6 else None),mix((1.4,4.4,7.4),(.5,5.0,5.4),z),mix((-.1,4.6,-7),(-.25,5.1,-7),z),40,'cova',[(0,-3.5,-1.5,1.7+.8*lu,.75+.5*lu,.32+.3*lu,13),(1.5,3.4,-.5,.42+.22*lu,.26+.18*lu,.15+.12*lu,9),(-3,8,1,.62,.50,.42,15)],t=t,cen=(0,3,-6),ext=16,shake=.10*lu)
# ---------------------------------------------------------------- final um
def lados(ab,i,k=1.):
    """o clarao que enche o vao da porta aberta, visto do lado de ca (+z)"""
    if ab<.03: return None
    m=M();m.quad(V(-2.55,.05,-.9),V(2.55,.05,-.9),V(2.55,10.6,-.9),V(-2.55,10.6,-.9),srgb(CORP[i][0]),'x',v=0);m.tri(V(-2.5,10.6,-.9),V(2.5,10.6,-.9),V(0,12.0,-.9),srgb(CORP[i][0]),'x');return lum(static(m),(.25+1.5*ab)*k)
def corredor_portas(t,i,ab,x,vai,face='serio'):
    """as tres portas em fila, vistas do lado de ca; ele abre a porta i"""
    X=XP[i];o=V(X-.1,0,4.6-1.0*vai);p=pe(idle(t,spine=(6*vai,0,0),head=(-3,-24,0)),o,176,.75,-.1,.6*vai);q,_=dk(p,face,tuple(o),176,t,wind=.2+.6*ab,hand=(('R',no_tronco(p,V(X+1.35,5.4,.75-1.2*ab),o,176)),),maos={'R':'aberta','L':'solta'},pulso={'R':((0,1,.1),(0,-.1,1))});c=CORP[i][1];P_=[porta_f(ab if j==i else 0.,j,(XP[j],0,0)) for j in range(3)];return J_(chao_v(),*P_,put(lados(ab,i),(X,0,0)) if ab>.03 else None,q,estrelas(.25,8),motes(t,26,(X,5,1),(5,9,4),4,CORP[i][0],.06,.6,2.0*ab+.1,.5)),[(X,5.5,1.2,3.4*c[0]*ab+.3,3.4*c[1]*ab+.3,3.4*c[2]*ab+.3,11),FILL(X-7,8,9,1.25,15,(.62,.62,.74)),FILL(X+7,8,10,.7,15,(.62,.62,.74))]
def s_final_um(u,D,t):
    e=em_('final-um');c1=e('se')-.12;c2=e('mas')-.12;cv=J_(cova_c(),fundo_cova())
    if u<c1:
        ab=rampa(u,.55,1.25);q,L=corredor_portas(t,0,ab,u,rampa(u,.1,.6));z=sm(max(0,u-1.15)/.7)**2;return tela(q,mix((3.6,9.2,25.5),(XP[0]+2.0,6.6,8.0),z),mix((-5.0,5.6,0),(XP[0]+.7,6.2,-2),z),45,'vazio_c',L,t=t,cen=(XP[0],5,2),ext=24)
    cz=dict(o=[( -3.0,-1.9,3.6),(3.9,-1.9,2.6),(-4.3,-1.9,-1.6)],d=[(-.7,-.12,.7),(.9,-.12,.55),(-1,-.12,.05)])
    B=[comedor(V(*o)*V(.75,1,.75)+V(0,-1.4,0),d,t,i,3.1,.85,0.,0.) for i,(o,d) in enumerate(zip(cz['o'],cz['d']))];fm=[fuma((o[0]*1.3,.6,o[2]*1.3),t+i,14) for i,o in enumerate(cz['o'])]
    if u<c2:   # ele limpou o buraco antes
        x=u-c1;h=e('acabo')+.28;v=min(1,max(0,(u-h)/.45));B4=comedor((2.0*(1-v)+3.0*v,-7.4+.6*v,1.6-3.2*v),(mix(0,.95,v),mix(1,-.10,v),mix(.6,-.25,v)),t,3,5.6-1.6*v,.88,1-v,1-v);sw=rampa(u,h-.16,h+.05);do=V(-2.7,0,-7.2);ko=V(2.7,0,-7.5);vr=rampa(u,h+.55,h+.95);ps=stance(.7,spine=(10,30-50*sw,0),head=(0,10,0));pr=pe(idle(t,spine=(2,0,0),head=(-2,38,0)),do,10,.75);p=pm(ps,pr,vr)
        hl,bl=mix((-.9,7.4,.9),(.6,4.9,1.9),sw),mix((-.3,1,-.5),(.9,-.25,1),sw);hl,bl=mix(hl,(-1.2,4.5,1.3),vr),mix(bl,(-.35,-.9,.5),vr);q,_=dk(p,'determinado' if vr<.4 else 'feliz',tuple(do),10,t,fala=True,wind=.3,sword=(tuple(hl),tuple(bl)))
        olha=math.sin(max(0,u-h-.5)*4.2)*(u>h+.5);bx=rampa(u,e('vive')-.1,e('vive')+.4);pk=idle(t,spine=(4+5*bx,0,0),head=(12+6*bx,30*olha*(1-bx)-10,0));k,_=kav(pk,ko,-8,t,hand=(('R',mix((-1.55,6.5,1.7),(-1.75,3.9,1.2),bx)),('L',(1.8,4.6,1.1))),maos='punho',espada='mao',eixo=tuple(mix((.15,1,.35),(.30,-.80,.75),bx)),mao_='R')
        z=sm(x/(c2-c1));return tela(J_(cv,q,k,*B,B4,*fm,burst(V(1.4,1.2,1.2),u-h,40,'#dff0ff',3,11,.13,.5),fuma((do[0]+1.0,2.0,do[2]+1.6),t,10,s=.10)),mix((1.0,9.6,16.8),(.4,8.6,14.2),z),mix((0,4.6,-5),(0,5.2,-6),z),44,'cova_fria',[FILL(-6,9,8,1.7,17,(.62,.66,.78)),FILL(6,9,8,1.4,17,(.62,.66,.78)),(0,-4,0,.5,.55,.75,12)],t=t,cen=(0,2,-3),ext=22,shake=.16*flash(u-h,.35))
    # sem ninguem para enfrentar
    x=u-c2;cv=J_(cova_c(),fundo_cova(True));q0=e('fraqueza');sn=rampa(x,.25,.95);cb=rampa(u,q0-.1,q0+.6);fim=rampa(u,e('termina')-.2,D);ko=V(1.7,-2.1*sn,-7.4+1.45*sn);pk=pm(idle(t,spine=(10,0,0),head=(20,0,0)),senta(t,2.0,1.6,.8,cai_=.55+.45*cb),sn);pk['spine']=(pk['spine'][0]+10*cb+1.2*math.sin(t*2.2),0,0);k,Ik=kav(pk,ko,0,t,hand=(('L',mix((1.7,3.6,1.1),(.55,3.4+.4*cb,2.4),sn)),('R',mix((-1.7,3.6,1.1),(-.55,3.4+.4*cb,2.4),sn))),maos='solta',espada=None)
    qs=min(1,max(0,(x-.10)/.38))**2;es=put(espadona(),mix((3.55,3.2,-6.9),(4.35,.18,-8.2),qs),R=rot('y',mix(0,24,qs))@rot('x',mix(8,-90,qs)));do=V(-2.75,0,-8.7);p=pe(idle(t,spine=(3+5*fim,0,0),head=(8+8*fim,0,0)),do,72,.75);q,_=dk(p,mixe(expr('feliz'),expr('triste'),rampa(x,.35,1.1)),tuple(do),72,t,fala=True,wind=.1)
    ap=1-.55*fim;return tela(J_(cv,q,k,es,*B,*fm),mix((-1.7,7.2,-25.5),(-2.4,9.4,-31.0),sm(x/(D-c2))),mix((-.2,4.4,-7),(-.2,5.6,-7),sm(x/(D-c2))),40,'cova_fria',[(-6,9,-16,1.35*ap,1.4*ap,1.7*ap,18),(6,8,-15,1.0*ap,1.05*ap,1.3*ap,17),(0,-3,0,.7,.8,1.1,12)],t=t,cen=(0,2,-7),ext=20,shake=.08*flash(x-.48,.3))
# ---------------------------------------------------------------- final dois
@unico
def poco_c():
    """o fundo do buraco: chao de pedra e a parede redonda em volta (raio 14)"""
    r=don.rng;m=M();chao(m,-15,15,-15,15,'#5c4c42',2.4,7,.18)
    for j in range(13):
        for i in range(30):
            a=2*math.pi*(i+.5*(j%2))/30
            if math.cos(a)>.30: continue
            R=14+r.uniform(-.25,.25);box(m,(R*math.sin(a),1.1+2.2*j,R*math.cos(a)),(2.95,2.12,1.5),'x',srgb('#6c5949')*r.uniform(.72,1.14),rot('y',math.degrees(a)))
    for i in range(22): a=r.uniform(0,6.28);R=r.uniform(8.5,12.5);rock(m,(R*math.sin(a),.05,R*math.cos(a)),r.uniform(.4,1.5),'#5a4840')
    return static(m)
def ajoelha(t,**k):
    """um joelho no chao, o outro pe na frente (medida do cavaleiro)"""
    p=idle(t,bob=-2.05,spine=(16,0,0),head=(20,0,0));p.update(k);_pisa(p,'L',(.85,0,1.15));p['thighR']=(6,0,0);p['shinR']=(97,0,0);p['footR']=(40,0,0);return p
def s_final_dois(u,D,t):
    e=em_('final-dois');c1=e('ele',1)-.10;br=motes(t,60,(0,6,0),(18,16,18),6,'#ff7a30',.07,2.2,2.6,.4)
    if u<c1:   # ele luta sozinho, e cansa
        h=e('pula');m_=e('machuca')-.12;sw=rampa(u,h-.12,h+.08);cs=rampa(u,m_,m_+.45);trm=.10*math.sin(t*22)*cs
        p1=stance(.8,spine=(10,34-58*sw,0),head=(2,-10+20*sw,0));p=pm(p1,ajoelha(t,spine=(24+2*math.sin(t*6),0,0),head=(24,0,0)),cs) if cs<1 else ajoelha(t,spine=(24+2*math.sin(t*6),0,0),head=(24,0,0))
        hr=mix(mix((-1.4,7.7,1.0),(.9,5.1,2.1),sw),(-.12,4.75,2.35),cs);hl=mix((1.6,5.4,1.7),(.30,4.35,2.35),cs);ex=mix(mix(V(-.5,1,-.4),V(1,-.10,.7),sw),V(.05,-1,.10),cs);k,Ik=kav(p,(0,0,0),-10,t,hand=(('R',hr),('L',hl)),maos='punho',espada='mao',eixo=tuple(ex),mao_='R',escudo=None)
        B=[comedor((-6.2,-.3,-2.5),(.75,.35,.5),t,0,6.6,1.),comedor((6.0,-.3,-3.0),(-.8,.30,.45),t,1,7.6,1.),comedor((.8,-.3,-7.5),(-.05,.35,1),t,2,9.5,1.1)];z=sm(u/c1)
        return tela(J_(poco_c(),k,*B,br,burst(V(3.0,5.8,2.2),u-h,34,'#ffe0a0',3,11,.13,.5),poeirao((0,0,.6),u-m_-.30,18,4,.13,1.0,'#9a8674',.6) if u>m_+.3 else None),mix((1.2,5.6,22.0),(.4,5.0,17.6),z),(0,5.6-.7*cs,0),44,'cova',[(0,3,-6,3.0,1.0,.36,15),(0,9,8,1.15,.85,.62,16),(-7,4,4,1.1,.45,.22,11)],t=t,cen=(0,5,0),ext=18,shake=.05+.22*flash(u-h,.3)+.16*flash(u-m_-.3,.3))
    # so a espada, com o elmo no cabo
    x=u-c1;kc=rampa(x,.15,1.15);o=V(-2.75,0,1.6);yw=48;p=pe(idle(t,spine=(5*kc,0,0),head=(5+13*kc,6,0)),o,yw,.75);SW=V(1.7,6.55,-.6);sb=max(0,u-e('últimas')+.05);PL=SW+V(-.2,2.2,1.2)+V(-.5*math.sin(sb*1.4),-.6+.75*sb+.20*sb*sb,.3*sb)
    if kc>.01: q,_=de_chapeu(p,mixe(expr('serio'),expr('triste'),kc),o,yw,t,kc,fala=True,wind=.06)
    else: q,_=dk(p,'serio',tuple(o),yw,t,fala=True,wind=.06)
    es=put(espadona(),SW,R=rot('z',4)@rot('x',180));el=put(elmo_c(),SW+V(.05,.55,0),R=rot('y',-22)@rot('x',14)@rot('z',7),s=ST);al=min(1,sb*2.5);lu=lum(put(elipso_l(),PL,s=.22),3.2) if sb>0 else None;ks=rampa(u,e('palavras'),D)
    return tela(J_(poco_c(),q,es,el,rocha_pe(),lu,brilhinho(PL,.55*al,(0,6,20)),motes(t,int(26*al),PL-V(0,1.2,0),(1.2,2.6,1.2),8,'#ffd98a',.05,-.6,2.2,.3) if al>.1 else None),mix((.6,6.0,21.0),(.3,6.6,18.6),sm(x/(D-c1)))+V(0,1.1*ks,0),V(-.55,6.0+1.2*ks,0),43,'cova_fria',[FILL(-6,9,9,1.6,17,(.62,.66,.80)),FILL(6,8,8,1.2,16,(.62,.66,.80)),(*PL,1.9*al,1.35*al,.65*al,9)],t=t,cen=(0,5,0),ext=18)
@unico
def elipso_l(): m=M();elipsoide(m,(0,0,0),(1,1,1),'x',srgb('#ffe2a0'),5,8,v=0);return static(m)
@unico
def rocha_pe(): m=M();[rock(m,(1.7+.9*math.sin(a),.0,-.6+.9*math.cos(a)),.45,'#6a584a') for a in(0,1.3,2.7,4.1,5.3)];return static(m)
# ---------------------------------------------------------------- final tres
@unico
def caminho_c():
    """a estrada que sai do acampamento para o sol"""
    m=M();r=don.rng
    for i in range(34): z=-3-2.6*i;x=1.6*math.sin(z*.05);box(m,(x+r.uniform(-.4,.4),.03,z),(r.uniform(2.6,3.8),.10,r.uniform(1.8,2.4)),'x',srgb('#9a7f62')*r.uniform(.8,1.12),rot('y',r.uniform(-9,9)))
    for i in range(12): s=1 if i%2 else -1;z=-6-6*i;x=1.6*math.sin(z*.05)+s*(4.6+r.uniform(0,1.2));h=r.uniform(1.6,4.6);box(m,(x,h/2,z),(1.2,h,1.2),'x',srgb('#7d6a5c')*r.uniform(.85,1.1),rot('y',r.uniform(0,90)))
    return static(m)
def s_final_tres(u,D,t):
    e=em_('final-tres');c1=e('parece')-.12;c2=e('parte')-.42;c3=e('encontra')-.05
    if u<c1:   # costas com costas
        T3=(e('gente'),e('junto')-.05,e('bem')-.12);S=[(-6.4,-1.0,(.8,.30,.35),6.4),(6.6,-1.6,(-.85,.28,.4),7.0),(1.2,-7.6,(-.1,.35,1),9.2)];B=[]
        for i,(x_,z_,d_,h_) in enumerate(S): v=min(1,max(0,(u-T3[i]-.05)/.45))**1.4;q=V(*d_);q=mix(q,V(q[0]*-1.2,-.12,.35),v);B.append(comedor((x_*(1+.12*v),-.3-1.6*v,z_),q,t,i,h_*(1-.62*v),1.,1-v,1-v))
        g=lambda i:rampa(u,T3[i]-.16,T3[i]+.04);s0,s1=g(0),g(1);fim=rampa(u,T3[2]+.15,T3[2]+.45);pd=stance(.8,spine=(6,-20+44*s0,0),head=(0,-18+20*fim,0));hl,bl=mix((-1.5,7.4,.6),(-.3,5.2,2.0),s0),mix((-.4,1,-.3),(-.9,.05,.75),s0);hl,bl=mix(hl,(-1.5,7.9,.6),fim),mix(bl,(-.15,1,.05),fim)
        q,_=dk(pd,'determinado' if fim<.5 else 'feliz',(-1.7,0,.4),-34,t,fala=False,wind=.7,sword=(tuple(hl),tuple(bl)));pk=stance(.8,spine=(6,22-46*s1,0),head=(0,14-14*fim,0));hr=mix(mix((-1.6,7.6,.9),(.4,5.4,2.2),s1),(-1.75,8.1,.5),fim);k,_=kav(pk,(1.8,0,-.2),30,t,hand=(('R',hr),('L',(2.0,5.0,1.2))),maos='punho',espada='mao',eixo=tuple(mix(mix((-.4,1,-.3),(.9,.05,.75),s1),(-.1,1,.1),fim)),mao_='R',escudo='braco')
        fl=sum(flash(u-q_,.28) for q_ in T3);return tela(J_(poco_c(),q,k,*B,*[burst(V(S[i][0]*.8,5.5,S[i][1]+1),u-T3[i],34,'#ffe6a8',3+i,12,.14,.5) for i in range(3)],motes(t,70,(0,6,0),(18,16,18),6,'#ffc85a',.07,2.2,2.6,.4)),mix((-2.4,3.4,21.5),(1.6,3.8,19.6),sm(u/c1)),(0,6.6,0),45,'cova',[(0,6,-9,4.6+3*fl,2.9+2*fl,1.1+fl,20),(0,9,9,1.2+1.6*fl,.95+1.3*fl,.6+.8*fl,17)],t=t,cen=(0,5,0),ext=18,shake=.05+.20*min(1,fl))
    fg=V(.0,0,4.6);SOLP=sol_branco((-14,22,-150),24,1.7,'#ffc978')
    if u<c2:   # o encontro
        ch=min(1,max(0,(u-c1-.55)/(c3-c1-.35)));kd=1.-(1-ch)**1.6;an=.02<ch<.97;fo=V(-10.2+6.85*kd,0,.9);en=e('entrega');gv=rampa(u,en-.30,en);sg=rampa(u,en+.28,en+.65);ab_=rampa(u,e('mãe')-.35,e('mãe')+.15);ko=V(3.25,0,.6);yf,yk=76,-74;M_=V(-.05,5.35,2.0)
        pf=walk(t*11,1.) if an else idle(t,spine=(6*gv,0,0),head=(4,0,0));hf=(('R',mix((-1.6,3.7,1.0),nk(pf,M_+V(-.70,0,.1),fo,yf,SF),gv*(1-sg))),('L',(1.6,3.7,1.0)));f,If=filha(pf,tuple(fo),yf,t,hand=hf,maos={'R':'pinca' if gv*(1-sg)>.2 else 'solta','L':'solta'},escudo='costas')
        vj=rampa(u,c1+.55,c1+1.0);pk=idle(t,spine=(4+8*ab_,0,0),head=(4+20*ab_*sg,-50*(1-vj)*(u<c3),0));pc=mix(M_,V(1.10,5.75,2.0),sg);k,Ik=kav(pk,ko,yk,t,hand=(('L',mix((1.7,3.7,1.0),nk(pk,pc+V(.35,-.1,.42),ko,yk),max(gv,sg))),('R',mix((-1.7,3.7,1.0),nk(pk,pc+V(.35,-.1,-.42),ko,yk),sg))),maos={'L':'pinca','R':'pinca'} if gv>.2 else 'solta')
        ct=put(carta(.95),(mix(If['mao']['R']+V(.30,.10,.05),M_,rampa(u,en-.15,en)) if u<en else pc),R=rot('y',mix(-10,-52,sg))@rot('x',-12)) if ch>.55 else None
        p=pe(idle(t,spine=(-2,0,0),head=(-4,-8 if u>c3 else 10,0)),(-.1,0,-6.6),0,.75);q,_=dk(p,'feliz',(-.1,0,-6.6),0,t,fala=u<c3,wind=.1,sem=('sword',));z=sm((u-c1)/(c2-c1))
        return tela(J_(forno(),caminho_c(),bacia(tuple(fg)),fogueira(t,.42,fg),q,f,k,ct,ceu_c(t,n=50),SOLP),mix((-.3,7.0,27.6),(.0,6.9,23.6),z),mix((-.1,5.9,0),(.0,5.9,.4),z),41,'aurora_c',[luzf(t,.42,fg+V(0,.6,1.6)),FILL(-5,9,15,1.2,18),FILL(5,8,14,1.0,17)],t=t)
    # a ultima aventura
    x=u-c2;w=rampa(x,.25,.55)*(1-rampa(x,1.25,1.55));go=max(0,x-1.35);zk=-4.2-4.0*min(go,.6)*go/.6 if go<.6 else -4.2-2.4-4.6*(go-.6);an=go>.05;yk=mix(12,180,rampa(x,1.05,1.65));p=walk(t*8,1.) if an else idle(t,head=(-4,0,0));wv=math.sin(t*9);xk=1.6*math.sin(zk*.05);k,_=kav(p,(xk,0,zk),yk,t,hand=(('R',mix((-1.7,3.7,1.0),(-2.1+.45*wv,8.0,.9),w)),),maos={'R':'aberta' if w>.3 else 'solta','L':'solta'},pulso={'R':((-.1+.25*wv,1,.1),(0,-.1,1))} if w>.5 else None)
    fo,do=V(3.5,0,7.0),V(-3.4,0,7.6);d2=rampa(x,.9,1.3)*(1-rampa(x,2.5,2.9));wd=math.sin(t*10);pf=idle(t,head=(2+8*rampa(x,2.2,2.8),0,0));f,_=filha(pf,tuple(fo),192,t,hand=(('L',(.45,5.0,2.0)),('R',(-.45,4.8,2.0))),maos='solta',escudo='costas');pd=pe(idle(t,head=(-3,-8,0)),do,170,.75);q,_=dk(pd,None,tuple(do),170,t,fala=False,wind=.35,sem=('sword',),hand=(('R',mix((-1.5,3.9,.8),(-1.75+.4*wd,7.7,.8),d2)),),maos={'R':'aberta' if d2>.3 else 'solta','L':'solta'});z=sm(x/(D-c2))
    return tela(J_(forno(),caminho_c(),k,f,q,ceu_c(t,(0,8,-10),60),SOLP),mix((.2,6.6,24.5),(.1,7.4,21.5),z),mix((0,6.2,-6),(-.2,7.0,-10),z),42,'aurora_c',[(0,8,-12,1.6,1.05,.5,24),FILL(0,9,17,.8,16)],t=t,cen=(0,5,0),ext=26)
# ---------------------------------------------------------------- praia
@unico
def praia_c():
    """o Lago de Cinzas: areia clara, e os troncos gigantes sumindo na nevoa. A agua vai a parte (agua_c)"""
    r=np.random.default_rng(12);m=M();c=srgb('#cfc8b6');X=np.linspace(-1,1,40);X=np.sign(X)*np.abs(X)**1.5*90;Z=np.concatenate([np.linspace(-26,-8,8),np.linspace(-6,30,22),np.linspace(34,90,8)]);y=lambda x,z:-1.9*min(1,max(0,(-7.5+1.6*math.sin(x*.12)-z)/9))+.10*math.sin(x*.5+z*.3)+r.uniform(-.05,.05)+.9*max(0,(abs(x)-22)/30)
    g=[[V(x,y(x,z)-.06,z) for z in Z] for x in X]
    for i in range(len(X)-1):
        for k in range(len(Z)-1): m.quad(g[i][k],g[i+1][k],g[i+1][k+1],g[i][k+1],c*(1+.04*math.sin(k*1.3+i*.7)),'x',v=.04)
    for x,z,q in((-26,-46,4.6),(20,-58,6.0),(48,-40,4.2),(-52,-78,7.5),(-4,-104,8.5),(66,-100,8.),(-88,-50,6.),(36,-130,9.),(-34,-140,9.)):
        k=srgb('#8f8876')*r.uniform(.9,1.1);lathe(m,[(-3,q*2.3),(1.5,q*1.75),(6,q*1.25),(18,q*1.02),(60,q*.92),(190,q*.86)],'x',k,(x,0,z),rot('y',r.uniform(0,360)),seg=11)
        for i in range(9): a=2*math.pi*i/9+r.uniform(-.2,.2);h=r.uniform(4,10);_raiz(m,[V(x+q*1.0*math.sin(a),h,z+q*1.0*math.cos(a)),V(x+q*1.7*math.sin(a),h*.4,z+q*1.7*math.cos(a)),V(x+q*2.6*math.sin(a),.4,z+q*2.6*math.cos(a)),V(x+q*3.4*math.sin(a),-2.5,z+q*3.4*math.cos(a))],q*.30,q*.12,k*.93,6,6)
    for i in range(16): x=r.uniform(-26,26);z=r.uniform(-6,20);abs(x)>7 and rock(m,(x,-.05,z),r.uniform(.3,1.1),'#b0a996')
    return static(m)
def agua_c(t): return put(lago(t*.35,-130,130,-190,2,'#8c9a98',None,30,34),(0,-.55,-9))
def nevoa_c(t,n=11):
    m=M();r=np.random.default_rng(3)
    for i in range(n): x=(r.uniform(-60,60)+t*r.uniform(.5,1.1)+60)%120-60;z=-16-7*i;w=r.uniform(9,18);h=r.uniform(.8,1.8);Y=r.uniform(.4,3.);m.quad(V(x-w,Y,z),V(x,Y-h,z),V(x+w,Y,z),V(x,Y+h,z),srgb('#d6d6cc'),'x',v=0)
    return static(m)
FO_P,FO_Y=V(-.55,0,-1.75),17   # onde ela esta ajoelhada
_dp=V(-.9535,0,.3015);R_PAI=np.array([np.cross(_dp,V(0,1,0)),_dp,V(0,1,0)]).T   # deitado de costas, com a cabeca para a esquerda e para a frente
def pai_deitado():
    p={'bob':0,'spine':(0,0,0),'head':(6,24,0),'thighL':(-4,0,6),'thighR':(-3,0,-9),'shinL':(9,0,0),'shinR':(5,0,0),'footL':(24,10,0),'footR':(20,-16,0)};return kav(p,V(.5,1.55,1.1)-_dp*6.3,0,0.,hand=(('L',(2.35,3.9,-.2)),('R',(-.55,4.5,2.35))),maos='solta',espada=None,escudo=None,R=R_PAI,cor=('#6f695f',.62))
def filha_joelho(t):
    p=ajoelha(t,spine=(22+.5*math.sin(t*1.1),0,0),head=(24,0,0));pt=V(.15,3.45,.75);return filha(p,tuple(FO_P),FO_Y,t,hand=(('L',nk(p,pt+V(.5,0,.1),FO_P,FO_Y,SF)),('R',nk(p,pt+V(-.45,0,.25),FO_P,FO_Y,SF))),maos='solta',espada=None,escudo='costas')
def praia_set(t): return J_(praia_c(),agua_c(t),nevoa_c(t),pai_deitado()[0],filha_joelho(t)[0],put(espadona(),(6.0,6.9,-1.6),R=rot('z',5)@rot('x',184)),put(escudo_c(),(-5.4,.35,-4.6),R=rot('x',-80)@rot('y',30)))
LP=lambda k=1.: [FILL(-8,10,14,.55*k,22,(.80,.82,.78)),FILL(8,9,12,.40*k,20,(.80,.82,.78))]
def s_praia(u,D,t):
    e=em_('praia');c1=e('tinha')-.30;c2=e('filha')-.42;s_=praia_set(t)
    if u<c1:   # ele chega e para
        f=min(1,u/2.2);an=f<1;o=V(2.5,0,20.5-5.0*sm(f));p=walk(t*6.2,.8*(1-f)+.02) if an else pm(walk(t*6.2,.02),pe(idle(t,spine=(3,0,0),head=(6,8,0)),o,190,.75),rampa(u,2.2,2.6));q,_=dk(p,None,tuple(o),190,t,fala=False,wind=.10);z=sm(u/c1);return tela(J_(s_,q),mix((-.2,9.4,35.5),(-.4,9.0,31.5),z),mix((-.2,6.2,0),(-.4,5.6,0),z),40,'ash',LP(),t=t,cen=(0,4,6),ext=26)
    if u<c2:   # de perto: a armadura no chao
        x=u-c1;z=sm(x/(c2-c1));return tela(s_,mix((-5.0,5.6,21.6),(-2.6,6.2,19.6),z),mix((-1.5,2.9,1.0),(-.9,3.5,.4),z),38,'ash',[FILL(-6,8,12,.6,16,(.80,.82,.78)),FILL(6,8,10,.45,14,(.80,.82,.78))],t=t,cen=(0,3,2),ext=20)
    x=u-c2;z=sm(x/(D-c2));kb=rampa(u,e('parar')-.1,e('parar')+.7);o=V(2.5,0,10.6);p=pe(idle(t,spine=(3+4*kb,0,0),head=(6+16*kb,10,0)),o,205,.75);q,_=dk(p,None,tuple(o),205,t,fala=False,wind=.08);return tela(J_(s_,q),mix((-.2,8.8,33.0),(.2,14.5,49.0),z),mix((0,5.4,0),(0,8.6,0),z),40,'ash',LP(),t=t,cen=(0,4,4),ext=26)
# ---------------------------------------------------------------- o pedido
def sepia(im,k): g=im.astype(np.float32);l=g@np.array([.30,.59,.11],np.float32);return np.clip(g*(1-k)+k*l[...,None]*np.array([1.10,.95,.72],np.float32),0,255).astype(np.uint8)
MEM=('portao','rampa','salao','brejo')
def memoria(i,k,t):
    """a mesma coisa quatro vezes: ele mostra o plano, e o Donecker passa correndo e resolve. i: qual das quatro; k: 0 a 1 dentro dela"""
    z0,cl,cen_,L,y0=((9,'sen',lambda:J_(patio_sen(),portao_c(.0)),[FILL(-5,8,20,1.0,17),FILL(5,7,18,.6,14)],0),(6,'sen',rampa_sen,[FILL(5,9,19,1.1,17),FILL(-5,9,18,.8,16)],0),(0,'anor',lambda:salao_anor(False),[FILL(-6,9,14,1.3,18,(.80,.74,.62)),FILL(6,8,13,.9,16,(.80,.74,.62))],0),(0,'brejo',lambda:J_(pantano_c(),put(lago(t,-50,50,-50,22,'#3f5420',None,30,34),(0,.0,0)),bolhas(t)),[FILL(-6,9,13,1.6,18,(.62,.70,.50)),FILL(6,8,12,1.2,16,(.62,.70,.50))],-1.6))[i]
    ds=(1,.72,.35,0)[i];ko=V(1.35,y0*1.5,z0);ky=-12;px=mix(8.6,-9.2,k);olha=float(np.clip(math.degrees(math.atan2(px-ko[0],5))-ky,-58,58));p=idle(t,spine=(4+9*(1-ds),0,0),head=(-2+24*(1-ds)*rampa(k,.45,.9)+6*(1-ds),olha*(.35+.65*ds),0));hr=mix((-1.55,4.6,2.1),(-1.95,8.2,.9),ds*(1-rampa(k,.62,.95)))
    q,Ik=kav(p,tuple(ko),ky,t,hand=(('L',(1.30,5.35-.9*(1-ds)*rampa(k,.5,1),2.35)),('R',hr)),maos={'L':'pinca','R':'apontar' if ds>.3 and k<.75 else 'solta'},pulso={'L':((-.2,.6,.6),(-.8,0,-.3)),**({'R':((-.1,1,.1),(.3,0,1))} if ds>.3 and k<.6 else {})},escudo=None);pp=put(papel_plano(.5),Ik['sp'](V(.45,5.75-.9*(1-ds)*rampa(k,.5,1),2.72)),R=rot('y',ky)@rot('x',-10),s=1.0)
    d,_=dk(dict(corre(t*19,1.),spine=(20,0,0)),mixe(expr('feliz'),expr('determinado'),i/3),(px,y0*.35,z0+4.4),-82,t,wind=1.2,back=.7,fala=False);es=poeirao((px+1.2,y0*.35+.1,z0+4.4),.32,9,int(t*12)%50,.13,1.0,'#8fa06a' if i==3 else '#b8a27c',1.0)
    return sepia(tela(J_(cen_(),q,pp,d,es),(-.1,6.6+.3*y0,z0+25.5-.8*k),(0,5.9+.3*y0,z0),41,cl,L,t=t,cen=(0,6,z0),ext=26),.55)
def s_o_pedido(u,D,t):
    e=em_('o-pedido');c1=e('mas')-.14;c2=e('veio')-.30;c3=e('sabe')-.18;c4=e('próxima')-1.02;c5=e('pediu',1)-.38;c6=e('ouvi')-.62;CZ_=[FILL(-6,9,20,.62,18,(.82,.82,.76)),FILL(6,8,20,.50,16,(.82,.82,.76))]
    if u<c2:   # na areia: um papel dobrado
        s_=praia_set(t);o,yw=V(-1.9,0,10.4),20;ch=V(-2.75,.10,13.2)
        if u<c1:
            pg=rampa(u,.30,.80);le=rampa(u,.98,1.50);p=agachado(t,spine=(26-14*le,0,0),head=(16-4*le,8,0));W0=None;pa=mix(ch,V(-1.35,4.35,12.75),le);q,_=dk(p,None,tuple(o),yw,t,fala=True,wind=.08,hand=(('R',mix((-1.4,3.8,1.4),no_tronco(p,pa+V(-.35,.25,-.15),tuple(o),yw),pg)),('L',mix((1.3,3.5,1.5),no_tronco(p,pa+V(.45,.0,-.15),tuple(o),yw),le))),maos={'R':'pinca','L':'pinca' if le>.5 else 'solta'})
            z=sm(u/c1);return tela(J_(s_,q,put(papel_plano(0.),pa,R=rot('y',yw+180)@rot('x',mix(-80,-28,le))@rot('z',mix(18,4,le)),s=mix(.95,1.0,le)),poeirao(ch,u-.95,9,4,.07,.9,'#cfc8b6',1.6) if u>.95 else None),mix((.9,5.4,28.6),(.4,5.4,26.2),z),mix((-1.0,3.0,8),(-1.0,3.4,8),z),38,'ash',CZ_,t=t,cen=(0,4,8),ext=22)
        aj=rampa(u,e('ajuda')-.55,e('ajuda')-.1);p=pe(idle(t,spine=(6+3*aj,0,0),head=(16+8*aj,-26*rampa(u,c1+.1,c1+.6)*(1-aj),0)),o,yw,.75);q,W=dk(p,None,tuple(o),yw,t,fala=True,wind=.08,hand=(('R',mix((-.75,5.0,2.0),(-.95,4.75,2.0),aj)),('L',mix((1.35,4.1,1.3),(.95,4.75,2.0),aj))),maos={'R':'aberta' if aj>.4 else 'pinca','L':'aberta' if aj>.4 else 'solta'},pulso={'R':((.25,.15,1),(.1,1,-.35)),'L':((-.25,.15,1),(-.1,1,-.35))} if aj>.4 else None)
        pp=W['spine'][0]@V(-.62,5.22,2.45)+W['spine'][1];z=sm((u-c1)/(c2-c1));return tela(J_(s_,q,put(papel_plano(0.),pp,R=rot('y',yw+180)@rot('x',mix(-24,-82,aj)),s=.85)),mix((.2,7.6,26.2),(-.6,7.9,23.8),z),mix((-1.5,5.0,10),(-1.7,5.1,10),z),36,'ash',CZ_,t=t,cen=(0,4,8),ext=22)
    if u<c3:   # as quatro vezes
        k=(u-c2)/(c3-c2)*4;i=min(3,int(k));return memoria(i,k-i,t)
    if u<c5:   # o dia dos tres cavaleiros
        ko,ky,do,dy=V(-2.55,0,0),46,V(2.65,0,.5),-30;co=rampa(u,c4+.05,c4+.45);of=rampa(u,e('chance')-.75,e('chance')-.25);ab=rampa(u,e('plano')-.1,e('plano')+.4);sai=rampa(u,e('plano')-.55,e('plano')-.25);L=[]
        for i,(X,Z,yw) in enumerate(((-4.6,-8,60),(4.4,-9.5,-40),(-.2,-14,10))): L.append(prata(fallpose(1.),(X,.55,Z),yw,i,espada=('R',(-.6,.5,.2)))[0])
        pk=idle(t,spine=(5+7*of,0,0),head=(6+16*ab,-12,0));cr=(-.05,5.35,2.45);hr=mix(mix((-1.6,4.4,1.2),cr,co),(-.62,5.45,3.05),of);hl=mix((1.35,4.6,1.7),(.62,5.45,3.05),of);k,Ik=kav(pk,tuple(ko),ky,t,hand=(('R',tuple(hr)),('L',tuple(hl))),maos={'R':'aberta' if co>.4 and of<.3 else 'pinca' if of>.3 else 'solta','L':'pinca'},pulso={'R':((.75,.65,.1),(0,-.1,-1))} if co>.5 and of<.3 else None,escudo='costas');pp=put(papel_plano(0.),Ik['sp'](mix(V(1.20,4.95,2.05),V(0,5.75,3.25),of)),R=Ik['Rs']@rot('x',-14)@rot('z',8*(1-of)),s=1.15)
        w=max(0,u-(e('plano')-.25));an=w>0;do=do+V(6.4*w,0,3.0*w);dy=mix(dy,66,sai);p=walk(t*8.6,1.) if an else pe(idle(t,spine=(3,0,-2),head=(10,-16+10*math.sin(t*1.6),0)),do,dy,.78);gi=8*math.sin(t*2.4);hl_,bl_=mix(V(-.55,4.9,2.0),V(-1.05,5.7,1.0),sai),mix(V(.62,.95,.10),V(-.22,1,-.35),sai);q,_=dk(p,None if u<c4+.6 else 'confiante',tuple(do),dy,t,fala=True,wind=.15+.5*an,sword=(tuple(hl_),tuple(bl_)))
        z=sm((u-c3)/(c4-c3)) if u<c4 else sm((u-c4)/(c5-c4));eye,at,f=((mix((.6,9.6,29.0),(.3,9.0,26.6),z),(0,5.2,-2),40) if u<c4 else (mix((.9,6.9,22.4),(.1,6.8,19.4),z),mix((.1,5.8,0),(-.55,5.8,.2),z),41));return tela(J_(salao_anor(False),*L,k,pp,q,motes(t,40,(0,8,2),(20,16,20),4,'#ffe9b8',.05,.3,1.2,.5)),eye,at,f,'anor',[FILL(-6,9,14,1.35,18,(.80,.74,.62)),FILL(6,8,13,.95,16,(.80,.74,.62))],t=t,cen=(0,6,0),ext=26)
    o=V(0,0,11.0);s_=praia_c();ab=.5+.5*rampa(u,e('pediu',1)-.1,e('pediu',1)+.45)
    if u<c6:   # o papel aberto nas maos dele: na outra dobra, os dois juntos
        ab=ab if u>c5+.12 else .5;x=u-c5;p=pe(idle(t,spine=(8,0,0),head=(-30,0,0)),o,0,.75);C=V(0,5.15,3.05);z=sm(x/(c6-c5));q,W=dk(p,'triste',tuple(o),0,t,fala=False,wind=.05,sem=('hat',),hand=(('L',(1.02,4.95,2.05)),('R',(-1.02,4.95,2.05))),maos='pinca');cp=W['spine'][0]@C+W['spine'][1]
        ci=q[0].mean(1);v_=ci[:,2]>o[2]+1.62;q=(q[0][v_],q[1][v_],q[2][v_])   # visto pelos olhos dele: so as maos entram
        P=put(papel_plano(ab),cp,R=rot('y',180)@rot('x',-46),s=1.18);n=rot('y',180)@rot('x',-46)@V(0,0,1);return tela(J_(s_,q,P),cp+n*(4.7-.4*z)+V(0,.1,0),cp+V(0,-.95,-.45),50,'ash',[(*(cp+n*3+V(0,2.5,0)),.75,.74,.66,8)],t=t,cen=(0,4,11),ext=14)
    x=u-c6;z=sm(x/(D-c6));bx=rampa(x,.35,1.0);p=pe(idle(t,spine=(8+2*bx,0,0),head=(16+4*bx,0,0)),o,8,.75);q,W=dk(p,mixe(expr('triste'),expr('triste',pal=.12,olho=.9),bx),tuple(o),8,t,fala=True,wind=.06,hand=(('L',(.98,4.75-.1*bx,2.05)),('R',(-.98,4.75-.1*bx,2.05))),maos='pinca');cp=W['spine'][0]@V(0,5.0-.1*bx,2.75)+W['spine'][1]
    return tela(J_(praia_set(t),q,put(papel_plano(1.),cp,R=W['spine'][0]@rot('y',180)@rot('x',-40),s=1.12)),mix((1.0,5.6,22.6),(.7,5.7,20.8),z),mix((.1,6.2,11),(.1,6.5,11),z),37,'ash',CZ_,t=t,cen=(0,4,9),ext=22)
# ---------------------------------------------------------------- premio
@unico
def laje_():
    """placa de titanita: pedra lisa, verde-acinzentada, com um desenho antigo riscado em dourado"""
    r=don.rng;m=M();c=srgb('#6f8478')
    for x,y,w,h in((0,.0,1.5,2.2),(-.62,.95,.5,.5),(.55,-1.0,.6,.4)): box(m,(x,y,0),(w,h,.34),'x',c*r.uniform(.92,1.06),rot('z',r.uniform(-4,4)))
    l=M();P=[(0,.86),(0,-.86)],[(-.42,.52),(.42,.52)],[(-.42,.52),(-.42,.05)],[(.42,.52),(.42,.05)],[(0,-.12),(-.40,-.80)],[(0,-.12),(.40,-.80)],[(-.28,-.42),(.28,-.42)]
    for a,b in P:
        a,b=V(*a,.185),V(*b,.185);d=b-a;n=np.linalg.norm(d);[box(l,(a+b)/2*V(1,1,s),(.10,n+.08,.03),'x',srgb('#ffcf6a'),align(Y_,d)) for s in(1,-1)]
    for s in(1,-1): lathe(l,[(0,.21),(.03,.21)],'x',srgb('#ffcf6a'),(0,.92,.17*s),rot('x',90*s),seg=9)
    return static(m),static(l)
def laje(p,R=None,s=.62,k=1.): a,b=laje_();return J_(*[put(q,p,R=np.eye(3) if R is None else R,s=s) for q in(a,lum(b,.5+1.1*k))])
def s_premio(u,D,t):
    e=em_('premio');c1=e('você')-.10;c2=e('eu')-.14;c3=e('pra')-.16;c5=D-1.62;CZ_=[FILL(-6,9,20,.62,18,(.82,.82,.76)),FILL(6,8,20,.50,16,(.82,.82,.76))];h=e('ganha')+.18
    if u<c1:   # um brilho desce
        o,yw=V(-3.3,0,12.6),148;k=sm((u-.55)/(c1-.55)) if u>.55 else 0;PL=V(.2+.5*math.sin(u*1.7),mix(21,9.6,k),10.5);ol=rampa(u,.7,1.3);p=pe(idle(t,spine=(4-7*ol,0,0),head=(12-34*ol,8,0)),o,yw,.75);q,_=dk(p,None,tuple(o),yw,t,fala=True,wind=.08);z=sm(u/c1)
        return tela(J_(praia_set(t),q,laje(PL,rot('y',t*80)@rot('z',14),.55),brilhinho(PL,.55,(1,8,34),.8),motes(t,34,PL+V(0,1.6,0),(1.4,4.4,1.4),6,'#ffd27a',.05,-1.0,2.4,.3)),mix((.4,7.4,33.0),(.2,7.6,30.0),z),mix((-.2,6.6,8),(-.3,6.9,9),z),40,'ash',[*LP(),(*(PL+V(0,0,1.4)),1.5,1.05,.45,10)],t=t,cen=(0,4,8),ext=26)
    if u<c2:   # e cai na mao dele
        o,yw=V(0,0,11.0),10;f=min(1,max(0,(u-c1)/(h-c1)));p=pe(idle(t,spine=(5,0,0),head=(-14+34*rampa(u,h-.1,h+.3),4,0)),o,yw,.75);q,W=dk(p,None,tuple(o),yw,t,fala=True,wind=.08,hand=(('L',(.62,5.15-.12*flash(u-h,.3),2.15)),('R',(-.55,4.75,2.0))),maos='aberta',pulso={'L':((-.55,.05,.9),(0,1,-.1)),'R':((.55,.05,.9),(0,1,-.1))});cp=W['spine'][0]@V(.15,6.15,2.62)+W['spine'][1];PL=cp+V(0,5.2*(1-f*f)+.05*math.sin(t*2)*(f>=1),0);rr=rampa(u,e('raras')-.15,e('raras')+.15)*(1-.5*rampa(u,e('raras')+.3,e('raras')+.9));z=sm((u-c1)/(c2-c1));eye=mix((1.0,6.6,25.4),(.4,6.8,23.0),z)
        return tela(J_(praia_set(t),q,laje(PL,rot('y',yw+mix(300,0,f)+22*math.sin((u-h)*1.1)*(f>=1))@rot('x',-8),.60,1+rr),brilhinho(PL+V(.25,.5,.3),.45+.45*rr,eye,.40+.30*rr),burst(PL,u-h,30,'#ffd27a',3,7,.09,.7) if u>h else None,motes(t,30,PL,(2.0,2.6,1.6),6,'#ffd27a',.045,.5,2.0,.3)),eye,mix((.05,5.7,11),(.05,5.9,11),z),35,'ash',[*CZ_,(*(PL+V(0,.2,1.0)),1.0+.9*rr,.72+.6*rr,.30+.25*rr,7)],t=t,cen=(0,4,9),ext=22)
    if u<c3:   # ele larga na areia
        x=u-c2;o,yw=V(-1.55,0,9.2),28;ds=rampa(x,.12,.62);so=rampa(x,.60,.90);le=rampa(x,1.05,1.45);sp_=V(1.35,1.22,12.5);sg=V(.45,2.85,11.75);cd=min(1,max(0,(x-.62)/.20))**2;p=pm(pe(idle(t,spine=(8,0,0),head=(14,0,0)),o,yw,.75),agachado(t,spine=(26,0,0),head=(10,6,0)),ds*(1-.0*le));p['head']=(mix(12,-6,le),mix(6,14,le),0);PL=mix(mix(V(-.55,5.2,11.6),sg,ds),sp_,cd);q,W=dk(p,'triste' if le<.5 else 'determinado',tuple(o),yw,t,fala=True,wind=.08,hand=(('L',mix(no_tronco(p,PL+V(.15,-.1,-.55),tuple(o),yw),(1.4,4.4,1.5),so)),('R',mix((-1.3,3.9,1.4),(-1.4,4.2,1.4),so))),maos={'L':'segurar' if so<.5 else 'solta','R':'solta'})
        eye=mix((2.4,4.0,26.6),(2.0,4.1,25.0),sm(x/(c3-c2)));return tela(J_(praia_set(t),q,laje(PL,rot('y',18)@rot('x',-12*cd),.60),brilhinho(PL+V(.2,.5,.3),.5,eye,.45),poeirao(V(1.35,.05,12.7),x-.72,9,4,.045,.9,'#cfc8b6',1.6) if x>.80 else None),eye,(-.1,3.9,9),40,'ash',[*CZ_,(*(PL+V(0,.3,1.2)),1.0,.72,.30,7)],t=t,cen=(0,4,9),ext=22)
    if u<c5:   # e corre de volta: a praia, a rampa, o patio
        k=(u-c3)/(c5-c3)*3;i=min(2,int(k));f=k-i;p=corre(t*17,1.);p['spine']=(18,0,0)
        if i==0: o=V(mix(-1.55,-1.2,f),0,mix(9.2,21.0,f));q,_=dk(p,None,tuple(o),-6,t,fala=True,wind=1.1,back=.6);return tela(J_(praia_set(t),q,laje((1.35,1.22,12.5),rot('y',18)@rot('x',-12),.60),poeirao(o-V(0,0,1.2),.32,9,int(t*12)%50,.12,1.0,'#cfc8b6',1.)),(.2,6.0,38.5),mix((-.1,5.4,8),(-1.0,5.8,14),sm(f)),40,'ash',[FILL(-4,9,o[2]+12,.62,18,(.82,.82,.76)),FILL(5,8,o[2]+11,.45,16,(.82,.82,.76))],t=t,cen=tuple(o*V(1,0,1)+V(0,4,0)),ext=22)
        if i==1:
            z=mix(5.,-15.,f);y=max(0,2-z)*INC;o=V(-.6+.6*f,y,z);q,_=dk(p,'determinado',tuple(o),180,t,fala=False,wind=1.1,back=.6);return tela(J_(rampa_sen(),q,poeirao(o+V(0,.1,1.4),.32,9,int(t*12)%50,.13,1.0,'#b8a27c',1.)),(.9,y*.75+6.8,z+17.5),(.1,y+5.6,z),43,'sen',[FILL(4,y+9,z+12,1.1,17),FILL(-5,y+9,z+9,.9,15)],t=t,cen=tuple(o+V(0,5,0)),ext=26)
        z=mix(38,21,f);o=V(mix(-2.9,-2.4,f),0,z);q,_=dk(p,'determinado',tuple(o),176,t,fala=False,wind=1.1,back=.6);kk,_=k_sentado(t,KO,KY);return tela(J_(patio_sen(),portao_c(),arma_no_degrau(),kk,q,poeirao(o+V(0,.1,1.4),.32,9,int(t*12)%50,.13,1.0,'#b8a27c',1.)),(-.5,7.6,z+19.5),(-.2,6.0,z-10),41,'sen',[*luz_p(),FILL(-3,8,z+12,.9,15)],t=t,cen=(0,5,mix(20,12,f)),ext=34)
    # o mesmo quadro do comeco
    x=u-c5;VOZ['pisca']=0 if x>1. else VOZ['pisca']   # sem piscada na emenda do laco
    ch=min(1,x/.80);b=rampa(x,.72,1.16);o=mix(V(-9.6,0,10.4),AO,1-(1-ch)**1.35);yw=mix(96,AY,b);p=corre(t*17,1.) if ch<.93 else walk(t*9,1-b);p=pm(p,oferece(t),b) if b<1 else oferece(t);A,_=dk(p,mixe(expr('determinado'),expr('feliz'),rampa(x,.6,1.1)),tuple(o),yw,t,fala=False,hand=(('L',mix((1.2,5.4,1.9),MAO_A,b)),),maos={'L':'aberta' if b>.3 else 'solta','R':'solta'},pulso={'L':((.10,.12,1),(.25,1,-.10))} if b>.5 else None,wind=mix(.9,.18,b),back=.6*(1-b));k,_=k_sentado(t,KO,KY)
    return tela(J_(patio_sen(),portao_c(),arma_no_degrau(),k,A,motes(t,40,(0,7,8),(22,14,16),4,'#e8d8b0',.05,.35,.8,.6)),CAM_P[0]+V(0,0,1.1*(1-rampa(x,.2,1.5))),CAM_P[1],CAM_P[2],'sen',luz_p(),t=t,cen=(0,6,6),ext=26)
#CENAS
SC={'portao-dois':s_portao,'quatro-vezes':s_quatro,'tres-portas':s_portas,'cebola':s_cebola,'espera':s_espera,'pedras':s_pedras,'plano':s_plano,'fogueira':s_fogueira,'pegadas':s_pegadas,'buraco':s_buraco,'final-um':s_final_um,'final-dois':s_final_dois,'final-tres':s_final_tres,'praia':s_praia,'o-pedido':s_o_pedido,'premio':s_premio}
EMO={'portao-dois':'feliz bravo bravo','quatro-vezes':'feliz serio triste','tres-portas':'serio triste','cebola':'confiante ironico feliz feliz','espera':'ironico serio curioso ironico confiante','pedras':'surpreso confiante','plano':'serio curioso confiante','fogueira':'feliz feliz triste','pegadas':'serio serio triste','buraco':'medo curioso surpreso triste','final-um':'serio confiante triste','final-dois':'serio triste','final-tres':'determinado feliz feliz feliz','praia':'serio triste triste','o-pedido':'triste triste triste triste triste confiante confiante triste triste','premio':'serio serio determinado'}
# ---------------------------------------------------------------- textos na tela
CLARO,OURO_T,FOGO_T=(255,240,214),(255,206,92),(255,122,44)
def cabe(txt,s,larg=960): return min(s,s*larg*pecas.W/1080/max(1,CZ(s).getlength(txt)))
def titulos(a,name,u,D,t):
    b=lambda tx,cy,tam,x,cor,al,e0=.12:np.clip(bate(a.astype(np.float32),tx,cy,tam,x,cor,al,.16,e0),0,255).astype(np.uint8)
    e=em_(name)
    if name=='portao-dois':
        h=e('não')-.02
        if u>=h: return b('NÃO AJUDA!',270,cabe('NÃO AJUDA!',230,940),u-h,FOGO_T,1-rampa(u,D-.22,D-.04),.16)
    if name=='tres-portas':
        h=e('três')-.03;f=e('nenhum')-.15
        if h<=u<f: return b('3 FINAIS',270,cabe('3 FINAIS',230,860),u-h,OURO_T,1-rampa(u,f-.16,f),.16)
    if name=='cebola':
        h=e('siegmeyer')-.03;f=e('dark')-.10;h2=e('dark')-.05;f2=e('todo')-.10
        if h<=u<f: return b('SIEGMEYER',270,cabe('SIEGMEYER',220,900),u-h,OURO_T,1-rampa(u,f-.12,f),.16)
        if h2<=u<f2: return b('DARK SOULS',270,cabe('DARK SOULS',210,900),u-h2,CLARO,1-rampa(u,f2-.16,f2))
    if name=='buraco':
        h=e('gritando')+.04;f=e('pela')-.14
        if h<=u<f: return b('SIEGMEYER!',290,cabe('SIEGMEYER!',240,860),u-h,FOGO_T,1-rampa(u,f-.14,f),.22)
    return a
# ---------------------------------------------------------------- sons
CORTE=.35
P_=lambda n,a,passo=.34,v=.30,s='3d/bota_pisa':[(s,a+passo*i,v) for i in range(n)]
def _ev_portao(d):
    h=em('portao-dois','não')-.04;return [('3d/vento',0,.24,d),('3d/rangido',.05,.24,.6),*P_(3,h-.60,.20,.42),('3d/toc',h+.02,.85),('impact',h,.80),('whoosh',h+.05,.55),('3d/tomba',h+.44,.70),('3d/lata',h+.94,.55),('3d/ronquinho',h+1.55,.55,1.2)]
def _ev_quatro(d):
    e=em_('quatro-vezes');return [('3d/vento',0,.16,2.6),('3d/lata',.55,.42),*[('3d/toc',e('quatro')-.04+.16*i,.34) for i in range(4)],('3d/arrasta',e('fiz')-.05,.20,.6),('3d/duvida',e('errado')-.2,.30)]
def _ev_portas(d):
    e=em_('tres-portas');h=e('três');return [('3d/porta',h-.1,.70),('3d/porta',h+.22,.65),('3d/porta',h+.54,.60),('3d/golpe_luz',h,.42,.8),('3d/sopro',e('nenhum')-.1,.34,.9),('3d/rangido',d-.9,.40,.8)]
def _ev_cebola(d):
    e=em_('cebola');return [('impact',e('siegmeyer')-.05,.62),('3d/lata',e('siegmeyer'),.40),('3d/passo_gigante',e('dark')-.08,.50),('3d/plim',e('cavaleiro')+.1,.50),('3d/arrasta',e('olha')-.1,.26,1.2),('3d/lata',e('rir')-.05,.34),('3d/ronquinho',e('cochilar')-.05,.50,.9),('blade',e('aventura')-.55,.48),('3d/sininho',e('aventura')-.1,.40)]
def _ev_espera(d):
    e=em_('espera');return [('3d/vento',0,.26,5.),('3d/corrente',e('portão')-.2,.44,.8),('3d/tomba',e('senta')+.05,.45),('3d/tique',e('pensa')+.1,.45),('3d/tique',e('pensa')+.6,.38),('3d/ronco',e('dorme')-.1,.50,1.3),('3d/sino_longe',e('fui')+.55,.60,1.8),('3d/corrente',e('jeito')-.2,.62,1.2),('3d/rangido',e('abrir')-.7,.60,1.1)]
def _ev_pedras(d):
    e=em_('pedras');h=e('eu')-.12+.74;return [('3d/tomba',0,.42),('3d/blocos',.2,.55,2.4),('3d/passo_gigante',2.02,.80),('3d/passo_gigante',3.26,.85),('3d/blocos',2.4,.55,1.4),('3d/rangido',h-.70,.60,.6),('3d/toc',h-.36,.62),('impact',h,.72),('3d/blocos',h+.05,.55,1.2)]
def _ev_plano(d):
    e=em_('plano');ev=e('eu')-.12;return [('3d/lata',.25,.42),('3d/passo_gigante',.10,.46),('blade',e('prata')-.15,.46),('3d/pagina',e('bolando')-.35,.62),('3d/pagina',e('terminou')-.75,.42),*[x for i in range(3) for x in (('blade',ev+.08+.34*i,.60),('3d/lata',ev+.42+.34*i,.55))],('3d/pagina',d-.90,.40)]
def _ev_fogueira(d):
    e=em_('fogueira');c1=e('preso')-.4;return [('3d/plim',e('anel')-.1,.52),('3d/pagina',e('milagre')-.2,.50),('3d/lata',e('escudo')-.1,.55),('3d/grilos',c1,.26,d-c1),('3d/tchibum',c1+.05,.26,.7),('3d/petalas_',e('pedir')-.9,.24,.8)]
def _ev_pegadas(d):
    e=em_('pegadas');return [('3d/vento',0,.28,d),*P_(9,.10,.38,.34,'3d/bota_pisa'),('3d/rangido',e('filha')-.3,.22,.5),('3d/passo_gigante',e('com')+.90,.42),('3d/pagina',e('recado')-.45,.46),*P_(4,e('mãe'),.36,.28)]
def _ev_buraco(d):
    e=em_('buraco');c2=e('pulou')-.12;g=e('gritando');return [*P_(4,.15,.40,.30),('3d/ruir',e('monstros')-.5,.55,1.2),('3d/rosnado',e('monstros')-.25,.70,1.3),('3d/plim',e('ideia')-.15,.46),('3d/toc',e('eu')+.05,.50),('blade',c2+.05,.62),('whoosh',c2+.42,.70),('3d/vento',g-.2,.50,2.0),('impact',g+.04,.60),('3d/coracao',e('pela')+.1,.60,2.4),('blade',e('pela')+.3,.38),('blade',e('pela')+1.0,.34)]
def _ev_final_um(d):
    e=em_('final-um');c1=e('se')-.12;h=e('acabo')+.28;c2=e('mas')-.12;return [('3d/porta',.55,.66),('3d/golpe_luz',.75,.38,.7),('blade',h-.05,.70),('impact',h,.55),('3d/tomba',c2+.55,.55),('3d/lata',c2+.48,.50),('3d/vento',c2,.24,d-c2)]
def _ev_final_dois(d):
    e=em_('final-dois');h=e('pula');c1=e('ele',1)-.10;return [('3d/rosnado',0,.50,1.2),('blade',h-.05,.70),('3d/lata',e('machuca')+.20,.62),('3d/apaga',c1-.05,.50),('3d/vento',c1,.22,d-c1),('3d/sininho',e('últimas'),.26)]
def _ev_final_tres(d):
    e=em_('final-tres');T3=(e('gente'),e('junto')-.05,e('bem')-.12);return [*[x for q in T3 for x in (('blade',q-.05,.66),('3d/golpe_luz',q,.30,.4))],*P_(5,e('feliz')+.3,.18,.34),('3d/pagina',e('entrega')-.1,.50),('3d/sininho',e('mãe')-.1,.30),*P_(6,e('parte')+1.1,.38,.28)]
def _ev_praia(d): return [('3d/vento',0,.30,6.),('3d/vento',6.,.30,d-6.),*P_(5,.15,.46,.26,'3d/pe_descalco'),('3d/apaga',em('praia','tinha')-.35,.24)]
def _ev_pedido(d):
    e=em_('o-pedido');c2=e('veio')-.30;c3=e('sabe')-.18;q=(c3-c2)/4;pl=e('plano');return [('3d/vento',0,.26,c2),('3d/pagina',.95,.50),*[x for i in range(4) for x in (('whoosh',c2+q*(i+.35),.40-.05*i),)],*[x for i in range(4) for x in P_(3,c2+q*i+.1,.22,.30)],('blade',c3+.4,.26),('3d/pagina',e('chance')-.6,.50),*P_(4,pl-.2,.33,.36),('3d/vento',e('pediu',1)-.38,.28,d-e('pediu',1)+.38),('3d/pagina',e('pediu',1)-.05,.66)]
def _ev_premio(d):
    e=em_('premio');h=e('ganha')+.18;c3=e('pra')-.16;return [('3d/vento',0,.26,c3),('3d/luz_desce',.6,.42),('3d/plim',h,.60),('3d/golpe_luz',e('raras')-.1,.36,.8),('3d/toc',e('eu')-.14+.80,.46),*P_(9,c3+.05,.36,.42),('3d/rangido',d-1.4,.24,.6),('3d/vento',c3,.24,d-c3)]
EV={'portao-dois':_ev_portao,'quatro-vezes':_ev_quatro,'tres-portas':_ev_portas,'cebola':_ev_cebola,'espera':_ev_espera,'pedras':_ev_pedras,'plano':_ev_plano,'fogueira':_ev_fogueira,'pegadas':_ev_pegadas,'buraco':_ev_buraco,'final-um':_ev_final_um,'final-dois':_ev_final_dois,'final-tres':_ev_final_tres,'praia':_ev_praia,'o-pedido':_ev_pedido,'premio':_ev_premio}
def curvas(S,tot):
    """trilha leve nas quatro ajudas; piano na filha e do luto ate o fim; some no salto e na praia; o fim volta ao volume do comeco"""
    a=lambda c,*k:S[c][0]+em(c,*k);f=lambda c:S[c][0];z=lambda c:sum(S[c])
    T=[(0,.42),(a('portao-dois','não')-.08,.44),(a('portao-dois','não'),.06),(a('portao-dois','não')+.45,.48),(f('quatro-vezes')+.5,.30),(a('quatro-vezes','errado')-.2,.12),(f('tres-portas')+.3,.26),(a('tres-portas','nenhum'),.12),(f('cebola')+.3,.34),(a('cebola','olha'),.40),(z('cebola'),.32),(f('espera')+.5,.26),(z('espera')-.3,.34),(f('pedras')+.4,.42),(z('pedras'),.36),(f('plano')+.4,.30),(z('plano')-.3,.36),(f('fogueira')+.4,.26),(a('fogueira','quarta')-.2,.14),(z('fogueira')-.3,.0),(f('buraco')+.2,.0),(a('buraco','monstros'),.36),(a('buraco','ideia'),.28),(a('buraco','pulou')-.1,.50),(a('buraco','pela')-.1,.52),(a('buraco','pela')+.5,.20),(f('final-um')+.4,.24),(a('final-um','mas')-.1,.18),(a('final-um','mas')+.5,.08),(f('final-dois')+.1,.30),(a('final-dois','morre')-.2,.04),(f('final-tres')+.2,.42),(a('final-tres','final'),.46),(z('final-tres')-.5,.36),(f('praia')+.1,.0),(tot-4.6,.0),(tot-1.2,.36),(tot-.04,.42)]
    return sorted(T,key=lambda k:k[0]),[(0,0),(tot,0)],[(p,p+14.6,[(0,.34),(3.,.38),(12.,.36),(14.6,.0)]) for p in(f('pegadas')-.1,f('praia')+.3,f('praia')+15.2,f('o-pedido')+19.4)],.03
MOMENTO={
 'portao-dois':dict(não='outro Donecker tapa a boca dele',não_2='o chapéu cai no elmo',ajuda_2='o cavaleiro cochila'),
 'quatro-vezes':dict(virou='corte: fogem da pedra',amigo='corte: brinde na fogueira',mundo='corte: cochilam encostados',eu='corte: a parede',quatro='os quatro riscos, um por um',demorei='a mão sobe com o giz',fiz='a mão treme e ele abaixa a cabeça',errado='a trilha some'),
 'tres-portas':dict(três='as portas abrem, uma por uma',nenhum='corte: a casa longe, de janela acesa',casa='a luz da janela se apaga'),
 'cebola':dict(siegmeyer='pose de herói no pedestal',dark='batida grave',todo='corte: o Donecker ao lado dele',cavaleiro='a cebola ao lado do elmo',olha='o giro da armadura',quase='corte: o corredor das lâminas',só='corte: os dois na fogueira',rir='ele ri',cochilar='corte: cochila no ombro',viver='corte: a aventura',aventura='corte: os dois com a espada erguida'),
 'espera':dict(primeiro='ele para de empurrar o portão',portão='corte: o portão',senta='senta no degrau',pensa='a cabeça balança, pensando',dorme='a teia de aranha',fui='corte: o sino',jeito='corte: o portão sobe',abrir='o rangido do portão'),
 'pedras':dict(gigantes='a pedra passa raspando',eu='corte: a alavanca',pedras_2='a pedra desvia'),
 'plano':dict(prata='os três erguem a espada',ele='corte: ele na porta',bolando='o papel abre',plano='corte: o desenho dele',terminou='corte: volta para a porta',eu='os três caem, um por um',três_2='ele dobra o papel'),
 'fogueira':dict(me='a câmera chega perto',anel='o anel',milagre='o rolo',escudo='o escudo',só='corte: o pântano',preso='começa o som do pântano',antídoto='ele abre os braços',ele_1='corte: mais perto dos dois',vergonha='ele vira o rosto e põe a mão no elmo',pedir='o musgo na mão'),
 'pegadas':dict(filha='corte: a filha',com='corte: o pé na marca do pai',recado='corte: a carta',últimas='a carta vem para perto',mãe='segue andando'),
 'buraco':dict(parou='os dois param na beira',ele='corte: os dois de perto',monstros='as bocas sobem',ideia='corte: o dedo levantado',distraía='aponta o buraco',eu='empurra o Donecker para trás',pulou='corte: o salto',gritando='corte: caindo, visto de baixo',salvar='ele levanta o rosto',pela='corte: a mão que não alcança'),
 'final-um':dict(vêm='a primeira porta abre',se='corte: a beira do buraco',acabo='o golpe',vive='ele abaixa a espada',mas='corte: a espada cai, ele se senta',fraqueza='ele abaixa a cabeça',termina='a luz diminui'),
 'final-dois':dict(pula='o golpe',machuca='cai de joelho',ele_1='corte: a espada e o elmo',últimas='uma luz sobe',palavras='a câmera sobe com a luz'),
 'final-tres':dict(gente='primeiro bicho',junto='segundo',bem='terceiro',parece='corte: a fogueira',feliz='ela chega correndo',encontra='o pai se vira para ela',entrega='a carta',mãe='ele abaixa a cabeça para a carta',parte='corte: ele acena e vai'),
 'praia':dict(tinha='corte: a armadura no chão',filha='corte: a praia inteira',parar='ele abaixa a cabeça'),
 'o-pedido':dict(jogo='o papel na areia',mas='corte: de pé, com o papel',ajuda='olha as próprias mãos',veio='corte: no portão',toda='corte: na rampa e no salão',resolvia='corte: no pântano',sabe='corte: o salão, depois da luta',próxima='corte: a mão no peito',chance='oferece o papel',plano='o Donecker sai andando',pediu_1='corte: o papel se abre inteiro',ouvi='corte: o rosto dele'),
 'premio':dict(pior='um brilho desce',você='corte: cai na mão',ganha='a pedra pousa na mão',raras='a pedra brilha',eu='corte: larga na areia',pra='corte: corre pela praia',naquele='corte: sobe a rampa',portão='corte: o pátio, e o quadro do começo')}
DESC={
 'portao-dois':'O Donecker de antes, inclinado, oferece a mão ao cavaleiro-cebola sentado diante do portão. Outro Donecker entra correndo e tapa a boca dele. O chapéu voa e cai no elmo do cavaleiro, que nem percebe e já está cochilando.',
 'quatro-vezes':'Os dois riem, fogem de uma pedra, brindam e cochilam encostados. Na parede de pedra, quatro riscos de giz. O Donecker começa o quinto, a mão treme, e ele abaixa a cabeça.',
 'tres-portas':'Três portas no escuro se abrem, uma por uma: luz fria, vermelha e dourada. Longe dali, a luz da janela da casa dele se apaga.',
 'cebola':'Siegmeyer num pedestal, em pose de herói. Ao lado do elmo, uma cebola igualzinha. A armadura gira. Ele ri, cochila no ombro do Donecker e ergue a espada com ele no pôr do sol.',
 'espera':'O portão fechado. Ele senta, pensa, e uma aranha faz teia do elmo até a parede. O Donecker toca o sino lá no alto, e o portão sobe.',
 'pedras':'Pedras gigantes descem a rampa raspando nele. O Donecker puxa uma alavanca, a cunha sobe e a pedra muda de lado. O cavaleiro comemora.',
 'plano':'Três cavaleiros de prata no salão. Na porta, o cavaleiro mostra o desenho do plano. Atrás dele, os três caem um por um. O Donecker sai de lá tranquilo, e ele dobra o papel.',
 'fogueira':'Na fogueira, ele entrega um anel, um milagre e um escudo. No pântano, afundado até o peito, vira o rosto enquanto o Donecker oferece o musgo.',
 'pegadas':'Pegadas pontudas na trilha escura, e alguém seguindo por elas com um lampião. É a filha, com a mesma armadura. O pé dela cabe dentro da marca do pai. Ela olha a carta com lacre e segue.',
 'buraco':'Na beira do buraco, bocas redondas sobem. O cavaleiro levanta o dedo, tem a ideia e empurra o Donecker para trás com delicadeza. Pula de espada erguida. O Donecker fica com a mão estendida.',
 'final-um':'A primeira porta. O Donecker limpa o buraco sozinho. O cavaleiro procura alguém para enfrentar, deixa a espada cair e se senta de costas para nós.',
 'final-dois':'No fundo do buraco, ele luta sozinho e cai de joelho, apoiado na espada. Depois, só a espada fincada com o elmo no cabo. O Donecker tira o chapéu, e uma luz pequena sobe.',
 'final-tres':'Os dois lutam de costas um para o outro. Na fogueira, a filha chega correndo e entrega a carta ao pai. Ele acena e vai embora sozinho, na direção do sol.',
 'praia':'Uma praia de areia clara, com troncos gigantes na névoa. O Donecker para de longe. A armadura do pai no chão, e a filha ajoelhada ao lado.',
 'o-pedido':'Ele acha o papel do plano na areia e olha as próprias mãos. Quatro lembranças iguais: o cavaleiro mostra o plano, e o Donecker passa correndo e resolve. No salão, ele oferece o papel e o Donecker sai andando. Agora o papel se abre inteiro: na outra dobra, os dois juntos.',
 'premio':'Uma placa de pedra com runas douradas desce até a mão dele. Ele larga na areia e corre: a praia, a rampa, o pátio. Chega ao cavaleiro sentado no portão e estende a mão, no mesmo quadro do começo.'}
