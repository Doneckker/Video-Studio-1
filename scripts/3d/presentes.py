"""Presentes, disfarces e provas: a calcola que apita, o embrulho com laco, a jaula que cai do ceu, o sujeito de sobretudo (so sombra, sem rosto),
a mochila, o camarao cozido, o escudo, a lupa, o graveto e os medidores. Nasceram no video da roupa proibida (elden-ring-roupa). Fotos em catalogo.png."""
from pecas import *
import povo
from povo import morador,TIPOS
from duelo import letras
from truques import _texto
from bichos import elipsoide
from gigantes import cabo
PANO,BOLA,RENDA='#dccfbd','#c81c28','#e8dccb'
J_=lambda *a:join(*[q for q in a if q is not None])
# ---- a calcola: antiga, enorme, de bolinha, com lacinho. A cintura fica na origem, o pano para baixo (3.3 de altura, 4.1 de largura), a frente para +z. Aparece sempre sozinha: ninguem veste
_CP=[(-1.92,1.45),(-1.72,1.92),(-1.20,2.05),(-.62,1.92),(-.16,1.52),(0,1.44)];_CL=[(-3.02,.80),(-2.62,1.06),(-2.02,1.14),(-1.30,1.02)]   # aneis do corpo e das pernas: altura, raio
def _babado(m,o,y0,r0,y1,r1,c,sx=1.,sz=1.,n=22):
    P=lambda i,y,r:V(*o)+V(r*sx*math.sin(2*math.pi*i/n),y,r*sz*math.cos(2*math.pi*i/n))
    for i in range(n): d0,d1=(.07 if i%2 else -.05),(.07 if (i+1)%2 else -.05);m.quad(P(i,y0,r0),P(i+1,y0,r0),P(i+1,y1+d1*.6,r1+d1),P(i,y1+d0*.6,r1+d0),c*(1.04 if i%2 else .90),'x',v=.02)
@unico
def _calcola():
    """(pano, laco)"""
    m=M();c,b,r=srgb(PANO),srgb(BOLA),srgb(RENDA)
    lathe(m,_CP,'x',c,seg=20,sz=.62);[lathe(m,_CL,'x',c*.98,(s*1.0,0,0),seg=16,sz=1.06) for s in(-1,1)]
    lathe(m,[(-.24,1.60),(-.02,1.47)],'x',srgb('#e8a9a4'),seg=20,sz=.63,cap=(0,0));_babado(m,(0,0,0),-.02,1.45,.24,1.60,r,1.,.62)
    for s in(-1,1): lathe(m,[(-3.06,.83),(-2.90,.90)],'x',srgb('#e8a9a4'),(s*1.0,0,0),seg=16,sz=1.06,cap=(0,0));_babado(m,(s*1.0,0,0),-3.02,.82,-3.36,1.06,r,1.,1.06,18)
    def bola(a,y,o,pf,sz,k=.21):
        P=[]
        for i in range(8):
            q=2*math.pi*i/8;R=np.interp(y,*zip(*pf));a_=math.radians(a)+k*math.cos(q)/max(.5,R);y_=y+k*math.sin(q);R=np.interp(y_,*zip(*pf))+.025;P.append(V(o,0,0)+V(R*math.sin(a_),y_,R*sz*math.cos(a_)))
        ce=sum(P)/8;n=V(math.sin(math.radians(a)),0,math.cos(math.radians(a)))*.02;[m.tri(ce+n,P[i],P[(i+1)%8],b,'x') for i in range(8)]
    for k,y in enumerate((-.58,-1.08,-1.56)):
        for a in range(0,360,36): bola(a+18*(k%2)+(0 if k else 18),y,0,_CP,.62)
    for s in(-1,1):
        for k,y in enumerate((-2.12,-2.62)):
            for a in range(0,360,60):
                if abs(V(s*1.0,0,0)[0]+1.1*math.sin(math.radians(a+30*(k%2))))>.35: bola(a+30*(k%2),y,s*1.0,_CL,1.06,.20)
    q=static(m);m=M()   # o laco, com o no na origem
    for s in(-1,1): elipsoide(m,(s*.50,.10,0),(.50,.30,.17),'x',b,5,9,rot('z',s*20));elipsoide(m,(s*.52,.10,.13),(.26,.13,.08),'x',b*.55,4,8,rot('z',s*20));m.quad(V(s*.05,0,.06),V(s*.24,.02,.06),V(s*.56,-.78,.04),V(s*.22,-.84,.04),b*.92,'x');m.quad(V(s*.24,.02,.02),V(s*.05,0,.02),V(s*.22,-.84,.0),V(s*.56,-.78,.0),b*.7,'x')
    elipsoide(m,(0,.05,.10),(.19,.20,.16),'x',b*1.15,5,8);return q,static(m)
def pisca_(u,P,k=5.): return max([0.]+[math.exp(-(u-p)*k)*min(1,(u-p)/.03) for p in P if u>p])   # a luz de cada bip: acende e vai baixando
def calcola(o=(0,0,0),t=0,s=1.,yaw=0,R=None,chato=1.,vento=.10,perigo=0.,laco=0.,infla=0.,pv=None):
    """chato: grossura do pano (1 cheia de ar, .15 estendida). vento: quanto balanca. perigo 0..1: brilha em vermelho. laco: giro do lacinho em graus. infla: + engorda. pv: ponto dela que fica em o (padrao: a cintura; (0,-3.3,0) os babados)"""
    (T,C,E),L=_calcola();T=np.concatenate([T,L[0]@rot('z',laco).T+V(0,-.10,1.02)]);C=np.concatenate([C,L[1]]);E=np.zeros(len(T));y=-T[...,1];k=np.clip(y/3.3,0,1);f=1+infla*np.sin(np.clip(y/3.1,0,1)*math.pi)
    X=T[...,0]*f+vento*np.sin(t*2.3-y*.9)*k**1.5*1.6;Z=T[...,2]*chato*f+vento*np.cos(t*1.9-y*1.1+T[...,0])*k**1.5*1.1;T=np.stack([X,T[...,1],Z],-1)
    if perigo>.01: p=min(1,perigo);C=C*(1-.86*p)+(srgb('#ff1a10')*(.30+.62*C.mean(1,keepdims=True)))*.86*p;E=np.full(len(T),.05+1.0*p)
    p=V(0,0,0) if pv is None else V(*pv);Q=rot('y',yaw) if R is None else R;return ((T-p)*s)@Q.T+V(*o),C,E
def luz_p(p,k,r=7.): return (p[0],p[1],p[2]+1.2,2.3*k,.20*k,.12*k,r)   # a luz vermelha que ela joga em volta
DEITA=rot('x',-90)   # estendida no chao, com a frente para cima e a cintura para o fundo
def no_chao_(o,t,s=1.,yaw=0,perigo=0.,chato=.16,**k): return calcola(V(*o)+V(0,.20*s,0),t,s,R=rot('y',yaw)@DEITA,chato=chato,vento=.03,perigo=perigo,pv=(0,-1.6,0),**k)
def cabide(o,yaw=0,s=1.):
    """cabide de madeira: o gancho na origem, a barra .95 abaixo"""
    return put(_cabide(),o,yaw,s)
@unico
def _cabide():
    m=M();c=srgb('#8a5a34');f=srgb('#a9a6ae');P=[V(.16,-.10,0),V(.20,.10,0),V(.02,.24,0),V(-.17,.10,0),V(-.02,-.10,0),V(0,-.55,0)]
    for a,b in zip(P,P[1:]): d=b-a;box(m,(a+b)/2,(.07,np.linalg.norm(d)+.04,.07),'x',f,align(V(0,1,0),d))
    for s in(-1,1): a,b=V(0,-.52,0),V(s*1.55,-1.02,0);d=b-a;box(m,(a+b)/2,(.20,np.linalg.norm(d)+.1,.16),'x',c,align(V(0,1,0),d))
    return static(m)
# ---- o embrulho com laco
@unico
def _embrulho(cor,fita,w,h):
    c,f=srgb(cor),srgb(fita);m=M();box(m,(0,.05,0),(w,.10,w),'x',c*.7);fundo=static(m);m=M();box(m,(0,h/2,0),(w,h,.09),'x',c);box(m,(0,h/2,.03),(w*.20,h*1.005,.10),'x',f);[m.tri(V(x-.13,h*y,.052),V(x+.13,h*y,.052),V(x,h*y+.22,.052),c*1.3,'x') for x,y in((-w*.32,.22),(w*.32,.22),(-w*.32,.62),(w*.32,.62))];lado=static(m)
    m=M();box(m,(0,.14,0),(w*1.09,.30,w*1.09),'x',c*1.10);box(m,(0,.15,0),(w*.20,.33,w*1.11),'x',f);box(m,(0,.15,0),(w*1.11,.33,w*.20),'x',f);k=w/2.4
    for s in(-1,1): elipsoide(m,(s*.52*k,.62*k,0),(.52*k,.30*k,.22*k),'x',f*1.05,5,9,rot('z',s*24));elipsoide(m,(s*.54*k,.62*k,.17*k),(.27*k,.13*k,.09*k),'x',f*.5,4,8,rot('z',s*24));m.quad(V(s*.06,.40*k,.12),V(s*.30*k,.42*k,.18),V(s*.86*k,.33,.62*k),V(s*.52*k,.33,.80*k),f*.9,'x')
    elipsoide(m,(0,.52*k,.05),(.20*k,.22*k,.20*k),'x',f*1.2,5,8);return fundo,lado,static(m)
def embrulho(o=(0,0,0),yaw=0,s=1.,ab=0.,cor='#c68a3c',fita='#a81e2a',w=2.4,h=1.8,R=None,tampa=None):
    """presente embrulhado, pe na origem. ab 0..1: abre sozinho, a tampa voa para tras e os lados caem. tampa=(x,y,z,giro): a tampa em outro lugar"""
    a,b,c=_embrulho(cor,fita,w,h);L=[a];q=97*livre(rampa(ab,.15,1.))
    for i in range(4): L.append(put(xf(b,rot('x',q)),rot('y',90*i)@V(0,.06,w/2-.05),R=rot('y',90*i)))
    if tampa is None: k=rampa(ab,0,.8);tampa=(0,h+3.2*math.sin(math.pi*min(1,k*.98))*(k>0)-(h-.05)*k*k,-3.0*k,-170*k)
    L.append(put(c,tampa[:3],R=rot('x',tampa[3])));return put(join(*L),o,yaw,s,R)
# ---- a jaula
@unico
def _jaula(r,h,n):
    m=M();c=srgb('#6d6a78');g=srgb('#4c4956')
    for i in range(n): a=2*math.pi*(i+.5)/n;lathe(m,[(0,.13),(h,.13)],'x',c*(1.1 if i%2 else .92),(r*math.sin(a),0,r*math.cos(a)),seg=6)
    for y in(.18,h*.34,h):
        for i in range(24): a,b=[V(r*math.sin(q),y,r*math.cos(q)) for q in(2*math.pi*i/24,2*math.pi*(i+1)/24)];d=b-a;box(m,(a+b)/2,(.42 if y!=h*.34 else .26,np.linalg.norm(d)+.10,.34),'x',g*(1.12 if i%2 else 1.),align(V(0,1,0),d)@rot('y',90))
    for i in range(0,n,2):
        a=2*math.pi*(i+.5)/n;P=[V(r*q*math.sin(a),h+y,r*q*math.cos(a)) for q,y in((1,0),(.86,1.0),(.52,1.9),(.10,2.3))]
        for p,q in zip(P,P[1:]): d=q-p;box(m,(p+q)/2,(.22,np.linalg.norm(d)+.08,.22),'x',c,align(V(0,1,0),d))
    lathe(m,[(h+2.1,.5),(h+2.5,.42),(h+2.7,.12)],'x',g,seg=9)
    for i in range(10): a,b=[V(.62*math.sin(q),h+3.25+.62*math.cos(q),0) for q in(2*math.pi*i/10,2*math.pi*(i+1)/10)];d=b-a;box(m,(a+b)/2,(.18,np.linalg.norm(d)+.06,.18),'x',c,align(V(0,1,0),d))
    return static(m)
def jaula(o=(0,0,0),r=4.2,h=12.,n=16,giro=0.,R=None): return put(_jaula(r,h,n),o,giro,R=R)
# ---- o sujeito de sobretudo: corpo inteiro, chapeu e gola alta, e nada de rosto. As juntas sao as de morador()
TIPOS['golpista']=povo._t('#08070b','#08070b',('#3f374a','#241f2c','#17141d','#2a2533'),'curto','aba',None,'gola',1.06,1.10)
TIPOS['heroi_']=povo._t('#08070b','#08070b',('#34384a','#3a3f55','#20222e','#3a3f55'),'curto',None,None,'casaco',1.10,1.12)
TIPOS['atendente_']=povo._t('#0a090e','#0a090e',('#2c3040','#3a4055','#1a1c26','#3a4055'),'coque',None,None,'camisa',1.,1.04)
TIPOS['criador_']=povo._t('#08070b','#08070b',('#2b2a3a','#34334a','#1b1a26','#34334a'),'curto',None,None,'camisa',1.,1.)
TIPOS['pequeno_']=povo._t('#d8a784','#6b3f26',('#4e7364','#cdb98e','#4c3c34','#7c4a2e'),'baguncado',None,None,'colete',.92,.64,'#4a6a4a',1.08,.14)
def sem_rosto(nome,*a,**k):
    """morador() sem a malha do rosto: quem nao e retratado. Mesmos argumentos e mesma devolucao"""
    q,I_=morador(nome,*a,**k);n=len(povo._corpo(nome)[0]);b=np.ones(len(q[2]),bool);f=n;b[n:n+len(rosto(expr('serio'),0,.2,srgb('#000000'),srgb('#000000'),srgb('#000000'))[0])]=False;return (q[0][b],q[1][b],q[2][b]),I_
def golpista(pose,o=(0,0,0),yaw=0,t=0,s=1.,**k):
    """devolve a malha e I_ (W, g, sp: ponto do peito -> mundo, mao)"""
    k.setdefault('maos','solta');q,I_=sem_rosto('golpista',pose,'neutro',o,yaw,t,s,**k);W=I_['W'];I_['sp']=lambda p:I_['g'](W['spine'][0]@V(*p)+W['spine'][1]);I_['mao']={n:I_['g'](palma(W,n,.1)[0]) for n in 'LR'};return q,I_
def casaco_aberto(I_,t,n=3,perigo=1.,forro='#6a2230'):
    """as duas abas do sobretudo, do peito ate cada mao, com calcolas penduradas no forro. Devolve malha e luzes"""
    m=M();L=[];F=[];c,f=srgb('#3f374a'),srgb(forro);nx,ny=6,7
    for s,N in((-1,'R'),(1,'L')):
        h=I_['mao'][N];a=I_['sp']((s*.62,6.35,.86));dx=h-a;w=np.linalg.norm(dx*[1,0,1]);n_=np.cross(dx*[1,0,1],[0,1,0])*s;n_=n_/(np.linalg.norm(n_)+1e-6);n_=n_ if (rot('y',0)@n_)@(I_['sp']((0,5,3))-I_['sp']((0,5,0)))>0 else -n_
        P=lambda i,j:a+dx*(i/nx)*[1,1-j/ny,1]+V(0,-(a[1]-1.0)*(j/ny),0)+n_*(.13*math.sin(i*2.1+t*1.6)*(j/ny)-.02)+dx*[1,0,1]*(.10*(j/ny)*(i/nx))
        for i in range(nx):
            for j in range(ny): q=[P(i,j+1),P(i+1,j+1),P(i+1,j),P(i,j)];q=q if s>0 else q[::-1];m.quad(*q,f*(1.08 if i%2 else .90),'x',v=.04);m.quad(*[x-n_*.07 for x in q[::-1]],c*.8,'x',v=.04)
        if w>1.1:
            for j in range(n):
                p=P(3.6 if j%2 else 2.6,1.0+1.85*j)+n_*.30;x=perigo*(.72+.28*math.sin(t*5+j*1.7+s));L.append(calcola(p,t+j,.36*min(1,w/2.),yaw=math.degrees(math.atan2(n_[0],n_[2])),chato=.45,perigo=x));F.append(luz_p(p+n_*.7,.42*x,3.6))
    return join(static(m),*L),F
@unico
def cracha(l1='VENDEDOR',l2='DE CALCINHA',w=1.75,h=1.15):
    """cracha de plastico com cordao, centro na origem, frente para +z"""
    m=M();box(m,(0,0,0),(w,h,.07),'x',srgb('#efe9dc'));box(m,(0,h*.38,.012),(w*1.005,h*.26,.075),'x',srgb('#b0242c'));box(m,(0,h/2+.05,0),(.34,.16,.09),'x',srgb('#8d8a94'));return J_(static(m),put(letras(l1,h*.24,.03,'#2a1a20'),(0,-h*.10,.05),0,min(1,w*.90/np.ptp(letras(l1,h*.24,.03,'#2a1a20')[0][...,0]))),put(letras(l2,h*.24,.03,'#2a1a20'),(0,-h*.42,.05),0,min(1,w*.90/np.ptp(letras(l2,h*.24,.03,'#2a1a20')[0][...,0]))))
# ---- a mochila de viagem
@unico
def _mochila(cor):
    m=M();c=srgb(cor);d=srgb('#5a3a26');cl=srgb('#d8c29a')
    lathe(m,[(-1.75,.95),(-1.55,1.18),(.6,1.22),(1.35,1.02),(1.55,.70)],'x',c,seg=12,sz=.66,sx=1.02);lathe(m,[(1.05,1.30),(1.45,1.22),(1.85,.70),(1.92,.05)],'x',c*.78,(0,0,.03),seg=12,sz=.72)
    box(m,(0,-.70,.86),(1.45,1.25,.42),'x',c*1.12,tap=(.92,.8));box(m,(0,-.16,.92),(1.55,.30,.44),'x',c*.8);[box(m,(s*.46,.45,.84),(.18,1.7,.12),'x',d) for s in(-1,1)];[box(m,(s*.46,-.20,1.16),(.26,.26,.08),'x',srgb('#d9a540')) for s in(-1,1)]
    lathe(m,[(-1.35,.44),(1.35,.44)],'x',cl,(0,2.25,.05),rot('z',90),seg=10,cols=[cl]);[lathe(m,[(x-.09,.47),(x+.09,.47)],'x',d,(0,2.25,.05),rot('z',90),seg=10,cap=(0,0)) for x in(-.7,.7)];lathe(m,[(-.35,.20),(.35,.20)],'x',srgb('#8f8a94'),(1.35,-.4,.1),seg=8);return static(m)
def mochila(o=(0,0,0),yaw=0,s=1.,R=None,cor='#5f7a4c'):
    """centro na origem, 4.4 de altura, bolso para +z (nas costas: virar 180)"""
    return put(_mochila(cor),o,yaw,s,R)
def nas_costas(W,cor='#5f7a4c',s=.92): A,b=W['spine'];return put(mochila(cor=cor),A@V(0,5.25,-1.72)+b,s=s,R=A@rot('y',180))
# ---- o camarao cozido de Elden Ring (Boiled Prawn), pela imagem do item no jogo: cauda descascada em arco, a ponta branca e gorda afinando, o meio rosado em aneis e a cauda escura em leque
@unico
def camarao():
    """arco no plano xy, 2.6 de largura, centro na origem"""
    m=M();n=26;K=np.linspace(0,1,n+1);cp=[(0,'#d9cabd'),(.26,'#d8bfb0'),(.42,'#d08f7d'),(.62,'#c4604e'),(.80,'#8c3022'),(1.,'#5c1a12')];cor=lambda k:V(*[np.interp(k,[a for a,_ in cp],[srgb(c)[i] for _,c in cp]) for i in range(3)])
    a=lambda k:math.radians(196-232*k);ce=lambda k:V((1.02-.16*k)*math.cos(a(k)),(.92-.10*k)*math.sin(a(k)),.10*k);r=lambda k:float(np.interp(k,(0,.06,.20,.38,.60,.80,.94,1),(.02,.13,.36,.45,.42,.30,.20,.19)));G_=[]
    for i,k in enumerate(K):
        d=ce(min(1,k+.02))-ce(max(0,k-.02));R=align(V(0,1,0),d);rr=r(k)*(1.07 if i%3==0 and .2<k<.95 else .97);G_.append([ce(k)+R@V(rr*math.sin(q),0,.92*rr*math.cos(q)) for q in(2*math.pi*j/10 for j in range(10))])
    for i in range(n):
        for j in range(10): m.quad(G_[i][j],G_[i][(j+1)%10],G_[i+1][(j+1)%10],G_[i+1][j],cor(K[i])*(.80 if i%3==0 and K[i]>.3 else 1.05),'x',v=.05)
    f=ce(1.);d=ce(1.)-ce(.95);d/=np.linalg.norm(d)
    for g,l in((-46,.62),(0,.72),(46,.62)): e=rot('z',g)@d;spike(m,f-e*.05,f+e*l*.5,.30,'x',srgb('#7a2418'),5,.35);elipsoide(m,f+e*l*.62,(.26,.26,.09),'x',srgb('#6a1d13'),4,7)
    return static(m)
def vaporzinho(o,t,k=1.,s=1.):
    """fumacinha de comida quente"""
    if k<.03: return None
    T=[];n=14
    for j,(dx,h,f) in enumerate(((-.55,2.0,0.),(0,2.7,2.1),(.55,2.2,4.0))):   # tres fios ondulados que sobem
        P=[V(*o)+V(dx*s*.8+.24*s*math.sin(7.5*i/n*h/2.2-t*3.2+f),s*(.35+.80*h*k*i/n),.12*j*s) for i in range(n+1)];w=[.075*s*k*math.sin(math.pi*i/n)**.6 for i in range(n+1)]
        for i in range(n): a,b,c,d=P[i]-V(w[i],0,0),P[i]+V(w[i],0,0),P[i+1]+V(w[i+1],0,0),P[i+1]-V(w[i+1],0,0);T+=[[a,b,c],[a,c,d],[c,b,a],[d,c,a]]
    return np.array(T),np.tile(srgb('#aeb0c8'),(len(T),1)),np.full(len(T),.22)
# ---- ferramentas de quem desconfia. Cabo na origem, ponta para +y
@unico
def graveto(l=5.2):
    m=M();c=srgb('#8a6240');P=[V(0,-.9,0),V(.05,l*.35,.03),V(-.04,l*.7,-.03),V(.03,l,0)]
    for i,(a,b) in enumerate(zip(P,P[1:])): d=b-a;lathe(m,[(-.03,.13-.025*i),(np.linalg.norm(d)+.02,.11-.028*i)],'x',c*(1.05-.06*i),a,align(V(0,1,0),d),seg=6)
    spike(m,(.03,l*.55,0),(.62,l*.72,.1),.07,'x',c,4,1);spike(m,(-.02,l*.74,0),(-.42,l*.88,-.1),.06,'x',c,4,1);return static(m)
@unico
def lupa(r=1.05,dentro='bola'):
    """dentro: 'bola' (a bolinha da calcola aumentada) ou 'olho' (o olho de quem examina, visto do outro lado)"""
    m=M();lathe(m,[(-.9,.17),(.75,.15)],'x',srgb('#6a3a26'),seg=8);lathe(m,[(.72,.12),(1.05,.10)],'x',srgb('#d9a540'),seg=7);o=V(0,1.0+r,0)
    for i in range(20): a,b=[o+r*V(math.sin(q),math.cos(q),0) for q in(2*math.pi*i/20,2*math.pi*(i+1)/20)];d=b-a;box(m,(a+b)/2,(.20,np.linalg.norm(d)+.05,.26),'x',srgb('#d9a540'),align(V(0,1,0),d))
    v=M();C_=[(1.,'#eef2f0',0,0),(.56,BOLA,-.1,-.1)] if dentro=='bola' else [(1.,'#e9b48c',0,0),(.80,'#f6f2ea',0,0),(.48,'#5a2c20',0,0),(.27,'#120c0c',0,0)]
    for z,k in((.03,1),(-.03,-1)):
        for h,(f,c,x,y) in enumerate(C_):
            for i in range(20): a,b=2*math.pi*i/20,2*math.pi*(i+1)/20;w=o+V(x,y,z*(1+.5*h));P=[w,w+f*r*V(math.sin(a),math.cos(a),0),w+f*r*V(math.sin(b),math.cos(b),0)];v.tri(*P[::k],srgb(c),'x')
        q=[o+V(.30,.62,z*3),o+V(.58,.40,z*3),o+V(.66,.50,z*3),o+V(.38,.74,z*3)];v.quad(*q[::k],srgb('#ffffff'),'x')
    return J_(static(m),lum(static(v),.42))
@unico
def tenaz(l=4.4):
    """a pinca comprida"""
    m=M();c=srgb('#a9acb8');[box(m,(s*(.20),l*.45,0),(.13,l,.22),'x',c,rot('z',s*2.4)) for s in(-1,1)];lathe(m,[(-.75,.16),(-.45,.24),(.05,.20)],'x',srgb('#6a3a26'),seg=7);[box(m,(s*.07,l*.97,0),(.12,.5,.34),'x',c*.8) for s in(-1,1)];return static(m)
@unico
def escudo(w=4.4,h=7.2):
    """escudo de torre, pe na origem, frente para +z"""
    m=M();md=srgb('#7a4a2e');f=srgb('#8f8d99');n=7;P=lambda i,y,z=0.:V(w/2*math.sin(math.radians(-62+124*i/n))/math.sin(math.radians(62)),y,.95*math.cos(math.radians(-62+124*i/n))-.9+z)
    for i in range(n):
        for (y0,y1,k) in((0,h*.5,.95),(h*.5,h,1.05)): m.quad(P(i,y0),P(i+1,y0),P(i+1,y1),P(i,y1),md*k*(1.10 if i%2 else .88),'x',v=.05);m.quad(P(i+1,y0,-.16),P(i,y0,-.16),P(i,y1,-.16),P(i+1,y1,-.16),md*.55,'x')
        for y in(.18,h*.5,h-.18): a,b=P(i,y,.02),P(i+1,y,.02);d=b-a;box(m,(a+b)/2,(.40,np.linalg.norm(d)+.05,.20),'x',f*(1.05 if i%2 else .92),align(V(0,1,0),d)@rot('y',90))
    for i in(0,n): box(m,P(i,h/2),(.26,h,.26),'x',f)
    lathe(m,[(0,.92),(.18,.86),(.42,.45),(.50,.05)],'x',srgb('#d9a540'),P(n/2,h*.72,.02),rot('x',90),seg=12);return static(m)
@unico
def capacete():
    """panela de ferro com protetor de nariz, boca na origem: usar com no_chapeu(W,q=capacete(),y=8.45)"""
    m=M();c=srgb('#8d909c');lathe(m,[(-.10,1.46),(.55,1.50),(1.05,1.22),(1.42,.66),(1.55,.06)],'x',c,seg=14,cols=[c*.95,c*1.05,c*1.1,c]);lathe(m,[(-.22,1.52),(.04,1.60),(.14,1.50)],'x',srgb('#5d5f6b'),seg=14,cap=(0,0));box(m,(0,-.28,1.47),(.26,1.0,.16),'x',srgb('#5d5f6b'),rot('x',4));[lathe(m,[(0,.10),(.06,.04)],'x',srgb('#d9a540'),(1.56*math.sin(a),-.05,1.56*math.cos(a)),rot('y',math.degrees(a))@rot('x',90),seg=6) for a in np.linspace(-2.6,2.6,9)];return static(m)
@unico
def _oculos():
    m=M()
    for s in(-1,1):
        o=V(s*.56,0,0);lathe(m,[(-.05,.60),(.26,.56),(.30,.44)],'x',srgb('#6a4630'),o,rot('x',90),seg=14,cap=(0,0));lathe(m,[(.24,.47),(.25,.02)],'x',srgb('#7fd0c4'),o,rot('x',90),seg=14,cap=(0,0));m.quad(o+V(-.22,.05,.27),o+V(-.05,.26,.27),o+V(.04,.20,.27),o+V(-.14,-.02,.27),srgb('#f4fffc'),'x')
    box(m,(0,.02,.10),(.26,.16,.16),'x',srgb('#3a2a22'));return static(m)
def oculos(W=None,o=None,R=None,s=1.): return put(_oculos(),W['head'][0]@V(0,8.02,1.22)+W['head'][1],s=s,R=W['head'][0]) if W is not None else put(_oculos(),o,s=s,R=R)   # oculos de protecao: no rosto de W ou soltos
# ---- medidor de ponteiro
@unico
def _medidor(txt,esq,dir_,r,cor):
    m=M();lathe(m,[(-.35,r*1.14),(.10,r*1.14),(.16,r)],'x',srgb('#5a4a44'),(0,0,0),rot('x',90),seg=24,cols=[srgb('#4a3e3c'),srgb('#b98a3c')]);f=M();lathe(f,[(.17,r),(.175,.01)],'x',srgb('#efe6d2'),(0,0,0),rot('x',90),seg=24);f=lum(static(f),.55);k=M()
    for i in range(11): a=math.radians(-78+15.6*i);R=rot('z',-math.degrees(a));box(k,R@V(0,r*.84,.20),(.05 if i%5 else .09,r*(.13 if i%5 else .22),.04),'x',srgb('#3a2a28') if i<8 else srgb(BOLA),R)
    q=[join(static(m),f),static(k),put(_texto(txt,r*1.55,r*.36,'#3a1d18'),(0,-r*.52,.21))]
    for x,l in((-1,esq),(1,dir_)):
        if l: q.append(put(_texto(l,r*.62,r*.30,cor),(x*r*.52,-r*.12,.21)))
    return join(*q)
def medidor(o,k,txt,esq='',dir_='',r=1.5,cor='#8a1f1f',s=1.,yaw=0):
    """k 0..1: do canto esquerdo ao direito"""
    m=M();R=rot('z',78-156*k);box(m,R@V(0,r*.36,.30),(.11,r*.86,.06),'x',srgb('#1f1a22'),R,(.35,1));lathe(m,[(.20,r*.12),(.40,r*.09)],'x',srgb('#b98a3c'),(0,0,0),rot('x',90),seg=9);return put(join(_medidor(txt,esq,dir_,r,cor),static(m)),o,yaw,s)
@unico
def botao_apagar(txt='APAGAR',r=1.45):
    """(base com a palavra na frente, cogumelo vermelho); pe na origem"""
    m=M();c=srgb('#e3c23c');box(m,(0,.42,0),(4.6,.84,3.3),'x',c);[m.quad(V(-2.3+.78*i,.02,1.66),V(-2.3+.78*i+.36,.02,1.66),V(-2.3+.78*i+.52,.20,1.66),V(-2.3+.78*i+.16,.20,1.66),srgb('#241d1c'),'x',v=0) for i in range(6)];lathe(m,[(.82,r*1.16),(1.0,r*1.12)],'x',srgb('#8d8a94'),seg=18);q=J_(static(m),put(_texto(txt,4.1,.58,'#241014'),(0,.53,1.68)));b=M();v=srgb('#e02418');lathe(b,[(.95,r*.94),(1.35,r),(1.72,r*.86),(1.90,r*.45),(1.94,.02)],'x',v,seg=18,cols=[v*.75,v,v*1.1,v*1.2]);return q,static(b)
@unico
def sineta_():
    m=M();lathe(m,[(0,.72),(.12,.66)],'x',srgb('#4a3426'),seg=12);lathe(m,[(.12,.60),(.36,.56),(.62,.34),(.72,.06)],'x',srgb('#e0b04a'),seg=12);lathe(m,[(.70,.10),(.90,.12),(.96,.02)],'x',srgb('#f0d080'),seg=7);return static(m)
@unico
def espantalho():
    """de bracos abertos na estaca, chapeu mole, sem rosto humano: saco de pano com dois botoes. Pe na origem, 9.5 de altura, frente +z"""
    m=M();w=srgb('#6a4a30');p=srgb('#c9a868');pn=srgb('#7d5a3c');xd=srgb('#9a3a2e');box(m,(0,4.2,0),(.36,8.4,.36),'x',w);box(m,(0,6.2,0),(6.4,.30,.30),'x',w,rot('z',3))
    lathe(m,[(3.4,1.05),(4.4,.95),(6.2,1.25),(6.7,.6)],'x',xd,seg=10,sz=.6);[lathe(m,[(-2.6,.42),(-.2,.52),(.1,.3)],'x',xd*.9,(s*1.0,6.35,0),rot('z',s*92),seg=8) for s in(-1,1)]
    for s in(-1,1): [spike(m,(s*3.5,6.35,0),(s*4.35,6.35+.45*(i-2),.25*(i%2)),.10,'x',p*1.15,4,1) for i in range(5)];[spike(m,(s*.45,3.5,0),(s*(.3+.22*i),2.35-.1*(i%2),.2*(i%2)),.12,'x',p,4,1) for i in range(4)]
    elipsoide(m,(0,7.75,0),(1.0,1.08,.92),'x',p*.92,7,11);lathe(m,[(-.1,.72),(.14,.66)],'x',pn,(0,6.80,0),seg=9)
    for s in(-1,1): lathe(m,[(0,.19),(.08,.17)],'x',srgb('#1c1618'),(s*.36,7.92,.80),rot('x',84),seg=8)
    [box(m,(-.40+.2*i,7.36+.05*abs(i-2),.86),(.06,.24,.06),'x',srgb('#4a2a20'),rot('z',8*(i%2))) for i in range(5)];lathe(m,[(-.05,1.75),(.06,1.80),(.14,1.0),(1.0,.82),(1.35,.2)],'x',pn,(0,8.45,-.05),rot('x',-7)@rot('z',7),seg=12);return static(m)
def feno(o,g,s=1.):
    """bola de feno que rola: g em graus"""
    return put(_feno(),o,s=s,R=rot('z',-g)@rot('x',20))
@unico
def _feno():
    m=M();r=np.random.default_rng(5);c=srgb('#b8935a')
    for i in range(60):
        d=r.normal(size=3);d/=np.linalg.norm(d);e=np.cross(d,r.normal(size=3));e/=np.linalg.norm(e);P=[1.25*r.uniform(.72,1.04)*(d*math.cos(a)+e*math.sin(a)) for a in np.linspace(0,1.9,5)]
        for a,b in zip(P,P[1:]): v=b-a;box(m,(a+b)/2,(.075,np.linalg.norm(v)+.04,.075),'x',c*r.uniform(.65,1.2),align(V(0,1,0),v))
    return static(m)
@unico
def arvore_reino():
    """a arvore dourada gigante no horizonte do reino, no jeito da grande arvore de Elden Ring: tronco de varios fios, raizes abertas e copa larga de luz. 10 de altura, pe na origem; usar longe, com s=8 a 12"""
    m=M();r=np.random.default_rng(3);c=srgb('#ffc24a')
    def fio(P,w0,w1,k):
        for i,(a,b) in enumerate(zip(P,P[1:])): d=b-a;n=len(P)-1;lathe(m,[(-.03,w0+(w1-w0)*i/n),(np.linalg.norm(d)+.03,w0+(w1-w0)*(i+1)/n)],'x',c*k,a,align(V(0,1,0),d),seg=6)
    for i in range(9): a=2*math.pi*i/9;s,q=math.sin(a),math.cos(a);fio([V(1.5*s,-.3,1.5*q),V(.55*s,.55,.55*q),V(.30*s,2.2,.30*q),V(.42*math.sin(a+.7),4.4,.42*math.cos(a+.7))],.17,.20,r.uniform(.55,.8))
    for i in range(16): a=2*math.pi*i/16+r.uniform(-.15,.15);l=r.uniform(1.6,3.6);h=r.uniform(6.2,8.6);p=V(l*math.sin(a),h,l*math.cos(a));fio([V(.25*math.sin(a),4.2,.25*math.cos(a)),V(.45*l*math.sin(a),4.2+(h-4.2)*.62,.45*l*math.cos(a)),p],.16,.05,.8)
    for i in range(64): a=r.uniform(0,6.28);l=3.9*r.random()**.6;h=6.1+3.4*(1-(l/4.1)**2)**.5*r.uniform(.45,1.);elipsoide(m,(l*math.sin(a),h,l*math.cos(a)),(r.uniform(.5,.95),r.uniform(.28,.5),r.uniform(.5,.95)),'x',c*r.uniform(.85,1.25),4,6)
    return lum(static(m),1.35)
# ---- pontos uteis
def ponta(W,n='R',f=0.):
    """ponta do indicador da mao n (de posed()), mais f adiante; e a direcao do dedo"""
    p,d=mao(1 if n=='L' else -1,W['maos'][n])[1][3];R,b=W['hand'+n];return R@(p+d*f)+b,R@d
def sola(W):
    """altura do ponto mais baixo das botas: quem senta ou agacha precisa ficar com isto em 0"""
    return min((W['foot'+n][0]@V(s*.62,0,z)+W['foot'+n][1])[1] for s,n in((1,'L'),(-1,'R')) for z in(-.55,1.3))
def assenta(p,chao=0.):
    """ajusta o bob para a bota encostar no chao, sem entrar nele"""
    q=dict(p,bob=0);q['bob']=chao-sola(mats(q));return q
def toca(pose,P,o=(0,0,0),yaw=0,n='R',dedo=(0,0,1),palma_=(0,-1,0),pose_mao='apontar',modo='ponta',folga=.1):
    """para a mao n chegar no ponto P do mundo: a ponta do indicador (modo 'ponta') ou a palma. Devolve o par de hand= e o de pulso=. dedo e palma_ no espaco do personagem"""
    P=V(*P);T=P.copy();s=1 if n=='L' else -1
    for _ in range(4):
        W=mats(pose,o,yaw);S=W['spine'][0]@V(s*1.12,6.3,0)+W['spine'][1];d=T-S;l=np.linalg.norm(d);T=S+d*min(1,2.44/l);reach(W,n,T);vira(W,n,dedo,palma_);W['maos']={n:dedos(pose_mao)};a=ponta(W,n)[0] if modo=='ponta' else palma(W,n,folga)[0];T=T+(P-a)
    d=T-S;l=np.linalg.norm(d);T=S+d*min(1,2.44/l);R,b=mats(pose,o,yaw)['spine'];return (n,tuple(R.T@(T-b))),(tuple(dedo),tuple(palma_))

@unico
def _dia(n,alto='FALTAM',baixo='DIAS',w=5.2,h=5.6):
    """folha de calendario com um numero grande: o alto na origem"""
    m=M();c,ti,ve=srgb('#e4d8ba'),'#3a261e',srgb('#a3262a');m.quad(V(-w/2,-h,0),V(w/2,-h,0),V(w/2,0,0),V(-w/2,0,0),c,'x',v=.01);m.quad(V(w/2,-h,-.02),V(-w/2,-h,-.02),V(-w/2,0,-.02),V(w/2,0,-.02),c*.72,'x',v=.01);box(m,(0,-.80,.01),(w-.3,1.15,.03),'x',ve);L=[static(m)]
    for tx,y,al,cor,mx in((alto,-.80,.70,'#fbeecb',.80),(str(n),-2.95,2.3,ti,.86),(baixo,-4.85,.72,ti,.60)): q=letras(tx,al,.03,cor);f=min(1,w*mx/np.ptp(q[0][...,0]));L.append(put(q,(0,y-al*f/2,.05),0,f))
    return join(*L)
@unico
def _tabua_dia():
    m=M();box(m,(0,-2.7,-.14),(6.1,6.6,.22),'x',srgb('#7a5236'));box(m,(0,.12,.05),(5.5,.36,.34),'x',srgb('#5a3a28'));[lathe(m,[(-.16,.10),(.16,.10)],'x',srgb('#c9a24a'),(x,.12,.24),rot('x',90),seg=7) for x in(-1.9,1.9)];return static(m)
def calendario_dias(o,x,dias,s=1.,yaw=0,**k):
    """folhinha de parede com numeros. x: quantas folhas ja viraram (0.4: a primeira no meio da virada); dias: lista de numeros"""
    i=min(len(dias)-1,int(x));f=x-i if i<len(dias)-1 else 0;L=[_tabua_dia()]
    if f<=0: L.append(put(_dia(dias[i],**k),(0,0,.06)))
    else:
        L.append(put(_dia(dias[i+1],**k),(0,0,.02)));q=_dia(dias[i],**k);T=q[0].copy();y=T[...,1].copy();z=T[...,2].copy();g=np.clip(-y/5.6,0,1);b=np.radians(sm(f)*172*(.55+.45*g)+26*math.sin(math.pi*f)*g);T[...,1]=y*np.cos(b);T[...,2]=.10-y*np.sin(b)+z*np.cos(b);T[...,1]+=13*max(0,(f-.55)/.45)**2;L.append((T,q[1],q[2]))   # no fim da virada ela sobe e sai do quadro
    return put(join(*L),o,yaw,s)
@unico
def pa():
    """pa de cavar: cabo na origem, lamina para -y (4.6 abaixo)"""
    m=M();c=srgb('#8a5a34');f=srgb('#8f93a0');lathe(m,[(-3.6,.11),(.9,.12)],'x',c,seg=7);box(m,(0,.95,0),(1.0,.20,.22),'x',c*.8);P=[(-.62,-3.4),(.62,-3.4),(.66,-4.5),(0,-5.3),(-.66,-4.5)]
    for z,k in((.06,1),(-.06,-1)): c0=V(0,-4.3,z*2.2);[m.tri(*([c0,V(*P[i],z),V(*P[(i+1)%5],z)][::k]),f*(1. if k>0 else .7),'x') for i in range(5)]
    box(m,(0,-3.3,0),(.36,.5,.26),'x',f*.7);return static(m)
@unico
def _foguete():
    m=M();c=srgb('#d8d2c6');v=srgb('#c2262c');lathe(m,[(0,.55),(.5,.80),(3.4,.80)],'x',c,seg=12);lathe(m,[(3.4,.84),(4.3,.55),(5.2,.04)],'x',v,seg=12);[lathe(m,[(y,.83),(y+.22,.83)],'x',v,seg=12,cap=(0,0)) for y in(.6,2.9)];lathe(m,[(-.35,.62),(.05,.42)],'x',srgb('#4a4650'),seg=10);lathe(m,[(0,.36),(.08,.30)],'x',srgb('#7fd0c4'),(0,2.2,.78),rot('x',90),seg=10)
    for i in range(4): R=rot('y',45+90*i);P=[R@V(.7,1.5,0),R@V(1.6,.2,0),R@V(1.6,-.6,0),R@V(.7,.2,0)];m.quad(*P,v,'x');m.quad(*P[::-1],v*.7,'x')
    return static(m)
def foguete(o,t,fogo_=0.,s=1.,R=None):
    """foguete de brinquedo, pe na origem. fogo_ 0..1: a chama embaixo"""
    q=_foguete();return put(J_(q,fogo(np.random.default_rng(2).normal(0,.16,(22,3))+V(0,-.6,0),t,.62*fogo_,-1.8,2.4,3) if fogo_>.05 else None),o,s=s,R=R)
@unico
def _carrinho():
    m=M();c=srgb('#9a6a3e');f=srgb('#6f6b78');box(m,(0,1.55,0),(3.0,.25,4.4),'x',c);[box(m,(0,2.05+.55*k,2.1),(3.0,.34,.18),'x',c*.9) for k in range(4)];[box(m,(s*1.35,2.8,2.1),(.2,2.7,.24),'x',c*.7) for s in(-1,1)]
    for s in(-1,1): a,b=V(s*1.3,1.6,-2.0),V(s*1.05,4.55,-3.6);d=b-a;box(m,(a+b)/2,(.18,np.linalg.norm(d),.18),'x',c*.8,align(V(0,1,0),d))
    box(m,(0,4.55,-3.6),(2.5,.22,.22),'x',c*.7);return static(m)
@unico
def _roda(r=1.05):
    m=M();f=srgb('#6f6b78');c=srgb('#7a5236')
    for i in range(14): a,b=[r*V(0,math.cos(q),math.sin(q)) for q in(2*math.pi*i/14,2*math.pi*(i+1)/14)];d=b-a;box(m,(a+b)/2,(.24,np.linalg.norm(d)+.06,.18),'x',f,align(V(0,1,0),d))
    for i in range(3): box(m,(0,0,0),(.14,2*r-.1,.16),'x',c,rot('x',60*i))
    lathe(m,[(-.2,.2),(.2,.2)],'x',f,(0,0,0),rot('z',90),seg=8);return static(m)
def carrinho(o,yaw=0,giro=0.,cheio=6,s=1.):
    """carrinho de entregas de duas rodas, frente +z; a barra de empurrar em (0,4.55,-3.6). cheio: quantos embrulhos leva"""
    L=[_carrinho()]+[put(_roda(),(x,1.05,.2),R=rot('x',giro)) for x in(-1.75,1.75)];K=[('#c68a3c','#a81e2a'),('#4f7a86','#e6d8b8'),('#8a3a5a','#e0b04a'),('#7a8a4a','#f0e4c8')]
    for i,(x,y,z,g) in enumerate(((-.70,1.7,.9,6),(.72,1.7,1.0,-8),(-.72,1.7,-.7,-5),(.70,1.7,-.7,9),(-.3,2.95,.7,14),(.35,2.95,-.55,-12),(0,4.2,.2,20))[:cheio]): L.append(put(embrulho(cor=K[i%4][0],fita=K[i%4][1],w=1.9 if i<6 else 1.5,h=1.0,s=.68),(x,y,z),g))
    return put(join(*L),o,yaw,s)
@unico
def plaquinha(txt,w=5.2,h=2.6,cor='#efe6d2',tinta='#b01e26'):
    """cartaz de plateia num cabo de madeira: a mao na origem, o cartaz em cima, frente +z"""
    m=M();lathe(m,[(-1.1,.12),(2.6,.12)],'x',srgb('#8a5a34'),seg=7);box(m,(0,2.2+h/2,.06),(w,h,.14),'x',srgb(cor));[box(m,(0,2.2+h/2+s*(h/2-.08),.09),(w,.16,.16),'x',srgb(tinta)) for s in(-1,1)];[box(m,(s*(w/2-.08),2.2+h/2,.09),(.16,h,.16),'x',srgb(tinta)) for s in(-1,1)];ls=txt.split('\n');return J_(static(m),*[put(_texto(l,w*.84,h*.74/len(ls)*.92,tinta),(0,2.2+h/2+((len(ls)-1)/2-i)*h*.40,.15)) for i,l in enumerate(ls)])
def mascara_heroi(I_,cor='#e6dccb'):
    """venda branca com dois furos escuros sobre o rosto vazio, no estilo capa e espada"""
    W=I_['W'];m=M()
    for s in(-1,1): decal(m,[(s*.02,8.30),(s*.62,8.46),(s*1.12,8.34),(s*1.10,7.86),(s*.60,7.62),(s*.20,7.84),(s*.02,7.98)][::-s],srgb(cor),.06);decal(m,ell(s*.50,8.05,.25,.17,8),srgb('#0a090e'),.09)
    q=np.array(m.t)+V(0,0,.42);A,b=W['head'];return I_['g'](q@A.T+b),np.array(m.c),np.full(len(q),.12)
def capa_de(I_,t,vento=.6,cor='#8a2230'):
    q=cape(I_['W'],t,vento,.3);return I_['g'](q[0]),q[1]*0+srgb(cor)*(.55+q[1].mean(1,keepdims=True)*1.6),q[2]
def no_topo(W,q_k=1.,t=0,s=.80,sobe=0.,perigo=0.,laco=0.,yaw=0.,**k):
    """a calcola escanchada no chapeu dele: uma perna de cada lado da copa. sobe: altura acima do chapeu"""
    A,b=W['head'];p=A@V(0,8.92+1.62,-.05)+b;R=A@rot('y',yaw) if sobe<.05 else mix(rot('y',yaw),A@rot('y',yaw),max(0,1-sobe));u,_,v=np.linalg.svd(R);return calcola(p+V(0,sobe,0),t,s,R=u@v,chato=.92,perigo=perigo,laco=laco,pv=(0,-1.62,0),**k)
def toca_m(nome,pose,P,o=(0,0,0),yaw=0,s=1.,n='R',*a,**k):
    """toca() para quem e feito com morador(), sem_rosto() ou golpista(): conta a altura do tipo e a escala"""
    return toca(pose,(V(*P)-V(*o))/(s*TIPOS[nome]['alt']),(0,0,0),yaw,n,*a,**k)
def fio_(a,b,cai_=1.,w=.09,cor='#2a2530',n=9):
    """fio eletrico frouxo de a ate b"""
    a,b=V(*a),V(*b);P=[a+(b-a)*j/n-V(0,cai_*4*(j/n)*(1-j/n),0) for j in range(n+1)];m=M()
    for p,q in zip(P,P[1:]): d=q-p;lathe(m,[(-.02,w),(np.linalg.norm(d)+.02,w)],'x',srgb(cor),p,align(V(0,1,0),d),seg=6)
    return static(m)
@unico
def pe_de_cabra():
    """pe de cabra: a mao na origem, a ponta para +y (4.2)"""
    m=M();c=srgb('#8c3a34');f=srgb('#a9acb8');P=[V(0,-1.6,0),V(0,3.0,0),V(.10,3.5,0),V(.42,3.95,0),V(.95,4.15,0)]
    for i,(a,b) in enumerate(zip(P,P[1:])): d=b-a;lathe(m,[(-.05,.17),(np.linalg.norm(d)+.05,.17 if i<3 else .08)],'x',c if i<2 else f,a,align(V(0,1,0),d),seg=6)
    return static(m)
@unico
def roupa_cabide(cor='#4a5a78',cor2='#c9a24a',longa=1.):
    """tunica pendurada: a barra do cabide na origem (usar com cabide() .95 acima)"""
    m=M();c=srgb(cor);lathe(m,[(-4.6*longa,1.15),(-2.4,.98),(-.9,1.12),(-.15,1.02),(.10,.42)],'x',c,seg=10,sz=.42);lathe(m,[(-2.55,1.02),(-2.25,1.02)],'x',srgb(cor2),seg=10,sz=.44,cap=(0,0));[lathe(m,[(-2.6,.42),(-.1,.36)],'x',c*.86,(s*1.12,-.18,0),rot('z',s*13),seg=8,sz=.7) for s in(-1,1)];return static(m)
@unico
def guarda_roupa(w=10.6,h=18.,d=5.):
    """guarda-roupa gigante aberto, frente em z=0, com o varao em y=16.2. Cabe um gaveteiro() embaixo"""
    m=M();c=srgb('#6a4632');box(m,(0,h/2,-d),(w,h,.3),'x',c*.45);[box(m,(s*w/2,h/2,-d/2),(.5,h,d),'x',c) for s in(-1,1)];box(m,(0,h+.1,-d/2+.1),(w+1.1,.7,d+.6),'x',c*1.25);box(m,(0,h+.75,-d/2+.1),(w-.6,.6,d-.4),'x',c*1.05);box(m,(0,8.15,-d/2),(w-.4,.3,d),'x',c*.8);lathe(m,[(-w/2+.2,.16),(w/2-.2,.16)],'x',srgb('#b98a3c'),(0,16.2,-1.6),rot('z',90),seg=8)
    return static(m)
@unico
def _tambor():
    m=M();c=srgb('#7c7f8c');lathe(m,[(0,1.15),(.1,1.2),(3.0,1.45),(3.05,1.6),(3.25,1.6)],'x',c,seg=14,cap=(1,0));lathe(m,[(3.2,1.45),(.3,1.1)],'x',c*.35,seg=14,cap=(0,1))
    for i in range(14): a=2*math.pi*i/14;box(m,(1.33*math.sin(a),1.6,1.33*math.cos(a)),(.10,2.7,.08),'x',c*1.25,rot('y',math.degrees(a)))
    return static(m)
def lixeira(o,yaw=0,s=1.): return put(_tambor(),o,yaw,s)
def fantasma(q,k,t,cor='#a9dcff'):
    """a peca vira fantasma: 0 inteira, 1 so uma luz azulada e furadinha"""
    if k<=.01: return q
    q=tint(q,cor,.78*k);q=(q[0],q[1],np.maximum(q[2],(.50+.12*math.sin(t*7))*k));return parcial(q,1-.52*k,5)
def guarda_pedra(pose,o=(0,0,0),yaw=0,t=0,s=1.12,luz_=1.5,**k):
    """guarda de pedra: o cavaleiro gigante em tamanho de gente, todo de rocha, com os olhos acesos. Mesmos argumentos e mesma devolucao de cavaleiro()"""
    k.setdefault('maos','solta');q,I_=povo.cavaleiro(pose,'sereno',o,yaw,t,s,vento=0.,capa_=0.,olhos=luz_,**k);l=q[1].mean(1,keepdims=True);r=np.random.default_rng(4).uniform(.86,1.14,(len(l),1));c=np.where(q[2][:,None]>.3,q[1],srgb('#8b8a92')*(.42+1.9*l)*r);return (q[0],c,q[2]),I_
@unico
def lanterna():
    """lanterna de mao: a mao na origem, a luz para +y"""
    m=M();lathe(m,[(-.95,.20),(.75,.20),(.80,.24)],'x',srgb('#2c2a34'),seg=9);lathe(m,[(.75,.24),(1.25,.44),(1.42,.44)],'x',srgb('#d9a540'),seg=11,cap=(0,0));l=M();lathe(l,[(1.30,.40),(1.32,.38)],'x',srgb('#fff2c8'),seg=11);return join(static(m),lum(static(l),2.2))
@unico
def esteira(w=13.,h=3.2,d=3.):
    """mesa de revista com tapete preto, ao longo de x. Tampo em y=h"""
    m=M();c=srgb('#7c8290');box(m,(0,h/2-.1,0),(w,h-.5,d-.5),'x',c*.8);box(m,(0,h-.18,0),(w+.3,.36,d+.2),'x',c*1.15);box(m,(0,h+.02,0),(w,.08,d-.6),'x',srgb('#26242c'));[box(m,(-w/2+.8+1.3*i,h+.07,0),(.09,.03,d-.62),'x',srgb('#3f3d48')) for i in range(int(w/1.3))];[box(m,(-w/2+1.1+2.2*i,h/2-.1,d/2-.22),(1.8,h-1.1,.1),'x',c*.95) for i in range(int(w/2.2))];return static(m)
@unico
def cordao(x0=-12,x1=12,passo=4.):
    """fila de postes dourados com corda vermelha, ao longo de x em z=0"""
    m=M();n=int((x1-x0)/passo)
    for i in range(n+1): x=x0+i*passo;lathe(m,[(0,.55),(.12,.5),(.2,.12),(3.3,.12)],'x',srgb('#d0a24a'),(x,0,0),seg=9);lathe(m,[(3.3,.24),(3.6,.24),(3.75,.05)],'x',srgb('#e8c26a'),(x,0,0),seg=9)
    for i in range(n):
        P=[V(x0+(i+k/7)*passo,3.2-.75*4*(k/7)*(1-k/7),0) for k in range(8)];[box(m,(a+b)/2,(.20,np.linalg.norm(b-a)+.06,.20),'x',srgb('#a8232c'),align(V(0,1,0),b-a)) for a,b in zip(P,P[1:])]
    return static(m)
@unico
def _parede_luz(w,h):
    m=M();c=srgb('#bfe9ff');[box(m,(s*w/2,h/2,0),(.13,h,.13),'x',c) for s in(-1,1)];[box(m,(0,y,0),(w,.13,.13),'x',c) for y in(.07,h)];l=M()
    [box(l,(x,h/2,0),(.030,h,.03),'x',c) for x in np.linspace(-w/2,w/2,7)[1:-1]];[box(l,(0,y,0),(w,.030,.03),'x',c) for y in np.linspace(0,h,8)[1:-1]];b=M()
    for x,y,k in((-w*.27,h*.70,2.3),(-w*.16,h*.66,1.2),(w*.22,h*.34,1.9)): R=rot('z',-38);box(b,(x,y,.03),(.16,k,.02),'x',srgb('#ffffff'),R)
    return join(lum(static(m),1.1),lum(static(l),.45),lum(static(b),.9))
def parede_luz(o,yaw=0,w=10.,h=13.,toques=()):
    """parede invisivel do jogo: so a moldura, os riscos de brilho e um anel onde alguma coisa bate. toques: [(segundos desde a batida, x, y)] no plano dela"""
    L=[_parede_luz(w,h)]
    for x,a,b in toques:
        if 0<=x<.7:
            m=M()
            for r,k in((.4+4.2*x,1.),(.2+2.6*x,.7)):
                for i in range(22): p,q=[V(a+r*math.cos(g),b+r*math.sin(g),.05) for g in(2*math.pi*i/22,2*math.pi*(i+1)/22)];d=q-p;box(m,(p+q)/2,(.16*k*(1-x/.7)+.02,np.linalg.norm(d)+.03,.05),'x',srgb('#e8f8ff'),align(V(0,1,0),d))
            L.append(lum(static(m),2.4*(1-x/.7)))
    return put(join(*L),o,yaw)
@unico
def etiquetao(txt='ERRO',w=7.4,h=3.7):
    """etiqueta gigante de aviso, frente para +z, centro na origem, com o furo e o barbante em cima"""
    m=M();c=srgb('#f1e8d2');v=srgb('#c4202a');box(m,(0,0,0),(w,h,.42),'x',v);box(m,(0,0,.04),(w-.5,h-.5,.42),'x',c);box(m,(0,h/2+.5,0),(2.2,1.1,.42),'x',v,tap=(.5,1));lathe(m,[(-.24,.26),(.24,.26)],'x',srgb('#2a1a1c'),(0,h/2+.55,0),rot('x',90),seg=10)
    P=[V(0,h/2+.55,.1),V(.3,h/2+1.5,.3),V(-.2,h/2+2.5,.2),V(.25,h/2+3.5,0)];[box(m,(a+b)/2,(.13,np.linalg.norm(b-a)+.06,.13),'x',srgb('#c9ae7c'),align(V(0,1,0),b-a)) for a,b in zip(P,P[1:])]
    return J_(static(m),put(_texto(txt,w*.82,h*.64,'#c4202a'),(0,0,.27)))
@unico
def noite_estrada():
    """estrada de terra que serpenteia ate o horizonte (z de 26 a -90), com capim, pedras e arvores: para uma noite clara"""
    m=ground('#5c6b4a',150,60,12,.20,16);r=np.random.default_rng(9);c=srgb('#a08a6c');P=lambda z:5.5*math.sin((z-2)*.055)*(1 if z<2 else 0)
    for k in range(58):
        z=26-2*k;w=lambda q:3.0+.35*math.sin(q*1.4)
        for s in(-1,1): a,b,d,e=V(P(z),.075,z),V(P(z)+s*w(z),.06,z),V(P(z-2)+s*w(z-2),.06,z-2),V(P(z-2),.075,z-2);m.quad(*((a,b,d,e) if s>0 else (e,d,b,a)),c*r.uniform(.88,1.1),'x')
    from gigantes import tufo,MUSGO,MUSGO2
    for i in range(170):
        z=r.uniform(-70,16);x=P(z)+r.choice([-1,1])*r.uniform(3.9,24);tufo(m,(x,-.2,z),r.uniform(.6,1.5),'x',(MUSGO,MUSGO2,'#8a9a5c')[i%3],4)
    for i in range(30): z=r.uniform(-50,10);x=P(z)+r.choice([-1,1])*r.uniform(3.6,9);rock(m,(x,0,z),r.uniform(.2,.6),'#7a7c86')
    from lugares import arvore
    for i,(x,z,q) in enumerate(((-15,-12,1.5),(17,-17,1.7),(-22,-34,1.9),(24,-40,1.8),(-13,-52,1.6))): arvore(m,(x,-.2,z),q,'#4c6a4a',i)
    return static(m)