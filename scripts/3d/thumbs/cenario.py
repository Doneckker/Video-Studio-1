"""Cenario das thumbs: ceu com lua e nuvens, ruinas de castelo, pedras, labaredas e fagulhas. Fantasia sombria com luz de fogueira (STYLE_GUIDE.md).
As malhas entram em 'pecas'; ceu, labareda e fagulha sao luz somada na imagem, em luz linear, por revela(ceu=, soma=)."""
import math,numpy as np,cv2
from don import M,box,lathe,srgb,rot
from luz import peca,na_tela
V=lambda *a:np.array(a,float)
# ---------- ruido em lote
def _h(i,j,k): h=(i.astype(np.int64)*374761393+j.astype(np.int64)*668265263+k*1440662683)&0xffffffff;h=((h^(h>>13))*1274126177)&0xffffffff;return (((h^(h>>16))&0xffffff)/16777216.).astype(np.float32)
def ruido(x,y,s=0):
    i,j=np.floor(x),np.floor(y);u,v=x-i,y-j;u=u*u*(3-2*u);v=v*v*(3-2*v);return (_h(i,j,s)*(1-u)+_h(i+1,j,s)*u)*(1-v)+(_h(i,j+1,s)*(1-u)+_h(i+1,j+1,s)*u)*v
def fbm(x,y,s=0,o=5):
    r=0;a=.5;t=0
    for i in range(o): r=r+a*ruido(x,y,s+i);t+=a;a*=.5;x=x*2.03+3.1;y=y*2.01+7.7
    return r/t
def deg(a,b,x): x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
def _g(a,s): return cv2.GaussianBlur(a,(0,0),max(.3,s)) if s<=12 else cv2.resize(cv2.GaussianBlur(cv2.resize(a,None,fx=1/4,fy=1/4,interpolation=cv2.INTER_AREA),(0,0),s/4),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_LINEAR)
# ---------- ceu
def ceu_noite(R,lua=(.80,.12),raio=.10,alto='#0b1533',baixo='#2a2140',brasa='#7a2e10',nuvem=.8,seed=3,k=1.,luar='#ffe6bd',halo=1.):
    """ceu de noite com lua. lua: centro em partes da largura e da altura, ou um ponto do mundo (3 numeros), para alinhar com um objeto; raio: parte da largura. lua=None: sem lua"""
    h,w=R['z'].shape;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);x,y=xx/w,yy/w;g=(yy/h)[...,None];c=srgb(alto)*(1-deg(0,.8,g))+srgb(baixo)*deg(0,.8,g);c=c+srgb(brasa)*np.exp(-((1-g)/.30)**2)*.8;L=srgb(luar)
    n=fbm(x*2.1+1.3*fbm(x*1.7,y*3.1,seed+9,3),y*5.2,seed);m=deg(.44,.78,n)*nuvem;d=np.full((h,w),99.,np.float32)
    if lua is not None:
        if len(lua)==3: px,py,_=na_tela(R['cam'],lua);lx,ly=px/w,py/w
        else: lx,ly=lua[0],lua[1]*h/w
        d=np.hypot(x-lx,y-ly)/raio;cr=fbm((x-lx)/raio*2.1+5,(y-ly)/raio*2.1,seed+20,5);dis=deg(1.012,.985,d)[...,None];face=(L*(.42+.85*deg(.25,.75,cr))[...,None]*(1-.35*np.clip(d,0,1)**3)[...,None]*1.25)
        ha=(np.exp(-np.maximum(d-1,0)/.55)*.15+np.exp(-np.maximum(d-1,0)/2.4)*.028)*halo;c=c+L*ha[...,None];c=c*(1-dis)+face*dis
    nu=srgb('#141a30')*.8+(L*.45+srgb('#8fa2d8')*.55)*(np.exp(-(d/3.4)**2)*.34*(1.25-n)*halo+.010)[...,None];q=(m*(1-.55*deg(1.1,.9,d)))[...,None];return ((c*(1-q)+nu*q)*k).astype(np.float32)
# ---------- ruinas
def _arco(x,w,h): u=abs(x)/(w/2);return -1 if u>=1 else h-w*.5+w*.62*math.sqrt(max(0,1-u*u))**1.15   # altura do vao em x: janela de ponta
def muralha(m,x0,x1,z,alt,vaos=(),esp=1.6,cor='#5a5360',seed=1,quebra=2.2,passo=.42):
    """muro de pedra com topo quebrado e janelas de ponta. vaos: [(centro x, largura, pe, altura)]"""
    r=np.random.default_rng(seed);n=max(2,int((x1-x0)/passo));to=np.repeat(r.uniform(-quebra,.2,n//4+2),4)[:n];to=np.round((alt+to)/1.05)*1.05;c=srgb(cor)
    for i in range(n):
        a,b=x0+(x1-x0)*i/n,x0+(x1-x0)*(i+1)/n;xm=(a+b)/2;t=to[i]+(1.05 if (i//3)%2 and r.uniform()<.8 else 0);S=[(-1.,t)]
        for cx,w,pe,h in vaos:
            q=_arco(xm-cx,w,h)
            if q>0: S=[s for y0,y1 in S for s in((y0,min(y1,pe)),(max(y0,pe+q),y1)) if s[1]-s[0]>.05]
        for y0,y1 in S: box(m,(xm,(y0+y1)/2,z),(b-a+.01,y1-y0,esp),'x',c)
def torre(m,o,r_,alt,cor='#5a5360',seed=1,ameias=9):
    """torre redonda com ameias e uma janela funda"""
    c=srgb(cor);lathe(m,[(-1,r_*1.12),(1.5,r_*1.02),(alt-2.2,r_),(alt-1.6,r_*1.16),(alt,r_*1.16)],'x',c,o,seg=22)
    q=np.random.default_rng(seed)
    for i in range(ameias):
        if q.uniform()<.82: a=2*math.pi*i/ameias;box(m,(o[0]+r_*1.05*math.sin(a),o[1]+alt+.6,o[2]+r_*1.05*math.cos(a)),(r_*.42,1.3,.5),'x',c,rot('y',math.degrees(a)))
    for a in(-20,24): g=math.radians(a);box(m,(o[0]+r_*1.0*math.sin(g),o[1]+alt*(.62 if a<0 else .40),o[2]+r_*1.0*math.cos(g)),(r_*.22,2.2,.3),'x',srgb('#0a070a'),rot('y',a))
def _st(m): return np.array(m.t),np.array(m.c),np.array(m.e,float)
def castelo(o=(0,0,-34),s=1.,cor='#37323d',seed=4,lado=1):
    """ruina de castelo para o fundo: muros com janelas de ponta e duas torres. lado: -1 espelha"""
    m=M();muralha(m,-26,-6,0,17,((-19,4.2,4,8),(-11.5,4.2,4,8)),seed=seed,cor=cor);muralha(m,-6,9,-4,11,((1.5,5.2,-1,9),),seed=seed+1,cor=cor);muralha(m,9,27,1,20,((14,3.6,7,8),(20.5,3.6,7,8)),seed=seed+2,cor=cor);torre(m,(-7,0,-1),2.6,24,cor,seed);torre(m,(25,0,0),3.4,28,cor,seed+1);T,C,E=_st(m);T=T*V(lado,1,1)*s+V(*o)
    return peca((T,C,E),0,redondo=False,mat=(.85,.03,0,0),tex='tijolo')
def pedra(o,s=1.,seed=1,achata=.7,cor='#4b4148',det=.34,n=56,grupo=-1,topo=None):
    """bloco de pedra bruta, com cantos. topo: altura (de -1 a 1) em que ele e cortado reto, para servir de mesa"""
    a,b=np.meshgrid(np.linspace(0,2*math.pi,n+1),np.linspace(0,math.pi,n//2+1));d=np.stack([np.sin(b)*np.sin(a),np.cos(b),np.sin(b)*np.cos(a)],-1);r=np.random.default_rng(seed);K=r.normal(size=(17,3));K/=np.linalg.norm(K,axis=1,keepdims=True);cut=r.uniform(.72,1.,17)
    q=np.min(np.where((d@K.T)>.05,cut/np.maximum(d@K.T,.05),9.),-1);q=np.minimum(q,1.15);f=fbm(d[...,0]*2.3+seed*7+d[...,2]*1.7,d[...,1]*2.3+d[...,2]*2.1,seed);q=q*(1+det*(f-.5));P=d*q[...,None]*V(1,achata,1)
    if topo is not None: P[...,1]=np.minimum(P[...,1],topo*achata+.05*(f-.5))
    P=P*s+V(*o);A,B=P[:-1],P[1:];T=np.concatenate([np.stack([A[:,:-1],A[:,1:],B[:,1:]],2).reshape(-1,3,3),np.stack([A[:,:-1],B[:,1:],B[:,:-1]],2).reshape(-1,3,3)]);ar=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1);T=T[ar>1e-9]
    return peca((T,np.tile(srgb(cor),(len(T),1)),np.zeros(len(T))),32,redondo=False,niv=1,grupo=grupo,mat=(.80,.035,0,0),tex='pedra')
def chao_pedra(cor='#4a4048',y=0.,ext=60): m=M();box(m,(0,y-.5,-ext/2+14),(ext*2,1,ext*1.6),'x',srgb(cor));return peca(_st(m),0,redondo=False,mat=(.82,.03,0,0),tex='pedra')
# ---------- fogo e fagulhas: luz somada
def _na_frente(R,z): zo=(R['z']-400*R['vazio'])/np.maximum(1-R['vazio'],.02);return np.clip(R['vazio']+(1-R['vazio'])*(zo>z),0,1)
def labareda(R,p,alt=3.,larg=1.6,seed=0,k=1.,borra=0.,frente=False):
    """fogo nascendo no ponto p do mundo, com a altura e a largura dele. O que esta na frente tapa; borra: desfoque em partes da largura da imagem"""
    h,w=R['z'].shape;out=np.zeros((h,w,3),np.float32);x,y,z=na_tela(R['cam'],p);e=R['cam']['fl']/z;H,L=alt*e,larg*e;mg=3*borra*w;x0,x1=max(0,int(x-1.5*L-mg)),min(w,int(x+1.5*L+mg));y0,y1=max(0,int(y-1.45*H-mg)),min(h,int(y+.25*H+mg))
    if z<.1 or x1-x0<2 or y1-y0<2: return out
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32);u,v=(xx-x)/L,(y-yy)/H;r=np.random.default_rng(seed);S=np.zeros(u.shape+(3,),np.float32);vv=np.maximum(v,0)
    for i in range(6):   # linguas de fogo
        cx,al,la=(r.uniform(-.55,.55),r.uniform(.62,1.),r.uniform(.30,.46)) if i else (0,1.12,.50);a=v/al;n=fbm(u*2.0+i*9,vv*1.9+seed*5.3+i*3,seed+i,4);n2=fbm(u*5.5+i*4,vv*3.2+seed*2.1,seed+40+i,4);s=u-cx*(1-.45*a)+(n-.5)*1.15*np.clip(a,0,1.3)**.8;W=la*np.clip(1-a,0,1)**.72*np.clip(.35+a*3.2,0,1)
        q=np.clip(1-np.abs(s)/np.maximum(W,1e-3),0,1)*(a>-.05);q=np.clip(q*1.35+(n2-.5)*.85*(.3+a)*np.clip(q*5,0,1),0,1)*deg(-.06,.08,a)*(W>1e-3);S+=deg(0,.45,q)[...,None]*V(.95,.13,.012)*.8+deg(.25,.85,q)[...,None]*V(1.5,.52,.06)*.9+deg(.60,1.,q)[...,None]*V(1.8,1.25,.45)*(1-.55*np.clip(a,0,1))[...,None]
    S+=(np.exp(-((u/1.0)**2+((v-.32)/.62)**2))*.10)[...,None]*V(1.,.32,.05);S=S.astype(np.float32);S=_g(S,borra*w) if borra else S;out[y0:y1,x0:x1]=S*k;return out if frente else out*_na_frente(R,z)[...,None]
def fagulhas(R,n=70,seed=1,area=(0,0,1,1),k=1.,cor='#ff9a3c',tam=1.,bolha=.18,z=6.,livre=None):
    """fagulhas no ar, com rastro, e algumas grandes fora de foco. area: x0,y0,x1,y1 em partes da imagem; z: o que estiver mais perto que isso tapa; livre: caixa (px de 1080x1920) sem fagulha, para o rosto"""
    h,w=R['z'].shape;r=np.random.default_rng(seed);A=np.zeros((h,w),np.float32);B=np.zeros((h,w),np.float32);s=w/1080
    for i in range(n):
        x,y=r.uniform(area[0],area[2])*w,r.uniform(area[1],area[3])*h;g=r.uniform();t=r.uniform(1.1,3.2)*tam*s
        if livre and livre[0]*s<x<livre[2]*s and livre[1]*s<y<livre[3]*s: continue
        if g<bolha: cv2.circle(B,(int(x*8),int(y*8)),int(t*r.uniform(3.5,7)*8),float(r.uniform(.10,.30)),-1,cv2.LINE_AA,3)
        else: a=r.uniform(-.9,.9)-math.pi/2;l=t*r.uniform(1,5.5);cv2.line(A,(int(x*8),int(y*8)),(int((x+l*math.cos(a))*8),int((y+l*math.sin(a))*8)),float(r.uniform(.8,3.2)),max(1,int(round(t))),cv2.LINE_AA,3)
    c=srgb(cor);c=c/c.max();q=cv2.GaussianBlur(A,(0,0),.7*s+.2)+.55*cv2.GaussianBlur(A,(0,0),5*s);B=cv2.GaussianBlur(B,(0,0),1.6*s+.2);return ((q+B)*_na_frente(R,z)*k)[...,None]*c.astype(np.float32)
def bruma(R,y=.72,k=.5,cor='#5a3a34',seed=5,z=9.):
    """nevoa baixa atras de quem importa"""
    h,w=R['z'].shape;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);n=fbm(xx/w*2.4,yy/w*4.6,seed);return (deg(y-.35,y+.1,yy/h)*deg(.25,.8,n)*k*_na_frente(R,z))[...,None]*srgb(cor).astype(np.float32)
