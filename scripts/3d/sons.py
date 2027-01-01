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
def uivo():      # o lobo gigante chama a lua: sobe, segura e desce
    d=4.4;t=T(d);f=np.interp(t,(0,.30,.75,2.2,3.0,3.7),(196,300,408,417,372,250))*(1+.008*np.sin(2*np.pi*4.6*t)*np.clip(t-.8,0,1));p=2*np.pi*np.cumsum(f)/R;e_=env(d,(0,0),(.18,.55),(.75,1),(2.3,.85),(3.7,0),(4.4,0))
    return fil(eco((np.sin(p)+.55*np.sin(2*p)+.24*np.sin(3*p)+.10*np.sin(4*p)+.10*fil(ru(d),350,2200))*e_,3.4,.62,2600),90,4800)
def ganido():    # o filhote: dois chorinhos finos
    L=[]
    for a,f0,f1,f2,d in((0,760,1020,820,.20),(.27,820,1130,700,.30)): t=T(d);p=2*np.pi*np.cumsum(np.interp(t/d,(0,.35,1),(f0,f1,f2)))/R;L.append((a,(np.sin(p)+.35*np.sin(2*p)+.12*np.sin(3*p))*np.sin(np.pi*np.clip(t/d,0,1))**.7))
    return eco(soma(.75,*L),.7,.22,5200)
def grilos():    # silencio constrangedor
    d=2.;t=T(d);x=np.zeros(len(t))
    for a in(.05,.62,1.2): x+=np.sin(2*np.pi*4300*t)*np.clip(np.sin(2*np.pi*31*(t-a)),0,1)**2*((t>a)&(t<a+.34))
    return eco(x,.6,.2,8000)
def sineta():    # sino da porta da loja
    return eco(soma(1.2,(0,sino(2350,1.,((1,1),(2.41,.4),(3.9,.2)),7)),(.13,.8*sino(2350,1.,((1,1),(2.41,.4),(3.9,.2)),7)),(.27,.5*sino(2210,.9,((1,1),(2.41,.4)),8))),.8,.2,9000)
def pilha():     # caixas empilhando cada vez mais rapido
    a=1.9*(1-(1-np.linspace(0,1,30))**1.0)**.72;return eco(soma(2.1,*[(t,(_osso(420+520*i/30)+fil(ru(.14),300,2500)*np.exp(-T(.14)*90))*(.45+.55*i/30)) for i,t in enumerate(a)]),.5,.12,5000)
# ---- o jogo da musica triste: gigantes, cavalo e o lamento
_hz=lambda m:440*2**((m-69)/12)
def arco(m,d,v=1.,at=.16):
    """corda tocada com arco, com vibrato que entra devagar"""
    t=T(d);f=_hz(m)*(1+.0050*np.sin(2*np.pi*5.1*t)*np.clip((t-.25)/.5,0,1));p=2*np.pi*np.cumsum(f)/R;n=int(min(16,9000/_hz(m)));x=sum(np.sin(k*p+k*k*.7)/k**1.25*(1+.22*np.sin(k*2.1+1)) for k in range(1,n+1));x=x+.05*fil(ru(d),1500,5000);return x*v*env(d,(0,0),(at,1),(max(at+.01,d-.34),.82),(d,0))
# melodia original: sobe uma quinta, desce de degrau em degrau e para antes de chegar em casa (re menor, 60 por minuto)
LAMENTO=((0,69,1.5),(1.5,76,.5),(2,74,1.),(3,72,.5),(3.5,71,.5),(4,72,1.5),(5.5,69,.5),(6,68,2.))
LAMENTO_FIM=((8,69,1.5),(9.5,77,.5),(10,76,1.),(11,74,.5),(11.5,72,.5),(12,71,1.),(13,68,1.),(14,69,3.))
def _lamento(notas,baixo,b=.66,maior=0,final=2.2):
    """as mesmas notas em menor (triste) ou em maior (a volta do cavalo)"""
    M_={72:73,77:78,68:69} if maior else {};L=[]
    for n,m,d in notas: L.append((n*b,arco(M_.get(m,m),d*b+.30,1.,.12)));L.append((n*b+.015,.38*arco(M_.get(m,m)-12,d*b+.30,1.,.16)))
    for n,ac,d in baixo:
        for i,m in enumerate(ac): L.append((n*b+.02*i,.26*arco(m,d*b+.5,1.,.5)))
    f=max(n+d for n,_,d in notas)*b+final;return fil(eco(soma(f,*L),2.4,.42,4200),70,6500)
_BX=((0,(45,52,60),4),(4,(41,53,57),2),(6,(40,52,56),2.4));_BF=((8,(45,52,60),2),(10,(38,50,57),2),(12,(40,52,59),2),(14,(45,52,57,60),3.2))
def lamento(): return _lamento(LAMENTO+LAMENTO_FIM,_BX+_BF,.70)
def lamento_curto(): return _lamento(LAMENTO,_BX,.70)
def lamento_alegre():   # a mesma melodia em la maior, com sininhos: o cavalo voltou
    bx=((0,(45,52,61),4),(4,(42,54,57),2),(6,(45,52,57,61),2.6));n=LAMENTO[:-2]+((5.5,73,.5),(6,76,2.4));x=_lamento(n,bx,.56,1);return soma(len(x)/R,(0,x),*[(k*.56,.10*sino(_hz({72:73}.get(m,m)+12),1.6,((1,1),(2,.35),(3.01,.15)),3.)*np.abs(x).max()) for k,m,_ in n])
def fanfarra(): # a comemoracao que o jogo nao deixa terminar: corta no meio da nota
    d=.86;m_=lambda m,d_,v=1:(lambda t:np.tanh(2.2*sum(np.sin(2*np.pi*_hz(m)*k*t)/k*(1-np.exp(-t*(26/k)))for k in range(1,9)))*v*np.minimum(1,(d_-t)/.02))(T(d_));L=[(q,m_(m,d_,.8)) for q,d_ in((0,.13),(.15,.13),(.30,.56)) for m in(60,64,67,72)];x=soma(d,*L);x[-int(.012*R):]*=np.linspace(1,0,int(.012*R));return np.concatenate([eco(x,.35,.10,6000)[:int(.90*R)],np.zeros(10)])
def _casco(f=1.,v=1.): d=.16;t=T(d);return v*(np.sin(2*np.pi*(92*f*t+2.2*(1-np.exp(-t*60))))*np.exp(-t*34)*1.3+fil(ru(d),500*f,3200)*np.exp(-t*85)*1.2+.5*np.sin(2*np.pi*620*f*t)*np.exp(-t*70))
def galope():    # tres batidas e um respiro, na pedra
    c=.43;return eco(soma(3.6,*[(i*c+a,_casco(rng.uniform(.9,1.15),v*rng.uniform(.85,1))) for i in range(8) for a,v in((0,.75),(.11,.85),(.215,1.))]),1.0,.24,3400)
def casco_manco():# quatro patas, uma chega atrasada e leve
    c=1.15;return eco(soma(4.7,*[(i*c+a,_casco(f,v)) for i in range(4) for a,f,v in((0,1.,1.),(.27,1.1,.8),(.56,.95,1.),(.93,1.25,.38))]),1.6,.40,2800)
def relincho():  # chama ao longe, e a garganta treme no fim
    d=1.35;t=T(d);f=np.interp(t,(0,.12,.35,1.0,1.35),(620,1180,1320,820,420))*(1+.055*np.sin(2*np.pi*11.5*t)*np.clip(t/.25,0,1));p=2*np.pi*np.cumsum(f)/R;x=(np.sin(p)+.6*np.sin(2*p+.4)+.45*np.sin(3*p)+.25*np.sin(4*p))*(.72+.28*np.sin(2*np.pi*23*t))+.35*fil(ru(d),900,5000);return eco(np.tanh(x)*env(d,(0,0),(.05,.8),(.4,1),(1.0,.55),(1.35,0)),1.8,.42,3600)
def bufada():    # ele sopra pelo nariz, perto
    d=.7;return eco(fil(ru(d),180,1700)*env(d,(0,0),(.04,1),(.28,.55),(.7,0))*(.55+.45*np.sign(np.sin(2*np.pi*27*T(d)))*np.exp(-T(d)*2)),.6,.14,3000)
def colosso_geme():# voz de pedra: grave, longa, cansada
    d=3.4;t=T(d);f=np.interp(t,(0,.5,1.5,3.4),(52,68,60,38))*(1+.02*np.sin(2*np.pi*3.1*t));p=2*np.pi*np.cumsum(f)/R;x=sum(np.sin(k*p+k)/k**.8 for k in range(1,14));y=sum(g*fil(x,a,b) for g,a,b in((1,60,260),(.9,300,520),(.45,700,1000)));y=np.tanh(1.5*y/np.abs(y).max()*2)+.30*fil(ru(d),80,500)*(1+.7*np.sin(2*np.pi*21*t));return eco(y*env(d,(0,0),(.35,1),(1.7,.8),(3.4,0)),2.6,.5,1500)
def passo_gigante():
    d=1.2;t=T(d);return eco(np.tanh(2.4*np.sin(2*np.pi*(34*t+30*(1-np.exp(-t*20))/20))*np.exp(-t*5))+fil(ru(d),80,900)*np.exp(-t*14)*.8+.35*estalos(d,26),1.4,.3,1600)
def tomba():     # o gigante chega no chao: baque, pedra se partindo e pedregulho rolando
    d=3.2;t=T(d);x=np.tanh(3*np.sin(2*np.pi*(30*t+70*(1-np.exp(-t*16))/16))*np.exp(-t*2.6))*1.5+fil(ru(d),50,1100)*np.exp(-t*4.5)*2.2+fil(ru(d),1200,6000)*np.exp(-t*16)*.9;L=[(.05+2.3*k**1.5+rng.uniform(0,.05),(_osso(rng.uniform(90,260))*1.1+fil(ru(.14),200,2400)*np.exp(-T(.14)*26))*(1-.8*k)*rng.uniform(.4,1)) for k in np.linspace(0,1,34)];return eco(np.tanh(soma(d,(0,x),*L)),2.0,.30,2200)
def baleia():    # canto longo e doce do gigante que voa
    d=4.6;t=T(d);x=0
    for a,v,(f0,f1,f2),o in((0,1,(185,247,220),2.4),(1.9,.8,(220,294,196),2.5)):
        q=np.clip((t-a)/o,0,1);f=np.interp(q,(0,.4,1),(f0,f1,f2))*(1+.007*np.sin(2*np.pi*4.3*t));p=2*np.pi*np.cumsum(f)/R;x=x+v*(np.sin(p)+.35*np.sin(2*p)+.16*np.sin(3*p))*np.sin(np.pi*q)**.8
    return fil(eco(x+.05*fil(ru(d),300,2500),3.2,.75,2400),90,4200)
def flecha():    # a corda solta
    d=.5;t=T(d);return eco(np.sin(2*np.pi*(196*t+14*(1-np.exp(-t*30))/30))*np.exp(-t*13)*(1+.4*np.sin(2*np.pi*392*t))+fil(ru(d),1500,8000)*env(d,(0,0),(.015,1),(.22,.12),(.5,0))*.9,1.2,.22,5000)
def golpe_luz(): # a lamina entra e a luz azul apaga
    d=1.7;t=T(d);x=fil(ru(d),900,7000)*np.exp(-t*30)*1.2+sum(np.sin(2*np.pi*f*t*(1-.10*np.clip(t/d,0,1)))*np.exp(-t*q)*a for f,q,a in((1318,3.5,.55),(1975,5,.35),(988,3,.5),(494,2.2,.5)))+np.tanh(2*np.sin(2*np.pi*(46*t+34*(1-np.exp(-t*18))/18))*np.exp(-t*4.5));return eco(x*env(d,(0,1),(1.2,.6),(1.7,0)),1.8,.36,5200)
def confete_():  # papel dourado estourando
    return eco(soma(1.2,(0,np.sin(2*np.pi*190*T(.12))*np.exp(-T(.12)*50)+fil(ru(.12),700,7000)*np.exp(-T(.12)*45)),*[(.05+.9*k**1.4,fil(ru(.06),2500,11000)*np.exp(-T(.06)*70)*rng.uniform(.1,.4)) for k in np.linspace(0,1,40)]),.5,.14,9000)
def fumaca_():   # sombra entrando: ar puxado para dentro, com um sussurro grave
    d=2.4;t=T(d);x=fil(ru(d),140,900)*env(d,(0,0),(1.5,1),(1.9,.7),(2.4,0))*(1+.4*np.sin(2*np.pi*(5*t+2*t*t)))+.7*np.sin(2*np.pi*(62*t-6*t*t))*env(d,(0,0),(1.2,.8),(2.4,0))+.25*fil(ru(d),1800,5000)*env(d,(0,0),(1.6,.8),(2.0,0));return eco(x,1.6,.35,2200)
def chave():     # entra, gira, estala
    return eco(soma(.95,(0,fil(ru(.22),1800,7000)*env(.22,(0,0),(.03,.5),(.2,.2),(.22,0))),(.20,.8*_osso(1500)),(.46,_osso(900)+.8*_osso(2300)),(.52,.7*sino(1240,.4,((1,1),(2.3,.6),(3.7,.4)),14))),.9,.26,6000)
def cadeados():  # os dezesseis abrindo em sequencia
    return eco(soma(1.1,*[q for i in range(16) for q in((.032*i,_osso(rng.uniform(1100,2100))),(.032*i,.45*sino(rng.uniform(1100,2300),.35,((1,1),(2.3,.5),(3.7,.3)),15)))]),1.4,.32,6000)
def luz_desce(): # a voz: coro sem palavra e um brilho
    d=3.4;x=sum(voz_(d,f*(1+.003*np.sin(2*np.pi*(4+.3*i)*T(d))),[(0,(400,750,2400)),(d*.5,(730,1090,2440)),(d,(570,840,2410))],.12)*v for i,(f,v) in enumerate(((110,1),(164.8,.8),(220,.7),(329.6,.4))));return fil(eco(x/np.abs(x).max()*env(d,(0,0),(1.,1),(2.2,.8),(3.4,0)),2.8,.7,3600),90,5200)
def pedra_cai(): # uma estatua desaba no salao
    return eco(soma(1.3,(0,np.tanh(2*np.sin(2*np.pi*54*T(.5))*np.exp(-T(.5)*9))*.9),*[(.02+.9*k**1.4,(_osso(rng.uniform(120,420))+fil(ru(.14),250,3000)*np.exp(-T(.14)*48))*(1-.7*k)*rng.uniform(.5,1)) for k in np.linspace(0,1,18)]),2.0,.42,2600)
# ---- o homem do pote: barro, golpes de luz, pe descalco, riscos e o tema dele
def barro(v=1.): # no dos dedos num pote de barro vazio
    d=.55;t=T(d);x=sum(a*np.sin(2*np.pi*f*t+i)*np.exp(-t*q) for i,(f,a,q) in enumerate(((214,1.,17),(486,.75,24),(803,.5,32),(1290,.32,44),(2110,.16,60))));return eco((x+fil(ru(d),900,6000)*np.exp(-t*190)*.7)*v,.5,.12,4200)
def corte_luz(d=.62,a=700,b=5200):   # lamina de luz passando perto: ar que sobe e um fio agudo
    t=T(d);k=np.clip(t/(d*.45),0,1);y=0
    for i in range(7):
        q=i/6;y=y+fil(ru(d),a*(b/a)**q*.8,a*(b/a)**q*1.25)*np.exp(-((k-q)/.22)**2)*env(d,(0,0),(.03,1),(d*.45,.9),(d,0))
    f=np.interp(t,(0,d*.4,d),(1900,3300,2500));return eco(y*1.5+.20*np.sin(2*np.pi*np.cumsum(f)/R)*env(d,(0,0),(d*.22,1),(d*.5,.35),(d,0)),.9,.22,7000)
def corte_luz2(): return corte_luz(.5,480,3600)
def petalas_():  # nuvem de petalas: papel de seda no vento
    d=1.9;t=T(d);x=fil(ru(d),1800,9000)*(.35+.65*np.abs(fil(ru(d),None,24)*16).clip(0,1))*env(d,(0,0),(.12,1),(.6,.6),(1.9,0));x+=fil(ru(d),220,900)*env(d,(0,0),(.18,.8),(.7,.3),(1.9,0));L=[(a,fil(ru(.05),2500,9000)*np.exp(-T(.05)*90)*rng.uniform(.2,.8)) for a in rng.uniform(0,1.4,70)];return eco(x+soma(d,*L),.8,.18,8000)
def pe_descalco():# a sola do pe no chao
    d=.34;t=T(d);return eco(1.3*np.sin(2*np.pi*(78*t+46*(1-np.exp(-t*40))/40))*np.exp(-t*20)+fil(ru(d),350,2300)*np.exp(-t*62)*1.5+soma(d,(.018,fil(ru(.08),600,3200)*np.exp(-T(.08)*75)*.7)),.6,.12,2600)
def _risco(v=1.,d=.15): return fil(ru(d),1700,6800)*env(d,(0,0),(.012,1),(d*.6,.7),(d,0))*(.6+.4*np.sign(np.sin(2*np.pi*rng.uniform(120,190)*T(d))))*v
def risca():     # um traco na pedra
    return eco(soma(.5,(0,_risco(1.,.26)),(.20,fil(ru(.08),200,1500)*np.exp(-T(.08)*60)*.5)),1.,.25,5000)
def risca_muitos():# os riscos se gravando sozinhos
    d=1.9;return eco(soma(d,*[(a,_risco(rng.uniform(.25,1)*(1-.45*a/d),rng.uniform(.06,.13))) for a in np.sort(rng.uniform(0,1.7,95)**1.0)]),1.,.24,5000)
def riscos_volta(): return risca_muitos()[::-1].copy()   # o tempo volta
def ricochete():  # flecha que bate no pote e sai voando
    d=.75;t=T(d);f=np.interp(t,(0,.1,.75),(3300,2500,1250));b=barro();x=np.zeros(max(len(b),len(t)));x[:len(b)]+=b;x[:len(t)]+=.55*np.sin(2*np.pi*np.cumsum(f*(1+.05*np.sin(2*np.pi*27*t)))/R)*env(d,(0,0),(.02,1),(.3,.45),(.75,0));return eco(x,1.,.28,7000)
def pizz(m,v=1.,d=.9):
    """corda beliscada: um ruido curto girando numa linha de atraso que vai perdendo brilho"""
    f=440*2**((m-69)/12);n=int(d*R);p=int(R/f);x=np.zeros(n);x[:p]=fil(rng.normal(0,1,p),None,min(9000,f*9));g=.5*np.exp(-6.2/f)
    for i in range(p+1,n,p): j=min(n,i+p);k=np.arange(i,j);x[k]+=g*2*(.5*x[k-p]+.5*x[k-p-1])
    t=T(d)[:n];return (x/np.abs(x).max()+.35*np.sin(2*np.pi*f*t)*np.exp(-t*9))*v*np.minimum(1,(d-t)/.05)
# melodia original do homem do pote (tempo em colcheias, nota, forca): passos sem pressa e uma resposta que sobe
TEMA=((0,69,1),(2,72,.8),(3,74,.7),(4,77,1),(6,76,.7),(7,74,.6),(8,69,1),(10,70,.7),(11,69,.6),(12,65,.9),(14,67,.7),(15,69,.6),(16,74,1),(18,77,.8),(19,79,.7),(20,81,1),(22,79,.7),(23,77,.6),(24,76,1),(26,73,.8),(28,74,1))
ANDA=((0,50),(4,57),(8,53),(12,58),(16,55),(20,57),(24,45),(28,50))
def tema_pote():  # versao engracada: cordas beliscadas andando na ponta dos pes
    b=.155;L=[(q*b+rng.uniform(0,.008),pizz(m,v)) for q,m,v in TEMA]+[(q*b,pizz(m,.95,1.2)) for q,m in ANDA]+[((q+2)*b,pizz(m+12,.42,.6)) for q,m in ANDA[:-1]];return eco(soma(28*b+1.4,*L),.9,.20,6000)
def tema_terno(): # a mesma melodia, no piano, devagar
    b=.29;L=[(q*b+rng.uniform(0,.02),nota(m,2.8,.50*v)) for q,m,v in TEMA]
    for q,m in ANDA: L+=[(q*b+.02,nota(m,3.2,.34)),((q+2)*b,nota(m+7,2.6,.20))]
    return eco(soma(28*b+3.2,*L),2.6,.5,3200)
# ---- o colar que nao fazia nada (misterio com graca)
def plim():      # um brilho pequeno: a assinatura do colar
    return eco(soma(1.2,(0,sino(1865,1.1,((1,1),(2.01,.35),(3.03,.22),(5.2,.10)),5.)),(.06,sino(2794,1.1,((1,.45),(2.7,.15)),6.))),1.1,.35,9000)
def sininho():   # a isca do Patches: o mesmo toque toda vez que o brilho aparece (duas notas que sobem, e o ar tremendo)
    d=1.5;b=lambda f,q,v:sino(f,1.3,((1,1),(2.,.42),(3.01,.20),(4.2,.10)),q)*v;x=soma(d,(0,b(1318.5,5.5,.7)),(.11,b(1975.5,4.2,1.)),(.22,b(2637,6.,.45)));return eco(x*(1+.22*np.sin(2*np.pi*9*T(d))),1.2,.38,9000)
def bota_pisa(): # sola pesada e couro velho rangendo
    d=.42;t=T(d);p=2*np.pi*np.cumsum(260+190*np.sin(2*np.pi*2.1*t)+25*np.sin(2*np.pi*37*t))/R;c=fil(((p/np.pi)%2-1)*(.4+.6*np.abs(np.sin(2*np.pi*24*t))),350,2400)*env(d,(0,0),(.09,0),(.15,.30),(.30,.16),(d,0));return eco(soma(d,(0,np.tanh(2.2*np.sin(2*np.pi*(62*T(.25)+38*(1-np.exp(-T(.25)*28))/28))*np.exp(-T(.25)*19))),(0,fil(ru(.08),200,2600)*np.exp(-T(.08)*60)*.6),(0,c)),.35,.12,3000)
def carrega():   # a luz cresce, cresce... e quem corta e a cena
    d=3.;t=T(d);k=t/d;f=150*2**(1.7*k**1.4);x=sum(a*np.sin(2*np.pi*np.cumsum(f*m*(1+.004*np.sin(2*np.pi*(5+i)*t)))/R) for i,(m,a) in enumerate(((1,.6),(1.5,.4),(2,.4),(3.01,.25),(4.02,.16))));x*=(.25+.75*k**1.6)*(1+.35*np.sin(2*np.pi*np.cumsum(5+13*k)/R));return np.tanh(x*.9+fil(ru(d),35,150,2)*3.2*k**2+fil(ru(d),2500,9000)*.16*k**2)*env(d,(0,0),(.12,1),(2.97,1),(3,0))
def confete_murcho():   # estouro de festa que nao teve forca: um poc e a lingua-de-sogra murchando
    d=1.15;t=T(d);f=np.interp(t,(0,.10,.32,1.15),(250,430,390,150))*(1+.035*np.sin(2*np.pi*23*t));q=np.cumsum(f)/R%1;x=fil((q*2-1)*.8+np.sign(q-.5)*.3,260,2600)*env(d,(0,0),(.07,0),(.11,1),(.34,.75),(.80,.32),(1.15,0))*(.72+.28*np.sign(np.sin(2*np.pi*31*t)));n=int(.05*R);x[:n]+=fil(rng.normal(0,1,n),300,3500)*np.exp(-np.arange(n)/(R*.008))*1.6;return eco(x,.5,.12,5000)
def assobio():   # quem tem a chave passa assobiando
    b=.17;L=[]
    for q,m,n in((0,79,1),(1,81,1),(2,83,1.6),(4,79,1),(5,76,1.4),(7,81,2.6)):
        d=b*n+.05;t=T(d);f=440*2**((m-69)/12)*(1+.012*np.sin(2*np.pi*6*t)*np.minimum(1,t*6))*(1-.05*np.exp(-t*45));L.append((q*b,(np.sin(2*np.pi*np.cumsum(f)/R)+.06*np.sin(4*np.pi*np.cumsum(f)/R)+.10*fil(ru(d),1500,5200))*env(d,(0,0),(.03,1),(d-.05,.8),(d,0))))
    return eco(soma(10.2*b,*L),1.,.25,7000)
def corvo():     # dois grasnidos
    def g(d,f0,f1): t=T(d);f=np.interp(t,(0,d*.2,d),(f0*.8,f0,f1))*(1+.05*fil(ru(d),None,60)*9);q=np.cumsum(f)/R%1;x=(q<.22)*1.-.22;return (fil(x,850,1700)*1.5+fil(x,2100,3300)*.8+fil(x*ru(d),900,4200)*.7)*env(d,(0,0),(.03,1),(d*.6,.8),(d,0))*(.7+.3*np.sign(np.sin(2*np.pi*62*t)))
    return eco(soma(.95,(0,g(.34,470,330)),(.44,g(.42,450,290))),1.,.22,6000)
def pagina(v=1.,d=.30):   # folha de papel virando
    t=T(d);x=fil(ru(d),1100,7800)*env(d,(0,0),(.05,.55),(.13,.25),(.19,1),(.21,.5),(d,0))*(.6+.4*fil(ru(d),None,45)*8);x+=fil(ru(d),240,900)*np.exp(-((t-.2)/.02)**2)*.9;return v*x
def papelada():  # um quadro inteiro de papeis vindo abaixo
    d=3.;L=[(a,pagina(rng.uniform(.3,1),rng.uniform(.2,.34))) for a in np.sort(rng.beta(2.2,2.,90)*(d-.4))];return np.tanh(soma(d,*L)*.9+fil(ru(d),45,240)*1.3*env(d,(0,0),(.9,.5),(1.4,1.),(2.2,.3),(3,0)))
def cofre():     # porta de ferro que fecha, e os ferrolhos
    d=1.9;t=T(d);x=sum(a*np.sin(2*np.pi*f*t+i)*np.exp(-t*q) for i,(f,a,q) in enumerate(((61,1.5,8),(97,1.1,7),(173,.8,6),(291,.5,7),(467,.35,8),(823,.2,11))));x+=fil(ru(d),80,1800)*np.exp(-t*30)*1.6;k=lambda v:v*fil(ru(.09),500,3800)*np.exp(-T(.09)*60)+0;return eco(np.tanh(soma(d,(0,x),(.36,k(.9)),(.50,k(1.1)),(.64,k(.8)))),1.4,.3,3200)
# melodia original do detetive: contrabaixo andando em meios-tons e uma pergunta que nunca fecha (tempo em colcheias, nota, forca)
INVESTIGA=((1,69,.8),(2,72,.7),(3,75,1),(6,74,.7),(7,72,.6),(9,68,.9),(10,71,.7),(11,74,1),(14,72,.7),(15,71,.6),(17,69,.8),(18,72,.7),(19,75,.9),(20,77,1),(22,76,.7),(23,74,.6),(25,75,.9),(27,74,.7),(29,71,.9),(30,68,1))
PISA=(45,48,51,50,44,47,50,48,45,48,51,53,52,50,44,40)
def tema_colar():# a investigacao: na ponta dos pes, com estalo de dedo
    b=.165;st=lambda:fil(ru(.06),1500,5200)*np.exp(-T(.06)*75)*.55;L=[(q*b+rng.uniform(0,.008),pizz(m,.75*v,.8)) for q,m,v in INVESTIGA]+[(2*i*b,pizz(m,1.1,.9)) for i,m in enumerate(PISA)]+[((4*i+2)*b,st()) for i in range(8)];return eco(soma(32*b+1.2,*L),.9,.20,6000)
# ---- do video do Sekiro: a tosse (sempre a mesma), o fio de luz, o tambor grande e o koto
def _cof(f0,d=.34,forca=1.,seco=.0):
    """um "cof": estouro de ar, ar raspando e um resto de voz rouca, pelos formantes de uma garganta"""
    t=T(d);ar=ru(d)*(np.exp(-t*52)*1.9+env(d,(0,0),(.03,.75),(.13,.40),(d,0))*np.exp(-t*7));gl=np.cumsum(f0*(1.25-.75*t/d)*(1+.05*fil(ru(d),None,60)*14))/R;pul=(np.maximum(0,np.sin(2*np.pi*gl))**5-.16)*env(d,(0,0),(.022,1.),(.09,.85),(.20,.30),(d,0))*(1+.8*fil(ru(d),None,90)*9);x=ar*.62+pul*1.25
    y=sum(k*fil(x,f*.80,f*1.24,1) for f,k in((560,1.5),(1180,1.15),(2550,.62),(3900,.30)))+.20*fil(ar,1800,7500)+.55*fil(x,90,320,1);return np.tanh(1.5*forca*y/np.abs(y).max()*1.4)*forca
def tosse():     # cof, cof-cof. As batidas sao as mesmas de TOS em japao.py
    return eco(soma(1.25,(0,_cof(172,.33,1.)),(.36,_cof(160,.27,.84)),(.62,_cof(146,.36,.62)),(.98,fil(ru(.22),400,2600)*env(.22,(0,0),(.08,.09),(.22,0)))),.7,.16,3000)
def tosse_abafada():   # a bolsa tossindo: a mesma tosse, dentro do pano
    global rng;rng=np.random.default_rng(11);x=tosse();return fil(x,120,620,2)*1.6+.05*x+.22*soma(len(x)/R,*[(a,fil(ru(.12),700,2400)*env(.12,(0,0),(.02,1),(.12,0))) for a in(0,.36,.62)])
def fio_puxa():  # o fio de luz sendo puxado: nota que sobe e areia de brilho
    d=1.5;t=T(d);f=420*2**(1.7*(t/d)**1.4);p=2*np.pi*np.cumsum(f)/R;x=(np.sin(p)+.5*np.sin(2.003*p)+.28*np.sin(3.01*p)+.2*np.sin(p*4.02))*(1+.35*np.sin(2*np.pi*17*t))*env(d,(0,0),(.12,.5),(1.05,1),(1.32,.55),(d,0))*.4+fil(ru(d),5200,11000)*env(d,(0,0),(.9,.30),(1.25,.42),(d,0));return eco(soma(d+.5,(0,x),*[(q,sino(2100*2**(q*.55),.5,q=9)*.13) for q in np.arange(.1,1.4,.09)]),.9,.25,7000)
def taiko():     # tambor grande, uma batida: cada morte
    d=1.5;t=T(d);p=2*np.pi*(56*t+36*(1-np.exp(-t*26))/26);return eco(np.tanh(1.7*(np.sin(p)*np.exp(-t*3.4)+.35*np.sin(p*1.62)*np.exp(-t*8)+fil(ru(d),180,1500)*np.exp(-t*42)*1.1)),1.1,.22,1500)
def corda_(m,v=1.,d=2.2,dobra=0.):
    """corda de koto (Karplus-Strong); dobra: semitons que a nota sobe quando a corda e apertada"""
    from scipy.signal import lfilter
    f=440*2**((m-69)/12);N_=int(R/f-.5);x=np.zeros(int(d*R));e=rng.uniform(-1,1,N_);k=max(1,int(N_*.13));x[:N_]=e-np.roll(e,k);a=np.zeros(N_+2);a[0]=1;g=.9972 if f<500 else .9945;a[N_]=-g*.5;a[N_+1]=-g*.5;y=lfilter([1],a,x);y=fil(y,None,5200,1)
    if dobra: q=T(d);w=np.interp(q,[0,.16,.34],[0,0,1.]);idx=np.cumsum(2**(dobra*w/12))-1;y=np.interp(np.minimum(idx,len(y)-1),np.arange(len(y)),y)
    return v*y/np.abs(y).max()*np.interp(T(d),[0,d*.7,d],[1,.6,0])
def _koto(L,fim,b): return eco(soma(fim,*[(q*b+rng.uniform(0,.012),corda_(m,v,2.6,dd)) for q,m,v,dd in L]),1.6,.24,5200)
# melodia nossa, na escala miyako-bushi de re (re, mi bemol, sol, la, si bemol)
def koto():      # suspense: perguntas curtas, com silencio entre elas
    return _koto([(0,50,.9,0),(0,62,.7,0),(1,69,.8,0),(1.5,70,.75,0),(2,69,.8,-1),(3.5,67,.6,0),(4,57,.8,0),(4,63,.75,0),(5,62,.7,0),(7,69,.55,0),(8,50,.9,0),(8,74,.8,0),(9,70,.75,0),(9.5,69,.7,0),(10,67,.7,0),(11,63,.8,1),(12,45,.8,0),(12,62,.8,0),(13.5,63,.45,0),(14,62,.5,0)],10.6,.60)
def koto_curto():   # tres notas de aviso
    return _koto([(0,50,1.,0),(0,69,.8,0),(.8,70,.8,0),(1.6,63,.9,-1)],3.6,.55)
def koto_triste():  # o pedido: devagar, descendo
    return _koto([(0,50,.7,0),(.5,57,.5,0),(1,62,.7,0),(2,70,.75,0),(3,69,.7,0),(4,55,.6,0),(4,67,.7,0),(5.5,63,.75,0),(6,62,.7,0),(8,46,.7,0),(8.5,58,.5,0),(9,65,.65,0),(10,70,.7,0),(11,69,.75,-1),(12,50,.7,0),(12,62,.7,0)],10.4,.66)
def koto_cha():     # a virada e a cura: pentatonica maior, leve e meio engracada
    return _koto([(0,55,.8,0),(0,67,.8,0),(.5,71,.7,0),(1,74,.8,0),(1.5,71,.6,0),(2,76,.85,0),(2.5,74,.7,0),(3,71,.7,0),(4,57,.7,0),(4,69,.8,0),(4.5,71,.65,0),(5,67,.8,0),(6,50,.7,0),(6,62,.7,0),(6.5,64,.65,0),(7,67,.9,0),(8,55,.7,0),(8,79,.7,0),(8.5,76,.6,0),(9,74,.8,0),(10,71,.7,0),(10.5,74,.7,0),(11,67,.95,0)],7.2,.40)
# ---- o porquinho, o computador e a moto (video da FromSoftware)
def _ron(d,f0,f1):
    """um ronco: garganta batendo devagar dentro de um nariz"""
    t=T(d);f=np.interp(t,(0,d*.35,d),(f0,f1,f0*.8));p=2*np.pi*np.cumsum(f)/R;x=np.sign(np.sin(p))*.5+np.sin(p*2)*.4+ru(d)*.55*(.5+.5*np.sin(p));y=1.*fil(x,260,520)+.9*fil(x,900,1500)+.35*fil(x,2200,3200);return y*env(d,(0,0),(d*.12,1),(d*.6,.8),(d,0))
def ronco():     # oinc, oinc
    return eco(soma(.80,(0,_ron(.20,96,150)),(.30,_ron(.30,84,138))),.4,.10,5000)
def ronquinho(): # um so, contente
    return eco(_ron(.26,92,165),.35,.10,5000)
def mastiga():   # racao crocante, tres mordidas
    L=[]
    for i,a in enumerate((0,.37,.74)): y=estalos(.20,34)*env(.20,(0,0),(.02,1),(.20,0))*1.6+fil(ru(.20),300,1500)*env(.20,(0,0),(.03,.45),(.20,0));L.append((a,y*(1,.8,.9)[i]))
    return fil(soma(1.1,*L),220,6500)
def racao_cai(): # bolinhas batendo no prato
    d=1.5;L=[]
    for a in np.sort(rng.uniform(0,1.25,90)): f=rng.uniform(1500,3600);t=T(.07);L.append((a,(np.sin(2*np.pi*f*t)*.5+np.sin(2*np.pi*f*1.63*t)*.3)*np.exp(-t*90)*rng.uniform(.25,1)+fil(ru(.07),900,6000)*np.exp(-t*130)*.5))
    return eco(soma(d,*L)*env(d,(0,.4),(.15,1),(1.1,.8),(d,0)),.35,.12,7000)
def bip():       # computador antigo
    d=.12;t=T(d);return fil(np.sign(np.sin(2*np.pi*988*t)),None,4200)*env(d,(0,0),(.004,1),(.10,.9),(d,0))
def bip_erro():  # dois graves
    d=.20;t=T(d);y=lambda f:fil(np.sign(np.sin(2*np.pi*f*t)),None,2600)*env(d,(0,0),(.004,1),(.18,.9),(d,0));return soma(.62,(0,y(330)),(.26,y(208)),(.40,y(208)))
def teclado():   # teclas altas batendo depressa
    L=[]
    for i in range(12): a=.098*i+rng.uniform(-.014,.014);y=fil(ru(.05),1200,6500)*np.exp(-T(.05)*120)+.8*fil(ru(.05),250,900)*np.exp(-T(.05)*85);L.append((max(0,a),y*rng.uniform(.6,1)));L.append((max(0,a)+.045,y*.30))
    return eco(soma(1.35,*L),.3,.08,6000)
def _motor(d,f):
    p=2*np.pi*np.cumsum(f)/R;x=sum(np.sin(k*p+k*1.7)/k**.7 for k in range(1,16))*(1+.30*np.sin(p/2)+.15*np.sin(p/4));return np.tanh(1.1*x)+.25*fil(ru(d),200,1800)*(1+.6*np.sin(p))
def moto_anda(): # do lado da moto, na estrada
    d=6.6;t=T(d);f=74+4*np.sin(2*np.pi*.21*t)+2*np.sin(2*np.pi*.9*t);return fil(_motor(d,f),55,1500)+.28*fil(ru(d),300,2400)
def moto_passa():# vem, passa (em 1,3 s) e vai embora
    d=3.0;t=T(d);x=(t-1.3)*26;v=.075;f=86*(1-v*2.2*np.tanh(x/6));a=1/np.sqrt(1+(x/5)**2);y=fil(_motor(d,f),60,1900)*a+.5*fil(ru(d),300,3600)*a**1.6;return eco(y*env(d,(0,0),(.25,1),(2.5,1),(d,0)),.8,.12,2500)
def tombo_longe():# fora do quadro: o pneu canta e a lata cai longe
    d=.62;t=T(d);f=1150-240*t/d+40*np.sin(2*np.pi*31*t);p=2*np.pi*np.cumsum(f)/R;g=(np.sin(p)+.5*np.sin(1.51*p))*env(d,(0,0),(.08,.55),(.5,.6),(d,0))+.4*fil(ru(d),700,3000)*env(d,(0,0),(.1,.6),(d,0));t2=T(.9);b=np.tanh(2*np.sin(2*np.pi*62*t2)*np.exp(-t2*9))+fil(ru(.9),120,1100)*np.exp(-t2*13);L=[(.60+a,sum(np.sin(2*np.pi*q*T(.4)+q)*np.exp(-T(.4)*18) for q in(310*k,523*k,887*k))*.22) for a,k in((.05,1),(.21,1.2),(.36,.9),(.55,1.35))];return eco(fil(soma(1.9,(0,g*.6),(.58,b*1.1),*L),None,1700),1.5,.45,1500)
def capacete_rola():# casco oco rolando no asfalto ate parar
    d=1.7;L=[];a=0.;s=.075
    while a<1.45: t=T(.16);k=rng.uniform(.93,1.07);L.append((a,(np.sin(2*np.pi*235*k*t)+.7*np.sin(2*np.pi*412*k*t)+.4*np.sin(2*np.pi*760*k*t))*np.exp(-t*34)*np.interp(a,(0,1.45),(1,.35))+fil(ru(.16),500,3500)*np.exp(-t*110)*.5));a+=s;s*=1.13
    return eco(soma(d,*L)+.16*fil(ru(d),150,900)*env(d,(0,1),(1.2,.4),(1.5,0),(d,0)),.6,.18,3500)
def tchibum():   # gota enorme batendo no chao
    d=1.0;t=T(d);x=fil(ru(d),300,5200)*env(d,(0,0),(.008,1.2),(.10,.45),(.45,.10),(d,0));g=np.sin(2*np.pi*(120*t-55*t*t))*np.exp(-t*13)*1.2;L=[(a,np.sin(2*np.pi*(rng.uniform(700,1500)*T(.09)+3800*T(.09)**2))*np.exp(-T(.09)*42)*rng.uniform(.15,.4)) for a in np.sort(rng.uniform(.12,.80,13))];return eco(soma(d,(0,np.tanh(x+g)),*L),.7,.18,4200)
def anos80():    # musica de baile dos anos 80, original: 16 batidas a 118 por minuto, com baixo em oitavas, caixa com eco cortado e sintetizador
    b=60/118;L=[];sa=lambda f,d,c:fil((f*T(d)%1)*2-1+((f*1.006*T(d)+.3)%1)*2-1,None,c)*np.minimum(1,T(d)/.004)*np.minimum(1,(d-T(d))/.02);hz=lambda m:440*2**((m-69)/12)
    for i in range(16):
        L.append((i*b,np.tanh(2.2*np.sin(2*np.pi*(48*T(.26)+5.2*(1-np.exp(-T(.26)*34))))*np.exp(-T(.26)*13))*.95))
        if i%2: L.append((i*b,(fil(ru(.20),700,6500)*1.1+np.sin(2*np.pi*190*T(.20))*.5*np.exp(-T(.20)*16))*env(.20,(0,1),(.16,.55),(.20,0))*.62))
        L+=[(i*b+b/2*k,fil(ru(.05),7000,None)*np.exp(-T(.05)*(70 if k else 110))*.20) for k in(0,1)]
        ba=(45,41,48,43)[i//4];L+=[(i*b+b/2*k,sa(hz(ba+12*k),b/2*.86,900)*.30) for k in(0,1)]
    for c,ac in enumerate(((69,72,76),(69,72,77),(67,72,76),(67,71,74))): L+=[(c*4*b+q*b,sum(sa(hz(m),w*b,2600) for m in ac)*.085) for q,w in((0,.4),(.75,.4),(1.5,.9),(3,.45))]
    for q,m,w in((0,76,.7),(1,74,.4),(1.5,72,.9),(3,74,.7),(4,77,1.4),(6,76,.7),(7,72,.7),(8,79,.7),(9,76,.4),(9.5,72,.9),(11,76,.7),(12,74,1.4),(14,71,.7),(15,74,.7)): L.append((q*b,np.sign(np.sin(2*np.pi*hz(m)*T(w*b)+.25*np.sin(2*np.pi*5.5*T(w*b))))*np.minimum(1,T(w*b)/.006)*np.exp(-T(w*b)*1.8)*.085))
    return eco(soma(16*b+.05,*L),.5,.12,4000)
def rangido():   # madeira velha do moinho, devagar
    d=1.7;t=T(d);f=np.interp(t,(0,.5,1.1,d),(210,265,190,150))+9*np.sin(2*np.pi*3.1*t);p=np.cumsum(f)/R%1;x=(p<.10)*1.+.35*(p<.03);x=fil(x-x.mean(),180,3400);x=sum(a*fil(x,c*.88,c*1.12) for c,a in((430,1.),(780,.7),(1350,.45),(2300,.2)));return eco(x*env(d,(0,0),(.12,.7),(.55,1),(.8,.35),(1.15,.85),(d,0))*(1+.35*np.sin(2*np.pi*11*t)),.8,.22,3000)
def elevador(ini=0.):  # as correntes disparam: motor de madeira, elos e vento subindo
    d=2.6;t=T(d)+ini;k=np.interp(t,(0,.7,d),(.25,1,1));f=np.interp(t,(0,.9,d),(38,92,118));p=np.cumsum(f)/R;m=np.tanh(1.6*(np.sin(2*np.pi*p)+.5*np.sin(4*np.pi*p+1)+.35*np.sin(6*np.pi*p)))*.55;v=fil(ru(d),300,2600)*np.interp(t,(0,1,d),(.15,.75,.95));L=[(0,(m+v)*k)];a=0.
    while a<d-.12: q=T(.09);g=rng.uniform(.9,1.12);L.append((a,(np.sin(2*np.pi*1720*g*q)+.6*np.sin(2*np.pi*2890*g*q)+.4*np.sin(2*np.pi*4310*g*q))*np.exp(-q*58)*.30));a+=float(np.interp(a+ini,(0,.9,d),(.16,.062,.050)))
    return eco(soma(d,*L)*env(d,(0,1 if ini else 0),(.10,1),(d-.15,1),(d,0)),.5,.16,4200)
def elevador_meio(): return elevador(1.)   # ja no meio da subida: o gancho emenda com o fim
def lava_ronca():# lago de lava: ronco grave e bolhas grossas estourando
    d=6.;x=fil(ru(d),28,140)*1.5*(1+.35*np.sin(2*np.pi*.4*T(d)))+.22*fil(ru(d),140,600);L=[(0,x)]
    for a in np.sort(rng.uniform(.1,d-.5,17)): q=T(.26);f0=rng.uniform(70,135);L.append((a,np.sin(2*np.pi*np.cumsum(f0*(1+1.5*(q/.26)**2))/R)*np.exp(-q*11)*np.minimum(1,q*70)*rng.uniform(.6,1.5)))
    return eco(soma(d,*L)*env(d,(0,0),(.25,1),(d-.4,1),(d,0)),.6,.18,1600)
def porta_ri():  # a porta ri de quem falhou: tres rangidos graves de madeira velha
    L=[]
    for i,(f,v) in enumerate(((196,1.),(185,.85),(156,.95))): t=T(.17);q=np.cumsum(f*(1+.22*np.exp(-t*26)))/R%1;L.append((.145*i,(fil((q<.30)*1.-.3,160,1500)*env(.17,(0,0),(.018,1),(.09,.55),(.17,0))+.8*np.sin(np.pi*f*t)*np.exp(-t*26)+fil(ru(.17),300,2200)*np.exp(-t*120)*.35)*v))
    return eco(soma(.62,*L),.7,.22,3600)
def grava(nome,x,pico=.7):
    x=x/np.abs(x).max()*pico;n=int(.008*R);x[-n:]*=np.linspace(1,0,n);os.makedirs(os.path.dirname(nome),exist_ok=True);w=wave.open(nome,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
if __name__=='__main__':
    novos=(uivo,ganido,rangido,elevador,elevador_meio,lava_ronca,tchibum,anos80,arromba,toc,turba,rosnado,arranha,vidro,catraca,arrasta,sino_longe,musica,musica_fim,ossos,chuva_ossos,monta,raposinha,duvida,onda,contagio,cura,sai_do_jogo,desliga,liga,corrida,feira,lata,lata_treme,carimbo,moedas,moeda_cai,batida,blocos,sopro,tique,grilos,sineta,pilha,lamento,lamento_curto,lamento_alegre,fanfarra,galope,casco_manco,relincho,bufada,colosso_geme,passo_gigante,tomba,baleia,flecha,golpe_luz,confete_,fumaca_,chave,cadeados,luz_desce,pedra_cai,barro,corte_luz,corte_luz2,petalas_,pe_descalco,risca,risca_muitos,riscos_volta,ricochete,tema_pote,tema_terno,plim,carrega,confete_murcho,assobio,corvo,pagina,papelada,cofre,tema_colar,tosse,tosse_abafada,fio_puxa,taiko,koto,koto_curto,koto_triste,koto_cha,ronco,ronquinho,mastiga,racao_cai,bip,bip_erro,teclado,moto_anda,moto_passa,tombo_longe,capacete_rola,sininho,bota_pisa,porta_ri);todos=(sobe,explode,apaga,ruir,corrente,racha,porta,coroa,queda,vento,olho,coracao)+novos
    so=sys.argv[1:]   # nomes: refaz so esses efeitos
    for f in todos:
        if not so or f.__name__ in so: rng=np.random.default_rng(7 if not so else 11);grava(f'{AUD}sfx/3d/{f.__name__}.wav',f())
    if so: sys.exit()
    p=AUD+'music/piano-das-cinzas';grava(p+'.wav',piano());subprocess.run(['ffmpeg','-y','-loglevel','error','-i',p+'.wav','-b:a','160k',p+'.mp3'],check=True);os.remove(p+'.wav')
