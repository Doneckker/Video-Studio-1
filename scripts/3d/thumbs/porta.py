"""Composicao da thumb de "Demon's Souls: a porta que nao existia". Quem gera e gera.py
A porta e a mesma do video (cenas/demons_souls_porta.py). O tesouro nao aparece: a thumb so mostra a fechadura acesa."""
from cine import *
from cartaz import _cartaz,_no_quadro,_l_,nariz_do_video
from cenas.demons_souls_porta import _folha_p,_furo_p,muralha,FURO
TITULO="Demon's Souls: a porta que não existia"
ASSUNTO=("Demon's Souls",)
def fechadura(f):
    """a fechadura gigante acesa no alto, com a luz saindo por ela; embaixo, ele aponta e nao acredita"""
    with nariz_do_video(): D,W=donecker_t({'spine':(-3,6,0),'head':(-5,6,5)},expr('surpreso',ab=.75,larg=.95,ox=-.05,oy=.08),(0,0,0),0,t=.7,wind=.5,hand=(('R',(-2.80,7.65,1.0)),('L',(1.7,4.6,1.2))),maos={'R':'apontar','L':'aberta'},pulso={'R':((-.12,1,-.05),(.30,0,1))},mao_k=1.)
    a=rosto_de(W);q=dict(shorts=plano(a+V(0,.25,0),'baixo',0,dist=13.6,alt=-1.0,fov=51,gira=-3),tiktok=plano(a+V(0,-.10,0),'baixo',0,dist=13.6,alt=-.9,fov=53,gira=-3))[f]
    k=1.3;p=_no_quadro(q,540,dict(shorts=405,tiktok=455)[f],19.5);o=p-FURO*k;P=put(_folha_p(),o,0,k);P=(P[0],P[1]*.20,P[2]);U=put(muralha(1),o,0,k);U=(U[0],U[1]*.24,U[2]);F=put(_furo_p(),o,0,k);F=(F[0],F[1],F[2]*1.7);ouro='#ffb84a'
    E=dict(luzes=[_l_(a,4.2,.8,7,'#ffdcae',2.8,8,1.5),_l_(a,-6,3,7,'#93abff',.7,8,2.6),(*(p+V(0,.2,2.2)),2.3,1.25,.34,3.6,.8),_l_(a,-3.2,4.0,-2.6,ouro,4.5,4.5,.9),_l_(a,3.2,4.0,-2.6,ouro,4.5,4.5,.9),_l_(p,-7,3,8,'#ffb070',.8,11,2.),_l_(p,7,-1,8,'#8c9cff',1.6,11,2.)],ceu=((.05,.032,.022),(.045,.045,.075)))
    def pos(R): return revela(R,1.0,.75,None,feixes(R,p+V(0,.2,.6),.34,ouro,13,.55,5,(0,))+fagulhas(R,46,4,(0,.08,1,.70),.9,cor='#ffc04a',z=8.),vinheta=.6,centro=(.5,.38))
    L=('NINGUÉM ABRIA','ESSA PORTA',"EM DEMON'S SOULS");return dict(pecas=[D,peca(P,30,grupo=1,mat=(.50,.07,.10,0),tex='couro'),peca(U,0,grupo=1,mat=(.80,.035,0,0),tex='pedra'),peca(F,0,grupo=2,niv=1,redondo=False)],cam=q,luz=E,fundo=((0,0,0),(0,0,0),1.),foco=a+V(0,0,.4),abertura=.035,revela=pos,rostos=[rosto_caixa(W)],objetos={'fechadura':p},frase=L,assunto=ASSUNTO,W=W,maos=('R',),textos=_cartaz(L,f))
ESTILOS=dict(fechadura=fechadura)
