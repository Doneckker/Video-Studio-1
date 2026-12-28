"""Dark Souls: quem te chutou no buraco? (productions/dark-souls-patches)"""
import pecas
from truques import *
from duelo import no_ar,no_chao,riscos,muro,de_brucos,talho,flecha
from gigantes import robo,poeirao,brilhinho,espada_na_mao,cabo,deserto,horizonte
from pistas import vulto,etiqueta
from povo import luzt,corre
from lugares import arvore
from objetos import bate
from moderno import caixa_jogo
J_=lambda *a:join(*[q for q in a if q is not None])
def dk(pose,face=None,move=(0,0,0),yaw=0,t=0,**k):
    """o Donecker. Devolve malha e juntas"""
    q=posed(pose,face,move,yaw,t=t,**k);return q[:3],q[3]
def no_tronco(pose,P,o=(0,0,0),yaw=0):
    """ponto do mundo -> ponto que hand=('R',...) espera"""
    R,b=mats(pose,(0,0,0),yaw)['spine'];return tuple(R.T@(V(*P)-V(*o)-b))
def espia(k,t=0,**a):
    """inclinado na beira, maos nos joelhos, olhando para baixo. k 0..1"""
    b=.6*math.sin(t*1.9);d=dict(idle(t),bob=-.62*k,spine=(6+(44+b)*k,0,0),head=(-2+(8+b)*k,0,0),thighL=(-34*k,0,7*k),thighR=(-34*k,0,-7*k),shinL=(38*k,0,0),shinR=(38*k,0,0),footL=(-4*k,0,0),footR=(-4*k,0,0),armL=(-4-34*k,0,9),armR=(-4-34*k,0,-9),foreL=(-16-6*k,0,0),foreR=(-16-6*k,0,0));d.update(a);return d
OURO=(1.9,1.25,.45)
@unico
def corpo_aranha():
    """o corpo de aranha, com o encaixe do pescoco na origem: torax peludo na frente e a barriga atras"""
    from bichos import elipsoide
    from truques import _remendo
    m=M();r=don.rng;c=srgb('#5a4660');p=srgb('#7a5a48');elipsoide(m,(0,-1.5,-.9),(2.2,1.7,2.4),'x',c*1.2,8,12);BC,BR=V(0,2.9,-4.4),V(4.7,4.1,3.0);elipsoide(m,tuple(BC),tuple(BR),'x',c,9,14,cor=lambda x,y,z:c*1.5 if abs(y-.35)<.16 else c*(1.1 if y>0 else .8));lathe(m,[(-.9,1.5),(-.2,1.25),(.2,.85)],'x',p*.8,(0,0,0),seg=9)
    for i in range(70): a,b=r.uniform(0,6.28),r.uniform(-.2,1.4);d=V(math.cos(b)*math.sin(a),math.sin(b),math.cos(b)*math.cos(a));o=BC+d*BR;spike(m,o,o+d*r.uniform(.4,.8),.14,'x',c*r.uniform(1.3,2.0),3,.4)
    for i in range(20): a=2*math.pi*i/20;o=V(1.45*math.sin(a),-.55,1.35*math.cos(a));spike(m,o,o+V(.65*math.sin(a),-.45,.65*math.cos(a)),.24,'x',p*r.uniform(.8,1.3),4,.3)   # a gola de pelo
    for a,b,co in((-32,34,'#c4452f'),(26,48,'#4f8c86')): d=rot('y',a)@rot('x',-b)@V(0,0,1);_remendo(m,BC+d*BR*1.02,rot('y',a)@rot('x',-b)@rot('z',9),1.1,1.0,co)
    return static(m)
@unico
def _selo_rosto(cor='#b3261c'):
    """tinta do carimbo: a careca do Patches com o sorriso torto e o pano no pescoco, num anel, no plano xy, raio 1.5"""
    m=M();c=srgb(cor);pp=srgb('#e9d9b4');n=36;P=lambda q,g:V(q*math.cos(g),q*math.sin(g),0)
    for i in range(n): a,b=2*math.pi*i/n,2*math.pi*(i+1)/n;m.quad(P(1.32,a),P(1.5,a),P(1.5,b),P(1.32,b),c,'x')
    def leque(o,pts,z,co): [m.tri(V(*o,z),V(*pts[i],z),V(*pts[(i+1)%len(pts)],z),co,'x') for i in range(len(pts))]
    leque((0,.2),[(.74*math.sin(g)*(1-.16*max(0,-math.cos(g))),.26+.88*math.cos(g)) for g in(-2*math.pi*i/20 for i in range(20))],.0,c)   # cabeca
    for s in(-1,1): leque((s*.76,.16),[(s*.76+.13*math.cos(g),.16+.21*math.sin(g)) for g in(2*math.pi*i/8 for i in range(8))],0,c)
    leque((0,-.86),[(-1.02,-.80),(-.62,-.52),(.62,-.52),(1.02,-.80),(.70,-1.08),(0,-1.24),(-.70,-1.08)][::-1],-.004,c)
    for s in(-1,1): leque((s*.29,.26),[(s*.29+.20*math.cos(g),.26+.13*math.sin(g)+(.03 if math.sin(g)>0 else 0)*s) for g in(2*math.pi*i/10 for i in range(10))],.03,pp);leque((s*.29+.04,.25),[(s*.29+.04+.07*math.cos(g),.25+.08*math.sin(g)) for g in(2*math.pi*i/8 for i in range(8))],.05,c);m.quad(V(s*.29-.24,.47-.03*s,.03),V(s*.29+.24,.47+.07*s,.03),V(s*.29+.24,.54+.07*s,.03),V(s*.29-.24,.54-.03*s,.03),pp,'x')
    m.tri(V(-.09,-.04,.03),V(.11,-.04,.03),V(0,.16,.03),pp,'x');us=np.linspace(-1,1,9);y=lambda x:-.30+.17*x*x+.09*x
    for a,b in zip(us,us[1:]): m.quad(V(.44*a,y(a)-.09,.03),V(.44*b,y(b)-.09,.03),V(.44*b,y(b)+.10,.03),V(.44*a,y(a)+.10,.03),pp,'x')
    for x in(-.27,-.13,.01,.15,.29): m.quad(V(x-.012,y(x/.44)-.09,.05),V(x+.012,y(x/.44)-.09,.05),V(x+.012,y(x/.44)+.10,.05),V(x-.012,y(x/.44)+.10,.05),c,'x')
    return static(m)
def selo_p(cor='#b3261c',e=0.): q=_selo_rosto(cor);return lum(q,e) if e else q
def tp_peito(pose,P,o=(0,0,0),yaw=0,s=1.,curva=1.):
    """ponto do mundo -> ponto que hand= espera em tp(), ja com o corpo curvado dele"""
    p=dict(pose);a=p.get('spine',(0,0,0));p['spine']=(a[0]+20*curva*P_CURVA,a[1],a[2]);R,b=mats(p,(0,0,0),yaw)['spine'];return tuple(R.T@((V(*P)-V(*o))/s-b))
@unico
def tabua_nome():
    """o nome dele numa tabua em pe, uma letra embaixo da outra; pe na origem, 10.4 de altura"""
    m=M();c=srgb('#a06c40');box(m,(0,5.2,-.1),(2.3,10.4,.3),'x',c,rot('z',.8));[box(m,(x,y,.08),(.22,.22,.1),'x',srgb('#d9c49a')) for x in(-.9,.9) for y in(.35,10.05)];[box(m,(0,y,.06),(2.36,.14,.06),'x',c*.7) for y in(.15,10.28)]
    return J_(static(m),*[lum(put(letras(l,1.16,.14,'#fff2cf'),(0,9.98-1.395*(i+1),.08)),.25) for i,l in enumerate('PATCHES')])
# ---- o Patches de pecas.py, de corpo inteiro e com as poses daqui
_bt=bota
def bota(*a,**k): return _bt(*a,malha=bota_patches(),**k)   # nesta cena toda bota e a dele
T0={'armL':(0,0,4),'armR':(0,0,-4),'foreL':(-14,0,0),'foreR':(-14,0,0)}
def tp(pose=None,face='malandro',o=(0,0,0),yaw=0,t=0,**k):
    """so a malha dele"""
    return patches(pose,face,tuple(o),yaw,t,**k)[0]
def parado(t,**k):
    """em pe, respirando, com o peso trocando de perna"""
    b=math.sin(t*2.6);d=dict(T0,bob=.05*b,hips=(0,0,1.5*math.sin(t*1.1)),head=(2*math.sin(t*1.3),5*math.sin(t*.8),3*math.sin(t*1.1)),armL=(0,0,4+b),armR=(0,0,-4-b));d.update(k);return d
def na_ponta(ph,**k):
    """na ponta dos pes, joelho alto e maos de gatuno. Usar com maos='garra'"""
    S,C=math.sin(ph),math.cos(ph);l,r_=max(0,C),max(0,-C);d=dict(bob=-.34+.22*abs(C),spine=(10,6*S,0),head=(-4,0,0),thighL=(-12-22*S-30*l,0,4),shinL=(20+50*l,0,0),footL=(16-10*l,0,0),thighR=(-12+22*S-30*r_,0,-4),shinR=(20+50*r_,0,0),footR=(16-10*r_,0,0),armL=(-34,0,22),armR=(-34,0,-22),foreL=(-70,0,0),foreR=(-70,0,0));d.update(k);return d
CHUTE={'root':(-8,0,0),'spine':(-6,10,0),'thighR':(-78,0,-4),'shinR':(14,0,0),'thighL':(6,0,4),'shinL':(6,0,0),'armL':(-40,0,46),'armR':(30,0,-40),'foreL':(-30,0,0),'foreR':(-20,0,0)}
RECUO={'root':(4,0,0),'spine':(6,-10,0),'thighR':(36,0,-4),'shinR':(66,0,0),'thighL':(-16,0,4),'shinL':(18,0,0),'armL':(-46,0,30),'armR':(20,0,-34),'foreL':(-40,0,0),'foreR':(-30,0,0)}
def t_chuta(x,P,yaw,t,dist=3.5,cor=.55,longe=8.,face='sorrisao',olha=0,**k):
    """o Patches vem correndo e chuta quem esta em P. x em segundos: 0 = o pe chega. Depois ele abaixa a perna e fica"""
    d=V(math.sin(math.radians(yaw)),0,math.cos(math.radians(yaw)));q=min(1,max(0,(x+cor)/(cor-.14)));o=V(*P)-d*(dist+longe*(1-q)-.35*rampa(x,-.14,.02))
    po=pm(corre(9.42-(1-q)*cor*20,1.),RECUO,rampa(x,-.24,-.13));po=pm(po,CHUTE,rampa(x,-.13,.01));po=pm(po,parado(t),rampa(x,.26,.62));po['head']=tuple(V(*po.get('head',(0,0,0)))+V(0,olha*rampa(x,.1,.4),0));return tp(po,face,o,yaw,t,**k)
def tchau(t,n='R',k=1.,vel=8.2,alto=0.,x=2.75,a=None):
    """acenar sem encostar na aba do chapeu nem na cabeca: argumentos de dk() e de tp()"""
    s=1 if n=='L' else -1;a=math.sin(t*vel) if a is None else a;return dict(hand=((n,tuple(mix((s*1.75,3.9,.5),(s*(x+.12*a),7.25+alto,.95),k))),),maos={n:('solta','aberta',k)},pulso={n:((s*(.22+.34*a),1,.05),(0,.1,1),k)})
# bracos cruzados sem afundar no peito: um punho por cima, a outra mao por baixo do cotovelo
CRUZ=dict(R=((-.435,5.02,1.39),(1.04,-.08,.33),(-.10,-.34,.15)),L=((.084,5.76,1.61),(-.73,.01,0),(.04,.99,-1.88)))
def cruzados(k=1.,de=None):
    """argumentos de dk() para cruzar os bracos. k: quanto ja cruzou; de: de onde vem as maos, {'R':ponto,'L':ponto}"""
    de=de or dict(R=(-1.75,3.9,.6),L=(1.75,3.9,.6));m=math.sin(min(1,max(0,k))*math.pi)*.55;return dict(hand=tuple((n,tuple(mix(de[n],CRUZ[n][0],k)+V((-1 if n=='R' else 1)*m*.6,0,m))) for n in 'RL'),maos={'R':('aberta','reta',k),'L':('aberta','punho',k)},pulso={n:(CRUZ[n][1],CRUZ[n][2],max(.01,k)) for n in 'RL'})
def dk_esp(pose,face,move,yaw,t,alvo=(-2.0,4.9,1.45),eixo=(-.34,.85,.40),dedo=(.2,0,1),esq=(2.0,4.6,1.1),**k):
    """o Donecker com a espada numa mao so (com as duas, o outro braco entra no quadril ou na cabeca). alvo: a mao, no peito; eixo: para onde aponta a lamina"""
    q,W=dk(pose,face,tuple(move),yaw,t,sem=('sword',)+tuple(k.pop('sem',())),hand=(('R',tuple(alvo)),('L',tuple(esq))),maos={'R':'punho','L':'solta'},pulso={'R':cabo('R',eixo,dedo)},**k);e,p=espada_na_mao(W,'R');return join(q,e),W,p
# ---- a beira do buraco: o lugar do gancho, da receita e do fim (o video emenda aqui)
G.update(beira=dict(sun=(-.55,.42,-.60),sunc=(.62,.42,.42,.8),amb=((.055,.045,.07),(.13,.115,.18)),fog=((.23,.13,.12),.0125,(.055,.045,.095),.95),expo=1.32,bloom=.62),
 poco=dict(sun=(.1,.95,.2),sunc=(.34,.36,.50,.6),amb=((.035,.030,.045),(.075,.070,.10)),fog=((.03,.025,.04),.010,(.16,.14,.20),.9),expo=1.40,bloom=.65))
@unico
def ruina_b():
    """ruina ao entardecer em volta do buraco"""
    m=M();r=don.rng
    for x,z,h,a in((-15,-13,16,3),(-7.5,-19,22,-2),(4,-21,18,2),(13,-16,24,-3),(20,-8,13,4),(-21,-4,12,-4),(27,-26,26,2),(-28,-24,24,3)): pillar(m,(x,-.4,z),h,1.7,'#6a5e66',a)
    blocos(m,-20,-10,0,9,-24,srgb('#5f5560'),4,None,(1.7,2.4),(2.6,4.4),.08);blocos(m,8,24,0,13,-28,srgb('#5f5560'),6,None,(1.7,2.4),(2.6,4.4),.08)
    for i in range(18): a=r.uniform(0,6.28);R=r.uniform(8.5,24);rock(m,(R*math.sin(a),-.2,R*math.cos(a)),r.uniform(.35,1.4),'#5a5058')
    for k,(x,z,w,h) in enumerate(((-60,-110,50,34),(10,-130,70,46),(75,-105,46,30))): lathe(m,[(-4,w),(h*.55,w*.55),(h,w*.10)],'x',srgb('#3d3242'),(x,0,z),seg=8)
    return join(chao_furado(4.2,'#5b5058','#74676c'),static(m))
YB=128;DIR=V(math.sin(math.radians(YB)),0,math.cos(math.radians(YB)));PB=-DIR*5.35   # onde ele fica, virado para o buraco
CAMB=(V(-4.6,9.6,22.0),V(-2.9,3.6,1.2),43)
ISCA=V(.9,-2.3,-2.0)
HIT=1.22
def chutador(x,alvo,yaw,s=1.55,alto=3.7):
    """a bota no chute: x em segundos, 0 = bate no alvo (na altura do quadril). Devolve a malha"""
    d=V(math.sin(math.radians(yaw)),0,math.cos(math.radians(yaw)))
    if x<0: k=max(0,1+x/.30);rec=-9.5*(1-k**1.6);g=58+22*k;y=alto-1.4*(1-k)
    else: k=min(1,x/.10);v=rampa(x,.16,.42);rec=1.1*math.sin(k*math.pi/2)-9*v;g=80-16*v;y=alto+.3*k-1.2*v
    return bota(V(*alvo)+d*rec+V(0,y,0),yaw,s,rot('y',yaw)@rot('x',-g),pv=(0,.1,.9),cano=8)
def luz_beira(t,k=1.): return [(-9,8,11,.75,.50,.55,16),(9,5,-9,.55,.30,.25,16)]
def cena_beira(u,t,k=1.,bt=None,face=None,t0=0.,cab=(0,0,0),lig=1.,extra=()):
    """o quadro do gancho: ele inclinado na beira. bt: segundos em relacao ao chute (None: sem bota). Usado no comeco e na emenda do fim"""
    p=espia(k,t);p['head']=tuple(V(*p['head'])+V(*cab));o=PB.copy();v=max(0,bt or 0)
    if v: p.update(root=(150*v,0,0),spine=(p['spine'][0]-150*v,0,0),head=(-30*min(1,v*9),0,0),armL=(-60,0,70*min(1,v*8)),armR=(-60,0,-70*min(1,v*8)));o=o+DIR*11*v+V(0,5.5*v,0)
    q,_=dk(p,face,tuple(o),YB,t,wind=.22+2*v)
    b,F=isca(ISCA,t,CAMB[0],1.25*lig,1.9,t0);L=[ruina_b(),q,b,*extra]
    if bt is not None and bt>-.34: L.append(chutador(bt,PB-DIR*.75,YB))
    f=pisca(t,t0)*lig;F=[(ISCA[0],1.2,ISCA[2],2.6*f,1.65*f,.55*f,7.5),(*(PB+DIR*2.6+V(0,3.6,0)),1.5*f,.95*f,.32*f,4.6),*F];return J_(*L),[*luz_beira(t),*F]
MUN=5;VAO=27.
@unico
def _mundo(i):
    """um dos cinco mundos da queda: chao redondo com um buraco no meio, em pe no plano xy (o alto dele aponta para a camera)"""
    m,l=M(),M();r=np.random.default_rng(40+i);R0=6.4;n=30;Rs=[R0,8.2,11,15,21,30,44];cor=('#7a5a44','#58685c','#40466a','#c4ccd8','#d8a232')[i];c=srgb(cor)
    G_=[[V(q*math.sin(a),0 if k<1 else r.uniform(-.15,.15),q*math.cos(a)) for a in(2*math.pi*(j+.5*(k%2))/n for j in range(n))] for k,q in enumerate(Rs)]
    for k in range(len(Rs)-1):
        for j in range(n): m.quad(G_[k][j],G_[k+1][j],G_[k+1][(j+1)%n],G_[k][(j+1)%n],c*r.uniform(.78,1.2),'x',v=.06)
    for j in range(n): a,b=G_[0][j],G_[0][(j+1)%n];m.quad(a,b,b-V(0,2.6,0),a-V(0,2.6,0),c*.42,'x')
    for j in range(20): a=2*math.pi*j/20;box(m,((R0+.35)*math.sin(a),.2,(R0+.35)*math.cos(a)),(1.9,.7*r.uniform(.6,1.4),1.0),'x',c*r.uniform(.6,.95),rot('y',math.degrees(a)))
    P=lambda q,a:(q*math.sin(a),0,q*math.cos(a));an=lambda j,k:2*math.pi*(j+.35*r.random())/k
    if i==0:
        for j in range(9): pillar(m,P(r.uniform(9.5,15),an(j,9)),r.uniform(5,12),1.1,'#8a6d58',r.uniform(-5,5))
        for j in range(5): lathe(l,[(0,.55),(1.6,.05)],'x',srgb('#ff8a2a'),P(8.6,an(j,5)+.3),seg=6)
    if i==1:
        for j in range(12): a=an(j,12);box(m,V(*P(11.5,a))+V(0,4,0),(4.6,8,1.6),'x',srgb('#6a7a6c')*r.uniform(.7,1.1),rot('y',math.degrees(a)));[box(m,V(*P(8.8,a))+V(.5*q,2.2,0),(.22,4.4,.22),'x',srgb('#23282a'),rot('y',math.degrees(a))) for q in range(-2,3)]
        for j in range(6): lathe(l,[(0,.42),(1.3,.05)],'x',srgb('#ffa03a'),V(*P(9.6,an(j,6)))+V(0,5.4,0),seg=6)
    if i==2:
        for j in range(11):
            a=an(j,11);q=r.uniform(10.5,15);w=r.uniform(2.4,3.6);h=r.uniform(7,14);o=V(*P(q,a));Ry=rot('y',math.degrees(a));box(m,o+V(0,h/2,0),(w,h,w),'x',srgb('#3c3c58')*r.uniform(.8,1.3),Ry);lathe(m,[(0,w*.72),(h*.55,.05)],'x',srgb('#26263c'),o+V(0,h,0),Ry@rot('y',45),seg=4)
            for y in np.arange(1.4,h-1,2.2): box(l,o+V(0,y,0)-Ry@V(0,0,w/2+.05),(w*.28,1.1,.12),'x',srgb('#ffb44a'),Ry)
    if i==3:
        for j in range(9):
            o=V(*P(r.uniform(9,15),an(j,9)));lathe(m,[(0,.42),(3,.34),(7,.12)],'x',srgb('#4a4650'),o,eul(r.uniform(-8,8),0,r.uniform(-8,8)),seg=6);[spike(m,o+V(0,2.6+k*.8,0),o+V(2.2*math.cos(k*2.1),4.4+k*.9,2.2*math.sin(k*2.1)),.28,'x',srgb('#4a4650'),4,.6) for k in range(4)]
        for j in range(14): lathe(m,[(-.1,1.7),(.6,1.1),(.9,.2)],'x',srgb('#e6ecf6')*r.uniform(.85,1.05),P(r.uniform(8,17),an(j,14)),seg=7)
    if i==4:
        for j in range(5): arvore(m,P(r.uniform(11,15),an(j,5)),1.25,'#f0b838',j)
        for j in range(150): o=V(*P(r.uniform(7.4,17),r.uniform(0,6.28)));spike(m,o,o+V(r.uniform(-.4,.4),r.uniform(.8,2.0),r.uniform(-.4,.4)),.26,'x',srgb(('#f2c24a','#d89a30','#ffe08a')[j%3]),3,.4)
    q=static(m);ql=lum(static(l),2.2) if len(l.t) else None;return put(J_(q,ql),(0,0,0),R=rot('x',90))
QUEDA=[dict(sun=(.3,.4,.9),sunc=(1.15,.74,.46,.4),amb=((.10,.07,.06),(.20,.15,.14)),fog=((.20,.10,.06),.0135,(.20,.10,.06),.9),expo=1.25,bloom=.6),
 dict(sun=(.3,.4,.9),sunc=(.52,.66,.56,.4),amb=((.05,.06,.055),(.11,.14,.125)),fog=((.03,.055,.045),.0150,(.03,.055,.045),.9),expo=1.35,bloom=.7),
 dict(sun=(-.3,.4,.9),sunc=(.56,.62,1.05,.4),amb=((.05,.05,.09),(.12,.13,.23)),fog=((.06,.06,.13),.0135,(.06,.06,.13),.9),expo=1.4,bloom=.7),
 dict(sun=(-.3,.5,.8),sunc=(.92,.95,1.05,.4),amb=((.14,.145,.17),(.27,.28,.33)),fog=((.36,.38,.44),.0135,(.36,.38,.44),.9),expo=1.1,bloom=.5),
 dict(sun=(.3,.5,.8),sunc=(1.4,1.05,.52,.4),amb=((.17,.13,.08),(.32,.26,.17)),fog=((.72,.48,.18),.0120,(.72,.48,.18),.9),expo=1.08,bloom=.55)]
_mixc=lambda a,b,k:{q:(a[q]*(1-k)+b[q]*k if isinstance(a[q],(int,float)) else tuple((tuple(np.array(x)*(1-k)+np.array(y)*k) if isinstance(x,tuple) else x*(1-k)+y*k) for x,y in zip(a[q],b[q]))) for q in a}
def queda5(x,t,w,face):
    """x: mundos ja atravessados (0 a 5). Ele cai de costas, de frente para a camera, e cruza os bracos no meio"""
    z=-VAO*.62+VAO*x;L=[]
    for i in range(MUN):
        zi=z-VAO*i
        if -118<zi<17: L.append(put(_mundo(i),(0,1.6,zi),R=rot('z',33*i+14*x)))
    L.append(put(slab((0,0,0),(90,90,.4),'#0d0a10'),(0,0,z-VAO*MUN)))
    cr=rampa(x,1.5,2.6);des=1-cr;a=t*13
    p=dict(root=(-14-6*math.sin(t*7)*des,0,8*math.sin(t*5.2)*(.35+.65*des)),spine=(-6*des,0,0),head=(12-4*cr,8*math.sin(t*3)*des,0),thighL=(-46-26*math.sin(a)*des+16*cr,0,14),thighR=(-52+26*math.sin(a)*des+16*cr,0,-14),shinL=(58,0,0),shinR=(46,0,0),bob=0)
    kw=cruzados(cr,dict(R=(-2.7,7.1+.6*math.sin(a),1.),L=(2.7,7.1-.6*math.sin(a),1.)))
    pp,o=no_ar(p,(0,1.4,0),p['root'],0);q,_=dk(pp,face,tuple(o),0,t,wind=1.3,fala=False,sem=('sword',),**kw);L.append(q)
    i=int(np.clip(x-.18,0,4));k=sm((x-.18-i-.72)/.28);md=_mixc(QUEDA[i],QUEDA[min(4,i+1)],k) if x<4.9 else QUEDA[4]
    r=np.random.default_rng(3);n=60;ph=(r.random(n)+t*2.6)%1;an=r.uniform(0,6.28,n);R=r.uniform(4,6.2,n);P=np.stack([R*np.cos(an),1.6+R*np.sin(an),-50+64*ph],1);d=V(0,0,2.4);s=np.stack([-np.sin(an),np.cos(an),0*an],1)*.045;T=np.stack([P-s,P+s,P+d],1);L.append((T,np.tile(srgb('#fff0d8'),(n,1)),np.full(n,.8)))
    return tela(J_(*L),(0,1.9,14.2),(0,1.5,0),58,md,[(-5,8,9,1.1,.85,.6,13)],t=t,ext=14,cen=(0,1,0),v=.35)
@unico
def fundo_poco():
    """o fundo do poco, com parede em volta e a almofada que ele ja deixou la"""
    m=M();r=don.rng;p=srgb('#7a6a66')
    for k in range(15):
        h=1.62
        for i in range(24):
            if math.cos(2*math.pi*(i+.5*(k%2)+.5)/24)>.35: continue
            a0,a1=2*math.pi*(i+.5*(k%2)+.03)/24,2*math.pi*(i+.5*(k%2)+.97)/24;q=9.2+r.uniform(-.12,.16);f=lambda a,y:V(q*math.sin(a),y,q*math.cos(a)-1.5);m.quad(f(a0,k*h),f(a1,k*h),f(a1,k*h+h-.08),f(a0,k*h+h-.08),p*r.uniform(.66,1.06),'x',v=.05)
    for i in range(12,36): a0,a1=2*math.pi*i/48,2*math.pi*(i+1)/48;f=lambda a,y:V(9.5*math.sin(a),y,9.5*math.cos(a)-1.5);m.quad(f(a0,0),f(a1,0),f(a1,25),f(a0,25),p*.25,'x')
    for i in range(-6,7):
        for j in range(-6,6): box(m,(i*1.75+(.8 if j%2 else 0),-.16,j*1.6),(1.7,.34,1.55),'x',srgb('#5d5256')*r.uniform(.78,1.15))
    lathe(m,[(.02,1.6),(.12,1.95),(.42,2.0),(.62,1.5),(.66,.2)],'x',srgb('#a8322a'),(0,0,0),seg=12,sz=.95);[lathe(m,[(0,.22),(.3,.05)],'x',srgb('#e0a83a'),(1.9*x,.3,1.75*z),seg=6) for x,z in((-.75,.75),(.75,.75),(-.75,-.75),(.75,-.75))]
    for x,z,s in((-5.6,1.5,.8),(5.4,2.6,.6),(4.4,-5.2,1.1),(-4.8,-4.6,.9),(6.6,-1,.7)): rock(m,(x,0,z),s,'#6a5c5c')
    return static(m)
MQUEDA=[1.74,7.07,2.11,.40,.52]   # as maos na queda, e quanto o corpo sai do meio do buraco
def s_bota(u,D,t):
    e=em_('chute');a=HIT+.17;b=2.0;c=e('outros')-.10
    if u<a:   # ele ja esta inclinado; a bota entra pela lateral e acerta
        z=sm(u/a);q,F=cena_beira(u,t,1.,u-HIT,mixe(expr('curioso'),expr('feliz'),rampa(u,.2,.8)),0.,(4*math.sin(u*3.2),0,0),1.,[ponta_b(u)] if u<.42 else ())
        if u>HIT: q=J_(q,burst(PB+V(0,4.2,0)-DIR*.4,u-HIT,34,'#ffe2a8',3,13,.20,.5))
        return tela(q,mix(CAMB[0],CAMB[0]+V(.7,-.7,-2.6),z),CAMB[1],CAMB[2],'beira',F,t=t,ext=26,cen=(-1,2,0),shake=.45*max(0,1-abs(u-HIT-.02)/.09))
    if u<b:   # de dentro do buraco: ele vem para cima da camera, e o malandro da tchau la de cima
        x=(u-a)/(b-a);k=x**1.9;gi=(96+26*x,0,-16+38*x);p=dict(idle(t),spine=(-14,0,0),head=(-34+14*x,0,8*math.sin(t*9)),thighL=(18-30*math.sin(t*19),0,12),thighR=(18+30*math.sin(t*19),0,-12),shinL=(50,0,0),shinR=(34,0,0));pp,o=no_ar(p,mix((2.3+MQUEDA[3],.2,2.2+MQUEDA[4]),(3.4+MQUEDA[3],-15.6,2.1+MQUEDA[4]),k),gi,60*(1-x))
        q,_=dk(pp,'surpreso',tuple(o),60*(1-x),t,wind=1.2,fala=False,maos='aberta',hand=(('R',(-MQUEDA[0],MQUEDA[1]+.3*math.sin(t*21),MQUEDA[2])),('L',(MQUEDA[0],MQUEDA[1]-.3*math.sin(t*21),MQUEDA[2]))))
        la=tp(parado(t,head=(4,0,6*math.sin(t*6))),'sorrisao',(-.75,.1,-4.95),0,t,R=rot('y',10)@rot('x',46),**tchau(t,'R',1.,13));f=pisca(t)
        return tela(J_(ruina_b(),q,la),(.2,-19.5,3.1),(-.1,0,.0),52,'poco',[(0,-15,3,2.6*f,1.7*f,.6*f,11),(-2,-1,3,1.5,1.1,.8,12)],t=t,ext=20,cen=(0,-6,0),shake=.06)
    if u<c: x=(u-b)/(c-b)*5.0;return queda5(x,t,u,mixe(expr('surpreso'),expr('bravo',pal=.42,palL=.42,palR=.42),rampa(x,1.2,2.4)))
    # o fundo: ele ja conhece o lugar
    w=u-c;q0=max(0,1-w/.10);am=math.exp(-w*7)*math.cos(w*22);z=sm(w/(D-c));og=e('nunca')+.10;vai=rampa(u,og+.15,og+.55);ri=rampa(u,e('cinco')-.18,e('cinco')+.05)*(1-rampa(u,e('você')-.10,e('você')+.2))
    p=dict(sitp(t),bob=-3.55+5*q0-.30*am,spine=(2+6*max(0,am),-6*ri+10*vai,0),head=(10+6*am,-34*ri+40*vai,0),thighL=(-80,0,20),thighR=(-80,0,-20),shinL=(68,0,0),shinR=(68,0,0));fc=mixe(mixe(expr('serio',pal=.46),expr('ironico',ox=-.10),ri),expr('feliz',ox=.10),vai)
    q,_=dk(p,fc,(0,.55,0),0,t,fala=False,wind=.1+.8*q0,sem=('sword',),**cruzados(1.))
    n=int(np.clip((u-e('cinco')+.05)/.085,0,5));ris=riscos(5,1,(3,3),0,'#efe2c8');br=1.6*rampa(u,e('cinco')-.05,e('jogos')) *(1-rampa(u,e('você'),e('você')+.4))
    if n: ris=put(lum(riscos(5,1,(3,3),0,'#ffd08a'),br+.05),(-3.9,10.6,-8.75),20,2.9)
    else: ris=put(ris,(-3.9,10.6,-8.75),20,2.9)
    P=V(3.7,.8,-5.6);eye=mix((.2,6.0,20.0),(.5,5.6,17.6),z);s_,F=isca(P,t,eye,rampa(u,og,og+.12),.95,og)
    po=[poeirao((0,.2,0),w,46,5,.42,1.5,'#a8988c',.42)];return tela(J_(fundo_poco(),q,ris,s_,*po),eye,mix((0,4.6,0),(.35,4.4,0),z),46,'poco',[(-4,12,9,1.35,1.05,.95,16),(3,9,-5,.6,.5,.6,12),*F],t=t,ext=16,cen=(0,4,0),shake=.35*q0)
# ---- 2. a receita da pegadinha, na mesma beira
PER=np.cross(DIR,V(0,1,0))   # de onde se ve a cena de lado, com ele olhando para a direita da tela
def s_receita(u,D,t):
    e=em_('receita');b=e('você')-.12;c=e('do')-.10;d=e('você',1)-.12;br=e('brilho')-.02
    if u<b:   # de cima, como um mapa: ele vai para o buraco, e o malandro vai atras na ponta do pe
        k=u/b;d0=9.6-4.4*k;q,_=dk(dict(walk(u*7.2,.8),head=(4,0,0)),'feliz',tuple(-DIR*(d0+.6)),YB,t,fala=False);la=tp(na_ponta(u*10.5),'sorrisao',-DIR*(d0+5.6),YB,t,maos='garra');s_,F=isca(ISCA*V(.4,1.,.4),t,(2,30,14),1.2,1.7)
        return tela(J_(ruina_b(),q,la,s_),mix((-6.2,29,25),(-4.6,25,22),sm(k)),mix((-7.6,0,4.6),(-6.2,0,3.8),sm(k)),47,'beira',[*luz_beira(t),*F,(ISCA[0],2,ISCA[2],2.2,1.4,.5,8)],t=t,ext=28,cen=(-4,0,0))
    lz=rampa(u,br-.03,br+.12);f=pisca(t,t-u+br)
    if u<d:   # do outro lado do buraco: o brilho, o malandro chega do lado e aponta, e o brilho ganha
        k=rampa(u,b,b+.85);an=1-rampa(u,b+.6,b+.95);x=u-c;lk=lambda *P:sum(s_*rampa(u,h,h+.22) for h,s_ in P);g=lk((e('sujeito')-.25,1),(e('diz')+.05,-1),(e('pode')-.02,.8),(e('olhar'),-.8));des=lk((e('sujeito')-.1,1),(e('diz')+.1,-1))
        lean=.22*rampa(u,br+.1,br+.5)*(1-.6*rampa(u,c,c+.3))+.42*rampa(u,e('amigo')+.05,e('amigo')+.55);lado=-PER*2.25*rampa(u,b+.2,c-.2);o=-DIR*(5.3+3.6*(1-k))+lado;p=pm(espia(lean,t),dict(walk(u*7.2,.7)),an) if an>.01 else espia(lean,t);p['head']=tuple(V(*p['head'])+V(4-6*g-6*rampa(u,e('olhar'),e('amigo'))+10*rampa(u,e('buraco')-.05,e('buraco')+.2)*(1-rampa(u,c-.3,c)),-44*g,9*rampa(u,e('embaixo')-.1,e('embaixo')+.15)*(1-rampa(u,br,br+.2))))
        fc=mixe(mixe(expr('curioso'),expr('serio',pal=.40,ox=-.10),des),expr('feliz',oy=-.07,olho=1.2,iris=1.25,pal=0,ab=.42,baixo=.12),rampa(u,e('olhar')+.05,e('amigo')+.1) if u>c else 0);q,_=dk(p,fc,tuple(o),YB,t,fala=False,wind=.2)
        z=rampa(u,c-.45,c+.35);eye=mix(DIR*15+PER*1.0+V(0,8.6,0),DIR*15.2+V(0,8.8,0),z);at=mix(-DIR*3.4+V(0,2.9,0),-DIR*4.6+V(0,4.4,0),z);P=mix(DIR*.2+PER*.2+V(0,-1.2,0),DIR*1.2+V(0,-.2,0),z);s_,F=isca(P,t,eye,lz,mix(1.35,1.1,z),t-u+br);L=[ruina_b(),q,s_];h0_=b+.55
        LA=-DIR*5.6+PER*2.45
        if h0_<u<c-.22: k_=(u-h0_)/(c-.22-h0_);L.append(tp(na_ponta(u*9.5,head=(-4,20,0)),'assobio',-DIR*12.5+PER*mix(-8.5,8.8,k_),YB-90,t,maos='garra'))   # passa la atras, na ponta dos pes
        if x>-.22:   # chega do lado, todo simpatico, e aponta para baixo
            en=rampa(x,-.22,.42);ap=rampa(u,e('pode')-.20,e('pode')+.06);ac=rampa(x,.45,.65)*(1-rampa(u,e('diz')+.05,e('pode')-.15));no=.5*max(0,math.sin((u-e('simpático'))*9))*(u<e('diz'));fim=rampa(u,e('amigo')+.1,e('amigo')+.5)
            pt=pm(corre(u*13,.6),parado(t,head=(4*no+8*ap,34*(1-ap)+14*ap,5*(1-ap)),spine=(3+3*ap,16*ap,0)),rampa(en,.72,1.));kw={}
            if ap>0: kw=dict(hand=(('L',tuple(mix((1.7,4.3,.9),(1.35,5.55,2.15),ap))),),maos={'L':('solta','apontar',ap)},pulso={'L':((-.18,-.62,.78),(-.1,-.78,-.62),ap)})
            elif ac>0: kw=tchau(t,'R',ac,9)
            L.append(tp(pt,'simpatico' if fim<.5 else 'sorrisao',LA+PER*7.*(1-en),YB-90*(1-rampa(en,.55,.95)),t,**kw))
        return tela(J_(*L),eye,at,mix(46,45,z),'beira',[*luz_beira(t),*F,(*(-DIR*2.4+V(0,3.6,0)),1.7*f*lz,1.08*f*lz,.36*f*lz,7)],t=t,ext=24,cen=(-2,2,0))
    # de lado, em camera lenta: ele olha, o malandro da dois passos para tras, e corre
    x=u-d;b0=e('bota')-.06;le=rampa(x,.0,.7);p=espia(.7+.5*le,t*.5);o=PB+DIR*.5*le;hit=b0+.80;eye=PB-DIR*1.1+PER*29+V(0,6.8,0);at=PB-DIR*1.0+V(0,3.6,0);z=sm(x/(D-d))
    q,_=dk(p,expr('feliz',oy=-.10,olho=1.1),tuple(o),YB,t*.45,fala=False,wind=.12);s_,F=isca(PB+DIR*4.6+V(0,-.35,0),t*.7,eye,1.2,1.6);Q=PB+DIR*.35
    if u<b0-.02:   # dois passos calmos para tras, com um sorriso para a camera
        w=x/(b0-d);ps=2*min(1,max(0,(w-.10)/.72));n=min(1,int(ps));f_=sm(min(1,ps-n));bk=(n+f_)/2;S=math.sin(f_*math.pi);pt=parado(t,spine=(4,0,0),head=(-2,-52*rampa(w,.0,.2)*(1-rampa(w,.86,1.)),4),bob=-.12*S);L_,R_=('L','R') if n==0 else ('R','L');pt.update({'thigh'+L_:(26*S,0,0),'shin'+L_:(34*S,0,0),'thigh'+R_:(-14*S,0,0),'shin'+R_:(6*S,0,0)})
        if w>.86: pt=pm(pt,dict(corre(0,.8)),rampa(w,.86,1.))
        la=tp(pt,'assobio' if .12<w<.62 else 'sorrisao',Q-DIR*(3.9+2.7*bk),YB,t)
    else: la=t_chuta(u-hit,Q,YB,t,3.75,.80,2.7)
    po=[poeirao(tuple(Q-DIR*7.2),(u-b0+.05)*.45,26,6,.22,1.,'#8a7470',.55)] if u>b0 else []
    return tela(J_(ruina_b(),q,la,s_,*po),mix(eye,eye-PER*1.4,z),at,44,'beira',[*luz_beira(t),*F,(*(PB+DIR*2.4+V(0,3.2,0)),1.9,1.2,.4,6),(*(PB-DIR*7+PER*7+V(0,7,0)),1.2,.85,.62,12)],t=t,ext=24,cen=tuple(PB-DIR*3))
# ---- 3. a ficha dele, o calendario ate 2008, e o pe do robo
@unico
def parede_ficha():
    """parede de pedra com a regua pintada, como em foto de ficha"""
    m=M();c=srgb('#e8dcc0')
    for i in range(6): box(m,(0,1.7*i+1.0,.08),(17,.09,.05),'x',c*(.8 if i%2 else 1.1));q=None
    return J_(muro(-24,24,40,'#6e5f5a'),static(m),*[put(letras(str(2*i+2),.8,.03,'#e8dcc0'),(6.6,1.7*i+1.12,.10)) for i in range(6)])
@unico
def folha_ano(a,w=6.4,h=6.6):
    """folha de calendario com o ano, o alto na origem"""
    m=M();m.quad(V(-w/2,-h,0),V(w/2,-h,0),V(w/2,0,0),V(-w/2,0,0),srgb('#eadfc2'),'x',v=.01);m.quad(V(w/2,-h,-.02),V(-w/2,-h,-.02),V(-w/2,0,-.02),V(w/2,0,-.02),srgb('#eadfc2')*.7,'x',v=.01);box(m,(0,-.75,.01),(w-.2,1.2,.04),'x',srgb('#a3262a'));[box(m,(x,-.4,.06),(.22,.6,.12),'x',srgb('#6a6e78')) for x in(-1.8,1.8)]
    q=letras(str(a),2.6,.05,'#3a211a');f=min(1,(w-.7)/np.ptp(q[0][...,0]));return J_(static(m),put(q,(0,-3.95-1.3*f,.04),0,f))
ANOS=[2026,2023,2020,2017,2014,2012,2010,2009,2008]
def cal_volta(x,o,s):
    """as folhas voltam do chao para a parede, do ano mais novo ao mais velho. x: quantas ja voltaram"""
    n=len(ANOS)-1;x=min(max(x,0),n);i=int(min(x,n-1e-6));f=x-i;m=M();box(m,(0,-3.2,-.25),(7.2,7.4,.35),'x',srgb('#4a2f22'));L=[static(m),put(folha_ano(ANOS[i] if x<n else ANOS[n]),(0,0,.02))]
    if x<n:   # a proxima folha chega voando de baixo e cobre
        for j in range(3):
            g=f-j*.33 if j==0 else f-1+(.33*(3-j))
            if j and not 0<g<1: continue
            if i+j+1>n: continue
            k=sm(min(1,max(0,g if j==0 else g)));q=1-k;L.append(put(folha_ano(ANOS[i+j+1]),V(2.4*q*math.sin(i+j),-8.5*q-(1-math.cos(q*3))*1.2,.06+2.0*math.sin(q*math.pi*.5)),R=rot('x',-150*q)@rot('z',34*q*(1 if (i+j)%2 else -1))))
    return put(J_(*L),o,0,s)
def robo_bota(pose,o=(0,0,0),yaw=0,s=2.,luz=1.,hand=None,face='sorrisao',t=0.):
    """o robo do video do porco com a cabeca careca do Patches saindo pelo alto, o pano no pescoco e as botas dele"""
    from gigantes import _robo
    q,I_=robo(pose,o,yaw,s,luz,hand);k=~np.isin(_robo()[3],('shinR','footR','shinL','footL','head','hat'));q=(q[0][k],q[1][k],q[2][k]) if len(k)==len(q[2]) else (q[0][:len(k)][k],q[1][:len(k)][k],q[2][:len(k)][k]);L=[q];B=bota_patches();g=I_['g']
    for sg,N in((-1,'R'),(1,'L')): R,b=I_['W']['shin'+N];c=R@V(sg*1.12,-.02,-.30)+b;L.append((g((B[0]*1.02)@R.T+c),B[1],B[2]))
    R,b=I_['W']['head'];h=cabeca_patches(face,t=t);L.append((g((h[0]*1.20)@R.T+R@V(0,7.55,.05)+b),h[1],h[2]));return join(*L),I_
@unico
def fuzil():
    """a arma que o robo larga: cano para +z, punho na origem"""
    m=M();a,b=srgb('#3a4048'),srgb('#8a5a3a');box(m,(0,.35,.3),(.8,1.0,3.4),'x',a);box(m,(0,-.35,-.1),(.5,1.0,.7),'x',b,rot('x',12));box(m,(0,.25,-2.0),(.6,1.3,1.4),'x',b);lathe(m,[(0,.34),(3.6,.30),(3.7,.46),(4.5,.46),(4.6,.30)],'x',a*1.25,(0,.42,1.9),rot('x',90),seg=9);box(m,(0,1.15,.4),(.3,.5,1.6),'x',a*.8);return static(m)

G.update(ficha=dict(sun=(.2,.6,.8),sunc=(.85,.72,.58,.55),amb=((.09,.075,.07),(.19,.17,.18)),fog=((.05,.04,.045),.004,(.05,.04,.045),.9),expo=1.22,bloom=.5),
 hangar=dict(sun=(-.45,.42,.55),sunc=(1.25,.72,.42,.8),amb=((.09,.07,.075),(.19,.16,.20)),fog=((.44,.24,.15),.0062,(.12,.10,.17),.95),expo=1.18,bloom=.55))
@unico
def chao_hangar():
    m=M();r=don.rng
    for x,z,w,h in((-26,-42,14,30),(24,-50,16,42),(-48,-70,20,48),(52,-74,22,36),(2,-86,22,26)):
        c=srgb('#6a5a58')*r.uniform(.8,1.1);box(m,(x,h/2-1,z),(w,h,w*.8),'x',c)
        for i in range(int(w/3)):
            for j in range(int(h/4)): box(m,(x-w/2+1.6+3*i,3+4*j,z+w*.4+.05),(1.4,2.0,.12),'x',c*(.35 if r.random()<.8 else 1.6))
    [rock(m,(r.uniform(-30,30),-.2,r.uniform(-34,-8)),r.uniform(.6,2.4),'#7a6456') for _ in range(16)];return join(static(ground('#8a6c58',150,48,16,.3,20)),static(m))
def s_nome_dele(u,D,t):
    e=em_('nome-dele');b=e('apronta')-.08;c=e('só')-.10
    if u<b:   # a ficha: ele de corpo inteiro, com o nome do lado, e a sacola que nao cabe atras das costas
        p0=e('patches');pl=u-(p0-.06);sw=9*math.exp(-3.2*max(0,pl))*math.cos(9*max(0,pl)) if pl>0 else 0;dy=8*(1-min(1,max(0,(pl+.22)/.22)))**2;vi=rampa(u,.12,.42);bal=math.sin(u*7)*vi*(1-rampa(u,p0-.1,p0+.1));bx=1.62
        la=tp(parado(t,spine=(-4*vi,-8*bal,-5*bal),head=(2,-10*bal-22*rampa(u,p0,p0+.25),6*bal),armL=(16*vi,0,30*vi+4),armR=(16*vi,0,-30*vi-4),foreL=(-46*vi-10,0,0),foreR=(-46*vi-10,0,0)),cara_patches('assobio' if .30<u<p0+.05 else 'sorrisao',ox=.9*(u<p0)*math.copysign(1,bal+.01) if u>.3 else 0),(bx+.18*bal,0,4.4),-58*(1-vi),t,s=1.02,sacola=1.32,maos='aberta')
        fl=max(0,1-abs(u-p0-.34)/.09);z=sm(u/b);return tela(J_(parede_ficha(),la,put(tabua_nome(),(-2.95,2.25+dy,4.2),0,.80,rot('z',sw*.4))),mix((-.2,6.4,25.5),(-.2,6.1,23.5),z),(-.2,4.7,0),44,'ficha',[(4,10,14,1.3+5*fl,1.05+5*fl,.8+5*fl,18)],t=t,ext=16,cen=(0,4,2),expo=1.22+.9*fl)
    if u<c:   # o calendario corre para tras ate 2008, e ele anda em cima
        x=(u-b)/(e('oito')-.02-b);k=min(1,max(0,x));n=(k**1.25)*(len(ANOS)-1);ba=max(0,u-e('oito')+.02);z=sm((u-b)/(c-b));pt=pm(dict(walk(u*11,.9),head=(-4,-34,0)),parado(t,head=(4,0,0)),rampa(k,.92,1.))
        la=tp(pt,'sorrisao' if k>=1 else 'assobio',(mix(-2.4,2.3,k),10.36,1.35),mix(90,-6,rampa(ba,0,.22)),t,s=.47,**(tchau(t,'L',rampa(ba,.05,.25)) if ba>.05 else {}))
        return tela(J_(muro(-24,24,40,'#6e5f5a'),cal_volta(n,(0,10.2,.6),1.0),la),mix((.6,8.6,21.0),(.2,8.6,19.4),z),(0,8.1,0),46,'ficha',[(5,13,14,1.0,.78,.55,18)],t=t,ext=16,cen=(0,6,2),shake=.30*max(0,1-ba/.14)*(ba>0))
    # ele cresce ate virar um robo gigante, com a mesma careca e as mesmas botas
    g1,g2,g3=e('começo'),e('ele',1)-.02,e('pilotava')+.02;r1=e('robô')-.12;pul=lambda h,d=.16:min(1,max(0,(u-h)/d));est=lambda h:1+.12*math.sin(min(1,max(0,(u-h)/.32))*math.pi)*(1 if u>h else 0)
    s=.95+.45*pul(g1)+.75*pul(g2)+1.1*pul(g3);s*=est(g1)*est(g2);up=rampa(u,g1-.1,g1+.4)*.18+rampa(u,g2-.1,g2+.3)*.27+.55*rampa(u,g3-.05,g3+.42);vr=u>=g3+.16
    dd=V(-3.7,0,9.5);po=dict(idle(t),spine=(4-12*up,20,0),head=(2-34*up,16,0));q,_=dk(po,mixe(expr('curioso'),expr('surpreso',ox=.10,oy=.06),rampa(u,g2,g2+.2)),tuple(dd),24,t,fala=False,wind=.2+.5*max(0,1-abs(u-r1)/.3),sem=('sword',));S=3.9;o=V(1.9,0,-1.)
    if vr: l=rampa(u,r1-.05,r1+.10);rb,_=robo_bota(dict(idle(t),head=(14*l,-10*l,0),armL=(-6,0,14),armR=(-6,0,-14)),tuple(o),-6,S*(1+.05*math.sin(min(1,(u-g3-.16)/.3)*math.pi)),.08+1.0*l)
    else: rb=tp(parado(t,armL=(0,0,14+16*pul(g1)),armR=(0,0,-14-16*pul(g1)),foreL=(-40,0,0),foreR=(-40,0,0)),'sorrisao',tuple(o),-6,t,s=s,maos='punho')
    eye=mix((-.8,5.6,30.0),(-7.5,2.8,40.0),up);at=mix((.4,5.4,0),(1.2,17.6,0),up);sh=.26*sum(max(0,1-abs(u-h-.10)/.13) for h in(g1,g2,g3))+.4*max(0,1-abs(u-r1)/.2)*(u>r1-.03)
    return tela(J_(chao_hangar(),q,rb,*[poeirao((1.9,.1,2.5),u-h-.04,44,i,.42+.2*i,1.4,'#a08470',.6) for i,h in enumerate((g1,g2,g3))],poeirao((1.9,mix(6,16,.5),4.),u-g3-.04,70,7,.95,1.1,'#c8a888',.45)),eye,at,mix(44,62,up),'hangar',[(-9,9,20,1.4,1.0,.7,18)],t=t,ext=mix(20,46,up),cen=(1,mix(4,20,up),0),shake=sh)
# ---- 4. o robo que atira de longe e foge
@unico
def predio_g():
    """predio de concreto partido, o esconderijo do robo: 14 de largura, 40 de altura, frente em z=0"""
    m=M();r=don.rng;c=srgb('#8a7468')
    for i in range(7):
        for j in range(13):
            if j>9 and (i<j-8 or i>13-j+2): continue
            box(m,(-6+2*i,1.6+3.1*j,-3),(1.96,3.04,6),'x',c*r.uniform(.8,1.12));(i%2 and j%2 and r.random()<.8) and box(m,(-6+2*i,1.9+3.1*j,.06),(1.1,1.7,.1),'x',c*.30)
    [box(m,(r.uniform(-9,9),r.uniform(0,.8),r.uniform(1,4)),V(1.8,1.2,1.4)*r.uniform(.5,1.5),'x',c*r.uniform(.6,1.),eul(*r.uniform(-40,40,3))) for _ in range(16)];return static(m)
@unico
def batalha():
    """deserto de batalha: dunas, colunas de ferro e carcacas"""
    m=M();r=don.rng
    for x,z,h,a in((-16,-26,9,14),(-9,-46,14,-10),(26,-34,12,8),(-30,-40,18,5),(15,-12,3.4,30)): box(m,(x,h/2-1,z),(1.6,h,1.6),'x',srgb('#5f5550'),eul(a,r.uniform(0,90),a*.6));box(m,(x+1.2,h*.6,z),(5,1.0,1.0),'x',srgb('#5f5550'),eul(0,r.uniform(0,90),20))
    for x,z,w in((-13,-14,3.2),(12,2,2.)): lathe(m,[(-.4,w),(w*.3,w*.8),(w*.55,w*.3)],'x',srgb('#6f625a'),(x,0,z),eul(12,0,8),seg=7)
    return J_(deserto(),static(m))
PRE=V(13,-1,-84)
def pose_corre(ph,**k):
    from povo import corre
    return corre(ph,1.,**k)
def s_robo_medroso(u,D,t):
    e=em_('robo-medroso');tr=e('atirava')+.02;b=e('lá')-.12;c=e('se')-.12;d=e('desistia')-.12;SL=[(-7,9,12,.9,.65,.45,18)];po=stance(1.,head=(-4,10,0));PQ=.30   # o predio, pequeno demais para ele
    if u<b:   # o tiro raspa no chapeu
        x=u-tr;z=sm(u/b);k=min(1,max(0,x/.75));he=0 if x<0 else 1;L=[J_(batalha(),put(predio_g(),PRE,0,PQ))]
        fc=mixe(expr('determinado'),expr('surpreso'),rampa(x,0,.06)-0) ;pp=pm(po,dict(stance(1.),head=(10,-6,0),spine=(18,-8,0),bob=-1.3),rampa(x,.0,.10)*(1-.4*rampa(x,.7,1.)));q,W,_=dk_esp(pp,fc,(-.2,0,2.6),16,t,fala=False,wind=.55,sem=('hat',) if he else ());L.append(q)
        if he:   # o chapeu sobe girando e volta para a cabeca
            from duelo import no_chapeu
            L.append(no_chapeu(W,2.7*4*k*(1-k),(0,0,360*sm(k))))
        if -.01<x<.16: k_=(x+.01)/.17;P0=mix(V(9,9.6,-40),V(-6,8.1,30),k_);dd=V(-6,8.1,30)-V(9,9.6,-40);dd/=np.linalg.norm(dd);m=M();spike(m,P0-dd*16,P0,.42,'x',srgb('#ffd98a'),4,.6);L.append(lum(static(m),3.2))
        if -.05<x<.12: L.append(brilhinho(PRE+V(-6.0,14.,4),1-abs(x)/.13,(0,6,20),9,'#ffe0a0'))
        if 0<x<.6: L.append(burst((-.9,9.0,2.8),x,26,'#ffd98a',4,9,.13,.55))
        return tela(J_(*L),mix((2.4,6.4,19.5),(1.6,6.2,16.8),z),mix((.2,4.8,0),(.1,4.9,0),z),44,'areia',SL,t=t,ext=24,cen=(0,4,0),shake=.30*max(0,1-abs(x-.03)/.14))
    if u<d:   # la longe, o robo careca atras de um predio pequeno demais
        x=u-b;z=rampa(u,b+.25,e('longe')+.45);es=rampa(u,e('escondido')-.25,e('escondido')+.30);ap=rampa(u,e('apertava')-.10,e('apertava')+.12);L=[batalha(),put(predio_g(),PRE,0,PQ)]
        ro=PRE+V(-3.4*(1-es)+.35*math.sin(t*2.2)*es,0,-6.);tre=.12*math.sin(t*47)*max(ap,.4*es);pk=math.sin(t*2.6)*es*(1-ap)
        rb,I_=robo_bota(dict(idle(t),bob=-.9*es,spine=(8*es,0,9*pk),head=(6*es,14*pk,8*pk),thighL=(-26*es,0,5),shinL=(38*es,0,0),thighR=(-26*es,0,-5),shinR=(38*es,0,0)),tuple(ro+V(tre,0,0)),0,1.75,1.,hand=(('L',(1.9,5.0,1.9)),));L.append(rb)
        R_,b_=I_['W']['handL'];c_,_=palma(I_['W'],'L',0);L.append(put(fuzil(),I_['g'](c_+V(0,0,.2)),0,1.75,rot('x',-4+6*math.sin(t*3))))
        if not es and x>.0 and (x%.9)<.10: L.append(brilhinho(ro+V(3.4,9.0,14),1.,(0,6,20),6,'#ffe0a0'))
        if u<c: q,_=dk(dict(idle(t),head=(-6,8,0),spine=(-4,0,0)),None,(-5.2,0,9),172,t,fala=False,wind=.5);L.append(q);eye=mix((-6.0,9.6,24.0),(-1.5,9.6,-34.0),z);at=mix((1.5,6.2,-20),PRE+V(-1,7.0,0),z);fv=mix(44,36,z)
        else: eye=V(1.5,9.6,-33+1.5*rampa(u,c,d));at=PRE+V(-1.5,6.6,0);fv=36
        q2=None
        if u>=c: k=rampa(u,c+.02,c+.42);q2,_,_=dk_esp(stance(.4+.6*k),None,(3.5,0,-57-3*k),165,t,fala=False,wind=.4)   # ele da um passo, bem no primeiro plano, e o robo treme
        return tela(J_(*L,q2),eye,at,fv,'areia',SL,t=t,ext=mix(30,30,z),cen=tuple(mix((0,4,0),PRE+V(-6,6,6),z if u<c else 1)),shake=.12*max(0,1-abs(u-c-.40)/.12))
    x=u-d;z=sm(x/(D-d));f=x*2.05;p=pose_corre(f*6.283*.62,head=(-8,18*math.sin(t*5),0))   # larga a arma e foge
    LG=lambda h:V(mix(3.5,-15,sm(h/(D-d))),0,mix(-42,-118,(h/(D-d))**.9));ro=LG(x);yw=194
    rb,_=robo_bota(p,tuple(ro+V(0,.9*abs(math.sin(f*6.283*.62)),0)),yw,1.75,1.,hand=(('L',(2.75,7.9+.3*math.sin(t*17),.6)),('R',(-2.75,7.9+.3*math.cos(t*17),.6))));L=[batalha(),put(predio_g(),PRE,0,PQ),rb]
    k=min(1,x/.42);L.append(put(fuzil(),mix(V(4.5,9.,-36),V(9.5,.9,-38),k)+V(0,3.2*math.sin(k*math.pi),0),0,1.75,rot('y',64)@rot('x',-520*(1-k))@rot('z',86*k)));x>.40 and L.append(poeirao((9.5,.2,-38),x-.40,22,9,.34,1.1,'#d0a878',.7))
    for i in range(7): h=.10+.42*i;L.append(poeirao(tuple(LG(h)),x-h,22,i,.34,1.1,'#d0a878',.75))
    dq=rampa(u,e('embora')-.05,e('embora')+.3)
    if dq<.02: q,_,_=dk_esp(stance(1.),expr('ironico'),(-2.4,0,4.4),172,t,fala=False,wind=.5)
    else: q,_=dk(pm(stance(1.),dict(idle(t),spine=(-2,0,0),head=(0,-26*dq,6*dq)),dq),expr('ironico'),(-2.4+.7*dq,0,4.4),172-128*dq,t,fala=False,wind=.5,hand=(('R',(-1.95-.35*dq,4.9+.5*dq,1.2)),('L',(1.95+.35*dq,4.9+.5*dq,1.2))),maos='aberta',pulso={'R':((-1,.15,.4),(0,1,.1)),'L':((1,.15,.4),(0,1,.1))})
    L.append(q)
    return tela(J_(*L),mix((1.2,8.4,20.0),(.8,8.0,18.4),z),mix((.6,5.4,-10),(-.6,5.2,-10),z),44,'areia',SL,t=t,ext=34,cen=(-1,4,-12),shake=.10*max(0,math.cos(f*12.566*.62))*(1-z))
# ---- 5. as duas setas iguais
G.update(castelo=dict(sun=(-.35,.62,.55),sunc=(.60,.62,.68,.55),amb=((.085,.085,.10),(.19,.20,.235)),fog=((.27,.29,.34),.0115,(.17,.185,.24),.92),expo=1.26,bloom=.5))
XF=((-3.4,.6),(8.0,12.0))   # os dois buracos, em x
@unico
def castelo_n():
    """castelo na nevoa, com o caminho de laje e dois buracos no caminho"""
    m=M();r=don.rng
    for x,z,h,w in((-20,-30,34,4.6),(-6,-34,46,5.4),(9,-33,40,5.0),(24,-31,36,4.8),(38,-34,30,4.4),(-36,-34,28,4.4)): torre(m,x,z,h,w,int(abs(x))*3+1,'#5a5e6a')
    blocos(m,-44,46,0,15,-28,srgb('#5d616c'),4,None,(1.9,2.6),(3.,5.),.08);[box(m,(-43+3.4*i,16,-28),(1.9,2.4,1.6),'x',srgb('#5d616c')) for i in range(27)]
    vazio=lambda x0,x1:any(a-.05<(x0+x1)/2<b+.05 for a,b in XF)
    for i in range(-34,40):
        for j in range(-9,9):
            x0=i*1.4;z=j*1.7
            if vazio(x0,x0+1.4) and -2.2<z<3.0: continue
            box(m,(x0+.7,-.2+r.uniform(-.05,.05),z),(1.35,.4,1.64),'x',srgb('#7a7c82')*r.uniform(.72,1.12))
    for a,b in XF:   # o poco
        for s,x in((1,a),(-1,b)): box(m,(x-s*.3,-6.2,.4),(.6,11.6,6),'x',srgb('#4a4c54'))
        box(m,((a+b)/2,-6.2,-2.9),(b-a+.6,11.6,.6),'x',srgb('#53555e'));[box(m,(a+.7+1.1*k,-10.6,-1.5+1.3*j),(.5,2.6,.5),'x',srgb('#9aa0aa'),tap=(.05,.05)) for k in range(4) for j in range(3)]
    [rock(m,(r.uniform(-30,34),0,r.uniform(-14,-6)),r.uniform(.4,1.5),'#686b74') for _ in range(18)];return static(m)
def tampa(i,x):
    """as tabuas que escondem o buraco i, da cor do chao. x: segundos desde que cederam"""
    a,b=XF[i];r=np.random.default_rng(i+5);L=[]
    for k in range(3):
        for j in range(3): c=V(a+.7+k*(b-a-1.4)/2,-.18,-1.4+1.75*j);y=max(0,x-.04*r.random());L.append(slab(c-V(0,17*y*y,0)+V(r.normal()*y,0,0),((b-a)/3*.97,.36,1.7),'#85868b',0,eul(*(r.uniform(-260,260,3)*y)))) if y<1.1 else None
    return J_(*L) if L else None
@unico
def mochila():
    """mochila de aventureiro, aba para cima, costas para -z"""
    m=M();c=srgb('#6d7a4a');box(m,(0,1.35,0),(2.3,2.6,1.4),'x',c,tap=(.9,.9));box(m,(0,1.0,.85),(1.5,1.2,.5),'x',c*.85);box(m,(0,2.75,-.05),(2.4,.35,1.6),'x',srgb('#8a5a34'));[box(m,(s*.6,1.9,.78),(.22,1.7,.12),'x',srgb('#8a5a34')) for s in(-1,1)];[box(m,(s*.6,1.55,.88),(.34,.28,.12),'x',srgb('#d9a540')) for s in(-1,1)];lathe(m,[(-1.3,.42),(1.3,.42)],'x',srgb('#a8523a'),(0,3.25,-.1),rot('z',90),seg=8);return static(m)
@unico
def tranqueira(i):
    m=M()
    if i==0: lathe(m,[(0,.42),(.8,.46),(.82,.36),(.2,.34)],'x',srgb('#8a6a4a'),seg=9);box(m,(.62,.42,0),(.3,.5,.14),'x',srgb('#8a6a4a'))
    if i==1: lathe(m,[(-.4,.15),(-.1,.45),(.25,.42),(.42,.12)],'x',srgb('#c0392c'),seg=8);box(m,(0,.55,0),(.08,.3,.08),'x',srgb('#5a3a24'))
    if i==2: box(m,(0,0,0),(1.0,1.3,.12),'x',srgb('#e2d3ae'));box(m,(0,.1,.07),(.6,.08,.03),'x',srgb('#8a3a2a'),rot('z',30))
    if i==3: lathe(m,[(-.1,.5),(.1,.5)],'x',srgb('#e0a83a'),seg=12)
    if i==4: box(m,(0,0,0),(.5,1.2,.4),'x',srgb('#d8c8a8'));box(m,(.3,-.55,0),(1.1,.3,.42),'x',srgb('#d8c8a8'))
    return static(m)
@unico
def _poste_t():
    m=M();lathe(m,[(0,.22),(7.6,.16)],'x',srgb('#4a3a34'),seg=6);lathe(m,[(7.3,.2),(8.0,.55),(8.1,.5)],'x',srgb('#3a3036'),seg=8);return static(m)
def chama_(x,t): return J_(put(_poste_t(),(x,0,-5)),flame((x,8.0,-5),t+x,.62))
def s_duas_setas(u,D,t):
    from duelo import no_chapeu,chapeu
    e=em_('duas-setas');q1=e('sem')-.02;c1=e('mesmo')-.02;c2=e('ele')-.35;q2=e('mortais')-.06;g=e('olho')-.10;fim=e('cair');cx=mix(mix(-6.0,.4,rampa(u,q1-.3,q1+.8)),mix(.4,8.2,rampa(u,c2+.1,q2-.3))+.9*rampa(u,q2+.1,g+.5),rampa(u,c2,c2+.3));P1,P2=V(-9.3,0,-3.7),V(4.0,0,-3.7);L=[castelo_n(),*[put(seta('TESOURO',poste=11.9),tuple(p),-4,1.0) for p in(P1,P2)],*[chama_(x_,t) for x_ in(-15,-1.6,13.6)],tampa(0,u-q1),tampa(1,u-q2)];F=[(cx-4,9,12,.95,.80,.66,18),*[(x_,8.8,-4.2,1.7,.95,.38,9) for x_ in(-15,-1.6,13.6) if abs(x_-cx)<10]]
    mo=mochila();hx=V(2.9,0,1.0);CAI=dict(hand=(('R',(-2.3,6.9,1.3)),('L',(2.3,6.9,1.3))),maos='aberta',pulso={'R':((-.2,1,.2),(0,.1,1)),'L':((.2,1,.2),(0,.1,1))})
    def don_(po,fc,mv,yw,chap=True,mc=True,torto=0,**k):
        q,W=dk(po,fc,mv,yw,t,fala=False,sem=('sword','hat') if (torto or not chap) else ('sword',),**k);S=[q]
        if chap and torto: S.append(no_chapeu(W,0,(0,0,torto)))
        if mc: R_,b_=W['spine'];S.append(put(mo,R_@V(0,3.9,-1.75)+b_,R=R_@rot('y',180)))
        return J_(*S)
    def com_placa(P,k=1.,olha=0.,ri='simpatico'):   # segura o poste da placa com uma mao e aponta o caminho com a outra
        o=P+V(2.15,0,.35);po=parado(t,hips=(0,0,0),spine=(0,4,-3),head=(0,20+olha,4));ba=.18*math.sin(t*5);return tp(po,ri,o,0,t,hand=(('R',tp_peito(po,P+V(.02,6.15,.30),o)),('L',(2.95,5.75+ba,.9))),maos={'R':'segurar','L':'apontar'},pulso={'R':cabo('R',(0,1,0),(-1,0,.6)),'L':((1,-.12+ba*.4,.12),(0,-1,.1),1)})
    # o que o Patches faz: placa, mochila, outra placa igual, e o chapeu
    p1=P1+V(2.15,0,.35);p2=P2+V(2.15,0,.35);m1=q1+.38;atras=hx+V(0,0,-2.54)
    if u<m1: L.append(com_placa(P1,1,20*rampa(u,q1-.6,q1-.2),'simpatico' if u<q1+.05 else 'sorrisao'))
    elif u<c1-.12: k=(u-m1)/(c1-.12-m1);y=-3.1;p=mix(p1,V(atras[0],0,atras[2]),k);p[2]=min(p[2],-3.9) if -4.6<p[0]<1.6 else p[2];L.append(tp(corre(u*13,.75,head=(-8,24,0)),'sorrisao',p,90,t))
    elif u<c2-.05:   # revira a mochila, e as coisas voam
        rv=(u-c1)*11;po=parado(t,spine=(.3,5*math.sin(rv*.5),0),head=(5,8*math.sin(rv*.5),0),bob=-.5,hips=(0,0,0),thighL=(-24,0,8),thighR=(-24,0,-8),shinL=(30,0,0),shinR=(30,0,0));h=lambda s_,f:tp_peito(po,hx+V(s_*1.0,5.0+.45*max(0,math.sin(rv+f)),0),atras);L.append(tp(po,'sorrisao',atras,0,t,hand=(('L',h(1,0)),('R',h(-1,3.14))),maos='garra',pulso={'L':((-.07,-.37,1),(-.2,-1,-.37),1),'R':((.07,-.37,1),(.2,-1,-.37),1)}))
    elif u<c2+.62: k=(u-c2+.05)/.67;p=mix(atras,p2,k);p[2]=min(p[2],-2.4);L.append(tp(corre(u*13,.75,head=(-8,24,0)),'medo',p,90,t))
    elif u<g+.02: L.append(com_placa(P2,1,-34*rampa(u,c2+.7,c2+.9)*(1-rampa(u,q2-.7,q2-.2))+20*rampa(u,q2-.3,q2),'simpatico' if u<q2+.05 else 'sorrisao'))
    else:   # espera o chapeu cair, com as duas maos
        k=rampa(u,g+.02,g+.62);vo=rampa(u,fim+.20,fim+.55);yw=mix(40,72,k)-26*vo;o=mix(p2,V(6.7,0,-.75),k);y=u-q2;pg=rampa(u,fim-.02,fim+.08);po=pm(na_ponta(u*10),parado(t,hips=(0,0,0),spine=(4,0,0),head=(-16+8*vo,-8-44*vo,0)),rampa(k,.8,1.))
        tr=.10*math.sin(t*16)*(1-pg);H_=lambda s_:mix(V(s_*1.75,4.4,1.2),V(s_*1.71,4.75+tr*s_-.12*pg*math.sin(min(1,max(0,(u-fim)/.3))*math.pi),1.66),k);L.append(tp(po,'sorrisao',o,yw,t,hand=tuple((n,tp_peito(po,o+rot('y',yw)@H_(s_),o,yw)) for n,s_ in(('L',1),('R',-1))),maos=('aberta','segurar',pg),pulso={n:((s_*.05,.67,1),(-s_*.1,1,-.67),max(.01,k)) for n,s_ in(('L',1),('R',-1))}))
        cai=rampa(u,g+.3,fim);ce=o+rot('y',yw)@V(0,0,3.5+1.7*(1-rampa(u,fim-.30,fim-.02)));hp=mix(V(10.0+.7*math.sin(y*3.2),8.4+1.5*math.sin(min(1,y/.5)*math.pi)-.62*max(0,y-.3)*1.55,.4),V(ce[0]+.5*math.sin(y*4)*(1-rampa(u,fim-.6,fim-.1)),7.6-2.5*rampa(u,fim-.55,fim),ce[2]),rampa(u,g+.2,g+1.0));L.append(put(chapeu(),hp,0,1.14,eul(8*math.sin(y*4)*(1-pg),0,12*math.sin(y*3.2)*(1-pg))@rot('y',yw)@rot('x',-20*rampa(u,fim-.3,fim))))
    if u<q1:   # segue a placa, contente
        k=u/q1;x=mix(-12.6,-1.8,k);L.append(don_(dict(walk(u*8.2,.9),head=(-2,-24*rampa(u,.4,.8)*(1-rampa(u,1.4,1.8)),0)),'feliz',(x,0,.9),90,wind=.3))
    elif u<q1+1.0: y=u-q1;L.append(don_(dict(idle(t),thighL=(-30,0,16),thighR=(-10,0,-16),shinL=(40,0,0),shinR=(50,0,0),head=(-16,-50,0)),'surpreso',(-1.5,-16*y*y,.5),76,mc=False,wind=1.4,**CAI))
    if q1<=u<c2+.12:   # a mochila voa e cai na borda
        y=min(1,(u-q1)/.62);sac=.05*math.sin(t*31)*rampa(u,c1-.1,c1)*(1-rampa(u,c2-.15,c2-.05));L.append(put(mo,mix(V(-2.6,6.2,.4),hx,y)+V(sac,3.4*4*y*(1-y)*.6,0),0,1.25,rot('z',-300*(1-y))@rot('z',sac*60)))
        for i in range(5):
            y=u-(c1-.02+.17*i);dur=1.25
            if 0<y<dur: d_=(-1 if i%2 else 1)*(1.6+.5*i);L.append(put(tranqueira(i),hx+V(d_*y*1.5,4.6+8.5*y-11*y*y,.9+1.0*y),0,1.0,eul(200*y+i*40,260*y,170*y)))
    if c2-.10<=u<q2:   # sai do buraco de um pulo, e la vai ele de novo
        x=u-c2;k=min(1,max(0,(x+.10)/.42));an=max(0,(u-c2-.5)/(q2-c2-.5));px=mix(-1.4,2.9,k) if k<1 else mix(2.9,9.6,an);py=mix(-6.0,0,k)+5.0*math.sin(k*math.pi) if k<1 else 0;vt=rampa(u,e('leva'),e('leva')+.2)*(1-rampa(u,e('duas'),e('duas')+.2))
        L.append(don_(dict(walk((u-c2)*8.0,.9 if k>=1 else .3),head=(0,-34*vt,0)),mixe(expr('serio',pal=.45),expr('feliz'),rampa(u,e('leva')+.1,e('leva')+.35)),(px,py,.9),90,torto=14,mc=u>c2+.12,wind=.4))
    if q2<=u<q2+1.0: y=u-q2;L.append(don_(dict(idle(t),thighL=(-30,0,16),thighR=(-10,0,-16),shinL=(40,0,0),shinR=(50,0,0),head=(-10,-60,0)),expr('serio',pal=.52),(9.9,-16*y*y,.5),84,chap=False,mc=True,wind=1.4,**CAI))
    if q2<=u<g+.02: y=u-q2;L.append(put(chapeu(),V(10.0+.7*math.sin(y*3.2),8.4+1.5*math.sin(min(1,y/.5)*math.pi)-.62*max(0,y-.3)*1.55,.4),0,1.14,eul(10*math.sin(y*4),0,14*math.sin(y*3.2))))
    ey=V(cx,7.6,24.5);return tela(J_(*L),ey,(cx,3.7,0),44,'castelo',F,t=t,ext=26,cen=(cx,2,0),shake=.22*(max(0,1-abs(u-q1-.05)/.12)+max(0,1-abs(u-q2-.05)/.12)))
# ---- 6. o Confiavel
G.update(treva=dict(sun=(.2,.9,.3),sunc=(.012,.014,.022,.2),amb=((.004,.004,.006),(.008,.008,.013)),fog=((.004,.004,.007),.02,(.004,.004,.007),.9),expo=1.5,bloom=.7),
 feirinha=dict(sun=(-.45,.65,.6),sunc=(.70,.60,.52,.6),amb=((.075,.065,.08),(.16,.145,.19)),fog=((.10,.08,.105),.010,(.055,.045,.08),.9),expo=1.28,bloom=.55))
@unico
def chao_treva(): return J_(chao_furado(4.0,'#5f5a60','#7a7072',seed=8))
@unico
def loja_p():
    """a lojinha dele: balcao em y=3.9, toldo e um pano escuro no fundo, com lugar para o vendedor atras do balcao"""
    m=M();r=don.rng;md=srgb('#7a5236')
    for x in(-4.2,4.2):
        for z,h in((-3.2,11.4),(1.6,10.0)): box(m,(x,h/2,z),(.42,h,.42),'x',md)
    for i in range(9): box(m,(-3.9+.975*i,1.85,1.4),(.93,3.7,.25),'x',md*r.uniform(.8,1.1))
    box(m,(0,3.80,.7),(9.4,.34,2.6),'x',md*1.45)
    for i in range(10): x0,x1=-4.9+i*.98,-4.9+(i+1)*.98;c=srgb('#8c3a2a') if i%2 else srgb('#c9b487');f=lambda x,z,y:V(x,y,z);m.quad(f(x0,-3.6,11.8),f(x1,-3.6,11.8),f(x1,2.9,10.0),f(x0,2.9,10.0),c,'x');m.quad(f(x1,-3.6,11.7),f(x0,-3.6,11.7),f(x0,2.9,9.9),f(x1,2.9,9.9),c*.4,'x');m.tri(f(x0,2.9,10.0),f(x1,2.9,10.0),f((x0+x1)/2,2.95,9.1),c*.9,'x')
    for i in range(12): x0,x1=-4.2+.7*i,-4.2+.7*(i+1);z0,z1=(-4.2 if i%2 else -3.9),(-3.9 if i%2 else -4.2);m.quad(V(x0,0,z0),V(x1,0,z1),V(x1,11,z1),V(x0,11,z0),srgb('#2c2430')*(1.2 if i%2 else .8),'x')
    for x,z,s in((-6.0,1.2,1.0),(6.2,.6,1.2)): lathe(m,[(0,.9*s),(1.1*s,1.15*s),(2.2*s,.9*s)],'x',md*.9,(x,0,z),seg=10)
    return static(m)
def s_confiavel(u,D,t):
    from duelo import chapeu
    e=em_('confiavel');p1=e('patches')-.05;cf=e('confiável')-.02;c2=e('confiável',1)-.06;ch=e('chuta')+.18;b=e('depois')-.42
    if u<b:   # escuro total: so a lanterna
        an=1-rampa(u,1.25,1.6);xd=mix(-5.4,-1.15,rampa(u,-.4,1.6))+1.15*rampa(u,c2+.45,c2+.95);ca=u-ch;bv=rampa(u,c2,c2+.18)*(1-rampa(u,e('ele')-.05,e('ele')+.25));sm_=rampa(u,p1,p1+.2)*(1-rampa(u,c2,c2+.15));gi=rampa(u,ch-.42,ch-.12)
        po=pm(dict(idle(t),head=(-2,30*sm_-44*gi,4*sm_),spine=(2+6*bv,6*sm_-10*gi,0)),walk(u*6.6,.8),an);yw=mix(16,0,bv);o=V(xd,0,0);lz=1.;L=[put(chao_treva(),(7.2,0,-1.2))]
        if ca<0: q,W=dk(po,mixe(mixe(expr('serio'),expr('curioso'),sm_),expr('bravo'),bv) if not gi else mixe(expr('bravo'),expr('medo',pal=0),gi),tuple(o),yw,t,fala=False,sem=('sword',),wind=.15,hand=('R',mix((-1.45,5.55,2.05),(-1.35,5.75,2.1),bv)),maos={'R':'punho'});h,_=palma(W,'R',.1);la=h+V(0,-.1,0);L+=[q]
        else:
            k=min(1,ca/.55);pp,oo=no_ar(dict(idle(t),thighL=(-60,0,10),shinL=(50,0,0)),V(xd+8.6*k,5.4+2.6*math.sin(k*2.4)-9.5*k**2.2,-.4*k),(0,0,-110*k),40)
            if ca<.75: L.append(dk(pp,'surpreso',tuple(oo),40,t,fala=False,sem=('sword',),wind=1.2,maos='aberta',hand=(('R',(-2.4,7.2,1.1)),('L',(2.4,7.2,1.1))))[0])
            ql=min(1,max(0,ca-.06)/.85);la=V(-1.2+8.4*ql,6.8+3.2*math.sin(ql*2.2)-10.5*ql**2.4-26*max(0,ca-.91),1.6-2.6*ql);lz=1. if ca<.91 else max(0,1-(ca-.91)/.5)
        L.append(put(povo_lampiao(),la,0,1.3,rot('z',10*math.sin(t*4)+(500*max(0,ca) if ca>0 else 0))))
        # ele: o sorriso entra na luz, faz uma reverencia, sai de fininho; e volta por tras para o chute
        be=rampa(u,p1-.55,p1+.02);bs=rampa(u,c2+.05,c2+.75)
        if u<ch-.7 and be>0 and bs<1:
            rv=.75*rampa(u,cf-.05,cf+.22)*(1-rampa(u,c2-.15,c2+.05));xt=mix(7.6,3.5,be)+5.2*bs;pt=na_ponta(u*11,head=(-4,30,0)) if bs>0 else na_ponta(u*11,head=(-4,-10,0),**{k_:T0[k_] for k_ in T0}) if be<.96 else parado(t,spine=(2+24*rv,0,0),head=(-2-6*rv,16*(1-rv),6))
            L.append(tp(pt,'sorrisao',(xt,0,.5),80 if bs>0 else -30,t,**(dict(maos='garra') if bs>0 else {} if be<.96 else dict(hand=(('L',tuple(mix((1.75,3.9,.5),(2.7,5.5,1.0),rv))),),maos={'L':('solta','aberta',rv)},pulso={'L':((1,.2,.4),(0,1,.1),max(.01,rv))}))))
        if u>ch-.60: 
            if ca<.62: L.append(t_chuta(ca,(xd-.1,0,-.35),90,t,3.45,.60,6.,olha=-54))
            else: k=ca-.62;L.append(tp(na_ponta(k*13,head=(-4,-20,0)),'sorrisao',(xd-3.2-5.*max(0,k-.12),0,-.35),90-190*rampa(k,0,.25),t,maos='garra'))
        fl=lz*(1+.10*math.sin(t*13)+.05*math.sin(t*29));eye=mix((1.0,6.4,19.0),(1.2,6.2,16.2),rampa(u,c2+.3,c2+.55)-rampa(u,ch-.4,ch)*1.2);cq=-1.5*rampa(u,ch-.62,ch-.2)*(1-.55*rampa(ca,.1,.5));eye=eye+V(cq,0,1.6*rampa(u,ch-.6,ch-.1));F=[(*(la+V(0,-1.0,.9)),2.3*fl,1.42*fl,.58*fl,6.8)] if lz>.02 else []
        return tela(J_(*L),eye,mix((.95,4.7,0),(.6,5.2,0),bv)+V(cq,0,0),44,'treva',F,t=t,ext=18,cen=(1,4,0),shake=.35*max(0,1-abs(ca-.02)/.10),v=.5)
    # a lojinha, como se nada tivesse acontecido: ele vende para o Donecker o chapeu do Donecker
    x=u-b;v=e('vende')-.05;s1=e('lojinha')-.05;k=rampa(x,.05,.95);an=1-rampa(x,.8,1.05);o=mix(V(-9.6,0,4.9),V(-3.35,0,4.6),k);z=rampa(u,v-.3,v+.5);na=e('nada');ol=rampa(u,na+.1,na+.35);vc=rampa(u,v+.05,v+.25)
    po=pm(dict(idle(t),spine=(4-6*vc*(1-ol),8,0),head=(2+4*vc,-8+6*vc-62*ol,-4*ol)),walk(u*6.4,.7),an);q,W=dk(po,mixe(mixe(expr('bravo',pal=.40),expr('surpreso',oy=-.1),vc),expr('serio',pal=.55,ox=.0),ol),tuple(o),mix(90,58,1-an),t,fala=False,sem=('sword','hat'),wind=.12);r=np.random.default_rng(5);sj=r.random(len(q[2]))<.30;C=q[1].copy();C[sj]=C[sj]*.28+srgb('#4a3a2c')*.45;q=(q[0],C*.86,q[2])
    pc=u-s1;sw=10*math.exp(-3*max(0,pc))*math.cos(9*max(0,pc)) if pc>0 else 0;dy=6*(1-min(1,max(0,(pc+.2)/.2)))**2
    HC_=V(1.95,3.98,1.35);et=u-v;ey_=5*(1-min(1,max(0,(et+.18)/.18)))**2;sq=10*math.exp(-3*max(0,et))*math.cos(10*max(0,et)) if et>0 else 0;L=[put(chapeu(),HC_+V(0,.30,0),0,.98,rot('x',12))]
    if et>-.18: L.append(put(etiqueta('500',1.9,.7,'#f0e2bd'),HC_+V(-.1,1.45+ey_,1.62),0,.62,rot('z',-6+sq)@rot('x',-14)))
    en=rampa(u,e('abre')-.16,e('abre')+.20);over=1+.10*math.sin(min(1,max(0,(u-e('abre')+.16)/.5))*math.pi);of=rampa(u,v-.1,v+.25);asb=rampa(u,na-.1,na+.1);ot=V(1.05,0,-2.35);pt=parado(t,bob=-4.4*(1-en*over) if en<1 else .05*math.sin(t*3),spine=(-6+3*of,-6*of,0),head=(4,-14*(1-of)-10+16*asb,8*of),armL=(-40*(1-en),0,4),armR=(-40*(1-en),0,-4),foreL=(-14-100*(1-en),0,0),foreR=(-14-100*(1-en),0,0),thighL=(-70*(1-en),0,4),thighR=(-70*(1-en),0,-4),shinL=(80*(1-en),0,0),shinR=(80*(1-en),0,0));ab_=.12*math.sin(t*3)
    hl=mix(tp_peito(pt,ot+V(2.75,6.9+ab_,.9),ot),tp_peito(pt,V(3.75,6.0+ab_,-.95),ot),of);hr=mix(tp_peito(pt,ot+V(-2.75,6.9-ab_,.9),ot),tp_peito(pt,V(-1.35,5.35,-.6),ot),of)
    L.append(tp(pt,'assobio' if asb>.5 else 'sorrisao' if of<.5 else 'simpatico',ot,-6,t,hand=(('L',tuple(hl)),('R',tuple(hr))) if en>.5 else None,maos='aberta',pulso={'L':(mix((.5,.9,.2),(-.55,.05,.9),of),mix((0,.1,1),(-.2,1,.1),of),1),'R':(mix((-.5,.9,.2),(-.3,.0,1),of),mix((0,.1,1),(.2,-1,.2),of),1)} if en>.5 else None))
    if asb>.5: L.append(notas((ot[0]+.9,8.9,.4),u-na,3,'#ffe2a0',.8,(.5,1.,.1)))
    eye=mix((-.6,8.0,26.0),(-.3,7.8,22.8),z);at=mix((-.6,6.3,0),(-.35,6.4,0),z)
    return tela(J_(_chao_feira(),loja_p(),put(placa_m('CONFIÁVEL',6.6,1.7,'#a06c40','#fff2cf',1.2,.9),(0.3,14.2+dy,3.0),0,1.0,rot('z',sw)),q,*L),eye,at,44,'feirinha',[(-3,9,10,1.5,1.05,.62,14),(2.5,8.8,3.2,1.2,.75,.34,8)],t=t,ext=20,cen=(0,4,2))
@unico
def _chao_feira():
    m=M();r=don.rng;[box(m,(i*1.9+(.9 if j%2 else 0),-.18,j*1.7),(1.84,.36,1.64),'x',srgb('#5f5560')*r.uniform(.75,1.15)) for i in range(-9,10) for j in range(-6,9)];blocos(m,-26,26,0,20,-9,srgb('#54495a'),4,None,(1.7,2.4),(2.6,4.4),.08);return J_(static(m),put(static(ground('#4a4048',60,24,3,.1,20)),(0,-.3,0)))
from povo import OBJ as _OBJ
povo_lampiao=lambda:_OBJ['lampiao']()[0]
# ---- 7. a sombra do diretor (pessoa real: so a sombra), a lista e o carimbo
G.update(sala_d=dict(sun=(.15,.75,.65),sunc=(.42,.33,.24,.45),amb=((.075,.055,.045),(.15,.115,.10)),fog=((.05,.035,.03),.004,(.04,.03,.03),.9),expo=1.28,bloom=.5))
PRETO='#1a0f12'
@unico
def sala_d(piso=True):
    """escritorio com uma parede lisa e clara em z=0, para sombra, e piso de tabua"""
    m=M();r=don.rng;w=srgb('#c79a66')
    for i in range(-9,9):
        for j in range(8): m.quad(V(3*i,1.2+3.4*j,0),V(3*i+3,1.2+3.4*j,0),V(3*i+3,4.6+3.4*j,0),V(3*i,4.6+3.4*j,0),w*r.uniform(.97,1.03),'x',v=.01)
    box(m,(0,.6,.1),(56,1.3,.35),'x',srgb('#5a3a28'));piso and [box(m,(x,-.15,1.5+5*j),(1.5,.3,5.02),'x',srgb('#6a4630')*g) for x in np.arange(-24,25,1.56) for g in [r.uniform(.8,1.15)] for j in range(8)];return static(m)
def som_(q,z=.05,cor=PRETO):
    """achata uma malha na parede, como sombra"""
    T=q[0].copy();T[...,2]=z;return T,np.tile(srgb(cor),(len(q[2]),1)),np.full(len(q[2]),.001)
def sombra_boneco(pose,o,yaw,s,t=0,z=.05,q=None,**k):
    """a sombra do diretor: gente comum, sem rosto. Devolve malha e a funcao ponto do corpo -> parede"""
    from povo import morador
    a,I_=morador('vulto',pose,'neutro',(0,0,0),yaw,t,**k);P=lambda j,p:V(*(V(*(I_['g'](I_['W'][j][0]@V(*p)+I_['W'][j][1])))*s+V(*o)));return som_((a[0]*s+V(*o),a[1],a[2]),z),P,I_
@unico
def moveis_som(parte=None):
    """a mesa, a cadeira e a luminaria, para virar sombra de perfil (quem senta olha para +x). Origem no pe da cadeira"""
    m=M();c=srgb(PRETO)
    if parte!='cadeira': box(m,(6.6,4.1,0),(8.6,.42,.2),'x',c);[box(m,(x,2,0),(.4,4.1,.2),'x',c) for x in(2.7,10.4)];box(m,(9.4,3.0,0),(2.4,2.0,.2),'x',c)
    if parte!='mesa': box(m,(-.4,2.3,0),(3.4,.6,.2),'x',c);box(m,(-1.9,5.0,0),(.65,5.6,.2),'x',c,rot('z',6));[box(m,(x,1.1,0),(.32,2.3,.2),'x',c,rot('z',g)) for x,g in((-1.6,-7),(.9,7))]
    if parte!='cadeira': lathe(m,[(0,.7),(.2,.7),(.21,.12),(3.2,.12)],'x',c,(9.6,4.3,0),seg=8);box(m,(8.7,7.6,0),(2.1,.16,.2),'x',c,rot('z',-14));lathe(m,[(-.9,1.1),(.2,.35)],'x',c,(7.8,7.6,0),rot('z',-18),seg=8);[box(m,(8.0,4.5+.16*i,0),(1.6-.1*i,.14,.2),'x',c) for i in range(5)]
    return static(m)
def halo(x,y,r=9.5,k=1.,z=.02):
    """o circulo de luz da luminaria na parede"""
    m=M()
    for j,(q,c) in enumerate(((1.,'#d9a864'),(.82,'#e6bd7c'),(.62,'#f2d29a'))):
        for i in range(30): a,b=2*math.pi*i/30,2*math.pi*(i+1)/30;m.tri(V(x,y,z+.004*j),V(x+q*r*math.cos(a),y+q*r*math.sin(a),z+.004*j),V(x+q*r*math.cos(b),y+q*r*math.sin(b),z+.004*j),srgb(c),'x')
    q=static(m);return q[0],q[1]*k,np.full(len(q[2]),.55*k)
LISTA=('DARK SOULS','BLOODBORNE','DARK SOULS III','ELDEN RING')
_tit=unico(lambda i:(lambda q,f:put(q,(-f*q[0][...,0].min(),0,0),0,f))(letras(LISTA[i],1.0,.03,'#2a1712'),1.))
def s_carimbo(u,D,t):
    e=em_('carimbo');a=e('o')-.10;g=e('gosta')-.05;vo=e('volta');b=e('decidiu')-.12;L=[sala_d()]
    if u<a:   # ele de bracos cruzados, e o malandro passando atras sem ser visto
        x=u/a;ida=u/(a*.52);bx=mix(-8.5,8.5,ida) if ida<1 else mix(8.5,-8.5,(ida-1)/.92);la=tp(na_ponta(u*13,head=(-4,(24 if ida<1 else -24),0)),'sorrisao',(bx,0,3.4),90 if ida<1 else -90,t,s=1.12,maos='garra')
        at_=rampa(u,.45,.70)*(1-rampa(u,.80,1.02));at2=rampa(u,1.18,1.42);po=dict(idle(t),head=(0,-58*at_+58*at2,0),spine=(0,-10*at_+10*at2,0));q,_=dk(po,expr('serio',pal=.36),(0,0,8.6),0,t,fala=False,sem=('sword',),wind=.1,**cruzados(1.))
        return tela(J_(*L,halo(0,8,9.5,.55),la,q),mix((.6,7.4,27.5),(.2,7.2,25),sm(x)),(0,5.4,4),43,'sala_d',[(-5,11,17,1.35,.98,.62,17)],t=t,ext=18,cen=(0,4,5))
    ox=V(-5.0,0,0);S=1.18;sent=dict(sitp(t),bob=-1.55,spine=(16,0,0),head=(10,0,0),thighL=(-84,0,4),thighR=(-84,0,-4),shinL=(82,0,0),shinR=(82,0,0),armL=(-30,0,3),foreL=(-46,0,0))
    if u<b:   # a sombra do diretor, sentada, com a caneta; o rosto do Patches volta para o papel
        lg=rampa(u,a+.02,a+.14)*(1-.25*(a+.20<u<a+.28));z=sm((u-a)/(b-a));L+=[halo(.4,8.2,9.8,lg),som_(put(moveis_som(),ox,0,S))];pe=rampa(u,g,g+.4)*(1-rampa(u,vo+.1,vo+.5));tr=rampa(u,vo-.15,vo+.30);dv=rampa(u,e('personagens'),e('personagens')+.3)*(1-rampa(u,e('favoritos')+.5,e('favoritos')+.8))
        esc=1-pe;ms=V(3.0+.16*math.sin(t*13)*esc+.22*math.sin(t*3.1),4.72+.10*math.sin(t*9)*esc,.2)+V(-.4,.8,0)*pe;al=.93;po=dict(sent);po['spine']=(34-20*pe-4*dv,0,0);po['head']=(-4-6*pe-8*dv+7*math.sin(t*9)*dv,0,0);Rb,bb_=mats(po,(0,0,0),90)['spine'];ori=V(.2,0,0);hR=tuple(Rb.T@((V(*ms)-ori)/al-bb_));q,P,I_=sombra_boneco(po,ox+ori,90,S,t,.06,hand=(('R',hR),),maos={'R':'pinca','L':'solta'});L.append(q)
        c=P('foreR',V(-1.62,3.75,.1));m=M();lathe(m,[(-.9,.02),(-.55,.10),(1.5,.12)],'x',srgb(PRETO),V(c[0]+.15,c[1]-.05,.07),rot('z',-30),seg=6);L.append(som_(static(m),.075))
        if tr>0:   # o Patches pula da gaveta para a mesa, em sombra, e da tchau
            pu=abs(math.sin((u-vo-.3)*9))*.5*(vo+.3<u<e('favoritos')+.4);k=1-(1-tr)**2;pb=mix(ox+V(9.7,1.6,0)*S,ox+V(6.9,4.31,0)*S,k)+V(0,2.6*math.sin(k*math.pi)+pu,0);kq=patches(parado(t,head=(0,0,8*math.sin(t*5))),'sorrisao',(0,0,0),-8,t,**tchau(t,'R',1.,9))[0];L.append(som_((kq[0]*.62+V(*pb),kq[1],kq[2]),.08))
        return tela(J_(*L),mix((.2,7.6,36),(.3,7.8,32),z),mix((.2,5.9,0),(.2,6.3,0),z),42,'sala_d',[(.4,9.5,7,1.3*lg,.98*lg,.62*lg,13),(-7,9,18,.5,.35,.22,12)],t=t,ext=20,cen=(0,5,4))
    # de perto: a sombra dele escreve e carimba a lista, e a cada carimbo um Patches pequeno pula do papel
    T_=[e('tudo')+.02,e('fizer')+.04,e('frente')+.04,e('patches')+.02];w=u-b;PY=6.35;LX=0.;m=M();box(m,(LX,PY,-.12),(9.4,11.2,.1),'x',srgb('#e9d9b4'));LY=[PY+3.9-2.5*i for i in range(4)];[box(m,(LX,y-1.18,-.03),(8.4,.05,.02),'x',srgb('#c4a878')) for y in LY];L=[static(m),static_mesa()];sh=0
    TX=[];cs=[V(LX+3.05,y+.02,.06) for y in LY]
    for i,y in enumerate(LY): q=_tit(i);wd=min(5.5,q[0][...,0].max()*.84);TX.append((put(q,(LX-4.25,y-.40,.05),0,wd/q[0][...,0].max()),wd))
    def onde(v):   # a ponta da caneta (ou o carimbo) no papel, no segundo v
        for i,y in enumerate(LY):
            t0=(b-.10 if i==0 else T_[i-1]+.16);t1=T_[i]-.18
            if v<t1: k=min(1,max(0,(v-t0)/(t1-t0)));return V(LX-4.25+TX[i][1]*k,y+.10,0)
            if v<T_[i]+.12: return cs[i]*V(1,1,0)
        return cs[3]*V(1,1,0)
    pt=sum(onde(u+d_) for d_ in np.linspace(-.13,.13,9))/9;cb=max((max(0,1-abs(u-T-.02)/.24) for T in T_));car=any(T-.20<u<T+.20 for T in T_) or u>T_[3];sai=rampa(u,T_[3]+.30,T_[3]+.75);pt=pt+V(3.2,.6,0)*sai
    for i,y in enumerate(LY):
        q,wd=TX[i];c=q[0][...,0].mean(1)<(onde(u)[0]+.05 if (b-.1 if i==0 else T_[i-1]+.16)<=u<T_[i]-.18 else 99 if u>=T_[i]-.18 else -99);L.append((q[0][c],q[1][c],q[2][c]));x=u-T_[i]
        if x>=0:
            L.append(put(selo_p(),cs[i],0,.80*(1+.4*max(0,1-x/.10)),rot('z',(-9,7,-5,10)[i])));sh+=.20*max(0,1-x/.12);k=min(1,max(0,(x-.10)/.50));F_=V((-3.3,-1.1,1.1,3.3)[i],-3.05,3.3)   # o pequeno sai do carimbo e pousa na fila, na frente do papel
            if x>.10: p=mix(cs[i]+V(0,-.6,.8),F_,k)+V(0,2.4*math.sin(k*math.pi),1.2*math.sin(k*math.pi));no=x-.60;am=.10*math.exp(-9*max(0,no))*(no>0);tds=u>T_[3]+.62;pu=.40*abs(math.sin((u-T_[3]-.5+.10*i)*7))*tds;L.append(tp(parado(t+i*.7,head=(0,8*math.sin(t*2+i),6*math.sin(t*3+i)),thighL=(-30*(1-k),0,6),thighR=(-20*(1-k),0,-6),shinL=(40*(1-k),0,0),shinR=(40*(1-k),0,0),bob=-2*am),'sorrisao' if tds else ('malandro','simpatico','assobio','sorrisao')[i],p+V(0,pu,0),360*k*(1 if i%2 else -1),t,s=.42*mix(.4,1,min(1,k*2)),**(tchau(t+i*.3,'R',1.,9,x=2.2) if k>=1 and (tds or x<1.3) else {})))
        if 0<=x<.55: L.append(brilhinho(cs[i]+V(1.0,1.0,1.2),math.sin(x/.55*math.pi),(0,0,20),1.5,'#ffc24a',20+60*x))
    # a sombra: o corpo vai junto com a mao, e o que ele segura tambem e sombra
    al=1.86;mo=pt+(V(1.0,1.25,0)+V(.55,.65,0)*(1-cb)*.6 if car else V(.62,.95,0));dyo=mo[1]-7.6;rx=mo[0]+.80*math.sqrt(max(.5,4.45**2-dyo**2));cor='#8f6a45';zs=-.045;hm=(.9,6.3+dyo/al,(rx-mo[0])/al)
    q,P,I_=sombra_boneco(dict(T0,spine=(0,0,0),head=(8+3*math.sin(t*5)-3*dyo,0,0)),(rx,7.6-6.3*al,0),-90,al/.93,t,zs,hand=(('L',hm),),maos={'L':'punho' if car else 'pinca','R':'solta'});fic=q[0][...,1].mean(1)>7.6-2.2*al;c=P('foreL',V(1.62,3.62,.1));ds=mo-V(c[0],c[1],0)
    L.append(((q[0][fic]+ds)*V(1,1,0)+V(0,0,zs),np.tile(srgb(cor),(int(fic.sum()),1)),q[2][fic]));m=M();y0,y1=7.6-1.9*al+ds[1],-3.2;xc=rx+ds[0];m.quad(V(xc-1.7,y1,0),V(xc+1.9,y1,0),V(xc+1.25,y0,0),V(xc-1.15,y0,0),srgb(cor),'x');L.append(som_(static(m),zs,cor));m=M();c=V(c[0],c[1],0)+ds
    if car: lathe(m,[(-1.05,1.10),(-.45,1.10),(-.2,.42),(1.0,.42),(1.4,.62),(1.7,.3)],'x',srgb(cor),c-V(.62,.76,0),rot('z',-39),seg=10)
    else: lathe(m,[(-1.15,.02),(-.8,.13),(1.7,.15)],'x',srgb(cor),c,rot('z',-33),seg=6)
    L.append(som_(static(m),zs+.01,'#7d5a3a'));z=sm(w/(D-b));return tela(J_(*L),mix((.1,4.6,25),(.0,4.0,23.4),z),mix((.05,3.7,0),(0,3.05,0),z),47,'sala_d',[(-4,10,9,1.15,.86,.56,16),(3,3,10,.55,.40,.28,12)],t=t,ext=16,cen=(0,2,0),shake=sh)
@unico
def static_mesa():
    """a mesa de quem escreve, com a lista em pe encostada, e a parede clara no fundo"""
    m=M();r=don.rng;[box(m,(0,-3.35,-3.2+1.45*i),(22,.5,1.42),'x',srgb('#7a4f34')*r.uniform(.85,1.12)) for i in range(6)];box(m,(0,-3.9,5.3),(22,.9,.3),'x',srgb('#5a3a28'));w=srgb('#c79a66');box(m,(0,8,-6.1),(40,34,.2),'x',w*.92)
    return static(m)
# ---- 8. a aranha: oito patas, oito botas, e a cabeca que ninguem ve direito
G.update(yharnam=dict(sun=(.35,.62,.62),sunc=(.40,.47,.78,.6),amb=((.045,.045,.07),(.10,.115,.18)),fog=((.055,.065,.115),.012,(.03,.035,.08),.95),expo=1.42,bloom=.65))
JAN=V(1.4,11.2,0)   # o meio da janela
@unico
def fachada_y():
    """fachada gotica com uma janela grande; devolve (parede, luz de dentro)"""
    m,l=M(),M();r=don.rng;c=srgb('#565566');jx,jy=JAN[0],JAN[1];w,h=2.9,4.0
    blocos(m,-26,26,0,34,0,c,5,(jx-w,jx+w,jy-h,jy+h),(1.6,2.3),(2.8,4.8))
    for s in(-1,1): [box(m,(jx+s*(w+.4),jy-h+.6+1.12*k,.15),(.95 if k%2 else .75,1.05,.8),'x',c*1.45*r.uniform(.9,1.1)) for k in range(8)]
    box(m,(jx,jy-h-.25,.7),(7.6,.5,2.2),'x',c*1.5);[box(m,(jx+(w+.5)*math.sin(math.radians(a)),jy+h-.3+1.4*math.cos(math.radians(a)),.18),(1.1,1.1,.85),'x',c*1.45,rot('z',-a*.55)) for a in range(-60,61,20)]
    for s in(-1,1):
        x0=jx+s*w;m.quad(V(x0,jy-h,.2),V(x0,jy-h,-5),V(x0,jy+h,-5),V(x0,jy+h,.2),c*.6,'x')
    m.quad(V(jx-w,jy-h,0),V(jx+w,jy-h,0),V(jx+w,jy-h,-5),V(jx-w,jy-h,-5),c*.6,'x');m.quad(V(jx-w,jy+h,-5),V(jx+w,jy+h,-5),V(jx+w,jy+h,0),V(jx-w,jy+h,0),c*.4,'x')
    for x,y in((-9.5,12.5),(-9.5,22),(12.5,12.5),(12.5,23)): box(m,(x,y-2.4,.4),(4.0,.4,1.2),'x',c*1.5);box(l,(x,y,.03),(2.6,4.2,.06),'x',srgb('#ffb25a')*.5);[box(m,(x+q,y,.10),(.16,4.3,.12),'x',srgb('#1d1a24')) for q in(-.65,0,.65)]
    for i in range(-14,14):
        for k in range(0,20): a=V(i*1.6+(.7 if k%2 else 0)+.04,r.uniform(-.05,.04),k*1.5+.05);m.quad(a,a+[0,0,1.42],a+[1.52,0,1.42],a+[1.52,0,0],c*r.uniform(.6,1.0),'x',v=.03)
    m.quad(V(-60,-.2,60),V(60,-.2,60),V(60,-.2,0),V(-60,-.2,0),c*.2,'x')
    for x in(-6.4,8.6): lathe(m,[(0,.5),(.5,.3),(7.4,.18)],'x',srgb('#1e1d28'),(x,0,3.4),seg=7);box(l,(x,8.2,3.4),(.9,1.3,.9),'x',srgb('#ffb25a'));lathe(m,[(0,.9),(.8,.1)],'x',srgb('#1e1d28'),(x,8.9,3.4),seg=6)
    return static(m),static(l)
def folhas_j(ab,t=0):
    """as folhas de madeira da janela. ab 0..1"""
    L=[]
    for s in(-1,1):
        m=M();w=2.9;c=srgb('#5a3b30');[box(m,(-s*(.36+.72*i),0,0),(.68,7.9,.24),'x',c*(1.1 if i%2 else .85)) for i in range(4)];[box(m,(-s*1.45,y,.16),(2.7,.42,.14),'x',c*.6) for y in(-2.6,2.6)];L.append(put(static(m),JAN+V(s*w,0,.25),R=rot('y',s*118*ab)))
    return J_(*L)
def pata(q0,jo,pe,gr=.42,sobe=0.,cor='#4c3f55'):
    """uma pata de aranha que termina em ponta: do corpo ao joelho, do joelho ao tornozelo, e a garra ate o chao. sobe: levanta a ponta"""
    m=M();c=srgb(cor);q0,jo,pe=V(*q0),V(*jo),V(*pe)+V(0,sobe,0);d=pe-jo;f=V(d[0],0,d[2]);n=np.linalg.norm(f);tz=jo+d*.66+(f/n if n>.01 else V(0,0,0))*gr*1.1;r=np.random.default_rng(int(abs(q0[0]*31+jo[0]*17+7)))
    for a,b,r0,r1,k in((q0,jo,gr*1.05,gr*1.12,1.),(jo,tz,gr*1.02,gr*.62,.9),(tz,pe,gr*.62,.03,.62)):
        d=b-a;n=np.linalg.norm(d);Rm=align(V(0,1,0),d/n);lathe(m,[(0,r0),(n*.35,(r0*.6+r1*.4)*1.08),(n,r1)],'x',c*k,a,Rm,seg=7)
        for i in range(8 if k>.7 else 0): g_=r.uniform(.1,.95);g=r.uniform(0,6.28);p=a+d*g_+Rm@V(math.sin(g),0,math.cos(g))*gr*.8;spike(m,p,p+Rm@V(math.sin(g)*.8,.5,math.cos(g)*.8)*gr*1.4,.12,'x',c*1.5,3,.4)
    for p,q in((jo,1.38),(tz,.86)): lathe(m,[(-gr*q*.8,.1),(0,gr*q),(gr*q*.8,.1)],'x',c*1.25,p,seg=8)
    return static(m)
def som_patches(pose,face,o,yaw,s,t,z=.07,brilha=0.,ate=None,**k):
    """o Patches em sombra na parede. brilha: os olhos e os dentes acendem; ate: so a parte de baixo, ate essa altura (para a sombra ir virando ele)"""
    q,I_=patches(pose,face,(0,0,0),yaw,t,**k);T=q[0]*s+V(*o);T[...,2]=z;c=np.ones(len(T),bool) if ate is None else T[...,1].mean(1)<ate;L=[som_((T[c],q[1][c],q[2][c]),z)]
    if brilha>.02:
        m=pecas._pt_rosto(face,pecas._pt_pisca(t));F=pecas._t_escala(np.array(m.t),np.array(m.j))@I_['W']['head'][0].T+I_['W']['head'][1];C=np.array(m.c);cl=C.min(1)>.45;F=F*s+V(*o);F[...,2]=z+.05+(F[...,2]-F[...,2].min())*.30;f=np.array([1.,.80,.42]);L.append((F,np.where(cl[:,None],f,srgb(PRETO)),np.where(cl,1.25*brilha,.001)))
    return J_(*L) if any(len(q[2]) for q in L) else None
def s_aranha(u,D,t):
    e=em_('aranha');ab=e('virou')-.05;ar=e('aranha')-.06;c=e('ninguém')-.16;W_,Z_=fachada_y();vem_=rampa(u,ar-.05,ar+.60);F=[(JAN[0],JAN[1],2.4,1.9,1.15,.5,8),(-6.4,8.2,4.4,1.4,.82,.36,8),(8.6,8.2,4.4,1.4,.82,.36,8),(-3,8,18,.55,.62,.95,14)]
    lig=lum(Z_,1.5);fun=slab((JAN[0],JAN[1],-4.6),(6.2,8.4,.1),'#ffb25a',.95)
    if u<c:
        z=rampa(u,ab-.35,ar+.4);L=[W_,lig,fun,slab((JAN[0],4.9,-.42),(9,4.3,.1),'#3b3a48')];o=(-3.3,0,13.2);L.append(folhas_j(.72+.28*rampa(u,ab,ab+.12),t))
        # so a careca dele na janela; depois ela sai, e embaixo tem uma aranha
        so=rampa(u,.10,.42);qd=.5*math.sin(t*9)*(ar<u<ar+.7);N=mix(JAN+V(.75,-2.9-5.3*(1-so)+.35*rampa(u,ab,ab+.2),-2.9),V(1.5,8.6+.14*math.sin(t*4.4),5.6),vem_);ri='simpatico' if u<ab else 'sorrisao'
        L.append(cabeca_patches(ri,tuple(N),-14+6*math.sin(t*2.2)-6*vem_,mix(1.42,1.62,vem_),R=rot('y',-16+4*math.sin(t*2.)+2*vem_)@rot('x',10*vem_)@rot('z',7*math.sin(t*2.6)*(1-.4*vem_)),t=t))
        if vem_>0:   # as patas saem de dentro e se firmam na parede e no chao, sem botas: terminam em ponta
            L.append(put(corpo_aranha(),tuple(N),0,mix(.72,1.,rampa(vem_,.6,1.))))
            for i in range(8):
                s_=-1 if i%2 else 1;j=i//2;x=u-ar-.05*i;k=1-(1-min(1,max(0,x/.34)))**3
                if x<=0: continue
                q0=N+V(s_*1.7,-1.6+.15*j,.4-.95*j);jo=V(JAN[0]+s_*(4.6,6.0,6.6,5.6)[j],(12.2,13.6,14.0,17.0)[j],(8.0,5.6,3.6,3.0)[j]);pe=V(JAN[0]+s_*(5.4,8.2,8.6,6.6)[j],(0,0,5.6,19.6)[j],(9.4,5.4,.15,.15)[j])
                q1=q0+V(0,.5,1.0);tr=.12*math.sin(t*9+i*1.7)*k;P_=mix(q1,pe,k)+V(0,2.4*math.sin(k*math.pi),0);J2=mix(q1+V(0,.4,.3),jo,k)+V(0,tr,0);L.append(pata(q0,J2,P_,.30+.12*k,max(0,.8*math.sin(t*6+i*2))*(x>.6)*(j<2)))
        sb=rampa(u,.75,1.05);fz=rampa(u,ab,ab+.15);a_=math.sin(min(t,t-u+ab)*8.2)*(1-.6*fz);po=dict(idle(t),head=(-14,-8,0),spine=(-3-5*vem_,0,0));q,_=dk(po,None,o,168,t,fala=False,wind=.2,**tchau(t,'R',sb,a=a_));L.append(q)
        return tela(J_(*L),mix((-.6,6.8,28.0),(1.2,7.6,35.5),z),mix((.3,7.7,0),(1.1,8.5,0),z),mix(42,50,z),'yharnam',F,t=t,ext=26,cen=(0,6,5),shake=.32*max(0,1-abs(u-ab-.05)/.12)+.10*(ar<u<ar+.7))
    # o rosto dele, abaixando a mao bem devagar; as botas da aranha em primeiro plano
    w=u-c;ba=rampa(w,.60,D-c-.30);z=sm(w/(D-c));o=(0,0,0);q,_=dk(dict(idle(t),spine=(-5,0,0),head=(-10+4*ba,0,0)),expr('medo',oy=.10,olho=1.2,iris=.62,ab=.10,sorr=-.3) if w<1.5 else expr('medo',oy=.02,olho=1.16,iris=.66,sorr=-.4,ab=.05),o,0,t,fala=False,wind=.15,**tchau(t,'R',1-ba,a=.1*math.sin(t*23)*(1-ba)))
    bp=lambda h:max(0,1-abs(w-h)/.10);L=[q,put(W_,(0,0,-22)),put(lig,(0,0,-22))]
    for i,(x,zz,yw,h,jx) in enumerate(((-4.0,7.2,196,.10,-5.8),(4.0,6.4,160,.22,5.9),(-5.6,1.4,120,.34,-8.6),(5.6,.8,240,.46,8.6))): k=rampa(w,h-.24,h);L.append(pata(V(.5*x,21,17),V(jx,14+5*(1-k),9 if i<2 else 5),V(x,7*(1-k),zz),.52,max(0,1.0*math.sin((w-1.2)*8+i*1.5))*(w>1.3)*(i==1)))
    return tela(J_(*L),mix((0,5.8,22.5),(0,6.2,20.0),z),mix((0,4.8,0),(0,5.2,0),z),44,'yharnam',[(-5,10,11,1.0,.95,1.15,14),(6,6,9,1.2,.72,.36,10)],t=t,ext=20,cen=(0,5,4),shake=.16*sum(bp(h) for h in(.10,.22,.34,.46)))
def armadura_t(pose,face,o,yaw,t,s=.86,elmo=0.,**k):
    """o Patches dentro da armadura redonda, grande demais para ele: o elmo levantado em cima da careca, e as botas dele embaixo. elmo: balanco em graus"""
    from truques import _redonda
    C_,E_,O_,X_=_redonda();k.setdefault('maos','solta');q,I_=patches(pose,face,(0,0,0),0,t,sacola=0,curva=.40,**k);W=I_['W'];A,b=W['spine'];fica=~np.isin(I_['juntas'],('manto','hips'));fica&=~((np.asarray(I_['juntas'])=='armL')&(q[1].min(1)>.40))   # sem as pontas da ombreira dele, que furavam a armadura
    L=[(q[0][fica],q[1][fica],q[2][fica])]
    c=(C_[0]-V(0,2.2,0))*V(.76,.86,.76)+V(0,2.85,-.05);L.append((c@A.T+b,C_[1],C_[2]))
    for sg,N in((-1,'R'),(1,'L')):
        L.append(put(O_,A@V(sg*1.92,6.02,-.02)+b,R=A@rot('z',-sg*30),s=.70));Rt,bt=W['thigh'+N];L.append(put(X_,Rt@V(sg*.60,3.25,.0)+bt,R=Rt,s=.62))
    Rh,bh=W['head'];L.append(put(E_,Rh@V(0,9.05,-.30)+bh,R=Rh@rot('x',-16)@rot('z',elmo),s=.80));return put(join(*L),o,yaw,s)
# ---- 9. a armadura roubada
G.update(patio_c=dict(sun=(-.5,.6,.62),sunc=(1.0,.84,.62,.75),amb=((.085,.08,.085),(.18,.18,.205)),fog=((.44,.40,.36),.0085,(.22,.24,.30),.95),expo=1.2,bloom=.5),
 gruta=dict(sun=(-.6,.55,.6),sunc=(.50,.42,.40,.7),amb=((.045,.045,.055),(.10,.105,.135)),fog=((.05,.055,.075),.012,(.03,.03,.045),.9),expo=1.36,bloom=.6))
@unico
def patio_c():
    """patio de catedral, laje e ruina, com arvores secas"""
    m=M();r=don.rng
    for x,z,h,w in((-22,-34,40,5.),(-9,-40,56,5.4),(6,-42,48,5.),(21,-36,36,4.6)): torre(m,x,z,h,w,int(abs(x))+2,'#6e6a68')
    blocos(m,-40,40,0,11,-26,srgb('#6f6a68'),5,None,(1.8,2.6),(3.,5.),.08);[box(m,(i*1.9+(.9 if j%2 else 0),-.18,j*1.7),(1.84,.36,1.64),'x',srgb('#7b746e')*r.uniform(.75,1.15)) for i in range(-10,11) for j in range(-9,13)]
    [lathe(m,[(0,.6),(4,.42),(9,.10)],'x',srgb('#4a4340'),(x,0,z),eul(0,0,a),seg=6) for x,z,a in((-13,-14,8),(14,-12,-10),(-19,-20,-6))];[spike(m,V(x,y,z),V(x+q*2.6,y+2.8,z),.24,'x',srgb('#4a4340'),4,.5) for x,z in((-13,-14),(14,-12)) for y,q in((4,1),(5.4,-1),(6.6,1))]
    return J_(static(m),put(static(ground('#6e6660',90,30,8,.2,20)),(0,-.4,0)))
BRA={n:(s_*2.62,6.95,1.35) for n,s_ in(('L',1),('R',-1))}   # a armadura e larga: os bracos ficam abertos, por fora dela
def s_armadura(u,D,t):
    e=em_('armadura-roubada');a=e('roubou')-.10;b=e('cavaleiro')-.10;c=e('deixou')-.12;d=e('fundo')-.12;PO=V(-4.9,0,.2);sp=.80;L=[patio_c(),put(poco_pedra(),PO,14,sp),put(balde(),PO+V(.10*math.sin(t*2),8.9*sp,0),0,sp)];F=[(-7,10,14,.95,.78,.58,18),(8,8,12,.45,.42,.45,16)]
    ax=mix(-8.8,4.3,min(1,u/b));ph=u*11;dp=V(.6,0,-2.8);GA=dict(hand=tuple((n,tuple(V(*BRA[n])+V(0,s_*.2*math.sin(ph),.1))) for n,s_ in(('R',1),('L',-1))),maos='garra')
    if u<b:
        rx=rampa(u,a+.1,a+.5);L.append(armadura_t(na_ponta(ph,head=(-2,-46*rx,0),hips=(0,0,0)),'assobio' if u<a else 'sorrisao',(ax,0,3.9),90-24*rampa(u,b-.3,b),t,elmo=7*math.sin(ph),**GA));yw=mix(-50,40,min(1,u/b));L.append(dk(dict(idle(t),head=(2,yw,0),spine=(0,.25*yw,0)),expr('curioso'),tuple(dp),0,t,fala=False,sem=('sword',),wind=.2)[0])
        if u<a: z=u/a;return tela(J_(*L),mix((-1.4,6.8,29.5),(-.8,6.6,27.5),z),mix((-1.2,5.7,0),(-.4,5.7,0),z),43,'patio_c',F,t=t,ext=24,cen=(0,3,0))
        x=(u-a)/(b-a);k=sm(max(0,(x-.22)/.5));return tela(J_(*L),(ax+2.2,mix(1.8,7.6,k),16.4),(ax+.5,mix(1.9,6.9,k),3.9),46,'patio_c',F,t=t,ext=20,cen=(ax,3,0),shake=.05*(1-k)*abs(math.cos(ph)))
    if u<c:   # faz pose de cavaleiro para ele, que acredita
        w=u-b;g=rampa(u,e('gente')-.2,e('gente')+.1);bo=math.sin(min(1,max(0,(u-e('gente'))/.55))*math.pi);yk=mix(66,-24,rampa(w,.0,.35));L.append(armadura_t(parado(t,hips=(0,0,0),spine=(-4+20*bo,0,0),head=(-4+6*bo,-8,0)),'simpatico',(4.4,0,1.7),yk,t,elmo=4*math.sin(t*5)-10*bo,hand=(('R',BRA['R']),('L',tuple(mix(BRA['L'],(3.10,6.6,1.1),g)))),maos={'R':'punho','L':('solta','aberta',g)},pulso={'L':((1,.2,.3),(0,1,.1),max(.01,g))}))
        L.append(dk(dict(idle(t),head=(8*g*math.sin(w*9)*(w<1.2),36,0),spine=(0,14,0)),mixe(expr('curioso'),expr('feliz'),rampa(w,.2,.6)),(-.2,0,-3.2),16,t,fala=False,sem=('sword',),wind=.2,**tchau(t,'R',rampa(w,.35,.6),x=2.35))[0])
        z=sm(w/(c-b));return tela(J_(*L),mix((1.2,6.9,28),(.9,6.8,26.2),z),mix((1.2,5.8,0),(1.1,5.9,0),z),44,'patio_c',F,t=t,ext=24,cen=(0,3,0))
    # la no poco: um braco sobe de dentro, com a borda escondendo o ombro, e pede ajuda
    sb=rampa(u,e('coitado')-.20,e('coitado')+.12);la=.20*math.sin(t*9);bs=PO+V(-.15,-1.6-4.2*(1-sb),.72);di=V(la*.55,1,.02);di/=np.linalg.norm(di);br=lambda:braco_nu(bs+di*5.75,di,(0,0,1),t,'aberta',1.15,5.4)
    if u<d:
        if sb>0: L.append(br())
        z=rampa(u,c,c+.5)
        if u<c+.55: L+=[armadura_t(parado(t,hips=(0,0,0),spine=(-4,0,0),head=(-4,-8,0)),'sorrisao',(4.4,0,1.7),mix(-24,40,z),t,hand=(('R',BRA['R']),('L',BRA['L'])),maos='punho'),dk(dict(idle(t),head=(0,-46*z,0)),expr('curioso'),(-.2,0,-3.2),16-20*z,t,fala=False,sem=('sword',),wind=.2)[0]]
        return tela(J_(*L),mix((.9,6.8,26.2),(-2.4,7.4,16.2),z),mix((1.1,5.9,0),(-4.4,3.9,.4),z),mix(44,42,z),'patio_c',F,t=t,ext=20,cen=(-3,3,0))
    w=u-d;ol=rampa(u,d+.12,d+.36)*(1-rampa(u,e('poço')-.28,e('poço')-.02));po=rampa(u,e('poço')-.28,e('poço')-.02)*(1-rampa(u,e('poço')+.42,e('poço')+.66));fi=rampa(u,e('poço')+.42,e('poço')+.66);cb=42*ol-46*po+40*fi
    L.append(dk(dict(idle(t),head=(2+10*po,cb,0),spine=(0,.2*cb,0)),mixe(mixe(expr('curioso'),expr('surpreso'),po),expr('serio',pal=.5),fi),(-.55,0,-1.6),0,t,fala=False,sem=('sword',),wind=.2)[0])
    L.append(armadura_t(parado(t,hips=(0,0,0),spine=(-7,4*math.sin(w*3.5),2*math.sin(w*3.5)),head=(-10+3*math.sin(w*7),18+10*math.sin(w*2.4),6*math.sin(w*3.5)),footL=(-14*max(0,math.sin(w*9)),0,0)),cara_patches('assobio',ox=.6,oy=.5),(4.1,0,1.2),-10,t,s=.82,elmo=5*math.sin(w*3.5),hand=(('R',BRA['R']),('L',BRA['L']))));L.append(notas((3.6,7.6,3.4),w+.45,4,'#ffe2a0',.95,(-.25,1.,.1)));L.append(br())
    z=sm(w/(D-d));return tela(J_(*L),mix((.1,6.8,34),(.2,6.7,32),z),mix((.0,5.9,0),(.05,6.0,0),z),44,'patio_c',F,t=t,ext=24,cen=(0,3,0))
# ---- 10. a bandeira branca
def _rocha_p(m,f,nu,nv,c,r,am=1.):
    """parede de rocha: f(a,b) de 0..1 -> ponto, com relevo"""
    P=[[V(*f(i/nu,j/nv))+r.normal(0,am*.42,3)*(1 if 0<j<nv else .3)*(V(1,.15,.6) if j==nv else 1) for j in range(nv+1)] for i in range(nu+1)]
    for i in range(nu):
        for j in range(nv): g=c*r.uniform(.72,1.18);m.tri(P[i][j],P[i+1][j],P[i+1][j+1],g,'x');m.tri(P[i][j],P[i+1][j+1],P[i][j+1],g*r.uniform(.85,1.12),'x')
@unico
def gruta():
    """caverna: parede do fundo em z=-7, parede da direita em x=8, chao de pedra e pontas no teto"""
    m=M();r=don.rng;c=srgb('#6d6470');_rocha_p(m,lambda a,b:(-24+34*a,-.5+26*b,-7-1.5*math.sin(a*9)+3.5*b*b),17,11,c,r);_rocha_p(m,lambda a,b:(8.4+.8*math.sin(a*8)-4.5*b*b,-.5+26*b,-8+30*a),14,11,c*.9,r)
    for x,z,h,w in((-8,-4,7,1.3),(-3,-5,5,1.),(2.5,-5,6.5,1.2),(5.5,-3,4.5,.9),(-12,-2,8,1.5)): lathe(m,[(0,w),(-h*.5,w*.5),(-h,.03)],'x',c*1.05,(x,19,z),seg=7);lathe(m,[(0,w*1.1),(h*.25,w*.5),(h*.5,.03)],'x',c*.95,(x-1.5,-.2,z-1),seg=7)
    [rock(m,(r.uniform(-14,7),-.1,r.uniform(-5.5,-2.5)),r.uniform(.3,1.1),'#5f5866') for _ in range(14)];return J_(static(m),static(ground('#5f5660',60,36,12,.22,20)))
def s_bandeira(u,D,t):
    e=em_('bandeira');h=e('ataca')+.10;a=e('quando')-.14;b=e('implora')-.16;pr=e('perdão');L=[gruta(),tocha_p((-6.2,8.2,-5.2),t)];F=[(-6.2,9.4,-3.6,2.3,1.35,.5,11),(-2,9,16,.85,.70,.62,17),(6,7,9,.5,.38,.34,11)]
    if u<a:   # ele ataca, e o Donecker apara o chute com a espada
        x=u-h;z=sm(u/a);de=rampa(x,-.35,-.02);re=max(0,1-abs(x-.10)/.22)*(x>0);ox=mix(-7.0,-3.6,rampa(u,0,h-.3))-.5*rampa(x,.0,.22);po=pm(dict(walk(u*7.5,.8),head=(0,-14*math.sin(u*3),0)),stance(.8),de);fc=mixe(expr('curioso'),expr('determinado'),de)
        if de>.35: q,W,_=dk_esp(po,fc,(ox,0,0),78,t,alvo=(-.75,6.0+.2*re,2.05),eixo=(.42,-.86,.28),dedo=(1,0,.3),esq=(2.1,4.6,-.1),fala=False,wind=.3+re)
        else: q,_=dk(po,fc,(ox,0,0),78,t,fala=False,wind=.3)
        L.append(q);bk=rampa(x,.35,.95)
        if x>-.62: L.append(t_chuta(x,(ox+2.75+1.7*bk,0,.1),-90,t,3.5,.60,6.,face='sorrisao' if x<.12 else 'medo',olha=30))
        if 0<x<.6: L+=[burst((ox+2.6,4.2,.8),x,30,'#ffd98a',5,11,.13,.5)]
        return tela(J_(*L),mix((-2.4,6.3,27),(-.6,6.2,26.5),z),mix((-2.2,5.4,0),(-.6,5.3,0),z),43,'gruta',F,t=t,ext=22,cen=(0,4,0),shake=.34*max(0,1-abs(x-.03)/.12))
    # encurralado: a espada levantada, ele cai de joelhos com a bandeirinha, o Donecker suspira e vira as costas
    w=u-a;bx=V(4.7,0,.9);gu=rampa(u,pr+.30,pr+.62);vi=rampa(u,pr+.55,pr+1.0);sv=u>pr+.62;an=rampa(w,0,.8);dx=mix(-3.6,-1.5,an);su=math.sin(min(1,max(0,(u-pr-.2)/.6))*math.pi);po=pm(walk(w*7,.7*(1-an)),dict(stance(.7),spine=(2,0,0)),an);po=pm(po,dict(idle(t),spine=(8*su,0,0),head=(12*su,0,0)),gu);fc=mixe(expr('determinado'),expr('sereno',pal=.42,ab=.1),gu)
    if sv: q,_=dk(po,fc,(dx-.8*vi,0,.2),mix(82,-38,vi),t,fala=False,wind=.25)
    else: ei=mix((-.10,.97,.22),(-.30,-.75,.60),gu);q,_,_=dk_esp(po,fc,(dx-.8*vi,0,.2),mix(82,-38,vi),t,alvo=mix((-1.75,5.9,1.95),(-2.0,4.7,1.3),gu),eixo=tuple(ei),dedo=tuple(mix((.3,.1,1),(.3,.5,1),gu)),fala=False,wind=.25)
    L.append(q);aj=rampa(u,b-.06,b+.20);lev=rampa(u,pr+1.02,pr+1.42);tr=(1-lev)*rampa(w,.0,.3);tm=.07*math.sin(t*52)*tr;yb=mix(mix(-80,-58,aj),-34,lev)
    MED=parado(t,spine=(-16,0,0),head=(4,0,0),thighL=(-14,0,8),thighR=(-6,0,-8),shinL=(22,0,0),shinR=(20,0,0),bob=-.3);AJO=dict(bob=-2.75,spine=(4,0,0),head=(-10,0,6*math.sin(t*4)),thighL=(4,0,6),thighR=(4,0,-6),shinL=(88,0,0),shinR=(88,0,0),footL=(40,0,0),footR=(40,0,0));pt=pm(pm(MED,AJO,aj),parado(t,head=(0,14,0)),lev);y0=1.5*math.sin(aj*math.pi)*(aj<1)
    hs=lambda s_:tuple(mix(mix((s_*1.75,7.0,1.55),(s_*.32,5.5,2.16),aj),(s_*1.75,4.0,.75),lev));ps={n:(tuple(mix(mix((s_*.15,1,.1),(-s_*.16,.55,1),aj),(0,-1,.25),lev)),tuple(mix(mix((0,.1,1),(-s_,0,0),aj),(-s_,0,0),lev)),1) for n,s_ in(('L',1),('R',-1))}
    la,I_=patches(pt,'medo' if aj<.5 else 'pedinte' if lev<.35 else 'sorrisao',(bx[0]+tm,y0,bx[2]),yb,t,hand=(('L',hs(1)),('R',hs(-1))),maos={n:('aberta','reta',aj) if lev<=0 else ('reta','solta',lev) for n in 'LR'},pulso=ps);L.append(la);fs=rampa(u,b+.16,b+.40)*(1-rampa(u,pr+.98,pr+1.10))
    if fs>.02: m_=(I_['mao']['L']+I_['mao']['R'])/2;R_=rot('y',yb)@rot('x',44)@rot('z',13*math.sin(t*8));L.append(put(bandeirinha(t,3.9,1.05*fs),m_-R_@V(0,1.05,0),0,1.,R_))
    z=rampa(u,b-.1,b+.45)*(1-rampa(u,pr+.1,pr+.6));eye=mix(mix((-.4,6.3,28.0),(.3,6.3,27.0),w/(D-a)),(2.2,5.4,19.0),z);at=mix((.5,5.4,0),(3.0,4.9,.4),z);return tela(J_(*L),eye,at,43,'gruta',F,t=t,ext=22,cen=(1,4,0))
def tocha_p(o,t):
    """tocha presa na parede"""
    return J_(put(_tocha_p(),o),flame(tuple(V(*o)+V(0,.9,.9)),t,.72))
@unico
def _tocha_p(): m=M();lathe(m,[(-1.6,.14),(.7,.22)],'x',srgb('#5a4030'),(0,0,.6),rot('x',14),seg=6);lathe(m,[(.5,.26),(.75,.46),(1.05,.44)],'x',srgb('#3c3238'),(0,0,.6),rot('x',14),seg=8);return static(m)
# ---- 11. a caixa sem carimbo, e a cadeira vazia
XJ=[('DARK SOULS',dict(cor='#3a3d48',ceu=('#d2702a','#2a1b1a'),astro='#ffd890',chao_='#1a1210')),('DARK SOULS II',dict(cor='#3a3d48',ceu=('#8a98b8','#1c2438'),astro='#e8eefc',chao_='#10141e')),('DARK SOULS III',dict(cor='#3a3d48',ceu=('#a83224','#240e10'),astro='#ffc06a',chao_='#160a0c'))]
CXY,CXS=7.45,1.22
def cx_ds(i): return caixa_jogo(XJ[i][0],**XJ[i][1])
@unico
def _num_pl(i):
    """plaquinha com o numero do jogo, para a beira da estante"""
    m=M();box(m,(0,0,0),(1.5,1.5,.16),'x',srgb('#4a3024'));box(m,(0,0,.06),(1.26,1.26,.12),'x',srgb('#e9d9b4'));return J_(static(m),put(letras(str(i),.86,.06,'#a3262a'),(0,-.43,.13)))
@unico
def estante(alta=0):
    """duas tabuas de estante, abertas atras: as caixas ficam em pe na tabua de baixo. alta: quanto a tabua de cima sobe"""
    m=M();r=don.rng;c=srgb('#7a4f34')
    for y in(CXY-1.42*CXS-.22,CXY+1.42*CXS+.62+alta): [box(m,(-10+4*i+2,y,0),(3.98,.42,2.6),'x',c*r.uniform(.85,1.15)) for i in range(5)]
    [box(m,(x,CXY-2,0),(.5,16,2.6),'x',c*.8) for x in(-7.6,7.6)];return static(m)
def s_sem_carimbo(u,D,t):
    e=em_('sem-carimbo');a=e('segundo')-.16;b=e('foi')-.34;X=(-3.0,0.,3.0);s1,s3=e('dos')-.06,e('dark')+.06
    if u<a:   # ele sai de tras da 1 e acena, sai de tras da 3 e acena; a 2 fica sozinha
        k=rampa(u,e('faltou')-.35,e('faltou')+.15);fa=rampa(u,e('faltou')-.10,e('faltou')+.02);KS=.98;Y0=CXY-1.42*CXS;XA=(-3.25,0.,3.25);L=[estante(.9),put(sala_d(),(0,0,-15))];wb=4*math.sin(t*17)*fa
        for i in range(3): L.append(put(cx_ds(i),(XA[i],Y0+1.42*KS,.55),0,KS,rot('z',wb) if i==1 else None));L.append(put(_num_pl(i+1),(XA[i],Y0-1.35,1.36)))
        for h,x0,s_,n in((s1,XA[0],1,'L'),(s3,XA[2],-1,'R')):
            v=rampa(u,h,h+.22)*(1-rampa(u,h+.98,h+1.18));L.append(tp(parado(t,spine=(0,0,-s_*14*v),head=(0,0,-s_*8*v)),'sorrisao',(x0+s_*1.62*v,Y0+.02,-.62),0,t,s=.29,**tchau(t,n,v,13)))
        return tela(J_(*L),mix(mix((.3,CXY+.4,20.6),(.1,CXY+.2,19.4),sm(u/a)),(.0,CXY-.3,11.6),k),mix((0,CXY-1.4,0),(0,CXY-.9,0),k),47,'sala_d',[(-3,CXY+3,8,1.15,.88,.60,13)],t=t,ext=16,cen=(0,6,0))
    if u<b:   # por tras da estante: ele tira a caixa 2 do lugar e olha atras dela
        w=u-a;pu=rampa(u,a+.05,a+.40);vi=rampa(u,e('sabe')-.05,e('sabe')+.35);des=rampa(u,e('quê')-.10,e('quê')+.14);ch=rampa(u,e('quê')+.05,b);o=V(0,.75,4.75-.35*ch);bs=.80;cp=mix(V(0,CXY-1.42*(CXS-bs),.5),V(0,6.05-.30*des,2.55-.25*ch),pu);po=dict(idle(t),head=(8*pu*(1-des)-6*des,0,7*des),spine=(2+6*ch,0,0));sa=1.32
        hd=lambda x:no_tronco(po,cp+V(x*sa,-.25,.02),o,180);q,_=dk(po,mixe(expr('curioso',oy=-.08),expr('surpreso',oy=.0),des),tuple(o),180,t,fala=False,sem=('sword',),wind=.05,hand=(('R',hd(1)),('L',hd(-1))),maos='reta',pulso={'R':((.05,.75,.65),(1,0,0)),'L':((-.05,.75,.65),(-1,0,0))})
        L=[estante(),q,put(sala_d(),(0,0,17),180),*[put(cx_ds(i),(X[i],CXY,0),0,CXS) for i in(0,2)],put(cx_ds(1),cp,180+16*math.sin(w*2.4)*0,bs)]
        z=sm(w/(b-a));return tela(J_(*L),mix((.9,CXY+.2,-13.0),(.3,CXY+.15,-9.4),z),(0,CXY-.55,2),44,'sala_d',[(1.5,CXY+1.5,-5.5,1.15,.90,.62,11),(3,11,9,.7,.5,.35,12)],t=t,ext=16,cen=(0,5,2))
    # o que ele ve pelo vao: a cadeira vazia
    w=u-b;z=sm(w/(D-b));nd=e('não')-.05;ap=1-.62*rampa(u,nd,nd+.10)+.30*max(0,1-abs(u-nd-.22)/.05);S=1.0;ox=V(-.4,0,-14.9);gi=rampa(w,.35,1.6);sq=math.cos(9*w)*math.exp(-1.6*w)
    L=[put(sala_d(),(0,0,-15)),put(halo(1.2,7.4,9.6,ap),(0,0,-15)),estante(),*[put(cx_ds(i),(X[i]*(1.0+.05*z),CXY,0),0,CXS) for i in(0,2)]];mv=som_(put(moveis_som('mesa'),ox,0,S),-14.92);L.append(mv);cd=moveis_som('cadeira');pv=V(-.4,0,0);T=(cd[0]-pv)*V(1-.35*abs(math.sin(2.6*sq*(1-gi)*1.2)),1,1)+pv;L.append(som_(((T*S+ox),cd[1],cd[2]),-14.90))
    pn=ox+V(4.4+1.9*rampa(u,nd-.5,nd+.05),4.55-9*max(0,u-nd-.05)**2*0,0);m=M();box(m,pn,(1.5,.15,.1),'x',srgb(PRETO),rot('z',-14*math.sin(w*3)*(1-rampa(u,nd-.5,nd))));L.append(som_(static(m),-14.88))
    return tela(J_(*L),mix((0,CXY+.1,8.2),(.0,CXY+.1,.6),z),mix((.6,CXY-1.4,-15),(.5,5.0,-15),z),46,'sala_d',[(0.4,9,-8,1.35*ap,1.0*ap,.64*ap,13),(0,CXY+1,5,.35,.26,.18,7)],t=t,ext=18,cen=(0,5,-10))
# ---- 12. a sombra da bota: a teoria dos fas
@unico
def _pista(i):
    """desenho de cada peca do quebra-cabeca: bota, brilho, buraco e caneta"""
    m=M();c=srgb('#3a211a')
    if i==0: return put(selo_p(),(0,0,0),0,.86)
    if i==1:
        for k in range(8): a=math.radians(45*k);l=1.25 if k%2==0 else .62;d=V(math.cos(a),math.sin(a),0);n=V(-d[1],d[0],0);m.tri(-n*.20,d*l,n*.20,srgb('#ffbe3a'),'x')
        return lum(static(m),.9)
    if i==2:
        for k in range(16): a,b_=2*math.pi*k/16,2*math.pi*(k+1)/16;P=lambda q,g:V(q*math.cos(g),q*.55*math.sin(g),0);m.tri(V(0,0,.02),P(.92,a),P(.92,b_),srgb('#120c0e'),'x');m.quad(P(.96,a+.03),P(1.26,a+.03),P(1.26,b_-.03),P(.96,b_-.03),srgb('#7a6a66'),'x')
        return static(m)
    box(m,(0,.15,0),(.42,1.7,.06),'x',srgb('#2c3f66'));m.tri(V(-.21,-.70,.03),V(.21,-.70,.03),V(0,-1.25,.03),srgb('#e0b060'),'x');box(m,(0,.86,0),(.42,.30,.08),'x',srgb('#d9a540'));return put(static(m),(0,0,0),0,1.,rot('z',-32))
PCX=((-1.95,1.95),(1.95,1.95),(-1.95,-1.95),(1.95,-1.95))
BUR=V(4.1,0,5.6)   # o alcapao da sala
@unico
def chao_sala(): return put(chao_furado(2.2,'#7a4f34','#6a4430',ext=60,seed=6),BUR)
@unico
def masmorra():
    m=M();r=don.rng;c=srgb('#7a6a5c');blocos(m,-22,22,0,30,-6,c,6,None,(1.8,2.6),(2.8,5.),.08);[box(m,(i*1.9+(.9 if j%2 else 0),-.18,j*1.7),(1.84,.36,1.64),'x',srgb('#5d534e')*r.uniform(.75,1.15)) for i in range(-9,10) for j in range(-5,14)];return static(m)
def s_sombra(u,D,t):
    e=em_('sombra-de-capuz');a=e('um')-.12;b=e('será')-.16;c=e('mas')-.14;F0=(-7,10,15,.60,.44,.28,14)
    if u<a:   # as pecas se encaixam
        j=e('peças');x=u-j-.06;q=1-sm(u/(j+.06))**2.2;L=[put(sala_d(),(0,-8.6,-2.2))];bt=max(0,1-abs(x)/.12)
        for i,(px,py) in enumerate(PCX): r_=V(px,py,0)/1.95;o=V(px,py,0)+r_*V(1.35,2.6,0)*q+V(.3*math.sin(t*2+i),.3*math.cos(t*1.7+i),(.5+i*.4))*min(1,q*2);L.append(put(J_(peca_qc(i,'#dcc596',3.9),put(_pista(i),(0,0,.20),0,1.05)),o,0,1.,rot('z',(24,-30,-18,34)[i]*q)@rot('y',20*q*math.sin(t*2+i))))
        if 0<=x<.6: L.append(burst((0,0,.5),x,30,'#ffd98a',8,9,.14,.6))
        z=sm(u/a);return tela(J_(*L),mix((.4,-.4,25.5),(.1,-1.0,22.0),z),mix((0,-1.3,0),(0,-1.6,0),z),46,'sala_d',[(-4,6,10,1.1,.85,.58,16)],t=t,ext=16,cen=(0,0,0),shake=.26*bt,expo=1.28+.5*bt)
    L=[sala_d(False),chao_sala()]
    if u<b:   # a sombra simpatica: acena, mostra o brilho, e chuta
        mo=e('mostra');j=e('joga')+.06;w=u-a;x=u-j;S=1.12;ac=rampa(u,a+.05,a+.3)*(1-rampa(u,mo-.25,mo));ap=rampa(u,mo-.12,mo+.12)*(1-rampa(u,j-.75,j-.45));lev=rampa(u,j-.85,j-.42);ch=rampa(u,j-.16,j);vol=rampa(u,j+.35,j+.8);lk=lev*(1-vol)
        ax_=math.sin(t*12)
        po=dict(idle(t),spine=(-10*lk+4*math.sin(t*3)*ac,0,0),head=(-6*ac+8*math.sin(t*6)*vol,0,0),thighR=((-52*lk-34*ch*(1-vol)),0,0),shinR=((84*lk*(1-ch)+4),0,0),thighL=(6*lk,0,0),footR=(0,0,0))
        hR=mix(mix((-1.5,3.6,.4),(-1.0,8.0+.2*ax_,1.7+.45*ax_),ac),(-.9,6.2,2.3),ap);hR=mix(hR,(-.8,4.4,-.9),lk) if lk>0 else hR
        sh_,P,_=sombra_boneco(po,V(-4.6,0,0),90,S,t,.06,hand=(('R',tuple(hR)),),maos={'R':'apontar' if ap>.5 else 'aberta','L':'solta'});L+=[halo(-1.4,8.0,9.8,1.),sh_]
        is_=rampa(u,mo-.02,mo+.12);pn=rampa(u,mo-.35,mo+.25);eye=mix((-2.1,7.0,30.0),(-.2,6.8,27.5),pn);s_,F=isca(BUR+V(-.2,-.4,0),t,eye,is_*(1-.6*vol),1.25,t-u+mo);L.append(s_)
        an=rampa(u,mo+.22,j-.40);ol=rampa(u,mo+.02,mo+.25);o=mix(V(.7,0,5.4),V(1.05,0,5.6),an)
        if x<0: po2=pm(pm(dict(idle(t),head=(0,0,0)),walk(u*8,.8),4*an*(1-an)),espia(.85,t),rampa(u,j-.62,j-.30));yw=mix(-118,90,ol);ta=1-ol;q,_=dk(po2,mixe(expr('feliz'),expr('feliz',olho=1.2,iris=1.2),ol),tuple(o),yw,t,fala=False,sem=('sword',),wind=.1,**(tchau(t,'R',ta) if ta>.02 else {}));L.append(q)
        elif x<.62: pp,o2=no_ar(dict(idle(t),thighL=(-50,0,14),shinL=(50,0,0),thighR=(10,0,-10)),V(1.2+3.2*min(1,x/.40),5.6+4.6*x-26*x*x,5.6),(90+240*x,0,0),90);L.append(dk(pp,'surpreso',tuple(o2),90,t,fala=False,sem=('sword',),wind=1.4,maos='aberta',hand=tuple((n,tuple(mix((s_*1.35,6.7-s_*.3*math.sin(t*21),2.05),(s_*1.35,4.1,.75),rampa(x,.08,.24)))) for n,s_ in(('R',-1),('L',1))))[0])
        if 0<=x<.5: L.append(burst((.5,4.6,5.4),x,22,'#ffe2a8',3,9,.16,.45))
        if .55<x<1.4: L.append(poeirao(tuple(BUR+V(0,.2,0)),x-.55,24,4,.3,1.,'#c8a888',.5))
        return tela(J_(*L),eye,mix((-2.1,5.5,2),(-.1,5.4,2),pn),43,'sala_d',[(-1.4,9.5,8,1.15,.86,.55,13),F0,*F,*([(BUR[0]-1.6,3.4,BUR[2]+1.4,1.4*is_,.9*is_,.3*is_,5.5)] if is_>.02 else [])],t=t,ext=20,cen=(0,4,3),shake=.36*max(0,1-abs(x-.02)/.11)+.12*max(0,1-abs(x-.62)/.1))
    if u<c:   # a luz muda, e a sombra do diretor vai virando a do Patches, de baixo para cima; depois ela da dois passos para tras
        pr=e('próprio')-.05;te=e('teoria')-.04;w=u-b;k=rampa(u,e('será')+.10,pr+.12);yc=mix(-.4,15.,k);S=1.36;ac=rampa(u,pr+.10,pr+.30);ps=rampa(u,pr+.42,pr+.72)+rampa(u,pr+.86,pr+1.16);an=(4*math.sin(math.pi*min(1,ps%1))/4 if 0<ps<2 else 0);o=V(.4-1.25*ps,.10*an,0);ph=ps*math.pi
        lz=1-.55*(k>0)*(k<1)*(.5+.5*math.sin(u*46));L.append(halo(-.3,8.4,10.4,lz));ps0=dict(idle(t),head=(0,0,3*math.sin(t*2)),spine=(0,0,2*math.sin(t*2)));wk=walk(-ph+math.pi/2,.55);pp=pm(ps0,{q_:wk[q_] for q_ in('thighL','thighR','shinL','shinR','footL','footR','bob')}|ps0,0) if an<.02 else dict(ps0,**{q_:wk[q_] for q_ in('thighL','thighR','shinL','shinR')})
        if k<1: q,P,I_=sombra_boneco(ps0,tuple(o),34,S,t,.07,maos='solta');f=q[0][...,1].mean(1)>=yc;L.append((q[0][f],q[1][f],q[2][f]))
        if k>0: L.append(som_patches(pp,'sorrisao',o,34,S,t,.072,ac,None if k>=1 else yc))
        if 0<k<1: L.append(slab((-.3,yc,.2),(6.4,.10,.04),'#ffe2a8',1.5))
        cd=rampa(u,te-.02,te+.18);pl=u-te;sw=9*math.exp(-3*max(0,pl))*math.cos(9*max(0,pl)) if pl>0 else 0;dy=9*(1-min(1,max(0,(pl+.22)/.22)))**2
        pk=rampa(u,e('será')+.05,e('será')+.45);sus=rampa(u,pr,pr+.2);hd=dict(idle(t),head=(-10,-36,0));fa=mixe(mixe(expr('curioso'),expr('surpreso'),sus),expr('serio',pal=.42),rampa(u,te,te+.3));L.append(dk(hd,fa,tuple(BUR+V(-.2,-13+7.6*pk-.25*sus*math.sin(min(1,(u-pr)/.3)*math.pi)*(u>pr),.2)),-24,t,fala=False,sem=('sword',),wind=.05,hand=(('R',(-1.0,4.1,1.35)),('L',(1.0,4.1,1.35))))[0])
        if pl>-.24: L.append(put(placa_m('SÓ TEORIA DE FÃ',9.6,1.9,'#a06c40','#fff2cf',1.25,1.5,.35),(.6,16.6+dy,6.0),0,.92,rot('z',sw)))
        z=sm(w/(c-b));bk=rampa(u,te-.3,te+.2);return tela(J_(*L),mix(mix((1.0,6.2,29.0),(.8,6.4,28.0),z),(.8,7.0,33.0),bk),mix((.9,5.2,0),(.7,6.2,2),bk),44,'sala_d',[(-.3,9.5,7,1.05*lz,.80*lz,.52*lz,13),(2.6,6.5,13,.85,.64,.44,11),(2,14,17,.8,.62,.42,9)],t=t,ext=20,cen=(0,4,3),shake=.14*max(0,1-abs(pl)/.12)+.10*max(0,1-abs(u-pr-.15)/.1))
    # quem colocou todas as outras armadilhas?
    g0=e('quem');h1,h2,h3,h4=e('colocou')+.05,e('todas')+.05,e('outras'),e('armadilhas')+.12;w=u-c;L=[masmorra()];lz=rampa(u,g0-.12,g0+.10);sh=0.
    L.append(put(halo(0,11,12.5,.92*lz+.08),(0,0,-5.8)))
    if lz>.03:   # a sombra enorme do diretor atras dele, com a caneta na mao
        mv=.35*math.sin(t*5);po=dict(idle(t),spine=(4,0,0),head=(12,8*math.sin(t*1.3),-6));q,P,I_=sombra_boneco(po,V(-.2,-5.6,0),0,2.25,t,-5.62,hand=(('R',(-2.55+mv*.3,7.2+mv,.5)),),maos={'R':'pinca','L':'solta'});p=V(*(V(*(I_['g'](palma(I_['W'],'R',.35,.1)[0])))*2.25+V(-.2,-5.6,0)));m=M();lathe(m,[(-1.6,.03),(-.7,.32),(3.2,.36),(3.3,.2)],'x',srgb(PRETO),V(p[0],p[1],-5.5),rot('z',-24),seg=6);k_=(rampa(u,g0-.12,g0+.15));L+=[(q[0]-V(0,9*(1-k_),0),q[1],q[2]),put(som_(static(m),-5.55),(0,-9*(1-k_),0))]
    o=V(0,0,1.0);ol=lambda h,s_:s_*max(0,1-abs(u-h-.18)/.26);ex=expr('serio',olho=1.12,ab=.05,ox=.16*(ol(h1,1)-ol(h1+.45,1)+ol(h2,-1)+ol(h3,1)-ol(h4,1)),oy=-.10*ol(h2,1));enc=.5*max(0,1-abs(u-h1-.1)/.3)+.4*max(0,1-abs(u-h3-.05)/.25)+.7*max(0,1-abs(u-h4-.1)/.35);q,W=dk(dict(idle(t),spine=(-7*enc,0,0),bob=-.25*enc,head=(2,0,0)),mixe(expr('curioso',oy=.10),ex,rampa(u,h1-.2,h1)) if u<h4+.3 else expr('serio',pal=.46),tuple(o),0,t,fala=False,sem=('sword',),wind=.1+enc,hand=(('R',(-1.62,3.95,.35)),('L',(1.62,3.95,.35))));L.append(q)
    if u>h1-.30: x=u-h1+.30;an=-74*math.cos(min(x,9)*3.6)*(.985**(x*10));L.append(put(machado_p(),(0,19.5,4.6),0,1.,rot('z',an)))
    y=u-h2
    if y>-.02: k=min(1,(y+.02)/.07);[L.append(put(espinhos(4,2,1.0,3.6),(x_,-3.7*(1-k),z_),r_)) for x_,z_,r_ in((-4.6,2.2,14),(4.6,2.2,-14))];sh+=.18*max(0,1-abs(y-.04)/.1)
    y=u-h3   # flechas: na parede e no chapeu
    for i,(fx,fy,fz,dy_) in enumerate(((-3.6,9.4,-5.6,0),(3.4,11.0,-5.6,.10),(-4.8,13.2,-5.6,.20),(4.9,7.2,-5.6,.26),(.55,9.55,1.2,.15))):
        yy=y-dy_
        if yy>-.10: k=min(1,(yy+.10)/.10);p=V(fx,fy,fz)+V(.10*fx,.6,26)*(1-k);d_=V(-.03*fx,-.05+(.06*math.exp(-9*max(0,yy))*math.sin(yy*60) if k>=1 else 0),-1);L.append(flecha(p-d_*5.75,d_,1.5))
    y=u-h4+.34
    if y>0: k=min(1,y/.34);ry=mix(26,3.1,k*k);bb=max(0,y-.34);L.append(put(pedrona(3.2),(5.3+.0*bb,ry+1.0*abs(math.sin(min(bb,.36)/.36*math.pi))*(bb<.36),-2.4),0,1.,rot('z',-40*min(1,bb/.5))));sh+=.42*max(0,1-abs(bb-.02)/.14)*(bb>0);L.append(poeirao((5.3,.1,-1.4),bb,40,5,.45,1.4,'#a89888',.5)) if bb>0 else None
    z=sm(w/(D-c));return tela(J_(*L),mix(mix((.3,7.0,21.0),(.2,6.6,27.5),rampa(u,g0-.4,g0+.3)),(.0,6.6,30.0),z),mix(mix((0,6.4,0),(0,6.6,0),rampa(u,g0-.4,g0+.3)),(0,6.7,0),z),44,'sala_d',[(-6,9,14,1.15,.85,.55,16),(0,12,0,1.0*lz,.72*lz,.42*lz,13),(5,6,10,.4,.3,.22,12)],t=t,ext=24,cen=(0,5,0),shake=sh)
@unico
def _elmo_a():
    """elmo de cavaleiro aberto na frente, com a viseira levantada, no espaco da cabeca do boneco: deixa o rosto aparecer"""
    m=M();c=srgb('#8b8f9a');ou=srgb('#b8954c');n=24;NV=[(6.70,1.50),(7.12,1.60),(7.9,1.64),(8.72,1.60),(9.22,1.36),(9.58,.84),(9.72,.04)];P=lambda g,y,q:V(q*math.sin(g),y,q*math.cos(g)*1.0+.02)
    for k in range(len(NV)-1):
        for i in range(n):
            a,b_=2*math.pi*(i-.5)/n,2*math.pi*(i+.5)/n;g=abs((math.degrees((a+b_)/2)+180)%360-180)
            if g<50 and k in(1,2): continue
            if g<36 and k==0: continue
            (y0,r0),(y1,r1)=NV[k],NV[k+1];m.quad(P(a,y0,r0),P(b_,y0,r0),P(b_,y1,r1),P(a,y1,r1),c*(1.05 if (i+k)%2 else .93),'x',v=.02);m.quad(P(a,y0,r0-.06),P(b_,y0,r0-.06),P(b_,y1,max(.02,r1-.06)),P(a,y1,max(.02,r1-.06)),c*.35,'x',v=.02)
    for s in(-1,1): g=s*math.radians(52.5);box(m,(P(g,7.9,1.63)),(.16,1.66,.16),'x',ou,rot('y',s*52));box(m,P(s*math.radians(88),8.55,1.68),(.36,.36,.20),'x',ou,rot('y',s*88))
    for i in range(6): a,b_=math.radians(-54+18*i),math.radians(-54+18*(i+1));m.quad(P(a,8.66,1.64),P(b_,8.66,1.64),P(b_,8.84,1.62),P(a,8.84,1.62),ou,'x')
    R=rot('x',-62);o=V(0,8.62,.25)   # a viseira, erguida na testa
    for i in range(8):
        a,b_=math.radians(-60+15*i),math.radians(-60+15*(i+1))
        for (y0,r0),(y1,r1),kk in(((-.62,1.66),(-.12,1.74),1.),((-.12,1.74),(.02,1.72),.16),((.02,1.72),(.42,1.62),1.08)): f=lambda g,y,q:o+R@V(q*math.sin(g),y,q*math.cos(g)-.25);m.quad(f(a,y0,r0),f(b_,y0,r0),f(b_,y1,r1),f(a,y1,r1),c*kk*(1.04 if i%2 else .95),'x',v=.02)
    return static(m)
def cav_patches(pose,face,o,yaw,t,**k):
    """o cavaleiro sem memoria: armadura de cavaleiro, e a cara do Patches dentro do elmo aberto. Devolve malha e juntas"""
    from povo import aventureiro
    a_,I_=aventureiro('jovem','guerreiro',pose,'neutro',o,yaw,t,**k);Rh,bh=I_['W']['head'];y=((a_[0].mean(1)-V(*o)-bh)@Rh);z_=~((y[:,1]>6.62)&(np.hypot(y[:,0],y[:,2])<1.95)|(y[:,1]>6.98));L=[(a_[0][z_],a_[1][z_],a_[2][z_])];h=cabeca_patches(face,t=t,pano=0);g=lambda T:T@Rh.T+bh+V(*o)
    L.append((g(h[0]+V(0,6.95,.04)),h[1],h[2]));L.append((g(_elmo_a()[0]),_elmo_a()[1],_elmo_a()[2]))
    for s,N in((-1,'R'),(1,'L')): R,b_=I_['W']['shin'+N];p=I_['g'](R@V(s*.62,0,-.05)+b_);L.append(bota((p[0],o[1],p[2]),yaw+s*6,.84))
    return J_(*L),I_
# ---- 13. sem memoria: a cena pronta 'nome', e depois a mao que ajuda
G.update(cinzento=dict(sun=(-.5,.5,.6),sunc=(.62,.56,.52,.8),amb=((.065,.06,.07),(.145,.14,.165)),fog=((.24,.21,.20),.011,(.10,.095,.12),.95),expo=1.34,bloom=.6))
G['nome_c']={**limpo(.013,'cinza'),'expo':1.9}
RESG=[.68,-.19,.25,-.35,3.88,-3.23]   # do pulso do cavaleiro ao do Donecker, com uma mao segurando a outra; e onde as duas se encontram
MPOCO=(1.40,5.55,2.15)   # a esquerda do Donecker dentro do buraco, sem encostar na parede
def s_sem_memoria(u,D,t):
    e=em_('sem-memoria');b=e('vira')-.14;c=e('quem')-.10
    if u<b:   # ele inteiro, com cor; a memoria vai embora, e a cor junto
        pe_=e('perde');k=rampa(u,pe_-.10,pe_+.55);cor=1-k;ol=rampa(u,.5,.9)*(1-rampa(u,pe_-.3,pe_));o=V(0,0,-4.4);z=sm(u/b);po=parado(t,head=(6-10*ol+26*k,18*ol,0),spine=(10*k,0,0),bob=-.18*k);hs=mix((1.75,3.9,.5),(1.35,5.7,1.95),ol)
        q=patches(po,cara_patches('malandro',ox=.5*ol,oy=-.6*ol) if u<pe_-.1 else 'perdido',tuple(o),-8,t,hand=('L',tuple(hs)),maos={'L':('solta','aberta',ol)},pulso={'L':((-.2,.8,.55),(-.35,.25,-1),max(.01,ol))})[0];q=tint(q,'#6f6c74',.90*k) if k>.01 else q
        L=[ruina_b(),cinza(t,(0,8,2),80,(22,18,20)),q];f=.16*math.sin(t*9)
        if .02<k<.98: L.append(motes(t,26,(o[0],6.0,o[2]+.6),(1.6,3.4,1.2),7,'#ffc27a',.13,1.6*math.sin(k*math.pi),.8,.9))
        return tela(J_(*L),mix((1.2,6.9,9.5),(.2,7.2,6.6),z),mix((.1,6.3,-4.4),(.0,7.1,-4.4),z),44,'cinzento',[(3.2,5.2,0.4,(2.3+f)*cor+.05,(1.32+f*.5)*cor+.06,.50*cor+.08,9),(-7,10,8,.55,.46,.42,17)],t=t,ext=24,cen=(-1,3,-4))
    F=[(-7,10,13,.95,.72,.52,17),(7,6,8,.45,.38,.36,13)];L=[ruina_b(),cinza(t,(0,8,2),80,(22,18,20))];KO=V(-1.9,0,-5.9)
    aj=e('ajuda');x=u-c;est=rampa(u,c+.35,aj-.10);pux=min(1,max(0,(u-aj-.12)/.52));pro=rampa(u,aj+.60,aj+.90)
    if u<c:   # o cavaleiro olha a propria mao e coca o elmo: quem sou eu?
        w=u-b;ol=rampa(w,.05,.35)*(1-rampa(u,e('não',0)+.35,e('não')+.7));dv=1-ol;cg=rampa(u,e('não')+.30,e('não')+.62)
        k_,I_=cav_patches(dict(idle(t),head=(16*ol-4*dv,-14*ol+8*cg,11*cg),spine=(5*ol,0,0)),'perdido' if cg<.5 else 'triste',KO,14,t,maos={'R':('solta','aberta',cg),'L':('solta','aberta',ol)},hand=(('R',tuple(mix((-1.70,3.9,.4),(-2.12,7.95+.14*math.sin(t*12),.35),cg))),('L',tuple(mix((1.70,3.9,.4),(1.45,5.5,1.95),ol)))),pulso={'L':((-.2,.8,.55),(-.3,.25,-1),max(.01,ol)),'R':((.35,1,.1),(1,-.2,0),max(.01,cg))});L.append(k_)
        z=sm(w/(c-b));return tela(J_(*L),mix((-1.0,5.6,10.5),(-.6,6.6,13.0),z),mix((-1.8,5.6,-5.6),(-1.4,6.0,-5.6),z),42,'cinzento',F,t=t,ext=24,cen=(-1,3,-4))
    # ele estende a mao, as duas se encontram, e o Donecker sobe
    KD=26;dn=V(2.2,0,-3.2);o=mix(dn+V(0,-5.2+.10*math.sin(t*3),0),V(2.7,0,-5.6),pux)+V(0,4.2*math.sin(pux*math.pi),0);mh=V(*RESG[3:])
    ko=pm(pm(dict(idle(t)),dict(idle(t),spine=(38,-10,0),head=(-18,-2,0),thighL=(-34,0,8),shinL=(48,0,0),thighR=(-28,0,-4),shinR=(40,0,0),footL=(-14,0,0),footR=(-12,0,0),bob=-.85),est),dict(idle(t),head=(0,-24,0)),pro);hk=mix(mh,o+V(-1.55,6.3,1.1),pux) if pux>0 else mh;alvo=mix(KO+V(1.8,3.9,.7),hk,est*(1-pro))
    k_,I_=cav_patches(ko,'quieto' if est<.5 else 'simpatico',KO,KD,t,hand=(('L',no_tronco(ko,alvo,KO,KD)),),maos={'L':'aberta' if pux<=0 else 'segurar','R':'solta'});L.append(k_)
    fc=mixe(expr('medo',ox=-.14,oy=.02,olho=1.1),expr('curioso',ox=-.10,oy=.10),est);fc=mixe(fc,expr('feliz',ox=-.08),pro);po=pm(dict(idle(t),head=(-4-12*est,-24-10*est,0)),dict(idle(t),head=(0,-26,0)),pro)
    if 0<pux<1: po=dict(idle(t),head=(-10,-20,0),thighL=(-40,0,8),thighR=(-20,0,-8),shinL=(50,0,0),shinR=(40,0,0))
    ha=None;sg=rampa(u,aj-.30,aj+.0)
    if pux<=0: ha=(('L',MPOCO),('R',mix(V(-1.75,3.9,.55),no_tronco(po,mh+V(*RESG[:3]),o,4),sg)))
    elif pux<1: ha=(('R',no_tronco(po,hk+V(*RESG[:3]),o,4)),)
    q,_=dk(po,fc,tuple(o),4,t,fala=False,sem=('sword',),wind=.15+1.*(0<pux<1),hand=ha,maos={'R':('solta','segurar',sg) if pux<=0 else 'segurar' if pux<1 else 'solta','L':'solta'});L.append(q)
    if pro>0: L.append(poeirao((2.7,.1,-5.2),u-aj-.64,26,4,.3,1.,'#b0a098',.5))
    z=sm(x/(D-c));return tela(J_(*L),mix((.5,6.6,13.5),(.6,6.8,16.5),z),mix((.2,4.3,-4.6),(.4,4.9,-5.2),rampa(u,aj,aj+.6)),44,'cinzento',F,t=t,ext=24,cen=(0,3,-3))
# ---- 14. o ultimo chute: o caminho certo
G.update(cinzas_p=dict(sun=(.15,.22,-.96),sunc=(1.5,.66,.30,.8),amb=((.10,.07,.075),(.21,.165,.18)),fog=((.62,.30,.17),.0052,(.24,.17,.22),.97),expo=1.22,bloom=.7))
YP=16.   # altura do penhasco
@unico
def penhasco_c():
    """penhasco de pedra em z=0, de y=0 a YP, com o alto para tras (-z) e o caminho de laje embaixo, para +z"""
    m=M();r=don.rng;c=srgb('#6f5f5e');_rocha_p(m,lambda a,b:(-34+68*a,-1+(YP+1)*b,.9*math.sin(a*23)*(1-b)-.0),28,8,c,r,1.1)
    for i in range(-14,15):
        for j in range(12): a=V(2.4*i,YP,-2.6*j-2.6+.2);m.quad(a+V(0,r.uniform(-.1,.12),0),a+V(0,0,2.6),a+V(2.4,0,2.6),a+V(2.4,r.uniform(-.1,.12),0),srgb('#7d6a64')*r.uniform(.78,1.15),'x',v=.04)
    for j in range(22):   # o caminho
        for i in range(-2,3): box(m,(1.75*i+(.5 if j%2 else 0),-.10,1.2+1.9*j),(1.68,.36,1.82),'x',srgb('#a08a76')*r.uniform(.8,1.15))
    [rock(m,(s*r.uniform(6.5,22),-.3,r.uniform(1,40)),r.uniform(.5,2.2),'#6a5a58') for s in(-1,1) for _ in range(12)];return J_(static(m),put(static(ground('#7a6560',120,40,14,.25,20)),(0,-.55,20)))
@unico
def longe_c():
    """ao fundo do alto: dunas de cinza e torres afundadas"""
    m=M();r=don.rng
    for x,z,h,w,a in((-46,-120,34,8,9),(-20,-150,46,9,-6),(34,-128,30,7,12),(62,-150,50,10,-9),(8,-190,38,9,4)): lathe(m,[(-10,w),(h*.7,w*.8),(h*.72,w*1.1),(h*.8,w*1.05),(h,.3)],'x',srgb('#5a444a'),(x,YP-4,z),eul(0,0,a),seg=7)
    for x,z,w,h in((-60,-90,50,12),(40,-100,60,10),(-5,-130,70,14),(90,-140,60,16)): lathe(m,[(-6,w),(h*.5,w*.6),(h,w*.08)],'x',srgb('#7a5a54'),(x,YP-5,z),seg=9)
    return static(m)
def sol_c(o,r=26.,e=1.9):
    m=M();[lathe(m,[(0,.01),(.01,r*k)],'x',srgb(c),(0,0,2.*i),rot('x',90),seg=40) for i,(k,c) in enumerate(((1.10,'#f08a4a'),(1.,'#ffc27a')))];return lum(put(static(m),o),e)
@unico
def _lant():
    m=M();box(m,(0,.5,0),(1.0,1.0,1.0),'x',srgb('#6a5a56'));lathe(m,[(1.0,.18),(2.6,.16)],'x',srgb('#3c3238'),seg=6);lathe(m,[(3.9,.75),(4.4,.08)],'x',srgb('#3c3238'),seg=6);return static(m)
def lant(o,k,t):
    """lanterna de beira de caminho; k: acesa 0 a 1"""
    l=slab((0,0,0),(.78,1.1,.78),'#ffc24a' if k>.05 else '#4a3c38',1.05*k*(1+.08*math.sin(t*9+o[2])) if k>.05 else 0);return J_(put(_lant(),o),put(l,V(*o)+V(0,3.25,0)))
OMBRO=[2.44,5.58,.75,-.37,.80,.27]   # a mao dele no ombro do Donecker: o pulso (contra os pes do Donecker) e para onde vao os dedos
def s_ultimo(u,D,t):
    e=em_('ultimo-chute');a=e('só')-.10;pu=e('joga')+.02;b=pu+.36;OE=V(0,YP,-1.15);FL=(0,YP-2.5,5.5,1.5,.95,.40,9);PX=4.0
    if u<b:   # de frente: ele ja sabe. O Patches chega do lado, poe a mao no ombro dele, e empurra
        x=u-pu;ch=min(1,max(0,(u-.20)/1.55));px=mix(10.5,PX,ch*(2-ch));vira_=rampa(u,1.45,1.95);olh=rampa(u,1.15,1.4)*(1-rampa(u,1.95,2.25));sb_=rampa(u,2.1,2.5);om=rampa(u,a-.05,a+.38);emp=rampa(x,-.10,.10);prp=rampa(x,-.34,-.14)*(1-emp)
        k=max(0,x);ti=min(80,46*rampa(x,.0,.22)+150*max(0,x-.12));od=OE+V(0,-13*max(0,x-.12)**1.6*3,2.6*max(0,x-.03)*3)
        po=dict(idle(t),head=(24*(1-rampa(u,.6,1.1))-3*sb_-10*emp,34*olh,0),spine=(4-5*sb_,0,0),root=(ti,0,0));fc=mixe(expr('curioso',oy=-.14),mixe(expr('ironico',ox=.16,pal=.25),expr('sereno',sorr=.6,pal=.98),sb_),rampa(u,1.0,1.3))
        q,_=dk(po,fc,tuple(od),0,t,fala=False,sem=('sword',),wind=.45+k*2,hand=(('R',(-1.75,3.9+.9*emp,.5+.9*emp)),('L',(1.75,3.9+.9*emp,.5+.9*emp))),maos='solta')
        yw=mix(-90,-34,vira_);op=V(px,YP,-.75);an=(1-vira_);pp=pm(parado(t,head=(4,-14*vira_+8*math.sin(t*2)*0,0)),walk(u*8.5,.75),an) if an>0 else parado(t,head=(4+6*emp,-16+30*rampa(x,.14,.34),0),spine=(6*emp-3*prp,-10*emp+8*prp,0))
        tap=.10*max(0,math.sin((u-a-.42)*13))*(a+.42<u<a+.9);al=mix(mix(op+V(-1.35,3.9,.5),OE+V(*OMBRO[:3])+V(0,tap,0)+V(.9,-.3,.5)*math.sin(om*math.pi),om),mix(OE+V(2.75,5.7,.25),OE+V(1.75,5.9,1.6),rampa(x,.0,.2)),rampa(x,-.34,-.12));al=mix(al,op+V(-1.5,4.3,1.0),rampa(x,.20,.34))
        kw=dict(hand=('R',tp_peito(pp,al,op,yw)),maos={'R':('solta','reta',max(om,.01))},pulso={'R':(tuple(mix(OMBRO[3:],(-.35,1,.25),prp+emp)),tuple(mix((-.6,-.4,-.8),(-.6,-.1,.7),prp+emp)),max(.01,om*(1-rampa(x,.2,.3))))}) if om>.01 else {}
        la=tp(pp,'malandro' if u<1.5 else 'sereno' if x<-.30 else 'sorrisao',tuple(op),yw,t,**kw);z=sm(u/a);w=max(0,u-a);zz=sm(w/(b-a))
        L=[penhasco_c(),longe_c(),sol_c((9,YP+17,-210),30),q,la,cinza(t,(0,YP+8,2),110,(20,18,16))]
        eye=mix((1.6,YP+5.6,20.5),(1.5,YP+6.2,18.0),z) if u<a else mix((3.4,YP+6.6,17.0),(3.0,YP+6.5,16.0),zz);at=mix((.9,YP+5.0,0),(1.4,YP+5.4,0),z) if u<a else (1.75,YP+5.5,-1.0)
        return tela(J_(*L),eye,at,43,'cinzas_p',[FL,(-6,YP+9,12,.85,.62,.50,16)],t=t,ext=22,cen=tuple(OE+V(0,3,0)))
    # la embaixo: ele cai em pe, e o caminho se acende. La em cima, o Patches acena contra o sol
    w=u-b;ca=.42;k=min(1,w/ca);y=mix(15.5,0,k*k);no=w-ca;ag=math.exp(-7*max(0,no))*(no>0);fe=rampa(u,D-.75,D-.35);vi=rampa(u,e('certo')+.15,e('certo')+.55)*(1-fe);ac=rampa(u,e('certo')+.45,e('certo')+.75)*(1-fe)
    po=dict(idle(t),thighL=(-22,0,8),shinL=(26,0,0),head=(-4,0,0)) if no<0 else pm(dict(idle(t),head=(-24*vi,0,0)),dict(idle(t),bob=-1.7,spine=(26,0,0),head=(4,0,0),thighL=(-60,0,10),thighR=(-60,0,-10),shinL=(80,0,0),shinR=(80,0,0),footL=(-20,0,0),footR=(-20,0,0)),min(1,ag))
    ab_=1-rampa(no,.05,.35);kd=tchau(t,'R',ac) if ac>.02 else dict(hand=(('R',tuple(mix((-1.75,3.9,.5),(-2.75,6.1,.7),ab_))),('L',tuple(mix((1.75,3.9,.5),(2.75,6.1,.7),ab_)))),maos='aberta' if no<.1 else 'solta')
    q,_=dk(po,mixe(expr('surpreso'),expr('feliz'),rampa(w,.6,.9)),(0,y,5.6),150*vi,t,fala=False,sem=('sword',),wind=1.3 if no<0 else .35,**kd);L=[penhasco_c(),q,cinza(t,(0,12,8),110,(24,28,20))];F=[]
    for i in range(5):
        for s_ in(-1,1): ho=ca+.10+.16*i;kk=rampa(w,ho,ho+.12);zz=3.0+6.4*i;L.append(put(lant((0,0,0),kk,t+i),(s_*5.4,0,zz),0,.85));(kk>.02 and i<4) and F.append((s_*4.6,3.0,zz+.8,(.85 if i else .45)*kk,(.54 if i else .28)*kk,.2*kk,6.5))
    wv=rampa(u,e('certo')-.10,e('certo')+.15);L.append(tp(parado(t,head=(12,0,0)),'simpatico',(.3,YP+.1,-1.3),4,t,s=.92,**(tchau(t,'R',wv,9) if wv>.02 else {})));L+=[longe_c(),sol_c((2,YP+14,-120),23)]
    if no>0: L.append(poeirao((0,.1,5.8),no,44,3,.55,1.5,'#d8b898',.6))
    z=sm(w/(D-b));return tela(J_(*L),mix((.8,8.6,39.5),(.3,9.6,43.0),z),mix((0,8.4,0),(0,9.2,0),z),47,'cinzas_p',[*F,(-9,14,20,.8,.55,.42,20),(-3,YP+8,8,1.0,.70,.52,12)],t=t,ext=32,cen=(0,8,4),shake=.30*max(0,1-abs(no-.03)/.12))
# ---- 15. os dois na beira
BD=V(-2.55,0,-4.75);BB=V(2.50,0,-4.75)
def sentado_b(t,k=0.,**a):
    """sentado na beira, balancando as pernas. k: inclina para olhar embaixo"""
    d=dict(sitp(t),bob=-3.28,spine=(4+26*k,0,0),head=(2+16*k,0,0),thighL=(-82,0,7),thighR=(-82,0,-7),shinL=(80+18*math.sin(t*3.1),0,0),shinR=(80-18*math.sin(t*3.1),0,0));d.update(a);return d
MCOXA=[-1.556,4.20,1.434,-.445,-.047,-.038]   # a mao do Donecker descansando na coxa: o pulso no peito dele e para onde vao os dedos
def s_na_beira(u,D,t):
    """os dois sentados na beira: a caneca, o brinde, e a mao que puxa a mochila devagar"""
    e=em_('na-beira');of=rampa(u,e('todo')-.45,e('todo')+.02);br_=e('todo')+.06;vo=rampa(u,e('conhece')-.10,e('conhece')+.22);ol=rampa(u,e('lá')-.10,e('olhar')+.35);br=e('brilho')-.02;z=sm(u/D);eye=mix((-.6,7.0,16.8),(-.1,8.4,19.6),z);at=mix((-.2,4.0,-4),(-.05,3.1,-3.8),z);L=[ruina_b()]
    def pega(mc,p,f):   # centro da caneca, para onde olha a palma e para onde vao os dedos -> o pulso, segurando pela alca
        p,f=V(*p)/np.linalg.norm(p),V(*f)/np.linalg.norm(f);return mc-.80*p-.5*f-.12*p,(tuple(f),tuple(p),1)
    def caneca(g,B,duas=False): p=B[:,1]*V(1,0,1);p/=np.linalg.norm(p);R_=rot('y',math.degrees(math.atan2(p[2],-p[0])));q=J_(tranqueira(0),put(tranqueira(0),(0,0,0),180)) if duas else tranqueira(0);q=tint(q,'#5c5048',.75) if duas else q;L.append(put(q,V(*g)+.80*p-V(0,.525,0),0,1.25,R_))
    # Donecker: segura a caneca pela alca; oferece, brinda e descansa no colo
    ba=.10*max(0,1-abs(u-br_)/.12);kb=of*(1-vo);cm=mix(mix(V(-2.25,2.85,-2.45),V(-.97+ba,3.45,-2.40),of),V(-2.25,2.80,-2.45),vo);po=sentado_b(t,.85*ol);po['head']=tuple(V(*po['head'])+V(0,26*(1-ol)*(1-.3*vo),0));po['spine']=tuple(V(*po['spine'])+V(0,14*of*(1-vo),0))
    ct=mix(cm,cm+V(0,-.45,1.0),ol);wr,pl=pega(ct,mix((-1,0,.15),(-.2,0,1),kb),mix((.15,.1,1),(.9,.35,.2),kb))
    q,W=dk(po,mixe(mixe(expr('sereno'),expr('feliz',ox=.12),rampa(u,e('todo')-.4,e('todo'))),expr('feliz',oy=-.08,olho=1.15,iris=1.2,pal=0),ol),tuple(BD),0,t,fala=False,sem=('sword',),wind=.12,hand=(('L',no_tronco(po,wr,BD,0)),('R',MCOXA[:3])),maos={'L':'segurar','R':'solta'},pulso={'L':pl,'R':(MCOXA[3:],(.1,-1,0),1)});L.append(q);caneca(*palma(W,'L',.12,.5))
    # Patches: brinda com a direita, passa a caneca para a esquerda, e a direita desce ate a mochila
    tr=rampa(u,e('conhece')+.02,e('conhece')+.32);tc=e('conhece')+.36;ds=rampa(u,tc,tc+.62);px=rampa(u,e('truque')+.75,D-1.2);mx=mix(-.30,.62,px);bp=V(mx,.35,-6.75);pp=sentado_b(t+.8,.10*ol);oe=rampa(u,e('truque')+.1,e('truque')+.5);pp['head']=tuple(V(*pp['head'])+V(0,-24*(1-oe)-20*ol*oe,0));pp['spine']=tuple(V(*pp['spine'])+V(0,-12*of*(1-tr),0));kb=of*(1-tr)
    c0=mix(mix(mix(V(2.20,2.85,-2.45),V(.97-ba,3.45,-2.40),of),V(2.45,3.05,-2.30),tr),V(2.75,2.85,-2.35),rampa(u,tc,tc+.4));w1,p1=pega(c0,mix((1,0,.15),(.2,0,1),kb),mix((-.15,.1,1),(-.9,.35,.2),kb));w2,p2=pega(c0,(-1,0,.15),(.15,.1,1));sac=bp+V(.30,2.75,.35)
    if u>=tc: w1=mix(w1,sac,ds)+V(-.75,-.1,.4)*math.sin(ds*math.pi);p1=(tuple(mix(p1[0],(-.45,-.6,-.5),ds)),tuple(mix(p1[1],(-.2,-.6,.8),ds)),1)
    else: w2=mix(V(3.80,2.7,-2.55),w2,tr);p2=(p2[0],p2[1],max(.01,tr))
    q,I_=patches(pp,'simpatico' if u<br_+.5 else 'quieto' if u<e('truque')+.3 else cara_patches('malandro',ox=-.8*(1-px)+.2) if ol<.6 else 'sorrisao',tuple(BB),0,t,hand=(('R',tp_peito(pp,w1,BB,0)),('L',tp_peito(pp,w2,BB,0))),maos={'R':'segurar','L':'segurar' if u>=tc-.12 else 'solta'},pulso={'R':p1,'L':p2});L.append(q)
    c,B=palma(I_['W'],'R' if u<tc else 'L',.12,.5);caneca(I_['g'](c),B,True);L.append(put(mochila(),tuple(bp+V(0,.05*abs(math.sin(px*26)),0)),14-8*math.sin(px*20)*(0<px<1),.80))
    if abs(u-br_)<.35 and u>br_: L.append(burst((0,3.8,-2.4),u-br_,14,'#e8c48a',2,3,.10,.35))
    s_,F=isca(V(-.1,-1.5,.2),t,eye,.85+.5*max(0,1-abs(u-br-.15)/.35),1.5,t-u+br-1.25*4);f=pisca(t,t-u+br-1.25*4);L.append(s_)
    return tela(J_(*L),eye,at,43,'beira',[*luz_beira(t),*F,(0,.6,-1.2,1.5*f,.95*f,.32*f,7.),(-1,7,5,.75,.52,.45,12)],t=t,ext=24,cen=(0,2,-3))
# ---- 16. perdoou? E o brilho chama outra vez
def s_perdoou(u,D,t):
    e=em_('perdoou');a=e('escreve')-.16;b=e('ah')-.14;c=e('tem')-.20;OD=V(-.2,0,-5.9)
    if u>=c:   # o quadro do gancho, inclinando ate ficar igual ao primeiro
        tt=u-D;k=rampa(u,c+.05,e('brilhando')+.35);z=rampa(u,c,D-.25);bx=ponta_b(tt);q,F=cena_beira(u,tt,mix(.30,1.,k),None,mixe(expr('feliz'),expr('curioso'),rampa(u,D-.8,D-.1)),0.,(0,0,0),1.,[bx] if bx is not None else ());return tela(q,mix(CAMB[0]+V(1.2,-.6,2.6),CAMB[0],z),mix(CAMB[1]+V(.4,.9,0),CAMB[1],z),CAMB[2],'beira',F,t=tt,ext=26,cen=(-1,2,0))
    g=e('acabou')-.05;L=[ruina_b()];pv=rampa(u,g,g+.22)*(1-rampa(u,a-.30,a));gl=rampa(u,b+.08,b+.20);nota_=rampa(u,e('olha')-.06,e('olha')+.18);x1=e('perdoei')-.03;x2=e('não')+.05
    am=max(0,1-abs(u-e('perdoou')-.1)/.25);des=rampa(u,a+.02,a+.30)*(1-rampa(u,x1-.3,x1-.1));l1=rampa(u,x1-.05,x1+.15)*(1-rampa(u,x2-.15,x2));l2=rampa(u,x2,x2+.2)*(1-rampa(u,b-.15,b));ab=rampa(u,.30,.62)*(1-rampa(u,a-.30,a))
    po=dict(idle(t),head=(4*am+8*des+22*nota_,30*pv-32*l1+32*l2,9*rampa(u,e('perdoou')-.1,e('perdoou')+.1)*(1-pv)*(u<a)),spine=(6*des+12*nota_,8*pv,0))
    if des>.02: h=(('R',tuple(mix((-1.7,3.9,.5),(-1.15,4.6-.28*math.sin(u*11),1.95),des))),('L',(1.7,3.9,.5)));mm={'R':('solta','apontar',des),'L':'solta'};pp={'R':((.05,-1,.35),(1,0,.1),des)}
    else: h=(('R',tuple(mix((-1.7,3.9,.5),(-2.15,5.0,1.45),ab*(1-pv)))),('L',tuple(mix((1.7,3.9,.5),mix((2.15,5.0,1.45),(2.05,5.25,1.55),pv),ab))));mm={'R':('solta','aberta',ab*(1-pv)),'L':('solta','aberta',ab)};pp={'R':((-.5,.35,.8),(0,1,-.2),max(.01,ab*(1-pv))),'L':((.7,.25,.7),(0,1,-.2),max(.01,ab))}
    fc=mixe(expr('curioso'),expr('ironico',ox=.10),pv);fc=mixe(fc,expr('feliz'),rampa(u,a,a+.3));fc=mixe(fc,mixe(expr('surpreso',oy=-.14),expr('feliz',oy=-.12,olho=1.15,iris=1.2,pal=0),rampa(u,e('ali',1)-.1,e('ali',1)+.3)),nota_)
    q,_=dk(po,fc,tuple(OD),0,t,fala=u<b+.02,wind=.15,hand=h,maos=mm,pulso=pp);L.append(q)
    # ele do lado, tremendo de maos juntas; sai na ponta do pe; e no fim o sorriso aparece atras
    sai=rampa(u,a-.05,a+.70);x_=u-e('olha')+.20
    if sai<1:
        tr=.05*math.sin(t*50)*pv;jt=rampa(u,g-.30,g+.02);la=parado(t,head=(8*jt,-18+58*sai,0),spine=(3*jt,0,0),bob=-.35*jt) if sai<=0 else na_ponta(u*13,head=(-4,-30,0));o=(4.35+tr+6.5*sai,0,-6.1)
        kw=dict(maos='garra') if sai>0 else dict(hand=tuple((n,tuple(mix((s_*1.75,3.95,.55),(s_*.34,5.35,2.25),jt))) for n,s_ in(('L',1),('R',-1))),maos={n:('solta','reta',jt) for n in 'LR'},pulso={n:((-s_*.16,.55,1),(-s_,0,0),max(.01,jt)) for n,s_ in(('L',1),('R',-1))});L.append(tp(la,'simpatico' if u<g-.1 else 'pedinte' if sai<=0 else 'sorrisao',o,-20+110*rampa(sai,0,.25),t,**kw))
    if x_>0: ck=rampa(x_,0,.75);L.append(tp(na_ponta(u*9*(1-ck)+.4,head=(4,-14,-7*ck)),'sorrisao',(mix(8.8,3.75,ck),0,-9.2),mix(-90,-16,rampa(x_,.45,.85)),t,maos='garra'))
    for x,txt,xx,w_,s_ in((x1,'PERDOEI',-2.95,5.1,-1),(x2,'NÃO\nPERDOEI',2.95,5.1,1)):
        y=u-x
        if y>-.20: sw=s_*10*math.exp(-2.6*max(0,y))*math.cos(8.5*max(0,y)) if y>0 else 0;dy=9*(1-min(1,max(0,(y+.20)/.20)))**2;sb=11*rampa(u,b+.35,b+.95);L.append(put(placa_m(txt,w_,2.1 if s_<0 else 3.5,'#a06c40' if s_<0 else '#8a4438','#fff2cf',1.35,1.5,.25),(xx,15.5+dy+sb,-3.6),0,1.,rot('z',sw)))
    z=rampa(u,a-.3,a+.3);y_=rampa(u,b,b+.6);eye=mix(mix((1.4,6.8,17.5),(.2,7.2,21.5),z),(.5,8.2,17.0),y_);at=mix(mix((1.5,5.4,-5),(0,6.9,-5),z),(.5,4.7,-4),y_);s2,F=isca(V(.1,-.6,.6),t,eye,gl,1.7,t-u+b+.08);L.append(s2);f=pisca(t,t-u+b+.08)*gl
    return tela(J_(*L),eye,at,45,'beira',[*luz_beira(t),*F,(0,8,7,.95,.70,.55,15),(0,1.6,-2.2,2.3*f,1.45*f,.48*f,7),(4.5,9,-3,.5,.36,.28,9)],t=t,ext=24,cen=(0,3,-3),shake=.14*sum(max(0,1-abs(u-x-.02)/.1) for x in(x1,x2)))
def ponta_b(tt):
    """a ponta da bota na lateral: entra no ultimo segundo do video e recua nos primeiros decimos, para tomar impulso"""
    k=rampa(tt,-1.15,-.70)-rampa(tt,.02,.42)
    return bota(PB-DIR*(9.6-4.1*k)+V(0,0,0),YB,1.55,ponta=16*max(0,math.sin(tt*9))) if k>.01 else None
SC={'chute':s_bota,'receita':s_receita,'nome-dele':s_nome_dele,'robo-medroso':s_robo_medroso,'duas-setas':s_duas_setas,'confiavel':s_confiavel,'carimbo':s_carimbo,'aranha':s_aranha,'armadura-roubada':s_armadura,'bandeira':s_bandeira,'sem-carimbo':s_sem_carimbo,
 'sombra-de-capuz':s_sombra,'sem-memoria':s_sem_memoria,'ultimo-chute':s_ultimo,'na-beira':s_na_beira,'perdoou':s_perdoou}
EMO={'chute':'surpreso ironico ironico','receita':'serio curioso serio feliz','nome-dele':'curioso ironico surpreso','robo-medroso':'determinado surpreso ironico','duas-setas':'feliz serio serio','confiavel':'serio bravo bravo serio','carimbo':'serio curioso ironico','aranha':'feliz surpreso medo','armadura-roubada':'curioso','bandeira':'determinado sereno','sem-carimbo':'curioso surpreso','sombra-de-capuz':'feliz surpreso serio curioso','sem-memoria':'curioso medo feliz','ultimo-chute':'curioso sereno feliz','na-beira':'sereno feliz','perdoou':'curioso ironico feliz surpreso curioso'}
CLARO=(255,240,214)
# o nome de cada jogo aparece um instante quando a fala chega nele: (palavra, texto, tamanho)
JOGOS={'robo-medroso':('armored','ARMORED CORE',104),'duas-setas':('demons',"DEMON'S SOULS",100),'confiavel':('dark','DARK SOULS',118),'aranha':('bloodborne','BLOODBORNE',116),'armadura-roubada':('dark','DARK SOULS 3',108),'bandeira':('elden','ELDEN RING',118)}
def titulos(a,name,u,D,t):
    if name=='chute' and HIT-.02<=u<2.15: return np.clip(bate(a.astype(np.float32),'DE NOVO?!',330,150,u-HIT+.02,(255,206,92),1-rampa(u,1.98,2.14)),0,255).astype(np.uint8)
    if name in JOGOS:
        p,x,g=JOGOS[name];h=em(name,p)-.04
        if h<=u<h+1.25: return np.clip(bate(a.astype(np.float32),x,300,g,u-h,CLARO,1-rampa(u,h+1.05,h+1.24)),0,255).astype(np.uint8)
    return a
DESC={
 'chute':'O Donecker já está inclinado na beira do buraco, com o brilho no rosto. A bota entra pela lateral e acerta, DE NOVO?! bate gigante. De dentro do buraco: ele cai por cima da câmera, e lá em cima o Patches, de corpo inteiro, sorri e dá tchau. Ele atravessa cinco mundos, um dentro do outro, e chega ao fundo sentado, de braços cruzados, ao lado de cinco riscos na parede.',
 'receita':'A pegadinha passo a passo: de cima, como um mapa, com o Patches na ponta do pé atrás dele; do outro lado do buraco, com o Patches chamando com a mão; e de lado, em câmera lenta, dois passos para trás e o chute.',
 'nome-dele':'A ficha: o Patches de corpo inteiro, assobiando com a sacola que não cabe atrás das costas, e a placa PATCHES cai do lado. O calendário corre para trás até 2008, ele cresce e vira um robô gigante, com a mesma careca e as mesmas botas.',
 'robo-medroso':'O Donecker entre prédios quebrados. Um tiro leva o chapéu, que volta girando para a cabeça. O robô careca atira de longe, escondido atrás do prédio. Ele dá um passo, e o robô ergue a bandeirinha e vai embora de fininho.',
 'duas-setas':'Um castelo em corte, com duas setas TESOURO iguais e o Patches encostado na placa. Na primeira o chão abre e ele fica com a mochila. Na segunda, também, e ele ainda leva o chapéu.',
 'confiavel':'No escuro só existe a luz da lanterna. O Patches entra nela sorrindo, faz uma reverência, sai, e volta por trás para o chute. Corta: ele abre a lojinha embaixo da placa CONFIÁVEL, e o Donecker, todo enfaixado, faz a conta.',
 'carimbo':'O Patches passa atrás dele sem ser visto. Na parede iluminada, a sombra do diretor tira a sombra do Patches da gaveta. Depois a lista: cada jogo ganha o carimbo da cara dele, com o mesmo sininho do brilho, e os quatro dão tchau.',
 'aranha':'Um sorriso conhecido na janela. Aí ele sai inteiro: corpo de aranha remendado, oito patas em ponta e a cabeça do Patches. O aceno do Donecker fica no ar, e as patas pousam em volta dele.',
 'armadura-roubada':'O Patches com a armadura redonda que não é dele, o elmo em cima da careca e as botas de sempre embaixo. Faz pose de cavaleiro. No poço, um braço pelado sobe de dentro e pede ajuda, e ele assobia.',
 'bandeira':'O Patches ataca com um chute, o Donecker apara com a espada. Encurralado, ele cai de joelhos e tira uma bandeirinha branca, tremendo.',
 'sem-carimbo':'Três caixas na estante. Um Patches pequeno acena de trás da 1 e de trás da 3, e nada da 2. O Donecker puxa a do meio, olha pelo vão, e vê a sombra da cadeira do diretor, vazia.',
 'sombra-de-capuz':'Quatro peças de quebra-cabeça se encaixam. A sombra do diretor acena, aponta o brilho e chuta. A luz muda, e a sombra vira a do Patches, com os olhos e o sorriso acesos. A placa SÓ TEORIA DE FÃ cai, e no fim ele fica no meio de todas as armadilhas, com a sombra enorme de caneta na mão.',
 'sem-memoria':'O Patches em cores perde a memória, e a cor vai embora com ela. Depois, um cavaleiro de elmo aberto, com a cara dele lá dentro, estende a mão para o Donecker no buraco, e ajuda mesmo.',
 'ultimo-chute':'Pôr do sol de cinzas. O Donecker já sabe e fecha os olhos. O Patches chega do lado, põe a mão no ombro dele com carinho, e empurra. Ele cai em pé num caminho que se acende, e o Patches dá tchau lá de cima, contra o sol.',
 'na-beira':'Os dois sentados na beira, balançando os pés. Brindam com as canecas, e com a outra mão o Patches puxa devagar a mochila do Donecker, que se inclina para o brilho.',
 'perdoou':'Ele pergunta, com o Patches do lado, de mãos juntas e tremendo. O Patches sai na ponta do pé, as placas PERDOEI e NÃO PERDOEI caem, o brilho pisca no rodapé, e o sorriso volta atrás dele. Ele se inclina, a ponta da bota aparece na lateral, e emenda no gancho.'}
MOMENTO={
 'chute':dict(outros='corte: o fundo do buraco',cinco='os cinco riscos se acendem',nunca='o brilho pisca',jogos='os cinco riscos acesos',você='ele volta a olhar para a câmera'),
 'receita':dict(você='corte: do outro lado do buraco',brilho='o brilho aparece',do='o Patches chama com a mão',você_1='corte: de lado, em câmera lenta',bota='o chute em câmera lenta',buraco='ele olha para baixo, e o Patches passa atrás',embaixo='ele inclina a cabeça',sujeito='ele olha para o Patches',diz='volta a olhar para o brilho',simpático='o Patches balança a cabeça, simpático',pode='o Patches aponta para o buraco',olhar='os olhos dele brilham',amigo='ele se inclina'),
 'nome-dele':dict(patches='a placa cai',apronta='corte: o calendário',oito='2008',só='corte: ele cresce',robô='os olhos do robô acendem',começo='ele cresce',ele_1='cresce mais',pilotava='vira um robô gigante'),
 'robo-medroso':dict(atirava='o tiro leva o chapéu',lá='corte: lá longe',se='ele dá um passo',desistia='corte: a bandeirinha',embora='o robô vai embora',longe='a câmera termina de chegar perto',escondido='o robô se encolhe atrás do prédio',apertava='o robô aparece tremendo'),
 'duas-setas':dict(sem='o primeiro chão abre',ele='ele pula para fora',mortais='o segundo chão abre',cair='o chapéu cai',mesmo='ele abre a mochila',leva='ele acha a segunda seta',duas='vira para a seta',olho='o Patches espera pelo chapéu'),
 'confiavel':dict(patches='o Patches entra na luz',confiável_1='outra reverência',chuta='o chute',depois='corte: a lojinha',confiável='ele faz a reverência',ele='ele sai da luz',abre='ele chega no balcão',lojinha='a placa cai',vende='a câmera chega perto da etiqueta',nada='ele olha para a câmera'),
 'carimbo':dict(o='corte: a sombra',gosta='o Patches sai da gaveta',decidiu='corte: a lista',tudo='carimbo 1',fizer='carimbo 2',frente='carimbo 3',patches='carimbo 4',volta='ele pousa na mesa',personagens='ele dá pulinhos',favoritos='a sombra faz carinho nele'),
 'aranha':dict(aranha='ele sai inteiro da janela',ninguém='corte: o rosto dele',virou='a janela abre'),
 'armadura-roubada':dict(cavaleiro='corte: a pose',deixou='a câmera vai para o poço',pelado='a mão pede ajuda',fundo='corte: os dois',roubou='corte: das botas até a cara dele',gente='a armadura faz uma reverência',coitado='o braço sobe do poço',poço='ele olha para a armadura, que assobia'),
 'bandeira':dict(ataca='o golpe',quando='ele levanta a espada',implora='ele cai de joelhos com a bandeirinha',perdendo='o Patches recua',perdão='ele abaixa a espada'),
 'sem-carimbo':dict(dos='ele acena de trás da 1',dark='ele acena de trás da 3',segundo='corte: ele puxa a caixa',foi='corte: a cadeira vazia',não='a luz baixa',faltou='a câmera chega na caixa do meio',sabe='ele vira a caixa',quê='ele olha para cima',miyazaki='só o som: a caneta cai'),
 'sombra-de-capuz':dict(peças='o quebra-cabeça se encaixa',um='corte: a sombra acena',mostra='o brilho aparece',joga='o chute',será='corte: a luz começa a mudar',próprio='a sombra vira a do Patches',teoria='a placa cai',mas='corte: a masmorra',colocou='o machado',todas='os espinhos',outras='as flechas',armadilhas='a pedra',que='ele se vira',só='ele sai do buraco para ver',quem='a sombra enorme se acende'),
 'sem-memoria':dict(em='a música muda',diferente='ele olha a própria mão',perde='a cor vai embora',vira='corte: o cavaleiro',quem='corte: a mão estendida',ajuda='ele puxa',não='ele coça o elmo'),
 'ultimo-chute':dict(última='o Donecker já sabe',só='corte: a mão no ombro',joga='o empurrão',caminho='corte: ele cai em pé',certo='as lanternas se acendem'),
 'na-beira':dict(conhece='ele passa a caneca para a outra mão',truque='a mão vai para a mochila',olhar='os dois se inclinam',brilho='o brilho pisca',todo='o brinde',lá='começam a se inclinar'),
 'perdoou':dict(acabou='ele aponta para o Patches',escreve='aponta para baixo',perdoei='a primeira placa',não='a segunda placa',ah='o brilho pisca',tem='corte: o quadro do gancho',perdoou='ele abre os braços',olha='ele percebe o brilho',ali_1='o rosto dele se abre',brilhando='ele termina de se inclinar')}
def _ev_bota(d):
    e=em_('chute');c=e('outros')-.10;og=e('nunca')+.10
    return [('3d/sininho',0,.62,1.1),('3d/bota_pisa',.62,.55),('whoosh',HIT-.24,.60),('impact',HIT,1.15),('3d/batida',HIT,.85),('3d/petalas_',HIT+.05,.30,.7),('3d/vento',1.45,.62,2.2)]+[('whoosh',2.02+.306*i,.46) for i in range(5)]+[('3d/batida',c,.95),('3d/tomba',c+.02,.40,1.2)]+[('3d/toc',e('cinco')-.05+.085*i,.42) for i in range(5)]+[('3d/sininho',og,.62)]
def _ev_receita(d):
    e=em_('receita');b=e('você')-.12;c=e('do')-.10;dd=e('você',1)-.12;b0=e('bota')-.10
    return [('3d/sininho',.05,.45,1.4)]+[('3d/bota_pisa',.34*i+.30,.36) for i in range(4)]+[('whoosh',b,.25),*[('3d/bota_pisa',b+.75+.38*(i+1),.26) for i in range(4)],('3d/sininho',e('brilho')-.02,.66),('whoosh',c+.10,.28),('3d/tique',e('sujeito'),.35),('3d/arrasta',dd+.10,.26,.5),('3d/arrasta',dd+.75,.26,.5),('3d/bota_pisa',b0-.42,.50),('riser',b0-.30,.50,1.15),('whoosh',b0+.55,.45),('impact',d-.05,.75)]
def _ev_nome(d):
    e=em_('nome-dele');p0=e('patches')-.06;b=e('apronta')-.08;oi=e('oito')-.02
    return [('3d/bota_pisa',.32,.72),('3d/corrente',p0,.40,.7),('3d/carimbo',p0,.75)]+[('3d/pagina',b+(oi-b)*(i/7)**.8,.62) for i in range(7)]+[('impact',oi,.80),('3d/monta',e('começo')-.05,.55,.8),('3d/passo_gigante',e('começo')+.05,.55,.9),('3d/passo_gigante',e('ele',1),.65,.9),('3d/passo_gigante',e('pilotava'),.80,1.6),('3d/liga',e('robô')-.12,.55)]
def _ev_robo(d):
    e=em_('robo-medroso');tr=e('atirava')+.02
    return [('3d/vento',0,.34,6.),('whoosh',tr-.14,.40),('3d/explode',tr-.02,.42,.7),('3d/ricochete',tr,.85),('whoosh',tr+.45,.30),('3d/passo_gigante',e('escondido'),.35,1.2),('3d/pe_descalco',e('se')+.12,.55),('3d/lata_treme',e('se')+.25,.75,1.1),('3d/duvida',e('apertava')+.02,.32,.6),('3d/petalas_',e('desistia')-.02,.50,.7),('3d/confete_murcho',e('desistia')+.10,.35,.4)]+[('3d/passo_gigante',e('embora')+.02+.34*i,.42-.08*i,.5) for i in range(4)]
def _ev_setas(d):
    e=em_('duas-setas');q1,q2=e('sem')-.02,e('mortais')-.06;c2=e('ele')-.35
    return [('3d/pe_descalco',.34*i+.1,.32) for i in range(6)]+[('3d/porta',q1-.02,.35,.35),('3d/toc',q1,1.),('whoosh',q1+.10,.50),('3d/batida',q1+.70,.70),('3d/petalas_',q1+.85,.45,1.),('3d/moedas',q1+1.0,.42),('3d/chave',c2-.45,.30,.5),('whoosh',c2-.06,.42),('3d/pe_descalco',c2+.32,.60),('3d/tique',e('leva')+.02,.40),('3d/porta',q2-.02,.35,.35),('3d/toc',q2,1.),('3d/duvida',q2+.20,.40),('3d/queda',e('cair')+.02,.12,.4),('whoosh',e('cair')-.02,.45),('3d/tombo_longe',e('cair')+.02,.50)]
def _ev_confiavel(d):
    e=em_('confiavel');ch=e('chuta')+.18;b=e('depois')-.42;p1=e('patches')-.05
    return [('3d/grilos',0,.26,4.8)]+[('3d/pe_descalco',.36*i+.1,.36) for i in range(4)]+[('3d/bota_pisa',p1,.75),('3d/bota_pisa',p1+.30,.55),('3d/corrente',e('confiável')-.05,.40,.5),('3d/toc',e('confiável'),.70),('3d/moeda_cai',e('confiável',1),.28,.5),('3d/bota_pisa',e('ele')+.05,.40),('whoosh',ch-.22,.55),('impact',ch,1.05),('3d/batida',ch,.75),('3d/lata',ch+.35,.38,1.3),('3d/tombo_longe',ch+.45,.45,1.2),
        ('3d/sineta',b+.42,.80),('3d/pe_descalco',b+.12,.35),('3d/pe_descalco',b+.46,.35),('3d/porta',e('abre')-.12,.25,.5),('3d/toc',e('lojinha')-.05,.55),('3d/moedas',e('vende')-.02,.65),('3d/moeda_cai',e('nada')+.10,.40),('3d/duvida',e('nada')+.35,.35)]
def _ev_carimbo(d):
    e=em_('carimbo');a=e('o')-.10;g=e('gosta')-.05
    T_=[e('tudo')+.02,e('fizer')+.04,e('frente')+.04,e('patches')+.02];return [('3d/bota_pisa',.25+.42*i,.42) for i in range(4)]+[('3d/liga',a+.02,.45,1.),('3d/arrasta',g-.15,.50,.6),('3d/bota_pisa',e('volta')+.35,.75)]+[('3d/bota_pisa',e('personagens')+.30+.385*i,.40) for i in range(2)]+[('3d/petalas_',e('favoritos')-.1,.30,.6),('3d/pagina',e('decidiu')-.12,.70),('3d/pagina',e('decidiu')+.30,.35)]+[x for h in T_ for x in(('3d/carimbo',h,1.),('3d/sininho',h+.05,.42,1.3))]
def _ev_aranha(d):
    e=em_('aranha');ar=e('aranha')-.06
    return [('3d/grilos',0,.22,2.6),('3d/porta',e('virou')-.10,.45,.6),('3d/toc',e('virou')-.05,.80),('riser',ar-.55,.32,.6)]+[('3d/toc',ar+.08+.07*i,.50) for i in range(8)]+[('3d/passo_gigante',ar+.50,.55,1.4),('3d/rosnado',ar+.75,.26,1.1),('whoosh',e('ninguém')-.20,.35),('3d/duvida',e('ninguém')+.35,.40)]+[('3d/toc',e('ninguém')+.02+.12*i,.42) for i in range(4)]
def _ev_armadura(d):
    e=em_('armadura-roubada')
    return [('3d/lata',.05,.30,.9),('3d/pe_descalco',.40,.30),('3d/chave',e('roubou')-.05,.38,.8),('3d/lata',e('cavaleiro')-.08,.50,1.),('3d/fanfarra',e('cavaleiro')+.05,.42),('3d/lata_treme',e('gente')-.02,.30,.5),('whoosh',e('deixou')-.12,.40),('3d/batida',e('coitado')-.10,.50),('3d/pe_descalco',e('pelado')+.10,.30),('3d/assobio',e('fundo')-.08,.60,1.7),('3d/duvida',e('poço')+.42,.30)]
def _ev_bandeira(d):
    e=em_('bandeira');h=e('ataca')+.10
    return [('3d/sobe',0,.20,1.4),('3d/bota_pisa',.30,.50),('3d/bota_pisa',.72,.60),('whoosh',h-.20,.55),('impact',h,.80),('blade',h,.70),('3d/ricochete',h+.02,.25,.8),('blade',e('quando')+.05,.45),('riser',e('perdendo')-.35,.28,.9),('3d/confete_murcho',e('implora')-.12,.75,.5),('3d/petalas_',e('implora')+.02,.40,1.1),('3d/lata_treme',e('perdão')-.05,.22,.7),('3d/koto_triste',e('perdão')-.10,.22,1.4)]
def _ev_sem(d):
    e=em_('sem-carimbo');a=e('segundo')-.16;b=e('foi')-.34;nd=e('não')-.05
    return [x for h in(e('dos')-.06,e('dark')+.06) for x in(('whoosh',h,.26),('3d/plim',h+.12,.42))]+[('3d/duvida',e('faltou')-.02,.42),('3d/arrasta',a+.08,.55,.45),('3d/pagina',e('sabe')-.05,.40),('3d/tique',e('quê')-.08,.40),('whoosh',b,.28),('3d/porta',b+.10,.20,1.1),('3d/toc',e('miyazaki')-.45,.22),('3d/desliga',nd,.70),('3d/grilos',nd+.25,.24)]
def _ev_sombra(d):
    e=em_('sombra-de-capuz');j=e('joga')+.06;pr=e('próprio')-.05;te=e('teoria')-.04;h=[e('colocou')+.05,e('todas')+.05,e('outras'),e('armadilhas')+.12]
    return [('3d/petalas_',.05,.35,1.1),('3d/toc',e('peças'),1.),('3d/monta',e('peças'),.40,.5),('3d/liga',e('um')-.10,.45,.9),('3d/sininho',e('mostra')-.02,.66),('3d/pe_descalco',e('mostra')+.40,.40),('3d/pe_descalco',e('mostra')+.66,.40),('whoosh',j-.22,.55),('impact',j,1.05),('3d/batida',j,.75),('3d/tomba',j+.60,.55,1.),('3d/liga',e('será')-.16,.40,.9),('3d/bota_pisa',pr+.70,.50),('3d/bota_pisa',pr+1.14,.50),('3d/fumaca_',pr-.08,.55,.7),('3d/golpe_luz',pr+.10,.36,1.1),
        ('3d/pe_descalco',e('só')-.15,.35),('3d/corrente',te-.05,.35,.6),('3d/toc',te,.90),('3d/desliga',e('mas')-.14,.50),('3d/liga',e('quem')-.12,.50,.8),('whoosh',h[0]-.25,.55),('blade',h[0]-.02,.40),('whoosh',h[0]+.62,.40),('blade',h[1],.80),('3d/monta',h[1],.40,.4)]+[('3d/flecha',h[2]-.14+x,.55,.8) for x in(0,.12,.24)]+[('3d/batida',h[3],1.),('3d/passo_gigante',h[3],.75),('impact',h[3],.60),('3d/pedra_cai',h[3]+.25,.35,1.1)]
def _ev_memoria(d):
    e=em_('sem-memoria');aj=e('ajuda')
    return [('3d/vento',0,.20,7.5),('3d/bota_pisa',.55,.30),('3d/cura',e('em')-.45,.20,1.5),('3d/sobe',e('em')-.30,.18,1.2),('3d/apaga',e('perde')-.24,.34),('3d/lata',e('vira')-.10,.28,.7),('3d/bota_pisa',e('vira')+.12,.45),('3d/lata_treme',e('não')-.3,.22,.6),('whoosh',e('quem')-.10,.20),('3d/tique',aj-.02,.45),('whoosh',aj+.10,.40),('3d/pe_descalco',aj+.64,.65),('3d/lata',aj+.60,.18,.5),('3d/cura',aj+.45,.26,1.2)]
def _ev_ultimo(d):
    e=em_('ultimo-chute');a=e('só')-.10;pu=e('joga')+.02;b=pu+.36;ld=b+.42
    return [('3d/vento',0,.50,5.)]+[('3d/bota_pisa',.42+.37*i,.42) for i in range(4)]+[('3d/petalas_',a+.24,.30,.4),('3d/petalas_',a+.64,.30,.4),('whoosh',pu-.04,.42),('3d/batida',ld,.75),('3d/pe_descalco',ld,.60)]+[('3d/toc',ld+.10+.16*i,.22) for i in range(5)]+[('3d/luz_desce',ld+.05,.50,2.),('3d/cura',ld+.25,.35,1.7)]
def _ev_beira(d):
    e=em_('na-beira');return [('3d/vento',0,.18,6.5),('3d/toc',e('todo')+.06,.62),('3d/arrasta',e('truque')+.95,.22,.5),('3d/arrasta',e('truque')+1.75,.22,.5),('3d/petalas_',e('olhar')-.05,.24,.5),('3d/sininho',e('brilho')-.02,.66)]
def _ev_perdoou(d):
    e=em_('perdoou');return [('3d/lata_treme',e('acabou')-.02,.30,.9),('whoosh',e('acabou')-.08,.24)]+[('3d/pe_descalco',e('escreve')-.18+.24*i,.36) for i in range(3)]+[('3d/pe_descalco',e('olha')-.15+.24*i,.30) for i in range(3)]+[('3d/corrente',e('perdoei')-.10,.30,.5),('3d/toc',e('perdoei')-.03,1.),('3d/corrente',e('não')-.02,.30,.5),('3d/toc',e('não')+.05,1.),('3d/sininho',e('ah')-.06,.70),('3d/duvida',e('olha')+.05,.26,.5),('3d/sininho',e('tem')-.15,.50),('3d/bota_pisa',d-1.02,.55),('3d/sininho',d-1.25,.35)]
EV={'chute':_ev_bota,'receita':_ev_receita,'nome-dele':_ev_nome,'robo-medroso':_ev_robo,'duas-setas':_ev_setas,'confiavel':_ev_confiavel,'carimbo':_ev_carimbo,'aranha':_ev_aranha,'armadura-roubada':_ev_armadura,'bandeira':_ev_bandeira,'sem-carimbo':_ev_sem,'sombra-de-capuz':_ev_sombra,'sem-memoria':_ev_memoria,'ultimo-chute':_ev_ultimo,'na-beira':_ev_beira,'perdoou':_ev_perdoou}
CORTE=.3
def curvas(S,tot):
    """a trilha se cala logo antes de cada chute; na virada do Patches sem memoria ate a beira, so o piano"""
    a=lambda c,*k:S[c][0]+em(c,*k);f=lambda c:S[c][0];z=lambda c:sum(S[c]);mudo=lambda h,v,w:[(h-.30,v),(h-.10,.02),(h+.05,.02),(h+.35,w)]
    tr=[(0,.40),(HIT-.25,.40),(HIT-.08,.05),(HIT+.02,.62),(3.4,.70),(3.55,.16),(z('chute'),.18),(a('receita','brilho'),.22),(a('receita','bota')-.3,.30),(z('receita')-.12,.04),(f('nome-dele')+.2,.20),(a('nome-dele','oito'),.36),(a('nome-dele','pilotava'),.44),(z('nome-dele'),.24),*mudo(a('robo-medroso','atirava')+.02,.26,.34),(a('robo-medroso','lá'),.18),(z('robo-medroso'),.16)]
    tr+=[(f('duas-setas')+.3,.22),*mudo(a('duas-setas','sem'),.24,.10),(a('duas-setas','ele')-.3,.22),*mudo(a('duas-setas','mortais'),.24,.06),(z('duas-setas'),.08),(f('confiavel')+.5,.10),(a('confiavel','confiável',1),.14),*mudo(a('confiavel','chuta')+.18,.14,.14),(a('confiavel','depois'),.24),(a('confiavel','nada'),.12),(z('confiavel'),.10),(f('carimbo')+.4,.14),(a('carimbo','o'),.20),(a('carimbo','decidiu'),.26),(z('carimbo'),.32),(f('aranha')+.3,.12),(a('aranha','aranha')-.1,.10),(a('aranha','aranha')+.1,.52),(a('aranha','ninguém')-.2,.38),(z('aranha'),.08)]
    tr+=[(f('armadura-roubada')+.4,.20),(a('armadura-roubada','deixou'),.24),(z('armadura-roubada'),.10),(f('bandeira')+.2,.36),(a('bandeira','ataca'),.46),(a('bandeira','implora')-.25,.42),(a('bandeira','implora')-.08,.03),(z('bandeira'),.05),(f('sem-carimbo')+.3,.18),(a('sem-carimbo','foi'),.16),(a('sem-carimbo','não')-.05,.14),(a('sem-carimbo','não')+.05,.0),(f('sombra-de-capuz'),.05),(a('sombra-de-capuz','peças'),.24),(a('sombra-de-capuz','mostra'),.18),*mudo(a('sombra-de-capuz','joga')+.06,.20,.30),(a('sombra-de-capuz','será'),.16),(a('sombra-de-capuz','próprio'),.34),(a('sombra-de-capuz','teoria')-.1,.24),(a('sombra-de-capuz','teoria')+.1,.05),(a('sombra-de-capuz','mas'),.08),(a('sombra-de-capuz','quem'),.40),(a('sombra-de-capuz','armadilhas')+.12,.62),(z('sombra-de-capuz')-.1,.10),(f('sem-memoria')+.6,.0),(z('na-beira')-.1,.0)]
    tr+=[(f('perdoou')+.5,.16),(a('perdoou','ah')-.2,.20),(a('perdoou','ah'),.08),(a('perdoou','tem'),.24),(tot-.04,.40)]
    fo=[(0,0),(a('sem-memoria','em')-.5,0),(a('sem-memoria','em'),.30),(a('sem-memoria','perde')-.2,.30),(a('sem-memoria','perde'),0),(tot,0)]
    return sorted(tr,key=lambda p:p[0]),fo,[(f('sem-memoria')+.3,f('sem-memoria')+14.6,.36),(f('ultimo-chute')+S['ultimo-chute'][1]-.15,z('na-beira')+.4,.44)],.03
