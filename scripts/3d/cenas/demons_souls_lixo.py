"""O jogo que chamaram de lixo e criou Dark Souls (productions/demons-souls-lixo)"""
import pecas
from povo import *;from lugares import *;from bichos import elipsoide
Z0=V(0,0,0)
def pt(w,move=(0,0,0),yaw=0): return tuple(rot('y',-yaw)@(np.array(w,float)-np.array(move,float)))   # ponto do mundo no espaco do peito (corpo sem inclinar)
def girar(q,R,pv=(0,0,0)): return xf(q,R,(0,0,0),pv)
# ---- a caixa preta: 2.1 x 2.9 x .42, lisa, com uma brasa dentro
@unico
def _caixa():
    c,b,i_=srgb('#121016'),srgb('#2a2631'),srgb('#0b0a0d');w,h,d=1.05,1.45,.21;K={}
    m=M();box(m,(0,0,-.13),(2*w,2*h,.16),'x',c);box(m,(-w-.02,0,0),(.09,2*h,2*d),'x',b);K['fundo']=static(m)
    m=M()   # miolo: berco e disco com a brasa no furo
    m.quad(V(-w+.06,-h+.08,-.045),V(w-.06,-h+.08,-.045),V(w-.06,h-.08,-.045),V(-w+.06,h-.08,-.045),i_,'x')
    for k in range(20): a,b_=2*math.pi*k/20,2*math.pi*(k+1)/20;P=lambda r,a,z:V(.02+r*math.cos(a),r*math.sin(a),z);m.quad(P(.24,a,-.02),P(.24,b_,-.02),P(.86,b_,-.02),P(.86,a,-.02),srgb('#77727e')*(.6+.75*abs(math.sin(a+.5))),'x',v=.02)
    K['miolo']=static(m);m=M();lathe(m,[(-.02,.2),(.07,.23),(.15,.1)],'x',srgb('#ff8a26'),(.02,0,-.03),rot('x',90),seg=7);K['brasa']=static(m)
    m=M();nx,ny=7,10;x=np.linspace(-w,w,nx+1);y=np.linspace(-h,h,ny+1)   # tampa: malha fina, para a luz de dentro vazar no meio
    for i in range(nx):
        for k in range(ny): m.quad(V(x[i],y[k],d),V(x[i+1],y[k],d),V(x[i+1],y[k+1],d),V(x[i],y[k+1],d),c,'x',v=.03)
    K['frente']=static(m);m=M();box(m,(0,0,d-.07),(2*w,2*h,.13),'x',c)
    for s in(-1,1): box(m,(0,s*(h-.03),d-.03),(2*w+.02,.07,.10),'x',b);box(m,(s*(w-.03),0,d-.03),(.07,2*h+.02,.10),'x',b)
    K['tampa']=static(m);m=M()
    for s in(-1,1): box(m,(0,s*(h-.005),.02),(2*w-.02,.05,.11),'x',srgb('#ff7418'))
    box(m,(w-.005,0,.02),(.05,2*h-.02,.11),'x',srgb('#ff7418'));K['costura']=static(m);return K
def caixa(br=1.,t=0,ab=0,poeira=0):
    """caixa de jogo com a frente para +z, centro na origem. br: brasa (0 apagada); ab: graus de tampa aberta; poeira: 0..1 cobre de po"""
    K=_caixa();p=br*(.80+.14*math.sin(t*5.1)+.06*math.sin(t*13.3+1));f=K['frente'];c=f[0].mean(1);g=np.exp(-((c[:,0]/.50)**2+(c[:,1]/.70)**2))[:,None]*p;fr=(f[0],f[1]*(1-.5*g)+srgb('#ff5410')*g**1.4*.55,np.where(g[:,0]>.22,1.,0.) if br>.03 else f[2]);R=rot('y',-ab);pv=V(-1.05,0,.0)
    q=K['costura'];co=(q[0],q[1] if br>.03 else srgb('#17141a')*np.ones_like(q[1]),np.full(len(q[2]),.25+2.6*p) if br>.03 else q[2]);L=[K['fundo'],girar(fr,R,pv),girar(K['tampa'],R,pv),co]
    if ab>1: q=K['brasa'];L+=[K['miolo'],(q[0],q[1] if br>.03 else srgb('#2a2226')*np.ones_like(q[1]),np.full(len(q[2]),2.9*p) if br>.03 else q[2])]
    r=join(*L)
    if poeira: r=(r[0],r[1]*(1-.55*poeira)+srgb('#8f8778')*.55*poeira,r[2])
    return r
def luzc(o,k=1.,t=0,r=4.): f=k*(1+.12*math.sin(t*9)+.07*math.sin(t*21+1));return (o[0],o[1],o[2],1.9*f,.72*f,.20*f,r)   # luz da brasa
def faiscas(o,t,n=16,k=1.,alto=3.5,larg=1.4,seed=3): return motes(t,int(n*k),(o[0],o[1]+alto*.45,o[2]),(larg,alto,larg),seed,'#ffa040',.05,1.5,2.8,.22) if n*k>=1 else None
# ---- lixeira de metal
LX=8.4   # altura; raio 3.3 embaixo, 4.1 em cima
@unico
def lixeira(cor='#7d828d'):
    m=M();c=srgb(cor);n=22;R_=lambda y:3.3+.8*y/LX
    for y0,y1,k in((0,.5,.8),(.5,2.6,1.),(2.6,2.95,1.25),(2.95,5.5,1.),(5.5,5.85,1.25),(5.85,8.0,1.),(8.0,LX,.9)): b=.14 if k==1.25 else 0;lathe(m,[(y0,R_(y0)+b),(y1,R_(y1)+b)],'x',c*k,seg=n,cap=(0,0))
    lathe(m,[(0,3.25),(LX-.05,4.0)],'x',c*.62,seg=n,cap=(1,0))   # lado de dentro
    for y0,r0,y1,r1 in((LX-.16,4.06,LX-.10,4.30),(LX-.10,4.30,LX+.10,4.34),(LX+.10,4.34,LX+.20,4.16),(LX+.20,4.16,LX+.06,3.96)): lathe(m,[(y0,r0),(y1,r1)],'x',c*1.45,seg=n,cap=(0,0))
    for s in(-1,1): box(m,(s*4.25,6.9,0),(.5,.22,2.2),'x',c*.9);box(m,(s*4.55,6.4,0),(.2,1.1,2.3),'x',c*.9)
    return static(m)
@unico
def papel(seed=0,c='#d9cdb4'):
    """bola de papel amassado, raio perto de 1"""
    r=np.random.default_rng(seed);m=M();n,q=5,7;P=[[r.uniform(.78,1.12)*V(math.cos(a)*math.sin(b),math.sin(a),math.cos(a)*math.cos(b)) for b in(2*math.pi*i/q for i in range(q))] for a in(-math.pi/2+math.pi*k/n for k in range(n+1))];P[0]=[P[0][0]]*q;P[-1]=[P[-1][0]]*q
    for k in range(n):
        for i in range(q): m.quad(P[k][i],P[k][(i+1)%q],P[k+1][(i+1)%q],P[k+1][i],srgb(c),'x',v=.16)
    return static(m)
PAPEIS=[(V(1.9*math.sin(i*2.4)*(.6+.4*(i%3)/2),.55+.25*(i%2),1.9*math.cos(i*2.4)*(.6+.4*(i%3)/2)),.62+.12*(i%3),i%5) for i in range(9)]
def fundo_lixo(v=0,t=0):
    """papeis no fundo da lixeira; v = segundos desde a pancada: eles pulam"""
    L=[]
    for o,s,k in PAPEIS: a=(3.2+k*.55)*max(0,v)-9.*max(0,v)**2;L.append(put(papel(k),o+[0,max(0,a),0],v*160*(k-2) if 0<v<.55 else 40*k,s))
    return join(*L)
# ---- mao de terno: aparece no lugar do chefe, que nao e retratado
def mao_terno(o,t=0,pose='pinca',s=3.,R=I,ancora='pinca',comp=9.,lado=-1,cor='#262833',pele='#d3a07e'):
    """mao direita (lado=-1) com punho branco e manga escura. Sem girar (R), os dedos apontam para baixo e a palma para -x*lado... o = onde fica a ancora: 'pinca' (ponta do indicador com o polegar) ou 'palma'"""
    p=dedos(pose,t,.12);T,tp=mao(lado,p);Rz=rot('z',lado*13);c=V(lado*1.12,6.3,0)+Rz@V(0,-2.46,0);p0=(tp[3][0]+tp[4][0])/2 if ancora=='pinca' else c+Rz@V(-lado*.30,-.18,0);cl=srgb(pele);r=np.random.default_rng(1)
    a=((T-p0)*s,np.tile(cl,(len(T),1))*(.93+.14*r.random((len(T),1))),np.zeros(len(T)));m=M();w=(c+Rz@V(0,.24,0)-p0)*s;te=srgb(cor)
    lathe(m,[(0,.30*s),(.10*s,.36*s),(.46*s,.38*s)],'x',srgb('#e9e4da'),w,Rz,seg=10,sx=.86,cap=(1,0));lathe(m,[(.30*s,.44*s),(.34*s,.47*s),(1.4*s,.52*s),(comp*s*.5,.66*s),(comp*s,.80*s)],'x',te,w,Rz,seg=10,sx=.9,cap=(1,0))
    for k in range(3): lathe(m,[(0,.045*s),(.03*s,.03*s)],'x',srgb('#a98a4a'),w+Rz@V(lado*.42*s,(.46+.16*k)*s,.10*s),Rz@rot('z',-90*lado),seg=6)
    b=static(m);q=join(a,b);return q[0]@np.asarray(R).T+np.array(o,float),q[1],q[2]
@unico
def poltrona(cor='#2a2226'):
    """cadeira de chefe, de encosto alto, virada para +z. So aparece em sombra ou de costas"""
    m=M();c=srgb(cor);box(m,(0,4.1,0),(4.4,1.0,4.2),'x',c);box(m,(0,8.2,-2.0),(4.3,7.4,.9),'x',c*1.1,rot('x',-6),(.82,.8));box(m,(0,12.4,-2.45),(3.0,1.7,.9),'x',c*1.2,rot('x',-8),(.8,.8))
    for s in(-1,1): box(m,(s*2.55,6.2,.1),(.7,.5,3.6),'x',c*1.2);box(m,(s*2.55,5.1,.9),(.4,1.9,.5),'x',c*.8)
    lathe(m,[(.9,.35),(3.7,.3)],'x',c*.7,seg=7)
    for i in range(5): a=2*math.pi*i/5;box(m,(1.3*math.sin(a),.7,1.3*math.cos(a)),(.45,.4,2.7),'x',c*.7,rot('y',math.degrees(a)))
    return static(m)
def gravata(q3,t=0,cor='#46536b',solta=0):
    """gravata por cima da armadura, presa ao peito. q3: o que posed() devolve. solta: 0..1 afrouxa e entorta"""
    A,b=q3[3]['spine'];m=M();c=srgb(cor);sw=.05*math.sin(t*2.3)+.16*solta;dy=-.34*solta;f=lambda x,y,z:V(x+sw*max(0,6.3-y)*.6+.10*solta,y+dy*(y>6),z)
    P=[(6.62,.20,1.10),(6.28,.13,1.24)];m.quad(f(-.21,6.62,1.10),f(.21,6.62,1.10),f(.13,6.27,1.27),f(-.13,6.27,1.27),c*1.35,'x',v=.03);m.quad(f(-.21,6.62,1.10),f(-.13,6.27,1.27),f(-.13,6.27,1.02),f(-.21,6.62,.95),c*.7,'x');m.quad(f(.21,6.62,1.10),f(.13,6.27,1.27),f(.13,6.27,1.02),f(.21,6.62,.95),c*.7,'x')
    L=[(6.27,.12,1.24),(5.7,.20,1.30),(5.1,.27,1.26),(4.72,.29,1.18)]
    for i in range(3): (y0,w0,z0),(y1,w1,z1)=L[i],L[i+1];m.quad(f(-w0,y0,z0),f(0,y0,z0+.07),f(0,y1,z1+.07),f(-w1,y1,z1),c,'x',v=.02);m.quad(f(0,y0,z0+.07),f(w0,y0,z0),f(w1,y1,z1),f(0,y1,z1+.07),c*1.18,'x',v=.02)
    y,w,z=L[3];m.tri(f(-w,y,z),f(0,y,z+.07),f(0,y-.36,z),c,'x');m.tri(f(0,y,z+.07),f(w,y,z),f(0,y-.36,z),c*1.18,'x')
    T,C,E=static(m);return T@A.T+b,C,E
def cinzento(q,k,quente=None,chapeu=True):
    """tira a cor da malha do Donecker, menos do chapeu. k 0..1"""
    if k<=0: return q
    g=(q[1]@V(.35,.5,.15))[:,None];C=q[1]*(1-k)+(g*srgb('#d9dbe2')*1.15)*k
    if chapeu: J_=don._c['b'][2]=='hat';n=len(J_);C[:n][J_]=q[1][:n][J_]
    return q[0],C,q[2]
G.update(sala=dict(sun=(-.45,.75,.55),sunc=(.60,.42,.30,.55),amb=((.07,.05,.05),(.14,.11,.13)),fog=((.085,.052,.045),.010,(.035,.024,.030),.9),expo=1.32,bloom=.6),
 escrit=dict(sun=(.30,.85,.45),sunc=(.62,.66,.72,.45),amb=((.15,.155,.17),(.33,.345,.38)),fog=((.42,.44,.48),.0125,(.36,.38,.42),.6),expo=1.06,bloom=.35))
# ---- 1. o gancho
def queda_caixa(u):
    """a caixa caindo dentro da lixeira, vista do fundo. u=0 e o primeiro quadro do video"""
    k=max(0,min(1,u/1.42));y=5.15-3.85*k**1.35;R=eul(90,0,0)@eul(0,0,14-22*k)@eul(10-16*k,-12+20*k,0);return V(.05,y,-.15),R,k
EYE0,AT0=V(0,.62,1.0),V(0,9.,-.35)
@unico
def teto():
    """escritorio visto do fundo da lixeira: forro e uma luminaria"""
    m=M();box(m,(0,30,0),(70,1,70),'x',srgb('#6a5648'));[box(m,(x,29.2,0),(.5,.6,70),'x',srgb('#54433a')) for x in range(-30,31,6)];l=M();lathe(l,[(23.4,4.4),(24.6,2.2)],'x',srgb('#ffd9a0'),(-3,0,5),seg=10);b=static(l);b[2][:]=1.5;return join(static(m),b)
@unico
def sala_chefe():
    """piso de tabuas e parede de madeira, para a sombra da poltrona"""
    r=don.rng;m=M()
    for i in range(-10,11): c=srgb('#5a3b2c')*r.uniform(.78,1.12);[box(m,(i*2.6,-.25,k*3.),(2.52,.5,2.98),'x',c) for k in range(-6,8)]
    for i in range(-9,10): box(m,(i*3.4,13,-13.5),(3.3,26,.6),'x',srgb('#6d4a37')*r.uniform(.88,1.08))
    for y in(3.4,): box(m,(0,y,-13.0),(66,.5,.5),'x',srgb('#4a2f24'))
    box(m,(0,.7,-13.0),(66,1.4,.5),'x',srgb('#3f281f'));return static(m)
def sombra_chefe(L=(2.5,4.2,17),o=(-3.6,-1.2,-3.),giro=26,s=.95): return sombra(put(poltrona(),o,giro,s),L,(0,0,1),-13.1,'#120a08')
def s_lixeira(u,D,t):
    e=em_('lixeira');ba=1.45;fg=2.95;mh=3.95;v=u-ba;lx=e('lixo');L=[lixeira()];F=[]
    if u<ba:
        o,R,k=queda_caixa(u);L+=[teto(),put(caixa(1.,t),o,R=R)];h=rampa(u,.0,.55);so=rampa(u,.35,1.3)
        L.append(mao_terno(V(-.55+2.6*so,10.2+2.*so,2.7+.6*so),t,('pinca','aberta',.45+.55*h),3.2,eul(0,0,-68)@eul(0,-70,0)));L.append(faiscas(o+[0,.5,0],t,22,1,5,2.4))
        F=[(-3,20,5,2.2,1.7,1.15,14),luzc(o+[0,1.6,0],.9,t,4.5),(0,.4,1.5,.10,.10,.14,3)];return tela(join(*L),EYE0,AT0,60,'sala',F,t=t,ext=12,cen=(0,5,0),shake=.02)
    if u<fg:
        q=min(1,v/.16);bo=V(0,1.15+.55*max(0,math.sin(min(1,v/.34)*math.pi))*(v<.34),.2);R=eul(-90+4*(1-q),0,0)@rot('z',14-6*q);w=rampa(u,2.3,fg)
        L+=[fundo_lixo(v),put(caixa(1.-.35*rampa(v,.1,.5)+.9*w,t),bo,R=R),burst(bo,v,46,'#ffb060',3,11,.13,.6),faiscas(bo,t,26,.4+w,6,3),fogo(bo+np.random.default_rng(4).normal(0,.55,(26,3))*[1.4,.1,1.9],t,.55*w,1.9,1.5,3) if w>.02 else None]
        z=v/(fg-ba);eye=mix((.5,11.2,2.9),(-.4,8.9,2.5),sm(z));F=[luzc(bo+[0,1.8,.3],.50+.55*w,t,4.),(2,15,8,.85,.62,.44,12)];return tela(join(*L),eye,(0,.8,.15),50,'sala',F,t=t,ext=12,cen=(0,4,0),shake=.34*max(0,1-v/.35)+.05*w)
    # por fora: a lixeira treme, pega fogo, e ele agarra a borda
    x=u-fg;f=rampa(x,.05,.75);tr=max(0,1-abs(x-.35)/.55);Rl=eul(0,0,1.6*tr*math.sin(t*47))@eul(1.2*tr*math.cos(t*41),0,0);L=[girar(lixeira(),Rl),sala_chefe(),sombra_chefe()]
    r=np.random.default_rng(6);n=74;a=r.uniform(0,6.28,n);d=3.3*r.random(n)**.55;P=np.stack([d*np.cos(a),5.6+1.5*r.random(n),d*np.sin(a)-.4],1);ab_=1-.45*rampa(u,lx-1.0,lx-.3);L.append(fogo(P,t,1.05*f*ab_,4.0,1.35,6));L.append(motes(t,int(70*f),(0,12,0),(10,12,8),7,'#ffa040',.07,3.4,2.8))
    if x<.5: L.append(burst((0,8.4,0),x-.05,60,'#ffa040',5,14,.2,.7))
    Mv=V(.0,.86,1.42);bo=V(-1.62,LX+.40,3.42);be=V(1.62,LX+.40,3.42);y=u-mh;g=rampa(y,-.05,.24)
    pp=lambda y0:np.concatenate([np.concatenate([np.array([-62,-14])*(1-k)+np.array([9,20])*k for i,k in enumerate(rampa(y,y0+.13*(3-j),y0+.13*(3-j)+.14) for j in range(4))]),MAOS['aberta'][8:]])
    TUDO=set(J)-{'root'};br_=lambda n:tuple(TUDO-{'arm'+n,'fore'+n,'hand'+n})
    def braco(n,alvo,y0,k):
        s=1 if n=='L' else -1;al=mix(alvo+[0,-1.2,-1.6],alvo,k)+[0,2.6*math.sin(math.pi*min(1,k)**.8)*(k<1),0];dy=al-alvo
        return posed(idle(0),'serio',Mv+dy,0,t=t,hand=(n,pt(alvo,Mv)),maos={n:pp(y0)},pulso={n:((.04*s,-.16,1),(0,-1,-.16))},sem=(*br_(n),'head','cape'))[:3]
    if y>-.05: L.append(braco('R',bo,.30,g));L.append(burst(bo+[0,.1,0],y-.22,20,'#ffb060',8,6,.10,.5))
    y1=lx-.95;g2=rampa(u,y1,y1+.25)
    if u>y1:
        pp2=pp;y=u-y1-.0;L.append(braco('L',be,.12,g2))
    up=rampa(u,lx-.62,lx+.02);q=posed(idle(t,head=(3-5*up,0,0),spine=(4,0,0)),mixe(expr('serio'),expr('determinado',pal=.22),up),Mv+[0,-4.4*(1-up),-.75*(1-up)],0,t=t,wind=.3,sem=('armL','foreL','handL','armR','foreR','handR','cape'))
    if u>lx-.65: L.append(q[:3])
    F=[(0,9.5,1.5,3.6*f*(1+.12*math.sin(t*13)),1.45*f,.40*f,7),(0,7.6,8.5,1.3*f*(1+.15*math.sin(t*17)),.62*f,.24*f,7),(5,12,15,.62,.48,.36,14)]
    k1=rampa(u,mh-.45,mh+.35);k2=rampa(u,lx-1.0,lx-.2);eye=mix(mix((2.6,7.6,24),(-3.6,10.6,14.4),k1),(.5,9.9,16.2-.5*rampa(u,lx,D)),k2);at=mix(mix((0,8.4,0),(-1.3,8.6,2.4),k1),(0,9.35,1),k2)
    return tela(join(*L),eye,at,mix(mix(46,36,k1),40,k2),'sala',F,t=t,ext=20,cen=(0,7,0),shake=.10*tr+.015)
# ---- 2. duas horas
@unico
def relogio(r=1.9):
    """relogio de parede sem ponteiros, no plano z=0"""
    m=M();lathe(m,[(-.25,r*1.12),(.12,r*1.12),(.16,r)],'x',srgb('#4a3426'),(0,0,0),rot('x',90),seg=20);f=M();lathe(f,[(.163,r),(.168,.01)],'x',srgb('#d8c49a'),(0,0,0),rot('x',90),seg=20);f=static(f);f[2][:]=1.
    for i in range(12): a=i*math.pi/6;box(m,(.84*r*math.sin(a),.84*r*math.cos(a),.17),(.10 if i%3 else .17,.20 if i%3 else .36,.06),'x',srgb('#2b2124'),rot('z',-math.degrees(a)))
    return join(static(m),f)
def ponteiros(h,mi,r=1.9):
    m=M()
    for g,l,w,z in((h,.50,.17,.20),(mi,.76,.11,.25)): R=rot('z',-g);box(m,R@V(0,l*r/2-.1,z),(w,l*r,.06),'x',srgb('#7a1f1a') if l>.6 else srgb('#2b2124'),R,(.5,1))
    lathe(m,[(0,.17),(.3,.14)],'x',srgb('#2b2124'),(0,0,.05),rot('x',90),seg=8);return static(m)
@unico
def _tv(): m=M();sala_tv(m);return static(m)
@unico
def _fase1():
    """a primeira porta do jogo, dentro da tela: chao de pedra, muro, porta com tranca"""
    m=M();b=M();b.quad(V(-3.9,4.0,-3.3),V(3.9,4.0,-3.3),V(3.9,9.2,-3.3),V(-3.9,9.2,-3.3),srgb('#3d3a52'),'x',v=0);lathe(b,[(0,.62),(.02,.01)],'x',srgb('#d9b27a'),(-2.4,8.2,-3.28),rot('x',90),seg=12);z=static(b);z[2][:]=1.
    for i in range(9): box(m,(-3.5+.87*i,4.22,-2.6),(.84,.44,1.3),'x',srgb('#6a6474')*don.rng.uniform(.85,1.1))
    for k in range(6):
        for i in range(2): box(m,(2.85+.62*i+(.2 if k%2 else 0)-.1,4.75+.78*k,-2.7),(.60,.75,1.0),'x',srgb('#7a7282')*don.rng.uniform(.8,1.1))
    box(m,(1.95,5.75,-2.62),(1.0,2.7,.5),'x',srgb('#6b4227'));[box(m,(1.95,y,-2.33),(1.06,.16,.10),'x',srgb('#2d2730')) for y in(4.95,6.5)];box(m,(1.72,5.7,-2.30),(.34,.36,.12),'x',srgb('#d0a040'));box(m,(1.95,7.45,-2.6),(1.5,.7,.8),'x',srgb('#8a8292'))
    for x in(-3.1,-1.2): lathe(m,[(4.4,.16),(5.9,.10)],'x',srgb('#4a4358'),(x,0,-3.0),seg=6)
    return join(static(m),z)
FOG=((V(-3.0,0,-1.),1.0,'DARK SOULS','dark'),(V(3.4,.1,-9.),1.35,'BLOODBORNE','bloodborne'),(V(-3.4,.4,-19.),1.9,'ELDEN RING','elden'))
@unico
def arvore_ouro():
    m=M();c=srgb('#ffc24a');lathe(m,[(0,.34),(2.6,.16),(3.6,.10)],'x',c*.7,seg=6)
    for i in range(9): a=i*2.4;r=.5+.13*i;p=V(r*math.sin(a),4.1+.22*(i%4),r*math.cos(a));spike(m,(0,2.4+.1*i,0),p,.10,'x',c*.7);elipsoide(m,p,(.55,.42,.55),'x',c*(1.+.12*(i%3)),4,6)
    q=static(m);q[2][:]=.9;return q
@unico
def chao_escuro(): return static(ground('#4a3f44',90,46,21,.30,9))
def _emblema(j):
    if j==0: return put(espadao(),(1.9,5.0,-.6),s=.72,R=eul(8,20,186))
    if j==1: m=M();lathe(m,[(-.3,.16),(5.6,.12)],'x','wood',(-1.9,0,-.3),seg=6);box(m,(-1.3,5.5,-.3),(1.5,.16,.16),'x','wood');return join(static(m),put(lampiao()[0],(-.7,5.3,-.3),s=1.05))
    return put(arvore_ouro(),(1.9,0,-1.2),s=1.0)
@unico
def controle(cor='#2e2b36'):
    """controle de videogame generico, deitado: frente para +y, topo para -z"""
    m=M();c=srgb(cor);box(m,(0,0,0),(2.3,.5,1.25),'x',c,tap=(.92,.9))
    for s in(-1,1): lathe(m,[(-.9,.30),(-.2,.46),(.45,.44),(.6,.2)],'x',c*1.05,(s*1.18,-.04,.42),eul(90-14,0,0)@rot('z',-s*14),seg=8);lathe(m,[(.2,.24),(.42,.18),(.5,.26),(.56,.2)],'x',srgb('#17151c'),(s*.52,0,.36),seg=8);box(m,(s*.86,.02,-.66),(.6,.34,.2),'x',c*.7)
    for x,z,k in((0,-.24,'#c9503a'),(.24,0,'#d9a13c'),(0,.24,'#5f8f7a'),(-.24,0,'#6f86a8')): lathe(m,[(.2,.11),(.34,.09)],'x',srgb(k),(.86+x*.8,0,-.14+z*.8),seg=6)
    for a in(0,90): box(m,(-.86,.27,-.14),(.52,.12,.17),'x',srgb('#17151c'),rot('y',a))
    return static(m)
def s_duas_horas(u,D,t):
    e=em_('duas-horas');b1=e('esse')-.22;b2=e('sem')-.35
    if u<b1:
        z=u/b1;g=rampa(u,.75,e('começo')-.35);cy=(u*1.0)%1.45;hit=.55;x=cy-hit;L=[_tv(),_fase1(),put(relogio(),(0,12.9,-5.5)),put(ponteiros(60+60*g,720*g),(0,12.9,-5.5))]
        if x<0: X=-.35+1.15*rampa(cy,0,hit);p=walk(t*13,1.);p['armR']=(-40,0,-6);y=0;Rt=0
        else: X=.80-.75*rampa(x,0,.28)-.4*rampa(x,.3,.7);dn=rampa(x,.0,.22)*(1-rampa(x,.52,.80));p=pm(idle(t),sitp(t,armL=(20,0,24),armR=(20,0,-24)),dn);y=.55*math.sin(math.pi*min(1,x/.24))*(x<.24)
        q=aventureiro('jovem','guerreiro',p,'determinado' if x<0 else 'dor' if x<.5 else 'triste',(0,0,0),78 if x<0 else 60,t)[0];L.append(put(q,(X,4.44+y*.4,-2.45),0,.245))
        if 0<x<.3: L+=[burst((1.35,5.9,-2.1),x,16,'#ffe0a0',int(u*3),4,.07,.3)]
        ap=.12*max(0,math.sin(u*9));cM=V(.35,5.1+.08*math.sin(t*2),5.6);Rm=eul(0,-24,0)@eul(-52,0,0);L+=[put(controle(),cM,R=Rm),mao_terno(cM+Rm@V(1.25,.12,.35),t,'segurar',1.55,align(V(0,1,0),V(.62,-.52,.62))@eul(0,150+20*ap,0),'palma',7.)]
        eye=mix((.8,9.4,16.2),(-.4,8.9,13.4),sm(z));at=mix((0,7.7,-3),(0,7.2,-3),z);F=[(0,7,1.2,1.15,1.0,1.25,7),(0,13.5,1.5,1.0,.78,.55,6),(4,8,11,.62,.46,.36,8)]
        return tela(join(*L),eye,at,50,'sala',F,t=t,ext=16,cen=(0,6,0),shake=.05*max(0,1-abs(x-.03)/.08),expo=1.25)
    if u<b2:   # ele mostra a caixa
        x=u-b1;z=x/(b2-b1);k=rampa(x,-.1,.45);sp=rampa(x,.0,.55);c=V(0,5.25-.9*(1-k),3.0+.5*k);q=DN(idle(t,head=(6*(1-k),0,3*math.sin(t*1.3)),spine=(2,0,0)),None,Z0,0,t=t,wind=.2,hand=(('R',(c[0]-1.22,c[1]-.35,c[2]-.42)),('L',(c[0]+1.22,c[1]-.35,c[2]-.42))),maos='segurar',pulso={'R':((.5,.35,.6),(1,.1,0)),'L':((-.5,.35,.6),(-1,.1,0))})
        L=[chao_escuro(),q,put(caixa(1.15,t),c,R=eul(-6,-16+26*z+40*(1-sp),4*math.sin(t*1.7))),faiscas(c,t,26,1,5,2.4),motes(t,50,(0,8,-4),(20,16,14),4,'#ff8a30',.07,1.6,2.4)]
        eye=mix((-1.8,7.0,16.4),(1.0,7.3,15.0),sm(z));return tela(join(*L),eye,(0,8.0,1),46,'breu',[luzc(c+[0,.4,1.3],.62,t,3.6),(0,3.6,5.6,1.05,.42,.13,6),(-6,10,-5,.9,.30,.12,10),(4,11,12,.42,.30,.24,14)],t=t,ext=14,cen=(0,5,0))
    x=u-b2;ap=rampa(u,e('talvez')-.05,e('existissem')+.35);L=[chao_escuro()];F=[];cb=V(0,3.9,8.4);TX.clear()
    for j,(o,s,nm,pal) in enumerate(FOG):
        h=e(pal)-.08;a=rampa(u,h-.45,h);on=rampa(u,h-.02,h+.30);vi=on*(1-.90*ap)*(1+.35*max(0,1-abs(u-h-.12)/.25));m_=_emblema(j);esc=.16+.84*min(1,on*(1-.86*ap));L+=[put(bacia((0,0,0)),o,30*j,s*.62),put((m_[0],m_[1]*esc,m_[2]*esc),o,0,s)]
        L.append(put(fogueira(t+j,1.,(0,0,0),40,j+2),o,0,s*.62*vi**.6) if vi>.05 else None);F.append((o[0],3.*s,o[2]+1.2*s,3.4*vi,1.40*vi,.40*vi,5.*s))
        if 0<a<1: y=o+[0,1.4*s,0];c=mix(cb,y,a)+[0,5.5*math.sin(math.pi*a),0];rg_=np.random.default_rng(j);L.append(fogo(np.stack([mix(cb,y,max(0,a-.03*i))+V(0,5.5*math.sin(math.pi*max(0,a-.03*i)),0) for i in range(12)])+rg_.normal(0,.08,(12,3)),t,.46,.5,2,j));F.append((*c,1.6,.65,.2,6))
        L.append(burst(o+[0,1.5*s,0],u-h,36,'#ffb050',j,9*s,.12*s,.6));TX.append((o+[0,(5.6 if j<2 else 6.6)*s,0],nm,on*(1-ap),s))
    ve=rampa(u,e('talvez')-.1,e('talvez')+.3);k=rampa(u,e('nem'),e('existissem')+.2);L+=[put(caixa(1.25-.15*ve,t,34*rampa(u,b2+.1,b2+.7)),cb+[-.1,-1.75,0],-14+6*math.sin(x*.7),1.05),faiscas(cb,t,20,1,5,2.),PEDRA_()];F+=[luzc(cb+[.5,.2,1.6],1.0,t,4.5),(3,9,16,.35,.28,.26,9)]
    L.append(motes(t*(1+ve),70,(0,8,-8),(26,18,34),4,'#ff8a30' ,.08,1.6,2.4,.4+3*ve));z=sm(x/(D-b2));eye=mix(mix((2.2,8.6,19.2),(-.8,7.8,18.0),z),(.2,5.2,15.6),k);at=mix(V(0,6.0,-6),V(0,4.6,-2),k);TX_CAM[:]=[eye,at,50]
    return tela(join(*L),eye,at,50,'breu',F,t=t,ext=22,cen=(0,4,-6),fog=((.050,.024,.024),.012,(.012,.010,.020),.9))
@unico
def PEDRA_(): m=M();rock(m,(0,.1,8.3),1.5,'#4f464c');rock(m,(1.9,-.1,8.9),.8,'#4f464c');rock(m,(-1.9,-.1,8.6),.6,'#4f464c');return static(m)
TX=[];TX_CAM=[]   # nomes presos a pontos da cena
# ---- 3. o escritorio
def carimbo():
    m=M();lathe(m,[(-.55,.13),(.15,.16),(.34,.24),(.5,.12)],'x','wood',seg=7);lathe(m,[(-.72,.34),(-.5,.30)],'x',srgb('#5a5560'),seg=8);box(m,(0,-.78,0),(.95,.18,.62),'x',srgb('#3a3640'));return static(m),(0,-.87,0)
OBJ['carimbo']=unico(carimbo)
PASSO=.92   # segundos entre duas carimbadas
def golpe(ph):
    """altura do carimbo (0 na mesa, 1 no alto) na fase 0..1 do ciclo; bate em .5"""
    ph%=1;return sm(ph/.30) if ph<.36 else max(0,1-((ph-.36)/.14)**2) if ph<.5 else 0.
@unico
def mesa_esc():
    m=M();c=srgb('#8d8a86')
    box(m,(0,2.86,2.4),(5.0,.22,2.7),'x',c*1.1);box(m,(0,1.5,3.5),(4.7,2.6,.14),'x',c*.8);[box(m,(s*2.35,1.4,2.4),(.16,2.8,2.5),'x',c*.7) for s in(-1,1)]
    for i in range(7): box(m,(1.75+.04*(i%2),3.02+.11*i,2.2),(1.05,.10,1.4),'x',srgb('#d8d4ca')*(1-.06*(i%2)),rot('y',4*(i%3-1)))
    box(m,(-.45,2.985,2.75),(1.5,.03,1.0),'x',srgb('#e2ded4'));box(m,(-1.95,3.12,2.5),(.8,.28,.8),'x',srgb('#55505a'));return static(m)
def pose_esc(t,ph,**k): h=golpe(ph);d=sitp(0,bob=-1.6+.05*(1-h)*(.45<ph%1<.62),spine=(7-5*h,-3,0),head=(12-8*h,6*h,0),armL=(-34,0,6),foreL=(-58,0,-16));d.update(k);return d
MAO_CAR=lambda h:(-.55,5.52+1.25*h,2.55-.35*h)
@unico
def _trab(nome,f):
    """trabalhador sentado, em uma de 12 fases da carimbada (colorido; gris() tira a cor)"""
    ph=f/12;return morador(nome,pose_esc(0,ph),'vazio' if nome!='jovem' else 'serio',t=.6,k=1,hand=('R',MAO_CAR(golpe(ph))),obj=('carimbo','R',(0,1,0)),maos={'L':'solta'})[0]
def gris(q,k=1.,c='#d6d9e0'):
    """leva a malha para cinza, sem apagar o claro e o escuro"""
    if k<=0: return q
    g=(q[1]@V(.35,.5,.15))[:,None]*srgb(c)*1.1;return q[0],q[1]*(1-k)+g*k,q[2]
@unico
def _trab_gris(nome,f): return gris(_trab(nome,f))
@unico
def _mesa_gris(): return gris(mesa_esc())
@unico
def escritorio():
    """piso, forro com luminarias e pilares, sumindo na nevoa"""
    r=don.rng;m=M();l=M()
    for i in range(-9,10):
        for k in range(-24,6): m.quad(V(i*5,-.02,k*5),V(i*5+4.94,-.02,k*5),V(i*5+4.94,-.02,k*5+4.94),V(i*5,-.02,k*5+4.94),srgb('#7f8084')*r.uniform(.9,1.08),'x',v=.02)
    box(m,(0,19.5,-50),(110,1,170),'x',srgb('#8d8f95'))
    for i in range(-5,6):
        for k in range(-12,3): box(l,(i*8.6,18.9,k*9.5),(1.3,.3,6.2),'x',srgb('#eef2f4'))
    for i in range(-4,5):
        for k in range(-6,1): box(m,(i*17.2+8.6,9.5,k*19-6),(1.5,20,1.5),'x',srgb('#7a7b80'))
    q=static(l);q[2][:]=1.5;return join(static(m),q)
FILAS=[(i,k,('aba','mulher','bone','jovem','touca','loiro','moca','velho')[(i*3+k*5)%8]) for k in range(0,11) for i in range(-5,6) if not(i==0 and k==0) and abs(i)<=2+k*.62]
def turma(ph,k=1.,cor=None,sem=lambda i,k:False):
    """todos os colegas carimbando juntos. cor: funcao(distancia) 0..1 de quanto cada um ja tem de cor"""
    f=int(ph%1*12);L=[]
    for i,j,n in FILAS:
        if sem(i,j): continue
        o=V(i*7.0,0,-j*8.5);c=0 if cor is None else cor(math.hypot(o[0],o[2]))
        if c<=0: L+=[put(_trab_gris(n,f),o),put(_mesa_gris(),o)]
        else: L+=[put(gris(_trab(n,f),1-c),o),put(gris(mesa_esc(),1-c),o)]
    return L
def donec(q3,t,k=1.,**g):
    """Donecker com gravata e sem cor (k), so o chapeu colorido"""
    return join(cinzento(q3[:3],k),gris(gravata(q3,t,**g),k) if k>0 else gravata(q3,t,**g))
def s_escritorio(u,D,t):
    e=em_('escritorio');ph=u/PASSO+.18;pa=e('nunca')-.25;j=e('ganhava');h=golpe(ph) if u<pa or golpe(ph)<.6 and u<pa+.5 else 1.;pr=rampa(u,pa,pa+.4)
    if u>pa: n=math.floor(pa/PASSO+.18)+1;h=golpe(ph) if ph<n-.02 else rampa(u,(n-.18)*PASSO,(n-.18)*PASSO+.35)*.9
    p=pose_esc(t,ph);p['spine']=(7-5*h-3*pr,-3+6*pr,0);p['head']=(12-8*h-9*pr,6*h*(1-pr)-14*pr+10*pr*math.sin((u-pa)*1.4),4*pr)
    q=posed(p,mixe(mixe(expr('vazio'),VOZ['expr'],.25),expr('curioso',oy=.07,ox=.05),pr),Z0,0,t=t,wind=.04,hand=('R',MAO_CAR(h)),maos={'R':'punho','L':'solta'},pulso={'R':((0,0,1),(1,0,0))});c,_=palma(q[3],'R',.12);L=[escritorio(),*turma(ph),_mesa_gris(),donec(q,t),put(gris(OBJ['carimbo']()[0]),c)]
    for i in range(6):   # o salario: moedas caindo na mesa, tambem sem cor
        x=u-j-.08*i;y=3.02+.17*i
        if x>0: L.append(gris(put(moeda(),(-1.95+.04*(i%2),y+max(0,2.6*(1-x/.16)) if x<.16 else y,3.0),i*40),1))
    z=sm(u/2.7);z2=sm((u-3.9)/1.6);z3=rampa(u,pa,D);eye=mix(mix((-2.6,4.9,9.0),(0,13.6,25.5),z),(1.7,7.2,14.2),z2);at=mix(mix((-.4,4.4,1.5),(0,5.6,-7),z),(0,5.4,0),z2);eye=mix(eye,(.5,6.6,11.8),z3);at=mix(at,(0,6.1,0),z3)
    return tela(join(*L),eye,at,mix(50,44,z2),'escrit',t=t,ext=26,cen=(0,4,-6),v=.34)
@unico
def moeda(r=.42,c='#e0a83a'): m=M();lathe(m,[(-.08,r),(.08,r)],'x',srgb(c),seg=12);lathe(m,[(.081,r*.7),(.10,r*.66)],'x',srgb(c)*.75,seg=12);return static(m)
# ---- 4. ico
@unico
def _ponte():
    """dentro da tela: ponte de pedra, torres claras e um sol enorme (cenario proprio)"""
    r=don.rng;m=M();c=srgb('#a08a70')
    for i in range(-9,10): box(m,(i*2.1,-.4,0),(2.04,.8,5),'x',c*r.uniform(.85,1.1));[box(m,(i*2.1,.75,z),(1.0,1.5,.6),'x',c*r.uniform(.8,1.05)) for z in(-2.2,)]
    for i in range(-3,4): box(m,(i*7+1,-9,0),(1.7,17,3.6),'x',c*.7);lathe(m,[(-3.2,.4),(-1.2,2.6)],'x',c*.65,(i*7+1,0,0),seg=8)
    for x,z,h,w,s in((-13,-26,30,3.4,3),(10,-34,40,4.2,6),(17,-22,24,3,9),(-5,-44,46,4,5)): torre(m,x,z,h,w,s,'#a89478')
    a=static(m);b=join(disco(1.30,'#ffe2a0',30,1.25,0,120));return join(a,(b[0]+V(18,-52,0),b[1],b[2]))
def s_insercao(x,X,t):
    """dois amiguinhos de maos dadas correndo na ponte, em contraluz"""
    z=x/X;L=[_ponte()];px=-3.2+5.0*z
    a,Ia=morador('jovem',walk(t*9,1.05,spine=(9,0,0),armL=(-10,0,10),armR=(38,0,-10),foreR=(-6,0,0)),'determinado',(px+1.75,0,0),84,t,.62,k=1);b,Ib=morador('menina',walk(t*9+2.4,.95,spine=(6,0,0),armL=(-66,0,-4),foreL=(-6,0,0)),'feliz',(px-1.25,0,.1),84,t,.92,k=2);ma,mb=Ia['g'](palma(Ia['W'],'R')[0]),Ib['g'](palma(Ib['W'],'L')[0]);m=M();d=mb-ma;box(m,(ma+mb)/2,(.26,np.linalg.norm(d)+.1,.26),'x',srgb('#b98260'),align(V(0,1,0),d));L+=[(q[0],q[1]*.50,q[2]) for q in(a,b,static(m))]
    m=M()
    for i in range(7): o=V(-9+i*2.6+7*z,12+1.6*math.sin(i*2.1),-14-i);w=.55*math.sin(t*11+i*1.7);[m.tri(o,o+V(s*.95,.35+w,.1),o+V(s*.25,.05,.35),srgb('#f4ead2'),'x') for s in(-1,1)]
    L.append(static(m));L.append(motes(t,40,(0,8,2),(22,16,12),3,'#ffe6b0',.07,.4,1.8,.8));return tela(join(*L),(px*.5-1.4,4.4,15.5-1.4*z),(px*.75,5.6,0),50,'ouro',[(2,10,8,.55,.42,.24,14)],t=t,ext=22,cen=(0,4,0))
PORTAS=(('#6b4632','#8b7f86'),('#4d5a55','#93877c'),('#5d3f4a','#7f8590'))
@unico
def _parede_porta(i):
    """parede com o vao da porta (4.8 x 11.2) no plano z=0 e o corredor atras"""
    c=srgb(PORTAS[i][1]);m=M()
    for s in(-1,1): box(m,(s*9.4,9,0),(14,20,.7),'x',c);box(m,(s*2.62,5.7,.1),(.5,11.6,1.0),'x',srgb('#3a2d2c'))
    box(m,(0,15.3,0),(5.4,7.8,.7),'x',c);box(m,(0,11.55,.1),(5.7,.5,1.0),'x',srgb('#3a2d2c'));[box(m,(0,-.2,3-k*3),(34,.4,2.94),'x',srgb('#6a5a50')*don.rng.uniform(.85,1.1)) for k in range(12)]
    [box(m,(s*7,9,-12),(.6,20,24),'x',c*.7) for s in(-1,1)];box(m,(0,9,-24),(16,20,.6),'x',c*.6);return static(m)
@unico
def _folha_porta(i):
    """folha da porta: dobradica em x=0, vai ate x=4.75. A terceira tem um vidro na altura do rosto"""
    c=srgb(PORTAS[i][0]);m=M();w,h=4.75,11.2
    if i<2:
        box(m,(w/2,h/2,0),(w,h,.34),'x',c);[box(m,(w/2,y,.2),(w*.68,hh,.12),'x',c*1.3) for y,hh in((2.9,3.8),(8.0,4.6))]
    else:
        box(m,(w/2,3.3,0),(w,6.6,.34),'x',c);box(m,(w/2,10.7,0),(w,1.0,.34),'x',c);[box(m,(x,8.4,0),(.62,3.7,.34),'x',c) for x in(.31,w-.31)];box(m,(w/2,3.2,.2),(w*.68,3.8,.12),'x',c*1.3);box(m,(w/2,8.4,.02),(.12,3.6,.2),'x',c*.7)
    lathe(m,[(0,.12),(.3,.26),(.5,.2)],'x',srgb('#c9a04a'),(w-.5,5.5,.15),rot('x',90),seg=8);return static(m)
def s_ico(u,D,t):
    e=em_('ico');b1=e('jogo')-.10;b2=e('pensou')-.36;b3=e('mas')-.10
    if u<b1:   # o amigo empurra o controle
        z=u/b1;g=rampa(u,.30,1.05);cx=2.0-3.3*g;ph=u/PASSO;h=.0;o1,o2=V(-3.55,0,0),V(3.55,0,0);p1=sitp(t,bob=-1.6,spine=(8,0,0),head=(14-8*g,-6,0));q=posed(p1,mixe(expr('vazio'),expr('surpreso'),rampa(u,.7,1.0)),o1,90,t=t,wind=.04,hand=(('L',(.8,5.2,2.0)),('R',(-.8,5.2+.7*g,1.9))),maos={'L':'solta','R':('solta','aberta',g)})
        hx=3.55-(cx+.75);p2=sitp(t,bob=-1.6,spine=(6+16*g,0,0),head=(2,8,0));a,_=morador('jovem',p2,'feliz',o2,-90,t,k=3,hand=('R',(-.2,4.95-.3*g,min(2.9,max(1.2,hx-.35)))),maos={'R':'aberta'},voz=.5*max(0,math.sin(t*11)),cor=('#8d8f98',.45));m=M();c=srgb('#8d8a86');box(m,(0,2.86,0),(5.0,.22,4.2),'x',c);[box(m,(x,1.4,0),(.2,2.8,3.8),'x',c*.7) for x in(-2.2,2.2)]
        L=[escritorio(),*[put(_trab_gris(n,int((ph%1)*12)),V(i*7.,0,-9-k*8.5)) for i,k,n in FILAS if k<6],*[put(_mesa_gris(),V(i*7.,0,-9-k*8.5)) for i,k,n in FILAS if k<6],donec(q,t),a,gris(static(m)),put(controle(),(cx,3.25,.35),90+18*(1-g),.72)]
        return tela(join(*L),mix((1.4,7.6,17.6),(-.6,7.2,15.6),sm(z)),mix((.5,5.0,0),(-.4,5.2,0),z),50,'escrit',t=t,ext=22,cen=(0,4,-4),v=.36)
    if u<b2: return s_insercao(u-b1,b2-b1,t)
    if u<b3:   # e isso que eu quero fazer
        x=u-b2;z=x/(b3-b2);qk=e('isso')-.26;k=rampa(u,qk,e('fazer')+.2);R_=30*max(0,(u-qk)/1.3);cor=lambda d:sm((R_-d)/7);fl=.8+.2*math.sin(t*7)*math.sin(t*3.1);up=rampa(u,qk+.1,qk+.55);p=pm(sitp(t,bob=-1.6,spine=(8,0,0),head=(4,0,0)),idle(t,spine=(-3,0,0),head=(-6,0,4*math.sin(t*2))),up)
        q=posed(p,mixe(expr('surpreso',ab=0),expr('feliz',olho=1.1,pal=0,baixo=.1),k),V(0,0,0),0,t=t,wind=.10+.3*up,hand=(('R',(-.95,5.45+.1*up,2.05)),('L',(.95,5.45+.1*up,2.05))),maos='segurar',pulso={'R':((.45,.2,.9),(.7,.5,-.3)),'L':((-.45,.2,.9),(-.7,.5,-.3))});c=(palma(q[3],'R',.2,.2)[0]+palma(q[3],'L',.2,.2)[0])/2
        L=[(lambda q:gris(q,1-.85*k))(escritorio()),*turma(u/PASSO,cor=cor,sem=lambda i,j:j>7),donec(q,t,1-k),put(controle(),c+[0,.12,0],R=eul(48,0,0),s=.72),motes(t,int(50*k),(0,7,1),(12,12,8),4,'#ffc060',.07,1.2,2.6)]
        eye=mix((1.5,5.9,11.4),(-.9,7.6,14.4),sm(z));at=mix((0,5.7,0),(0,7.4,0),up);F=[(0,5.2,5.2,(1.0+.35*k)*fl,(.72+.2*k)*fl,(.45-.1*k)*fl,6)];return tela(join(*L),eye,at,44,clima('escrit','tarde',.8*k),F,t=t,ext=26,cen=(0,4,-6),v=.36)
    H_=[e('contratar')+.12,e('vinte')+.14,e('sem')+.42];C_=[b3,H_[0]+.36,H_[1]+.36];i=2 if u>=C_[2] else 1 if u>=C_[1] else 0;x=u-H_[i];y=u-C_[i];fe=rampa(x,-.17,.0)**1.6;zz=y/((C_[i+1] if i<2 else D)-C_[i])   # tres portas
    q3=posed(walk(u*8,.8*(x<-.25)) if x<-.25 else pm(idle(t,armL=(-50*(x<.0),0,20),armR=(-50*(x<0),0,-20)),stance(.6),.3*(x<.25)),(expr('curioso'),expr('surpreso',ab=.1),expr('medo',ab=0))[i] if x<-.1 else 'surpreso' if x<.25 else expr('triste',oy=.02),V(0,0,-2.6-1.4*max(0,1-y/.45)-.35*rampa(x,0,.12)),0,t=t,wind=.2)
    L=[_parede_porta(i),put(_folha_porta(i),(-2.38,.08,.05),-104*(1-fe)+(3*math.sin(x*60)*math.exp(-x*16) if x>0 else 0)),donec(q3,t,0,solta=.35*i),burst((0,5,.6),x,18,'#cbb89a',i,7,.10,.35)];eye=(.8*(1-2*(i%2)),7.6,15.6-1.8*zz);fd=.35+.65*(1-fe*(i<2))
    return tela(join(*L),eye,(0,7.0,0),44,'sala',[(0,10,-6,1.7*fd,1.25*fd,.8*fd,8),(2,10,8,1.0,.72,.50,10),(0,8,2.2,.35,.26,.2,6)],t=t,ext=18,cen=(0,5,-2),shake=.22*max(0,1-abs(x-.03)/.14)*(x>0))
# ---- 5. a portinha
PZ=-24.
@unico
def _corredor():
    """corredor comprido, com portas grandes fechadas dos lados e o vao pequeno (2.9 x 5.2) no fim, em z=PZ"""
    r=don.rng;m=M();c=srgb('#6e6064')
    for k in range(20):
        for i in range(4): m.quad(V(-6+i*3,0,PZ+k*2.4),V(-3.05+i*3,0,PZ+k*2.4),V(-3.05+i*3,0,PZ+k*2.4+2.34),V(-6+i*3,0,PZ+k*2.4+2.34),srgb('#5a4a46')*r.uniform(.85,1.12),'x',v=.02)
    for s in(-1,1):
        m.quad(V(s*6,0,PZ),V(s*6,0,26),V(s*6,14,26),V(s*6,14,PZ),c,'x');box(m,(s*5.9,.6,1),(.3,1.2,50),'x',c*.55)
        for k in range(4): z=-18+k*10;box(m,(s*5.85,5.6,z),(.4,11.2,5.4),'x',srgb('#2f2524'));box(m,(s*5.7,5.4,z),(.4,10.6,4.6),'x',srgb(('#5a3c30','#46504e','#543a44')[(k+(s>0))%3]));lathe(m,[(0,.1),(.35,.24)],'x',srgb('#b8924a'),(s*5.5,5.2,z+1.7),rot('z',s*90),seg=7)
    m.quad(V(-6,14,PZ),V(6,14,PZ),V(6,14,26),V(-6,14,26),c*.55,'x')
    for x0,x1,y0,y1 in((-6,-1.45,0,14),(1.45,6,0,14),(-1.45,1.45,5.2,14)): m.quad(V(x0,y0,PZ),V(x1,y0,PZ),V(x1,y1,PZ),V(x0,y1,PZ),c*.9,'x')
    for s in(-1,1): box(m,(s*1.6,2.7,PZ+.1),(.36,5.6,.5),'x',srgb('#a87a4a'))
    box(m,(0,5.4,PZ+.1),(3.6,.4,.5),'x',srgb('#a87a4a'));l=M();l.quad(V(-1.5,0,PZ-1.6),V(1.5,0,PZ-1.6),V(1.5,5.3,PZ-1.6),V(-1.5,5.3,PZ-1.6),srgb('#ffc069'),'x',v=0);b=static(l);b[2][:]=2.;return static(m),b
@unico
def _portinha(): m=M();c=srgb('#b5763c');box(m,(1.4,2.55,0),(2.8,5.1,.26),'x',c);[box(m,(1.4,y,.16),(2.0,h,.1),'x',c*1.25) for y,h in((1.4,1.8),(3.7,1.9))];lathe(m,[(0,.1),(.26,.2)],'x',srgb('#e8b84a'),(2.4,2.6,.1),rot('x',90),seg=7);return static(m)
def corredor(ab,t=0):
    """ab: 0..1 quanto a portinha abriu. Devolve malhas e luzes"""
    a,b=_corredor();L=[a,put(_portinha(),(-1.4,.05,PZ+.15),-108*ab)]
    if ab>.02: L+=[(b[0],b[1]*(.2+.8*ab),b[2]*ab+.01),motes(t,int(34*ab),(0,3.4,PZ+6),(6,7,12),3,'#ffd08a',.06,.5,2.4)]
    f=ab*(1+.05*math.sin(t*6));return L,[(0,3.2,PZ+1.6,5.2*f,3.1*f,1.25*f,8.5),(0,11,9,.42,.36,.36,14)]
def jogada(x,de,t,cor='#46536b'):
    """a gravata voando na direcao da camera, girando. x = segundos"""
    m=M();c=srgb(cor);n=6
    for i in range(n): y=lambda k:1.2-2.4*k/n;w=lambda k:.10+.18*k/n;b=lambda k:.38*math.sin(k*1.3+x*13);m.quad(V(-w(i),y(i),b(i)),V(w(i),y(i),b(i)),V(w(i+1),y(i+1),b(i+1)),V(-w(i+1),y(i+1),b(i+1)),c*(1.+.15*(i%2)),'x')
    return put(static(m),V(*de)+V(-.5*x,5.0*x-8*x*x,8.*x),R=eul(300*x,200*x,240*x),s=1.15)
def s_portinha(u,D,t):
    e=em_('portinha');ab=rampa(u,e('pequena')-.15,e('topou')+.25);b1=e('com')-.12;b2=e('ele')-.16;b3=e('nome')-.22
    if u<b1:
        L,F=corredor(ab,t);z=sm(u/b1);q=posed(idle(t,head=(4-6*ab,-3,0),spine=(6-8*ab,0,0)),None,V(-1.7,0,-2.),180,t=t,wind=.12+.2*ab);L.append(donec(q,t,0,solta=.7));return tela(join(*L),mix((1.6,7.4,17),(1.9,6.4,10.5),z),mix((-.2,5.6,-8),(.1,4.9,-14),z),44,'sala',F,luz=[([V(-1.4,0,PZ+.4),V(1.4,0,PZ+.4),V(1.4,5.1,PZ+.4),V(-1.4,5.1,PZ+.4)],(1,.72,.34),.55*ab,46)],t=t,ext=20,cen=(0,4,-8))
    if u<b2:   # dez pilhas de moedas viram duas
        x=u-b1;z=x/(b2-b1);h0=e('oitenta')-.05;L=[_corredor()[0],tampo((0,0,2.2),6.4,3.4,4.2,'#7a5236')];o_=0;F=[]
        for i in range(10):
            hx=h0+(9-i)*.135 if i>1 else 99;y=u-hx;X=(-1,0,1,0)[0]*0+((i%5)-2)*1.12+(.3 if i>=5 else -.15);Z=1.55+1.35*(i<5);X=((i%5)-2)*1.12+(.25 if i>=5 else -.1);n=9
            for k in range(n):
                v=y-.012*(n-k);dy=0 if v<0 else 0
                if v>=0: o_+=1;kx=min(1,v/.32);pos=V(X+3.4*kx*(1 if X>=0 else -1),4.3+.17*k+3.2*kx-5.5*kx*kx,Z+1.0*kx)
                else: pos=V(X+.03*(k%2),4.3+.17*k,Z)
                if v<.32: L.append(put(moeda(),pos,k*37,1.15,R=eul(400*max(0,v),k*37,300*max(0,v)) if v>0 else None))
        k=rampa(u,h0,e('menor')+.2);q=posed(idle(t,head=(20-6*k,0,5*math.sin(t*1.4)*k),spine=(9,0,0)),mixe(mixe(expr('curioso'),expr('surpreso'),rampa(u,h0,h0+.3)),expr('ironico',oy=-.05),rampa(u,e('menor'),b2)),V(0,.6,-1.2),0,t=t,wind=.05,hand=(('R',(-1.9,4.3,2.0)),('L',(1.9,4.3,2.0))),maos='reta',pulso={'R':((.2,0,1),(0,-1,0)),'L':((-.2,0,1),(0,-1,0))});L.append(donec(q,t,0,solta=.7))
        return tela(join(*L),mix((-1.6,9.8,15.6),(.9,8.8,13.6),sm(z)),(0,7.5,0),46,'sala',[(0,7.5,5.2,1.25,.92,.52,5),(-4,11,9,.7,.5,.36,10)],t=t,ext=14,cen=(0,5,0))
    L,F=corredor(1,t)
    if u<b3:   # olha a porta, arranca a gravata
        x=u-b2;z=x/(b3-b2);pu=e('foi')-.10-b2;g=rampa(x,.05,pu);so=rampa(x,pu,pu+.12);ar=mix((-.25,6.1,1.7),(-2.2,6.4,1.2),so);p=idle(t,head=(-2,(26*(1-rampa(x,pu-.2,pu+.05))),0),spine=(-4*so,-14*so,0));q=posed(p,mixe(expr('ironico'),expr('confiante'),so),V(0,0,-5),0,t=t,wind=.3+.3*so,hand=('R',tuple(mix((-1.7,4.4,.9),ar,g))),maos={'R':('solta','punho',g) if so<.4 else ('punho','aberta',so)});L.append(q[:3] if so>.02 else donec(q,t,0,solta=.7))
        if so>.02: L.append(jogada(x-pu,(-2.5,6.7,-3.4),t))
        F+=[(1,8.5,2,1.15,.82,.52,7)];return tela(join(*L),mix((-1.0,7.2,8.0),(.4,7.6,9.0),z),(0,6.9,-5),44,'sala',F,t=t,ext=16,cen=(0,5,-6))
    x=u-b3;z=x/(D-b3);an=min(1,x/1.45);zp=-6.5+(PZ+7.6)*an;du=rampa(x,1.05,1.55);en=rampa(x,1.5,2.35);zp-=3.6*en;p=pm(walk(x*10.5,1.),{**walk(x*10.5,.55),'bob':-1.9,'spine':(38,0,0),'head':(-20,0,0),'thighL':(-70+20*math.sin(x*9),0,6),'shinL':(92,0,0),'thighR':(-70-20*math.sin(x*9),0,-6),'shinR':(92,0,0)},du);s_=1-.30*du
    if en<.98: q=posed(p,'confiante',Z0,180,t=t,wind=.5);L.append(put(q[:3],(0,0,zp),0,s_))
    
    fe=1+1.2*rampa(x,1.6,2.6);F[0]=(*F[0][:3],F[0][3]*fe,F[0][4]*fe,F[0][5]*fe,8.5);eye=mix((3.6,6.9,8.0),(0,4.0,PZ+13.5),sm(z));at=mix((-.5,4.9,-14),(0,3.3,PZ),sm(z))
    return tela(join(*L),eye,at,44,'sala',F,luz=[([V(-1.4,0,PZ+.4),V(1.4,0,PZ+.4),V(1.4,5.1,PZ+.4),V(-1.4,5.1,PZ+.4)],(1,.72,.34),.55+.35*rampa(x,1.7,2.6),50+40*z)],t=t,ext=20,cen=(0,4,-14))
# ---- 6. o porao
BX=V(0,4.95,3.)   # onde a caixa fica, em pe, em cima dos caixotes
@unico
def _porao():
    """porao de pedra com o vao da porta (6.4 x 11.8) na parede do fundo, em z=-13, e o corredor claro atras"""
    r=don.rng;m=M();l=M();pe='#6a6470'
    for i in range(-7,7):
        for k in range(-7,6): m.quad(V(i*2.4,0,k*2.4),V(i*2.4+2.34,0,k*2.4),V(i*2.4+2.34,0,k*2.4+2.34),V(i*2.4,0,k*2.4+2.34),srgb('#57505a')*r.uniform(.8,1.15),'x',v=.03)
    blocos(m,-13,13,0,19,-13,pe,7,(-3.2,3.2,0,11.8))
    for s in(-1,1):
        q=M();blocos(q,-13,14,0,19,0,pe,9+s);a=static(q);R=rot('y',-s*90);T=a[0]@R.T+V(s*12.5,0,0);m.t+=list(T);m.c+=list(a[1]*.85);m.j+=['x']*len(a[2]);m.e+=[0]*len(a[2])
        box(m,(s*3.55,5.9,-12.8),(.7,12,.9),'x',srgb('#4a3428'))
    box(m,(0,12.2,-12.8),(8.6,.8,1.),'x',srgb('#4a3428'))
    [m.quad(V(a,c,-13.4),V(b,c,-13.4),V(b,d,-13.4),V(a,d,-13.4),srgb('#1d1a22'),'x') for a,b,c,d in((-14,-3.2,0,20),(3.2,14,0,20),(-3.2,3.2,11.8,20))]
    for z in(-9,-2,5): box(m,(0,17.5,z),(26,1.1,1.2),'x',srgb('#3f2d26'))
    box(m,(0,19.2,0),(27,.4,30),'x',srgb('#2c2430'))
    for x,z,s,g in((-8.6,-8,3.,12),(-8.4,-8.2,0,0),(8.4,-9.4,2.6,-20),(9.,-5.4,2.2,30),(-9.6,-3.,2.4,-8)):
        if s: caixote(m,(x,0,z),s,g)
    caixote(m,(-8.6,3.,-8),2.2,-25);barril(m,(7.6,0,-1.6),1.15);barril(m,(9.6,0,.6),1.05)
    caixote(m,(0,0,3),2.5,14);caixote(m,(0,2.5,3),1.,-8);box(m,(0,3.42,3),(2.9,.16,2.0),'x',srgb('#6a4a32'),rot('y',4))
    for k in range(8): m.quad(V(-9,0,-15.5-k*2.4),V(9,0,-15.5-k*2.4),V(9,0,-13.2-k*2.4),V(-9,0,-13.2-k*2.4),srgb('#a08468')*r.uniform(.88,1.08),'x',v=.02)
    box(m,(0,9,-26),(30,24,.5),'x',srgb('#c89a68'));[box(m,(s*13.5,9,-20),(.5,20,14),'x',srgb('#8a6a4c')) for s in(-1,1)]
    return static(m)
@unico
def teias():
    """teias presas a caixa, ao caixote e as correntes: fios radiais e aneis tortos"""
    r=np.random.default_rng(8);m=M();c=srgb('#c9c4cc')
    def fio(a,b,w=.028): d=b-a;box(m,(a+b)/2,(w,np.linalg.norm(d)+.02,w),'x',c*r.uniform(.8,1.1),align(V(0,1,0),d+[1e-5,0,0]))
    for o,P_ in((V(.35,.45,.42),[(1.25,1.65,.1),(-.6,1.75,.2),(-1.35,.6,.3),(-.9,-.9,.45),(.9,-1.2,.45),(1.5,-.1,.2)]),(V(-1.5,1.4,-.1),[(-1.0,1.5,.2),(-1.05,-.2,.2),(-2.5,-1.2,.1),(-3.4,.4,-.4),(-3.0,2.6,-.6),(-1.6,3.0,-.4)]),(V(1.75,-.7,.1),[(1.05,.9,.2),(1.05,-1.4,.2),(1.7,-2.2,.3),(3.0,-1.7,.1),(3.2,.2,-.3),(2.2,1.2,-.2)])):
        P=[V(*p) for p in P_];n=len(P)
        for p in P: fio(o,p)
        for k in(.28,.5,.72,.94):
            for i in range(n): a=o+(P[i]-o)*k*r.uniform(.94,1.04);b=o+(P[(i+1)%n]-o)*k;h=(a+b)/2*.86+o*.14;fio(a,h,.022);fio(h,b,.022)
    q=static(m);q[2][:]=.32;return q
def ferro(a,b,k,t,seed=0): q=corrente(a,b,k,t*.12,seed);return None if q is None else (q[0],q[1]/np.maximum(q[1].max(1,keepdims=True),1e-6)*srgb('#8d8894').max()*V(.9,.88,1.),np.zeros(len(q[2])))
CORR=[((-1.25,3.6,3.35),(1.35,6.0,3.35)),((1.3,3.6,3.35),(-1.3,5.7,3.38)),((-1.2,6.3,3.),(-8.5,14.,-3.)),((1.2,6.3,3.),(8.,15.,-4.))]
def presa(t,cai_=0):
    """as correntes em volta da caixa; cai_ = segundos desde que se soltaram"""
    return [put(q,(0,-9*max(0,cai_-.05*i)**2,0)) for i,(a,b) in enumerate(CORR) for q in [ferro(a,b,1,t,i)] if cai_<.9]
def passa(nome,x,lado,g,t,k=0,X=0,sai=1.25):
    """alguem passa na porta do porao, para, olha para dentro e desiste. g: aponta, testa, ombros ou sai"""
    e=rampa(x,0,.40);f=rampa(x,sai,sai+.5);px=X-lado*6.5*(1-e)+lado*7*f;an=x<.36 or x>sai+.06;v=22*math.sin(x*13)
    if an: return morador(nome,walk(t*11+k,1.),'serio',(px,0,-15.6),lado*90,t,k=k)[0]
    if g=='aponta': p=vive(nome,t,k,head=(4,v,0),spine=(6,0,0));kw=dict(hand=('R',(-.55,5.7+.12*math.sin(x*9),2.7)),maos={'R':'apontar','L':'solta'},pulso={'R':((0,-.12,1),(1,0,0))})
    elif g=='testa': p=vive(nome,t,k,head=(16,v*.7,0),spine=(10,0,0));kw=dict(hand=('R',(-.35,7.95,1.65)),maos={'R':'reta','L':'punho'})
    else: p=vive(nome,t,k,head=(0,v*.8,8),armL=(-22,0,36),armR=(-22,0,-36),foreL=(-62,0,0),foreR=(-62,0,0),spine=(-3,0,0));kw=dict(maos='aberta')
    return morador(nome,p,('serio','triste','ironico')[k%3],(px,0,-15.6),0,t,k=k,**kw)[0]
LUZP=[(0,8.5,-15.,2.6,1.75,.95,11),(0,8.8,-9.6,.75,.52,.32,7),(0,10,6,.30,.32,.44,9),(-5,9,9,.32,.27,.26,8)]
VAO=[V(-3.2,0,-13),V(3.2,0,-13),V(3.2,11.8,-13),V(-3.2,11.8,-13)]
def portas(f,ab2=0,k=1): return [put(folha(3.2,11.7),(-3.2,.05,-12.7),-100*(1-f)),put(folha(3.2,11.7),(3.2,.05,-12.7),180+100*(1-f)+ab2,R=None)]
# castelo de blocos que a equipe tenta montar
@unico
def _pecas():
    r=np.random.default_rng(12);P=[];a=srgb('#a99a84')
    def add(q,p): P.append((q,V(*p)))
    for x,z in((-1.75,0),(1.75,0)):
        for k in range(4): m=M();lathe(m,[(-.42,.62),(.40,.58),(.42,.50)],'x',a*r.uniform(.8,1.1),seg=8);add(static(m),(x,.42+.85*k,z))
        m=M();lathe(m,[(-.1,.78),(1.25,.03)],'x',srgb('#a8443a'),seg=8);add(static(m),(x,3.5,z))
    for k in range(3):
        for i in(-1,1): m=M();box(m,(0,0,0),(.95,.68,.7),'x',a*r.uniform(.75,1.1));add(static(m),(i*.56,.35+.70*k,0) if k else (i*.80,.35,0))
    for i in(-1,0,1): m=M();box(m,(0,0,0),(.42,.42,.6),'x',a*1.1);add(static(m),(i*.62,2.33,0))
    m=M();lathe(m,[(-.9,.62),(.9,.56),(.95,.5)],'x',a*.92,seg=8);add(static(m),(0,3.3,-.35));m=M();lathe(m,[(-.1,.80),(1.35,.03)],'x',srgb('#c98a34'),seg=8);add(static(m),(0,4.3,-.35));m=M();lathe(m,[(-.5,.05),(.6,.04)],'x','wood',seg=5);m.tri(V(.03,.55,0),V(.75,.32,0),V(.03,.08,0),srgb('#b8322a'),'x');m.tri(V(.03,.08,0),V(.75,.32,0),V(.03,.55,0),srgb('#b8322a'),'x');add(static(m),(0,5.9,-.35))
    o=sorted(range(len(P)),key=lambda i:P[i][1][1]);P=[P[i] for i in o];Q=[(V((-1 if i%2 else 1)*r.uniform(.5,3.7),r.uniform(.3,.5),r.uniform(-.5,1.2)),r.uniform(-1,1,3)*[95,180,95]) for i in range(len(P))];return P,Q
def castelo(o,t,cai_=-1,sobe=1.,bamba=0):
    """cai_: segundos desde que comecou a desabar; sobe 0..1: quanto ja foi remontado"""
    P,Q=_pecas();n=len(P);L=[]
    for i,((q,p),(f,g)) in enumerate(zip(P,Q)):
        if cai_>=0: x=max(0,cai_-.02*(n-i)*.6);k=livre(x/.55);y=max(f[1],p[1]+1.2*x-17*x*x)
        else: k=1-rampa(sobe,i/n*.85,i/n*.85+.15);y=p[1]*(1-k)+f[1]*k+1.3*math.sin(math.pi*k)
        w=bamba*p[1]*.05*math.sin(t*9);c=mix(p,f,k)+[w,0,0];c[1]=y;L.append(put(q,V(*o)+c,R=eul(*(g*k))@rot('z',-bamba*3*math.sin(t*9))))
    return join(*L)
def s_porao(u,D,t):
    e=em_('porao');b1=e('fantasia')-.42;b2=e('todo')-.18
    if b1<=u<b2:   # a versao que nunca fica de pe
        c1=e('problemas')+.02;c2=e('mostrar')-.02;s0,s1=c1+.75,c2-.42;L=[gabinete(),tampo((0,0,3.6),9.6,4.6,4.0,'#7a5236')];O=(0,4.02,3.5);q1=u-c1;q2=u-c2
        L.append(castelo(O,t,bamba=.4+1.2*rampa(u,b1,c1)) if u<c1 else castelo(O,t,q1) if u<s0 else castelo(O,t,sobe=(u-s0)/(s1-s0),bamba=.25+.7*rampa(u,s1,c2)) if u<c2 else castelo(O,t,q2))
        for q in(q1,q2): L+=[burst((0,5,3.8),q-.12,34,'#b7a78c',3,8,.13,.6)]
        con=s0<u<s1;ok=rampa(u,s1-.05,s1+.15)*(u<c2);cai=max(rampa(q1,.05,.3)*(u<s0+.1),rampa(q2,.05,.3))
        for i,(n,x,z,g) in enumerate((('mulher',-4.3,1.0,34),('jovem',4.3,1.0,-34),('bone',0,-1.3,0))):
            s=(1,-1,0)[i];tr=lambda j:.55*math.sin(t*(12+i*2)+j*2+i);f='surpreso' if .02<max(q1 if u<s0 else -1,q2)<.35 else 'triste' if cai>.5 else 'determinado' if con else 'feliz' if ok>.5 else 'curioso'
            p=vive(n,t,i,spine=(14*con+12*cai*(i!=2),0,0),head=(8+10*cai,(14*math.sin(t*9+i) if cai>.6 and i==1 else 0),0));hR,hL=(-.95+tr(0)*.6,5.35+tr(1)*.7,2.1),(.95+tr(2)*.6,5.35+tr(3)*.7,2.1)
            if con: kw=dict(hand=(('R',hR),('L',hL)),maos='pinca')
            elif ok>0: kw=dict(hand=(('R',(-1.5,5.6+1.2*ok,1.6)),('L',(1.5,5.6+1.2*ok,1.6))),maos='aberta')
            elif cai>0: a=(0,8.5-.4*(1-cai),.9);kw=dict(hand=(('R',(-.75,5.0+3.1*cai,1.5)),('L',(.75,5.0+3.1*cai,1.5))),maos='aberta')
            else: kw=dict(hand=(('R',(-1.,5.2,1.9)),('L',(1.,5.2,1.9))),maos='solta')
            L.append(morador(n,p,f,(x,.35 if i==2 else 0,z),g,t,k=i,**kw)[0])
        z=(u-b1)/(b2-b1);return tela(join(*L),mix((-1.5,9.8,20.4),(1.2,8.8,17.2),sm(z)),mix((0,6.9,1),(0,6.6,1),z),46,'sala',[(-3,12,8,1.35,.98,.58,10),(4,8,9,.6,.42,.28,8)],t=t,ext=16,cen=(0,5,0),shake=.10*max(0,1-abs(q1-.3)/.12)+.12*max(0,1-abs(q2-.3)/.12))
    L=[_porao(),put(caixa(0,t,0,.75),BX,8),put(teias(),BX,8),*presa(t)];F=[*LUZP];lz=.24;po=[VAO];pg=.0
    if u<b1:
        z=sm(u/1.75);L+=[passa('aba',u-.55,1,'aponta',t,0,-.6),passa('mulher',u-2.0,-1,'testa',t,1,.9,1.5)] if u>.55 else [];eye=mix((1.9,5.9,8.6),(2.1,9.6,16.0),z);at=mix((.1,5.2,3),(.3,6.4,-9),z);fe=0;esp=0
    else:
        x=u-b2;f0=e('todo')+.62;fe=rampa(u,f0,f0+.32);esp=rampa(u,f0+.62,f0+.95);sf=min(9,x+.42)
        for i,(n,X,g) in enumerate((('jovem',-2.1,'ombros'),('bone',.1,'testa'),('touca',2.2,'aponta'))): L.append(passa(n,sf+.06*i,1 if i<2 else -1,g,t+i*.13,i+2,X,9)) if fe<1 else 0
        z=x/(D-b2);eye=mix((-2.0,9.8,15.4),(-1.2,9.0,11.6),sm(z));at=mix((-.2,6.4,-9),(.3,6.6,-9),z)
        if esp>0: L.append(DN(idle(t,spine=(16,0,-14),head=(4,0,-10)),'curioso',(3.0-1.5*esp,0,-15.4),0,t=t,wind=.1))
    P=portas(fe*(1-.0*esp));P[0]=put(folha(3.2,11.7),(-3.2,.05,-12.7),-100*(1-fe));P[1]=put(folha(3.2,11.7),(3.2,.05,-12.7),180+100*(1-fe)+78*esp);L+=P;ap=1-fe*(1-.35*esp);F[0]=(0,8.5,-15.,2.6*ap,1.75*ap,.95*ap,11)
    luz=[(VAO,(1,.74,.42),.20*(1-fe),60),([V(-.12,0,-12.4),V(.12+2.6*esp,0,-12.4),V(.12+2.6*esp,11.6,-12.4),V(-.12,11.6,-12.4)],(1,.72,.38),.55*fe,16)]
    return tela(join(*L,motes(t,60,(0,8,0),(16,14,20),4,'#d8c8a8',.045,.25,1.0)),eye,at,48,'porao',F,luz=luz,t=t,ext=22,cen=(0,6,-3),expo=1.35)
# ---- 7. na contramao
def po(o,x,n=46,seed=2):
    """nuvem de poeira soprada para a frente (+z)"""
    if x<0 or x>1.5: return None
    r=np.random.default_rng(seed);k=livre(x/1.5);T=[];d=r.normal(0,1,(n,3))*[1.1,.75,.5]+[0,.55,2.6];p=V(*o)+r.normal(0,1,(n,3))*[.5,.7,.05]+d*k*r.uniform(.5,1.7,(n,1));s=.30*r.uniform(.4,1.2,n)*(1-x/1.5)**.6*min(1,x*9);m=M()
    for i in range(n): lathe(m,[(-s[i],.02),(-s[i]*.3,s[i]),(s[i]*.5,s[i]*.8),(s[i],.02)],'x',srgb('#a79c8c')*(.8+.4*r.random()),p[i],eul(*(r.uniform(0,360,3)+x*90)),seg=5)
    return static(m)
def s_contramao(u,D,t):
    e=em_('contramao');b1=e('porque')-.16;b2=e('fracasso')-.30;b3=e('então')-.14
    if u<b1:
        L=[_porao(),put(caixa(0,t,0,.75),BX,8),put(teias(),BX,8),*presa(t),*portas(0)];r=np.random.default_rng(5)
        for i,n in enumerate(('jovem','mulher','bone','touca','aba','loiro','moca','ferreiro')):
            x=u+.62-.21*i;s=-1 if i%2 else 1
            if x<0: continue
            z=9.5-15.5*x;k=rampa(-z,-4,13);px=s*mix(6.2+(i%3)*.8,2.15 if i%3 else 1.9,k);px=px if z>-15 else px+s*9*rampa(-z,15,24);yw=180-s*(math.degrees(math.atan2(4.,17))*(z>-13)-60*(z<-15))
            if z>-27: L.append(morador(n,corre(t*15+i*1.7,1.05,**({'armL':(-150,0,-10),'armR':(-150,0,10),'foreL':(-30,0,0),'foreR':(-30,0,0)} if i%4==1 else {})),'medo',(px,0,z),yw,t,k=i)[0])
        x=u/b1;zz=-19+17.2*x;L.append(DN(walk(u*7.6,.95,head=(-3,0,2)),mixe(VOZ['expr'],expr('confiante'),.4),(0,0,zz),0,t=t,wind=.35));z=sm(x)
        return tela(join(*L,motes(t,50,(0,7,-3),(16,12,20),4,'#d8c8a8',.05,.5,1.0)),mix((-1.6,7.4,15.6),(.9,7.2,12.6),z),mix((0,6.4,-6),(0,7.0,-3),z),48,'porao',LUZP,luz=[(VAO,(1,.74,.42),.18,60)],t=t,ext=22,cen=(0,6,-3),shake=.06*(1-x),expo=1.35)
    te=rampa(u,b1+.35,e('se')-.1);co=u-e('se')+.05;so=e('fracasso')+.02;x=u-so;br=0 if x<.42 else .55*rampa(x,.42,.62)*(.75+.25*math.sin(x*31)) +.75*rampa(x,1.0,2.3);pw=.75*(1-.85*rampa(x,.05,.4));L=[_porao(),*portas(0)];W0=V(0,0,.2)
    pega=rampa(u,b3-.15,b3+.25) if u>b3-.2 else 0;bo=BX+[0,.25*pega,.0]
    if u<b2:   # tira as teias e solta as correntes
        g=te;h=mix((-.9,6.35,2.6),(-3.3,6.9,1.2),g);h2=mix((1.1,5.6,2.5),(3.0,4.6,1.4),rampa(u,e('se')-.45,e('se')+.15));p=idle(t,spine=(9,-10*g,0),head=(10,14*(1-g)-10*g,0));q=DN(p,expr('curioso'),W0,0,t=t,wind=.12,hand=(('R',tuple(h-W0)),('L',tuple(h2-W0))),maos={'R':('pinca','punho',min(1,g*3)),'L':'segurar'})
        w=teias();L+=[q,put(caixa(0,t,0,.75),bo,8)];L.append(put(w,BX+[-2.6*g,1.2*g-.6*g*g,.2*g],8+30*g,1-.35*g) if g<.55 else put(parcial(w,2*(1-g)),BX+[-2.6*g,.9*g-1.2*(g-.5),.2*g],8+30*g,1-.35*g) if g<1 else None);L+=presa(t,co)
        z=(u-b1)/(b2-b1);return tela(join(*L,motes(t,70,(0,7,2),(10,10,8),4,'#d8c8a8',.045,.3,1.1)),mix((2.6,7.6,15.4),(-.4,7.2,13.2),sm(z)),(0,6.8,1),44,'porao',[*LUZP,(3,9,8,.75,.56,.40,8)],luz=[(VAO,(1,.74,.42),.12,60)],t=t,ext=20,cen=(0,6,-2),expo=1.4)
    if u<b3:   # sopra: a brasa acende
        s=rampa(x,-.28,.0)*(1-rampa(x,.42,.7));a=rampa(x,.5,1.1);ex=mixe(expr('serio',larg=.45,ab=.38,olho=.95),mixe(expr('surpreso',ab=0),expr('feliz',baixo=.08),rampa(x,1.1,1.8)),a);q=DN(idle(t,spine=(6+16*s,0,0),head=(10+2*s,0,5*a*math.sin(t*1.5)),bob=-.25*s),ex,W0,0,t=t,wind=.12,hand=(('R',(-1.35,4.75,2.5)),('L',(1.35,4.75,2.5))),maos='segurar',fala=x>.6)
        L+=[q,put(caixa(br,t,0,pw),bo,8-8*rampa(x,1,2)),po(BX+[0,.1,.4],x),faiscas(bo,t,24*min(1,br),1,4,2.2) if br>.1 else None];z=(u-b2)/(b3-b2);F=[*LUZP,(3,9,8,.55*(1-.5*a),.42*(1-.5*a),.32,8),luzc(bo+[0,.9,1.1],.85*br,t,4.6)]
        return tela(join(*L,motes(t,60,(0,7,2),(10,10,8),4,'#d8c8a8',.045,.3,1.1)),mix((1.6,7.0,13.4),(-.6,6.6,11.4),sm(z)),mix((0,6.6,1),(0,6.9,1),z),44,'porao',F,luz=[(VAO,(1,.74,.42),.10,60)],t=t,ext=20,cen=(0,6,-2),expo=1.4)
    z=(u-b3)/(D-b3);so=rampa(u,e('meu',0)-.1,e('jeito')+.1);ol=1-rampa(u,b3+.5,b3+.85);q=DN(idle(t,spine=(5,0,0),head=(7*ol-1,0,4*math.sin(t*1.3))),mixe(expr('sereno',oy=-.10*ol),expr('confiante',sorr=1.,larg=1.15),so),W0,0,t=t,wind=.16,hand=(('R',(-1.2,4.95,2.6)),('L',(1.2,4.95,2.6))),maos='segurar',pulso={'R':((.5,.35,.6),(1,.1,0)),'L':((-.5,.35,.6),(-1,.1,0))});bo=V(0,4.95,3.15)
    f=1+.12*math.sin(t*9)+.07*math.sin(t*21);return tela(join(*L,q,put(caixa(1.15,t),bo,0,1,eul(-16,0,0)),faiscas(bo,t,34,1,5,2.6)),mix((.9,6.2,11.6),(-.2,6.5,8.8),sm(z)),mix((0,7.0,0),(0,7.7,0),z),42,'porao',[(0,5.9,3.7,2.5*f,1.02*f,.30*f,4.6),(0,8.5,-15,1.3,.88,.48,11),(-5,9,7,.16,.17,.26,8)],t=t,ext=16,cen=(0,6,0),expo=1.3)
G['porao']=dict(sun=(-.35,.8,.5),sunc=(.16,.17,.24,.5),amb=((.030,.028,.040),(.075,.075,.11)),fog=((.045,.036,.045),.012,(.016,.014,.022),.9),expo=1.35,bloom=.6)
# ---- 8. do jeito dele: as mortes em sequencia, e a caixa ainda cai em cima
def _com_jeito(s,q,F):
    y=s.u-em('jeito','castiga')+.32
    if y<0: return q,F
    r=np.random.default_rng(8);r.uniform(-150,150);px=r.uniform(-1.5,1.5);h=.32;c=V(px,1.95,-1.0)
    y0=max(0,14*(1-(y/h)**2)) if y<h else 1.6*math.sin(math.pi*min(1,(y-h)/.36))*(y<h+.36);k=min(1,y/(h+.36));o=c+[0,y0,0];b=1.1
    return join(q,put(caixa(b,s.t),o,R=eul(-90,0,0)@rot('z',30+200*(1-k))),faiscas(o,s.t,22,1,5,2.4),burst(c,y-h,44,'#ffb060',3,11,.13,.6)),[*F,luzc(o+[0,1.6,0],1.1,s.t,5)]
# ---- 9. o palco
@unico
def cadeira(c='#7a3a34'):
    m=M();c=srgb(c);box(m,(0,2.55,0),(2.5,.42,2.3),'x',c);box(m,(0,4.3,-1.15),(2.5,3.2,.34),'x',c*1.1,rot('x',-6));[box(m,(x,1.2,z),(.22,2.4,.22),'x',srgb('#33262a')) for x in(-1,1) for z in(-.9,.9)];return static(m)
@unico
def _palco():
    r=don.rng;m=M()
    for i in range(-8,9): box(m,(i*1.9,-.3,-3),(1.84,.6,16),'x',srgb('#8a5a38')*r.uniform(.85,1.12))
    for i in range(-8,9): box(m,(i*1.9,-2.4,4.9),(1.84,3.8,.3),'x',srgb('#5a3626')*r.uniform(.85,1.1))
    for i in range(-10,11): x=i*1.5;m.quad(V(x,0,-10+.35*(i%2)),V(x+1.5,0,-10+.35*((i+1)%2)),V(x+1.5,24,-10+.35*((i+1)%2)),V(x,24,-10+.35*(i%2)),srgb('#4a2030')*(1 if i%2 else .75),'x')
    for s in(-1,1): box(m,(s*13.2,10,4.4),(3.4,28,1.4),'x',srgb('#7a4a30'));box(m,(s*11.4,10,4.9),(.5,28,1.0),'x',srgb('#c9964a'))
    box(m,(0,21.6,4.4),(30,4.4,1.4),'x',srgb('#7a4a30'));box(m,(0,19.2,4.9),(24,.5,1.),'x',srgb('#c9964a'))
    for i in range(12): x=-11+i*2;m.tri(V(x,19.2,4.4),V(x+2,19.2,4.4),V(x+1,16.9,4.5),srgb('#a8342a')*(1 if i%2 else .85),'x');m.tri(V(x+2,19.2,4.4),V(x,19.2,4.4),V(x+1,16.9,4.5),srgb('#a8342a'),'x')
    box(m,(0,-4.4,22),(60,.5,40),'x',srgb('#4a3036'))
    return static(m)
def pano(ab,t):
    """cortina do palco: ab 0 fechada, 1 aberta"""
    m=M();c=srgb('#b0322a');n=12
    for s in(-1,1):
        a,b=9.0*ab,11.4;w=lambda i:a+(b-a)*i/n;z=lambda i:3.4+(.28+.5*ab)*(1 if i%2 else -1)+.12*math.sin(t*3+i)*(1-ab)
        for i in range(n): p=[V(s*w(i),.05,z(i)),V(s*w(i+1),.05,z(i+1)),V(s*w(i+1),19.4,z(i+1)),V(s*w(i),19.4,z(i))];p=p if s>0 else p[::-1];m.quad(*p,c*(1.08 if i%2 else .72),'x',v=.02)
    return static(m)
CAD=[(x,z) for z in(11.5,16.5,21.5) for x in(-5.4,-1.8,1.8,5.4)]
CRUZ=dict(hand=(('R',(.62,5.35,1.45)),('L',(-.62,5.0,1.55))),maos='solta')
def s_palco(u,D,t):
    e=em_('palco');b1=e('reação')-.42;b2=e('depois')-.10;b3=e('decidiu')-.28
    F=[(0,15,6,3.0,2.3,1.4,11),(0,5.5,6.5,.8,.6,.4,8)]
    if u<b1 or b2<=u<b3:
        fim=u>=b2;x=u-(b2 if fim else 0);lx=e('lixo')-.02-b2;L=[_palco(),*[put(cadeira(),(X,-4.15,z),180) for X,z in CAD]]
        if not fim:
            ab=rampa(u,.05,.95);er=rampa(u,.55,1.0);L.append(pano(ab,t));c=V(0,5.0+3.9*er,2.6-.5*er);q=DN(idle(t,spine=(-3*er,0,0),head=(-4*er,0,3*math.sin(t*3))),mixe(expr('feliz'),VOZ['expr'],.25),Z0,0,t=t,wind=.25,hand=(('R',(-1.25,c[1]-.3,c[2]-.4)),('L',(1.25,c[1]-.3,c[2]-.4))),maos='segurar',pulso={'R':((.4,.8,.4),(1,.1,0)),'L':((-.4,.8,.4),(-1,.1,0))});L+=[q,put(caixa(1.2,t),c+[0,1.0*er,0],8*math.sin(t*2.2)),faiscas(c,t,30,1,6,3)]
            for i,(X,z) in enumerate(CAD): L.append(morador(NOMES[(i*5+1)%10],sitp(t,bob=-1.6),'neutro',(X,-4.15,z),180,t,k=i)[0])
            z=sm(u/b1);F.append(luzc(c+[0,1,1.6],.9*er,t,5));return tela(join(*L),mix((-1.4,6.2,31),(.6,6.8,25.5),z),mix((0,7.4,0),(0,7.6,0),z),44,'sala',F,luz=[([V(-1.6,22,3),V(1.6,22,3),V(6,0,3),V(-6,0,3)],(1,.86,.6),.16*ab,40)],t=t,ext=26,cen=(0,4,6),expo=1.2)
        y=x-lx;tr=rampa(x,.0,1.0);bx=V(5.2,max(0,22*(1-((y+.30)/.30)**2)) if y<0 else 0,-.6);amb=.75*(1-.45*tr);sus=rampa(y,-.02,.08);c=V(-1.9,5.2-.7*tr,2.6);q=DN(idle(t,head=(8*tr-6*sus,26*sus,0),spine=(6*tr-6*sus,8*sus,0),bob=-.1*tr+.35*max(0,1-abs(y-.08)/.1)),mixe(mixe(expr('feliz'),expr('triste'),tr),expr('surpreso',ox=.08),sus),(-1.9,0,0),0,t=t,wind=.1,hand=(('R',(-1.2,c[1]-.35,2.2)),('L',(1.2,c[1]-.35,2.2))),maos='segurar',pulso={'R':((.5,.35,.6),(1,.1,0)),'L':((-.5,.35,.6),(-1,.1,0))})
        L+=[pano(1,t),q,put(caixa(1.1-.6*tr,t),c,-4),put(lixeira(),bx) if y>-.31 else None,burst((5.5,.4,1.5),y,50,'#cbb89a',4,13,.16,.6),luzc and None];L.append(morador('aba',walk(t*8,1.),'serio',(4.4-6.5*x,-4.15,9.),-90,t)[0]) if x<1.7 else 0
        z=x/(b3-b2);F=[(-1.5,15,6,2.4*(1-.2*tr),1.85*(1-.2*tr),1.2,10),(5,14,7,1.1,.85,.62,8),luzc(c+[0,.6,1.6],.6,t,4)];return tela(join(*L),mix((.0,9.8,27),(.6,8.0,22.5),sm(z)),mix((0,5.9,0),(1.0,6.2,0),sm(z)),44,'sala',F,t=t,ext=26,cen=(0,4,6),shake=.34*max(0,1-abs(y-.04)/.2)*(y>0),expo=1.2)
    if u<b2:   # a plateia
        x=u-b1;L=[_palco(),*[put(cadeira(),(X,-4.15,z),180) for X,z in CAD]];lev={2:.35,5:.15,7:.7,8:.0,10:.5,3:1.0}
        for i,(X,z) in enumerate(CAD):
            n=('aba','bone','mulher','velho','moca','touca','loiro','jovem','ferreiro','avo','pai','mae')[i];kw={};f='serio';p=sitp(t+i,bob=-1.6,head=(2,20*math.sin(x*7+i) if i in(0,4,9) else 0,0),spine=(4,0,0));o=V(X,-4.15,z);yw=180
            if i in lev:
                y=x-lev[i];k=rampa(y,0,.28);p=pm(p,walk(t*10+i,1.) if y>.28 else idle(t),k);s=1 if X>0 else -1;o=o+[s*6.8*max(0,y-.28),0,-1.6*k];yw=180-s*90*rampa(y,.18,.4);f='bravo' if i%2 else 'serio'
            elif i==1: a=rampa(x,.1,.45)*(1-rampa(x,1.05,1.4));kw=dict(hand=('R',(-.12,4.9+2.3*a,1.55+.15*a)),maos={'R':'reta','L':'solta'},voz=0);f=mixe(expr('vazio'),expr('dor',angL=-.2,angR=-.2,ab=.9,larg=.8,sorr=0),a);p.update(head=(2-14*a,0,6*a))
            else: kw=CRUZ if i in(0,4,6,9) else {};f=('bravo','serio','ironico','vazio')[i%4]
            L.append(morador(n,p,f,o,yw,t,k=i,**kw)[0])
        z=x/(b2-b1);return tela(join(*L),mix((-1.6,7.4,-7.5),(.6,6.6,-4.0),sm(z)),mix((0,.9,15),(.2,.6,15),z),50,'sala',[(0,12,3,2.4,1.8,1.1,14),(-3,4,4,.9,.66,.42,9)],t=t,ext=26,cen=(0,0,14),expo=1.3)
    # o mapa: a caixa fica presa no Japao
    x=u-b3;g=e('não')+.02-b3;y=x-g;L=[mapa(),mesa_mapa()];h=4.6+9*(1-rampa(x,.05,.75))-(4.6+.9*(1-1))*rampa(x,g-.30,g-.01)**2 if y<0 else .35*max(0,math.sin(math.pi*min(1,y/.2)))*(y<.2);hh=h if y<.14 else 7*rampa(y,.14,.6);c=V(.35,1.55,-.35);L+=[put(caixa(1.2,t),c,12,.78),put(gaiola(),(.35,h,-.1)),burst((.35,.3,1.8),y,40,'#e8c890',4,10,.12,.5),mao_terno(V(.35,hh+6.15,-.1),t,('segurar','aberta',rampa(y,.12,.3)),2.7,eul(0,-90,0)@eul(0,0,-14),'pinca',8)]
    L.append(faiscas(c,t,26,1,4,2.2));z=x/(D-b3);k=1-.55*rampa(y,0,.4);F=[luzc(c+[0,1.4,1.4],1.1*k,t,4.5),(-4,13,8,1.5,1.12,.72,12)];return tela(join(*L),mix((-1.6,13.2,18.2),(1.0,11.0,15.6),sm(z)),mix((.2,4.4,-2.),(.3,3.4,-1),sm(z)),47,'sala',F,t=t,ext=16,cen=(0,2,-2),shake=.26*max(0,1-abs(y-.03)/.16)*(y>0),expo=1.2)
@unico
def gaiola(r=2.75,h=4.6):
    """gaiola de ferro, sem fundo, com argola em cima (a argola fica em y=6)"""
    m=M();c=srgb('#5d5862');n=14
    for y,w in((.12,.26),(h*.62,.16)): [box(m,(r*math.sin(a),y,r*math.cos(a)),(2*math.pi*r/n+.08,w,w),'x',c*1.2,rot('y',math.degrees(a))) for a in(2*math.pi*(i+.5)/n for i in range(n))]
    for i in range(n):
        a=2*math.pi*i/n;P=[V(r*q*math.sin(a),y,r*q*math.cos(a)) for y,q in((0,1),(h*.72,1),(h*.93,.74),(h*1.06,.36),(h*1.1,.05))]
        for p,q in zip(P,P[1:]): d=q-p;box(m,(p+q)/2,(.13,np.linalg.norm(d)+.05,.13),'x',c,align(V(0,1,0),d+[1e-5,0,0]))
    for i in range(10): a=2*math.pi*i/10;box(m,(.42*math.sin(a),h*1.1+.55+.42*math.cos(a),0),(.30,.13,.13),'x',c*1.5,rot('z',-math.degrees(a)))
    return static(m)
# ---- o mapa: oeste para a camera, leste para o fundo
JP=[[(33.9,130.9),(33.2,132.),(31.4,131.2),(31.2,130.2),(32.7,129.7)],[(34.3,134.),(33.5,134.3),(32.9,133.),(33.4,132.1),(34.,132.9)],[(34.,130.9),(35.6,133.2),(35.7,135.6),(37.4,136.9),(37.,137.4),(38.5,139.5),(40.6,139.9),(41.4,140.9),(41.3,141.4),(39.5,142.),(38.3,141.1),(36.8,140.8),(35.7,140.8),(34.9,139.9),(35.2,138.9),(34.6,138.1),(34.6,136.9),(33.5,135.8),(34.5,135.),(34.6,133.9),(34.2,132.3)],[(41.6,140.1),(43.2,140.4),(45.4,141.7),(44.2,143.5),(43.9,145.1),(43.2,145.4),(42.,143.2),(42.5,141.5),(41.8,141.)]]
EUA=[(48.4,-124.6),(49,-123),(49,-95),(46.5,-85),(42,-83),(45,-75),(47.3,-69),(44.8,-67),(41.5,-70.5),(40.5,-74),(35.3,-75.6),(31,-81.3),(25.3,-80.4),(29.8,-84),(30,-90),(29,-95),(26,-97.2),(29.5,-102),(31.5,-106.5),(31.4,-111),(32.6,-117.1),(34.4,-120.5),(38,-123),(42,-124.4)]
CAN=[(49.3,-123.4),(54,-130.5),(59,-139),(66,-140),(66,-70),(52,-56),(47.6,-69),(45.3,-75),(42.4,-83),(46.8,-85),(49.3,-95)];MEX=[(32.3,-117),(31.2,-111),(31.2,-106.5),(29.2,-102),(25.7,-97.4),(21,-97.3),(18.5,-95),(21,-90),(21,-87),(15.5,-88),(8,-83),(8,-80),(14,-92),(16,-99),(20,-105.5),(24,-108),(30,-113),(24,-110.5),(28,-115)]
def geo(lat,lon):
    """latitude e longitude para o plano do mapa: norte para -x, leste para -z. O Pacifico foi encurtado"""
    L=lon%360;z=(L-138)*.44 if L<150 else 5.28+(L-150)*.155 if L<236 else 18.6+(L-236)*.24;return V(-(lat-37.5)*(.44 if L<190 else .44),0,-z)
def orelha(P):
    """triangulos de um poligono simples no plano xz"""
    P=[np.array(p) for p in P];ar=lambda a,b,c:(b[0]-a[0])*(c[2]-a[2])-(b[2]-a[2])*(c[0]-a[0]);A=sum(P[i][0]*P[(i+1)%len(P)][2]-P[(i+1)%len(P)][0]*P[i][2] for i in range(len(P)))
    if A<0: P=P[::-1]
    I_=list(range(len(P)));T=[]
    while len(I_)>3:
        for k in range(len(I_)):
            a,b,c=P[I_[k-1]],P[I_[k]],P[I_[(k+1)%len(I_)]]
            if ar(a,b,c)<=1e-9 or any(ar(a,b,P[j])>0 and ar(b,c,P[j])>0 and ar(c,a,P[j])>0 for j in I_ if j not in(I_[k-1],I_[k],I_[(k+1)%len(I_)])): continue
            T.append((a,b,c));I_.pop(k);break
        else: break
    T.append(tuple(P[i] for i in I_[:3]));return T,P
def terra(m,P,c,h=.34):
    T,Q=orelha([geo(*p) for p in P])
    for a,b,d in T: m.tri(d+[0,h,0],b+[0,h,0],a+[0,h,0],c*don.rng.uniform(.93,1.07),'x')
    for i in range(len(Q)): a,b=Q[i],Q[(i+1)%len(Q)];m.quad(a,a+[0,h,0],b+[0,h,0],b,c*.55,'x');m.quad(b,b+[0,h,0],a+[0,h,0],a,c*.55,'x')
@unico
def mapa():
    """mapa de mesa do Pacifico, do Japao (perto) aos Estados Unidos (longe)"""
    r=don.rng;m=M();a_=srgb('#3f5a60')
    for i in range(-10,10):
        for k in range(-3,24): z=6-k*2;m.quad(V(i*1.6,0,z),V(i*1.6+1.6,0,z),V(i*1.6+1.6,0,z-2),V(i*1.6,0,z-2),a_*r.uniform(.90,1.08),'x',v=.02)
    for i in range(26): x,z=r.uniform(-9,9),-7-r.uniform(0,13);m.quad(V(x-.5,.03,z),V(x,.03,z-.14),V(x+.5,.03,z),V(x,.03,z+.05),a_*1.55,'x')
    for P in JP: terra(m,P,srgb('#d8a860'))
    terra(m,EUA,srgb('#d8a860'));terra(m,CAN,srgb('#8a7a5c'),.22);terra(m,MEX,srgb('#8a7a5c'),.22);return static(m)
@unico
def mesa_mapa():
    m=M();c=srgb('#6a4630')
    for s in(-1,1): box(m,(s*16.4,-.1,-17),(.9,.8,54),'x',c)
    box(m,(0,-.1,10.4),(33.6,.8,.9),'x',c);box(m,(0,-1.2,-17),(60,.4,90),'x',srgb('#2c1e1c'));return static(m)
# ---- 10. de boca em boca
@unico
def _loja():
    """loja pequena no plano z=0: vitrine grande (x -4.6 a 1.2, y 2.6 a 7.8), porta a direita, toldo e fundo aceso. Devolve (parede, luz)"""
    r=don.rng;m=M();l=M();pe='#5f5662';ma=srgb('#5a3826')
    blocos(m,-7.2,7.2,0,16,0,pe,5,(-4.6,5.9,0,7.9),(1.2,1.7),(1.8,3.2));blocos(m,-4.6,1.5,0,2.4,.02,'#54495a',6,None,(1.1,1.3),(1.6,2.6))
    for x in(-4.75,1.35,2.45,6.0): box(m,(x,4.,.12),(.34,8.0,.5),'x',ma)
    box(m,(.6,7.95,.14),(13.6,.5,.7),'x',ma*1.1);box(m,(-1.7,2.5,.3),(6.4,.34,1.4),'x',ma*1.3);box(m,(1.9,4,-.1),(.8,8,.3),'x',srgb('#4c4350'))
    box(l,(-1.7,5.2,-4.4),(6.6,5.4,.1),'x',srgb('#e8a45a'));box(m,(-1.7,2.55,-2.2),(6.4,.2,4.4),'x',srgb('#7a4e30'));[box(m,(s*3.15-1.7,5.2,-2.2),(.12,5.4,4.4),'x',srgb('#a8683a')) for s in(-1,1)]
    for y in(3.9,5.7): box(m,(-1.7,y,-4.0),(6.2,.14,.8),'x',ma);[box(m,(-4.5+.62*i,y+.07+.55*q,-3.9),(.5,1.1*q,.16),'x',srgb(('#7a4a4a','#4f6f74','#8a6a3a','#5a4a6a')[(i*3+int(y))%4])*.9) for i in range(10) for q in(r.uniform(.8,1.1),) if r.random()<.8]
    lathe(m,[(2.62,.8),(3.0,.7),(3.05,.9),(3.2,.9)],'x',srgb('#8a5a38'),(-1.7,0,-1.2),seg=8)
    for i in range(12):   # toldo listrado
        x=-6.9+i*1.15;c=srgb('#a8342a' if i%2 else '#d8c6a2');m.quad(V(x,8.6,3.0),V(x+1.15,8.6,3.0),V(x+1.15,10.6,.2),V(x,10.6,.2),c,'x');m.quad(V(x+1.15,8.6,2.98),V(x,8.6,2.98),V(x,10.6,.18),V(x+1.15,10.6,.18),c*.5,'x');m.quad(V(x,7.9,3.0),V(x+1.15,7.9,3.0),V(x+1.15,8.6,3.0),V(x,8.6,3.0),c*.9,'x')
    for i,x in enumerate((-4.4,0,4.4)): janela_(m,l,x,13.2,1.7,2.4,.1,i==1)
    chao(m,-24,24,-3,30,'#6f6674',2.1,4,.14);L=[]
    for x,g,s in((-14,8,3),(14,-8,8)): q=casa(11,16 if x<0 else 18,s,1);L.append((put(q[0],(x,0,-.6),g),put(q[1],(x,0,-.6),g)))
    b=static(l);b[2][:]=1.15;return join(static(m),*[a for a,_ in L]),join(b,*[z for _,z in L])
def porta_loja(ab): return put(folha(3.1,7.6),(5.8,.05,.05),180+100*ab)
def ideia(o,t,k,seed=0): return join(chama(o,t,.62*k,seed),motes(t+seed,int(10*k),V(*o)+[0,1,0],(1,2.4,1),seed,'#ffd070',.05,1.6,2.6,.2)) if k>.2 else None   # a luzinha de quem ja sabe
def s_boca(u,D,t):
    e=em_('boca');b1=e('só')-.06;b2=e('outro')-.10;b3=e('cara')-.12;b4=e('você')-.08
    if u<b1:   # a loja: alguem leva a caixa
        pg=e('cópias')-.10;sa=pg+.62;L=[*_loja()];g=rampa(u,pg-.45,pg);x=u-pg;s=u-sa;ab=rampa(s,-.30,.10);L.append(porta_loja(ab));cx=V(-1.7,4.68,-1.2);br=1.1
        if s<0:   # do lado de dentro, atras da vitrine
            px=mix(3.6,.25,rampa(u,.35,1.15))+3.6*rampa(x,.2,.62);an=.35<u<1.15 or x>.2;p=walk(t*10,.8) if an else vive('jovem',t,0,head=(8,-14,0));alvo=mix((-1.0,5.2,1.6),(-1.75,7.0,1.6),g)
            q,I_=morador('jovem',p,'feliz' if x>-.2 else 'curioso',(px,-2.2,-2.6),-90*(u<1.15)*an+90*(x>.2),t,k=1,hand=None if an else ('R',tuple(alvo)),maos={'R':'segurar'});L.append(q)
            o=cx if x<0 else mix(cx,V(px-.9,5.0,-1.0),rampa(x,0,.25))
        else: z=s*6.6;px=4.2-.35*z;q,I_=morador('jovem',walk(t*10.5,1.),'feliz',(px,0,-1.2+z),-6,t,k=1,hand=(('R',(-1.1,4.7,2.0)),('L',(1.1,4.7,2.0))),maos='segurar');L.append(q);o=I_['g']((0,4.95,2.25))
        L+=[put(caixa(br,t),o,0 if x>0 else 14*math.sin(t*1.1),1. if x<0 else .95),faiscas(o,t,22,1,3.5,1.8)];z=sm(u/b1);F=[luzc(V(*o)+[0,.5,1.5],.8,t,4.2),(-1.7,7.2,2.6,1.9,1.2,.55,7),(4,9,11,.42,.34,.36,10)]
        k=rampa(u,pg+.1,pg+1.0);return tela(join(*L),mix(mix((-1.0,6.3,21),(-1.4,6.3,15.2),sm(u/pg)),(2.6,6.6,17.6),k),mix((-1.0,6.6,0),(1.6,5.9,1),k),46,'noite_',F,t=t,ext=22,cen=(0,5,3))
    if u<b2:   # um conta para outro, que conta para mais dois
        x=u-b1;h1=e('contava')-.12-b1;h2=h1+.42;L=[*_loja(),porta_loja(0)];P=[('jovem',-1.9,8,72),('mulher',1.8,8.4,-72),('loiro',4.9,5.0,-60),('moca',2.0,3.2,-10)];A=[1,rampa(x,h1,h1+.2),rampa(x,h2,h2+.2),rampa(x,h2+.12,h2+.32)];F=[(0,11,17,.42,.34,.36,10),(-1.7,7.2,2.6,1.5,.95,.45,7)]
        for i,(n,X,Z,g) in enumerate(P):
            tk=(x<h1+.05) if i==0 else h1+.1<x if i==1 else False;gg=g+(150*rampa(x,h1+.10,h1+.38) if i==1 else 0);p=faz('conversa',n,t*1.6,i) if tk else vive(n,t,i,head=(-4,0,0),spine=(-4*A[i],0,0),armL=(-20*A[i],0,16*A[i]),armR=(-20*A[i],0,-16*A[i]))
            q,I_=morador(n,p,'feliz' if A[i]>.5 else 'curioso',(X,0,Z),gg,t,k=i,voz=.65*abs(math.sin(t*11))*tk,maos='aberta' if tk else 'solta');L.append(q);o=I_['g']((0,9.6 if n!='jovem' else 10.2,0));L.append(ideia(o,t,1.5*A[i],i));F.append(luzt(o+[0,-.8,1.2],t,.75*A[i],i,4.5))
        z=x/(b2-b1);return tela(join(*L),mix((-2.2,7.6,24.5),(2.6,8.8,26.0),sm(z)),mix((-.2,6.6,6),(1.6,6.8,5),z),44,'noite_',F,t=t,ext=20,cen=(0,5,5))
    if u<b3:   # a cidade, do alto: as luzinhas se espalham
        x=u-b2;z=x/(b3-b2);P,d=ruas();R_=4+62*z**1.25;k=np.clip((R_-d)/5,0,1);i=k>0;q=fogo(np.c_[P[i,0],np.full(i.sum(),1.1),P[i,1]],t,1.0*k[i]+.02,1.6,1.4,4) if i.any() else None;m=motes(t,90,(0,8,0),(60,14,60),4,'#ffc060',.16,3,2.8)
        F=[(0,7,0,2.6*z,1.3*z,.45*z,12+26*z)];return tela(join(cidade_alta(),q,m),mix((6,44,50),(-4,62,62),z),(0,0,2),46,'noite_',F,t=t,ext=72,cen=(0,0,0),fog=((.05,.045,.09),.004,(.02,.02,.045),.8))
    L=[*_loja(),porta_loja(0)];F=[(-1.7,7.2,2.6,1.3,.8,.4,7)];bz=(8.6)
    if u<b4:   # cara, esse jogo me matou vinte vezes
        x=u-b3;z=x/(b4-b3);w=math.sin(t*9);ma=rampa(u,e('matou')-.15,e('matou')+.05)*(1-rampa(u,e('matou')+.35,e('matou')+.55));vi=rampa(u,e('vinte')-.12,e('vinte')+.08);ex=mixe(expr('surpreso',ab=0,olho=1.12),expr('feliz',ab=0,olho=1.1),vi)
        p=vive('jovem',t,0,spine=(6+5*w*.4,0,0),head=(-4+5*math.sin(t*6.3),0,-14*ma));rh=mix(mix((-.4,5.6,3.0),(-.15,6.95,1.75),ma),(-1.9,6.9+.3*w,2.0),vi);lh=mix((1.0,5.7,3.0),(1.9,6.9-.3*w,2.0),vi)
        a,_=morador('jovem',p,ex,(-1.75,0,bz),52,t,k=0,voz=VOZ['ab'],hand=(('R',tuple(rh)),('L',tuple(lh))),maos={'R':('segurar','reta',ma) if vi<.5 else 'aberta','L':'segurar' if vi<.5 else 'aberta'});b,_=morador('bone',vive('bone',t,3,spine=(-5-3*vi,0,0),head=(-3,6*math.sin(t*3),0)),mixe(expr('curioso'),expr('surpreso'),vi),(2.05,0,bz-.3),-58,t,k=3)
        o1,o2=(-1.75,10.3,bz),(2.05,10.2,bz-.3);L+=[a,b,ideia(o1,t,1,0),ideia(o2,t,rampa(u,e('vezes'),e('vezes')+.25),1)];F+=[luzt((-1.6,9.6,bz+1.6),t,.9,0,5),(1,8,18,.95,.72,.55,9)]
        return tela(join(*L),mix((.9,8.0,20.6),(-.5,8.2,18.6),sm(z)),(.1,7.7,bz),40,'noite_',F,t=t,ext=16,cen=(0,5,6),shake=.02)
    x=u-b4;z=x/(D-b4);k=rampa(x,.05,.36);k2=rampa(u,e('jogar')-.12,D);c=V(.1,5.0+.3*k,2.0+2.1*k+1.5*k2);q,I_=morador('jovem',vive('jovem',t,0,spine=(4+8*k,0,0),head=(-6-4*k,0,5*math.sin(t*5))),expr('feliz',ab=0,olho=1.12),(-.1,0,bz),0,t,k=0,voz=VOZ['ab'],hand=(('R',(-1.15,c[1]-.3,min(3.0,c[2]-.5))),('L',(1.15,c[1]-.3,min(3.0,c[2]-.5)))),maos='segurar');o=I_['g'](V(0,c[1],c[2]-.1))
    L+=[q,put(caixa(1.2+.4*k2,t,0),o,0,1,eul(-8*k,0,6*math.sin(t*6)*(1-k2))),faiscas(o,t,30,1,5,2.6),ideia((-.1,11.1,bz),t,1,0)]
    for i,(n,X,Z) in enumerate((('bone',-3.6,4.6),('mulher',3.4,4.2),('loiro',5.4,1.8),('moca',-5.2,1.6))): L+=[morador(n,faz('acena' if i%2 else 'danca',n,t,i),'feliz',(X,0,Z),0,t,k=i,maos='aberta')[0],ideia((X,11.,Z),t,1,i)]
    F+=[luzc(V(*o)+[0,.7,1.4],1.0,t,4.6),(1,10,19,.95,.72,.55,9)];return tela(join(*L),mix((.7,7.5,21.5),(0,7.2,19.0),sm(z)),mix((0,7.2,bz),(0,6.8,bz),z),40,'noite_',F,t=t,ext=18,cen=(0,5,6))
G['noite_']=dict(sun=(-.5,.75,.35),sunc=(.20,.23,.40,.5),amb=((.045,.040,.060),(.10,.10,.17)),fog=((.075,.060,.105),.012,(.030,.030,.065),.9),expo=1.38,bloom=.6)
# ---- 11. o outro lado do oceano
JAP,USA_=geo(36.2,139.2)+[0,.4,0],geo(38.5,-100)+[0,.4,0]
ALT280=26.;TOPO=lambda n:ALT280*n/280   # a torre e proporcional: 75 mil bate na placa, 280 mil vai ate o alto
def conta75(u,e): a,b,c,d=e('mil')-.25,e('vendeu')-.10,e('duzentas')-.05,e('mil',1)+.02;return 62*rampa(u,a-.9,a)+13*rampa(u,a,b)**2 if u<b else 75+30*rampa(u,b,c)+175*rampa(u,c,d)**.8
@unico
def placa(l):
    m=M();c=srgb('#9a6a3e')
    for k in range(3): box(m,(l*1.95,(k-1)*.98,0),(3.86,.93,.36),'x',c*don.rng.uniform(.85,1.12))
    box(m,(l*3.3,0,.2),(.4,2.9,.14),'x',c*.6);return static(m)
def s_oceano(u,D,t):
    e=em_('oceano');b1=e('esperava')-.30;b2=e('chefe')-.38;TX.clear()
    if u<b1:
        L=[mapa(),mesa_mapa()];k=rampa(u,.12,.75);hy=.0+8*k**1.3;hx=.35-26*rampa(u,.42,1.05)**1.5;L+=[put(gaiola(),(hx,hy,-.1)),mao_terno(V(hx,hy+6.15,-.1),t,'segurar',2.7,eul(0,-90,0)@eul(0,0,-14),'pinca',8,cor='#3f5f4c')];c=V(.35,1.55,-.35);L+=[put(caixa(1.3,t),c,12,.78),faiscas(c,t,30,1,5,2.4)]
        a=rampa(u,.62,e('estados')+.05);A_,B_=JAP+[0,1.2,0],USA_;ar=lambda q:mix(A_,B_,q)+[1.2*math.sin(math.pi*q),6.2*math.sin(math.pi*q),0];F=[luzc(c+[0,1.4,1.4],1.1,t,4.5),(-4,13,8,1.3,1.,.66,12)]
        if a>0: n=int(150*a)+1;P=np.array([ar(min(a,i/150)) for i in range(n)]);L.append(fogo(P,t,np.linspace(.26,.46,n),.45,1.3,3));o=ar(a);L.append(fogo(o+np.random.default_rng(2).normal(0,.18,(20,3)),t,.75,.8,1.6,5));F.append((*(o+[0,.6,0]),2.4,1.05,.32,7))
        z=u-e('estados')
        if z>0: r=np.random.default_rng(7);T_,_=orelha([geo(*p) for p in EUA]);Q=[];[Q.append((lambda w,q:(w[0]*q[0]+w[1]*q[1]+w[2]*q[2]))(r.dirichlet((1,1,1)),T_[r.integers(len(T_))])+[0,.45,0]) for _ in range(90)];Q=np.array(Q);d=np.linalg.norm(Q-USA_,axis=1);k_=np.clip((z*16-d)/1.5,0,1);L+=[fogo(Q[k_>0],t,.55*k_[k_>0],.9,1.4,6),burst(USA_,z,50,'#ffc060',4,9,.16,.7)];F.append((*(USA_+[0,2.5,1]),3.2*min(1,z*3),1.5*min(1,z*3),.5*min(1,z*3),10))
        z=rampa(u,.35,e('estados')+.2);eye,at=mix((.8,9.6,13.4),(1.2,11.5,-1.5),z),mix((.3,2.4,-1),(.0,1.2,-21.),z);TX.append((JAP+[0,3.9,0],'JAPÃO',1-rampa(u,.4,.9),1));TX.append((USA_+[0,4.6,0],'ESTADOS UNIDOS',rampa(u,e('estados')-.05,e('estados')+.25),1));TX_CAM[:]=[eye,at,46]
        return tela(join(*L),eye,at,46,'sala',F,t=t,ext=26,cen=(0,2,-12),expo=1.2)
    if u<b2:   # a torre de caixas quebra a placa
        n=conta75(u,e);q=e('vendeu')-.10;x=u-q;h=TOPO(n);th=.60;L=[chao_escuro()];r=np.random.default_rng(3);yaw=r.uniform(-9,9,60);C0=_deitada()
        for i in range(int(h/th)+1): y=h-th*(i+.5);L.append(put(C0 if y>.0 else C0,(.10*math.sin(i*2.1),y,0),yaw[int(n*0)+i%60] if False else yaw[i%60],1.42)) if y>-.6 else 0
        L.append(put(caixa(1.3,t),(0,h+.02,0),yaw[0],1.42,eul(-90,0,0)));L.append(faiscas((0,h,0),t,30,1,5,3))
        yp=TOPO(75)+1.55;pl=rampa(u,b1+.10,e('setenta')+.0)
        for s in(-1,1):
            if x<0: o=V(0,yp+12*(1-pl),0);R=I;ce=o+[s*1.95,0,0]
            else: o=V(s*5.2*x,yp+3.2*x-11*x*x,2.2*x);R=rot('z',-s*150*x)@rot('x',90*x);ce=o+R@V(s*1.95,0,0)
            if o[1]>-3: L.append(put(placa(s),o,R=R));TX.append((ce+R@V(0,0,.3),'75' if s<0 else 'MIL',min(1,pl*1.3-.3)*(1-rampa(x,.18,.42)),2.0))
            m=M();lathe(m,[(0,.22),(yp+1.4,.18)],'x','wood',(s*3.95,-(yp+2)*(1-pl),0),seg=6);L.append(static(m))
        L.append(burst((0,yp-.6,.6),x,70,'#d8b07a',5,14,.24,.8))
        for i,(a,d,no) in enumerate(((-7.2,3.,'jovem'),(-5.,6.,'moca'),(6.8,3.6,'loiro'),(4.9,6.6,'mulher'),(-9.4,-1.,'bone'),(9.2,-.6,'aba'))): fe=rampa(x,.0,.2);p=pm(vive(no,t,i,head=(-14,0,0)),faz('danca' if i%2 else 'acena',no,t,i),fe);L.append(morador(no,p,'feliz' if fe>.5 else 'curioso',(a,0,d),rumo((a,0,d),(0,0,1)),t,.45,k=i,maos='aberta')[0])
        k=rampa(u,e('duzentas')-.2,e('mil',1)+.1);eye,at=mix(mix((-2.6,5.2,24),(1.6,6.0,20.5),rampa(u,b1,q)),(3.4,17,43),k),mix((0,6.6,0),(0,14.6,0),k);TX_CAM[:]=[eye,at,48];TX.append((V(0,h+4.6+1.6*k,0),f'{int(round(n))} MIL',rampa(x,.05,.25),0))
        return tela(join(*L,motes(t,60,(0,12,0),(26,26,16),4,'#ffb060',.10,2.0,2.6)),eye,at,48,'tarde',[(0,h+1.5,3.,2.6,1.15,.38,8),(0,6,14,.9,.62,.36,12)],t=t,ext=34,cen=(0,11,0),shake=.30*max(0,1-abs(x-.04)/.2)*(x>0),v=.36)
    # a mao de terno volta e tira a caixa da lixeira
    x=u-b2;i0=e('admitiu')-.42;i1=e('admitiu')+.05;i2=e('maiores')-.35;i3=e('maiores')+.25;pg=e('naquela')-.05;L=[lixeira(),sala_chefe(),sombra_chefe(o=(-4.6,-1.2,-3.))]
    rep=mix(V(6.6,13.5,1.5),V(3.0,10.2,2.6),rampa(u,b2,b2+.45));bat=.35*max(0,math.sin((u-b2-.45)*13))*(b2+.45<u<i0-.1);acima=V(.3,13.6,.6);fundo=V(.3,7.0,.6);alto=V(.4,12.6,1.6)
    h=mix(mix(mix(rep+[0,bat,0],acima,rampa(u,i0-.25,i0+.05)),fundo,rampa(u,i0+.05,i1+.1)),alto,rampa(u,i2-.35,i3));tem=u>i1+.1;po_='aberta' if u<i0 else ('aberta','pinca',rampa(u,i1-.1,i1+.1));sg=rampa(u,pg-.1,pg+.55);so=rampa(u,pg+.42,pg+.62)
    if so>0: po_=('pinca','aberta',so)
    L.append(mao_terno(h+[1.0*so,1.3*so,0],t,po_,3.0,rot('z',mix(np.array([38.]),np.array([12.]),rampa(u,i0-.25,i0))[0])@eul(0,-90,0) if False else rot('z',38-26*rampa(u,i0-.25,i0))@rot('y',-60),'pinca',10))
    br=.55+.75*rampa(u,i2,i3);cb=h+[-.15,-1.75,.05];cb=mix(V(.1,2,.6),cb,1.) if tem else V(.2,2.,.6);px=mix(-9.5,-4.6,rampa(u,pg-.35,pg+.25))-3.5*rampa(u,pg+.75,pg+1.3);W0=V(px,4.3,3.0)
    if u>pg-.4:   # e o Donecker pega de volta
        cb=mix(cb,V(px+1.9,4.3+5.6,4.2),rampa(u,pg+.52,pg+.85));alv=cb+[-1.0,-.2,.1];alcan=mix(V(px+.6,9.,5.0),alv,rampa(u,pg-.05,pg+.4))
        q=DN(idle(t,spine=(6,24,0),head=(-4,14-30*rampa(u,pg+.8,pg+1.1),0)),mixe(expr('ironico'),expr('confiante',sorr=1.),rampa(u,pg+.3,pg+.7)),W0,18,t=t,wind=.25,hand=(('L',pt(alcan+[.5,0,.2],W0,18)),('R',pt(alcan+[-.4,-.7,.3],W0,18))),maos='segurar');L.append(q)
    L+=[put(caixa(br,t),cb,-14*math.sin(t*1.4)*(1-sg),1.05,None),faiscas(cb,t,26*rampa(u,i2,i3)+1,1,5,2.4)];ac=rampa(u,i1,i3);F=[luzc(cb+[0,.6,1.8],.45+.65*ac,t,5.),(-.5,15,13,1.15,.88,.62,13),(0,7.5,0,1.0*(1-ac),.42*(1-ac),.14,5)]
    z=x/(D-b2);k=rampa(u,i1+.1,i3+.1);eye=mix(mix((-3.4,11.4,25),(-1.4,11.0,21.5),rampa(u,b2,i1)),(.6,11.6,20.0),k)+V(-1.0,0,1.8)*rampa(u,pg-.3,pg+.3)+V(0,.1,-2.2)*rampa(u,i3-.4,D+.5);at=mix(mix((0,9.6,0),(0,9.4,0),0),(0,10.9,0),k)+V(-1.7,-.3,0)*rampa(u,pg-.3,pg+.3)
    return tela(join(*L),eye,at,46,'sala',F,t=t,ext=20,cen=(0,8,0),expo=1.2)
@unico
def _deitada(): q=caixa(.42,.4);return q[0]@eul(-90,0,0).T,q[1],q[2]
# ---- 12. o contrato
@unico
def papel_():
    m=M();c=srgb('#e9dfc8');w,h=1.5,2.0
    m.quad(V(-w,-h,.02),V(w,-h,.02),V(w,h,.02),V(-w,h,.02),c,'x');m.quad(V(w,-h,-.02),V(-w,-h,-.02),V(-w,h,-.02),V(w,h,-.02),c*.8,'x');t_=srgb('#4a3a34')
    box(m,(0,1.55,.04),(1.5,.20,.02),'x',t_);[box(m,(-.05 if k%3 else -.2,1.05-.30*k,.04),(2.3 if k%3 else 2.0,.08,.02),'x',t_*1.8) for k in range(7)]
    box(m,(-.55,-1.55,.04),(1.3,.06,.02),'x',t_);lathe(m,[(.02,.36),(.08,.30)],'x',srgb('#a8342a'),(.95,-1.45,0),rot('x',90),seg=9);return static(m)
@unico
def saida():
    """porta clara no fundo da sala, por onde ele vai embora"""
    m=M();l=M();o=V(4.6,0,-13.05);box(l,o+[0,5.9,.0],(5.4,11.8,.1),'x',srgb('#ffbe6a'))
    for s in(-1,1): box(m,o+[s*2.95,6,.2],(.6,12.2,.7),'x',srgb('#4a2f24'))
    box(m,o+[0,12.1,.2],(6.6,.7,.8),'x',srgb('#4a2f24'));b=static(l);b[2][:]=1.7;return join(static(m),b)
def chato(q,z,cor='#1c0e0a',e=.001): T=q[0].copy();T[...,2]=z+.004*(T[...,2]-T[...,2].mean());return T,np.tile(srgb(cor),(len(q[2]),1)),np.full(len(q[2]),e)
@unico
def parede_(): 
    m=M();r=don.rng
    for i in range(-9,10): box(m,(i*2.6,12,-6.4),(2.54,26,.6),'x',srgb('#a4704a')*r.uniform(.92,1.06))
    for i in range(-10,11): c=srgb('#5a3b2c')*r.uniform(.78,1.12);[box(m,(i*2.6,-.25,k*3.),(2.52,.5,2.98),'x',c) for k in range(-4,7)]
    box(m,(0,.7,-5.9),(60,1.4,.5),'x',srgb('#4a2f24'));return static(m)
def s_contrato(u,D,t):
    e=em_('contrato');b1=e('fromsoftware')-.30;b2=e('foi')-.02;b3=e('nome')-.42;R0=eul(0,-90,0)
    if u<b3:
        L=[sala_chefe(),saida()];fo=rampa(u,b2,b2+.35);an=max(0,u-b2-.25);vi=rampa(u,b2+.02,b2+.42);of=rampa(u,.05,.75);re=rampa(u,b2+.5,b2+1.1);W0=V(-1.7,0,0) if u<b2+.25 else mix(V(-1.7,0,0),V(4.4,0,-12.),min(1,an/1.5));yw=20+(128)*vi
        nao=rampa(u,e('disse')-.18,e('não')-.10)*(1-rampa(u,b2+.0,b2+.25));wg=math.sin((u-e('não'))*17)*rampa(u,e('não')-.2,e('não'));ol=rampa(u,.35,.8)*(1-rampa(u,b1+.3,b1+.7))
        p=idle(t,head=(4*ol,24*ol-10*nao*wg*.5,-4*nao),spine=(0,0,0)) if an<=0 else walk(t*10,1.);cd=V(-2.05,4.75,.75);hL=mix((1.0,4.0,.8),(.95,6.5,2.5),nao)+V(.42*wg,0,0)*nao;hx=(('R',(-2.0,3.75,1.35)),) if nao<.02 else (('R',(-2.0,3.75,1.35)),('L',tuple(hL)))
        f=mixe(mixe(expr('curioso'),expr('triste',pal=.42,angL=-.2,angR=-.2),rampa(u,e('decepcionada')-.3,e('decepcionada'))),expr('ironico',sorr=.7),nao) if an<=0 else expr('confiante');q=posed(p,f,W0,yw,t=t,wind=.15+.3*(an>0),hand=hx,maos={'R':'reta','L':('solta','um',nao)},pulso={'L':((.30*wg,1,.05),(0,0,1))} if nao>.3 else None,fala=nao<.2 and an<=0);A,b=q[3]['spine'];bp=lambda P:A@V(*P)+b
        L+=[q[:3],(lambda c_:(c_[0]@(A@rot('y',-24)@rot('z',7)).T+bp(cd),c_[1],c_[2]))(caixa(1.2,t)),faiscas(bp(cd),t,22,1,4,2)]
        ca=rampa(u,b2+.55,b2+1.0);pa=mix(V(7.5,6.9,3.4),V(2.75,6.5,3.0),of)+V(1.0,-.5,0)*nao+V(.6,-1.6,0)*re+V(0,.10*math.sin(t*2),0);sw=5*math.sin(t*2.4);pc=pa+[-1.25,.2,0] if ca<=0 else pa+[-1.25-.5*ca,.2-7*ca*ca,.3*ca];L.append(put(papel_(),pc,-14+60*ca,.95,rot('y',-14)@rot('z',4+sw+30*ca)@rot('x',-50*ca)));L.append(mao_terno(pa+[.12,.2,.05],t,('pinca','solta',min(1,ca*3)),2.3,rot('z',-90+14-40*re)@rot('y',90),'pinca',9))
        F=[luzc(bp(cd)+[-.3,.6,1.8],.75,t,4.4),(0,11,11,1.25,.95,.66,11),(4.6,7,-10,1.5,1.0,.5,7)]
        if u<b1: z=u/b1;eye,at=mix((.4,8.0,18.4),(-.1,7.6,16.8),sm(z)),mix((.35,6.6,0),(.15,6.7,0),z);fv=46
        elif u<b2: z=(u-b1)/(b2-b1);eye,at=mix((-.8,7.6,13.6),(-.5,7.7,12.2),sm(z)),mix((-1.15,7.2,0),(-1.05,7.3,0),z);fv=44
        else: z=(u-b2)/(b3-b2);eye,at=mix((-2.8,8.2,18.4),(-1.6,7.8,15.6),sm(z)),mix((-.4,6.4,-2),(1.8,6.2,-8),sm(z));fv=46
        return tela(join(*L),eye,at,fv,'sala',F,luz=[([V(1.9,0,-13),V(7.3,0,-13),V(7.3,11.8,-13),V(1.9,11.8,-13)],(1,.74,.4),.22,50)],t=t,ext=20,cen=(0,6,-3),expo=1.2)
    x=u-b3;m0=e('nova')-.1;k=rampa(u,m0,m0+.75);dk=e('dark')-.05;bn=rampa(u,dk,dk+.35);zp=-6.02;c=V(-.15,5.3,2.6);W0=V(-4.5+.7*rampa(x,0,.5),0,1.2);L0=V(-2.6,4.2,11.5)
    q=DN(idle(t,head=(-2,14*k,0),spine=(4,0,0)),mixe(expr('sereno'),expr('confiante'),k),W0,64,t=t,wind=.15,hand=(('R',pt(c+[-.6,-1.1,.5],W0,64)),('L',pt(c+[-.6,-1.1,-.5],W0,64))),maos='segurar');cx=put(caixa(1.25,t),c,24+8*math.sin(t*1.6));L=[parede_(),q,cx,faiscas(c,t,26,1,5,2.4)]
    pr=lambda P:L0+(V(*P)-L0)*((zp-L0[2])/(P[2]-L0[2]));o=pr(c);H_=3.6
    L.append(sombra(q,L0,(0,0,1),zp-.02,'#3a2016'))
    s=sombra(cx,L0,(0,0,1),zp,'#1c0e0a');ba=o[1]-3.4
    if k<1: T=s[0].copy();T[...,1]=ba+(T[...,1]-ba)*(1-k)**1.4;T[...,0]=o[0]+(T[...,0]-o[0])*(1+.5*k);L.append((T,s[1],s[2]))
    if k>0:
        fl=fogueira(t,1.,(0,0,0),54,2);sc=1.62;cor=mix(srgb('#1c0e0a'),srgb('#ff7a1e'),bn);T=chato(fl,0);T=(T[0]*[sc*(.6+.4*k),sc*1.15*k,1]+V(o[0],ba,zp+.02),np.tile(cor,(len(T[2]),1)),np.full(len(T[2]),.001 if bn<.05 else 1.9*bn));L.append(T)
        es=chato(put(espadao(),(0,4.2,0),s=.80,R=eul(0,90 if False else 0,186)),0);L.append((es[0]*[1.15,1.12,1]+V(o[0]+2.7,ba+.2-6.2*(1-rampa(u,m0+.25,m0+.95)),zp+.03),es[1],es[2]) if rampa(u,m0+.25,m0+.95)>.02 else None)
        L.append((lambda b_:(b_[0]*[1,1,.01]+V(0,0,zp+.02),b_[1]*0+srgb('#1c0e0a'),b_[2]*0+.001))((lambda:(lambda m:(rock(m,(o[0]-1.6,ba,0),1.0),rock(m,(o[0]+1.3,ba,0),1.1),rock(m,(o[0],ba-.1,0),1.4),static(m))[-1])(M()))()))
    F=[(-1.6,6.5,8.5,2.0,1.35,.72,9),luzc(c+[.3,.5,1.5],.7,t,4.2),(o[0],o[1],zp+2.6,3.2*bn,1.35*bn,.42*bn,8)]
    if bn>0: L.append(motes(t,int(60*bn),(o[0],o[1]+2,zp+1.5),(9,12,2),6,'#ffa040',.09,3.0,2.8))
    z=x/(D-b3);return tela(join(*L),mix((-1.6,7.0,19.0),(.3,7.4,17.6),sm(z)),mix((-.6,6.8,-3),(.7,7.4,-5),sm(z)),46,'sala',F,t=t,ext=16,cen=(0,6,-2),expo=1.15)
# ---- 13 e 14. cenas prontas, com a caixa junto
def _com_caido(s,q,F):
    u,D,t=s.u,s.D,s.t;c=D*.42;x=max(0,u-c)/(D-c)*3;f=x%1;pu=max(0,1-abs(f-.35)/.2) if u>c else 0;ch=rampa(u,em('caido','chão')-.5,D);b=.55+.6*pu+.7*ch;o=V(.8,.95,5.6);return join(q,put(caixa(b,t),o,R=eul(-62,-22,0)),faiscas(o,t,18+20*ch,b,4,2)),[*F,luzc(o+[0,1.2,1.2],.8*b,t,4.6)]
def _cam_ninguem(s,n,*a,**k):
    e=lambda p:em('ninguem-olhando',p);z=s.u/s.D
    if s.u<e('ninguém')-.15: k=sm(s.u/(e('ninguém')-.15));s.giro,s.perto,s.alto=-20+16*k,.60+.16*k,(3.4-1.2*k,2.6-.8*k)
    elif s.u<e('dá')-.25: k=(s.u-e('ninguém'))/2.;s.giro,s.perto,s.alto=16-16*z,.84+.05*k,(2.3,2.2)
    else: s.giro,s.perto,s.alto=-12+10*z,.86,(1.5,1.4)
def _com_ninguem(s,q,F):
    """quem desistiu vai embora no escuro; a caixa fica encostada na pedra, ao lado do fogo"""
    u,D,t=s.u,s.D,s.t;L=[];g=rampa(u,D*.5,D*.9)
    for i,(n,X,Z,a,v) in enumerate((('aba',1.6,-6.5,-172,2.1),('mulher',5.6,-5.,160,2.3),('bone',-3.5,-8.5,-158,1.9),('jovem',3.8,-10.,150,2.2))):
        o=V(X,0,Z)+V(math.sin(math.radians(a)),0,math.cos(math.radians(a)))*v*(u+.6);d=rampa(u,2.2+.4*i,4.6)
        if d<1: L.append(tint(morador(n,walk(t*7.5+i,.85,spine=(8,0,0),head=(12,0,0)),'triste',o,a,t,k=i)[0],'#0b090c',.9*d))
    o=V(4.7,1.45,-.4);gf=sm((u-D*.52)/(D*.36));L.append(put(fogueira(t,1.,(0,-.55,0),64,5),(2.9,.3,2.2),0,.30+.72*gf) if gf>.02 else None);return join(q,*[x for x in L if x is not None],put(caixa(.45+.9*g,t),o,R=eul(-14,-34,0)),faiscas(o,t,14+22*g,1,4,1.8)),[*F,luzc(o+[-.4,.6,1.5],.35+.6*g,t,4),(2.2,5.5,5.,.85*(1-g),.52*(1-g),.27*(1-g),7),(3.,9.,-3.,.42*(1-g),.46*(1-g),.62*(1-g),9)]
# ---- 15. qual jogo voce quase largou?
def s_quase_largou(u,D,t):
    e=em_('quase-largou');b1=D-.62;ar=[(e('você')-.05,.80,3.4),(e('largou')-.10,.95,4.2),(e('aqui')+.06,9,0)]
    if u<b1:
        W0=V(0,4.55,3.5);L=[lixeira(),sala_chefe(),sombra_chefe(o=(-4.2,-1.2,-3.))];ap=rampa(u,e('escreve')-.05,e('escreve')+.20);x3=u-ar[2][0];mo=V(-2.75,5.0,2.0);o=mo+[0,1.55,0];gi=0;al=0
        for a,d,h in ar[:2]:
            v=(u-a)/d
            if 0<v<1: o=mo+[0,1.55+4*h*v*(1-v),0];gi=360*v;al=math.sin(math.pi*v)
            o=o-[0,.35*max(0,1-abs(u-a+.02)/.14)+.3*max(0,1-abs(u-a-d)/.12),0]
        fg=0
        if x3>0: o=mo+[1.3*x3,1.55+13.5*x3-10.*x3*x3,-3.4*x3];gi=300*x3;al=1;fg=rampa(x3,.12,.3)
        o=o-[0,.35*max(0,1-abs(x3+.05)/.14),0];sw=lambda k:26*math.sin(t*4.2+k);p=sitp(t,bob=0,spine=(4-9*fg,0,0),head=(6-26*al*(.6+.4*fg)+10*ap*(1-fg),(-16*al if fg<.1 else 10*fg),0),shinL=(62+sw(0),0,0),shinR=(62+sw(math.pi),0,0),thighL=(-80+.1*sw(0),0,9),thighR=(-80+.1*sw(math.pi),0,-9))
        aL=mix(mix((1.5,4.2,.7),(2.0,4.9,2.3),ap),(1.9,8.6,1.0),fg);aR=mix(o-[0,1.55,0] if x3<0 and al<.05 else mo,(-1.5,8.9,.9),fg);q=DN(p,mixe(VOZ['expr'],expr('surpreso'),fg),W0,0,t=t,wind=.18,hand=(('R',tuple(aR)),('L',tuple(aL))),maos={'R':('segurar','aberta',max(al,fg)),'L':('solta','apontar',ap) if fg<.3 else 'aberta'},pulso={'R':((0,.35,1),(0,1,-.2)) if fg<.3 else ((0,1,.1),(0,0,1)),**({'L':((0,-1,.15),(0,0,-1))} if ap>.4 and fg<.3 else {})})
        cb=W0+o;L+=[q,put(caixa(1.2,t),cb,R=eul(gi*.5,gi,0)@eul(-10,0,0)),faiscas(cb,t,26,1,5,2.2)];F=[luzc(cb+[.3,.4,1.6],.85,t,4.6),(0,18,16,1.5,1.12,.76,13),(-5,9,10,.45,.32,.24,10)]
        z=u/b1;k=rampa(x3,.02,.4);return tela(join(*L),mix(mix((-3.2,12.2,25.),(2.2,12.6,21.5),sm(z)),(1.2,14.2,22.5),k),mix(mix((0,10.4,2),(0,10.9,2),z),(0,13.0,2),k),46,'sala',F,t=t,ext=20,cen=(0,9,0),expo=1.2)
    # de dentro da lixeira: termina no primeiro quadro do gancho
    tt=u-D;x=min(1,(u-b1)/(D-b1-.045));o1,R1,_=queda_caixa(0);k=1-(1-x)**2.0;o=mix(V(.9,16.5,-1.2),o1,k);R=eul(*(V(150,-120,60)*(1-k)))@R1;L=[lixeira(),teto(),put(caixa(1.,tt),o,R=R),faiscas(o+[0,.5,0],tt,22,1,5,2.4)];h=rampa(x,.05,.7);W0=V(.2,5.6-1.0*(1-h),-5.6);L.append(DN(idle(t,spine=(34,0,0),head=(26,0,0)),'surpreso',W0,0,t=t,wind=.2,hand=(('R',(-1.3,7.0,2.6)),('L',(1.3,7.0,2.6))),maos='aberta'))
    F=[(-3,20,5,2.2,1.7,1.15,14),luzc(o+[0,1.6,0],.9,tt,4.5),(0,.4,1.5,.10,.10,.14,3),(*(W0+V(0,4.2,4.2)),1.1*(1-rampa(x,.3,.6)),.62*(1-rampa(x,.3,.6)),.3*(1-rampa(x,.3,.6)),5)];return tela(join(*L),EYE0,AT0,60,'sala',F,t=tt,ext=12,cen=(0,5,0),shake=.02)
SC={'lixeira':s_lixeira,'duas-horas':s_duas_horas,'escritorio':s_escritorio,'ico':s_ico,'portinha':s_portinha,'porao':s_porao,'contramao':s_contramao,'jeito':usa('contador',com=_com_jeito),'palco':s_palco,
 'boca':s_boca,'oceano':s_oceano,'contrato':s_contrato,'caido':usa('maldicao',com=_com_caido,perto=1.08),'ninguem-olhando':usa('motivo',ator=_cam_ninguem,com=_com_ninguem),'quase-largou':s_quase_largou}
EMO={'lixeira':'serio','duas-horas':'ironico ironico confiante serio','escritorio':'curioso vazio serio','ico':'curioso feliz triste','portinha':'curioso serio confiante confiante','porao':'curioso serio','contramao':'serio confiante confiante confiante','palco':'feliz triste triste','contrato':'ironico triste sereno',
 'caido':'sereno sereno','ninguem-olhando':'sereno serio serio confiante sereno feliz','quase-largou':'curioso curioso feliz'}
def bate(im,txt,cy,s,x,c=(251,243,230),al=1.,dur=.13,e0=.55):
    """palavra que bate na tela: entra maior e assenta. x = segundos desde a entrada"""
    if x<0 or al<.01: return im
    m=mascara(txt,cy,s);al=al*min(1,x/.05+.3);return zoom(lambda q:pinta(pinta(q,m[1],(10,6,4),.9*al),m[0],c,al),im,1+e0*max(0,1-x/dur)**2+.012*x,cy)
def nome_em(im,P,txt,s,al,c=(255,206,116),bo=(12,5,3)):
    """texto preso a um ponto da cena"""
    if al<.01: return im
    x,y=proj(*TX_CAM,P)[0];f=CZ(s);k=W/1080;lay=Image.new('RGBA',(W,H),(0,0,0,0));w=f.getlength(txt)/2+16*k;x=min(max(x,w),W-w);y=max(y,150*k);ImageDraw.Draw(lay).text((x,y),txt,font=f,fill=(*c,int(255*al)),anchor='mm',stroke_width=max(1,int(5*k)),stroke_fill=(*bo,int(235*al)));b=Image.fromarray(np.clip(im,0,255).astype(np.uint8)).convert('RGBA');b.alpha_composite(lay);return np.asarray(b.convert('RGB'),np.float32)
def titulos(a,name,u,D,t):
    if name not in SC or name in('caido','ninguem-olhando'): return a
    im=a.astype(np.float32);e=em_(name)
    if name=='lixeira':
        if 1.45<u<3.95: k=rampa(u,2.95,3.85);im=bate(im,'LIXO',430,345,u-1.45,dur=.15,e0=1.1) if k<=0 else queima(im,'LIXO',430,345*(1+.012*1.5),t,k)
        x=u-e('lixo')
        if x>-.03: im=zoom(lambda q:brasa_txt(q,'LIXO',330,330,t,min(1,.5+x/.12),max(0,1-x/.35)),im,1+.4*max(0,1-(x+.03)/.14)**2,330)
    if name=='duas-horas':
        x=u-e("demons")+.05;b2=e('sem')-.35
        if x>0 and u<b2: im=brasa_txt(brasa_txt(im,"DEMON'S",190,176,t,min(1,x/.3),max(0,1-x/.5)),'SOULS',356,176,t,min(1,max(0,x-.3)/.3),max(0,1-abs(x-.45)/.4))
        if u>=b2:
            for P,n,al,s in TX: im=nome_em(im,P,n,74,al)
    if name=='portinha':
        x,y,z=u-e('fromsoftware')+.04,u-e('oitenta')+.05,u-e('hidetaka')+.06
        if u<e('com')-.12: im=bate(im,'FROMSOFTWARE',215,100,x,(255,214,140))
        elif y>0 and u<e('ele')-.16: im=bate(im,'-80%',225,290,y,(255,196,96),e0=.8)
        if z>0: im=brasa_txt(brasa_txt(im,'HIDETAKA',215,172,t,min(1,z/.25),max(0,1-z/.5)),'MIYAZAKI',385,172,t,min(1,max(0,u-e('miyazaki')+.06)/.25),max(0,1-abs(u-e('miyazaki')-.1)/.4))
    if name=='jeito':
        n=9;f=D*.80;i=int(min(.9999,(u/f)**.8)*n) if u<f else 9;v=(1,3,5,8,10,13,15,18,20,20)[i];x=u-f*((i+.18)/n)**1.25 if i<9 else u-f
        if x>-.05: im=bate(bate(im,str(v),300,360,x+.05,(255,214,140) if i<8 else (255,150,70),e0=.7),'MORTE' if v==1 else 'MORTES',500,96,x+.05,e0=.3)
    if name=='boca':
        x=u-e('trinta')+.05;im=bate(im,'37 MIL',250,250,x,(255,214,140),1-rampa(u,e('semana')+.1,e('semana')+.4))
    if name=='oceano':
        eye,at,fv=TX_CAM or (0,0,1)
        for P,n,al,s in TX:
            d=np.array(P)-eye;k=H/2/math.tan(math.radians(fv)/2)/np.linalg.norm(d)*1080/W;im=nome_em(im,P,n,86 if s==1 else 1.62*k if s else 190,al,(40,20,12) if s==2 else (255,206,116),(250,226,176) if s==2 else (12,5,3))
    if name=='contrato':
        x=u-e('dark')+.05
        if x>0: im=brasa_txt(brasa_txt(im,'DARK',215,230,t,min(1,x/.25),max(0,1-x/.5)),'SOULS',430,230,t,min(1,max(0,u-e('souls')+.05)/.2),max(0,1-abs(u-e('souls')-.1)/.4))
    return np.clip(im,0,255).astype(np.uint8)
CORTE=.30
_E=lambda c:(lambda p,n=0,fim=False:em(c,p,n,fim))
def _ev(c,f): return lambda d:f(_E(c),d)
EV={c:_ev(c,f) for c,f in {
 'lixeira':lambda e,d:[('3d/vento',0,.30,1.4),('whoosh',.62,.45),('3d/lata',1.42,1.15),('impact',1.44,.8),('3d/lata_treme',2.93,.75),('3d/sobe',3.02,.85),('3d/toc',4.13,.6)]+[('3d/toc',4.27+.13*i,.42) for i in range(4)]+[('3d/toc',e('lixo')-.74+.13*i,.36) for i in range(4)]+[('3d/explode',e('lixo')-.05,.55)],
 'duas-horas':lambda e,d:[('3d/tique',0,.55,3.95)]+[('3d/toc',x,.75) for x in(.55,2.,3.45)]+[('3d/sobe',e('esse')-.2,.45),('3d/cura',e('demons')-.05,.22)]+[('3d/sobe',e(w)-.12,.55,1.2) for w in('dark','bloodborne','elden')]+[('3d/apaga',e('talvez')+.10*i,.40) for i in range(3)],
 'escritorio':lambda e,d:[('3d/carimbo',(i+.32)*PASSO-.02,(.80 if i<3 else .50) if i<7 else .32) for i in range(10) if (i+.32)*PASSO<d]+[('3d/moeda_cai',e('ganhava')+.1,.50)],
 'ico':lambda e,d:[('3d/carimbo',(i+.32)*PASSO,.22) for i in range(2)]+[('whoosh',.28,.35),('3d/liga',e('jogo')-.12,.42),('3d/cura',e('isso')-.25,.34),('3d/batida',e('contratar')+.10,1.0),('3d/batida',e('vinte')+.12,1.0),('3d/batida',e('sem')+.40,1.1)],
 'portinha':lambda e,d:[('3d/porta',e('pequena')-.15,.34),('impact',e('fromsoftware')-.02,.28),('3d/moedas',e('oitenta')-.05,.62,1.3),('impact',e('oitenta')-.03,.45),('whoosh',e('foi')-.12,.55),('3d/cura',e('hidetaka')-.05,.32)],
 'porao':lambda e,d:[('3d/vento',0,.30,3.2),('3d/corrente',.25,.24),('3d/blocos',e('problemas')+.10,.95),('3d/blocos',e('mostrar')+.06,1.05),('3d/duvida',e('todo')-.1,.20),('3d/batida',e('todo')+.90,.85),('3d/porta',e('todo')+1.22,.30,.7)],
 'contramao':lambda e,d:[('3d/corrida',0,.85,2.5),('3d/turba',0,.24,2.3),('whoosh',e('porque')+.15,.32),('3d/corrente',e('se')-.05,.45),('3d/sopro',e('fracasso')-.02,.85),('3d/sobe',e('fracasso')+.42,.55),('3d/coracao',e('eu',1)-.1,.40)],
 'jeito':lambda e,d:[('impact',d*.8*((i+.18)/9)**1.25,.60) for i in range(9)]+[('whoosh',e('castiga')-.32,.45),('3d/lata',e('castiga'),.55),('impact',e('castiga')+.01,.95)],
 'palco':lambda e,d:[('whoosh',.05,.45),('3d/feira',0,.22,1.6),('3d/grilos',e('péssima')-.10,.38),('3d/lata',e('lixo')-.03,1.15),('impact',e('lixo')-.02,.8),('whoosh',e('decidiu')+.0,.32),('3d/corrente',e('decidiu')+.15,.26,.9),('3d/lata',e('não')+.0,.85),('impact',e('não')+.01,.6)],
 'boca':lambda e,d:[('3d/vento',0,.16,2.5),('impact',e('trinta')-.04,.35),('3d/sineta',e('cópias')+.32,.45),('ember-pop',e('contava')-.10,.9),('ember-pop',e('contava')+.32,.9),('3d/sobe',e('outro')-.12,.50),('3d/toc',e('matou')-.05,.4),('ember-pop',e('vezes')+.02,.8),('3d/feira',e('você')-.1,.40,1.5),('whoosh',e('jogar')-.15,.45)],
 'oceano':lambda e,d:[('3d/corrente',.08,.35,.8),('whoosh',.50,.45),('3d/sobe',.66,.55),('3d/explode',e('estados')+.02,.38),('impact',e('setenta')-.05,.42),('3d/pilha',e('mil')-1.15,.50),('3d/racha',e('vendeu')-.12,.80),('impact',e('vendeu')-.10,.75),('3d/pilha',e('mil',1)-1.9,.55),('riser',e('mil',1)-1.35,.30),('impact',e('mil',1)-.02,.55)]+[('3d/toc',e('chefe')+.12+.48*i,.30) for i in range(3)]+[('3d/lata_treme',e('admitiu')+.0,.22,.5),('3d/cura',e('maiores')-.20,.26),('whoosh',e('naquela')+.40,.55)],
 'contrato':lambda e,d:[('parchment',.10,.75),('impact',e('não')-.02,.35),('parchment',e('outra')-.55,.5),('3d/sobe',e('nova')-.05,.40),('3d/explode',e('dark')-.06,.55),('blade',e('souls')-.05,.45)],
 'caido':lambda e,d:[('impact',d*.42+d*.58/3*(i+.32),.55) for i in range(3)]+[('3d/coracao',d-.75,.5)],
 'ninguem-olhando':lambda e,d:[('3d/vento',0,.32,5.),('ember-pop',d*.55,1),('3d/sobe',d*.56,.34)],
 'quase-largou':lambda e,d:[('whoosh',e('você')-.08,.28),('3d/toc',e('você')+.75,.5),('whoosh',e('largou')-.13,.28),('3d/toc',e('largou')+.85,.5),('whoosh',e('aqui')+.04,.50),('riser',d-1.05,.34),('3d/duvida',e('embaixo')+.05,.22)]}.items()}
def curvas(S,tot):
    """a trilha some na pancada do gancho, nas portas na cara, na plateia muda e antes de DARK SOULS; o piano entra em caido"""
    a=lambda c,*k:S[c][0]+em(c,*k);f=lambda c:S[c][0];z=lambda c:sum(S[c]);tr=[(0,.42),(1.30,.46),(1.42,.04),(2.9,.10),(3.6,.42)]
    def cala(x,y,v=.5,b=.05,q=.45): tr.extend([(x-q,v),(x,b),(y,b),(y+.6,v)])
    tr+=[(a('duas-horas','demons'),.54),(a('duas-horas','talvez')-.1,.54),(a('duas-horas','existissem')+.2,.12),(f('escritorio')+.6,.36),(a('ico','isso')-.3,.38),(a('ico','isso')+.4,.62)];cala(a('ico','contratar')+.05,z('ico')-.2,.60,.08)
    tr+=[(f('portinha')+1.4,.50),(z('portinha'),.60),(f('porao')+.5,.34),(z('porao'),.34),(a('contramao','fracasso')-.1,.40),(a('contramao','fracasso')+.6,.56),(z('contramao'),.62),(z('jeito')-.3,.66)];cala(a('palco','reação')+.1,a('palco','lixo')+.5,.50,.07)
    tr+=[(f('boca')+.3,.40),(a('boca','contava'),.50),(z('boca'),.62),(a('oceano','vendeu')-.2,.52),(a('oceano','mil',1),.68),(a('oceano','chefe')-.1,.46),(a('oceano','maiores'),.46),(z('oceano'),.52),(a('contrato','não')-.1,.46)];cala(a('contrato','história')-.05,a('contrato','dark')-.08,.46,.08,.3)
    tr+=[(a('contrato','dark')+.05,.66),(z('contrato')-.1,.60),(f('caido')+.35,.06),(a('ninguem-olhando','fazer'),.06),(a('ninguem-olhando','você')-1.2,.46),(f('quase-largou')+.3,.50),(tot-.9,.50),(tot-.05,.42)]
    fo=[(0,.0),(2.9,.0),(3.5,.70),(z('lixeira')-.2,.60),(z('lixeira')+.2,.0),(f('ninguem-olhando')-.1,.0),(f('ninguem-olhando')+.5,.28),(a('ninguem-olhando','fazer')-.5,.35),(a('ninguem-olhando','jeito'),.85),(z('ninguem-olhando')-.2,.75),(z('ninguem-olhando')+.2,.0),(tot,.0)]
    return sorted(tr,key=lambda p:p[0]),fo,[(f('caido')+.15,a('ninguem-olhando','jeito')+.8,.42)],.03
DESC={'lixeira':'Uma caixa preta com brasa dentro cai numa lixeira, vista do fundo. A palavra LIXO bate e queima, a lixeira pega fogo e o Donecker agarra a borda e aparece.','duas-horas':'Televisão com um bonequinho preso na primeira porta e um relógio dando duas voltas. Depois ele mostra a caixa, e a brasa acende três fogueiras com nomes.','escritorio':'Escritório cinza sem fim, todos carimbando juntos. Só o chapéu do Donecker tem cor.',
 'ico':'Um amigo empurra um controle pela mesa, a cor se espalha pelo escritório, e três portas batem na cara dele.','portinha':'Portinha acesa no fim do corredor, pilhas de moedas indo embora, ele joga a gravata fora e entra.','porao':'Caixa coberta de teias e correntes num porão. Gente aponta e desiste na porta. Um castelo de blocos desaba duas vezes.','contramao':'Todos correm para fora e ele vem ao contrário, tira as teias, sopra a poeira e a brasa acende.',
 'palco':'Cortina abre, ele mostra a caixa, a plateia boceja e vai embora, uma lixeira cai ao lado dele, e uma gaiola prende a caixa em cima do Japão.','boca':'Loja à noite, alguém leva a caixa da vitrine, um conta para outro, as luzinhas tomam a cidade e um jogador empurra a caixa para a câmera.','oceano':'Uma linha de fogo atravessa o mapa até os Estados Unidos, uma torre de caixas quebra a placa da meta, e a mão de terno tira a caixa da lixeira.',
 'contrato':'Uma mão de terno oferece um contrato, ele diz não com o dedo e vai embora. Na parede, a sombra da caixa vira uma fogueira com uma espada.','quase-largou':'Sentado na borda da lixeira, joga a caixa para cima, e na última vez ela cai lá dentro: emenda no gancho.'}
MOMENTO={
 'lixeira':dict(lixo='ele surge de dentro da lixeira e o texto volta em brasa'),
 'duas-horas':dict(começo='o relógio termina a segunda volta',esse='corte: ele mostra a caixa',demons='entra o texto grande',sem='corte: a caixa se abre diante de três fogueiras apagadas',dark='primeira fogueira e nome',bloodborne='segunda',elden='terceira',talvez='os três fogos começam a sumir',nem='a câmera chega perto da caixa',existissem='tudo escuro, só a caixa acesa'),
 'escritorio':dict(ganhava='moedas caem na mesa',nunca='ele para de carimbar e olha para o lado'),
 'ico':dict(jogo='corte: a ponte dentro da tela',pensou='corte: o rosto dele, em cinza',isso='a cor começa a se espalhar',fazer='tudo colorido',mas='corte: primeira porta',contratar='a primeira porta bate',vinte='a segunda porta bate',sem='a terceira porta bate'),
 'portinha':dict(pequena='a portinha começa a abrir',topou='porta aberta',fromsoftware='entra o nome',com='corte: as pilhas de moedas',oitenta='as pilhas vão embora e entra o texto',menor='sobram duas',ele='corte: ele olha para a porta',foi='joga a gravata fora',nome='corte: ele anda até a porta',hidetaka='primeiro nome em brasa',miyazaki='segundo nome em brasa'),
 'porao':dict(fantasia='corte: o castelo de blocos',problemas='o castelo desaba',mostrar='desaba de novo, depois de remontado',todo='corte: três pessoas na porta, que se fecha'),
 'contramao':dict(porque='corte: ele tira as teias',se='as correntes caem',fracasso='corte: ele sopra a caixa',então='corte: rosto iluminado por baixo',jeito='o sorriso se abre'),
 'palco':dict(reação='corte: a plateia',péssima='só o som: grilos',depois='corte: de volta ao palco',lixo='a lixeira cai ao lado dele',decidiu='corte: o mapa e a gaiola',não='a gaiola prende a caixa'),
 'boca':dict(trinta='entra o texto',cópias='alguém pega a caixa',semana='o texto some',só='corte: a conversa na rua',contava='a luz passa para outra pessoa',outro='corte: a cidade vista de cima',cara='corte: os dois jogadores',matou='passa a mão no pescoço',vinte='abre os braços',vezes='o amigo também acende',você='corte: ele mostra a caixa para a câmera',jogar='a caixa chega bem perto'),
 'oceano':dict(estados='o fogo chega ao outro lado',esperava='corte: a placa desce',setenta='a placa encaixa',mil='a torre chega perto da placa',vendeu='a placa quebra',duzentas='a câmera sobe',mil_1='a torre termina',chefe='corte: a mão de terno e a lixeira',admitiu='a mão entra na lixeira',maiores='a mão sai com a caixa',naquela='o Donecker chega e pega a caixa'),
 'contrato':dict(fromsoftware='corte: mais perto dele',decepcionada='rosto triste',disse='levanta o dedo',não='o dedo balança',foi='ele dá as costas e vai embora',outra='só o som: papel caindo',nome='corte: a sombra na parede',nova='a sombra vira fogueira e espada',história='só o som: a trilha some',dark='a sombra pega fogo e entra o texto',souls='segunda palavra'),
 'quase-largou':dict(você='joga a caixa a primeira vez',largou='joga a segunda vez',escreve='aponta para baixo',aqui='a caixa escapa',embaixo='só o som')}
