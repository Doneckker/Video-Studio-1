"""Pecas de pegadinha: a bota que anda sozinha, a mao de luva, o brilho que serve de isca, o buraco, as placas de madeira.
Feitas para o Patches (dark-souls-patches), mas servem para qualquer golpe de comedia. Fotos em catalogo.png."""
from pecas import *
from pecas import _em
import don
from don import mao,dedos,rot,eul,align
from duelo import letras
V=lambda *q:np.array(q,float)
COURO,SOLA,FORRO,LINHA='#7d4d2b','#2b1d17','#b88f5c','#f0e2bd'
# ---- a bota. Um personagem: nao tem rosto, entao quem fala e o corpo (cano, ponta e amassado)
_PERFIL=[(.44,2.04,0,.20,.15),(.47,1.88,0,.46,.31),(.52,1.45,0,.64,.41),(.58,.92,4,.60,.50),(.76,.48,22,.54,.62),(.98,.20,46,.53,.74),(1.26,.03,72,.53,.66),(1.70,-.03,90,.52,.58),(2.35,-.03,90,.60,.65),(3.12,-.03,90,.70,.75)]   # aneis da ponta ao cano: y, z, giro, meia largura, meia altura
def _remendo(m,o,R,w,h,cor):
    """retalho costurado, com os pontos em volta"""
    c=srgb(cor);l=srgb(LINHA);box(m,o,(w,h,.07),'x',c,R)
    for s in(-1,1):
        for i in range(3):
            a=(i-1)*.62;box(m,V(*o)+R@V(a*w*.5,s*h*.5,.045),(.05,.17,.035),'x',l,R@rot('z',12*s));box(m,V(*o)+R@V(s*w*.5,a*h*.5,.045),(.17,.05,.035),'x',l,R@rot('z',-10*s))
def _calcanhar(m,c,w=1.):
    """fecha o calcanhar da bota: o couro desce reto do cano ate a sola. Sem isto a curva do pe acaba antes e a sola sobra atras"""
    NV=[(.165,.505,-.655,.96),(.42,.555,-.690,.90),(.78,.575,-.675,.96),(1.10,.560,-.630,1.0),(1.34,.500,-.535,1.0)];n=12;A=[-122+244*i/n for i in range(n+1)];zc=.30
    G=[[V(rx*w*math.sin(math.radians(a)),y,zc-(zc-zb)*(math.cos(math.radians(a)) if abs(a)<90 else .55*math.cos(math.radians(a)))) for a in A] for y,rx,zb,_ in NV]
    for k in range(len(G)-1): [m.quad(G[k][i+1],G[k][i],G[k+1][i],G[k+1][i+1],c*NV[k][3]*(1.04 if i%2 else .97),'x',v=.03) for i in range(n)]
@unico
def _bota():
    m=M();r=don.rng;c=srgb(COURO);n=14;G_=[]
    for y,z,ph,w,h in _PERFIL:
        q=math.radians(ph);G_.append([V(w*math.sin(a),max(.17,y+h*math.cos(a)*math.cos(q)),z+h*math.cos(a)*math.sin(q)) for a in(2*math.pi*i/n for i in range(n))])
    tom=(1.75,1.55,1.18,.95,.80,.74,.90,1.05,1.0)
    for k in range(len(G_)-1):
        for i in range(n): m.quad(G_[k][i],G_[k][(i+1)%n],G_[k+1][(i+1)%n],G_[k+1][i],c*tom[k]*r.uniform(.86,1.14),'x',v=.05)
    pt=V(0,.42,2.10);[m.tri(pt,G_[0][(i+1)%n],G_[0][i],c*1.8,'x') for i in range(n)]
    # a dobra do cano, com o forro para fora e a barra gasta
    an=lambda y,k,j=0:[V(k*.72*math.sin(a),y+(j*(.10 if i%2 else -.12)),-.03+k*.77*math.cos(a)) for i,a in enumerate(2*math.pi*i/n for i in range(n))];R0,R1,R2,R3,R4=an(3.12,.98),an(3.36,1.06),an(3.28,1.17),an(2.60,1.30,1),an(2.45,.80)
    for a,b,k in((R0,R1,.9),(R1,R2,1.25),(R2,R3,1.05)): [m.quad(a[i],a[(i+1)%n],b[(i+1)%n],b[i],srgb(FORRO)*k*r.uniform(.85,1.12),'x',v=.05) for i in range(n)]
    for i in range(n): m.quad(R1[i],R1[(i+1)%n],R4[(i+1)%n],R4[i],srgb('#3a2418'),'x');m.tri(V(0,2.45,-.03),R4[i],R4[(i+1)%n],srgb('#120a08'),'x');m.quad(R3[i],R3[(i+1)%n],an(2.7,1.0)[(i+1)%n],an(2.7,1.0)[i],c*.4,'x')
    # sola, salto e tachas
    so=srgb(SOLA);bo=[(0,2.16),(.34,2.02),(.62,1.62),(.68,1.18),(.58,.55),(.50,.10),(.54,-.35),(.40,-.66),(0,-.74)];P=[V(x,0,z) for x,z in bo]+[V(-x,0,z) for x,z in bo[-2:0:-1]]
    for i in range(len(P)): a,b=P[i],P[(i+1)%len(P)];m.quad(a,b,b+V(0,.19,0),a+V(0,.19,0),so*1.3,'x');m.tri(V(0,0,.8),b,a,so,'x');m.tri(V(0,.19,.8),a+V(0,.19,0),b+V(0,.19,0),so,'x')
    [box(m,(x,-.015,z),(.11,.05,.11),'x',srgb('#c9b48a')) for x,z in((0,1.85),(.32,1.5),(-.32,1.5),(.34,1.05),(-.34,1.05),(0,1.25),(.22,-.3),(-.22,-.3))]
    # correia com fivela
    lathe(m,[(1.36,.60),(1.62,.60)],'x',srgb('#3d2517'),(0,0,-.02),seg=14,sz=1.10,cap=(0,0));Rf=rot('y',38);o=Rf@V(0,1.49,.62);[box(m,o+Rf@V(x,y,.05),sz,'x',srgb('#d9a540'),Rf) for x,y,sz in((-.19,0,(.07,.42,.09)),(.19,0,(.07,.42,.09)),(0,.19,(.42,.07,.09)),(0,-.19,(.42,.07,.09)),(.04,0,(.30,.05,.07)))]
    # os remendos, um de cada lado e um no peito do pe: e daqui que vem o nome dele
    _remendo(m,(.60,2.10,.02),rot('y',90)@rot('z',9),.64,.62,'#d08a3c');_remendo(m,(-.59,2.02,.06),rot('y',-90)@rot('z',-12),.60,.68,'#a8402e');_remendo(m,(.10,.93,1.42),rot('x',-82)@rot('z',14),.56,.50,'#5f8272');_remendo(m,(-.52,.62,.78),rot('y',-88)@rot('x',-14),.44,.36,'#d08a3c')
    _calcanhar(m,c*.86)
    return static(m)
def _dobra(T,cano=0.,lado=0.,ponta=0.,amassa=0.):
    T=np.array(T,float)
    if ponta: k=np.clip((T[...,2]-.75)/.75,0,1)*np.clip((1.5-T[...,1])/.6,0,1);a=np.radians(ponta)*k;y,z=T[...,1]-.10,T[...,2]-.75;T[...,1]=.10+y*np.cos(a)+z*np.sin(a);T[...,2]=.75+z*np.cos(a)-y*np.sin(a)
    if cano or lado:
        q=np.clip((T[...,1]-.95)/1.9,0,1)*np.clip((1.25-T[...,2])/.5,0,1);n=4   # a dobra se espalha pelo cano, sem quina
        for i in range(n):
            y0=.95+.46*i;k=np.clip((T[...,1]-y0)/.5,0,1) if i==0 else np.clip(q*4-i+.6,0,1);a=np.radians(cano/n)*k;b=np.radians(-lado/n)*k;pz=.0
            y,z=T[...,1]-y0,T[...,2]-pz;y,z=y*np.cos(a)-z*np.sin(a),z*np.cos(a)+y*np.sin(a);x=T[...,0];x,y=x*np.cos(b)-y*np.sin(b),y*np.cos(b)+x*np.sin(b);T[...,0]=x;T[...,1]=y0+y;T[...,2]=pz+z
    if amassa: k=1-amassa;T=T*V(k**-.5,k,k**-.5)
    return T
def bota(o=(0,0,0),yaw=0,s=1.,R=None,cano=0.,lado=0.,ponta=0.,amassa=0.,pv=None,cor=None,malha=None):
    """a bota surrada, sozinha: salto na origem, ponta para +z, 3.4 de altura vezes s. Os gestos dela, em graus:
    cano: + dobra o cano para a frente (cumprimenta, ajoelha), - para tras (toma impulso). lado: + inclina para +x. ponta: levanta a ponta do pe
    amassa: -.3 estica .. .4 encolhe, sem mudar o volume. pv: ponto da bota que fica em o (padrao: o salto; (0,1.6,0) e o tornozelo, para girar no ar)"""
    T,C,E=malha or _bota()   # malha: outra bota com o mesmo encaixe (bota_patches() de pecas.py)
    T=_dobra(T,cano,lado,ponta,amassa)
    p=V(0,0,0) if pv is None else V(*pv);q=((T-p)*s)@(rot('y',yaw) if R is None else R).T+V(*o),C,E
    return tint(q,*cor) if cor else q
def pulinho(x,n=1.,alto=.9):
    """a bota anda aos pulinhos. x: pulos dados (2.4: no meio do terceiro). Devolve altura, amassa e cano para bota()"""
    f=x%1.;h=alto*4*f*(1-f)*n;return h,(.20*max(0,1-f/.16)+.20*max(0,(f-.84)/.16)-.10*math.sin(f*math.pi))*n,(14*math.cos(f*math.pi))*n
def boca_da_bota(o,yaw=0,s=1.,R=None,p=(0,3.1,-.03),**k):
    """ponto da bota (padrao: o meio da boca do cano) no mundo, com os mesmos gestos dados a bota(): para por algo dentro dela"""
    return V(*o)+(rot('y',yaw) if R is None else R)@(_dobra(V(*p)[None,None],**k)[0,0]*s)
# ---- a luva
def luva(o,t=0,pose='solta',s=3.,R=I,ancora='palma',comp=9.,lado=-1,cor='#6b4a30',manga='#3f4438',giro=None):
    """mao de luva de couro com manga remendada que sai do quadro (comp=0: so a luva, sem manga). Como em mao_terno(): sem girar, dedos para baixo e palma para -x*lado. o: onde fica a ancora ('palma', 'pinca', 'dedo' ou 'pulso')
    giro: graus a mais so no pulso (a mao abana e a manga fica)"""
    p=dedos(pose,t,.12);T,tp=mao(lado,p);Rz=rot('z',lado*13);c=V(lado*1.12,6.3,0)+Rz@V(0,-2.46,0);w0=c+Rz@V(0,.24,0);r=np.random.default_rng(1);cl=srgb(cor)
    if giro is not None: Rg=giro if isinstance(giro,np.ndarray) else rot('x',giro);T=(T-w0)@Rg.T+w0;tp=[((a-w0)@Rg.T+w0,b@Rg.T) for a,b in tp]
    p0={'pinca':(tp[3][0]+tp[4][0])/2,'dedo':tp[3][0],'pulso':w0}.get(ancora,c+Rz@V(-lado*.30,-.18,0));a=((T-p0)*s,np.tile(cl,(len(T),1))*(.85+.30*r.random((len(T),1))),np.zeros(len(T)));m=M();w=(w0-p0)*s
    lathe(m,[(-.10*s,.33*s),(.06*s,.37*s),(.62*s,.62*s),(.64*s,.55*s)],'x',cl*1.25,w,Rz,seg=10,sx=.86,cap=(1,0));lathe(m,[(.02*s,.375*s),(.13*s,.40*s)],'x',srgb('#d9a540'),w,Rz,seg=10,sx=.88,cap=(0,0))
    if not comp: q=join(a,static(m));return q[0]@np.asarray(R).T+V(*o),q[1],q[2]
    te=srgb(manga);lathe(m,[(.36*s,.40*s),(.60*s,.50*s),(1.5*s,.54*s),(comp*s*.5,.68*s),(comp*s,.84*s)],'x',te,w,Rz,seg=9,sx=.9,cap=(1,0))
    for k,(y,g,cc) in enumerate(((1.35,0,'#d08a3c'),(2.5,120,'#a8402e'),(2.2,-110,'#5f8272'))): Rk=Rz@rot('y',g);_remendo(m,w+Rk@V(0,y*s,.545*s),Rk,.44*s,.46*s,cc)
    q=join(a,static(m));return q[0]@np.asarray(R).T+V(*o),q[1],q[2]
def luva_em(p,dedos_,palma_,t=0,pose='aberta',s=2.5,ancora='palma',lado=-1,**k):
    """luva() pelo mundo: dedos_ = para onde apontam os dedos (a manga vai para o outro lado), palma_ = para onde olha a palma"""
    f=V(*dedos_);f/=np.linalg.norm(f);q=V(*palma_);q=q-f*(q@f);q/=np.linalg.norm(q);B=np.stack([f,q,np.cross(q,f)*lado],1);return luva(p,t,pose,s,B@don.base_mao(lado).T,ancora,lado=lado,**k)
def vem(t,vel=1.):
    """pose da luva fazendo 'vem, vem' com os dedos"""
    k=(.5-.5*math.cos(t*6.6*vel))**1.3;return ('aberta','segurar',k),k
# ---- o brilho da isca: sempre igual, com o mesmo sininho (3d/sininho)
def pisca(t,t0=0.): x=(t-t0)%1.25;return .42+.58*math.exp(-x*2.6)*min(1,x/.06)   # acende no sininho e vai baixando
def isca(p,t,eye,k=1.,s=1.,t0=0.,cor='#ffc24a'):
    """a luz dourada no fundo do buraco. Devolve (malha, luzes). t0: quando toca o sininho"""
    if k<.02: return None,[]
    a=pisca(t,t0)*k;p=V(*p);L=[]
    f,r,up=eixos(eye,p);m=M()
    for i in range(12): q0,q1=i*math.pi/6,(i+1)*math.pi/6;m.tri(p,p+.34*s*(.6+a)*(r*math.cos(q0)+up*math.sin(q0)),p+.34*s*(.6+a)*(r*math.cos(q1)+up*math.sin(q1)),srgb('#fff0c0'),'x')
    L.append(lum(static(m),2.6*(.4+a)));c=srgb(cor)
    for ln,w,g,e in((2.6,.13,0,2.6),(1.5,.11,45,2.0)):
        m=M()
        for i in range(4): b=math.radians(g+90*i+8*math.sin(t*1.7));d=r*math.cos(b)+up*math.sin(b);n=up*math.cos(b)-r*math.sin(b);l=ln*s*(.35+a)*(1.35 if i%2 else 1.);m.tri(p-n*w*s-f*.05*s,p+d*l-f*.05*s,p+n*w*s-f*.05*s,c,'x')
        L.append(lum(static(m),e*(.35+a)))
    L.append(motes(t,int(16*min(1,k))+1,p+V(0,1.6*s,0),(2.4*s,3.4*s,2.4*s),77,'#ffd06a',.07*s,1.3,2.8,.25))
    return join(*L),[(*(p-f*.9*s+up*.5*s),2.7*a,1.75*a,.62*a,6.2*s)]
# ---- o buraco
@unico
def chao_furado(r=4.2,cor='#5d5560',pedra='#6f6570',fundo=26.,ext=70.,seed=3,lajes=True,anel=1.):
    """chao com um buraco redondo de raio r no meio (origem) e o poco para baixo, ate y=-fundo"""
    g=np.random.default_rng(seed);m=M();n=36;Rs=[r,r*1.22,r*1.6,r*2.2,r*3.2,r*4.6,r*7,ext];c=srgb(cor);p=srgb(pedra)
    G_=[[V(q*math.sin(a),0 if k<2 else -.04+g.uniform(-.10,.10)*min(1,k/4),q*math.cos(a)) for a in(2*math.pi*(i+.5*(k%2))/n for i in range(n))] for k,q in enumerate(Rs)]
    for k in range(len(Rs)-1):
        for i in range(n): m.quad(G_[k][i],G_[k+1][i],G_[k+1][(i+1)%n],G_[k][(i+1)%n],c*g.uniform(.80,1.18),'x',v=.05)
    if anel:   # a borda de pedra, com falhas
        for i in range(18):
            a=2*math.pi*i/18+g.uniform(-.04,.04);h=.34*g.uniform(.7,1.5)*anel;box(m,((r+.34)*math.sin(a),h/2-.05,(r+.34)*math.cos(a)),(2*math.pi*r/18*.98,h,.95),'x',p*g.uniform(.85,1.25),rot('y',math.degrees(a)),(.92,.85))
    nb=22;y=0.;k=0   # a parede do poco
    while y>-fundo:
        h=g.uniform(1.2,1.9)
        for i in range(nb): a0,a1=2*math.pi*(i+.5*(k%2)+.02)/nb,2*math.pi*(i+.5*(k%2)+.98)/nb;q=r+g.uniform(-.10,.14);m.quad(V(q*math.sin(a0),y,q*math.cos(a0)),V(q*math.sin(a1),y,q*math.cos(a1)),V(q*math.sin(a1),y-h+.07,q*math.cos(a1)),V(q*math.sin(a0),y-h+.07,q*math.cos(a0)),p*g.uniform(.62,1.0),'x',v=.05)
        for i in range(nb): a0,a1=2*math.pi*i/nb,2*math.pi*(i+1)/nb;q=r+.2;m.quad(V(q*math.sin(a0),y,q*math.cos(a0)),V(q*math.sin(a1),y,q*math.cos(a1)),V(q*math.sin(a1),y-h,q*math.cos(a1)),V(q*math.sin(a0),y-h,q*math.cos(a0)),p*.25,'x')
        y-=h;k+=1
    for i in range(n): a0,a1=2*math.pi*i/n,2*math.pi*(i+1)/n;m.tri(V(0,-fundo,0),V(r*1.1*math.sin(a0),-fundo,r*1.1*math.cos(a0)),V(r*1.1*math.sin(a1),-fundo,r*1.1*math.cos(a1)),p*.45*g.uniform(.8,1.2),'x')
    return static(m)
# ---- madeira
def _tabua_m(m,o,w,h,c,R=I,e=.26):
    r=don.rng;n=max(1,round(h/.85))
    for i in range(n): box(m,V(*o)+R@V(r.uniform(-.05,.05),(i-(n-1)/2)*h/n,0),(w*r.uniform(.97,1.02),h/n*.96,e),'x',c*r.uniform(.85,1.15),R)
def _texto(txt,w,h,cor):
    q=letras(txt,h,.06,cor);l=np.ptp(q[0][...,0]);f=min(1.,w/l);return put(q,(0,-h*f/2,0),0,f)
@unico
def seta(txt='TESOURO',cor='#96663c',tinta='#f6e7c2',poste=5.2,w=5.0):
    """seta de madeira num poste, apontando para +x, com o pe do poste na origem"""
    m=M();c=srgb(cor);box(m,(0,poste/2,-.2),(.46,poste,.46),'x',c*.7,rot('z',1.5));y=poste-.7;_tabua_m(m,(0,y,.12),w,1.7,c);a=[V(w/2-.05,y-1.35,.25),V(w/2-.05,y+1.35,.25),V(w/2+1.7,y,.25)];b=[p-V(0,0,.26) for p in a];m.tri(*a,c*1.1,'x');m.tri(b[1],b[0],b[2],c*.6,'x');[m.quad(a[i],b[i],b[(i+1)%3],a[(i+1)%3],c*.8,'x') for i in range(3)]
    [box(m,(x,y+.5,.29),(.16,.16,.08),'x',srgb('#c9b48a')) for x in(-w/2+.3,w/2-.4)];rock(m,(.5,0,.3),.5,'#5f5862');return join(static(m),put(_texto(txt,w*.84,.98,tinta),(.05,y,.28)))
@unico
def placa_m(txt,w=6.0,h=1.8,cor='#8d5f38',tinta='#f8eac6',alto=1.15,corda=2.0,e=0.):
    """placa de madeira pendurada em duas cordas: a origem e o prego, a placa para baixo. txt aceita mais de uma linha, separada por \\n (aumentar h)"""
    m=M();c=srgb(cor);y=-corda-h/2;_tabua_m(m,(0,y,0),w,h,c,e=.30)
    for s in(-1,1): a=V(0,0,0);b=V(s*w*.40,-corda+.1,0);d=b-a;box(m,(a+b)/2,(.11,np.linalg.norm(d),.11),'x',srgb('#c9ae7c'),align(V(0,1,0),d));box(m,b+V(0,-.1,.05),(.2,.2,.36),'x',srgb('#c9ae7c'))
    ls=txt.split('\n');q=join(*[put(_texto(l,w*.88,alto,tinta),(0,y+((len(ls)-1)/2-i)*h/len(ls)*.88,.19)) for i,l in enumerate(ls)]);return join(static(m),lum(q,e) if e else q)
# ---- o carimbo da bota: o desenho dela de perfil, dentro de um circulo
_SILH=[(-.62,-.95),(.95,-.95),(1.0,-.70),(.78,-.50),(.30,-.36),(.10,-.10),(.10,.62),(.20,.66),(.20,.98),(-.72,.98),(-.72,.66),(-.62,.62)]
@unico
def selo_bota(cor='#c8281e',anel=True,e=0.):
    """tinta do carimbo, no plano xy, com raio 1.5 e centro na origem"""
    from lugares import orelha
    m=M();c=srgb(cor);P=[V(x*.86+.02,0,-y*.86) for x,y in _SILH]
    for t_ in orelha(P)[0]: m.tri(*[V(q[0],-q[2],0) for q in t_],c,'x')
    m.quad(V(-.53,-.98,0),V(-.20,-.98,0),V(-.20,-.80,0),V(-.53,-.80,0),c,'x')
    if anel:
        for i in range(28):
            a,b=2*math.pi*i/28,2*math.pi*(i+1)/28;f=lambda r_,q:V(r_*math.cos(q),r_*math.sin(q),0)
            for r0,r1 in((1.36,1.52),(1.22,1.27)): m.quad(f(r0,a),f(r1,a),f(r1,b),f(r0,b),c,'x')
    q=static(m);return lum(q,e) if e else q

# ---- a bandeirinha branca, presa num cabo; origem embaixo
def bandeirinha(t,h=3.2,s=1.,abana=1.):
    m=M();lathe(m,[(0,.07),(h,.05)],'x',srgb('#8a6a48'),seg=6);w,a,n=2.0,1.25,7;P=lambda i,y:V(.04+w*i/n,h-.08-y,.26*math.sin(t*7-i*1.1)*(i/n)**.7*abana);c=srgb('#f1ece0')
    for i in range(n):
        for k in(1,-1): q=[P(i,a),P(i+1,a),P(i+1,0),P(i,0)][::k];m.quad(*q,c*(1-.13*(i%2)),'x',v=.02)
    return put(static(m),(0,0,0),0,s)
# ---- o poco de pedra, com telhadinho, corda e balde
@unico
def poco_pedra(r=2.3,h=2.7):
    """boca do poco na origem, no chao; a corda desce no meio. O balde e balde()"""
    m=M();g=don.rng;c=srgb('#7c7674');n=13
    for k in range(4):
        for i in range(n): a=2*math.pi*(i+.5*(k%2))/n;box(m,((r+.28)*math.sin(a),h*(k+.5)/4,(r+.28)*math.cos(a)),(2*math.pi*(r+.28)/n*.96,h/4*.95,.72),'x',c*g.uniform(.72,1.12)*(1.18 if k==3 else 1),rot('y',math.degrees(a)))
    for i in range(18): a,b=2*math.pi*i/18,2*math.pi*(i+1)/18;q=r-.06;m.quad(V(q*math.sin(b),-1,q*math.cos(b)),V(q*math.sin(a),-1,q*math.cos(a)),V(q*math.sin(a),h-.1,q*math.cos(a)),V(q*math.sin(b),h-.1,q*math.cos(b)),c*.25,'x');m.tri(V(0,.4,0),V(q*math.sin(a),.4,q*math.cos(a)),V(q*math.sin(b),.4,q*math.cos(b)),srgb('#0c0a0e'),'x')
    md=srgb('#5a4030')
    for x in(-r-.35,r+.35): box(m,(x,4.6,0),(.42,9.2,.42),'x',md)
    box(m,(0,8.2,0),(2*r+1.6,.44,.44),'x',md*1.2);lathe(m,[(-.9,.42),(.9,.42)],'x',srgb('#b99a68'),(0,8.2,0),rot('z',90),seg=8)
    for s in(-1,1):
        for i in range(5): R=rot('x',s*38);box(m,V(0,10.2,0)+R@V(0,0,s*(.35+.62*i))+V(0,.05*i*0,0),(2*r+2.6,.16,.68),'x',md*g.uniform(.8,1.2)*1.25,R)
    return static(m)
@unico
def balde():
    """balde de madeira, a alca na origem"""
    m=M();c=srgb('#8a6242');lathe(m,[(-2.1,.62),(-.75,.86),(-.76,.74),(-1.9,.5)],'x',c,seg=11,cap=(1,0));[lathe(m,[(y,q),(y+.14,q+.02)],'x',srgb('#6f7078'),seg=11,cap=(0,0)) for y,q in((-1.75,.72),(-1.05,.86))]
    for i in range(6): a,b=math.pi*i/6,math.pi*(i+1)/6;p,q=V(.84*math.cos(a),-.8+.8*math.sin(a),0),V(.84*math.cos(b),-.8+.8*math.sin(b),0);d=q-p;box(m,(p+q)/2,(.08,np.linalg.norm(d)*1.1,.08),'x',srgb('#6f7078'),align(V(0,1,0),d))
    return static(m)
def braco_nu(p,dedos_,palma_,t=0,pose='aberta',s=1.6,comp=4.,lado=-1,pele='#e9b48c',giro=0):
    """mao e braco sem manga, saindo de algum lugar. p: centro da palma; dedos_ e palma_: direcoes no mundo"""
    f=V(*dedos_);f/=np.linalg.norm(f);q=V(*palma_);q=q-f*(q@f);q/=np.linalg.norm(q);B=np.stack([f,q,np.cross(q,f)*lado],1)@don.base_mao(lado).T;T,tp=mao(lado,dedos(pose,t,.12));Rz=rot('z',lado*13);c=V(lado*1.12,6.3,0)+Rz@V(0,-2.46,0);p0=c+Rz@V(-lado*.30,-.18,0);r=np.random.default_rng(1);cl=srgb(pele)
    a=((T-p0)*s,np.tile(cl,(len(T),1))*(.9+.2*r.random((len(T),1))),np.zeros(len(T)));m=M();w=(c+Rz@V(0,.24,0)-p0)*s;lathe(m,[(-.12*s,.27*s),(.25*s,.27*s),(comp*.45*s,.42*s),(comp*s,.40*s)],'x',cl,w,Rz@rot('x',giro),seg=8,sx=.9);q_=join(a,static(m));return q_[0]@B.T+V(*p),q_[1],q_[2]
# ---- a armadura redonda (de Catarina, em Dark Souls): elmo em gota com visor em fenda, peito estufado, ombreiras em bola. Malha nossa
ACO,ACO2='#9aa0a8','#6d727c'
@unico
def _redonda():
    a,b=srgb(ACO),srgb(ACO2);ou=srgb('#b08a4a');m=M();n=16
    lathe(m,[(2.2,1.9),(2.6,2.5),(3.6,3.05),(4.8,3.15),(5.8,2.75),(6.6,1.9),(6.9,1.2)],'x',a,seg=n,sz=.94,cols=[b,a*.95,a*1.05,a*1.1,a,b]);lathe(m,[(2.55,2.62),(2.95,2.86)],'x',ou,seg=n,sz=.94,cap=(0,0));lathe(m,[(6.45,2.12),(6.75,2.0)],'x',ou,seg=n,sz=.94,cap=(0,0))
    for g in range(-60,61,30):   # os frisos do peito
        for y0,q0,y1,q1 in((3.0,2.86,3.7,3.10),(3.7,3.10,4.8,3.20),(4.8,3.20,5.8,2.80),(5.8,2.80,6.4,2.12)): x=math.radians(g);p,q=V(q0*math.sin(x),y0,.94*q0*math.cos(x)),V(q1*math.sin(x),y1,.94*q1*math.cos(x));d=q-p;box(m,(p+q)/2,(.20,np.linalg.norm(d)*1.03,.12),'x',b*1.25,align(V(0,1,0),d))
    corpo=static(m);m=M()   # o elmo, com o pe em y=0
    lathe(m,[(-.35,1.25),(.1,1.75),(.9,2.15),(1.7,2.10),(2.5,1.70),(3.2,1.10),(3.9,.52),(4.7,.16),(5.1,.02)],'x',a,seg=n,cols=[b,a,a*1.08,a*1.05,a,a*.96,b*1.2,b]);lathe(m,[(-.12,1.82),(.22,1.98)],'x',ou,seg=n,cap=(0,0))
    for i in range(7): x0,x1=math.radians(-52+15*i),math.radians(-52+15*(i+1));P=lambda x,y,q:V(q*math.sin(x),y,q*math.cos(x));m.quad(P(x0,1.02,2.20),P(x1,1.02,2.20),P(x1,1.36,2.19),P(x0,1.36,2.19),srgb('#07060a'),'x')
    for y in(.90,1.42): [box(m,V(2.22*math.sin(math.radians(x)),y,2.22*math.cos(math.radians(x))),(.62,.13,.14),'x',b*1.3,rot('y',x)) for x in range(-52,53,13)]
    for x in(-24,-12,0,12,24): [box(m,V(2.18*math.sin(math.radians(x)),y,2.18*math.cos(math.radians(x))),(.12,.12,.08),'x',srgb('#07060a'),rot('y',x)) for y in(.30,.58)]
    elmo=static(m);m=M();lathe(m,[(-1.05,.75),(-.6,1.18),(0,1.32),(.6,1.12),(1.05,.35)],'x',a,seg=12,cols=[b,a,a*1.08,a*1.1]);lathe(m,[(-.82,1.10),(-.62,1.22)],'x',ou,seg=12,cap=(0,0));ombro=static(m)
    m=M();lathe(m,[(-1.0,.62),(-.45,1.02),(.35,1.05),(.9,.7)],'x',b*1.15,seg=10);coxa=static(m);return corpo,elmo,ombro,coxa
def armadura(o=(0,0,0),yaw=0,t=0,ph=None,am=1.,maos=None,pose='solta',elmo=(0,0,0),tronco=(0,0,0),s=1.,infla=0.):
    """a armadura redonda, andando na ponta dos pes de bota surrada. ph: fase do passo (None: parada). maos: ((x,y,z) direita, (x,y,z) esquerda) no espaco dela.
    elmo, tronco: giros (x,y,z). infla: enche o peito. Cerca de 11 de altura vezes s, olhando para +z"""
    C_,E_,O_,X_=_redonda();S_,k=(0,0) if ph is None else (math.sin(ph),math.cos(ph));an=0 if ph is None else am;b=.35*abs(k)*an+.55*an;L=[];Rt=eul(*(V(*tronco)+V(6*an,7*S_*an,4*S_*an)));P=lambda q:V(0,2.2+b,0)+Rt@(V(*q)-V(0,2.2,0))
    f=1+.05*math.sin(t*2.4)+infla;L.append(((C_[0]*V(f,1,f)-V(0,2.2,0))@Rt.T+V(0,2.2+b,0),C_[1],C_[2]));Rh=Rt@eul(*(V(*elmo)-V(5*an,5*S_*an,3*S_*an)));L.append(put(E_,P((0,6.75,0)),R=Rh))
    for i,(x,q) in enumerate(((-1,S_),(1,-S_))):   # pernas e bota
        lv=max(0,(-k if x<0 else k))*1.5*an;pe=V(x*1.15,lv,1.9*q*an);g=(34*an+16*max(0,-q)*an);L.append(bota(pe+V(0,0,.9*an),0,.92,rot('x',g),pv=(0,.05,1.5*an)));co=P((x*1.25,2.3,0));jo=mix(co,pe+V(0,2.4,-.2),.62);L.append(put(X_,mix(co,jo,.45),R=align(V(0,1,0),co-jo+V(0,.01,0)),s=.95))
    M_=maos or ((-3.5,3.4+.0*b,.9+1.0*S_*an),(3.5,3.4,.9-1.0*S_*an))
    for i,(x,h) in enumerate(zip((-1,1),M_)):
        om=P((x*2.75,6.0,0));h=V(*h);h=V(h[0],h[1]+b,h[2]);L.append(put(O_,om,R=Rt@rot('z',-x*24)));d=h-om;l=np.linalg.norm(d);e=(om+h)/2+V(x*.75,-.55,-.25)*max(.2,1-l/5.5);m=M()
        for p,q,r0,r1 in((om,e,.62,.58),(e,h,.62,.74)): v=q-p;w=np.linalg.norm(v);lathe(m,[(0,r0*.8),(w*.35,r0),(w*.8,r1),(w,r1*.72)],'x',srgb(ACO2)*1.1,p,align(V(0,1,0),v/w),seg=9)
        L.append(static(m));v=(h-e)/np.linalg.norm(h-e);pl=V(-x,0,.01);L.append(luva_em(h+v*.55,v,pl,t+i,pose if isinstance(pose,(str,tuple)) and not isinstance(pose,dict) else pose['RL'[i]],1.15,comp=0,lado=x))
    return put(join(*L),o,yaw,s)
# ---- notas de musica: quem finge que nao e com ele assobia
@unico
def _nota(dupla,cor):
    m=M();c=srgb(cor)
    for x in((0,1.0) if dupla else (0,)): lathe(m,[(-.09,.20),(0,.27),(.09,.20)],'x',c,(x,0,0),rot('z',20)@rot('x',90),seg=9,sx=1.25);box(m,(x+.26,.62,0),(.09,1.25,.09),'x',c)
    box(m,(.76,1.22,0),(1.09,.20,.10),'x',c,rot('z',4)) if dupla else box(m,(.46,1.02,0),(.50,.16,.09),'x',c,rot('z',-38));return lum(static(m),1.1)
def notas(o,x,n=4,cor='#ffe2a0',s=1.,rumo_=(1,.9,.2)):
    """x: segundos de assobio. Notas saem de o, sobem balancando e somem"""
    L=[]
    for i in range(n):
        k=(x-.34*i)%(.34*n)/(.34*n) if x>.34*i else -1
        if k<0: continue
        p=V(*o)+V(*rumo_)*3.6*k*s+V(.35*math.sin(k*9+i),0,0);L.append(put(_nota(i%2==1,cor),p,0,s*min(1,k*7)*min(1,(1-k)*4)+1e-3,rot('z',16*math.sin(k*8+i))))
    return join(*L) if L else None
# ---- quebra-cabeca das pistas
@unico
def peca_qc(i,cor='#d9c08e',w=3.):
    """peca i (0 a 3) de um quebra-cabeca de 2x2, no plano xy, centro na origem, lado w. Encaixa nas vizinhas: 0 1 em cima, 2 3 embaixo"""
    m=M();c=srgb(cor)*(1,.90,.92,1.04)[i];h=w/2;e=.34;q=.42;box(m,(0,0,0),(w-.05,w-.05,e),'x',c);x=1 if i%2==0 else -1;y=1 if i<2 else -1
    disco=lambda p,k,z,rr:lathe(m,[(z-e/2,rr),(z+e/2,rr)],'x',k,p,rot('x',90),seg=14)
    if i%2==0: disco((h+.28,0,.05),c,0,q)
    else: disco((-h+.28,0,.02),srgb('#5a4030'),0,q+.04)
    if i<2: disco((0,-h-.28,.05),c,0,q)
    else: disco((0,h-.28,.02),srgb('#5a4030'),0,q+.04)
    return static(m)
# ---- armadilhas de masmorra
@unico
def machado_p(comp=13.):
    """machado de pendulo: gira na origem (la no alto) e balanca em x"""
    m=M();c=srgb('#a9b0bc');box(m,(0,-comp/2,0),(.42,comp,.42),'x',srgb('#4a4650'));lathe(m,[(-.7,.7),(.7,.7)],'x',srgb('#5d5966'),(0,-comp,0),rot('x',90),seg=9);n=9
    for s in(-1,1):
        for i in range(n):
            a,b=-1+2*i/n,-1+2*(i+1)/n;P=lambda q,g,z:V(s*(.4 if q<1 else 3.4-.9*g*g),-comp+g*(.55 if q<1 else 2.6),z)
            for z in(-.14,.14): Q=[P(.6,a,z),P(3.0,a,z*.1),P(3.0,b,z*.1),P(.6,b,z)];m.quad(*(Q if (z>0)==(s>0) else Q[::-1]),c*(1.15 if i%2 else .95),'x')
    return static(m)
@unico
def espinhos(n=5,m_=2,vao=1.0,h=3.2):
    """fileira de espinhos de ferro que sobe do chao; pe em y=0"""
    m=M();c=srgb('#8d94a2');[lathe(m,[(0,.26),(h*.6,.16),(h,.01)],'x',c*don.rng.uniform(.85,1.15),((i-(n-1)/2)*vao+(.4*vao if j%2 else 0),0,j*vao),seg=5) for i in range(n) for j in range(m_)];box(m,(0,.06,(m_-1)*vao/2),(n*vao+.6,.14,m_*vao+.5),'x',srgb('#2a262c'));return static(m)
@unico
def pedrona(r=4.,seed=3):
    m=M();g=np.random.default_rng(seed);n,k=12,8;P=[[V(*(r*g.uniform(.94,1.05)*V(math.sin(math.pi*j/k)*math.cos(2*math.pi*(i+.5*(j%2))/n),math.cos(math.pi*j/k),math.sin(math.pi*j/k)*math.sin(2*math.pi*(i+.5*(j%2))/n)))) for i in range(n)] for j in range(k+1)];c=srgb('#7d7268')
    for j in range(k):
        for i in range(n): m.quad(P[j][i],P[j][(i+1)%n],P[j+1][(i+1)%n],P[j+1][i],c*g.uniform(.78,1.2),'x',v=.06)
    return static(m)
