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
def mecha(m,P,w,c,r,alto=.55,brilho=1.,j='head',eixo=None,tom=1.,raiz=.72,pb=None):
    """P: pontos da curva; w: meia largura; c: Tons; r: sorteio; eixo: ponto de onde a mecha se afasta (o meio da cabeca)"""
    P=np.array(P,float);n=len(P)-1;X=CC if eixo is None else np.array(eixo,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;R_=[];tom=tom*r.uniform(.88,1.12);b0=(.35 if pb is None else pb)+r.uniform(-.05,.05)
    for i,p in enumerate(P):
        t=i/n;o=p-X;o-=T[i]*(o@T[i]);o/=np.linalg.norm(o)+1e-9;s=np.cross(T[i],o);f=(raiz+(1-raiz)*min(1,t/.32))*(1-max(0,(t-.32)/.68)**1.7);W=w*f;R_.append((p-s*W,p+o*W*alto,p+s*W,p-o*W*.22))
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
def casco(m,c,az=78,topo=.84,j='head',baixo=-38):
    """fundo escuro por baixo das mechas, para nao aparecer pele entre elas"""
    G=[[na_pele(a,el,1.012) for a in np.linspace(az+(16 if el<0 else 0),360-az-(16 if el<0 else 0),15)] for el in(baixo,-8,4,24,46)]
    for A,B in zip(G,G[1:]):
        for i in range(14): m.tri(A[i],A[i+1],B[i+1],c.d,j);m.tri(A[i],B[i+1],B[i],c.d*.95,j)
    n=18;K=[[na_pele(360*i/n,el,1.012) for i in range(n)] for el in(44,64,84)]
    for A,B in zip(K,K[1:]):
        for i in range(n): q=(i+1)%n;m.tri(A[i],A[q],B[q],c.d*1.1,j);m.tri(A[i],B[q],B[i],c.d*1.1,j)
    for i in range(n): m.tri(K[-1][i],K[-1][(i+1)%n],na_pele(0,90,1.012),c.d*1.1,j)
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
def donecker(m):
    """curto e espetado: franja em mechas grandes, uma ponta na frente de cada orelha, tufos que abrem para fora e nuca solta"""
    r=np.random.default_rng(7);c=Tons(srgb('#38231f'),srgb('#8a5040'),srgb('#1c1013'));n0=len(m.t);casco(m,c,az=100,baixo=-30);topo(m,c,r,10,30)
    def M_(L,brilho=1.,tom=1.,alto=.5,pb=None):
        for a0,e0,a1,e1,w,rm,r1,vi in L: mecha(m,rente(a0,e0,a1,e1,1.04,rm,r1,vira=vi),w,c,r,alto,brilho,tom=tom,pb=pb)
    M_([(a0,2,a1,e1,.27,1.14,1.26,8) for a0,a1,e1 in((118,111,-40),(140,136,-48),(163,160,-54),(186,188,-55),(209,214,-52),(232,238,-46),(248,255,-38))],.35,.85)   # nuca
    M_([(a0,34,a1,e1,.36,1.20,1.34,10) for a0,a1,e1 in((122,112,-14),(148,141,-24),(173,170,-20),(197,202,-26),(222,230,-18),(243,254,-14))],.55)   # atras
    M_([(a0,46,a1,e1,.34,1.24,1.30,12) for a0,a1,e1 in((135,126,8),(161,156,4),(185,188,8),(210,216,4),(232,240,8))],.8,1.06)
    for s in(-1,1): M_([(s*98,40,s*111,-4,.33,1.26,1.56,16),(s*96,20,s*112,-26,.28,1.20,1.50,14),(s*92,52,s*103,20,.32,1.26,1.50,14)],.7,1.02)   # lados: abrem para fora, por tras da orelha
    for s in(-1,1): M_([(s*72,54,s*76,-14,.30,1.18,1.13,0)],.8);M_([(s*80,50,s*90,16,.30,1.21,1.22,6)],.8,1.05)   # a ponta na frente da orelha
    M_([(-57,60,-60,2,.33,1.19,1.13,0),(56,60,62,0,.32,1.19,1.13,0),(-39,64,-43,12,.35,1.20,1.13,0),(39,64,45,13,.33,1.20,1.13,0),(21,66,27,18,.32,1.21,1.14,0),(-20,66,-24,14,.35,1.21,1.14,0),(0,68,2,6,.33,1.23,1.14,0)],1.15,pb=.52)   # franja
    M_([(-30,72,-34,31,.24,1.27,1.18,0),(12,72,17,32,.22,1.27,1.19,0),(32,70,39,28,.22,1.26,1.18,0),(-10,74,-13,34,.22,1.28,1.20,0),(-54,66,-58,26,.23,1.26,1.18,0)],1.1,1.12,pb=.6)   # segunda camada
    sob_chapeu(m,n0)
# ---- gente: um corte por tipo. cor em luz linear, como em povo.py
def gente(m,corte,cor,r,chapeu=None,vestido=False,fita=None):
    """corte: curto, baguncado, longo, coque, trancas, juba, rabo ou careca. chapeu: com bone, aba, touca ou xale so aparece o que sobra para fora"""
    c=Tons(cor);cob=chapeu in('bone','aba','touca','xale');fx=chapeu=='faixa'
    def R_(L,brilho=.9,tom=1.,alto=.45,pb=None,k=1.):
        for a0,e0,a1,e1,w,rm,r1,vi in L: mecha(m,rente(a0,e0,a1,e1,1.03,1+(rm-1)*k,1+(r1-1)*k,vira=vi),w,c,r,alto,brilho,tom=tom,pb=pb)
    def B_(L,brilho=.8,tom=1.,alto=.5,n=6,pb=None):
        for w,*P in L: mecha(m,curva(*P,n=n),w,c,r,alto,brilho,tom=tom,pb=pb)
    nuca=lambda e1,r1=1.14,k=.28,n=7,e0=6,a=112:[(z,e0,z+(z-180)*-.02,e1-6*math.cos(math.radians(z-180)),k,1.12,r1,4) for z in np.linspace(a,360-a,n)]
    tras=lambda e1,r1=1.18,k=.36,n=6,e0=38,a=104:[(z,e0,z,e1,k,1.17,r1,6) for z in np.linspace(a,360-a,n)]
    if corte=='careca': R_([(z,14,z+(z-180)*-.03,-30,.24,1.12,1.16,4) for z in np.linspace(98,262,10)],.7);R_([(s*84,10,s*88,-26,.20,1.13,1.12,0) for s in(-1,1)],.7);return
    if corte=='longo' and not vestido: corte='curto';LG=True
    else: LG=False
    if cob:
        casco(m,c,92,baixo=-24);f=.62 if chapeu!='xale' else .4;L=1. if corte in('longo','coque') else 0.
        R_(nuca(-44,1.18),.6,.9)
        if chapeu!='xale': R_([(s*74,34,s*79,-16-10*L,.24,1.15,1.12,0) for s in(-1,1)]);R_([(a0,33 if chapeu=='touca' else 44,a1,e1,.27,1.17,1.12,0) for a0,a1,e1 in((-50,-55,12),(-28,-34,20),(-6,-12,17),(16,20,21),(36,42,16),(56,60,10))],pb=.6,k=.5 if chapeu=='touca' else .85)
        else: R_([(-34,58,-46,18,.30,1.12,1.09,0),(34,58,46,18,.30,1.12,1.09,0),(-8,62,-26,26,.28,1.12,1.09,0),(10,62,28,24,.28,1.12,1.09,0)],pb=.5)
        return
    if corte in('curto','baguncado'):
        b=corte=='baguncado';casco(m,c,98,baixo=-26);k=.55 if fx else 1.;topo(m,c,r,10,30,rr=1.04 if fx else 1.07);R_(nuca(-56 if LG else -40,1.24 if b or LG else 1.13),.5,.88,k=k);R_(tras(-12,1.26 if b else 1.14),.7,k=k)
        R_([(s*96,36,s*106,-8,.30,1.18,1.34 if b else 1.15,10 if b else 0) for s in(-1,1)],.7,k=k);R_([(s*74,52,s*78,-12,.27,1.16,1.11,0) for s in(-1,1)],k=k)
        if b:
            R_([(-60,60,-64,4,.31,1.18,1.13,0),(-40,64,-50,14,.33,1.20,1.16,0),(-18,66,-30,20,.33,1.21,1.17,0),(4,68,-6,12,.33,1.23,1.17,0),(24,66,33,20,.32,1.20,1.16,0),(44,62,54,12,.32,1.19,1.14,0),(62,58,68,2,.29,1.18,1.12,0)],1.1,pb=.5)
            for az,el,h in((-6,70,.74),(30,62,.62),(-44,62,.66),(72,58,.60),(112,56,.62),(150,54,.55),(190,54,.60),(228,56,.58),(268,58,.62),(200,76,.72),(60,80,.80)):   # pontas em pe
                p=no_cranio(az,el,1.0);d=(p-CC)/np.linalg.norm(p-CC);g=np.array([.38*math.sin(math.radians(az+50)),0,.38*math.cos(math.radians(az+50))]);mecha(m,curva(p,p+d*h*.6,p+d*h*.8+g*.8+[0,.22*h,0],n=5),.25,c,r,.8,.8,tom=1.04,raiz=1.,pb=.45)
        else: R_([(34,66,54,16,.30,1.18,1.12,0),(24,68,34,22,.32,1.20,1.13,0),(24,70,12,20,.33,1.21,1.14,0),(22,70,-10,19,.34,1.22,1.14,0),(18,70,-32,17,.35,1.21,1.13,0),(10,70,-54,10,.33,1.19,1.12,0)],1.,pb=.5,k=k)   # penteado para um lado
        return
    if corte=='longo':   # solto ate os ombros, repartido no meio
        casco(m,c,92);topo(m,c,r,10,24,rr=1.08)
        for k in(1,0):
            for i in range(k,13,2):
                a=math.radians(92+i*176/12);x,z=math.sin(a),math.cos(a);y=5.75+.25*r.uniform()-.35*abs(math.cos(a));B_([(.36,(1.10*x,8.85,1.02*z),(1.62*x,8.2,1.45*z),(1.42*x,6.9,1.35*z-.05),(1.30*x+.12*r.uniform(-1,1),y,1.22*z-.12))],.8,1-.13*k,n=7,pb=.3)
        for s in(-1,1): B_([(.30,(s*.22,9.22,.62),(s*1.25,9.0,1.0),(s*1.42,7.8,.85),(s*1.20,6.25,.72))],1.,1.05,n=7,pb=.35);B_([(.24,(s*.10,9.24,.70),(s*.85,9.15,1.28),(s*1.22,8.5,1.12),(s*1.24,7.45,.92))],1.1,1.12,n=7,pb=.4)
        R_([(-8,72,-34,24,.30,1.19,1.14,0),(8,72,34,24,.30,1.19,1.14,0)],1.,pb=.5);return
    if corte in('coque','rabo'):   # puxado para tras, da testa ate o no
        N=np.array([0,9.02,-.72]) if corte=='coque' else np.array([0,8.72,-1.22]);casco(m,Tons(c.b,c.h,c.b*.80),76,baixo=-34)
        no_=(180,56) if corte=='coque' else (180,34)
        for k in(1,0):
            for i in range(k,24,2):
                az=-180+360*i/24+.1;b=abs(az);e0=34 if b<50 else 22 if b<72 else 8 if b<108 else -36
                if b>165 and corte=='rabo': e0=-30
                mecha(m,penteado(az,e0,*no_,1.015,1.10-.03*k,1.06),.29,c,r,.42,1.,tom=1-.14*k,raiz=1.,pb=.30)
        if corte=='coque':
            for i in range(9): a=2*math.pi*i/9;u=np.array([math.cos(a),0,math.sin(a)]);v=np.array([math.cos(a+1.5),0,math.sin(a+1.5)]);O=N+[0,.22,-.10];mecha(m,curva(O+u*.50-[0,.16,0],O+u*.62+[0,.32,0],O+(u+v)*.34+[0,.62,0],O+v*.10+[0,.56,0]),.26,c,r,.5,.9,eixo=O,pb=.4)
            for s in(-1,1): B_([(.12,(s*.95,8.55,.62),(s*1.34,8.1,.70),(s*1.26,7.35,.78))],.8)   # fiozinho solto na frente da orelha
        else:
            for x,l,w in((-.20,2.7,.26),(.20,2.6,.26),(0,3.2,.32),(-.10,2.2,.22),(.12,2.3,.22)): B_([(w,(x*.6,8.72,-1.26),(x*1.6,8.75,-2.05),(x*2.0,7.4,-1.95),(x*1.4,8.72-l,-1.55))],1.,n=8,pb=.35)
            if fita is not None:
                for i in range(8): a,b=2*math.pi*i/8,2*math.pi*(i+1)/8;P=lambda g,z,q=.24:np.array([q*math.cos(g),8.74+q*math.sin(g),z]);m.quad(P(a,-1.20),P(b,-1.20),P(b,-1.44,.20),P(a,-1.44,.20),fita,'head')
            for s in(-1,1): B_([(.17,(s*.55,9.0,.88),(s*1.22,8.85,1.10),(s*1.26,7.6,.95),(s*1.10,6.30,.90))],1.,1.05,n=8,pb=.35)
            R_([(-6,74,-20,26,.27,1.19,1.14,0),(-14,72,-40,17,.28,1.18,1.13,0),(10,74,14,27,.25,1.19,1.14,0),(16,72,36,19,.28,1.18,1.13,0)],1.,1.05,pb=.5)
        return
    if corte=='trancas':
        casco(m,c,88,baixo=-30);topo(m,c,r,10,20,rr=1.07);R_(nuca(-36,1.10),.6,.9);R_(tras(-8,1.10),.7);R_([(s*(4+6*i),72-3*i,s*a,e,.32,1.18,1.12,0) for s in(-1,1) for i,(a,e) in enumerate(((26,30),(50,20),(72,6)))],1.,pb=.5)
        for s in(-1,1):
            for k in range(5):
                O=np.array([s*(1.30+.05*k),7.62-.34*k,.02+.10*k]);d=1 if k%2 else -1;q=1.35-.12*k
                for z in(-1,1): mecha(m,curva(O+[d*z*.20*q,.22,z*.05],O+[d*z*.30*q,.02,.16*z],O+[-d*z*.06*q,-.30,z*.02],n=4),.17*q,c,r,.8,.8,eixo=O,pb=.4)
            K=[np.array([s*(1.28+.055*k),7.85-.33*k,.0+.095*k]) for k in range(7)]   # miolo escuro, para a tranca nao ter buraco
            for a_,b_ in zip(K,K[1:]):
                for i in range(5): g,h=2*math.pi*i/5,2*math.pi*(i+1)/5;P=lambda o,q:o+[.15*math.cos(q),0,.15*math.sin(q)];m.tri(P(a_,g),P(a_,h),P(b_,h),c.d,'head');m.tri(P(a_,g),P(b_,h),P(b_,g),c.d,'head')
            for i in range(6): a=2*math.pi*i/6;m.quad(*[np.array([s*1.55+.13*math.cos(g),y,.52+.13*math.sin(g)]) for g,y in((a,5.92),(a+1.05,5.92),(a+1.05,5.80),(a,5.80))],fita if fita is not None else srgb('#b9a98f'),'head')
            mecha(m,curva((s*1.55,5.86,.52),(s*1.60,5.6,.62),(s*1.52,5.36,.60),n=4),.15,c,r,.8,.6,eixo=(s*1.55,5.6,.3))
        return
    if corte=='juba':   # desgrenhado ate os ombros
        casco(m,c,86);topo(m,c,r,11,20,rr=1.11)
        for k in(1,0):
            for i in range(k,17,2):
                g=52+i*256/16;a=math.radians(g);x,z=math.sin(a),math.cos(a);tr=1-abs(i-8)/8;f=r.uniform(1.42,1.80);L=r.uniform(2.3,2.9)+.4*tr;B_([(r.uniform(.30,.42),(1.02*x,8.95,.98*z-.05),(1.55*x,8.5,1.42*z-.05),(1.45*x,7.4,1.36*z-.1),(f*x+r.uniform(-.2,.2),8.8-L,f*.92*z-.12-.2*tr))],.8,1-.16*k,n=7,pb=.3)
        for az,el,h in((-30,70,.42),(40,66,.40),(100,58,.46),(160,54,.44),(215,56,.46),(265,60,.44),(180,78,.40)): p=no_cranio(az,el,1.02);d=(p-CC)/np.linalg.norm(p-CC);mecha(m,curva(p,p+d*h*.6,p+d*h*.7+[.5*math.sin(math.radians(az+40)),-.05,.5*math.cos(math.radians(az+40))],n=5),.20,c,r,.6,.7,tom=1.06,raiz=1.,pb=.45)
        R_([(-58,64,-64,-14,.30,1.20,1.17,0),(-36,66,-46,14,.31,1.21,1.17,0),(-14,68,-26,24,.30,1.22,1.18,0),(6,70,-2,20,.29,1.23,1.18,0),(24,68,32,22,.30,1.21,1.17,0),(42,66,52,10,.31,1.20,1.16,0),(60,64,66,-16,.30,1.19,1.16,0)],1.,pb=.5)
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
