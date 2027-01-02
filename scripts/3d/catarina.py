"""Os cavaleiros de Catarina (Dark Souls): Siegmeyer, o cavaleiro-cebola, e a filha, Sieglinde. Modelo nosso, por codigo, o mais perto possivel do original.
Fotos e tracos em productions/dark-souls-cebola/checagem.md. Usa as juntas, as poses e as maos do Donecker, com ombros e pernas mais abertos."""
from pecas import *
import don
from don import mao,dedos,rot,eul,align,mats,reach,vira,palma,empunha
from bichos import elipsoide
V=lambda *q:np.array(q,float)
Y_=V(0,1,0)
ACO_C,ACO_E,MALHA,FENDA,COURO_C='#b3ac9c','#6b665b','#39302d','#0a080a','#5b4030'
OMB=.74      # quanto o ombro abre para fora, por causa da barriga
PER=.26      # quanto a perna abre
ST=1.22      # tamanho dele perto do Donecker; a filha usa SF
SF=1.06
def _gomos(m,prof,j,c,n=16,o=(0,0,0),R=I,sx=1.,sz=1.,fundo=.965,larg=.075,cols=None,ph=0.,esc=.50):
    """casca redonda feita de gomos, como a da cebola: cada gomo tem um sulco escuro de cada lado"""
    o=V(*o);w=2*math.pi/n;A=[(0,fundo),(larg*w,1.),(.5*w,1.018),(w-larg*w,1.),(w,fundo)];r=don.rng
    def P(y,rr,i,k): a=w*(i+ph)+A[k][0];q=rr*A[k][1];return o+R@V(q*sx*math.sin(a),y,q*sz*math.cos(a))
    for i in range(n):
        tom=r.uniform(.95,1.05)
        for l in range(len(prof)-1):
            (y0,r0),(y1,r1)=prof[l],prof[l+1];cc=(cols[l] if cols else c)*tom
            for k in range(4): m.quad(P(y0,r0,i,k),P(y0,r0,i,k+1),P(y1,r1,i,k+1),P(y1,r1,i,k),cc*(esc if k in(0,3) else 1.),j,v=.03)
def _faixa(m,j,c,y0,y1,r0,r1,sx=1.,sz=1.,o=(0,0,0),R=I,n=24,a0=0.,a1=360.,esp=.05):
    """tira de metal em volta, com espessura"""
    o=V(*o);P=lambda y,r_,a:o+R@V(r_*sx*math.sin(a),y,r_*sz*math.cos(a));g=lambda i:math.radians(a0+(a1-a0)*i/n)
    for i in range(n): a,b=g(i),g(i+1);m.quad(P(y0,r0,a),P(y0,r0,b),P(y1,r1,b),P(y1,r1,a),c,j,v=.04);m.quad(P(y1,r1,a),P(y1,r1,b),P(y1,r1-esp,b),P(y1,r1-esp,a),c*1.15,j,v=.03);m.quad(P(y0,r0-esp,a),P(y0,r0-esp,b),P(y0,r0,b),P(y0,r0,a),c*.6,j,v=.03)
_ELMO=[(6.72,.86),(6.86,1.00),(7.10,1.34),(7.40,1.62),(7.66,1.74)]        # a tigela de baixo
_DOMO=[(7.80,1.80),(8.10,1.79),(8.42,1.68),(8.70,1.47),(8.95,1.15),(9.15,.80),(9.30,.47),(9.42,.21),(9.52,.09),(9.66,.012)]   # o domo, com a pontinha
def _elmo(m,j='head',d=(0,0,0)):
    a,e=srgb(ACO_C),srgb(ACO_E);sz=.96;d=V(*d)
    _gomos(m,_ELMO,j,a*.94,16,d,sz=sz,cols=[e,a*.86,a*.93,a*.97]);_gomos(m,_DOMO,j,a,16,d,sz=sz,cols=[a*1.0,a*1.04,a*1.07,a*1.08,a*1.08,a*1.06,a*1.04,a*1.0,a*.96])
    lathe(m,[(7.60,1.66),(7.86,1.70)],j,srgb(FENDA),d,seg=24,sz=sz,cap=(0,0))   # a fenda: escuro, por dentro
    _faixa(m,j,a*1.10,7.83,8.00,1.90,1.875,sz=sz,o=d,n=28,esp=.12);_faixa(m,j,a*.98,7.53,7.665,1.765,1.835,sz=sz,o=d,n=28,esp=.12)   # as abas em volta da fenda
    P=lambda y,r_,g:d+V(r_*math.sin(math.radians(g)),y,r_*sz*math.cos(math.radians(g)))
    for i in range(-6,7): box(m,P(7.915,1.905,i*14),(.075,.075,.06),j,e*1.2,rot('y',i*14))   # rebites
    for i in range(-7,8): box(m,P(7.34,1.62,i*7.5),(.06,.06,.06),j,srgb(FENDA),rot('y',i*7.5))   # furos de respirar
    for s in(-1,1):   # a florzinha de furos dos lados
        c=P(8.32,1.71,s*62);Q=rot('y',s*62)@rot('x',-20)
        for k in range(6): q=2*math.pi*k/6;box(m,c+Q@V(.13*math.cos(q),.13*math.sin(q),.05),(.075,.075,.05),j,srgb(FENDA),Q)
        box(m,c+Q@V(0,0,.05),(.06,.06,.05),j,srgb(FENDA),Q)
@unico
def elmo_c():
    """o elmo sozinho, para apoiar em alguma coisa: pescoco na origem, frente para +z, 3.1 de altura"""
    m=M();_elmo(m,'x',(0,-6.72,0));lathe(m,[(6.74,.84),(7.3,1.4)],'x',srgb(FENDA),(0,-6.72,0),seg=16,cap=(0,0));return static(m)
@unico
def _corpo_c(filha=False):
    m=M();a,e,mc=srgb(ACO_C),srgb(ACO_E),srgb(MALHA);r=don.rng;sz=.93;n=16
    _elmo(m)
    # ---- os tres pneus do corpo, a gola e a malha escura que aparece entre eles
    lathe(m,[(4.0,1.20),(5.0,1.35),(6.2,1.30),(6.75,.80),(6.9,.72)],'spine',mc,seg=14,sz=.86)
    _faixa(m,'spine',a*.98,6.50,6.80,1.16,1.02,sz=.95,n=18,esp=.16)
    _gomos(m,[(5.78,1.18),(5.86,1.44),(6.08,1.56),(6.34,1.46),(6.54,1.12)],'spine',a,n,sz=sz,cols=[e,a*.95,a*1.05,a*1.02])
    _gomos(m,[(5.12,1.30),(5.20,1.60),(5.42,1.76),(5.66,1.70),(5.84,1.40)],'spine',a,n,sz=sz,cols=[e,a*.92,a*1.04,a*1.05],ph=.5)
    _gomos(m,[(4.14,1.36),(4.24,1.68),(4.50,1.90),(4.82,1.92),(5.08,1.74),(5.20,1.42)],'spine',a,n,sz=sz,cols=[e,a*.90,a*1.0,a*1.05,a*1.02])
    # ---- cinto e saia de placas, aberta na frente, com a malha em pontas
    _faixa(m,'hips',a*.92,4.02,4.24,1.52,1.46,sz=.92,n=22,esp=.2);lathe(m,[(3.55,.92),(4.15,1.12)],'hips',mc*.9,seg=12,sz=.82)
    for k,(y0,y1,r0,r1) in enumerate(((3.72,4.06,1.72,1.50),(3.42,3.78,1.90,1.68))):
        for s in(-1,1): _faixa(m,'aba'+('L' if s>0 else 'R'),a*(1.02-.05*k),y0,y1,r0,r1,sz=.90,n=6,a0=s*24,a1=s*112,esp=.10)
        _faixa(m,'hips',a*(1.0-.05*k),y0,y1,r0,r1,sz=.90,n=8,a0=112,a1=248,esp=.10)
    for i in range(7):   # as pontas da malha
        x=-.66+.22*i;l=.78-.16*abs(i-3)+r.uniform(-.05,.05);z=1.16-.16*abs(i-3)*.5
        m.quad(V(x-.13,4.02,z),V(x+.13,4.02,z),V(x+.12,4.02-l,z+.10),V(x-.12,4.02-l,z+.10),mc*1.35,'hips',v=.12);m.tri(V(x-.12,4.02-l,z+.10),V(x+.12,4.02-l,z+.10),V(x,4.02-l-.26,z+.12),mc*1.35,'hips')
    for s,N in((-1,'R'),(1,'L')):
        x,k=s*.56,s*.60
        # ---- pernas finas: malha escura na coxa, meia placa, joelho e greva
        lathe(m,[(2.55,.40),(3.1,.50),(3.8,.58),(4.4,.52)],'thigh'+N,mc,(x,0,0),seg=9)
        _faixa(m,'thigh'+N,a*.98,2.72,3.55,.60,.68,o=(x,0,.03),n=8,a0=-115,a1=115,esp=.08)
        for g in(-44,0,44): box(m,V(x,0,.03)+V(.655*math.sin(math.radians(g)),3.14,.655*math.cos(math.radians(g))),(.07,.80,.07),'thigh'+N,e*1.1,rot('y',g))
        lathe(m,[(-.10,.46),(.10,.44),(.26,.26),(.34,.04)],'shin'+N,a*1.05,(k,2.62,.34),rot('x',90),seg=9);_faixa(m,'shin'+N,a*.9,2.30,2.46,.56,.60,o=(k,0,0),n=12,esp=.12)
        lathe(m,[(.62,.36),(.80,.35),(1.35,.46),(1.95,.54),(2.36,.50)],'shin'+N,a,(k,0,-.02),seg=11,cols=[e*1.1,a*.94,a*1.02,a]);box(m,(k,1.55,.50),(.08,1.3,.10),'shin'+N,a*1.15,rot('x',-3));_faixa(m,'shin'+N,a*.9,.66,.80,.47,.42,o=(k,0,0),n=11,esp=.1)
        for i,(z0,z1,h0,h1,w0,w1) in enumerate(((-.55,.05,.52,.72,.34,.42),(.05,.50,.70,.52,.42,.44),(.50,.98,.50,.36,.43,.37),(.98,1.62,.34,.10,.36,.04))):   # o sapato de lamina, com o bico fino
            c=a*(1.02 if i%2 else .92);Q=lambda x_,y_,z_:V(k+x_,y_,z_)
            m.quad(Q(-w0,.02,z0),Q(-w1,.02,z1),Q(-w1*.55,h1,z1),Q(-w0*.55,h0,z0),c*.9,'foot'+N);m.quad(Q(w1,.02,z1),Q(w0,.02,z0),Q(w0*.55,h0,z0),Q(w1*.55,h1,z1),c*.9,'foot'+N);m.quad(Q(-w0*.55,h0,z0),Q(-w1*.55,h1,z1),Q(w1*.55,h1,z1),Q(w0*.55,h0,z0),c*1.08,'foot'+N);m.quad(Q(-w0,.02,z0),Q(w0,.02,z0),Q(w1,.02,z1),Q(-w1,.02,z1),e*.6,'foot'+N)
            if i==0: m.quad(Q(-w0,.02,z0),Q(-w0*.55,h0,z0),Q(w0*.55,h0,z0),Q(w0,.02,z0),c*.8,'foot'+N)
        # ---- bracos: ombreira alta em laminas, manopla em sino no cotovelo
        Rz=rot('z',s*13);S=V(s*1.12,6.3,0);at=lambda q:S+Rz@V(0,-q,0);lathe(m,[(-1.30,.36),(-.8,.40),(.05,.42)],'arm'+N,mc*1.15,S,Rz,seg=8);lathe(m,[(-.35,.36),(.12,.36)],'fore'+N,mc*1.15,at(1.16),Rz,seg=8)
        for q,rr,h,c in((.80,.66,.32,.92),(.50,.80,.38,.98)): _faixa(m,'arm'+N,a*c,-h,.06,rr,rr*.90,o=at(q)+V(s*.06,0,0),R=Rz@rot('z',s*6),n=12,esp=.14)
        lathe(m,[(-.58,.92),(-.42,.99),(-.10,.98),(.18,.84),(.38,.56),(.47,.08)],'arm'+N,a,at(.10)+V(s*.10,.0,0),Rz@rot('z',s*16),seg=13,sz=1.02,cap=(0,1),cols=[a*.86,a*1.0,a*1.06,a*1.08,a*1.08]);_faixa(m,'arm'+N,a*1.1,-.63,-.52,.97,.97,o=at(.10)+V(s*.10,0,0),R=Rz@rot('z',s*16),n=13,esp=.2)
        lathe(m,[(-1.06,.40),(-.62,.44),(-.18,.66),(.06,.78)],'fore'+N,a,at(1.16),Rz,seg=12,cols=[a*.95,a*1.03,a*1.06],cap=(0,0));_faixa(m,'fore'+N,a*1.1,.02,.12,.82,.80,o=at(1.16),R=Rz,n=12,esp=.3)
        for i in range(3): _faixa(m,'fore'+N,a*(.92 if i%2 else 1.04),-1.10+.17*i,-.97+.17*i,.475,.455,o=at(1.16),R=Rz,n=11,esp=.1)
        for i in range(12): box(m,(0,0,0),(1,1,1),'hand'+N,a*(.80 if i%2 else .92))   # base dos dedos: a posicao vem de mao()
    return (*static(m),np.array(m.j))
# ---- a espada de duas maos (zweihander) e o escudo de espinho
@unico
def espadona():
    """punho na origem, lamina para +y (8.4), pomo em y=-1.5. Os dois ganchos perto da guarda sao a marca dela"""
    m=M();b,c,g=srgb('#a9adb3'),srgb('#74787f'),srgb('#4a4642');w,t=.33,.085;y0,y1,y2=1.0,7.6,8.4
    for s in(-1,1):
        for z in(-1,1): m.quad(V(0,y0,z*t),V(s*w*.45,y0,z*t),V(s*w*.40,y1,z*t),V(0,y1,z*t),c,'x');m.quad(V(s*w*.45,y0,z*t),V(s*w,y0+.9,0),V(s*w*.88,y1,0),V(s*w*.40,y1,z*t),b*(1.05 if s>0 else .9),'x');m.tri(V(0,y1,z*t),V(s*w*.40,y1,z*t),V(0,y2,0),c,'x');m.tri(V(s*w*.40,y1,z*t),V(s*w*.88,y1,0),V(0,y2,0),b,'x')
        m.tri(V(s*w*.9,1.95,0),V(s*.86,2.42,0),V(s*w*.95,2.55,0),b*.95,'x');m.tri(V(s*w*.9,1.95,.02),V(s*w*.95,2.55,.02),V(s*.86,2.42,.02),b*.95,'x')
        box(m,(s*.62,.92+.03,0),(1.24,.20,.22),'x',g*1.3,rot('z',s*4));lathe(m,[(-.13,.15),(0,.19),(.13,.15)],'x',g*1.6,(s*1.26,.99,0),seg=8)
    lathe(m,[(-1.30,.115),(.85,.13)],'x',srgb(COURO_C),seg=8)
    for q in range(8): lathe(m,[(-1.15+q*.24,.145),(-1.06+q*.24,.145)],'x',srgb(COURO_C)*1.6,seg=8)
    lathe(m,[(-1.62,.10),(-1.52,.23),(-1.38,.23),(-1.28,.12)],'x',g*1.5,seg=9);return static(m)
@unico
def escudo_c():
    """o escudo redondo dele: domo com raios e o espinho comprido no meio. Centro na origem, frente para +z, raio 1.35"""
    m=M();c,d=srgb('#6d6a68'),srgb('#3c3a3b');n=12;D=[(1.35,0),(1.12,.24),(.80,.43),(.42,.55),(.16,.60)];P=lambda r_,z,a:V(r_*math.sin(a),r_*math.cos(a),z)
    for i in range(n):
        for k in range(len(D)-1):
            a,b=2*math.pi*i/n,2*math.pi*(i+1)/n;g=.12*(b-a);(r0,z0),(r1,z1)=D[k],D[k+1];m.quad(P(r0,z0,a+g),P(r0,z0,b-g),P(r1,z1,b-g),P(r1,z1,a+g),c*(1.0+.08*(i%2)),'x',v=.08);m.quad(P(r0,z0+.05,b-g),P(r0,z0+.05,b+g),P(r1,z1+.05,b+g),P(r1,z1+.05,b-g),d,'x')
    for i in range(28): a=2*math.pi*i/28;box(m,P(1.33,.02,a),(.17,.20,.16),'x',c*1.25,rot('z',-math.degrees(a)))
    for i in range(16): a,b=2*math.pi*i/16,2*math.pi*(i+1)/16;m.tri(V(0,0,-.02),P(1.33,-.02,a),P(1.33,-.02,b),srgb(COURO_C)*.7,'x')
    lathe(m,[(0,.26),(.10,.24),(.16,.13),(1.0,.085),(1.95,.005)],'x',srgb('#a5a6aa'),(0,0,.58),rot('x',90),seg=8);return static(m)
# ---- o papelzinho do plano e a carta
@unico
def _folha_p(w,h,cor,nx=2,ny=2,seed=0,desenho=True):
    """folha marcada de dobras, no plano xy, centro na origem, frente +z"""
    m=M();c=srgb(cor);X=[-w/2+w*i/nx for i in range(nx+1)];Y=[-h/2+h*i/ny for i in range(ny+1)];Z=lambda i,j:.05*w*((i+j)%2)
    for i in range(nx):
        for j in range(ny):
            q=[V(X[i],Y[j],Z(i,j)),V(X[i+1],Y[j],Z(i+1,j)),V(X[i+1],Y[j+1],Z(i+1,j+1)),V(X[i],Y[j+1],Z(i,j+1))];k=c*(1.04 if (i+j)%2 else .92);m.quad(*q,k,'x',v=.02);m.quad(*[p-V(0,0,.02) for p in q[::-1]],k*.86,'x',v=.02)
    if desenho:   # o plano dele, riscado a carvao
        t_=srgb('#4a2c22')
        def L(a,b,g=.05*w/2): a,b=V(*a,0),V(*b,0);d=b-a;l=np.linalg.norm(d);box(m,(a+b)/2+V(0,0,.05*w+.02),(g,l+g,.015),'x',t_,align(Y_,d))
        zt=.05*w+.02;bola=lambda x,y,r_:lathe(m,[(0,r_),(.01,r_)],'x',t_,(x,y,zt),rot('x',90),seg=12)
        def boneco(x,y,k=1.,chapeu=False):
            a=.12*h*k;L((x,y),(x,y-1.35*a));L((x,y-1.35*a),(x-.42*a,y-2.3*a));L((x,y-1.35*a),(x+.42*a,y-2.3*a));[L((x,y-.35*a),(x+q*.62*a,y-.95*a)) for q in((1,) if chapeu else (-1,1))];bola(x,y+.36*a,.40*a)
            if chapeu: L((x-.80*a,y+.70*a),(x+.80*a,y+.70*a),.020*w);L((x-.30*a,y+.88*a),(x+.30*a,y+.88*a),.040*w)
        def redondo(x,y,r_):
            bola(x,y,r_);L((x,y+r_*.9),(x,y+r_*1.55));[L((x+q*.45*r_,y-.8*r_),(x+q*.55*r_,y-1.75*r_)) for q in(-1,1)]
        for x in(.08,.25,.41): boneco(x*w,.36*h)   # em cima: o redondo contra os tres
        redondo(-.33*w,.25*h,.095*w);L((-.19*w,.25*h),(-.05*w,.25*h));L((-.05*w,.25*h),(-.10*w,.30*h));L((-.05*w,.25*h),(-.10*w,.20*h))
        redondo(-.15*w,-.27*h,.115*w);boneco(.16*w,-.17*h,1.1,True);L((-.05*w,-.22*h),(.045*w,-.17*h));L((.16*w,-.21*h),(.045*w,-.17*h))   # embaixo, na dobra que ninguem viu: o redondo e o de chapeu, juntos
    return static(m)
def papel_plano(ab=0.,s=1.):
    """o plano dobrado em quatro. ab 0: dobradinho; .5: uma dobra aberta; 1: aberto inteiro (1.7 x 1.5). Centro na origem, frente +z"""
    F=_folha_p(1.7,1.5,'#dcc99a');T,C,E=F;c=T.mean(1);L=[];x=min(1,ab*2);y=max(0,ab*2-1);R1=rot('y',-176*(1-x)) ;R2=rot('x',176*(1-y))
    for sx in(0,1):
        for sy in(0,1):
            k=((c[:,0]>0)==bool(sx))&((c[:,1]>0)==bool(sy));q=T[k].copy()
            if not sy: q=q@R2.T-V(0,0,.05*(1-y))
            if sx: q=q@R1.T+V(0,0,.09*(1-x))
            L.append((q,C[k],E[k]))
    r=join(*L);return put((r[0]+V(.42*(1-x),-.37*(1-y),0),r[1],r[2]),s=s)
@unico
def carta(s=1.):
    """a carta da mae: envelope claro com lacre vermelho, frente +z, 1.5 x 1.0"""
    m=M();c=srgb('#eadfc4');box(m,(0,0,0),(1.5,1.0,.07),'x',c);t_=c*.62
    for a,b in(((-.75,.5),(0,-.05)),((.75,.5),(0,-.05))): p,q=V(*a,.045),V(*b,.045);d=q-p;box(m,(p+q)/2,(.035,np.linalg.norm(d),.02),'x',t_,align(Y_,d))
    lathe(m,[(0,.17),(.07,.15)],'x',srgb('#b3241d'),(0,-.05,.04),rot('x',90),seg=10);return put(static(m),s=s)
# ---- poses
def _pisa(p,n,P):
    """leva a sola do pe n ate P, no espaco dele (origem no chao, frente +z), dobrando o joelho para a frente"""
    sg=1 if n=='L' else -1;return pisa(p,n,V(P[0]-sg*(PER+.02),P[1],P[2]))
def senta(t,h=2.0,pe=1.75,abre=1.05,cai_=0.,**k):
    """sentado num degrau de altura h (na medida dele, antes do tamanho): os pes ficam no chao, nunca dentro. pe: quanto as pernas vao para a frente; cai_: cochilo 0..1"""
    b=.6*math.sin(t*1.6);d={'bob':h+.50-4.3,'spine':(6+b+9*cai_,0,0),'head':(4-b+26*cai_,3*math.sin(t*.5)*(1-cai_),5*cai_),'armL':(-20,0,4),'armR':(-20,0,-4),'foreL':(-34,0,0),'foreR':(-34,0,0)};d.update(k);_pisa(d,'L',(abre,0,pe));return _pisa(d,'R',(-abre,0,pe))
JOELHO=dict(R=(-1.02,4.02,1.55),L=(1.02,4.02,1.55))   # maos nos joelhos, em senta(): refeito por no_joelho()
def no_joelho(p,n,sobe=.62):
    """onde a mao pousa no joelho, no espaco do peito, para a pose p"""
    W=pernas(mats(p));s=1 if n=='L' else -1;R,b=W['thigh'+n];K=R@V(s*.60,2.95,.0)+b+V(0,sobe,.10);A,o=W['spine'];return tuple(A.T@(K-o))
def pernas(W):
    for s,n in((1,'L'),(-1,'R')):
        d=W['hips'][0]@V(s*PER,0,0)
        for j in('thigh','shin','foot'): W[j+n]=(W[j+n][0],W[j+n][1]+d)
    return W
def descansa_maos(p): return (('R',no_joelho(p,'R')),('L',no_joelho(p,'L')))
PJ={'R':((-.10,-.25,1),(.1,-1,-.2)),'L':((.10,-.25,1),(-.1,-1,-.2))}   # palma para baixo, dedos para a frente
def ri(t,k=1.,**a):
    """gargalhada de barriga: o corpo sobe e desce junto com o elmo"""
    h=abs(math.sin(t*9.5));d={'bob':-.05+.12*h*k,'spine':(-7*k+5*h*k,0,2*math.sin(t*2)*k),'head':(-12*k+8*h*k,0,3*math.sin(t*2)*k),'armL':(-10,0,16),'armR':(-10,0,-16),'foreL':(-50,0,0),'foreR':(-50,0,0)};d.update(a);return d
BARRIGA=(('R',(-1.35,4.75,2.05)),('L',(1.35,4.75,2.05)));PB={'R':((.9,-.1,.45),(.35,0,-1)),'L':((-.9,-.1,.45),(-.35,0,-1))}   # maos na barriga
def catarina(pose=None,o=(0,0,0),yaw=0,t=0,s=ST,hand=None,maos=None,pulso=None,espada='costas',escudo='costas',eixo=(0,1,.15),giro=0.,mao_='R',filha=False,elmo=True,R=None,cor=None,desce=0.,braco='L',extra=(),arma=None):
    """um cavaleiro de Catarina, em pe na origem dele, olhando para +z (perto de 9.8 de altura vezes s). Recebe as poses, hand, maos e pulso do Donecker.
    espada: 'costas', 'mao' (eixo: para onde aponta a lamina, no espaco dele; mao_: lado) ou None. escudo: 'costas', 'braco' (lado em braco) ou None.
    arma: outra espada no lugar da espadona (funcao, punho na origem, lamina para +y). extra: [(malha, junta)] presa ao corpo. Devolve malha e dict: W, g (ponto dele -> mundo), sp (ponto do peito -> mundo), mao (centro das palmas), cab, topo, juntas"""
    T,C,E,Jn=_corpo_c();pose=pose or idle(t);W=mats(pose,(0,0,0),yaw);A,b=W['spine'];I_={'W':W,'pose':pose}
    for h in(() if not hand else (hand,) if isinstance(hand[0],str) else hand): sg=1 if h[0]=='L' else -1;reach(W,h[0],A@(V(*h[1])-V(sg*OMB,0,0))+b)
    for sg,n in((1,'L'),(-1,'R')):   # os ombros vao para fora, com o braco inteiro
        for j in('arm','fore','hand'): W[j+n]=(W[j+n][0],W[j+n][1]+A@V(sg*OMB,0,0))
    pernas(W)
    for n,x in(pulso or {}).items(): vira(W,n,*x)
    mp={n:dedos((maos.get(n) if isinstance(maos,dict) else maos) or 'solta',t,.12,2. if n=='R' else 0) for n in 'LR'}
    if espada=='mao': empunha(W,mao_,rot('y',0)@V(*eixo));mp[mao_]=dedos('punho')
    for sg,n in((1,'L'),(-1,'R')):   # as abas da saia sobem um pouco com a coxa
        a=pose.get('thigh'+n,(0,0,0))[0];Rh,bh=W['hips'];Q=rot('x',max(-62,.62*min(0,a)));pv=V(0,4.05,.25);W['aba'+n]=(Rh@Q,Rh@(pv-Q@pv)+bh)
    B=np.empty_like(T);k=np.ones(len(E),bool)
    for j in W:
        i=Jn==j
        if not i.any(): continue
        if j[:4]=='hand': q=mao(1 if j=='handL' else -1,mp[j[-1]])[0];cm=q.mean((0,1));q=(q-cm)*1.32+cm
        else: q=T[i]
        B[i]=q@W[j][0].T+W[j][1]
    if not elmo: k&=Jn!='head'
    L=[(B[k],C[k],E[k])];jj=[Jn[k]]
    def poe(q,j): L.append(q);jj.append(np.full(len(q[2]),j))
    if espada=='costas': q=xf(espadona(),rot('z',180-34),V(.62,6.55,-2.05 if escudo!='costas' else -2.55));poe((q[0]@A.T+b,q[1],q[2]),'sword')
    elif espada=='mao':
        c,_=palma(W,mao_,.12);ex=W['root'][0]@(V(*eixo)/np.linalg.norm(eixo));Q=align(Y_,ex)@rot('y',yaw+giro);q=(arma or espadona)();poe((q[0]@Q.T+c+ex*desce,q[1],q[2]),'sword');I_['ponta']=c+ex*(8.4+desce);I_['Rm']=Q
    if escudo=='costas': q=escudo_c();q=((q[0]@rot('y',180).T)+V(0,5.35,-1.92),q[1],q[2]);poe((q[0]@A.T+b,q[1],q[2]),'spine')
    elif escudo=='braco': n=braco;sg=1 if n=='L' else -1;Rf,bf=W['fore'+n];Rz=rot('z',sg*13);q=escudo_c();q=(q[0]@(Rz@rot('y',sg*72)).T+V(sg*1.12,6.3,0)+Rz@V(sg*.62,-1.75,.10),q[1],q[2]);poe((q[0]@Rf.T+bf,q[1],q[2]),'fore'+n)
    for q,j in extra: poe((q[0]@W[j][0].T+W[j][1],q[1],q[2]),j)
    r=join(*L);Q_=np.eye(3) if R is None else R;g=lambda v:np.asarray(v,float)@Q_.T*s+V(*o)
    I_.update(g=g,sp=lambda v:g(A@V(*v)+b),juntas=np.concatenate(jj),mao={n:g(palma(W,n,.14)[0]) for n in 'LR'},Rs=Q_@A,Rh=Q_@W['head'][0],cab=g(W['head'][0]@V(0,8.0,0)+W['head'][1]),topo=g(W['head'][0]@V(0,9.66,0)+W['head'][1]),fenda=g(W['head'][0]@V(0,7.75,1.75)+W['head'][1]))
    if 'ponta' in I_: I_['ponta']=g(I_['ponta'])
    r=(r[0],r[1] if cor is None else r[1]*(1-cor[1])+r[1].mean(1,keepdims=True)*1.5*srgb(cor[0])*cor[1],r[2]);return (g(r[0]),r[1],r[2]),I_
def filha(pose=None,o=(0,0,0),yaw=0,t=0,s=SF,**k):
    """a Sieglinde: a mesma armadura, menor e mais clara"""
    k.setdefault('cor',None);q,I_=catarina(pose,o,yaw,t,s,**k);return (q[0],q[1]*V(1.06,1.10,1.16),q[2]),I_
def zzz(p,t,k=1.,s=1.):
    """os Z do ronco, subindo do elmo"""
    from duelo import letras
    if k<=.02: return None
    L=[]
    for i in range(3):
        f=((t*.55+i/3)%1);z=s*(.5+.9*f)*min(1,f*6)*min(1,(1-f)*4)*k
        if z>.05: L.append(put(lum(letras('Z',1.,.16,'#ffe6b0'),.9),V(*p)+V(.5+1.5*f+.25*math.sin(f*8+i),3.2*f,.2*f)*s,0,z,rot('z',14*math.sin(f*7+i))))
    return join(*L) if L else None
