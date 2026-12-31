"""Journey: eles se empurravam no abismo (productions/journey-abismo)
O viajante, o deserto, o buraco e a montanha ficam em viajante.py. A montanha aparece sempre do lado direito da tela.
O gancho (beira_) e o fim do video sao a mesma funcao: o ultimo quadro e o primeiro."""
import pecas,cv2
from pecas import _em
from viajante import *
from moderno import *
from presentes import *
from povo import vive,corre,agachado,rumo,morador,faz
from gigantes import cabo,poeirao,brilhinho,quadro_tv
from objetos import bate
from pistas import confetinho
import povo
from truques import _texto
from duelo import no_chapeu,chapeu
from lugares import cadeira,abajur,tampo
from cenas.dark_souls_2_elevador import dk,pega,bolas,bafos
NADA=(np.zeros((0,3,3)),np.zeros((0,3)),np.zeros(0))
J_=lambda *a:join(*a) if any(q is not None and len(q[2]) for q in a) else NADA
FILL=lambda x,y,z,k=1.,r=16:(x,y,z,.80*k,.70*k,.58*k,r)
OURO_T=(255,206,106);CLARO=(255,243,220)
G.update(
 testes=dict(sun=(.3,.8,.6),sunc=(.40,.42,.52,.6),amb=((.10,.095,.115),(.18,.19,.26)),fog=((.07,.075,.11),.006,(.03,.03,.05),.85),expo=1.32,bloom=.55),
 testes_breu=dict(sun=(.3,.8,.5),sunc=(.13,.14,.20,.5),amb=((.040,.036,.050),(.062,.066,.105)),fog=((.030,.030,.050),.010,(.014,.013,.024),.9),expo=1.34,bloom=.65),
 creche=dict(sun=(-.35,.75,.65),sunc=(.95,.86,.74,.7),amb=((.20,.18,.17),(.33,.32,.34)),fog=((.80,.74,.64),.002,(.6,.6,.62),.6),expo=1.05,bloom=.35),
 casa_=dict(sun=(.2,.8,.5),sunc=(.16,.15,.22,.5),amb=((.050,.042,.052),(.080,.076,.115)),fog=((.04,.034,.055),.008,(.02,.017,.03),.9),expo=1.34,bloom=.7))
def alvo(pose,o,yaw,P):
    """ponto do mundo no espaco do peito, com o corpo na pose dada"""
    R,b=mats(pose,tuple(o),yaw)['spine'];return tuple(R.T@(V(*P)-b))
def alvo_v(pose,o,yaw,P): return alvo(pose,(0,0,0),yaw,(V(*P)-V(*o))/VS)
def dkp(pose,face,o,yaw=0,t=0,**k):
    """o Donecker fora do nivel do chao: posa na origem e depois muda de lugar (posed() nao deixa a capa passar de y=0)"""
    q,W=dk(pose,face,(0,0,0),yaw,t,**k);o=V(*o);return (q[0]+o,q[1],q[2]),{j:((v[0],v[1]+o) if isinstance(v,tuple) else v) for j,v in W.items()}
def acesa(q,k,cor='#ffcf7a',e=1.):
    """a capa do Donecker (os ultimos triangulos da malha dele) acende. k 0..1"""
    if k<=0: return q
    n=len(cape(mats(idle(0)))[2]);C=q[1].copy();E=q[2].copy();C[-n:]=C[-n:]*(1-.45*k)+srgb('#ff8a3c')*.50*k;E[-n:]=np.maximum(E[-n:],.62*e*k);return q[0],C,E
def galo(W,k=1.):
    """o galo na testa, com esparadrapo"""
    if k<=0: return None
    m=M();elipsoide(m,(0,0,0),(.33*k,.40*k,.33*k),'x',srgb('#ef8f86'),6,9);[box(m,(0,.12*k,.30*k),(.44*k,.13*k,.07),'x',srgb('#f6e6c8'),rot('z',g)) for g in(38,-38)];A,b=W['head'];return put(static(m),A@V(.66,8.62,1.20)+b,R=A@rot('y',24)@rot('x',52))
def estrelinhas(p,x,n=5,r=1.7,eye=(0,5,20),dur=1.6):
    """estrelas girando em volta da cabeca de quem levou a pancada"""
    if x<0 or x>dur: return None
    k=min(1,x*8)*(1-rampa(x,dur-.3,dur));return J_(*[brilhinho(V(*p)+V(r*math.cos(x*6+i*6.283/n),.25*math.sin(x*5+i),r*math.sin(x*6+i*6.283/n)),k,V(*eye),.34,'#ffe08a',x*200+i*40) for i in range(n)])
def spray(P,t,n=26,s=1.,seed=2,dire=(0,0,1),cor='#e8b468'):
    """areia que levanta atras de quem corre ou escorrega"""
    r=np.random.default_rng(seed);a=r.random((n,4));k=(a[:,0]+t*2.2)%1;d=V(*dire);Q=V(*P)+d*(k*3.4*s)[:,None]+np.stack([(a[:,1]-.5)*1.8*s*(1+k),1.7*s*k*(1-k)*2*(.4+a[:,2]),(a[:,3]-.5)*1.2*s],1);return bolas(Q,s*.24*(1-k)*np.clip(k*9,0,1),cor)
def passo(d,s=1.): return d*.80/s   # fase de walk() para d unidades andadas por alguem de escala s
# ---- 1. O gancho: pendurado na beira. O fim do video volta para o primeiro quadro daqui
N_B=V(-.7071,0,-.7071);BORDA=N_B*RAIO_B;DON_B=BORDA+V(2.05,-8.25,.15);YD=-6;VIA_B=V(-7.25,0,-6.75);YV=72
EYE_B,AT_B,FOV_B=V(-4.9,2.7,8.0),V(-5.0,1.15,-5.5),50
def fundo_b(eye=EYE_B,at=AT_B,fov=FOV_B,sx=.52,cl='duna',t=0,k=1.):
    """areia com o buraco, a plaquinha e a montanha a direita. Devolve malha e o raio de luz da fenda"""
    p=onde_monte(eye,at,fov,sx,230,-16);mt,pl=monte(p,.92);return join(areal(True),mt,placa_ab((-2.6,0,-12.6),-4,t,s=1.45)),pl
def pendurado(tt,olha=0.,susto=0.):
    """pose dele na beira; olha 0: para a camera, 1: para quem chega"""
    c=math.sin(tt*7.4);return idle(tt,root=(0,0,2.2*math.sin(tt*3.1)),spine=(3,0,-5),head=(-6-9*olha,2-52*olha,-3+5*olha),thighL=(-26-26*c,0,8),shinL=(48+20*c,0,0),thighR=(-26+26*c,0,-8),shinR=(48-20*c,0,0),armL=(-20-22*susto,0,34+10*c),foreL=(-46,0,0))
def beira_(tt,t):
    """tt: segundos desde o comeco do video (negativo no laco do fim)"""
    e=em_('empurrao');ch=e('deserto')+.15;of=ch+.28;aj=e('ajudar')-.10;ar=e('empurra')-.34;T0=e('empurra')+.13;x=tt-T0
    ol=rampa(tt,.75,1.25);sor=rampa(tt,of+.25,of+.55);bx=tt-T0-.20
    # o Donecker
    L=[];F=[FILL(-3,3,2,.75,15)];p=pendurado(tt,ol,rampa(tt,aj,aj+.3));y=0
    if x<.0: face=mixe(expr('medo',ab=.28),expr('feliz'),sor) if sor>0 else expr('medo',ab=.28)
    else: face='surpreso';p=pm(p,dict(p,head=(-36,-20,0)),min(1,x/.06))
    if bx<1.5:
        k=rampa(bx,0,.16)
        if bx>0: p=pm(p,idle(tt,root=(-14,0,0),spine=(-6,0,0),head=(-10,30,0),armL=(-20,0,112+16*math.sin(tt*26)),armR=(-20,0,-112+16*math.sin(tt*26)),foreL=(-20,0,0),foreR=(-20,0,0),thighL=(-60,0,14),thighR=(-30,0,-14),shinL=(60,0,0),shinR=(40,0,0)),k);y=-20*max(0,bx)**2
        o=DON_B+V(.3*k,y,1.3*k);hd=[]
        if bx<=.03: hd.append(('R',alvo(p,o,YD,BORDA+N_B*.22+V(0,.42,0))))
        me=rampa(tt,aj,aj+.35)*(1-rampa(x,0,.1))
        if me>.02: hd.append(('L',tuple(mix((1.75,5.2,.9),(.15,6.6,2.25),me))))
        q,_=dkp(p,face,tuple(o),YD,t,wind=.25+.8*k,back=0,hand=tuple(hd),fala=False,sem=('hat',) if x>.10 else (),maos={'R':'garra' if bx<=0 else 'aberta','L':'aberta'},pulso={'R':((-.25,-.30,-1),(0,-1,.25))} if bx<=.03 else None);L.append(q)
    # o viajante
    run=max(0.,ch-tt)*7.6;dirv=V(-.27,0,-.963);o_=VIA_B+dirv*run;ph=passo(run,VS)*1.25;ex=rampa(tt,of,of+.45)
    wk=corre(-ph,.85) if run>.05 else idle(tt*1.2);pv=pm(wk,idle(tt,spine=(20,0,0),head=(4,0,0),thighL=(-14,0,4),shinL=(16,0,0),thighR=(12,0,-4),shinR=(8,0,0)),ex);vol=rampa(x,.30,.85);pv=pm(pv,idle(tt),vol)
    pux=rampa(tt,ar,T0-.10);bt=min(1,max(0,(x+.10)/.10))**2 if x>-.10 else 0;av=-.75*pux*(1-bt)+.62*bt*(1-rampa(x,.05,.45))   # recua e estoca: o maior avanco e no ultimo quadro antes do toc
    a=ex*(1-vol);yv=mix(mix(18,YV,rampa(tt,ch-.12,ch+.12)),16,rampa(x,.95,1.25));cor_='normal' if tt<ar else 'desconfiado' if x<.5 else 'inocente'
    if tt<ch: cor_='espanto' if tt<1. else 'normal'
    testa=DON_B+V(0,8.75,0)+V(-.80,0,.55)*1.32;og=o_+V(0,2.55,0);d=rot('y',-yv)@(testa-og);d/=np.linalg.norm(d);ei=mix((0,1,0),-d,a);ei/=np.linalg.norm(ei);mao_=mix(SEG_R,(-.62,4.35,1.95),a)+d*av*a/VS*.55
    hd=[('R',tuple(mao_))]
    if a>.5: hd.append(('L',tuple(mao_+V(.75,.55,-.95)-d*.0)))
    q,I_=viajante(pv,cor_,tuple(o_),yv,t,hand=hd,caj=dict(eixo=tuple(ei),desl=mix(0,1.0,a)[()] if a>.02 else None,giro=160+110*a),maos={'L':'segurar'} if a>.5 else None,vento=(-.75,.12,-.35) if run<.05 else (-.8,.25,-.9),ox=.06*(x<.9),oy=-.05*a)
    L.append(q)
    if run>.05: L.append(spray(o_,tt+3,22,.7,3,tuple(dirv)))
    # o chapeu: fica no ar, desce balancando e pousa no capuz dele
    if x>.10:
        A,b=mats(p,tuple(DON_B),YD)['head'] if bx>=1.5 else (None,None);h0=DON_B+V(.1,9.6,0);h1=I_['topo']+V(0,-.80,0);k=rampa(x,.10,1.42);z=h0+(h1-h0)*k+V(0,1.9*math.sin(math.pi*min(1,k*.92+.08)),0)*(1-k)**.4+V(.55*math.sin(x*6.2),0,.2*math.cos(x*5))*math.sin(math.pi*k)
        L.append(put(chapeu(),tuple(z),s=1.,R=rot('y',yv*k)@rot('z',(20*math.sin(x*6.2)*math.sin(math.pi*k)-9*k))@rot('x',-14*(1-k))))
    if 0<=x<.5: L.append(burst(testa+V(0,.2,.5),x,22,'#fff0c0',3,6,.13,.45))
    z=rampa(x,.25,1.25);pu=rampa(tt,0,ch)*.35;eye=mix(EYE_B+V(0,0,-pu),(-6.3,4.4,4.4),z);at=mix(AT_B,(-6.95,3.45,-6.7),z);fov=mix(FOV_B,46,z)[()]
    cen,pl=fundo_b(t=tt);return J_(cen,*L),eye,at,fov,F,pl,.30*max(0,1-abs(x)/.22)*(x>0),x
def desenha_b(tt,t):
    q,eye,at,fov,F,pl,sh,_=beira_(tt,t);return tela(q,eye,at,fov,'duna',F,luz=raio_monte(eye,at,fov,pl,1.,tt),t=t,cen=(-5,0,-3),ext=24,shake=sh)
def s_empurrao(u,D,t):
    """pendurado na beira, ele ve o estranho chegar correndo, sorri para o cajado, leva um toc na testa e despenca; o chapeu pousa no capuz do estranho"""
    e=em_('empurrao');e('deserto'),e('ajudar'),e('empurra');return desenha_b(u,t)

def vermelho(q):
    """o mesmo viajante de manto vermelho (os outros do jogo)"""
    C=q[1].copy();i=C[:,2]>C[:,0]*1.15;C[i]=C[i][:,[2,1,0]]*V(1.05,.50,1.1);return q[0],C,q[2]
def areal_(eye,at,fov,sx=.5,furo=False,seed=0,dist=230,y=-16,esc=.92,alto=5.):
    """deserto sem o buraco, com a montanha a direita. Devolve malha e o ponto de luz da fenda"""
    p=onde_monte(eye,at,fov,sx,dist,y);mt,pl=monte(p,esc);return J_(areal(furo,seed,alto=alto),mt),pl
# ---- 2. sala de testes
from cenas.dark_souls_23_minutos import sentado_,abajur_chao,controle
def nochao(t,k=1.,**a):
    """sentado no chao, joelhos dobrados, costas para tras. O bob poe a bota no chao"""
    d=pm(idle(t),dict(idle(t),spine=(-9,0,0),head=(4,0,0),thighL=(-116,0,9),thighR=(-108,0,-9),shinL=(94,0,0),shinR=(80,0,0),footL=(20,0,0),footR=(24,0,0),armL=(-34,0,6),armR=(-34,0,-6),foreL=(-30,0,0),foreR=(-30,0,0)),k);d.update(a);return assenta(d)
@unico
def prancheta_(w=2.7,h=3.5):
    """prancheta com papel, centro na origem, frente para +z"""
    m=M();box(m,(0,0,-.05),(w,h,.12),'x',srgb('#8a5a34'));box(m,(0,-.10,.03),(w-.26,h-.45,.05),'x',srgb('#f1e8d2'));box(m,(0,h/2-.08,.08),(w*.42,.30,.16),'x',srgb('#9a98a4'));return static(m)
@unico
def linhas_(w,h,n=5,cor='#8a7f78'):
    m=M();r=np.random.default_rng(3);[box(m,(-w/2+q/2,h/2-i*h/(n-1),0),(q,.07,.02),'x',srgb(cor)) for i in range(n) for q in(w*r.uniform(.55,1.),)];return static(m)
def risco_(P,k,w=.12,cor='#c4202a',e=.25):
    """risco de caneta pelos pontos (x,y,z), desenhado ate k"""
    if k<=.01: return None
    P=np.asarray(P,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];z=np.linspace(0,d[-1]*min(1,k),max(3,int(26*k)+2));return fita_luz(np.stack([np.interp(z,d,P[:,j]) for j in range(3)],1),w,cor,e)
def briga_tv(t):
    """o que passa na televisao do teste: dois bonecos na beira, um derruba o outro, sem parar"""
    P=1.9;x=t%P;i=int(t//P)%2;L=[areal(True),placa_ab((4.6,0,-10.4),-12,t)];q=.62
    kc=min(1,x/q);zb=mix(-17,-10.1,kc)-0 if x<q else mix(-10.1,-8.9,rampa(x,q+.35,P-.1));emp=rampa(x,q-.16,q)*(1-rampa(x,q+.25,q+.6));pb=corre(-x*15,.8) if x<q else idle(t)
    pb=pm(pb,idle(t,spine=(16,0,0)),emp);b=viajante(pb,'normal' if x<q else 'feliz',(0,0,zb),0,t,hand=(('L',(.75,5.6,.4+1.9*emp)),('R',(-.75,5.6,.4+1.9*emp))) if emp>.02 else None,maos='aberta',lenco=6,vento=(.3,.1,-.9))[0]
    y=max(0,x-q);pa=idle(t) if y<=0 else idle(t,root=(60*min(1,y*2),0,0),armL=(-150,0,30),armR=(-150,0,-30),thighL=(-40,0,8),shinL=(50,0,0));a=viajante(pa,'normal' if y<=0 else 'espanto',(0,1.1*math.sin(min(1,y*3)*math.pi)-22*y*y,-8.9+min(7,9*y)),0,t,lenco=6,vento=(.3,.8,-.6))[0] if y<1.05 else None
    A,B=(a,b) if i==0 else (b,a);L.append(A);L.append(vermelho(B) if B is not None else None);return tela(J_(*L),(3.6,7.4,9.6),(.6,1.5,-8.6),46,'duna',t=t,cen=(0,1,-8),ext=16)
def criador_(t,pose,o,yaw,s=1.04,cor='#15131f',tipo='vulto',**k): return sombra_dela(t,pose,o,yaw,None,s,cor,tipo,**k)
JOG=[(-6.3,'jogador','#1d1a26'),(-3.0,'vulto','#241c2a'),(2.9,'balconista','#1b1c2a'),(6.2,'jogador','#251d24')]
def plateia_(t,ri=1.):
    """quatro testadores no sofa, de costas, com controle, rindo"""
    L=[put(sofa_baixo('#5a6f86'),(x,0,2.),180) for x in(-4.65,4.55)]
    for j,(x,tp,c) in enumerate(JOG):
        b=abs(math.sin(t*(6.2+.5*j)+j*1.7))*ri*(.55+.45*math.sin(t*1.7+j*2.1));p=sentado_(t+j,spine=(8-16*b,0,3*math.sin(t*3+j)*ri),head=(-4-16*b,12*math.sin(t*1.1+j*2),5*math.sin(t*4+j)*ri))
        q,I_=sombra_dela(t+j,p,(x,0,1.6),180,None,1.,c,tp,hand=(('R',(-.70,5.2,2.2)),('L',(.70,5.2,2.2))),maos='segurar');k=I_['g'](np.array([(palma(I_['W'],'R',.1)[0]+palma(I_['W'],'L',.1)[0])/2]))[0];L+=[q,put(controle('#6a6a78'),k,180,1.,None)]
    return J_(*L)
def s_sala(u,D,t):
    """quatro sombras riem no sofa enquanto dois bonecos se empurram na televisao; o criador risca AMIZADE da prancheta, senta no chao e o Donecker, de galo na testa, oferece um lenco"""
    e=em_('sala-de-testes');c1=e('criador')-.24;c2=e('perguntou')-.22;TV=[(0,13,-3,.75,.95,1.25,22),(0,11,-6,.5,.42,.30,16)]
    if u<c1:
        z=sm(u/c1);p=idle(t,head=(16,14,0),spine=(5,0,0));cr,I_=criador_(t,p,(-5.4,0,-4.3),26,hand=(('L',(.95,5.0,1.7)),('R',(-.5,5.2,2.0))),maos='segurar');W=I_['W'];pr=I_['g']((prancheta_()[0]*.62)@(W['spine'][0]@rot('x',-38)).T+W['spine'][0]@V(.1,5.45,2.15)+W['spine'][1])
        return tela(J_(quarto(),na_tv(lambda:briga_tv(u+1.0),150,84),plateia_(t),cr,(pr,*prancheta_()[1:])),mix((3.2,12.8,25.5),(.6,11.9,20.5),z),mix((-.6,9.4,-4),(-.6,10.2,-5),z),50,'testes',TV+[(-7,8,4,.55,.42,.30,10)],t=t,cen=(0,7,-2),ext=20)
    if u<c2:   # por cima do ombro: AMIZADE riscada
        x=u-c1;z=sm(x/(c2-c1));mal=e('mal')-.06;k=rampa(u,mal,mal+.34);PC=V(.15,5.35,-2.15);R=rot('x',-40);w=1.02;pt=V(mix(-w,w,k),.42+.10*math.sin(k*9),.12);sz=1.;tp=R@pt+PC
        an=.30*(1-rampa(u,mal-.25,mal));tp=tp+R@V(.35,-.1,.0)*an*2+V(0,an*.6,0);p=idle(t,spine=(4,0,0),head=(20,0,0));q,I_=criador_(t,p,(0,0,0),180,1.,'#17141f',hand=(('L',alvo(p,(0,0,0),180,PC+R@V(-1.28,-.75,.05))),('R',alvo(p,(0,0,0),180,tp+R@V(.38,-.42,.42)))),maos={'L':'segurar','R':'pinca'});m=M();cb=R@V(.38,-.42,.42)+tp;box(m,tp+(cb-tp)*.62,(.12,np.linalg.norm(cb-tp)*1.35,.12),'x',srgb('#c4202a'),align(V(0,1,0),cb-tp))
        pg=J_(prancheta_(),put(_texto('AMIZADE',2.05,.42,'#2a2330'),(0,.42,.07)),put(linhas_(1.9,1.25,4),(0,-.72,.07)),risco_([(-w,.42,.12),(-.5,.54,.12),(0,.40,.12),(.5,.52,.12),(w,.44,.12)],k,.13))
        q=tuple(v[(q[0][...,1].max(1)<6.5)&((q[0][...,1].max(1)<5.6)|(q[0][...,2].min(1)<-1.25))] for v in q)   # pelos olhos dele: sem a cabeca na frente
        return tela(J_(quarto(),na_tv(lambda:briga_tv(u+1.0),90,50),q,put(pg,PC,R=R),static(m)),mix((.4,10.1,-.55),(.2,9.6,-.75),z),mix((.12,5.3,-2.35),(.12,5.4,-2.3),z),52,'testes',[(0,12,-3,.45,.60,.85,20),(2.5,9,2,.26,.20,.13,9)],t=t,cen=(0,5,-2),ext=9)
    x=u-c2;z=sm(x/(D-c2));ru=e('ruim')-.30;PX=V(12.4,0,-7.1);se=rampa(x,0,.55)   # escorrega pela parede e senta
    p=pm(idle(t,head=(22,0,0),spine=(-2,0,0),thighL=(-30,0,5),thighR=(-26,0,-5),shinL=(32,0,0),shinR=(28,0,0)),dict(nochao(t),head=(mix(24,-17,rampa(x,.55,.95)),24*rampa(u,ru+.35,ru+.8),0),spine=(-7,0,0),thighL=(-94,0,10),shinL=(12,0,0),footL=(0,0,6),thighR=(-122,0,-8),shinR=(104,0,0)),se);p['bob']=max(-3.3,assenta(p)['bob'])
    q,I_=criador_(t,p,tuple(PX),0,1.,'#1b1826',hand=(('L',mix((1.5,4.2,.6),(1.35,4.35,1.75),se)),('R',mix((-1.5,4.2,.6),(-1.0,5.0,2.05),se))),maos='solta')
    m=put(J_(prancheta_(),put(_texto('AMIZADE',2.05,.42,'#2a2330'),(0,.42,.07)),risco_([(-1.02,.42,.12),(-.5,.54,.12),(0,.40,.12),(.5,.52,.12),(1.02,.44,.12)],1,.13)),(10.2,.16,-3.6),R=rot('y',20)@rot('x',-90))
    en=rampa(x,.15,1.15);xd=mix(21.5,16.3,en);aj=rampa(x,1.05,1.40);of=rampa(u,ru,ru+.40);ZD=-5.6;pd=pm(walk(xd*1.3,.95),agachado(t,1.,spine=(14,0,0),head=(-2,-6,0)),aj);yd=-90;o=(xd,0,ZD);ld=V(PX[0]+2.25,4.0+.05*math.sin(t*2),ZD-.1);h=[('R',tuple(mix((-1.35,4.3,.9),alvo(pd,o,yd,ld),of)))]
    if aj>.98: pd=assenta(pd)
    qd,W=dk(pd,mixe(expr('neutro'),expr('triste'),rampa(x,.9,1.4)),o,yd,t,wind=.2,fala=False,hand=h,maos={'R':'pinca','L':'solta'});c,_=palma(W,'R',.10,.30);le=M();cw=srgb('#f3eee2')
    for i in range(5):
        a0,a1=(i-2.5)*.30,(i-1.5)*.30;f=lambda a,b:c+V(a*(1-.6*(1+b)),b*1.4,.10*math.sin(a*5+t*2)*(-b));k=cw*(1.05 if i%2 else .90);le.quad(f(a0,0),f(a1,0),f(a1,-1),f(a0,-1),k,'x',v=0);le.quad(f(a0,-1),f(a1,-1),f(a1,0),f(a0,0),k,'x',v=0)
    return tela(J_(quarto(),q,m,qd,galo(W),static(le)),mix((9.6,6.6,10.4),(11.2,6.4,7.8),z),mix((13.2,4.3,-7),(14.1,4.4,-7),z),48,'testes',[(0,12,-2,.55,.75,1.05,18),(11,9.5,1.5,1.35,1.06,.72,15)],t=t,cen=(14,4,-6),ext=11)
# ---- 3. o mural de desculpas
DESC_L=['DESCULPA','SORRY','PERDÓN','PARDON','SCUSA','GOMEN','DÉSOLÉ','FÖRLÅT','ENTSCHULDIGUNG','UNDSKYLD','SORRY!','DESCULPA!']
def _bilhetes():
    r=np.random.default_rng(12);L=[]
    for j in range(5):
        for i in range(9): L.append((-14.6+3.55*i+r.uniform(-.35,.35)+(1.3 if j%2 else 0),4.3+2.75*j+r.uniform(-.25,.25),r.uniform(-9,9),(i*5+j*7)%len(DESC_L),int(r.integers(5))))
    return L
def bilhete_(txt,cor='#f3e6c4',w=3.0,h=2.2):
    m=M();box(m,(0,0,0),(w,h,.06),'x',srgb(cor));m.tri(V(w/2-.5,-h/2-.01,.05),V(w/2+.01,-h/2-.01,.05),V(w/2+.01,-h/2+.5,.05),srgb(cor)*.7,'x');lathe(m,[(0,.16),(.14,.12)],'x',srgb('#c4202a'),(0,h/2-.22,.05),rot('x',90),seg=8);return J_(static(m),put(_texto(txt,w*.84,.56,'#3a2430'),(0,.18,.05)),put(linhas_(w*.62,.42,2,'#a08f86'),(0,-.52,.045)))
@unico
def mural_d():
    """parede de madeira coberta de pedidos de desculpa, no plano z=0, chao em y=0"""
    m=M();r=np.random.default_rng(4);w=srgb('#7a5238');[box(m,(-21+2.1*i,9.5,-.30),(2.04,21,.4),'x',w*r.uniform(.82,1.14)) for i in range(21)];[box(m,(0,y,-.02),(46,.7,.5),'x',w*1.35) for y in(2.2,18.4)]
    L=[static(m),areal(False)]+[put(bilhete_(DESC_L[k],('#f3e6c4','#f6d9a4','#dfe6d6','#f3cdb4','#d6dfe8')[c]),(x,y,.05+.02*(i%4)),R=rot('z',g)) for i,(x,y,g,k,c) in enumerate(_bilhetes()) if not (1.9<x<6.4 and 4.0<y<8.2)];return J_(*L)
def ponta_pe(t,k=1.,**a):
    """na ponta dos pes, esticado"""
    d=idle(t,spine=(-4*k,0,0),head=(-18*k,0,0));d['bob']=.34*k;d.update(a);return d
def s_desculpa(u,D,t):
    """parede cheia de DESCULPA em varias linguas; ele le andando, o estranho prega mais um na ponta dos pes, ele toca o galo e olha para a camera"""
    e=em_('desculpa');c1=e('estranho')-.22;c2=e('foi')-.42;PB=V(4.1,5.6,.12);ba=[e('perdeu')-1.05+.34*i for i in range(4)]
    def estranho(col=True):
        g=max([0]+[1-abs(u-b)/.10 for b in ba]);b=ponta_pe(t,1.-rampa(u,c2-.7,c2-.4),spine=(-2,0,0),head=(-18,-62*rampa(u,c2-.75,c2-.35),0));o=V(4.2,0,1.75);A=PB+V(.25,.78,.16);h=(('R',alvo_v(b,o,180,A+V(.02,0,.35*(1-g)))),('L',alvo_v(b,o,180,PB+V(-.95,.15,.12))));q=viajante(b,'normal',tuple(o),180,t,hand=h,maos={'R':'punho','L':'aberta'},pulso={'L':((0,1,.2),(0,.1,1))},vento=(.35,.05,.25),lenco=8);return q[0]
    novo=put(bilhete_('DESCULPA','#fff2c8'),PB,R=rot('z',3*math.sin(t*4)*(u<ba[0])))
    fi=[(-6,10,12,.9,.70,.45,20),(6,8,10,.7,.55,.38,16)]
    if u<c1:   # anda ao lado da parede, lendo
        z=sm(u/c1);pa=e('gente')-.05;x=mix(-8.2,-3.3,min(1,u/pa));k=rampa(u,pa-.08,pa+.22);vr=rampa(u,e('desculpa')-.15,e('desculpa')+.25);p=pm(walk(x*1.05,.95,head=(-5,30,0)),idle(t,head=(-7,18,-13*vr),spine=(0,6,0)),k);ap=V(-1.0,7.35,.35);yw=mix(90,128,k)
        h=(('L',tuple(mix((1.4,4.4,.6),alvo(p,(x,0,3.2),yw,ap),rampa(u,pa+.15,pa+.5)))),);q,W=dk(p,mixe(expr('neutro'),expr('curioso'),rampa(u,.3,.7)),(x,0,3.2),yw,t,wind=.35,fala=False,hand=h,maos={'L':(('solta'),('apontar'),k),'R':'solta'})
        return tela(J_(mural_d(),q,galo(W)),mix((3.4,7.8,17.0),(6.4,8.0,14.2),z),mix((-5.7,7.5,1),(-2.3,7.5,1),z),47,'duna',fi,t=t,cen=(-3,6,2),ext=13)
    if u<c2:   # o estranho prega mais um; ele encosta no galo
        x=u-c1;z=sm(x/(c2-c1));tc=e('caminho')-.62;k=rampa(u,tc,tc+.35);lo=rampa(u,tc+.55,tc+.9);yd=56;o=(-1.2,0,3.6);p=idle(t,spine=(5,0,0),head=(mix(4,-2,k),mix(12,-20,k)+16*lo,5-10*k));C=mats(p,o,yd)['head'];g=C[0]@V(.70,8.75,1.62)+C[1];h=(('L',tuple(mix((1.5,4.3,.4),alvo(p,o,yd,g),k))),)
        q,W=dk(p,mixe(expr('surpreso',ab=.12),expr('curioso'),k),o,yd,t,wind=.3,fala=False,hand=h,maos={'L':('solta','apontar',k),'R':'solta'},pulso={'L':((-.35,.9,-.35),(0,0,-1),k)} if k>.5 else None)
        return tela(J_(mural_d(),novo,estranho(),q,galo(W)),mix((4.6,7.4,20.6),(4.0,7.3,18.4),z),mix((1.5,5.9,0),(1.35,6.0,0),z),49,'duna',fi,t=t,cen=(2,5,2),ext=11)
    x=u-c2;z=sm(x/(D-c2));ab=rampa(x,.18,.55);p=idle(t,spine=(3,0,0),head=(1-4*ab,5*math.sin(t*1.3),7*ab));o=(0,0,6.4);h=(('L',tuple(mix((1.5,4.3,.4),(2.6,5.9,1.1),ab))),('R',tuple(mix((-1.5,4.3,.4),(-2.6,5.9,1.1),ab))))
    q,W=dk(p,expr('curioso'),o,0,t,wind=.3,hand=h,maos='aberta',pulso={'L':((.8,.3,.6),(0,1,.35),ab),'R':((-.8,.3,.6),(0,1,.35),ab)})
    return tela(J_(mural_d(),q,galo(W)),mix((.6,8.0,20.6),(.3,8.2,17.6),z),mix((0,7.4,6),(0,7.6,6),z),44,'duna',[(3,10,14,.9,.72,.5,16)],t=t,cen=(0,6,5),ext=9)
# ---- 4. o deserto
@unico
def ladeira(ang=-24,L=150,W_=90,seed=3):
    """encosta de areia lisa que desce para +x; a linha por onde ele escorrega passa em (0,0,0)"""
    m=M();r=np.random.default_rng(seed);nx,nz=60,34;c=srgb('#dca65c');k=math.tan(math.radians(ang));X=np.linspace(-L*.35,L*.65,nx);Z=np.sign(np.linspace(-1,1,nz))*np.abs(np.linspace(-1,1,nz))**1.4*W_;g=[[V(x+r.uniform(-.8,.8),x*k+(.55*math.sin(x*.21+z*.16)+r.uniform(-.12,.12))*min(1,abs(z)/5)+max(0,-z-6)*.16,z+r.uniform(-.3,.3)*(abs(z)>4)) for z in Z] for x in X]
    for i in range(nx-1):
        for j in range(nz-1): m.quad(g[i][j],g[i][j+1],g[i+1][j+1],g[i+1][j],c*(1.+.07*math.sin(i*1.9)+.04*(j%2)),'x',v=.04)
    return static(m)
@unico
def crista():
    """duna de perto, que a camera passa por cima"""
    m=M();r=np.random.default_rng(6);n=30;c=srgb('#d79f55');P=[(z,y) for z,y in((13,-1.),(9,2.2),(5.5,4.6),(2.8,6.2),(.9,7.0),(0,7.25),(-1.2,6.7),(-4,4.6),(-8,1.9),(-13,-1.))];g=[[V((i-n/2)*2.6,y*(1+.10*math.sin(i*.55)+.06*math.sin(i*1.3))+r.uniform(-.06,.06),z+1.6*math.sin(i*.42)) for z,y in P] for i in range(n+1)]
    for i in range(n):
        for j in range(len(P)-1): m.quad(g[i][j],g[i+1][j],g[i+1][j+1],g[i][j+1],c*(1.05 if i%2 else .97)*(1. if j<5 else .84),'x',v=.03)
    return static(m)
def surfe(t,k=1.):
    """escorregando em pe na areia, joelhos dobrados, bracos equilibrando"""
    b=math.sin(t*5.3);return idle(t,bob=-.62+.10*math.sin(t*9),root=(0,0,-8+3*b),hips=(0,-52,0),spine=(12,26,4*b),head=(-6,30,2*b),thighL=(-40,0,16),shinL=(44,0,0),footL=(0,0,-6),thighR=(-22,0,-20),shinR=(50,0,0),footR=(-22,0,0),armL=(-20,0,68+14*b),armR=(-10,0,-74+14*b),foreL=(-20,0,0),foreR=(-26,0,0))
@unico
def placa_vazia():
    m=M();c=srgb('#8a5c36');lathe(m,[(-.6,.22),(8.4,.18)],'x',c*.8,seg=6);box(m,(0,7.2,.20),(5.0,3.0,.24),'x',c*1.15);[box(m,(0,7.2+s_*1.42,.30),(5.1,.22,.12),'x',c*.8) for s_ in(-1,1)];[box(m,(x,7.2,.36),(.2,.2,.1),'x',srgb('#4a4650')) for x in(-2.1,2.1)];return static(m)
def s_deserto(u,D,t):
    """a camera passa por cima da duna e o deserto se abre; ele escorrega em pe, procura a espada que nao esta la, le uma placa vazia e ve um pontinho azul no horizonte"""
    e=em_('deserto');c1=e('você')-.12;c2=e('não')-.16;c3=e('caminho')-.42
    if u<c1:
        z=sm(u/(c1*.92));eye,at=mix((0,6.6,60.5),(0,17.5,57),z),mix((0,9.4,30),(0,8.6,0),z);cn,pl=areal_((0,15,57),(0,9,0),46,.40);s_=u*11;k=-20;P=V(-13+s_*.72,0,-3+s_*.35);y=max(.02,alt_duna(P[0],P[2]));du=M()
        q,W=dk(surfe(t),'feliz',tuple(P+V(0,y,0)),62,t,wind=1.1,back=1.2,fala=False,sem=('sword',));gr=lambda a:1-min(1,max(0,a))
        return tela(J_(cn,put(crista(),(0,0,44)),q,spray(P+V(-.6,y,-.3),t,26,1.2,3,(-.8,0,-.4))),eye,at,46,'duna',(),luz=raio_monte(eye,at,46,pl,1.,t),t=t,cen=(0,2,10),ext=46)
    if u<c2:   # escorregando
        x=u-c1;z=sm(x/(c2-c1));sx=-20+17*x;k=math.tan(math.radians(-24));P=V(sx,sx*k,0);eye=P+mix((9.5,3.4,15.5),(7.0,4.6,13.0),z);at=P+V(1.2,4.9,0);p0=(P+V(9.5,3.4,15.5),P+V(1.2,4.9,0));w=onde_monte(eye,at,50,.52,230,-70);mt,pl=monte(w,1.0);baixo=put(areal(False),(40,-52,-60))
        q,W=dkp(surfe(t+.4),expr('feliz',ab=.35),tuple(P),62,t,wind=1.1,back=1.3,fala=False,sem=('sword',),maos='aberta');ps=P+V(-.7,.25,-.1)
        return tela(J_(ladeira(),baixo,mt,q,spray(ps,t,44,1.7,5,(-.85,.35,-.1)),spray(ps+V(.9,-.3,.5),t+.3,30,1.2,8,(-.7,.3,.5))),eye,at,50,'duna',[(P[0]+5,P[1]+8,9,.6,.48,.34,14)],luz=raio_monte(eye,at,50,pl,.9,t),t=t,cen=tuple(P+V(0,3,0)),ext=18)
    if u<c3:   # cade a espada? e a placa nao diz nada
        x=u-c2;z=sm(x/(c3-c2));nd=e('ninguém')-.10;pr=rampa(x,.10,.36)*(1-rampa(u,nd-.15,nd+.10));vz=rampa(u,nd,nd+.30);da=rampa(u,e('nada')-.30,e('nada')+.05);o=(-1.25,0,1.2);yw=mix(14,38,vz);ap=math.sin(t*13)*pr
        p=idle(t,spine=(-3*pr,-20*pr,0),head=(4*pr-12*vz*(1-da),-40*pr+24*vz*(1-da)-10*da,-6*da));h=(('R',tuple(mix(mix((-1.5,4.2,.4),(-1.55+.22*ap,7.9+.25*ap,-1.0),pr),(-2.5,5.8,1.2),da))),('L',tuple(mix((1.5,4.2,.4),(2.5,5.8,1.2),da))))
        q,W=dk(p,mixe(mixe(expr('neutro'),expr('surpreso',ab=.1),pr),expr('ironico'),da),o,yw,t,wind=.5,fala=False,sem=('sword',),hand=h,maos={'R':('garra','aberta',da),'L':('solta','aberta',da)},pulso={'R':((-.8,.35,.5),(0,1,.3),da),'L':((.8,.35,.5),(0,1,.3),da)} if da>.02 else None)
        eye,at=mix((1.8,6.6,19.0),(1.2,6.8,17.0),z),(.5,6.0,0);cn,pl=areal_((1.4,6.7,15.4),(.6,6.2,0),48,.60);return tela(J_(cn,q,put(placa_vazia(),(2.9,0,-1.3),-16,1.,rot('y',-16)@rot('z',5+1.*math.sin(t*2)))),eye,at,48,'duna',[(-3,9,9,.55,.45,.32,14)],luz=raio_monte(eye,at,48,pl,.9,t),t=t,cen=(0,4,0),ext=13)
    x=u-c3;z=sm(x/(D-c3));o=(1.55,0,2.0);ve=rampa(u,e('aparecer')-.1,e('aparecer')+.35);p=pm(walk(x*6.2,.9),idle(t,spine=(5*ve,0,0),head=(-4,14*ve,0)),rampa(x,.35,.65));h=(('L',tuple(mix((1.5,4.3,.4),(.55,8.35,1.75),ve))),) if ve>.02 else None
    q,W=dk(p,'curioso',(o[0],0,o[2]+1.6*(1-min(1,x/.6))),180,t,wind=.6,fala=False,sem=('sword',),hand=h,maos={'L':'reta','R':'solta'},pulso={'L':((-1,.05,.25),(0,-1,.1),ve)} if ve>.3 else None)
    eye,at,fov=mix((-.9,7.6,12.6),(-1.7,6.4,5.4),z),mix((-.6,6.7,-6),(-2.7,4.7,-28),z),mix(48,25,z)[()];cn,pl=areal_((-.9,7.6,12.6),(-.6,6.7,-6),48,.56);d=mix(74,28,min(1,x/(D-c3)));vo=V(mix(-3.4,-8.3,(d-28)/46),0,-d);vo[1]=alt_duna(vo[0],vo[2])+.05;v=viajante(walk(d*1.55,1.),'normal',tuple(vo),4,t,caj={},vento=(-.9,.2,-.1),lenco=11)[0]
    return tela(J_(cn,q,v),eye,at,fov,'duna',[(0,9,8,.5,.42,.30,13)],luz=raio_monte(eye,at,fov,pl,.9,t),t=t,cen=(-1,3,-6),ext=26)

# ---- 5. os panos
@unico
def _pano1(i=0): return pano_b((0,0,0),i*.9,i,1.,1.,np.eye(3))
def panos_(P,t,s=1.,seed=4,k=1.):
    """muitos panos soltos: P (n,3) lugares; cada um com o seu giro"""
    r=np.random.default_rng(seed);L=[]
    for i,p in enumerate(P):
        a=r.uniform(-1,1,3);q=_pano1(i%5);L.append(put((q[0],q[1],q[2]*k),p,s=s*r.uniform(.85,1.2),R=eul(a[0]*38+12*math.sin(t*2.1+i),a[1]*180+16*math.sin(t*1.1+i),a[2]*30+9*math.cos(t*1.9+i))))
    return J_(*L)
@unico
def morro_panos(r0=5.,alto=3.6,n=120,seed=3):
    """monte de panos amontoados, com o pe em y=0"""
    r=np.random.default_rng(seed);m=M();lathe(m,[(-.3,r0*.92),(alto*.45,r0*.62),(alto*.82,r0*.26),(alto*.95,.05)],'x',srgb('#7a2620'),seg=11);L=[static(m)]
    for i in range(n): a=r.uniform(0,6.283);d=r0*math.sqrt(r.random());q=_pano1(i%5);L.append(put((q[0],q[1]*r.uniform(.75,1.1),q[2]*.55),(d*math.sin(a),alto*max(0,1-d/r0)**.86+.10,d*math.cos(a)),s=r.uniform(.8,1.15),R=rot('y',math.degrees(a))@rot('x',34*min(1,d/r0*1.6)+r.uniform(-24,24))@rot('y',r.uniform(0,360))@rot('z',r.uniform(-24,24))))
    return J_(*L)
@unico
def pedra_(rx=2.3,h=5.6,rz=1.9,seed=5,cor='#a8744a'):
    """pedra alta do deserto, pe em y=0"""
    m=M();r=np.random.default_rng(seed);n=11;Y=[-.4,.6,1.9,3.3,4.6,5.3,5.6];K=[1.16,1.08,1.,.93,.80,.55,.05];g=[[V(rx*k*r.uniform(.90,1.10)*math.sin(2*math.pi*(i+.5*(j%2))/n),y*h/5.6+r.uniform(-.12,.12)*(j>0),rz*k*r.uniform(.90,1.10)*math.cos(2*math.pi*(i+.5*(j%2))/n)) for i in range(n)] for j,(y,k) in enumerate(zip(Y,K))];c=srgb(cor)
    for j in range(len(Y)-1):
        for i in range(n): m.quad(g[j][i],g[j][(i+1)%n],g[j+1][(i+1)%n],g[j+1][i],c*(.80+.07*j)*(1.07 if i%2 else .94),'x',v=.04)
    return static(m)
def rabinho(W,t,s=.62):
    """a ponta do pano que ficou para fora do chapeu"""
    A,b=W['head'];q=_pano1(1);return put(q,A@V(-1.35,8.55,.95)+b,s=s,R=A@rot('y',-40)@rot('x',52+7*math.sin(t*3)))
def s_panos(u,D,t):
    """ele esconde um pano no chapeu e o estranho abraca outro; os dois andam de costas e batem na mesma pedra; chove pano e eles se cruzam sem olhar"""
    e=em_('panos');c1=e('resultado')-.18;c2=e('outro')-.10;c3=e('aí')-.12;c4=e('briga')-.16
    if u<c1:
        z=sm(u/c1);pg=.62;su=rampa(u,1.0,1.5);ol=rampa(u,1.5,1.75)*(1-rampa(u,2.35,2.6));es=rampa(u,2.35,2.75);ds=rampa(u,3.0,3.25);o=(-1.35,0,3.0);b=agachado(t,1.,spine=(34,0,0),head=(-6,0,0))
        p=pm(b,idle(t,head=(2,34*math.sin((u-1.5)*6.6)*ol,0),spine=(4,0,0)),su);p=assenta(p) if su<.02 else p;PP=V(-1.9,1.9+.12*math.sin(u*5),5.0);h=[('R',tuple(mix(mix(alvo(p,o,8,PP),(-.45,5.1,2.0),su),(-1.42,8.05,1.35),es*(1-ds))))];h[0]=('R',tuple(mix(h[0][1],(-1.4,4.4,.7),ds)));h.append(('L',tuple(mix((1.45,4.3,.5),(1.75,8.0,.9),es*(1-ds)))))
        q,W=dk(p,mixe(expr('feliz'),expr('ironico'),rampa(u,1.5,1.9)),o,8,t,wind=.4,fala=False,sem=('hat','sword'),hand=tuple(h),maos={'R':'pinca','L':('solta','aberta',es*(1-ds))});c,_=palma(W,'R',.12,.25);L=[q,no_chapeu(W,.62*es*(1-ds),(-13*es*(1-ds),0,0))]
        L.append(put(_pano1(1),PP if u<pg else c+V(0,-.35,.1),s=.9,R=rot('y',20+10*math.sin(u*4))@rot('x',mix(0,62,su))) if ds<.3 else rabinho(W,t))
        g=.5+.5*math.sin(t*2.3);v,I_=viajante(idle(t*1.3,spine=(4,0,7*math.sin(t*2.3)),head=(10,0,9*math.sin(t*2.3))),'feliz',(3.5,0,-3.6),-24,t,hand=(('R',(-.25,5.0,1.95)),('L',(.35,5.4,1.95))),maos='segurar',vento=(-.55,.05,-.2),lenco=8);L+=[v,put(_pano1(2),(I_['mao']['R']+I_['mao']['L'])/2+V(0,.1,.35),s=.82,R=rot('y',-24)@rot('x',80)@rot('z',7*math.sin(t*2.3)))]
        r=np.random.default_rng(8);PS=[V(r.uniform(-9,9),1.0+.5*r.random()+.22*math.sin(t*1.8+i),r.uniform(-22,1)) for i in range(26)];PS=[q for q in PS if not(-3.4<q[0]<.6 and q[2]>-3) and not(1.8<q[0]<5.4 and -5.6<q[2]<-1.4)]
        eye,at=mix((1.6,7.6,19.6),(.9,7.6,16.8),z),mix((.5,5.4,0),(.2,6.1,0),z);cn,pl=areal_((1.6,7.6,19.6),(.5,5.4,0),50,.60);return tela(J_(cn,*L,panos_(PS,t,1.05)),eye,at,50,'duna',[(-3,9,10,.5,.42,.3,14)],luz=raio_monte(eye,at,50,pl,.9,t),t=t,cen=(0,3,0),ext=16)
    if u<c2:   # congelam, e comecam a andar de costas
        x=u-c1;z=sm(x/(c2-c1));an=max(0,x-.62);d=2.0*an;k=rampa(x,.62,.85);o=(-2.5-d,0,1.0);p=pm(idle(t,spine=(-7,0,0),head=(0,0,0)),walk(-d*1.05,.85,spine=(-5,0,0),head=(2,0,0)),k);cg=rampa(x,.02,.14)
        q,W=dk(p,mixe(expr('surpreso'),expr('serio'),rampa(x,.7,1.0)),o,84,t,wind=.4,fala=False,sem=('sword',),hand=(('R',tuple(mix((-1.5,4.4,.5),(-1.75,8.1,.95),rampa(x,.2,.5)))),('L',tuple(mix((1.5,4.4,.5),(1.6,5.6,1.7),cg)))),maos='aberta')
        ov=(3.0+d*.95,0,1.0);v,I_=viajante(pm(idle(t,spine=(-5,0,0)),walk(-d*1.6,.9,spine=(-4,0,0)),k),'espanto' if x<.75 else 'desconfiado',ov,-84,t,hand=(('R',(-.25,5.0,1.95)),('L',(.35,5.4,1.95))),maos='segurar',vento=(.55,.05,-.4),lenco=8)
        eye,at=mix((.2,6.6,21.5),(.1,6.2,19.6),z),(.1,4.9,0);cn,pl=areal_((.2,6.6,21.5),(.1,4.9,0),52,.50);return tela(J_(cn,q,rabinho(W,t),v,put(_pano1(2),(I_['mao']['R']+I_['mao']['L'])/2+V(-.2,.1,0),s=.82,R=rot('y',-84)@rot('x',80))),eye,at,52,'duna',[(0,9,12,.45,.38,.28,15)],luz=raio_monte(eye,at,52,pl,.9,t),t=t,cen=(0,3,0),ext=14)
    if u<c3:   # e batem na mesma pedra
        x=u-c2;bt=e('roubado')-.02;z=sm(x/(c3-c2));f=min(1,x/(bt-c2));y=u-bt;pu=max(0,1-abs(y-.20)/.20) if y>0 else 0;xd=mix(7.4,2.95,f)+.35*rampa(y,.02,.2);xv=-mix(7.0,2.75,f)-.3*rampa(y,.02,.2);su=rampa(y,0,.07);o=(xd,1.1*pu,1.0)
        p=pm(walk(-xd*-1.05,.85,spine=(-5,0,0),head=(2,0,0)),idle(t,spine=(-10,0,0),head=(-8,-46*rampa(y,.25,.42),0),armL=(-60,0,40),armR=(-60,0,-40),foreL=(-60,0,0),foreR=(-60,0,0)),su);q,W=dkp(p,mixe(expr('serio'),expr('surpreso',ab=.5),su),o,86,t,wind=.4,fala=False,sem=('sword',),hand=(('R',(-1.75,8.1,.95)),) if su<.5 else None,maos='aberta')
        pv=pm(walk(-xv*1.6,.9,spine=(-4,0,0)),idle(t,spine=(-8,0,0),head=(-6,44*rampa(y,.25,.42),0),armL=(-150,0,30),armR=(-150,0,-30)),su);v,I_=viajante(pv,'desconfiado' if y<0 else 'espanto',(xv,.9*pu,1.0),-86,t,hand=(('R',(-.25,5.0,1.95)),('L',(.35,5.4,1.95))) if su<.5 else None,maos='segurar' if su<.5 else 'aberta',vento=(.2,.1,-.5),lenco=7)
        c=(I_['mao']['R']+I_['mao']['L'])/2+V(-.2,.1,0);pa=put(_pano1(2),c if y<=0 else V(-2.9-1.5*min(1,y*1.6),2.8+5*y-9*y*y if y<.75 else 1.5,1.6),s=.82,R=rot('y',-84+300*max(0,y))@rot('x',80));tb=3.*math.exp(-9*y)*math.sin(y*55) if y>0 else 0
        eye,at=mix((.3,6.6,23.6),(.2,6.2,21.6),z),(.1,4.8,0);cn,pl=areal_((.3,6.6,23.6),(.1,4.8,0),50,.62);return tela(J_(cn,put(pedra_(),(0,0,.6),0,1.,rot('z',tb)),q,rabinho(W,t),v,pa,poeirao((0,2.,1.6),y,34,4,.22,.7,'#e0b071',.45)),eye,at,50,'duna',[(0,9,12,.5,.42,.3,15)],luz=raio_monte(eye,at,50,pl,.9,t),t=t,cen=(0,3,0),ext=13,shake=.22*max(0,1-y/.22)*(y>0))
    r=np.random.default_rng(21);N=90;A=r.random((N,4));ch=e('botou')-.30;cai=lambda n,y0,zz,w:[V((a[0]-.5)*w,y0-(((u-ch)*(7+5*a[1])+a[2]*y0)%(y0+1)) ,mix(zz[0],zz[1],a[3])) for a in A[:n] if (u-ch)*(7+5*a[1])+a[2]*y0>y0*a[2]+0]
    if u<c4:
        x=u-c3;z=sm(x/(c4-c3));k=rampa(u,ch,c4+.1);p=idle(t,head=(-22*rampa(u,ch-.1,ch+.2),-6,0),spine=(-3,0,0));q,W=dk(p,expr('surpreso',ab=.3),(1.75,0,1.),-12,t,wind=.4,fala=False,sem=('sword',),hand=(('L',(2.1,5.9,1.7)),('R',(-2.1,5.9,1.7))),maos='aberta',pulso={'L':((.3,.2,1),(0,1,0)),'R':((-.3,.2,1),(0,1,0))})
        v,I_=viajante(idle(t,head=(-24*rampa(u,ch,ch+.25),8,0),spine=(-3,0,0)),'espanto',(-2.35,0,1.6),14,t,hand=(('L',(1.6,5.9,1.7)),('R',(-1.6,5.9,1.7))),maos='aberta',vento=(-.5,.1,-.4),lenco=8)
        mo=[put(morro_panos(5.,3.6,120,i),(x_,-4.0*(1-k),z_),40*i,s_) for i,(x_,z_,s_) in enumerate(((-7.5,-6,1.2),(6.8,-8,1.5),(.2,-13,1.7)))]
        eye,at=mix((.2,3.2,18.2),(.1,3.8,16.4),z),mix((0,6.6,0),(0,6.2,0),z);cn,pl=areal_((.2,3.2,18.2),(0,6.6,0),52,.56);return tela(J_(cn,q,v,*mo,panos_(cai(66,17,(-9,4.5),17),t,1.0)),eye,at,52,'duna',[(0,9,10,.5,.42,.3,15)],luz=raio_monte(eye,at,52,pl,.9,t),t=t,cen=(0,3,0),ext=16)
    x=u-c4;z=sm(x/(D-c4));v_=x/(D-c4);xd=mix(-5.0,3.6,v_);xv=mix(5.4,-4.7,v_);bl=.5+.5*math.sin(t)
    q,W=dk(walk(xd*1.05,.75,head=(7,0,0),spine=(7,0,0)),expr('vazio'),(xd,0,2.6),90,t,wind=.25,fala=False,sem=('sword',),hand=(('L',(.75,4.7,1.95)),('R',(-.55,4.9,2.0))),maos='segurar');ch_=(palma(W,'L',.1)[0]+palma(W,'R',.1)[0])/2;L=[q,rabinho(W,t)]+[put(_pano1(i),ch_+V((i%2)*.3-.1,.25*i-.1,(i-1)*.5),s=.85,R=rot('y',90+30*i)@rot('x',70-22*i)) for i in range(4)]
    v,I_=viajante(walk(-xv*1.6,.8,head=(8,0,0)),'desconfiado',(xv,0,-.2),-90,t,hand=(('R',(-.25,5.0,1.95)),('L',(.35,5.2,1.95))),maos='segurar',vento=(.6,.0,-.1),lenco=9);cv=(I_['mao']['R']+I_['mao']['L'])/2;L+=[v]+[put(_pano1(i+1),cv+V(-.1,.2*i,(i-1)*.35),s=.7,R=rot('y',-90+30*i)@rot('x',72-20*i)) for i in range(3)]
    L+=[put(morro_panos(5.,3.6,120,i),(x_,0,z_),40*i,s_) for i,(x_,z_,s_) in enumerate(((-6.8,-6,1.25),(6.4,-7,1.5),(.0,-14,1.9),(-14,-16,1.8)))]
    eye,at=mix((.6,6.8,20.2),(-.4,7.4,22.6),z),(0,5.0,0);cn,pl=areal_((.6,6.8,20.2),(0,5.,0),50,.56);return tela(J_(cn,*L,panos_(cai(34,17,(-12,-2),20),t,1.0)),eye,at,50,'duna',[(0,9,12,.5,.42,.3,15)],luz=raio_monte(eye,at,50,pl,.9,t),t=t,cen=(0,3,0),ext=16)
# ---- 6. empurrar para subir junto
def palito(P,k=1.,cor='#2a2330',w=.075,cab=.135):
    """boneco de palito desenhado no papel. P: dict com pe1, pe2, quadril, ombro, mao1, mao2 e cabeca (x,y)"""
    q=[];z=.10
    for a,b in(('pe1','quadril'),('pe2','quadril'),('quadril','ombro'),('ombro','mao1'),('ombro','mao2')): q.append(risco_([(*P[a],z),(*P[b],z)],k,w,cor,.02))
    x,y=P['cabeca'];q.append(risco_([(x+cab*math.cos(a),y+cab*math.sin(a),z) for a in np.linspace(0,6.6,15)],k,w,cor,.02));return J_(*q)
def _pal(x,y,ma=(.34,-.1),inc=0.,s=1.,a=.18):
    f=lambda i,j:(x+s*(i+inc*j),y+s*j);return dict(pe1=f(-a,0),pe2=f(a,0),quadril=f(0,.42),ombro=f(0,.86),mao1=(f(0,.86)[0]+s*ma[0],f(0,.86)[1]+s*ma[1]),mao2=(f(0,.86)[0]+s*ma[0]*.8,f(0,.86)[1]+s*(ma[1]-.14)),cabeca=f(0,1.10))
QD=lambda e:[e('você')-.20,e('sabe')-.12,e('sabe')+.30,e('deu')-.10]   # as quedas
def s_placar(u,D,t):
    """na prancheta, um boneco empurra o outro pedra acima; na realidade os dois se derrubam no buraco, e a ultima queda e abracada; uma sombra afasta o outro controle no sofa"""
    e=em_('placar');Q=QD(e);c1=Q[0]-.12;c2=e('teve')-.16
    if u<c1:   # o plano
        z=sm(u/c1);tr_=rampa(u,.10,.75);em1=rampa(u,e('empurrar'),e('subirem')+.35);ju=rampa(u,e('juntos')-.35,e('juntos')+.25);p=idle(t,head=(-4,6*math.sin(t*1.4),4*math.sin(t*1.1)),spine=(-3,0,0));o=(0,0,0);PC=V(0,5.35,2.55)
        q,I_=criador_(t,p,o,0,1.,'#17141f',hand=(('L',alvo(p,o,0,PC+V(1.42,-.55,-.05))),('R',alvo(p,o,0,PC+V(-1.42,-.55,-.05)))),maos='segurar')
        L=[prancheta_(),risco_([(-1.10,-1.30,.10),(-.05,-1.30,.10),(-.02,.12,.10),(1.10,.14,.10)],tr_,.09,'#a8642c',.02)]
        yb=mix(-1.27,.17,sm(em1*1.0));xb=mix(-.42,.42,rampa(em1,.62,1.));pa=_pal(mix(-.86,.0,0),-1.27,(mix(.30,.36,em1),mix(-.05,.42,em1)),.10*em1,.62);xa=mix(-.86,.86-.02,rampa(ju,.45,1.));ya=mix(-1.27,.17,rampa(ju,0,.7));pa=_pal(xa,ya,(.32,mix(.42,.30,ju)),0,.62);pb=_pal(xb,yb,(mix(.28,-.28,ju) if ju<1 else .2,.34),0,.62)
        if u>.55: L+=[palito(pa,rampa(u,.55,1.0),'#2f62b4'),palito(pb,rampa(u,.70,1.1),'#c4202a')]
        if ju>.85: L.append(risco_([(-.80,.88,.1),(-.54,.62,.1),(-.08,1.16,.1)],rampa(ju,.85,1.),.11,'#4f8f4a',.02))   # certo
        if .02<em1<.98: L.append(risco_([(-.58,-.35,.1),(-.58,.25,.1),(-.70,.10,.1),(-.58,.25,.1),(-.46,.10,.1)],1,.06,'#e0962c',.1))
        return tela(J_(quarto(),q,put(J_(*L),PC,R=rot('x',-4)@rot('z',1.6*math.sin(t*1.3)))),mix((.9,7.0,11.4),(.2,6.1,8.6),z),mix((0,6.1,1),(0,5.55,1),z),44,'testes',[(0,12,-3,.55,.75,1.05,20),(2.0,8.5,8,.70,.58,.42,11)],t=t,cen=(0,5,0),ext=9)
    if u<c2:   # a realidade
        i=max(j for j in range(4) if u>=Q[j]-.12 or j==0);x=u-Q[i]+.12;q=.14;y=max(0,x-q);z0=-9.05;L=[areal(True),placa_ab((5.3,0,-11.5),-10,t,s=1.2)]
        vo=lambda y,dx=0:(dx*min(1,y*2),1.3*math.sin(min(1,y*2.6)*math.pi)-15*y*y,z0+min(8,11*y));emp=rampa(x,0,q)*(1-rampa(x,.30,.5))
        ca=lambda y:idle(t,root=(38*min(1,y*2.4),0,24*min(1,y*2)),armL=(-30,0,118+18*math.sin(y*30)),armR=(-30,0,-118+18*math.sin(y*30)),foreL=(-20,0,0),foreR=(-20,0,0),thighL=(-50,0,14),shinL=(50,0,0),thighR=(-16,0,-14),shinR=(40,0,0))
        em_p=lambda k:idle(t,spine=(16*k,0,0),head=(-6*k,0,0),thighL=(-18*k,0,4),shinL=(14*k,0,0));hd=lambda k:(('L',(.85,5.8,.6+1.8*k)),('R',(-.85,5.8,.6+1.8*k)))
        if i in(0,2):   # ele derruba o estranho
            d,W=dk(em_p(emp),expr('feliz',ab=.3) if y>.1 else 'ironico',(0,0,z0-2.5+.5*emp),0,t,wind=.4,fala=False,sem=('sword',),hand=hd(emp),maos='aberta');v=viajante(idle(t) if y<=0 else ca(y),'normal' if y<=0 else 'espanto',vo(y,-1.4),0,t,vento=(.2,.9,-.4),lenco=7)[0];L+=[d,v]
        elif i==1:   # o estranho derruba ele
            d,W=dkp(idle(t) if y<=0 else ca(y),'neutro' if y<=0 else expr('surpreso',ab=.6),vo(y,1.4),0,t,wind=.9,fala=False,sem=('sword',));v=viajante(em_p(emp),'normal' if y<=.1 else 'feliz',(-.3,0,z0-2.2+.4*emp),0,t,hand=hd(emp),maos='aberta',vento=(.3,.1,-.8),lenco=7)[0];L+=[d,v]
        else:   # os dois ao mesmo tempo: caem abracados
            k=rampa(x,.05,.24);y=max(0,x-.24);w=vo(y);gi=230*y*y;R=rot('z',gi*.5)@rot('x',55*min(1,y*2.2));c=V(w[0],w[1]+4.4,w[2]);sp=mix(2.6,1.25,k);ab=(('L',(.75,6.0,2.0)),('R',(-.75,6.0,2.0)))
            d,W=dk(idle(t,spine=(8,0,0),head=(-6,-24,0)),mixe(expr('ironico'),expr('surpreso',ab=.6),rampa(x,.2,.32)),(0,0,0),90,t,wind=.5,fala=False,sem=('sword',),hand=ab,maos='aberta');v=viajante(idle(t,spine=(8,0,0),head=(-14,22,0)),'desconfiado' if y<=0 else 'espanto',(0,0,0),-90,t,hand=ab,maos='aberta',vento=(.1,.9*min(1,y*4),-.3),lenco=7)[0]
            L+=[((d[0]+V(-sp,-4.4,0))@R.T+c,d[1],d[2]),((v[0]+V(sp-.2,-4.4+1.2*k*min(1,y*4),0))@R.T+c,v[1],v[2])]
        return tela(J_(*L,poeirao((0,0,z0),x-q,20,5+i,.18,.6,'#e0b071')),(1.2+.5*(i%2),6.4,8.2-.25*i),(.0,4.9,-9.),52,'duna',[(0,8,2,.55,.46,.32,15)],t=t,cen=(0,1,-8),ext=15,shake=.20*max(0,1-abs(x-q)/.14))
    x=u-c2;z=.4*sm(x/(D-c2))+.6*x/(D-c2);em3=e('jogar')-.10;k=rampa(u,em3,em3+.28);vo_=rampa(u,em3+.40,em3+.80);y=max(0,u-em3-.20);S=V(-1.7,0,.4);cx=1.35+2.2*y*2.0;cp=V(min(cx,4.9),3.28,1.7) if cx<4.35 else V(min(6.4,cx),max(.30,3.28-11*(y-(4.35-1.35)/4.4)**2),1.7)
    p=sentado_(t,spine=(9,0,0),head=(mix(15,4,k),mix(-6,-34,vo_)+16*k*(1-vo_),-5*vo_));h=(('R',tuple(mix((-.70,5.2,2.2),(-.45,5.3,2.1),k))),('L',tuple(mix(mix((.70,5.2,2.2),(2.35,4.6,1.6),k),(.60,5.3,2.15),vo_))));q,I_=sombra_dela(t,p,tuple(S),0,None,1.,'#1b1a2a','jogador',hand=h,maos={'R':'segurar','L':('segurar','aberta',k*(1-vo_))});c=I_['g'](np.array([palma(I_['W'],'R',.1,.1)[0]]))[0]
    g=.75+.25*math.sin(t*3.1)
    return tela(J_(quarto_sozinho(),put(sofa_baixo('#5a6f86'),(0,0,0)),abajur_chao((-6.4,0,-3.2)),q,put(controle('#6a6a78'),c+V(.55,0,.1),0,1.),put(controle('#a84a3c'),cp,20+60*min(1,y),1.,None)),mix((2.2,8.2,18.6),(.6,7.4,15.4),z),mix((.3,4.9,0),(-.4,5.1,0),z),48,'casa_',[(0,9,13,.62*g,.80*g,1.15*g,17),(-6.4,9.5,-2,1.3,.86,.44,13)],t=t,cen=(0,4,0),ext=12)
def quarto_sozinho():
    from cenas.dark_souls_23_minutos import quarto_
    return quarto_(21.5)
# ---- 7. a colher
@unico
def creche_():
    """sala de crianca: parede clara com faixa, janela, tapete e blocos de letra. Livre de z=-4 para a frente"""
    m=M();r=np.random.default_rng(2);[box(m,(i*2.4,-.2,k*4.6-6),(2.34,.4,4.5),'x',srgb('#b98a5a')*r.uniform(.88,1.08)) for i in range(-9,10) for k in range(7)];box(m,(0,12,-8.4),(44,26,.5),'x',srgb('#7fb3ad'));box(m,(0,2.6,-8.1),(44,5.4,.4),'x',srgb('#efe2c4'));box(m,(0,5.4,-8.0),(44,.35,.6),'x',srgb('#d9a13c'))
    lathe(m,[(.0,8.4),(.10,8.4)],'x',srgb('#c9594a'),(0,.02,1.),seg=26);lathe(m,[(.0,6.4),(.14,6.4)],'x',srgb('#efe2c4'),(0,.02,1.),seg=26);lathe(m,[(.0,4.4),(.18,4.4)],'x',srgb('#5a8fa8'),(0,.02,1.),seg=26)
    for x,y,s,c in((-9,14,1.,'#f6e6b8'),(9.2,15,.8,'#f6e6b8'),(3.,17.5,.7,'#f6e6b8'),(-3.6,17,.6,'#f6e6b8')):   # estrelas na parede
        P=[V(x+s*(1. if i%2 else .45)*math.sin(i*math.pi/5),y+s*(1. if i%2 else .45)*math.cos(i*math.pi/5),-8.1) for i in range(10)];[m.tri(V(x,y,-8.1),P[(i+1)%10],P[i],srgb(c),'x') for i in range(10)]
    L=[static(m)]
    for i,(x,y,z,l,c,g) in enumerate(((5.6,1.1,-4.4,'A','#c9594a',12),(8.0,1.1,-4.9,'B','#d9a13c',-9),(6.7,3.25,-4.6,'C','#5a8fa8',4),(-8.6,1.1,-5.0,'D','#5a8f6a',-14))): b=M();box(b,(0,0,0),(2.1,2.1,2.1),'x',srgb(c));L+=[put(J_(static(b),put(letras(l,1.3,.12,'#f6ecd2'),(0,-.65,1.06))),(x,y,z),g)]
    return J_(*L)
@unico
def cadeirao():
    """cadeirao de bebe, virado para +z: assento em y=4.4, bandeja em y=6.55"""
    m=M();c=srgb('#e9dcc0');d=srgb('#d98a3c');[box(m,(sx*mix(2.15,1.55,.5),2.2,sz*1.5),(.34,4.6,.34),'x',c,eul(-sz*5,0,sx*7)) for sx in(-1,1) for sz in(-1,1)];[box(m,(0,1.3,sz*1.62),(3.5,.24,.24),'x',c) for sz in(-1,1)];box(m,(0,4.15,-.1),(3.3,.5,3.1),'x',d);box(m,(0,6.6,-1.72),(3.3,4.6,.42),'x',d*1.05,rot('x',-5));[box(m,(sx*1.95,4.85,.45),(.30,.30,3.2),'x',c) for sx in(-1,1)];[box(m,(sx*1.95,4.5,z),(.26,.7,.26),'x',c) for sx in(-1,1) for z in(-.8,1.4)]
    box(m,(0,4.98,2.35),(5.3,.22,1.9),'x',c*1.06);[box(m,(0,5.12,2.35+sz*.95),(5.3,.24,.16),'x',c*1.1) for sz in(-1,1)];[box(m,(sx*2.6,5.12,2.35),(.16,.24,1.9),'x',c*1.1) for sx in(-1,1)];return static(m)
def babador(W):
    m=M();c=srgb('#f4ecd8');P=[(0,.95,.34)]+[(1.12*math.sin(a),-.35-1.15*math.cos(a),.0) for a in np.linspace(-2.2,2.2,13)];ce=V(0,-.35,.10)
    for a,b in zip(P[1:],P[2:]+[P[1]]): m.tri(ce,V(a[0],a[1],0),V(b[0],b[1],0),c,'x');m.tri(ce,V(b[0],b[1],0),V(a[0],a[1],0),c,'x')
    for i in range(12): a=mix(-2.1,2.1,i/11);box(m,(1.12*math.sin(a),-.35-1.15*math.cos(a),.04),(.30,.16,.05),'x',srgb('#5a8fa8'),rot('z',math.degrees(a)))
    [m.tri(V(.34*math.sin(q),-.55+.34*math.cos(q),.14),V(0,-.55,.16),V(.34*math.sin(q+.9),-.55+.34*math.cos(q+.9),.14),srgb('#d9a13c'),'x') for q in np.arange(0,6.3,.9)];A,b=W['spine'];q=static(m);return put(q,A@V(0,5.86,1.60)+b,s=.78,R=A@rot('x',-7))
@unico
def colher_m():
    from cenas.demons_souls_porta import colher_
    q=colher_();return q[0]*V(.62,.62,.62)+V(0,-.55,0),q[1].mean(1,keepdims=True)*V(1.5,1.55,1.7),q[2]
CD=lambda e:[e('psicologia')+.05,e('repete')-.02,e('barulho')-.55,e('novo')-.10,e('tanto')-.10]   # cada vez que a colher cai
def s_colher(u,D,t):
    """creche: de babador no cadeirao, ele derruba a colher quatro vezes para ver a especialista pular; na quinta ela nao reage e ele perde a graca"""
    e=em_('colher');Q=CD(e);i=max([-1]+[j for j in range(5) if u>=Q[j]]);PX=V(-2.95,0,2.45);o=(0,1.5,0);E5=i==4;x=u-Q[i] if i>=0 else 0;IV=(Q[i+1]-Q[i]) if 0<=i<4 else 9.;f=x/IV if i>=0 else 0;PM=V(-2.55,6.35,2.7)
    # ele
    ri=(rampa(x,.38,.55)*(1-rampa(f,.72,.88))) if 0<=i<4 else 0;so=rampa(x,.70,1.1) if E5 else 0;gr=rampa(x,1.35,1.9) if E5 else 0;b=abs(math.sin(t*12))*ri;tem=i<0 or (i<4 and f>.80)
    p=sentado_(t,spine=(5-10*ri+5*b+7*gr+1.6*gr*math.sin(t*2.2),0,0),head=(4-14*ri+6*b+13*gr+1.5*gr*math.sin(t*2.2-.6),mix(mix(-22 if i>=0 or u>.5 else 6,-8,0),-34,so*(1-gr))*(1-.55*gr),(-7 if i<0 else 0)+4*gr),shinL=(62+16*math.sin(t*4)*(1-gr),0,0),shinR=(62-16*math.sin(t*4)*(1-gr),0,0));lg=rampa(x,-.0,.10) if i>=0 else 0
    vol=rampa(f,.70,.84) if 0<=i<4 else 0;h=[('R',tuple(mix(alvo(p,o,0,PM+V(0,.25*(1-lg),0)),alvo(p,o,0,PM+V(.75,-.15,.0)),0 if i<0 else (lg*(1-vol) if not E5 else lg)))),('L',tuple(mix(alvo(p,o,0,(1.7,6.15+.7*b,2.2)),alvo(p,o,0,(1.35,5.85,2.3)),gr)))]
    face=expr('curioso') if i<0 else mixe(mixe(expr('ironico'),expr('feliz',ab=.75),ri),expr('triste'),gr) if not E5 else mixe(mixe(expr('ironico'),expr('surpreso'),so),expr('triste'),gr)
    q,W=dkp(p,face,o,0,t,wind=.1,fala=False,sem=('sword','cape'),hand=tuple(h),maos={'R':('punho','aberta',lg*(1-vol) if not E5 else lg),'L':'aberta' if ri>.3 else 'solta'})
    # a colher
    pr=palma(W,'R',.10)[0];g=30.;yc=.28;tq=math.sqrt(2*(PM[1]-yc)/g)
    pega_=rampa(f,.52,.62) if 0<=i<4 else 0
    # a especialista, sempre em sombra: pula, faz careta com o corpo e devolve
    sus=(rampa(x,.26,.40)*(1-rampa(f,.50,.58))) if 0<=i<4 else 0;ab=rampa(f,.44,.60)*(1-rampa(f,.64,.80)) if 0<=i<4 else 0;dv=rampa(f,.66,.80)*(1-rampa(f,.90,1.0)) if 0<=i<4 else 0;pu=abs(math.sin(min(1,max(0,(x-.30)/.40))*math.pi))*(0<=i<4)
    pe=pm(idle(t,head=(8,0,0),spine=(3,0,0)),idle(t,spine=(-14,0,7*math.sin(t*22)),head=(-16,0,12*math.sin(t*19))),sus);pe=pm(pe,agachado(t,1.,spine=(34,0,0),head=(8,0,0)),ab);oe=(-6.35,.75*pu,2.6)
    he=[('R',tuple(mix(mix(mix((-1.5,4.3,.5),(-2.3,8.0,.6),sus),(-.9,3.9,2.0),ab),(-.9,4.6,1.6),dv))),('L',tuple(mix(mix(mix((1.5,4.3,.5),(2.3,8.0,.6),sus),(1.0,3.6,2.1),ab),alvo(pe,oe,90,PM+V(-.45,0,.1)),dv)))]
    s_,I_=criador_(t,pe,oe,90,1.,'#241f33','balconista',hand=tuple(he),maos={'L':('aberta','punho',max(ab,dv)),'R':'aberta'});s_=J_(s_,oculos_(I_));me=I_['g'](np.array([palma(I_['W'],'L',.1)[0]]))[0]
    if i<0 or (tem and dv<.5): cp,cr=pr,rot('z',18*math.sin(t*5)*(i<0))
    elif x<tq and i>=0 and pega_<=0: cp,cr=V(PM[0]-.25*x,PM[1]-.5*g*x*x,PM[2]),rot('z',300*x)
    elif pega_<=0 or E5: y=x-tq;cp,cr=V(PM[0]-.25*tq-.35*min(1,y*3),yc+max(0,.9*math.sin(min(1,y/.26)*math.pi))*(y<.26),PM[2]+.1),rot('y',30)@rot('z',mix(300*tq,450,min(1,y/.26)))
    else: cp,cr=mix(V(PM[0]-.6,yc,PM[2]+.1),me,pega_),rot('z',mix(90,8,pega_))
    L=[creche_(),put(cadeirao(),(0,0,0)),q,babador(W),s_,put(colher_m(),cp,s=1.,R=cr)]
    if sus>.1: L+=[brilhinho(V(-6.35,11.6+.5*pu,2.6)+V(1.5*math.cos(a),1.0*math.sin(a),.4),sus,V(1,8,18),.34,'#ffd36a',20*k) for k,a in enumerate((.5,1.2,1.9,2.6))]
    zo=rampa(u,Q[4]+.9,Q[4]+2.6);z=sm(u/D);eye=mix(mix((.6,8.4,21.5),(.2,8.2,20.0),z),(1.0,8.7,14.6),zo)+V(0,0,-.75*max(0,u-Q[4]-1.9));at=mix((-2.55,5.7,0),(-.35,7.4,0),zo)
    return tela(J_(*L),eye,at,mix(50,44,zo)[()],'creche',[(4,12,10,.7,.6,.45,18)],t=t,cen=(-1,5,0),ext=13,shake=.10*max(0,1-abs(x-tq)/.10)*(0<=i<4))
def oculos_(I_):
    """so o contorno claro dos oculos dela, para a sombra ter frente sem ter rosto"""
    m=M()
    for s in(-1,1): P=[V(s*.62+.46*math.cos(a),8.1+.42*math.sin(a),1.62) for a in np.linspace(0,2*math.pi,13)];[box(m,(a+b)/2,(.09,np.linalg.norm(b-a)+.03,.07),'x',srgb('#d9cbb0'),align(V(0,1,0),b-a)) for a,b in zip(P,P[1:])]
    box(m,(0,8.15,1.64),(.36,.09,.07),'x',srgb('#d9cbb0'));q=static(m);A,b=I_['W']['head'];return I_['g'](q[0]@A.T+b),q[1],q[2]
# ---- 8. usa a cena "nome": o estranho sem cor, que por um instante volta a ter
def nome_com(s,malha,luzes):
    u,D,t=s.u,s.D,s.t;k=sm((u-D*.42)/(D*.14));z=sm(u/D);eye,at=(2.2-1.2*z,7.4,11-2.8*z),(0,6.7,0);cn,_=areal_((1.6,7.4,9.6),at,40,.62)
    p=idle(t,head=(mix(20,-5,k),mix(0,-6,k)+4*math.sin(t*.9),0),spine=(mix(9,-2,k),0,0));v,I_=viajante(p,'fechado' if k<.35 else 'inocente',(-.25,0,-3.4),mix(-4,8,k),t,1.0,caj={},vento=(-.12-.75*k,.02+.12*k,-.15-.2*k),lenco=9,cor=('#a59f9c',.92*(1-k)))
    v=(v[0],v[1],v[2]*mix(.25,1,k));fu=tint(cn,'#8f8a88',.62*(1-k));return J_(fu,v,motes(t,46,(0,6,2),(12,12,8),5,'#ffce7a' if k>.5 else '#b8b0a8',.05,.7*k+.1,1.6*k)),[(3,9,8,1.3*k+.35,.95*k+.35,.5*k+.36,16)]

# ---- 9. a virada: a mao passa como luz, o lampiao acende e os dois sobem
def ouro_sobe(o,t,k,n=60,r=3.4,alto=9.,seed=6,s=.10):
    """areia dourada que sobe em espiral em volta de alguem"""
    if k<=0: return None
    q=np.random.default_rng(seed).random((n,4));f=(q[:,0]+t*(.20+.16*q[:,1]))%1;a=q[:,2]*6.283+t*(1.1+q[:,3])+f*2.6;d=r*(.55+.55*q[:,3])*(1-.25*f);P=np.stack([d*np.cos(a),f*alto,d*np.sin(a)],1)+V(*o);return bolas(P,s*k*(.6+q[:,1])*np.clip(f*8,0,1)*np.clip((1-f)*3,0,1),'#ffd27a',1.6)
def s_brilho(u,D,t):
    """frente a frente; a mao dele atravessa o estranho como luz; chegam perto, o lampiao acende, a capa acende e os dois sobem do chao"""
    e=em_('brilho');c1=e('quando')-.18;pu=e('empurrão')-.02
    if u<c1:
        z=sm(u/c1);av=rampa(u,pu-.30,pu)*(1-rampa(u,pu+.75,pu+1.15));ol=rampa(u,pu+.95,pu+1.35);x=u-pu;ar=rampa(u,.15,pu-.34)*(1-rampa(u,pu-.34,pu-.05));o=(-2.75+.55*av,0,1.);ov=V(2.05-.55*rampa(u,e('contrário')-.1,e('lugar')+.2),0,1.)
        p=idle(t,spine=(8+17*av-7*ar,-10*ar,0),head=(6-9*av+12*ol,-8*ol,-4*ol),thighL=(-20*av,0,4),shinL=(18*av,0,0),thighR=(10*av,0,-4),shinR=(8*av,0,0));h=(('R',tuple(mix(mix((-1.35,4.7,.9),(-1.0,5.3,.5),ar),mix(alvo(p,o,90,(ov[0]+.35,4.05,1.25)),(-.55,5.75,1.95),ol),max(av,ol)))),)
        q,W=dk(p,mixe(mixe(expr('ironico'),expr('surpreso'),rampa(u,pu,pu+.12)),expr('curioso'),ol),o,90,t,wind=.45,fala=False,sem=('sword',),hand=h,maos={'R':'aberta','L':'solta'},pulso={'R':((0,.75,.65),(0,-.65,.75),max(av,ol))} if max(av,ol)>.05 else None)
        v,I_=viajante(idle(t*1.1,head=(-10,0,0),spine=(-4*av,0,0)),'desconfiado' if u<pu else 'espanto' if u<pu+1. else 'normal',tuple(ov),-84,t,caj={},vento=(.65,.08,-.35),lenco=9,brilho=.55*max(0,1-abs(x-.35)/.5));mp=palma(W,'R',.05,.2)[0];L=[]
        if av>.4 and x>-.1: lz=bolas(mp+np.random.default_rng(int(u*30)).normal(0,.42,(16,3)),.09,'#fff0c4',2.4);L=[lz,brilhinho(mp+V(0,.1,.9),av,V(0,6,20),.75,'#ffe6a4',40*u)]
        eye,at=mix((.6,6.8,20.0),(.2,6.5,17.4),z),mix((-.2,5.2,0),(-.4,5.3,0),z);cn,pl=areal_((.6,6.8,20.0),(-.2,5.2,0),50,.60)
        return tela(J_(cn,q,v,*L),eye,at,50,'duna_tarde',[(-1,9,11,.75,.55,.42,15)]+([(*mp,1.6*av,1.2*av,.6*av,6)] if av>.4 else []),luz=raio_monte(eye,at,50,pl,.9,t),t=t,cen=(0,3,0),ext=14)
    x=u-c1;z=sm(x/(D-c1));ch=e('perto');ac=e('brilham');vo=e('ganham')+.05;pe=rampa(u,.0+c1+.15,ch);k=rampa(u,ch-.05,ch+.35);k=k*(1 if u>ch+.4 else .55+.45*math.sin(u*60));g=rampa(u,ac-.15,ac+.45);y=5.2*rampa(u,vo,D+1.1)+.16*math.sin(t*2)*rampa(u,vo,vo+.5);so=rampa(u,vo,vo+.45);gi=9*so*math.sin(t*.8)
    xd,xv=mix(-3.1,-1.75,pe),mix(3.0,1.75,pe);an=(pe>0)*(pe<1)
    p=pm(pm(idle(t,head=(4,-6,0)),walk(xd*2.2,.7),float(an)),idle(t,head=(mix(8,-6,rampa(u,vo+.5,vo+1.2)),-10*so,3*math.sin(t*1.3)),thighL=(-22,0,7),shinL=(38+8*math.sin(t*2),0,0),footL=(26,0,0),thighR=(6,0,-7),shinR=(26+8*math.sin(t*2+1),0,0),footR=(30,0,0),armL=(-18,0,46+7*math.sin(t*2)),armR=(-18,0,-46-7*math.sin(t*2)),foreL=(-22,0,0),foreR=(-22,0,0)),so)
    q,W=dkp(p,mixe(mixe(expr('curioso'),expr('surpreso',ab=.12),max(k,g)),expr('feliz',ab=.25),rampa(u,vo+.6,vo+1.1)),(xd,y,.6),58+gi,t,wind=.4+.7*so,fala=False,sem=('sword',),maos='aberta' if g>.1 else 'solta');q=acesa(q,g,'#ffc46a',1.5)
    pv=pm(pm(idle(t*1.1),walk(-xv*3.3,.8),float(an)),idle(t,thighL=(-14,0,4),shinL=(30,0,0),thighR=(4,0,-4),shinR=(22,0,0),armL=(-20,0,50),foreL=(-20,0,0),head=(-6,0,0)),so);v,I_=viajante(pv,'normal' if u<ch else 'espanto' if u<vo else 'feliz',(xv,y*1.06+.2*so,.6),-44+gi,t,caj=dict(desl=None if so<.02 else .22),aceso=k,vento=mix((.55,.05,-.3),(.45,-.35,-.2),so),lenco=10,brilho=g,carga=k,abre=.10*so)
    c=V(0,y,.4);L=[ouro_sobe(c*V(1,.6,1),t,rampa(u,ch+.2,vo),90,4.3,11.,6,.11),brilhinho(I_['lamp']+V(0,0,.3),k*(1-.55*rampa(u,ch+.3,ch+.9)),V(0,6,18),.95,'#ffe0a0',15)]
    lz=[(.6*g,y+7.0,4.2,.42*g,.26*g,.17*g,9)];eye0=(1.7,5.6,12.2);ab=rampa(u,ac-.1,D-.3);eye=mix(eye0,(-.3,5.6,17.4),ab)+V(0,.30*y,0);at=mix((.1,5.0,0),(0,5.4,0),ab)+V(0,.86*y,0);cn,pl=areal_(eye0,(.1,5.0,0),50,.66)
    return tela(J_(cn,q,v,*L),eye,at,50,clima('duna_tarde','duna_noite',.42*rampa(u,ch-.2,ac)),[luz_v(I_['lamp'],.62*k,t,11)]+lz+[(-1,9+y,11,.55,.42,.34,15)],luz=raio_monte(eye,at,50,pl,.9,t),t=t,cen=(0,3+.6*y,0),ext=15)
# ---- 10. a notinha
from cenas.dark_souls_2_elevador import some as esfarela
@unico
def _nota():
    m=M();elipsoide(m,(0,0,0),(.42,.42,.42),'x',srgb('#ffe9b0'),7,12);q=static(m);q[2][:]=2.4;r=M();n=22
    for i in range(n): a,b=[2*math.pi*(i+j)/n for j in(0,1)];f=lambda q_,d:V(d*math.cos(q_),d*math.sin(q_),0);r.quad(f(a,.66),f(b,.66),f(b,.76),f(a,.76),srgb('#ffcf72'),'x',v=0);r.quad(f(a,.76),f(b,.76),f(b,.66),f(a,.66),srgb('#ffcf72'),'x',v=0)
    l=static(r);l[2][:]=1.9;return J_(q,l)
def nota_(P0,x,t,s=1.,d=(.9,1.5,.9),i=0):
    """notinha que nasce em P0 e sobe em curva, balancando. x: segundos desde que saiu"""
    if x<=0: return None,None
    k=1-math.exp(-1.5*x);P=V(*P0)+V(*d)*k*2.0+V(.35*math.sin(x*2.6+i),.30*x,0)*min(1,x);z=s*min(1,x/.22)*(1+.25*max(0,1-abs(x-.26)/.12));return put(_nota(),P,s=z,R=eul(18*math.sin(x*2+i),24*math.sin(x*1.6+i),0)),P
@unico
def tabu_(txt,w=5.2,h=2.2,cor='#7d5236'):
    m=M();box(m,(0,0,0),(w,h,.34),'x',srgb(cor));[box(m,(0,s_*(h/2-.02),.04),(w+.16,.24,.40),'x',srgb(cor)*1.3) for s_ in(-1,1)];[box(m,(s_*(w/2-.02),0,.04),(.24,h+.2,.40),'x',srgb(cor)*1.3) for s_ in(-1,1)];return J_(static(m),put(_texto(txt,w*.80,h*.52,'#f8e6bc'),(0,0,.19)))
def areia_cai(P,w,h,x,seed=0,n=130):
    """o que era placa vira areia: graos que escorrem com o vento"""
    if not 0<x<1.5: return None
    r=np.random.default_rng(40+seed);a=r.random((n,4));y=np.maximum(0,x-.22*a[:,3]);Q=np.stack([(a[:,0]-.5)*w-2.6*y*(.4+a[:,2]),(a[:,1]-.5)*h+.5*y-7.5*y*y,(a[:,2]-.5)*.6+.6*y],1)+V(*P);return bolas(Q,(.07+.11*a[:,3])*min(1,x*12)*(1-x/1.5)**.5,'#d9a860')
def s_notinha(u,D,t):
    """as placas NOME, CHAT e CONVITE viram areia; ele vai reclamar e sai uma notinha; tenta xingar e sai outra, linda; o estranho responde com tres"""
    e=em_('notinha');c1=e('pra')-.20
    if u<c1:
        z=sm(u/c1);TS=[('NOME',V(-3.05,10.6,.6),e('nomes')+.12,7,4.6),('CHAT',V(3.2,8.4,1.2),e('conversa')+.12,-8,4.2),('CONVITE',V(.35,13.3,-.6),e('convites')+.10,3,6.2)];L=[]
        for i,(tx,P,q_,g,w) in enumerate(TS): b=tabu_(tx,w,2.1);b=put(b,P+V(0,.18*math.sin(t*1.7+i*2),0),R=eul(-4,g*.7,g+2*math.sin(t*1.3+i)));b=esfarela(b,u-q_,3+i,.38,(-4,.6,.4));L+=[b,areia_cai(P,w,2.1,u-q_,i)]
        a,b,c=[q_ for _,_,q_,_,_ in TS];hx=mix(mix(-26,30,rampa(u,b-.40,b-.12)),2,rampa(u,c-.40,c-.12));hy=mix(mix(-10,-4,rampa(u,b-.4,b-.1)),-24,rampa(u,c-.4,c-.1))*(1-rampa(u,c+.45,c+.7));pe=rampa(u,c-.25,c)*(1-rampa(u,c+.35,c+.7));o=(0,0,1.);p=idle(t,head=(hy,hx,0),spine=(-3*pe,0,0));h=(('R',tuple(mix((-1.45,4.4,.6),(-1.45,8.45,.95),pe))),('L',tuple(mix((1.45,4.4,.6),(1.75,8.35,.9),pe))))
        q,W=dk(p,mixe(expr('surpreso',ab=.05),expr('triste'),rampa(u,c+.3,c+.6)),o,0,t,wind=.5,fala=False,sem=('sword',),hand=h,maos='aberta' if pe>.3 else 'solta')
        eye,at=mix((.6,7.8,22.4),(.2,7.8,20.6),z),mix((0,8.0,0),(0,8.3,0),z);cn,pl=areal_((.6,7.8,22.4),(0,8.0,0),50,.66,dist=260);return tela(J_(cn,q,*L),eye,at,50,'duna',[(0,10,12,.55,.45,.33,16)],luz=raio_monte(eye,at,50,pl,.9,t),t=t,cen=(0,5,0),ext=13)
    x=u-c1;z=sm(x/(D-c1));n1=e('notinha')-.06;xi=e('xingar');n2=e('alguém')+.10;n3=e('notinha',1)+.25;rec=rampa(u,e('falar')-.1,e('falar')+.2)*(1-rampa(u,n1+.1,n1+.4));br=rampa(u,xi-.22,xi)*(1-rampa(u,n2+.12,n2+.45));o=(-2.1,0,1.4);yw=mix(30,48,rampa(u,n3-.3,n3))
    ol=max(rampa(u,n1,n1+.2)*(1-rampa(u,xi-.35,xi-.15)),rampa(u,n2+.25,n2+.5)*(1-rampa(u,n3-.2,n3+.1)));p=idle(t,spine=(5*br-3*ol+4*rec,0,0),head=(-3-15*ol+7*br,8*ol,5*math.sin(u*9)*br));pn=.18*math.sin(u*22)*br
    h=(('R',tuple(mix(mix((-1.45,4.4,.6),(-1.5,7.2,1.5),rec),(-1.5,6.7+pn,1.6),br))),('L',tuple(mix((1.45,4.4,.6),(1.6,6.4-pn,1.6),br))));ab=max(.62*rec*(.6+.4*abs(math.sin(u*13))),.85*br*(.7+.3*abs(math.sin(u*15))),.40*max(0,1-abs(u-n1-.08)/.2))
    f=mixe(mixe(expr('serio'),expr('surpreso'),ol),expr('bravo'),br);f=mixe(f,expr('feliz'),rampa(u,n3+.35,n3+.7));f=dict(f);f['ab']=max(f.get('ab',0) if u>n3 else 0,ab)
    q,W=dk(p,f,o,yw,t,wind=.5,fala=False,sem=('sword',),hand=h,maos={'R':('apontar','punho',br) if br>.05 else ('solta','apontar',rec),'L':('solta','punho',br)},pulso={'R':((0,1,.1),(0,0,1),rec*(1-br))} if rec>.3 and br<.3 else None)
    bo=W['head'][0]@V(0,7.75,1.75)+W['head'][1];rs=[n3+.24*i for i in range(3)];ca=max([0]+[max(0,1-abs(u-r_-.06)/.13) for r_ in rs]);v,I_=viajante(idle(t*1.1,head=(-9-7*ca,0,4*math.sin(t*1.5)),spine=(-4*ca,0,0)),'normal' if u<n3-.1 else 'feliz',(2.75,.10*ca,.9),-34,t,caj={},aceso=1,brilho=.12+.8*ca,carga=1,vento=(.6,.08,-.35),lenco=9)
    bv=I_['g'](I_['W']['head'][0]@V(0,7.7,1.7)+I_['W']['head'][1]);N=[nota_(bo,u-n1,t,1.05,(.55,1.55,.8),0),nota_(bo,u-n2,t,1.35,(.95,1.35,1.0),1)]+[nota_(bv+V(0,1.9,.1),u-r_,t,.80,((-.75,.05,.75)[i],1.55+.35*(i==1),.5),2+i) for i,r_ in enumerate(rs)];lz=[(*P,.95,.66,.28,6.5) for _,P in N if P is not None][-2:]
    eye,at=mix((.8,7.9,19.4),(.5,7.6,17.4),z),mix((.2,6.5,0),(.25,7.0,0),z);cn,pl=areal_((.8,7.9,19.4),(.2,6.5,0),50,.64);return tela(J_(cn,q,v,*[a_ for a_,_ in N]),eye,at,50,'duna_tarde',[luz_v(I_['lamp'],.8,t,8),(-1,10,12,.75,.56,.42,16)]+lz,luz=raio_monte(eye,at,50,pl,.9,t),t=t,cen=(0,4,0),ext=13)
# ---- 11. o preco
@unico
def sala_vazia():
    """a sala do estudio, ja quase sem nada: marcas de quadro na parede, caixas de papelao"""
    m=M();r=np.random.default_rng(7);[box(m,(i*2.2,-.2,k*4.6-6),(2.14,.4,4.52),'x',srgb('#6a4a38')*r.uniform(.80,1.08)) for i in range(-10,11) for k in range(8)];box(m,(0,13,-8.4),(46,28,.5),'x',srgb('#5d5878'));box(m,(0,.8,-8.0),(46,1.5,.3),'x',srgb('#463f58'))
    [box(m,(x,y,-8.12),(w,h,.06),'x',srgb('#6d688a')) for x,y,w,h in((-8.6,12.4,3.4,4.4),(8.4,13.2,4.4,3.2),(3.4,14.6,2.6,2.6))]
    for x,z,g,q in((8.2,-5.2,14,1.),(9.4,-2.2,-8,.8),(8.0,-4.9,30,.62)): y=1.35*q+(2.7 if q<.7 else 0);R=rot('y',g);box(m,(x,y,z),(3.*q,2.6*q,2.6*q),'x',srgb('#b0834f'),R);box(m,V(x,y+1.31*q,z),(3.04*q,.06,.5*q),'x',srgb('#d9b98a'),R)
    return static(m)
def lampada_t(p,k,t=0):
    """lampada pendurada no teto; k acende. Devolve malha e luz"""
    m=M();P=V(*p);box(m,P+V(0,6,0),(.09,12,.09),'x',srgb('#241f2a'));lathe(m,[(0,1.25),(.35,1.05),(.95,.30),(1.15,.16)],'x',srgb('#3f5a5a'),P,seg=12);b=M();elipsoide(b,P+V(0,-.10,0),(.46,.50,.46),'x',srgb('#ffdf9a')*max(.10,k)+srgb('#50505c')*(1-k)*.5,6,9);q=static(b);q[2][:]=2.6*k;return J_(static(m),q),(P[0],P[1]-1.,P[2]+.6,1.9*k,1.45*k,.85*k,15)
@unico
def porco_():
    """cofrinho de porquinho, de pe, frente para +z"""
    m=M();c=srgb('#e58f93');elipsoide(m,(0,0,0),(1.05,.95,1.25),'x',c,8,12);elipsoide(m,(0,.12,1.18),(.40,.34,.28),'x',c*.88,5,9);[elipsoide(m,(s_*.15,.12,1.44),(.07,.09,.05),'x',srgb('#6a2f36'),4,6) for s_ in(-1,1)];[lathe(m,[(-1.15,.24),(-.6,.28)],'x',c*.92,(s_*.55,0,z_),seg=7) for s_ in(-1,1) for z_ in(-.62,.62)];[spike(m,(s_*.52,.72,.62),(s_*.72,1.28,.72),.26,'x',c*.9,4,.5) for s_ in(-1,1)];[elipsoide(m,(s_*.42,.40,1.05),(.10,.13,.08),'x',srgb('#1a1418'),4,6) for s_ in(-1,1)];box(m,(0,.95,-.1),(.16,.08,.70),'x',srgb('#4a2024'));return static(m)
@unico
def botao_():
    m=M();c=srgb('#c9b27a');lathe(m,[(-.07,.42),(.07,.42)],'x',c,seg=14);lathe(m,[(.07,.42),(.12,.38),(.12,.30),(.08,.28)],'x',c*1.15,seg=14,cap=(0,0));[lathe(m,[(.075,.06),(.095,.06)],'x',srgb('#3a2a20'),(x,0,z),seg=6) for x in(-.11,.11) for z in(-.11,.11)];return static(m)
MONTE_G=[(4.0,-2.5),(2.5,-1.5),(1.45,-.1),(.75,1.45),(.42,2.15),(.12,1.25),(-.14,1.2),(-.42,2.35),(-.95,1.0),(-1.7,-.3),(-2.7,-1.6),(-4.0,-2.4)]
def s_ultima(u,D,t):
    """as lampadas se apagam uma a uma e levam a cadeira; do cofrinho cai um botao; o criador termina a montanha na lousa, na luz do lampiao do estranho"""
    e=em_('ultima-luz');c1=e('dinheiro')-.18;c2=e('estúdio')-.20;AP=[e('caro')+.02,e('jogo')+.12,99];lk=[1-rampa(u,a_,a_+.06) for a_ in AP];X=(4.4,0,-4.4)
    if u<c1:
        z=sm(u/c1);L=[];F=[]
        for x_,k in zip(X,lk): a_,f=lampada_t((x_,12.4,-2.6),k,t);L.append(a_);F.append(f)
        xc=mix(-1.2,7.4,u/c1);p=walk(xc*1.05,.9,spine=(-5,0,0));q,I_=criador_(t,p,(xc,0,2.0),90,1.,'#1d1a2a',hand=(('L',(.95,4.7,1.75)),('R',(-.95,4.7,1.75))),maos='segurar');c=I_['g'](np.array([(palma(I_['W'],'L',.1)[0]+palma(I_['W'],'R',.1)[0])/2]))[0]
        cr,I2=criador_(t,idle(t,head=(12,0,0)),(-3.6,0,-3.2),180,1.,'#15131f',hand=(('R',(-1.3,7.0,1.7)),),maos={'R':'pinca','L':'solta'});lo=put(lousa(8.4,6.2,6.6),(-3.6,0,-5.6))
        L+=[q,put(cadeira('#a8493c'),c+V(1.1,-2.6,0),-90,.92),cr,lo,giz([(a_*.86,b_*.86) for a_,b_ in MONTE_G],.22,(-3.6,6.6,-5.5))[0]]
        return tela(J_(sala_vazia(),*L),mix((.6,8.6,23.0),(.2,8.2,20.6),z),mix((0,7.0,-3),(-.2,6.8,-3),z),50,'testes_breu',F+[(0,9,12,.30,.32,.42,17)],t=t,cen=(0,5,-1),ext=17)
    if u<c2:   # o cofrinho
        x=u-c1;z=sm(x/(c2-c1));ba=[.18,.38,.58];sh=sum(max(0,1-abs(x-b)/.09) for b in ba);cb=e('acabou')-.26;y=u-cb;PC=V(0,6.75+.42*sh,1.75);o=(0,0,-.6);p=idle(t,head=(14,0,0),spine=(4,0,0));q,I_=criador_(t,p,o,0,1.,'#1b1827',hand=(('L',alvo(p,o,0,PC+V(1.02,-.05,0))),('R',alvo(p,o,0,PC+V(-1.02,-.05,0)))),maos='aberta',pulso={'L':((0,.2,1),(-1,0,0)),'R':((0,.2,1),(1,0,0))})
        g=26.;y0,y1=5.55,4.12;tq=math.sqrt(2*(y0-y1)/g);by=(y0-.5*g*y*y if y<tq else y1+max(0,.55*math.sin(min(1,(y-tq)/.22)*math.pi)));bo=put(botao_(),(.05+.5*min(1,max(0,y-tq)*3),by,2.0),s=1.15,R=rot('x',(400*y if y<tq else mix(400*tq,360,min(1,(y-tq)/.22))))@rot('y',90*y)) if y>0 else None
        a_,f=lampada_t((0,13.2,.6),1.,t);f=(f[0],f[1],f[2]+3.,*[.55*q_ for q_ in f[3:6]],f[6]);return tela(J_(sala_vazia(),tampo((0,0,2.2),8.2,3.4,4.,'#7a5238'),q,put(porco_(),PC,s=1.12,R=rot('y',14*math.sin(x*3))@rot('z',180)),bo,a_),mix((1.4,7.8,13.4),(1.0,7.3,11.6),z),mix((.1,6.4,0),(.1,5.9,.6),z),42,'testes_breu',[f,(3,8,9,.42,.40,.46,13)],t=t,cen=(0,5,1),ext=9)
    x=u-c2;z=sm(x/(D-c2));k=mix(.30,1.,rampa(u,c2+.05,e('terminar')+.35));o_=(0,6.4,.12);gz,pt=giz(MONTE_G,k,o_,.17,'#fff4da');fim=rampa(u,e('terminar')+.45,e('terminar')+.8);lt=1-rampa(u,e('quebrou')-.05,e('quebrou')+.03);bx=mix(pt[0]-1.25,-3.3,fim);o=(bx,0,2.35)
    p=idle(t,head=(mix(-6,-14,fim),mix(-14,-26,fim),0),spine=(-2,0,0));p=pm(p,walk(bx*1.4,.35),.35*(1-fim));q,I_=criador_(t,p,o,180,1.,'#17141f',hand=(('R',tuple(mix(alvo(p,o,180,pt+V(.02,-.10,.30)),(-1.4,4.5,.7),fim))),),maos={'R':'pinca','L':'solta'})
    v,J__=viajante(idle(t*1.1,head=(-10,10,0)),'normal' if fim<.5 else 'feliz',(4.05,0,3.1),206,t,.62,caj=dict(eixo=(.10,1,.30),desl=1.0),hand=(('R',(-1.0,6.0,2.05)),),aceso=1.,brilho=.15,vento=(.10,-.4,.15),lenco=7);a_,f=lampada_t((-4.4,13.4,-2.6),lt,t);lp=J__['lamp']
    return tela(J_(sala_vazia(),put(lousa(9.4,6.8,6.4),(0,0,0)),gz,q,v,a_,motes(t,24,(3,6,3),(7,7,4),4,'#ffce7a',.04,.5,1.6)),mix((2.2,7.4,21.6),(1.0,7.2,19.4),z),mix((.5,6.0,0),(.35,6.3,0),z),50,'testes_breu',[luz_v(lp,1.15,t,14),luz_v(V(1.0,7.6,4.2),.42,t,11),f],t=t,cen=(0,5,1),ext=12)
# ---- 12. o nome no ceu
def neve_(t,n=170,c=(0,6,0),tam=(26,16,14),seed=3,v=(-19,-4,1.5),s=.10):
    """nevasca: flocos levados pelo vento, sempre atras da linha z=c+tam/2"""
    r=np.random.default_rng(seed);a=r.random((n,3));P=(a+np.outer(np.full(n,t),np.array(v)/np.array(tam))*(.75+.5*r.random((n,1))))%1;return bolas((P-.5)*np.array(tam)+V(*c),s*(.6+.9*r.random(n)),'#f4f8ff',.35)
NEVE_L=lambda g=14:tint(ladeira(g,150,90,4),'#a9b9d2',1.)
@unico
def _neve_plana(): return tint(areal(False,3,'#dca65c',24.,7.),'#a9b9d2',1.)
@unico
def taca_(i=0):
    m=M();c=srgb('#f0bc48');lathe(m,[(0,.72),(.28,.70),(.36,.50)],'x',srgb('#3a2a30'),seg=10);lathe(m,[(.36,.42),(.62,.16),(1.05,.15),(1.25,.40),(1.7,.72),(2.3,.86),(2.42,.90)],'x',c,seg=12,cols=[c*.9,c*1.1,c*.85,c*1.05,c*1.15,c*1.2]);
    for s_ in(-1,1):
        P=[V(s_*(.80+.42*math.sin(a)),1.85+.42*math.cos(a),0) for a in np.linspace(.1,math.pi-.1,6)];[box(m,(a+b)/2,(.13,np.linalg.norm(b-a)+.05,.13),'x',c,align(V(0,1,0),b-a)) for a,b in zip(P,P[1:])]
    q=static(m);q[2][:]=.10;return q
NOME_A='LEO_81'
def s_ceu(u,D,t):
    """na nevasca ele cai e o estranho volta e estende o cajado, desta vez para ajudar; ele desconfia que o outro e um robo; no alto, os creditos sobem e um nome para ao lado do estranho; no estudio, os premios chegam e as luzes voltam"""
    e=em_('nome-no-ceu');c1=e('teve')-.18;c2=e('só')-.16;c3=e('ganhou')-.18
    if u<c1:
        k=math.tan(math.radians(14));z=sm(u/c1);q_=e('atravessavam')+.05;x=u-q_;vel=2.6;ca=rampa(x,0,.24);xd=-3.0+vel*min(u,q_)-.9*ca;le=rampa(u,e('juntos')-.28,e('juntos')+.22);es=rampa(u,e('juntos')-.75,e('juntos')-.38);pg=e('juntos')-.32;vt=rampa(x,.22,.50)
        xa=1.35+vel*min(u,q_+.25);xv=mix(xa,xd+3.75,rampa(x,.45,.95));xd=xd+.5*le
        pc=dict(nochao(t),head=(-10,0,6),spine=(-12,0,0));pd=pm(walk(xd*1.05,.95,spine=(20,0,0),head=(2,0,0)),pc,ca);pd=pm(pd,idle(t,spine=(8,0,0),head=(-2,0,0)),le);o=(xd,xd*k+.05,1.);tip=V(xd+1.75,xd*k+4.35,1.25);pega_=rampa(u,pg-.22,pg)
        vira_=mix(90,-90,vt);ei=V(xv-tip[0],0,0);pv=pm(walk(xv*1.6,.95,spine=(18,0,0)),idle(t,spine=(8*es,0,0)),vt);ov=V(xv,xv*k+.05,1.);og=ov+V(0,2.9,0);d=rot('y',-vira_)@(tip-og);d/=np.linalg.norm(d);eixo=mix((0,1,0),-d,es);mv=mix(SEG_R,(-.62,4.9,1.85),es);h=[('R',tuple(mv))]+([('L',tuple(mv+V(.75,.45,-.85)))] if es>.5 else [])
        v,I_=viajante(pv,'normal' if x<.2 else 'espanto' if x<.7 else 'normal',tuple(ov),vira_,t,hand=h,caj=dict(eixo=tuple(eixo/np.linalg.norm(eixo)),desl=mix(0,.95,es)[()] if es>.02 else None,giro=160+110*es),maos={'L':'segurar'} if es>.5 else None,aceso=1.,vento=(-1.05,.08,-.25),lenco=10,brilho=.1);tp=I_['ponta']
        hh=[('R',alvo(pd,o,90,mix(V(xd+1.2,xd*k+3.4,1.6),tp,pega_)))] if pega_>.01 else [('R',tuple(mix((-.7,6.0,1.8),(-1.6,3.6,-.4),ca)))];q,W=dk(pd,mixe(expr('determinado'),expr('surpreso',ab=.2),ca) if pega_<.5 else mixe(expr('surpreso'),expr('feliz'),le),(0,0,0),90,t,wind=1.1,back=.8,fala=False,sem=('sword',),hand=tuple(hh),maos={'R':('aberta','segurar',pega_),'L':'solta'});q=(q[0]+V(*o),q[1],q[2])
        cx=mix(-1.2+vel*min(u,q_),xd+1.7,rampa(x,0,.9));eye,at=V(cx+.8,cx*k+6.4,19.2-1.6*z),V(cx+.2,cx*k+4.7,0);w=onde_monte(V(.8,6.4,19.2),V(.2,4.7,0),50,.55,150,-34);mt,pl=monte(w,.80)
        return tela(J_(NEVE_L(),tint(mt,'#dfe8f4',.55),q,v,neve_(t,190,(cx,cx*k+6,-2),(26,16,18)),poeirao(V(xd,xd*k,1.4),x-.12,26,4,.20,.8,'#eef4fc',.6)),eye,at,50,'nevada',[luz_v(I_['lamp'],1.1,t,12),(cx,cx*k+9,12,.42,.46,.58,16)],luz=raio_monte(eye,at,50,pl,.55,t),t=t,cen=(cx,cx*k+3,0),ext=14)
    if u<c2:   # sera um robo?
        x=u-c1;z=sm(x/(c2-c1));tb=[e('robô')-.62,e('robô')-.36];b=max([0]+[max(0,1-abs(u-a_)/.10) for a_ in tb]);kn=rampa(u,tb[0]-.35,tb[0]-.12)*(1-rampa(u,tb[1]+.12,tb[1]+.35));o=(-1.9,0,.9);yw=62;p=idle(t,spine=(16,0,3*math.sin(u*2.4)),head=(8,6*math.sin(u*2.6),-9));P=V(1.15,5.75,1.35);h=(('R',tuple(mix((-.55,6.55,1.85),alvo(p,o,yw,P+V(-.55*(1-b),.12*(1-b),.1)),kn))),('L',tuple((1.0,4.9,1.55))))
        q,W=dk(p,'curioso',o,yw,t,wind=.45,fala=False,sem=('sword',),hand=h,maos={'R':('apontar','punho',kn),'L':'solta'});v,I_=viajante(idle(t*1.1,head=(-5,-10,-5*b)),'inocente',(2.0,0,.6),-16,t,caj={},aceso=1.,vento=(-.65,.06,-.3),lenco=9,brilho=.1,pisca=max(0,1-abs(u-tb[1]-.32)/.09,1-abs(u-c1-.7)/.09))
        eye,at=mix((.6,7.4,17.6),(.5,7.2,15.0),z),mix((.1,5.8,0),(.3,5.9,0),z);w=onde_monte((.6,7.4,17.6),(.1,5.8,0),48,.62,190,-16);mt,pl=monte(w,.86);return tela(J_(_neve_plana(),tint(mt,'#dfe8f4',.55),q,v,neve_(t,110,(0,7,-6),(26,16,18),3,(-8,-3,1),.09)),eye,at,48,'nevada',[luz_v(I_['lamp'],1.,t,10),(0,9,12,.62,.62,.70,16)],t=t,cen=(0,4,0),ext=12)
    if u<c3:   # os creditos
        x=u-c2;z=sm(x/(c3-c2));pa=e('nome')-.08;fc=1-.82*rampa(u,pa-.35,pa);L=[];r=np.random.default_rng(3)
        for i,(w_,x_,zz,sz) in enumerate((('MÚSICA',-6.,-15,2.1),('DIREÇÃO',4.8,-19,2.4),('ARTE',-1.2,-23,2.5),('SOM',7.6,-13,1.9),('HISTÓRIA',-7.2,-24,2.5),('DESENHO',2.6,-15,1.9),('ANIMAÇÃO',-3.4,-18,2.2),('LUZ',6.4,-22,2.2),('PROGRAMAÇÃO',-1.,-26,2.4))): y=-9+i*4.1+3.3*x*1.2;q_=_texto(w_,14,sz,'#ffcf72');L.append(put((q_[0],q_[1]*fc,q_[2]*0+.95*fc),(x_,y,zz))) if -1<y<34 and fc>.03 else None
        k=livre(min(1,max(0,(u-pa+.95)/.95)));nm=_texto(NOME_A,4.4,1.3,'#ffe2a0');PN=mix(V(2.2,-3.5,-3.4),V(1.75,8.3,.2),k)+V(0,.10*math.sin(t*2),0);nm=put((nm[0],nm[1],nm[2]*0+1.15),PN) if u>pa-.95 else None;bo=rampa(u,pa+.12,pa+.40);su=rampa(x,.1,.5)*(1-rampa(u,pa-.2,pa+.1))
        q,W=dk(idle(t,head=(mix(2,-20,su)-2*bo,mix(-4,40,bo),0),spine=(-4*su,8*bo,0)),mixe(expr('feliz'),expr('surpreso',ab=.72),bo),(-2.35,0,1.2),14,t,wind=.6,hand=(('R',(-1.45,4.4,.6)),),fala=False,sem=('sword',),maos='aberta' if bo>.5 else 'solta')
        v,I_=viajante(idle(t*1.1,head=(mix(-4,-17,su)-9*bo*(1-rampa(u,pa+.7,pa+1.)),mix(0,-6,bo),0)),'normal' if u<pa+.75 else 'feliz',(2.15,0,1.4),-10,t,caj={},aceso=1.,vento=(-.7,.12,-.35),lenco=10,brilho=.25+.5*bo,carga=1.)
        eye,at=mix((.3,5.6,20.4),(.2,6.0,17.6),z),mix((0,7.6,0),(0,6.6,0),z);fl=max(0,1-abs(u-pa-.02)/.22);return tela(J_(_neve_plana(),q,v,*L,nm,motes(t,50,(0,8,-3),(16,14,10),6,'#ffd98a',.05,1.1,2.),brilhinho(PN+V(2.2,.9,.5),fl,eye,1.1,'#fff0c4',30)),eye,at,50,'cume',[luz_v(I_['lamp'],1.,t,11),(0,9,12,.60,.55,.52,16),(1.8,8.6,3.0,.55*k,.40*k,.22*k,8)],t=t,cen=(0,5,0),ext=14)
    x=u-c3;z=sm(x/(D-c3));Q=[e('ganhou')+.38,e('prêmios')-.05,e('jogo',1)-.05,e('ano')-.02];li=[e('estúdio')-.05,e('estúdio')+.28,e('levantou')-.05];X=(-2.95,2.95,-1.0,1.0);L=[];F=[]
    for x_,a_ in zip((-4.4,4.4,0),li): b,f=lampada_t((x_,12.6,-2.6),rampa(u,a_,a_+.05),t);L.append(b);F.append(f)
    al=rampa(u,e('estúdio'),e('estúdio')+.3);br=rampa(u,e('levantou')-.12,e('levantou')+.22);o=(0,0,-1.3);q,I_=criador_(t,idle(t,head=(mix(20,-6,al)-6*br,0,3*math.sin(t*2)),spine=(mix(7,-2,al),0,0),bob=.22*br*abs(math.sin(u*7))),o,0,1.05,'#1d1a2a',hand=(('L',tuple(mix((1.1,4.5,1.6),(2.1,8.1,.7),br))),('R',tuple(mix((-1.1,4.5,1.6),(-2.1,8.1,.7),br)))),maos='punho' if br>.4 else 'solta')
    for i,(q_,x_) in enumerate(zip(Q,X)):
        y=u-q_;h_=max(0,-y)*34
        if y>-.34: sq=1-.22*max(0,1-abs(y-.05)/.07);t_=taca_();L.append(put((t_[0]*V(1/sq**.5,sq,1/sq**.5),t_[1],t_[2]),(x_,4.02+h_,1.9+.5*(i>1)),20*x_,.92+.14*(i==3)));L.append(brilhinho(V(x_+.5,6.2,2.9),max(0,1-abs(y-.12)/.22),V(0,8,16),.8,'#fff0c4',30*i))
    gz=giz(MONTE_G,1.,(0,6.4,.12),.17,'#fff4da')[0]
    return tela(J_(sala_vazia(),put(J_(lousa(9.4,6.8,6.4),gz),(0,1.5,-6.6),0,1.05),tampo((0,0,2.1),9.,3.4,4.,'#7a5238'),q,*L),mix((.9,8.4,19.6),(.2,8.4,17.6),z),mix((0,6.4,0),(0,6.6,0),z),46,'testes_breu',F+[(0,9,10,.62,.46,.30,14)],t=t,cen=(0,5,0),ext=14)
# ---- 13. o mural, de noite
@unico
def bilhete_c():
    """o bilhete torto da crianca: dois bonequinhos e uma montanha, de giz de cera"""
    m=M();box(m,(0,0,0),(3.7,3.5,.06),'x',srgb('#fbf1d6'));lathe(m,[(0,.16),(.14,.12)],'x',srgb('#3f7ccf'),(0,1.55,.05),rot('x',90),seg=8);L=[static(m),risco_([(-1.55,-.95,.07),(-.35,-.62,.07),(.35,.72,.07),(.62,.42,.07),(.86,.86,.07),(1.62,-.92,.07)],1,.11,'#c98a3c',.02),risco_([(-1.6,-1.02,.075),(0,-.95,.075),(1.6,-1.04,.075)],1,.09,'#d9a13c',.02),risco_([(.66,.95,.075),(.62,1.35,.075)],1,.10,'#ffcf4a',.15)]
    L+=[palito(_pal(-1.05,-1.0,(.42,.05),0,.62),1,'#2f62b4',.085),palito(_pal(-.38,-1.02,(-.30,.16),0,.50),1,'#c4202a',.085,.12)];j=np.random.default_rng(2)
    for i,l in enumerate('DESCULPA'): L.append(put(_texto(l,.5,.36,'#3a5aa8'),(-1.38+.36*i,1.12+.07*math.sin(i*2.1),.05),R=rot('z',float(j.uniform(-13,13)))))
    return J_(*L)
def lampioes_(t,X=((-2.2,10.9),(9.4,11.3),(-9.5,11.0))):
    L=[];F=[]
    for i,(x,y) in enumerate(X): g=1+.06*math.sin(t*9+i*2)+.04*math.sin(t*17+i);q=povo.lampiao()[0];L+=[put(vareta((x,y,-.1),(x,y,1.2),.18,'#5a3a28')),put(q,(x,y,1.05),s=1.25,R=rot('z',4*math.sin(t*1.6+i)))];F.append((x,y-1.6,3.6,.62*g,.39*g,.18*g,11))
    return J_(*L),F
def s_mural_n(u,D,t):
    """o mural a noite, com lampioes; de perto, o bilhete torto de uma crianca; ele pensa e escreve o dele"""
    e=em_('mural-a-noite');c1=e('pedir')-.40;PC=V(4.15,6.1,.14)
    if u<c1:
        z=sm(min(1,u/(c1*.94)));la,F=lampioes_(t);return tela(J_(mural_d(),la,put(bilhete_c(),PC,R=rot('z',-6))),mix((-.6,8.6,23.0),(3.75,6.5,8.6),z),mix((.3,7.6,0),(4.1,6.15,0),z),mix(48,44,z)[()],'duna_noite',F+[(4.4,8.4,6.5,.26,.18,.10,9)],t=t,cen=(2,6,1),ext=13)
    x=u-c1;z=sm(x/(D-c1));PP=V(7.75,6.15,.30);la,F=lampioes_(t,((4.6,11.2),(12.6,11.0)));es=rampa(u,e('desculpa')-.22,e('desculpa')+.02);k=min(1,max(0,(u-e('desculpa'))/(D-.55-e('desculpa'))));w=2.2;ln=min(2,int(k*3));f=k*3-ln if k<1 else 1.;pt=PP+V(mix(-w/2,w/2,f),.42-.62*ln+.07*math.sin(u*31),.12)
    o=(7.2,0,2.45);yw=150;p=idle(t,spine=(5,0,0),head=(mix(-10,5,es),mix(-24,-6,es)+3*math.sin(t*1.2),mix(-8,-3,es)));h=(('R',tuple(mix((-.55,6.35,1.85),alvo(p,o,yw,pt+V(.16,-.22,.34)),es))),('L',alvo(p,o,yw,PP+V(-1.42,-.65,.12))));q,W=dk(p,mixe(expr('curioso'),expr('sereno'),es),o,yw,t,wind=.15,fala=False,sem=('sword',),hand=h,maos={'R':'pinca','L':'aberta'},pulso={'L':((0,1,.15),(0,0,1))})
    mr=palma(W,'R',.10,.22)[0];lp=vareta(mr+V(.22,.42,.25),mix(mr+V(-.25,-.30,-.30),pt,es),.13,'#d9a13c');m=M();box(m,(0,0,0),(3.0,2.4,.06),'x',srgb('#fff7e0'));lathe(m,[(0,.16),(.14,.12)],'x',srgb('#c4202a'),(0,1.0,.05),rot('x',90),seg=8);P=J_(static(m))
    T=_texto('DESCULPA',w,.46,'#2a2330');T=tuple(v[T[0][...,0].mean(1)<(-w/2+w*(1. if ln>0 or k>=1 else f if k>0 else -1))] for v in T);R_=[put(T,(0,.42,.05)) if len(T[2]) else None]+[risco_([(-w/2+w*j/14,.42-.62*i+.06*math.sin(j*2.4+i),.05) for j in range(15)],1. if ln>i or k>=1 else f if ln==i else 0,.055,'#6a5f68',.02) for i in(1,2)]
    return tela(J_(mural_d(),la,q,put(J_(P,*R_),PP),lp),mix((19.4,7.9,8.6),(17.9,7.6,7.6),z),mix((7.6,6.9,1.6),(7.7,6.8,1.6),z),46,'duna_noite',F+[(11.5,8.8,5.6,.62,.42,.22,10)],t=t,cen=(7,5,1),ext=10)
# ---- 14. a carta
def jornada_tv(t):
    """na televisao: um viajante grande e um pequeno, lado a lado, indo para a montanha"""
    eye,at=(0,6.4,13.5),(0,5.2,0);cn,pl=areal_(eye,at,44,.30,dist=190,esc=.80);a=vermelho(viajante(walk(t*6,.9),'normal',(-1.7,0,0),176,t,.66,vento=(.5,.15,.3),lenco=9)[0]);b=vermelho(viajante(walk(t*7.4+1,.9),'normal',(1.5,0,.5),182,t,.45,vento=(.5,.15,.3),lenco=8)[0]);return tela(J_(cn,a,b),eye,at,44,'duna',luz=raio_monte(eye,at,44,pl,.9,t),t=t,cen=(0,3,0),ext=13)
def chapada(q,z,cor,esc=1.,o=(0,0),e=0.):
    """a sombra de uma malha na parede z: so a silhueta, chapada"""
    T=q[0].copy();n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0])[:,2];T[n<0]=T[n<0][:,::-1];T=T[np.abs(n)>1e-5];T[...,0]=T[...,0]*esc+o[0];T[...,1]=T[...,1]*esc+o[1];T[...,2]=z+.0004*T[...,2];return T,np.tile(srgb(cor) if isinstance(cor,str) else cor,(len(T),1)),np.full(len(T),float(e))
@unico
def parede_c():
    m=M();[box(m,(i*2.2,-.2,k*4.6-6),(2.14,.4,4.52),'x',srgb('#6a4a38')*(1+.05*math.sin(i*3+k))) for i in range(-10,11) for k in range(7)];box(m,(0,13,-6.6),(52,30,.5),'x',srgb('#b98f74'));box(m,(0,.8,-6.2),(52,1.5,.3),'x',srgb('#7a5a48'));return static(m)
def pai_filha(t,en=0.,yaw=180,frente=False):
    """as duas sombras no sofa: a grande e a pequena, que encosta a cabeca na grande. Devolve a malha; o controle vai com a pequena"""
    c=math.cos(math.radians(yaw));P,F=V(1.45*c,.30,.50*c),V(-1.95*c+.62*en*c,.78,1.30*c);sg=1.
    a,Ia=sombra_dela(t,sentado_(t,spine=(1,0,0),head=(3+2*math.sin(t*.8),14*en,9*en)),tuple(P),yaw,None,1.06,'#1c1722','prog4',hand=(('L',(1.2,4.2,1.5)),('R',tuple(mix((-1.2,4.2,1.5),(-1.9,4.8,1.2),en)))),maos='solta')
    b,Ib=sombra_dela(t+1.3,sentado_(t,root=(0,0,-9*en),spine=(4,0,-5*en),head=(4-3*en,8*en,-17*en),shinL=(70+9*math.sin(t*1.7),0,0),shinR=(70-9*math.sin(t*1.7),0,0)),tuple(F),yaw,None,.76,'#241b28','aluna',hand=(('R',(-.70,5.2,2.1)),('L',(.70,5.2,2.1))),maos='segurar');k=Ib['g'](np.array([(palma(Ib['W'],'R',.1)[0]+palma(Ib['W'],'L',.1)[0])/2]))[0];return J_(a,b,put(controle('#6a6a78'),k,yaw,.78))
def s_carta(u,D,t,fase=None):
    """a carta fechada sob a luz; duas sombras no sofa, uma grande e uma pequena, com o deserto na televisao; na parede as sombras viram dois viajantes, e o maior segue em frente, para a luz"""
    from cenas.fromsoftware_porco import envelope
    e=em_('carta');c1=e('menina')-.42;c2=e('desde')-.16
    if u<c1:
        z=sm(u/c1);p=idle(t,spine=(10,0,0),head=(24,0,0));o=(0,0,-1.35);k=rampa(u,e('carta')-.2,e('carta')+.45);q,I_=criador_(t,p,o,0,1.,'#1b1722',hand=(('L',alvo(p,o,0,V(mix(2.3,1.55,k),4.42,1.55))),('R',alvo(p,o,0,V(mix(-2.3,-1.55,k),4.42,1.55)))),maos='aberta',pulso={'L':((-.35,-.1,1),(0,-1,0)),'R':((.35,-.1,1),(0,-1,0))})
        en=envelope();w=np.ptp(en[0][...,0]);h=np.ptp(en[0][...,1]);cc=en[0].reshape(-1,3).min(0)*.5+en[0].reshape(-1,3).max(0)*.5;en=(en[0]-cc,en[1],en[2]);sc=3.3/w
        return tela(J_(sala_vazia(),tampo((0,0,1.9),9.,4.2,4.,'#7a5238'),q,put(en,(0,4.10,2.15),s=sc,R=rot('y',4)@rot('x',-90)),put(abajur((0,0,0),t),(3.3,4.0,1.0),0,1.25)),mix((.6,11.6,11.6),(.2,10.6,8.4),z),mix((0,4.7,.8),(0,4.3,1.7),z),42,'casa_',[(3.3,6.6,1.8,1.6,1.12,.55,10),(-2,9,8,.42,.34,.28,13)],t=t,cen=(0,4,1),ext=9)
    if u<c2:
        x=u-c1;z=sm(x/(c2-c1));en=rampa(u,e('momento')-.1,e('divertido')+.35);g=1+.10*math.sin(t*2.1)+.35*rampa(u,e('dois'),c2)
        return tela(J_(quarto(),na_tv(lambda:jornada_tv(u+2),170,96),put(sofa_baixo('#5f5a78'),(0,0,2.),180),put(pai_filha(t,en,180),(0,0,2.)),abajur_chao((-6.9,0,-1.5))),mix((1.2,10.8,24.0),(.5,10.0,18.2),z),mix((0,8.6,-3),(0,8.4,-3),z),46,'casa_',[(0,12,-3,1.10*g,.80*g,.42*g,21),(0,7.5,-1.0,.80*g,.56*g,.28*g,12),(-6.9,9.6,-.4,.75,.50,.24,11)],t=t,cen=(0,6,0),ext=16)
    x=u-c2;z=sm(x/(D-c2));mo=rampa(x,.35,1.35) if fase is None else fase;pa=rampa(u,e('poucos')-.2,e('ele')+.1);ir=max(0,u-(e('ele')-.35));g=1+.07*math.sin(t*2.1);par=srgb('#b98f74');som_=par*.17;ZP=-6.30;yb=5.4
    if fase is None and 0<mo<1: A,B=[np.asarray(s_carta(u,D,t,k)).astype(np.float32) for k in(0.,1.)];return np.clip(A*(1-mo)+B*mo,0,255).astype(np.uint8)
    sb=rampa(x,.6,2.4);pf=pai_filha(t,1.,0);L=[parede_c(),put(sofa_baixo('#5f5a78'),(0,0,0)),pf]
    if mo<1: L.append(chapada(pf,ZP,mix(par,som_,1-mo),1.75,(0,1.2)))
    if mo>0:   # os dois viajantes, na parede
        w_=x*1.25;xg=1.9+w_*.35+1.7*max(0,ir)**1.35;xp=-2.9+w_*.35*(1-rampa(ir,0,.6));so=rampa(xg,5.4,7.6)
        G_=viajante(walk(x*4.6+2.1*ir,1.,head=(-3,0,0)),'fechado',(0,0,0),82,t,1.02,caj=dict(),vento=(-.85,.10,0),lenco=9)[0];Pq=viajante(pm(walk(x*6.2,1.),idle(t,head=(-9,0,0)),rampa(ir,.2,.6)),'fechado',(0,0,0),82,t,.70,vento=(-.85,.10,0),lenco=9,hand=(('L',(1.9,7.9,.9)),) if ir>.75 else None,maos='aberta' if ir>.75 else None)[0]
        L.append(chapada(G_,ZP+.02,mix(mix(par,som_,mo),par*1.25,so),1.,(xg,yb)));L.append(chapada(Pq,ZP+.02,mix(par,som_,mo),1.,(xp,yb)));n=28;m=M();[m.quad(V(-14+i,yb-.10+.16*math.sin(i*.7),ZP+.01),V(-13+i,yb-.10+.16*math.sin((i+1)*.7),ZP+.01),V(-13+i,yb+.04+.16*math.sin((i+1)*.7),ZP+.01),V(-14+i,yb+.04+.16*math.sin(i*.7),ZP+.01),mix(par,som_,mo*.8),'x',v=0) for i in range(n)];L.append(static(m))
        if ir>.55: kk=rampa(ir,.55,.9);PN=mix(V(5.6,yb+5.2,ZP+.6),V(xp+.7,yb+7.0,ZP+.6),sm(min(1,(ir-.55)/1.0)));L.append(put(_nota(),PN,s=.62*kk,R=rot('y',18*math.sin(t*2))))
    lx=8.4;br=.45+.55*mo+.35*rampa(ir,0,.8);LZ=[([V(lx-4.6,yb-3,ZP),V(lx+6,yb-3,ZP),V(lx+6,yb+15,ZP),V(lx-1.6,yb+15,ZP)],(1.,.80,.46),.42*br,120)]
    eye=mix(mix((.3,8.0,19.0),(.5,8.6,17.6),sb),(1.4,9.6,16.2),pa);at=mix(mix((0,6.8,-3),(.3,8.2,-5),sb),(1.4,9.9,-6),pa);return tela(J_(*L),eye,at,50,'casa_',[(1,10,5,1.65*g,1.12*g,.55*g,18),(lx-1,yb+4,-3,1.5*br,1.0*br,.45*br,13)],luz=LZ,t=t,cen=(0,6,-2),ext=15)
# ---- 15. a beira, de novo. O fim volta para o primeiro quadro do video
def s_beira(u,D,t):
    """de costas para o estranho, na beira, ele se encolhe esperando o cutucao; o toque e leve, o lampiao acende e os dois voam por cima do buraco para a montanha; o clarao devolve o primeiro quadro"""
    e=em_('beira-de-novo');fi=e('troca',fim=True);tq=fi+.28;c1=tq+1.42;cl=D-1.02;c2=D-.62;OU=np.array([255.,226.,160.])
    if u>=c2: im=np.asarray(desenha_b(u-D,u-D)).astype(np.float32);k=(1-rampa(u,c2,D-.12));return np.clip(im*(1-k)+OU*k,0,255).astype(np.uint8)
    if u<c1:
        x=u-tq;z=sm(u/c1);ZR=-(RAIO_B+.95);o=(-.55,0,ZR);en=rampa(u,e('mundo')-.05,e('troca')-.05)*(1-rampa(x,.45,.85));ol=rampa(x,.35,.55);sor=rampa(x,.70,1.0);ch=tq-.42;run=max(0,ch-u)*7.4;ve=rampa(u,e('mudou')+.05,e('mudou')+.35)
        p=pm(idle(t,head=(17,4*math.sin(t*.9),0),spine=(5,0,0)),idle(t,head=(9,-4,0),spine=(9,0,0),bob=-.62,thighL=(-34,0,5),shinL=(52,0,0),footL=(-18,0,0),thighR=(-34,0,-5),shinR=(52,0,0),footR=(-18,0,0)),en);p=pm(p,dict(p,head=(17-6*ve,-26*ve,0)),ve*(1-en)*(x<0));p=pm(p,dict(p,head=(-4,-46,3)),ol)
        h=(('L',tuple(mix((1.45,4.4,.6),(.75,6.0,1.75),en))),('R',tuple(mix((-1.45,4.4,.6),(-.75,6.0,1.75),en))));f=mixe(mixe(expr('sereno'),expr('medo'),ve),expr('dor'),en);f=mixe(mixe(f,expr('surpreso'),ol),expr('feliz'),sor)
        q,W=dk(p,f,o,0,t,wind=.55,fala=False,sem=('sword',),hand=h,maos=('solta','punho',en));kl=rampa(x,.05,.30);kl*=1 if x>.42 else .6+.4*math.sin(u*55);q=acesa(q,rampa(x,.30,.8),'#ffc46a',1.4)
        fv=V(-.24,0,-.97);dv=V(-3.35,0,ZR-.10);ov=dv+fv*run;est=rampa(x,-.30,-.02);pv=pm(corre(-passo(run,VS)*1.25,.85) if run>.05 else idle(t),idle(t,spine=(4,0,0),head=(-12,0,0),bob=.10),rampa(u,ch-.05,ch+.2));sh=W['spine'][0]@V(-1.72,5.95,.05)+W['spine'][1];yv=mix(14,72,rampa(u,ch-.1,ch+.15));hv=[('L',tuple(mix((1.5,4.4,.6),alvo_v(pv,ov,yv,sh+V(-.10,.06,-.02)),est)))]
        v,I_=viajante(pv,'normal' if x<.5 else 'feliz',tuple(ov),yv,t,caj={},hand=hv,maos={'L':'aberta'},aceso=max(0,kl),brilho=rampa(x,.3,.8),carga=1.,vento=(-.70,.15,-.55) if run>.05 else (-.8,.08,-.35),lenco=10)
        eye0=(.6,7.2,9.6);eye,at=mix(eye0,(-.1,6.4,7.0),z),mix((-.7,5.3,ZR),(-1.45,5.1,ZR),z);w=onde_monte(eye0,(-.7,5.3,ZR),50,.62,230,-16);mt,pl=monte(w,.92);L=[areal(True),mt,placa_ab((3.7,0,-12.4),-10,t,s=1.15),q,v,ouro_sobe((-1.1,0,ZR),t,rampa(x,.35,.9),60,3.2,9.,6,.10)]
        if run>.05: L.append(spray(ov,t,22,.7,3,tuple(fv)))
        if kl>0: L.append(brilhinho(I_['lamp']+V(0,0,.3),kl*(1-.5*rampa(x,.4,.9)),eye,.8,'#ffe0a0',15))
        return tela(J_(*L),eye,at,50,'duna_tarde',[luz_v(I_['lamp'],max(0,kl),t,12),(0,8,2,1.0,.74,.52,14)],luz=raio_monte(eye,at,50,pl,.9,t),t=t,cen=(0,3,ZR),ext=14)
    x=u-c1;z=x/(c2-c1);s_=sm(min(1,z*1.02));P=mix(V(0,1.6,7.0),V(0,13.5,-17),z**1.15);eye0=V(1.0,7.0,25.5);eye,at=mix(eye0,V(.6,12.6,12.0),s_),mix(V(0,4.6,0),V(0,15.6,-22),s_);w=onde_monte(eye0,(0,4.6,0),52,.30,230,-16);mt,pl=monte(w,.95)
    vo=lambda f:idle(t,root=(26,0,5*math.sin(t*1.7+f)),head=(-20,0,0),thighL=(12,0,6),shinL=(22+9*math.sin(t*3+f),0,0),footL=(30,0,0),thighR=(20,0,-6),shinR=(14+9*math.sin(t*3+f+1),0,0),footR=(30,0,0),armL=(-22,0,74+9*math.sin(t*2.4+f)),armR=(-22,0,-74-9*math.sin(t*2.4+f)),foreL=(-12,0,0),foreR=(-12,0,0))
    q,W=dkp(vo(0),'feliz',tuple(P+V(-2.4,-1.5,0)),176,t,wind=1.0,back=1.1,fala=False,sem=('sword',),maos='aberta');q=acesa(q,1,'#ffc46a',1.2);v,I_=viajante(vo(1.4),'feliz',tuple(P+V(2.2,1.1,-.4)),184,t,.62,caj=dict(eixo=(0,1,.15),desl=.4),hand=(('R',(-1.7,5.6,1.5)),),aceso=1.,brilho=1.,carga=1.,vento=(.10,-.10,1.0),lenco=11)
    im=np.asarray(tela(J_(areal(True),mt,placa_ab((3.7,0,-12.4),-10,t,s=1.15),q,v,ouro_sobe(P+V(0,-4,1.5),t,1.,80,4.4,12.,6,.11)),eye,at,52,'duna_tarde',[luz_v(I_['lamp'],1.2,t,14),(*(P+V(0,5,7)),1.1,.80,.50,15)],luz=raio_monte(eye,at,52,pl,1.+.8*s_,t),t=t,cen=tuple(P*V(1,.5,1)),ext=22)).astype(np.float32);k=rampa(u,cl-.25,c2-.02);return np.clip(im*(1-k)+OU*k,0,255).astype(np.uint8)
SC={'empurrao':s_empurrao,'sala-de-testes':s_sala,'desculpa':s_desculpa,'deserto':s_deserto,'panos':s_panos,'placar':s_placar,'colher':s_colher,'nome':usa('nome',com=nome_com,clima='duna_tarde'),'brilho':s_brilho,'notinha':s_notinha,'ultima-luz':s_ultima,'nome-no-ceu':s_ceu,'mural-a-noite':s_mural_n,'carta':s_carta,'beira-de-novo':s_beira}
EMO={'empurrao':'medo feliz surpreso','sala-de-testes':'serio triste','desculpa':'curioso curioso','deserto':'feliz feliz ironico curioso','panos':'feliz medo surpreso vazio','placar':'ironico','colher':'curioso feliz feliz triste','nome':'sereno','brilho':'surpreso feliz','notinha':'surpreso bravo feliz','ultima-luz':'triste','nome-no-ceu':'determinado curioso surpreso feliz','mural-a-noite':'sereno','carta':'sereno','beira-de-novo':'medo surpreso feliz'}
def cabe(txt,s,larg=960): return min(s,s*larg*pecas.W/1080/max(1,CZ(s).getlength(txt)))
def titulos(a,name,u,D,t):
    b=lambda im,tx,cy,tam,x,cor,al,e0=.14:np.clip(bate(im.astype(np.float32),tx,cy,tam,x,cor,al,.16,e0),0,255).astype(np.uint8)
    e=lambda w,n=0,f=False:_em(name,w,n,f)
    if name=='empurrao':
        h=e('empurra')+.20
        if u>=h: return b(a,'EMPURROU?!',150,cabe('EMPURROU?!',190,980),u-h,OURO_T,1-rampa(u,D-.34,D-.10),.30)
    if name=='desculpa':
        h=e('foi')-.30
        if u>=h: a=np.asarray(a).astype(np.float32);g=np.clip(1.25-np.arange(a.shape[0])/a.shape[0]/.13,0,1)[:,None,None];return b(a*(1-.62*g*rampa(u,h,h+.2)),'O QUE MUDOU?',150,cabe('O QUE MUDOU?',150,960),u-h,OURO_T,1-rampa(u,D-.24,D-.04),.18)
    if name=='deserto':
        h=e('journey')-.05;c1=e('você')-.12
        if h<=u<c1:
            al=1-rampa(u,c1-.16,c1);a=b(a,'JOURNEY',165,cabe('JOURNEY',185,940),u-h,OURO_T,al,.18);k=e('dois')-.05
            return b(a,'2012',290,92,u-k,CLARO,al,.10) if u>=k else a
    if name=='placar':
        Q=QD(e);c1=Q[0]-.12;c2=e('teve')-.16
        if u<c1: return b(a,'O PLANO',130,120,u-.05,OURO_T,1-rampa(u,c1-.12,c1),.14) if u>=.05 else a
        if u<c2: i=sum(u>=q for q in Q);n=('0 x 0','0 x 1','1 x 1','1 x 2','2 x 3')[i];return b(b(a,n,140,165,u-(Q[i-1] if i else c1),OURO_T,1-rampa(u,c2-.12,c2),.16),'QUEDAS',262,64,u-Q[0]+.1,CLARO,1-rampa(u,c2-.12,c2),.05)
    return a
# ---- som: EV[cena] = lambda duracao: [(arquivo em public/audio/sfx, instante na cena, volume[, segundos])]
def _passos(a,b,p,v): return [('3d/bota_pisa',a+p*i,v) for i in range(int(max(0,(b-a)/p)))]
def _ev_empurrao(d):
    T=em('empurrao','empurra')+.13;return [('3d/vento',0,.22,3.),('3d/pedra_cai',.05,.30)]+_passos(.02,em('empurrao','deserto')+.10,.235,.20)+[('3d/petalas_',em('empurrao','deserto')+.45,.30),('3d/duvida',em('empurrao','ajudar')-.15,.28),('whoosh',T-.34,.45),('3d/toc',T-.02,1.),('impact',T,.60),('3d/tombo_longe',T+.42,.55),('3d/assobio',T+.25,.40),('3d/petalas_',T+1.45,.45),('3d/plim',T+1.95,.40)]
def _ev_sala(d):
    m=em('sala-de-testes','mal')-.06;r=em('sala-de-testes','ruim')-.30;return [('3d/turba',0,.28,4.6)]+[('3d/tique',.35+.34*i,.18) for i in range(12)]+[(('3d/toc'),q,.30) for q in(.24+1.0,.24+1.9+.62)]+[('3d/risca',m,.65),('3d/arrasta',em('sala-de-testes','perguntou')-.15,.40,.6),('3d/batida',em('sala-de-testes','perguntou')+.38,.40),('3d/pagina',r+.1,.35)]
def _ev_desculpa(d): return _passos(.1,em('desculpa','gente')-.05,.37,.22)+[('3d/pagina',.6,.25),('3d/duvida',em('desculpa','desculpa'),.30)]+[('3d/toc',em('desculpa','perdeu')-1.05+.34*i,.50) for i in range(4)]+[('3d/plim',em('desculpa','caminho')-.30,.32),('whoosh',em('desculpa','foi')-.50,.34)]
def _ev_deserto(d):
    c1=em('deserto','você')-.12;c2=em('deserto','não')-.16;return [('3d/vento',0,.30,5.),('riser',0,.24),('3d/sino_longe',em('deserto','journey')-.05,.55),('3d/arrasta',c1,.22,2.6),('whoosh',c1,.38),('whoosh',c2+.15,.30),('3d/duvida',c2+.42,.34),('3d/rangido',em('deserto','ninguém'),.24),('3d/vento',em('deserto','caminho')-.4,.20,4.),('3d/plim',em('deserto','aparecer')+.05,.45)]
def _ev_panos(d):
    r=em('panos','roubado')-.02;c=em('panos','aí')-.12;return [('3d/petalas_',.55,.40),('3d/plim',.62,.40),('3d/petalas_',2.35,.36),('3d/toc',3.05,.30),('3d/duvida',em('panos','resultado')-.12,.34)]+_passos(em('panos','um')+.05,r-.1,.42,.24)+[('impact',r,.72),('3d/batida',r,.62),('3d/pedra_cai',r+.12,.40),('3d/petalas_',c+.05,.45),('3d/confete_',em('panos','botou')-.1,.45),('3d/petalas_',em('panos','pano',1),.40),('3d/petalas_',em('panos','vontade')+.2,.34)]+_passos(em('panos','briga'),d-.4,.46,.20)
def _ev_placar(d):
    Q=QD(em_('placar'));j=em('placar','jogar')-.10;return [('3d/risca',.12,.45),('3d/risca',.60,.38),('3d/sobe',em('placar','empurrar'),.28,1.),('3d/plim',em('placar','juntos')+.05,.40)]+[('3d/toc',q,.80) for q in Q]+[('whoosh',q+.06,.40) for q in Q]+[('3d/bip',q+.04,.30) for q in Q]+[('3d/tombo_longe',Q[3]+.34,.50),('3d/arrasta',j+.06,.30,.4),('3d/batida',j+1.0,.42)]
def _ev_colher(d):
    Q=CD(em_('colher'));return [q for i,a in enumerate(Q) for q in([('3d/lata',a+.62,.62)]+([('3d/koto_curto',a+.30,.34),('3d/toc',a+.72,.30)] if i<4 else []))]+[('3d/lata',Q[4]+.86,.24),('3d/duvida',Q[4]+1.0,.30),('3d/lamento_curto',Q[4]+1.7,.30)]
def _ev_brilho(d):
    p=em('brilho','empurrão')-.02;c=em('brilho','perto');return [('3d/vento',0,.20,4.),('whoosh',p-.28,.36),('3d/petalas_',p,.50),('3d/plim',p+.06,.35),('3d/liga',c-.03,.60),('3d/plim',c+.10,.50),('3d/cura',em('brilho','brilham')-.15,.45),('riser',em('brilho','ganham')-.75,.30),('3d/petalas_',em('brilho','ganham')+.05,.42),('3d/sobe',em('brilho','força')-.2,.26,1.6)]
def _ev_notinha(d):
    n1=em('notinha','notinha')-.06;n2=em('notinha','alguém')+.10;n3=em('notinha','notinha',1)+.25;return [q for c in('nomes','conversa','convites') for q in[('3d/petalas_',em('notinha',c)+.10,.46),('3d/apaga',em('notinha',c)+.12,.40)]]+[('3d/sineta',n1,.62),('3d/bufada',em('notinha','xingar')-.15,.40),('3d/sininho',n2,.70),('3d/sineta',n3,.44),('3d/sininho',n3+.24,.48),('3d/sineta',n3+.48,.44)]
def _ev_ultima(d):
    c=em('ultima-luz','acabou')-.26;return _passos(.05,em('ultima-luz','dinheiro')-.2,.40,.24)+[('3d/desliga',em('ultima-luz','caro')+.02,.60),('3d/desliga',em('ultima-luz','jogo')+.12,.60)]+[('3d/moeda_cai',em('ultima-luz','dinheiro')-.18+x,.18) for x in(.18,.38)]+[('3d/toc',c+.33,.55),('3d/tique',c+.52,.40),('3d/desliga',em('ultima-luz','quebrou')-.05,.65),('3d/risca',em('ultima-luz','estúdio'),.34),('3d/risca',em('ultima-luz','conseguir'),.34),('3d/risca',em('ultima-luz','terminar'),.34)]
def _ev_ceu(d):
    q=em('nome-no-ceu','atravessavam')+.05;r=em('nome-no-ceu','robô');n=em('nome-no-ceu','nome')-.08;return [('3d/vento',0,.42,4.2),('3d/vento',2.,.34,4.2)]+_passos(.1,q,.38,.22)+[('whoosh',q-.12,.55),('3d/batida',q+.20,.48),('3d/toc',em('nome-no-ceu','juntos')-.32,.40),('3d/toc',r-.62,.75),('3d/toc',r-.36,.75),('3d/bip',r-.10,.24),('3d/luz_desce',em('nome-no-ceu','só'),.34,1.6),('3d/sino_longe',em('nome-no-ceu','créditos'),.36),('3d/sininho',n,.62),('3d/plim',n+.05,.55)]+[('3d/batida',em('nome-no-ceu','ganhou')+.38,.50),('3d/batida',em('nome-no-ceu','prêmios')-.05,.50),('3d/batida',em('nome-no-ceu','jogo',1)-.05,.50),('3d/batida',em('nome-no-ceu','ano')-.02,.55),('3d/liga',em('nome-no-ceu','estúdio')-.05,.50),('3d/liga',em('nome-no-ceu','estúdio')+.28,.50),('3d/liga',em('nome-no-ceu','levantou')-.05,.60)]
EV={'empurrao':_ev_empurrao,'sala-de-testes':_ev_sala,'desculpa':_ev_desculpa,'deserto':_ev_deserto,'panos':_ev_panos,'placar':_ev_placar,'colher':_ev_colher,'brilho':_ev_brilho,'notinha':_ev_notinha,'ultima-luz':_ev_ultima,'nome-no-ceu':_ev_ceu,
 'mural-a-noite':lambda d:[('3d/grilos',0,.16,3.),('3d/grilos',3.,.14,2.9),('3d/pagina',em('mural-a-noite','conversa'),.26),('3d/risca',em('mural-a-noite','desculpa')+.05,.38),('3d/risca',em('mural-a-noite','desculpa')+.60,.34),('3d/risca',em('mural-a-noite','trás')-.05,.34)],
 'carta':lambda d:[('3d/pagina',em('carta','carta')-.1,.34),('3d/sininho',em('carta','ele')+.35,.30)],
 'beira-de-novo':lambda d:[('3d/vento',0,.24,5.)]+_passos(em('beira-de-novo','mesmas')-.35,em('beira-de-novo','troca',fim=True)-.15,.235,.14)+[('3d/liga',em('beira-de-novo','troca',fim=True)+.33,.50),('3d/plim',em('beira-de-novo','troca',fim=True)+.42,.50),('3d/petalas_',em('beira-de-novo','troca',fim=True)+1.0,.40),('3d/vento',em('beira-de-novo','troca',fim=True)+1.6,.34,3.6),('riser',d-2.3,.34)]}
def curvas(S,tot):
    """trilha de aventura no gancho; tensa e baixa nos testes; volta comica ate a colher; sobe na virada; piano no preco e na carta; termina no mesmo volume em que comeca"""
    a=lambda c,*k:S[c][0]+em(c,*k);f=lambda c:S[c][0];z=lambda c:sum(S[c])
    T=[(0,.40),(a('empurrao','empurra')+.05,.36),(a('empurrao','empurra')+.16,.06),(a('empurrao','abismo'),.10),(z('empurrao')-.2,.34),(f('sala-de-testes')+.5,.28),(a('sala-de-testes','criador')-.3,.26),(a('sala-de-testes','mal'),.10),(z('sala-de-testes'),.14),(f('desculpa')+.5,.28),(z('desculpa'),.30),(f('deserto')+.3,.40),(a('deserto','você'),.36),(a('deserto','nada'),.28),(z('deserto'),.32),(f('panos')+.4,.30),(a('panos','resultado')-.2,.30),(a('panos','resultado'),.16),(a('panos','roubado')-.1,.14),(a('panos','aí'),.34),(a('panos','ninguém'),.26),(z('panos'),.22),(f('placar')+.3,.30),(a('placar','você'),.36),(a('placar','teve')-.1,.34),(a('placar','teve')+.1,.12),(z('placar'),.16),(f('colher')+.4,.30),(a('colher','tanto'),.30),(a('colher','faz',1)+.3,.16),(z('colher'),.18)]
    T+=[(f('nome')+.5,.22),(z('nome'),.26),(f('brilho')+.3,.20),(a('brilho','lugar'),.18),(a('brilho','perto')+.2,.32),(a('brilho','força'),.46),(z('brilho')-.2,.44),(f('notinha')+.4,.30),(z('notinha'),.26),(f('ultima-luz')+.3,.0),(z('ultima-luz')-.3,.0),(f('nome-no-ceu')+.2,.34),(a('nome-no-ceu','teve'),.28),(a('nome-no-ceu','nome')-.1,.34),(a('nome-no-ceu','gente'),.40),(z('nome-no-ceu')-.3,.42),(f('mural-a-noite')+.6,.18),(z('mural-a-noite')-.3,.12),(f('carta')+.2,.0),(z('carta')-.2,.0),(f('beira-de-novo')+1.2,.12),(a('beira-de-novo','troca',0,True)+.35,.24),(a('beira-de-novo','troca',0,True)+1.8,.48),(tot-1.0,.48),(tot,.40)]
    p=f('ultima-luz')-.15;q=f('carta')-.25;P1=[(0,.0),(.5,.36),(5.4,.36),(6.6,.0)];P2=[(0,.0),(.8,.34),(12.4,.38),(14.6,.0)]
    return sorted(T,key=lambda k:k[0]),[(0,0),(tot,0)],[(p,p+6.6,P1),(q,q+14.6,P2)],.03
DESC={'empurrao':'pendurado na beira de um buraco, ele sorri para o cajado do estranho, leva um toc na testa e cai; o chapeu pousa no capuz do outro',
 'sala-de-testes':'sombras riem no sofa vendo dois bonecos se empurrarem na televisao; o criador risca AMIZADE, senta no chao e ganha um lenco',
 'desculpa':'parede cheia de bilhetes com DESCULPA em varias linguas; o estranho prega mais um na ponta dos pes',
 'deserto':'a camera passa por cima da duna e o deserto se abre; ele escorrega na areia, procura a espada que nao tem e ve um pontinho azul',
 'panos':'ele esconde um pano no chapeu, os dois andam de costas e batem na mesma pedra; chove pano e eles se cruzam sem olhar',
 'placar':'na prancheta um boneco ajuda o outro a subir; na realidade os dois se derrubam no buraco, com placar',
 'colher':'de babador no cadeirao, ele derruba a colher quatro vezes para ver a especialista pular; na quinta ela nao liga',
 'brilho':'a mao dele atravessa o estranho como luz; chegam perto, o lampiao e a capa acendem e os dois sobem do chao',
 'notinha':'as placas NOME, CHAT e CONVITE viram areia; ele tenta xingar e so saem notinhas de luz; o estranho responde com tres',
 'ultima-luz':'as lampadas se apagam, levam a cadeira, do cofrinho cai um botao e o criador termina a montanha na luz do lampiao',
 'nome-no-ceu':'na nevasca o estranho volta para buscar ele; no alto os creditos sobem e um nome para ao lado do estranho; os premios chegam',
 'mural-a-noite':'o mural de desculpas a noite, com lampioes: o bilhete torto de uma crianca, e ele escrevendo o dele',
 'carta':'uma carta fechada, duas sombras no sofa diante do deserto na televisao, e na parede elas viram dois viajantes',
 'beira-de-novo':'na beira do buraco ele se encolhe esperando o empurrao; o toque e leve, o lampiao acende e os dois voam para a montanha'}
MOMENTO={'empurrao':{'deserto':'o estranho para na beira e estende o cajado','ajudar':'ele estende a mao','empurra':'toc na testa','abismo':'ele despenca'},
 'sala-de-testes':{'criador':'corta para a prancheta','mal':'risca AMIZADE','perguntou':'senta no chao','ruim':'o Donecker oferece o lenco'},
 'desculpa':{'gente':'ele para de andar','desculpa':'le o bilhete','estranho':'corta para o estranho pregando','perdeu':'marteladas','caminho':'ele toca no galo','foi':'olha para a camera'},
 'deserto':{'journey':'titulo JOURNEY','dois':'texto 2012','você':'escorrega na areia','não':'procura a espada','ninguém':'olha a placa vazia','nada':'abre os bracos','caminho':'corta para ele de costas','aparecer':'poe a mao na testa'},
 'panos':{'resultado':'os dois se veem e congelam','um':'comecam a andar de costas','outro':'corta para a pedra','roubado':'batem na mesma pedra','aí':'corta para a chuva','botou':'comeca a chover pano','pano_1':'mais pano','vontade':'o monte cresce','briga':'os dois se cruzam sem olhar'},
 'placar':{'empurrar':'um boneco empurra o outro','subirem':'chega em cima','juntos':'os dois em cima','você':'primeira queda','sabe':'segunda e terceira quedas','deu':'caem abracados','teve':'corta para a sombra no sofa','jogar':'afasta o outro controle'},
 'colher':{'psicologia':'primeira colher','repete':'segunda','barulho':'terceira','novo':'quarta','tanto':'quinta, sem reacao'},
 'brilho':{'empurrão':'a mao atravessa','contrário':'o estranho da um passo','lugar':'para perto','quando':'corta para os dois de frente','perto':'o lampiao acende','brilham':'a capa acende','ganham':'saem do chao','força':'a trilha cresce e entra o som de subida'},
 'notinha':{'nomes':'NOME vira areia','conversa':'CHAT vira areia','convites':'CONVITE vira areia','pra':'corta para mais perto','falar':'vai reclamar','notinha':'sai a primeira notinha','xingar':'fica bravo','alguém':'sai a segunda','notinha_1':'o estranho responde com tres'},
 'ultima-luz':{'caro':'primeira lampada apaga','jogo':'segunda lampada apaga','dinheiro':'corta para o cofrinho','acabou':'cai um botao','estúdio':'corta para a lousa','quebrou':'apaga a ultima lampada','conseguir':'som do giz','terminar':'termina a montanha'},
 'nome-no-ceu':{'atravessavam':'o vento derruba ele','juntos':'o estranho puxa ele de volta','teve':'corta para a desconfianca','robô':'bate no capuz, toc toc','só':'corta para o alto','créditos':'sino ao longe','nome':'o nome para ao lado do estranho','ganhou':'corta para o estudio','prêmios':'segunda taca','jogo_1':'terceira taca','ano':'quarta taca','estúdio':'as luzes voltam','levantou':'o criador levanta os bracos'},
 'mural-a-noite':{'conversa':'som de papel','pedir':'corta para ele pensando','desculpa':'comeca a escrever','trás':'ultimo risco no papel'},
 'carta':{'carta':'as maos chegam na carta','menina':'corta para o sofa','momento':'a pequena se encosta','divertido':'encostada','dois':'a tela fica mais clara','desde':'corta para a parede','poucos':'a camera sobe para as sombras','ele':'o maior segue em frente'},
 'beira-de-novo':{'mesmas':'comecam os passos do estranho','mudou':'ele percebe os passos','mundo':'comeca a se encolher','troca':'todo encolhido','troca_fim':'o toque leve vem logo depois'}}
CORTE=.35
