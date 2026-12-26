"""O cara do pote na cabeca que venceu a Malenia 4 mil vezes (productions/elden-ring-pote)"""
import pecas
from duelo import *
from pecas import _em
import lugares as lg
def arena(): return [campo_flores(),sol_branco()]
FR=lambda k=1.,x=3.,z=12.: (x,9,z,1.25*k,.98*k,.78*k,17)   # luz quente de frente, para quem esta contra o sol nao sumir
# ---- 1. o gancho. O voo e a camera voltam no fim do video (chapeu-no-pote) e a pisada em voltou
S_CH=1.6;BQ=1.30;CAM0=(V(0,4.4,16.5),V(0,6.2,0),52)
def voo(x):
    """o Donecker arremessado. x = segundos no relogio do gancho (0 = primeiro quadro, BQ = chao; negativo = antes)"""
    k=min(1,x/BQ);c=V(-1.15*(1-k)*(1 if k>0 else 1-2.*k),8.2+2.2*k-9.45*k*k*(1 if k>0 else .55),.5+(6.2*k if k>0 else 27*k));w=max(0,1-k);return c,(22+64*sm(max(0,k))-150*min(0,k),16*w,34*w+260*min(0,k)*-1)
def don_voando(x,t):
    c,g=voo(x);f=t*17;p=idle(t,head=(-30-40*sm(x/BQ),6*math.sin(f*.5),8*math.sin(f*.4)),spine=(-14,0,0),armL=(-108+26*math.sin(f),0,34),armR=(-128+26*math.sin(f+2),0,-30),foreL=(-26,0,0),foreR=(-20,0,0),thighL=(28+26*math.sin(f+1),0,14),thighR=(18-26*math.sin(f+1),0,-14),shinL=(44,0,0),shinR=(30,0,0));p,mv=no_ar(p,c,g);return posed(p,expr('medo',ab=.42,olho=1.2),mv,0,t=t,wind=1.3,back=2.2,maos='aberta')[:3]
def numero(x,t):
    """o placar de derrotas, girando no alto, atras deles: cada meia volta e mais uma"""
    n=min(100,98+max(-1,math.floor((x+.315)/.42)));g=360*min(x,.84)/.42;c=sm((x-.55)/.5);return put(letras(str(n),6.4,1.3,'#b3141d',e=1.,cor2='#5c0a10'),(-4.4+1.7*c,15.4+2.0*c,-15),g,.80)
def algoz(x,t):
    """a Malenia do gancho. x = segundos no mesmo relogio de voo(): o golpe pega em 0, depois ela baixa a lamina e olha para ele"""
    k=max(0,min(1,(x+.16)/.24));pr,hn,dr=g_malenia(k,'h');b=rampa(x,.55,1.35);q,I_=malenia(idle(t,**{n:tuple(mix(v,(4,0,0) if n=='head' else (0,0,0),b)) for n,v in pr.items()}),(2.9,0,-4.6),-12,t,S_CH,hand=('R',tuple(mix(hn[1],(-1.9,4.5,.8),b))),espada=tuple(mix(dr,(-.62,-1,.35),b)),vento=1.5-.4*b)
    return [q,talho((1.0,6.0,-2.6),rot('y',6)@rot('z',-16)@rot('x',74),7.4,205,-20,x+.15,.46,'#ff4a3a',1.5)]
LUZ_M=lambda k=1.,x=1.5,z=6.: (x,10,z,.95*k,.78*k,.62*k,13)   # luz na Malenia, que esta contra o sol
def estatelado(t,face,x=9.,**k):
    """ele no chao do gancho. x = segundos desde a batida (quica e assenta)"""
    y=.95+.55*abs(math.sin(x*11))*math.exp(-x*7);return posed(de_brucos(t,**k),face,(0,y,1.5),0,t=t,wind=.12+1.2*math.exp(-x*5),maos='aberta')[:3]
def pisando(x,t,y0,yaw=0,o=(0,0,-1.),**k):
    """o homem do pote pisando: x = segundos desde o contato (negativo: o pe ainda desce)"""
    l=1-sm((x+.34)/.34);p=idle(t,thighR=(-52*l,0,0),shinR=(46*l,0,0),footR=(-10*l,0,0),thighL=(8*l,0,2),spine=(3,0,0),head=(0,0,0));return homem(p,(o[0],y0,o[2]),yaw,t,espadas=CALMO,**k)
def palavra(u,fall=1.36,hit=2.,o=(0,4.1,5.2)):
    """DE NOVO cai, espera e racha embaixo do pe"""
    y=max(0,15*(1-((u-fall)/.17)**2)) if u<fall+.17 else 0
    if u<fall: return None
    x=u-hit;f=lambda L,y0,c: racham(L,x,V(*o)+V(0,y0+y,0),0,c,1.,1.,4,1.,-y0-o[1],.26) if x>0 else join(*[put(q,V(*o)+V(0,y0+y,0)) for q,_ in L])
    return join(f(letras('DE',2.5,1.1,'#c2242c',cacos=4,seed=2,cor2='#5a1218'),2.75,(-.6,2.5)),f(letras('NOVO',2.5,1.1,'#c2242c',cacos=4,seed=3,cor2='#5a1218'),0,(-.6,5)))
def sinal(o,k,t):
    """o sinal de ajuda riscado no chao, em luz"""
    if k<=0: return None
    m=M();c=srgb('#ffc45a');P=lambda r,a:V(r*math.sin(a),0,r*math.cos(a));n=max(1,int(28*k))
    for i in range(n):
        a,b=2*math.pi*i/28,2*math.pi*(i+1)/28;m.quad(P(1.25,a),P(1.25,b),P(1.40,b),P(1.40,a),c,'x');i%4 or m.quad(P(1.52,a),P(1.52,a+.14),P(1.78,a+.10),P(1.78,a+.04),c,'x')
    r=np.random.default_rng(3)
    for i in range(int(9*k)): z=-.8+.2*i;w=r.uniform(.35,.8);x=r.uniform(-.2,.2);m.quad(V(x-w,0,z),V(x+w,0,z+.06),V(x+w,0,z+.13),V(x-w,0,z+.09),c,'x')
    q=static(m);return put((q[0],q[1],np.full(len(q[2]),1.9+.3*math.sin(t*9))),o,0,1.)
def s_pote(u,D,t):
    e=em_('pote');b1=e('mesmo')-.02;A=arena()+[petalas(t,150,(0,8,-2),(26,18,30),3) if u<b1 else petalas(t,150,(0,8,-6),(26,18,20),3)];b2=e('aí')-.14;ck=e('aparece')-.10;b3=ck-.14;b4=e('um')-.08;b5=e('com')-.12
    if u<b1:   # ela acerta, ele voa, bate no chao, a palavra cai
        L=list(A);x=u-BQ
        if x<0: L.append(don_voando(u,t))
        else: L+=[estatelado(t,mixe(expr('dor',ab=.1),expr('dor',ab=.02),rampa(x,0,.4)),x),poeirao((0,.2,7.5),x,46,2,.55,1.1,'#cdbca0',.5),burst((0,.6,8),x,26,'#f3e8d6',5,9,.16,.8)]
        L+=[numero(u,t) if u<1.44 else None,palavra(u,hit=99),*algoz(u,t)];L=[q for q in L if q is not None]
        z=rampa(u,.95,1.42);eye=mix(CAM0[0],(0,7.0,26.4),z);at=mix(CAM0[1],(0,6.0,0),z);q=.55*max(0,1-abs(x)/.35)*(x>-.02)+.5*max(0,1-abs(u-1.53)/.22)*(u>1.52)+.5*max(0,1-u/.25);return tela(join(*L),eye,at,CAM0[2],'florada',[FR(1.),LUZ_M()],t=t,ext=30,cen=(0,6,2),shake=.05+q)
    if u<b2:   # do chao, olhando para cima: "pro mesmo chefe"
        x=u-b1;z=x/(b2-b1);q,_=malenia(walk(t*3.,.45,bob=0,head=(20,6,0),spine=(4,0,0)),(.4,0,-4.6+1.5*x),-6,t,S_CH,espada=(-.62,-1,.25),vento=1.5)
        return tela(join(*A,q,petalas(t,60,(0,8,-1),(16,16,10),12,sz=.2)),mix((3.0,1.5,10.6),(2.4,1.9,9.4),z),mix((-.1,8.2,-3.5),(.1,9.6,-3.2),sm(z)),62,'florada',[LUZ_M(1.2,4,7),(3,3,8,.6,.45,.38,12)],t=t,ext=26,cen=(0,7,-3),shake=.03+.10*max(0,1-abs((x*3./math.pi)%1-.5)/.12))
    if u<b3:   # ele risca o sinal de ajuda; ela arma o ultimo golpe
        x=u-b2;z=x/(b3-b2);p1=e('pede');h=rampa(u,p1-.34,p1-.14);ba=max(0,min(1,(u-p1+.10)/.10))**2;lz=rampa(u,p1,p1+.18);ar=rampa(u,b2+.15,b2+.95);cai_=max(0,min(1,(u-b3+.12)/.12))
        d=estatelado(t,mixe(expr('medo',ab=.12),expr('determinado',ab=.2),rampa(u,p1-.3,p1)),9.,cab=-74,bra=(1.,1.+.50*h*(1-ba)));o=V(1.2-.5*z,0,-9+7.*sm(z));q,I_=malenia(walk(t*3.,.6*(1-cai_),bob=0,head=(16,0,0),spine=(-8*ar+16*cai_,0,0)),o,-4,t,S_CH,hand=('R',tuple(mix((-1.8,4.6,.8),(-1.3,8.5,.2),ar))),espada=tuple(mix((-.5,-1,.3),(.55,1,-.25),ar)),vento=1.6)
        S_=V(-.95,.34,11.2);L=A+[d,q,sinal(S_,rampa(u,p1-.02,p1+.32),t),motes(t,int(46*lz),S_+V(0,2.2,0),(3,5,3),4,'#ffd070',.08,3.),poeirao(S_,u-p1,12,3,.3,.5,'#cdbca0',.4),brilhinho(I_['ponta'],max(0,1-abs(u-b3+.30)/.2),V(0,3,24),3.,'#fff6e0',60*x)]
        return tela(join(*[g for g in L if g is not None]),mix((-.7,3.6,24.6),(-.4,3.3,23.0),z),mix((0,3.3,7),(0,3.6,7),z),52,'florada',[FR(.95,2,18),LUZ_M(1.1,3,4),(S_[0],1.2,S_[2]+.2,2.2*lz,1.5*lz,.5*lz,6)],t=t,ext=24,cen=(0,5,2),shake=.03)
    if u<b4:   # o bloqueio: ele chega entre os dois
        x=u-ck;fo=rampa(x,.52,.68);tr=math.exp(-max(0,x)*5)*(x>0);pr_=(x>0)*(1-fo)*.05*math.sin(t*46);k=max(0,min(1,(x+.14)/.14))**2;kv=1-(1-min(1,max(0,x-.55)/.5))**2;z=(u-b3)/(b4-b3)
        PO=V(-2.1,0,2.6);ax=V(.76,0,-.65);yp=rumo((0,0,0),ax);X_=PO+ax*2.15+V(0,9.0,0);o=PO+ax*(6.35+8.*kv);hy=mix(8.4,6.0,k)
        q,_=malenia(idle(t,spine=(8-24*fo,0,0),head=(14-10*fo,0,0),thighR=(-24*k,0,0),shinR=(18*k,0,0),thighL=(16*k,0,0)),o,yp+180,t,S_CH,hand=('R',tuple(mix((-2.2,hy+pr_,1.7),(-1.9,6.6,-.3),fo))),espada=tuple(mix(mix((.4,1,-.3),(1,-.10,.42),k),(-.6,.8,-.4),fo)),vento=1.4+1.2*fo)
        ce=1-(1-min(1,max(0,x+.13)/.13))**2;cz=1-fo;p=stance(.9,spine=(6-10*tr,0,0),head=(-4,0,0));H_=[(n,tuple(mix((s_*2.3,5.0,1.2),(s_*1.15,7.05+pr_-.25*tr,1.85),cz))) for n,s_ in(('R',-1),('L',1))]
        h,_=homem(p,PO+V(0,5.5*(1-ce),0),yp,t,hand=H_,espadas=dict(R=(tuple(mix((-.9,.25,.5),(.56,.80,.16),cz)),0),L=(tuple(mix((.9,.25,.5),(-.56,.80,.16),cz)),180)),tomba=(0,0,5*tr*math.sin(x*30)))
        d=estatelado(t,mixe(mixe(expr('dor',ab=.05),expr('surpreso',ab=.05,oy=.12),rampa(x,.12,.3)),expr('surpreso',ab=.5,oy=.14,olho=1.15),fo),9.,cab=-74-5*fo)
        L=A+[q,h,d,burst(X_,x,46,'#ffd98a',3,15,.2,.7),burst(X_,x-.03,24,'#ffffff',7,20,.12,.4),brilhinho(X_+V(0,0,1.2),max(0,1-abs(x-.02)/.30)*(x>-.02),V(1,4,22),5.5,'#fff6e0',40+50*x),poeirao(PO+V(0,.1,.4),x+.02,34,3,.6,.9,'#cdbca0',.5),talho(PO+V(0,6.6,0),rot('y',yp-180)@rot('x',70),5.4,-20,200,x-.50,.34,'#ffc85a',1.2),poeirao(o+V(0,.1,1),x-.62,40,5,.7,1.,'#cdbca0',.6)]
        f=max(0,1-abs(x)/.22)*(x>-.02);return tela(join(*[g for g in L if g is not None]),mix((.4,4.8,25.4),(1.0,4.6,24.0),sm(z)),mix((.7,5.1,0),(.6,4.7,0),z),53,'florada',[FR(.95,3,17),LUZ_M(1.1,3,4),(X_[0],X_[1],X_[2]+2,3.4*f,2.6*f,1.4*f,14)],t=t,ext=26,cen=(0,6,0),shake=.03+.75*tr+.3*max(0,1-abs(x-.60)/.15),expo=1.+.30*f)
    if u<b5:   # o heroi inteiro; ela, la atras, se refaz do empurrao
        x=u-b4;z=sm(x/(b5-b4));b1=e('pelado');h=rampa(u,b1-.25,b1)*(1-rampa(u,b1+.62,b1+.85));w=.5+.5*math.cos((u-b1)*21);op=1-rampa(x,.05,.55)
        q,I_=homem(idle(t*.8,spine=(-3-3*h,0,0),head=(-3,0,0),armL=(-8,0,13+34*op),armR=(-8,0,-13-34*op),thighL=(-6,0,7),thighR=(4,0,-7)),(0,0,-1),0,t,hand=('L',tuple(mix((2.15,4.4,.7),(.42,5.15,1.05+.34*w),h))) if h>.01 else None,maos={'L':'aberta'},pulso={'L':((-.9,-.1,.25),(-.1,-.1,-1),h)} if h>.01 else None,espadas=dict(R=((-.45-.6*op,-1+1.0*op,.35),0),**({} if h>.01 else {'L':((.45+.6*op,-1+1.0*op,.35),180)})))
        # quando ele solta a esquerda para bater na barriga, a espada fica fincada no chao
        if h>.01: q=join(q,put(catana('#26304a'),(3.0,3.9,-.4),R=eul(0,20,180)))
        rc=1-rampa(x,.1,.9);M_,_=malenia(stance(.8,spine=(10-4*rc,18,0),head=(2,-16,0)),(6.2,0,-15.5-2.*(1-(1-min(1,x/.5))**2)),-14,t,S_CH,hand=('R',(-1.7,5.0,1.2)),espada=(.30,-1,.75),vento=1.3+rc)
        L=A+[q,M_,poeirao((5.6,.1,-15),x+.12,34,5,.6,.9,'#cdbca0',.5),petalas(t,70,(0,7,0),(18,16,10),9,sz=.22),brilhinho(I_['ponta']['R'],max(0,1-abs(x-.62)/.3),V(2,2,14),2.2,'#fff6e0',60*x)];eye=mix((2.6,1.5,13.8),(-1.8,1.9,12.4),z);return tela(join(*L),eye,mix((0,5.6,-1),(0,5.9,-1),z),54,'florada',[FR(.95,4,13),(6,10,-8,.9,.72,.55,12)],t=t,ext=30,cen=(1,5,-4))
    x=u-b5;a=e('pote');s_=rampa(u,a-.05,a+.22);b_=rampa(u,a+.42,a+.60);k=s_*(1-b_);tq=max(0,1-abs(u-a-.60)/.12);z=x/(D-b5)   # o pote escorrega e ele ajeita
    q,I_=homem(idle(t*.8,head=(0,0,0),spine=(-2,0,0)),(0,0,-1),0,t,hand=('L',tuple(mix((1.9,4.6,.7),(1.95,8.45-.9*k,.45),rampa(u,a+.12,a+.40)*(1-rampa(u,a+.78,a+1.0))))),maos={'L':'aberta'},pulso={'L':((-.25,1,.1),(-1,-.1,-.1),rampa(u,a+.12,a+.40)*(1-rampa(u,a+.78,a+1.0)))},espadas=dict(R=CALMO['R']),tomba=(6*k,0,-19*k-2.5*tq),sobe=.05*tq)
    L=A+[q,petalas(t,50,(0,8,3),(12,12,8),9,sz=.2)];return tela(join(*L),mix((1.9,8.6,9.8),(.9,8.7,8.6),sm(z)),(0,7.9,-1),46,'florada',[FR(1.,3,11)],t=t,ext=20,cen=(0,6,0))
# ---- 2. a chefe
def g_malenia(k,tipo='h'):
    """golpe dela: k de 0 (armado) a 1 (passou). Devolve pose, mao e direcao da lamina"""
    a=sm(min(1,k));T_=dict(h=((-2.0,6.9,.3),(1.7,5.7,1.9),(-1,.45,-.6),(1,-.12,.5),-38,34),v=((-1.1,8.7,-.3),(-.2,4.5,2.3),(-.1,.75,-.8),(.1,-.55,1),-14,12),e=((-1.6,5.6,-.7),(-.3,5.9,2.4),(.1,.05,1),(0,.0,1),-34,18),g=((-1.8,4.6,-.4),(1.9,4.2,1.7),(-1,-.35,-.4),(1,-.35,.4),-36,38),r=((1.7,6.6,.6),(-2.2,6.4,1.0),(1,.3,-.4),(-1,.15,.5),36,-34))[tipo];h=mix(T_[0],T_[1],a);d=mix(T_[2],T_[3],a);sp=T_[4]*(1-a)+T_[5]*a;return dict(spine=(8,sp,0),hips=(0,sp*.3,0),head=(-4,-sp*.8,0)),('R',tuple(h)),tuple(d)
@unico
def espadas_mortas(n=70):
    """espadas de quem tentou antes, fincadas no campo"""
    r=np.random.default_rng(8);L=[];q=espadao()
    for i in range(n):
        a=r.uniform(-1.9,1.9)+math.pi*(i%2)*.0;R=7+42*r.random()**.8;x,z=R*math.sin(a),-R*math.cos(a)+6
        if abs(x)<3.2 and z>-22: x=math.copysign(4+3*r.random(),x)
        L.append(put(tint(q,'#6a5a58',.45),(x,3.4*.72,z),s=.62,R=eul(r.uniform(-14,14),r.uniform(0,360),180+r.uniform(-14,14))))
    return join(*L)
def corre_luz(a,b,k,t,n=26,seed=3,cor='#ffcf70'):
    """fios de luz indo do Donecker para ela: a vida que ela toma"""
    if k<=0 or k>=1: return None
    r=np.random.default_rng(seed);T,C=[],[];a,b=V(*a),V(*b)
    for i in range(n):
        x=k*1.7-.7*r.random();
        if not 0<x<1: continue
        o=r.normal(0,1,3)*1.5*math.sin(math.pi*x);p=a+(b-a)*sm(x)+o+V(0,2.2*math.sin(math.pi*x),0);s=.17*r.uniform(.6,1.5);T+=[[p+V(-s,0,0),p+V(0,s*1.8,0),p+V(s,0,0)],[p+V(-s,0,0),p+V(s,0,0),p+V(0,-s*1.8,0)]]
    return (np.array(T),np.tile(srgb(cor),(len(T),1)),np.full(len(T),2.6)) if T else None
def s_a_chefe(u,D,t):
    e=em_('a-chefe');b1=e('e',1)-.12;b2=e('que')-.22;b3=e('cada')-.16;b4=e('você',1)-.10;b5=e('erra')-.10;b6=e('ela',2)-.14;A=arena();P=lambda n=140,c=(0,8,-4),z=(30,18,34),**k: petalas(t,n,c,z,3,**k)
    if u<b1:   # longe, vindo devagar com a lamina arrastando
        z=u/b1;o=V(2.3,0,-24+3.4*u);q,I_=malenia(walk(t*2.6,.5,bob=0),o,-4,t,S_CH,espada=(-.75,-.62,-.55),vento=1.2);g=I_['ponta']*[1,0,1]+V(0,.1,0);d=posed(stance(.7,head=(-4,8,0)),None,(-2.1,0,.5),184,t=t,wind=.5,back=.3,sword=((-.1,4.75,1.6),(-.55,.9,.3)))[:3]
        L=A+[espadas_mortas(),q,d,P(),motes(t,26,g+V(0,.5,0),(1.6,1.6,1.6),int(t*12),'#ffb060',.07,3.,3.)];eye=mix((1.8,1.7,18.),(.6,2.6,15.6),sm(z));return tela(join(*L),eye,mix((0,6.6,-12),(0,7.2,-12),z),52,'florada',[FR(.9,-2,14)],t=t,ext=34,cen=(0,6,-8))
    if u<b2:   # de baixo, ela ergue a lamina
        x=u-b1;z=x/(b2-b1);k=rampa(x,.15,.95);q,I_=malenia(idle(t,head=(-6+12*k,16-16*k,0),spine=(-6,10-10*k,0),armL=(-10,0,34)),(0,0,-3),-12,t,S_CH,hand=('R',tuple(mix((-1.9,4.6,.8),(-1.0,8.6,1.0),k))),espada=tuple(mix((-.6,-1,.3),(.42,1,.12),k)),vento=1.5);eye=mix((3.4,7.6,10.8),(1.4,7.0,15.6),sm(z))
        return tela(join(*A,q,P(120,(0,10,-4),(22,20,18)),rodamoinho(t,70,(0,0,-3),4.5,16),brilhinho(I_['ponta'],max(0,1-abs(x-.95)/.35),eye,3.2,'#fff6e0',70*x)),eye,mix((-.2,11.0,-3),(0,10.4,-3),z),52,'florada',[(4,10,8,1.15,.92,.72,16),(-5,6,6,.45,.36,.32,13)],t=t,ext=30,cen=(0,8,-4))
    if u<b3:   # o campo de espadas
        x=u-b2;z=x/(b3-b2);o=V(.0,0,-9+1.4*x);q,_=malenia(walk(t*2.6,.5,bob=0),o,8,t,S_CH,espada=(-.75,-.62,-.55),vento=1.1);eye=mix((3.4,2.2,9.5),(8.5,12.5,23.),sm(z));at=mix((0,7.5,-9),(0,3.6,-12),sm(z));return tela(join(*A,espadas_mortas(),q,P(160)),eye,at,54,'florada',[FR(.9,6,12),(*(o+V(2.5,10,8)),.95,.76,.60,14)],t=t,ext=40,cen=(0,4,-10))
    if u<b4:   # ela acerta; o golpe vira vida
        x=u-b3;h=e('acerta')-b3+.12;y=x-h;k=max(0,min(1,(y+.16)/.24));pr,hn,dr=g_malenia(k,'h');ar=rampa(y,-.75,-.30);o=V(3.0-1.2*rampa(y,-.3,0),0,-3.4+.9*rampa(y,-.3,0));q,I_=malenia(idle(t,**{**pr,'spine':tuple(np.array(pr['spine'])*ar)}),o,-62,t,S_CH,hand=('R',tuple(mix((-1.7,4.4,.8),hn[1],ar))),espada=tuple(mix((-.4,-1,.3),dr,ar)),vento=1.2+k)
        if y<0: at_=rampa(x,.1,.45)*(1-rampa(x,.6,.9));d=posed(stance(.9,head=(-4,-10,0)),'determinado' if x>.5 else None,(-3.1+.7*at_,0,-.4),62,t=t,wind=.4,sword=((-.1+.3*at_,4.9,1.7),tuple(mix((-.4,1,.3),(.2,.2,1),at_))))[:3]
        else: w=min(1,y/.95);p,mv=no_ar(idle(t,armL=(-100,0,50),armR=(-90,0,-50),thighL=(-50+20*math.sin(t*14),0,12),thighR=(-30-20*math.sin(t*14),0,-12),shinL=(50,0,0),shinR=(40,0,0),head=(18,0,0)),(-3.0-2.0*w,5.2+3.4*w-3.*w*w,-.2+7.5*w),(-70*w,0,40*w),62);d=posed(p,expr('dor',ab=.35),mv,62,t=t,wind=1.2,back=1.)[:3] if y<1.25 else None
        T_=[talho((o[0]-1.2,7.2,-1.6),rot('y',-28)@rot('x',72),6.6,-20,200,y+.10,.34,'#ff5040',1.3)];z=x/(b4-b3);eye=mix((-1.2,4.4,20.5),(1.4,4.8,17.5),sm(z));cu=(u-e('cura')+.25)/.85;L=A+[q,d,*T_,P(120),corre_luz((-3.6,5.,3.5),o+V(0,9.,0),cu,t),burst((-2.6,6,0),y,30,'#ff8a6a',3,12,.2,.6)];g=rampa(u,e('cura'),e('cura')+.25);return tela(join(*L),eye,(0,6.4,-1.5),50,'florada',[FR(1.),(*(o+V(-1,8,4)),1.5*g*(1-.5*rampa(u,e('cura')+.5,b4)),.95*g,.35*g,8)],t=t,ext=30,cen=(0,6,-2),shake=.6*max(0,1-abs(y)/.25)*(y>-.02))
    if u<b5:   # ele tira metade e comemora
        x=u-b4;h1,h2=.42,.72;fe=rampa(u,e('vida')-.12,e('vida')+.10);k=max(0,min(1,(x-h1+.12)/.20));k2=max(0,min(1,(x-h2+.10)/.18));hl=mix(mix((-1.6,6.9,.2),(1.3,4.6,1.7),k),(-1.5,5.4,1.5),k2);bl=mix(mix((-.6,.8,-.5),(.8,-.3,.8),k),(-1,.35,.5),k2)
        if fe<.02: d=posed(stance(1.,spine=(10,-30+60*k-54*k2,0),head=(-4,20-44*k+40*k2,0)),'bravo',(-2.6,0,1.6),70,t=t,wind=.7,sword=(tuple(hl),tuple(bl)))[:3]
        else: j=abs(math.sin((u-e('vida'))*9));d=posed(idle(t,bob=.9*j,armL=(-168,0,-14),armR=(-168,0,14),foreL=(-10,0,0),foreR=(-10,0,0),head=(-12,0,0),thighL=(-24*j,0,6),shinL=(40*j,0,0)),expr('feliz',ab=.6),(-2.6,0,1.6),62*(1-fe),t=t,wind=.6,maos='punho')[:3]
        rec=max(0,1-abs(x-h1-.08)/.22)+max(0,1-abs(x-h2-.06)/.22);q,_=malenia(idle(t,spine=(-14*rec,10*rec,0),head=(-10*rec,0,0),armL=(-20,0,30+20*rec)),(3.2+.4*rampa(x,h1,h2+.2),0,-2.6),-66,t,S_CH,espada=(-.4,-1,.3),vento=1.);z=x/(b5-b4);eye=mix((-3.0,4.6,19.),(-2.4,5.2,15.2),sm(z))
        return tela(join(*A,q,d,talho((-.6,6,.6),rot('y',20)@rot('x',52),4.4,140,-40,x-h1+.10,.28,'#ffb84a',1.1),talho((-.4,6.6,.6),rot('y',20)@rot('x',-60),4.6,-30,170,x-h2+.10,.28,'#ffb84a',1.1),burst((2.2,7,0),x-h1,18,'#ffd070',4,10,.18,.5),burst((2.2,7,0),x-h2,18,'#ffd070',5,10,.18,.5),P(110)),eye,mix((.2,6.2,-.5),(-1.4,6.6,0),sm(z)),48,'florada',[FR(1.1,-1,13)],t=t,ext=26,cen=(0,6,0),shake=.18*min(1,rec))
    if u<b6:   # o passo em falso
        x=u-b5;z=x/(b6-b5);k=rampa(x,.12,.34);w=math.sin(t*22)*k;d=posed(idle(t,root=(0,0,-13*k),thighR=(-58*k,0,-12),shinR=(20*k,0,0),footR=(-18*k,0,0),thighL=(14*k,0,4),shinL=(26*k,0,0),armL=(-90*k,0,50*k+34*w),armR=(-90*k,0,-50*k+34*w),spine=(-12*k,0,6*w),head=(8*k,0,0)),mixe(expr('feliz',ab=.4),expr('surpreso'),rampa(x,.05,.2)),(-.6-1.2*k,-.1*k,1.4),14,t=t,wind=.5)[:3]
        L=A+[d,burst((-1.4,.4,2.6),x-.16,16,'#f3e8d6',6,7,.13,.6),P(60)];return tela(join(*L),mix((2.2,1.3,11.6),(1.6,1.9,12.2),z),mix((-.9,1.9,1.4),(-1.2,5.2,1.4),rampa(x,.22,.5)),52,'florada',[FR(1.1,3,12)],t=t,ext=18,cen=(0,4,0))
    # ela bate tres vezes e a barra enche na cara dele
    x=u-b6;H=[e('enchendo')-.22,e('enchendo')+.24,e('vida',1)-.12];n=sum(u>=h for h in H);ul=max([u-h for h in H if u>=h] or [9]);tr=math.exp(-ul*7);fim=rampa(u,e('novo')+.42,D-.02);s=(-1)**n;d=posed(idle(t,root=(-8*tr,0,0),spine=(-6*tr,24*s*tr,10*s*tr),head=(-13*rampa(u,H[2]+.15,H[2]+.5)+6*tr,34*s*tr,14*s*tr),armL=(-10-50*tr,0,12+50*tr),armR=(-10-50*tr,0,-12-50*tr)),mixe(expr('dor',ab=.3*tr),expr('vazio',oy=.13,pal=.18,olho=1.05),1-min(1,tr*1.8)) if n else expr('surpreso'),(0,-.4*fim**2,0),0,t=t,wind=.2+tr)[:3]
    k=max(0,min(1,(min([abs(u-h) for h in H])*-1+.16)/.16));tp='hrh'[max(0,min(2,n-(1 if ul<.3 else 0)))];pr,hn,dr=g_malenia(rampa(u-H[min(2,n)] if ul>.2 and n<3 else ul,-.2,.1) if n<3 or ul<.25 else 1,tp);ds=rampa(u,H[2]+.28,H[2]+.75);hn=(hn[0],tuple(mix(hn[1],(-1.9,4.6,.7),ds)));dr=tuple(mix(dr,(-.62,-1,.2),ds));pr={n:tuple(np.array(v)*(1-ds)) for n,v in pr.items()};q,_=malenia(idle(t,**pr),(2.2,0,-7.5),-14,t,S_CH,hand=hn,espada=dr,vento=1.5)
    L=A+[q,d,P(90)]+[talho((0,6.6,-.2),rot('y',a)@rot('x',b),4.2,160,-30,u-h+.07,.30,'#ff5040',1.2) for h,a,b in zip(H,(10,190,-14),(64,58,-34))]+[corre_luz((0,6.5,.5),(2.2,10,-7),(u-h)/.6,t,16,3+i) for i,h in enumerate(H)]
    z=x/(D-b6);return tela(join(*L),mix((-.6,6.6,15.5),(-.2,7.2,12.2),sm(z)),mix((.3,7.6,0),(0,8.2,0),z),46,clima('florada','florada_noite',.35*rampa(u,H[0],H[2])),[FR(1.05,2,13)],t=t,ext=22,cen=(0,6,-2),shake=.34*tr*(n>0))
def vida_chefe(u,D):
    """a barra dela na cena da chefe: (vida, pedaco claro atrasado, brilho de cura)"""
    e=em_('a-chefe');b4=e('você',1)-.10;b6=e('ela',2)-.14;H=[e('enchendo')-.22,e('enchendo')+.24,e('vida',1)-.12]
    if u<b4: c=e('cura');k=.36+.40*rampa(u,c,c+.42) if u>e('cada')-.16 else 1.;return k,None,rampa(u,c-.02,c+.1)*(1-rampa(u,c+.55,c+.8))
    if u<b6: x=u-b4;k=1-.27*rampa(x,.42,.50)-.24*rampa(x,.72,.80);return k,1-.27*rampa(x,.62,.9)-.24*rampa(x,.95,1.25),0
    k=.49+sum(q*rampa(u,h,h+.22) for h,q in zip(H,(.17,.17,.17)));return min(1,k),None,max([0]+[max(0,1-(u-h)/.55) for h in H if u>=h])
# ---- 3. a fila
_G=(('jovem','cacador'),('bone','guerreiro'),('mulher','mago'),('loiro','paladino'),('moca','ladino'),('aba','xama'),('touca','sacerdote'),('velho','novato'))
@unico
def _andando(i,f): q=_G[i%8];return aventureiro(q[0],q[1],walk(f*math.pi/4,.8),'determinado',(0,0,0),0,1.,k=i)[0]
@unico
def _jogado(i): q=_G[i%8];return aventureiro(q[0],q[1],idle(0,armL=(-110,0,40),armR=(-120,0,-40),thighL=(-40,0,14),thighR=(-10,0,-14),shinL=(40,0,0),shinR=(60,0,0),head=(10,0,0)),expr('dor',ab=.4),(0,0,0),0,1.,k=i,maos='aberta')[0]
@unico
def _brucos(i): q=_G[i%8];return aventureiro(q[0],q[1],de_brucos(0,cab=-58),expr('dor',ab=.12),(0,.95,0),0,1.,k=i)[0]
@unico
def _reto(i):
    """gente em pe para longe: 60 triangulos"""
    m=M();r=np.random.default_rng(i);c=srgb(('#6a5a48','#5a5f6a','#7a4a3a','#8a7a5a','#4d5a3c','#4a3f66')[i%6]);lathe(m,[(0,1.3),(3.2,1.05),(6.4,1.1)],'x',c,seg=6,cap=(0,1));box(m,(0,7.9,0),(1.9,2.,1.9),'x',srgb('#d8a884'));box(m,(0,9.0,-.1),(2.2,.7,2.2),'x',c*.6);return static(m)
def s_fila(u,D,t):
    e=em_('fila');b1=e('e',2)-.14;PZ_=6.
    if u<b1:   # de cima: a porta engole um e cospe outro
        L=arena();v=3.4;esp=3.1;P0=(t*v)%esp;f=int(t*7)%8;n0=int(t*v/esp)
        for i in range(17): z=PZ_-.4-esp*i-esp+P0;L.append(put(_andando((n0-i)%8,(f+i*3)%8),(.35*math.sin((n0-i)*2.3),0,z),0))
        for i in range(17,70): z=PZ_-.4-esp*i-esp+P0;L.append(put(_reto((n0-i)%60),(.35*math.sin((n0-i)*2.3)+(.0 if i<40 else 0),.12*abs(math.sin(t*7+i)),z),0))
        for j in range(7):   # cuspidos: um a cada meio segundo
            x=u-.25-.52*j;s=-1 if j%2 else 1
            if x<0: continue
            k=min(1,x/.85);c=V(s*(9.5+(j%3)*2.4)*k,5+9*k-13.2*k*k,PZ_-1.5-(5+3.2*(j%4))*k)
            L.append(put(_brucos(j+2),(c[0],0,c[2]-5),j*47) if k>=1 else put((_jogado(j+2)[0]-V(0,5.2,0),*_jogado(j+2)[1:]),c,30*j,R=eul(-160*k*s,40*j,120*k)));L.append(poeirao((c[0],.1,c[2]),x-.85,12,j,.4,.9,'#cdbca0',.5))
        on=max([0]+[1-(u-.25-.52*j)/.5 for j in range(7) if u>.25+.52*j]);L.append(porta_nevoa(t,(0,0,PZ_),0,7.4,12.5,onda=on));z=sm(u/b1);eye=mix((10.5,15,21),(7,48,38),z);at=mix((0,3,-3),(0,0,-34),z)
        return tela(join(*L,petalas(t,90,(0,20,-8),(50,40,60),4,sz=.3)),eye,at,50,limpo(.0045,'florada'),[(0,6,PZ_-5,1.6,1.1,.5,9)],t=t,ext=62,cen=(0,2,-22))
    # um a um, na mesma pose, ate chegar nele
    x=u-b1;H=[e('monte')+.05,e('dessas')+.10,e('lutas')+.12,e('terminou')+.12,e('igual')+.08,e('chão')-.02];X=[-7.6*i for i in range(6)];cx=np.interp(u,[b1,H[0],H[1],H[2],H[3],H[4],e('chão')-.2,D],[1,0,X[1],X[2],X[3],X[4],X[5]+.2,X[5]]);L=arena()
    for i,h in enumerate(H):
        y=u-h;j=max(0,-y);o=V(X[i],.95+13*j*2.0,-2.+0*j)
        if i<5: L.append(put((_brucos(i)[0]-V(0,.95,0),*_brucos(i)[1:]),o+V(0,.5*abs(math.sin(max(0,y)*11))*math.exp(-max(0,y)*7),0),0,R=rot('x',-30*min(1,j*4))) if y>-.5 else None)
        else:
            k=rampa(u,e('igual',1)+.05,e('igual',1)+.35);a=rampa(u,e('você')-.08,e('você')+.2);w=posed(de_brucos(t,cab=-10-66*k,armL=(-150,0,-36),armR=(-150,0,36)),mixe(expr('dor'),expr('vazio',pal=.42),k),(o[0],o[1]+.5*abs(math.sin(max(0,y)*11))*math.exp(-max(0,y)*7),o[2]),0,t=t,wind=.1,maos='aberta')[:3];L.append(w if y>-.5 else None)
        L.append(poeirao((X[i],.1,o[2]+5),y,26,i,.5,1.1,'#cdbca0',.5));
    sh=max([0]+[1-(u-h)/.2 for h in H if u>=h]);z=rampa(u,H[5],D);eye=V(cx+1.2-.8*z,4.6-1.3*z,20.5-3.4*z);return tela(join(*L,porta_nevoa(t,(-18,0,-16),12,9,15),petalas(t,90,(cx,7,-2),(26,16,24),4)),eye,(cx-.2,3.4-.4*z,2),50,'florada',[FR(1.05,cx+2,13)],t=t,ext=24,cen=(cx,3,0),shake=.22*sh)
# ---- 4. aliado: a cena "mensagem", com um aliado dourado de pote na cabeca
def _ator_aliado(s,n,*a,**k):
    u,t=s.u,s.t;b=_em('aliado','e',3)-.14
    if n=='f0': return (np.zeros((0,3,3)),np.zeros((0,3)),np.zeros(0))
    if u<b: s.giro,s.perto,s.alto=-4+10*u/b,.84+.08*u/b,(.3,.3)
    else: x=(u-b)/(s.D-b);s.giro,s.perto,s.alto=12-16*sm(x),.80,(-1.6,-2.2)
    o1=_em('aliado','esse');o2=_em('aliado','armadura')-.10   # olha uma vez, volta para o fogo, e olha de novo
    g1=rampa(u,o1-.16,o1+.06)*(1-rampa(u,o1+.36,o1+.62));g2=livre((u-o2)/.16) if u>o2 else 0;g=max(g1*.82,g2)
    if u<b: return posed(sitp(t,head=(4-6*g,14-86*g,0),spine=(10-6*g2,-30*g,0),armL=(-28-26*g2,0,3),armR=(-28-30*g2,0,-3-16*g2),bob=-3.05+.35*math.sin(math.pi*min(1,max(0,u-o2)/.24))),mixe(VOZ['expr'] or expr('sereno'),expr('surpreso',ab=.25),g2) if g2 else (expr('neutro') if g1>.05 else None),(-.9,0,-1),22,t=t,wind=.1)[:3]
    x=u-b;return posed(sitp(t,head=(-16,-26-6*math.sin(t*.9),0),spine=(2,-10,0)),mixe(expr('curioso'),expr('ironico'),rampa(u,_em('aliado','deixa'),_em('aliado','enfrento'))),(-2.9,0,1.6),128,t=t,wind=.1,fala=False)[:3]
def _com_aliado(s,q,l):
    u,t=s.u,s.t;b=_em('aliado','e',3)-.14;k0=_em('aliado','começa');k=1-rampa(u,k0,k0+.95)
    if u<k0: return q,l
    if u<b: o,y=V(-3.1,.05*math.sin(t*2),-6.0),14;h,_=homem(idle(t*.8),o,y,t,espadas=CALMO)
    else:
        w=rampa(u,_em('aliado','recado')-.1,_em('aliado','recado')+.25)*(1-rampa(u,_em('aliado','sozinho')+.2,_em('aliado','sozinho')+.5));o,y=V(.9,.05*math.sin(t*2),-3.2),-6;h,_=homem(idle(t*.8,head=(0,0,0)),o,y,t,espadas=CALMO)
    h=some(dourado(h,.80,.95),k,t);f=(1-k)*(1+.08*math.sin(t*9));return join(q,h,motes(t,int(34*(1-k)+30*(0<k<1)),o+V(0,6,0),(4,11,4),5,'#ffd070',.07,1.9)),list(l)+[(o[0]+.4,6.5,o[2]+3.2,1.9*f,1.15*f,.34*f,7),(o[0],1,o[2]+2,1.2*f,.7*f,.2*f,5)]
# ---- 5. senta ai
def s_senta_ai(u,D,t):
    e=em_('senta-ai');A=arena()+[petalas(t,60,(0,8,-2),(22,16,20),4,sz=.15)];b1=e('pronto')-.14;b2=e('mas')-.12;b3=e('senta')-.16
    if u<b1:   # "senta ai", duas vezes
        x=u;g=.5+.5*math.cos(max(0,x-.12)*2*math.pi/.44);h=rampa(x,-.2,.02);q,_=homem(idle(t*.8,spine=(6,0,0)),(2.3,0,0),-58,t,s=1,hand=('R',(-.75,4.9+1.0*g,1.95)),maos={'R':'reta'},pulso={'R':((-.1,.18*g,1),(0,-1,0))},espadas=dict(L=CALMO['L']));d=posed(idle(t,head=(-3,40,0),spine=(0,12,0)),expr('curioso',ab=.05),(-2.1,0,.3),8,t=t,wind=.2)[:3]
        z=x/b1;return tela(join(*A,q,d),mix((.8,5.4,20.),(.2,5.4,18.4),z),(0,5.5,0),47,'florada',[FR(1.,2,13)],t=t,ext=22,cen=(0,5,0))
    if u<b2:   # o polegar; atras, ele se alonga
        x=u-b1;p=rampa(u,e('piada')-.32,e('piada')-.02)*(1-rampa(u,e('morre')-.1,e('morre')+.2));dd=rampa(u,e('dois')-.30,e('dois')-.02);ol=rampa(u,b1,b1+.2);hh=[];pu={};mm={}
        if p>.01: hh.append(('L',tuple(mix((1.75,4.2,.6),(1.85,6.15,1.15),p))));pu['L']=((-.1,1,-.1),(0,0,-1),p);mm['L']='polegar'
        if dd>.01: hh.append(('R',tuple(mix((-1.75,4.2,.6),(-1.75,7.0,1.35),dd))));pu['R']=((0,1,0),(0,0,1),dd);mm['R']='dois'
        d=posed(idle(t,head=(2,8-14*rampa(u,e('dois')-.3,e('dois')),7*p-6*dd)),mixe(expr('ironico'),expr('ironico',pal=.48,altL=.26),dd),(-.95,0,3.2),0,t=t,wind=.2,hand=hh or None,maos=mm or None,pulso=pu or None)[:3]
        a=(t*1.55)%4;w=math.sin(math.pi*(a%1))   # alongamento: um lado, outro lado, toca o pe, abre os bracos
        P=[dict(spine=(0,0,34*w),armR=(-172*w,0,0),armL=(0,0,14)),dict(spine=(0,0,-34*w),armL=(-172*w,0,0),armR=(0,0,-14)),dict(spine=(78*w,0,0),armL=(-78*w,0,6),armR=(-78*w,0,-6)),dict(spine=(-12*w,0,0),armL=(0,0,100*w),armR=(0,0,-100*w))][int(a)];q,_=homem(idle(t*.8,head=(0,0,0),**P),(3.1,0,-4.5),-14,t);esp=[put(catana('#6b2226'),(5.3,3.9,-6),R=eul(0,30,176)),put(catana('#26304a'),(1.0,3.9,-7),R=eul(0,-20,184))]
        z=x/(b2-b1);return tela(join(*A,q,d,*esp),mix((.8,6.5,19.6),(.4,6.6,17.8),sm(z))-V(.9*dd,0,0),mix((.25,5.9,0),(.15,6.1,0),z)-V(.9*dd,0,0),42,'florada',[FR(1.1,2,14)],t=t,ext=20,cen=(0,5,0))
    if u<b3:   # ele murcha
        x=u-b2;z=x/(b3-b2);k=rampa(u,e('perdeu')-.35,e('tanto')+.35);n=rampa(u,e('nem')-.1,e('nem')+.15)*(1-rampa(u,e('discute')+.12,e('discute')+.38));v=.5+.5*math.sin(t*.9);d=posed(idle(t*.6,bob=-.25*k,spine=(4+20*k-9*n,0,0),head=(4+13*k-12*n,-10*n,5*k),armL=(-14*k-26*n,0,4+15*n),armR=(-14*k-26*n,0,-4-15*n),foreL=(-8-44*n,0,0),foreR=(-8-44*n,0,0),thighL=(-8*k,0,2),shinL=(16*k,0,0),thighR=(-8*k,0,-2),shinR=(16*k,0,0)),mixe(expr('triste'),expr('vazio',pal=.46,sorr=-.6),k),(0,0,0),-6,t=t,wind=.12,maos=('solta','aberta',n))[:3]
        return tela(join(*A,d,motes(t,12,(0,9.8,1.2),(1.4,1.6,.8),6,'#e8e0dc',.07,1.2,.0,.5) if .3<k and n<.2 else None),mix((-1.6,6.0,13.8),(-.6,5.6,11.6),sm(z)),mix((0,6.7,0),(0,6.5-.2*k,0),z),42,'florada',[FR(1.,3,11)],t=t,ext=16,cen=(0,5,0))
    # senta e deixa: o homem do pote passa atras e da dois tapinhas no chapeu
    x=u-b3;k=rampa(u,e('senta')-.02,e('senta')+.52);T_=[e('deixa')+.02,e('deixa')+.30];tp=max([0]+[1-(u-h)/.16 for h in T_ if u>=h]);kk=rampa(u,e('senta')+.30,e('senta')+.62);S=sitp(t,spine=(20,0,0),head=(-6+9*tp,0,3*tp),thighL=(-80,0,11),thighR=(-80,0,-11));p=pm(idle(t,spine=(14,0,0),head=(10,0,0)),S,k);p['bob']=p.get('bob',0)-.12*tp;hh=[(n_,tuple(mix((s*1.7,4.4,.6),(s*.50,6.32,1.42),kk))) for n_,s in(('L',1),('R',-1))]
    d=posed(p,mixe(expr('triste'),expr('vazio',pal=.54+.4*(tp>.4),ox=0,oy=.03),k),(-.4,0,1.0),0,t=t,wind=.12+.2*(0<k<1),hand=hh if kk>.02 else None,maos='punho' if kk>.4 else None,pulso={'L':((-.35,1,.15),(-.2,.2,-1),kk),'R':((.35,1,.15),(.2,.2,-1),kk)} if kk>.02 else None)[:3]
    a0=T_[0]-.42;X=4.6-(4.6+.95)*sm((u-(b3-.5))/(a0-b3+.65)) if u<T_[1]+.22 else -.95-4.2*sm((u-T_[1]-.22)/1.1);mv=(u<a0+.12) or u>T_[1]+.22;g=max(0,min(1,(u-a0)/.3))*(1-rampa(u,T_[1]+.1,T_[1]+.36));ht=min(abs(u-h) for h in T_);y=8.15+.8*min(1,ht/.13)
    q,_=homem(walk(X*1.15,.62,head=(0,0,0)) if mv and g<.02 else idle(t*.8,spine=(12*g,0,0)),(X,0,-.85),-90*(1-max(0,min(1,(u-a0+.1)/.25)))-90*rampa(u,T_[1]+.2,T_[1]+.4),t,hand=('L',tuple(mix((1.6,4.6,.6),(.62,y,1.75),g))) if g>.02 else None,maos={'L':'reta'} if g>.02 else None,pulso={'L':((-.1,-.05,1),(0,-1,0),g)} if g>.02 else None,espadas=dict(R=CALMO['R']))
    z=x/(D-b3);return tela(join(*A,put(pedra_banco(),(-.4,0,.6)),q,d,poeirao((-.4,.3,1),u-e('senta')-.48,14,3,.4,.8,'#cdbca0',.5)),mix((2.6,4.4,17.),(1.0,4.6,14.6),sm(z)),mix((-.2,4.9,0),(-.3,4.7,0),z),44,'florada',[FR(1.05,3,13)],t=t,ext=20,cen=(0,4,0))
# ---- 6. a danca: um plano so
TH0,TH1=-20.,28.
P_DON=rot('y',TH1)@V(-5.6,0,-1.3)   # a pedra onde ele assiste
def s_danca(u,D,t):
    e=em_('danca');h1=e('de',1)+.10;h2=e('de',3)+.12;f0=e('até')+.02;f1=e('inteira')+.12;hc=e('derruba')+.14;hv=e('assiste')-.02;nf=13;HF=[f0+(f1-f0)*i/(nf-1) for i in range(nf)];TP='hvregvhergvhr'
    An=[14,70,118,50,2,88,134,40,8,66,110,60,24];SP=[V(-.9+4.3*math.cos(math.radians(a)),0,.4-4.0*math.sin(math.radians(a))) for a in An]
    B=rota([(0,(5.6,0,-2.2)),(h1-.55,(5.2,0,-1.2)),(h1,(3.1,0,-.2)),(h1+.35,(3.0,0,-.2)),(h2-.42,(4.6,0,-2.4)),(h2,(3.0,0,-1.8)),(h2+.25,(3.1,0,-1.9)),(f0-.12,SP[0])]+[(h+d,SP[i+j]) for i,h in enumerate(HF[:-1]) for d,j in((.02,0),((HF[1]-HF[0])*.80,1))]+[(f1+.1,SP[-1]),(hc-.2,(1.4,0,-2.5)),(hc,(1.4,0,-2.5))],u)
    M_=rota([(0,(-.1,0,-.2)),(h1-.36,(-.2,0,-.1)),(h1-.02,(-1.2,0,1.3)),(h2-.5,(-1.2,0,1.0)),(h2,(-1.5,0,.4)),(f0,(-.9,0,.4))]+[(h,(-.9+.55*math.sin(i*2.1),0,.4+.45*math.cos(i*1.7))) for i,h in enumerate(HF)]+[(f1+.18,(-1.2,0,.3)),(hc-.18,(-.9,0,.0)),(hc+.12,(2.6,0,-.1)),(hc+.75,(3.9,0,.2)),(D,(4.3,0,.4))],u)
    # ela
    H=[(h1,'v'),(h2,'h')]+list(zip(HF,TP));j=max([0]+[i for i,(h,_) in enumerate(H) if u>h-.10]);h,tp=H[j];nx=H[min(j+1,len(H)-1)];ar=rampa(u,h1-.75,h1-.25);k=(u-h+.10)/.16
    if u>h+.12 and nx[0]>h and nx[0]-u<.45 and nx[0]-u>.10: h,tp=nx;k=0   # ja arma o proximo
    pr,hn,dr=g_malenia(max(0,k),tp);dr=mix(dr,(.5,-1.3,.35),rampa(u,h1-.07,h1+.03)) if h==h1 else dr;cai_=rampa(u,hc+.30,hc+1.0);by=rumo(B,M_) if u<hc-.1 else rumo((1.4,0,-2.5),(-.6,0,1.2));P_=idle(t,**{q:tuple(np.array(v)*ar) for q,v in pr.items()})
    if cai_>0: P_=pm(P_,agachado(t,1.,spine=(26,0,0),head=(26,0,0)),cai_)
    b,I_=malenia(P_,B-V(0,.0,0),by+8*math.sin(t*2)*(ar<1),t,1.35,hand=('R',tuple(mix(mix((-1.7,4.4,.8),hn[1],ar),(-1.5,4.2,1.3),cai_))),espada=tuple(mix(mix((-.5,-1,.35),dr,ar),(-.8,-.75,.15),cai_)),vento=1.2+.8*(f0<u<f1)-.8*cai_)
    b=vira_petalas(b,rampa(u,hv-.05,hv+1.75),t,900,3,(-3.4,3.2,3.0),sz=.26)
    # ele: passos curtos, o corpo desvia e o pote fica parado
    i=min(nf-1,max(0,int((u-f0)/(HF[1]-HF[0])+.5)));w=max(0,1-abs(u-HF[i])/.11) if f0-.1<u<f1+.1 else 0;v1=max(0,1-abs(u-h1)/.35);v2=sm(max(0,1-abs(u-h2)/.42));yw=rota([(0,rumo((0,0,0),(4,0,-1.5))),(h1,60),(h2,96),(f0,75),(f1,68),(hc-.1,60),(hc+.3,86),(hc+1.0,52),(D,30)],u);fz_=u*7.5;am=.42 if (h1-.4<u<h1 or h2-.4<u<hc+.8) else .05
    p=walk(fz_,am,head=(0,0,0));p['spine']=(4-40*v2-6*w*(i%2),16*w*(1 if i%2 else -1)+20*v1,13*w*(1 if i%3 else -1.3)-9*v1);cz=rampa(u,hc-.22,hc-.04)*(1-rampa(u,hc+.45,hc+.9));cr=rampa(u,hc-.04,hc+.08)
    es=dict(R=(tuple(mix((-.25,-1,.45),mix((.7,.75,.2),(-1,.05,.35),cr),cz)),0),L=(tuple(mix((.25,-1,.45),mix((-.7,.75,.2),(1,.05,.35),cr),cz)),180));hh=[('R',tuple(mix((-1.75,4.3,.5),mix((.55,6.3,1.5),(-2.1,5.5,.9),cr),cz))),('L',tuple(mix((1.75,4.3,.5),mix((-.55,6.0,1.6),(2.1,5.5,.9),cr),cz)))]
    q,_=homem(p,M_,yw,t,hand=hh,espadas=es,tomba=nivel(p,yw))
    # a camera da a volta; a pedra dele fica parada no canto
    th=TH0+(TH1-TH0)*sm(u/(D*.97));z=sm(u/D);Rt=rot('y',th);fo=rampa(u,hc,hv+.4);eye=Rt@V(-.9,5.8-.6*z,28.-4.2*z);at=Rt@V(-.9,4.9-.3*fo,0)
    jw=rota([(0,.0),(h1,.05),(h1+.3,.18),(h2+.3,.34),(f0+.3,.5),(f1,.85),(hc+.2,1.),(D,1.)],u);ex=mixe(mixe(expr('vazio',pal=.5),expr('curioso'),rampa(u,h1,h1+.3)),expr('surpreso',ab=0,larg=.62+.30*jw,olho=1.1+.14*jw,altL=.2+.12*jw,altR=.2+.12*jw),rampa(u,h2,h2+.35));ex['ab']=1.25*float(jw);kk=1-rampa(u,h2+.1,h2+.5);oc=rumo(P_DON,B);yd=TH1+34;pf=rampa(u,hv+.55,D-.05);eye=mix(eye,P_DON+rot('y',yd-14)@V(.9,6.3,11.6),pf);at=mix(at,P_DON+rot('y',yd-14)@V(.5,5.0,0),pf);s_=.05*math.sin(t*13)*(f0<u<f1)
    d=posed(sitp(t,spine=(20-14*(1-kk)-6*jw,0,0),head=(-2-7*jw,max(-38,min(38,(oc-yd)*.45)),0),thighL=(-80,0,11),thighR=(-80,0,-11),armL=(-24,0,6),armR=(-24,0,-6),bob=-3.05+s_),ex,P_DON,yd,t=t,wind=.15+.3*(f0<u<f1),hand=[(n_,tuple(mix((s*1.15,4.35,1.75),(s*.50,6.32,1.42),kk))) for n_,s in(('L',1),('R',-1))],maos='punho' if kk>.5 else 'solta',pulso={'L':((-.35,1,.15),(-.2,.2,-1),kk),'R':((.35,1,.15),(.2,.2,-1),kk)},fala=False)[:3]
    # os golpes
    TT=[];O=lambda c,g,inc=0: olha_para(eye,c,g)@rot('x',inc)
    c=B+V(-.6,6.5,.6);TT+=[talho(c,O(c,0,30),5.2,112,232,u-h1+.10,.34,'#ff4a3a',1.35),burst(V(.6,.5,.3),u-h1-.05,26,'#ff9a80',4,11,.18,.7),poeirao((.6,.1,.3),u-h1-.03,14,3,.45,.8,'#cdbca0',.5)];c=V(-.9,7.9,.5);TT.append(talho(c,O(c,0,72),5.0,-20,200,u-h2+.10,.34,'#ff4a3a',1.3))
    for i,h in enumerate(HF):
        if 0<=u-h+.08<.55: c=V(-.9,5.6+.8*math.sin(i*2.6),.4)+(SP[i]-V(-.9,0,.4))*.30;g=(i*137)%360;TT.append(talho(c,O(c,g,(38,62,20,70)[i%4]),4.5+.5*(i%3),-30,170,u-h+.08,.32,('#ff4a3a','#ff7a5a','#ff3048')[i%3],1.15))
    c=V(1.3,6.0,-1.9);TT+=[talho(c,O(c,34),5.0,200,-20,u-hc+.08,.36,'#ffc85a',1.3),talho(c,O(c,-34),5.0,-20,200,u-hc,.36,'#ffc85a',1.3),burst(c,u-hc-.02,60,'#ffd98a',3,17,.22,.8)]
    fr=f0-.1<u<f1+.2;pt=[petalas(t,170,(0,8,-2),(30,18,26),3),rodamoinho(t,int(150*rampa(u,f0-.2,f0+.4)*(1-rampa(u,f1,hc+.3))),(-.2,0,-.6),6.5,12,vel=5.)]
    fl=max(0,1-abs(u-hc-.03)/.16);sk=.05+.22*max([0]+[1-(u-h)/.10 for h in HF if u>=h])+.35*max(0,1-(u-h1)/.2)*(u>h1)+.55*max(0,1-(u-hc)/.3)*(u>hc);cl=clima('florada','florada_noite',.52-.30*rampa(u,hc+.3,hv+1.));el=(P_DON+rot('y',yd)@V(1.0,7.2,6.5))
    if pf>0: ro_=P_DON+rot('y',yd)@V(0,6.4,1.4);b=abre_visao(b,eye,ro_,3.*pf);pt=[abre_visao(q_,eye,ro_,3.*pf) for q_ in pt]
    return tela(join(*arena(),put(pedra_banco(),P_DON+rot('y',yd)@V(0,0,-.4),yd),d,q,b,*TT,*pt),eye,at,50,cl,[(*(Rt@V(3,9,12)),1.0,.78,.6,18),(*el,.85,.62,.42,7),(*(mix(B,V(0,0,0),.25)+Rt@V(1.5,10,8)),1.05,.84,.66,11),(1.,6,1.,2.2*fl,1.6*fl,.7*fl,12)],t=t,ext=26,cen=(-1,5,-1),shake=sk,expo=1.06+.35*fl)
# ---- 7. proximo: a reverencia, e o mesmo pe em outros mundos
@unico
def _mundo(n):
    if n=='neve': return join(SNOW,TREES)
    if n=='selva': a,b=lg.templo();return join(put(a,(0,0,-16)),put(b,(0,0,-16)))
    if n=='areia': return deserto()
    if n=='lua': return join(RUIN,MOON)
    if n=='vila': a,b=lg.praca();return join(put(a,(0,0,2)),put(b,(0,0,2)))
    if n=='forno': return forno()
    if n=='campo': a,b=lg.estrada();return join(put(a,(0,0,-6)),put(b,(0,0,-6)))
    if n=='salao': return salao()
    return join(*arena())
MUNDO=(('neve','neve',SL),('selva','selva',0),('areia','areia',0),('campo','tarde',0),('lua','lua',0),('vila','dia',0),('forno','rubro',0),('flores','florada',0),('salao','sala',0))
def _pisca_mundo(i,x,t,ang,perto=1.):
    """o mesmo pe pisando no mundo i, na frente de alguem caido. x = segundos desde a pisada"""
    n,cl,sl=MUNDO[i];q=_G[(i*3+2)%8];k=rampa(x,.10,.38);l=1-sm((x+.30)/.30);p=idle(t,head=(12,0,0),thighR=(-58*l,0,0),shinR=(52*l,0,0),footR=(-8*l,0,0),thighL=(6*l,0,2));y=lambda z:sl*z
    g_=rampa(x,-.02,.22);h,_=homem(p,(-1.3,y(1.2),1.2),ang,t,espadas=dict(L=CALMO['L']),hand=('R',tuple(mix((-1.75,4.3,.5),(-1.25,4.05,2.15),g_))),maos={'R':'aberta'},pulso={'R':((-.15,-.12,1),(.1,1,.1),g_)});f=V(0,0,1.);c=aventureiro(q[0],q[1],de_brucos(t,cab=-62-16*k,armL=(-150,0,-34),armR=(-150,0,34)),mixe(expr('dor',ab=.1),expr('feliz',ab=.25),k),(2.3,.95+y(-9.4),-9.4),-10,t,k=i)[0]
    L=[_mundo(n),h,c,poeirao((-1.6,.1+y(1.8),1.8),x,20,i,.42,.9,'#eef4ff' if n=='neve' else '#cdbca0',.45)]
    if n=='neve': L.append(motes(t,120,(0,8,0),(24,18,24),6,'#eef4ff',.09,-4,1.1,1.2))
    e_=V(1.7-.5*x,2.2,13.6-1.2*x)/V(1,1,perto);return tela(join(*[g for g in L if g is not None]),e_+V(0,y(8) if sl else 0,0),(.1,1.75,-2),47,cl,[(3,8,10,1.5,1.15,.8,16),(-3,3,-4,.7,.6,.5,8)],t=t,ext=26,cen=(0,4,-3),shake=.04+.42*max(0,1-x/.16)*(x>0))
def s_proximo(u,D,t):
    e=em_('proximo');H=[e('próximo'),e('próximo',1),e('próximo',2)];b=[H[0]-.46,H[1]-.40,H[2]-.36];a=H[2]+.30
    H+=[a+.10,a+.34,a+.54,a+.70,a+.82];b+=[a,a+.25,a+.46,a+.63,a+.77]
    if u>=b[0]: i=max(j for j,x in enumerate(b) if u>=x);return _pisca_mundo(i,u-H[i],t,(172,196,160,186,168,192,164,180)[i])
    s0=e('some');r_=rampa(u,.42,e('reverência')+.02);v=rampa(u,e('reverência')+.42,s0-.02);c=r_*(1-v);es=rampa(u,e('reverência')+.02,e('reverência')+.24)*(1-rampa(u,e('reverência')+.42,s0-.10));m_=rampa(u,e('reverência')+.10,e('reverência')+.28)*(1-rampa(u,s0-.12,s0+.10));tq=max(0,1-abs(u-s0+.10)/.10)
    pt=lambda s:(s*(1.75-.10*m_),8.05,.85+.2*c);es_={} if m_>.02 else dict(R=((-.35-.4*c,-1,-.2*c+.3),0),L=((.35+.4*c,-1,-.2*c+.3),180));h,_=homem(idle(t*.8,spine=(54*c,0,0),head=(10*c,0,0),armL=(-10*c+34*c,0,9+26*c),armR=(-10*c+34*c,0,-9-26*c),thighL=(-6*c,0,3)),(0,0,0),-6,t,hand=[(n,tuple(mix((s*1.75,4.3,.4),pt(s),m_))) for n,s in(('L',1),('R',-1))] if m_>.02 else None,maos='aberta' if m_>.3 else None,pulso={'L':((0,1,.1),(-1,0,0),m_),'R':((0,1,.1),(1,0,0),m_)} if m_>.02 else None,espadas=es_,tomba=(30*es,0,9*es),sobe=.75*es+.06*tq)
    es2=[put(catana('#6b2226'),(-3.0,3.9,.2),R=eul(0,160,184)),put(catana('#26304a'),(3.0,3.9,.2),R=eul(0,20,176))] if m_>.02 else []
    k=rampa(u,s0+.02,b[0]-.05);h=some(join(h,*es2),k,t);d=posed(sitp(t,spine=(8,0,0),head=(-6,0,0)),expr('surpreso',ab=.75,olho=1.25),(-3.9,0,-6.4),24,t=t,wind=.12,fala=False)[:3];z=u/b[0];g=1-abs(2*k-1) if 0<k<1 else 0
    return tela(join(*[q for q in(*arena(),put(pedra_banco(),(-3.9,0,-6.8),24),d,h,petalas(t,90,(0,7,0),(20,16,18),3),motes(t,int(50*(k>0)),(0,7,0),(5,12,5),4,'#ffd98a',.07,3.)) if q is not None]),mix((.7,5.8,17.6),(-.6,6.4,15.6),sm(z)),mix((-1.0,5.6,0),(-1.0,6.0,0),z),46,'florada',[FR(1.,3,13),(0,6,3,2.4*g,1.7*g,.7*g,8)],t=t,ext=22,cen=(0,5,0))
# ---- 8. lenda: a fogueira e as sombras na parede
_RODA=[('jovem','cacador',-1.0,-5.4,6),('bone','guerreiro',-4.6,-4.6,38),('moca','ladino',2.7,-5.8,-14),('velho','mago',5.6,-3.4,-48),('loiro','paladino',-6.9,-1.0,74),('mulher','xama',-6.0,5.6,126),('touca','sacerdote',6.4,5.4,-128)]
ZP=-13.
@unico
def _paredao():
    m=M();blocos(m,-26,26,-.4,34,ZP,'#8a6a56',9,None,(2.,2.8),(3.4,6.));r=don.rng
    for i in range(20): a=r.uniform(0,6.28);R=r.uniform(12,24);rock(m,(R*math.sin(a),-.1,abs(R*math.cos(a))+2),r.uniform(.5,1.2),'#5a4a44')
    return join(static(ground('#5a4940',60,34,4,.12,9)),static(m))
def s_lenda(u,D,t):
    e=em_('lenda');b1=e('outro')-.12;b2=e('em')-.10;LF=V(0,2.6,1.2);L=[_paredao(),bacia((0,0,0)),fogueira(t,1.05,(0,0,0))];ex=rampa(u,b2,e('cara'));k=rampa(u,e('cara')-.1,e('pote')+.30);S=[];eu=e('comigo');Lz=max(0,min(1,(u-eu)/.25))
    for i,(n,tr,x,z,y) in enumerate(_RODA):
        w=t+i*1.3;h=dict(maos=None);ro=expr('feliz',ab=.3+.3*abs(math.sin(w*6)))
        if i==0:   # imita o pote, com as maos na cabeca
            g=rampa(u,.25,.6);p=idle(w,bob=-.25*abs(math.sin(u*8))*g,hips=(0,0,7*math.sin(u*8)*g),thighL=(-22*max(0,math.sin(u*8))*g,0,0),shinL=(30*max(0,math.sin(u*8))*g,0,0),thighR=(-22*max(0,-math.sin(u*8))*g,0,0),shinR=(30*max(0,-math.sin(u*8))*g,0,0),head=(0,0,8*math.sin(u*8)*g));h=dict(hand=[('L',tuple(mix((1.7,4.4,.6),(1.45,8.5,.5),g))),('R',tuple(mix((-1.7,4.4,.6),(-1.45,8.5,.5),g)))],maos='aberta',pulso={'L':((-.55,1,0),(-1,-.4,0),g),'R':((.55,1,0),(1,-.4,0),g)})
        else:
            q=rampa(u,eu+(-.12 if i==2 else .30+.13*((i*5)%7)),eu+(.12 if i==2 else .52+.13*((i*5)%7)));p=pm(faz('ri',n,w,i),faz('acena',n,w,i),q);p['bob']=.28*abs(math.sin(w*5.5))*q
            if q>0: h=dict(hand=[('R',tuple(mix((-1.7,4.5,.8),(-2.15-.22*math.sin(w*8),8.45,.55),q)))],maos={'R':'aberta'},pulso={'R':((-.15,1,.1),(0,-.1,-1),q)})
        a,_=aventureiro(n,tr,p,ro,(x,0,z),y,w,k=i,**{c:v for c,v in h.items() if v is not None});L.append(a)
        s_=sombra(a,LF,(0,0,1),ZP,'#2a1712',.001,.10)
        if ex>0: T=s_[0].copy();T[:,:,0]*=1-.86*ex;T[:,:,1]*=1-.55*ex;s_=(T,s_[1]+(srgb('#8a5a40')*.55-s_[1])*max(0,ex-.75)*4,s_[2])
        if ex<1: S.append(s_)
    if k>0:   # todas as sombras juntas viram ele
        g=1+.012*math.sin(t*11);h,_=homem(idle(t*.8),(0,0,0),0,t,espadas=dict(R=((-.45,-1,.05),0),L=((.45,-1,.05),180)));T=h[0]*[2.55*g*(.35+.65*k),2.55*g*max(.02,k),0]+[.12*math.sin(t*7),-.3,ZP+.16];S.append((T,np.tile(srgb('#1d0e0b'),(len(T),1)),np.full(len(T),.001)))
    z=sm(u/b2) if u<b2 else 1
    if u<b1: eye,at,fv=mix((-2.2,5.6,17.),(-1.4,5.8,14.2),sm(u/b1)),mix((-1.6,5.4,-1),(-1.2,6.0,-1),sm(u/b1)),46
    elif u<b2: x=(u-b1)/(b2-b1);eye,at,fv=mix((2.8,5.2,15.5),(.4,5.6,21.),sm(x)),mix((2.8,6.2,-1),(0,6.4,-1),sm(x)),46
    else: x=sm((u-b2)/(D-b2));eye,at,fv=mix((.4,5.6,21.),(0,8.4,29.),x),mix((0,6.4,-1),(0,12.4,-6),x),46+5*x
    f=1+.12*math.sin(t*11)+.08*math.sin(t*23+1);return tela(join(*[q for q in L+S if q is not None],motes(t,60,(0,6,0),(6,12,5),3)),eye,at,fv,'sala',[(0,2.8,.6,3.4*f,1.5*f,.45*f,8),(0,9,-6,1.9*f,.95*f,.38*f,15),(0,7,13,.45,.32,.26,14)],t=t,ext=26,cen=(0,5,-3),shake=.02)
# ---- 9. riscos: a parede das vitorias
RC=20;RP=(1.62,1.62);R0=4.2
def s_riscos(u,D,t):
    e=em_('riscos');m1=e('mil');m2=e('quatro');b=e('quatro',1)-.12;c0=e('depois')
    n=int(240+u*3.3+756*rampa(u,m1-.40,m1+.42)**1.3) if u<c0+.3 else int(1000+3000*rampa(u,e('passou')-.15,e('mil',1)+.12)**1.15)
    base=lambda q: put(riscos(q,RC,RP,.09,sobe=True),(0,R0,0))
    cl=clima('sala','tarde',.62)
    if u<b:
        w=lambda x:rota([(0,(2.6,6.0,13.5)),(m1-.42,(1.0,7.4,15.5)),(m1+.55,(0,11.5,34)),(c0+.3,(0,12.5,36)),(e('mil',1)+.25,(0,33.,72)),(b,(0,33.5,69.5))],x);g=rota([(0,(-.6,6.4,0)),(m1-.42,(-.6,6.8,0)),(m1+.55,(0,12.0,0)),(c0+.3,(0,12.6,0)),(e('mil',1)+.25,(0,33.6,0)),(b,(0,33.4,0))],u)
        x=max(0,1-abs((u*3.3)%1-.5)*2) if u<m1 else 0;h,I_=homem(idle(t*.8,head=(0,0,0)),(-2.2,0,2.7),180,t,hand=('R',(-.6,6.9-1.2*x,1.6)),espadas=dict(R=((.12,.62,.55),0),L=CALMO['L']))
        q=join(muro(),base(n),h,motes(t,40,(0,8,3),(20,16,6),4,'#ffcf8a',.05,.5),burst(V(I_['ponta']['R'][0],I_['ponta']['R'][1],.3),(u*3.3)%1*.3,12,'#ffd070',int(u*3.3),4,.08,.3) if u<m1 else None)
        hit=max(max(0,1-abs(u-m1-.10)/.2),max(0,1-abs(u-e('mil',1)-.12)/.25));el=w(u);return tela(q,el,g,50,cl,[(-6,10,12,1.35,1.02,.72,18),(*(g+V(-8,6,26)),1.1,.72,.46,42)],t=t,ext=max(16,el[2]*.62),cen=(0,el[1],0),shake=.03+.5*hit*(el[2]/40))
    x=u-b;fz=.42;k=sm(min(1,max(0,x-.30)/.22));sai=u>b+.95;X=-1.8 if not sai else -1.8+3.1*(x-.95);gi=180 if not sai else 180-90*sm((x-.95)/.35);g_=min(3999,4000)
    P_=(-3.35,6.55);ho=(-.55,7.0-1.25*k,1.62) if x<.8 else None
    h,I_=homem(idle(t*.8,head=(0,0,0)) if not sai else walk((x-.95)*6.4,.72,head=(0,0,0)),(X,0,2.7),gi,t,hand=('R',ho) if ho else None,espadas=dict(R=((.12,.62,.55) if ho else CALMO['R'][0],0),L=CALMO['L']))
    a=put(riscos(1,1,RP,.12,cor='#fff0d0',ultimo=k,al=1.5),(X*0-2.02,6.7,.02)) if k>0 else None;z=x/(D-b)
    # em volta do lugar dele a parede ficou lisa: e ali que entra mais um
    R_=riscos(4000,RC,RP,.09,sobe=True);T=R_[0]+V(0,R0,0);cc=T.mean(1);n2=len(cc)//2;m_=(np.abs(cc[:,0]+2.0)>1.45)|(np.abs(cc[:,1]-6.6)>1.3);R_=(T[m_],R_[1][m_],R_[2][m_])
    return tela(join(muro(),R_,h,a,burst((-2.4,6.6,.4),x-.36,20,'#ffd070',3,6,.10,.4),motes(t,30,(0,7,3),(14,12,6),4,'#ffcf8a',.05,.5)),mix((2.2,5.6,19.5),(1.2,5.4,17.5),sm(z)),mix((-.8,6.2,0),(1.0,6.0,0),sm(z)),48,cl,[(-6,10,12,1.4,1.05,.74,18),(6,6,14,.6,.45,.35,14)],t=t,ext=20,cen=(0,6,0),shake=.25*max(0,1-abs(x-.14)/.2))
# ---- 10. entrevista
@unico
def _set():
    a,b=lg.estrada();return join(put(a,(0,0,0)),put(b,(0,0,0)))
def s_entrevista(u,D,t):
    e=em_('entrevista');b1=e('ele')-.12;b2=e('acertado',fim=True)+.12;a1=e('você')+.02;a2=e('acertado')+.05;bp=e('pote')+.0;T1=e('dá')-.02;T2=e('sorte')+.02;a3=e('sorte',fim=True)+.04
    pa=max(0,1-min(abs(u-T1),abs(u-T2))/.10);tg=rampa(u,T1-.36,T1-.12)*(1-rampa(u,T2+.16,T2+.4));to=max(0,1-abs(u-bp)/.12)
    # ele: imovel, o pote nem mexe com as flechas; so a mao explica
    ge=rampa(u,b1+.05,b1+.4)*(1-rampa(u,b2-.5,b2-.1));w=.5+.5*math.sin((u-b1)*5.2);hd=tuple(mix(mix((1.75,4.2,.6),(1.95,5.5+.35*w,1.5),ge),(1.72,8.55+.42*(1-pa),1.0),tg))
    pose=idle(t*.8,head=(0,0,0),spine=(-2-3*tg,0,0));q,I_=homem(pose,(2.0,0,0),-34,t,hand=('L',hd) if max(ge,tg)>.01 else None,maos={'L':'aberta'},pulso={'L':(tuple(mix((.35,.5,1),(-.1,1,.35),tg)),tuple(mix((-.3,1,-.2),(-1,-.1,-.2),tg)),max(ge,tg))},espadas=dict(R=CALMO['R']),tomba=(0,0,2.2*pa+1.5*to))
    # o Donecker com o microfone
    me=rampa(u,b1-.10,b1+.18);nk=to;fl=u>=a2+.03;susto=rampa(u,a2+.02,a2+.12)*(1-.55*rampa(u,b2,b2+.5));yw=62;mh=V(-.75,6.0,1.3);mp=V(-.35+.12*nk,6.55,2.15+.22*nk);h=mix(mh,mp,me);ap=(1-me)*rampa(u,e('por')-.05,e('por')+.2)
    fx=mixe(expr('curioso',ab=.0),expr('surpreso',oy=.16,olho=1.2),susto) if u>b1 else None
    p=idle(t,head=(-3-8*susto,-6*me+10*(1-me),0),spine=(3,0,0));hh=[('R',tuple(h))]+([('L',tuple(mix((1.75,4.2,.6),(1.2,4.9,2.2),ap)))] if ap>.01 else []);dr=tuple(mix((.35,.85,-.35),(.25,.62,.75),me));P0=(-2.5,0,.6)
    d=posed(p,fx,P0,yw,t=t,wind=.25,hand=hh,maos={'R':'punho','L':'apontar' if ap>.4 else 'solta'},pulso={'R':cabo('R',dr,(.3,-.2,1)),**({'L':((-.1,-.1,1),(0,-1,0),ap)} if ap>.01 else {})},fala=u<b1);W=d[3];d=d[:3];c,_=palma(W,'R',.14);mic=put(microfone(),c-(rot('y',yw)@(V(*dr)/np.linalg.norm(dr)))*.0,R=align(V(0,1,0),rot('y',yw)@(V(*dr)/np.linalg.norm(dr))),s=.80)
    L=[_set(),q,d,mic,motes(t,40,(0,6,0),(22,12,18),4,'#ffe6b0',.06,.4,1.2)]
    if fl:   # a flecha espetada no chapeu, ainda tremendo
        A_,b_=W['hat'];v=math.sin((u-a2)*46)*math.exp(-(u-a2)*5)*.16;dl=rot('y',yw).T@V(-1,-.32+v,-.30);dl/=np.linalg.norm(dl);f=flecha(V(0,9.75,0)-dl*3.5,dl);L.append((f[0]@A_.T+b_,f[1],f[2]))
    L.append(voa(u,a1,(.35,6.9,1.2),(-9,5.9,.2)));L.append(voa(u,a2,(-.4,9.9,1.4),(-9,8.7,.4)) if u<a2+.04 else None)
    if u>a3-.2:   # a ultima bate no barro e ricocheteia
        x=u-a3;pt=V(3.35,9.0,.9)
        if x<0: L.append(voa(u,a3,pt,pt-V(9,.6,.4)))
        else: R=rot('z',x*900)@rot('y',90);L.append(put(flecha_(),pt+V(3.*x*4,9*x-14*x*x,3.*x),R=R))
        L.append(burst(pt,x,26,'#fff0c0',4,12,.12,.35))
    kb=max(0,1-abs(u-a2-.05)/.12)
    if u<b1: z=u/b1;eye,at,fv=mix((-.6,6.4,19.),(-.2,6.6,17.4),sm(z)),mix((-.1,5.9,0),(-.1,6.2,0),z),44
    elif u<b2: z=(u-b1)/(b2-b1);eye,at,fv=mix((.9,7.0,18.),(.4,7.2,16.4),sm(z)),mix((.25,6.8,0),(.1,7.2,0),z),45
    else: z=(u-b2)/(D-b2);eye,at,fv=mix((1.6,7.8,15.0),(1.2,8.0,13.4),sm(z)),mix((.55,7.6,0),(.75,7.8,0),z),46
    return tela(join(*[g for g in L if g is not None and len(g[2])]),eye,at,fv,'dia',[(4,9,12,.62,.50,.36,17)],t=t,ext=22,cen=(0,5,0),shake=.02+.16*kb+.05*to+.04*pa)
# ---- 11. presente
@unico
def _campina(): return campo()
def s_presente(u,D,t):
    e=em_('presente');c0=.40;ab=e('presente')-.02;g0=e('ele')-.10;p0=e('espada')-.38;p1=e('espada')+.16;b1=e('e',1)-.14;b2=e('uma')-.12
    q0=max(0,(c0-u)/.40);y=15*q0**1.6;bq=.35*abs(math.sin(max(0,u-c0)*13))*math.exp(-max(0,u-c0)*6);ag=rampa(u,1.55,b1+.05)*(1-rampa(u,p0,p1));lu=rampa(u,ab-.02,ab+.28)*(1-.45*rampa(u,p1,p1+.8));pl=max(0,1-abs(u-c0-.08)/.16)
    ot=132*livre((u-ab)/.30)-10*math.sin(max(0,u-ab-.28)*22)*math.exp(-max(0,u-ab-.28)*7)*(u>ab+.28);O=V(0,y+bq,3.7) if u<b2 else V(-3.7,0,1.6);L=[_campina(),engradado(O,ot,0 if u<b2 else 32,.84,rot('z',9*q0)),poeirao((0,.1,3.0),u-c0,30,3,.5,1.2,'#c9b48a',.34)]
    sr=rampa(u,p0,p1);es=max(0,u-p1);am=min(1,es/.5)*(1.-.35*rampa(u,D-.7,D));tb=am*(15*math.sin(es*3.9)+5*math.sin(es*7.3));tz=am*7*math.sin(es*3.1+1);ol=rampa(u,.75,1.05)*(1-rampa(u,p0,p1))
    if u<p0:
        rm=max(0,1-abs((u-g0)%.22-.11)/.11)*(u>g0+.12);HL=mix((1.75,4.3,.5),(1.05,4.6,2.0),ag);k=ag
        p=pm(idle(t*.8,spine=(20*ol,0,0),head=(0,0,0)),agachado(t,1,spine=(30+4*rm,0,0),head=(0,0,0)),ag);h,I_=homem(p,(0,.32*pl,.2),0,t,hand=[('L',tuple(HL)),('R',tuple(HL*[-1,1,1]))] if k>.02 else None,maos='segurar' if k>.4 else None,tomba=(9*ol+10*ag,0,10*math.sin(u*3.4)*ol*(u<b1)),sobe=.35*pl,espadas=None);L.append(h)
    else:   # a espada maior que ele
        s_=1.62;hl=V(0,mix(3.0,5.3,sr),1.55);R=eul(mix(-164,tb-4,sr),0,tz);x=.75*math.sin(es*3.9-.5)*am;p=pm(agachado(t,1,spine=(30,0,0),head=(0,0,0)),idle(t,spine=(-tb*.55-3,0,-tz*.6),head=(0,0,0),thighL=(-18*max(0,math.sin(es*7.8))*am,0,10),shinL=(26*max(0,math.sin(es*7.8))*am,0,0),thighR=(-18*max(0,-math.sin(es*7.8))*am,0,-10),shinR=(26*max(0,-math.sin(es*7.8))*am,0,0)),sr)
        ax=R@V(0,1,0);h,I_=homem(p,(tz*.03,0,.2+x),0,t,hand=[('R',tuple(hl+ax*.35)),('L',tuple(hl-ax*.55))],maos='punho',pulso={'R':cabo('R',ax,(.6,.1,.6)),'L':cabo('L',ax,(-.6,.1,.6))},tomba=(tb*.5,0,-tz*1.3));W=I_['W'];c,_=palma(W,'R',.12);E_=put(espadao('#b9b4c0','#f0e6d2'),I_['g'](c),s=s_,R=R);tip=E_[0].reshape(-1,3)[E_[0].reshape(-1,3)[:,1].argmax()];L+=[h,E_,brilhinho(tip,max(0,1-abs(u-p1-.16)/.26),V(0,6,24),3.,'#fff2cc',90*u),talho((0,5.6,2.4),rot('y',90),9.0,-70,86,u-p0-.02,.36,'#ffd070',1.6) if sr<1.1 else None]
    if lu>.02: L.append(motes(t,int(46*lu),(0,5,4),(4.5,8,3),4,'#ffd070',.08,2.4))
    f=lu*(1+.06*math.sin(t*9))
    if u<b1: z=u/b1;eye,at,fv=mix((3.2,4.2,20.5),(2.0,5.2,18.6),sm(z)),mix((0,4.6,1),(0,4.3,1),z),48
    elif u<b2: z=(u-b1)/(b2-b1);eye,at,fv=mix((-2.8,6.4,18.4),(-1.2,6.8,16.2),sm(z)),mix((0,3.7,1.5),(0,4.1,1.5),z),45
    else: z=(u-b2)/(D-b2);eye,at,fv=mix((3.6,3.6,20.),(1.6,4.6,24.5),sm(z)),mix((0,6.6,1),(-.2,8.0,1),rampa(z,0,.35)),52
    return tela(join(*[g for g in L if g is not None and len(g[2])]),eye,at,fv,'tarde',[(-5,9,13,.60,.46,.36,16),(O[0],3.0,O[2]+.4,1.7*f,1.15*f,.40*f,7),(0,7.5,5.4,.75*f,.52*f,.22*f,7)],t=t,ext=22,cen=(0,5,1),shake=.02+.5*max(0,1-abs(u-c0-.02)/.16)*(u>c0-.02))
# ---- 12. fila de fas
_FAS=[('jovem','cacador'),('moca','ladino'),('bone','guerreiro'),('mulher','mago'),('loiro','paladino'),('aba','xama'),('touca','sacerdote'),('velho','novato')]
def _luzinha(p,d,t,i): c=('#ffd070','#ff9a50','#ffe6a0','#ff7a6a')[i%4];m=M();lathe(m,[(.05,.09),(.4,.13),(1.7,.13),(1.95,.05)],'x',srgb(c),p,align(V(0,1,0),d),seg=6);return lum(static(m),2.3)
def _fas(t,n,o,passo,yaw,v=1.):
    """fila de gente acenando com luzinhas"""
    L=[]
    for i in range(n):
        a,b=_FAS[i%8];w=t+i*.7;p=faz('acena',a,w,i);p['bob']=.22*abs(math.sin(w*5))*v;g=(14+20*math.sin(w*5.5)*v);p['armR']=(-172,0,g);p['foreR']=(-6,0,0);P=V(*o)+V(*passo)*i;q,I_=aventureiro(a,b,p,expr('feliz',ab=.35+.3*abs(math.sin(w*4))),P,yaw,w,k=i);c,_=palma(I_['W'],'R',.10,.30);L+=[q,_luzinha(I_['g'](c),rot('y',yaw)@V(-math.sin(math.radians(g*1.3)),1,.12),t,i)]
    return L
@unico
def _canto(): a=pedra_banco();b,c=espada_partida();return a,b,c
def s_fila_de_fas(u,D,t):
    e=em_('fila-de-fas');b1=e('ele',1)-.14;pa=e('mas')-.02;b2=e('dizia')+.02;b3=e('quem')-.10;A=arena();Q=V(9.5,0,-3.5);cl='florada_noite'
    if u<b1:   # a fila chama por ele
        z=u/b1;ch=1.9-1.9*sm(z);h,_=homem(walk(u*4.6,.55*(1-z),head=(0,0,0)),(2.0,0,6.2+ch),190,t,espadas=CALMO);L=A+_fas(t,8,(-2.4,0,-1.5),(1.35,0,-2.5),14)+_fas(t+3,3,(-5.6,0,-3.2),(-.6,0,-3.4),24)+[h];return tela(join(*L,motes(t,46,(0,6,-4),(18,12,16),3,'#ffd070',.06,.8)),mix((-1.6,6.6,19.6),(.2,6.9,17.4),sm(z)),mix((-.3,5.7,0),(.3,5.9,0),z),46,cl,[(0,8,3,1.7,1.15,.55,13),(3,8,13,.55,.42,.40,11)],t=t,ext=26,cen=(0,5,-2))
    if u<b2:   # ele acena de volta, e para
        x=u-b1;w=rampa(x,.0,.22)*(1-rampa(u,pa+.05,pa+.55));v=math.sin(x*15)*(1-rampa(u,pa-.12,pa+.05));vi=rampa(u,pa+.12,pa+.75);p=idle(t*.8,head=(0,46*vi,0),spine=(0,12*vi,0),armL=(0,0,8));h,_=homem(p,(0,0,2),-8,t,hand=('R',tuple(mix((-1.75,4.2,.6),(-2.15+.22*v,7.2-1.1*rampa(u,pa+.05,pa+.5),.9),w))) if w>.01 else None,maos={'R':'aberta'},pulso={'R':((.30*v,1,0),(0,0,1),w)} if w>.01 else None,espadas=dict(L=CALMO['L']));z=x/(b2-b1);L=A+[put(catana('#6b2226'),(-3.4,3.9,1.4),R=eul(0,10,176)),h]+_fas(t,4,(-6.2,0,-7.5),(3.1,0,-.9),4)
        return tela(join(*L,motes(t,40,(0,6,-5),(18,12,12),3,'#ffd070',.06,.8)),mix((-1.4,6.2,16.8),(-.3,6.8,14.0),sm(z)),mix((0,6.0,0),(.3,6.8,0),sm(z)),46,cl,[(-2,8,8,1.35,.98,.55,11),(0,8,-3,1.4,.95,.45,10)],t=t,ext=20,cen=(0,5,-1))
    a,b,c=_canto();tr=mixe(expr('triste'),expr('surpreso',ab=.1,oy=.16),rampa(u,e('verdade')-.45,e('verdade')-.15));ol=rampa(u,e('sofrendo')+.05,e('sofrendo')+.5)
    son,I2=aventureiro('jovem','novato',sitp(t*.6,spine=(26-14*ol,0,0),head=(24-46*ol,-24*ol,0),armL=(-30,0,4),armR=(-34,0,-4)),mixe(expr('triste',pal=.5),tr,ol),Q,-26,t,k=3,maos='solta');cc,_=palma(I2['W'],'R',.12);es=[put(b,I2['g'](cc)*[1,0,1]+V(.1,3.4,.5),s=.9,R=eul(6,20,172)),put(c,Q+V(-2.6,.16,2.2),s=.9,R=eul(90,0,50)),put(a,Q-rot('y',-26)@V(0,0,.4),-26)]
    if u<b3:   # no canto escuro, alguem sozinho; ele larga a fila
        x=u-b2;z=x/(b3-b2);k=sm(z);h,_=homem(walk(x*5.2+1,.66,head=(0,0,0)),mix((-1.6,0,2.4),(2.8,0,1.2),z),108,t,espadas=CALMO)
        L=A+[son,*es,h]+_fas(t,5,(-9.5,0,-9.),(2.9,0,-1.6),16,.4);return tela(join(*L,motes(t,26,(-5,6,-8),(12,10,10),3,'#ffd070',.06,.8)),mix((5.2,4.6,21.),(6.2,4.7,17.2),k),mix((4.9,4.9,-2),(6.2,4.7,-2),k),48,cl,[(-5,8,-4,1.4,.92,.42,11),(9.5,8,1.5,.42,.50,.78,8),(2,8,9,.6,.46,.42,11)],t=t,ext=24,cen=(3,5,-3))
    x=u-b3;z=x/(D-b3);g=rampa(u,e('sofrendo')+.10,e('verdade')-.18);an=min(1,x/.62);h,_=homem(walk(x*5.2+3,.6*(1-an),head=(0,0,0),spine=(10*g,0,0)),mix((3.6,0,1.6),(5.5,0,.9),sm(an)),118,t,hand=('R',tuple(mix((-1.75,4.3,.6),(-.35,4.9,2.35),g))),maos={'R':('solta','aberta',g)},pulso={'R':((.1,-.15,1),(.1,1,.2),g)},espadas=dict(L=CALMO['L']))
    q=.35+.65*g;L=A+[son,*es,h]+_fas(t,4,(-1.0,0,-17),(3.4,0,-1.),6,.3);return tela(join(*L,motes(t,int(30*q),(7.5,5,0),(8,9,6),3,'#ffd070',.06,1.)),mix((5.4,4.4,17.6),(6.6,4.9,14.2),sm(z)),mix((7.0,4.9,-1),(7.5,4.7,-1),z),48,cl,[(7.2,6.4,3.2,1.55*q,1.05*q,.48*q,8),(4,8,8,.75,.55,.42,10),(11,8,2,.30,.36,.60,8)],t=t,ext=22,cen=(6,5,-2))
# ---- 13. antes: o tempo volta
@unico
def _bancada():
    m=M();c=srgb('#7d6e64');box(m,(0,3.05,0),(6.6,.62,2.6),'x',c,tap=(.98,.96));[box(m,(s*2.3,1.35,0),(1.1,2.8,2.0),'x',c*.8,tap=(.9,.94)) for s in(-1,1)];return static(m)
def _parede_riscos(n,cor='#e9d9bd'): return put(riscos(n,RC,RP,.09,cor=cor,sobe=True),(0,R0,0)) if n>=1 else None
def _digito(c,k,x,y,h=4.4):
    """algarismo riscado na pedra, de cima para baixo"""
    if k<=0: return None
    q=letras(c,h,.16,'#a8987c',cor2='#1c110d');m=q[0].mean(1)[:,1]>h*(1-k)-.02;return put((q[0][m],q[1][m],q[2][m]),(x,y,.12)) if m.any() else None
CELA=lambda k=.45: clima('cela','sala',k)
def _homem_chao(t,o,cai_=0,cab=0,**k):
    q,I_=homem(no_chao(t,spine=(22+9*cai_-6*cab,0,0),head=(24+10*cai_-30*cab,0,0)),o,180,t,pote_=0,maos='solta',**k);return q
def s_antes(u,D,t):
    e=em_('antes');b1=e('antes')-.12;b2=e('apanhou')-.22;b3=e('foram')-.14;cl=CELA();H=V(0,0,6.);sp=[put(catana('#6b2226'),H+V(-3.0,.12,.9),R=eul(90,0,64)),put(catana('#26304a'),H+V(2.9,.12,.2),R=eul(90,0,-38))]
    if u<b1:
        z=u/b1;L=[muro(),_parede_riscos(4000),put(_bancada(),(0,0,3.4)),put(pote(),(0,3.36,3.4),14+5*z)];return tela(join(*L,motes(t,34,(0,6,5),(9,8,5),3,'#ffd9a0',.045,.25,1.6,.3)),mix((3.0,6.0,15.2),(.9,5.6,12.0),sm(z)),mix((0,5.6,3),(0,5.0,3),z),42,cl,[(-4.5,9.5,9,1.6,1.22,.84,11),(5,4,9,.40,.36,.46,10)],t=t,ext=16,cen=(0,5,1))
    if u<b2:   # os riscos se apagam de tras para a frente
        x=u-b1;z=x/(b2-b1);n=int(1900*(1-rampa(x,.10,b2-b1-.55))**1.7);k=rampa(x,b2-b1-1.0,b2-b1-.45);g=some(put(pote(),(0,3.36,3.4),19),min(1,k*1.05),t) if k<1 else None;h=some(_homem_chao(t,H),1-rampa(x,b2-b1-.80,b2-b1-.15),t,'#e8c79a',2)
        return tela(join(*[q for q in(muro(),_parede_riscos(n),put(_bancada(),(0,-4.2*rampa(k,.2,1),3.4)) if k<1 else None,g,h,*(sp if k>.8 else [])) if q is not None],motes(t,60,(0,12,3),(26,24,4),3,'#e9d9bd',.07,-3.5*(1-k),.9,.5)),mix((1.0,10.5,36.),(0,6.4,23.),sm(z)),mix((0,12.2,0),(0,5.4,3),sm(z)),46,cl,[(-7,14,14,1.7,1.28,.85,20),(6,8,16,.42,.38,.46,16)],t=t,ext=24,cen=(0,9,0),shake=.05*(1-z))
    if u<b3:   # de costas, sem o pote
        x=u-b2;z=x/(b3-b2);c=rampa(u,e('apanhou')+.1,e('dela')+.25);return tela(join(muro(),_homem_chao(t,H,c),*sp,motes(t,24,(0,5,7),(9,8,5),3,'#ffd9a0',.045,.2,1.4,.3)),mix((2.6,5.0,17.5),(1.4,4.6,15.6),sm(z)),mix((0,3.0,5),(0,2.9,5),z),42,cl,[(-5,9,11,1.5,1.14,.78,11),(5,5,11,.40,.38,.50,10)],t=t,ext=16,cen=(0,4,4))
    x=u-b3;z=x/(D-b3);T_=[e('duzentas')+.05,e('quarenta')+.02,e('duas')+.02];n=242*rampa(u,b3+.05,e('tentativas'));v=rampa(u,e('vencer')-.1,e('vencer')+.7);L=[muro(),_homem_chao(t,H,1-v,v),*sp]+[_digito(c,rampa(u,h,h+.24),X,10.6) for c,h,X in zip('242',T_,(-3.5,0,3.5))]
    dx=lambda i:(i%5);N=int(n)   # os 242 riscos, pequenos, embaixo do numero
    if N: q=riscos(N,10,(1.0,1.0),.09);L.append((q[0]*[.98,.98,1]+V(0,9.2,0),q[1]*.9,q[2]))
    for h,X in zip(T_,(-3.5,0,3.5)): L+=[burst((X,11.5,.6),u-h-.04,26,'#ffd9a0',int(X+9),7,.10,.5),poeirao((X,10.6,.5),u-h-.08,10,3,.3,.7,'#b8a78e',.35)]
    sk=max([0]+[1-(u-h)/.16 for h in T_ if u>=h]);w=rampa(u,b3,b3+1.6);return tela(join(*[q for q in L if q is not None],motes(t,30,(0,8,6),(12,12,6),3,'#ffd9a0',.045,.2,1.4,.3)),mix((1.0,6.0,21.),(0,6.6,24.5),w)+V(0,0,-.9*rampa(u,e('tentativas'),D)),mix((0,6.4,3),(0,7.9,2),w),46,cl,[(-6,14,10,1.45,1.10,.76,15),(5,5,13,.42,.40,.50,12),(8,9,9,.7*v,.5*v,.24*v,13)],t=t,ext=20,cen=(0,6,3),shake=.02+.10*sk)
# ---- 14. duas maos
def _luz_viva(i,t,o,yaw,p,**k): a,b=(('paladino','loiro'),('mago','mulher'))[i];q,I_=aventureiro(b,a,p,'sereno',o,yaw,t,k=i,**k);return dourado(q,.86,.92),I_
def s_duas_maos(u,D,t):
    e=em_('duas-maos');b1=e('tinha')-.12;b2=e('ajudando')-.16;cl=CELA(.35);O=V(0,0,9.);ent=rampa(u,1.15,1.95);l1=rampa(u,e('foi')-.05,e('foi')+.22)*(1-rampa(u,e('sozinho')+.12,e('sozinho')+.38));l2=rampa(u,e('sozinho')+.12,e('sozinho')+.42);pn=.18+.82*rampa(u,b1+.6,b2+.5);sg=rampa(u,e('dois')-.05,e('dois')+.35);up=rampa(u,e('jogadores')+.05,e('lado')+.35)
    porta=porta_nevoa(t,(0,0,1.2),0,8.4,13.,.30+.55*pn,.55+.40*pn,.5*max(0,1-abs(u-b2-.9)/.5));Lp=(0,6,3.4,2.0*pn,1.45*pn,.72*pn,13);sp=[put(catana('#6b2226'),O+V(-2.7,.12,2.6),R=eul(90,0,74)),put(catana('#26304a'),O+V(2.9,.12,1.9),R=eul(90,0,-58))]
    if u<b2:
        cp=pm(no_chao(t,spine=(28-22*max(l1,l2)-14*sg,0,0),head=(30-26*max(l1,l2,sg),42*l1*(1-sg)-44*l2*(1-sg),0)),idle(t,spine=(4,0,0),head=(-6,0,0)),up);y=mix(3.35,4.9,up);d=mix(3.9,3.55,ent)+2.4*(1-ent);tr=.05*math.sin(t*2.1)
        HX=[V(s*(1.78+3.2*(1-ent)),y+tr,O[2]+.35) for s in(-1,1)]   # onde ficam as maos de luz
        q,I_=homem(cp,O,180,t,pote_=0,hand=[(n,tuple(rot('y',180).T@(HX[i]-O)*V(.93,1,1)-V(0,.0+cp['bob'],0))) for i,n in((0,'L'),(1,'R'))] if sg>.02 else None,maos=('solta','segurar',sg)) if sg<.02 else homem(cp,O,180,t,pote_=0,hand=[(n,tuple(mix((s*1.7,3.7,1.1),(s*1.85,(y-cp['bob'])+.05,.55),sg))) for n,s in(('L',1),('R',-1))],maos=('solta','segurar',sg))
        L=[muro(),porta,q,*sp]
        if ent>0:
            for i,s in enumerate((-1,1)):
                o=O+V(s*(4.25+3.2*(1-ent)),-(.0),.55);p=idle(t+i,spine=(9-6*up,0,0),head=(18-12*up,0,0));w=rot('y',-s*90).T@(HX[i]-o);a,_=_luz_viva(i,t,o,-s*90,p,hand=('R' if s<0 else 'L',tuple(w+V(0,.0,0))),maos={'R' if s<0 else 'L':('aberta','segurar',sg)},pulso={'R' if s<0 else 'L':((0,-.1,1),(0,1,0))})
                if u<b1: c=a[0].mean(1);m=(np.abs(c[:,0])<3.5)&(c[:,1]<5.6);a=(a[0][m],a[1][m],a[2][m])   # so as maos
                L.append(a)
        G_=[(s*(3.2+2*(1-ent)),5.2,O[2]+2.2,1.55*ent,1.05*ent,.38*ent,6) for s in(-1,1)]
        if u<b1: z=u/b1;eye,at,fv=mix((.9,5.4,24.6),(0,5.1,22.6),sm(z)),mix((0,4.1,8),(0,4.0,8),z),40
        else: z=(u-b1)/(b2-b1);eye,at,fv=mix((0,5.6,26.),(0,6.6,31.),sm(z)),mix((0,4.8,6),(0,5.8,5),sm(z)),45
        return tela(join(*[g for g in L if g is not None],motes(t,int(46*ent),(0,5,O[2]),(9,9,3),3,'#ffd070',.07,1.8)),eye,at,fv,cl,[Lp,*G_,(-5,10,17,.85,.62,.42,12)],t=t,ext=20,cen=(0,5,6))
    x=u-b2;z=x/(D-b2);zz=O[2]-4.6*x;ph=x*5.6+.6;L=[muro(),porta];q,_=homem(walk(ph,.72,head=(0,0,0),armL=(-10,0,30),armR=(-10,0,-30)),(0,0,zz),180,t,pote_=0,maos='segurar');L.append(q)
    for i,s in enumerate((-1,1)): a,_=_luz_viva(i,t,(s*3.7,0,zz+.1),180,walk(ph+.5*s,.75,**{('armL' if s>0 else 'armR'):(-10,0,(30 if s>0 else -30))}),maos='segurar');L.append(a)
    return tela(join(*L,motes(t,70,(0,6,4),(9,11,8),3,'#ffe0a0',.08,1.2),vapor((0,0,2),t,40,8,10)),mix((0,5.6,27.),(0,4.8,20.5),sm(z)),mix((0,5.6,4),(0,6.0,2),z),46,cl,[Lp,(0,7,zz+4,1.0,.72,.34,8),(-5,10,17,.6,.46,.34,12)],t=t,ext=20,cen=(0,5,5))
# ---- 15. quase
@unico
def _sala():
    m=M();sala_tv(m);box(m,(0,.03,7),(15,.06,11),'x',srgb('#4a2a30'));box(m,(0,.05,7),(13.6,.07,9.6),'x',srgb('#6a3a38'));lathe(m,[(0,.20),(.14,.17)],'x',srgb('#8a8590'),(4.05,4.55,-1.8),rot('x',90),seg=10);[box(m,(4.05,5.15+.24*i,-1.79),(.26,.08,.05),'x',srgb('#3a3942')) for i in range(4)];return static(m)
def _jogo(u,t,cai_):
    """o que passa na TV: o primeiro chefe, enorme, e um jogador voando"""
    x=(u*1.02+.35)%1.5;k=sm(min(1,x/.42));a=mix(165,55,k*k) if x<.42 else mix(55,165,sm((x-.7)/.7));v=max(0,x-.40);p,mv=no_ar(idle(t,armL=(-110,0,40),armR=(-120,0,-40),thighL=(-40,0,10),shinL=(50,0,0)),(1.5+9*v,3.6+9*v-14*v*v,8+3*v),(-120*v*2,0,-200*v)) if v>0 else (stance(1.),(1.2,0,8));q,_=aventureiro('jovem','novato',p,'medo',mv,186 if v<=0 else 20,t,1.)
    c=dict(G['lua']);c['expo']=1.9;im=tela(join(RUIN,put(giant(t,float(a)),(-2.5,-.4,-3),180),q,burst((1.5,1,8),v,40,'#ffb050',3,14,.3,.6)),(2.5,7.5,46),(-.6,12.6,0),46,c,[(0,6,12,2.2,1.1,.5,16)],t=t,ext=30,cen=(0,8,0)).astype(np.float32);return im*(1-.55*cai_)+np.array([150,14,18],np.float32)*.55*cai_
def s_quase(u,D,t):
    e=em_('quase');b1=e('ele')-.12;b2=e('o')-.10;ca=rampa(u,e('quase')-.1,e('quase')+.3);tv=quadro_tv(lambda:_jogo(u,t,ca),7.8,5.2,96,64);tv=(tv[0]+V(0,6.6,-3.32),tv[1],tv[2]);fl=1+.10*math.sin(t*23)+.07*math.sin(t*37);cr=mix((.75,.95,1.6),(1.7,.42,.45),ca)*fl;led=put(lum(static((lambda m:(lathe(m,[(0,.07),(.05,.05)],'x',srgb('#ff3a2a'),seg=6),m)[1])(M())),2.4),(4.05,4.18,-1.78),R=rot('x',90));CP=V(-.6,.42,6.2);L=[_sala(),tv,led];lz=[(0,6.4,1.2,*(cr*1.15),11),(0,3.,6.5,*(cr*.55),9),(-9,12,10,.55,.36,.26,16)]
    if u<b1: z=u/b1;L.append(put(controle(),CP,-24));return tela(join(*L),mix((3.4,6.6,24.),(.9,6.4,18.5),sm(z)),mix((0,5.9,0),(0,6.3,0),z),42,'noite_',lz,t=t,ext=20,cen=(0,5,2))
    if u<b2:   # a mao vai ate o botao e para no meio do caminho
        x=u-b1;z=x/(b2-b1);k=rampa(x,.05,e('tudo')-b1+.05);vo=rampa(u,b2-.42,b2+.2);d=5.2*(1-k)+.62+.10*math.sin(t*3.1)*k+2.2*vo;B=V(4.05,4.55,-1.72);dr=V(-.20,.16,-1);dr/=np.linalg.norm(dr);p=B-dr*d+V(.03*math.sin(t*17)*k,.03*math.cos(t*19)*k,0);L.append(mao_terno(p,t,('apontar','solta',vo),2.1,align(V(0,-1,0),dr)@rot('y',90),'pinca',7.,cor='#5a4660',pele='#c98d62'))
        return tela(join(*L),mix((8.6,6.6,8.4),(7.6,6.2,7.0),sm(z)),mix((3.4,5.1,-1.6),(3.9,4.9,-1.3),z),42,'noite_',lz+[(7,8,5,.70,.52,.44,9)],t=t,ext=14,cen=(2,5,0))
    x=u-b2;z=x/(D-b2);k=rampa(x,.02,.38);pg=rampa(x,.36,.54);s_=rampa(x,.56,1.25);C_=CP+V(.2*s_,3.6*s_,.6*s_);L.append(put(controle(),C_,-24+16*s_,1.25,R=rot('y',-24+16*s_)@rot('x',26*s_)));L.append(mao_terno(C_+V(1.30+3.2*(1-k),.30+5.*(1-k),.35),t,('garra','segurar',pg),1.55,eul(20,10,34),'palma',7.,cor='#5a4660',pele='#c98d62'))
    return tela(join(*L),mix((.8,5.0,17.4),(.3,5.0,15.4),sm(z)),mix((-.1,.9,6),(0,3.3,6),rampa(x,.45,1.3)),42,'noite_',lz+[(3,7,13,.85,.60,.45,10)],t=t,ext=16,cen=(0,4,5))
# ---- 16. voltou
def _dele(t,h=0.,**k): return homem(idle(t*.8,head=(0,0,0),spine=(-2-2*h,0,0)),(0,0,0),0,t,espadas=CALMO,**k)[0]
def s_voltou(u,D,t):
    e=em_('voltou');b1=e('só')-.10;b2=e('aí')-.18;h=e('voltou')+.02;b3=e('milhares')-.12;b4=e('pra')-.10
    if u<b1:   # ergue o pote, de costas, na frente da nevoa
        z=u/b1;a=rampa(u,.05,.75);d=rampa(u,1.0,b1-.05);y=mix(5.4,9.6,a)-(9.6-6.72)*d;zz=mix(1.7,.1,a);p=idle(t*.8,head=(-10*a*(1-d),0,0),spine=(-4*a,0,0));hh=[(n,(s*1.72,y+1.05-.2*d,zz+.15)) for n,s in(('L',1),('R',-1))];q,I_=homem(p,(0,0,7),180,t,pote_=0,hand=hh,maos='aberta',pulso={'L':((0,1,.1),(-1,0,0)),'R':((0,1,.1),(1,0,0))});W=I_['W'];A,b=W['spine'];g=pote();P_=I_['g']((g[0]+V(0,y,zz))@A.T+b)
        pn=.75+.25*a;L=[muro(),porta_nevoa(t,(0,0,1.2),0,8.4,13.,1.,1.05*pn),q,(P_,g[1],g[2]),put(catana('#6b2226'),(-3.0,3.9,7.4),R=eul(0,170,176)),put(catana('#26304a'),(3.0,3.9,7.4),R=eul(0,10,184)),motes(t,50,(0,6,5),(9,12,7),3,'#ffe0a0',.07,1.2)];return tela(join(*L),mix((1.6,6.6,24.),(.2,7.0,20.5),sm(z)),mix((0,5.8,6),(0,6.9,6),z),44,CELA(.35),[(0,6,3.6,2.4*pn,1.75*pn,.85*pn,13),(-5,11,16,1.0,.74,.50,12)],t=t,ext=20,cen=(0,5,6))
    if u<b2:   # dentro do pote: escuro, e a luz entrando pela borda
        x=u-b1;z=x/(b2-b1);s_=2.35*(1-sm(min(1,x/.62)));lu=rampa(x,.55,1.5);g=pote_dentro();g=(g[0]*[1.22,1,1.22],g[1],g[2]);yp=6.72+s_+.05*math.sin(t*1.6);k=np.clip((1.1-(g[0].mean(1)[:,1]))/1.1,0,1);E=.02+.75*lu*k**2;C=g[1]*(.5+lu)*(1-.55*k[:,None])+srgb('#ffbe6a')*(k**2)[:,None]*(.12+.75*lu);el=V(0,7.95,-.12+.03*math.sin(t*1.3));vv=rampa(x,1.0,1.9);wk=walk(x*4.5,.35*vv,head=(0,0,0));b,_=homem(wk,(0,0,0),0,t,pote_=2,espadas=dict(R=(tuple(mix((-.2,-1,.4),(.10,.45,1),vv)),0),L=(tuple(mix((.2,-1,.4),(-.10,.45,1),vv)),180)),hand=[('R',tuple(mix((-1.75,4.3,.5),(-1.35,4.7,1.9),vv))),('L',tuple(mix((1.75,4.3,.5),(1.35,4.7,1.9),vv)))])
        return tela(join(*arena(),b,(g[0]+V(0,yp,0),C,E),petalas(t,60,(0,3,4),(10,8,10),3)),el,el+V(0,-1.0,.62+.16*vv),84,'florada',[FR(.8,2,10)],t=t,ext=16,cen=(0,3,2),expo=.62+.5*lu)
    if u<b3:   # o pe na direcao da camera, no angulo do gancho
        x=u-h;q,_=pisando(x,t,0,0,(0,0,2.4));up=rampa(x,.10,.42);L=arena()+[q,petalas(t,120,(0,8,-2),(26,18,26),3),poeirao((-.6,.15,2.6),x,34,3,.45,1.2,'#cdbca0',.32)];return tela(join(*L),mix((-.8,1.9,11.6),(-.4,3.2,15.8),up),mix((-.3,1.5,0),(0,6.1,0),up),52,'florada',[FR(1.)],t=t,ext=24,cen=(0,5,0),shake=.03+.6*max(0,1-x/.26)*(x>0))
    if u<b4:   # milhares de vezes: o mundo troca, ele nao
        dt=.165;i=int((u-b3)/dt);x=(u-b3)/dt-i;n,cl,sl=MUNDO[(0,1,2,5,4,6,3,7)[i%8]];q=_dele(t);z=(u-b3)/(b4-b3);L=[_mundo(n),q]
        return tela(join(*[g for g in L if g is not None]),mix((1.6,5.2,18.),(1.0,5.4,15.4),z)+V(0,sl*4,0),(0,5.4,0),46,cl,[(3,9,12,.95,.76,.56,17)],t=t,ext=22,cen=(0,5,0),shake=.10*(1-x))
    x=u-b4;z=x/(D-b4);k=rampa(u,e('esse')-.28,e('alguém',1)+.10);k2=.04*math.sin(t*2.2)*k;q,I_=homem(idle(t*.8,spine=(30*k,-10*k,0),head=(-6*k,6*k,0),thighL=(-10*k,0,4),shinL=(18*k,0,0)),(0,0,0),0,t,hand=('R',tuple(mix((-1.75,4.3,.6),(-.35,5.75+k2,2.45),k))),maos={'R':('solta','aberta',k)},pulso={'R':((.10,.12,1),(.35,1,-.1),k)},espadas=dict(L=CALMO['L']),tomba=(0,0,-9*rampa(u,e('alguém',1)+.25,e('alguém',1)+.7)))
    esp=put(catana('#6b2226'),(-3.4,3.9,-.6),R=eul(0,10,176));return tela(join(*arena(),q,esp,petalas(t,90,(0,7,0),(18,16,16),3),motes(t,30,(0,5,3),(8,9,5),4,'#ffd98a',.06,1.2)),mix((.9,3.2,11.6),(-.1,3.6,8.8),sm(z)),mix((0,5.6,0),(-.15,5.9,0),z),58,'florada',[FR(1.1,3,11),(0,3,6,.9*k,.65*k,.35*k,6)],t=t,ext=20,cen=(0,5,0))
# ---- 17. sua vez: a cena "despertar", com o pote ao lado dele
def _com_pote(s,q,l):
    t=s.t;k=1+.12*math.sin(t*11);b=rampa(s.real,_em('sua-vez','até')-.1,_em('sua-vez','até')+.4);o=V(1.75,.1,-.2);g=put(pote(),o,-22);eye=V(0,5,16.5);return join(q,g,brilhinho(o+V(.9,2.5,1.3),max(0,1-abs(s.real-_em('sua-vez','lenda')-.05)/.35),eye,1.5,'#fff0c8',60*s.real)),list(l)+[(o[0]+1.2,3.2,o[2]+2.4,1.25*k*(1+.5*b),.66*k*(1+.5*b),.24*k,4.5),(-4,8,10,.95,.72,.62,15)]
DESPERTA=usa('despertar',com=_com_pote)
def s_sua_vez(u,D,t):
    """a cena pronta com o relogio adiantado: ele ja se levanta em 'travado'"""
    e=em_('sua-vez');U=DESPERTA if hasattr(DESPERTA,'p') else DESPERTA.liga('sua-vez');U.real=u;return U(D*float(np.interp(u,(0,e('travado')-.1,e('vergonha')+.1,D),(.20,.42,.84,1))),D,t)
# ---- 18. o chapeu no pote; a ultima imagem emenda no gancho
def s_chapeu(u,D,t):
    e=em_('chapeu-no-pote');tt=u-D;bc=D-1.22;a1=e('sofrer')-.02;h0=e('mais')+.12;p1=e('nome')-.02;c1=e('dele')+.10;d0=e('aqui')-.22;A=arena()
    if u<bc:
        lk=1-rampa(u,.22,.55);gt=rampa(u,a1,a1+.30);tir=rampa(u,a1+.26,h0+.10);su=rampa(u,h0-.05,p1-.17);ds=max(0,min(1,(u-p1+.17)/.17))**2;bh=rampa(u,p1+.02,c1-.14);bx=max(0,min(1,(u-c1+.14)/.14))**2;ap=rampa(u,d0,d0+.18)*(1-rampa(u,e('vai')+.15,e('vai')+.45));bat=.5+.5*math.cos((u-d0)*2*math.pi/.34);vi=rampa(u,e('vai')+.30,e('que')+.35);rk=max(0,1-abs(u-p1-.05)/.12);rc=max(0,1-abs(u-c1-.05)/.10)
        # pote: na frente do peito -> braco direito -> em cima da cabeca -> veste
        PA=mix(mix(V(0,4.15,2.05),V(-1.15,4.3,1.85),gt),V(0,9.35,.1),su);ve=ds>=1;com_pote=u>=p1
        HP=mix(mix(V(1.25,9.15,.5),V(2.5,6.1,1.0),tir),V(.95,10.6,.55),bh)   # mao esquerda leva o chapeu
        hR=mix(mix(mix(V(-1.62,5.2,2.0),V(-1.85,4.7,1.9),gt),V(-1.7,9.1,.2),su),V(-1.75,4.4,.7),rampa(u,p1+.05,p1+.4));hL=mix(mix(V(1.62,5.2,2.0),HP,gt),V(1.75,4.4,.7),rampa(u,c1+.04,c1+.3))
        if gt>=1 and u<c1+.04: hL=HP
        hR=mix(hR,V(-1.25,5.75-.65*bat,1.95),ap);hL=mix(hL,V(1.25,5.75-.65*bat,1.95),ap)
        p=idle(t,head=(20*lk-3*(1-lk)+4*bat*ap,-26*vi,0) if not com_pote else (5*bat*ap+8*vi,-34*vi,7*vi),spine=(3+4*ap,0,0),bob=-.10*rk-.10*rc);sem=('hat','sword')[:1] if gt>.55 else ();sem=tuple(sem)+(('head',) if ds>.55 else ())
        pu={'R':((0,-1,.25),(0,-.3,-1),ap),'L':((0,-1,.25),(0,-.3,-1),ap)} if ap>.01 else {'R':((.2,.9,.4),(1,.1,0),1-rampa(u,p1+.05,p1+.4)),'L':((-.2,.9,.4),(-1,.1,0),1-gt)}
        d=posed(p,mixe(expr('curioso'),VOZ['expr'] or expr('curioso'),1-lk),(-.5,0,1.),0,t=t,wind=.22,hand=[('L',tuple(hL)),('R',tuple(hR))],sem=sem,maos={'L':'apontar' if ap>.4 else 'aberta' if gt<.5 else 'segurar' if u<c1+.1 else 'solta','R':'apontar' if ap>.4 else 'aberta' if u<p1+.2 else 'solta'},pulso=pu);W=d[3];d=d[:3];L=A+[d];B,b0=W['spine'];mv=V(-.5,0,1.);N=lambda q,o,R=np.eye(3):((q[0]@R.T+V(*o))@B.T+b0,q[1],q[2])
        if ds<1: L.append(N(pote(),mix(PA,V(0,6.72,.05),ds),eul(12*lk*(1-gt),18*math.sin(u*2.2)*(1-gt),0)))
        else: L.append(no_chapeu(W,0,(0,0,3*rk),pote(),.05,6.72))
        if gt>.55 and bx<1:
            q=chapeu();c,_=palma(W,'L',.10,.2);R=rot('z',-58*tir*(1-bh)-8);L.append((q[0]@R.T+c+R@V(-1.9,-.05,0)*(1-bh)+V(-1.0,.05,-.4)*bh,q[1],q[2]))
        elif gt>.55: L.append(no_chapeu(W,-.06*rc,(0,0,-6+3*rc),None,.05,9.86))
        # ele se inclina para ler
        v0=e('vai')-.10;lk2=rampa(u,v0,v0+.42);ler=math.sin((u-v0)*5.)*7*lk2
        if lk2>0: h,_=homem(idle(t*.8,spine=(26,0,20*lk2),head=(14,ler,4)),(6.6-3.5*lk2,0,.2),-14,t,espadas=dict(R=CALMO['R']),hand=('L',(1.2,5.0,1.0)),tomba=(10,0,6));L.append(h)
        z=u/bc;return tela(join(*[q for q in L if q is not None],petalas(t,70,(0,8,-2),(20,16,18),3)),mix((1.4,6.8,17.8),(.3,6.9,15.4),sm(z))+V(.35*lk2,0,.8*lk2),mix((-.2,6.4,0),(0,6.6,0),z)+V(.35*lk2,0,0),46,'florada',[FR(1.05,3,13)],t=t,ext=20,cen=(0,6,0),shake=.02+.06*max(rk,rc))
    # alguem vem voando la de tras: os dois se abaixam
    x=u-bc;ol=rampa(x,.0,.16);k=max(0,min(1,(x-.24)/.26));y=-9.5*k*k;d=posed(idle(t,head=(-4,-150*ol,0),spine=(0,-22*ol,0)),'neutro',(-2.0,y,7.2),0,t=t,wind=.3,sem=('hat','head'));L=A+[don_voando(tt,t),numero(tt,t) if tt>-.10 else None,*algoz(tt,t),petalas(t,150,(0,8,-2),(26,18,30),3)]
    if k<1: L+=[d[:3],no_chapeu(d[3],0,(0,0,0),pote(),.05,6.72),no_chapeu(d[3],.1*k,(0,0,-6),None,.05,9.86),homem(idle(t*.8,head=(0,150*ol,0),spine=(0,22*ol,0)),(2.4,y,6.6),0,t,espadas=CALMO)[0]]
    return tela(join(*[q for q in L if q is not None]),*CAM0,'florada',[FR(1.),LUZ_M()],t=t,ext=30,cen=(0,6,2),shake=.05)
def titulos(a,name,u,D,t):
    if name not in SC: return a
    im=a.astype(np.float32);e=em_(name)
    if name=='a-chefe':
        x=u-e('elden')+.04;b1=e('e',1)-.12
        if 0<x and u<b1+.1: al=1-rampa(u,b1-.12,b1+.06);im=brasa_txt(brasa_txt(im,'ELDEN',290,196,t,min(1,x/.3),max(0,1-x/.5),al),'RING',462,196,t,min(1,max(0,x-.35)/.25),max(0,1-abs(x-.55)/.4),al)
        x=u-e('malenia')+.10
        if x>0: k,at,c=vida_chefe(u,D);im=barra(im,min(k,rampa(x,.05,.55)) if u<e('cada')-.16 else k,at,252,'MALENIA',rampa(x,0,.12)*(1-rampa(u,D-.10,D)),6*max(0,1-abs(c-1)/.2),c,t=t)
    if name=='aliado':
        x=u-e('em')+.12;al=1-rampa(u,2.12,2.36);im=bate(im,'ABRIL DE',300,120,x,(255,206,96),al);im=bate(im,'2022',440,190,u-e('2022'),(255,240,214),al)
        for w,n,cy,sz in(('LET ME',('deixa',0),165,130),('SOLO',('eu',0),292,140),('HER',('ela',0),424,140)): im=bate(im,w,cy,sz,u-e(*n),(255,206,96) if w!='SOLO' else (255,240,214),1-rampa(u,D-.10,D))
    if name=='riscos':
        m1=e('mil');b=e('quatro',1)-.12;m2=e('mil',1);im=bate(im,'1.000',300,250,u-m1+.02,(255,240,214),1-rampa(u,e('depois')+.1,e('depois')+.4),e0=.9);im=bate(im,'4.000',300,270,u-m2+.02,(255,206,96),1-rampa(u,b-.05,b+.02),e0=1.2) if u<b+.02 else im
    if name=='quase':
        x=u-e('dark')+.04;al=1-rampa(u,e('quase')+.05,e('quase')+.30);im=bate(im,'DARK SOULS',250,118,x,(236,226,214),al);im=bate(im,'III',400,190,u-e('três')+.03,(206,40,34),al,e0=1.)
    if name=='chapeu-no-pote': x=u-e('qual')+.04;im=bate(im,'QUAL CHEFE?',215,124,x,(255,206,96),1-rampa(u,e('escreve')-.25,e('escreve')-.05))
    if name=='fila':
        b1=e('e',2)-.14;x=u-e('mais')+.1
        if x>0 and u<b1+.15:
            k=min(1,x/(e('milhões')-e('mais')+.1));n=int(329*k**1.8);h=e('milhões');al=1-rampa(u,b1-.08,b1+.12);im=bate(im,str(max(1,n)),270,250,.2 if u<h else u-h,(255,240,214) if u<h else (255,206,96),al,e0=.6);im=bate(im,'MILHÕES',462,120,u-h,(255,206,96),al,e0=1.) if u>=h else im
    return np.clip(im,0,255).astype(np.uint8)
SC={'pote':s_pote,'a-chefe':s_a_chefe,'fila':s_fila,'aliado':usa('mensagem',ator=_ator_aliado,com=_com_aliado),'senta-ai':s_senta_ai,'danca':s_danca,'proximo':s_proximo,'lenda':s_lenda,'riscos':s_riscos,'entrevista':s_entrevista,'presente':s_presente,'fila-de-fas':s_fila_de_fas,
 'antes':s_antes,'duas-maos':s_duas_maos,'quase':s_quase,'voltou':s_voltou,'sua-vez':s_sua_vez,'chapeu-no-pote':s_chapeu}
EMO={'pote':'dor surpreso','a-chefe':'serio determinado bravo surpreso','fila':'curioso surpreso vazio','aliado':'curioso curioso confiante','senta-ai':'ironico ironico triste vazio','danca':'curioso surpreso','proximo':'feliz','lenda':'curioso feliz','riscos':'serio surpreso','entrevista':'curioso ironico ironico feliz','presente':'curioso feliz','fila-de-fas':'curioso feliz sereno',
 'antes':'sereno serio triste','duas-maos':'triste sereno','quase':'serio surpreso','voltou':'confiante sereno','sua-vez':'sereno confiante','chapeu-no-pote':'curioso curioso feliz ironico'}
DESC={'pote': 'A Malenia acerta o Donecker, que voa na direção da câmera, bate no chão, e DE NOVO cai. Ele risca o sinal de ajuda, ela arma o último golpe, e o homem do pote surge entre os dois, bloqueia e empurra ela. Depois, ele inteiro e de perto.',
 'a-chefe': 'A Malenia num campo de flores e espadas fincadas. Ela arremessa o Donecker e a vida dela enche; ele acerta um golpe, comemora cedo e a barra enche de novo na cara dele.',
 'fila': 'Vista de cima: uma fila que some no horizonte entra numa porta de névoa e é cuspida de volta. O contador trava em 329 MILHÕES. Depois, um caído atrás do outro, até ele.',
 'senta-ai': 'O homem do pote faz sinal de sentar. O Donecker duvida, mostra dois dedos, desiste e se senta numa pedra.',
 'danca': 'Um plano só, com a câmera girando: treze golpes de luz, e o homem do pote desvia de todos com passos curtos. Dois cortes, e a chefe vira pétalas em cima do Donecker boquiaberto.',
 'proximo': 'Ele faz uma reverência, segura o pote, some em pontinhos de luz, e o mesmo pé descalço pisa em outro mundo, na frente de outro caído. Os cortes vão ficando mais rápidos.',
 'lenda': 'Aventureiros em volta da fogueira. Um imita o pote com as mãos, todos levantam a mão, e as sombras deles na parede viram a sombra gigante do homem do pote.',
 'riscos': 'Riscos de contagem cobrem uma parede enquanto a câmera se afasta: 1.000 e 4.000. Ele faz mais um e sai andando.',
 'entrevista': 'O Donecker com um microfone antigo entrevista o homem do pote, que explica com a mão. Uma flecha passa raspando, outra fica no chapéu, e ele dá dois tapinhas no pote.',
 'presente': 'Uma caixa com fita cai do céu. Ele abre, sai luz dourada, e ele ergue uma espada maior que ele, quase tombando.',
 'fila-de-fas': 'Fãs com bastões de luz chamam por ele. Ele acena, para, e vai até um jogador sozinho no canto, com a espada quebrada, e estende a mão.',
 'antes': 'O pote sozinho numa bancada, diante da parede riscada. Os riscos se apagam, o pote some e sobra um homem sentado no chão, de costas. O número 242 é entalhado na pedra.',
 'duas-maos': 'De costas, sentado diante de uma névoa fraca. Duas mãos de luz entram, uma de cada lado; ele segura as duas, levanta, e os três entram juntos na névoa.',
 'quase': 'Quarto escuro, um chefe gigante na televisão. A mão vai até o botão de desligar, para no meio do caminho, volta e pega o controle do chão.',
 'voltou': 'De costas, ele ergue o pote e veste. Por dentro do pote é escuro, até a luz entrar pela borda. O pé pisa, os mundos trocam em volta dele parado, e ele estende a mão para a câmera.',
 'sua-vez': 'A cena `despertar` com o relógio adiantado e um pote de barro ao lado da fogueira: ele se levanta e o pote brilha.',
 'chapeu-no-pote': 'O Donecker veste o pote, põe o chapéu por cima e aponta para baixo. O homem do pote se inclina para ler, os dois se abaixam, e alguém vem voando: emenda no gancho.'}
MOMENTO={
 'pote':dict(mesmo='corte: de baixo, ela vem andando',chefe='só o som: passo dela',aí='corte: o rosto dele, com ela atrás armando o golpe',pede='ele risca o sinal de ajuda, que acende',aparece='corte: o homem do pote bloqueia a lâmina',um='corte: ele inteiro, com ela recuada atrás',pelado='ele solta uma espada e dá dois tapas na barriga',com='corte: perto do pote',pote='o pote escorrega e ele ajeita'),
 'a-chefe':dict(e_1='corte: de baixo, ela ergue a lâmina',malenia='só o som: impacto',a_2='só o som: algo enorme acorda',que='corte: a câmera se afasta e mostra as espadas fincadas',cada='corte: o Donecker ataca',acerta='ela acerta e ele voa para fora do quadro',cura='a barra enche',você_1='corte: ele acerta um golpe',tira='só o som: lâmina',vida='ele comemora',erra='corte: ele no ar',passo='só o som: golpe',ela_2='corte: o rosto dele, com ela atrás',enchendo='a barra enche devagar',vida_1='o olhar dele sobe com a barra',novo='a barra completa'),
 'fila':dict(trezentos='só o som: contador',milhões='o número trava',e_2='corte: um caído atrás do outro',monte='primeiro caído',dessas='próximo caído',lutas='próximo caído',terminou='próximo caído',igual='próximo caído',chão='só o som: baque',igual_1='ele começa a levantar a cabeça',você='o rosto dele'),
 'senta-ai':dict(pronto='corte: perto do Donecker',piada='só o som',morre='ele fecha a mão',dois='dois dedos',mas='corte: ele murcha',você_1='só o som: tema do pote',perdeu='os ombros caem',tanto='ele baixa a cabeça',nem='ele olha para a câmera',discute='ele baixa a cabeça de novo',senta='corte: ele se senta na pedra',deixa='braços cruzados'),
 'danca':dict(de_1='primeiro golpe: ele dá um passo para o lado',de_3='segundo golpe: ele se inclina para trás',até='começa a sequência de treze golpes',inteira='último golpe da sequência',derruba='os dois cortes dele',assiste='ela vira pétalas e a câmera chega no rosto do Donecker'),
 'proximo':dict(reverência='ele se curva e o pote escorrega',some='ele vira pontinhos de luz',próximo='o pé pisa em outro mundo e ele estende a mão para um caído',próximo_1='o pé pisa no terceiro mundo',próximo_2='o pé pisa no quarto, e daí os cortes aceleram'),
 'lenda':dict(outro='corte: abre para a roda inteira',comigo='todos levantam a mão',em='a câmera sobe e as sombras se juntam',cara='a sombra gigante cresce',pote='a sombra fica inteira',tinha='só o som: tema do pote',lenda='só o som: impacto'),
 'riscos':dict(mil='o número 1.000 bate',depois='a câmera se afasta',passou='os riscos disparam para cima',quatro='conta para o texto',mil_1='o número 4.000 bate',quatro_1='corte: ele faz mais um risco e sai andando'),
 'entrevista':dict(por='o Donecker leva o microfone à própria boca',ele='corte: o microfone vai para o pote',você='a primeira flecha passa',acertado='a segunda flecha entra no chapéu',acertado_fim='corte: de perto',pote='ele aponta o microfone',dá='primeiro tapinha',sorte='segundo tapinha',sorte_fim='a flecha bate no pote e desvia'),
 'presente':dict(e_1='corte: de perto, ele se abaixa até a caixa',mandou='só o som',presente='a tampa abre e sai luz',ele='corte: a câmera se afasta',uma='corte: ele puxa a espada',espada='a espada sobe',verdade='ele balança com o peso'),
 'fila-de-fas':dict(ele_1='corte: ele acena de volta',mas='ele para',dizia='corte: o canto, com o jogador sozinho',quem='ele entra andando',estava='só o som: passo',sofrendo='ele estende a mão',verdade='o jogador levanta o rosto'),
 'antes':dict(antes='corte: os riscos começam a se apagar',apanhou='corte: de perto, os ombros caem',dela='termina de cair',foram='corte: os riscos contam até 242',duzentas='primeiro algarismo',quarenta='segundo algarismo',duas='terceiro algarismo',tentativas='os riscos param em 242',vencer='ele levanta a cabeça e a luz esquenta'),
 'duas-maos':dict(venceu='só o som: brilho',não='só o som: tema terno',foi='ele olha para uma mão',sozinho='olha para a outra',tinha='corte: abre e mostra os dois ajudantes',dois='ele segura as duas mãos',jogadores='ele se levanta',lado='termina de ficar em pé',ajudando='corte: os três entram na névoa'),
 'quase':dict(dark='texto DARK SOULS',três='texto III',ele='corte: o botão da televisão',quase='a tela fica vermelha e o texto some',largou='só o som: coração',tudo='a mão para antes do botão',causa='só o som: coração',primeiro='só o som: coração',o='corte: a mão pega o controle do chão'),
 'voltou':dict(e='sem uso',só='corte: por dentro do pote',chegou='só o som: coração',aí='corte: o pé levanta',voltou='o pé pisa',milhares='corte: os mundos trocam em volta dele',pra='corte: ele de frente para a câmera',esse='ele estende a mão',alguém_1='o pote inclina'),
 'sua-vez':dict(travado='ele começa a se levantar',vergonha='ele termina de ficar em pé',agora='só o som',pedir='só o som: tema terno',até='a luz no pote cresce',lenda='o pote brilha'),
 'chapeu-no-pote':dict(sofrer='ele passa o pote para um braço e tira o chapéu',mais='o pote sobe',escreve='só o som',nome='o pote desce na cabeça',dele='o chapéu entra por cima',aqui='ele aponta para baixo, duas vezes',vai='o homem do pote entra inclinado',que='o Donecker olha para ele',pote='só o som: barro')}
CORTE=.35
def _ev_danca(d):
    e=em_('danca');f0=e('até')+.02;f1=e('inteira')+.12;hc=e('derruba')+.14;hv=e('assiste');H=[e('de',1)+.02,e('de',3)+.04]
    return [('3d/corte_luz',H[0],.95),('3d/pe_descalco',H[0]-.12,.40),('3d/corte_luz',H[1],.95)]+[('3d/corte_luz' if i%3 else '3d/corte_luz2',f0+(f1-f0)*i/12-.06,.55+.02*i,.45) for i in range(13)]+[('riser',f0-.2,.30,2.2),('blade',hc-.14,.9),('3d/golpe_luz',hc-.02,.75),('3d/petalas_',hv-.15,1.),('3d/petalas_',hv+.55,.7)]
def _ev_proximo(d):
    e=em_('proximo');H=[e('próximo'),e('próximo',1),e('próximo',2)];a=H[2]+.30;P=H+[a+.10,a+.34,a+.54,a+.70,a+.82]
    return [('3d/tema_pote',.05,.62,2.1),('3d/barro',e('reverência')+.05,.6),('3d/barro',e('some')-.12,.7),('3d/monta',e('some')-.05,.45)]+[('3d/pe_descalco',h-.02,.95-.03*i) for i,h in enumerate(P)]+[('whoosh',h-.42,.30) for h in H]
def _ev_antes(d):
    e=em_('antes');b1=e('antes')-.12;b2=e('apanhou')-.22;T_=[e('duzentas')+.05,e('quarenta')+.02,e('duas')+.02]
    return [('3d/vento',0,.20,4.),('3d/riscos_volta',b1+.05,.62),('3d/apaga',b2-1.0,.35),('3d/lata',b2-.35,.16),('3d/coracao',e('apanhou')+.1,.45),('3d/risca_muitos',e('foram')-.05,.34)]+[('3d/racha',h-.02,.42) for h in T_]+[('3d/pedra_cai',h,.22,.6) for h in T_]
def _ev_voltou(d):
    e=em_('voltou');b3=e('milhares')-.12;b4=e('pra')-.10;n=int((b4-b3)/.165)+1
    return [('3d/luz_desce',.05,.30,2.),('3d/barro',e('só')-.45,.8),('3d/sopro',e('só')+.05,.35),('3d/coracao',e('chegou')+.2,.35),('3d/pe_descalco',e('voltou')-.01,1.25),('impact',e('voltou')-.01,.55),('3d/tema_pote',e('voltou')+.03,.62,1.55)]+[('3d/pe_descalco',b3+.165*i,.55) for i in range(n)]+[('3d/cura',e('esse')-.15,.26),('3d/tema_terno',b4+.10,.62,2.6)]
EV={
 'pote':lambda d:[('3d/corte_luz',0,.85),('whoosh',0,.85),('impact',BQ-.02,1.05),('3d/passo_gigante',1.52,.75),('3d/petalas_',em('pote','mesmo')-.1,.5),('3d/passo_gigante',em('pote','chefe')+.12,.40),('3d/arrasta',em('pote','mesmo')+.1,.30),('3d/toc',em('pote','pede')-.02,.75),('3d/cura',em('pote','pede')+.03,.55),
  ('blade',em('pote','aparece')-.42,.40),('impact',em('pote','aparece')-.11,1.1),('3d/ricochete',em('pote','aparece')-.11,.95),('blade',em('pote','aparece')-.08,.60),('3d/corte_luz2',em('pote','aparece')+.40,.70),('3d/tema_pote',em('pote','um')-.12,.80,1.9)]+[('3d/toc',em('pote','pelado')+.02+.30*i,.55) for i in range(2)]+[('3d/barro',em('pote','pote')+.02,.8),('3d/barro',em('pote','pote')+.60,.95)],
 'a-chefe':lambda d:[('3d/vento',0,.45,4.),('3d/arrasta',.1,.42),('3d/petalas_',em('a-chefe','que')-.4,.55),('3d/olho',em('a-chefe','a',2)-.5,.45),('impact',em('a-chefe','malenia')-.03,.75),('3d/corte_luz',em('a-chefe','cada')+.05,.9),('3d/corte_luz2',em('a-chefe','acerta')-.1,.9),('impact',em('a-chefe','acerta'),.45),('3d/cura',em('a-chefe','cura')-.05,.55),('blade',em('a-chefe','tira')-.1,.6),('3d/duvida',em('a-chefe','erra')+.02,.38),('3d/corte_luz',em('a-chefe','passo')+.05,.9),('3d/cura',em('a-chefe','enchendo')-.05,.60)],
 'fila':lambda d:[('3d/turba',0,.20,4.),('3d/corrida',0,.42,4.6),('3d/tique',em('fila','trezentos')-.2,.45),('impact',em('fila','milhões')-.03,.95),('3d/petalas_',em('fila','igual')-.4,.5),('3d/batida',em('fila','chão')-.05,.55)],
 'aliado':lambda d:[('3d/monta',em('aliado','aparecer')-.35,.55),('3d/cura',em('aliado','aparecer')-.1,.36),('3d/tema_pote',em('aliado','sem')-.15,.62,1.5),('3d/barro',em('aliado','nenhuma')+.05,.55),('blade',em('aliado','deixa')-.1,.55),('impact',em('aliado','sozinho')-.03,.45)],
 'senta-ai':lambda d:[('3d/barro',.08,.40),('3d/barro',.52,.35),('3d/duvida',em('senta-ai','piada')-.05,.42),('3d/toc',em('senta-ai','dois')-.02,.5),('3d/toc',em('senta-ai','dois')+.26,.5),('3d/tema_pote',em('senta-ai','você',1)-.1,.42,2.),('3d/batida',em('senta-ai','senta')+.62,.42)],
 'danca':_ev_danca,'proximo':_ev_proximo,
 'lenda':lambda d:[('3d/feira',0,.26,4.),('3d/feira',em('lenda','comigo')-.02,.46,1.7),('3d/sobe',em('lenda','em')-.05,.35),('3d/ruir',em('lenda','cara')-.1,.35,2.),('impact',em('lenda','lenda')-.05,.8),('3d/tema_pote',em('lenda','tinha')-.05,.45,1.4)],
 'riscos':lambda d:[('3d/risca',.10,.45),('3d/risca_muitos',em('riscos','mil')-.42,.55),('impact',em('riscos','mil')+.38,.65),('3d/risca_muitos',em('riscos','passou')-.15,.70),('impact',em('riscos','mil',1)+.05,.85),('3d/risca',em('riscos','quatro',1)-.02,.9),('3d/pe_descalco',em('riscos','quatro',1)+.55,.45),('3d/pe_descalco',em('riscos','quatro',1)+1.02,.40)],
 'entrevista':lambda d:[('3d/feira',0,.10,6.),('3d/barro',.35,.30),('3d/tema_pote',em('entrevista','ele')-.1,.38,2.),('3d/flecha',em('entrevista','você')-.12,.85),('3d/flecha',em('entrevista','acertado')-.12,.85),('3d/batida',em('entrevista','acertado')+.06,.45),('3d/duvida',em('entrevista','acertado',0,True)+.05,.30),('3d/barro',em('entrevista','dá')-.02,1.),('3d/barro',em('entrevista','sorte')+.02,1.),('3d/ricochete',em('entrevista','sorte',0,True)+.0,.9)],
 'presente':lambda d:[('whoosh',.02,.6),('3d/tomba',.37,.55,1.2),('3d/batida',.38,.9),('3d/toc',em('presente','mandou')+.05,.4),('3d/porta',em('presente','presente')-.10,.25,.7),('3d/luz_desce',em('presente','presente')-.05,.50,2.4),('blade',em('presente','espada')-.15,1.0),('3d/golpe_luz',em('presente','espada')+.05,.30),('3d/duvida',em('presente','verdade')-.02,.34),('3d/tema_pote',em('presente','verdade')+.05,.50,1.2)],
 'fila-de-fas':lambda d:[('3d/feira',0,.50,4.4),('3d/barro',em('fila-de-fas','ele',1)+.1,.35),('3d/vento',em('fila-de-fas','dizia'),.35,3.4),('3d/lamento_curto',em('fila-de-fas','dizia')+.05,.22),('3d/pe_descalco',em('fila-de-fas','quem')+.05,.50),('3d/pe_descalco',em('fila-de-fas','estava')+.05,.50),('3d/cura',em('fila-de-fas','verdade')-.05,.30)],
 'antes':_ev_antes,
 'duas-maos':lambda d:[('3d/vento',0,.16,3.),('3d/cura',em('duas-maos','venceu')-.15,.34),('3d/cura',em('duas-maos','sozinho')-.05,.24),('3d/tema_terno',em('duas-maos','não')-.05,.62,4.6),('3d/luz_desce',em('duas-maos','ajudando')-.25,.24,1.7)],
 'quase':lambda d:[('3d/grilos',0,.22,5.),('3d/passo_gigante',.45,.40),('impact',em('quase','dark')-.03,.60),('3d/passo_gigante',em('quase','três')+.0,.42),('3d/corte_luz2',em('quase','ele')-.35,.40),('3d/coracao',em('quase','largou')+.1,.55),('3d/coracao',em('quase','causa')+.0,.60),('3d/coracao',em('quase','primeiro')+.1,.65),('3d/toc',em('quase','o')+.22,.7),('3d/barro',em('quase','o')+.55,.35)],
 'voltou':_ev_voltou,
 'sua-vez':lambda d:[('3d/sopro',em('sua-vez','agora')-.1,.28),('3d/tema_terno',em('sua-vez','pedir')-.1,.42,3.2),('blade',em('sua-vez','lenda')+.0,.24)],
 'chapeu-no-pote':lambda d:[('3d/barro',.10,.45),('3d/tema_pote',em('chapeu-no-pote','sofrer')-.05,.42,1.4),('whoosh',em('chapeu-no-pote','escreve')-.15,.30),('3d/barro',em('chapeu-no-pote','nome')+.0,1.05),('3d/batida',em('chapeu-no-pote','dele')+.12,.28),('3d/toc',em('chapeu-no-pote','aqui')+.02,.45),('3d/toc',em('chapeu-no-pote','aqui')+.36,.45),('3d/barro',em('chapeu-no-pote','pote')-.25,.55),('3d/petalas_',d-1.3,.55),('whoosh',d-.62,.6),('riser',d-1.15,.35)]}
def curvas(S,tot):
    """a trilha some quando o tempo volta ("antes") e so retorna de verdade quando ele volta de pote"""
    a=lambda c,*k:S[c][0]+em(c,*k);f=lambda c:S[c][0];z=lambda c:sum(S[c])
    tr=[(0,.55),(BQ-.05,.55),(BQ+.05,.06),(2.6,.06),(a('pote','aparece')-.2,.14),(a('pote','um')-.1,.50),(a('pote','com')-.1,.42),(z('pote'),.30),(a('a-chefe','a',1),.40),(a('a-chefe','malenia'),.62),(z('a-chefe'),.55),(a('fila','milhões'),.60),(a('fila','igual'),.35),(z('fila'),.18),(a('aliado','aparecer'),.14),(z('aliado'),.24),(a('senta-ai','senta'),.16),(a('danca','desvia'),.42),(a('danca','até'),.66),(a('danca','derruba')-.02,.72),(a('danca','derruba')+.25,.16),(z('danca'),.14)]
    tr+=[(f('proximo')+.2,.10),(a('proximo','próximo')-.2,.22),(z('proximo'),.52),(f('lenda')+.3,.36),(a('lenda','em'),.40),(a('lenda','lenda'),.62),(f('riscos')+.4,.48),(a('riscos','mil',1),.66),(z('riscos'),.36),(f('entrevista')+.4,.22),(z('entrevista'),.22),(a('presente','presente'),.30),(z('presente'),.40),(f('fila-de-fas')+.4,.44),(a('fila-de-fas','mas')-.1,.36),(a('fila-de-fas','dizia')+.3,.16),(z('fila-de-fas'),.14),(a('antes','bonita'),.12),(a('antes','antes')+.2,.10),(a('antes','isso'),.0),(a('voltou','voltou')-.05,.0),(a('voltou','voltou')+.05,.30),(a('voltou','pra')-.1,.42),(a('voltou','pra')+.2,.10),(z('voltou'),.10)]
    tr+=[(f('sua-vez')+.5,.05),(z('sua-vez')-.3,.10),(f('chapeu-no-pote')+.4,.32),(a('chapeu-no-pote','vai'),.40),(tot-1.,.52),(tot-.04,.55)]
    fo=[(0,0)]
    for c,v in(('aliado',.55),('lenda',.62),('sua-vez',.85)): fo+=[(f(c)-.02,0),(f(c)+.25,v),(z(c)-.15,v),(z(c),0)]
    return sorted(tr,key=lambda p:p[0]),fo+[(tot,0)],[],.03
