"""O Donecker das thumbs: o MESMO boneco de don.py (juntas, proporcao, cores, mechas do cabelo, contorno da barba, chapeu e cachecol),
com acabamento para aguentar o close: maos de verdade, barba com volume, palha, couro e pano. O boneco do video nao muda.
Tudo aqui sai do desenho original: cada peca nova segue as medidas da peca que ela cobre."""
import math,contextlib,numpy as np,don,cabelo
from don import M,rot,HC,fz,colado,align,P as COR
from luz import peca,pronta,junta,TEX
V=lambda *a:np.array(a,float)
PV=V(0,6.95,0);cabeca=lambda T:(np.asarray(T,float)-PV)*1.14+PV   # a cabeca do boneco e 14% maior que o desenho das medidas
RH,OH=rot('x',-11),V(0,8.72,-.02)   # chapeu: inclinacao e lugar, iguais aos de don.py
MAO_K=1.22   # as poses oficiais (public/assets/presenter) tem a mao maior que a do boneco do video; no close ela precisa ser lida
PELE_MAO=.74   # a mao fica mais perto da luz que o rosto: sem isso os dedos estouram e parecem um bloco so
@contextlib.contextmanager
def olhos_redondos():
    """olhos com tres vezes mais lados, so enquanto a thumb monta o rosto"""
    f=don.ell;don.ell=lambda cx,cy,rx,ry,n=10,r=0:f(cx,cy,rx,ry,n*3,r)
    try: yield
    finally: don.ell=f
def negro(c,k=.40):
    """cabelo e barba pretos na luz forte da thumb"""
    c=np.asarray(c,float);l=c.mean(-1,keepdims=True);return (c*.22+l*.78*V(.94,.95,1.14))*(k*(.030/np.maximum(l,.030))**.45)
def grade(P,fecha=False):
    """malha de uma grade de pontos (linhas, colunas, 3)"""
    a,b=P[:-1],P[1:];d=(lambda x:np.roll(x,-1,1)) if fecha else (lambda x:x[:,1:]);e=(lambda x:x) if fecha else (lambda x:x[:,:-1])
    return np.concatenate([np.stack([e(a),d(a),d(b)],2).reshape(-1,3,3),np.stack([e(a),d(b),e(b)],2).reshape(-1,3,3)])
def suave(P,n):
    """curva lisa que passa por todos os pontos"""
    P=np.asarray(P,float);k=len(P)-1;G=np.gradient(P,axis=0);t=np.linspace(0,k,n);i=np.minimum(t.astype(int),k-1);u=(t-i)[:,None];a,b,p,q=P[i],P[i+1],G[i],G[i+1]
    return a*(2*u**3-3*u*u+1)+p*(u**3-2*u*u+u)+b*(3*u*u-2*u**3)+q*(u**3-u*u)
# ---------- mechas: o fio segue a mesma curva e largura de cabelo.mecha, com volume redondo e sentido para o render riscar os fios
def fio(P,w,alto,n,lados,raiz=.72,cheia=1.7,eixo=None,num=0.):
    P=suave(P,n+1);X=HC if eixo is None else np.asarray(eixo,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;t=np.linspace(0,1,n+1)
    o=P-X;o-=T*(o*T).sum(1,keepdims=True);o/=np.linalg.norm(o,axis=1,keepdims=True)+1e-9;s=np.cross(T,o);W=w*(raiz+(1-raiz)*np.minimum(1,t/.32))*(1-np.maximum(0,(t-.32)/.68)**cheia);W[-1]=1e-4
    a=np.linspace(0,2*math.pi,lados,endpoint=False);y=np.cos(a);y=np.where(y>0,alto*np.abs(y)**.8,.24*y);L=P[:,None]+s[:,None]*(W[:,None]*np.sin(a))[...,None]+o[:,None]*(W[:,None]*y)[...,None]
    c=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]);Q=np.stack([np.sin(a)[None]*W[:,None]+.4*np.cos(a)[None]*w,np.broadcast_to(c[:,None],(n+1,lados)),np.full((n+1,lados),float(num))],-1);return grade(L,True),grade(Q,True)
_g={}
def _guarda(f):
    def h():
        if f.__name__ not in _g: _g[f.__name__]=f()
        return _g[f.__name__]
    return h
@_guarda
def cabelo_():
    """as mesmas mechas do boneco (mesmas curvas, larguras e sorteios), em alta"""
    m=M();Q=[];orig=cabelo.mecha
    def mecha(m,P,w,c,r,alto=.55,brilho=1.,j='head',eixo=None,tom=1.,raiz=.72,pb=None,cheia=1.7):
        tom=tom*r.uniform(.88,1.12);r.uniform(-.05,.05);T,q=fio(P,w,alto,14,10,raiz,cheia,eixo,len(Q)+1);Q.append((len(m.t),q));n=len(T);m.t.extend(T);m.c.extend([c.b*tom]*n);m.j.extend([j]*n);m.e.extend([0]*n)
    aperta=cabelo.sob_chapeu
    def sob(m,n0):   # as mechas apertadas pelo chapeu ficam uma por cima da outra, nunca no mesmo lugar (senao o render pontilha)
        P=(np.array(m.t[n0:],float)-OH)@RH;q=np.hypot(P[...,0],P[...,2]);y=P[...,1];mole=lambda x,l,f:np.where(x>l-f,l-f*np.exp(-np.maximum(0,x-l+f)/f),x)   # o mesmo cone de cabelo.sob_chapeu, com aperto gradual
        lim=np.interp(y,[-.02,.06,.5,.98,1.25,1.4],[1.60,1.28,1.10,.95,.55,.05]);n=np.where(y>-.02,mole(q,lim,.14),q);k=n/np.maximum(q,1e-6);P[...,0]*=k;P[...,2]*=k
        teto=np.interp(q,[1.3,1.38,2.12],[9.,.0,-.28]);P[...,1]=np.where((q>1.3)&(y<.35),mole(y,teto,.10),P[...,1]);m.t[n0:]=list(P@RH.T+OH)
    cabelo.mecha,cabelo.sob_chapeu=mecha,sob
    try: cabelo.donecker(m)
    finally: cabelo.mecha,cabelo.sob_chapeu=orig,aperta
    T=np.array(m.t,float);loc=T*V(3,.5,3);tx=np.zeros(len(T),np.int8)
    for i,q in Q: loc[i:i+len(q)]=q;tx[i:i+len(q)]=TEX['cabelo']
    return cabeca(T),negro(np.array(m.c)),loc,tx
def triangulos_do_cabelo():
    """quantos triangulos o cabelo do boneco do video tem: eles ficam logo antes do chapeu"""
    if 'n' not in _g: m=M();cabelo.donecker(m);_g['n']=len(m.t)
    return _g['n']
# contorno da barba: o mesmo de don.py (pr), subindo pela costeleta ate a orelha; faixa = altura da barba curta em cada ponto
BARBA=np.array([(-1.18,7.86),(-1.13,7.62),(-1.01,7.40),(-.86,7.25),(-.62,7.12),(-.34,7.0),(0,6.95),(.34,7.0),(.62,7.12),(.86,7.25),(1.01,7.40),(1.13,7.62),(1.18,7.86)])
FAIXA=np.array([.06,.07,.07,.10,.17,.21,.29,.21,.17,.10,.07,.07,.06])
def _borda(u):
    """u de -1 a 1 ao longo do queixo: ponto de baixo, ponto de cima (x,y) da barba"""
    k=(np.asarray(u,float)+1)/2*(len(BARBA)-1);i=np.arange(len(BARBA));f=lambda a:np.interp(k,i,a);b=np.stack([f(BARBA[:,0]),f(BARBA[:,1])],-1);d=np.stack([-b[...,0]*.80,np.maximum(.25,7.95-b[...,1])],-1);d/=np.linalg.norm(d,axis=-1,keepdims=True);return b,b+d*f(FAIXA)[...,None]
@_guarda
def barba_():
    """barba curta e cheia: fundo escuro na faixa inteira e fios curtos por cima, com a borda de cima em pontas"""
    r=np.random.default_rng(23);u=np.linspace(-1,1,161);b,c=_borda(u);v=np.linspace(-.10,.96,15)[:,None,None];X=b*(1-v)+c*v;h=.050+.050*np.sin(math.pi*np.clip((v+.10)/1.06,0,1))**.6;P=colado(X,h[...,0]);T=[grade(P)];g=np.broadcast_to(np.stack([u*5.2,u*0,u*0],-1),P.shape)+v*V(0,.35,0)*1.;Q=[grade(g)];n=1
    def pelo(a,e,v0,v1,w,alto,h):   # um fio curto, da altura v0 a v1 da faixa
        nonlocal n
        b0,c0=_borda(np.clip(a,-1,1));b1,c1=_borda(np.clip(e,-1,1));p=b0+(c0-b0)*v0;z=b1+(c1-b1)*v1;T_,Q_=fio([colado(p,h[0]),colado((p+z)/2,h[1]),colado(z,h[2])],w,alto,5,6,.8,1.4,HC,900+n);T.append(T_);Q.append(Q_);n+=1
    for i in range(300): a=r.uniform(-1,1);v0=r.uniform(.25,.95);pelo(a,a*.985+r.uniform(-.022,.022),v0,v0-r.uniform(.35,.75),r.uniform(.022,.040),.42,(.070,.104,.082))   # fios soltos, sem fileira
    for i in range(120): a=-1+2*(i+r.uniform(0,1))/120;pelo(a,a+r.uniform(-.018,.018),.70,1.+r.uniform(.05,.42)*(.35+.65*math.exp(-(a/.42)**2)),r.uniform(.024,.044),.45,(.066,.074,.050))   # a borda de cima, em pontas de tamanhos diferentes
    for i in range(90): a=-.9+1.8*(i+r.uniform(0,1))/90;pelo(a,a*.99,.20,-r.uniform(.12,.34),r.uniform(.026,.042),.5,(.080,.095,.070))   # a de baixo
    k=np.concatenate([np.full(len(t),r.uniform(.8,1.25)) for t in T]);T=np.concatenate(T);return cabeca(T),negro(COR['hair'])[None]*k[:,None]*1.15,np.concatenate(Q),np.full(len(T),TEX['cabelo'],np.int8)
PONTOS_BARBA=lambda:cabeca(np.concatenate([colado((b+c)/2,.10) for b,c in [_borda(np.linspace(-.72,.72,13))]]))
@_guarda
def nariz_():
    """nariz pequeno e redondo, da cor da pele, como nas poses oficiais (no video ele e so um triangulo)"""
    a,b=np.meshgrid(np.linspace(0,2*math.pi,25),np.linspace(0,math.pi,13));c=V(0,7.705,fz(0.,7.705)-.012);P=c+np.stack([.098*np.sin(b)*np.cos(a),.082*np.cos(b)-.018*np.sin(b)*np.sin(a),.105*np.sin(b)*np.sin(a)],-1);T=grade(P);return cabeca(T),np.tile(COR['skin']*V(1.,.90,.86),(len(T),1)),T,np.full(len(T),TEX['pele'],np.int8)
@_guarda
def chapeu_():
    """o mesmo perfil do chapeu do boneco, redondo, em palha trancada; faixa de pano e fiapos na aba"""
    n=121;a=np.linspace(0,2*math.pi,n);L=[]
    def volta(prof,m,cor,tx,suav=True,onda=0.):
        p=suave(prof,m) if suav else np.asarray(prof,float);P=np.stack([p[:,1:]*np.sin(a),np.broadcast_to(p[:,:1],(len(p),n))+onda*np.sin(3*a+1)*(p[:,1:]/2.2)**3,p[:,1:]*np.cos(a)*.97],-1);T=grade(P);L.append((T,np.tile(cor,(len(T),1)),T,np.full(len(T),TEX[tx],np.int8)))
    s,s2=COR['straw'],COR['straw2'];o=.014
    volta([(.06,1.36),(-.06,1.66),(-.15,1.92),(-.22,2.12)],14,s2,'palha',onda=o);volta([(-.22,2.12),(-.19,2.20),(-.10,2.245),(.02,2.235),(.10,2.18),(.12,2.10)],12,s,'palha',onda=o);volta([(.12,2.10),(.15,1.86),(.17,1.62),(.20,1.40)],14,s,'palha',onda=o)
    volta([(.17,1.425),(.21,1.462),(.34,1.455),(.48,1.445),(.535,1.425),(.55,1.36)],12,COR['band'],'tecido');volta([(.50,1.385),(.72,1.29),(.98,1.12),(1.17,.90),(1.31,.62),(1.39,.32),(1.42,.004)],26,s,'palha');volta([(.02,1.38),(.5,1.2),(.9,1.0),(1.25,.4),(1.3,.01)],10,s2*.6,'palha')
    r=np.random.default_rng(5)
    for i in range(54):
        g=r.uniform(0,2*math.pi);q=r.uniform(2.12,2.22);y=r.uniform(-.17,.08);d=V(math.sin(g+r.uniform(-.9,.9)),r.uniform(-.5,.5),math.cos(g+r.uniform(-.9,.9)));p=V(q*math.sin(g),y,q*math.cos(g)*.97);T,_=fio([p,p+d*.06,p+d*r.uniform(.08,.17)+[0,-.02,0]],r.uniform(.008,.014),1.,4,5,.9,1.2,p-V(0,1,0));L.append((T,np.tile(s*r.uniform(.8,1.3),(len(T),1)),T,np.zeros(len(T),np.int8)))
    T,C,Q,X=[np.concatenate([l[i] for l in L]) for i in range(4)];return cabeca(T@RH.T+OH),C,Q,X
@_guarda
def cachecol_():
    """o mesmo cachecol (voltas, bico rasgado na frente), com dobras de pano"""
    n=145;a=np.linspace(0,2*math.pi,n);v=np.linspace(0,1,40)[:,None];L=[]
    for prof,sz,o,R,A,f in(([(6.30,1.36),(6.52,1.38),(6.78,1.12),(7.0,.86),(6.92,.62)],.82,V(0,0,.02),np.eye(3),.085,0.),([(6.70,.99),(6.95,1.04),(7.14,.82),(7.02,.6)],.86,V(0,0,.05),rot('z',4),.060,1.7)):
        p=suave(prof,40);d=np.gradient(p,axis=0);nr=np.stack([-d[:,1],d[:,0]],1);nr/=np.linalg.norm(nr,axis=1,keepdims=True);nr*=np.sign(nr[8,1]) or 1
        k=A*np.sin(2*math.pi*(1.9*v+.55*np.sin(a+.8+f)+.16*np.sin(2*a+f)))+A*.5*np.sin(2*math.pi*(3.7*v-.7*np.sin(a-.6+f)+.2*np.cos(3*a)));k=k*np.sin(math.pi*np.clip(v*.9+.10,0,1))**.5
        y=p[:,:1]+nr[:,:1]*k;q=p[:,1:]+nr[:,1:]*k;L.append(grade(np.stack([q*np.sin(a),y,q*np.cos(a)*sz],-1)@R.T+o))
    xs=np.linspace(-1.2,1.28,9);dep=[.12,.35,.3,.6,.68,1.05,.95,1.12,.55];K=[]
    for i in range(8): ya,yb=6.55-dep[i],6.55-dep[i+1];K+=[(xs[i],ya),((xs[i]+xs[i+1])/2+.03,min(ya,yb)-.28)]
    K=np.array(K+[(xs[8],6.55-dep[8])]);x=np.unique(np.concatenate([np.linspace(-1.2,1.28,150),K[:,0]]));yb=np.interp(x,K[:,0],K[:,1]);w=np.linspace(0,1,44)[:,None];y=6.80+(yb-6.80)*w
    z=1.02-.42*(np.abs(x)/1.3)**2-.10+.20*np.minimum(1,(6.80-y)/.28)+w*(.115*np.sin(2*math.pi*(1.15*x+.35*w+.1))+.060*np.sin(2*math.pi*(2.6*x-.4*w+.3)));P=np.stack([np.broadcast_to(x,y.shape),y,z],-1);L+=[grade(P),grade(P-V(0,0,.035))]
    T=np.concatenate(L);return T,np.tile(COR['red']*.74,(len(T),1)),T,np.full(len(T),TEX['tecido'],np.int8)
# ---------- maos: as juntas sao as de don.mao; a pele e a luva viram uma superficie so, sem caixas
_CUBO=np.array([(0,0,0),(1,0,0),(1,1,0),(0,1,0),(0,0,1),(1,0,1),(1,1,1),(0,1,1)]);_TET=((0,5,1,6),(0,1,2,6),(0,2,3,6),(0,3,7,6),(0,7,4,6),(0,4,5,6))
def malha_campo(f,lo,hi,h):
    """superficie onde o campo f vale zero, com a normal tirada do proprio campo: devolve T e N"""
    g=[np.arange(a,b+h,h) for a,b in zip(lo,hi)];X=np.stack(np.meshgrid(*g,indexing='ij'),-1);D=f(X);S=[]
    n=np.array(D.shape)-1;c=np.stack([D[a:a+n[0],b:b+n[1],d:d+n[2]] for a,b,d in _CUBO],-1);k=np.argwhere((c.min(-1)<0)&(c.max(-1)>0));dc=c[tuple(k.T)];pc=np.asarray(lo)+(k[:,None]+_CUBO[None])*h
    for t in _TET:
        d,p=dc[:,t],pc[:,t];q=(d<0).sum(1);o=np.argsort(d,axis=1);d=np.take_along_axis(d,o,1);p=np.take_along_axis(p,o[...,None],1);e=lambda m,i,j:p[m,i]+(p[m,j]-p[m,i])*(d[m,i]/(d[m,i]-d[m,j]))[:,None]
        m=q==1;S.append(np.stack([e(m,0,1),e(m,0,2),e(m,0,3)],1));m=q==3;S.append(np.stack([e(m,0,3),e(m,1,3),e(m,2,3)],1));m=q==2;a,b,cc,dd=e(m,0,2),e(m,0,3),e(m,1,3),e(m,1,2);S+=[np.stack([a,b,cc],1),np.stack([a,cc,dd],1)]
    T=np.concatenate(S);ar=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1);T=T[ar>1e-9];x=T.reshape(-1,3);u=h*.35;N=np.stack([f(x+u*np.eye(3)[i])-f(x-u*np.eye(3)[i]) for i in range(3)],-1);N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9);return T,N.reshape(-1,3,3)
def _cap(X,a,b,ra,rb):
    d=b-a;t=np.clip(((X-a)@d)/(d@d+1e-12),0,1);return np.linalg.norm(X-a-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t)
def _une(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
GROSSO=(.066,.076,.081,.077)   # mindinho, anelar, medio, indicador
def juntas_mao(s,p):
    """os cinco dedos no espaco da mao parada: [(base, junta, ponta, costas, grossura)], do mindinho ao indicador e depois o polegar. As contas sao as de don.mao"""
    L=[]
    for i in range(4):
        a,b=p[(3-i)*2],p[(3-i)*2+1];z=(-.2+i*.135)*1.10;sl=1-min(1,max(0,a)/90);R=rot('x',(i-1.5)*-p[8]*sl)@rot('z',-s*a);R2=R@rot('z',-s*b);k=V(s*.02,-.30,z);l2=.2+.10*(1-min(1,max(0,b)/90));j=k+R@V(0,-.32,0);L.append((k+R@V(0,.06*sl,0),j,j+R2@V(0,.02-l2,0),R2@V(s,0,0),GROSSO[i]))
    B=V(-s*.08,.14,.20);mi=p[9:12]*[-s,1,1];pt=p[12:15]*[-s,1,1];d=(pt-mi)/np.linalg.norm(pt-mi);c=V(s*.55,.25,1.);c-=d*(c@d);L.append((B,mi,pt,c/np.linalg.norm(c),.086));return L
def mao_(s,p,escala=MAO_K):
    """mao de cinco dedos em luva sem ponta, na pose p (a lista de 15 numeros de don.dedos). Devolve pecas soltas (T, N, cor, textura) no espaco do boneco parado"""
    ab=1-min(1,max(0,p[:8].mean()/90));J=juntas_mao(s,p);h=V(.25-.085*ab,.27,.29+.015*ab)
    def palma_(X): q=np.abs(X-V(0,.0,0))/1.;q=q-(h-.13);return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-.13
    def luva(X):
        a=palma_(X);pulso=_cap(X,V(0,.18,0),V(0,.42,0),.235,.25);a=_une(a,pulso,.10);r=a
        for i,(b,j,t,c,g) in enumerate(J):
            d=j-b;l=np.linalg.norm(d);u=d/l;e=.93 if i<4 else .80;f=_cap(X,b,j,g+.022,g+.015);cano=np.abs(np.linalg.norm((X-b)-((X-b)@u)[...,None]*u,axis=-1)-(g+.012));aro=np.hypot(cano,(X-b)@u-l*e+.012)-.017;f=np.minimum(np.maximum(f,(X-b)@u-l*e),aro);r=np.minimum(r,_une(a,f,.075))
        return r
    def pele(X):
        r=None
        for i,(b,j,t,c,g) in enumerate(J): m=b+(j-b)*.55;f=_une(_cap(X,m,j,g*.97,g),_cap(X,j,t+(j-t)*.06,g*1.0,g*.90),.03);f=_une(f,np.linalg.norm(X-j-c*g*.22,axis=-1)-g*.92,.03);r=f if r is None else np.minimum(r,f)
        return r
    pts=np.concatenate([[b,j,t] for b,j,t,_,_ in J]+[[-h,h,V(-.25,.5,-.25),V(.25,.5,.25)]]);lo,hi=pts.min(0)-.15,pts.max(0)+.15;S=[]
    T,N=malha_campo(luva,lo,hi,.026);S.append((T,N,np.tile(COR['dark'],(len(T),1)),TEX['couro']));T,N=malha_campo(pele,lo,hi,.022);S.append((T,N,np.tile(COR['skin']*PELE_MAO,(len(T),1)),TEX['pele']))
    for i,(b,j,t,c,g) in enumerate(J):   # unhas
        d=(t-j)/np.linalg.norm(t-j);l=np.cross(d,c);u,v=np.meshgrid(np.linspace(-1,1,9),np.linspace(-1,1,9));rr=np.maximum(np.abs(u),np.abs(v));nn=np.maximum(np.hypot(u,v),1e-6);x,y=u*rr/nn,v*rr/nn;o=t+(j-t)*.06;w=g*.90
        X=o+d*(w*.18)+x[...,None]*l*w*.56+y[...,None]*d*w*.62+c*(w*np.sqrt(np.maximum(.05,1-(x*.56)**2-np.maximum(0,.18+y*.62)**2))+.006-.010*np.maximum(0,rr-.6)/.4)[...,None];T=grade(X);N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12);N*=np.sign(N@c)[:,None];S.append((T,np.repeat(N[:,None],3,1),np.tile(COR['skin']*V(1.02,1.10,1.22)*PELE_MAO,(len(T),1)),0))
    pu=V(0,.26,0);Rz=rot('z',s*13);c=V(s*1.12,6.3,0)+Rz@V(0,-2.46,0);return [(((T-pu)*escala+pu)@Rz.T+c,N@Rz.T,C,tx,T) for T,N,C,tx in S]
def placa_mao(s,p,escala=MAO_K):
    """a chapa nas costas da mao, no lugar da original"""
    ab=1-min(1,max(0,p[:8].mean()/90));m=M();don.box(m,((s*(.26-.085*ab)),.03,0),(.075,.36,.40),'x',COR['arm2']);T=np.array(m.t);pu=V(0,.26,0);Rz=rot('z',s*13);return ((T-pu)*escala+pu)@Rz.T+V(s*1.12,6.3,0)+Rz@V(0,-2.46,0),np.array(m.c),np.zeros(len(T))
def pontas_dedos(W,n,escala=None):
    """onde ficam as cinco pontas dos dedos no mundo, e para onde olham as costas de cada um"""
    escala=escala or W.get('mao_k',MAO_K);s=1 if n=='L' else -1;R,b=W['hand'+n];Rz=rot('z',s*13);pu=V(0,.26,0);f=lambda q:R@(Rz@((q-pu)*escala+pu)+V(s*1.12,6.3,0)+Rz@V(0,-2.46,0))+b;return [f(t+(j-t)*.06) for _,j,t,_,_ in juntas_mao(s,W['maos'][n])]
def barba_antiga():
    """os triangulos da faixa reta da barba do video (8 pedacos de 20): sem tirar, ela aparece por baixo da barba nova.
    Os 288 primeiros sao o proprio cranio, que tambem tem partes na cor do cabelo e precisa ficar inteiro"""
    don.posed({},t=0) if 'b' not in don._c else None;T,C,J=don._c['b'][:3];k=np.arange(len(T));return (J=='head')&(k>=288)&(k<int(np.argmax(J=='hat'))-triangulos_do_cabelo())&(np.abs(np.log(C+1e-4)-np.log(COR['hair']+1e-4)).max(1)<.2)&(T.mean(1)[:,1]<7.9)
# ---------- o boneco inteiro
def monta(pose,face='neutro',move=(0,0,0),yaw=0,t=.7,grupo=0,tira=(),mao_k=MAO_K,**k):
    """o Donecker pronto para o render: uma peca so, e as juntas W. tira: pecas trocadas pela cena ('chapeu')"""
    k.setdefault('fala',False)
    with olhos_redondos(): q=don.posed(pose,face,move,yaw,t=t,**k)
    W=q[3];W['mao_k']=mao_k;sem=set(k.get('sem',()));T0,C0,J0,_=don._c['b'];keep=~np.isin(J0,list(sem));n=int(keep.sum());T,C,E=[np.asarray(a,float) for a in q[:3]];nc=0 if 'cape' in sem else 14*9*2;nf=len(T)-n-nc
    # o que sai do boneco do video e volta refeito: cabelo, nariz, chapeu, cachecol e maos
    h0=int(np.argmax(J0=='hat'));troca=np.zeros(len(T0),bool);troca[h0-triangulos_do_cabelo():h0]=True;troca|=J0=='hat';troca|=(J0=='spine')&(C0[:,0]>20*C0[:,1])&(T0[:,:,1].max(1)>5.2);troca|=np.isin(J0,['handL','handR']);ce=T0.mean(1);troca|=(J0=='head')&(C0[:,0]>9*C0[:,1])&(np.abs(ce[:,0])<.12)&(ce[:,1]>7.7)&(ce[:,2]>1)
    troca|=barba_antiga()
    f=~troca[keep];Jk=J0[keep];L=[]
    inv=lambda j:(lambda X:(X-W[j][1])@W[j][0]);mundo=lambda j,X:X@W[j][0].T+W[j][1]
    for j in don.J:
        i=(Jk==j)&f
        if i.any():
            c=C[:n][i]
            if j=='head': e=(c.mean(1)<.16)&(c[:,1]>.17*c[:,0]);c=np.where(e[:,None],negro(c),c)
            L.append(peca((T[:n][i],c,E[:n][i]),grupo=grupo,tex='paleta',local=inv(j)))
    def poe(j,q,mat): X,c,loc,tx=q;p=peca((X,c,np.zeros(len(X))),grupo=grupo,niv=1,redondo=False,mat=mat);L.append(pronta(mundo(j,p[0].astype(float)),p[1]@W[j][0].T,p[2],0,p[4],grupo,tx,loc))
    if 'head' not in sem:
        L.append(peca((T[n:n+nf],C[n:n+nf],E[n:n+nf]),grupo=grupo));poe('head',cabelo_(),(.44,.05,0,0));poe('head',barba_(),(.50,.045,0,0));poe('head',nariz_(),(.46,.035,0,1.))
    if 'hat' not in sem and 'chapeu' not in tira: poe('hat',chapeu_(),(.62,.035,0,0))
    if 'spine' not in sem: poe('spine',cachecol_(),(.78,.025,0,0))
    for m,s in(('L',1),('R',-1)):
        if 'hand'+m in sem: continue
        A,b=W['hand'+m]
        for X,N,c,tx,loc in mao_(s,W['maos'][m],mao_k): L.append(pronta(X@A.T+b,N@A.T,c[:,None],0,(.46,.05,0,0) if tx==TEX['couro'] else (.30,.06,0,.6) if tx==0 else (.46,.035,0,1.),grupo,tx,loc))
        X,c,e=placa_mao(s,W['maos'][m],mao_k);L.append(peca((X@A.T+b,c*.22,e),grupo=grupo,mat=(.34,.22,.80,0),tex='metal',local=inv('hand'+m)))   # metal escuro: clara, a chapa parecia pele
    if nc: c=T[n+nf:];L.append(peca((c,np.tile(COR['red']*.80,(nc,1)),np.zeros(nc)),grupo=grupo,liso=70.,tex='tecido'))
    return junta(*L),W
