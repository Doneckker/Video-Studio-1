"""O item de Dark Souls que enganou todo mundo por 1 ano (productions/dark-souls-colar)"""
import pecas
from pistas import *;from pistas import _pingente
from povo import aventureiro,corre,faz,TIPOS;from povo import vive as vive_
from gigantes import penhasco,vale_fundo,horizonte
PAR=lambda z=-7.:put(muro(cor=MURO),(0,0,z))   # a parede fria do video
PINCA=dict(maos={'R':'pinca'},pulso={'R':((0,-.45,1),(0,-1,-.35))})
# ---- 1. o gancho. O balanco e a camera voltam no fim do video (de-novo)
CAM0=(V(-.42,6.60,5.95),V(-.36,6.90,0),52)
BAL=lambda x:44*math.cos(2*math.pi*x/1.62)*(1 if x<=0 else math.exp(-x*.55))   # graus do balanco para a frente; x=0 e o primeiro quadro do video
def don_gancho(x,t,k,face,prot=0.,z=None):
    """o Donecker segurando o colar diante da camera. x: segundos no relogio do gancho; prot: quanto ele protege os olhos com o braco"""
    q=posed(idle(t,spine=(3-9*prot,0,0),head=(5-16*prot,-3+9*prot,0)),face,t=t,wind=.25+1.4*prot,back=.6*prot,hand=(('R',(-.98,7.95,1.55)),)+((('L',tuple(mix((1.55,4.3,.9),(.35,7.95,1.75),prot))),) if prot>.02 else ()),maos={'R':'pinca','L':'aberta' if prot>.3 else None},pulso={**PINCA['pulso'],**({'L':((-1,.25,0),(0,0,1),prot)} if prot>.02 else {})})
    return segura(q,1.62,0,BAL(x) if z is None else z,24,k=k,giro=0)
def olho_treme(b,x,q=1.): d=dict(expr(b) if isinstance(b,str) else b);r=q*(.5+.5*math.sin(x*52))*(.6+.4*math.sin(x*17));d['altL']+=.10*r;d['angL']+=.30*r;d['baixo']+=.22*r;d['pal']+=.12*r;return d
def s_colar(u,D,t):
    e=em_('colar');hit=e('ano')+.03;ex=2.40;b1=3.0;b2=e('e',1)-.14;W0=PAR()
    if u<b1:
        k=1.15+2.0*rampa(u,.25,ex-.1) if u<ex else 1+2.2*max(0,1-(u-ex)/.16);pr=rampa(u,hit-.10,hit+.16)*(1-rampa(u,ex+.10,ex+.42));z=rampa(u,.72,hit+.02);cam_=(mix(CAM0[0],(.6,6.2,17.5),z),mix(CAM0[1],(0,8.2,-1),z),52-2*z)
        q,p=don_gancho(u,t,k,mixe(expr('curioso',olho=1.08),expr('medo',ab=.3,pal=.25),pr) if u<ex+.1 else mixe(expr('medo',ab=.3),expr('surpreso',ab=.12),rampa(u,ex+.1,ex+.4)),pr);L=[W0,q];x=u-hit
        if x>-.22: y=max(0,min(1,(x+.22)/.22));L.append(put(letras('1 ANO',2.75,1.5,'#e8a92e',cor2='#7a4a14',e=1.15),mix((0,15.5,19),(-.35,12.4,-6.4),y**1.5),0,1.));L.append(poeirao((0,12.4,-6),x,34,3,.42,1.0,'#8d93a6',.55))
        if x>0: L.append(burst((0,12.5,-5.5),x,34,'#a9afc0',4,11,.22,.9))
        if u>ex: v=u-ex;L.append(confetinho(p+V(.4+3.5*livre(v/.42)+.25*math.sin(v*6),4.6*livre(v/.40)-1.5*v*v-.5*v,1.2),t,2.1))
        tr=.05+.10*rampa(u,.3,1.1)+.75*max(0,1-abs(x)/.30)*(x>-.02)+(.26*rampa(u,hit,ex) if u<ex else .9*max(0,1-(u-ex)/.28));im=tela(join(*[g for g in L if g is not None]),*cam_,'frio',[luz_colar(p,.8*k,t,5.5),(5,11,10,.62,.62,.78,13)],t=t,ext=22,cen=(0,6,0),shake=tr,expo=1.3+(2.8*max(0,1-abs(u-ex-.02)/.12) if u<ex+.14 else 0))
        return raios(im,cam_,p,(.30+.25*rampa(u,.2,.8)+.45*rampa(u,hit,ex-.05)) if u<ex else 1.25*max(0,1-(u-ex)/.13),t,13,.55+.4*rampa(u,hit,ex),miolo=.35+.65*rampa(u,.6,ex) if u<ex else 1)
    if u<b2:   # de perto: o confete desce, ele acompanha com o olho; depois olha para o colar
        x=u-b1;y=10.1-2.6*x;c=V(.62+.30*math.sin(x*4.4),y,2.75);v=rampa(x,.62,.82);oy=(.10-.24*min(1,x/.62))*(1-v)-.12*v;f=olho_treme(expr('serio',ox=.10*(1-v)-.10*v,oy=oy,pal=.26,olho=1.05),x,rampa(x,.5,.75))
        q,p=don_gancho(0,t,1.,f,0,z=9*math.sin(x*3));return tela(join(W0,q,confetinho(c,t,.9)),(-.1,7.9-.1*x,8.2-.5*x),(-.22,7.45,0),44,'frio',[luz_colar(p,1,t),(4,10,9,.80,.78,.92,13)],t=t,shake=.02)
    x=u-b2;z=sm(x/(D-b2));cz=rampa(u,e('criador')-.05,e('dark')+.1);vi=rampa(u,e('tempo')-.05,e('tempo')+.42);so=rampa(u,D-.38,D-.12)   # a sombra cruza os bracos; ele desconfia e olha para tras
    Pv=povo.vive('vulto',t,head=(-4+6*cz,-14*cz,-7*cz));h=(('R',tuple(mix((-1.75,3.9,.3),(.42,5.0,1.15),cz))),('L',tuple(mix((1.75,3.9,.3),(-.42,5.25,1.0),cz))));s_,_=vulto(t,(3.1+14*so**2,1.0),-6.7,2.0,Pv,hand=h,maos='punho')
    q,p=segura(posed(idle(t,head=(10-14*vi,-10-62*vi,0),spine=(4,-6-24*vi,0)),expr('serio',ox=-.08*(1-vi)-.16*vi,oy=-.10*(1-vi),pal=.30),(-1.75,0,6.0),t=t,hand=('R',(-.9,6.6,1.95)),**PINCA),1.7,5*math.sin(t*2.2),0)
    return tela(join(W0,s_,q,motes(t,26,(0,10,3),(14,14,8),5,'#b8b0a0',.035,.25,.9)),(.5-.8*z,9.4,21.4-1.3*z),(.0,9.2,-7),50,'estudio',[(3.0,14.,1.0,3.4,2.05,.95,10),luz_colar(p,1,t),(5,12,17,.75,.72,.85,11)],t=t,ext=24,cen=(0,8,0),shake=.015)
# ---- 2. os presentes
def fila(t,ac=(0,0,0,0,0),sobe=0,giro=0,lb=0,k=1.):
    """os cinco presentes no balcao. ac: quanto cada um esta aceso; sobe: a chave no ar; lb: a etiqueta vira"""
    P=[lugar_presente(i) for i in range(5)];f=lambda q,a:(q[0],q[1]*(.55+.75*a),q[2]);c4=P[4]+V(0,2.05+.35*ac[4],0)
    return [balcao(),f(put(chave_ouro(),P[0]+V(0,.24+2.0*sobe,.1*(1-sobe)),0,1.05,rot('y',giro+24*(1-sobe))@rot('x',-90*(1-sobe))),ac[0]),f(put(anel(),P[1]+V(0,.50,0),18),ac[1]),bomba(P[2]+V(0,.80,0),t,.18+.95*ac[2]),f(put(luneta(),P[3]+V(0,.42,0),-24),ac[3]),
        put(suporte(),P[4]),colar(P[4]+V(0,4.25,.0),P[4]+V(.10*math.sin(t*1.8),2.20,.12),0,1.,k)],P
@unico
def suporte():
    """haste de latao onde o colar fica pendurado"""
    m=M();c=srgb('#8a6a34');lathe(m,[(0,.5),(.12,.42),(.2,.09),(4.2,.08)],'x',c,(0,0,-.42),seg=8);box(m,(0,4.25,-.16),(.12,.12,.66),'x',c);return static(m)
VELAS=[(-9,11,-6,2.0,1.15,.42,8),(9,11,-6,2.0,1.15,.42,8)]
def s_presentes(u,D,t):
    e=em_('presentes');b1=e('tem')-.14;b2=e('tem',1)-.14;b3=e('tem',2)-.24;W0=PAR();g=lambda x,y,z,k=1.,r=5.:(x,y,z,1.5*k,1.15*k,.72*k,r)
    if u<b1:   # a fila inteira; ele esfrega as maos
        z=sm(u/b1);es=.25*math.sin(t*15);L,P=fila(t);q=posed(idle(t,spine=(10,0,0),head=(12,-16+30*z,0)),'feliz',(-3.4+2.2*z,0,-2.9),t=t,hand=(('R',(-.22,5.35+es,1.55)),('L',(.22,5.35-es,1.62))),maos='aberta',pulso={'R':((.55,.7,.4),(1,-.4,0)),'L':((-.55,.7,.4),(-1,-.4,0))})
        return tela(join(W0,*[a for a in L if a is not None],q[:3]),mix((16.6,10.6,7.2),(14.4,9.2,9.6),z),mix((-.2,4.7,.1),(.3,5.0,.1),z),50,'frio',VELAS+[g(0,9,5,1.,9)],t=t,ext=22,cen=(0,5,0))
    if u<b2:   # a chave sobe e gira sozinha
        x=u-b1;z=x/(b2-b1);c=rampa(u,e('chave')-.1,e('chave')+.45);L,P=fila(t,(c,0,0,0,0),c,t*190*c);p=P[0];h=8*math.sin(t*2.4)
        q=posed(idle(t,spine=(15,0,0),head=(-4,6*math.sin(t*3),4)),expr('surpreso',sorr=.8,ab=.22+.10*c,oy=-.02),(p[0]+1.0,-.4,-2.9),t=t,maos='aberta');K=[brilhinho(p+V(1.1*math.cos(i*2.1+t),2.2+.9*math.sin(i*1.7+t*1.3),1.2),max(0,math.sin(t*5+i*2.2))*c,V(-3,7,9),.42,'#ffe2a0',30*i+60*t) for i in range(4)]
        return tela(join(*[a for a in [W0,*L,q[:3],*K] if a is not None]),mix((p[0]+3.0,6.9,8.6),(p[0]+1.8,6.5,7.6),z),(p[0]+.5,6.1,0),46,'frio',VELAS+[g(p[0]+1,8.5,3.4,1.5*c+.25)],t=t,ext=22,cen=(-4,5,0))
    if u<b3:   # a bomba solta faisca e ele se afasta
        x=u-b2;z=x/(b3-b2);c=rampa(u,e('bomba')-.08,e('bomba')+.22);L,P=fila(t,(0,0,c,0,0));p=P[2]
        q=posed(idle(t,spine=(8-30*c,0,0),head=(4+8*c,10*c,0),armL=(-20-50*c,0,20+30*c),armR=(-20-50*c,0,-20-30*c),foreL=(-60,0,0),foreR=(-60,0,0)),mixe(expr('curioso'),expr('medo',ab=.35),c),(p[0]-.1,0,-2.7-1.7*c),t=t,maos='aberta')
        return tela(join(*[a for a in [W0,*L,q[:3]] if a is not None]),mix((p[0]-2.6,6.7,8.8),(p[0]-2.2,6.6,8.0),z),(p[0],6.4,-.6),46,'frio',VELAS+[(p[0]+.3,6.7,.9,3.0*c*(1+.25*math.sin(t*31)),1.5*c,.45*c,4.5),g(p[0],9,5,.5)],t=t,ext=22,cen=(0,5,0),shake=.02+.06*c)
    x=u-b3;z=sm(x/(D-b3));L,P=fila(t,(0,0,0,0,1.));p=P[4];pr=rampa(u,e('descrição')-.35,e('escrito')+.1);vi=rampa(u,e('escrito')-.12,e('escrito')+.28);se=u-e('sem')+.02;ds=rampa(u,e('efeito')+.1,e('efeito')+.45)   # o colar; ele desce e le a etiqueta, que vira
    et=put(etiqueta('SEM EFEITO',2.7,.5),p+V(-.05,1.50,1.05),180*(1-vi)+5*math.sin(t*2.2),1.)
    q=posed(idle(t,spine=(16+6*pr,0,0),head=(-2+16*pr*(1-ds),-8*(1-ds),5*pr*(1-ds)),thighL=(-30*pr,0,0),thighR=(-30*pr,0,0),shinL=(60*pr,0,0),shinR=(60*pr,0,0),bob=-1.0*pr),mixe(mixe(expr('curioso'),expr('curioso',oy=-.14,pal=.2),pr),expr('ironico',altL=.26,pal=.34,oy=0,ox=0),ds),(p[0]-1.75,0,-2.9),14,t=t,hand=(('R',(-1.4,3.9,2.1)),('L',(1.3,3.9,2.1))),maos='solta',pulso={'R':((0,0,1),(0,-1,0)),'L':((0,0,1),(0,-1,0))})
    return tela(join(*[a for a in [W0,*L,q[:3],et] if a is not None]),mix((p[0]+1.5,7.1,9.9),(p[0]+.45,6.2,8.1),pr)+V(0,0,-.5*z),mix((p[0]-.45,6.7,0),(p[0]-.18,5.0,0),pr),46,'frio',VELAS+[luz_colar(p+V(0,1.5,.3),1.,t),g(p[0]+.5,7.5,5.5,.75+.5*vi)],t=t,ext=22,cen=(4,5,0),shake=.25*max(0,1-abs(se)/.12)*(se>0))
# ---- 3. a sombra escolhe
def micros(t,alvo,k=0.,x0=0.,mais=0,seed=2,z=5.2):
    """microfones de haste vindos de baixo e dos lados, virados para alvo; k aproxima"""
    r=np.random.default_rng(seed);L=[]
    for i in range(5+mais): a=(i-(4+mais)/2)*(5.4/(4+mais))*1.55;o=V(x0+a*(1-.22*k),6.3+1.0*(i%2)-.12*a*a+.9*k+.10*math.sin(t*2.1+i*1.9),z-1.8*k+.7*(i%2));L.append(micro(o,alvo,.82+.1*(i%3),9.))
    return L
PRES3=[V(x,4.34,.15) for x in(-2.75,0,2.75)]
def s_sombra(u,D,t):
    e=em_('sombra-escolhe');b1=e('escolheria')-.12;W0=PAR()
    if u<b1:   # a sombra pensa, com os microfones em cima
        z=sm(u/b1);co=rampa(u,.5,1.0);P_=povo.vive('vulto',t,head=(6*co,10*math.sin(t*1.5),8*co));s_,g=vulto(t,(.2,1.2),-6.7,1.9,P_,hand=(('R',tuple(mix((-1.75,3.9,.3),(-.35,6.7,1.35),co))),('L',tuple(mix((1.75,3.9,.3),(-.30,5.1,1.2),co)))),maos={'R':'apontar','L':'punho'});al=V(.2+1.2*math.sin(t*1.5)*0,14.5,-6)
        return tela(join(W0,s_,*micros(t,al,0,.0,2),motes(t,24,(0,10,0),(14,14,8),5,'#b8b0a0',.035,.25,.9)),mix((3.4,7.6,17.6),(1.2,8.2,15.6),z),mix((.2,9.4,-6),(.2,10.4,-6),z),52,'estudio',[(1.5,13.5,1.0,3.4,2.05,.95,11),(5,12,15,.55,.50,.55,9)],t=t,ext=24,cen=(0,8,0),shake=.015)
    c,b,n=PRES3;q1,q2,q3=e('ele',1)-.05,e('responde')+.05,e('colar');x=u-b1;so=u-e('nada')-.02;alto=V(.1,2.5,.35)   # a mao passa pela chave, pela bomba, e pega o colar
    P_=rota([(b1-.3,V(-6.5,10.5,1.2)),(b1+.40,c+alto),(q1,c+alto+V(.35,-.45,0)),(q2-.1,b+alto+V(0,.35,0)),(q2+.24,b+alto+V(.25,-.15,0)),(q3-.05,n+V(.05,.62,.30)),(q3+.10,n+V(.05,.62,.30)),(q3+.42,n+V(-.25,3.55,.6)),(e('ou'),n+V(-.25,3.45,.6)),(D,n+V(-.6,4.2,.9))],u);vi=rampa(u,q3+.05,q3+.40);fe=rampa(u,q3-.10,q3+.02);ab=rampa(so,0,.12)
    mo=mao_terno(P_,t,('pinca','aberta',ab) if ab>0 else ('aberta','pinca',.25+.75*fe),2.1,rot('z',14*math.sin(t*1.3)-10+30*ab)@rot('x',-12),'pinca',9.,-1,'#1d2030','#b98a6e');pg=0<u-q3-.03 and so<.02;cp=n+V(0,.42,.25)
    if u<=q3+.03: co=[put(aceso(_pingente(),1.),cp,R=rot('x',-62)@rot('z',8)),elos([n+V(.1,.45,-.35),n+V(.6,.35,-.5),n+V(.75,.34,.1),n+V(.35,.36,.55)])]
    elif so<.02: cp=mix(cp,P_-V(.10*math.sin(t*4),1.75,0),rampa(u,q3+.03,q3+.34));co=[colar(P_,cp,-6,1.,1.+.7*rampa(u,q3,q3+.3),R=None if cp[1]<P_[1]-.9 else rot('x',-40))]
    else: y=max(n[1]+.45,P_[1]-1.7-11*so*so);cp=V(n[0],y,n[2]+.3);co=[colar(cp+V(.1,1.2*max(.25,1-so*3),-.2),cp,0,1.,1.3,R=rot('x',-62*min(1,so/.35)))]
    L=[balcao(3,2.75),put(chave_ouro(),c+V(0,.24,.1),0,1.05,rot('y',24)@rot('x',-90)),bomba(b+V(0,.80,0),t,.25),mo,*co]
    for i in range(6): a=(i-2.5)*1.85;o=V(a,2.9+.5*(i%2)+.1*math.sin(t*2+i),4.6-.25*abs(a));L.append(micro(o+V(.45*vi*(n[0]-a)*.4,1.0*vi,-.5*vi),mix(P_+V(0,.3,0),cp,vi),.62,8.))
    sb=sombra(mo,(P_[0]*.3-5,P_[1]+5.,13.),(0,0,1),-6.8,'#0c0e18');z=sm(x/(D-b1));w=rampa(u,q2+.1,q3+.1)
    return tela(join(W0,sb,*L),mix(mix((-2.6,7.8,13.0),(-1.0,7.4,12.4),z),(2.6,7.0,10.6),w),mix((-1.6,5.7,0),(2.0,5.9,0),w),50,'estudio',[(0,11,6.5,1.7,1.2,.75,9),luz_colar(cp,.9,t),(-4,9,9,.6,.58,.7,9)],t=t,ext=24,cen=(0,6,0),shake=.02+.08*max(0,1-abs(u-q3)/.12)*(u>q3))
# ---- 4. larga a chave, larga a bomba, e leva o colar
GENTE4=[(nm,tr,V(x,y,z),k) for k,(nm,tr,x,y,z) in enumerate((('loiro','cacador',-3.7,1.0,-4.2),('moca','ladino',3.7,1.0,-4.2),('bone','guerreiro',0.,1.7,-5.6),('mulher','mago',-5.9,2.4,-8.),('jovem','novato',-2.2,2.6,-8.6),('velho','sacerdote',2.2,2.6,-8.6),('ferreiro','paladino',5.9,2.4,-8.),('touca','xama',-4.3,4.4,-11.8),('aba','guerreiro',0.,4.6,-12.),('mae','sacerdote',4.3,4.4,-11.8)))]
def pega_larga(u,e,at=0.):
    """tempos da coreografia: (chave caindo, bomba caindo, braco indo ao colar, colar no alto); at = atraso de cada um"""
    return u-e('chave')-.12-at,u-e('bomba')-.12-at,rampa(u,e('leva')-.30+at,e('leva')+.10+at),rampa(u,e('leva')+.12+at,e('colar',1)+.12+at)
def larga(t,u,e,at,corpo,face1,face2,o,s=1.,yaw=0):
    """uma pessoa na coreografia. corpo(pose,face,**k) devolve (malha, juntas, ponto do corpo -> mundo)"""
    c,b,p,a=pega_larga(u,e,at);hR=mix(mix((-.95,5.35,1.75),(-1.1,3.9,1.2),p),(-1.80,8.15,.85),a);hL=mix((1.0,5.0,1.7),(1.5,3.9,.7),rampa(b,.0,.5));f=mixe(expr(face1),expr(face2),rampa(u,e('leva')-.2,e('leva')+.2))
    q,W,g=corpo(idle(t,head=(4-16*a,0,0),spine=(3-5*a,0,0)),f,hand=(('R',tuple(hR)),('L',tuple(hL))),maos={'R':'punho' if p<.9 and c<0 else ('aberta','pinca',a),'L':'segurar' if b<0 else 'aberta'},pulso={'R':((0,mix([0],[1],a)[0]*.9-.1,1),(0,-1+.3*a,.5*a)),'L':((-.3,.1,1),(0,1,0))});L=[q];Rg=rot('y',yaw)
    y0=lambda x:9.8*1.3*x*x if x>0 else 0
    mR=g(palma(W,'R',.16,.05)[0]);mL=g(palma(W,'L',.55,.05)[0]);k0=V(*o)+Rg@V(-1.35,5.1,1.95)*s
    if c<0: L.append(put(chave_ouro(),mR+V(0,.18,0)*s,0,s*.95,Rg@rot('z',14)))
    else:
        y=k0[1]+.2-y0(c);ch=o[1]+.16
        if y>ch or c<1.6: L.append(put(chave_ouro(),(k0[0],max(ch,y),k0[2]+.5*min(c,.62)),0,s*.95,Rg@rot('x',-min(1,c/.6)*90)@rot('z',14)))
    k1=V(*o)+Rg@V(1.0,5.7,2.0)*s
    if b<0: L.append(bomba(mL+V(0,.35,0)*s,t,.16,s*.78))
    else: y=k1[1]-y0(b);ch=o[1]+.62*s;q_=max(0,b-.62);L.append(bomba((k1[0]+1.2*q_*s,max(ch,y)+.5*abs(math.sin(q_*9))*math.exp(-q_*5),k1[2]+.6*min(b,.62)),t,0,s*.78))
    c1=None
    if p>.55: h=g(palma(W,'R',.12,.34)[0]);c1=pende(h,1.75*s,9*math.sin(t*3.+at*9),0,yaw);L.append(colar(h,c1,yaw,s,1.+.5*a))
    return L,c1
def s_larga(u,D,t):
    e=em_('larga-a-chave');b1=e('você')-.13;W0=PAR(-16)
    if u<b1:   # congela com a chave na mao; a ideia entra
        z=sm(u/b1);s1=rampa(u,e('cara')-.1,e('cara')+.5);s2=rampa(u,e('segredo')-.16,e('segredo')+.12);f=mixe(mixe(expr('surpreso',ab=.04,olho=1.06),expr('serio',ox=.14,pal=.34,altL=.12),s1),expr('surpreso',sorr=.9,larg=1.1,iris=1.12,olho=1.14),s2)
        q=posed(idle(t,head=(2-6*s2,-8*s1*(1-s2),5*s1*(1-s2)),spine=(4+5*s2,0,0)),f,(0,0,0),t=t,hand=(('R',(-1.0,6.0,1.85)),('L',tuple(mix((1.0,5.0,1.7),(.95,6.9,1.9),s2)))),maos={'R':'punho','L':'segurar' if s2<.4 else 'um'},pulso={'R':((0,-.1,1),(0,-1,0)),'L':((-.3+.3*s2,.1+.9*s2,1-.8*s2),(0,1-s2,s2+.01))})
        L=[W0,q[:3],put(chave_ouro(),palma(q[3],'R',.16,.05)[0]+V(0,.18,0),R=rot('z',14)@rot('y',-20)),bomba(palma(q[3],'L',.55,.05)[0]+V(0,.35,0),t,.16,.78) if s2<.02 else None]
        for i,x in enumerate((-.62,.62)): L.append(brilhinho(q[3]['head'][0]@V(x*.8,8.45,1.75)+q[3]['head'][1],max(0,s2*(1-abs(u-e('segredo')-.34-.08*i)/.30)),V(0,8,12),.40,'#fff0c0',25+90*(u-e('segredo'))))
        return tela(join(*[a for a in L if a is not None]),mix((1.4,7.6,12.6),(.2,7.9,8.3-.9*s2),z),mix((0,7.2,0),(0,7.75,0),z),44,'frio',[(4,10,8,1.35,1.05,.75,10),(-5,6,5,.4,.45,.8,8)],t=t,shake=.012+.05*max(0,1-abs(u-e('segredo'))/.2))
    x=u-b1;z=sm(x/(D-b1));L=[W0];fi=[]
    def don_(pose,f,**k): q=posed(pose,f,t=t,wind=.3,**k);return q[:3],q[3],lambda p:np.asarray(p,float)
    a,c=larga(t,u,e,0,don_,'determinado','feliz',(0,0,0));L+=a
    if c is not None: fi.append(luz_colar(c,1.2,t))
    for nm,tr,o,k in GENTE4:
        s=1.;yw=-o[0]*1.6
        def corpo(pose,f,**kk): q,I_=aventureiro(nm,tr,pose,f,tuple(o),yw,t,s,k,**kk);return q,I_['W'],I_['g']
        a,c=larga(t,u,e,.05+.018*k,corpo,'serio','feliz',tuple(o),TIPOS[nm]['alt'],yw);L+=a;L.append(degrau(o))
        if c is not None and k in(0,1,2): fi.append(luz_colar(c,.7,t,3.2))
    return tela(join(*[a for a in L if a is not None]),mix((2.6,6.2,15.6),(-.6,4.4,17.4),z),mix((0,6.4,-2),(0,8.0,-3),z),50,'frio',[(5,14,8,1.25,1.0,.75,15),(-7,10,-3,.6,.7,1.2,12)]+fi,t=t,ext=26,cen=(0,6,-4),shake=.02+.10*max(0,1-abs(u-e('chave')-.80)/.10)+.16*max(0,1-abs(u-e('bomba')-.80)/.12))
@unico
def _degrau(h): m=M();c=srgb('#565d70');box(m,(0,-h/2,0),(4.6,h,3.4),'x',c);box(m,(0,-.1,.1),(4.7,.24,3.5),'x',c*1.3);return static(m)
def degrau(o): return put(_degrau(round(float(o[1]),2)),o)
# ---- 5. a porta que so a chave abre
def s_porta(u,D,t):
    e=em_('porta-trancada');b1=e('porta')-.16;b2=e('quem')-.14;b3=e('você')-.13;T_=put(tesouro(),(0,0,-4.4));OU=lambda k=1.:(0,5.4,-3.2,3.2*k,2.1*k,.62*k,5.2)
    if u<b1:   # de dentro: a cara dele na grade, iluminada pelo ouro
        z=sm(u/b1);q=posed(idle(t,head=(4+4*math.sin(t*3),14*math.sin(t*2.2),0)),expr('surpreso',sorr=1.,ab=.30,oy=-.12,iris=1.1),(0,-.15,2.75),180,t=t,hand=(('R',(-.95,7.2,1.6)),('L',(.95,7.2,1.6))),maos='segurar',pulso={'R':((0,1,.4),(0,0,1)),'L':((0,1,.4),(0,0,1))})
        return tela(join(porta_grade(),T_,q[:3],motes(t,20,(0,6,-2.4),(5,6,2),3,'#ffd070',.03,.9,2.4)),mix((1.0,8.5,-6.3),(.2,8.4,-4.9),z),(0,8.05,0),42,'frio',[(0,6.2,-2.6,2.9,1.95,.62,4.6)],t=t,ext=20,cen=(0,5,0))
    if u<b2:   # enfia o colar na fechadura, gira, e nada
        x=u-b1;z=x/(b2-b1);g=70*rampa(u,e('trancada')-.10,e('trancada')+.16)-70*rampa(u,e('trancada')+.22,e('trancada')+.40)+55*rampa(u,e('trancada')+.44,e('trancada')+.58);p=FECHADURA+V(0,.05,.62-.18*sm(x/.3))
        q=posed(idle(t,spine=(12,0,0),head=(8,-4,10)),expr('determinado',ab=.05,oy=-.08),(.15,0,3.05),188,t=t,hand=('R',(-1.15,5.0,1.95)),maos={'R':'pinca'},pulso={'R':((.1,.2,1),(1,0,0))});h=palma(q[3],'R',.10,.42)[0]
        c=colar(h,p,0,1.,1.,R=rot('y',18)@rot('z',g));return tela(join(porta_grade(),T_,q[:3],c),mix((8.4,7.2,7.4),(7.4,6.8,6.4),z),(.75,6.1,1.5),46,'frio',[OU(.8),luz_colar(p,1.,t),(6,9,8,1.1,.95,.85,9)],t=t,ext=20,cen=(0,5,0),shake=.01+.05*(abs(g)>8 and g<66))
    if u<b3:   # o outro chega assobiando, abre, entra, e fecha
        x=u-b2;L=b3-b2;A=e('chave')-b2;ab=78*rampa(x,A-.12,A+.16)*(1-rampa(x,L-.34,L-.10));w=rampa(x,0,A-.16);en=rampa(x,A+.02,L-.36);P_=mix(V(6.4,0,5.4),V(1.5,0,2.2),w);P_=mix(P_,V(.2,0,-2.6),en);yw=-128+(-52)*rampa(x,A-.34,A)
        n,I_=aventureiro('loiro','cacador',walk(t*9.5,.9*(1-rampa(x,A-.3,A-.12)*(1-rampa(x,A,A+.1))),head=(-6,0,0)),expr('confiante',ab=.18,larg=.5,sorr=.2),tuple(P_),yw,t,maos={'R':'punho'},**(dict(hand=('R',(-.9,5.4,1.95))) if x<A+.14 else {}));k=put(chave_ouro(),I_['g'](palma(I_['W'],'R',.16,.3)[0]),0,.8,rot('y',yw)@rot('x',-90))
        d=posed(idle(t,head=(2,46-60*w+18*en,0)),expr('surpreso' if x>A-.2 else 'curioso',ab=.12),(-2.3,0,3.1),122+30*en,t=t,hand=('R',(-.7,5.4,1.8)),**PINCA);dm,p=segura(d,1.6,7*math.sin(t*3),0,20);no=[note(P_+V(-.4,9.6+1.3*((t*.9+i*.5)%1),.8),((t*.9+i*.5)%1),i) for i in range(2)] if x<A+.1 else []
        return tela(join(porta_grade(ab),T_,n,k,dm,*no),mix((1.0,6.6,16.6),(.5,6.8,15.6),sm(x/L)),(-.1,5.8,0),47,'frio',[OU(.7+.9*ab/78),luz_colar(p,1.,t),(5,11,10,1.1,.95,.85,12)],t=t,ext=20,cen=(0,5,0),shake=.02+.45*max(0,1-abs(x-L+.08)/.09))
    x=u-b3;z=sm(x/(D-b3));mo=rampa(u,e('com')-.15,e('muito'));f=mixe(expr('vazio',ab=0),expr('ironico',sorr=.9,pal=.40,tor=.2,altL=.05),mo);tr=olho_treme(f,x,rampa(u,e('bonito')+.35,D-.1)*.8)   # do lado de fora, com um colar muito bonito
    d=posed(idle(t,head=(4,-10*mo,-6*mo)),tr,(-.3,0,3.6),0,t=t,hand=('R',tuple(mix((-1.05,5.3,1.6),(-1.35,8.05,1.35),mo))),**PINCA);dm,p=segura(d,1.35,6*math.sin(t*2.6),0);ss=max(0,math.sin((u-e('com'))*7))*mo
    return tela(join(porta_grade(),T_,dm,brilhinho(p+V(.35,.35,.4),ss,V(0,7,15),.55,'#fff0c0',30*x)),mix((.5,7.0,15.6),(-.6,7.3,12.8),z),mix((-.1,6.3,0),(-.75,6.8,2),z),46,'frio',[OU(.9),luz_colar(p,1.,t),(5,11,12,1.05,.9,.8,11)],t=t,ext=20,cen=(0,5,0))
def note(o,k,i=0):
    """nota de musica do assobio, subindo"""
    m=M();c=srgb('#ffe2a0');a=1-k;s=.55*math.sin(math.pi*min(1,k*1.05+.02));lathe(m,[(-.10,.20),(.10,.20)],'x',c,(0,0,0),rot('x',90),seg=8);box(m,(.17,.42,0),(.07,.85,.07),'x',c);box(m,(.33,.78,0),(.36,.14,.07),'x',c,rot('z',-24));return put(lum(static(m),1.4),V(*o)+V(.7*math.sin(k*5+i*2),0,0),0,max(.02,s),rot('z',14*math.sin(k*6+i)))
# ---- 6. tentou de tudo: um corte por tentativa
def s_tentativas(u,D,t):
    e=em_('tentativas');b1=e('mostra',1)-.13;c1=e('nada',1)-.10;c2=e('morre')-.10;b2=e('pula')-.14;c3=e('vai')+.06;b3=e('zera')-.14
    if u<b1:   # o portao de pedra tem ate um encaixe redondo... e nada
        z=sm(u/b1);n=e('nada');tk=max(0,math.sin((u-n-.05)*22))*rampa(u,n,n+.05)*(1-rampa(u,n+.42,n+.5));P_=V(.0,8.,.42+.30*tk);q=posed(idle(t,spine=(6,-14,0),head=(-8,-8+26*rampa(u,n-.1,n+.2),12*rampa(u,n-.1,n+.2)),bob=.02),mixe(expr('determinado',oy=.05),expr('curioso',ab=.10),rampa(u,n-.1,n+.15)),(-1.75,0,2.45),164,t=t,hand=('R',(-1.05,7.75,2.0-.25*tk)),maos={'R':'pinca','L':'aberta'},pulso={'R':((0,.5,1),(0,-1,.3))})
        h=palma(q[3],'R',.12,.42)[0];co=colar(h,P_,0,.96,1.+.5*rampa(u,.4,.9)*(1-rampa(u,n-.2,n)),R=rot('y',0));return tela(join(put(muro(cor=MURO),(0,0,-1.2)),portao(),q[:3],co),mix((7.6,6.6,13.0),(6.2,7.4,10.4),z),mix((-.5,6.8,0),(-.35,7.1,.6),z),50,'frio',[luz_colar(P_,1.1,t,5),(6,14,10,1.15,1.,.9,13)],t=t,ext=24,cen=(0,8,0),shake=.01+.05*tk)
    if u<b2:
        W0=put(muro(cor='#6b6474'),(0,0,-15));LU=[(7,16,9,1.7,1.25,.75,16),(-9,8,4,.55,.6,1.0,12)]
        if u<c1:   # ergue o colar para o chefe, que se abaixa para ver
            x=u-b1;z=sm(x/(c1-b1));ba=rampa(x,.15,.7);q,Ig=chefao(idle(t,head=(26*ba,0,0),spine=(20*ba,0,0)),mixe(expr('bravo'),expr('curioso',oy=-.10),ba),(0,0,-6),0,t,2.4,arma=('R',(-.45,1,.35)))
            d=posed(idle(t,head=(-22,0,0),spine=(-4,0,0)),expr('confiante'),(-1.5,0,5.5),180,t=t,hand=('R',tuple(mix((-1.9,6.6,1.0),(-2.75,8.3,.5),ba))),**PINCA);dm,p=segura(d,1.5,8*math.sin(t*3),0,180,giro=0);return tela(join(W0,q,dm),mix((4.4,4.4,17.5),(3.2,4.8,16.0),z),mix((0,11.6,-3),(0,12.6,-3),z),58,'frio',LU+[luz_colar(p,1.,t,5)],t=t,ext=34,cen=(0,10,0),shake=.02)
        if u<c2:   # olha o colar, olha para ele
            x=u-c1;z=x/(c2-c1);v=rampa(x,.30,.42);q,Ig=chefao(idle(t,head=(24,4,8*v),spine=(20,0,0)),mixe(expr('curioso',ox=-.12,oy=-.13,pal=.18),expr('ironico',ox=.05,oy=-.14,pal=.42,altR=-.08),v),(0,0,-6),0,t,2.4,arma=('R',(-.45,1,.35)));c=Ig['g'](Ig['W']['head'][0]@V(0,8,1.2)+Ig['W']['head'][1]);pn=c+V(-1.35+.25*math.sin(t*3),-1.75,4.6)
            return tela(join(W0,q,colar(pn+V(0,2.1,0),pn,0,1.,1.)),mix(c+V(-.8,-1.2,11.6),c+V(-.5,-1.1,10.6),z),c+V(-.35,-1.15,0),46,'frio',[(4,18,8,1.5,1.15,.75,14),luz_colar(pn,.8,t)],t=t,ext=30,cen=(0,12,0))
        x=u-c2;H_=.16;y=x-H_;W1=[W0]   # e o acerta. So o braco sai do buraco, com o colar na mao
        ar=rampa(x,-.1,.05);ba=max(0,min(1,(x-.05)/(H_-.05)))**2;so=rampa(y,.45,.95);q,Ig=chefao(idle(t,spine=(-8+44*ba-30*so,0,0),head=(4+14*ba,0,0)),mixe(expr('bravo',ab=.3),expr('sereno',sorr=.7),so),(0,0,-6),0,t,2.4,hand=('R',tuple(mix(mix((-1.2,8.2,.3),(-.35,5.2,2.3),ba),(-1.7,4.3,1.),so))),arma=('R',tuple(mix(mix((-.3,1,-.5),(.05,-.35,1),ba),(-.5,1,.2),so))));L=W1+[q]
        if y<0: d=posed(idle(t,head=(-22,0,0)),expr('medo',ab=.4),(-1.5,0,5.5),180,t=t,hand=('R',(-2.75,8.3,.5)),**PINCA);dm,p=segura(d,1.5,0,0,180,giro=0);L.append(dm)
        else:
            sb=-4.55-.5*max(0,1-y/.2);tb=1-rampa(u,e('mão')+.1,D);g=5*math.sin(t*2.4)*min(1,y*2);d=posed(idle(0,head=(0,0,0)),'dor',(-1.3,sb,5.6),180,t=t,hand=('R',(-2.35+.02*g,8.75,.15)),maos={'R':'pinca'},pulso={'R':((0,.3,1),(0,-1,.3))},sem=('head','hat','cape','sword','spine','hips','armL','foreL','handL','thighL','thighR','shinL','shinR','footL','footR'));h=palma(d[3],'R',.14,.30)[0];dm,p=segura(d,p=h+V(.30+.12*g/5+.7*math.exp(-y*3)*math.sin(y*14),-1.45,.75),giro=0);L+=[dm,cratera((.05,0,5.6)),poeirao((0,.1,5.6),y,50,3,.55,1.3,'#9a94a4',.6),burst((-.6,.4,5.8),y,36,'#b8b2c4',4,13,.24,.9)];ch=chapeu();a=min(1,y/.9);L.append(put(ch,V(-1.2-1.6*a,.15+9*a*(1-a),5.7+.6*a),0,.95,eul(20-14*a+360*a,40,24*(1-a))))
        z=rampa(y,.15,.9);return tela(join(*[a for a in L if a is not None]),mix((3.2,4.8,16.0),(2.4,4.6,15.8),z),mix((0,10.0,-3),(.35,3.2,3.),z),mix([58],[46],z)[0],'frio',LU+[luz_colar(p,1.,t,5)],t=t,ext=34,cen=(0,10,0),shake=.02+.95*max(0,1-abs(y)/.30)*(y>-.01))
    if u<b3:
        CE=[penhasco(),vale_fundo()];md=limpo(.0035,'dia_')
        if u<c3:   # na beira, de bracos abertos
            x=u-b2;z=x/(c3-b2);pu=rampa(u,e('alto')-.05,c3);a=rampa(x,.05,.45);q=posed(idle(t,spine=(-6+26*pu,0,0),head=(-12+4*pu,0,0),thighL=(-40*pu*(1-pu)*3,0,0),armL=(-10,0,5+82*a)),expr('confiante',ab=.15),(0,.0+2.2*pu*(1-pu)+0*pu,1.3-2.6*pu),180,t=t,wind=1.1,back=.9,hand=('R',tuple(mix((-1.6,4.4,.6),(-3.3,6.9,.35),a))),maos={'R':'pinca','L':'aberta'});dm,p=segura(q,1.35,10*math.sin(t*3),0,180,giro=205)
            return tela(join(*CE,dm),mix((-6.8,5.4,-10.5),(-4.6,4.4,-9.8),z),mix((0,6.0,1),(0,6.6,0),z),50,md,[luz_colar(p,1.,t),(-4,6,-9,.8,.7,.6,14)],t=t,ext=30,cen=(0,2,0),shake=.01)
        x=u-c3;tq=e('não')+.02-c3;L=list(CE);k=min(1,x/tq);y=-79*k*k;P0=V(.0,y,-3-17*k)   # visto de cima, ate virar uma nuvenzinha
        if x<tq: q=posed(idle(t,head=(-30,0,0),armL=(-10,0,88),thighL=(-6,0,14),thighR=(4,0,-14),spine=(4,0,0)),'confiante',tuple(P0+V(0,0,-4.5)),0,t=t,wind=1.5,back=1.6,hand=('R',(-3.3,6.6,.3)),maos='aberta');T_=q[0];pv=P0;Rr=rot('y',18*math.sin(x*2)+180)@rot('x',88);bd=(((T_-(P0+V(0,5.2,-4.5)))@Rr.T)*1.15+pv,q[1],q[2]);h=((palma(q[3],'R',.12,.34)[0]-(P0+V(0,5.2,-4.5)))@Rr.T)*1.15+pv;c=h+V(-.6,1.0,-1.7);L+=[bd,colar(h,c,0,1.5,1.2,R=rot('x',-90))]
        else: v=x-tq;L+=[poeirao((0,-79,-20),v,26,3,.55,1.5,'#d8c8a4',.9)]
        return tela(join(*[a for a in L if a is not None]),mix((.8,17,-1.5),(.3,14,-4.5),sm(x/(b3-c3))),mix((0,-40,-9),(0,-60,-16.5),sm(min(1,x/tq))),46,md,[(0,14,-6,.9,.8,.7,18)],t=t,ext=40,cen=(0,-10,-6),shake=.01+.05*max(0,1-abs(x-tq-.05)/.12))
    x=u-b3;L_=D-b3;z=sm(x/L_);n=e('nada',2)   # zerou o jogo: braco erguido contra o sol... e um passarinho pousa
    q=posed(idle(t,head=(-14+18*rampa(u,n+.05,n+.35),4-16*rampa(u,n+.05,n+.35),0),spine=(-5,0,0),thighL=(-26,0,8),shinL=(20,0,0),bob=-.12),mixe(expr('determinado',ab=.05),expr('vazio',ox=-.13,oy=.13,pal=.42),rampa(u,n+.02,n+.25)),(0,2.35,0),14,t=t,wind=1.2,back=1.2,hand=('R',(-2.75,8.75,.55)),maos={'R':'punho'},pulso={'R':((0,1,.05),(0,0,1))})
    h=palma(q[3],'R',.10,.18)[0];dm,p=segura(q,2.35,5*math.sin(t*2)*(1-.6*rampa(u,n-.1,n))+9*rampa(u,n-.03,n+.04)*math.exp(-max(0,u-n)*3)*math.cos((u-n)*9),0,14,giro=8,f=.18);vo=rampa(u,n-1.0,n-.02);po=p+V(.02,.70,.10);pa=passaro(poly([po+V(-13,5,-6),po+V(-6,4.2,2),po+V(-1.4,1.6,1.),po],vo),t,1-rampa(u,n-.1,n+.05),60*(1-vo)+20,1.25,'#5c86b8','#e0a040')
    pico=cume();return tela(join(pico,horizonte(-60.),disco(1.02,'#ffd98a',30,2.2,0),dm,pa,motes(t,40,(0,8,0),(18,18,14),4,'#ffcf80',.05,.5,2.)),mix((3.4,3.2,17.8),(-1.0,6.2,12.2),z),mix((-.5,8.4,0),(-1.05,8.9,0),z),52,'ouro',[luz_colar(p,1.1,t,5),(4,9,11,1.35,.95,.62,13)],t=t,ext=26,cen=(0,6,0),shake=.01)
@unico
def cratera_(): 
    m=M();r=don.rng;c=srgb('#4a4652')
    for i in range(16): a=2*math.pi*i/16+r.uniform(-.1,.1);d=r.uniform(1.0,1.6);rock(m,(d*math.sin(a),.0,d*math.cos(a)),r.uniform(.3,.62),'#5d586a')
    for i in range(9): a=2*math.pi*i/9+.2;l=r.uniform(2.6,4.6);b=a+r.uniform(-.25,.25);m.tri(V(1.2*math.sin(a-.09),.03,1.2*math.cos(a-.09)),V(1.2*math.sin(a+.09),.03,1.2*math.cos(a+.09)),V(l*math.sin(b),.03,l*math.cos(b)),c*.35,'x')
    lathe(m,[(-.02,1.25),(.035,1.2)],'x',c*.25,seg=12);return static(m)
def cratera(o): return put(cratera_(),o)
@unico
def cume():
    m=M();r=don.rng;c=srgb('#8a6f60');lathe(m,[(-46,26),(-20,12),(-6,5.2),(1.2,3.2),(2.35,2.3)],'x',c,seg=9)
    for i in range(22): a=r.uniform(0,6.28);y=r.uniform(-9,1.6);d=2.4+(1.8-y)*.62;rock(m,(d*math.sin(a),y,d*math.cos(a)),r.uniform(.5,1.5),'#7d6458')
    return static(m)
# ---- 7. o quadro de detetive
def s_quadro(u,D,t):
    e=em_('quadro');b1=e('só',1)-.10;b2=e('é')-.14;x=u;Q=[quadro_pistas(),fios_pistas()];co=colar((0,1.75,.5),(.03*math.sin(t*1.7),0,.62),0,1.15)
    if u<b1:   # do colar ate o quadro que nao acaba
        z=min(1,u/b1);k=z**1.9;d=3.1+55*k;return tela(join(*Q,co),(1.6*math.sin(z*2.2)*(.2+2*k),-.3-3.4*k,d),(0,-.2-1.6*k,0),50,'quadro',[(1.5+6*k,3+9*k,2.5+d*.42,2.0,1.45,.80,3.2+d*.62)],t=t,ext=20+50*k,cen=(0,0,0),shake=.01)
    BD=[(q[0]+V(0,13,-9),q[1],q[2]) for q in Q]
    if u<b2:   # ele, enrolado no proprio fio
        x=u-b1;z=sm(x/(b2-b1));tr=6*math.sin(t*5)*max(0,1-x);q=posed(idle(t,spine=(5,7*math.sin(t*1.3)+tr,3*math.sin(t*1.7)),head=(8-6*z,-8*math.sin(t*1.3),-6),armL=(-20,0,14),armR=(-16,0,-14)),expr('medo',ab=.03,sorr=.5,pal=.05,iris=.62),(-.1,0,0),6*math.sin(t*.9),t=t,wind=.1,hand=(('R',(-1.45,6.55,1.6)),('L',(.75,5.3,1.7))),maos={'R':'pinca','L':'segurar'},pulso={'R':((.2,-.1,1),(0,-1,0)),'L':((-.3,.2,1),(0,1,.1))})
        dm,p=segura(q,1.0,8*math.sin(t*3),0);W_=q[3];ct=W_['spine'][0]@V(0,6,0)+W_['spine'][1];F=[tira_fio(a,b) for a,b in ((ct+V(1.2,.3,.6),V(7,16,-8.5)),(ct+V(-1.3,-.2,.6),V(-8,13,-8.5)),(ct+V(.6,-1.6,.8),V(9,6,-8.5)),(ct+V(-.9,-2.0,.7),V(-6.5,5,-8.5)))]
        ps=put(papel_(),palma(W_,'L',.12,.5)[0]+V(.1,.7,.2),-10,.42,rot('x',-14)@rot('z',8));return tela(join(*BD,dm,enrolado(W_,t,7),ps,*F),mix((1.6,7.4,13.2),(.4,7.8,9.6),z),mix((0,6.6,0),(0,7.2,0),z),46,'quadro',[(4,11,9,1.7,1.25,.75,12),luz_colar(p,.8,t)],t=t,ext=24,cen=(0,8,0),shake=.01)
    x=u-b2;z=sm(x/(D-b2));k=.02+.98*rampa(u,e('quase')-.05,e('texto')-.05);h1,h2=2.7,2.7*1600/411   # o roteiro deste video, e a pagina dos fas
    q=posed(idle(t,head=(6-26*k+20*rampa(u,e('texto')+.1,e('vídeo')),-24+14*k,6),spine=(3,-8,0)),mixe(expr('curioso',oy=.05),expr('surpreso',ab=.2),k),(-1.0,0,-1.6),0,t=t,wind=.1,hand=(('R',(-1.55,6.3,1.4)),('L',(1.1,5.0,1.4))),maos={'R':'pinca'},pulso=PINCA['pulso']);dm,p=segura(q,1.0,8*math.sin(t*3),0)
    return tela(join(*BD,dm,enrolado(q[3],t,7),rolo((-3.1,13.4,1.4),1.,2.1,h1,6,3,t),rolo((2.9,13.4,1.4),k*.97+.03,2.1,h2,-6,5,t)),mix((.8,7.2,21.5),(.1,7.6,20.4),z),mix((0,7.4,0),(0,7.7,0),z),48,'quadro',[(3,12,11,1.8,1.3,.8,15),luz_colar(p,.7,t)],t=t,ext=26,cen=(0,8,0),shake=.01+.05*max(0,1-abs(u-e('texto'))/.12))
def tira_fio(a,b,w=.07): d=b-a;m=M();box(m,(a+b)/2,(w,np.linalg.norm(d),w),'x',srgb('#c81e26'),align(V(0,1,0),d));return static(m)
# ---- 8. ele nao conta
def s_nao_conta(u,D,t):
    e=em_('nao-conta');b1=e('e')-.12;b2=e('nunca')-.32;b3=e('pronto')-.14;W0=PAR();SP=[(1.5,13.5,1.0,3.4,2.05,.95,11),(5,12,15,.55,.50,.55,9)]
    if u<b2:
        if u<b1: x=u;z=sm(u/b1);P_=povo.vive('vulto',t,head=(0,8*math.sin(t*1.7),0));kw=dict(hand=CRUZA['hand'],maos='punho');ey,at=mix((-3.6,7.8,18.2),(-1.6,8.4,15.4),z),(.2,10.2,-6);k=rampa(u,e('perguntaram')-.2,e('novo')+.2)
        else:   # segredo... e que nao, com o dedo
            x=u-b1;z=sm(x/(b2-b1));sg=rampa(u,e('segredo')-.30,e('segredo')-.05)*(1-rampa(u,e('não')-.25,e('não')-.02));nn=rampa(u,e('não')-.25,e('não')-.02);g=math.sin((u-e('não'))*13.5)*nn;P_=povo.vive('vulto',t,head=(2,-9*g,-5*g));h0=mix(mix((-1.6,4.2,.5),(-.10,6.95,1.55),sg),(-1.95+.38*g,7.0,1.25),nn)
            kw=dict(hand=(('R',tuple(h0)),('L',(1.5,4.2,.6))),maos={'R':'um','L':'punho'},pulso={'R':((.45*g*nn+.10,1,.0),(0,0,1))});ey,at=mix((1.2,10.4,12.6),(.2,11.0,11.4),z),(-.6,12.9,-6);k=1.
        s_,g_=vulto(t,(.2,1.2),-6.7,1.9,P_,**kw);return tela(join(W0,s_,*micros(t,(.2,14.,-6),k,.0,4,3,5.6),motes(t,24,(0,10,0),(14,14,8),5,'#b8b0a0',.035,.25,.9)),ey,at,50,'estudio',SP,t=t,ext=24,cen=(0,8,0),shake=.012)
    if u<b3:   # tranca no cofre
        x=u-b2;fe=e('nunca')+.04;f=max(0,min(1,(u-fe+.24)/.24))**2;v=rampa(u,fe+.10,b3-.05);p0=put(papel_(),(-.3,3.72,-.1),0,.62,rot('x',-8));qm=put(letras('?',1.7,.12,'#a8232c'),(-.3,2.95,.15),0,1.,rot('x',-8));z=sm(x/(b3-b2));o=(0,3.0,-2)
        cf=cofre(o,104*(1-f),-430*v,0,1.35,join(p0,qm));L=[put(muro(cor=MURO),(0,0,-6)),put(balcao(3,3.),(0,-1.2,-1.8),0,1.),cf];hd=V(o[0]+3.4*math.cos(1.8*(1-f)),7.0,o[2]+2.9+1.0*(1-f)*4.4);c_=V(0,3.0+2.8*1.35,2.0);a=-math.radians(430*v)+1.0;mh=mix(hd+V(.2,.3,.5),c_+V(1.35*math.cos(a),1.35*math.sin(a),.15),rampa(u,fe,fe+.14))
        L+=[mao_terno(mh,t,'segurar',2.0,rot('z',-16+18*math.cos(a)*(u>fe))@rot('x',34),'pinca',9.,-1,'#1d2030','#b98a6e')];return tela(join(*L),mix((3.6,8.4,13.6),(1.6,7.6,11.2),z),mix((.2,6.6,0),(.0,6.7,0),z),48,'estudio',[(3,12,8,1.9,1.35,.85,11),(-.4,6.6,-1.2,2.0*(1-f),1.5*(1-f),.6*(1-f),4)],t=t,ext=24,cen=(0,6,0),shake=.01+.55*max(0,1-abs(u-fe)/.16)*(u>fe-.01))
    x=u-b3;z=sm(x/(D-b3));M_=[3,4,5,6];v=rampa(x,.55,.80)+rampa(x,1.15,1.40)+rampa(x,1.75,2.0)   # ninguem dormiu mais; abril, maio, junho, julho
    q=posed(sitp(t,bob=-3.05,head=(9,-3+2*math.sin(t*9)*.3,0),spine=(16,0,0),thighL=(-104,0,9),thighR=(-104,0,-9),shinL=(112,0,0),shinR=(112,0,0)),olho_treme(expr('medo',ab=0,sorr=-.1,pal=0,olho=1.16,iris=.55,baixo=.22),x,.55),(-.4,-.55,1.5),4,t=t,wind=.05,hand=(('R',(-.78,4.0,2.35)),('L',(.72,3.7,2.2))),maos={'R':'pinca','L':'segurar'},pulso={'R':((0,-.2,1),(0,-1,0))},sem=('sword',));dm,p=segura(q,1.15,10*math.sin(t*2.2),0,n='R',giro=4)
    return tela(join(put(muro(cor='#5a627a'),(0,0,-5)),calendario((.6,12.7,-4.6),v,M_,1.12),dm,vela((3.4,0,2.6),t,1.),vela((-4.0,0,.8),t+3,1.)),mix((1.2,6.2,18.4),(.2,6.0,15.0),z),mix((.1,5.5,0),(.0,5.0,0),z),50,'vigilia',[(3.4,3.2,3.2,2.3,1.25,.42,8),(-4,3.2,1.6,1.5,.8,.3,6),(1,13,3,.55,.50,.52,8),luz_colar(p,.7,t,3.)],t=t,ext=24,cen=(0,6,0),shake=.006)
# ---- 9. a falsa vitoria
@unico
def margem():
    """beira de pedra do lago, com picos ao longe"""
    r=don.rng;m=M();c=srgb('#565d78')
    for i in range(-9,10):
        for j in range(11): box(m,(i*2.6+1.3*(j%2),-.22+r.uniform(-.05,.05),1.2+j*2.2),(2.54,.5,2.14),'x',c*r.uniform(.72,1.1),eul(r.uniform(-1.5,1.5),r.uniform(-1,1),r.uniform(-1.5,1.5)))
    for i in range(16): x=r.uniform(4.6,13)*r.choice((-1,1));rock(m,(x,.2,r.uniform(-1.5,14)),r.uniform(.6,1.9),'#4a5170')
    for i in range(26): a=r.uniform(-1.25,1.25);d=r.uniform(38,58);h=r.uniform(9,24)*(.45+abs(a)*.6);x,z=d*math.sin(a),-d*math.cos(a)+4;lathe(m,[(-2,h*.42),(h*.45,h*.24),(h,.1)],'x',srgb('#2c3154')*r.uniform(.8,1.2),(x,0,z),eul(0,r.uniform(0,90),r.uniform(-8,8)),seg=5)
    return static(m)
def lagrimas(W,t,k=1.,o=(0,0,0)):
    """duas correntes de lagrimas de desenho, saindo dos olhos"""
    A,b=W['head'];m=M();c=srgb('#bfe4ff')
    for s_ in(-1,1):
        for i in range(7): f=((i/7+t*1.5)%1);y=8.05-1.45*f;x=s_*(.80+.16*f+.05*math.sin(t*9+i));z=1.62-.05*f;elipsoide(m,A@V(x,y,z)+b,(.12*k,.20*k,.08),'x',c,4,6)
    return lum(static(m),1.25)
PQ=V(1.9,4.6,-12.5)   # onde o outro colar flutua
def s_portal(u,D,t):
    e=em_('portal');hit=e('sai')-.03;b1=e('abre')-.48;b2=e('um')-.14;b3=e('era')-.13;b4=e('só')-.12;b5=e('era',1)-.13;b6=e('seu')-.24;PO=V(1.3,8.4,-18);LZ=lambda k:(1.3,8.5,-12.,1.5*k,1.4*k,3.0*k,17);LU=(5,12,14,.62,.62,.85,16)
    if u<b1:   # o golpe final no gigante de cristal, em camera lenta; o colar cai dele
        x=u-hit;v=x*.42 if x>0 else x;z=sm(u/b1);g_=rampa(x,-.16,.02);sw=(tuple(mix((-.1,7.7,.7),(-.05,3.6,2.3),g_)),tuple(mix((.1,.7,-.8),(.25,-.3,1),g_)))
        q=posed(stance(1,.15*g_,spine=(6+16*g_,-10+16*g_,0),head=(-16+4*g_,8,0)),'bravo',(-2.35,-.2,2.6),168,t=t if x<0 else hit+v,wind=1.2,back=.6,sword=sw);y=6.6+2.2*max(0,v)*1.6-7.2*max(0,v)**2*1.15;p=V(.25+.5*max(0,v),max(1.0,y),-3.2+2.4*max(0,v))
        L=[lago(t,onda=((0,0,-5),v) if x>0 else None),margem(),golem(t,v if x>0 else -1,(0,0,-5.5),0,1.05,forca=1.0),q[:3]]
        if x>0: L+=[colar(p+rot('z',40*v*2)@V(.1,1.5,0),p,30+260*v,1.1,1.0,queb=True),burst((0,6.5,-4),v,70,'#cfe8ff',4,9,.20,1.3),*[brilhinho(p+V(0,.1,.8),1.25*rampa(x,.1,.4)*(1-.4*abs(math.sin(t*4))),V(1.5,5,14),.55,'#dfe9ff',25*t)]]
        w=rampa(x,.35,1.6);return tela(join(*[a for a in L if a is not None]),mix((2.4,4.2,15.6),(1.3,4.6,12.6),z),mix(mix((0,7.2,-4),(0,7.0,-4),z),p+V(-.2,.9,0),.75*w),52-6*w,'cristal',[LU,(0,6.5,-2,.9+2.6*max(0,1-abs(x)/.3),1.+2.6*max(0,1-abs(x)/.3),1.7+3*max(0,1-abs(x)/.3),11),(p[0],p[1],p[2]+1,1.0*w,1.0*w,1.5*w,5)],t=t,ext=26,cen=(0,6,0),shake=.02+.7*max(0,1-abs(x)/.22)*(x>-.02),expo=1.4+2.2*max(0,1-abs(x-.02)/.10))
    ab=rampa(u,e('abre')-.10,e('passagem')+.12)
    if u<b2:   # a passagem se abre sobre a agua
        x=u-b1;z=sm(x/(b2-b1));q=posed(idle(t,head=(-10,0,0),spine=(-3,0,0)),'surpreso',(-2.2,0,3.0),180,t=t,wind=.4+1.2*ab,back=-.4*ab,maos='aberta')
        return tela(join(lago(t,onda=((0,0,-17),max(0,u-e('abre')))),margem(),portal(PO,t,ab,7.4),q[:3],motes(t,40,(0,6,-6),(20,12,16),7,'#a9b4ff',.05,.9,2.)),mix((1.7,3.4,19.5),(1.0,4.0,17.6),z),mix((.1,7.0,-8),(.0,7.4,-8),z),50,'cristal',[LU,LZ(ab)],t=t,ext=28,cen=(0,6,-4),shake=.02+.22*ab*(1-rampa(u,e('passagem'),b2)))
    if u<b3:   # e ele tem um colar!
        x=u-b2;z=sm(x/(b3-b2));k=rampa(x,.0,.28);q=posed(idle(t*2,head=(-8,6*math.sin(t*9),4*math.sin(t*7)),spine=(-4,0,0)),expr('feliz',ab=.34,sorr=1.),(0,0,6.2),180,t=t,wind=.8,hand=('R',tuple(mix((-1.3,5.4,1.7),(-1.55,8.1,1.5),k))),**PINCA);dm,p=segura(q,1.3,12*math.sin(t*6),0,180,k=1.4,giro=180)
        T_=lagrimas(q[3],t,1.);return tela(join(margem(),dm,T_),mix((-.4,8.4,-5.2),(-.6,8.0,-3.4),z),mix((.3,7.2,6.2),(.45,7.3,6.2),z),42,'cristal',[(0,9,-4,1.25,1.2,2.1,13),luz_colar(p-V(0,0,1),1.4,t),(6,13,2,.9,.8,.8,12)],t=t,ext=26,cen=(0,6,4),shake=.05)
    if u<b5:
        r=min(1,max(0,(u-b3)/(b4-b3)));n=u-b4;zf=8.6-5.8*r;am=1-rampa(u,b4-.12,b4+.02);of=rampa(n,.0,.16);vi=rampa(u,e('não')-.02,e('não')+.18)   # corre de colar erguido... e a passagem nem liga
        q=posed(pm(idle(t,head=(-14+10*vi,0,0)),corre(t*13,1.),am),mixe(expr('feliz'),expr('vazio',pal=.30),vi),(-1.9,0,zf),180,t=t,wind=1.4*am+.1,back=1.*am,hand=('R',(-2.75,8.55,.6)),**PINCA)
        if vi>0: q=posed(idle(t,head=(4,-74*vi,-6*vi),spine=(0,-28*vi,0),hips=(0,-34*vi,0)),expr('vazio',ab=0,pal=.24),(-1.9,0,zf),180,t=t,wind=.1,hand=('R',(-2.6+.2*vi,8.5-1.*vi,.6)),**PINCA)
        dm,p=segura(q,1.45,(14*math.sin(t*9)*am+16*math.sin(t*20)*of*(1-vi)),0,180,k=1.5-.5*of,giro=0);eb=1.35*(1-of)+.10;cam_=(mix(V(2.0,2.7,zf+13.6),V(1.5,5.2,zf+13.0),of),mix(V(.2,7.6,zf-8),V(-.1,6.7,zf-6),of),50)
        im=tela(join(lago(t),margem(),portal(PO,t-.6*max(0,n),1.-.10*of,7.4,e=eb),dm,motes(t,50*(of<.5)+8,(0,6,-6),(20,12,16),7,'#a9b4ff',.05,.9,2.)),*cam_,'cristal',[LU,LZ(1.3*(1-of)+.30),luz_colar(p,1.3-.5*of,t)],t=t,ext=28,cen=(0,6,-4),shake=.10*am+.01)
        return raios(im,cam_,PO,.55*(1-of)*rampa(u,b3,b3+.2),t,13,.85,(.62,.66,1.),miolo=.25)
    if u<b6:   # o outro, quebrado, brilha la longe
        re=rampa(u,e('você')-.15,e('frente')+.05);ch=rampa(u,b5,e('outro')+.1);p=PQ+V(0,.22*math.sin(t*1.7),0);E_=p+V(.6,.5,4.2);cam_=(poly([E_,V(2.6,5.0,1.),V(1.7,6.0,18.4)],re) if re>0 else E_-V(0,0,.5*rampa(u,b5,e('você')-.15)),mix(p+V(0,.15,0),V(.2,6.4,-6),re),mix([44],[50],re)[0])
        q=posed(idle(t,head=(-4,4,0),spine=(9,0,0)),'triste',(-2.0,0,3.6),176,t=t,wind=.4,hand=(('L',(.55,6.3,3.0)),('R',(-2.0,4.7,.6))),maos={'L':'aberta','R':'pinca'},pulso={**PINCA['pulso'],'L':((0,.25,1),(0,-1,.2))});dm,_=segura(q,1.4,6*math.sin(t*3),0,180,giro=0)
        im=tela(join(*[a for a in (lago(t),margem(),portal(PO,t,1.,7.4,e=1.2),colar(p+V(0,1.7,-.1),p,14*math.sin(t*1.3),1.25,.80+.35*ch,queb=True),brilhinho(p+V(-.55,.62,.5),ch*(1.1+.5*math.sin(t*5))*(1+2.2*re),cam_[0],.34,'#e4ecff',20*t),dm,motes(t,40,(0,6,-10),(12,12,8),7,'#c4ccff',.05,.9,2.)) if a is not None]),*cam_,'cristal',[LU,LZ(.9),(p[0],p[1]+.4,p[2]+1.6,1.1,1.15,1.6,6)],t=t,ext=28,cen=(0,6,-4),shake=.01)
        return raios(im,cam_,p,.42*ch*(1-.5*re),t,11,.45,(.80,.86,1.),miolo=.3)
    x=u-b6;z=sm(x/(D-b6));s1=rampa(u,e('continuava')-.1,e('continuava')+.1)*(1-rampa(u,e('sem')+.05,e('sem')+.25));ou=rampa(u,e('sem')+.05,e('sem')+.35)*(1-rampa(u,e('nada')-.05,e('nada')+.15));vz=rampa(u,e('nada')-.02,e('nada')+.2)   # sacode, encosta no ouvido, e nada
    h=mix(V(-1.55,8.5,2.15),V(-2.45,8.7,.75),ou)+V(0,.32*math.sin(t*30)*s1,0);q=posed(sitp(t,head=(14-6*ou-8*vz,-10*(1-ou)*(1-vz)-6*ou,16*ou),spine=(12,0,0)),mixe(mixe(expr('curioso',oy=-.12),expr('curioso',ox=-.13,oy=.02,pal=.18),ou),expr('vazio',ab=0,pal=.28),vz),(-.2,0,5.2),6,t=t,wind=.15,hand=(('R',tuple(h)),('L',(1.1,2.9,1.9))),maos={'R':'pinca'},pulso=PINCA['pulso'],sem=('sword',));dm,p=segura(q,1.15,(18*math.sin(t*30)*s1+5*math.sin(t*2.4)),0,6)
    return tela(join(*[a for a in (lago(t),margem(),portal(PO,t,1.,7.4,e=1.),dm,motes(t,30,(0,6,-6),(20,12,16),7,'#a9b4ff',.05,.6,1.6)) if a is not None]),mix((.9,5.2,17.6),(.1,5.0,14.8),z),mix((-.2,3.9,0),(-.4,3.6,2),z),44,'cristal',[(4,8,12,1.15,.98,.95,11),LZ(.8),luz_colar(p,1.,t)],t=t,ext=26,cen=(0,5,0),shake=.01)
# ---- 10. a confissao
@unico
def mesinha():
    r=don.rng;m=M();c=srgb('#5a3a28')
    for i in range(5): box(m,(0,3.78,-2.2+i*1.12),(8.6,.42,1.08),'x',c*r.uniform(.85,1.15))
    box(m,(0,3.4,2.75),(8.4,.5,.2),'x',c*.8)
    for x in(-3.9,3.9):
        for z in(-2.2,2.3): box(m,(x,1.7,z),(.5,3.5,.5),'x',c*.75)
    return static(m)
def mic_mesa(o,alvo): o=V(*o);d=V(*alvo)-o;d/=np.linalg.norm(d);l=(o[1]-4.05)/d[1];f=o-d*l;m=M();lathe(m,[(0,.72),(.14,.66),(.22,.15)],'x',srgb('#4a4148'),(f[0],3.99,f[2]),seg=10);return join(micro(o,alvo,.72,l/.72-1.75),static(m))
LET=[('PEGA',4.0,-1.45,1.5),('DINHA',4.0,1.6,1.5)]
def pegadinha(u,t0,passo=.105,tomba=None):
    """a palavra cai na mesa letra por letra, em duas linhas. tomba: instante em que a ultima letra cai de costas"""
    L=[];i=0
    for w,y,z,h in LET:
        S=letras_soltas(w,h,.62,'#e8a92e',1.05,'#7a4a14');lw=S[-1][1]-S[0][1]+h*.8;k=4.25/lw if w=='DINHA' else 4.0/lw
        for q,x in S:
            v=u-t0-i*passo;i+=1
            if v<-.22: continue
            a=max(0,min(1,(v+.22)/.22));dy=9*(1-a*a);b=.28*abs(math.sin(v*17))*math.exp(-v*9) if v>0 else 0;rz=(9*math.sin(v*21)*math.exp(-v*7) if v>0 else 14*(1-a));rx=0
            if tomba and i==9: f=max(0,min(1,(u-tomba)/.26));rx=-86*f*f+(7*abs(math.sin((u-tomba-.26)*15))*math.exp(-(u-tomba-.26)*8) if u>tomba+.26 else 0)
            L.append(put(q,(x*k,y+dy+b,z),0,k,rot('x',rx)@rot('z',rz)))
            if 0<v<.5: L.append(poeirao((x*k,y+.05,z+.4),v,7,i,.16,.6,'#8a6a50',.35))
    return [a for a in L if a is not None]
def s_confissao(u,D,t):
    e=em_('confissao');b1=e('era')-.13;b2=e('isso')-.12;b3=e('aquele')-.13;W0=PAR();t0=e('era')+.02
    if u<b1:   # um microfone so; a sombra chega perto
        z=sm(u/b1);co=rampa(u,e('finalmente')-.1,e('confessa')+.35);r=rampa(u,e('criador')-.2,e('criador')+.3);P_=povo.vive('vulto',t,head=(4+10*co,7*math.sin(t*1.3)*(1-r),9*r*(1-co)),spine=(4+12*co,0,-9*co));s_,g=vulto(t,(1.2-1.5*co,1.6-2.0*co),-6.7,1.8+.28*co,P_,hand=(('R',tuple(mix((-1.75,3.9,.3),(-1.1,6.9,1.2),co))),('L',(1.75,3.9,.3))),maos={'R':'aberta'});al=(.6-1.0*co,13.,-6.5)
        q=posed(sitp(t,head=(-10-4*co,4,0),spine=(12+8*co,0,0)),'curioso',(-2.3,1.1,7.2),168,t=t,wind=.05,sem=('sword',));dm,p=segura(q,1.1,4*math.sin(t*2),0,168,giro=0)
        return tela(join(W0,s_,mesinha(),mic_mesa((.7,6.9,.6),al),dm,motes(t,30,(0,10,0),(14,14,8),5,'#b8b0a0',.035,.2,.9)),mix((2.6,7.6,20.5),(1.3,8.2,17.4),z),mix((.2,8.6,-3),(.1,9.0,-4),z),50,'estudio',[(1.5,13.5,1.0,3.2,1.95,.90,11),(1,9.5,4,1.1,.75,.42,7),(5,10,14,.40,.38,.46,9)],t=t,ext=24,cen=(0,8,0),shake=.008)
    if u<b2:   # PEGADINHA, letra por letra
        x=u-b1;z=sm(x/(b2-b1));P_=povo.vive('vulto',t,head=(10,0,0),spine=(10,0,0));s_,g=vulto(t,(0,.2),-6.7,1.9,P_);n=sum(max(0,1-abs(u-t0-i*.105-.03)/.07) for i in range(9))
        return tela(join(W0,s_,mesinha(),*pegadinha(u,t0),mic_mesa((3.6,6.2,-1.6),(1.,13.,-6.5))),mix((.8,10.4,12.2),(.1,9.9,10.8),z),mix((0,4.6,-.2),(0,4.5,0),z),44,'estudio',[(0,11,5.5,2.5,1.7,.95,9),(0,13,0,1.8,1.2,.6,8)],t=t,ext=20,cen=(0,5,0),shake=.01+.13*min(1,n))
    if u<b3:   # ele olha a palavra; a sombra da de ombros
        x=u-b2;z=sm(x/(b3-b2));o=rampa(u,e('pegadinha',1)-.18,e('pegadinha',1)+.06);dn=1-rampa(u,e('uma')-.05,e('uma')+.25);k=o*(.86+.14*math.sin(t*6));P_=povo.vive('vulto',t,head=(-4*o,0,15*o),bob=.18*o);s_,g=vulto(t,(2.5,-.9),-6.7,1.62,P_,hand=(('R',tuple(mix((-1.75,3.9,.3),(-2.35,5.9,1.),k))),('L',tuple(mix((1.75,3.9,.3),(2.35,5.9,1.),k)))),maos='aberta',pulso={'R':((-1,.2,.2),(0,1,.1),o),'L':((1,.2,.2),(0,1,.1),o)})
        f=olho_treme(mixe(expr('surpreso',oy=-.14,ab=.10),expr('vazio',ab=0,pal=.16),1-dn),x,rampa(u,e('pegadinha',1),e('pegadinha',1)+.25));q=posed(idle(t,head=(16*dn+3,-4,0),spine=(8,0,0),bob=-.4),f,(-1.0,0,-3.3),6,t=t,wind=.05,hand=(('R',(-1.75,6.6,1.5)),('L',(1.5,4.6,1.9))),maos={'R':'pinca','L':'aberta'},pulso={**PINCA['pulso'],'L':((0,0,1),(0,-1,0))});dm,p=segura(q,1.3,5*math.sin(t*2.5),0)
        return tela(join(W0,s_,dm,mesinha(),*pegadinha(u,t0,tomba=b3-.42)),mix((.6,10.6,14.6),(.1,10.2,13.0),z),mix((.1,6.1,-1),(0,6.2,-1),z),47,'estudio',[(1.5,12.5,3.5,2.5,1.6,.85,11),(-3,9,7,.95,.75,.65,9),luz_colar(p,.7,t)],t=t,ext=22,cen=(0,6,0),shake=.01+.10*max(0,1-abs(u-b3+.16)/.08))
    x=u-b3;z=sm(x/(D-b3));y=max(0,min(6.999,(u-e('aquele')-.12)/(e('durou')-.02-e('aquele')-.12)*7));i=int(y);v=i+sm(min(1,(y-i)*1.35));op=e('durou')-.02;w=rampa(u,op-.35,op+.55);ab=max(0,min(1,(u-op)/.34));ab=108*livre(ab)+7*math.sin((u-op)*11)*math.exp(-max(0,u-op)*3)*(u>op+.3)   # as folhas voam; o "nunca" abre sozinho
    L=[put(muro(cor=MURO),(0,0,-6)),put(balcao(3,3.),(0,-1.2,-1.8)),cofre((-.35,3.0,-2),ab,-500*rampa(u,op-.55,op),0,1.35,None),calendario((-.1,17.0,-4.4),v,list(range(3,11)),1.02)]
    if u>op: a=u-op;c=V(-.3+.5*math.sin(a*3.),7.9-1.15*a*a if a<.55 else 7.55-1.5*(a-.55),.1+2.6*livre(a/.8));L.append(confetinho(c,t,1.9))
    return tela(join(*[a for a in L if a is not None]),mix((2.4,8.6,17.6),(1.0,7.4,13.8),w),mix((.0,9.7,-2),(-.2,8.1,-2),w),49,'estudio',[(3,14,8,2.0,1.4,.88,14),(-.4,6.6,-1.0,2.2*w,1.6*w,.7*w,5)],t=t,ext=24,cen=(0,8,0),shake=.008+.30*max(0,1-abs(u-op-.30)/.10))
# ---- 11. o quadro desaba
@unico
def MONTE(): q=monte();return q[0],q[1]*.60,q[2]
def tomba_quadro(a): R=rot('x',a);return [((q[0]+V(0,13,0))@R.T+V(0,0,-9),q[1],q[2]) for q in (quadro_pistas(),fios_pistas())]
SO_BRACO=('head','hat','cape','sword','spine','hips','armL','foreL','handL','thighL','thighR','shinL','shinR','footL','footR')
def braco_do_monte(t,k,so=0.,x=1.35,yb=-2.35):
    """so o braco saindo do monte de papel, com o colar"""
    g=math.sin(t*1.7);d=posed(idle(0),'dor',(x,yb-1.6*(1-k),.35),0,t=t,hand=('R',(-2.45+.10*g,8.8,.35)),maos={'R':'pinca'},pulso={'R':((0,.3,1),(0,-1,.3))},sem=SO_BRACO);h=palma(d[3],'R',.14,.30)[0];return segura(d,p=h+V(.10+.16*g+.5*(1-k),-1.45,.85),giro=0,k=1.+so)
def s_desaba(u,D,t):
    e=em_('desaba');b1=e('máximo')-.24;b2=e('tava')-.14
    if u<b1:   # papel por papel, e depois o quadro inteiro
        a1=e('segredo')+.05;a2=e('final')+.05;a3=e('escondido')+.02;f=max(0,(u-a3)/(b1-a3));an=64*f*f;md=rampa(u,a3-.15,a3+.1);q=posed(idle(t,head=(4-20*md,6*md,0),spine=(4-6*md,0,0)),mixe(expr('vazio',ab=0,pal=.22),expr('medo',ab=.35),md),(-.1,0,0),0,t=t,wind=.1+.8*md,hand=(('R',(-1.5,6.3+.6*md,1.4)),('L',(1.3,4.6+2.*md,1.2))),maos={'R':'pinca','L':'aberta'},pulso=PINCA['pulso']);dm,p=segura(q,1.2,6*math.sin(t*3),0);L=[*tomba_quadro(an),dm,enrolado(q[3],t,7)];Hd=q[3]['head']
        def folha_cai(a,alvo,R,s): v=u-a;k=max(0,min(1,(v+.35)/.35));return None if v<-.35 else put(papel_(),mix(alvo+V(1.6,7,-1.5),alvo,k)+V(.8*math.sin(k*7)*(1-k),0,0),0,s,mix(eul(50,40,30),R,k**3))
        L+=[folha_cai(a1,Hd[0]@V(.05,10.35,.9)+Hd[1],Hd[0]@rot('x',-62)@rot('z',14),.62),folha_cai(a2,Hd[0]@V(.55,8.75,2.0)+Hd[1],Hd[0]@rot('x',-6)@rot('z',-12),.60)]
        n=int(6+70*rampa(u,.3,b1));L.append(papeis_ar(t,n,(0,8,0),(13,18,9),3,5.5+6*f,.85));return tela(join(*[a for a in L if a is not None]),mix((.7,7.5,14.6),(.2,7.2,13.0),sm(u/b1)),(0,7.0,0),46,'quadro',[(3,11,9,1.9,1.35,.8,13),luz_colar(p,.8,t)],t=t,ext=24,cen=(0,8,0),shake=.02+.35*f)
    x=u-b2;LU=[(3.5,11,9,1.9,1.35,.8,13)];fd=put(muro(cor='#5d4a3e'),(0,0,-8));so=u-e('efeito')-.12;pou=e('corvo')-.10
    k=rampa(u,b1+.32,b1+.85);dm,p=braco_do_monte(t,k,2.*max(0,1-abs(so)/.2));V0=V(1.55,3.55,1.15);vo=rampa(u,pou-1.35,pou);ol=rampa(u,pou+.05,pou+.2);cf=None
    if so>0: cf=p+V(.35+.75*livre(so/.6)+.2*math.sin(so*4),.4+2.9*livre(so/.5)-.75*so-.3*so*so,.9)
    bi=.5+.5*math.sin(t*3.1);yw=mix([-40],[-62+22*(math.sin(t*2.3)>.2)],ol)[0] if so<.05 else -40;co=passaro(poly([V(9,13,-3),V(6,8.5,1),V(2.8,5.6,1.4),V0],vo) if vo<1 else V0+V(0,.05*abs(math.sin(t*7))*(math.sin(t*2.3)>.2),0),t,1-rampa(u,pou-.05,pou+.12),yw,2.15,'#262330','#8a7a68','#f2e6c8') if u>pou-1.35 else None
    L=[fd,MONTE(),dm,put(chapeu(),(-3.3,2.0,2.35),0,.95,eul(34,20,-22)),co,papeis_ar(t,26 if u<b2 else 12,(0,8,-1),(13,16,8),3,2.6,.8)]
    if u<b2: z=sm((u-b1)/(b2-b1));L.append(poeirao((0,2,1.5),u-b1,40,3,.6,1.2,'#c8b48c',.6));return tela(join(*[a for a in L if a is not None]),mix((2.6,6.2,17.4),(.7,6.6,14.0),z),mix((.1,4.0,0),(.1,4.1,0),z),46,'quadro',LU+[luz_colar(p,1.1,t)],t=t,ext=24,cen=(0,5,0),shake=.02+.6*max(0,1-(u-b1)/.35))
    z=sm(x/(D-b2));ac=rampa(u,e('começo'),e('efeito'));et=put(etiqueta('SEM EFEITO',2.7,.5),(.35,4.15,3.65),180*(1-rampa(u,e('escrito')-.15,e('escrito')+.25)),.86,rot('x',-14));L.append((et[0],et[1]*(.9+.35*ac),et[2]))   # estava escrito desde o comeco
    if cf is not None: L.append(confetinho(cf,t,1.25))
    return tela(join(*[a for a in L if a is not None]),mix((.9,7.0,13.4),(.2,6.9,12.0),z),mix((.1,3.35,0),(.1,3.15,0),z),44,'quadro',LU+[luz_colar(p,1.1+1.5*max(0,1-abs(so)/.2),t),(.5,5.5,7.5,.5*ac,.4*ac,.25*ac,6)],t=t,ext=22,cen=(0,5,0),shake=.01)
# ---- 12. a outra frase
def s_outra(u,D,t):
    e=em_('outra-frase');b1=e('dizia')-.16;b2=e('ajudam')+.35;md=clima('quadro','achou',rampa(u,1.4,4.5));fd=put(muro(cor='#5d4a3e'),(0,0,-8));mt=(MONTE()[0]*V(1.15,.80,1.15)+V(0,0,-1.2),*MONTE()[1:]);sz=dict(thighL=(-74,0,10),thighR=(-80,0,-9),shinL=(66,0,0),shinR=(72,0,0),bob=-3.0)
    if u<b1:   # ia jogar fora; a luz bate no verso, e ele para
        ar=rampa(u,.05,.55);la=rampa(u,1.02,1.22);pa=e('segunda')-.02;tr=rampa(u,2.35,3.35);h=mix(mix(V(-1.3,5.3,1.6),V(-2.75,7.6,-.9),ar),V(-2.7,8.45,.5),la);h=mix(h,V(-.72,7.6,2.65),tr);fr=rampa(u,1.05,1.3)*(1-tr);gl=max(0,1-abs(u-pa-.22)/.34)
        sw=-34*ar*(1-la)+46*rampa(u,1.10,1.32)*math.exp(-max(0,u-1.3)*2.6)*math.cos(max(0,u-1.3)*7);f=mixe(mixe(expr('bravo'),expr('surpreso',ox=-.13,oy=.10),rampa(u,pa,pa+.18)),expr('curioso',oy=-.02,ox=-.03,iris=1.1),tr)
        q=posed(sitp(t,**sz,head=(2-8*ar*(1-tr)+6*tr,-34*rampa(u,pa,pa+.2)*(1-tr)-6*tr,0),spine=(4-12*ar+14*la-6*tr,20*ar-24*la-0*tr,0)),f,(0,3.25,.2),4,t=t,wind=.05,hand=('R',tuple(h)),sem=('sword',),**PINCA);dm,p=segura(q,1.35,sw,0,4,giro=180*(1-tr)+0*tr,k=1.+1.2*gl+.3*tr)
        L=[fd,mt,dm,brilhinho(p+V(.2,.2,.5),gl*1.2,V(1,7,15),.95,'#fff0c0',40*u),papeis_ar(t,7,(0,9,-2),(13,15,7),3,1.2,.7)];z=sm(u/b1)
        return tela(join(*[a for a in L if a is not None]),mix((2.0,8.6,17.6),(.2,8.9,12.6),z),mix((-.6,7.5,0),(-.45,8.0,.6),z),45,md,[(-5,13,8,1.7+.6*tr,1.25+.3*tr,.72,14),luz_colar(p,1.+.8*gl+.4*tr,t)],t=t,ext=24,cen=(0,6,0),shake=.01)
    if u<b2:   # pelos olhos dele: as letras miudas do verso
        x=u-b1;z=sm(x/(b2-b1));p=V(.02,0,0);R=rot('y',180+7*math.sin(t*1.1))@rot('z',2.5*math.sin(t*.9));q=posed(idle(0),'neutro',(1.2,-6.45,-1.45),0,t=t,wind=0,hand=('R',(-1.15,8.4,1.5)),maos={'R':'pinca'},pulso={'R':((0,-.6,1),(0,-.6,-1))},sem=('head','hat','cape','sword','spine','hips','armL','foreL','handL','thighL','thighR','shinL','shinR','footL','footR'));h=palma(q[3],'R',.14,.36)[0]
        bk=put(mt,(0,-10.5,-8),0,1.);lx=-3+6.5*z
        return tela(join(put(fd,(0,-8,-9)),bk,colar(h,p,0,1.45,1.0,R=R),q[:3],motes(t,34,(0,0,-3),(8,10,5),6,'#ffcf80',.03,.35,2.2)),mix((.6,.55,6.6),(.1,.25,5.6),z),mix((0,.10,0),(0,.02,0),z),44,md,[(lx,1.6,2.6,2.3,1.55,.62,5),(0,5,6,.9,.65,.4,9)],t=t,ext=12,cen=(0,0,0),shake=.006)
    x=u-b2;z=sm(x/(D-b2));ab=rampa(u,e('jornada')-.1,e('difícil')+.2)   # e a cara de quem comecou a entender
    q=posed(sitp(t,**sz,head=(9-10*ab,-5+3*ab,5*ab),spine=(9,0,0)),mixe(expr('curioso',oy=-.11,ox=-.04),expr('sereno',sorr=.55,oy=.02),ab),(0,3.25,.2),4,t=t,wind=.05,hand=(('R',(-.95,7.35-.25*ab,2.35)),('L',(.45,5.0,2.2))),maos={'R':'pinca','L':'aberta'},pulso={**PINCA['pulso'],'L':((-.5,.1,1),(0,1,.2))},sem=('sword',));dm,p=segura(q,1.15,4*math.sin(t*1.6),0,4,k=1.25)
    return tela(join(fd,mt,dm,motes(t,46,(0,9,1),(12,12,8),6,'#ffcf80',.045,.5,2.4)),mix((1.0,8.4,13.0),(-.1,8.1,10.6),z),mix((-.1,7.6,0),(-.15,7.75,0),z),44,md,[(-4,14,8,1.9,1.25,.62,14),luz_colar(p,1.5,t,5.2)],t=t,ext=22,cen=(0,8,0),shake=.008)
# ---- 13 e 14. cenas prontas, com o colar junto
AMIGOS=[('loiro','cacador',-3.0,-3.6,16,-1),('mulher','mago',3.1,-4.2,-16,1),('jovem','novato',-1.4,-8.5,4,-1),('velho','sacerdote',1.9,-9.,-4,1)]
def com_colar_nome(s,q,F):
    u,D,t=s.u,s.D,s.t;k=sm((u-D*.42)/(D*.14))*(1-sm((u-D*.90)/(D*.08)));a=rampa(u,D*.26,D*.47)*(1-sm((u-D*.90)/(D*.08)));yw=-14+5*math.sin(t*.7);W={'spine':(np.eye(3),np.zeros(3))};pu=sum(max(0,1-abs(u-em('lembranca',w)-.10)/.32) for w in('porta','teoria'));c,p=colar_pescoco(W,1.+.18*a+.35*pu,.86,5.62);o=V(0,.03*math.sin(t*2),0)+rot('y',yw)@V(0,0,.40);p=rot('y',yw)@p+o
    A_=[]
    if k>.5:   # gente do mundo inteiro chega perto
        for i,(nm,tr,x,z,yy,l) in enumerate(AMIGOS): v=rampa(u,em('lembranca','conversou')-.45+.36*i,em('lembranca','conversou')+.35+.36*i);A_.append(aventureiro(nm,tr,pm(walk(t*9+i,.8),vive_(nm,t),sm(v)),mixe(expr('sereno'),expr('feliz'),v),(x+l*7*(1-v),0,z),yy-l*50*(1-v),t,.80,k=i)[0])
    return join(q,put(c,o,yw),*A_,*[b for b in (brilhinho(p+V(.2,.2,.5),max(0,1-abs(u-D*.46)/.45,.55*pu),V(1.5,7.,10),.9,'#fff0c0',30*u),) if b is not None]),[*F,(p[0],p[1]+.2,p[2]+1.3,2.0*a+.25,1.25*a+.16,.42*a+.05,2.2+3.2*a)]
RODA=[('moca','ladino',5.6,-1.9,-46,.02),('velho','sacerdote',1.9,-3.7,-6,.20),('jovem','novato',7.3,1.6,-88,.40),('ferreiro','paladino',-4.3,-3.3,48,.60),('mulher','mago',4.6,-5.4,-22,.80)]
def com_roda(s,q,F):
    u,D,t=s.u,s.D,s.t;W=mats(sitp(t,**gesto(t,.8,-42,-28)),(-.9,0,-1.0),38);h=palma(W,'R',.16,.10)[0];c=pende(h,1.15,8*math.sin(t*2.3),5*math.sin(t*1.7),38);L=[q,colar(h,c,30,1.,1.25)]
    for i,(nm,tr,x,z,yw,at) in enumerate(RODA):   # a cada pedaco da volta, mais um na roda
        a=.25+at*(D-1.5);k=rampa(u,a,a+.55);w=rampa(u,a+.42,a+.80)
        if u<a: continue
        d=rot('y',yw)@V(0,0,-1);o=V(x,0,z)+d*5.5*(1-k);P_=pm(walk(t*9+i,.85),sitp(t+i,head=(4+3*math.sin(t*1.3+i),5*math.sin(t*.9+i*2),0)),w);n,_=aventureiro(nm,tr,P_,mixe(expr('sereno'),expr('feliz'),w),tuple(o),yw,t+i,k=i);L.append(n)
    return join(*L),[*F,luz_colar(c,.9,t,3.6)]
# ---- 15. de novo: emenda no gancho
def s_de_novo(u,D,t):
    e=em_('de-novo');tt=u-D;b1=e('escreve')-.14;b2=e('mas')-.14;W0=PAR();k=1.+.15*rampa(u,e('colar'),D)
    if u<b1:   # hipnotizador
        z=sm(u/b1);sw=30*math.sin(t*3.3);q=posed(idle(t,head=(4+3*math.sin(t*1.6),-5*math.sin(t*3.3),5*math.sin(t*1.6)),spine=(5,3*math.sin(t*1.6),0)),mixe(expr('ironico',sorr=.8),expr('curioso',sorr=.6,olho=1.08),rampa(u,e('maior')-.1,e('mentira'))),(-.1,0,0),0,t=t,wind=.15,hand=(('R',(-.75,8.0,2.05)),('L',(1.45,5.6+.15*math.sin(t*3.3),1.6))),maos={'R':'pinca','L':'aberta'},pulso={**PINCA['pulso'],'L':((.2,.7,1),(0,-.7,1))});dm,p=segura(q,1.75,sw,0,0,giro=0)
        return tela(join(W0,dm),mix((.9,7.2,14.8),(-.3,7.2,11.2),z),mix((0,6.4,0),(-.15,6.5,0),z),46,'frio',[luz_colar(p,1.,t),(5,11,10,1.05,.88,.80,13)],t=t,ext=20,cen=(0,6,0),shake=.01)
    if u<b2:   # escreve aqui embaixo
        x=u-b1;z=sm(x/(b2-b1));a=rampa(u,e('aqui')-.22,e('aqui'));bt=.28*abs(math.sin((u-e('aqui'))*8.5))*a;q=posed(idle(t,head=(7*a,6,-6),spine=(7*a,4,0)),expr('confiante',ab=.16,sorr=.9),(-.1,0,0),2,t=t,wind=.15,hand=(('L',tuple(mix((1.5,5.6,1.6),(.95,4.75-bt,2.35),a))),('R',(-1.55,7.6,1.5))),maos={'L':'um','R':'pinca'},pulso={**PINCA['pulso'],'L':(tuple(mix((0,.4,1),(-.10,-1,.30),a)),(0,0,-1))});dm,p=segura(q,1.4,9*math.sin(t*3.3),0)
        return tela(join(W0,dm),mix((.5,7.4,12.4),(.2,7.3,11.6),z),(.05,6.6,0),44,'frio',[luz_colar(p,1.,t),(4,10,10,1.15,.95,.82,12)],t=t,shake=.01)
    z=sm((u-b2)/(D-.06-b2));b=rampa(u,D-1.9,D-.06);cam_=(mix((.5,7.2,11.8),CAM0[0],z),mix((0,7.2,0),CAM0[1],z),46+6*z);kk=mix([1.],[1.15],b)[0];f=mixe(expr('sereno',sorr=.5,oy=-.05,ox=-.08),expr('curioso',olho=1.08),rampa(u,e('faz')-.2,D-.3))
    q,p=don_gancho(tt,tt,kk,f,0);im=tela(join(W0,q),*cam_,'frio',[luz_colar(p,.8*kk,tt,5.5),tuple(mix((4,10,10,1.15,.95,.82,12),(5,11,10,.62,.62,.78,13),z))],t=tt,ext=22,cen=(0,6,0),shake=.05*b,expo=1.3)
    return raios(im,cam_,p,.30*b,tt,13,.55,miolo=.35)
SC={'colar':s_colar,'presentes':s_presentes,'sombra-escolhe':s_sombra,'larga-a-chave':s_larga,'porta-trancada':s_porta,'tentativas':s_tentativas,'quadro':s_quadro,'nao-conta':s_nao_conta,'portal':s_portal,'confissao':s_confissao,'desaba':s_desaba,'outra-frase':s_outra,
 'lembranca':usa('nome',com=com_colar_nome,perto=.80),'roda':usa('fogueira',com=com_roda),'de-novo':s_de_novo}
EMO={'colar':'curioso serio','presentes':'curioso feliz medo curioso ironico','sombra-escolhe':'curioso curioso','larga-a-chave':'surpreso confiante','porta-trancada':'curioso triste ironico','tentativas':'determinado confiante confiante vazio determinado vazio','quadro':'curioso surpreso surpreso','nao-conta':'curioso serio medo',
 'portal':'determinado surpreso feliz feliz vazio triste vazio','confissao':'curioso surpreso vazio ironico','desaba':'vazio medo triste vazio','outra-frase':'curioso sereno','lembranca':'sereno sereno feliz','roda':'feliz sereno feliz','de-novo':'ironico curioso confiante curioso'}
OURO_T,CLARO=(255,206,96),(255,240,214)
def titulos(a,name,u,D,t):
    if name not in SC: return a
    im=a.astype(np.float32);e=em_(name)
    if name=='quadro':
        al=1-rampa(u,e('só',1)-.12,e('só',1)-.02);im=bate(im,'1.600',300,330,u-e('mil')+.02,OURO_T,al,e0=.9);im=bate(im,'PALAVRAS',520,172,u-e('seiscentas')+.02,CLARO,al)
        b=e('é')-.14
        if u>b: z=sm((u-b)/(D-b));k=(mix((.8,7.2,21.5),(.1,7.6,20.4),z),mix((0,7.4,0),(0,7.7,0),z),48);im=nome_no(im,k,V(-3.1,14.9,1.4),'O VÍDEO',72,rampa(u,b+.10,b+.25),CLARO);im=nome_no(im,k,V(2.7,14.9,1.4),'SÓ O COLAR',72,rampa(u,e('quatro')-.05,e('quatro')+.12))
    if name=='portal': im=bate(im,'2012',1130,300,u-e('2012')+.02,CLARO,1-rampa(u,e('sai')-.22,e('sai')-.06),e0=.9)
    if name=='confissao': im=bate(im,'7 MESES',950,196,u-e('sete')+.02,OURO_T,1.,e0=.9)
    if name=='outra-frase': im=bate(im,'BOAS LEMBRANÇAS',170,90,u-e('boas')+.02,OURO_T,1-rampa(u,e('ajudam')+.20,e('ajudam')+.33),e0=.4)
    return np.clip(im,0,255).astype(np.uint8)
DESC={'colar': 'De perto, o colar balança na direção da câmera e brilha cada vez mais. 1 ANO bate na parede, tudo treme, a luz estoura... e sai um único confete. Depois, a sombra na parede cruza os braços.',
 'presentes': 'Cinco presentes em almofadas num balcão de pedra. A chave sobe e gira, a bomba solta faísca e ele recua, e o colar no suporte vira a etiqueta: SEM EFEITO.',
 'sombra-escolhe': 'Microfones apontam para a sombra na parede, que coça o queixo. A mão dela passa pela chave, pela bomba, pega o colar, e os microfones se viram.',
 'larga-a-chave': 'O Donecker congela com a chave e a bomba nas mãos, e os olhos dele brilham. Abre para a multidão: todos largam a chave, largam a bomba e erguem o colar ao mesmo tempo.',
 'porta-trancada': 'A cara dele na grade, iluminada pelo ouro. O colar gira na fechadura e nada. Outro jogador chega assobiando, abre com a chave, entra e fecha. Ele fica do lado de fora com o colar.',
 'tentativas': 'Um corte por tentativa: o portão de pedra com encaixe redondo; o chefe gigante que olha o colar, olha para ele e o acerta, e só o braço fica de fora; o pulo do penhasco; e o braço erguido no sol, com um passarinho no colar.',
 'quadro': 'A câmera se afasta do colar e o quadro de detetive não acaba. 1.600 PALAVRAS. O Donecker enrolado no próprio fio, e um rolo de papel quase quatro vezes maior que o texto do vídeo.',
 'nao-conta': 'A sombra de braços cruzados, com os microfones mais perto. Pede segredo, faz que não com o dedo, e tranca a resposta num cofre. Abril, maio, junho, julho, e ele sem dormir.',
 'portal': 'O gigante de cristal se parte em câmera lenta e solta um colar. A passagem se abre sobre a água, ele chora de alegria e corre com o dele erguido... e ela não liga. O outro, quebrado, é que brilha.',
 'confissao': 'Um microfone só. A sombra se inclina, e PEGADINHA cai na mesa letra por letra. Ela dá de ombros. O calendário vai de abril a novembro e o cofre do nunca abre sozinho: sai um confete.',
 'desaba': 'O quadro cai em cima dele, papel por papel e depois inteiro. Só o braço sai do monte, com o colar. Um corvo pousa e olha. A etiqueta SEM EFEITO, e mais um confete.',
 'outra-frase': 'Em cima do monte de papel, ele vai jogar o colar fora, e a luz bate no verso. Pelos olhos dele, as letras miúdas. BOAS LEMBRANÇAS. O rosto dele amolece.',
 'lembranca': 'A cena `nome` com o colar no pescoço do encapuzado: é o brilho dele que traz a cor.',
 'roda': 'A cena `fogueira` com o colar na mão dele e um viajante a mais se sentando na roda a cada pedaço da volta da câmera.',
 'de-novo': 'O Donecker balança o colar como um hipnotizador e aponta para baixo. A câmera chega perto, o brilho cresce e o chão treme: emenda no gancho.'}
MOMENTO={
 'colar':dict(ano='1 ANO bate na parede e o chão treme',descobrir='o estouro, e um confete só',que='corte: ele olha o confete e depois o colar',e_1='corte: a sombra na parede',criador='a sombra cruza os braços',tempo='ele olha para trás',dark='a sombra termina de cruzar os braços'),
 'presentes':dict(tem='corte: a chave',chave='a chave sobe e gira',tem_1='corte: a bomba',bomba='solta faísca e ele recua',tem_2='corte: o colar no suporte',escrito='a etiqueta vira',sem='só o som: carimbo',efeito='ele olha para a câmera',abre='só o som: a chave tilinta',fogo='só o som: ele pisa para trás',colar='só o som: o brilho do colar',descrição='a câmera desce para a etiqueta'),
 'sombra-escolhe':dict(perguntam='a sombra leva a mão ao queixo',escolheria='corte: o balcão, e a mão vem de cima',ele_1='a mão passa pela chave',responde='passa pela bomba',colar='pega o colar e os microfones se viram',nada='a mão abre e o colar cai',criador='só o som: um tique',ou='a mão para com o colar no alto'),
 'larga-a-chave':dict(cara='ele olha de lado',segredo='os olhos brilham',você='corte: abre para a multidão',chave='todos largam a chave',bomba='todos largam a bomba',leva='todos pegam o colar',colar_1='todos erguem o colar',pronto='só o som: um tique'),
 'porta-trancada':dict(porta='corte: o colar na fechadura',trancada='gira e nada',quem='corte: o outro jogador chega assobiando',chave='a porta abre',passa='ele entra e fecha',você='corte: do lado de fora',com='ele ergue o colar',bonito='o olho treme',fica='só o som: grilos',muito='o colar chega ao alto'),
 'tentativas':dict(nada='nada acontece no portão',mostra_1='corte: o chefe',nada_1='corte: o chefe olha o colar',morre='corte: a pancada',mão='só o braço de fora',pula='corte: a beira do penhasco',vai='corte: visto de cima',não='uma nuvenzinha de poeira',zera='corte: braço erguido no sol',nada_2='o passarinho pousa',porta='só o som: o colar encosta no portão',chefe='só o som: o chefe rosna',ainda='só o som: a dúvida do chefe',alto='ele salta'),
 'quadro':dict(mil='o número 1.600 bate',seiscentas='texto PALAVRAS',só_1='corte: ele enrolado no fio',é='corte: os dois papéis',quase='o rolo começa a descer',texto='o rolo para',vídeo='ele termina de levantar a cabeça'),
 'nao-conta':dict(e='corte: mais perto',segredo='a sombra pede silêncio',não='faz que não com o dedo',nunca='corte: o cofre fecha',pronto='corte: ele acordado, com o calendário',aí='maio, e as folhas não param',ninguém='junho',dormiu='julho',perguntaram='sobem mais microfones',novo='todos os microfones no lugar'),
 'portal':dict(sai='o gigante de cristal se parte',jogo='o colar cai',abre='corte: a passagem se abre',um='corte: ele chora de alegria',era='corte: ele corre',só='ele para, e nada',não='ele olha para trás',era_1='corte: o outro colar',você='a câmera se afasta',seu='corte: ele sentado',continuava='sacode o colar',sem='encosta no ouvido',nada='olha para a câmera',**{'2012':'texto 2012'},passagem='a passagem está aberta',que_1='só o som: grilos',outro='o colar quebrado termina de chegar perto',frente='o colar quebrado já está longe',fazer='só o som: grilos'),
 'confissao':dict(finalmente='a sombra se inclina',era='corte: as letras caem',isso='corte: a cara dele',pegadinha_1='a sombra dá de ombros',aquele='corte: o calendário corre de abril a novembro',durou='o cofre abre sozinho',sete='texto 7 MESES',criador='a sombra se aproxima da mesa',confessa='a sombra termina de se inclinar',uma='ele abaixa a cabeça'),
 'desaba':dict(segredo='o primeiro papel cai no chapéu',final='o segundo, na cara',escondido='o quadro desaba',máximo='corte: o monte, com o braço de fora',corvo='o corvo pousa',tava='corte: de perto',escrito='a etiqueta vira',efeito='mais um confete',trocando='só o som: asas',começo='a luz da etiqueta começa a acender',sem_2='só o som: o brilho da etiqueta'),
 'outra-frase':dict(segunda='a luz bate no verso e ele para',ligou='traz para perto dos olhos',dizia='corte: pelos olhos dele',boas='texto BOAS LEMBRANÇAS',sobreviver='corte: o rosto dele',difícil='ele sorri',ajudam='o texto some e, logo depois, corte para o rosto dele',jornada='começa o sorriso'),
 'lembranca':dict(teoria='o brilho do colar cresce',riu='a cor volta'),
 'roda':dict(lembra='chega o segundo viajante',nada='chega mais um',efeito='a roda está cheia'),
 'de-novo':dict(escreve='corte: ele abaixa o colar',aqui='aponta para baixo',mas='corte: a câmera começa a chegar',colar='o brilho começa a crescer',coisa='o chão treme',maior='a cara muda de irônica para curiosa',mentira='a cara já é curiosa',faz='ele começa a olhar para o colar')}
CORTE=.35
def _ev_larga(d):
    e=em_('larga-a-chave');q=e('chave')+.90;b=e('bomba')+.82
    return [('3d/tique',e('pronto'),.35),('3d/tema_colar',e('cara')-.10,.42,2.6),('3d/plim',e('segredo')+.18,.75),('3d/feira',e('você')-.1,.20,3.2),('3d/moeda_cai',q,.70),('3d/moedas',q+.05,.45),('3d/batida',b,.60),('3d/tomba',b+.03,.22,.9),('3d/corrente',e('leva')+.0,.22,.8),('3d/plim',e('colar',1)+.10,.60),('3d/feira',e('colar',1)-.05,.45)]
def _ev_tentativas(d):
    e=em_('tentativas');m=e('morre')+.06;p=e('não')+.02
    return [('3d/toc',e('porta')-.02,.45),('3d/toc',e('nada')+.05,.75),('3d/toc',e('nada')+.28,.75),('3d/passo_gigante',e('mostra',1)-.05,.55),('3d/rosnado',e('chefe')+.05,.32,1.),('3d/tique',e('nada',1),.40),('3d/duvida',e('ainda')-.02,.34,.5),('whoosh',m-.20,.55),('impact',m,1.05),('3d/tomba',m+.02,.65,1.3),('3d/lata',e('mão')+.02,.28),('3d/vento',e('pula')-.1,.42,2.3),('3d/queda',e('vai')+.05,.40,1.),
        ('3d/confete_murcho',p-.02,.30,.10),('3d/batida',p,.34),('3d/luz_desce',e('zera')-.1,.42,2.3),('3d/petalas_',e('nada',2)-.75,.36,.7),('3d/plim',e('nada',2)+.02,.45),('3d/duvida',e('nada',2)+.22,.38)]
def _ev_nao_conta(d):
    e=em_('nao-conta');fe=e('nunca')+.04;b=e('pronto')-.14
    return [('3d/feira',0,.20,2.2),('3d/sopro',e('segredo')-.05,.42)]+[('3d/toc',e('não')+.02+.233*i,.50) for i in range(4)]+[('3d/porta',fe-.30,.25,.3),('3d/cofre',fe-.01,1.05),('3d/catraca',fe+.34,.30,.8),('3d/grilos',b,.30)]+[('3d/pagina',b+x,.85) for x in(.58,1.18,1.78)]
def _ev_portal(d):
    e=em_('portal');h=e('sai')-.03
    return [('impact',e('2012')-.03,.60),('3d/colosso_geme',.02,.35,1.3),('3d/corte_luz',h-.12,.85),('3d/vidro',h,1.),('impact',h,.75),('3d/plim',h+.45,.70),('3d/luz_desce',e('abre')-.15,.60),('riser',e('abre')-.45,.30,1.2),('3d/fanfarra',e('um')-.16,.85,e('só')-e('um')+.06),('3d/corrida',e('era')-.1,.34,.9),
        ('3d/confete_murcho',e('só')+.02,.55),('3d/grilos',e('que',1)-.02,.28,.7),('3d/plim',e('outro')-.05,.95),('3d/luz_desce',e('outro')-.05,.32,3.),('3d/plim',e('frente'),.35),('3d/lata_treme',e('continuava')-.08,.34,.6),('3d/toc',e('sem')+.30,.32),('3d/grilos',e('fazer')-.05,.34),('3d/duvida',e('nada')+.05,.30)]
def _ev_confissao(d):
    e=em_('confissao');t0=e('era')+.02;b3=e('aquele')-.13;op=e('durou')-.02;L=e('durou')-.02-e('aquele')-.12
    return [('3d/tique',.35+.95*i,.22) for i in range(5)]+[('3d/sopro',e('finalmente'),.25)]+[('3d/batida',t0+.105*i,.50+.02*i) for i in range(9)]+[('3d/toc',t0+.105*i,.55) for i in range(9)]+[('impact',t0+.84,.55),('3d/duvida',e('pegadinha',1)+.02,.36),('3d/toc',b3-.17,.95)]+[('3d/pagina',e('aquele')+.10+L*(i+.15)/7,.60) for i in range(7)]+[('3d/catraca',op-.52,.35,.5),('3d/porta',op,.55,1.),('impact',e('sete')-.02,.55),('3d/confete_murcho',op+.34,.62)]
def _ev_desaba(d):
    e=em_('desaba');a3=e('escondido')
    return [('3d/pagina',e('segredo')+.0,.9),('3d/pagina',e('final')+.0,.9),('3d/papelada',a3-.45,1.05),('impact',e('máximo')-.24,.70),('3d/tomba',e('máximo')-.22,.40,1.2),('3d/petalas_',e('trocando')-.15,.45),('3d/corvo',e('corvo')+.02,.62),('3d/pagina',e('escrito')-.12,.75),('3d/plim',e('sem',2),.30),('3d/confete_murcho',e('efeito')+.12,.95)]
EV={
 'colar':lambda d:[('whoosh',0,.60),('3d/carrega',0,.72,2.42),('impact',em('colar','ano')+.02,1.1),('3d/ruir',em('colar','ano')+.02,.62,1.15),('3d/explode',2.38,.75,.30),('3d/confete_murcho',2.62,1.),('3d/tique',3.62,.35),('3d/arrasta',em('colar','criador')-.05,.28,.7),('3d/fumaca_',em('colar','criador')-.1,.30,1.2),('3d/tema_colar',em('colar','dark')-.05,.34,2.2)],
 'presentes':lambda d:[('3d/tema_colar',.05,.50,2.6),('3d/plim',em('presentes','chave')+.05,.80),('3d/chave',em('presentes','abre')-.05,.45),('3d/sobe',em('presentes','bomba')-.05,.55,1.1),('3d/pe_descalco',em('presentes','fogo')-.10,.40),('3d/plim',em('presentes','colar')-.05,.55),('3d/pagina',em('presentes','escrito')-.10,.80),('3d/carimbo',em('presentes','sem')-.04,.85),('3d/duvida',em('presentes','efeito')+.18,.30)],
 'sombra-escolhe':lambda d:[('3d/feira',0,.22,2.5),('3d/tique',em('sombra-escolhe','criador'),.30),('whoosh',em('sombra-escolhe','escolheria')-.05,.25),('whoosh',em('sombra-escolhe','responde')-.10,.22),('3d/corrente',em('sombra-escolhe','colar')-.03,.34,.7),('3d/plim',em('sombra-escolhe','colar')+.08,.90),('3d/arrasta',em('sombra-escolhe','colar')+.10,.30,.4),('3d/moeda_cai',em('sombra-escolhe','nada')+.20,.60)],
 'larga-a-chave':_ev_larga,
 'porta-trancada':lambda d:[('3d/luz_desce',0,.26,1.2),('3d/chave',em('porta-trancada','porta')+.05,.40),('3d/toc',em('porta-trancada','trancada')+.10,.85),('3d/toc',em('porta-trancada','trancada')+.50,.85),('3d/assobio',em('porta-trancada','quem')-.14,.42,1.1),('3d/chave',em('porta-trancada','chave')-.20,.75),('3d/porta',em('porta-trancada','chave')-.05,.55,.8),('3d/cofre',em('porta-trancada','você')-.24,.85,.9),('impact',em('porta-trancada','você')-.24,.55),('3d/grilos',em('porta-trancada','fica')-.1,.20,1.6),('3d/plim',em('porta-trancada','com')+.12,.70),('3d/duvida',em('porta-trancada','bonito')+.42,.32)],
 'tentativas':_ev_tentativas,
 'quadro':lambda d:[('3d/tema_colar',.0,.58),('3d/petalas_',.5,.30),('impact',em('quadro','mil')-.03,.80),('3d/toc',em('quadro','seiscentas')-.02,.50),('3d/pagina',em('quadro','só',1)+.05,.45),('3d/petalas_',em('quadro','quase')-.02,.45),('3d/batida',em('quadro','texto')-.05,.50)],
 'nao-conta':_ev_nao_conta,'portal':_ev_portal,'confissao':_ev_confissao,'desaba':_ev_desaba,
 'outra-frase':lambda d:[('whoosh',.10,.35),('3d/corrente',1.02,.20,.5),('3d/plim',em('outra-frase','segunda'),.75),('3d/cura',em('outra-frase','ligou')-.05,.24),('3d/plim',em('outra-frase','boas')-.02,.40)],
 'lembranca':lambda d:[('3d/vento',0,.22,4.),('3d/plim',d*.40,.45),('3d/cura',d*.44,.40),('3d/apaga',d*.90,.24)],
 'roda':lambda d:[('3d/pe_descalco',.25+at*(d-1.5)+.17*j,.26) for *_,at in RODA for j in range(3)]+[('3d/plim',em('roda','em')-.05,.40)],
 'de-novo':lambda d:[('3d/tique',.10+.952*i,.30) for i in range(5)]+[('3d/tema_colar',.05,.34,4.),('3d/toc',em('de-novo','aqui')-.02,.50),('3d/toc',em('de-novo','aqui')+.35,.50),('3d/plim',em('de-novo','colar')-.02,.55),('3d/carrega',d-1.55,.30),('3d/ruir',d-1.3,.26,1.3)]}
def curvas(S,tot):
    """a trilha se cala no confete, no "so que nao" e na confissao; da outra frase ate a roda, so o piano"""
    a=lambda c,*k:S[c][0]+em(c,*k);f=lambda c:S[c][0];z=lambda c:sum(S[c])
    tr=[(0,.40),(2.34,.62),(2.42,.0),(3.05,.0),(4.1,.16),(z('colar'),.18),(a('presentes','chave'),.22),(z('presentes'),.20),(z('sombra-escolhe'),.20),(a('larga-a-chave','segredo')-.1,.14),(a('larga-a-chave','você'),.34),(a('larga-a-chave','colar',1),.50),(f('porta-trancada')+.2,.22),(a('porta-trancada','fica'),.08),(f('tentativas'),.20),(a('tentativas','chefe'),.36),(a('tentativas','morre'),.52),(a('tentativas','morre')+.2,.14),(a('tentativas','vai'),.34),(a('tentativas','não')-.05,.34),(a('tentativas','não')+.05,.02),(a('tentativas','zera'),.40),(a('tentativas','nada',2)-.05,.52),(a('tentativas','nada',2)+.05,.04)]
    tr+=[(f('quadro')+.2,.16),(a('quadro','mil'),.34),(z('quadro'),.24),(a('nao-conta','nunca'),.34),(a('nao-conta','pronto'),.10),(z('nao-conta'),.10),(f('portal')+.3,.46),(a('portal','sai'),.72),(a('portal','jogo'),.40),(a('portal','passagem'),.78),(a('portal','um'),.70),(a('portal','só')-.16,.70),(a('portal','só')-.04,.0),(a('portal','outro'),.10),(a('portal','frente'),.24),(a('portal','seu'),.08),(z('portal'),.04),(f('confissao')+.15,.0),(a('confissao','isso'),.0),(a('confissao','aquele'),.24),(a('confissao','sete'),.34),(f('desaba'),.18),(a('desaba','escondido'),.46),(a('desaba','máximo'),.14),(z('desaba'),.10),(f('outra-frase')+1.,.0),(z('roda')-.5,.0)]
    tr+=[(f('de-novo')+.4,.18),(a('de-novo','mas'),.22),(a('de-novo','colar'),.28),(tot-.04,.40)]
    fo=[(0,0),(f('lembranca')+S['lembranca'][1]*.46,0),(f('lembranca')+S['lembranca'][1]*.54,.55),(z('lembranca')-.6,.55),(z('lembranca')-.2,.10),(f('roda')+.2,.85),(z('roda')-.15,.80),(z('roda'),0),(tot,0)]
    p0=a('outra-frase','segunda')+.25   # o piano (14,6s) entra baixinho com a segunda frase e recomeca na roda da fogueira
    return sorted(tr,key=lambda p:p[0]),fo,[(p0,p0+14.6,[(0,.34),(z('outra-frase')-p0-1.,.34),(z('outra-frase')-p0+1.,.62)]),(f('roda')-.30,z('roda')-.05,.44)],.03
