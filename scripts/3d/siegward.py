"""Dark Souls 3, a promessa do Siegward: o Yhorm (com trono e facao), a espada Storm Ruler, o Siegward sem armadura, o canecao e a sala do trono.
Modelos nossos, por codigo, o mais perto possivel do original. Fotos e tracos em productions/dark-souls-3-cebolao/checagem.md. A armadura e a de catarina.py."""
from pecas import *
import don
from don import mao,dedos,rot,eul,align,mats,reach,vira,palma,empunha
from bichos import mats_b
from catarina import V,Y_,_faixa,pernas,OMB,ST
from lugares import chao
from duelo import letras
NZ=lambda v:np.asarray(v,float)/max(1e-9,np.linalg.norm(v))
# ---------------------------------------------------------------- o Yhorm
JY={'quadril':(None,(0,16,0)),'tronco':('quadril',(0,18,0)),'cab':('tronco',(0,29.6,.9))}
for _s,_n in((1,'L'),(-1,'R')): JY.update({'b'+_n:('tronco',(_s*6.0,27.4,0)),'f'+_n:('b'+_n,(_s*6.9,20.6,0)),'m'+_n:('f'+_n,(_s*7.3,13.8,0)),'c'+_n:('quadril',(_s*2.7,15.8,0)),'n'+_n:('c'+_n,(_s*3.0,8.8,0)),'p'+_n:('n'+_n,(_s*3.1,1.7,0))})
FERRO,PANO_Y,COTA,CARV,BRASA_Y,PELE_Y='#565b62','#666b70','#2b2e33','#1d1716','#ff4a18','#8d6a55'
def _racha(m,j,o,R,y0,y1,r,n,seed,w=.17):
    """rachaduras acesas em zigue-zague na superficie de um cilindro"""
    g=np.random.default_rng(seed);o=V(*o)
    for i in range(n):
        a=g.uniform(0,6.283);y=g.uniform(y0,y1);p=None
        for k in range(4):
            q=o+R@V(r*math.sin(a),y,r*math.cos(a))
            if p is not None: d=q-p;box(m,(p+q)/2,(w*g.uniform(.7,1.3),np.linalg.norm(d)*1.05,w),j,srgb(BRASA_Y)*g.uniform(.8,1.15),align(Y_,d))
            p=q;a+=g.uniform(-.42,.42);y+=g.uniform(.35,.8)*(1 if y<(y0+y1)/2 else -1)
@unico
def _yhorm():
    semente(41);m=M();u=don.rng.uniform;f,pn,ct,cv=srgb(FERRO),srgb(PANO_Y),srgb(COTA),srgb(CARV);K=[]   # K: trechos de brasa (1), olhos (2) e carne queimada (3)
    def marca(tipo,a): K.append((tipo,a,len(m.t)))
    # ---- tronco de cota, com fileiras de escamas e um pano azul rasgado na frente
    lathe(m,[(16.6,3.3),(18.5,3.6),(21,4.2),(24.4,5.3),(27.0,5.5),(28.8,3.6)],'tronco',ct,seg=14,sz=.66)
    for k in range(8):
        y=18.6+1.15*k;rx=3.75+.26*k;n=11
        for i in range(n): a=math.radians(-78+156*(i+.5*(k%2))/(n-1));p=V(rx*math.sin(a)*1.02,y,(rx*.66+.12)*math.cos(a));box(m,p,(.92,1.25,.22),'tronco',f*u(.45,.78),rot('y',math.degrees(a)*.9)@rot('x',-9),(.6,1))
    for i in range(7): x=-2.1+.7*i;l=u(6.5,10.5);m.quad(V(x-.40,26.6,3.95-.10*x*x*.3),V(x+.40,26.6,3.95-.10*x*x*.3),V(x*1.12+.26,26.6-l,3.35),V(x*1.12-.26,26.6-l,3.35),srgb('#3d5f78')*u(.55,1.0),'tronco',v=.1)
    # ---- o capuz de pano cinza, caido em dobras no pescoco e no peito
    for k,(y,r,inc) in enumerate(((26.5,5.1,17),(27.5,4.75,14),(28.4,4.2,11),(29.2,3.5,8),(29.9,2.8,5))):
        R=rot('x',inc);n=18
        for i in range(n):
            a,b=2*math.pi*i/n,2*math.pi*(i+1)/n;P=lambda q,rr,h:V(0,y,.4)+R@V(rr*math.sin(q)*1.12,h,rr*.80*math.cos(q));t_=pn*u(.72,1.08)
            m.quad(P(a,r,-.55),P(b,r,-.55),P(b,r+.42,.10),P(a,r+.42,.10),t_*.78,'tronco');m.quad(P(a,r+.42,.10),P(b,r+.42,.10),P(b,r-.25,.72),P(a,r-.25,.72),t_*1.08,'tronco')
    for i in range(9): x=-4.6+1.15*i;l=u(2.4,5.6)*(1.25 if abs(x)<2 else 1);spike(m,(x,26.9,4.0-.13*abs(x)),(x*1.05,26.6-l,4.25-.2*abs(x)),.78,'tronco',pn*u(.62,.95),4,.35)
    for i in range(9): x=-5.0+1.25*i;l=u(10,16);m.quad(V(x+.72,28.0,-3.0),V(x-.72,28.0,-3.0),V(x*1.25-.5,28-l,-4.3-.1*i%2),V(x*1.25+.5,28-l,-4.3),pn*u(.42,.66),'tronco',v=.1);m.quad(V(x-.72,28.0,-2.95),V(x+.72,28.0,-2.95),V(x*1.25+.5,28-l,-4.2),V(x*1.25-.5,28-l,-4.2),pn*.35,'tronco')
    # ---- quadril, cinto e saia de tiras
    lathe(m,[(13.2,3.7),(15.2,3.9),(17.4,3.6)],'quadril',ct*.9,seg=12,sz=.72);_faixa(m,'quadril',f*.75,16.6,17.6,3.95,3.85,sz=.74,n=18,esp=.4);box(m,(0,17.1,2.95),(1.5,1.4,.4),'quadril',srgb('#a48650'))
    for i in range(15): a=2*math.pi*i/15;x,z=3.9*math.sin(a),2.9*math.cos(a);l=u(4.6,7.4);spike(m,(x,16.4,z),(x*1.28,16.4-l,z*1.32),1.25,'quadril',(pn*.62 if i%3 else srgb('#3d5f78')*.7)*u(.7,1.05),4,.3)
    # ---- cabeca: escuro por dentro, mascara-coroa de ferro com pontas altas
    lathe(m,[(28.6,1.5),(30.0,1.9),(31.6,2.0),(33.2,1.85),(34.0,1.1)],'cab',srgb('#0d0b0d'),(0,0,.9),seg=12,sz=.98)
    F=lambda g,y,r:V(r*math.sin(math.radians(g)),y,.9+r*.98*math.cos(math.radians(g)))
    for i in range(18):
        a,b=i*20-10,i*20+10;t_=f*u(.72,1.05);baixo=32.35 if abs((a+190)%360-180)<62 else 31.0
        m.quad(F(a,baixo,2.16),F(b,baixo,2.16),F(b,33.7,2.30),F(a,33.7,2.30),t_,'cab');g=i*20;h=u(2.1,3.3)*(1.15 if i%3==0 else .95);spike(m,F(g,33.5,2.22),F(g+u(-4,4),33.6+h,2.42+u(-.05,.35)),.46,'cab',t_*1.12,4,.5)
        if i%2==0: spike(m,F(g+10,33.6,2.2),F(g+10,33.6+h*.62,2.3),.34,'cab',t_*.85,4,.5)
    _faixa(m,'cab',f*1.1,33.2,33.75,2.42,2.38,sz=.98,o=(0,0,.9),n=18,esp=.25);_faixa(m,'cab',f*.8,32.25,32.6,2.28,2.3,sz=.98,o=(0,0,.9),n=18,esp=.2)
    m.quad(F(-9,32.5,2.30),F(9,32.5,2.30),F(5,30.7,2.55),F(-5,30.7,2.55),f*.95,'cab')   # o nasal
    for s in(-1,1): m.quad(F(s*64,32.5,2.18),F(s*36,32.3,2.26),F(s*30,30.1,2.22),F(s*58,29.5,2.1),f*.72,'cab');m.quad(F(s*36,32.3,2.26),F(s*64,32.5,2.18),F(s*58,29.5,2.1),F(s*30,30.1,2.22),f*.6,'cab')   # as chapas do rosto
    for i in range(13): g=-72+12*i;spike(m,F(g,30.0,1.95),F(g,27.6+u(0,.9),2.0),.5,'cab',srgb('#201c1e')*u(.8,1.3),4,.5)   # a malha que cai do queixo
    a=len(m.t)
    for s in(-1,1): m.quad(F(s*13,31.62,2.16),F(s*32,31.88,2.14),F(s*30,31.46,2.16),F(s*14,31.28,2.20),srgb('#ff3414'),'cab',v=0);m.quad(F(s*32,31.88,2.14),F(s*13,31.62,2.16),F(s*14,31.28,2.20),F(s*30,31.46,2.16),srgb('#ff3414'),'cab',v=0)
    marca(2,a);a=len(m.t)
    for i in range(7): g=-21+7*i;box(m,F(g,30.35-.05*abs(i-3),2.06),(.20,.16,.14),'cab',srgb(BRASA_Y)*u(.7,1.1),rot('y',g))
    marca(1,a)
    for s,N in((1,'L'),(-1,'R')):
        # ---- ombreira em laminas, com penas escuras embaixo
        O=V(*JY['b'+N][1]);E=V(*JY['f'+N][1]);H=V(*JY['m'+N][1]);Ra=align(Y_,O-E);Rf=align(Y_,E-H)
        for k,(y,r) in enumerate(((-2.7,2.55),(-1.5,2.75),(-.2,2.75),(1.0,2.2))): lathe(m,[(-.85,r),(-.55,r*1.03),(.55,r*.86),(.95,r*.55)],'b'+N,f*u(.72,.98),O+V(s*.35,y,0),rot('z',-s*(20-3*k)),seg=11,sz=1.0,cols=[f*.5,f*u(.75,1.0),f*u(.6,.85)],cap=(0,1))
        for i in range(13): q=2*math.pi*i/13;spike(m,O+V(s*.5+2.1*math.sin(q),-2.6,2.1*math.cos(q)),O+V(s*.7+2.5*math.sin(q),-5.6+u(-.8,.8),2.5*math.cos(q)),.75,'b'+N,srgb('#4a4c50')*u(.6,1.1),4,.3)
        lathe(m,[(-.6,1.25),(2.4,1.55),(5.8,1.75)],'b'+N,ct*1.1,E,Ra,seg=10)
        # ---- antebraco queimado, com sobra de bracadeira
        a=len(m.t);lathe(m,[(-.3,1.0),(1.6,1.18),(4.4,1.55),(6.9,1.35)],'f'+N,cv,H,Rf,seg=10);marca(3,a);a=len(m.t);_racha(m,'f'+N,H,Rf,.3,4.6,1.33,17,7 if s>0 else 9);marca(1,a)
        lathe(m,[(4.9,1.75),(6.2,1.86),(7.2,1.60)],'f'+N,f*.8,H,Rf,seg=10,cap=(0,0));_faixa(m,'f'+N,f*.95,4.7,5.1,1.86,1.82,o=H,R=Rf,n=10,esp=.3)
        # ---- pernas: pano escuro, joelheira, greva e bota de ferro
        C0,N0,P0=[V(*JY[j+N][1]) for j in 'cnp'];lathe(m,[(-.6,1.55),(3,2.05),(7.2,2.25)],'c'+N,ct*.85,N0,align(Y_,C0-N0),seg=10)
        for i in range(8): q=2*math.pi*i/8;spike(m,N0+V(2.0*math.sin(q),5.6,2.0*math.cos(q)),N0+V(2.35*math.sin(q),.6+u(-.6,1.2),2.35*math.cos(q)),1.15,'c'+N,pn*u(.34,.56),4,.3)
        lathe(m,[(-.9,1.5),(0,1.75),(1.1,1.35)],'n'+N,f*.85,N0,seg=10);spike(m,N0+V(0,.2,1.3),N0+V(0,.5,2.7),1.1,'n'+N,f*1.0,5)
        lathe(m,[(-.3,1.25),(2.4,1.50),(5.2,1.72),(6.6,1.55)],'n'+N,f*.55,P0,align(Y_,N0-P0),seg=10);a=len(m.t);_racha(m,'n'+N,P0,align(Y_,N0-P0),.6,5.0,1.62,8,17 if s>0 else 19,.14);marca(1,a)
        for (z0,z1,h0,h1,w0,w1) in((-1.9,.9,1.5,1.9,1.2,1.5),(.9,2.8,1.9,1.2,1.5,1.5),(2.8,4.3,1.2,.5,1.5,1.0)):
            Q=lambda x,y,z:V(P0[0]+x,y,z);c_=f*u(.5,.72);m.quad(Q(-w0,0,z0),Q(-w1,0,z1),Q(-w1*.7,h1,z1),Q(-w0*.7,h0,z0),c_,'p'+N);m.quad(Q(w1,0,z1),Q(w0,0,z0),Q(w0*.7,h0,z0),Q(w1*.7,h1,z1),c_,'p'+N);m.quad(Q(-w0*.7,h0,z0),Q(-w1*.7,h1,z1),Q(w1*.7,h1,z1),Q(w0*.7,h0,z0),c_*1.15,'p'+N)
        m.quad(V(P0[0]+1.0,0,4.3),V(P0[0]-1.0,0,4.3),V(P0[0]-.7,.5,4.3),V(P0[0]+.7,.5,4.3),f*.5,'p'+N)
    T,C,E=static(m);k=np.zeros(len(E),int)
    for tipo,a,b in K: k[a:b]=tipo
    return T,C,np.array(m.j),k
@unico
def _mao_y(s,pose):
    """a mao queimada, com o pulso na origem, dedos para -y e palma para -s*x. punho: fechada em volta de um cabo no eixo z; aberta: os dedos esticados"""
    semente(51);m=M();c=srgb(CARV)*1.25;u=don.rng.uniform;L=V(-s,0,0)
    box(m,(0,-1.0,0),(1.05,2.1,2.3),'x',c,tap=(1,1));a=0
    for i in range(4):
        z=-.86+.575*i
        if pose=='punho': g=((V(0,-2.0,z),V(0,-2.75,z)),(V(0,-2.75,z),V(0,-3.05,z)+L*.95),(V(0,-3.05,z)+L*.95,V(0,-2.2,z)+L*1.65),(V(0,-2.2,z)+L*1.65,V(0,-1.45,z)+L*1.45))
        else: l=(1.9,2.3,2.25,1.8)[i];sp=.12*(i-1.5);g=((V(0,-2.0,z),V(0,-2.0-l*.5,z+sp)+L*.06),(V(0,-2.0-l*.5,z+sp)+L*.06,V(0,-2.0-l*.8,z+sp*1.6)+L*.22),(V(0,-2.0-l*.8,z+sp*1.6)+L*.22,V(0,-2.0-l,z+sp*1.9)+L*.44))
        for p,q in g: d=q-p;box(m,(p+q)/2,(.52,np.linalg.norm(d)+.16,.50),'x',c*u(.85,1.2),align(Y_,d))
    p0=V(0,-.5,1.05)
    g=((p0,V(0,-1.1,1.55)+L*.75),(V(0,-1.1,1.55)+L*.75,V(0,-1.9,1.35)+L*1.7)) if pose=='punho' else ((p0,V(0,-1.0,1.85)+L*.35),(V(0,-1.0,1.85)+L*.35,V(0,-1.9,2.35)+L*.55))
    for p,q in g: d=q-p;box(m,(p+q)/2,(.62,np.linalg.norm(d)+.2,.60),'x',c,align(Y_,d))
    n=len(m.t);g=np.random.default_rng(5)
    for i in range(9): y,z=g.uniform(-2.0,-.1),g.uniform(-.9,.9);box(m,V(0,y,z)-L*.54,(.07,g.uniform(.3,.8),.13),'x',srgb(BRASA_Y)*g.uniform(.8,1.1),rot('x',g.uniform(-60,60)))
    T,C,E=static(m);k=np.full(len(E),3);k[n:]=1;return T,C,k
FS=.88   # tamanho do facao
def costas_f(y): return 3.1*(1-((y+5.1)/14.5)**2)-2.715   # a curva do cabo do facao: x na altura y
def giro_facao(ex,d):
    """o giro do facao para a lamina apontar para d, com o cabo no eixo ex (os dois no espaco do gigante)"""
    q=align(Y_,NZ(V(*ex))).T@V(*d);return math.degrees(math.atan2(-q[2],q[0]))
def no_facao(ex,giro,y):
    """do furo (onde a mao direita segura) ate o ponto do cabo na altura y: serve para a outra mao"""
    return FS*(align(Y_,NZ(V(*ex)))@rot('y',giro)@V(costas_f(y),y,0))
@unico
def facao():
    """o facao do Yhorm, como no jogo: um cutelo enorme e curvo, com a lamina larga do punho ate a ponta (y de 5 a -18.6, corte para +x), ferro
    enrolado nas costas e um furo em meia-lua onde a mao entra. A origem e o furo; o pomo fica em y=10, tudo vezes FS"""
    semente(43);m=M();r=don.rng;larg=lambda y:float(np.interp(y,[-18.6,-12,-5,0,3.5,5.1],[4.9,6.1,6.7,6.1,5.0,4.4]));furo=lambda y:2.4*math.sqrt(max(0.,1-(y/2.5)**2));F=(0,.42,.80,1.);n=30;den=[r.uniform(0,.30)*(k%3>0) for k in range(n+1)];man=r.uniform(0,1,(n//4+1,3,2));man[...,1]*=man[...,1]>.45
    def P(k,c,z):
        f=F[c];y=(5.1-1.7*f)*(1-k/n)-18.6*k/n;fu=furo(y);x=costas_f(y)+(fu if c==0 else max(fu+.3*c,larg(y)*f));return V(x-(den[k] if c==3 else 0),y,(.46,.44,.34,0)[c]*z)
    a,b,fe=srgb('#333a40'),srgb('#7d8688'),srgb('#7c2f2c');dois=lambda q,c:(m.quad(*q,c,'x',v=.06),m.quad(*q[::-1],c,'x',v=.06))
    for k in range(n):
        for c in range(3):
            g,fr=man[k//4,c];cor=mix(a,b,.10+.38*g+r.uniform(-.04,.04)) if c<2 else mix(b,srgb('#c3cacb'),.35+.5*g);cor=mix(cor,fe,fr*(.12,.42,.60)[c])
            for z in(1,-1): q=(P(k+1,c,z),P(k+1,c+1,z),P(k,c+1,z),P(k,c,z));m.quad(*(q if z>0 else q[::-1]),cor,'x',v=.05)
        if furo(P(k,0,1)[1])>0 or furo(P(k+1,0,1)[1])>0: dois((P(k,0,1),P(k,0,-1),P(k+1,0,-1),P(k+1,0,1)),a*.7)
    for k in(0,n):
        for c in range(3): dois((P(k,c,-1),P(k,c+1,-1),P(k,c+1,1),P(k,c,1)),a*.85)
    H=lambda y:V(costas_f(y),y,0);ys=np.linspace(-20.4,8.8,30);pano,ferro=srgb('#9c7863'),srgb('#4c4841')
    for y0,y1 in zip(ys[:-1],ys[1:]):
        ym=(y0+y1)/2;d=H(y1)-H(y0);nu=abs(ym)<2.5 or ym<-19.3;lathe(m,[(0,.66 if nu else .92),(np.linalg.norm(d)*1.06,.62 if nu else .86)],'x',(pano if nu else ferro)*r.uniform(.82,1.15),H(y0),align(Y_,NZ(d)),seg=8)
    for y in(-19.1,-15.4,-11.6,-8.0,-4.9,-2.8,2.9,5.3,7.4): lathe(m,[(-.34,1.02),(-.2,1.24),(.2,1.24),(.34,1.02)],'x',srgb('#6c675d')*r.uniform(.85,1.1),H(y),align(Y_,NZ(H(y+.1)-H(y-.1))),seg=8)
    lathe(m,[(0,.95),(.5,1.45),(1.4,1.35),(1.9,.55)],'x',srgb('#625c52'),H(8.7),align(Y_,NZ(H(8.8)-H(8.6))),seg=8);q=static(m);return (q[0]*FS,q[1],q[2])
def alcanca_y(W,n,P,polo=(1,-.7,-.5)):
    """leva o pulso do Yhorm ate P (no espaco dele, sem escala), dobrando o cotovelo"""
    s=1 if n=='L' else -1;A,bt=W['tronco'];S0,E0,H0=[V(*JY[j+n][1]) for j in 'bfm'];a,b=np.linalg.norm(E0-S0),np.linalg.norm(H0-E0);S=A@S0+bt;v=V(*P)-S;L=min(np.linalg.norm(v),a+b-.05);v=NZ(v);x=(a*a-b*b+L*L)/(2*L);h=math.sqrt(max(0,a*a-x*x));p=A@V(s*polo[0],polo[1],polo[2]);p=NZ(p-v*(p@v));E=S+v*x+p*h;T=S+v*L
    R1=align(A@(E0-S0),E-S)@A;W['b'+n]=(R1,S-R1@S0);R2=align(R1@(H0-E0),T-E)@R1;W['f'+n]=W['m'+n]=(R2,E-R2@E0)
def y_pe(t,**k):
    b=math.sin(t*1.1);d={'quadril':(0,0,.8*math.sin(t*.55)),'tronco':(6+1.1*b,2*math.sin(t*.5),0),'cab':(8+1.5*math.sin(t*.8),4*math.sin(t*.45),0),'bL':(-6-2*b,0,5+b),'bR':(-6-2*b,0,-5-b),'fL':(-16,0,0),'fR':(-16,0,0),'cL':(-3,0,3),'nL':(5,0,0),'cR':(3,0,-3),'nR':(3,0,0)};d.update(k);return d
def y_senta(t,**k):
    """sentado no trono(), com o assento a 9.6 do chao"""
    b=math.sin(t*1.0);d={'o':(0,-5.4,-1.2),'quadril':(0,0,0),'tronco':(13+1.2*b,0,0),'cab':(10+2*math.sin(t*.7),4*math.sin(t*.4),0),'cL':(-80,13,4),'cR':(-80,-13,-4),'nL':(74,0,0),'nR':(74,0,0),'pL':(4,0,0),'pR':(4,0,0)};d.update(k);return d
def y_joelho(t,**k):
    """um joelho no chao, o tronco inclinado para quem e pequeno"""
    b=math.sin(t*1.0);d={'o':(0,-6.6,0),'quadril':(6,0,0),'tronco':(20+1.2*b,0,0),'cab':(20+2*math.sin(t*.8),4*math.sin(t*.5),0),'cL':(-82,10,4),'nL':(78,0,0),'cR':(8,-4,-4),'nR':(84,0,0),'pR':(40,0,0),'bL':(-20,0,8),'bR':(-20,0,-8),'fL':(-30,0,0),'fR':(-30,0,0)};d.update(k);return d
def yhorm(pose=None,o=(0,0,0),yaw=0,s=1.,t=0,brasa=1.,olhos=1.,inteiro=0.,maos='punho',alvo=None,cabo=None,arma=None,R=None,palma_=None,polo=(1,-.7,-.5),desce=0.):
    """o Yhorm, 36 de altura vezes s, olhando para +z. brasa e olhos: 0 apaga. inteiro=1: antes do fogo, sem queimadura. maos: 'punho' ou 'aberta', por lado se quiser.
    alvo={'R':ponto no espaco dele}: leva o pulso. cabo={'R':eixo}: vira o punho para segurar algo nesse eixo; palma_={'R':(para onde apontam os dedos, para onde olha a palma)}.
    arma=(lado, eixo do cabo): segura o facao, com a lamina para o lado contrario do eixo; desce: escorrega o facao no cabo. Devolve malha e dict(W,f,g,R,mao)"""
    T,C,Jn,k=_yhorm();W=mats_b(pose or y_pe(t),JY);Rm=rot('y',yaw)@(np.eye(3) if R is None else R);O=V(*o)
    for n,P in(alvo or {}).items(): alcanca_y(W,n,P,polo)
    if arma: cabo={**(cabo or {}),arma[0]:arma[1]}
    def gira(n,Q): A,b=W['m'+n];pv=V(*JY['m'+n][1]);W['m'+n]=(Q@A,A@pv+b-Q@A@pv)
    for n,ex in(cabo or {}).items(): z=W['m'+n][0]@V(0,0,1);ex=NZ(ex);gira(n,align(z,ex if z@ex>=0 else -ex))
    for n,(d,pl) in(palma_ or {}).items():
        sg=1 if n=='L' else -1;d=NZ(d);pl=NZ(V(*pl)-d*(V(*pl)@d));B1=np.stack([d,pl,np.cross(d,pl)],1);a0,b0=V(0,-1,0),V(-sg,0,0);B0=np.stack([a0,b0,np.cross(a0,b0)],1);gira(n,B1@B0.T@W['m'+n][0].T)
    q=np.empty_like(T)
    for j in JY:
        i=Jn==j
        if i.any(): q[i]=T[i]@W[j][0].T+W[j][1]
    L=[(q,C,k)];mp={};cen={}
    for n in 'LR':
        sg=1 if n=='L' else -1;p=(maos.get(n,'punho') if isinstance(maos,dict) else maos);a,b_,c_=_mao_y(sg,p);A,b=W['m'+n];pv=V(*JY['m'+n][1]);L.append((a@A.T+A@pv+b,b_,c_));cen[n]=A@(pv+(V(-sg*.85,-2.1,0) if p=='punho' else V(-sg*.55,-1.6,0)))+b
    T,C,k=[np.concatenate([x[i] for x in L]) for i in range(3)];C=C.copy();pu=.82+.18*math.sin(t*2.6);E=np.zeros(len(k));br,ol=k==1,k==2;qm=k==3
    E[br]=2.1*brasa*pu if brasa>.02 else 0;C[br]=C[br]*min(1,.12+.9*brasa)+srgb(CARV)*(1-min(1,brasa));E[ol]=2.6*olhos if olhos>.02 else 0;C[ol]*=max(.05,min(1,olhos))
    if inteiro>0: pl=srgb(PELE_Y);C[qm]=mix(C[qm],C[qm]*0+pl*(.8+.4*(C[qm].mean(1,keepdims=True)/max(1e-6,C[qm].mean())-.5)),inteiro);C[br]=mix(C[br],C[br]*0+pl*.95,inteiro);E[br]*=1-inteiro;C[ol]=mix(C[ol],C[ol]*0+srgb('#ffcf8c')*.9,inteiro);C=C*mix(V(1,1,1),V(1.18,1.05,.90),inteiro)
    f=lambda p:np.asarray(p,float)@Rm.T*s+O;L=[(f(T),C,E)]
    if arma: n,ex=arma[0],NZ(arma[1]);Q=align(Y_,ex);L.append(put(facao(),f(cen[n]-ex*desce),0,s,Rm@Q@rot('y',arma[2] if len(arma)>2 else 0)))
    I_={'W':W,'f':f,'g':lambda j,p:f(W[j][0]@V(*p)+W[j][1]),'R':lambda j:Rm@W[j][0],'mao':{n:f(c) for n,c in cen.items()},'s':s,'cab':f(W['cab'][0]@V(0,31.5,3)+W['cab'][1])};return join(*L),I_
def brasas_y(I_,t,n=30,k=1.):
    """fagulhas que sobem dele"""
    c=I_['f'](V(0,22,2));s=I_['s'];return motes(t,int(n*k),tuple(c),(16*s,26*s,10*s),21,'#ff7a30',.10*max(.5,s),2.2,2.8,.5) if k>.03 else None
# ---------------------------------------------------------------- o trono e a sala
@unico
def _leao():
    semente(45);m=M();c=srgb('#b38d48');u=don.rng.uniform;lathe(m,[(-1.9,.9),(-1.0,1.8),(.4,2.0),(1.5,1.5),(2.1,.5)],'x',c*.85,seg=10)
    for k,(r,l,z) in enumerate(((1.5,.75,1.0),(1.8,1.0,.2),(1.8,1.3,-.7))):
        for i in range(13): a=2*math.pi*(i+.5*k)/13;spike(m,(r*math.sin(a),.2+r*math.cos(a),z),((r+l)*math.sin(a),.2+(r+l)*math.cos(a),z-.9),1.35,'x',c*(.42+.16*k)*u(.85,1.1),4,.6)
    box(m,(0,.5,1.5),(1.9,1.7,1.5),'x',c,tap=(.8,.9));box(m,(0,-.15,2.5),(1.15,.95,1.3),'x',c*1.1,tap=(.85,.8));box(m,(0,.30,3.15),(.62,.42,.25),'x',c*.4);box(m,(0,-.85,2.3),(1.0,.35,1.1),'x',c*.7)
    for s in(-1,1): box(m,(s*.55,.85,2.28),(.40,.24,.16),'x',srgb('#1a120c'));spike(m,(s*1.1,1.5,.9),(s*1.5,2.4,.7),.7,'x',c,4)
    return static(m)
@unico
def trono():
    """o trono do Yhorm: assento a 9.6, bracos com leoes dourados, encosto alto de pedra e pontas"""
    semente(44);m=M();u=don.rng.uniform;c=srgb('#4a4c55')
    for i in range(3): box(m,(0,.6+1.2*i,-1.5-.5*i),(27-3*i,1.2,20-2.6*i),'x',c*(.62+.1*i))
    box(m,(0,6.6,-4),(13,6,10),'x',c*.8);box(m,(0,9.3,-4),(13.6,.7,10.4),'x',c*1.1)
    for s in(-1,1):
        box(m,(s*8.3,7.0,-2.8),(3.2,7.2,12),'x',c*.9);box(m,(s*8.3,10.9,-2.8),(3.5,.8,12.4),'x',srgb('#9a7a40'))
        for k in range(4): box(m,(s*(7.3-.9*k),16+4.2*k,-9.4),(3.0,10.5+2*k,1.9),'x',c*u(.7,1.0));spike(m,(s*(7.3-.9*k),21+5.2*k,-9.4),(s*(8.2-.9*k),27+5.0*k,-9.9),1.9,'x',c*u(.8,1.1),4)
    box(m,(0,20,-9.8),(9,24,1.6),'x',c*.62);spike(m,(0,31.5,-9.8),(0,40,-10.2),3.4,'x',c*.95,4);a=static(m);return join(a,*[put(_leao(),(s*8.3,12.2,4.0),0,1.25) for s in(-1,1)])
@unico
def sala_trono():
    """a Capital Profanada por dentro: piso de laje escuro, colunas enormes, montes de ouro e velas. O trono fica em z=-40"""
    semente(46);m=M();r=don.rng;c=srgb('#4d4f5c');chao(m,-60,60,-70,40,'#454653',4.2,46,.20)
    for z in range(-62,40,17):
        for s in(-1,1):
            for x,w in((s*23,5.4),(s*43,6.4)):
                for k in range(9): box(m,(x,2.5+6.0*k,z),(w*r.uniform(.94,1.05),5.9,w*r.uniform(.94,1.05)),'x',c*r.uniform(.66,1.0)*(1-.05*k))
                box(m,(x,1.0,z),(w*1.4,2,w*1.4),'x',c*.85)
    for i in range(18): box(m,(-68+8*i,26,-74),(7.8,54,3),'x',c*r.uniform(.42,.60))
    for i in range(60): s=1 if i%2 else -1;x,z=s*r.uniform(13,21),r.uniform(-50,26);rock(m,(x,0,z),r.uniform(.5,1.7),'#3f3f49' if i%3 else '#8a6c38')
    return static(m)
@unico
def _velas_s():
    semente(47);m=M();r=don.rng
    for i in range(90): s=1 if i%2 else -1;box(m,(s*r.uniform(14,20.5),r.uniform(.4,2.6),r.uniform(-56,22)),(.32,.5,.32),'x',srgb('#ffb24a'))
    q=static(m);q[2][:]=2.4;return q
def sala_y(): return join(sala_trono(),_velas_s())
# ---------------------------------------------------------------- a Storm Ruler
@unico
def tempestade():
    """a Storm Ruler: cabo comprido de couro, pomo em meia-lua, dois esporoes curvos e a lamina escura, estreita e quebrada. Punho na origem, lamina para +y (ate 6.6)"""
    semente(48);m=M();r=don.rng;a,b,l=srgb('#4a4f58'),srgb('#7f8791'),srgb('#7a4a2c');lathe(m,[(-2.5,.17),(1.15,.19)],'x',l*.8,seg=8)
    for q in range(12): lathe(m,[(-2.35+q*.29,.205),(-2.22+q*.29,.215)],'x',l*r.uniform(.9,1.3),seg=8)
    P=[V(1.15*math.sin(x),-2.35-.62*math.cos(x)+.45*math.sin(x)**2*0,0) for x in np.linspace(-1.35,1.35,8)]
    for p,q in zip(P,P[1:]): d=q-p;box(m,(p+q)/2,(.24,np.linalg.norm(d)+.06,.30),'x',a*1.1,align(Y_,d))
    for s in(-1,1): e=P[0 if s<0 else -1];spike(m,e,e+V(s*.25,-.45,0),.24,'x',a*1.2,4)
    lathe(m,[(-2.9,.2),(-2.4,.22)],'x',a,seg=8);lathe(m,[(1.05,.28),(1.25,.36),(1.5,.30)],'x',a*1.15,seg=8)
    Y=[1.45,2.6,3.8,5.0,6.0]
    for i in range(4):
        for s in(-1,1):
            for z in(-1,1): w=.36-.015*i;q=(V(0,Y[i],.14*z),V(s*w,Y[i],.02*z),V(s*w,Y[i+1],.02*z),V(0,Y[i+1],.14*z));m.quad(*(q if s*z>0 else q[::-1]),(b if s>0 else a*1.1)*r.uniform(.88,1.08),'x',v=.04)
    for x,h in((-.24,6.25),(.02,6.62),(.22,6.15)): spike(m,(x,5.9,0),(x+.05,h,0),.24,'x',b*.95,4,.5)   # a ponta quebrada
    for s,y in((-1,2.35),(1,2.75)):
        p=V(s*.32,y,0)
        for d in(V(s*.42,.10,0),V(s*.30,.34,0)): box(m,p+d/2,(.15,np.linalg.norm(d)+.05,.13),'x',a*1.2,align(Y_,d));p=p+d
        spike(m,p,p+V(s*.06,.34,0),.14,'x',b,4)
    return static(m)
def vento_e(p,eixo,t,k=1.,l=6.5,r=.9,n=4,cor='#cfe6f4'):
    """vento girando em volta da lamina: fitas claras em espiral, de p na direcao do eixo"""
    if k<=.03: return None
    R=align(Y_,V(*eixo));p=V(*p);m=M();c=srgb(cor)
    for i in range(n):
        Q=[]
        for j in range(15): f=j/14;a=2*math.pi*(i/n+f*1.25)+t*(7+.7*i);q=r*(.55+.9*f+.18*math.sin(t*5+i*2+f*6));Q.append((p+R@V(q*math.cos(a),f*l,q*math.sin(a)),.20*math.sin(math.pi*min(1,f*1.05))*(.5+.5*k)))
        for (a,w0),(b,w1) in zip(Q,Q[1:]): u_=R@V(0,1,0);m.quad(a-u_*w0,b-u_*w1,b+u_*w1,a+u_*w0,c,'x',v=.05);m.quad(a+u_*w0,b+u_*w1,b-u_*w1,a-u_*w0,c,'x',v=.05)
    return lum(static(m),.55*k)
# ---------------------------------------------------------------- o canecao
@unico
def _canecao(espuma=1):
    """caneca de madeira com aros de ferro e espuma; centro na origem, alca para +x (o meio dela em x=.78)"""
    semente(49);m=M();r=don.rng;c=srgb('#8f6138');n=10;P=lambda q,y,a:V(q*math.sin(a),y,q*math.cos(a))
    for i in range(n):
        a,b=2*math.pi*i/n,2*math.pi*(i+1)/n;t_=c*r.uniform(.78,1.18);m.quad(P(.52,-.62,a),P(.52,-.62,b),P(.56,0,b),P(.56,0,a),t_,'x');m.quad(P(.56,0,a),P(.56,0,b),P(.50,.62,b),P(.50,.62,a),t_*1.06,'x');m.quad(P(.43,.62,b),P(.43,.62,a),P(.42,.1,a),P(.42,.1,b),t_*.4,'x');m.quad(P(.50,.62,a),P(.50,.62,b),P(.43,.62,b),P(.43,.62,a),t_*1.2,'x')
    lathe(m,[(-.64,.50),(-.60,.50)],'x',c*.6,seg=10)
    for y in(-.42,.36): _faixa(m,'x',srgb('#7d828a'),y-.07,y+.07,.585,.585,n=14,esp=.05)
    for p,q in(((.50,.34,0),(.84,.30,0)),((.84,.34,0),(.84,-.34,0)),((.84,-.30,0),(.52,-.34,0))): p,q=V(*p),V(*q);d=q-p;box(m,(p+q)/2,(.13,np.linalg.norm(d)+.08,.17),'x',c*.85,align(Y_,d))
    if espuma:
        for i in range(11): a=2.4*i;q=.34*math.sqrt(i/10);lathe(m,[(-.14,.10),(.0,.20),(.13,.13),(.19,.03)],'x',srgb('#fff3d8')*r.uniform(.9,1.05),(q*math.sin(a),.64+r.uniform(0,.10),q*math.cos(a)),seg=7)
        for g,l in((40,.5),(200,.32),(300,.42)): a=math.radians(g);lathe(m,[(-l,.05),(0,.11)],'x',srgb('#fff3d8'),P(.57,.58,a),seg=6)
    return static(m)
def canecao(P,h=(1,0,0),s=1.,espuma=1,R=None):
    """a caneca com a alca encostada na mao P; h: direcao (no chao) da caneca para a mao. R: inclina em volta da mao"""
    h=NZ(V(h[0],0,h[2]));Q=rot('y',math.degrees(math.atan2(-h[2],h[0])));Q=Q if R is None else R@Q;return put(_canecao(espuma),V(*P)-Q@V(.80*s,0,0),0,s,Q)
def pulso_c(h,yaw):
    """como a mao segura a alca: palma para a caneca, dedos para a frente do corpo"""
    h=NZ(V(h[0],0,h[2]));fw=rot('y',yaw)@V(0,0,1);f=fw-h*(fw@h);f=NZ(f) if np.linalg.norm(f)>.05 else V(0,1,0);iv=rot('y',-yaw);return tuple(iv@f),tuple(iv@-h)
# ---------------------------------------------------------------- o Siegward sem armadura, com o balde de elmo
@unico
def _pelado():
    semente(50);m=M();p,w,v,b=srgb('#e9bf9f'),srgb('#f3eee2'),srgb('#c8453c'),srgb('#8f6138');r=don.rng
    lathe(m,[(3.9,1.15),(4.35,1.62),(4.9,1.84),(5.5,1.70),(6.1,1.36),(6.55,.95),(6.9,.50)],'spine',p,seg=14,sz=.92,cols=[p*.95,p,p*1.03,p*1.02,p,p*.95]);box(m,(0,4.75,1.72),(.14,.16,.08),'spine',p*.5)
    lathe(m,[(3.35,1.15),(3.7,1.52),(4.2,1.72),(4.5,1.70)],'hips',w,seg=14,sz=.92);_faixa(m,'hips',v*.9,4.38,4.56,1.76,1.74,sz=.92,n=18,esp=.1)
    def bola(j,c,n,r_=.16): R=align(V(0,0,1),n);lathe(m,[(0,r_),(.03,r_*.9)],j,v,c,R@rot('x',90),seg=7)
    for i in range(12): a=2*math.pi*(i+.25)/12;bola('hips',V(1.68*math.sin(a),3.98+.16*(i%2)*(-1),1.55*math.cos(a)),V(math.sin(a),0,math.cos(a)))
    lathe(m,[(6.35,.52),(7.2,.55)],'spine',p*.85,seg=8)
    # o balde virado na cabeca, com a alca de corda no queixo e o furo por onde ele espia
    lathe(m,[(6.95,1.66),(8.2,1.52),(9.55,1.36),(9.56,.02)],'head',b,seg=12,cols=[b,b*1.1,b*.9],cap=(0,0));lathe(m,[(7.0,1.5),(7.5,1.4)],'head',srgb('#120c0a'),seg=12,cap=(0,1))
    for i in range(12): a=2*math.pi*(i+.5)/12;box(m,(1.55*math.sin(a),8.2,1.55*math.cos(a)),(.05,2.5,.05),'head',b*.5,rot('y',math.degrees(a))@rot('x',-6.5))
    for y,q in((7.2,1.68),(9.2,1.43)): _faixa(m,'head',srgb('#7d828a'),y-.10,y+.10,q,q-.02,n=16,esp=.06)
    box(m,(0,8.25,1.56),(1.75,.46,.10),'head',srgb('#120c0a'),rot('x',-6))
    for s in(-1,1): lathe(m,[(0,.19),(.03,.17)],'head',srgb('#fff6e4'),(s*.42,8.25,1.61),rot('x',84),seg=9);lathe(m,[(0,.10),(.03,.09)],'head',srgb('#2c1b14'),(s*.42+.02,8.25,1.645),rot('x',84),seg=8)
    for i in range(7): a,c_=math.pi*i/7,math.pi*(i+1)/7;P,Q=V(1.62*math.cos(a),7.1-.95*math.sin(a),.35),V(1.62*math.cos(c_),7.1-.95*math.sin(c_),.35);d=Q-P;box(m,(P+Q)/2,(.10,np.linalg.norm(d)+.04,.10),'head',srgb('#c9ae7c'),align(Y_,d))
    for s,N in((-1,'R'),(1,'L')):
        x,k=s*.56,s*.60;lathe(m,[(2.55,.40),(3.1,.52),(3.5,.62)],'thigh'+N,p,(x,0,0),seg=9);lathe(m,[(2.95,.80),(3.5,.84),(4.3,.80)],'thigh'+N,w,(x,0,0),seg=10)
        for i in range(5): a=2*math.pi*(i+.3)/5;bola('thigh'+N,V(x+.82*math.sin(a),3.35+.22*(i%2),.82*math.cos(a)),V(math.sin(a),0,math.cos(a)),.14)
        lathe(m,[(.55,.28),(1.1,.34),(1.8,.44),(2.5,.40),(2.8,.36)],'shin'+N,p,(k,0,-.02),seg=9);box(m,(k,.26,.35),(.72,.50,1.55),'foot'+N,p,tap=(.72,.85))
        for i in range(4): box(m,(k-.25+.17*i,.16,1.18),(.15,.28,.28),'foot'+N,p*.94)
        Rz=rot('z',s*13);S=V(s*1.12,6.3,0);at=lambda q:S+Rz@V(0,-q,0);lathe(m,[(-1.28,.33),(-.6,.44),(.0,.50),(.30,.30)],'arm'+N,p,S,Rz,seg=9);lathe(m,[(-1.20,.26),(-.5,.35),(.12,.34)],'fore'+N,p*1.02,at(1.16),Rz,seg=9)
        for i in range(12): box(m,(0,0,0),(1,1,1),'hand'+N,p*(.94 if i%2 else 1.0))
    return (*static(m),np.array(m.j))
def sem_armadura(pose=None,o=(0,0,0),yaw=0,t=0,s=ST,hand=None,maos=None,pulso=None):
    """o Siegward do poco: ceroula de bolinha e o balde no lugar do elmo (o rosto dele nunca aparece). Mesmos argumentos de catarina()"""
    T,C,E,Jn=_pelado();W=mats(pose or idle(t),(0,0,0),yaw);A,b=W['spine']
    for h in(() if not hand else (hand,) if isinstance(hand[0],str) else hand): sg=1 if h[0]=='L' else -1;reach(W,h[0],A@(V(*h[1])-V(sg*.42,0,0))+b)
    for sg,n in((1,'L'),(-1,'R')):
        for j in('arm','fore','hand'): W[j+n]=(W[j+n][0],W[j+n][1]+A@V(sg*.42,0,0))
    pernas(W)
    for n,x in(pulso or {}).items(): vira(W,n,*x)
    mp={n:dedos((maos.get(n) if isinstance(maos,dict) else maos) or 'solta',t,.12,2. if n=='R' else 0) for n in 'LR'};B=np.empty_like(T)
    for j in W:
        i=Jn==j
        if not i.any(): continue
        if j[:4]=='hand': q=mao(1 if j=='handL' else -1,mp[j[-1]])[0];cm=q.mean((0,1));q=(q-cm)*1.15+cm
        else: q=T[i]
        B[i]=q@W[j][0].T+W[j][1]
    g=lambda v:np.asarray(v,float)*s+V(*o);return (g(B),C,E),{'W':W,'g':g,'juntas':Jn,'mao':{n:g(palma(W,n,.14)[0]) for n in 'LR'},'topo':g(W['head'][0]@V(0,9.6,0)+W['head'][1])}
