"""Gigantes de pedra e musgo, a baleia do deserto, as dezesseis estatuas, a garota coberta por um veu, a fumaca escura e os lugares deles:
vale com a ponte comprida, campo do gigante, deserto e salao das estatuas. Desenho original: nada copiado de jogo.
O gigante tem 38 de altura (o Donecker tem 10), olha para +z e leva uma arvorezinha no ombro: e ela que liga o morro ao gigante."""
import pecas
from bichos import *
from lugares import arvore
from objetos import po,gris,luzc,pt
from povo import morador,walk as _w
Z0=V(0,0,0)
G.update(
 vale=dict(sun=(-.55,.50,.45),sunc=(1.30,.86,.50,.8),amb=((.12,.09,.09),(.21,.21,.29)),fog=((.78,.42,.17),.0046,(.14,.12,.20),.95),expo=1.10,bloom=.5),
 vale_triste=dict(sun=(-.45,.60,.40),sunc=(.66,.58,.60,.75),amb=((.10,.09,.11),(.20,.21,.28)),fog=((.30,.25,.25),.0062,(.11,.13,.20),.95),expo=1.15,bloom=.45),
 areia=dict(sun=(.50,.70,.35),sunc=(1.45,1.16,.80,.6),amb=((.20,.16,.12),(.32,.34,.40)),fog=((.90,.72,.50),.0040,(.34,.47,.62),.95),expo=1.02,bloom=.40),
 santuario=dict(sun=(.12,.95,.22),sunc=(.20,.21,.26,.6),amb=((.075,.066,.066),(.14,.14,.17)),fog=((.050,.050,.065),.0105,(.022,.024,.036),.9),expo=1.35,bloom=.65),
 taverna_=dict(sun=(-.35,.75,.6),sunc=(.30,.24,.24,.6),amb=((.05,.035,.035),(.10,.08,.09)),fog=((.05,.03,.03),.006,(.02,.014,.02),.8),expo=1.30,bloom=.55),
 abismo=dict(sun=(-.4,.7,.35),sunc=(.70,.66,.66,.8),amb=((.13,.13,.15),(.26,.27,.32)),fog=((.46,.44,.44),.0105,(.42,.42,.45),.9),expo=1.10,bloom=.42))
PEDRA,PEDRA2,MUSGO,MUSGO2,RUINA='#8b8276','#655e58','#6f7434','#8c8a3e','#a3967f'
AZUL='#6fc6ff'
# ---- pedra irregular, com musgo nas faces que olham para cima
def rocha(m,o,r,j,c=PEDRA,R=I,n=5,ns=8,am=.10,q=.72,musgo=.62,corm=MUSGO):
    """pedregulho low poly: r = raios, q < 1 deixa mais quadrado, am = irregularidade, musgo = quanto a face precisa olhar para cima para ficar verde (2 = nunca)"""
    o=np.array(o,float);r=np.array(r,float);s=lambda v,p:math.copysign(abs(v)**p,v);c=srgb(c) if isinstance(c,str) else c;vm=srgb(corm);g=[]
    for k in range(n+1):
        a=-math.pi/2+math.pi*k/n;l=[]
        for i in range(ns): b=2*math.pi*(i+.5)/ns;p=np.array([s(math.cos(a),q)*s(math.sin(b),q),s(math.sin(a),q),s(math.cos(a),q)*s(math.cos(b),q)]);l.append(p*r*(1+rg_u(am)))
        if k in(0,n): l=[sum(l)/ns]*ns
        g.append([o+R@p for p in l])
    for k in range(n):
        for i in range(ns):
            P_=(g[k][i],g[k][(i+1)%ns],g[k+1][(i+1)%ns],g[k+1][i]);nn=np.cross(P_[2]-P_[0],P_[3]-P_[1]);L=np.linalg.norm(nn)
            if L<1e-9: continue
            nn/=L;nn*=math.copysign(1,nn@(sum(P_)/4-o));m.quad(*P_,vm*(1+rg_u(.18)) if nn[1]>musgo else c*(1+rg_u(.10)),j,v=.05)
def rg_u(a): return pecas_rng().uniform(-a,a)
def pecas_rng(): return don.rng
def tufo(m,o,h,j,c=MUSGO2,n=5,inc=0): # capim
    for i in range(n): a=don.rng.uniform(0,6.28);d=h*.42;spike(m,V(*o)+[d*.5*math.cos(a),-.1,d*.5*math.sin(a)],V(*o)+[d*math.cos(a)+inc,h*don.rng.uniform(.7,1.15),d*math.sin(a)],h*.13,j,srgb(c),3,.5)
# ---- o gigante
JG={'quadril':(None,(0,15,0)),'tronco':('quadril',(0,17,0)),'cab':('tronco',(0,29,2.6)),
 'bL':('tronco',(8.2,27,0)),'bR':('tronco',(-8.2,27,0)),'fL':('bL',(9.6,17.6,0)),'fR':('bR',(-9.6,17.6,0)),'mL':('fL',(10,8.6,.3)),'mR':('fR',(-10,8.6,.3)),
 'cL':('quadril',(3.9,14.6,0)),'cR':('quadril',(-3.9,14.6,0)),'nL':('cL',(4.2,7.8,.3)),'nR':('cR',(-4.2,7.8,.3)),'pL':('nL',(4.2,1.9,0)),'pR':('nR',(-4.2,1.9,0))}
TOPO=V(0,35.35,3.3)   # o ponto de luz, no alto da cabeca
OMBRO=V(6.9,30.6,.6)   # onde o Donecker se segura
@unico
def _colosso(arv=True):
    don.rng=np.random.default_rng(15);m=M();u=don.rng.uniform
    # quadril e tronco: lajes empilhadas
    rocha(m,(0,14.4,0),(4.9,3.0,3.5),'quadril',PEDRA2);rocha(m,(0,19.2,.2),(4.8,3.6,3.5),'tronco',PEDRA2);rocha(m,(0,24.6,.1),(7.6,5.0,4.7),'tronco',PEDRA,n=6,ns=10)
    for x,y,w,h,g in((-2.7,24.6,2.5,2.7,6),(2.6,25.2,2.4,2.9,-5),(0,20.6,2.7,1.5,2),(-1.9,18.2,1.6,1.1,-8),(2.0,18.0,1.6,1.2,9)): box(m,(x,y,4.35-.06*abs(y-24)),(w*1.7,h*1.5,1.2),'tronco',srgb(PEDRA)*u(.95,1.16),rot('z',g)@rot('x',(y-23)*1.6),(.86,.8))
    # tanga de placas e raizes
    for i in range(11): a=math.radians(-165+33*i);x,z=4.7*math.sin(a),3.4*math.cos(a);spike(m,(x,15.2,z),(x*1.18,9.2-1.7*(i%2),z*1.2),1.5,'quadril',srgb(MUSGO if i%3 else PEDRA2)*u(.8,1.1),4,.35)
    # costas: o morro que ele carrega, com capim e ruina
    for x,y,z,r in((0,27.4,-2.6,(6.4,3.6,3.6)),(-3.6,24.6,-3.4,(3.7,4.0,2.8)),(3.8,24.0,-3.3,(3.7,4.3,2.8)),(0,19.8,-2.9,(3.9,3.4,2.4))): rocha(m,(x,y,z),r,'tronco',srgb(MUSGO)*.92,am=.12,musgo=.2,corm=MUSGO2)
    for i in range(26): x,z=u(-6.2,6.2),u(-5.4,.4);tufo(m,(x,29.6-.10*x*x+.12*z+u(-.4,.3),z),u(1.3,2.5),'tronco',(MUSGO,MUSGO2,'#a09a4c')[i%3],4)
    for x,h in((-4.3,3.4),(-2.7,1.7)): lathe(m,[(0,.85),(.5,.85),(.5,.62),(h,.58)],'tronco',srgb(RUINA),(x,29.4,-2.6),eul(-8,0,7 if x<-3 else -14),seg=7)
    # cabeca: mascara de pedra, larga embaixo
    rocha(m,(0,31.5,2.9),(3.15,3.3,3.0),'cab',PEDRA,n=6,ns=10,am=.05,q=.62,musgo=.75);ro=srgb(RUINA)*1.10
    F=lambda x,y,z:V(x,31.2+y,z+6.05-.10*abs(x)**1.6)
    for s in(-1,1):
        m.quad(F(0,2.3,.0),F(s*2.35,2.1,-.1),F(s*2.6,1.05,.32),F(0,.95,.75),ro,'cab');m.quad(F(0,.95,.75),F(s*.55,.6,.55),F(s*.62,-1.0,.62),F(0,-1.15,.95),ro*1.05,'cab')   # testa e nariz
        m.quad(F(s*2.6,1.05,.32),F(s*2.75,-.6,.1),F(s*1.95,-.55,.38),F(s*1.95,.7,.38),ro*.92,'cab');m.quad(F(s*.60,-.65,.52),F(s*2.75,-.6,.1),F(s*2.35,-2.35,-.05),F(s*.45,-1.75,.5),ro*.96,'cab');m.quad(F(0,-1.15,.95),F(s*.60,-1.0,.55),F(s*.45,-1.75,.5),F(0,-1.75,.62),ro*.85,'cab')
        m.quad(F(0,-2.0,.45),F(s*2.2,-2.45,-.1),F(s*1.7,-3.3,-.3),F(0,-3.4,.2),ro*.88,'cab');m.quad(F(0,-1.75,.42),F(s*2.2,-2.35,-.2),F(s*2.2,-2.45,-.2),F(0,-2.0,.40),srgb('#1b1716'),'cab',v=0)   # queixo e a linha da boca
        m.quad(F(s*.55,.75,.22),F(s*2.0,.8,.10),F(s*2.0,-.68,.10),F(s*.55,-.72,.22),srgb('#100d0f'),'cab',v=0)   # orbita funda
        for y,l in((2.6,1.5),(1.2,1.9)): spike(m,(s*2.7,31.6+y,2.4),(s*(3.2+l),32.2+y*1.5,1.0),.75,'cab',srgb(PEDRA2),5,.7)
        for k in range(4): spike(m,(s*(2.7-.35*k),29.4-.35*k,4.2),(s*(2.9-.4*k),26.5-.7*(k%2)-.3*k,4.9),.55,'cab',srgb(MUSGO)*u(.75,1.05),4,.45)
    for i in range(9): tufo(m,(u(-2.2,2.2),34.2,u(.4,2.4)),u(.8,1.5),'cab',MUSGO,3)
    lathe(m,[(-.4,1.15),(.05,1.2),(.25,.8)],'cab',srgb(RUINA)*.8,TOPO+[0,-.35,0],rot('x',18),seg=8)
    # bracos compridos
    for s,N in((1,'L'),(-1,'R')):
        rocha(m,(s*8.4,27.6,0),(3.5,3.1,3.4),'b'+N,PEDRA,musgo=.45,am=.09);rocha(m,(s*9.0,22.2,0),(2.0,4.5,2.1),'b'+N,PEDRA2,musgo=2);[tufo(m,(s*8.4+u(-2,2),30.1,u(-1.8,1.8)),u(1.2,2.2),'b'+N,MUSGO2 if i%2 else MUSGO,4) for i in range(7)]
        rocha(m,(s*9.8,13.4,.2),(2.6,5.0,2.7),'f'+N,PEDRA,musgo=.8);rocha(m,(s*9.6,17.4,-.2),(2.2,1.9,2.2),'f'+N,PEDRA2,musgo=2)
        for i in range(9): a=2*math.pi*i/9;x,z=2.5*math.sin(a),2.5*math.cos(a);spike(m,(s*9.8+x,16.2,z),(s*9.8+x*1.25,10.2-1.5*(i%2),z*1.25),1.05,'f'+N,srgb(MUSGO)*u(.78,1.1),4,.4)
        rocha(m,(s*10,7.2,.4),(1.75,2.0,2.1),'m'+N,PEDRA,am=.06,musgo=2)
        for i in range(4): rocha(m,(s*(10.0),4.7-.25*(i in(1,2)),-1.15+1.0*i),(.72,1.5,.52),'m'+N,PEDRA2,am=.05,n=4,ns=6,musgo=2)
        rocha(m,(s*8.5,6.2,2.0),(.7,1.4,.7),'m'+N,PEDRA2,rot('z',-s*24),am=.05,n=4,ns=6,musgo=2)
        # pernas
        rocha(m,(s*4.0,11.2,.1),(2.7,4.3,2.8),'c'+N,PEDRA2,musgo=2);rocha(m,(s*4.2,7.9,1.2),(1.9,1.7,1.9),'n'+N,PEDRA,musgo=.7);rocha(m,(s*4.2,4.7,0),(2.5,3.6,2.6),'n'+N,PEDRA,musgo=.8)
        for i in range(8): a=2*math.pi*i/8;x,z=2.4*math.sin(a),2.4*math.cos(a);spike(m,(s*4.2+x,6.4,z),(s*4.2+x*1.3,2.0-.6*(i%2),z*1.3),1.05,'n'+N,srgb(MUSGO)*u(.75,1.05),4,.4)
        rocha(m,(s*4.3,.95,1.0),(2.7,1.15,3.9),'p'+N,PEDRA2,musgo=2,am=.06)
    if arv:   # a arvorezinha do ombro
        a=M();o=V(7.4,29.6,-.6);b=srgb('#4a372c')
        for p,q,w in((V(0,0,0),V(.5,2.6,.1),.42),(V(.5,2.5,.1),V(-.4,4.7,.3),.30),(V(.5,2.5,.1),V(1.9,4.4,-.4),.26)): d=q-p;lathe(m,[(0,w),(np.linalg.norm(d),w*.7)],'tronco',b,o+p,align(V(0,1,0),d),seg=6)
        for i,(p,r) in enumerate(((V(-.7,5.4,.3),1.8),(V(2.2,5.0,-.5),1.55),(V(.7,6.5,0),1.6))): rocha(m,o+p,(r*1.15,r*.75,r*1.05),'tronco',srgb('#b0702c')*u(.9,1.1),am=.14,q=.9,n=4,ns=7,musgo=.5,corm='#cf8f38')
    n=len(m.t)
    for s in(-1,1):   # um olhar fraquinho no fundo da orbita: apaga junto com a luz
        ce=F(s*1.27,.10,.30);P_=[F(s*1.27+.40*math.cos(a),.10+.34*math.sin(a),.30) for a in np.linspace(0,6.283,9)[:8]]
        for i in range(8): m.tri(ce,P_[i],P_[(i+1)%8],srgb('#cfe9f2'),'cab')
    T,C,E=static(m);E[n:]=1.;return T,C,np.array(m.j),E
@unico
def _luz_g():
    """o ponto de luz: pedra azul lapidada, com um anel de riscos em volta"""
    m=M();lathe(m,[(-.35,.05),(0,.62),(.22,.62),(.75,.04)],'x',srgb('#bfe8ff'),seg=6);n=len(m.t)
    for i in range(6): a=2*math.pi*i/6;f=lambda r,w,y:V(r*math.sin(a+w),y,r*math.cos(a+w));m.quad(f(.85,-.10,.02),f(.85,.10,.02),f(1.75,.05,-.42),f(1.75,-.05,-.42),srgb(AZUL),'x',v=0)
    T,C,E=static(m);E[:n]=2.6;E[n:]=1.5;return T,C,E
def g_pe(t,**k):
    """de pe, respirando pesado"""
    b=math.sin(t*1.1);d={'quadril':(2,0,1.2*math.sin(t*.55)),'tronco':(7+1.2*b,2*math.sin(t*.5),0),'cab':(-3+1.5*math.sin(t*.8),5*math.sin(t*.45),0),'bL':(-8-2*b,0,7+b),'bR':(-8-2*b,0,-7-b),'fL':(-14,0,0),'fR':(-14,0,0),'mL':(-4,0,0),'mR':(-4,0,0),'cL':(-7,0,3),'nL':(10,0,0),'cR':(4,0,-3),'nR':(6,0,0)};d.update(k);return d
def g_anda(f,am=1.,**k):
    s,c=math.sin(f),math.cos(f);d={'o':(0,-.5*am*abs(c),0),'quadril':(4,7*s*am,2.5*c*am),'tronco':(9,-9*s*am,-2*c*am),'cab':(-8,4*s*am,0),'cL':(-24*s*am,0,3),'cR':(24*s*am,0,-3),'nL':(10+22*max(0,c)*am,0,0),'nR':(10+22*max(0,-c)*am,0,0),'bL':(22*s*am-6,0,8),'bR':(-22*s*am-6,0,-8),'fL':(-18,0,0),'fR':(-18,0,0)};d.update(k);return d
def g_senta(t,**k):
    """sentado no chao, em paz"""
    b=math.sin(t*1.0);d={'o':(0,-11.2,0),'quadril':(-4,0,0),'tronco':(14+1.3*b,0,0),'cab':(4+2*math.sin(t*.7),6*math.sin(t*.4),0),'cL':(-84,14,8),'cR':(-84,-14,-8),'nL':(66,0,0),'nR':(66,0,0),'bL':(-30-b,0,10),'bR':(-30-b,0,-10),'fL':(-46,0,0),'fR':(-46,0,0)};d.update(k);return d
def g_curva(t=0,**k):
    """encolhido, com o rosto escondido: de longe parece um morro"""
    d={'o':(0,-11.6,0),'quadril':(38,0,0),'tronco':(40+.8*math.sin(t*1.0),0,0),'cab':(28,0,0),'cL':(-122,8,6),'cR':(-122,-8,-6),'nL':(112,0,0),'nR':(112,0,0),'bL':(-62,0,2),'bR':(-62,0,-2),'fL':(-46,0,-14),'fR':(-46,0,14),'mL':(-30,0,0),'mR':(-30,0,0)};d.update(k);return d
def g_cai(k,**a):
    """bracos largando enquanto tomba para a frente"""
    d={'quadril':(0,0,2),'tronco':(4-10*k,3,0),'cab':(-20-16*k,4,3),'bL':(-34-88*k,0,20+10*k),'bR':(-20-96*k,0,-24-6*k),'fL':(-30+8*k,0,0),'fR':(-36+12*k,0,0),'mL':(10,0,0),'mR':(16,0,0),'cL':(6,0,5),'cR':(-6,0,-4),'nL':(16-10*k,0,0),'nR':(10-6*k,0,0)};d.update(a);return d
def colosso(pose,o=(0,0,0),yaw=0,s=1.,luz=1.,t=0,R=None,cor=None,morro=0,arv=True):
    """gigante de pedra. luz: o ponto azul, de 1 a 0. morro 0..1: a pedra vai virando terra com capim. cor=(cor, quanto) tinge. R: tomba o corpo inteiro
    em volta dos pes. Devolve a malha e I_: 'g' leva um ponto do corpo em repouso (com a junta) para o mundo; 'luz' e o ponto azul; 'R' a rotacao"""
    T,C,Jn,E=_colosso(arv);W=mats_b(pose,JG);Rm=rot('y',yaw)@(np.eye(3) if R is None else R);O=V(*o);q=np.empty_like(T)
    for j in JG:
        i=Jn==j
        if i.any(): q[i]=T[i]@W[j][0].T+W[j][1]
    f=lambda p:np.asarray(p,float)@Rm.T*s+O;g=lambda j,p:f(W[j][0]@V(*p)+W[j][1])
    if morro>0: h=q@Rm.T;h=np.clip((h[...,1].mean(1)-h[...,1].min())/18,0,1);r=np.random.default_rng(5).random(len(h));k=np.clip(morro*1.6-r*.6,0,1)[:,None];v=srgb(MUSGO)*(.75+.5*r[:,None]);k=k*(1-(C[:,:1]>1.6*C[:,1:2])*.9);C=C*(1-k*.85)+v*k*.85
    ol=E>0;E=np.where(ol,max(.001,.8*min(1,luz)),0);C=np.where(ol[:,None],C*max(.03,min(1,luz)),C);L=[(f(q),C,E)];a,b,c=_luz_g();k=max(0,luz)*(1+.10*math.sin(t*3.1))
    lz=(f((a+TOPO)@W['cab'][0].T+W['cab'][1]),b*min(1,.10+luz) if luz<.98 else b,np.where(c>0,np.maximum(.001,c*k),0) if luz>.03 else np.zeros(len(c)));L.append(lz);r=join(*L)
    if cor is not None: r=tint(r,cor[0],cor[1])
    I_={'W':W,'f':f,'g':g,'luz':g('cab',TOPO+[0,.3,0]),'R':lambda j:Rm@W[j][0],'s':s};return r,I_
def luza(o,k=1.,t=0,r=7.): f=k*(1+.10*math.sin(t*3.1));return (o[0],o[1],o[2],.42*f,1.05*f,1.75*f,r)   # luz do ponto azul
def raios_azuis(o,x,t,n=46,s=1.,cor='#bfe8ff'):
    """o ponto se apaga: estilhacos de luz"""
    return burst(o,x,n,cor,7,16*s,.30*s,.8)
def no_gigante(q3,I_,j,ponto,giro=0,s=1.,inc=(0,0,0)):
    """prende uma malha (o Donecker, em pe na origem) num ponto do gigante, girando junto com a junta j"""
    R=I_['R'](j)@rot('y',giro)@eul(*inc);return (q3[0]*s)@R.T+I_['g'](j,ponto),q3[1],q3[2]
# ---- fumaca escura e confete
def fumaca(P,t,n=60,s=.5,seed=3,vel=.7,cor='#0b0810',larg=.5,ate=1.,de=0.):
    """fumaca que corre pela curva P (lista de pontos), do primeiro ao ultimo; de..ate: trecho ja percorrido"""
    if ate<=de: return None
    r=np.random.default_rng(seed);a=r.random((n,5));T=[];cc=[];c=srgb(cor)
    for i in range(n):
        k=(a[i,0]+t*vel*(.7+.6*a[i,1]))%1
        if k>ate or k<de: continue
        w=s*(.5+.9*a[i,2])*min(1,k*6+.25)*min(1,(1-k)*7+.12);p=poly(P,k)+larg*math.sin(k*3.14)*V(math.sin(t*2.3+i),math.cos(t*1.9+i*1.7),math.sin(t*1.7+i*2.3));R=eul(*(a[i,2:5]*360+t*70));X=[p+R@V(*v)*w for v in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]
        for x,y,z in((0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)): T.append([X[x],X[y],X[z]]);cc.append(c*(.7+1.5*((x+y+z+i)%4==0)))
    return (np.array(T),np.array(cc),np.full(len(T),.001)) if T else None
def confete(t,k,cinza_,o=(0,0,0),n=170,para=0,seed=4,area=(17,22,11)):
    """papeis dourados que sobem do chao. k: segundos desde o comeco; para 0..1: congelam no ar; cinza_ 0..1: perdem a cor; depois caem devagar"""
    if k<=0: return None
    r=np.random.default_rng(seed);a=r.random((n,6));T=[];C=[];c3=[srgb(c) for c in('#ffc43a','#ffdf8a','#e88a1c','#c51a22')];g=srgb('#77757a')
    for i in range(n):
        y=(2+area[1]*a[i,1])*(1-math.exp(-k*(1.6+1.8*a[i,2])));p=V(*o)+V((a[i,0]-.5)*area[0]*(.35+.65*min(1,k*2)),y,(a[i,3]-.5)*area[2]);R=eul(a[i,4]*360+k*420,a[i,5]*360,k*260+a[i,1]*300);w=.15+.12*a[i,2];X=[p+R@V(*v) for v in((-w,-w*1.7,0),(w,-w*1.7,0),(w,w*1.7,0),(-w,w*1.7,0))];c=c3[i%4]*(1-cinza_)+g*(.6+.5*a[i,5])*cinza_
        T+=[[X[0],X[1],X[2]],[X[0],X[2],X[3]]];C+=[c,c*.9]
    return np.array(T),np.array(C),np.full(len(T),1.15*(1-cinza_)+.001)
def poeirao(o,x,n=70,seed=2,s=1.,dur=2.6,cor='#b8a78e',grao=1.):
    """nuvem do gigante batendo no chao: abre em anel e some. x = segundos desde a batida"""
    if x<0 or x>dur: return None
    r=np.random.default_rng(seed);k=1-(1-min(1,x/dur))**3;m=M();don.rng=np.random.default_rng(seed)
    for i in range(n):
        a=r.uniform(0,6.283);d=(3+17*r.random())*k*s;h=(1.+7.5*r.random()**2)*math.sin(min(1,x/dur*1.25)*math.pi*.62)*s;w=(1.1+2.0*r.random())*s*grao*min(1,x*7)*(1-x/dur)**.55
        lathe(m,[(-w,.02),(-w*.3,w),(w*.5,w*.8),(w,.02)],'x',srgb(cor)*r.uniform(.8,1.15),V(*o)+V(d*math.sin(a),h,d*math.cos(a)*.8),eul(*(r.uniform(0,360,3)+x*40)),seg=5)
    return static(m)
# ---- chifres da sombra e o Donecker de sombra
@unico
def _chifre(s):
    m=M();P=[V(0,0,0),V(.55,.35,.05),V(.95,.95,.0),V(1.0,1.6,-.15)];w=[.30,.25,.17,.02]
    for i in range(3): d=P[i+1]-P[i];L=np.linalg.norm(d);lathe(m,[(-.05,w[i]),(L,w[i+1])],'x',srgb('#2a2026'),P[i],align(V(0,1,0),d),seg=6,cap=(0,0))
    T,C,E=static(m);return T*[s,1,1],C,E
def chifres(W,k,aba=1):
    """dois chifres pequenos na cabeca do Donecker (sobem por fora da aba). k 0..1"""
    if k<=.02: return None
    A,b=W['head'];L=[]
    for s in(-1,1): T,C,E=_chifre(s);L.append(((T*k*1.55+V(s*1.15,10.15,.35))@A.T+b,C,E))
    return join(*L)
def sombrio(q,k=1.,cor='#0c0910'):
    """vira sombra: quase preto, guardando um pouco do relevo"""
    g=(q[1]@V(.35,.5,.15))[:,None];return q[0],q[1]*(1-k)+(srgb(cor)+g*srgb('#4a4660')*.10)*k,q[2]*(1-k)
def don_sombra(pose,face='vazio',t=0,s=4.,o=(0,0,0),yaw=0,R=None,k=1.,olho_=1.,chif=1.,**a):
    """o Donecker gigante de sombra, com chifres e olhos acesos do tamanho dos olhos dele. Devolve malha e a funcao que leva um ponto dele para o mundo"""
    q=posed(pose,face,t=t,**a);Rm=rot('y',yaw)@(np.eye(3) if R is None else R);f=lambda p:np.asarray(p,float)@Rm.T*s+V(*o);L=[sombrio(q[:3],k),sombrio(chifres(q[3],chif),1) if chif>.02 else None]
    if olho_>.03 and k>.5: L.append(olhos_acesos(q[3],face,'#d9f1ff',1.7*olho_,'#4aa8ff','#050408'))
    r=join(*L);return (f(r[0]),r[1],r[2]),f,q[3]
# ---- a baleia do ceu: corpo comprido, quatro nadadeiras largas e o ponto azul nas costas
@unico
def _baleia_cab():
    don.rng=np.random.default_rng(41);m=M();rocha(m,(0,0,4.5),(4.6,3.6,8.2),'x','#9a9184',n=6,ns=11,am=.05,q=.80,musgo=.80);c=srgb('#cabfa8')
    for s in(-1,1):
        for i in range(5): spike(m,(s*(3.9-.3*i),-1.2-.1*i,8.6-2.4*i),(s*(4.2-.3*i),-2.6-.1*i,10.2-2.6*i),1.0,'x',c*.8,4,.5)
        m.quad(V(s*.2,2.2,11.8),V(s*2.4,1.6,11.0),V(s*4.2,1.6,4.5),V(s*.8,3.5,5.5),c,'x');m.quad(V(s*.4,-1.0,12.4),V(s*3.4,-1.4,9.6),V(s*3.3,-2.2,8.8),V(s*.4,-1.9,11.4),c*.75,'x')
        n_=V(s*.95,.12,.30);o=V(s*4.15,.55,7.0)
        for r,e,k in((.62,.35,'#15110f'),(.36,.42,'#d6ecf4')): x_=V(-s*.30,0,.95);[m.tri(o+n_*e,*[o+n_*e+x_*r*math.cos(q)+V(0,1,0)*r*.8*math.sin(q) for q in(2*math.pi*i/9,2*math.pi*(i+1)/9)],srgb(k),'x') for i in range(9)]
    return static(m)
def baleia(t,o=(0,0,0),yaw=0,s=1.,rola=0,luz=1.,cor=None):
    """voa devagar, ondulando. o: centro da cabeca; olha para +z. Devolve a malha e o ponto azul no mundo"""
    n=12;P=[];w=lambda z:.95*math.sin(t*1.15+z*.13)
    for i in range(n+1): z=1.0-i*4.0;P.append(V(1.1*math.sin(t*.7+z*.10)*(i/n),w(z)*(.4+1.6*i/n)-w(1.)*.4,z))
    ra=[4.2,4.7,4.9,4.8,4.4,3.9,3.3,2.7,2.1,1.6,1.15,.8,.45];m=M();r=np.random.default_rng(8);c1,c2,mu=srgb('#8f877b'),srgb('#d2c6ae'),srgb(MUSGO);ns=10;pts=lambda i,j:P[i]+V(ra[i]*math.sin(2*math.pi*(j+.5)/ns),ra[i]*.80*math.cos(2*math.pi*(j+.5)/ns),0)
    for i in range(n):
        for j in range(ns): a=math.cos(2*math.pi*(j+1)/ns);k=mu if a>.75 and i>0 else c2 if a<-.45 else c1;m.quad(pts(i,j),pts(i,(j+1)%ns),pts(i+1,(j+1)%ns),pts(i+1,j),k*r.uniform(.86,1.1),'x',v=.04)
    don.rng=np.random.default_rng(6)
    for i in range(1,n): tufo(m,P[i]+[r.uniform(-1.6,1.6)*ra[i]/5,ra[i]*.74,0],1.5*ra[i]/4,'x',(MUSGO,MUSGO2)[i%2],4);spike(m,P[i]+[0,ra[i]*.6,0],P[i]+[0,ra[i]*.8+1.5*ra[i]/4.5,-2.2],.9*ra[i]/4,'x',srgb(PEDRA2),4,.5)
    def nada(i0,L_,W_,fase,am):   # nadadeira: varetas de pedra com pele entre elas
        for s_ in(-1,1):
            g=[]
            for k in range(6):
                x=k/5;b=am*math.sin(t*1.15+fase-x*1.1)*(x**1.3);l=[]
                for q in(0,1,2): y=q/2;wd=W_*(1-.55*x)*(1 if q<2 else 1+.25*(k%2));l.append(P[i0]+V(s_*(ra[i0]*.8+L_*x*math.cos(b*.4)),L_*.55*b-.8*x*x-.3*y,.35*W_-wd*y-L_*.30*x*x))
                g.append(l)
            for k in range(5):
                for q in(0,1): m.quad(g[k][q],g[k+1][q],g[k+1][q+1],g[k][q+1],srgb(('#b3673a','#c98348')[(k+q)%2])*r.uniform(.9,1.08),'x',v=.05)
                d=g[k+1][0]-g[k][0];lathe(m,[(0,.55-.08*k),(np.linalg.norm(d),.48-.08*k)],'x',c2*.9,g[k][0],align(V(0,1,0),d),seg=5)
    nada(1,19,9.,0,.95);nada(6,9,5.5,-1.2,.85);nada(11,8,5.,-2.4,.7);a,b,c=_luz_g();k=max(0,luz);q=join(static(m),put(_baleia_cab(),P[0]+[0,0,-1.],0),(a*1.7+P[3]+[0,3.95,0],b,np.where(c>0,np.maximum(.001,c*k),0)));Rm=rot('y',yaw)@rot('z',rola)
    f=lambda p:np.asarray(p,float)@Rm.T*s+V(*o);q=(f(q[0]),q[1],q[2]);q=tint(q,*cor) if cor else q;return q,f(P[3]+[0,4.6,0])
# ---- as dezesseis estatuas: oito feitios, duas versoes de cada
def _idolo(tipo,v):
    m=M();c,c2=srgb('#7f7a76')*(1.06 if v else .94),srgb('#5f5b5c');R_=lambda o,r,k=c,R=I:rocha(m,o,r,'x',k,R,n=4,ns=7,musgo=2,am=.05);p=V(0,6.4,.2)
    if tipo==0:   # o gigante de pedra
        q,I_=colosso(g_pe(1.+v,bL=(-20,0,8),fL=(-60*v-10,0,0)),s=.155,luz=0,arv=False);g=q[1].mean(1,keepdims=True)*1.25+.02;return (q[0],g*srgb('#c4bcb4')*1.5,np.zeros(len(q[2]))),I_['luz']-[0,.05,0]
    if tipo==1:   # o touro de quatro patas
        R_((0,3.2,-.3),(1.25,1.25,2.3));R_((0,3.7,1.9),(.95,1.0,1.0));[R_((s*.8,1.1,z),(.45,1.3,.5),c2) for s in(-1,1) for z in(-1.7,1.1)];[spike(m,(s*.6,4.2,2.0),(s*(1.7+.4*v),5.4+.4*v,2.7),.36,'x',c*1.2,5,.8) for s in(-1,1)];R_((0,3.2,2.9),(.55,.55,.5),c2);p=V(0,4.75,1.7)
    if tipo==2:   # a baleia num pedestal fino
        lathe(m,[(0,.35),(3.2,.22)],'x',c2,seg=6);R_((0,4.4,.6),(1.0,.85,1.7));R_((0,4.6,-1.5),(.6,.5,1.4),c,rot('x',14));[m.quad(V(s*.7,4.6,1.0),V(s*(3.1+.4*v),5.5-.5*v,.2),V(s*(2.8+.4*v),5.3-.5*v,-.8),V(s*.7,4.4,-.5),c*1.1,'x') for s in(-1,1)];[m.tri(V(0,4.9,-2.4),V(s*1.3,5.6,-3.4),V(s*.2,5.2,-3.1),c*1.1,'x') for s in(-1,1)];p=V(0,5.4,.4)
    if tipo==3:   # a serpente enrolada
        P_=[V(1.6*math.sin(a),.5+.42*a*.55,1.6*math.cos(a)) for a in np.linspace(0,8.2,15)]+[V(.4,4.0,.7),V(0,5.2,.4),V(0,5.9,1.0)]
        for i in range(len(P_)-1): d=P_[i+1]-P_[i];lathe(m,[(-.1,.55-.012*i),(np.linalg.norm(d)+.1,.55-.012*i)],'x',c if i%2 else c2,P_[i],align(V(0,1,0),d),seg=7)
        R_((0,6.0,1.4),(.65,.5,.95));[spike(m,(s*.4,6.3,1.0),(s*(.9+.3*v),7.2+.3*v,.4),.22,'x',c*1.2,4,.8) for s in(-1,1)];p=V(0,6.55,1.3)
    if tipo==4:   # o cavaleiro magro com a clava
        [R_((s*.5,1.4,0),(.42,1.5,.45),c2) for s in(-1,1)];R_((0,3.7,0),(.95,1.4,.7));R_((0,5.6,.15),(.55,.65,.6));[R_((s*1.35,3.6,.1),(.32,1.5,.36),c2,rot('z',s*12)) for s in(-1,1)];lathe(m,[(-2.6,.10),(2.4+.5*v,.13)],'x',c2*1.2,(1.7,3.0,.5),rot('x',4),seg=5);R_((1.7,5.7+.5*v,.6),(.55,.95,.55));p=V(0,6.35,.2)
    if tipo==5:   # a tartaruga
        R_((0,2.5,0),(2.3,1.6,2.5),c);R_((0,1.9,2.6),(.7,.6,.9),c2);[R_((s*1.6,.7,z),(.6,.8,.7),c2) for s in(-1,1) for z in(-1.4,1.4)];[lathe(m,[(0,.42),(.9+.6*v,.30)],'x',c*1.2,(x,3.8,z),seg=6) for x,z in((-.9,.3),(.9,.2),(0,-1.1))];p=V(0,4.35,.5)
    if tipo==6:   # a ave de asas fechadas
        R_((0,3.2,0),(1.15,2.0,1.05));R_((0,5.5,.35),(.62,.65,.7));spike(m,(0,5.4,.9),(0,5.1,2.0),.32,'x',c*1.2,4,.8);[lathe(m,[(0,.14),(1.3,.18)],'x',c2,(s*.5,0,.2),seg=5) for s in(-1,1)]
        for s in(-1,1):
            for i in range(4): spike(m,(s*1.05,4.7-.2*i,-.1-.25*i),(s*(1.6+.35*v),1.2+.2*i,-.6-.5*i),.55,'x',c*(1.05-.08*i),4,.35)
        p=V(0,6.15,.3)
    if tipo==7:   # o sentado
        R_((0,1.2,-.1),(1.6,1.2,1.5),c2);R_((0,3.5,-.2),(1.35,1.6,1.0));R_((0,5.6,.1),(.8,.8,.8));[R_((s*1.6,3.1,.5),(.42,1.5,.45),c2,rot('x',-28)) for s in(-1,1)];[R_((s*.8,1.1,1.6),(.5,.55,1.2),c) for s in(-1,1)];[spike(m,(s*.6,6.0,.1),(s*(1.4-.5*v),7.2+.5*v,-.2),.3,'x',c*1.2,5,.8) for s in(-1,1)];p=V(0,6.45,.2)
    for s in(-1,1):
        if tipo in(1,4,6,7): z={1:(.42,3.95,2.78),4:(.24,5.72,.72),6:(.30,5.72,.98),7:(.32,5.75,.86)}[tipo];box(m,(s*z[0],z[1],z[2]),(.22,.14,.08),'x',srgb('#1a1718'))
    return static(m),p
@unico
def idolo(i):
    """estatua i (0 a 15), com uns 7 de altura e olhando para +z: (malha, lugar do ponto azul)"""
    don.rng=np.random.default_rng(60+i);return _idolo((i*3+i//8)%8,i//8)
def estatua(i,o,yaw=0,s=3.,luz=0,t=0,base=True):
    """estatua no pedestal, com o ponto azul apagado (0) ou aceso (1)"""
    q,p=idolo(i);L=[put(q,V(*o)+[0,1.2*s*base,0],yaw,s)];c=V(*o)+[0,1.2*s*base,0]+rot('y',yaw)@p*s
    if base: L.append(put(_pedestal(),o,yaw,s))
    a,b,e=_luz_g();k=luz*(1+.10*math.sin(t*3+i));L.append((a*.33*s*[1,1,1]@rot('y',yaw).T+c,b*(.12+.88*min(1,luz)),np.where(e>0,np.maximum(.001,e*k),0) if luz>.02 else e*0));return join(*L),c
@unico
def _pedestal(): m=M();c=srgb('#6c6668');box(m,(0,.2,0),(4.6,.4,4.6),'x',c);box(m,(0,.7,0),(3.9,.7,3.9),'x',c*1.12,tap=(.94,.94));box(m,(0,1.1,0),(4.2,.2,4.2),'x',c*1.2);return static(m)
def pedras_de(q):
    """numero da pedra a que cada triangulo pertence (triangulos que dividem um vertice sao a mesma pedra)"""
    T=q[0];n=len(T);_,v=np.unique(np.round(T.reshape(-1,3),3),axis=0,return_inverse=True);v=v.reshape(n,3);l=np.arange(v.max()+1)
    while 1:
        t=l[v].min(1);w=l.copy();np.minimum.at(w,v.ravel(),np.repeat(t,3))
        if (w==l).all(): break
        l=w
    return np.unique(l[v[:,0]],return_inverse=True)[1].ravel()
def desmonta(q,x,seed=0,forca=1.,chao_=0.,rumo_=(0,0,0),g=26.,ix=None,rola=1.):
    """a peca se parte nas pedras de que e feita, que caem e ficam no chao. x = segundos desde a quebra (antes de 0, inteira)"""
    if x<=0: return q
    c=q[0].mean(1);ix=pedras_de(q) if ix is None else ix;n=ix.max()+1;r=np.random.default_rng(seed+1);T=q[0].copy();ct=np.bincount(ix,minlength=n);cen=np.stack([np.bincount(ix,c[:,a],n)/ct for a in range(3)],1);base=cen.mean(0);alt=max(1.,cen[:,1].max()-chao_);tam=np.array([np.abs(c[ix==i]-cen[i]).mean() for i in range(n)])
    for i in range(n):
        m=ix==i;d=cen[i]-base;h=max(0,cen[i][1]-chao_);at=.22*(1-min(1,h/alt))*r.uniform(.4,1.2);y=max(0,x-at);v=V(d[0]*.45+r.uniform(-2.4,2.4),r.uniform(0,3.2),d[2]*.45+r.uniform(-2.4,2.4))*forca+V(*rumo_);re=chao_+tam[i]*.9;yy=cen[i][1]+v[1]*y-.5*g*y*y;tq=(v[1]+math.sqrt(max(0,v[1]**2+2*g*max(0,cen[i][1]-re))))/g;z=min(y,tq);p=cen[i]+V(v[0]*z,0,v[2]*z);p[1]=max(re,yy) if cen[i][1]>re else cen[i][1];T[m]=(T[m]-cen[i])@eul(*(r.uniform(-150,150,3)*z*rola)).T+p
    return T,q[1],q[2]
# ---- a garota: sempre coberta pelo veu, so a mao aparece
VEU='#e9dfcd'
def _anel(P_,d,rx,ry,t,k,ns=14,seed=0,dob=.06):
    """um anel do tecido em volta de P_, com dobras; d = direcao do corpo"""
    d=d/np.linalg.norm(d);z=V(0,0,1);x=np.cross(d,z);x/=np.linalg.norm(x);return [P_+(z*rx*math.sin(a)+x*-ry*math.cos(a))*(1+dob*math.sin(a*5+seed)*(1-.6*(k<.25))) for a in(2*math.pi*(i+.5)/ns for i in range(ns))]
def garota(t,senta=0.,vento=.15,braco=None,olha=0,solto=1.,dobra=0.,pose='solta',cai=2.3,larg=1.9,levanta=0.):
    """a garota deitada (senta 0) ou sentada (1), na origem: cabeca em -x, pes em +x, costas em y=0. cai: quanto o veu pende dos lados; larg: metade da
    largura em que ele comeca a pender (a pedra ou o colo). braco=(punho, direcao dos dedos, palma) mostra o antebraco e a mao. dobra: corpo caido nos dois lados
    (no colo). levanta 0..1: o vento levanta a barra do lado +z. olha: giro da cabeca. Devolve malha e onde fica o punho"""
    m=M();c=srgb(VEU);r=np.random.default_rng(2);y0=.95;an=math.radians(86*sm(senta));H0=V(.2,y0,0);d=V(-math.cos(an),math.sin(an),0);cv=lambda x:-dobra*(max(0,abs(x)-1.)**1.6)*.16
    k0=1-sm(senta);enc=mix(.70,1,min(1,max(0,senta)/.22));st=((0.,2.35,1.75),(.8,2.22,1.55),(1.6,2.12,1.38),(2.25,2.05,1.25),(2.7,1.92,1.16),(3.05,1.66,1.10),(3.45,1.36,1.08),(3.95,1.10,1.04),(4.4,.88,.90),(4.72,.54,.56),(4.86,.04,.04));A=[]
    for i,(l,rx,ry) in enumerate(st):
        p=H0+d*l+V(0,cv(-l)*(1-sm(senta)),0);p=p+V(0,0,.03*math.sin(t*1.3)*l/5);a=_anel(p,d,rx*enc*mix(1,.72,k0),ry*enc,t,l/5,seed=i*.35)
        if l>2.6 and olha: Q=lambda v:p+(lambda w:d*(w@d)+(w-d*(w@d))*math.cos(math.radians(olha*min(1,(l-2.6)/1.3)))+np.cross(d,w)*math.sin(math.radians(olha*min(1,(l-2.6)/1.3))))(v-p);a=[Q(v) for v in a]
        A.append(a)
    for i in range(len(A)-1):
        for j in range(14): m.quad(A[i][j],A[i][(j+1)%14],A[i+1][(j+1)%14],A[i+1][j],c*(.93+.09*math.sin(j*2.2+i*.4)),'x',v=.035)
    # rosto marcado no tecido: nariz
    f=np.cross(V(0,0,1),d)*-1;f=f*math.copysign(1,f@V(math.sin(an)+.01,math.cos(an),0));b_=H0+d*3.95+V(0,cv(-4)*(1-sm(senta)),0);w=lambda v:(d*(v@d)+(v-d*(v@d))*math.cos(math.radians(olha))+np.cross(d,v)*math.sin(math.radians(olha)));spike(m,b_+w(f*.86+d*.26),b_+w(f*1.30-d*.12),.30,'x',c*1.02,5,.8)
    for a_ in (2*math.pi*i/11 for i in range(11)):   # coroa de folhas: marca a cabeca por cima do pano
        z=V(0,0,1);x_=np.cross(d,z);x_/=np.linalg.norm(x_);n=w(z*math.sin(a_)-x_*math.cos(a_));g=w(z*math.cos(a_)+x_*math.sin(a_));o_=H0+d*4.32+V(0,cv(-4.3)*k0,0)+n*(.96*(1-.05*k0));spike(m,o_-g*.12,o_+g*.62+d*.16+n*.06,.17,'x',srgb(('#6f8a4a','#8aa35a')[int(a_*9)%2]),4,.5)
        if int(a_*7)%3==0: elipsoide(m,o_+n*.10+d*.10,(.15,.15,.15),'x',srgb('#f6e3b0'),3,5)
    if senta>.35:   # os bracos cobertos vao ate os joelhos
        k=min(1,(senta-.35)/.3)
        for s_ in(-1,1):
            if braco and s_>0: continue
            a0=H0+d*2.45+V(.15,0,s_*1.35);b0=mix(a0,V(1.15,2.35,s_*1.55),k);c0=mix(b0,V(2.0,3.25,s_*.45),k)
            for A0,B0,r0,r1 in((a0,b0,.72,.62),(b0,c0,.62,.44)): e=B0-A0;lathe(m,[(-.2,r0),(np.linalg.norm(e)+.12,r1)],'x',c*.97,A0,align(V(0,1,0),e),seg=8)
    # pernas e barras do veu, em grade
    nx,nz=13,13;xs=np.linspace(-.2,4.75,nx);hp=lambda x:np.interp(x,(-.2,.8,1.7,2.6,3.5,4.1,4.45,4.75),(1.9,1.78,1.72,1.5,1.18,1.55,1.35,.15))+1.5*(1-k0)*max(0,1-abs(x-2.1)/1.9)
    def grade(xa,h_,lado=(-1,1),wb=1.3):
        g=[]
        for a,x in enumerate(xa):
            l=[]
            for b in range(nz):
                u=b/(nz-1)*2-1;s_=math.copysign(1,u);q=abs(u)*(larg+cai*solto);H_=h_(x);cb=min(q,wb);y=H_*math.sqrt(max(0,1-(cb/wb)**2*.97)) if q<wb else .12
                if q<=larg: z=q;yy=y
                else: e=q-larg;z=larg+.10+.10*math.sin(x*3.1+s_);yy=.12-e;on=vento*(e/cai)*math.sin(t*3.6+x*1.3+s_);z+=.55*on+.10*e*math.sin(x*4.3);yy+=.25*abs(on)
                if s_>0 and levanta>0 and q>larg: k=levanta*(e/cai);z+=2.3*k*(1+.12*math.sin(t*5+x*2));yy+=2.5*k*(1+.15*math.sin(t*4.3+x*1.7))*(.6+.4*math.sin(x*1.1+t))
                l.append(V(x,yy+cv(x),s_*z))
            g.append(l)
        for a in range(len(xa)-1):
            for b in range(nz-1): m.quad(g[a][b],g[a+1][b],g[a+1][b+1],g[a][b+1],c*(.94+.09*math.sin(a*1.9+b*.7)),'x',v=.035)
    grade(xs,hp)
    if k0>.02:   # enquanto deitada, o veu tambem cobre os lados do tronco
        so=solto;solto=so*k0;grade(np.linspace(-5.2,0,11),lambda x:np.interp(-x,(0,.8,1.6,2.35,2.85,3.15,3.55,4.15,4.75,5.15,5.2),(1.9,1.8,1.92,1.90,1.62,1.45,1.95,2.12,1.9,1.3,.1))*(.35+.65*k0),wb=1.5)
    q=static(m);pu=None
    if braco: a_,pu=antebraco(*braco,pose=pose,t=t);q=join(q,a_)
    return q,pu
PELE='#e8b894'
def antebraco(punho,dedo,palma_,pose='solta',t=0,comp=2.,s=.92,vem=None):
    """o antebraco e a mao dela. punho, para onde apontam os dedos e para onde olha a palma; vem: de onde o braco sai"""
    p=V(*punho);T,_=mao(1,dedos(pose,t,0));tom=np.ones(len(T));tom[12:108]=np.repeat((1.,.84,1.,.84),24)*np.tile(np.repeat((1.,.90),12),4);tom=np.r_[tom[:120],tom[132:]];T=np.r_[T[:120],T[132:]];B=base_mao(1);c=V(1.12,6.3,0)+rot('z',13)@V(0,-2.46,0);f=V(*dedo);f/=np.linalg.norm(f);n=V(*palma_);n-=f*(n@f);n/=np.linalg.norm(n);R=np.stack([f,n,np.cross(n,f)],1)@B.T;cc=srgb(PELE)*np.random.default_rng(1).uniform(.95,1.05,(len(T),1))*tom[:,None];h=((T-c)*s@R.T+p+f*.34*s,cc,np.zeros(len(T)))
    v=(-f if vem is None else (lambda e:e/np.linalg.norm(e))(V(*vem)-p));m=M();lathe(m,[(-.05,.29*s),(.6,.33*s),(comp,.44*s)],'x',srgb(PELE),p,align(V(0,1,0),v),seg=8);lathe(m,[(comp*.78,.52*s),(comp*1.05,.72*s)],'x',srgb(VEU)*.92,p,align(V(0,1,0),v),seg=8,cap=(0,0));return join(h,static(m)),p
# ---- lugares
def _mesa_pedra(m,x,z,r,h,y0,c,seed):
    """montanha de topo reto, ao longe"""
    q=np.random.default_rng(seed);R=[1.,.93,.90,.80,.55];H_=[0,.35,.72,.97,1.0];a0=q.uniform(0,6);j=[[1+q.uniform(-.10,.10) for _ in range(9)] for _ in R]
    for k in range(4):
        for i in range(9):
            f=lambda k,i:V(x+r*R[k]*j[k][i%9]*math.sin(a0+2*math.pi*i/9),y0+h*H_[k],z+r*R[k]*j[k][i%9]*math.cos(a0+2*math.pi*i/9));m.quad(f(k,i),f(k,i+1),f(k+1,i+1),f(k+1,i),srgb(c)*q.uniform(.86,1.12),'x',v=.04)
    for i in range(9): m.tri(f(4,i),f(4,i+1),V(x,y0+h,z),srgb(MUSGO)*.8*q.uniform(.9,1.1),'x')
@unico
def horizonte(y0=0,cor='#6d5a50',perto=150.):
    m=M();r=np.random.default_rng(12)
    for i in range(17): a=2*math.pi*i/17+r.uniform(-.1,.1);R=perto*r.uniform(1.,1.9);_mesa_pedra(m,R*math.sin(a),R*math.cos(a),r.uniform(22,46),r.uniform(34,92)-y0*.75,y0,cor,i)
    return static(m)
@unico
def campo(cor='#77703f'):
    """campo aberto do gigante: capim, pedras e pedacos de ruina"""
    m=ground(cor,170,56,51,.24,26);r=don.rng
    for i in range(150): a=r.uniform(0,6.28);R=6+58*r.random()**.8;tufo(m,(R*math.sin(a),-.35,R*math.cos(a)),r.uniform(.8,2.1),'x',(MUSGO,MUSGO2,'#a08c48')[i%3],4)
    for i in range(26): a=r.uniform(0,6.28);R=r.uniform(26,80);rocha(m,(R*math.sin(a),-.4,R*math.cos(a)),V(1,.8,1)*r.uniform(.8,3.2),'x',PEDRA2,n=4,ns=7)
    for x,z,h in((-31,-20,13),(-38,-6,8),(34,-28,15),(40,-10,6),(-24,-46,18),(26,-52,12)): pillar(m,(x,-.6,z),h,1.7,RUINA,r.uniform(-6,6))
    return join(static(m),horizonte())
TR=8.   # comprimento de um tramo da ponte
@unico
def _tramo(pilar=False):
    r=don.rng;m=M();c=srgb('#97866f')
    for i in range(3):
        for k in range(3): box(m,(-2.5+2.5*i,-.35+r.uniform(-.03,.03),(k+.5)*TR/3),(2.44,.7,TR/3-.06),'x',c*r.uniform(.84,1.12))
    box(m,(0,-1.5,TR/2),(6.6,1.7,TR-.05),'x',c*.72)
    for s in(-1,1):
        for k in range(2): h=r.uniform(.9,1.5);box(m,(s*3.95,h/2-.2,(k+.5)*TR/2),(.7,h+.4,TR/2-.35),'x',c*r.uniform(.9,1.15))
        if r.random()<.7: tufo(m,(s*3.4,0,r.uniform(1,7)),.9,'x',MUSGO2,4)
    if pilar:
        y=-2.2;w=3.0
        for k in range(9): box(m,(0,y-4.8,TR/2),(w*1.7,9.5,w),'x',c*r.uniform(.62,.76),tap=(.96,.96));y-=9.6;w*=1.05
        for s in(-1,1): m.quad(V(-2.6,-2.3,TR/2+s*TR*.5),V(2.6,-2.3,TR/2+s*TR*.5),V(2.4,-9,TR/2+s*1.5),V(-2.4,-9,TR/2+s*1.5),c*.62,'x')
    return static(m)
def ponte_longa(z0,z1,queda=None,x=0.):
    """ponte comprida e fina ao longo de z, piso em y=0, sobre um vale de 80 de fundo. queda(z) = segundos desde que aquele tramo cedeu (negativo: inteiro)"""
    L=[]
    for i in range(int(math.floor(z0/TR)),int(math.ceil(z1/TR))):
        k=queda((i+.5)*TR) if queda else -1
        if k>4.5: continue
        q=_tramo(i%4==0);q=(q[0]+V(x,0,i*TR),q[1],q[2]);L.append(desmonta(q,k,i&1023,.5,-200.,g=30.) if k>0 else q)
    return join(*L)
@unico
def vale_fundo():
    """o vale la embaixo, com rio seco e montanhas de topo reto"""
    g=static(ground('#6b6340',240,46,71,1.2,30));m=M();r=don.rng
    for i in range(60): x,z=r.uniform(-150,150),r.uniform(-150,150);rocha(m,(x,0,z),V(1,.7,1)*r.uniform(2,8),'x',PEDRA2,n=4,ns=7)
    for i in range(40): arvore(m,(r.uniform(-120,120),0,r.uniform(-120,120)),r.uniform(1.,2.),MUSGO,i)
    a=join(g,static(m));return join((a[0]+V(0,-80,0),a[1],a[2]),horizonte(-80.))
@unico
def deserto():
    m=M();n=60;ext=230;u=np.linspace(-1,1,n);xs=np.sign(u)*np.abs(u)**1.4*ext;r=np.random.default_rng(5);h=lambda x,z:(2.6*math.sin(x*.055+z*.021)+2.0*math.sin(z*.07-x*.03+1))*min(1,max(0,math.hypot(x,z)-9)/36);c=srgb('#c79a62')
    g=[[V(x,h(x,z)-.05+r.uniform(-.05,.05),z) for z in xs] for x in xs]
    for i in range(n-1):
        for k in range(n-1): m.quad(g[i][k],g[i+1][k],g[i+1][k+1],g[i][k+1],c,'x',v=.05)
    for x,z,a,l in((-24,-22,8,11),(-30,-14,-12,6),(33,-40,5,15),(41,-34,-9,8),(-46,-60,4,18)): pillar(m,(x,-1.,z),l,1.7,'#b79a74',a)
    for i in range(16): a=r.uniform(0,6.28);R=r.uniform(16,70);rocha(m,(R*math.sin(a),-.2,R*math.cos(a)),V(1,.6,1)*r.uniform(.6,2.4),'x','#a8875f',n=4,ns=7,musgo=2)
    return join(static(m),horizonte(-4.,'#a57c58',170.))
# ---- o salao das dezesseis estatuas
ALTAR=V(0,3.6,-31.)   # tampo da pedra
LUGAR=[(V((-1 if i%2 else 1)*11.4,0,20.-7.2*(i//2)),90 if i%2 else -90) for i in range(16)]   # da porta para o altar
@unico
def salao():
    r=don.rng;m=M();c=srgb('#77706e')
    for k in range(-14,13):
        for i in range(-5,6): box(m,(i*3.1,-.25+r.uniform(-.02,.02),k*3.1),(3.02,.5,3.02),'x',c*r.uniform(.74,1.0))
    for s in(-1,1):
        for k in range(9):   # colunas grossas entre as estatuas
            z=23.6-7.2*k;x=s*13.8;box(m,(x,1.,z),(3.2,2.,2.6),'x',c*.95);box(m,(x,16,z),(2.3,30,1.9),'x',c*r.uniform(.82,.98),tap=(.92,.92));box(m,(x,2.4,z),(2.8,.9,2.3),'x',c*1.1);box(m,(x-s*.3,30.4,z),(3.6,1.6,2.8),'x',c*1.05)
        for k in range(8):
            for y in range(7): box(m,(s*17.6,2.3+4.6*y,20.-7.2*k),(1.2,4.5,7.1),'x',c*r.uniform(.46,.60))
        for k in range(9): box(m,(s*12.6,32.4,23.6-7.2*k+3.6),(5,2.4,7.1),'x',c*.7)
    for k in range(9): box(m,(0,32.6,23.6-7.2*k),(27,1.8,1.7),'x',c*.62)
    for i in range(-5,6):   # parede do fundo
        for y in range(8): box(m,(i*3.4,2.2+4.4*y,-40.5),(3.3,4.3,1.4),'x',c*r.uniform(.52,.70))
    for k,(w,h) in enumerate(((15,1.0),(12.6,1.0),(10.6,.6))): box(m,(0,.5+k*.95 if k<2 else 2.2,-31.),(w,h,9.5-1.7*k),'x',c*(.92+.06*k))
    box(m,(0,3.0,-31.),(12.0,1.2,4.6),'x',c*1.18,tap=(.96,.94));[box(m,(x,2.4,-28.9),(.9,.9,.5),'x',srgb('#b48a4a')*.8) for x in(-3.6,0,3.6)]
    return static(m)
@unico
def entrada():
    """a parede da frente com o vao da porta (olhando para -z): vao de 9 x 20 em z=28"""
    r=don.rng;m=M();c=srgb('#5f585a')
    for y in range(9):
        for i in range(-5,6):
            x=i*3.4;Y=2.+4.*y
            if abs(x)<5 and Y<20: continue
            box(m,(x,Y,28.),(3.34,3.94,1.8),'x',c*r.uniform(.8,1.1))
    for s in(-1,1): box(m,(s*5.4,10,27.6),(1.5,20.4,2.8),'x',c*1.25)
    box(m,(0,20.8,27.6),(12.6,1.8,2.8),'x',c*1.3);return static(m)
FEIXE=lambda x,z,r0,r1,y=40.: [(x-r0,y,z),(x+r0,y,z),(x+r1,0,z+.1),(x-r1,0,z+.1)]   # coluna de luz para tela(luz=...)
# ---- arco, chave e fechadura
def arco(p,R,puxa,t=0,flecha=True):
    """arco de madeira na mao: p = empunhadura, R leva +z para o alvo e +y para cima. puxa 0..1. Devolve malha e o ponto da corda"""
    m=M();c=srgb('#6b4229');P_=[]
    for i in range(9): a=(i/8-.5)*2;P_.append(V(0,2.7*math.sin(a*1.15)/math.sin(1.15)*(1-.05*puxa),-.95*(1+.55*puxa)*abs(a)**1.9+.35*(abs(a)>.95)))
    for i in range(8): d=P_[i+1]-P_[i];w=.17-.09*abs((i-3.5)/4);lathe(m,[(-.04,w),(np.linalg.norm(d)+.04,w)],'x',c if i not in(3,4) else srgb('#8a1a1c'),P_[i],align(V(0,1,0),d),seg=6)
    n=V(0,0,-1.05-1.75*puxa);cd=srgb('#e8dcc0')
    for a in(P_[0],P_[8]): d=n-a;box(m,(a+n)/2,(.05,np.linalg.norm(d),.05),'x',cd,align(V(0,1,0),d))
    if flecha: L_=flecha_();m.t+=[list(v+n) for v in L_[0]];m.c+=list(L_[1]);m.j+=['x']*len(L_[1]);m.e+=[0]*len(L_[1])
    q=static(m);return (q[0]@R.T+V(*p),q[1],q[2]),R@n+V(*p)
@unico
def flecha_():
    m=M();lathe(m,[(0,.045),(3.6,.045)],'x',srgb('#c9a46a'),(0,0,0),rot('x',90),seg=5);spike(m,(0,0,3.5),(0,0,4.1),.15,'x',srgb('#c9d0d8'),4,.6)
    for a in range(3): R=rot('z',a*120);m.quad(R@V(0,.03,.1),R@V(0,.30,-.05),R@V(0,.26,.55),R@V(0,.03,.75),srgb('#c5262a'),'x')
    return static(m)
@unico
def fechadura_():
    """cadeado: corpo e arco separados, com 1.0 de altura no corpo, virado para +z"""
    m=M();ou=srgb('#b98a3c');box(m,(0,0,0),(1.25,1.0,.5),'x',ou,tap=(1.04,1));box(m,(0,0,.27),(1.05,.8,.06),'x',ou*.72);lathe(m,[(0,.17),(.06,.17)],'x',srgb('#120d0c'),(0,.12,.29),rot('x',90),seg=9);box(m,(0,-.13,.32),(.12,.34,.05),'x',srgb('#120d0c'));a=static(m)
    m=M();P_=[V(-.40,.40,0),V(-.40,.85,0),V(-.24,1.12,0),V(0,1.2,0),V(.24,1.12,0),V(.40,.85,0),V(.40,.40,0)]
    for i in range(6): d=P_[i+1]-P_[i];lathe(m,[(-.03,.10),(np.linalg.norm(d)+.03,.10)],'x',srgb('#8f8a92'),P_[i],align(V(0,1,0),d),seg=6)
    return a,static(m)
def cadeado(o,yaw=0,s=1.,ab=0.):
    """ab 0 fechado, 1 aberto (o arco sobe e gira)"""
    a,b=fechadura_();k=min(1,max(0,ab));pv=V(.40,0,0);b=((b[0]-pv)@rot('y',-125*k).T+pv+V(0,.42*min(1,k*2.5),0),b[1],b[2]);return put(join(a,b),o,yaw,s)
EM_PE=np.array([[0,0,-1],[-1,0,0],[0,1,0]],float)   # leva a chave em pe para deitada, ao longo de -z
@unico
def chave():
    """chave antiga: a argola em cima, os dentes na ponta virados para baixo, ao longo de -z. chave_ouro() em pistas.py e a mesma, em pe"""
    m=M();c=srgb('#e0a63c')
    for i in range(12): a,b=[V(.42*math.cos(q),.86+.42*math.sin(q),0) for q in(2*math.pi*i/12,2*math.pi*(i+1)/12)];d=b-a;box(m,(a+b)/2,(.15,np.linalg.norm(d)+.05,.17),'x',c,align(V(0,1,0),d))
    for a in(90,210,330): lathe(m,[(-.10,.12),(.10,.12)],'x',c*1.2,(.44*math.cos(math.radians(a)),.86+.44*math.sin(math.radians(a)),0),rot('x',90),seg=7)
    lathe(m,[(-1.30,.11),(.45,.12)],'x',c,seg=8);[lathe(m,[(y-.06,.19),(y+.06,.19)],'x',c*1.15,seg=8) for y in(.28,.06)]
    for y,l in((-1.12,.52),(-.84,.36),(-.56,.52)): box(m,(l/2+.05,y,0),(l,.17,.14),'x',c)
    return put(static(m),(0,0,-.585),0,1.319,EM_PE)
# ---- a espada dele numa mao so, a janela da TV e o brilho de lamina
@unico
def _lamina():
    if 'b' not in don._c: posed(idle(0))
    T,C,Jn,E=don._c['b'];i=Jn=='sword';p=(T[i]-don.OW)@don.RW;return np.stack([-p[...,0],2.8-p[...,1],p[...,2]],-1),C[i],E[i]
def cabo(n,eixo,dedo):
    """pulso= para a mao n segurar um cabo com a ponta para eixo; dedo: para onde vao os dedos"""
    a=V(*eixo);a/=np.linalg.norm(a);f=V(*dedo);f-=a*(f@a);f/=np.linalg.norm(f);return tuple(f),tuple(np.cross(f,a)*(1 if n=='L' else -1))
def espada_na_mao(W,n='R',giro=0):
    """a espada dele presa numa mao. Usar com sem=('sword',), maos={n:'punho'} e pulso={n:cabo(n,eixo,dedo)}. Devolve malha e a ponta"""
    c,B=palma(W,n,.17,.12,0);R=align(V(0,1,0),B[:,2])@rot('y',giro);q=_lamina();T=q[0]@R.T+c;return (T,q[1],q[2]),R@V(0,q[0][...,1].max(),0)+c
def brilhinho(p,k,eye,s=1.,cor='#fff3d0',giro=20):
    """estrela de quatro pontas virada para a camera"""
    if k<=.02: return None
    f,r,up=eixos(eye,p);m=M();c=srgb(cor)
    for i in range(4):
        a=math.radians(giro+90*i);d=r*math.cos(a)+up*math.sin(a);n=r*-math.sin(a)+up*math.cos(a);L=s*k*(1.5 if i%2 else 1.);m.tri(p-n*.10*s*k,p+d*L,p+n*.10*s*k,c,'x')
    q=static(m);q[2][:]=3.;return q
def quadro_tv(f,w,h,nx=120,ny=80):
    """o que passa na TV: desenha f() (que devolve tela(...)) em nx x ny pontos e vira um mosaico de quadradinhos acesos, de w x h, centrado na origem e virado para +z"""
    v=pecas.W,pecas.H,pecas.SS;pecas.W,pecas.H,pecas.SS=nx*2,ny*2,1.
    try: im=cv2.resize(np.asarray(f(),np.float32),(nx,ny),interpolation=cv2.INTER_AREA)/255.
    finally: pecas.W,pecas.H,pecas.SS=v
    x=np.linspace(-w/2,w/2,nx+1);y=np.linspace(h/2,-h/2,ny+1);X,Y=np.meshgrid(x,y);P=np.stack([X,Y,X*0],-1);a,b,c,d=P[:-1,:-1],P[:-1,1:],P[1:,1:],P[1:,:-1];T=np.stack([np.stack([a,b,c],2),np.stack([a,c,d],2)],2).reshape(-1,3,3);C=np.repeat((im**2.2).reshape(-1,3),2,0);return T,C,np.full(len(T),1.)
# ---- a redea enrolada no pulso, a mesa das fechaduras e a beira do abismo
def redea_pulso(W,n='L',k=1.,t=0,solta=1.4,w=.13):
    """tira de couro do cavalo em volta do pulso. k 0..1: quanto ja enrolou; solta: a ponta que fica pendurada"""
    if k<=.02: return None
    s=1 if n=='L' else -1;Rz=rot('z',s*13);A,b=W['fore'+n];P=[]
    for i in range(int(26*k)+2): q=i/26;a=q*2.6*2*math.pi;P.append(A@(V(s*1.12,6.3,0)+Rz@V(.40*math.cos(a),-1.98+.46*q,.42*math.sin(a)))+b)
    L=[tira(P,w)];e=P[-1];r=(e-(A@(V(s*1.12,6.3,0)+Rz@V(0,-1.8,0))+b));r/=np.linalg.norm(r)
    if solta>0: L.append(tira([e+r*.10*min(1,i)+V(.10*math.sin(t*2.6-i*.7)*i/3,-solta*i/6,.05*i) for i in range(7)],w))
    return join(*L)
@unico
def penhasco():
    """a outra margem: borda de pedra em z=0, chao em y=0 para +z, com um portal em ruina"""
    r=don.rng;m=M();c=srgb('#8d8074')
    for i in range(-5,6):
        for k in range(9): box(m,(i*4.+r.uniform(-.1,.1),-.6+r.uniform(-.05,.05)*(k>0),2+k*4.),(3.96,1.2,3.96),'x',c*r.uniform(.82,1.08))
        for y in range(9): box(m,(i*4.+r.uniform(-.3,.3),-4.6-7.*y,3.2+r.uniform(-.5,.5)+.35*y),(4.1,7.2,6.),'x',c*r.uniform(.56,.78))
    for i in range(46): x,z=r.uniform(-20,20),r.uniform(.4,34);tufo(m,(x,-.05,z),r.uniform(.5,1.4),'x',(MUSGO,MUSGO2)[i%2],4)
    for s in(-1,1): pillar(m,(s*7.5,0,26),17 if s>0 else 11,1.7,RUINA,s*2)
    for i in range(9): x,z=r.uniform(-18,18),r.uniform(8,34);rocha(m,(x,-.2,z),V(1,.8,1)*r.uniform(.6,2.),'x',PEDRA2,n=4,ns=7)
    return static(m)
@unico
def saleta():
    """sala de pedra com parede lisa no fundo (z=-11), boa para receber sombra, e a mesa com tres degraus"""
    r=don.rng;m=M();c=srgb('#8a6f5c')
    for i in range(-4,5):
        for y in range(7): box(m,(i*4.4+(2.2 if y%2 else 0),1.8+3.7*y,-11.6),(4.34,3.64,1.),'x',c*r.uniform(.84,1.02))
        for k in range(7): box(m,(i*4.4,-.3,-10+k*4.4),(4.34,.6,4.34),'x',c*r.uniform(.46,.60))
    t=srgb('#5d3a25');box(m,(0,3.55,2.6),(9.6,.5,4.6),'x',t);[box(m,(x,1.7,z),(.6,3.4,.6),'x',t*.7) for x in(-4.3,4.3) for z in(.8,4.4)]
    for k in(1,2): box(m,(0,3.8+.42*k,3.35-1.15*k),(8.8,.44,1.3 if k==2 else 2.4),'x',t*(1.05+.1*k))
    return static(m)
# ---- o robo dos anos 80 (criacao nossa, do video da FromSoftware): caixote com pernas, canhao num braco e uma pinca no outro
from povo import mats,reach as _reach
@unico
def _robo():
    m=M();a,b,d,am,ve=[srgb(c) for c in('#5f7a74','#8aa39a','#2c3438','#d8a03a','#a8402e')]
    box(m,(0,5.9,0),(3.6,2.6,2.7),'spine',a,tap=(1.12,1.05));box(m,(0,6.1,1.45),(2.5,1.5,.4),'spine',b);[box(m,(-.9+.6*i,5.05,1.44),(.36,.3,.3),'spine',d) for i in range(4)];box(m,(0,7.3,0),(3.0,.3,2.2),'spine',d);[lathe(m,[(0,.32),(1.5,.28)],'spine',d,(s*.9,6.6,-1.5),rot('x',-14),seg=8) for s in(-1,1)]
    box(m,(0,8.15,.15),(2.1,1.5,1.9),'head',b,tap=(.86,.9));box(m,(0,8.2,1.10),(1.9,.62,.2),'head',d);box(m,(.62,9.3,-.2),(.12,1.1,.12),'head',d);box(m,(0,7.55,1.08),(1.2,.24,.2),'head',am)
    box(m,(0,4.35,0),(2.7,.9,2.0),'hips',d);box(m,(0,4.2,1.02),(1.0,.8,.2),'hips',am)
    for s,N in((-1,'R'),(1,'L')):
        x=s*.62;k=s*.68;lathe(m,[(-.75,.62),(.75,.62)],'thigh'+N,d,(s*1.05,4.2,0),rot('z',90),seg=10);box(m,(x+s*.42,3.35,0),(1.05,1.9,1.2),'thigh'+N,a);lathe(m,[(-.62,.5),(.62,.5)],'shin'+N,d,(k+s*.4,2.55,0),rot('z',90),seg=10);box(m,(k+s*.42,1.5,.05),(1.35,2.0,1.5),'shin'+N,b,tap=(.82,.8));box(m,(k+s*.42,2.5,.72),(.9,.7,.4),'shin'+N,am);box(m,(k+s*.42,.32,.35),(1.7,.64,2.6),'foot'+N,a,tap=(.8,.72))
        Rz=rot('z',s*13);S=V(s*1.12,6.3,0);at=lambda q:S+Rz@V(s*.95,-q,0);lathe(m,[(-.7,1.0),(.7,1.0)],'arm'+N,ve if s<0 else am,at(-.25),rot('z',90),seg=10);box(m,at(.75),(.9,1.4,.95),'arm'+N,d,Rz)
        if s<0: lathe(m,[(-2.6,.62),(-2.3,.72),(-.6,.72),(.35,.55)],'fore'+N,a,at(1.16),Rz,seg=9,cols=[d,b,a]);lathe(m,[(-2.62,.40),(-2.3,.36)],'fore'+N,srgb('#0c0e10'),at(1.16),Rz,seg=9)
        else: box(m,at(1.9),(1.1,1.5,1.1),'fore'+N,b,Rz);[box(m,at(3.0)+V(0,0,q*.42),(.5,1.1,.26),'fore'+N,d,Rz@rot('x',-q*14)) for q in(-1,1)]
    T,C,E=static(m);n=len(T);l=M();box(l,(0,8.2,1.22),(1.6,.34,.08),'head',srgb('#ffd23a'));box(l,(0,6.1,1.68),(.7,.7,.1),'spine',srgb('#4affc0'));t_,c_,_=static(l);return np.concatenate([T,t_]),np.concatenate([C,c_]),np.concatenate([E,np.full(len(t_),1.)]),np.array(m.j+l.j)
def robo(pose,o=(0,0,0),yaw=0,s=2.,luz=1.,hand=None):
    """robo quadrado dos anos 80, nas poses do Donecker (walk, idle...). canhao na direita. luz: brilho dos olhos. Devolve malha e dict(W, g)"""
    T,C,E,Jn=_robo();W=mats(pose,(0,0,0),0);o_=np.empty_like(T);R=rot('y',yaw)
    for h in(() if not hand else (hand,) if isinstance(hand[0],str) else hand): _reach(W,h[0],W['spine'][0]@V(*h[1])+W['spine'][1])
    for j in W:
        i=Jn==j
        if i.any(): o_[i]=T[i]@W[j][0].T+W[j][1]
    g=lambda p:np.asarray(p,float)@R.T*s+V(*o);return (g(o_),np.where(E[:,None]>0,C*max(.05,luz),C),E*2.*luz),{'W':W,'g':g}
