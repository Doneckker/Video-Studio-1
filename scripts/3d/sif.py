"""Dark Souls, modelado por nos em low poly (tracos anotados em productions/dark-souls-sif/checagem.md): o Sif, lobo cinza gigante com a espada na boca; o
filhote (o mesmo modelo, por parametro); o Artorias; a espada e o escudo dele; o tumulo e a clareira.
Na escala 1 o Sif tem uns 13 de altura com as orelhas (o Donecker tem 10) e olha para +z. As patas sao alvos no chao: a perna dobra para alcancar."""
from pecas import *
import don
from don import mats,reach
from bichos import elipsoide
from gigantes import fumaca
V=lambda *a:np.array(a,float)
un=lambda v:v/max(1e-9,np.linalg.norm(v))
PELO=dict(pelo='#66656c',dorso='#33323a',prata='#918e8c',claro='#cbb99c',mascara='#26242b',nariz='#100e12',iris='#e8c26a',boca='#6e2c2a',dente='#efe6d2')
PATAS=dict(fL=(1.30,0,3.0),fR=(-1.30,0,3.0),tL=(1.35,0,-3.0),tR=(-1.35,0,-3.0))   # onde cada pata pisa, parado
# ---- poses do lobo: dict. x/y/z desloca o corpo; inc, vira, rola: graus; pesc e cab: (cima-/baixo+, lado, inclina); orL/orR: 0 em pe..1 deitada; boca 0..1; pal: palpebra 0 aberta..1 fechada
_P0=dict(x=0.,y=0.,z=0.,inc=0.,vira=0.,rola=0.,pesc=(0,0,0),cab=(0,0,0),orL=0.,orR=0.,boca=0.,pal=.12,triste=0.,ox=0.,oy=0.,rabo=(0,0),chF=0.,chT=0.,dentes=0.,**PATAS)   # chF e chT 0..1: canela da frente e de tras encostada no chao
def gp(**k): d=dict(_P0);d.update(k);return d
def gmix(a,b,k): return {j:(tuple(mix(a[j],b[j],k)) if isinstance(a[j],(tuple,list,np.ndarray)) else a[j]*(1-k)+b[j]*k) for j in a}
def l_pe(t,**k): return gp(**{**dict(y=.07*math.sin(t*1.5),pesc=(2*math.sin(t*1.1),3*math.sin(t*.6),0),orL=.06*max(0,math.sin(t*1.9)),orR=.10*max(0,math.sin(t*1.3+2)),rabo=(4*math.sin(t*1.2),8*math.sin(t*1.5))),**k})
def l_passo(dist,t=0,manca=0.,passo=6.0,**k):
    """andando. dist: quanto ele ja andou, dividido pela escala. Enquanto pisa, a pata volta na velocidade do corpo: nao escorrega.
    manca 0..1: poupa a pata da frente direita, que fica pouco no chao, e o corpo cai desse lado"""
    f=dist/passo;d={}
    for n,de in dict(tL=0.,fL=.25,tR=.5,fR=.75).items():
        b=.66-(.20*manca if n=='fR' else 0);q=(f+de)%1;x0,_,z0=PATAS[n]
        if q<b: z,y=passo*(b/2-q),0.
        else: w=(q-b)/(1-b);z,y=passo*b*(sm(w)-.5),(1.05-.45*manca*(n=='fR'))*math.sin(math.pi*w)
        d[n]=(x0,y,z0+z)
    q=(f+.75)%1;pisa_=math.sin(math.pi*min(1,q/.46)) if q<.46 else 0.
    return gp(**{**d,**dict(y=-.20+.10*math.cos(4*math.pi*f)-.75*manca*pisa_,inc=5*manca*pisa_,rola=2*math.sin(2*math.pi*f)-5*manca*pisa_,pesc=(6+3*math.sin(4*math.pi*f)+15*manca*(pisa_-.35),0,0),cab=(2,0,0),
        orL=.12+.3*manca,orR=.12+.3*manca,pal=.14+.16*manca,triste=.5*manca,rabo=(-6-12*manca,8*math.sin(2*math.pi*f))),**k})
def l_deita(t,**k):
    """deitado de barriga, patas da frente esticadas; respira. pesc=(56,..) encosta o queixo no chao"""
    return gp(**{**dict(y=-4.42+.07*math.sin(t*1.3),chF=1.,chT=1.,fL=(1.5,0,7.0),fR=(-1.5,0,6.7),tL=(2.15,0,-.9),tR=(-2.15,0,-.9),pesc=(20,0,0),cab=(-6,0,0),orL=.25,orR=.25,pal=.45,rabo=(-16,46)),**k})
def l_senta(t,**k): return gp(**{**dict(y=-1.55,z=.2,inc=-27,chT=.75,tL=(1.75,0,-1.6),tR=(-1.75,0,-1.6),fL=(1.1,0,3.0),fR=(-1.1,0,3.0),pesc=(16,0,0),cab=(8+2*math.sin(t),5*math.sin(t*.7),0),rabo=(-20,26+9*math.sin(t*3))),**k})
def l_uiva(t,**k): return l_pe(t,**{**dict(pesc=(-16,0,0),cab=(-50+2*math.sin(t*6),0,0),boca=.45,orL=.6,orR=.6,pal=.9,inc=-5),**k})
def l_cheira(t,**k):
    """abaixa a frente e leva o focinho perto do chao; fareja em puxadas curtas"""
    f=max(0,math.sin(t*9))*(math.sin(t*1.4)>-.3);return l_pe(t,**{**dict(y=-1.3,inc=11,pesc=(50+2*f,0,0),cab=(-26-3*f,0,0),fL=(1.6,0,4.0),fR=(-1.6,0,3.0),orL=.05,orR=.05),**k})
def l_guarda(t,**k):
    """baixo e pronto para atacar, rosnando"""
    return l_pe(t,**{**dict(y=-1.0+.08*math.sin(t*2.2),inc=7,pesc=(28,0,0),cab=(-18,0,0),fL=(1.7,0,4.1),fR=(-1.6,0,3.2),tL=(1.6,0,-3.3),tR=(-1.6,0,-2.6),orL=.45,orR=.45,dentes=1.,pal=.34,rabo=(-8,5*math.sin(t*2))),**k})
def l_cai(k,t=0,**a):
    """a pata da frente direita falha e ele desaba de peito, sem nada encostar nele. k 0..1; voltar o k levanta"""
    b=gp(y=-3.5,inc=11,rola=-6,chF=1.,fL=(1.8,0,6.0),fR=(-1.9,0,5.2),tL=(1.6,0,-2.5),tR=(-1.6,0,-2.5),pesc=(30,0,0),cab=(-14,0,-8),orL=.8,orR=.8,pal=.55,triste=1.,rabo=(-22,0));r=gmix(l_pe(t),b,sm(k));e=math.sin(math.pi*min(1,max(0,k)));r['fR']=tuple(V(*r['fR'])+[0,.35*e,0]);r.update(a);return r
def reconhece(p,k):
    """o sinal do lobo: a orelha esquerda dele abaixa e a palpebra amolece"""
    d=dict(p);d.update(orL=mix(p['orL'],1.,k),orR=mix(p['orR'],0.,k),triste=mix(p['triste'],.9,k),pal=mix(p['pal'],.25,k),dentes=p['dentes']*(1-k));return d
# ---- malha
def _tubo(m,C,rx,ry,U,cor,n=10,tampa=(1,1),j='x'):
    """casca por uma lista de centros; U: para cima em cada um; cor(anel,angulo) com angulo 0 em cima"""
    C=[V(*c) for c in C];A=[]
    for i,c in enumerate(C):
        d=un(C[min(i+1,len(C)-1)]-C[max(i-1,0)]);u=V(*U[i]);u=un(u-d*(u@d));l=np.cross(u,d);A.append([c+l*rx[i]*math.sin(2*math.pi*q/n)+u*ry[i]*math.cos(2*math.pi*q/n) for q in range(n)])
    for i in range(len(C)-1):
        for q in range(n): m.quad(A[i][q],A[i][(q+1)%n],A[i+1][(q+1)%n],A[i+1][q],cor(i,2*math.pi*(q+.5)/n),j,v=.05)
    for e,i in((0,0),(1,-1)):
        if tampa[e]:
            for q in range(n): m.tri(C[i],A[i][q],A[i][(q+1)%n],cor(0 if i==0 else len(C)-2,2*math.pi*(q+.5)/n),j)
    return A
def _osso2(a,b,l1,l2,para):
    """duas juntas: o meio do caminho de a ate b, dobrando para o lado de para"""
    d=b-a;L=np.linalg.norm(d);u=d/max(L,1e-6);L=min(L,l1+l2-.02);x=(l1*l1-l2*l2+L*L)/(2*L);h=math.sqrt(max(0,l1*l1-x*x));p=V(*para);return a+u*x+un(p-u*(p@u))*h
class _Mechas:
    """pelo: cada mecha e uma cunha de tres lados, com quina no alto. Todas saem numa conta so"""
    def __init__(s): s.L=[]
    def poe(s,b,p,w,u,c): s.L.append((*b,*p,w,*u,*c))
    def malha(s):
        q=np.array(s.L,float);B,P,W,U,C=q[:,:3],q[:,3:6],q[:,6:7],q[:,7:10],q[:,10:];d=P-B;d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;U=U-d*(U*d).sum(1,keepdims=True);U/=np.linalg.norm(U,axis=1,keepdims=True)+1e-9;S=np.cross(U,d)
        a,b,c=B+S*W,B-S*W,B+U*W*.75;T=np.concatenate([np.stack([a,c,P],1),np.stack([c,b,P],1),np.stack([b,a,P],1)]);return T,np.concatenate([C*1.06,C*.86,C*.6]),np.zeros(len(T))
def sif(p=None,o=(0,0,0),yaw=0,t=0,s=1.,filhote=0.,espada=0.,k=0,vento=.3,olho=.35):
    """malha e I_. espada>0: a espada do Artorias atravessada na boca, nessa escala, com a lamina para a esquerda dele. filhote 0..1: pernas curtas, cabeca e patas
    maiores (usar com s perto de .30). olho: brilho da iris. I_: g(ponto local)->mundo, e os pontos 'focinho','testa','dorso','boca','ponta' (da lamina),'patas'. k separa o piscar de dois na cena"""
    p=l_pe(t) if p is None else p;f=filhote;v=don.rng;don.rng=np.random.default_rng(11);m=M();F_=_Mechas();c={q:srgb(x) for q,x in PELO.items()};r_=np.random.default_rng(5)
    hd,pt,pn=1.12+.52*f,1.12+.38*f,1-.34*f;Y=6.5*pn;g=1+.10*f
    Rt=rot('y',p['vira'])@rot('x',p['inc'])@rot('z',p['rola']);ot=V(p['x'],Y+p['y']*(pn*(1-.31*f)),p['z']);T=lambda *q:ot+Rt@V(*q)
    jit=lambda x:x*r_.uniform(.88,1.12);sopro=lambda i:vento*V(.10*math.sin(t*2.3+i*1.7),.04*math.sin(t*3.1+i),.07*math.sin(t*1.9+i*.6))
    def tom(a):   # cor do pelo em volta do corpo: escuro em cima, prata dos lados, claro embaixo
        q=math.cos(a);return c['dorso'] if q>.62 else c['pelo'] if q>-.10 else c['prata'] if q>-.62 else c['claro']
    # tronco
    Cs=[(0,.10,-4.2),(0,.25,-3.3),(0,.15,-1.9),(0,.05,-.2),(0,.0,1.5),(0,.15,2.9),(0,.45,3.8)];rx=np.array([.60,1.38,1.42,1.48,1.72,1.62,1.1])*g;ry=np.array([.70,1.52,1.50,1.66,2.05,1.98,1.4])*g;Z=[q[2] for q in Cs]
    _tubo(m,[T(*q) for q in Cs],rx,ry,[Rt@V(0,1,0)]*7,lambda i,a:tom(a)*.9,12);n=0
    for i,z in enumerate(np.linspace(3.3,-3.7,8)):
        ax,ay,cy=np.interp(z,Z,rx),np.interp(z,Z,ry),np.interp(z,Z,[q[1] for q in Cs])
        for j in range(12):
            a=2*math.pi*(j+.5*(i%2))/12;u=V(math.sin(a),math.cos(a),0);b=V(ax*u[0]*.96,cy+ay*u[1]*.96,z+.3);L=(1.35 if u[1]>-.5 else 1.05)*(1-.25*f)*r_.uniform(.8,1.2);F_.poe(T(*b),T(*(b+u*.55+V(0,-.30*(u[1]<.5),-L)))+sopro(n),.52*g,Rt@u,jit(tom(a)));n+=1
    # pescoco grosso, com a juba
    Rp=Rt@rot('y',p['pesc'][1])@rot('x',p['pesc'][0]-p['inc']*.5)@rot('z',p['pesc'][2]);n0=T(0,.70,3.0);Lp=2.45*(1-.30*f);d=Rp@un(V(0,.60,.80));n1=n0+d*Lp*.52;n2=n0+d*Lp+Rp@V(0,0,.25);Up=Rp@un(V(0,.80,-.60))
    _tubo(m,[n0-d*.7,n0+d*.4,n1,n2],[1.50*g,1.50*g,1.22*g,1.0*g],[1.75*g,1.7*g,1.36*g,1.05*g],[Up]*4,lambda i,a:tom(a)*.9,10);Lx=Rp@V(1,0,0)
    for i,(q,ra,L) in enumerate(((-.85,1.90,2.0),(-.25,1.90,2.05),(.45,1.78,1.95),(1.15,1.58,1.75),(1.80,1.34,1.45))):
        ce=n0+d*q*(1-.38*f)
        for j in range(13):
            a=2*math.pi*(j+.5*(i%2))/13;u=Lx*math.sin(a)+Up*math.cos(a);co=c['dorso'] if math.cos(a)>.66 else c['pelo']*1.05 if math.cos(a)>.25 else c['prata'] if math.cos(a)>-.55 else c['claro'];b=ce+u*ra*g*.86;F_.poe(b,b+u*.80*g-d*L*(1-.35*f)*r_.uniform(.85,1.15)+V(0,-.34,0)+sopro(n),.66*g,u,jit(co));n+=1
    # cabeca
    Rc=Rp@rot('y',p['cab'][1])@rot('x',p['cab'][0])@rot('z',p['cab'][2]);oc=n2+Rc@V(0,.10,.15)*hd;H=lambda *q:oc+Rc@(V(*q)*hd)
    def rosto_(x,y,z):   # mascara escura na testa, sobrancelha e bochecha claras
        if y<-.35 and z>-.3: return c['claro']
        if z>.25 and .30<abs(x)<.78 and y>.28: return c['claro']*.92
        if abs(x)<.36 and y>-.1: return c['mascara']
        return c['dorso'] if y>.55 else c['prata'] if z>.0 else c['pelo']
    elipsoide(m,H(0,.35,.25),V(1.14,1.0,1.15)*hd,'x',c['pelo'],8,14,Rc,v=.03,cor=rosto_);fo=1-.30*f;zf=[.90,1.50,1.50+.80*fo,1.50+1.30*fo];yf=[.20,.08,.0,-.02]
    abre=p['dentes']*.10;_tubo(m,[H(0,y,z) for y,z in zip(yf,zf)],[.80*hd,.62*hd,.48*hd,.36*hd],[.62*hd,.47*hd,.37*hd,.29*hd],[Rc@V(0,1,0)]*4,lambda i,a:c['mascara'] if math.cos(a)>.45 else c['claro']*(1. if i<2 else .9),10)
    fc=H(0,.10,zf[3]+.05);elipsoide(m,fc,V(.27,.21,.18)*hd,'x',c['nariz'],5,8,Rc)
    bo=max(p['boca'],.30 if espada else 0);Rj=Rc@rot('x',30*bo);Q=lambda x,y,z:H(0,-.22-abre,.90)+Rj@(V(x,y,z)*hd);w=zf[3]-1.05
    up=[Q(-.46,0,0),Q(.46,0,0),Q(.25,0,w),Q(-.25,0,w)];dn=[Q(-.38,-.26,.0),Q(.38,-.26,.0),Q(.19,-.20,w-.05),Q(-.19,-.20,w-.05)];m.quad(*up,c['boca'],'x',v=0);m.quad(*dn,c['claro']*.8,'x');[m.quad(up[i],up[(i+1)%4],dn[(i+1)%4],dn[i],c['claro']*.72,'x') for i in range(4)]
    if p['dentes']>.05 or bo>.2:
        for l in(-1,1):
            for z,h in((.95*w,.26),(.72*w,.14),(.50*w,.14),(.28*w,.14)): x=.43-.20*z/w;spike(m,H(l*x,-.20,.90+z*.99),H(l*x,-.20-h*1.25,.92+z*.99),.075*hd,'x',c['dente'],4,.8);spike(m,Q(l*x,.0,z),Q(l*x,h*.95,z),.07*hd,'x',c['dente'],4,.8)
    ps=max(p['pal'],max(0,1-abs((t+k*1.7)%3.9-.5)/.10)) if p['pal']<.8 else p['pal']
    for l in(-1,1):   # olhos: disco claro, pupila, brilho e palpebra
        e0=V(l*.50,.44,1.16);nn=un(V(l*.50,.20,1.));xx=un(np.cross(V(0,1,0),nn));yy=np.cross(nn,xx);r=.29*(1+.30*f);E3=lambda a,b,e:H(*(e0+xx*a+yy*b+nn*e))
        def disco_(r_2,e,co,dx=0.,dy=0.,lum_=0.,q=10): [m.tri(E3(dx,dy,e),E3(dx+r_2*math.cos(2*math.pi*i/q),dy+r_2*math.sin(2*math.pi*i/q),e),E3(dx+r_2*math.cos(2*math.pi*(i+1)/q),dy+r_2*math.sin(2*math.pi*(i+1)/q),e),co,'x',lum_) for i in range(q)]
        disco_(r*1.26,.02,c['nariz']);disco_(r,.05,c['iris'],lum_=olho);disco_(r*.50,.08,c['nariz'],p['ox']*.10,p['oy']*.10);disco_(r*.18,.10,srgb('#fff4dc'),-.06,.08,.5+olho,6)
        h=r*1.3-2.5*r*ps;q=l*(p['triste']*.14-.10*p['dentes']);xs=[r*1.24*math.sin(math.pi*(i/8-.5)) for i in range(9)];tp_=[math.sqrt(max(0,(r*1.28)**2-x*x)) for x in xs];bx=[min(a_,max(-a_,h-q*x/(r*1.22))) for x,a_ in zip(xs,tp_)];[m.quad(E3(xs[i],tp_[i],.11),E3(xs[i+1],tp_[i+1],.11),E3(xs[i+1],bx[i+1],.12),E3(xs[i],bx[i],.12),c['mascara']*1.15,'x',v=.02) for i in range(8)]
        b=p['orL' if l>0 else 'orR'];Ro=Rc@rot('z',-l*(12+78*b))@rot('x',-6-26*b);a0=H(l*.66,1.02,-.02);O=lambda x,y,z:a0+Ro@(V(x*l,y,z)*hd*(1-.02*f));tp=O(.08,1.36,-.04);A_,B_,C_=O(-.50,-.22,.20),O(.56,-.22,.06),O(.03,-.22,-.48);z_=O(.04,.30,.00)
        m.tri(A_,B_,z_,c['mascara']*1.5,'x');m.tri(B_,tp,z_,c['claro']*.50,'x');m.tri(tp,A_,z_,c['claro']*.58,'x');m.tri(tp,B_,C_,c['dorso'],'x');m.tri(A_,tp,C_,c['dorso']*1.15,'x')
        for i in range(4): F_.poe(H(l*.88,.22-.26*i,-.05+.10*i),H(l*(1.42-.06*i),-.05-.42*i,-1.05+.12*i)+sopro(n),.36*hd,Rc@V(l,.1,.2),jit(c['prata'] if i<2 else c['claro']));n+=1
    # pernas: alvo no chao; a de tras tem o jarrete para tras
    pts={}
    for nm in PATAS:
        P_=V(*p[nm]);l=1 if nm[1]=='L' else -1;fr=nm[0]=='f';r=1+.18*f
        if fr: q0=T(l*1.12*g,-.55,2.75);pu=P_+mix(V(0,1.20*pn,-.20),V(0,.52,-1.30*pn),p['chF']);l1,l2=2.72*pn,2.62*pn;jo=_osso2(q0,pu,l1,l2,Rt@V(l*.25*p['chF'],-1.6*p['chF'],-1.))
        else: q0=T(l*1.02*g,-.10,-3.0);pu=P_+mix(V(0,2.05*pn,-.95),V(0,.52,-2.05*pn),p['chT']);l1,l2=2.75*pn,2.75*pn;jo=_osso2(q0,pu,l1,l2,Rt@V(l*(.12+.10*p['chT']),.7*p['chT'],1.))
        jo[1]=max(jo[1],.60);dd=pu-jo;L=np.linalg.norm(dd)   # o joelho nunca entra no chao
        if L>l2+.02: pu=jo+dd/L*l2
        up=Rt@V(0,0,1);ck=c['claro']*.92
        _tubo(m,[q0+Rt@V(0,.5,0),q0,(q0+jo)/2,jo],[.70*r,1.0*r,.84*r,.60*r],[1.0*r,(1.25 if fr else 1.60)*r,(.98 if fr else 1.25)*r,.68*r],[up]*4,lambda i,a:c['pelo'] if i<2 or not fr else mix(c['prata'],ck,.5),8);_tubo(m,[jo,(jo+pu)/2,pu],[.60*r,.54*r,.47*r],[.66*r,.58*r,.50*r],[up]*3,lambda i,a:mix(c['prata'],ck,.5) if i==0 else ck,7)
        if not fr: elipsoide(m,mix(q0,jo,.48),V(.95,1.25,1.15)*r,'x',c['pelo'],6,10,align(V(0,1,0),un(jo-q0)))
        for i in range(9):   # mechas da coxa e do cotovelo
            a=-1.3+2.6*i/8;q=q0+(jo-q0)*(.12+.70*(i%3)/2);u=Rt@un(V(l*math.cos(a),0,math.sin(a)));b=q+u*(.80 if fr else 1.0)*r;F_.poe(b,b+u*.18+un(jo-q0)*(1.0 if fr else 1.25)*(1-.3*f)+Rt@V(0,0,-.5)+sopro(n),.46*g,u,jit(c['pelo'] if i%2 else c['prata']));n+=1
        _tubo(m,[pu,P_+V(0,.44*pt,-.12)],[.47*r,.50*r],[.49*r,.52*r],[V(0,1,1)]*2,lambda i,a:ck,7);box(m,P_+V(0,.28*pt,.22*pt),(1.14*pt,.60*pt,1.38*pt),'x',ck,tap=(.80,.66),shift=(0,-.12));[box(m,P_+V(x*pt,.17*pt,.90*pt),(.27*pt,.32*pt,.28*pt),'x',ck*.86,tap=(.8,.6)) for x in(-.30,0,.30)];[spike(m,P_+V(x*pt,.14*pt,1.0*pt),P_+V(x*pt,.05*pt,1.28*pt),.07*pt,'x',c['mascara'],4,.8) for x in(-.30,0,.30)];pts[nm]=P_
    # rabo cheio
    L=[T(0,.60,-3.9)];R_=Rt
    for i in range(4): R_=R_@rot('y',p['rabo'][1]*.42)@rot('x',(-p['rabo'][0]-38 if i==0 else 9));L.append(L[-1]+R_@V(0,0,-1.25*(1-.35*f)))
    L=[V(q[0],max(q[1],.75),q[2]) for q in L];rr=[.38,.72,.86,.66,.06];_tubo(m,L,rr,rr,[Rt@V(0,1,.01)]*5,lambda i,a:c['dorso'] if math.cos(a)>.2 or i==3 else c['prata'],8)
    for i in range(1,4):
        dq=un(L[i+1]-L[i-1]);ub=un(np.cross(dq,V(1,.01,0)));lb=np.cross(ub,dq)
        for j in range(7): a=2*math.pi*(j+.5*(i%2))/7;u=ub*math.cos(a)+lb*math.sin(a);b=L[i]+u*rr[i]*.85;q=b+u*.25+dq*1.25*(1-.3*f)+sopro(n);q[1]=max(q[1],.12);F_.poe(b,q,.40*g,u,jit(c['dorso'] if u[1]>0 else c['prata']));n+=1
    Pz=[static(m),F_.malha()];Pz[1][0][...,1]=np.maximum(Pz[1][0][...,1],.03);bc=Q(0,.16,w*.60);ponta=fc
    if espada:
        Re=Rc@rot('z',-90);se=espada/s;Pz.append(put(espadona(),bc,s=se,R=Re));ponta=bc+Re@V(0,12.6*se,0)
    don.rng=v;M_=join(*Pz);R=rot('y',yaw);O_=V(*o);G_=lambda q:(np.asarray(q,float)*s)@R.T+O_
    return (G_(M_[0]),M_[1],M_[2]),dict(g=G_,focinho=G_(fc),testa=G_(H(0,1.1,.6)),olho=G_(H(0,.44,1.2)),dorso=G_(T(0,1.9,0)),boca=G_(bc),ponta=G_(ponta),patas={q:G_(x) for q,x in pts.items()},s=s,Rc=R@Rc)
def filhote(p=None,o=(0,0,0),yaw=0,t=0,s=.30,**k): return sif(p,o,yaw,t,s,1.,**k)
# ---- a espada do Artorias: a mesma na mao dele, na boca do lobo e fincada
@unico
def espadona():
    """mao na origem, lamina larga para +y ate 12.6, com a guarda em pontas"""
    m=M();a,b,e=srgb('#6f7684'),srgb('#a9b0bd'),srgb('#2c303c');az=srgb('#39507a')
    lathe(m,[(-1.55,.15),(1.15,.17)],'x',e,seg=7);[lathe(m,[(y,.20),(y+.16,.20)],'x',az*.8,seg=7) for y in(-1.1,-.6,-.1,.4,.9)];lathe(m,[(-2.15,.05),(-1.95,.30),(-1.6,.30),(-1.45,.15)],'x',b,seg=7)
    box(m,(0,1.35,0),(1.5,.55,.55),'x',a,tap=(.8,.9))
    for s in(-1,1): spike(m,V(s*.55,1.35,0),V(s*1.95,1.95,0),.26,'x',b,4,.6);spike(m,V(s*.45,1.55,0),V(s*1.05,2.95,0),.20,'x',a,4,.6);spike(m,V(s*.55,1.25,0),V(s*1.25,.65,0),.18,'x',a,4,.6)
    Y_=[1.6,2.6,5.5,8.6,11.0,12.6];W_=[.42,.56,.52,.46,.38,.0]
    for (y0,w0),(y1,w1) in zip(zip(Y_,W_),zip(Y_[1:],W_[1:])):
        for s in(-1,1):
            for z in(-1,1): P=[V(0,y0,z*.15),V(s*w0*.55,y0,z*.13),V(s*w1*.55,y1,z*.13*(w1>0)),V(0,y1,z*.15*(w1>0))];m.quad(*(P if s*z<0 else P[::-1]),e*1.5,'x',v=.03);P=[V(s*w0*.55,y0,z*.13),V(s*w0,y0,0),V(s*w1,y1,0),V(s*w1*.55,y1,z*.13*(w1>0))];m.quad(*(P if s*z<0 else P[::-1]),b,'x',v=.03)
    for z in(-1,1): [box(m,(0,y,z*.155),(.16,.50,.03),'x',az*1.5,rot('z',45)) for y in(3.4,4.6,5.8,7.0,8.2)]
    return static(m)
def fincada(o,s=1.,inc=0.,yaw=0.,fundo=2.6):
    """a espada em pe no chao, cabo para cima. Devolve malha e o ponto do cabo"""
    R=rot('y',yaw)@rot('x',180)@rot('z',inc);c=V(*o)+R@V(0,-(12.6-fundo)*s,0);return put(espadona(),c,s=s,R=R),c
# ---- o escudo grande do Artorias, objeto do video
@unico
def _escudo_a():
    m=M();az,pr,es=srgb('#243a66'),srgb('#a7b0c0'),srgb('#4b5670');ys=np.linspace(0,7.4,13);w=lambda y:2.55*min(1,(max(0,y)/3.6)**.62)*(1-.22*max(0,(y-5.6)/1.8)**2);z=lambda x:-.16*x*x;N=6;e=[]
    for i in range(12):
        y0,y1=ys[i],ys[i+1]
        for j in range(N):
            q=lambda j_,y:V(w(y)*(-1+2*j_/N),y+(.35*(1-abs(-1+2*j_/N)) if y>7.3 else 0),z(w(y)*(-1+2*j_/N)));bo=j in(0,N-1) or i==11;co=pr if bo else az;n=len(m.t);m.quad(q(j,y0),q(j+1,y0),q(j+1,y1),q(j,y1),co,'x',v=.04);m.quad(q(j+1,y0)+V(0,0,-.22),q(j,y0)+V(0,0,-.22),q(j,y1)+V(0,0,-.22),q(j+1,y1)+V(0,0,-.22),es,'x',v=.04);e+=[1. if bo else .45]*2+[0.]*(len(m.t)-n-2)
    def tra(a,b,l=.16): n=len(m.t);a,b=V(*a),V(*b);d=b-a;box(m,(a+b)/2,(l,np.linalg.norm(d)+l*.6,.10),'x',pr*1.1,align(V(0,1,0),d));e.extend([1.]*(len(m.t)-n))
    tra((0,1.3,.08),(0,6.7,.08),.26);tra((-1.25,5.1,-.08),(1.25,5.1,-.08),.22)   # a espada no meio e os lacos prateados em volta
    for s in(-1,1):
        P=[(s*1.5*math.sin(a),3.9+1.75*math.cos(a),.02-.12*math.sin(a)**2) for a in np.linspace(.35,2.8,9)]
        for a,b in zip(P,P[1:]): tra(a,b,.13)
        P=[(s*(.30+.62*math.sin(a)),2.0+.75*a/3.1*1.9,.05) for a in np.linspace(0,3.1,7)]
        for a,b in zip(P,P[1:]): tra(a,b,.10)
    q=static(m);return q[0],q[1],np.array(e)
def escudo_a(luz=0.):
    """ponta embaixo na origem, frente para +z, 7.7 de altura. luz 0..1: aceso em azul"""
    T,C,e=_escudo_a();k=(luz*e)[:,None];return T,C*(1-.55*k)+srgb('#8fd0ff')*.75*k,1.25*luz*e
def luz_esc(o,t=0,k=1.,r=9.): f=k*(1+.06*math.sin(t*2.3)+.03*math.sin(t*7));return (o[0],o[1],o[2],.50*f,1.05*f,1.75*f,r)
# ---- o Artorias
AZ=('#2b5280','#25476f','#1b3352')
@unico
def _artorias():
    m=M();ac,a2,ma,na,es=[srgb(x) for x in('#727784','#4a4f5c','#3b404c','#1b2338','#23252e')]
    lathe(m,[(4.3,.90),(5.1,.82),(5.9,1.08),(6.45,1.10),(6.9,.55)],'spine',ma,seg=12,sz=.80);lathe(m,[(3.8,1.02),(4.75,.88)],'hips',es,seg=12,sz=.84);lathe(m,[(4.45,.98),(4.75,.98)],'hips',a2,seg=12,sz=.86)
    for l in range(3):   # malha de metal no peito
        for i in range(9): a=-1.3+2.6*(i+.5*(l%2))/8;y=5.55-.40*l;r=1.05-.06*l;q=V(r*math.sin(a),y,.82*r*math.cos(a));R=rot('y',math.degrees(a));m.tri(q+R@V(-.17,.16,.05),q+R@V(.17,.16,.05),q+R@V(0,-.26,.11),ac*(.75+.25*((i+l)%2)),'spine')
    for i in range(16):   # tiras de pano escuro, rasgadas
        a=2*math.pi*i/16;r=don.rng.uniform;f=lambda r_,y,d:V(r_*math.sin(a+d),y,.88*r_*math.cos(a+d));y1=2.1+r(-.5,.7);m.tri(f(.98,4.55,-.21),f(.98,4.55,.21),f(1.42,y1,r(-.1,.1)),na*r(.8,1.3),'hips');m.tri(f(.94,4.55,.21),f(.94,4.55,-.21),f(1.36,y1,0),na*.7,'hips')
    # elmo: calota, crista, viseira em bico e a fenda escura
    lathe(m,[(6.95,.62),(7.3,.86),(7.9,.98),(8.5,.84),(8.9,.48),(9.05,.1)],'head',ac,(0,0,-.05),seg=12,cols=[a2,ac,ac,a2,a2])
    B=[V(0,8.15,.92),V(.78,7.98,.55),V(.72,7.25,.55),V(0,7.02,.80),V(-.72,7.25,.55),V(-.78,7.98,.55)];bi=V(0,7.22,2.02);al=V(0,7.95,1.35)
    for a,b,co in((B[0],B[1],1.15),(B[1],B[2],.62),(B[2],B[3],.36),(B[3],B[4],.36),(B[4],B[5],.62),(B[5],B[0],1.15)): m.tri(a,b,bi,ac*co,'head')
    m.tri(B[0]+V(0,.03,.02),B[1]+V(0,.02,.02),al,ac*1.15,'head');m.tri(B[5]+V(0,.02,.02),B[0]+V(0,.03,.02),al,ac*1.15,'head')
    for s in(-1,1): P=[V(s*.10,7.80,1.42),V(s*.62,7.86,.82),V(s*.64,7.68,.80),V(s*.10,7.60,1.56)];m.quad(*(P if s<0 else P[::-1]),srgb('#050507'),'head',v=0);spike(m,V(s*.62,8.3,.1),V(s*1.05,9.25,-.55),.20,'head',a2,4,.6)
    spike(m,V(0,8.75,.25),V(0,9.75,-.75),.26,'head',a2,4,.5)
    for s,n in((1,'L'),(-1,'R')):
        x=s*.54;k=s*.60;lathe(m,[(2.5,.40),(3.2,.50),(4.0,.44)],'thigh'+n,es,(x,0,0),seg=8);lathe(m,[(.6,.34),(2.1,.46),(2.75,.50),(2.9,.28)],'shin'+n,a2,(k,0,0),seg=8,cols=[ma,a2,ac]);spike(m,V(k,2.6,.35),V(k,3.15,.72),.24,'shin'+n,ac,4,.6);box(m,(k,.28,.34),(.72,.56,1.75),'foot'+n,a2,tap=(.75,.6),shift=(0,-.22))
        Rz=rot('z',s*13);S=V(s*1.06,6.3,0);at=lambda q:S+Rz@V(0,-q,0);lathe(m,[(-1.2,.30),(.1,.36)],'arm'+n,ma,S,Rz,seg=8)
        for j,(y,r) in enumerate(((.34,.34),(.05,.58),(-.35,.52),(-.72,.44))): lathe(m,[(y-.34,r),(y,r*.72)],'arm'+n,ac if j%2==0 else a2,S,Rz,seg=8)
        lathe(m,[(-1.12,.30),(-.2,.44),(0,.34)],'fore'+n,ac,at(1.16),Rz,seg=8,cols=[a2,ac]);lathe(m,[(-1.0,.40),(-.72,.40)],'fore'+n,a2,at(1.16),Rz,seg=8);spike(m,at(1.16)+V(s*.25,0,-.2),at(1.0)+V(s*.55,.45,-.65),.18,'fore'+n,a2,4,.6)
        box(m,at(2.50),(.44,.56,.50),'hand'+n,a2,Rz);[box(m,at(2.80)+V(0,0,z),(.36,.38,.11),'hand'+n,a2*.8,Rz) for z in(-.19,-.06,.07,.20)];box(m,at(2.50)+V(-s*.10,-.02,.33),(.18,.40,.16),'hand'+n,a2*.8,Rz)
    return static(m)+(np.array(m.j),)
def quebrado(t,am=1.,**k):
    """os angulos do braco esquerdo dele: solto do ombro para baixo, balancando atrasado"""
    b=am*math.sin(t*2.1);c=am*math.sin(t*2.1-.9);return {**dict(armL=(3+7*b,0,7),foreL=(-2+13*c,0,-7+4*c)),**k}
def art_pe(t,**k): return idle(t*.8,**{**dict(spine=(15,-8,0),head=(9,6,0),hips=(0,0,0),thighL=(-14,0,7),shinL=(18,0,0),footL=(-4,0,0),thighR=(8,0,-8),shinR=(10,0,0),footR=(-16,0,0),bob=-.16,**quebrado(t)),**k})
def art_passo(ph,t,**k): return walk(ph,.8,**{**dict(spine=(18,-6*math.sin(ph),0),head=(-6,0,0),**quebrado(ph*.48,1.4)),**k})
def artorias(pose=None,o=(0,0,0),yaw=0,t=0,s=1.45,espada=((-1.45,4.5,1.0),(-.35,-1,.62)),vento=.6,comp=.86,capa_=1.,pluma=1.,sao=0.,maoR=None):
    """espada: (mao direita, direcao da lamina), no espaco do peito, ou None. sao 0..1: antes de cair na escuridao, com as cores vivas e a capa inteira"""
    T,C,E,Jn=_artorias();pose=art_pe(t) if pose is None else pose;W=mats(pose);C=C*(1+.45*sao);L=[];I_h=None
    if espada: Rs,bs=W['spine'];h=Rs@V(*espada[0])+bs;d=un(Rs@V(*espada[1]));reach(W,'R',h);h=W['handR'][0]@(V(-1.06,6.3,0)+rot('z',-13)@V(0,-2.62,0))+W['handR'][1];L.append(put(espadona(),h,s=comp,R=align(V(0,1,0),d)));I_h=h+d*12.6*comp
    elif maoR is not None: reach(W,'R',W['spine'][0]@V(*maoR)+W['spine'][1])   # a mao direita solta, no ponto pedido (espaco do peito)
    q=np.empty_like(T)
    for j in W:
        i=Jn==j
        if i.any(): q[i]=T[i]@W[j][0].T+W[j][1]
    m=M();az=[srgb(x)*(1+.5*sao) for x in AZ];R_,b_=W['spine'];Rh,bh=W['head'];g=lambda p:R_@p+b_;gh=lambda p:Rh@p+bh;ve=lambda i,l:vento*V(.16*math.sin(t*2.6+i*.7+l),.05*math.sin(t*3.3+i),-.20*l-.10*math.sin(t*1.9+i*.5))
    n=16;zz=lambda i:(0.,.42,.12,.55,.2,.3,.05,.5)[i%8]*(1-.7*sao)
    def face(a,b,c_,d_,co,e_=.05): m.quad(a,b,c_,d_,co,'x',v=.05);x=un(np.cross(b-a,c_-a))*e_;m.quad(b+x,a+x,d_+x,c_+x,co*.55,'x',v=.03);
    F=lambda i,l:g(V((.74+.62*l)*math.sin(2*math.pi*i/n),7.12-.95*l-(zz(i) if l==2 else 0),(.70+.46*l)*math.cos(2*math.pi*i/n)-.06)+ve(i,l)*.12*l)   # gola e xale
    for i in range(n):
        for l in range(2): face(F(i+1,l),F(i,l),F(i,l+1),F(i+1,l+1),az[(i+l)%2]*(1. if l else .85))
    K=lambda i,l:(lambda a:gh(V((1.14,1.20,1.06,.52)[l]*math.sin(a),(7.10,7.85,8.62,9.16)[l],-.16+(1.10,1.16,1.02,.50)[l]*math.cos(a))))(.98+(2*math.pi-1.96)*i/10)   # capuz, aberto na frente
    for i in range(10):
        for l in range(3): face(K(i+1,l),K(i,l),K(i,l+1),K(i+1,l+1),az[(i+l)%2]*.95)
    nl=7;falta=lambda i,l:sao<.5 and ((l>=5 and (i*5+l*3)%7 in(0,3)) or (l==6 and i%3==1))   # capa comprida, com os rasgos
    def cp(i,l): u_=(i/9-.5);x=u_*(1.9+.40*l);q_=g(V(u_*2.0,6.45,-.92+.35*abs(u_)));y=q_[1]-l*.86-(zz(i+2) if l==nl else 0);w=vento*(l/nl)**1.4;return V(q_[0]+(x-u_*2.0)+w*.9*math.sin(t*2.2+l*.7+i*.35),max(y+w*.75*abs(math.sin(t*1.4+.3*i)),.08),q_[2]-.10*l-w*(1.5+.7*math.sin(t*1.7+l*.8+i*.25)))
    if capa_>0:
        for i in range(9):
            for l in range(nl):
                if not falta(i,l): face(cp(i+1,l),cp(i,l),cp(i,l+1),cp(i+1,l+1),az[1]*(1.12-.07*l+.10*((i*3+l)%4==0)))
    if pluma:   # a pluma comprida do elmo
        P=[gh(V(*p_)) for p_ in((0,9.0,-.35),(0,9.95,-.95),(0,10.1,-2.1))];P+=[P[-1]+V(vento*.5*math.sin(t*2.4-i)*i*.5,-.45*i-.14*i*i,-.95*i-vento*.25*i) for i in(1,2,3,4)];w=[.20,.26,.24,.20,.16,.11,.02];sx=Rh@V(1,0,0)
        for i in range(6):
            for s_ in(-1,1): a,b=P[i],P[i+1];c_,d_=P[i]+sx*s_*w[i]-V(0,.14,0),P[i+1]+sx*s_*w[i+1]-V(0,.14,0);m.quad(a,b,d_,c_,srgb('#222c46')*(1.1 if s_>0 else .8),'x')
    P=join((q,C,E),static(m),*L);R=rot('y',yaw);O_=V(*o);G_=lambda p:(np.asarray(p,float)*s)@R.T+O_
    return (G_(P[0]),P[1],P[2]),dict(W=W,g=G_,juntas=np.concatenate([Jn,np.full(len(P[2])-len(Jn),'capa')]),elmo=G_(gh(V(0,7.8,0))),peito=G_(g(V(0,5.8,0))),ponta=None if I_h is None else G_(I_h),maoL=G_(W['handL'][0]@(V(1.06,6.3,0)+rot('z',13)@V(0,-2.8,0))+W['handL'][1]),s=s)
def escuridao(I_,t,k=1.,seed=3):
    """a fumaca preta que sai dele"""
    L=[]
    for i,(j,p_) in enumerate((('spine',(.7,6.5,-.6)),('spine',(-.7,6.4,-.6)),('head',(0,8.4,-.7)),('foreL',(1.5,4.6,0)),('hips',(0,4.2,-.9)))):
        Rj,bj=I_['W'][j];a=Rj@V(*p_)+bj;n=int(90*k)
        if n>1: L.append(fumaca([tuple(I_['g'](a+V(.5*math.sin(t*.9+i*2)*h,h*1.35,-.5*h))) for h in(0,1.2,2.4,3.7)],t+i*.6,n,.105*I_['s'],seed+i,.55,('#07060b','#120a1c')[i%2],.50*I_['s']))
    return join(*L) if L else None
# ---- o tumulo e a clareira
TUM=V(0,0,-15)   # onde fica a lapide
ANEL=TUM+V(0,3.15,2.05)   # onde o anel descansa
@unico
def anel_a(r=.5):
    """o anel do pacto: prata larga com um fio azul. Centro na origem, furo para +z"""
    m=M();n=20;P=lambda a,q,z:V(q*math.cos(a),q*math.sin(a),z)
    for i in range(n):
        a,b=2*math.pi*i/n,2*math.pi*(i+1)/n
        for (r0,z0),(r1,z1),c in(((1.,-.26),(1.06,-.12),'#8d93a3'),((1.06,-.12),(1.06,.12),'#3f6fae'),((1.06,.12),(1.,.26),'#8d93a3'),((1.,.26),(.84,.26),'#c3c8d4'),((.84,.26),(.84,-.26),'#717685'),((.84,-.26),(1.,-.26),'#c3c8d4')): m.quad(P(a,r0*r,z0*r),P(b,r0*r,z0*r),P(b,r1*r,z1*r),P(a,r1*r,z1*r),srgb(c),'x',v=.04)
    return static(m)
@unico
def tumulo_a(musgo=1.):
    """a lapide do Artorias: degraus, pedra alta de topo redondo e a prateleira do anel. Base na origem, frente para +z"""
    m=M();c=srgb('#6d727a');r=don.rng
    for y,w,d in((.0,8.6,6.4),(.75,7.0,5.2),(1.5,5.4,4.1)): [box(m,(x,y+.37,0),(w/3-.05,.76,d),'x',c*r.uniform(.72,.95),rot('y',r.uniform(-.8,.8))) for x in(-w/3,0,w/3)]
    box(m,(0,2.55,1.55),(2.6,.55,1.5),'x',c*1.05,tap=(.92,.9));box(m,(0,6.2,-.1),(3.5,8.6,1.5),'x',c,tap=(.86,.9));n=16
    for i in range(n):
        a,b=[2*math.pi*q/n for q in(i,i+1)];P=lambda q,R_,z:V(R_*math.sin(q),11.4+R_*math.cos(q),z);o1,o2=V(0,11.4,.72),V(0,11.4,-.92);m.tri(o1,P(a,2.55,.72),P(b,2.55,.72),c*1.02,'x');m.tri(o2,P(b,2.55,-.92),P(a,2.55,-.92),c*.8,'x');m.quad(P(a,2.55,.72),P(a,2.55,-.92),P(b,2.55,-.92),P(b,2.55,.72),c*r.uniform(.8,1.1),'x');m.quad(P(a,1.9,.80),P(b,1.9,.80),P(b,2.15,.80),P(a,2.15,.80),c*.66,'x')
    box(m,(0,11.4,.80),(.30,2.6,.10),'x',c*.62);box(m,(0,11.9,.80),(1.5,.28,.10),'x',c*.62);[box(m,(0,y,.72),(2.1-.2*(i%2),.14,.08),'x',c*.64) for i,y in enumerate((5.0,5.6,6.2,6.8))]
    if musgo>0:
        for i in range(int(95*musgo)):
            a=r.random();x,y,z=((r.uniform(-4.2,4.2),.78+.75*int(a*6),r.uniform(1.6,3.1)-.62*int(a*6)) if a<.33 else (r.uniform(-1.75,1.75),r.uniform(2.9,8),.78)) if a<.6 else (lambda q:(2.5*math.sin(q),11.4+2.5*math.cos(q),r.uniform(-.7,.7)))(r.uniform(-1.6,1.6));
            if (abs(x)<1.3 and 2.7<y<3.6) or (x>1.2 and y<3.2): continue   # limpo onde o anel fica e onde o lobo encosta a cabeca
            box(m,(x,y,z),(r.uniform(.3,.9),r.uniform(.10,.3),r.uniform(.2,.5)),'x',srgb(('#4d6a3a','#3c5730','#5f7a42')[i%3]),eul(r.uniform(-20,20),r.uniform(0,90),r.uniform(-20,20)),tap=(.6,.6))
    return static(m)
@unico
def _espadas(n=15):
    """as espadas fincadas em volta do tumulo"""
    L=[];r=don.rng
    for i in range(n):
        a=math.radians(100+160*(i+.5)/n)*1.0;d=r.uniform(7,15);x,z=d*math.sin(a+math.pi/2*0),-abs(d*math.cos(a))*.75;s=r.uniform(.34,.5)
        if abs(x)<5: x=math.copysign(5+r.uniform(0,2),x or 1)
        q,_=fincada(TUM+V(x,0,z+4),s,r.uniform(-16,16),r.uniform(0,180),r.uniform(1.5,4));L.append((q[0],q[1]*V(.62,.66,.70),q[2]))
    return join(*L)
@unico
def _mata(folha='#22382f',tronco='#2b2a30',n=34,r0=34,r1=62):
    """arvores altas em volta, abertas para a camera"""
    m=M();r=don.rng
    for i in range(n):
        a=math.radians(-118+236*(i+.5)/n)+math.pi;d=r.uniform(r0,r1);x,z=d*math.sin(a),d*math.cos(a)-4;h=r.uniform(20,34)*(.42 if abs(x-5)<20 and z<0 else 1.);w=r.uniform(1.0,1.9);R=eul(r.uniform(-4,4),0,r.uniform(-5,5));lathe(m,[(-.5,w*1.9),(1.4,w*1.1),(h*.55,w*.8),(h,w*.3)],'x',srgb(tronco)*r.uniform(.8,1.2),(x,0,z),R,seg=7)
        for j in range(5): q=r.uniform(.42,1.05)*h;b=r.uniform(3.4,6.2)*(.7 if h<15 else 1);lathe(m,[(-b*.45,b*.35),(-b*.1,b),(b*.35,b*.7),(b*.7,.3)],'x',srgb(folha)*r.uniform(.75,1.25),(x+r.uniform(-3.5,3.5),q,z+r.uniform(-3,3)),eul(r.uniform(-12,12),r.uniform(0,360),r.uniform(-12,12)),seg=7)
    return static(m)
@unico
def _relva(n=420,cores=('#35523f','#2b4636','#48694a'),r0=5,r1=30,alto=1.):
    m=M();r=don.rng
    for i in range(n):
        a,d=r.uniform(0,6.283),r0+(r1-r0)*r.random()**.7;q=V(d*math.sin(a),-.12,d*math.cos(a)-3)
        if abs(q[0])<4.6 and -18.5<q[2]<-11: continue
        for j in range(3): spike(m,q+V(r.uniform(-.35,.35),0,r.uniform(-.35,.35)),q+V(r.uniform(-.55,.55),alto*r.uniform(.5,1.25),r.uniform(-.5,.5)),.11,'x',srgb(cores[(i+j)%3]),4,.5)
    return static(m)
@unico
def _solo(c='#3d4a40',seed=23): return static(ground(c,95,50,seed,.22,15))
LUA_O,LUA_R=(9,50,-150),27
G['clareira']=dict(sun=(.28,.60,-.74),sunc=(.74,.90,1.28,.75),amb=((.070,.082,.105),(.155,.195,.285)),fog=((.115,.165,.255),.0082,(.024,.040,.086),.95),expo=1.34,bloom=.55)
@unico
def clareira(musgo=1.): return join(_solo(),_mata(),_relva(),_espadas(),put(tumulo_a(musgo),TUM))
@unico
def lua_c(e=2.3):
    """a lua enorme, com manchas"""
    m=M();o=V(*LUA_O);r=LUA_R;k=srgb('#dfe6f2');d=un(V(0,8,20)-o);x=un(np.cross(V(0,1,0),d));y=np.cross(d,x);P=lambda a,q,c=(0,0),z=0.:o+d*z+x*(c[0]+q*math.cos(a))*r+y*(c[1]+q*math.sin(a))*r
    for i in range(40): a,b=2*math.pi*i/40,2*math.pi*(i+1)/40;m.tri(o,P(a,1),P(b,1),k,'x',e)
    for cx,cy,q in((-.35,.30,.24),(.10,.48,.13),(.34,.10,.19),(-.12,-.22,.15),(.22,-.45,.21),(-.52,-.20,.12),(.58,.42,.10)):
        for i in range(12): a,b=2*math.pi*i/12,2*math.pi*(i+1)/12;m.tri(P(0,0,(cx,cy),.6),P(a,q,(cx,cy),.6),P(b,q,(cx,cy),.6),k*.80,'x',e*.80)
    return static(m)
FRENTE=lambda x=0.,y=9.,z=12.,k=1.,r=17:(x,y,z,.62*k,.74*k,1.0*k,r)   # luz fria perto da camera, para o pelo nao virar mancha
