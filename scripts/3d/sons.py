"""Sons proprios dos videos 3D, sintetizados aqui (nenhuma amostra de terceiros). uso: sons.py [nomes]
Efeitos em public/audio/sfx/3d/ e o piano original em public/audio/music/piano-das-cinzas.mp3."""
import os,sys,subprocess,wave,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
R=44100;AUD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../public/audio/');rng=np.random.default_rng(7)
T=lambda d:np.arange(int(d*R))/R
ru=lambda d:rng.normal(0,1,int(d*R))
def fil(x,a=None,b=None,o=2):
    """passa-faixa a..b (Hz); so a = passa-alta, so b = passa-baixa"""
    if a and b: s=butter(o,[a,b],'band',fs=R,output='sos')
    elif a: s=butter(o,a,'high',fs=R,output='sos')
    else: s=butter(o,b,'low',fs=R,output='sos')
    return sosfilt(s,x)
def env(d,*p):
    """envelope por pontos (tempo, valor)"""
    return np.interp(T(d),[a for a,_ in p],[b for _,b in p])
def estalos(d,n,dens=None):
    """estalos de lenha"""
    x=np.zeros(int(d*R))
    for t in np.sort(rng.uniform(0,d,n) if dens is None else dens):
        i=int(t*R);k=int(R*rng.uniform(.002,.012));y=rng.normal(0,1,k)*np.exp(-np.arange(k)/(k*.22))*rng.uniform(.2,1);j=min(len(x),i+k);x[i:j]+=y[:j-i]
    return fil(x,900,9000)
def eco(x,d=1.6,mix=.25,b=3800):
    """sala de pedra"""
    h=ru(d)*np.exp(-T(d)*4.6/d);h=fil(h,120,b);h/=np.sqrt((h**2).sum());return np.concatenate([x,np.zeros(int(d*R))])+mix*np.concatenate([fftconvolve(x,h),[0]])[:len(x)+int(d*R)]
def sino(f,d,par=((1,1),(2.76,.55),(5.4,.35),(8.9,.18)),q=3.):
    t=T(d);return sum(a*np.sin(2*np.pi*f*k*t+i)*np.exp(-t*q*(1+.6*i)) for i,(k,a) in enumerate(par))
def soma(d,*L):
    x=np.zeros(int(d*R))
    for t,y in L: i=int(t*R);j=min(len(x),i+len(y));x[i:j]+=y[:j-i]
    return x
def sobe():      # fogo pegando
    d=1.7;x=fil(ru(d),70,900)*env(d,(0,0),(.16,1),(.5,.55),(1.7,0))*1.6;x+=fil(ru(d),900,5000)*env(d,(0,0),(.10,.55),(.45,.18),(1.7,0));m=1+.35*np.sin(2*np.pi*(13*T(d)+3*T(d)**2));return x*m+1.6*estalos(d,46)*env(d,(0,.4),(.2,1),(1.7,.1))
def explode():   # fogo explodindo
    d=2.4;t=T(d);g=np.sin(2*np.pi*(34*t+62*(1-np.exp(-t*7))/7*2.2))*np.exp(-t*2.6)*1.5;x=fil(ru(d),50,1400)*env(d,(0,0),(.012,2.2),(.3,.9),(2.4,0));x+=fil(ru(d),1400,8000)*env(d,(0,0),(.01,1.0),(.16,.25),(1.6,0));return np.tanh(1.3*(x+g))+1.3*estalos(d,60)*env(d,(0,0),(.2,1),(2.4,0))
def apaga():     # chama que some
    d=1.1;x=fil(ru(d),1500,7000)*env(d,(0,0),(.03,.7),(.25,.28),(1.1,0));x+=fil(ru(d),80,600)*env(d,(0,1.1),(.22,.25),(.6,0),(1.1,0));return x
def ruir():      # pedra se movendo, torres
    d=3.6;x=fil(ru(d),28,160,2)*2.6*(1+.5*fil(ru(d),None,9)*18);x+=fil(ru(d),160,900)*.35;L=[(a,fil(ru(.35),90,900)*np.exp(-T(.35)*16)*rng.uniform(.6,1.6)) for a in rng.uniform(.1,3.0,20)];return np.tanh((x*.8+soma(d,*L)))*env(d,(0,0),(.35,1),(2.4,.8),(3.6,0))
def corrente():
    L=[(a,fil(sino(rng.uniform(1500,3400),.28,((1,1),(1.53,.8),(2.41,.6),(3.7,.4)),22),900)*rng.uniform(.25,1)) for a in np.sort(np.concatenate([rng.uniform(0,.75,26),rng.uniform(.75,1.2,7)]))];return eco(soma(1.5,*L,(.74,fil(ru(.2),60,500)*np.exp(-T(.2)*24)*2)),1.1,.35)
def racha():
    L=[]
    for a in np.concatenate([[0],np.sort(rng.uniform(.05,1.0,16))**1.0]): L.append((a,fil(ru(.09),500,6500)*np.exp(-T(.09)*rng.uniform(50,120))*rng.uniform(.4,1.4)+.5*fil(ru(.09),120,500)*np.exp(-T(.09)*40)))
    return eco(soma(1.2,*L),.8,.25)
def porta():
    d=2.6;t=T(d);f=46+9*np.sin(2*np.pi*.7*t)+4*np.sin(2*np.pi*2.3*t);p=np.cumsum(f)/R;s=((p*1%1)*2-1);x=fil(s,90,700)*(.5+.5*np.abs(fil(ru(d),None,14)*22).clip(0,1))*env(d,(0,0),(.12,1),(1.8,.7),(2.6,0));y=fil(ru(d),30,180)*2.2*env(d,(0,0),(.08,1),(1.9,.6),(2.6,0));return eco(x*1.1+y+soma(d,(0,fil(ru(.4),50,400)*np.exp(-T(.4)*12)*2.4)),1.8,.45)
def coroa():
    return eco(sum(soma(2.2,(i*.045,sino(f,2.1,((1,1),(2.0,.4),(3.01,.25),(5.2,.1)),2.4)*a)) for i,(f,a) in enumerate(((587.3,.7),(880,.8),(1174.7,.6),(1760,.35)))),2.2,.5)
def queda():     # coroa batendo no chao
    L=[(a,(sino(910*k,.5,((1,1),(1.61,.8),(2.71,.6),(4.13,.4)),11)+fil(ru(.5),200,2500)*np.exp(-T(.5)*60)*1.4)*v) for a,v,k in((0,1,1),(.30,.55,1.04),(.49,.35,.98),(.62,.22,1.03),(.70,.16,1.01),(.76,.11,1.05),(.81,.08,1.0))];return eco(soma(1.4,*L),1.8,.4)
def vento():
    d=9;x=fil(ru(d),120,520)*(.55+.45*np.sin(2*np.pi*.21*T(d)+1))+.5*fil(ru(d),500,1300)*(.5+.5*np.sin(2*np.pi*.33*T(d)));return x*env(d,(0,0),(.9,1),(7.6,1),(9,0))
def olho():      # algo enorme acorda
    d=3.2;t=T(d);x=sum(a*np.sin(2*np.pi*f*t+1.4*np.sin(2*np.pi*r*t)) for f,a,r in((36.7,1,.9),(55.,.7,1.3),(58.3,.5,.7),(110.,.25,2.1)));x+=fil(ru(d),60,300)*.8*(1+.6*np.sin(2*np.pi*17*t));return eco(np.tanh(x)*env(d,(0,0),(.55,1),(1.6,.6),(3.2,0)),1.6,.4,900)
def coracao():
    b=lambda v:np.sin(2*np.pi*(44*T(.3)+30*(1-np.exp(-T(.3)*30))/30))*np.exp(-T(.3)*15)*v;return fil(soma(.9,(0,b(1)),(.27,b(.7))),None,400)
def nota(m,d,v):
    """corda de piano: parciais levemente inarmonicas, decaimento maior nos graves"""
    f=440*2**((m-69)/12);t=T(d);x=np.zeros(len(t));q=1.0*(f/220)**.45
    for k in range(1,13):
        g=f*k*np.sqrt(1+.00038*k*k)
        if g>9000: break
        a=np.exp(-.42*(k-1)*(1.35-.5*v))/k**.35
        for df in(-.35,.3): x+=.5*a*np.sin(2*np.pi*(g+df*k**.5)*t+k*1.3)*(.75*np.exp(-t*q*(1+.35*k))+.25*np.exp(-t*q*.32*(1+.3*k)))
    x+=fil(rng.normal(0,1,len(t)),150,1200)*np.exp(-t*70)*.10;return x*v*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.08)
def piano():
    """valsa lenta original em re menor, quatro compassos e uma nota que nao resolve"""
    b=.64;L=[]
    for c,(ba,mel) in enumerate((((38,57,65),((0,77,.62),(1.5,76,.42),(2,74,.5))),((43,58,62),((0,70,.55),(2,72,.42))),((45,55,61),((0,69,.55),(1,64,.36),(2,67,.42))),((34,53,62),((0,65,.52),(2,64,.38))),((38,57,64),((.0,62,.42),)))):
        o=c*3*b+.02*c
        for i,m in enumerate(ba): L.append((o+i*b+.012*i,nota(m,3.4,(.42,.24,.22)[i])))
        for q,m,v in mel: L.append((o+q*b+rng.uniform(0,.018),nota(m,3.0,v)))
    x=eco(soma(5*3*b+2.4,*L),2.6,.5,3000);return x
# ---- noite de caca: porta, multidao, fera e a caixinha
def arromba():   # porta escancarada com violencia
    L=[(0,np.sin(2*np.pi*(38*T(.7)+50*(1-np.exp(-T(.7)*22))/22))*np.exp(-T(.7)*8)*2.2),(0,fil(ru(.5),180,2600)*np.exp(-T(.5)*20)*2.2),(.015,fil(ru(.30),1500,6500)*np.exp(-T(.30)*38)*.9),(.33,fil(ru(.4),90,1100)*np.exp(-T(.4)*20)*1.5),(.52,fil(ru(.3),90,900)*np.exp(-T(.3)*26)*.7)]
    return eco(np.tanh(soma(1.1,*L)),1.6,.32)
def toc():       # um no de dedo na madeira
    d=.35;t=T(d);return eco(np.sin(2*np.pi*182*t)*np.exp(-t*34)+.6*np.sin(2*np.pi*331*t)*np.exp(-t*52)+fil(ru(d),300,2600)*np.exp(-t*120)*.9,.5,.18)
def voz_(d,f0,vog,asp=.25):
    """garganta: dente de serra tremido passando por formantes. vog: [(t,(f1,f2,f3))]"""
    t=T(d);f=f0*(1+.05*np.sin(2*np.pi*rng.uniform(4,7)*t+rng.uniform(0,6))+.03*fil(ru(d),None,12)*8);p=np.cumsum(f)/R;g=(p%1)*2-1+asp*ru(d);x=np.zeros(len(t))
    for i in range(len(vog)):
        a,F=vog[i];b=vog[i+1][0] if i+1<len(vog) else d;w=np.interp(t,[a-.05,a+.03,b-.03,b+.05],[0,1,1,0]);y=sum(fil(g,q*.90,q*1.11)*v for q,v in zip(F,(1,.7,.35)));x+=y*w
    return x
def turba():     # gente gritando ao longe, sem palavra que se entenda
    d=5.;V=((730,1090,2440),(530,1840,2480),(570,840,2410),(300,870,2240));L=[]
    for i in range(34):
        k=rng.uniform(.35,.9);f=rng.choice((105,125,150,190,235));n=int(rng.integers(1,4));vg=[(k*j/n,V[int(rng.integers(4))]) for j in range(n)];y=voz_(k,f*np.interp(T(k),(0,.12,k),(1.,1.35,.8)),vg,.35)*env(k,(0,0),(.06,1),(k*.6,.8),(k,0));L.append((rng.uniform(0,d-1),y/np.abs(y).max()*rng.uniform(.25,1)))
    x=soma(d,*L)+.35*fil(ru(d),200,900);return fil(eco(x*env(d,(0,0),(.35,1),(4.1,.9),(5.,0)),1.4,.5),120,2600)
def rosnado():   # fera: garganta grave e umida
    d=2.4;t=T(d);r=.55+.45*np.sign(np.sin(2*np.pi*(23*t+3*np.sin(2*np.pi*1.1*t))))*np.abs(np.sin(2*np.pi*(23*t+3*np.sin(2*np.pi*1.1*t))))**.4;x=voz_(d,62*np.interp(t,(0,.7,2.4),(.85,1.25,.7)),[(0,(330,700,1500)),(.6,(520,1050,2100)),(1.6,(300,650,1400))],.55)
    return eco(np.tanh(3*x/np.abs(x).max()*r)*env(d,(0,0),(.25,.7),(.75,1),(1.6,.6),(2.4,0)),1.2,.3,2200)
def arranha():   # garras
    d=.55;x=sum(fil(ru(d),a,a*1.5)*np.where(T(d)>o,np.exp(-(T(d)-o)*13),0)*(1+.8*np.sin(2*np.pi*(90+40*i)*T(d))) for i,(a,o) in enumerate(((900,0),(1500,.03),(2300,.06),(3400,.09))));return eco(x,.7,.2,6000)
def vidro():     # frasco
    return eco(sum(a*np.sin(2*np.pi*f*T(.9))*np.exp(-T(.9)*q) for f,a,q in((2093,1,9),(3140,.6,13),(4970,.5,18),(7420,.25,26))),.8,.2,8000)
def catraca():   # manivela girando
    L=[(a+rng.uniform(0,.012),fil(ru(.03),1800,7000)*np.exp(-T(.03)*220)*rng.uniform(.5,1)) for a in np.arange(0,1.5,.085)];return soma(1.6,*L)
def arrasta():   # machado raspando na pedra
    d=1.5;return eco(fil(ru(d),1400,5200)*(.5+.5*np.abs(fil(ru(d),None,18)*20).clip(0,1))*env(d,(0,0),(.1,.8),(.8,1),(1.5,0))+.35*sino(1240,d,((1,1),(1.47,.6),(2.09,.5)),2.),1.2,.3,5000)
def sino_longe():# sino da cidade
    return fil(eco(sino(98,5.5,((1,.8),(2.0,.9),(2.4,.55),(3.01,.4),(4.2,.25),(5.4,.15)),.62),2.6,.6,1500),None,1500)
def palheta(m,d=2.6,v=1.):
    """dente de aco da caixinha de musica"""
    f=440*2**((m-69)/12);t=T(d);x=sum(a*np.sin(2*np.pi*f*k*t+.4*k)*np.exp(-t*q) for k,a,q in((1,1,1.9),(2.0,.16,3.4),(3.01,.10,6.),(6.27,.20,11.),(11.2,.05,20.)));return (x+fil(ru(d),3000,9000)*np.exp(-t*260)*.35)*v*np.minimum(1,t/.001)
# melodia original: valsa em la menor que sobe procurando e sempre volta para a mesma nota
MELODIA=((0,76,1),(1,81,.8),(2,83,.8),(3,84,1),(5,83,.7),(6,81,.9),(7,79,.7),(8,76,.8),(9,77,1),(11,76,.6),(12,74,.9),(13,77,.7),(14,81,.8),(15,80,1),(17,76,.6),(18,81,1),(19,84,.8),(20,88,.9),(21,86,1),(23,84,.6),(24,83,.9),(25,81,.8),(26,80,.8),(27,81,1))
BAIXO=((0,57,64),(3,53,60),(6,50,57),(9,52,59),(12,50,57),(15,52,56),(18,57,60),(21,50,57),(24,52,56),(27,45,57))
def _toca(b,ate=99,freia=0.):
    """b: segundos por tempo; ate: ultimo tempo tocado; freia: a corda acabando"""
    q=lambda n:b*(n+freia*n*n/max(1,ate));L=[(q(n)+rng.uniform(0,.012),palheta(m,2.6,v)) for n,m,v in MELODIA if n<=ate]
    for n,a,c in BAIXO:
        if n<=ate: L+=[(q(n),palheta(a,3.,.55)),(q(n+1),palheta(c,2.4,.32)),(q(n+2),palheta(c,2.4,.28))]
    return eco(soma(max(o for o,_ in L)+3.2,*L),1.5,.22,7000)
def musica(): return _toca(.27)          # a melodia inteira (28 tempos)
def musica_fim(): return _toca(.27,13,.9)  # a corda acaba no meio da frase
def _osso(f=None):
    """um ossinho batendo no outro: madeira oca, seca"""
    f=f or rng.uniform(620,1750);d=.14;t=T(d);return (np.sin(2*np.pi*f*t)+.55*np.sin(2*np.pi*f*2.71*t+1)+.25*np.sin(2*np.pi*f*4.9*t))*np.exp(-t*rng.uniform(42,70))+.5*fil(ru(d),1500,7000)*np.exp(-t*260)
def ossos():     # uma pessoa vira um montinho de ossos de brinquedo
    return eco(soma(1.0,*[(.02+.55*k**1.6+rng.uniform(0,.02),_osso()*(1-.75*k)*rng.uniform(.5,1)) for k in np.linspace(0,1,17)]),.7,.16,5000)
def chuva_ossos():# a cidade inteira caindo, de perto para longe
    d=3.2;a=np.sort(rng.uniform(0,1,210)**1.25)*2.7;return fil(eco(soma(d,*[(x,_osso()*rng.uniform(.25,1)*(1-.28*x)) for x in a]),1.5,.35,4200),200,7000)
def monta():     # os ossos se juntam de novo (o contrario de cair)
    x=soma(.75,*[(.62*k**.6,_osso(500+1100*k)*(.35+.65*k)) for k in np.linspace(0,1,13)]);return soma(1.4,(0,x),(.60,.5*sino(1046,.7,((1,1),(2.0,.5),(3.0,.3)),7)))
def _ganido(d,a,b,c,v=1):
    t=T(d);f=np.interp(t,(0,d*.35,d),(a,b,c));p=2*np.pi*np.cumsum(f)/R;return v*(np.sin(p)+.5*np.sin(2*p)+.28*np.sin(3*p)+.12*fil(ru(d),1800,6000))*env(d,(0,0),(.018,1),(d*.55,.7),(d,0))
def raposinha(): # latidinho alegre
    return eco(soma(.62,(0,_ganido(.11,620,1180,760)),(.17,_ganido(.17,700,1420,820))),.5,.14,6000)
def duvida():    # "hm?" de bicho: um gemidinho que sobe no fim
    return eco(_ganido(.46,560,520,980,.8),.6,.18,5000)
def onda():      # a praga se espalhando pelo chao
    d=2.2;t=T(d);g=np.sin(2*np.pi*(40*t+58*(1-np.exp(-t*6))/6*2))*np.exp(-t*2.1)*1.5;x=fil(ru(d),60,700)*env(d,(0,0),(.02,1.9),(.5,.9),(2.2,0))+.5*fil(ru(d),700,3200)*env(d,(0,0),(.05,.8),(.7,.35),(2.2,0))*(1+.5*np.sin(2*np.pi*(17*t-3*t*t)));return np.tanh(1.2*(g+x))
def contagio():  # o vermelho passando de um para outro: chiado curto e grave
    d=.75;t=T(d);return eco(np.tanh(2*np.sin(2*np.pi*(150*t-70*t*t)))*np.exp(-t*7)*.8+fil(ru(d),900,4200)*env(d,(0,0),(.03,.8),(.2,.3),(.75,0)),.8,.22,3000)
def cura():      # luz dourada: sinos subindo
    N=(523.25,659.25,784,1046.5,1318.5,1568);return eco(soma(2.2,*[(.085*i,sino(f,1.7,((1,1),(2.0,.35),(3.01,.18)),3.2)*(.5+.1*i)) for i,f in enumerate(N)]),1.8,.4,7000)
def sai_do_jogo():# a pessoa vira pontinhos de luz
    r=np.random.default_rng(5);return eco(soma(1.5,*[(1.1*k+r.uniform(0,.03),sino(900+1900*k+r.uniform(-120,120),.35,((1,1),(2.4,.3)),14)*(1-.7*k)*.6) for k in np.linspace(0,1,24)],(0,fil(ru(1.2),1200,6000)*env(1.2,(0,0),(.25,.35),(1.2,0)))),1.2,.35,8000)
def desliga():   # a tela apaga: estalo, agudo que cai, silencio
    d=1.0;t=T(d);f=np.interp(t,(0,.42,1),(2600,180,60));return np.sin(2*np.pi*np.cumsum(f)/R)*env(d,(0,.7),(.35,.35),(.5,0),(1,0))+np.sin(2*np.pi*70*t)*np.exp(-t*11)*1.6+fil(ru(d),900,6000)*np.exp(-t*90)*1.6
def liga():      # a tela acende: estalo e um acorde que abre
    d=1.5;t=T(d);x=np.sin(2*np.pi*88*t)*np.exp(-t*12)*1.2+fil(ru(d),900,6000)*np.exp(-t*110);return eco(x+soma(d,*[(.10+.03*i,.5*sino(f,1.3,((1,1),(2,.4)),2.6)) for i,f in enumerate((392,523.25,659.25,784))]),1.0,.25,7000)
def corrida():   # gente correndo na pedra
    d=4.;L=[]
    for i in range(9):
        a=rng.uniform(0,.3);p_=rng.uniform(.27,.34);v=rng.uniform(.4,1);f=rng.uniform(70,120)
        while a<d-.2: L.append((a,(np.sin(2*np.pi*f*T(.12))*np.exp(-T(.12)*45)+.55*fil(ru(.12),500,3000)*np.exp(-T(.12)*80))*v*rng.uniform(.7,1)));a+=p_*rng.uniform(.94,1.06)
    return fil(eco(soma(d,*L)*env(d,(0,.6),(.3,1),(3.2,.8),(4.,0)),.7,.2,3000),60,5000)
def feira():     # povo contente na praca, sem palavra que se entenda
    d=6.;V=((730,1090,2440),(530,1840,2480),(570,840,2410),(400,1900,2550));L=[]
    for i in range(46):
        k=rng.uniform(.25,.7);f=rng.choice((110,130,165,210,250));n=int(rng.integers(2,5));vg=[(k*j/n,V[int(rng.integers(4))]) for j in range(n)];y=voz_(k,f*np.interp(T(k),(0,k*.5,k),(1.,1.12,.92)),vg,.2)*env(k,(0,0),(.05,1),(k*.7,.8),(k,0));L.append((rng.uniform(0,d-.9),y/np.abs(y).max()*rng.uniform(.2,.8)))
    L+=[(x,.35*_osso(rng.uniform(1800,2600))) for x in rng.uniform(0,d-.5,14)];return fil(eco(soma(d,*L)*env(d,(0,0),(.4,1),(5.,.9),(6.,0)),1.1,.4),160,3600)
# ---- o jogo que chamaram de lixo: escritorio, lixeira, moedas e portas
_lata=lambda f,d,q:sino(f,d,((1,1),(1.47,.9),(2.09,.8),(2.56,.6),(3.39,.5),(4.61,.35),(6.3,.2)),q)
def lata():      # algo pesado bate no metal de uma lixeira
    d=1.5;x=_lata(172,d,5.5)*.9+_lata(233,d,8)*.5+np.sin(2*np.pi*62*T(d))*np.exp(-T(d)*13)*1.6+fil(ru(d),700,6000)*np.exp(-T(d)*55)*1.6;return eco(np.tanh(1.2*x),1.0,.22,4200)
def lata_treme():# a lixeira balancando
    a=np.cumsum(rng.uniform(.045,.075,18));return eco(soma(1.6,*[(t,(_lata(rng.uniform(190,260),.35,17)+fil(ru(.35),900,5000)*np.exp(-T(.35)*70)*.7)*v) for t,v in zip(a,np.interp(np.arange(18),(0,6,17),(.35,1,.25))*rng.uniform(.6,1,18))]),.7,.18,4500)
def carimbo():   # borracha e madeira na mesa, com a sala inteira atras
    d=.4;t=T(d);x=np.sin(2*np.pi*(88*t+26*(1-np.exp(-t*40))/40))*np.exp(-t*26)*1.4+fil(ru(d),250,2200)*np.exp(-t*75)*1.1;return eco(soma(.5,(0,x),*[(rng.uniform(.0,.035),x*rng.uniform(.12,.3)) for _ in range(7)]),.9,.3,2600)
def _moeda(): f=rng.uniform(2600,4300);d=.32;return (sino(f,d,((1,1),(1.52,.6),(2.33,.4)),16)+fil(ru(d),3000,10000)*np.exp(-T(d)*180)*.5)
def moedas():    # pilhas de moedas indo embora
    return eco(soma(1.8,*[(t,_moeda()*rng.uniform(.3,1)) for t in np.sort(rng.uniform(0,1.35,46))]),.6,.14,9000)
def moeda_cai(): return eco(soma(.8,*[(.08*i,_moeda()*rng.uniform(.6,1)) for i in range(6)]),.5,.14,9000)
def batida():    # porta fechada na cara
    d=.8;t=T(d);x=np.sin(2*np.pi*(56*t+44*(1-np.exp(-t*26))/26))*np.exp(-t*11)*2.+fil(ru(d),140,1900)*np.exp(-t*30)*2.+soma(d,(.045,fil(ru(.2),1500,6000)*np.exp(-T(.2)*60)*.6),(.07,.4*_osso(1900)));return eco(np.tanh(x),1.0,.26,3000)
def blocos():    # castelinho de madeira desmontando na mesa
    return eco(soma(1.1,*[(.03+.62*k**1.3+rng.uniform(0,.03),(_osso(rng.uniform(260,720))+np.sin(2*np.pi*130*T(.14))*np.exp(-T(.14)*40)*.7)*(1-.6*k)*rng.uniform(.5,1)) for k in np.linspace(0,1,22)]),.6,.16,4200)
def sopro():     # ele sopra a poeira
    d=1.1;return fil(ru(d),500,3400)*env(d,(0,0),(.10,1),(.42,.75),(.62,.12),(1.1,0))*(1+.25*fil(ru(d),None,20)*14)+.35*fil(ru(d),3000,9000)*env(d,(0,0),(.08,1),(.5,.4),(1.1,0))
def tique():     # relogio de parede
    L=[(i*.25,(np.sin(2*np.pi*(1500 if i%2 else 1900)*T(.05))*np.exp(-T(.05)*120)+fil(ru(.05),1800,7000)*np.exp(-T(.05)*260))*(1 if i%2 else .75)) for i in range(17)];return eco(soma(4.4,*L),.5,.14,6000)
def grilos():    # silencio constrangedor
    d=2.;t=T(d);x=np.zeros(len(t))
    for a in(.05,.62,1.2): x+=np.sin(2*np.pi*4300*t)*np.clip(np.sin(2*np.pi*31*(t-a)),0,1)**2*((t>a)&(t<a+.34))
    return eco(x,.6,.2,8000)
def sineta():    # sino da porta da loja
    return eco(soma(1.2,(0,sino(2350,1.,((1,1),(2.41,.4),(3.9,.2)),7)),(.13,.8*sino(2350,1.,((1,1),(2.41,.4),(3.9,.2)),7)),(.27,.5*sino(2210,.9,((1,1),(2.41,.4)),8))),.8,.2,9000)
def pilha():     # caixas empilhando cada vez mais rapido
    a=1.9*(1-(1-np.linspace(0,1,30))**1.0)**.72;return eco(soma(2.1,*[(t,(_osso(420+520*i/30)+fil(ru(.14),300,2500)*np.exp(-T(.14)*90))*(.45+.55*i/30)) for i,t in enumerate(a)]),.5,.12,5000)
def grava(nome,x,pico=.7):
    x=x/np.abs(x).max()*pico;n=int(.008*R);x[-n:]*=np.linspace(1,0,n);os.makedirs(os.path.dirname(nome),exist_ok=True);w=wave.open(nome,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
if __name__=='__main__':
    novos=(arromba,toc,turba,rosnado,arranha,vidro,catraca,arrasta,sino_longe,musica,musica_fim,ossos,chuva_ossos,monta,raposinha,duvida,onda,contagio,cura,sai_do_jogo,desliga,liga,corrida,feira,lata,lata_treme,carimbo,moedas,moeda_cai,batida,blocos,sopro,tique,grilos,sineta,pilha);todos=(sobe,explode,apaga,ruir,corrente,racha,porta,coroa,queda,vento,olho,coracao)+novos
    so=sys.argv[1:]   # nomes: refaz so esses efeitos
    for f in todos:
        if not so or f.__name__ in so: rng=np.random.default_rng(7 if not so else 11);grava(f'{AUD}sfx/3d/{f.__name__}.wav',f())
    if so: sys.exit()
    p=AUD+'music/piano-das-cinzas';grava(p+'.wav',piano());subprocess.run(['ffmpeg','-y','-loglevel','error','-i',p+'.wav','-b:a','160k',p+'.mp3'],check=True);os.remove(p+'.wav')
