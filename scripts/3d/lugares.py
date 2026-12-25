"""Lugares dos videos 3D: praca de vila ensolarada, cidade vista de cima, portao de templo na selva, estrada com muro e rua de hoje a noite.
Desenho original. Cada um devolve malha pronta (e, quando ha janelas, a malha das janelas acesas separada)."""
from pecas import *
G.update(
 dia=dict(sun=(.55,.62,.50),sunc=(1.42,1.06,.68,.6),amb=((.16,.13,.12),(.28,.31,.41)),fog=((.78,.58,.38),.0046,(.15,.29,.54),.95),expo=1.12,bloom=.42),
 tarde=dict(sun=(-.62,.40,.35),sunc=(1.15,.66,.36,.7),amb=((.13,.10,.11),(.22,.21,.30)),fog=((.62,.33,.18),.0068,(.13,.14,.28),.95),expo=1.12,bloom=.5),
 rubro=dict(sun=(.55,.62,.50),sunc=(.92,.46,.32,.6),amb=((.15,.08,.08),(.24,.15,.19)),fog=((.50,.17,.12),.0075,(.15,.06,.10),.95),expo=1.1,bloom=.5),
 deserta=dict(sun=(-.45,.60,-.40),sunc=(.52,.50,.60,.7),amb=((.09,.08,.09),(.17,.17,.22)),fog=((.24,.21,.24),.011,(.08,.085,.13),.9),expo=1.22,bloom=.45),
 selva=dict(sun=(.35,.75,.30),sunc=(.80,.82,.52,.5),amb=((.07,.09,.06),(.15,.20,.17)),fog=((.20,.26,.17),.013,(.10,.17,.17),.92),expo=1.2,bloom=.5),
 hoje=dict(sun=(-.35,.8,.45),sunc=(.24,.30,.52,.5),amb=((.04,.045,.07),(.09,.105,.17)),fog=((.055,.07,.13),.0095,(.014,.018,.045),.92),expo=1.35,bloom=.6))
CASAS=(('#8d8074','#b89f7c','#4a3226','#7c3b2c'),('#847a74','#a98f74','#40291f','#59424a'),('#8f8478','#c2ab88','#523828','#8a4a30'),('#7f7672','#9c8a78','#3d2a24','#4a5058'))
def chao(m,x0,x1,z0,z1,c='#9a8772',w=1.9,seed=3,v=.17,y=0,base=True):
    """pavimento de lajes"""
    r=np.random.default_rng(seed);c=srgb(c);nz=int((z1-z0)/w);nx=int((x1-x0)/w)+1
    for k in range(nz):
        for i in range(nx):
            a=np.array([x0+i*w-(w/2 if k%2 else 0),y+r.uniform(-.03,.05),z0+k*w]);m.quad(a,a+[w-.07,0,0],a+[w-.07,0,w-.07],a+[0,0,w-.07],c*r.uniform(1-v,1+v),'x',v=.03)
    if base: m.quad(np.array([x0-60,y-.14,z0-60]),np.array([x1+60,y-.14,z0-60]),np.array([x1+60,y-.14,z1+60]),np.array([x0-60,y-.14,z1+60]),c*.55,'x')
def varal(m,a,b,n=11,cai_=1.6,cores=('#a8342a','#d9a13c','#d8c6a2','#5f7a78')):
    """bandeirinhas entre dois pontos"""
    a,b=np.array(a,float),np.array(b,float);P=[a+(b-a)*k/n-[0,cai_*4*(k/n)*(1-k/n),0] for k in range(n+1)];d=(b-a)/np.linalg.norm(b-a)
    for i in range(n):
        p,q=P[i],P[i+1];m.quad(p,q,q-[0,.07,0],p-[0,.07,0],srgb('#4a3426'),'x',v=0);c=(p+q)/2;w=np.linalg.norm(q-p)*.36;m.tri(c-d*w,c+d*w,c-[0,1.25,0],srgb(cores[i%len(cores)]),'x')
@unico
def barraca(tipo='pocoes',cor='#a8342a'):
    """barraca de feira de frente para +z, com 6.4 de largura. tipo: pocoes, armas, frutas"""
    r=don.rng;m,l=M(),M();md=srgb('#6b4630')
    for x in(-3,3):
        for z,h in((-1.3,7.6),(1.5,6.6)): box(m,(x,h/2,z),(.28,h,.28),'x',md)
    box(m,(0,2.9,1.0),(6.6,.28,1.9),'x',md*1.3);box(m,(0,1.5,1.7),(6.2,2.6,.16),'x',md*.9)
    for i in range(8): x0,x1=-3.5+i*.875,-3.5+(i+1)*.875;c=srgb(cor) if i%2 else srgb('#d9c8a4');f=lambda x,z,y:np.array([x,y,z]);m.quad(f(x0,-1.7,7.9),f(x1,-1.7,7.9),f(x1,2.6,6.5),f(x0,2.6,6.5),c,'x');m.tri(f(x0,2.6,6.5),f(x1,2.6,6.5),f((x0+x1)/2,2.62,5.8),c*.9,'x');m.tri(f(x0,2.6,6.5),f((x0+x1)/2,2.62,5.8),f((x0+x1)/2,2.6,6.4),c*.9,'x')
    if tipo=='pocoes':
        for i in range(8): x=-2.7+.77*i;c=srgb(('#e2483a','#e8b23a','#6fae5a','#5f8fc0')[i%4]);lathe(l,[(0,.24),(.35,.28),(.55,.10)],'x',c,(x,3.05,.9+.5*(i%2)),seg=6);lathe(m,[(.55,.09),(.78,.10)],'x',srgb('#8a6a44'),(x,3.05,.9+.5*(i%2)),seg=5)
    if tipo=='armas':
        for i in range(5):
            x=-2.4+1.2*i;h=(2.6,2.1,3.0,2.2,2.6)[i];box(m,(x,4.0+h/2,-1.0),(.30,h,.07),'x',srgb('#a7a8b2'),tap=(.4,1));box(m,(x,3.95,-1.0),(.9,.16,.2),'x',srgb('#a8874a'));box(m,(x,3.5,-1.0),(.14,.8,.14),'x',md*.7)
        for x in(-2.,.4): lathe(m,[(-.08,.75),(.08,.6),(.16,.2)],'x',srgb('#7a5a3c') if x<0 else srgb('#5a6a70'),(x,3.15,1.2),seg=8)
    if tipo=='frutas':
        for i in range(3):
            x=-2.1+2.1*i;box(m,(x,3.25,1.0),(1.8,.4,1.4),'x',md*1.5)
            for k in range(7): lathe(m,[(-.24,.1),(0,.27),(.22,.12)],'x',srgb(('#b8412c','#d98a2c','#7f9a44')[i]),(x-.6+.3*(k%5),3.55+.12*(k%2),.6+.22*(k%4)),seg=5)
    a,b=static(m),static(l);b[2][:]=.35;return join(a,b)
def barril(m,o,s=1.):
    lathe(m,[(0,.72*s),(.9*s,.92*s),(1.9*s,.72*s)],'x',srgb('#7a5236'),o,seg=8);[lathe(m,[(y*s,.86*s),((y+.18)*s,.88*s)],'x',srgb('#4b4348'),o,seg=8,cap=(0,0)) for y in(.4,1.25)]
def caixote(m,o,s=1.5,g=0): box(m,np.array(o)+[0,s/2,0],(s,s,s),'x',srgb('#84603c'),rot('y',g));[box(m,np.array(o)+[0,y*s,0],(s*1.06,s*.12,s*1.06),'x',srgb('#5e4028'),rot('y',g)) for y in(.12,.88)]
def fonte(m,l,o):
    """fonte redonda com um sol no alto"""
    o=np.array(o,float);p=srgb('#a3978a');lathe(m,[(0,4.6),(1.5,4.5),(1.7,4.8),(1.9,4.7),(1.9,4.0),(1.2,3.9)],'x',p,o,seg=14);lathe(m,[(1.45,0),(1.46,3.98)],'x',srgb('#5f97a4'),o,seg=14,cap=(0,0));lathe(m,[(1,.9),(3.2,.6),(4.4,.55),(4.8,1.9),(5.1,2.0),(5.1,1.6)],'x',p*1.06,o,seg=10);lathe(m,[(4.9,0),(4.92,1.6)],'x',srgb('#6fa6b0'),o,seg=10,cap=(0,0));lathe(m,[(4.9,.4),(7.0,.3)],'x',p,o,seg=7)
    c=o+[0,8.0,0];g=srgb('#d79a34');lathe(m,[(-.2,.85),(.2,.85)],'x',g,c,rot('x',90),seg=12)
    for i in range(10): a=i*math.pi/5;d=np.array([math.cos(a),math.sin(a),0]);spike(m,c+d*.8,c+d*(1.55+.2*(i%2)),.42,'x',g*1.05,4,.35)
def agua(o,t,n=26):
    """fios de agua da fonte"""
    o=np.array(o,float);T=[]
    for i in range(n):
        a=2*math.pi*(i%6)/6+.3;k=(t*1.25+i/n*5)%1;r=1.9+1.5*k;y=5.0+.5*k-3.9*k*k;s=.10;p=o+[r*math.sin(a),y,r*math.cos(a)];T.append([p+[-s,0,0],p+[s,0,0],p+[0,s*3.2,0]])
    return np.array(T),np.tile(srgb('#bfe0e4'),(n,1)),np.full(n,.7)
FONTE_=np.array([9.5,0,-17.])
@unico
def praca():
    """praca de vila cercada de sobrados: centro livre com raio de uns 22, fonte em FONTE_, barracas nos lados, torres ao fundo. (malha, janelas acesas)"""
    r=don.rng;m,l=M(),M();chao(m,-46,46,-46,46);L=[];Z=[];b=srgb('#7f6d5c')
    for R_ in(10.5,11.6):   # anel de pedra escura no meio
        for i in range(40): a=2*math.pi*i/40;box(m,(R_*math.sin(a),.03,R_*math.cos(a)),(1.5,.12,.9),'x',b*r.uniform(.85,1.15),rot('y',math.degrees(a)))
    P_=[(-25.5,-33,0),(-14.6,-34,0),(14.6,-34,0),(25.5,-33,0)]+[(-34,z,90) for z in(-21,-10,1,12,23)]+[(34,z,-90) for z in(-21,-10,1,12,23)]+[(x,36,180) for x in(-24,-13,13,24)]
    for i,(x,z,g) in enumerate(P_): q=casa(10.2,(15,17.5,14,19)[(i*3+i//5)%4],i*5+3,1,CASAS[(i*7+i//4)%4],.22);L.append(put(q[0],(x,0,z),g));Z+=[put(q[1],(x,0,z),g)] if len(q[1][2]) else []
    for i in range(14): a=2*math.pi*i/14+.2;x,z=62*math.sin(a),62*math.cos(a);q=casa(10.2,(19,23,17)[i%3],i*3+41,0,CASAS[i%4],.2);L.append(put(q[0],(x,0,z),math.degrees(a)+180));Z+=[put(q[1],(x,0,z),math.degrees(a)+180)] if len(q[1][2]) else []
    for x,z,h,w,s in((-9,-92,58,5.4,3),(7,-98,74,6.6,5),(20,-90,50,5,9),(-24,-96,44,5,7),(70,-40,40,5,11),(-72,-30,44,5,13),(30,88,48,5,5),(-14,92,56,6,7)): torre(m,x,z,h,w,s,'#a08f86')
    fonte(m,l,FONTE_)
    for x,z,g,tp,c in((-20,-20,40,'pocoes','#a8342a'),(-24,-6,80,'frutas','#c98a30'),(24,-3,-84,'armas','#4f6f74'),(22,9,-96,'pocoes','#a8342a'),(-24,9,96,'armas','#8a5a30')): L.append(put(barraca(tp,c),(x,0,z),g))
    for x,z,s in((-17,-25,1),(-15.6,-26.4,1),(17.4,-26,1.05),(27,5,.95),(-27,2,1),(-26,15.5,1.05)): barril(m,(x,0,z),s)
    for x,z,s,g in((-28,-14,2,10),(-28,-14,0,0),(26,-13,2.1,30),(27.5,-15,1.6,60),(26,16,2,15),(-20,24,2,40)):
        if s: caixote(m,(x,0,z),s,g)
    for a,b_ in(((-28,14,-14),(28,13,-18)),((-28.5,13,-2),(9,13.5,-28.5)),((-9.5,14,-28.5),(28.5,13,4)),((-28,13.5,27),(28,14,28))): varal(m,a,b_,17,3.2)
    for x in(-9.4,9.4): lathe(m,[(0,.42),(.5,.42),(.6,.2),(7.6,.16)],'x',srgb('#4a4046'),(x,0,-27),seg=6);box(m,(x,8.1,-27),(.9,1.1,.9),'x',srgb('#4a4046'),tap=(.7,.7));box(l,(x,8.05,-27),(.62,.8,.94),'x',srgb('#ffc266'))
    w=static(l);w[2][:]=1.5;return join(static(m),*L),join(*Z,w)
# ---- a cidade inteira, vista de cima
QUADRA=15.
@unico
def cidade_alta(n=9):
    """quarteiroes de casinhas em volta de uma praca; ruas livres de QUADRA em QUADRA. Uma pessoa aqui tem uns 1.6 de altura"""
    r=don.rng;m=M();g=srgb('#a3907a');R_=n*QUADRA*.62;chao(m,-R_,R_,-R_,R_,'#a08d78',3.6,5,.10)
    T_=[srgb(c) for c in('#8a4632','#9a5636','#6a4a4c','#7a5a44','#a0623c','#5a5a64')]
    for i in range(-n//2,n//2+1):
        for k in range(-n//2,n//2+1):
            if abs(i)<=0 and abs(k)<=0: continue
            c=np.array([i*QUADRA,0,k*QUADRA])
            if math.hypot(i,k)>n*.60: continue
            for a in(-1,1):
                for b in(-1,1):
                    if r.random()<.10: continue
                    w,d,h=r.uniform(3.8,4.8),r.uniform(3.8,4.8),r.uniform(3.2,6.6);o=c+[a*2.65,0,b*2.65];gi=0 if r.random()<.5 else 90;q=srgb(('#b89f7c','#a98f74','#c2ab88','#9c8a78')[r.integers(4)]);t_=T_[r.integers(6)]*r.uniform(.85,1.15);box(m,o+[0,h/2,0],(w,h,d),'x',q)
                    Q=rot('y',gi);w2,d2=(w,d) if gi==0 else (d,w);f=lambda x,y,z:o+Q@np.array([x,y,z])
                    for s in(-1,1): m.quad(f(-w2/2-.3,h-.1,s*(d2/2+.45)),f(w2/2+.3,h-.1,s*(d2/2+.45)),f(w2/2+.3,h+d2*.55,0),f(-w2/2-.3,h+d2*.55,0),t_*(1 if s>0 else .8),'x')
                    for s in(-1,1): m.tri(f(s*w2/2,h-.1,-d2/2),f(s*w2/2,h-.1,d2/2),f(s*w2/2,h+d2*.5,0),q*.9,'x')
    a0=R_*.98   # muralha
    for i in range(20): a=2*math.pi*i/20;p=np.array([a0*math.sin(a),0,a0*math.cos(a)]);box(m,p+[0,3.5,0],(a0*.33,7,2.4),'x',srgb('#8f8276'),rot('y',math.degrees(a)));lathe(m,[(0,2.6),(9,2.3),(9.1,2.9),(10.4,2.9)],'x',srgb('#9a8d80'),p+rot('y',9)@p*0,seg=8)
    return static(m)
@unico
def ruas(n=9,por=4,seed=4):
    """pontos soltos nas ruas de cidade_alta: posicao e distancia ate a praca"""
    r=np.random.default_rng(seed);P=[]
    for i in range(-n//2,n//2+2):
        for k in range(-n//2*4,n//2*4+4):
            for ho in(0,1):
                for _ in range(por):
                    a=(i-.5)*QUADRA+r.uniform(-1.6,1.6);b=k*QUADRA/4+r.uniform(-1.8,1.8);p=(a,b) if ho else (b,a)
                    if math.hypot(*p)<n*QUADRA*.57: P.append(p)
    for _ in range(42): a=r.uniform(0,6.28);d=5.6*r.random()**.5;P.append((d*math.cos(a),d*math.sin(a)))
    P=np.array(P);return P,np.hypot(P[:,0],P[:,1])
# ---- portao do templo na selva
def folhona(m,o,g,l=6.,w=1.5,c='#4c6e35',cai_=.5):
    """folha comprida que nasce em o, na direcao g (graus), e curva para baixo"""
    o=np.array(o,float);d=np.array([math.sin(math.radians(g)),0,math.cos(math.radians(g))]);n=np.array([d[2],0,-d[0]]);c=srgb(c);P=[o+d*l*k+[0,l*(.55*k-(.55+cai_)*k*k),0] for k in(0,.35,.7,1)];W_=(.15,w*.5,w*.4,.02)
    for i in range(3):
        for s in(-1,1): m.quad(P[i],P[i+1],P[i+1]+n*s*W_[i+1]+[0,-.10*l*.3,0],P[i]+n*s*W_[i]+[0,-.05,0],c*(1.1 if s>0 else .8),'x',v=.06)
def palmeira(m,o,h=16,seed=0,c='#4c6e35'):
    r=np.random.default_rng(seed);o=np.array(o,float);q=np.array([r.uniform(-1.5,1.5),h,r.uniform(-1.5,1.5)]);R=align(np.array([0,1.,0]),q);lathe(m,[(0,.75),(h*.5,.5),(h,.42)],'x',srgb('#5a4634'),o,R,seg=6)
    for i in range(8): folhona(m,o+q,i*45+r.uniform(-14,14),r.uniform(5,7.5),2.0,c,r.uniform(.5,.9))
@unico
def templo():
    """portao de um templo antigo na selva: a porta escura fica em z=0, com 7 de largura e 11 de altura; a saida e para +z, por um caminho de lajes. (malha, runas acesas)"""
    r=don.rng;m,l=M(),M();g=ground('#4a5236',80,40,6,.5,9);pd=srgb('#6f7462');mu=srgb('#5a6a42')
    for k in range(22):
        for i in range(-3,3): 
            if r.random()<.9: a=np.array([i*1.9+(.8 if k%2 else 0),r.uniform(.02,.10),k*1.95+.6]);m.quad(a,a+[1.8,0,0],a+[1.8,0,1.82],a+[0,0,1.82],srgb('#8a8570')*r.uniform(.75,1.12),'x',v=.04)
    blocos(m,-24,24,0,15,0,pd,5,(-3.6,3.6,0,11),(1.9,2.6),(2.6,4.6),.07)
    for s in(-1,1): box(m,(s*14,7.4,-3.2),(20.6,14.8,6),'x',pd*.55)
    box(m,(0,13,-3.2),(9,4,6),'x',pd*.5);es=srgb('#141012')   # corredor escuro
    for s in(-1,1): m.quad(np.array([s*3.9,0,-.3]),np.array([s*3.9,0,-16]),np.array([s*3.9,12,-16]),np.array([s*3.9,12,-.3]),pd*.32,'x')
    m.quad(np.array([-4,0,-16.]),np.array([4,0,-16.]),np.array([4,12,-16.]),np.array([-4,12,-16.]),es*.4,'x');m.quad(np.array([-4,11.4,-.3]),np.array([4,11.4,-.3]),np.array([4,11.4,-16.]),np.array([-4,11.4,-16.]),es,'x');m.quad(np.array([-4,.03,.5]),np.array([4,.03,.5]),np.array([4,.03,-16.]),np.array([-4,.03,-16.]),pd*.45,'x')
    for i,(w,h) in enumerate(((40,6),(30,6),(20,6),(11,5))): y=15+sum((6,6,6,5)[:i]);blocos(m,-w/2,w/2,y,y+h,-4-4*i,pd*(1.05-.05*i),9+i,None,(1.9,2.6),(2.8,4.6),.07);box(m,(0,y+h/2,-14-2*i),(w,h,19-3*i),'x',pd*.75)
    for s in(-1,1):   # umbrais, com chifres de pedra e tochas de pedestal
        box(m,(s*4.6,5.6,.5),(2.0,11.2,1.8),'x',pd*1.15,tap=(.9,.9));lathe(m,[(0,1.3),(2.4,.8),(3.4,1.3),(3.8,1.1)],'x',pd*1.1,(s*8.5,0,4),seg=7)
        for k in range(3): box(l,(s*4.6,3.2+2.5*k,1.42),(.7,.22,.1),'x',srgb('#ff4a22'),rot('z',s*24));box(l,(s*4.6,2.75+2.5*k,1.42),(.5,.2,.1),'x',srgb('#ff4a22'),rot('z',-s*24))
    box(m,(0,12.0,.6),(12.6,2.0,2.2),'x',pd*1.2);q=np.array([0,14.6,1.2])
    for s in(-1,1): spike(m,q+[s*2.6,-1.2,0],q+[s*5.6,3.0,-.2],1.5,'x',pd*1.25,5,.6);box(l,(s*1.35,14.4,2.05),(1.1,.5,.2),'x',srgb('#ff4a22'),rot('z',s*18))
    box(m,(0,14.6,.9),(5.4,3.4,2.0),'x',pd*1.12,tap=(.75,.8));spike(m,q+[0,-1.8,.9],q+[0,-3.6,1.5],.9,'x',pd*1.3,4,.6)
    for i in range(26): x=r.uniform(-20,20);y=r.uniform(9,16);h=r.uniform(2.5,8);x=x if abs(x)>4 else math.copysign(5.5,x);[box(m,(x+.1*math.sin(k*2),y-k*h/5-h/10,.42+.05*k),(.22,h/5,.12),'x',mu*r.uniform(.8,1.3)) for k in range(5)];[folhona(m,(x,y-h*q_,.4),r.uniform(-60,60),.9,.5,'#5f7f3c') for q_ in(.3,.7)]
    for i,(x,z,h) in enumerate(((-15,6,19),(16,7,21),(-20,16,17),(21,18,19),(-14,27,16),(17,30,18),(-27,3,25),(28,2,24),(-26,34,20),(27,42,20),(-13,44,17),(13,47,19))): palmeira(m,(x,-.5,z),h,i,('#4c6e35','#3f6038','#5a7a38')[i%3])
    for i in range(60):
        x=r.uniform(7,24)*(1 if i%2 else -1);z=r.uniform(2,48);[folhona(m,(x,-.2,z),k*72+r.uniform(0,40),r.uniform(1.8,3.6),1.1,('#4c6e35','#3f6038','#6a8a3c')[i%3],.5) for k in range(4)]
    for i in range(14): rock(m,(r.uniform(6,16)*(1 if i%2 else -1),-.1,r.uniform(2,40)),r.uniform(.4,1.4),'#62685a')
    b=static(l);b[2][:]=1.7;return join(static(g),static(m)),b
# ---- estrada fora da cidade
def arvore(m,o,s=1.,c='#5f7a3a',seed=0):
    r=np.random.default_rng(seed);o=np.array(o,float);lathe(m,[(-.5,.55*s),(4*s,.38*s)],'x','wood',o,seg=6)
    for k in range(4): a=k*2.1+r.uniform(0,1);q=o+[1.4*s*math.sin(a)*(k<3),(5.0+.7*k)*s,1.4*s*math.cos(a)*(k<3)];w=r.uniform(1.9,2.5)*s;lathe(m,[(-.8*w,.35*w),(-.2*w,w),(.45*w,.8*w),(.9*w,.15*w)],'x',srgb(c)*r.uniform(.85,1.2),q,eul(0,r.uniform(0,90),0),seg=7)
@unico
def estrada():
    """campo aberto: a cidade murada fica em z=-46, com o portao em x=0; a estrada de terra vem ate z=40; um murinho de pedra corta em z=14, a direita (x de 4 a 26). (malha, janelas)"""
    r=don.rng;m,l=M(),M();g=ground('#7d7d46',120,54,8,.35,7);pd=srgb('#9a8d80')
    for k in range(46):
        for s in(-1,1): z=-44+k*2;w=lambda q:3.6+.5*math.sin(q*1.3);m.quad(np.array([0,.07,z]),np.array([s*w(z),.05,z]),np.array([s*w(z+2),.05,z+2]),np.array([0,.07,z+2]),srgb('#a5865e')*r.uniform(.86,1.1),'x')
    for s in(-1,1): blocos(m,*sorted((s*5,s*70)),0,13,-46,pd,3+s,None,(1.8,2.4),(3,5),.06);box(m,(s*37.5,6.4,-48.2),(65,12.8,4),'x',pd*.6);[box(m,(s*(7+4*i),13.8,-46.4),(2,1.8,1.4),'x',pd) for i in range(16)];lathe(m,[(0,4),(19,3.6),(19.2,4.5),(22,4.5)],'x',pd*1.05,(s*8.4,0,-46),seg=9);lathe(m,[(22,4.7),(31,.1)],'x',srgb('#8a4632'),(s*8.4,0,-46),seg=9);box(l,(s*8.4,12,-42.4),(1.1,2.4,.2),'x',srgb('#ffb455'))
    box(m,(0,15.5,-46.5),(12,5,3),'x',pd);
    H_=[put(casa(10.2,h,i*7+2,1,CASAS[i],.4)[0],(x,0,-66),g) for i,(x,h,g) in enumerate(((-9.6,15,14),(1.2,17.5,0),(11.6,14,-14)))]   # vistos pelo portao
    for i in range(24): x=r.uniform(-46,46);h=r.uniform(16,30);w=r.uniform(6,10);z=-56-r.uniform(0,24);c=CASAS[r.integers(4)];box(m,(x,h/2,z),(w,h,w),'x',srgb(c[1]));[m.quad(np.array([x-w*.58,h-.2,z+s*w*.6]),np.array([x+w*.58,h-.2,z+s*w*.6]),np.array([x+w*.58,h+w*.6,z]),np.array([x-w*.58,h+w*.6,z]),srgb(c[3])*(1.1 if s>0 else .8),'x') for s in(-1,1)];m.tri(np.array([x-w/2,h-.2,z+w/2]),np.array([x-w/2,h-.2,z-w/2]),np.array([x-w/2,h+w*.55,z]),srgb(c[1]),'x');m.tri(np.array([x+w/2,h-.2,z+w/2]),np.array([x+w/2,h-.2,z-w/2]),np.array([x+w/2,h+w*.55,z]),srgb(c[1]),'x');box(l,(x+r.uniform(-1,1)*w*.25,h*.72,z+w/2+.05),(1.1,1.8,.1),'x',srgb('#ffb455'))
    for x,z,h,w,s in((-12,-96,60,5.4,3),(9,-100,76,6.6,5),(26,-92,52,5,9)): torre(m,x,z,h,w,s,'#a08f86')
    for i in range(14):   # murinho
        for k in range(3): box(m,(4.6+1.6*i+(.8 if k%2 else 0),.7+1.35*k,14+r.uniform(-.1,.1)),(1.55,1.3,1.5),'x',srgb('#8f8577')*r.uniform(.8,1.15),rot('y',r.uniform(-4,4)))
    for i,(x,z) in enumerate(((-16,4),(-24,-14),(22,-10),(30,6),(-32,18),(-19,28),(34,-26),(-38,-22),(27,30),(-46,2),(46,16))): arvore(m,(x,-.3,z),r.uniform(1.1,1.7),('#6f7f38','#8a7a34','#5f7a3a')[i%3],i)
    for i in range(70): x=r.uniform(6,40)*(1 if i%2 else -1);z=r.uniform(-34,38);[spike(m,(x+.25*k,0,z),(x+.25*k+r.uniform(-.4,.4),r.uniform(.8,1.7),z+r.uniform(-.3,.3)),.22,'x',srgb('#8f8f4a'),3,.4) for k in range(3)]
    b=static(l);b[2][:]=1.4;return join(static(g),static(m),*H_),b
# ---- rua de hoje, a noite, vazia
JX,JY=7.0,8.4      # espacamento das janelas
@unico
def predio(nx=5,ny=4,seed=0,cor='#5a4a4c',furos=()):
    """fachada de predio comum no plano z=0, centrada em x=0: nx por ny janelas (3.4 x 4.6). furos: janelas (ix,iy) abertas para um comodo montado atras. Devolve (parede, vidros acesos, lista de centros)"""
    r=np.random.default_rng(seed);m,l=M(),M();c=srgb(cor);w,h=nx*JX,ny*JY+3.4;X=[(i-(nx-1)/2)*JX for i in range(nx)];Y=[6.6+k*JY for k in range(ny)];a,b=1.7,2.3
    for k in range(ny+1):   # faixas horizontais e colunas: deixam os vaos das janelas
        y0=0 if k==0 else Y[k-1]+b;y1=Y[k]-b if k<ny else h;n=max(1,int(round((y1-y0)/1.3)))
        for q in range(n): m.quad(*[np.array(p) for p in((-w/2,y0+(y1-y0)*q/n,0),(w/2,y0+(y1-y0)*q/n,0),(w/2,y0+(y1-y0)*(q+1)/n,0),(-w/2,y0+(y1-y0)*(q+1)/n,0))],c*r.uniform(.9,1.08),'x',v=.02)
    for k in range(ny):
        xs=[-w/2]+sum([[x-a,x+a] for x in X],[])+[w/2]
        for q in range(0,len(xs),2): m.quad(*[np.array(p) for p in((xs[q],Y[k]-b,0),(xs[q+1],Y[k]-b,0),(xs[q+1],Y[k]+b,0),(xs[q],Y[k]+b,0))],c*r.uniform(.9,1.08),'x',v=.02)
    C_=[]
    for i,x in enumerate(X):
        for k,y in enumerate(Y):
            o=np.array([x,y,0]);C_.append(o);mo=srgb('#cbb9a4')*.75
            for s in(-1,1): box(m,o+[s*(a+.12),0,.12],(.26,2*b+.5,.36),'x',mo);box(m,o+[0,s*(b+.12),.12],(2*a+.5,.26,.36),'x',mo);m.quad(o+[s*a,-b,0],o+[s*a,-b,-.8],o+[s*a,b,-.8],o+[s*a,b,0],c*.6,'x')
            box(m,o+[0,-b-.30,.42],(2*a+.9,.24,.9),'x',mo*1.1)
            if (i,k) in furos: continue
            ac=r.random()<.30;box(l if ac else m,o+[0,0,-.55],(2*a,2*b,.1),'x',srgb(('#ffb861','#ff9f48','#ffd08a')[r.integers(3)]) if ac else srgb('#1b2030'));box(m,o+[0,0,-.40],(.14,2*b,.14),'x',mo);box(m,o+[0,.6,-.40],(2*a,.14,.14),'x',mo)
            if ac:
                for s in(-1,1): box(m,o+[s*1.25,0,-.42],(.85,2*b,.06),'x',srgb('#8a4a3a')*r.uniform(.6,1.2))
    box(m,(0,h+.3,.3),(w+1,.9,1.6),'x',c*1.25);box(m,(0,h/2,-9),(w,h,7),'x',c*.35);q=static(l);q[2][:]=1.35;return static(m),q,C_
@unico
def rua_hoje():
    """rua vazia entre predios: fachada principal no fundo (z=-14) e calcadas; bicicleta e postes. (malha, luzes)"""
    r=don.rng;m,l=M(),M();a_=srgb('#34343e')
    m.quad(np.array([-80,-.02,-80]),np.array([80,-.02,-80]),np.array([80,-.02,60]),np.array([-80,-.02,60]),a_,'x')
    for i in range(-20,20): box(m,(i*4.0,.18,-11),(3.92,.4,6),'x',srgb('#66605f')*r.uniform(.85,1.12));m.quad(*[np.array(p) for p in((i*4.+.4,.02,4),(i*4.+2.6,.02,4),(i*4.+2.6,.02,4.4),(i*4.+.4,.02,4.4))],srgb('#a89a72'),'x')
    for x in(-19,3,25): lathe(m,[(0,.45),(.6,.4),(.7,.18),(13,.14)],'x',srgb('#26242c'),(x,.3,-8.6),seg=6);box(m,(x,13.2,-7.6),(.3,.3,2.4),'x',srgb('#26242c'));lathe(m,[(12.4,.8),(13.1,.3)],'x',srgb('#26242c'),(x,0,-6.5),seg=8);lathe(l,[(12.2,.55),(12.42,.6)],'x',srgb('#ffcf8a'),(x,0,-6.5),seg=8)
    q=static(l);q[2][:]=2.6;return static(m),q
# ---- gabinete, tampo de mesa e o quarto atras de uma janela
@unico
def gabinete():
    """sala de estudo: assoalho, estantes de livros, janela redonda. A mesa fica por conta de quem usa"""
    r=don.rng;m=M();
    for i in range(-10,11): box(m,(i*1.9,-.2,0),(1.84,.4,34),'x',srgb('#5a3c2a')*r.uniform(.75,1.1))
    box(m,(0,12,-11),(44,26,1),'x',srgb('#4a3a36'))
    for x0 in(-15,-5.4,5.4,15):
        for y in(0,4.2,8.4,12.6): box(m,(x0,y+.2,-9.6),(8.8,.4,2.4),'x',srgb('#5e3d28'))
        for s in(-1,1): box(m,(x0+s*4.4,8.4,-9.6),(.5,17,2.6),'x',srgb('#523422'))
        for y in(.4,4.6,8.8):
            x=x0-4.0
            while x<x0+3.8:
                w=r.uniform(.35,.75);h=r.uniform(2.3,3.4)
                if r.random()<.86: box(m,(x+w/2,y+h/2,-9.3),(w*.94,h,1.6),'x',srgb(('#7a2f28','#8a6a3a','#3f5a52','#4a4466','#6a4a34','#a08a62')[r.integers(6)])*r.uniform(.7,1.1),rot('z',r.uniform(-3,3)))
                x+=w
    return static(m)
def tampo(o,w,d,h=4.,c='#6a4630'):
    m=M();o=np.array(o,float)
    for i in range(5): box(m,o+[(i-2)*w/5,h-.18,0],(w/5-.05,.36,d),'x',srgb(c)*don.rng.uniform(.85,1.15))
    for x in(-1,1):
        for z in(-1,1): box(m,o+[x*(w/2-.4),(h-.3)/2,z*(d/2-.4)],(.42,h-.3,.42),'x',srgb(c)*.75)
    return static(m)
@unico
def comodo(cor='#b8794a',porta=0):
    """quarto atras de uma janela, com o centro da janela na origem e o fundo em z=-6"""
    m=M();c=srgb(cor);b=3.6;x=3.3;f=-3.55
    m.quad(V(-x,f,-6),V(x,f,-6),V(x,b,-6),V(-x,b,-6),c,'x');[m.quad(V(s*x,f,-.8),V(s*x,f,-6),V(s*x,b,-6),V(s*x,b,-.8),c*.8,'x') for s in(-1,1)];m.quad(V(-x,f,-.8),V(x,f,-.8),V(x,f,-6),V(-x,f,-6),srgb('#6a4630'),'x');m.quad(V(-x,b,-.8),V(x,b,-.8),V(x,b,-6),V(-x,b,-6),c*.6,'x');box(m,(0,f+.3,-5.9),(6.6,.5,.2),'x',c*.55)
    if porta: box(m,(1.5,-1.0,-5.95),(2.3,5.0,.2),'x',srgb('#1a1620'));[box(m,(1.5+s*1.25,-1.0,-5.9),(.25,5.2,.3),'x',srgb('#e2cfae')) for s in(-1,1)];box(m,(1.5,1.6,-5.9),(2.75,.25,.3),'x',srgb('#e2cfae'));box(m,(3.0,-1.0,-4.9),(.16,4.9,2.2),'x',srgb('#8a5a3a'),rot('y',12))
    else: box(m,(-1.6,.9,-5.9),(1.5,1.9,.12),'x',srgb('#4a3426'));box(m,(-1.6,.9,-5.82),(1.2,1.6,.1),'x',srgb('#7f9a8a'))
    return static(m)
def abajur(o,t=0): m=M();o=V(*o);lathe(m,[(0,.35),(.12,.32),(.18,.07),(1.5,.06)],'x',srgb('#4a3426'),o,seg=7);l=M();lathe(l,[(1.3,.62),(2.15,.36)],'x',srgb('#ffd08a'),o,seg=9);b=static(l);b[2][:]=1.6;return join(static(m),b)
def pano_janela(x0,x1,t,c='#8a3a30',v=0,z=-.95):
    m=M();n=max(3,int(abs(x1-x0)/.28));k=srgb(c)
    for i in range(n): a,b=x0+(x1-x0)*i/n,x0+(x1-x0)*(i+1)/n;w=lambda x,y:V(x+v*(1-y)*.9*math.sin(t*1.7+x)+v*(1-y)*.7,-2.35+4.7*y,z+.10*(1 if int(round((x-x0)/(x1-x0)*n))%2 else -1)+v*(1-y)*.6);[m.quad(w(a,q/3),w(b,q/3),w(b,(q+1)/3),w(a,(q+1)/3),k*(1 if i%2 else .8),'x',v=.03) for q in range(3)]
    return static(m)
