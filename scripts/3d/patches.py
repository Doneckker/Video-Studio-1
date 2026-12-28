"""O Patches de corpo inteiro (dark-souls-patches). Desenho nosso, pedido do dono: malandro magro e curvado, capuz remendado que faz sombra no rosto,
sorriso torto aparecendo embaixo, sacola de coisa roubada nas costas e botas grandes demais. Usa as juntas, as poses e as maos do Donecker.
O capuz e as botas sao a marca dele: capuz_solto() e truques.bota() servem para o robo, a aranha e a armadura."""
from pecas import *
from bichos import elipsoide
import don
from don import J,mao,dedos,eul,rot,align,colado,decal,fz,HC,HR,vira,empunha,palma,reach
from truques import _bota,_remendo,COURO,FORRO,LINHA
V=lambda *q:np.array(q,float)
PANO,PANO2,TUNICA,CALCA,PELE_,LUVA_,SACO='#72744a','#585c3a','#5b4334','#3d3742','#d9a878','#6b4a30','#b98f58'
SOMB=srgb('#2a1a20')*.55   # o rosto debaixo do capuz
REM=('#c4452f','#4f8c86','#d8923a')
# expressoes: a boca aparece sempre, os olhos sao dois brilhos na sombra
# larg: largura | alto: abertura | sobe: curva do sorriso | torto: canto mais alto | den: dentes | ol: olho aberto | inc: olho malandro (+) ou assustado (-) | bico: assobio
CARA=dict(larg=.60,alto=.17,sobe=.17,torto=.10,den=1,ol=.62,inc=.30,bico=0,ox=0.,oy=0.)
CARAS={'malandro':dict(larg=.66,alto=.22,sobe=.19),'sorrisao':dict(larg=.72,alto=.30,sobe=.22,torto=.08,ol=.50),'simpatico':dict(larg=.62,alto=.22,sobe=.20,torto=.03,ol=.85,inc=-.05),
 'quieto':dict(larg=.46,alto=.02,sobe=.10,torto=.12,den=0,ol=.55),'assobio':dict(larg=.13,alto=.17,sobe=0,torto=0,den=0,ol=.80,inc=-.05,bico=1),
 'medo':dict(larg=.55,alto=.20,sobe=-.10,torto=0,ol=1.15,inc=-.38),'triste':dict(larg=.42,alto=.02,sobe=-.13,torto=0,den=0,ol=.75,inc=-.42),
 'pedinte':dict(larg=.50,alto=.15,sobe=-.05,torto=.02,ol=1.05,inc=-.48),'perdido':dict(larg=.34,alto=.02,sobe=-.03,torto=0,den=0,ol=.70,inc=-.20),'sereno':dict(larg=.50,alto=.02,sobe=.13,torto=.02,den=0,ol=.55,inc=-.12)}
def cara(n,**k): d=dict(CARA);d.update(CARAS[n] if isinstance(n,str) else n);d.update(k);return d
def _boca(m,e,mj='head'):
    """sorriso desenhado colado no rosto: contorno, fundo escuro e dentes (um de ouro e um faltando)"""
    n=13;us=np.linspace(-1,1,n);y0=7.36;w=e['larg'];b=lambda u:y0+e['sobe']*(u*u-.30)+e['torto']*u*(.6+.4*abs(u));k=lambda u:max(0,1-u*u)**(.5 if e['bico'] else .42)
    cima=[(u*w+.03,b(u)+e['alto']*.42*k(u)+.012) for u in us];baixo=[(u*w+.03,b(u)-e['alto']*.58*k(u)-.012) for u in us]
    f=lambda A,B,c,ep:[m.quad(*colado([A[i],A[i+1],B[i+1],B[i]],ep),c,mj,v=.0) for i in range(len(A)-1)]
    o=lambda L,d:[(a+.045*np.sign(u)*(abs(u)>.95),q+d) for (a,q),u in zip(L,us)];f(o(cima,.030),o(baixo,-.030),srgb('#2a1210'),.045)
    if e['alto']>.06:
        f(cima,baixo,srgb('#56161a'),.058)
        if e['den']:
            meio=[(a,q-(q-r)*.60) for (a,q),(_,r) in zip(cima,baixo)]
            for i in range(1,n-1):
                if i==4: continue   # o que falta
                c=srgb('#f0ae2a') if i==9 else srgb('#f3e6c8')*(.97+.05*(i%2));g=.012;a,b_=cima[i],cima[i+1] if i+1<n else cima[i];p,q=meio[i],meio[i+1];m.quad(*colado([(a[0]+g,a[1]-.01),(b_[0]-g,b_[1]-.01),(q[0]-g,q[1]),(p[0]+g,p[1])],.072),c,mj,v=.0,e=.22 if i==9 else .05)
def _olhos(m,e,brilho_=.9):
    for s in(-1,1):
        x,y=s*.44+.03,8.03;w,h=.215,.185*e['ol'];n=10;inc=-s*e['inc']*.42
        P=[(x+w*math.cos(a)-0*h*math.sin(a),y+h*math.sin(a)+inc*w*math.cos(a)*1.0*(1 if math.sin(a)>0 else .25)) for a in(2*math.pi*i/n for i in range(n))];decal(m,P,srgb('#ffdf8c'),.06,e=brilho_)
        dx,dy=e['ox']*.11,e['oy']*.08;r=min(.095,h*.80);decal(m,[(x+.02+dx+r*.80*math.cos(a),y+dy+r*math.sin(a)) for a in(2*math.pi*i/8 for i in range(8))],srgb('#2a1712'),.075)
@unico
def _capuz_p():
    """o capuz: abertura alta na frente, barra virada, remendos costurados e a ponta mole caindo para tras. Na escala da cabeca"""
    m=M();c=srgb(PANO);n=15
    pf=np.array([(0,0,1.),(.13,.27,.955),(.28,.58,.84),(.43,.83,.66),(.58,.97,.46),(.74,1.,.27),(.88,.90,.11),(1.,.66,0.)])
    def arco(z,w,y0,y1,av=0.,baixo=0.,bico=0.):   # de um lado do queixo ao outro, passando por cima da testa. av: a testa avanca; bico: ponta no alto
        r=[]
        for i in range(n): u=-1+2*i/(n-1);x=np.interp(abs(u),pf[:,0],pf[:,1]);y=np.interp(abs(u),pf[:,0],pf[:,2]);r.append(V(w*math.copysign(x,u),y0+(y1-y0)*y+bico*max(0,1-abs(u)/.2),z+av*y**2.2+baixo*(1-y)**2))
        return r
    A=[arco(1.06,1.18,6.58,8.98,.62,-.50),arco(1.14,1.38,6.44,9.34,.62,-.50,.05),arco(.90,1.56,6.34,9.78,.40,-.34,.08),arco(.30,1.64,6.30,10.02,.08,-.12,.08),arco(-.38,1.58,6.34,9.98,0,.06),arco(-1.0,1.34,6.52,9.60,0,.26),arco(-1.42,.92,6.86,8.95,0,.30)]
    tom=(.62,1.22,1.05,1.0,.93,.86)
    for k in range(len(A)-1):
        for i in range(n-1): m.quad(A[k][i],A[k][i+1],A[k+1][i+1],A[k+1][i],c*tom[k]*(1.06 if (i+k)%2 else .96),'head',v=.05)
    f=V(0,7.75,-1.78)
    for i in range(n-1): m.tri(f,A[-1][i+1],A[-1][i],c*.80,'head')
    m.tri(f,A[-1][0],A[-1][-1],c*.7,'head')
    D=[arco(1.02,1.11,6.64,8.88,.58,-.50),arco(.10,1.44,6.44,9.62,.10,-.10)]   # o forro, escuro
    for i in range(n-1): m.quad(D[0][i],D[0][i+1],D[1][i+1],D[1][i],srgb('#241d1c'),'head',v=.03);m.quad(A[0][i],A[0][i+1],D[0][i+1],D[0][i],c*.5,'head',v=.0)
    # a ponta: um cone mole que sai do alto e cai para tras, com um no no fim
    C=[(V(0,9.50,-.55),V(0,.55,-1.),.98,.62),(V(0,9.72,-1.35),V(0,-.15,-1.),.66,.52),(V(.12,9.42,-2.05),V(0,-.9,-.8),.42,.38),(V(.28,8.80,-2.42),V(0,-1.,-.25),.25,.25),(V(.38,8.20,-2.52),V(0,-1,0),.13,.13)];G_=[]
    for o,d,rx,ry in C: R=align(V(0,1,0),d);G_.append([o+R@V(rx*math.sin(a),0,-ry*math.cos(a)) for a in(2*math.pi*i/9 for i in range(9))])
    for k in range(len(G_)-1):
        for i in range(9): m.quad(G_[k][i],G_[k][(i+1)%9],G_[k+1][(i+1)%9],G_[k+1][i],c*(.98-.07*k),'hat',v=.07)
    lathe(m,[(-.16,.05),(-.10,.20),(.10,.20),(.16,.05)],'hat',srgb(REM[2]),(.40,8.10,-2.53),seg=6)
    # remendos: um grande na testa, um do lado e um atras
    def rem(i,k,w,h,cor,g=0,u=.5,v=.5):
        a,b_,d,e_=A[k][i],A[k][i+1],A[k+1][i+1],A[k+1][i];p=(a*(1-u)+b_*u)*(1-v)+(e_*(1-u)+d*u)*v;x=(b_-a)+(d-e_);x/=np.linalg.norm(x);z=np.cross(x,(e_-a)+(d-b_));z/=np.linalg.norm(z);z=z if z@(p-V(0,8,0))>0 else -z;y=np.cross(z,x);R=np.stack([x,y,z],1)@rot('z',g)
        if np.linalg.det(R)<0: R[:,0]*=-1
        n0=len(m.t);_remendo(m,p+z*.035,R,w,h,cor);m.j[n0:]=['head']*(len(m.t)-n0)
    rem(8,2,.86,.80,REM[0],8,.6,.2);rem(3,3,.74,.70,REM[1],-10,.3,.3);rem(11,3,.66,.72,REM[2],12,.4,.4);rem(6,5,.8,.7,REM[1],5)
    return m
def _escala(T,j): k=np.isin(j,['head','hat']);pv=V(0,6.95,0);T[k]=(T[k]-pv)*1.14+pv;return T
@unico
def _corpo_p():
    m=M();pe,t1,t2,ca=srgb(PELE_),srgb(TUNICA),srgb(PANO),srgb(CALCA);sp=lambda v,p:math.copysign(abs(v)**p,v)
    # cabeca: a sombra do capuz termina numa linha certa, logo acima da boca
    ns=30;e0=lambda b:-7-50*min(1,(abs(math.degrees(math.atan2(math.sin(b),math.cos(b))))/68)**2.3);hp=lambda a,b:HC+HR*V(sp(math.cos(a),.87)*sp(math.sin(b),.87),sp(math.sin(a),.87),sp(math.cos(a),.87)*sp(math.cos(b),.87));G_=[]
    for i in range(ns): b=2*math.pi*i/ns;e=e0(b);G_.append([hp(math.radians(a),b) for a in [*np.linspace(-90,e-7,7),e,*np.linspace(e,90,8)[1:]]])
    for i in range(ns):
        q=(i+1)%ns
        for k in range(len(G_[0])-1): m.quad(G_[i][k],G_[q][k],G_[q][k+1],G_[i][k+1],pe if k<6 else pe*.38 if k==6 else SOMB,'head',v=.012 if k<6 else 0)
    lathe(m,[(6.0,.42),(7.2,.44)],'head',pe*.8,seg=8)
    z0=fz(0,7.8);b0=[V(-.17,7.60,fz(.17,7.6)-.03),V(.17,7.60,fz(.17,7.6)-.03),V(0,8.10,z0-.05)];pt=V(.02,7.56,z0+.62);md=V(.03,7.86,z0+.40)   # narigao de gancho, que sai da sombra
    for a,b_,d,k in((b0[0],b0[2],md,.10),(b0[2],b0[1],md,.13),(b0[0],md,pt,.80),(md,b0[1],pt,.95),(b0[0],pt,b0[1],.58)): m.tri(a,b_,d,pe*k,'head')
    elipsoide(m,(.01,6.93,.74),(.36,.17,.25),'head',pe*.93,5,9)   # queixo
    for x,y in((-.30,7.06),(-.12,7.00),(.10,7.01),(.28,7.07),(.0,7.10),(-.45,7.17),(.44,7.18)): decal(m,[(x-.022,y),(x+.022,y),(x+.012,y+.07),(x-.012,y+.07)],srgb('#6d4a36'),.03)   # barba rala
    # tronco magro, com a tunica rasgada
    lathe(m,[(4.45,.62),(4.95,.60),(5.7,.76),(6.3,.80),(6.70,.46)],'spine',t1,seg=10,sz=.80)
    for s in(-1,1): m.quad(V(s*.06,6.4,.70),V(s*.34,6.4,.64),V(s*.26,4.8,.56),V(s*.05,4.8,.58),t1*1.35,'spine')
    [box(m,(0,5.0+.34*i,.63+.02*i),(.26,.045,.05),'spine',srgb(LINHA),rot('z',(-1)**i*20)) for i in range(4)]
    n0=len(m.t);_remendo(m,(-.44,5.28,.58),rot('y',-26)@rot('z',8),.42,.46,REM[2]);m.j[n0:]=['spine']*(len(m.t)-n0)
    for i in range(11):   # barra da tunica
        a,b_=2*math.pi*i/11,2*math.pi*(i+1)/11;P=lambda r,h,a:V(r*math.sin(a),h,.84*r*math.cos(a));l=3.05-.42*(i%2)-.16*(i%3);m.quad(P(.66,4.62,a),P(.66,4.62,b_),P(1.02,3.45,b_),P(1.02,3.45,a),t1*(.92 if i%2 else 1.08),'hips');m.tri(P(1.02,3.45,a),P(1.02,3.45,b_),P(1.06,l,(a+b_)/2),t1*.85,'hips')
    lathe(m,[(4.40,.70),(4.52,.76),(4.66,.70)],'spine',srgb('#c7a468'),seg=11,sz=.86,cap=(0,0));[box(m,(.30+dx,4.52-l/2,.62),(.07,l,.07),'hips',srgb('#c7a468'),rot('z',g)) for dx,l,g in((0,.62,8),(.13,.48,-9))]   # cinto de corda
    lathe(m,[(-.34,.16),(-.26,.30),(.04,.27),(.12,.14),(.20,.20)],'hips',srgb('#8a5a34'),(-.62,4.22,.56),rot('x',-6),seg=7)   # bolsinha
    lathe(m,[(3.75,.72),(4.55,.64)],'hips',ca,seg=9,sz=.84)
    # a mantilha do capuz, com a barra em bicos
    nm=len(m.t)
    n=16;R0=[(6.98,.86,.10),(6.66,1.28,.04),(6.22,1.56,.0),(5.86,1.66,.0)]
    P=lambda k,i:(lambda a:V(R0[k][1]*math.sin(a),R0[k][0]-(.0 if k<3 else .16*(i%2))+.10*math.cos(a)*(-1 if k>1 else 0),.80*R0[k][1]*math.cos(a)+R0[k][2]))(2*math.pi*(i%n)/n)
    for k in range(3):
        for i in range(n): m.quad(P(k,i),P(k,i+1),P(k+1,i+1),P(k+1,i),t2*(1.02 if (i+k)%2 else .90)*(1-.05*k),'spine',v=.05)
    for i in range(n): a,b_=P(3,i),P(3,i+1);m.tri(a,b_,(a+b_)/2*V(1.03,1,1.03)-V(0,.32+.17*((i*7)%3),0),t2*(.86 if i%2 else .98),'spine')
    for x,y,z,g,w,h,co in((.86,6.14,.98,40,.48,.46,REM[2]),(-.80,6.06,1.04,-36,.46,.50,REM[1]),(-1.10,6.12,-.70,-128,.55,.46,REM[0])): n0=len(m.t);_remendo(m,(x,y,z),rot('y',g)@rot('x',-14)@rot('z',7),w,h,co);m.j[n0:]=['spine']*(len(m.t)-n0)
    m.j[nm:]=['manto']*(len(m.t)-nm)
    spike(m,(.10,6.62,1.10),(.10,6.62,1.26),.20,'spine',srgb('#e0b04a'),6,1);lathe(m,[(0,.17),(.06,.17),(.09,.08)],'spine',srgb('#e0b04a'),(.10,6.62,1.10),rot('x',84),seg=8)   # broche roubado
    # bracos finos, com o cotovelo coberto; luvas de couro
    for s,N in((-1,'R'),(1,'L')):
        Rz=rot('z',s*13);S=V(s*1.12,6.3,0);at=lambda q:S+Rz@V(0,-q,0);ma=srgb(PANO2)
        lathe(m,[(-1.24,.27),(-.6,.31),(-.05,.36),(.18,.18)],'arm'+N,ma,S,Rz,seg=8);elipsoide(m,at(1.16),(.29,.27,.29),'fore'+N,ma*.92,4,8);lathe(m,[(-.86,.31),(-.3,.27),(.02,.27)],'fore'+N,ma,at(1.16),Rz,seg=8)
        n0=len(m.t);_remendo(m,at(1.16)+V(0,0,-.27),rot('y',180),.36,.38,REM[0] if s<0 else REM[2]);m.j[n0:]=['fore'+N]*(len(m.t)-n0)
        lathe(m,[(-1.24,.27),(-1.02,.31),(-.72,.44),(-.70,.38)],'fore'+N,srgb(LUVA_)*1.15,at(1.16),Rz,seg=9,cap=(1,0));lathe(m,[(-1.08,.315),(-.98,.335)],'fore'+N,srgb('#d9a540'),at(1.16),Rz,seg=9,cap=(0,0))
        for _ in range(12): box(m,(0,0,0),(1,1,1),'hand'+N,srgb(LUVA_))
        x=s*.52;lathe(m,[(2.35,.36),(2.75,.44),(3.4,.42),(4.40,.38)],'thigh'+N,ca,(x,0,0),seg=8)
        lathe(m,[(1.9,.42),(2.45,.47),(2.80,.40)],'shin'+N,ca*1.1,(s*.62,0,0),seg=8)
        n0=len(m.t);_remendo(m,(s*.55,3.12,.40),rot('x',-4)@rot('z',s*9),.42,.42,REM[1] if s<0 else REM[0]);m.j[n0:]=['thigh'+N]*(len(m.t)-n0)
    T=np.array(m.t);j=np.array(m.j);h=_capuz_p();T=np.concatenate([T,np.array(h.t)]);C=np.concatenate([np.array(m.c),np.array(h.c)]);j=np.r_[j,np.array(h.j)];E=np.zeros(len(T));return _escala(T,j),C,E,j
@unico
def _saco():
    """a sacola de coisa roubada, na escala do peito dele: pano gordo com remendo, corda na boca e o que nao coube saindo por cima"""
    m=M();c=srgb(SACO);n=12;pf=[(-1.75,.35),(-1.62,.95),(-1.0,1.38),(-.2,1.45),(.55,1.16),(1.05,.62),(1.22,.44),(1.40,.62),(1.62,.86)];g=np.random.default_rng(5);G_=[[V(r*math.sin(a)*(1+g.uniform(-.05,.05)),y+g.uniform(-.05,.05),.88*r*math.cos(a)*(1+g.uniform(-.05,.05))) for a in(2*math.pi*(i+.5*(k%2))/n for i in range(n))] for k,(y,r) in enumerate(pf)]
    for k in range(len(pf)-1):
        for i in range(n): m.quad(G_[k][i],G_[k][(i+1)%n],G_[k+1][(i+1)%n],G_[k+1][i],c*(1.06 if k>5 else .98),'x',v=.08)
    for i in range(n): m.tri(V(0,-1.8,0),G_[0][(i+1)%n],G_[0][i],c*.7,'x');m.tri(V(0,1.35,0),G_[-1][i],G_[-1][(i+1)%n],srgb('#3a2a1c'),'x')
    lathe(m,[(1.10,.52),(1.20,.60),(1.32,.52)],'x',srgb('#7a5a34'),seg=10,sz=.9,cap=(0,0))
    _remendo(m,(.35,-.35,-1.27),rot('y',164)@rot('z',10),.92,.84,REM[0]);_remendo(m,(-1.18,-.75,-.62),rot('y',-118)@rot('z',-8),.70,.66,REM[1])
    ou,pr=srgb('#e8b23a'),srgb('#aab0ba')   # o que ele roubou: castical, taca, espada curta e mapa
    lathe(m,[(1.2,.10),(2.35,.09),(2.40,.30),(2.52,.34),(2.56,.12)],'x',ou,(-.42,0,.10),rot('z',12),seg=7);lathe(m,[(2.56,.13),(3.05,.12)],'x',srgb('#f1e6cc'),(-.42,0,.10),rot('z',12),seg=6)
    lathe(m,[(1.3,.08),(1.95,.08),(2.02,.16),(2.20,.36),(2.62,.42),(2.55,.30)],'x',pr,(.40,.0,.22),rot('z',-14)@rot('x',8),seg=8)
    R=rot('z',-30)@rot('x',-10);o=V(-.05,.55,-.28);box(m,o+R@V(0,1.35,0),(1.05,.17,.24),'x',ou,R);lathe(m,[(1.4,.11),(2.15,.11)],'x',srgb('#7c3a2c'),o,R,seg=6);lathe(m,[(2.12,.10),(2.20,.21),(2.36,.21),(2.44,.08)],'x',ou,o,R,seg=7)
    lathe(m,[(1.1,.17),(2.55,.17)],'x',srgb('#e6d3a4'),(.02,0,-.42),rot('z',26)@rot('x',-14),seg=8);lathe(m,[(1.85,.19),(1.98,.19)],'x',srgb('#c4452f'),(.02,0,-.42),rot('z',26)@rot('x',-14),seg=8,cap=(0,0))
    return static(m)
@unico
def _alca():
    """a alca da sacola, atravessada no peito (junta spine)"""
    m=M();c=srgb('#7a4a2a');P=[V(.98,6.72,-1.05),V(1.08,7.02,-.35),V(.92,6.88,.60),V(.52,6.30,1.32),V(-.10,5.62,1.42),V(-.72,5.05,1.04),V(-.98,4.80,.30),V(-.88,4.75,-.85)]
    for a,b_ in zip(P,P[1:]): d=b_-a;l=np.linalg.norm(d);f=(a+b_)/2-V(0,5.8,0);f-=d*(f@d)/l**2;f/=np.linalg.norm(f);R=np.stack([np.cross(d/l,f),d/l,f],1);box(m,(a+b_)/2,(.30,l+.08,.09),'x',c,R)
    box(m,(P[3]+P[4])/2+V(-.02,0,.08),(.42,.36,.08),'x',srgb('#d9a540'),rot('z',-42));return static(m)
BE=.92   # tamanho das botas: grandes demais para ele
def _botas(W):
    """as duas botas na escala dele, dobrando no tornozelo sem quina"""
    T,C,E=_bota();L=[];y=T[...,1];w=np.clip((y-1.0)/.8,0,1);w=w*w*(3-2*w);af=1-.22*np.clip((y-1.2)/1.8,0,1)
    for s,N in((-1,'R'),(1,'L')):
        q=np.stack([T[...,0]*BE*af,T[...,1]*BE*.86,T[...,2]*BE*af],-1)@rot('y',s*9).T+V(s*.70,0,-.06);(A,a),(B,b_)=W['foot'+N],W['shin'+N];L.append(((q@A.T+a)*(1-w)[...,None]+(q@B.T+b_)*w[...,None],C,E))
    return L
def _escorre(T,W,A):
    """o pano da mantilha para em cima do antebraco e se amontoa ali, em vez de ser furado por ele"""
    P=T.reshape(-1,3);Q=(P-W['spine'][1])@A;h=np.hypot(Q[:,0],Q[:,2])+1e-6;N=np.stack([Q[:,0]/h*.80,np.full(len(Q),6.98),Q[:,2]/h*.70+.1],1)@A.T+W['spine'][1];k=np.ones(len(P));K=np.linspace(0,1,33)
    X=N[:,None]+(P-N)[:,None]*K[None,:,None]   # do pescoco ate cada ponto do pano
    for n,s in(('L',1),('R',-1)):
        d0=rot('z',s*13)@V(0,-1.,0);S0=V(s*1.12,6.3,0);R,b=W['fore'+n];p=R@(S0+d0*1.10)+b;Rh,bh=W['hand'+n]
        for q,r in((R@(S0+d0*2.40)+b,.60),(Rh@(S0+d0*3.05)+bh,.52)):
            d=q-p;u=np.clip(((X-p)@d)/(d@d),0,1);l=np.linalg.norm(X-p-u[...,None]*d,axis=2)<r;c=l.any(1);k=np.where(c,np.minimum(k,np.maximum(K[l.argmax(1)],.22)),k);p=q
    return (N+(P-N)*k[:,None]).reshape(T.shape)
def patches(pose=None,face='malandro',o=(0,0,0),yaw=0,t=0,s=1.,hand=None,maos=None,pulso=None,sacola=1.,curva=1.,R=None,obj=None,vento=0.,capuz_=1,brilho_=.9):
    """o Patches inteiro, olhando para +z. pose: as mesmas do Donecker (idle, walk, sitp...), que ele faz curvado; curva: 1 = o corpo dele, 0 = reto
    face: nome de CARAS ou cara(nome,ox=..,oy=..). hand, maos, pulso: como em posed(). sacola: tamanho (0 tira). obj=(malha, mao, direcao do cabo[, desliza])
    Devolve a malha e dict(W, g, mao, juntas): g leva um ponto dele para o mundo"""
    T,C,E,Jn=_corpo_p();p=dict(idle(t) if pose is None else pose);a=p.get('spine',(0,0,0));h=p.get('head',(0,0,0));p['spine']=(a[0]+20*curva,a[1],a[2]);p['head']=(h[0]-15*curva,h[1],h[2]);W=mats(p,(0,0,0),yaw)
    A,b_=W['spine'];d=A@V(0,-.30,.46)*curva
    W['manto']=W['spine']
    for n in('head','hat'): W[n]=(W[n][0],W[n][1]+d)   # o pescoco sai para a frente: e isso que faz dele um corcunda
    for x in(() if not hand else (hand,) if isinstance(hand[0],str) else hand): reach(W,x[0],A@V(*x[1])+b_)
    for n,x in(pulso or {}).items(): vira(W,n,*x)
    mp={n:dedos((maos.get(n) if isinstance(maos,dict) else maos) or 'solta',t*1.1,.45,1+i*2) for i,n in enumerate('LR')};L=[];I_={'W':W}
    for ob in(() if not obj else (obj,) if isinstance(obj[1],str) else obj):
        n=ob[1];empunha(W,n,ob[2]);mp[n]=dedos('punho');c,_=palma(W,n,.12);Q=align(V(0,1,0),W['root'][0]@(V(*ob[2])/np.linalg.norm(ob[2])));L.append(put(ob[0],c+Q@V(0,ob[3] if len(ob)>3 else 0,0),R=Q))
    k=np.ones(len(T),bool) if capuz_ else ~(np.isin(Jn,['hat']));o_=np.empty_like(T)
    for j in W:
        i=Jn==j
        if i.any(): o_[i]=(mao(1 if j=='handL' else -1,mp[j[-1]])[0] if j[:4]=='hand' else T[i])@W[j][0].T+W[j][1]
    i=Jn=='manto';o_[i]=_escorre(o_[i],W,W['spine'][0])
    m=M();e=cara(face) if isinstance(face,str) else dict(face);c=(t+.4)%3.7;e['ol']*=1-.95*max(0,1-abs(c-.3)/.09);_boca(m,e);_olhos(m,e,brilho_);F=_escala(np.array(m.t),np.array(m.j))@W['head'][0].T+W['head'][1]
    q=[(o_[k],C[k],E[k]),(F,np.array(m.c),np.array(m.e,float))];j=list(Jn[k])+['head']*len(F)
    for x in _botas(W): q.append(x);j+=['shin']*len(x[2])
    if sacola>.02:
        Rs=A@rot('x',-10-3*math.sin(t*2.6)-vento*20)@rot('z',4*math.sin(t*1.3));x=put(_saco(),A@V(-.10,5.62-.10*sacola,-1.02-1.12*sacola)+b_,s=.92*sacola,R=Rs);q.append(x);al=_alca();q.append((al[0]@A.T+b_,al[1],al[2]));j+=['spine']*(len(x[2])+len(al[2]))
    q+=L;j+=['obj']*sum(len(x[2]) for x in L);r=join(*q);Q=np.eye(3) if R is None else R;g=lambda v:np.asarray(v,float)@Q.T*s+V(*o);I_.update(g=g,juntas=np.array(j),mao={n:g(palma(W,n,.1)[0]) for n in 'LR'});return (g(r[0]),r[1],r[2]),I_
