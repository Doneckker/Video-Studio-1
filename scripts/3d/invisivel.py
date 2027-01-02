"""Bloodborne, a criatura que so aparece com conhecimento: criatura e mao gigante, igreja com a rua, cidade de torres, olho do canto, gota de conhecimento, vitrola e berco (feito para bloodborne-invisivel)"""
import cv2
import pecas
from pecas import *
from duelo import chapeu,no_chapeu,letras
from bichos import elipsoide
from povo import lampiao
PELE='#3a4150'
# ---- a criatura (a menor das Amygdalas do jogo): cabeca em casulo de grade, muitos olhos, seis bracos compridos e ossudos
def tubo(m,P,r,c,seg=6):
    """canos retos emendados: P pontos, r um raio por ponto"""
    for i,(a,b) in enumerate(zip(P,P[1:])): a,b=V(*a),V(*b);lathe(m,[(0,r[i]),(np.linalg.norm(b-a),r[i+1])],'x',c,a,align(V(0,1,0),b-a),seg=seg)
def mangueira(m,P,r,c,seg=5):
    """tubo curvo sem emenda: cada anel e dividido com o seguinte"""
    P=np.array(P,float);T=np.gradient(P,axis=0);A=[[p+align(V(0,1,0),t)@V(q*np.sin(a),0,q*np.cos(a)) for a in np.linspace(0,2*np.pi,seg,endpoint=False)] for p,t,q in zip(P,T,r)]
    for a,b in zip(A,A[1:]):
        for i in range(seg): j=(i+1)%seg;m.quad(a[i],a[j],b[j],b[i],c,'x')
def nos(m,P,r,c,seg=6,n=1.4):
    """osso com nos: cada trecho afina no meio e engrossa nas juntas"""
    for i,(a,b) in enumerate(zip(P,P[1:])):
        a,b=V(*a),V(*b);L=np.linalg.norm(b-a);p,q=r[i],r[i+1]
        lathe(m,[(-p*.5,p*.6),(0,p*n),(.11*L,p*.98),(.32*L,p*.66),(.55*L,(p+q)*.38),(.76*L,q*.84),(.93*L,q*1.02),(L,q*n*.9)],'x',c,a,align(V(0,1,0),b-a),seg=seg)
@unico
def cabeca_c(n=24,semente=5):
    """origem no pescoco. n: 0 a 24, quantos olhos ja acesos (acendem um por um)"""
    acesos=n/24;m=M();r=np.random.default_rng(semente);c=srgb(PELE);N=9;L=8;O=V(0,.3,2.5)
    def P(u,f,k=1.): w=np.cos(f)*(1+.26*np.sin(f));return O+V(2.25*w*np.sin(u),3.7*np.sin(f),2.05*w*np.cos(u))*k
    F=np.radians(np.linspace(-66,70,L));no=[[(2*np.pi*(j+.5*(i%2))/N+r.uniform(-.19,.19),F[i]+r.uniform(-.1,.1)*(0<i<L-1)) for j in range(N)] for i in range(L)]
    lathe(m,[(3.7*np.sin(f)*.84,2.1*np.cos(f)*(1+.26*np.sin(f))*.84) for f in np.radians(np.linspace(-80,82,7))],'x',srgb('#141922'),O,seg=10,cap=(1,1))
    for i in range(L-1):
        for j in range(N):
            for q in(j,(j+(1 if i%2 else -1))%N):
                if 0<i<L-2 and r.random()<.13: continue
                tubo(m,[P(*no[i][j]),P(*no[i+1][q])],[r.uniform(.2,.4),r.uniform(.2,.4)],c*r.uniform(.75,1.2),5)
    for f,s in((F[-1],1),(F[0],-1)): lathe(m,[(0,1.05),(.42,.5)],'x',c*.9,P(0,f)*V(0,1,0)+V(0,-.1*s,O[2]),align(V(0,1,0),V(0,s,0)),seg=8,cap=(0,1))
    H=[(i,j) for i in range(1,L-1) for j in range(N)];H=[h for h in H if abs((2*np.pi*(h[1]+.5*(h[0]%2)+.5)/N+np.pi)%(2*np.pi)-np.pi)<1.95 and r.random()<.86];r.shuffle(H)
    for k,(i,j) in enumerate(H):
        u=2*np.pi*(j+.5*(i%2)+.5)/N;p=P(u,F[i],.83);d=P(u,F[i])-O;d=d/np.linalg.norm(d);R=align(V(0,1,0),d);u+=r.uniform(-.1,.1);q=r.uniform(.28,.68)*(.72+.28*np.cos(F[i]));a=k<acesos*len(H)
        z0=len(m.e);lathe(m,[(0,q),(q*.62,q*.78),(q*.95,q*.3)],'x',srgb('#ffd98a' if k%3 else '#f2b75a') if a else srgb('#4a4f58'),p,R,seg=7,cap=(0,1));m.e[z0:]=[.95 if a else 0]*(len(m.e)-z0)
        lathe(m,[(q*.9,q*.36),(q*1.07,q*.28)],'x',srgb('#1d130c'),p,R,seg=6,cap=(0,1))
    for _ in range(64):
        u=r.uniform(-np.pi,np.pi);f=r.uniform(-.15,1.35) if abs(u)>.9 else r.uniform(.75,1.35);p=P(u,f);d=p-O;d=d/np.linalg.norm(d)+V(0,.25,-.15);spike(m,p,p+d*r.uniform(.7,1.7),.075,'x',c*.6)
    for k in range(15):
        u=-2.2+4.4*k/14+r.uniform(-.12,.12);f=r.uniform(-1.15,-.75);p=P(u,f,.97);l=r.uniform(4.5,8.5);s,z=np.sin(u),np.cos(u);w=r.uniform(-.9,.9);a=r.uniform(1.6,4.2);Q=[p+V(s*a*t+w*np.sin(4.8*t),-l*(t-.16*a/4.2*t**3),(1.1+1.3*max(z,0))*t+.45*np.sin(5*t+k)) for t in np.linspace(0,1,8)]
        mangueira(m,Q,[.42,.34,.28,.23,.18,.13,.08,.02],c*r.uniform(.72,1.05))
    return static(m)
@unico
def tronco_c():
    m=M();c=srgb(PELE);r=np.random.default_rng(3);lathe(m,[(0,.9),(1.4,1.6),(3.,1.15),(5.2,.95),(7.4,1.5),(9.6,2.3),(11.6,2.35),(13,1.5),(14.2,.9)],'x',c,(0,8,1.6),seg=9,sz=.75)
    for i in range(8): box(m,(0,10.2+1.45*i,2.75+.1*i),(.46,.85,.75),'x',c*1.25,rot('x',-14))
    for i in range(6):   # costelas
        for s in(-1,1): w=[1.1,1.7,2.1,2.3,2.2,1.9][i];y=14.2+1.1*i;tubo(m,[(s*.25,y,2.9),(s*w*.75,y-.25,2.75),(s*w*1.08,y-.75,1.7)],[.2,.19,.12],c*1.12,4)
    tubo(m,[(0,20.6,1.5),(0,21.8,2.6),(0,22.,3.6)],[1.15,1.,.9],c*.9)
    for _ in range(26): p=V(r.uniform(-1.6,1.6),r.uniform(15,21.5),2.4);spike(m,p,p+V(p[0]*.45,r.uniform(.3,1.2),r.uniform(.6,1.5)),.08,'x',c*.6)
    for s in(-1,1):
        nos(m,[(s*.8,8.9,1.4),(s*4.1,5.6,2.9),(s*3.5,1.0,.9)],[.62,.42,.30],c*.95)
        for f in(-.8,0,.8): tubo(m,[(s*3.5,1.,.9),(s*3.7+f*.9,-.3,1.3),(s*3.8+f*1.3,-1.5,.7)],[.24,.17,.04],c*.85,4)
    return static(m)
@unico
def braco_c(i,R=4.6):
    """braco i (0 a 5; par = lado esquerdo da tela) abracando uma torre de meia largura R"""
    m=M();c=srgb(PELE);s=1 if i%2 else -1;k=i//2;y=20.2-3.1*k;e=V(s*(R+2.9+.5*k),y+3.4-2.7*k,1.9);p=V(s*(R+.75),y+.4-3.5*k,-R*.55)
    nos(m,[(s*(1.5-.4*k),y,1.5),e,p],[.72,.52,.38],c*(1.12-.07*k),7)
    for f in(-1.2,-.6,0,.6,1.2): a=p+V(s*.15,1.0*f,1.5);b=p+V(-s*.35,1.7*f-.2,3.1+.2*abs(f));g=p+V(-s*2.1,2.0*f-.5,R*.55+1.05);nos(m,[p,a,b],[.20,.17,.13],c*.9,5,1.5);tubo(m,[b,g],[.15,.03],c*.8,4)
    return static(m)
def criatura(bracos=range(6),giro=0,acesos=1.,inclina=10,corpo_=1.,cab=1.,R=4.6,tomba=0):
    """agarrada na frente de uma torre de meia largura R (base na origem, 27 de altura). bracos: quais aparecem, ou {i: 0..1}; giro, inclina e tomba: cabeca; acesos: olhos; corpo_ e cab: 0..1 quanto ja apareceram"""
    k=bracos if isinstance(bracos,dict) else {i:1. for i in bracos};L=[braco_c(i,R) if v>=1 else parcial(braco_c(i,R),v,i) for i,v in k.items() if v>.01]
    if corpo_>.01: L.append(tronco_c() if corpo_>=1 else parcial(tronco_c(),corpo_,7))
    if cab>.01: q=put(cabeca_c(round(24*max(0,min(1,acesos)))),(0,22.3,2.6),s=1.12,R=rot('y',giro)@rot('x',inclina)@rot('z',tomba));L.append(q if cab>=1 else parcial(q,cab,9))
    return join(*L) if L else None
@unico
def _gaiola(f,um,ext):
    m=M();c=srgb(PELE);elipsoide(m,(0,0,0),(3.1,1.15,3.1),'x',c,5,10);lathe(m,[(-.4,2.2),(1.6,1.2),(3.,.9)],'x',c*.9,(0,.6,0),seg=8)
    for i in range(6):
        a=math.radians(60*i+30);d=V(math.sin(a),0,math.cos(a));A=[(2.4,-.3),(5.9,-.9),(8.9,-4.2),(10.0,-8.6)];B=[(2.4,-.3),(5.0,-2.4),(5.0,-7.0),(1.1,-10.4)];k=f
        P=[d*(x*(1-k)+X*k)+V(0,y*(1-k)+Y*k,0) for (x,y),(X,Y) in zip(A,B)]
        if i==um: P=[P[0],P[0]+(d*2.2+V(0,-1.6,0)),P[0]+d*2.9+V(0,-4.2-ext*.5,0),P[0]+d*2.5+V(0,-6.4-ext,0)]
        nos(m,P[:3],[.78,.62,.48],c*(1.12-.05*i),7,1.35);tubo(m,[P[2],P[3]],[.52,.06],c*.8,6)
    return static(m)
def gaiola(f=0.,um=-1,ext=0.):
    """mao gigante com a palma na origem e seis dedos para baixo. f: 0 aberta, 1 fechada como uma gaiola (raio 5, altura 10). um: dedo (0 a 5) que desce sozinho, ext unidades"""
    return _gaiola(round(float(f),2),um,round(float(ext),1))
def braco_g(a,b,c_,r=(1.5,1.1,.9)):
    """braco gigante ossudo: ombro, cotovelo e pulso"""
    m=M();nos(m,[a,b,c_],r,srgb(PELE),8);return static(m)
# ---- a igreja da torre e a rua
@unico
def _igreja():
    m=M();c=srgb('#6a6174');d=srgb('#3a4152');w=srgb('#3a2620');r=np.random.default_rng(4);box(m,(0,9,-9),(17,18,18),'x',c*.8)
    for i in range(12):
        for j in range(7):
            x0=max(-8.5,-8.5+2.7*j-1.35*(i%2));x1=min(8.5,-8.5+2.7*(j+1)-1.35*(i%2))
            if x1-x0>.3: box(m,((x0+x1)/2,.75+1.5*i,.1),(x1-x0-.08,1.42,.5),'x',c*r.uniform(.82,1.16))
    m.tri(V(-9.4,17.2,.3),V(9.4,17.2,.3),V(0,28.7,.3),c*.95,'x')
    for s in(-1,1): m.quad(V(s*9.6,17,1.2),V(0,28.8,1.2),V(0,28.8,-18.6),V(s*9.6,17,-18.6),d,'x');box(m,(s*8.7,7,.6),(1.6,14,2),'x',c*1.1);spike(m,(s*8.7,14,.6),(s*8.7,17,.6),1.1,'x',d)
    def arco(x,y,l,h,z,co,e=0): P=[(-l,0),(l,0),(l,h*.6),(l*.6,h*.85),(0,h),(-l*.6,h*.85),(-l,h*.6)];[m.tri(V(x,y+h*.4,z),V(x+a[0],y+a[1],z),V(x+b[0],y+b[1],z),co,'x',e) for a,b in zip(P,P[1:]+P[:1])]
    arco(0,0,2.5,7.4,.42,c*.55);arco(0,0,2.,6.7,.5,w);arco(0,10.4,2.5,10.2,.42,c*.5);arco(0,10.8,2.,9.3,.5,srgb('#ffb347'),.9)
    for x in(-.7,.7): box(m,(x,15,.56),(.22,8.4,.12),'x',w)
    for y in(13.2,15.8): box(m,(0,y,.56),(3.9,.22,.12),'x',w)
    X=13.6;box(m,(X,21,-4),(9,42,9),'x',c*.92)
    for y in(13,27,41.5): box(m,(X,y,-4),(10,1.2,10),'x',c*1.15)
    for i in range(28):
        for j in range(4):
            x0=max(-4.5,-4.5+2.6*j-1.3*(i%2));x1=min(4.5,-4.5+2.6*(j+1)-1.3*(i%2));y=.75+1.5*i
            if x1-x0>.3: box(m,(X+(x0+x1)/2,y,.5),(x1-x0-.07,1.42,.16),'x',c*r.uniform(.80,1.12))
        q=r.uniform(-3.2,3.2);box(m,(X+4.55,1.5+1.5*i,-4+q),(.14,1.3,2.3),'x',c*r.uniform(.8,1.12))
    arco(X,32,1.7,7,.72,srgb('#15131a'));lathe(m,[(42,7.4),(58,.2)],'x',d,(X,0,-4),seg=4);return put(static(m),(-13.6,0,-.55))
POSTES=((9.5,9.),(-21,9.),(24,12.))
@unico
def poste(alt=9.,cor='#ffb55a',e=2.4):
    """poste de rua de ferro com lampiao aceso; base na origem"""
    m,l=M(),M();k=srgb('#26262f');lathe(m,[(0,.7),(.5,.62),(.7,.3),(alt*.5,.2),(alt*.52,.3),(alt*.54,.18),(alt,.15)],'x',k,seg=7);lathe(m,[(alt,.55),(alt+.18,.62)],'x',k,seg=6);lathe(m,[(alt+1.6,.78),(alt+2.3,.08)],'x',k,seg=6)
    for i in range(6): a=math.pi*(2*i+1)/6;box(m,(.56*math.sin(a),alt+.9,.56*math.cos(a)),(.07,1.5,.07),'x',k)
    lathe(l,[(alt+.25,.3),(alt+.9,.42),(alt+1.5,.28)],'x',srgb(cor),seg=7);q=static(l);return join(static(m),lum(q,e))
@unico
def rua_i(luz=1):
    """a rua da torre: igreja (torre em x=0, frente em z=0), casas dos dois lados, calcamento ate z=58 e torres ao fundo"""
    r=np.random.default_rng(8);m,l=M(),M();c=srgb('#55505c')
    for i in range(-22,23):
        for k in range(-1,38):
            a=V(i*1.9+(.6 if k%2 else 0),r.uniform(-.05,.04),k*1.5);m.quad(a,a+[1.8,0,0],a+[1.8,0,1.42],a+[0,0,1.42],c*r.uniform(.72,1.12),'x',v=.03)
    for i in range(-8,9):
        for k in range(-5,8): m.quad(V(i*8-4,-.16,k*8),V(i*8+4,-.16,k*8),V(i*8+4,-.16,k*8+8),V(i*8-4,-.16,k*8+8),c*.45,'x')
    L=[_igreja()]
    for x,w,h,s,z in((11.6,9,15,21,-1.),(21.2,9.4,19,34,-2.),(31.2,9.6,14,47,-.5),(41,9.4,18,12,-2.),(-29,10,18,58,-1.5),(-39.2,9.6,14,73,-.5),(-49,9.6,19,16,-2.)): a,b=casa(w,h,s,1);L+=[put(a,(x,0,z))]+([lum(put(b,(x,0,z)),1.05)] if len(b[2]) else [])
    for i,(x,z,h,w) in enumerate(((-18,-46,58,4),(13,-52,70,5),(27,-44,50,3.8),(-34,-50,66,4.6),(42,-58,62,4.4),(-4,-70,84,5.4))): torre(m,x,z,h,w,i*3+1,'#44445a',l)
    L+=[static(m),lum(static(l),1.)]
    if luz: L+=[put(poste(),(x,0,z)) for x,z in POSTES]
    return join(*L)
def luz_i(t,k=1.,cor=(3.0,1.5,.55),n=2):
    """as luzes dos postes da rua, com o tremor da chama"""
    return [(x,9.9,z+.4,*[v*k*(1+.05*math.sin(t*9+i*2)) for v in cor],9) for i,(x,z) in enumerate(POSTES[:n])]
G.update(
 rua_noite=dict(sun=(-.35,.7,.6),sunc=(.52,.58,.88,.25),amb=((.08,.07,.095),(.17,.18,.29)),fog=((.040,.040,.068),.0042,(.022,.026,.055),.7),expo=1.3,bloom=.55),
 rua_roxa=dict(sun=(-.35,.7,.6),sunc=(.58,.44,.86,.25),amb=((.10,.06,.12),(.22,.15,.32)),fog=((.085,.045,.115),.0062,(.050,.022,.080),.8),expo=1.32,bloom=.65),
 lua_verm=dict(sun=(.1,.45,-.8),sunc=(1.10,.36,.30,.3),amb=((.13,.06,.07),(.34,.15,.17)),fog=((.19,.052,.055),.0046,(.085,.020,.030),.85),expo=1.3,bloom=.6),
 breu_i=dict(sun=(.3,.7,.5),sunc=(.20,.22,.34,.4),amb=((.045,.04,.055),(.085,.085,.13)),fog=((.018,.018,.030),.012,(.010,.010,.018),.9),expo=1.35,bloom=.65),
 jardim_i=dict(sun=(-.45,.62,.55),sunc=(.74,.72,.80,.35),amb=((.12,.12,.13),(.25,.26,.34)),fog=((.34,.36,.42),.0105,(.17,.19,.26),.9),expo=1.18,bloom=.5),
 pesadelo_i=dict(sun=(.35,.7,.4),sunc=(.55,.52,.62,.4),amb=((.09,.08,.11),(.22,.21,.30)),fog=((.215,.20,.27),.0088,(.115,.10,.165),.9),expo=1.42,bloom=.5))
# ---- a cidade de torres, vista do alto
TORRES=((-17,-10,40,4.6),(15,-16,50,4.6),(-34,-34,56,4.6),(36,-30,44,4.6),(-3,-46,66,4.6),(20,-62,60,4.6),(-22,-70,72,4.6))
@unico
def cidade_i():
    """telhados e torres quadradas ate o horizonte, com rua livre em x=0. As torres que recebem criatura estao em TORRES: (x, z da frente, altura, meia largura)"""
    r=np.random.default_rng(12);m,l=M(),M();c=srgb('#5c5668');d=srgb('#343a4c');L=[]
    for x,z,h,w in TORRES:
        box(m,(x,h/2,z-w),(2*w,h,2*w),'x',c*r.uniform(.85,1.1))
        for i in range(int(h/2.2)):
            for j in range(4): box(m,(x-w+1.15+2.3*j+(.5 if i%2 else -.1),1.1+2.2*i,z+.02),(2.1,2.05,.14),'x',c*r.uniform(.78,1.12))
        for y in(.3,.72,.99): box(m,(x,h*y,z-w),(2*w+1,1.1,2*w+1),'x',c*1.15)
        lathe(m,[(h,w*1.6),(h+w*3,.2)],'x',d,(x,0,z-w),seg=4)
    for k in range(7):
        for s in(-1,1):
            for j in range(3+k//2):
                x=s*(11+10.2*j+r.uniform(-.6,.6));z=8-13*k
                if any(abs(x-X)<w+5 and -12<z-Z<8 for X,Z,_,w in TORRES): continue
                a,b=casa(9.2,r.uniform(12,20),int(r.integers(90)),1);L+=[put(a,(x,0,z))]+([lum(put(b,(x,0,z)),1.)] if len(b[2]) else [])
    for i in range(9): x=-64+16*i+r.uniform(-4,4);torre(m,x,-104+r.uniform(-8,8),r.uniform(46,92),r.uniform(3.4,5),i*3+1,'#3e4054',l)
    for i in range(-10,11):
        for k in range(-16,6): m.quad(V(i*6-3,0,k*6),V(i*6+3,0,k*6),V(i*6+3,0,k*6+6),V(i*6-3,0,k*6+6),srgb('#4a4652')*r.uniform(.75,1.1),'x')
    return join(static(m),lum(static(l),1.),*L)
def nas_torres(k,t,s=1.,giro=None,acesos=1.):
    """as criaturas da cidade. k: funcao(i) -> 0..1, quanto a da torre i ja apareceu"""
    L=[]
    for i,(x,z,h,w) in enumerate(TORRES):
        v=k(i)
        if v>.01: L.append(put(criatura({j:min(1,max(0,v*2-j*.15)) for j in range(6)},(14*math.sin(t*.6+i*1.7) if giro is None else giro(i)),acesos if acesos<1 else min(1,v*1.2),10,v,v),(x,h-29,z+.15),s=s))
    return join(*L) if L else None
# ---- o olho no canto da tela: desenho nosso, o fio do video
def olho_i(im,ab,num=None,al=1.,cx=900,cy=212,s=188,veia=0.,cor=(255,200,104),olha=0.,bate_=0.,treme=0.,t=0):
    """olho de luz desenhado na tela (coordenadas de 1080). ab: abertura 0..1; num: numero ao lado; veia 0..1; olha: -1..1; bate_: pulso 0..1 quando o numero muda; treme: px"""
    if al<.01: return im
    k=pecas.W/1080;cx+=treme*math.sin(t*47);cy+=treme*math.cos(t*39);s=s*(1+.14*bate_);q=2;B=int(s*1.9*k*q);o=B/2;lay=Image.new('L',(B,B),0);ma=Image.new('L',(B,B),0);iris=Image.new('L',(B,B),0);d,dm,di=[ImageDraw.Draw(x) for x in(lay,ma,iris)]
    w=s*k*q/2;X=np.linspace(-1,1,33);cu=(1-np.abs(X)**2.1);up=[(o+w*x,o-w*.78*ab*c-w*.02) for x,c in zip(X,cu)];lo=[(o+w*x,o+w*(.16+.30*ab)*c) for x,c in zip(X,cu)];lw=max(2,int(s*.036*k*q))
    dm.polygon(up+lo[::-1],fill=255);rr=w*.43;ix=o+olha*w*.24;iy=o-w*.10*ab+w*.07;di.ellipse((ix-rr,iy-rr,ix+rr,iy+rr),outline=255,width=int(lw*1.25));di.ellipse((ix-rr*.36,iy-rr*.80,ix+rr*.36,iy+rr*.80),fill=255)
    for j in range(12): a=2*math.pi*j/12;di.line((ix+rr*.62*math.cos(a),iy+rr*.62*math.sin(a),ix+rr*.86*math.cos(a),iy+rr*.86*math.sin(a)),fill=170,width=max(1,lw//2))
    d.line(up,fill=255,width=lw,joint='curve');d.line(lo,fill=255,width=lw,joint='curve')
    for j in range(7):   # cilios: sobem quando abre, caem quando fecha
        x=-.72+1.44*j/6;c=1-abs(x)**2.1;a=math.radians(90-58*x);y0=o-w*.78*ab*c-w*.02;u=w*(.20+.08*(1-abs(x)));e=1 if ab>.06 else -1;y0=y0 if e>0 else o+w*.16*c;d.line((o+w*x,y0,o+w*x+u*math.cos(a),y0-e*u*math.sin(a)),fill=255,width=max(2,int(lw*.8)))
    a0,am,ai=[np.asarray(x.resize((B//q,B//q),Image.LANCZOS),np.float32)/255 for x in(lay,ma,iris)];tinta=np.clip(a0+ai*am,0,1);fundo=np.asarray(ma.resize((B//q,B//q)),np.float32)/255*.62
    H_,W_=im.shape[:2];C=np.zeros((H_,W_),np.float32);F=C.copy();x0,y0=int(cx*k-B/q/2),int(cy*k-B/q/2);x1,y1=max(0,x0),max(0,y0);x2,y2=min(W_,x0+B//q),min(H_,y0+B//q);sl=(slice(y1-y0,y2-y0),slice(x1-x0,x2-x0));C[y1:y2,x1:x2]=tinta[sl];F[y1:y2,x1:x2]=fundo[sl]
    im=pinta(im.astype(np.float32),cv2.GaussianBlur(np.clip(C+F,0,1),(0,0),s*.05*k+.6),(6,6,14),.62*al);im=pinta(im,F,(40,26,16),al)
    if veia>.01:
        v=Image.new('L',(W_,H_),0);dv=ImageDraw.Draw(v)
        for a,l in((200,.46),(222,.34),(-18,.44),(160,.36),(28,.34)):
            P=[(cx*k+s*k*(.50-l*j/4*.62)*math.cos(math.radians(a))+(j%2-.5)*s*.05*k,cy*k+s*k*.30*(1-j/5)*math.sin(math.radians(a))+(j%2)*s*.03*k) for j in range(5)];dv.line(P,fill=255,width=max(1,int(s*.018*k)))
        im=pinta(im,np.asarray(v,np.float32)/255*(F>.05),(214,40,30),al*veia)
    im=pinta(im,C,cor,al)
    if num is not None:
        nx=cx-s*(.80+.13*len(str(num)));m,c=mascara(str(num),cy+s*.03,s*.66);z=1+.5*bate_;f=lambda y:pinta(pinta(y,c,(8,6,14),.9*al),m,cor,al)
        if abs(z-1)<.01 and abs(nx-540)<1: im=f(im)
        else:
            A=np.float32([[z,0,nx*k-z*pecas.W/2],[0,z,(cy+s*.03)*k*(1-z)]]);g=lambda a:cv2.warpAffine(a,A,(W_,H_),flags=cv2.INTER_LINEAR);im=pinta(pinta(im,g(c),(8,6,14),.9*al),g(m),cor,al);C=np.clip(C+g(m),0,1)
    return brilho(im,C*al,(1,.72,.30),.42+.5*bate_,26)
# ---- objetos
@unico
def _gota():
    m=M();lathe(m,[(-.5,.02),(-.44,.24),(-.25,.42),(0,.47),(.25,.36),(.55,.18),(.95,.01)],'x',srgb('#ffd27a'),seg=9);return lum(static(m),1.7)
def gota_c(o,s=1.,R=None,k=1.):
    """gota de conhecimento: tinta dourada acesa, 1.4 de altura"""
    q=_gota();return put((q[0],q[1],q[2]*k),o,s=s,R=I if R is None else R)
@unico
def pedrinha(cor='#8d8792',s=.3):
    m=M();lathe(m,[(-.7*s,.5*s),(-.2*s,1.*s),(.35*s,.85*s),(.7*s,.3*s)],'x',srgb(cor),seg=6);return static(m)
@unico
def premio():
    """plaquinha de premio de latao com +1 na frente (+z) e nada atras; 2.6 x 1.9, centro na origem"""
    m=M();c=srgb('#c9953f');box(m,(0,0,0),(2.6,1.9,.16),'x',c)
    for s in(-1,1): box(m,(0,s*.88,.0),(2.6,.14,.26),'x',c*1.25);box(m,(s*1.23,0,0),(.14,1.9,.26),'x',c*1.25)
    for x in(-1.02,1.02):
        for y in(-.68,.68): lathe(m,[(0,.09),(.07,.05)],'x',c*.6,(x,y,.09),rot('x',90),seg=6)
    return join(static(m),put(letras('+1',1.15,.14,'#3a2312'),(0,-.58,.10)))
@unico
def vitrola():
    """vitrola com corneta de latao, 6.5 de altura; a agulha vem separada em agulha()"""
    m=M();w=srgb('#4f2f24');b=srgb('#b9772f');g=srgb('#8b8790');k=srgb('#1b181a')
    for y,h,l,f in((.2,.4,3.7,1.2),(1.25,1.8,3.1,1.),(2.28,.3,3.6,1.3)): box(m,(0,y,0),(l,h,l),'x',w*f)
    for x in(-1,1):
        for z in(-1,1): box(m,(x*1.5,1.25,z*1.5),(.32,1.8,.32),'x',w*1.35)
    lathe(m,[(2.43,1.4),(2.53,1.4)],'x',g,seg=14);lathe(m,[(2.53,1.3),(2.62,1.3)],'x',k,seg=14);lathe(m,[(2.62,.42),(2.65,.42)],'x',srgb('#a8342a'),seg=10)
    tubo(m,[(1.5,1.3,.3),(2.1,1.3,.3),(2.1,.8,.3),(2.45,.8,.3)],[.09]*4,g,5);tubo(m,[(0,2.4,-1.45),(0,3.2,-1.6),(0,3.75,-1.25)],[.24,.2,.22],b);R=align(V(0,1,0),V(-.12,.42,1));P=[(0,.2),(.9,.34),(1.7,.72),(2.3,1.3),(2.62,1.95)]
    lathe(m,P,'x',b,(0,3.7,-1.3),R,seg=11,cap=(0,0));lathe(m,[(y+.05,r*.93) for y,r in P],'x',b*.55,(0,3.7,-1.3),R,seg=11,cap=(1,0));return static(m)
@unico
def _agulha():
    m=M();g=srgb('#c9c4cc');tubo(m,[(0,-.5,0),(0,.05,0)],[.13,.13],g,6);tubo(m,[(0,0,0),(-.75,.02,1.35)],[.10,.08],g,5);box(m,(-.80,-.06,1.42),(.20,.24,.28),'x',g*.8);return static(m)
def agulha(am=0.,sobe=0.): return put(_agulha(),(1.25,2.95,-1.1),R=rot('y',am)@rot('x',-sobe))
@unico
def berco():
    """berco de madeira sobre balancos curvos; centro em x=z=0, chao em y=0, comprido em z"""
    m=M();w=srgb('#6b4630');P=srgb('#cfc4b2')
    for s in(-1,1):
        z=s*2.1;A=[(1.9*math.sin(a),2.0-2.0*math.cos(a)) for a in np.linspace(-1.1,1.1,9)]
        for (x0,y0),(x1,y1) in zip(A,A[1:]): L=math.hypot(x1-x0,y1-y0);box(m,((x0+x1)/2,(y0+y1)/2+.12,z),(L+.06,.24,.3),'x',w*.9,rot('z',math.degrees(math.atan2(y1-y0,x1-x0))))
        box(m,(0,2.35,z),(2.9,2.9 if s<0 else 2.1,.22),'x',w*1.1,tap=(1.12,1));[box(m,(x*1.36,2.2,z),(.3,3.3,.34),'x',w*1.3) for x in(-1,1)];[lathe(m,[(0,.2),(.2,.26),(.42,.05)],'x',w*1.5,(x*1.36,3.85,z),seg=6) for x in(-1,1)]
    for x in(-1,1):
        for y in(1.15,3.15): box(m,(x*1.36,y,0),(.22,.26,4.2),'x',w*1.15)
        for i in range(8): box(m,(x*1.36,2.15,-1.75+.5*i),(.13,1.9,.13),'x',w*1.4)
    box(m,(0,1.1,0),(2.6,.2,4.1),'x',w*.8);box(m,(0,1.45,0),(2.3,.5,3.8),'x',P,tap=(.94,.96));box(m,(0,1.85,-1.35),(1.5,.4,.8),'x',P*1.15,tap=(.8,.8));return static(m)
@unico
def chocalho():
    """chocalho de bebe: cabo na origem, bola em +y"""
    m=M();lathe(m,[(-.5,.13),(.9,.10)],'x',srgb('#d9c8a4'),seg=6);lathe(m,[(-.75,.05),(-.66,.2),(-.5,.13)],'x',srgb('#b5543a'),seg=7);elipsoide(m,(0,1.3,0),(.52,.48,.52),'x',srgb('#b5543a'),5,8);lathe(m,[(1.22,.55),(1.38,.55)],'x',srgb('#e6c46a'),seg=8);return static(m)
@unico
def maca():
    m=M();lathe(m,[(-.42,.2),(-.3,.42),(0,.52),(.28,.42),(.34,.2),(.24,.05)],'x',srgb('#b9362a'),seg=8);box(m,(0,.42,0),(.06,.3,.06),'x',srgb('#4a3322'));return static(m)
def estrelinhas_i(p,x,n=5,r=1.9,dur=2.,vel=6.):
    """estrelas girando em volta da cabeca de quem ficou tonto"""
    if x<0 or x>dur: return None
    k=min(1,x*8)*(1-rampa(x,dur-.3,dur));L=[]
    for i in range(n):
        a=x*vel+i*6.283/n;m=M();P=[V(math.sin(j*math.pi/5)*(.34 if j%2==0 else .14),math.cos(j*math.pi/5)*(.34 if j%2==0 else .14),0) for j in range(10)];[m.tri(V(0,0,.1),P[j],P[(j+1)%10],srgb('#ffe08a'),'x',1.8) for j in range(10)];L.append(put(static(m),V(*p)+V(r*math.sin(a),.25*math.sin(x*5+i),r*math.cos(a)),math.degrees(a)*0,s=k+1e-3))
    return join(*L)
