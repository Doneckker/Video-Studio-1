"""Render das thumbs: os MESMOS modelos do video, com acabamento refinado e luz de verdade. O motor do video (r.c, eng.py) nao e tocado.
acabamento(): arredonda quinas de caixas (dedos, botas, placas) e alisa superficies curvas (chapeu, rosto). render_luz(): traca os raios e devolve as camadas."""
import os,sys,ctypes,math,numpy as np,cv2
_d=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.dirname(_d))
from eng import compila,fp,A,srgb
from don import P as COR
_l=ctypes.CDLL(compila(_d+'/luz.c',_d+'/luz_motor.so'));_l.limpa.restype=None
_F6=((0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))
def _malha_caixa(n):
    """cubo -1..1 com n divisoes por lado: pontos e triangulos"""
    u=np.linspace(-1,1,n+1);T=[]
    for ax in range(3):
        for s in(-1,1):
            for i in range(n):
                for k in range(n):
                    q=[]
                    for a,b in((i,k),(i+1,k),(i+1,k+1),(i,k+1)): p=np.zeros(3);p[ax]=s;p[(ax+1)%3]=u[a];p[(ax+2)%3]=u[b];q.append(p)
                    T+=[[q[0],q[1],q[2]],[q[0],q[2],q[3]]]
    return np.array(T)
def caixas(T):
    """acha as pecas feitas com box(): 12 triangulos seguidos sobre 8 cantos. Devolve o comeco de cada uma e os cantos"""
    n=len(T)-11
    if n<=0: return np.zeros(0,int),np.zeros((0,8,3))
    p=np.stack([T[:n,0],T[:n,1],T[:n,2],T[1:n+1,2],T[2:n+2,0],T[2:n+2,1],T[2:n+2,2],T[3:n+3,2]],1);ok=np.ones(n,bool)
    for f,(a,b,c,d) in enumerate(_F6):
        for j,t in((0,(a,b,c)),(1,(a,c,d))):
            for v,k in enumerate(t): ok&=np.abs(T[2*f+j:2*f+j+n,v]-p[:,k]).max(1)<1e-6
    i=[];u=-1
    for k in np.flatnonzero(ok):
        if k>u: i.append(k);u=k+11
    i=np.array(i,int);return i,p[i]
def arredonda(q,raio=.30,n=4,teto=.11):
    """troca cada caixa por uma de quinas redondas. raio: parte do lado menor; teto: raio maximo, no tamanho do mundo"""
    T,C,E=q[:3];i,p=caixas(T)
    if not len(i): return T,C,E
    fica=np.ones(len(T),bool);fica[(i[:,None]+np.arange(12)).ravel()]=False;B=_malha_caixa(n)
    # cantos na ordem (y -,+) x ((-1,-1),(1,-1),(1,1),(-1,1)) = (x,z)
    X=(p[:,[1,2,5,6]].mean(1)-p[:,[0,3,4,7]].mean(1))/2;Z=(p[:,[2,3,6,7]].mean(1)-p[:,[0,1,4,5]].mean(1))/2;Y=(p[:,4:].mean(1)-p[:,:4].mean(1))/2
    h=np.stack([np.linalg.norm(a,axis=1) for a in(X,Y,Z)],1)+1e-9;r=np.minimum(h.min(1)*2*raio,teto)[:,None]/h   # raio em cada eixo, na escala -1..1
    nb=len(B)*3;b=B.reshape(1,-1,3);rr=r[:,None,:];c=np.clip(b,-1+rr,1-rr);d=(b-c)/rr;L=np.linalg.norm(d,axis=2,keepdims=True);s=c+np.where(L>1e-6,d/np.maximum(L,1e-6),0)*rr   # quina redonda
    s=np.where(np.abs(d).max(2,keepdims=True)>1e-6,s,b);sx,sy,sz=s[...,0:1],s[...,1:2],s[...,2:3]
    w=[(1-sy)*(1-sx)*(1-sz),(1-sy)*(1+sx)*(1-sz),(1-sy)*(1+sx)*(1+sz),(1-sy)*(1-sx)*(1+sz),(1+sy)*(1-sx)*(1-sz),(1+sy)*(1+sx)*(1-sz),(1+sy)*(1+sx)*(1+sz),(1+sy)*(1-sx)*(1+sz)]
    t=sum(w[k]/8*p[:,None,k] for k in range(8)).reshape(-1,3,3);co=np.repeat(np.stack([C[k:k+12].mean(0) for k in i]),len(B),0);e=np.repeat(E[i],len(B))
    return np.concatenate([T[fica],t]),np.concatenate([C[fica],co]),np.concatenate([E[fica],e])
def normais(T,C,ang=48.,tom=.30):
    """normal e cor por canto: vizinhos com dobra menor que ang e cor parecida viram uma superficie lisa"""
    n=len(T);g=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);ar=np.linalg.norm(g,axis=1);u=g/np.maximum(ar,1e-12)[:,None]
    N=np.repeat(u[:,None],3,1).astype(float);K=np.repeat(C[:,None],3,1).astype(float)
    if ang<=0: return N,K
    q=np.round(T.reshape(-1,3)*2000).astype(np.int64);_,inv=np.unique(q,axis=0,return_inverse=True);inv=inv.ravel();o=np.argsort(inv,kind='stable');fi=o//3;co=math.cos(math.radians(ang))
    ini=np.flatnonzero(np.r_[True,inv[o][1:]!=inv[o][:-1]]);tam=np.diff(np.r_[ini,len(o)]);lum_=C.mean(1)+1e-4
    for t in np.unique(tam):
        if t<2 or t>40: continue
        s=ini[tam==t];ii=o[s[:,None]+np.arange(t)];ff=ii//3;U=u[ff];c=np.einsum('aik,ajk->aij',U,U);sg=np.where(c<0,-1.,1.);l=C[ff];d=np.abs(l[:,:,None]-l[:,None]).max(3)/np.maximum(lum_[ff][:,:,None],lum_[ff][:,None]);d=d+(np.abs(c)<co)
        lig=c>co;w=lig*ar[ff][:,None,:];nn=np.einsum('aij,ajk->aik',w,U);nn/=np.maximum(np.linalg.norm(nn,axis=2,keepdims=True),1e-12);wc=(lig&(d<tom))*ar[ff][:,None,:]+1e-12;kk=np.einsum('aij,ajk->aik',wc,l)/wc.sum(2,keepdims=True)
        ruim=w.sum(2)<=1e-12;nn[ruim]=U[ruim];N.reshape(-1,3)[ii.ravel()]=nn.reshape(-1,3);K.reshape(-1,3)[ii.ravel()]=kk.reshape(-1,3)
    return N,K
def curva(T,N,K,E,niv=3,minimo=.02):
    """divide os triangulos curvos e empurra os pontos para a superficie lisa (PN triangles): a silhueta tambem fica redonda"""
    # normal de cada ponta de aresta, somada entre os triangulos que dividem a aresta: os dois lados curvam igual e nao abre fresta
    q=np.round(T.reshape(-1,3)*2000).astype(np.int64);_,inv=np.unique(q,axis=0,return_inverse=True);inv=inv.reshape(-1,3);n0=len(T);ar=[(0,1),(1,0),(1,2),(2,1),(2,0),(0,2)];big=int(inv.max())+1
    ch=np.concatenate([inv[:,i].astype(np.int64)*big+inv[:,j] for i,j in ar]);nv=np.concatenate([N[:,i] for i,_ in ar]);_,gi=np.unique(ch,return_inverse=True);gi=gi.ravel();so=np.stack([np.bincount(gi,nv[:,c]) for c in range(3)],1);so/=np.maximum(np.linalg.norm(so,axis=1,keepdims=True),1e-9);EN=so[gi].reshape(6,n0,3)
    dif=np.maximum(np.linalg.norm(N[:,0]-N[:,1],axis=1),np.maximum(np.linalg.norm(N[:,1]-N[:,2],axis=1),np.linalg.norm(N[:,2]-N[:,0],axis=1)))>minimo
    dif|=np.abs(EN[[0,2,4]]-EN[[1,3,5]]).max((0,2))>minimo
    if not dif.any(): return T,N,K,E
    p,n,k=T[dif],N[dif],K[dif];EN=EN[:,dif]
    b=lambda i,j:(lambda m:(2*p[:,i]+p[:,j]-np.einsum('ij,ij->i',p[:,j]-p[:,i],m)[:,None]*m)/3)(EN[ar.index((i,j))])
    b210,b120,b021,b012,b102,b201=b(0,1),b(1,0),b(1,2),b(2,1),b(2,0),b(0,2);e=(b210+b120+b021+b012+b102+b201)/6;b111=e+(e-p.mean(1))/2
    def f(u,v):
        w=1-u-v;x=p[:,0]*w**3+p[:,1]*u**3+p[:,2]*v**3+3*(b210*w*w*u+b120*w*u*u+b201*w*w*v+b021*u*u*v+b102*w*v*v+b012*u*v*v)+6*b111*w*u*v
        m=n[:,0]*w+n[:,1]*u+n[:,2]*v;return x,m/np.maximum(np.linalg.norm(m,axis=1,keepdims=True),1e-9),k[:,0]*w+k[:,1]*u+k[:,2]*v
    G={(i,j):f(i/niv,j/niv) for i in range(niv+1) for j in range(niv+1-i)};S=[]
    for i in range(niv):
        for j in range(niv-i):
            S.append(((i,j),(i+1,j),(i,j+1)))
            if i+j<niv-1: S.append(((i+1,j),(i+1,j+1),(i,j+1)))
    R=[np.concatenate([np.stack([G[a][c] for a in t],1) for t in S]) for c in range(3)];r=~dif
    return np.concatenate([T[r],R[0]]),np.concatenate([N[r],R[1]]),np.concatenate([K[r],R[2]]),np.concatenate([E[r],np.tile(E[dif],len(S))])
# materiais pela cor da paleta do boneco: (aspereza, reflexo, metal, pele). Cor fora da paleta usa o padrao
MAT=dict(padrao=(.62,.04,0,0),skin=(.50,.035,0,1.),straw=(.58,.04,0,0),straw2=(.62,.04,0,0),band=(.55,.045,0,0),red=(.70,.03,0,0),red2=(.70,.03,0,0),arm=(.40,.06,.12,0),arm2=(.38,.06,.15,0),brz=(.30,.10,.75,0),steel=(.26,.12,.7,0),steel2=(.24,.14,.75,0),gold=(.24,.12,.7,0),gold2=(.28,.12,.7,0),buck=(.24,.12,.6,0),white=(.40,.012,0,0),iris=(.55,.006,0,0),blk=(.55,.005,0,0),hair=(.42,.05,0,0),hairh=(.42,.05,0,0),dark=(.58,.04,0,0),belt=(.46,.05,0,0))
# textura de cada cor da paleta: relevo e variacao calculados no render (tex, em luz.c). Nao ha imagem para baixar
TEX=dict(nada=0,palha=1,tecido=2,couro=3,metal=4,cabelo=5,pele=6,pedra=7,tijolo=8,ouro=9,barro=10)
TEXCOR=dict(skin='pele',straw='palha',straw2='palha',band='tecido',red='tecido',red2='tecido',arm='metal',arm2='metal',brz='metal',steel='metal',steel2='metal',gold='ouro',gold2='ouro',buck='metal',dark='couro',belt='couro',wood='couro',hair='nada',hairh='nada')
def texturas(C):
    """a textura de cada triangulo do boneco, pela cor da paleta"""
    nm=[k for k in TEXCOR if k in COR];Pq=np.stack([COR[k] for k in nm])+1e-4;d=np.abs(np.log(C+1e-4)[:,None]-np.log(Pq)[None]).max(2);j=d.argmin(1);return np.where(d.min(1)<.24,np.array([TEX[TEXCOR[k]] for k in nm])[j],0).astype(np.int8)
def materiais(C,mat=None):
    r=np.tile(np.array(MAT['padrao'],np.float32),(len(C),1))
    if mat is not None: r[:]=mat;return r
    nm=[k for k in MAT if k in COR];Pq=np.stack([COR[k] for k in nm])+1e-4;c=C+1e-4;d=np.abs(np.log(c)[:,None]-np.log(Pq)[None]).max(2);j=d.argmin(1);ok=d.min(1)<.24;r[ok]=np.array([MAT[k] for k in nm],np.float32)[j[ok]];return r
def peca(q,liso=48.,grupo=-1,raio=.30,mat=None,niv=3,redondo=True,tex=None,local=None):
    """prepara uma malha para o render: liso=0 deixa facetado (pedra, chao); grupo 0..3 pede mascara; mat troca o material.
    tex: nome em TEX, 'paleta' (pela cor do boneco) ou nada; local: funcao que leva os pontos ao espaco em que a textura fica parada"""
    if q is None or not len(q[2]): return None
    T,C,E=[np.asarray(a,float) for a in q[:3]]
    if redondo and liso: T,C,E=arredonda((T,C,E),raio)
    N,K=normais(T,C,liso)
    if liso and niv>1: T,N,K,E=curva(T,N,K,E,niv)
    return pronta(T,N,K,E,materiais(K.mean(1),mat),grupo,texturas(K.mean(1)) if tex=='paleta' else TEX[tex or 'nada'],T if local is None else local(T))
def pronta(T,N,K,E,mat,grupo=-1,tex=0,local=None):
    """junta as listas de uma peca que ja tem normais: T, N, K sao (n,3,3)"""
    n=len(T);f=lambda x,s:np.broadcast_to(np.asarray(x,np.float32),s).astype(np.float32);return f(T,(n,3,3)),f(N,(n,3,3)),f(K,(n,3,3)),f(E,(n,)),f(mat,(n,4)),np.full(n,grupo,np.int8),f(T if local is None else local,(n,3,3)),np.broadcast_to(np.asarray(tex,np.int8),(n,)).astype(np.int8)
def junta(*P): P=[p for p in P if p is not None and len(p[3])];return tuple(np.concatenate([p[i] for p in P]) for i in range(8))
def render_luz(pecas,W,H,eye,at,fov,luzes=(),sol=None,ceu=((.05,.045,.06),(.12,.12,.18)),fundo=((.03,.02,.03),(.02,.02,.05),.9),spp=48,rebate=2,abertura=0.,foco=None,gira=0.,desloca=(0,0),limpar=4,seed=7):
    """camadas em luz linear: cor, albedo, normal, fundura e as mascaras dos grupos.
    luzes: (x,y,z,r,g,b,alcance,tamanho); tamanho grande = sombra macia. sol: (dir, cor, abertura). abertura>0 desfoca o que esta fora de foco (distancia do olho). gira: inclina a camera, em graus"""
    G=[g for g in pecas if g is not None];c=[np.concatenate([g[i] for g in G]) for i in range(8)];eye=np.array(eye,float);at=np.array(at,float)
    f=at-eye;dist=np.linalg.norm(f);f/=dist;r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f)
    if gira: a=math.radians(gira);r,u=r*math.cos(a)+u*math.sin(a),u*math.cos(a)-r*math.sin(a)
    fl=H/2/math.tan(math.radians(fov)/2);cm=A(np.concatenate([eye,r,u,f,[fl,abertura,foco or dist,desloca[0]*W,desloca[1]*H]]));L=A(np.array(luzes).reshape(-1,8) if len(luzes) else np.zeros((1,8)))
    if sol: d=np.array(sol[0],float);S=np.r_[d/np.linalg.norm(d),sol[1],[sol[2] if len(sol)>2 else .05]]
    else: S=np.r_[0,1,0,0,0,0,0]
    out=np.empty((H,W,15),np.float32);b=[A(x) for x in(c[0],c[1],c[2],c[3],c[4])];gr=np.ascontiguousarray(c[5]);lo=A(c[6]);tx=np.ascontiguousarray(c[7]);pb=lambda a:a.ctypes.data_as(ctypes.POINTER(ctypes.c_byte))
    if _l.traca(*[fp(x) for x in b],pb(gr),fp(lo),pb(tx),len(c[3]),W,H,int(spp),int(rebate),fp(cm),fp(L),len(luzes),fp(A(S)),fp(A(np.array(ceu).ravel())),fp(A(np.r_[fundo[0],fundo[1],fundo[2]])),ctypes.c_uint(seed),fp(out)): raise MemoryError('faltou memoria no render da thumb')
    cor=out[...,:3].copy()
    if limpar: q=np.empty((H,W,3),np.float32);_l.limpa(fp(out),W,H,int(limpar),ctypes.c_float(.9),fp(q));cor=q
    P=dict(eye=eye,r=r,u=u,f=f,fl=fl,W=W,H=H,desl=desloca)
    return dict(cor=cor,alb=out[...,3:6],nor=out[...,6:9],z=out[...,9],mask=out[...,10:14],vazio=out[...,14],cam=P)
def na_tela(cam,p):
    """ponto do mundo -> pixel (x, y, fundura)"""
    d=np.array(p,float)-cam['eye'];z=d@cam['f'];return cam['W']/2-cam['desl'][0]*cam['W']+cam['fl']*(d@cam['r'])/z,cam['H']/2-cam['desl'][1]*cam['H']-cam['fl']*(d@cam['u'])/z,z
