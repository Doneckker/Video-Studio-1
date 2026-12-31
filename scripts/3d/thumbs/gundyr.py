"""Composicao da thumb de "Dark Souls 3: voce matou o cara errado". Quem gera e gera.py
O Gundyr e a espada em espiral sao os do video (cenas/dark_souls_3_gundyr.py), feitos a partir do original."""
from cine import *
from cartaz import _cartaz,_no_quadro,_l_,nariz_do_video
from cenas.dark_souls_3_gundyr import guerreiro,ajo,no_peito
TITULO='Dark Souls 3: você matou o cara errado'
ASSUNTO=('Dark Souls 3',)
def culpa(f):
    """o Gundyr ajoelhado e enorme, com a espada em brasa no peito e o sol fraco atras; na frente, ele percebe o que fez"""
    with nariz_do_video(): D,W=donecker_t({'spine':(2,8,0),'head':(3,6,4)},expr('triste',ab=.12),(0,0,0),0,t=.7,wind=.4,mao_k=1.,sem=('sword',))
    a=rosto_de(W);q=dict(shorts=plano(a+V(1.05,.55,0),'baixo',0,dist=14.4,alt=-1.0,fov=51,gira=-2),tiktok=plano(a+V(1.05,.15,0),'baixo',0,dist=14.4,alt=-.9,fov=53,gira=-2))[f]
    p=_no_quadro(q,*dict(shorts=(600,440),tiktok=(600,475))[f],29.);pose=ajo(.6,head=(13,-36,6));_,I_=guerreiro(pose,(0,0,0),43,.7,2.75);o=p-I_['cab'];g,I_=guerreiro(pose,(0,0,0),43,.7,2.75)
    s,c,_=no_peito(I_,0,1.1,.7);fer=I_['sp']((0,5.62,1.5))+o;ov=g[1].max(1)<.012;g=(g[0]+o,g[1]*V(.27,.28,.31),g[2]);oco=tuple(x[ov] for x in g);g=tuple(x[~ov] for x in g)
    T=fer+(s[0]+o-fer)*1.08;k=np.clip(1.25-np.linalg.norm(T.mean(1)-fer,axis=1)/3.0,0,1)[:,None]*np.where(s[1].max(1)<.075,1.,.10)[:,None];s=(T,s[1]*V(.34,.36,.40)*(1-k)+(srgb('#e8300a')*(1-k)+srgb('#ff7a22')*k)*k,2.4*k[:,0]**1.3);bra='#ff7a24'
    E=dict(luzes=[_l_(a,4.2,2.2,7,'#ffe6cc',3.0,8,1.5),_l_(a,-6,3,7,'#9fb0d8',.8,8,2.6),_l_(a,3.6,1.5,-3.4,bra,8,5,1.),_l_(a,-4,3,-4,'#c8d2f0',5,6,1.),_l_(fer,.8,.8,2.2,bra,5,4,.6),_l_(p,-7,4,8,'#b8c4e6',2.6,11,2.),_l_(p,8,5,-5,'#ffe2b8',9,10,1.5),_l_(p,-8,5,-5,'#ffe2b8',2.5,10,1.5)],ceu=((.05,.045,.045),(.075,.08,.10)))
    def pos(R):
        h,w=R['z'].shape;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);x,y,_=na_tela(R['cam'],p);d=np.hypot(xx-x,yy-y)/w
        sol=(1.1*np.clip((.30-d)/.012,0,1)+.75*np.exp(-(np.maximum(d-.28,0)/.15)))[...,None]*np.array([1.,.80,.56],np.float32)*.30
        return revela(R,1.0,.55,None,fagulhas(R,70,4,(0,.05,1,.70),.8,cor='#cfc6bc',z=8.)*.5+fagulhas(R,26,9,(.55,.25,1,.62),1.,cor=bra,z=8.),sol+ceu_noite(R,None,.1,alto='#15161f',baixo='#2c2a30',brasa='#3a302c',nuvem=.5),vinheta=.6,centro=(.5,.42))
    L=('O PRIMEIRO CHEFE','ERA INOCENTE','DARK SOULS 3');return dict(pecas=[D,peca(g,30,grupo=1,redondo=False,mat=(.45,.09,.45,0),tex='metal'),peca(oco,0,grupo=1,mat=(.95,.01,0,0)),peca(s,0,grupo=2,redondo=False,mat=(.45,.09,.3,0))],cam=q,luz=E,fundo=((0,0,0),(0,0,0),1.),foco=a+V(0,0,.4),abertura=0.,revela=pos,rostos=[rosto_caixa(W)],objetos={},frase=L,assunto=ASSUNTO,W=W,maos=(),textos=_cartaz(L,f))
ESTILOS=dict(culpa=culpa)
