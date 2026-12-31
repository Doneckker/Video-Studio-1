"""Composicoes da thumb de "Antes de Dark Souls, tinha um porco", com os modelos do video. Quem gera e gera.py"""
from cine import *
from cenas.fromsoftware_porco import *
from cine import V,donecker_t,palavra,etiqueta,plano,esquema,revela,feixes,peca,ponto,rosto_de,rosto_caixa,frase   # o video tem nomes iguais
AZUL=(.35,.06,.25,0)
TITULO='Antes de Dark Souls, tinha um porco'
ASSUNTO=('Dark Souls',)
def cine(f):
    """o chefao gigante atras, o porquinho na frente comendo sem ligar, e o Donecker apavorado"""
    t=.7;px,pz=(1.45,4.3);b,e=come(t,baixo=.0);b['cab']=(4,0,0);pg,I_=bicho('porco',b,eb('neutro',pal=0,pup=1.12,cor=.08,ab=.5),(px,1.9,pz),-22,t,.98);topo=V(*I_['topo'])
    D,W=donecker_t({'spine':(4,10,0),'head':(0,16,6),'thighL':(-4,0,9),'thighR':(-2,0,-9),'shinL':(5,0,0),'shinR':(5,0,0)},expr('medo',ab=.42,ox=.13,oy=-.05),(-1.95,-1.35,.8),0,t=t,hand=(('R',(-1.10,6.25,1.55)),('L',(1.10,6.05,1.6))),maos='aberta',pulso={'R':((.10,1,.1),(.15,-.1,1)),'L':((-.10,1,.1),(-.15,-.1,1))},wind=.4)
    o=V(2.5,-1.5,-7.6);aba=dict(idle(t),bob=-2.2,spine=(26,-4,0),head=(-8,8,0),thighL=(-96,0,8),shinL=(100,0,0),thighR=(-20,0,-8),shinR=(108,0,0),footR=(30,0,0));K,_=cavaleiro(aba,'serio',o,-6,t,1.75,maos='garra',vento=.2,olhos=3.2,hand=(('L',(2.4,5.6,1.9)),('R',(-2.4,5.6,1.9))))[:2]
    pr=peca(put(prato(cheio=.95),V(px-.85,1.9,pz+1.8),s=.92)[:3],0,mat=(.35,.06,0,0),grupo=1);m=M();lathe(m,[(-1.8,3.4),(1.5,2.9),(1.9,2.65)],'x',srgb('#5d5562'),(px-.1,0,pz+.6),seg=9);a=rosto_de(W);E=esquema('epico',a,-1,'#ff7a2c')
    E['luzes']+=[(px+1.5,6.5,pz+5.5,1.5,1.1,.75,5,1.2),(-6,17,-15,5,1.5,.4,8,1.5),(9,16,-14,5,1.4,.4,8,1.5)]
    q=dict(shorts=dict(eye=V(-.5,3.9,18.5),at=V(.05,5.10,0),fov=46,gira=-3),tiktok=dict(eye=V(-1.0,3.8,17.0),at=V(.10,5.45,0),fov=53,gira=3))[f]
    def pos(R): return revela(R,.98,.6,('#1d1440',19,60,.88),feixes(R,V(2.5,13,-12),.30,'#ff7a28',15,.9,4,(0,1,2)),vinheta=.55,centro=(.5,.55),tinta=('#7c5a8c','#ffe0b0',.18))
    return dict(pecas=[D,peca(pg[:3],grupo=1,mat=(.48,.04,0,.8)),peca(K[:3],30,grupo=2,mat=(.34,.07,.35,0)),pr,peca(static(m),0,mat=(.8,.03,0,0)),peca(put(chao_ds()[:3],(0,-1.35,0)),0,mat=(.7,.04,0,0)),peca(motes(t,60,(0,8,-4),(11,12,10),5,'#ff9a3c',.06,1.5,4.),0)],cam=q,luz=E,fundo=((.05,.02,.075),(.012,.014,.055),1.2),foco=a+V(1,-.5,1.6),abertura=.13,revela=pos,rostos=[rosto_caixa(W)],objetos={'porquinho':topo+V(0,-.8,1)},
        frase=(L:=('DIZEM: O ESTÚDIO', 'DOS PORCOS', 'FEZ DARK SOULS')),assunto=ASSUNTO,W=W,maos=('R','L'),textos=frase(L,f))
def _t(im,R,y,n):
    c={};im,c['nome']=palavra(im,'DARK SOULS',540,n,800,88*max(.9,y[2]),st=7,fundo=8,c0='#ffedc0',c1='#ffb347',cor_fundo='#5a1a08');im,c['palavra']=palavra(im,'CHEFÃO?',540,y[0],960,205*y[2]);im,c['fita']=etiqueta(im,'JANTAR *SERVIDO*',540,y[1],mx=88*y[2]);return im,c
ESTILOS=dict(cine=cine)
