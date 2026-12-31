"""Demon's Souls: a porta que nao existia (productions/demons-souls-porta)"""
import pecas
from truques import *
from duelo import no_ar,no_chao,chapeu,no_chapeu
import cv2
from gigantes import poeirao,brilhinho,espada_na_mao,cabo,fumaca,quadro_tv,desmonta
from bichos import elipsoide,passaro
from objetos import moeda
from pistas import chave_ouro,raios
from povo import luzt,corre,vive,faz,aventureiro,rumo,cavaleiro_c,_tubo as osso
from lugares import chao,caixote,barril
from objetos import bate
J_=lambda *a:join(*[q for q in a if q is not None])
def dk(pose,face=None,move=(0,0,0),yaw=0,t=0,**k):
    """o Donecker. Devolve malha e juntas"""
    q=posed(pose,face,move,yaw,t=t,**k);return q[:3],q[3]
def no_tronco(pose,P,o=(0,0,0),yaw=0):
    """ponto do mundo -> ponto que hand=('R',...) espera"""
    R,b=mats(pose,(0,0,0),yaw)['spine'];return tuple(R.T@(V(*P)-V(*o)-b))
# ---- A PORTA: madeira escura, ferragem pesada, fechadura grande no meio e a linha de luz por baixo. Sempre a mesma
OURO_L='#ffc45a'
MEIA,OMB,FLECHA=3.9,8.6,5.2   # meia largura, altura do ombro do arco e quanto o arco sobe
FURO=V(0,6.35,-.05)   # o buraco da fechadura
PUX=2.35   # x do puxador
def arq(x): return OMB+FLECHA*max(0.,1-(abs(x)/MEIA)**1.8)**.62
def meia_em(y): return MEIA if y<=OMB else next(x for x in np.linspace(MEIA,0,80) if arq(x)>=y)
PEDRA_C='#6f6975'
G.update(murada=dict(sun=(-.60,.46,.50),sunc=(1.02,.62,.40,.8),amb=((.085,.068,.09),(.165,.15,.22)),fog=((.36,.19,.14),.0072,(.12,.095,.17),.95),expo=1.18,bloom=.5),
 viela=dict(sun=(-.35,.85,.40),sunc=(.36,.37,.54,.6),amb=((.055,.048,.07),(.115,.115,.175)),fog=((.075,.055,.08),.011,(.030,.028,.052),.9),expo=1.34,bloom=.6))
@unico
def muralha(furo=1,x0=-36,x1=36,alto=36,cor=PEDRA_C,seed=11):
    """muro do castelo no plano z=0, virado para +z, com o vao da porta em arco no meio"""
    m=M();c=srgb(cor);L_,A_=MEIA+.9,OMB+FLECHA+.95;blocos(m,x0,x1,0,alto,0,cor,seed,(-L_,L_,-.5,A_) if furo else None,(1.6,2.3),(2.6,4.6))
    for a,b,y0,y1 in((x0,-L_,0,alto),(L_,x1,0,alto),(-L_,L_,A_,alto)) if furo else ((x0,x1,0,alto),): m.quad(V(a,y0,-.16),V(b,y0,-.16),V(b,y1,-.16),V(a,y1,-.16),c*.34,'x')
    if furo:
        xs=np.linspace(-L_,L_,15)
        for a,b in zip(xs,xs[1:]): f=lambda x:arq(min(MEIA,max(-MEIA,x)))+.4 if abs(x)<MEIA else OMB*.98;m.quad(V(a,f(a),-.02),V(b,f(b),-.02),V(b,A_,-.02),V(a,A_,-.02),c*.80,'x',v=.03)
        for s in(-1,1):
            for i in range(5): h=OMB/5;box(m,(s*(MEIA+.46),h*(i+.5),-.15),(.95+.18*(i%2),h-.07,1.75),'x',c*don.rng.uniform(1.12,1.34))
        P_=[V(x,arq(x),0) for x in MEIA*np.sin(np.linspace(-math.pi/2,math.pi/2,14))]
        for i,(a,b) in enumerate(zip(P_,P_[1:])): d=b-a;n=V(-d[1],d[0],0)/np.linalg.norm(d);box(m,(a+b)/2+n*.46+V(0,0,-.15),(np.linalg.norm(d)+.10,1.0+.12*(i%2),1.75+.25*(i==6)),'x',c*don.rng.uniform(1.12,1.36)*(1.12 if i==6 else 1),align(V(1,0,0),d))
    return static(m)
@unico
def contraforte(h=30,cor=PEDRA_C):
    """pilar quadrado encostado no muro; origem no pe"""
    m=M();c=srgb(cor);y=0
    while y<h: k=don.rng.uniform(1.7,2.4);box(m,(0,y+k/2,.75),(2.9,k-.07,1.9),'x',c*don.rng.uniform(.95,1.25));y+=k
    box(m,(0,.5,.95),(3.5,1.0,2.5),'x',c*1.1);return static(m)
@unico
def calcada(x=36,z0=-1,z1=40,cor='#574f58',seed=4): m=M();chao(m,-x,x,z0,z1,cor,2.6,seed,.10);return static(m)
@unico
def _folha_p():
    """a folha da porta, com a frente em z=0 e o meio em x=0"""
    m=M();r=don.rng;c=srgb('#523122');fe=srgb('#514d5a');n=7;w=2*MEIA-.08
    for i in range(n):
        a,b=-w/2+w*i/n+.035,-w/2+w*(i+1)/n-.035;k=c*r.uniform(.74,1.12);d=r.uniform(-.05,.05);ys=[.38,r.uniform(3,5),r.uniform(7.2,8.4),0]
        for j in range(3):
            y0,y1=ys[j],ys[j+1]-.0;ya,yb=(arq(a)-.05,arq(b)-.05) if j==2 else (y1,y1);kk=k*r.uniform(.90,1.10)
            m.quad(V(a,y0,d),V(b,y0,d),V(b,yb,d),V(a,ya,d),kk,'x',v=.05);m.quad(V(b,y0,-.45),V(a,y0,-.45),V(a,ya,-.45),V(b,yb,-.45),kk*.8,'x')
    m.quad(V(w/2,.38,-.45),V(w/2,.38,0),V(w/2,arq(w/2),0),V(w/2,arq(w/2),-.45),c*.7,'x')   # a quina que aparece quando ela abre
    for y in(1.7,9.7,12.1):   # ferragens
        h=meia_em(y+.35)-.10;box(m,(0,y,.06),(2*h,.72,.22),'x',fe);[lathe(m,[(0,.17),(.14,.08)],'x',fe*1.7,(x,y,.16),rot('x',90),seg=6) for x in np.linspace(-h+.4,h-.4,max(3,int(h*2)))]
    for s in(-1,1):   # bracos de ferro ate a fechadura, com ponta de lanca
        box(m,(s*2.55,6.2,.06),(2.6,.62,.22),'x',fe);[lathe(m,[(0,.17),(.14,.08)],'x',fe*1.7,(s*x,6.2,.16),rot('x',90),seg=6) for x in(1.75,3.4)]
        spike(m,(s*2.9,1.7,.1),(s*2.9,4.3,.1),.42,'x',fe*1.05,4,.3);spike(m,(s*2.0,9.7,.1),(s*2.0,7.5,.1),.38,'x',fe*1.05,4,.3)
    P_=[V(x,arq(x)-.28,.05) for x in (MEIA-.28)*np.sin(np.linspace(-math.pi/2,math.pi/2,13))]
    for a,b in zip(P_,P_[1:]): d=b-a;box(m,(a+b)/2,(np.linalg.norm(d)+.06,.42,.20),'x',fe*.92,align(V(1,0,0),d))
    for s in(-1,1): box(m,(s*(MEIA-.26),4.6,.05),(.40,8.3,.20),'x',fe*.92)
    ou=srgb('#9a7440');box(m,(0,6.2,.14),(2.86,4.0,.24),'x',ou,tap=(.86,1));box(m,(0,6.2,.22),(2.46,3.6,.24),'x',fe*.72,tap=(.86,1));[lathe(m,[(0,.20),(.16,.09)],'x',ou*1.5,(sx*1.0,6.2+sy*1.5,.34),rot('x',90),seg=6) for sx in(-1,1) for sy in(-1,1)]
    lathe(m,[(0,.70),(.10,.62)],'x',ou*1.15,(0,FURO[1]+.38,.33),rot('x',90),seg=16,cap=(0,0))
    for y in(4.35,8.05): box(m,(PUX,y,.40),(.62,.52,.70),'x',fe*1.25)   # puxador
    lathe(m,[(4.2,.17),(8.2,.17)],'x',fe*1.55,(PUX,0,.86),seg=8);[lathe(m,[(y-.07,.25),(y+.07,.25)],'x',ou*1.2,(PUX,0,.86),seg=8) for y in(4.35,6.2,8.05)];return static(m)
@unico
def _furo_p():
    """o buraco da fechadura, um pouco na frente da chapa"""
    m=M();c=srgb('#ffcf74');o=V(0,FURO[1]+.38,.44);[m.tri(o,o+V(.42*math.cos(a),.42*math.sin(a),0),o+V(.42*math.cos(b),.42*math.sin(b),0),c,'x') for a,b in((2*math.pi*i/18,2*math.pi*(i+1)/18) for i in range(18))];m.quad(V(-.44,FURO[1]-1.15,.44),V(.44,FURO[1]-1.15,.44),V(.20,FURO[1]+.2,.44),V(-.20,FURO[1]+.2,.44),c,'x',v=0);return static(m)
def ri(u,*hs):
    """a luz de baixo ri de quem falhou: pisca em soluco depois de cada instante de hs. Devolve o brilho (1 = calma)"""
    k=1.
    for h in hs:
        x=u-h
        if 0<=x<1.25: a=math.exp(-x*1.1);k=1+a*(1.25*abs(math.sin(x*13.5))**.8-.80)
    return k
def porta_(ab=0,k=1.,t=0,furo=1.,treme=0.):
    """a porta no vao da muralha. ab: graus aberta (para dentro, dobradica a esquerda); k: a luz que sai por baixo; furo: a luz na fechadura"""
    k*=1+.05*math.sin(t*3.1)+.03*math.sin(t*7.7);q=_folha_p();f=_furo_p();f=(f[0],f[1]*(.10+.95*min(1,furo)),np.full(len(f[2]),1.5*furo+.02));q=join(q,f);tr=treme*V(.05*math.sin(t*57),0,.06*math.sin(t*49))
    q=xf(q,rot('y',ab),V(0,0,-.35)+tr,(-MEIA,0,-.45));L=[q]
    if ab<4: m=M();c=srgb(OURO_L);m.quad(V(-MEIA,.02,-.50),V(MEIA,.02,-.50),V(MEIA,.44,-.50),V(-MEIA,.44,-.50),c,'x',v=0);a=lum(static(m),2.6*max(0,k));L.append((a[0],a[1]*min(1,.06+k),a[2]));m=M();m.quad(V(-MEIA,.4,-1.2),V(MEIA,.4,-1.2),V(MEIA,14,-1.2),V(-MEIA,14,-1.2),srgb('#c8722a')*.5,'x',v=0);L.append(lum(static(m),.55*max(0,k)))
    return join(*L)
def luz_p(k=1.,t=0,o=(0,0,0)):
    """as luzes que saem por baixo da porta"""
    k*=1+.05*math.sin(t*3.1)+.03*math.sin(t*7.7);return [(o[0]+x,.55,o[2]+1.0,2.1*k,1.25*k,.40*k,5.2) for x in(-2.5,0,2.5)]
def chao_luz(k): return ([(-MEIA,.02,.1),(MEIA,.02,.1),(MEIA+1.6,.02,6.5),(-MEIA-1.6,.02,6.5)],(1.,.70,.28),.30*k,46)
# ---- as pedras que escondiam o vao
@unico
def _tampa():
    m=M();ce=[];ix=[];r=don.rng;c=srgb(PEDRA_C);y=0;L_=MEIA+1.05;A_=OMB+FLECHA+1.1
    while y<A_-.1:
        h=min(A_-y,r.uniform(1.6,2.3));h=A_-y if A_-y-h<.7 else h;x=-L_
        while x<L_-.05: w=min(L_-x,r.uniform(1.7,2.9));w=L_-x if L_-x-w<.8 else w;n=len(m.t);o=V(x+w/2,y+h/2,-.25+r.uniform(-.05,.05));box(m,o,(w-.08,h-.08,.9),'x',c*r.uniform(.84,1.14));ix+=[len(ce)]*(len(m.t)-n);ce.append(o);x+=w
        y+=h
    return static(m),np.array(ix),np.array(ce)
def estoura(x,forca=1.,seed=5,fora=((0,2.0,5.2),)):
    """as pedras voam. x: segundos desde a explosao (antes de 0: no lugar). fora=((x,z,r),...): nenhuma pedra para nesses circulos do chao"""
    (T,C,E),ix,ce=_tampa()
    if x<=0: return T,C,E
    n=len(ce);r=np.random.default_rng(seed);d=ce-V(0,5.5,-7);d/=np.linalg.norm(d,axis=1)[:,None];v=d*r.uniform(8,19,(n,1))*forca;v[:,1]+=r.uniform(1,8,n);v[:,0]*=1.25;g=30.;yf=.55;tq=(v[:,1]+np.sqrt(np.maximum(0,v[:,1]**2+2*g*np.maximum(.01,ce[:,1]-yf))))/g
    for _ in range(12):
        f=ce[:,[0,2]]+v[:,[0,2]]*(tq+.16)[:,None];ruim=np.any([np.hypot(f[:,0]-a,f[:,1]-b)<q for a,b,q in fora],0)
        if not ruim.any(): break
        v[ruim,0]*=1.3;v[ruim,2]=v[ruim,2]*1.12+.8
    x=np.maximum(0,x-.012*np.linalg.norm(ce-V(0,6,0),axis=1));tl=(v[:,1]+np.sqrt(np.maximum(0,v[:,1]**2+2*g*np.maximum(.01,ce[:,1]-yf))))/g;a=np.minimum(x,tl);p=ce+v*a[:,None];p[:,1]-=.5*g*a*a;es=1-np.exp(-4*np.maximum(0,x-tl));p[:,[0,2]]+=v[:,[0,2]]*.16*es[:,None]
    ax=r.normal(size=(n,3));ax/=np.linalg.norm(ax,axis=1)[:,None];an=r.uniform(3,9,n)*(a+.12*es);K=np.zeros((n,3,3));K[:,0,1],K[:,0,2],K[:,1,0],K[:,1,2],K[:,2,0],K[:,2,1]=-ax[:,2],ax[:,1],ax[:,2],-ax[:,0],-ax[:,1],ax[:,0];R=np.eye(3)+np.sin(an)[:,None,None]*K+(1-np.cos(an))[:,None,None]*(K@K)
    T=np.einsum('nij,nkj->nki',R[ix],T-ce[ix][:,None])*.86+p[ix][:,None];T[...,1]=np.maximum(T[...,1],.02);return T,C,E
# ---- 1. o gancho. O ultimo quadro do video e o primeiro daqui
XG=-11.6;ZG=2.35;BUM=1.2
CAMG=(V(-25.2,7.4,5.0),V(-9.6,5.8,.35),43)
def don_gancho(tt,t,face=None,mao_=1.,cab=(0,0,0),anda=None):
    """ele de costas, com a mao na parede. tt<0: ainda parado (e a emenda do fim). Devolve a malha e o lugar"""
    k=rampa(tt,-.02,.30) if anda is None else anda;x=max(0,tt);d=4.6*(x-.13*(1-math.exp(-x*7)));o=V(XG+d,0,ZG);p=pm(idle(t,spine=(3,0,0)),walk(max(0,tt)*6.4+.55,.78),k);p['head']=tuple(V(*p['head'])+V(*cab))
    al=o+V(1.05,4.85+.12*math.sin(tt*4.2),-ZG+.30);h=mix(V(1.75,3.9,.5),no_tronco(p,al,o,90),mao_);q,W=dk(p,face,tuple(o),90,t,fala=False,wind=.22,hand=(('L',tuple(h)),),maos={'L':('solta','aberta',mao_),'R':'solta'},pulso={'L':((-.05,1,.55),(1,.05,.05),max(.01,mao_))});return q,o,W
def cenario_g(furo=1): return J_(muralha(int(furo)),put(contraforte(),(10.2,0,0)),put(contraforte(),(-20.5,0,0)),put(contraforte(),(24,0,0)),calcada())
def s_porta(u,D,t):
    e=em_('porta');c1=2.60;so=3.62;c2=e('nunca')-.34
    if u<c1:   # ele passeia com a mao na parede; as pedras explodem e a porta esta la
        x=u-BUM;z=sm((u-BUM-.02)/.62);w=max(0,u-1.8);eye=mix(CAMG[0]+V(3.4*u,0,0),(1.2-.8*w,6.4,31.0-1.8*w),z);at=mix(CAMG[1]+V(3.4*min(u,BUM),0,0),(-.5,4.7,0),z);L=[cenario_g(x>=0),estoura(x,fora=((0,2.2,5.4),(-4.6,8.2,2.6))) if x>=0 else None]
        if x<0: q,o,_=don_gancho(u,t,expr('sereno',ox=.05),1.,(0,8*math.sin(u*2.4),3*math.sin(u*3)))
        else:   # recua protegendo o rosto
            r=rampa(x,0,.22);pu=livre(x/.55);o=V(XG+4.6*(BUM-.13)+3.0*pu,1.3*math.sin(math.pi*min(1,x/.42)),ZG+6.0*pu);p=pm(walk(BUM*6.4+.55,.78),dict(idle(t),spine=(-14,-18,0),head=(-6,-6+14*rampa(x,.3,.7),0),thighL=(-24,0,8),shinL=(22,0,0),thighR=(24,0,-8),shinR=(18,0,0),bob=-.25),r);a=1-rampa(x,.45,.85)
            q,_=dk(p,expr('surpreso',ab=.55),tuple(o),90+62*r,t,fala=False,wind=.4+1.2*math.exp(-x*3),hand=(('L',tuple(mix((1.5,5.6,1.5),(.75,7.6,1.75),a))),('R',tuple(mix((-1.6,5.2,1.4),(-.55,6.9,1.85),a)))),maos='aberta',pulso={'L':((-.3,1,.2),(-.1,.1,1),r),'R':((.3,1,.2),(.1,.1,1),r)})
        L.append(q);kl=rampa(x,-.02,.10);L.append(porta_(0,(1.15+.9*math.exp(-max(0,x)*4))*kl,t,.9*kl) if x>-.05 else None)
        if x>0: L+=[poeirao((0,.2,2.4),x,30,5,.60,1.3,'#a89a90',.55),burst((0,5,.6),x,70,'#ffcf7a',3,17,.20,.8)]
        f=2.6*math.exp(-max(0,x)*7)*(x>=0);F=[(-15,8,10,.55,.36,.28,16),*(luz_p(1.2*kl,t) if x>0 else ()),(0,5,2.6,4.*f,2.6*f,1.*f,11)];return tela(J_(*L),eye,at,43,'murada',F,t=t,ext=27,cen=(-4,6,2),shake=.55*math.exp(-max(0,x)*5)*(x>=0),luz=[chao_luz(kl)] if x>0 else ())
    k=ri(u,so+.30,c2+.05);L=[cenario_g(),estoura(9,fora=((0,2.2,5.4),(1.8,5.4,5.2)))]
    x=u-so;cai=min(1,max(0,x/.34));PZ=2.05;treme=.5*rampa(u,c1+.1,c1+.4)*(x<0)
    if x<0:   # as duas maos no puxador e o pe na porta
        fo=.5+.5*math.sin(u*9);p=dict(idle(t),root=(-15-3*fo,0,0),spine=(-2,0,0),head=(10,-52,4*math.sin(u*31)),thighR=(-86-3*fo,0,-10),shinR=(42+7*fo,0,0),footR=(-34,0,0),thighL=(20,0,6),shinL=(4+6*fo,0,0),footL=(-6,0,0));o=V(PUX,.0,PZ);h=[no_tronco(p,V(PUX,y,.62),o,180) for y in(6.7,5.7)]
        q,_=dk(p,expr('dor',pal=.72+.2*fo,ab=.30,sorr=-.9),tuple(o),180,t,fala=False,wind=.2,hand=(('R',h[0]),('L',h[1])),maos='punho',pulso={'R':((.55,.1,.85),(1,0,-.45)),'L':((-.55,.1,.85),(-1,0,-.45))})
    else:   # escorrega e cai sentado
        ba=math.exp(-6*max(0,x-.34))*math.cos(max(0,x-.34)*17)*(x>.34);o=V(PUX-.2*cai,1.5*math.sin(cai*math.pi)*.8+.05,PZ+4.6*livre(x/.42));su=rampa(x,.55,.95);p=pm(dict(idle(t),root=(-24,0,0),thighL=(-60,0,10),thighR=(-80,0,-10),shinL=(30,0,0),shinR=(30,0,0),head=(-16,0,0)),no_chao(t,spine=(10-9*max(0,ba),0,0),head=(-20+12*ba,-30*(1-su)+5*math.sin(t*2)*su,0)),cai)
        ar=1-rampa(x,.30,.6);q,_=dk(p,mixe(expr('dor'),expr('surpreso',pal=.05),su),tuple(o),180,t,fala=False,wind=.3+1.2*(1-cai),hand=(('L',tuple(mix((1.95,4.55,-.55),(2.6,6.9,.6),ar))),('R',tuple(mix((-1.95,4.55,-.55),(-2.6,6.9,.6),ar)))),maos='aberta')
        L.append(poeirao((PUX-.2,.05,PZ+4.6),x-.34,20,3,.18,.8,'#a89a90',.5))
    L+=[q,porta_(0,1.1*k,t,.9*k,treme)];F=[*luz_p(1.15*k,t),(8,9,12,.62,.44,.36,16)]
    if u<c2: z=sm((u-c1)/(c2-c1));w=rampa(x,-.02,.35);return tela(J_(*L),mix(mix((15.0,6.2,13.0),(14.2,5.9,12.3),z),(13.2,6.6,17.4),w),mix((1.9,4.7,1.7),(1.2,2.9,2.6),w),44,'murada',F,t=t,ext=20,cen=(1,4,3),shake=.03*(x<0)+.35*max(0,1-abs(x-.36)/.12),luz=[chao_luz(k)])
    z=min(1,(u-c2)/(D-c2));z=.16*z+.84*z**3.2;eye=mix((-1.9,8.4,25.0),(0,FURO[1]+.30,.42),z);at=mix((-.2,3.9,0),(0,FURO[1]+.30,-3),z)   # a fechadura engole a camera
    im=tela(J_(*L),eye,at,44,'murada',F,t=t,ext=20,cen=(1,4,3),luz=[chao_luz(k*(1-z))]);w=rampa(u,D-.16,D-.02);return np.clip(im*(1-w)+np.array([255,214,140])*w,0,255).astype(np.uint8)
# ---- pecas que voltam: ferramenta na mao, lista de conferir e o sinal de certo
def pega(W,n,q,s=1.,sobe=0.,giro=0.):
    """poe uma peca (cabo na origem, ponta para +y) na mao fechada do Donecker. Usar com pulso={n:cabo(n,eixo,dedo)}"""
    c,B=palma(W,n,.17,.12,0);R=align(V(0,1,0),B[:,2])@rot('y',giro);return (q[0]*s+V(0,sobe,0))@R.T+c,q[1],q[2]
def dk_arma(pose,face,o,yaw,t,mao_,eixo,dedo=(.2,0,1),arma=None,esq=None,m_esq='solta',p_esq=None,**k):
    """ele com uma arma so na mao direita. mao_: ponto no peito; eixo: para onde a ponta olha, no espaco dele. arma=None: a espada dele. Devolve malha, juntas e a ponta"""
    pu={'R':cabo('R',eixo,dedo)};pu.update({'L':p_esq} if p_esq else {});q,W=dk(pose,face,tuple(o),yaw,t,sem=('sword',),hand=(('R',tuple(mao_)),)+((('L',tuple(esq)),) if esq is not None else ()),maos={'R':'punho','L':m_esq},pulso=pu,**k)
    if arma is None: e,p=espada_na_mao(W,'R')
    else: e=pega(W,'R',*arma) if isinstance(arma,tuple) and isinstance(arma[1],(int,float)) else pega(W,'R',arma);p=None
    return join(q,e),W,p
@unico
def visto_():
    """sinal de certo, em pe, com a quina na origem"""
    m=M();c=srgb('#ffc23a');box(m,(-.62,.50,0),(.56,1.75,.42),'x',c,rot('z',42));box(m,(.95,1.18,0),(.56,3.5,.42),'x',c*1.06,rot('z',-40));return lum(static(m),1.05)
def visto(o,x,s=1.,yaw=0):
    """bate no lugar x segundos depois"""
    if x<0: return None
    k=min(1,x/.10);return put(visto_(),o,yaw,s*(.2+.8*k)*(1+.35*math.sin(min(1,x/.28)*math.pi)))
@unico
def lista(n=3,vazia=False):
    """a lista de conferir: papel de 2.6 x 3.5 com o centro na origem, escrito em +z. n: quantos ja tem o certo"""
    m=M();c,ti=srgb('#eadcb8'),'#4a2a1c'
    for i in range(5):
        y0,y1=-1.75+.7*i,-1.05+.7*i;z=lambda y:.05*math.sin(y*2.1);m.quad(V(-1.3,y0,z(y0)),V(1.3,y0,z(y0)),V(1.3,y1,z(y1)),V(-1.3,y1,z(y1)),c,'x',v=.01);m.quad(V(1.3,y0,z(y0)-.03),V(-1.3,y0,z(y0)-.03),V(-1.3,y1,z(y1)-.03),V(1.3,y1,z(y1)-.03),c*V(1.25,1.08,.86),'x',v=.01)
    L=[static(m)]
    if not vazia:
        for i,w in enumerate(('TORRE','PONTE','ESCADA','PAREDE')):
            y=1.22-.66*i;q=letras(w,.32,.02,ti);L.append(put(q,(-1.14+np.ptp(q[0][...,0])/2,y,.09)))
            if i<n: L.append(put(tint(visto_(),'#a3261e',.9,0),(.98,y-.02,.10),0,.145))
    return join(*L)
R_LER=np.stack([V(-1,0,0),V(0,.64,.77),V(0,.77,-.64)],1)   # o papel virado para o rosto de quem segura
def ler(W,q,n='L',sobe=1.15,R=None,lado=0.):
    """poe um papel na mao n, virado para o rosto"""
    R=W['spine'][0]@(R_LER if R is None else R);return put(q,palma(W,n,.12,.10)[0]+R@V(lado,sobe,0),R=R)
def bafo(o,x,n=40,seed=3,vol=(4,6,1.),s=1.,dur=1.5,cor='#aaa3b6',sobe=2.2,frente=3.):
    """fumaca que sai de um volume e some"""
    if x<0 or x>dur: return None
    r=np.random.default_rng(seed);k=x/dur;m=M();v=don.rng;don.rng=np.random.default_rng(seed)
    for i in range(n):
        a=r.uniform(-1,1,3)*vol;w=(.7+1.2*r.random())*s*min(1,x*6)*(1-k)**.7;e=livre(k);p=V(*o)+a*(1+.35*e)+V(0,sobe*e*r.uniform(.3,1.2),frente*e*r.uniform(.2,1.2));lathe(m,[(-w,.02),(-w*.35,w*.95),(w*.45,w*.8),(w,.02)],'x',srgb(cor)*r.uniform(.72,1.1),p,eul(*(r.uniform(0,360,3)+x*50)),seg=5)
    don.rng=v;return static(m)
# ---- 2. o castelo refeito
@unico
def folha_ano(a):
    """folha de calendario com o ano; o alto na origem"""
    m=M();c=srgb('#eadfc2');m.quad(V(-2.8,-5.4,0),V(2.8,-5.4,0),V(2.8,0,0),V(-2.8,0,0),c,'x',v=.01);m.quad(V(2.8,-5.4,-.03),V(-2.8,-5.4,-.03),V(-2.8,0,-.03),V(2.8,0,-.03),c*.72,'x',v=.01);box(m,(0,-1.0,.02),(5.3,1.5,.05),'x',srgb('#a3262a'))
    q=letras('NOVEMBRO' if a==2020 else 'ANO',.82,.03,'#fbeecb');f=min(1,4.6/np.ptp(q[0][...,0]));n=letras(str(a),2.0,.04,'#3a1d14');g=4.7/np.ptp(n[0][...,0]);return join(static(m),put(q,(0,-1.0-.41*f,.06),0,f),put(n,(0,-3.55-g,.03),0,g))
@unico
def _castelo():
    """castelo de blocos: torre a esquerda, portao com ponte no meio e escada a direita. Devolve malha, bloco de cada face, centro e ordem de cada bloco, cor nova, e as janelas"""
    m=M();ix=[];ce=[];nv=[];ja=[];r=don.rng;ve,no=srgb('#6d6a72'),srgb('#b9976c')
    def b(o,sz,c=None,n=None,R=I,tap=(1,1),jan=0):
        k=r.uniform(.82,1.12);c=ve*k if c is None else c;n=no*k*r.uniform(.92,1.08) if n is None else n;a=len(m.t);box(m,o,sz,'x',c,R,tap);q=len(m.t)-a;ix.extend([len(ce)]*q);ce.append(V(*o));nv.append(n/np.maximum(c,1e-4));ja.append(jan)
    def pano(p0,p1,y0,y1,esp=1.4,furo=None,ameia=True):
        """pano de muro de p0 a p1 (x,z). furo=(de,ate,alto) ao longo dele"""
        p0,p1=V(p0[0],0,p0[1]),V(p1[0],0,p1[1]);d=p1-p0;L=np.linalg.norm(d);d/=L;R=align(V(1,0,0),d);y=y0;k=0
        while y<y1-.1:
            h=min(1.55,y1-y);n=max(1,round(L/2.7));xs=[0]+[L*(i+.5*(k%2))/n for i in range(1,n) if L*(i+.5*(k%2))/n<L-.4]+[L]
            for a,c in zip(xs,xs[1:]):
                if furo and a+.3<furo[1] and c-.3>furo[0] and y<furo[2]:
                    if a<furo[0]-.3: c=furo[0]
                    elif c>furo[1]+.3: a=furo[1]
                    else: continue
                b(p0+d*(a+c)/2+V(0,y+h/2,0),(c-a-.06,h-.06,esp),R=R)
            y+=h;k+=1
        if ameia: [b(p0+d*(i+.5)*L/n+V(0,y1+.55,0),(L/n*.55,1.1,esp*1.1),R=R) for n in(max(2,round(L/1.9)),) for i in range(n)]
    def torre_(x,z,w,h,teto='#9c2f2c',tz=6.):
        q=w/2;pano((x-q,z+q),(x+q,z+q),0,h);pano((x-q,z-q),(x-q,z+q),0,h);pano((x+q,z+q),(x+q,z-q),0,h)
        for y in np.arange(4.5,h-2,4.6): b((x,y,z+q+.72),(1.0,1.9,.1),srgb('#17141a'),srgb('#ffc45a'),jan=1)
        n=len(m.t);lathe(m,[(0,w*.78),(tz,.12)],'x',srgb('#56515c'),(x,h+.9,z),rot('y',45),seg=4);ix.extend([len(ce)]*(len(m.t)-n));ce.append(V(x,h+2,z));nv.append(srgb(teto)/srgb('#56515c'));ja.append(0)
        n=len(m.t);lathe(m,[(0,.09),(3.4,.07)],'x',srgb('#4a4650'),(x,h+tz+.6,z),seg=5);m.tri(V(x,h+tz+3.8,z),V(x,h+tz+2.2,z),V(x+2.6,h+tz+2.9,z+.3),srgb('#4a4650'),'x');m.tri(V(x,h+tz+2.2,z),V(x,h+tz+3.8,z),V(x+2.6,h+tz+2.9,z+.3),srgb('#4a4650'),'x');ix.extend([len(ce)]*(len(m.t)-n));ce.append(V(x,h+tz+3,z));nv.append(srgb('#e0a02e')/srgb('#4a4650'));ja.append(0)
    torre_(-9.5,0,6.5,19);torre_(1.5,-9,8.5,25,tz=8);torre_(15.5,-1.5,5.2,14,tz=5);pano((-6.2,1.2),(12.9,1.2),0,9.5,1.6,(5.2,10.2,6.6))
    for s in(-1,1): b((1.5+s*3.0,3.6,2.2),(1.3,7.2,1.2))   # moldura do portao
    b((1.5,7.5,2.2),(7.4,1.2,1.3));b((1.5,3.3,.6),(5.0,6.6,.2),srgb('#231c20'),srgb('#4a2c1c'))
    for i in range(11): z=2.6+1.35*i;y=.35+1.5*math.sin(math.pi*(i+.5)/11);b((1.5,y,z),(4.6,.6,1.28));[b((1.5+s*2.35,y+.85,z),(.5,1.2,1.24 if i%2 else .8)) for s in(-1,1)]   # ponte
    for i in range(6): h=.75*(i+1);b((7.2+1.6*i,h/2-.12,4.2),(1.58,h-.24,3.0),ve*.62,no*.58);b((7.12+1.6*i,h-.11,4.25),(1.80,.24,3.3),ve*1.2,no*1.22)   # escada
    pano((15.6,2.6),(15.6,5.8),0,6.7,1.2,None,False);return static(m),np.array(ix),np.array(ce),np.array(nv),np.array(ja)
def castelo(k,t=0):
    """k 0..1: o castelo velho e cinza e remontado, pedra por pedra, do chao para o alto; a forma e a mesma"""
    (T,C,E),ix,ce,nv,ja=_castelo();n=len(ce);r=np.random.default_rng(8);a=r.random(n);or_=ce[:,1]/36*.72+a*.28;p=np.clip((k*1.32-or_)/.30,0,1);p=p*p*(3-2*p);s=np.sin(math.pi*p);v=ce-V(2,8,-3);v[:,1]*=.3;v/=np.maximum(.1,np.linalg.norm(v,axis=1))[:,None];of=v*(s*2.0)[:,None]+V(0,1,0)*(s*1.1)[:,None];es=(1-.35*s)*(1-.05*(1-p)*(a>.4))
    Q=(T-ce[ix][:,None])*es[ix][:,None,None]+(ce+of+(1-p)[:,None]*(r.uniform(-1,1,(n,3))*[.10,.04,.12]))[ix][:,None];c=C*(1+(nv[ix]-1)*p[ix][:,None]);g=(s**.7)[ix];c=c*(1-g[:,None]*.75)+srgb('#ffcf74')*g[:,None]*.75;return Q,c,np.where(ja[ix]>0,1.5*p[ix],0)+g*1.5
@unico
def terreno():
    m=ground('#5c5a52',150,46,9,.5,26);q=static(m);a=M();[a.quad(V(-60+12*i,.05,9.5),V(-48+12*i,.05,9.5),V(-48+12*i,.05,5.6),V(-60+12*i,.05,5.6),srgb('#2f4658'),'x',v=.05) for i in range(10)]
    for x,z,w,h in((-70,-120,56,40),(0,-150,80,54),(80,-120,54,36)): lathe(a,[(-4,w),(h*.55,w*.5),(h,w*.08)],'x',srgb('#5a5666'),(x,0,z),seg=8)
    return join(q,static(a))
G.update(velho=dict(sun=(-.5,.6,.55),sunc=(.42,.44,.50,.5),amb=((.10,.10,.12),(.22,.23,.27)),fog=((.30,.31,.35),.0075,(.19,.20,.24),.9),expo=1.1,bloom=.35),
 refeito=dict(sun=(-.62,.42,.55),sunc=(1.25,.80,.46,.8),amb=((.10,.08,.10),(.21,.19,.26)),fog=((.62,.36,.20),.0055,(.20,.17,.34),.95),expo=1.15,bloom=.5))
def s_castelo_novo(u,D,t):
    e=em_('castelo-novo');c1=e('demon')-.04;c2=e('mas')-.10;a1=e('jogou')-.28;a2=e('cada')-.36
    if u<c1:   # as folhas de 2009 a 2020 voam
        hs=[.22+.108*i for i in range(11)];i=sum(u>=h for h in hs);x=u-hs[-1];L=[muralha(0,-20,20,34),calcada(24,0,34),put(tabua_(),(1.1,16.2,.45),0,1.5)];L.append(put(folha_ano(2009+i),(1.1,16.2,.62),0,1.5*(1+.10*math.sin(min(1,max(0,x)/.25)*math.pi)*(i==11))))
        for j in range(i):
            y=u-hs[j]
            if y<.62: s=-1 if j%3==1 else 1;L.append(put(xf(folha_ano(2009+j),eul(-330*y,s*220*y,s*120*y),(0,0,0),(0,-2.7,0)),(1.1+s*(3*y+30*y*y),16.2+(9+4*(j%2))*y-6*y*y,.8+9*y),0,1.5*(1-.35*y)))
        su=max(0,x)*(x>0);p=pm(idle(t,head=(-24,0,3*math.sin(u*14))),dict(idle(t),head=(-28,0,0),spine=(-8,0,0),armL=(-30,0,34),armR=(-30,0,-34),foreL=(-40,0,0),foreR=(-40,0,0)),rampa(x,-.02,.12));q,W=dk(p,None,(-3.7,1.0*math.sin(min(1,su/.30)*math.pi),6.2),158,t,wind=.5,maos='aberta' if x>0 else None);L.append(q)
        if x>0: L.append(burst((0,10,.8),x,46,'#ffd27a',4,15,.18,.7))
        z=sm(u/c1);return tela(J_(*L),(2.6-1.0*z,7.0,27.5-1.6*z),(.0,9.0,1),45,'murada',[(-9,13,9,.9,.60,.42,16),(8,6,12,.5,.36,.30,14),(0,11,5,1.7*rampa(x,0,.1),1.1*rampa(x,0,.1),.45*rampa(x,0,.1),12)],t=t,ext=22,cen=(0,8,3),shake=.25*max(0,1-abs(x-.05)/.12))
    if u<c2:   # o castelo inteiro troca de pele, pedra por pedra
        k=min(1,max(0,(u-c1-.12)/2.9));z=(u-c1)/(c2-c1);p=pm(idle(t,head=(-14,0,0)),dict(idle(t),spine=(-10,0,0),head=(-20,0,0),armL=(-128,0,-30),armR=(-128,0,30),foreL=(-20,0,0),foreR=(-20,0,0),bob=-.1+.3*abs(math.sin(u*8))),rampa(u,c1+1.4,c1+1.8)*(1-rampa(u,c2-1.0,c2-.5)));q,_=dk(p,None,(-4.4,0,34),176,t,wind=.45)
        return tela(J_(castelo(k,t),terreno(),q,motes(t,60,(2,14,10),(40,30,20),3,'#ffd27a',.13,2.2,2.6) if k>.05 else None),(4.5-8*z,9.5+2.0*z,72-5*z),(1.6,16.6,0),44,clima('velho','refeito',sm(k)),[(1.5,2+26*k,5,2.2*math.sin(math.pi*k),1.4*math.sin(math.pi*k),.5*math.sin(math.pi*k),22)],t=t,ext=40,cen=(2,10,6))
    # confere: torre, ponte, escada
    i=(u>=a1)+(u>=a2);ini=(c2,a1,a2)[i];fim=(a1,a2,D)[i];x=u-ini;z=x/(fim-ini);h=(.62,.58,.62)[i]
    # (lugar dele, direcao, camera, alvo, lugar do certo, tamanho)
    o,yaw,eye,at,cv,sv=((V(-8.4,0,11.6),18,(-3.4,5.6,35.0),(-8.0,9.4,4.0),V(-9.6,16.2,4.6),1.5),(V(1.6,0,8.6),10,(9.8,8.0,32.0),(1.0,7.6,7.0),V(1.6,14.4,3.0),1.6),(V(6.5,0,4.5),62,(5.0,7.6,30.0),(8.6,8.4,3.0),V(8.6,16.0,2.6),1.5))[i];d=V(math.sin(math.radians(yaw)),0,math.cos(math.radians(yaw)));o=o+d*(3.4,3.0,2.5)[i]*x
    if i==1: o[1]=.68+1.5*math.sin(math.pi*min(1,max(0,(o[2]-2)/14.85)))
    if i==2: s=(o[0]+.75-6.4)/1.6;o[1]=.75*(math.floor(s)+sm((s%1)*2.6))+.03;o[2]=4.5;yaw=mix(62,14,rampa(x,.80,1.06))
    r=rampa(x,h-.24,h-.04)*(1-rampa(x,h+.14,h+.34));ph=x*7.6;mo=rampa(x,.86,1.10)*(i==2);p=pm(walk(ph,.62 if i<2 else .46),idle(t),mo);p['spine']=(7,0,0);p['head']=(16-22*(1-rampa(x,.18,.42)),(26,-30,30)[i]*(1-rampa(x,.18,.42)),0);q,W=dk(p,expr('confiante',oy=-.10*rampa(x,.18,.42)),tuple(o),yaw,t,wind=.3,sem=(),hand=(('L',tuple(mix((.98,4.70,1.70),(1.55,5.0,1.65),mo))),('R',tuple(mix((-1.35,4.6,1.35),(-.22+.36*math.sin(min(1,max(0,x-h+.10)/.16)*3.1)*r,5.40,2.0),r)))),maos={'L':'segurar','R':'pinca'},pulso={'L':((-.35,.55,.75),(-.35,.45,-.80)),'R':((.55,.10,.80),(.75,-.4,-.4))})
    pe=palma(W,'R',.22,.22)[0];R=W['spine'][0];pn=put(pena(),pe,R=R@align(V(0,1,0),V(-.55,.80,-.15)/np.linalg.norm(V(-.55,.80,-.15))))
    li=ler(W,lista(i+(x>h)),'L',1.25)
    if mo>0: a=palma(W,'L',.12,.10)[0];li=put(lista(3),a+W['spine'][0]@(R_LER@V(0,1.25,0)*(1-mo)+V(.25,1.50,.30)*mo),R=(R@R_LER if mo<.5 else rot('y',-6)@rot('x',-6))@rot('y',(180 if mo<.5 else -180)*(mo if mo<.5 else 1-mo)))
    return tela(J_(castelo(1,t),terreno(),q,li,pn,visto(cv,x-h,sv),burst(cv+V(.4,1,0),x-h,20,'#ffd27a',6+i,8,.16,.5)),V(*eye)+V(d[0]*1.2*x,0,-1.2*x),V(*at)+V(d[0]*1.2*x,0,0),44,'refeito',[(*(o+d*4+V(0,7,0)),.8,.55,.36,9)],t=t,ext=26,cen=(3,7,8))
@unico
def tabua_():
    m=M();w=srgb('#5a3a28');box(m,(0,-2.7,-.16),(6.4,6.3,.26),'x',w);box(m,(0,.14,.06),(6.1,.44,.5),'x',w*1.4);[lathe(m,[(-.34,.13),(.34,.13)],'x',srgb('#c08f3a'),(x,.05,.26),seg=7) for x in(-1.8,1.8)];return static(m)
@unico
def pena():
    """pena de escrever: o bico na origem, a pluma para +y"""
    m=M();c=srgb('#efe6d6');lathe(m,[(0,.02),(.35,.06),(2.6,.03)],'x',srgb('#cdbb95'),seg=5)
    for s in(-1,1):
        for i in range(6): y=.75+.32*i;w=.40*math.sin(math.pi*(i+1.2)/7.4)+.06;m.tri(V(0,y,0),V(s*w,y+.42,.03),V(0,y+.42,0),c*(1 if i%2 else .86),'x');m.tri(V(0,y+.42,0),V(s*w,y+.42,.03),V(0,y,0),c*.9,'x')
    return static(m)
# ---- 3. o beco
@unico
def viela_(comp=34,alto=23,aberto=0):
    """beco sem saida: duas paredes, chao, caixotes e barris. O fundo (a muralha, em z=0) entra por fora"""
    r=don.rng;m=M();blocos(m,-comp,0,0,alto,0,'#5f5a68',21,None,(1.6,2.3),(2.6,4.4));a=put(static(m),(-6.7,0,0),90);m=M();blocos(m,0,comp,0,alto,0,'#5f5a68',22,None,(1.6,2.3),(2.6,4.4));b=put(static(m),(6.7,0,0),-90);m=M()
    m.quad(V(-6.86,0,comp),V(-6.86,0,0),V(-6.86,alto,0),V(-6.86,alto,comp),srgb('#2a2730'),'x')
    if not aberto: m.quad(V(6.86,0,0),V(6.86,0,comp),V(6.86,alto,comp),V(6.86,alto,0),srgb('#2a2730'),'x')
    for x,z,s,g in((-5.3,11.5,2.3,8),(-5.5,14.1,1.9,-12),(-5.3,11.7,1.6,30),(5.4,13.2,2.4,-6),(5.5,16.0,1.8,14),(5.6,21,2.2,5),(-5.4,20.5,2.4,-9),(-5.5,23.0,1.7,20)):
        if not(aberto and x>0): caixote(m,(x,2.3 if s==1.6 else 0,z),s,g)
    for x,z in((5.5,10.4),(-5.4,17.2),(5.3,18.4),(-5.2,26)):
        if not(aberto and x>0): barril(m,(x,0,z),1.35)
    return J_(a,None if aberto else b,static(m),calcada(24 if aberto else 8,-1,comp,'#4d4752',9))
TO=V(-5.95,9.2,8.2)   # a tocha do beco
def beco(t,alto=23,porta=None,mur=True,aberto=0):
    """aberto=1: sem a parede da direita, para a camera filmar de lado"""
    from povo import tocha
    return J_(viela_(34,23,aberto),put(tocha()[0],TO,0,1.1,rot('z',-20)),fogo(TO+V(.72,2.0,0)+np.random.default_rng(1).normal(0,.10,(14,3)),t,.52,1.5,1.5,1),muralha(1,-7,26 if aberto else 7,alto) if mur else None,porta)
def luz_beco(t,k=1.): return [luzt(TO+V(1.4,1.6,.4),t,1.15*k,1,9.5),(1,11,17,.34,.34,.50,17)]
def desfaz(k,o=(-1.5,4.6,0)):
    """a parede falsa vira fumaca, a partir do ponto da batida. k 0..1"""
    (T,C,E),ix,ce=_tampa()
    if k<=0: return T,C,E
    n=len(ce);r=np.random.default_rng(4);d=np.linalg.norm(ce-V(*o),axis=1);p=np.clip((k*1.5-d/11)/.5,0,1);v=p<.98;s=(1-p)**.8;of=np.stack([r.uniform(-1,1,n)*1.5*p,2.4*p*p*r.uniform(.4,1.3,n),1.6*p*r.uniform(.2,1.2,n)],1);Q=(T-ce[ix][:,None])*s[ix][:,None,None]+(ce+of)[ix][:,None];g=(p**.6)[ix][:,None];c=C*(1-g)+srgb('#c9c0d6')*g;i=v[ix];return Q[i],c[i],E[i]
def s_beco(u,D,t):
    e=em_('beco');b1=e('bate')+.10;b2=e('saída')+.12;c1=2.02;c2=e('parede',1)-.12;c3=e('atrás')-.06;c4=e('não')-.30;so=e('some')-.12
    if u<c3:   # ele boceja e bate a espada na parede, so por mania
        a=2 if u>=c1 else 1;h=b2 if a==2 else b1;x=u-h;k=rampa(x,-.34,-.0) if x<0 else 1-rampa(x,.10,.50);o=V(1.7,0,6.95);yaw=-24;boc=rampa(u,.0,.22)*(1-rampa(u,1.55,1.85)) if a==1 else rampa(u,c1+.05,c1+.3)*(1-rampa(u,b2+.25,b2+.5))
        ol=rampa(u,c2+.30,c2+.62)
        p=idle(t,spine=(-7*boc-4*k,-16*k,3*k),head=(-13*boc-4*k,10*k-62*ol,6*boc));f=mixe(expr('vazio',pal=.62,ab=.0),expr('dormindo',ab=.95,altL=.2,altR=.2),boc) if u<so+.2 else mixe(expr('vazio',pal=.55),expr('surpreso',ab=.2,ox=-.10),rampa(u,so+.2,so+.5))
        ei=mix(mix((-.86,.34,.42),(-.95,.42,.55),rampa(x,-.6,-.34) if x<0 else 0),(-.44,.16,-.90),k);q,W,pt=dk_arma(p,f,o,yaw,t,mix((-1.95,4.75,.95),(-1.95,4.85,.25),k),ei,(.3,-.2,1),esq=mix((1.75,3.9,.5),(.42,6.45,2.0),boc),m_esq=('solta','aberta',boc),p_esq=((-.95,.30,.25),(0,-.1,-1),max(.01,boc)),fala=False,wind=.18)
        kd=min(1,max(0,(u-so)/1.05));kl=rampa(u,so+.05,so+.85);pz=V(-.5,5.9,.30);ab=u>so+.20;L=[beco(t,mur=ab),None if ab else muralha(0,-7,7,23),desfaz(kd,pz) if ab else None,q,porta_(0,1.1*kl,t,kl) if ab else None,burst(pz,x,16,'#ffd9a0',5,8,.09,.35),bafo(pz,x,8,4,(.5,.5,.2),.38,.8,'#9a93a4',-1.6,1.2) if u<so else bafo((0,6.4,1.0),u-so,90,3,(4.2,6.0,.5),1.0,1.15,'#a79db8',2.6,2.6)]
        F=[*luz_beco(t),(-1,6.4,14,.55,.42,.42,11),*(luz_p(1.3*kl,t) if u>so else ())]
        if u<c1: z=sm(u/c1);return tela(J_(*L),(-4.0-.5*z,6.2,21.8-.9*z),(1.05,5.9,3.4),44,'viela',F,t=t,ext=18,cen=(0,5,5),shake=.12*max(0,1-abs(x-.03)/.08))
        if u<c2: z=sm((u-c1)/(c2-c1));return tela(J_(*L),(1.8-.6*z,8.2-.4*z,34.5-4*z),(0,6.6,3),45,'viela',F,t=t,ext=22,cen=(0,7,8),shake=.12*max(0,1-abs(x-.03)/.08))
        z=sm((u-c2)/(c3-c2));return tela(J_(*L),(-3.3+.6*z,6.6,24.9-1.2*z),(.15,6.2,2.4),44,'viela',F,t=t,ext=18,cen=(0,5,5),luz=[chao_luz(kl)])
    if u<c4:   # a porta, e ele de costas, com o chapeu saltando
        x=u-c3;z=sm(x/(c4-c3));s=math.sin(min(1,x/.42)*math.pi);p=dict(idle(t),head=(-13,0,0),spine=(-7,0,0),armL=(-22,0,30),armR=(-22,0,-30),foreL=(-44,0,0),foreR=(-44,0,0));q,W=dk(p,'surpreso',(-1.9,.75*s,8.6),172,t,sem=('hat',),wind=.35+.6*s,maos='aberta');return tela(J_(beco(t),porta_(0,1.15,t),q,no_chapeu(W,1.5*s,(8*s,0,-7*s)),motes(t,30,(0,5,3),(8,10,5),6,'#ffc45a',.055,1.2)),(1.5-.6*z,6.6,28.0-3.4*z),(-.1,6.2,0),44,'viela',[*luz_beco(t,.7),*luz_p(1.35,t)],t=t,ext=18,cen=(0,6,5),luz=[chao_luz(1.)])
    # confere a lista, vira, olha o verso
    x=u-c4;g=180*rampa(x,.42,.66);ol=rampa(x,1.18,1.36);tr=(1-ol);p=idle(t,spine=(4,0,0),head=(18-14*ol,4*math.sin(x*9)*tr,9*rampa(x,.70,.85)*(1-ol)));f=mixe(expr('curioso',oy=-.12),expr('vazio',pal=.05,olho=1.12,ab=.0),ol);q,W=dk(p,f,(0,0,10.2),4,t,fala=False,hand=(('L',(1.18,5.05,1.75)),('R',(-1.18,5.05,1.75))),maos='pinca',pulso={'L':((-.55,.62,.55),(-.60,-.2,-.75)),'R':((.55,.62,.55),(.60,-.2,-.75))},wind=.2)
    A=W['spine'][0];c=(palma(W,'L',.16,.22)[0]+palma(W,'R',.16,.22)[0])/2+A@V(0,.78,.02);return tela(J_(beco(t),porta_(0,1.1*ri(x,1.25),t),q,put(lista(4),c,R=A@R_LER@rot('y',g))),(.9-.5*sm(x/1.7),6.9,24.4-1.3*sm(x/1.7)),(0,6.5,6),40,'viela',[*luz_beco(t,.8),*luz_p(1.35*ri(x,1.25),t),(1.5,7,16,.95,.68,.46,8)],t=t,ext=18,cen=(0,6,5),luz=[chao_luz(.8)])
# ---- a varanda do outro lado da porta (z < 0) e o cavaleiro caido. Tracos conferidos na wiki (ver checagem.md); modelo nosso, feito do zero
@unico
def varanda_(frente=False):
    """o outro lado: chao de pedra, balaustrada no fundo (z=-15), serra e um mar de nuvens. frente: o chao vem ate a camera (sem o beco)"""
    r=don.rng;m=M();chao(m,-9,9,-15.4,25. if frente else -.6,'#6a5f63',2.4,8,.10);c=srgb('#7d7480')
    def bal(p,q,n):
        p,q=V(*p),V(*q);d=q-p;L=np.linalg.norm(d);d/=L;R=align(V(1,0,0),d);box(m,(p+q)/2+V(0,3.35,0),(L+.5,.5,1.0),'x',c*1.1,R);box(m,(p+q)/2+V(0,.25,0),(L+.5,.5,1.0),'x',c*.95,R)
        for i in range(n): lathe(m,[(.5,.30),(1.2,.46),(2.2,.26),(3.1,.34)],'x',c*r.uniform(.9,1.1),p+d*(i+.5)*L/n,seg=6)
    bal((-9,0,-15),(9,0,-15),9);bal((-9,0,-1),(-9,0,-15),7);bal((9,0,-1),(9,0,-15),7)
    for x,z in((-9,-15),(9,-15)): box(m,(x,2.2,z),(1.5,4.4,1.5),'x',c);lathe(m,[(4.4,.95),(5.0,.75),(5.9,.10)],'x',c*1.1,(x,0,z),seg=4)
    m.quad(V(-9.4,-14,-15.4),V(9.4,-14,-15.4),V(9.4,0,-15.4),V(-9.4,0,-15.4),c*.6,'x');m.quad(V(9.4,-14,-15.4),V(-9.4,-14,-15.4),V(-9.4,0,-15.4),V(9.4,0,-15.4),c*.6,'x')
    for x,z,w,h in((-78,-150,46,34),(-36,-175,40,46),(4,-190,48,26),(46,-170,42,42),(88,-150,46,30)): lathe(m,[(-30,w),(h*.5,w*.5),(h,w*.07)],'x',srgb('#4b3f58')*r.uniform(.9,1.15),(x,0,z),rot('y',r.uniform(0,60)),seg=7)
    for i in range(46): x,z=r.uniform(-90,90),r.uniform(-140,-40);w=r.uniform(6,13);lathe(m,[(-w*.3,w),(0,w*1.1),(w*.25,w*.6),(w*.32,.1)],'x',srgb('#c9a08e')*r.uniform(.8,1.1),(x,-13+r.uniform(-2,2),z),rot('y',r.uniform(0,90)),seg=7,sz=.7)
    return static(m)
@unico
def parede_v():
    """o lado de fora do castelo, com a varanda saindo dele: o muro no plano z=0, visto de z negativo, e os lados da varanda"""
    m=M();c=srgb('#7d7480')*.6
    for x in(-9.4,9.4):
        for a,b in((-15.4,0),(0,-15.4)): m.quad(V(x,-14,a),V(x,-14,b),V(x,0,b),V(x,0,a),c,'x')
    for x in(-6,0,6): lathe(m,[(-13,.3),(-3,2.2),(-.4,2.6)],'x',c*1.2,(x,0,-13.6),seg=6)
    return J_(static(m),put(muralha(0,-26,60,46,'#5d5668',31),(0,-26,0),180),*[put(contraforte(44,'#5d5668'),(x,-26,0),180) for x in(-34,-16,16.5,31)])
def sol_g(x,y,r):
    """sol grande e baixo, atras das montanhas: a borda alaranjada e o miolo claro"""
    L=[]
    for k,z,c,e in((1.,-206,'#ff9a48',1.1),(.90,-205,'#ffc870',1.7)): m=M();o=V(x,y,z);[m.tri(o,o+r*k*V(math.cos(a),math.sin(a),0),o+r*k*V(math.cos(b),math.sin(b),0),srgb(c),'x') for a,b in((2*math.pi*i/30,2*math.pi*(i+1)/30) for i in range(30))];L.append(lum(static(m),e))
    return join(*L)
CAV=V(.4,0,-9.2)   # onde ele esta ajoelhado
G.update(varanda=dict(sun=(-.10,.34,-.90),sunc=(1.55,.86,.40,.9),amb=((.11,.07,.10),(.20,.14,.22)),fog=((1.25,.50,.15),.0036,(.40,.15,.20),.95),expo=1.10,bloom=.7),
 varanda_noite=dict(sun=(-.30,.55,-.72),sunc=(.55,.58,.92,.8),amb=((.075,.07,.11),(.15,.16,.27)),fog=((.22,.16,.30),.0050,(.07,.07,.17),.95),expo=1.30,bloom=.6))
def outro_lado(t,eye,k=1.,yaw=14):
    """a varanda com o cavaleiro e o brilho do tesouro. k: o brilho"""
    p=CAV+V(-.2,8.0,2.6);return J_(varanda_(),put(cavaleiro_c(),CAV,yaw),brilhinho(p,k*(.85+.15*math.sin(t*6)),eye,1.9,'#ffe6a0',20+t*25),motes(t,int(26*k),CAV+V(0,6,2),(7,11,6),4,'#ffd98a',.075,1.6)),[(*(p+V(0,0,1.6)),1.9*k,1.25*k,.45*k,9)]
# ---- 4. o modo foto
@unico
def camera_foto():
    """maquina fotografica em pe, num encaixe de bastao: base na origem, a lente para -z e a telinha (1.62 x 2.34, centro em y=1.75) para +z"""
    m=M();c,d=srgb('#3a3640'),srgb('#1b191f');box(m,(0,1.75,0),(2.3,3.1,.95),'x',c);box(m,(0,1.75,.44),(1.86,2.58,.12),'x',d);box(m,(1.22,1.9,-.05),(.26,1.5,.7),'x',c*1.5);lathe(m,[(0,.30),(.25,.22)],'x',srgb('#c4332a'),(.55,3.28,0),seg=9)
    lathe(m,[(.4,.95),(1.0,.92),(1.05,.80),(1.5,.80),(1.55,.62)],'x',c*1.25,(0,1.75,0),rot('x',-90),seg=14,cols=[c,c*1.6,c,c*1.6]);lathe(m,[(1.44,.60),(1.46,.5)],'x',srgb('#6f8fc0'),(0,1.75,0),rot('x',-90),seg=14);box(m,(-.55,3.42,-.1),(.85,.45,.6),'x',d*1.6);box(m,(-.55,3.42,-.42),(.70,.32,.06),'x',srgb('#e8ecf4'));lathe(m,[(-.35,.24),(.2,.30)],'x',srgb('#a08a5c'),seg=8);return static(m)
@unico
def bastao(comp=9.): m=M();lathe(m,[(0,.15),(comp,.13)],'x','wood',seg=7);[lathe(m,[(y,.19),(y+.18,.19)],'x',srgb('#a08a5c'),seg=7) for y in np.linspace(.2,comp-.4,5)];return static(m)
def camera_b(P,topo,comp=9.,giro=0.,incl=0.,luz=.55):
    """a maquina na ponta do bastao; P: pe do bastao, topo: a ponta"""
    P,topo=V(*P),V(*topo);d=topo-P;d/=np.linalg.norm(d);R=align(V(0,1,0),d);Rc=R@rot('y',giro)@rot('x',incl);m=M();m.quad(V(-.81,.58,.51),V(.81,.58,.51),V(.81,2.92,.51),V(-.81,2.92,.51),srgb('#8fa4d8'),'x',v=0);return J_(put(bastao(comp),topo-d*comp,R=R),put(J_(camera_foto(),lum(static(m),luz)),topo,R=Rc))
def tela_foto(t,z,k):
    eye=mix((8.0,16.5,8.0),(5.6,12.6,5.4),z);q,F=outro_lado(t,eye,k);return tela(q,eye,mix((.4,5.4,-8),(.4,6.4,-7.6),z),mix(54,48,z),'varanda_noite',F,t=t,ext=20,cen=(0,4,-8))
def s_modo_foto(u,D,t):
    e=em_('modo-foto');c1=e('só')-.10;c2=e('foto',fim=True)+.06;c3=e('tinha',1)-.10;fl=e('foto')+.04
    if u<c1:   # sacode a macaneta de costas para ela, sem nenhuma surpresa
        s=max(0,math.sin(min(1,max(0,(u-.05)/.62))*math.pi));tr=s*math.sin(u*52);o=V(4.35,0,2.55);p=idle(t,spine=(2,-6*s,2*tr),head=(4,14-10*rampa(u,.5,.8),2*tr));h=no_tronco(p,(PUX+.02+.05*tr,5.75,1.02+.07*tr),o,-16);q,W=dk(p,expr('ironico',pal=.42,ox=-.12*(1-rampa(u,.5,.8))),tuple(o),-16,t,wind=.2,hand=(('R',h),),maos={'R':'segurar'},pulso={'R':((-.55,.1,-.8),(-.45,0,-.9))});k=ri(u,e('claro')+.02);z=sm(u/c1)
        return tela(J_(beco(t),porta_(0,1.1*k,t,.9*k,.8*s),q),(-1.0+.5*z,6.3,20.8-1.1*z),(2.35,5.7,1.6),43,'viela',[*luz_beco(t),*luz_p(1.3*k,t),(3,7,12,.75,.55,.42,9)],t=t,ext=18,cen=(1,5,4),luz=[chao_luz(k)])
    if u<c2:   # a ideia: puxa a maquina para a frente e bate uma foto
        x=u-c1;so_=1-livre(x/.32);f=max(0,1-abs(u-fl-.03)/.10);o=V(-1.3,0,9.0);p=idle(t,spine=(-3,0,-2),head=(-3,9,-5+2*math.sin(t*3)));q,W=dk(p,expr('confiante',sorr=.95,palR=1. if x>.55 else .2),tuple(o),4,t,wind=.25,hand=(('L',(2.45,5.35,1.55)),('R',(-1.55,4.35,1.15))),maos={'L':'punho','R':'solta'},pulso={'L':cabo('L',(.05,1,.02),(-.4,0,1))})
        b=palma(W,'L',.17)[0];d=V(.04+.02*math.sin(t*2.6),1,.02);d/=np.linalg.norm(d);to=b+d*(1.5-3.4*so_);z=sm(x/(c2-c1));eye=(-1.6+.6*z,6.9,27.0-1.6*z);return tela(J_(beco(t),porta_(0,1.1,t),q,camera_b(to-d*6,to,6.0,180-10,0),burst(to+V(-.5,3.4,.5),u-fl,16,'#ffffff',4,9,.12,.35)),eye,(.35,6.7,6),41,'viela',[*luz_beco(t),*luz_p(1.3,t),(1,8,17,.80+5*f,.60+5*f,.46+5*f,10+8*f)],t=t,ext=18,cen=(0,6,6),luz=[chao_luz(.8)])
    if u<c3:   # por cima do muro
        x=u-c2;z=.88*rampa(x,0,.95)+.12*min(1,x/(c3-c2));sb=rampa(x,.05,1.05);o=V(.6,4.6,3.6);p=idle(t,spine=(-6,0,0),head=(-26,-8,0),footL=(16,0,0),footR=(16,0,0),bob=.12);bal=.10*math.sin(t*2.3);yh=mix(5.2,7.7,sb);q,W=dk(p,None,tuple(o),196,t,wind=.3,hand=(('R',(-2.35,yh,.85)),('L',(1.95,4.6,.9))),maos={'R':'punho','L':'aberta'},pulso={'R':cabo('R',(0,1,.03),(.3,0,1))})
        b=palma(W,'R',.17)[0];to=b+V(bal,mix(3.6,6.2,sb),-.3);a=to-(to-b)/np.linalg.norm(to-b)*9;m=M();caixote(m,(.4,0,3.5),2.5,6);caixote(m,(.8,2.5,3.6),2.1,-9);caixote(m,(-2.3,0,4.2),2.2,20);gl=.55+.45*sb
        F=[*luz_beco(t),(1.0,19,-2.5,.55*gl,.60*gl,1.1*gl,9),*luz_p(.9,t),(4,9,12,.55,.46,.44,12)];eye=mix((6.0,7.5,27.0),(4.4,16.5,23.5),z);return tela(J_(beco(t,17.2),porta_(0,1.,t),static(m),q,camera_b(a,to,9.,0,-24*sb),estrelas(.7,3,300),motes(t,24,(0,20,-3),(12,7,5),5,'#ffd98a',.09,1.2)),eye,mix((.4,8.6,3),(.6,14.6,1),z),44,'viela',F,t=t,ext=20,cen=(0,9,4))
    x=u-c3;c4=e('lá')-.05;kb=rampa(u,e('coisa')-.1,e('brilhando')+.12);an=.05*math.sin(t*2.1)
    if u<c4: z=sm(x/(c4-c3));vis=put(quadro_tv(lambda:tela_foto(t,z,kb),1.62,2.34,360,520),(0,1.75,.53));return tela(J_(camera_foto(),vis,put(muralha(0,-20,20,3),(0,-4.6,-6))),V(.05+an,1.78+.03*math.sin(t*1.7),5.15-.55*z),V(0,1.75,0),36,'viela',[(1.5,3.5,4,.7,.55,.45,8)],t=t,ext=8,cen=(0,1,0),v=.30)   # a telinha
    y=(u-c4)/(D-c4);k=1+.18*math.sin(t*9);q,W=dk(idle(t,head=(-4,0,4*math.sin(t*2)),spine=(-3,0,0)),expr('surpreso',sorr=1.,ab=.30,pal=0),(0,0,0),6,t);R,b=W['head'];eye=V(1.2-.5*y,8.6,11.2-1.6*y);L=[q]   # e o mesmo brilho nos olhos dele
    for s in(-1,1): P_=R@(V(s*.47+.02,8.10-6.95,1.02)*1.14+V(0,6.95,0))+b;L.append(brilhinho(P_+(eye-P_)*.035,rampa(y,0,.18)*k,eye,.36,'#fff0c0',10+t*30))
    return tela(J_(*L,motes(t,30,(0,8,1),(9,10,5),7,'#ffd98a',.05,1.2)),eye,(.0,8.4,0),40,'viela',[(1.5,8.2,6.5,1.7*k,1.1*k,.45*k,9)],t=t,ext=8,cen=(0,7,0))
# ---- 5. a fila
FILA=(('aba','cacador'),('mulher','mago'),('jovem','ladino'),('velho','sacerdote'),('ferreiro','guerreiro'),('moca','paladino'),('loiro','novato'),('touca','xama'))
@unico
def colher_():
    """colher de pau: o cabo na origem, a concha em cima"""
    m=M();c=srgb('#b98a54');lathe(m,[(-1.3,.16),(2.1,.13)],'x',c,seg=6);lathe(m,[(1.9,.16),(2.4,.62),(3.1,.78),(3.7,.50),(3.9,.08)],'x',c*1.1,seg=9,sz=.42);return static(m)
@unico
def elmo_(i):
    """capacete vazio, de quem ja perdeu a luta"""
    m=M();c=srgb(('#7c7f88','#8a6a48','#6a7a86','#9a7440','#5f5a68')[i%5]);lathe(m,[(-.9,1.0),(.2,1.12),(.85,.85),(1.2,.15)],'x',c,seg=8);box(m,(0,.0,1.02),(1.3,.20,.22),'x',srgb('#141218'));box(m,(0,-.15,1.03),(.18,1.2,.26),'x',c*1.3)
    if i%3==0: [spike(m,(s*.9,.6,0),(s*1.9,1.7,.2),.28,'x',srgb('#d8c9a6'),5,1) for s in(-1,1)]
    if i%3==1: spike(m,(0,1.0,-.2),(0,2.3,-1.0),.34,'x',srgb('#a3262a'),4,.4)
    return static(m)
@unico
def pilha_e(n=30):
    """monte de capacetes em cima de um pano"""
    r=don.rng;L=[slab((0,.10,0),(8.4,.18,7.0),'#6b3a30',0)];
    for i in range(n): y=(i/n)**1.25*5.6;R_=3.5*(1-(i/n)**.9)+.3;a=i*2.4;L.append(put(elmo_(i),(R_*math.sin(a),y+.95,R_*.85*math.cos(a)),R=eul(*r.uniform(-50,50,3)+V(0,r.uniform(0,360),0)),s=1.12))
    return join(*L)
@unico
def folha_seca(): m=M();c=srgb('#c07a34');[m.tri(V(0,0,0),V(s*.5,.7,.12),V(0,1.5,0),c*(1 if s>0 else .8),'x') for s in(-1,1)];[m.tri(V(0,1.5,0),V(s*.5,.7,.12),V(0,0,0),c*(1 if s>0 else .8),'x') for s in(-1,1)];box(m,(0,-.2,0),(.06,.5,.06),'x',c*.6);return static(m)
ARMAS=((None,8.0),(1,4.9),(2,7.3),(3,5.2))
def s_fila(u,D,t):
    from povo import machado
    e=em_('fila');c1=e('um')-.08;c2=e('bateram')-.10;c3=e('teve')-.10;c4=e('pra',fim=True)+.02
    if u<c1:   # a multidao invade o beco. A camera e a porta
        x=u;L=[viela_()]
        for i,(n,tr) in enumerate(FILA+FILA[:1]):
            lin=i//3;X=(-3.9,3.9,.1)[i%3]+.3*math.sin(i*2.7);Z=9.0+5.0*lin+(2.5 if i%3==2 else 0);h=-.25+.05*i;c=1.35;w=rampa(x,h+c-.15,h+c+.10);z0=Z+15*c*(1-min(1,max(0,(x-h)/c)))
            po=pm(corre(x*14+i,1.),faz(('conversa','acena','ri')[i%3],n,t,i),w);q,_=aventureiro(n,tr,po,('feliz','curioso','surpreso')[i%3],(X,0,z0),180,t,1.,i,voz=.4*(i%2)*abs(math.sin(t*9)));L.append(q)
        su=rampa(x,.42,.62);p=pm(idle(t,head=(6,0,0)),dict(idle(t),head=(-6,0,0),spine=(-6,0,0),armL=(-128,0,-16),armR=(-128,0,16),foreL=(-70,0,0),foreR=(-70,0,0)),0);yaw=180-150*rampa(x,.30,.62)+150*rampa(x,1.15,1.45);q,_=dk(p,mixe(expr('sereno'),expr('surpreso' if x<1.2 else 'dor',pal=.0 if x<1.2 else .6),su),(-.9,.5*math.sin(rampa(x,.36,.66)*math.pi),5.1),yaw,t,wind=.4);L.append(q)
        return tela(J_(*L),(3.0-.8*x,9.0,-9.6-.2*x),(-.4,5.2,6),47,'viela',[*luz_beco(t),(-1,5,1,1.5,.95,.40,9),(0,10,16,.60,.46,.42,14),(0,9,27,.45,.38,.42,14)],t=t,ext=24,cen=(0,6,12))
    k=ri(u,c2-.42,*(e(*w)+.17 for w in AT),c4+1.15);Q=[beco(t,aberto=int(u>=c2))]
    if u<c2:   # o desfile: uma armadura por passo
        x=u-c1;n_=.40;TR=('guerreiro','mago','paladino','xama','cacador','ladino','sacerdote');i=min(6,int(x/n_));y=x-i*n_;fim=rampa(x,2.30,2.46);X=-6.6+3.55*min(x,2.35);po=pm(walk(x*math.pi/n_+.4,1.05,spine=(-5,0,0),head=(-4,-20,0)),faz('acena','jovem',t),0);po=pm(po,dict(vive('jovem',t),armL=(-60,0,62),armR=(-60,0,-62),foreL=(-20,0,0),foreR=(-20,0,0),head=(-14,0,0),spine=(-9,0,0)),fim);q,I_=aventureiro('jovem',TR[i],po,'confiante' if False else 'feliz',(X,0,5.4),90+70*fim,t,1.08);Q+=[q,bafo((X,5.4,5.6),y,14,i+2,(1.5,3.6,1.),.42,.34,'#e8dcc4',.8,.6),burst((X,6,6),y,14,'#ffd27a',i,9,.13,.4)]
        for j,n in enumerate(('moca','loiro')): a,_=aventureiro(n,('paladino','novato')[j],vive(n,t,j),'neutro',((-2.7,4.0)[j],-3.3,14.0),180+(14,-14)[j],t,1.,j);Q.append(a)
        z=x/(c2-c1);return tela(J_(*Q,porta_(0,1.1*k,t,.9*k)),(1.2-1.4*z,8.6,29.5-1.6*z),(-.2+.4*z,5.6,2),43,'viela',[*luz_beco(t),*luz_p(1.4*k,t),(X+1,9,11,1.0,.76,.52,10)],t=t,ext=20,cen=(0,6,6),luz=[chao_luz(k)])
    if u<c3:   # espada, machado, lanca e colher
        hs=[e(*w) for w in AT];i=sum(u>=h+.30 for h in hs[:3]);x=u-hs[i];ar,Z=ARMAS[i];a=rampa(x,-.30,-.10) if x<-.10 else 1-(min(1,(x+.10)/.10))**2;b=0 if x<-.10 else (min(1,(x+.10)/.10))**2;rc=max(0,1-abs(x-.09)/.09)*(x>0)
        o=V(-.2,0,Z-.5*b);p=dict(idle(t),spine=(4+9*b-6*a,-20*b+30*a,0),head=(-6*b,14*b-24*a,0),thighL=(-26*b-6,0,6),shinL=(24*b+6,0,0),thighR=(18*b,0,-6),shinR=(14*b,0,0),bob=-.2*b)
        ma=mix(mix((-1.9,4.8,.9),(-2.25,5.6,-.55),a),(-.75,5.5,1.95-.25*rc),b);ei=mix(mix((-.5,.7,.6),(-.62,.75,-.35),a),(.10,.16+.25*rc,.98),b)
        if i==2: ma=mix(mix((-1.7,4.7,.8),(-1.95,4.9,-.7),a),(-1.05,5.2,1.9-.25*rc),b);ei=(.10,.10,1)
        arma={None:None,1:machado()[0],2:lanca(),3:(colher_(),1.15)}[ar];f=expr(('determinado','bravo','bravo','dor')[i],pal=(.3,.3,.3,.7)[i],ab=.35*b);q,W,_=dk_arma(p,f,o,180,t,ma,ei,(.2,-.3,1) if i!=2 else (.5,.1,.3),arma,esq=mix((1.8,4.3,.9),(1.9,4.9,1.4),b),fala=False,wind=.4)
        al=V(-.9,6.0+.3*(i%2),.45);Q+=[q,burst(al,x,18,'#ffd9a0',i+3,11,.13,.35)];z=(u-c2)/(c3-c2)
        for j,(n,tr) in enumerate((FILA[4],FILA[5],FILA[1])): a_,_=aventureiro(n,tr,faz('medo' if j==1 else 'conversa',n,t,j),'curioso',((-4.6,-3.4,-5.0)[j],0,(10.6,14.2,18.2)[j]),(140,150,150)[j],t,1.,j);Q.append(a_)
        return tela(J_(*Q,porta_(0,1.1*k,t,.9*k,.9*max(0,1-x/.18)*(x>0))),(16.8-.6*z,6.8,12.4-.6*z),(-.2,5.4,3.9),46,'viela',[*luz_beco(t),*luz_p(1.5*k,t),(5,8,12,.85,.62,.46,11)],t=t,ext=20,cen=(0,6,6),shake=.30*max(0,1-abs(x-.02)/.09),luz=[chao_luz(k)])
    x=u-c3   # os capacetes de todos os inimigos da fase
    if u<c4:
        z=x/(c4-c3);Z=19.5-3.2*x;ph=x*6.2;p=walk(ph,.72,spine=(27,0,0));p['head']=(-20,-6,3*math.sin(ph));q,I_=aventureiro('ferreiro','guerreiro',p,mixe(expr('dor',pal=.75),expr('determinado'),.5+.5*math.sin(ph)),(-1.5,0,Z),180,t,1.04,hand=(('R',(-1.0,5.75,1.35)),('L',(.55,4.75,1.60))),maos='punho',pulso={'R':((.75,.2,.5),(.3,.2,-1)),'L':((-.75,.2,.5),(-.3,.2,-1))})
        a=I_['g'](palma(I_['W'],'R',.15)[0]);b=V(.4,1.0,Z+4.0);om=I_['g'](I_['W']['spine'][0]@V(-.95,6.85,-.2)+I_['W']['spine'][1]);m=M();[osso(m,p0,p1,.12,.12,srgb('#c9a56a'),5) for p0,p1 in((I_['g'](palma(I_['W'],'L',.15)[0]),a),(a,om),(om,b))]
        Q=[q,static(m),put(pilha_e(),(1.3,.05*abs(math.sin(ph)),Z+8.6),0,1.42),poeirao((.8,.05,Z+4.5),(x%.9),14,3,.28,.9,'#8a7f8a',.5)]
        return tela(J_(beco(t,mur=False),*Q),(-4.6+.8*z,10.6,-4.4+1.2*z),(.4,4.9,Z*.55+4),50,'viela',[*luz_beco(t),(0,6,3,1.4,.95,.45,11),(1,11,Z+3,.75,.56,.46,12)],t=t,ext=26,cen=(0,6,12))
    x=u-c4;r_=rampa(x,.10,.55);p=pm(vive('ferreiro',t),dict(vive('ferreiro',t),spine=(52,0,0),head=(16,0,0),armR=(-18,0,-62),foreR=(-10,0,0),armL=(-64,0,-24),foreL=(-72,0,0),thighL=(-18,0,4),shinL=(26,0,0),thighR=(14,0,-4),bob=-.25),r_*(1-.55*rampa(x,1.35,1.7)));p['head']=tuple(V(*p['head'])+V(-46*rampa(x,1.25,1.5),0,0));q,_=aventureiro('ferreiro','guerreiro',p,'feliz' if x<1.25 else 'triste',(.4,0,6.4),180,t,1.04,1);Q+=[q,put(pilha_e(),(-.2,0,14.4),20,1.0)]
    pd=idle(t,head=(4,-20+34*rampa(x,1.3,1.5),0));q,_=dk(pd,expr('ironico',pal=.45) if x<1.3 else expr('dormindo'),(-4.0,0,8.6),100,t,wind=.2);Q.append(q);z=sm(x/(D-c4));return tela(J_(*Q,porta_(0,1.1*k,t,.9*k)),(17.4-1.0*z,7.4-.5*z,20.0-1.5*z),(-.1,5.2,5.4),44,'viela',[*luz_beco(t),*luz_p(1.5*k,t),(0,9,15,.85,.66,.50,12)],t=t,ext=20,cen=(0,6,6),luz=[chao_luz(k)])
AT=(('bateram',),('todas',),('armas',),('jogo',))
# ---- 6. silencio
def pisa(p,o,yaw):
    """a pose dobra as pernas; devolve o lugar em que a sola mais baixa fica no chao"""
    W=mats(p,tuple(o),yaw);return V(*o)-V(0,min((W['foot'+n][0]@V(s*.62,0,z)+W['foot'+n][1])[1] for n,s in(('L',1),('R',-1)) for z in(-.35,1.0)),0)
def s_silencio(u,D,t):
    k=.55+.10*math.sin(t*2);L=[beco(t),porta_(0,k,t,.5)];de=rampa(u,1.02,1.9);p=dict(idle(t*.4),spine=(3,0,0),head=(0,0,0));p=pm(p,dict(idle(t*.4),bob=0,thighL=(-112,0,8),thighR=(-100,0,-8),shinL=(128,0,0),shinR=(118,0,0),footL=(-16,0,0),footR=(-18,0,0),spine=(12,0,0),head=(16,0,4)),de);o=tuple(pisa(p,(-.4,0,2.05),58));h=no_tronco(p,(.55,6.6-2.9*de,.42),o,58)
    q,W=dk(p,expr('serio',ox=.0,pal=.30) if de<.2 else mixe(expr('serio'),expr('triste',pal=.5),de),o,58,t*.4,fala=False,wind=.05,hand=(('L',h),),maos={'L':'aberta','R':'solta'},pulso={'L':((-.05,1,.1),(1,0,.05))});L.append(q)
    for i,(n,tr,x,y) in enumerate((('jovem','ladino',4.1,-58),('velho','sacerdote',-4.0,60))):
        s='L' if y>0 else 'R';p=vive(n,t*.4,i,spine=(4,0,0),head=(0,0,0));a,_=aventureiro(n,tr,p,('serio','dormindo','medo')[i],(x,0,2.0+.1*i),y,t*.4,1.,i,hand=((s,((1 if s=='L' else -1)*1.75,5.9,.75)),),maos={s:'aberta'},pulso={s:((0,1,.1),(1 if s=='L' else -1,0,.05))});L.append(a)
    x=u/1.5;fo=put(folha_seca(),(7.5-15*x,7.4+1.1*math.sin(x*7)-2.0*x,7.0),R=eul(u*160,u*220,u*130),s=.75);L.append(fo);z=sm(u/D);return tela(J_(*L),(.2,6.9,25.0-1.4*z),(.0,5.9,1),43,'viela',[*luz_beco(t,.8),*luz_p(1.1*k,t),(1,9,13,.62,.52,.50,13)],t=t,ext=18,cen=(0,5,4),luz=[chao_luz(k)])
# ---- 7. por fora. O jogador de verdade aparece so em sombra: corpo escuro, sem rosto
def sombra(t,pose,o,yaw,s=1.,cor='#15131d',**k):
    """malha da sombra e I_ (W, g)"""
    from povo import morador
    q,I_=morador('vulto',pose,'neutro',tuple(o),yaw,t,s,**k);n=len(q[2]);return (q[0],np.tile(srgb(cor)*.95,(n,1)),np.zeros(n)),I_   # uma cor so: com o tom de cada peca, os olhos apareciam de leve
def escala_(ph,**k):
    """subindo pela parede, com maos e pes alternados"""
    s=math.sin(ph);d={'bob':.10*abs(math.cos(ph)),'spine':(4,-6*s,5*s),'head':(-24,5*s,0),'thighL':(-58-30*s,0,14),'thighR':(-58+30*s,0,-14),'shinL':(78+26*s,0,0),'shinR':(78-26*s,0,0),'footL':(-18,0,0),'footR':(-18,0,0)};d.update(k);h=(('L',(.95,7.35+.85*s,1.45)),('R',(-.95,7.35-.85*s,1.45)));return d,h
@unico
def lasca(i=0):
    """um pedaco solto de cenario, com o tampo em y=0"""
    r=np.random.default_rng(i+3);m=M();c=srgb(PEDRA_C)*r.uniform(.95,1.3);box(m,(0,-.45,0),(2.7,.9,2.0),'x',c);lathe(m,[(-1.7,.05),(-.85,1.0)],'x',c*.7,(r.uniform(-.3,.3),0,0),seg=6);return static(m)
def pedaco(i,o,nasce,some,R=None):
    """aparece com um solavanco (nasce 0..1) e some piscando (some 0..1)"""
    if nasce<=0 or some>=1: return None
    k=livre(nasce)*(1-some**2);g=max(1-nasce,some);q=put(lasca(i%5),V(*o)+V(.18*math.sin(i*7+some*40)*(some>0),0,0),i*23%30-15,k,R);return tint(q,'#8fd0ff',.75*g,1.3*g)
def onda_v(x0,o,x,n=4,cor='#a8dcff'):
    """a parede invisivel ondula: aneis de luz no plano x=x0, em volta de o=(y,z)"""
    if x<0 or x>1.6: return None
    m=M();c=srgb(cor)
    for i in range(n):
        y=x-.13*i
        if y<=0: continue
        r=7.2*(1-math.exp(-y*2.2));w=.17*math.exp(-y*1.9)*(1-.15*i)
        if w<.012: continue
        for j in range(30):
            a,b=2*math.pi*j/30,2*math.pi*(j+1)/30;f=lambda q,d:V(x0,o[0]+(r*(1+.018*math.sin(q*6+x*9))+d)*math.cos(q),o[1]+(r*(1+.018*math.sin(q*6+x*9))+d)*math.sin(q));m.quad(f(a,-w),f(b,-w),f(b,w),f(a,w),c,'x',v=0);m.quad(f(b,-w),f(a,-w),f(a,w),f(b,w),c,'x',v=0)
    return lum(static(m),1.7*math.exp(-x*1.5)) if len(m.t) else None
XV=3.3   # onde fica a parede invisivel na varanda
def s_escalada(u,D,t):
    e=em_('escalada-falha');c1=e('achou')-.08;c2=e('foi')-.08;c3=e('chegou')-.08;c4=e('e',2)-.05;c5=e('invisível')-.02;hit=e('cara')+.02
    if u<c1:   # contra a luz da porta: estala o pescoco, olha para o alto e pula na parede
        pu=e('apelou')-.02;x=u-pu;z=sm(u/c1);k=1.;L=[beco(t),porta_(0,1.25,t)]
        if x<0:
            po=faz('conversa','vulto',t,0);po=pm(po,dict(idle(t),head=(-30,0,0),spine=(-7,0,0)),rampa(u,.95,1.25));po=pm(po,dict(idle(t),bob=-.9,spine=(22,0,0),head=(-26,0,0),thighL=(-46,0,6),thighR=(-46,0,-6),shinL=(70,0,0),shinR=(70,0,0),armL=(44,0,14),armR=(44,0,-14)),rampa(x,-.30,-.04));q,_=sombra(t,po,(2.9,0,mix(6.4,4.6,rampa(u,.1,.9))),180+12*math.sin(u*2.2)*(1-rampa(u,.8,1.)),1.06)
        else: ph=x*11;p,h=escala_(ph);q,_=sombra(t,p,(4.4,.2+13*x-2*x*x,1.75),180,1.06,hand=h,maos='garra')
        L.append(q)
        for i,(n,tr) in enumerate((('touca','xama'),('aba','cacador'))):
            a,_=aventureiro(n,tr,faz('conversa' if x<0 else 'medo',n,t,i),'curioso' if x<0 else 'surpreso',((-2.5,-3.7)[i],0,(7.0,2.3)[i]),(115,95)[i],t,1.,i);a=(a[0],a[1],a[2]);L.append(a)
        return tela(J_(*L),(-3.0+.6*z,5.0,25.5-1.4*z),mix((.5,6.0,2),(1.7,10.4,1),rampa(x,-.05,.5)),45,'viela',[*luz_beco(t,.8),*luz_p(1.6,t),(3.5,5,2.2,1.5,.95,.38,7)],t=t,ext=20,cen=(0,6,4),luz=[chao_luz(1.)])
    if u<c2:   # sobe pelo lado de fora; os pedacos de cenario somem atras dele
        x=u-c1;Y=6.6*x;ph=x*8.4;p,h=escala_(ph);X=1.2;L=[put(muralha(0,-26,60,46,'#5d5668',31),(-14,-4,0)),put(contraforte(44,'#5d5668'),(-9.5,-4,0)),put(contraforte(44,'#5d5668'),(11.5,-4,0)),estrelas(.8,8,400)]
        for i in range(-2,18): y=1.65*i+.4;d=Y+4.8-y;L.append(pedaco(i,(X+(1.05 if i%2 else -1.05),y,.75),min(1,max(0,(d+3.4)/1.6)),min(1,max(0,(d-5.2)/1.8))))
        q,_=sombra(t,p,(X,Y,2.05),180,1.06,hand=h,maos='garra');L+=[q,burst((X+.6,Y+.5,1.2),x%.38,10,'#a8dcff',int(x/.38),5,.09,.36)];z=x/(c2-c1)
        return tela(J_(*L),(-9.6+3.0*z,Y+2.2,15.5),(1.0,Y+5.8,.4),46,'varanda_noite',[(X+4,Y+7,6,.75,.80,1.25,12),(X-6,Y+3,6,.95,.55,.32,12)],t=t,ext=20,cen=(0,Y+5,0))
    if u<c3:   # de longe: corre no vazio, em volta do castelo
        x=u-c2;z=x/(c3-c2);X=26-12.5*z;ph=x*15;q,_=sombra(t,corre(ph,1.),(X,1.4,-8.4),-90,1.35);L=[varanda_(),parede_v(),put(cavaleiro_c(),CAV,14),q,estrelas(.8,180,400)]
        for i in range(13): xx=33-2.5*i;d=X-xx;L.append(pedaco(i,(xx,1.35,-8.4),min(1,max(0,(d+7.5)/2.)),min(1,max(0,-(d+2.2)/2.4)) if d<-2.2 else 0,rot('y',180)))
        g=CAV+V(-.2,8,2.6);eye=V(17-2*z,9.5,-58);L.append(brilhinho(g+V(0,1,-4),.9+.1*math.sin(t*6),eye,3.2,'#ffe6a0',20+t*25));return tela(J_(*L),eye,(11.6,3.4,-4),47,'varanda_noite',[(X-1,9,-14,.8,.75,1.1,13),(*g,2.4,1.5,.5,13)],t=t,ext=36,cen=(12,2,-6))
    if u<c5:
        x=u-hit;L=[]
        X=rota([(c3,(11.5,0,0)),(e('ladinho')+.1,(6.9,0,0)),(e('brilho')+.25,(6.4,0,0)),(hit-.26,(6.9,0,0)),(hit,(4.45,0,0)),(c5+.5,(4.55,0,0))],u)[0];an=rampa(u,e('ladinho')-.05,e('ladinho')+.2);es=rampa(u,e('ladinho')+.2,e('brilho'))*(1-rampa(u,hit-.34,hit-.18));vo=rampa(u,hit-.26,hit-.05)
        p=pm(walk(u*10,1.),idle(t,spine=(10,0,0),head=(-6,0,0)),an);p=pm(p,corre(u*15,.9),rampa(u,hit-.30,hit-.2)*(x<0));kb=rampa(x,-.02,.05);p=pm(p,dict(idle(0),spine=(4,0,0),head=(-4,28,8),thighL=(-26,0,10),shinL=(40,0,0),thighR=(8,0,-10)),kb)
        h=[('R',tuple(mix(mix(V(-1.75,3.9,.5),(-1.35,6.6,2.15),es),(-1.75,6.9,1.05),kb))),('L',tuple(mix((1.75,3.9,.5),(1.7,7.5,1.05),kb)))];desce=.9*max(0,x-.35)**1.4
        q,I_=sombra(t,p,(X,1.0-desce,-7.0),-90,1.06,hand=h,maos={'R':'garra' if es>.3 and x<0 else 'aberta','L':'aberta'},pulso={'R':((0,1,.05),(0,0,1),max(.01,kb)),'L':((0,1,.05),(0,0,1),max(.01,kb))})
        if x>=0: q[0][...,0]=np.maximum(q[0][...,0],XV+.03+.02*(q[0][...,0]-XV))   # a cara amassa no vidro
        L+=[varanda_(True),put(cavaleiro_c(),CAV,14) if u<c4 else None,q,estrelas(.8,0,400),onda_v(XV,(7.6-desce,-7.0),x)]+[pedaco(i,(12.4-2.5*i,1.0,-7.0),1,1 if u>hit+.9+.1*i else 0) for i in range(4)]
        g=CAV+V(-.2,8,2.6)
        if u<c4: z=sm((u-c3)/(c4-c3));eye=V(5.4-.8*z,8.6,18.6-2.4*z);at=V(3.7-.4*z,6.0,-8)
        else: z=sm((u-c4)/(c5-c4));eye=V(-6.6+.8*z,8.8,4.6-.8*z);at=V(4.0,6.2-.4*desce,-7.2)
        f=math.exp(-max(0,x)*3.5)*(x>=0);L.append(brilhinho(g,.95+.15*math.sin(t*6),eye,1.9,'#ffe6a0',20+t*25) if u<c4 else None);L.append(motes(t,24,CAV+V(0,6,2),(7,11,6),4,'#ffd98a',.07,1.6))
        return tela(J_(*L),eye,at,46 if u<c4 else 44,'varanda_noite',[(*(g+V(0,0,1.6)),1.9,1.25,.45,9),(X-2.6,8,-4.6 if u>=c4 else -3.2,.8+2.2*f,1.0+2.6*f,1.5+3.4*f,8)],t=t,ext=20,cen=(1,4,-7),shake=.30*max(0,1-abs(x-.04)/.12))
    x=u-c5   # la embaixo, ele nao quer ver
    es=rampa(x,.30,.44)*(1-rampa(x,.60,.70));p=idle(t,spine=(-3,0,0),head=(4,0,-4));H=lambda s:(s*(.50+.42*es*(s<0)),7.78-.10*es*(s<0),1.72);q,W=dk(p,expr('dor',sorr=-.9,ab=.12) if es<.2 else expr('medo',oy=.12),(0,0,9.0),6,t,fala=False,wind=.25,hand=(('L',H(1)),('R',H(-1))),maos='aberta',pulso={'L':((-.42,1,.05),(0,.1,-1)),'R':((.42,1,.05),(0,.1,-1))})
    return tela(J_(beco(t),porta_(0,1.2*ri(x,-.05),t),q),(.8,7.4,24.0-1.2*x),(0,6.7,6),40,'viela',[*luz_beco(t),*luz_p(1.4*ri(x,-.05),t),(1.5,8,16.5,.95,.70,.50,9)],t=t,ext=18,cen=(0,6,5),luz=[chao_luz(1.)])
# ---- 8. o postal
G['patio']=limpo(.0055,'murada')
@unico
def cartao_():
    """cartao-postal em pe, de 9.6 x 13.4, com a ponta de baixo na origem e a frente para +z. A foto (8.6 x 7.6, centro em y=8.9) entra por fora"""
    m=M();c=srgb('#eadfc4');box(m,(0,6.7,-.12),(9.6,13.4,.22),'x',c);m.quad(V(-4.8,0,.01),V(4.8,0,.01),V(4.8,13.4,.01),V(-4.8,13.4,.01),c*1.04,'x',v=0);m.quad(V(-4.45,4.95,.03),V(4.45,4.95,.03),V(4.45,12.85,.03),V(-4.45,12.85,.03),srgb('#8e2a26'),'x',v=0)
    for y in(.45,): m.quad(V(-4.4,y,.03),V(4.4,y,.03),V(4.4,y+.10,.03),V(-4.4,y+.10,.03),srgb('#8e2a26'),'x',v=0)
    s=srgb('#b03a2c');m.quad(V(2.35,10.7,.42),V(4.55,10.7,.42),V(4.55,13.2,.42),V(2.35,13.2,.42),srgb('#f4ead0'),'x',v=0);m.quad(V(2.6,10.95,.44),V(4.3,10.95,.44),V(4.3,12.95,.44),V(2.6,12.95,.44),s,'x',v=0)   # selo com uma portinha
    o=srgb('#ffce6a');P_=[V(3.45+.5*math.cos(a),12.0+.6*math.sin(a),.46) for a in np.linspace(0,math.pi,9)];[m.tri(V(3.45,12.0,.46),P_[i],P_[i+1],o,'x') for i in range(8)];m.quad(V(2.95,11.15,.46),V(3.95,11.15,.46),V(3.95,12.0,.46),V(2.95,12.0,.46),o,'x',v=0)
    for r in(1.25,.95):   # carimbo
        for i in range(24): a,b=2*math.pi*i/24,2*math.pi*(i+1)/24;f=lambda q,d:V(1.9+(r+d)*math.cos(q),12.1+(r+d)*math.sin(q),.50);m.quad(f(a,0),f(a,.09),f(b,.09),f(b,0),srgb('#2a2230'),'x',v=0)
    return static(m)
FRASE=(('QUERIA',('queria',),-1.35,3.62),('QUE',('que',2),2.75,3.62),('VOCÊ',('você',),-2.70,2.28),('ESTIVESSE',('estivesse',),1.45,2.28),('AQUI',('aqui',),0,.78))
def postal_(t,quando=None,z=.7):
    """o cartao pronto. quando: segundos (na cena) para as palavras entrarem; None = todas"""
    L=[cartao_(),put(quadro_tv(lambda:tela_foto(2.+t*.15,z,1.),8.6,7.6,430,380),(0,8.9,.12))]
    for w,p,x,y in FRASE:
        k=1 if quando is None else min(1,max(0,(quando-em('postal',*p)+.05)/.10));h=1.02 if w!='AQUI' else 1.35
        if k>0: q=letras(w,h,.05,'#7a1c1e');f={'QUERIA':4.4,'QUE':2.5,'VOCÊ':3.2,'ESTIVESSE':4.6,'AQUI':4.4}[w]/np.ptp(q[0][...,0]);L.append(put(q,(x,y-h*f*.5+.2,.06),0,f*(1+.12*(1-k))))
    return J_(*L)
def s_postal(u,D,t):
    e=em_('postal');c1=e('postou')+.42;c2=e('queria')-.16;c3=e('que',3)-.10;h=e('postou')+.06;PC=V(1.7,-.5,3.2)
    fundo=[muralha(0),put(contraforte(),(-9.5,0,0)),put(contraforte(),(13,0,0)),calcada()]
    if u<c1:   # maos na cintura, olhando o nada. A sombra cresce, e o cartao finca no chao
        x=u-h;o=V(-4.1,1.1*math.sin(min(1,max(0,x)/.34)*math.pi)*(x>0),9.4);ol=rampa(u,.80,1.10);p=idle(t,head=(-4-34*ol*(1-rampa(x,0,.12)),14-10*math.sin(u*3)*(1-ol)+26*ol,4*math.sin(u*2.2)));p=pm(p,dict(idle(t),spine=(-12,-10,0),head=(-10,30,0),armL=(-40,0,46),armR=(-40,0,-46),foreL=(-50,0,0),foreR=(-50,0,0),thighL=(-20,0,8),thighR=(12,0,-8)),rampa(x,-.02,.10))
        q,_=dk(p,mixe(expr('ironico',pal=.3),expr('surpreso',ab=.35 if x>0 else .1),ol),tuple(o),14,t,wind=.3+(x>0)*.9,maos='aberta' if x>0 else None,hand=() if x>-.02 else (('L',(1.62,4.35,.62)),('R',(-1.62,4.35,.62))),pulso=None)
        ca=max(0,-x);ba=math.exp(-6*max(0,x))*math.sin(max(0,x)*34)*5;y=30*ca+18*ca*ca;C=put(postal_(t,0),PC+V(4*ca,y,-3*ca),-10+ca*200*(ca>.0),1,None) if x<.0 else put(xf(postal_(t,0),rot('x',ba-4)),PC,-10);sh=slab((PC[0],.06,PC[2]+.4),(9.6*(.35+.65*min(1,u/h)),.03,4.4*min(1,u/h)+.3),'#1d1722',0) if x<0 else None
        z=sm(u/c1);return tela(J_(*fundo,C,sh,q,poeirao(PC+V(0,.55,.6),x,26,4,.42,1.0,'#a89a90',.5)),(-2.3+.5*z,5.4,33.4-1.0*z),mix((-1.0,7.4,3),(-.7,7.2,3),z),46,'patio',[(-6,9,15,.9,.62,.42,14),(6,9,12,.5,.40,.36,14)],t=t,ext=20,cen=(0,6,5),shake=.55*max(0,1-abs(x-.05)/.16))
    k_=rampa(u,c3,c3+.02)
    if u<c3:   # a foto; depois a frase, palavra por palavra
        b=u>=c2;x=u-(c2 if b else c1);z=sm(x/((c3-c2) if b else (c2-c1)))   # so o cartao: ele fica fora do quadro
        g=PC+rot('y',-10)@V(0,8.9,1.2);eye,at=((mix((-1.0,8.8,25.6),(1.0,9.3,21.6),z)),mix((1.5,7.7,3),(2.1,8.4,3),z)) if not b else (mix((1.1,4.6,27.8),(1.4,4.8,26.6),z),mix((1.6,3.4,3),(1.7,3.4,3),z))
        return tela(J_(*fundo,put(xf(postal_(t,u if b else 0,.3+.7*rampa(u,c1,c2)),rot('x',-4)),PC,-10),brilhinho(g+V(-.3,1.0,.3),.75+.2*math.sin(t*6),eye,.9,'#ffe6a0',20+t*25) if not b else None),eye,at,44,'patio',[(-5,9,15,.85,.62,.45,13),(4,8,11,1.0,.74,.52,11)],t=t,ext=18,cen=(0,6,4))
    x=u-c3;s=math.sin(x*21);o=V(-2.9,0,9.6);p=idle(t,spine=(-9+3*s,0,0),head=(-24+4*s,0,-9+3*s),thighL=(-10,0,6),thighR=(10,0,-6))   # o punho para o ceu
    q,_=dk(p,expr('bravo',ab=.65,sorr=-.8),tuple(o),14,t,wind=.5,hand=(('R',(-1.95,6.95+.28*s,2.10)),('L',(1.75,4.2,.7))),maos='punho',pulso={'R':((0,1,.15),(.2,0,1))});z=x/(D-c3)
    return tela(J_(*fundo,put(xf(postal_(t),rot('x',-4)),PC,-10),q),(-4.6,14.6+.6*z,22.8-1.4*z),(-2.2,6.2,8.0),42,'patio',[(-5,13,16,1.0,.72,.50,13),(3,8,13,.55,.42,.38,12)],t=t,ext=18,cen=(0,5,6))
# ---- 9. a moedinha de barro
BARRO_M='#b06a44'
@unico
def moeda_b(mord=0):
    """moeda de barro em pe, raio 1, frente para +z: borda, uma torre em relevo e o vao de uma portinha. mord=1: falta um pedaco"""
    r=don.rng;m=M();c=srgb(BARRO_M);n=22;R=lambda a:(1.-(.34*max(0,1-abs((a-1.2+math.pi)%(2*math.pi)-math.pi)/.62)**.5 if mord else 0))*(1+.012*math.sin(a*7))
    A=[2*math.pi*i/n for i in range(n+1)]
    for a,b in zip(A,A[1:]):
        f=lambda q,k,z:V(R(q)*k*math.cos(q),R(q)*k*math.sin(q),z);v=r.uniform(.9,1.1)
        m.quad(f(a,1,-.13),f(a,1,.13),f(b,1,.13),f(b,1,-.13),c*.82*v,'x');m.quad(f(a,1,.13),f(a,.84,.13),f(b,.84,.13),f(b,1,.13),c*1.15*v,'x');m.quad(f(a,.84,.13),f(a,.80,.06),f(b,.80,.06),f(b,.84,.13),c*.6,'x');m.tri(V(0,0,.06),f(a,.80,.06),f(b,.80,.06),c*.86*v,'x')
        m.quad(f(b,1,-.13),f(b,.0,-.13),f(a,.0,-.13),f(a,1,-.13),c*.85*v,'x')
    k=c*1.22;box(m,(0,-.12,.09),(.74,.86,.10),'x',k);[box(m,(x,.40,.09),(.17,.22,.10),'x',k) for x in(-.28,0,.28)];d=srgb('#5a2f1c');m.quad(V(-.17,-.55,.145),V(.17,-.55,.145),V(.17,-.12,.145),V(-.17,-.12,.145),d,'x',v=0);[m.tri(V(0,-.12,.145),V(.17*math.cos(a),-.12+.2*math.sin(a),.145),V(.17*math.cos(b),-.12+.2*math.sin(b),.145),d,'x') for a,b in zip(np.linspace(0,math.pi,6),np.linspace(0,math.pi,6)[1:])]
    return static(m)
def pote_(o,s=1.): return put(_pote_em_pe(),o,0,s)
@unico
def _pote_em_pe():
    from duelo import pote
    q=pote();return (q[0]@rot('x',180).T+V(0,3.3,0),q[1],q[2])
@unico
def migalhas(n=16,seed=2):
    r=np.random.default_rng(seed);m=M()
    for i in range(n): elipsoide(m,r.uniform(-1,1,3)*V(.25,.1,.2),r.uniform(.04,.11,3),'x',srgb(BARRO_M)*r.uniform(.7,1.2),3,5)
    return static(m)
def s_moeda(u,D,t):
    e=em_('moeda');c1=e('acha')-.12;c2=e('não')-.10;c3=e('só')-.10;c4=e('igualzinho')-.08;h=e('quebra')+.12;PZ=8.2
    if u<c1:   # rola, e o pote nao tem culpa
        x=u-h;L=[beco(t,mur=True),porta_(0,.9,t,.8),pote_((3.9,0,5.2),1.0),pote_((-4.0,0,6.4),.9)];ce=(1.0,0,PZ);cc,ci=cacos_();L.append(desmonta(put(cc,ce,0,1.05),x,5,1.5,0,(3.2,1.,.8),ix=ci) if x>0 else pote_(ce,1.05))
        if u<h+.10:
            k=rampa(u,.22,h+.10)*.4+.6*min(1,max(0,(u-.22)/(h-.12)));X=-3.2+2.7*k;g=360*1.35*k;p,o=no_ar({'bob':0,'spine':(44,0,0),'head':(34,0,0),'thighL':(-112,0,6),'thighR':(-104,0,-6),'shinL':(118,0,0),'shinR':(112,0,0),'armL':(-54,0,14),'armR':(-54,0,-14),'foreL':(-84,0,0),'foreR':(-84,0,0)},(X,3.5+.7*math.sin(k*math.pi),PZ),(g,0,0),90);en=rampa(u,.16,.42);p=pm(dict(idle(t),root=(0,0,0)),p,en);o=mix((X,0,PZ),o,en);o=V(o[0],max(o[1],pisa(p,o,90)[1]),o[2]) if k<.16 else o;q,_=dk(p,expr('determinado'),tuple(o),90,t,fala=False,wind=.3,sem=('sword',) if en>.3 else ());q=put(q,(0,max(0,-float(q[0][...,1].min())),0));L.append(q)   # rola por cima do chao, sem o chapeu afundar
        else:   # para sentado no meio dos cacos, com um deles no chapeu
            y=u-h-.10;su=rampa(y,.32,.55);X=-.5+1.5*livre(y/.3);p=no_chao(t,spine=(8-6*su,0,0),head=(20*(1-su)-4,30*su,0));q,W=dk(p,mixe(expr('dor',pal=.8),expr('surpreso',ox=.12,oy=-.05,ab=.1),su),(X,.05,PZ),mix(60,16,livre(y/.35)),t,fala=False,wind=.3,hand=(('L',(1.95,4.55,-.55)),('R',(-1.95,4.55,-.55))),maos='aberta');L+=[q,no_chapeu(W,1.22,(6,20,9),put(caco_(),(0,0,0),0,1.0))]
            mx=max(0,y-.18);L.append(put(moeda_b(),(X+2.6+3.0*mx,.62+1.6*abs(math.sin(min(1,mx/.5)*math.pi)),PZ+2.4+.9*mx),R=rot('y',100)@rot('z',-300*mx),s=.62) if mx>0 else None)
        L+=[poeirao((1.0,.2,PZ),x,20,6,.34,.9,'#b08a70',.5),burst((1.0,2,PZ),x,26,'#c9825a',5,12,.14,.5)];z=sm(u/c1);return tela(J_(*L),(-1.0+1.0*z,6.6,29.6-3.6*z),(-.5+1.0*z,4.4-.4*z,6.5),44,'viela',[*luz_beco(t),*luz_p(1.1,t),(2,8,15,1.0,.74,.52,12)],t=t,ext=18,cen=(0,4,7),shake=.28*max(0,1-abs(x-.04)/.12),luz=[chao_luz(.7)])
    if u<c2:   # em close, rolando pelo chao ate tombar
        x=u-c1;to=e('barro')-.06;k=min(1,x/(to-c1));X=-6.5+6.4*livre(k*.9)/livre(.9);cai=min(1,max(0,(u-to+.22)/.26))**2;y=u-to-.04;ba=math.exp(-7*max(0,y))*abs(math.sin(max(0,y)*26))*14*(y>0);bam=9*math.sin(x*9)*k*(1-cai);R=rot('y',-24*k)@rot('x',-(90*cai-ba)+bam*(1-cai))@rot('z',-math.degrees(X+6.5))
        L=[calcada(24,-24,20,'#5a505c',9),put(moeda_b(),(X,mix(1.0,.15,cai)+.02,0),R=R),*[put(caco_(),(a,.12,b),g,s) for a,b,g,s in((-3.6,-2.4,20,.8),(3.0,-3.4,110,1.),(4.4,1.2,200,.6),(-5,1.6,60,.55))],pote_((6.5,0,-8.5),1.9),pote_((-7.5,0,-10),2.2),poeirao((X,.05,0),y,14,3,.10,.6,'#b89a84',.4)]
        z=sm(x/(c2-c1));eye=(X*.55+.6,mix(1.5,4.4,cai),7.6-.6*z);return tela(J_(*L),eye,(X*.72+.1,mix(1.15,.35,cai),0),42,'viela',[(-3,5,4,1.5,1.0,.62,10),(4,4,-3,.7,.55,.75,9)],t=t,ext=10,cen=(0,1,0),v=.5)
    if u<c3:   # morde para conferir. Ela esfarela
        x=u-e('valia')-.10;mo=rampa(x,-.28,-.06);ca=rampa(x,.10,.35);cu=rampa(u,e('nada')-.05,e('nada')+.12);p=idle(t,spine=(2-8*cu,0,0),head=(-6*mo*(1-ca)+16*cu,-6,3*math.sin(t*3)));hm=mix(mix((-1.15,6.15,2.0),(-.92,6.80,1.98),mo),(-1.05,6.3,2.05),ca)
        fa=expr('confiante',ab=.85*rampa(x,-.25,-.10)) if x<.02 else mixe(expr('dor',ab=.15,sorr=-.9,pal=.85),expr('triste',ab=.35,baixo=.2),cu);q,W=dk(p,fa,(0,0,9),8,t,fala=False,wind=.2,hand=(('R',tuple(hm)),),maos={'R':'pinca'},pulso={'R':((.45,.75,.45),(.75,-.45,.0))})
        c,B=palma(W,'R',.14,.52);A=W['spine'][0];L=[beco(t),porta_(0,.9,t,.8),q,put(moeda_b(int(x>.0)),c+A@V(.10,.34,.06),s=.46,R=A@rot('y',18)@rot('z',-60))];b=W['head'][0]@V(-.05,.28,1.35)+W['head'][1]+W['head'][0]@V(0,6.95,0)
        if x>0: L.append((lambda q:(np.maximum(q[0],-99),q[1],q[2]))(put(migalhas(),b+V(.0,.2-6*x*x,.25+.5*x),x*200,1+x)))
        if cu>0: w=u-e('nada')+.02;L+=[burst(b+V(0,.1,.2),w,16,'#a8623e',7,4.5,.10,.5)]
        z=sm((u-c2)/(c3-c2));return tela(J_(*L),(-1.5+.4*z,7.8,20.0-1.0*z),(-.15,6.9,8.5),38,'viela',[*luz_beco(t),(2,9,15,1.15,.85,.60,9)],t=t,ext=12,cen=(0,6,8))
    pu=.5+.5*math.sin((u-e('ela'))*5.2);g=rampa(u,e('ela'),e('também')+.3)   # o mesmo pulso para a moeda e para a porta
    if u<c4:   # congela. Olha a moeda, depois olha para tras
        vi=rampa(u,e('jogo')-.10,e('antigo')+.10);p=idle(t*.4,spine=(3-2*vi,-26*vi,0),head=(8-8*vi,-4-50*vi,3*(1-vi)));q,W=dk(p,mixe(expr('curioso',oy=.10),expr('surpreso',ab=.18,ox=-.12*vi),rampa(u,e('também'),e('existia')+.2)),(0,0,11.0),22,t,wind=.15,hand=(('R',(-.80,6.35,2.05)),),maos={'R':'pinca'},pulso={'R':((.35,.80,.45),(.75,-.45,.0))})
        c,B=palma(W,'R',.14,.52);A=W['spine'][0];mc=c+A@V(.10,.36,.06);k=g*(.25+.55*pu);z=sm((u-c3)/(c4-c3));return tela(J_(beco(t),porta_(0,.35+.85*pu*g+.3,t,.3+.8*pu),q,tint(put(moeda_b(1),mc,s=.52,R=A@rot('y',10)),'#ffc45a',.45*k,.55*k)),(-2.5+1.0*z,7.7,24.4-1.6*z),(-.1,6.7,8.5),41,'viela',[*luz_beco(t,.8),*luz_p(.5+.9*pu,t),(*(mc+V(0,.2,.9)),1.6*k,1.0*k,.36*k,4),(2.4,9,17,.95,.72,.55,9)],t=t,ext=14,cen=(0,6,8),luz=[chao_luz(.4+.6*pu)])
    x=u-c4;z=sm(x/(D-c4));k=.30+.70*pu;p=idle(t*.4,spine=(-2,8,0),head=(-4,14,0));q,W=dk(p,None,(-4.6,0,11.6),180,t,wind=.12,sem=('sword',),hand=(('L',(1.75,3.9,.5)),('R',(-3.05,6.8,.9))),maos={'R':'pinca','L':'solta'},pulso={'R':((-.35,1,.12),(.95,.35,.1))})   # as duas lado a lado
    c,B=palma(W,'R',.14,.52);mc=c+V(.16,.72,.05);return tela(J_(beco(t),porta_(0,.25+1.05*k,t,.15+.95*k),q,tint(put(moeda_b(1),mc+V(.1,.12,0),s=1.12),'#ffc45a',.50*k,.75*k)),(2.2-.3*z,7.9,28.4-1.6*z),(-2.95,6.9,0),42,'viela',[*luz_beco(t,.7),*luz_p(.3+1.3*k,t),(*(mc+V(.2,0,1.3)),2.2*k,1.35*k,.45*k,5),(-1,10,20,.55,.45,.45,12)],t=t,ext=18,cen=(-1,6,7),luz=[chao_luz(k)])
@unico
def cacos_():
    """o pote com avesso, e a que caco pertence cada triangulo"""
    q=_pote_em_pe();c=q[0].mean(1);n=np.cross(q[0][:,1]-q[0][:,0],q[0][:,2]-q[0][:,0]);n/=np.maximum(1e-6,np.linalg.norm(n,axis=1))[:,None];T=q[0];a=np.arctan2(c[:,0],c[:,2])+.35*np.sin(c[:,1]*2.3);k=(np.floor(c[:,1]/.85).astype(int)*20+np.floor((a+4)/1.05).astype(int));i=np.unique(k,return_inverse=True)[1].ravel();return (np.concatenate([T,T[:,::-1]-n[:,None]*.12]),np.concatenate([q[1],q[1]*.55]),np.zeros(2*len(T))),np.concatenate([i,i])
@unico
def caco_(): m=M();c=srgb('#a8623e');P_=[V(-.6,0,-.3),V(.1,.12,-.55),V(.65,.05,.1),V(.05,.16,.55)];Q_=[p-V(0,.16,0) for p in P_];m.quad(*P_,c*1.1,'x');m.quad(*P_[::-1],c*1.1,'x');m.quad(*Q_,c*.6,'x');m.quad(*Q_[::-1],c*.6,'x');[m.quad(Q_[i],Q_[(i+1)%4],P_[(i+1)%4],P_[i],c*.8,'x') for i in range(4)];[m.quad(P_[i],P_[(i+1)%4],Q_[(i+1)%4],Q_[i],c*.8,'x') for i in range(4)];return static(m)
# ---- 10. as setenta e nove moedas
@unico
def _bau_c():
    """corpo do bau velho, 7 x 3.6 x 4.4, no chao, com um vao de portinha na frente (1.5 x 2.5)"""
    m=M();w,f=srgb('#6a4028'),srgb('#8a6a3a');r=don.rng
    for i in range(4):
        y=.45+.9*i
        for a,b in(((-3.5,-.95),(.95,3.5)) if i<3 else ((-3.5,3.5),)): box(m,((a+b)/2,y,2.1),(b-a,.86,.26),'x',w*r.uniform(.8,1.15))
        box(m,(0,y,-2.1),(7,.86,.26),'x',w*r.uniform(.8,1.1));[box(m,(s*3.4,y,0),(.26,.86,4.1),'x',w*r.uniform(.8,1.1)) for s in(-1,1)]
    box(m,(0,.1,0),(6.9,.2,4.3),'x',w*.5)
    for x in(-3.3,-1.35,1.35,3.3): box(m,(x,1.8,2.14),(.42,3.7,.30),'x',f)
    for y in(.25,3.45): box(m,(0,y,2.14),(7.1,.40,.32),'x',f) if y>1 else [box(m,(s*2.25,y,2.14),(2.6,.40,.32),'x',f) for s in(-1,1)]
    m.quad(V(-.95,.2,1.9),V(.95,.2,1.9),V(.95,2.8,1.9),V(-.95,2.8,1.9),srgb('#2a1710'),'x',v=0);return static(m)
@unico
def _bau_t():
    """tampa abaulada: a dobradica na origem, a tampa para +z"""
    m=M();w,f=srgb('#6a4028'),srgb('#8a6a3a');A=np.linspace(0,math.pi,8);g=lambda a,k=1.:V(0,1.5*math.sin(a)*k,2.2-2.2*math.cos(a)*k)
    for i,(a,b) in enumerate(zip(A,A[1:])):
        x=V(3.5,0,0);m.quad(g(b)-x,g(b)+x,g(a)+x,g(a)-x,w*(.85+.25*(i%2)),'x');m.quad(g(a,.9)-x,g(a,.9)+x,g(b,.9)+x,g(b,.9)-x,w*.45,'x')
        for s in(-1,1): m.tri(V(s*3.5,0,2.2),g(a)+s*x,g(b)+s*x,w*.8,'x');m.tri(V(s*3.5,0,2.2),g(b)+s*x,g(a)+s*x,w*.8,'x')
        for c in(-3.2,0,3.2): y=V(.24,0,0);o=V(c,0,0);m.quad(g(b,1.05)+o-y,g(b,1.05)+o+y,g(a,1.05)+o+y,g(a,1.05)+o-y,f*1.1,'x')
    box(m,(0,-.05,4.45),(1.0,1.0,.22),'x',f*1.5);return static(m)
@unico
def _portinha_b():
    """portinha do bau; dobradica em x=0"""
    m=M();c=srgb('#523122');f=srgb('#8a6a3a');box(m,(.92,1.28,0),(1.82,2.5,.18),'x',c);[box(m,(.92,y,.05),(1.82,.26,.2),'x',f) for y in(.5,2.05)];lathe(m,[(0,.17),(.1,.12)],'x',srgb('#ffc45a'),(1.5,1.25,.1),rot('x',90),seg=8);return static(m)
def bau(o,yaw=0,ab=0,porta=0,s=1.,treme=0,t=0):
    q=J_(_bau_c(),put(_bau_t(),(0,3.62,-2.2),R=rot('x',-ab)@rot('z',treme*math.sin(t*50))),put(_portinha_b(),(-.92,.18,2.12),-porta),None);L=[q]
    if porta>2: m=M();m.quad(V(-.9,.2,1.98),V(.9,.2,1.98),V(.9,2.75,1.98),V(-.9,2.75,1.98),srgb('#ffd27a'),'x',v=0);L.append(lum(static(m),1.9*min(1,porta/40)))
    if ab>4: m=M();m.quad(V(-3.2,3.2,1.9),V(3.2,3.2,1.9),V(3.2,3.2,-1.9),V(-3.2,3.2,-1.9),srgb('#ffc45a'),'x',v=0);L.append(lum(static(m),1.7*min(1,ab/40)))
    return put(join(*L),o,yaw,s)
@unico
def moeda_o(): return lum(put(moeda(.42,'#e8b23e'),(0,0,0),R=rot('x',90)),.55)
def chuva_m(x,n,o,r0=1.9,r1=6.4,seed=4,passo=.018):
    """n moedas que caem em volta de o e ficam no chao"""
    r=np.random.default_rng(seed);L=[]
    for i in range(n):
        a=r.uniform(0,6.283);d=mix(r0,r1,math.sqrt(r.random()));g=r.uniform(0,360,3);y=x-i*passo;h0=16+r.uniform(0,3)
        if y<0: continue
        tq=math.sqrt(2*(h0-.1)/42);h=h0-21*y*y if y<tq else 1.1*max(0,math.sin(min(1,(y-tq)/.24)*math.pi));k=min(1,max(0,(y-tq)/.24));R=eul(*(g+V(500,0,300)*min(y,tq))) if k<=0 else rot('y',g[1])@rot('x',90*k);L.append(put(moeda_o(),V(*o)+V(d*math.sin(a),h+.12,d*.8*math.cos(a)),R=R,s=1.15))
    return J_(*L) if L else None
def s_setenta(u,D,t):
    e=em_('setenta-e-nove');c1=e('aprontado')-.10;c2=e('quando')-.08;c3=e('setenta')-.42;c4=e('e',4)-.05;c5=e('secreta')-.10;OB=V(.6,0,8.2);from gigantes import g_pe,g_anda,colosso
    fundo=[muralha(0),put(contraforte(),(-10,0,0)),put(contraforte(),(12.5,0,0)),calcada(),caixas_()];LZ=[(-7,9,15,.95,.66,.44,14),(6,7,12,.55,.42,.38,13)]
    if u<c1:   # estala os dedos e empurra o bau para a frente
        es=e('estúdio')+.05;x=u-es;y=max(0,u-es-.22);k=rampa(u,es+.10,es+.34)
        ap=1-rampa(u,es+.10,es+.30);p=pm(idle(t,spine=(-3,0,0),head=(-3,10,4)),walk(y*8,.75,spine=(30,0,0),head=(-22,0,0)),k);Z=1.2+min(4.3,5.2*y*(y<.9)+4.68*(y>=.9));q,_=dk(p,expr('confiante',palR=1. if .0<x<.3 else .3),(.6,0,Z),0,t,wind=.3,hand=(('R',tuple(mix((-1.05,3.95+.0*k,2.0),(-1.55,6.5,1.35),ap))),('L',tuple(mix((1.05,3.95,2.0),(1.70,4.3,.6),ap)))),maos={'R':'pinca' if x<0 else ('punho' if k<.3 else 'aberta'),'L':'aberta' if k>.3 else 'solta'},pulso={'R':((0,-.2,1),(0,-1,-.2),max(.01,k)),'L':((0,-.2,1),(0,-1,-.2),max(.01,k))})
        z=sm(u/c1);return tela(J_(*fundo,q,bau((.6,0,Z+3.9),0),burst((-1.0,6.9,Z+1.4),x,12,'#ffd27a',4,6,.10,.3),poeirao((.6,.1,Z+4),(y%.4)*2,12,int(y/.4),.22,.9,'#a89a90',.4) if y>0 else None),(-2.6+.8*z,7.2,27.0-1.0*z),(.3,5.2,5),43,'patio',LZ,t=t,ext=18,cen=(0,5,5))
    if u<c2:   # sopra a poeira, que vem toda para a camera
        x=u-c1;so=e('uma')-.35;w=u-so;in_=rampa(u,c1+.02,so-.05);pu=rampa(w,0,.12);p=idle(t,spine=(22-20*in_+22*pu,0,0),head=(-10-8*in_+10*pu,0,0));q,_=dk(p,expr('confiante',ab=.15) if w<0 else expr('dor',ab=.22,sorr=-.2,pal=.8),(.6,0,4.9),0,t,fala=False,wind=.3,hand=(('R',(-1.75,4.4,.6)),('L',(1.75,4.4,.6))))
        L=[*fundo,q,bau(OB+V(0,0,.6),0),static(poeira_t()) if w<.05 else None,motes(t,60,(.6,7,11),(9,8,6),8,'#d8ccb0',.07,.6,0.,.8) if w>0 else None];z=sm(x/(c2-c1));return nuvem2d(tela(J_(*L),(-1.4+.6*z,7.6,24.4-.6*z),(.5,5.4,6),42,'patio',LZ,t=t,ext=16,cen=(0,5,6)),w,(.52,.52))
    if u<c5:   # a tampa abre, o gigante de pedra salta, chovem moedas e a portinha se abre
        ab=112*livre((u-c2-.12)/.28)+8*math.sin(min(1,max(0,(u-c2-.40)/.3))*math.pi);pa=100*rampa(u,e('abria')+.02,e('porta')+.10);x=u-(e('shadow')-.18);k=min(1,max(0,x/.55));LG=OB+V(.2,0,.6);dest=LG+V(3.3,0,4.6);P_=V(*mix(LG+V(0,2.6,0),dest,k));P_[1]=mix(2.6,0,k)+5.2*math.sin(k*math.pi);y=x-.55
        gs=.135;L=[*fundo,bau(LG,0,max(0,ab),pa,1.,.0,t)]
        if x>0: g,_=colosso(pm(g_pe(t*2,bL=(-150,0,24),bR=(-150,0,-24)),g_pe(t*2.2),rampa(y,.2,.5)) if u<c3 else g_pe(t*2.2,cab=(-34,14*math.sin(t*4),0)),tuple(P_),-26+360*(1-k),gs,1.,t);L.append(g)
        n=int(round(79*min(1,max(0,(u-c3-.05)/(e('moedas')+.15-c3)))));ch=chuva_m(u-c3+.28,79,LG+V(0,0,1.0),4.2,8.8,4,(e('moedas')-.25-c3)/79);L.append(ch)
        p=idle(t,spine=(4,0,0),head=(8,14,3*math.sin(t*3)));su=rampa(u,e('porta')-.1,e('porta')+.2);q,_=dk(p,expr('feliz') if u<c4 else mixe(expr('confiante'),expr('surpreso',ab=.15,oy=.1),su),(-4.7,0,9.6),12,t,wind=.3+.6*max(0,1-abs(u-c2-.3)/.3),hand=(('L',tuple(mix((1.75,3.9,.5),(2.1,5.2,1.35),rampa(x,-.2,.2)))),),maos={'L':'aberta'},pulso={'L':((.45,.15,.9),(.1,1,-.2),max(.01,rampa(x,-.2,.2)))});L.append(q)
        F=LZ+[(*(LG+V(0,5.4,.6)),2.0*min(1,ab/60),1.25*min(1,ab/60),.45*min(1,ab/60),8),(*(LG+V(0,1.6,4.2)),2.4*pa/100,1.5*pa/100,.5*pa/100,6)]
        if u<c3: z=sm((u-c2)/(c3-c2));eye,at=mix((-1.6,8.6,41.4),(-.2,7.4,40.6),z),mix((-.6,6.0,7),(-.3,5.5,8),z)
        elif u<c4: z=sm((u-c3)/(c4-c3));eye,at=mix((1.4,13.8,39.4),(-.2,14.6,38.4),z),(-.5,5.2,8.2)
        else: z=sm((u-c4)/(c5-c4));eye,at=mix((-2.6,7.0,33.0),(-2.3,4.6,27.4),z),mix((-.9,4.6,8),(-1.65,3.9,9),z)
        sh=.30*max(0,1-abs(y-.03)/.12) if u<c3 else 0;return tela(J_(*L,poeirao(dest,y,16,5,.20,.8,'#a89a90',.45) if x>0 else None,motes(t,30,LG+V(0,6,0),(7,8,5),5,'#ffd27a',.07,2.) if ab>10 else None),eye,at,43,'patio',F,t=t,ext=17,cen=(.5,4,7.5),shake=sh)
    x=u-c5;z=sm(x/(D-c5));p=idle(t,spine=(5,0,0),head=(14-14*rampa(x,.28,.42),0,0));q,W=dk(p,mixe(expr('curioso',oy=.12),expr('surpreso',ab=.3,sorr=.8),rampa(x,.26,.40)),(-2.6,0,6.4),10,t,fala=False,wind=.25,hand=(('R',(-.55,6.15,2.05)),),maos={'R':'pinca'},pulso={'R':((.45,.75,.45),(.75,-.45,.0))});c,_=palma(W,'R',.14,.52);A=W['spine'][0]   # a ficha cai
    return tela(J_(*fundo,bau(OB+V(0,0,.6),0,112,100),q,put(moeda_b(1),c+A@V(.10,.36,.06),s=.52,R=A@rot('y',12)),chuva_m(9,79,OB+V(0,0,1.6),4.2,8.8,4)),(-3.6,7.7,17.6-1.2*z),(-2.5,7.0,6),39,'patio',LZ+[(-1,8,12,1.1,.78,.5,8),(1.5,4,10.5,1.6,1.0,.35,7)],t=t,ext=14,cen=(-1,5,6))
@unico
def caixas_():
    m=M()
    for x,y,z,s,g in((-7.6,0,3.0,2.6,10),(-7.2,2.6,3.2,1.9,-14),(-9.8,0,3.6,2.2,-8),(8.6,0,2.8,2.4,-10)): caixote(m,(x,y,z),s,g)
    barril(m,(6.6,0,2.6),1.5);return static(m)
def nuvem2d(im,x,c=(.5,.5),cor=(196,180,150),dur=1.5,n=34,seed=5):
    """poeira soprada na camera: manchas macias que abrem a partir de c e somem"""
    if x<=0 or x>=dur: return im
    H,W=pecas.H,pecas.W;q=max(4,W//90);h,w=H//q,W//q;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);r=np.random.default_rng(seed);m=np.zeros((h,w),np.float32);e=livre(x/dur)
    for i in range(n): a=r.uniform(0,6.283);d=r.random()**.6*(.10+.75*e);s=(.05+.17*e)*r.uniform(.6,1.3);cx,cy=(c[0]+d*math.cos(a)*1.1)*w,(c[1]*h+d*math.sin(a)*w*1.2-.12*h*e);m+=np.exp(-((xx-cx)**2+(yy-cy)**2)/(2*(s*w)**2))*r.uniform(.4,.9)
    m=np.clip(m*min(1,x/.10)*(1-(x/dur)**1.6)*.75,0,.90);m=cv2.resize(m,(W,H),interpolation=cv2.INTER_CUBIC)[...,None];im=im.astype(np.float32);return np.clip(im*(1-m)+np.array(cor,np.float32)*m,0,255).astype(np.uint8)
def poeira_t():
    r=np.random.default_rng(2);m=M()
    for i in range(26): w=r.uniform(.25,.7);a=r.uniform(.4,2.7);lathe(m,[(-.05,w),(.16,.03)],'x',srgb('#a89a84')*r.uniform(.8,1.1),(.6+r.uniform(-3.2,3.2),3.60+1.5*math.sin(a),8.8-2.2*math.cos(a)),seg=5)
    return m
# ---- 11. o mundo espelhado
def esp(q): """a mesma malha vista no espelho""";return q[0][:,::-1]*V(-1,1,1),q[1],q[2]
def vira_pagina(a,b,k):
    """a imagem a vira como a folha de um livro, presa na borda esquerda, e mostra b"""
    if k<=0: return a
    if k>=1: return b
    H,W=a.shape[:2];th=math.radians(100*k);x1=W*math.cos(th);p=.42*math.sin(th);o=b.astype(np.float32)*(.45+.55*k)
    if x1>4:
        S=np.float32([[0,0],[W,0],[W,H],[0,H]]);D_=np.float32([[0,0],[x1,-H*p],[x1,H*(1+p)],[0,H]]);Q=cv2.getPerspectiveTransform(S,D_);f=cv2.warpPerspective(a,Q,(W,H)).astype(np.float32);m=cv2.warpPerspective(np.full((H,W),255,np.uint8),Q,(W,H)).astype(np.float32)[...,None]/255
        s=cv2.GaussianBlur(m[...,0],(0,0),W/18)[...,None];o=o*(1-.55*s);b_=np.clip((np.arange(W,dtype=np.float32)-x1+W*.012)/(W*.012),0,1)[None,:,None];f=f*(1-.38*math.sin(th))*(1-b_)+np.array([255,226,160],np.float32)*b_;o=o*(1-m)+f*m
    return np.clip(o,0,255).astype(np.uint8)
@unico
def poste_(txt,seta=1):
    """poste com uma tabua escrita, que aponta para +x (seta=1) ou -x"""
    m=M();w=srgb('#7a5030');lathe(m,[(-6,.26),(7.4,.20)],'x',w*.8,seg=6);P_=[V(-2.7,5.0,.3),V(2.2,5.0,.3),V(3.2,6.0,.3),V(2.2,7.0,.3),V(-2.7,7.0,.3)];P_=P_ if seta>0 else [V(-p[0],p[1],p[2]) for p in P_[::-1]];c=V(0,6,.3)
    for a,b in zip(P_,P_[1:]+P_[:1]): m.tri(c,a,b,w*1.25,'x');m.tri(c-V(0,0,.3),b-V(0,0,.3),a-V(0,0,.3),w*.7,'x');m.quad(a-V(0,0,.3),b-V(0,0,.3),b,a,w*.9,'x')
    q=letras(txt,.95,.05,'#f6e6bc');return join(static(m),put(q,(-.15*seta,5.55,.32),0,min(1,4.2/np.ptp(q[0][...,0]))))
@unico
def caixa_ab():
    """caixa de madeira sem tampa: 3.4 de lado, 2.8 de altura, aberta em cima"""
    m=M();w=srgb('#84603c');r=don.rng
    for i in range(3):
        y=.5+.93*i
        for s in(-1,1): box(m,(0,y,s*1.6),(3.4,.88,.2),'x',w*r.uniform(.85,1.12));box(m,(s*1.6,y,0),(.2,.88,3.0),'x',w*r.uniform(.8,1.05))
    box(m,(0,.1,0),(3.2,.2,3.2),'x',w*.5)
    for a in(-1,1):
        for b in(-1,1): box(m,(a*1.62,1.42,b*1.62),(.36,2.9,.36),'x',srgb('#5e4028'))
    return static(m)
@unico
def tampa_(): m=M();w=srgb('#84603c');[box(m,(-1.28+.64*i,0,1.7),(.60,.18,3.5),'x',w*don.rng.uniform(.85,1.1)) for i in range(5)];[box(m,(0,.12,z),(3.3,.14,.32),'x',srgb('#5e4028')) for z in(.6,2.8)];return static(m)
G.update(neutro=dict(sun=(-.4,.8,.5),sunc=(.46,.44,.48,.6),amb=((.085,.08,.095),(.18,.18,.22)),fog=((.30,.27,.31),.0075,(.16,.15,.21),.95),expo=1.2,bloom=.5),
 puro=dict(sun=(-.25,.85,.55),sunc=(1.35,1.28,1.15,.7),amb=((.30,.29,.28),(.46,.46,.48)),fog=((1.05,1.0,.92),.0085,(1.0,.98,.95),.97),expo=1.12,bloom=.7),
 sombrio=dict(sun=(.3,.7,.5),sunc=(.03,.025,.05,.4),amb=((.008,.006,.010),(.012,.010,.020)),fog=((.018,.008,.012),.016,(.004,.003,.007),.97),expo=1.35,bloom=.8))
def s_espelhado(u,D,t):
    e=em_('espelhado');v0=e('mundo')-.12;v1=e('espelhado')+.16;c1=e('com')-.10;c2=e('escondida')-.12;c3=e('só',2)-.12
    if u<c1:   # o mundo vira do avesso, como uma folha
        z=sm(u/c1);eye,at=(-.9+1.2*z,7.4,56-2*z),(0,13.0,0);y=max(0,u-v1);ol=rampa(y,.02,.18);p=idle(t,head=(4-16*ol,(-40+80*rampa(y,.26,.48))*ol,0),spine=(2,0,0));q,W=dk(p,mixe(expr('curioso',oy=.10),expr('surpreso',ab=.15),ol),(0,0,33),6,t,wind=.3,hand=(('R',(-1.35,5.35,2.05)),),maos={'R':'pinca'},pulso={'R':((.45,.75,.45),(.75,-.45,.0))})
        c,_=palma(W,'R',.14,.52);mo=put(moeda_b(1),c+W['spine'][0]@V(.10,.36,.06),s=.52,R=W['spine'][0]@rot('y',12));base=J_(castelo(1,t),put(poste_('CASTELO'),(3.5,2.0,27),-8,.66));F=[(-3,8,40,1.0,.72,.50,12),(5,7,36,.6,.45,.35,10)];k=min(1,max(0,(u-v0)/(v1-v0)));f=lambda b:tela(J_(b,terreno(),q,mo),eye,at,40,'refeito',F,t=t,ext=38,cen=(1,9,8))
        return f(base) if k<=0 else f(esp(base)) if k>=1 else vira_pagina(f(base),f(esp(base)),k*k*(3-2*k))
    if u<c2:   # vai para onde a saida ficava, todo confiante. Virou parede
        x=u-(e('contrário')+.02);XP=3.0;b=rampa(x,-.03,.04);X=min(XP-1.52,XP-1.52+3.7*min(0,x));re=livre((x-.10)/.5)*(x>.10);o=V(X-1.0*re,0,7.6);p=pm(walk(u*7.6,.95,spine=(-3,0,0),head=(-7,-24,0)),dict(idle(t),spine=(-2,0,0),head=(-6,-16,0),armL=(-14,0,44),armR=(-14,0,-44),foreL=(-20,0,0),foreR=(-20,0,0),thighL=(-12,0,4),thighR=(10,0,-4)),b);p=pm(p,dict(idle(t),spine=(-10,0,0),head=(-14,-44*rampa(x,.30,.55),8*math.sin(x*12)),armL=(-10,0,26),armR=(-10,0,-26)),rampa(x,.10,.34))
        q,W=dk(p,expr('confiante',pal=.45) if x<0 else mixe(expr('dor',sorr=-.8,pal=.9),expr('surpreso',ab=.1),rampa(x,.36,.55)),tuple(o),90,t,wind=.35,sem=('hat',),maos=('solta','aberta',b));L=[q,no_chapeu(W,.30*b*(1-re),(-50*b*(1-re)-10*re,0,0),frente=-.45*b*(1-re))]
        if 0<x: L[0]=(np.concatenate([np.minimum(q[0][...,:1],XP-.03),q[0][...,1:]],-1),q[1],q[2])
        fundo=[put(J_(muralha(1,-8,30,30,PEDRA_C,17)),(-4.4,0,0)),put(muralha(0,-20,1,30,PEDRA_C,18),(XP,0,0),-90),calcada(),put(slab((0,7,-3),(9,16,.2),'#d8a860',.55),(-4.4,0,0)),put(esp(poste_('SAÍDA')),(-4.9,2.2,3.4),4,.66)]
        z=sm((u-c1)/(c2-c1));P_=V(XP,7.6,7.6);return tela(J_(*fundo,*L,burst(P_,x,20,'#ffd27a',7,9,.13,.4),*[brilhinho(P_+V(-1.2+1.3*math.cos(t*5+i*2.1),1.9+.3*math.sin(t*3+i),1.3*math.sin(t*5+i*2.1)),rampa(x,.16,.3),(0,8,28),.38,'#ffe08a',t*90) for i in range(3)]),(-1.6+.5*z,6.6,29.0-1.2*z),(-1.0+.3*z,5.8,5),43,'patio',[(-4.4,6,2.5,1.5,1.0,.45,9),(0,9,16,1.0,.72,.5,12)],t=t,ext=18,cen=(-1,5,6),shake=.34*max(0,1-abs(x-.03)/.11))
    if u<c3:   # caixas e potes
        h1,h2=e('caixas')-.03,e('potes')-.03;a1,a2=u-h1,u-h2;ol=(rampa(u,h1-.30,h1-.12)-rampa(u,h2-.24,h2-.08)*2);ag=1-.5*max(0,math.sin(u*3));L=[calcada(),muralha(0),put(caixa_ab(),(-2.7,0,10.2),12),put(tampa_(),V(-2.7,2.92,10.2)+rot('y',12)@V(0,0,-1.6),R=rot('y',12)@rot('x',-105*livre(a1/.22)*(a1>0))),pote_((2.8,0,10.4),1.05),pote_((6.2,0,8.6),.85),caixas_()]
        for a,o,s in((a1,V(-2.7,2.4,10.2),.62),(a2,V(2.8,3.0,10.4),.55)):
            if a>0: y=1.0+3.4*math.sin(min(1.25,a/.52)*math.pi/2);L+=[tint(put(moeda_b(),o+V(0,y,.0),R=rot('y',50*math.sin(a*7)),s=s*1.6),'#ffc45a',.18,.35),burst(o+V(0,.8,0),a,16,'#ffd27a',3,7,.12,.45),brilhinho(o+V(.4,y+.4,.4),max(0,1-a/.6),(0,8,28),.8,'#fff0c0',a*200)]
        p=idle(t,spine=(10+4*ag,18*ol,0),head=(4,24*ol,0));q,W=dk(p,mixe(expr('curioso',oy=.08,ox=.10*ol),expr('surpreso',ab=.2),rampa(u,h1,h1+.1)),(.1,0,6.8),0,t,wind=.2);L.append(q);z=sm((u-c2)/(c3-c2))
        return tela(J_(*L),(-1.8+3.6*z,8.8,33.0-1.0*z),(-.5+1.0*z,4.7,8),42,'patio',[(-6,9,18,.95,.68,.46,14),(5,8,16,.7,.52,.42,12),(-2.7,3.6,11,1.4*max(0,1-a1/.8)*(a1>0),.9*max(0,1-a1/.8)*(a1>0),.3*max(0,1-a1/.8)*(a1>0),6)],t=t,ext=18,cen=(0,4,8))
    # so com o mundo todo branco ou todo preto
    p1,p2=e('totalmente'),e('totalmente',1);kb=rampa(u,p1-.05,p1+.50)*(1-rampa(u,p2-.32,p2-.06));kp=rampa(u,p2-.06,p2+.42);mo=clima('neutro','puro',kb) if kp<=0 else clima('neutro','sombrio',kp);co=max(kb,kp);x=u-c3
    olh=rampa(u,p1-.35,p1-.05);de=rampa(u,p2+.40,p2+.60);p=idle(t,spine=(8-8*olh,0,0),head=(7-29*olh*(1-de)+8*de*olh,6*math.sin(t*1.6)*(1-co),0));q,W=dk(p,mixe(expr('triste',oy=-.08),expr('surpreso',ab=.2 if kp<.5 else .0),olh),(0,0,6.6),0,t,wind=.2+.3*co,fala=False)
    bl=co*(.55+.45*math.sin(t*9));mc=V(0,3.9+.18*math.sin(t*3),10.4);z=sm(x/(D-c3));L=[calcada(),muralha(0),caixas_() if kp<.6 else None,put(caixa_ab(),(0,0,10.4),0),q];eye=V(1.6-1.6*z,8.2-.2*z,30-3.0*z)
    if co>.05: L+=[tint(put(moeda_b(),mc,20*math.sin(t*2.2),.95*min(1,co*1.3)),'#ffc45a',.25+.35*bl,.35+1.0*bl),brilhinho(mc+V(.5,.7,.4),max(0,bl),eye,1.0,'#fff0c0' if kp>0 else '#ffb43a',t*40)]
    return tela(J_(*L),eye,(0,5.4,8),42,mo,[(*(mc+V(0,.3,1.2)),(1.0+.4*kp)*bl,(.64+.2*kp)*bl,.24*bl,8),(0,9,16,.55*(1-kp),.45*(1-kp),.42*(1-kp),14)],t=t,ext=18,cen=(0,4,7))
# ---- 12. o mutirao: a planta do castelo, vista de cima
PTS=((-7.6,-9.0),(5.8,-10.2),(-1.2,-5.2),(8.0,-2.6),(-8.2,.4),(1.6,1.6),(7.4,5.6),(-4.4,6.8),(2.4,10.0),(-8.4,11.6))
@unico
def planta_():
    """a planta do castelo em pergaminho, 24 x 32, deitada, norte para -z"""
    m=M();c,ti=srgb('#d2b888'),srgb('#4a2f22');r=don.rng
    for i in range(6):
        for j in range(8): x,z=-12+4*i,-16+4*j;m.quad(V(x,.0,z+4),V(x+4,.0,z+4),V(x+4,.0,z),V(x,.0,z),c*r.uniform(.90,1.06),'x',v=.02)
    for s in(-1,1): lathe(m,[(-12.6,.7),(12.6,.7)],'x',c*.86,(0,.45,s*16.2),rot('z',90),seg=9);[lathe(m,[(0,.55),(.9,.65),(1.1,.2)],'x',srgb('#7a4a2a'),(a*12.6,.45,s*16.2),rot('z',-a*90),seg=8) for a in(-1,1)]
    def tr(a,b,w=.26): a,b=V(a[0],.05,a[1]),V(b[0],.05,b[1]);d=b-a;L=np.linalg.norm(d);box(m,(a+b)/2,(L+w,.06,w),'x',ti*r.uniform(.9,1.3),align(V(1,0,0),d/L))
    def sala(x0,z0,x1,z1,vao=0): tr((x0,z0),(x1,z0));tr((x0,z1),(x0+(x1-x0)*.36,z1));tr((x0+(x1-x0)*.64,z1),(x1,z1));tr((x0,z0),(x0,z1));tr((x1,z0),(x1,z1))
    for q in((-10.6,-12.4,-4.2,-6.4),(2.6,-13.0,9.6,-7.4),(-3.6,-8.0,1.8,-2.6),(5.4,-5.4,10.8,.2),(-10.8,-2.4,-5.4,3.4),(-1.6,-.8,4.6,4.4),(4.8,3.2,10.2,8.4),(-7.2,4.4,-1.6,9.4),(-.4,7.4,5.6,12.6),(-10.8,9.4,-6.0,14.2)): sala(*q)
    for a,b in(((-4.2,-9),(2.6,-9)),((-3.6,-5),(-7.6,-6.4)),((1.8,-4),(5.4,-3)),((-5.4,.4),(-1.6,1.4)),((4.6,2),(7.4,3.2)),((-3,4.4),(-1.6,3)),((-1.6,8.4),(-.4,8.8)),((-6,11.4),(-.4,11.4))): d=V(*b)-V(*a);[tr(V(*a)+d*(i+.15)/6,V(*a)+d*(i+.70)/6,.16) for i in range(6)]
    for x,z in((-10.6,-12.4),(9.6,-13),(10.8,.2),(-10.8,14.2)):
        for i in range(12): a,b=2*math.pi*i/12,2*math.pi*(i+1)/12;tr((x+1.1*math.cos(a),z+1.1*math.sin(a)),(x+1.1*math.cos(b),z+1.1*math.sin(b)),.20)
    for i in range(8): a=math.pi*i/4;l=1.7 if i%2==0 else .9;m.tri(V(9.4+.24*math.cos(a+1.57),.08,12.4+.24*math.sin(a+1.57)),V(9.4+l*math.cos(a),.08,12.4+l*math.sin(a)),V(9.4-.24*math.cos(a+1.57),.08,12.4-.24*math.sin(a+1.57)),ti,'x');m.tri(V(9.4-.24*math.cos(a+1.57),.08,12.4-.24*math.sin(a+1.57)),V(9.4+l*math.cos(a),.08,12.4+l*math.sin(a)),V(9.4+.24*math.cos(a+1.57),.08,12.4+.24*math.sin(a+1.57)),ti,'x')
    return static(m)
@unico
def xis_(): m=M();c=srgb('#c4242a');[box(m,(0,.09,0),(2.5,.08,.42),'x',c,rot('y',g)) for g in(42,-48)];return static(m)
def marca(p,k,ac=0.):
    """um X vermelho no mapa. k: entrada; ac: aceso"""
    return tint(put(xis_(),(p[0],.02,p[1]),0,min(1,k)*(1+.5*math.sin(min(1,k)*math.pi))),'#ffb040',.4*ac,.9*ac) if k>0 else None
@unico
def saco_():
    """sacola de pano; a boca amarrada na origem, o fundo para baixo"""
    m=M();c=srgb('#8a6a46');lathe(m,[(-2.3,.30),(-2.1,.95),(-1.4,1.25),(-.7,.95),(-.18,.32),(0,.24),(.28,.46)],'x',c,seg=10,cols=[c*.8,c*.9,c,c*1.05,srgb('#a8342a'),c*1.1]);return static(m)
@unico
def mural_():
    """a mesma planta, pendurada em pe num quadro de 9.6 x 12.4 com o centro na origem"""
    m=M();w=srgb('#5a3a28');box(m,(0,0,-.18),(10.0,12.9,.3),'x',srgb('#8a5a34'));[box(m,(s*5.0,0,0),(.5,13.2,.5),'x',w) for s in(-1,1)];[box(m,(0,s*6.5,0),(10.4,.5,.5),'x',w) for s in(-1,1)];q=planta_();return join(static(m),(q[0]@rot('x',90).T*.37+V(0,0,.08),q[1],q[2]))
G['mesa_m']=dict(sun=(-.35,.85,.35),sunc=(.80,.62,.46,.8),amb=((.10,.08,.08),(.19,.17,.20)),fog=((.05,.032,.032),.0035,(.03,.02,.028),.9),expo=1.2,bloom=.55)
def s_mutirao(u,D,t):
    e=em_('mutirao');c1=e('um')-.12;c2=e('distortion')-.30
    if u<c1:   # o mural: risca os lugares e puxa o barbante
        MC=V(.6,7.4,.7);f=lambda i:MC+V(PTS[i][0]*.37,-PTS[i][1]*.37,.16);or_=(0,2,4,7,5);hs=[-9,-9,.12,.62,1.05];L=[muralha(0),calcada(),put(mural_(),MC),put(caixas_(),(3,0,-.6))]
        for j,i in enumerate(or_):
            k=min(1,max(0,(u-hs[j])/.12))
            if k>0:
                q=xis_();p_=f(i);L.append((q[0]@rot('x',90).T*.46*k+p_,q[1]*1.1,q[2]))
                if j: a,b=f(or_[j-1])+V(0,0,.10),f(i)+V(0,0,.10);b=mix(a,b,min(1,max(0,(u-hs[j])/.22)));m=M();box(m,(a+b)/2,(.09,max(.02,np.linalg.norm(b-a)),.09),'x',srgb('#e0352a'),align(V(0,1,0),(b-a+V(0,1e-4,0))/np.linalg.norm(b-a+V(0,1e-4,0))));L.append(static(m))
        P_=rota([(0,f(4)),(.36,f(4)),(.58,f(7)),(.78,f(7)),(1.02,f(5)),(9,f(5))],u);o=V(rota([(0,(-.35,0,0)),(.26,(-.35,0,0)),(.62,(.75,0,0)),(.70,(.75,0,0)),(1.06,(2.75,0,0)),(9,(2.75,0,0))],u)[0],0,3.45);an_=rampa(u,.26,.34)*(1-rampa(u,1.04,1.16));p=pm(idle(t),walk(u*13,.5),an_);p['spine']=(0,0,0);p['head']=(-10+2.2*(8-P_[1])*2,10,0);S_=V(1.12,6.3,0);h=no_tronco(p,P_+V(.10,-.15,1.15),o,205);ds=max(0,np.linalg.norm(V(*h)-S_)-2.42);h=V(*h)-(V(*h)-S_)/np.linalg.norm(V(*h)-S_)*ds   # risca com a mao esquerda, a que esta do lado do mural que ainda se ve
        q,W=dk(p,expr('determinado',sorr=.3),tuple(o),205,t,wind=.45,hand=(('L',tuple(h)),),maos={'L':'pinca','R':'solta'},pulso={'L':((.0,.35,1),(-.6,-.6,.1))});L.append(q);z=sm(u/c1);L.append(put(slab((0,0,0),(.16,.16,1.1),'#c4242a',0),palma(W,'L',.14,.60)[0]+V(0,.05,-.2)))
        return tela(J_(*L),(-2.6+.8*z,7.4,27.5-1.4*z),(.9,6.7,1),43,'patio',[(-4,10,13,1.05,.76,.52,13),(6,8,10,.55,.42,.36,11)],t=t,ext=16,cen=(1,6,3))
    G_=[('jovem','ladino'),('mulher','mago'),('velho','sacerdote'),('ferreiro','guerreiro'),('moca','cacador'),('touca','xama'),('loiro','novato'),('aba','cacador'),('moca','paladino'),('jovem','xama')];s0=1.18;hs=[e('um')+.02]+[e('achava')+.12+.20*i for i in range(9)];L=[planta_(),put(slab((0,-.6,0),(60,1,70),'#3a2620',0),(0,0,0))];F=[]
    if u<c2:   # um levanta a mao, depois outro, e outro
        for i,((n,tr),(x,z)) in enumerate(zip(G_,PTS)):
            a=u-hs[i];k=rampa(a,-.10,.14);y=(20 if i%2 else -20)+8*math.sin(t+i);P_=pm(vive(n,t,i,head=(16-30*k,20*math.sin(t*1.4+i),0)),dict(vive(n,t,i),head=(-24,0,0)),k);P_['bob']=P_.get('bob',0)+.6*math.sin(min(1,max(0,a)/.3)*math.pi);q,I_=aventureiro(n,tr,P_,'curioso' if a<0 else 'feliz',(x+1.6,0,z-.4),y,t,s0*.82,i,voz=.6*max(0,1-abs(a-.2)/.25),hand=(('R',tuple(mix((-1.75,3.9,.5),(-2.25,8.15,.75),k))),),maos={'R':'pinca' if k>.5 else 'solta'},pulso={'R':((0,1,.1),(.4,0,1),max(.01,k))});L.append(q)
            if a>-.02: p=I_['g'](palma(I_['W'],'R',.14,.7)[0]);L+=[marca((x-.4,z+1.6),(a+.02)/.16,.5*max(0,1-a/.6)),tint(put(moeda_b(),p+V(0,.4,0),t*160+i*40,.55*min(1,(a+.02)/.1)),'#ffc45a',.5,1.0),brilhinho(p+V(0,.5,0),max(.25,1-a/.5)*min(1,(a+.02)/.08),(0,34,18),1.5,'#ffe6a0',t*60+i*20)];F.append((*(p+V(0,.8,0)),.62,.42,.16,5.5))
        z=sm((u-c1)/(c2-c1));return tela(J_(*L),(-1.4+.9*z,41+4*z,29+2*z),(.7-.7*z,0,.8),mix(42,43,z),'mesa_m',F[:12]+[(0,16,6,.55,.42,.32,26)],t=t,ext=26,cen=(0,2,0))
    # a sombra corre de X em X, e as horas passam
    x=u-c2;O=(4,2,0,1,3,6,8,7);n_=len(O)-1;T_=D-c2;k=min(.9999,x/(T_+.10))*n_;i=int(k);f=k-i;an=sm(min(1,f/.86));a,b=[V(PTS[O[j]][0]-.4,0,PTS[O[j]][1]+1.6) for j in(i,i+1)];o=mix(a,b,an)+V(0,.0,0);d=b-a;yaw=math.degrees(math.atan2(d[0],d[2]));ab=1-rampa(f,.0,.08)+rampa(f,.90,1.)
    che=k/n_;q,I_=sombra(t,pm(corre(x*17,1.),dict(idle(t),spine=(38,0,0),bob=-.5,head=(-10,0,0)),.55*ab),o,yaw,1.05,hand=(('L',(.80,6.75,1.05)),),maos={'L':'punho'},pulso={'L':((-.2,.3,-1),(-1,0,0))});g=I_['g'];A,bb=I_['W']['spine'];s=.42+.92*che;bo=g(A@V(.25,6.75,-1.05)+bb);dirs=A@V(0,-1,-.32-.10*math.sin(x*17));dirs/=np.linalg.norm(dirs);L+=[q,put(saco_(),bo+V(0,.1*abs(math.sin(x*17)),0),R=rot('y',yaw)@align(V(0,-1,0),rot('y',-yaw)@dirs),s=s*1.1)]
    m=M();osso(m,g(palma(I_['W'],'L',.12)[0]),bo,.13,.13,srgb('#8a6a46'),5);L.append(static(m))
    for j,q_ in enumerate(PTS):
        if j in O:
            r_=O.index(j);te=(r_*T_/n_);w=x-te+.02
            if w<0: L+=[marca((q_[0]-.4,q_[1]+1.6),1,.35+.35*math.sin(t*8+j)),tint(put(moeda_b(),(q_[0]-.4,1.7+.2*math.sin(t*4+j),q_[1]+1.6),t*150+j*30,.75),'#ffc45a',.4,.8)];F.append((q_[0]-.4,3,q_[1]+1.6,1.2,.8,.3,5))
            else: L+=[marca((q_[0]-.4,q_[1]+1.6),1,0),tint(put(moeda_b(),mix(V(q_[0]-.4,1.9,q_[1]+1.6),bo+V(0,.5,0),min(1,w/.18)),t*400,.75*(1-.5*min(1,w/.18))),'#ffc45a',.5,1.) if w<.18 else None,burst((q_[0]-.4,1.8,q_[1]+1.6),w,14,'#ffd27a',j,8,.14,.4)]
        else: L.append(marca((q_[0]-.4,q_[1]+1.6),1,.35+.35*math.sin(t*8+j)))
    dia=.5+.5*math.cos(x*3.3);mo=dict(G['mesa_m']);an=x*3.3;mo['sun']=(-.75*math.sin(an),.75,.35);mo['sunc']=tuple(mix((.30,.36,.62),(1.05,.74,.46),dia))+(.8,);z=sm(x/T_);C=mix(o,V(0,0,0),.45);return tela(J_(*L),C+V(3-5*z,21,24),C+V(0,2.4,-.6),42,mo,F[:10]+[(*(o+V(1,8,5)),.55,.50,.60,9)],t=t,ext=26,cen=(0,2,0))
# ---- 13. o corvo
@unico
def ninho_():
    """ninho de galhos, raio 4, fundo em y=0 e borda em y=1.7"""
    r=don.rng;m=M();w=srgb('#6a4a34');lathe(m,[(0,2.6),(.35,3.0)],'x',w*.6,seg=12)
    for i in range(130):
        a=r.uniform(0,6.283);R_=r.uniform(3.0,4.1);y=r.uniform(.0,1.65);p=V(R_*math.sin(a),y,R_*math.cos(a));tg=V(math.cos(a),r.uniform(-.22,.22),-math.sin(a))+V(math.sin(a),0,math.cos(a))*r.uniform(-.25,.25);tg/=np.linalg.norm(tg);l=r.uniform(1.6,3.2);osso(m,p-tg*l/2,p+tg*l/2,.13,.06,w*r.uniform(.65,1.45),4)
    for i in range(14): a=2*math.pi*i/14+r.uniform(-.1,.1);p=V(3.7*math.sin(a),1.3,3.7*math.cos(a));osso(m,p,p*V(1.32,1,1.32)+V(r.uniform(-.4,.4),r.uniform(.2,.9),0),.11,.03,w*r.uniform(.8,1.4),4)
    return static(m)
@unico
def pedra_c(h=20,r0=6.4,r1=4.2):
    """pilar de pedra bruta, o topo em y=0"""
    r=don.rng;m=M();n=11;Y=[-h,-h*.7,-h*.42,-h*.2,-1.4,0];R_=[r0,r0*.9,r0*.78,r1*1.12,r1*1.1,r1];g=[[V(q*r.uniform(.86,1.14)*math.sin(2*math.pi*(i+.4*(k%2))/n),y+(r.uniform(-.5,.5) if k<5 else 0),q*r.uniform(.86,1.14)*math.cos(2*math.pi*(i+.4*(k%2))/n)) for i in range(n)] for k,(y,q) in enumerate(zip(Y,R_))];c=srgb('#6a6070')
    for k in range(5):
        for i in range(n): m.quad(g[k][i],g[k][(i+1)%n],g[k+1][(i+1)%n],g[k+1][i],c*r.uniform(.75,1.15),'x',v=.06)
    for i in range(n): m.tri(V(0,0,0),g[5][i],g[5][(i+1)%n],c*1.1,'x')
    return static(m)
def corvo(o,t,yaw=0,s=1.,corpo=0.,cab=(0,0,0),bico=0.,asa=0.,bate_=0.,palp=0.,pesc=0.,olho=(0,0),traz=None):
    """corvo gordo, pousado, de frente para +z, perto de 6 de altura. cab: giro da cabeca; asa 0..1 aberta; palp: palpebra; pesc: pescoco esticado para a frente.
    traz: peca (malha centrada na origem) presa no bico. Devolve a malha e o ponto do bico"""
    m=M();c,c2=srgb('#24202c'),srgb('#38324a');b=srgb('#5a5058');Rb=rot('x',corpo)
    elipsoide(m,(0,2.35,0),(1.55,1.75,1.95),'x',c,6,10,Rb);elipsoide(m,(0,2.2,.62),(1.15,1.35,1.45),'x',c2,5,9,Rb)
    for i in range(5): a=(i-2)*.16;p=Rb@V(0,.0,-1.5)+V(0,2.2,0);q=p+Rb@V(3.0*math.sin(a),-.5-.1*abs(i-2),-3.0*math.cos(a));m.quad(p+V(-.28,0,0),p+V(.28,0,0),q+V(.34,0,0),q+V(-.34,0,0),c*(1.1+.12*i),'x');m.quad(q+V(-.34,0,0),q+V(.34,0,0),p+V(.28,0,0),p+V(-.28,0,0),c*.8,'x')
    for s_ in(-1,1):
        osso(m,(s_*.6,1.0,.2),(s_*.65,.12,.4),.14,.11,b,5);[osso(m,(s_*.65,.12,.4),(s_*.65+g,.05,.4+l),.10,.04,b,4) for g,l in((-.35,.65),(0,.8),(.35,.65),(0,-.5))]
        S=Rb@V(s_*1.35,.95,.25)+V(0,2.35,0);w=asa*(1+.18*bate_);n=6
        for i in range(n):   # penas da asa
            a0=math.radians(mix(-78+5*i,58-23*i,min(1,w)));l=mix(2.7-.12*i,4.6-.35*i,min(1,w));fe=V(s_*math.cos(a0)*(.35+.65*w),math.sin(a0),-.55*(1-w)-.12*i)*l;p0=S+V(0,-.08*i,-.22*i);p1=p0+fe;n_=np.cross(fe,V(0,0,1));n_/=max(1e-6,np.linalg.norm(n_));w_=.30+.38*min(1,w);cc=c*(1.15+.20*(i%3));a_,b_=p0+fe*.66-n_*w_,p0+fe*.66+n_*w_;m.quad(p0,a_,p1,b_,cc,'x');m.quad(b_,p1,a_,p0,cc,'x')
        elipsoide(m,S,(.55,.85,.95),'x',c*1.2,4,7,Rb)
    C_=Rb@V(0,1.75,.75+pesc)+V(0,2.45-.25*pesc,0);osso(m,Rb@V(0,.9,.5)+V(0,2.35,0),C_,1.05,.85,c,8);R=rot('y',cab[1])@rot('x',cab[0])@rot('z',cab[2]);f=lambda x,y,z:C_+R@V(x,y+.35,z);elipsoide(m,f(0,0,0),(1.12,1.05,1.12),'x',c,6,10,R)
    for i in range(5): spike(m,f((i-2)*.18,.85,-.2),f((i-2)*.42,1.75-.12*abs(i-2),-.95),.26,'x',c*1.3,4,.4)
    ab=bico*24;bc=srgb('#c98a34')
    for sg,lar,cc in((1,.44,bc),(-1,.36,bc*.72)):
        q=rot('x',-sg*ab*.6);a,b1,b2,t_=[f(0,-.18,.72)+R@q@V(*v) for v in((0,.36*sg,0),(-lar,0,0),(lar,0,0),(0,-.10-.05*sg,1.95))]
        for g in((a,b1,t_),(a,t_,b2),(b1,b2,t_)): m.tri(*g,cc,'x');m.tri(*g[::-1],cc*.9,'x')
    L=[]
    for s_ in(-1,1):
        o_=f(s_*.62,.28,.80);n=R@V(s_*.42,.05,.90);n/=np.linalg.norm(n);Rn=align(V(0,0,1),n);e_=M()
        for r_,z_,k,dx,dy in((.44,.10,srgb('#f0d890'),0,0),(.23,.14,srgb('#0d0a10'),olho[0]*.18,olho[1]*.18),(.07,.17,srgb('#ffffff'),olho[0]*.18+.08,olho[1]*.18+.09)):
            for i in range(14):
                a_,b_=2*math.pi*i/14,2*math.pi*(i+1)/14;Y=lambda y:min(y,.44*(1-2*palp)) if r_>.3 else min(y,.44*(1-2*palp)-.02);e_.tri(o_+Rn@V(dx,Y(dy),z_),o_+Rn@V(dx+r_*math.cos(a_),Y(dy+r_*math.sin(a_)),z_),o_+Rn@V(dx+r_*math.cos(b_),Y(dy+r_*math.sin(b_)),z_),k,'x')
        L.append(lum(static(e_),.30));box(m,o_+Rn@V(0,.44*(1-2*palp)+.10,.12),(1.02,.22,.30),'x',c*1.5,Rn)
    q=J_(static(m),*L);P_=f(0,-.24,2.35)
    if traz is not None: q=J_(q,(traz[0]@R.T+P_,traz[1],traz[2]))
    g=lambda p:rot('y',yaw)@(np.asarray(p)*s)+V(*o);return put(q,o,yaw,s),g(P_)
@unico
def monte_m(n):
    """monte de moedinhas de barro"""
    r=np.random.default_rng(n);L=[]
    for i in range(n): k=i/max(1,n);R_=(1.75*(n/30)**.4)*math.sqrt(1-k*.92)*r.uniform(.5,1);a=i*2.4;L.append(put(moeda_b(),(R_*math.sin(a),.16+1.5*(n/30)**.6*k,R_*.8*math.cos(a)),R=rot('y',r.uniform(0,360))@rot('x',-90+r.uniform(-24,24)),s=.50))
    return join(*L)
@unico
def chave_v():
    """a chave enferrujada: em pe, a argola em cima, 2.6 de altura, centro na origem"""
    q=chave_ouro();r=np.random.default_rng(3);c=np.array([srgb('#8a4a28'),srgb('#a8602e'),srgb('#5e3a2c'),srgb('#7a5a4a')])[r.integers(0,4,len(q[1]))];return q[0],c*r.uniform(.85,1.2,(len(c),1)),np.zeros(len(c))
def ferrugem(o,x,n=14,seed=3,v=1.):
    """lascas de ferrugem caindo a partir de o"""
    if x<0 or x>1.6: return None
    r=np.random.default_rng(seed);T=[];C=[]
    for i in range(n):
        y=x-r.uniform(0,.35)
        if y<0: continue
        p=V(*o)+r.uniform(-1,1,3)*V(.35,.9,.25)*v+V(r.uniform(-.5,.5)*y,-4.2*y*y-.3*y,r.uniform(0,.7)*y);R=eul(*(r.uniform(0,360,3)+y*300));w=r.uniform(.05,.13)*v;T.append([p+R@V(-w,-w,0),p+R@V(w,-w*.6,0),p+R@V(0,w,0)]);C.append(srgb('#b0602c')*r.uniform(.7,1.3))
    return (np.array(T),np.array(C),np.zeros(len(T))) if T else None
G['penha']=dict(sun=(-.62,.38,-.45),sunc=(1.10,.66,.44,.8),amb=((.10,.085,.11),(.19,.18,.26)),fog=((1.05,.46,.20),.0046,(.30,.15,.24),.95),expo=1.2,bloom=.5)
@unico
def serra_():
    m=M();r=don.rng
    for x,z,w,h in((-90,-120,50,34),(-40,-150,44,24),(12,-160,50,30),(60,-140,46,40),(110,-110,50,30)): lathe(m,[(-60,w*1.2),(h*.4,w*.5),(h,w*.07)],'x',srgb('#4f4460')*r.uniform(.9,1.15),(x,-14,z),rot('y',r.uniform(0,60)),seg=7)
    for i in range(40): x,z=r.uniform(-90,90),r.uniform(-110,-26);w=r.uniform(6,12);lathe(m,[(-w*.3,w),(0,w*1.1),(w*.25,w*.6),(w*.32,.1)],'x',srgb('#b98f86')*r.uniform(.8,1.1),(x,-20+r.uniform(-2,2),z),seg=7,sz=.7)
    return static(m)
def palma_cima(n='R'): return {n:((.1 if n=='R' else -.1,.05,1),(0,1,-.12))}
def s_corvo(u,D,t):
    e=em_('corvo');c1=e('pra',1)-.10;c2=e('com')-.12;c3=e('com',1)-.12;c4=e('devolve')-.10;c5=e('depois')-.12;NI=V(0,9.0,-6.0)
    if u<c1:   # entregar pra quem? O ninho esta logo atras dele
        x=u-e('quem');ol=math.sin(u*5.2);su=rampa(u,e('quem')-.30,e('quem'));p=idle(t,spine=(0,0,0),head=(-2,42*ol*(1-su),4*su));q,W=dk(p,mixe(expr('curioso',ox=.10*ol),expr('triste',pal=.1,ab=.2,sorr=-.1),su),(-.2,0,5.4),4,t,wind=.6,hand=(('R',tuple(mix((-1.75,4.4,1.1),(-2.35,5.6,1.15),su))),('L',tuple(mix((1.05,4.7,1.75),(1.75,4.9,1.45),su)))),maos={'R':('solta','aberta',su),'L':'punho'},pulso={'R':((-.6,.1,.8),(.1,1,.1),max(.01,su)),'L':cabo('L',(0,1,0),(-.6,0,1))})
        b=palma(W,'L',.15)[0];cu=rampa(u,.85,1.45);cv,_=corvo(NI+V(0,.4-2.6*(1-cu),0),t,4,1.05,8,(24,8*math.sin(t*2),16*cu),0,0,0,.18);z=sm(u/c1)
        return tela(J_(put(pedra_c(26,7.5,4.6),NI),put(ninho_(),NI),cv,put(pedra_c(14,16,9),(0,0,4)),serra_(),q,put(saco_(),b+V(0,.15,0),s=.86)),(-1.6+.8*z,6.4,29-1.2*z),(0,8.2,2),45,'penha',[(-4,8,14,1.0,.74,.54,13),(5,13,4,.7,.5,.42,13)],t=t,ext=20,cen=(0,8,0))
    base=[put(pedra_c(26,7.5,4.6),NI),put(ninho_(),NI),serra_()]
    if u<c2:   # quem e voce? A cabeca vira para um lado e para o outro
        x=u-c1;a=rota([(0,(0,-14,6)),(e('corvo')-c1,(6,16,26)),(e('mora')-c1,(4,-22,-26)),(e('ninho')-c1+.1,(12,6,16)),(e('troca')-c1,(22,30,0)),(e('objetos')-c1+.1,(20,-24,0)),(9,(20,-24,0))],x);pi=max(0,1-abs(x-1.25)/.08);tr=u>=e('ninho')-.05;k=rampa(u,e('objetos')-.05,e('objetos')+.22)
        from pistas import anel
        L=[*base];an=put(anel(),(0,-.55,0),0,1.5);cv,bp=corvo(NI+V(0,.4,-.4),t,0,1.,6*tr,tuple(a),.30*tr*(1-k)+.5*max(0,1-abs(u-e('objetos')-.05)/.12),.10*max(0,math.sin(t*3)),0,.10+.9*pi,0,(a[1]/60,-.2*tr),an if tr and k<=0 else None);L.append(cv)
        if k>0: L.append(put(anel(),mix(bp+V(0,-.8,0),NI+V(-1.5,.9,2.6),k)+V(0,1.2*math.sin(k*math.pi),0),k*300,1.5))
        L+=[put(colher_(),NI+V(2.5,1.0,2.4),R=eul(0,40,-58),s=.8),put(elmo_(1),NI+V(-2.7,1.3,1.0),R=eul(20,30,30),s=.9),put(luneta_(),NI+V(1.2,.9,3.0),30)]
        z=sm(x/(c2-c1));return tela(J_(*L),NI+V(-2.8+2.2*z,4.6,20.0-1.6*z),NI+V(0,3.4-.5*z,0),43,'penha',[(*(NI+V(-3,6,8)),1.0,.74,.52,11),(*(NI+V(5,3,6)),.6,.46,.44,10)],t=t,ext=16,cen=tuple(NI+V(0,2,0)))
    cen=tuple(NI+V(0,2,0));PM=NI+V(0,.55,2.0)
    if u<c4:
        b=u>=c3;x=u-(c3 if b else c2);L=[*base]
        if not b:   # poucas moedas: empurra de volta, duas vezes
            h=(e('moedas')+.02,e('nada')+.08);n=(5,12);i=int(u>=h[0]+.34);ini=(c2,h[0]+.34)[i];q=rampa(u,ini+.02,ini+.22);em_p=rampa(u,h[i]-.10,h[i]+.02);sa=livre((u-h[i])/.32)*(u>h[i]);P_=PM+V(0,4.5*(1-q)**2,0)+V(.0,0,4.6*sa)+V(0,.9*math.sin(min(1,sa)*math.pi)-5.5*max(0,sa-.62),0)
            L.append(put(monte_m(n[i]),P_,0,1.15));re=1-rampa(u,h[i]+.10,h[i]+.30);cv,_=corvo(NI+V(0,.4,-1.0),t,0,1.,10+26*em_p*re,(10+18*em_p*re,18*math.sin(u*2.4)*(1-em_p),(14 if i else -14)*(1-em_p*re)),0,.0,0,.42,1.0*em_p*re,(0,-.5));L.append(cv);z=sm(x/(c3-c2));sh=0
        else:   # trinta: trava, arregala e grita
            k=min(1,x/.42);gr=rampa(u,e('trinta')+.32,e('trinta')+.46);L.append(put(monte_m(max(4,int(4+26*k))),PM,0,1.35))
            for i in range(12):
                y=(x*2.6-i*.085)
                if 0<y<1: L.append(put(moeda_b(),PM+V(1.4*math.sin(i*2.1),9*(1-y*y)+.8,.8*math.cos(i*1.7)),R=eul(y*400,i*50,y*300),s=.55))
            L.append(corvo(NI+V(0,.4+.35*gr*abs(math.sin(t*16)),-1.4),t,0,1.,6-22*gr,(8-30*gr,0,0),1.35*gr,gr,math.sin(t*22),0 if x>.3 else .3,0,(0,-.4*(1-gr)))[0]);z=sm(x/(c4-c3));sh=.16*gr
        return tela(J_(*L),NI+V(1.6-1.6*z,6.4,22.5-1.0*z if not b else 26-1.6*z),NI+V(0,2.7 if not b else 3.6,0),43,'penha',[(*(NI+V(-3,6,8)),1.05,.78,.54,11),(*(NI+V(4,3,7)),.8,.58,.46,10)],t=t,ext=16,cen=cen,shake=sh)
    chao_=[put(pedra_c(14,16,9),(0,0,4)),*base]
    if u<c5:   # a chave cai em pe na palma da mao dele
        x=u-(e('chave')-.02);p=idle(t,spine=(-2,0,0),head=(-18+24*rampa(x,-.05,.12),-10*rampa(x,-.05,.12),0));q,W=dk(p,mixe(expr('curioso',oy=.12),expr('surpreso',ab=.25,sorr=.9),rampa(x,-.05,.10)),(.9,-.10*max(0,1-abs(x-.06)/.08),5.4),6,t,wind=.6,hand=(('R',(-1.60,4.75-.35*max(0,1-abs(x-.07)/.10),1.90)),('L',(1.75,4.0,.6))),maos={'R':'aberta'},pulso=palma_cima())
        hp=palma(W,'R',.16,.30)[0];y=max(0,-x);K=hp+V(0,1.36*.8+1.0*y+34*y*y,.0);R=eul(0,18+900*y,560*y)@rot('z',6*math.exp(-max(0,x)*5)*math.sin(x*26)*(x>0));L=[*chao_,q,put(chave_v(),K,R=R,s=.8),ferrugem(K,x,16,3),ferrugem(K,u-e('enferrujada'),22,7),burst(hp+V(0,.2,0),x,18,'#ffd27a',4,7,.10,.4)];z=sm((u-c4)/(c5-c4));eye=V(-2.2+.7*z,7.6,21.6-2.6*z)
        L.append(brilhinho(K+V(-.4,.9,.4),max(0,1-abs(x-.75)/.45),eye,.42,'#ffe6b0',t*50));return tela(J_(*L),eye,(.2,6.9,5),40,'penha',[(-3,9,13,1.1,.82,.58,11),(3,7,12,.7,.52,.42,9)],t=t,ext=15,cen=(0,6,3))
    # bastavam vinte e seis: as quatro que sobraram estao no bico do corvo
    x=u-c5;vi=rampa(u,e('vinte')-.05,e('vinte')+.22);p=idle(t,spine=(0,22*vi,0),head=(-4-4*vi,36*vi,0));q,W=dk(p,mixe(expr('feliz'),expr('vazio',pal=.35,ab=.0,sorr=-.6),vi),(-2.2,0,6.6),4,t,wind=.5,hand=(('R',(-1.70,4.95,1.70)),('L',(1.75,4.0,.6))),maos={'R':'punho'},pulso={'R':cabo('R',(0,1,0),(.4,0,1))})
    kv=pega(W,'R',chave_v(),.75,.90,20);tz=join(*[put(moeda_b(),(.42*(i-1.5),-.30-.14*(i%2),.05*i),12*i,.34) for i in range(4)]);pe=rampa(u,e('bastavam')-.10,e('bastavam')+.15);cv,bp=corvo(NI+V(3.2,.4,2.4),t,-22,1.,14,(16,-16+30*vi*math.sin(max(0,u-e('vinte'))*3),18*pe),.35,.12*vi*abs(math.sin(t*9)),0,.10+.35*vi,0,(-.7+1.3*vi,.3*vi),tz if pe>.2 else None)
    z=sm(x/(D-c5));eye=V(-.6+.8*z,8.4,32.0-1.6*z);return tela(J_(put(pedra_c(26,7.5,4.6),NI+V(3.2,0,2.4)),put(ninho_(),NI+V(3.2,0,2.4)),serra_(),put(pedra_c(14,16,9),(0,0,4)),q,kv,cv,brilhinho(bp+V(.2,-.2,.6),pe*(.5+.5*math.sin(t*7)),eye,.9,'#ffd27a',t*40)),eye,(.4,8.4,1),44,'penha',[(-4,9,16,1.05,.78,.56,13),(5,13,8,.95,.68,.5,13)],t=t,ext=20,cen=(1,8,0))
@unico
def luneta_():
    from pistas import luneta
    return luneta()
# ---- 14. a porta abre
def s_abriu(u,D,t):
    e=em_('abriu');c1=e('abre')-.06;c2=e('lá')-.12;c3=e('tava')-.05
    if u<c1:   # a chave gira, a ferrugem cai
        g=-90*rampa(u,.16,.46);o=V(-1.45,0,4.6);p=idle(t*.5,spine=(4,0,0),head=(4,-10,0));P_=V(0,FURO[1]+.38,.44);cK=P_+V(0,0,1.02);h=no_tronco(p,cK+V(.10,-.10,1.02),o,180);q,W=dk(p,None,tuple(o),180,t,wind=.15,hand=(('R',h),),maos={'R':'pinca'},pulso={'R':(tuple(rot('z',-.45*g)@V(-.25,.15,1)),tuple(rot('z',-.45*g)@V(.9,-.2,.2)))})
        k=.9+.9*rampa(u,.38,.55);z=sm(u/c1);return tela(J_(beco(t),porta_(0,k,t,1.+.6*(k-.9)),q,put(chave_v(),cK,R=rot('z',g)@rot('x',90)@rot('y',90),s=.82),ferrugem(cK+V(0,0,-.3),u-.16,30,5,.8),ferrugem(cK,u-.30,24,8,.7)),(6.0-.3*z,8.2,15.0-.9*z),(-.55,6.7,3.5),42,'viela',[*luz_beco(t),*luz_p(1.5*k,t),(1.5,7.4,3.4,1.5*k,.95*k,.36*k,4.5),(4,8,7,.6,.46,.40,7)],t=t,ext=10,cen=(0,6,2),v=.5)
    FI=((-3.7,10.6,'moca','paladino'),(3.6,10.6,'jovem','ladino'),(-1.7,16.2,'velho','sacerdote'),(2.1,20.2,'touca','xama'),(-6.2,15.4,'aba','cacador'),(6.2,15.8,'mulher','mago'),(-3.4,21.6,'ferreiro','guerreiro'),(5.4,22.0,'loiro','novato'))
    if u<c2:   # abre devagar, e a luz toma o beco
        ab=88*sm((u-c1+.12)/(c2-c1+.05));k=ab/88;z=(u-c1)/(c2-c1);L=[beco(t),porta_(ab,1.3,t,1.3),varanda_(),put(cavaleiro_c(),CAV,14),sol_g(-2,34,34)]
        q,_=dk(pm(idle(t,head=(-4,-14,0)),dict(idle(t),spine=(-6,0,0),head=(-8,-14,0),armL=(-20,0,24),armR=(-20,0,-24)),k),None,(-3.0-.5*k,0,4.4+1.4*k),172,t,wind=.3+1.0*k);L.append(q);mo=clima('viela','varanda',.62*k);g=CAV+V(-.2,8,2.6);cam_=((1.6-.8*z,7.0,29.0-3.0*z),(-.1,6.4,0),43)
        return raios(tela(J_(*L,motes(t,60,(0,6,5),(9,11,12),6,'#ffd27a',.07,1.6)),(1.6-.8*z,7.0,29.0-3.0*z),(-.1,6.4,0),43,mo,[*luz_beco(t,1-.5*k),(0,6,2.6,2.6*k,1.6*k,.60*k,13),(1,4,9,.9*k,.55*k,.20*k,12)],t=t,ext=22,cen=(0,6,4),luz=[([(-MEIA,.02,.1),(MEIA,.02,.1),(MEIA+3.4*k,.02,17),(-MEIA-3.4*k,.02,17)],(1.,.72,.32),.42*k,46)]),cam_,g+V(0,1,-3),.62*k,t,alc=1.1,cor=(1.,.74,.36))
    if u<c3:   # o rosto de cada um
        x=u-c2;z=sm(x/(c3-c2));L=[viela_()];ks=lambda i:rampa(x,-.05+.05*i,.20+.05*i)
        for i,(xx,zz,n,tr) in enumerate(FI): L.append(aventureiro(n,tr,pm(vive(n,t,i),dict(vive(n,t,i),head=(-8,0,0)),ks(i)),mixe(expr('neutro'),expr('surpreso',ab=.2,sorr=.7),ks(i)),(xx,0,zz),180-xx*3,t,1.,i)[0])
        q,_=dk(idle(t,head=(-4,0,0)),expr('surpreso',ab=.12,sorr=.8),(-.2,0,8.6),180,t,fala=False,wind=1.);L.append(q);return tela(J_(*L,motes(t,50,(0,6,6),(9,10,12),6,'#ffd27a',.06,1.6)),(.5-.7*z,8.2,-9.8+.9*z),(-.1,6.2,9),48,clima('viela','varanda',.30),[(0,8,-1,1.7,1.1,.46,17),(0,5,5,.55,.36,.15,13),(0,9,16,.8,.54,.28,12)],t=t,ext=22,cen=(0,6,11))
    x=u-c3;z=sm(x/(D-c3));ti=rampa(u,e('fãs')-.10,e('queriam')+.25);w=1-rampa(x,.55,1.05);o=V(-2.7,0,mix(4.0,1.9,min(1,x/1.05)));p=pm(idle(t,spine=(1,0,0),head=(-7+10*ti,0,0)),walk(x*7,.6),w);H=rota([(0,(-1.75,3.9,.5)),(.45,(-1.75,8.05,.95)),(.60,(-1.75,8.05,.95)),(1,(-.72,5.25,1.72))],ti)   # tira o chapeu
    q,W=dk(p,None,tuple(o),180,t,wind=.9,sem=('hat',) if ti>.46 else (),hand=(('R',tuple(H)),) if ti>.01 else (),maos={'R':('solta','pinca',min(1,ti*3))},pulso={'R':((.35,.35,.8),(.75,-.3,-.35),max(.01,min(1,ti*2.2)))});L=[varanda_(True),put(cavaleiro_c(),CAV+V(.9,0,0),6),sol_g(-9+3*z,38-3*z,42),q,passaros_(t)]
    if ti>.46: k=rampa(ti,.46,1);A,b=W['head'];a0=V(0,8.92,-.02)@A.T+b;hh=palma(W,'R',.10,.45)[0];S_=W['spine'][0];R=A@(rot('x',72*k)@rot('z',0));L.append(put(chapeu(),mix(a0,hh+S_@V(.55,-.15,.45),k)+V(0,.35*math.sin(k*math.pi),0),R=R))
    eye=mix((1.9,5.6,22.5),(1.4,6.3,19.0),z);g=CAV+V(-.2,8,2.6);return tela(J_(*L,motes(t,60,(0,7,-6),(16,14,14),6,'#ffd27a',.07,1.5)),eye,mix((-.9,7.2,-8),(-.6,7.6,-8),z),46,'varanda',[(-3,8,7,.45,.30,.18,8),(*(g+V(0,3,-7)),2.8,1.5,.45,11)],t=t,ext=22,cen=(0,5,-6))
def passaros_(t): return join(*[passaro((-26+9*i+5*t%60-20,34+3*math.sin(i*2.),-90-6*i),t+i*.3,1.,80,2.2,'#2a1c24','#2a1c24') for i in range(5)])
# ---- 15. a fogueira que ja existe, com a chave girando nos dedos e mais um viajante a cada volta
RODA=[('jovem','ladino',-4.6,-8.0,34),('velho','sacerdote',-.4,-9.4,14),('mulher','mago',3.0,-6.0,-4)]   # sentados do outro lado: a camera descobre um, depois outro, e outro
@unico
def tora_():
    m=M();osso(m,V(-2.0,-.62,-.25),V(2.0,-.62,-.25),1.12,1.05,srgb('#4a2f22'),9);return static(m)
def com_roda(s,q,F):
    c=q[0].mean(1);m=~((np.hypot(c[:,0]-9.0,c[:,2]-13.9)<2.0)&(c[:,1]>-.45));q=(q[0][m],q[1][m],q[2][m])   # com a camera mais longe ela passaria por dentro desta coluna, que so existe atras dela
    u,D,t=s.u,s.D,s.t;W=mats(sitp(t,**gesto(t,.8,-42,-28)),(-.9,0,-1.0),38);h=palma(W,'R',.16,.34)[0];L=[q,put(chave_v(),h+V(0,.62,0),R=rot('y',t*210)@rot('z',10*math.sin(t*2)),s=.62)]
    for i,(nm,tr,x,z,yw) in enumerate(RODA):
        n,_=aventureiro(nm,tr,sitp(t+i,head=(4+3*math.sin(t*1.3+i),6*math.sin(t*.9+i*2),4*math.sin(t*.7+i)),armL=(-20,0,-3),armR=(-20,0,3)),'feliz' if i!=1 else 'sereno',(x,0,z),yw,t+i,k=i);L+=[n,put(tora_(),(x,0,z),yw)]
    return join(*L),[*F,(-1.5,5.5,-4.5,.62,.36,.20,11)]
# ---- 16. conta ou guarda? O fim emenda no gancho
def s_conto(u,D,t):
    e=em_('conto-ou-guardo');c1=e('conta')-.14;c2=e('pera')-.12;c3=e('sempre')-.06;tt=u-D;OX=XG
    if u<c1:   # fecha a porta, guarda a chave na mao, e confere se tem alguem olhando
        ab=58*(1-livre((u-.05)/.42)**1.5);ba=u-.47;vi=rampa(u,.70,1.05);ol=rampa(u,1.25,1.5);fi=rampa(u,e('sozinho')-.35,e('sozinho')-.05);o=V(-.9,0,mix(4.6,3.6,rampa(u,.05,.45)));p=idle(t,spine=(6*(1-vi),0,0),head=(-2,48*math.sin((u-1.25)*3.6)*ol*(1-fi),0));A=no_tronco(p,(-.55,5.6,mix(1.5,.85,rampa(u,.05,.45))),o,180);yaw=180-172*vi
        q,W=dk(p,mixe(expr('curioso',ox=.10*math.sin((u-1.25)*3.6)),expr('ironico',sorr=.8),fi),tuple(o),yaw,t,wind=.3,hand=(('L',tuple(mix(V(-.0,5.5,2.2),(1.75,3.9,.5),rampa(u,.50,.75)))),('R',(-1.65,5.0,1.75))),maos={'L':('aberta','solta',rampa(u,.5,.7)),'R':'punho'},pulso={'L':((0,1,.2),(0,0,1),max(.01,1-rampa(u,.50,.75))),'R':cabo('R',(0,1,0),(.4,0,1))})
        k=1.1*(1-.0*vi);z=sm(u/c1);return tela(J_(beco(t),porta_(ab,k,t,.9),varanda_() if ab>1 else None,q,pega(W,'R',chave_v(),.75,.90,20),poeirao((0,.1,1.0),ba,14,4,.2,.7,'#a89a90',.4)),(-1.6+1.6*z,6.8,23.0+6.5*z),(-.6+.5*z,6.2+.3*z,4),42,'viela',[*luz_beco(t),*luz_p(1.3*k,t),(-2.5,8,13,.95,.70,.50,11)],t=t,ext=18,cen=(0,6,5),shake=.20*max(0,1-abs(ba-.03)/.10),luz=[chao_luz(1.)])
    if u<c2:   # as duas placas
        x=u-c1;h1,h2=e('conta')+.10,e('guarda')+.10;PL=V(OX,0,1.1);cai_=lambda h:(lambda y:(-14*(-y/.24) if y<0 else -.55*math.exp(-6*y)*abs(math.cos(y*13))))(max(-.24,u-h));gi=lambda h,h_:7*math.exp(-2.2*max(0,u-h))*math.sin(max(0,u-h)*7)*(u>h)+5*math.exp(-4*max(0,u-h_))*math.sin(max(0,u-h_)*16)*(u>h_)
        k1,k2=e('conto'),e('guardo');L=[cenario_g(0)]
        for s,h,w,h_ in((-1,h1,'CONTO',k1),(1,h2,'GUARDO',k2)):
            if u>h-.24: ac=max(0,1-abs(u-h_-.18)/.30);L.append(tint(put(xf(placa_m(w,4.9,1.9,'#8d5f38' if s<0 else '#6a4a6a','#ffe9b8',1.15,9.0),rot('z',gi(h,h_))),PL+V(s*2.85,23.3-cai_(h),.4)),'#ffc45a',.35*ac,.5*ac))
        ol=rampa(u,h1-.02,h1+.2)*(1-rampa(u,h2-.05,h2+.05));ol2=rampa(u,h2,h2+.2)*(1-rampa(u,e('comenta')-.2,e('comenta')));ap=rampa(u,e('comenta')-.15,e('comenta')+.05)*(1-rampa(u,k1-.12,k1+.02));l1=rampa(u,k1-.10,k1+.05)*(1-rampa(u,k2-.14,k2));l2=rampa(u,k2-.08,k2+.06)*(1-rampa(u,k2+.42,k2+.58));es=rampa(u,k2+.40,k2+.75)
        p=idle(t,spine=(0,0,0),head=(-22*(ol+ol2)*.8-6*(l1+l2)+6*ap,-34*ol+34*ol2-28*l1+28*l2,0));HR=mix((-1.65,5.0,1.75),(-1.62,4.7,-.55),es);HL=mix(mix((1.75,3.9,.5),(.75,4.55,2.05),ap),(1.62,4.5,-.55),es);hy=.5*(l1-l2)
        q,W=dk(p,mixe(expr('curioso'),expr('medo',ab=.0,sorr=.55,ox=.12*math.sin(u*7)),es),(OX,0,5.2),0,t,wind=.3,fala=True,hand=(('R',tuple(V(*HR)+V(0,hy*(1-es),0))),('L',tuple(HL))),maos={'R':'punho','L':('solta','apontar',ap) if es<.1 else 'punho'},pulso={'R':cabo('R',tuple(mix((0,1,0),(.5,.8,-.2),es)),(.4,0,1)) if es<.5 else cabo('R',(.75,.6,0),(.3,0,-1)),'L':((0,-1,.55),(0,-.4,-1),max(.01,ap))});L+=[q,pega(W,'R',chave_v(),.75,.90,20)]
        z=sm(x/(c2-c1));return tela(J_(*L),(OX+.5-.5*z,7.2,28.6-1.4*z),(OX,7.4,3),45,'murada',[(OX-4,9,15,.95,.68,.46,14),(OX+5,8,12,.6,.44,.36,12)],t=t,ext=18,cen=(OX,6,4))
    lg=rampa(u,e('essa',1)-.05,e('essa',1)+.25)*(1-rampa(u,D-1.0,D-.62));tr=rampa(u,e('essa',1)-.15,e('essa',1))*(1-rampa(u,c3-.1,c3+.1));pi=lg*(.75+.25*math.sin(t*17));lz=lambda x0:[lum((lambda m:(m.quad(V(x0-3.9,.03,.24),V(x0+3.9,.03,.24),V(x0+3.9,.42,.12),V(x0-3.9,.42,.12),srgb(OURO_L),'x',v=0),static(m))[1])(M()),2.6*pi)] if pi>.03 else []
    if u<c3:   # encosta na parede, e ela treme
        x=u-c2;en=rampa(x,.0,.30);cg=rampa(u,e('essa',1)-.02,e('essa',1)+.12);tm=.06*math.sin(t*61)*tr;p=dict(idle(t),spine=(-7*en,0,0),head=(-2*en+4*cg,26*rampa(u,e('parede')-.05,e('parede')+.25),0),thighL=(-16*en,0,5),thighR=(-20*en,0,-6),shinL=(8*en,0,0),shinR=(14*en,0,0),bob=-.12*en);q,W=dk(p,mixe(expr('ironico',sorr=.7,pal=.3),expr('surpreso',ab=.12,oy=-.05),cg),(OX+tm,0,mix(3.2,2.55,en)),0,t,wind=.2,hand=(('R',(-1.62,4.7,-.45)),('L',(1.78,4.0,.35))),maos={'R':'punho','L':('solta','aberta',cg)},pulso={'R':cabo('R',(.75,.6,0),(.3,0,-1))})
        pd=[poeirao((OX+dx,8.6+dy,.5),u-e('essa',1)-.12*i,8,3+i,.12,.8,'#a89a90',.35) for i,(dx,dy) in enumerate(((-3,1),(2.6,2.4),(.4,3.4)))];z=sm(x/(c3-c2));return tela(J_(cenario_g(0),q,pega(W,'R',chave_v(),.75,.90,20),*lz(OX),*pd),(OX+2.6-.8*z,6.6-.5*z,24.0-2.2*z),(OX+.1,5.5-.4*z,1),43,'murada',[(OX-4,9,14,.90,.64,.44,13),*[(OX+a,.55,1.3,2.0*pi,1.2*pi,.40*pi,5.5) for a in(-2.5,0,2.5)]],t=t,ext=18,cen=(OX,5,3),shake=.10*tr)
    # vira devagar e poe a mao na pedra. O ultimo quadro e o primeiro do gancho
    x=u-c3;vi=rampa(u,c3+.02,D-.30);mk=rampa(u,D-.72,D-.12);q,o,W=don_gancho(min(tt,-.0),t,expr('sereno',ox=.05),mk,(0,-30*(1-vi)*(1-mk),0),0.)
    if vi<.999:
        p=idle(t,spine=(3,0,0));al=o+V(1.05,4.85+.12*math.sin(tt*4.2),-ZG+.30);yw=mix(8,90,vi);h=mix(V(1.75,3.9,.5),no_tronco(p,al,o,90),mk);p['head']=(p['head'][0],p['head'][1]+44*(1-vi)*rampa(x,-.1,.15),p['head'][2]);q,W=dk(p,expr('sereno',ox=.05),tuple(o),yw,t,fala=False,wind=.22,hand=(('L',tuple(h)),),maos={'L':('solta','aberta',mk),'R':'solta'},pulso={'L':((-.05,1,.55),(1,.05,.05),max(.01,mk))})
    z=rampa(u,c3,D-.35);eye=mix(CAMG[0]+V(4.5,.2,9.0),CAMG[0],z);at=mix(CAMG[1]+V(-1.0,-.2,.6),CAMG[1],z);F=[(-15,8,10,.55,.36,.28,16)]+([(OX+a,.55,1.3,2.0*pi,1.2*pi,.40*pi,5.5) for a in(-2.5,0,2.5)] if pi>.03 else []);return tela(J_(cenario_g(0),q,*lz(OX)),eye,at,43,'murada',F,t=t,ext=27,cen=(-4,6,2))
SC={
 'porta':s_porta,
 'castelo-novo':s_castelo_novo,
 'beco':s_beco,
 'modo-foto':s_modo_foto,
 'fila':s_fila,
 'silencio':s_silencio,
 'escalada-falha':s_escalada,
 'postal':s_postal,
 'moeda':s_moeda,
 'setenta-e-nove':s_setenta,
 'espelhado':s_espelhado,
 'mutirao':s_mutirao,
 'corvo':s_corvo,
 'abriu':s_abriu,
 'fogueira':usa('fogueira',com=com_roda,perto=.78),
 'conto-ou-guardo':s_conto,
}
EMO={'porta':'surpreso curioso','castelo-novo':'sereno feliz confiante confiante','beco':'curioso surpreso curioso','modo-foto':'ironico confiante curioso surpreso','fila':'triste feliz bravo ironico','silencio':'serio triste','escalada-falha':'curioso curioso medo','postal':'ironico bravo','moeda':'determinado triste curioso surpreso','setenta-e-nove':'confiante feliz surpreso','espelhado':'curioso curioso','mutirao':'determinado feliz determinado','corvo':'curioso curioso triste surpreso vazio','abriu':'curioso surpreso','fogueira':'sereno feliz sereno curioso feliz','conto-ou-guardo':'curioso confiante curioso surpreso'}
CLARO,OURO_T=(255,240,214),(255,206,92)
def titulos(a,name,u,D,t):
    if name=='porta' and 1.58<=u<2.60:
        im=a.astype(np.float32);al=1-rampa(u,2.46,2.59)
        for h,x,y in((1.60,'NUNCA',250),(1.78,'ESTEVE',420),(1.96,'AQUI',590)): im=bate(im,x,y,170,u-h,OURO_T if x=='AQUI' else CLARO,al)
        return np.clip(im,0,255).astype(np.uint8)
    if name=='castelo-novo':
        for p,x,cy in(('demon',"DEMON'S",230),('souls','SOULS',400)):
            h=em(name,p)-.04;f=em(name,'com')-.05
            if h<=u<f: a=np.clip(bate(a.astype(np.float32),x,cy,170,u-h,CLARO,1-rampa(u,f-.18,f-.01)),0,255).astype(np.uint8)
    if name=='setenta-e-nove':
        h=em(name,'shadow')-.04;c3=em(name,'setenta')-.42;f=em(name,'e',4)-.05
        if h<=u<c3: return np.clip(bate(bate(a.astype(np.float32),'SHADOW OF THE',220,96,u-h,CLARO),'COLOSSUS',350,150,u-em(name,'colossus')+.04,OURO_T),0,255).astype(np.uint8)
        if c3+.05<=u<f: n=int(round(79*min(1,max(0,(u-c3-.05)/(em(name,'moedas')+.15-c3)))));y=u-em(name,'moedas')-.15;return np.clip(bate(a.astype(np.float32),str(max(1,n)),300,330,y if y>0 else 9e-1,OURO_T if n>=79 else CLARO,1-rampa(u,f-.16,f-.01),e0=.35),0,255).astype(np.uint8)
    if name=='mutirao':
        h=em(name,'ao')-.05
        if u>=h: return ao_vivo(a,u-h,t)
    if name=='corvo':
        c2=em(name,'com')-.12;c3=em(name,'com',1)-.12;c4=em(name,'devolve')-.10;c5=em(name,'depois')-.12;h1,h2=em(name,'moedas')+.36,em(name,'nada')+.42;im=a.astype(np.float32)
        if c2<=u<c3:
            n,x,no=('5',u-c2-.20,em(name,'moedas')+.02) if u<h1 else ('12',u-h1-.06,em(name,'nada')+.08);im=bate(im,n,300,300,x,(224,72,52) if u>no else CLARO,1)
        elif c3<=u<c4: k=min(1,(u-c3)/.42);im=bate(im,str(int(12+18*k)),280,340,u-c3-.42 if k>=1 else .5,OURO_T if k>=1 else CLARO,1)
        elif u>=c5:
            v=em(name,'vinte')-.03;b=em(name,'bastavam')
            if u<v:
                im=bate(im,'30',300,300,u-c5+.2,CLARO,1);x=min(1,max(0,(u-b)/.16));W,H=pecas.W,pecas.H;s=W/1080
                if x>0: cv2.line(im,(int(330*s),int(350*s)),(int((330+420*x)*s),int((350-100*x)*s)),(224,60,44),max(2,int(26*s)),cv2.LINE_AA)
            else: im=bate(im,'26',300,340,u-v,OURO_T,1)
        return np.clip(im,0,255).astype(np.uint8)
    return a
def ao_vivo(a,x,t):
    """selo de transmissao ao vivo, no alto"""
    from PIL import Image,ImageDraw
    from objetos import CZ
    W=pecas.W;s=W/1080;k=min(1,x/.10);b=Image.fromarray(a).convert('RGBA');o=Image.new('RGBA',b.size,(0,0,0,0));d=ImageDraw.Draw(o);f=CZ(int(66));cy=int(250*s);w=f.getlength('AO VIVO');l=int(W/2-(w+70*s)/2);al=int(255*k)
    d.rounded_rectangle((l-34*s,cy-58*s,l+70*s+w+34*s,cy+58*s),26*s,fill=(176,30,28,al));r=19*s*(1 if math.sin(t*7)>-.3 else .55);d.ellipse((l+20*s-r,cy-r,l+20*s+r,cy+r),fill=(255,244,226,al));d.text((l+70*s,cy),'AO VIVO',font=f,fill=(255,244,226,al),anchor='lm');b.alpha_composite(o);return np.asarray(b.convert('RGB'))
CORTE=.35
RI='3d/porta_ri'   # o risinho da porta: sempre o mesmo som, junto com a luz de baixo piscando
def _ev_porta(d):
    e=em_('porta')
    return [('3d/bota_pisa',.12+.36*i,.34) for i in range(3)]+[('riser',BUM-.60,.30,.62),('3d/explode',BUM-.02,.85),('impact',BUM,1.05),('3d/pedra_cai',BUM+.10,.55,1.4)]+[('3d/batida',h,v) for h,v in((1.60,.50),(1.78,.50),(1.96,.75))]+[('3d/lata_treme',2.64,.36,.95),('3d/bota_pisa',2.70,.40),('whoosh',3.60,.50),('3d/batida',3.96,.80),('3d/lata',3.97,.22,.6),(RI,4.02,.60),(RI,e('nunca')-.24,.42),('riser',d-1.20,.34,1.18),('whoosh',d-.62,.60)]
def _ev_castelo(d):
    e=em_('castelo-novo');c1=e('demon')-.04;c2=e('mas')-.10;a1=e('jogou')-.28;a2=e('cada')-.36
    return [('3d/pagina',.20+.108*i,.50) for i in range(11)]+[('impact',1.30,.62),('3d/batida',c1,.60),('3d/batida',e('souls')-.04,.75),('3d/monta',c1+.20,.55),('3d/monta',c1+1.25,.50),('3d/monta',c1+2.25,.42),('3d/sobe',c1+.10,.22,2.6),('3d/cura',e('com')-.10,.24,1.4)]+[x for h in(c2+.62,a1+.58,a2+.62) for x in(('3d/risca',h-.08,.50),('3d/plim',h,.46))]+[('3d/bota_pisa',c2+.10+.42*i,.28) for i in range(int((d-c2)/.42))]
def _ev_beco(d):
    e=em_('beco');b1=e('bate')+.10;b2=e('saída')+.12;so=e('some')-.12;c3=e('atrás')-.06;c4=e('não')-.30
    return [('3d/grilos',0,.20,2.0),('whoosh',b1-.22,.28),('blade',b1,.45),('3d/toc',b1,.80),('whoosh',b2-.22,.28),('blade',b2,.35),('3d/toc',b2,.80),('3d/fumaca_',so-.05,.80),('3d/petalas_',so+.10,.45,1.0),('impact',c3,.55),('3d/luz_desce',c3,.40,1.4),('3d/papelada',c4+.02,.28,.4),('3d/pagina',c4+.44,.70),('3d/duvida',c4+.86,.30),(RI,c4+1.27,.55)]
def _ev_foto(d):
    e=em_('modo-foto');c1=e('só')-.10;fl=e('foto')+.04;c2=e('foto',0,True)+.06;c3=e('tinha',1)-.10
    return [('3d/lata_treme',.05,.45,.62),(RI,e('claro')+.10,.58),('whoosh',c1,.30),('3d/tique',fl-.02,.85),('3d/golpe_luz',fl,.32,.6),('3d/catraca',c2+.08,.26,1.0),('3d/toc',c2+.10,.35),('3d/liga',c3,.34,.8),('3d/plim',e('brilhando')-.04,.62),('3d/plim',e('lá')-.05,.55),('3d/coracao',e('lá')+.05,.45)]
def _ev_fila(d):
    e=em_('fila');c1=e('um')-.08;c2=e('bateram')-.10;c3=e('teve')-.10;c4=e('pra',0,True)+.02;b=[e(*w) for w in AT]
    return [('3d/corrida',0,.50,1.35),('3d/turba',.05,.34,1.8),('3d/duvida',.46,.34)]+[x for i in range(6) for x in(('3d/lata',c1+.40*i,.24,.28),('3d/petalas_',c1+.40*i,.24,.25))]+[('3d/fanfarra',c1+2.32,.26,.5),(RI,c2-.40,.55)]+[('whoosh',h-.24,.34) for h in b]+[('blade',b[0],.60),('impact',b[0],.70),('3d/batida',b[1],1.),('impact',b[1],.55),('3d/toc',b[2],1.),('3d/ricochete',b[2]+.02,.45),('3d/toc',b[3],.90),('3d/duvida',b[3]+.10,.30),(RI,b[1]+.22,.40),(RI,b[3]+.24,.50),('3d/arrasta',c3,.36,1.1),('3d/arrasta',c3+1.20,.36,1.1)]+[('3d/lata',c3+.15+.52*i,.24,.4) for i in range(5)]+[('3d/lata',c4+.20,.34,.8),(RI,c4+1.17,.62)]
def _ev_silencio(d): return [('3d/vento',0,.16,1.95),('3d/petalas_',.35,.26,.7),('3d/pe_descalco',1.72,.26)]
def _ev_escalada(d):
    e=em_('escalada-falha');pu=e('apelou')-.02;c1=e('achou')-.08;c2=e('foi')-.08;c3=e('chegou')-.08;c5=e('invisível')-.02;hit=e('cara')+.02
    return [('3d/ossos',.92,.22,.3),('3d/bota_pisa',.30,.32),('3d/bota_pisa',.66,.32),('whoosh',pu-.05,.55)]+[x for i in range(int((c2-c1)/.374)) for x in(('3d/toc',c1+.12+.374*i,.42),('3d/bip',c1+.20+.374*i,.10))]+[('3d/vento',c1,.42,c3-c1),('3d/corrida',c2,.34,c3-c2),('3d/bota_pisa',c3+.08,.36),('3d/bota_pisa',c3+.40,.36),('3d/plim',e('brilho')-.05,.60),('whoosh',hit-.24,.50),('impact',hit,1.),('3d/vidro',hit,.42),('3d/onda',hit+.04,.34,1.1),('3d/duvida',c5-.30,.30),('3d/lata',c5,.24,.6),(RI,c5+.03,.60)]
def _ev_postal(d):
    e=em_('postal');h=e('postou')+.06;c3=e('que',3)-.10
    return [('3d/pe_descalco',.30,.22),('whoosh',h-.42,.60),('impact',h,1.05),('3d/batida',h,.85),('3d/papelada',h+.05,.32,.6),('3d/plim',e('tesouro')-.04,.60)]+[('3d/carimbo',e(*p)-.02,.55 if w!='AQUI' else .85) for w,p,_,_ in FRASE]+[('3d/vento',c3,.36,1.2),('3d/bota_pisa',c3+.12,.50),('3d/bota_pisa',c3+.44,.50)]
def _ev_moeda(d):
    e=em_('moeda');h=e('quebra')+.12;c1=e('acha')-.12;to=e('barro')-.06;m_=e('valia')+.10
    return [('3d/pe_descalco',.20,.40),('whoosh',.32,.42),('3d/barro',h,.70),('3d/vidro',h,.34),('3d/blocos',h,.55,1.0),('3d/moeda_cai',h+.35,.40,.5),('3d/arrasta',c1+.02,.12,.8),('3d/barro',to,.40),('3d/moeda_cai',to,.55,.7),('3d/mastiga',m_-.02,.50,.28),('3d/petalas_',e('nada')-.02,.34,.5),('3d/duvida',e('nada')+.12,.28),('3d/coracao',e('ela'),.50),('3d/coracao',e('ela')+1.21,.55),('3d/plim',e('também')+.02,.46),('3d/plim',e('igualzinho')-.06,.56),('3d/luz_desce',e('igualzinho')-.06,.38,1.0)]
def _ev_setenta(d):
    e=em_('setenta-e-nove');es=e('estúdio')+.05;c2=e('quando')-.08;s_=e('shadow')-.18;c3=e('setenta')-.42
    return [('3d/toc',es,.85),('3d/arrasta',es+.24,.48,.85),('3d/sopro',e('uma')-.36,.95),('3d/porta',c2+.08,.45,.5),('3d/toc',c2+.40,.70),('whoosh',s_,.45),('3d/passo_gigante',s_+.55,.75,1.2),('3d/batida',e('colossus')-.04,.55),('3d/moedas',c3-.05,.70),('3d/moedas',c3+.75,.62),('3d/coroa',e('moedas')+.15,.42,1.2),('3d/porta',e('abria')+.02,.42,.5),('3d/golpe_luz',e('porta')-.10,.26,.8),('3d/moeda_cai',e('secreta'),.36,.5),('3d/plim',e('secreta')+.18,.62)]
def _ev_espelhado(d):
    e=em_('espelhado');v0=e('mundo')-.12;b=e('contrário')+.02;h1,h2=e('caixas')-.03,e('potes')-.03;p1,p2=e('totalmente'),e('totalmente',1);c1=e('com')-.10
    return [('3d/vento',0,.18,2.8),('3d/plim',e('barro')-.05,.36),('3d/pagina',v0+.02,1.),('whoosh',v0+.10,.55),('3d/riscos_volta',v0,.20,.7),('3d/duvida',e('espelhado')+.30,.34),('3d/bota_pisa',c1+.10,.40),('3d/bota_pisa',c1+.46,.40),('impact',b,.90),('3d/batida',b,.75),('3d/plim',b+.22,.34),('3d/porta',h1-.06,.36,.3),('3d/toc',h1,.75),('3d/moeda_cai',h1+.05,.46,.6),('3d/barro',h2,.62),('3d/moeda_cai',h2+.05,.46,.6),('3d/cura',p1-.05,.46,1.2),('3d/plim',p1+.45,.46),('3d/apaga',p2-.10,.50),('3d/fumaca_',p2-.06,.55),('3d/plim',p2+.55,.46),('3d/coracao',p2+.62,.45)]
def _ev_mutirao(d):
    e=em_('mutirao');c1=e('um')-.12;c2=e('distortion')-.30;hs=[e('um')+.02]+[e('achava')+.12+.20*i for i in range(9)]
    return [('3d/risca',h-.02,.60) for h in(.12,.62,1.05)]+[('3d/petalas_',h+.06,.26,.25) for h in(.62,1.05)]+[('3d/plim',h,.24+.012*i) for i,h in enumerate(hs)]+[('3d/feira',c1,.22,c2-c1),('3d/corrida',c2,.48,d-c2)]+[('3d/moeda_cai',c2+i*(d-c2)/7,.40,.35) for i in range(1,7)]+[('3d/liga',e('ao')-.06,.32,.5)]
def _ev_corvo(d):
    e=em_('corvo');h1,h2=e('moedas')+.02,e('nada')+.08;c2=e('com')-.12;c3=e('com',1)-.12;g=e('trinta')+.32;k=e('chave')-.02
    return [('3d/vento',0,.26,d),('3d/petalas_',.95,.34,.5),('3d/duvida',e('quem')+.10,.32),('3d/pe_descalco',e('corvo'),.20),('3d/toc',e('mora'),.18),('3d/moeda_cai',e('objetos')+.24,.40,.5),('3d/moeda_cai',c2+.20,.50,.5)]+[x for h in(h1,h2) for x in(('3d/toc',h-.02,.70),('3d/arrasta',h,.26,.25),('3d/moedas',h+.16,.42,.55))]+[('3d/moeda_cai',h1+.52,.50,.4),('3d/moedas',c3-.05,.75,.6),('3d/batida',c3+.42,.60),('3d/corvo',g,.95),('whoosh',k-.28,.36),('3d/chave',k,.60,.4),('3d/lata',k,.24,.4),('3d/plim',k+.60,.48),('3d/risca',e('bastavam')-.02,.75),('3d/moeda_cai',e('bastavam')+.16,.34,.4),('impact',e('vinte')-.03,.70),('3d/duvida',e('vinte')+.36,.38)]
def _ev_abriu(d):
    e=em_('abriu');c1=e('abre')-.06;c3=e('tava')-.05
    return [('3d/chave',.12,1.),('3d/toc',.46,.80),('3d/porta',c1-.06,.95),('3d/luz_desce',c1+.10,.62,2.6),('3d/vento',c3,.18,d-c3),('3d/bota_pisa',c3+.22,.30),('3d/bota_pisa',c3+.66,.34),('3d/petalas_',e('fãs')+.10,.34,.6)]
def _ev_conto(d):
    e=em_('conto-ou-guardo');h1,h2=e('conta')+.10,e('guarda')+.10;k1,k2=e('conto'),e('guardo');es=e('essa',1)
    return [('3d/porta',0,.40,.45),('3d/batida',.47,.90),('3d/moeda_cai',.82,.16,.3),('3d/duvida',1.34,.28),('3d/tique',1.70,.22),('3d/tique',2.55,.22)]+[x for h in(h1,h2) for x in(('whoosh',h-.24,.26),('3d/corrente',h-.10,.34,.5),('3d/toc',h,1.))]+[('3d/corrente',k1-.02,.24,.4),('3d/corrente',k2-.02,.24,.4),('3d/pe_descalco',k2+.48,.36),('3d/bota_pisa',e('pera')+.10,.40),('3d/passo_gigante',es-.10,.50,1.),('3d/pedra_cai',es-.05,.34,1.),('3d/luz_desce',es,.26,.9),(RI,es+.62,.50),('3d/bota_pisa',e('sempre')+.05,.34),('3d/bota_pisa',e('foi')+.05,.34),('3d/pe_descalco',d-.16,.26)]
DESC={
 'porta':'O Donecker passeia de costas, com a mão na parede do castelo. As pedras explodem e a porta aparece, enorme, com luz dourada embaixo. Ele puxa com o pé apoiado nela, escorrega e cai sentado; a luz pisca, como um risinho, e a fechadura engole a câmera.',
 'castelo-novo':'As folhas do calendário voam de 2009 a 2020. O castelo velho e cinza troca de pele pedra por pedra, e ele confere a torre, a ponte e a escada com uma lista e uma pena.',
 'beco':'Bocejando, ele bate a espada na parede do beco, duas vezes, só por mania. A parede vira fumaça e a porta está lá. Ele confere a lista, vira a folha, olha o verso: nada de porta.',
 'modo-foto':'Ele sacode o puxador trancado sem surpresa nenhuma, pega uma câmera num bastão, bate uma foto e a ergue por cima do muro. Na telinha, a varanda, o cavaleiro ajoelhado e um brilho, que aparece também nos olhos dele.',
 'fila':'A multidão invade o beco. Um viajante troca de armadura a cada passo, ele bate na porta com espada, machado, lança e até uma colher de pau, e o ferreiro chega arrastando os capacetes de todos os inimigos e faz uma reverência.',
 'silencio':'Todos esperam na frente da porta, sem barulho nenhum. Uma folha seca passa voando, a luz de baixo apaga, e ele murcha até agachar.',
 'escalada-falha':'Uma silhueta sem rosto pula na parede e sobe por pedaços de cenário que somem atrás dela. Corre no vazio em volta do castelo, chega ao lado do brilho e amassa a cara numa parede invisível, que ondula. Lá embaixo, ele tapa os olhos e espia por entre os dedos.',
 'postal':'De mãos na cintura, ele não vê a sombra crescer: um cartão-postal gigante cai do céu e finca no chão. A foto do tesouro, a frase carimbada palavra por palavra, e ele sacudindo o punho para o alto.',
 'moeda':'Ele dá uma cambalhota, quebra um pote e para sentado nos cacos. A moedinha de barro rola em close e tomba. Ele morde para conferir, ela esfarela, e a moeda e a porta pulsam juntas, lado a lado.',
 'setenta-e-nove':'Ele estala os dedos, empurra um baú e sopra a poeira, que vem toda para a câmera. Salta um gigante de pedra em miniatura, chovem 79 moedas, e uma portinha se abre no próprio baú. Ele olha para a moeda de barro, e a ficha cai.',
 'espelhado':'O mundo vira do avesso como uma folha, com as placas escritas ao contrário. Ele anda confiante para a saída e dá de cara na parede. Depois as caixas e os potes, e a moeda que só aparece com tudo branco ou tudo preto.',
 'mutirao':'Ele risca um mural e puxa o barbante. Na planta do castelo, vista de cima, um viajante levanta uma moeda, depois outro, e outro. A silhueta corre de X em X, a sacola engorda, e o selo AO VIVO acende.',
 'corvo':'Com o saco de moedas na mão, ele procura para quem entregar, e o ninho está logo atrás dele. O corvo empurra as poucas moedas de volta duas vezes; com trinta, arregala os olhos, grita, e a chave enferrujada cai em pé na mão dele. Bastavam 26: as quatro que sobraram ficam no bico.',
 'abriu':'A chave gira e solta ferrugem, a porta abre devagar e a luz toma o beco. O rosto de cada viajante se ilumina. Do outro lado, contra o pôr do sol, a armadura ajoelhada, e ele tira o chapéu.',
 'conto-ou-guardo':'Ele fecha a porta, fica com a chave e olha para os lados. As placas CONTO e GUARDO caem. Ele esconde a chave, encosta na parede, e ela treme com uma luz embaixo. Vira devagar e põe a mão na pedra: o último quadro é o primeiro do gancho.',
}
MOMENTO={
 'porta':dict(nunca='a fechadura começa a engolir a câmera'),
 'castelo-novo':dict(demon='corte: o castelo velho, e DEMON\'S no alto',souls='SOULS no alto',com='o título sai',mas='corte: confere a torre',jogou='corte: confere a ponte',cada='corte: confere a escada'),
 'beco':dict(bate='primeira batida da espada',saída='segunda batida',parede_1='corte: ele olha para a parede',some='a parede vira fumaça',atrás='corte: a porta, e o chapéu salta',não='corte: confere a lista e vira a folha'),
 'modo-foto':dict(claro='a luz da porta pisca',só='corte: puxa a câmera no bastão',foto='o flash',foto_fim='corte: a câmera sobe por cima do muro',tinha_1='corte: a telinha',coisa='o brilho começa',brilhando='o brilho fica forte',lá='corte: o brilho nos olhos dele'),
 'fila':dict(um='corte: o desfile de armaduras',bateram='corte: ele bate com cada arma',teve='corte: o ferreiro arrasta os capacetes',pra_fim='corte: a reverência para a porta'),
 'escalada-falha':dict(apelou='a silhueta pula na parede',achou='corte: sobe pelos pedaços de cenário',foi='corte: de longe, corre em volta do castelo',chegou='corte: chega na varanda',ladinho='para ao lado do cavaleiro',brilho='estica o braço para o brilho',e_2='corte: de perto, pelo outro lado',cara='bate na parede invisível',invisível='corte: ele tapa os olhos'),
 'postal':dict(postou='o cartão finca no chão',tesouro='o brilho da foto',queria='corte: a frase entra palavra por palavra',que_3='corte: o punho para o céu'),
 'moeda':dict(quebra='o pote quebra',acha='corte: a moeda rola em close',barro='a moeda tomba',não='corte: ele segura a moeda',valia='a mordida',nada='a moeda esfarela',só='corte: ele congela',ela='a moeda e a porta começam a pulsar',também='o brilho das duas fica forte',existia='ele olha para trás',jogo='ele começa a virar',antigo='ele termina de virar',igualzinho='corte: a moeda e a porta lado a lado'),
 'setenta-e-nove':dict(estúdio='estala os dedos e empurra o baú',aprontado='corte: puxa o ar',uma='sopra a poeira',quando='corte: a tampa abre',shadow='o gigante de pedra salta',colossus='COLOSSUS no alto',setenta='chovem moedas e o contador sobe',moedas='o contador chega a 79',e_4='o contador sai, e a câmera vai para a portinha',abria='a portinha se abre',porta='a luz sai da portinha',secreta='corte: a ficha cai'),
 'espelhado':dict(barro='a moeda brilha',mundo='o mundo vira do avesso',espelhado='tudo do lado contrário',com='corte: anda para a saída',contrário='bate a cara na parede',escondida='corte: a caixa e o pote',caixas='a tampa da caixa abre',potes='o pote quebra',só_2='corte: ele olha a caixa vazia',totalmente='tudo fica branco, e a moeda aparece',totalmente_1='tudo fica preto, e a moeda aparece'),
 'mutirao':dict(um='corte: a planta do castelo, e o primeiro levanta a moeda',achava='os outros levantam, um por um',distortion='corte: a silhueta corre de X em X',ao='o selo AO VIVO'),
 'corvo':dict(quem='ele procura para os lados',pra_1='corte: o corvo no ninho',corvo='a cabeça tomba para um lado',mora='a cabeça tomba para o outro',ninho='pega um anel com o bico',troca='olha para a câmera',objetos='solta o anel',com='corte: poucas moedas',moedas='empurra as cinco de volta',nada='empurra as doze de volta',com_1='corte: as trinta moedas',trinta='o corvo grita',devolve='corte: ele olha para cima',chave='a chave cai em pé na mão dele',enferrujada='solta ferrugem',depois='corte: o corvo com quatro moedas no bico',bastavam='risca o 30',vinte='aparece o 26, e ele olha para o corvo'),
 'abriu':dict(abre='corte: a porta abre',lá='corte: os rostos na luz',tava='corte: a armadura contra o sol',fãs='ele leva a mão ao chapéu',queriam='o chapéu no peito'),
 'conto-ou-guardo':dict(sozinho='para de olhar para os lados',conta='corte: cai a placa CONTO',guarda='cai a placa GUARDO',comenta='aponta para a câmera',conto='a placa CONTO acende',guardo='a placa GUARDO acende, e ele esconde a chave',pera='corte: encosta na parede',essa_1='a parede treme',parede='a luz acende embaixo da parede',sempre='corte: vira devagar',foi='a mão na pedra'),
}
EV={'porta':_ev_porta,'castelo-novo':_ev_castelo,'beco':_ev_beco,'modo-foto':_ev_foto,'fila':_ev_fila,'silencio':_ev_silencio,'escalada-falha':_ev_escalada,'postal':_ev_postal,'moeda':_ev_moeda,'setenta-e-nove':_ev_setenta,'espelhado':_ev_espelhado,'mutirao':_ev_mutirao,'corvo':_ev_corvo,'abriu':_ev_abriu,'conto-ou-guardo':_ev_conto}
def curvas(S,tot):
    """a trilha some no silencio da porta e quando a chave gira; da porta aberta ate o fim da fogueira, so o piano"""
    a=lambda c,*k:S[c][0]+em(c,*k);f=lambda c:S[c][0];z=lambda c:sum(S[c])
    tr=[(0,.40),(BUM-.25,.40),(BUM-.08,.05),(BUM+.05,.70),(2.48,.60),(2.64,.20),(3.55,.20),(3.66,.05),(4.3,.14),(z('porta')-.6,.30),(z('porta')-.05,.10)]
    tr+=[(f('castelo-novo')+.3,.18),(a('castelo-novo','demon')-.1,.20),(a('castelo-novo','demon')+.1,.50),(a('castelo-novo','mas')-.25,.40),(a('castelo-novo','mas'),.18),(z('castelo-novo'),.18),(f('beco')+.5,.12),(a('beco','some'),.12),(a('beco','atrás')-.1,.07),(a('beco','atrás')+.1,.46),(a('beco','não')-.35,.32),(a('beco','não')-.1,.10),(z('beco'),.09)]
    tr+=[(f('modo-foto')+.5,.16),(a('modo-foto','só'),.24),(a('modo-foto','lado'),.24),(a('modo-foto','tinha',1),.12),(a('modo-foto','brilhando'),.30),(z('modo-foto'),.34),(f('fila')+.2,.38),(a('fila','um'),.32),(a('fila','bateram'),.42),(a('fila','teve')-.2,.44),(a('fila','teve'),.22),(a('fila','gratidão'),.16),(z('fila')-.45,.08),(z('fila')-.05,.0),(z('silencio'),.0)]
    tr+=[(f('escalada-falha')+.35,.22),(a('escalada-falha','apelou'),.40),(a('escalada-falha','foi'),.44),(a('escalada-falha','chegou'),.28),(a('escalada-falha','cara')-.18,.24),(a('escalada-falha','cara')-.02,.02),(a('escalada-falha','cara')+.45,.02),(z('escalada-falha'),.10),(f('postal')+.4,.16),(a('postal','postou')-.12,.14),(a('postal','postou')+.02,.03),(a('postal','postou')+.4,.20),(a('postal','queria')-.1,.14),(a('postal','aqui')+.1,.14),(a('postal','que',3),.40),(z('postal'),.30)]
    tr+=[(f('moeda')+.3,.20),(a('moeda','quebra'),.22),(a('moeda','quebra')+.12,.04),(a('moeda','acha'),.12),(a('moeda','não'),.14),(a('moeda','só')-.15,.10),(a('moeda','só'),.02),(a('moeda','também'),.12),(a('moeda','igualzinho'),.34),(z('moeda'),.36),(f('setenta-e-nove')+.4,.20),(a('setenta-e-nove','quando'),.26),(a('setenta-e-nove','setenta')-.4,.42),(a('setenta-e-nove','moedas'),.44),(a('setenta-e-nove','mapa'),.28),(a('setenta-e-nove','porta'),.34),(z('setenta-e-nove'),.22)]
    tr+=[(f('espelhado')+.3,.16),(a('espelhado','mundo'),.16),(a('espelhado','espelhado'),.30),(a('espelhado','contrário')-.1,.24),(a('espelhado','contrário')+.02,.03),(a('espelhado','escondida'),.18),(a('espelhado','só',2),.12),(a('espelhado','totalmente'),.32),(a('espelhado','totalmente',1)-.15,.32),(a('espelhado','totalmente',1)+.1,.05),(z('espelhado'),.07),(f('mutirao')+.2,.34),(a('mutirao','distortion'),.44),(z('mutirao'),.40)]
    tr+=[(f('corvo')+.5,.14),(a('corvo','corvo'),.18),(a('corvo','com'),.14),(a('corvo','com',1),.26),(a('corvo','trinta')+.3,.30),(a('corvo','devolve'),.18),(a('corvo','chave')-.06,.14),(a('corvo','chave')+.06,.38),(a('corvo','depois'),.22),(a('corvo','vinte')-.1,.10),(z('corvo')-.1,.04),(f('abriu')+.4,.03),(a('abriu','abre')-.05,.03),(a('abriu','abre')+.4,.26),(a('abriu','tava'),.10),(a('abriu','tava')+.8,.0),(z('fogueira')-.1,.0)]
    tr+=[(f('conto-ou-guardo')+.5,.14),(a('conto-ou-guardo','sozinho'),.10),(a('conto-ou-guardo','conta'),.24),(a('conto-ou-guardo','comenta'),.28),(a('conto-ou-guardo','pera')-.15,.24),(a('conto-ou-guardo','pera')+.05,.05),(a('conto-ou-guardo','essa',1)-.1,.05),(a('conto-ou-guardo','essa',1)+.25,.30),(tot-.04,.40)]
    fo=[(0,0),(f('fogueira')-.3,0),(f('fogueira')+.3,.36),(z('fogueira')-.4,.36),(z('fogueira')+.1,0),(tot,0)]
    p=a('abriu','lá')-.10;q_=z('abriu')-p;return sorted(tr,key=lambda q:q[0]),fo,[(p,p+14.6,[(0,.33),(q_-.2,.33),(q_+.5,.44),(14.6,.44)])],.03   # o comeco do piano e forte: mais baixo enquanto a armadura aparece
