"""Dark Souls 2: o elevador impossivel (productions/dark-souls-2-elevador)"""
import pecas
from truques import *
from duelo import no_ar,no_chao,chapeu,no_chapeu
import cv2
from scipy.spatial import cKDTree
from gigantes import poeirao,brilhinho,espada_na_mao,cabo,fumaca,sombrio
from bichos import elipsoide,passaro
from objetos import bate,relogio,ponteiros,mao_terno
from pistas import raios,vulto,enrolado,portal,lago
import povo
from lugares import chao,caixote,barril,tampo
from truques import _texto
from japao import tossindo,BOCA
from duelo import talho
from povo import luzt,corre,vive,faz,aventureiro,rumo
J_=lambda *a:join(*[q for q in a if q is not None])
def dk(pose,face=None,move=(0,0,0),yaw=0,t=0,**k):
    """o Donecker. Devolve malha e juntas"""
    q=posed(pose,face,tuple(move),yaw,t=t,**k);return q[:3],q[3]
from cenas.dark_souls_patches import no_tronco   # ponto do mundo -> ponto que hand=('R',...) espera
def pega(W,n,q,p=.17,f=.12,giro=0,s=1.):
    """prende uma peca de cabo na origem e ponta para +y na mao n fechada"""
    c,B=palma(W,n,p,f,0);R=align(V(0,1,0),B[:,2])@rot('y',giro);return (q[0]*s)@R.T+c,q[1],q[2]
G.update(
 poco=dict(sun=(.30,.55,.75),sunc=(.62,.50,.40,.7),amb=((.075,.058,.052),(.15,.135,.16)),fog=((.055,.040,.036),.010,(.030,.024,.028),.9),expo=1.34,bloom=.55),
 azul=dict(sun=(.45,.70,.55),sunc=(1.0,.90,.74,.8),amb=((.17,.17,.16),(.30,.36,.46)),fog=((.46,.58,.70),.0040,(.12,.26,.50),.95),expo=1.08,bloom=.42),
 lava=dict(sun=(-.35,.40,-.75),sunc=(.95,.36,.13,.8),amb=((.34,.105,.035),(.125,.075,.095)),fog=((.62,.17,.045),.0044,(.070,.020,.030),.95),expo=1.20,bloom=.55),
 veneno=dict(sun=(-.50,.60,.50),sunc=(.78,.84,.50,.8),amb=((.085,.12,.06),(.17,.24,.17)),fog=((.27,.36,.15),.0085,(.10,.17,.12),.95),expo=1.20,bloom=.48),
 passado=dict(sun=(-.55,.42,.60),sunc=(1.0,.64,.36,.9),amb=((.11,.085,.075),(.20,.17,.20)),fog=((.52,.31,.17),.0058,(.18,.13,.17),.95),expo=1.16,bloom=.5))
# ---- O ELEVADOR: plataforma redonda de madeira e ferro, alavanca no meio, quatro correntes e o sininho. Sempre o mesmo, em todas as cenas
RE=4.7   # raio
DE=V(-1.35,0,1.95)   # onde o Donecker fica em cima dele, na frente da alavanca
CORR_G=(86,274,148,212)   # angulos das quatro correntes: de frente, nenhuma passa por cima dele
SINO=V(3.05,6.55,-1.75)   # onde o sininho pende
@unico
def _plat():
    m=M();r=don.rng;c=srgb('#8a5a35');fe=srgb('#57525c');n=9;w=2*RE/n;z=lambda x:math.sqrt(max(0,(RE-.08)**2-x*x));D=V(0,-.34,0)
    for i in range(n):
        a,b=-RE+w*i+.05,-RE+w*(i+1)-.05;k=c*r.uniform(.76,1.16);P=[V(a,0,z(a)),V(b,0,z(b)),V(b,0,-z(b)),V(a,0,-z(a))]
        cortes=np.linspace(0,1,3+i%2);m.quad(*[p+D for p in P],k*.55,'x')
        for u,v in zip(cortes,cortes[1:]): g=.012;m.quad(mix(P[0],P[3],u+g),mix(P[1],P[2],u+g),mix(P[1],P[2],v-g),mix(P[0],P[3],v-g),k*r.uniform(.86,1.12),'x')
        m.quad(P[0],P[1],P[1]+D,P[0]+D,k*.7,'x');m.quad(P[2],P[3],P[3]+D,P[2]+D,k*.7,'x')
    lathe(m,[(0,RE-.34),(.16,RE-.30),(.18,RE+.14),(-.62,RE+.20),(-.66,RE-.24),(-.36,RE-.30)],'x',fe,seg=28,cap=(0,0))
    for i in range(20): a=2*math.pi*i/20;lathe(m,[(0,.15),(.11,.08)],'x',fe*1.7,((RE+.17)*math.sin(a),-.22,(RE+.17)*math.cos(a)),rot('y',math.degrees(a))@rot('x',90),seg=6)
    for g in(0,90): box(m,(0,-.62,0),(2*RE-.3,.5,.62),'x',fe*.8,rot('y',g))
    lathe(m,[(-1.5,.12),(-1.25,.62),(-.7,.95),(-.4,.95)],'x',fe*.9,seg=8)
    for g in CORR_G: a=math.radians(g);box(m,((RE-.05)*math.sin(a),.42,(RE-.05)*math.cos(a)),(.42,1.0,.62),'x',fe*1.25,rot('y',g),(.7,.8))
    lathe(m,[(0,.92),(.24,.86),(.44,.52),(.46,.10)],'x',fe*1.15,seg=10);box(m,(0,.47,0),(1.1,.10,.26),'x',fe*.45)   # base da alavanca
    P=[V(3.05,0,-2.75),V(3.05,3.6,-2.75),V(3.05,6.4,-2.75),V(3.05,7.25,-2.62),V(3.05,7.5,-2.2),V(3.05,7.28,-1.75)]   # cajado de ferro do sininho
    for a,b in zip(P,P[1:]): d=b-a;box(m,(a+b)/2,(.24,np.linalg.norm(d)+.08,.24),'x',fe*1.2,align(V(0,1,0),d))
    lathe(m,[(0,.42),(.22,.36),(.30,.18)],'x',fe,(3.05,0,-2.75),seg=8);return static(m)
@unico
def _alav():
    """a alavanca: gira na origem"""
    m=M();fe=srgb('#837c88');lathe(m,[(0,.17),(3.5,.13)],'x',fe,seg=7);lathe(m,[(3.15,.22),(3.3,.22)],'x',srgb('#c08a3a'),seg=8);lathe(m,[(3.45,.14),(3.6,.38),(3.95,.44),(4.25,.30),(4.36,.06)],'x',srgb('#b8322a'),seg=9);return static(m)
@unico
def _sino():
    """o sininho, pendurado na origem"""
    m=M();c=srgb('#e8b23c');lathe(m,[(-.16,.07),(0,.07)],'x',srgb('#6a6570'),seg=6);lathe(m,[(-1.12,.60),(-1.0,.54),(-.72,.38),(-.36,.30),(-.18,.12)],'x',c,seg=12,cap=(0,1),cols=[c*1.15,c,c,c*.9]);lathe(m,[(-1.13,.56),(-.5,.28)],'x',c*.35,seg=12,cap=(0,0));lathe(m,[(-1.32,.05),(-1.24,.15),(-1.08,.15),(-1.0,.05)],'x',srgb('#6a4a2a'),seg=7);return static(m)
@unico
def elos_f(l,w=.40,e=.13,p=.92,cor='#77717c'):
    """corrente de ferro da origem para cima, com l de comprimento"""
    m=M();c=srgb(cor);n=max(1,int(l/p))
    for i in range(n):
        R=rot('y',90*(i%2));o=V(0,(i+.5)*l/n,0)
        for s in(-1,1): box(m,o+R@V(s*w/2,0,0),(e,p+.02,e),'x',c*(.85+.3*(i%2)),R);box(m,o+R@V(0,s*(p/2-.02),0),(w+e,e,e),'x',c,R)
    return static(m)
def ferro_(a,b,**k):
    """a corrente de ferro esticada de a ate b"""
    a,b=V(*a),V(*b);d=b-a;return put(elos_f(round(float(np.linalg.norm(d)),1),**k),a,R=align(V(0,1,0),d))
@unico
def _pende(l):
    L=[ferro_(((RE-.05)*math.sin(a),.86,(RE-.05)*math.cos(a)),(.34*math.sin(a),17.4,.34*math.cos(a))) for a in map(math.radians,CORR_G)];m=M();lathe(m,[(17.0,.62),(17.3,.80),(17.8,.80),(18.1,.4)],'x',srgb('#57525c'),seg=9);L.append(static(m))
    if l>0: L.append(put(elos_f(l,w=.62,e=.20,p=1.25),(0,18,0)))
    return join(*L)
def badala(x): return 0 if x<0 else 34*math.exp(-1.9*x)*math.sin(x*15)   # balanco do sininho x segundos depois do toque
def elev(o=(0,0,0),alav=-22,toca=-9.,corr=40,yaw=0,s=1.):
    """o elevador, com o piso em o. alav: graus da alavanca (-22 parada, 22 subindo); toca: segundos desde o toque do sininho; corr: corrente acima do anel"""
    q=join(_plat(),put(_alav(),(0,.30,0),R=rot('z',-alav)),put(_sino(),SINO+V(0,.72,0),R=rot('z',badala(toca))@rot('x',.35*badala(toca-.02))),_pende(corr) if corr is not None else None);return put(q,o,yaw,s)
def luz_sino(o,x,k=1.): return [(*(V(*o)+SINO+V(-.3,-.2,1.0)),2.2*k*math.exp(-3*x),1.5*k*math.exp(-3*x),.5*k*math.exp(-3*x),6)] if x>=0 else []
# ---- O MOINHO por dentro: o poco, visto em corte pela frente
RP,AND,TOPO=10.6,26.,70.
@unico
def _pa(l=18.,rasgo=0,seed=0,cor='#c2a67e'):
    """uma pa do moinho: o cubo na origem, a ponta em +y, com o pano rasgado"""
    m=M();r=np.random.default_rng(31+seed);w=srgb('#5a3d2a');box(m,(0,l/2,0),(.62,l,.50),'x',w,tap=(.6,.7));x1=4.3;n=8;y0=3.2;h=(l-y0)/n
    for i in range(n+1): box(m,(x1/2,y0+h*i,.05),(x1+.3,.20,.20),'x',w*1.2)
    for x in(x1*.5,x1): box(m,(x,(y0+l)/2,.05),(.20,l-y0,.20),'x',w*1.2)
    c=srgb(cor)
    for i in range(n):
        for j in range(2):
            if r.random()<.14+.30*rasgo: continue
            a,b=x1*.5*j+.12,x1*.5*(j+1)-.10;ya,yb=y0+h*i+.10,y0+h*(i+1)-.08;k=c*r.uniform(.80,1.12);f=.16
            if r.random()<.30: m.tri(V(a,yb,f),V(b,yb,f),V(a if r.random()<.5 else b,ya,f),k,'x')
            else: m.quad(V(a,ya+r.uniform(0,.35),f),V(b,ya+r.uniform(0,.35),f),V(b,yb,f),V(a,yb,f),k,'x')
    return static(m)
def pas(o,ang,n=4,l=18.,s=1.,yaw=0,rasgo=0):
    """as pas girando em volta de o"""
    m=M();w=srgb('#4c3323');lathe(m,[(-1.6,.9),(.5,1.15),(1.0,.9),(1.5,.2)],'x',w,(0,0,0),rot('x',90),seg=9);q=join(static(m),*[put(_pa(l,rasgo,i),(0,0,0),R=rot('z',ang+360/n*i)) for i in range(n)]);return put(q,o,yaw,s)
@unico
def engr(r=3.,n=12,w=.7,cor='#8a6238',ferro=0):
    """engrenagem no plano xy, com o eixo em z"""
    m=M();c=srgb(cor);Z=rot('x',90);lathe(m,[(-w/2,r*.72),(-w/2,r),(w/2,r),(w/2,r*.72)],'x',c,(0,0,0),Z,seg=n*2,cap=(0,0));lathe(m,[(-w/2,r*.72),(w/2,r*.72)],'x',c*.6,(0,0,0),Z,seg=n*2,cap=(0,0))
    for i in range(n): a=360*i/n;R=rot('z',a);box(m,R@V(0,r+.26,0),(2*math.pi*r/n*.46,.66,w*.9),'x',c*1.18,R,(.72,1))
    for i in range(4 if not ferro else 5): R=rot('z',(45 if not ferro else 36)*i*(1 if not ferro else 2));box(m,(0,0,0),(r*.24,r*1.5,w*.5),'x',c*.85,R)
    lathe(m,[(-w*.8,r*.26),(w*.8,r*.26)],'x',srgb('#4a454e'),(0,0,0),Z,seg=8);return static(m)
def cil(g,y,r=RP): a=math.radians(g);return V(r*math.sin(a),y,r*math.cos(a))
JAN=(168,194)   # angulo do meio da janela nos andares pares e impares
@unico
def _andar(k):
    """um andar do poco, de y=0 a AND, aberto na frente (+z). A janela alta mostra o ceu e as pas passando"""
    m=M();r=don.rng;c=srgb('#7b6a5c');wo=srgb('#5b3c28');nl=13;h=AND/nl;gj=JAN[k];mj=11.;vaz=lambda g,l:abs(g-gj)<mj and 4<=l<=8
    for l in range(nl):
        for i in range(24):
            g=62+10*i+(5 if l%2 else 0)
            if vaz(g,l): continue
            a,b=g-5+.28,g+5-.28;d=r.uniform(-.13,.10);K=c*r.uniform(.72,1.16)*(1.0-.02*l);y0,y1=l*h+.06,(l+1)*h-.06;m.quad(cil(a,y0,RP+d),cil(b,y0,RP+d),cil(b,y1,RP+d),cil(a,y1,RP+d),K,'x',v=.04)
    for i in range(24):   # o escuro das juntas
        a,b=57+10*i,67+10*i
        for y0,y1 in((0,4*h),(4*h,9*h),(9*h,AND)):
            if y0==4*h and b>gj-mj and a<gj+mj: continue
            m.quad(cil(a,y0,RP+.28),cil(b,y0,RP+.28),cil(b,y1,RP+.28),cil(a,y1,RP+.28),c*.30,'x')
    for s in(-1,1):
        p=cil(gj+s*mj,6.5*h,RP-.1);box(m,p,(.75,5*h+1.0,1.3),'x',wo*1.25,rot('y',gj))
        for l in range(4,9): a,b=gj+s*mj,gj+s*(mj+12);m.quad(cil(a,l*h+.05,RP+.17),cil(b,l*h+.05,RP+.17),cil(b,(l+1)*h-.05,RP+.17),cil(a,(l+1)*h-.05,RP+.17),c*r.uniform(.7,.95),'x',v=.04)
    for y in(4*h-.25,9*h+.25): p=cil(gj,y,RP-.15);box(m,p,(5.4,.7,1.5),'x',wo*1.35,rot('y',gj))
    p=cil(gj,6.4*h,RP);box(m,p,(4.0,.24,.24),'x',wo,rot('y',gj))
    for i in range(24): g=62+10*i;box(m,cil(g,-.1,RP-.95),(1.78,.42,1.9),'x',wo*r.uniform(.8,1.25),rot('y',g))   # passarela
    for g in(80,112,143,217,248,280): p=cil(g,AND/2,RP-.40);box(m,p,(.80,AND,.80),'x',wo*r.uniform(.85,1.1),rot('y',g));a,b=cil(g,-3.4,RP-.5),cil(g,-.4,RP-2.0);d=b-a;box(m,(a+b)/2+V(0,AND,0),(.45,np.linalg.norm(d),.45),'x',wo,align(V(0,1,0),d))
    for g in(100,130,230,260): lathe(m,[(0,.26),(1.1,.34),(1.2,.16)],'x',srgb('#4a454e'),cil(g,15.5,RP-.75),eul(0,0,0),seg=7)
    return static(m)
@unico
def _vidro_ceu(k,cor='#a9cfe6',e=1.05):
    m=M();gj=JAN[k];a=V(0,0,0);R=rot('y',gj);o=cil(gj,13.,RP+9.);m.quad(*[o+R@V(x,y,0) for x,y in((-9,-12),(9,-12),(9,12),(-9,12))],srgb(cor),'x',v=0);return lum(static(m),e)
def chamas_poco(Y,t): return [cil(g,TOPO-AND*(j+1)+16.9,RP-.75) for j in range(int((TOPO-Y-26)//AND)-1,int((TOPO-Y+16)//AND)+1) if j>=0 for g in(130,230)]
def poco(Y,t,ceu='#a9cfe6',e=1.05,eng=1.,pas_=1.):
    """o poco em volta da altura Y, com janelas, pas passando la fora, engrenagens e tochas"""
    L=[]
    for j in range(int((TOPO-Y-34)//AND)-1,int((TOPO-Y+24)//AND)+1):
        if j<0: continue
        y=TOPO-AND*(j+1);k=j%2;L+=[put(_andar(k),(0,y,0)),put(_vidro_ceu(k,ceu,e),(0,y,0))];gj=JAN[k];R=rot('y',gj+180)
        if pas_: a=(t*95*pas_+j*33)%90-45;L.append(put(_pa(26.),cil(gj,y-6.5,RP+3.5),R=R@rot('z',a)))
        s=1 if k else -1;g=t*70*eng*s
        L+=[put(engr(2.9,12),(s*5.9,y+17.6,-6.6),R=rot('z',g)),put(engr(1.75,8,.7,'#6b6672',1),(s*5.9-s*3.55,y+20.5,-6.9),R=rot('z',-g*1.5+12)),put(engr(2.2,10,.6,'#6b6672',1),(-s*6.6,y+4.4,-6.2),R=rot('z',-g*1.2))]
    L+=[fogo(p+V(0,.25,0)+np.random.default_rng(3).normal(0,.12,(7,3)),t,.42,1.2,1.5,2) for p in chamas_poco(Y,t)];return J_(*L)
def luz_poco(Y,t,k=1.):
    """luz das tochas mais perto e a do dia que entra pela janela"""
    P=sorted(chamas_poco(Y,t),key=lambda p:abs(p[1]-Y-7))[:4];return [(p[0]*.86,p[1]+.6,p[2]*.80,1.5*k,.72*k,.26*k,11) for p in P]+[(3,Y+10,11,.95*k,.78*k,.62*k,14)]
@unico
def piso_poco():
    """o chao do poco, com a frente aberta para o vale"""
    m=M();chao(m,-13,13,-11,16,'#6b5b50',2.4,8,.12);return static(m)
# ---- o telhado que estoura
@unico
def _telhas():
    """cone de telhas de madeira em cima do poco: malha, indice e centro de cada telha"""
    m=M();r=don.rng;c=srgb('#7a4a34');ix=[];ce=[];n=8
    for l in range(n):
        f0,f1=l/n,(l+1.25)/n;q=max(5,int(20*(1-f0)))
        for i in range(q):
            a=360*(i+.5*(l%2))/q;w=2*math.pi*(RP+1.6)*(1-(f0+f1)/2)/q*.96;p0,p1=cil(a,18*f0,(RP+1.6)*(1-f0)),cil(a,18*min(1,f1),(RP+1.6)*max(0,1-f1));d=p1-p0;R=rot('y',a);b=align(V(0,1,0),R.T@d);k=len(m.t);box(m,(p0+p1)/2,(max(.5,w),np.linalg.norm(d),.26),'x',c*r.uniform(.68,1.22),R@b,(.86,1));ix+=[len(ce)]*(len(m.t)-k);ce.append((p0+p1)/2)
    return static(m),np.array(ix),np.array(ce)
def telhado(x,vy=30.):
    """x: segundos desde o estouro (antes de 0, inteiro)"""
    (T,C,E),ix,ce=_telhas()
    if x<=0: return T+V(0,TOPO,0),C,E
    n=len(ce);r=np.random.default_rng(5);d=ce*V(1,0,1);d/=np.linalg.norm(d,axis=1)[:,None]+1e-6;v=d*r.uniform(7,24,(n,1));v[:,1]=vy*r.uniform(.35,1.45,n);f=ce[:,2]>-1;v[f,2]=-r.uniform(5,16,f.sum());v[f,0]=np.where(ce[f,0]>=0,1,-1)*(9+np.abs(v[f,0]));p=ce+v*x;p[:,1]-=16*x*x;ax=r.normal(size=(n,3));ax/=np.linalg.norm(ax,axis=1)[:,None];an=r.uniform(4,13,n)*x;K=np.zeros((n,3,3));K[:,0,1],K[:,0,2],K[:,1,0],K[:,1,2],K[:,2,0],K[:,2,1]=-ax[:,2],ax[:,1],ax[:,2],-ax[:,0],-ax[:,1],ax[:,0]
    R=np.eye(3)+np.sin(an)[:,None,None]*K+(1-np.cos(an))[:,None,None]*(K@K);return np.einsum('nij,nkj->nki',R[ix],T-ce[ix][:,None])+p[ix][:,None]+V(0,TOPO,0),C,E
# ---- nuvens e fumaca em bolas low poly
@unico
def _bola():
    m=M();elipsoide(m,(0,0,0),(1,.82,1),'x',V(1,1,1),5,8,v=.06);T,C,E=static(m);return T*(1+.10*np.sin(T[...,:1]*7+T[...,2:]*5)*np.cos(T[...,1:2]*6)),C,E
def bolas(P,s,cor,e=0.,ach=1.):
    """uma bola de fumaca em cada ponto P, com raio s. ach: altura (menor que 1 achata, vira nevoa)"""
    P=np.atleast_2d(np.array(P,float));s=np.broadcast_to(np.array(s,float),(len(P),));k=s>.04
    if not k.any(): return None
    P,s=P[k],s[k];T,C,_=_bola();n,j=len(P),len(T);c=np.array([srgb(cor)]*n) if isinstance(cor,str) else np.asarray(cor)[k];return (T[None]*s[:,None,None,None]*V(1,ach,1)+P[:,None,None]).reshape(-1,3,3),(C[None]*c[:,None]).reshape(-1,3),np.full(n*j,float(e))
def nuvem(o,s=1.,seed=0,cor='#e9edf2',e=.25):
    r=np.random.default_rng(seed);n=9;x=np.linspace(-1,1,n);return bolas(np.stack([x*4.6,r.uniform(-.3,.6,n)+.9*(1-x*x),r.uniform(-.8,.8,n)],1)*s+V(*o),s*(1.0+1.3*(1-x*x))*r.uniform(.8,1.15,n),cor,e)
def bafos(o,t,n=14,s=1.,alto=6.,larg=1.,seed=1,vel=.35,cor='#8a8088',e=0.,vento=0.):
    """coluna de fumaca que nasce em o e sobe"""
    r=np.random.default_rng(seed);a=r.random((n,4));k=(a[:,0]+t*vel*(.8+.4*a[:,1]))%1;P=np.stack([(a[:,2]-.5)*larg*(1+2*k)+.3*np.sin(t*1.7+a[:,3]*9)*k+vento*k*k,k*alto,(a[:,3]-.5)*larg*(1+2*k)],1)+V(*o);return bolas(P,s*(.35+.9*k)*np.clip(k*8,0,1)*np.clip((1-k)*2.6,0,1),cor,e)
# ---- A LAVA: placas escuras com rachaduras acesas
def lava(t,o=(0,0,0),ext=170.,n=130,foco=(0,0),passo=7.,k=1.,corta=None,pot=1.9,seed=2):
    """lago de lava no plano y=o[1]. foco: onde a malha e mais fina; corta(c): quais centros ficam"""
    r=np.random.default_rng(seed);u=np.linspace(-1,1,n);g=np.sign(u)*np.abs(u)**pot*ext;X,Z=np.meshgrid(g+foco[0],g+foco[1]);h=np.abs(np.gradient(g));jx,jz=r.uniform(-.3,.3,(2,n,n));X=X+jx*h[None];Z=Z+jz*h[:,None];Y=.10*np.sin(X*.7+t*1.1)*np.cos(Z*.6-t*.9);P=np.stack([X,Y,Z],-1);a,b,c,d=P[:-1,:-1],P[:-1,1:],P[1:,1:],P[1:,:-1];T=np.concatenate([np.stack([a,b,c],2).reshape(-1,3,3),np.stack([a,c,d],2).reshape(-1,3,3)]);ce=T.mean(1)
    if corta is not None: m=corta(ce+V(*o));T,ce=T[m],ce[m]
    lim=int(ext/passo)+2;gx,gz=np.meshgrid(np.arange(-lim,lim+1),np.arange(-lim,lim+1));q=np.random.default_rng(seed+1);S=np.stack([gx.ravel(),gz.ravel()],1).astype(float);f=q.random((len(S),4));S=(S+.80*(f[:,:2]-.5)+.16*np.sin(t*.45+f[:,2:]*6.28))*passo+V(*foco)//passo*passo
    D,I_=cKDTree(S).query(ce[:,[0,2]],k=2);w=(D[:,1]-D[:,0])/passo;pl=f[I_[:,0],0];h=np.clip(1.2*np.exp(-(w/.125)**1.15)+.55*np.clip(np.sin(t*.7+pl*40)*1.4-.75,0,1)+.10*np.sin(ce[:,0]*1.3+ce[:,2]*.9+t),0,1)[:,None]
    K=[srgb(c) for c in('#24090a','#7a1606','#ff4c0c','#ffc648')];x=h*3;i=np.minimum(x.astype(int),2);C=np.array(K)[i[:,0]]*(1-(x-i))+np.array(K)[i[:,0]+1]*(x-i);return T+V(*o),C*(.85+.3*pl[:,None]),(.10+1.75*h[:,0]**1.2)*k
def bolhas(t,P,s=1.,seed=0):
    """bolhas que incham e estouram nos pontos P"""
    r=np.random.default_rng(seed);P=np.atleast_2d(np.array(P,float));a=r.random((len(P),2));x=(t*(.45+.3*a[:,0])+a[:,1])%1;return bolas(P+np.stack([0*x,-.5*s+.7*s*x,0*x],1),s*(.4+.8*a[:,0])*np.where(x<.86,np.sqrt(x),0),'#ff8a24',1.5)
def luz_lava(P,k=1.,t=0,r=16.): return [(p[0],p[1],p[2],1.9*k*(1+.08*math.sin(t*3+i)),.62*k,.15*k,r) for i,p in enumerate(P)]
# ---- O CASTELO DE FERRO: torres escuras com coroa de espinhos, a do meio mais alta e larga
@unico
def _torre_f(h,r,tipo=0,seed=0):
    """uma torre: tipo 0 coroa de espinhos, 1 telhado em ponta, 2 a principal, com a coroa grande"""
    m=M();q=np.random.default_rng(60+seed);c=srgb('#4b4650')*q.uniform(.86,1.14);fg=srgb('#6e3a28');n=8 if tipo!=2 else 10;pr=[(-14,r*1.12),(0,r*1.12),(h*.05,r)];k=max(2,int(h/7));
    for i in range(1,k+1): y=h*(.05+.87*i/k);e=r*(1-.16*i/k);pr+=[(y-.45,e),(y-.45,e*1.07),(y,e*1.07),(y,e)]
    e=pr[-1][1];pr+=[(h*.94,e*1.26),(h,e*1.30),(h,e*1.05),(h*.985,e*1.0),(h*.985,.02)];lathe(m,pr,'x',c,seg=n,cap=(0,0),cols=[c*.8 if j%4!=3 else c*1.5 for j in range(len(pr)-1)])
    for i in range(n):
        a=2*math.pi*(i+.5)/n
        if q.random()<.5: y=h*q.uniform(.2,.8);box(m,(e*1.04*math.sin(a),y,e*1.04*math.cos(a)),(r*.22,h*.10,.25),'x',fg,rot('y',math.degrees(a)))
        if tipo==1: continue
        u=V(math.sin(a),0,math.cos(a));b=u*e*1.17+V(0,h-.1,0);H_=(r*1.05 if tipo==0 else r*1.75)*(1 if i%2 else .72);p1=b+u*r*.34+V(0,H_*.55,0);p2=b+u*r*.12+V(0,H_,0);d=p1-b;box(m,(b+p1)/2,(r*.26,np.linalg.norm(d),r*.20),'x',c*1.2,align(V(0,1,0),d),(.75,.8));spike(m,p1-(p2-p1)*.08,p2,r*.12,'x',c*1.35,5,1)
    if tipo==1: lathe(m,[(h*.99,e*1.22),(h*1.10,e*.74),(h+r*2.6,.05)],'x',c*.78,seg=n);lathe(m,[(h+r*2.4,.10),(h+r*3.3,.03)],'x',c*1.6,seg=5)
    l=M()
    for i in range(n):
        a=2*math.pi*(i+.5+.5)/n
        for y in np.arange(h*.18,h*.86,max(4.2,h*.13)):
            if q.random()<.55: f=r*(1-.16*(y/h));box(l,(f*math.sin(a)*.985,y,f*math.cos(a)*.985),(r*.13,r*.46,.5),'x',srgb('#ff9a34'),rot('y',math.degrees(a)))
    a,b=static(m),static(l);b[2][:]=1.7;return join(a,b)
TORRES=[(0,0,46,6.6,2),(-11,4,27,3.9,0),(11.5,3,31,4.1,1),(-5.5,9.5,17,3.2,0),(6.5,10,20,3.0,1),(-17.5,-2,36,3.6,1),(18.5,-3,23,3.8,0),(-23,5,15,3.4,0),(24,5,17,3.1,1),(0,14.5,12,3.6,0),(-13,-10,40,3.4,0),(12,-11,42,3.6,1)]
@unico
def muralha_f():
    """os muros que ligam as torres, com ameias e o portao"""
    m=M();c=srgb('#453f49');P=[V(-23,0,5),V(-11,0,7.5),V(-5.5,0,10.5),V(0,0,14.8),V(6.5,0,11),V(11.5,0,7),V(24,0,5)]
    for i,(a,b) in enumerate(zip(P,P[1:])):
        d=b-a;L=np.linalg.norm(d);R=rot('y',-math.degrees(math.atan2(d[2],d[0])));h=9.+1.5*(i%2);o=(a+b)/2;box(m,o+V(0,h/2-6,-.6),(L,h+12,2.2),'x',c*(.9+.1*(i%3)),R)
        for y in(2.4,h-1.2): box(m,o+V(0,y,.55),(L,.5,.3),'x',c*1.45,R)
        for j in range(int(L/2.2)): box(m,o+R@V(-L/2+1.1+2.2*j,h+.6,0),(1.2,1.4,1.5),'x',c*1.15,R)
    for i in range(3): box(m,(-3+3*i,-3,0),(10,12,22),'x',c*.7,rot('y',30*i))
    return static(m)
def castelo_f(n=99): return join(muralha_f(),*[put(_torre_f(h,r,tp,i),(x,0,z),17*i) for i,(x,z,h,r,tp) in enumerate(TORRES[:n])])
@unico
def castelo_(): return castelo_f()
CASF=(V(-3,-15,-122),0,rot('y',-8)@rot('z',5)@rot('x',-3))   # onde ele esta no lago
# ---- a beira do lago, onde o elevador chega: o buraco, os restos do telhado do moinho em volta e a pedra
NL=-5.   # altura da lava
@unico
def _beira():
    T,C,E=chao_furado(5.5,'#5a4644','#6d5550',22.,80.,4,False,0.);c=T.mean(1);m=(c[:,2]>-9.5+1.6*np.sin(c[:,0]*.35)+1.2*np.sin(c[:,0]*.13+1));T,C,E=T[m],C[m],E[m];m=M();r=don.rng
    for i in range(46):   # a borda que desce para a lava
        x=-80+160*(i+.5)/46;z=-9.3+1.6*math.sin(x*.35)+1.2*math.sin(x*.13+1);s=r.uniform(2.2,3.6);lathe(m,[(-9,s*1.25),(-2.2,s*1.1),(-.35,s*.92),(.15,s*.55)],'x',srgb('#4f3a3a')*r.uniform(.75,1.2),(x,0,z+.9),rot('y',r.uniform(0,60)),seg=6,sz=.8)
    for i in range(26):
        a=r.uniform(-2.6,2.6);R=r.uniform(13,46);x,z=R*math.sin(a),R*math.cos(a)
        if z>2 and abs(x)>7: rock(m,(x,-.2,z),r.uniform(.6,2.6),'#584444')
    for i in range(13): a=360*i/13+r.uniform(-9,9);p0,p1=cil(a,-.6,5.6),cil(a+r.uniform(-8,8),r.uniform(.5,2.1),r.uniform(7.0,8.6));d=p1-p0;box(m,(p0+p1)/2,(r.uniform(1.4,2.3),np.linalg.norm(d),.28),'x',srgb('#7a4a34')*r.uniform(.7,1.25),rot('y',a)@align(V(0,1,0),rot('y',a).T@d),(.8,1))   # telhas do moinho, arrebentadas para fora
    for i in range(6): a=360*i/6+22;p0,p1=cil(a,-1.2,5.55),cil(a,r.uniform(1.8,3.2),7.6);d=p1-p0;box(m,(p0+p1)/2,(.42,np.linalg.norm(d),.42),'x',srgb('#4f3323'),align(V(0,1,0),d))
    for i in range(15): a=math.pi*(.5+i/14.)+math.pi*.0;h=r.uniform(26,70);x,z=230*math.cos(a)*1.0,-abs(230*math.sin(a))-20;spike(m,(-250+500*i/14,-14,-215-30*math.sin(i*1.9)),(-250+500*i/14+r.uniform(-9,9),h,-220),r.uniform(22,40),'x',srgb('#33181c'),6,1)
    for i in range(9): x=-64+16*i;h=r.uniform(20,46);spike(m,(x,-3,52+9*math.sin(i*2.3)),(x+r.uniform(-5,5),h,56),r.uniform(11,17),'x',srgb('#46302f'),6,1)
    return join((T,C,E),static(m))
def lago_f(t,foco=(0,-26),cas=True,k=1.,n=130):
    """a lava, o castelo la no meio, as bolhas e as fagulhas"""
    r=np.random.default_rng(4);P=np.stack([r.uniform(-26,26,16),np.full(16,NL+.1),-15-55*r.random(16)**1.4],1);return J_(lava(t,(0,NL,0),240.,n,foco,8.,k,lambda c:c[:,2]<-6.),put(castelo_(),CASF[0] if cas is True else cas,R=CASF[2]) if cas is not False else None,bolhas(t,P,1.5),motes(t,90,(0,8,-24),(60,30,56),4,'#ff8a30',.11,3.2,2.6,.6),bolas(np.stack([-70+140*r.random(12),34+14*r.random(12),-150-30*r.random(12)],1)+V(3*math.sin(t*.1),0,0),7+7*r.random(12),'#4a1c1c',.0))
def luzes_beira(t,k=1.): return luz_lava([V(-6,2,-13),V(7,2,-14),V(0,-1,-30)],k,t,19)
# ---- 1. O GANCHO. O ultimo quadro do video e o primeiro daqui
VEL=42.;ESTOURA=1.40;CHEGA=2.20
def Yg(tt):
    """altura do elevador no gancho; tt<0 e a partida, no fim do video"""
    a,b=-1.0,-.15
    if tt>=b: return VEL*tt
    x=max(0.,(tt-a)/(b-a));return VEL*b-VEL*(b-a)*(.5-(x**3-x**4/2))
CHAO0=Yg(-9)   # onde ele fica parado
DF=V(1.2,0,-1.9)   # o mesmo lugar, com o elevador virado para a lava (yaw=180)
def vento_y(t,Y,k,n=70,cor='#e8dcc8'):
    """riscos de velocidade na vertical"""
    if k<.03: return None
    r=np.random.default_rng(8);a=r.random((n,4));g=np.radians(70+220*a[:,0]);R=5.6+4.4*a[:,1];y=Y-9+((a[:,2]*30-t*95*(.7+.6*a[:,3]))%30);P=np.stack([R*np.sin(g),y,R*np.cos(g)],1);h=(1.2+2.6*a[:,3])*k;w=.035;T=np.stack([P+V(-w,0,0),P+V(w,0,0),P+np.stack([0*h,h,0*h],1)],1);return T,np.tile(srgb(cor),(n,1)),np.full(n,.55)
def don_sobe(tt,t,Y,face=None,k=1.,cab=(0,0,0),fala=False):
    """ele em cima do elevador que dispara: segura o chapeu com uma mao e se equilibra com a outra"""
    tr=k*(1.3*math.sin(t*47)+.8*math.sin(t*31));p=pm(idle(t),{'bob':-.42+.05*math.sin(t*29),'spine':(-3,6,0),'head':(-15+tr,-8+2*math.sin(t*3),tr*.8),'thighL':(-20,0,10),'shinL':(28,0,0),'thighR':(-12,0,-11),'shinR':(24,0,0),'footL':(-6,0,0),'footR':(-8,0,0)},k);p['head']=tuple(V(*p['head'])+V(*cab))
    hR=mix((-1.75,3.9,.5),(-1.80,8.42,.75),k);hL=mix((1.75,3.9,.5),(2.72,5.35+.22*math.sin(t*9),.95),k);return dk(p,face if face is not None else expr('surpreso',ab=.30),DE+V(0,Y,0),0,t,fala=fala,wind=.35+1.0*k,back=.2*k,hand=(('R',tuple(hR)),('L',tuple(hL))),maos={'R':('solta','segurar',k),'L':('solta','aberta',k)},pulso={'R':((.25,1,-.1),(.6,.1,-.6),max(.01,k)),'L':((1,-.1,.25),(0,-1,.1),max(.01,k))})
def cam_gancho(tt,Y): z=rampa(tt,-.6,1.3);return (2.9-1.5*z,Y+2.9+.5*z,21.8-.9*z),(-.55,Y+6.35,0),46
def quadro_gancho(tt,t,face=None):
    """dentro do poco, subindo"""
    Y=Yg(tt);k=sm((tt+.95)/.7);q,W=don_sobe(tt,t,Y,face,k);eye,at,f=cam_gancho(tt,Y)
    return tela(J_(poco(Y,t),telhado(-1) if Y>14 else None,piso_poco_em(Y),elev((0,Y,0),22 if tt>-1.05 else -22),q,vento_y(t,Y,k)),eye,at,f,'poco',luz_poco(Y,t),t=t,ext=18,cen=(0,Y+6,0),shake=.09*k)
def piso_poco_em(Y): return put(piso_poco(),(0,CHAO0-.75,0)) if Y<CHAO0+30 else None
def s_subida(u,D,t):
    e=em_('subida');c2=3.0;c3=e('por')+1.22
    if u<ESTOURA-.02: return quadro_gancho(u,t)
    if u<CHEGA:   # fura o telhado: o ceu azul vai ficando vermelho
        x=u-ESTOURA;Y=Yg(u);q,W=don_sobe(u,t,Y,expr('medo',ab=.35,pal=0),1,(-6*rampa(x,.1,.5),0,0));eye,at,f=cam_gancho(u,Y);z=sm(x/.8);eye=V(*eye)+V(3.2*z,1.0*z,5.0*z);r=np.random.default_rng(3);n=34;P=np.stack([r.uniform(-20,20,n),r.uniform(86,150,n),r.uniform(-34,-7,n)],1);v=rampa(x,.18,.62);cz=(srgb('#e6ebf0')*(1-v)+srgb('#7a2418')*v)
        L=[poco(Y,t,eng=1.) if Y<TOPO+26 else None,telhado(x),elev((0,Y,0),22),q,vento_y(t,Y,1,60),bolas(P,r.uniform(2.6,5.4,n),np.tile(cz,(n,1)),.10),bafos((0,TOPO-2,-19),x+1,20,2.2,14,8,4,.8,'#b39a86')]
        return tela(J_(*L),eye,at,f+3*z,clima(clima('poco','azul',rampa(x,-.02,.07)) if x<.10 else 'azul_','lava',v) if x>=.10 else clima('poco','azul',rampa(x,-.02,.07)),[(3,Y+9,12,.8,.6,.5,14),(0,Y-3,8,1.6*v,.5*v,.12*v,14)],t=t,ext=20,cen=(0,Y+6,0),shake=.10+.35*max(0,1-x/.22),expo=1.2+1.5*max(0,1-abs(x-.03)/.08))
    x=u-CHEGA;yb=.95*math.exp(-7*x)*math.cos(20*x)
    if u<c2:   # para na beira do lago de lava. O castelo la no meio
        z=livre(x/.8);p=dict(idle(t,spine=(-9*z,-10,0),head=(-7,-16,0)),thighL=(-14,0,9),shinL=(18,0,0),thighR=(10,0,-9),shinR=(16,0,0),bob=-.25);q,W=dk(p,expr('surpreso'),V(-1.7,yb,-1.7),160,t,fala=False,wind=.55,hand=(('R',(-2.55,6.9+.12*math.sin(t*21),1.0)),('L',(2.55,6.75+.12*math.sin(t*19),1.0))),maos='aberta',pulso={'R':((-.45,1,.15),(.1,.1,1)),'L':((.45,1,.15),(-.1,.1,1))})
        return tela(J_(_beira(),lago_f(t),elev((0,yb,0),-22+44*(1-rampa(x,0,.12)),x),q),(6.8-1.0*z,11.8-.6*z,28.5-1.8*z),(.4,11.8,-24),50,'lava',[*luzes_beira(t),*luz_sino((0,0,0),x),(6,11,12,.70,.42,.34,14)],t=t,ext=26,cen=(0,5,-4),shake=.28*max(0,1-x/.25))
    bt=(e('pra')-.02,e('dentro')+.30)   # os dois tapinhas na aba
    if u<c3:   # o rosto: a aba solta fumaca, e ele olha para a camera
        x=u-c2;ol=rampa(x,.02,.18)*(1-rampa(x,.62,.80));p=idle(t*.5,spine=(1,0,0),head=(-3,-14*(1-ol)+2*ol,0));q,W=dk(p,mixe(expr('surpreso',ab=.05,ox=-.12),expr('serio',altL=.22,altR=.02,pal=.10,ab=.0,sorr=-.4),ol),DF,180,t,fala=True,wind=.5);h=W['head'];b0=h[0]@V(-1.55,8.95,1.15)+h[1];b1=h[0]@V(1.2,9.0,1.5)+h[1];z=sm(x/(c3-c2));g=rampa(x,-.1,.7)
        return tela(J_(_beira(),lava(t,(0,NL,0),240.,60,(0,-26),8.,1.,lambda c:c[:,2]<-6.),elev((0,0,0),-22,u-CHEGA,yaw=180),q,bafos(b0,t,12,.26+.10*g,2.6,.35,2,.75,'#9a9096'),bafos(b1,t+3,8,.20*g,2.2,.3,5,.8,'#9a9096'),fogo(b0+np.random.default_rng(2).normal(0,.14,(9,3)),t,.16*g,.6,1.8,3) if g>.05 else None,motes(t,50,(-2,8,-3),(12,12,9),4,'#ff8a30',.05,2.4,2.6)),(-.6+.9*z,7.7,-18.6+1.4*z),(1.15,7.9,-1.9),37,'lava',[(-3,3,-9,1.05,.42,.14,13),(5,7,-9,.62,.30,.15,11)],t=t,ext=14,cen=(1.2,6,-1.9))
    # de lado: apaga a aba com dois tapinhas, sem tirar os olhos da lava
    x=u-c3;ta=lambda h:max(0,1-abs(u-h)/.13);k=max(ta(bt[0]),ta(bt[1]),ta(bt[1]+.36));up=rampa(x,-.25,.02);p=idle(t,spine=(2,0,0),head=(-4+5*k,0,3*k));q,W=dk(p,expr('serio',altL=.16,altR=.10,pal=.06,iris=.84,sorr=-.4),V(-.7,0,-1.1),180,t,fala=True,wind=.5,hand=(('R',tuple(mix((-2.35,8.95,1.0),(-1.92,9.02-.05,.62),k))),),maos={'R':'aberta'},pulso={'R':((.35,1,-.10),(1,-.35,-.1))});h=W['head'];b0=h[0]@V(-1.75,9.1,.7)+h[1];z=sm(x/(D-c3))
    return tela(J_(_beira(),lago_f(t,(-6,-22),V(-42,-15,-100)),elev((0,0,0),-22,u-CHEGA,yaw=80),q,bafos(b0,t,12,.30,3.2,.35,2,.75,'#9a9096'),bafos(b0+V(0,.2,0),max(0,u-bt[0])*1.6+.2,7,.34*k+.1,1.8,.6,6,.9,'#b8aeb2')),(8.9-.8*z,9.2+.3*z,15.1-.8*z),(-3.0,8.6,-8.6),44,'lava',[*luzes_beira(t),(6,8,8,.75,.44,.34,13)],t=t,ext=24,cen=(0,5,-4))
G['azul_']=G['azul']
# ---- O MOINHO por fora: alto, torto e sozinho
def torce(P,k=0.,cr=1.):
    """entorta a torre: cr = a curva de sempre; k = quanto o peso la do alto a dobra"""
    y=P[...,1];f=np.clip(y,0,70)/40;Q=P.copy();Q[...,0]+=cr*2.0*np.sin(f*3.6)*f+k*11*f**2;Q[...,1]-=abs(k)*3.2*f**2.2;return Q
RM=lambda y:6.9-2.3*min(1,max(0,y)/24)**.8   # raio da torre na altura y
@unico
def _moinho_c():
    m=M();r=don.rng;c=srgb('#8b7a6a');wo=srgb('#5d3d29');n=14;nl=15;h=24/nl
    for l in range(nl):
        y0,y1=l*h+.05,(l+1)*h-.05
        for i in range(n):
            a,b=360*(i+.5*(l%2))/n+.7,360*(i+1+.5*(l%2))/n-.7;d=r.uniform(-.10,.16);K=c*r.uniform(.72,1.18)*(.78+.22*min(1,y0/7));m.quad(cil(a,y0,RM(y0)+d),cil(b,y0,RM(y0)+d),cil(b,y1,RM(y1)+d),cil(a,y1,RM(y1)+d),K,'x',v=.04)
    lathe(m,[(y,RM(y)-.18) for y in np.linspace(-1,24.2,8)],'x',c*.33,seg=n,cap=(0,0))
    lathe(m,[(23.4,4.3),(23.7,7.3),(24.3,7.3),(24.34,4.3)],'x',wo*1.25,seg=n,cap=(0,0))
    for i in range(n):   # a varanda em volta
        a=360*i/n;box(m,cil(a,25.3,7.0),(.26,2.1,.26),'x',wo*1.5,rot('y',a));p,q=cil(a,26.3,7.0),cil(a+360/n,26.3,7.0);box(m,(p+q)/2,(np.linalg.norm(q-p)+.1,.24,.26),'x',wo*1.6,rot('y',a+180/n));p,q=cil(a,20.2,RM(20.2)),cil(a,23.5,6.8);d=q-p;box(m,(p+q)/2,(.36,np.linalg.norm(d),.36),'x',wo,align(V(0,1,0),d))
    lathe(m,[(24.2,4.7),(27,5.7),(31,5.9),(33.8,5.2)],'x',wo*1.15,seg=12,cap=(0,0))
    for i in range(24):   # tabuas da cabeca
        a=15*i;k=wo*r.uniform(1.0,1.7)
        for y0,y1,r0,r1 in((24.3,27,4.85,5.8),(27,31,5.8,6.0),(31,33.8,6.0,5.35)): m.quad(cil(a+.6,y0,r0),cil(a+14.4,y0,r0),cil(a+14.4,y1,r1),cil(a+.6,y1,r1),k,'x',v=.03)
    te=srgb('#7a4632');nt=9
    for l in range(nt):   # telhado de telhas, com o bico torto
        f0,f1=l/nt,(l+1.22)/nt;R0=lambda f:7.1*(1-min(1,f))**1.12+.05;q=max(5,int(18*(1-f0)))
        for i in range(q): a=360*(i+.5*(l%2))/q;w=180/q*.97;y0,y1=33.2+13.4*f0,33.2+13.4*min(1,f1);m.quad(cil(a-w,y0,R0(f0)+.22),cil(a+w,y0,R0(f0)+.22),cil(a+w,y1,R0(f1)),cil(a-w,y1,R0(f1)),te*r.uniform(.68,1.24),'x',v=.03)
    lathe(m,[(33.1,5),(33.2,7.2),(46.4,.1)],'x',te*.5,seg=12)
    box(m,(0,3.6,RM(3)+.05),(5.0,7.6,.9),'x',wo*1.2);box(m,(0,3.5,RM(3)+.12),(3.9,7.0,.95),'x',srgb('#191114'));box(m,(-2.9,3.5,RM(3)+1.3),(.24,6.8,3.0),'x',wo*1.45,rot('y',28))
    for i in range(3): box(m,(0,.35-.3*i,RM(0)+.9+.9*i),(5.6+.8*i,.5,1.4),'x',c*.9)
    b=V(6.6,0,-2.5);box(m,b+V(0,3,0),(5.4,6,6),'x',wo*1.25);box(m,b+V(.2,6.7,0),(6.6,.5,7.0),'x',te*.9,rot('z',-16))   # puxadinho
    for p,q in((V(-10.5,-.5,1.5),V(-5.0,13,1)),(V(-8.6,-.5,6),V(-3.8,11,3.8))): d=q-p;box(m,(p+q)/2,(.6,np.linalg.norm(d),.6),'x',wo*1.1,align(V(0,1,0),d))   # escoras
    l=M()
    for a,y in((28,12.5),(-34,17.5),(62,19),(-70,9.5),(118,15),(200,12),(-140,18),(34,29),(-34,29),(100,29),(-100,29)): e=RM(y) if y<24 else 5.95;box(m,cil(a,y,e+.05),(1.9,2.7,.4),'x',wo*.8,rot('y',a));box(l,cil(a,y,e+.14),(1.25,2.0,.4),'x',srgb('#ffb45a'),rot('y',a));box(m,cil(a,y,e+.36),(.14,2.0,.06),'x',wo*.6,rot('y',a))
    a,b=static(m),static(l);b[2][:]=1.35;return join(a,b)
def moinho(o=(0,0,0),ang=0.,k=0.,s=1.,yaw=0,cr=1.,rasgo=.4,l=17.):
    """o moinho inteiro, com as pas em ang graus. k: quanto esta dobrado pelo peso"""
    T,C,E=_moinho_c();h=V(0,29.6,6.9);a,b=torce(h+V(0,-1,0),k,cr),torce(h+V(0,1,0),k,cr);g=math.degrees(math.atan2(b[0]-a[0],b[1]-a[1]));return put(join((torce(T,k,cr),C,E),put(pas((0,0,0),ang,4,l,1.,0,rasgo),torce(h,k,cr),R=rot('z',-g))),o,yaw,s)
@unico
def _vale():
    """o vale plano, com pocas de veneno, pedras e arvores mortas. Nenhuma montanha em volta"""
    r=don.rng;m=ground('#5f6a3a',230,60,5,.9,16);ve=M()
    for i in range(46):
        a=r.uniform(0,6.283);d=16+150*r.random()**1.5;o=V(d*math.sin(a),0,d*math.cos(a))
        if o[2]>0 and abs(o[0])<24 and o[2]<75: o=o*V(-1,1,-1)-V(0,0,26)
        if i%3==0: rock(m,o,r.uniform(.8,3.),'#5c5a48')
        elif i%3==1:
            s=r.uniform(.8,1.5);k=srgb('#3d322b');g=r.uniform(-9,9);t1=o+V(g*.12,7*s,0);spike(m,o-V(0,.6,0),t1+V(g*.05,4*s,0),.62*s,'x',k,5,1)
            for j in range(4): b=o+(t1-o)*(.45+.16*j);w=r.uniform(0,6.283);spike(m,b,b+V(math.sin(w)*3.4*s,(1.6+r.random()*1.6)*s,math.cos(w)*3.4*s),.24*s,'x',k*1.15,4,1)
        else: lathe(ve,[(-.24,.2),(-.20,r.uniform(2.4,6.5)),(-.40,7)],'x',srgb('#b6e23c'),o,rot('y',r.uniform(0,90)),seg=9,sz=.7,cap=(0,0))
    a,b=static(m),static(ve);b[2][:]=.55;return join(a,b)
def gas(t,n=70,ext=60,seed=3,alto=2.6,s=2.2,o=(0,0,0),livre_=0.,cor='#a3b95c',e=.42):
    """bancos de fumaca de veneno rente ao chao. livre_: raio sem fumaca em volta de o"""
    r=np.random.default_rng(seed);a=r.random((n,5));P=np.stack([(a[:,0]-.5)*2*ext+2.2*np.sin(t*.35+a[:,3]*6.3),a[:,1]*alto*(.5+.5*np.sin(t*.5+a[:,4]*6.3)**2)-.3,(a[:,2]-.5)*2*ext+1.6*np.cos(t*.3+a[:,4]*6.3)],1);k=np.hypot(P[:,0],P[:,2])>livre_;w=(.45+.75*a[:,3])*s*(1+.12*np.sin(t*.9+a[:,1]*9));c=srgb(cor)*(.80+.3*a[:,4:5]);P,w,c=P[k]+V(*o),w[k],c[k];q=np.concatenate([P,P+np.stack([1.5*w,.10*w,.3*w],1),P-np.stack([1.4*w,.05*w,-.2*w],1)]);return bolas(q,np.concatenate([w*1.25,w*.85,w*.75]),np.concatenate([c,c*1.08,c*.94]),e,.30)
def sujeira(q,k,seed=0):
    """fuligem no corpo dele. k 0..1"""
    if k<=0: return q
    p=q[0].mean(1);f=np.sin(p[:,0]*2.3+seed)*np.sin(p[:,1]*1.9+seed*2)+.6*np.sin(p[:,2]*2.7+p[:,1]*3.1);m=np.clip((f+1.4*k-1.05)*2.2,0,1)[:,None]*.62;return q[0],q[1]*(1-m)+srgb('#2a201d')*m,q[2]
def dk_sujo(pose,face,move,yaw,t,sj=0.,tomba=(0,0,0),sobe=0.,fum=1.,**k):
    """ele cada vez mais desarrumado: chapeu torto, fuligem e fumaca saindo do chapeu"""
    q,W=dk(pose,face,move,yaw,t,sem=('hat',),**k);h=no_chapeu(W,sobe,tomba);A,b=W['head'];p=A@V(-.9,10.3,-.2)+b;return J_(sujeira(join(q,h),sj),bafos(p,t,int(10*fum),.22+.16*sj,3.4,.5,3,.8,'#a59ca2') if fum>0 else None),W
@unico
def escada_mao(l=24.,w=2.3,cor='#a8794a'):
    """escada de madeira, em pe na origem"""
    m=M();c=srgb(cor)
    for s in(-1,1): box(m,(s*w/2,l/2,0),(.32,l,.36),'x',c)
    for i in range(int(l/1.5)): box(m,(0,.8+1.5*i,.05),(w,.26,.24),'x',c*(.85+.25*(i%2)))
    return static(m)
def suor(W,t,n=6,s=.12,k=1.):
    """gotas pulando da testa"""
    A,b=W['head'];r=np.random.default_rng(4);P=[];S=[]
    for i in range(int(n*k)): x=(t*(1.2+.5*r.random())+r.random())%1;d=r.uniform(-1,1);P.append(A@V(d*1.5,8.4,1.2)+b+V(d*2.2*x,1.8*x-5.5*x*x,.8*x));S.append(s*(1-x*.5)*min(1,x*9))
    return bolas(P,S,'#bfe6ff',.35) if P else None
# ---- 2. CEU VAZIO
def topo_lava(t,q,cas=False,sino=9.): return J_(_beira(),lava(t,(0,NL,0),240.,90,(0,-20),8.,1.,lambda c:c[:,2]<-6.) if not cas else lago_f(t),elev((0,0,0),-22,sino,yaw=180),q,motes(t,60,(0,8,-6),(26,16,20),4,'#ff8a30',.07,2.4,2.6))
CEU_N=((-34,92,-60),(30,70,-90))
def fora(t,q,nuv=True,ang=None,s=1.6,mo=(0,0,0),yaw=0):
    """o lado de fora: o vale plano, o moinho e o ceu, com uma nuvem so"""
    return J_(_vale(),moinho(mo,t*26 if ang is None else ang,0,s,yaw),q,nuvem((18+t*.6%9,96,-70),2.6,3) if nuv else None,gas(t,60,120,3,2.,3.,(0,0,0),34))
def s_ceu_vazio(u,D,t):
    e=em_('ceu-vazio');c1=e('você')-.14;c2=e('olha')-.14;c3=e('não')-.13;c4=e('vulcão')-.10;c5=e('nenhum')+.12;c6=e('não',1)-.12;c7=e('só')-.14
    if u<c1:   # olha a lava, olha as telhas do moinho nos pes, olha a lava
        z=sm(u/c1);a=rampa(u,.40,.62)*(1-rampa(u,1.36,1.58));p=pm(idle(t),idle(t,spine=(13,8,0),head=(24,6,0)),a);q,W=dk(p,mixe(expr('surpreso',ab=.1),expr('curioso',altL=.25,angR=.3),a),DF+V(0,0,-.6),180,t,wind=.5,hand=(('R',tuple(mix((-1.8,3.9,.5),(-2.35,3.9,1.7),a))),),maos={'R':('solta','apontar',a)},pulso={'R':((-.12,-1,.30),(1,.1,.1),max(.01,a))})
        return tela(J_(topo_lava(t,q),bafos(W['head'][0]@V(-1.4,9.3,1)+W['head'][1],t,8,.22,2.6,.3,2,.8,'#9a9096')),(-4.4+2.2*z,10.4-.6*z,-23+1.2*z),(1.2,5.6,-.6),46,'lava',[(-4,3,-10,.62,.25,.09,13),(6,9,-10,.42,.24,.15,13),*luzes_beira(t,.18)],t=t,ext=20,cen=(0,5,0))
    if u<c2:   # desce, de cara amarrada
        x=u-c1;Y=36-VEL*.62*x;p=idle(t,spine=(2,0,0),head=(-2+3*math.sin(t*9),5,0),thighR=(-6-10*max(0,math.sin(t*19)),0,-6),footR=(-14*max(0,math.sin(t*19)),0,0));q,W=dk(p,expr('serio',altL=.12,pal=.42,sorr=-.5),DE+V(0,Y,0),4,t,wind=.1,hand=(('R',(-1.75,4.1,.55)),('L',(1.75,4.1,.55))),maos='punho');z=sm(x/(c2-c1))
        return tela(J_(poco(Y,t,eng=-1.),piso_poco_em(Y),elev((0,Y,0),22),q,vento_y(-t,Y,.45,40),bafos(W['head'][0]@V(-.6,10.2,0)+W['head'][1],t,9,.24,3.4,.4,2,.8,'#a59ca2')),(1.6,Y+5.4+.6*z,18.4-1.4*z),(-.7,Y+6.4,0),44,'poco',luz_poco(Y,t),t=t,ext=18,cen=(0,Y+6,0),shake=.05)
    if u<c3:   # sai do moinho, vira para tras e procura a lava la no alto: so ceu, uma nuvem e um passaro
        x=u-c2;z=sm(x/(c3-c2));o=(-4.1+.5*z,0,29);p=pm(walk(t*8,.6),idle(t,spine=(-7,0,0),head=(-17,3,0),bob=-.05),rampa(x,.05,.4));q,W=dk(p,None,o,172,t,wind=.3,hand=(('R',tuple(mix((-1.75,4.1,.6),(-1.30,8.00,1.75),rampa(x,.12,.42)))),),maos={'R':'reta'},pulso={'R':((1,.12,-.1),(0,-1,.1),max(.01,rampa(x,.12,.42)))})
        return tela(J_(fora(t,q),passaro((9*math.cos(t*1.3),70+2*math.sin(t*2),16+9*math.sin(t*1.3)),t,1,-math.degrees(t*1.3),2.4,'#f3efe6')),(-1.5,2.2,47-2*z),(1.5,30+3*z,0),62,'azul',[(-4,8,40,.5,.42,.32,14)],t=t,ext=60,cen=(0,20,10))
    if u<c6:   # sobe: lava. desce: ceu. sobe: lava. Cada vez mais descabelado
        n=0 if u<c4 else 1 if u<c5 else 2;x=u-(c3,c4,c5)[n];z=sm(x/.5);b=math.exp(-9*x)
        if n!=1:
            tm=(7,0,-10) if n==0 else (12,20,-19);bra=(('R',(-2.9,6.6,1.6)),) if n==0 else (('R',(-2.15,8.55,.5)),('L',(2.15,8.55,.5)));pu={'R':((-.7,.25,1),(.4,.6,.2))} if n==0 else {'R':((.2,1,-.2),(1,0,0)),'L':((-.2,1,-.2),(-1,0,0))}
            q,W=dk_sujo(idle(t,bob=-.5*b,spine=(5+6*b,0,0),head=(2,-12 if n==0 else 0,0)),expr('surpreso',ab=.32) if n==0 else expr('bravo',ab=.36,iris=.7),DF+V(0,0,-.8),180,t,.35 if n==0 else .75,tm,hand=bra,maos='aberta',pulso=pu,wind=.7)
            return tela(topo_lava(t,q,False,x),(1.2-.5*n,8.4,-16.4+1.6*z),(1.2,7.6,0),40,'lava',[(-2,3,-10,.66,.27,.10,13),(6,9,-9,.45,.26,.16,12)],t=t,ext=16,cen=(1,6,-1),shake=.10*b)
        q,W=dk_sujo(idle(t,bob=-.4*b,spine=(-5,0,0),head=(-13,0,0)),expr('surpreso',ab=.4,pal=0),(0,0,20),0,t,.55,(10,-12,14),hand=(('R',(-1.75,8.7,.4)),('L',(1.8,4.0,.6))),maos={'R':'apontar','L':'punho'},pulso={'R':((0,1,.05),(1,0,.2))},wind=.4)
        return tela(J_(fora(t,q),passaro((7-x*8,19+x,8),t,1,-90,1.5,'#f3efe6')),(-2.6,1.7,34.5-1.2*z),(-.4,9.6,18),52,'azul',[(-4,8,32,.6,.5,.4,14)],t=t,ext=50,cen=(0,14,10),shake=.10*b)
    if u<c7:   # da a volta inteira: horizonte liso
        x=u-c6;z=x/(c7-c6);g=20+330*sm(z);p=walk(t*9,.45,head=(-2,10*math.sin(t*4),0),spine=(5,0,0));o=V(0,0,52);q,W=dk_sujo(p,expr('curioso',altL=.3,angR=.4,pal=.05),o,g,t,.85,(9,0,17),hand=(('R',(-1.30,8.00,1.75)),),maos={'R':'reta'},pulso={'R':((1,.12,-.1),(0,-1,.1))},wind=.6);a=math.radians(20+58*z)
        return tela(fora(t,q,False),o+V(21*math.sin(a),7.6,21*math.cos(a)),o+V(0,6.6,0),40,'azul',[(8,10,64,.5,.42,.34,14)],t=t,ext=40,cen=tuple(o+V(0,6,0)))
    # na escada, no bico do telhado, cutuca o ceu com a espada. O passaro pousa na ponta
    x=u-c7;z=sm(x/(D-c7));cu=max(0,math.sin((x-.12)*13))*(1-rampa(x,.55,.62));po=rampa(x,.45,.72);o=V(4.9,66.2,2);p=idle(t,bob=-.2,spine=(-4,0,0),head=(-15+4*cu,26-14*po,0),thighL=(-46,0,4),shinL=(56,0,0),thighR=(-6,0,-4),shinR=(10,0,0))
    q,W=dk_sujo(p,mixe(expr('determinado',ab=.0),expr('serio',pal=.5,altL=.15,sorr=-.5),po),o,-72,t,1.,(6,10,-14),sword=((-1.35,8.05+.45*cu,.55),(-.12,1,.10)),wind=.5,hand=(('L',(1.30,6.2,1.75)),),maos={'L':'segurar'},pulso={'L':((-.5,.5,.6),(-.6,-.2,-.6))});pt=W.get('ponta') if isinstance(W,dict) and 'ponta' in W else None
    R=W['spine'][0];b=W['spine'][1];h=V(-1.35,8.05+.45*cu,.55);d=V(-.12,1,.10);d/=np.linalg.norm(d);tip=R@(h+d*5.45)+b;pas_=mix(tip+V(9,7,-2),tip,livre(po));mo=(-5.6,0,-1.5)
    return tela(J_(fora(t,q,True,None,1.6,mo,180),put(escada_mao(79.),(6.75,0,1.6),R=rot('y',-72)@rot('x',3.)),passaro(pas_,t,1-rampa(x,.68,.78),-60,1.25,'#f3efe6'),nuvem((13,80,-34),1.7,5)),(7.6-2*z,68.2,26.5-1.5*z),(3.0,74.4,1),46,'azul',[(2,75,14,.6,.5,.4,16)],t=t,ext=30,cen=(-3,72,0))
# ---- 3. O MOINHO
@unico
def _escada():
    """escada de madeira que sobe rente a parede do fundo: do angulo 112 ao 248, 13 de altura"""
    m=M();wo=srgb('#8a5c3a');n=17
    for i in range(n):
        a=112+136*(i+.5)/n;y=13*(i+1)/n;box(m,cil(a,y-.2,RP-2.2),(1.75,.42,3.7),'x',wo*don.rng.uniform(.8,1.2),rot('y',a))
        if i%2==0: box(m,cil(a,y/2-.3,RP-.8),(.5,y,.5),'x',wo*.6,rot('y',a))
    for rr in(RP-.5,RP-3.9):
        for i in range(n): p,q=cil(112+136*i/n,13*i/n+.1,rr),cil(112+136*(i+1)/n,13*(i+1)/n+.1,rr);d=q-p;box(m,(p+q)/2,(.3,np.linalg.norm(d)+.1,.8),'x',wo*.72,align(V(0,1,0),d))
    return static(m)
@unico
def piso_sala(furo=0.,ox=0.,oz=0.):
    """assoalho redondo, aberto na frente. furo: raio do buraco do elevador, com o centro em (ox,oz)"""
    m=M();r=don.rng;c=srgb('#7d5236')
    for i in range(-8,8):
        for j in range(-6,9):
            x0,z0=i*1.5,j*2.+(1. if i%2 else 0);xc,zc=x0+.75,z0+1
            if math.hypot(xc,min(0,zc))>RP+.6 or (furo and math.hypot(xc-ox,zc-oz)<furo+.85): continue
            K=c*r.uniform(.72,1.2);m.quad(V(x0+.03,0,z0+.03),V(x0+1.47,0,z0+.03),V(x0+1.47,0,z0+1.97),V(x0+.03,0,z0+1.97),K,'x',v=.04);m.quad(V(x0,-.4,z0),V(x0+1.5,-.4,z0),V(x0+1.5,-.4,z0+2),V(x0,-.4,z0+2),K*.4,'x')
    if furo: lathe(m,[(-.5,furo+1.),(.14,furo+1.),(.16,furo+.1),(-.5,furo+.1)],'x',srgb('#4a2f20'),(ox,0,oz),seg=20,cap=(0,0))
    return static(m)
def sala(k,t,esc=True,furo=0.,ox=0.,oz=0.,teto=True):
    """um andar do moinho, com assoalho, janela, engrenagens girando e a escada"""
    gj=JAN[k];s=1 if k else -1;g=t*70*s;L=[_andar(k),put(_andar(1-k),(0,AND,0)) if teto else None,_vidro_ceu(k,'#c9e08c',1.0),put(_pa(26.),cil(gj,6.5,RP+3.5),R=rot('y',gj+180)@rot('z',(t*95+k*33)%90-45)),piso_sala(furo,ox,oz),_escada() if esc else None,put(engr(3.6,14),(s*5.2,18.6,-6.4),R=rot('z',g)),put(engr(2.0,9,.7,'#6b6672',1),(s*5.2-s*4.5,21.4,-6.9),R=rot('z',-g*1.5+12))]
    P=[cil(a,16.9,RP-.75) for a in(130,230)];return J_(*L,*[fogo(p+V(0,.25,0)+np.random.default_rng(3).normal(0,.12,(7,3)),t,.42,1.2,1.5,2) for p in P])
LUZ_S=[(6,15,-3,1.3,.62,.22,13),(-6,15,-3,1.3,.62,.22,13),(2,9,11,.95,.80,.62,15)]

@unico
def _parede_b():
    m=M();blocos(m,-22,22,-1,30,-9,'#7b6a5c',5,(4.6,9.6,12.5,20),(2.0,2.8),(3,5));w=srgb('#5b3c28')
    for x in(-15,-3.2,13): box(m,(x,15,-8.5),(1.1,32,1.1),'x',w)
    box(m,(0,23.6,-8.4),(44,1.1,1.3),'x',w*1.2);box(m,(7.1,12.2,-8.7),(6.2,.8,1.2),'x',w*1.3);box(m,(7.1,20.3,-8.7),(6.2,.8,1.2),'x',w*1.3);chao(m,-20,20,-9,22,'#7d5236',2.2,6,.16);return static(m)
def rabo(t,o,x,corte=-1.):
    """sombra de um rabo de serpente enorme na parede. x: quanto entrou (0..1). corte: segundos desde a espadada"""
    n=60;s=np.linspace(0,1,n);X=27-46*x*s;Y=12+4.4*np.sin(s*8.4-t*3.6)*(.35+.65*s)+3*s;w=3.3*(1-s)**.75+.12;P=np.stack([X,Y],1);d=np.gradient(P,axis=0);d/=np.linalg.norm(d,axis=1)[:,None];N=np.stack([-d[:,1],d[:,0]],1);sr=1+.10*(np.arange(n)%3==0);A,B=P+N*(w*sr)[:,None],P-N*w[:,None];T=[];Ck=[]
    for i in range(n-1):
        if (n-1-i)/n>1: continue
        a,b,c_,d_=[V(*o)+V(p[0],p[1],0) for p in(A[i],A[i+1],B[i+1],B[i])];T+=[[a,b,c_],[a,c_,d_]];Ck+=[i/n]*2
    T=np.array(T);Ck=np.array(Ck)
    if corte>0:   # a ponta cortada cai, o resto recua
        m=Ck>.52;ce=T[m].mean((0,1));T[m]=(T[m]-ce)@rot('z',-70*corte).T+ce+V(-3*corte,-20*corte*corte,0);T[~m]+=V(26*corte*corte*2,3*corte,0)
    return T,np.tile(srgb('#100b14'),(len(T),1))*(1+.5*(np.arange(len(T))//2%3==0))[:,None],np.full(len(T),.001)
def abre_bracos(k,t,**a):
    """bracos abertos, de vitoria: devolve o que passar para dk()"""
    return dict(hand=(('R',tuple(mix((-1.75,3.9,.5),(-2.95,7.35,.75),k))),('L',tuple(mix((1.75,3.9,.5),(2.95,7.35+.08*math.sin(t*2.1),.75),k)))),maos=('solta','aberta',k) if 0<k<1 else 'aberta' if k else 'solta',pulso={'R':((-1,.55,.25),(.2,.4,1),max(.01,k)),'L':((1,.55,.25),(-.2,.4,1),max(.01,k))})
EL=V(3.0,0,-3.2)   # o elevador na ultima sala
def s_moinho(u,D,t):
    e=em_('moinho');c1=e('cruza')-.18;c2=e('sobe')-.08;c3=e('por')-.40;c4=e('por')+.10;c5=e('derrota')-.12;c6=e('acabou')-.13;c7=e('é',1)-.02;c8=e('aí')-.13;c9=e('subindo')-.15
    if u<c1:   # o vale verde e o moinho torto la no fundo
        z=sm(u/c1);return tela(J_(_vale(),moinho((3,0,-20),t*24,0,1.35,-14),gas(t,120,75,3,3.4,2.8,(0,0,10)),gas(t,40,120,9,4.,5.,(0,0,-90)),passaro((-14+u*5,47,-18),t,1,90,1.3,'#2a2630')),(-13+9*z,12.5-3.5*z,72-13*z),(.5,30-1.5*z,-10),54,'veneno',[(0,12,50,.4,.45,.2,20)],t=t,ext=70,cen=(0,18,0))
    if u<c2:   # cruza o veneno tossindo
        x=u-c1;z=x/(c2-c1);p,k,m_=tossindo(walk(t*8.5,.85),x-.12);p['spine']=tuple(V(*p['spine'])*[.75,1,1]);o=V(1.6-1.2*z,0,8+7.5*z);yw=-8;q,W=dk(p,expr('dor',pal=.55+.45*k,ab=.12+.4*k),o,yw,t,fala=False,wind=.4,hand=(('R',tuple(mix((-1.6,4.2,1.),BOCA,m_))),),maos={'R':'punho'},pulso={'R':((.75,.55,.1),(0,-.25,-1),max(.01,m_))})
        return tela(J_(_vale(),moinho((-14,0,-62),t*24,0,1.35,14),q,gas(t,90,46,6,3.0,2.0,(0,0,4),6.5),gas(t,16,9,8,1.4,1.5,(0,-.6,10)),gas(t,10,6,11,.9,1.2,(1,-.9,17)),motes(t,50,(0,6,12),(18,12,16),4,'#c8ea5a',.07,1.0,1.5)),(-3.6+1.4*z,6.0,31.5+3.5*z),(-.4,7.4,6+6*z),44,'veneno',[(-4,9,24,.55,.6,.3,14)],t=t,ext=30,cen=(0,6,8))
    if u<c5:   # andar por andar: tres andares, tres cameras
        n=0 if u<c3 else 1 if u<c4 else 2;x=u-(c2,c3,c4)[n];L_=((c3-c2),(c4-c3),(c5-c4))[n];z=x/L_;a0,a1=((128,166),(150,192),(176,222))[n];a=a0+(a1-a0)*z;y=13*(a-112)/136+.55;ph=t*13;q,W=dk(corre(ph,.62,spine=(15,0,0)),expr('dor',pal=.35,ab=.35,altL=.1) if n<2 else expr('determinado',ab=.25),cil(a,y,RP-2.4),a+90,t,fala=False,wind=.6);S=join(sala(n%2,t+n),q);S=(S[0]*V(-1,1,1),S[1],S[2]) if n==1 else S
        eye,at,f=(((3,y+3.5,23),(1.5,y+5.5,-3),50),((2.5-2*z,y+10.5,17.5),(1.8,y+4.2,-5),52),((-5.5,y-3.8,16.5),(-1.2,y+6.2,-5),54))[n]
        return tela(S,eye,at,f,'poco',[*LUZ_S,(0,y+8,6,.9,.75,.55,13)],t=t,ext=18,cen=(0,y+5,0),shake=.05)
    if u<c6:   # a chefe: so a sombra do rabo, enorme, e o brilho da espada
        x=u-c5;hit=e('chefe')+.14-c5;g=rampa(x,hit-.12,hit+.10);s0,s1=((-.9,7.1,1.2),(-.45,.85,-.35)),((1.25,4.7,1.7),(.9,-.05,.45));sw=(tuple(mix(s0[0],s1[0],g)),tuple(mix(s0[1],s1[1],g)));p=pm(stance(1.,.25,head=(-10,6,0)),stance(1.1,.35,spine=(14,34,0),head=(-6,-16,0)),g);q,W=dk(p,None,(-2.9,0,5.2),160,t,sword=sw,wind=.5+1.2*(g*(1-rampa(x,hit+.1,hit+.5))))
        im=tela(J_(_parede_b(),rabo(t,(0,0,-8.05),rampa(x,-.15,.55),x-hit),q,talho((-1.6,7.2,-1.5),I,7.5,150,-25,x-hit+.02,.34,'#ffe2a8',1.1,3.2)),(2.9-1.6*sm(x/1.8),6.2,25.5-1.5*x),(-1.7,9.4,-6),51,'poco',[(-4,9,12,1.1,.72,.4,16),(6,15,-3,.9,.8,.5,14),(0,8,4,2.4*max(0,1-abs(x-hit)/.22),2.2*max(0,1-abs(x-hit)/.22),1.6*max(0,1-abs(x-hit)/.22),20)],t=t,ext=26,cen=(0,8,-2),shake=.12*(1+math.sin(t*9))*rampa(x,0,.3)*.5+.5*max(0,1-abs(x-hit-.05)/.14));return im
    if u<c7:   # acabou: ele abre os bracos
        x=u-c6;k=rampa(x,.05,.45);q,W=dk(idle(t,spine=(-6*k,0,0),head=(-9*k,0,0)),mixe(expr('dor',pal=.5),expr('feliz',pal=.55,ab=.1),k),(0,0,5.5),0,t,wind=.3+.3*k,**abre_bracos(k,t));z=sm(x/(c7-c6))
        return tela(J_(sala(1,t,False),q,motes(t,40,(0,8,6),(16,14,10),4,'#ffe7b0',.05,.5,1.4)),(1.2,6.2,25.5-2*z),(0,7.6,0),46,'poco',LUZ_S,t=t,ext=18,cen=(0,6,0))
    if u<c8:   # la fora, na varanda: nada mais alto que ele
        x=u-c7;z=sm(x/(c8-c7));an=104;o=torce(cil(an,24.35,6.0))*1.6;q,W=dk(idle(t,spine=(-7,0,0),head=(-11,0,0)),expr('feliz',pal=.9,ab=.05),o,an,t,wind=1.1,**abre_bracos(1,t));b=math.radians(an-16+34*z);R_=23+17*z
        return tela(J_(_vale(),moinho((0,0,0),t*26+20,0,1.6),q,gas(t,150,130,3,3.4,4.2),nuvem((-30,52,-60),3.2,2,'#d5dcae',.2)),o+V(R_*math.sin(b),6+9*z,R_*math.cos(b)),o+V(0,6.8+1.2*z,0),46,'veneno',[(*(o+V(11,7,2)),1.9,1.6,1.05,19)],t=t,ext=40,cen=tuple(o+V(0,4,0)))
    if u<c9:   # o sininho toca atras dele
        x=u-c8;toca=e('elevador')-.02-c8;ch=-17*(1-livre(x/toca));k=1-rampa(x,toca+.30,toca+.70);vi=rampa(x,toca+.22,toca+.62);q,W=dk(idle(t,spine=(-6*k,16*vi,0),head=(-9*k+2,50*vi,0)),mixe(expr('feliz',pal=.9,ab=.05),expr('surpreso',ab=.12,ox=.12),rampa(x,toca+.02,toca+.12)),(-2.3,0,6.6),0,t,fala=x<toca,wind=.25,**abre_bracos(k,t));z=sm(x/(c9-c8))
        return tela(J_(sala(0,t,False,RE+.35,EL[0],EL[2]),elev(EL+V(0,ch+.12*math.exp(-6*max(0,x-toca))*math.sin(18*max(0,x-toca)),0),-22,x-toca),q),(-1.6+.9*z,7.6,27.5-1.6*z),(.4,7.0,0),45,'poco',[*LUZ_S,*luz_sino(EL,x-toca,1.4),(3,9,3,.7,.6,.45,12)],t=t,ext=20,cen=(0,6,0),shake=.10*math.exp(-9*max(0,x-toca))*(x>toca))
    # subindo: passa pela camera, desconfiado
    x=u-c9;z=x/(D-c9);Y=-10+27*z;q,W=dk(idle(t,spine=(0,0,0),head=(12-26*z,-10,0)),expr('serio',altL=.24,angR=.4,pal=.34,oy=.14-.3*z,sorr=-.5),DE+V(0,Y,0),6,t,wind=.5,hand=(('R',(-1.75,4.1,.55)),('L',(1.75,4.1,.55))),maos='punho')
    return tela(J_(poco(Y,t),elev((0,Y,0),22),q,vento_y(t,Y,.5,40)),(2.4,4.6,20.5),(-.4,5.2+Y*.62,0),50,'poco',luz_poco(Y,t),t=t,ext=20,cen=(0,Y+4,0),shake=.04)
# ---- 4. O REI DE FERRO
CR=V(0,0,-50)
@unico
def _placas():
    m=M();r=don.rng;n=17;g=np.linspace(-1,1,n);g=np.sign(g)*np.abs(g)**1.25*150;P=np.array([[[x,0,z] for x in g] for z in g],float);P[...,[0,2]]+=r.uniform(-.26,.26,(n,n,2))*np.gradient(g).mean();ix=[];ce=[];c=srgb('#7a5a48')
    for i in range(n-1):
        for j in range(n-1):
            q=[P[i,j],P[i,j+1],P[i+1,j+1],P[i+1,j]];o=sum(q)/4;q=[o+(p-o)*.985 for p in q];k=len(m.t);K=c*r.uniform(.8,1.15);w=V(0,r.uniform(-.1,.25),0);m.quad(*[p+w for p in q],K,'x',v=.05)
            for a,b in zip(q,q[1:]+q[:1]): m.quad(a+w,b+w,b-V(0,5,0),a-V(0,5,0),K*.45,'x')
            ix+=[len(ce)]*(len(m.t)-k);ce.append(o)
    return static(m),np.array(ix),np.array(ce)
def placas(x,o):
    """o chao de pedra. x: segundos desde que racha (<=0 inteiro). Em volta de o, afunda"""
    (T,C,E),ix,ce=_placas()
    if x<=0: return T,C,E
    d=np.hypot(ce[:,0]-o[0],ce[:,2]-o[2]);k=np.clip((x-.004*d)/.35,0,1);k=k*k*(3-2*k);s=np.clip(1.25*x-.018*d,0,None);r=np.random.default_rng(8);n=len(ce);a=r.uniform(-1,1,(n,2))*(.07*k+.10*np.clip(s,0,1))[:,None];U=T-ce[ix][:,None];U=U*(1-.10*k[ix])[:,None,None];U[...,1]+=U[...,0]*a[ix][:,None,0]+U[...,2]*a[ix][:,None,1];f=np.exp(-(d/42)**2);U[...,1]-=((9*s*f+.35*k*r.random(n)))[ix][:,None];return U+ce[ix][:,None],C,E
ORDEM=(2,11,1,10,5,6,3,0,7,8,4,9)   # em que ordem as torres caem do ceu
def s_rei_de_ferro(u,D,t):
    e=em_('rei-de-ferro');c1=e('afundado')-.12;c2=e('o')-.10;c3=e('que')-.12
    if u<c1:   # o castelo inteiro
        z=sm(u/c1);return tela(J_(lava(t,(0,NL,0),260.,130,(0,-20),8.),put(castelo_(),(0,-12,-72),R=CASF[2]),bolhas(t,np.stack([np.random.default_rng(2).uniform(-22,22,14),np.full(14,NL+.1),np.random.default_rng(5).uniform(-40,18,14)],1),1.5),motes(t,120,(0,14,-20),(60,50,70),4,'#ff8a30',.14,3.6,2.6,.6),bolas(np.stack([np.linspace(-70,70,11),44+9*np.sin(np.arange(11)*2.1),-150+10*np.cos(np.arange(11)*1.7)],1),9+3*np.sin(np.arange(11)*3.),'#4a1c1c')),(-20+17*z,3.0+13*z,36-26*z),(0,9+6*z,-72),54,'lava',luz_lava([V(-14,0,-50),V(12,0,-46),V(0,0,-20)],1.1,t,30),t=t,ext=60,cen=(0,14,-60))
    if u<c2:   # a lava lambe as torres
        x=u-c1;z=x/(c2-c1);return tela(J_(lava(t,(0,-4.2+.35*math.sin(t*1.6),0),150.,130,(0,8),5.),put(castelo_(),(0,-12,0),R=CASF[2]),bolhas(t,[V(-6,-4,19),V(3,-4,20),V(8,-4,17),V(-11,-4,15),V(0,-4,24),V(5,-4,27)],1.7),motes(t,90,(0,6,16),(34,24,24),4,'#ffa040',.09,4.,2.8,.5)),(9-7*z,1.2+1.3*z,42-3*z),(-1+z,6.5,8),46,'lava',luz_lava([V(-7,-1,19),V(6,-1,20),V(0,2,28)],1.25,t,17),t=t,ext=30,cen=(0,6,8))
    if u<c3:   # o rei manda por mais uma torre, e outra, e outra
        x=u-c2;L=[];tr=0;z=x/(c3-c2);R0=CASF[2]
        for n,i in enumerate(ORDEM):
            a=.02+n*.115;y=x-a+.20;xx,zz,h,r_,tp=TORRES[i]
            if y<0: continue
            L.append(put(_torre_f(h,r_,tp,i),CR+V(xx,85*(1-min(1,y/.20)**2),zz),17*i));b=y-.20
            if 0<=b<.6: tr=max(tr,1-b/.25);g=np.arange(7)*.9;w=livre(b/.5);L.append(bolas(np.stack([xx+(r_+1+6*w)*np.sin(g),1+2.5*w+0*g,zz+(r_+1+6*w)*np.cos(g)],1)+CR,2.4*(1-b/.6),'#b08a6c'))
        ap=.5+.5*math.sin(x*17);q,I_=rei(t,(2,0,0),(-10,-14,0),(-10,0,14),(-58,0,-74-13*ap),(-20,0,0),(-6,0,0),vento=.3);z=sm(z)
        return tela(J_(placas(0,CR),put(muralha_f(),CR),*L,put(sombrio(q),(-4.6,0,29),180,1.1)),(2.4-1.0*z,5.6,65-2*z),(-.4,19,-50),51,'passado',[(0,14,-20,.8,.45,.2,30)],t=t,ext=70,cen=(0,14,-20),shake=.22*max(0,tr))
    x=u-c3;z=sm(x/(D-c3));bx=max(0,x-e('não')+c3+.05);sy=-(6.5*bx+15*bx*bx);R=rot('z',3.2*rampa(x,.5,1.5)+.35*math.sin(t*41)*rampa(x,.1,.4))@rot('x',2.*rampa(x,.6,1.5));q,I_=rei(t,(2,0,0),(-10,0,0),(-14,0,16),(-88+4*math.sin(t*9),0,-10),(-20,0,0),(-4,0,0),vento=.35);g=rampa(x,.05,.6)
    return tela(J_(placas(x-.05,CR),lava(t,(0,-3.4,0),170.,110,(0,-30),7.),put(join(castelo_(),put(sombrio(q,.80),(0,12.1,15.5),0,1.5)),CR+V(0,sy,0),R=R),bafos(CR+V(0,-2,10),t,44,1.5*g,26,56,2,.5,'#7a5140') if g>.05 else None,motes(t,int(90*g),(0,10,-20),(60,30,40),4,'#ff8a30',.16,5,2.8) if g>.05 else None),(3-2*z,12.5-2.2*z,30-6*z),(0,15.5-3.5*z,-50),54,clima('passado','lava',.75*g),[*luz_lava([V(-12,1,-26),V(12,1,-24),V(0,0,-6)],1.2*g,t,26),(4,16+sy,-24,1.5,.9,.5,14)],t=t,ext=70,cen=(0,12,-40),shake=.42*rampa(x,.05,.3))
# ---- 5. EQUILIBRIO
def s_equilibrio(u,D,t):
    e=em_('equilibrio');c1=e('mas')-.13;k=.62+.10*math.sin(t*2.1)+.03*math.sin(t*9);a=t*.9;ang=20+30*(math.floor(a)+sm((a%1)*1.6)+.05*math.sin(t*30)*(a%1>.6))
    if u<c1:
        z=sm(u/c1);tp=torce(V(0,45.6,0),k);R=rot('z',-9-5*math.sin(t*2.1)+.6*math.sin(t*23));C_=put(castelo_(),tp+R@V(0,3.4,0),s=.66,R=R);r=np.random.default_rng(6);f=(t*.9+r.random(12))%1;P=np.stack([tp[0]+r.uniform(-8,8,12),tp[1]-f*f*46,r.uniform(-4,6,12)],1)
        return tela(J_(_vale(),moinho((0,0,0),ang,k),C_,bolas(P,.5*(1-.5*f),'#6b5b50'),gas(t,90,90,3,3.,3.,(0,0,0),12)),(-13+6*z,7+4*z,104-8*z),(3.5,40,0),52,limpo(.0042,'veneno'),[(0,44,24,.8,.5,.25,26)],t=t,ext=60,cen=(0,40,0),shake=.10)
    x=u-c1;z=sm(x/(D-c1));tr=.05*math.sin(t*37);b=.10*math.sin(t*6);k2=.55+.05*math.sin(t*6);p={'bob':-1.0+b,'root':(-13,0,0),'spine':(4,0,3*math.sin(t*6)),'head':(-2,6*math.sin(t*2.3),4*math.sin(t*5)),'thighL':(-58,0,12),'thighR':(-30,0,-12),'shinL':(64,0,0),'shinR':(52,0,0),'footL':(6,0,0),'footR':(-8,0,0)};q,W=dk(p,expr('dor',pal=.45+.5*(math.sin(t*3.1)>.3),ab=.22,altL=.05,sorr=-.9),(1.1,0,15.2+tr),0,t,wind=.15,hand=(('R',(-2.55,4.55,-.55)),('L',(2.55,4.55,-.55))),maos='aberta',pulso={'R':((-.9,-.35,.1),(0,.1,-1)),'L':((.9,-.35,.1),(0,.1,-1))});r=np.random.default_rng(6);f=(t*1.1+r.random(9))%1;P=np.stack([r.uniform(-9,9,9),26*(1-f*f),r.uniform(12,18,9)],1)
    return tela(J_(_vale(),moinho((0,0,0),ang,k2,1.9,-58),q,suor(W,t,9,.15),bolas(P,.34*(1-.4*f),'#8b7a6a'),gas(t,30,40,3,2.,2.2,(0,0,30),17)),(-3.2+1.0*z,2.6+.4*z,37-2.2*z),(1.0,9.0,10),50,'veneno',[(-5,9,30,.75,.68,.45,16)],t=t,ext=34,cen=(0,8,12),shake=.09)
# ---- desenhos a lapis: riscos finos sobre papel ou parede
def risco(P,k=1.,cor='#3a2a22',w=.07,z=.05,e=0.):
    """a linha P (pontos x,y ou x,y,z) desenhada ate a fracao k"""
    if k<=.01: return None
    P=[V(p[0]+1e-3*i,p[1],z) if len(p)==2 else V(*p)+V(1e-3*i,0,0) for i,p in enumerate(P)];d=[np.linalg.norm(b-a) for a,b in zip(P,P[1:])];r=sum(d)*min(1,k);m=M();c=srgb(cor)
    for a,b,l in zip(P,P[1:],d):
        if r<=1e-3: break
        f=min(1,r/max(l,1e-6));q=a+(b-a)*f;r-=l;box(m,(a+q)/2,(w,l*f+w*.8,.025),'x',c,align(V(0,1,0),q-a) if (q-a)[1]>-.999*l*f else I)
    q=static(m);q[2][:]=e;return q
DES={'moinho':[[(-.5,-1),(-.32,.5),(.32,.5),(.5,-1),(-.5,-1)],[(-.42,.5),(0,1.05),(.42,.5)],[(-.85,-.25),(.85,1.25)],[(.85,-.25),(-.85,1.25)]],
 'castelo':[[(-1,-.6),(-1,.3),(-.8,.6),(-.6,.3),(-.6,-.1),(-.25,-.1),(-.25,.7),(0,1.1),(.25,.7),(.25,-.1),(.6,-.1),(.6,.3),(.8,.6),(1,.3),(1,-.6)],[(-1.2,-.75),(-.8,-.6),(-.4,-.75),(0,-.6),(.4,-.75),(.8,-.6),(1.2,-.75)]],
 'seta':[[(0,-1),(0,1)],[(-.4,.5),(0,1),(.4,.5)]],
 'duvida':[[(-.42,.5),(-.28,.88),(.05,1.),(.38,.78),(.38,.45),(.05,.12),(0,-.35)],[(-.04,-.75),(.06,-.75)]],
 'elevador':[[(-.8,-.7),(.8,-.7),(.8,-.5),(-.8,-.5),(-.8,-.7)],[(-.8,-.5),(0,1)],[(.8,-.5),(0,1)],[(0,-.5),(.18,.1)]],
 'varinha':[[(-.7,-.9),(.35,.35)],[(.35,.9),(.45,.55),(.8,.5),(.5,.28),(.6,-.1),(.3,.12),(0,-.02),(.12,.3),(-.1,.55),(.24,.56),(.35,.9)]]}
def desenho_(nome,s=1.,k=1.,cor='#3a2a22',w=.07,z=.05,e=0.):
    L=DES[nome];return join(*[risco([(x*s,y*s) for x,y in P],k*len(L)-i,cor,w,z,e) for i,P in enumerate(L) if k*len(L)-i>.01]) if k>.01 else None
@unico
def folha_d(nome,w=2.8,h=3.4,cor='#e2d2aa',tinta='#3a2a22'):
    """folha com um desenho a lapis e um prego, no plano xy"""
    m=M();c=srgb(cor);m.quad(V(-w/2,-h/2,.0),V(w/2,-h/2,.03),V(w/2,h/2,0),V(-w/2,h/2,.02),c,'x',v=.02);m.quad(V(-w/2,-h/2,-.03),V(w/2,-h/2,-.02),V(w/2,h/2,-.03),V(-w/2,h/2,-.03),c*.6,'x');lathe(m,[(.02,.13),(.12,.07)],'x',srgb('#8f2f28'),(0,h/2-.25,0),rot('x',90),seg=7);return join(static(m),desenho_(nome,min(w,h)*.36,1.,tinta) if nome else None)
def fio(a,b,cor='#c81e26',w=.07,mole=.3,n=7):
    a,b=V(*a),V(*b);P=[a+(b-a)*i/n-V(0,mole*math.sin(math.pi*i/n),0) for i in range(n+1)];m=M()
    for p,q in zip(P,P[1:]): d=q-p;box(m,(p+q)/2,(w,np.linalg.norm(d)+.03,w),'x',srgb(cor),align(V(0,1,0),d) if d[1]>-.99*np.linalg.norm(d) else I)
    return static(m)
def mao_s(p,d,pal,t=0,pose='aberta',s=2.4,ancora='palma',lado=-1,comp=14.):
    """a mao de quem fez o jogo: so sombra, com o braco inteiro, sem rosto. d: para onde vao os dedos; pal: para onde olha a palma"""
    q=luva_em(p,d,pal,t,pose,s,ancora,lado,comp=comp);g=(q[1]@V(.35,.5,.15))[:,None];return q[0],srgb('#1a1420')+g*srgb('#6a5f86')*.22,np.full(len(q[2]),.001)
# ---- 6. O MURAL
MUR=((-7.6,11.6,'moinho',4),(-2.9,12.9,'duvida',-5),(1.9,12.1,'castelo',3),(6.9,12.6,'seta',-4),(-8.2,6.9,'duvida',-3),(7.6,7.4,'castelo',6),(-4.1,8.4,'castelo',-6),(3.9,7.7,'moinho',5))
@unico
def mural():
    """parede de pedra com um quadro de madeira cheio de desenhos e fios"""
    m=M();r=don.rng;w=srgb('#6b4630');blocos(m,-26,26,-1,30,-.8,'#756558',7,None,(1.9,2.6),(3,5))
    for i in range(13): box(m,(-10.8+1.8*i,10,-.35),(1.72,13,.4),'x',w*r.uniform(.8,1.15))
    for y in(3.3,16.7): box(m,(0,y,-.1),(24.6,.8,.8),'x',w*1.45)
    for x in(-12,12): box(m,(x,10,-.1),(.8,14,.8),'x',w*1.45)
    chao(m,-26,26,-1,26,'#6f5d50',2.6,4,.13);L=[static(m)]+[put(folha_d(n),(x,y,.02+.02*i),R=rot('z',g)) for i,(x,y,n,g) in enumerate(MUR)];p=[V(x,y+1.4,.25) for x,y,_,_ in MUR]
    return join(*L,*[fio(p[a],p[b]) for a,b in((0,6),(6,1),(1,2),(2,7),(3,2),(4,6),(7,5),(0,1))])
@unico
def cartaz():
    """PROCURADO: o elevador"""
    m=M();c=srgb('#dcc48e');w,h=7.4,9.6;r=don.rng;n=9
    for i in range(n): a,b=-w/2+w*i/n,-w/2+w*(i+1)/n;m.quad(V(a,-h/2+r.uniform(-.2,.15),0),V(b,-h/2+r.uniform(-.2,.15),0),V(b,h/2+r.uniform(-.1,.12),0),V(a,h/2+r.uniform(-.1,.12),0),c*r.uniform(.94,1.05),'x',v=.02)
    box(m,(0,.35,.03),(5.9,5.3,.05),'x',srgb('#8a5a3a'));box(m,(0,.35,.06),(5.6,5.0,.05),'x',srgb('#b99562'))
    for x in(-w/2+.4,w/2-.4): lathe(m,[(.0,.22),(.16,.10)],'x',srgb('#4a454e'),(x,h/2-.4,0),rot('x',90),seg=7)
    q=elev((0,0,0),-22,-9,0,28);f=q[0]*V(1,1,.10)*.245;R=rot('x',14);T=(q[0]@R.T)*V(1,1,.09)*.245+V(0,-1.6,.32);return join(static(m),(T,q[1],q[2]),put(_texto('PROCURADO',6.4,1.15,'#4a1c16'),(0,3.75,.04)),put(_texto('ELEVADOR',6.6,1.35,'#8f1f18'),(0,-3.35,.04)))
@unico
def maquina_foto():
    """maquina de fotografia antiga: caixa de madeira, lente de latao na frente (+z)"""
    m=M();w=srgb('#5a3a28');box(m,(0,0,0),(1.9,1.5,1.0),'x',w);box(m,(0,0,.52),(1.6,1.25,.12),'x',w*1.5)
    for i in range(3): box(m,(0,0,.68+.16*i),(1.2-.1*i,1.0-.08*i,.10),'x',srgb('#2a2026'))
    lathe(m,[(1.0,.42),(1.5,.46),(1.52,.34),(1.3,.30)],'x',srgb('#c08a3a'),(0,0,0),rot('x',90),seg=12);lathe(m,[(1.28,.31),(1.30,.01)],'x',srgb('#1a2838'),(0,0,0),rot('x',90),seg=12);box(m,(.55,1.15,.1),(.14,.9,.14),'x',srgb('#8d8a94'));box(m,(.55,1.72,.2),(1.0,.55,.3),'x',srgb('#d8d2c4'));return static(m)
FAS=(('velho','cacador'),('mulher','mago'),('jovem','xama'),('loiro','ladino'))
def viajante(i,acao,face,o,yaw,t,k=0,**a):
    """os fas: viajantes de capuz, sempre os mesmos quatro"""
    n,tr=FAS[i];p=faz(acao,n,t,k) if isinstance(acao,str) else acao;return aventureiro(n,tr,p,face,tuple(o),yaw,t,1.,k,**a)[0]
LUZ_M=[(-9,15,8,.95,.56,.27,16),(9,14,9,.85,.50,.26,16),(0,9,15,.52,.44,.38,16)]
def tochas_m(t): return join(*[fogo(V(x,17.6,1.)+np.random.default_rng(3).normal(0,.15,(9,3)),t,.6,1.7,1.5,2) for x in(-13,13)])
def s_mural(u,D,t):
    e=em_('mural');c1=e('virou')-.13;fl=c1+.52;c2=fl+.42;c3=e('um',1)-.13;c4=e('outro')-.13;c5=e('magia')-.12
    if u<c1:   # todo mundo grita ao mesmo tempo, com ele no meio
        z=sm(u/c1);ld=math.sin(t*5.2);q,W=dk(idle(t,head=(0,26*ld,0)),expr('curioso',ox=.16*ld,altL=.22,altR=.12,pal=.05),(0,0,7.5),0,t);g=u*2.4;papel_=[put(folha_d(n,1.5,1.9),(x,8+3.2*math.sin(g+f)-1.5*g*.3,6+f),R=eul(t*90+f*70,t*130,t*60)) for n,x,f in(('duvida',-3.4,0),('castelo',3.6,2),('seta',-1.2,4))]
        return tela(J_(mural(),tochas_m(t),q,viajante(0,vive('velho',t*2,armR=(-88+14*math.sin(t*13),0,8),foreR=(-28,0,0),spine=(10+4*math.sin(t*11),0,0)),expr('bravo',ab=.25+.3*abs(math.sin(t*11))),(-4.6,0,4.6),72,t,maos={'R':'apontar'}),viajante(1,vive('mulher',t*2,armL=(-92+12*math.sin(t*12+1),0,-8),foreL=(-24,0,0),armR=(-30,0,-14),foreR=(-70,0,0),spine=(9+4*math.sin(t*10),0,0)),expr('bravo',ab=.25+.3*abs(math.sin(t*12+2))),(4.6,0,4.6),-72,t,maos={'L':'apontar'}),*papel_),(.9-1.6*z,8.2,31.5-2.6*z),(0,8.0,2),43,'quadro',LUZ_M,t=t,ext=24,cen=(0,7,2),shake=.03)
    if u<c2:   # foto do elevador
        x=u-c1;k=1-rampa(u,fl+.12,fl+.38);b=max(0,1-abs(u-fl)/.05)*.10;q,W=dk(idle(t,bob=-.5,spine=(6,0,0),head=(2,0,0),thighL=(-30,0,8),shinL=(40,0,0)),expr('confiante',pal=.3),(0,0,-6.5),0,t,hand=(('R',tuple(mix((-1.05,5.2,1.9),(-.98,6.75,1.95),k))),('L',tuple(mix((1.05,5.2,1.9),(.98,6.75,1.95),k)))),maos='segurar',pulso={'R':((.35,.55,.75),(1,0,-.2)),'L':((-.35,.55,.75),(-1,0,-.2))});R=W['spine'][0];c=R@V(0,5.4+1.55*k+b,2.15)+W['spine'][1]
        f=max(0,1-abs(u-fl)/.16);z=sm(x/(c2-c1));im=tela(J_(sala(1,t,False),elev((0,0,2.6),-22),put(maquina_foto(),c,R=R),q,brilhinho(R@V(.55,7.2,2.6)+W['spine'][1],f*1.4,(0,7,20),2.2)),(2.6-.8*z,7.4,21-1.0*z),(.2,6.4,-3),44,'poco',[*LUZ_S,(0,8,-2,3.5*f,3.4*f,3.2*f,22)],t=t,ext=20,cen=(0,6,0),expo=1.3+1.6*f);return np.clip(im.astype(np.float32)+(255-im)*(f**2*.80),0,255).astype(np.uint8)
    if u<c3:   # o cartaz, e todo mundo ri
        x=u-c2;z=sm(x/(c3-c2));k=livre(x/.13);b=.05*math.exp(-9*max(0,x-.13))*math.sin(40*x);q,W=dk(idle(t,spine=(0,-10,0),head=(0,14,0)),expr('confiante',sorr=.9,pal=.2),(-4.25,0,3.4),20,t,hand=(('L',(1.95,7.95,1.35)),),maos={'L':'apontar'},pulso={'L':((.75,.45,.25),(0,-.2,-1))})
        return tela(J_(mural(),tochas_m(t),put(cartaz(),(.2,12.9,.75+(1-k)*6),s=1+.55*(1-k),R=rot('z',-3+25*(1-k)+60*b)),bolas(np.stack([.2+5.2*np.sin(np.arange(12)*.55),12.9+6*np.cos(np.arange(12)*.55),0*np.arange(12)+1.2],1)*V(1,1,1),.55*max(0,1-abs(x-.28)/.26),'#b8a58c'),q,viajante(0,'ri','feliz',(5.0,0,3.0),-24,t)),(1.0-.8*z,9.4,20.5+10.6*z),(.3,11.6-1.8*z,.5),46,'quadro',LUZ_M,t=t,ext=26,cen=(0,8,2),shake=.24*math.exp(-9*max(0,x-.13))*(x>.12))
    if u<c4:   # "e um portal"
        x=u-c3;z=sm(x/(c4-c3));tk=e('portal')-c3;k=livre((x-tk+.06)/.5);ap=rampa(x,.05,.25);P=V(2.6,8.9,.7);o=(-.9,0,3.0);po=vive('velho',t,spine=(2,0,0));an=6.3*rampa(x,.1,tk-.1);pt=P+V(1.9*math.sin(an),2.3*math.cos(an)-.4,.5);h1=no_tronco(po,pt,o,150)
        # o braco dele nao chega no papel: risca com um carvao na ponta de uma vareta, e a ponta fica em cima do traco
        so=V(-1.12,6.3,0);dh=V(*h1)-so;nh=np.linalg.norm(dh);h2=mix((-1.75,3.9,.5),so+dh/nh*min(nh,2.15),ap);Rv,bv=mats(po,(0,0,0),150)['spine'];hw=Rv@V(*h2)+bv+V(*o);dv=pt-V(0,-.4,.35)-hw;nv=np.linalg.norm(dv);dv=dv/nv;nv=mix(2.6,nv,ap);va=M();box(va,hw+dv*(nv/2-.35),(.13,nv+.7,.13),'x',srgb('#8a5a34'),align(V(0,1,0),dv));box(va,hw+dv*(nv-.12),(.20,.42,.20),'x',srgb('#2c2358'),align(V(0,1,0),dv))
        q,I_=aventureiro('velho','cacador',po,expr('determinado'),o,150,t,1.,0,hand=(('R',tuple(h2)),),maos={'R':'segurar'},pulso={'R':(tuple(dh/nh),(.1,-1,.1),max(.01,ap))})
        return tela(J_(mural(),static(va),tochas_m(t),put(folha_d(None,5.0,6.4,'#cfc2e0'),P-V(0,0,.12),R=rot('z',-2)),portal(P+V(0,0,.25),t*1.5,k,1.95,0) if k>.02 else risco([(P[0]+1.9*math.sin(a),P[1]+2.3*math.cos(a),P[2]) for a in np.linspace(0,6.3,24)],rampa(x,.1,tk-.1),'#3b2a86',.12),q,motes(t,int(60*k),tuple(P+V(0,0,2.5)),(8,9,5),4,'#a9b4ff',.07,1.3,2.2) if k>.05 else None),(-2.4+2.2*z,8.8,22-1.6*z),(.9,8.6,1),43,'quadro',[*LUZ_M,(P[0],P[1],4.5,.7*k,.7*k,2.0*k,11)],t=t,ext=20,cen=(0,8,2))
    if u<c5:   # "outro so respondeu"
        x=u-c4;z=sm(x/(c5-c4));k=rampa(x,.25,.6);pr=rampa(u,e('respondeu')+.28,e('respondeu')+.42);P=V(-1.6,12.4,.55);q,I_=aventureiro('mulher','mago',vive('mulher',t,head=(-2,0,9*k)),mixe(expr('serio',pal=.35),expr('ironico',pal=.4,sorr=.6),k),(1.3,0,6.2),-6,t,1.,0,hand=(('R',tuple(mix((-1.75,3.9,.5),(-2.75,6.0,1.1),k))),('L',tuple(mix((1.75,3.9,.5),(2.75,6.0,1.1),k)))),maos='aberta',pulso={'R':((-.9,.1,.5),(.1,1,.2),max(.01,k)),'L':((.9,.1,.5),(-.1,1,.2),max(.01,k))})
        return tela(J_(mural(),tochas_m(t),put(folha_d('varinha',3.6,4.4,'#ead9f2','#5f3d96'),P+V(0,0,3.*(1-pr)),s=1+.6*(1-pr),R=rot('z',7)) if pr>.02 else None,q),(1.0,8.6,24-1.8*z),(.4,8.6,2),43,'quadro',LUZ_M,t=t,ext=20,cen=(0,8,2))
    # e o ultimo liga tudo com barbante e se enrola
    x=u-c5;z=sm(x/(D-c5));tb=6*math.sin(t*8);o=V(.2,0,6);q,W=aventureiro('jovem','xama',vive('jovem',t,hips=(0,tb,tb),spine=(4,-tb,-tb*1.4),head=(-4,0,tb),thighL=(-16,0,3),shinL=(26,0,0)),expr('medo',ab=.25,ox=.12*math.sin(t*9)),tuple(o),0,t,1.,0,hand=(('R',(-1.55,4.4,1.1)),('L',(1.55,4.6,1.1))),maos='garra')
    m=M();n=130;P=[]
    for i in range(n): a=i*.42+t*1.5;y=1.9+4.4*(i/n);r=2.25+.30*math.sin(i*1.7)-.25*abs(y-4.5)/3;P.append(o+V(r*math.sin(a)+tb*.02*(y-2),y+.25*math.sin(i*.9),r*.92*math.cos(a)))
    for a,b in zip(P,P[1:]): d=b-a;box(m,(a+b)/2,(.10,np.linalg.norm(d)+.04,.10),'x',srgb('#d6242c'),align(V(0,1,0),d) if d[1]>-.95*np.linalg.norm(d) else I)
    return tela(J_(mural(),tochas_m(t),q,static(m),*[fio(P[i*25+9],V(xx,yy+1.4,.25),mole=.5) for i,(xx,yy,_,_) in enumerate(MUR[:5])],motes(t,40,(0,9,5),(14,14,8),4,'#e6b8ff',.08,1.4,2.2),brilhinho(V(-3.4,12.6,3),.6+.4*math.sin(t*12),(0,8,24),1.2,'#e6c8ff'),brilhinho(V(4.2,10.6,3),.6+.4*math.sin(t*12+2),(0,8,24),1.0,'#e6c8ff')),(-1.4+1.0*z,8.0,23.5-1.6*z),(0,7.9,2),43,'quadro',LUZ_M,t=t,ext=20,cen=(0,8,2))
# ---- 7 e 8. A MESA DE DESENHO: a sombra de quem fez, o papel e a maquete
MQ=V(2.1,4.28,0)
@unico
def atelie(mesa_=1,papel=1):
    m=M();r=don.rng;w=srgb('#6e4d38')
    for i in range(24): box(m,(-22+1.95*i,14,-9.3),(1.88,32,.4),'x',srgb('#8a6a50')*r.uniform(.80,1.08))
    box(m,(0,2.2,-9),(48,.5,.4),'x',w*.8);chao(m,-22,22,-9,24,'#6a4a36',2.0,9,.12)
    a=static(m);t_=tampo((2.3,0,0),10.2,9.2,4.2,'#7d5236');p=M();p.quad(V(-2.3,4.24,-3.9),V(6.9,4.24,-3.9),V(6.9,4.24,4.1),V(-2.3,4.24,4.1),srgb('#c2b088'),'x',v=.01);lathe(p,[(0,.5),(.08,.55),(.1,.3),(1.2,.10)],'x',srgb('#c08a3a'),(-1.5,4.25,-3.2),seg=8);return join(a,*((t_,static(p)) if mesa_ else ()),*[put(folha_d(n,2.4,3.0),(x,y,-9.05),R=rot('z',g)) for n,x,y,g in(*((('elevador',-9.5,14,5),('castelo',-7.0,17,-6)) if papel else ()),('moinho',11.3,10.3,-5))])
def vela_at(t): return fogo(V(-1.5,5.5,-3.2)+np.random.default_rng(3).normal(0,.04,(5,3)),t,.2,.7,1.4,2)
LUZ_A=[(-1.5,6.8,-2.4,.95,.50,.21,12),(-4,13,10,.95,.74,.54,18),(6,11,9,.52,.40,.30,15)]
def lapis_s(a,b,w=.32):
    """o lapis, tambem em sombra"""
    a,b=V(*a),V(*b);d=b-a;m=M();box(m,a+d*.42,(w,np.linalg.norm(d)*.84,.06),'x',srgb('#0a0c14'),align(V(0,1,0),d));q=static(m);n=V(-d[1],d[0],0);n/=np.linalg.norm(n);f=M();f.tri(a+d*.84+n*w/2,a+d*.84-n*w/2,b,srgb('#0a0c14'),'x');q=join(q,static(f));q[2][:]=.001;return q
def diretor(t,o,s=1.75,k=0.,hand=(-1.9,6.4,1.0),alvo=None,**a):
    """a sombra dele na parede, com o lapis na mao direita"""
    q,g=vulto(t,o,-8.95,s,vive('vulto',t,**a),hand=(('R',tuple(hand)),('L',(1.6,4.6,.9))),maos={'R':'pinca','L':'solta'});h=g(hand)+V(0,-.1*s,0);d=(V(*alvo)-h if alvo is not None else V(-1,1.2,0));d[2]=0;d/=np.linalg.norm(d);return join(q,lapis_s(h-d*.9*s*.5+V(0,0,.05),h+d*1.5*s*.62+V(0,0,.05),.17*s))
PENH=[(0,3.75),(.9,3.25),(2.2,2.90),(3.6,2.70),(4.5,2.62),(4.9,2.40),(4.78,2.10),(4.3,1.95)]
@unico
def _penhasco():
    r=don.rng;n=20;m=M();ix=[];g=[[cil(360*i/n+r.uniform(-4,4),y+(r.uniform(-.10,.10) if 0<k<7 else 0),q*r.uniform(.94,1.07)) for i in range(n)] for k,(y,q) in enumerate(PENH)];c1,c2=srgb('#8a6b56'),srgb('#6f7a48')
    for k in range(len(PENH)-1):
        for i in range(n): j=(i+1)%n;m.quad(g[k][i],g[k][j],g[k+1][j],g[k+1][i],(c2 if k==0 or (k==4 and r.random()<.7) else c1*(1+.05*k))*r.uniform(.8,1.14),'x',v=.06)
    return static(m)
def penhasco(k=1.,apaga_=None):
    """o penhasco com a cratera em cima. k: quanto ja cresceu do papel; apaga_(centros) diz o que ainda nao foi apagado"""
    if k<=.01: return None
    T,C,E=_penhasco();T=T*V(.25+.75*k,k,.25+.75*k)
    if apaga_ is not None: m=apaga_(T.mean(1));T,C,E=T[m],C[m],E[m]
    return T+MQ,C,E
def lago_m(t,r=2.05,y=4.62,o=None,fundo=False,n=56):
    """o laguinho de lava da maquete"""
    o=MQ if o is None else o;q=lava(t,V(*o)+V(0,y,0),r*1.02,n,(0,0),.85 if r<4 else 1.05,1.,lambda c:np.hypot(c[:,0]-o[0],c[:,2]-o[2])<r*(1+.03*np.sin(6*np.arctan2(c[:,0]-o[0],c[:,2]-o[2]))),1.0);q=(q[0]*V(1,1,1),q[1],q[2])
    if fundo: m=M();lathe(m,[(-.75,r*.55),(-.42,r*.90),(-.02,r*1.01)],'x',srgb('#9a3214'),V(*o)+V(0,y,0),seg=26,cap=(1,0),cols=[srgb('#6a2212'),srgb('#b8441a')]);f=static(m);f[2][:]=.34;w=np.random.default_rng(7).random((9,4));x=(t*(.5+.3*w[:,2])+w[:,3])%1;q=join(q,f,bolas(V(*o)+np.stack([(w[:,0]-.5)*1.5*r,y-.7-3.6*x*x,(w[:,1]-.5)*1.5*r],1),(.10+.10*w[:,2])*np.minimum(1,x*8)*(1-x),'#ff9a2c',1.6))
    return q
MM=V(.1,0,3.05)   # o moinho na maquete, encostado no penhasco
def moinho_m(t,k=1.): return put(moinho((0,0,0),t*30,0,.066*max(.01,k)),MQ+MM)
def elev_m(y,alav=22,toca=-9.,s=.118): return put(elev((0,0,0),alav,toca,0),MQ+V(.25,y,2.95-.10*(y-2.8)),s=s)
@unico
def _corte():
    """o corte na pedra por onde o elevador sobe"""
    m=M();P=lambda x,y,e=0:MQ+V(.25+x,y,3.42-.28*(y-2.2)+e);m.quad(P(-.62,2.5),P(.62,2.5),P(.62,4.95),P(-.62,4.95),srgb('#1c1118'),'x')
    for s in(-1,1): m.quad(P(s*.62,2.5,.02),P(s*.74,2.5,.05),P(s*.74,4.98,.05),P(s*.62,4.98,.02),srgb('#e8b46a'),'x')
    q=static(m);q[2][:]=.4;return q
def bate_palma(t,vel=1.,k=1.):
    a=abs(math.sin(t*9.5*vel));x=.20+.85*a;y=lambda s:(s*(x if k>=1 else mix(1.75,x,k)),mix(3.9,5.7,k),mix(.5,1.95,k));return dict(hand=(('R',y(-1)),('L',y(1))),maos='reta' if k>.5 else 'solta',pulso={'R':((.25,.9,.45),(1,-.1,0),max(.01,k)),'L':((-.25,.9,.45),(-1,-.1,0),max(.01,k))})
DA=V(-3.9,0,2.2)   # onde o Donecker fica no atelie
def na_mesa(p,yaw,P=(-2.15,4.52,3.0)):
    """a mao esquerda dele apoiada no tampo do atelie"""
    return no_tronco(p,P,DA,yaw)
def s_planalto(u,D,t):
    e=em_('planalto');c1=e('e')-.12;c2=e('a')-.12;c3=e('igual')-.13;c4=e('e',3)-.13
    if u<c1:   # ele pergunta para quem fez: so a sombra na parede
        z=sm(u/c1);k=rampa(u,e('perguntaram')-.12,e('perguntaram')+.2);q,W=dk(idle(t,head=(-10*k,8,0),spine=(-2*k,0,0)),None,(-3.3,0,6.4),158,t,hand=(('R',tuple(mix((-1.75,3.9,.5),(-1.9,8.55,.6),k))),),maos={'R':'um'},pulso={'R':((-.05,1,.05),(.3,0,1),max(.01,k))})
        return tela(J_(atelie(),vela_at(t),diretor(t,(3.4,1.2),1.75,head=(8*(1-k),18*k,0)),q),(-1.0+1.4*z,8.4,28.6-1.8*z),(.1,9.4,-6),46,'mesa_',LUZ_A,t=t,ext=26,cen=(0,7,0))
    if u<c2:   # a sombra explica desenhando na parede
        x=u-c1;L=c2-c1;z=x/L;S=1.75;k1,k2=rampa(x,.35,1.15),rampa(x,1.15,2.1);P1=[p for l in DES['moinho'] for p in l];pt=V(-6.7,16.2,-8.8)
        cl=[(-4.5,14.4),(-4.1,17.0),(-3.5,19.0),(-2.8,20.1),(-2.0,19.4),(-1.0,19.4),(-.3,20.1),(.3,19.0),(.8,16.8),(1.2,14.4)];ponta=V(*(poly([V(*p,0) for p in cl],k2) if k2>.01 else V(-6.7+1.5*math.sin(x*13),16.2+1.5*math.cos(x*11),0)));ponta[2]=-8.8;sx=mix(1.2,5.3,rampa(x,.95,1.35));hx=(ponta-V(sx,1.0,0))/1.75;hd=(max(-2.75,min(-.4,hx[0]+.25)),max(5.2,min(8.2,hx[1]-.9)),1.0);q,W=dk(idle(t,head=(-12,10,0)),None,(-4.2,0,8.6),160,t)
        return tela(J_(atelie(1,0),vela_at(t),diretor(t,(sx,1.0),1.75,0,hd,ponta,head=(-10,-20,0)),put(desenho_('moinho',S,k1,'#fff0cf',.17,.05,.75),pt) if k1>.02 else None,risco([(*p,-8.8) for p in cl],k2,'#fff0cf',.17,.05,.75),risco([(-2.7,19.75,-8.75),(-1.9,19.62,-8.75),(-1.1,19.75,-8.75),(-.4,19.62,-8.75)],rampa(x,2.05,2.3),'#ff9a3c',.26,.05,1.4),q),(-1.6+1.6*z,10.2,30-1.6*z),(-.3,12.6,-6),48,'mesa_',LUZ_A,t=t,ext=26,cen=(0,7,0))
    if u<c3:   # o desenho sai do papel
        x=u-c2;z=sm(x/(c3-c2));f=lambda a,d=.45:livre((x-a)/d)*(1+.18*math.sin(min(1,max(0,(x-a)/d))*math.pi));k1,k2=f(.02),f(e('planalto')-c2-.45,.7);k3=rampa(u,e('alto')-.10,e('alto')+.25);p=idle(t,head=(8-6*k2,20,0),spine=(4,8,0));q,W=dk(p,mixe(expr('curioso',altL=.25),expr('surpreso',ab=.1),k2),DA,28,t,hand=(('L',na_mesa(p,28)),),maos={'L':'aberta'},pulso={'L':((.1,-.05,1),(0,-1,0))});lu=(MQ[0],MQ[1]+6.6,3,2.0*k3,.8*k3,.2*k3,9)
        return tela(J_(atelie(),vela_at(t),q,moinho_m(t,k1),penhasco(k2),lago_m(t,2.05*k3) if k3>.05 else None,bolas(MQ+np.stack([3.9*np.sin(np.arange(12)*.52),.2+0*np.arange(12),3.9*np.cos(np.arange(12)*.52)],1),.5*max(0,1-abs(k2-.5)/.5),'#e2d3b0')),(.2+1.0*z,9.8+1.4*z,26.5-1.8*z),(-.9+.2*z,7.0+.2*z,0),43,'mesa_',[*LUZ_A,lu],t=t,ext=20,cen=(1,6,0),shake=.05*max(0,1-abs(k2-.5)/.5))
    if u<c4:   # de cima: o lago na cratera, com o castelo no meio
        x=u-c3;z=sm(x/(c4-c3));a=math.radians(-26+58*z);R_=11.5-3.2*z;return tela(J_(atelie(),vela_at(t),moinho_m(t),penhasco(),lago_m(t),put(castelo_(),MQ+V(0,4.45,-.2),20,.040),bafos(MQ+V(0,4.7,0),t,12,.22,2.6,2.4,2,.4,'#8a5a50'),motes(t,50,tuple(MQ+V(0,6,0)),(4.5,4,4.5),4,'#ff9a40',.035,1.,2.8)),MQ+V(R_*math.sin(a),11.2+1.2*z,R_*math.cos(a)),MQ+V(0,3.9,0),40,'mesa_',[*LUZ_A,(MQ[0],MQ[1]+6.4,.5,2.2,.85,.2,8)],t=t,ext=14,cen=tuple(MQ+V(0,2,0)))
    x=u-c4;toca=e('fazia')-c4;y=2.75+2.05*sm(x/toca);z=sm(x/(D-c4));kp=rampa(x,toca+.05,toca+.30);p=idle(t,head=(4-6*kp,16*(1-kp),0),spine=(3-5*kp,6*(1-kp),0));bp=bate_palma(t,1,kp)
    if kp<1: pa=bate_palma(t,1,1)['hand'][1][1];bp=dict(hand=(bp['hand'][0],('L',tuple(mix(na_mesa(p,28-16*kp),pa,kp)))),maos={'R':'reta' if kp>.5 else 'solta','L':('aberta','reta',kp)},pulso={'R':bp['pulso']['R'],'L':(tuple(mix((.1,-.05,1),(-.25,.9,.45),kp)),tuple(mix((0,-1,0),(-1,-.1,0),kp)))})
    q,W=dk(p,mixe(expr('curioso',altL=.2),expr('feliz',ab=.05),kp),DA,28-16*kp,t,**bp)
    return tela(J_(atelie(),vela_at(t),q,moinho_m(t),penhasco(),lago_m(t),put(castelo_(),MQ+V(0,4.45,-.4),20,.040),_corte(),elev_m(y,22 if x<toca else -22,x-toca),brilhinho(MQ+V(.6,y+.7,3.4),max(0,1-abs(x-toca-.1)/.22),(1,9,22),.9)),(.9+.3*z,9.6,29-1.6*z),(-.2,7.2,0),43,'mesa_',[*LUZ_A,(MQ[0],MQ[1]+6.4,3,1.9,.75,.2,8)],t=t,ext=20,cen=(1,6,0))
def s_lago_gigante(u,D,t):
    e=em_('lago-gigante');c1=e('o')-.12;c2=e('e',1)-.13;c3=e('pra')-.13;base=[atelie(),vela_at(t)]
    if u<c1:   # palmas; atras, a sombra coca a cabeca
        z=sm(u/c1);k=rampa(u,.25,.7);q,W=dk(idle(t,spine=(-2,0,0)),expr('feliz',ab=.05),DA,12,t,**bate_palma(t));s_=vulto(t,(4.9,2.4),-8.95,1.75,vive('vulto',t,head=(12*k,-8,10*k)),hand=(('R',tuple(mix((-1.75,3.9,.3),(-1.35,8.6,.2),k))),('L',(1.6,4.4,.9))),maos={'R':'garra'})[0]
        return tela(J_(*base,s_,q,moinho_m(t),penhasco(),lago_m(t),put(castelo_(),MQ+V(0,4.45,-.4),20,.040),_corte(),elev_m(4.8,-22)),(.2+.6*z,10.2,27.5-1.6*z),(-.1,9.2,-2),46,'mesa_',[*LUZ_A,(MQ[0],MQ[1]+6.4,3,1.9,.75,.2,8)],t=t,ext=22,cen=(1,6,0))
    if u<c2:   # o lago cresce, cresce, e passa da montanha
        x=u-c1;z=sm(x/(c2-c1));g=rampa(u,e('lago')-.02,e('demais')+.30);r=2.05+4.15*g+.12*math.sin(t*7)*g*(1-g)*4;pr=rampa(x,.5,1.5);q,W=dk(idle(t,spine=(-3-7*g,0,0),head=(-4,20,0)),mixe(expr('feliz',ab=.05),expr('surpreso',ab=.2),pr),DA+V(-1.7*g,0,.8*g),12+18*pr,t,**bate_palma(t*(1-.55*pr),1,1-.75*rampa(x,1.2,1.9)))
        return tela(J_(*base,q,moinho_m(t),penhasco(),lago_m(t,r,4.72+.5*g,None,True,70),put(castelo_(),MQ+V(0,4.6+.5*g,-.4),20,.040+.03*g),motes(t,int(70*g)+1,tuple(MQ+V(0,7,0)),(14,6,12),4,'#ff9a40',.06,1.6,2.8)),(.6+.6*z,10.4+1.6*z,28+4.5*z),(-.3+.2*z,7.9,0),45,'mesa_',[*LUZ_A,(MQ[0],MQ[1]+7.4,4,2.0,.75,.2,9+5*g),(MQ[0]-4,MQ[1]+3.2,4,1.2*g,.4*g,.1*g,9)],t=t,ext=24,cen=(1,6,0))
    LG=lambda s=0:[moinho_m(t),lago_m(t,6.2,5.22+s,None,True,64),put(castelo_(),MQ+V(0,5.55+s,-.4),20,.066)]
    if u<c3:   # a borracha apaga o penhasco
        x=u-c2;L=c3-c2;z=sm(x/L);k=rampa(x,.35,L-.55);n=4.;sw=math.sin(k*n*math.pi*2);bx=2.9*sw;by=4.3-4.6*k;P=MQ+V(bx,max(.35,by),3.6);en=1-rampa(x,.0,.35)+rampa(x,L-.45,L);P=P+V(5,3,6)*en
        ap=lambda c:(c[:,1]<by-.25+.35*np.sin(c[:,0]*2.+k*9)) if k<.995 else np.zeros(len(c),bool)
        m=M();box(m,(0,0,0),(1.7,.9,.8),'x',srgb('#e8a0a0'));box(m,(-.55,0,0),(.62,.94,.84),'x',srgb('#d9d3c8'));rr=np.random.default_rng(int(t*12));mi=bolas(P+rr.uniform(-1,1,(10,3))*V(1.4,1.2,.5)-V(0,.8,0),rr.uniform(.05,.14,10)*(0<k<1),'#d8b8ae')
        q,W=dk(idle(t,head=(2,24,0)),expr('triste',pal=.05,altL=.15,altR=.15,ab=.05),DA+V(-1.7,0,1.2),30,t);mao=mao_s(P+V(.55,.25,.75),(-.75,-.35,-.5),(-.25,-.1,-1),t,'segurar',1.7,comp=12)
        return tela(J_(*base,q,*LG(),penhasco(1.,ap),put(static(m),P,R=rot('z',18+10*sw)),mi,mao),(.8-.6*z,8.0,31-1.0*z),(-.3,7.5,0),45,'mesa_',[*LUZ_A,(MQ[0]-3,MQ[1]+3.4,5,1.5,.55,.14,12)],t=t,ext=24,cen=(1,6,0))
    # sobrou so o elevador, ligando um moinho a um lago no meio do nada
    x=u-c3;z=sm(x/(D-c3));to=e('elevador')-c3;su=2.7*rampa(x,-.1,.75);ye=3.0+2.5*sm((x-.1)/(to-.1));ol=rampa(x,to+.12,to+.32);q,W=dk(idle(t,head=(-4*(1-ol),30-40*ol,0)),mixe(expr('serio',altL=.2,pal=.2),expr('serio',pal=.45,altL=.24,sorr=-.6),ol),DA+V(-1.2,0,1.6),24,t)
    return tela(J_(*base,q,*LG(su),put(elev((0,0,0),22 if x<to else -22,x-to,14),MQ+V(.2,ye,2.6),s=.15),brilhinho(MQ+V(.8,ye+1.1,3.4),max(0,1-abs(x-to-.1)/.22),(1,9,22),1.3)),(.6-.4*z,8.4,30.5-2.6*z),(-.5+.2*z,8.4,0),45,'mesa_',[*LUZ_A,(MQ[0]-3,MQ[1]+3.4,5,1.5,.55,.14,12)],t=t,ext=22,cen=(1,6,0))
# ---- 9. O QUEBRA-CABECA
TEMAS=('mar','vila','floresta','neve','deserto','moinho','monte','lava','pantano','ruina','cinza','torre')
@unico
def _mini(k):
    """o que tem em cima de cada peca: um pedaco do mapa em miniatura, no plano y=0"""
    m=M();r=don.rng;n=TEMAS[k];sp=lambda x,z,h,w,c:spike(m,(x,0,z),(x+r.uniform(-.1,.1),h,z),w,'x',srgb(c),6,1)
    if n=='mar': [box(m,(-.9+.6*i,.05+.06*(i%2),.1*math.sin(i)),(.5,.12,2.4),'x',srgb('#5fa8c4')*(1+.12*(i%2))) for i in range(4)];box(m,(.3,.35,.2),(.9,.3,.4),'x',srgb('#7a4a30'));m.tri(V(.3,.5,.2),V(.3,1.5,.2),V(.95,.65,.2),srgb('#efe6d2'),'x')
    if n=='vila':
        for x,z,h in((-.7,-.6,.8),(.3,-.7,1.1),(-.2,.5,.7),(.9,.4,.9)): box(m,(x,h/2,z),(.62,h,.62),'x',srgb('#d9c7a4'));lathe(m,[(h,.58),(h+.55,.03)],'x',srgb('#a8503a'),(x,0,z),rot('y',45),seg=4)
    if n=='floresta':
        for i in range(9): x,z=r.uniform(-1.1,1.1,2);box(m,(x,.2,z),(.12,.4,.12),'x',srgb('#4a3426'));lathe(m,[(.35,.42),(1.35,.02)],'x',srgb('#3f7a48')*r.uniform(.8,1.2),(x,0,z),seg=6)
    if n=='neve': sp(-.5,-.3,1.7,.85,'#a9bccb');sp(.6,.2,1.25,.7,'#94aabc');sp(-.2,.8,.7,.5,'#a2b6c6')
    if n=='deserto': [lathe(m,[(0,.75),(.35,.5),(.5,.1)],'x',srgb('#e0b46a')*r.uniform(.9,1.1),(x,0,z),seg=8,sz=.6) for x,z in((-.6,-.5),(.5,.1),(-.3,.8))];box(m,(.7,.7,-.7),(.4,1.4,.4),'x',srgb('#b98a4e'))
    if n=='monte': sp(0,-.2,1.9,1.15,'#8a7260');sp(-.8,.6,1.0,.6,'#7a6452');sp(.85,.5,1.2,.6,'#957d68')
    if n=='pantano': [lathe(m,[(.02,.5),(.08,.42)],'x',srgb('#7f9a3a'),(x,0,z),seg=7) for x,z in((-.6,-.5),(.6,.4),(-.2,.8))];[sp(x,z,1.1,.12,'#4a3a2e') for x,z in((-.9,.2),(.3,-.7),(.9,-.3))]
    if n=='ruina': [lathe(m,[(0,.22),(h,.19)],'x',srgb('#b0a498'),(x,0,z),seg=7) for x,z,h in((-.8,-.6,1.4),(0,-.6,.8),(.8,-.6,1.5),(-.8,.6,.6),(.8,.6,1.0))];box(m,(-.4,1.5,-.6),(1.3,.2,.4),'x',srgb('#c4b8aa'),rot('z',-14))
    if n=='cinza': [box(m,(x,.45,z),(.42,.9,.16),'x',srgb('#8d8a94')*r.uniform(.8,1.1),rot('z',r.uniform(-12,12))) for x,z in((-.8,-.6),(0,-.7),(.8,-.5),(-.5,.4),(.5,.5))]
    if n=='torre': lathe(m,[(0,.6),(1.6,.45),(1.65,.6),(1.9,.6)],'x',srgb('#8a7f92'),seg=8);lathe(m,[(1.9,.62),(2.6,.02)],'x',srgb('#5a4a78'),seg=8)
    if n=='moinho': return put(moinho((0,0,0),25,0,.055),(0,0,-.1))
    if n=='lava': return join(put(lava(1.,(0,0,0),1.35,16,(0,0),.6,1.,None,1.),(0,.06,0)),put(castelo_f(8),(0,-.05,0),0,.042))
    return static(m)
CH=dict(mar='#4a93b4',vila='#9aa65e',floresta='#5d8a4c',neve='#93a7b4',deserto='#b98a48',moinho='#7f9348',monte='#8d7a5c',lava='#8a2a18',pantano='#66703a',ruina='#8f8a6c',cinza='#77747c',torre='#6f7a5a')
LP=3.0
@unico
def peca_mapa(k):
    """peca de quebra-cabeca com o mapa em cima: centro na origem, topo em y=0"""
    m=M();c=srgb(CH[TEMAS[k]]);h=LP/2;i,j=k%4,k//4;bo=srgb('#c9ab78');box(m,(0,-.24,0),(LP-.10,.48,LP-.10),'x',bo);m.quad(V(-h+.09,.012,-h+.09),V(-h+.09,.012,h-.09),V(h-.09,.012,h-.09),V(h-.09,.012,-h+.09),c,'x',v=.03);d=lambda p,cc,y,rr:lathe(m,[(-.46+y,rr),(y,rr),(y+.012,rr*.98)],'x',cc,p,seg=14)
    if i<3: d((h+.26,0,0),bo,.0,.46);lathe(m,[(.014,.40),(.02,.01)],'x',c,(h+.26,0,0),seg=14)
    if j<2: d((0,0,h+.26),bo,.0,.46);lathe(m,[(.014,.40),(.02,.01)],'x',c,(0,0,h+.26),seg=14)
    if i>0: lathe(m,[(.016,.44),(.02,.01)],'x',srgb('#4a3020'),(-h+.26,0,0),seg=14)
    if j>0: lathe(m,[(.016,.44),(.02,.01)],'x',srgb('#4a3020'),(0,0,-h+.26),seg=14)
    return join(static(m),_mini(k))
LUGAR=lambda k:V(-1.5*LP+LP*(k%4),4.74,-LP+LP*(k//4))
@unico
def mesa_qc(): return tampo((0,0,0),15.2,11.6,4.2,'#6e4630')
@unico
def martelo_():
    m=M();lathe(m,[(-1.0,.17),(2.5,.15)],'x',srgb('#a8794a'),seg=7);box(m,(0,2.7,0),(1.9,.85,.8),'x',srgb('#6a6570'));box(m,(1.02,2.7,0),(.3,1.0,.95),'x',srgb('#8d8a94'));return static(m)
def s_quebra_cabeca(u,D,t):
    e=em_('quebra-cabeca');c0=e('no')-.13;vi=e('repensar')-.10;c1=vi+.42;c2=e('com')-.13;c3=e('pegaram')-.13;pr=[(-9,15,5,1.0,.60,.29,18),(8,14,10,.82,.64,.47,18),(0,9,11,.40,.31,.23,14)]
    if u<c0:   # ele poe a ultima peca, todo contente
        z=sm(u/c0);k=rampa(u,.35,.80);h=mix((-1.3,6.0,2.0),(-1.05,5.05,2.15),k);q,W=dk(idle(t,spine=(16,0,0),head=(8-6*k,0,0)),mixe(expr('determinado',tor=.4),expr('feliz',ab=.0),rampa(u,.75,.95)),(1.0,0,-7.3),0,t,hand=(('R',tuple(h)),('L',(1.6,4.8,1.5))),maos={'R':'pinca'},pulso={'R':((.1,-1,.35),(.2,.1,-1))});p5=LUGAR(1)+V(0,2.1*(1-k),0)
        return tela(J_(atelie(0),mesa_qc(),q,*[put(peca_mapa(i),LUGAR(i)) for i in range(12) if i!=1],put(peca_mapa(1),p5,R=rot('x',-10*(1-k)))),(-2.6+1.6*z,14.6,21.5-1.2*z),(0,6.0,-1.4),46,'mesa_',pr,t=t,ext=22,cen=(0,5,0))
    if u<c2:   # a mao de sombra vira a mesa
        ti=lambda s:s if s<c1 else c1+(s-c1)*.30;x=ti(u)-vi;g=58*livre(x/.5) if x>0 else 0;pg=rampa(u,c0+.05,vi-.08);pv=V(7.6,0,0);R=rot('z',-g);Q=lambda q:((q[0]-pv)@R.T+pv,q[1],q[2]);r=np.random.default_rng(5);L=[]
        for i in range(12):
            p=LUGAR(i);y=x-.10-.012*(i%4)
            if y<=0: L.append(Q(put(peca_mapa(i),p)));continue
            v=V((i%4-1.2)*2.2+r.uniform(-2,2),r.uniform(13,21),(i//4-1)*3.2+r.uniform(1.,6.));w=r.uniform(-190,190,3);pos=(p-pv)@rot('z',-min(g,30)).T+pv+v*y-V(0,17*y*y,0);L.append(put(peca_mapa(i),pos,R=eul(*(w*y))))
        b=rampa(x,.0,.25);q,W=dk(pm(idle(t,spine=(12,0,0),head=(6,-16,0)),idle(t,bob=-.4,spine=(-16,0,0),head=(-6,0,0),thighL=(-34,0,8),shinL=(40,0,0),thighR=(16,0,-8),shinR=(20,0,0)),b),mixe(expr('curioso',altL=.3,ox=-.12),expr('medo',ab=.42),b),(1.0-.6*b,0,-7.3-.9*b),0,t,wind=.3+.7*b,hand=(('R',tuple(mix((-1.6,4.8,1.5),(-2.6,7.6,1.2),b))),('L',tuple(mix((1.6,4.8,1.5),(2.6,7.6,1.2),b)))),maos=('solta','aberta',b));ed=V(-7.5,3.9,2.8);P=mix(V(-15,1.5,9),ed,pg);P=(P-pv)@R.T+pv if x>0 else P;ho=rot('z',-g*.6);z=sm((u-c0)/(c2-c0))
        return tela(J_(atelie(0),Q(mesa_qc()),q,*L,mao_s(P,ho@V(1,.25,-.25),ho@V(.1,1,.1),t,('aberta','segurar',pg),2.5,comp=11)),(-1.0+.8*z,12.5-1.5*z,25.5+1.2*z),(0,8.4+1.6*z,-1),48,'mesa_',pr,t=t,ext=26,cen=(0,7,0),shake=.30*max(0,1-abs(x-.08)/.2))
    if u<c3:   # o relogio dispara
        x=u-c2;z=sm(x/(c3-c2));mi=360*(x*2.2+1.6*x*x);tr=.05*math.sin(t*50);rl=join(relogio(4.6),ponteiros(mi/12+200,mi,4.6));ps=[put(peca_mapa(i),V(-10+((x*17+j*6.4)%22),5.6+1.1*math.sin(x*9+j*2),1.5+.8*j),R=eul(62,8*math.sin(t*8+j),0)) for j,i in enumerate((1,8,3))];hs=[mao_s(V(-10+((x*17+j*6.4)%22),5.0+1.1*math.sin(x*9+j*2)-.6,1.9+.8*j),(0,1,-.15),(0,0,-1),t,'segurar',1.7,comp=9) for j in range(3)]
        return tela(J_(atelie(0),put(rl,(tr,13.2,-8.2)),*ps,*hs),(.8-1.2*z,9.2,18.5-1.4*z),(0,10.4,-6),50,'mesa_',[(-6,15,3,1.4,.85,.42,18),(6,10,9,1.0,.75,.55,18)],t=t,ext=22,cen=(0,8,0),shake=.05)
    # encaixa tudo correndo; o moinho e a lava, no martelo
    x=u-c3;F=((8,0),(9,3),(2,5),(10,8),(0,2),(3,10),(1,7),(11,11),(4,9),(6,4));L=[];ms=[];T0=.10;dt=.155;hit=[e('foram')-c3+.02,e('foram')-c3+.44,e('foram')-c3+.86];z=sm(x/(D-c3))
    L.append(put(peca_mapa(5),LUGAR(6)-V(LP,0,0)+V(0,0,0)))   # o moinho ja esta la
    for n,(k,s) in enumerate(F):
        if s in(5,6): s=1 if s==5 else 3
        y=x-T0-n*dt
        if y<0: continue
        w=livre(y/.13);p=LUGAR(s)+V(0,.10*(n%3)+4*(1-w),2.5*(1-w));L.append(put(peca_mapa(k),p,R=rot('y',(7 if n%2 else -6)+(90 if n in(3,6) else 0))@rot('x',(n%3-1)*3.)))
        if y<.30: d=1 if p[0]>0 else -1;a=V(p[0]+.3*d,p[1]+1.6+5*max(0,y-.16)*8*.35,p[2]+.9);ms.append(mao_s(a,(-.70*d,-.55,-.55),(0,-.7,-.9),t,'aberta',1.55,lado=-d,comp=14))
    kh=sum(rampa(x,h-.02,h+.03) for h in hit)/3;ent=rampa(x,1.0,1.3);p7=LUGAR(6)+V(.25-.16*kh,.95-.62*kh+4*(1-ent),.1);R7=rot('y',-9)@rot('z',13-8*kh);L.append(put(peca_mapa(7),p7,R=R7) if ent>.02 else None)
    hx=min(((x-h) for h in hit),key=abs);nx=[h-x for h in hit if h>=x-.02];ba=1-min(1,abs(hx)/.17) if hx<0 else max(0,1-hx/.16);am=rampa(x,1.25,1.5)
    if am>0:   # o martelo, na mao de sombra que entra pela direita
        ei=V(-.80,-.34+1.05*(1-ba),-.42);ei/=np.linalg.norm(ei);ph=p7+V(2.45,2.55+.5*(1-ba),1.15)+V(6,3,3)*(1-am);pn=np.cross(ei,V(0,0,1));pn/=np.linalg.norm(pn);ms+=[put(martelo_(),ph,R=align(V(0,1,0),ei)@rot('y',0),s=1.1),mao_s(ph-V(-.15,0,-.1),(-.45,-.15,-.9),(-.1,-1,.1),t,'punho',1.6,comp=14)]
    q,W=dk(idle(t,spine=(8,0,0),head=(10+4*ba,-4,0)),expr('dor' if ba>.75 and x>hit[0]-.05 else 'medo',ab=.2),(1.2,0,-7.4),0,t,hand=(('R',(-1.72,7.7,.95)),('L',(1.72,7.7,.95))),maos='aberta',pulso={'R':((.3,1,-.1),(1,0,-.3)),'L':((-.3,1,-.1),(-1,0,-.3))});hb=max(0,1-hx/.18) if hx>=0 and x>=hit[0] else 0
    return tela(J_(atelie(0),mesa_qc(),q,*L,*ms,burst(p7+V(-1.3,.4,0),hx,26,'#ffc070',3,9,.12,.4) if hx>=0 and x>=hit[0] else None),(-1.4+1.6*z,14.2-1.6*z,20-3.2*z),(.2+.6*z,6.0,-1.2+.4*z),46,'mesa_',pr,t=t,ext=22,cen=(0,5,0),shake=.30*hb)
# ---- 10. A VILA na beira do mar, com o buraco no meio
G.update(vila=dict(sun=(-.60,.42,.55),sunc=(1.0,.70,.42,.9),amb=((.15,.13,.12),(.27,.27,.32)),fog=((.78,.56,.36),.0030,(.30,.40,.54),.95),expo=1.10,bloom=.45),
 noite_l=dict(sun=(-.40,.70,.55),sunc=(.44,.48,.62,.6),amb=((.09,.075,.08),(.16,.15,.22)),fog=((.20,.13,.15),.0052,(.050,.055,.11),.95),expo=1.30,bloom=.6),
 corredor=dict(sun=(.25,.75,.60),sunc=(.46,.38,.36,.5),amb=((.075,.058,.055),(.145,.12,.14)),fog=((.045,.032,.034),.008,(.024,.018,.026),.9),expo=1.32,bloom=.55),
 fim=dict(sun=(.30,.34,-.80),sunc=(1.75,.98,.55,.8),amb=((.17,.14,.14),(.25,.23,.31)),fog=((.98,.60,.36),.0040,(.20,.17,.27),.95),expo=1.12,bloom=.6))
@unico
def casinha(k):
    """casa pequena de pedra, frente para +z, porta na origem"""
    m=M();r=don.rng;w,h,d=r.uniform(6,8.5),r.uniform(5.5,7.5),r.uniform(6,8);c=srgb(('#cdbb9c','#bda98c','#d8c8a8','#b39f88')[k%4]);te=srgb(('#a4553c','#8f4a38','#7a5a48','#a86a42')[(k*3)%4]);box(m,(0,h/2-.5,-d/2),(w,h+1,d),'x',c);H=h+w*.52
    for s in(-1,1):
        for j in range(3): a,b=j/3,(j+1.1)/3;f=lambda q,z:V(s*(w/2+.7)*(1-q),h-.35+(H-h+.35)*q,z);m.quad(f(a,.6),f(b,.6),f(b,-d-.6),f(a,-d-.6),te*r.uniform(.82,1.16),'x',v=.04)
    for z in(0,-d): m.tri(V(-w/2,h,z),V(w/2,h,z),V(0,H-.35,z),c*.92,'x')
    box(m,(0,2.1,.05),(2.3,4.2,.3),'x',srgb('#5a3a28'));box(m,(w*.28,H*.72,-d*.6),(1.2,4.2,1.2),'x',c*.8)
    for x in(-w*.32,w*.32): box(m,(x,h*.60,.05),(1.3,1.6,.25),'x',srgb('#3a2a24'));box(m,(x,h*.60,.12),(1.0,1.3,.25),'x',srgb('#ffc068'))
    return static(m)
def _lotes(n=104):
    r=np.random.default_rng(14);P=[]
    for _ in range(9000):
        if len(P)>=n: break
        a,d=r.uniform(0,6.283),16+98*r.random()**.7;p=V(d*math.sin(a)*1.1,0,d*math.cos(a)*.86)
        if p[2]>-47 and p[2]<74 and all(math.hypot(p[0]-q[0],p[2]-q[2])>10.2 for q in P): P.append(p)
    return P
LOTES=_lotes()
def vila(f=1.,t=0,treme=0.,furo_=True):
    """as casas em volta do buraco. f: quanto a vila ocupa (1 enorme, .4 cabe na tela)"""
    L=[]
    for i,p in enumerate(LOTES): y=treme*abs(math.sin(t*17+i*1.9))*1.6;g=(18+(math.hypot(p[0],p[2])-16)*f)/math.hypot(p[0],p[2]) if f<1 else 1;L.append(put(casinha(i%7),(p[0]*g,y,p[2]*g),math.degrees(math.atan2(-p[0],-p[2]))*.8+(i%5-2)*9+treme*7*math.sin(t*15+i),.42+.58*f))
    return join(*L)
@unico
def _costa():
    """o penhasco verde sobre o mar"""
    m=M();r=don.rng;g=srgb('#93a04e');n=26;B=lambda i:-58+6*math.sin(i*.55)+3.5*math.sin(i*1.3)
    for i in range(-n,n):
        for j in range(-10,22):
            x,z=i*8.,j*7.
            if z<B(i) or math.hypot(x+4,z+3.5)<16.5: continue
            m.quad(*[V(x+a,-.1+.35*math.sin((x+a)*.21+(z+c)*.17),z+c) for a,c in((0,0),(8,0),(8,7),(0,7))],g*r.uniform(.84,1.14),'x',v=.04)
        lathe(m,[(-46,7.5),(-16,6.6),(-1.2,6.0),(.15,4.8)],'x',srgb('#a08a72')*r.uniform(.8,1.12),(i*8.+4,0,B(i)+4),rot('y',r.uniform(0,60)),seg=6)
    lathe(m,[(-34,8.6),(-6,9.2),(.55,10.),(.8,12.2),(.05,13.4),(-.25,23.)],'x',srgb('#8f7f6c'),(0,0,0),seg=24,cap=(1,0),cols=[srgb('#0e0a10'),srgb('#4a3a34'),srgb('#b09c84'),srgb('#a08d78'),srgb('#93a04e')]);return static(m)
def mar(t): return put(lago(t*.8,-420,420,-460,-46,'#3c8aa8',None,44,44),(0,-30,0))
def barba(W,k,cor='#3a271f'):
    """a barba crescendo no queixo, por cima do cachecol. k 0..1"""
    if k<=.02: return None
    m=M();A,b=W['head'];c=srgb(cor)
    for f in range(3):
        n=9-2*f
        for i in range(n):
            x=(-1.0+2.0*i/(n-1))*(1-.16*f);y=6.98-.26*(1-x*x)-.08*f;z=float(don.fz(np.array([x]),np.array([y]))[0])-.04+.10*f;l=k*(3.1-1.5*abs(x))*(.88+.24*((i*7+f*3)%5)/4)*(1-.14*f);w=(.30+.12*k)*(1-.08*f);co=c*(.82+.36*((i+f)%3)/2);p=A@V(x,y+.12,z)+b;h=A@V(x*.86,y-.42*l,z+.10+.62*min(1,l*.6))+b;q=A@V(x*.40,y-l,z+.05+.80*min(1,l*.5))+b;d=h-p;L=np.linalg.norm(d);lathe(m,[(-.05,w*.85),(L*.55,w),(L+.05,w*.86)],'x',co,p,align(V(0,1,0),d/L),seg=6,cap=(1,1));spike(m,h,q,w*.92,'x',co*1.06,6,.7)
    for s in(-1,1): spike(m,A@V(s*.06,7.22,2.02)+b,A@V(s*(.42+.5*k),6.98-.35*k,1.92)+b,.12+.10*k,'x',c,5,.7)
    return static(m)
def s_vila(u,D,t):
    e=em_('vila');c1=e('era')-.12;c2=e('então')-.13;c3=e('e',4)-.12
    if u<c1:   # do alto: a vila enorme, o mar, o buraco no meio
        z=sm(u/c1);return tela(J_(_costa(),mar(t),vila(1.),passaro((-20+u*14,48,10),t,1,90,3.,'#f3efe6'),passaro((-28+u*14,52,4),t+.3,1,90,2.6,'#f3efe6'),nuvem((-60,40,-300),9,3,'#ffe2bc',.4),nuvem((80,58,-330),10,4,'#ffe2bc',.4)),(-26+30*z,46+14*z,84+8*z),(2,0,-34),52,'vila',(),t=t,ext=110,cen=(0,0,0))
    if u<c2:   # ele atravessa a vila, e a barba cresce
        x=u-c1;L=c2-c1;n=min(2,int(x/L*3));xx=x-n*L/3;zc=xx/(L/3);k=(.06,.45,.95)[n]+.10*zc;ph=t*(8.5,6.6,4.8)[n];q,W=dk(walk(ph,(1.,.8,.62)[n],spine=((5,12,22)[n],0,3*math.sin(ph)),head=((-4,-6,-12)[n],-22,0)),expr('neutro',ab=.05) if n==0 else expr('serio',pal=.45,sorr=-.5) if n==1 else expr('dor',pal=.6,ab=.2),(0,0,0),50,t,wind=.5);sh=-(n*70+x*13)
        cs=[put(casinha(i%7),(((i*13.5+sh*1.)%121)-60,0,-13-7*(i%3)),(i%5-2)*13) for i in range(9)];am=clima('vila','noite_l',(.0,.30,.62)[n])
        return tela(J_(static(_grama()),*cs,q,barba(W,k),bafos((-2.2,0,-1),t,6,.18,1.1,1.6,2,.9,'#cbb48e')),(3.4,(5.6,6.2,6.8)[n],(19.5,18.5,16.8)[n]),(.2,(5.9,6.2,6.5)[n],0),44,am,[(6,11,10,.7,.52,.34,16)],t=t,ext=40,cen=(0,5,0))
    if u<c3:   # duas maos de sombra apertam a vila como massa
        x=u-c2;L=c3-c2;z=sm(x/L);k=rampa(x,.06,.56)*.86+.14*rampa(x,.62,L-.22);sq=(.5-.5*math.cos(min(1,max(0,(x-.50)/(L-.72)))*math.pi*6))*(x>.50);w=112-82*k-5.5*sq;f=min(1,max(.05,(w-25)/84));H=lambda s:mao_s(V(s*w,11,8),(-.10*s,-.30,-.95),(-s,-.05,-.12),t,'aberta',15.,lado=-s,comp=16)
        P=np.stack([np.cos(np.arange(20)*.314)*w*.9,2+0*np.arange(20),np.sin(np.arange(20)*.314)*(20+40*f)],1);q=dk(idle(t),'medo',(6,0,15),10,t)[0]
        return tela(J_(_costa(),mar(t),vila(f,t,.8*sq*(k<.99)),q,H(-1),H(1),bolas(P,(2.6*sq+2.2*(.1<k<.7))*(k<.99),'#cbb48e')),(0,106-16*z,130-20*z),(0,2,4),54,'vila',(),t=t,ext=110,cen=(0,0,0),shake=.25*sq*(k<.99))
    # o buraco vem arrastado ate os pes dele
    x=u-c3;z=sm(x/(D-c3));pa=e('perto')+.02-c3;k=rampa(x,.35,pa);zz=-31+30.2*k;hx=1.9;bu=max(0,x-pa);q0=rampa(bu,0,.12);w=math.sin(t*19)*q0;tr=.10*math.sin(t*31)*(0<k<1);do=V(-2.5+tr,0,3.8);p=pm(idle(t,head=(4,10*(1-k),0)),idle(t,bob=-.35,spine=(22+7*w,0,9*w),head=(4,0,-6*w),hips=(0,0,4*w),thighL=(-16,0,8),shinL=(26,0,0),thighR=(12,0,-8),shinR=(18,0,0)),q0)
    a=t*16;q,W=dk(p,mixe(expr('curioso',altL=.25),expr('medo',ab=.35),max(q0,rampa(k,.5,.9))),do,132,t,wind=.4+.6*q0,hand=(('R',tuple(mix((-1.75,3.9,.5),(-2.9,6.9+.9*math.sin(a),.9*math.cos(a)),q0))),('L',tuple(mix((1.75,3.9,.5),(2.9,6.9+.9*math.sin(a+2.4),.9*math.cos(a+2.4)),q0)))),maos=('solta','aberta',q0));gr=chao_furado(5.2,'#93a04e','#b09c84',22.,80.,6,False,1.);g=(gr[0]+V(hx,0,zz),gr[1],gr[2]);cs=[put(casinha(i%7),(xc,0,zc_),yw) for i,(xc,zc_,yw) in enumerate(((-13,-19,28),(13.5,-15,-32),(-4,-46,5),(8,-50,-8),(-24,-34,30),(24,-38,-28)))]
    vi=1-rampa(x,.0,.3)+rampa(x,pa+.04,pa+.28);hd=mao_s(V(hx+4.7,1.1,zz+2.9)+V(15,4,3)*vi,(-.74,-.55,-.20),(-.40,-.65,.60),t,'segurar',3.0,lado=-1,comp=13) if vi<.98 else None
    pe=M();z0=zz+33;rg=don.rng
    if z0<24: [pe.quad(V(xa,-.05,za),V(xa,-.05,min(24,za+5)),V(xa+7,-.05,min(24,za+5)),V(xa+7,-.05,za),srgb('#93a04e')*(.92+.16*((i*3+j*5)%4)/3),'x') for i,xa in enumerate(range(-28,28,7)) for j,za in enumerate(np.arange(z0,24,5))]
    return tela(J_(g,static(pe) if z0<24 else None,*cs,q,hd,bafos((hx,0,zz+6),t,12,.55*(0<k<1)+.01,2.,7,2,.9,'#cbb48e'),nuvem((-26,40,-120),4,3,'#ffe2bc',.3)),(4.6-1.2*z,16.2+.6*z,25.5-1.0*z),(.9,3.8,-3.4),50,'vila',[(5,12,12,.7,.5,.32,15)],t=t,ext=40,cen=(0,4,-2),shake=.06*(0<k<1)+.10*math.exp(-8*bu)*(bu>0))
def _grama():
    m=ground('#8f9550',90,26,7,.22,9);return m
# ---- 11. O DESENHO DA BARRAGEM
@unico
def _barragem():
    """a barragem de pedra, cortada na frente: o muro curvo com contrafortes, no plano xy, 8 x 6"""
    m=M();r=don.rng;c=srgb('#8f8478')
    for l in range(7):
        for i in range(9): x0=-3.9+.87*i+(.43 if l%2 else 0);x1=min(3.95,x0+.82);y=-2.9+.62*l;z=.45+.42*(1-((x0+x1)/7.8)**2);m.quad(V(x0,y,z),V(x1,y,z),V(x1,y+.58,z),V(x0,y+.58,z),c*r.uniform(.78,1.14),'x',v=.03)
    for x in(-2.7,-.9,.9,2.7): box(m,(x,-1.2,1.05),(.5,3.9,.75),'x',c*1.08,tap=(1,.35))
    box(m,(0,1.52,.62),(8.1,.34,1.1),'x',c*1.25);[box(m,(-3.6+.9*i,1.85,1.05),(.42,.36,.24),'x',c*1.15) for i in range(9)]
    for x,h in((-3.3,3.4),(3.3,3.0)): spike(m,(x,1.6,-.1),(x*1.12,1.6+h,-.1),1.5,'x',srgb('#6a5648'),6,.4)
    return static(m)
def painel(t,vaza=0.,amassa=0.,fita=0,poeira_=0.,w=9.6,h=8.2,seed=1):
    """o desenho: papel com a barragem cheia de lava em relevo. vaza: segundos desde que a lava transborda; amassa 0..1; fita: remendos"""
    r=np.random.default_rng(seed);n,k=13,11;X,Y=np.meshgrid(np.linspace(-w/2,w/2,n),np.linspace(-h/2,h/2,k));J=r.uniform(-1,1,(k,n,3));Z=amassa*.42*J[...,2];X=X+amassa*.20*J[...,0]*(np.abs(X)>w/2-.1);Y=Y+amassa*.24*J[...,1]*(np.abs(Y)>h/2-.1);P=np.stack([X,Y,Z],-1);a,b,c,d=P[:-1,:-1],P[:-1,1:],P[1:,1:],P[1:,:-1];T=np.concatenate([np.stack([a,b,c],2).reshape(-1,3,3),np.stack([a,c,d],2).reshape(-1,3,3)]);C=np.tile(srgb('#d9c79c'),(len(T),1))*(1-.30*amassa*r.random((len(T),1)));L=[(T,C,np.zeros(len(T)))]
    la=lava(t,(0,0,0),4.0,26,(0,0),.9,1.,None,1.);la=((la[0]*V(.95,1,.30))@rot('x',62).T+V(0,1.75,.22),la[1],la[2]);L+=[put(_barragem(),(0,-.3,.10)),la]
    if fita:
        m=M()
        for x,y,g in((-3.4,2.6,40),(3.2,-2.4,-30),(3.6,2.8,-48),(-3.0,-3.0,20),(.4,3.5,6)): box(m,(x,y,.62 if abs(x)>1 else .3),(2.2,.62,.05),'x',srgb('#f0e6c8'),rot('z',g))
        L.append(static(m))
    return J_(*L)
def rolo_s(o,l=7.,R=I): m=M();lathe(m,[(-l/2,.55),(l/2,.55)],'x',srgb('#d9c79c'),(0,0,0),rot('z',90),seg=10);lathe(m,[(-l/2-.02,.36),(l/2+.02,.36)],'x',srgb('#ff8a2c'),(0,0,0),rot('z',90),seg=10);box(m,(0,0,0),(.5,1.2,1.2),'x',srgb('#8f2f28'));return put(static(m),o,R=R)
@unico
def corredor(k=0):
    """parede com o vao da porta no meio (6.2 x 12.4), em z=0"""
    m=M();cor=('#7b6a5c','#6b7078','#7d6350')[k];blocos(m,-24,24,-1,34,0,cor,3+k,(-3.2,3.2,-1,12.6),(1.9,2.6),(3,5));w=srgb(('#5b3c28','#3f3a44','#6b4630')[k])
    for s in(-1,1): box(m,(s*3.6,6.2,.35),(.95,13.2,1.1),'x',w*1.3)
    box(m,(0,13.0,.35),(8.6,1.2,1.3),'x',w*1.5);[box(m,c,s_,'x',srgb('#2a2024')) for c,s_ in(((-13.9,16,-1.5),(21,36,.3)),((13.9,16,-1.5),(21,36,.3)),((0,23.5,-1.5),(8,21,.3)))];chao(m,-24,24,-10,26,('#6f5d50','#5d5f68','#6e5442')[k],2.6,4+k,.13);return static(m)
@unico
def porta_(k=0):
    """folha de porta grande, dobradica em x=0, 6 x 12.4"""
    m=M();r=don.rng;w=srgb(('#8a5a38','#5f6a78','#94503a')[k])
    for i in range(5): box(m,(.62+1.2*i,6.2,0),(1.14,12.3,.42),'x',w*r.uniform(.82,1.14))
    for y in(2.2,6.2,10.4): box(m,(3.05,y,.26),(5.9,.6,.14),'x',srgb('#4a454e'));[lathe(m,[(0,.17),(.12,.08)],'x',srgb('#8d8a94'),(.6+1.2*i,y,.33),rot('x',90),seg=6) for i in range(5)]
    lathe(m,[(-.10,.62),(.10,.62)],'x',srgb('#c08a3a'),(5.0,5.2,.42),rot('x',90),seg=12);lathe(m,[(-.12,.40),(.12,.40)],'x',w*.5,(5.0,5.2,.42),rot('x',90),seg=12)
    if k==0: lathe(m,[(.0,1.1),(.2,.8)],'x',srgb('#b8322a'),(3.05,8.4,.25),rot('x',90),seg=6)
    if k==1: box(m,(3.05,8.4,.36),(1.7,1.7,.2),'x',srgb('#c9ced8'),rot('z',45))
    if k==2: spike(m,(3.05,7.5,.4),(3.05,9.6,.4),.9,'x',srgb('#e8b23c'),4,.3)
    return static(m)
def porta(k,ab,treme=0.): return join(put(porta_(k),(-3.05,0,.1),ab+treme))
def artista(t,o,yaw,hand=None,maos=None,pulso=None,face='neutro',**a):
    """quem desenhou: so sombra, sem rosto: tudo da mesma cor"""
    q,I_=povo.morador('vulto',vive('vulto',t,**a),face,tuple(o),yaw,t,hand=hand,maos=maos,pulso=pulso);return (q[0],np.tile(srgb('#0f0b14'),(len(q[0]),1)),np.where(q[2]<.01,q[2],0)),I_
def s_desenho(u,D,t):
    e=em_('desenho');c1=e('era')-.13;c2=e('o',2)-.13;c3=e('cada')-.22;c4=e('imagina')-.13;c5=e('dessa')-.12;c6=e('e',4)-.13;c7=e('você')-.13;c8=e('se',2)-.15;c9=e('ela')-.02
    if u<c1:   # a sombra passa com o desenho enrolado; a ponta brilha
        z=u/c1;o=V(-6.0+7.2*z,0,3.4);ph=t*8.6;q,I_=artista(t,o,74,(('R',(-.95,4.9,1.6)),('L',(1.0,5.3,1.6))),'segurar',**{k:v for k,v in walk(ph,.85).items() if k not in('armL','armR','foreL','foreR')});c=o+V(1.5,5.1,.5)
        return tela(J_(corredor(0),porta(0,0),q,rolo_s(c+V(0,.5,0),7.,rot('y',74-90)@rot('z',14)),fogo(V(-9,15.4,1.2)+np.random.default_rng(3).normal(0,.15,(9,3)),t,.6,1.7,1.5,2),motes(t,26,tuple(c+V(3,1.6,0)),(4,4,4),4,'#ff9a40',.07,1.6,2.8)),(1.8-1.2*z,7.0,23.5),(-1.6+2.4*z,6.8,1),44,'corredor',[(-8,15,7,1.3,.75,.34,18),(*(c+V(4,1.4,1.5)),1.6,.62,.15,9),(5,10,12,.55,.42,.32,15)],t=t,ext=24,cen=(0,6,2))
    if u<c2:   # o desenho aberto: uma barragem cheia de lava; e o po de quem ficou guardado
        x=u-c1;z=sm(x/(c2-c1));op=livre(x/.45);v=e('nunca')-c1;po=rampa(x,v-.1,v+.5);q=painel(t);q=(q[0]*V(op,1,1),q[1],q[2]);m=M();[lathe(m,[(-4.3,.42),(4.3,.42)],'x',srgb('#c9b58a'),(s*4.85*op,0,.1),seg=9) for s in(-1,1)];r=np.random.default_rng(9);P=np.stack([r.uniform(-5,5,30),4.6-9*((r.random(30)+x*.35)%1),r.uniform(1,2.4,30)],1)
        te=M()
        if po>.02:   # teia de aranha no canto
            f=lambda a,j:V(-4.7,4.2,1.0)+V(math.cos(math.radians(-4-20*a)),math.sin(math.radians(-4-20*a)),0)*.80*j*po
            for a in range(5): p0,p1=f(a,0),f(a,4.3);d=p1-p0;box(te,(p0+p1)/2,(.05,np.linalg.norm(d),.03),'x',srgb('#e8e4dc'),align(V(0,1,0),d))
            for j in range(1,5):
                for a in range(4): d=f(a+1,j)-f(a,j);box(te,(f(a,j)+f(a+1,j))/2,(.045,np.linalg.norm(d),.03),'x',srgb('#e8e4dc'),align(V(0,1,0),d))
        g=lambda q_:put(q_,(0,8.6,2.2),R=rot('z',1.2*math.sin(t*1.4)));k=1-.40*po;hs=[mao_s(V(s*5.0*op,6.6,3.0),(-.86*s,.30,-.42),(-s*.35,.05,-.75),t,'segurar',1.6,lado=s,comp=20) for s in(-1,1)]
        return tela(J_(corredor(1),porta(1,0),g(q),g(static(m)),g(static(te)) if po>.02 else None,*hs,bolas(P+V(0,8.6,2.2),.11*po,'#b9ada0') if po>.05 else None,motes(t,40,(0,10,4),(10,8,4),4,'#ff9a40',.06,1.6,2.8)),(-2.6+3.2*z,8.4+.6*z,30.5-3.0*z),(0,8.0,2),44,'corredor',[(-7,14,11,.80*k,.58*k,.36*k,18),(0,10.4,6.4,.85*k,.32*k,.08*k,9),(7,10,13,.5*k,.40*k,.30*k,16)],t=t,ext=20,cen=(0,8,2))
    if u<c5:   # porta depois de porta, visto da sala dos chefes: o mesmo desenho, cada vez pior
        n=0 if u<c3 else 1 if u<c4 else 2;x=u-(c2,c3,c4)[n];L=(c3-c2,c4-c3,c5-c4)[n];z=sm(x/L);fe=L-.36 if n<2 else 99;bt=x-fe;ba=math.exp(-8*bt) if bt>0 else 0
        if n<2:
            ab=98*rampa(x,.05,.30)*(1-rampa(x,fe-.09,fe));el=livre((x-.18)/.4) if x>.18 else 0;o=V(0,0,-2.5);h=4.7+1.15*el;dz=1.30+.35*el;S=.40;yw=0;hd=(-3+3*math.sin(t*7),0,0);sp=(3,0,0);eye,at=(4.4-1.2*z,8.4,23.5-1.4*z),(.1,7.0,0)
        else:
            po=e('agora')-c4;b=math.sin(max(0,x-po)*15)*math.exp(-1.6*max(0,x-po))*(x>po);ab=66*rampa(x,.12,.50);el=rampa(x,.45,.85);o=V(1.5,0,-2.6+1.7*el);h=5.6+.25*b;dz=1.55;S=.31;yw=-4;hd=(-2,0,9+5*b);sp=(5,0,0);eye,at=(5.2-1.6*z,8.0,22-2.6*z),(.5,7.0,0)
        q,I_=artista(t,o,yw,(('R',(-4.75*S,h-.1,dz)),('L',(4.75*S,h-.1,dz))),'segurar',head=hd,spine=sp);pn=put(painel(t,0,(.10,.95,.70)[n],n==2,0,seed=2+n),o+rot('y',yw)@V(0,h+.2,dz+.35),yw+2.5*math.sin(t*5),S) if n<2 else put(painel(t,0,.70,1,0,seed=4),o+rot('y',yw)@V(0,h+.2,dz+.35),R=rot('y',yw)@rot('z',7*b),s=S);lz=min(1,ab/25)
        return tela(J_(corredor(n),porta(n,-ab,1.5*ba*math.sin(t*60)),slab((0,6,-9.5),(22,18,.2),'#ffd694',.02+1.05*lz),*((q,pn) if ab>1 else ()),bolas(np.stack([3.5*np.sin(np.arange(26)*2.4),12.7-(1.6+1.2*np.sin(np.arange(26)*1.7))*bt*2.2-.4*np.sin(np.arange(26)*2.),1.4+.5*np.cos(np.arange(26)*1.3)],1),(.16+.10*np.sin(np.arange(26)*3.1))*ba**.5,'#a5978a') if ba>.05 else None),eye,at,46,'corredor',[(-8,15,10,.95,.62,.34,18),(0,7,-4.5,1.5*lz,1.1*lz,.55*lz,11),(7,9,14,.70,.53,.40,17)],t=t,ext=24,cen=(0,6,3),shake=.30*ba)
    if u<c6:   # desta vez a porta abre inteira, e a lava sai do papel
        x=u-c5;L=c6-c5;z=sm(x/L);ab=104*livre((x-.05)/.42) if x>.05 else 0;v=max(0,x-(e('serviu')-c5)+.12);k=sm(v/.75);o=V(0,0,-2.4);q,I_=artista(t,o,0,(('R',(-2.1,5.8,1.5)),('L',(2.1,5.8,1.5))),'segurar',head=(-9*rampa(v,0,.3),0,0))
        g=min(1,v/.4);return tela(J_(corredor(2),porta(2,-ab),slab((0,6,-9.5),(22,18,.2),'#ffd694',.02+1.05*min(1,ab/25)),*((q,put(painel(t,0,.70*(1-g),1,seed=4),o+V(0,6.0,1.95),0,.46)) if ab>1 else ()),cortina(t,k,6.5,-.2),motes(t,int(20+120*g),(0,8,7),(12,14,12),4,'#ffa040',.09,4.5,2.8)),(3.4-2.6*z,8.6,24.5+1.5*z),(0,6.2,1),46,'corredor',[(-7,14,11,.9,.62,.36,18),(0,5,5.5,.4+1.6*g,.2+.6*g,.15,13),(0,3,12,1.5*g,.52*g,.14*g,14)],t=t,ext=24,cen=(0,6,3),shake=.16*g*(1-.5*z))
    if u<c7:   # a sombra dele, satisfeita, vendo a lava cair
        x=u-c6;z=sm(x/(c7-c6));k=rampa(x,.1,.5);s_=vulto(t,(2.5,.6),.32,1.42,vive('vulto',t,head=(-7*k,0,4*math.sin(t*2))),hand=(('R',(-1.35,4.45,.95)),('L',(1.35,4.45,.95))),maos='punho')[0];q,W=dk(idle(t,head=(-9,-20+28*rampa(x,.8,1.1),0)),mixe(expr('surpreso',ab=.05),expr('ironico',pal=.3),rampa(x,.8,1.1)),(-3.3,0,5.2),22,t);la=lava(t,(0,.12,0),16,46,(0,14),1.7,1.,lambda c:c[:,2]>8.4+.8*np.sin(c[:,0]*.9),1.2)
        return tela(J_(_parede_c(),s_,q,la,bolhas(t,[V(-2,.2,11.6),V(3,.2,11),V(.5,.2,13)],.6),motes(t,70,(0,6,12),(14,12,8),4,'#ffa040',.07,3.,2.8)),(1.0-1.0*z,7.4,28.5-1.6*z),(-.1,7.3,0),45,'corredor',[(-3,2.4,14,1.25,.46,.12,17),(4,2.4,13,1.05,.40,.11,16),(-6,13,12,.55,.42,.32,18)],t=t,ext=22,cen=(0,6,4))
    if u<c8 or u>=c9:   # ele no vale, olhando a lava la no alto
        x=u-c7 if u<c8 else u-c9;f=u>=c9
        if not f:
            z=sm(x/(c8-c7));q,W=dk(idle(t,spine=(-9,0,0),head=(-24,0,0)),None,(-1.6,0,18),176,t,wind=.4)
            return tela(J_(_vale(),q,ceu_lava(t),moinho((9,0,-26),t*20,0,1.0,-10),gas(t,60,90,3,2.,2.8,(0,0,-20),20)),(-3.6+1.6*z,1.7,35-1.5*z),(1.2,21+2.5*z,0),60,'noite_l',[(0,32,-14,2.0,.75,.2,34),(-4,8,28,.62,.40,.28,14)],t=t,ext=60,cen=(0,14,4))
        z=sm(x/(D-c9));k=rampa(x,.02,.26);q,W=dk(idle(t,spine=(-3,0,0),head=(-13+9*k,0,-9*k)),mixe(expr('curioso',altL=.3,oy=.12),expr('curioso',altL=.34,angR=.42,pal=.10,tor=.6),k),(.2,0,16),4,t,wind=.4,hand=(('R',(-1.72,8.35,.45)),),maos={'R':'apontar'},pulso={'R':((.55,.80,.1),(.8,-.5,.1))})
        return tela(J_(_vale(),q,ceu_lava(t,14),gas(t,60,90,3,2.,2.8,(0,0,-20),20)),(1.6-1.*z,4.8,33.5-1.4*z),(.1,8.6,14),43,'noite_l',[(2,22,20,1.5,.6,.2,20),(-4,8,27,.72,.52,.38,14)],t=t,ext=40,cen=(0,8,12))
    # de la de cima: a lava em volta e ele pequenininho no fundo
    x=u-c8;z=sm(x/(c9-c8));q,W=dk(idle(t,spine=(-12,0,0),head=(-34,0,0)),expr('curioso',altL=.3,ab=.1),(0,0,0),0,t,wind=.4,hand=(('R',(-1.72,8.2,.45)),),maos={'R':'apontar'});r=5.0+.3*math.sin(t*2);la=lava(t,(0,24,0),30,110,(0,0),2.2,1.,lambda c:np.hypot(c[:,0],c[:,2]/1.35)>r+.55*np.sin(5*np.arctan2(c[:,0],c[:,2])+t*.6),1.0);pg=np.random.default_rng(5).random((8,3));y=(t*.7+pg[:,2])%1
    return tela(J_(_vale(),q,la,bolas(np.stack([(r-.4)*np.sin(pg[:,0]*6.28),23.6-22*y*y,(r-.4)*1.35*np.cos(pg[:,0]*6.28)],1),.34*(1-y),'#ff9a2c',1.6),gas(t,30,46,3,1.2,2.4,(0,0,0),9)),(2.2-1.8*z,49-3*z,7.5-2*z),(0,3,.6),46,'noite_l',[(0,20,8,1.7,.70,.22,22),(0,16,-8,1.3,.5,.16,20)],t=t,ext=30,cen=(0,10,0))
@unico
def _parede_c():
    m=M();blocos(m,-24,24,-1,34,0,'#8a7666',9,None,(1.9,2.6),(3,5));w=srgb('#5b3c28');box(m,(0,20.4,.4),(48,1.1,1.2),'x',w*1.3);chao(m,-24,24,0,14,'#6e5442',2.6,6,.13);return static(m)
def ceu_lava(t,alt=30.):
    """o lago de lava parado no ar, visto de baixo, pingando"""
    r=17.;la=lava(t,(0,alt,-10),r*1.05,60,(0,0),4.2,1.,lambda c:np.hypot(c[:,0],c[:,2]+10)<r*(1+.05*np.sin(6*np.arctan2(c[:,0],c[:,2]+10))),1.0);m=M();lathe(m,[(alt+.2,r*1.0),(alt+1.6,r*1.06),(alt+2.4,r*.9)],'x',srgb('#4a1c16'),(0,0,-10),seg=26,cap=(0,1));g=np.random.default_rng(8).random((14,4));y=(t*(.35+.25*g[:,3])+g[:,2])%1;return join(la,static(m),bolas(np.stack([(g[:,0]-.5)*24,alt-.4-alt*y*y,-10+(g[:,1]-.5)*20],1),(.30+.35*g[:,3])*np.minimum(1,y*8)*(1-.6*y),'#ff9a2c',1.6))
G['vila'].update(sun=(-.55,.50,.62),sunc=(1.25,.88,.52,.8),amb=((.17,.15,.13),(.32,.33,.38)),fog=((.95,.70,.46),.0012,(.42,.55,.70),.9))
def cortina(t,k,y0=6.4,z0=-.4):
    """a lava que sai do papel, cai e corre pelo chao para a camera. k 0..1"""
    if k<.02: return None
    U,S=np.meshgrid(np.linspace(-1,1,52),np.linspace(0,1,84)*k);s=S*3;q=s<1.3;X=U*(1.9+.7*s+np.where(q,0,(s-1.3)*5.5));Y=np.where(q,y0-(y0-.16)*(np.minimum(s,1.3)/1.3)**1.7,.16);Z=np.where(q,z0+1.6*s/1.3,z0+1.6+(s-1.3)*11.5);f=s*3.2-t*4.2;X=X+.22*np.sin(f*1.3+U*3)*(.3+s*.4);Y=Y+.10*np.sin(X*1.7+f*1.1)+.12*np.sin(X*.7-f*.8);Z=Z+.20*np.cos(U*6+f)*(q)+.8*np.sin(U*5+t*2)*(~q)*(S/k)
    P=np.stack([X,Y,Z],-1);a,b,c,d=P[:-1,:-1],P[:-1,1:],P[1:,1:],P[1:,:-1];T=np.concatenate([np.stack([a,b,c],2).reshape(-1,3,3),np.stack([a,c,d],2).reshape(-1,3,3)]);h=np.clip(.40+.34*np.sin(X*2.0+1.6*np.sin(f*.6))+.30*np.sin(f*1.5+X*1.2+1.3*np.sin(X*3.1)),0,1)[:-1,:-1].reshape(-1);h=np.concatenate([h,h])[:,None];A,B,C_=srgb('#7a1606'),srgb('#e8480c'),srgb('#ffc648');C=np.where(h<.5,A+(B-A)*h*2,B+(C_-B)*(h*2-1));return T,C,.42+1.0*h[:,0]
# ---- 12. A MEMORIA: a cena 'parado', com a estrada que se apaga
G.update(memoria=dict(sun=(.35,.55,.75),sunc=(.80,.72,.64,.6),amb=((.13,.12,.12),(.24,.23,.25)),fog=((.52,.47,.43),.0046,(.26,.25,.29),.92),expo=1.2,bloom=.45))
G_MEM=dict(G['memoria'])
def some(q,x,seed=1,dur=.75,vento=(3,5,1)):
    """a peca se desmancha em cinza, triangulo por triangulo. x: segundos desde que comecou a apagar"""
    if q is None or x<=0: return q
    if x>=dur+.35: return None
    n=len(q[0]);a=np.random.default_rng(seed).random((n,4));p=np.clip((x-a[:,0]*.35)/dur,0,1)[:,None];c=q[0].mean(1);d=(V(*vento)+(a[:,1:4]-.5)*4)*p**2;return (q[0]-c[:,None])*(1-p)[:,None]+(c+d)[:,None],q[1]*(1-.6*p)+srgb('#c9c0b8')*.6*p,q[2]*(1-p[:,0])
XE=lambda d:10*math.sin(d*.05)*min(1,d/25)   # a estrada, d passos atras dele
NE=20
@unico
def _trecho(i):
    m=M();r=don.rng
    for j in range(3):
        d0,d1=2+6.4*(i+j/3),2+6.4*(i+(j+1)/3);w=2.7;m.quad(V(XE(d0)-w,.10,-d0),V(XE(d0)+w,.10,-d0),V(XE(d1)+w,.10,-d1),V(XE(d1)-w,.10,-d1),srgb('#c2ab88')*r.uniform(.88,1.12),'x',v=.03)
        for s in(-1,1): rock(m,V(XE(d0)+s*(w+.5),.1,-d0),r.uniform(.35,.7),'#8a7f74')
    return static(m)
@unico
def _pegadas(i):
    m=M()
    for j in range(3): d=2.6+6.4*(i+j/3);s=1 if (i*3+j)%2 else -1;g=math.degrees(math.atan2(XE(d+1)-XE(d-1),-2))+180;R=rot('y',g);c=V(XE(d)+s*.62,.17,-d);box(m,c+R@V(0,0,.28),(.72,.06,.95),'x',srgb('#5a4a3c'),R);box(m,c+R@V(0,0,-.55),(.60,.06,.50),'x',srgb('#5a4a3c'),R)
    return static(m)
@unico
def _montanha():
    m=M();r=don.rng;C=[srgb(c) for c in('#6f655f','#665b57','#5a4d4b','#4c3f3e','#3d3030')];lathe(m,[(-3,66),(12,50),(30,34),(50,20),(66,11.5),(74,8.5),(70,6.5)],'x',C[0],(0,0,0),seg=13,cols=C+[srgb('#2e2222')],sz=.8)
    for i in range(11): a=r.uniform(-1.4,1.4);y=r.uniform(4,34);q=(66-y*1.05);spike(m,V(q*math.sin(a),y-9,q*.8*math.cos(a)),V(q*.86*math.sin(a),y+r.uniform(10,18),q*.68*math.cos(a)),r.uniform(6,11),'x',C[i%4],5,1)
    a=static(m);l=M();lathe(l,[(70.5,7.2),(71,.1)],'x',srgb('#ff7a1c'),(0,0,0),seg=13,sz=.8)
    for g,w,h in((-.35,1.5,34),(.25,1.1,26),(.75,1.3,20)):
        for j in range(7): y0,y1=73-h*j/7,73-h*(j+1)/7;f=lambda y,s:(lambda q:V((q+.5)*math.sin(g+.05*math.sin(y*.5)+s*w/q/1.4),y,(q+.5)*.8*math.cos(g+.05*math.sin(y*.5)+s*w/q/1.4)))(float(np.interp(y,[12,30,50,66,74],[50,34,20,11.5,8.5]))+.4);l.quad(f(y0,-1),f(y1,-1),f(y1,1),f(y0,1),srgb('#ff6a18'),'x',v=.05)
    b=static(l);b[2][:]=1.1;return join(a,b,put(castelo_(),(0,66,0),12,.34))
@unico
def _arvore_m(k=0):
    m=M();r=don.rng;c=srgb('#5a4a40');t1=V(r.uniform(-1,1),8,0);spike(m,(0,-.6,0),t1+V(0,5,0),.75,'x',c,6,1)
    for j in range(6): b=t1*(.45+.12*j);w=r.uniform(0,6.283);spike(m,b,b+V(math.sin(w)*3.6,2.4,math.cos(w)*3.6),.28,'x',c*1.1,4,1)
    return static(m)
@unico
def _chao_m():
    m=M();r=don.rng
    for i in range(-16,16):
        for j in range(-22,8): x,z=i*9.,j*9.;m.quad(V(x,.05,z),V(x,.05,z+9),V(x+9,.05,z+9),V(x+9,.05,z),srgb('#8d837a')*r.uniform(.90,1.08),'x',v=.03)
    return static(m)
COISAS=lambda t:[(put(casinha(1),(XE(20)+10,0,-20),-38),0),(put(_arvore_m(0),(XE(15)-8,0,-15)),1),(put(casinha(2),(XE(36)-11,0,-36),30),2),(put(_arvore_m(1),(XE(30)+9,0,-31),40,1.2),3),(moinho((XE(74)-20,0,-78),t*16,0,.75,14),4),(put(casinha(4),(XE(54)+12,0,-54),-30),5),(put(_arvore_m(2),(XE(48)-10,0,-46),90,1.3),6)]
class memoria(usa):
    """'parado' com a estrada ate a montanha, que se apaga atras dele junto com as pegadas"""
    def mira(s,g,dd,hh,des=(0,0,0)):
        k=sm(s.u/s.D);e0=V(1.5*k,1+3*k,12+17*k);p=float(np.linalg.norm(e0)/dd);a=float(hh-(5.2+e0[1]/p));s.giro,s.perto,s.alto,s.des=g,p,(a,a),V(*des)
    def __call__(s,u,D,t):
        s.u,s.D=u,D;w=lambda p,n=0:pecas._em('parado',p,n);C=[0,w('nesse')-.13,w('mundo')-.22,w('então')-.13,w('talvez',1)-.13,w('esqueceu')-.22,w('é',1)-.13,w('mas',1)-.13,D];s.n_=n=max(i for i in range(8) if u>=C[i]);s.C=C;z=(u-C[n])/(C[n+1]-C[n]);z=sm(z)*.5+z*.5
        s.mira(*((-9+3*z,17.5-1.5*z,3.6,(1.3,-.8,0)),(5-4*z,27-2*z,8.5,(0,-4.4,0)),(6-4*z,13.4-1.6*z,3.4,(-.3,-1.9,0)),(183-4*z,25-2*z,7.6,(-1.6,-4.4,0)),(176+4*z,29+3*z,14.5+2*z,(0,-7.4,0)),(184-4*z,24+3*z,11.5,(0,-6.0,0)),(9-3*z,21+1.5*z,6.0,(1.35,-1.0,0)),(3,30+9*z,9.0+2*z,(0,-2.6,0)))[n])
        k=sm((u-D*.35)/(D*.6));f=(1.2-.26*k)/(1.2-.72*k);e=lambda c:tuple(x*f for x in c);b=G_MEM;G['memoria'].update(sunc=(*e(b['sunc'][:3]),b['sunc'][3]),amb=tuple(e(c) for c in b['amb']),fog=(e(b['fog'][0]),b['fog'][1],e(b['fog'][2]),b['fog'][3]))
        return super().__call__(u,D,t)
def com_memoria(s,q,luzes):
    u,t,n,C=s.u,s.t,s.n_,s.C;w=lambda p,k=0:pecas._em('parado',p,k);costas=n in(3,4,5);L=[]
    ap=w('apagando')+.05;ma=w('falhando');L+=[some(c,u-ap-(0,.20,.42,.60,2.9,.86,1.02)[i],i+2) for c,i in COISAS(t)] if n<3 else []
    xm=(u-ma) if n<3 else (1-rampa(u,w('montanha')-.45,w('exista')+.25))*1.9 if n<5 else (u-C[5]-.05)*1.15 if n==5 else 9;mo=some(put(_montanha(),(4,0,-172)),xm,31,1.5,(16,26,6));L.append(mo)
    for i in range(NE):
        x=u-(C[5]+.30+(NE-1-i)/(NE-1)*(C[6]-C[5]-.75)) if n==5 else 9 if n>5 else -1;L.append(some(_trecho(i),x,i+50,.35,(1,4,0)));p=some(_pegadas(i),x+.05,i+80,.35,(1,4,0))
        if p is not None and n==4: a=u-(w('andado')-.75+i/(NE-1)*(w('lá')-w('andado')+.85));g=rampa(a,0,.12)*(.62+.6*math.exp(-3*max(0,a)));p=(p[0],p[1]*(1-min(1,g))+srgb('#ffb04a')*min(1,g),p[2]+g*.9)
        L.append(p)
    L=[c for c in L if c is not None and len(c[2])];W_=J_(*L) if L else None;W_=put(W_,(0,0,0),180) if costas and L else W_;fr=list(luzes)
    if not costas: L2=[elev((-5.6,0,-13),-22,9.,yaw=24)];fr+=[(-4,8,-6,.9,.62,.34,11)]
    else: L2=[]
    if n==7: L2=[elev((-5.6,0,-13),-22,u-s.D+.80,yaw=24)]
    if costas: fr+=[(0,9,-9,.55,.45,.36,14)]
    r=join(q,put(_chao_m(),(0,0,0),180 if costas else 0),*([W_] if L else []),*L2);d=s.des;return (r[0]+d,r[1],r[2]),[(l[0]+d[0],l[1]+d[1],l[2]+d[2],*l[3:]) for l in fr]
# ---- 13. O FIM DO MUNDO
@unico
def _catedral():
    m=M();r=don.rng;c=srgb('#8f8b98');box(m,(0,13,0),(17,28,34),'x',c)
    for s in(-1,1):
        for j in range(3): a,b=j/3,(j+1.1)/3;f=lambda q,z:V(s*9.4*(1-q),26.5+13*q,z);m.quad(f(a,17.6),f(b,17.6),f(b,-17.6),f(a,-17.6),srgb('#4d5566')*r.uniform(.85,1.15),'x',v=.04)
        box(m,(s*10.5,16,15),(6.5,34,7),'x',c*1.08);spike(m,(s*10.5,32.5,15),(s*10.5,60,15),4.6,'x',srgb('#4d5566'),6,.4)
        for z in(-12,-4,4): box(m,(s*11.5,8,z),(1.3,18,1.8),'x',c*.9,rot('z',s*9))
    m.tri(V(-9,26.5,17.2),V(9,26.5,17.2),V(0,39.5,17.2),c,'x');lathe(m,[(-.4,4.4),(.5,4.0)],'x',c*.6,(0,21,17.2),rot('x',90),seg=12);box(m,(0,5,17.2),(6,11,.8),'x',srgb('#3a3036'));a=static(m);l=M()
    for i in range(12): g=i*math.pi/6;l.tri(V(0,21,17.9),V(3.6*math.sin(g),21+3.6*math.cos(g),17.9),V(3.6*math.sin(g+.42),21+3.6*math.cos(g+.42),17.9),srgb(('#c8743a','#6a3428')[i%2]),'x')
    b=static(l);b[2][:]=.55;return join(a,b)
@unico
def _aqueduto():
    m=M();r=don.rng;c=srgb('#b39a78')
    for i in range(5):
        x=-32+16*i;box(m,(x,10,0),(4.4,24,5),'x',c*r.uniform(.85,1.1))
        if i==3: continue
        for j in range(7):
            if i<4: a=math.pi*(j+.5)/7;box(m,(x+8-6.6*math.cos(a),20+6.2*math.sin(a),0),(3.4,2.4,4.6),'x',c*r.uniform(.85,1.1),rot('z',90-math.degrees(a)))
        if i<4: box(m,(x+8,28.6,0),(16.2,3.4,5.6),'x',c*r.uniform(.9,1.1))
    return static(m)
@unico
def _templo():
    m=M();r=don.rng;c=srgb('#cbbfa8');box(m,(0,.5,0),(34,3,22),'x',c*.85)
    for i in range(6): h=(18,18,18,11,18,6)[i];lathe(m,[(0,2.1),(1,1.7),(h,1.45),(h+.8,2.1)],'x',c*r.uniform(.9,1.1),(-14+5.6*i,2,9),seg=9,cap=(0,1))
    box(m,(-5.6,21.8,9),(21,2.4,4.4),'x',c);m.tri(V(-16,23,11.2),V(5,23,11.2),V(-5.6,29,11.2),c*.94,'x');m.tri(V(5,23,6.8),V(-16,23,6.8),V(-5.6,29,6.8),c*.94,'x');return static(m)
@unico
def _domo():
    m=M();c=srgb('#7f9088');lathe(m,[(-4,11),(20,10.4),(21,11.6),(23,11.4)],'x',srgb('#a39a86'),(0,0,0),seg=14);lathe(m,[(23,10.6),(29,9.4),(34,6.4),(37,2.2),(41,.3)],'x',c,(0,0,0),seg=14)
    for i in range(7): a=i*.9;box(m,(10.6*math.sin(a),11,10.6*math.cos(a)),(2.2,8,1.),'x',srgb('#2c2a30'),rot('y',math.degrees(a)))
    return static(m)
RUI=[(lambda:put(castelo_(),(0,0,0),0,.95),(6,-6,-118),(4,-10,-13),0),(_catedral,(-27,-9,-92),(3,24,15),1),(_aqueduto,(26,-7,-84),(0,-20,-9),2),(_domo,(-6,-5,-78),(-6,0,-17),3),(_templo,(20,-3,-62),(5,-16,11),4),(lambda:_torre_f(44,6.0,1,3),(-42,-6,-112),(0,0,19),1),(lambda:_torre_f(38,5.0,0,4),(38,-6,-104),(6,0,-21),2),(lambda:_torre_f(30,4.6,2,5),(-20,-7,-60),(8,0,23),4),(lambda:put(casinha(2),(0,0,0),0,1.3),(4,-1.6,-50),(-8,20,16),5),(lambda:put(casinha(5),(0,0,0),0,1.3),(-9,-1.2,-47),(6,-24,-13),5),(lambda:_torre_f(24,3.6,1,6),(31,-5,-52),(0,0,-27),5)]
def ruinas(x=99.,L=RUI):
    """os reinos amontoados. x: segundos desde que comecam a sair da cinza"""
    Q=[]
    for f,o,a,k in L:
        g=livre((x-.26*k)/.7) if x<9 else 1
        if x-.26*k<=0: continue
        Q.append(put(f(),V(*o)-V(0,46*(1-g),0),R=eul(*a)))
    return J_(*Q) if Q else None
@unico
def _cinzas(): return static(ground('#a39a94',240,60,11,1.1,16))
@unico
def sol_apagado():
    m=M();lathe(m,[(0,15.6),(.4,.1)],'x',srgb('#241a1e'),(0,0,.8),rot('x',90),seg=30);a=static(m);l=M();lathe(l,[(0,18.4),(.2,15.2)],'x',srgb('#ffb072'),(0,0,.2),rot('x',90),seg=30);b=static(l);b[2][:]=3.2;h=M();lathe(h,[(0,24),(.1,18)],'x',srgb('#c8764a'),(0,0,0),rot('x',90),seg=30);c=static(h);c[2][:]=1.0;return join(a,b,c)
def neve_cinza(t,c,n=150,ext=(40,26,40),olho=None):
    """cinza caindo; nada a menos de 9 passos da camera (olho), que viraria um triangulo enorme"""
    T,C,E=motes(t,n,c,ext,6,'#d8d0ca',.085,-1.5,1.1,1.)
    if olho is None: return T,C,E
    k=np.linalg.norm(T.mean(1)-V(*olho),axis=1)>9;return T[k],C[k],E[k]
TO,TR,TS=V(0,-3.6,0),rot('z',-36),.8   # o moinho tombado
no_moinho=lambda P:V(*TO)+TS*(TR@V(*P))
def _toque(y=15.2):
    """o ponto da parede do moinho tombado que ele alcanca: a face mais para a frente em cima desse ponto"""
    o=no_moinho((0,y,RM(y)));T=TS*(_moinho_c()[0]@TR.T)+TO;a,b,c=T[:,0,:2],T[:,1,:2],T[:,2,:2];p=o[:2];X=lambda u,v:u[...,0]*v[...,1]-u[...,1]*v[...,0];d=X(b-a,c-a);d=np.where(abs(d)<1e-9,1e-9,d);w1=X(p-a,c-a)/d;w2=X(b-a,p-a)/d;k=(w1>=0)&(w2>=0)&(w1+w2<=1);z=T[:,0,2]+w1*(T[:,1,2]-T[:,0,2])+w2*(T[:,2,2]-T[:,0,2]);z=z[k&(z<o[2]+1.2)];o[2]=z.max() if len(z) else o[2];return o
TOQUE=_toque()   # onde ele encosta a mao
def tombado(t,o=(0,0,0)):
    """o moinho caido na cinza, com uma pa inteira ainda girando"""
    T,C,E=_moinho_c();h=V(0,29.6,6.9);a=20*(t-126.4)+62;p=lambda g,l,rg:put(pas((0,0,0),g,1,l,1.,0,rg),h);q=put(join((T,C,E),p(a,17.,.45),p(a+95,5.,.95),p(a+182,7.,.9),p(a+270,4.,.95)),TO,R=TR,s=TS);return q[0]+V(*o),q[1],q[2]
def s_fim(u,D,t):
    e=em_('fim-do-mundo');c1=e('os')-.13;c2=e('no',1)-.13;c3=e('o',1)-.15;c4=e('tombado')-.13;c5=e('mas')-.10;S=put(sol_apagado(),(10,50,-190))
    if u<c1:   # o mar de cinzas e o sol apagado
        z=sm(u/c1)*.5+.5*u/c1;q,W=dk(walk(t*6.2,.7,spine=(8,0,0),head=(-6,0,0)),None,(-1.5,0,15-4*z),180,t,wind=.8,back=.2)
        return tela(J_(_cinzas(),S,ruinas(9,RUI[:2]+RUI[5:7]),q,neve_cinza(t,(0,12,16),olho=(1.5,10,47))),(2.5-2*z,9.5+2*z,50-5*z),(0,17,-60),52,'fim',[(-6,9,24,.75,.56,.42,16)],t=t,ext=60,cen=(0,8,0))
    if u<c2:   # os reinos saem da cinza, um por cima do outro
        x=u-c1;z=sm(x/(c2-c1));r=np.random.default_rng(4);P=[];w=[]
        for f,o,a,k in RUI:
            y=x-.26*k
            if 0<y<1.4:
                for i in range(6): P.append(V(o[0]+r.uniform(-13,13),1+7*y,o[2]+14+r.uniform(-5,5)));w.append(5.2*math.sin(min(1,y/1.4)*math.pi)**.7)
        return tela(J_(_cinzas(),S,ruinas(x+.10),bolas(np.array(P),np.array(w),'#c4b6ac') if P else None,neve_cinza(t,(0,16,0),olho=(-24+30*z,13+7*z,26-6*z))),(-24+30*z,13+7*z,26-6*z),(2,19,-80),56,'fim',(),t=t,ext=110,cen=(0,10,-50),shake=.14*(x<2.4))
    if u<c3:   # ele anda entre as ruinas, e uma sombra comprida passa por cima dele
        x=u-c2;L=c3-c2;z=x/L;pa=e('ele')-c2;an=1-rampa(x,pa-.25,pa+.05);k=1-an;p=pm(walk(t*7,.8,spine=(7,0,0)),idle(t,spine=(-3,0,0),head=(-13,20,0)),k);q,W=dk(p,mixe(expr('serio',pal=.1),expr('surpreso',ab=.12),k),(-.6,0,-3+min(x,pa)*3.2),14,t,wind=.8,back=.2);so=math.exp(-((x-pa+.10)/.26)**2)+.6*math.exp(-((x-pa+1.15)/.26)**2)
        return tela(J_(_cinzas(),ruinas(9,RUI[2:5]+RUI[7:]),q,neve_cinza(t,(0,9,6),120,(18,16,18),(2.5,5,23))),(3.6-2.2*z,5.0,23.5-1.0*z),(.1,6.9,0),43,'fim',[(5,9,13,1.0*(1-.7*so),.74*(1-.7*so),.54*(1-.7*so),15)],t=t,ext=30,cen=(0,6,0),expo=1.12*(1-.32*so))
    if u<c4:   # O moinho! tombado, com uma pa ainda girando
        x=u-c3;z=sm(x/(c4-c3))*.6+.4*x/(c4-c3);q,W=dk(idle(t,head=(-14,0,0)),None,(-3.2,0,21),170,t,wind=.8,back=.2);ta=no_moinho((-6,20,5));fa=x-(e('quebrado')-c3)
        return tela(J_(_cinzas(),put(S,(-4,6,30)),tombado(t),ruinas(9,RUI[:3]+RUI[5:7]),q,bolas(np.stack([ta[0]+np.arange(5)*.8,ta[1]-13*fa*fa+np.arange(5)*.5,ta[2]+5+0*np.arange(5)],1),.42,'#8a6844') if 0<fa<1.1 else None,neve_cinza(t,(0,14,14),olho=(-9,7,62))),(-11+5*z,6.5+2*z,64-4*z),(9.0,14.5,0),50,'fim',[(-9,8,32,.8,.58,.42,17),(4,14,22,.7,.5,.36,26)],t=t,ext=48,cen=(4,8,4))
    hL=TOQUE+V(0,0,.12);do=V(TOQUE[0]+.75,0,TOQUE[2]+2.50);ap=rampa(u,c4+.05,c4+.50)
    if u<c5:   # a mao na madeira velha, como quem encontra um amigo
        x=u-c4;z=sm(x/(c5-c4));p=idle(t,spine=(6,0,0),head=(7*ap,14,0));h=mix((1.75,3.9,.5),no_tronco(p,hL,do,180),ap);q,W=dk(p,mixe(expr('surpreso',ab=.05),expr('sereno',pal=.35,sorr=.5),ap),do,180,t,wind=.7,back=.2,hand=(('L',tuple(h)),),maos={'L':('solta','aberta',ap)},pulso={'L':((0,1,.12),(0,0,1),max(.01,ap))})
        return tela(J_(_cinzas(),tombado(t),ruinas(9,RUI[3:5]),q,neve_cinza(t,(4,9,8),110,(16,14,14),(-6.7,7.4,8))),(-7.2+1.0*z,7.4,8.4-1.0*z),(6.6,7.4,5.7),42,'fim',[(0,9,11,1.15,.80,.52,14),(4,10,-4,.4,.3,.24,10)],t=t,ext=24,cen=(5,6,5))
    # ainda la: ele olha para cima, procurando a lava
    x=u-c5;z=sm(x/(D-c5));up=rampa(x,.02,.38);p=idle(t,spine=(6-10*up,0,0),head=(7-32*up,14+24*up,0));h=no_tronco(p,hL,do,180);q,W=dk(p,mixe(expr('sereno',pal=.35,sorr=.5),expr('triste',sorr=.35,pal=.02,ab=.05),up),do,180,t,wind=.7,back=.2,hand=(('L',tuple(h)),),maos={'L':'aberta'},pulso={'L':((0,1,.12),(0,0,1))})
    return tela(J_(_cinzas(),tombado(t),q,neve_cinza(t,(6,10,5),130,(14,16,14),(.3,20,2.2)),motes(t,5,(6.5,9,5),(4,6,3),3,'#ff8a30',.12,-1.2,2.6)),(.6-1.0*z,19.5+3.0*z,2.4-.6*z),(7.3,6.6,6.3),44,'fim',[(1,14,4,1.1,.78,.52,17)],t=t,ext=24,cen=(5,6,5))
# ---- 14. ERRO OU MEMORIA: emenda no gancho
def s_erro(u,D,t):
    e=em_('erro-ou-memoria');h=(e('erro')-.03,e('memória')-.03);c1=e('comenta')-.13;c2=e('ué')-.42;c3=e('como')-.10;si=e('ué')-.04;tt=u-D;Y=CHAO0;o=DE+V(0,Y,0)
    if tt>-1.02: return quadro_gancho(tt,t,mixe(expr('medo',ab=.28),expr('surpreso',ab=.30),rampa(tt,-.8,-.3)))
    fundo=J_(poco(Y,t),piso_poco_em(Y));lz=luz_poco(Y,t)
    if u<c2:   # as plaquinhas caem, uma de cada lado
        f=u>=c1;x=u-c1 if f else u;z=sm(x/((c2-c1) if f else c1));P=[]
        for i,(s,tx) in enumerate(((-1,'ERRO'),(1,'MEMÓRIA'))):
            y=u-h[i]+.16
            if y<=0: continue
            w=livre(y/.30);g=11*math.exp(-3.2*y)*math.cos(y*13)*s;br=max(0,1-abs(u-e(('erro','memória')[i],1)-.16)/.34) if f else 0;P.append(put(placa_m(tx,3.7,1.75,('#a8502e','#3f6a8a')[i],'#fbeed2',(1.05,.80)[i],1.5,.55*br),o+V(s*2.12,15.1+8*(1-w)+.25*br,-.2),R=rot('z',g),s=1+.05*br))
        ol=0 if f else 13*rampa(u,h[0]+.1,h[0]+.3)*(1-2*rampa(u,h[1]+.05,h[1]+.28));ap=rampa(x,.0,.22)*(1-rampa(x,1.35,1.6)) if f else 0
        q,W=dk(idle(t,spine=(4*ap,0,0),head=(-7*(ol!=0),-ol,0)),expr('confiante',altL=.2) if f else expr('curioso',altL=.26,altR=.05),o,0,t,hand=(('R',tuple(mix((-1.75,3.9,.5),(-1.15,6.55,2.35),ap))),('L',(1.75,3.9,.5))),maos={'R':('solta','apontar',ap)},pulso={'R':((.05,.05,1),(0,-1,.1),max(.01,ap))})
        eye=(o[0]+(-3.2+1.4*z if f else 1.4-1.6*z),Y+(7.6 if f else 8.6),o[2]+21.5-1.2*z)
        return tela(J_(fundo,q,*P),eye,(o[0],Y+8.5,o[2]),42,'poco',[*lz,(o[0]-3,Y+13,o[2]+8,.75,.52,.32,14)],t=t,ext=18,cen=(0,Y+6,0))
    if u<c3:   # abre a boca para responder, e o rosto fica vazio: esqueceu
        x=u-c2;z=sm(x/(c3-c2));va=rampa(x,.16,.24)*(1-rampa(u,si+.10,si+.22));vo=rampa(u,si+.10,si+.22);fc=mixe(mixe(expr('confiante',ab=.40),expr('vazio',ab=.22),rampa(x,.16,.24)),expr('medo',ab=.12,ox=.14),vo);q,W=dk(idle(t*.4+2,head=(-2,16*vo,5*vo)),fc,o,0,t,fala=False,hand=(('R',(-1.55,6.9,1.35)),),maos={'R':'um'},pulso={'R':((.05,1,.1),(0,-.1,1))});q=tint(q,'#8a878d',.62*va)
        return tela(J_(fundo,q),(o[0]+.5-.3*z,Y+8.2,o[2]+12.6-1.4*z),(o[0],Y+7.7,o[2]),40,'poco',[*lz,(o[0]-3,Y+12,o[2]+8,.75-.4*va,.52-.24*va,.32-.10*va,14)],t=t,ext=18,cen=(0,Y+6,0))
    # a camera abre: ele esta no elevador, e a alavanca se mexe sozinha
    k=rampa(u,c3,D-1.10);g=rampa(u,c3+.12,c3+.34)*(1-rampa(u,D-1.32,D-1.04));al=-22+44*rampa(u,c3+.34,c3+.58);q,W=don_sobe(tt,t,Y,expr('medo',ab=.22,ox=.14*g),0,(9*g,24*g,0),True);ge,ga,gf=cam_gancho(tt,Y);eye=mix(V(o[0]+.2,Y+8.2,o[2]+11.2),V(*ge),k);at=mix(V(o[0],Y+7.7,o[2]),V(*ga),k)
    return tela(J_(fundo,elev((0,Y,0),al,u-si),q),tuple(eye),tuple(at),40+(gf-40)*k,'poco',[*lz,*luz_sino((0,Y,0),u-si,.6)],t=t,ext=18,cen=(0,Y+6,0))

def s_falta(u,D,t): return tela(J_(piso_poco(),DN(idle(t),None,t=t)),(0,7,24),(0,6,0),42,'poco',[(3,9,9,1,.8,.6,14)],t=t)
SC={'subida':s_subida,'ceu-vazio':s_ceu_vazio,'moinho':s_moinho,'rei-de-ferro':s_rei_de_ferro,'equilibrio':s_equilibrio,**{c:s_falta for c in()},'vila':s_vila,'desenho':s_desenho,'mural':s_mural,'planalto':s_planalto,'lago-gigante':s_lago_gigante,'quebra-cabeca':s_quebra_cabeca,'parado':memoria('parado',com=com_memoria,clima='memoria'),'fim-do-mundo':s_fim,'erro-ou-memoria':s_erro}
EMO={'subida':'surpreso curioso serio serio','ceu-vazio':'serio ironico curioso surpreso ironico','moinho':'confiante determinado feliz surpreso ironico','rei-de-ferro':'surpreso curioso','equilibrio':'ironico ironico','mural':'bravo curioso ironico','planalto':'curioso confiante curioso feliz','lago-gigante':'feliz triste serio','quebra-cabeca':'determinado curioso medo','vila':'curioso serio surpreso','desenho':'curioso curioso serio curioso surpreso curioso','parado':'triste vazio','fim-do-mundo':'sereno curioso surpreso triste','erro-ou-memoria':'curioso confiante medo medo'}
CLARO,OURO_T,FOGO_T=(255,240,214),(255,206,92),(255,122,44)
def cabe(txt,s,larg=960): return min(s,s*larg*pecas.W/1080/max(1,CZ(s).getlength(txt)))
def titulos(a,name,u,D,t):
    if name=='subida' and CHEGA<=u<3.42:
        x=u-CHEGA;return np.clip(bate(a.astype(np.float32),'LAVA?!',290,cabe('LAVA?!',300,860),x,(255,196,72),1-rampa(u,3.26,3.41),.16,.15),0,255).astype(np.uint8)
    for c,tx,p0,p1,cor in(('moinho','DARK SOULS 2',('dark',0),('você',0),OURO_T),('fim-do-mundo','DARK SOULS 3',('dark',0),('os',0),CLARO)):
        if name==c:
            x,f=u-em(c,*p0)+.04,em(c,*p1)-.22
            if x>=0 and u<f: return np.clip(bate(a.astype(np.float32),tx,270,cabe(tx,190,900),x,cor,1-rampa(u,f-.18,f),.16,.12),0,255).astype(np.uint8)
    return a
CORTE=.35
# ---- som. O sininho toca toda vez que o elevador para
def _ev_subida(d):
    e=em_('subida');b=(e('pra')-.02,e('dentro')+.30)
    return [('3d/elevador_meio',0,.60,ESTOURA+.05),('whoosh',ESTOURA-.32,.50),('3d/arromba',ESTOURA-.02,.80),('impact',ESTOURA,.95),('3d/blocos',ESTOURA+.04,.50,.8),('3d/vento',ESTOURA+.12,.34,.75),('3d/batida',CHEGA-.02,.80),('3d/corrente',CHEGA,.42,.5),('3d/sininho',CHEGA+.05,.80),('3d/lava_ronca',CHEGA+.05,.42,d-CHEGA),('3d/apaga',3.05,.20,.9)]+[('3d/toc',h,.34) for h in(b[0],b[1],b[1]+.36)]
def _ev_ceu(d):
    e=em_('ceu-vazio');c1=e('você')-.14;c2=e('olha')-.14;c3=e('não')-.13;c4=e('vulcão')-.10;c5=e('nenhum')+.12;c6=e('não',1)-.12;c7=e('só')-.14
    return [('3d/lava_ronca',0,.36,c1),('3d/elevador',c1,.40,c2-c1),('3d/sininho',c2-.10,.55),('3d/vento',c2,.24,c3-c2),('whoosh',c3-.10,.30),('3d/sininho',c3+.02,.62),('3d/lava_ronca',c3,.40,c4-c3),('whoosh',c4-.10,.34),('3d/duvida',c4+.08,.26),('whoosh',c5-.10,.38),('3d/sininho',c5+.02,.70),('3d/lava_ronca',c5,.46,c6-c5),('3d/vento',c6,.28,d-c6)]+[('3d/bota_pisa',c6+.10+.30*i,.30) for i in range(4)]+[('3d/tique',c7+.24,.60),('3d/tique',c7+.66,.50),('3d/petalas_',c7+.40,.40,.4),('3d/plim',c7+.74,.20)]
def _ev_moinho(d):
    e=em_('moinho');c1=e('cruza')-.18;c2=e('sobe')-.08;c5=e('derrota')-.12;c6=e('acabou')-.13;c7=e('é',1)-.02;c8=e('aí')-.13;c9=e('subindo')-.15;h=e('chefe')+.14;b=e('elevador')-.02
    return [('3d/vento',0,.24,c1),('3d/rangido',.10,.42),('3d/tosse',c1+.12,.32),('3d/rangido',c1+.70,.22),('3d/corrida',c2,.42,c5-c2),('3d/passo_gigante',c5+.02,.48,1.0),('3d/arrasta',c5+.10,.34,h-c5),('whoosh',h-.26,.50),('blade',h,.80),('impact',h+.02,.75),('3d/golpe_luz',h,.36,.6),('3d/plim',c6+.12,.30),('3d/vento',c7,.40,c8-c7),('3d/rangido',c7+.20,.30),('3d/corrente',c8,.34,b-c8),('3d/batida',b-.02,.60),('3d/sininho',b+.02,.95),('3d/elevador',c9,.44,d-c9)]
def _ev_rei(d):
    e=em_('rei-de-ferro');c1=e('afundado')-.12;c2=e('o')-.10;c3=e('que')-.12;n=e('não')
    return [('3d/lava_ronca',0,.46,c1),('3d/sino_longe',.30,.30),('3d/lava_ronca',c1,.56,c2-c1),('3d/onda',c1+.10,.30,1.0)]+[('3d/batida',c2+.02+.115*i,.40+.03*i) for i in range(12)]+[('3d/ruir',c3+.02,.60,d-c3),('3d/pedra_cai',c3+.10,.50),('3d/onda',n-.05,.50,.9),('impact',n+.02,.60)]
def _ev_equilibrio(d):
    c=em('equilibrio','mas')-.13;return [('3d/rangido',.05,.46),('3d/vento',0,.22,c),('3d/rangido',c+.02,.60),('3d/pedra_cai',.70,.20)]
def _ev_mural(d):
    e=em_('mural');c1=e('virou')-.13;fl=c1+.52;c2=fl+.42;c3=e('um',1)-.13;p=e('portal');c4=e('outro')-.13;r=e('respondeu')+.36;c5=e('magia')-.12
    return [('3d/feira',0,.34,c1),('3d/papelada',.05,.28,1.2),('3d/tique',fl-.05,.70),('3d/golpe_luz',fl,.50,.6),('3d/batida',c2+.13,.95),('3d/papelada',c2+.13,.34,.6),('3d/feira',c2+.30,.24,c3-c2-.3),('3d/risca',c3+.10,.46,.7),('3d/golpe_luz',p-.06,.42,.8),('3d/plim',p,.40),('3d/pagina',r-.05,.80),('3d/fio_puxa',c5,.60,.8),('3d/plim',c5+.10,.44)]
def _ev_planalto(d):
    e=em_('planalto');c1=e('e')-.12;c2=e('a')-.12;pl=e('planalto')-.45;al=e('alto')-.08;c3=e('igual')-.13;c4=e('e',3)-.13;f=e('fazia')
    return [('3d/tique',e('perguntaram'),.24),('3d/risca_muitos',c1+.35,.40,.8),('3d/risca',c1+1.15,.44,.9),('3d/plim',c2+.04,.36),('3d/blocos',pl,.50,.7),('3d/passo_gigante',pl+.05,.34,.8),('3d/lava_ronca',al,.42,c4-al),('3d/onda',c3-.05,.26,.8),('3d/corrente',c4+.05,.36,f-c4),('3d/sininho',f+.02,.75)]
def _ev_lago(d):
    e=em_('lago-gigante');c1=e('o')-.12;c2=e('e',1)-.13;c3=e('pra')-.13;b=e('elevador')
    return [('3d/lava_ronca',c1,.52,c2-c1),('3d/onda',e('largo')-.30,.40,1.0),('3d/duvida',e('demais')+.05,.24),('3d/risca_muitos',c2+.35,.50,.9),('3d/pedra_cai',c2+.60,.22),('3d/risca_muitos',c2+1.25,.46,.9),('3d/petalas_',c2+1.70,.30,.7),('3d/vento',c3,.26,d-c3),('3d/corrente',c3+.10,.36,b-c3-.1),('3d/sininho',b+.02,.80)]
def _ev_quebra(d):
    e=em_('quebra-cabeca');vi=e('repensar')-.10;c2=e('com')-.13;c3=e('pegaram')-.13;h=[e('foram')+.02+.42*i for i in range(3)]
    return [('3d/toc',.80,.70),('whoosh',vi-.12,.45),('3d/tomba',vi,.75),('3d/blocos',vi+.10,.60,.9),('impact',vi+.02,.50),('3d/queda',vi+.42,.30,.7),('3d/catraca',c2,.26,c3-c2)]+[('3d/tique',c2+.11*i,.42) for i in range(int((c3-c2)/.11))]+[('3d/toc',c3+.23+.155*i,.40) for i in range(10)]+[x for i,q in enumerate(h) for x in(('3d/batida',q,.80),('3d/toc',q,.60))]+[('3d/pedra_cai',h[1],.26)]
def _ev_vila(d):
    e=em_('vila');c1=e('era')-.12;c2=e('então')-.13;c3=e('e',4)-.12;p=e('perto')+.02
    return [('3d/onda',0,.34,c1),('3d/vento',0,.20,c1)]+[('3d/bota_pisa',c1+.18+.36*i,.34) for i in range(6)]+[('3d/arrasta',c2+.06,.55,.7),('3d/blocos',c2+.20,.52,1.2),('3d/passo_gigante',c2+.52,.42,.9),('3d/arrasta',c3+.35,.66,p-c3-.35),('3d/pedra_cai',c3+.9,.30),('3d/passo_gigante',p-.02,.52,.5),('3d/bota_pisa',p+.10,.40)]
def _ev_desenho(d):
    e=em_('desenho');c1=e('era')-.13;c2=e('o',2)-.13;c3=e('cada')-.22;c4=e('imagina')-.13;c5=e('dessa')-.12;s_=e('serviu')-.12;c6=e('e',4)-.13;c7=e('você')-.13;c8=e('se',2)-.15;c9=e('ela')-.02
    return [('3d/bota_pisa',.20+.365*i,.36) for i in range(5)]+[('3d/pagina',c1+.02,.70),('3d/lava_ronca',c1+.2,.26,c2-c1-.2),('3d/sopro',e('nunca')-.10,.26,.7)]+[x for a,b in((c2,c3),(c3,c4)) for x in(('3d/porta',a+.03,.42,.35),('3d/papelada',a+.24,.24,.35),('3d/batida',b-.37,.95),('3d/toc',b-.36,.80))]+[('3d/porta',c4+.10,.42,.5),('3d/papelada',c4+.50,.26,.4),('3d/duvida',e('serve')+.10,.30),('3d/porta',c5+.02,.55,.45),('3d/onda',s_,.70,c6-s_),('3d/lava_ronca',s_,.75,c6-s_),('3d/apaga',s_+.1,.30,.8),('3d/lava_ronca',c6,.42,c7-c6),('3d/vento',c7,.26,c8-c7),('3d/lava_ronca',c8,.40,c9-c8),('3d/duvida',c9+.16,.30)]
def _ev_parado(d):
    w=em_('parado');a=w('apagando')+.05;f=w('falhando');q=w('esqueceu')-.22;r=w('é',1)-.13
    return [('3d/vento',0,.20,6.),('3d/vento',6.0,.18,6.),('3d/vento',12.0,.22,d-12.)]+[('3d/petalas_',a+x,.34,.7) for x in(0,.42,.86)]+[('3d/coracao',f-.02,.44),('3d/ruir',f+.02,.24,.6),('3d/petalas_',w('montanha')-.35,.30,.9)]+[('3d/pe_descalco',w('andado')-.10+.24*i,.26-.02*i) for i in range(6)]+[('3d/petalas_',q+.05+.30*i,.34,.6) for i in range(4)]+[('3d/sopro',r-.55,.30,.6),('3d/sininho',d-.78,.24)]
def _ev_fim(d):
    e=em_('fim-do-mundo');c1=e('os')-.13;c2=e('no',1)-.13;c3=e('o',1)-.15;c4=e('tombado')-.13;c5=e('mas')-.10;q=e('quebrado')
    return [('3d/vento',0,.30,6.),('3d/vento',6.,.26,d-6.)]+[('3d/bota_pisa',.30+.50*i,.22) for i in range(4)]+[('3d/passo_gigante',c1+.30+.26*i,.26,.7) for i in range(6)]+[('3d/pedra_cai',c1+1.0,.24)]+[('3d/bota_pisa',c2+.15+.42*i,.26) for i in range(4)]+[('3d/rangido',e('ele')-.55,.30),('3d/rangido',c3+.12,.56),('3d/pedra_cai',q+.80,.24),('3d/toc',c4+.48,.20),('3d/rangido',c5+.02,.34)]
def _ev_erro(d):
    e=em_('erro-ou-memoria');h1,h2=e('erro')-.03,e('memória')-.03;si=e('ué')-.04;c3=e('como')-.10
    return [x for h in(h1,h2) for x in(('whoosh',h-.24,.28),('3d/corrente',h-.10,.34,.5),('3d/toc',h,1.))]+[('3d/plim',e('erro',1),.18),('3d/plim',e('memória',1),.20),('3d/sininho',si,.95),('3d/toc',c3+.46,.80),('3d/catraca',c3+.34,.40,.3),('3d/corrente',d-1.10,.45,.4),('3d/elevador',d-1.02,.60)]
MOMENTO={
 'subida':dict(topo='o telhado arrebenta',um_1='o elevador para, e o sininho toca',por='corte: o rosto, com a aba soltando fumaça',ele='olha para a câmera',pra='corte: o primeiro tapinha na aba',dentro='os outros dois tapinhas'),
 'ceu-vazio':dict(em='olha para baixo, para as telhas',você='corte: desce de cara amarrada',olha='corte: procura a lava no céu',não='corte: sobe, e a lava está lá',vulcão='corte: desce, e só tem céu',nenhum='corte: sobe de novo, descabelado',não_1='corte: dá a volta inteira olhando o horizonte',só='corte: na escada, cutuca o céu',céu='o passarinho pousa na espada'),
 'moinho':dict(cruza='corte: atravessa o veneno tossindo',sobe='corte: corre escada acima',por='corte: outro andar',andar_1='corte: mais um andar',derrota='corte: a sombra do rabo',chefe='o golpe de espada',acabou='corte: abre os braços',é_1='corte: na varanda, no alto do moinho',aí='corte: o elevador desce atrás dele',elevador='o sininho toca, e ele vira',subindo='corte: sobe, desconfiado'),
 'rei-de-ferro':dict(afundado='corte: a lava lambe as torres',o='corte: o rei manda, e as torres caem do céu',que='corte: o chão racha',não='o castelo afunda'),
 'equilibrio':dict(mas='corte: ele segura o moinho com as costas'),
 'mural':dict(virou='corte: a foto do elevador',maiores='corte: o cartaz bate na parede',um_1='corte: o velho risca um círculo',portal='o portal se abre',outro='corte: a maga abre as mãos',respondeu='a varinha cai no papel',magia='corte: enrolado no barbante'),
 'planalto':dict(perguntaram='levanta o dedo',e='corte: a sombra desenha na parede',a='corte: o moinho aparece na mesa',planalto='a montanha cresce',alto='a cratera acende',igual='corte: o lago visto de cima',e_3='corte: o elevador sobe por dentro',fazia='o sininho toca, e ele bate palmas'),
 'lago-gigante':dict(o='corte: a câmera abre para o lago',lago='o lago começa a crescer',largo='a onda de lava',demais='o lago passa da montanha',e_1='corte: a borracha apaga a montanha',pra='corte: o lago sobe sozinho',elevador='o sininho toca, e ele olha para a câmera'),
 'quebra-cabeca':dict(no='corte: a mesa inteira, com o mapa pronto',repensar='a mão vira a mesa',com='corte: o relógio dispara',pegaram='corte: as peças voltam fora do lugar',foram='a primeira martelada'),
 'vila':dict(era='corte: anda, e a barba cresce',então='corte: as mãos apertam a vila',e_4='corte: a mão arrasta o buraco',perto='o buraco para nos pés dele'),
 'desenho':dict(era='corte: o desenho se abre',nunca='poeira e teia de aranha no desenho',o_2='corte: a primeira porta',cada='corte: a segunda porta',imagina='corte: a terceira porta',agora='o desenho balança',serve='ele espera a resposta',dessa='corte: a última porta',serviu='a lava sai do papel',e_4='corte: os dois lado a lado',você='corte: a lava no alto',se_2='corte: ele visto de cima',ela='corte: coça a cabeça'),
 'fim-do-mundo':dict(três='DARK SOULS 3 no alto',os='corte: os reinos saem das cinzas',no_1='corte: ele anda nas cinzas',ele='para e olha para cima',o_1='corte: o moinho tombado',quebrado='pedaços caem da pá',tombado='corte: encosta a mão na parede',mas='corte: procura a lava no céu'),
 'erro-ou-memoria':dict(erro='cai a placa ERRO',memória='cai a placa MEMÓRIA',comenta='aponta para a câmera',erro_1='a placa ERRO acende',memória_1='a placa MEMÓRIA acende',ué='o rosto fica vazio, e o sininho toca',como='a câmera abre: ele está no elevador',nesse='a alavanca se mexe sozinha',elevador='o elevador dispara'),
}
EV={'subida':_ev_subida,'ceu-vazio':_ev_ceu,'moinho':_ev_moinho,'rei-de-ferro':_ev_rei,'equilibrio':_ev_equilibrio,'mural':_ev_mural,'planalto':_ev_planalto,'lago-gigante':_ev_lago,'quebra-cabeca':_ev_quebra,'vila':_ev_vila,'desenho':_ev_desenho,'parado':_ev_parado,'fim-do-mundo':_ev_fim,'erro-ou-memoria':_ev_erro}
def curvas(S,tot):
    """a trilha cai em cada sininho e some quando ele esquece; da montanha ate as ruinas, so o piano; volta com o moinho"""
    a=lambda c,*k:S[c][0]+em(c,*k);f=lambda c:S[c][0];z=lambda c:sum(S[c])
    tr=[(0,.42),(ESTOURA-.2,.44),(ESTOURA,.60),(CHEGA-.10,.50),(CHEGA+.03,.05),(3.3,.12),(z('subida'),.20),(f('ceu-vazio')+.5,.20),(a('ceu-vazio','olha'),.14),(a('ceu-vazio','vulcão'),.26),(a('ceu-vazio','não',1),.20),(a('ceu-vazio','só')-.1,.08),(z('ceu-vazio')-.1,.08)]
    tr+=[(f('moinho')+.45,.26),(a('moinho','cruza'),.24),(a('moinho','sobe')-.1,.34),(a('moinho','derrota'),.40),(a('moinho','chefe')+.2,.40),(a('moinho','acabou')-.1,.14),(a('moinho','é',1),.32),(a('moinho','aí')-.15,.28),(a('moinho','elevador')-.10,.14),(a('moinho','elevador')+.02,.03),(a('moinho','subindo')-.1,.05),(z('moinho'),.20)]
    tr+=[(f('rei-de-ferro')+.5,.30),(a('rei-de-ferro','rei'),.38),(a('rei-de-ferro','que')-.05,.34),(z('rei-de-ferro')-.05,.12),(f('equilibrio')+.3,.12),(z('equilibrio')-.1,.14),(f('mural')+.2,.30),(a('mural','um',1),.20),(a('mural','magia')-.1,.18),(a('mural','magia')+.1,.32),(z('mural')-.05,.16)]
    tr+=[(f('planalto')+.4,.16),(a('planalto','a'),.18),(a('planalto','alto')+.1,.32),(a('planalto','igual'),.32),(a('planalto','fazia')-.1,.16),(a('planalto','fazia')+.5,.24),(f('lago-gigante')+.3,.20),(a('lago-gigante','demais')+.1,.12),(a('lago-gigante','pra')-.1,.12),(a('lago-gigante','elevador')-.05,.05),(z('lago-gigante')-.05,.06)]
    tr+=[(f('quebra-cabeca')+.4,.24),(a('quebra-cabeca','repensar'),.24),(a('quebra-cabeca','com'),.28),(z('quebra-cabeca')-.1,.40),(f('vila')+.25,.24),(a('vila','então'),.26),(a('vila','perto')-.1,.20),(z('vila')-.05,.10),(f('desenho')+.4,.18),(a('desenho','o',2),.22),(a('desenho','imagina'),.16),(a('desenho','dessa')-.1,.12),(a('desenho','serviu')+.05,.46),(a('desenho','e',4),.28),(a('desenho','você'),.20),(z('desenho')-.4,.12)]
    tr+=[(f('parado')+.6,.10),(a('parado','mundo'),.09),(a('parado','falhando'),.04),(a('parado','então')-.3,.0),(a('fim-do-mundo','ele')-.2,.0),(a('fim-do-mundo','moinho')-.05,.12),(a('fim-do-mundo','moinho')+.25,.36),(a('fim-do-mundo','mas'),.26),(z('fim-do-mundo')-.1,.14),(f('erro-ou-memoria')+.5,.16),(a('erro-ou-memoria','comenta'),.24),(a('erro-ou-memoria','ué')-.45,.16),(a('erro-ou-memoria','ué')-.30,.0),(a('erro-ou-memoria','como'),.03),(tot-1.0,.10),(tot-.04,.42)]
    p=a('parado','então')-.10;return sorted(tr,key=lambda q:q[0]),[(0,0),(tot,0)],[(p,p+14.6,[(0,.33),(3.,.38),(8.5,.42),(14.6,.42)])],.03
DESC={
 'subida':'O elevador sobe voando por dentro do moinho, arrebenta o telhado e para na beira de um lago de lava, com um castelo de ferro no meio. O sininho toca. A aba do chapéu solta fumaça, e ele apaga com dois tapinhas, sem tirar os olhos da lava.',
 'ceu-vazio':'Ele desce de cara amarrada, sai do moinho e olha para cima: céu, uma nuvem e um passarinho. Sobe: lava. Desce: céu. Sobe: lava, cada vez mais descabelado. No fim cutuca o céu com a espada, e o passarinho pousa na ponta.',
 'moinho':'O vale de veneno e o moinho torto. Ele cruza tossindo, sobe três andares correndo e golpeia a sombra do rabo enorme da chefe. Abre os braços na varanda, no ponto mais alto, e um elevador desce atrás dele, com o sininho.',
 'rei-de-ferro':'O castelo de ferro na lava, inteiro e de perto. A sombra do rei manda cair do céu mais uma torre, e outra, e outra, até o chão rachar e o castelo afundar com ele em cima.',
 'equilibrio':'O castelo inteiro equilibrado na ponta do moinho, que entorta e range. Embaixo, o Donecker segura a parede com as costas, suando.',
 'mural':'Fãs gritam em volta dele, diante de um mural com barbante. Uma foto do elevador, o cartaz de PROCURADO, um velho que risca um portal, e o portal se abre no papel, uma varinha e um viajante enrolado no barbante.',
 'planalto':'A sombra do diretor desenha na parede um moinho ao pé de uma montanha. O desenho vira maquete: a montanha cresce da mesa, a lava enche a cratera, e o elevador em miniatura sobe por dentro.',
 'lago-gigante':'Ele bate palmas, e o lago da maquete cresce até ficar maior que a montanha. A mão de sombra apaga a montanha com uma borracha, e sobram o moinho, o lago no ar e o elevador entre os dois.',
 'quebra-cabeca':'Ele encaixa a última peça de um mapa. Uma mão de sombra vira a mesa, um relógio dispara, e as peças voltam correndo, fora do lugar. A da lava entra a marteladas, colada no moinho.',
 'vila':'A vila enorme, de cima, na beira do mar. Ele anda, anda, e a barba cresce. Duas mãos de sombra apertam as casas como massa e arrastam o buraco do meio até os pés dele.',
 'desenho':'A sombra do artista carrega um desenho enrolado: uma barragem cheia de lava. Duas portas se fecham na cara dele, a terceira escuta, e na última a lava sai do papel. O Donecker olha a lava parada no céu do vale.',
 'fim-do-mundo':'Um mar de cinzas, um sol apagado e reinos de épocas diferentes saindo do chão, um por cima do outro. O velho moinho está tombado, com uma pá ainda girando. Ele encosta a mão e olha para cima, procurando a lava.',
 'erro-ou-memoria':'As placas ERRO e MEMÓRIA caem. Ele abre a boca para responder, e o rosto fica vazio. O sininho toca, a câmera abre, e ele está no elevador, com a alavanca se mexendo sozinha: o último quadro é o primeiro do gancho.',
}
