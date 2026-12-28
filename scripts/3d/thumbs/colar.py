"""Composicoes da thumb de "O item de Dark Souls que enganou todo mundo por 1 ano". Quem gera e gera.py"""
from cine import *
from pistas import colar as colar_,_pingente,elos,confetinho,quadro_pistas
OURO_=(.20,.14,.80,0)
def joia(mao,p,s=1.,giro=0,grupo=1,R=None,larg=.10,pedra=1.6):
    """o colar do video, em metal que reflete; so a pedra do meio brilha"""
    q=colar_(mao,p,giro,s,1.,R,larg=larg);n=len(_pingente()[2]);C=q[1].copy();C[:n]=_pingente()[1];C=np.clip(C*1.15,0,1);return peca((q[0],C,np.zeros(len(C))),grupo=grupo,mat=OURO_)
def ruina(): return peca(RUIN,0,mat=(.8,.03,0,0))
def chao(cor='#4a434c'): return peca(static(ground(cor,70,40,8,.2,6)),0,mat=(.75,.03,0,0))
def cine(f):
    """de baixo para cima: ele ergue o colar contra a noite, e a luz sai dele"""
    m=V(-2.45,8.0,1.5);D,W=donecker_t({'spine':(-6,-6,2),'head':(-10,-12,-6)},expr('surpreso',ox=-.13,oy=.10,ab=.40),t=.9,wind=1.5,back=.9,hand=(('R',m),('L',(1.25,4.9,1.9))),maos={'R':'segurar','L':'garra'},pulso={'R':((.25,.9,.35),(.55,-.1,.85)),'L':((-.1,.55,1),(-.2,-.5,.9))})
    h=palma(W,'R',.1,.25,.1)[0];p=h+V(-.15,-2.30,1.35);J=joia(h,p,1.35,8);a=rosto_de(W);E=esquema('epico',a,-1);E['luzes'].append((*(p+V(.1,-.1,1.2)),1.0,.58,.2,2.4,.35))
    q=dict(shorts=plano((-.55,6.6,0),'baixo',-6,gira=-4,dist=12.4,alt=-4.2,fov=50),tiktok=plano((-.75,6.75,0),'baixo',-14,gira=-6,dist=11.6,alt=-3.6,fov=54))[f]
    fa=peca(motes(1.3,70,(0,7,2),(9,12,9),4,'#ffb04a',.055,1.4,5.),0)
    def pos(R): return revela(R,1.05,.6,('#2a2140',16,70,.75),feixes(R,p,.42,'#ffb84e',17,.60,5,(0,)),centro=(.42,.42),tinta=('#7a86b4','#ffe2b4',.22))
    y=dict(shorts=(1440,1640,1.),tiktok=(1390,1566,.92))[f]
    return dict(pecas=[D,J,ruina(),chao(),fa],cam=q,luz=E,fundo=((.10,.045,.05),(.012,.016,.05),1.1),foco=a+V(-.3,-.5,.6),abertura=.16,revela=pos,rostos=[rosto_caixa(W)],objetos={'colar':p},
        textos=lambda im,R:_txt(im,R,('DARK SOULS',dict(shorts=236,tiktok=332)[f],92),('INÚTIL?',540,y[0],1000,250*y[2]),('O CRIADOR *SABIA*',540,y[1],78*y[2])))
def drama(f):
    """close no escuro: o colar perto do rosto e a unica luz quente, e ele desconfia"""
    m=V(-1.25,6.55,2.2);D,W=donecker_t({'spine':(7,6,0),'head':(3,-10,6)},expr('medo',ox=-.15,oy=-.05,ab=.20),t=.6,hand=(('R',m),),maos={'R':'pinca'},pulso={'R':((.15,.75,.75),(.85,-.45,.1))},wind=.2)
    h=palma(W,'R',.30,.42,.12)[0];p=h+V(-.15,dict(shorts=-1.75,tiktok=-1.38)[f],.55);J=joia(h,p,1.15,14);a=rosto_de(W);E=esquema('misterio',a,1,'#4f7dff');E['luzes'].append((*(p+V(.35,1.0,1.2)),2.5,1.25,.36,2.7,.35))
    q=dict(shorts=plano(a+V(-.30,-.95,0),'close',-4,dist=12.8,alt=-.6,fov=40,gira=3),tiktok=plano(a+V(-.55,-.80,0),'close',8,dist=11.9,alt=-.2,fov=48,gira=-3))[f];y=dict(shorts=(1580,1.),tiktok=(1548,.80))[f]
    def pos(R): return revela(R,1.05,.5,('#0a1026',14,50,.9),feixes(R,p,.16,'#ff9a30',9,.35,8,(0,)),vinheta=.80,centro=(.46,.45),tinta=('#5f74b8','#ffdcae',.28))
    return dict(pecas=[D,J,ruina(),chao(),peca(motes(.8,40,(0,6,2),(7,7,5),9,'#ff9a3c',.03,.8,3.),0)],cam=q,luz=E,fundo=((.006,.008,.02),(.006,.010,.035),1.),foco=a+V(0,-.6,.3),abertura=.12,revela=pos,rostos=[rosto_caixa(W)],objetos={'colar':p},
        textos=lambda im,R:_txt(im,R,('DARK SOULS',dict(shorts=236,tiktok=330)[f],88),('MENTIRA?',540,y[0],980,205*y[1]),None))
def humor(f):
    """um ano de pistas na parede, e ele mostra o colar com cara de quem foi enganado"""
    D,W=donecker_t({'spine':(2,-4,0),'head':(4,2,-8)},expr('ironico',ox=0,oy=-.01,pal=.42,sorr=-.55,tor=.7,larg=1.05,altR=.06,altL=.10),t=.7,hand=(('R',(-1.45,6.7,1.9)),('L',(1.95,6.25,1.95))),maos={'R':'pinca','L':'aberta'},pulso={'R':((.1,.8,.75),(.85,-.4,.1)),'L':((.75,.35,.6),(-.35,.9,.25))},wind=.2)
    h=palma(W,'R',.30,.42,.12)[0];p=h+V(.05,dict(shorts=-1.9,tiktok=-1.42)[f],.75);J=joia(h,p,dict(shorts=1.3,tiktok=1.12)[f],8);a=rosto_de(W);E=esquema('humor',a,1)
    Q=quadro_pistas();Q=put(Q[:3],(.4,7.2,-3.4),0,.62);q=dict(shorts=plano((.0,6.70,0),'medio',3,dist=14.8,fov=44,gira=-4,alt=.7),tiktok=plano((-.05,6.75,0),'medio',-9,dist=13.8,fov=52,gira=4,alt=1.6))[f];y=dict(shorts=(1485,1655,1.),tiktok=(1435,1572,.78))[f]
    con=confetinho(ponto(W,'head',(1.95,8.6,2.4)),.9,.85,'#ff3a4a')
    def pos(R): return revela(R,.92,.35,None,None,sat=1.16,vinheta=.48,centro=(.5,.45))
    return dict(pecas=[D,J,peca(Q,0,mat=(.7,.03,0,0)),peca(con[:3],0)],cam=q,luz=E,fundo=((.10,.05,.03),(.10,.05,.03),.5),foco=a,abertura=.16,revela=pos,rostos=[rosto_caixa(W)],objetos={'colar':p},
        textos=lambda im,R:_txt(im,R,('DARK SOULS',dict(shorts=236,tiktok=332)[f],92),('SÉRIO?!',540,y[0],900,220*y[2]),('NÃO FAZ *NADA*',540,y[1],80*y[2])))
def minimo(f):
    """o colar enorme na frente, e ele la atras, fora de foco, olhando"""
    D,W=donecker_t({'spine':(10,0,0),'head':(-4,0,0)},expr('surpreso',oy=-.02,ab=.30),(0,-.6,-1.2),0,t=.5,hand=(('R',(-1.0,4.6,2.0)),('L',(1.0,4.6,2.0))),maos='punho',wind=.1)
    a=rosto_de(W);p=V(0,4.95,8.2);J=joia(p+V(.0,7,0),p,1.25,0,larg=.02);E=esquema('limpo',a,1,'#ffb050');E['luzes']+=[(p[0]+3.2,p[1]+3.2,p[2]+3.6,5.2,4.2,3.0,5,.9),(p[0]-3.4,p[1]-.5,p[2]+2.2,3.2,.7,.3,4,.8)]
    q=dict(shorts=dict(eye=V(0,5.7,16.2),at=V(0,5.75,0),fov=42,gira=0),tiktok=dict(eye=V(-1.5,5.3,16.4),at=V(-.10,5.75,0),fov=48,gira=-3))[f];y=dict(shorts=(1595,.92),tiktok=(1520,.82))[f]
    def pos(R): return revela(R,1.0,.55,None,feixes(R,V(0,8,-6),.20,'#ff3a20',12,.9,2,(0,1)),vinheta=.62,centro=(.5,.42))
    return dict(pecas=[D,J],cam=q,luz=E,fundo=((.26,.018,.018),(.085,.006,.010),1.6),foco=p+V(0,0,.2),abertura=.075,revela=pos,rostos=[rosto_caixa(W)],objetos={'colar':p},
        textos=lambda im,R:_txt(im,R,('DARK SOULS',dict(shorts=236,tiktok=332)[f],84),('NADA.',540,y[0],900,300*y[1]),None))
def _txt(im,R,nome,pal,fita):
    c={};im,c['nome']=palavra(im,nome[0],540,nome[1],800,nome[2],st=7,fundo=8,c0='#ffedc0',c1='#ffb347',cor_fundo='#5a1a08');im,c['palavra']=palavra(im,*pal[:4],pal[4],R=R)
    if fita: im,c['fita']=etiqueta(im,*fita[:3],mx=fita[3])
    return im,c
ESTILOS=dict(cine=cine,drama=drama,humor=humor,minimo=minimo)
