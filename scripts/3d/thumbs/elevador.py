"""Composicao da thumb de "Dark Souls 2: o elevador impossivel". Quem gera e gera.py
O elevador, a lava e o castelo sao os do video (cenas/dark_souls_2_elevador.py)."""
from cine import *
from cartaz import _cartaz,_no_quadro,_l_,nariz_do_video
from cenas.dark_souls_2_elevador import elev,lava,castelo_
from cenario import fbm,_na_frente
import cv2
TITULO='Dark Souls 2: o elevador impossível'
ASSUNTO=('Dark Souls 2',)
def _fumaca(R,p,alt=2.6,seed=3,k=.5):
    """fio de fumaca macia subindo do ponto p do mundo, com alt de altura"""
    h,w=R['z'].shape;x,y,z=na_tela(R['cam'],p);H=alt*R['cam']['fl']/z;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);v=(y-yy)/H;u=(xx-x)/H-.10*np.sin(v*6+1)*np.clip(v,0,1)-.10*np.clip(v,0,2)**2;l=.045+.13*np.clip(v,0,1);n=fbm(u*7,v*5+seed,seed,4)
    return (np.exp(-(u/l)**2)*np.clip(v*9,0,1)*np.clip(1.15-v,0,1)*np.clip(n*2.6-.65,0,1)*k*_na_frente(R,z-.4))[...,None]*np.array([.80,.66,.60],np.float32)
def _limpa(R):
    """tira os pontinhos soltos do fundo desfocado (castelo e lava), sem tocar no que esta perto"""
    R=dict(R);n=5;m=(cv2.erode((R['z']>16).astype(np.uint8),np.ones((3,3),np.uint8))>0)
    for k in('cor','vazio','z'):
        a=np.asarray(R[k],np.float32);b=a
        for _ in range(2): b=np.dstack([cv2.medianBlur(np.ascontiguousarray(c),n) for c in np.moveaxis(np.atleast_3d(b),2,0)]).reshape(a.shape)
        R[k]=np.where(m if a.ndim==2 else m[...,None],b,a)
    return R
def chegada(f):
    """em cima do elevador, ele segura o chapeu, que solta fumaca; atras, o lago de lava e o castelo de ferro"""
    with nariz_do_video(): D,W=donecker_t({'spine':(-3,5,0),'head':(-2,4,-5)},expr('medo',ab=.75,larg=1.0,ox=.02),(0,0,1.6),0,t=.7,wind=.9,back=.3,hand=(('R',(-1.95,8.35,1.0)),('L',(2.45,7.15,1.2))),maos={'R':'segurar','L':'aberta'},pulso={'R':((.25,1,-.1),(.6,.1,-.6)),'L':((.35,1,.1),(-.1,-.1,1))},mao_k=1.,sem=('sword',))
    a=rosto_de(W);q=dict(shorts=plano(a+V(0,.35,0),'baixo',0,dist=13.6,alt=1.7,fov=51,gira=3),tiktok=plano(a+V(0,0,0),'baixo',0,dist=13.6,alt=1.7,fov=53,gira=3))[f]
    y=dict(shorts=770,tiktok=770)[f];c=_no_quadro(q,330,y,150.);k=dict(shorts=.76,tiktok=.66)[f];C=put(castelo_(),c,-8,k);C=(C[0],np.where(C[2][:,None]>0,C[1],C[1]*.16),C[2]*1.9);LV=lava(.7,(0,-5,0),240.,150,(0,-26),8.,1.,lambda p:p[:,2]<-4.);LV=(LV[0],LV[1]*V(1,.62,.45),LV[2]*1.25);fogo_='#ff6a1e'
    ch=W['head'];b=ch[0]@V(1.5,9.35,.6)+ch[1];b2=ch[0]@V(-.4,10.1,.2)+ch[1]
    E=dict(luzes=[_l_(a,4.2,2.2,7,'#fff0dc',3.3,8,1.5),_l_(a,-6,2,7,'#ff9a5a',.9,8,2.6),_l_(a,-4.2,.5,-4.2,fogo_,7,6,1.),_l_(a,4.4,1.,-4.2,fogo_,7,6,1.),_l_(a,0,-6,3,'#ff7a28',.5,7,2.),_l_(c,-28,6,32,fogo_,2.5,45,6.),_l_(c,28,6,32,fogo_,2.5,45,6.)],ceu=((.10,.030,.012),(.05,.035,.05)))
    def pos(R):
        R=_limpa(R)
        h,w=R['z'].shape;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);x,yc=330/1080*w,(y-140)/1920*h;d=np.hypot((xx-x)/w/.42,(yy-yc)/w/.52);cl=(np.exp(-d**2)*.85)[...,None]*np.array([1.,.20,.035],np.float32)
        return revela(R,1.0,.6,('#7a2210',60,230,.10),fagulhas(R,80,4,(0,.05,1,.72),1.1,cor='#ff8a30',z=8.)+_fumaca(R,b)+_fumaca(R,b2,2.0,8,.35),cl+ceu_noite(R,None,.1,alto='#22080f',baixo='#5a1a14',brasa='#7a2408',nuvem=.55),vinheta=.6,centro=(.5,.42))
    L=('SUBI O MOINHO','ACHEI LAVA','EM DARK SOULS 2');return dict(pecas=[D,peca(elev((3.3,0,-.4),22,9.,40),30,grupo=1,mat=(.42,.09,.35,0),tex='metal'),peca(C,0,grupo=2,redondo=False,mat=(.6,.05,.2,0)),peca(LV,0,niv=1,redondo=False,mat=(.8,.03,0,0))],cam=q,luz=E,fundo=((0,0,0),(0,0,0),1.),foco=a+V(0,0,.4),abertura=.03,revela=pos,rostos=[rosto_caixa(W)],objetos={},frase=L,assunto=ASSUNTO,W=W,maos=('L',),textos=_cartaz(L,f))
ESTILOS=dict(chegada=chegada)
