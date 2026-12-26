"""Objetos e gente de cena que servem para qualquer video: a caixa de jogo com brasa, lixeira, mao de terno, gravata, escritorio cheio, controle, gaiola,
castelo de blocos, contrato e outros. Desenho original, sem marca nenhuma. Fotos em catalogo.png."""
import pecas
from povo import *;from lugares import *;from bichos import elipsoide
# ---- a caixa de jogo: 2.1 x 2.9 x .42, lisa, com uma brasa dentro
def pt(w,move=(0,0,0),yaw=0): return tuple(rot('y',-yaw)@(np.array(w,float)-np.array(move,float)))   # ponto do mundo no espaco do peito (corpo sem inclinar)
def girar(q,R,pv=(0,0,0)): return xf(q,R,(0,0,0),pv)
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
# ---- lixeira de metal e papeis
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
@unico
def papel_():
    """contrato: folha de 3 x 4 com linhas e um selo vermelho, frente para +z"""
    m=M();c=srgb('#e9dfc8');w,h=1.5,2.0
    m.quad(V(-w,-h,.02),V(w,-h,.02),V(w,h,.02),V(-w,h,.02),c,'x');m.quad(V(w,-h,-.02),V(-w,-h,-.02),V(-w,h,-.02),V(w,h,-.02),c*.8,'x');t_=srgb('#4a3a34')
    box(m,(0,1.55,.04),(1.5,.20,.02),'x',t_);[box(m,(-.05 if k%3 else -.2,1.05-.30*k,.04),(2.3 if k%3 else 2.0,.08,.02),'x',t_*1.8) for k in range(7)]
    box(m,(-.55,-1.55,.04),(1.3,.06,.02),'x',t_);lathe(m,[(.02,.36),(.08,.30)],'x',srgb('#a8342a'),(.95,-1.45,0),rot('x',90),seg=9);return static(m)
# ---- gente que nao e retratada aparece por partes: a mao de terno e a sombra da poltrona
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
def sombra_chefe(L=(2.5,4.2,17),o=(-3.6,-1.2,-3.),giro=26,s=.95): return sombra(put(poltrona(),o,giro,s),L,(0,0,1),-13.1,'#120a08')
def gravata(q3,t=0,cor='#46536b',solta=0):
    """gravata por cima da armadura, presa ao peito. q3: o que posed() devolve. solta: 0..1 afrouxa e entorta"""
    A,b=q3[3]['spine'];m=M();c=srgb(cor);sw=.05*math.sin(t*2.3)+.16*solta;dy=-.34*solta;f=lambda x,y,z:V(x+sw*max(0,6.3-y)*.6+.10*solta,y+dy*(y>6),z)
    P=[(6.62,.20,1.10),(6.28,.13,1.24)];m.quad(f(-.21,6.62,1.10),f(.21,6.62,1.10),f(.13,6.27,1.27),f(-.13,6.27,1.27),c*1.35,'x',v=.03);m.quad(f(-.21,6.62,1.10),f(-.13,6.27,1.27),f(-.13,6.27,1.02),f(-.21,6.62,.95),c*.7,'x');m.quad(f(.21,6.62,1.10),f(.13,6.27,1.27),f(.13,6.27,1.02),f(.21,6.62,.95),c*.7,'x')
    L=[(6.27,.12,1.24),(5.7,.20,1.30),(5.1,.27,1.26),(4.72,.29,1.18)]
    for i in range(3): (y0,w0,z0),(y1,w1,z1)=L[i],L[i+1];m.quad(f(-w0,y0,z0),f(0,y0,z0+.07),f(0,y1,z1+.07),f(-w1,y1,z1),c,'x',v=.02);m.quad(f(0,y0,z0+.07),f(w0,y0,z0),f(w1,y1,z1),f(0,y1,z1+.07),c*1.18,'x',v=.02)
    y,w,z=L[3];m.tri(f(-w,y,z),f(0,y,z+.07),f(0,y-.36,z),c,'x');m.tri(f(0,y,z+.07),f(w,y,z),f(0,y-.36,z),c*1.18,'x')
    T,C,E=static(m);return T@A.T+b,C,E
def jogada(x,de,t,cor='#46536b'):
    """a gravata voando na direcao da camera, girando. x = segundos"""
    m=M();c=srgb(cor);n=6
    for i in range(n): y=lambda k:1.2-2.4*k/n;w=lambda k:.10+.18*k/n;b=lambda k:.38*math.sin(k*1.3+x*13);m.quad(V(-w(i),y(i),b(i)),V(w(i),y(i),b(i)),V(w(i+1),y(i+1),b(i+1)),V(-w(i+1),y(i+1),b(i+1)),c*(1.+.15*(i%2)),'x')
    return put(static(m),V(*de)+V(-.5*x,5.0*x-8*x*x,8.*x),R=eul(300*x,200*x,240*x),s=1.15)
def cinzento(q,k,quente=None,chapeu=True):
    """tira a cor da malha do Donecker, menos do chapeu. k 0..1"""
    if k<=0: return q
    g=(q[1]@V(.35,.5,.15))[:,None];C=q[1]*(1-k)+(g*srgb('#d9dbe2')*1.15)*k
    if chapeu: J_=don._c['b'][2]=='hat';n=len(J_);C[:n][J_]=q[1][:n][J_]
    return q[0],C,q[2]
def gris(q,k=1.,c='#d6d9e0'):
    """leva a malha para cinza, sem apagar o claro e o escuro"""
    if k<=0: return q
    g=(q[1]@V(.35,.5,.15))[:,None]*srgb(c)*1.1;return q[0],q[1]*(1-k)+g*k,q[2]
def donec(q3,t,k=1.,**g):
    """Donecker com gravata e sem cor (k), so o chapeu colorido"""
    return join(cinzento(q3[:3],k),gris(gravata(q3,t,**g),k) if k>0 else gravata(q3,t,**g))
# ---- o escritorio cheio, com todos carimbando juntos (o lugar e lugares.escritorio)
def carimbo():
    m=M();lathe(m,[(-.55,.13),(.15,.16),(.34,.24),(.5,.12)],'x','wood',seg=7);lathe(m,[(-.72,.34),(-.5,.30)],'x',srgb('#5a5560'),seg=8);box(m,(0,-.78,0),(.95,.18,.62),'x',srgb('#3a3640'));return static(m),(0,-.87,0)
OBJ['carimbo']=unico(carimbo)
def golpe(ph):
    """altura do carimbo (0 na mesa, 1 no alto) na fase 0..1 do ciclo; bate em .5"""
    ph%=1;return sm(ph/.30) if ph<.36 else max(0,1-((ph-.36)/.14)**2) if ph<.5 else 0.
def pose_esc(t,ph,**k): h=golpe(ph);d=sitp(0,bob=-1.6+.05*(1-h)*(.45<ph%1<.62),spine=(7-5*h,-3,0),head=(12-8*h,6*h,0),armL=(-34,0,6),foreL=(-58,0,-16));d.update(k);return d
MAO_CAR=lambda h:(-.55,5.52+1.25*h,2.55-.35*h)
@unico
def _trab(nome,f):
    """trabalhador sentado, em uma de 12 fases da carimbada (colorido; gris() tira a cor)"""
    ph=f/12;return morador(nome,pose_esc(0,ph),'vazio' if nome!='jovem' else 'serio',t=.6,k=1,hand=('R',MAO_CAR(golpe(ph))),obj=('carimbo','R',(0,1,0)),maos={'L':'solta'})[0]
@unico
def _trab_gris(nome,f): return gris(_trab(nome,f))
@unico
def _mesa_gris(): return gris(mesa_esc())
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
def passa(nome,x,lado,g,t,k=0,X=0,sai=1.25):
    """alguem passa na porta do porao, para, olha para dentro e desiste. g: aponta, testa, ombros ou sai"""
    e=rampa(x,0,.40);f=rampa(x,sai,sai+.5);px=X-lado*6.5*(1-e)+lado*7*f;an=x<.36 or x>sai+.06;v=22*math.sin(x*13)
    if an: return morador(nome,walk(t*11+k,1.),'serio',(px,0,-15.6),lado*90,t,k=k)[0]
    if g=='aponta': p=vive(nome,t,k,head=(4,v,0),spine=(6,0,0));kw=dict(hand=('R',(-.55,5.7+.12*math.sin(x*9),2.7)),maos={'R':'apontar','L':'solta'},pulso={'R':((0,-.12,1),(1,0,0))})
    elif g=='testa': p=vive(nome,t,k,head=(16,v*.7,0),spine=(10,0,0));kw=dict(hand=('R',(-.35,7.95,1.65)),maos={'R':'reta','L':'punho'})
    else: p=vive(nome,t,k,head=(0,v*.8,8),armL=(-22,0,36),armR=(-22,0,-36),foreL=(-62,0,0),foreR=(-62,0,0),spine=(-3,0,0));kw=dict(maos='aberta')
    return morador(nome,p,('serio','triste','ironico')[k%3],(px,0,-15.6),0,t,k=k,**kw)[0]
# ---- objetos soltos
@unico
def relogio(r=1.9):
    """relogio de parede sem ponteiros, no plano z=0"""
    m=M();lathe(m,[(-.25,r*1.12),(.12,r*1.12),(.16,r)],'x',srgb('#4a3426'),(0,0,0),rot('x',90),seg=20);f=M();lathe(f,[(.163,r),(.168,.01)],'x',srgb('#d8c49a'),(0,0,0),rot('x',90),seg=20);f=static(f);f[2][:]=1.
    for i in range(12): a=i*math.pi/6;box(m,(.84*r*math.sin(a),.84*r*math.cos(a),.17),(.10 if i%3 else .17,.20 if i%3 else .36,.06),'x',srgb('#2b2124'),rot('z',-math.degrees(a)))
    return join(static(m),f)
def ponteiros(h,mi,r=1.9):
    """h e mi em graus, a partir do 12. Somar ao relogio()"""
    m=M()
    for g,l,w,z in((h,.50,.17,.20),(mi,.76,.11,.25)): R=rot('z',-g);box(m,R@V(0,l*r/2-.1,z),(w,l*r,.06),'x',srgb('#7a1f1a') if l>.6 else srgb('#2b2124'),R,(.5,1))
    lathe(m,[(0,.17),(.3,.14)],'x',srgb('#2b2124'),(0,0,.05),rot('x',90),seg=8);return static(m)
@unico
def controle(cor='#2e2b36'):
    """controle de videogame generico, deitado: frente para +y, topo para -z"""
    m=M();c=srgb(cor);box(m,(0,0,0),(2.3,.5,1.25),'x',c,tap=(.92,.9))
    for s in(-1,1): lathe(m,[(-.9,.30),(-.2,.46),(.45,.44),(.6,.2)],'x',c*1.05,(s*1.18,-.04,.42),eul(90-14,0,0)@rot('z',-s*14),seg=8);lathe(m,[(.2,.24),(.42,.18),(.5,.26),(.56,.2)],'x',srgb('#17151c'),(s*.52,0,.36),seg=8);box(m,(s*.86,.02,-.66),(.6,.34,.2),'x',c*.7)
    for x,z,k in((0,-.24,'#c9503a'),(.24,0,'#d9a13c'),(0,.24,'#5f8f7a'),(-.24,0,'#6f86a8')): lathe(m,[(.2,.11),(.34,.09)],'x',srgb(k),(.86+x*.8,0,-.14+z*.8),seg=6)
    for a in(0,90): box(m,(-.86,.27,-.14),(.52,.12,.17),'x',srgb('#17151c'),rot('y',a))
    return static(m)
@unico
def moeda(r=.42,c='#e0a83a'): m=M();lathe(m,[(-.08,r),(.08,r)],'x',srgb(c),seg=12);lathe(m,[(.081,r*.7),(.10,r*.66)],'x',srgb(c)*.75,seg=12);return static(m)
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
@unico
def arvore_ouro():
    """arvore dourada que brilha, para lembrar um reino de lenda"""
    m=M();c=srgb('#ffc24a');lathe(m,[(0,.34),(2.6,.16),(3.6,.10)],'x',c*.7,seg=6)
    for i in range(9): a=i*2.4;r=.5+.13*i;p=V(r*math.sin(a),4.1+.22*(i%4),r*math.cos(a));spike(m,(0,2.4+.1*i,0),p,.10,'x',c*.7);elipsoide(m,p,(.55,.42,.55),'x',c*(1.+.12*(i%3)),4,6)
    q=static(m);q[2][:]=.9;return q
def po(o,x,n=46,seed=2):
    """nuvem de poeira soprada para a frente (+z)"""
    if x<0 or x>1.5: return None
    r=np.random.default_rng(seed);k=livre(x/1.5);T=[];d=r.normal(0,1,(n,3))*[1.1,.75,.5]+[0,.55,2.6];p=V(*o)+r.normal(0,1,(n,3))*[.5,.7,.05]+d*k*r.uniform(.5,1.7,(n,1));s=.30*r.uniform(.4,1.2,n)*(1-x/1.5)**.6*min(1,x*9);m=M()
    for i in range(n): lathe(m,[(-s[i],.02),(-s[i]*.3,s[i]),(s[i]*.5,s[i]*.8),(s[i],.02)],'x',srgb('#a79c8c')*(.8+.4*r.random()),p[i],eul(*(r.uniform(0,360,3)+x*90)),seg=5)
    return static(m)
def ideia(o,t,k,seed=0): return join(chama(o,t,.62*k,seed),motes(t+seed,int(10*k),V(*o)+[0,1,0],(1,2.4,1),seed,'#ffd070',.05,1.6,2.6,.2)) if k>.2 else None   # a luzinha de quem ja sabe
def chato(q,z,cor='#1c0e0a',e=.001):   # achata uma malha na parede em z, como sombra recortada
    T=q[0].copy();T[...,2]=z+.004*(T[...,2]-T[...,2].mean());return T,np.tile(srgb(cor),(len(q[2]),1)),np.full(len(q[2]),e)
def bate(im,txt,cy,s,x,c=(251,243,230),al=1.,dur=.13,e0=.55):
    """palavra que bate na tela: entra maior e assenta. x = segundos desde a entrada"""
    if x<0 or al<.01: return im
    m=mascara(txt,cy,s);al=al*min(1,x/.05+.3);return zoom(lambda q:pinta(pinta(q,m[1],(10,6,4),.9*al),m[0],c,al),im,1+e0*max(0,1-x/dur)**2+.012*x,cy)
def rasga(im,k,t):
    """defeito de imagem: faixas que escorregam para o lado, com as cores separadas. k 0..1; muda 14 vezes por segundo"""
    if k<.02: return im
    W,H=pecas.W,pecas.H;r=np.random.default_rng(int(t*14));o=im.copy();y=0
    while y<H:
        h=int(H*r.uniform(.012,.10));d=int(W*r.normal(0,.075)*k)*(r.random()<.35+.45*k);q=im[y:y+h]
        for c,e in((0,1.),(1,.55),(2,.2)): o[y:y+h,:,c]=np.roll(q[...,c],int(d*(.7+.6*e))+int(W*.010*k*e),1)
        y+=h
    return o*(1-.10*k*(r.random()<.5))
def nome_no(im,cam_,P,txt,s,al,c=(255,206,116),bo=(12,5,3)):
    """texto preso a um ponto da cena. cam_ = (olho, alvo, abertura)"""
    if al<.01: return im
    x,y=proj(*cam_,P)[0];f=CZ(s);k=pecas.W/1080;W,H=pecas.W,pecas.H;lay=Image.new('RGBA',(W,H),(0,0,0,0));w=f.getlength(txt)/2+16*k;x=min(max(x,w),W-w);y=max(y,150*k);ImageDraw.Draw(lay).text((x,y),txt,font=f,fill=(*c,int(255*al)),anchor='mm',stroke_width=max(1,int(5*k)),stroke_fill=(*bo,int(235*al)));b=Image.fromarray(np.clip(im,0,255).astype(np.uint8)).convert('RGBA');b.alpha_composite(lay);return np.asarray(b.convert('RGB'),np.float32)
