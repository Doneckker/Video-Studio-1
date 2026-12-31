"""Composicoes da thumb de "O item de Dark Souls que enganou todo mundo por 1 ano". Quem gera e gera.py"""
from cine import *
from pistas import colar as colar_,_pingente,elos,quadro_pistas
OURO_=(.20,.14,.80,0)
SEGURA=((.10,.95,.10),(.35,-.10,.90))   # punho com os dedos para a camera: os cinco aparecem separados e a corrente sai de dentro da mao
TITULO='O item de Dark Souls que enganou todo mundo por 1 ano'
ASSUNTO=('Dark Souls',)
def joia(mao,p,s=1.,giro=0,grupo=1,R=None,larg=.10,tex=None):
    """o colar do video, em metal que reflete; so a pedra do meio brilha"""
    q=colar_(mao,p,giro,s,1.,R,larg=larg);n=len(_pingente()[2]);C=q[1].copy();C[:n]=_pingente()[1];C=np.clip(C*1.15,0,1);return peca((q[0],C,np.zeros(len(C))),grupo=grupo,mat=OURO_,tex=tex,local=lambda X:X-p)
def ruina(): return peca(RUIN,0,mat=(.8,.03,0,0))
def chao(cor='#4a434c'): return peca(static(ground(cor,70,40,8,.2,6)),0,mat=(.75,.03,0,0))
def cine(f):
    """de perto, na ruina: ele ergue o colar pela corrente e encara o pingente, desconfiado. A lua repete a forma do pingente"""
    m=V(-1.95,7.85,1.70);D,W=donecker_t({'spine':(2,-10,0),'head':(0,-20,-6)},expr('serio',ox=-.15,oy=-.03,pal=.26,angL=.40,angR=.10,altR=.10,sorr=-.75,larg=.95,tor=-.4),(.45,0,0),0,t=.9,wind=.4,hand=(('R',m),),maos={'R':'punho','L':'solta'},pulso={'R':SEGURA})
    h=palma(W,'R',.30,.42,.12)[0];p=h+V(-.12,-1.85,.35);J=joia(h,p,1.18,12,tex='ouro');a=rosto_de(W);E=esquema('brasa',a,-1);E['luzes'][3]=(*E['luzes'][3][:3],2.0,2.2,2.6,6,1.);E['luzes'].append((*(p+V(.55,-.35,1.3)),1.5,.86,.32,2.0,.35))
    q=dict(shorts=plano((-.42,6.80,0),'close',0,dist=11.6,alt=-.7,fov=46,gira=-3),tiktok=plano((-.42,6.72,0),'close',-5,dist=12.3,alt=-.5,fov=51,gira=-3))[f]
    def pos(R): return revela(R,1.0,.42,('#1a2244',24,80,.30),feixes(R,p,.10,'#ffb84e',11,.30,5,(0,))+labareda(R,V(4.9,4.2,-8),4.2,2.0,2,.8,.007)+labareda(R,V(-5.6,4.0,-10),3.8,1.7,5,.75,.008)+fagulhas(R,46,3,(0,.05,1,.72),.8,z=8.),ceu_noite(R,(.15,dict(shorts=.150,tiktok=.190)[f]),.105),vinheta=.6,centro=(.5,.40))
    L=('O MISTÉRIO DO','COLAR INÚTIL','DE DARK SOULS');return dict(pecas=[D,J,castelo((-2.6,-1,-34),.78),chao_pedra()],cam=q,luz=E,fundo=((0,0,0),(0,0,0),1.),foco=a+V(-.4,-.3,.7),abertura=.13,revela=pos,rostos=[rosto_caixa(W)],objetos={'colar':p},frase=L,assunto=ASSUNTO,W=W,maos=('R',),textos=frase(L,f))
def drama(f):
    """close no escuro: o colar perto do rosto e a unica luz quente, e ele desconfia"""
    m=V(-1.25,6.55,2.2);D,W=donecker_t({'spine':(7,6,0),'head':(3,-10,6)},expr('medo',ox=-.15,oy=-.05,ab=.20),t=.6,hand=(('R',m),),maos={'R':'punho'},pulso={'R':SEGURA},wind=.2)
    h=palma(W,'R',.30,.42,.12)[0];p=h+V(-.15,dict(shorts=-1.75,tiktok=-1.38)[f],.55);J=joia(h,p,1.15,14);a=rosto_de(W);E=esquema('misterio',a,1,'#4f7dff');E['luzes'].append((*(p+V(.35,1.0,1.2)),2.5,1.25,.36,2.7,.35))
    q=dict(shorts=plano(a+V(-.30,-1.75,0),'close',-4,dist=13.6,alt=-.6,fov=40,gira=3),tiktok=plano(a+V(-.55,-1.55,0),'close',8,dist=13.0,alt=-.2,fov=48,gira=-3))[f]
    def pos(R): return revela(R,1.05,.5,('#0a1026',14,50,.9),feixes(R,p,.16,'#ff9a30',9,.35,8,(0,)),vinheta=.80,centro=(.46,.45),tinta=('#5f74b8','#ffdcae',.28))
    return dict(pecas=[D,J,ruina(),chao(),peca(motes(.8,40,(0,6,2),(7,7,5),9,'#ff9a3c',.03,.8,3.),0)],cam=q,luz=E,fundo=((.006,.008,.02),(.006,.010,.035),1.),foco=a+V(0,-.6,.3),abertura=.12,revela=pos,rostos=[rosto_caixa(W)],objetos={'colar':p},
        frase=(L:=('O CRIADOR FEZ', 'PEGADINHA', 'EM DARK SOULS')),assunto=ASSUNTO,W=W,maos=('R',),textos=frase(L,f))
def humor(f):
    """um ano de pistas na parede, e ele mostra o colar com cara de quem foi enganado"""
    D,W=donecker_t({'spine':(2,-4,0),'head':(4,2,-8)},expr('ironico',ox=0,oy=-.01,pal=.42,sorr=-.55,tor=.7,larg=1.05,altR=.06,altL=.10),t=.7,hand=(('R',(-1.45,6.7,1.9)),('L',(1.85,6.35,1.95))),maos={'R':'punho','L':'aberta'},pulso={'R':SEGURA,'L':((.75,.35,.6),(-.35,.9,.25))},wind=.2)
    h=palma(W,'R',.30,.42,.12)[0];p=h+V(.05,dict(shorts=-1.9,tiktok=-1.42)[f],.75);J=joia(h,p,dict(shorts=1.3,tiktok=1.12)[f],8);a=rosto_de(W);E=esquema('humor',a,1)
    Q=quadro_pistas();Q=put(Q[:3],(.4,7.2,-3.4),0,.62);q=dict(shorts=plano((.0,5.85,0),'medio',3,dist=15.4,fov=44,gira=-4,alt=.7),tiktok=plano((-.05,5.85,0),'medio',-9,dist=14.8,fov=52,gira=4,alt=1.6))[f]
    def pos(R): return revela(R,.92,.35,None,None,sat=1.16,vinheta=.48,centro=(.5,.45))
    return dict(pecas=[D,J,peca(Q,0,mat=(.7,.03,0,0))],cam=q,luz=E,fundo=((.10,.05,.03),(.10,.05,.03),.5),foco=a,abertura=.16,revela=pos,rostos=[rosto_caixa(W)],objetos={'colar':p},
        frase=(L:=('1 ANO ATRÁS DE', 'UM COLAR', 'DE DARK SOULS')),assunto=ASSUNTO,W=W,maos=('R', 'L'),textos=frase(L,f))
def minimo(f):
    """o colar enorme na frente, e ele la atras, fora de foco, olhando"""
    D,W=donecker_t({'spine':(10,0,0),'head':(-4,0,0)},expr('surpreso',oy=-.02,ab=.30),(0,-.6,-1.2),0,t=.5,hand=(('R',(-1.0,4.6,2.0)),('L',(1.0,4.6,2.0))),maos='punho',wind=.1)
    a=rosto_de(W);p=V(0,4.95,8.2);J=joia(p+V(.0,7,0),p,1.25,0,larg=.02);E=esquema('limpo',a,1,'#ffb050');E['luzes']+=[(p[0]+3.2,p[1]+3.2,p[2]+3.6,5.2,4.2,3.0,5,.9),(p[0]-3.4,p[1]-.5,p[2]+2.2,3.2,.7,.3,4,.8)]
    q=dict(shorts=dict(eye=V(0,5.05,16.6),at=V(0,5.1,0),fov=42,gira=0),tiktok=dict(eye=V(-1.5,4.75,16.8),at=V(-.10,5.15,0),fov=48,gira=-3))[f]
    def pos(R): return revela(R,1.0,.55,None,feixes(R,V(0,8,-6),.20,'#ff3a20',12,.9,2,(0,1)),vinheta=.62,centro=(.5,.42))
    return dict(pecas=[D,J],cam=q,luz=E,fundo=((.26,.018,.018),(.085,.006,.010),1.6),foco=p+V(0,0,.2),abertura=.075,revela=pos,rostos=[rosto_caixa(W)],objetos={'colar':p},
        frase=(L:=('O ITEM QUE', 'NÃO FAZ NADA', 'EM DARK SOULS')),assunto=ASSUNTO,W=W,maos=(),textos=frase(L,f))
ESTILOS=dict(cine=cine,drama=drama,humor=humor,minimo=minimo)
