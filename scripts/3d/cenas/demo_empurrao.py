"""TESTE: o gancho de "eles se empurravam no abismo" (Journey), feito com as fichas de movimento de .claude/skills/three-d-*"""
import pecas
from objetos import *
from gigantes import *
from duelo import chapeu
from povo import _capuz
from don import HC,HR
RB=9.;AZ='#2f5f9e';OCRE='#eeb23e'
# ---- lugar
@unico
def _areal():
    """deserto com um buraco redondo de raio RB na origem"""
    m=M();r=np.random.default_rng(5);n=56;Rs=[RB,RB+.5,RB+1.5,RB+3.4,16,21,28,37,50,68,95,135,190];c=srgb('#cf9f63')
    h=lambda x,z,q:(3.4*math.sin(x*.075+z*.03)+2.4*math.sin(z*.09-x*.04+1))*min(1,max(0,q-17)/26)
    P=lambda q,a,k:V(q*math.sin(a),(.10 if k==1 else 0)+h(q*math.sin(a),q*math.cos(a),q)+r.uniform(-.04,.04)*(k>0),q*math.cos(a))
    G_=[[P(q*(1+.012*math.sin(i*2.3)) if k<2 else q,2*math.pi*i/n,k) for i in range(n)] for k,q in enumerate(Rs)]
    for k in range(len(Rs)-1):
        for i in range(n): m.quad(G_[k][i],G_[k+1][i],G_[k+1][(i+1)%n],G_[k][(i+1)%n],c*(1.12 if k==0 else 1),'x',v=.05)
    ys=[0,-1.1,-2.6,-5,-8.5,-13,-19,-28,-42,-70];pc=srgb('#a8703f');ant=G_[0]
    for k,y in enumerate(ys[1:]):   # parede em camadas, cada vez mais escura
        q=RB+(.55 if k%2==0 else .15)+r.uniform(0,.2);at=[V((q+r.uniform(-.22,.22))*math.sin(2*math.pi*i/n),y+r.uniform(-.2,.2),(q+r.uniform(-.22,.22))*math.cos(2*math.pi*i/n)) for i in range(n)];s=max(.02,math.exp(y/11))
        for i in range(n): m.quad(ant[i],ant[(i+1)%n],at[(i+1)%n],at[i],pc*s*(1.18 if k%2 else .92),'x',v=.10)
        ant=at
    for i in range(n): m.tri(ant[i],ant[(i+1)%n],V(0,-70,0),srgb('#050304'),'x')
    for i in range(18): a=r.uniform(0,6.28);q=r.uniform(20,75);rocha(m,(q*math.sin(a),-.3,q*math.cos(a)),V(1,.6,1)*r.uniform(.6,2.2),'x','#a8875f',n=4,ns=7,musgo=2)
    o=V(-34,-3,-150);f=[(0,46,.0),(18,35,.2),(38,22,.5),(58,9,.1),(80,2.5,.4)]   # a montanha, sempre a esquerda
    for (y0,a0,_),(y1,a1,_) in zip(f,f[1:]):
        for i in range(11): p=lambda y,a,i:o+V(a*math.sin(i*2*math.pi/11)*(1+.13*math.sin(i*5.1+y*.09)),y,.8*a*math.cos(i*2*math.pi/11));m.quad(p(y0,a0,i),p(y0,a0,i+1),p(y1,a1,i+1),p(y1,a1,i),srgb('#f4e6d2' if y0>35 else '#8f6f70'),'x',v=.10)
    return join(static(m),horizonte(-5.,'#a57c58',185.))
KM=V(-3.45,.16,-6.45)   # onde a mao dele agarra: a raiz que sai da parede
DR=V(.80,.10,.60)   # direcao da raiz
@unico
def _laje():
    m=M();d=DR/np.linalg.norm(DR);c=srgb('#7a5236');P=[KM-d*3.6+V(0,-.9,0),KM-d*2.2+V(0,-.22,0),KM-d*.9+V(0,.03,0),KM,KM+d*.42+V(0,.03,0),KM+d*.62+V(0,.20,.05)];w=[.42,.32,.21,.17,.14,.05]
    for i in range(5): e=P[i+1]-P[i];L=np.linalg.norm(e);lathe(m,[(-.06,w[i]),(L+.04,w[i+1])],'x',c*(1 if i%2 else .9),P[i],align(V(0,1,0),e),seg=7)
    spike(m,P[1],P[1]+V(-.1,.75,.5),.13,'x',c,4,1);spike(m,P[1],P[1]+V(.9,-.7,.3),.12,'x',c*.8,4,1);return static(m)
@unico
def _aviso():
    from truques import _texto
    m=M();box(m,(0,1.5,0),(.26,3.4,.22),'x','wood');b=srgb('#9a6a3e');box(m,(0,2.75,.16),(3.5,1.25,.18),'x',b)
    return join(static(m),put(_texto('ABISMO',3.0,.74,'#3a1c12'),(0,2.75,.27)))
# ---- coisas que balancam: corrente de pontos com peso. Arrasta, passa na frente na parada e assenta (ficha soft-parts-after-a-stop)
_sim={}
def pendulo(nome,raiz,u,n,l,g=30.,ar=1.6,vento=(0,0,0),chao=None):
    k=int(round(max(0,u)*30))
    if nome not in _sim:
        dt=1/240.;p=np.array([V(*raiz(-1.))+V(0,-l*i*.7,-l*i*.7) for i in range(n)]);q=p.copy();F=[]
        for j in range(int(11.5/dt)):
            x=j*dt-1.
            if j>=240 and (j-240)%8==0: F.append(p.copy())
            w=V(*vento)*(1+.5*math.sin(x*2.3)+.35*math.sin(x*5.1));v=(p-q)*(1-ar*dt);q=p;f=np.array([V(0,-g,0)+w*(i/n)*(1+.4*math.sin(x*7-i*.9)) for i in range(n)]);p=p+v+f*dt*dt
            for _ in range(10):
                p[0]=V(*raiz(x));d=p[1:]-p[:-1]
                for i in range(n-1): d=p[i+1]-p[i];L=np.linalg.norm(d)+1e-9;e=d*(1-l/L)*(.5 if i else 1);p[i+1]=p[i+1]-e;p[i]=p[i]+(e if i else 0)
            if chao is not None: p[1:,1]=np.maximum(p[1:,1],chao)
        _sim[nome]=F
    F=_sim[nome];return F[min(k,len(F)-1)]
def fita(P,w,cor,lado):
    m=M();c=srgb(cor);s=V(*lado);n=len(P);f=lambda i:s*w*(1+.35*i/n)+V(0,.06*math.sin(i*1.4),0)
    for i in range(n-1):
        for k,z in((1,1.),(-1,.82)): a,b=P[i],P[i+1];m.quad(a,b,b+f(i+1)*k*.5,a+f(i)*k*.5,c*z*(1.1 if i%2 else .95),'x')
    for k in(-.33,0,.33): m.tri(P[-1]+f(n)*(k-.16),P[-1]+f(n)*(k+.16),P[-1]+f(n)*k+(P[-1]-P[-2])*.8,c*.9,'x')
    return static(m)
# ---- o estranho: baixinho, manto azul remendado, lenco que esconde a boca
@unico
def _estranho():
    m=M();a=srgb(AZ);b=srgb('#234a80');pe=srgb('#8d5a3c');sp=lambda v,p:math.copysign(abs(v)**p,v);n,ns=8,14
    G_=[[HC+HR*np.array([sp(math.cos(q),.87)*sp(math.sin(g),.87),sp(math.sin(q),.87),sp(math.cos(q),.87)*sp(math.cos(g),.87)]) for g in(2*math.pi*i/ns for i in range(ns))] for q in(-math.pi/2+math.pi*k/n for k in range(n+1))]
    for k in range(n):
        for i in range(ns): j=(i+1)%ns;m.quad(G_[k][i],G_[k][j],G_[k+1][j],G_[k+1][i],pe,'head',v=.012)
    _capuz(m,a);o=srgb(OCRE)
    lathe(m,[(6.70,1.32),(7.10,1.50),(7.45,1.50),(7.62,1.36)],'head',o,seg=12,sz=1.02,cap=(0,0),cols=[o*.9,o,o*1.08]);lathe(m,[(6.05,1.18),(6.45,1.42),(6.95,1.30)],'spine',o*.92,seg=11,sz=.95,cap=(0,0))
    lathe(m,[(4.4,1.05),(5.4,1.18),(6.3,1.16),(6.8,.6)],'spine',a,seg=10,sz=.84);lathe(m,[(1.05,1.72),(2.6,1.46),(4.6,1.04)],'hips',a,seg=11,sz=.88,cols=[a*.86,a]);lathe(m,[(4.45,1.10),(4.80,1.12)],'hips',srgb('#6a4128'),seg=11,sz=.86,cap=(0,0))
    for x,y,w,h,c,j in((.62,2.3,.72,.70,'#6d9ccb','hips'),(-.70,3.2,.55,.60,'#b7774a','hips'),(-.45,5.6,.55,.50,'#6d9ccb','spine'),(-.2,1.55,.60,.55,'#3c7ab0','hips')):   # remendos com pontos
        q=lambda x,y:V(x,y,.92*math.sqrt(max(.05,(1.80-.155*y if j=='hips' else 1.22)**2-x*x))+.07);k=srgb(c);m.quad(q(x-w/2,y-h/2),q(x+w/2,y-h/2+.05),q(x+w/2-.04,y+h/2),q(x-w/2+.03,y+h/2-.04),k,j)
        for s in(-1,1): [box(m,q(x+s*w/2,y+d*h)+V(0,0,.03),(.17,.05,.04),j,srgb('#efe2c4')) for d in(-.28,.05,.34)]
    for s,N in((-1,'R'),(1,'L')):
        lathe(m,[(2.5,.44),(4.3,.52)],'thigh'+N,b,(s*.56,0,0),seg=7);lathe(m,[(.3,.42),(2.6,.46)],'shin'+N,srgb('#5a3a28'),(s*.62,0,0),seg=7);box(m,(s*.62,.26,.30),(.84,.5,1.5),'foot'+N,srgb('#4a2e20'),tap=(.8,.72),shift=(0,-.14))
        R=rot('z',s*13);S_=np.array([s*1.12,6.3,0]);at=lambda t:S_+R@np.array([0,-t,0]);lathe(m,[(-1.3,.44),(-.1,.52),(.2,.26)],'arm'+N,a,S_,R,seg=8);lathe(m,[(-1.02,.60),(-.2,.48),(.08,.42)],'fore'+N,a,at(1.16),R,seg=8,cols=[a*1.15,a]);[box(m,(0,0,0),(1,1,1),'hand'+N,pe) for _ in range(12)]
    T=np.array(m.t);j=np.array(m.j);k=np.isin(j,['head','hat']);pv=np.array([0,6.95,0]);T[k]=(T[k]-pv)*1.14+pv;return T,np.array(m.c),j,np.array(m.e,float)
ESC=.62
def estranho(pose,face,move,yaw=0,segura=(),pal=None,maos=None):
    """segura: ((lado, ponto no mundo, eixo do cabo), ...). Devolve a malha, as juntas e a funcao que leva um ponto dele ao mundo"""
    T,C,Jn,E=_estranho();W=mats(pose,(0,0,0),yaw);mv=V(*move);mp={'L':dedos('solta'),'R':dedos('solta')};mp.update({k:dedos(v) for k,v in(maos or {}).items()})
    for n,p,ax in segura:
        q=(V(*p)-mv)/ESC;reach(W,n,q)
        if ax is not None:
            for _ in range(4): empunha(W,n,ax);c,_b=palma(W,n,.14);h=W['hand'+n][0]@np.array(J['hand'+n][1])+W['hand'+n][1];reach(W,n,q+(h-c))
            empunha(W,n,ax);mp[n]=dedos('punho')
    e=expr(face) if isinstance(face,str) else dict(face);e['olho']*=1.10
    if pal is not None: e['pal']=e['pal']+(1-e['pal'])*pal
    ft,fc=rosto(e,0,0,srgb('#8d5a3c'),srgb('#3a2418'),srgb('#2a1712'));k=ft[...,1].mean(1)>7.55;ft,fc=ft[k],fc[k];o=np.empty_like(T)   # a boca fica atras do lenco
    for j in J:
        i=Jn==j
        if i.any(): o[i]=(mao(1 if j=='handL' else -1,mp[j[-1]])[0] if j[:4]=='hand' else T[i])@W[j][0].T+W[j][1]
    r=join((o,C,E),(ft@W['head'][0].T+W['head'][1],fc,np.zeros(len(ft))));g=lambda j,p:(W[j][0]@V(*p)+W[j][1])*ESC+mv;return (r[0]*ESC+mv,r[1],r[2]),W,g
# ---- o cajado: a ponta de baixo em P e a direcao d, da ponta para o gancho do lampiao
LC=7.4
@unico
def _cajado():
    m=M();c=srgb('#7a4d2e');lathe(m,[(0,.15),(.12,.19),(3.,.14),(LC-.6,.15)],'x',c,seg=7,cols=[c*.8,c,c*1.1]);Q=[V(0,LC-.6,0),V(0,LC,.10),V(0,LC+.42,.45),V(0,LC+.38,.95),V(0,LC+.05,1.15)]
    for a,b in zip(Q,Q[1:]): d=b-a;L=np.linalg.norm(d);lathe(m,[(-.05,.14),(L+.03,.12)],'x',c*1.1,a,align(V(0,1,0),d),seg=6)
    for y in(2.9,3.2,3.5): lathe(m,[(y,.19),(y+.16,.19)],'x',srgb('#c9ae7c'),seg=7)
    return static(m)
@unico
def _lampiao():   # apagado
    m=M();k=srgb('#5b4a3a');lathe(m,[(-.62,.36),(-.30,.08)],'x',k,seg=6);lathe(m,[(-1.62,.36),(-1.45,.38)],'x',k,seg=6);lathe(m,[(-1.45,.27),(-.62,.25)],'x',srgb('#c9d3cf')*.75,seg=6);lathe(m,[(-.32,.04),(.05,.04)],'x',k,seg=4)
    for i in range(6): a=2*math.pi*(i+.5)/6;box(m,(.33*math.sin(a),-1.05,.33*math.cos(a)),(.06,.85,.06),'x',k)
    return static(m)
# ---- tempos (segundos na cena)
def H_(): return em('empurrao','empurra')+.05   # o toc
SOLTA=.26;B1=.74;B2=2.36;POUSO=3.95   # depois do toc: a mao escapa, corte para cima, corte para o estranho, o chapeu pousa
PE=V(2.75,0,-9.95);YE=-20
def volta(x,f=9.,a=5.): return math.exp(-a*x)*math.cos(f*x) if x>0 else 1.   # chega, passa e assenta
def lugar(u):
    """a corrida do estranho: velocidade constante e freada curta na beira"""
    v=10.5;c=1.42;f=.36;s=v*u if u<c else v*c+v*(min(u-c,f)-min(u-c,f)**2/(2*f));t_=v*c+v*f/2;k=(t_-s);return PE+V(.22*k,0,-k),k
def ponta(u):
    """(ponta do cajado, direcao, a que distancia da ponta ficam as maos)"""
    h=H_();p,k=lugar(u);a=V(p[0]-.95,.25+.22*abs(math.sin(u*13))*(k>.02),p[2]+.75);da=V(-.05,1,-.14+.10*math.sin(u*13)*(k>.02));T_=testa(h)[0]
    of=T_+V(1.62,.30,.0)+V(.05*math.sin(u*2.6),.07*math.sin(u*3.4),0);MO=V(2.45,2.85,-8.75);k1=rampa(u,1.92,2.42);k1=k1+.10*math.sin(max(0,min(1,(u-2.42)/.5))*math.pi)*(u>2.42)
    r1=T_+V(2.30,1.75,-1.25);ant=rampa(u,h-.62,h-.16);ba=min(1,max(0,(u-h+.075)/.075))**2;P=mix(a,of,k1)
    P=mix(P,r1,ant);P=mix(P,T_,ba)
    if u>h: P=T_+(T_-r1)/np.linalg.norm(T_-r1)*.42*math.sin(min(1,(u-h)/.10)*math.pi/2)-(T_-r1)/np.linalg.norm(T_-r1)*.9*rampa(u,h+.34,h+.9)
    d=mix(da,MO-P,min(1,max(0,k1)));d=d/np.linalg.norm(d);return P,d,mix(2.35,np.linalg.norm(MO-P)-.35,min(1,k1))
# ---- o Donecker pendurado
G_=58.   # gravidade: ele tem 10 unidades de altura
def _corpo_pend(u):
    h=H_();x=u-h;ag=rampa(u,2.05,2.6);s=math.sin;ch=(1-.65*ag);ba=max(0,1-x/.5) if x>0 else 0;an=rampa(u,h-.55,h-.1)
    p=dict(bob=0,spine=(-3+2*s(u*3),6*ag,4+3*s(u*2.4)),head=(-14-9*ag+3*s(u*6)*ch+5*an,22+12*ag+7*s(u*2.1)*ch,-5-5*ag),thighL=(-20+30*s(u*9)*ch,0,8),thighR=(-6-30*s(u*9)*ch,0,-6),shinL=(38+20*s(u*9+1)*ch,0,0),shinR=(32-20*s(u*9+1)*ch,0,0),footL=(24,0,0),footR=(24,0,0),armL=(-20,0,30),foreL=(-30,0,0))
    if x>0:   # a cabeca vai para tras com o toque, passa do ponto e volta
        k=min(1,x/.055)*(.35+.65*math.exp(-x*5));a,b,c=p['head'];p['head']=(a-30*k,b-16*k,c+16*k);p['spine']=(p['spine'][0]-9*k,p['spine'][1]-8*k,p['spine'][2]+4*k)
    return p
def rosto_don(u):
    h=H_();x=u-h;f=mixe(expr('medo'),expr('surpreso',ab=.16,ox=.05),rampa(u,1.45,1.75));f=mixe(f,expr('feliz',ab=.20,ox=.05,oy=.03),rampa(u,2.2,2.55));f=mixe(f,expr('curioso',ox=.06,oy=.05),rampa(u,h-.42,h-.2))
    if x>0: f=mixe(expr('dor',ab=.12),expr('medo',ab=.75,olho=1.22),rampa(x,.12,.26))
    return f
def balanco(u): h=H_();x=u-h;return 6.*math.sin(u*2.5+.3)*(1-.6*rampa(u,2.,2.7))+(7*(1-math.exp(-x*9)) if x>0 else 0)
YD=16
def _punho(u):
    '''punho fechado em volta da raiz, qualquer que seja o balanco'''
    a=(rot('y',YD)@rot('z',balanco(min(u,H_()+SOLTA)))).T@(DR/np.linalg.norm(DR));f=V(-.25,1,0);f=f-a*(f@a);f/=np.linalg.norm(f);return {'R':(tuple(f),tuple(-np.cross(f,a)))}
def _monta(u,alvoL=None,mL='aberta'):
    x=u-H_();p=_corpo_pend(u);so=rampa(x,SOLTA-.10,SOLTA+.02);md=('segurar','aberta',so)
    hand=[('R',(-2.86,7.72,.55))];R=rot('y',YD)@rot('z',balanco(min(u,H_()+SOLTA)));W0=mats(p)
    if alvoL is not None:
        q=posed(p,'neutro',hand=hand,maos={'R':'segurar'},pulso=_punho(u))[3];c=palma(q,'R',.17,-.02)[0];l=R.T@(V(*alvoL)-KM)+c;A,b=W0['spine'];l=A.T@(l-b);l=mix((1.75,5.2,1.7),l,rampa(u,2.05,2.6)) if x<=0 else mix(_monta_l(),(2.75,6.3,.9),livre(x/.16));hand.append(('L',tuple(l)))
    q=posed(p,rosto_don(u),t=u*1.5,wind=.30,back=.15,hand=hand,maos={'R':md,'L':mL},pulso=_punho(u),fala=False,sem=('hat',));c=palma(q[3],'R',.17,-.02)[0];return q,R,c
_ml=[]
def _monta_l():
    '''onde estava a mao livre, no espaco do peito, no instante do toque'''
    if not _ml:
        h=H_()-1e-3;P=testa(H_())[0]+V(1.45,-.22,.30);p=_corpo_pend(h);q=posed(p,'neutro',hand=('R',(-2.86,7.72,.55)),maos={'R':'segurar'},pulso=_punho(h))[3];c=palma(q,'R',.17,-.02)[0];R=rot('y',YD)@rot('z',balanco(h));A,b=mats(p)['spine'];_ml.append(A.T@(R.T@(P-KM)+c-b))
    return _ml[0]
_tc={}
def testa(u):
    """ponto da testa e do chapeu no mundo"""
    k=round(u,3)
    if k not in _tc: q,R,c=_monta(u);A,b=q[3]['head'];_tc[k]=(R@(A@V(.20,9.35,1.30)+b-c)+KM,R@(A@V(0,8.92,-.02)+b-c)+KM,R@A)
    return _tc[k]
def cai(x): return .5*G_*max(0,x)**2
def pendurado(u):
    h=H_();x=u-h-SOLTA;T_=testa(H_())[0];P=T_;q,R,c=_monta(u,P+V(1.45,-.22,.30),('aberta','segurar',.25+.2*math.sin(u*5)))
    if x<=0: return (q[0]-c)@R.T+KM,q[1],q[2]
    # solto: o quadril desce primeiro, bracos e capa ficam para cima
    k=rampa(x,0,.22);p=pm(_corpo_pend(u),dict(spine=(-10,0,0),head=(-26,24,0),armL=(-150,0,28),armR=(-160,0,-20),foreL=(-22,0,0),foreR=(-22,0,0),thighL=(-52+18*math.sin(u*17),0,12),thighR=(-34-18*math.sin(u*17),0,-12),shinL=(46,0,0),shinR=(40,0,0)),k)
    q2=posed(p,rosto_don(u),t=u*3,wind=.5+.4*k,back=-.2,maos='aberta',fala=False,sem=('hat',),hand=(('R',tuple(mix((-2.86,7.72,.55),(-2.5,7.7,.9),k))),('L',tuple(mix((2.75,6.3,.9),(2.5,7.5,1.0),k)))));o=KM-R@c;return q2[0]@R.T+o+V(.25*x,-cai(x),1.6*x),q2[1],q2[2]
# ---- o chapeu: pula com o toque, freia no ar e desce como folha ate o capuz
def topo(u): return V(2.75,5.72,-9.72)
def chapeu_em(u):
    """(centro, rotacao)"""
    h=H_();x=u-h
    if x<=0: _,o,R=testa(u);return o,R
    _,o,R=testa(h);y=x;fim=POUSO;al=topo(u)
    if y>=fim: return al,None
    sob=o[1]+11.2*(1-math.exp(-2.9*y));z=y/fim;des=rampa(y,.75,fim)*0+max(0,(y-.55)/(fim-.55))**1.25;Y=sob*(1-des)+al[1]*des;w=max(0,(y-.6))*3.05;am=1.75*min(1,max(0,y-.5)/.6)*(1-rampa(y,fim-.75,fim));X=mix(o,al,sm(y/(fim-.15)))
    c=V(X[0]+am*math.sin(w),Y+.30*am*math.cos(2*w),X[2]+.5*am*math.cos(w*.7)*(1-z));g=rampa(y,.0,.9);Q=rot('z',-17*am*math.cos(w)*g)@rot('x',8*am*math.sin(w*.8))@rot('y',40+y*70*(1-z*.55));Q0=rot('x',-300*(1-math.exp(-3.2*y))*(1-g))@R;return c,Q if g>.98 else rot('x',-360*(1-rampa(y,0,.9)) if y<.9 else 0)@rot('y',40+y*70)@rot('z',-17*am*math.cos(w))
def ch_malha(c,R,s=1.): q=chapeu();return (q[0]*s)@R.T+c,q[1],q[2]
def baforada(o,x,n=16,s=1.,seed=3): return poeirao(o,x*2.2,n,seed,.16*s,2.4,'#dcb57c',.55) if 0<x<1.05 else None
# ---- planos
def lenco_raiz(u): p,k=lugar(u);return p+V(.25,4.15,-.72)
def gancho_raiz(u): P,d,_=ponta(u);return P+_eixo(d)@V(0,LC+.05,1.15)
def _eixo(d):
    d=V(*d)/np.linalg.norm(d);z=V(0,0,1)-d*d[2];z=z if np.linalg.norm(z)>.2 else V(0,1,0)-d*d[1];z/=np.linalg.norm(z);return np.stack([np.cross(d,z),d,z],1)
def cajado_(P,d): return put(_cajado(),P,R=_eixo(d))
def lampiao_(N): return put(_lampiao(),N[0],R=align(V(0,-1,0),N[-1]-N[0]))
def pose_est(u):
    h=H_();p,k=lugar(u);co=1-rampa(u,1.45,1.78);w=walk(u*15.5,1.15,spine=(17,0,0),head=(-10,0,0));pa=idle(u,spine=(4,0,0),head=(6,0,0));x=u-1.72;fr=math.exp(-6*x)*math.sin(11*x)*(x>0)   # freada: o corpo passa da linha e volta
    of=rampa(u,1.95,2.45);an=rampa(u,h-.62,h-.16);ba=min(1,max(0,(u-h+.09)/.09))
    q=pm(pa,w,co);a=V(*q['spine'])+V(13*of-15*an*(1-ba)+15*ba+20*fr,-6*of+20*an*(1-ba)-16*ba,0);q['spine']=tuple(a);q['bob']=q.get('bob',0)-.30*of-.25*ba+.12*an*(1-ba);hd=V(*q['head'])+V(14*of+4*ba-8*fr,-14*of,8*an*(1-ba));q['head']=tuple(hd)
    st=max(of,0);q['thighL']=tuple(V(*q['thighL'])*(1) if 'thighL' in q else V(0,0,0));q['thighL']=tuple(V(*q['thighL'])+V(-24,0,6)*st);q['shinL']=tuple(V(*q.get('shinL',(0,0,0)))+V(28,0,0)*st);q['thighR']=tuple(V(*q.get('thighR',(0,0,0)))+V(16,0,-6)*st);q['shinR']=tuple(V(*q.get('shinR',(0,0,0)))+V(12,0,0)*st);return q
SOL=dict(cen=(0,1,-7),ext=22)
def s_empurrao(u,D,t):
    h=H_();x=u-h
    if x<B1:
        p,k=lugar(u);P,d,gr=ponta(u);f=mixe(expr('surpreso',ab=0),expr('feliz',baixo=.12),rampa(u,1.9,2.3));f=mixe(f,expr('ironico',pal=.30),rampa(u,h-.6,h-.35));e_,W,g=estranho(pose_est(u),f,p,YE,(('R',P+d*gr,d),('L',P+d*(gr+1.05),d)));N=pendulo('lenco',lenco_raiz,u,11,.42,16,2.6,(-3,2,-7),.12);NL=pendulo('lampiao',gancho_raiz,u,3,.32,75,5.0)
        L=[_areal(),_laje(),put(_aviso(),(-4.6,-.1,-14.5),14,1.15,rot('y',10)@rot('z',9)),e_,fita(N,.62,OCRE,(.85,0,.35)),cajado_(P,d),lampiao_(NL),pendurado(u)]
        if x<=0: L.append(ch_malha(*chapeu_em(u)))
        else: L.append(ch_malha(*chapeu_em(u)))
        for i in range(9):   # poeira de cada passo
            tp=.10+i*.2027
            if tp<1.62: L.append(baforada(lugar(tp)[0]+V(.3*(-1)**i,0,-.2),u-tp,9,.75,i))
        L.append(baforada(PE+V(0,0,.7),u-1.50,18,1.25,30));L.append(baforada(KM+V(0,0,-.3),x-SOLTA,12,.8,31))
        for i in range(8):   # pedrinhas que se soltam da laje
            y=u-(.25+.47*i) if i<6 else x-SOLTA-.03*i
            if 0<y<1.1: L.append(put(_pedrinha(),KM+V(-.3+.22*(i%4),-.5-cai(y),.35+.6*y),y*400+i*70,.7+.2*(i%3)))
        if 0<x<.30: L.append(burst(testa(h)[0]+V(.25,.15,.35),x,14,'#fff0c0',4,9,.17,.30))
        z=sm(u/h);eye=mix((.62,2.5,8.6),(.22,1.7,7.2),z);at=mix((-.62,.15,-8),(-.48,-.05,-8),z);q=rampa(x,0,.10)*(1-rampa(x,.2,.7));eye=eye+V(-.15,-.1,-.9)*q;at=at+V(0,-1.6*rampa(x,SOLTA+.08,B1),0)
        return tela(join(*L),eye,at,53,'areia',[(1.2,1.5,-1.0,.62,.44,.28,11)],t=t,shake=.20*max(0,1-x/.16)*(x>0),**SOL)
    if x<B2:   # de cima: ele some la embaixo, e o chapeu fica
        y=x-B1;z=y/(B2-B1);fy=-9-34*y-12*y*y;q=posed(idle(t,root=(-78,0,0),spine=(-8,0,0),head=(18,8*math.sin(t*9),0),armL=(-70+30*math.sin(t*21),0,74),armR=(-70-30*math.sin(t*21),0,-74),thighL=(-46+26*math.sin(t*19),0,16),thighR=(-46-26*math.sin(t*19),0,-16),shinL=(44,0,0),shinR=(44,0,0)),expr('medo',ab=.85,olho=1.22),(0,0,0),0,t=t*3,wind=.5,back=-.5,maos='aberta',fala=False,sem=('hat',))
        R=rot('y',22+75*y)@rot('z',9*math.sin(y*6));q=((q[0]-V(0,1,-5))@R.T+V(-.2,fy,-3.4),q[1],q[2]);yy=B1
        p,_=lugar(u);P,d,gr=ponta(u);e_,W,g=estranho(idle(u,spine=(22,-6,0),head=(26,-8,0),bob=-.3),'curioso',p,YE,(('R',P+d*gr,d),('L',P+d*(gr+1.05),d)));N=pendulo('lenco',lenco_raiz,u,11,.42,16,2.6,(-3,2,-7),.12);NL=pendulo('lampiao',gancho_raiz,u,3,.32,75,5.0)
        eye=mix((.35,20.5,-1.6),(.35,18.6,-2.0),sm(z));at=mix((.35,-30,-5.6),(.25,-30,-5.2),z);lz=[(-.2,fy+7,-3.4,1.5,1.05,.7,9)]
        return tela(join(_areal(),_laje(),e_,fita(N,.62,OCRE,(.85,0,.35)),cajado_(P,d),lampiao_(NL),q,ch_malha(*chapeu_em(u))),eye,at,50,dict(G['areia'],fog=((.05,.035,.03),.004,(.05,.03,.03),.5)),lz,t=t,cen=(0,1,-5),ext=24)
    # o estranho, sozinho
    y=x-B2;z=(u-h-B2)/(D-h-B2);po=x-POUSO;ol=rampa(po,.62,.92);lev=rampa(po,.62,.86)+.12*math.sin(min(1,max(0,(po-.86)/.4))*math.pi);am=math.exp(-7*po)*math.sin(15*po) if po>0 else 0
    esp=rampa(y,.45,.75)*(1-rampa(y,1.0,1.3));ap=idle(u,spine=(15*(1-rampa(y,.9,1.4))+5*esp,0,0),head=(24*(1-rampa(y,.95,1.4))+6*esp-3*rampa(y,1.,1.4)+9*am+1*ol,-6+26*rampa(y,.95,1.35)*0,0+7*rampa(po,1.05,1.3)),bob=-.10-.38*am,thighL=(-6-16*am,0,5),shinL=(6+22*am,0,0),thighR=(-6-16*am,0,-5),shinR=(6+22*am,0,0))
    f=mixe(expr('sereno',oy=-.05,sorr=0),expr('surpreso',ab=0,oy=.07),rampa(y,.95,1.25));f=mixe(f,expr('sereno',pal=.16,altL=.16,altR=.16),rampa(po,.35,.62));pis=max(max(0,1-abs(po-a)/.075) for a in(1.12,1.40));f=mixe(f,expr('feliz',altL=.18,altR=.18),rampa(po,1.5,1.7))
    base=PE+V(-.0,0,0);yaw=-3;R0=rot('y',yaw);P=base+R0@V(-1.72,.05,.62);d=V(-.035,1,-.03);W0=mats(ap,(0,0,0),yaw);cab=lambda q:(W0['head'][0]@V(*q)+W0['head'][1])*ESC+base
    if po<0: c,R=chapeu_em(u);R=rot('y',0)@R;c=c+(cab((0,8.86,.0))-topo(u))*rampa(y,.2,1.4)
    else:   # pousa, escorrega ate os olhos; depois ele empurra a aba com a mao
        r=W0['head'][0];cai_=rampa(po,.0,.16);c=mix(cab((0,8.86,0)),cab((0,7.72,.16)),cai_*(1-lev));c=mix(c,cab((0,8.62,.02)),lev);R=r@rot('x',10*cai_*(1-lev)-5*lev+8*am)@rot('z',6*am+4*lev)
    aba=c+R@V(1.05,.10,1.55);mL=mix(base+R0@V(1.05,2.35,.35),aba+V(.05,-.16,.06),rampa(po,.40,.62)*(1-rampa(po,1.0,1.35)));k=rampa(po,.40,.62)*(1-rampa(po,1.0,1.35))
    e_,W,g=estranho(ap,f,base,yaw,(('R',P+d*3.0,d),('L',mL,None)),pis,{'L':('solta','aberta',k)});pr=lambda w:cab0(w);NL=_lamp_c(u,P,d);N=_lenco_c(u,base)
    L=[_areal(),_laje(),put(_aviso(),(-4.6,-.1,-14.5),14,1.15,rot('y',10)@rot('z',9)),e_,fita(N,.62,OCRE,(.85,0,.35)),cajado_(P,d),lampiao_(NL),ch_malha(c,R)]
    if y>.42: L.append(poeirao((.6,-3.2+3.0*rampa(y,.42,1.1),-6.4),(y-.42)*1.25,110,7,.30,2.2,'#e2bd88',.13))   # o baque, la do fundo
    L.append(motes(t,26,(1.5,3,-6),(9,8,6),3,'#ffe6b0',.045,.3,1.4,1.6));k=sm(z);eye=mix((1.2,3.0,3.4),(2.2,3.7,-.4),k);at=mix((2.1,3.75,-9.9),(2.6,3.75,-9.9),k)
    return tela(join(*L),eye,at,46,'areia',[(1.2,4.5,-4.5,.42,.32,.22,9)],t=t,cen=(1,2,-9),ext=20)
def cab0(w): return w
def _lamp_c(u,P,d): return pendulo('lampiao_c',lambda x:P+_eixo(d)@V(.10*math.sin(max(0,x)*1.7),LC+.05,1.15),u,3,.32,46,.8,(2,0,1))
def _lenco_c(u,base): return pendulo('lenco_c',lambda x:base+V(.25,4.15,-.72),u,11,.42,16,2.6,(7,2.6,-2.5),.12)
@unico
def _pedrinha(): m=M();rocha(m,(0,0,0),(.24,.18,.2),'x','#a87a4c',n=3,ns=5,am=.2,musgo=2);return static(m)
SC={'empurrao':s_empurrao}
EMO={'empurrao':'medo feliz surpreso'}
def titulos(a,name,u,D,t):
    if name not in SC: return a
    x=u-H_()-B1-.04;al=1-rampa(u,H_()+B2-.30,H_()+B2-.04);return np.clip(bate(a.astype(np.float32),'EMPURROU?!',330,121,x,(255,214,96),al,e0=1.1),0,255).astype(np.uint8)
CORTE=0
EV={'empurrao':lambda d:[('3d/vento',0,.45),*[('3d/pe_descalco',.12+i*.2027,.55,.18) for i in range(7)],('3d/arrasta',1.42,.35,.4),('whoosh',1.95,.30),('whoosh',H_()-.14,.8),('3d/toc',H_(),1.5),('3d/pedra_cai',H_()+SOLTA,.5,.9),('3d/teste-grito',H_()+SOLTA+.10,1.0),('impact',H_()+B1+.04,.7),('3d/tombo_longe',H_()+B2+.38,1.2),('3d/sopro',H_()+B2+.45,.4,.8),('3d/pe_descalco',H_()+POUSO,.8,.2),('3d/sininho',H_()+POUSO+.95,.35)]}
def curvas(S,tot):
    h=H_();return [(0,.34),(h-.62,.34),(h-.5,.03),(h+.6,.03),(h+.8,.40),(h+B2-.1,.34),(h+B2+.1,.05),(tot,.05)],[(0,0),(tot,0)],[],.5
