"""Composicoes da thumb de "Ela venceu Elden Ring com a mente", com os modelos do video. Quem gera e gera.py
A jogadora e pessoa real: so a sombra dela, sem rosto e sem nome."""
from cine import *
from moderno import touca_don,touca_em,sombra_dela,meio_controle,papel_fake,lona,lampadas,gota_suor,_bolso,NB,CABECA
from bichos import grilo
from gigantes import desmonta
CHAPA=(.34,.07,.35,0)
def com_touca(W,k,t=.7,grupo=0): return peca(touca_don(W,k,t),grupo=grupo)
def testa(W): return ponto(W,'head',(0,8.75,1.7))
def cine(f):
    """o chefe gigante do video se despedaca atras dele, que mostra as maos vazias; o controle ja se partiu"""
    t=.7;D,W=donecker_t({'spine':(-3,4,0),'head':(-5,-6,5),'thighL':(-6,0,9),'thighR':(-4,0,-9)},expr('confiante',ox=-.03,oy=.02,sorr=.85),t=t,wind=1.3,back=.8,hand=(('R',(-2.35,6.7,1.7)),('L',(2.35,6.5,1.7))),maos='aberta',pulso={'R':((-.25,1,.15),(.1,-.1,1)),'L':((.25,1,.15),(-.1,-.1,1))})
    a=rosto_de(W);p=testa(W);o=V(.3,24.,-16.);P=desmonta(put(giant(t,100),(o[0],-9.8,o[2]),180,1.),.05,3,1.6,-60,(0,1,2));P=(P[0],np.where(P[2][:,None]>0,P[1],P[1]*.55),P[2]);E=esquema('epico',a,1,'#ff8a34');E['luzes'][0]=_l_(a,8.5,3.5,5.5,'#ffd9a0',3.0,8,1.3);E['luzes']+=[(o[0]-7,o[1]-5,o[2]+11,.9,.5,.3,14,2.),(o[0]+11,o[1]+5,o[2]-3,2.2,3.0,7.0,14,2.),(o[0]-11,o[1]+4,o[2]-3,7.0,2.8,.9,14,2.)]
    q=dict(shorts=plano((.1,9.1,0),'baixo',4,dist=14.0,alt=-4.6,fov=57,gira=-3),tiktok=plano((.1,9.0,0),'baixo',-9,dist=13.6,alt=-4.2,fov=61,gira=4))[f];y=dict(shorts=(1470,1652,1.),tiktok=(1420,1572,.86))[f]
    C=[peca(put(meio_controle(s),V(s*3.45,9.0+.25*s,.3),0,1.05,eul(70,s*16,s*34)),grupo=1,mat=(.42,.05,0,0)) for s in(-1,1)]
    def pos(R): return revela(R,1.02,.6,('#241c44',22,75,.8),feixes(R,p,.36,'#ffc45a',15,.62,6,(0,1))*(1-R['mask'][...,:1]),centro=(.5,.42),tinta=('#7a80b4','#ffe2b4',.2))
    return dict(pecas=[D,com_touca(W,.75),peca(P,30,grupo=2,mat=CHAPA),*C,peca(burst(o+V(-1,-11,4),.17,70,'#ffb850',4,60,.34,.9),0),peca(motes(t,60,(0,9,1),(12,14,9),4,'#ffb04a',.055,1.4,5.),0)],cam=q,luz=E,fundo=((.10,.04,.05),(.014,.016,.06),1.1),foco=a+V(0,-.4,.6),abertura=.13,revela=pos,rostos=[rosto_caixa(W)],objetos={'chefe':o},
        textos=lambda im,R:_txt(im,R,dict(shorts=236,tiktok=332)[f],('SEM BOTÃO',540,y[0],1000,215*y[2]),('CHEFE *CAIU*',540,y[1],80*y[2])))
def drama(f):
    """a sombra dela contra a parede acesa, a touca cheia de luz, e papeis de FAKE grudados em volta"""
    t=.6;q,I_=sombra_dela(t,idle(t,head=(3,0,-5),spine=(0,0,0)),(0,0,0),0,None,1.,'#07060b',hand=(('R',(-2.15,7.75,.9)),('L',(1.55,4.45,.55))),maos={'R':'dois','L':'punho'},pulso={'R':((.62,.78,.05),(.75,-.6,.2))});W=I_['W'];g=I_['g'];A,b=W['head'];c=g(A@CABECA+b);T=touca_em(W,1.35,t,g,1.16);E=esquema('misterio',c,1,'#ff9a3c');E['luzes']=[_l_(c,-6,4,-4,'#ffb050',9,7),_l_(c,6,3,-4,'#ff8a3a',9,7),(0,14,6,1.5,1.1,.7,14,2.)]
    r=np.random.default_rng(7);L=[]
    for i,(x,y_) in enumerate([(-3.5,12.0),(3.6,12.3),(-4.3,9.2),(4.5,9.9),(-3.6,4.7),(3.9,5.0),(4.6,7.4),(-4.7,6.9)]): u=put(papel_fake(),(x,y_,-2.6+.06*i),0,.60,rot('z',r.uniform(-24,24)));L.append((u[0],u[1]*.62,u[2]*0))
    q_=dict(shorts=plano(c+V(0,-1.6,0),'close',0,dist=12.5,alt=.2,fov=46,gira=-3),tiktok=plano(c+V(0,-1.5,0),'close',10,dist=12.0,alt=.2,fov=52,gira=3))[f];y=dict(shorts=(1440,1648,1.),tiktok=(1392,1570,.86))[f]
    def pos(R): return revela(R,1.0,.75,None,feixes(R,c+V(0,.6,0),.34,'#ffb24a',13,.7,9,(0,))*(1-R['mask'][...,:1]),vinheta=.62,centro=(.5,.40))
    return dict(pecas=[peca(q,grupo=0,mat=(.75,.03,0,0)),peca(T,grupo=0),peca(join(*L),0,grupo=1,mat=(.8,.02,0,0))],cam=q_,luz=E,fundo=((.62,.20,.035),(.26,.055,.02),1.1),foco=c,abertura=.08,revela=pos,rostos=[],objetos={'touca':c+V(0,.6,1.2)},
        textos=lambda im,R:_txt(im,R,dict(shorts=236,tiktok=332)[f],('FAKE?',540,y[0],960,300*y[2]),('ELA *EXPLICOU*',540,y[1],78*y[2])))
def _l_(a,dx,dy,dz,c,k,al,tam=1.): c=srgb(c);c=c/c.max()*k;return (a[0]+dx,a[1]+dy,a[2]+dz,*c,al,tam)
def humor(f):
    """o grilo de cartola pula do lado dele, que olha de canto de olho sem acreditar"""
    t=.7;D,W=donecker_t({'spine':(2,6,0),'head':(2,14,-6)},expr('vazio',ox=.16,oy=.01,pal=.34,iris=.85,altR=.10,sorr=-.45),(-1.75,0,0),0,t=t,wind=.2,hand=(('R',(-1.7,5.0,1.2)),('L',(1.5,4.9,1.5))),maos='solta')
    a=rosto_de(W);go=V(2.25,2.75,1.0);G_=grilo(t,go,-20,1.0,1.,10,(-4,-4,9));gc=go+V(0,4.7,1.);E=esquema('humor',a+V(1.5,0,0),1);E['luzes']=[(x,y,z,.62*r,.60*g,.58*b,al,tm) for x,y,z,r,g,b,al,tm in E['luzes']]+[(-6,13,-9,.55,.36,.21,16,2.),(8,12,-9,.55,.35,.20,16,2.)]
    q=dict(shorts=plano((.20,7.6,0),'medio',2,dist=15.9,alt=.2,fov=49,gira=-4),tiktok=plano((.35,7.5,0),'medio',-6,dist=14.8,alt=.6,fov=54,gira=4))[f];y=dict(shorts=(1470,1652,1.),tiktok=(1420,1572,.84))[f]
    def pos(R): return revela(R,.95,.4,None,None,sat=1.18,vinheta=.5,centro=(.5,.42))
    return dict(pecas=[D,com_touca(W,1.1),peca(G_[:3],grupo=1,mat=(.45,.05,0,.3)),peca(put(lona(),(0,-3,2),0,.55),0,mat=(.8,.02,0,0)),peca(put(lampadas(t,1.),(0,0,0),0,.6),0)],cam=q,luz=E,fundo=((.10,.03,.02),(.10,.03,.02),.5),foco=a+V(.5,0,.8),abertura=.15,revela=pos,rostos=[rosto_caixa(W)],objetos={'grilo':gc},
        textos=lambda im,R:_txt(im,R,dict(shorts=236,tiktok=332)[f],('GRILO?!',540,y[0],980,235*y[2]),('VIROU *ATAQUE*',540,y[1],80*y[2])))
def relogio11(r=5.):
    """o relogio de bolso do video marcando onze horas"""
    m=M()
    for g,l,w,z in((30,.70,.12,.45),(0,.86,.075,.60)): R=rot('z',g);box(m,R@V(0,l*r/2,z),(w*r,l*r,.14),'x',srgb('#2b2124'),R,(.45,1))
    lathe(m,[(0,.08*r),(.9,.06*r)],'x',srgb('#c8281e'),(0,0,.1),rot('x',90),seg=16);b=_bolso(r);return join((b[0],b[1]*.74,b[2]*.16),static(m))
def minimo(f):
    """so ele, acabado, na frente de um relogio enorme que marca onze horas; a touca ja quase sem luz"""
    t=.5;D,W=donecker_t({'spine':(10,0,3),'head':(4,0,-9)},expr('vazio',pal=.56,oy=-.03,iris=.8,sorr=-.7,larg=.8),(0,-.3,0),0,t=t,wind=.05,hand=(('R',(-1.35,4.3,1.0)),('L',(1.35,4.2,1.0))),maos='solta')
    a=rosto_de(W);k=np.array([1.2,.0,1.,.1,.0,.9,0,0,0]);E=esquema('limpo',a,1,'#ffb050');E['luzes']+=[(-5,13,3,2.2,1.7,1.1,9,2.),(5,13,3,2.2,1.7,1.1,9,2.)];c=V(0,10.3,-3.2)
    S=[peca(put(gota_suor(s,.15),p),grupo=0,mat=(.12,.10,0,0)) for s,p in((.62,ponto(W,'head',(1.75,8.2,1.5))),(.46,ponto(W,'head',(-1.8,7.5,1.5))))]
    q=dict(shorts=plano((0,8.3,0),'medio',0,dist=16.0,alt=-.6,fov=47),tiktok=plano((0,8.2,0),'medio',7,dist=15.4,alt=-.4,fov=52,gira=-3))[f];y=dict(shorts=(1470,1652,1.),tiktok=(1420,1572,.86))[f]
    def pos(R): return revela(R,1.0,.4,None,feixes(R,c,.16,'#ff7a30',14,.9,3,(0,1)),vinheta=.55,centro=(.5,.42))
    return dict(pecas=[D,com_touca(W,k,t),*S,peca(put(relogio11(4.7),c),30,grupo=1,mat=(.55,.05,.1,0))],cam=q,luz=E,fundo=((.20,.016,.020),(.10,.008,.014),1.4),foco=a,abertura=.05,revela=pos,rostos=[rosto_caixa(W)],objetos={'touca':testa(W)},
        textos=lambda im,R:_txt(im,R,dict(shorts=236,tiktok=332)[f],('11 HORAS',540,y[0],1000,235*y[2]),('UM *GOLPE* SÓ',540,y[1],84*y[2])))
def _txt(im,R,n,pal,fita):
    c={};im,c['nome']=palavra(im,'ELDEN RING',540,n,800,92,st=7,fundo=8,c0='#ffedc0',c1='#ffb347',cor_fundo='#5a1a08');im,c['palavra']=palavra(im,*pal,R=R);im,c['fita']=etiqueta(im,*fita[:3],mx=fita[3]);return im,c
ESTILOS=dict(cine=cine,drama=drama,humor=humor,minimo=minimo)
