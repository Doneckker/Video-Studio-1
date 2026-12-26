"""Lugares dos videos 3D: praca de vila ensolarada, cidade vista de cima, portao de templo na selva, estrada com muro, rua de hoje a noite,
escritorio, corredor, porao, palco, loja e mapa de mesa. Desenho original. Cada um devolve malha pronta (e, quando ha janelas, a malha das janelas acesas separada)."""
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
# ---- salas, palco, loja e mapa (video de Demon's Souls)
G.update(sala=dict(sun=(-.45,.75,.55),sunc=(.60,.42,.30,.55),amb=((.07,.05,.05),(.14,.11,.13)),fog=((.085,.052,.045),.010,(.035,.024,.030),.9),expo=1.32,bloom=.6),
 escrit=dict(sun=(.30,.85,.45),sunc=(.62,.66,.72,.45),amb=((.15,.155,.17),(.33,.345,.38)),fog=((.42,.44,.48),.0125,(.36,.38,.42),.6),expo=1.06,bloom=.35),
 noite_=dict(sun=(-.5,.75,.35),sunc=(.20,.23,.40,.5),amb=((.045,.040,.060),(.10,.10,.17)),fog=((.075,.060,.105),.012,(.030,.030,.065),.9),expo=1.38,bloom=.6))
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
@unico
def mesa_esc():
    """mesa de escritorio com pilha de papel"""
    m=M();c=srgb('#8d8a86')
    box(m,(0,2.86,2.4),(5.0,.22,2.7),'x',c*1.1);box(m,(0,1.5,3.5),(4.7,2.6,.14),'x',c*.8);[box(m,(s*2.35,1.4,2.4),(.16,2.8,2.5),'x',c*.7) for s in(-1,1)]
    for i in range(7): box(m,(1.75+.04*(i%2),3.02+.11*i,2.2),(1.05,.10,1.4),'x',srgb('#d8d4ca')*(1-.06*(i%2)),rot('y',4*(i%3-1)))
    box(m,(-.45,2.985,2.75),(1.5,.03,1.0),'x',srgb('#e2ded4'));box(m,(-1.95,3.12,2.5),(.8,.28,.8),'x',srgb('#55505a'));return static(m)
@unico
def _ponte():
    """dentro da tela: ponte de pedra, torres claras e um sol enorme (cenario proprio)"""
    r=don.rng;m=M();c=srgb('#a08a70')
    for i in range(-9,10): box(m,(i*2.1,-.4,0),(2.04,.8,5),'x',c*r.uniform(.85,1.1));[box(m,(i*2.1,.75,z),(1.0,1.5,.6),'x',c*r.uniform(.8,1.05)) for z in(-2.2,)]
    for i in range(-3,4): box(m,(i*7+1,-9,0),(1.7,17,3.6),'x',c*.7);lathe(m,[(-3.2,.4),(-1.2,2.6)],'x',c*.65,(i*7+1,0,0),seg=8)
    for x,z,h,w,s in((-13,-26,30,3.4,3),(10,-34,40,4.2,6),(17,-22,24,3,9),(-5,-44,46,4,5)): torre(m,x,z,h,w,s,'#a89478')
    a=static(m);b=join(disco(1.30,'#ffe2a0',30,1.25,0,120));return join(a,(b[0]+V(18,-52,0),b[1],b[2]))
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
LUZP=[(0,8.5,-15.,2.6,1.75,.95,11),(0,8.8,-9.6,.75,.52,.32,7),(0,10,6,.30,.32,.44,9),(-5,9,9,.32,.27,.26,8)]
VAO=[V(-3.2,0,-13),V(3.2,0,-13),V(3.2,11.8,-13),V(-3.2,11.8,-13)]
def portas(f,ab2=0,k=1):   # as duas folhas da porta do porao; f: 0 abertas, 1 fechadas
    return [put(folha(3.2,11.7),(-3.2,.05,-12.7),-100*(1-f)),put(folha(3.2,11.7),(3.2,.05,-12.7),180+100*(1-f)+ab2,R=None)]
@unico
def cadeira(c='#7a3a34'):
    """cadeira de plateia, virada para +z"""
    m=M();c=srgb(c);box(m,(0,2.55,0),(2.5,.42,2.3),'x',c);box(m,(0,4.3,-1.15),(2.5,3.2,.34),'x',c*1.1,rot('x',-6));[box(m,(x,1.2,z),(.22,2.4,.22),'x',srgb('#33262a')) for x in(-1,1) for z in(-.9,.9)];return static(m)
@unico
def _palco():
    """palco de teatro com moldura, visto da plateia. A cortina e pano(ab,t)"""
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
def porta_loja(ab):   # ab: 0 fechada, 1 aberta
    return put(folha(3.1,7.6),(5.8,.05,.05),180+100*ab)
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
    """pedaco de terra do mapa. P: pontos (latitude, longitude)"""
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
    """moldura da mesa em volta de mapa()"""
    m=M();c=srgb('#6a4630')
    for s in(-1,1): box(m,(s*16.4,-.1,-17),(.9,.8,54),'x',c)
    box(m,(0,-.1,10.4),(33.6,.8,.9),'x',c);box(m,(0,-1.2,-17),(60,.4,90),'x',srgb('#2c1e1c'));return static(m)
porao,palco,loja,ponte=_porao,_palco,_loja,_ponte   # nomes para usar; o nome com _ fica, porque e ele que define o sorteio das cores
