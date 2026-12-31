"""Composicoes da thumb de "O cara do pote na cabeca que venceu a Malenia 4 mil vezes", com os modelos do video. Quem gera e gera.py
O homem do pote e so o personagem do jogo: nunca mostrar rosto nem a pessoa. Sem sangue: derrota e petala."""
from cine import *
from duelo import homem,petalas,nivel
from povo import malenia
TITULO='O cara do pote na cabeça que venceu a Malenia 4 mil vezes'
ASSUNTO=('Malenia','Elden Ring')
def humor(f):
    """o Donecker aponta, de queixo caido, para o homem do pote, que nem liga; atras, contra a lua, a Malenia de cabeca baixa e petalas no ar"""
    t=.7;D,W=donecker_t({'spine':(2,6,0),'head':(-2,7,7)},expr('surpreso',ox=.16,oy=.0,ab=.95,larg=.92),(-1.50,-.15,1.1),0,t=t,wind=.4,hand=(('L',(1.25,5.75,2.0)),),maos={'L':'apontar','R':'solta'},pulso={'L':((.80,.62,.05),(-.15,-.35,-.9))})
    po={'spine':(0,-8,0),'head':(0,-4,0)};H,I_=homem(po,(2.05,-.15,-1.0),-6,t,1.06,hand=(('R',(-1.0,4.7,1.3)),('L',(1.0,4.7,1.3))),espadas=dict(R=((-.42,1,-.10),0),L=((.42,1,-.10),180)),tomba=nivel(po))
    H=[x[np.abs(H[1]-srgb('#3a1c10')).max(1)>1e-3] for x in H[:3]]   # sem a lasca da borda: de perto parece defeito
    B,_=malenia(idle(t,spine=(8,0,0),head=(2,0,6)),(.28,5.75,-12.),0,t,1.12,espada=(-.75,-.62,.2),vento=1.6);B=(B[0],B[1]*.45,B[2]);a=rosto_de(W);E=esquema('brasa',a+V(1.6,0,0),-1);E['luzes']+=[(-5,15,-20,6,2.4,1.2,11,2.),(6,15,-20,6,2.4,1.2,11,2.)]
    q=dict(shorts=plano((.28,6.75,0),'medio',0,dist=14.6,alt=-.5,fov=47,gira=-2),tiktok=plano((.28,6.55,0),'medio',4,dist=14.6,alt=-.3,fov=52,gira=2))[f]
    def pos(R): return revela(R,1.0,.38,('#40202c',18,60,.55),fagulhas(R,34,5,(0,.05,1,.7),.8,z=8.),ceu_noite(R,(.53,dict(shorts=.165,tiktok=.21)[f]),.215,alto='#1a1230',baixo='#45181f',brasa='#a03a14',luar='#ffc98e',nuvem=.6,halo=.6),vinheta=.6,centro=(.5,.40))
    L=('MALENIA PERDEU','4 MIL VEZES','PRO CARA DO POTE')
    return dict(pecas=[D,peca(H,grupo=1,mat=None),peca(B[:3],0,grupo=2,mat=(.6,.03,0,0)),peca(petalas(t,80,(0,11,-9),(17,12,5),9,sz=.24),0),chao_pedra('#3a2c30',-.1)],cam=q,luz=E,fundo=((0,0,0),(0,0,0),1.),foco=a+V(0,0,1.2),abertura=.038,revela=pos,rostos=[rosto_caixa(W)],objetos={'pote':I_['pote'](V(0,1.7,1.6))},frase=L,assunto=ASSUNTO,W=W,maos=('L',),textos=frase(L,f))
ESTILOS=dict(humor=humor)
