"""Ela venceu Elden Ring com a mente (productions/elden-ring-mente)"""
import pecas
from japao import *
from moderno import *
from moderno import _bolinha
from lugares import _palco
J_=lambda *a:join(*[q for q in a if q is not None])
def dk(pose,face=None,move=(0,0,0),yaw=0,t=0,k=None,**a):
    """o Donecker, com a touca por baixo do chapeu quando k nao e None (k: brilho). Devolve malha e juntas"""
    q=posed(pose,face,move,yaw,t=t,**a);return J_(q[:3],touca_don(q[3],k,t) if k is not None else None),q[3]
def senta(t,**a): return {**sitp(t),'bob':-1.15,'spine':(6,0,0),'head':(-4,0,0),'thighL':(-84,0,9),'thighR':(-84,0,-9),**a}
def no_chao(t,**a): return {**sitp(t),'bob':-3.35,'spine':(-2,0,0),'head':(0,0,0),'thighL':(-86,0,13),'shinL':(5,0,0),'thighR':(-104,0,-11),'shinR':(46,0,0),**a}   # sentado no chao, de pernas esticadas
# ---- o jogo, dentro da televisao
def chefe_tv(t,x=-9,braco=150,s=1.):
    """o gigante do jogo, de frente. x: segundos desde que ele quebrou"""
    q=put(giant(t,braco),(2,-1,-24),180,s);return desmonta(q,x,3,1.6,0,(0,0,0)) if x>0 else q
def tv_campo(t):
    """o campo de batalha vazio, so com brasas: para a televisao nao virar um buraco preto atras dele"""
    return tela(J_(forno(),motes(t,70,(0,9,-6),(26,20,20),4,'#ff8a3a',.12,2.4)),(0,6,19),(.6,10.5,-10),58,'forno',[(0,16,-30,3.4,1.5,.6,26)],t=t,ext=36,cen=(0,12,-14),expo=1.25)
def soco(p,s=1.,giro=(0,0,0)): return put(punho_gigante(),p,0,s,eul(*giro))
def tv_soco(k,t,x=-9):
    """k 0..1: o punho vem do fundo ate tomar a tela. x: segundos desde o contra-ataque, que explode o chefe"""
    p=mix(V(7.5,17,-17),V(-.5,10.2,5.5),k**1.5) if k>.12 else V(0,-60,0);q=[forno(),chefe_tv(t,x),motes(t,50,(0,10,-6),(26,20,20),4,'#ff8a3a',.09,2.4)]
    if x<0: q.append(soco(p,1.45,(12-14*k,-16+16*k,8*math.sin(t*5)*.4)))
    if x>0: q+=[burst((2,18,-22),x,150,'#ffe2a0',3,40,.8,1.6),burst((2,14,-20),x-.12,110,'#ff9a3a',5,30,.7,1.6)]
    fl=max(0,1-x/.45) if x>0 else 0
    return tela(J_(*q),(0,6.5,19),(.6,12.5,-10),58,'forno',[(0,16,2,3.2,1.5,.6,16),(3,14,-12,8*fl,6*fl,3*fl,30)],t=t,ext=34,cen=(0,10,-8),expo=1.35+2.2*fl,shake=.25*fl)
# ---- 1. o gancho. O primeiro quadro volta no fim do video (forca)
HIT=1.46
CAMQ=(V(2.4,9.2,19.5),V(.25,9.0,0),52)
OD,YD=V(-1.55,0,4.2),117   # lugar e giro de quem joga
def luzq(t,k=1.,cor=(1.7,.80,.36),ab=1.):
    """luz da televisao no quarto, mais o abajur atras da camera"""
    f=k*(1+.07*math.sin(t*23)+.05*math.sin(t*41));return [(0,12.5,-4.5,cor[0]*f,cor[1]*f,cor[2]*f,13),(-9,11,13,.80*ab,.60*ab,.40*ab,15)]
def soco_sai(u,t,x=-9):
    """o punho atravessando a tela da televisao: ja comeca do lado de ca. x: segundos desde que ele se desfez"""
    k=min(1,max(0,u)/HIT);q=soco(TVC+V(.5+.12*math.sin(t*31),-.35+.10*math.sin(t*37),-1.2+3.6*k**1.6),1.55,(4,-7,3*math.sin(t*9)));return desmonta(q,x,5,1.5,0,(0,2,5)) if x>0 else q
def tela_sai(t,k=1.):
    """cacos de luz onde o punho atravessa a tela"""
    m=M();r=np.random.default_rng(5);n=30
    for i in range(n): a=2*math.pi*(i+r.uniform(-.3,.3))/n;g=r.uniform(.05,.12);f=lambda h,q:TVC+V(.5+4.0*q*math.cos(h),-.35+3.2*q*math.sin(h),.06+.5*(q>1.05));q=1.06+r.uniform(.10,.55)*(.8+.2*math.sin(t*13+i));m.tri(f(a-g,.80),f(a+g,.80),f(a,q),srgb('#ffc06a' if i%3 else '#fff0c8'),'x')
    q=static(m);q[2][:]=1.9*k;return q
def jogando(t,face,fren=1.,o=OD,yaw=YD,k=None,cont=True,**a):
    """ele no sofa, com o controle; fren: quanto aperta os botoes"""
    j=lambda f,g:.10*fren*math.sin(t*f+g);po=senta(t,spine=(8+2*math.sin(t*9)*fren,4*math.sin(t*6)*fren,0),head=(-12,-20+4*math.sin(t*7)*fren,3*math.sin(t*8)*fren),bob=-1.15+.10*abs(math.sin(t*13))*fren,**a)
    q,W=dk(po,face,tuple(o),yaw,t,k,sem=('sword',),wind=.05,hand=(('R',(-.74,5.55+j(31,0),2.25+j(27,1))),('L',(.74,5.55+j(29,2),2.25+j(33,3)))),maos=('segurar','bater',.5+.5*math.sin(t*37)*fren) if fren>.05 else 'segurar')
    cc=(palma(W,'R',.12)[0]+palma(W,'L',.12)[0])/2;return J_(q,put(controle('#c04a3c'),cc+V(0,.10,0),yaw,1.05,rot('y',yaw)@rot('x',34+6*fren*math.sin(t*19))) if cont else None),W
controle_partido=lambda:(meio_controle(-1),meio_controle(1))
def quadro_gancho(u,t):
    """malha do primeiro quadro em diante, ate o golpe: volta no fim do video"""
    k=min(1,max(0,u)/HIT);q,W=jogando(t,mixe(expr('bravo',ab=.25),expr('medo',ab=.35),rampa(u,.55,1.0)),1.);return J_(quarto(),na_tv(lambda:tv_soco(.1,t)),tela_sai(t,.6+.4*k),soco_sai(u,t),put(sofa_baixo(),OD+V(-.2,0,0),YD),q)
LUZG=lambda u,t:luzq(t,1.7+1.3*min(1,max(0,u)/HIT))
def s_sem_maos(u,D,t):
    e=em_('sem-maos');c1=2.66;c2=e('ela')-.16;c3=e('mente')-.10
    if u<c1:   # ele aperta tudo, e o punho sai da televisao
        x=u-HIT
        if x<0: L=[quadro_gancho(u,t)]
        else:
            f=min(1,x/1.1);b=livre(min(1,x/.14));vo=1-(1-f)**2.;p=mix(TVC+V(.5,-.35,2.4),V(-.9,7.6,5.0),b);volta=rampa(x,.30,.75);L=[quarto(),tela_apagada(.55*max(0,1-x/.25)),soco(mix(p,TVC+V(0,-.5,-12),volta),1.75,(5,-3,0))]
            L+=[burst(TVC,x,120,'#bfe0ff',4,34,.42,1.1),burst(TVC+V(0,0,2),x-.02,70,'#ffb060',9,26,.30,.9)]
            po=dict(idle(0),armL=(-150+30*math.sin(t*17),0,20),armR=(-140-30*math.sin(t*15),0,-20),thighL=(-50+30*math.sin(t*14),0,14),thighR=(-40-30*math.sin(t*14),0,-14),shinL=(50,0,0),shinR=(60,0,0),head=(-6,0,0));pt=mix(OD+V(0,5,0),V(1.9,9.6,9.2),vo)+V(0,7.5*f*(1-f),0)
            pz,mv=no_ar(po,pt,(-14,0,-250*vo),14);d=posed(pz,'surpreso' if x<.5 else 'dor',tuple(mv),14,t=t,wind=.9,back=.3,sem=('sword',),maos='aberta',fala=False);L.append(d[:3])
            sf=sofa_baixo();L.append(put((sf[0]-V(0,2,0),sf[1],sf[2]),mix(OD+V(-.3,2,0),V(-6.6,7.5,6),vo)+V(0,7*f*(1-f),0),0,1.,eul(-150*vo,YD+90*vo,-120*vo)))
            for i,m_ in enumerate(controle_partido()): s_=-1 if i==0 else 1;L.append(put(m_,mix(OD+V(1.6,5,-1.2),V(.6+s_*3.6,5.2+1.0*s_,11.),vo)+V(0,5.5*f*(1-f),0),0,1.7,eul(60+120*x*s_,90*x*s_,100*x*s_)))
        sh=.75*math.exp(-x*5) if x>0 else .02+.07*max(0,u/HIT);z=max(0,x);eye=CAMQ[0]+V(0,.2*z,3.2*livre(min(1,z/.4)))
        return tela(J_(*L),eye,CAMQ[1],CAMQ[2],'quarto_h',LUZG(u,t) if x<0 else luzq(t,1.5+7*max(0,1-x/.3)),t=t,ext=26,cen=(0,8,2),shake=sh,expo=1.34+1.5*max(0,1-abs(x)/.14))
    if u<c2:   # no chao; o chapeu e as metades do controle caem do lado
        w=u-c1;z=sm(w/(c2-c1));y=u-e('controle')-.02;L=[quarto(),tela_apagada(0)];tr=max(0,1-w/.3)
        q=posed(de_brucos(t,cab=-70),'dor',(1.0,.95+.8*tr*tr,-1.4),-8,t=t,wind=.1,sem=('sword','hat'),fala=False,maos='aberta');L.append(q[:3]);hq=min(1,max(0,w-.12)/.36);L.append(put(chapeu(),V(4.9,.25+7*(1-hq)**2,2.6),30,1.14,rot('z',-16*(1-hq))@rot('x',10*(1-hq))))
        for i,m_ in enumerate(controle_partido()): s_=-1 if i==0 else 1;h=1-min(1,max(0,(y+.30+.10*i)/.30));L.append(put(m_,V(-1.4+1.5*s_,.42+11*h*h,7.4+.4*s_),0,1.3,eul(20*h,34*s_,14*s_+200*h)))
        L+=[put(sofa_baixo(),(-7.2,2.6,-1.5),0,1.,eul(0,60,96)),poeirao((0,.1,2),w,36,3,.34,1.2,'#9a8f98',.4)]
        return tela(J_(*L),mix((1.6,7.6,22.0),(1.0,6.8,19.0),z),mix((.7,.9,0),(.7,.2,0),z),46,'quarto_h',[(4,11,13,1.5,1.05,.68,16),(-8,9,8,.45,.42,.75,14),(0,12,-6,.5,.5,.8,10)],t=t,ext=22,cen=(0,4,2),shake=.45*math.exp(-w*9))
    if u<c3:   # ela, no mesmo lugar, de bracos cruzados: a touca pisca e o chefe explode
        w=u-c2;z=sm(w/(c3-c2));a=e('atacando')+.02;x=u-a-.10;p1=max(0,1-abs(u-a-.06)/.16);k=.10+1.4*p1+.75*rampa(u,a+.1,a+.3);uu=HIT*(.25+.55*min(1,w/(a+.1-c2)))
        q,I_=sombra_dela(t,senta(t,head=(-5,-14,0),spine=(-2,0,0)),tuple(OD+V(.55,.1,.6)),104,k,1.06,hand=(('R',(.50,5.0,1.45)),('L',(-.50,5.3,1.30))),maos='punho');L=[quarto(),na_tv(lambda:tv_soco(.1,t,x)),soco_sai(uu,t,x),tela_sai(t,.8) if x<0 else None,put(cadeira('#4a4668'),OD+V(.35,.1,.6),104,1.18),q]
        g=min(1,max(0,x)/.12)*(1-.5*rampa(x,.3,.9));F=luzq(t,1.7+4.5*g*(x>0),(1.7,.85+.45*g,.40+.5*g));F.append(luz_na(I_['W'],1.6*min(1.2,k),(1.4,9.0,2.0),I_['g'],5.))
        L+=[burst(TVC+V(0,0,1),x,110,'#ffe2a0',3,26,.40,1.)] if x>0 else []
        return tela(J_(*L),CAMQ[0]+V(-.4*z,-.4*z,-2.8-1.2*z),CAMQ[1]+V(-.1,-.3,0),CAMQ[2],'quarto_h',F,t=t,ext=26,cen=(0,8,2),shake=.30*max(0,1-abs(x-.05)/.3)*(x>0),expo=1.34+1.2*max(0,1-abs(x-.03)/.16))
    w=u-c3;z=sm(w/(D-c3));ol=rampa(w,.62,.85)   # ele olha para as proprias maos, e depois para nos
    po=dict(sitp(t),bob=-3.0,spine=(8-4*ol,0,0),head=(14-18*ol,0,-4+4*ol));f_=mixe(expr('triste',oy=-.16),expr('curioso',altL=.30,altR=.30),ol)
    q,W=dk(po,f_,(0,0,1.),6,t,sem=('sword',),wind=.08,hand=(('R',(-1.0,5.5,2.1)),('L',(1.0,5.5,2.1))),maos='aberta',pulso={'R':((.25,.75,.6),(.1,.5,-.8)),'L':((-.25,.75,.6),(-.1,.5,-.8))});L=[quarto(),na_tv(lambda:tv_campo(t)),q,put(sofa_baixo(),(-8.4,2.6,-1.5),0,1.,eul(0,60,96))]
    for i,m_ in enumerate(controle_partido()): L.append(put(m_,V(-2.7+5.4*i,.42,5.6),0,1.2,eul(0,34-68*i,-14+28*i)))
    return tela(J_(*L),mix((.8,4.6,17.8),(.3,5.2,15.0),z),mix((0,4.9,0),(0,5.0,0),z),42,'quarto_h',[(3,10,10,1.6,1.15,.74,14),(-7,9,8,.5,.5,.85,13),(0,12,-6,.5,.5,.8,10)],t=t,ext=20,cen=(0,4,1))
# ---- 2. a touca
@unico
def mesa_hoje():
    """escrivaninha do quarto: tampo em y=4.2"""
    m=M();c=srgb('#9a6a44');[box(m,(0,4.0,-2.2+1.5*i),(15,.4,1.46),'x',c*don.rng.uniform(.88,1.1)) for i in range(5)];[box(m,(x_,1.9,z),(.5,3.8,.5),'x',c*.6) for x_ in(-6.9,6.9) for z in(-2.4,3.8)];box(m,(0,3.4,-2.7),(14,.9,.3),'x',c*.75);return static(m)
def touca_mesa(o,k=0.,t=0,f=1.15,yaw=0,R=None): return put(touca(k,t,f),V(*o)+V(0,-.42*f,0),yaw,1.,R)
def ao_vivo(t,capelo=9,k=.25,cor='#e39a4a'):
    """o que passa no celular: a sombra dela de frente, contra uma parede acesa. capelo: segundos desde que o chapeu de formatura caiu nela"""
    m=M();[m.quad(V(-4.5,y,-.6),V(4.5,y,-.6),V(4.5,y+2,-.6),V(-4.5,y+2,-.6),srgb(cor)*(1.15-.075*i),'x') for i,y in enumerate(np.arange(0,16,2))];f=lum(static(m),.62)
    q,I_=sombra_dela(t,idle(t,head=(-2+3*math.sin(t*2.1),10*math.sin(t*1.1),4*math.sin(t*1.7)),spine=(0,5*math.sin(t*.9),0)),(0,-3.6,0),0,k,1.75,hand=(('R',(-1.5+.3*math.sin(t*5),5.6+.4*math.sin(t*4),1.7)),),maos={'R':'aberta','L':'solta'});L=[f,q]
    if capelo>0:
        h=max(0,1-capelo/.26);m=M();p=srgb('#22202c');lathe(m,[(0,1.42),(.7,1.36)],'x',p,seg=12);box(m,(0,.82,0),(3.7,.18,3.7),'x',p*1.5,rot('y',45));box(m,(1.35,.35,1.35),(.14,1.1,.14),'x',srgb('#f0b43a'));lathe(m,[(-.75,.24),(-.2,.13)],'x',srgb('#f0b43a'),(1.35,.15,1.35),seg=6);A,b=I_['W']['head'];c=static(m);R=rot('z',-6+22*h);L.append((I_['g']((c[0]@R.T+V(0,9.25+4*h*h,0))@A.T+b),c[1],np.where(c[1][:,0]>.4,.9,.0)))
    return [f]+[(np.stack([np.clip(q[0][...,0],-4.45,4.45),np.clip(q[0][...,1],.02,15.95),q[0][...,2]*.07-.27],-1),q[1],q[2]) for q in L[1:]]   # achatado: e uma imagem, dentro da moldura
def s_touca(u,D,t):
    e=em_('touca');b=e('na')-.14;c=e('no')-.18
    if u<b:   # ele aponta para a mesa: nao e jeito de falar
        z=sm(u/b);nao=rampa(u,.15,.35);po=idle(t,spine=(10,0,0),head=(2+2*math.sin(t*5),13*math.sin((u-.2)*9.)*(1-rampa(u,.75,1.0)),0))
        q,W=dk(po,mixe(expr('ironico'),expr('serio'),nao),(0,0,-4.6),4,t,sem=('sword',),wind=.05,hand=(('L',mix((1.7,5.0,1.4),(1.9,5.0,2.2),nao)),('R',mix((-1.6,5,1.2),(-1.5,7.0+.12*math.sin(t*9),1.9),nao))),maos={'L':'apontar','R':'um'},pulso={'R':((0,1,.1),(0,.1,1)),'L':((.1,-.45,1),(0,-1,-.3))});L=[quarto(),na_tv(lambda:tv_campo(t)),mesa_hoje(),q,put(controle('#c04a3c'),(-2.25,4.55,2.2),16,1.15,rot('y',16)@rot('x',14)),touca_mesa((2.15,4.75,1.9),.14+.05*math.sin(t*4),t,1.2,-14)]
        return tela(J_(*L),mix((.6,9.3,18.0),(.3,8.9,15.6),z),(0,6.0,0),44,'quarto_h',[(2,12,9,1.7,1.2,.78,14),(-8,9,6,.5,.45,.80,13),(0,12,-6,.5,.5,.8,10)],t=t,ext=20,cen=(0,5,0))
    if u<c:   # no celular: a sombra dela, o apelido e o chapeu de formatura
        w=u-b;z=sm(w/(c-b));sobe=livre(min(1,w/.5));L=[put(celular_(),(0,0,0))]+ao_vivo(t,u-e('mestrado')+.06,.35+.10*math.sin(t*3));n=u-e('perrikaryal')+.05
        for i in range(12):   # comentarios e coracoes subindo
            a=(w*.42+i*.137)%1;x_=3.2+.5*math.sin(i*2.3+t*2);L.append(put(coracao(('#e0323c','#ffb04a')[i%2]),(x_,2.6+9.5*a,.10+.01*i),20*math.sin(t*3+i),.42*min(1,a*8)*min(1,(1-a)*4)))
        for i in range(4): a=(w*.55+i)%4;L.append(slab((-2.6+.35*(i%2),4.4+1.15*a,.3),(2.4+.7*(i%3),.62,.1),'#f3e7cf',.30)) if a<3.6 and n<0 else None
        L+=[slab((-3.1,14.5,.25),(2.2,.8,.12),'#d42a30',.8),put(letras('AO VIVO',.40,.06,'#fff6e6',e=.8),(-3.1,14.3,.35))]
        if n>0: h=max(0,1-n/.16);q=letras('PERRIKARYAL',1.15,.14,'#fff0cc',e=.75);f=8.0/np.ptp(q[0][...,0]);L+=[slab((0,5.2,.45),(8.9*(1-h),1.75,.12),'#1b1826',.02),put(q,(0,4.80,.62),0,f*(1+.5*h))]
        gi=mix([-26],[7],sobe)[0]+3*math.sin(t*.9);q=J_(*L);q=(q[0]@rot('y',gi).T,q[1],q[2]);q=J_(q,palco_mente(),motes(t,40,(0,8,-3),(22,18,14),4,'#ffb050',.06,1.0))
        return tela(q,mix((.6,9.6,28.5),(.2,9.4,25.0),z),mix((0,7.7,0),(0,8.0,0),z),47,'mente',[(0,10,9,1.0,.75,.55,13),(0,9,-2.5,1.5,.9,.4,9),(-9,6,6,.5,.35,.7,12)],t=t,ext=22,cen=(0,8,0))
    w=u-c;z=sm(w/(D-c));em_b=e('botão');pg=e('touca')-.02;ch=e('cheia');bo=rampa(u,e('lugar')-.1,e('dedo'));emp=rampa(u,em_b+.28,em_b+.72);vai=rampa(u,em_b+.55,pg);er=rampa(u,pg+.12,ch+.7)   # o dedo passa pelo botao, empurra o controle e pega a touca
    C0=V(-1.9,4.75,1.3);cc=C0+V(-7.5*emp**1.4,0,.6*emp);bt=C0+V(.86*2.0,.75,(-.14-.19)*2.0);T0=V(2.4,4.75,.9);tp=T0+V(0,1.05,0)
    tip=mix(mix(V(5,13,1.5),bt+V(.05,.55+.12*math.sin(t*6),0),bo),tp+V(0,.25,0),vai) if emp<=0 else mix(bt+V(-3.2*emp,.35,0),tp+V(0,.25,0),vai);tip=tip+V(0,2.6*er,.5*er);k=acende(u-ch+.05,NB,1.25)
    L=[quarto(),na_tv(lambda:tv_campo(t)),mesa_hoje(),put(controle('#c04a3c'),cc,0,2.0,rot('y',-34*emp)@rot('x',10)),touca_mesa(T0+V(0,2.6*er,.5*er),k,t,1.35,20*er,rot('y',-14+20*er)@rot('x',10*er))]
    L.append(noite_mao(tip,t,('apontar','pinca',rampa(u,pg-.3,pg)),2.1,eul(0,-20,0)@rot('z',-38+10*vai)@rot('x',-16)))
    br=max(0,1-abs(u-em_b)/.5);L.append(put(lum(slab((0,0,0),(.55,.08,.55),'#ffd23a'),1.6*br),bt+V(0,-.12,0),45)) if br>.02 else None
    return tela(J_(*L),mix((.6,14.0,13.0),(1.0,12.6,12.0),z),mix((.2,4.4,.6),(2.0,6.3,.9),z),mix(46,42,z),'quarto_h',[(1,12,7,1.45,1.05,.70,13),(-8,9,6,.55,.5,.85,13),(2.4,8.5+2*er,3,1.2*k.mean(),.8*k.mean(),.3*k.mean(),6)],t=t,ext=18,cen=(0,4,0))
# ---- 3. a onda certa
def com_chapeu_na_mao(t,face,sobe,k,sobe_t,yaw=0,o=(0,0,0),cab=(0,0,0),pose=None,**a):
    """ele levanta o chapeu, e a touca desce por baixo. sobe e sobe_t: altura do chapeu e da touca acima do lugar"""
    po=dict(pose or idle(t));po['head']=cab;q=posed(po,face,o,yaw,t=t,sem=('sword','hat'),**a);W=q[3];return J_(q[:3],no_chapeu(W,.0+sobe*.9,(-16*min(1,sobe),0,9*min(1,sobe)),(chapeu()[0]*1.14,*chapeu()[1:]),0,9.18),touca_em(W,k,t,None,1.20,False,14,sobe_t,r=.17)),W
@unico
def molde_onda():
    """placa de metal com o buraco no formato da onda certa: 10 x 4.4, centro na origem"""
    m=M();c=srgb('#6a6478');box(m,(0,0,-.3),(10.6,4.8,.5),'x',c);[box(m,(0,s*2.45,-.1),(11,.34,.7),'x',srgb('#b98a3e')) for s in(-1,1)];[box(m,(s*5.4,0,-.1),(.34,5.2,.7),'x',srgb('#b98a3e')) for s in(-1,1)];x=np.linspace(0,1,110);P=np.stack([-4.7+9.4*x,1.55*onda_certa(x),0*x+.0],1);return J_(static(m),fita_luz(P,.62,'#15121c',0),fita_luz(P+V(0,0,.01),.50,'#0a0810',0))
def s_ondas(u,D,t):
    e=em_('ondas');b=e('ela')-.14;c=e('quando')-.16
    if u<b:   # a touca entra por baixo do chapeu, e ele faz que nao com o dedo
        z=sm(u/b);tp=livre(min(1,u/.55));ch=rampa(u,.50,.88);nn=rampa(u,.95,1.1)*(1-rampa(u,2.0,2.25));q,W=com_chapeu_na_mao(t,mixe(expr('curioso',oy=.10),expr('confiante'),rampa(u,.7,1.)),1.9*(1-ch),.25+.75*rampa(u,.55,.95),1.7*(1-tp),6,(0,0,0),(-6+4*ch,15*math.sin((u-1.0)*9.2)*nn,2*math.sin(t*2)),wind=.08,hand=(('L',tuple(mix((1.75,8.75,.55),(1.65,4.7,.9),rampa(u,.85,1.2)))),('R',tuple(mix((-1.5,4.8,.8),(-1.65+.5*math.sin((u-1.0)*11)*nn,7.2,1.7),rampa(u,.75,1.)*(1-rampa(u,2.1,b)))))),maos={'L':'pinca' if u<.95 else 'solta','R':'um'},pulso={'R':((0,1,.1),(0,.1,1))} if u>.8 else None)
        return tela(J_(quarto(),na_tv(lambda:tv_campo(t)),q),mix((.7,8.3,15.8),(.3,8.0,13.6),z),mix((0,7.3,0),(0,7.2,0),z),44,'quarto_h',[(3,11,9,1.7,1.22,.80,13),(-7,9,7,.55,.5,.88,12),(0,12,-6,.5,.5,.8,10),luz_na(W,.55,(0,8.4,3.2))],t=t,ext=18,cen=(0,5,0))
    if u<c:   # as ondas saem da cabeca, todas tortas
        w=u-b;z=sm(w/(c-b));q,W=dk(idle(t,head=(-15,12*math.sin(t*1.7),0),spine=(-4,0,0)),expr('curioso',oy=.16,altL=.26,altR=.16),(0,0,0),0,t,1.0,sem=('sword',),wind=.14,hand=(('R',(-1.9,5.9,1.6)),('L',(1.9,5.6,1.6))),maos='aberta');A,h=W['head'];cb=A@V(0,8.6,.4)+h;L=[palco_mente(),q]
        for i in range(6):   # cada fio nasce numa bolinha e se abre para um lado
            s_=-1 if i%2 else 1;ab=livre(min(1,max(0,w-.10*i)/.8));x=np.linspace(0,1,120)[:max(2,int(120*ab))];y0=11.2+1.75*(i//2)+.35*(i%2);X=cb[0]+s_*(1.2+8.*x);sob=np.clip(x*5,0,1);Y=cb[1]*(1-sob)+(y0+1.05*onda_torta(x,t,i*1.9)*np.clip(x*6-.6,0,1))*sob;L.append(fita_luz(np.stack([X,Y,.6+1.1*x+.15*i],1),.13,('#ffcf6a','#ff8a4a','#ffe9b8')[i//2],2.0))
        L.append(motes(t,50,(0,12,0),(18,11,8),6,'#ffcf6a',.05,1.4))
        return tela(J_(*L),mix((-1.2,8.8,25.5),(.8,9.0,23.0),z),mix((0,9.2,0),(0,9.6,0),z),48,'mente',[(0,14,9,1.7,1.25,.75,15),luz_na(W,.6,(0,9.2,3.)),(-9,8,6,.35,.3,.7,12)],t=t,ext=22,cen=(0,8,0))
    w=u-c;z=sm(w/(D-c));ce=e('certo')+.10;ap=e('aperta')+.12;cx=max(0,1-abs(u-ce)/.30) if u>ce else 0   # a onda se arruma, encaixa no molde, e o botao afunda sozinho
    ar=rampa(u,c+.15,ce-.25);en=rampa(u,ce-.28,ce);x=np.linspace(0,1,150);Y=1.55*(onda_certa(x)*ar+(1-ar)*1.0*onda_torta(x,t,1.));M0=V(0,12.7,-1.);P=np.stack([-4.7+9.4*x,Y+(1-en)*.35*math.sin(t*3),0*x+.06+4.4*(1-en)],1)+M0;lig=rampa(u,ce-.02,ce+.10)
    af=rampa(u,ap,ap+.14)-.22*rampa(u,ap+.2,ap+.45);BO=V(3.3,0,.6);m=M();lathe(m,[(0,3.4),(.9,3.2),(1.0,2.75)],'x',srgb('#5a5468'),seg=22);lathe(m,[(1.0,2.85),(1.12,2.8)],'x',srgb('#b98a3e'),seg=22);L=[palco_mente(),put(molde_onda(),M0),fita_luz(P,.26+.12*cx,'#ffd676' if lig>.5 else '#ffb65a',2.0+1.4*cx),put(static(m),BO)]
    m=M();lathe(m,[(-1.2,2.6),(1.5,2.6),(1.85,2.3),(1.95,.01)],'x',srgb('#c8322c'),seg=22);bq=static(m);bq=(bq[0],bq[1]*(1+.5*rampa(u,ap,ap+.1)),np.full(len(bq[2]),.9*rampa(u,ap,ap+.12)+.12*lig));L.append(put(bq,BO+V(0,1.25-1.35*af,0)))
    q,W=dk(idle(t,head=(-22+26*rampa(u,ce+.2,ap),-30*rampa(u,ce+.2,ap)+0,0),spine=(-3,0,0),bob=.22*math.sin(math.pi*min(1,max(0,(u-ap-.05)/.35)))),mixe(expr('curioso',oy=.15),expr('surpreso'),rampa(u,ap-.05,ap+.1)) ,(-2.6,0,2.2),8,t,1.0,sem=('sword',),wind=.12,hand=(('R',(-1.8,5.0,1.5)),('L',(1.8,5.0,1.5))),maos='aberta' if u>ap else 'solta');L.append(q);F=[(0,14,10,1.5,1.12,.70,15),luz_na(W,.5,(0,9.0,3.)),(0,12.5,2.5,1.2*lig+2.6*cx,.85*lig+1.8*cx,.3*lig+.6*cx,8),(3.3,4.5,4,1.8*rampa(u,ap,ap+.1),.35*rampa(u,ap,ap+.1),.2*rampa(u,ap,ap+.1),7)]
    if u>ap: r_=3.4+9*(u-ap);m=M();[m.quad(*[BO+V(rr*math.sin(g),.12,rr*math.cos(g)) for rr,g in((r_,a),(r_+.5,a),(r_+.5,a+.18),(r_,a+.18))],srgb('#ffb04a'),'x') for a in np.arange(0,6.28,.1745)];L.append(lum(static(m),1.6*max(0,1-(u-ap)/.8)))
    return tela(J_(*L),mix((-.6,9.0,25.5),(.3,8.8,23.4),z),mix((.2,8.4,0),(.3,8.1,0),z),47,'mente',F,t=t,ext=22,cen=(0,7,0),shake=.14*max(0,1-abs(u-ap-.1)/.2)+.08*cx)
# ---- 4. a pedra. O palco e sempre o mesmo
PR=10.
def pedra_em(x,z=0,rola=0.,y=0,r=PR): q=pedra_mente(r);c=V(0,r*.93,0);return (q[0]-c)@rot('z',-math.degrees(rola)).T+c+V(x,y,z),q[1],q[2]
@unico
def regua():
    """marcas de centimetro no chao do palco"""
    m=M();[box(m,(-20+i,.06,0),(.13,.1,2.4 if i%5==0 else 1.3),'x',srgb('#e8b450')) for i in range(41)];q=static(m);q[2][:]=.6;return q
def empurrando(t,x,face,passo=0.,f=1.,k=.7,yaw=80,y=0,z=0,olha=0.,**a):
    """ele empurra alguma coisa a frente, que comeca em x+4.4. passo: fase dos pes; olha: vira o rosto para nos (graus)"""
    c=math.cos(passo*math.pi);po=idle(t,spine=(36+1.2*math.sin(t*27)*f,0,1.5*math.sin(t*21)*f),head=(-22+1.5*math.sin(t*31)*f,-olha,0),thighL=(-22-32*c,0,5),shinL=(42+24*c,0,0),thighR=(-22+32*c,0,-5),shinR=(42-24*c,0,0),bob=-1.25)
    return dk(po,face,(x,y,z),yaw,t,k,sem=('sword',),wind=.05,hand=(('R',(-1.0,7.1,2.5)),('L',(1.0,7.1,2.5))),maos='aberta',pulso={'R':((0,1,.1),(0,-.1,1)),'L':((0,1,.1),(0,-.1,1))},**a)
def suando(W,t,n=5,k=1.):
    """gotinhas de suor que pulam da cabeca"""
    if k<.05: return None
    A,b=W['head'];L=[]
    for i in range(n): f=(t*1.5+i/n)%1;a=2*math.pi*(i*.38+int(t*1.5+i/n)*.21);p=b+A@V(0,8.9,0)+V(1.9*math.sin(a)*(1+f),1.5*f-3.4*f*f+.4,1.9*math.cos(a)*(1+f));L.append(put(gota_suor(.34*k*(1-f*.5)),p))
    return join(*L)
def s_pedra(u,D,t):
    e=em_('pedra');b=e('pra')-.12;b2=e('negócio')-.14;b3=e('bem')-.14;c=e('lá')-.14;d=e('saía',fim=True)+.10
    if u<b:   # ele fecha os olhos, e a pedra cai no palco
        ca=e('mesma')+.14;x=u-ca;y=48*max(0,1-((x+.34)/.34)**2) if -.34<x<0 else(70 if x<0 else 0);z=livre(min(1,max(0,x+.1)/.5));pu=.9*math.sin(math.pi*min(1,max(0,x)/.28));ol=rampa(u,ca+.05,ca+.3)
        q,W=dk(idle(t,spine=(-6*ol,0,0),head=(4-26*ol,34*ol,0)),mixe(expr('serio',ab=0.),expr('surpreso',oy=.12),ol),(-3.4,pu,5.5),0,t,.5+.5*rampa(u,.6,1.2),sem=('sword',),wind=.05,maos='solta',hand=(('R',(-1.45,7.6,1.2)),('L',(1.45,7.6,1.2))) if u<1.9 else None)
        F,Z=holofote((-3.4,0,5.5),1.,5.5);G_=holofote((6,0,-6),1.1*rampa(u,ca-.1,ca+.05),9.)
        return tela(J_(palco_mente(),q,pedra_em(6.4,-7,y=y),poeirao((6.4,.2,-7),x,60,4,.62,1.0,'#8d7f98',.6)),mix((-2.6,8.6,20.),(-.8,8.2,37),z),mix((-3.2,7.2,0),(1.0,9.0,0),z),mix(44,48,z),'mente',F+G_[0],luz=Z+G_[1],t=t,ext=30,cen=(0,9,-2),shake=.9*math.exp(-max(0,x)*7)*(x>0))
    H=[e('atacar')+.05,e('pensava'),e('empurrar'),e('muito')-.05,e('pesado')+.05,e('devagar')-.05];av=sum(.34*rampa(u,h,h+.34) for h in H);ps=sum(rampa(u,h-.05,h+.30) for h in H);px=3.6+av;hx=px-PR*.90-2.9   # centimetro por centimetro
    if u<b2:
        z=sm((u-b)/(b2-b));q,W=empurrando(t,hx,expr('dor',ab=.35),ps);F,Z=holofote((-2,0,1),1.1,10)
        return tela(J_(palco_mente(),put(regua(),(0,0,5.2)),pedra_em(px,0),q,suando(W,t)),mix((-6.5,6.5,37),(-5.5,6.2,32),z),(-3.6,8.4,0),48,'mente',F+[(-8,8,11,.7,.55,.5,12)],luz=Z,t=t,ext=30,cen=(0,8,0),shake=.02)
    if u<b3:   # a cara de quem empurra
        z=sm((u-b2)/(b3-b2));q,W=empurrando(t,hx,mixe(expr('dor',ab=.5),expr('bravo',ab=.8),.5+.5*math.sin(t*5)),ps,1.6,olha=38);A,h=W['head'];o=A@V(0,8.1,0)+h;F,Z=holofote((-2,0,1),1.1,10)
        return tela(J_(palco_mente(),pedra_em(px,0),q,suando(W,t,8,1.2)),o+V(-1.2-1.2*z,.2,11.5-1.0*z),o+V(.7,-.6,0),42,'mente',F+[(o[0]-2,o[1]+2,8,.9,.7,.55,9)],luz=Z,t=t,ext=26,cen=(0,8,0),shake=.05)
    if u<c:   # um centimetro
        z=sm((u-b3)/(c-b3));q,W=empurrando(t,hx,'dor',ps,1.);F,Z=holofote((-2,0,1),1.1,10);bx=px-3.7;m=M();g=1+.12*math.sin(t*12);m.tri(V(bx,.35,5.3),V(bx+.6*g,1.7*g,5.3),V(bx-.6*g,1.7*g,5.3),srgb('#ff6a2a'),'x');s_=static(m);s_[2][:]=2.
        return tela(J_(palco_mente(),put(regua(),(0,0,5.2)),pedra_em(px,0),q,s_,poeirao((bx+1,.1,3),u-H[5],26,3,.22,.9,'#9a8ca6',.5)),mix((-5.6,3.6,23),(-4.6,3.2,20.5),z),(-4.4,4.4,0),44,'mente',F+[(-6,5,12,.9,.7,.5,12)],luz=Z,t=t,ext=26,cen=(0,6,0),shake=.03)
    if u<d:   # no jogo, o golpe sai
        x=u-e('golpe')-.03;z=sm((u-c)/(d-c));ca=rampa(u,c,e('golpe'));fl=max(0,1-x/.42) if x>0 else 0;po=idle(t,spine=(-10*ca+18*(x>0),0,0),head=(-8,0,0),armL=(-150*ca+60*(x>0),0,22),armR=(-150*ca+60*(x>0),0,-22),thighL=(-22,0,10),thighR=(18,0,-10),shinR=(18,0,0),shinL=(20,0,0),bob=-.35)
        w,I_=aventureiro('jogador','guerreiro',po,'bravo',(-1.6,0,5),158,t,1.05);o=V(-1.4,10.8 if x<0 else 6.5,4.4);L=[forno(),chefe_tv(t,x-.10,130),w,motes(t,60,(0,10,-6),(26,20,20),4,'#ff8a3a',.09,2.4)]
        m=M();elipsoide(m,(0,0,0),(1,1,1),'x',srgb('#ffe6a0'),6,11,v=0);bo=static(m);r_=(.15+.95*ca) if x<0 else 1.1+26*x;L.append((bo[0]*r_*(1+.06*math.sin(t*40))+o,bo[1],np.full(len(bo[2]),3.))) if x<.09 else None
        if x>0:
            L+=[burst(o,x,170,'#fff0b0',3,46,.55,1.1),burst(o,x-.04,120,'#ffb04a',6,34,.6,1.2)]
            for j in range(2): r_=3+34*max(0,x-.05*j);m=M();[m.quad(*[V(-1.6,.2+.6*j,4)+V(rr*math.sin(g),.0,rr*math.cos(g)) for rr,g in((r_,a),(r_+1.3,a),(r_+1.3,a+.1571),(r_,a+.1571))],srgb('#ffe08a'),'x') for a in np.arange(0,6.28,.1571)];L.append(lum(static(m),2.6*max(0,1-x/.5)))
        return tela(J_(*L),mix((3.4,6.6,24),(2.4,6.0,22),z),(.6,9.4,-8),54,'forno',[(o[0],o[1],o[2]+1.5,2.2*ca+7*fl,1.6*ca+5.5*fl,.7*ca+2.5*fl,14+16*fl),(0,14,-8,1.8,.8,.35,16)],t=t,ext=34,cen=(0,8,-6),shake=.5*fl,expo=1.35+1.4*fl)
    x=u-d;q,W=dk(senta(t,head=(-2,0,0),spine=(2,0,0)),expr('vazio'),(0,0,1.),0,t,.9,sem=('sword',),wind=.03,hand=(('R',(-.95,4.3,1.9)),('L',(.95,4.3,1.9))),maos='solta');f=.6+.9*math.exp(-x*4)+.12*math.sin(t*17)   # do lado de fora: cara de paisagem
    return tela(J_(quarto_fundo(22.3),put(sofa_baixo(),(0,0,0)),q),mix((0,8.0,19.5),(0,7.9,18.6),sm(x/(D-d))),(0,7.2,0),44,'quarto_h',[(0,9,11,1.7*f,1.25*f,.75*f,15),(7,11,3,.45,.36,.35,12)],t=t,ext=18,cen=(0,5,0))
# ---- 5. o circo
def batida(t,bpm=118.): f=(t*bpm/60)%1;return math.exp(-f*5),t*bpm/60
def s_circo(u,D,t):
    e=em_('circo');b=e('ela')-.14;c=e('já',1)-.14;li=e('mais')-.02;B,nb=batida(max(0,u-b));ac=rampa(u,li,li+.12);cores=((1.9,.95,.40),(1.7,.55,.35),(1.6,1.2,.6))
    base=lambda k:[palco_mente(),lona(),lampadas(t,k,bat=int(nb))]
    if u<b:   # o palco escuro vira circo
        z=sm(u/b);x=u-li;q,W=dk(idle(t,head=(-14*ac,(-30+60*rampa(u,li+.1,b))*ac,0),spine=(0,(-8+16*rampa(u,li+.1,b))*ac,0)),mixe(expr('serio'),expr('surpreso'),ac),(0,.5*math.sin(math.pi*min(1,max(0,x)/.25)),2),0,t,.8,sem=('sword',),wind=.06,maos='aberta' if x>0 else 'solta',hand=(('R',(-2.1,5.6,1.2)),('L',(2.1,5.6,1.2))) if x>0 else None);F,Z=holofote((0,0,2),1.,6)
        L=base(ac*(1 if x>.35 or int(x*24)%2 else .3))+[q,put(globo_festa(t,ac),(0,21.5,-4)),confete(t,1.,0.) if x>0 else None]
        return tela(J_(*L),mix((2.2,7.0,27),(1.0,7.6,33),livre(min(1,max(0,x)/.6))),mix((0,8.2,0),(0,11.6,0),ac),50,'mente',F+[(0,19,-8,2.4*ac,1.5*ac,.7*ac,34),(-14,8,-10,1.6*ac,.6*ac,.3*ac,22),(14,8,-10,1.6*ac,1.0*ac,.4*ac,22)],luz=Z,t=t,ext=36,cen=(0,10,-4))
    if u<c: hx=0.;des=0.
    else: hx=-3.9;des=rampa(u,e('mexendo'),D)
    ol=rampa(u,e('mexendo')-.05,e('mexendo')+.15) if u>c else 0;cam_=rampa(u,e('orelhas',fim=True)-.12,e('orelhas',fim=True)+.05) if u>c else 0;qb=e('orelhas',fim=True)+.34;xq=u-qb
    ba=math.sin(math.pi*nb);up=.34*abs(ba);pe=1 if int(nb/4)%2 else 0;l1=dict(thighL=(-58-8*ba,0,8),shinL=(86,0,0)) if pe else dict(thighR=(-58-8*ba,0,-8),shinR=(86,0,0));quieto=max(ol,0)
    if quieto>.5: l1={}
    po=idle(t,spine=(0,4*ba*(1-quieto),6*ba*(1-quieto)),head=(-18*(1-quieto)+2*quieto,52*ol*(1-cam_),5*ba*(1-quieto)),bob=up*(1-quieto),**l1);f_=mixe(mixe(expr('feliz',oy=.12),expr('surpreso',ab=.12),ol),expr('vazio'),cam_)
    q,W=dk(po,f_,(hx,0,2),0,t,1.,sem=('sword',),wind=.10,hand=(('R',(-2.25,8.7,1.5)),('L',(2.3,5.8+.5*ba*(1-quieto),.8))),maos={'R':'segurar','L':'aberta'});m_=palma(W,'R',.1)[0]
    ang=(3.5+7*des)*math.sin(t*3.1)+(16*des*math.sin(t*5.3) if des else 0);tp=m_+rot('z',ang)@V(0,8.6,0)+V(0,.25*abs(ba),0);L=base(1.)+[q]
    if xq<0: L+=[vareta(m_+rot('z',ang)@V(0,-1.6,0),tp),put(prato_vara(),tp,0,1.,rot('z',ang*1.4+4*math.sin(t*9))@rot('x',5*math.cos(t*9))@rot('y',t*620))]
    else: qd=min(1,xq/.42);tq=tp+V(2.4*qd,0,2.);L+=[vareta(m_+V(0,-1.6,0),m_+rot('z',18*qd)@V(0,8.6,0)),put(prato_vara(),V(tq[0],tp[1]*(1-qd*qd)+.3,tq[2]),0,1.,rot('z',-70*qd)@rot('y',t*400)) if qd<1 else desmonta(put(prato_vara(),(tq[0],1.2,tq[2])),xq-.42,3,1.6,0),burst((tq[0],.6,tq[2]),xq-.42,40,'#f2e6cc',3,12,.2,.6)]
    K=cores[int(nb)%3];F=[(0,20,8,1.45*(1+.25*B),1.12*(1+.25*B),.74,30),(-13,9,4,*(np.array(K)*(.45+.6*B)),20),(13,9,4,*(np.array(cores[(int(nb)+1)%3])*(.45+.6*B)),20),(0,14,-14,1.6,.8,.35,26)]
    if u<c:   # o prato, no ritmo da musica
        r=e('ritmo')-.45;L+=[put(globo_festa(t),(3.5,23.5,-6))]
        if u<r: z=sm((u-b)/(r-b));return tela(J_(*L),mix((-7,5.0,33),(-3.5,5.6,31),z),(-.4,11.2,0),50,'mente',F,luz=holofote((0,0,2),1.,6)[1],t=t,ext=36,cen=(0,10,-2))
        z=sm((u-r)/(c-r));L+=[put(radio_fita(B),(5.6,.15*B,5.0),-22,1.25*(1+.04*B))]+[put(nota_musical(i),(5.4+1.6*math.sin(t*2+i*2),6.4+7.5*((t*.5+i/4)%1),5.5),20*math.sin(t*3+i),1.1*min(1,5*(1-(t*.5+i/4)%1))) for i in range(4)]
        return tela(J_(*L),mix((5,8.0,34),(1.5,8.4,32.5),z),(1.2,9.6,0),50,'mente',F,luz=holofote((0,0,2),1.,6)[1],t=t,ext=36,cen=(0,10,-2),shake=.03*B)
    g0=e('grilo')-.35;ha=e('mexendo')-.14;f=min(2.9999,max(0,(u-g0)/(ha-g0))*3);i=int(f);fr=f-i if u<ha else 0;X=[17,12.4,8.2,4.3];gx=X[i]+(X[i+1]-X[i])*fr if u<ha else 4.3;alt=[3.4,4.4,5.6][i]*math.sin(math.pi*fr) if u<ha else 0   # o grilo entra pulando
    me=rampa(u,e('mexendo')-.02,e('mexendo')+.1);oz=26*math.sin((u-e('mexendo'))*17)*me*(1-.6*rampa(u,qb,qb+.2));L.append(grilo(t,(gx,alt,3.4),-32+20*me,1.32,min(1,math.sin(math.pi*fr)*1.3) if u<ha else .06*abs(ba),oz,(-4,10*math.sin(t*3)*(1-me)-24*rampa(u,qb+.05,qb+.2),6*math.sin((u-e('mexendo'))*8.5)*me)));L.append(poeirao((gx,.1,3.4),u-ha,20,3,.22,.6,'#c9a88a',.4))
    zc=rampa(u,e('mexendo')-.1,e('orelhas'));return tela(J_(*L),mix((.4,7.6,34),(.4,8.0,31),zc),mix((.2,10.4,0),(.2,9.2,0),zc),54,'mente',F,luz=holofote((0,0,2),1.,8)[1],t=t,ext=36,cen=(0,10,-2),shake=.10*(xq>.42)*math.exp(-max(0,xq-.42)*8))
# ---- 6. onze horas de treino
def tentativa(i,t,hx,k):
    """cada jeito que ele tenta: com as maos, de costas, de testa, com o pe, deitado"""
    j=i%5
    if j==0: return empurrando(t,hx,expr('bravo',ab=.5),t*3,1.6,k,olha=24)
    if j==1: return dk(idle(t,spine=(-16+2*math.sin(t*23),0,0),head=(-4,36,0),thighL=(-52,0,8),shinL=(50,0,0),thighR=(-34,0,-8),shinR=(26,0,0),bob=-1.1),expr('dor',ab=.4),(hx+1.6,0,0),-80,t,k,sem=('sword',),maos='aberta',hand=(('R',(-1.9,5.2,-.9)),('L',(1.9,5.2,-.9))))
    if j==2: return dk(idle(t,spine=(50+2*math.sin(t*25),0,0),head=(8,-26,0),thighL=(-44,0,5),shinL=(52,0,0),thighR=(22,0,-5),shinR=(16,0,0),armL=(-20,0,16),armR=(-20,0,-16),bob=-1.2),expr('vazio'),(hx-.9,0,0),80,t,k,sem=('sword',),maos='solta')
    if j==3: return dk(idle(t,spine=(-20,0,0),head=(6,-20,0),thighR=(-96+5*math.sin(t*25),0,0),shinR=(8,0,0),thighL=(-6,0,4),shinL=(20,0,0),bob=-.5),expr('bravo'),(hx-1.3,0,0),80,t,k,sem=('sword',),maos='punho',hand=(('R',(-1.8,6.0,1.0)),('L',(1.8,6.0,1.0))))
    pz,mv=no_ar(idle(0,thighL=(-34+16*math.sin(t*13),0,6),shinL=(34-16*math.sin(t*13),0,0),thighR=(-34-16*math.sin(t*13),0,-6),shinR=(34+16*math.sin(t*13),0,0),head=(26,0,0),armL=(20,0,50),armR=(20,0,-50)),(hx-1.4,1.75,0),(-84,0,0),82);return dk(pz,expr('dor',ab=.3),tuple(mv),82,t,k,sem=('sword',),maos='aberta')
def s_treino(u,D,t):
    e=em_('treino');b=e('só')-.14;c=e('cada')-.16;d=e('teve')-.14;f_=e('ainda')-.18
    if u<c:   # na cadeira, com o relogio disparado e a janela virando dia e noite
        k=min(1,max(0,(u-b)/(c-.12-b)));kk=k*k*(3-2*k);h=10.2+24*kk;z=rampa(u,b,b+.5);mu=rampa(u,b+.6,c);F,_=holofote((0,0,3),0)
        po=senta(t,bob=-1.0-.25*mu,spine=(4+15*mu+2*math.sin(t*3)*mu,0,7*mu),head=(-6-4*mu,8*(1-mu),(5-24*mu)));fc=mixe(expr('ironico'),mixe(expr('serio'),expr('dormindo'),rampa(mu,.45,.85)),rampa(u,b+.4,b+1.2))
        q,W=dk(po,fc,(0,0,1.),0,t,.35+.5*abs(math.sin(t*9))*(u>b),sem=('sword',),wind=.05,**(CRUZA if u<b+.5 else dict(hand=(('R',(-1.0,4.2-.3*mu,1.9)),('L',(1.0,4.2-.3*mu,1.9))),maos='solta')))
        L=[quarto_fundo(h%24,h*360),put(cadeira('#8a4a3a'),(0,0,.4),0,1.15),q];S_=luz_janela(h%24,1.0);n=1.35-.45*ceu_dia(h%24)[1]
        return tela(J_(*L),mix((.8,8.2,14.6),(.9,10.2,25.),z),mix((.1,7.6,0),(.9,10.0,0),z),mix(42,50,z),'quarto_h',[S_,(2,10,11,1.25*n,.92*n,.58*n,14),(6,16,-3,.8,.6,.4,9)],t=t,ext=20,cen=(0,6,0))
    px=3.0;hx=px-PR*.90-2.9;F,Z=holofote((-3,0,1),1.,10)
    if u<d:   # oito segundos por gravacao
        r=(u-c)/(d-.30-c);n=8-min(8,int(r*8.99)) if r<1 else 8;x=(r*8.99)%1 if r<1 else 1;zr=n==0;q,W=empurrando(t,hx,expr('dor',ab=.35),t*2.2,1.4,1.,olha=14);cor='#ff5a3a' if zr else '#ffd27a';L=[palco_mente(),pedra_em(px),q,suando(W,t),put(letras(str(n),6.6,.8,cor,e=1.3),(-7.6,12.9,4.),0,1+.30*max(0,1-x*4))]
        m=M();g=min(1,r) if r<1 else 0   # o arco do tempo, em volta do numero
        for i in range(40):
            if i/40<=1-g: a=2*math.pi*(i+.1)/40;b_=2*math.pi*(i+.9)/40;P=lambda R_,w:V(-7.6+R_*.86*math.sin(w),16.2+R_*.86*math.cos(w),3.9);m.quad(P(5.4,a),P(5.4,b_),P(4.8,b_),P(4.8,a),srgb(cor),'x');m.quad(P(4.8,a),P(4.8,b_),P(5.4,b_),P(5.4,a),srgb(cor),'x')
        if m.t: L.append(lum(static(m),1.6))
        z=sm((u-c)/(d-c));return tela(J_(*L),mix((-5.4,7.4,38),(-4.8,7.6,36),z),(-3.4,10.0,0),50,'mente',F+[(-7.6,16,8,.9,.6,.25,9)],luz=Z,t=t,ext=30,cen=(0,9,0),shake=.02)
    if u<f_:   # e a pedra no mesmo lugar
        i=int((u-d)/.27);q,W=tentativa(i,t,hx,.6+.4*math.sin(t*30));z=sm((u-d)/(f_-d));return tela(J_(palco_mente(),put(regua(),(0,0,5.2)),pedra_em(px),q,suando(W,t,6)),mix((-9.5,6.5,31),(-6.0,6.8,30),z),(-6.0,8.6,0),50,'mente',F,luz=Z,t=t,ext=30,cen=(0,9,0),shake=.05*(((u-d)/.27)%1<.3))
    fa=e('falhava')-.05;ap=rampa(u,fa,fa+.30);ca=rampa(u,fa+.18,fa+.75);x=(u-fa)/.5;k=np.clip(1-(x*10-np.arange(9)),0,1)*(1 if int(t*16)%3 or u<fa-.2 else .2)   # a touca apaga, e ele escorrega sentado
    if u<fa: q,W=empurrando(t,hx,expr('dor',ab=.6),t*1.5,2.,k,olha=20)
    else: q,W=dk(pm(idle(t,spine=(-12,0,0),thighL=(-40,0,8),shinL=(40,0,0),thighR=(-36,0,-8),shinR=(34,0,0),bob=-.8),no_chao(t,head=(12*ca,0,8*ca)),ca),mixe(expr('dor'),expr('triste'),ap),(hx+1.7,0,1.2),-46,t,k,sem=('sword',),wind=.04,maos='solta')
    A,h=W['head'];o=A@V(0,8.1,0)+h;return tela(J_(palco_mente(),pedra_em(px),q,suando(W,t,4,1-ap),motes(t,12,o+V(0,2.5,0),(2,3,2),5,'#8a8296',.12,1.8) if ap>.5 else None),mix((-6.4,7.4,24),(-6.8,6.0,20),sm((u-f_)/(D-f_))),mix((-5.0,8.0,0),(-5.6,6.2,0),ca),46,'mente',[tuple(v if j<3 or j>5 else v*(1-.35*ap) for j,v in enumerate(g)) for g in F],luz=[(P,c_,a_*(1-.5*ap),b_) for P,c_,a_,b_ in Z],t=t,ext=26,cen=(0,8,0))
# ---- 7. tudo atrapalha
PP=.34   # segundos entre uma batida de pe e outra
@unico
def alvo_chao(r=7.2):
    """circulo aceso no chao, com um xis no meio: aonde a pedra tem de chegar"""
    m=M()
    for i in range(36): a,b=2*math.pi*(i+.12)/36,2*math.pi*(i+.88)/36;m.quad(*[V(q*math.sin(g),.10,q*math.cos(g)) for q,g in((r-.6,a),(r,a),(r,b),(r-.6,b))],srgb('#ffc24a'),'x')
    [box(m,(0,.07,0),(.7,.08,r*1.3),'x',srgb('#ffc24a'),rot('y',a)) for a in(45,-45)];q=static(m);q[2][:]=1.3;return q
def s_atrapalha(u,D,t):
    e=em_('atrapalha');b=e('suor')-.14;c=e('cansaço')-.14;d=e('se')-.16;g=e('sem')-.10;h=e('sinal')-.16
    P1=5.0;hx=P1-PR*.90-2.9;Z0=FEIXE(P1+4.6,0,1.,5.,30);ouro=[(Z0,(1.,.78,.36),.14,30)];LA=(P1+5,5,6,1.6,1.05,.40,11);T0=e('bate')+.02
    alvo=put(alvo_chao(),(P1+3.6,0,1.6))
    if u<b:   # falta so um pouquinho
        z=sm(u/b);x=P1-1.1+1.1*sum(rampa(u,h_,h_+.3) for h_ in(.1,.6,1.2))/3;q,W=empurrando(t,x-PR*.90-2.9,mixe(expr('dor',ab=.3),expr('determinado',ab=.4),.5+.5*math.sin(t*4)),u*2.4,1.,1.,olha=12);F,Z=holofote((-2,0,1),1.,10)
        return tela(J_(palco_mente(),alvo,pedra_em(x),q,suando(W,t,3)),mix((1.4,6.2,44),(-.6,6.0,40.5),z),mix((-.6,8.8,0),(-1.4,8.8,0),z),50,'mente',F+[LA],luz=Z+ouro,t=t,ext=32,cen=(0,9,0))
    F,Z=holofote((hx+2,0,2),1.,8)
    if u<c:   # a gota de suor gigante
        ca=e('suor')+.16;x=u-ca;sl=e('atrapalha',1)+.02;k=rampa(u,sl,sl+.30);y=34*max(0,1-((x+.55)/.55)**2) if x<0 else 0;L=[palco_mente(),pedra_em(P1),alvo]
        if k<.02: q,W=empurrando(t,hx,'surpreso' if x>0 else expr('dor',ab=.3),u*2.4,1.,.9,olha=30 if x>0 else 12)
        else: pz,mv=no_ar(idle(0,armL=(-150,0,30),armR=(-150,0,-30),thighL=(18+20*math.sin(t*20)*(1-k),0,8),thighR=(18-20*math.sin(t*20)*(1-k),0,-8),head=(-46*k,-20,0)),mix((hx+.4,5.2,0),(hx-1.2,1.7,.8),k)+V(0,2.6*math.sin(math.pi*k),0),(30+56*k,0,0),70);q,W=dk(pz,'dor',tuple(mv),70,t,.3,sem=('sword',),maos='aberta')
        L+=[q,put(gota_suor(3.1),(hx+.2,y+2.4,4.2)) if x<0 else None,burst((hx+.2,.8,4.2),x,90,'#a8dcff',4,17,.34,.8),poca((hx+.2,0,2.6),6.0*livre(min(1,max(0,x)/.3)))]
        return tela(J_(*L),(hx+4.2,6.4,25),(hx+2.6,6.6,0),48,'mente',F,luz=Z,t=t,ext=26,cen=(0,8,0),shake=.45*math.exp(-max(0,x)*7)*(x>0)+.2*max(0,1-abs(u-sl-.3)/.12))
    if u<d:   # cansaco: escorrega pela pedra
        k=rampa(u,c+.15,e('cansaço',fim=True)+.25);q,W=dk(pm(idle(t,spine=(-12,0,0),head=(-8,0,-8),thighL=(-30,0,8),shinL=(30,0,0),thighR=(-26,0,-8),shinR=(24,0,0),bob=-.55),no_chao(t,spine=(-8,0,0),head=(-6,0,-16)),k),mixe(expr('dor',ab=.6),expr('dormindo',ab=.45),k),(hx+2.6,0,1.4),-34,t,.45,sem=('sword',),wind=.04,maos='solta')
        return tela(J_(palco_mente(),pedra_em(P1),q,poca((hx+.2,0,4.6),5.0),suando(W,t,6)),mix((hx+.4,8.0,21),(hx+.6,6.4,18),sm((u-c)/(d-c))),mix((hx+2.0,7.4,0),(hx+2.2,5.4,0),k),46,'mente',F,luz=Z,t=t,ext=24,cen=(0,8,0))
    fb=((u-T0)/PP)%1;alto=math.sin(math.pi*fb)**.7;ult=T0+PP*math.floor((u-T0)/PP);xb=u-ult
    if u<g:   # do lado de fora, o pe batendo sem ele perceber
        q,W=dk(senta(t,thighR=(-84-9*alto,0,-9),shinR=(sitp(t).get('shinR',(84,0,0))[0]-3*alto,0,0),spine=(4,0,0)),'serio',(1.2,0,-1.0),24,t,.9,sem=('sword',),wind=.03,hand=(('R',(-.95,4.3,1.9)),('L',(.95,4.3,1.9))),maos='solta');A,h_=W.get('shinR',W.get('footR',W['spine']));m=M();r_=1.2+9*xb;pe=V(-.1,0,2.6)
        [m.quad(*[pe+V(q_*math.sin(a),.14,q_*math.cos(a)) for q_,a in((r_,w),(r_+.3,w),(r_+.3,w+.21),(r_,w+.21))],srgb('#ffcf8a'),'x') for w in np.arange(0,6.28,.21)];L=[quarto_fundo(22.3),put(cadeira('#8a4a3a'),(1.2,0,-1.6),24,1.15),q,lum(static(m),1.3*max(0,1-xb/.26)),poeirao(pe,xb,12,int(ult*10),.10,.4,'#b8a0a0',.3)]
        z=sm((u-d)/(g-d));return tela(J_(*L),mix((-3.6,2.6,15.5),(-2.8,2.0,12.5),z),mix((.4,3.6,0),(.2,2.5,0),z),46,'quarto_h',[(-3,8,11,1.7,1.25,.8,14),(7,11,3,.5,.4,.4,12)],t=t,ext=16,cen=(0,4,0),shake=.10*max(0,1-xb/.1))
    sh=.55*max(0,1-xb/.12);tc=e('já')+.10;L=[]
    if u<h:   # la dentro, o palco inteiro pula
        s_=u-T0;po=idle(t,spine=(0,0,12*math.sin(t*9)),head=(-10,0,0),armL=(-120+40*math.sin(t*23),0,50),armR=(-120-40*math.sin(t*23),0,-50),thighL=(-30-30*alto,0,14),thighR=(-20-30*alto,0,-14),shinL=(50*alto,0,0),shinR=(50*alto,0,0));q,W=dk(po,expr('surpreso',ab=.5),(hx+.4,3.6*alto,2.2),38,t,.8,sem=('sword',),maos='aberta',wind=.3)
        dy=-1.0*max(0,1-xb/.10);L=[put(palco_mente(),(0,dy,0),0,1.,rot('z',2.6*(1 if int(s_/PP)%2 else -1)*max(0,1-xb/.2))),pedra_em(P1,y=2.4*alto,rola=.05*math.sin(t*9)),q,poeirao((hx+4,.1,3),xb,30,2,.4,.34,'#8d7f98',.6),put(alvo_chao(),(P1+3.6,dy,1.6))]
        return tela(J_(*L),(-1.5,6.4,38),(-1.2,8.6,0),50,'mente',F+[LA],luz=Z+ouro,t=t,ext=32,cen=(0,9,0),shake=sh)
    x=u-tc;an=min(1,max(0,(u-h)/(tc+.30-h)));rx=P1-(P1-hx-1.6)*an**1.7;L=[palco_mente(),alvo,pedra_em(rx,rola=(rx-P1)/(PR*.93))]   # a pedra volta por cima dele
    if x<0: q,W=dk(idle(t,head=(-14,40,0),armL=(-60,0,30),armR=(-60,0,-30)),expr('medo',ab=.5),(hx+.3,0,3.2),24,t,.9,sem=('sword',),maos='aberta',wind=.1);L.append(q)
    else:
        q=posed(de_brucos(t,cab=-74,bra=(1.,1.)),expr('vazio') if x>.75 else 'dor',(hx+.6,.95,6.6),6,t=t,wind=.05,sem=('sword','hat'),fala=False,maos='aberta');hq=min(1,max(0,x-.15)/.55);L+=[q[:3],touca_don(q[3],np.clip(1-(x*7-np.arange(9)),0,1),t),put(chapeu(),(hx+5.6,.25+15*hq*(1-hq)*(1.4),11.2-2*(1-hq)),200*(1-hq),1.14,rot('z',-40*(1-hq))@rot('x',14*(1-hq))),poeirao((hx+.6,.1,6),x,50,5,.55,1.1,'#8d7f98',.6)]
    zc=rampa(u,tc,tc+.6);return tela(J_(*L),mix((-1.5,6.4,38),(hx+3.0,10.6,32),zc),mix((-1.2,8.6,0),(hx+1.8,-.6,4),zc),mix(50,46,zc),'mente',F+[(hx+2,7,17,.9*zc,.7*zc,.55*zc,12)],luz=Z,t=t,ext=32,cen=(0,9,0),shake=.10+.8*math.exp(-max(0,x)*6)*(x>0) if x<.9 else 0)
# ---- 8. o atraso: as mortes prontas, com o relogio de bolso; depois, o golpe de longe
def _morte(s): x=min(.9999,(s.u/(s.D*.80))**.8)*9;return int(x),x-int(x)
def _ator_atraso(s,n,*a,**k):
    i,f=_morte(s);q=posed(*a,**k);return J_(q[:3],touca_don(q[3],(1. if f>.62 else .04) if s.u<s.D*.8 else .04,s.t))   # a touca so acende quando ele ja caiu
def _com_atraso(s,q,l):
    i,f=_morte(s);p=np.random.default_rng(i);p.uniform(-150,150);px=p.uniform(-1.5,1.5);an=math.pi+[.0,.5,-.45,.25,-.7,.7,-.2,.35,0][i%9];ey=V(15*math.sin(an),3+p.uniform(1,5),15*math.cos(an));k=sm((f-.18)/.4) if s.u<s.D*.8 else 1;d=V(px,4.6-1.6*k,2)-ey;d/=np.linalg.norm(d);g=30*(i+livre(min(1,max(0,f-.12)/.16))*(1.1-.1*min(1,f*2)))
    return J_(q,put(relogio_bolso(g),ey+d*52+V(0,13.2,0),0,1.2,rot('y',math.degrees(math.atan2(-d[0],-d[2])))@rot('z',3*math.sin(s.t*2)))),l
MORTES=usa('contador',textos={},ator=_ator_atraso,com=_com_atraso)
def corte_atraso(): return em('atraso','por')-.14
def tarde_atraso(): return em('atraso','segundo',1)+.10
def s_atraso(u,D,t):
    e=em_('atraso');b=corte_atraso()
    if MORTES.nome is None: MORTES.liga('atraso')
    ta=tarde_atraso()
    if u<ta: return MORTES(u,b,t)
    if u<b:   # caido em cima do relogio; so agora a touca acende, e sai uma faisquinha que nao serve para mais nada
        w=u-ta;k=acende(w-.10,9,.62);pf=w-.80;q,W=dk(fallpose(1),mixe(expr('dor'),expr('ironico',oy=.08),rampa(w,.12,.40)),(0,.95,0),4*math.sin(t),t,k*(1.1 if pf<0 else max(.15,1-pf*3)),wind=.05,sem=('sword',),maos={'R':'aberta','L':'solta'});L=[GREY,q,put(relogio_bolso(30*(9+math.floor(w/.42)+livre(min(1,(w%.42)/.12)))),(0,.05,-3.6),0,.62,rot('x',-90))]
        if pf>0: L.append(burst((-3.4,2.0,-4.4),pf,26,'#ffb040',5,5,.24,.5))
        z=sm(w/(b-ta));return tela(J_(*L),mix((1.4,21.5,-1.5),(.4,17.0,-2.6),z),mix((0,.8,-5.2),(0,.8,-5.6),z),46,'lua',[(2,7,1,1.5,1.2,.9,11),(0,3.4,-5.4,1.1*float(np.mean(k)),.8*float(np.mean(k)),.3*float(np.mean(k)),5)],t=t,ext=20,cen=(0,2,-2),expo=1.35)
    lo=e('longe')-.12;mf=e('forte')+.04;fs=e('tempo',fim=True)+.16
    if u<lo:   # ele corre para longe, e a espada bate onde ele estava
        w=u-b;z=sm(w/(lo-b));zz=-5+19*w/(lo-b);ca=.52;x=w-ca;br=mix([165],[52],min(1,(w/ca))**3)[0] if x<0 else 52
        q,W=dk(walk(t*17,1.75,spine=(24,0,0),head=(-20,6*math.sin(t*9),0)),expr('surpreso',ab=.35),(-1.2+.5*math.sin(t*4),.25*abs(math.sin(t*17)),zz),-4,t,.25,sem=('sword',),back=1.2,maos='aberta',hand=(('R',(-1.7,6.6+.8*math.sin(t*17),1.5)),('L',(1.7,6.6-.8*math.sin(t*17),1.5))))
        return tela(J_(forno(),chefe_tv(t,-9,br),q,poeirao((-2.4,.1,-6),x,70,5,.8,1.1,'#8a6a58',.7),motes(t,60,(0,10,-6),(26,20,20),4,'#ff8a3a',.09,2.4)),(1.6-.8*z,5.2,zz+17.5-2*z),(.3,8.6,zz-6),54,'forno',[(1,9,zz+7,1.5,1.05,.65,13),(0,16,-6,2.2,1.0,.4,20)],t=t,ext=34,cen=(0,8,0),shake=.05+.8*math.exp(-max(0,x)*7)*(x>0),expo=1.4)
    if u<mf-.04:   # a touca enche, bolinha por bolinha, durante um segundo inteiro
        w=(u-lo)/(mf-lo);k=acende(u-lo-.05,9,mf-lo-.20);q,W=dk(idle(t,spine=(8,0,0),head=(-8,-8,0),thighL=(-24,0,9),shinL=(24,0,0),thighR=(16,0,-9),shinR=(16,0,0),bob=-.35+.05*math.sin(t*40)*w),mixe(expr('determinado'),expr('bravo'),w),(0,0,8.),14,t,k,sem=('sword',),wind=.3+.4*w,maos='punho',hand=(('R',(-1.5,5.4,1.3)),('L',(1.5,5.4,1.3))));A,h=W['head'];o=A@V(0,8.5,0)+h;kk=float(np.mean(k))
        return tela(J_(forno(),q,motes(t,40,(0,8,4),(16,14,12),6,'#ffcf6a',.07,3.),motes(t,60,(0,10,-6),(26,20,20),4,'#ff8a3a',.09,2.4)),o+mix((1.9,-.9,11.5),(1.0,-.4,9.0),sm(w)),o+V(0,-1.2,0),46,'forno',[(o[0]+1,o[1]+1.4,o[2]+4.5,.5+1.05*kk,.38+.75*kk,.25+.28*kk,9),(6,8,14,1.4,.45,.25,14),(0,16,-8,2.0,.9,.4,18)],t=t,ext=26,cen=(0,8,2),shake=.02+.05*w,expo=1.36)
    x=u-mf+.04;k=1. if x<.55 else .35;vi=rampa(u,e('dava'),e('dava')+.3);q0=V(-2.7,0,8.);xs=u-fs   # o raio sai de longe
    L=[forno(),chefe_tv(t,-9,120-46*livre(min(1,max(0,x-.10)/.3))+46*rampa(u,mf+.5,fs-.1)),motes(t,60,(0,10,-6),(26,20,20),4,'#ff8a3a',.09,2.4)]
    if xs<0:
        rec=max(0,1-x/.4);q,W=dk(idle(t,spine=(4-14*rec,0,0),head=(-16-10*rec+14*vi,-6*vi,0),thighL=(-24,0,9),shinL=(24,0,0),thighR=(16,0,-9),shinR=(16,0,0),bob=-.35),mixe(expr('determinado'),expr('feliz'),vi),tuple(q0),158-128*vi,t,k,sem=('sword',),wind=.2+.9*rec,maos={'R':'aberta','L':'um' if vi>.5 else 'punho'},hand=(('R',mix((-.9,6.9,2.6),(-1.6,5.2,1.0),vi)),('L',mix((1.5,5.0,.6),(1.3,8.6,1.4),vi))));L.append(q);A,h=W['head'];o=A@V(0,8.5,1.7)+h;al=V(1.4,20.,-20.5)
        if x<.62:
            g=min(1,x/.10);f=o+(al-o)*g;lar=(1.0+.25*math.sin(t*60))*max(.02,1-max(0,x-.30)/.32);L+=[lum(vareta(o,f,lar*1.0,'#fff2c0'),3.),burst(al,x-.10,130,'#ffe39a',3,30,.5,1.1)]
            for j in range(5): c_=o+(f-o)*((j/5+x*2)%1);m=M();lathe(m,[(-.12,lar*1.5),(.12,lar*1.5)],'x',srgb('#ffb84a'),tuple(c_),align(V(0,1,0),al-o),seg=10,cap=(0,0));L.append(lum(static(m),2.2))
    else:
        L+=[poeirao((q0[0],.1,q0[2]),xs-.10,60,3,.75,1.1,'#8a6a58',.7)];hq=min(1,max(0,xs-.10)/.5);L.append(put(chapeu(),(q0[0]+6.0*hq,.3+14*hq*(1-hq)*1.2,q0[2]+3.6*hq),240*hq,1.14,rot('z',-30*(1-hq)))) if xs>.10 else None
    if xs>-.30: L.append(put(punho_gigante(),(q0[0],2.3+30*max(0,-xs+.10)/.40 if xs<.10 else 2.3,q0[2]),0,1.35,rot('x',90)))
    fl=max(0,1-x/.5);sb=rampa(u,fs-.55,fs);vz=rampa(u,e('dava')-.1,e('dava')+.35)
    return tela(J_(*L),mix(mix((1.0,4.6,25.5),(.2,4.8,27),min(1,x)),(-.6,6.0,29),vz),mix((.1,10.6,-6),(-1.2,8.2,2),vz),54,'forno',[(q0[0]+2,10,q0[2]+5,(1.7+3*fl)*(1-.55*sb),(1.25+2.3*fl)*(1-.55*sb),(.8+1.*fl)*(1-.55*sb),13+8*fl),(0,16,-8,2.0,.9,.4,18)],t=t,ext=34,cen=(0,8,-4),shake=.35*fl+1.1*math.exp(-max(0,xs-.10)*7)*(xs>.10),expo=1.38+.8*fl)
# ---- 9. dizem que e mentira
def _papeis(u,t0,t1,cai=None,n=24):
    """papeis de FAKE que grudam na tela do celular entre t0 e t1; cai: quando comecam a cair sozinhos"""
    r=np.random.default_rng(12);L=[];od=r.permutation(n);P=papel_fake()
    for i in range(n):
        x,y=[-2.55,0,2.55][i%3]+r.uniform(-.5,.5),15-1.92*(i//3)+r.uniform(-.4,.4);a=r.uniform(-24,24);k=od[i]/n;x0=u-(t0+(t1-t0)*k**.8);z=.45+.05*od[i]
        if x0<0: continue
        q=1+.55*max(0,1-x0/.09);w=0 if cai is None else u-(cai+.95*((i*7)%n)/n)
        if w>0: y=max(.12,y+.6*w-13*w*w);x+=1.3*math.sin(w*5+i);L.append(put(P,(x,y,z+2.6*min(1,w)+.12*(i%5)),0,1.,eul(min(88,190*w) if y>.2 else 88,0,a+60*w)))
        else: L.append(put(P,(x,y,z+(0 if x0>.09 else 1.2*(1-x0/.09))),0,q,rot('z',a)))
    return L
def s_fake(u,D,t):
    e=em_('fake');b=e('ela')-.14;c=e('explicou')-.22;t0=e('gente')-.12;t1=e('mentira',fim=True)-.05
    if u<b:
        L=[put(celular_(),(0,0,0))]+ao_vivo(t,-1,.6+.3*math.sin(t*3));z=sm(u/b);n=18+int(22*rampa(u,e('viralizou')-.2,e('viralizou')+.4))
        for i in range(n): a=(u*.62+i*.137)%1;x_=-4+8*((i*.618)%1)+.5*math.sin(i*2.3+t*2);L.append(put(coracao(('#e0323c','#ffb04a')[i%2]),(x_*(1 if u<.7 else 1.25),1.5+15*a,.5+.9*((i*.37)%1)),20*math.sin(t*3+i),.62*min(1,a*8)*min(1,(1-a)*4)*(1-rampa(u,t0+.5,t0+1.0))))
        L+=_papeis(u,t0,t1);g=9*math.sin(t*.9)-4;q=J_(*L);q=(q[0]@rot('y',g).T,q[1],q[2]);ult=max(0,1-((u-t0)/.085%1)*1.6) if t0<u<t1 else 0
        return tela(J_(q,palco_mente(),motes(t,40,(0,8,-3),(22,18,14),4,'#ffb050',.06,1.0)),mix((-1.6,9.0,24),(.6,9.0,28.5),rampa(u,.1,1.1)),mix((0,8.6,0),(0,8.0,0),z),47,'mente',[(0,11,10,1.35,1.0,.72,14),(0,9,-2.5,1.5,.9,.4,9),(-9,6,6,.5,.35,.7,12)],t=t,ext=22,cen=(0,8,0),shake=.10*ult)
    cel=J_(*([put(celular_(),(0,0,0))]+ao_vivo(t,-1,.7+.3*math.sin(t*3))+_papeis(u,t0,t1,c+.05 if u>c else None)));cel=put(cel,(-3.6,0,-7.5),14);d0=e('disse')-.05
    if u<c:   # ela puxa uma lousa e explica
        en=livre(min(1,max(0,u-b-.05)/.55));lx=1.3+15*(1-en);O=(lx,8.2,.04);L=[palco_mente(),cel,put(lousa(),(lx,0,0),0)];ts=[(d0,1.05),(d0+1.05,.35),(d0+1.40,.85),(d0+2.25,.85)];Kz=[min(1,max(0,(u-a_)/d_)) for a_,d_ in ts]
        g1,p1=giz(CABECA_GIZ,Kz[0],O);xs=np.linspace(0,1,60);g2,p2=giz(np.stack([.75+2.2*xs,1.6+.72*onda_certa(xs)],1),Kz[2],O,.12,'#ffcf6a');L+=[g1,g2];bl=_bolinha(.17)
        for i,(x_,y_) in enumerate(((-3.2,1.4),(-2.5,2.2),(-1.4,2.5),(-.5,2.2),(.05,1.5))):
            if Kz[1]*5>i: L.append((bl[0]+V(*O)+V(x_,y_,.05),np.tile(srgb('#ffcf6a'),(len(bl[2]),1)),np.full(len(bl[2]),1.3)))
        g3,p3=giz([(3.0,1.0),(2.8,.2),(2.5,-.4),(2.25,-.15),(2.5,-.4),(2.85,-.3)],min(1,Kz[3]*2.4),O);g4,p4=giz([(1.6,-1.2),(3.6,-1.2),(3.95,-2.3),(3.4,-2.5),(3.0,-2.0),(2.2,-2.0),(1.8,-2.5),(1.25,-2.3),(1.6,-1.2)],max(0,Kz[3]*1.7-.7),O);L+=[g3,g4]
        if Kz[3]>.95: q_=bl[0]*1.5+V(*O)+V(3.2,-1.6,.05);L.append((q_,np.tile(srgb('#ff6a3a'),(len(bl[2]),1)),np.full(len(bl[2]),1.8)))
        pt=p1 if Kz[1]<=0 else(V(*O)+V(-1.4,2.4,0) if Kz[2]<=0 else(p2 if Kz[3]<=0 else(p3 if Kz[3]*2.4<1 else p4)));ho=V(-4.6+.30*(pt[0]-O[0]),0,3.6)
        if u<d0: q,I_=sombra_dela(t,idle(t,spine=(-6*(1-en),0,0)),(lx-6.6+.8*(1-en),0,2.6),112-20*en,.8,1.,hand=(('R',(-.3,6.4,2.8)),('L',(.9,6.2,2.6))),maos='punho')
        else: al_=pt-(ho+V(0,5.9,0));y_=math.radians(142);lo_=rot('y',-142)@al_;lo_=lo_/max(1.,np.linalg.norm(lo_)/3.1);q,I_=sombra_dela(t,idle(t,head=(-6,0,0)),tuple(ho),142,.8+.2*math.sin(t*4),1.,hand=(('R',(lo_[0],5.9+lo_[1],lo_[2])),),maos={'R':'pinca','L':'solta'});A,h_=I_['W']['spine'];pm_=I_['g'](A@V(lo_[0],5.9+lo_[1],lo_[2])+h_);L.append(vareta(pm_,pt,.13,'#d9b77a'))
        L.append(q);z=sm((u-b)/(c-b));return tela(J_(*L),mix((-1.4,8.2,31),(.6,8.4,26.5),z),mix((-.4,8.2,0),(.3,8.4,0),z),48,'mente',[(1,13,9,1.7,1.3,.85,16),(-5,8,8,.5,.4,.45,11),(-4,9,-4,.7,.45,.25,9)],t=t,ext=24,cen=(0,8,-1))
    x=u-c;z=sm(x/(D-c));q,I_=sombra_dela(t,idle(t),(3.4,0,1.6),-150,1.,1.,**CRUZA);L=[palco_mente(),cel,q]   # e os papeis caem sozinhos
    return tela(J_(*L),mix((1.6,7.8,27),(.4,8.4,23.5),z),mix((-1.2,8.2,0),(-1.5,8.6,0),z),50,'mente',[(-3,12,6,1.7,1.25,.8,15),(4,10,8,.45,.36,.42,10),(-4,9,-4,1.2,.75,.35,9),luz_na(I_['W'],.8,(0,9.2,-2.6),I_['g'],5.)],t=t,ext=24,cen=(0,8,-2))
# ---- 10. sendo justo: o controle ainda andava
def heroi(t,o,yaw,pose,s=1.,h=(-1.5,5.2,1.6),R=None,k=0.,**a):
    """o guerreiro do jogo com a espada na mao. h: a mao, no corpo; R: giro da espada; k: brilho dela"""
    q,I_=aventureiro('jogador','guerreiro',pose,'determinado',o,yaw,t,s,hand=(('R',h),),maos={'R':'segurar','L':'punho'},**a);A,b=I_['W']['spine'];P=I_['g'](A@V(*h)+b);R_=rot('y',yaw)@(I if R is None else R);e=espada_jogo();return J_(q,put((e[0],e[1]*(1+.6*k),np.full(len(e[2]),1.6*k)),P,0,s*1.15,R_)),P,P+R_@V(0,3.4,0)*s
def linha(a,b,t,k=1.,alto=0.,cor='#ffcf72',r=.09): a,b=V(*a),V(*b);s=np.linspace(0,1,24)[:,None];P=a*(1-s)+b*s+V(0,1,0)*alto*4*s*(1-s);return fio(P,t,0,max(.02,k),r,cor)
def s_cortina(u,D,t):
    e=em_('cortina');b=e('nessa')-.02;c=e('ataque')-.22
    if u<c:
        pu=rampa(u,e('com')-.05,e('você')+.45);ab=livre(max(0,(u-e('você')+.05)/.75));z=rampa(u,e('você')-.15,e('você')+.65);L=[_palco(),pano(min(1,ab),t)]   # ele levanta o dedo e puxa a cortina
        dx=-1.0-8.6*livre(max(0,(u-e('você')+.05)/.95));q,W=dk(idle(t,spine=(0,-14*pu,-5*pu),head=(-2,10*(1-pu)+8*math.sin(t*3)*(1-pu),0)),expr('serio',altL=.2,altR=.2),(dx,0,5.6),-24*pu,t,.6,sem=('sword',),wind=.06,maos={'R':'um','L':'punho'} if pu<.4 else 'punho',pulso={'R':((0,1,.1),(0,.1,1))} if pu<.4 else None,hand=(('R',mix((-1.6,7.4,1.7),(-2.6,6.6,.4),pu)),('L',mix((1.5,4.8,.8),(-.4,6.6,1.9),pu))));L.append(q)
        if ab>.05:   # as duas maos de sombra mexem so a alavanca de andar
            mv=V(.16*math.sin(t*3.2),0,-.17);cc=V(0,6.4,-1.5);R=rot('x',52);G2=lambda p:R@(V(*p)*2.6)+cc;L.append(put(controle('#c04a3c'),cc,0,2.6,R));st=G2((-.52+mv[0],.62,.36+mv[2]));m=M();lathe(m,[(0,.60),(.18,.52)],'x',srgb('#ffb84a'),tuple(st),R,seg=12);L.append(lum(static(m),1.5))
            L+=[noite_mao(st+V(-.15,.35,.35),t,'apontar',1.9,eul(0,20,0)@rot('z',52)@rot('x',-10),lado=1),noite_mao(G2((1.45,.25,.25))+V(.2,.1,.5),t,'segurar',1.9,eul(0,-20,0)@rot('z',-52)@rot('x',-10),lado=-1)]
            w=walk(t*7,1.35);gy=11.2;m=M();[box(m,(-4.5+1.5*i,gy-.45,-6),(1.46,.9,4.2),'x',srgb('#6a5a5c')*don.rng.uniform(.85,1.15)) for i in range(7)];L.append(static(m));h,P,_=heroi(t,(0,gy,-6),24+30*math.sin(t*1.6),w,.86,(-1.4,4.4,.9),eul(118,0,-14));L.append(h);kl=rampa(u,e('andava')-.55,e('andava')-.1);L.append(linha(st+V(0,.2,.1),(0,gy+.35,-4.4),t,kl,.5,r=.13)) if kl>.02 else None;L.append(anel_chao((0,gy,-6),1.7+.25*math.sin(t*7),.3,'#ffcf72',1.4*kl)) if kl>.5 else None
        return tela(J_(*L),mix((.4,8.2,21.5),(1.0,10.8,27-1.6*sm((u-b)/(c-b))),z),mix((0,8.0,0),(0,9.5,0),z),48,'mente',[(0,14,14,1.7,1.25,.78,18),(0,15,0,1.35*ab,1.0*ab,.65*ab,14),(-8,8,9,.5,.4,.6,12)],t=t,ext=26,cen=(0,9,0))
    x=u-e('cabeça')-.02;z=sm((u-c)/(D-c));kt=.35+.65*rampa(u,e('ataque')-.05,e('ataque')+.3);q,I_=sombra_dela(t,senta(t,head=(-8,0,0)),(-2.9,0,8.4),158,kt,1.02,hand=(('R',(-.74,4.7,1.9)),('L',(.74,4.7,1.9))),maos='segurar');fl=max(0,1-x/.4) if x>0 else 0
    pr=rampa(u,e('saía')-.2,e('cabeça')-.05);go=livre(min(1,max(0,x)/.14));h_=mix((-1.5,5.6,1.4),(-1.6,8.6,-.2),pr)*(1-go)+V(-.3,5.4,2.6)*go;R=eul(*(mix((20,0,0),(-38,0,-8),pr)*(1-go)+V(104,0,0)*go));h,P,pp=heroi(t,(2.6,3.2,-4.),-18,idle(t,spine=(-8*pr+22*go,0,0),thighL=(-30*go,0,8),thighR=(20*go,0,-8),shinL=(28*go,0,0),shinR=(16*go,0,0),bob=-.4*go),1.12,h_,R,.25+.75*pr)
    m=M();[box(m,(-3.4+1.5*i,2.7,-4),(1.46,.9,6),'x',srgb('#6a5a5c')*don.rng.uniform(.85,1.15)) for i in range(9)];A,hb=I_['W']['head'];o=I_['g'](A@V(.3,9.7,0)+hb);kl=rampa(u,e('ataque')+.02,e('ataque')+.5);L=[_palco(),pano(1.,t),static(m),q,put(cadeira('#4a4668'),(-2.9,0,8.6),158,1.15),h,linha(o,pp,t,kl,1.6,r=.13)]
    if x>0: L+=[burst(pp,x,46,'#ffe09a',3,20,.30,.8),anel_chao((2.6,3.2,-4),2+22*x,.8,'#ffd27a',2.2*max(0,1-x/.5))]
    return tela(J_(*L),mix((-4.6,9.6,24.5),(-3.6,9.6,22.5),z),mix((.3,9.2,0),(.6,9.2,0),z),48,'mente',[(3,13,5,1.6+3*fl,1.2+2.3*fl,.75+fl,15),(-6,11,14,.55,.45,.6,11),luz_na(I_['W'],1.1*kt,(0,9.6,-2.4),I_['g'],5.)],t=t,ext=26,cen=(0,8,2),shake=.3*fl)
# ---- 11. zerou
def tv_petalas(t,k):
    """so as petalas, na tela dela. k 0..1: vida que falta tirar"""
    c=mix(srgb('#5a1418'),srgb('#c98a2c'),1-k);return tela(J_(forno('#5a3a3c'),petalas(t*1.4,260,(0,10,-4),(30,24,22),3,('#d02a30','#a31820','#e8484a'),.60,(5,-1.2,1.),.35)),(0,7,19),(0,11,-10),58,'forno',[(0,14,-2,*(3.2*c+.3),22)],t=t,ext=34,cen=(0,10,-8),expo=1.4)
def vida_zerou(u):
    e=em_('zerou');return float(np.interp(u,[0,e('em'),e('derrubou'),e('malenia'),e('chefe'),e('mata'),e('jogadores',fim=True)-.10],[.62,.55,.42,.27,.18,.07,0]))
def s_zerou(u,D,t):
    e=em_('zerou');b=e('logo')-.26;fz=e('jogadores',fim=True)-.10
    if u<b:   # as petalas saem da tela e tomam o quarto; a barra esvazia devagar
        k=vida_zerou(u);x=u-fz;fl=max(0,1-abs(x)/.18) if x<0 else max(0,1-x/.6);z=sm(u/b);kt=np.clip((1-k)*1.15*NB-np.arange(NB),0,1)*(.8+.2*math.sin(t*9)) if x<0 else 1.3
        q,I_=sombra_dela(t,senta(t,spine=(8,0,0),head=(-8,-10,0)),tuple(OD+V(.75,.1,.3)),146,kt,1.06,hand=(('R',(.50,5.0,1.45)),('L',(-.50,5.3,1.30))),maos='punho')
        L=[quarto(),na_tv(lambda:tv_petalas(t,k)),put(cadeira('#4a4668'),OD+V(.6,.1,.6),146,1.18),q,petalas(t,150,(0,9,4),(20,20,20),5,('#d02a30','#a31820','#e8484a'),.30,(1.5,-1.4,3.2),.25)];r_=1.6+.9*(1-k)
        if x>0: L.append(burst(TVC+V(0,0,1),x,120,'#ffe2a0',3,30,.45,1.1))
        return tela(J_(*L),mix(CAMQ[0]+V(-1.6,.6,1.5),CAMQ[0]+V(-1.8,-.2,-2.6),z),CAMQ[1]+V(-.2,-.1,0),CAMQ[2],'quarto_h',[*luzq(t,r_+4*fl,(1.5+.2*(1-k),.45+.6*(1-k),.35)),luz_na(I_['W'],1.1*float(np.mean(kt)),(1.0,9.4,-2.4),I_['g'],5.)],t=t,ext=26,cen=(0,8,2),shake=.03+.35*fl,expo=1.34+1.6*fl)
    w=u-b;z=sm(w/(D-b));le=rampa(u,b+.05,b+.75);mb=rampa(u,b+.55,b+1.05);oz=1+.10*math.sin(t*3)   # ela se levanta, e o quarto fica dourado
    q,I_=sombra_dela(t,pm(senta(t),idle(t,head=(-4+3*math.sin(t*7)*mb,0,4*math.sin(t*2.3)),spine=(3*mb,0,0),bob=.16*abs(math.sin(t*6))*mb),le),(0,0,2.2),0,1.35,1.05,hand=(('R',mix((-.9,4.4,1.9),(-.42,6.75,1.55),mb)),('L',mix((.9,4.4,1.9),(.42,6.75,1.55),mb))),maos='aberta',pulso={'R':((.35,.9,.1),(.2,0,-1)),'L':((-.35,.9,.1),(-.2,0,-1))} if mb>.3 else None)
    o_=slab((0,0,0),(TVW,TVH,.02),'#ffd98a',1.7);L=[quarto(),put(o_,TVC),put(cadeira('#4a4668'),(0,0,1.2),0,1.18),q,petalas(t,130,(0,10,4),(20,22,16),5,('#ffb83a','#ffd670','#f08a3a'),.26,(.6,-1.6,.3),1.1),confete(t,1.,0.)]
    return tela(J_(*L),mix((-.8,6.2,20.5),(.6,7.2,22.5),z),mix((0,7.4,0),(0,9.2,0),z),50,{**G['quarto_h'],'amb':((.15,.095,.035),(.36,.225,.070)),'sunc':(.60,.40,.13,.5)},[(0,13,-4,3.4*oz,2.3*oz,.85*oz,24),(-9,10,8,1.7,1.1,.4,17),(9,10,8,1.7,1.1,.4,17)],luz=[([V(-7,17,-8),V(7,17,-8),V(12,0,4),V(-12,0,4)],(1.,.80,.40),.16,60)],t=t,ext=24,cen=(0,8,0),expo=1.45)
# ---- 12. o controle vai para a gaveta
def tv_heroi(u,t):
    """o guerreiro na tela obedece: a mente ataca, a voz faz brilhar, os olhos viram, a cabeca faz ele se esquivar"""
    e=em_('gaveta');xm=u-e('mente')-.12;xv=u-e('voz')-.12;xo=u-e('olhos')-.12;xc=u-e('cabeça')-.14;fi=rampa(u,e('nenhuma')-.05,e('nenhuma')+.2);go=livre(min(1,max(0,xm)/.13))*(1-rampa(xm,.35,.6));sb=rampa(xv,0,.15)*(1-rampa(xv,.38,.55));lv=rampa(xc,0,.32)*(1-.0);pul=math.sin(math.pi*min(1,max(0,xc)/.36))
    sb=max(sb,fi);h=V(-1.5,5.4,1.4)*(1-go)*(1-sb)+V(-.3,5.2,2.8)*go+V(-1.4,9.2,.4)*sb;R=eul(*(V(28,0,14)*(1-go)*(1-sb)+V(104,0,0)*go));yw=46*(rampa(xo,0,.12)-2*rampa(xo,.22,.40)+rampa(xo,.55,.75))
    q,P,pp=heroi(t,(-2.5+5.4*lv,2.4*pul+.5*sb*abs(math.sin(t*9)),0),yw,idle(t,spine=(16*go,0,-24*pul),thighL=(-26*go-40*pul,0,8),thighR=(16*go-40*pul,0,-8),shinL=(24*go+56*pul,0,0),shinR=(16*go+56*pul,0,0),bob=-.3*go),1.18,h,R,max(go,sb));L=[forno(),q,motes(t,50,(0,9,-4),(24,18,14),4,'#ff8a3a',.09,2.4)]
    if 0<xm<.6: L+=[burst(pp,xm,70,'#ffe09a',3,24,.4,.9),anel_chao((-2.5,0,0),2+20*xm,.8,'#ffd27a',2.2*max(0,1-xm/.5))]
    if xv>0 and xv<.8: L+=[anel_chao((-2.5,0,0),2.2+1.2*xv,.5,'#ffe9b0',2.*max(0,1-xv/.7)),motes(t*3,40,(-2.5,5,0),(4,9,4),8,'#ffe9b0',.12,3.)]
    if 0<xo<.75: b=_bolinha(.35);o=V(-2.5+8*math.sin(math.radians(yw)),7,3);L.append((b[0]+o,np.tile(srgb('#fff2d0'),(len(b[2]),1)),np.full(len(b[2]),3.)))
    return tela(J_(*L),(0,6.8,17.5),(0,6.9,0),46,'forno',[(0,12,9,1.8,1.3,.8,16),(0,14,-6,1.6,.8,.4,16)],t=t,ext=28,cen=(0,7,-3),expo=1.5)
def s_gaveta(u,D,t):
    e=em_('gaveta');fe=e('vez')+.06;b=fe+.24
    if u<b:   # o controle entra na gaveta, e ela fecha
        so=e('largou')+.22;d=min(1,u/so);z=sm(u/b);ab=4.3*(1-min(1,max(0,(u-(fe-.30))/.30))**1.6);cc=mix((0,12.6,3.2),(0,5.75,1.65),livre(d)**1.5) if u<so else V(0,5.7,ab-2.65);x=u-fe
        L=[quarto_fundo(22.6),put(gaveteiro(),(0,0,0)),put(gaveta_(),(0,0,ab)),put(controle('#c04a3c'),cc,0,1.6,rot('y',10)@rot('x',14*(1-d)))];su=rampa(u,so+.02,so+.30);em_p=rampa(u,fe-.62,fe-.34)
        if em_p<=0: L.append(noite_mao(cc+V(1.9,.55,.2)+V(2.5,7.5,1.0)*su,t,('segurar','aberta',min(1,su*3)),2.0,eul(0,-14,0)@rot('z',-34)@rot('x',-12)))
        else: L.append(noite_mao(mix((6,12,8),(1.6,7.2,ab+.75),em_p)+V(0,0,1.8*rampa(u,fe+.03,b)),t,'reta',2.0,eul(0,-26,0)@rot('x',-62)))
        return tela(J_(*L),mix((1.8,17.5,18.5),(1.2,15.5,17.5),z),mix((0,7.0,1),(0,6.0,1),z),46,'quarto_h',[(-3,14,10,1.8,1.3,.82,15),(7,10,8,.5,.45,.75,12),(0,13,-4,.6,.45,.4,10)],t=t,ext=18,cen=(0,6,0),shake=.25*math.exp(-max(0,x)*11)*(x>0))
    vm,vv,vo,vc=e('mente'),e('voz'),e('olhos'),e('cabeça');nm=rampa(u,e('nenhuma')-.12,e('nenhuma')+.12);z=sm((u-b)/(D-b));inc=rampa(u,vc-.16,vc+.08)*(1-rampa(u,vc+.62,vc+.9));ko=rampa(u,vo-.06,vo+.06);km=.35+.95*max(0,1-abs(u-vm-.1)/.35)+.45*nm
    o_=(-2.5,0,5.2);hd=dict(hand=(('R',mix((-.8,4.35,1.75),(-2.5,6.9,1.5),nm)),('L',mix((.8,4.35,1.75),(2.5,6.9,1.5),nm))),maos='aberta' if nm>.3 else 'solta',pulso={'R':((0,1,.1),(0,0,1)),'L':((0,1,.1),(0,0,1))} if nm>.3 else None)
    q,I_=sombra_dela(t,senta(t,spine=(0,0,-5*inc),head=(-6,-4,-25*inc)),o_,52,km,1.08,**hd);A,h=I_['W']['head'];g=lambda p:I_['g'](A@V(*p)+h);L=[quarto(),na_tv(lambda:tv_heroi(u,t)),put(cadeira('#4a4668'),V(*o_)+V(-.1,.1,-.2),52,1.2),q];tv=TVC+V(-1.6,-1.6,.5)
    if ko>0: bl=_bolinha(.20);L+=[(bl[0]*(1+.8*max(0,1-abs(u-vo-.1)/.2))+g((s_*.52,8.16,1.36)),np.tile(srgb('#fff2d0'),(len(bl[2]),1)),np.full(len(bl[2]),3.*ko)) for s_ in(-1,1)]   # os olhos viram dois pontos de luz
    if vm-.05<u<vm+.55: L.append(linha(g((.2,9.75,.3)),tv+V(-.6,.8,0),t,rampa(u,vm-.05,vm+.13),1.0,r=.13))
    xv=u-vv
    if -.05<xv<.95:   # a voz vira uma onda no ar
        a_,b_=g((0,7.5,1.7)),tv+V(.6,0,.6);s_=np.linspace(0,1,130);k0,k1=max(0,(xv-.45)/.4),min(1,(xv+.05)/.28);s_=s_[(s_>=k0)&(s_<=k1)]
        if len(s_)>2: L.append(fita_luz(a_[None]*(1-s_)[:,None]+b_[None]*s_[:,None]+V(0,1,0)*(.95*np.sin(s_*34-t*30)*np.sin(np.pi*np.clip(s_*1.05,0,1))*(.6+.4*np.sin(s_*9+t*5)))[:,None],.22,'#ffb04a',2.4))
    if vc-.1<u<vc+.7: k=rampa(u,vc-.1,vc+.12);P=[g((0,8.15,0))+V(2.5*math.sin(a),2.5*math.cos(a),1.2) for a in np.linspace(.05,.05+1.15*k,18)];L+=[fita_luz(P,.20,'#ffcf6a',2.2),]
    f_=1.6+.5*max(0,1-abs(u-vm-.2)/.2)
    return tela(J_(*L),CAMQ[0]+V(-1.0+.4*z,.0,3.6-2.6*z),CAMQ[1]+V(-.25,-.1,0),CAMQ[2],'quarto_h',[*luzq(t,f_,(1.6,.95,.50)),luz_na(I_['W'],.9*km,(.6,9.3,2.6),I_['g'],5.)],t=t,ext=26,cen=(0,8,2))
# ---- 13. a vitrine
def _rua_atras(): a,l=rua_hoje();return put(join(a,l),(0,0,17),180)
def s_vitrine(u,D,t):
    e=em_('vitrine');b=e('não')-.12;c=e('essas')-.26;O=V(-.9,0,5.6);TQ=V(1.25,2.75,-.9);acl=e('espera')-.05;k=acende(u-acl,NB,1.0) if u>c else 0.*np.ones(NB)
    so=rampa(u,e('ajude')-.35,e('ajude')+.35);oy=.05;f_=mixe(expr('sereno',oy=oy),expr('feliz',oy=oy),so) if u>c else expr('curioso',oy=.06);hl=dict(hand=(('R',(-.66,4.12,1.72)),('L',(.66,4.12,1.72))),maos='solta')   # as maos ficam paradas no colo
    q,I_=morador('aluno',senta(t,spine=(1,0,0),head=(-7+2*math.sin(t*.9)-3*so,(6*math.sin(t*.7) if u<b else 0),0)),f_,tuple(O),184 if u<c else 180,t,.98,**hl);L=[fachada_jogos(),put(cadeira_rodas(),O,184 if u<c else 180),q,put(pedestal(),TQ),touca_em({'head':(I,V(0,0,0))},k,t,lambda p:p-CABECA+TQ+V(0,2.75,0),1.0),put(videogame('#34353f'),(-3.8,2.65,-1.3),8,.95),put(controle('#c04a3c'),(-1.0,3.5,-1.1),-16,1.0,rot('y',-16)@rot('x',58))]
    LJ=[(0,10.5,-3,1.9,1.4,.85,13),(0,7.5,2.5,1.05,.78,.48,11)]
    if u<b: z=sm(u/b);return tela(J_(*L),mix((-6.4,7.4,26),(-3.8,7.2,21.5),z),mix((.2,8.6,0),(.1,8.0,0),z),50,'rua_n',LJ+[(-6,8,14,.40,.42,.75,14)],t=t,ext=26,cen=(0,8,3),expo=1.4)
    if u<c: z=sm((u-b)/(c-b));return tela(J_(*L),mix((7.6,6.6,1.0),(6.4,6.0,1.3),z),O+mix((0,5.2,-.6),(.1,4.9,-.8),z),46,'rua_n',[(1,8,1.2,1.9,1.45,.92,11),(8,9,10,.55,.55,.85,12)],t=t,ext=22,cen=(0,6,4),expo=1.4)
    z=sm((u-c)/(D-c));mk=float(np.mean(k));A,h=I_['W']['head'];o=I_['g'](A@CABECA+h)   # de dentro da loja: a luz da touca chega no rosto
    return tela(J_(*L,_rua_atras()),mix((.2,7.3,-7.1),(.05,7.0,-6.6),z),mix((.1,5.9,5),(0,6.0,5),z),50,'rua_n',[(o[0]+.8,o[1]+.6,o[2]-3.4,.55+1.5*mk,.45+1.0*mk,.36+.38*mk,8),(TQ[0],TQ[1]+3,TQ[2]-1.6,.5+.8*mk,.4+.5*mk,.25+.2*mk,6),(-6,9,9,.3,.32,.62,12)],t=t,ext=24,cen=(0,6,4),expo=1.4)
G['rua_n']=dict(sun=(-.35,.7,.6),sunc=(.14,.17,.34,.5),amb=((.034,.034,.060),(.075,.080,.150)),fog=((.035,.038,.075),.009,(.016,.018,.040),.9),expo=1.36,bloom=.65)
# ---- 14. o aliado de luz chega com a touca
ALI=(-3.9,0,-.9)
def _ator_aliado(s,n,*a,**k): return put(a[0],V(*ALI)+V(0,.05*math.sin(2*s.t),0),62) if n=='f0' else None   # o aliado mais perto, para caber no quadro
def _com_aliado(s,q,l):
    gh=sm((s.u-s.D*.42)/(s.D*.08))*(1-sm((s.u-s.D*.86)/(s.D*.1)))
    if gh<=.3: return q,l
    k=acende(s.u-s.D*.50,NB,.7);T=touca(np.maximum(k,.05)*1.2,s.t,1.12);R=rot('y',62)@rot('x',10);return J_(q,(T[0]@R.T+V(*ALI)+V(0,.05*math.sin(2*s.t),0)+rot('y',62)@V(*CAB_ALIADO),T[1],T[2])),l+[(ALI[0]+1,8.6,ALI[2]+2.4,1.2*gh,.8*gh,.3*gh,5)]
CAB_ALIADO=(0,7.5,.3)
# ---- 15. so com a forca do pensamento. Termina no primeiro quadro do gancho
def tv_chefes(i,t):
    """tres chefes nossos, em silhueta, um de cada vez"""
    if i==0: q,eye,at,fv=chefe_tv(t,-9,150),(0,6.5,19),(.6,12.5,-10),58
    elif i==1: q,eye,at,fv=chefe_tv(t,-9,60),(4,20,2),(2,23.5,-24),40
    else: q,eye,at,fv=J_(put(giant(t,170),(-9,-1,-30),160,.9),put(giant(t+1,120),(11,-1,-32),200,1.05),put(giant(t+2,60),(1,-1,-26),180,1.15)),(0,5,19),(.6,14,-10),62
    return tela(J_(forno(),sombrio(q,.35),motes(t,50,(0,10,-6),(26,20,20),4,'#ff8a3a',.09,2.4)),eye,at,fv,'forno',[(0,18,-34,3.4,1.5,.6,26)],t=t,ext=36,cen=(0,12,-14),expo=1.5)
TRV=.80   # quanto dura a volta ao gancho
def s_forca(u,D,t):
    e=em_('forca');b=e('escreve')-.14;c=e('tenta')-.24;tr=D-TRV;tt=u-D
    if u<c:   # a pergunta, com os chefes passando na televisao
        i=0 if u<e('qual')-.06 else(1 if u<e('enfrentar')-.06 else 2);z=sm(u/b);ap=rampa(u,b-.05,b+.18);bx=.35*abs(math.sin((u-b)*9))*ap*(1-rampa(u,b+1.0,c));ch=rampa(u,e('qual')-.1,e('qual')+.15)*(1-rampa(u,b-.35,b-.1))
        po=idle(t,spine=(8+8*ap,-8*ch,0),head=(-6-2*ap,8*math.sin(t*1.6)*(1-ap)+10*ch,-7*(1-ap)+3*ap));q,W=dk(po,mixe(expr('curioso'),expr('confiante'),ap),(-.2,0,3.0),0,t,.75+.25*math.sin(t*5),sem=('sword',),wind=.06,maos={'R':'apontar' if ap>.4 or ch>.4 else 'aberta','L':'apontar' if ap>.4 else 'solta'},hand=(('R',mix(mix((-1.8,5.6,1.5),(-2.3,7.6,.2),ch),(-1.0,4.6-bx,2.2),ap)),('L',mix((1.55,4.7,.8),(1.0,4.6-bx,2.2),ap))),pulso={'R':((0,-1,.25),(0,-.2,-1)),'L':((0,-1,.25),(0,-.2,-1))} if ap>.4 else({'R':((-.15,.65,-.7),(.3,.5,.8))} if ch>.4 else None))
        return tela(J_(quarto(),na_tv(lambda:tv_chefes(i,t)),q),mix(mix((-1.0,8.2,17.5),(.6,8.4,18.5),z),(.2,8.9,15.6),ap),mix((0,8.8,0),(0,7.6,0),ap),48,'quarto_h',[(2,11,12,1.6,1.15,.75,15),(0,12.5,-4.5,1.6,.75,.35,12),(-9,9,8,.4,.38,.7,12)],t=t,ext=20,cen=(0,6,0))
    H=V(3.0,9.3,7.0);w=u-c;fz=rampa(u,c+.1,e('força')+.3)*(1-rampa(u,tr-.75,tr-.45));mx=max(0,1-abs(u-e('força')-.25)/.45);x=u-tr;L=[quarto()]   # ele e o coracao gigante
    li=rampa(u,tr-.02,tr+.10);vol=sm((u-tr+.25)/(TRV+.20))
    if li>0: L+=[na_tv(lambda:tv_soco(.1+.0*u,tt)),tela_sai(tt,.6*rampa(u,D-.16,D-.03)) if u>D-.16 else None,put(soco_sai(0,tt),(0,0,-15*min(1,-tt/.62)**1.3))]
    else: L.append(tela_apagada(0))
    L.append(put(sofa_baixo(),OD+V(-.2,0,0),YD))
    if x<.30:
        vi=rampa(x,.02,.26);tre=.05*math.sin(t*47)*fz;q,W=dk(senta(t,spine=(14*fz+1.5*math.sin(t*33)*fz,0,0),head=(-6+8*fz-10*vi,(-4-20*vi)*(1),2.5*math.sin(t*37)*fz),bob=-1.15+tre),mixe(mixe(mixe(expr('determinado'),expr('bravo',ab=.0),fz),expr('dor',ab=.7),mx),mixe(expr('serio'),expr('surpreso'),vi),max(vi,1-rampa(u,tr-.75,tr-.45) if u<tr-.75 else 1) if u>tr-.75 else 0),tuple(OD),56+(YD-56)*vi,t,(.45+.75*fz)*(.85+.15*math.sin(t*29)),sem=('sword',),wind=.05+.3*mx,maos='punho' if vi<.3 else 'aberta',hand=(('R',(-1.5,5.3+tre*3,1.5)),('L',(1.5,5.3-tre*3,1.5))))
        L+=[q,suando(W,t,6,fz)];zu=.16*math.sin(t*53)*fz;s_=2.9*(1+.02*math.sin(t*41)*fz)*livre(min(1,(w+.05)/.25))
        if x<.02: L.append(put(coracao(),H+V(zu*.5,zu+.35*mx,0),0,s_,rot('y',-24)@rot('z',5*math.sin(t*45)*fz)))   # treme, e nao sai do lugar
        cor_=None
    else: L.append(jogando(tt,mixe(expr('surpreso'),expr('bravo',ab=.25),rampa(x,.30,.5)),rampa(x,.30,.55))[0])
    if x>=.02: L.append(put(coracao(),H+V(1.2*x,-13*x*x,3*x),0,2.9,rot('y',-24)@rot('z',-90*x)))
    F=[(*(V(4,11,13)),1.5*(1-vol),1.05*(1-vol),.72*(1-vol),14),(H[0],H[1],H[2]+3.5,1.1*(1-li),.25*(1-li),.25*(1-li),7),*[(a_[0],a_[1],a_[2],*(np.array(a_[3:6])*(.35+.65*vol)*(1 if j else li)),a_[6]) for j,a_ in enumerate(LUZG(0,tt))]]
    return tela(J_(*L),mix(mix((3.2,8.4,23.4),(2.6,8.6,21.8),min(1,w/2.6)),CAMQ[0],vol),mix((.7,8.3,0),CAMQ[1],vol),mix(48,CAMQ[2],vol),'quarto_h',F,t=tt,ext=26,cen=(0,8,2),shake=.02+.05*mx,expo=1.34)
# ==== RODAPE
_falta=lambda u,D,t:tela(static(ground('#444444')),(0,5,20),(0,5,0),42,'fogo',t=t)
SC={c:globals().get('s_'+c.replace('-','_'),_falta) for c in('sem-maos','touca','ondas','pedra','circo','treino','atrapalha','atraso','fake','cortina','zerou','gaveta','vitrine','primeira-vez','forca')}
SC.update({'primeira-vez':usa('mensagem',ator=_ator_aliado,com=_com_aliado,perto=.80,alto=(.6,.9))})
EMO={'sem-maos':'dor ironico','touca':'serio curioso confiante','ondas':'confiante curioso surpreso','pedra':'serio bravo surpreso','circo':'surpreso feliz ironico','treino':'ironico surpreso serio triste','atrapalha':'determinado surpreso dormindo serio','atraso':'surpreso serio ironico determinado','fake':'triste confiante confiante confiante',
 'cortina':'serio determinado','zerou':'surpreso feliz','gaveta':'confiante confiante confiante','vitrine':'curioso serio sereno','primeira-vez':'ironico feliz','forca':'curioso curioso confiante bravo'}
CORTE=.35
OURO,CLARO=(255,214,120),(255,240,214)
_u8=lambda a:np.clip(a,0,255).astype(np.uint8)
def reps(u):
    """quantas vezes ela repetiu a mesma imagem, correndo na tela"""
    a,b=em('treino','teve')-.14,em('treino','vezes')+.10;return int(8+592*min(1,max(0,(u-a)/(b-a)))**1.7)
def titulos(a,name,u,D,t):
    f=a.astype(np.float32)
    if name=='sem-maos' and HIT+.22<u<2.66: return _u8(bate(f,'VOCÊ MORREU',330,104,u-HIT-.22,(222,44,36)))
    if name=='treino':
        x=u-em('treino','onze')+.04
        if 0<x and u<em('treino','cada')-.16: return _u8(bate(f,'11 HORAS',250,132,x,CLARO))
        if em('treino','teve')-.14<=u<em('treino','ainda')-.18: n=reps(u);x=u-em('treino','vezes');g=bate(f,f'{n}'+('+' if n>=600 else ''),300,190,1. if x<0 else max(.05,x),OURO if n>=600 else CLARO);return _u8(bate(g,'REPETIÇÕES',440,64,1.,CLARO))
    if name=='atraso' and u<tarde_atraso() and MORTES.nome: return MORTES.titulos(a,name,u,corte_atraso(),t)
    if name=='zerou':
        fz=em('zerou','jogadores',fim=True)-.10
        if u<fz+.30: return _u8(barra(a,vida_zerou(u),vida_zerou(max(0,u-.35)),215,'MALENIA',1.-rampa(u,fz+.12,fz+.30),.4 if u<fz else 5,t=t))
        x=u-em('zerou','zerou')+.04
        if x>0: return _u8(bate(f,'ZEROU!',230,168,x,OURO))
    return a
# ---- sons
def _ev_gancho(d):
    e=em_('sem-maos');a=e('atacando');return [('3d/teclado',0,.60,1.32),('3d/rosnado',.10,.50,1.2),('riser',.02,.42,1.4),('whoosh',HIT-.22,.70),('impact',HIT,1.),('3d/vidro',HIT+.01,.95),('3d/pedra_cai',HIT+.25,.35,.8),('whoosh',HIT+.45,.45),('3d/tomba',2.66,.80),('3d/lata',e('controle')-.02,.60,.5),('3d/toc',e('controle')+.16,.50),('3d/tique',e('ela')+.1,.16),('3d/liga',a-.02,.70),('3d/explode',a+.11,.80,1.3),('3d/pedra_cai',a+.30,.55,1.),('3d/duvida',e('mente')+.55,.30)]
def _ev_touca(d):
    e=em_('touca');b=e('na')-.14;c=e('no')-.18;ch=e('cheia');return [('3d/arrasta',.10,.20,.4),('whoosh',b-.05,.40),('3d/plim',b+.30,.36),('3d/pilha',b+.75,.22,.5),('impact',e('perrikaryal')-.04,.42),('3d/batida',e('mestrado')-.02,.55),('3d/plim',e('mestrado')+.12,.34),('whoosh',c,.30),('3d/toc',e('botão')+.02,.45),('3d/arrasta',e('botão')+.30,.42,.5)]+[('3d/bip',ch-.02+1.25*i/19,.10+.007*i) for i in range(1,18,2)]+[('3d/liga',ch+1.2,.40)]
def _ev_ondas(d):
    e=em_('ondas');b=e('ela')-.14;ce=e('certo')+.10;ap=e('aperta')+.12;return [('whoosh',.02,.30),('3d/toc',.55,.40),('3d/liga',.80,.42),('3d/onda',b+.02,.55,2.2),('3d/fio_puxa',b+.25,.36),('3d/fio_puxa',b+.75,.30),('3d/sopro',e('quando'),.24,1.),('3d/chave',ce-.06,.95),('3d/plim',ce+.02,.45),('3d/carimbo',ap,.85),('impact',ap+.03,.45),('3d/liga',ap+.08,.50)]
def _ev_pedra(d):
    e=em_('pedra');ca=e('mesma')+.14;c=e('lá')-.14;g=e('golpe')+.03;H=[e('atacar')+.05,e('pensava'),e('empurrar'),e('muito')-.05,e('pesado')+.05,e('devagar')-.05];return [('3d/liga',.5,.24),('whoosh',ca-.36,.60),('3d/passo_gigante',ca-.02,1.),('impact',ca,.70),('3d/pedra_cai',ca+.15,.40,.7)]+[('3d/arrasta',h,.50,.42) for h in H]+[('3d/bufada',e('pensava')+.35,.30),('3d/bufada',e('muito')+.35,.36)]+[('3d/carrega',c,.50,.72),('3d/golpe_luz',g-.03,.95),('3d/explode',g+.02,.70,1.),('3d/grilos',e('saía',fim=True)+.12,.55,d-e('saía',fim=True)-.1)]
def _ev_circo(d):
    e=em_('circo');b=e('ela')-.14;li=e('mais')-.02;ha=e('mexendo')-.14;g0=e('grilo')-.35;qb=e('orelhas',fim=True)+.34;return [('3d/liga',li-.02,.80),('3d/fanfarra',li,.42,1.0),('3d/confete_',li+.05,.40),('3d/anos80',b,.42,qb-b)]+[('whoosh',g0+(ha-g0)/3*i+.02,.34) for i in range(3)]+[('3d/toc',g0+(ha-g0)/3*(i+1)-.03,.55) for i in range(3)]+[('3d/petalas_',e('mexendo')+.02,.36,.5),('3d/petalas_',e('mexendo')+.45,.30,.5),('3d/grilos',qb-.35,.30,.4),('3d/vidro',qb+.42,.80)]
def _ev_treino(d):
    e=em_('treino');b=e('só')-.14;c=e('cada')-.16;f=e('teve')-.14;fa=e('falhava')-.05;r=(f-.30-c)/8.99;return [('3d/catraca',b+.15,.38,c-b-.3),('whoosh',b,.36),('impact',e('onze')-.04,.42),('3d/grilos',b+1.0,.20,.8)]+[('3d/tique',c+r*i,.52) for i in range(8)]+[('3d/sineta',c+r*8,.42)]+[('3d/toc',f+.27*i+.02,.34) for i in range(int((e('ainda')-.18-f)/.27))]+[('3d/plim',e('vezes')+.10,.42),('3d/arrasta',e('ainda')-.1,.40,.6),('3d/desliga',fa,.85),('3d/tomba',fa+.62,.42)]
def _ev_atrapalha(d):
    e=em_('atrapalha');ca=e('suor')+.16;sl=e('atrapalha',1)+.02;g=e('sem')-.10;h=e('sinal')-.16;T0=e('bate')+.02;tc=e('já')+.10;tp=[T0+PP*i for i in range(-1,8) if T0+PP*i<h];return [('3d/arrasta',x,.44,.4) for x in(.1,.6,1.2)]+[('whoosh',ca-.40,.40),('3d/tchibum',ca-.01,.95),('3d/pe_descalco',sl,.50),('3d/tomba',sl+.26,.80),('3d/arrasta',e('cansaço')+.2,.26,.7),('3d/ronquinho',e('atrapalha',2)+.10,.55)]+[('3d/toc',x,.75) if x<g else('3d/passo_gigante',x-.01,.75) for x in tp]+[('3d/ruir',h,.55,tc-h+.2),('impact',tc,1.),('3d/passo_gigante',tc,.90),('3d/pedra_cai',tc+.15,.45),('3d/capacete_rola',tc+.72,.30,.7),('3d/desliga',tc+.20,.34)]
def _ev_atraso(d):
    e=em_('atraso');b=corte_atraso();lo=e('longe')-.12;mf=e('forte')+.04;fs=e('tempo',fim=True)+.16
    ta=tarde_atraso()
    if MORTES.nome is None: MORTES.liga('atraso')
    return MORTES.som(b)+[('3d/tique',b*.8*((i+.14)/9)**1.25,.62) for i in range(9)]+[('3d/tique',ta+.42*i+.02,.55) for i in range(int((b-ta)/.42)+1)]+[('3d/bip',ta+.12+.066*i,.14+.012*i) for i in range(9)]+[('3d/apaga',ta+.80,.40),('3d/corrida',b,.50,lo-b),('blade',b+.40,.60),('3d/passo_gigante',b+.51,1.),('3d/carrega',lo+.05,.70,mf-lo),('3d/golpe_luz',mf-.04,1.),('3d/explode',mf+.06,.75,1.2),('3d/plim',e('dava')+.28,.40),('whoosh',fs-.26,.70),('impact',fs+.09,1.),('3d/pedra_cai',fs+.20,.55,.5)]
def _ev_fake(d):
    e=em_('fake');b=e('ela')-.14;c=e('explicou')-.22;t0=e('gente')-.12;t1=e('mentira',fim=True)-.05;d0=e('disse')-.05;return [('3d/plim',.25+.32*i,.24) for i in range(4)]+[('3d/carimbo',t0+(t1-t0)*(i/12)**.8,.48) for i in range(13)]+[('3d/arrasta',b+.05,.60,.5),('3d/toc',b+.62,.45),('3d/risca',d0+.02,.42),('3d/risca',d0+.60,.34),('3d/toc',d0+1.1,.26),('3d/toc',d0+1.25,.26),('3d/risca',d0+1.42,.38),('3d/risca',d0+2.25,.34),('3d/plim',d0+3.05,.40),('3d/papelada',c+.05,.60,1.2),('3d/pagina',c+.55,.40),('3d/pagina',c+.95,.36)]
def _ev_cortina(d):
    e=em_('cortina');x=e('cabeça')+.02;return [('3d/pilha',.30,.18,.3),('whoosh',e('você')-.10,.60),('3d/petalas_',e('você')-.02,.55,.6),('3d/liga',e('você')+.45,.40)]+[('3d/toc',e('nessa')+.45*i,.24) for i in range(6)]+[('3d/fio_puxa',e('andava')-.50,.50),('3d/fio_puxa',e('ataque')+.04,.62),('3d/liga',e('ataque')-.02,.42),('blade',x-.10,.80),('3d/golpe_luz',x,.55,.9)]
def _ev_zerou(d):
    e=em_('zerou');fz=e('jogadores',fim=True)-.10;b=e('logo')-.36;return [('3d/petalas_',.9*i,.36,.9) for i in range(6)]+[('3d/coracao',.55+.92*i,.42+.05*i) for i in range(5)]+[('blade',e('derrubou')-.02,.42),('impact',fz,.75),('3d/explode',fz+.02,.55,1.),('3d/luz_desce',b+.10,.42,1.2),('3d/confete_',b+.25,.50),('3d/fanfarra',e('zerou')-.05,.62),('impact',e('zerou')-.02,.40)]
def _ev_gaveta(d):
    e=em_('gaveta');fe=e('vez')+.06;return [('whoosh',.45,.26),('3d/lata',e('largou')+.20,.48,.4),('3d/arrasta',fe-.36,.62,.36),('3d/batida',fe-.01,.95),('3d/liga',e('mente')-.04,.42),('blade',e('mente')+.12,.60),('3d/golpe_luz',e('mente')+.16,.45,.7),('3d/assobio',e('voz')-.02,.34,.5),('3d/liga',e('voz')+.14,.46),('3d/olho',e('olhos')-.04,.40,.7),('3d/bip',e('olhos')+.12,.32),('whoosh',e('cabeça')+.10,.60),('3d/toc',e('cabeça')+.48,.40),('3d/plim',e('nenhuma')+.05,.50),('3d/luz_desce',e('nenhuma'),.36,.9)]
def _ev_vitrine(d):
    e=em_('vitrine');a=e('espera')-.05;return [('3d/vento',0,.16,5.),('3d/grilos',0,.14,5.)]+[('3d/bip',a+i/18.,.08+.006*i) for i in range(1,18,2)]+[('3d/luz_desce',a+.3,.30,1.2),('3d/plim',e('ajude')+.05,.40)]
def _ev_aliado(d): return SC['primeira-vez'].som(d)+[('3d/bip',d*.50+.08*i,.12) for i in range(8)]
def _ev_forca(d):
    e=em_('forca');c=e('tenta')-.24;tr=d-TRV;return [('3d/bip',e('mente')-.02,.16),('3d/rosnado',e('qual')-.05,.36,.7),('3d/passo_gigante',e('enfrentar')-.05,.38),('3d/toc',e('escreve')+.22,.40),('3d/toc',e('escreve')+.60,.32),('whoosh',c,.36),('3d/coracao',c+.15,.70),('3d/lata_treme',c+.30,.30,2.1),('3d/coracao',c+1.05,.70),('3d/coracao',c+1.95,.85),('3d/ronquinho',tr-.55,.42),('3d/liga',tr-.02,.62),('3d/rosnado',tr+.02,.60,.8),('3d/tomba',tr+.42,.40),('riser',d-.70,.42),('3d/teclado',d-.45,.40,.45)]
EV={'sem-maos':_ev_gancho,'touca':_ev_touca,'ondas':_ev_ondas,'pedra':_ev_pedra,'circo':_ev_circo,'treino':_ev_treino,'atrapalha':_ev_atrapalha,'atraso':_ev_atraso,'fake':_ev_fake,'cortina':_ev_cortina,'zerou':_ev_zerou,'gaveta':_ev_gaveta,'vitrine':_ev_vitrine,'primeira-vez':_ev_aliado,'forca':_ev_forca}
def curvas(S,tot):
    """a trilha cala no soco do gancho, na cara de paisagem, no circo (que tem a musica dele) e na pedra em cima dele; abre inteira quando ela zera, e volta ao comeco no fim"""
    a=lambda c,*k:S[c][0]+em(c,*k);f=lambda c:S[c][0];z=lambda c:sum(S[c]);P=[(0,.48),(HIT-.05,.60),(HIT+.02,.0),(a('sem-maos','ela')-.2,.0),(a('sem-maos','ela')+.1,.14),(a('sem-maos','atacando'),.34),(a('sem-maos','mente'),.10),(z('sem-maos'),.12)]
    P+=[(f('touca')+.5,.22),(z('touca'),.24),(f('ondas')+.3,.22),(a('ondas','certo'),.30),(a('ondas','aperta'),.36),(z('ondas'),.22),(f('pedra')+1.8,.18),(a('pedra','mesma')+.14,.36),(a('pedra','pra'),.26),(a('pedra','devagar'),.30),(a('pedra','golpe'),.52),(z('pedra')-.85,.40),(z('pedra')-.78,.0),(f('circo')+.4,.0),(z('circo'),.0)]
    P+=[(f('treino')+.4,.10),(a('treino','só'),.26),(a('treino','vezes'),.34),(a('treino','falhava')-.1,.30),(a('treino','falhava'),.05),(z('treino'),.06),(f('atrapalha')+.4,.28),(a('atrapalha','sinal')-.2,.32),(a('atrapalha','já')+.1,.0),(z('atrapalha'),.0),(f('atraso')+.4,.30),(a('atraso','por')-.2,.30),(a('atraso','magia'),.44),(z('atraso')-.75,.36),(z('atraso')-.65,.0),(f('fake')+.2,.12),(a('fake','gente'),.20),(a('fake','ela'),.14),(a('fake','explicou'),.28),(z('fake'),.28)]
    P+=[(a('cortina','com'),.18),(a('cortina','ataque'),.30),(z('cortina'),.32),(a('zerou','derrubou'),.40),(a('zerou','jogadores'),.42),(a('zerou','jogadores',0,True)-.12,.0),(a('zerou','logo')-.4,.10),(a('zerou','zerou'),.56),(z('zerou')-.1,.60),(f('gaveta')+.5,.26),(a('gaveta','mente'),.32),(z('gaveta'),.36),(f('vitrine')+.6,.18),(a('vitrine','essas'),.22),(a('vitrine','ajude'),.38),(z('vitrine'),.40),(f('primeira-vez')+.5,.22),(z('primeira-vez'),.34),(f('forca')+.5,.20),(a('forca','tenta')-.3,.18),(z('forca')-TRV-.3,.08),(z('forca')-TRV,.24),(tot,.48)]
    fo=[(0,0),(f('primeira-vez')-.05,0),(f('primeira-vez')+.10,.40),(z('primeira-vez')-.10,.40),(z('primeira-vez')+.05,0),(tot,0)];return sorted(P),fo,[],.03
# ---- para o catalogo planos/: o que cada cena mostra e o que cada palavra dispara
DESC={
 'sem-maos':'O punho de um chefe atravessa a televisão e arremessa o Donecker com sofá e tudo; o controle se parte no ar. No mesmo lugar, a sombra de alguém de braços cruzados: a touca de luzinhas pisca uma vez, e o chefe se despedaça. Ele olha para as próprias mãos.',
 'touca':'Numa mesa, um controle e uma touca de sensores. No celular, a sombra da jogadora, com o apelido, ganha um chapéu de formatura. A mão de sombra passa por cima do botão, empurra o controle e pega a touca, que acende bolinha por bolinha.',
 'ondas':'Ele põe a touca por baixo do chapéu e faz que não com o dedo. Ondas de luz bagunçadas saem da cabeça; uma se arruma, encaixa num molde, e um botão gigante afunda sozinho.',
 'pedra':'Dentro da cabeça: um palco redondo e escuro, e uma pedra do tamanho de uma casa cai nele. Ele empurra, um centímetro por vez. No jogo, o guerreiro solta uma explosão de luz. Do lado de fora, ele está parado, com cara de paisagem.',
 'circo':'O palco vira circo. Ele equilibra um prato numa vara, no ritmo de um toca-fitas, e um grilo de cartola entra pulando e abana orelhas que não deviam existir. Ele olha para o grilo, olha para nós, e o prato cai.',
 'treino':'O relógio da parede dispara e a janela vira noite e dia. Um contador de 8 segundos zera, e as repetições passam de 600 enquanto ele tenta de todo jeito mover a mesma pedra. A touca apaga, e ele escorrega sentado.',
 'atrapalha':'A pedra quase chega ao alvo. Cai uma gota de suor gigante, e ele escorrega; depois, desaba de cansaço. Do lado de fora, o pé dele bate no chão, e lá dentro o palco inteiro pula, até a pedra rolar por cima dele.',
 'atraso':'Mortes em sequência, com um relógio de bolso gigante que anda a cada morte até ele ficar caído em cima do relógio, e só aí a touca acende. Depois ele corre para longe, a touca enche durante um segundo, e um raio de luz acerta o chefe. Na segunda vez não deu tempo.',
 'fake':'O vídeo dela, num celular gigante, se enche de corações e depois de papéis com FAKE, até sumir. A sombra puxa uma lousa e desenha a cabeça, a touca, a onda e o botão. Os papéis caem sozinhos.',
 'cortina':'Ele abre uma cortina de teatro: duas mãos de sombra mexem só a alavanca de andar, ligada por uma linha de luz aos pés do guerreiro. Outra linha vai da touca até a espada, e o golpe sai.',
 'zerou':'Pétalas vermelhas saem da televisão e tomam o quarto, enquanto uma barra de vida enorme esvazia e a touca acende inteira. A sombra se levanta, leva as mãos à boca, e tudo fica dourado.',
 'gaveta':'O controle entra numa gaveta, e a gaveta fecha. A mente, a voz em onda, os olhos em dois pontos de luz e a cabeça que inclina: o guerreiro na televisão obedece a cada um. No fim, as duas mãos livres.',
 'vitrine':'Uma loja de jogos à noite, vista da calçada. Alguém numa cadeira de rodas olha a vitrine, com as mãos no colo. A touca acende lá dentro, e a luz chega ao rosto, que sorri.',
 'forca':'Ele pergunta qual chefe enfrentar primeiro, com três silhuetas na televisão. Depois encara um coração gigante, faz força com a cara toda, e ele treme sem sair do lugar. A televisão acende com o punho, e a imagem volta ao primeiro quadro.'}
MOMENTO={
 'sem-maos':dict(ring='o punho atravessa a televisão',mãos='corte: ele no chão',controle='as metades do controle caem',ela='corte: a sombra no mesmo lugar',atacando='a touca pisca e o chefe se despedaça',mente='corte: ele olha para as mãos'),
 'touca':dict(jeito='faz que não com o dedo',na='corte: ela no celular',perrikaryal='o apelido bate na tela',mestrado='cai o chapéu de formatura',no='corte: a mão sobre o controle',lugar='a mão chega perto do botão',dedo='o dedo para em cima dele',botão='passa pelo botão e empurra o controle',touca='pega a touca',cheia='as bolinhas acendem, uma por uma'),
 'ondas':dict(não='o dedo diz que não',ela='corte: as ondas saem da cabeça',quando='corte: o molde',certo='a onda encaixa',aperta='o botão afunda sozinho'),
 'pedra':dict(mesma='a pedra cai no palco',pra='corte: ele empurra',atacar='primeiro empurrão',pensava='outro empurrão',empurrar='outro empurrão',muito='outro empurrão',pesado='outro empurrão',devagar='último empurrão',saía_fim='só o som: grilos',negócio='corte: o rosto de esforço',bem='corte: os pés e a régua',lá='corte: o jogo',golpe='a explosão de luz',saía='corte: ele parado no sofá'),
 'circo':dict(mais='as luzes do circo acendem',ela='corte: o prato na vara',ritmo='entra o toca-fitas',já_1='corte: a chegada do grilo',grilo='o grilo entra pulando',orelhas_fim='o prato cai',mexendo='as orelhas abanam, e ele olha',orelhas='ele olha para nós, e o prato cai'),
 'treino':dict(só='o relógio dispara',onze='11 HORAS',cada='corte: a contagem de 8 a 0',teve='corte: uma tentativa atrás da outra',vezes='passa de 600',ainda='corte: a última tentativa',falhava='a touca apaga'),
 'atrapalha':dict(suor='a gota gigante cai',atrapalha_1='ele escorrega',cansaço='corte: escorre pela pedra',cansaço_fim='ele chega ao chão',atrapalha_2='só o som: suspiro',bate='o pé bate no chão',se='corte: o pé batendo',sem='corte: o palco pula',sinal='a pedra começa a voltar',já='passa por cima dele'),
 'atraso':dict(segundo_1='corte: ele caído em cima do relógio, e a touca só acende agora',por='corte: ele corre',longe='corte: a touca enche',forte='o raio sai',dava='ele comemora',tempo='o punho cai em cima',tempo_fim='só o som: pancada'),
 'fake':dict(viralizou='mais corações',gente='o primeiro papel gruda',mentira='tudo coberto',mentira_fim='o último papel',ela='corte: a lousa entra',disse='o giz começa',explicou='corte: os papéis caem'),
 'cortina':dict(com='a mão vai até a cortina',nessa='só o som: passos',saía='a luz sobe até a espada',você='a cortina abre',andava='a linha chega aos pés',ataque='corte: da touca até a espada',cabeça='o golpe'),
 'zerou':dict(em='a barra começa a descer',derrubou='a barra desce',malenia='a barra passa da metade',chefe='desce mais',mata='quase no fim',jogadores_fim='a barra zera e a tela fica dourada',jogadores='a barra zera',logo='corte: ela se levanta',zerou='ZEROU!'),
 'gaveta':dict(largou='o controle cai na gaveta',vez='a gaveta fecha',mente='o guerreiro ataca',voz='a onda no ar',olhos='dois pontos de luz',cabeça='ele se esquiva',nenhuma='as duas mãos livres'),
 'vitrine':dict(não='corte: as mãos no colo',essas='corte: de dentro da loja',espera='a touca acende',ajude='o sorriso'),
 'forca':dict(mente='só o som: bip da touca',qual='muda o chefe na televisão',enfrentar='três de uma vez',escreve='aponta para baixo',tenta='corte: o coração gigante',força='ele treme e não sai do lugar')}
