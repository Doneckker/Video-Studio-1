"""Antes de Dark Souls, tinha um porco (productions/fromsoftware-porco)"""
import pecas
from japao import *
from moderno import *
from moderno import _jogo_leve
from povo import cavaleiro
J_=lambda *a:join(*[q for q in a if q is not None])
def no_tronco(pose,P,o=(0,0,0),yaw=0,s=1.):
    """ponto do mundo -> ponto que hand=('R',...) espera, para quem esta em o, virado para yaw, no tamanho s"""
    R,b=mats(pose,(0,0,0),yaw)['spine'];return tuple(R.T@((V(*P)-V(*o))/s-b))
def dk(pose,face=None,move=(0,0,0),yaw=0,t=0,grav=None,**k):
    """o Donecker, com gravata quando grav e uma cor. Devolve malha e juntas"""
    q=posed(pose,face,move,yaw,t=t,**k);return J_(q[:3],gravata(q,t,cor=grav) if grav else None),q[3]
def nb(I_,j,p):
    """ponto preso na junta j do bicho -> mundo"""
    R,b=I_['W'][j];return I_['g'](R@V(*p)+b)
# ---- 1. o gancho. O primeiro quadro volta no fim do video (quem-matou)
HIT=1.40
CAMG=(V(.3,3.7,27.5),V(0,4.0,0),52)
CAV=V(0,0,-15.5)
ENC=lambda t,k=1.:dict(idle(0),bob=-3.15+.04*k*math.sin(t*37),spine=(24,0,0),head=(-16+3*k*math.sin(t*31),0,0),thighL=(-104,0,16),thighR=(-104,0,-16),shinL=(118,0,0),shinR=(118,0,0),footL=(-12,0,0),footR=(-12,0,0))
def encolhido(t,face='dor',move=(-2.3,0,-.4),yaw=6,k=1.):
    q,W=dk(ENC(t,k),face,move,yaw,t,sem=('sword',),fala=False,wind=.1,hand=(('R',(-1.62,8.95,.55)),('L',(1.62,8.95,.55))),maos='aberta',pulso={'R':((.35,1,.1),(.8,0,.3)),'L':((-.35,1,.1),(-.8,0,.3))});return q,W
def golpe_cav(u,t):
    """o cavaleiro descendo a espada. u: segundos do video; em HIT ela bate no chao"""
    k=min(1,max(0,u/HIT));f=k**2.1;a=math.radians(100+30*f);x_=.13-.44*(1-f)**1.4;po=dict(stance(1.),spine=(-12+46*f,-6+10*f,0),head=(4-22*f,4,0),bob=-.5-.55*f);h=mix((-.45,7.8,1.9),(.15,5.2,2.9),f)
    return cavaleiro(po,'bravo',CAV,0,t,2.6,hand=(('R',tuple(h)),('L',tuple(h+V(.55,-.75,.0)))),maos='punho',espada=('R',(x_,math.cos(a),math.sin(a)),90),vento=.9-.5*f,olhos=2.2,comp=.76)
def letreiro_ds():
    L=letras('DARK SOULS',1.34,.7,'#e4d8c2',5,3,.16,'#6a5a4c');return L
_LDS=unico(letreiro_ds)
@unico
def chao_ds():
    """patio de pedra escuro, com ruinas no fundo: dentro de um jogo"""
    g=static(ground('#4e4650',80,38,5,.12,16));m=M();r=don.rng
    for i in range(-4,5):
        for j in range(8): box(m,(i*3.1+r.uniform(-.1,.1),-.12,9-j*3.1),(2.95,.34,2.95),'x',srgb('#6d6470')*r.uniform(.72,1.05),rot('y',r.uniform(-1.5,1.5)))
    for s in(-1,1): [pillar(m,(s*(9+1.3*j),0,-10-9*j),h,1.7,'#5c5464',s*2) for j,h in enumerate((17,24,13))]
    [rock(m,(x_,0,z),s_,'#4a4452') for x_,z,s_ in((-7.4,2,1.2),(7.2,-1,1.4),(-6.4,-6,1.7),(6.6,6,.8))];return join(g,static(m))
G['golpe_']=dict(sun=(.30,.80,.52),sunc=(.80,.78,1.0,.80),amb=((.055,.05,.07),(.16,.16,.24)),fog=((.16,.12,.17),.011,(.035,.03,.055),.9),expo=1.28,bloom=.42)
LUZ1=lambda t:[(-5,7,9,2.3,1.35,.55,13),(6,10,-8,1.2,.55,.25,12)]
PR=V(1.9,0,4.6)   # o pratinho
def s_porco(u,D,t):
    e=em_('porco');co=e('comida');c2=e('pelo')-.12;x=u-HIT;base=chao_ds()
    if u<c2:
        aj=rampa(u,2.45,3.25);L=[base,racham(_LDS(),x,(0,0,3.0),0,(1.0,0),.9) if x>0 else join(*[put(q,(0,0,3.0)) for q,_ in _LDS()])]
        if u<2.45: q,I_=golpe_cav(u,t);L.append(q)
        else:   # larga a espada, chega perto e se abaixa: a mao esquerda poe o prato, a direita serve
            q0,I0=golpe_cav(HIT,t);aba=dict(idle(t),bob=-2.65,spine=(33,0,0),head=(-4,0,0),thighL=(-96,0,8),shinL=(100,0,0),thighR=(-20,0,-8),shinR=(108,0,0),footR=(30,0,0));po=pm(dict(stance(1.),spine=(34,4,0),head=(-18,4,0),bob=-1.05),aba,aj);o=CAV+V(0,0,7.0*aj)
            pp=rampa(u,3.0,3.55);pt=mix(PR+V(3.8,9.5,-3),PR+V(0,.0,0),pp);so=rampa(u,3.6,3.95);sv=rampa(u,co-.30,co-.02);md=pt+V(1.3,1.3+2.6*so,-1.4);me=mix(CAV+V(.4,13,7.5),PR+V(-.2,7.4,-1.2),sv)
            q,I_=cavaleiro(po,mixe(expr('bravo'),expr('sereno'),aj),o,0,t,2.6,hand=(('L',no_tronco(po,md,o,0,2.6)),('R',no_tronco(po,me,o,0,2.6))),maos={'L':'pinca','R':'punho'},vento=.25,olhos=2.0);L.append(q)
            p0=I0['mao']['R'];d0=I0['ponta']-p0;ca=rampa(u,2.45,2.95);es=put(espadao('#59617a','#8c96b2'),mix(p0,V(-6.5,.5,-6),ca),0,.80*2.6,align(V(0,1,0),mix(d0/np.linalg.norm(d0),V(.05,-.02,1.),ca))@rot('y',90));L.append(es)
            if pp>.02: L.append(put(prato(cheio=.95*rampa(u,co,co+1.0)+.02),pt))
            L.append(racao(I_['mao']['R']+V(0,-1.0,0),PR+V(0,.5,0),t,rampa(u,co-.05,co+.05)*(1-rampa(u,c2-.35,c2-.1))))
        if x>-.02: L+=[poeirao((1.6,.1,2),x,90,3,.55,2.0,'#9a8f98',.38),burst((1.6,.2,4),x,40,'#ffcf90',5,12,.16,.6)]
        pi=rampa(u,2.02,3.15) if u<3.15 else 1.;pp_=V(9.6-5.4*pi,0,4.9);anda=1-rampa(u,3.0,3.2)
        if u>1.95:
            if u<co+.18: ps=pmb(b_pe(t,cab=(-6+22*rampa(u,3.3,3.6),0,0)),b_corre(u*2.1,.62,t),anda);fc='neutro'
            else: ps,fc=come(t,baixo=.86)
            L.append(bicho('porco',ps,fc,tuple(pp_),-90+4*(1-anda),t,.92)[0])
        L.append(encolhido(t,'dor')[0]);sh=.55*math.exp(-x*5.5) if x>0 else 0;z=rampa(u,1.9,3.2);eye=mix(CAMG[0],(1.2,5.0,25.0),z);at=mix(CAMG[1],(.7,4.6,0),z)
        return tela(J_(*L),eye,at,mix(52,46,z),'golpe_',LUZ1(t),t=t,ext=30,cen=(0,7,-3),shake=sh,v=.42)
    # perto: o dedo de ferro na cabeca do porquinho, e o Donecker abre um olho
    w=u-c2;z=sm(w/(D-c2));ps,fc=come(t,baixo=.35+.0*w);ps['cab']=(ps['cab'][0]+5*math.sin(w*4.4),0,5*math.sin(w*4.4));pg,I_=bicho('porco',ps,'carinho' if w>.7 else fc,(2.0,0,3.2),-24,t,1.12);topo=I_['topo'] if 'topo' in I_ else V(1.5,3.9,5.5)
    aba=dict(idle(t),bob=-2.65,spine=(46,0,0),head=(-6,0,0),thighL=(-96,0,8),shinL=(100,0,0),thighR=(-20,0,-8),shinR=(108,0,0),footR=(30,0,0));o=CAV+V(-1.0,0,11.2);vai=.55*math.sin(w*4.4);al=V(*topo)+V(vai,.02+1.2*(1-rampa(w,.0,.25)),-.1)
    kw=dict(maos={'L':'apontar','R':'solta'},pulso={'L':((-.35,-1,.35),(0,-.3,-1))},vento=.2,olhos=2.0);h=al+V(.9,2.4,-.9)
    for _ in range(3): q,K_=cavaleiro(aba,'feliz',o,0,t,2.6,hand=('L',no_tronco(aba,h,o,0,2.6)),**kw);h=h+(al-K_['dedo']['L'])
    ol=rampa(w,.62,.80);fa=dict(expr('dor'));fa.update(palL=1-.92*ol,palR=1.,ox=.10*ol,oy=.02);fa=mixe(fa,dict(expr('curioso'),palL=.06,palR=1.,ox=.12),ol*.6);fa['palL']=1-.92*ol;fa['palR']=1.
    d,_=encolhido(t,fa,(-2.1,0,3.2),14,1-.7*ol)
    return tela(J_(base,d,pg,q,put(prato(cheio=.8),(1.35,0,5.9))),mix((.4,4.9,22.5),(.3,5.0,20.3),z),(.05,3.3,3.2),40,'golpe_',[(-4,8,13,1.7,1.15,.7,13),(6,7,10,.9,.65,.5,10)],t=t,ext=26,cen=(0,4,0))
# ---- 2. zero dragao
@unico
def sala90():
    """escritorio dos anos 80: carpete, parede bege, persiana e arquivos de aco. Fundo em z=-34"""
    m=M();box(m,(0,-.2,-8),(60,.4,64),'x',srgb('#5d665f'));[box(m,(x_,.02,-8),(.10,.04,64),'x',srgb('#525a54')) for x_ in np.arange(-28,29,3.5)];box(m,(0,11,-35),(60,24,1),'x',srgb('#b9ab8c'));[box(m,(s*17,11,-8),(1,24,64),'x',srgb('#ad9f82')) for s in(-1,1)]
    for x_ in(-10,0,10): box(m,(x_,13.4,-34.3),(8.2,8.4,.3),'x',srgb('#e2dccb'));[box(m,(x_,9.6+.62*i,-34.0),(7.6,.42,.16),'x',srgb('#8fa2ad'),rot('x',28)) for i in range(13)]
    for s in(-1,1):
        for j in range(5): z=-30+8*j;box(m,(s*15,4.2,z),(2.6,8.4,3.4),'x',srgb('#7d857f'));[box(m,(s*13.66,1.4+2.0*k,z),(.1,1.8,3.1),'x',srgb('#949c95')) for k in range(4)];[box(m,(s*13.55,1.8+2.0*k,z),(.14,.2,.9),'x',srgb('#4a4f4a')) for k in range(4)]
    return static(m)
MY=4.3
@unico
def mesa_pc(w=9.4,d=4.8):
    """mesa comprida de escritorio, tampo em y=4.3, vazada na frente"""
    m=M();t_=srgb('#a0815c');box(m,(0,MY-.14,0),(w,.28,d),'x',t_);box(m,(0,MY-.36,0),(w-.3,.2,d-.3),'x',t_*.55);[box(m,(s*(w/2-.2),2.0,0),(.22,4.0,d-.3),'x',srgb('#6f7470')) for s in(-1,1)];return static(m)
LUZ2=[(3,15,10,1.05,1.0,.85,20)]
G['escr80']=dict(sun=(.35,.85,.45),sunc=(.42,.44,.50,.55),amb=((.10,.095,.085),(.20,.21,.22)),fog=((.23,.23,.21),.006,(.12,.12,.12),.9),expo=1.20,bloom=.45)
NOMEF='FROMSOFTWARE'
CINZ='#46536b'
def s_zero_dragao(u,D,t):
    e=em_('zero-dragao');a1=e('e')-.10;a2=e('só')-.14;a3=e('empresa')-.16;a4=e('zero')-.10;a5=e('zero',1)-.10
    if u<a1:   # o nome, digitado
        n=int(max(0,min(12,(u-e('fromsoftware')+.95)/.095)));cur='_' if (t*3)%1<.6 else ' ';z=sm(u/a1);li=('','> '+NOMEF[:n]+(cur if n<12 or 1 else ''),'','1986' if u>1.55 else '')
        ps,fc=come(t);p=bicho('porco',ps,fc,(2.9,MY,1.0),-38,t,.66)[0];fi=slab((2.20,MY+1.60,2.20),(.9,.02,.5),'#efe9d8',0,eul(10+6*math.sin(t*8.5),30,0))
        return tela(J_(sala90(),mesa_pc(),put(computador(min(1,u/.30+.35),tuple(l.ljust(15) for l in li),t),(-.35,MY,0)),p,fi),mix((1.6,7.3,13.0),(.5,6.8,10.4),z),mix((.5,5.9,0),(.3,5.9,0),z),44,'escr80',[*LUZ2,luz_tela((-.3,6.6,3.0),.8,t)],t=t,ext=20)
    if u<a2:   # oito anos: um computador para cada ano, e todos zeram
        z=sm((u-a1)/(a2-a1));f=e('nenhum')-.06;L=[sala90()];F=[*LUZ2]
        for j in range(4):
            L.append(put(mesa_pc(),(0,0,2-7.4*j)))
            for s in(0,1):
                i=2*j+s;on=(u-(e('primeiros')-.12+.185*i))/.16;vira_=u-f-.045*i;tx=('1986','1987','1988','1989','1990','1991','1992','1993')[i] if vira_<0 else 'JOGOS: 0';c='#5dff8a' if vira_<0 else '#ffb84a'
                L.append(put(computador(min(1,max(0,on)),(tx,),t+i,cor=c,e=1.9),(-2.35+4.7*s,MY,1.4-7.4*j),0))
        p=bicho('porco',b_corre(u*1.7,.6,t),'neutro',(6.4-5.2*(u-a1)*.55,0,7.4),-90,t,.8)[0];L.append(p)
        return tela(J_(*L),mix((0,10.6,17.5),(0,15.2,15.0),z),mix((0,6.6,0),(0,4.6,-7.5),z),50,'escr80',[*LUZ2,luz_tela((0,7.2,5),.9*rampa(u,a1,a1+1.4),t,8)],t=t,ext=34,cen=(0,4,-8))
    num=lambda:tuple(' '.join(f'{int(x):04d}' for x in np.random.default_rng(int(t*5)*0+k+int(t*6)).integers(0,9999,3)) for k in range(5));mz=(0,MY,.6)
    if u<a3:   # atras do monitor
        w=u-a2;k=rampa(w,.0,.35);po=dict(idle(t),bob=-.4,spine=(10,-14*k,7*k),head=(10,-26*k+44*rampa(w,.45,.75),0),armL=(-40,0,14));q,W=dk(po,mixe(expr('curioso'),expr('serio',oy=-.06),rampa(w,.5,.8)),(3.9-1.0*k,0,-2.5),0,t,CINZ,sem=('sword',),fala=False  ,hand=(('R',no_tronco(po,(1.35,MY+1.9,-1.3),(2.9,0,-2.5))),),maos={'L':'solta','R':'aberta'},pulso={'R':((-1,.2,0),(0,0,1))})
        return tela(J_(sala90(),mesa_pc(),put(computador(1.,num(),t),mz),q),mix((2.2,8.0,15.5),(2.0,8.1,14.2),sm(w/.9)),(1.3,6.7,-.6),46,'escr80',[*LUZ2,luz_tela((.2,6.8,3.6),.6,t)],t=t,ext=20)
    if u<a4:   # embaixo da mesa: so o porquinho, comendo um disquete
        w=u-a3;k=rampa(w,.05,.32);po=dict(idle(t),bob=-3.7,spine=(50,0,6),head=(-34,0,12-8*k),thighL=(-100,0,14),thighR=(-100,0,-14),shinL=(116,0,0),shinR=(116,0,0));q,_=dk(po,mixe(expr('curioso'),expr('ironico'),rampa(w,.45,.65)),(-1.3,2.2*(1-k),-5.6),14,t,CINZ,sem=('sword',),fala=False);ps,fc=come(t);p,I_=bicho('porco',ps,fc,(1.35,0,.6),-22,t,.86)
        di=put(disquete(),nb(I_,'cab',(0,2.05,2.95)),0,.62,eul(-70+6*math.sin(t*8.5),-20,0))
        return tela(J_(sala90(),mesa_pc(),q,p,di),(-.2,2.5,9.6),(0,2.75,-1),40,'escr80',[(0,3.0,7,1.3,1.1,.85,10),*LUZ2],t=t,ext=16)
    if u<a5:   # por dentro da gaveta
        w=u-a4;k=rampa(w,.0,.22);m=M();c=srgb('#8a6b48');[box(m,(s*1.22,1.0,-1.2),(.2,2.4,6.6),'x',c*.8) for s in(-1,1)];box(m,(0,1.0,-4.4),(2.6,2.4,.2),'x',c*.7);box(m,(0,-.1,-1.2),(2.4,.2,6.6),'x',c*.55);box(m,(0,1.0,2.2),(3.8,2.4,.2),'x',c)
        gv=static(m);tp=slab((0,2.45,-1.2-7.4*k),(6,.2,7.2),'#5a4530');cl=J_(put(OBJ['carimbo']()[0],(.55,.35,-2.6),0,.7,rot('z',78)),slab((-.45,.12,-2.6),(.9,.14,1.5),'#e6e0d0',0,rot('y',12)));po=dict(idle(t),spine=(44,0,0),head=(6,0,8*math.sin(w*5)),bob=-.3);q,_=dk(po,mixe(expr('curioso',oy=-.10,ox=0),expr('ironico',ox=0,oy=-.02),rampa(w,.40,.58)),(0,.6,-7.4),0,t,CINZ,sem=('sword',),fala=False,hand=(('R',no_tronco(po,(-1.5,2.5,-4.2),(0,.6,-7.4))),('L',no_tronco(po,(1.5,2.5,-4.2),(0,.6,-7.4)))),maos='punho')
        return tela(J_(gv,tp,cl,q,put(sala90(),(0,-4,0))),(.0,2.2,2.2),(0,4.3,-4.4),60,'escr80',[(0,3.4,.5,1.5,1.3,1.0,8),(4,12,2,1.0,.95,.8,16)],t=t,ext=16)
    w=u-a5;z=sm(w/(D-a5));k=rampa(w,.05,.35);po=dict(idle(t),bob=-2.95,spine=(16,0,0),head=(4,-8+26*rampa(w,.75,1.0),0),thighL=(-96,0,12),thighR=(-96,0,-12),shinL=(108,0,0),shinR=(108,0,0));fr=.10*math.sin(w*9)   # esquenta as maos no computador
    q,_=dk(po,mixe(expr('sereno'),expr('ironico'),rampa(w,.75,1.0)),(-2.9,0,2.6),66,t,CINZ,sem=('sword',),fala=False,hand=(('R',(-.62+fr,5.5,2.6)),('L',(.62+fr,5.5,2.6))),maos='aberta',pulso={'R':((0,1,.25),(0,0,1)),'L':((0,1,.25),(0,0,1))});pc=put(computador(1.,('FOGUEIRA:','0'),t,tecla=False,cor='#ffb84a',e=1.9),(2.2,1.5,3.0),-44,1.12)
    m=M();[box(m,(2.2,.75,3.0),(3.9,1.5,3.7),'x',srgb('#84603c'),rot('y',-44))];ps=b_dorme(t);p,_=bicho('porco',ps,'dormindo',(-1.2,0,6.6),-40,t,.72)
    return tela(J_(sala90(),pc,static(m),q,p),mix((-.6,6.4,17.5),(-.6,5.9,15.6),z),(-.2,4.4,2.6),42,'escr80',[luz_tela((-.6,4.6,4.2),1.25*(1+.12*math.sin(t*9)),t,6,(2.0,1.05,.32)),(3,15,10,.45,.45,.4,20)],t=t,ext=18)
# ---- 3. a fazenda
@unico
def fardo():
    m=M();c=srgb('#c9a04c');box(m,(0,1.5,0),(5.0,3.0,3.4),'x',c);r=don.rng
    for i in range(110): p=V(r.uniform(-2.5,2.5),r.uniform(.1,3.0),1.72*(1 if i%2 else -1)) if i%3 else V(r.uniform(-2.5,2.5),3.02,r.uniform(-1.7,1.7));box(m,p,(r.uniform(.5,1.1),.06,.06),'x',c*r.uniform(.75,1.3),eul(*r.uniform(-30,30,3)))
    [box(m,(x_,1.5,0),(.12,3.08,3.48),'x',srgb('#7a4a2a')) for x_ in(-1.3,1.3)];return static(m)
CEL=-9.   # a parede do celeiro
@unico
def fazenda():
    """fazenda ao amanhecer: celeiro vermelho a esquerda (parede lisa em z=-9, x de -14 a 6), cerca, morros"""
    g=static(ground('#86803f',150,50,12,.22,16));m=M();v=srgb('#94382c');b=srgb('#d8cbb4');r=don.rng
    for i in range(18): box(m,(-13.4+1.12*i,9.6,CEL-.3),(1.08,19.2,.5),'x',v*r.uniform(.86,1.1))
    box(m,(-3.9,9.4,CEL-7.4),(20,18.8,13.6),'x',v*.7);[m.quad(V(-14.6,19.0,CEL+s*0-7.4+s*8.2),V(6.8,19.0,CEL-7.4+s*8.2),V(6.8,26.,CEL-7.4),V(-14.6,26.,CEL-7.4),srgb('#5a4a4a')*(1. if s>0 else .7),'x') for s in(-1,1)];m.tri(V(6.1,19.0,CEL),V(6.1,19.0,CEL-14.8),V(6.1,25.8,CEL-7.4),v*.8,'x')
    box(m,(-3.9,19.1,CEL-.1),(20.6,.5,.9),'x',b)
    for i in range(13):
        x_=9+3.4*i;box(m,(x_,1.6,-12),(.4,3.4,.4),'x',srgb('#8a6b48'))
    [box(m,(29,y,-12),(42,.35,.25),'x',srgb('#9a7a54')) for y in(1.3,2.6)];[arvore(m,(x_,0,z),s_,g_,k) for k,(x_,z,s_,g_) in enumerate(((16,-26,1.9,'#6f7f38'),(30,-34,2.2,'#7a8238'),(-26,-30,2.0,'#6f7f38')))]
    for k,(x_,z,w,h) in enumerate(((-40,-90,46,20),(26,-104,60,26),(70,-80,40,16))): lathe(m,[(-2,w),(h*.6,w*.62),(h,w*.12)],'x',srgb('#6a6a4a'),(x_,0,z),seg=9)
    return join(g,static(m))
SOLF=moon((58,17,-150),13,3.4)
def sol_f(): return SOLF[0],SOLF[1]*V(1.,.62,.30),SOLF[2]
ZP=[4.6-3.5*i for i in range(5)];XP=1.5
@unico
def tubo_f():
    """o cano da racao, com um bico em cima de cada prato"""
    m=M();c=srgb('#9aa3a8');lathe(m,[(-14,.42),(9,.42)],'x',c,(XP,7.2,0),rot('x',90),seg=10)
    for z in ZP: lathe(m,[(0,.55),(1.1,.36)],'x',c*.85,(XP,5.9,z),seg=9,cap=(0,0));box(m,(XP,7.2,z),(1.05,1.05,.7),'x',c*1.12)
    for z in(13.,-11.4): [box(m,(XP+s*1.5,3.6,z),(.34,7.6,.34),'x',srgb('#7a5a3c'),rot('z',s*7)) for s in(-1,1)]
    return static(m)
PORC_COR=(None,('#c98a7a',.35),('#d8b0a0',.35),('#a87068',.40),('#e0a89a',.35))
def porcada(t,T_,solo=None):
    """cinco porquinhos, cada um com o seu prato. T_(i): segundos desde que a racao comecou a cair no prato i"""
    L=[tubo_f()]
    for i,z in enumerate(ZP):
        x=T_(i);L.append(put(prato(('#5f86a8','#a8584a','#5a8a5c','#b08a3a','#7a6a9a')[i],cheio=.02+.95*rampa(x,.0,.55)),(XP,0,z)));L.append(racao((XP,5.9,z),(XP,.5,z),t+i,1. if 0<x<.62 else 0,seed=i))
        if x<.55: ps=b_pe(t+i*.7,cab=(-16-6*math.sin(t*5+i),0,5*math.sin(t*3+i)));fc='atento' if x<0 else 'feliz'
        else: ps,fc=come(t+i*.13,baixo=.9*rampa(x,.55,.75))
        q=bicho('porco',ps,fc,(XP+2.75,0,z),-90,t+i,.96-.05*(i%2),k=i)[0];L.append(tint(q,*PORC_COR[i]) if PORC_COR[i] else q)
    return J_(*L)
def s_fazenda(u,D,t):
    e=em_('fazenda');b=e('ele')-.10;c=e('imagina')-.10;d=e('garantindo')-.10;ent=e('fazenda')+.02;base=J_(fazenda(),sol_f());SF=[(8,9,14,1.3,.85,.45,20)]
    if u<b:   # por cima do ombro dele: a tela, a tecla e a fila esperando
        z=sm(u/b);k=rampa(u,ent-.38,ent-.16)*(1-.5*rampa(u,ent-.02,ent+.14));ap=max(0,1-abs(u-ent)/.10);po=dict(idle(t),spine=(12,8,0),head=(8,-10+24*rampa(u,ent+.1,ent+.4),0));o=(-5.9,0,5.4);tc=V(-2.7,3.45+1.0*(1-ap)*1.,5.0);q,_=dk(po,None,o,128,t,None,sem=('sword',),hand=('R',no_tronco(po,mix(V(-4.4,5.2,4.8),tc,k),o,128)),maos={'R':'apontar'},pulso={'R':((.2,-.75,-.6),(0,-.6,.6))},wind=.2)
        li=('FAZENDA 1','PORCOS: 5','','SERVIR?') if u<ent else ('FAZENDA 1','PORCOS: 5','','SERVINDO')
        return tela(J_(base,put(fardo(),(-1.8,0,2.6),-4),put(computador(1.,li,t),(-1.8,3.0,2.3),-4),q,porcada(t,lambda i:-1.)),mix((-4.6,9.6,20.5),(-3.4,9.0,18.6),z),mix((-1.0,4.6,0),(-.7,4.6,0),z),46,'aurora',SF+[luz_tela((-2.6,5.6,5.6),.35,t)],t=t,ext=30,cen=(0,3,-2))
    if u<c:   # a racao cai certinha em cada prato
        z=(u-b)/(c-b);return tela(J_(base,porcada(t,lambda i:u-(b+.18+.36*i))),mix((-4.4,4.4,11.2),(-3.6,3.4,3.6),sm(z)),mix((2.1,2.5,1.5),(2.2,2.0,-5.6),sm(z)),48,'aurora',SF,t=t,ext=26,cen=(1,3,-3))
    if u<d:   # ele se orgulha, e a sombra dele no celeiro e outra
        w=u-c;x=rampa(u,e('estúdio')-.05,e('cruel')+.05);z=sm(w/(d-c));ab=rampa(w,.05,.45)*(1-rampa(u,e('o')-.1,e('estúdio')+.2)) if x<1 else 0;er=rampa(u,e('estúdio')-.1,e('mais'));o=(-3.4,0,1.2)
        po=dict(idle(t),head=(-3,6*math.sin(t*1.3),4),spine=(-4*er,0,0),armL=(-10,0,8+34*ab),armR=(-10,0,-8-34*ab*(1-er)),foreL=(-60*ab-14,0,0),foreR=(-60*ab*(1-er)-14,0,0))
        q,W=dk(po,None,o,8,t,sem=('sword',),wind=.2,**(dict(hand=('R',tuple(mix((-1.9,5.0,1.0),(-1.75,9.3,.5),er))),maos={'R':'punho'}) if er>.02 else {}));L=[base,q]
        if er>.02: c_,_=palma(W,'R',.1);L.append(put(pa_racao(),c_,8,1.,rot('z',10)))
        if x>.01: kv,_=cavaleiro(dict(stance(.8),spine=(-8,0,0)),'bravo',(.9,0,-6),0,t,1.32*(.72+.28*x),hand=('R',(-1.0,9.1,.3)),maos='punho',espada=('R',(-.35,1,-.05),0),vento=.6,comp=.62);L.append(sombra(kv,(-3,8,60),(0,0,1),CEL,'#2a0d0c'))
        else: L.append(sombra(q,(-9,7,24),(0,0,1),CEL,'#4a1612'))
        ps,fc=come(t,baixo=.8);L+=[bicho('porco',ps,fc,(1.0,0,3.4),-60,t,.8)[0],put(prato(cheio=.7),(-1.0,0,4.5))]
        return tela(J_(*L),mix((-2.0,6.2,20.5),(-1.4,6.6,27.5),z),mix((-2.6,5.2,0),(-1.4,7.4,-4),z),46,'aurora',[(0,7,13,1.5,1.0,.55,16)],t=t,ext=28,cen=(-2,4,-2))
    w=u-d;z=sm(w/(D-d));bx=1-rampa(u,e('porquinho')-.55,e('porquinho')-.15);ps,fc=come(t,baixo=.86*bx)   # o jantar
    if bx<.5: ps['cab']=(ps['cab'][0]-3,0,ps['cab'][2]+7*rampa(u,e('porquinho'),D));fc=dict(fc,**{'ox':0})
    return tela(J_(base,put(prato(cheio=.75),(0,0,2.7)),bicho('porco',ps,fc,(0,0,0),0,t,1.)[0],racao((0,5.9,.0),(0,3.2,.0),t,0)),mix((1.5,3.5,9.6),(.7,2.9,7.4),z),mix((.1,1.5,.4),(0,1.8,.8),z),44,'aurora',[(4,5,8,1.4,1.0,.6,10)],t=t,ext=16,cen=(0,2,0))
@unico
def pa_racao():
    """pazinha de servir racao, cabo na origem, para cima"""
    m=M();lathe(m,[(-.6,.12),(1.6,.12)],'x',srgb('#7a5a3c'),seg=7);c=srgb('#a8adb4');box(m,(0,2.5,-.1),(1.3,1.9,.12),'x',c);[box(m,(s*.62,2.5,.15),(.10,1.9,.55),'x',c*.85) for s in(-1,1)];box(m,(0,1.6,.15),(1.3,.12,.55),'x',c*.8);return static(m)
# ---- 4. a moto
@unico
def estrada_moto():
    """estrada de asfalto ao longo de z (de -230 a 130), com faixa, guard-rail, postes de luz apagados e morros; 1986 pintado no asfalto em z=0"""
    g=static(ground('#3c4238',300,60,6,.5,22));m=M();r=don.rng
    for i in range(60): z=-228+6*i;box(m,(0,.02,z),(15,.10,5.98),'x',srgb('#46464e')*r.uniform(.9,1.08));[box(m,(s*7.0,.09,z),(.22,.03,5.98),'x',srgb('#c9c4b4')) for s in(-1,1)]
    for i in range(30):
        z=-226+12*i
        if not -9<z<9: box(m,(0,.09,z),(.30,.03,5.4),'x',srgb('#d8b04a'))
    for i in range(60): z=-226+6*i;box(m,(9.4,1.0,z),(.28,2.0,.28),'x',srgb('#6a6e78'));box(m,(-9.4,1.0,z),(.28,2.0,.28),'x',srgb('#6a6e78'))
    [box(m,(s*9.2,1.75,-48),(.16,.75,360),'x',srgb('#9aa0ac')) for s in(-1,1)]
    for k in range(16): s=1 if k%2 else -1;z=-220+22*k;w=r.uniform(16,26);lathe(m,[(-2,w),(w*.5,w*.66),(w*.95,w*.14)],'x',srgb('#2b3230')*r.uniform(.8,1.2),(s*(w+17+r.uniform(0,16)),0,z),seg=7)
    for i in range(90): s=1 if i%2 else -1;x_,z=s*r.uniform(11,20),r.uniform(-200,110);[spike(m,(x_+.3*k,0,z),(x_+.3*k+r.uniform(-.4,.4),r.uniform(.8,2.0),z),.2,'x',srgb('#5a6248'),3,.4) for k in range(3)]
    a=letras('1986',6.2,.05,'#e9e2cc');f=7.4/np.ptp(a[0][...,0]);T=a[0].copy();y=T[...,1]*1.45;T=np.stack([T[...,0]*f+.55,T[...,2]*0+.10,1.2-y],-1);return join(g,static(m),(T,a[1],a[2]))
LUAM=moon((-52,60,-210),13,2.2)
ZM=lambda u,u0:10+25.*(u-u0)
def s_moto(u,D,t):
    e=em_('moto');b=e('em')-.10;ps_=e('sofre')+.12;z0=ZM(u,ps_);base=J_(estrada_moto(),LUAM);mt=J_(moto(1.),piloto(t));sac=.05*math.sin(t*23)
    fl=lambda z:[(-1.4,3.2,z+7,2.6,2.2,1.5,9),(-1.4,1.6,z+15,1.5,1.3,.9,11)]
    if u<b:   # ao lado da moto
        z=sm(u/b);p=V(-1.4,sac,z0);eye=p+mix(V(8.6,3.4,10.6),V(5.0,2.6,12.5),z);return tela(J_(base,put(mt,p,0,1.,rot('z',2.5*math.sin(t*1.6)))),eye,p+V(.2,3.4,.6),44,'estrada90',fl(z0),t=t,ext=22,cen=(0,3,z0),shake=.03)
    cd=V(2.6,4.6,15.5);vz=rampa(u,ps_-.02,ps_+.42)   # parado na beira: a luz cresce, passa e vai embora
    fim=ps_+1.95;xm=-1.4-15*max(0,u-ps_-1.0)**2;inc=34*rampa(u,ps_+.9,ps_+1.5);yw=-math.degrees(math.atan2(30*max(0,u-ps_-1.0),25));L=[base];F=[]
    if u<fim: L.append(put(mt,(xm,sac,z0),0,1.,rot('y',yw)@rot('z',inc)));F=fl(z0) if u<ps_+.05 else [(xm*.9,2.4,z0-4,1.6*(1-.3*vz),.25,.12,7)]
    ch=fim+.35;k=min(1,max(0,(u-ch)/1.35));ks=1-(1-k)**2.2   # o capacete
    F.append((3.2,12,27,1.5*vz,1.05*vz,.55*vz,13))
    if u>ch-.02: p=mix(V(-12,1.12,39),V(.95,1.12,25.6),ks);dist=np.linalg.norm(p-V(.95,1.12,25.6));Rr=rot('y',196)@align(V(0,1,0),V(0,1,0));ax=np.array([.75,0,.66]);an=dist/1.15;K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);Rg=np.eye(3)+math.sin(an)*K+(1-math.cos(an))*K@K;L.append(put(capacete(),p+V(0,.10*abs(math.sin(an))*(1-ks),0),0,1.,Rg@Rr))
    if u<ps_+.1: vt=rampa(u,ps_-.10,ps_+.0);ps,fc=come(t);q=bicho('porco',ps,fc,(5.2,0,-8.2),-46,t,1.05)[0];L+=[q,put(prato(cheio=.6),(3.7,.05,-6.6))]
    a_=math.pi*vz;dr=V(-math.sin(a_)*.9,0,-math.cos(a_));at=cd+dr*22+V(0,-3.6+1.4*vz-2.2*rampa(u,ch,ch+.9),0);at[0]-=2.2*(1-vz)+3.9*vz
    m_=J_(*L);m_=J_(m_,poste_m()) if vz>.3 else m_
    return tela(m_,mix(cd,cd+V(-.8,-1.4,3.2),rampa(u,ch-.2,D)),at,mix(50,44,vz),'estrada90',F,t=t,ext=26,cen=(0,3,cd[2]+(-16+30*vz)),shake=.18*max(0,1-abs(u-ps_)/.25))
@unico
def poste_m():
    m=M();lathe(m,[(0,.3),(13,.2)],'x',srgb('#5a5e68'),(8.4,0,28),seg=7);box(m,(5.9,13,28),(5.2,.26,.3),'x',srgb('#5a5e68'));box(m,(3.6,12.8,28),(1.6,.4,.9),'x',srgb('#8a8e98'));q=static(m);return join(q,slab((3.6,12.55,28),(1.3,.12,.7),'#ffd9a0',3.))
# ---- 5. o envelope: tudo na sombra
PH=-9.
@unico
def quarto_h():
    """quarto de hospital: parede lisa e clara em z=-9, piso, criado-mudo com o capacete e flores"""
    m=M();box(m,(0,-.2,2),(50,.4,40),'x',srgb('#7f8a84'));box(m,(0,14,PH-.5),(50,30,1),'x',srgb('#a2937c'));box(m,(-.4,12.6,PH+.03),(15.6,17.8,.03),'x',srgb('#dccfb2'));box(m,(0,3.0,PH+.06),(50,.3,.14),'x',srgb('#9aa79c'));box(m,(0,1.4,PH+.04),(50,2.9,.1),'x',srgb('#a9b5a6'))
    box(m,(6.2,2.1,-2.2),(3.4,4.2,3.0),'x',srgb('#e6e2d6'));box(m,(6.2,4.3,-2.2),(3.7,.2,3.3),'x',srgb('#c9c4b6'));[box(m,(6.2,1.2+1.7*i,-.66),(2.9,1.5,.1),'x',srgb('#d3cec0')) for i in(0,1)];return static(m)
@unico
def cama_h():
    """cama de hospital de perfil (cabeceira em x=-6), com o ferro que segura a perna"""
    m=M();c=srgb('#8f98a0');box(m,(0,3.0,0),(13,1.3,4.6),'x',c);box(m,(-6.6,4.6,0),(.35,5.6,4.6),'x',c);box(m,(6.6,3.6,0),(.35,3.6,4.6),'x',c);[lathe(m,[(-5,.22),(2.6,.22)],'x',c,(x_,0,z),seg=6) for x_ in(-6,6) for z in(-2,2)];box(m,(-4.3,4.4,0),(3.2,1.5,3.6),'x',c,rot('z',18));lathe(m,[(0,.14),(10.4,.14)],'x',c,(6.6,3,0),seg=6);box(m,(4.4,13.3,0),(4.6,.26,.26),'x',c);return static(m)
def deitado(t,cab=0,braco=0.,**k):
    """o homem na cama, de perfil, meio sentado, com uma perna pendurada. So para virar sombra"""
    p=dict(idle(t),root=(-52,0,0),spine=(10,0,0),head=(24+cab,0,0),thighL=(-66,0,3),shinL=(6,0,0),thighR=(-34,0,-3),shinR=(4,0,0),armL=(-20-40*braco,0,6),armR=(-16-52*braco,0,-6),foreL=(-30-20*braco,0,0),foreR=(-30-30*braco,0,0));return morador('vulto',p,'neutro',(0,0,0),0,t,1.,**k)
@unico
def envelope():
    m=M();c=srgb('#efe6d0');box(m,(0,0,0),(2.5,1.7,.10),'x',c);[m.quad(V(s*1.25,.85,.07),V(0,-.05,.09),V(0,-.05,.09),V(0,.85,.07),c*.7,'x') for s in(-1,1)];return static(m)
LS=V(1.0,9.,30.)   # de onde vem a luz que faz a sombra
BPX,BPY=5,7
def predio_s(k):
    """o predio de sombra que cresce na parede. k 0..1; devolve os blocos e onde ficam as janelas (x,y)"""
    m=M();W_=1.;P=[]
    A=[(0,7.2,0,16.5),(-5.4,4.0,0,10.0),(5.3,3.8,0,12.4),(0,3.2,16.5,19.6)]
    for i,(x_,w,y0,y1) in enumerate(A): h=(y1-y0)*rampa(k,.08*i,.62+.12*i);h>.05 and box(m,(x_,3.2+(y0 if i<3 else 16.5*rampa(k,0,.62))+h/2,0),(w,h,.5),'x',srgb('#14101a'))
    q=static(m) if m.t else None
    for r_ in range(6):
        for c_ in range(3): P.append((-2.2+2.2*c_,5.4+2.35*r_))
    for r_ in range(3): P+=[(-6.2,5.2+2.5*r_),(-4.6,5.2+2.5*r_)]
    for r_ in range(4): P+=[(4.5,5.2+2.5*r_),(6.1,5.2+2.5*r_)]
    return q,P
G['hosp']=dict(sun=(.03,.28,1.0),sunc=(.62,.52,.36,.10),amb=((.09,.075,.06),(.15,.13,.12)),fog=((.12,.10,.10),.004,(.06,.05,.06),.8),expo=1.22,bloom=.55)
def s_envelope(u,D,t):
    e=em_('envelope');c=e('e',2)-.12;d=e('ele',1)-.08;ch=e('dinheiro');vr=rampa(u,d+.10,e('esperava')+.35);ac=u-e('abriu')+.05;ps,fc=come(t);L=[quarto_h()]
    F=[(1.0,9.5,9.,1.5,1.10,.62,18)]
    # as sombras: a cama e quem esta nela afundam enquanto o predio sobe
    k=1-vr
    if k>.02:
        ol=rampa(u,ch-.1,ch+.35);H=(-1.15,5.6,3.2);q,I_=deitado(t,-12*(1-ol)+10*ol*math.sin(u*.9),ol,hand=('R',H) if ol>.3 else None);cs=lambda g:(np.stack([g[0][...,0],3.2+(g[0][...,1]-3.2)*k if vr>0 else g[0][...,1],g[0][...,2]],-1),g[1],g[2])
        of=V(-3.2,3.3,0);pe=rot('y',90)@I_['g'](I_['W']['footL'][0]@V(.42,.5,.3)+I_['W']['footL'][1])+of;fi=M();fa_=V(4.6,13.2,0);box(fi,(fa_+pe)/2,(.16,np.linalg.norm(fa_-pe),.16),'x',srgb('#101010'),align(V(0,1,0),fa_-pe));S=[cama_h(),put(q,of,90),static(fi)];mo=mix((13.5,9.2,0),(1.2,8.9,0),rampa(u,ch-.55,ch+.05))
        if u<d+.2:   # a mao que entrega
            b_=M();sai=rampa(u,ch+.75,ch+1.25);mv=V(*mo)+V(12*sai,0,0);box(b_,mv+V(6.4,.3,0),(10,1.5,.4),'x',srgb('#101010'));box(b_,mv+V(1.2,.2,0),(1.6,1.3,.4),'x',srgb('#101010'));[box(b_,mv+V(.1,.55-.38*i,0),(1.0,.30,.4),'x',srgb('#101010')) for i in range(3)];S.append(static(b_));S.append(put(envelope(),mix(mo,V(-.1,7.9,0),sai),0,1.,rot('z',-8+6*math.sin(t*1.3))))
        S=[cs(x) for x in S if x is not None];sq=J_(*S);L.append(sombra((sq[0]*.66+V(2.6,3.1,0),sq[1],sq[2]),LS,(0,0,1),PH,'#1c1620',eps=.12))
    if vr>.0:
        q,P=predio_s(vr);f=lambda g:(np.stack([g[0][...,0]*1.1,g[0][...,1]*1.1,g[0][...,2]*0+PH+.16],-1),g[1],np.full(len(g[2]),.001))
        if q is not None: L.append(f(q))
        m=M();o_=np.random.default_rng(5).permutation(len(P))
        for n,i in enumerate(o_):
            a=rampa(ac,.045*n,.045*n+.10)
            if a>.02: x_,y=P[i];box(m,(x_*1.1,y*1.1,PH+.22),(1.25,1.45*a,.05),'x',srgb('#ffc25a'))
        if m.t: g=static(m);g[2][:]=1.5;L.append(g);F.append((0,11,-4,1.5*rampa(ac,0,1.1),.95*rampa(ac,0,1.1),.40*rampa(ac,0,1.1),10))
    L+=[put(capacete(),(5.6,5.55,-2.0),-24,.95)];pg,_=bicho('porco',ps,fc,(3.2,0,4.6),-28,t,.92);L+=[pg,put(prato(cheio=.6),(2.0,0,7.0))]
    if u<c: z=sm(u/c);cm=(mix((2.4,8.6,24.5),(1.4,8.4,22.6),z),mix((.4,7.6,-6),(.2,7.8,-6),z),46)
    elif u<d: z=sm((u-c)/(d-c));cm=(mix((.4,9.6,16.0),(-.2,9.8,14.2),z),mix((.2,9.0,-9),(-.4,9.2,-9),z),50)
    else: z=sm((u-d)/(D-d));cm=(mix((.4,8.2,22.5),(.2,9.6,27.0),z),mix((0,8.4,-8),(0,11.4,-8),z),mix(48,50,z))
    return tela(J_(*L),*cm,'hosp',F,t=t,ext=26,cen=(0,6,-2))
# ---- 6. horas vagas: usa o escritorio, com o porquinho embaixo da mesa e o desenho do robo
@unico
def desenho_robo():
    """folha com um robo rabiscado de caneta azul, frente para +z, 3.2 x 4"""
    m=M();box(m,(0,0,-.03),(3.2,4.0,.04),'x',srgb('#f4ecd8'));c=srgb('#2a4fa8');L_=lambda a,b,w=.10:box(m,((V(*a,0)+V(*b,0))/2+V(0,0,.02)),(w,math.dist(a,b)+w,.03),'x',c,rot('z',-math.degrees(math.atan2(b[0]-a[0],b[1]-a[1]))))
    R_=lambda x0,y0,x1,y1:[L_(p,q) for p,q in(((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,y0)))]
    R_(-.42,.86,.42,1.45);R_(-.75,-.35,.75,.72);R_(-.70,-1.5,-.12,-.5);R_(.12,-1.5,.70,-.5);R_(-1.30,-.3,-.92,.6);L_((.92,.5),(1.35,-.2));L_((1.35,-.2),(1.15,-.5));L_((-.25,1.15),(.25,1.15),.16);[box(m,(-1.0+.5*i,-1.78,0),(.36,.06,.03),'x',c) for i in range(5)];return static(m)
def com_robo(s,q,F):
    u,t=s.u,s.t;e=em_(s.nome);x=rampa(u,e('equipe')-.1,e('equipe')+.45);k=rampa(u,e('fazer')-.05,e('jogo')+.05);ps,fc=come(t,k=1-.999*(x>0));L=[]
    p0=V(1.5,0,3.0);p1=V(1.75,2.98,2.2)
    if x<.5: L.append(bicho('porco',ps,fc,tuple(p0),-26,t,.72)[0]);L.append(put(gris(slab((0,0,0),(1.1,.03,.8),'#efe9d8')),(1.15,.62+.1*math.sin(t*8),4.2),R=eul(14,20,0)))
    else:   # sobe na mesa com a folha na boca
        z=rampa(x,.5,1.);b,I_=bicho('porco',b_pe(t,cab=(-10*z,0,5*math.sin(t*4))),'alegre' if k>.5 else 'atento',tuple(p1-V(0,1.9*(1-z),0)),-20,t,.70);L.append(b);L.append(put(desenho_robo(),nb(I_,'cab',(0,2.30,2.72))+V(-1.30,.18,.1),-8,.44,rot('y',4)@rot('z',7+5*math.sin(t*4))))
    return J_(q,*L),[*F,(2,6,8,.9*x,.72*x,.5*x,7)]
# ---- 7. o robo
@unico
def labirinto():
    """corredores de pedra debaixo da terra, largura 13, ao longo de z (de 24 a -80), com travessas e canos; as quinas tem um fio de luz verde, como nos primeiros jogos em 3D"""
    m=M();r=don.rng;c=srgb('#6a5c50')
    for k in range(18):
        z=24-6*k
        for i in range(-3,4): box(m,(i*4.3,-.3,z),(4.24,.6,5.9),'x',srgb('#57504c')*r.uniform(.8,1.12))
        for s in(-1,1):
            if k%5==3: box(m,(s*13,12,z-2.9),(12.6,24,.3),'x',c*.7);continue   # travessa
            for y in range(6): box(m,(s*(7.4+r.uniform(-.08,.12)),2+4.0*y,z),(1.4,3.94,5.92),'x',c*r.uniform(.74,1.12))
        box(m,(0,24.4,z),(16,1,5.9),'x',c*.5);k%3==0 and box(m,(0,23,z),(15,1.6,1.6),'x',srgb('#4a4340'))
    lathe(m,[(-90,.5),(26,.5)],'x',srgb('#7a4a34'),(5.8,19,0),rot('x',90),seg=8);q=static(m);l=M()
    for s in(-1,1): box(l,(s*6.62,.10,-28),(.12,.12,104),'x',srgb('#38ff9a'));box(l,(s*6.62,23.7,-28),(.12,.12,104),'x',srgb('#38ff9a'))
    for k in range(9): box(l,(0,.04,21-12*k),(13.2,.05,.10),'x',srgb('#38ff9a'))
    return join(q,lum(static(l),.9))
G.update(mina=dict(sun=(.25,.85,.5),sunc=(.42,.50,.55,.60),amb=((.05,.055,.055),(.13,.16,.17)),fog=((.05,.085,.085),.020,(.02,.03,.035),.9),expo=1.32,bloom=.6),
 luto=dict(sun=(.3,.85,.5),sunc=(.22,.24,.32,.45),amb=((.055,.055,.065),(.11,.12,.16)),fog=((.09,.09,.11),.009,(.045,.045,.06),.9),expo=1.28,bloom=.5))
def corredor_robo(q,D_,t):
    """o jogo: o robo vem andando pelo labirinto. q: segundos da caminhada (chega em degraus quando o computador engasga)"""
    z=-34+7.6*q;ph=q*4.6;p=walk(ph,1.);p['spine']=(6,-5*math.sin(ph),0);R_,_=robo(p,(0,.0,z),0,1.75);sg=sm(q/D_)
    return tela(J_(labirinto(),R_,motes(q,40,(0,9,z+8),(12,14,18),5,'#9affd0',.05,.4,1.6)),(3.6-5.0*sg,3.6+2.2*sg,z+25-4*sg),(0,9.2,z),54,'mina',[(0,14,z+10,1.5,1.3,.9,12),(0,8,z+3,.5,1.2,.9,8)],t=q,ext=30,cen=(0,8,z),shake=.10*max(0,1-abs((ph/math.pi)%1-.5)*7))
def engasga(x,q0):
    """tempo do jogo travando: cada vez menos quadros por segundo, ate parar. x: segundos desde que comecou a travar"""
    T_=[0,.14,.32,.55,.85,1.25,1.80,2.6];i=sum(x>=a for a in T_)-1;return q0+[0,.11,.20,.27,.31,.34,.35,.35][max(0,i)]
def gente_pc(t,face,quanto=1.,cab=0):
    """os colegas em volta do computador"""
    L=[]
    for n,x_,z,yw,s_ in(('prog4',-5.2,-3.2,26,1.),('prog2',5.0,-3.6,-26,1.),('prog3',-1.9,-6.2,8,.98),('prog1',2.2,-6.6,-6,.98)): L.append(morador(n,vive(n,t,x_,head=(4+22*cab,-6*(1 if x_>0 else -1),0),spine=(6+8*cab,0,0)),face,(x_,0,z),yw,t,s_)[0])
    return J_(*L)
def s_robo(u,D,t):
    e=em_('robo');a=e('loucura')-.10;b=e('só')-.10;c=e('o',1)-.12;pf=e('rodar')+.18;tr=e('debaixo')-.30;q=u if u<tr else engasga(u-tr,tr)
    if u<a:   # de fora: ele mostra a tela, e a camera entra nela
        z=sm(u/a);qd=lambda:corredor_robo(u,b,t);pc=put(computador(1.,None,t,cena=quadro_tv(qd,TW,TH,72,53)),(0,MY,.4));ps,fc=come(t);d,_=dk(idle(t,spine=(6,-14,0),head=(6,10,0)),'surpreso',(-3.7,0,.4),52,t,CINZ,sem=('sword',),hand=('R',(-.5,6.6,2.4)),maos={'R':'apontar'})
        eye=mix((2.6,8.8,15.0),(0,MY+2.22,4.6),z);return tela(J_(sala90(),mesa_pc(),pc,d,bicho('porco',ps,fc,(3.2,MY,.6),-30,t,.62)[0]),eye,mix((-.4,6.9,0),(0,MY+2.22,0),z),46,'escr80',[*LUZ2,luz_tela((0,6.5,3.6),.6,t)],t=t,ext=20)
    if u<b: return corredor_robo(q,b,t)
    tr2=(t*3)%1;tre=.05*rampa(u,b,pf)*(u<pf)
    if u<c:   # o computador nao aguenta: treme, solta fumaca e apaga
        w=u-b;z=sm(w/(c-b));qd=lambda:corredor_robo(engasga(u-tr,tr),b,t);o=V(.0+tre*math.sin(t*71),MY+abs(tre*math.sin(t*63)),.4);on=u<pf
        pc=put(computador(1.,None,t,cena=quadro_tv(qd,TW,TH,72,53) if on and (u<pf-.5 or int(t*16)%3) else None),o,0,1.,rot('z',2.2*tre*20*math.sin(t*57)*.5)) if on else put(computador(max(0.,.6-(u-pf)*2.2),None,t,fundo='#d8ffe8'),o)
        fs=[fumaca([o+V(dx,3.3,-.6),o+V(dx*1.6,6.2,-.8),o+V(dx*2.4+.8,11,-1.)],t,46,.17+.0*w,5+i,.7,'#4a4a52',.5,rampa(u,b+.2,pf+.2)) for i,dx in enumerate((-.7,.7))]
        fai=burst(o+V(0,3.2,.8),u-pf,34,'#ffd070',4,8,.12,.6) if u>=pf else None
        d,_=dk(idle(t,spine=(8,14,0),head=(4,8,0),armL=(-30,0,30),foreL=(-60,0,0)),mixe(expr('curioso'),expr('medo'),rampa(u,b+.3,b+.9)),(-4.0,0,1.0),34,t,CINZ,sem=('sword',),fala=u<pf,maos='aberta');ps,fc=come(t)
        return tela(J_(sala90(),mesa_pc(),pc,*fs,fai,gente_pc(t,'medo'),d,bicho('porco',ps,fc,(3.1,MY,.9),-30,t,.62)[0]),mix((2.0,8.6,17.5),(1.0,8.2,14.2),z),(-.2,7.1,0),46,'escr80',[*LUZ2,luz_tela((0,6.5,3.6),.6*on,t),(0,8,3,1.6*max(0,1-abs(u-pf)/.2),1.2*max(0,1-abs(u-pf)/.2),.6*max(0,1-abs(u-pf)/.2),9)],t=t,ext=20,shake=tre*.6)
    # o luto
    w=u-c;m1=e('foi');mm=e('morte')-.05;red=rampa(u,m1-.05,m1+.12);z=sm(w/(D-c));tira=rampa(u,e('morreu')-.25,e('morreu')+.30);par=(u>e('primeira')-.05)*(u<e('primeira')+1.15)
    li=('','VOCÊ','MORREU') if red>.4 else None;pc=put(computador(1. if red>.05 else 0.,tuple(l.center(8) for l in li) if li else None,t,cor='#ff3a2a',fundo='#1a0605',e=2.1),(0,MY,.4));o=V(0,MY,.4)
    fs=[fumaca([o+V(dx,3.3,-.6),o+V(dx*1.6,6.2,-.8),o+V(dx*2.4+.8,11,-1.)],t,26,.15,5+i,.4,'#3a3a42',.5,1.) for i,dx in enumerate((-.7,.7))]
    po=dict(idle(t),head=(4+14*tira-10*rampa(u,m1+.5,m1+.9),6,0),spine=(4+4*tira,0,0));md=V(-4.9,0,1.2);HP=mix((-1.75,9.0,.75),(-.55,4.75,2.0),tira)
    d,W=dk(po,mixe(expr('serio'),expr('triste',pal=.5),tira) if u<m1+.6 else mixe(expr('triste',pal=.5),expr('ironico'),rampa(u,m1+.6,m1+.9)),md,16,t,CINZ,sem=('sword','hat'),hand=('R',tuple(HP)),maos={'R':'segurar'},pulso={'R':((.4,.7,.3),(0,.2,1))} if tira<.3 else None,fala=u>m1)
    hc,_=palma(W,'R',.10);A,bh=W['head'];top=A@V(0,8.92,-.02)+bh;ch=chapeu();k=rampa(tira,.12,.75);R0=A;R1=rot('y',16)@rot('x',88);Rh=R0 if k<.02 else (rot('y',16)@rot('x',88*k));lg=mix(top+V(0,1.2*math.sin(math.pi*k),.5*k),hc+rot('y',16)@V(.55,.1,.35),k);L=[(ch[0]@Rh.T+lg,ch[1],ch[2])]
    if par: ps,fc=b_pe(0,cab=(-8,14,0),boca=(16,0,0)),eb('atento',ab=.35)
    else: ps,fc=come(t)
    p=bicho('porco',ps,fc,(3.05,MY,1.0),-24,0. if par else t,.66)[0];dq=put(slab((0,0,0),(1.1,.03,.7),'#efe9d8'),(2.35,MY+1.62,2.45),0,1.,eul(12+(0 if par else 6*math.sin(t*8.5)),30,0))
    return tela(J_(sala90(),mesa_pc(),pc,*fs,gente_pc(t,expr('triste',pal=.62),1.,1.),d,*L,p,dq),mix((-1.4,8.4,22.5),(-1.7,7.8,18.6),z),mix((-2.4,6.6,0),(-2.2,6.4,0),z),44,'luto',[(3,15,10,.62,.62,.70,20),(0,6.6,4.2,1.7*red,.24*red,.16*red,6)],t=t,ext=20)
# ---- 8. outra vez
G['anuncio']=dict(sun=(.1,.95,.25),sunc=(.16,.18,.30,.35),amb=((.035,.035,.05),(.075,.08,.12)),fog=((.045,.045,.075),.012,(.02,.02,.035),.9),expo=1.35,bloom=.75)
RODA=[('prog1',-34),('prog3',-68),('prog4',-104),('prog2',-140),('prog5',-176),('jogador',148),('prog2',112),('prog1',76),('prog3',40)]   # nove colegas, e ele
@unico
def mesinha(): m=M();c=srgb('#7a5a3c');lathe(m,[(3.3,2.6),(3.6,2.7),(3.62,2.6)],'x',c,seg=22);lathe(m,[(0,1.3),(.3,.5),(3.4,.45)],'x',c*.6,seg=9);return static(m)
def s_outra_vez(u,D,t):
    e=em_('outra-vez');a=e('e')-.10;b=e('umas')-.12;c=e('nenhum')-.22
    if u<b:   # a luz desce no aparelho; depois, todo mundo levanta
        lz=rampa(u,.05,e('novo'));lv=lambda i:rampa(u,e('levantam')-.18+.05*i,e('levantam')+.25+.05*i);mg=rampa(u,e('tentam')-.05,e('tentam')+.30);z=sm(u/a);L=[sala90(),mesinha()];y=3.62+4.6*(1-lz)**2
        L+=[put(videogame(),(0,y,0),-14+10*math.sin(t*.8),.86),motes(t,46,(0,8,0),(4,8,4),6,'#ffe9b8',.05,-.6,2.2)]
        for i,(n,g) in enumerate(RODA):
            k=lv(i);g=math.radians(g);r=6.4;o=V(r*math.sin(g),0,r*math.cos(g)*.92);ag=dict(sitp(t,head=(-4,0,0),spine=(12,0,0)));em_pe=vive(n,t,i,spine=(4,0,0),head=(6,0,0));po=pm(ag,em_pe,k);hd=None
            if mg>.02 and i%2==0: hd=('R',tuple(mix((-1.9,5.0,1.0),(.95,5.2+.45*math.sin(t*9+i),1.55),mg)))
            L.append(morador(n,po,mixe(expr('triste') if lz<.5 else expr('surpreso'),expr('determinado',sorr=.4),k),tuple(o),math.degrees(math.atan2(-o[0],-o[2])),t,1.,k=i,hand=hd,maos='punho' if hd else None)[0])
        k=rampa(u,e('levantam')-.30,e('levantam')+.12);po=pm(sitp(t,head=(-6,0,0)),idle(t,spine=(5,0,0),head=(4,0,0)),k);hd=(('R',tuple(mix((-1.9,5.0,1.0),(.85,5.1+.5*math.sin(t*9),1.5),mg))),) if mg>.02 else None
        o=V(3.5,0,4.4);d,_=dk(po,mixe(expr('surpreso'),expr('determinado',sorr=.5),k),tuple(o),-141+66*k,t,CINZ,sem=('sword',),hand=hd,maos={'R':'punho'} if hd else None);L.append(d);ps,fc=come(t);L.append(bicho('porco',ps,fc,(-2.4,0,5.8),24,t,.8)[0]);L.append(put(prato(cheio=.6),(-1.2,0,7.7)))
        z2=sm((u-a)/(b-a));eye=mix((.6,22,11.5),(.4,13.5,18.5),z) if u<a else mix((-1.4,6.4,25.0),(-.6,7.0,22.0),z2);at=mix((0,3.2,-.4),(0,4.4,-.8),z) if u<a else V(.6,5.4,0)
        return tela(J_(*L),eye,at,46,'anuncio',[(0,7.4,0,2.5*lz,2.05*lz,1.25*lz,8.5),(0,10,14,.55,.50,.45,12)],luz=[([(-.8,24,0),(.8,24,0),(2.7,3.7,.6),(-2.7,3.7,.6)],(1.,.84,.58),.30*lz,26)],t=t,ext=24,cen=(0,3,0))
    if u<c:   # menos de seis meses: dez pessoas nos computadores e as folhas voando
        w=u-b;m0=e('menos')-.15;x=5*max(0,min(1,(u-m0)/(e('meses')+.55-m0)));dia=.5+.5*math.cos(w*7.4);L=[sala90()];z=sm(w/(c-b))
        for i in range(10):
            j,s_=i//2,1 if i%2 else -1;o=V(s_*3.6,0,3.0-6.6*j);sc=.78;L.append(put(mesa_pc(5.6,3.8),o+V(0,0,1.0),0,sc));num=(' '.join('01'[int(v)] for v in np.random.default_rng(int(t*9)+i).integers(0,2,6)),)*1
            L.append(put(computador(1.,None,t,tecla=False),o+V(s_*.9,MY*sc,1.0),180+s_*22,sc*.9))
            po=dict(sitp(t),bob=-1.9,spine=(12+2*math.sin(t*7+i),0,0),head=(8,6*math.sin(t*2+i),0));hd=(('R',(-.6,4.9+.18*math.sin(t*21+i),2.1)),('L',(.6,4.9+.18*math.cos(t*19+i),2.1)))
            if i==1: L.append(dk(po,'determinado',tuple(o+V(0,0,-1.7)),0,t,CINZ,sem=('sword','cape'),hand=hd,fala=False)[0])
            else: n=RODA[i%9][0];L.append(morador(n,po,'determinado',tuple(o+V(0,0,-1.7)),0,t+i,1.,k=i,hand=hd)[0])
        L.append(calendario((0,16.6,-2.5),x,[6,7,8,9,10,11],1.0))
        for i in range(5):   # folhas que voam para a camera
            y=(u-m0)/((e('meses')+.55-m0)/5)-i-.9
            if 0<y<2.4: L.append(put(slab((0,0,0),(3.0,3.2,.04),'#eadfc2'),V(0,13.4,-1.8)+V((-1)**i*3.4*y,1.8*y-1.7*y*y,7.5*y),0,1.,eul(70*y,60*y*(-1)**i,40*y)))
        ps,fc=come(t);L.append(bicho('porco',ps,fc,(0,0,6.4),12,t,.78)[0]);L.append(put(prato(cheio=.6),(.5,0,8.5)))
        return tela(J_(*L),mix((0,11.0,25),(0,10.4,21.5),z),(0,8.2,0),52,'escr80',[(3,15,12,.4+.9*dia,.45+.75*dia,.7+.35*dia,20)],t=t,ext=30,cen=(0,5,-6),expo=1.0+.28*dia)
    w=u-c;z=sm(w/(D-c));L=[sala90(),estante_v()];ab=rampa(u,e('na')-.1,e('na')+.25);po=dict(idle(t),head=(-10+8*ab,-26+30*ab,0),armL=(-10,0,8+26*ab),armR=(-10,0,-8-26*ab),foreL=(-14-60*ab,0,0),foreR=(-14-60*ab,0,0))   # a estante dos jogos lancados: so o porquinho
    d,_=dk(po,mixe(expr('curioso'),expr('ironico'),ab),(-3.0,0,1.6),mix([128],[24],ab)[0],t,CINZ,sem=('sword',),maos='aberta' if ab>.3 else None);ps=b_dorme(t)
    return tela(J_(*L,d,bicho('porco',ps,'dormindo',(2.5,9.42,-3.2),-24,t,.86)[0]),mix((.6,8.6,21.5),(.4,8.3,19.0),z),(.75,7.6,0),46,'escr80',[*LUZ2,(2.4,13.8,1.8,1.6,1.25,.7,7)],t=t,ext=20)
@unico
def estante_v():
    """estante de trofeus vazia, com a placa NOSSOS JOGOS e teias"""
    m=M();c=srgb('#7a5636')
    for y in(1.0,5.2,9.2,13.2): box(m,(2.4,y,-3.4),(6.4,.34,2.8),'x',c)
    for x_ in(-.8,5.6): box(m,(x_,7.0,-3.4),(.34,12.6,2.8),'x',c*.85)
    box(m,(2.4,7.0,-4.75),(6.4,12.6,.2),'x',c*.5);box(m,(2.4,14.6,-2.6),(6.4,1.7,.3),'x',srgb('#e8dcc0'));l=letras('NOSSOS JOGOS',.72,.06,'#3a2418');w=srgb('#d8d4dc')
    for o,g in(((-.55,12.9,-2.3),-1),((5.35,8.9,-2.3),1),((-.55,4.9,-2.3),-1)):
        for k in range(4): a=math.radians(-90+30*k if g<0 else -90-30*k);box(m,V(*o)+V(math.cos(a)*.7*(1),math.sin(a)*.7,0),(.03,1.5,.03),'x',w,rot('z',math.degrees(a)-90))
    f=min(1.,5.6/np.ptp(l[0][...,0]));return join(static(m),put(l,(2.4,14.28,-2.4),0,f))
# ---- 9. o primeiro jogo
@unico
def dezembro():
    """dezembro de 1994, deitado, como tabuleiro: cada dia e uma casa de 3 x 3 (folha comeca numa quinta). (malha, lugar do dia n)"""
    m=M();box(m,(0,-.4,0),(24,.6,24),'x',srgb('#efe4ca'));box(m,(0,-.1,-13.4),(24,.5,4.6),'x',srgb('#b8322a'));r=don.rng;box(m,(0,-1.0,0),(200,.4,200),'x',srgb('#4a3a34'));L=[]
    for n in range(1,32):
        c=lugar_dia(n);box(m,c+V(0,-.05,0),(2.86,.22,2.86),'x',srgb('#fbf4e2') if (n+3)%7 else srgb('#f0c8b8'));q=letras(str(n),1.25,.06,'#3a2a24' if (n+3)%7 else '#b8322a');T=q[0].copy();L.append((np.stack([T[...,0]+c[0]-.5,T[...,2]*0+.14,-T[...,1]+c[2]+1.15],-1),q[1],q[2]))
    q=letras('DEZEMBRO DE 1994',2.0,.06,'#fff3da');f=16.5/np.ptp(q[0][...,0]);T=q[0]*f;L.append((np.stack([T[...,0]-3.0,T[...,2]*0+.25,-T[...,1]-12.6],-1),q[1],q[2]));return join(static(m),*L)
def lugar_dia(n): i=n+3;return V(-9.3+3.1*(i%7),0,-9.0+3.4*(i//7))   # dia 1 de dezembro de 1994: quinta-feira
@unico
def masmorra():
    """corredor de pedra do primeiro jogo, largura 9, de z=10 a z=-70, com colunas, nichos e o fundo no escuro"""
    m=M();r=don.rng;c=srgb('#66706a')
    for k in range(20):
        z=8-4*k
        for i in range(-2,3): box(m,(i*2.1,-.2,z),(2.05,.4,3.94),'x',srgb('#565a56')*r.uniform(.78,1.12))
        for s in(-1,1):
            for y in range(4): box(m,(s*(5.2+r.uniform(-.06,.10)),1.7+3.3*y,z),(1.3,3.24,3.94),'x',c*r.uniform(.70,1.10))
            k%3==1 and pillar(m,(s*4.1,0,z),12,.75,'#747c74')
        box(m,(0,12.9,z),(12,.6,3.96),'x',c*.55);k%3==1 and box(m,(0,11.7,z),(9.6,1.2,1.3),'x',c*.8)
    return static(m)
G.update(kf=dict(sun=(.2,.9,.4),sunc=(.16,.20,.24,.35),amb=((.030,.036,.034),(.060,.075,.075)),fog=((.020,.034,.032),.036,(.008,.012,.012),.9),expo=1.45,bloom=.7),
 sofa=dict(sun=(-.35,.7,.55),sunc=(.30,.32,.48,.5),amb=((.065,.055,.065),(.13,.125,.17)),fog=((.07,.06,.085),.009,(.03,.026,.045),.9),expo=1.32,bloom=.5))
MAO1=('head','hat','cape','sword','spine','hips','thighL','thighR','shinL','shinR','footL','footR')
@unico
def sofa():
    m=M();c=srgb('#7a4038');box(m,(0,1.7,0),(11.5,2.0,5.2),'x',c);[box(m,(s*2.65,2.95,.35),(5.1,.9,4.6),'x',c*1.18) for s in(-1,1)];box(m,(0,4.8,-2.3),(11.5,5.2,1.5),'x',c*.95,rot('x',-7));[box(m,(s*2.65,5.2,-1.5),(5.0,3.9,.8),'x',c*1.12,rot('x',-8)) for s in(-1,1)];[box(m,(s*6.2,3.0,0),(1.5,4.4,5.2),'x',c*.85) for s in(-1,1)];return static(m)
@unico
def sala_casa():
    """sala de casa dos anos 90, com parede, quadro, abajur e janela de noite"""
    m=M();box(m,(0,-.2,0),(50,.4,40),'x',srgb('#5a4036'));box(m,(0,.03,3),(17,.08,11),'x',srgb('#7a5a4a'));box(m,(0,11,-6.4),(50,24,.6),'x',srgb('#75706e'));box(m,(-5.6,13.0,-6.0),(4.6,3.4,.3),'x',srgb('#3a2a24'));box(m,(-5.6,13.0,-5.8),(4.0,2.8,.1),'x',srgb('#4f6a7a'));box(m,(5.6,13.0,-6.0),(5.4,6.2,.2),'x',srgb('#1c2440'));[box(m,(5.6+dx,13.0,-5.8),(w,h,.3),'x',srgb('#cfc4b0')) for dx,w,h in((-2.7,.35,6.4),(2.7,.35,6.4),(0,.2,6.2))];[box(m,(5.6,13.0+dy,-5.8),(5.7,.35,.3),'x',srgb('#cfc4b0')) for dy in(-3.1,0,3.1)];return static(m)
def s_primeiro_jogo(u,D,t):
    e=em_('primeiro-jogo');a=e('sai')-.12;b=e('um')-.14;c=e('te',2)-.12
    if u<a:   # treze dias: o porquinho pula casa por casa, do dia 3 ao dia 16
        t0=e('treze')-.05;t1=e('playstation')+.55;n=13;x=max(0,min(n,(u-t0)/(t1-t0)*n));i=int(min(n-1,x));f=x-i;P0,P1=lugar_dia(3+i),lugar_dia(4+i);lg=P1[0]<P0[0]-1;p=mix(P0,P1,sm(f))+V(0,(1.9 if not lg else 3.6)*4*f*(1-f)*(x<n),0);yw=90 if not lg else -110
        if x<=0: ps=b_pe(t)
        elif x>=n: ps=b_pe(t);yw=30
        else: ps=b_salto(f,t)
        ac=rampa(u,t1-.1,t1+.15);L=[dezembro(),put(videogame(),lugar_dia(3)+V(.6,.12,-3.0),-8,1.05)]
        cx=lugar_dia(16)+V(-.4,CH*2.3+.1+4*(1-ac)**2,-3.4);L.append(put(jogo_kf(),cx,-6,2.3) if ac>.02 else None)
        L.append(bicho('porco',ps,'neutro' if x<n else 'alegre',tuple(p+V(0,.1,.2)),yw if x>0 else 20,t,1.02)[0])
        for d in range(int(x)+1): L.append(slab(lugar_dia(3+d)+V(0,.075,0),(2.86,.05,2.86),'#ffb84a',.30))
        z=sm(u/a);return tela(J_(*L),mix((0,43,29.0),(.9,37,24.5),z),mix((0,0,1.6),(.7,0,.6),z),42,'quarto90',[(6,20,12,.80,.66,.50,30)],t=t,ext=30,cen=(0,1,-2),expo=1.05)
    if u<b:   # a caixa abre
        w=u-a;ab=150*rampa(w,.72,1.20);z=sm(w/(b-a));sp=rampa(w,1.0,b-a);return tela(J_(static(ground('#5a4038',60,30,33,.1,8)),put(jogo_kf(ab),(.9*rampa(ab/150,0,1),3.9,0),-16+16*rampa(w,0,.5),1.9)),mix((.3,4.9,15.0),(1.0,4.0,5.8),sm((w-.5)/(b-a-.5)) if w>.5 else 0),mix((.2,3.4,0),(1.0,3.8,0),z),44,'sala',[(4,9,10,1.7,1.4,1.0,14),(1,4.4,3.6,.25*sp,.5*sp,.42*sp,6)],t=t,ext=18)
    if u<c:   # pelos olhos do jogador
        w=u-b;ne=e('ninguém')-.10;q0=e('querendo');x=u-e('matar');an=w*1.9 if u<q0 else (q0-b)*1.9+.5*(u-q0);z0=4-an;bb=.16*abs(math.sin(w*3.6))*(u<q0+.2);sw=.12*math.sin(w*3.6)*(u<q0)
        eye=V(sw,7.6+bb,z0);rec=1.5*max(0,1-abs(x-.10)/.30);eye[2]+=rec;L=[masmorra()];ch_=V(-2.35+sw,7.1+bb,z0-3.3)
        d=posed(idle(0),'neutro',(0,bb-1.0,z0-.7),180,t=t,wind=0,hand=(('L',(1.02,7.0,3.05)),),maos={'L':'punho'},pulso={'L':((0,1,-.2),(-1,0,0))},sem=MAO1+('armR','foreR','handR'),fala=False);cc,_=palma(d[3],'L',.12);tc,pt=OBJ['tocha']();L+=[d[:3],put(tc,cc,0,1.,rot('x',-10)),chama(cc+rot('x',-10)@V(*pt),t)];fl=cc+V(0,2.4,-.6)
        F=[(fl[0]+.6,fl[1],fl[2]-1.0,2.7*(1+.12*math.sin(t*13)+.07*math.sin(t*29)),1.35,.45,8.5)]
        zs=z0-15.;ap=rampa(u,e('cheio')-.1,e('coisa')+.1)   # os olhos no fundo; depois ele vem
        if u<e('matar')-.42: k=rampa(u,q0-.05,e('matar')-.40);sp=dict(idle(t),spine=(24-14*k,10*math.sin(t*3),0),head=(-10,12*math.sin(t*2.2),14*math.sin(t*1.7)),bob=-1.6*(1-k));zz=z0-24+9*k;q,I_=esqueleto(sp,(1.2,0,zz),-4,t,1.02,hand=(('R',(-1.7,5.6+.6*k,2.0)),('L',(1.7,5.6+.6*k,2.0))),queixo=k)
        else: k=rampa(u,e('matar')-.42,e('matar')+.02);ba=rampa(u,ne-.05,ne+.35);sp=pm(dict(idle(t),spine=(24,0,0),head=(-22,0,6*math.sin(t*20)*(ba<.1)),bob=-.4),dict(idle(t),spine=(-2,0,0),head=(2,8*math.sin(t*2.),14)),ba);zz=mix([z0-15],[z0-4.6],k)[0]-1.9*ba;H=lambda s_:tuple(mix((s_*1.35,7.4+.5*math.sin(t*17+s_),2.7),(s_*2.7,6.5+.35*math.sin(t*5),1.3),ba));q,I_=esqueleto(sp,(.35,-.2+.5*math.sin(math.pi*k),zz),0,t,1.02,hand=(('R',H(-1)),('L',H(1))),maos='garra' if ba<.5 else 'aberta',pulso=None if ba<.5 else {'R':((-1,.3,.3),(0,1,.4)),'L':((1,.3,.3),(0,1,.4))},queixo=1-ba)
        L.append(tint(q,'#04080a',.985*(1-rampa(u,q0-.05,e('matar')-.30))) if u<e('matar')-.30 else q);A,bh=I_['W']['head'];L+=[lum(slab(I_['g'](A@V(s_*.42,8.22,1.02)+bh),(.20,.20,.12),'#ff5a2a'),2.6*ap*(1-rampa(u,ne,ne+.4))) for s_ in(-1,1)] if ap>.02 else []
        return tela(J_(*L),eye,V(sw*.5+.15,7.0+bb*.5,z0-14),58,'kf',F+[(0,8,z0-8,.35,.5,.45,8)],t=t,ext=24,cen=(0,5,z0-8),shake=.30*max(0,1-abs(x-.05)/.22))
    w=u-c;z=sm(w/(D-c));vi=rampa(u,e('alguma')-.25,e('alguma')+.20);fk=.85+.15*math.sin(t*13)*math.sin(t*7)   # no sofa, de lado para nos
    po=dict(sitp(t),bob=-1.15,spine=(6,0,0),head=(4,30*(1-vi)+2,0),thighL=(-84,0,9),thighR=(-84,0,-9));d,W=dk(po,mixe(expr('serio'),expr('ironico',ox=.04),vi),(-1.6,0,.6),16-10*vi,t,sem=('sword',),wind=0,hand=(('R',(-.72,4.55,2.35)),('L',(.72,4.55,2.35))),maos='segurar');cc=(palma(W,'R',.1)[0]+palma(W,'L',.1)[0])/2
    ps,fc=come(t,pose=b_senta(t));p=bicho('porco',ps,fc,(3.0,3.4,.7),-12,t,.92)[0];bd=put(prato('#c8b04a',.9),(4.4,3.4,2.4),0,.7)
    return tela(J_(sala_casa(),sofa(),d,put(controle('#8d8d96'),cc+V(0,.05,.25),8-6*vi,1.,rot('y',8)@rot('x',24)),p,bd),mix((1.1,7.2,20.5),(.8,7.0,17.8),z),mix((.7,4.9,0),(.5,4.9,0),z),44,'sofa',[(1.5,6.4,11,.55*fk,1.05*fk,1.05*fk,11),(-6,12,3,1.0,.66,.34,9)],t=t,ext=18)
# ---- 10. as revistas
REV=[('BOTÃO','#c23a2e','#f0c64a','GOSTEI',0),('NA TELA','#2f66b3','#ffd98a','RUIM',1),('FASE 1','#3f8a5a','#f0e0a0','?!',2),('PIXELADA','#7a4a9a','#f0b04a','RUIM',3),('DE NOVO','#c87a2a','#fff0c0','GOSTEI',4)]   # nomes inventados
def cena_loja(t,n,vend=None,sai=None,extra=(),cartaz=None):
    """a loja com a piramide de caixas no balcao, a vendedora atras e o que mais vier em extra"""
    q,l=loja_jogos();return J_(q,l,put(pilha_jogos(n,5,sai),(-1.5,4.28,.1),0,.66),put(caixa_reg(),(6.6,4.28,.2)),vend,*extra)
LUZL=[(0,15,12,.9,.9,.86,22)]
def s_revistas(u,D,t):
    e=em_('revistas');b=e('e',1)-.12;g=e('cinco')-.02;L=[]
    if u<b:   # caem uma a uma; a ultima e maior que ele
        am=rampa(u,g-.20,g+.02);P=[(-3.0,0,2.2),(2.9,0,1.9),(-3.3,.3,3.6),(3.2,.3,3.4),(-2.6,.6,3.0)];T_=[-.45,.38,.92,1.55,2.1]
        for i,(ti,c1,c2,nt,sd) in enumerate(REV):
            x=u-T_[i]
            if x<-.0: continue
            k=min(1,x/.62);p=mix(V(P[i][0]*.35,14.5,.8),V(*P[i]),k**1.6)+V(1.1*math.sin(k*7+i)*(1-k),.06+.05*i,0);R=eul(-90*k**.8,0,0)@rot('z',(-1)**i*(14+60*(1-k)))@rot('y',50*(1-k)*math.sin(k*9));L.append(put(revista(ti,c1,c2,nt,sd),p,0,.92,R))
        # a grande
        y=u-(g-.62);cd=min(1,max(0,y/.62));gr=revista('JOGOS','#8a2a2a','#c9a24a','2 DE 5',3,.10)
        fr=rampa(u,e('avisou')+.25,e('avisou')+.75)
        if y>0:
            if cd<1: L.append(put(gr,V(.1,mix([19],[7.0],cd**2)[0],2.6),0,2.7,eul(0,0,-6+10*(1-cd))))
            else: L.append(put(gr,V(.1,5.45+.12*math.exp(-(u-g)*7)*math.sin((u-g)*40),2.7),0,2.7,eul(-7,0,-4+1.2*math.exp(-(u-g)*5)*math.sin((u-g)*32))));L.append(poeirao((0,.1,3),u-g,40,3,.30,1.0,'#c9bfae',.4))
        ol=rampa(u,T_[1]-.2,T_[1]+.2);pr=rampa(u,g-.45,g-.15);cx=rampa(u,g,g+.12)
        po=dict(idle(t),head=(-18*(1-cx)*(1-.0),10*math.sin(t*3)*(1-cx),0),spine=(-4+4*cx,0,0),bob=-.0-.5*cx)
        if cx<.5: hd=(('R',(-1.5,8.4+.9*pr,1.5)),('L',(1.5,8.4+.9*pr,1.5)));kw=dict(hand=hd,maos='aberta')
        else: kw=dict(hand=(('R',(-1.55,8.6-2.5*0,1.1)),('L',(1.55,8.6,1.1))),maos='segurar')
        mv=V(0,3.7*fr,.6*fr);d,_=dk(po,mixe(mixe(expr('curioso'),expr('surpreso'),pr),expr('bravo',pal=.42,sorr=-.6),cx) if u<e('ficar') else expr('triste',angL=.3,angR=.3,pal=.45),tuple(mv),2,t,sem=('sword',),**kw);L.append(d)
        ps,fc=come(t,baixo=.75);p=bicho('porco',ps,fc,(3.5,0,5.6),-70,t,.86)[0];L.append(p)
        z=sm(u/b);return tela(J_(*L,static(ground('#5a4a44',70,40,31,.10,14)),fundo_rev()),mix((.6,7.6,24.5),(.2,8.0,22.5),z),mix((0,5.6,0),(0,5.7,0),z),46,'sala',[(5,13,14,.95,.84,.70,18),(-8,8,8,.42,.38,.55,12)],t=t,ext=20,shake=.5*math.exp(-(u-g)*7) if u>=g else 0)
    w=u-b;z=sm(w/(D-b))   # a pilha nao diminui
    v=morador('balconista',dict(vive('balconista',t),spine=(16,0,-4),head=(8,10,10+3*math.sin(t*1.4))),expr('vazio',pal=.55),(4.0,0,-2.7),-14,t,1.06,hand=('L',(.62,7.05,1.35)),maos={'L':'punho'})[0]
    px=-9.5+9.8*w*.95;cl=morador('jogador',walk(t*7.5,.9,head=(0,-24*rampa(w,.5,.9),0)),'neutro',(px,0,5.6),90,t,1.)[0] if px<11 else None;ps,fc=come(t);p=bicho('porco',ps,fc,(3.6,0,5.2),-34,t,.86)[0];rv=put(revista('NA TELA','#2f66b3','#ffd98a',None,1),(2.2,1.75,7.0),0,.44,eul(-10,34,20+5*math.sin(t*8.5)))
    pl=put(etiqueta('NOVO!',2.6,.62),(-2.4,3.05,1.62),0,1.25);return tela(cena_loja(t,15,v,None,(cl,p,rv,pl)),mix((-2.4,8.8,24),(-1.2,8.6,20.5),z),mix((0,7.8,0),(.2,7.8,0),z),50,'loja90',LUZL,t=t,ext=26,cen=(0,5,0))
@unico
def fundo_rev():
    m=M();box(m,(0,14,-16),(70,34,1),'x',srgb('#6a5c58'));[box(m,(x_,14,-15.4),(.5,34,.3),'x',srgb('#5a4d4a')) for x_ in range(-30,31,6)];return static(m)
# ---- 11. o dobro
@unico
def icone(qual):
    """desenho simples para dentro do balao de fala: espada, caveira ou interrogacao, no plano z=0, altura 1.3"""
    m=M()
    if qual=='espada': c=srgb('#33415f');R=rot('z',-42);box(m,R@V(0,.28,0),(.20,1.35,.10),'x',c,R);spike(m,R@V(0,.95,0),R@V(0,1.25,0),.10,'x',c,4,.5);box(m,R@V(0,-.44,0),(.66,.16,.14),'x',srgb('#a8742a'),R);box(m,R@V(0,-.76,0),(.13,.5,.12),'x',srgb('#6d4228'),R);return static(m)
    if qual=='caveira': caveira(m,(0,-.55,0),np.eye(3),.95);return static(m)
    return put(letras('!',1.2,.1,'#c23a2e'),(0,-.6,0))
def conta(nome,t,i,o,yaw,fala,face='alegre'):
    """quem conta a historia: golpe de espada no ar, com as duas maos. fala 0..1"""
    s=math.sin(t*7+i);h=((-.35,6.6+1.5*s,1.9-.4*s),(.35,6.2+1.5*s,1.9-.4*s));g=((-1.9,5.0,1.0),(1.9,5.0,1.0));po=vive(nome,t,i,spine=(4+7*s*fala,0,0),head=(-4,8*math.sin(t*3),0))
    return morador(nome,po,mixe(expr('curioso'),expr('feliz',ab=.25+.25*abs(math.sin(t*11))),fala),o,yaw,t,1.,k=i,hand=(('R',tuple(mix(g[0],h[0],fala))),('L',tuple(mix(g[1],h[1],fala)))),maos='punho')[0]
def s_dobro(u,D,t):
    e=em_('dobro');b=e('no')-.12
    if u<b:   # a historia passa de roda em roda, e a camera vai junto
        X=lambda k:13.*k;T_=[-.1,e('alguém')-.22,e('esse')+.10,e('outro')-.35];L=[patio_escola()];cx=float(rota([(T_[1]-.05,[0]),(T_[1]+.55,[1]),(T_[2]+.35,[1]),(T_[3]-.10,[2]),(T_[3]+.45,[2.35])],u)[0]);G_=[('aluno','aluna'),('aluna2','aluno2'),('jogador','prog5')]
        PESS=[('aluno',-2.1,0),('aluna',2.3,-.5),('aluno2',10.8,.2),('aluna2',15.2,-.4),('jogador',24.0,.2),('prog5',28.2,-.3)];fl=[(T_[0],T_[1]),(T_[1],T_[2]),(T_[2]-.0,T_[2]+.9),(T_[2]+.7,T_[3]+.2),(T_[3],D),(T_[3]+.5,D)]
        for i,(n,x_,z_) in enumerate(PESS):
            f=rampa(u,fl[i][0],fl[i][0]+.2)*(1-rampa(u,fl[i][1],fl[i][1]+.2));vira_=1 if i%2==0 else -1;yw=62*vira_
            if i in(1,3): yw=mix([-62],[70],rampa(u,fl[i][0]-.15,fl[i][0]+.15))[0]   # escuta de um lado, vira e conta para o outro
            corre_=0;L.append(conta(n,t,i,(x_,0,z_),yw,f))
            if f>.05: ic=icone(('espada','caveira','!')[i%3]);L.append(put(join(balao_fala(3.6,2.5,vira_),put(ic,(0,.05,.22))),(x_+.9*vira_,12.6+.15*math.sin(t*5+i),z_+.6),0,.95*f))
        ps=b_corre(u*2.3,.8,t);px=-3.0+13*cx*.98+ (1.6*math.sin(u*1.3));L.append(bicho('porco',ps,'feliz',(px,0,4.6),82,t,.85)[0])
        c=X(cx);return tela(J_(*L),(c+.4,8.0,23.0),(c,6.9,0),46,'dia',[(c+4,10,12,.7,.55,.4,16)],t=t,ext=26,cen=(c,4,-2))
    w=u-b;v0=e('vendeu')-.35;do=e('dobro')-.02;x=u-v0;z=sm(w/(D-b));n0=15;tira=max(0,min(n0,x/ (do-v0)*n0));res=int(math.ceil(n0-tira)) if x>0 else n0;sai={}   # a pilha some, e o caminhao traz outra maior
    for i in range(n0):
        y=(n0-tira)-i   # a caixa i sai quando a pilha chega nela
        if y<=0: k=min(1,-y/5.5);s_=-1 if i%2 else 1;sai[i]=(vaga(i)+V(s_*7.5*k,3.2*k-6.5*k*k,8.5*k),s_*120*k)
    sai={i:p for i,p in sai.items() if (n0-tira)-i>-5.5}
    n2=0
    su=rampa(w,.15,.5);vd=morador('balconista',dict(vive('balconista',t),spine=(-8*su,0,0),head=(-4,12*math.sin(t*9)*su*(x>0),0),bob=.25*abs(math.sin(t*9))*(0<x<1.4)),mixe(expr('curioso'),expr('surpreso',ab=.55),su),(4.0,0,-2.7),-12,t,1.06,hand=(('R',tuple(mix((-1.9,5.0,1.0),(-1.25,7.4,1.3),su))),('L',tuple(mix((1.9,5.0,1.0),(1.25,7.4,1.3),su)))),maos='aberta')[0]
    pe=[]   # gente de costas, pegando
    for i,(n,x_,z_) in enumerate((('aluno',-4.4,5.0),('jogador',-1.6,5.8),('aluna2',1.6,5.2),('aluno2',4.6,5.9))):
        k=rampa(w,.0+.06*i,.35+.06*i);ar=.5+.5*math.sin(t*13+i*1.9);o=(x_,.5*abs(math.sin(t*11+i))*(x>-.2),z_+5*(1-k));po=vive(n,t,i,spine=(8,0,0));pe.append(morador(n,po,'feliz',o,180,t,.92,k=i,hand=(('R',(-1.3,7.2+1.5*ar,2.0)),('L',(1.3,7.2+1.5*(1-ar),2.0))),maos='aberta')[0])
        if x>.35+.12*i: pe.append(put(_jogo_leve(),V(*o)+V((-1)**i*.9,8.6+1.2*ar,-1.3),10*i,.60))
    ps=b_corre(u*2.4,.85,t);bx=-8+5.2*max(0,u-do+.1);p,I_=bicho('porco',ps,'alegre',(bx,0,9.6),84,t,.95);pe+= [p,put(jogo_kf(),nb(I_,'cab',(0,2.2,2.9)),84,.62,rot('y',60)@rot('z',14))] if bx>-7.8 else []
    lt=[]
    for k,(dx,y0) in enumerate(((-1.5,0),)):
        y=u-do-.18
        if y>0: h=2.6*max(0,1-y/.16)**2;lt.append(put(pilha_jogos(15),(-3.3,4.28+h*3,-.55),0,.46));lt.append(put(pilha_jogos(15),(1.55,4.28+h*3,-.55),0,.46))
    q,l=loja_jogos();L=[q,l,put(pilha_jogos(res,5,sai),(-1.5,4.28,.1),0,.66) if res or sai else None,put(caixa_reg(),(6.6,4.28,.2)),vd,*pe,*lt]
    return tela(J_(*L),mix((-1.6,10.6,25),(-.4,10.2,22.5),z),mix((0,7.4,0),(0,7.5,0),z),50,'loja90',LUZL,t=t,ext=26,cen=(0,5,0),shake=.25*max(0,1-abs(u-do-.32)/.15))
# ---- 12. a espada feita de luz da lua
@unico
def espada_lua():
    """espadao de lamina larga, azul-esverdeada e acesa, com guarda dourada fina. Ponta para baixo na origem, cabo em y=8.6 a 11"""
    m=M();c=srgb('#58c8e8');c2=srgb('#c6fbff');Z=.16;P=lambda x,y,z:V(x,y,z)
    for s in(-1,1):
        for (y0,w0),(y1,w1) in zip(((0,.05),(1.3,.72),(7.2,.88)),((1.3,.72),(7.2,.88),(8.2,.62))): m.quad(P(s*w0,y0,0),P(s*w1,y1,0),P(s*w1*.35,y1,Z),P(s*w0*.35,y0,Z),c*(1.05 if s>0 else .85),'x');m.quad(P(s*w0,y0,0),P(s*w1,y1,0),P(s*w1*.35,y1,-Z),P(s*w0*.35,y0,-Z),c*.8,'x')
    for z in(Z,-Z): [m.quad(P(-w0*.35,y0,z),P(w0*.35,y0,z),P(w1*.35,y1,z),P(-w1*.35,y1,z),c2,'x') for (y0,w0),(y1,w1) in zip(((0,.05),(1.3,.72),(7.2,.88)),((1.3,.72),(7.2,.88),(8.2,.62)))]
    a=lum(static(m),1.05);m=M();g=srgb('#b8944a');box(m,(0,8.35,0),(3.1,.34,.42),'x',g,tap=(.9,.8));[spike(m,(s*1.45,8.35,0),(s*2.15,8.95,0),.24,'x',g,5,.5) for s in(-1,1)];lathe(m,[(8.5,.17),(10.7,.16)],'x',srgb('#2c3a52'),seg=7);[box(m,(0,8.8+.4*i,0),(.40,.10,.40),'x',srgb('#4a5f80')) for i in range(5)];lathe(m,[(10.6,.12),(10.9,.36),(11.2,.10)],'x',g,seg=8);return join(a,static(m))
CESP=V(0,1.55,0)   # a ponta entra nesta pedra
@unico
def pedra_esp():
    m=M();r=don.rng;lathe(m,[(-.4,3.0),(.7,2.7),(1.6,1.9),(2.25,1.0),(2.4,.3)],'x',srgb('#6c7078'),seg=9);[rock(m,(3.2*math.sin(a),0,3.0*math.cos(a)),s_,'#5c6068') for a,s_ in((.7,.7),(2.2,.9),(3.9,.6),(5.2,.8))];return static(m)
@unico
def ruina_f():
    """ruina com arcos, para a fogueira do segundo mundo"""
    m=M();r=don.rng;c=srgb('#7a7066')
    for s in(-1,1):
        for j in range(3): pillar(m,(s*(6.6+1.2*j),0,-8-8*j),15-3*j,1.4,'#756b62',s*(1+j));
    blocos(m,-16,-4.5,0,17,-24,c,4,None,(1.8,2.4),(2.6,4.4),.08);blocos(m,5,17,0,12,-24,c,6,None,(1.8,2.4),(2.6,4.4),.08);[rock(m,(x_,0,z),s_,'#5d564f') for x_,z,s_ in((-5,-4,1.2),(5.6,-5,1.5),(-7,3,1.),(7,4,.9))];return join(static(ground('#5f574e',80,40,14,.25,12)),static(m))
@unico
def cidade_g():
    """cidade gotica a noite: torres pontudas e janelas acesas em volta de um largo de pedra"""
    m,l=M(),M();r=don.rng
    for i in range(-6,7):
        for j in range(9): box(m,(i*2.6,-.15,8-j*2.6),(2.5,.3,2.5),'x',srgb('#4d4e5e')*r.uniform(.75,1.15))
    for k,(x_,z,w,h) in enumerate(((-9.5,-10,6,20),(9.5,-11,6.4,24),(-15,-19,7,30),(15,-20,7,27),(-4.6,-27,6,34),(5.2,-29,6.4,40),(0,-40,9,30),(-22,-28,9,26),(23,-30,9,30))):
        c=srgb('#3a3a4c')*r.uniform(.85,1.2);box(m,(x_,h/2,z),(w,h,w),'x',c);lathe(m,[(0,w*.74),(h*.32,.05)],'x',srgb('#262636'),(x_,h,z),rot('y',45),seg=4,cap=(1,1));[spike(m,(x_+s*w*.46,h,z+w*.46),(x_+s*w*.46,h+4.2,z+w*.46),.5,'x',srgb('#2c2c3c'),4,.6) for s in(-1,1)]
        for i in range(int(h/5)):
            for s in(-1,1):
                if r.random()<.62: x0=x_+s*w*.22;y=3.5+4.6*i;zz=z+w/2+.06;l.quad(V(x0-.45,y,zz),V(x0+.45,y,zz),V(x0+.45,y+1.7,zz),V(x0-.45,y+1.7,zz),srgb('#ffb04a'),'x');l.tri(V(x0-.45,y+1.7,zz),V(x0+.45,y+1.7,zz),V(x0,y+2.5,zz),srgb('#ffb04a'),'x')
    for s in(-1,1): lathe(m,[(0,.35),(6.4,.14)],'x',srgb('#22222e'),(s*6.2,0,-3.5),seg=6);box(l,(s*6.2,6.9,-3.5),(.7,1.0,.7),'x',srgb('#ffb04a'))
    return join(static(m),lum(static(l),1.15))
@unico
def campo_ouro():
    g=static(ground('#b08f3c',120,56,23,.3,14));m=M();r=don.rng
    for i in range(420): a=r.uniform(0,6.28);R=3.6+34*r.random()**.7;x_,z=R*math.sin(a),R*math.cos(a);h=r.uniform(.7,1.9);[spike(m,(x_+.22*k,0,z),(x_+.22*k+r.uniform(-.3,.5),h,z),.13,'x',srgb(('#d8b04a','#c99a38','#e8c86a')[i%3]),3,.4) for k in range(2)]
    for x_,z,s_ in((-15,-24,2.),(17,-28,2.3),(-24,-40,2.6)): arvore(m,(x_,0,z),s_,'#d09a30',int(abs(x_)))
    return join(g,static(m),put(arvore_ouro(),(0,-2,-70),0,8.5))
G.update(gotica=dict(sun=(-.35,.65,-.5),sunc=(.42,.46,.72,.8),amb=((.045,.045,.07),(.11,.12,.19)),fog=((.10,.095,.15),.013,(.03,.03,.065),.95),expo=1.35,bloom=.6),
 dourado=dict(sun=(.25,.55,-.75),sunc=(1.35,1.0,.50,1.),amb=((.17,.13,.08),(.32,.27,.20)),fog=((.95,.68,.30),.0085,(.48,.38,.24),.95),expo=1.05,bloom=.5))
def espada_acesa(t,sobe=0.,balanca_=0.):
    return put(espada_lua(),CESP+V(0,sobe,0),0,1.,rot('z',balanca_)),motes(t,46,CESP+V(0,5,0),(3.2,9,3.2),9,'#9ae8ff',.05,1.0,2.6)
LUZE=lambda t,k=1.:(0,7.0,2.2,.36*k*(1+.08*math.sin(t*3)),1.15*k*(1+.08*math.sin(t*3)),1.65*k*(1+.08*math.sin(t*3)),8.5)
def s_espada_da_lua(u,D,t):
    e=em_('espada-da-lua');C_=[e('dark')-.32,e('em',2)-.02,e('em',3)-.02,e('é')-.10];i=sum(u>=c for c in C_);t0=([0]+C_)[i];w=u-t0;dur=([*C_,D][i])-t0;z=sm(w/dur);cb=CESP+V(0,9.7,0);L=[pedra_esp()];F=[LUZE(t)];kick=max(0,1-w/.22)**2 if i else 0
    fz=math.sin(t*26)*.05;ps,fc=come(t,baixo=.85)
    mao2=lambda po,o,yaw,h=(9.9,9.2):(('R',no_tronco(po,(0+.05,CESP[1]+h[0],.16),o,yaw)),('L',no_tronco(po,(-.05,CESP[1]+h[1],.16),o,yaw)))
    if i==0:   # masmorra: ele chega, ve a luz e tenta puxar
        ch=rampa(u,.1,1.5);pg=rampa(u,e('luz')-.1,e('luz')+.35);fo=rampa(u,e('nunca')-.2,e('nunca')+.1);o=mix((5.8,0,3.6),(2.75,1.7,.9),ch);yw=mix([-50],[-84],ch)[0]
        po=pm(walk(u*8.2,1.) if ch<.98 else idle(t),dict(idle(t),spine=(10-20*fo+2*fz*20*fo,0,0),head=(-16,0,4*fz*20*fo),bob=-.3,thighL=(-34,0,8),shinL=(26,0,0),thighR=(16,0,-8),shinR=(14,0,0)),pg if ch>.6 else 0)
        kw=dict(hand=mao2(po,o,yw),maos='punho') if pg>.4 else {};d,_=dk(po,mixe(expr('surpreso'),expr('bravo',pal=.6,sorr=-.7),fo),tuple(o),yw,t,sem=('sword',),**kw);sp,mo=espada_acesa(t,0,1.2*fz*20*fo*.4);L+=[put(masmorra(),(0,0,-8)),d,sp,mo,bicho('porco',ps,fc,(-3.4,0,4.0),40,t,.82)[0],put(prato(cheio=.7),(-2.2,0,5.4))];mood='kf';F.append((5,9,12,.75,.6,.45,14))
        return tela(J_(*L),mix((-2.2,7.0,26.0),(.4,7.6,21.4),sm(u/3.)),mix((0,7.0,0),(.5,6.5,0),sm(u/3.)),47,mood,F,t=t,ext=22,shake=.03*fo)
    if i==1:   # ruina com fogueira: de frente, com o pe na pedra
        o=V(.0,1.7,-1.75);po=dict(idle(t),spine=(26+3*fz*20,0,0),head=(-20,0,0),bob=-1.2,thighL=(-70,0,20),shinL=(80,0,0),thighR=(-70,0,-20),shinR=(80,0,0));d,_=dk(po,expr('dor',pal=.75),tuple(o),0,t,sem=('sword',),hand=mao2(po,o,0),maos='punho',wind=.3)
        L+=[ruina_f(),put(fogueira(t),V(4.0,0,3.4)-V(*BF)),d,bicho('porco',ps,fc,(-2.75,0,3.5),34,t,.80)[0],put(prato(cheio=.7),(-1.75,0,5.0))];mood='forno';F+=[(4.0,3.0,4.0,3.0*(1+.12*math.sin(t*11)),1.35,.42,7)]
    elif i==2:   # cidade gotica: de cabeca para baixo no cabo
        o=V(0,1.4,0);po=dict(idle(0),armL=(-170,0,8),armR=(-170,0,-8),thighL=(18+14*math.sin(t*9),0,8),thighR=(-14-14*math.sin(t*9),0,-8),shinL=(40,0,0),shinR=(30,0,0),head=(-6,0,0));ro=180.;p,mv=no_ar(po,(0,CESP[1]+15.2,.3),(0,0,ro+5*math.sin(t*6)),0);d=posed(p,expr('medo'),tuple(mv),0,t=t,sem=('sword',),wind=.2,maos='punho',fala=False)
        L+=[cidade_g(),d[:3],bicho('porco',ps,fc,(-2.75,0,3.5),34,t,.80)[0],put(prato(cheio=.7),(-1.75,0,5.0)),moon((-26,62,-170),13,2.2)];mood='gotica';F.append((5,9,12,.7,.55,.5,14))
    elif i==3:   # campo dourado: puxa com corda, de costas para ela
        o=V(3.6,0,-.6);po=dict(stance(1.),spine=(26+2*fz*20,0,0),head=(-6,0,0));q_=no_tronco(po,(4.2,6.2,1.9),o,68);d,_=dk(po,expr('bravo',pal=.55),tuple(o),46,t,sem=('sword',),hand=(('R',(-.55,6.2,1.6)),('L',(.55,5.7,1.6))),maos='punho',wind=.7);m_=M();a_=CESP+V(.15,8.95,0);b_=V(4.1,6.0,.2);box(m_,(a_+b_)/2,(.16,np.linalg.norm(b_-a_),.16),'x',srgb('#c9a56a'),align(V(0,1,0),b_-a_))
        L+=[campo_ouro(),d,static(m_),bicho('porco',ps,fc,(-2.75,0,3.5),34,t,.80)[0],put(prato(cheio=.7),(-1.75,0,5.0))];mood='dourado';F.append((5,9,12,.5,.4,.3,14))
    else:   # ele desiste e senta; a luz escreve uma assinatura no ar
        x=u-e('assinatura');o=V(3.6,0,2.6);po=dict(sitp(t),head=(-14,-34,0));d,_=dk(po,mixe(expr('dor',pal=.7),expr('feliz',pal=.2),rampa(w,.15,.5)),tuple(o),16,t,sem=('sword',),wind=.3);L+=[campo_ouro(),d,bicho('porco',ps,fc,(-2.75,0,3.5),34,t,.80)[0],put(prato(cheio=.7),(-1.75,0,5.0)),assina(x/.85)];mood='dourado';F.append((5,9,12,.5,.4,.3,14))
    sp,mo=espada_acesa(t,0,(1.0*fz*20*.5 if i<4 else 0));L+=[sp,mo]
    return tela(J_(*L),V(.3-.3*z,7.6,22.5-1.1*z-2.0*kick),V(.4,6.5 if i!=2 else 8.2,0),47+(6 if i==2 else 0),mood,F,t=t,ext=26,shake=.02*(i<4))
def assina(k):
    """assinatura de luz (rabisco nosso) que se escreve no ar. k 0..1"""
    if k<=0: return None
    k=min(1,k);n=150;P=[]
    for i in range(int(n*k)+1): a=i/n;x_=-4.3+8.6*a;am=1.15*(1-a)**.7+.18;P.append(V(x_+.62*math.sin(a*44)*(.4+am*.5),6.6+am*math.sin(a*44+1.4)+.9*(a<.09)*(1-a/.09)-.5*a,3.4) if a<.80 else V(4.3-8.2*(a-.8)/.2*1.0+1.6*0,5.5+.35*math.sin((a-.8)*9),3.4))
    m=M()
    for a,b in zip(P,P[1:]): d=b-a;L=np.linalg.norm(d);L>1e-4 and box(m,(a+b)/2,(.11,L+.05,.06),'x',srgb('#9af0ff'),align(V(0,1,0),d))
    return lum(static(m),1.7) if m.t else None
# ---- 13. a porta que abriu
XD=lambda i:7.2*i
@unico
def corredor_p():
    """parede com quatro portas (a ultima, em x=21.6, vazada) e a sala atras dela"""
    m=M();c=srgb('#b8ab94');r=don.rng;box(m,(8,-.2,8),(80,.4,24),'x',srgb('#5b5f68'));[box(m,(x_,.02,8),(.08,.03,24),'x',srgb('#4d515a')) for x_ in np.arange(-24,44,3)]
    xs=[-20,*[v for i in range(4) for v in(XD(i)-2.4,XD(i)+2.4)],44]
    for a,b in zip(xs[::2],xs[1::2]): box(m,((a+b)/2,9,-.6),(b-a,18,1.0),'x',c)
    for i in range(4): box(m,(XD(i),13.9,-.6),(4.8,8.2,1.0),'x',c);[box(m,(XD(i)+s*2.35,4.9,.02),(.34,9.8,.5),'x',srgb('#6d5a48')) for s in(-1,1)];box(m,(XD(i),9.75,.02),(5.0,.36,.5),'x',srgb('#6d5a48'))
    for a,b in zip(xs[::2],xs[1::2]): box(m,((a+b)/2,.6,-.05),(b-a,1.2,.16),'x',srgb('#7d7466'))
    x=XD(3);box(m,(x,-.2,-7.4),(17,.4,12.6),'x',srgb('#7a5a40'));box(m,(x,9,-13.4),(17,18.4,.6),'x',srgb('#c79a62'));[box(m,(x+s*8.4,9,-7.2),(.6,18.4,12.6),'x',srgb('#a87f52')) for s in(-1,1)];return static(m)
def placa_exp(cai_=0.): return put(etiqueta('EXPERIÊNCIA?',3.7,.42),(0,0,0),0,1.)
def pessoa(t,pose,o,yaw,s=1.,cor='#0d0c14',mochila=True,**k):
    """a sombra de alguem de verdade, sem rosto: so o contorno, com mochila"""
    q,I_=morador('jogador',pose,'neutro',(0,0,0),yaw,t,1.,**k);L=[(q[0],np.tile(srgb(cor),(len(q[2]),1)),np.full(len(q[2]),.001))]
    if mochila: R,b=I_['W']['spine'];m=M();box(m,(0,5.5,-1.45),(1.9,2.4,1.2),'x',srgb(cor)*1.5);box(m,(0,5.0,-2.15),(1.4,1.2,.5),'x',srgb(cor)*1.9);b_=static(m);L.append((b_[0]@R.T+b,b_[1],np.full(len(b_[2]),.001)))
    r=join(*L);return (r[0]*s+V(*o),r[1],r[2]),I_
G.update(corredor_=dict(sun=(.25,.75,.6),sunc=(.40,.40,.46,.55),amb=((.07,.07,.08),(.15,.155,.18)),fog=((.12,.12,.15),.008,(.07,.07,.09),.9),expo=1.25,bloom=.55))
def chamas_parede(t,k,x0,z,w=13.,h=9.,n=26,y0=0.):
    """fogo pintado na parede: linguas acesas do chao para cima. k 0..1: altura"""
    if k<.02: return None
    m=M();r=np.random.default_rng(6)
    for j,(c,f,e) in enumerate((('#c8401a',1.,0),('#ff8a2a',.70,.03),('#ffd76a',.40,.06))):
        for i in range(n):
            x_=x0-w/2+w*(i+.5)/n;v=.55+.45*math.sin(i*1.9+j)+.22*math.sin(t*9+i*2.7+j)+.12*math.sin(t*17+i);bd=1-.55*abs((x_-x0)/(w/2))**2;hh=max(.2,h*f*k*v*bd);b=w/n*(1.55-.2*j);m.tri(V(x_-b,y0,z+e),V(x_+b,y0,z+e),V(x_+.35*math.sin(t*7+i),y0+hh,z+e),srgb(c)*(.94+.12*((i*7)%5)/4),'x')
    return lum(static(m),1.0)
def s_porta_aberta(u,D,t):
    e=em_('porta-aberta');ab_=e('abriu')-.05;c2=e('o')-.14;c3=e('foi')-.10;c4=e('hoje')-.22;x3=XD(3);L=[corredor_p()]
    if u<c2:   # bate em todas; a ultima abre, e e o porquinho que empurra
        ab=rampa(u,ab_-.12,ab_+.45);ang=-112*ab
        for i in range(4):
            tr=.10*math.exp(-((u-[.12,.55,.98,1.40][i])%9)*9)*math.sin(u*90) if i<3 else 0
            f=porta_firma(('#5d6b7e','#6b5d7e','#5d7e70','#8a5a44')[i]);f=xf(f,rot('y',-ang),(0,0,0),V(-2.2,0,0)) if i==3 else f;L.append(put(f,V(XD(i),0,-.35+tr)))
            if i<3: L.append(put(placa_exp(),(XD(i),7.4,.05+tr)))
        cai_p=u-e('nunca')+.05;pq=rampa(u,ab_+.35,ab_+1.0)
        if cai_p<0: L.append(put(placa_exp(),(x3,11.75,.45),0,1.1))   # a ultima placa esta em cima da porta
        else: k=min(1,cai_p/.42);L.append(put(placa_exp(),(x3+.75*k,mix([11.75],[2.05],k*k)[0],.45+3.3*k),0,1.1,rot('z',-14*k)@rot('x',-14*k)))
        px=float(rota([(.0,[-3.4]),(.10,[-2.7]),(.26,[-2.7]),(.50,[XD(1)-2.7]),(.68,[XD(1)-2.7]),(.92,[XD(2)-2.7]),(1.10,[XD(2)-2.7]),(1.42,[x3-3.5]),(1.6,[x3-3.5])],u)[0]);an=abs(px-float(rota([(.0,[-3.4]),(.10,[-2.7]),(.26,[-2.7]),(.50,[XD(1)-2.7]),(.68,[XD(1)-2.7]),(.92,[XD(2)-2.7]),(1.10,[XD(2)-2.7]),(1.42,[x3-3.5]),(1.6,[x3-3.5])],u-.03)[0]))>.02
        if an: po=walk(u*17,1.2);hd=None;yw=88
        else: kn=.4*abs(math.sin(u*26));po=dict(idle(t),head=(-4 if u<ab_ else 2+8*rampa(u,ab_+.7,ab_+1.1),0,0));yw=150 if u<1.5 else mix([150],[118],rampa(u,1.5,2.0))[0];hd=('R',(-.6,7.2,1.6+kn)) if u<1.2 else None
        ps_,_=pessoa(t,po,(px,0,3.4),yw,1.,hand=hd,maos='punho');L.append(ps_)
        co=u>e('nunca')+.42;ps,fc=(b_corre(u*2.2,.55,t),'neutro') if 0<pq<1 else come(t,baixo=.7*rampa(u,e('nunca')+.4,e('nunca')+.7) if co else 0.)
        if not co and pq>=1: ps,fc=b_pe(t,cab=(-14,-20,0)),'atento'
        pp=V(x3+.6+.5*pq,0,-3.0+3.9*pq);L.append(bicho('porco',ps,fc,tuple(pp),mix([10],[24],pq)[0],t,.95)[0]) if u>ab_-.3 else None
        cx=float(rota([(.0,[1.2]),(.28,[1.6]),(1.45,[x3-1.4]),(ab_+.2,[x3-1.1]),(c2,[x3-.9])],u)[0]);z=sm((u-ab_)/(c2-ab_));dz=float(rota([(.0,[19.5]),(1.4,[19.5]),(c2,[16.8])],u)[0])
        return tela(J_(*L),(cx+.3,7.0,dz+1.5),(cx,6.4,0),46,'corredor_',[(x3,6.5,-3.2,2.6*ab,1.7*ab,.75*ab,9),(x3-.4,4,2.6,1.1*ab,.7*ab,.3*ab,7),(cx+4,13,10,.55,.52,.50,16)],luz=[([(x3-2.1,.05,.6),(x3+2.1,.05,.6),(x3+3.6,.05,7.5),(x3-3.6,.05,7.5)],(1,.72,.38),.22*ab,26)],t=t,ext=24,cen=(cx,4,0))
    fo=rampa(u,e('dark')-.15,e('dark')+.55);ZP_=-13.05;LSB=V(x3,5.5,14.)
    if u<c4:   # ele entra, e a parede atras dele acende
        w=u-c2;z=sm(w/(c4-c2));an=1-rampa(w,1.35,1.6);pz=mix([1.0],[-6.6],min(1,w/1.6))[0];po=pm(idle(t,head=(-6,0,0)),walk(w*8.5,1.),an);vr=rampa(u,c3,c3+.45);yw=180+ -168*vr
        eg=rampa(u,e('dark')-.05,e('dark')+.35);hd=('R',tuple(mix((-1.9,5.0,1.0),(-1.75,9.4,.4),eg))) if eg>.02 else None
        q,I_=pessoa(t,po,(x3-.3,0,pz),yw,1.,mochila=vr<.5,hand=hd,maos={'R':'punho'});L.append(q)
        if eg>.05: c_,_=palma(I_['W'],'R',.1);L.append(put(lum(tint(espadao(),'#0d0c14',1.),.001),c_+V(x3-.3,0,pz),0,.62*eg,rot('z',12)))
        L.append(chamas_parede(t,fo,x3,ZP_,15.,12.5));L.append(put(xf(porta_firma('#8a5a44'),rot('y',112),(0,0,0),V(-2.2,0,0)),(x3,0,-.35)))
        ps,fc=come(t);L.append(bicho('porco',ps,fc,(x3+3.2,0,-8.0),-26,t,.9)[0]);L.append(put(prato(cheio=.6),(x3+2.3,0,-5.6)))
        L.append(motes(t,int(70*fo)+1,(x3,7,-10),(13,13,4),5,'#ffb050',.07,2.4,2.6))
        return tela(J_(*L),mix((x3+.2,7.0,11.0),(x3,6.4,4.6),z),mix((x3,6.2,-8),(x3,6.4,-12),z),mix(48,56,z),'corredor_',[(x3,7,-8.6,1.3+1.6*fo,.95+.55*fo,.55-.05*fo,11),(x3,3,-11,1.6*fo,.7*fo,.2*fo,8)],t=t,ext=20,cen=(x3,4,-6))
    w=u-c4;z=sm(w/(D-c4));m=M();box(m,(x3,4.0,-6.0),(9.6,.5,3.4),'x',srgb('#5a3520'));box(m,(x3,2.0,-4.7),(9.0,3.9,.3),'x',srgb('#6d4228'));box(m,(x3,2.0,-4.5),(7.6,2.9,.1),'x',srgb('#7d4e30'));L.append(static(m))
    po=dict(sitp(t),bob=-1.0,spine=(2,0,0),head=(-2,8*math.sin(t*.9),0));q,I_=pessoa(t,po,(x3,1.2,-8.4),0,1.,mochila=False,hand=(('R',(-.5,5.35,1.95)),('L',(.5,5.35,1.95))),maos='punho');L+=[q,put(poltrona('#7a3428'),(x3,-1.2,-9.9),0,1.0)]
    ch=rampa(u,e('presidente')-.10,e('presidente')+.12);L.append(put(etiqueta('PRESIDENTE',4.4,.62),(x3,12.35+4.*(1-ch)**2,-8.4),0,1.45,rot('z',5*math.exp(-3*max(0,u-e('presidente')))*math.sin(9*u))));L.append(chamas_parede(t,1.,x3,ZP_,15.,12.5))
    ps,fc=come(t);bn=bicho('porco',ps,fc,(x3+3.1,4.25,-6.0),-24,t,.70)[0];L+=[bn,put(prato(cheio=.7),(x3+2.4,4.25,-4.85),0,.55),motes(t,70,(x3,7,-10),(13,13,4),5,'#ffb050',.07,2.4,2.6)]
    return tela(J_(*L),mix((x3+.6,7.4,8.6),(x3+.2,7.3,6.0),z),(x3,5.6,-9),52,'corredor_',[(x3,8,-2.0,1.7,1.15,.62,12),(x3,3,-11,1.5,.7,.2,8)],t=t,ext=20,cen=(x3,4,-6))
# ---- 14. eles ja viviam assim: usa a fogueira, com o porquinho, o capacete, o disquete e a revista
def com_fogo(s,q,F):
    u,t=s.u,s.t;e=em_(s.nome);br=lambda p,n=0:max(0,1-abs(u-e(p,n)-.18)/.55);L=[];c_=q[0].mean(1);dd=c_[:,::2]-np.array([1.,.6]);g=~((np.hypot(dd[:,0],dd[:,1])>8.5)&(dd[:,1]>2)&(c_[:,1]>.9));q=(q[0][g],q[1][g],q[2][g]);b1,b2,b3=br('moto'),br('projeto'),br('crítica')
    pg,_=bicho('porco',b_dorme(t),'dormindo',(-3.6,0,1.35),48,t,.92);L.append(pg)
    L.append(put(capacete(),(3.75,1.05,-.9),-40,.98,rot('y',30)@rot('z',-9)));L.append(put(revista('JOGOS','#8a2a2a','#c9a24a','2 DE 5',3),(1.2,.28,5.4),0,.62,rot('y',24)@rot('x',-82)));L.append(put(desenho_robo(),(4.7,.24,4.9),0,.52,rot('y',-16)@rot('x',-84)))
    return J_(q,*L),[*F,(4.2,2.6,1.0,1.5*b1,1.1*b1,.7*b1,3.4),(4.4,2.2,5.6,1.4*b2,1.1*b2,.8*b2,3.0),(1.2,2.2,6.0,1.4*b3,1.1*b3,.8*b3,3.0)]
# ---- 15. quem matou. Termina na pose, na camera e na luz do primeiro quadro
def sombra_lamina(q,p0,d,larg,k,sol=(.30,.80,.52)):
    """escurece o que fica na sombra de uma lamina invisivel que passa por p0 na direcao d (no plano da camera). larg: metade da largura; k: forca"""
    if k<=0 or larg<=.02: return q
    c=q[0].mean(1);s_=V(*sol)/np.linalg.norm(V(*sol));c=c-s_*(c[:,1:2]/s_[1]);d=V(*d)/np.linalg.norm(V(*d));r_=c-V(*p0);n=np.cross(d,V(0,1,0));n/=np.linalg.norm(n);x_=np.abs(r_@n);h=np.clip((larg-x_)/.35+.5,0,1)[:,None]*k;return q[0],q[1]*(1-.80*h),q[2]
def s_quem_matou(u,D,t):
    e=em_('quem-matou');vj=e('quer')-.05;c=e('saber')+.10;base=chao_ds()
    if u<c:   # os dois olhando para nos; a sombra da lamina cobre os dois, e so o porquinho percebe
        ap=rampa(u,e('escreve')-.05,e('escreve')+.25)*(1-rampa(u,e('o')-.25,e('o')+.05));z=sm(u/c);so=rampa(u,e('o')-.10,e('porquinho')+.55);po=dict(sitp(t),bob=-2.95,spine=(4,0,0),head=(2,-8+7*math.sin(t*.9),3),thighL=(-82,0,15),thighR=(-82,0,-15));o=V(-.2,0,0)
        hd=(('R',tuple(mix((-.95,4.75,1.75),(-1.85,5.0+.25*math.sin(t*12)*ap,2.4),ap))),('L',(.95,4.55,1.9)));d,W=dk(po,mixe(expr('curioso'),expr('ironico'),rampa(u,e('escreve'),e('escreve')+.3)) if u<e('o') else expr('feliz'),tuple(o),0,t,sem=('sword',),wind=.12,hand=hd,maos={'R':('segurar','apontar',ap),'L':'segurar'},pulso={'R':((0,-1,.25),(0,0,-1))} if ap>.5 else None)
        su=rampa(u,vj-.30,vj);ps=b_colo(t,cab=(8-34*su,5+8*math.sin(t*.8)*(1-su),6*math.sin(t*1.2)));fc='neutro' if su<.4 else 'medo'
        if u<vj-.35: m_,f_=come(t,pose=b_colo(t));ps,fc=m_,f_
        pc=V(0,1.55,2.5);L=[base,d,bicho('porco',ps,fc,tuple(pc),0,t,.80)[0]]
        q=sombra_lamina(J_(*L),(3.0-3.0*so,0,3.0),(.10,0,1),3.1*so+.01,so);lz=1-.55*so
        return tela(q,mix((.5,6.0,20.0),(.2,5.7,17.4),z),mix((0,3.5,0),(0,3.7,0),z),42,'golpe_',[(-4,9,12,2.0*lz,1.4*lz,.85*lz,14),(6,8,9,.9*lz,.6*lz,.4*lz,11)],t=t,ext=22,cen=(0,4,0))
    w=u-c;k=rampa(w,.0,D-c-.12);uu=HIT*(1-k)**1.0*.55;q,I_=golpe_cav(uu,t);L=[base,q,*[put(x,(0,0,3.0)) for x,_ in _LDS()]]   # emenda
    kj=w/.78;p0,p1=V(-.4,2.4,2.6),V(8.6,0,5.4)
    if kj<1.25: kk=min(1.25,kj);L.append(bicho('porco',b_salto(min(1,kk),t),'medo',tuple(mix(p0,p1,kk)+V(0,5.2*4*.25*max(0,kk*(1-kk))*4*.5,0)),74,t,.92)[0])
    en=rampa(w,.12,.55);a=dict(sitp(t),bob=-2.95,head=(-20,30*rampa(w,.05,.2),0));b=ENC(t);po=pm(a,b,en);d,_=dk(po,expr('surpreso') if en<.55 else 'dor',tuple(mix((-.9,0,.6),(-2.3,0,-.4),en)),6*en,t,sem=('sword',),fala=False,wind=.1,hand=(('R',tuple(mix((-1.6,6.0,1.9),(-1.62,8.95,.55),en))),('L',tuple(mix((1.6,6.0,1.9),(1.62,8.95,.55),en)))),maos='aberta',pulso={'R':((.35,1,.1),(.8,0,.3)),'L':((-.35,1,.1),(-.8,0,.3))} if en>.5 else None);L.append(d)
    return tela(J_(*L),*CAMG,'golpe_',LUZ1(t),t=t,ext=30,cen=(0,7,-3),v=.42)
SC={'porco':s_porco,'zero-dragao':s_zero_dragao,'fazenda':s_fazenda,'moto':s_moto,'envelope':s_envelope,'horas-vagas':usa('escritorio',ganhava='programa',nunca='escondido',com=com_robo),'robo':s_robo,'outra-vez':s_outra_vez,'primeiro-jogo':s_primeiro_jogo,'revistas':s_revistas,'dobro':s_dobro,'espada-da-lua':s_espada_da_lua,'porta-aberta':s_porta_aberta,'ja-viviam':usa('fogueira',com=com_fogo,perto=.70),'quem-matou':s_quem_matou}
EMO={'porco':'dor ironico','zero-dragao':'ironico curioso ironico ironico ironico','fazenda':'curioso feliz confiante','moto':'curioso serio','envelope':'triste serio','horas-vagas':'serio curioso','robo':'surpreso medo triste ironico','outra-vez':'surpreso determinado determinado','primeiro-jogo':'curioso serio ironico','revistas':'curioso triste','dobro':'feliz feliz surpreso',
 'espada-da-lua':'surpreso bravo bravo sereno','porta-aberta':'serio serio confiante confiante','ja-viviam':'curioso confiante serio serio confiante sereno sereno','quem-matou':'curioso curioso ironico feliz'}
CLARO=(255,240,214)
def titulos(a,name,u,D,t):
    if name=='dobro' and u>em(name,'dobro')-.04: return np.clip(bate(a.astype(np.float32),'O DOBRO',250,150,u-em(name,'dobro')+.04,CLARO),0,255).astype(np.uint8)
    return a
# ---- para o catalogo planos/: o que cada cena mostra e o que cada palavra dispara
DESC={
 'porco':'Um cavaleiro sombrio gigante desce a espada na direção da câmera, e DARK SOULS racha no chão. Um porquinho sai da poeira. O cavaleiro larga a espada, se abaixa, serve ração num pratinho e faz carinho, enquanto o Donecker abre um olho só.',
 'zero-dragao':'Num escritório dos anos 80, o nome é digitado num computador de tubo. Oito computadores, um por ano, zeram juntos. Ele procura jogo atrás do monitor, embaixo da mesa e na gaveta, e só acha o porquinho comendo um disquete.',
 'fazenda':'Ele aperta uma tecla, e a ração cai certinha na frente de cada porquinho da fila. Ele ergue a pá, e a sombra dele no celeiro é a de um guerreiro. No fim, um porquinho para de comer e olha para nós.',
 'moto':'Estrada à noite, 1986 pintado no asfalto. A moto cresce, passa pela câmera e sai do quadro. Barulho longe, silêncio, e um capacete vem rolando até parar. A batida não aparece.',
 'envelope':'Quarto de hospital contado pela sombra na parede: alguém de perna para cima recebe um envelope, e a sombra vira um prédio com as janelas acesas.',
 'horas-vagas':'A cena `escritorio`, com o porquinho embaixo da mesa. No fim ele sobe na mesa com o desenho de um robô na boca.',
 'robo':'A câmera entra na tela: um robô gigante anda num labirinto, e a imagem engasga. De fora, o computador treme, solta fumaça e apaga. A tela volta com VOCÊ MORREU, ele tira o chapéu, e o porquinho para de mastigar.',
 'outra-vez':'A luz desce sobre um videogame cinza, com todos em volta. Eles levantam e arregaçam as mangas. Dias e noites passam sobre dez mesas, as folhas do calendário voam, e a estante de jogos lançados está vazia, só com o porquinho dormindo.',
 'primeiro-jogo':'O porquinho pula casa por casa num calendário, do dia 3 ao 16. A caixa do jogo abre, e entramos no corredor escuro com uma tocha. Um esqueleto cai na cara da câmera e dá de ombros. No sofá, com o controle na mão, ele olha para nós de lado.',
 'revistas':'Revistas caem com a nota carimbada. A última, 2 DE 5, é maior que ele. Na loja, a pilha de caixas não diminui, e o porquinho come uma revista.',
 'dobro':'No pátio da escola, um conta para o outro com as mãos, e a câmera segue a história de roda em roda. Na loja, a pilha some tão rápido que a vendedora leva um susto. O DOBRO.',
 'espada-da-lua':'Uma espada de luz fincada na pedra. O mundo troca em volta dela a cada nome (masmorra, ruína com fogueira, cidade gótica, campo dourado) e ele tenta puxar de um jeito diferente em cada um. No fim, a luz escreve uma assinatura.',
 'porta-aberta':'Uma sombra de mochila bate em três portas com a placa EXPERIÊNCIA?. A última se abre, e é o porquinho. A sombra entra, levanta uma espada e a parede acende como fogueira. Hoje, a mesma sombra está sentada na mesa do presidente.',
 'ja-viviam':'A cena `fogueira`, com o porquinho dormindo ao lado, o capacete da moto do outro lado do fogo, o desenho do robô e a revista no chão. Cada um brilha quando é citado.',
 'quem-matou':'Ele com o porquinho no colo, os dois olhando para a câmera. A sombra de uma lâmina cobre os dois, só o porquinho percebe e pula, e o vídeo emenda no golpe do gancho.'}
MOMENTO={
 'porco':dict(comida='começa a servir a ração',pelo='corte: o carinho, e ele abre um olho'),
 'zero-dragao':dict(fromsoftware='o nome termina de ser digitado',e='corte: os oito computadores',primeiros='as telas acendem, um ano de cada vez',nenhum='todas viram JOGOS: 0',só='corte: ele espia atrás do monitor',empresa='corte: embaixo da mesa',zero='corte: dentro da gaveta',zero_1='corte: esquenta as mãos na tela'),
 'fazenda':dict(fazenda='aperta a tecla',ele='corte: a ração cai em cada prato',imagina='corte: ele se orgulha',o='abaixa os braços',estúdio='ergue a pá',mais='a pá chega em cima',cruel='a sombra vira guerreiro',garantindo='corte: o jantar',porquinho='levanta a cabeça e olha para nós, mastigando'),
 'moto':dict(em='corte: a estrada de frente, 1986 no asfalto',sofre='a moto passa pela câmera e sai do quadro'),
 'envelope':dict(e_2='corte: perto da sombra',dinheiro='a mão entrega o envelope',ele_1='corte: a sombra começa a virar prédio',esperava='o prédio fica pronto',abriu='as janelas acendem'),
 'horas-vagas':dict(equipe='o porquinho sai de baixo da mesa',fazer='ele fica contente',jogo='o desenho do robô à vista'),
 'robo':dict(loucura='corte: dentro da tela',debaixo='a imagem começa a engasgar',só='corte: o computador treme e solta fumaça',rodar='ele apaga',o_1='corte: o luto',morreu='ele tira o chapéu',foi='a tela volta em vermelho',morte='VOCÊ MORREU',primeira='o porquinho para de mastigar'),
 'outra-vez':dict(novo='a luz termina de descer',e='a câmera desce para a altura deles',levantam='todos levantam',tentam='arregaçam as mangas',umas='corte: dez mesas, dia e noite',menos='as folhas do calendário voam',meses='a última folha',nenhum='corte: a estante vazia',lançado='só o som: o porquinho ronca dormindo',na='ele olha para nós'),
 'primeiro-jogo':dict(treze='o porquinho começa a pular',playstation='chega ao dia 16 e cai a caixa',sai='corte: a caixa do jogo abre',um='corte: o corredor, pelos olhos do jogador',cheio='olhos acendem no fundo',coisa='mais olhos',querendo='alguma coisa se mexe',matar='o esqueleto cai na cara',ninguém='ele dá de ombros',te_2='corte: o sofá',alguma='olha para nós de lado'),
 'revistas':dict(cinco='a revista gigante bate no chão',avisou='ele sobe atrás dela',ficar='o rosto dele aparece por cima',e_1='corte: a pilha que não diminui'),
 'dobro':dict(alguém='a câmera vai para a segunda roda',esse='quem ouviu vira e conta',outro='a câmera vai para a terceira',no='corte: a loja cheia',vendeu='a pilha começa a sumir',dobro='O DOBRO, e mais duas pilhas'),
 'espada-da-lua':dict(luz='ele segura o cabo',nunca='faz força',dark='corte: ruína com fogueira',em_2='corte: cidade gótica',em_3='corte: campo dourado',é='corte: ele desiste e senta',assinatura='a luz escreve no ar',deles='só o som: um brilho'),
 'porta-aberta':dict(abriu='a última porta se abre',nunca='a placa cai na frente do porquinho',jogo='só o som: um ronquinho',o='corte: a sombra entra',foi='ela se vira para nós',dark='ergue a espada e a parede acende',hoje='corte: a mesa do presidente',presidente='cai a placa PRESIDENTE'),
 'ja-viviam':dict(moto='o capacete brilha',projeto='o desenho do robô brilha',crítica='a revista brilha'),
 'quem-matou':dict(escreve='ele aponta para baixo',o='a sombra da lâmina chega',porquinho='a sombra cobre os dois',quer='o porquinho percebe',saber='corte: ele pula, e o cavaleiro levanta a espada')}
# ---- som. O porquinho mastiga ou ronca em quase toda cena: e a marca dele
CORTE=.35
MAST=lambda a,b,v=.30:[('3d/mastiga',float(x),v) for x in np.arange(a,max(a+.1,b-.6),1.48)]
def _ev_porco(d):
    e=em_('porco');co=e('comida');return [('3d/golpe_luz',0,.55,1.3),('blade',.10,.60),('whoosh',HIT-.42,.80),('3d/taiko',HIT-.03,1.10),('impact',HIT,1.),('3d/ruir',HIT+.02,.50,1.1),('3d/racha',HIT+.04,.70),('3d/pedra_cai',HIT+.25,.35,.8),('3d/ronco',2.20,.85),('3d/lata',2.92,.40,.6),('3d/batida',2.93,.45),('3d/passo_gigante',3.05,.30),('3d/toc',3.55,.55),('3d/racao_cai',co-.02,.60)]+MAST(co+.45,e('pelo'),.45)+[('3d/ronquinho',e('pelo')+.40,.60),('3d/ronquinho',e('pelo')+1.25,.42)]
def _ev_zero(d):
    e=em_('zero-dragao');a=e('fromsoftware')-.95;return [('3d/liga',.02,.40),('3d/teclado',a,.80),('3d/bip',a+1.16,.24)]+[('3d/bip',e('primeiros')-.10+.185*i,.13+.012*i) for i in range(8)]+[('3d/bip_erro',e('nenhum')-.04,.42),('3d/arrasta',e('só')-.02,.28,.5)]+MAST(e('empresa')-.05,e('zero'),.55)+[('3d/porta',e('zero')-.10,.45,.45),('3d/batida',e('zero',1)-.10,.30),('3d/apaga',e('zero',1)+.30,.30),('3d/bip',e('zero',1)+.02,.14)]
def _ev_fazenda(d):
    e=em_('fazenda');b=e('ele')-.10;x=e('cruel')-.05;return [('3d/feira',0,.10,2.),('3d/ronco',.45,.45),('3d/teclado',e('fazenda')-.02,.60,.10),('3d/bip',e('fazenda')+.04,.24)]+[('3d/racao_cai',b+.20+.36*i,.42,.55) for i in range(5)]+[('3d/ronquinho',b+.95,.36),('3d/ronquinho',b+1.75,.30),('whoosh',e('estúdio')-.05,.55),('blade',e('estúdio')+.25,.45),('3d/taiko',x+.04,.70),('3d/vento',x,.25,1.2)]+MAST(e('garantindo')-.05,e('porquinho')-.5,.55)+[('3d/ronco',e('porquinho')+.55,.70)]
def _ev_moto(d):
    e=em_('moto');p=e('sofre')+.12;f=p+1.95;return [('3d/moto_anda',0,.34,e('em')-.05),('3d/moto_anda',e('em')-.10,.20,p-1.0-e('em')+.1),('3d/grilos',0,.16,d),('3d/ronquinho',e('em')+1.4,.24),('3d/moto_passa',p-1.3,1.05),('3d/tombo_longe',p+1.10,.95),('3d/capacete_rola',f+.42,.85)]
def _ev_envelope(d):
    e=em_('envelope');v=e('ele',1);a=e('abriu')-.05;return [('3d/tique',.35+1.0*i,.20) for i in range(3)]+MAST(1.0,3.0,.22)+[('3d/pagina',e('dinheiro')-.35,.55),('3d/petalas_',e('dinheiro')+.10,.35,.5),('riser',v-.05,.40),('3d/blocos',v+.35,.34,1.3),('3d/ruir',v+.20,.14,1.4)]+[('3d/liga',a+.10*i,.26) for i in range(6)]+[('3d/plim',a+.62,.45)]
def _ev_horas(d):
    e=em_('horas-vagas');return SC['horas-vagas'].som(d)+[('3d/ronquinho',e('equipe')+.05,.45),('3d/pagina',e('equipe')+.45,.50),('3d/plim',e('jogo')+.02,.36)]
def _ev_robo(d):
    e=em_('robo');a=e('loucura')-.10;b=e('só')-.10;pf=e('rodar')+.18;tr=e('debaixo')-.30;return [('whoosh',a-.35,.45),('3d/liga',a-.05,.40)]+[('3d/passo_gigante',x,.62) for x in np.arange(a+.35,tr+.1,.62)]+[('3d/passo_gigante',tr+.75,.50),('3d/passo_gigante',tr+1.65,.42)]+[('3d/bip',tr+.15+.21*i,.16) for i in range(int((pf-tr-.2)/.21))]+[('3d/lata_treme',b+.2,.42,pf-b-.2),('3d/fumaca_',b+.5,.40,1.3),('3d/batida',pf,.60),('3d/desliga',pf+.03,.90),('3d/petalas_',e('morreu')-.10,.35,.5),('3d/sino_longe',e('morreu')+.25,.42,2.6),('3d/bip_erro',e('foi')-.02,.36),('3d/mastiga',e('foi')-.9,.24),('3d/mastiga',e('primeira')+1.20,.45)]
def _ev_outra(d):
    e=em_('outra-vez');b=e('umas')-.12;m0=e('menos')-.15;p=(e('meses')+.55-m0)/5;c=e('nenhum')-.22;return [('3d/luz_desce',.0,.60,1.7),('3d/plim',e('novo')-.02,.60),('3d/arrasta',e('levantam')-.15,.40,.5),('3d/petalas_',e('tentam')+.05,.45,.5),('3d/petalas_',e('tentam')+.33,.38,.5),('3d/teclado',b,.60),('3d/teclado',b+1.3,.55),('3d/teclado',b+2.55,.45)]+[('3d/pagina',m0+p*(i+.9),.55) for i in range(5)]+[('3d/vento',c,.24,1.6),('3d/ronquinho',e('lançado')+.30,.30)]
def _ev_primeiro(d):
    e=em_('primeiro-jogo');t0=e('treze')-.05;t1=e('playstation')+.55;b=e('um')-.14;m_=e('matar');return [('3d/toc',t0+(t1-t0)/13*(i+1),.34+.012*i) for i in range(13)]+[('3d/plim',t1+.02,.50),('impact',t1+.12,.40),('3d/batida',e('sai')+.62,.50),('3d/luz_desce',e('sai')+.80,.32,.7),('whoosh',b-.10,.45),('3d/sobe',b,.30,.8)]+[('3d/passo_gigante',b+.35+.87*i,.16) for i in range(3)]+[('3d/sopro',b+.2,.34,2.6),('3d/ossos',e('querendo')+.05,.42),('3d/ossos',m_-.32,.85),('impact',m_-.02,.95),('3d/taiko',m_-.03,.90),('3d/chuva_ossos',e('ninguém')+.05,.30,.9),('3d/liga',e('te',2)-.10,.22)]+MAST(e('te',2)+.1,d-.2,.36)
def _ev_revistas(d):
    e=em_('revistas');g=e('cinco')-.02;b=e('e',1)-.12;return [y for x in(-.45,.38,.92,1.55,2.1) for y in(('3d/pagina',max(0,x),.45),('3d/carimbo',x+.62,.42)) if x+.62>0]+[('whoosh',g-.45,.60),('impact',g,1.),('3d/taiko',g-.02,.80),('3d/papelada',g+.05,.45,1.),('3d/sineta',b+.10,.26)]+MAST(b+.7,d-.1,.45)
def _ev_dobro(d):
    e=em_('dobro');b=e('no')-.12;v=e('vendeu')-.35;x=e('dobro')-.02;return [('3d/feira',0,.24,b),('whoosh',e('alguém')-.20,.36),('whoosh',e('outro')-.35,.36),('blade',.45,.26),('3d/plim',e('esse')+.25,.24),('3d/sineta',b+.02,.40),('3d/turba',b,.30,d-b)]+[('3d/toc',v+(x-v)*(i/15),.40) for i in range(15)]+[('impact',x,.80),('3d/pilha',x+.16,.70,.8),('3d/moedas',x+.25,.50,1.),('3d/ronco',x+.75,.45)]
def _ev_espada(d):
    e=em_('espada-da-lua');C=[e('dark')-.32,e('em',2)-.02,e('em',3)-.02];return [('3d/sopro',0,.22,2.2),('3d/luz_desce',e('luz')-.30,.42,1.2),('3d/catraca',e('nunca')-.10,.22,1.3)]+[y for c in C for y in(('3d/golpe_luz',c-.04,.62,1.),('3d/plim',c,.40),('3d/arrasta',c+.25,.18,.5))]+[('3d/fio_puxa',e('assinatura')-.02,.62),('3d/plim',e('deles')+.10,.60)]+MAST(1.2,2.8,.25)
def _ev_porta(d):
    e=em_('porta-aberta');ab=e('abriu')-.05;n=e('nunca')-.05;L=[('3d/toc',x+.09*i,.62) for x in(.12,.55,.98) for i in range(3)];return L+[('3d/porta',ab-.06,.80),('3d/ronquinho',ab+.42,.60),('3d/batida',n+.40,.40),('3d/ronquinho',e('jogo')+.25,.40)]+[('3d/pe_descalco',e('o')+.05+.36*i,.30) for i in range(5)]+[('blade',e('dark')-.02,.62),('3d/explode',e('dark')-.10,.55,2.),('3d/sobe',e('dark')+.05,.50),('3d/arrasta',e('hoje')-.10,.26,.4),('3d/batida',e('presidente')+.02,.55),('impact',e('presidente')+.02,.45)]
def _ev_final(d):
    e=em_('quem-matou');c=e('saber')+.10;return MAST(.3,3.0,.26)+[('3d/toc',e('escreve')+.22,.40),('3d/toc',e('escreve')+.60,.30),('3d/golpe_luz',e('porquinho')-.10,.30,1.),('3d/rosnado',e('porquinho')+.25,.30,.8),('3d/ronco',c-.06,.95),('whoosh',c+.10,.60),('3d/passo_gigante',c,.55),('riser',d-.95,.40)]
EV={'porco':_ev_porco,'zero-dragao':_ev_zero,'fazenda':_ev_fazenda,'moto':_ev_moto,'envelope':_ev_envelope,'horas-vagas':_ev_horas,'robo':_ev_robo,'outra-vez':_ev_outra,'primeiro-jogo':_ev_primeiro,'revistas':_ev_revistas,'dobro':_ev_dobro,'espada-da-lua':_ev_espada,'porta-aberta':_ev_porta,
 'ja-viviam':lambda d:[('3d/plim',em('ja-viviam',w)+.02,.30) for w in('moto','projeto','crítica')]+[('3d/ronquinho',d-1.0,.30)],'quem-matou':_ev_final}
def curvas(S,tot):
    """a trilha cala no porquinho do gancho, na estrada, no luto do robo e no susto; volta inteira na espada, na porta e na fogueira"""
    a=lambda c,*k:S[c][0]+em(c,*k);f=lambda c:S[c][0];z=lambda c:sum(S[c]);P=[(0,.55),(HIT-.05,.70),(HIT+.02,.0),(2.9,.0),(a('porco','comida'),.12),(z('porco'),.16)]
    P+=[(f('zero-dragao')+.4,.26),(a('zero-dragao','nenhum')-.1,.30),(a('zero-dragao','nenhum'),.06),(a('zero-dragao','só'),.18),(z('zero-dragao'),.20),(f('fazenda')+.3,.26),(a('fazenda','estúdio'),.30),(a('fazenda','cruel'),.52),(a('fazenda','garantindo')-.12,.50),(a('fazenda','garantindo')-.02,.06),(z('fazenda'),.05)]
    P+=[(f('moto')+.5,.16),(a('moto','em'),.18),(a('moto','sofre'),.05),(a('moto','acidente'),.0),(z('moto'),.0),(f('envelope')+.8,.05),(a('envelope','dinheiro'),.14),(a('envelope','ele',1),.20),(a('envelope','abriu'),.44),(z('envelope'),.30)]
    P+=[(f('horas-vagas')+.3,.30),(z('horas-vagas'),.28),(a('robo','loucura')-.1,.34),(a('robo','robôs'),.52),(a('robo','só')-.1,.44),(a('robo','rodar'),.20),(a('robo','rodar')+.2,.0),(a('robo','foi'),.0),(z('robo'),.05)]
    P+=[(f('outra-vez')+.4,.10),(a('outra-vez','levantam'),.26),(a('outra-vez','outra'),.44),(a('outra-vez','nenhum')-.24,.46),(a('outra-vez','nenhum')-.1,.05),(z('outra-vez'),.08),(f('primeiro-jogo')+.4,.30),(a('primeiro-jogo','field'),.34),(a('primeiro-jogo','um')-.1,.10),(a('primeiro-jogo','querendo'),.06),(a('primeiro-jogo','matar')-.05,.0),(a('primeiro-jogo','ninguém'),.04),(z('primeiro-jogo'),.10)]
    P+=[(f('revistas')+.3,.26),(a('revistas','cinco')-.1,.32),(a('revistas','cinco')+.05,.08),(z('revistas'),.10),(f('dobro')+.3,.28),(a('dobro','no'),.38),(a('dobro','dobro'),.58),(z('dobro'),.34),(f('espada-da-lua')+.3,.20),(a('espada-da-lua','voltou'),.34),(a('espada-da-lua','é'),.44),(z('espada-da-lua'),.32)]
    P+=[(f('porta-aberta')+.4,.16),(a('porta-aberta','abriu'),.24),(a('porta-aberta','foi'),.30),(a('porta-aberta','dark'),.62),(z('porta-aberta'),.44),(f('ja-viviam')+.4,.24),(a('ja-viviam','cair'),.34),(a('ja-viviam','isso'),.30),(a('ja-viviam','viviam'),.46),(z('ja-viviam'),.40),(f('quem-matou')+.3,.26),(a('quem-matou','o')-.1,.22),(a('quem-matou','quer'),.0),(a('quem-matou','saber')+.1,.0),(tot-.55,.50),(tot-.03,.55)]
    fo=[(0,0),(a('espada-da-lua','dark')-.3,0),(a('espada-da-lua','dark')-.2,.40),(a('espada-da-lua','bloodborne')-.2,.35),(a('espada-da-lua','bloodborne')-.1,0),(a('porta-aberta','dark')-.1,0),(a('porta-aberta','dark')+.5,.55),(z('porta-aberta'),.55),(f('ja-viviam')+.2,.70),(z('ja-viviam')-.1,.65),(z('ja-viviam')+.05,0),(tot,0)]
    return sorted(P,key=lambda p:p[0]),fo,[],.03
