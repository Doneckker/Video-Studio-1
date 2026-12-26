"""Pecas de duelo (nasceram no video do homem do pote): o homem do pote, a chefe de petalas, petalas, rastro de luz, letras de pedra que racham,
campo de flores, porta de nevoa, parede de riscos e barra de vida. Tudo desenho original."""
import pecas
from objetos import *
from gigantes import *
from povo import FONTE
G.update(
 florada=dict(sun=(-.28,.52,-.78),sunc=(1.55,1.25,1.02,1.1),amb=((.20,.15,.15),(.35,.31,.35)),fog=((1.75,1.42,1.12),.0084,(.80,.52,.46),.95),expo=1.0,bloom=.42),
 florada_noite=dict(sun=(-.28,.52,-.78),sunc=(.52,.40,.44,1.0),amb=((.08,.06,.08),(.15,.13,.18)),fog=((.44,.25,.21),.0092,(.10,.065,.105),.95),expo=1.2,bloom=.6),
 cela=dict(sun=(.25,.85,.40),sunc=(.30,.27,.27,.7),amb=((.050,.040,.045),(.105,.090,.105)),fog=((.055,.038,.040),.0095,(.020,.015,.022),.85),expo=1.32,bloom=.6))
Y_=np.array([0,1.,0])
# ---- o pote e o homem do pote (so o personagem do jogo: nunca mostrar rosto)
BARRO,BARRO2='#b8673a','#8d4a2b'
@unico
def pote():
    """pote de barro liso, de boca para baixo: a boca na origem, o fundo em y=3.3"""
    m=M();a,b=srgb(BARRO),srgb(BARRO2);lathe(m,[(0,1.18),(.17,1.28),(.36,1.17),(.52,1.06),(.98,1.47),(1.62,1.68),(2.2,1.58),(2.78,1.18),(2.98,.93),(3.18,.97),(3.3,.9)],'x',a,seg=14,cap=(0,1),cols=[b,b,a*.9,a,a,a*1.05,a,a,b,b])
    lathe(m,[(.13,1.14),(.14,.01)],'x',srgb('#170d09'),seg=14,cap=(0,0))
    for s in(-1,1):   # duas alcas pequenas
        for p,q in(((1.36,.86),(1.92,1.02)),((1.92,1.02),(1.98,1.50)),((1.98,1.50),(1.60,1.72))): p,q=V(s*p[0],p[1],0),V(s*q[0],q[1],0);d=q-p;box(m,(p+q)/2,(.24,np.linalg.norm(d)+.16,.34),'x',b,align(Y_,d))
    P=lambda y,r,g:V(r*math.sin(math.radians(g)),y,r*math.cos(math.radians(g)));m.tri(P(.0,1.215,24),P(.0,1.215,44),P(.40,1.20,33),srgb('#3a1c10'),'x')   # lasca na borda
    return static(m)
def _pe(m,k,s,j,c):
    """pe descalco com cinco dedos, sola em y=0"""
    lathe(m,[(.30,.36),(.95,.28)],j,c,(k,0,-.10),seg=8);An=[(-.56,.22,.30),(-.34,.33,.58),(.10,.35,.62),(.50,.43,.40),(.86,.47,.27)];R_=[[V(k+x*w,y*h,z) for x,y in((-1,0),(-.9,.6),(-.45,1),(.45,1),(.9,.6),(1,0))] for z,w,h in An]
    for a,b in zip(R_,R_[1:]): [m.quad(a[i],a[(i+1)%6],b[(i+1)%6],b[i],c,j,v=.03) for i in range(6)]
    m.quad(R_[0][0],R_[0][1],R_[0][4],R_[0][5],c,j);m.tri(R_[0][1],R_[0][2],R_[0][3],c,j);m.tri(R_[0][1],R_[0][3],R_[0][4],c,j)
    for i,(x,z,r) in enumerate(((-.31,1.03,.185),(-.07,1.06,.135),(.13,1.00,.125),(.31,.93,.115),(.46,.83,.105))): x=k+s*x;elipsoide(m,(x,r*.86,z),(r*.92,r*.86,r*1.35),j,c*(1.04 if i%2 else 1.),4,7);box(m,(x,r*1.55,z+r*.72),(r*1.0,.05,r*.8),j,srgb('#f0c9a4'),rot('x',24))
@unico
def _homem(cab=False):
    """corpo do homem do pote nas juntas do Donecker. cab: a cabeca sem o pote, para ser vista so de costas"""
    m=M();p=srgb('#cc8c5c');pn,cd=srgb('#b7a37d'),srgb('#7a5a38')
    lathe(m,[(4.4,.80),(4.9,.88),(5.4,.92),(5.95,1.03),(6.35,.98),(6.64,.52)],'spine',p,seg=11,sz=.72);elipsoide(m,(0,5.08,.34),(.64,.50,.40),'spine',p,5,9);[elipsoide(m,(s*.43,5.98,.50),(.43,.30,.24),'spine',p*1.05,4,8) for s in(-1,1)];box(m,(0,5.06,.735),(.09,.12,.05),'spine',p*.45)
    lathe(m,[(6.35,.42),(7.35,.42)],'head',p*.92,seg=8)
    lathe(m,[(3.82,1.0),(4.3,1.02),(4.74,.94)],'hips',pn,seg=11,sz=.82);lathe(m,[(4.56,1.0),(4.76,.99)],'hips',cd,seg=11,sz=.83);box(m,(.22,4.62,.84),(.34,.26,.2),'hips',cd*1.15);[m.quad(V(.18+.10*i,4.55,.92),V(.27+.10*i,4.55,.92),V(.30+.22*i,3.75-.2*i,1.02),V(.20+.22*i,3.72-.2*i,1.02),cd*1.1,'hips') for i in range(2)]
    f=lambda x,y:V(x,y,.86+.10*(4.6-y));m.quad(f(-.52,4.6),f(.46,4.6),f(.52,3.3),f(-.56,3.2),pn*1.08,'hips');[m.tri(f(x,3.32),f(x+.36,3.32),f(x+.16,2.86-.12*i),pn*(1.02 if i else 1.12),'hips') for i,x in enumerate((-.56,-.20,.16))]
    for s,n in((-1,'R'),(1,'L')):
        x,k=s*.56,s*.62;lathe(m,[(2.5,.40),(3.1,.52),(3.9,.54)],'thigh'+n,p,(x,0,0),seg=8);lathe(m,[(3.22,.70),(3.6,.66),(4.36,.58)],'thigh'+n,pn,(x,0,0),seg=9,cap=(0,1))
        for i in range(9): a=2*math.pi*(i+.5)/9;P=lambda r,y,a:V(x+r*math.sin(a),y,r*math.cos(a));m.tri(P(.70,3.24,a-.35),P(.70,3.24,a+.35),P(.73,2.92+.16*(i%3==0),a),pn*(.88 if i%2 else 1.),'thigh'+n)
        lathe(m,[(.62,.27),(1.1,.32),(1.85,.43),(2.4,.40),(2.68,.36)],'shin'+n,p,(k,0,-.03),seg=8);elipsoide(m,(k,2.62,.10),(.38,.32,.36),'shin'+n,p*1.03,4,7);_pe(m,k,s,'foot'+n,p)
        Rz=rot('z',s*13);S=V(s*1.12,6.3,0);at=lambda t:S+Rz@V(0,-t,0);lathe(m,[(-1.22,.30),(-.6,.37),(-.05,.42),(.18,.28)],'arm'+n,p,S,Rz,seg=8);elipsoide(m,at(.02),(.46,.42,.44),'arm'+n,p*1.03,4,7);lathe(m,[(-1.1,.26),(-.5,.33),(-.15,.36),(.08,.30)],'fore'+n,p,at(1.16),Rz,seg=8);lathe(m,[(-1.1,.30),(-.72,.36)],'fore'+n,pn*.9,at(1.16),Rz,seg=8)
        for _ in range(12): box(m,(0,0,0),(1,1,1),'hand'+n,p)
    if cab:
        h=srgb('#2a1c18');elipsoide(m,(0,8.0,.05),(1.12,1.16,1.08),'head',p,7,12);[lathe(m,[(-.09,.2),(0,.3),(.1,.2)],'head',p,(s*1.12,7.85,0),rot('z',90),seg=7) for s in(-1,1)];lathe(m,[(-.3,1.16),(.35,1.16),(.85,.84),(1.12,.2)],'head',h,(0,8.3,-.10),seg=12,cap=(0,1));hp=FONTE['hp']
        for az in range(70,295,17): [spike(m,hp(az,el,.98),hp(az+dr,el-le*52,1.10),.36,'head',h*(1.25 if (az+el)%3==0 else 1),4,.5) for el,le,dr in((34,1.0,4),(4,.9,-5))]
        for az in range(-60,70,20): spike(m,hp(az,58,.98),hp(az+8,24,1.10),.34,'head',h,4,.5)
        for i in range(8): a=i*45;spike(m,hp(a,64,1.0),hp(a+20,78,1.32),.26,'head',h,4,.5)
    return static(m)[0],np.array(m.c),np.array(m.j)
@unico
def catana(fio='#6b2226'):
    """espada curva: punho na origem, ponta para +y, curva para -x"""
    m=M();b,c=srgb('#a9a6b2'),srgb('#e6e2dc');x=lambda y:-.030*max(0,y-1.)**2;w=lambda y:.17*(1 if y<4.9 else 1-(y-4.9)/.95)
    lathe(m,[(-1.0,.13),(.92,.13)],'x',srgb(fio),seg=6);[lathe(m,[(-.85+.3*i,.155),(-.72+.3*i,.155)],'x',srgb('#d9b36a'),seg=6,cap=(0,0)) for i in range(6)];lathe(m,[(.90,.40),(1.02,.42),(1.10,.36)],'x',srgb('#8a6a34'),seg=8);lathe(m,[(-1.08,.16),(-.98,.17)],'x',srgb('#8a6a34'),seg=6)
    ys=[1.05,1.9,2.8,3.7,4.5,5.1,5.8]
    for y0,y1 in zip(ys,ys[1:]):
        for z in(-1,1):
            A,B=(V(x(y)+w(y),y,0) for y in(y0,y1));C_,D_=(V(x(y)-w(y),y,z*.05) for y in(y0,y1));E_,F_=(V(x(y)+w(y)*.25,y,z*.06) for y in(y0,y1));m.quad(E_,F_,D_,C_,b,'x');m.quad(A,B,F_,E_,c,'x')
    return static(m)
def homem(pose,move=(0,0,0),yaw=0,t=0,s=1.,hand=None,maos=None,pulso=None,espadas=None,pote_=1,tomba=(0,0,0),sobe=0.,vira_=None,fase=0.):
    """o homem do pote. espadas={'R':(direcao da lamina[, giro]),...} no espaco dele (x = esquerda dele, y = cima, z = frente); tomba e sobe: o pote solto na cabeca
    pote_=0: sem pote, para ser visto so de costas; 2: so bracos e pernas (camera nos olhos dele). vira_: giro extra do corpo inteiro. Devolve malha e dict(W, g, ponta{R,L}, pote: leva um ponto do pote para o mundo)"""
    T,C,Jn=_homem(not pote_);W=mats(pose,(0,0,0),yaw);I_={'W':W,'ponta':{}};L=[];mp={n:dedos((maos.get(n) if isinstance(maos,dict) else maos) or 'solta',t,.45,i*2.1+fase) for i,n in enumerate('LR')}
    for h in(() if not hand else (hand,) if isinstance(hand[0],str) else hand): reach(W,h[0],W['spine'][0]@V(*h[1])+W['spine'][1])
    for n,x in(pulso or {}).items(): vira(W,n,*x)
    for n,d in(espadas or {}).items():
        d,g=(d[0],d[1]) if isinstance(d[0],(tuple,list,np.ndarray)) else (d,0);d=V(*d);d=d/np.linalg.norm(d);empunha(W,n,d);mp[n]=dedos('punho');c,_=palma(W,n,.12);R=align(Y_,W['root'][0]@d)@rot('y',g);L.append(put(catana('#6b2226' if n=='R' else '#26304a'),c,R=R));I_['ponta'][n]=c+R@V(-.6,5.8,0)
    o=np.empty_like(T)
    for j in J:
        i=Jn==j
        if i.any(): o[i]=(mao(1 if j=='handL' else -1,mp[j[-1]])[0] if j[:4]=='hand' else T[i])@W[j][0].T+W[j][1]
    W['maos']=mp;L.insert(0,(o,C,np.zeros(len(o))));Rp=tomba if isinstance(tomba,np.ndarray) else eul(*tomba);A,b=W['head'];fp_=lambda p:(np.asarray(p,float)@Rp.T+V(0,6.72+sobe,.05))@A.T+b
    if pote_==1: q=pote();L.append((fp_(q[0]),q[1],q[2]))
    if pote_==2: a=L[0];i=~np.isin(Jn,('spine','head'));L[0]=(a[0][i],a[1][i],a[2][i])
    r=join(*L);M_=np.eye(3) if vira_ is None else vira_;mv=V(*move);g=lambda p:np.asarray(p,float)@M_.T*s+mv;I_['g']=g;I_['pote']=lambda p:g(fp_(p));I_['ponta']={n:g(p) for n,p in I_['ponta'].items()};return (g(r[0]),r[1],r[2]),I_
def nivel(pose,yaw=0): return mats(pose,(0,0,0),yaw)['head'][0].T@rot('y',yaw)   # tomba= para o pote ficar reto por mais que o corpo se dobre
CALMO=dict(R=((-.25,-1,.45),0),L=((.25,-1,.45),180))   # espadas baixas, sem pressa
def dourado(q,k=1.,e=1.2,c='#ffb852'):
    """tinge de aliado de luz"""
    if k<=0: return q
    a=tint(q,c,k);return a[0],a[1]*(1+.45*k),np.full(len(q[2]),float(e)) if k>.5 else q[2]
# ---- petalas
VERM=('#c41d28','#8c1320','#e2525a')
def _petala(P,A,S,C,e):
    """uma petala dobrada em cada ponto P, com angulos A e tamanho S"""
    c,s=np.cos(A),np.sin(A);u=np.stack([c[:,0]*c[:,1],s[:,1],s[:,0]*c[:,1]],1);a=np.stack([-s[:,0],0*s[:,0],c[:,0]],1);b=np.cross(u,a);w=a*c[:,2:]+b*s[:,2:];n=np.cross(u,w);S=S[:,None];b0,tp=P-u*S,P+u*S*1.1;l,r=P+(w*.62+n*.30)*S,P+(-w*.62+n*.30)*S
    return np.concatenate([np.stack([b0,l,tp],1),np.stack([b0,tp,r],1)]),np.concatenate([C,C*.8]),np.full(2*len(P),float(e))
def _cores(r,n,cor): return np.array([srgb(c) for c in cor])[r.integers(0,len(cor),n)]*r.uniform(.85,1.2,(n,1))
def petalas(t,n,c0,size,seed=1,cor=VERM,sz=.17,vento=(1.3,-1.,.3),e=0.):
    """petalas soltas no vento dentro de uma caixa de tamanho size em volta de c0"""
    if n<1: return None
    r=np.random.default_rng(seed);z=V(*size);p=r.random((n,3));v=r.uniform(.6,1.3,(n,1));f=r.uniform(0,6.28,(n,3));q=((p+V(*vento)*t*v/z)%1-.5)*z+V(*c0)+.4*np.sin(t*np.array([1.7,1.1,1.4])+f);A=f+t*r.uniform(-2.6,2.6,(n,3))
    return _petala(q,A,sz*r.uniform(.6,1.4,n),_cores(r,n,cor),e)
def rodamoinho(t,n,o,r0,alto,seed=2,cor=VERM,sz=.17,vel=2.,e=0.,abre=.5):
    """petalas girando em coluna em volta de o"""
    r=np.random.default_rng(seed);h=(r.random(n)+t*.12*r.uniform(.6,1.4,n))%1;a=r.uniform(0,6.28,n)+t*vel*r.uniform(.7,1.3,n);R=r0*(.55+abre*h+.35*r.random(n));P=V(*o)+np.stack([R*np.cos(a),h*alto,R*np.sin(a)],1);return _petala(P,r.uniform(0,6.28,(n,3))+t*3,sz*r.uniform(.6,1.4,n)*np.clip(np.minimum(h,1-h)*8,0,1),_cores(r,n,cor),e)
def vira_petalas(q,k,t,n=700,seed=3,rumo_=(5,3.5,2),cor=VERM,sz=.24,e=.0):
    """a malha se desfaz em petalas, de cima para baixo. k 0..1"""
    if k<=0: return q
    r=np.random.default_rng(seed);c=q[0].mean(1);h=(c[:,1]-c[:,1].min())/max(1e-6,np.ptp(c[:,1]));v=np.clip((k*1.55-.45*(1-h)-.12*r.random(len(c)))/.35,0,1);i=v<1;z=(1-v[i])[:,None,None];T=(q[0][i]-c[i][:,None])*z+c[i][:,None];L=[(T,q[1][i],q[2][i])]
    j=r.integers(0,len(c),n);x=np.clip((k*1.55-.45*(1-h[j])-.12*r.random(n))/1.1,0,1);m=x>0
    if m.any(): j,x=j[m],x[m][:,None];d=r.normal(0,1,(n,3))[m];P=c[j]+V(*rumo_)*x**1.2*(.6+.8*r.random((n,1))[m])+d*2.4*x+np.stack([np.sin(x[:,0]*7+d[:,0]*3),np.cos(x[:,0]*6+d[:,1]*3)*.6,np.sin(x[:,0]*5+d[:,2]*3)],1)*1.6*x;L.append(_petala(P,d*2+t*3,sz*np.clip(x[:,0]*9,0,1)*r.uniform(.6,1.5,n)[m],_cores(r,len(j),cor),e))
    return join(*L)
# ---- a chefe: silhueta escura com gola de lirio, vestido em tiras e lamina longa
@unico
def _dama():
    m=M();c,c2,v=srgb('#20141c'),srgb('#33202c'),srgb('#4c1620');elipsoide(m,(0,7.72,.05),(.54,.72,.58),'head',c2,6,9);spike(m,(0,7.95,-.05),(0,8.5,-2.9),.78,'head',c,8,.95);spike(m,(0,7.6,-.2),(0,6.6,-2.3),.60,'head',c,7,.8)
    for x,h,z in((-.52,1.0,.12),(-.28,1.55,.0),(0,1.95,-.1),(.28,1.55,.0),(.52,1.0,.12)): spike(m,(x,8.15,z),(x*2.1,8.2+h,z-.55),.13,'head',c2,4,.7)
    lathe(m,[(6.3,.22),(7.3,.22)],'head',c2,seg=7)
    for i in range(10):   # gola de lirio: aberta na frente
        a=math.radians(48+i*29.4);P=lambda r,y,a:V(r*math.sin(a),y,.85*r*math.cos(a));w=.27;[m.tri(*q,v*(1.1 if i%2 else .8),'spine') for q in((P(.42,6.45,a-w),P(.42,6.45,a+w),P(1.02,7.05,a+w*.9)),(P(.42,6.45,a-w),P(1.02,7.05,a+w*.9),P(1.02,7.05,a-w*.9)),(P(1.02,7.05,a-w*.9),P(1.02,7.05,a+w*.9),P(1.72,7.75+.25*(i%2),a)))]
    lathe(m,[(4.4,.56),(4.95,.44),(5.7,.66),(6.25,.72),(6.6,.30)],'spine',c,seg=9,sz=.70);lathe(m,[(4.45,.62),(4.8,.52)],'spine',v,seg=9,sz=.74,cap=(0,0))
    for s,n in((-1,'R'),(1,'L')):
        Rz=rot('z',s*13);S=V(s*1.12,6.3,0);at=lambda t:S+Rz@V(0,-t,0);lathe(m,[(-1.22,.17),(-.1,.24),(.1,.16)],'arm'+n,c2,S,Rz,seg=7);lathe(m,[(-1.1,.18),(-.2,.22),(.05,.17)],'fore'+n,c,at(1.16),Rz,seg=7);spike(m,at(.95),at(1.35)+V(s*.55,.25,-.5),.2,'fore'+n,v,4,.6);box(m,(s*.86,6.36,0),(.62,.24,.42),'spine',c2,rot('z',-s*8))
        spike(m,at(-.05)+V(-s*.1,0,0),at(-.1)+V(s*1.05,.42,-.35),.36,'arm'+n,c,5,.6)
        for _ in range(12): box(m,(0,0,0),(1,1,1),'hand'+n,c2)
    return static(m)[0],np.array(m.c),np.array(m.j)
@unico
def lamina_longa():
    """a lamina dela: punho na origem, ponta para +y, fina e comprida, com o fio aceso"""
    m=M();x=lambda y:-.012*max(0,y-1.)**2;w=lambda y:.15*(1 if y<7.4 else max(0,1-(y-7.4)/1.4));lathe(m,[(-1.5,.09),(1.0,.10)],'x',srgb('#3a1a20'),seg=6);[spike(m,(0,1.0,0),(s*.75,1.55,0),.14,'x',srgb('#6b2a30'),4,.6) for s in(-1,1)];ys=[1.,2.4,3.8,5.2,6.4,7.4,8.8];n=len(m.t)
    for z in(-1,1): [m.quad(V(x(a)-w(a),a,z*.04),V(x(b)-w(b),b,z*.04),V(x(b)+w(b)*.3,b,z*.05),V(x(a)+w(a)*.3,a,z*.05),srgb('#8d7f88'),'x') for a,b in zip(ys,ys[1:])]
    n2=len(m.t)
    for z in(-1,1): [m.quad(V(x(a)+w(a)*.3,a,z*.05),V(x(b)+w(b)*.3,b,z*.05),V(x(b)+w(b)*1.15,b,0),V(x(a)+w(a)*1.15,a,0),srgb('#ffe9d2'),'x') for a,b in zip(ys,ys[1:])]
    q=static(m);q[2][n2:]=1.35;return q
def _tira(P,L,cor,ponta=1):
    """faixa de pano pelos pontos P, com meia largura L (vetor por ponto)"""
    m=[];c=[]
    for i in range(len(P)-1):
        a,b,d,e=P[i]-L[i],P[i]+L[i],P[i+1]+L[i+1],P[i+1]-L[i+1];m+=[[a,b,d],[a,d,e]];c+=[cor*(1-.05*(i%2)),cor*(.92-.05*(i%2))]
    return m,c
def dama(pose,move=(0,0,0),yaw=0,t=0,s=1.6,hand=None,espada=(-.35,-1,.35),giro=0,vento=1.,vira_=None,maos=None):
    """a chefe, sempre em silhueta. espada: direcao da lamina no espaco dela (None = sem). Devolve malha e dict(W, g, ponta, mao)"""
    T,C,Jn=_dama();W=mats(pose,(0,0,0),yaw);I_={'W':W};L=[];mp={n:dedos((maos or {}).get(n,'solta'),t,.4,i) for i,n in enumerate('LR')}
    for h in(() if not hand else (hand,) if isinstance(hand[0],str) else hand): reach(W,h[0],W['spine'][0]@V(*h[1])+W['spine'][1])
    if espada is not None: d=V(*espada);d/=np.linalg.norm(d);empunha(W,'R',d);mp['R']=dedos('punho');c,_=palma(W,'R',.12);R=align(Y_,W['root'][0]@d)@rot('y',giro);L.append(put(lamina_longa(),c,s=.86,R=R));I_['ponta']=c+R@V(-.7,8.8,0)*.86;I_['mao']=c
    o=np.empty_like(T)
    for j in J:
        i=Jn==j
        if i.any(): o[i]=(mao(1 if j=='handL' else -1,mp[j[-1]])[0]*1. if j[:4]=='hand' else T[i])@W[j][0].T+W[j][1]
    Rh,bh=W['hips'];Rr=W['root'][0];Rs,bs=W['spine'];TT,CC=[],[];cs=[srgb(c) for c in('#1d131b','#2a1922','#3c131c')]
    for i in range(15):   # vestido em tiras
        a=2*math.pi*(i+.5)/15;v=np.linspace(0,1,7);r=.50+1.50*v**1.25+.12*np.sin(t*2.4+i*2.1)*v*vento;y=4.85-4.75*v-(.0 if i%3 else -.5)*v**4;top=np.stack([r*math.sin(a),y,.85*r*math.cos(a)-(.9*vento*v**1.6)*(1+.25*np.sin(t*2.+v*4+i))],1);A=top@Rh.T+bh;B=top@Rr.T;k=np.clip(v*1.5,0,1)[:,None];P=A*(1-k)+B*k;P[:,1]=np.maximum(P[:,1],.05);n_=Rr@V(math.cos(a),0,-.85*math.sin(a));w=(.135+.30*v)*np.where(v>.95,.05,1);x,c=_tira(P,n_[None]*w[:,None],cs[i%3]);TT+=x;CC+=c
    for i,(x0,y0,l,f) in enumerate(((-.5,6.5,7.5,0),(.5,6.5,7.,1.7),(-.2,7.6,6.2,3.1),(.25,6.0,5.4,4.4))):   # fitas longas nas costas
        v=np.linspace(0,1,10);P=np.stack([x0*(1+1.3*v)+.55*np.sin(t*1.9*vento**.5+f+v*5)*v,y0-l*.62*v+.5*np.sin(t*2.3+f+v*4)*v,-.45-l*.72*v*(.45+.55*min(1.4,vento))],1);P=P@Rs.T*(1-v[:,None])+P@Rr.T*v[:,None]+bs*(1-v[:,None]);P[:,1]=np.maximum(P[:,1],.08);n_=Rr@V(.92,.0,.3);x,c=_tira(P,n_[None]*(.20*(1-v**3)+.02)[:,None],cs[2]*1.25);TT+=x;CC+=c
    q=join((o,C,np.zeros(len(o))),(np.array(TT),np.array(CC),np.zeros(len(CC))),*L);M_=np.eye(3) if vira_ is None else vira_;mv=V(*move);g=lambda p:np.asarray(p,float)@M_.T*s+mv;I_['g']=g
    for n in('ponta','mao'):
        if n in I_: I_[n]=g(I_[n])
    return (g(q[0]),q[1],q[2]),I_
# ---- golpe: rastro de luz em arco
def talho(o,R,r,a0,a1,x,dur=.30,cor='#ffb070',larg=.9,e=2.4,n=20):
    """rastro de um golpe, no plano xy de R, de a0 a a1 graus, raio r. x = segundos desde que comecou"""
    if x<0: return None
    h,b=livre(x/(dur*.55)),livre((x-dur*.30)/(dur*1.25))
    if h-b<.015: return None
    f=np.linspace(0,1,n+1);a=np.radians(a0+(a1-a0)*(b+(h-b)*f));w=larg*f**.7*(1-f**9)*(1-.6*b);d=np.stack([np.cos(a),np.sin(a),0*a],1)@np.asarray(R).T;O=V(*o);T,C=[],[]
    for k,(p,q,c) in enumerate(((.30,1.,cor),(.12,.42,'#fff4e2'))):
        A,B=O+d*(r+w*p)[:,None],O+d*(r-w*q)[:,None]
        z=np.asarray(R)[:,2]*.03*k;A,B=A+z,B+z;T+=[np.stack([A[:-1],A[1:],B[1:]],1),np.stack([A[:-1],B[1:],B[:-1]],1)];C.append(np.tile(srgb(c),(2*n,1)))
    T=np.concatenate(T);return T,np.concatenate(C),np.full(len(T),float(e))
def olha_para(eye,p,giro=0):
    """rotacao com o plano xy virado para a camera"""
    f,r,u=eixos(eye,p);return np.stack([r,u,-f],1)@rot('z',giro)
# ---- letras de pedra: qualquer texto vira malha, inteira ou ja partida em cacos
def _contornos(mk,eps):
    c,_=cv2.findContours((mk>127).astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);return [p for p in(cv2.approxPolyDP(q,eps,True)[:,0].astype(float) for q in c) if len(p)>2]
def _trapezios(polis):
    """cobre os poligonos (com furos) de trapezios: exato, sem serrilhado"""
    E_=[(p[i],p[(i+1)%len(p)]) for p in polis for i in range(len(p)) if p[i][1]!=p[(i+1)%len(p)][1]];ys=np.unique(np.concatenate([p[:,1] for p in polis]));T=[]
    for y0,y1 in zip(ys,ys[1:]):
        ym=(y0+y1)/2;X=[]
        for a,b in E_:
            if min(a[1],b[1])<ym<max(a[1],b[1]): f=lambda y:a[0]+(b[0]-a[0])*(y-a[1])/(b[1]-a[1]);X.append((f(ym),f(y0),f(y1)))
        X.sort()
        for (_,a0,a1),(_,b0,b1) in zip(X[::2],X[1::2]): T+=[[(a0,y0),(b0,y0),(b1,y1)],[(a0,y0),(b1,y1),(a1,y1)]]
    return T
@unico
def letras(txt,h=3.,prof=.8,cor='#8f8580',cacos=0,seed=1,e=0.,cor2=None):
    """texto em pe no plano xy, centrado em x, com o pe em y=0 e a frente em +z. cacos=0: uma malha; n: lista de (malha, centro) partida em n cacos por letra"""
    f=ImageFont.truetype(os.path.join(ROOT,'public/fonts/Cinzel-Variable.ttf'),300);f.set_variation_by_axes([900]);x0,y0,x1,y1=f.getbbox(txt);w,H_=x1-x0+8,y1-y0+8;im=Image.new('L',(w,H_),0);ImageDraw.Draw(im).text((4-x0,4-y0),txt,font=f,fill=255);mk=np.asarray(im);k=h/(H_-8);r=np.random.default_rng(seed);c=srgb(cor);c2=srgb(cor2) if cor2 else c*.62;P_=lambda p,z:V((p[0]-w/2)*k,(H_-4-p[1])*k,z);S=[]
    if cacos:
        n=max(3,int(cacos*len(txt.replace(' ',''))));s=np.stack([r.uniform(0,w,n),r.uniform(0,H_,n)],1);yy,xx=np.mgrid[0:H_,0:w];D_=((xx[...,None]-s[:,0])**2+(yy[...,None]-s[:,1])**2).argmin(-1);S=[np.where(D_==i,mk,0).astype(np.uint8) for i in range(n)]
    else: S=[mk]
    R_=[]
    for q in S:
        ps=_contornos(q,1.3)
        if not ps: continue
        m=M();kk=c*r.uniform(.92,1.10)
        for t_ in _trapezios(ps): m.tri(*[P_(p,prof/2) for p in t_],kk,'x',e)
        for p in ps:
            for i in range(len(p)): a,b=p[i],p[(i+1)%len(p)];m.quad(P_(a,prof/2),P_(b,prof/2),P_(b,-prof/2),P_(a,-prof/2),c2,'x',e*.6)
        g=static(m);R_.append((g,g[0].reshape(-1,3).mean(0)))
    return R_ if cacos else R_[0][0]
def racham(L,x,o,yaw=0,centro=(0,0),forca=1.,cai_=1.,seed=4,frest=1.,chao_=0.,espera=0.):
    """os cacos de letras(...,cacos=n): x = segundos desde a pisada em centro (x,y da palavra). frest: abre as rachas; cai_: quanto desaba; espera: quanto as rachas ficam antes de desabar"""
    r=np.random.default_rng(seed);R=rot('y',yaw);S=[]
    for q,c in L:
        d=c[:2]-V(*centro);l=np.linalg.norm(d)+1e-6;at=max(0,x-l*.035);k=livre(at/.10)*frest;g=r.normal(0,1,3);v=V(d[0]/l*2.4+g[0]*.6,1.2+abs(g[1])*1.4,abs(g[2])*2.+.6)*forca;y=max(0,at-.05-.02*l-espera)*cai_;off=V(d[0]/l*.07,d[1]/l*.05,.05*g[2])*k+v*y+V(0,-15*y*y,0);dy=c[1]+off[1]-(chao_+.25)
        if dy<0: off=off+V(0,-dy,0);y=min(y,.55)
        Q=eul(*(g*70*y)) if y>0 else eul(*(g*2.2*k));S.append((((q[0]-c)@Q.T+c+off)@R.T+V(*o),q[1],q[2]))
    return join(*S)
# ---- lugares
def _raiz(m,P,r0,r1,c,n=12,seg=7):
    """tronco curvo por uma lista de pontos"""
    q=[poly(P,i/n) for i in range(n+1)];w=[r0+(r1-r0)*i/n for i in range(n+1)]
    for i in range(n): d=q[i+1]-q[i];L=np.linalg.norm(d);lathe(m,[(-.05*L,w[i]),(L*1.02,w[i+1])],'x',c,q[i],align(Y_,d),seg=seg,cap=(0,0))
@unico
def campo_flores(n=2600,cor='#8a7f63'):
    """campo de flores claras, com arcos de raiz gigantes no fundo e um circulo de luz em z=-150"""
    g=static(ground(cor,150,52,33,.16,16));r=np.random.default_rng(6);R=2.2+58*r.random(n)**1.25;a=r.uniform(0,6.28,n);P=np.stack([R*np.sin(a),r.uniform(.22,.62,n),R*np.cos(a)],1);s=r.uniform(.20,.40,n)*(1+R/55);b=r.uniform(0,6.28,n);T,C=[],[];K=np.array([srgb(c) for c in('#f3e8d6','#f3d9cc','#e9e2e4','#e6b9a8')])[r.integers(0,4,n)]
    for i in range(4): f=b+i*math.pi/2;tip=P+np.stack([np.sin(f)*s,.10+0*s,np.cos(f)*s],1);l=P+np.stack([np.sin(f+.55)*s*.62,.03+0*s,np.cos(f+.55)*s*.62],1);q=P+np.stack([np.sin(f-.55)*s*.62,.03+0*s,np.cos(f-.55)*s*.62],1);T+=[np.stack([P,l,tip],1),np.stack([P,tip,q],1)];C+=[K,K*.88]
    st=np.stack([P,P*[1,0,1]+[.05,-.1,0],P*[1,0,1]+[-.05,-.1,.03]],1);T.append(st);C.append(np.tile(srgb('#5f6a3c'),(n,1)));T=np.concatenate(T);m=M();c=srgb('#a39488');n2=900;a=r.uniform(0,6.28,n2);q=2.5+50*r.random(n2)**1.2;B=np.stack([q*np.sin(a),-.05+0*q,q*np.cos(a)],1);h=r.uniform(.4,1.1,n2);T2=np.stack([B+np.stack([.07+0*h,0*h,0*h],1),B-np.stack([.07+0*h,0*h,0*h],1),B+np.stack([r.uniform(-.3,.3,n2),h,r.uniform(-.3,.3,n2)],1)],1);C2=np.tile(srgb('#6f7a45'),(n2,1))*r.uniform(.7,1.3,(n2,1))
    for P_,w in(([V(-62,-4,-78),V(-46,34,-88),V(-8,52,-96),V(26,38,-92),V(34,-4,-84)],5.),([V(20,-4,-58),V(40,24,-66),V(66,30,-74),V(90,-4,-80)],4.),([V(-98,-4,-58),V(-80,26,-60),V(-54,22,-64),V(-44,-4,-62)],3.6),([V(-120,-4,-104),V(-60,72,-116),V(30,84,-120),V(104,30,-112),V(116,-4,-104)],6.)): _raiz(m,P_,w,w*.55,c)
    for i in range(16): a=i*.42+r.uniform(-.1,.1);x,z=46*math.sin(a),46*math.cos(a);rock(m,(x*r.uniform(.9,1.4),-.4,z*r.uniform(.9,1.4)),r.uniform(1.,2.6),'#8f8279')
    return join(g,(T,np.concatenate(C),np.zeros(len(T))),(T2,C2,np.zeros(n2)),static(m))
def sol_branco(o=(0,26,-150),r=30,e=1.5,cor='#fff1dc'):
    m=M();o=V(*o);k=srgb(cor)
    for i in range(28): a,b=i*math.pi/14,(i+1)*math.pi/14;m.tri(o,o+r*V(math.cos(a),math.sin(a),0),o+r*V(math.cos(b),math.sin(b),0),k,'x')
    return lum(static(m),max(2.01,e) if e>=2 else e)
@unico
def _arco_porta(w=7.,h=11.,cor='#7d7068'):
    m=M();c=srgb(cor);r=don.rng
    for s in(-1,1):
        y=0
        while y<h-w*.35: k=r.uniform(1.3,2.);box(m,(s*(w/2+.75),y+k/2,0),(1.5*r.uniform(.94,1.08),k-.06,2.2*r.uniform(.94,1.06)),'x',c*r.uniform(.85,1.15));y+=k
        lathe(m,[(0,1.2),(.4,1.2),(.6,.9)],'x',c*1.1,(s*(w/2+.75),-.1,0),seg=8)
    n=9
    for i in range(n): a0=math.pi*i/n;a=math.pi*(i+.5)/n;q=V((w/2+.75)*math.cos(a),h-w*.35+(w*.42)*math.sin(a),0);d=V(-math.sin(a)*(w/2+.75),w*.42*math.cos(a),0);box(m,q,(1.55,np.linalg.norm(d)*math.pi/n+.12,2.3),'x',c*r.uniform(.88,1.15),align(Y_,d))
    return static(m)
def porta_nevoa(t,o=(0,0,0),yaw=0,w=7.,h=11.,k=1.,e=1.15,onda=0.,cor=('#ffd98e','#fff4d6','#e8a24a')):
    """arco de pedra com um pano de nevoa dourada. k: quanto da nevoa existe; onda: tremor de quando alguem passa"""
    L=[put(_arco_porta(w,h),o,yaw)]
    if k>.02:
        nx,ny=10,14;x=np.linspace(-w/2,w/2,nx+1);y=np.linspace(0,1,ny+1);top=h-w*.35+w*.42*np.sqrt(np.maximum(0,1-(x/(w/2+.3))**2));X=np.tile(x,(ny+1,1));Y=y[:,None]*top[None];Z=.22*np.sin(X*1.3+t*1.7+Y*.6)+.16*np.sin(Y*1.1-t*2.3)+onda*.8*np.sin(np.hypot(X,Y-4)*2-t*16)*np.exp(-np.hypot(X,Y-4)*.25);P=np.stack([X,Y,Z],-1);a,b,c,d=P[:-1,:-1],P[:-1,1:],P[1:,1:],P[1:,:-1];T=np.stack([np.stack([a,b,c],2),np.stack([a,c,d],2)],2).reshape(-1,3,3);q=T.mean(1);v=.5+.5*np.sin(q[:,0]*1.1+np.sin(q[:,1]*.7+t*1.1)*1.6-q[:,1]*.8+t*1.9);u=.5+.5*np.sin(q[:,1]*1.7-t*2.6+q[:,0]*.7);K=[srgb(c_) for c_ in cor];C=(K[0]*(1-v[:,None])+K[1]*v[:,None])*(1-.45*u[:,None])+K[2]*.45*u[:,None]
        L.append(put((T,C*k,np.full(len(T),float(e))),o,yaw))
    return join(*L)
def vapor(o,t,n=26,larg=6.,alto=9.,seed=5,cor='#ffe2a6',sz=.09,frente=3.): return motes(t,n,(o[0],o[1]+alto/2,o[2]+frente/2),(larg,alto,frente),seed,cor,sz,.8,2.2,.6)
# ---- parede de riscos: cada risco e uma vitoria
def lugar_risco(i,col=25,passo=(1.62,1.62),sobe=False):
    """centro (x, y) do risco i de riscos()"""
    g,k=i//5,i%5;return ((g%col)-(col-1)/2)*passo[0]+(-.42+.27*k if k<4 else 0),(g//col)*passo[1]*(1 if sobe else -1)
@unico
def muro(x0=-24,x1=24,y1=78,cor='#6f6259'):
    """parede lisa de pedra em z=0, com chao de laje na frente"""
    m=M();blocos(m,x0,x1,-.4,y1,0,cor,5,None,(1.7,2.5),(3.,5.4));c=srgb('#574c47');r=np.random.default_rng(3)
    for i in range(16):
        for j in range(11): x,z=-28+3.6*i,.1+3.6*j;k=c*r.uniform(.84,1.14);m.quad(V(x+.05,0,z+3.55),V(x+3.55,0,z+3.55),V(x+3.55,0,z+.05),V(x+.05,0,z+.05),k,'x',v=.03)
    m.quad(V(-40,-.06,60),V(40,-.06,60),V(40,-.06,0),V(-40,-.06,0),c*.45,'x');m.quad(V(x0,-.4,-.12),V(x1,-.4,-.12),V(x1,y1,-.12),V(x0,y1,-.12),srgb(cor)*.35,'x');return static(m)
def riscos(n,col=25,passo=(1.62,1.62),z=0.,cor='#e9d9bd',seed=3,ultimo=1.,al=1.,sobe=False):
    """n riscos de giz e entalhe no plano z, crescendo da esquerda para a direita e de cima para baixo (sobe=True: de baixo para cima), com x=0 no centro e y=0 na primeira linha. ultimo: quanto do ultimo risco ja foi feito"""
    n=int(n)
    if n<1: return None
    i=np.arange(n);g,k=i//5,i%5;gx,gy=g%col,g//col;r=np.random.default_rng(seed).random((max(n,5000),4))[:n];dx,dy=passo;x0=(gx-(col-1)/2)*dx;y0=gy*dy*(1 if sobe else -1)
    a=np.where(k[:,None]<4,np.stack([x0-.42+.27*k+.07*(r[:,0]-.5),y0+.52+.10*(r[:,1]-.5)],1),np.stack([x0-.62,y0-.30+.1*(r[:,1]-.5)],1));b=np.where(k[:,None]<4,np.stack([x0-.42+.27*k+.10*(r[:,2]-.5),y0-.52+.10*(r[:,3]-.5)],1),np.stack([x0+.62,y0+.34+.1*(r[:,3]-.5)],1))
    if ultimo<1: b[-1]=a[-1]+(b[-1]-a[-1])*max(.02,ultimo)
    d=b-a;l=np.linalg.norm(d,axis=1,keepdims=True)+1e-6;q=np.stack([-d[:,1],d[:,0]],1)/l*.055;Z=np.full((n,1),z+.03);p=lambda u:np.concatenate([u,Z],1);m_=(a+b)/2
    T=np.concatenate([np.stack([p(a),p(m_+q),p(b)],1),np.stack([p(a),p(b),p(m_-q)],1)]);C=np.tile(srgb(cor)*al,(2*n,1))*np.tile(.8+.4*r[:,:1],(2,1));return T,C,np.zeros(2*n)
# ---- barra de vida: desenho nosso, na tela
def barra(im,k,atraso=None,y=250,nome=None,al=1.,treme=0.,cura=0.,larg=820,t=0,morta=0.):
    """k: vida de 0 a 1; atraso: o pedaco claro que demora a sumir; cura 0..1: brilho dourado na parte que esta enchendo"""
    if al<.02: return im
    s=pecas.W/1080;X=(1080-larg)/2+treme*math.sin(t*71);h=30;y=y+treme*.6*math.cos(t*63);o=im.copy();R=lambda a,b,c,d,cor:cv2.rectangle(o,(int(round(a*s*16)),int(round(b*s*16))),(int(round(c*s*16)),int(round(d*s*16))),cor,-1,cv2.LINE_AA,4)
    o=o.astype(np.float32).copy();P=lambda pts,cor:cv2.fillPoly(o,[np.round(np.array(pts,float)*s*16).astype(np.int32)],cor,cv2.LINE_AA,4)
    P([(X-22,y),(X,y-h/2-9),(X+larg,y-h/2-9),(X+larg+22,y),(X+larg,y+h/2+9),(X,y+h/2+9)],(150,104,44));P([(X-15,y),(X+2,y-h/2-5),(X+larg-2,y-h/2-5),(X+larg+15,y),(X+larg-2,y+h/2+5),(X+2,y+h/2+5)],(24,13,12));R(X,y-h/2,X+larg,y+h/2,(46,18,20))
    if atraso is not None and atraso>k: R(X,y-h/2,X+larg*atraso,y+h/2,(236,190,110))
    if k>.002:
        c=np.array((190,26,34))*(1-.75*cura)+np.array((255,196,92))*.75*cura;R(X,y-h/2,X+larg*k,y+h/2,tuple(float(v) for v in c));R(X,y-h/2,X+larg*k,y-h/2+9,tuple(float(v) for v in np.minimum(255,c*1.0+48)))
        if cura>.02: R(X+larg*k-10,y-h/2-4,X+larg*k+5,y+h/2+4,(255,244,214))
    for i in range(1,8): R(X+larg*i/8-1.5,y+h/2-9,X+larg*i/8+1.5,y+h/2,(24,13,12))
    im=im*(1-al)+o*al
    if nome: im=pinta(im,mascara(nome,int(y-62),58)[1],(12,6,5),.85*al);im=pinta(im,mascara(nome,int(y-62),58)[0],(250,228,196),al)
    return im
# ---- o chapeu solto (o Donecker tira da cabeca com sem=('hat',)) e o polegar
@unico
def chapeu():
    """o chapeu de palha dele, com a boca na origem"""
    if 'b' not in don._c: posed(idle(0))
    T,C,Jn,E=don._c['b'];i=Jn=='hat';return T[i]-V(0,8.92,-.02),C[i],E[i]
def no_chapeu(W,sobe=0.,tomba=(0,0,0),q=None,frente=0.,y=8.92):
    """poe uma peca (padrao: o chapeu) na cabeca de W, com a boca em y"""
    q=chapeu() if q is None else q;A,b=W['head'];return (q[0]@eul(*tomba).T+V(0,y+sobe,-.02+frente))@A.T+b,q[1],q[2]
def no_ar(pose,centro,giro=(0,0,0),yaw=0):
    """corpo solto no ar, girando em volta da barriga: devolve a pose e o lugar para posed()/homem()"""
    p=dict(pose);p['root']=giro;return p,V(*centro)-rot('y',yaw)@eul(*giro)@V(0,5.2,0)
def de_brucos(t,cab=-72,bra=(1.,1.),**k):
    """estatelado de barriga no chao, com a cabeca para a frente (+z) e o queixo no chao. Usar com move y=.95"""
    d={'root':(86,0,0),'head':(cab,0,0),'armL':(-158*bra[0]-8,0,-30),'armR':(-158*bra[1]-8,0,30),'foreL':(-34,0,0),'foreR':(-34,0,0),'thighL':(4,0,13),'thighR':(-6,0,-15),'shinL':(9,0,0),'shinR':(24,0,0),'footL':(45,0,0),'footR':(45,0,0),'spine':(-6,0,0)};d.update(k);return d
MAOS['polegar']=don._mp((92,)*8,0,'aberto')
# ---- objetos das cenas
@unico
def microfone():
    """microfone antigo de radio: cabo na origem, cabeca em y=1.75"""
    m=M();p,e=srgb('#c9c4bd'),srgb('#3a3338');lathe(m,[(-1.3,.17),(.9,.21)],'x',e,seg=8);lathe(m,[(.88,.27),(1.05,.30)],'x',srgb('#c08a3a'),seg=9);lathe(m,[(1.05,.26),(1.22,.52),(1.72,.60),(2.22,.50),(2.42,.24)],'x',p,seg=10)
    for y in(1.34,1.72,2.1): lathe(m,[(y-.05,.625),(y+.05,.625)],'x',e,seg=10,cap=(1,1))
    for i in range(5): a=i*math.pi/5;box(m,(0,1.74,0),(1.26*abs(math.cos(a))+.08,1.0,.05),'x',e*1.2,rot('y',math.degrees(a)))
    return static(m)
@unico
def pedra_banco():
    """pedra baixa e chata: quem senta com sitp() fica com o assento em y=1.2"""
    m=M();c=srgb('#857870');lathe(m,[(-.3,1.75),(.55,1.9),(1.05,1.7),(1.22,1.35)],'x',c,seg=9,sz=.85);lathe(m,[(-.3,.8),(.35,.75),(.55,.4)],'x',c*.88,(1.9,0,.7),rot('y',30),seg=6);return static(m)
@unico
def _engradado():
    m=M();c,d=srgb('#9a6b3c'),srgb('#6d4726');w,h,p=4.2,2.4,2.8
    for z in(-p/2,p/2): [box(m,(0,.42+.78*i,z),(w,.72,.16),'x',c*(1+.07*(i%2))) for i in range(3)];[box(m,(s*(w/2-.2),h/2,z*1.05),(.36,h,.16),'x',d) for s in(-1,1)]
    for x in(-w/2,w/2): [box(m,(x,.42+.78*i,0),(.16,.72,p),'x',c*(1-.06*(i%2))) for i in range(3)]
    box(m,(0,.10,0),(w-.2,.12,p-.2),'x',d*.8);t=M();[box(t,(0,.1,-p/2+.36+.70*i),(w+.2,.18,.66),'x',c*(1.05-.06*(i%2))) for i in range(4)];[box(t,(s*(w/2-.3),.24,0),(.34,.12,p+.2),'x',d) for s in(-1,1)]
    f=srgb('#b3202a');box(t,(0,.22,0),(.62,.10,p+.34),'x',f);[t.tri(V(0,.3,0),V(s*1.0,.95,.45),V(s*1.15,.5,-.4),f*(1.1 if s>0 else .9),'x') for s in(-1,1)];[box(m,(0,h/2,z*1.1),(.62,h,.05),'x',f) for z in(-p/2,p/2)];return static(m),static(t)
def engradado(o,ab=0.,yaw=0,s=1.,R=None):
    """caixa de madeira com fita vermelha, frente para +z (4.2 x 2.4 x 2.8). ab: graus de tampa aberta, para tras"""
    a,t=_engradado();t=xf(t,rot('x',-ab),(0,0,0),(0,0,-1.4));return put(join(a,(t[0]+V(0,2.4,0),t[1],t[2])),o,yaw,s,R=R)
@unico
def espada_partida():
    """o cabo com metade da lamina, e a ponta que caiu"""
    q=espadao();c=q[0][:,:,1];a=np.clip(q[0],None,None).copy();r=np.random.default_rng(2);a[:,:,1]=np.minimum(a[:,:,1],3.6+.5*(a[:,:,0]>0));k=c.min(1)<3.6;b=q[0].copy();b[:,:,1]=np.maximum(b[:,:,1],4.0+.4*(b[:,:,0]>0));j=c.max(1)>4.4;return (a[k],q[1][k],q[2][k]),(b[j]-V(0,6,0),q[1][j],q[2][j])
@unico
def pote_dentro():
    """o pote visto por dentro: a borda na origem"""
    m=M();a=srgb('#5a3018');lathe(m,[(.02,1.17),(.36,1.06),(.52,.98),(.98,1.36),(1.62,1.56),(2.2,1.46),(2.78,1.06),(3.1,.05)],'x',a,seg=20,cap=(0,0),cols=[a*2.6,a*1.9,a*1.2,a*.55,a*.34,a*.24,a*.18,a*.15]);return static(m)
def no_chao(t,**k):
    """sentado no chao, pernas esticadas para a frente e corpo caido"""
    d={'bob':-4.05,'spine':(26,0,0),'head':(30+2*math.sin(t*.9),0,0),'thighL':(-84,0,13),'thighR':(-72,0,-15),'shinL':(12,0,0),'shinR':(46,0,0),'footL':(8,0,0),'footR':(0,0,0),'armL':(-20,0,12),'armR':(-20,0,-12),'foreL':(-26,0,0),'foreR':(-26,0,0)};d.update(k);return d
def abre_visao(q,eye,alvo,r=1.5):
    """tira os pedacinhos soltos (petalas) que passariam entre a camera e o rosto"""
    if q is None: return None
    eye,alvo=V(*eye),V(*alvo);d=alvo-eye;L=np.linalg.norm(d);d/=L;c=q[0].mean(1)-eye;k=c@d;m=(np.linalg.norm(c-k[:,None]*d,axis=1)>r*np.clip(k/L,.15,1.1))|(k>L+.5);return q[0][m],q[1][m],q[2][m]
from gigantes import flecha_
def flecha(p,d,s=1.): return put(flecha_(),p,s=s,R=align(V(0,0,1),V(*d)/np.linalg.norm(d)))
def voa(u,h,a,b,v=.42,s=1.):
    """flecha que passa por a em u=h vinda de longe, na direcao de b; com o risco no ar"""
    a,b=V(*a),V(*b);d=(b-a)/np.linalg.norm(b-a);x=(u-h)/v
    if not -1.2<x<1.3: return None
    p=a+d*34*x;q=flecha(p,d,s);n=np.cross(d,[0,1,0]);n/=np.linalg.norm(n);T=np.array([[p-d*9,p+n*.07,p-n*.07],[p-d*9,p+V(0,.07,0),p-V(0,.07,0)]]);return join(q,(T,np.tile(srgb('#fff2d8'),(2,1)),np.full(2,1.3)))
