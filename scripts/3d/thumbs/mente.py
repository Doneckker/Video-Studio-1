"""Composicoes da thumb de "Ela venceu Elden Ring com a mente", com os modelos do video. Quem gera e gera.py
A jogadora e pessoa real: so a sombra dela, sem rosto e sem nome."""
from cine import *
from moderno import touca_don,touca_em,sombra_dela,lona,lampadas,gota_suor,_bolso,NB,CABECA
from bichos import grilo
from duelo import talho
from bichos import elipsoide
from don import J as JUNTA
from cartaz import _cartaz,_no_quadro,_l_
import cabelo,povo
from moderno import _touca
from luz import pronta
CHAPA=(.34,.07,.35,0)
TITULO='Ela venceu Elden Ring com a mente'
ASSUNTO=('Elden Ring',)
def com_touca(W,k,t=.7,grupo=0,sobe=.30):
    """a touca do video, um pouco acima das sobrancelhas: em cima delas o arco claro apaga a expressao"""
    return peca(touca_don(W,k,t,sobe),grupo=grupo)
def testa(W): return ponto(W,'head',(0,8.75,1.7))
def cine(f):
    """as maos vazias e a touca acesa; atras dele, o golpe de luz atravessa o chefe gigante do jogo"""
    t=.7;D,W=donecker_t({'spine':(-3,4,0),'head':(-3,-8,5)},expr('determinado',ox=-.02,oy=.02,pal=.18,sorr=.75,tor=.5,larg=1.12,angL=.50,angR=.40),t=t,wind=1.1,back=.5,hand=(('R',(-2.05,6.35,1.9)),('L',(2.05,6.15,1.9))),maos='aberta',pulso={'R':((-.22,1,.15),(.1,-.1,1)),'L':((.22,1,.15),(-.1,-.1,1))})
    a=rosto_de(W);p=testa(W);o=V(.6,17.,-20.);P=put(giant(t,100),(o[0],-13.4,o[2]-13.),180,1.35);P=(P[0],np.where(P[2][:,None]>0,P[1],P[1]*.55),P[2]*2.6);E=esquema('brasa',a,1,'#ff9a48');E['luzes']+=[(o[0]+11,o[1]+5,o[2]-3,2.6,3.6,8.0,14,2.),(o[0]-11,o[1]-4,o[2]-3,12.0,4.6,1.4,14,2.),(*(p+V(0,.2,1.6)),1.0,.62,.22,1.6,.4)]
    q=dict(shorts=plano((0,7.05,0),'baixo',3,dist=12.6,alt=-2.6,fov=51,gira=-3),tiktok=plano((0,6.80,0),'baixo',-5,dist=12.6,alt=-2.3,fov=54,gira=3))[f]
    G_=talho(V(o[0],12.6,o[2]+7.),rot('z',14),8.6,172,2,.17,.30,'#ffb84a',1.1,4.)   # o golpe que sai sem botao
    def pos(R): return revela(R,1.0,.42,('#241c44',22,75,.62),fagulhas(R,44,4,(0,.05,1,.72),.9,z=8.),ceu_noite(R,o+V(0,7.5,-6),.27,alto='#101a3c',baixo='#3a2030',luar='#ffd7a4',nuvem=.7,halo=.35),vinheta=.55,centro=(.5,.42))
    L=('ESSA TOUCA ATACA','SEM BOTÃO','EM ELDEN RING');return dict(pecas=[D,com_touca(W,1.6),peca(P,30,grupo=2,mat=CHAPA,tex='metal'),peca(G_,0),chao_pedra()],cam=q,luz=E,fundo=((0,0,0),(0,0,0),1.),foco=a+V(0,-.3,.6),abertura=.13,revela=pos,rostos=[rosto_caixa(W)],objetos={'touca':p},frase=L,assunto=ASSUNTO,W=W,textos=frase(L,f))
def _inteira(W,g,cor):
    """fecha os vaos do ombro, cotovelo, pulso e peito da sombra: na contraluz eles viram buracos de boneco"""
    m=M()
    for n in 'LR':
        for j,r in(('arm',.36),('fore',.25),('hand',.20)): A,b=W[j+n];elipsoide(m,g(A@V(*JUNTA[j+n][1])+b),(r,)*3,'x',srgb(cor),6,10,v=0)
    A,b=W['spine'];elipsoide(m,g(A@V(0,6.2,0)+b),(.95,.42,.55),'x',srgb(cor),6,12,v=0);return static(m)
def _golpe(q,a,b,c,z,larg,cor='#ffb03c',n=40):
    """lamina de luz em arco, de a ate c passando perto de b (pixels do quadro): fina nas pontas, miolo quase branco"""
    t=np.linspace(0,1,n+1)[:,None];P=(1-t)**2*V(*a)+2*t*(1-t)*V(*b)+t*t*V(*c);d=np.gradient(P,axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True);nn=np.stack([-d[:,1],d[:,0]],1);w=(np.sin(math.pi*t[:,0]**.75)**.8)[:,None]*larg;m=M()
    for k,(l,co) in enumerate(((1.,cor),(.42,'#fff3da'))):
        A=[_no_quadro(q,*v,z-.1*k) for v in P+nn*w*l];B=[_no_quadro(q,*v,z-.1*k) for v in P-nn*w*l*.55]
        for i in range(n): m.quad(A[i],A[i+1],B[i+1],B[i],srgb(co),'x',v=0);m.quad(B[i],B[i+1],A[i+1],A[i],srgb(co),'x',v=0)
    T,C,_=static(m);return T,C,np.full(len(T),5.)
def _so_corpo(q,W,g,tipo='balconista'):
    """a sombra do video sem o penteado preso, o nariz e a mao direita simples: essas partes voltam em alta. Fica o cranio liso, sem rosto"""
    J_=povo._corpo(tipo)[2];n=len(J_);A,b=W['head'];o=g(V(0,0,0));k=np.linalg.norm(g(V(1,0,0))-o);X=((q[0][:n]-o)/k-b)@A;r=np.linalg.norm((X-V(0,8.147,.05))/(V(1.24,1.18,1.12)*1.14),axis=2).max(1);fica=np.ones(len(q[2]),bool);fica[:n]=~((J_=='head')&(r>1.12)&(np.hypot(X[...,0],X[...,2]).max(1)>.75)|(J_=='handR'));fica[n:]=False
    return tuple(a[fica] for a in q)
def _brilho_touca(R,W,g,f,tam=.165):
    """luz das bolinhas: miolo branco e halo quente, so nas que aparecem"""
    A,b=W['head'];h,w=R['z'].shape;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);S=np.zeros((h,w,3),np.float32);zo=(R['z']-400*R['vazio'])/np.maximum(1-R['vazio'],.02)
    for p in _touca(f,True,20)[1]:
        P_=g(A@(p+CABECA)+b);x,y,z=na_tela(R['cam'],P_);i,j=int(round(y)),int(round(x))
        if not(0<=i<h and 0<=j<w): continue
        v=1. if zo[max(0,i-1):i+2,max(0,j-1):j+2].min()>z-tam*1.6 else .0;r=R['cam']['fl']/z*tam;d=((xx-x)**2+(yy-y)**2)/r**2;S+=v*(np.exp(-d/.55)[...,None]*V(2.2,1.9,1.3)+np.exp(-d/5.)[...,None]*V(.34,.16,.035)+np.exp(-d/40.)[...,None]*V(.045,.020,.005)).astype(np.float32)
    return S
def _cabelo_solto(W,g,cor,vento=.30):
    """o corte 'longo' de cabelo.py com as mechas em alta, levado para tras pelo golpe. vento: quanto as pontas vao para tras"""
    m=M();Q=[];orig=cabelo.mecha
    def mecha(m,P,w,c,r,alto=.55,brilho=1.,j='head',eixo=None,tom=1.,raiz=.72,pb=None,cheia=1.7): X,q=boneco.fio(P,w,alto,16,10,raiz,cheia,eixo,len(Q)+1);Q.append((len(m.t),q));n=len(X);m.t.extend(X);m.c.extend([c.b]*n);m.j.extend([j]*n);m.e.extend([0]*n)
    cabelo.mecha=mecha
    try: cabelo.gente(m,'longo',srgb(cor),np.random.default_rng(5),None,True)
    finally: cabelo.mecha=orig
    X=boneco.cabeca(np.array(m.t,float));loc=X*V(3,.5,3);tx=np.zeros(len(X),np.int8)
    for i,q in Q: loc[i:i+len(q)]=q;tx[i:i+len(q)]=boneco.TEX['cabelo']
    X[...,[0,2]]*=.95;e=V(1.41,1.345,1.277);u=X-CABECA;r=np.linalg.norm(u/e,axis=-1,keepdims=True);al=np.clip((X[...,1:2]-7.9)/.5,0,1);X=CABECA+u*np.where(r>1.12,1.12+(r-1.12)*.35,r)/np.maximum(r,1e-6)*al+u*(1-al)   # debaixo da touca o cabelo assenta: sem isso a tira some no meio das mechas
    d=np.maximum(0,8.3-X[...,1]);X[...,2]-=vento*d**1.5;X[...,1]+=vento*.42*d**1.5;X[...,0]+=.10*np.sin(X[...,1]*2.3+X[...,0]*3)*np.minimum(1,d)
    fica=np.ones(len(X),bool)
    for i,q in Q: Y=X[i:i+len(q)];c_=Y.mean((0,1));fica[i:i+len(q)]=not(c_[2]>.25 and Y[...,1].min()<8.1 and c_[0]<.5)
    tx=tx[fica];loc=loc[fica];X=X[fica]   # sem mecha caindo na frente da mao
    A,b=W['head'];p=peca((X,np.tile(srgb(cor),(len(X),1)),np.zeros(len(X))),niv=1,redondo=False);return pronta(g(p[0].astype(float)@A.T+b),p[1]@A.T,p[2],0,(.42,.07,0,0),0,tx,loc)
def _mao_dela(W,g,n,cor):
    """a mao de cinco dedos das thumbs, em sombra, por cima da mao simples do corpo"""
    s=1 if n=='L' else -1;A,b=W['hand'+n];return junta(*[pronta(g(X@A.T+b),N@A.T,np.tile(srgb(cor),(len(X),1))[:,None],0,(.50,.06,0,0),0,0,loc) for X,N,_,_,loc in boneco.mao_(s,W['maos'][n])])
def drama(f):
    """so em sombra e com o rosto escondido, ela leva dois dedos a testa; da touca acesa sai o golpe que corta o chefe gigante, recortado contra a lua"""
    t=.6;cor='#2a2436';q,I_=sombra_dela(t,idle(t,head=(-8,0,0),spine=(-2,0,0)),(0,0,0),112,None,1.,cor,hand=(('R',(-1.55,7.55,1.55)),('L',(1.25,3.9,-.5))),maos={'R':'dois','L':'solta'},pulso={'R':((.25,.85,-.45),(.8,-.1,-.5))});W=I_['W'];g=I_['g'];A,b=W['head'];c=g(A@CABECA+b);T=touca_em(W,1.6,t,g,1.24,r=.165)
    q_=dict(shorts=plano(c+V(1.05,-.75,0),'baixo',0,dist=12.6,alt=-1.6,fov=51,gira=-3),tiktok=plano(c+V(1.05,-.95,0),'baixo',0,dist=12.6,alt=-1.5,fov=52,gira=-3))[f]
    x,y=dict(shorts=(745,440),tiktok=(745,485))[f];e=_no_quadro(q_,x,y,42.);P=put(giant(t),(0,0,0),158,1.62);P=(P[0]+(e-P[0][-24:].reshape(-1,3).mean(0)),np.where(P[2][:,None]>0,P[1],P[1]*.07),P[2]*3.)   # os olhos do chefe caem em (x,y)
    G_=_golpe(q_,(380,y+400),(800,y+400),(1150,y+60),27.,56);h=_no_quadro(q_,800,y+330,24.);k=_no_quadro(q_,x,y,36.)
    E=dict(luzes=[_l_(c,-4.5,4,-5,'#6f8cff',12,7),_l_(c,5.5,1.5,-4.,'#ffa040',20,7),_l_(c,-3,3,8,'#7f8cff',.80,9,3.),(*(c+V(-.2,2.2,1.6)),2.4,1.45,.52,2.2,.5),(k[0]+15,k[1]+3,k[2]-6,4.,5.5,12.,14,2.),(k[0]-15,k[1]-2,k[2]-6,9,3.6,1.1,14,2.),(*h,4.5,2.2,.7,7,1.5)],ceu=((.03,.022,.02),(.045,.055,.10)))
    def pos(R): return revela(R,1.0,.75,('#241c44',22,80,.22),fagulhas(R,34,4,(.42,.10,1,.62),1.,z=8.)+_brilho_touca(R,W,g,1.24),ceu_noite(R,(x/1080+.01,(y-20)/1920),.36,alto='#0d1836',baixo='#3a2030',luar='#ffd7a4',nuvem=.7,halo=.45),vinheta=.6,centro=(.5,.42))
    L=('ELA VENCE CHEFES','COM A MENTE','EM ELDEN RING');return dict(pecas=[peca(join(_so_corpo(q,W,g),_inteira(W,g,cor)),grupo=0,mat=(.50,.06,0,0)),_mao_dela(W,g,'R',cor),_cabelo_solto(W,g,cor),peca(T,85,grupo=0),peca(P,30,grupo=2,mat=CHAPA,tex='metal'),peca(G_,0,niv=1,redondo=False)],cam=q_,luz=E,fundo=((0,0,0),(0,0,0),1.),foco=c,abertura=.045,revela=pos,rostos=[],objetos={'touca':c+V(.3,1.1,.8),'olhos do chefe':e},frase=L,assunto=ASSUNTO,textos=_cartaz(L,f))
def humor(f):
    """o grilo de cartola pula do lado dele, que olha de canto de olho sem acreditar"""
    t=.7;D,W=donecker_t({'spine':(2,6,0),'head':(2,14,-6)},expr('vazio',ox=.16,oy=.01,pal=.34,iris=.85,altR=.10,sorr=-.45),(-1.75,0,0),0,t=t,wind=.2,hand=(('R',(-1.7,5.0,1.2)),('L',(1.5,4.9,1.5))),maos='solta')
    a=rosto_de(W);go=V(2.25,2.75,1.0);G_=grilo(t,go,-20,1.0,1.,10,(-4,-4,9));gc=go+V(0,4.7,1.);E=esquema('humor',a+V(1.5,0,0),1);E['luzes']=[(x,y,z,.62*r,.60*g,.58*b,al,tm) for x,y,z,r,g,b,al,tm in E['luzes']]+[(-6,13,-9,.55,.36,.21,16,2.),(8,12,-9,.55,.35,.20,16,2.)]
    q=dict(shorts=plano((.20,6.45,0),'medio',2,dist=15.9,alt=.2,fov=48,gira=-4),tiktok=plano((.35,6.75,0),'medio',-6,dist=14.8,alt=.6,fov=54,gira=4))[f]
    def pos(R): return revela(R,.95,.4,None,None,sat=1.18,vinheta=.5,centro=(.5,.42))
    return dict(pecas=[D,com_touca(W,1.1),peca(G_[:3],grupo=1,mat=(.45,.05,0,.3)),peca(put(lona(),(0,-3,2),0,.55),0,mat=(.8,.02,0,0)),peca(put(lampadas(t,1.),(0,0,0),0,.6),0)],cam=q,luz=E,fundo=((.10,.03,.02),(.10,.03,.02),.5),foco=a+V(.5,0,.8),abertura=.15,revela=pos,rostos=[rosto_caixa(W)],objetos={'grilo':gc},
        frase=(L:=('UM GRILO', 'VIROU COMANDO', 'EM ELDEN RING')),assunto=ASSUNTO,W=W,maos=(),textos=frase(L,f))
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
    q=dict(shorts=plano((0,7.55,0),'medio',0,dist=16.0,alt=-.6,fov=47),tiktok=plano((0,7.45,0),'medio',7,dist=15.4,alt=-.4,fov=52,gira=-3))[f]
    def pos(R): return revela(R,1.0,.4,None,feixes(R,c,.16,'#ff7a30',14,.9,3,(0,1)),vinheta=.55,centro=(.5,.42))
    return dict(pecas=[D,com_touca(W,k,t),*S,peca(put(relogio11(4.7),c),30,grupo=1,mat=(.55,.05,.1,0))],cam=q,luz=E,fundo=((.20,.016,.020),(.10,.008,.014),1.4),foco=a,abertura=.05,revela=pos,rostos=[rosto_caixa(W)],objetos={'touca':testa(W)},
        frase=(L:=('11H DE TREINO', 'PRA 1 GOLPE', 'DE ELDEN RING')),assunto=ASSUNTO,W=W,maos=(),textos=frase(L,f))
ESTILOS=dict(cine=cine,drama=drama,humor=humor,minimo=minimo)
