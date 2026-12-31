"""Composicao da thumb de "Dark Souls: quem te chutou no buraco?". Quem gera e gera.py
A cena e a do gancho do video, vista de dentro do buraco: quem chutou e so a bota, que e a mesma do video (truques.py)."""
from cine import *
from truques import bota
from cartaz import _cartaz,_no_quadro,_l_,nariz_do_video
TITULO='Dark Souls: quem te chutou no buraco?'
ASSUNTO=('Dark Souls',)
def bota_(p,R,s):
    """a bota do video (truques.bota), com couro e volume para o close. p: onde fica o tornozelo"""
    return peca(bota(tuple(p),0,s,R=R,pv=(0,1.3,.55),cano=-8,ponta=10),42,grupo=1,mat=(.42,.07,0,0),tex='couro')
def poco(a,b,ra,rb,n=26,voltas=13,seed=6):
    """o buraco por dentro: aneis de pedra de b (fundo, perto da camera) ate a (a boca, no alto), com a beira quebrada"""
    a,b=V(*a),V(*b);g=np.random.default_rng(seed);m=M();dz=(b[2]-a[2])/voltas
    for k in range(voltas):
        u=(k+.5)/voltas;c=a+(b-a)*u;r=ra+(rb-ra)*u;f0=g.uniform(0,1)
        for i in range(n):
            h=360*(i+f0+(k%2)*.5)/n;q=g.uniform(-.10,.42)*(1.5 if k==0 else 1);Rz=rot('z',h)@rot('x',g.uniform(-3,3))@rot('y',g.uniform(-3,3));e=1.9;t=g.uniform(.72,1.25);L=2*math.pi*r/n*.965
            box(m,c+Rz@V(0,r+e/2-q,g.uniform(-.2,.25) if k==0 else 0),(L,e,dz*.955),'x',srgb('#40352f')*t,Rz)
    return peca(static(m),0,mat=(.80,.035,0,0),tex='pedra')
def queda(f):
    """de dentro do buraco: ele cai na direcao de quem olha, com o brilho do tesouro no rosto; la na boca, contra a lua, a bota que chutou"""
    p,sp=34,8;ch=lambda *v:tuple(rot('x',p+sp).T@V(*v))   # direcao do mundo -> espaco do peito
    with nariz_do_video(): D,W=donecker_t({'root':(p,0,-7),'spine':(sp,0,0),'head':(-p-sp+10,5,4),'thighL':(28,0,10),'shinL':(40,0,0),'thighR':(8,0,-12),'shinR':(55,0,0)},expr('surpreso',ab=.95,larg=.95,oy=-.05),(0,20,0),0,t=.9,wind=1.3,back=.6,hand=(('R',(-2.55,7.55,1.15)),('L',(2.55,7.75,1.15))),maos='aberta',pulso={'R':(ch(-.45,1,.25),ch(.10,-.15,1)),'L':(ch(.45,1,.25),ch(-.10,-.15,1))},mao_k=1.)
    a=rosto_de(W);q=dict(shorts=plano(a+V(0,.25,0),'baixo',0,dist=13.6,alt=-1.0,fov=51,gira=-4),tiktok=plano(a+V(0,-.10,0),'baixo',0,dist=13.6,alt=-.9,fov=53,gira=-4))[f]
    y=dict(shorts=515,tiktok=560)[f];boca=_no_quadro(q,540,y,36.);perto=_no_quadro(q,540,y+160,3.);P=poco(boca,perto,7.4,9.6)
    k=dict(shorts=2.15,tiktok=1.95)[f];pe=_no_quadro(q,620,dict(shorts=470,tiktok=488)[f],34.);B_=rot('z',-38)@rot('y',-82)@rot('x',14);B=bota_(pe,B_,k)
    ouro='#ffb03a';E=dict(luzes=[_l_(a,-1.2,-5.0,5.2,ouro,2.7,6,1.0),_l_(a,3.5,-2.5,7.5,'#ffdcae',1.5,8,2.),_l_(a,-5,4.5,-5,'#7f9cff',8,7,.9),_l_(a,5,4.5,-5,'#9fb4ff',7,7,.9),_l_(pe,-5,-6,9,'#ffc27a',3.2,12,1.5),_l_(pe,5,6,-6,'#a9bcff',5.5,12,1.5),_l_(a,0,-5,-6,'#ff8a2a',5.0,9,2.)],ceu=((.05,.032,.018),(.035,.045,.085)))
    def pos(R): return revela(R,1.0,.6,('#141226',22,60,.35),feixes(R,a+V(0,-6.5,2.),.30,ouro,11,.7,5,(0,1))+fagulhas(R,60,4,(0,.10,1,.72),1.,cor='#ffc04a',z=8.),ceu_noite(R,(.27,(y-60)/1920),.13,alto='#16224c',baixo='#26305e',brasa='#1a1c38',luar='#ffe2b0',nuvem=.7,halo=.8),vinheta=.55,centro=(.5,.42))
    L=('O TESOURO ERA','ARMADILHA','EM DARK SOULS');return dict(pecas=[D,B,P],cam=q,luz=E,fundo=((0,0,0),(0,0,0),1.),foco=a+V(0,0,.4),abertura=.035,revela=pos,rostos=[rosto_caixa(W)],objetos={'bota':pe},frase=L,assunto=ASSUNTO,W=W,textos=_cartaz(L,f))
ESTILOS=dict(queda=queda)
