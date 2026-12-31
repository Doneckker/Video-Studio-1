"""Composicoes da thumb de "GTA 6 virou Jogo do Ano em 21 dias... merecia?". Quem gera e gera.py
O trofeu e desenho nosso: nao copia o do premio de verdade. Os dois lados aparecem com o mesmo peso (assunto com controversia)."""
from cine import *
import boneco
TITULO='GTA 6 virou Jogo do Ano em 21 dias… merecia?'
ASSUNTO=('GTA 6',)
def trofeu(o,s=1.,R=None,abre=7.):
    """taca de ouro com a chama do canal em cima, rachada ao meio; as duas metades tombam abre graus. Devolve as pecas"""
    m=M();c=srgb('#e0a030');lathe(m,[(-1.95,.95),(-1.72,.95),(-1.62,.74),(-1.42,.70),(-1.30,.30),(-1.0,.17),(-.78,.24),(-.70,.17),(-.55,.30),(-.35,.72),(.05,1.04),(.55,1.18),(1.05,1.22),(1.12,1.30),(1.20,1.28),(1.20,1.14),(.6,1.02),(.1,.8),(-.25,.3),(-.3,.01)],'x',c,seg=44,cap=(1,0))
    for k in(-1,1):   # asas
        P=boneco.suave([V(k*1.12,.86,0),V(k*1.62,.98,0),V(k*1.78,.55,0),V(k*1.45,.10,0),V(k*.92,-.06,0)],22);a=np.linspace(0,2*math.pi,12,endpoint=False);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);X=np.cross(T,V(0,0,1));G_=P[:,None]+.115*(np.cos(a)[None,:,None]*X[:,None]+np.sin(a)[None,:,None]*V(0,0,1));q=boneco.grade(G_,True);m.t.extend(q);m.c.extend([c]*len(q));m.j.extend(['x']*len(q));m.e.extend([0]*len(q))
    T=np.array(m.t);C=np.array(m.c);R=np.eye(3) if R is None else R;rac=lambda y:.17*np.sin(y*4.3)+.10*np.sin(y*9.1+1.)-.02;L=[];cx=T.mean(1);ladoE=cx[:,0]<rac(cx[:,1])
    # cada metade: os triangulos do lado dela, com a beira encostada na linha da rachadura
    for k,i in((-1,ladoE),(1,~ladoE)):
        t=T[i].copy();y=t[...,1];b=rac(y);t[...,0]=np.where(k*(t[...,0]-b)<0,b,t[...,0]);ar=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1);t,co=t[ar>1e-7],C[i][ar>1e-7];pv=V(0,-1.95,0);r=rot('z',-k*abre);w=lambda X:(((X-pv)@r.T+pv)*s)@R.T+V(*o);L.append(peca((w(t),co,np.zeros(len(t))),50,grupo=1,mat=(.17,.20,.95,0)))
    y=np.linspace(-1.9,1.05,26);x=rac(y);la=.05+.30*(y+1.95)/3.*math.tan(math.radians(abre))*3;z=.25;N=M()   # a luz que sai de dentro
    for i in range(25): N.quad(V(x[i]-la[i],y[i],-z),V(x[i]+la[i],y[i],-z),V(x[i+1]+la[i+1],y[i+1],-z),V(x[i+1]-la[i+1],y[i+1],-z),srgb('#ff3a12'),'x')
    n=static(N);L.append(peca(((n[0]*s)@R.T+V(*o),n[1],np.full(len(n[2]),5.)),0,grupo=1));return L
def drama(f):
    """ele segura a taca rachada no meio; o fundo se divide em azul e vermelho bem na linha da rachadura"""
    t=.6;D,W=donecker_t({'spine':(2,8,0),'head':(3,2,-7)},expr('ironico',ox=.13,oy=.02,pal=.30,sorr=-.62,tor=.8,larg=1.05,altR=.10,altL=.02),(-1.25,0,0),0,t=t,wind=.3,hand=(('L',(2.25,6.05,1.40)),),maos={'L':'aberta','R':'solta'},pulso={'L':((.10,.55,.83),(-.10,.85,-.50))})
    a=rosto_de(W);h=palma(W,'L',.25,.10,0)[0];o=h+V(.30,1.18,.10);T=trofeu(o,.58,rot('z',-6)@rot('y',-10));E=esquema('brasa',a+V(.8,0,0),1,'#ffb050');E['luzes'][0]=(a[0]+4.5,a[1]+2.5,a[2]+8,4.2,3.1,2.1,7,1.4);E['luzes'][3]=(a[0]+6.5,a[1]+2.5,a[2]-5,12,1.6,.9,6,1.);E['luzes'].append((o[0],o[1]+.4,o[2]+1.6,1.6,.35,.10,2.2,.4))
    q=dict(shorts=plano((.35,6.85,0),'close',0,dist=13.0,alt=1.2,fov=46,gira=5),tiktok=plano((.35,6.60,0),'close',-5,dist=13.0,alt=1.0,fov=51,gira=4))[f]
    E['luzes']+=[(-6,11,-7,3.0,4.2,9.0,8,1.5),(7,11,-7,11,1.4,.8,8,1.5)]
    def pos(R):
        h_,w=R['z'].shape;xx=np.linspace(0,1,w,dtype=np.float32)[None,:,None];yy=np.linspace(0,1,h_,dtype=np.float32)[:,None,None];cx=na_tela(R['cam'],o)[0]/w;k=1/(1+np.exp(-(xx-cx-.03*np.sin(yy*9)+(yy-.42)*.16)*40));ceu=(srgb('#22366c')*(1-k)+srgb('#86090f')*k)*(.62*np.exp(-((yy-.34)/.34)**2)+.05);return revela(R,1.0,.40,None,feixes(R,V(-5,17,-12),.40,'#8fa8ff',9,.75,4,(0,1))+feixes(R,V(6,17,-12),.55,'#ff2418',9,.75,6,(0,1))+fagulhas(R,30,8,(0,.05,1,.7),.7,z=8.),ceu.astype(np.float32),vinheta=.62,centro=(.5,.40))
    L=('GTA 6 GANHOU','E DIVIDIU','OS JOGADORES');return dict(pecas=[D,*T],cam=q,luz=E,fundo=((0,0,0),(0,0,0),1.),foco=a+V(0,0,.5),abertura=.14,revela=pos,rostos=[rosto_caixa(W)],objetos={'taca':o+V(0,.4,1)},frase=L,assunto=ASSUNTO,W=W,maos=('L',),textos=frase(L,f))
ESTILOS=dict(drama=drama)
