"""Sons proprios dos videos 3D, sintetizados aqui (nenhuma amostra de terceiros). uso: sons.py
Efeitos em public/audio/sfx/3d/ e o piano original em public/audio/music/piano-das-cinzas.mp3."""
import os,subprocess,wave,numpy as np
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
def grava(nome,x,pico=.7):
    x=x/np.abs(x).max()*pico;n=int(.008*R);x[-n:]*=np.linspace(1,0,n);os.makedirs(os.path.dirname(nome),exist_ok=True);w=wave.open(nome,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
if __name__=='__main__':
    for f in(sobe,explode,apaga,ruir,corrente,racha,porta,coroa,queda,vento,olho,coracao): grava(f'{AUD}sfx/3d/{f.__name__}.wav',f())
    p=AUD+'music/piano-das-cinzas';grava(p+'.wav',piano());subprocess.run(['ffmpeg','-y','-loglevel','error','-i',p+'.wav','-b:a','160k',p+'.mp3'],check=True);os.remove(p+'.wav')
