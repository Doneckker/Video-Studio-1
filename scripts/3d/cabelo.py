"""Cabelo em mechas: cada mecha e uma fita curva com quina no meio, larga na raiz e fina na ponta, com faixa de brilho e ponta virada.
Usado pelo Donecker (don.py) e pela gente (povo.py). Referencia do Donecker: as poses oficiais de public/assets/presenter."""
import numpy as np,math
from eng import srgb
CC=np.array([0,8.0,.05]);CR=np.array([1.24,1.18,1.12])   # centro e raios da cabeca, iguais aos de don.py
def no_cranio(az,el,r=1.): a,e=math.radians(az),math.radians(el);return CC+CR*r*np.array([math.cos(e)*math.sin(a),math.sin(e),math.cos(e)*math.cos(a)])
def na_pele(az,el,r=1.):
    """o mesmo ponto, na superficie de verdade da cabeca, que e mais quadrada que o elipsoide"""
    a,e=math.radians(az),math.radians(el);sp=lambda v:math.copysign(abs(v)**.87,v);return CC+CR*r*np.array([sp(math.cos(e))*sp(math.sin(a)),sp(math.sin(e)),sp(math.cos(e))*sp(math.cos(a))])
def penteado(az0,el0,az1,el1,r0=1.03,rm=1.10,r1=1.05,n=6):
    """curva colada na cabeca pelo caminho mais curto de um ponto a outro: cabelo puxado para um no"""
    D=lambda a,e:np.array([math.cos(math.radians(e))*math.sin(math.radians(a)),math.sin(math.radians(e)),math.cos(math.radians(e))*math.cos(math.radians(a))]);A,B=D(az0,el0),D(az1,el1);g=math.acos(np.clip(A@B,-1,1));L=[]
    for t in np.linspace(0,1,n+1): d=(A*math.sin((1-t)*g)+B*math.sin(t*g))/max(1e-6,math.sin(g));L.append(na_pele(math.degrees(math.atan2(d[0],d[2])),math.degrees(math.asin(np.clip(d[1],-1,1))),(1-t)**2*r0+2*t*(1-t)*rm+t*t*r1))
    return L
def curva(*P,n=6):
    """n+1 pontos de uma curva de Bezier"""
    P=[np.array(p,float) for p in P];k=len(P)-1;return [sum(math.comb(k,i)*(1-t)**(k-i)*t**i*P[i] for i in range(k+1)) for t in np.linspace(0,1,n+1)]
class Tons:
    """escuro, base e brilho de uma cor de cabelo"""
    def __init__(s,base,brilho=None,escuro=None): s.b=np.array(base,float);l=s.b.mean();s.h=np.array(brilho,float) if brilho is not None else s.b*(2.1 if l<.08 else 1.55 if l<.25 else 1.22)+(.012 if l<.08 else 0);s.d=np.array(escuro,float) if escuro is not None else s.b*.52
def mecha(m,P,w,c,r,alto=.55,brilho=1.,j='head',eixo=None,tom=1.,raiz=.72,pb=None,cheia=1.7):
    """P: pontos da curva; w: meia largura; c: Tons; r: sorteio; eixo: ponto de onde a mecha se afasta (o meio da cabeca); cheia: 1 afina desde cedo, 2 so na ponta"""
    P=np.array(P,float);n=len(P)-1;X=CC if eixo is None else np.array(eixo,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;R_=[];tom=tom*r.uniform(.88,1.12);b0=(.35 if pb is None else pb)+r.uniform(-.05,.05)
    for i,p in enumerate(P):
        t=i/n;o=p-X;o-=T[i]*(o@T[i]);o/=np.linalg.norm(o)+1e-9;s=np.cross(T[i],o);f=(raiz+(1-raiz)*min(1,t/.32))*(1-max(0,(t-.32)/.68)**cheia);W=w*f;R_.append((p-s*W,p+o*W*alto,p+s*W,p-o*W*.22))
    for i in range(n):
        t=(i+.5)/n;a,b=R_[i],R_[i+1];e=mixc(c.d,c.b,min(1,.45+t*1.6))*tom;h=brilho*math.exp(-((t-b0)/.17)**2)
        for k,q,z in((0,1.16,.62),(1,.70,.10)):   # os dois lados da quina: um pega mais luz
            co=mixc(e*q,c.h*tom,min(1,h*z));A,B,C,D=a[k],a[k+1],b[k+1],b[k]
            if i<n-1: m.tri(A,B,C,co,j);m.tri(A,C,D,co*.97,j)
            else: m.tri(A,B,b[1],co,j)
        for k in(2,3):
            A,B,C,D=a[k],a[(k+1)%4],b[(k+1)%4],b[k]
            if i<n-1: m.tri(A,B,C,c.d*tom,j);m.tri(A,C,D,c.d*tom,j)
            else: m.tri(A,B,b[1],c.d*tom,j)
def mixc(a,b,k): return a*(1-k)+b*k
def rente(az0,el0,az1,el1,r0=1.04,rm=1.17,r1=1.12,n=6,vira=0.):
    """curva que acompanha a cabeca, de (az0,el0) a (az1,el1). rm: estufa no meio; r1: quanto a ponta se afasta; vira: graus que a ponta sobe"""
    L=[]
    for t in np.linspace(0,1,n+1): L.append(no_cranio(az0+(az1-az0)*t**1.35,el0+(el1-el0)*t+vira*t**4,(1-t)**2*r0+2*t*(1-t)*rm+t*t*r1))
    return L
def casco(m,c,frente=44,baixo=-36,careca=False,j='head'):
    """fundo escuro por baixo das mechas, ate a linha do cabelo: testa, tempora, volta da orelha e nuca. E ele que nao deixa aparecer pele entre as mechas"""
    linha=lambda az:np.interp(az,[0,38,56,68,76,82,95,102,180],[frente,frente-2,min(frente,28),8,2,8,8,baixo+6,baixo]);n=48;H=[]
    for k in range(n):
        az=360*k/n+3.75;a=abs((az+180)%360-180);e0=linha(a);e1=88 if not careca else max(e0,20*min(1,max(0,(a-96)/14)));H.append([na_pele(az,e0+(e1-e0)*q,1.018) for q in(0,.14,.28,.42,.56,.70,.85,1)])
    for A,B in zip(H,H[1:]+H[:1]):
        if careca and (np.linalg.norm(A[-1]-A[0])<.05 or np.linalg.norm(B[-1]-B[0])<.05): continue
        for q in range(7): m.tri(A[q],B[q],B[q+1],c.d,j);m.tri(A[q],B[q+1],A[q+1],c.d*.96,j)
        if not careca: m.tri(A[7],B[7],na_pele(0,90,1.018),c.d,j)
def topo(m,c,r,n=9,el1=30,w=.50,rr=1.08,gira=30,pula=lambda az:False,brilho=.7):
    """mechas que saem do redemoinho e descem para todos os lados, uma por cima e outra por baixo"""
    for k in(1,0):
        for i in range(k,n,2):
            az=360*i/n+r.uniform(-6,6)
            if pula((az+180)%360-180): continue
            mecha(m,rente(az-gira,82,az,el1+r.uniform(-8,4),1.02,rr+.05-.05*k,rr-.03*k),w,c,r,.36,brilho,raiz=.35,tom=1-.14*k)
def sob_chapeu(m,n0):
    """empurra para dentro o cabelo que furaria o chapeu de palha (o mesmo cone de don.py), a partir do triangulo n0"""
    a=math.radians(-11);R=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]);o=np.array([0,8.72,-.02]);P=(np.array(m.t[n0:],float)-o)@R;q=np.hypot(P[...,0],P[...,2]);y=P[...,1]
    lim=np.interp(y,[-.02,.06,.5,.98,1.25,1.4],[1.60,1.30,1.12,.98,.58,.05]);k=np.where((y>-.02)&(q>lim),lim/np.maximum(q,1e-6),1.);P[...,0]*=k;P[...,2]*=k
    teto=np.interp(q,[1.3,1.38,2.12],[9.,.02,-.26]);P[...,1]=np.where((q>1.3)&(k==1)&(y>teto)&(y<.35),teto,P[...,1]);m.t[n0:]=list(P@R.T+o)
def tufo(az0,el0,az1,q,y,sobe=.22,n=6):
    """curva que nasce na cabeca (az0,el0) e abre para fora ate a ponta: angulo az1, distancia q do eixo, altura y. sobe: quanto a ponta vira para cima"""
    a=math.radians(az1);p=na_pele(az0,el0,1.);d=p-CC;P=lambda k,h:np.array([k*math.sin(a),h,k*math.cos(a)+CC[2]]);return curva(p,CC+d*1.30,P(q*.90,y-sobe),P(q,y),n=n)
def frente(az): a=abs((az+180)%360-180);return CC-[0,0,1.9*max(0,1-abs(a-108)/34)]   # nos lados a mecha vira a parte larga para a frente: e isso que da volume na camera
FRANJA='oficial'
FRANJAS={ # (az, el da raiz, az, el da ponta, meia largura, estufa no meio, afasta na ponta, ponta sobe)
 'oficial':([(-58,60,-68,-12,.34,1.22,1.16,0),(60,60,69,-14,.33,1.22,1.16,0),(-42,64,-50,6,.37,1.25,1.17,0),(44,64,52,4,.36,1.25,1.17,0),(-22,68,-33,17,.35,1.26,1.17,0),(26,68,34,16,.34,1.26,1.17,0),(10,68,17,20,.31,1.26,1.17,0),(-8,70,-15,20,.33,1.27,1.18,0),(-1,70,3,-7,.34,1.30,1.19,0)],
            [(-30,72,-46,24,.24,1.33,1.23,3),(30,72,47,23,.24,1.33,1.23,3),(10,74,8,22,.22,1.34,1.23,0)]),
 'lado':([(60,60,70,-12,.33,1.22,1.16,0),(-28,64,-64,5,.37,1.24,1.17,0),(-60,60,-70,-16,.35,1.22,1.17,0),(46,64,54,6,.34,1.24,1.17,0),(38,66,36,17,.33,1.25,1.17,0),(36,68,17,19,.35,1.27,1.18,0),(32,70,1,10,.37,1.29,1.19,0),(28,70,-17,16,.38,1.30,1.19,0),(20,70,-36,13,.38,1.29,1.19,0),(8,70,-54,0,.38,1.26,1.18,0)],
         [(34,74,-8,20,.25,1.36,1.24,0),(24,75,-44,19,.25,1.36,1.24,4),(44,70,48,20,.22,1.31,1.22,3)]),
 'aberta':([(-56,60,-70,-16,.35,1.22,1.17,0),(56,60,70,-16,.35,1.22,1.17,0),(-30,68,-57,0,.38,1.27,1.20,4),(30,68,57,0,.38,1.27,1.20,4),(-14,72,-43,17,.37,1.30,1.22,5),(14,72,43,17,.37,1.30,1.22,5),(-5,74,-24,29,.30,1.30,1.21,4),(5,74,23,27,.30,1.30,1.21,4)],
           [(-6,76,-54,14,.25,1.37,1.30,8),(6,76,54,14,.25,1.37,1.30,8)])}
def dentro(m,n0,o,g,Y,L,topo=9.):
    """encolhe para dentro do chapeu o que furaria: o chapeu tem raio L na altura Y, com origem o e inclinacao g. topo: altura maxima"""
    a=math.radians(g);R=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]);P=(np.array(m.t[n0:],float)-o)@R;P[...,1]=np.minimum(P[...,1],topo);q=np.hypot(P[...,0],P[...,2]);lim=np.interp(P[...,1],Y,L);k=np.where(q>lim,lim/np.maximum(q,1e-6),1.);P[...,0]*=k;P[...,2]*=k;m.t[n0:]=list(P@R.T+np.array(o))
_elmo=((0,8.42,-.04),-6,[-.38,-.34,-.13,.10,.45,.95,1.2],[9.,1.33,1.28,1.29,1.25,.88,.2],1.12);_aro=((0,8.47,-.05),-6,[-.24,-.22,.34,.36],[9.,1.22,1.22,9.])
SOB=dict(guerreiro=_elmo,paladino=_elmo,mago=((0,8.72,-.02),-12,[-.14,-.12,.10,.9,1.9],[9.,1.12,1.08,.76,.34],1.7),cacador=((0,0,-.08),0,[6.4,6.5,8.5,9.35,9.8],[9.,1.50,1.45,1.16,.1],9.7),sacerdote=_aro,xama=_aro)   # os trajes de aventureiro.  o cabelo se ajusta a eles
def donecker(m):
    """cheio e espetado: franja em pontas compridas, tufos grandes que abrem para fora por tras da orelha e nuca solta"""
    r=np.random.default_rng(7);c=Tons(srgb('#38231f'),srgb('#8a5040'),srgb('#1c1013'));n0=len(m.t);casco(m,c,baixo=-56);topo(m,c,r,10,30,rr=1.13)
    def M_(L,brilho=1.,tom=1.,alto=.5,pb=None):
        for a0,e0,a1,e1,w,rm,r1,vi in L: mecha(m,rente(a0,e0,a1,e1,1.04,rm,r1,vira=vi),w,c,r,alto,brilho,tom=tom,pb=pb)
    def F_(L,brilho=.9,tom=1.,sobe=.22):
        for a0,e0,a1,q,y,w in L: mecha(m,tufo(a0,e0,a1,q,y,sobe),w,c,r,.5,brilho,tom=tom,pb=.42,eixo=frente(a1),cheia=1.15)
    M_([(a0,2,a1,e1,.29,1.18,1.32,8) for a0,a1,e1 in((120,117,-46),(140,136,-50),(163,160,-54),(186,188,-55),(209,214,-52),(224,228,-50),(240,243,-46))],.35,.85)   # nuca
    F_([(a0,20,a1,q,y,.38) for a0,a1,q,y in((140,140,1.62,7.12),(164,162,1.55,6.98),(190,192,1.60,7.05),(216,218,1.62,7.12))],.5,.95)   # atras, em duas camadas
    F_([(a0,44,a1,q,y,.40) for a0,a1,q,y in((132,134,1.74,7.74),(158,157,1.66,7.58),(184,186,1.72,7.66),(208,208,1.66,7.58),(230,228,1.74,7.74))],.8,1.06)
    for s in(-1,1):   # lados: um leque de pontas por cima e por tras da orelha
        F_([(s*106,30,s*122,1.72,7.96,.40),(s*112,12,s*130,1.60,7.46,.38)],.5,.84)   # massa por tras
        F_([(s*106,4,s*114,1.70,7.02,.27),(s*102,16,s*108,1.98,7.40,.30),(s*96,30,s*103,2.12,7.82,.31),(s*88,42,s*99,2.02,8.22,.28)],.95,1.03,.20)
        M_([(s*78,54,s*80,-16,.31,1.22,1.17,0),(s*84,50,s*94,18,.32,1.27,1.32,8)],.8,1.04)   # a ponta na frente da orelha
    a,b=FRANJAS[FRANJA];M_(a,1.15,pb=.52);M_(b,1.1,1.12,pb=.6);sob_chapeu(m,n0)
# ---- gente: um corte por tipo. cor em luz linear, como em povo.py
def gente(m,corte,cor,r,chapeu=None,vestido=False,fita=None):
    """corte: curto, baguncado, longo, coque, trancas, juba, rabo ou careca. chapeu: com bone, aba, touca ou xale so aparece o que sobra para fora"""
    c=Tons(cor);cob=chapeu in('bone','aba','touca','xale');fx=chapeu=='faixa'
    def R_(L,brilho=.9,tom=1.,alto=.45,pb=None,k=1.):
        for a0,e0,a1,e1,w,rm,r1,vi in L: mecha(m,rente(a0,e0,a1,e1,1.03,1+(rm-1)*k,1+(r1-1)*k,vira=vi),w,c,r,alto,brilho,tom=tom,pb=pb)
    def B_(L,brilho=.8,tom=1.,alto=.5,n=6,pb=None):
        for w,*P in L: mecha(m,curva(*P,n=n),w,c,r,alto,brilho,tom=tom,pb=pb)
    def F_(L,brilho=.8,tom=1.,sobe=.22,pb=.42):
        for a0,e0,a1,q,y,w in L: mecha(m,tufo(a0,e0,a1,q,y,sobe),w,c,r,.5,brilho,tom=tom,pb=pb,eixo=frente(a1),cheia=1.15)
    lado=-1 if r.uniform()<.5 else 1
    nuca=lambda e1,r1=1.18,k=.30,n=8,e0=8,a=106:[(z,e0,z+(z-180)*-.02,e1-6*math.cos(math.radians(z-180)),k,1.14,r1,4) for z in np.linspace(a,360-a,n)]
    if corte=='careca':   # so a coroa em volta: em cima ele e careca mesmo
        casco(m,c,careca=True);[mecha(m,rente(z,24+8*(i%2)-abs(z-180)*.10,z+(z-180)*-.03,-36,.985,1.17,1.20,n=7,vira=5),.30,c,r,.40,.7,raiz=.35,tom=1-.1*(i%2),pb=.4) for i,z in enumerate(np.linspace(100,260,11))];R_([(s*84,14,s*88,-26,.24,1.17,1.16,0) for s in(-1,1)],.7);F_([(s*a,12,s*(a+8),q,y,.26) for s in(-1,1) for a,q,y in((100,1.76,7.78),(114,1.72,7.40),(134,1.54,7.14))],.7);return
    if corte=='longo' and not vestido: corte='curto';LG=True
    else: LG=False
    if cob:   # embaixo de chapeu: franja em pontas, tufos que saem por baixo da aba e nuca cheia
        casco(m,c);L=1. if corte in('longo','coque') else 0.
        n0=len(m.t)
        if chapeu=='xale': R_([(-30,60,-47,8,.34,1.17,1.12,0),(30,60,47,8,.34,1.17,1.12,0),(-6,64,-27,20,.32,1.18,1.13,0),(8,64,28,18,.32,1.18,1.13,0),(lado*4,66,lado*6,24,.26,1.19,1.13,0)],pb=.5);return
        R_(nuca(-46,1.24),.6,.9);h=-.12 if chapeu=='touca' else 0.
        F_([(s*a0,e0,s*a1,q,y+h,w) for s in(-1,1) for a0,e0,a1,q,y,w in((108,18,126,1.52,7.60,.36),(94,22,103,1.84,7.98,.25),(100,12,112,1.82,7.58,.26),(108,4,122,1.64,7.18,.24))],.8);F_([(a,14,a,1.58,7.36,.34) for a in(152,180,208)],.6,.94)
        R_([(s*74,34,s*79,-18-12*L,.28,1.17,1.15,0) for s in(-1,1)])
        R_([(a0,33 if chapeu=='touca' else 44,a1,e1,w,1.21,1.15,0) for a0,a1,e1,w in((-54,-61,2,.31),(-34,-40,15,.28),(-16,-25,18,.28),(2,-5,9,.30),(20,17,19,.27),(38,42,15,.29),(56,60,2,.30))],pb=.6,k=.62 if chapeu=='touca' else .9)
        dentro(m,n0,*{'bone':((0,8.62,-.03),-8,[-.13,-.12,.08,.38,.62,.7],[9.,1.19,1.38,1.28,.6,.05]),'aba':((0,8.62,-.03),-8,[-.13,-.11,.6,.9],[9.,1.06,.98,.1]),'touca':((0,8.3,-.16),-10,[-.07,-.05,.45,.85,1.05],[9.,1.28,1.31,1.03,.25])}[chapeu])
        return
    if corte in('curto','baguncado'):
        b=corte=='baguncado';casco(m,c,24 if fx else 44);k=.55 if fx else 1.;topo(m,c,r,10,24 if fx else 28,rr=1.07 if fx else 1.12);R_(nuca(-56 if LG else -46,1.30 if b or LG else 1.20),.5,.88,k=.8 if fx else 1.)
        F_([(s*a0,e0,s*a1,q,y,w) for s in(-1,1) for a0,e0,a1,q,y,w in(((106,20,126,1.52,7.60,.36),(94,18,104,1.82,7.94,.25),(100,10,112,1.80,7.54,.26),(108,2,122,1.62,7.16,.24)) if fx else ((106,30,124,1.64,7.90,.38),(114,10,130,1.54,7.40,.36),(90,40,101,1.94,8.26,.27),(96,28,106,2.02,7.88,.29),(102,14,112,1.88,7.48,.28),(108,2,120,1.62,7.12,.25)))],.8)
        F_([(a,e,a,q,y,.38) for a,e,q,y in(((150,14,1.56,7.34),(180,14,1.58,7.26),(210,14,1.56,7.34)) if fx else ((140,44,1.70,7.86),(164,44,1.64,7.70),(188,44,1.68,7.78),(212,44,1.64,7.70),(222,40,1.70,7.86),(150,20,1.58,7.26),(178,20,1.58,7.18),(206,20,1.58,7.26)))],.7)
        R_([(s*76,22 if fx else 52,s*79,-16,.29,1.20,1.15,0) for s in(-1,1)],k=k);R_([(s*88,50,s*92,9,.34,1.22,1.21,3) for s in(-1,1)],k=k)
        def ponta(L,w):   # pontas em pe, com o lado claro para fora
            for az,el,h in L:
                p=no_cranio(az,el,1.0);d=(p-CC)/np.linalg.norm(p-CC);a=math.radians(az);u=np.array([math.sin(a),.25,math.cos(a)]);g=.38*np.array([math.sin(a+.6),0,math.cos(a+.6)]);mecha(m,curva(p,p+d*h*.6,p+d*h*.8+g*.8+[0,.22*h,0],n=5),w*r.uniform(.85,1.15),c,r,.6,.9,tom=1.04,raiz=1.,pb=.45,eixo=p+d*h*.5-u)
        if b:
            R_([(-60,60,-68,-8,.33,1.23,1.17,0),(-42,64,-53,8,.35,1.26,1.18,0),(-22,66,-34,19,.34,1.28,1.19,0),(-2,68,-13,8,.35,1.31,1.20,0),(18,68,10,21,.32,1.29,1.19,0),(36,64,36,13,.34,1.27,1.18,0),(52,62,58,0,.33,1.23,1.17,0)],1.1,pb=.5)
            ponta(((-6,68,1.0),(30,60,.86),(-44,60,.92),(72,56,.82),(112,54,.86),(150,52,.78),(190,52,.84),(228,54,.80),(268,56,.86),(200,74,1.0),(60,78,1.08),(-20,82,1.0)),.29)
        elif fx: ponta(((-48,50,.50),(-16,54,.58),(16,50,.52),(48,54,.50),(82,50,.48),(116,54,.52),(150,50,.54),(184,54,.56),(218,50,.52),(250,54,.50),(282,50,.48),(0,74,.62),(120,74,.60),(240,74,.60)),.27);R_([(-50,24,-57,0,.24,1.17,1.16,0),(-22,24,-31,8,.22,1.17,1.16,0),(lado*2,24,lado*10,2,.24,1.18,1.17,0),(44,24,54,1,.25,1.17,1.16,0)],1.,pb=.45)   # pontas por cima da faixa e franja solta por baixo
        else: R_([(30,66,60,2,.33,1.24,1.17,0),(26,68,40,16,.34,1.26,1.18,0),(26,70,17,20,.35,1.28,1.18,0),(24,70,-6,13,.36,1.30,1.19,0),(20,70,-29,15,.37,1.28,1.18,0),(12,70,-50,4,.35,1.25,1.17,0),(-26,66,-62,6,.36,1.23,1.16,0),(2,66,-68,-10,.33,1.23,1.17,0)],1.,pb=.5);R_([(28,74,-14,20,.24,1.36,1.24,3),(16,74,-44,14,.24,1.35,1.24,5)],1.,1.1,pb=.6)   # penteado para um lado
        return
    if corte=='longo':   # solto ate os ombros, repartido no meio, em duas camadas com as pontas para fora
        casco(m,c);topo(m,c,r,10,24,rr=1.13)
        for k in(1,0):
            for i in range(k,13,2):
                a=math.radians(80+i*200/12);x,z=math.sin(a),math.cos(a);y=5.62+.30*r.uniform()-.35*abs(math.cos(a));q=1.52+.22*r.uniform();B_([(.40,(1.08*x,8.95,1.02*z),(1.82*x,8.3,1.62*z),(1.42*x,6.7,1.38*z-.05),(q*x+.12*r.uniform(-1,1),y,(q-.10)*z-.12))],.8,1-.13*k,n=7,pb=.3)
        for i in range(8): a=math.radians(94+i*172/7);x,z=math.sin(a),math.cos(a);B_([(.30,(1.12*x,8.9,1.04*z),(1.78*x,8.6,1.60*z),(1.66*x,7.5,1.50*z),(r.uniform(1.86,2.04)*x,r.uniform(6.75,7.15),1.72*z))],.9,1.05,n=6,pb=.35)
        for s in(-1,1): B_([(.33,(s*.22,9.24,.62),(s*1.34,9.1,1.05),(s*1.52,7.8,.92),(s*1.34,6.05,.86))],1.,1.05,n=7,pb=.35);B_([(.27,(s*.10,9.28,.70),(s*.95,9.25,1.34),(s*1.36,8.5,1.20),(s*1.44,7.25,1.10))],1.1,1.12,n=7,pb=.4)
        R_([(-6,72,-38,14,.33,1.27,1.18,3),(6,72,38,14,.33,1.27,1.18,3),(-2,74,-17,24,.28,1.28,1.19,2),(4,74,15,22,.28,1.28,1.19,2)],1.,pb=.5);return
    if corte in('coque','rabo'):   # puxado para tras, da testa ate o no
        N=np.array([0,9.10,-.74]) if corte=='coque' else np.array([0,8.76,-1.26]);casco(m,Tons(c.b,c.h,c.b*.62),40,-40)
        no_=(180,56) if corte=='coque' else (180,34)
        for k in(1,0):
            for i in range(k,24,2):
                az=-180+360*i/24+.1;b=abs(az);e0=32 if b<50 else 18 if b<72 else 6 if b<108 else -38
                if b>165 and corte=='rabo': e0=-32
                mecha(m,penteado(az,e0,*no_,1.02,1.19-.04*k,1.08),.31,c,r,.46,1.,tom=1-.14*k,raiz=1.,pb=.30)
        if corte=='coque':
            for i in range(9): a=2*math.pi*i/9;u=np.array([math.cos(a),0,math.sin(a)]);v=np.array([math.cos(a+1.5),0,math.sin(a+1.5)]);O=N+[0,.22,-.10];mecha(m,curva(O+u*.58-[0,.20,0],O+u*.76+[0,.36,0],O+(u+v)*.42+[0,.76,0],O+v*.12+[0,.68,0]),.32,c,r,.5,.9,eixo=O,pb=.4)
            for s in(-1,1): B_([(.17,(s*.92,8.72,.70),(s*1.46,8.35,.86),(s*1.36,7.5,.90),(s*1.44,7.0,.88))],.9,pb=.35);F_([(s*132,-14,s*140,1.46,6.98,.18)],.7)   # mechas soltas na frente da orelha e na nuca
            R_([(lado*a0,46,lado*a1,e1,w,1.24,1.17,vi) for a0,a1,e1,w,vi in((26,48,4,.27,3),(14,27,15,.29,0),(4,6,21,.27,0),(-6,-18,14,.29,0),(-20,-42,8,.27,3))],1.,1.05,pb=.5)   # franja
        else:
            for x,l,w,q in((-.24,2.7,.32,-.5),(.24,2.6,.32,.5),(0,3.3,.38,0),(-.34,2.0,.26,-.8),(.34,2.1,.26,.8)): B_([(w,(x*.6,8.76,-1.28),(x*2.0,8.95,-2.30),(x*2.2,7.4,-2.05),(x*1.4+q*.55,8.72-l,-1.70))],1.,n=8,pb=.35)
            if fita is not None:
                for i in range(8): a,b=2*math.pi*i/8,2*math.pi*(i+1)/8;P=lambda g,z,q=.27:np.array([q*math.cos(g),8.78+q*math.sin(g),z]);m.quad(P(a,-1.22),P(b,-1.22),P(b,-1.50,.23),P(a,-1.50,.23),fita,'head')
            for s in(-1,1): B_([(.22,(s*.55,9.05,.90),(s*1.34,8.95,1.16),(s*1.36,7.6,1.02),(s*1.24,6.15,1.0))],1.,1.05,n=8,pb=.35);B_([(.17,(s*.80,8.95,.55),(s*1.55,8.7,.62),(s*1.42,7.6,.62),(s*1.52,6.75,.58))],.9,n=7,pb=.35)
            R_([(-6,74,-22,17,.30,1.27,1.18,0),(-16,72,-44,8,.31,1.25,1.17,2),(8,74,6,22,.27,1.28,1.18,0),(14,74,25,15,.29,1.27,1.18,0),(20,72,45,8,.30,1.25,1.17,2)],1.,1.05,pb=.5)
        return
    if corte=='trancas':
        casco(m,c);topo(m,c,r,10,20,rr=1.13);R_(nuca(-42,1.16),.6,.9);F_([(a,40,a,1.56,7.72,.38) for a in(122,146,170,194,218,238)],.8);R_([(s*92,52,s*97,8,.38,1.22,1.22,3) for s in(-1,1)]);R_([(s*80,54,s*84,5,.33,1.22,1.18,0) for s in(-1,1)])
        R_([(s*(4+6*i),72-3*i,s*a,e,.35,1.26,1.17,0) for s in(-1,1) for i,(a,e) in enumerate(((13,19),(34,13),(55,3),(74,-8)))],1.,pb=.5);R_([(lado*2,74,lado*-3,10,.26,1.33,1.21,0)],1.,1.08,pb=.55)
        for s in(-1,1):
            for k in range(5):
                O=np.array([s*(1.34+.06*k),7.62-.34*k,.02+.10*k]);d=1 if k%2 else -1;q=1.65-.14*k
                for z in(-1,1): mecha(m,curva(O+[d*z*.24,.24,z*.05],O+[d*z*.38,.02,.17*z],O+[-d*z*.08,-.32,z*.02],n=4),.175*q,c,r,.8,.8,eixo=O,pb=.4)
            K=[np.array([s*(1.32+.065*k),7.85-.33*k,.0+.095*k]) for k in range(7)]   # miolo escuro, para a tranca nao ter buraco
            for a_,b_ in zip(K,K[1:]):
                for i in range(5): g,h=2*math.pi*i/5,2*math.pi*(i+1)/5;P=lambda o,q:o+[.12*math.cos(q),0,.12*math.sin(q)];m.tri(P(a_,g),P(a_,h),P(b_,h),c.d,'head');m.tri(P(a_,g),P(b_,h),P(b_,g),c.d,'head')
            for i in range(6): a=2*math.pi*i/6;m.quad(*[np.array([s*1.64+.15*math.cos(g),y,.52+.15*math.sin(g)]) for g,y in((a,5.92),(a+1.05,5.92),(a+1.05,5.78),(a,5.78))],fita if fita is not None else srgb('#b9a98f'),'head')
            for x,z in((0,.62),(.22,.50),(-.16,.44)): mecha(m,curva((s*1.64,5.86,.52),(s*(1.64+x*.6),5.6,z),(s*(1.62+x*1.3),5.26,z),n=4),.15,c,r,.8,.6,eixo=(s*1.64,5.6,.3))
        return
    if corte=='juba':   # desgrenhado ate os ombros
        casco(m,c);topo(m,c,r,11,20,rr=1.17)
        for k in(1,0):
            for i in range(k,19,2):
                g=52+i*256/18;a=math.radians(g);x,z=math.sin(a),math.cos(a);tr=1-abs(i-9)/9;f=r.uniform(1.70,2.10);L=r.uniform(2.3,2.95)+.4*tr;B_([(r.uniform(.34,.46),(1.02*x,9.0,.98*z-.05),(1.78*x,8.6,1.62*z-.05),(1.55*x,7.4,1.46*z-.1),(f*x+r.uniform(-.2,.2),8.8-L,f*.92*z-.12-.2*tr))],.8,1-.16*k,n=7,pb=.3)
        for i in range(9): a=math.radians(74+i*212/8+r.uniform(-6,6));x,z=math.sin(a),math.cos(a);B_([(.36,(1.06*x,9.05,1.0*z),(2.02*x,8.85,1.86*z),(1.86*x,7.7,1.74*z),(r.uniform(2.10,2.34)*x,r.uniform(6.7,7.3),2.0*z))],.9,1.06,n=6,pb=.35)
        for az,el,h in((-30,68,.62),(40,64,.60),(100,56,.66),(160,52,.64),(215,54,.66),(265,58,.64),(180,76,.62),(5,80,.66)): p=no_cranio(az,el,1.02);d=(p-CC)/np.linalg.norm(p-CC);mecha(m,curva(p,p+d*h*.6,p+d*h*.7+[.6*math.sin(math.radians(az+40)),.02,.6*math.cos(math.radians(az+40))],n=5),.25,c,r,.6,.7,tom=1.06,raiz=1.,pb=.45)
        R_([(-58,64,-66,-18,.34,1.25,1.20,0),(-38,66,-49,8,.34,1.28,1.20,0),(-18,68,-31,21,.32,1.30,1.21,0),(4,70,-4,12,.33,1.32,1.21,0),(22,68,29,20,.32,1.29,1.20,0),(42,66,50,6,.34,1.27,1.19,0),(60,64,68,-20,.33,1.24,1.19,0)],1.,pb=.5)
def barba(m,tipo,cor,r,fz):
    """tipo: longa, cheia, bigode ou costeleta. fz(x,y): a frente do rosto"""
    c=Tons(cor);X=(0,7.4,.2)
    if tipo in('cheia','longa'):
        lg=tipo=='longa'
        for k in(1,0):
            for i in range(k,11,2):
                x=-1.02+2.04*i/10;y=7.02+.44*x*x;z=fz(x,max(7.05,y));L=(1.25 if lg else .52)*(1.12-.55*abs(x));mecha(m,curva((x,y+.16,z-.05),(x*1.04,y-L*.45,z+.20),(x*(.50 if lg else .88),y-L,z+(.10 if lg else .06)),n=5),.21,c,r,.55,.8,eixo=X,tom=1-.14*k,pb=.35)
    if tipo in('bigode','longa','cheia'):
        for s in(-1,1): mecha(m,curva((s*.02,7.63,fz(0,7.6)+.06),(s*.36,7.62,fz(.36,7.6)+.13),(s*.66,7.36 if tipo!='bigode' else 7.50,fz(.62,7.4)+.09),n=5),.105,c,r,.8,.7,eixo=X,pb=.3)
    if tipo in('costeleta','cheia','longa'):
        for s in(-1,1): mecha(m,rente(s*66,8,s*50,-34,1.03,1.10,1.07,n=5),.19,c,r,.5,.7)
