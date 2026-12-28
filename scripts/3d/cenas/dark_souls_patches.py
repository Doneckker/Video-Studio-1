"""Dark Souls: quem te chutou no buraco? (productions/dark-souls-patches)"""
import pecas
from truques import *
from duelo import no_ar,no_chao,riscos,muro,de_brucos,talho,flecha
from gigantes import robo,poeirao,brilhinho,espada_na_mao,cabo,deserto,horizonte
from pistas import vulto,etiqueta
from povo import luzt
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
    p=dict(root=(-14-6*math.sin(t*7)*des,0,8*math.sin(t*5.2)*(.35+.65*des)),spine=(-6*des+4*cr,0,0),head=(12-4*cr,8*math.sin(t*3)*des,0),thighL=(-46-26*math.sin(a)*des,0,14),thighR=(-52+26*math.sin(a)*des,0,-14),shinL=(58,0,0),shinR=(46,0,0),armL=(-20,0,120*des),armR=(-20,0,-120*des),foreL=(-30,0,0),foreR=(-30,0,0),bob=0)
    kw=dict(hand=(('R',tuple(mix((-2.6,7.4+.6*math.sin(a),1.),(.42,5.0,1.15),cr))),('L',tuple(mix((2.6,7.4-.6*math.sin(a),1.),(-.42,5.25,1.0),cr)))),maos={n:('aberta','punho',cr) for n in 'LR'})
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
def s_bota(u,D,t):
    e=em_('bota');a=HIT+.17;b=2.0;c=e('outros')-.10
    if u<a:   # ele ja esta inclinado; a bota entra pela lateral e acerta
        z=sm(u/a);q,F=cena_beira(u,t,1.,u-HIT,mixe(expr('curioso'),expr('feliz'),rampa(u,.2,.8)),0.,(4*math.sin(u*3.2),0,0),1.,[ponta_b(u)] if u<.42 else ())
        if u>HIT: q=J_(q,burst(PB+V(0,4.2,0)-DIR*.4,u-HIT,34,'#ffe2a8',3,13,.20,.5))
        return tela(q,mix(CAMB[0],CAMB[0]+V(.7,-.7,-2.6),z),CAMB[1],CAMB[2],'beira',F,t=t,ext=26,cen=(-1,2,0),shake=.45*max(0,1-abs(u-HIT-.02)/.09))
    if u<b:   # de dentro do buraco: ele vem para cima da camera
        x=(u-a)/(b-a);k=x**1.5;gi=(96+26*x,0,-16+38*x);p=dict(idle(t),spine=(-14,0,0),head=(-34+14*x,0,8*math.sin(t*9)),thighL=(18-30*math.sin(t*19),0,12),thighR=(18+30*math.sin(t*19),0,-12),shinL=(50,0,0),shinR=(34,0,0));pp,o=no_ar(p,mix((-1.4,1.5,-.8),(.15,-15.0,-.9),k),gi,60*(1-x))
        q,_=dk(pp,'surpreso',tuple(o),60*(1-x),t,wind=1.2,fala=False,maos='aberta',hand=(('R',(-2.4,8.0,1.2+.5*math.sin(t*21))),('L',(2.4,8.0,1.2-.5*math.sin(t*21)))))
        bo=bota(V(-3.4,.2,-2.6)*V(1,1,1),50,1.5,ponta=20*max(0,math.sin(u*16)),cano=26);f=pisca(t)
        return tela(J_(ruina_b(),q,bo),(.2,-19.5,3.1),(-.1,0,.0),52,'poco',[(0,-15,3,2.6*f,1.7*f,.6*f,11),(-3,3,2,.9,.8,.9,12)],t=t,ext=20,cen=(0,-6,0),shake=.06)
    if u<c: x=(u-b)/(c-b)*5.0;return queda5(x,t,u,mixe(expr('surpreso'),expr('bravo',pal=.42,palL=.42,palR=.42),rampa(x,1.2,2.4)))
    # o fundo: ele ja conhece o lugar
    w=u-c;q0=max(0,1-w/.10);am=math.exp(-w*7)*math.cos(w*22);z=sm(w/(D-c));og=e('nunca')+.10;vai=rampa(u,og+.15,og+.55);ri=rampa(u,e('cinco')-.18,e('cinco')+.05)*(1-rampa(u,e('você')-.10,e('você')+.2))
    p=dict(sitp(t),bob=-3.55+5*q0-.30*am,spine=(8+8*am,-6*ri+10*vai,0),head=(4+6*am,-34*ri+40*vai,0),thighL=(-86,0,16),thighR=(-86,0,-16),shinL=(72,0,0),shinR=(72,0,0));fc=mixe(mixe(expr('serio',pal=.46),expr('ironico',ox=-.10),ri),expr('feliz',ox=.10),vai)
    q,_=dk(p,fc,(0,.55,0),0,t,fala=False,wind=.1+.8*q0,sem=('sword',),hand=(('R',(.42,5.0,1.15)),('L',(-.42,5.25,1.0))),maos='punho')
    n=int(np.clip((u-e('cinco')+.05)/.085,0,5));ris=riscos(5,1,(3,3),0,'#efe2c8');br=1.6*rampa(u,e('cinco')-.05,e('jogos')) *(1-rampa(u,e('você'),e('você')+.4))
    if n: ris=put(lum(riscos(5,1,(3,3),0,'#ffd08a'),br+.05),(-3.9,10.6,-8.75),20,2.9)
    else: ris=put(ris,(-3.9,10.6,-8.75),20,2.9)
    P=V(3.7,.8,-5.6);eye=mix((.2,6.0,20.0),(.5,5.6,17.6),z);s_,F=isca(P,t,eye,rampa(u,og,og+.12),.95,og)
    po=[poeirao((0,.2,0),w,46,5,.42,1.5,'#a8988c',.42)];return tela(J_(fundo_poco(),q,ris,s_,*po),eye,mix((0,4.6,0),(.35,4.4,0),z),46,'poco',[(-4,12,9,1.35,1.05,.95,16),(3,9,-5,.6,.5,.6,12),*F],t=t,ext=16,cen=(0,4,0),shake=.35*q0)
# ---- 2. a receita da pegadinha, na mesma beira
PER=np.cross(DIR,V(0,1,0))   # de onde se ve a cena de lado, com ele olhando para a direita da tela
def s_receita(u,D,t):
    e=em_('receita');b=e('você')-.12;c=e('do')-.10;d=e('você',1)-.12;br=e('brilho')-.02
    if u<b:   # de cima, como um mapa: ele vai para o buraco, e a bota vai atras na ponta do pe
        k=u/b;d0=9.6-4.4*k;h,am,cn=pulinho(u*2.9,1,.8);q,_=dk(dict(walk(u*7.2,.8),head=(4,0,0)),'feliz',tuple(-DIR*(d0+.6)),YB,t,fala=False);bo=bota(-DIR*(d0+7.6)+V(0,h,0),YB,1.55,amassa=am,cano=cn+10);s_,F=isca(ISCA*V(.4,1.,.4),t,(2,30,14),1.2,1.7)
        return tela(J_(ruina_b(),q,bo,s_),mix((-6.2,29,25),(-4.6,25,22),sm(k)),mix((-6.4,0,4.2),(-5.0,0,3.4),sm(k)),46,'beira',[*luz_beira(t),*F,(ISCA[0],2,ISCA[2],2.2,1.4,.5,8)],t=t,ext=28,cen=(-4,0,0))
    lz=rampa(u,br-.03,br+.12);f=pisca(t,t-u+br);h0_=b+.75
    if u<d:   # do outro lado do buraco: o brilho, a luva, e o brilho ganha
        k=rampa(u,b,b+.85);an=1-rampa(u,b+.6,b+.95);x=u-c;lk=lambda *P:sum(s_*rampa(u,h,h+.22) for h,s_ in P);g=lk((e('sujeito'),1),(e('diz')-.10,-1),(e('pode'),.8),(e('olhar'),-.8));des=lk((e('sujeito')+.05,1),(e('diz')-.05,-1))
        lean=.22*rampa(u,br+.1,br+.5)+.30*rampa(u,e('amigo')+.15,e('amigo')+.60);o=-DIR*(5.3+3.6*(1-k));p=pm(espia(lean,t),dict(walk(u*7.2,.7)),an) if an>.01 else espia(lean,t);p['head']=tuple(V(*p['head'])+V(6-10*g-9*rampa(u,e('olhar'),e('amigo'))+13*rampa(u,e('buraco')-.05,e('buraco')+.2)*(1-rampa(u,c-.3,c)),-46*g,9*rampa(u,e('embaixo')-.1,e('embaixo')+.15)*(1-rampa(u,br,br+.2))))
        fc=mixe(mixe(expr('curioso'),expr('serio',pal=.40,ox=-.10),des),expr('feliz',oy=-.07,olho=1.2,iris=1.25,pal=0,ab=.42,baixo=.12),rampa(u,e('olhar')+.05,e('amigo')+.1) if u>c else 0);q,_=dk(p,fc,tuple(o),YB,t,fala=False,wind=.2)
        z=rampa(u,c-.35,c+.35);eye=mix(DIR*15+PER*2.0+V(0,8.6,0),DIR*9.6+PER*2.0+V(0,8.2,0),z);at=mix(-DIR*3.4+V(0,2.9,0),-DIR*4.6+PER*1.15+V(0,6.5,0),z);P=mix(DIR*.2+PER*.2+V(0,-1.2,0),DIR*.9+PER*.9+V(0,3.6,0),z);s_,F=isca(P,t,eye,lz,mix(1.35,.5,z),t-u+br);L=[ruina_b(),q,s_]
        if h0_<u<h0_+1.9: k_=(u-h0_)/1.9;h_,am_,cn_=pulinho(k_*4.999,1,.9);L.append(bota(-DIR*13.5+PER*mix(9.5,-9.5,k_)+V(0,h_,0),YB+90,1.7,amassa=am_,cano=cn_))   # a bota passa la atras, na ponta do pe
        if x>.1:   # a luva entra pela lateral, chamando
            en=rampa(x,.05,.45)-rampa(u,d-.28,d);ps,kk=vem(u-c);ap=rampa(u,e('pode')-.15,e('pode')+.08);R=mats({},(0,0,0),YB)['root'][0];lado=-1;h0=PB+PER*(9.0-6.15*en-.3*ap)+V(0,6.9-.5*ap,0)+DIR*(1.7+.8*ap);Rm=np.stack([DIR*.0+V(0,1,0)*.0+PER*0+np.cross(PER,DIR),PER*0+DIR,PER],1)
            d_=mix(-PER+V(0,.25,0),-PER*.55+DIR*.55-V(0,.75,0),ap);d_=d_/np.linalg.norm(d_);pl=V(0,1,0)*(1-ap)+(-DIR*.2-V(0,.6,0)+PER*-.2)*ap;L.append(luva_em(h0,d_,pl if ap<.5 else -DIR+V(0,.1,0),t,ps if ap<.5 else 'apontar',2.5))
        return tela(J_(*L),eye,at,mix(46,40,z),'beira',[*luz_beira(t),*F,(*(o+DIR*2.9+V(0,4.2,0)),1.7*f*lz,1.08*f*lz,.36*f*lz,6)],t=t,ext=24,cen=(-2,2,0))
    # de lado, em camera lenta: ele olha, e a bota se aquece com toda a calma
    x=u-d;b0=e('bota')-.10;le=rampa(x,.0,.7);p=espia(.7+.5*le,t*.5);o=PB+DIR*.5*le;hit=b0+.86;lc=5.6;eye=PB-DIR*1.2+PER*26+V(0,6.4,0);at=PB-DIR*.8+V(0,2.6,0);z=sm(x/(D-d))
    q,_=dk(p,expr('feliz',oy=-.10,olho=1.1),tuple(o),YB,t*.45,fala=False,wind=.12);k=min(1,max(0,(u-b0)/(hit-b0)));s_,F=isca(PB+DIR*4.6+V(0,-.35,0),t*.7,eye,1.2,1.6)
    if u<b0:   # alonga para um lado, para o outro, e cisca o chao como um touro
        w=x/(b0-d);al=math.sin(w*6.283*1.0)*(w<.5);ci=max(0,math.sin((w-.5)*6.283*2.0*1.5)) if w>=.5 else 0;bo=bota(PB-DIR*(lc+.7*ci+1.1*rampa(w,.80,1.)),YB,1.6,ponta=22*ci+10*max(0,al),cano=26*al-20*rampa(w,.80,1.)+6*ci,amassa=.10*abs(al)+.16*rampa(w,.85,1.))
    else:   # e vem, voando devagar
        g=mix(-8,82,k**.8);bo=bota(PB-DIR*(lc+1.1-(lc-.6)*k)+V(0,.6+3.4*k**.8+1.0*math.sin(k*math.pi),0),YB,1.6,rot('y',YB)@rot('x',-g),pv=(0,.4,.6),cano=-16*(1-k),amassa=-.10*math.sin(k*math.pi))
    po=[poeirao(tuple(PB-DIR*(lc+1.8)),(u-b0+.05)*.45,26,6,.22,1.,'#8a7470',.55)] if u>b0 else []
    if u<b0 and x/(b0-d)>.5: po=[burst(PB-DIR*(lc+1.6)+V(0,.1,0),((x/(b0-d)-.5)*3)%1*.5,12,'#a08a80',4,5,.22,.5)]
    return tela(J_(ruina_b(),q,bo,s_,*po),mix(eye,eye-PER*1.4,z),at,44,'beira',[*luz_beira(t),*F,(*(PB+DIR*2.4+V(0,3.2,0)),1.9,1.2,.4,6),(*(PB-DIR*9+PER*5+V(0,6,0)),.9,.6,.45,10)],t=t,ext=24,cen=tuple(PB-DIR*3))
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
def robo_bota(pose,o=(0,0,0),yaw=0,s=2.,luz=1.,hand=None):
    """o robo do video do porco, com a bota surrada no pe direito"""
    from gigantes import _robo
    q,I_=robo(pose,o,yaw,s,luz,hand);k=~np.isin(_robo()[3],('shinR','footR'));q=(q[0][k],q[1][k],q[2][k]);R,b=I_['W']['shinR'];Ry=rot('y',yaw);c=R@V(-1.12,-.02,-.30)+b;B=_bota_();return join(q,((((B[0]*.98)@R.T+c)@Ry.T)*s+V(*o),B[1],B[2])),I_
from truques import _bota as _bota_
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
    if u<b:   # a ficha: a bota de frente, com a placa no pescoco
        p0=e('patches');y=max(0,1-rampa(u,.02,.34));h,am,_=pulinho(min(.999,u/.36),1,1.4);pl=u-(p0-.06);sw=12*math.exp(-3.2*max(0,pl))*math.cos(9*max(0,pl)) if pl>0 else 0;dy=7*(1-min(1,max(0,(pl+.22)/.22)))**2;s=1.95;bx=.85
        bo=bota((bx,h if u<.36 else 0,4.4),0,s,amassa=am if u<.36 else .16*math.exp(-9*max(0,pl))*(pl>0),cano=5*math.sin(t*3),lado=3*math.sin(t*2.1),ponta=max(0,14*math.sin(t*9))*(u>.6));pc=put(placa_m('PATCHES',6.0,1.75,'#a06c40','#fff2cf',1.25,1.25),(bx,6.25+dy,6.35),0,.80,rot('z',sw)@rot('x',-3))
        po=dict(idle(t),spine=(16,16,0),head=(4,18,8));q,_=dk(po,mixe(expr('curioso'),expr('ironico'),rampa(u,p0,p0+.4)),(-3.1,0,1.7),30,t,fala=False,sem=('sword',),wind=.1,hand=(('R',no_tronco(po,V(-2.4,6.7,4.0),(-3.1,0,1.7),30)),),maos={'R':'pinca'})
        fl=max(0,1-abs(u-p0-.42)/.09);z=sm(u/b);return tela(J_(parede_ficha(),bo,pc,q),mix((.2,6.2,25.5),(.1,5.9,22.5),z),mix((-.5,3.7,0),(-.5,3.6,0),z),44,'ficha',[(4,10,14,1.3+5*fl,1.05+5*fl,.8+5*fl,18)],t=t,ext=16,cen=(0,4,2),expo=1.22+.9*fl)
    if u<c:   # o calendario corre para tras ate 2008
        x=(u-b)/(e('oito')-.02-b);k=min(1,max(0,x));n=(k**1.25)*(len(ANOS)-1);ba=max(0,u-e('oito')+.02);z=sm((u-b)/(c-b));h,am,cn=pulinho(k*7,1,.9) if k<1 else(0,0,0);bo=bota((2.0-5.0*k,10.32+h*.8,.75),90,.92,amassa=am,cano=-cn,ponta=6)
        return tela(J_(muro(-24,24,40,'#6e5f5a'),cal_volta(n,(0,10.2,.6),1.0),bo),mix((.6,8.0,20.0),(.2,8.0,18.0),z),(0,7.0,0),46,'ficha',[(5,13,14,1.0,.78,.55,18)],t=t,ext=16,cen=(0,6,2),shake=.30*max(0,1-ba/.14)*(ba>0))
    # a bota cresce ate virar o pe de um robo
    x=u-c;g1,g2,g3=e('começo'),e('ele',1)-.02,e('pilotava')-.02;r1=e('robô')-.12;pul=lambda h,d=.16:min(1,max(0,(u-h)/d));est=lambda h:1+.16*math.sin(min(1,max(0,(u-h)/.32))*math.pi)*(1 if u>h else 0)
    s=1.3+1.0*pul(g1)+1.4*pul(g2)+.8*pul(g3);s*=est(g1)*est(g2)*est(g3);up=rampa(u,g3+.10,r1+.12);am=-.10*sum(max(0,1-abs(u-h-.08)/.10) for h in(g1,g2,g3))
    dd=V(-3.6,0,9.5);po=dict(idle(t),spine=(4-14*up,20,0),head=(2-34*up,16,0));q,_=dk(po,mixe(expr('curioso'),expr('surpreso',ox=.10,oy=.06),rampa(u,g2,g2+.2)),tuple(dd),24,t,fala=False,wind=.2+.5*max(0,1-abs(u-r1)/.3),hand=('R',mix((-.9,5.2,1.4),(-.9,8.5,1.5),up)) if up>.4 else None,sem=('sword',))
    S=4.6;o=V(1.6,0,1.5)-V(-1.12,0,-.30)*S
    if up>.0: l=rampa(u,r1-.05,r1+.10);rb,_=robo_bota(dict(idle(t),head=(16*l,-10*l,0)),tuple(o),0,S,.08+1.0*l)
    else: rb=bota((1.6,0,1.5),0,s,amassa=am)
    eye=mix((-.8,5.0,27.0),(-7.5,2.8,37.0),up);at=mix((.2,3.4+.35*s,0),(1.4,18.6,0),up);sh=.26*sum(max(0,1-abs(u-h-.10)/.13) for h in(g1,g2,g3))+.4*max(0,1-abs(u-r1)/.2)*(u>r1-.03)
    return tela(J_(chao_hangar(),q,rb,*[poeirao((1.6,.1,2.5),u-h-.04,44,i,.42+.2*i,1.4,'#a08470',.6) for i,h in enumerate((g1,g2,g3))]),eye,at,mix(44,62,up),'hangar',[(-9,9,20,1.4,1.0,.7,18)],t=t,ext=mix(20,46,up),cen=(1,mix(4,20,up),0),shake=sh)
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
    e=em_('robo-medroso');tr=e('atirava')+.02;b=e('lá')-.12;c=e('se')-.12;d=e('desistia')-.12;SL=[(-7,9,12,.9,.65,.45,18)];po=stance(1.,head=(-4,10,0));gd=(( -.05,4.75,1.55),(-.12,.80,.55))
    if u<b:   # o tiro raspa no chapeu
        x=u-tr;z=sm(u/b);k=min(1,max(0,x/.75));he=0 if x<0 else 1;L=[J_(batalha(),put(predio_g(),PRE,0,.62))]
        fc=mixe(expr('determinado'),expr('surpreso'),rampa(x,0,.06)-0) ;pp=pm(po,dict(stance(1.),head=(10,-6,0),spine=(18,-8,0),bob=-1.3),rampa(x,.0,.10)*(1-.4*rampa(x,.7,1.)));q,W=dk(pp,fc,(-.9,0,2.6),16,t,fala=False,sword=gd,wind=.55,sem=('hat',) if he else ());L.append(q)
        if he:   # o chapeu sobe girando e volta para a cabeca
            from duelo import no_chapeu
            L.append(no_chapeu(W,2.7*4*k*(1-k),(0,0,360*sm(k))))
        if -.01<x<.16: h=W['head'][0]@V(0,2.35,0)+V(0,0,0)+W['head'][1];h=V(-.9,8.6,2.6);d_=V(-.10,.02,1.);p=h-V(*(PRE*V(1,0,1)-V(0,0,0)))*0;k_=(x+.01)/.17;P0=mix(V(9,9.6,-40),V(-6,8.1,30),k_);dd=V(-6,8.1,30)-V(9,9.6,-40);dd/=np.linalg.norm(dd);m=M();spike(m,P0-dd*16,P0,.42,'x',srgb('#ffd98a'),4,.6);L.append(lum(static(m),3.2))
        if -.05<x<.12: L.append(brilhinho(PRE+V(-6.0,14.,4),1-abs(x)/.13,(0,6,20),9,'#ffe0a0'))
        if 0<x<.6: L.append(burst((-.9,9.0,2.8),x,26,'#ffd98a',4,9,.13,.55))
        return tela(J_(*L),mix((2.4,6.4,19.5),(1.6,6.2,16.8),z),mix((.2,4.8,0),(.1,4.9,0),z),44,'areia',SL,t=t,ext=24,cen=(0,4,0),shake=.30*max(0,1-abs(x-.03)/.14))
    if u<d:   # la longe, so o cano e o pe para fora do predio
        x=u-b;z=rampa(u,b+.25,e('longe')+.45);es=rampa(u,e('escondido')-.05,e('escondido')+.55);ba=rampa(u,c+.0,c+.30);pt=rampa(u,e('apertava')-.08,e('apertava')+.10);L=[batalha(),put(predio_g(),PRE)]
        ro=PRE+V(-3.6+2.7*es-6.1*pt,0,-12.+7*pt);tre=.10*math.sin(t*47)*pt
        rb,I_=robo_bota(dict(idle(t),spine=(6,0,10*pt),head=(0,-8+20*math.sin(t*6)*pt,10*pt),thighR=(0,0,-25*(1-pt)),shinR=(0,0,8*(1-pt)),footR=(0,0,17*(1-pt))),tuple(ro+V(tre,0,0)),0,1.75,1.,hand=('R',(-2.7,5.4,2.3)));L.append(rb)
        if not es and x>.0 and (x%.9)<.10: L.append(brilhinho(ro+V(-5.4,9.6,7.5),1.,(0,6,20),6,'#ffe0a0'))
        if u<c: # por cima do ombro, e o olhar vai la
            q,_=dk(dict(idle(t),head=(-6,8,0),spine=(-4,0,0)),None,(-5.2,0,9),172,t,fala=False,wind=.5,hand=('R',(-.85,7.9,1.25)),maos={'R':'reta'},pulso={'R':((1,.1,.2),(0,-1,.3))});L.append(q);eye=mix((-6.0,9.6,24.0),(-1.5,9.6,-34.0),z);at=mix((1.5,6.2,-20),PRE+V(-9,7.0,0),z);fv=mix(44,36,z)
        else: eye=V(1.5,9.6,-33+1.5*rampa(u,c,d));at=PRE+V(-9.5,6.6,0);fv=36
        q2=None
        if u>=c:   # ele da um passo, bem no primeiro plano, e o robo treme
            k=rampa(u,c+.02,c+.42);q2,_=dk(stance(.4+.6*k),None,(-1.4,0,-58-3*k),165,t,fala=False,sword=gd,wind=.4)
        return tela(J_(*L,q2),eye,at,fv,'areia',SL,t=t,ext=mix(30,30,z),cen=tuple(mix((0,4,0),PRE+V(-6,6,6),z if u<c else 1)),shake=.12*max(0,1-abs(u-c-.40)/.12))
    x=u-d;z=sm(x/(D-d));f=x*2.05;ro=PRE+V(-10-11.0*x,0,10+9.0*x-0);yw=-128+0;am=rampa(x,.0,.25);p=pose_corre(f*6.283*.62,head=(-8,18*math.sin(t*5),0));sg=V(ro[0],0,ro[2])
    ro=V(mix(3.5,-15,sm(x/(D-d))),0,mix(-42,-118,(x/(D-d))**.9));yw=180+math.degrees(math.atan2(18.5,76));yw=180+14
    rb,_=robo_bota(p,tuple(ro+V(0,.9*abs(math.sin(f*6.283*.62)),0)),yw,1.75,1.,hand=(('L',(.75,9.3,.7)),('R',(-.85,9.2,.7))));L=[batalha(),put(predio_g(),PRE),rb]
    for i in range(7): h=.10+.42*i;px=V(mix(3.5,-15,sm(h/(D-d))),0,mix(-42,-118,(h/(D-d))**.9));L.append(poeirao(tuple(px),x-h,22,i,.34,1.1,'#d0a878',.75))
    dq=rampa(u,e('embora')-.05,e('embora')+.3);po2=pm(stance(1.),dict(idle(t),spine=(-2,0,0),head=(0,-26*dq,6*dq)),dq);q,_=dk(po2,expr('ironico'),(-2.4,0,4.4),172-70*dq,t,fala=False,wind=.5,**(dict(sword=gd) if dq<.02 else dict(sem=('sword',),hand=(('R',(-1.9-.3*dq,5.0+.6*dq,1.2)),('L',(1.9+.3*dq,5.0+.6*dq,1.2))),maos='aberta',pulso={'R':((-1,.15,.4),(0,1,.1)),'L':((1,.15,.4),(0,1,.1))})));L.append(q)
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
    e=em_('duas-setas');q1=e('sem')-.02;c1=e('mesmo')-.02;c2=e('ele')-.35;q2=e('mortais')-.06;g=e('olho')-.10;fim=e('cair');cx=mix(mix(-5.6,-.4,rampa(u,q1-.5,q1+.5)),mix(-.4,8.4,rampa(u,c2+.2,q2))+2.3*rampa(u,q2+.1,g+.5),rampa(u,c2,c2+.3));L=[castelo_n(),put(seta('TESOURO',poste=11.4),(-8.6,0,-2.6),-6,1.0),put(seta('TESOURO',poste=11.4),(4.9,0,-2.6),-6,1.0),*[chama_(x_,t) for x_ in(-13,-1,12)],tampa(0,u-q1),tampa(1,u-q2)];F=[(cx-4,9,12,.95,.80,.66,18),*[(x_,8.8,-4.2,1.7,.95,.38,9) for x_ in(-13,-1,12) if abs(x_-cx)<10]]
    mo=mochila();hx=V(2.4,0,1.0)
    def don_(po,fc,mv,yw,chap=True,mc=True,torto=0,**k):
        q,W=dk(po,fc,mv,yw,t,fala=False,sem=('sword','hat') if (torto or not chap) else ('sword',),**k);S=[q]
        if chap and torto: S.append(no_chapeu(W,0,(0,0,torto)))
        if mc: R_,b_=W['spine'];S.append(put(mo,R_@V(0,3.9,-1.75)+b_,R=R_@rot('y',180)))
        return J_(*S)
    if u<q1:   # segue a seta, contente
        k=u/q1;x=mix(-12.2,-1.8,k);L.append(don_(dict(walk(u*8.2,.9),head=(-2,-18*rampa(u,.5,.9)*(1-rampa(u,1.4,1.8)),0)),'feliz',(x,0,.4),90,wind=.3))
    elif u<q1+1.0:   # cai, e a mochila fica
        y=u-q1;L.append(don_(dict(idle(t),armL=(-20,0,140),armR=(-20,0,-140),thighL=(-30,0,16),thighR=(-10,0,-16),shinL=(40,0,0),shinR=(50,0,0),head=(-16,-60,0)),'surpreso',(-1.6,-16*y*y,.4),76,mc=False,wind=1.4,maos='aberta'))
    if q1<=u:   # a mochila voa e cai na borda; a luva revira tudo
        y=min(1,(u-q1)/.62);dn=rampa(u,c2+.12,c2+.40);sac=.12*math.sin(t*31)*rampa(u,c1-.1,c1)*(1-rampa(u,c2-.15,c2-.05))
        if u<c2+.12: L.append(put(mo,mix(V(-2.6,6.2,.4),hx,y)+V(sac,3.4*4*y*(1-y)*.6,0),0,1.25,rot('z',-300*(1-y))@rot('z',sac*60)))
        x=u-(q1+.55)
        if 0<x and u<c2+.35:
            en=rampa(x,0,.28)*(1-rampa(u,c2-.08,c2+.12));rv=(u-c1)*9;p=mix(V(9,9,2.0),hx+V(-.1+.5*math.sin(rv),4.3+.6*abs(math.cos(rv)),.1),en);L.append(luva_em(p,(-.45,-1,0),(-.6,.3,.3),t,('garra','segurar',.5+.5*math.sin(rv*2)),2.1))
        for i in range(5):
            y=u-(c1-.10+.24*i);dur=1.25
            if 0<y<dur: d_=(-1 if i%2 else 1)*(1.6+.5*i);L.append(put(tranqueira(i),hx+V(d_*y*1.5,3.8+8.5*y-11*y*y,.8+1.0*y),0,1.0,eul(200*y+i*40,260*y,170*y)))
    if c2-.10<=u<q2:   # sai do buraco de um pulo, e la vai ele de novo
        x=u-c2;k=min(1,max(0,(x+.10)/.42));an=max(0,(u-c2-.5)/(q2-c2-.5));px=mix(-1.4,2.9,k) if k<1 else mix(2.9,9.6,an);py=mix(-6.0,0,k)+5.0*math.sin(k*math.pi) if k<1 else 0;vt=rampa(u,e('leva'),e('leva')+.2)*(1-rampa(u,e('duas'),e('duas')+.2))
        L.append(don_(dict(walk((u-c2)*8.0,.9 if k>=1 else .3),head=(0,-34*vt,0)),mixe(expr('serio',pal=.45),expr('feliz'),rampa(u,e('leva')+.1,e('leva')+.35)),(px,py,.4),90,torto=14,mc=u>c2+.30,wind=.4))
    if q2<=u<q2+1.0: y=u-q2;L.append(don_(dict(idle(t),armL=(-20,0,150),armR=(-20,0,-150),thighL=(-30,0,16),thighR=(-10,0,-16),shinL=(40,0,0),shinR=(50,0,0),head=(-10,-70,0)),expr('serio',pal=.52),(9.9,-16*y*y,.4),84,chap=False,mc=True,wind=1.4,maos='aberta'))
    if u>=q2:   # o chapeu fica no ar, e a luva espera
        y=u-q2;pg=fim-.02;hp=V(10.0+.9*math.sin(y*3.2)*min(1,y),8.4+1.5*math.sin(min(1,y/.5)*math.pi)-.55*max(0,y-.3)*1.35,.4);en=rampa(u,g-.05,g+.6);des=mix(V(19,9.5,2),V(13.2,5.4,1.6),en)
        if u<pg: pz=des;ps=('aberta','garra',.5+.5*math.sin(t*7));L.append(put(chapeu(),hp,0,1.14,eul(10*math.sin(y*4),y*60,14*math.sin(y*3.2))))
        else: k=min(1,(u-pg)/.10);pz=mix(des,hp+V(1.35,.1,.2),k)+V(5.5,2.0,0)*rampa(u,pg+.45,D+.1);hh=pz-V(1.35,.1,.2) if k>=1 else hp;ps='pinca';L.append(put(chapeu(),hh,0,1.14,eul(0,0,10)))
        L.append(luva_em(pz,(-1,.05,0),(0,.95,.35) if u<pg else(0,-1,.2),t,ps,2.3,'palma' if u<pg else 'pinca'))
    ey=V(cx,7.6,24);return tela(J_(*L),ey,(cx,3.3,0),43,'castelo',F,t=t,ext=26,cen=(cx,2,0),shake=.22*(max(0,1-abs(u-q1-.05)/.12)+max(0,1-abs(u-q2-.05)/.12)))
# ---- 6. o Confiavel
G.update(treva=dict(sun=(.2,.9,.3),sunc=(.012,.014,.022,.2),amb=((.004,.004,.006),(.008,.008,.013)),fog=((.004,.004,.007),.02,(.004,.004,.007),.9),expo=1.5,bloom=.7),
 feirinha=dict(sun=(-.45,.65,.6),sunc=(.70,.60,.52,.6),amb=((.075,.065,.08),(.16,.145,.19)),fog=((.10,.08,.105),.010,(.055,.045,.08),.9),expo=1.28,bloom=.55))
@unico
def chao_treva(): return J_(chao_furado(4.0,'#5f5a60','#7a7072',seed=8))
@unico
def loja_p():
    """a lojinha dele: balcao em y=3.9, toldo e um pano escuro no fundo, de onde so sai a luva"""
    m=M();r=don.rng;md=srgb('#7a5236')
    for x in(-4.2,4.2):
        for z,h in((-3.2,11.4),(1.6,10.0)): box(m,(x,h/2,z),(.42,h,.42),'x',md)
    for i in range(9): box(m,(-3.9+.975*i,1.85,1.4),(.93,3.7,.25),'x',md*r.uniform(.8,1.1))
    box(m,(0,3.80,.7),(9.4,.34,2.6),'x',md*1.45)
    for i in range(10): x0,x1=-4.9+i*.98,-4.9+(i+1)*.98;c=srgb('#8c3a2a') if i%2 else srgb('#c9b487');f=lambda x,z,y:V(x,y,z);m.quad(f(x0,-3.6,11.8),f(x1,-3.6,11.8),f(x1,2.9,10.0),f(x0,2.9,10.0),c,'x');m.quad(f(x1,-3.6,11.7),f(x0,-3.6,11.7),f(x0,2.9,9.9),f(x1,2.9,9.9),c*.4,'x');m.tri(f(x0,2.9,10.0),f(x1,2.9,10.0),f((x0+x1)/2,2.95,9.1),c*.9,'x')
    for i in range(12): x0,x1=-4.2+.7*i,-4.2+.7*(i+1);z0,z1=(-1.2 if i%2 else -.9),(-.9 if i%2 else -1.2);m.quad(V(x0,0,z0),V(x1,0,z1),V(x1,11,z1),V(x0,11,z0),srgb('#2c2430')*(1.2 if i%2 else .8),'x')
    for x,z,s in((-6.0,1.2,1.0),(6.2,.6,1.2)): lathe(m,[(0,.9*s),(1.1*s,1.15*s),(2.2*s,.9*s)],'x',md*.9,(x,0,z),seg=10)
    return static(m)
def s_confiavel(u,D,t):
    e=em_('confiavel');p1=e('patches')-.05;cf=e('confiável')-.02;c2=e('confiável',1)-.06;ch=e('chuta')+.18;b=e('depois')-.42
    if u<b:   # escuro total: so a lanterna
        an=1-rampa(u,1.25,1.6);xd=mix(-5.4,0,rampa(u,-.4,1.6));ca=u-ch;bv=rampa(u,c2,c2+.18)*(1-rampa(u,e('ele')-.05,e('ele')+.25));sm_=rampa(u,p1,p1+.2)*(1-rampa(u,c2,c2+.15));gi=rampa(u,ch-.42,ch-.12)
        po=pm(dict(idle(t),head=(-2,-52*sm_*0+58*sm_-0*bv-50*gi,4*sm_),spine=(2+6*bv,16*sm_-14*gi,0)),walk(u*6.6,.8),an);yw=mix(26,0,bv);o=V(xd,0,0);lz=1.;L=[put(chao_treva(),(7.2,0,-1.2))]
        if ca<0: q,W=dk(po,mixe(mixe(None or expr('serio'),expr('curioso'),sm_),expr('bravo'),bv) if not gi else mixe(expr('bravo'),expr('medo',pal=0),gi),tuple(o),yw,t,fala=False,sem=('sword',),wind=.15,hand=('R',mix((-1.5,6.9,2.0),(-1.0,6.6,2.4),bv)),maos={'R':'punho'});h,_=palma(W,'R',.1);la=h+V(0,-.1,0);L+=[q]
        else:
            k=min(1,ca/.55);pp,oo=no_ar(dict(idle(t),armL=(-30,0,120),armR=(-30,0,-120),thighL=(-60,0,10),shinL=(50,0,0)),V(xd+8.6*k,5.4+2.6*math.sin(k*2.4)-9.5*k**2.2,-.4*k),(0,0,-110*k),40)
            if ca<.75: L.append(dk(pp,'surpreso',tuple(oo),40,t,fala=False,sem=('sword',),wind=1.2,maos='aberta')[0])
            ql=min(1,max(0,ca-.06)/.85);la=V(-1.2+8.4*ql,6.8+3.2*math.sin(ql*2.2)-10.5*ql**2.4-26*max(0,ca-.91),1.6-2.6*ql);lz=1. if ca<.91 else max(0,1-(ca-.91)/.5)
        L.append(put(povo_lampiao(),la,0,1.3,rot('z',10*math.sin(t*4)+(500*max(0,ca) if ca>0 else 0))))
        # a bota: entra na luz, faz uma reverencia, sai; e volta por tras para o chute
        be=rampa(u,p1-.45,p1);bs=rampa(u,c2+.10,c2+.55)
        if u<ch-.5 and be>0 and bs<1: n=(be if bs==0 else 1-bs);h_,am,cn=pulinho(n*2.999,1,.8);rv=rampa(u,cf-.05,cf+.22)*(1-rampa(u,c2-.15,c2+.05));L.append(bota((3.0+5.2*(1-n),h_ if n<1 else 0,2.2),-64 if not bs else 60,1.35,amassa=am if n<1 else 0,cano=62*rv+(cn if n<1 else 0),ponta=0))
        if u>ch-.36: L.append(chutador(u-ch,(xd-.7,0,0),90,1.6,3.9))
        fl=lz*(1+.10*math.sin(t*13)+.05*math.sin(t*29));eye=mix((1.0,6.4,19.0),(1.2,6.2,16.2),rampa(u,c2-.05,c2+.2)-rampa(u,ch-.4,ch)*.7);F=[(*(la+V(0,-1.0,.9)),2.3*fl,1.42*fl,.58*fl,6.8)] if lz>.02 else []
        return tela(J_(*L),eye,mix((.9,4.4,0),(.6,5.2,0),bv),44,'treva',F,t=t,ext=18,cen=(1,4,0),shake=.35*max(0,1-abs(ca-.02)/.10),v=.5)
    # a lojinha, como se nada tivesse acontecido
    x=u-b;v=e('vende')-.05;s1=e('lojinha')-.05;k=rampa(x,.05,.95);an=1-rampa(x,.8,1.05);o=mix(V(-9.6,0,4.6),V(-3.5,0,4.2),k);z=rampa(u,v-.3,v+.5);na=e('nada');ol=rampa(u,na+.1,na+.35)
    po=pm(dict(idle(t),spine=(4,8,0),head=(2,-8-62*ol,-4*ol)),walk(u*6.4,.7),an);q,W=dk(po,mixe(expr('bravo',pal=.40),expr('serio',pal=.55,ox=.0),ol),tuple(o),mix(90,58,1-an),t,fala=False,sem=('sword',),wind=.12);r=np.random.default_rng(5);sj=r.random(len(q[2]))<.30;C=q[1].copy();C[sj]=C[sj]*.28+srgb('#4a3a2c')*.45;q=(q[0],C*.86,q[2])
    pc=u-s1;sw=10*math.exp(-3*max(0,pc))*math.cos(9*max(0,pc)) if pc>0 else 0;dy=6*(1-min(1,max(0,(pc+.2)/.2)))**2
    of=rampa(u,v,v+.45);bx=mix(2.6,.55,of);ino=max(0,math.sin((u-na)*7.5))*(u>na);bo=bota((bx,3.98,.75),-28,1.02,ponta=24*ino,cano=-6*(1-of)+5*math.sin(t*2)*(u>na));eti=put(etiqueta('500',1.7,.62,'#f0e2bd'),(bx-.85,6.75,1.75),0,.66,rot('z',8*math.sin(t*2.6)))
    en=rampa(u,e('abre')-.1,e('abre')+.35);mp=mix(V(5.2,7.4,-1.6),V(bx+1.75,5.3,.7),en)+V(0,.12*math.sin(t*3),0);lu=luva_em(mp,mix((-.9,-.35,.3),(-1,-.02,.25),of),(.05,1,.35),t,'aberta',2.05,comp=4.2)
    eye=mix((-.6,8.0,26.0),(-.3,7.8,22.6),z);at=mix((-.7,6.3,0),(-.6,6.5,0),z)
    return tela(J_(_chao_feira(),loja_p(),put(placa_m('CONFIÁVEL',6.6,1.7,'#a06c40','#fff2cf',1.2,.9),(0.3,14.2+dy,3.0),0,1.0,rot('z',sw)),q,bo,eti,lu),eye,at,44,'feirinha',[(-3,9,10,1.5,1.05,.62,14),(2.5,8.8,3.2,1.2,.75,.34,8)],t=t,ext=20,cen=(0,4,2))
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
    if u<a:   # ele de bracos cruzados, e a bota passando atras sem ser vista
        x=u/a;k=pulinho(u*3.6,1,1.0);ida=u/(a*.52);bx=mix(-8.5,8.5,ida) if ida<1 else mix(8.5,-8.5,(ida-1)/.92);bo=bota((bx,k[0],3.6),90 if ida<1 else -90,1.45,amassa=k[1],cano=k[2]*.6);ol=.9*math.sin(min(1,ida)*math.pi) if ida<1 else -.9*math.sin(min(1,(ida-1)/.9)*math.pi)
        at_=rampa(u,.45,.70)*(1-rampa(u,.80,1.02));at2=rampa(u,1.18,1.42);po=dict(idle(t),head=(0,-58*at_+58*at2,0),spine=(0,-14*at_+14*at2,0));q,_=dk(po,expr('serio',pal=.36),(0,0,8.4),0,t,fala=False,sem=('sword',),hand=(('R',(.42,5.0,1.15)),('L',(-.42,5.25,1.0))),maos='punho',wind=.1)
        return tela(J_(*L,halo(0,8,9.5,.55),bo,q),mix((.6,7.2,26),(.2,7.0,23.5),sm(x)),(0,4.9,4),42,'sala_d',[(-5,11,17,1.35,.98,.62,17)],t=t,ext=18,cen=(0,4,5))
    if u<b:   # a sombra sentada tira a bota da gaveta e poe na mesa
        lg=rampa(u,a+.02,a+.14)*(1-.25*(a+.20<u<a+.28));z=sm((u-a)/(b-a));L+=[halo(.4,8.2,9.8,lg)];ox=V(-5.0,0,0);S=1.18;L.append(som_(put(moveis_som(),ox,0,S)));pe=rampa(u,g,g+.45)*(1-rampa(u,vo-.05,vo+.45));tr=rampa(u,vo-.10,vo+.35);car=rampa(u,e('favoritos')-.25,e('favoritos')+.05)
        esc=(1-rampa(u,g-.2,g+.1));mesa_=V(3.0+.22*math.sin(t*13)*esc,4.75,.2);gav=V(4.3,3.2,.2);boy=mix(V(7.2,1.6,0),V(6.2,4.31*S/S,0),1);PB_=ox+V(5.4,4.31,0)*S;bk=1-(1-tr)**2;pb=mix(ox+V(9.4,2.6,0)*S,PB_,bk)+V(0,1.6*math.sin(bk*math.pi),0)
        tg=(pb+V(0,3.35*.85,0)-ox)/S;hm=mix(mesa_,mix(V(8.6,3.4,.2),tg,rampa(u,vo-.12,vo)),pe if u<vo-.12 else 1-rampa(u,vo+.45,vo+.7)*(1-car));hm=mix(hm,tg+V(-.1,.25+.18*math.sin(t*11),0),car)
        po=dict(sitp(t),bob=-1.55,spine=(10+26*pe,0,0),head=(8-6*car,0,0),thighL=(-84,0,4),thighR=(-84,0,-4),shinL=(82,0,0),shinR=(82,0,0));Rb,bb_=mats(po,(0,0,0),90)['spine'];al=.93;hR=tuple(Rb.T@(V(*hm)/al-bb_))
        q,P,I_=sombra_boneco(po,ox+V(.2,0,0),90,S,t,.06,hand=(('R',hR),),maos={'R':'pinca','L':'solta'});L.append(q)
        if tr>.0: no=.0;pu=pulinho((u-e('personagens'))*2.6,1,.5) if e('personagens')<u<e('personagens')+1.15 else (0,0,0);L.append(som_(bota(pb+V(0,pu[0],0),78,.85*S,cano=-26*car*0+pu[2]+18*car,lado=0,amassa=pu[1],ponta=0),.07))
        if esc>.3: c=ox+V(*mesa_)*S;m=M();box(m,c+V(.35,.75,0),(.14,1.9,.1),'x',srgb(PRETO),rot('z',-24));L.append(som_(static(m),.07))
        return tela(J_(*L),mix((.2,7.6,36),(.3,7.8,32),z),mix((.2,5.9,0),(.2,6.3,0),z),42,'sala_d',[(.4,9.5,7,1.3*lg,.98*lg,.62*lg,13),(-7,9,18,.5,.35,.22,12)],t=t,ext=20,cen=(0,5,4))
    # de perto: a lista, e cada linha ganha o carimbo
    T_=[e('tudo')+.02,e('fizer')+.04,e('frente')+.04,e('patches')+.02];w=u-b;m=M();box(m,(0,0,-.1),(12.4,15.8,.1),'x',srgb('#e9d9b4'));[box(m,(0,5.3-3.3*i-1.55,-.03),(11,.05,.02),'x',srgb('#c4a878')) for i in range(4)];L=[static(m),slab((0,0,-.4),(60,60,.2),'#5a3a28')]
    sh=0;hp=None;pen=False
    for i in range(4):
        y=5.0-3.3*i;t0=(b+.02 if i==0 else T_[i-1]+.10);t1=T_[i]-.16;k=min(1,max(0,(u-t0)/(t1-t0)));q=_tit(i);wd=min(6.9,q[0][...,0].max());f=wd/q[0][...,0].max();q=put(q,(-5.5,y-.45,0),0,f);c=q[0][...,0].mean(1)<-5.5+wd*k;L.append((q[0][c],q[1][c],q[2][c]));P=V(-5.5+wd*k,y+.25*math.sin(u*40),.3)
        if 0<k<1: hp,pen=P,True
        x=u-T_[i];cs=V(3.95,y+.05,.02)
        if x>-.16 and x<.34: cp=cs+V(0,0,0)+V(1.2,3.4,0)*max(0,-x/.16 if x<0 else (x-.08)/.2 if x>.08 else 0);hp,pen=cp,False
        if x>=0: s_=.92*(1+.5*max(0,1-x/.10));L.append(put(selo_bota('#b3261c'),cs+V(0,0,.01*i),0,s_*(1.25 if i==3 else 1),rot('z',(-9,7,-5,10)[i])));sh+=.22*max(0,1-x/.12)
        if 0<=x<.55: L.append(brilhinho(cs+V(1.0,1.0,1.2),math.sin(x/.55*math.pi),(0,0,20),1.5,'#ffc24a',20+60*x))
    if hp is not None:   # a mao dele: so a sombra, em cima do papel
        from objetos import mao_terno
        h=mao_terno(hp+V(.25,.35,0),t,'pinca' if pen else 'punho',2.7,rot('z',-142),comp=11.);L.append(som_(h,.12,'#3a241c'));m=M();lathe(m,[(-.4,.02),(0,.12),(2.8,.14)],'x',srgb('#3a241c'),hp,rot('z',-28),seg=6) if pen else lathe(m,[(-.1,1.15),(.5,1.15),(.8,.4),(2.2,.55)],'x',srgb('#3a241c'),hp,rot('z',-20),seg=12);L.append(som_(static(m),.13,'#3a241c'))
    z=sm(w/(D-b));fi=rampa(u,T_[3]+.1,D);return tela(J_(*L),mix((.1,-.8,27.5),(-.1,-1.2,25.6),z),mix((-.1,-1.3,0),(-.1,-1.8,0),z),47,'sala_d',[(-4,6,9,1.15,.86,.56,16)],t=t,ext=14,cen=(0,0,0),shake=sh)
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
def pata(q0,jo,pe,yaw,s=1.3,gr=.62,ponta=0,cor='#2b2530'):
    """uma pata de aranha: do corpo ao joelho, do joelho ao pe, e o pe calcado na bota"""
    m=M();c=srgb(cor);q0,jo,pe=V(*q0),V(*jo),V(*pe);B=pe+rot('y',yaw)@V(0,2.7*s,0);r=np.random.default_rng(int(abs(q0[0]*31+jo[0]*17+7)))
    for a,b,r0,r1 in((q0,jo,gr*1.05,gr*1.35),(jo,B,gr*1.35,gr*.72)):
        d=b-a;n=np.linalg.norm(d);Rm=align(V(0,1,0),d/n);lathe(m,[(0,r0),(n*.5,(r0+r1)*.62),(n,r1)],'x',c,a,Rm,seg=7)
        for i in range(9): f=r.uniform(.1,.95);g=r.uniform(0,6.28);p=a+d*f+Rm@V(math.sin(g),0,math.cos(g))*gr*.9;spike(m,p,p+Rm@V(math.sin(g)*.8,.5,math.cos(g)*.8)*gr*1.3,.13,'x',c*1.5,3,.4)
    lathe(m,[(-gr*1.2,.2),(0,gr*1.55),(gr*1.2,.2)],'x',c*1.25,jo,seg=8);return J_(static(m),bota(pe,yaw,s,ponta=ponta))
def cabeca_som(o,s=1.,t=0):
    """so o contorno de uma cabeca careca, contra a luz da janela"""
    m=M();c=srgb('#0b080c');lathe(m,[(-1.5,1.7),(-.9,.75),(-.5,.85),(.1,1.1),(.8,1.12),(1.35,.85),(1.65,.2)],'x',c,seg=14,sz=.6);[box(m,(q*1.12,.3,0),(.3,.55,.3),'x',c) for q in(-1,1)];q=static(m);return put((q[0],q[1],np.full(len(q[2]),.001)),o,0,s,rot('z',7*math.sin(t*2.2)))
def s_aranha(u,D,t):
    e=em_('aranha-de-bota');ab=e('virou')-.05;ar=e('aranha')-.06;c=e('ninguém')-.16;W_,Z_=fachada_y();vem_=rampa(u,ar,ar+.55);ju=(12.6,2.2,10.5);F=[(JAN[0],JAN[1],2.4,1.9,1.15,.5,8),(-6.4,8.2,4.4,1.4,.82,.36,8),(8.6,8.2,4.4,1.4,.82,.36,8),(-3,8,18,.55,.62,.95,14)]
    ac=math.sin(t*8.2);lig=lum(Z_,1.5);fun=slab((JAN[0],JAN[1],-4.6),(6.2,8.4,.1),'#ffb25a',.95)
    if u<c:
        z=rampa(u,ab-.35,ar+.4);ac_d=rampa(u,1.0,1.3);L=[W_,lig,fun];o=(-3.1,0,13.2)
        L.append(folhas_j(.62*rampa(u,.05,.25)*(1-rampa(u,ab-.18,ab-.05))+1.0*rampa(u,ab,ab+.12)+.0,t));sa=rampa(u,.12,.40);L.append(luva_em(JAN+V(.4+.0*vem_,-.8-3.*(1-sa)+1.6*vem_*0,.9),(.42*ac,1,.1),(0,.1,1),t,'aberta',2.1,comp=3.4 if u<ab else 4))
        if u>ab-.1: L.append(cabeca_som(JAN+V(-.7,.9-4*(1-rampa(u,ab,ab+.35)),-1.2),1.55,t))
        if vem_>0:   # as patas saem de dentro e se firmam na parede e no chao
            for i in range(8):
                s_=-1 if i%2 else 1;j=i//2;x=u-ar-.07*i;k=1-(1-min(1,max(0,x/.34)))**3
                if x<=0: continue
                q0=JAN+V(s_*(.7+.2*j),-1.6+1.0*j,-.8);jo=JAN+V(s_*(3.4+1.0*j),2.0+2.2*j-1.2*(j==0)*3,5.4-1.0*j);pe=V(JAN[0]+s_*(3.0+2.3*j)-1.2*(s_<0)*(j<1)*0,0 if j<2 else (3.2 if j==2 else 13.5+1.0),(7.6-1.6*j) if j<2 else 1.2)
                if j>=2: pe=V(JAN[0]+s_*(6.0+.5*(j-2)),(4.6 if j==2 else 13.6),1.0)
                q1=q0+V(0,.5,1.0);tr=.12*math.sin(t*9+i*1.7)*k;P_=mix(q1,pe,k)+V(0,2.4*math.sin(k*math.pi)+tr*(j<2)*0,0);J2=mix(q1+V(0,.4,.3),jo,k)+V(0,tr,0);L.append(pata(q0,J2,P_,s_*40 if j<2 else s_*62,1.25*max(.25,k),.42+.10*k,ponta=max(0,18*math.sin(t*6+i*2))*(x>.6)))
        wv=.35*math.sin(t*8.2)*(1-rampa(u,ab,ab+.25));fr=rampa(u,ab,ab+.2);po=dict(idle(t),head=(-16,-6,0),spine=(-4-6*vem_,0,0));sb=rampa(u,.55,.85);q,_=dk(po,None,o,168,t,fala=False,wind=.2,hand=('R',mix((-1.6,4.4,.6),(-2.2+wv,8.5,.6),sb)),maos={'R':'aberta'},pulso={'R':((.35*math.sin(t*8.2)*(1-fr),1,0),(0,0,1),sb)});L.append(q)
        return tela(J_(*L),mix((-.8,6.8,28.0),(.4,6.2,30.5),z),mix((.1,7.5,0),(.8,8.0,0),z),mix(42,50,z),'yharnam',F,t=t,ext=26,cen=(0,6,5),shake=.32*max(0,1-abs(u-ab-.05)/.12)+.10*(ar<u<ar+.7))
    # o rosto dele, com a mao ainda no ar; as botas da aranha em primeiro plano
    w=u-c;ba=rampa(w,.55,D-c-.55);z=sm(w/(D-c));o=(0,0,0);q,_=dk(dict(idle(t),spine=(-5,0,0),head=(-10+4*ba,0,0)),expr('medo',oy=.10,olho=1.2,iris=.62,ab=.10,sorr=-.3) if w<1.5 else expr('medo',oy=.02,olho=1.16,iris=.66,sorr=-.4,ab=.05),o,0,t,fala=False,wind=.15,hand=('R',mix((-2.0,8.5,.7),(-1.55,4.2,.9),ba)),maos={'R':'aberta'},pulso={'R':((0,1-1.2*ba,.1+.5*ba),(0,0,1))})
    bp=lambda h:max(0,1-abs(w-h)/.10);L=[q,put(W_,(0,0,-22)),put(lig,(0,0,-22))]
    for i,(x,zz,yw,h,jx) in enumerate(((-3.6,7.2,196,.10,-5.4),(3.7,6.4,160,.22,5.6),(-4.9,2.0,120,.34,-8.),(5.0,1.2,240,.46,8.))): k=rampa(w,h-.24,h);L.append(pata(V(.5*x,21,17),V(jx,14+5*(1-k),9 if i<2 else 5),V(x,7*(1-k),zz),yw,1.5,.62,ponta=max(0,20*math.sin((w-1.2)*8+i*1.5))*(w>1.3)*(i==1)))
    return tela(J_(*L),mix((0,5.8,22.5),(0,6.2,20.0),z),mix((0,4.8,0),(0,5.2,0),z),44,'yharnam',[(-5,10,11,1.0,.95,1.15,14),(6,6,9,1.2,.72,.36,10)],t=t,ext=20,cen=(0,5,4),shake=.16*sum(bp(h) for h in(.10,.22,.34,.46)))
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
def s_armadura(u,D,t):
    e=em_('armadura-roubada');a=e('roubou')-.10;b=e('cavaleiro')-.10;c=e('deixou')-.12;d=e('fundo')-.12;PO=V(-4.9,0,.2);sp=.80;L=[patio_c(),put(poco_pedra(),PO,14,sp)];F=[(-7,10,14,.95,.78,.58,18),(8,8,12,.45,.42,.45,16)]
    ax=mix(-8.8,4.3,min(1,u/b));ph=u*9.4;sn=dict(ph=ph,maos=((-1.7,6.3+.3*math.sin(ph),3.3),(1.7,6.3-.3*math.sin(ph),3.3)),pose='garra');dp=V(.4,0,-2.6)
    if u<b: q=armadura((ax,0,3.4),90-24*rampa(u,b-.3,b),t,elmo=(0,0,0),**sn);L.append(q);yw=mix(-50,40,min(1,u/b))
    if u<a or (a<=u<b):
        L.append(dk(dict(idle(t),head=(2,yw,0),spine=(0,.25*yw,0)),expr('curioso'),tuple(dp),0,t,fala=False,sem=('sword',),wind=.2)[0]);L.append(put(balde(),PO+V(0,7.6*sp,0),0,sp))
        if u<a: z=u/a;return tela(J_(*L),mix((-1.4,6.4,29),(-.8,6.2,27),z),mix((-1.2,5.2,0),(-.4,5.2,0),z),42,'patio_c',F,t=t,ext=24,cen=(0,3,0))
        x=(u-a)/(b-a);k=sm(max(0,(x-.30)/.62));return tela(J_(*L),(ax+2.6,mix(1.6,8.4,k),14.6),(ax+.3,mix(1.6,7.4,k),3.4),44,'patio_c',F,t=t,ext=20,cen=(ax,3,0),shake=.05*(1-k)*abs(math.cos(ph)))
    L.append(put(balde(),PO+V(.25*math.sin(t*3)*(u<e('pelado')),7.6*sp-(16*max(0,u-e('pelado')-.24)**1.4 if u<d else 9),0),0,sp))
    if u<c:   # faz pose de cavaleiro para ele, que acredita
        w=u-b;g=rampa(u,e('gente')-.2,e('gente')+.1);hh=V(1.0,5.2,3.5);q=armadura((4.3,0,1.6),mix(66,-38,rampa(w,.0,.35)),t,maos=(tuple(mix((-3.5,3.4,.9),(.5,5.2,3.6),g)),(3.5,3.4,.9)),pose='solta',elmo=(16*math.sin(min(1,max(0,(u-e('gente'))/.55))*math.pi),0,0),tronco=(20*math.sin(min(1,max(0,(u-e('gente'))/.55))*math.pi),0,0));L.append(q)
        L.append(dk(dict(idle(t),head=(8*g*math.sin(w*9)*(w<1.2),36,0),spine=(0,14,0)),mixe(expr('curioso'),expr('feliz'),rampa(w,.2,.6)),(.0,0,-1.6),16,t,fala=False,sem=('sword',),wind=.2,hand=('R',(-2.1,8.3+.0*g,.7)) if w>.45 else None,maos={'R':'aberta'},pulso={'R':((.35*math.sin(t*9),1,0),(0,0,1))} if w>.45 else None)[0])
        z=sm(w/(c-b));return tela(J_(*L),mix((1.0,6.6,27.5),(.6,6.5,25.5),z),mix((1.0,5.3,0),(.8,5.4,0),z),44,'patio_c',F,t=t,ext=24,cen=(0,3,0))
    x=u-e('coitado')+.20;pe=e('pelado');sb=1-(1-min(1,max(0,x/.28)))**3;h0=PO+V(-.7,-1.5+6.6*sb,.3)
    if u<d:   # la no poco: a mao pede ajuda, e puxa o balde para se cobrir
        ag=rampa(u,pe-.02,pe+.20);px=max(0,u-pe-.24);ac=.45*math.sin(t*15)*(1-ag);p=mix(h0+V(.5*math.sin(t*15)*.6,0,0),PO+V(-.35,5.5*sp,.8),ag)-V(0,16*px**1.4,0)
        if x>0: L.append(braco_nu(p,(ac,1,0),(0,.0,1),t,('aberta','segurar',ag),1.5,5.))
        if px>.42: k_=px-.42;L.append(poeirao(tuple(PO+V(0,2.4,0)),k_,18,3,.25,.8,'#c8bfb0',.5))
        z=rampa(u,c,c+.5)
        if u<c+.55: L+=[armadura((4.3,0,1.6),mix(-38,40,z),t),dk(dict(idle(t),head=(0,-46*z,0)),expr('curioso'),(.0,0,-1.6),16-20*z,t,fala=False,sem=('sword',),wind=.2)[0]]
        return tela(J_(*L),mix((.6,6.5,25.5),(-2.2,6.8,16.2),z),mix((.8,5.4,0),(-4.5,4.5,.4),z),mix(44,42,z),'patio_c',F,t=t,ext=20,cen=(-3,3,0),shake=.16*max(0,1-abs(px-.05)/.1)*(px>0))
    w=u-d;ol=rampa(u,d+.12,d+.36)*(1-rampa(u,e('poço')-.28,e('poço')-.02))*1+0;po=rampa(u,e('poço')-.28,e('poço')-.02)*(1-rampa(u,e('poço')+.42,e('poço')+.66));fi=rampa(u,e('poço')+.42,e('poço')+.66);cb=42*ol-46*po+40*fi
    L.append(dk(dict(idle(t),head=(2+10*po,cb,0),spine=(0,.2*cb,0)),mixe(mixe(expr('curioso'),expr('surpreso'),po),expr('serio',pal=.5),fi),(-1.1,0,-1.4),0,t,fala=False,sem=('sword',),wind=.2)[0])
    bt=max(0,math.sin(w*9));L.append(armadura((3.9,0,.8),14,t,s=.88,maos=((-1.3,4.2,-2.7),(1.3,4.2,-2.7)),elmo=(-20+3*math.sin(w*7),14*math.sin(w*2.4),6*math.sin(w*3.5)),tronco=(-5,4*math.sin(w*3.5),2*math.sin(w*3.5))));L.append(notas((3.6,9.4,3.2),w+.45,4,'#ffe2a0',.95,(-.25,1.,.1)))
    L.append(braco_nu(PO+V(-.5+.5*math.sin(t*9),mix(1.2,4.7,rampa(u,e('poço')-.45,e('poço')-.2)),.5),(.4*math.sin(t*9),1,0),(0,0,1),t,'aberta',1.45,5.))
    z=sm(w/(D-d));return tela(J_(*L),mix((.1,6.6,33.5),(.2,6.5,31.5),z),mix((.1,5.6,0),(.15,5.7,0),z),44,'patio_c',F,t=t,ext=24,cen=(0,3,0))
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
    if u<a:   # o ataque, e a defesa
        x=u-h;z=sm(u/a);de=rampa(x,-.35,-.02);re=max(0,1-abs(x-.10)/.22)*(x>0);ox=mix(-7.0,-3.4,rampa(u,0,h-.3))-.5*rampa(x,.0,.22);po=pm(dict(walk(u*7.5,.8),head=(0,-14*math.sin(u*3),0)),stance(1.),de);q,W=dk(po,mixe(expr('curioso'),expr('determinado'),de),(ox,0,0),78,t,fala=False,wind=.3+re,sword=((-.2,6.0,1.9),(-.75,.66,.15)) if de>.35 else None);L.append(q)
        if x>-.34 and x<.30: L.append(chutador(x,(ox+2.7,0,.2),-90,1.6,5.4))
        elif x>=.30: k=min(2.999,(x-.30)*5.2);y_,am,cn=pulinho(k,1,1.);L.append(bota((mix(2.6,5.0,min(1,k/3)),y_,.6),-90,1.6,amassa=am,cano=-cn))
        if 0<x<.6: L+=[burst((ox+2.3,6.0,.8),x,30,'#ffd98a',5,11,.13,.5)]
        return tela(J_(*L),mix((-2.4,6.3,26),(-.6,6.2,25.5),z),mix((-2.4,5.2,0),(-.5,5.1,0),z),43,'gruta',F,t=t,ext=22,cen=(0,4,0),shake=.34*max(0,1-abs(x-.03)/.12))
    w=u-a;bx=V(5.3,0,.9);gu=rampa(u,pr+.35,pr+.62);vi=rampa(u,pr+.55,pr+1.0);sv=u>pr+.60;an=rampa(w,0,.8);dx=mix(-3.4,-.9,an);tr=(1-rampa(u,b,b+.3))*rampa(u,a+.3,a+.5)
    po=pm(walk(w*7,.7*(1-an)),dict(stance(.9),spine=(4,0,0)),an);po=pm(po,dict(idle(t),spine=(8*math.sin(min(1,max(0,(u-pr-.2)/.6))*math.pi),0,0),head=(12*math.sin(min(1,max(0,(u-pr-.2)/.6))*math.pi),0,0)),gu)
    hp=mix((-2.5,8.7,-1.0),(-.6,4.4,1.7),gu);dr=mix((-.10,.80,.35),(-.2,-.8,.6),gu);q,W=dk(po,mixe(expr('determinado'),expr('sereno',pal=.42,ab=.1),gu),(dx-.8*vi,0,.2),mix(82,-38,vi),t,fala=False,wind=.25,sword=None if sv else (tuple(hp),tuple(dr)));L.append(q)
    ka=rampa(u,b,b+.30)*(1-rampa(u,pr+1.0,pr+1.22));lev=rampa(u,pr+1.05,D-.05);tm=.13*math.sin(t*52)*tr;y_=0.;g=dict(cano=50*ka+9*tr,amassa=.16*ka+.10*tr+.05*math.sin(t*50)*tr,lado=0,ponta=26*max(0,math.sin((u-pr-1.05)*9))*(u>pr+1.05));yb=mix(-66,-58,ka);bo=bota(bx+V(tm,0,0),yb,1.75,**g);L.append(bo)
    fs=rampa(u,b+.22,b+.50)*(1-rampa(u,pr+1.02,pr+1.16))
    if fs>.02: L.append(put(bandeirinha(t,3.6,1.15),boca_da_bota(bx,yb,1.75,p=(0,2.7,0),**g)+V(0,-4.0*(1-fs),0),180,1.,rot('z',9*math.sin(t*8))))
    z=rampa(u,b-.1,b+.45)*(1-rampa(u,pr+.1,pr+.6));eye=mix(mix((-.2,6.3,26.0),(.8,6.3,24.4),w/(D-a)),(3.0,5.0,16.0),z);at=mix((1.0,5.2,0),(3.7,4.0,.4),z);return tela(J_(*L),eye,at,43,'gruta',F,t=t,ext=22,cen=(1,4,0))
def tocha_p(o,t):
    """tocha presa na parede"""
    return J_(put(_tocha_p(),o),flame(tuple(V(*o)+V(0,.9,.9)),t,.72))
@unico
def _tocha_p(): m=M();lathe(m,[(-1.6,.14),(.7,.22)],'x',srgb('#5a4030'),(0,0,.6),rot('x',14),seg=6);lathe(m,[(.5,.26),(.75,.46),(1.05,.44)],'x',srgb('#3c3238'),(0,0,.6),rot('x',14),seg=8);return static(m)
# ---- 11. a caixa sem carimbo, e a cadeira vazia
XJ=[('DARK SOULS',dict(cor='#3a3d48',ceu=('#d2702a','#2a1b1a'),astro='#ffd890',chao_='#1a1210')),('DARK SOULS II',dict(cor='#3a3d48',ceu=('#8a98b8','#1c2438'),astro='#e8eefc',chao_='#10141e')),('DARK SOULS III',dict(cor='#3a3d48',ceu=('#a83224','#240e10'),astro='#ffc06a',chao_='#160a0c'))]
CXY,CXS=7.45,1.22
def cx_ds(i,selo=-1.):
    """caixa de um dos tres Dark Souls. selo: segundos desde o carimbo (<0: sem carimbo)"""
    q=caixa_jogo(XJ[i][0],**XJ[i][1])
    return J_(q,put(selo_bota('#d8322a',e=.25),(.22,.28,.20),0,.50*(1+.6*max(0,1-selo/.10)),rot('z',(-12,0,9)[i]))) if selo>=0 else q
@unico
def estante():
    """duas tabuas de estante, abertas atras: as caixas ficam em pe na tabua de baixo"""
    m=M();r=don.rng;c=srgb('#7a4f34')
    for y in(CXY-1.42*CXS-.22,CXY+1.42*CXS+.62): [box(m,(-10+4*i+2,y,0),(3.98,.42,2.6),'x',c*r.uniform(.85,1.15)) for i in range(5)]
    [box(m,(x,CXY-2,0),(.5,16,2.6),'x',c*.8) for x in(-7.6,7.6)];return static(m)
def s_sem_carimbo(u,D,t):
    e=em_('sem-carimbo');a=e('segundo')-.16;b=e('foi')-.34;X=(-3.0,0.,3.0);s1,s3=e('três')-.02,e('souls')+.02
    if u<a:   # as tres caixas; duas ganham carimbo
        k=rampa(u,e('faltou')-.35,e('faltou')+.15);fa=rampa(u,e('faltou')-.10,e('faltou')+.02);L=[estante(),put(sala_d(),(0,0,-15))];wb=5*math.sin(t*17)*fa
        for i in range(3): L.append(put(cx_ds(i,(u-s1,-1,u-s3)[i]),(X[i],CXY,.3),0,CXS,rot('z',wb) if i==1 else None))
        for h,x in((s1,X[0]),(s3,X[2])):
            if h-.16<u<h+.24: kk=(h-u)/.16 if u<h else (u-h-.06)/.18;L.append(carimbo_m(V(x+.22*CXS,CXY+.28*CXS,.75)+V(1.0,1.6,3.4)*max(0,kk)))
            if 0<=u-h<.5: L.append(brilhinho(V(x+1.4,CXY+1.4,1.2),math.sin((u-h)/.5*math.pi),(0,0,20),1.4,'#ffc24a',20))
        return tela(J_(*L),mix(mix((.3,CXY+.6,20.6),(.1,CXY+.4,19.6),sm(u/a)),(.0,CXY+.1,10.6),k),mix((0,CXY-1.2,0),(0,CXY-.8,0),k),46,'sala_d',[(-3,CXY+3,8,1.15,.88,.60,13)],t=t,ext=16,cen=(0,6,0),shake=.20*sum(max(0,1-abs(u-h-.02)/.10) for h in(s1,s3)))
    if u<b:   # por tras da estante: ele puxa a caixa e olha pelo vao
        w=u-a;pu=rampa(u,a+.10,a+.42);vi=rampa(u,e('sabe')-.05,e('sabe')+.35);des=rampa(u,e('quê')-.10,e('quê')+.14);ch=rampa(u,e('quê')+.05,b);o=V(0,.75,5.6-.9*ch);bs=mix(CXS,.86,pu);cp=mix(V(0,CXY,.0),V(0,6.75-.25*des,2.6-.4*ch),pu);po=dict(idle(t),head=(10*pu*(1-des)-4*des,0,7*des),spine=(4+10*ch,0,0))
        hd=lambda x:no_tronco(po,cp+V(x,-.5,.05),o,180);q,_=dk(po,mixe(expr('curioso',oy=-.08),expr('surpreso',oy=.0),des),tuple(o),180,t,fala=False,sem=('sword',),wind=.05,hand=(('R',hd(1.05)),('L',hd(-1.05))) if pu>.3 else (('R',hd(1.05)),),maos='segurar')
        L=[estante(),q,put(sala_d(),(0,0,17),180),*[put(cx_ds(i),(X[i],CXY,0),0,CXS) for i in(0,2)],put(cx_ds(1),cp,180*vi,bs)]
        z=sm(w/(b-a));return tela(J_(*L),mix((.9,CXY+.2,-13.0),(.3,CXY+.15,-9.4),z),(0,CXY-.55,2),44,'sala_d',[(1.5,CXY+1.5,-5.5,1.15,.90,.62,11),(3,11,9,.7,.5,.35,12)],t=t,ext=16,cen=(0,5,2))
    # o que ele ve pelo vao: a cadeira vazia
    w=u-b;z=sm(w/(D-b));nd=e('não')-.05;ap=1-.62*rampa(u,nd,nd+.10)+.30*max(0,1-abs(u-nd-.22)/.05);S=1.0;ox=V(-.4,0,-14.9);gi=rampa(w,.35,1.6);sq=math.cos(9*w)*math.exp(-1.6*w)
    L=[put(sala_d(),(0,0,-15)),put(halo(1.2,7.4,9.6,ap),(0,0,-15)),estante(),*[put(cx_ds(i,9.),(X[i]*(1.0+.05*z),CXY,0),0,CXS) for i in(0,2)]];mv=som_(put(moveis_som('mesa'),ox,0,S),-14.92);L.append(mv);cd=moveis_som('cadeira');pv=V(-.4,0,0);T=(cd[0]-pv)*V(1-.35*abs(math.sin(2.6*sq*(1-gi)*1.2)),1,1)+pv;L.append(som_(((T*S+ox),cd[1],cd[2]),-14.90))
    pn=ox+V(4.4+1.9*rampa(u,nd-.5,nd+.05),4.55-9*max(0,u-nd-.05)**2*0,0);m=M();box(m,pn,(1.5,.15,.1),'x',srgb(PRETO),rot('z',-14*math.sin(w*3)*(1-rampa(u,nd-.5,nd))));L.append(som_(static(m),-14.88))
    return tela(J_(*L),mix((0,CXY+.1,8.2),(.0,CXY+.1,.6),z),mix((.6,CXY-1.4,-15),(.5,5.0,-15),z),46,'sala_d',[(0.4,9,-8,1.35*ap,1.0*ap,.64*ap,13),(0,CXY+1,5,.35,.26,.18,7)],t=t,ext=18,cen=(0,5,-10))
@unico
def _carimbo_m():
    m=M();c=srgb('#6a4630');lathe(m,[(0,1.05),(.16,1.05)],'x',srgb('#a3262a'),seg=16);lathe(m,[(.16,1.12),(.62,1.12),(.8,.45),(1.5,.30),(2.0,.52),(2.5,.42),(2.7,.1)],'x',c,seg=14);return static(m)
def carimbo_m(p,s=.75):
    """o carimbo de madeira, de face para -z (para baixo na parede)"""
    return put(_carimbo_m(),p,0,s,rot('x',90))
# ---- 12. a sombra da bota: a teoria dos fas
@unico
def _pista(i):
    """desenho de cada peca do quebra-cabeca: bota, brilho, buraco e caneta"""
    m=M();c=srgb('#3a211a')
    if i==0: return put(selo_bota('#b3261c',False),(0,0,0),0,1.05)
    if i==1:
        for k in range(8): a=math.radians(45*k);l=1.25 if k%2==0 else .62;d=V(math.cos(a),math.sin(a),0);n=V(-d[1],d[0],0);m.tri(-n*.20,d*l,n*.20,srgb('#ffbe3a'),'x')
        return lum(static(m),.9)
    if i==2:
        for k in range(16): a,b_=2*math.pi*k/16,2*math.pi*(k+1)/16;P=lambda q,g:V(q*math.cos(g),q*.55*math.sin(g),0);m.tri(V(0,0,.02),P(.92,a),P(.92,b_),srgb('#120c0e'),'x');m.quad(P(.96,a+.03),P(1.26,a+.03),P(1.26,b_-.03),P(.96,b_-.03),srgb('#7a6a66'),'x')
        return static(m)
    box(m,(0,.15,0),(.42,1.7,.06),'x',srgb('#2c3f66'));m.tri(V(-.21,-.70,.03),V(.21,-.70,.03),V(0,-1.25,.03),srgb('#e0b060'),'x');box(m,(0,.86,0),(.42,.30,.08),'x',srgb('#d9a540'));return put(static(m),(0,0,0),0,1.,rot('z',-32))
PCX=((-1.95,1.95),(1.95,1.95),(-1.95,-1.95),(1.95,-1.95))
def sombra_dir(pose,x,S,t,yaw=90,z=.06,bota_=True,**k):
    """a sombra do diretor em pe, de perfil, com o pe direito calcado na bota"""
    q,P,I_=sombra_boneco(pose,V(x,0,0),yaw,S,t,z,**k);L=[q]
    if bota_:
        pe=P('shinR',(-.62,0,-.1));jo=P('shinR',(-.62,2.6,-.1));d=(jo-pe)*V(1,1,0);g=math.degrees(math.atan2(d[0],d[1]));sg=1 if yaw>=0 else -1;L.append(som_(bota(pe,0,.86*S,rot('z',-g)@rot('y',90*sg)),z+.01))
    return J_(*L),P
BUR=V(4.1,0,5.6)   # o alcapao da sala
@unico
def chao_sala(): return put(chao_furado(2.2,'#7a4f34','#6a4430',ext=60,seed=6),BUR)
@unico
def masmorra():
    m=M();r=don.rng;c=srgb('#7a6a5c');blocos(m,-22,22,0,30,-6,c,6,None,(1.8,2.6),(2.8,5.),.08);[box(m,(i*1.9+(.9 if j%2 else 0),-.18,j*1.7),(1.84,.36,1.64),'x',srgb('#5d534e')*r.uniform(.75,1.15)) for i in range(-9,10) for j in range(-5,14)];return static(m)
def s_sombra(u,D,t):
    e=em_('sombra-da-bota');a=e('um')-.12;b=e('será')-.16;c=e('mas')-.14;F0=(-7,10,15,.60,.44,.28,14)
    if u<a:   # as pecas se encaixam
        j=e('peças');x=u-j-.06;q=1-sm(u/(j+.06))**2.2;L=[put(sala_d(),(0,-8.6,-2.2))];bt=max(0,1-abs(x)/.12)
        for i,(px,py) in enumerate(PCX): r_=V(px,py,0)/1.95;o=V(px,py,0)+r_*V(1.35,2.6,0)*q+V(.3*math.sin(t*2+i),.3*math.cos(t*1.7+i),(.5+i*.4))*min(1,q*2);L.append(put(J_(peca_qc(i,'#dcc596',3.9),put(_pista(i),(0,0,.20),0,1.05)),o,0,1.,rot('z',(24,-30,-18,34)[i]*q)@rot('y',20*q*math.sin(t*2+i))))
        if 0<=x<.6: L.append(burst((0,0,.5),x,30,'#ffd98a',8,9,.14,.6))
        z=sm(u/a);return tela(J_(*L),mix((.4,-.4,25.5),(.1,-1.0,22.0),z),mix((0,-1.3,0),(0,-1.6,0),z),46,'sala_d',[(-4,6,10,1.1,.85,.58,16)],t=t,ext=16,cen=(0,0,0),shake=.26*bt,expo=1.28+.5*bt)
    L=[sala_d(False),chao_sala()]
    if u<b:   # a sombra simpatica
        mo=e('mostra');j=e('joga')+.06;w=u-a;x=u-j;S=1.12;ac=rampa(u,a+.05,a+.3)*(1-rampa(u,mo-.25,mo));ap=rampa(u,mo-.12,mo+.12)*(1-rampa(u,j-.75,j-.45));lev=rampa(u,j-.85,j-.42);ch=rampa(u,j-.16,j);vol=rampa(u,j+.35,j+.8);lk=lev*(1-vol)
        dt=rampa(u,e('que'),e('que')+.12);ax_=math.sin(t*12)
        po=dict(idle(t),spine=(-10*lk+4*math.sin(t*3)*ac,0,0),head=(-6*ac+8*math.sin(t*6)*vol,0,0),thighR=((-52*lk-34*ch*(1-vol)),0,0),shinR=((84*lk*(1-ch)+4),0,0),thighL=(6*lk,0,0),footR=(0,0,0))
        hR=mix(mix((-1.5,3.6,.4),(-1.0,8.6+.2*ax_,1.9+.8*ax_),ac),(-.9,6.4,3.4),ap);hR=mix(hR,(-.8,5.0,-1.2),lk) if lk>0 else hR
        sh_,P=sombra_dir(po,-4.6,S,t,90,hand=(('R',tuple(hR)),),maos={'R':'apontar' if ap>.5 else 'aberta','L':'solta'});L+=[halo(-1.4,8.0,9.8,1.),sh_]
        is_=rampa(u,mo-.02,mo+.12);pn=rampa(u,mo-.35,mo+.25);eye=mix((-2.1,7.0,30.0),(-.2,6.8,27.5),pn);s_,F=isca(BUR+V(-.2,-.4,0),t,eye,is_*(1-.6*vol),1.25,t-u+mo);L.append(s_)
        an=rampa(u,mo+.22,j-.40);ol=rampa(u,mo+.02,mo+.25);o=mix(V(.7,0,5.4),V(1.05,0,5.6),an)
        if x<0: po2=pm(pm(dict(idle(t),head=(0,0,0)),walk(u*8,.8),4*an*(1-an)),espia(.85,t),rampa(u,j-.62,j-.30));yw=mix(-118,90,ol);q,_=dk(po2,mixe(expr('feliz'),expr('feliz',olho=1.2,iris=1.2),ol),tuple(o),yw,t,fala=False,sem=('sword',),wind=.1,hand=('R',(-2.1,8.4+.1*ax_,.6)) if ol<.3 else None,maos={'R':'aberta'});L.append(q)
        elif x<.62: pp,o2=no_ar(dict(idle(t),armL=(-40,0,130),armR=(-40,0,-130),thighL=(-50,0,14),shinL=(50,0,0),thighR=(10,0,-10)),V(1.2+3.6*x/.45*(1 if x<.45 else 0)+(3.6 if x>=.45 else 0),5.4+5.0*x-26*x*x*(1 if x<.45 else 1),5.6),(90+260*x,0,0),90);L.append(dk(pp,'surpreso',tuple(o2),90,t,fala=False,sem=('sword',),wind=1.4,maos='aberta')[0])
        if 0<=x<.5: L.append(burst((.5,4.6,5.4),x,22,'#ffe2a8',3,9,.16,.45))
        if .55<x<1.4: L.append(poeirao(tuple(BUR+V(0,.2,0)),x-.55,24,4,.3,1.,'#c8a888',.5))
        return tela(J_(*L),eye,mix((-2.1,5.5,2),(-.1,5.4,2),pn),43,'sala_d',[(-1.4,9.5,8,1.15,.86,.55,13),F0,*F,*([(BUR[0]-1.6,3.4,BUR[2]+1.4,1.4*is_,.9*is_,.3*is_,5.5)] if is_>.02 else [])],t=t,ext=20,cen=(0,4,3),shake=.36*max(0,1-abs(x-.02)/.11)+.12*max(0,1-abs(x-.62)/.1))
    if u<c:   # a bota sozinha na luz: a sombra dela e ele
        pr=e('próprio')-.05;te=e('teoria')-.04;w=u-b;k=rampa(u,pr,pr+.16);up=min(1,max(0,(u-pr-.10)/.22));over=1+.16*math.sin(up*math.pi) if up<1 else 1.;bo_=dict(cano=6*math.sin(t*3),lado=5*math.sin(t*2.1),ponta=max(0,16*math.sin(t*8))*(u<pr),amassa=.20*max(0,1-abs(u-pr)/.12))
        L.append(halo(0,8.4,9.8,1.));L.append(bota((-2.3,0,7.0),52,1.12,**bo_));cd=rampa(u,te-.02,te+.18);pl=u-te;sw=9*math.exp(-3*max(0,pl))*math.cos(9*max(0,pl)) if pl>0 else 0;dy=9*(1-min(1,max(0,(pl+.22)/.22)))**2
        if k<1: T,C,E=som_(put(bota((0,0,0),70,2.75,**bo_),(1.0,0,0)));L.append(((T-V(1.3,0,0))*V(1+.3*k,1-k,1)+V(1.3,0,0),C,E))
        if up>0:
            br=math.sin(t*4);q,P,I_=sombra_boneco(dict(idle(t),head=(0,10*math.sin(t*1.7),6*math.sin(t*2)),spine=(0,0,3*math.sin(t*2))),V(1.3,0,0),0,1.36,t,.07,hand=(('R',(-2.15-.25*math.sin(t*9)*(u<pr+1.1),8.5,.4)),('L',(1.5,4.6,.9))),maos={'R':'aberta','L':'punho'},pulso={'R':((.4*math.sin(t*9),1,0),(0,0,1))});L.append((q[0]*V(1,up*over,1),q[1],q[2]))
        # ele sai do buraco para ver
        pk=rampa(u,e('só')-.35,e('só')+.05);hd=dict(idle(t),head=(-8,-34,0));L.append(dk(hd,expr('serio',pal=.42),tuple(BUR+V(-.2,-13+6.2*pk,.2)),-30,t,fala=False,sem=('sword',),wind=.05)[0]) if pk>0 else None
        if pl>-.24: L.append(put(placa_m('SÓ TEORIA DE FÃ',9.6,1.9,'#a06c40','#fff2cf',1.25,1.5,.35),(0,15.2+dy,8.0),0,.92,rot('z',sw)))
        z=sm(w/(c-b));bk=rampa(u,te-.3,te+.2);return tela(J_(*L),mix(mix((.5,5.4,24.0),(.2,6.0,26.0),z),(.2,7.0,31.5),bk),mix((0,5.6,0),(.2,6.3,2),bk),43,'sala_d',[(0,9.5,7,1.05,.80,.52,13),(-6,5,16,1.0,.75,.5,13),(2,14,17,.8,.62,.42,9)],t=t,ext=20,cen=(0,4,3),shake=.14*max(0,1-abs(pl)/.12)+.12*max(0,1-abs(u-pr-.2)/.1))
    # quem colocou todas as outras armadilhas?
    g0=e('quem');h1,h2,h3,h4=e('colocou')+.05,e('todas')+.05,e('outras'),e('armadilhas')+.12;w=u-c;L=[masmorra()];lz=rampa(u,g0-.12,g0+.10);sh=0.
    L.append(put(halo(0,11,12.5,.92*lz+.08),(0,0,-5.8)))
    if lz>.03:   # a sombra enorme atras dele, com a caneta
        mv=.35*math.sin(t*5);po=dict(idle(t),spine=(4,0,0),head=(12,8*math.sin(t*1.3),-6));q,P,I_=sombra_boneco(po,V(-.2,-5.6,0),0,2.25,t,-5.62,hand=(('R',(-3.0+mv*.3,7.3+mv,.5)),),maos={'R':'pinca','L':'solta'});h=I_['W']['handR'];p=V(*(V(*(I_['g'](palma(I_['W'],'R',.35,.1)[0])))*2.25+V(-.2,-5.6,0)));m=M();lathe(m,[(-1.6,.03),(-.7,.32),(3.2,.36),(3.3,.2)],'x',srgb(PRETO),V(p[0],p[1],-5.5),rot('z',-24),seg=6);k_=(rampa(u,g0-.12,g0+.15));L+=[(q[0]-V(0,9*(1-k_),0),q[1],q[2]),put(som_(static(m),-5.55),(0,-9*(1-k_),0))]
    o=V(0,0,1.0);ol=lambda h,s_:s_*max(0,1-abs(u-h-.18)/.26);ex=expr('serio',olho=1.12,ab=.05,ox=.16*(ol(h1,1)-ol(h1+.45,1)+ol(h2,-1)+ol(h3,1)-ol(h4,1)),oy=-.10*ol(h2,1));enc=.5*max(0,1-abs(u-h1-.1)/.3)+.4*max(0,1-abs(u-h3-.05)/.25)+.7*max(0,1-abs(u-h4-.1)/.35);q,W=dk(dict(idle(t),spine=(-7*enc,0,0),bob=-.25*enc,head=(2,0,0)),mixe(expr('curioso',oy=.10),ex,rampa(u,h1-.2,h1)) if u<h4+.3 else expr('serio',pal=.46),tuple(o),0,t,fala=False,sem=('sword',),wind=.1+enc,hand=(('R',(-1.62,3.5,.35)),('L',(1.62,3.5,.35))));L.append(q)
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
# ---- 13. sem memoria: a cena pronta 'nome', e depois a mao que ajuda
G.update(cinzento=dict(sun=(-.5,.5,.6),sunc=(.62,.56,.52,.8),amb=((.065,.06,.07),(.145,.14,.165)),fog=((.24,.21,.20),.011,(.10,.095,.12),.95),expo=1.34,bloom=.6))
def com_bota_nome(s,q,F):
    """a bota nas maos do encapuzado, que olha para ela sem saber de quem e"""
    u,D,t=s.u,s.D,s.t;k=sm((u-D*.42)/(D*.14));yw=-14+5*math.sin(t*.7);R_=rot('y',yw);sb=rampa(u,.15,.75);gi=26*math.sin(u*1.5);o=R_@V(0,mix(1.2,4.15,sb)+.05*math.sin(t*2),2.35);cz=(('#6a6468',.72*(1-k)),) if k<1 else ();B=bota(o,yw+58+gi,.86,cano=6*math.sin(t*2.1),cor=('#6a6468',.65*(1-k)) if k<.98 else None);L=[q,B]
    for l in(-1,1): h=o+R_@V(l*.98,.95,.25);L.append(luva_em(h,R_@V(-.15*l,.55,.75),R_@V(-l,0,.1),t,'segurar',1.05,comp=3.4,lado=l,cor='#5b4a40',manga='#55525a' if k<.5 else '#7a3a2c'))
    s.alto=(0,0);return J_(*L),[*F,(*(o+V(.8,1.8,2.2)),.9*k+.25,.6*k+.22,.25*k+.22,4.5)]
NOME=usa('nome',com=com_bota_nome,perto=.72)
@unico
def _elmo_f():
    """elmo fechado, no espaco da cabeca do boneco: quem usa nao tem rosto"""
    m=M();c=srgb('#7f828c');n=12;lathe(m,[(6.62,1.05),(6.72,1.50),(7.5,1.62),(8.6,1.56),(9.15,1.28),(9.5,.7),(9.6,.05)],'x',c,(0,0,.02),seg=n,cols=[c*.7,c*.95,c*1.05,c,c*.95,c*.85]);lathe(m,[(8.28,1.62),(8.46,1.61)],'x',srgb('#a8874a'),(0,0,.02),seg=n,cap=(0,0))
    P=lambda g,y,q=1.66:V(q*math.sin(math.radians(g)),y,q*math.cos(math.radians(g))+.02)
    for i in range(6): a,b_=-54+18*i,-54+18*(i+1);m.quad(P(a,7.78),P(b_,7.78),P(b_,8.06),P(a,8.06),srgb('#07060a'),'x')
    box(m,(0,7.7,1.62),(.20,1.95,.16),'x',srgb('#a8874a'));[box(m,P(g,y,1.66),(.13,.13,.08),'x',srgb('#07060a'),rot('y',g)) for g in(-34,-20,20,34) for y in(7.1,7.38)];return static(m)
def cav_bota(pose,face,o,yaw,t,ponta=0,**k):
    """o cavaleiro sem memoria, com a bota surrada no pe direito"""
    from povo import aventureiro
    a_,I_=aventureiro('jovem','guerreiro',pose,face,o,yaw,t,**k);Rh,bh=I_['W']['head'];y=((a_[0].mean(1)-V(*o)-bh)@Rh)[:,1];z_=y<6.75;e_=_elmo_f();a_=join((a_[0][z_],a_[1][z_],a_[2][z_]),(e_[0]@Rh.T+bh+V(*o),e_[1],e_[2]));R,b_=I_['W']['shinR'];p=I_['g'](R@V(-.62,0,-.05)+b_);return J_(a_,bota((p[0],o[1],p[2]),yaw-6,.98,ponta=ponta)),I_
G['nome_c']={**limpo(.013,'cinza'),'expo':1.9}
def s_sem_memoria(u,D,t):
    e=em_('sem-memoria');b=e('vira')-.14;c=e('quem')-.10
    if NOME.nome is None: NOME.liga('nome')
    if u<b: NOME.clima=None if 1.519<u<2.914 else 'nome_c';return NOME(u,3.1,t)   # a cor volta em 'foi diferente' e some em 'perde a memoria'
    F=[(-7,10,13,.95,.72,.52,17),(7,6,8,.45,.38,.36,13)];L=[ruina_b(),cinza(t,(0,8,2),80,(22,18,20))];KO=V(-1.9,0,-5.9)
    aj=e('ajuda');x=u-c;est=rampa(u,c+.35,aj-.10);pux=min(1,max(0,(u-aj-.12)/.52));pro=rampa(u,aj+.60,aj+.90)
    if u<c:   # o cavaleiro olha a bota e coca o elmo
        w=u-b;ol=rampa(w,.05,.35)*(1-rampa(u,e('não',0)+.35,e('não')+.7));dv=1-ol
        k_,I_=cav_bota(dict(idle(t),head=(30*ol-4*dv,-10*ol,10*dv),spine=(12*ol,0,0)),mixe(expr('curioso',oy=-.1),expr('triste'),dv),KO,14,t,ponta=max(0,24*math.sin(w*11))*ol,maos={'R':'aberta','L':'solta'},hand=(('R',(-1.9,8.3+.18*math.sin(t*12),.5)),) if w>.55 else None);L.append(k_)
        z=sm(w/(c-b));return tela(J_(*L),mix((-1.0,4.2,11.5),(-.5,6.4,16.0),z),mix((-1.7,3.2,-5.6),(-1.0,5.2,-5.6),z),42,'cinzento',F,t=t,ext=24,cen=(-1,3,-4))
    ff=pux;dn=V(1.75,0,-2.7);o=mix(dn+V(0,-6.1+.10*math.sin(t*3),0),V(2.7,0,-5.6),pux)+V(0,4.2*math.sin(pux*math.pi),0);mh=V(1.05,3.9,-2.2)
    ko=pm(pm(dict(idle(t)),dict(idle(t),spine=(34,-14,0),head=(-8,-10,0),thighL=(-24,0,8),shinL=(34,0,0),thighR=(-20,0,-4),shinR=(28,0,0),bob=-.5),est),dict(idle(t),head=(0,-24,0)),pro);hk=mix(mh,o+V(-1.0,7.4,.5),pux) if pux>0 else mh;hl=(('L',no_tronco(ko,mix(KO+V(1.7,3.6,.6),hk,est*(1-pro))-V(0,0,0),KO,24)),)
    k_,I_=cav_bota(ko,mixe(expr('curioso'),expr('feliz'),est),KO,24,t,hand=hl if est>.02 and pro<.98 else None,maos={'L':'aberta' if pux<=0 else 'segurar','R':'solta'});L.append(k_)
    med=(1-est);fc=mixe(expr('medo',ox=-.14,oy=.02,olho=1.1),expr('curioso',ox=-.10,oy=.10),est);fc=mixe(fc,expr('feliz',ox=-.08),pro)
    po=pm(dict(idle(t),head=(-4-12*est,-24-10*est,0)),dict(idle(t),head=(0,-26,0)),pro)
    if 0<pux<1: po=dict(idle(t),head=(-10,-20,0),thighL=(-40,0,8),thighR=(-20,0,-8),shinL=(50,0,0),shinR=(40,0,0))
    ha=None
    if pux<=0: ha=(('L',no_tronco(po,V(3.3,.55,-3.6),o,4)),('R',mix(no_tronco(po,V(.3,.55,-3.7),o,4),no_tronco(po,mh-V(-.05,.4,0),o,4),rampa(u,aj-.16,aj+.06))))
    elif pux<1: ha=(('R',no_tronco(po,hk-V(0,.4,0),o,4)),)
    q,_=dk(po,fc,tuple(o),4,t,fala=False,sem=('sword',),wind=.15+1.*(0<pux<1),hand=ha,maos={'R':'segurar' if pux<1 else 'solta','L':'segurar' if pux<=0 else 'solta'});L.append(q)
    if pro>0: L.append(poeirao((2.7,.1,-5.2),u-aj-.64,26,4,.3,1.,'#b0a098',.5))
    z=sm(x/(D-c));return tela(J_(*L),mix((.5,6.6,13.5),(.6,6.8,16.5),z),mix((.2,3.4,-4.6),(.4,4.9,-5.2),rampa(u,aj,aj+.6)),44,'cinzento',F,t=t,ext=24,cen=(0,3,-3))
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
def s_ultimo(u,D,t):
    e=em_('ultimo-chute');a=e('só')-.10;pu=e('joga')+.02;b=pu+.36;OE=V(0,YP,-1.15);FL=(0,YP-2.5,5.5,1.5,.95,.40,9)
    if u<b:
        an=rampa(u,.25,a+.2);h,am,cn=pulinho(min(2.999,max(0,(u-.35)/(a-.1-.35))*3),1,.9) if u<a-.1 else (0,0,0);sa=rampa(u,.9,1.35);sb_=rampa(u,1.75,2.1)
    if u<a:   # de frente: ele ja sabe
        o=OE;olh=rampa(u,1.15,1.4)*(1-rampa(u,1.75,2.0));po=dict(idle(t),head=(26-16*olh-8*sb_,-30*olh,0),spine=(6-6*sa,0,0));fc=mixe(expr('curioso',oy=-.14),mixe(expr('ironico',ox=-.16,pal=.25),expr('sereno',sorr=.6,pal=.98),sb_),rampa(u,1.0,1.3))
        q,_=dk(po,fc,tuple(o),0,t,fala=False,sem=('sword',),wind=.45,hand=(('R',mix((-1.75,3.8,.5),(-2.9,5.6,.5),sb_)),('L',mix((1.75,3.8,.5),(2.9,5.6,.5),sb_))),maos='aberta')
        bx=mix(-9.5,-2.9,min(1,max(0,(u-.35)/(a-.1-.35))));bo=bota((bx,YP+h,-6.2),90-70*rampa(u,a-.35,a),1.55,amassa=am,cano=cn*.7)
        z=sm(u/a);L=[penhasco_c(),longe_c(),sol_c((4,YP+17,-210),30),q,bo,cinza(t,(0,YP+8,2),110,(20,18,16))];return tela(J_(*L),mix((1.6,YP+5.4,19.5),(.5,YP+6.4,15.8),z),mix((.2,YP+4.8,0),(-.3,YP+5.6,0),z),43,'cinzas_p',[FL,(-6,YP+9,12,.75,.55,.45,15)],t=t,ext=22,cen=tuple(OE+V(0,3,0)))
    if u<b:   # de lado: a bota encosta com carinho, e empurra
        x=u-pu;w=u-a;c1=math.sin(min(1,max(0,(w-.10)/.34))*math.pi);c2=math.sin(min(1,max(0,(w-.50)/.34))*math.pi);pr=rampa(x,-.28,.10);k=max(0,x)
        g=mix(24,10,pr);rec=-1.55+.75*max(c1,c2)*(x<-.25)+.85*rampa(x,-.28,-.1)+1.7*rampa(x,-.05,.22);bo=bota(OE+V(0,2.6+.9*rampa(x,-.2,.2)+.35*c1,rec-1.9),0,1.45,rot('x',-52-g*0+8*c2),pv=(0,.1,.9),cano=10)
        pe=V(0,YP,OE[2]);ti=min(80,46*rampa(x,-.02,.22)+150*max(0,x-.12));po=dict(idle(t),head=(-6,0,0),spine=(-4+4*pr,0,0),root=(ti,0,0));ab=rampa(w,.0,.4);o=OE+V(0,-13*max(0,x-.12)**1.6*3,2.6*max(0,x-.05)*3)
        q,_=dk(po,expr('sereno',sorr=.7,pal=.98),tuple(o),0,t,fala=False,sem=('sword',),wind=.5+k*2,hand=(('R',(-2.9,5.6+1.2*pr,.5)),('L',(2.9,5.6+1.2*pr,.5))),maos='aberta')
        z=sm(w/(b-a));L=[penhasco_c(),longe_c(),sol_c((150,YP+20,-150),30),q,bo,cinza(t,(0,YP+8,2),90,(20,18,16))];return tela(J_(*L),mix((-17.5,YP+6.2,13.0),(-15.0,YP+5.8,13.0),z),mix((0,YP+4.9,-1.6),(.2,YP+4.6,-.9),z),42,'cinzas_p',[FL,(-10,YP+8,8,.95,.68,.52,15)],t=t,ext=22,cen=tuple(OE+V(0,3,0)))
    # la embaixo: ele cai em pe, e o caminho se acende
    w=u-b;ca=.42;k=min(1,w/ca);y=mix(15.5,0,k*k);no=w-ca;ag=math.exp(-7*max(0,no))*(no>0);fe=rampa(u,D-.75,D-.35);vi=rampa(u,e('certo')+.15,e('certo')+.55)*(1-fe);ac=rampa(u,e('certo')+.45,e('certo')+.75)*(1-fe)
    po=dict(idle(t),armL=(-10,0,96),armR=(-10,0,-96),thighL=(-22,0,8),shinL=(26,0,0),head=(-4,0,0)) if no<0 else pm(dict(idle(t),head=(-24*vi,0,0)),dict(idle(t),bob=-1.7,spine=(26,0,0),head=(4,0,0),thighL=(-60,0,10),thighR=(-60,0,-10),shinL=(80,0,0),shinR=(80,0,0),footL=(-20,0,0),footR=(-20,0,0)),min(1,ag))
    q,_=dk(po,mixe(expr('surpreso'),expr('feliz'),rampa(w,.6,.9)),(0,y,5.6),150*vi,t,fala=False,sem=('sword',),wind=1.3 if no<0 else .35,hand=('R',(-2.1,8.6,.6)) if ac>.5 else None,maos={'R':'aberta'},pulso={'R':((.35*math.sin(t*9),1,0),(0,0,1))} if ac>.5 else None);L=[penhasco_c(),q,cinza(t,(0,12,8),110,(24,28,20))];F=[]
    for i in range(5):
        for s_ in(-1,1): ho=ca+.10+.16*i;kk=rampa(w,ho,ho+.12);zz=3.0+6.4*i;L.append(put(lant((0,0,0),kk,t+i),(s_*5.4,0,zz),0,.85));(kk>.02 and i<4) and F.append((s_*4.6,3.0,zz+.8,(.85 if i else .45)*kk,(.54 if i else .28)*kk,.2*kk,6.5))
    wv=rampa(u,e('certo')+.05,e('certo')+.3);L.append(bota((-.4,YP+.1,-1.0),8,2.0,lado=26*math.sin(t*8.5)*wv,cano=14*wv,ponta=6));L+=[longe_c(),sol_c((3,YP+15,-120),20)]
    if no>0: L.append(poeirao((0,.1,5.8),no,44,3,.55,1.5,'#d8b898',.6))
    z=sm(w/(D-b));return tela(J_(*L),mix((.8,7.6,37.5),(.3,8.6,41.0),z),mix((0,7.0,0),(0,7.8,0),z),46,'cinzas_p',[*F,(-9,14,20,.8,.55,.42,20),(3,YP+7,9,.9,.62,.45,12)],t=t,ext=32,cen=(0,8,4),shake=.30*max(0,1-abs(no-.03)/.12))
# ---- 15. os dois na beira
BD=V(-2.35,0,-4.75);BB=V(2.0,.42,-4.35)
def sentado_b(t,k=0.,**a):
    """sentado na beira, balancando as pernas. k: inclina para olhar embaixo"""
    d=dict(sitp(t),bob=-3.28,spine=(4+26*k,0,0),head=(2+16*k,0,0),thighL=(-82,0,7),thighR=(-82,0,-7),shinL=(80+18*math.sin(t*3.1),0,0),shinR=(80-18*math.sin(t*3.1),0,0));d.update(a);return d
def s_na_beira(u,D,t):
    e=em_('na-beira');of=rampa(u,e('todo')-.45,e('todo')+.05);so=rampa(u,e('conhece')-.10,e('conhece')+.12);ag=math.sin(min(1,max(0,(u-e('truque'))/.62))*math.pi);ol=rampa(u,e('lá')-.10,e('olhar')+.35);br=e('brilho')-.02;z=sm(u/D);eye=mix((-2.2,7.2,15.0),(-.2,8.6,20.0),z);at=mix((-1.0,3.9,-4),(-.35,2.9,-3.6),z)
    L=[ruina_b()];lv=rampa(u,.0,.3)*(1-rampa(u,e('todo')-.5,e('todo')-.2));yh=-30*(1-ol)*(1-.55*lv)
    mg=mix(V(-.9,3.6,-2.2),V(.55,1.0,-4.6),of*so) if so>0 else mix(V(-1.7,3.1,-2.6),V(-.10,3.3,-2.6),of);mg=mix(mix(V(-1.7,3.1,-2.6),V(-.10,3.3,-2.6),of),V(.05,.95,-4.35),so);soltou=rampa(u,e('conhece')+.10,e('conhece')+.35)
    po=sentado_b(t,.95*ol);po['head']=tuple(V(*po['head'])+V(0,-yh,0));po['spine']=tuple(V(*po['spine'])+V(0,16*of*(1-soltou),0));hd=mix(no_tronco(po,mg+V(-.62,.5,0),BD,0),(1.35,4.0,1.3),soltou)
    q,_=dk(po,mixe(mixe(expr('sereno'),expr('feliz',ox=.12),rampa(u,e('todo')-.4,e('todo'))),expr('feliz',oy=-.08,olho=1.15,iris=1.2,pal=0),ol),tuple(BD),0,t,fala=False,sem=('sword',),wind=.12,hand=('L',tuple(hd)),maos={'L':'segurar' if soltou<.5 else 'solta'});L.append(q)
    L.append(put(tranqueira(0),mg,0,1.25));vp=max(0,min(1,u/.6))*(1-.0*ol);L.append(motes(t,12,tuple(mg+V(0,1.9,0)),(.7,1.9,.7),5,'#d8ccc4',.09,.9,.35,.2))
    pul_=max(0,math.sin((u-e('truque')-.6)*8))*0;L.append(bota(BB,-6,1.42,rot('y',-6)@rot('x',-6+30*ol),pv=(0,.1,0),cano=10*math.sin(t*2)*(1-ol)+34*ol,lado=-34*ag-8*of*(1-ag),ponta=12+13*math.sin(t*3.1+1.2)*(1-ol)))
    s_,F=isca(V(-.1,-1.5,.2),t,eye,.85+.5*max(0,1-abs(u-br-.15)/.35),1.5,t-u+br-1.25*4);f=pisca(t,t-u+br-1.25*4);L.append(s_)
    return tela(J_(*L),eye,at,43,'beira',[*luz_beira(t),*F,(0,.6,-1.2,1.5*f,.95*f,.32*f,7.),(-1,7,5,.75,.52,.45,12)],t=t,ext=24,cen=(0,2,-3))
# ---- 16. perdoou? E o brilho chama outra vez
def s_perdoou(u,D,t):
    e=em_('perdoou');a=e('escreve')-.16;b=e('ah')-.14;c=e('tem')-.20;OD=V(-.2,0,-5.9)
    if u>=c:   # o quadro do gancho, inclinando ate ficar igual ao primeiro
        tt=u-D;k=rampa(u,c+.05,e('brilhando')+.35);z=rampa(u,c,D-.25);bx=ponta_b(tt);q,F=cena_beira(u,tt,mix(.30,1.,k),None,mixe(expr('feliz'),expr('curioso'),rampa(u,D-.8,D-.1)),0.,(0,0,0),1.,[bx] if bx is not None else ());return tela(q,mix(CAMB[0]+V(1.2,-.6,2.6),CAMB[0],z),mix(CAMB[1]+V(.4,.9,0),CAMB[1],z),CAMB[2],'beira',F,t=tt,ext=26,cen=(-1,2,0))
    g=e('acabou')-.05;L=[ruina_b()];pv=rampa(u,g,g+.18)*(1-rampa(u,a-.30,a));gl=rampa(u,b+.08,b+.20);nota_=rampa(u,e('olha')-.06,e('olha')+.18);x1=e('perdoei')-.03;x2=e('não')+.05
    am=max(0,1-abs(u-e('perdoou')-.1)/.25);des=rampa(u,a+.02,a+.30)*(1-rampa(u,x1-.3,x1-.1));l1=rampa(u,x1-.05,x1+.15)*(1-rampa(u,x2-.15,x2));l2=rampa(u,x2,x2+.2)*(1-rampa(u,b-.15,b))
    po=dict(idle(t),head=(4*am+10*des+22*nota_,30*pv-32*l1+32*l2,9*rampa(u,e('perdoou')-.1,e('perdoou')+.1)*(1-pv)*(u<a)),spine=(6*des+12*nota_,8*pv,0))
    h=None;mm='solta';pp=None
    if pv>.02: h=('L',mix((1.7,3.8,.5),(1.9,5.6,2.0),pv));mm={'L':'apontar'}
    elif u<a: h=(('R',mix((-1.7,3.8,.5),(-2.3,5.4,1.5),rampa(u,.3,.6))),('L',mix((1.7,3.8,.5),(2.3,5.4,1.5),rampa(u,.3,.6)*(1-rampa(u,g-.3,g)))));mm='aberta';pp={'R':((-.5,.5,.6),(0,1,.2)),'L':((.5,.5,.6),(0,1,.2))}
    elif des>.02: h=('R',(-.9,4.5-.35*math.sin(u*11),2.5));mm={'R':'apontar'};pp={'R':((0,-1,.25),(-1,0,0),des)}
    fc=mixe(expr('curioso'),expr('ironico',ox=.10),pv);fc=mixe(fc,expr('feliz'),rampa(u,a,a+.3));fc=mixe(fc,mixe(expr('surpreso',oy=-.14),expr('feliz',oy=-.12,olho=1.15,iris=1.2,pal=0),rampa(u,e('ali',1)-.1,e('ali',1)+.3)),nota_)
    q,_=dk(po,fc,tuple(OD),0,t,fala=u<b+.02,wind=.15,hand=h,maos=mm,pulso=pp);L.append(q)
    sai=rampa(u,a-.1,a+.4)
    if sai<1: ino=u<g;tr=.10*math.sin(t*50)*pv;k3=pulinho(sai*2.999,1,.9) if sai>0 else(0,0,0);L.append(bota((4.3+tr+6*sai,k3[0],-5.0),-30+120*sai,1.45,lado=0,ponta=(18*max(0,math.sin(t*7)) if ino else 0),cano=(8*math.sin(t*2.4) if ino else -16*pv+k3[2]),amassa=.14*pv+k3[1]))
    for x,txt,xx,w_,s_ in((x1,'PERDOEI',-2.95,5.1,-1),(x2,'NÃO\nPERDOEI',2.95,5.1,1)):
        y=u-x
        if y>-.20: sw=s_*10*math.exp(-2.6*max(0,y))*math.cos(8.5*max(0,y)) if y>0 else 0;dy=9*(1-min(1,max(0,(y+.20)/.20)))**2;sb=11*rampa(u,b+.35,b+.95);L.append(put(placa_m(txt,w_,2.1 if s_<0 else 3.5,'#a06c40' if s_<0 else '#8a4438','#fff2cf',1.35,1.5,.25),(xx,15.5+dy+sb,-3.6),0,1.,rot('z',sw)))
    z=rampa(u,a-.3,a+.3);y_=rampa(u,b,b+.6);eye=mix(mix((.6,6.8,15.5),(.2,7.2,21.5),z),(.3,8.6,17.0),y_);at=mix(mix((.6,5.4,-5),(0,6.9,-5),z),(0,4.4,-4),y_);s2,F=isca(V(.1,-.6,.6),t,eye,gl,1.7,t-u+b+.08);L.append(s2);f=pisca(t,t-u+b+.08)*gl
    return tela(J_(*L),eye,at,45,'beira',[*luz_beira(t),*F,(0,8,7,.95,.70,.55,15),(0,1.6,-2.2,2.3*f,1.45*f,.48*f,7)],t=t,ext=24,cen=(0,3,-3),shake=.14*sum(max(0,1-abs(u-x-.02)/.1) for x in(x1,x2)))
def ponta_b(tt):
    """a ponta da bota na lateral: entra no ultimo segundo do video e recua nos primeiros decimos, para tomar impulso"""
    k=rampa(tt,-1.15,-.70)-rampa(tt,.02,.42)
    return bota(PB-DIR*(9.6-4.1*k)+V(0,0,0),YB,1.55,ponta=16*max(0,math.sin(tt*9))) if k>.01 else None
SC={'bota':s_bota,'receita':s_receita,'nome-dele':s_nome_dele,'robo-medroso':s_robo_medroso,'duas-setas':s_duas_setas,'confiavel':s_confiavel,'carimbo':s_carimbo,'aranha-de-bota':s_aranha,'armadura-roubada':s_armadura,'bandeira':s_bandeira,'sem-carimbo':s_sem_carimbo,
 'sombra-da-bota':s_sombra,'sem-memoria':s_sem_memoria,'ultimo-chute':s_ultimo,'na-beira':s_na_beira,'perdoou':s_perdoou}
EMO={'bota':'surpreso ironico ironico','receita':'serio curioso serio feliz','nome-dele':'curioso ironico surpreso','robo-medroso':'determinado surpreso ironico','duas-setas':'feliz serio serio','confiavel':'serio bravo bravo serio','carimbo':'serio curioso ironico','aranha-de-bota':'feliz surpreso medo','armadura-roubada':'curioso','bandeira':'determinado sereno','sem-carimbo':'curioso surpreso','sombra-da-bota':'feliz surpreso serio curioso','sem-memoria':'curioso medo feliz','ultimo-chute':'curioso sereno feliz','na-beira':'sereno feliz','perdoou':'curioso ironico feliz surpreso curioso'}
CLARO=(255,240,214)
def titulos(a,name,u,D,t):
    if name=='bota' and HIT-.02<=u<2.15: return np.clip(bate(a.astype(np.float32),'DE NOVO?!',330,150,u-HIT+.02,(255,206,92),1-rampa(u,1.98,2.14)),0,255).astype(np.uint8)
    return a
DESC={
 'bota':'O Donecker já está inclinado na beira do buraco, com o brilho no rosto. A bota entra pela lateral e acerta, DE NOVO?! bate gigante, ele cai por cima da câmera, atravessa cinco mundos, um dentro do outro, e chega ao fundo sentado, de braços cruzados, ao lado de cinco riscos na parede. Um brilho pisca no canto, e ele olha.',
 'receita':'A pegadinha passo a passo: de cima, como um mapa, com a bota na ponta do pé atrás dele; do outro lado do buraco, com a luva fazendo sinal de vem; e de lado, em câmera lenta, a bota se alongando antes do chute.',
 'nome-dele':'A ficha: a bota de frente, com a placa PATCHES pendurada. O calendário corre para trás até 2008, e ela cresce, peça por peça, até virar o pé de um robô.',
 'robo-medroso':'O Donecker entre prédios quebrados. Um tiro leva o chapéu, que volta girando para a cabeça. Lá longe, só o cano e o pé do robô para fora do prédio. Ele dá um passo, e o robô ergue a bandeirinha e vai embora de fininho.',
 'duas-setas':'Um castelo em corte, com duas setas TESOURO iguais. Na primeira o chão abre e a luva fica com a mochila. Na segunda, também, e o chapéu dele fica no ar mais um instante.',
 'confiavel':'No escuro só existe a luz da lanterna. A bota entra nela, usa a placa CONFIÁVEL, faz uma reverência, sai, e volta por trás para o chute. Corta: ela abre a lojinha, e o Donecker, todo enfaixado, faz a conta.',
 'carimbo':'A bota passa atrás dele sem ser vista. Na parede iluminada, a sombra do diretor tira a bota da gaveta. Depois a lista: cada jogo ganha o carimbo da bota, com o mesmo sininho do brilho.',
 'aranha-de-bota':'Oito patas saem da janela, cada uma calçada com uma bota surrada. Ele acena, a cabeça só aparece como sombra, e o aceno dele fica no ar.',
 'armadura-roubada':'O cavaleiro de armadura redonda faz pose, e a câmera desce: ele usa duas botas surradas. No poço, uma mão pelada pede ajuda e puxa o balde para se cobrir.',
 'bandeira':'A bota ataca, ele apara. Quando ele levanta a espada, sai de dentro do cano uma bandeirinha branca que treme.',
 'sem-carimbo':'Três caixas na estante, e só duas com carimbo. Ele puxa a do meio, olha pelo vão, e vê a sombra da cadeira do diretor, vazia, com a caneta rolando na mesa.',
 'sombra-da-bota':'Quatro peças de quebra-cabeça se encaixam. A sombra do diretor acena, aponta o brilho e chuta com a sombra da bota. A sombra da bota vira a dele, a placa SÓ TEORIA DE FÃ cai, e no fim ele fica no meio de todas as armadilhas, com a sombra enorme de caneta na mão.',
 'sem-memoria':'A cena `nome` com a bota nas mãos do encapuzado: a cor volta e some. Depois, um cavaleiro de elmo fechado, com a bota no pé, estende a mão para o Donecker dentro do buraco, e ajuda mesmo.',
 'ultimo-chute':'Pôr do sol de cinzas. Ele já sabe, fecha os olhos e abre os braços. A bota encosta duas vezes nas costas dele e empurra. Ele cai em pé num caminho que se acende, e ela dá tchau lá de cima.',
 'na-beira':'Os dois sentados na beira, balançando os pés. Ele oferece a caneca, a bota agradece com uma reverência, e os dois se inclinam juntos para o brilho.',
 'perdoou':'Ele pergunta, com a bota tremendo do lado. As placas PERDOEI e NÃO PERDOEI caem, o brilho pisca no rodapé, ele se inclina, e a ponta da bota aparece na lateral: emenda no gancho.'}
MOMENTO={
 'bota':dict(outros='corte: o fundo do buraco',cinco='os cinco riscos se acendem',nunca='o brilho pisca',jogos='os cinco riscos acesos',você='ele volta a olhar para a câmera'),
 'receita':dict(você='corte: do outro lado do buraco',brilho='o brilho aparece',do='a luva entra chamando',você_1='corte: de lado, em câmera lenta',bota='a bota vem',buraco='ele olha para baixo, e a bota passa atrás',embaixo='ele inclina a cabeça',sujeito='ele olha para a luva',diz='volta a olhar para o brilho',pode='a luva aponta para o buraco',olhar='os olhos dele brilham',amigo='ele se inclina'),
 'nome-dele':dict(patches='a placa cai',apronta='corte: o calendário',oito='2008',só='corte: a bota cresce',robô='os olhos do robô acendem',começo='a bota cresce',ele_1='cresce mais',pilotava='vira a perna do robô'),
 'robo-medroso':dict(atirava='o tiro leva o chapéu',lá='corte: lá longe',se='ele dá um passo',desistia='corte: a bandeirinha',embora='o robô vai embora',longe='a câmera termina de chegar perto',escondido='o robô se encolhe atrás do prédio',apertava='o robô aparece tremendo'),
 'duas-setas':dict(sem='o primeiro chão abre',ele='ele pula para fora',mortais='o segundo chão abre',cair='o chapéu cai',mesmo='a luva abre a mochila',leva='ele acha a segunda seta',duas='vira para a seta',olho='a luva espera pelo chapéu'),
 'confiavel':dict(patches='a bota entra na luz',confiável_1='a placa e a reverência',chuta='o chute',depois='corte: a lojinha',confiável='a bota faz a reverência',ele='a bota sai da luz',abre='a luva põe a bota no balcão',lojinha='a placa cai',vende='a câmera chega perto da etiqueta',nada='ele olha para a câmera'),
 'carimbo':dict(o='corte: a sombra',gosta='a bota sai da gaveta',decidiu='corte: a lista',tudo='carimbo 1',fizer='carimbo 2',frente='carimbo 3',patches='carimbo 4',volta='a bota pousa na mesa',personagens='a bota dá pulinhos',favoritos='a sombra faz carinho na bota'),
 'aranha-de-bota':dict(aranha='as patas saem da janela',ninguém='corte: o rosto dele',virou='a janela abre'),
 'armadura-roubada':dict(cavaleiro='corte: a pose',deixou='a câmera vai para o poço',pelado='a mão puxa o balde',fundo='corte: os dois',roubou='corte: as botas embaixo da armadura',gente='a armadura faz uma reverência',coitado='a mão sai do poço',poço='ele olha para a armadura, que assobia'),
 'bandeira':dict(ataca='o golpe',quando='ele levanta a espada',implora='corte: a bandeirinha',perdendo='a bota recua',perdão='ele abaixa a espada'),
 'sem-carimbo':dict(três='carimbo',segundo='corte: ele puxa a caixa',foi='corte: a cadeira vazia',não='a luz baixa',souls='o segundo carimbo',faltou='a câmera chega na caixa do meio',sabe='ele vira a caixa',quê='ele olha para cima',miyazaki='só o som: a caneta cai'),
 'sombra-da-bota':dict(peças='o quebra-cabeça se encaixa',um='corte: a sombra acena',mostra='o brilho aparece',joga='o chute',será='corte: a sombra da bota',próprio='a sombra vira a dele',teoria='a placa cai',mas='corte: a masmorra',colocou='o machado',todas='os espinhos',outras='as flechas',armadilhas='a pedra',que='ele se vira',só='ele sai do buraco para ver',quem='a sombra enorme se acende'),
 'sem-memoria':dict(em='a cor volta',perde='a cor some',vira='corte: o cavaleiro',quem='corte: a mão estendida',ajuda='ele puxa',não='ele coça o elmo'),
 'ultimo-chute':dict(só='corte: de lado',joga='o empurrão',caminho='corte: ele cai em pé',certo='as lanternas se acendem'),
 'na-beira':dict(conhece='a caneca chega',truque='a reverência',olhar='os dois se inclinam',brilho='o brilho pisca',todo='ele oferece a caneca',lá='começam a se inclinar'),
 'perdoou':dict(acabou='ele aponta para a bota',escreve='aponta para baixo',perdoei='a primeira placa',não='a segunda placa',ah='o brilho pisca',tem='corte: o quadro do gancho',perdoou='ele abre os braços',olha='ele percebe o brilho',ali_1='o rosto dele se abre',brilhando='ele termina de se inclinar')}
def _ev_bota(d):
    e=em_('bota');c=e('outros')-.10;og=e('nunca')+.10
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
    e=em_('aranha-de-bota');ar=e('aranha')-.06
    return [('3d/grilos',0,.22,2.6),('3d/porta',e('virou')-.10,.45,.6),('3d/toc',e('virou')-.05,.80),('riser',ar-.55,.32,.6)]+[('3d/bota_pisa',ar+.08+.07*i,.62) for i in range(8)]+[('3d/passo_gigante',ar+.50,.55,1.4),('3d/rosnado',ar+.75,.26,1.1),('whoosh',e('ninguém')-.20,.35),('3d/duvida',e('ninguém')+.35,.40)]+[('3d/bota_pisa',e('ninguém')+.5+.28*i,.35) for i in range(3)]
def _ev_armadura(d):
    e=em_('armadura-roubada')
    return [('3d/lata',.05,.30,.9),('3d/pe_descalco',.40,.30),('3d/chave',e('roubou')-.05,.38,.8),('3d/lata',e('cavaleiro')-.08,.50,1.),('3d/fanfarra',e('cavaleiro')+.05,.42),('3d/lata_treme',e('gente')-.02,.30,.5),('whoosh',e('deixou')-.12,.40),('3d/batida',e('coitado')-.10,.50),('3d/catraca',e('pelado')+.10,.55,.6),('3d/tomba',e('pelado')+.42,.30,.8),('3d/assobio',e('fundo')-.08,.60,1.7),('3d/duvida',e('poço')+.42,.30)]
def _ev_bandeira(d):
    e=em_('bandeira');h=e('ataca')+.10
    return [('3d/sobe',0,.20,1.4),('3d/bota_pisa',.30,.50),('3d/bota_pisa',.72,.60),('whoosh',h-.20,.55),('impact',h,.80),('blade',h,.70),('3d/ricochete',h+.02,.25,.8),('blade',e('quando')+.05,.45),('riser',e('perdendo')-.35,.28,.9),('3d/confete_murcho',e('implora')-.12,.75,.5),('3d/petalas_',e('implora')+.02,.40,1.1),('3d/lata_treme',e('perdão')-.05,.22,.7),('3d/koto_triste',e('perdão')-.10,.22,1.4)]
def _ev_sem(d):
    e=em_('sem-carimbo');a=e('segundo')-.16;b=e('foi')-.34;nd=e('não')-.05
    return [x for h in(e('três')-.02,e('souls')+.02) for x in(('3d/carimbo',h,.95),('3d/sininho',h+.05,.42,1.3))]+[('3d/duvida',e('faltou')-.02,.42),('3d/arrasta',a+.08,.55,.45),('3d/pagina',e('sabe')-.05,.40),('3d/tique',e('quê')-.08,.40),('whoosh',b,.28),('3d/porta',b+.10,.20,1.1),('3d/toc',e('miyazaki')-.45,.22),('3d/desliga',nd,.70),('3d/grilos',nd+.25,.24)]
def _ev_sombra(d):
    e=em_('sombra-da-bota');j=e('joga')+.06;pr=e('próprio')-.05;te=e('teoria')-.04;h=[e('colocou')+.05,e('todas')+.05,e('outras'),e('armadilhas')+.12]
    return [('3d/petalas_',.05,.35,1.1),('3d/toc',e('peças'),1.),('3d/monta',e('peças'),.40,.5),('3d/liga',e('um')-.10,.45,.9),('3d/sininho',e('mostra')-.02,.66),('3d/pe_descalco',e('mostra')+.40,.40),('3d/pe_descalco',e('mostra')+.66,.40),('whoosh',j-.22,.55),('impact',j,1.05),('3d/batida',j,.75),('3d/tomba',j+.60,.55,1.),('3d/liga',e('será')-.16,.40,.9),('3d/bota_pisa',e('será')+.10,.45),('3d/fumaca_',pr-.08,.55,.7),('3d/golpe_luz',pr+.10,.36,1.1),
        ('3d/pe_descalco',e('só')-.15,.35),('3d/corrente',te-.05,.35,.6),('3d/toc',te,.90),('3d/desliga',e('mas')-.14,.50),('3d/liga',e('quem')-.12,.50,.8),('whoosh',h[0]-.25,.55),('blade',h[0]-.02,.40),('whoosh',h[0]+.62,.40),('blade',h[1],.80),('3d/monta',h[1],.40,.4)]+[('3d/flecha',h[2]-.14+x,.55,.8) for x in(0,.12,.24)]+[('3d/batida',h[3],1.),('3d/passo_gigante',h[3],.75),('impact',h[3],.60),('3d/pedra_cai',h[3]+.25,.35,1.1)]
def _ev_memoria(d):
    e=em_('sem-memoria');aj=e('ajuda')
    return [('3d/vento',0,.20,7.5),('3d/bota_pisa',.55,.30),('3d/cura',e('em')-.45,.20,1.5),('3d/sobe',e('em')-.30,.18,1.2),('3d/apaga',e('perde')-.24,.34),('3d/lata',e('vira')-.10,.28,.7),('3d/bota_pisa',e('vira')+.12,.45),('3d/lata_treme',e('não')-.3,.22,.6),('whoosh',e('quem')-.10,.20),('3d/tique',aj-.02,.45),('whoosh',aj+.10,.40),('3d/pe_descalco',aj+.64,.65),('3d/lata',aj+.60,.18,.5),('3d/cura',aj+.45,.26,1.2)]
def _ev_ultimo(d):
    e=em_('ultimo-chute');a=e('só')-.10;pu=e('joga')+.02;b=pu+.36;ld=b+.42
    return [('3d/vento',0,.50,5.)]+[('3d/bota_pisa',.35+(a-.45)*(i+1)/3,.42) for i in range(3)]+[('3d/petalas_',a+.24,.30,.4),('3d/petalas_',a+.64,.30,.4),('whoosh',pu-.04,.42),('3d/batida',ld,.75),('3d/pe_descalco',ld,.60)]+[('3d/toc',ld+.10+.16*i,.22) for i in range(5)]+[('3d/luz_desce',ld+.05,.50,2.),('3d/cura',ld+.25,.35,1.7)]
def _ev_beira(d):
    e=em_('na-beira');return [('3d/vento',0,.18,6.5),('3d/toc',e('conhece')+.10,.50),('3d/arrasta',e('todo')-.35,.16,.4),('3d/bota_pisa',e('truque')+.10,.50),('3d/petalas_',e('olhar')-.05,.24,.5),('3d/sininho',e('brilho')-.02,.66)]
def _ev_perdoou(d):
    e=em_('perdoou');return [('3d/lata_treme',e('acabou')-.02,.30,.9),('whoosh',e('acabou')-.08,.24)]+[('3d/bota_pisa',e('escreve')-.22+.15*i,.45) for i in range(3)]+[('3d/toc',e('escreve')+.05,.30),('3d/corrente',e('perdoei')-.10,.30,.5),('3d/toc',e('perdoei')-.03,1.),('3d/corrente',e('não')-.02,.30,.5),('3d/toc',e('não')+.05,1.),('3d/sininho',e('ah')-.06,.70),('3d/duvida',e('olha')+.05,.26,.5),('3d/sininho',e('tem')-.15,.50),('3d/bota_pisa',d-1.02,.55),('3d/sininho',d-1.25,.35)]
EV={'bota':_ev_bota,'receita':_ev_receita,'nome-dele':_ev_nome,'robo-medroso':_ev_robo,'duas-setas':_ev_setas,'confiavel':_ev_confiavel,'carimbo':_ev_carimbo,'aranha-de-bota':_ev_aranha,'armadura-roubada':_ev_armadura,'bandeira':_ev_bandeira,'sem-carimbo':_ev_sem,'sombra-da-bota':_ev_sombra,'sem-memoria':_ev_memoria,'ultimo-chute':_ev_ultimo,'na-beira':_ev_beira,'perdoou':_ev_perdoou}
CORTE=.3
def curvas(S,tot):
    """a trilha se cala logo antes de cada chute; na virada da bota sem memoria ate a beira, so o piano"""
    a=lambda c,*k:S[c][0]+em(c,*k);f=lambda c:S[c][0];z=lambda c:sum(S[c]);mudo=lambda h,v,w:[(h-.30,v),(h-.10,.02),(h+.05,.02),(h+.35,w)]
    tr=[(0,.40),(HIT-.25,.40),(HIT-.08,.05),(HIT+.02,.62),(3.4,.70),(3.55,.16),(z('bota'),.18),(a('receita','brilho'),.22),(a('receita','bota')-.3,.30),(z('receita')-.12,.04),(f('nome-dele')+.2,.20),(a('nome-dele','oito'),.36),(a('nome-dele','pilotava'),.44),(z('nome-dele'),.24),*mudo(a('robo-medroso','atirava')+.02,.26,.34),(a('robo-medroso','lá'),.18),(z('robo-medroso'),.16)]
    tr+=[(f('duas-setas')+.3,.22),*mudo(a('duas-setas','sem'),.24,.10),(a('duas-setas','ele')-.3,.22),*mudo(a('duas-setas','mortais'),.24,.06),(z('duas-setas'),.08),(f('confiavel')+.5,.10),(a('confiavel','confiável',1),.14),*mudo(a('confiavel','chuta')+.18,.14,.14),(a('confiavel','depois'),.24),(a('confiavel','nada'),.12),(z('confiavel'),.10),(f('carimbo')+.4,.14),(a('carimbo','o'),.20),(a('carimbo','decidiu'),.26),(z('carimbo'),.32),(f('aranha-de-bota')+.3,.12),(a('aranha-de-bota','aranha')-.1,.10),(a('aranha-de-bota','aranha')+.1,.52),(a('aranha-de-bota','ninguém')-.2,.38),(z('aranha-de-bota'),.08)]
    tr+=[(f('armadura-roubada')+.4,.20),(a('armadura-roubada','deixou'),.24),(z('armadura-roubada'),.10),(f('bandeira')+.2,.36),(a('bandeira','ataca'),.46),(a('bandeira','implora')-.25,.42),(a('bandeira','implora')-.08,.03),(z('bandeira'),.05),(f('sem-carimbo')+.3,.18),(a('sem-carimbo','foi'),.16),(a('sem-carimbo','não')-.05,.14),(a('sem-carimbo','não')+.05,.0),(f('sombra-da-bota'),.05),(a('sombra-da-bota','peças'),.24),(a('sombra-da-bota','mostra'),.18),*mudo(a('sombra-da-bota','joga')+.06,.20,.30),(a('sombra-da-bota','será'),.16),(a('sombra-da-bota','próprio'),.34),(a('sombra-da-bota','teoria')-.1,.24),(a('sombra-da-bota','teoria')+.1,.05),(a('sombra-da-bota','mas'),.08),(a('sombra-da-bota','quem'),.40),(a('sombra-da-bota','armadilhas')+.12,.62),(z('sombra-da-bota')-.1,.10),(f('sem-memoria')+.6,.0),(z('na-beira')-.1,.0)]
    tr+=[(f('perdoou')+.5,.16),(a('perdoou','ah')-.2,.20),(a('perdoou','ah'),.08),(a('perdoou','tem'),.24),(tot-.04,.40)]
    fo=[(0,0),(a('sem-memoria','em')-.5,0),(a('sem-memoria','em'),.30),(a('sem-memoria','perde')-.2,.30),(a('sem-memoria','perde'),0),(tot,0)]
    return sorted(tr,key=lambda p:p[0]),fo,[(f('sem-memoria')+.3,f('sem-memoria')+14.6,.36),(f('ultimo-chute')+S['ultimo-chute'][1]-.15,z('na-beira')+.4,.44)],.03
