"""Pecas de misterio (nasceram no video do colar de Dark Souls): o colar que brilha, a sombra de quem nao e retratado, microfones, presentes,
porta com grade, chefao, quadro de detetive, cofre, calendario, golem de cristal e portal."""
from duelo import *
from objetos import *
from gigantes import brilhinho,desmonta,pedras_de,poeirao,fumaca,chave,EM_PE
from bichos import passaro
import povo
OURO='#e3a02c'
# ---- o colar: corrente fina e pingente redondo, com o proprio brilho (o relevo aparece em qualquer luz)
@unico
def _pingente():
    """pingente de frente para +z, centro na origem, argola em cima; o verso liso, com duas frases gravadas"""
    m=M();c=srgb(OURO);es=c*.42;R=rot('x',90)
    lathe(m,[(-.09,.52),(-.07,.62),(.07,.64),(.13,.60),(.13,.50),(.07,.47)],'x',c,(0,0,0),R,seg=18,cols=[c*.9,c,c*1.12,c*1.1,es],cap=(0,0))
    for z,k,s in((.07,es*1.25,1),(-.091,c*.92,-1)):   # fundo da frente e verso
        for i in range(18): a,b=[(i+q)*math.pi/9 for q in(.5,1.5)];r=.48 if s>0 else .52;m.tri(V(0,0,z),V(r*math.sin(a),r*math.cos(a),z),V(r*math.sin(b),r*math.cos(b),z),k,'x')
    F=[(0,.36),(.13,.12),(.10,.02),(.22,.10),(.24,-.12),(.13,-.29),(0,-.33),(-.13,-.29),(-.24,-.12),(-.19,.04),(-.08,.00),(-.10,.16)]   # labareda em relevo
    for i in range(12): a,b=F[i],F[(i+1)%12];m.tri(V(0,-.12,.17),V(*a,.10),V(*b,.10),c*(1.25 if i%2 else 1.05),'x');m.quad(V(*a,.07),V(*b,.07),V(*b,.10),V(*a,.10),c*.7,'x')
    m.tri(V(-.09,-.27,.172),V(.09,-.27,.172),V(0,.02,.178),es,'x')
    for i in range(12): a=i*math.pi/6;box(m,(.555*math.sin(a),.555*math.cos(a),.135),(.05,.05,.03),'x',es,rot('z',-math.degrees(a)))
    r=np.random.default_rng(4)
    for y,w in((.24,.26),(.14,.36),(-.04,.40),(-.14,.38),(-.24,.28)):   # verso: a primeira frase, e a segunda
        x=-w
        while x<w-.03: l=min(w-x,r.uniform(.05,.14));box(m,(x+l/2,y,-.097),(l,.034,.014),'x',es);x+=l+.035
    for i in range(6):   # argola
        P=[V(.10*math.cos(q),.72+.10*math.sin(q),0) for q in(i*math.pi/3,(i+1)*math.pi/3)];d=P[1]-P[0];box(m,(P[0]+P[1])/2,(.05,np.linalg.norm(d)+.03,.07),'x',c,align(V(0,1,0),d))
    return static(m)
@unico
def _quebrado():
    """o outro colar: meio pingente de prata escura, com a borda partida"""
    m=M();c=srgb('#7d86a0');R=rot('x',90);n=9;Z=[(.05,.62),(.20,.38),(-.02,.20),(.16,.02),(-.06,-.20),(.10,-.42),(-.02,-.62)]
    P=[V(.63*math.cos(a),.63*math.sin(a),0) for a in np.linspace(math.pi/2,3*math.pi/2,n)];Q=[V(*Z[min(6,int(i*6/(n-1)+.5))],0) for i in range(n)]
    for i in range(n-1):
        for z,k in((.09,1.),(-.09,.8)): q=V(0,0,z);m.quad(P[i]+q,P[i+1]+q,Q[i+1]+q,Q[i]+q,c*k*(1+.12*(i%2)),'x')
        for A in(P,Q): m.quad(A[i]+V(0,0,.09),A[i+1]+V(0,0,.09),A[i+1]-V(0,0,.09),A[i]-V(0,0,.09),c*(.7 if A is P else 1.5),'x')
        a,b=P[i]*.86,P[i+1]*.86;m.quad(P[i]+V(0,0,.14),P[i+1]+V(0,0,.14),b+V(0,0,.14),a+V(0,0,.14),c*1.25,'x');m.quad(a+V(0,0,.14),b+V(0,0,.14),b+V(0,0,.09),a+V(0,0,.09),c*.6,'x')
    for i in range(6): p=[V(-.06+.10*math.cos(q),.72+.10*math.sin(q),0) for q in(i*math.pi/3,(i+1)*math.pi/3)];d=p[1]-p[0];box(m,(p[0]+p[1])/2,(.05,np.linalg.norm(d)+.03,.07),'x',c,align(V(0,1,0),d))
    return static(m)
def aceso(q,k=1.,cor=OURO):
    """a peca brilha sozinha, sem perder o relevo. k: 1 e o brilho de sempre, 3 quase branco"""
    T=q[0];n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9;f=.52+.30*np.abs(n@V(.45,.62,.64))+.34*np.abs(n@V(-.5,.3,.81))**6;h=min(1,max(0,(k-1)/2.2));C=q[1]*f[:,None]*(1+.25*h);C=C+(srgb('#fff0c4')-C)*h*.62
    return T,C,np.full(len(T),max(.02,min(k,1)*1.18+1.5*h))
def elos(P,w=.036,cor=OURO,k=1.,passo=.13):
    """corrente fina por uma lista de pontos: elos alternados"""
    P=[V(*p) for p in P];L=[0]
    for a,b in zip(P,P[1:]): L.append(L[-1]+np.linalg.norm(b-a))
    n=max(1,int(L[-1]/passo));m=M();c=srgb(cor);Q=[V(*[np.interp(L[-1]*i/n,L,[p[a] for p in P]) for a in range(3)]) for i in range(n+1)]
    for i in range(n):
        d=Q[i+1]-Q[i];l=np.linalg.norm(d)
        if l>1e-5: box(m,(Q[i]+Q[i+1])/2,(w*(1.75 if i%2 else .8),l*1.12,w*(.8 if i%2 else 1.75)),'x',c*(1.05 if i%2 else .72),align(V(0,1,0),d))
    return aceso(static(m),k,cor)
def pende(mao,comp=2.,x=0.,z=0.,yaw=0):
    """ponto do pingente pendurado em mao: x e z sao os graus do balanco para o lado e para a frente, no rumo yaw"""
    return V(*mao)+rot('y',yaw)@V(comp*math.sin(math.radians(x)),-comp*math.cos(math.radians(x))*math.cos(math.radians(z)),comp*math.sin(math.radians(z)))
def colar(mao,p,giro=0,s=1.,k=1.,R=None,queb=False,larg=.10,volta=0.):
    """colar segurado em mao, com o pingente em p. giro: para onde a frente olha; R troca a rotacao inteira; larg: distancia dos dois fios na mao;
    volta: um laco de corrente que sobra por cima da mao. Brilha igual em qualquer cena"""
    mao,p=V(*mao),V(*p);d=mao-p;l=np.linalg.norm(d)+1e-6
    if R is None: y=d/l;zf=rot('y',giro)@V(0,0,1);x=np.cross(y,zf);x/=np.linalg.norm(x)+1e-9;R=np.stack([x,y,np.cross(x,y)],1)
    g=lambda q:(q[0]*s@R.T+p,q[1],q[2]);a=p+R@V(0,.80*s,0);h=R[:,0]*larg;cor='#7d86a0' if queb else OURO;L=[g(aceso(_quebrado() if queb else _pingente(),k,cor))]
    if l>.9*s: L+=[elos([a,(a+mao+h)/2+h*.5,mao+h],.034*s,cor,k),elos([a,(a+mao-h)/2-h*.5,mao-h],.034*s,cor,k)]
    if volta: L.append(elos([mao+h,mao+h*2.4+V(0,volta*.6,0),mao+V(0,volta,0),mao-h*2.4+V(0,volta*.6,0),mao-h],.034*s,cor,k))
    return join(*L)
def colar_pescoco(W,k=1.,s=1.,y=5.35,g=None):
    """o colar no pescoco de quem usa as juntas W; devolve a malha e o centro do pingente"""
    A,b=W['spine'];g=g or (lambda p:p);f=lambda *p:g(A@V(*p)+b);P=[f(.62*math.sin(a),6.72-.55*max(0,math.cos(a)),.16+.80*math.cos(a)) for a in np.linspace(-2.3,2.3,9)];c=f(0,y,1.12);R=A;a=c+R@V(0,.8*s,0);L=[]
    return join((aceso(_pingente(),k)[0]*s@R.T+c,*aceso(_pingente(),k)[1:]),elos([P[4]*0+f(-.60,6.45,.72),a],.04*s,OURO,k),elos([f(.60,6.45,.72),a],.04*s,OURO,k),elos(P[:3],.04,OURO,k),elos(P[6:],.04,OURO,k)),c
def segura(q,comp=2.,x=0,z=0,yaw=0,n='R',k=1.,giro=None,s=1.,f=.30,p=None,**a):
    """poe o colar pendurado na mao n de quem posed() devolveu (q). Devolve a malha dos dois e o centro do pingente. p: forca o lugar do pingente"""
    h=palma(q[3],n,.14,f)[0];c=pende(h,comp,x,z,yaw) if p is None else V(*p);return join(q[:3],colar(h,c,yaw if giro is None else giro,s,k,**a)),c
def luz_colar(p,k=1.,t=0,r=4.2): f=k*(1+.05*math.sin(t*5.3)+.03*math.sin(t*13));return (p[0],p[1],p[2]+.5,1.75*f,1.10*f,.36*f,r)   # sempre o mesmo dourado
def raios(im,cam_,p,k,t,n=11,alc=.9,cor=(1.,.80,.42),miolo=1.):
    """raios de luz que saem do ponto p da cena. k: forca; alc: alcance em alturas de tela"""
    if k<.02: return im
    W,H=pecas.W,pecas.H;q=max(3,W//135);x0,y0=proj(*cam_,p)[0]/q;h,w=H//q,W//q;y,x=np.mgrid[0:h,0:w].astype(np.float32);dx,dy=x-x0,y-y0;d=np.hypot(dx,dy)/h;a=np.arctan2(dy,dx);r=np.random.default_rng(6);v=np.zeros_like(d)
    for i in range(n): c=2*math.pi*(i+r.uniform(-.3,.3))/n+t*(.10+.10*r.random())*(1 if i%2 else -1);l=r.uniform(.035,.13);v+=np.clip(1-np.abs((a-c+math.pi)%(2*math.pi)-math.pi)/l,0,1)*(.65+.35*math.sin(t*(3+4*r.random())+i))
    m=(v*np.clip(1-d/alc,0,1)**1.3+miolo*np.exp(-(d/.09)**2))*k;m=cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR)[...,None];im=im.astype(np.float32);return np.clip(im+(255-im)*np.clip(m*np.array(cor,np.float32),0,1),0,255).astype(np.uint8)
def confetinho(o,t,s=1.,cor='#ff4a36',giro=0):
    """um confete so"""
    R=eul(t*210+giro,t*95,t*130);w,h=.20*s,.33*s;X=[V(*o)+R@V(*v) for v in((-w,-h,0),(w,-h,.05*s),(w,h,0),(-w,h,.05*s))];c=srgb(cor);k=.75+.35*abs((R@V(0,0,1))@V(.3,.6,.74));return np.array([[X[0],X[1],X[2]],[X[0],X[2],X[3]]]),np.array([c*k,c*k*.86]),np.full(2,1.25)
# ---- quem nao e retratado aparece em sombra: um recorte escuro na parede, com os bracos um tom acima para o gesto ser lido
povo.TIPOS['vulto']=povo._t('#8a8a8a','#808080',('#808080','#909090','#707070','#808080'),'curto',None,None,'casaco',1.,1.)
def vulto(t,o,z,s=2.,pose=None,cor='#0a0c14',cor2='#1d2130',yaw=0,cab=1.,**k):
    """sombra de uma pessoa generica na parede do plano z. o=(x,y dos pes). k: hand, maos, pulso de morador()"""
    q,I_=povo.morador('vulto',povo.vive('vulto',t) if pose is None else pose,'neutro',(0,0,0),yaw,t,**k);n=len(povo._corpo('vulto')[0]);J_=povo._corpo('vulto')[2];br=np.zeros(len(q[2]),bool);br[:n]=np.isin(J_,('armL','armR','foreL','foreR','handL','handR'))
    T=q[0]*s+V(o[0],o[1],0);Z=T[...,2];T[...,2]=z+.012*(Z-Z.min())/max(1e-6,np.ptp(Z))*4;C=np.where(br[:,None],srgb(cor2),srgb(cor));return (T,C,np.full(len(C),.001)),lambda p:np.array([p[0]*s+o[0],p[1]*s+o[1],z+.06])
CRUZA=dict(hand=(('R',(.42,5.0,1.15)),('L',(-.42,5.25,1.0))),maos='punho')   # bracos cruzados
def micro(o,alvo,s=1.,cabo_=6.):
    """microfone de haste: a cabeca em o, apontado para alvo"""
    d=V(*alvo)-V(*o);d/=np.linalg.norm(d);R=align(V(0,1,0),d);m=M();lathe(m,[(-cabo_,.13),(-1.2,.15)],'x',srgb('#4a4148'),seg=6);return put(join(microfone(),static(m)),V(*o)-R@V(0,1.75*s,0),s=s,R=R)
MURO='#6d7689'   # pedra fria, para o dourado saltar
pecas.G.update(frio=dict(sun=(-.45,.75,.55),sunc=(.50,.58,.80,.55),amb=((.085,.09,.13),(.17,.19,.28)),fog=((.045,.050,.085),.013,(.018,.020,.040),.9),expo=1.3,bloom=.55),
 estudio=dict(sun=(.2,.9,.4),sunc=(.16,.18,.26,.4),amb=((.05,.05,.075),(.085,.095,.14)),fog=((.022,.024,.042),.012,(.010,.011,.022),.9),expo=1.35,bloom=.6),
 dia_=dict(sun=(-.5,.7,.45),sunc=(1.0,.86,.62,.6),amb=((.16,.14,.14),(.26,.28,.36)),fog=((.62,.52,.42),.0035,(.30,.36,.50),.9),expo=1.05,bloom=.4),
 quadro=dict(sun=(.3,.8,.6),sunc=(.30,.28,.34,.4),amb=((.07,.055,.055),(.13,.12,.16)),fog=((.030,.020,.022),.0045,(.016,.012,.018),.9),expo=1.3,bloom=.5),
 cristal=dict(sun=(.25,.75,.55),sunc=(.50,.52,.70,.5),amb=((.07,.08,.14),(.17,.18,.30)),fog=((.12,.12,.25),.0085,(.045,.045,.11),.9),expo=1.4,bloom=.55),
 mesa_=dict(sun=(.3,.8,.6),sunc=(.36,.32,.34,.4),amb=((.07,.055,.05),(.14,.12,.14)),fog=((.03,.022,.022),.004,(.018,.013,.018),.9),expo=1.3,bloom=.5),
 achou=dict(sun=(-.35,.7,.55),sunc=(1.05,.74,.42,.5),amb=((.10,.075,.055),(.20,.16,.15)),fog=((.10,.065,.05),.006,(.05,.03,.035),.9),expo=1.3,bloom=.5))
# ---- os presentes do comeco
@unico
def balcao(n=5,passo=3.,cor='#7d8296'):
    """balcao de pedra ao longo de x, tampo em y=4, com n almofadas vermelhas. Devolve a malha; o meio de cada almofada fica em lugar_presente(i,n,passo)"""
    r=don.rng;m=M();c=srgb(cor);w=n*passo+1.6;k=int(w/2.2)
    for i in range(k):
        for y in range(2): box(m,(-w/2+w*(i+.5+.0*(y%2))/k,.85+1.7*y,0),(w/k-.07,1.64,3.),'x',c*r.uniform(.72,.96))
    for i in range(k-1): box(m,(-w/2+w*(i+.5)/(k-1),3.68,.05),(w/(k-1)-.05,.62,3.7),'x',c*r.uniform(1.,1.18))
    for i in range(n):
        x,_,z=lugar_presente(i,n,passo);v=srgb('#8e1f26');box(m,(x,4.16,z),(2.0,.34,1.9),'x',v,tap=(.86,.86));box(m,(x,4.05,z),(2.16,.14,2.06),'x',v*.6)
        for a in(-1,1):
            for b in(-1,1): lathe(m,[(-.1,.03),(0,.12),(.1,.03)],'x',srgb('#d9a13c'),(x+a*1.02,4.08,z+b*.97),seg=5)
    return static(m)
def lugar_presente(i,n=5,passo=3.): return V((i-(n-1)/2)*passo,4.34,.15)
@unico
def chave_ouro(): return put(put(chave(),(0,0,.585)),(0,0,0),0,1/1.319,EM_PE.T)   # em pe: a argola em cima, os dentes virados para +x. 2.6 de altura, centro na origem
@unico
def _bomba():
    m=M();c=srgb('#3b3140');lathe(m,[(-.80,.16),(-.62,.52),(-.25,.78),(.15,.80),(.52,.58),(.72,.30)],'x',c,seg=11);lathe(m,[(.66,.30),(.92,.27)],'x',srgb('#8a5a30'),seg=8);lathe(m,[(-.10,.83),(.10,.83)],'x',srgb('#b07a3a'),seg=11,cap=(0,0));lathe(m,[(-.1,.83),(.1,.83)],'x',srgb('#b07a3a')*.8,(0,0,0),rot('x',90),seg=11,cap=(0,0))
    P=[V(0,.9,0),V(.05,1.12,.02),V(.16,1.30,.03),V(.31,1.40,.02)];[box(m,(a+b)/2,(.07,np.linalg.norm(b-a)+.03,.07),'x',srgb('#d8c8a0'),align(V(0,1,0),b-a)) for a,b in zip(P,P[1:])];return static(m)
def bomba(o,t,k=1.,s=1.):
    """bomba de fogo. k: quanto o pavio solta de faisca (0 apagado)"""
    p=V(*o)+V(.31,1.42,.02)*s;r=np.random.default_rng(int(t*24));L=[put(_bomba(),o,20,s)]
    if k>.03:
        n=int(26*k);T=[]
        for i in range(n): d=r.normal(size=3);d/=np.linalg.norm(d);l=r.uniform(.2,.95)*k*s;e=np.cross(d,V(.3,.5,.8));e*=.025*s/np.linalg.norm(e);q=p+d*l;T.append([q-e,q+e,p+d*l*.45])
        L+=[(np.array(T),np.tile(srgb('#ffd27a'),(n,1)),np.full(n,3.2)),flame(p-V(0,.1,0),t,.20*s*k),motes(t,int(16*k),p+V(0,1.1*s,0),(1.3*s,2.4*s,1.3*s),5,'#ffb050',.045*s,2.2,3.,.3)]
    return join(*L)
@unico
def anel():
    m=M();c=srgb('#b9bcc8')
    for i in range(14): a,b=[V(.42*math.cos(q),.42*math.sin(q),0) for q in(2*math.pi*i/14,2*math.pi*(i+1)/14)];d=b-a;box(m,(a+b)/2,(.13,np.linalg.norm(d)+.05,.20),'x',c,align(V(0,1,0),d))
    lathe(m,[(-.05,.16),(.10,.21),(.26,.05)],'x',srgb('#a8232c'),(0,.44,0),seg=6);return static(m)
@unico
def luneta():
    """binoculo de latao, com as lentes para +z"""
    m=M();c,d=srgb('#a87a3c'),srgb('#4a3428')
    for s in(-1,1): lathe(m,[(-.55,.24),(-.35,.27),(.15,.30),(.16,.38),(.62,.42)],'x',d,(s*.40,0,0),rot('x',90),seg=10,cols=[c,d,c,c]);lathe(m,[(.55,.33),(.56,.30)],'x',srgb('#9fc0d8'),(s*.40,0,0),rot('x',90),seg=10)
    box(m,(0,.05,.0),(.5,.16,.34),'x',c);return static(m)
@unico
def etiqueta(txt,larg=2.5,h=.42,cor='#e6d8b8'):
    """etiqueta de papel presa num barbante, frente para +z; o furo na origem, o papel para baixo"""
    m=M();c=srgb(cor);w=larg/2;m.quad(V(-w,-1.35,0),V(w,-1.35,0),V(w,-.35,0),V(-w,-.35,0),c,'x');m.quad(V(-w,-.35,0),V(w,-.35,0),V(.22,-.02,0),V(-.22,-.02,0),c*1.05,'x');m.quad(V(-w,-1.35,-.03),V(w,-1.35,-.03),V(w,-.35,-.03),V(-w,-.35,-.03),c*.6,'x')
    lathe(m,[(.0,.09),(.03,.09)],'x',srgb('#a8342a'),(0,-.18,0),rot('x',90),seg=8);q=letras(txt,h,.02,'#3a1d14');f=(larg*.86)/np.ptp(q[0][...,0]);return join(static(m),put(q,(0,-.86-h*min(1,f)/2,.03),0,min(1,f)))
# ---- a porta que so a chave abre, e o tesouro atras dela
@unico
def _folha_grade(w=4.4,h=10.6):
    """folha de porta com janela de grade na altura dos olhos e fechadura; dobradica em x=0"""
    m=M();c=srgb('#6a432c');fe=srgb('#4a4a58');y0,y1,x0,x1=7.1,9.2,.85,3.55
    for i in range(5):
        a,b=w*i/5+.03,w*(i+1)/5-.03;k=c*don.rng.uniform(.82,1.12);dentro=b>x0 and a<x1
        for p,q in(((0,y0),(y1,h)) if dentro else ((0,h),)): box(m,((a+b)/2,(p+q)/2,0),(b-a,q-p,.36),'x',k)
    for y in(1.6,5.9,9.8): box(m,(w/2,y,0),(w,.42,.48),'x',fe);[lathe(m,[(0,.11),(.07,.05)],'x',fe*1.8,(x,y,.24),rot('x',90),seg=6) for x in(.35,1.3,2.2,3.1,4.0)]
    for x in(x0,x1): box(m,(x,(y0+y1)/2,0),(.24,y1-y0+.4,.5),'x',fe)
    for y in(y0,y1): box(m,((x0+x1)/2,y,0),(x1-x0+.3,.24,.5),'x',fe)
    for i in range(3): lathe(m,[(y0,.09),(y1,.09)],'x',fe*1.3,(x0+(x1-x0)*(i+1)/4,0,0),seg=6)
    box(m,(3.75,4.7,.24),(.8,1.3,.10),'x',srgb('#b98a3c'));lathe(m,[(0,.16),(.04,.16)],'x',srgb('#120d0c'),(3.75,4.85,.29),rot('x',90),seg=9);box(m,(3.75,4.6,.31),(.12,.34,.04),'x',srgb('#120d0c'));return static(m)
FECHADURA=V(1.55,4.78,.34)   # buraco da fechadura, com a porta fechada
@unico
def _vao(cor='#6d7689'):
    m=M();blocos(m,-22,22,-.4,26,0,cor,8,(-2.3,2.3,-.5,10.8),(1.7,2.5),(2.8,4.8));c=srgb(cor)
    for s in(-1,1): box(m,(s*2.75,5.2,.1),(.9,10.9,1.0),'x',c*1.22)
    for i in range(5): box(m,(-2.5+1.25*i,11.2,.12),(1.2,1.0,1.05),'x',c*(1.32 if i==2 else 1.18))
    r=np.random.default_rng(3);f=srgb('#4a4a55')
    for i in range(14):
        for j in range(9): x,z=-25+3.6*i,-7.2+3.6*j;m.quad(V(x+.05,0,z+3.55),V(x+3.55,0,z+3.55),V(x+3.55,0,z+.05),V(x+.05,0,z+.05),f*r.uniform(.84,1.14),'x',v=.03)
    m.quad(V(-40,-.06,40),V(40,-.06,40),V(40,-.06,-20),V(-40,-.06,-20),f*.45,'x')
    for a,b in((V(-6,0,-7),V(6,0,-7)),(V(-6,0,-7),V(-2.4,0,-.6)),(V(6,0,-7),V(2.4,0,-.6))): m.quad(a,b,b+V(0,12,0),a+V(0,12,0),c*.8,'x')
    return static(m)
def porta_grade(ab=0.): """parede com o vao, e a folha aberta ab graus para dentro""";return join(_vao(),put(_folha_grade(),(-2.2,0,0),ab))
@unico
def tesouro():
    """monte de moedas com um bau aberto, atras da porta"""
    r=don.rng;m=M();L=[];c=srgb('#ffbf3c');lathe(m,[(0,2.6),(.8,1.9),(1.5,.9),(1.8,.1)],'x',c*.8,seg=11,sz=.8);w=srgb('#6a3e26');box(m,(0,1.7,-.6),(3.0,1.5,1.7),'x',w);box(m,(0,2.5,-.6),(2.7,.25,1.4),'x',c)
    lathe(m,[(-1.5,.9),(1.5,.9)],'x',w*1.2,(0,3.0,-1.5),rot('z',90)@rot('y',0),seg=8,sz=.7);[box(m,(x,1.75,-.6),(.22,1.6,1.8),'x',c) for x in(-1.2,0,1.2)];q=static(m);k=np.abs(q[1]-c*.8).max(1)<.35;L.append((q[0],q[1],np.where(q[1][:,0]>.45,1.35,0.)))
    for i in range(46): a=r.uniform(0,6.283);d=r.uniform(.6,2.7);L.append(put(lum(moeda(.26),1.5),(d*math.sin(a),max(.1,1.55-.55*d)+r.uniform(0,.12),d*.8*math.cos(a)),R=eul(r.uniform(-40,40),r.uniform(0,360),r.uniform(-40,40))))
    return join(*L)
# ---- o chefao (desenho original): barrigudo, de chifres e clava, nas juntas do Donecker
@unico
def _chefao():
    m=M();p,p2,pl,o_,f=[srgb(c) for c in('#8a5a4c','#a87866','#4a3630','#e8dcc0','#5b4a44')];HC,HR=don.HC,don.HR*V(1.02,1.,1.02);n,ns=7,12
    G_=[[HC+HR*V(math.cos(a)*math.sin(b),math.sin(a),math.cos(a)*math.cos(b)) for b in(2*math.pi*i/ns for i in range(ns))] for a in(-math.pi/2+math.pi*k/n for k in range(n+1))]
    for k in range(n):
        for i in range(ns): m.quad(G_[k][i],G_[k][(i+1)%ns],G_[k+1][(i+1)%ns],G_[k+1][i],p,'head',v=.03)
    for s in(-1,1):
        P=[V(s*.8,8.85,.1),V(s*1.7,9.35,.1),V(s*2.15,10.2,.25),V(s*1.85,11.0,.5)]
        for i,(a,b,r) in enumerate(zip(P,P[1:],(.40,.31,.20))): d=b-a;lathe(m,[(-.05,r),(np.linalg.norm(d),r*.74 if i<2 else .02)],'head',o_*(1-.10*(i%2)),a,align(V(0,1,0),d),seg=6)
        spike(m,(s*.36,7.12,1.05),(s*.50,7.72,1.42),.15,'head',o_,5,1.);spike(m,(s*1.12,8.0,.0),(s*2.0,8.25,-.2),.34,'head',p*.85,4,.5)
    for i in range(7): spike(m,(-.6+.2*i,9.0,.3-.05*abs(i-3)),(-.75+.25*i,9.7,-.5),.22,'head',pl,4,.6)
    lathe(m,[(3.7,1.5),(4.3,2.05),(5.1,2.15),(5.9,1.75),(6.6,1.35),(7.1,.7)],'spine',p,seg=12,sz=.95);lathe(m,[(3.95,1.15),(4.5,1.55),(5.3,1.52),(5.95,.95)],'spine',p2,(0,0,.44),seg=12,sz=1.14,cap=(0,0));lathe(m,[(-.03,.14),(.03,.10)],'spine',p*.5,(0,4.75,2.24),rot('x',90),seg=7)
    lathe(m,[(3.0,1.35),(3.9,1.75),(4.4,1.95)],'hips',f,seg=10,sz=.95)
    for i in range(13): q=2*math.pi*i/13;spike(m,(1.85*math.sin(q),4.2,1.8*math.cos(q)),(2.0*math.sin(q),2.5-.4*(i%3),1.95*math.cos(q)),.5,'hips',(f if i%2 else pl),4,.4)
    for i in range(9): q=math.radians(-70+17.5*i);spike(m,(1.35*math.sin(q),6.75,1.1*math.cos(q)),(1.6*math.sin(q),6.1,1.45*math.cos(q)),.14,'spine',o_,4,.8)
    for s,n_ in((-1,'R'),(1,'L')):
        x=s*.62;lathe(m,[(2.5,.60),(3.4,.85),(4.4,.75)],'thigh'+n_,p,(x*1.3,0,0),seg=8);lathe(m,[(.6,.50),(1.7,.66),(2.7,.62),(2.75,.3)],'shin'+n_,p*.92,(x*1.35,0,0),seg=8);box(m,(x*1.35,.32,.35),(1.15,.64,1.9),'foot'+n_,p*.8,tap=(.8,.6),shift=(0,-.2));[box(m,(x*1.35+.36*k,.16,1.36),(.28,.30,.3),'foot'+n_,o_) for k in(-1,0,1)]
        Rz=rot('z',s*13);S=V(s*1.12,6.3,0);lathe(m,[(-1.25,.52),(-.4,.74),(.25,.72),(.55,.3)],'arm'+n_,p,S,Rz,seg=8);at=S+Rz@V(0,-1.16,0);lathe(m,[(-1.15,.50),(-.45,.66),(.1,.5)],'fore'+n_,p,at,Rz,seg=8);lathe(m,[(-1.1,.58),(-.7,.68)],'fore'+n_,f*.8,at,Rz,seg=8)
        [box(m,(0,0,0),(1,1,1),'hand'+n_,p2) for _ in range(12)]
    return static(m)+(np.array(m.j),)
@unico
def clava():
    """tronco com cravos: o punho na origem, a cabeca para +y"""
    m=M();w=srgb('#6e4a30');lathe(m,[(-.8,.22),(.8,.24),(2.2,.50),(3.8,.92),(4.9,.98),(5.4,.6)],'x',w,seg=8,cols=[w*.7,w*.9,w,w*1.1,w*1.2])
    for i in range(11): a=i*2.4;y=2.8+.22*i;r=.62+.09*(y-2.8)*2;p=V(r*math.sin(a),y,r*math.cos(a));spike(m,p,p*V(1.75,1,1.75)+V(0,.1,0),.17,'x',srgb('#8f8a92'),5,1.)
    return static(m)
def chefao(pose,face='bravo',o=(0,0,0),yaw=0,t=0,s=2.4,hand=None,maos='punho',pulso=None,arma=None,voz=0,R=None):
    """o chefao em pe na origem dele, olhando para +z. arma=(mao, direcao): a clava. Devolve a malha e dict(W, g, ponta)"""
    T,C,E,Jn=_chefao();W=mats(pose,(0,0,0),yaw)
    for h in(() if not hand else (hand,) if isinstance(hand[0],str) else hand): reach(W,h[0],W['spine'][0]@V(*h[1])+W['spine'][1])
    for n,x in(pulso or {}).items(): vira(W,n,*x)
    mp={n:dedos((maos.get(n) if isinstance(maos,dict) else maos) or 'solta',t,.4,i*2) for i,n in enumerate('LR')};I_={'W':W};L=[]
    if arma: n,d=arma;empunha(W,n,d);mp[n]=dedos('punho');c,_=palma(W,n,.12);R_=align(V(0,1,0),W['root'][0]@(V(*d)/np.linalg.norm(d)));L.append(put(clava(),c,R=R_));I_['ponta']=c+R_@V(0,4.6,0)
    e=expr(face) if isinstance(face,str) else dict(face);c=(t+.7)%2.9;pk=max(0,1-abs(c-.3)/.09);e['pal']=e['pal'] if e['pal']>=.9 else e['pal']+(1-e['pal'])*pk;ft,fc=don.rosto(e,voz,.2,srgb('#8a5a4c'),srgb('#e0a030'),srgb('#35241f'));o_=np.empty_like(T)
    for j in W:
        i=Jn==j
        if i.any(): q=mao(1 if j=='handL' else -1,mp[j[-1]])[0] if j[:4]=='hand' else T[i];q=(q-(cm:=q.mean((0,1))))*1.35+cm if j[:4]=='hand' else q;o_[i]=q@W[j][0].T+W[j][1]
    q=join((o_,C,E),(ft@W['head'][0].T+W['head'][1],fc,np.zeros(len(ft))),*L);R=I if R is None else R;g=lambda p:np.asarray(p,float)@R.T*s+V(*o);I_['g']=g
    if 'ponta' in I_: I_['ponta']=g(I_['ponta'])
    return (g(q[0]),q[1],q[2]),I_
# ---- o quadro de detetive
def _rabisco(m,k,o,s,r,ti):
    """desenho simples num papel: porta, chave, colar, interrogacao, chefe, montanha, texto, seta"""
    p=lambda x,y,w,h,g=0,c=ti:box(m,(o[0]+x*s,o[1]+y*s,o[2]+(.03 if c is ti else .05)),(w*s,h*s,.02),'x',c,rot('z',g))
    if k==0: p(0,-.05,.9,1.2);p(0,-.05,.66,.98,0,srgb('#cbb98f'));p(.18,-.1,.12,.12,0,ti*1.01)
    elif k==1: [p(.34*math.cos(a),.34+.34*math.sin(a),.12,.34,math.degrees(a)) for a in np.arange(6)*math.pi/3];p(0,-.34,.12,.85);p(.16,-.62,.26,.12)
    elif k==2: [p(.42*math.cos(a),-.18+.42*math.sin(a),.10,.30,math.degrees(a)) for a in np.arange(9)*2*math.pi/9];p(-.16,.55,.07,.62,14);p(.16,.55,.07,.62,-14);p(0,-.18,.2,.3)
    elif k==3: [p(x,y,w,h,g) for x,y,w,h,g in((-.26,.46,.14,.3,25),(0,.62,.5,.14,0),(.28,.42,.14,.36,-15),(.10,.14,.14,.36,-40),(0,-.14,.14,.3,0),(0,-.5,.18,.18,0))]
    elif k==4: p(0,0,.8,.7);p(-.42,.5,.16,.5,30);p(.42,.5,.16,.5,-30);p(-.2,.08,.16,.12,0,srgb('#cbb98f'));p(.2,.08,.16,.12,0,srgb('#cbb98f'))
    elif k==5: p(-.2,-.1,.12,1.0,-32);p(.32,-.1,.12,1.0,32);p(0,-.52,1.2,.10)
    elif k==6: [p(-.08*(i%2),.6-.24*i,1.0-.25*r.random(),.09) for i in range(6)]
    else: p(-.1,0,.95,.13);p(.34,.14,.42,.13,-40);p(.34,-.14,.42,.13,40)
def _folhas(n=560,seed=6):
    """papeis do quadro em volta do centro: (x, y, largura, altura, giro, desenho)"""
    r=np.random.default_rng(seed);L=[];g=2.62
    for i in range(-15,16):
        for j in range(-19,20):
            if abs(i)<=1 and abs(j)<=1: continue
            L.append((i*g+r.uniform(-.45,.45),j*g*1.12+r.uniform(-.45,.45),r.uniform(1.7,2.5),r.uniform(1.9,2.8),r.uniform(-13,13),int(r.integers(8)),r.random()))
    return sorted(L,key=lambda q:math.hypot(q[0],q[1]))
@unico
def quadro_pistas():
    """quadro de cortica sem fim, coberto de papeis, no plano z=0 com o centro na origem. O colar de verdade fica pendurado no meio (por fora desta malha)"""
    r=don.rng;m=M();co=srgb('#8a5a34')
    for i in range(-11,11):
        for j in range(-12,12): m.quad(V(i*4,j*4,-.12),V(i*4+4,j*4,-.12),V(i*4+4,j*4+4,-.12),V(i*4,j*4+4,-.12),co*r.uniform(.80,1.05),'x',v=.03)
    for k,(x,y,w,h,g,d,a) in enumerate(_folhas()):
        z=.02+.018*(k%9);R=rot('z',g);c=srgb(('#d8c69c','#e4d6b4','#cbb488','#d9b98a','#b9c0ae')[k%5])*(.8+.3*a);F=lambda u,v,e=0:V(x,y,z)+R@V(u*w/2,v*h/2,e);m.quad(F(-1,-1),F(1,-1),F(1,1,.05),F(-1,1),c,'x',v=.02);n=len(m.t)
        if math.hypot(x,y)<44: _rabisco(m,d,(0,0,0),min(w,h)*.62,r,srgb('#8e1f22') if a>.82 else srgb('#3a2a24'));Q=np.array(m.t[n:],float)@R.T+V(x,y,z);m.t[n:]=[list(q) for q in Q]
        box(m,F(0,.86,.10),(.22,.22,.2),'x',srgb(('#b3202a','#d9a13c','#3f6a7a')[k%3]))
    return static(m)
@unico
def fios_pistas(n=54,alcance=60.):
    """fio vermelho do colar (centro) ate os papeis, e de papel em papel"""
    r=np.random.default_rng(3);F=[f for f in _folhas() if math.hypot(f[0],f[1])<alcance];m=M();c=srgb('#c81e26');al=lambda f:V(f[0],f[1]+f[3]*.43,.34)
    def fio(a,b,w=.05): d=b-a;box(m,(a+b)/2,(w,np.linalg.norm(d),w),'x',c*r.uniform(.8,1.1),align(V(0,1,0),d))
    for i in range(n): a=2*math.pi*i/n+r.uniform(-.05,.05);d=r.uniform(4,alcance);f=min(F,key=lambda f:math.hypot(f[0]-d*math.cos(a),f[1]-d*math.sin(a)));q=al(f);u=q[:2]/np.linalg.norm(q[:2]);fio(V(u[0]*.72,u[1]*.72,.5),q,.055)
    for i in range(150): f=F[r.integers(len(F))];g=min((h for h in F if h is not f),key=lambda h:abs(math.hypot(h[0]-f[0],h[1]-f[1])-r.uniform(3,7)));fio(al(f),al(g),.04)
    return static(m)
def enrolado(W,t,voltas=5,k=1.,cor='#c81e26',w=.09):
    """fio vermelho enrolado no corpo do Donecker, do peito ate a cintura, com uma ponta solta"""
    A,b=W['spine'];n=int(voltas*18*k);P=[]
    for i in range(n+1): a=2*math.pi*i/18;y=6.35-2.5*i/(voltas*18);r=1.62+.16*math.sin(i*1.7)+.22*math.sin(a*.31);P.append(A@V(r*math.sin(a),y+.34*math.sin(a*.83+1),r*.86*math.cos(a)+.05)+b)
    m=M();c=srgb(cor)
    for i in range(len(P)-1): d=P[i+1]-P[i];box(m,(P[i]+P[i+1])/2,(w,np.linalg.norm(d)+.05,w),'x',c*(1 if i%2 else .84),align(V(0,1,0),d))
    return static(m)
def rolo(o,k,larg=2.4,alto=12.,yaw=0,seed=2,t=0):
    """pergaminho que se desenrola para baixo a partir de o. k 0..1"""
    r=np.random.default_rng(seed);m=M();c,ti=srgb('#e2d3ab'),srgb('#4a3428');h=alto*k;n=max(2,int(h/.5));f=lambda y:V(0,-y,.12*math.sin(y*.9+t*2)*min(1,y/3))
    for i in range(n): a,b=f(h*i/n),f(h*(i+1)/n);x=V(larg/2,0,0);m.quad(b-x,b+x,a+x,a-x,c*(1-.05*(i%2)),'x',v=.02)
    y=.55
    while y<h-.2: w=larg*r.uniform(.5,.82);p=f(y);box(m,p+V(-(larg*.84-w)/2,0,.03),(w,.10,.02),'x',ti);y+=.34
    lathe(m,[(-larg/2-.2,.16+.30*(1-k)),(larg/2+.2,.16+.30*(1-k))],'x',c*.9,f(h)+V(0,-.12,.06),rot('z',90),seg=9);lathe(m,[(-larg/2-.3,.13),(larg/2+.3,.13)],'x',srgb('#8a5a34'),(0,.05,0),rot('z',90),seg=7);return put(static(m),o,yaw)
def papeis_ar(t,n,c0,size,seed=3,vel=2.2,sz=.8,giro=1.):
    """folhas soltas caindo devagar, numa caixa de tamanho size em volta de c0"""
    r=np.random.default_rng(seed);T=[];C=[];h=size[1]
    for i in range(n):
        p=r.uniform(-.5,.5,3)*V(*size);a=r.uniform(0,6.28);y=(p[1]+h/2-t*vel*r.uniform(.7,1.3))%h-h/2;q=V(*c0)+V(p[0]+1.1*math.sin(t*1.9+a),y,p[2]+.6*math.cos(t*1.5+a));R=eul(55*math.sin(t*2.1*giro+a),a*57+t*40*giro,48*math.cos(t*1.7*giro+a*2));w,g=sz*.8,sz;X=[q+R@V(*v) for v in((-w,-g,0),(w,-g,0),(w,g,0),(-w,g,0))];c=srgb(('#e4d6b4','#d8c69c','#cbb488','#d9b98a')[i%4])*(.72+.36*abs((R@V(0,0,1))@V(.4,.7,.6)));T+=[[X[0],X[1],X[2]],[X[0],X[2],X[3]]];C+=[c,c*.95]
    return np.array(T),np.array(C),np.zeros(len(T))
@unico
def monte(r0=5.4,alto=4.4,n=260,seed=5):
    """monte de papeis do quadro, com o alto na origem do eixo y=alto"""
    r=np.random.default_rng(seed);m=M();[lathe(m,[(0,r0*.92),(alto*.45,r0*.62),(alto*.85,r0*.25),(alto*.96,.02)],'x',srgb('#a88f66'),seg=11)]
    f=lambda d:alto*max(0,1-(d/r0))**.86
    for i in range(n):
        a=r.uniform(0,6.283);d=r0*1.04*math.sqrt(r.random());p=V(d*math.sin(a),f(d)+.10,d*math.cos(a));R=rot('y',math.degrees(a))@rot('x',38*min(1,d/r0*1.6)+r.uniform(-20,20))@rot('z',r.uniform(-16,16))@rot('x',-90)@rot('z',r.uniform(0,360));w,h=r.uniform(.6,1.),r.uniform(.8,1.2);c=srgb(('#e4d6b4','#d8c69c','#cbb488','#d9b98a','#b9c0ae')[i%5])*r.uniform(.8,1.08);F=lambda u,v,e=0:p+R@V(u*w,v*h,e);m.quad(F(-1,-1),F(1,-1),F(1,1,.12),F(-1,1),c,'x',v=.03);k=len(m.t)
        if i%2: _rabisco(m,int(r.integers(8)),(0,0,0),w*.95,r,srgb('#8e1f22') if i%7==0 else srgb('#3a2a24'));Q=np.array(m.t[k:],float)@R.T+p;m.t[k:]=[list(q) for q in Q]
    c=srgb('#c81e26')
    for i in range(16): a,b=[V(d*math.sin(q),f(d)+.32,d*math.cos(q)) for q,d in((r.uniform(0,6.28),r.uniform(.6,r0*.9)) for _ in range(2))];d=b-a;box(m,(a+b)/2+V(0,.25,0),(.07,np.linalg.norm(d),.07),'x',c,align(V(0,1,0),d))
    return static(m)
# ---- cofre e calendario
@unico
def _cofre():
    m=M();c,d,o_=srgb('#4d5064'),srgb('#33364a'),srgb('#c08f3a');w,h,p,e=5.6,5.6,4.4,.42
    for x in(-1,1): box(m,(x*(w/2-e/2),h/2,0),(e,h,p),'x',c)
    for y in(e/2,h-e/2): box(m,(0,y,0),(w,e,p),'x',c*(.9 if y<1 else 1.12))
    box(m,(0,h/2,-p/2+e/2),(w,h,e),'x',d*.8);box(m,(0,2.5,-.2),(w-.8,.16,p-1.),'x',o_*.6)
    for x in(-1,1):
        for y in(.55,h-.55): lathe(m,[(0,.17),(.10,.08)],'x',o_,(x*(w/2-.2),y,p/2),rot('x',90),seg=7)
        box(m,(x*(w/2-.7),-.12,1.4),(.8,.3,.8),'x',d);box(m,(x*(w/2-.7),-.12,-1.4),(.8,.3,.8),'x',d)
    a=static(m);m=M();L_=w-2*e;box(m,(L_/2,h/2,0),(L_,h-2*e,.5),'x',c*1.18);box(m,(L_/2,h/2,.28),(L_-.7,h-2*e-.7,.10),'x',c*.92);[box(m,(L_+.12,y,-.02),(.42,.42,.26),'x',o_) for y in(1.5,2.8,4.1)];b=static(m)
    m=M()
    for i in range(16): p_,q=[V(1.0*math.cos(x),1.0*math.sin(x),.35) for x in(2*math.pi*i/16,2*math.pi*(i+1)/16)];d_=q-p_;box(m,(p_+q)/2,(.17,np.linalg.norm(d_)+.05,.17),'x',o_,align(V(0,1,0),d_))
    for i in range(4): box(m,(0,0,.32),(.15,2.0,.13),'x',o_*.85,rot('z',45*i))
    lathe(m,[(0,.30),(.48,.24)],'x',o_*1.15,(0,0,0),rot('x',90),seg=9);return a,b,static(m)
def cofre(o,ab=0.,roda=0.,yaw=0,s=1.,dentro=None):
    """cofre de ferro com volante, frente para +z. ab: graus de porta aberta; roda: graus do volante; dentro: malha guardada na prateleira"""
    a,b,v=_cofre();v=put(v,(2.38,2.8,.34),0,1.,rot('z',roda));return put(join(a,put(join(b,v),(-2.38,0,2.0),-ab),dentro),o,yaw,s)
MESES=('JANEIRO','FEVEREIRO','MARÇO','ABRIL','MAIO','JUNHO','JULHO','AGOSTO','SETEMBRO','OUTUBRO','NOVEMBRO','DEZEMBRO')
@unico
def _pagina(i,w=5.2,h=5.6):
    """folha do mes i, pendurada: o alto na origem"""
    m=M();c,ti,ve=srgb('#eadfc2'),srgb('#4a342a'),srgb('#a3262a');m.quad(V(-w/2,-h,0),V(w/2,-h,0),V(w/2,0,0),V(-w/2,0,0),c,'x',v=.01);m.quad(V(w/2,-h,-.02),V(-w/2,-h,-.02),V(-w/2,0,-.02),V(w/2,0,-.02),c*.72,'x',v=.01);box(m,(0,-.92,.01),(w-.3,1.45,.03),'x',ve);r=np.random.default_rng(i)
    for k in range(30):
        x,y=-2.05+.68*(k%7),-2.25-.68*(k//7);box(m,(x,y,.015),(.40,.40,.02),'x',ti*(1.7 if (k*7+i)%5 else 1.1));k<r.integers(20,30) and [box(m,(x,y,.03),(.56,.07,.02),'x',ve,rot('z',g)) for g in(45,-45)]
    q=letras(MESES[i],.92,.03,'#fbeecb');f=min(1,(w-.8)/np.ptp(q[0][...,0]));return join(static(m),put(q,(0,-.92-.46*f,.05),0,f))
@unico
def _tabua():
    m=M();w=srgb('#5a3a28');box(m,(0,-2.75,-.22),(6.0,6.5,.28),'x',w);box(m,(0,.12,.02),(5.7,.42,.5),'x',w*1.4);[lathe(m,[(-.34,.13),(.34,.13)],'x',srgb('#c08f3a'),(x,.05,.22),seg=7) for x in(-1.7,1.7)];return static(m)
def calendario(o,x,meses,s=1.,yaw=0,cai_=()):
    """calendario de parede: x = quantas folhas ja viraram (2.4: a terceira esta no meio da virada). meses: lista de indices de MESES
    cai_: [segundos] desde que cada folha arrancada comecou a cair"""
    i=min(len(meses)-1,int(x));f=x-i if i<len(meses)-1 else 0;L=[_tabua()]+([put(_pagina(meses[i+1]),(0,0,.02))] if f>0 else [])
    a=sm(f)*172;q=_pagina(meses[i])
    if f<=0: L.append(put(q,(0,0,.06)))
    else:
        T=q[0].copy();g=np.clip(-T[...,1]/5.6,0,1);b=np.radians(a*(.55+.45*g)+26*math.sin(math.pi*f)*g);y=T[...,1].copy();z=T[...,2];T[...,1]=y*np.cos(b)+z*np.sin(b)*0;T[...,2]=.10-y*np.sin(b)+z*np.cos(b);k=f>.86;L.append((T*(1 if not k else 1),q[1],q[2]))
    return put(join(*L),o,yaw,s)
# ---- a falsa vitoria: golem de cristal, portal e o lago
@unico
def _golem():
    """gigante de cristal, feito de blocos soltos (para desmonta() partir)"""
    r=don.rng;m=M();a,b,c=srgb('#5f9cc4'),srgb('#8fd0ea'),srgb('#3a6490')
    def cr(o,l,w,R=I,k=a,n=6): lathe(m,[(-l*.5,w*.35),(-l*.22,w),(l*.25,w*.92),(l*.5,w*.12)],'x',k*r.uniform(.8,1.2),V(*o)+r.normal(0,.03,3),R@eul(*r.uniform(-7,7,3)),seg=n,cap=(1,1))
    cr((0,9.6,0),4.4,2.3,rot('z',4),a,7);cr((0,6.6,0),3.2,1.6,I,c);cr((-1.3,10.8,.4),3.,1.2,rot('z',34),b);cr((1.5,10.6,.3),3.,1.2,rot('z',-38),b);cr((0,13.2,.5),2.3,1.05,I,b)
    for s in(-1,1):
        cr((s*3.1,10.6,0),2.8,1.25,rot('z',s*70),a);cr((s*4.1,8.3,.3),3.6,.95,rot('z',s*12),c);cr((s*4.5,5.4,.9),3.8,1.25,rot('z',s*5),a);cr((s*1.4,3.6,0),4.2,1.05,rot('z',s*6),a);cr((s*1.6,1.1,.3),2.5,1.2,I,c)
        for i in range(3): cr((s*(2.4+.7*i),12.2-.3*i,-.5),2.6-.4*i,.42,rot('z',-s*(20+22*i)),b,5)
    n=len(m.t);[box(m,(s*.38,13.3,1.38),(.34,.20,.16),'x',srgb('#eaffff'),rot('z',s*-14)) for s in(-1,1)];q=static(m);q[2][n:]=2.6;return q
def golem(t,x=-1,o=(0,0,0),yaw=0,s=1.,seed=3,forca=1.4,rumo_=(0,1.5,-2.)):
    """x: segundos desde que se partiu (antes de 0, inteiro)"""
    q=_golem();e=q[2].copy();T=q[0]
    if x<=0: T=T+V(0,.12*math.sin(t*1.6),0)
    q=desmonta((T,q[1],e),x,seed,forca,0.,rumo_,g=15.);d=np.cross(q[0][:,1]-q[0][:,0],q[0][:,2]-q[0][:,0]);d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;br=np.abs(d@V(.5,.7,.5))**14;C=q[1]+srgb('#d8f6ff')*br[:,None]*.6;return put((q[0],C,q[2]),o,yaw,s)
def portal(o,t,k=1.,r=4.4,yaw=0,cor=('#120a2a','#3b2a86','#8f9bff'),e=1.):
    """passagem escura: um redemoinho em pe. k: 0 fechado, 1 aberto; e: brilho da borda"""
    if k<=.02: return None
    n,h=44,9;m=M();c0,c1,c2=[srgb(c) for c in cor];R_=r*sm(k);P=lambda i,j:(lambda f:V(R_*f*(1+.05*math.sin(i*2*math.pi/n*5+t*5)*f)*math.sin(2*math.pi*i/n+2.6*(1-f)-t*1.5*(1.6-f)),R_*1.18*f*(1+.05*math.cos(i*2*math.pi/n*4-t*4)*f)*math.cos(2*math.pi*i/n+2.6*(1-f)-t*1.5*(1.6-f)),-1.6*(1-f)**2))(j/h);E=[]
    G_=[[P(i,j) for i in range(n)] for j in range(h+1)]
    for j in range(h):
        for i in range(n):
            f=(j+.5)/h;b=.5+.5*math.sin(i*2*math.pi*4/n+j*.55);c=c0*(1-f)+c1*f*(.35+1.1*b);c=c+c2*max(0,f-.72)*(1.6*e)*(.5+.7*b);m.tri(G_[j][i],G_[j][(i+1)%n],G_[j+1][(i+1)%n],c,'x');m.tri(G_[j][i],G_[j+1][(i+1)%n],G_[j+1][i],c*.93,'x');E+=[1.+e*1.1*max(0,f-.7)]*2
    q=static(m);q[2][:]=E;r_=np.random.default_rng(4);T=[];w=np.arange(int(40*k))
    for i in w: a=r_.uniform(0,6.283)-t*(1.2+r_.random());d=R_*(1.05+.42*((r_.random()-t*.35)%1));s=.05+.08*r_.random();p=V(d*math.sin(a),d*1.18*math.cos(a),.1+.5*r_.random());T.append([p+V(s*2.4*math.cos(-a),s*2.4*math.sin(-a),0),p+V(0,s,0),p-V(0,s,0)])
    return put(join(q,(np.array(T),np.tile(c2,(len(T),1)),np.full(len(T),2.2*e+.01)) if len(T) else None),o,yaw)
def lago(t,x0=-40,x1=40,z0=-50,z1=6,cor='#2c4a5c',onda=None,nx=34,nz=30):
    """agua parada, com reflexo quebrado. onda=(ponto, segundos): anel que se abre"""
    X=np.linspace(-1,1,nx);X=(np.sign(X)*np.abs(X)**1.5+1)/2*(x1-x0)+x0;Z=np.linspace(z0,z1,nz);gx,gz=np.meshgrid(X,Z);y=.05*np.sin(gx*.9+t*1.3)+.05*np.sin(gz*1.3-t*1.1+gx*.3)
    if onda: d=np.hypot(gx-onda[0][0],gz-onda[0][2]);y=y+.35*np.exp(-((d-onda[1]*7)/1.4)**2)*max(0,1-onda[1]/2.2)
    P=np.stack([gx,y,gz],-1);a,b,c,d=P[:-1,:-1],P[:-1,1:],P[1:,1:],P[1:,:-1];T=np.concatenate([np.stack([a,b,c],2).reshape(-1,3,3),np.stack([a,c,d],2).reshape(-1,3,3)]);n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);n/=np.linalg.norm(n,axis=1,keepdims=True);h=np.abs(n@V(.1,.98,.17));g=np.clip((h-.965)/.035,0,1)**2
    return T,srgb(cor)*(.72+.75*g[:,None]),np.zeros(len(T))
@unico
def portao(cor='#6d7689'):
    """portao de pedra fechado, com um encaixe redondo no meio (do tamanho certo para dar esperanca). Frente em z=0, 13 x 19"""
    r=don.rng;m=M();c=srgb(cor);R=rot('x',90)
    for s in(-1,1):
        for y in range(6): box(m,(s*2.72,1.55+3.05*y,-.5),(5.34,2.98,1.),'x',c*r.uniform(.70,.86))
        for y in range(7): box(m,(s*6.2,1.3+2.75*y,-.1),(1.6,2.68,1.8),'x',c*r.uniform(1.0,1.2))
        for i in range(4): a=math.radians(20+40*i-60);box(m,(s*(4.0*math.cos(a)),8.+4.0*math.sin(a),.08),(.34,1.5,.2),'x',c*1.15,rot('z',s*math.degrees(a)))
    box(m,(0,19.6,-.1),(14.2,1.5,2.),'x',c*1.18)
    for a,b,z,k in((2.9,2.45,.10,1.15),(1.75,1.35,.16,1.3),(.80,.66,.20,1.45)):
        for i in range(24): p,q=2*math.pi*i/24,2*math.pi*(i+1)/24;P=lambda d,x,e:V(d*math.sin(x),8.+d*math.cos(x),e);m.quad(P(a,p,z),P(a,q,z),P(b,q,z),P(b,p,z),c*k,'x');m.quad(P(a,p,z),P(a,q,z),P(a,q,0),P(a,p,0),c*k*.7,'x');m.quad(P(b,p,z),P(b,q,z),P(b,q,0),P(b,p,0),c*k*.5,'x')
    for i in range(16): p,q=2*math.pi*i/16,2*math.pi*(i+1)/16;m.tri(V(0,8,.02),V(.66*math.sin(p),8+.66*math.cos(p),.02),V(.66*math.sin(q),8+.66*math.cos(q),.02),c*.28,'x')
    return static(m)
@unico
def letras_soltas(txt,h=2.,prof=.7,cor=OURO,e=0.,cor2=None,vao=.10):
    """uma malha por letra, com o pe em y=0: lista de (malha, x do centro), com a palavra centrada em 0"""
    L=[letras(c,h*(1. if c not in 'ÇQJ' else 1.12),prof,cor,e=e,cor2=cor2) for c in txt];w=[np.ptp(q[0][...,0]) for q in L];x=-(sum(w)+vao*h*(len(w)-1))/2;S=[]
    for q,l in zip(L,w): S.append((q,x+l/2));x+=l+vao*h
    return S
