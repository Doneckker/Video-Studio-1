"""O viajante do deserto (Journey) e o lugar dele. Malha nossa, feita em codigo, sem arquivo do jogo.
Tracos conferidos nas imagens oficiais (loja da Steam, Wikipedia e site do estudio): capuz estreito e reto no alto, com dois biquinhos; rosto escuro, so com dois
olhos claros; manto em forma de sino, que alarga ate a barra; barra bordada em dourado; cachecol comprido e fino, com simbolos que brilham, voando atras dele;
pernas finas, escuras e pontudas. Do roteiro: manto azul remendado, baixinho, cajado com lampiao apagado, que so acende quando ele encontra alguem.
Pessoas do jogo de verdade tem manto vermelho; o azul e os bracos (para segurar o cajado) sao nossos."""
import pecas
from gigantes import *
from don import empunha
import povo
AZUL_,AZ_ESC,OURO_V,ESCURO='#3468bd','#234b91','#e8b043','#130d14'
RM=['#c8763a','#7fa6c9','#b9503f']   # panos dos remendos
VS=.62   # escala: ele tem 6.2 de altura e o Donecker, 10.4
_sp=lambda v,p:math.copysign(abs(v)**p,v)
# ---- capuz: meias larguras por altura
_HY=np.array([6.62,6.95,7.40,7.95,8.50,9.05,9.50,9.66]);_HX=np.array([.86,1.06,1.17,1.18,1.09,.95,.82,.74]);_HZ=np.array([.82,1.02,1.12,1.12,1.02,.88,.74,.66]);_HC=np.array([.0,.02,.05,.05,.01,-.05,-.10,-.12])
def _cap(y,b,eps=0.):
    f=lambda A:np.interp(y,_HY,A);return V((f(_HX)+eps)*_sp(math.sin(b),.80),y,(f(_HZ)+eps)*_sp(math.cos(b),.80)+f(_HC))
_AB=lambda a,k=1.:(7.92+.80*k*math.sin(a),math.radians(47)*k*math.cos(a)*(1-.10*math.sin(a)))   # contorno do rosto: altura e angulo
@unico
def _v_corpo():
    m=M();a=srgb(AZUL_);d=srgb(AZ_ESC);g=srgb(OURO_V);pr=srgb(ESCURO);n=22
    for k in range(len(_HY)-1):
        for i in range(n):
            b0,b1=[2*math.pi*(i+j+.5)/n for j in(0,1)];m.quad(_cap(_HY[k],b0),_cap(_HY[k],b1),_cap(_HY[k+1],b1),_cap(_HY[k+1],b0),a*(1.10 if i%2 else .92)*(1.06 if k>4 else 1.),'head',v=.04)
    tp=V(0,9.92,-.12)
    for i in range(n): b0,b1=[2*math.pi*(i+j+.5)/n for j in(0,1)];m.tri(_cap(9.66,b0),_cap(9.66,b1),tp,a*(1.04 if i%2 else .92),'head')
    for s in(-1,1): spike(m,(s*.46,9.52,-.12),(s*.60,9.90,-.16),.27,'head',a*1.12,5,.9)   # os dois biquinhos
    for k in range(4):   # rosto: so escuro, colado na curva do capuz
        for i in range(24):
            q0,q1=2*math.pi*i/24,2*math.pi*(i+1)/24;f=lambda q,r:_cap(*_AB(q,r),.036)
            m.quad(f(q0,max(k/4,1e-3)),f(q1,max(k/4,1e-3)),f(q1,(k+1)/4),f(q0,(k+1)/4),pr*(1.+.5*(k==3)),'head',v=0)
    for i in range(24):   # a bainha dourada do capuz
        p,q=[_cap(*_AB(2*math.pi*j/24,1.03),.05) for j in(i,i+1)];e=q-p;box(m,(p+q)/2,(.13,np.linalg.norm(e)+.03,.13),'head',g*(1.05 if i%2 else .92),align(V(0,1,0),e))
    lathe(m,[(6.34,1.02),(6.60,1.20),(6.92,1.12),(7.08,.92)],'spine',d*1.25,seg=12,sz=.92,cols=[d*1.35,d*1.15,d*1.3]);lathe(m,[(6.30,1.04),(6.40,1.10)],'spine',g,seg=12,sz=.92,cap=(0,0))   # volta do cachecol
    for s,N in((-1,'R'),(1,'L')):
        Rz=rot('z',s*13);S=V(s*1.12,6.3,0);at=lambda q:S+Rz@V(0,-q,0)
        lathe(m,[(-1.24,.31),(-.6,.36),(-.05,.40),(.18,.20)],'arm'+N,a*.92,S,Rz,seg=8);elipsoide(m,at(1.16),(.32,.31,.32),'fore'+N,a*.95,4,8)
        lathe(m,[(-1.10,.50),(-.55,.39),(.02,.31)],'fore'+N,a,at(1.16),Rz,seg=9,cap=(1,0));lathe(m,[(-1.14,.51),(-1.00,.53)],'fore'+N,g,at(1.16),Rz,seg=9,cap=(0,0))
        for _ in range(12): box(m,(0,0,0),(1,1,1),'hand'+N,srgb('#4a3630'))
        lathe(m,[(2.5,.20),(4.3,.30)],'thigh'+N,srgb('#33232a'),(s*.52,0,0),seg=6);lathe(m,[(0.,.04),(.22,.13),(1.3,.16),(2.75,.21)],'shin'+N,srgb('#33232a'),(s*.54,0,0),seg=6)
        lathe(m,[(.95,.18),(1.08,.18)],'shin'+N,g*.8,(s*.54,0,0),seg=6,cap=(0,0))
    return np.array(m.t),np.array(m.c),np.array(m.e,float),np.array(m.j)
# ---- olhos: o rosto inteiro dele e isto
OLHOS=dict(normal=(.135,.215,0,0,0),inocente=(.165,.235,0,.05,0),espanto=(.20,.27,0,.02,0),desconfiado=(.15,.20,.52,0,0),triste=(.145,.20,.34,-.03,-1),feliz=(.19,.13,0,0,2),fechado=(.17,.022,0,-.05,0),sereno=(.15,.17,.30,0,0),bravo=(.15,.20,.38,0,1))
def _v_olhos(m,cara,t,ox=0,oy=0,pisca=None):
    """cara: nome de OLHOS ou (nome, nome, mistura)"""
    if isinstance(cara,tuple): cara=cara[0] if cara[2]<.5 else cara[1]
    rx,ry,tampa,dy,tp=OLHOS[cara];c=(t+.7)%3.3;k=max(0,1-abs(c-.25)/.09) if pisca is None else pisca;cor=srgb('#fff4d6')
    for s in(-1,1):
        cx,cy=s*.35+ox,7.95+dy+oy;f=lambda x,y:_cap(y,math.asin(min(.98,max(-.98,_sp(x/np.interp(y,_HY,_HX),1/.80)))),.055)
        if tp==2:   # arco de quem sorri
            P=[(cx+rx*math.cos(q),cy-.06+.17*math.sin(q)) for q in np.linspace(.12,math.pi-.12,8)]
            for (x0,y0),(x1,y1) in zip(P,P[1:]): m.quad(f(x0,y0-.045),f(x1,y1-.045),f(x1,y1+.045),f(x0,y0+.045),cor,'x',2.3,v=0)
            continue
        h=max(.03,ry*(1-.92*k));P=[]
        for q in np.linspace(0,2*math.pi,14,endpoint=False):
            x,y=rx*math.cos(q),h*math.sin(q);lim=h*(1-2*tampa*.62)+(x*s*(.55 if tp==1 else -.55 if tp==-1 else 0) if tp else 0);P.append((cx+x,cy+min(y,lim) if tampa else cy+y))
        ce=f(cx,cy-(.25*h if tampa else 0))
        for p,q in zip(P,P[1:]+P[:1]): m.tri(ce,f(*p),f(*q),cor,'x',2.3)
# ---- manto: aneis do pescoco ate a barra, refeitos a cada quadro (vento, passo e peso)
_MY=np.array([6.95,6.55,6.00,5.25,4.40,3.55,2.92,2.76,2.38,2.22]);_MR=np.array([.62,1.08,1.35,1.60,1.88,2.18,2.40,2.45,2.60,2.66]);NM=22
def _manto(W,t,vento,abre=0.,brilho=0.,incha=0.):
    A,b=W['spine'];H_,h=W['hips'];Q=W['root'][0];w=Q.T@V(*vento);g=np.zeros((len(_MY),NM+1,3));an=2*math.pi*np.arange(NM+1)/NM
    for k,(y,r) in enumerate(zip(_MY,_MR)):
        v=(6.95-y)/4.73;rr=r*(1+abre*v)*(1+.055*v*np.sin(an*5+.6)+.030*v*np.sin(an*3-t*3.1+k*.5))+incha*math.sin(math.pi*v)
        P=np.stack([rr*np.sin(an),np.full(NM+1,y)+.10*v*v*np.sin(an*4+t*2.3)*(k>4),.88*rr*np.cos(an)],1);P=P+w*(.62*v**1.7)[()] if np.ndim(v)==0 else P;q=sm(v*1.35);g[k]=(P@A.T+b)*(1-q)+(P@H_.T+h)*q
    m=M();a,d,o=srgb(AZUL_),srgb(AZ_ESC),srgb(OURO_V);cores=[a*1.08,a*1.04,a,a*.97,a*.93,a*.90,o,d*.95,o*1.06]
    for k in range(len(_MY)-1):
        for i in range(NM): m.quad(g[k,i],g[k,i+1],g[k+1,i+1],g[k+1,i],cores[k]*(1.09 if i%2 else .93),'capa',(1.5*brilho if k in(6,8) else 0),v=.03)
    ce=g[-1,:-1].mean(0)+V(0,0,0);[m.tri(ce+(g[-1,i]-ce)*.96,ce+(g[-1,i+1]-ce)*.96,ce+(g[4,:-1].mean(0)-ce)*.8,d*.35,'capa') for i in range(NM)]   # forro escuro
    n=lambda k,i:(lambda x:x/np.linalg.norm(x))(np.cross(g[k,i+1]-g[k,i],g[k+1,i]-g[k,i]))
    for i in range(NM):   # bordado da barra
        p=(g[7,i]+g[7,i+1]+g[8,i]+g[8,i+1])/4;x=(g[7,i+1]-g[7,i])*.26;y=(g[8,i]-g[7,i])*.36;N=n(7,i);N=N if N@(p-ce)>0 else -N;p=p+N*.035;m.quad(p-x,p-y,p+x,p+y,o*1.15,'capa',.12+2.4*brilho,v=0)
    for i,k,wd,cor in((2,4,.30,RM[0]),(18,3,.27,RM[1]),(12,4,.32,RM[2]),(7,5,.24,RM[1])):   # remendos costurados
        p=(g[k,i]+g[k,i+1]+g[k+1,i]+g[k+1,i+1])/4;N=n(k,i);N=N if N@(p-g[k,:-1].mean(0))>0 else -N;x=g[k,i+1]-g[k,i];x/=np.linalg.norm(x);y=np.cross(N,x);c,s_=math.cos(.2*(-1)**i),math.sin(.2*(-1)**i);x,y=x*c+y*s_,y*c-x*s_;p=p+N*.05
        m.quad(p-x*wd-y*wd*1.15,p+x*wd-y*wd*1.15,p+x*wd+y*wd*1.15,p-x*wd+y*wd*1.15,srgb(cor),'capa',v=.03);p=p+N*.02
        for q in range(-1,2):
            for s in(-1,1): o1=p+x*q*wd*.62+y*s*wd*1.15;m.quad(o1-x*.03-y*.09,o1+x*.03-y*.09,o1+x*.03+y*.09,o1-x*.03+y*.09,srgb('#f0dfb8'),'capa',v=0);o1=p+y*q*wd*.70+x*s*wd;m.quad(o1-x*.09-y*.03,o1+x*.09-y*.03,o1+x*.09+y*.03,o1-x*.09+y*.03,srgb('#f0dfb8'),'capa',v=0)
    return m
# ---- cachecol: fita comprida que segue o vento
def _cachecol(W,t,vento,L=10.,brilho=0.,carga=0.,piso=.14,n=26):
    A,b=W['spine'];p=A@V(0,6.72,-1.02)+b;v=V(*vento);f=float(np.linalg.norm(v));d=v/max(f,1e-6);f=min(1.3,f);tr=-(W['root'][0]@V(0,0,1))*V(1,0,1);tr/=max(1e-6,np.linalg.norm(tr));h=np.cross(d,(0,1,.02));h/=max(1e-6,np.linalg.norm(h));u=np.cross(h,d);P=[p]
    for i in range(1,n+1):
        s=i/n;x=d*f+V(0,-1.15*max(0,1-f),0)+tr*.30*max(0,1-f)+(u*(.55*math.sin(i*.52-t*5.2))+h*(.42*math.sin(i*.37-t*3.7+1)))*min(1,f*1.2)*(.35+.65*s)
        if P[-1][1]<=piso+.02 and x[1]<0: x=x*V(1,0,1)+tr*.5
        x/=max(1e-6,np.linalg.norm(x));q=P[-1]+x*L/n;q[1]=max(q[1],piso);P.append(q)
    P=np.array(P);T=np.gradient(P,axis=0);T/=np.maximum(1e-6,np.linalg.norm(T,axis=1,keepdims=True));S=np.cross(T,(0.,1.,.013));S/=np.maximum(1e-6,np.linalg.norm(S,axis=1,keepdims=True));U=np.cross(S,T);q=1.02+.45*np.sin(np.arange(n+1)*.33-t*2.1);q=np.where(P[:,1]<piso+.05,0,q);w=S*np.cos(q)[:,None]+U*np.sin(q)[:,None]
    m=M();a,o=srgb(AZ_ESC)*1.25,srgb(OURO_V);wd=.40*np.minimum(1,np.arange(n+1)*.35+.35);wd[-1]*=.35;nn=np.cross(T,w)*.018
    for i in range(n):
        x,y,z0,z1=P[i],P[i+1],w[i]*wd[i],w[i+1]*wd[i+1];m.quad(x-z0,x+z0,y+z1,y-z1,a*(1.08 if i%2 else .94),'capa',.9*brilho,v=.02)
        for s in(-1,1): m.quad(x+s*z0*.80,x+s*z0,y+s*z1,y+s*z1*.80,o,'capa',1.8*brilho,v=0)
        if i%2 and i>1:   # os simbolos
            k=float(i<=2+carga*n);q0,q1=x+(y-x)*.16,x+(y-x)*.84
            for nk in(1,-1): m.quad(q0-z0*.36+nn[i]*nk,q0+z0*.36+nn[i]*nk,q1+z1*.36+nn[i]*nk,q1-z1*.36+nn[i]*nk,srgb('#ffe9b0') if k or brilho>.3 else o*.75,'capa',max(.10,1.6*k,2.6*brilho),v=0)
    return m,P
# ---- cajado e lampiao
GANCHO=V(1.02,4.62,0)
@unico
def _cajado():
    m=M();c=srgb('#7a5030');P=[V(0,-4.6,0),V(.05,-2.2,0),V(-.04,.2,0),V(.04,2.6,0),V(0,4.1,0),V(.14,4.85,0),V(.56,5.16,0),V(.96,5.0,0),V(1.02,4.66,0)];R_=[.10,.13,.14,.14,.13,.12,.11,.10,.07]
    for i in range(8): d=P[i+1]-P[i];lathe(m,[(-.03,R_[i]),(np.linalg.norm(d)+.03,R_[i+1])],'x',c*(1.08 if i%2 else .94),P[i],align(V(0,1,0),d),seg=6)
    for y in(-.62,.55,3.3): lathe(m,[(y,.18),(y+.22,.19)],'x',srgb(OURO_V)*.85 if y>3 else srgb('#b9503f'),seg=7,cap=(0,0))
    lathe(m,[(-4.72,.09),(-4.35,.15)],'x',srgb('#8c8790'),seg=6);return static(m)
def lamp_v(k=0.,t=0):
    """o lampiao: apagado (k=0) e vidro escuro; aceso, ouro"""
    q=povo.lampiao()[0];i=q[2]>.5;C=q[1].copy();E=q[2].copy();k=min(1,max(0,k))*(1+.05*math.sin(t*9));C[i]=srgb('#4c5564')*(1-min(1,k))+srgb('#ffc15a')*min(1,k);E[i]=2.4*k;C[~i]=C[~i]*(1.5+.6*k);return q[0],C,E
def luz_v(p,k=1.,t=0,r=11.): f=1.0*k*(1+.05*math.sin(t*9)+.03*math.sin(t*21));return (p[0],p[1],p[2],1.30*f,.80*f,.40*f,r)   # a luz do lampiao e sempre esta
SEG_R=(-1.72,4.75,1.62)   # onde a mao segura o cajado em pe, no espaco do peito
def viajante(pose=None,cara='normal',o=(0,0,0),yaw=0,t=0,s=VS,hand=None,maos=None,pulso=None,caj=None,aceso=0.,vento=(0,0,0),lenco=10.,brilho=0.,carga=0.,abre=0.,incha=0.,ox=0.,oy=0.,pisca=None,R=None,piso=.14,cor=None):
    """o viajante inteiro, olhando para +z. pose, hand, maos e pulso: como em posed(). caj: None ou dict(n mao, eixo do cajado no espaco dele, desl quanto desliza na mao; None = ponta no chao).
    vento: no espaco do mundo, dobra o manto e leva o cachecol. brilho 0..1: bordados e simbolos acesos. carga 0..1: quantos simbolos do cachecol estao cheios.
    Devolve a malha e dict(W, g, mao, juntas, lamp: centro do lampiao, ponta: a de baixo do cajado, topo)"""
    T,C,E,Jn=_v_corpo();p=dict(idle(t*.9) if pose is None else pose);W=mats(p,(0,0,0),yaw);A,b=W['spine'];H_=[] if not hand else [hand] if isinstance(hand[0],str) else list(hand);n_=None
    if caj is not None:
        cj=dict(n='R',eixo=(0,1,0),desl=None,giro=None);cj.update(caj);n_=cj['n']
        if not any(h[0]==n_ for h in H_): H_.append((n_,SEG_R if n_=='R' else (-SEG_R[0],*SEG_R[1:])))
    for h in H_: reach(W,h[0],A@V(*h[1])+b)
    for n,x in(pulso or {}).items(): vira(W,n,*x)
    mp={n:dedos((maos.get(n) if isinstance(maos,dict) else maos) or 'solta',t*1.1,.4,1+i*2) for i,n in enumerate('LR')};I_={'W':W};q=[];j=[]
    if caj is not None:
        empunha(W,n_,cj['eixo']);mp[n_]=dedos('punho');c,_=palma(W,n_,.12);ex=W['root'][0]@(V(*cj['eixo'])/np.linalg.norm(cj['eixo']));Q=align(V(0,1,0),ex)@rot('y',yaw+(cj['giro'] if cj['giro'] is not None else 160 if n_=='R' else 20));dz=cj['desl'];dz=(4.70-c[1]/max(.2,ex[1])) if dz is None else dz;c=c+ex*dz
        x=_cajado();q.append((x[0]@Q.T+c,x[1],x[2]));gn=Q@GANCHO+c;w=V(*vento);ba=rot('z',7*math.sin(t*2.3)-16*float(np.clip(w[0],-1.5,1.5)))@rot('x',5*math.sin(t*1.9+1)+16*float(np.clip(w[2],-1.5,1.5)));l=lamp_v(aceso,t);q.append(((l[0]*1.30)@ba.T+gn,l[1],l[2]));j+=['obj']*sum(len(x[2]) for x in q);I_['lamp']=gn+ba@V(0,-1.36,0);I_['ponta']=Q@V(0,-4.72,0)+c
    B=np.empty_like(T)
    for k in W:
        i=Jn==k
        if i.any(): B[i]=(mao(1 if k=='handL' else -1,mp[k[-1]])[0] if k[:4]=='hand' else T[i])@W[k][0].T+W[k][1]
    m=M();_v_olhos(m,cara,t,ox,oy,pisca);O=np.array(m.t)@W['head'][0].T+W['head'][1];mm=_manto(W,t,vento,abre,brilho,incha);L=[(B,C,E),(O,np.array(m.c),np.array(m.e,float)),static(mm)];jj=list(Jn)+['head']*len(O)+['capa']*len(mm.t)
    if lenco>0: f,P=_cachecol(W,t,vento,lenco,brilho,carga,piso/max(.01,s));L.append(static(f));jj+=['capa']*len(f.t);I_['fita']=P
    r=join(*L,*q);Q_=np.eye(3) if R is None else R;g=lambda v:np.asarray(v,float)@Q_.T*s+V(*o);I_.update(g=g,juntas=np.array(jj+j),mao={n:g(palma(W,n,.1)[0]) for n in 'LR'},topo=g(W['head'][0]@V(0,9.7,-.1)+W['head'][1]),peito=g(A@V(0,5.6,0)+b))
    for k in('lamp','ponta','fita'):
        if k in I_: I_[k]=g(I_[k])
    C_=r[1] if cor is None else r[1]*(1-cor[1])+r[1].mean(1,keepdims=True)*1.5*srgb(cor[0])*cor[1];return (g(r[0]),C_,r[2]),I_
# ---- o deserto: areia, buraco, plaquinha e a montanha
RAIO_B=8.   # raio do buraco
G.update(
 duna=dict(sun=(-.45,.62,.55),sunc=(1.42,1.08,.66,.75),amb=((.20,.145,.10),(.33,.29,.27)),fog=((1.0,.83,.50),.0036,(.86,.66,.36),.95),expo=1.0,bloom=.42),
 duna_tarde=dict(sun=(.40,.34,-.62),sunc=(1.50,.80,.38,.8),amb=((.17,.11,.105),(.29,.21,.24)),fog=((1.0,.58,.26),.0044,(.62,.32,.27),.95),expo=1.04,bloom=.55),
 duna_noite=dict(sun=(-.4,.72,.45),sunc=(.34,.42,.72,.6),amb=((.06,.055,.075),(.125,.135,.21)),fog=((.12,.13,.24),.0080,(.030,.036,.085),.95),expo=1.30,bloom=.6),
 nevada=dict(sun=(-.35,.70,.45),sunc=(.46,.53,.72,.5),amb=((.13,.15,.20),(.21,.25,.34)),fog=((.34,.41,.54),.0190,(.17,.22,.33),.95),expo=1.08,bloom=.45),
 cume=dict(sun=(-.30,.60,.50),sunc=(.62,.56,.60,.6),amb=((.12,.13,.18),(.20,.22,.33)),fog=((.60,.46,.42),.0060,(.085,.115,.245),.95),expo=1.08,bloom=.60))
def alt_duna(x,z,seed=0,r0=20.,alto=5.):
    """altura das dunas: quase zero perto do centro, com cristas longe"""
    d=math.hypot(x,z);f=min(1,max(0,(d-r0)/46));f=f*f*(3-2*f);a=.045*x+.022*z+seed;b=.031*z-.017*x+1.3*seed;return f*alto*((1-abs(math.sin(a)))**1.3*1.25+.8*math.sin(b)-.25)
@unico
def areal(furo=True,seed=0,cor='#dca65c',r0=20.,alto=5.):
    """areia ate o horizonte. furo: com o buraco redondo no centro (raio RAIO_B) e as paredes dele descendo no escuro"""
    if not furo:   # sem buraco: grade, mais fina no meio
        m=M();r=np.random.default_rng(5+seed);n=74;u=np.linspace(-1,1,n);xs=np.sign(u)*np.abs(u)**1.75*250;c=srgb(cor);j=lambda v:.16*min(6,max(.35,abs(v)*.05));g=[[V(x+r.uniform(-1,1)*j(x),0,z+r.uniform(-1,1)*j(z)) for z in xs] for x in xs]
        for l in g:
            for p in l: p[1]=alt_duna(p[0],p[2],seed,r0,alto)+r.uniform(-.05,.05)-.03
        for i in range(n-1):
            for k in range(n-1): m.quad(g[i][k],g[i+1][k],g[i+1][k+1],g[i][k+1],c*(1.+.04*math.sin(k*1.7+i*.6)),'x',v=.03)
        return static(m)
    m=M();r=np.random.default_rng(5+seed);n=72;c=srgb(cor);R_=[RAIO_B,8.35,8.9,9.7,10.8,12.2,14,16.2,19,22.4,26.4,31,36.5,43,51,61,74,92,116,148,190,250];g=[]
    for k,R in enumerate(R_):
        l=[]
        for i in range(n): a=2*math.pi*(i+.5*(k%2))/n;q=R*(1+r.uniform(-.012,.012)*(k>1));x,z=q*math.sin(a),q*math.cos(a);l.append(V(x,alt_duna(x,z,seed,r0,alto)+(.10*math.exp(-(R-RAIO_B)/1.4)+r.uniform(-.05,.05)*(k>0) if furo else r.uniform(-.05,.05))-(.06 if furo and k==0 else 0),z))
        g.append(l)
    for k in range(len(R_)-1):
        for i in range(n): m.quad(g[k][i],g[k][(i+1)%n],g[k+1][(i+1)%n],g[k+1][i],c*(1.+.05*math.sin(k*2.1+i*.35)),'x',v=.035)
    if furo:
        Y=[0,-.5,-1.3,-2.4,-3.8,-5.6,-8,-11,-15,-20,-27,-36];K=[.92,.76,.58,.42,.29,.19,.12,.07,.04,.02,.01,.004];rr=[RAIO_B*(1-.012*k)*1. for k in range(len(Y))];A=[[V((rr[k]+(0 if k==0 else r.uniform(-.16,.16)))*math.sin(2*math.pi*i/n),(g[0][i][1] if k==0 else Y[k]+r.uniform(-.12,.12)),(rr[k]+(0 if k==0 else r.uniform(-.16,.16)))*math.cos(2*math.pi*i/n)) for i in range(n)] for k in range(len(Y))];A[0]=g[0]
        for k in range(len(Y)-1):
            for i in range(n): m.quad(A[k][i],A[k][(i+1)%n],A[k+1][(i+1)%n],A[k+1][i],srgb('#c08a4c')*V(1,.93,.86)*K[k],'x',v=.05)
        for i in range(n): m.tri(A[-1][i],A[-1][(i+1)%n],V(0,-36,0),srgb('#050304'),'x')
    return static(m)
@unico
def _placa_ab(txt='ABISMO'):
    from truques import _texto
    m=M();c=srgb('#8a5c36');lathe(m,[(-.6,.16),(3.3,.14)],'x',c*.8,seg=6);box(m,(0,2.75,.14),(3.5,1.25,.16),'x',c*1.12);box(m,(-1.80,2.75,.14),(.22,.75,.16),'x',c);[box(m,(x,2.75,.26),(.14,.14,.08),'x',srgb('#4a4650')) for x in(-1.45,1.45)]
    return join(static(m),put(_texto(txt,2.5,.66,'#f4e2b8'),(0,2.78,.24)))
def placa_ab(o=(0,0,0),yaw=0,t=0,torta=-13,txt='ABISMO',s=1.): return put(_placa_ab(txt),o,s=s,R=rot('y',yaw)@rot('z',torta+1.2*math.sin(t*2.7)))
@unico
def _monte(neve=True):
    """a montanha: larga embaixo, com o alto rachado ao meio. 100 de altura, pe na origem"""
    m=M();r=np.random.default_rng(8);n=26;H_=[0,14,30,46,60,72,82];Q=[92,70,49,33,21.5,13.5,8.6];g=[]
    for k,(h,q) in enumerate(zip(H_,Q)):
        g.append([V(q*(1+r.uniform(-.10,.10)*(k<6))*math.sin(2*math.pi*i/n),h+r.uniform(-2,2)*(0<k<6),q*(1+r.uniform(-.10,.10)*(k<6))*math.cos(2*math.pi*i/n)) for i in range(n)])
    b,t_=srgb('#a9764f'),srgb('#e9d2ac')
    for k in range(6):
        for i in range(n): f=k/5;m.quad(g[k][i],g[k][(i+1)%n],g[k+1][(i+1)%n],g[k+1][i],(b*(1-f)+t_*f if neve else b)*(1.10 if i%2 else .90),'x',v=.05)
    for s,h in((-1,103),(1,97)):   # as duas pontas, com a fenda no meio
        P=[V(s*1.1,74,-6),V(s*1.1,74,6),V(s*9.4,80,4.5),V(s*9.4,80,-4.5)];tp=V(s*3.6,h,0);md=[V(s*1.4,h-7,-1.6),V(s*1.4,h-7,1.6),V(s*6.0,h-9,1.6),V(s*6.0,h-9,-1.6)]
        for i in range(4): m.quad(P[i],P[(i+1)%4],md[(i+1)%4],md[i],t_*(1.1 if i==0 else .92),'x');m.tri(md[i],md[(i+1)%4],tp,t_*1.05,'x')
    return static(m)
def monte(o,s=1.,yaw=0,luz=1.):
    """a montanha no lugar, com a luz na fenda. Devolve a malha e o ponto da luz"""
    q=put(_monte(),o,yaw,s);p=V(*o)+V(0,88,0)*s;m=M();P=[(0,76),(1.5,82),(2.0,90),(1.6,98),(0,106),(-1.6,98),(-2.0,90),(-1.5,82)]
    for z in(.6,-.6):
        for i in range(8): m.tri(V(0,90,z),V(*P[i],z),V(*P[(i+1)%8],z),srgb('#fff1c4'),'x')
    f=static(m);f[2][:]=3.*luz;return join(q,put(f,o,yaw,s)),p
def raio_monte(eye,at,fov,p,k=1.,t=0,s=1.):
    """a coluna de luz que sobe da fenda, para luz= de tela()"""
    _,r,_u=eixos(eye,at);w=s*(3.4+.3*math.sin(t*1.3));return [([p-r*w*.6-V(0,8*s,0),p+r*w*.6-V(0,8*s,0),p+r*w*1.7+V(0,120*s,0),p-r*w*1.7+V(0,120*s,0)],(1.,.93,.72),.50*k,26)]
def onde_monte(eye,at,fov,sx=.45,dist=210.,y=-14.):
    """lugar do pe da montanha para ela aparecer na fracao sx da meia largura da tela (positivo = direita), vista da camera de referencia"""
    f,r,_=eixos(eye,at);f=f*V(1,0,1);f/=np.linalg.norm(f);r=r*V(1,0,1);r/=np.linalg.norm(r);p=V(*eye)+f*dist+r*dist*sx*math.tan(math.radians(fov)/2)*pecas.W/pecas.H;p[1]=y;return p
def pano_b(o,t=0,i=0,s=1.,brilho=1.,R=None):
    """pedacinho de pano com simbolos acesos, que se mexe como bicho"""
    m=M();a,o_=srgb('#c2402f'),srgb('#ffd98a');n=6;P=[V(.10*math.sin(t*3+i+k*.8),.16*math.sin(t*4+i*2+k*.9),(k/n-.5)*1.9) for k in range(n+1)]
    for k in range(n):
        x=V(.42,0,0);u=V(0,.02,0);m.quad(P[k]-x,P[k]+x,P[k+1]+x,P[k+1]-x,a*(1.1 if k%2 else .95),'x',.35*brilho,v=0)
        for s_ in(-1,1): m.quad(P[k]+s_*x*.78,P[k]+s_*x,P[k+1]+s_*x,P[k+1]+s_*x*.78,o_,'x',1.7*brilho,v=0)
        if k%2:
            for e in(1,-1): q0,q1=P[k]+(P[k+1]-P[k])*.1,P[k]+(P[k+1]-P[k])*.9;m.quad(q0-x*.4+u*e,q0+x*.4+u*e,q1+x*.4+u*e,q1-x*.4+u*e,o_,'x',2.1*brilho,v=0)
    return put(static(m),o,s=s,R=eul(8*math.sin(t*2+i),47*i,10*math.cos(t*1.7+i)) if R is None else R)
