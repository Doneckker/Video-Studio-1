"""Dark Souls 3: voce matou o cara errado (productions/dark-souls-3-gundyr)"""
import pecas,cv2
from truques import *
from duelo import no_ar,no_chao,chapeu,no_chapeu,talho,sol_branco
from gigantes import poeirao,brilhinho,cabo,sombrio
from objetos import bate
from bichos import elipsoide
from povo import luzt,corre,vive,rumo,morador,aventureiro
from cenas.bloodborne_monstro import tumba
from cenas.dark_souls_patches import no_tronco
from cenas.dark_souls_2_elevador import bolas,bafos,dk
J_=lambda *a:join(*[q for q in a if q is not None])
Y_=np.array([0,1.,0])
G.update(
 cem_claro=dict(sun=(.62,.55,.50),sunc=(1.30,1.10,.82,.95),amb=((.115,.105,.105),(.22,.225,.27)),fog=((.80,.61,.40),.0058,(.38,.345,.36),.9),expo=1.06,bloom=.40),
 cem_escuro=dict(sun=(-.45,.70,.40),sunc=(.13,.16,.27,.7),amb=((.026,.026,.040),(.060,.066,.105)),fog=((.022,.023,.036),.013,(.007,.007,.014),.9),expo=1.42,bloom=.62),
 sala_g=dict(sun=(.35,.8,.45),sunc=(.24,.22,.24,.6),amb=((.05,.045,.05),(.10,.09,.11)),fog=((.03,.026,.03),.012,(.012,.010,.014),.85),expo=1.36,bloom=.6))
# ---- O GUNDYR, o mais perto possivel do original (fotos em checagem.md): mascara de ferro com rosto, coroa alta, gola larga trabalhada, peitoral claro
# sobre a barriga escura, duas tiras douradas no cinto, pano rasgado atras e alabarda de lamina larga. Tres Doneckers de altura
SG=3.      # tamanho dele
FERRO,PRATA,FUNDO,OURO='#2d2b35','#66646f','#121117','#a8873f'
def _elmo_m(m,j='head',d=(0,0,0),oco=False):
    a,b,f=srgb(FERRO),srgb(PRATA),srgb(FUNDO);D=V(*d);g=mix(a,b,.55);sz=1.08
    RO=[(6.72,.50),(6.92,.76),(7.25,.92),(7.65,1.00),(8.12,1.02)];lathe(m,RO,j,g,d,seg=16,sz=sz,cap=(0,0),cols=[g*.8,g*.95,g,g*1.05,g*.9])
    r=lambda y:np.interp(y,*zip(*RO));P=lambda x,y,e=0.:D+V(x,y,sz*math.sqrt(max(0,r(y)**2-x*x))+e)
    for s_ in(-1,1):   # sobrancelha, olho vazado, macas do rosto
        m.quad(P(s_*.10,7.98,.13),P(s_*.62,7.99,.09),P(s_*.66,7.83,.05),P(s_*.12,7.80,.10),b*1.05,j);m.quad(P(s_*.17,7.79,.045),P(s_*.60,7.80,.045),P(s_*.58,7.66,.045),P(s_*.20,7.65,.045),f*.4,j,v=0)
        m.quad(P(s_*.20,7.62,.05),P(s_*.62,7.62,.05),P(s_*.52,7.28,.06),P(s_*.24,7.36,.10),b*.95,j);m.quad(P(0,7.92,.16),P(s_*.13,7.90,.05),P(s_*.19,7.40,.06),P(0,7.38,.34),b*(1.1 if s_>0 else .8),j);m.tri(P(0,7.38,.34),P(s_*.19,7.40,.06),P(0,7.33,.05),g*.6,j)
    m.quad(P(-.27,7.25,.05),P(.27,7.25,.05),P(.20,7.13,.06),P(-.20,7.13,.06),f*.4,j,v=0);m.quad(P(-.055,7.15,.06),P(.055,7.15,.06),P(.055,6.76,.07),P(-.055,6.76,.07),f*.4,j,v=0)   # a boca e a fenda do queixo
    lathe(m,[(8.08,1.05),(8.12,1.13),(8.28,1.13),(8.32,1.07)],j,b,d,seg=16,sz=sz,cap=(0,0));n=16   # a coroa
    Q=lambda i,y,R:D+V(R*math.sin(2*math.pi*i/n),y,sz*R*math.cos(2*math.pi*i/n));al=lambda i:9.02+(.42 if i%n==0 else .30 if i%4==0 else .14 if i%2==0 else -.06)
    for i in range(n):
        m.quad(Q(i,8.30,1.06),Q(i+1,8.30,1.06),Q(i+1,al(i+1),1.20),Q(i,al(i),1.20),(a if i%2 else g)*1.05,j);m.quad(Q(i+1,8.30,1.02),Q(i,8.30,1.02),Q(i,al(i),1.15),Q(i+1,al(i+1),1.15),f,j)
        if i%2==0: w=.17;m.quad(Q(i-w,8.32,1.10),Q(i+w,8.32,1.10),Q(i+w*.6,al(i)+.03,1.25),Q(i-w*.6,al(i)+.03,1.25),b,j)
        for k in((.55,.8) if i%n in(0,1,n-1) else ()): y=8.3+(al(i)-8.3)*k;y2=8.3+(al(i+1)-8.3)*k;R=1.06+.14*k+.03;m.quad(Q(i,y-.03,R),Q(i+1,y2-.03,R),Q(i+1,y2+.03,R),Q(i,y+.03,R),b*.9,j)
    lathe(m,[(8.30,1.0),(8.42,.7),(8.5,.05)],j,f,d,seg=12,sz=sz,cap=(0,0))
    c0,c1=.30,2*math.pi-.30;N=14   # a gola: duas abas largas, abertas na frente
    for i in range(N):
        A=[c0+(c1-c0)*(i+k)/N for k in(0,1)];fr=[abs(math.cos(x/2)) for x in A];C=lambda x,R,y:D+V(R*math.sin(x),y,sz*R*math.cos(x));ba=[6.30-.42*max(0,math.cos(x))**3 for x in A];to=[7.42+.18*(1-max(0,math.cos(x)))-.35*max(0,math.cos(x))**4 for x in A]
        for h in(0,1,2): y=[[ba[k]+(to[k]-ba[k])*q for q in(h/3,(h+1)/3)] for k in(0,1)];R=(1.02,1.24,1.36,1.42);cc=(b*1.05 if h==2 else (g if (i+h)%2 else b*.85));m.quad(C(A[0],R[h],y[0][0]),C(A[1],R[h],y[1][0]),C(A[1],R[h+1],y[1][1]),C(A[0],R[h+1],y[0][1]),cc,j,v=.10);m.quad(C(A[1],R[h]-.05,y[1][0]),C(A[0],R[h]-.05,y[0][0]),C(A[0],R[h+1]-.05,y[0][1]),C(A[1],R[h+1]-.05,y[1][1]),f*1.3,j)
    if oco: lathe(m,[(6.74,.44),(7.4,.86),(8.1,.9)],j,f*.5,d,seg=12,sz=sz,cap=(0,0))
@unico
def elmo():
    """o elmo vazio, com o centro na origem e a frente para +z (raio perto de 1.2)"""
    m=M();_elmo_m(m,'x',(0,-7.95,0),True);return static(m)
@unico
def _guerreiro():
    m=M();a,b,d=srgb(FERRO),srgb(PRATA),srgb(FUNDO);g=mix(a,b,.5);pn=srgb('#25242f');o=srgb(OURO);pele=srgb('#6b5a50');r=don.rng
    _elmo_m(m);lathe(m,[(6.2,.60),(7.0,.52)],'spine',d,seg=8)
    lathe(m,[(4.35,1.08),(4.9,1.02),(5.4,1.22),(6.0,1.42),(6.5,1.38),(6.8,.80)],'spine',a*.72,seg=14,sz=.80)   # o tronco escuro
    for s in(-1,1):   # barriga marcada
        for i,y in enumerate((5.10,4.76,4.46)): box(m,(s*.27,y,.80-.03*i),(.46,.28,.22),'spine',a*(1.0-.08*i),tap=(.8,.7))
        box(m,(s*.70,4.85,.60),(.26,.85,.24),'spine',a*.85,rot('y',s*34),tap=(.8,.8))
    n0=18   # o peitoral claro, com a borda recortada
    for i in range(n0):
        q0,q1=2*math.pi*i/n0,2*math.pi*(i+1)/n0;K=lambda q,R,y:V(R*math.sin(q),y,(.86+.10*max(0,math.cos(q)))*R*math.cos(q))
        for (R0,y0,R1,y1,c) in((1.40,5.42,1.55,5.70,b*.78),(1.55,5.70,1.56,6.20,b),(1.56,6.20,1.30,6.62,b*1.06),(1.30,6.62,.85,6.80,b*.9)): m.quad(K(q0,R0,y0),K(q1,R0,y0),K(q1,R1,y1),K(q0,R1,y1),c,'spine',v=.07)
        m.tri(K(q0,1.42,5.45),K((q0+q1)/2,1.45,5.24),K(q1,1.42,5.45),b*.95,'spine');m.tri(K(q1,1.38,5.45),K((q0+q1)/2,1.42,5.24),K(q0,1.38,5.45),d,'spine')
    for s in(-1,1): m.quad(V(s*.10,6.42,1.30),V(s*.95,6.30,1.12),V(s*1.02,5.86,1.24),V(s*.14,5.80,1.47),b*1.08,'spine');m.quad(V(s*.14,5.80,1.47),V(s*1.02,5.86,1.24),V(s*.80,5.52,1.16),V(s*.10,5.46,1.36),b*.86,'spine')
    m.quad(V(-.14,5.80,1.47),V(.14,5.80,1.47),V(.10,5.46,1.36),V(-.10,5.46,1.36),b*.7,'spine');m.quad(V(-.10,6.42,1.30),V(.10,6.42,1.30),V(.14,5.80,1.47),V(-.14,5.80,1.47),b*.75,'spine')
    lathe(m,[(4.12,1.20),(4.20,1.26),(4.46,1.24),(4.54,1.16)],'hips',b*.9,seg=16,sz=.86,cap=(0,0),cols=[g,b,b,g])
    for i in range(9): q=-1.1+.275*i;box(m,(1.27*math.sin(q),4.33,1.10*math.cos(q)),(.15,.15,.08),'hips',a,rot('y',math.degrees(q))@rot('z',45))
    for s in(-1,1):   # as duas tiras douradas do cinto, em elos
        for i in range(5): box(m,(s*.30,4.0-.31*i,1.17+.045*i),(.25,.27,.09),'hips',o*(1.1 if i%2 else .82));box(m,(s*.30,4.0-.31*i,1.225+.045*i),(.10,.10,.04),'hips',d)
    m.quad(V(-.72,4.2,1.02),V(.72,4.2,1.02),V(.66,2.95,1.16),V(-.66,2.95,1.16),pn*.9,'hips')
    for i in range(6): x=-.66+.22*i;l=r.uniform(.25,.8);m.tri(V(x,2.96,1.16),V(x+.22,2.96,1.16),V(x+.11,2.95-l,1.18),pn*.85,'hips')
    for i in range(13):   # o pano rasgado, dos lados e atras
        q=.95+(2*math.pi-1.9)*(i+.5)/13;w=.19;P=lambda R,y,h:V(R*math.sin(h),y,.92*R*math.cos(h));bk=max(0,-math.cos(q));y1=2.3-1.25*bk;R1=1.62+.55*bk;c=pn*r.uniform(.75,1.15);m.quad(P(1.12,4.3,q-w),P(1.12,4.3,q+w),P(R1,y1,q+w),P(R1,y1,q-w),c,'hips');m.tri(P(R1,y1,q-w),P(R1,y1,q),P(R1+.1,y1-r.uniform(.2,.8),q-w*.5),c,'hips');m.tri(P(R1,y1,q),P(R1,y1,q+w),P(R1+.1,y1-r.uniform(.2,.8),q+w*.5),c,'hips')
    for s,N in((-1,'R'),(1,'L')):
        for i,(y,z) in enumerate(((3.95,.55),(3.72,.10),(3.80,-.35))): box(m,(s*(1.24+.03*i),y,z),(.14,1.0-.1*i,.58),'hips',(b,g,b*.8)[i],rot('z',s*13)@rot('y',s*(-24+24*i)),tap=(1,.72))   # placas do quadril
        x,k=s*.62,s*.68;lathe(m,[(2.5,.52),(3.3,.72),(4.4,.66)],'thigh'+N,pn*1.1,(x,0,0),seg=8);box(m,(x,3.15,.52),(.78,1.0,.40),'thigh'+N,g,tap=(.75,.7));box(m,(x,2.78,.60),(.86,.20,.40),'thigh'+N,b)
        lathe(m,[(.50,.50),(.85,.50),(1.7,.66),(2.3,.62),(2.75,.68),(2.8,.4)],'shin'+N,g,(k,0,0),seg=9,cols=[a,g,g*1.05,g,b,a]);box(m,(k,1.55,.60),(.26,1.5,.22),'shin'+N,b,tap=(.6,.7));lathe(m,[(-.10,.50),(.16,.42),(.28,.10)],'shin'+N,b*1.05,(k,2.70,.50),rot('x',90),seg=8)
        box(m,(k,.34,.42),(1.05,.68,1.9),'foot'+N,g,tap=(.75,.6),shift=(0,-.25))
        for i in range(3): box(m,(k,.50-.10*i,.55+.32*i),(1.0-.08*i,.22,.30),'foot'+N,b*(1-.08*i),rot('x',16))
        Rz=rot('z',s*13);S=V(s*1.12,6.3,0);at=lambda q:S+Rz@V(0,-q,0);lathe(m,[(-1.30,.36),(-.9,.45),(.05,.54)],'arm'+N,a*.75,S,Rz,seg=8,cols=[pele,pele*.95,a]);lathe(m,[(-.25,.40),(.10,.38)],'fore'+N,pele,at(1.16),Rz,seg=8)   # o cotovelo aparece
        for q,rr,h in((.72,.70,.34),(.40,.86,.38),(.05,1.02,.40)): lathe(m,[(-h,rr),(-h+.10,rr*1.02),(.0,rr*.90),(.18,rr*.45)],'arm'+N,b,at(q)+V(s*.12,0,0),Rz@rot('z',s*10),seg=9,cols=[b*.72,b*1.05,g,g*.9],cap=(1,1))
        box(m,at(-.34)+V(s*.10,0,0),(1.36,.24,1.62),'arm'+N,b,Rz@rot('z',s*7),tap=(.78,.80))   # a aba alta do ombro
        lathe(m,[(-1.08,.54),(-.95,.42),(-.50,.50),(-.05,.66),(.10,.72)],'fore'+N,g,at(1.16),Rz,seg=9,cols=[b,g,g,b*.9,b],cap=(0,0));box(m,at(1.55)+V(s*.42,0,0),(.16,.95,.40),'fore'+N,b,Rz,tap=(.8,.5))
        for i in range(12): box(m,(0,0,0),(1,1,1),'hand'+N,g if i%2 else g*1.15)
    P=lambda x,y,z:V(x,y,z);n=len(m.t)   # daqui em diante, o furo da espada (inteiro=True tira)
    for a0,a1 in((i*.785,(i+1)*.785) for i in range(8)): m.tri(P(0,5.62,1.58),P(.20*math.sin(a0),5.62+.24*math.cos(a0),1.57),P(.20*math.sin(a1),5.62+.24*math.cos(a1),1.57),d*.35,'spine')
    T,C,E=static(m);j=np.array(m.j);k=j=='head';pv=np.array([0,6.75,0]);T[k]=(T[k]-pv)*.74+pv;return T,C,E,j,n
@unico
def alabarda():
    """a arma dele: cabo de ferro torcido e uma lamina larga em meia-lua. Mao na origem, lamina para +y"""
    m=M();a,b=srgb('#35323a'),srgb('#84828d');lathe(m,[(-3.6,.03),(-3.2,.17),(-2.9,.12),(3.0,.13),(3.2,.22),(6.7,.15),(6.9,.05)],'x',a,seg=6)
    for i in range(14): box(m,(0,-2.6+.40*i,0),(.32,.10,.32),'x',a*1.5,rot('y',i*24)@rot('z',14))
    O=[(.30,2.55),(1.05,2.75),(1.62,3.55),(1.92,4.65),(1.85,5.85),(1.45,7.0),(.65,8.15)];I_=[(.10,3.3),(.14,3.6),(.14,4.1),(.14,4.8),(.14,5.6),(.14,6.4),(.12,6.8)]
    for z in(-1,1):
        for i in range(6):
            p,q,u,w=O[i],O[i+1],I_[i],I_[i+1];M0,M1=(V(*mix(V(*u),V(*p),.68),z*.10) if 0 else V(u[0]*.32+p[0]*.68,u[1]*.32+p[1]*.68,z*.10)),V(w[0]*.32+q[0]*.68,w[1]*.32+q[1]*.68,z*.10)
            m.quad(V(*u,z*.14),V(*w,z*.14),M1,M0,b*(.62 if i%2 else .74),'x');m.quad(M0,M1,V(*q,0),V(*p,0),b*1.08,'x')
    return static(m)
@unico
def _ampulheta():
    """armacao, pontas de vidro quebrado e as duas pontas da areia"""
    m=M();o=srgb('#9a7440')
    for y in(-.86,.86): lathe(m,[(y-.09,.50),(y+.09,.50)],'x',o,seg=9)
    for i in range(3): a=2*math.pi*i/3+.5;box(m,(.42*math.sin(a),0,.42*math.cos(a)),(.09,1.7,.09),'x',o*.8)
    v=srgb('#a9bcc4')
    for s in(-1,1):
        for i in range(8):
            a,b=2*math.pi*i/8,2*math.pi*(i+1)/8;P=lambda r,y,g:V(r*math.sin(g),y,r*math.cos(g))
            if s>0 and i in(0,1,6): m.tri(P(.07,.06,a),P(.07,.06,b),P(.30,.42+.2*(i%2),(a+b)/2),v,'x');continue   # o vidro de cima, quebrado na frente
            if i%2: m.quad(P(.075,s*.05,a),P(.075,s*.05,a+.14),P(.36,s*.72,a+.10),P(.36,s*.72,a),v,'x')
    lathe(m,[(.86,.06),(1.25,.05)],'x',o*.6,seg=5);return static(m)
def ampulheta(k=.35,t=0,corre_=0.,e=.35):
    """k: quanto da areia ja desceu; corre_ 0..1: o fio de areia caindo"""
    m=M();c=srgb('#e8b257');h=.62*(1-k)**.5;lathe(m,[(.06,.05),(.06+h,.05+.42*h)],'x',c,seg=8);g=.50*k**.5;lathe(m,[(-.77,.36),(-.77+g*.6,.26),(-.77+g,.02)],'x',c,seg=8)
    if corre_>.02: box(m,(0,-.35,0),(.05*corre_+.01,.80,.05),'x',c*1.2)
    q=static(m);q[2][:]=e+.9*corre_;return join(_ampulheta(),q)
def assenta(p):
    """acha o bob que encosta o ponto mais baixo (joelho, calcanhar ou ponta do pe) no chao"""
    q=dict(p,bob=0);W=mats(q);f=lambda j,v:(W[j][0]@V(*v)+W[j][1])[1];y=[]
    for s,n in((1,'L'),(-1,'R')): y+=[f('shin'+n,(s*.66,2.7,.25))-.62,f('foot'+n,(s*.68,0,-.55)),f('foot'+n,(s*.68,0,1.4)),f('foot'+n,(s*.68,.7,-.5))-.05]
    q['bob']=-min(y)+p.get('bob',0);return q
def ajo(t=0,cab=12,**k):
    """ajoelhado, vencido: os dois joelhos no chao, cabeca baixa"""
    b=.7*math.sin(t*1.1);d={'spine':(15+b,0,0),'head':(cab-b,0,0),'thighL':(-46,0,11),'thighR':(-46,0,-11),'shinL':(136,0,0),'shinR':(136,0,0),'footL':(60,0,0),'footR':(60,0,0),'armL':(-14,0,12),'armR':(-14,0,-12),'foreL':(-24,0,0),'foreR':(-24,0,0)};d.update(k);return d
def alto(t=0,**k):
    """de pe, pronto para a luta"""
    b=1.4*math.sin(t*2.2);d={'spine':(8+b,0,0),'head':(4,0,0),'thighL':(-16,0,10),'thighR':(12,0,-11),'shinL':(18,0,0),'shinR':(18,0,0),'armL':(-10,0,24),'armR':(-10,0,-24),'foreL':(-34,0,0),'foreR':(-34,0,0)};d.update(k);return d
def levanta(k,t=0,b=None):
    """0 ajoelhado, 1 de pe; no meio, um pe a frente"""
    b=b or alto(t);meio={'spine':(34,0,0),'head':(-6,0,0),'thighL':(-86,0,10),'shinL':(88,0,0),'thighR':(-4,0,-9),'shinR':(100,0,0),'footR':(52,0,0),'armL':(-34,0,18),'armR':(8,0,-26),'foreL':(-40,0,0),'foreR':(-20,0,0)};return pm(ajo(t),meio,sm(k/.45)) if k<.45 else pm(meio,b,sm((k-.45)/.55))
def guerreiro(pose,o=(0,0,0),yaw=0,t=0,s=SG,hand=None,maos='solta',pulso=None,cabeca=1,cor=None,R=None,inteiro=False,olhos=0.,arma=None,am_='R'):
    """olhando para +z na origem dele. arma: a alabarda, 0 no chao ao lado, 1 na mao am_. Devolve malha e dict: W, g (ponto dele -> mundo), sp (ponto do peito -> mundo), mao, juntas"""
    T,C,E,Jn,furo=_guerreiro();pose=assenta(pose);W=mats(pose,(0,0,0),yaw);I_={'W':W,'pose':pose}
    for h in(() if not hand else (hand,) if isinstance(hand[0],str) else hand): reach(W,h[0],W['spine'][0]@V(*h[1])+W['spine'][1])
    if arma is not None and arma>.45:
        dr=-W['fore'+am_][0][:,1]+W['spine'][0][:,2]*.55+V(0,.10,0);dr/=np.linalg.norm(dr);pulso={am_:cabo(am_,rot('y',-yaw)@dr,(0,-.5,-.8)),**(pulso or {})};maos={'L':maos if isinstance(maos,str) else maos.get('L','solta'),'R':maos if isinstance(maos,str) else maos.get('R','solta'),am_:'punho'}
    for n,x in(pulso or {}).items(): vira(W,n,*x)
    o_=np.empty_like(T)
    for j in W:
        i=Jn==j
        if i.any(): q=mao(1 if j=='handL' else -1,dedos((maos.get(j[-1]) if isinstance(maos,dict) else maos) or 'solta',t,.12,2. if j[-1]=='R' else 0))[0] if j[:4]=='hand' else T[i];q=(q-(cm:=q.mean((0,1))))*1.30+cm if j[:4]=='hand' else q;o_[i]=q@W[j][0].T+W[j][1]
    k=np.ones(len(E),bool) if cabeca else Jn!='head';k&=(np.arange(len(E))<furo)|(not inteiro);o_[...,1]=np.maximum(o_[...,1],.02) if R is None else o_[...,1];q=(o_[k],C[k],E[k]);Jn=Jn[k];I_['juntas']=Jn
    if arma is not None:
        Ry=rot('y',yaw);R0=np.stack([Ry@V(1,0,-.10),Ry@V(.10,0,1.),V(0,-1.,0)],1);R0=R0/np.linalg.norm(R0,axis=0);c0=Ry@V(-2.75,.16,-1.6);x=sm((arma-.30)/.40)
        if x>0: R1=align(Y_,dr if arma>.45 else -W['fore'+am_][0][:,1])@rot('y',0);c1=palma(W,am_,.17,.12,0)[0];c0,R0=mix(c0,c1,x),mistura_R(R0,R1,x)
        q=join(q,put(alabarda(),c0,R=R0));I_['juntas']=np.concatenate([Jn,np.full(len(alabarda()[2]),'arma')])
    if olhos>.02: oy=lum(join(*[put(_b1(),W['head'][0]@V(x_*.29,7.47,.80)+W['head'][1],s=.075) for x_ in(-1,1)]),0);oy=(oy[0],np.tile(srgb('#ff3a16'),(len(oy[2]),1)),np.full(len(oy[2]),3.2*olhos));q=join(q,oy);I_['juntas']=np.concatenate([I_['juntas'],np.full(len(oy[2]),'head')])
    if cor is not None: q=tint(q,*cor)
    Q=np.eye(3) if R is None else R;g=lambda v:np.asarray(v,float)@Q.T*s+V(*o);I_['g']=g;I_['sp']=lambda v:g(W['spine'][0]@V(*v)+W['spine'][1]);I_['Rs']=Q@W['spine'][0];I_['Rh']=Q@W['head'][0];I_['cab']=g(W['head'][0]@V(0,7.75,0)+W['head'][1]);I_['mao']={n:g(palma(W,n,.1)[0]) for n in 'LR'};return (g(q[0]),q[1],q[2]),I_
# ---- a espada em espiral (Coiled Sword): lamina torcida de dois fios, escura, em brasa na ponta. Punho na origem, lamina para +y
SE=1.20   # tamanho dela no mundo
@unico
def _espada_g():
    m=M();a,b=srgb('#3b3238'),srgb('#6d5f66');lathe(m,[(-1.10,.15),(-.4,.12),(.4,.15),(1.1,.13)],'x',srgb('#2e272b'),seg=7)
    for i in range(6): box(m,(0,-.85+.34*i,0),(.31,.08,.31),'x',b*.8,rot('y',i*30)@rot('z',12))
    lathe(m,[(-1.52,.10),(-1.40,.27),(-1.16,.24),(-1.08,.12)],'x',b*.9,seg=7);lathe(m,[(1.02,.20),(1.40,.24),(1.56,.16)],'x',a*1.2,seg=7)
    for s in(-1,1): p=[V(s*.12,1.18,0),V(s*.62,1.10,0),V(s*1.02,1.22,0),V(s*1.22,1.52,0)];[spike(m,p[i],p[i+1]+(p[i+1]-p[i])*.25,(.24,.19,.14)[i],'x',b*(.8+.1*i),5,1) for i in range(3)];spike(m,V(s*.10,1.75,0),V(s*.52,1.98,0),.13,'x',b*.8,4,1)
    N=30;Y=np.linspace(1.35,8.3,N+1);r=lambda y:.17*min(1,(8.45-y)/1.5);w=lambda y:.17*min(1,(8.5-y)/1.8)+.012
    for f in(0,math.pi):
        c=lambda y,k:V((r(y)+0)*math.cos(y*2.3+f),y,r(y)*math.sin(y*2.3+f))+w(y)*V(math.cos(y*2.3+f+k*math.pi/2),0,math.sin(y*2.3+f+k*math.pi/2))
        for y0,y1 in zip(Y,Y[1:]): [m.quad(c(y0,k),c(y1,k),c(y1,k+1),c(y0,k+1),b if k in(0,3) else a,'x',v=.05) for k in range(4)]
    return static(m)
def espada_g(br=1.,t=0):
    """br: brilho da ponta em brasa"""
    T,C,E=_espada_g();y=T.mean(1)[:,1];k=np.clip((y-3.2)/4.0,0,1)*min(1,br)*(.90+.10*np.sin(t*5+y*2));K=srgb('#ff6a1c')*(1-k[:,None]**2)+srgb('#ffc060')*k[:,None]**2;return T,C*(1-k[:,None])+K*k[:,None],np.where(k>.04,.15+2.1*k*max(br,.0),0.)
DENTRO=V(0,.42,-1.);DENTRO/=np.linalg.norm(DENTRO)
def no_peito(I_,puxa=0.,br=1.,t=0,treme=0.):
    """a espada enfiada no peito dele: devolve malha, punho e rotacao. puxa: quanto ja saiu, em passos do mundo"""
    R=align(Y_,I_['Rs']@DENTRO)@rot('y',90);R=R@rot('z',treme);c=I_['sp']((0,5.62,1.30))-R[:,1]*(4.3+puxa);return put(espada_g(br,t),c,s=SE,R=R),c,R
def segura2(pose,face,o,yaw,t,c,R,s=SE,dedo=(0,-1,0),ys=(.50,-.62),pontabaixo=False,inv=False,sem=('sword',),so=None,**k):
    """o Donecker com as duas maos (ou so uma) no cabo de uma espada com punho em c e lamina em R[:,1]"""
    ex=rot('y',-yaw)@R[:,1]*(-1 if pontabaixo else 1);H=[];P={};MA={}
    for n,y in zip('LR' if inv else 'RL',ys):
        if so and n!=so: continue
        f,p=cabo(n,ex,dedo);alvo=V(*c)+R[:,1]*y*s-rot('y',yaw)@V(*p)*.17;H.append((n,no_tronco(pose,alvo,o,yaw)));P[n]=(f,p);MA[n]='punho'
    k.setdefault('maos',{}).update(MA);k.setdefault('pulso',{}).update(P);H+=list(k.pop('hand',()));q=posed(pose,face,tuple(o),yaw,t=t,hand=tuple(H),sem=sem,**k);return q[:3],q[3]
def na_mao(W,n,q,s=SE,desce=0.):
    """uma peca de punho na origem presa na mao n fechada, com a lamina para o lado do polegar"""
    c,B=palma(W,n,.17,.12,0);R=align(Y_,B[:,2]);return put(q,c-R[:,1]*desce,s=s,R=R),c,R
# ---- a lanterna de ferro: argola na origem, corpo embaixo
@unico
def _lanterna_g():
    m=M();c=srgb('#3a3436');lathe(m,[(-.32,.05),(.02,.05)],'x',c,seg=5);lathe(m,[(-.62,.46),(-.44,.22),(-.32,.08)],'x',c,seg=6);lathe(m,[(-1.62,.42),(-1.48,.46)],'x',c,seg=6)
    for i in range(6): a=2*math.pi*(i+.5)/6;box(m,(.38*math.sin(a),-1.05,.38*math.cos(a)),(.07,.90,.07),'x',c)
    n=len(m.t);lathe(m,[(-1.46,.16),(-1.15,.24),(-.80,.10),(-.68,.02)],'x',srgb('#ffc266'),seg=6);q=static(m);q[2][n:]=2.6;return q
def lanterna_g(p,t=0,k=1.,bal=0.): q=_lanterna_g();return put((q[0],q[1],q[2]*k),p,R=rot('z',bal+4*math.sin(t*2.1))@rot('x',3*math.sin(t*1.7)))
def luz_l(p,t=0,k=1.,r=11.): f=k*(1+.07*math.sin(t*9)+.05*math.sin(t*21));return (p[0],p[1]-1.0,p[2]+.3,2.3*f,1.36*f,.56*f,r)
# ---- velas
@unico
def _vela_g(h=1.1):
    m=M();r=don.rng
    for x,z,k in((0,0,1.),(.36,.16,.62),(-.26,.28,.42)): lathe(m,[(-.05,.20),(h*k,.155),(h*k+.02,.05)],'x',srgb('#d8ccb0')*r.uniform(.9,1.05),(x,0,z),seg=6)
    return static(m)
def velas(P,k,t,s=1.):
    """uma vela em cada ponto; k: brilho de cada uma (0 apagada)"""
    P=np.atleast_2d(np.array(P,float));k=np.broadcast_to(np.array(k,float),(len(P),));L=[put(_vela_g(),p,(i*47)%360,s) for i,p in enumerate(P)];i=k>.05
    if i.any(): q=P[i]+V(0,1.18*s,0);L.append(fogo(np.repeat(q,3,0),t,np.repeat(.30*s*k[i],3),.85*s,1.5,3,bal=.05))
    return J_(*L)
# ---- O CEMITERIO: o mesmo nas duas luzes. Ele fica na origem, virado para +z; o caminho vem de z=66; a cruz torta fica na entrada
CRUZ=V(-4.3,0,43.);CAIXAO=V(0,0,60.)
VELAS=np.array([[s*(3.7+.5*math.sin(i*2.3)),0,40.-4.6*i+1.3*(s>0)] for i in range(7) for s in(-1,1)])
@unico
def _cruz():
    m=M();c=srgb('#7d7a80');box(m,(0,3.1,0),(1.05,6.6,.9),'x',c,tap=(.86,.9));box(m,(0,4.75,.02),(4.0,.95,.80),'x',c*1.05);box(m,(0,.15,0),(2.5,.9,2.1),'x',c*.75);box(m,(1.62,5.35,.05),(.30,.42,.5),'x',c*.8,rot('z',24))
    for (x0,y0,x1,y1) in((.2,4.1,-.12,3.4),(-.12,3.4,.14,2.7),(-1.1,5.1,-.8,4.5)): m.quad(V(x0-.04,y0,.50),V(x0+.04,y0,.50),V(x1+.04,y1,.50),V(x1-.04,y1,.50),c*.25,'x',v=0)
    return static(m)
def cruz(): return put(_cruz(),CRUZ,R=eul(-4,14,-17))
@unico
def cemiterio_g():
    r=np.random.default_rng(31);m=ground('#77726f',130,60,23,.30,7)
    for z in np.arange(-6,68,2.7):   # o caminho de lajes
        for x in(-1.55,0,1.5):
            if r.random()<.84: q=srgb('#8b8682')*r.uniform(.82,1.10);box(m,(x+r.uniform(-.2,.2),.0,z+r.uniform(-.3,.3)),(1.30,.16,2.2),'x',q,eul(r.uniform(-2,2),r.uniform(-7,7),r.uniform(-2,2)))
    for z in np.arange(11,66,5.6):
        for s in(-1,1):
            for x in(7.6,12.8,18.6,25.):
                if r.random()<.86 and not(s<0 and abs(z-43)<5 and x<8): tumba(m,s*(x+r.uniform(-.9,.9)),z+r.uniform(-1.2,1.2),r.uniform(-14,14),int(r.integers(4)),r.uniform(2.3,4.3),r)
    for i in range(18):
        a=r.uniform(.9,5.38);R=r.uniform(15,34);tumba(m,R*math.sin(a),R*math.cos(a),r.uniform(-20,20),int(r.integers(4)),r.uniform(2.2,4.4),r)
    c=srgb('#66626a')
    for s,h in((-1,25.),(1,17.)):   # o arco quebrado atras dele
        y=0
        while y<h: k=r.uniform(2.,2.9);box(m,(s*13.5+r.uniform(-.12,.12),y+k/2,-15),(3.4*r.uniform(.94,1.05),k-.08,3.4),'x',c*r.uniform(.85,1.12));y+=k
    for i in range(5): a=math.pi-.30-i*.27;box(m,(14.5*math.cos(a)+.6,24+11*math.sin(a),-15),(3.6,3.4,3.2),'x',c*r.uniform(.85,1.12),rot('z',math.degrees(a)-90))
    for x,z,h in((-21,2,19),(20,8,16),(-17,30,17),(23,34,20),(-28,52,22),(15,-26,24),(-24,-20,22)):   # arvores secas
        q=srgb('#36323a');a=V(x,-.3,z);b=a+[r.uniform(-1.5,1.5),h*.55,r.uniform(-1,1)];spike(m,a,b+[0,h*.45,0],.85,'x',q,6,1)
        for k in range(8): y=.32+.07*k;p=a*(1-y)+(b+[0,h*.3,0])*y;an=r.uniform(0,6.28);l=h*r.uniform(.20,.36);t_=p+[l*math.cos(an),l*.75,l*math.sin(an)];spike(m,p,t_,.30,'x',q,4,1);mm=p*.45+t_*.55;spike(m,mm,mm+[l*.5*math.cos(an+1.1),l*.42,l*.5*math.sin(an+1.1)],.16,'x',q,4,1)
    for i in range(30): a=r.uniform(0,6.28);R=r.uniform(9,40);rock(m,(R*math.sin(a),-.2,R*math.cos(a)),r.uniform(.3,1.0),'#6d6866') if abs(R*math.sin(a))>5 else None
    for i in range(20): a=2*math.pi*i/20+r.uniform(-.1,.1);h=r.uniform(20,46);spike(m,(100*math.sin(a),-3,30+100*math.cos(a)),(97*math.sin(a+.05),h,30+97*math.cos(a+.05)),r.uniform(16,26),'x',srgb('#6b676b'),5,1)
    return J_(static(m),cruz())
SOL_F=sol_branco((20,44,-140),11,1.25,'#fff0d2')
@unico
def _caixao():
    """caixa de pedra deitada ao longo de z, aberta em cima: 3.6 x 2.1 x 9; e a tampa, com o centro na origem"""
    m=M();c=srgb('#8a868a')
    for s in(-1,1): box(m,(s*1.65,1.0,0),(.36,2.1,9.),'x',c);box(m,(0,1.0,s*4.35),(3.4,2.1,.36),'x',c*.94)
    box(m,(0,.10,0),(3.2,.2,8.6),'x',c*.35);t=M();box(t,(0,0,0),(4.0,.42,9.4),'x',c*1.06,tap=(.92,.96));box(t,(0,.26,.9),(.42,.14,5.2),'x',c*.7);box(t,(0,.27,2.2),(1.9,.14,.42),'x',c*.7);return static(m),static(t)
def caixao(o,ab=0.,yaw=0,s=1.,giro=0.,queda=0.):
    """ab 0..1: a tampa escorrega para o lado e cai"""
    a,b=_caixao();x=3.3*rampa(ab,0,.75);f=rampa(ab,.62,1.);b=put(b,(x+.75*f,2.30-1.05*f*f,0),R=rot('y',7*rampa(ab,.1,.7))@rot('z',-47*f));return put(J_(a,b),o,yaw,s)
def ceu_c(t,c=(0,8,20),n=120,v=1.): return cinza(t,c,n,(40,24,44),-1.1*v,.075,'#d9d2c8',9)

# ---- posar os pes e as maos
def pisa(p,n,P,o=(0,0,0),yaw=0,dedo=0.):
    """leva a sola do pe n ate o ponto P do mundo, dobrando o joelho para a frente. dedo: inclinacao do pe (negativo = ponta para cima)"""
    sg=1 if n=='L' else -1;W=mats(p,(0,0,0),0);R,b=W['hips'];q=R.T@(rot('y',-yaw)@(V(*P)-V(*o))-b)-V(sg*.56,4.3,0);a,c=1.6,2.66;z=math.degrees(math.atan2(q[0],-q[1]))
    L=min(math.hypot(math.hypot(q[0],q[1]),q[2]),a+c-.01);f=math.degrees(math.atan2(q[2],math.hypot(q[0],q[1])));al=math.degrees(math.acos(np.clip((a*a+L*L-c*c)/(2*a*L),-1,1)));be=180-math.degrees(math.acos(np.clip((a*a+c*c-L*L)/(2*a*c),-1,1)));th=-(f+al)
    p['thigh'+n]=(th,0,z);p['shin'+n]=(be,0,0);p['foot'+n]=(dedo-th-be-p.get('root',(0,0,0))[0]-p.get('hips',(0,0,0))[0],0,0);return p
def mistura_R(A,B,k): u,_,v=np.linalg.svd(A*(1-k)+B*k);return u@np.diag([1,1,np.linalg.det(u@v)])@v
def de_chapeu(pose,face,o,yaw,t,k,peito=1.,**a):
    """o Donecker tirando o chapeu com a mao direita: k 0 na cabeca, 1 junto do peito. peito: onde ele fica no fim"""
    W=mats(pose);Rs,bs=W['spine'];Rh,bh=W['head'];c0=Rs.T@(Rh@V(0,8.92,-.02)+bh-bs);R0=Rs.T@Rh;c1=V(-.55,4.75,2.25);R1=eul(82,0,0)@rot('y',0);x=sm((k-.28)/.72);c=mix(c0,c1,x)+V(-.55,.35,.75)*math.sin(math.pi*x);R=mistura_R(R0,R1,x);aba=c+R@V(-1.62,-.10,.35);mao_=mix(V(-1.75,3.9,.6),aba,sm(k/.28)) if k<.28 else aba
    q=posed(pose,face,tuple(o),yaw,t=t,hand=(('R',tuple(mao_)),*a.pop('hand',())),sem=tuple(a.pop('sem',()))+('hat',),maos={'R':('solta','segurar',min(1,k/.28)),**a.pop('maos',{})},pulso={'R':(tuple(mix((.0,-1,.2),(.9,.35,.15),sm(k/.28))),(.3,.3,1) if k<.28 else tuple(mix((.3,.3,1),(.1,.2,-1),x)),.8*max(.01,min(1,k/.28))),**a.pop('pulso',{})},**a);A,b=q[3]['spine']
    return J_(q[:3],put(chapeu(),A@c+b,R=A@R)),q[3]
def anda(d,am=1.,**k): return walk(d*1.02,am,**k)
FILL=lambda x,y,z,k=1.,r=14:(x,y,z,.70*k,.56*k,.40*k,r)
# ---- O GANCHO: o mesmo quadro abre e fecha o video
GO=V(-.15,0,9.75)     # onde o Donecker fica para puxar
CAM_G=((18.5,6.4,23.),(0,7.9,8.3),53)
def ajo_g(t,**k): return ajo(.6,**k)
def puxando(t,f=1.,o=GO):
    """o corpo inteiro jogado para tras, um pe no joelho do gigante. f: esforco"""
    tr=f*(.9*math.sin(t*41)+.6*math.sin(t*29));p={'bob':-.35,'root':(-15-3*f,0,0),'spine':(4+tr*.5,0,0),'head':(4+tr,0,tr*.6)};p=pisa(p,'R',GO+V(.75,.0,.35),o,180,0);return pisa(p,'L',(-2.0,2.55,6.35),o,180,-52)
def cena_gancho(tt,t,face,puxa=0.,f=1.,gp=None,extra=()):
    """gigante, espada e Donecker no quadro do gancho. tt: segundos desde o primeiro quadro (negativo no fim do video)"""
    g,I_=guerreiro(ajo_g(t) if gp is None else gp,t=t,arma=0);tr=.5*f*math.sin(t*37);sw,c,R=no_peito(I_,puxa,1.+.25*math.sin(t*23)*f,t,tr);o=GO-R[:,1]*V(0,.55,1)*puxa;q,W=segura2(puxando(t,f,o),face,tuple(o),180,t,c,R,wind=.35)
    return J_(cemiterio_g(),SOL_F,g,sw,q,ceu_c(t),*extra),I_,W,c,R
def luz_g(c,k=1.): return [(c[0]+1.2,c[1]+2.2,c[2]-2.2,1.5*k,.62*k,.18*k,8),FILL(7,8,17,.8)]
def tela_g(q,cam_,t,L=(),cl='cem_claro',cen=(0,8,6),ext=26,**k): return tela(q,tuple(cam_[0]),tuple(cam_[1]),cam_[2],cl,list(L),t=t,cen=cen,ext=ext,**k)
def largado(t,k):
    """solta para tras, com a espada na mao: k 0 puxando, 1 em pe, zonzo"""
    p=pm({'root':(-34,0,0),'spine':(-8,0,0),'head':(-10,0,0),'thighL':(-62,0,8),'shinL':(40,0,0),'thighR':(-26,0,-8),'shinR':(30,0,0),'armL':(-70,0,50)},stance(.7),k);return p
def s_espada(u,D,t):
    e=em_('espada-no-peito');h=e('errado')-.06;c1=e('jogou')-.44;c2=e('dark')-.06
    if u<c1:
        if u<h: px=.35*rampa(u,.1,h-.12)+.6*rampa(u,h-.12,h);q,I_,W,c,R=cena_gancho(u,t,mixe(expr('determinado',ab=.1),expr('dor',ab=.35),rampa(u,.1,.8)),px,1.);k=1+.9*rampa(u,h-.5,h);z=u/h;return tela_g(q,(mix(CAM_G[0],(17.2,6.4,21.4),z),CAM_G[1],CAM_G[2]),t,luz_g(c,k),shake=.05+.10*z)
        x=u-h;v=livre(x/.55);g,I_=guerreiro(ajo_g(t,spine=(15-7*v,0,0),head=(12-10*v,0,0)),t=t,arma=0);sw,c,R=no_peito(I_,.95);o=GO+V(.1,1.5*math.sin(min(1,x/.42)*math.pi),1.0+5.2*v);q,W=dk(largado(t,rampa(x,.30,.70)),expr('surpreso',ab=.5),o,180,t,wind=1.2,back=.6,hand=(('R',(-1.5,7.6+.6*(1-v),1.6)),('L',(2.0,6.2,1.2))),maos={'R':'punho','L':'aberta'},sem=('sword',),pulso={'R':cabo('R',(.25,.9,.5),(0,-.4,1))});s_,_,_=na_mao(W,'R',espada_g(1.5,t));en=I_['sp']((0,5.62,1.5));fl=math.exp(-x*5)
        X=[burst(en,x,150,'#ffb44a',3,30,.42,.85),burst(en,x-.02,70,'#ff6a1c',5,20,.55,.8),bolas(en+np.random.default_rng(2).normal(0,1,(16,3))*(1.+7*v),1.7*math.sin(min(1,x/.75)*math.pi)*np.random.default_rng(3).uniform(.5,1.1,16),'#d8a878',.15)]
        return tela_g(J_(cemiterio_g(),SOL_F,g,q,s_,ceu_c(t),*X),(mix((17.2,6.4,21.4),(18.2,6.2,24.),v),mix(CAM_G[1],(.2,7.8,8.),v),CAM_G[2]),t,[(en[0]+1,en[1]+1,en[2]+2,1.6+7*fl,.7+4*fl,.2+1.8*fl,9+9*fl),FILL(7,8,18,.8)],shake=.7*fl,expo=1.08+1.1*fl)
    if u<c2:   # ele se levanta contra o sol, e a sombra engole o Donecker
        x=u-c1;k=rampa(x,-.12,c2-c1-.12);g,I_=guerreiro(levanta(k,t,alto(t,head=(18,0,0))),t=t,arma=k);so=rampa(x,.15,.62);q,W=dk(stance(.6,head=(-22,0,0)),None,(-1.2,0,17.5),180,t,wind=.5,hand=(('R',(-1.7,4.2,1.1)),),maos={'R':'punho'},sem=('sword',),pulso={'R':cabo('R',(-.35,-.75,.6),(0,-.6,-.8))});s_,_,_=na_mao(W,'R',espada_g(1.2,t));q=tint(q,'#23222c',.62*so)
        return tela_g(J_(cemiterio_g(),sol_branco((-2,46,-140),17,1.5,'#fff0d2'),g,q,s_,ceu_c(t,(0,10,16))),((3.4,2.6,33-1.5*x),(-.2,12.5+1.8*k,4),50),t,[(-6,5,24,.5*(1-so),.42*(1-so),.32*(1-so),12)],shake=.22*k*(1-k)*4,expo=1.10-.22*so)
    x=u-c2;hz=.26;rl=rampa(x,hz,1.75);y=2.5+(11*(1-(x/hz)**2) if x<hz else 1.6*abs(math.sin((x-hz)*7.2))*math.exp(-3.4*(x-hz)));gz=mix(8.,16.2,1-(1-rl)**1.6);gx=mix(3.2,-1.15,rl);Re=rot('y',14-6*rl+6*math.exp(-2*max(0,x-1.7))*math.sin(x*9))@rot('z',12*rl)@rot('x',-14+(1-rl)*560);EL=put(elmo(),(gx,y,gz),s=2.25,R=Re@I)   # o elmo cai e rola ate a camera
    ti=rampa(x,1.35,2.35);p=idle(t,spine=(5+5*ti,0,0),head=(12+6*ti,10,0));q,W=de_chapeu(p,mixe(expr('surpreso',ab=.15),expr('triste'),rampa(x,.6,1.5)),(2.0,0,8.2),-6,t,ti,wind=.4)
    z=sm(x/(D-c2));return tela_g(J_(cemiterio_g(),EL,q,ceu_c(t),poeirao((3.2,0,8.),x-hz,20,3,.35,1.0,'#b9aea2',.5)),((.4,4.6,34.-2.2*z),(.35,4.7,9),37),t,[FILL(4,9,17,1.2),FILL(-5,6,26,.7,12)],shake=.5*math.exp(-9*abs(x-hz))*(x>hz-.05),cen=(0,5,14),ext=22)
# ---- 2. CEMITERIO CLARO
CAM_B=((5.2,8.6,69.),(-1.9,6.7,40.),45)   # a camera que volta no escuro, sem mudar nada
def saindo(x,t,face,o=CAIXAO,h=(.25,1.35),**k):
    """a tampa empurrada por dentro, e ele que se ergue do caixao, virado para o caminho (yaw 180). x: segundos"""
    ab=rampa(x,h[0],h[1]);s=rampa(x,h[1]-.35,h[1]+.45);es=rampa(x,h[1]+.4,h[1]+.7);p=pm({'bob':-1.7,'spine':(30,0,0),'head':(-16,0,0),'thighL':(-84,0,8),'shinL':(98,0,0),'thighR':(-70,0,-8),'shinR':(98,0,0)},idle(t,spine=(8*es*(1+.3*math.sin(t*16)),0,0)),s);yb=mix(-3.6,.2,s);H=(('R',tuple(mix((-1.35,7.5,1.5),(-.5,5.0+.5*math.sin(t*17),1.55),es))),('L',tuple(mix((1.35,7.7,1.4),(1.75,4.2,.7),es))));q,W=dk(p,face,V(*o)+V(0,yb,-.5),k.pop('yaw',180),t,hand=H,maos={'R':'aberta','L':('aberta','solta',es)},pulso={'R':((0,1-es,.35+es*.2) if es<.5 else (1,-.15,.1),(0,.3,1) if es<.5 else (0,0,-1))},wind=.2,**k)
    r=np.random.default_rng(6);n=26;a=r.random((n,3));v=max(0,x-h[1]-.35);pc=V(*o)+np.stack([(a[:,0]-.5)*4,6.5*a[:,1]+1.2-1.5*v,(a[:,2]-.5)*3.5],1)+np.stack([(a[:,0]-.5)*5*v,0*v*a[:,0],(a[:,1]-.5)*4*v],1);return J_(caixao(o,ab),q,bolas(pc,.42*a[:,2]*max(0,math.sin(min(1,v/1.0)*math.pi)),'#cfc6bb')),W
def voo(x,o,d,yaw,t,seed=0,dur=.9):
    """o Donecker levando a pior: sai de o girando na direcao d. x = segundos desde o golpe"""
    if x<0 or x>dur: return None
    c=V(*o)+V(0,5,0)+V(*d)*x*1.+V(0,9*x-9*x*x,0);p,mv=no_ar({'armL':(-60,0,80+20*math.sin(t*30)),'armR':(-60,0,-80),'foreL':(-20,0,0),'foreR':(-30,0,0),'thighL':(-40+20*math.sin(t*25),0,24),'thighR':(10,0,-24),'shinL':(30,0,0),'shinR':(60,0,0)},c,(-420*x+seed*40,0,160*x),yaw);q,_=dk(p,expr('dor',ab=.6),mv,yaw,t,wind=1.4,back=.8,sem=('hat','sword'));h=c+V(0,3.6+2.2*x,0)-V(*d)*x*.38;return J_(q,put(chapeu(),h,R=eul(300*x,200*x,40)))
def golpe_p(k,lado=1):
    """tapa com as costas da mao: k 0 armado, 1 no fim do giro"""
    a=pm(alto(0,spine=(6,-34,0),armR=(-60,0,-70),foreR=(-50,0,0),head=(6,24,0)),alto(0,spine=(20,38,0),armR=(-78,0,30),foreR=(-14,0,0),head=(6,-20,0)),k);return a if lado>0 else {(j[:-1]+('L' if j[-1]=='R' else 'R') if j[-1] in 'LR' and j not in('head',) else j):(v if j=='bob' else (v[0],-v[1],-v[2])) for j,v in a.items()}
def s_claro(u,D,t):
    e=em_('cemiterio-claro');c1=e('cemitério')-.16;c2=e('guerreiro')-.22;c3=e('ajoelhado')+.62;c4=e('puxa')-.14;c5=e('levanta')-.10;c6=e('aí')-.12;c7=e('geralmente')-.14;c8=e('você',2)-.14
    if u<c1:
        z=sm(u/c1);q,W=saindo(u,t,None,h=(.15,1.05));return tela_g(J_(cemiterio_g(),q,ceu_c(t,(0,8,56),90)),((8.5-2*z,9.5-1.5*z,45.-1*z),(.2,4.6+.8*z,60.),44),t,[FILL(4,9,50,1.1)],cen=(0,6,58),ext=22)
    if u<c2:   # a cruz torta, de passagem: guardar esta camera
        x=u-c1;d=x*7.5;g,_=guerreiro(ajo_g(t),t=t);sw=no_peito(_,0,1,t)[0];q,W=dk(anda(d),None,(2.3,0,53.-d),180,t,wind=.5);return tela_g(J_(cemiterio_g(),SOL_F,g,sw,q,ceu_c(t,(0,9,44))),CAM_B,t,[FILL(5,9,58,.9)],cen=(0,7,46),ext=28)
    if u<c3:   # o gigante ajoelhado, e um dedo curioso
        x=u-c2;z=sm(x/(c3-c2));g,I_=guerreiro(ajo_g(t),t=t,arma=0);sw=no_peito(I_,0,1,t)[0];a=e('ajoelhado')-c2;ch=rampa(x,.0,a-.1);o=V(-2.0,0,mix(16.,9.7,ch));cu=(rampa(x,a,a+.14)*(1-rampa(x,a+.2,a+.32))+rampa(x,a+.38,a+.50)) if x>a else 0;p=pm(anda(6.3*ch,1-ch),idle(t,spine=(8+7*cu,0,0),head=(-16,0,0)),ch);alvo=V(-3.0,4.05+.0*cu,6.75+1.2*(1-cu));q,W=dk(p,None,o,180,t,wind=.4,hand=(('L',tuple(mix((1.7,3.9,.6),no_tronco(p,alvo+V(0,0,.75),o,180),rampa(x,a-.35,a-.05)))),),maos={'L':('solta','apontar',rampa(x,a-.35,a-.1))},pulso={'L':((0,-.12,1),(-1,0,0),max(.01,rampa(x,a-.35,a-.1)))})
        return tela_g(J_(cemiterio_g(),SOL_F,g,sw,q,ceu_c(t)),((-19.+2*z,8.6-.6*z,11.5-1.*z),(-.8,mix(9.0,7.4,rampa(x,.5,a)),6.6),50),t,[FILL(-7,8,18,1.)])
    if u<c4:   # a espada no peito, de perto
        x=u-c3;z=sm(x/(c4-c3));g,I_=guerreiro(ajo_g(t),t=t,arma=0);sw,c,R=no_peito(I_,0,1.1,t);o=V(3.0,0,10.6);p=idle(t,spine=(10,0,0),head=(-10,18-10*z,8*z));q,W=dk(p,None,o,206,t,wind=.4);eye=mix((-9.8,8.0,17.6),(-7.8,8.6,15.4),z);return tela_g(J_(cemiterio_g(),g,sw,q,ceu_c(t,(0,8,10),70)),(eye,mix((.6,7.0,7.8),(.5,8.0,6.6),z),42),t,[FILL(-4,10,15,.9),(-1.5,10.5,8.0,1.0,.45,.14,6)],cen=(0,7,8),ext=16)
    if u<c5:   # puxa
        x=u-c4;h=c5-c4-.38;px=.9*rampa(x,0,h)
        if x<h: q,I_,W,c,R=cena_gancho(x,t,expr('dor',ab=.3),px,1.);return tela_g(q,((-14.5,10.2,21.),(0,7.0,7.2),52),t,[luz_g(c)[0],FILL(-7,8,17,.9)],shake=.1)
        y=x-h;g,I_=guerreiro(ajo_g(t,head=(12-10*rampa(y,0,.3),0,0)),t=t,arma=0);en=I_['sp']((0,5.62,1.5));o=GO+V(0,.8*math.sin(min(1,y/.36)*math.pi),1+3*livre(y/.4));q,W=dk(largado(t,.3*rampa(y,.1,.4)),expr('surpreso',ab=.4),o,180,t,wind=1.,hand=(('R',(-1.6,7.6,1.5)),),maos={'R':'punho','L':'aberta'},sem=('sword',),pulso={'R':cabo('R',(.2,.9,.5),(0,-.4,1))});return tela_g(J_(cemiterio_g(),g,q,na_mao(W,'R',espada_g(1.4,t))[0],burst(en,y,90,'#ffb44a',3,22,.36,.8),ceu_c(t)),((-14.5,10.2,21.3),(0,7.2,7.6),52),t,[(en[0]-1,en[1]+1,en[2]+2,4*math.exp(-4*y)+1,2*math.exp(-4*y)+.4,.5,12),FILL(-7,8,17,.9)],shake=.4*math.exp(-5*y))
    if u<c6:   # ele levanta: de baixo para cima
        x=u-c5;k=rampa(x,0,c6-c5-.08);g,I_=guerreiro(levanta(k,t),t=t,arma=k);q,W=dk(idle(t,spine=(-4*k,0,0),head=(-8-22*k,0,0)),expr('medo',ab=.2),(2.6,0,14.5),186,t,wind=.4,hand=(('R',(-1.7,4.2,1.1)),),maos={'R':'punho'},sem=('sword',),pulso={'R':cabo('R',(-.35,-.75,.6),(0,-.6,-.8))});return tela_g(J_(cemiterio_g(),SOL_F,g,q,na_mao(W,'R',espada_g(1.,t))[0],ceu_c(t)),((-4.4,2.4,29),(.4,8.+5.5*k,3),52),t,[FILL(-6,8,20,1.)],shake=.18*k)
    # tres surras, tres angulos
    i=0 if u<c7 else 1 if u<c8 else 2;x=u-(c6,c7,c8)[i];hh=(.52,.26,.24)[i];k=rampa(x,hh-.16,hh+.16);l=(1,-1,1)[i];d=((22,4,9),(-20,5,16),(3,8,22))[i];o=((.0,0,8.2),(0,0,8.4),(-.5,0,8.4))[i];g,I_=guerreiro(golpe_p(k,l),t=t,arma=1,am_='R' if l>0 else 'L');cams=(((5,6.,38),(1.,9.5,3),46),((-19,4.5,21),(0,8.,5),50),((4.5,3.0,31),(0,10.,3),50))[i]
    q=None
    if x<hh: p=stance(.8,head=(-20,0,0)) if i!=1 else corre(t*13);q,W=dk(p,('determinado','bravo','bravo')[i],V(*o)+V(0,0,(hh-x)*(3+7*(i>0))),180,t,wind=.8);
    else: q=voo(x-hh,o,V(*d)*1.15,180,t,i,.9)
    X=[]
    if i==2 and x>.72: y=x-.72;X.append(put(chapeu(),(1.6+1.2*math.sin(y*3.4),max(.15,11.5-6.6*y),15.),R=eul(14*math.sin(y*3.4+1),60*y,16*math.cos(y*3.4))))   # so o chapeu volta
    b=V(*o)+V(0,5,0);return tela_g(J_(cemiterio_g(),SOL_F,g,q,*X,burst(b,x-hh,50,'#fff0d0',4,20,.24,.5),poeirao((o[0],0,o[2]),x-hh,24,5,.4,.9,'#b9aea2',.6),ceu_c(t)),cams,t,[FILL(-5,9,20,1.),FILL(8,8,16,.6)],shake=.55*math.exp(-7*max(0,x-hh))*(x>=hh))
# ---- 3. MOTIVO: a cena pronta, com a espada do guerreiro acendendo o fogo e o elmo esquecido no escuro
def com_motivo(s,q,luzes):
    a=s.D*.27;b=rampa(s.u,a,a+.4);sw=put(espada_g(1.2+.3*math.sin(s.t*5),s.t),(2.9,7.55,2.2),s=.86,R=eul(180+7,25,5));el=put(elmo(),(1.0,1.25,-3.6),s=1.6,R=eul(-24,14,20));P=np.array([[2.9+.5*math.sin(i*1.3),.55,2.2+.5*math.cos(i*1.3)] for i in range(12)]);return J_(q,sw,el,fogo(P,s.t,.55*b,1.9,1.2,4)),[*luzes,(2.9,2.6,3.0,1.8*b,.8*b,.24*b,6),(1.2,3.4,-.9,.34,.36,.50,4.5)]
# ---- 4. A PAREDE FALSA
PX0,PX1,PY=-.6,5.8,11.
@unico
def _sala():
    """sala de pedra: parede do fundo em z=-6 com um vao; e o pedaco que parece parede"""
    m=M();r=don.rng;c=srgb('#4a4650')
    for i in range(-6,7):
        for j in range(-3,8): box(m,(i*2.6+.05,-.12,j*2.6),(2.5,.24,2.5),'x',c*r.uniform(.78,1.1))
    blocos(m,-17,17,0,17,-6,'#5d5864',4,(PX0,PX1,0,PY));box(m,(-9.3,8.5,-6.9),(17,17,1.2),'x',c*.5);box(m,(11.6,8.5,-6.9),(11.4,17,1.2),'x',c*.5);box(m,(2.6,14.1,-6.9),(6.6,6.2,1.2),'x',c*.5)
    for x in(-8.5,9.6): pillar(m,(x,-.1,-3.4),17,1.2,'#57525e')
    f=M();blocos(f,PX0,PX1,0,PY,-6,'#5d5864',9);return static(m),static(f)
@unico
def _bau_g():
    m=M();w,f=srgb('#6e4527'),srgb('#9a7a44');box(m,(0,.95,0),(4.2,1.9,2.6),'x',w);box(m,(0,1.93,0),(3.7,.06,2.1),'x',w*.22)
    for x in(-1.75,0,1.75): box(m,(x,.95,0),(.34,1.96,2.7),'x',f)
    t=M()
    for i in range(5): a,b=math.pi*i/5,math.pi*(i+1)/5;P=lambda g,x:V(x,1.05*math.sin(g),1.3-1.3*math.cos(g)*1.);t.quad(P(a,-2.1),P(a,2.1),P(b,2.1),P(b,-2.1),w*(1.1-.05*i),'x');[t.quad(P(a,x-.17)*V(1,1.04,1),P(a,x+.17)*V(1,1.04,1),P(b,x+.17)*V(1,1.04,1),P(b,x-.17)*V(1,1.04,1),f,'x') for x in(-1.75,0,1.75)]
    for s in(-1,1): [t.tri(V(s*2.1,0,1.3),V(s*2.1,1.05*math.sin(math.pi*i/5),1.3-1.3*math.cos(math.pi*i/5)),V(s*2.1,1.05*math.sin(math.pi*(i+1)/5),1.3-1.3*math.cos(math.pi*(i+1)/5)),w*.8,'x') for i in range(5)]
    return static(m),static(t)
def bau_g(o,ab,yaw=0): a,t=_bau_g();return put(J_(a,put(xf(t,rot('x',-ab),pv=(0,0,0)),(0,1.92,-1.3))),o,yaw)
def com_lanterna(p,face,o,yaw,t,h=(1.75,4.6,1.3),k=1.,**a):
    """o Donecker com a lanterna na mao esquerda. h: a mao, no espaco do peito. Devolve malha, juntas e o ponto da lanterna"""
    M_={'L':'punho',**a.pop('maos',{})};q,W=dk(p,face,o,yaw,t,hand=(('L',h),*a.pop('hand',())),maos=M_,pulso={'L':((0,-.35,1),(0,-1,-.35),.8),**a.pop('pulso',{})},**a);c=palma(W,'L',.17,.10)[0]-V(0,.05,0);return J_(q,lanterna_g(c,t,k)),W,c
def s_parede(u,D,t):
    e=em_('parede-falsa');b=e('baú');c1=e('parede')-.15;fa=e('falsa')-.05;pa=e('passa')-.10;c2=e('cai')-.02;c3=e('reconhece')-.30
    if u<c1:
        z=sm(u/c1);ab=95*rampa(u,b-.35,b+.05);p=idle(t,spine=(6+14*rampa(u,b-.8,b-.2)*(1-rampa(u,b+.35,b+.6)),0,0),head=(14-16*rampa(u,b+.4,b+.7),0,9*rampa(u,b+.4,b+.7)));om=rampa(u,b+.35,b+.6);q,W,l=com_lanterna(p,mixe(expr('curioso'),expr('ironico',altL=.2),om),(-4.8,0,.2),90-66*om,t,wind=.1,hand=(('R',tuple(mix((-1.7,3.9,.6),(-2.2,5.5,1.5),om))),),maos={'R':('solta','aberta',om)},pulso={'R':((-.6,.3,1),(0,1,.1),max(.01,om))})
        return tela(J_(*_sala(),bau_g((.6,0,-.6),ab),q),(6.5-3*z,7.6,22.5-3.5*z),(-1.1,5.2,-1),43,'sala_g',[luz_l(l,t,1.1,13),FILL(1,9,10,.35)],t=t,cen=(0,5,0),ext=20)
    if u<c2:   # encosta na parede, e a parede vira fumaca
        x=u-c1;z=sm(x/(c2-c1));en=rampa(x,.15,.85);ca=rampa(u,pa,c2+.25);fu=rampa(u,fa,fa+.75);T,C,E=_sala()[1];r=np.random.default_rng(5).random(len(E));k=r>fu*1.05;P_=np.stack([np.random.default_rng(7).uniform(PX0,PX1,40),np.random.default_rng(8).uniform(.5,PY,40),np.full(40,-5.8)],1);y=max(0,u-fa);r2=np.random.default_rng(9);dv=r2.normal(0,1,(40,3))*V(.8,.7,1.2)
        o=V(mix(-1.6,2.6,en),0,mix(1.5,-4.25,en));p=pm(anda(4*en,(1-en)),{'root':(-9,0,0),'spine':(-3,0,0),'head':(6,12,6),'thighL':(-10,0,6),'thighR':(-26,0,-8),'shinR':(34,0,0),'footR':(8,0,0)},en);p=dict(p);rt=p.get('root',(0,0,0));p['root']=(rt[0]-62*ca,0,0);q,W,l=com_lanterna(p,mixe(expr('ironico'),expr('surpreso',ab=.45),rampa(u,fa+.15,fa+.45)),o+V(0,-1.5*ca,-1.6*ca),0,t,wind=.1+ca,h=(1.9,4.5+2.0*ca,1.2),hand=(('R',(-1.95,4.6+2.4*ca,1.0+.6*ca)),),maos={'R':('solta','aberta',ca)})
        return tela(J_(_sala()[0],(T[k],C[k],E[k]),bolas(P_+dv*y*1.6+V(0,1.2,1.0)*y,1.5*np.random.default_rng(3).uniform(.5,1.1,40)*max(0,math.sin(min(1,y/1.55)*math.pi)),'#8d8796',.03),bau_g((-3.6,0,-1.6),95),q),(2.2-1.0*z,6.8,17.5-3.*z),(1.9,5.7,-4),42,'sala_g',[luz_l(l,t,1.1,13),FILL(4,9,8,.4)],t=t,cen=(1,5,-2),ext=18)
    if u<c3:   # cai girando no escuro, com o chapeu mais devagar
        x=u-c2;L=c3-c2;c=V(0,17-1.5*x,0);p,mv=no_ar({'armL':(-25,0,112),'armR':(-25,0,-112),'foreL':(-24,0,0),'foreR':(-24,0,0),'thighL':(-40+18*math.sin(t*14),0,20),'thighR':(-10-18*math.sin(t*14),0,-20),'shinL':(40,0,0),'shinR':(50,0,0),'head':(-18,0,0)},c,(-72+10*math.sin(x*3),150*x,0),0);q,W=dk(p,expr('surpreso',ab=.6),mv,0,t,wind=.9,back=.5,sem=('hat',));r=np.random.default_rng(4);T=[]
        for i in range(70): a=r.uniform(0,6.28);R_=r.uniform(9,13);y=((r.uniform(0,60)+46*x)%60)-26;P=V(R_*math.sin(a),y,R_*math.cos(a));T+=[[P+V(-.10,0,0),P+V(.10,0,0),P+V(0,5.5,0)]]
        li=(np.array(T),np.tile(srgb('#7c7688'),(70,1)),np.full(70,.18));l=V(2.6,18.4-1.2*x,1.6);return tela(J_(q,put(chapeu(),(3.1+.4*math.sin(x*4),20.8+1.5*x,-1.8),R=eul(20*math.sin(x*5),160*x,24)),lanterna_g(l,t*3),li),(3.2,37.,5.),(0,17.,0),46,'sala_g',[luz_l(l,t,1.5,14),(0,29,3,.5,.5,.8,14)],t=t,cen=(0,18,0),ext=14,shake=.12)
    # o chao: as mesmas lajes
    x=u-c3;z=sm(x/(D-c3));ol=rampa(x,.62,1.05);o=V(.0,0,57.);p=no_chao(t,spine=(30-14*ol,0,0),head=(32-44*ol,-14*ol,0));al=V(-1.25,.62,59.9);q,W,l=com_lanterna(p,mixe(expr('dor'),mixe(expr('curioso'),expr('surpreso',ab=.2),ol),rampa(x,.15,.5)),o,0,t,h=(1.75,5.0,1.75),wind=.05,sem=('hat',),hand=(('R',no_tronco(p,al,o,0)),),maos={'R':'aberta'},pulso={'R':((-.1,-.1,1),(0,-1,0))});hc=rampa(x,.0,.34);h=W['head'][0]@V(0,8.92+4*(1-hc),-.02)+W['head'][1];q=J_(q,put(chapeu(),h,R=W['head'][0]@rot('z',8)))
    return tela_g(J_(cemiterio_g(),q,poeirao((0,0,58),x,26,5,.35,1.2,'#5c5966',.5)),((4.6-1.2*z,5.4,72.-1.5*z),(-.2,3.3,57),40),t,[luz_l(l,t,1.25,14)],'cem_escuro',cen=(0,5,58),ext=18,shake=.5*math.exp(-8*x))
# ---- 5. O MESMO LUGAR, NO ESCURO
def acende_v(u,a,b,n=len(VELAS)): return np.array([rampa(u,a+(b-a)*(i//2)/(n/2-1)-.02,a+(b-a)*(i//2)/(n/2-1)+.22) for i in range(n)])
def luz_v(k,q=1.,i0=0): return [(0,2.6,float(VELAS[2*i][2]),1.15*float(k[2*i])*q,.60*float(k[2*i])*q,.20*float(k[2*i])*q,9.5) for i in range(i0,len(VELAS)//2)]
def s_escuro(u,D,t):
    e=em_('cemiterio-escuro');cv=e('covas');ca=e('caminho')-.1;c1=e('sol')-.42;k=acende_v(u,ca,c1+.35)
    if u<c1:
        d=min(u,1.25)*6.2;pr=rampa(u,1.0,1.4);o=V(mix(2.3,-.35,rampa(u,.3,1.3)),0,mix(53.-d,44.75,rampa(u,.9,1.4)));tq=rampa(u,1.35,1.75);ol=rampa(u,ca-.45,ca-.05);p=pm(anda(d),idle(t,spine=(6*tq*(1-ol),0,0),head=(-6,-50*ol,0)),pr);alvo=V(-2.75,5.0,43.65);hm=mix((-1.7,3.9,.6),no_tronco(p,alvo,o,180+90*pr),tq);q,W,l=com_lanterna(p,None,o,180+90*pr,t,wind=.12,h=(1.6,5.4+.5*pr,1.75),hand=(('R',tuple(hm)),),maos={'R':('solta','aberta',tq)},pulso={'R':((-.15,.75,.6),(-.3,-.35,1),max(.01,tq))})
        return tela_g(J_(cemiterio_g(),q,velas(VELAS,k,t)),CAM_B,t,[luz_l(l,t,1.35,13),*luz_v(k)],'cem_escuro',cen=(0,7,46),ext=28)
    x=u-c1;z=sm(x/(D-c1));p=idle(t,spine=(-3,0,0),head=(-20+12*rampa(x,1.2,1.7),24*math.sin(x*1.6),0));q,W,l=com_lanterna(p,None,(-.3,0,41.5-1.6*z),180+176,t,h=(1.7,6.2,1.7),wind=.08);k=np.ones(len(VELAS))
    V2=VELAS+V(0,0,16);return tela_g(J_(cemiterio_g(),q,velas(V2,1.,t)),((2.4,2.6+.6*z,58.5-1.5*z),(-.1,8.2-.6*z,41),46),t,[luz_l(l,t,1.35,13),(0,2.4,50,1.,.55,.2,9),(-3,2.4,44,.9,.5,.18,8)],'cem_escuro',cen=(0,7,44),ext=24)
# ---- 6. INTEIRO: ele de novo, sem espada
def s_inteiro(u,D,t):
    e=em_('inteiro');c1=e('espada')-.22;ac=e('acordar')-.62;c2=e('muito')-.16;su=e('forte')+.02
    if u<c1:
        z=sm(u/c1);er=rampa(u,1.1,1.75);d=min(u,1.3)*4.;g,I_=guerreiro(ajo_g(t),t=t,inteiro=True,arma=0);p=pm(anda(d),idle(t,head=(-12,0,0)),rampa(u,1.0,1.4));q,W,l=com_lanterna(p,None,(2.0,0,21.-d),180,t,h=tuple(mix((1.7,4.8,1.6),(1.75,7.7,1.5),er)),wind=.08);return tela_g(J_(cemiterio_g(),g,q,velas(VELAS,1.,t)),((-3.4+.8*z,7.2,37.-4.5*z),(.3,8.6,4),46),t,[luz_l(l+V(0,0,-1),t,1.2+1.4*er,13+6*er),*luz_v(np.ones(14),.9,3),(-6,9,8,.20,.26,.46,14)],'cem_escuro',ext=30)
    if u<c2:   # o peito inteiro, e a cabeca que vira
        x=u-c1;z=sm(x/(c2-c1));vi=rampa(u,ac,ac+.95);g,I_=guerreiro(ajo_g(t,head=(12-6*vi,-38*vi,0)),t=t,inteiro=True);tr=rampa(u,ac+.3,ac+.6);p=idle(t,spine=(6-10*tr,0,0),head=(-16-6*tr,0,0));q,W,l=com_lanterna(p,mixe(expr('curioso',ab=.1),expr('medo',ab=.25),tr),(-3.4,0,12.1),160,t,h=(1.55+.06*math.sin(t*47)*tr,7.7+.08*math.sin(t*41)*tr,1.6),wind=.05);return tela_g(J_(cemiterio_g(),g,q),(mix((8.8,9.0,24.5),(7.4,9.4,22.4),z),mix((-.3,8.4,6.),(-.4,10.0,5.),z),44),t,[luz_l(l+V(.6,0,-1.2),t,2.0+.5*tr*math.sin(t*37),16),(7,13,12,.34,.36,.52,14)],'cem_escuro',cen=(0,8,8),ext=20)
    x=u-c2;k=rampa(x,-.05,.42);ap=np.array([1-rampa(u,su+.03*(6-i//2),su+.03*(6-i//2)+.10) for i in range(len(VELAS))]);g,I_=guerreiro(levanta(k,t,alto(t,spine=(14,0,0),head=(20,0,0),armL=(-16,0,40),armR=(-16,0,-40))),t=t,inteiro=True,maos='garra',arma=k,olhos=rampa(x,.1,.5));esc=1-ap[-1];V3=VELAS*V(1.35,1,1)-V(0,0,3);re=livre(x/.6);q,W,l=com_lanterna(stance(.9,head=(-26,0,0)),expr('medo',ab=.4),(1.6,0,15.+3.2*re),184,t,h=(1.7,5.6+.10*math.sin(t*43),1.8),wind=.3+.8*esc);z=sm(x/(D-c2))
    return tela_g(J_(cemiterio_g(),g,q,velas(V3,ap,t),poeirao((0,0,2),x-.35,26,5,.6,1.3,'#55525e',.6)),((-5.2+1.2*z,2.8,35.-1.5*z),(.4,11.6+1.0*k,3),52),t,[luz_l(l+V(0,.5,-1.5),t,(1.8-.5*esc)*(1+.12*math.sin(t*39)),17),(9,20,-9,.5,.62,1.05,20),*[(a,b,c-3,r_*(1-esc),g_*(1-esc),b_*(1-esc),q_) for a,b,c,r_,g_,b_,q_ in luz_v(ap,1.,4)]],'cem_escuro',ext=30,shake=.6*math.exp(-6*abs(x-.38))+.05)
# ---- O SANTUARIO: salao redondo de pedra, fogueira no centro (origem) e o sino enorme em cima
@unico
def _sino_g():
    m=M();c=srgb('#7a6238');lathe(m,[(-6.4,4.3),(-6.0,4.1),(-4.6,3.1),(-2.4,2.5),(-.9,2.0),(-.2,.8),(0,.4)],'x',c,seg=14,cap=(0,1),cols=[c*1.15,c,c*.95,c,c*.9,c]);lathe(m,[(-6.4,4.1),(-2.2,2.2)],'x',c*.25,seg=14,cap=(0,0));lathe(m,[(-7.4,.3),(-7.1,.8),(-6.4,.75),(-5.8,.2)],'x',c*.6,seg=8);lathe(m,[(-6.1,.16),(-1,.16)],'x',c*.4,seg=5);lathe(m,[(-.2,.35),(7,.35)],'x',srgb('#3b3236'),seg=6);n=len(m.t);f=srgb('#b9b6bd');r=don.rng
    for i in range(11):   # teias
        a=2*math.pi*i/11;p=V(4.3*math.sin(a),-6.3,4.3*math.cos(a));q=V(1.0*math.sin(a+.3),r.uniform(.8,3.8),1.0*math.cos(a+.3));w=.045;s=V(math.cos(a),0,-math.sin(a))*w;m.quad(p-s,p+s,q+s,q-s,f,'x')
        for j in range(4): k=.18+.2*j;b=a+2*math.pi/11;p2=V(4.3*math.sin(b),-6.3,4.3*math.cos(b));q2=V(1.0*math.sin(b+.3),2.2,1.0*math.cos(b+.3));u1,u2=mix(p,q,k),mix(p2,q2,k);m.quad(u1-V(0,w,0),u2-V(0,w,0),u2+V(0,w,0),u1+V(0,w,0),f,'x')
        if i%3==0: u1=V(3.2*math.sin(a),-6.4,3.2*math.cos(a));m.quad(u1-s,u1+s,u1+s*.4-V(0,r.uniform(1.5,3.2),0),u1-s*.4-V(0,2,0),f,'x')
    return static(m)
@unico
def santuario():
    m=M();r=don.rng;c=srgb('#6b6570')
    for R0,R1,y in((0,6.5,0.),(6.5,12,0.),(12,16.,.9),(16,21,1.8)):
        n=22
        for i in range(n): a,b=2*math.pi*i/n+.012,2*math.pi*(i+1)/n-.012;P=lambda R,g,h:V(R*math.sin(g),h,R*math.cos(g));q=c*r.uniform(.8,1.1);m.quad(P(R0+.03,a,y),P(R0+.03,b,y),P(R1,b,y),P(R1,a,y),q,'x');y>0 and m.quad(P(R0,a,y-.9),P(R0,b,y-.9),P(R0,b,y),P(R0,a,y),q*.75,'x')
    m.quad(V(-30,-.1,30),V(30,-.1,30),V(30,-.1,-30),V(-30,-.1,-30),c*.3,'x')
    for i in range(11):
        a=2*math.pi*(i+.5)/11
        if math.cos(a)>.80: continue
        pillar(m,(18.6*math.sin(a),1.6,18.6*math.cos(a)),30,1.5,'#6e6873')
    for i in range(26):
        a=2*math.pi*i/26
        if math.cos(a)>.70: continue
        box(m,(23.5*math.sin(a),16,23.5*math.cos(a)),(5.9,34,1.2),'x',c*r.uniform(.55,.72),rot('y',math.degrees(a)))
    lathe(m,[(-.2,2.5),(.5,2.7),(.85,2.5),(.55,1.9)],'x',c*1.12,seg=12);lathe(m,[(.45,1.9),(.75,.9),(.9,.1)],'x',srgb('#8d8684'),seg=9)   # a bacia, com cinza velha
    for i in range(5): R=eul(17,i*72+12,0);box(m,R@V(0,1.05,.5),(.34,.34,2.3),'x',srgb('#241c1b'),R)
    return static(m)
def fogo_s(t,k,n=46): return fogueira(t,k,V(0,.2,0),n) if k>.03 else None
G.update(memoria_g=dict(sun=(.4,.7,.5),sunc=(.52,.50,.52,.8),amb=((.07,.065,.075),(.15,.145,.18)),fog=((.13,.125,.15),.010,(.06,.058,.075),.9),expo=1.30,bloom=.7),
 sant_escuro=dict(sun=(-.3,.8,.45),sunc=(.15,.17,.27,.6),amb=((.030,.030,.044),(.070,.074,.11)),fog=((.026,.026,.040),.011,(.012,.012,.020),.85),expo=1.40,bloom=.6),
 sant_claro=dict(sun=(-.3,.8,.45),sunc=(.85,.66,.44,.7),amb=((.13,.10,.085),(.24,.20,.20)),fog=((.34,.23,.15),.007,(.18,.13,.11),.85),expo=1.16,bloom=.5))
def anel(im,k=1.,cor=(255,206,120)):
    """a imagem vista dentro da luz: borda redonda que brilha"""
    y,x=np.mgrid[0:pecas.H,0:pecas.W].astype(np.float32);d=np.hypot((x/pecas.W-.5)/.56,(y/pecas.H-.46)/.47);a=np.clip((d-.86)/.22,0,1)[...,None]*k;b=np.exp(-((d-.93)/.07)**2)[...,None]*.42*k;im=np.asarray(im,np.float32);return np.clip(im*(1-.72*a)+np.array(cor,np.float32)*(b+.10*a),0,255).astype(np.uint8)
def s_sino(u,D,t):
    e=em_('sino-parado');c1=e('alma')+.42;c2=e('um')-.14;c3=e('santuário')-.14;c4=e('sino')-.20;c5=e('tocava')+.36
    if u<c1:   # ele cai e se desfaz
        k=rampa(u,0,.42);de=rampa(u,.42,c1+.2);g,I_=guerreiro(pm(alto(t,head=(10,0,0)),ajo_g(t),k),t=t,inteiro=True,arma=0);g=some(g,de*.95,t,'#ffd08a',3);q,W=dk(idle(t,head=(-10+6*k,0,0)),'serio',(-2.6,0,15.5),176,t,wind=.3);en=V(0,7,5);return tela_g(J_(cemiterio_g(),g,q,poeirao((0,0,3),u-.36,24,5,.5,1.2,'#55525e',.6)),((5.2,5.,33.),(-.2,8.0,5),46),t,[(0,8,9,.5+2.2*de,.36+1.4*de,.2+.6*de,16),(-6,8,20,.40,.44,.62,12),(9,16,-7,.4,.5,.8,18)],'cem_escuro',shake=.3*math.exp(-9*abs(u-.38)),ext=28)
    if u<c2:   # a luz na palma
        x=u-c1;z=sm(x/(c2-c1));p=idle(t,spine=(7,0,0),head=(17,-7,0));o=(0,0,8);q,W=dk(p,mixe(expr('curioso'),expr('triste'),z),o,0,t,wind=.12,hand=(('R',(-.55,5.35,2.15)),),maos={'R':'aberta'},pulso={'R':((.55,.25,.8),(0,1,.1))});c=palma(W,'R',.95,.15)[0]+V(0,.1*math.sin(t*3),0);pu=1+.12*math.sin(t*6);P=c+np.random.default_rng(2).normal(0,.12,(9,3));L_=J_(lum(put(_b1(),c,s=.34*pu),2.2),motes(t,26,c+V(0,.4,0),(2.2,2.6,2.2),4,'#ffd890',.045,.7,2.4,.3))
        eye=mix((.9,8.4,22.5),c+V(.25,.5,4.6),z**2.2);at=mix((-.1,6.6,8.3),c,z**.8);return tela_g(J_(cemiterio_g(),q,L_),(eye,at,40),t,[(c[0],c[1]+.7,c[2]+.9,1.3*pu,.95*pu,.55*pu,6),(5,11,14,.22,.27,.46,12)],'cem_escuro',cen=(0,6,8),ext=12,expo=1.42+1.0*z**5)
    ent=1-rampa(u,c2,c2+.35)
    if u<c3:   # o campeao chega, cansado, a mao estendida
        x=u-c2;z=x/(c3-c2);d=3.6*x;p=anda(d*.55,.7,spine=(17,0,0),head=(12,0,0));g,I_=guerreiro(p,(0,0,-14.5+d),0,t,s=1.55,inteiro=True,hand=(('R',(-1.0,5.9,1.0+.95*rampa(z,.35,.9))),),maos={'R':'aberta'},pulso={'R':((.1,.15,1),(.2,-1,.1),max(.01,rampa(z,.35,.9)))});im=tela(J_(santuario(),put(_sino_g(),(0,30,0)),g),(5.5-1.5*z,5.0,20-2*z),(-.2,8.4,-6),48,'memoria_g',[(5,10,6,.8,.76,.85,16),(-6,9,-2,.35,.35,.45,14)],t=t,cen=(0,7,-4),ext=26)
    elif u<c4:   # a fogueira fria
        x=u-c3;z=sm(x/(c4-c3));p=ajo(.6,8,spine=(24,0,0));g,I_=guerreiro(p,(0,0,-7.4),0,t,s=1.55,inteiro=True,hand=(('R',(-1.0,5.2,2.2)),),maos={'R':('aberta','solta',.35*z)},pulso={'R':((.1,-.1,1),(.1,-1,0))});im=tela(J_(santuario(),g,cinza(t,(0,4,0),24,(6,7,6),.5,.05)),(5.8-1.2*z,5.6+.6*z,13.6-1.2*z),(-.2,4.6,-3.4),44,'memoria_g',[(4,9,5,.9,.85,.95,13)],t=t,cen=(0,5,-3),ext=16)
    elif u<c5:   # o sino parado, coberto de teia
        x=u-c4;z=sm(x/(c5-c4));im=tela(J_(santuario(),put(_sino_g(),(0,26,0)),cinza(t,(0,20,0),40,(16,16,16),-.5,.06)),(5.5+2.5*z,8.5+1.5*z,15.),(0,22.4,0),48,'memoria_g',[(5,17,9,1.1,1.0,1.05,16),(-7,22,3,.4,.42,.6,14)],t=t,cen=(0,20,0),ext=22)
    else:   # a areia da ampulheta para
        x=u-c5;fi=1-rampa(x,.12,.34);im=tela(J_(santuario(),put(ampulheta(.93,t,fi),(0,8,0),s=1.5,R=rot('z',5*math.exp(-3*x)*math.sin(x*8)))),(1.2,8.6,7.6-.5*x),(0,7.95,0),40,'memoria_g',[(2.4,10.5,4.,1.5,1.2,.85,7),(-3,8,3,.4,.42,.6,7)],t=t,cen=(0,8,0),ext=8)
    im=anel(im);return np.clip(im+(255-im.astype(np.float32))*.75*ent*np.array((1,.86,.58)),0,255).astype(np.uint8) if ent>.01 else im
@unico
def _b1():
    m=M();elipsoide(m,(0,0,0),(1,1,1),'x',srgb('#ffe3a4'),6,10);return static(m)
# ---- 8. LADO A LADO: os dois na mesma cena, do mesmo tamanho; a esquerda ele, a direita o Donecker
def metade(f):
    """desenha f() em meia tela"""
    w=pecas.W;pecas.W=w//2
    try: return np.asarray(f(),np.uint8)
    finally: pecas.W=w
@unico
def _tampa_g(): m=M();box(m,(0,0,0),(3.6,.5,7.4),'x',srgb('#77737c'),tap=(.94,.97));box(m,(0,.28,0),(.5,.12,5.2),'x',srgb('#5a5660'));box(m,(0,.28,1.2),(2.0,.12,.5),'x',srgb('#5a5660'));return static(m)
def ator_(gig,pose,o,yaw,t,face=None,hand=None,maos=None,pulso=None,wind=.2):
    if gig: return guerreiro(pose,tuple(o),yaw,t,s=1.14,hand=hand,maos=maos or 'solta',pulso=pulso,inteiro=True)[0]
    return dk(pose,face,tuple(o),yaw,t,wind=wind,hand=hand or (),maos=maos or {},pulso=pulso or {})[0]
def s_lado(u,D,t):
    e=em_('lado-a-lado');c1=e('caminho')-.12;c2=e('acender')-.30;fg=e('fogo')-.04;c3=e('ninguém')-.15;c4=e('lembra')-.35;ta=e('tarde')-.1
    if u<c3:
        def lado(g):
            cl=('memoria_c','cem_claro')[1-g];sc=('memoria_g','sant_claro')[1-g]
            if u<c1:   # a tampa
                x=u;k=rampa(x,.10,1.0);s_=rampa(x,.55,1.35);pe_=idle(t,head=(-6,0,0));p=pm({'spine':(24,0,0),'head':(-10,0,0),'thighL':(-84,0,8),'shinL':(98,0,0),'thighR':(-70,0,-8),'shinR':(98,0,0)},pe_,s_);h=mix(7.6,4.2,s_);q=ator_(g,p,(0,mix(-3.4,.2,s_)-(1.0*(1-s_) if not g else 2.2*(1-s_)),60),0,t,hand=(('R',(-1.35,h,1.4)),('L',(1.35,h,1.4))),maos='aberta' if g else {'R':'aberta','L':'aberta'});ta_=put(_tampa_g(),(mix(0,4.0,k),mix(2.7,1.3,k**2),60),R=rot('z',-52*k))
                return tela(J_(cemiterio_g(),caixao(CAIXAO,1.),ta_ if g is None else None,q,ceu_c(t,(0,8,60),70)),(.6,9.5-1.*sm(x/c1),82.-1.5*x),(0,4.9,60),40,cl,[FILL(3,10,70,1.) if not g else (3,10,70,.8,.8,.9,16)],t=t,cen=(0,6,60),ext=18)
            if u<c2:   # a cruz
                x=u-c1;d=3.4*x;q=ator_(g,walk((d+1)*1.02,.95 if not g else .8,spine=(3+7*g,0,0)),(.7,0,49.5-d),180,t,wind=.6);return tela(J_(cemiterio_g(),put(_cruz(),(-2.7,0,42.),s=.92,R=eul(-4,20,-17)),q,ceu_c(t,(0,8,44),70)),(1.2,5.2,21.),(-.35,5.0,46),41,cl,[FILL(3,10,34,1.) if not g else (3,10,34,.8,.8,.9,16)],t=t,cen=(0,6,45),ext=20)
            # a mao na fogueira
            x=u-c2;f=0. if g else rampa(u,fg,fg+.35);es=rampa(x,.05,.55);tr=g*rampa(u,ta,ta+.6);o=(0,0,-4.1);p=idle(t,spine=(15+9*tr,0,0),head=(8+16*tr if g else 4,0,0));q=ator_(g,p,o,0,t,face=mixe(expr('determinado'),expr('feliz'),f),hand=(('R',tuple(mix((-1.6,3.9,.8),(-.75,4.7+.0*tr,2.15),es*(1-.75*tr)))),),maos={'R':'aberta'},pulso={'R':((.1,-.1,1),(.1,-1,0),max(.01,es*(1-tr)))})
            return tela(J_(santuario(),q,fogo_s(t,f),cinza(t,(0,5,0),20,(5,7,5),-.4,.05) if g else None),(2.2,8.6,21.),(-.1,4.7,-2),39,'memoria_c' if g else clima('memoria_g','sant_claro',f),[(3,9,6,.85,.8,.9,14),(0,3.2,1.6,2.4*f,1.2*f,.4*f,12)],t=t,cen=(0,5,-2),ext=16)
        L=[metade(lambda g=g: lado(g)) for g in(1,0)];im=np.hstack(L);im=im if im.shape[1]==pecas.W else cv2.resize(im,(pecas.W,pecas.H));w=max(1,round(pecas.W*.006));c=pecas.W//2;im[:,c-w:c+w]=(24,18,16);return im
    if u<c4:   # nenhuma estatua: o pedestal vazio
        x=u-c3;z=sm(x/(c4-c3));p=idle(t,spine=(4,0,0),head=(-8+20*rampa(x,.8,1.3),0,0));q,_=dk(p,'triste',(-3.1,0,5.6),158,t,wind=.4);return tela_g(J_(cemiterio_g(),put(pedestal_g(),(1.1,0,3.)),q,ceu_c(t)),((5.5-2*z,6.8,27.-2.5*z),(-.5,5.3,3),42),t,[FILL(4,9,14,1.1)])
    x=u-c4;z=sm(x/(D-c4));k=rampa(x,.2,D-c4);el=put(elmo(),(.0,1.75,8.),s=2.1,R=eul(-16,-24,15));T,C,E=el;n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);n=n[:,1]/(np.linalg.norm(n,axis=1)+1e-9);po=np.clip((n-.25-.6*(1-k))*3,0,1)[:,None];C=C*(1-po)+srgb('#a9a29a')*po   # a cinza cobre o elmo
    m=M();lathe(m,[(-.2,4.2),(.25+.5*k,2.6),(.45+.75*k,1.0),(.5+.8*k,.1)],'x',srgb('#96908a'),(0,0,7.6),seg=14)
    return tela_g(J_(cemiterio_g(),(T,C,E),static(m),cinza(t,(0,6,9),90,(12,12,10),-1.4,.07)),((5.6-2.*z,6.0,26.-2.*z),(0,3.1,8),40),t,[FILL(4,8,15,1.,12)],cen=(0,2,8),ext=12)
@unico
def pedestal_g():
    m=M();c=srgb('#726e78')
    for y,w,h in((.4,6.2,.8),(1.1,5.2,.7),(3.0,4.0,3.2),(4.8,4.7,.5)): box(m,(0,y,0),(w,h,w*.9),'x',c*(1.1 if h<1 else .92),tap=(.96,.96))
    box(m,(0,3.0,1.82),(2.6,1.3,.12),'x',c*.55)
    for s_ in(-1,1): box(m,(s_*.75,5.14,.2),(.9,.22,1.7),'x',c*.45)   # so as marcas de onde ficariam os pes
    return static(m)
# ---- o guerreiro desconhecido: so sombra
@unico
def _capuz_s():
    m=M();lathe(m,[(6.35,1.35),(6.9,1.72),(7.8,1.86),(8.8,1.66),(9.5,1.18),(10.05,.62),(10.45,.08)],'x',srgb('#0a0910'),(0,0,-.12),rot('x',-5),seg=12,sz=1.02);return static(m)
PRETO=srgb('#0b0a11')
def vira_sombra(q,W,k=1.,capuz=1.):
    """deixa o boneco preto chapado; capuz some junto"""
    T,C,E=q;q=(T,C*(1-k)+PRETO*(1+.25*(np.arange(len(C))%3==0))[:,None]*k,E*(1-k));R,b=W['head'];return J_(q,put(_capuz_s(),R@V(0,7.95*(1-capuz),0)+b,s=capuz,R=R) if capuz>.03 else None)
def sombra_g(pose,o,yaw,t,**k): k['sem']=tuple(k.pop('sem',()))+('hat','sword');q=posed(pose,'vazio',tuple(o),yaw,t=t,**k);return vira_sombra(q[:3],q[3]),q[3]
def ajo_b(t,k,ab=0.,**a):
    """ajoelhado, fechando as maos na lamina (k) e baixando a cabeca (ab)"""
    P=lambda d,x:tuple(V(0,5.62,1.3)-DENTRO*d+V(x,0,0));dl={'pose':ajo_g(t,head=(6+22*ab,0,0)),'t':t}
    if k>.02: dl.update(hand=(('R',tuple(mix((-1.9,4.0,.7),P(.30,-.22),k))),('L',tuple(mix((1.9,4.0,.7),P(.86,.22),k)))),maos={'R':('solta','segurar',k),'L':('solta','segurar',k)},pulso={'R':((1,.1,.45),(.1,-.3,-1),max(.01,k)),'L':((-1,.1,.45),(-.1,-.3,-1),max(.01,k))})
    dl.update(a);return guerreiro(**dl)
def folhas(t,c,n,cor,box_=(26,20,26),v=-1.2,sz=.16,seed=3): return motes(t,n,c,box_,seed,cor,sz,v,.15,2.)
def estacao(q):
    """q 0..3: cinza e sol, folhas de outono, neve, primavera. Devolve clima e luz"""
    A=[('cem_claro','outono_g'),('outono_g','neve_g'),('neve_g','cem_claro')];i=min(2,int(q));return clima(*A[i],sm((q-i)*1.6-.3))
G.update(outono_g=dict(G['cem_claro'],sunc=(1.5,.92,.50,.95),fog=((.86,.46,.22),.0058,(.42,.27,.22),.9)),neve_g=dict(G['cem_claro'],sunc=(.86,.98,1.20,.95),fog=((.66,.72,.82),.0085,(.42,.47,.58),.9)))
def s_bainha(u,D,t):
    e=em_('bainha');c1=e('armadura')-.16;c2=e('um')-.14;fi=e('virou')-.10;c3=e('guardando')-.22;c4=e('esperança')-.40;ch=e('chama')-.05
    if u<c1:   # o nome dele
        z=sm(u/c1);g,I_=guerreiro(alto(t,head=(2,-14+10*z,0)),t=t,inteiro=True,arma=1);c=I_['cab'];return tela_g(J_(cemiterio_g(),SOL_F,g,ceu_c(t,(0,16,8))),(c+V(-3.5+1.5*z,-3.4,15.5-2*z),c+V(0,-1.0,0),44),t,[FILL(-6,20,16,1.2,18)],cen=(0,16,2),ext=16)
    if u<c2:   # a armadura: peitoral e tiras, de baixo para cima
        x=u-c1;z=sm(x/(c2-c1));g,I_=guerreiro(ajo_g(t),t=t,inteiro=True);return tela_g(J_(cemiterio_g(),g),((7.5-3*z,mix(5.,12.,z),21.),(0,mix(4.5,12.,z),4),42),t,[(5,9,15,.75,.62,.50,14)],'memoria_g',cen=(0,8,4),ext=16)
    q0=1-rampa(u,fi,fi+1.15);px=6.4*q0
    if u<c3:   # a espada entra devagar
        x=u-c2;z=rampa(u,fi,c3)*.92+.08*x/(c3-c2);fe=rampa(u,c3-.55,c3+.1);g,I_=ajo_b(t,0.);_,c1_,R1_=no_peito(I_,0,1.5,t);k0=sm(min(1,q0*1.0));fu=I_['sp']((0,5.62,1.3));c=mix(c1_,V(-.1,5.1,14.2),q0);R=mistura_R(R1_,align(Y_,(fu-c)/np.linalg.norm(fu-c))@rot('y',90),min(1,q0*3));sw=put(espada_g(1.5,t),c,s=SE,R=R);o=V(-.1,0,c[2]+1.95);p=idle(t,spine=(16-4*q0,0,0),head=(8,0,0),thighL=(-22,0,4),shinL=(20,0,0),thighR=(14,0,-4),shinR=(10,0,0));q,W=segura2(p,'vazio',tuple(o),180,t,c,R,wind=.35,sem=('sword','hat'));en=I_['sp']((0,5.62,1.6))
        return tela_g(J_(cemiterio_g(),g,sw,vira_sombra(q,W),cinza(t,(0,9,10),70,(24,18,22),-1.2,.07)),((mix(25.,17.5,z),7.6,mix(27.,20.5,z)),(0,7.4,mix(11.4,8.2,z)),52),t,[(en[0]+1.5,en[1]+1.5,en[2]+3,1.5,.62,.20,9),(8,9,14,.45,.42,.48,16)],'memoria_g')
    if u<c4:   # as duas maos na lamina
        x=u-c3;k=rampa(x,.15,.95);ab=rampa(x,1.0,1.9);g,I_=ajo_b(t,k,ab);sw,c,R=no_peito(I_,0,1.5,t);z=sm(x/(c4-c3));return tela_g(J_(cemiterio_g(),g,sw,cinza(t,(0,9,8),60,(18,16,14),-1.2,.06)),((-7.5+2*z,9.2,22.5-1.5*z),(-.2,mix(8.2,10.2,z),4.5),44),t,[(2,9.5,10.,1.5,.64,.22,8),(-7,12,14,.5,.46,.52,15)],'memoria_g',cen=(0,8,5),ext=16)
    x=u-c4;z=sm(x/(D-c4));qq=3*min(1,x/(ch-c4));g,I_=ajo_b(t,1.,1.);br=1.2+1.8*rampa(u,ch,ch+.35);sw,c,R=no_peito(I_,0,br,t);w=lambda a:max(0,1-abs(qq-a)*1.3);ne=rampa(qq,1.4,2.)*(1-rampa(qq,2.5,2.95));X=[]
    if w(1)>.05: X.append(folhas(t,(0,10,14),int(130*w(1)),'#c2571e',sz=.22))
    X.append(cinza(t,(0,10,14),int(60+170*ne),(30,22,30),-2.0-2*ne,.09,'#f2f4fa' if ne>.3 else '#cfc8be'));a=-1.0+2.0*((qq*1.0)%1.);T,C,E=g
    if ne>.02: n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);n=np.abs(n[:,1])/(np.linalg.norm(n,axis=1)+1e-9);h=np.clip((n-.55)*3,0,1)[:,None]*ne*(T.mean(1)[:,1:2]>1);g=(T,C*(1-h)+srgb('#dfe4ee')*h,E)
    en=I_['sp']((0,5.62,1.8));return tela_g(J_(cemiterio_g(),sol_branco((70*a,52-34*a*a,-140),12,1.5,'#fff0d2'),g,sw,*X),((2.5-2*z,8.0,43.-6.*z),(0,9.6,0),44),t,[(en[0],en[1]+1,en[2]+2.5,.9*br,.40*br,.13*br,7+2*br)],estacao(qq),ext=34)
# ---- 10. O TESTE
VIAJ=[('loiro','guerreiro'),('mulher','mago'),('velho','cacador'),('moca','ladino')]
def viaj(i,p,face,o,yaw,t,**k): return aventureiro(*VIAJ[i%4],p,face,tuple(o),yaw,t,1.,i,**k)[0]
def s_teste(u,D,t):
    e=em_('teste');c1=e('era')-.13;c2=e('perdeu')-.35;c3=e('ficou')-.12;ol=e('merecia')-.12;c4=e('sua')-.34
    if u<c1:   # a fila de caixoes se abrindo
        L=[];z=u/c1
        for i in range(4):
            a=.02+.30*i;ab=rampa(u,a,a+.32);s_=rampa(u,a+.18,a+.55);o=V(-6.9+4.9*i,0,60.-1.2*i);p=pm({'spine':(24,0,0),'thighL':(-84,0,8),'shinL':(98,0,0),'thighR':(-70,0,-8),'shinR':(98,0,0)},stance(.5),s_);L.append(caixao(o,ab))
            if s_>.02: L.append(viaj(i,p,'determinado',o+V(0,mix(-3.8,.2,s_),-.4),180,t))
        return tela_g(J_(cemiterio_g(),*L,ceu_c(t,(0,8,56),80)),((mix(-4.5,5.5,z),12.5,37.),(mix(-4.4,4.6,z),4.4,59),44),t,[FILL(mix(-4,5,z),10,48,1.1,18)],cen=(0,5,58),ext=20)
    if u<c3:   # um por vez, e todos voam
        H_=[c1+.42,c2+.10,c2+.78];L=[];k=0;l=1
        for i,h in enumerate(H_):
            if abs(u-h)<.36: l=(1,-1,1)[i];k=rampa(u,h-.18,h+.16)
            if u<h:
                if h-u<1.3: L.append(viaj(i,corre(t*13+i),'bravo',(0,0,8.4+(h-u)*11),180,t))
            elif u<h+.8: x=u-h;d=V((20,-20,20)[i],5,7);p,mv=no_ar({'armL':(-60,0,80),'armR':(-60,0,-80),'thighL':(-40,0,24),'thighR':(10,0,-24),'shinR':(60,0,0)},V(0,5+9*x-9*x*x,8.4)+d*x,(-420*x,0,160*x),180);L.append(viaj(i,p,'surpreso',mv,180,t));L.append(burst(V(0,6,8.4),x,40,'#fff0d0',4,18,.24,.5))
        im=max([math.exp(-7*(u-h)) for h in H_ if u>=h]+[0]);g,_=guerreiro(golpe_p(k,l),t=t,arma=1,am_='R' if l>0 else 'L');return tela_g(J_(cemiterio_g(),SOL_F,g,*L,ceu_c(t)),((3.2,5.4,39.),(0,9.4,3),50),t,[FILL(-5,9,20,1.),FILL(8,8,16,.6)],shake=.45*im)
    if u<c4:   # por ultimo, o Donecker: e a cabeca se levanta
        x=u-c3;k=rampa(u,ol,ol+.55);d=3.6*min(x,1.25);g,I_=guerreiro(ajo_g(t,head=(26-34*k,0,0)),t=t,arma=0);sw=no_peito(I_,0,1.2+.8*k,t)[0];p=pm(anda(d),idle(t,head=(-22,0,0)),rampa(x,1.0,1.3));q,_=dk(p,None,(2.0,0,17.6-d),180,t,wind=.4);z=sm(x/(c4-c3));return tela_g(J_(cemiterio_g(),SOL_F,g,sw,q,ceu_c(t)),((-4.2+1.*z,5.0,32.-3*z),(.2,9.0,4),46),t,[FILL(-5,9,20,1.)])
    x=u-c4;v=rampa(x,.12,.40);return tela_g(J_(cemiterio_g(),put(ampulheta(.45+.12*max(0,x-.2),t,v),(0,8,30),s=1.5,R=rot('z',5*math.exp(-4*x)*math.sin(x*11)))),((1.2,8.6,37.8-.5*x),(0,7.95,30),40),t,[(2.4,10.5,34.,1.3,1.,.65,7)],cen=(0,8,30),ext=8)
# ---- 11. QUEM FOI?
def fincada(o,t,br=.6): return put(espada_g(br,t),o,s=SE*.86,R=rot('x',180))
def sombra_e(o,yaw,t,**k):
    """a sombra parada, com as duas maos na espada fincada a frente"""
    a=math.radians(yaw);c=V(*o)+V(math.sin(a),0,math.cos(a))*1.95+V(0,5.6,0);R=rot('y',yaw)@rot('x',180);q,W=segura2(idle(t,spine=(5,0,0),head=(6,0,0)),'vazio',tuple(o),yaw,t,c,R,s=SE*.8,ys=(-.62,.45),dedo=(0,-.15,1),pontabaixo=True,sem=('sword','hat'),wind=.5);return vira_sombra(q,W),put(espada_g(.9,t),c,s=SE*.8,R=R),c
INTERR=np.array([(-1.5,3.2),(-1.25,4.05),(-.55,4.6),(.35,4.65),(1.1,4.2),(1.4,3.4),(1.15,2.6),(.55,1.95),(.1,1.3),(.0,.5),(.0,-1.0)])
def s_quem(u,D,t):
    e=em_('quem-foi');c1=e('jogo')-.24;c2=e('foi')+.32;c3=e('uma')-.12;c4=e('velhinha')-.30
    if u<c2:
        o=V(0,0,20.);s_,sw,c=sombra_e(o,180,t)
        if u<c1:   # a volta em torno dele; o Donecker vai junto
            z=u/c1;a=math.radians(8+78*z);b=math.radians(46+78*z);P=o+V(6.6*math.sin(b),0,6.6*math.cos(b));q,W,l=com_lanterna(anda(u*3.2,.8,head=(-4,38,0)),None,P,math.degrees(b)+96,t,h=(1.7,5.9,1.6),wind=.1);return tela_g(J_(cemiterio_g(),s_,sw,q),(o+V(22.*math.sin(a),6.9,22.*math.cos(a)),o+V(1.3*math.cos(a),5.4,-1.3*math.sin(a)),44),t,[luz_l(l,t,1.5,14),(o[0]-6,12,o[2]-10,.7,.8,1.2,18)],'cem_escuro',cen=(0,6,20),ext=20)
        x=u-c1;z=sm(x/(c2-c1));y=mix(.7,6.1,z);a=math.radians(128);return tela_g(J_(cemiterio_g(),s_,sw),(o+V(9.2*math.sin(a),y+.8,9.2*math.cos(a)),o+V(0,y,-.6),36),t,[(o[0]+4.2,y+.6,o[2]-4.4,2.9,1.75,.75,6.5),(o[0]-6,12,o[2]+8,.6,.7,1.1,16)],'cem_escuro',cen=(0,5,20),ext=12)
    if u<c4:   # a interrogacao de velas
        x=u-c2;k=np.array([rampa(x,.03*i,.03*i+.14) for i in range(11)]);P=np.stack([INTERR[:,0]*1.25,INTERR[:,1]*0,52.-INTERR[:,1]*1.45],1);return tela_g(J_(cemiterio_g(),velas(P,k,t,.8)),((0,17.5-1.2*x,57.5),(0,0,49.9),40),t,[(0,2.5,47,1.5*k[3],.8*k[3],.28*k[3],8),(0,2.5,52,1.2*k[-1],.62*k[-1],.22*k[-1],7)],'cem_escuro',cen=(0,0,50),ext=14)
    x=u-c4;z=sm(x/(D-c4));q=serva(t,(0,0,0),0,bal=5*math.sin(t*2.4),apaga=.985)[0];return tela(J_(santuario(),q,velas([(3.1,0,-2.6),(-3.0,0,-3.2),(2.4,0,-4.)],1.,t,1.6)),(3.6-2.*z,5.6,20.-3*z),(0,5.0,0),42,'sant_escuro',[(3.,3.2,-3.,2.4,1.3,.46,11),(-3.,3.2,-3.6,2.2,1.2,.42,11)],t=t,cen=(0,5,0),ext=16)
# ---- A SERVA DO SANTUARIO, parecida com a do jogo: curvada, capuz e manto cor de vinho em camadas, bracos azulados, saia listrada, num trono gotico de pedra
import povo
povo.TIPOS['serva']=povo._t('#a68f82','#8d8883',('#472733','#6a5058','#3a2432','#3f2833'),'coque','xale',None,'vestido',1.0,.9,'#8a8f92',.66,.36);povo.TIPOS['serva']['sob']=.6
@unico
def _trono():
    m=M();c=srgb('#5a5862');box(m,(0,1.6,-.1),(4.2,3.2,3.4),'x',c*.9);box(m,(0,3.3,-.1),(4.6,.3,3.7),'x',c*1.1);box(m,(0,6.6,-1.9),(3.6,6.8,.4),'x',c*.7)
    A=[V(-1.9,9.6,-1.9),V(-1.3,11.2,-1.9),V(0,12.4,-1.9),V(1.3,11.2,-1.9),V(1.9,9.6,-1.9)]
    for p0,p1 in zip(A,A[1:]): m.tri(V(0,9.6,-1.72),p1+V(0,0,.18),p0+V(0,0,.18),c*.7,'x');spike(m,p0,p1+(p1-p0)*.1,.24,'x',c*1.2,5,1)
    for s_ in(-1,1):
        box(m,(s_*2.05,6.2,-1.9),(.55,12.4,.62),'x',c);spike(m,V(s_*2.05,12.3,-1.9),V(s_*2.05,16.2,-1.9),.42,'x',c*1.15,5);box(m,(s_*2.05,5.2,-.1),(.5,.4,3.5),'x',c*1.15);box(m,(s_*2.05,4.2,1.45),(.45,2.0,.45),'x',c)
        for i in range(3): box(m,(s_*2.05,4.2,-1.1+.8*i),(.22,1.7,.2),'x',c*.8)
        for y in(6.2,8.0): lathe(m,[(-.1,.52),(.1,.46)],'x',c*1.25,(s_*.8,y,-1.66),rot('x',90),seg=8)
    lathe(m,[(-.1,.66),(.12,.58)],'x',c*1.25,(0,9.9,-1.68),rot('x',90),seg=8);return static(m)
@unico
def _manto():
    """camadas do manto nos ombros, no espaco do peito"""
    m=M();c=srgb('#4f2c39');r=don.rng
    for i,(y0,R0,y1,R1) in enumerate(((5.35,1.72,6.05,1.62),(5.85,1.66,6.5,1.42),(6.3,1.45,6.95,1.12))): lathe(m,[(y0,R0),(y0+.12,R0+.05),(y1,R1)],'x',c*(.8+.16*i),(0,0,.05),rot('x',5)@rot('z',(-1)**i*4),seg=13,sz=.92,cap=(0,0))
    return static(m)
def serva(t,o,yaw,bal=0.,face='sereno',apaga=0.,hand=None,maos=None,pulso=None,voz=0,cab=(4,0,0)):
    b=1.2*math.sin(t*1.6);p={'bob':-.35,'spine':(24+b+bal*.5,0,0),'head':(-14-b*.5+cab[0],cab[1],cab[2]),'thighL':(-88,0,6),'thighR':(-88,0,-6),'shinL':(86,0,0),'shinR':(86,0,0)}
    H=dict(R=(-.62,5.0,1.95),L=(.62,5.1,1.85));H.update(hand or {});q,I_=morador('serva',p,face,(0,0,0),0,t,hand=tuple(H.items()),maos=maos or 'solta',pulso=pulso,voz=voz);W=I_['W'];R,bb=W['spine'];S_=povo.TIPOS['serva']['alt'];mt=_manto();mt=((mt[0]@R.T+bb)*S_,mt[1],mt[2]);L=[q,mt]
    m=M();co=[srgb(x) for x in('#4c2836','#7b757c','#43304a','#6a5c66','#7c3038','#3c2a3c','#746a74','#4a2a3a','#4f2c39')];n=9   # a saia listrada caindo do colo
    for i in range(n):
        for (y0,z0,w0),(y1,z1,w1) in zip([(4.55,.6,1.05),(4.45,1.75,1.25),(3.7,2.35,1.4)],[(4.45,1.75,1.25),(3.7,2.35,1.4),(.25+.25*(i%3),2.75,1.75)]): x=lambda k,w:w*(2*k/n-1);cz=lambda k,z:z-.35*(2*k/n-1)**2;m.quad(V(x(i,w0),y0,cz(i,z0)),V(x(i+1,w0),y0,cz(i+1,z0)),V(x(i+1,w1),y1,cz(i+1,z1)),V(x(i,w1),y1,cz(i,z1)),co[i],'x')
    L.append(static(m));A=J_(*L);A=(A[0]+V(0,.35,.1),A[1],A[2]);q=J_(A,_trono())
    if apaga: q=(q[0],q[1]*(1-apaga)+PRETO*apaga,q[2]*(1-apaga))
    Q=rot('y',yaw);return put(q,o,yaw),W
# ---- 12. A VELHINHA
def mundo_v(k_vivo,t,o,s_=.30):
    """um mundinho em cima da vela: o cemiterio de antes, com sol; ou um mundo apagado"""
    c=srgb('#8a7f70') if k_vivo else srgb('#565664');m=M();lathe(m,[(-1.1,.3),(-.5,2.9),(0,3.9),(.05,.1)],'x',c,seg=11);L=[static(m)]
    if k_vivo: L+=[put(_cruz(),(-1.6,0,.4),s=.45,R=eul(-4,14,-17)),put(lum(put(_b1(),(1.9,4.4,-1.8),s=.55),1.2),(0,0,0)),put(guerreiro(ajo_g(t),t=t)[0],(.9,0,-.4),s=.17)]
    else: L+=[tint(put(caixao((0,0,0),1.),(.9,0,0),s=.32,yaw=30),'#4a4a58',.6),tint(put(_cruz(),(-1.4,0,-.4),s=.45,R=eul(0,10,64)),'#4a4a58',.6)]
    return put(J_(*L),o,8*math.sin(t*.9),s_)
def s_velhinha(u,D,t):
    e=em_('velhinha');la,lb=e('depois')-.15,e('santuário')+.35;ap=e('age')-.35;vi=e('visto')-.55;c2=e('muita')-.30;c3=e('outros')-.16;c4=e('mas')-.16;so=e('fica')+.55
    if u<c2:   # sem corte: do escuro para o claro
        k=rampa(u,la,lb);z=sm(u/c2);pt=rampa(u,ap,ap+.4)*(1-rampa(u,c2-.35,c2));sr=rampa(u,ap-.2,ap+.3);tr=rampa(u,vi,vi+.30)*(1-rampa(u,vi+.95,vi+1.2))
        h={'R':tuple(mix((-.62,5.0,1.95),(-.75,6.35,2.38),pt))};q=serva(t,(-2.6,0,-3.4),28,bal=3*math.sin(t*2.),face=mixe(expr('serio'),expr('feliz',ab=.12),sr),hand=h,maos={'R':('solta','apontar',pt)},pulso={'R':((.12,.08,1),(0,-1,.1),max(.01,pt))},voz=.35*pt*abs(math.sin(t*9)),cab=(4-12*pt,8*pt,6*math.sin(t*2)*sr))[0]
        p=idle(t,spine=(6*(1-tr),0,0),head=(2,-12*tr,0));d,W,l=com_lanterna(p,mixe(expr('curioso'),expr('surpreso',ab=.15),rampa(u,ap+.2,ap+.5)),(2.7,0,3.3),222+112*tr,t,h=(1.7,5.0-.9*k,1.4),k=1-.75*k,wind=.05,hand=(('R',tuple(mix((-1.7,3.9,.6),(-.5,5.35,1.75),rampa(u,vi-.1,vi+.15)*(1-rampa(u,vi+.8,vi+1.1))))),),maos={'R':('solta','aberta',rampa(u,vi-.1,vi+.1))},pulso={'R':((1,.2,.15),(0,0,-1),max(.01,rampa(u,vi-.1,vi+.15)*(1-rampa(u,vi+.8,vi+1.1))))})
        B=V(5.6,0,-6.5);fg=put(fogo_s(t,k),B) if k>.03 else None;return tela(J_(santuario_l(B),q,d,fg,velas([(-5.2,0,.3)],1.,t,1.5)),(3.2-2.2*z,7.2,24.5-2.*z),(-.1,5.4,-1.5),46,clima('sant_escuro','sant_claro',k),[(l[0],l[1],l[2]+.6,*[c*(1-.8*k) for c in luz_l(l,t,1.4)[3:6]],13),(-5.0,3.6,1.4,1.5,.82,.30,8),(B[0],4,B[2]+1.5,3.2*k,1.6*k,.55*k,20),(3,11,12,.30+.5*k,.32+.36*k,.44+.1*k,20)],t=t,cen=(0,6,-1),ext=20)
    # duas velas: dois mundos
    x=u-c2;f=rampa(u,c3,c3+.55)*(1-rampa(u,c4,c4+.4));k2=1-rampa(u,so,so+.10);so_=rampa(u,so-.40,so-.08)*(1-rampa(u,so+.18,so+.45));pg=rampa(u,so+.45,so+.85);A,B=V(-3.0,3.2,9.4),V(3.0,3.2,9.4);A=A+V(1.15,.95,-.9)*pg
    ol=mix(mix(-22,24,f),mix(24*rampa(u,c4,so-.4),-14,rampa(u,so+.2,so+.5)),rampa(u,c4,c4+.4));p=idle(t,spine=(13+9*so_,.35*ol,0),head=(6+4*so_,.75*ol,0));ex=mixe(mixe(expr('curioso'),expr('triste'),f),expr('determinado',ab=.12),so_);q,W=dk(p,ex,(0,0,6.5),0,t,wind=.05,sem=('sword',),hand=(('R',tuple(mix((-1.75,4.4,1.5),no_tronco(p,A+V(.05,.55,-.45),(0,0,6.5),0),rampa(u,so+.2,so+.5)))),('L',(1.55,4.2,1.35))),maos={'R':('aberta','segurar',rampa(u,so+.3,so+.5)),'L':'solta'},pulso={'R':((.6,.1,1),(.7,-.1,-.3))})
    m=M();[box(m,(0,2.95-.0*i,8.2+.9*i),(10.6,.5,.86),'x',srgb('#5b4334')*(1+.08*(i%2))) for i in range(3)];[box(m,(s_*4.2,1.3,9),(.5,2.7,1.6),'x',srgb('#3a2c26')) for s_ in(-1,1)];y=u-so;fu=bolas([B+V(.12*math.sin(y*5+i),1.7+.9*i*min(1,y)+y*.8,.1*i) for i in range(5)],np.array([.26,.20,.16,.12,.09])*math.sin(min(1,max(0,y)/1.7)*math.pi),'#6d6a76') if 0<y<1.7 else None
    m2=mundo_v(0,t,B+V(0,2.75,0),.36);m2=some(m2,rampa(u,so+.05,so+.7),t,'#7a7a88',5) if u>so+.05 else m2
    im=tela(J_(santuario(),static(m),q,velas([A],1.,t,1.15),velas([B],k2,t,1.15),mundo_v(1,t,A+V(0,2.75,0),.36+.06*pg),m2,fu),(mix(mix(-1.2,1.2,f),0,rampa(u,c4,c4+.4)),7.7,28.-1.4*sm(x/(D-c2))),(mix(mix(-.8,.8,f),0,rampa(u,c4,c4+.4)),6.0,8),43,'sant_escuro',[(A[0],A[1]+2.0,A[2]+1.2,2.0+.8*pg,1.1+.4*pg,.40,8),(B[0],B[1]+2.0,B[2]+1.2,1.7*k2,.92*k2,.34*k2,8),(0,10,17,.30,.34,.5,14)],t=t,cen=(0,5,8),ext=14);return im
@unico
def _bacia_l():
    m=M();lathe(m,[(-.2,2.5),(.5,2.7),(.85,2.5),(.55,1.9)],'x',srgb('#77707c'),seg=12);return static(m)
def santuario_l(B): T,C,E=santuario();c=T.mean(1);k=~((np.hypot(c[:,0],c[:,2])<3.0)&(c[:,1]>.10));return J_((T[k],C[k],E[k]),put(_bacia_l(),B))
# ---- 13. FOI VOCE
def s_foi(u,D,t):
    e=em_('foi-voce');vo=e('você')-.12;c1=e('se')-.14;la=e('deixou')-.10;c2=e('luta')-.24;mo=e('motivo')-.15;c3=e('passou')-.42;fi=e('você',2)-.10
    o=GO+V(0,0,.35)
    if u<c1:   # o sol nasce atras da camera, e a sombra ganha cor
        k=rampa(u,vo-.25,vo+.65);z=sm(u/c1);g,I_=guerreiro(ajo_g(t),t=t);sw,c,R=no_peito(I_,.2,1.2,t);p=idle(t,spine=(12,0,0),head=(-4,0,0),thighL=(-14,0,4),shinL=(14,0,0));q,W=segura2(p,'serio',tuple(o),180,t,c,R,wind=.6,sem=('sword','hat') if k<.5 else ('sword',));q=vira_sombra(q,W,1-k,max(0,1-2.2*k));return tela_g(J_(cemiterio_g(),g,sw,q,ceu_c(t) if k>.3 else None),((4.8-1.5*z,6.8,27.-2.5*z),(-.1,7.6,7),46),t,[(3,12,30,.2+2.0*k,.2+1.3*k,.35+.45*k,30),(-6,14,-4,.5*(1-k),.6*(1-k),1.*(1-k),22),FILL(-5,8,18,.8*k)],clima('cem_escuro','nascer',k))
    if u<c2:   # de frente: ele larga o cabo e recua, olhando a propria mao
        x=u-c1;z=sm(x/(c2-c1));re=rampa(u,la,la+.55);g,I_=guerreiro(ajo_g(t),t=t);sw,c,R=no_peito(I_,.2,1.2,t);o2=o+V(0,0,2.6*re);p=idle(t,spine=(12-15*re,0,0),head=(-2+14*re,-6*re,0),thighR=(16*math.sin(re*math.pi),0,-4),thighL=(-14*(1-re)-14*math.sin(re*math.pi),0,4),shinL=(14*(1-re),0,0));ex=mixe(expr('serio'),expr('surpreso',ab=.35),rampa(u,la-.5,la))
        if re<.12: q,W=segura2(p,ex,tuple(o2),180,t,c,R,wind=.5)
        else: h=1+.02*math.sin(t*40);q,W=dk(p,ex,tuple(o2),180,t,wind=.5+re,sem=('sword',),hand=(('R',(-.75,5.55*h,1.95)),('L',tuple(mix((.4,4.8,2.1),(1.7,4.1,.9),re)))),maos={'R':'aberta','L':'solta'},pulso={'R':((.15,1,.1),(.1,.1,-1))})
        return tela_g(J_(cemiterio_g(),g,sw,q,ceu_c(t)),((-13.5+1.5*z,7.2,1.5+.8*z),(-.1,6.5,9.8+1.0*re),46),t,[FILL(-7,9,7,1.3),FILL(-4,7,3,.5)],'nascer',cen=(0,7,8),ext=18)
    if u<c3:   # a luta no escuro vira o comeco: a mesma camera, e a luz muda
        x=u-c2;k=rampa(u,mo,mo+1.0);aj=rampa(u,mo-.30,mo+.35);b1=c2+.46;b=rampa(u,b1-.18,b1+.12)*(1-rampa(u,b1+.5,mo-.2));po=pm(golpe_p(b,1),ajo_g(t),aj) if aj<1 else ajo_g(t);g,I_=guerreiro(po,t=t,inteiro=k<.45,arma=1-aj,olhos=1-rampa(u,mo-.3,mo+.1));L=[g]
        if k>=.45: L.append(no_peito(I_,0,1.2,t)[0])
        im_=max(0,u-b1);q,W=dk(pm(stance(1.),{'spine':(-8,0,0),'thighL':(-30,0,8),'shinL':(40,0,0),'thighR':(18,0,-8)},b),expr('determinado',ab=.2),(0,0,13.+2.4*livre(im_/.4)),180,t,wind=.8,sem=('sword',),hand=(('R',tuple(mix((-1.4,5.0,1.8),(-.4,6.6,1.9),b))),('L',(1.6,5.2,1.3))),maos={'R':'punho','L':'aberta'},pulso={'R':cabo('R',(-.1,.9,.5),(0,-.4,1))})
        if k<.5: qq=J_(q,na_mao(W,'R',espada_l(),.95)[0]);L.append(some(qq,rampa(u,mo,mo+.5),t,'#ffd08a',4) if u>mo else qq)
        fa=V(0,8.,11.);L+=[burst(fa,im_,60,'#ffd27a',4,20,.26,.5) if u>b1 else None,ceu_c(t) if k>.3 else None];fl=math.exp(-im_*6)*(u>b1);return tela_g(J_(cemiterio_g(),*L),((8.5-2*sm(x/(c3-c2)),6.0,36.),(0,mix(10.6,8.8,aj),5),50),t,[(fa[0]+1,fa[1]+1,fa[2]+2,.7+5*fl,.45+3*fl,.22+1*fl,12),(8,12,20,.5*(1-k)+.7*k,.5*(1-k)+.55*k,.75*(1-k)+.4*k,18)],clima('cem_escuro','cem_claro',k),shake=.5*fl)
    x=u-c3;L_=fi-c3;qq=3*min(1,x/L_);z=sm(x/(D-c3));g,I_=guerreiro(ajo_g(t,head=(24-20*rampa(u,fi+.5,fi+1.1),0,0)),t=t,arma=0);sw=no_peito(I_,0,1.2,t)[0];w=max(0,1-abs(qq-1)*1.3);ne=rampa(qq,1.4,2.)*(1-rampa(qq,2.5,2.95));a=-1+2*((qq*2)%1.);X=[cinza(t,(0,10,20),int(50+170*ne),(32,22,40),-2-2*ne,.09,'#f2f4fa' if ne>.3 else '#cfc8be'),folhas(t,(0,10,20),int(130*w),'#c2571e',sz=.22) if w>.05 else None]
    if u>fi-.15: d=(u-fi+.15)*5.5;X.append(dk(anda(d),'curioso',(.4,0,43.-d),180,t,wind=.6)[0])
    return tela_g(J_(cemiterio_g(),sol_branco((70*a,52-34*a*a,-140),12,1.5,'#fff0d2'),g,sw,*X),((3.5-1.5*z,7.6+.8*z,40.+16.*rampa(u,fi-.7,fi+.3)),(0,8.4,6),46),t,[FILL(5,9,40,.9,20)],estacao(qq),ext=46,cen=(0,8,16))
G.update(memoria_c=dict(G['memoria_g'],sunc=(.80,.76,.80,.85),amb=((.10,.095,.105),(.20,.195,.24))),nascer=dict(G['cem_claro'],sun=(.30,.42,.86),sunc=(1.75,1.12,.62,1.),fog=((.95,.62,.36),.0052,(.44,.36,.40),.9),expo=1.10))
@unico
def espada_l():
    """a espada das costas dele, na mao: punho na origem"""
    m=M();lathe(m,[(-1.0,.13),(1.0,.13)],'x',srgb('#4a3327'),seg=6);box(m,(0,1.1,0),(1.7,.24,.34),'x',srgb('#7a746f'));a=srgb('#8a8790')
    for z in(-1,1):
        for s_ in(-1,1): m.quad(V(0,1.2,z*.10),V(s_*.42,1.2,0),V(s_*.42,6.2,0),V(0,6.2,z*.10),a*(1.2 if s_*z>0 else .85),'x');m.tri(V(0,6.2,z*.10),V(s_*.42,6.2,0),V(0,7.1,0),a,'x')
    return static(m)
# ---- 14. DESCULPA: o quadro do gancho, devagar, e a volta para o primeiro quadro
CAM_D=lambda z:((-5.6+.8*z,7.6,26.5-1.6*z),(-5.5,8.2,2.5),50)
def s_desculpa(u,D,t):
    e=em_('desculpa');c1=e('ele')-.16;c2=e('dessa')-.16;de=e('desculpa');c3=D-1.85;tt=u-D
    if u<c1:   # chega devagar pelo caminho
        z=sm(u/c1);d=2.7*u;g,I_=guerreiro(ajo_g(t),t=t,arma=0);sw=no_peito(I_,0,1.,t)[0];q,_=dk(anda(d,.8,head=(-8,0,0)),None,(.0,0,30.-d),180,t,wind=.5);return tela_g(J_(cemiterio_g(),SOL_F,g,sw,q,ceu_c(t,(0,9,20))),((3.4,6.2,51.-3.6*u),(-.1,7.8,4),45),t,[FILL(5,9,36,1.)],cen=(0,8,14),ext=34)
    if u<c2:   # o mesmo quadro do gancho
        x=u-c1;z=sm(x/(c2-c1));d=2.6*min(x,1.75);an=1-rampa(x,1.45,1.8);k=rampa(x,2.0,3.1);g,I_=guerreiro(ajo_g(t),t=t,arma=0);sw=no_peito(I_,0,1.,t)[0];p=pm(idle(t,head=(-10+20*k,0,0),spine=(3+5*k,0,0)),anda(d,.8),an);o=(-.15,0,18.2-d);q,_=de_chapeu(p,mixe(expr('serio'),expr('triste'),k),o,180,t,k,peito=1.,wind=.35) if k>.01 else dk(p,'serio',o,180,t,wind=.35)
        return tela_g(J_(cemiterio_g(),SOL_F,g,sw,q,ceu_c(t)),(tuple(mix(V(*CAM_G[0])+V(1.0,.4,2.0),CAM_G[0],z)),(0,7.9,mix(9.4,8.3,z)),53),t,[FILL(8,8,20,.95)])
    if u<c3:   # a mao no braco dele; um segundo so de vento
        x=u-c2;z=sm(x/(c3-c2));mg=rampa(x,.25,.85);ab=rampa(u,de-1.0,de-.3);gb=rampa(u,de+.55,de+1.35)-.0;g,I_=guerreiro(ajo_g(t,head=(10+20*gb,-10+4*gb,0)),t=t);sw=no_peito(I_,0,1.,t)[0];br=I_['mao']['R']+V(-.55,.95,.35);o=V(br[0]-2.35,0,br[2]+.75);yaw=90;p=idle(t,spine=(13+3*ab,0,0),head=(-2+15*ab,0,0));al=no_tronco(p,br,o,yaw)
        q,W=dk(p,mixe(expr('triste'),expr('dormindo'),rampa(u,de-.7,de-.35)),tuple(o),yaw,t,wind=.45,sem=('hat',),hand=(('R',tuple(mix((-1.65,3.9,.7),al,mg))),('L',(1.25,4.2,1.15))),maos={'R':'aberta','L':'segurar'},pulso={'R':((.1,.30,1),(0,-1,.25),max(.01,mg)),'L':((-1,.15,.2),(-.1,.2,-1))});c=palma(W,'L',.1)[0];Rs=W['spine'][0];q=J_(q,put(chapeu(),c+Rs@V(-.8,-1.1,.05),R=Rs@eul(84,0,0)))
        return tela_g(J_(cemiterio_g(),g,sw,q,ceu_c(t,(0,9,10),110)),CAM_D(z),t,[FILL(-3,10,18,1.2),FILL(-12,9,12,.8)],cen=(0,8,6),ext=22)
    # chapeu, cabo, pe no joelho: emenda no primeiro quadro
    x=u-c3;L_=D-c3;sg=rampa(x,.45,.85);fm=rampa(x,1.0,L_-.03);ch=rampa(x,.0,.50);g,I_=guerreiro(ajo_g(t),t=t,arma=0)
    if sg<.98:
        p=idle(t,spine=(6,0,0),head=(6-6*ch,0,0));o=GO+V(0,0,1.6*(1-sg))
        if ch<.99: q,W=de_chapeu(p,expr('serio'),tuple(o),180,t,1-ch,wind=.35)
        else: sw_,c,R=no_peito(I_,0,1.,t);q,W=dk(p,expr('serio'),tuple(o),180,t,wind=.35,sem=('sword',),hand=tuple((n,tuple(mix(V(s_*1.7,3.9,.6),V(*no_tronco(p,c+R[:,1]*y*SE,o,180)),sg))) for n,s_,y in(('R',-1,.5),('L',1,-.62))),maos={'R':('solta','punho',sg),'L':('solta','punho',sg)})
        return tela_g(J_(cemiterio_g(),SOL_F,g,no_peito(I_,0,1.,t)[0],q,ceu_c(t)),CAM_G,t,[FILL(7,8,17,.8)])
    tr=.5*fm*math.sin(t*37);sw,c,R=no_peito(I_,0,1.+.25*math.sin(t*23)*fm,t,tr);base=idle(t,spine=(8,0,0),head=(-2,0,0));p=pm(base,puxando(t,fm),fm);q,W=segura2(p,mixe(expr('serio'),expr('determinado',ab=.1),fm),tuple(GO),180,t,c,R,wind=.35);return tela_g(J_(cemiterio_g(),SOL_F,g,sw,q,ceu_c(t)),CAM_G,t,luz_g(c,1.),shake=.05*fm)
SC={'espada-no-peito':s_espada,'cemiterio-claro':s_claro,'motivo':usa('motivo',com=com_motivo),'parede-falsa':s_parede,'cemiterio-escuro':s_escuro,'inteiro':s_inteiro,'sino-parado':s_sino,'lado-a-lado':s_lado,'bainha':s_bainha,'teste':s_teste,'quem-foi':s_quem,'velhinha':s_velhinha,'foi-voce':s_foi,'desculpa':s_desculpa}
EMO={'espada-no-peito':'determinado surpreso','cemiterio-claro':'curioso confiante curioso surpreso ironico','motivo':'confiante confiante serio serio','parede-falsa':'curioso ironico surpreso','cemiterio-escuro':'medo medo surpreso','inteiro':'curioso medo medo','sino-parado':'serio triste triste','lado-a-lado':'curioso serio triste triste','bainha':'serio','teste':'confiante serio serio','quem-foi':'curioso curioso surpreso','velhinha':'curioso','foi-voce':'serio','desculpa':'triste'}
CLARO,OURO_T,FOGO_T=(255,240,214),(255,206,92),(255,122,44)
def cabe(txt,s,larg=960): return min(s,s*larg*pecas.W/1080/max(1,CZ(s).getlength(txt)))
def titulos(a,name,u,D,t):
    b=lambda tx,cy,tam,x,cor,al,e0=.12:np.clip(bate(a.astype(np.float32),tx,cy,tam,x,cor,al,.16,e0),0,255).astype(np.uint8)
    if name=='espada-no-peito':
        h,f=em('espada-no-peito','errado')-.02,em('espada-no-peito','jogou')-.10
        if h<=u<f: return b('O CARA ERRADO',285,cabe('O CARA ERRADO',220,940),u-h,OURO_T,1-rampa(u,f-.14,f),.16)
    if name=='cemiterio-claro' and .05<=u<1.55: return b('DARK SOULS 3',285,cabe('DARK SOULS 3',190,900),u-.05,CLARO,1-rampa(u,1.37,1.55))
    if name=='bainha':
        h,f=em('bainha','gundyr')-.03,em('bainha','armadura')+.75
        if h<=u<f: return b('GUNDYR',290,cabe('GUNDYR',250,860),u-h,OURO_T,1-rampa(u,f-.18,f),.16)
    return a
CORTE=.35
def _ev_espada(d):
    e=em_('espada-no-peito');h=e('errado')-.06;c1=e('jogou')-.44;c2=e('dark')-.06
    return [('3d/rangido',0,.55,h),('3d/vento',0,.26,c2),('blade',h-.03,.90),('impact',h,.95),('3d/golpe_luz',h,.60,.8),('3d/passo_gigante',c1+.10,.75,.8),('3d/blocos',c1+.05,.40,.7),('3d/lata',c2+.26,.95),('3d/capacete_rola',c2+.36,.80,1.5),('3d/vento',c2,.20,d-c2)]
def _ev_claro(d):
    e=em_('cemiterio-claro');c1=e('cemitério')-.16;c2=e('guerreiro')-.22;a=e('ajoelhado');c4=e('puxa')-.14;c5=e('levanta')-.10;H=(e('aí')-.12+.52,e('geralmente')-.14+.26,e('você',2)-.14+.24)
    return [('3d/arrasta',.10,.62,1.1),('3d/vento',0,.24,7.),('3d/petalas_',1.35,.30,.5)]+[('3d/bota_pisa',c1+.12+.32*i,.32) for i in range(5)]+[('3d/toc',a+.12,.50),('3d/toc',a+.48,.50),('3d/duvida',a+.62,.20),('3d/rangido',c4,.50,c5-c4-.4),('blade',c5-.40,.80),('3d/golpe_luz',c5-.38,.40,.6),('3d/passo_gigante',c5+.05,.70,.8)]+[x for h in H for x in(('whoosh',h-.22,.40),('impact',h,.85))]+[('3d/sopro',H[2]+.6,.30,.7)]
def _ev_motivo(d):
    e=em_('motivo');return [('3d/vento',0,.16,d),('ember-pop',e('acende')+.05,.70),('ember-pop',e('fogueira'),.55),('ember-pop',e('vida'),.35),('ember-pop',e('ali'),.35)]
def _ev_parede(d):
    e=em_('parede-falsa');b=e('baú');fa=e('falsa')-.05;c2=e('cai')-.02;c3=e('reconhece')-.30
    return [('3d/bau_abre' if False else '3d/porta',b-.35,.50,.6),('3d/rangido',b-.30,.36),('3d/duvida',b+.42,.22),('3d/toc',fa-.16,.40),('3d/fumaca_',fa,.80),('3d/sopro',fa+.05,.50,.8),('3d/queda',c2,.70,c3-c2),('3d/tomba',c3,.95),('impact',c3,.50),('3d/petalas_',c3+.30,.24,.4)]
def _ev_escuro(d):
    e=em_('cemiterio-escuro');ca=e('caminho')-.1;c1=e('sol')-.42;return [('3d/ruir',0,.12,d)]+[('3d/bota_pisa',.12+.32*i,.30) for i in range(4)]+[('3d/arrasta',1.45,.16,.5)]+[('ember-pop',ca+(c1+.35-ca)*i/6,.50) for i in range(7)]+[('3d/coracao',c1+.5,.40)]
def _ev_inteiro(d):
    e=em_('inteiro');ac=e('acordar')-.62;c2=e('muito')-.16;su=e('forte')+.02
    return [('3d/bota_pisa',.10+.36*i,.24) for i in range(4)]+[('3d/coracao',e('peito'),.42),('3d/rangido',ac,.62,.9),('3d/coracao',ac+.5,.52),('3d/colosso_geme',c2,.60,1.6),('3d/passo_gigante',c2+.30,.95),('3d/corrente',c2+.1,.50,.6),('3d/apaga',su,.75),('whoosh',su-.05,.40)]
def _ev_sino(d):
    e=em_('sino-parado');c1=e('alma')+.42;c2=e('um')-.14;c4=e('sino')-.20;c5=e('tocava')+.36
    return [('3d/passo_gigante',.36,.85),('3d/lata',.40,.50),('3d/cinza_' if False else '3d/petalas_',.62,.50,1.0),('3d/plim',c1+.05,.40),('3d/golpe_luz',c2-.1,.34,.7),('3d/passo_gigante',c2+.35,.24),('3d/passo_gigante',c2+1.05,.24),('3d/vento',c2,.22,d-c2),('3d/corrente',c4+.1,.24,.7),('3d/tique',c5+.10,.45),('3d/tique',c5+.32,.30)]
def _ev_lado(d):
    e=em_('lado-a-lado');c1=e('caminho')-.12;c2=e('acender')-.30;fg=e('fogo')-.04;c3=e('ninguém')-.15;c4=e('lembra')-.35;ta=e('tarde')-.1
    return [('3d/arrasta',.08,.66,1.0)]+[('3d/bota_pisa',c1+.10+.34*i,.36) for i in range(5)]+[('ember-pop',fg,.90),('3d/golpe_luz',fg,.30,.6),('3d/sopro',ta,.34,.8),('3d/vento',c3,.30,d-c3),('3d/petalas_',c4+.3,.24,1.0)]
def _ev_bainha(d):
    e=em_('bainha');fi=e('virou')-.10;c3=e('guardando')-.22;c4=e('esperança')-.40;ch=e('chama')-.05
    return [('impact',e('gundyr')-.03,.80),('3d/vento',0,.20,7.),('3d/arranha',fi+.25,.30,.9),('3d/passo_gigante',fi+1.0,.40),('3d/corrente',c3+.75,.34,.5),('3d/rangido',c3+1.1,.26),('3d/vento',c4,.30,d-c4),('ember-pop',ch,.60)]
def _ev_teste(d):
    e=em_('teste');c1=e('era')-.13;c2=e('perdeu')-.35;ol=e('merecia')-.12;c4=e('sua')-.34;return [('3d/arrasta',.02+.30*i,.46,.4) for i in range(4)]+[x for h in(c1+.42,c2+.10,c2+.78) for x in(('whoosh',h-.22,.40),('impact',h,.80))]+[('3d/rangido',ol,.55,.7),('3d/tique',c4+.14,.60),('3d/petalas_',c4+.2,.45,.8)]
def _ev_quem(d):
    e=em_('quem-foi');c2=e('foi')+.32;c4=e('velhinha')-.30;return [('3d/bota_pisa',.10+.36*i,.28) for i in range(6)]+[('riser',e('jogo')-.2,.30,1.2),('3d/apaga',c2-.05,.50)]+[('ember-pop',c2+.06*i,.36) for i in range(6)]+[('3d/duvida',c2+.35,.30),('3d/coracao',c4+.1,.40),('3d/rangido',c4+.5,.24)]
def _ev_velhinha(d):
    e=em_('velhinha');la=e('depois')-.15;ap=e('age')-.35;so=e('fica')+.55;c2=e('muita')-.30
    return [('3d/ruir',0,.10,la),('3d/golpe_luz',la+.1,.40,.9),('ember-pop',la+.35,.70),('3d/plim',ap+.30,.36),('3d/duvida',e('visto')-.25,.36),('3d/plim',c2+.2,.28),('3d/sopro',so-.10,.75,.5),('3d/apaga',so,.40),('3d/petalas_',so+.1,.24,.6)]
def _ev_foi(d):
    e=em_('foi-voce');vo=e('você')-.12;la=e('deixou')-.10;c2=e('luta')-.24;mo=e('motivo')-.15;c3=e('passou')-.42;fi=e('você',2)-.10
    return [('riser',vo-1.2,.36,1.2),('impact',vo,.85),('3d/golpe_luz',vo,.50,.9),('3d/arrasta',la+.05,.30,.5),('3d/coracao',la+.3,.50),('blade',c2+.44,.75),('impact',c2+.46,.75),('3d/passo_gigante',mo+.25,.75),('3d/vento',c3,.32,d-c3)]+[('3d/bota_pisa',fi+.10+.36*i,.34) for i in range(5)]
def _ev_desculpa(d):
    e=em_('desculpa');c1=e('ele')-.16;de=e('desculpa');return [('3d/vento',0,.24,6.),('3d/vento',6.,.34,d-6.)]+[('3d/bota_pisa',.15+.45*i,.26) for i in range(9)]+[('3d/petalas_',c1+2.2,.24,.6),('3d/rangido',de+.60,.34,.8),('3d/petalas_',d-1.8,.24,.4),('3d/corrente',d-1.1,.26,.4),('3d/rangido',d-.75,.50,.75)]
EV={'espada-no-peito':_ev_espada,'cemiterio-claro':_ev_claro,'motivo':_ev_motivo,'parede-falsa':_ev_parede,'cemiterio-escuro':_ev_escuro,'inteiro':_ev_inteiro,'sino-parado':_ev_sino,'lado-a-lado':_ev_lado,'bainha':_ev_bainha,'teste':_ev_teste,'quem-foi':_ev_quem,'velhinha':_ev_velhinha,'foi-voce':_ev_foi,'desculpa':_ev_desculpa}
def curvas(S,tot):
    """trilha no comeco; some no cemiterio escuro; piano na historia dele e no pedido de desculpa; no fim, so vento"""
    a=lambda c,*k:S[c][0]+em(c,*k);f=lambda c:S[c][0];z=lambda c:sum(S[c]);T=[(0,.44),(a('espada-no-peito','errado')-.1,.46),(a('espada-no-peito','errado'),.58),(a('espada-no-peito','dark')-.1,.50),(a('espada-no-peito','dark')+.1,.12),(f('cemiterio-claro')+.4,.26),(a('cemiterio-claro','ajoelhado'),.18),(a('cemiterio-claro','puxa'),.24),(a('cemiterio-claro','levanta'),.42),(z('cemiterio-claro')-.3,.40),(f('motivo')+.4,.26),(a('motivo','nem')-.1,.16),(f('parede-falsa')+.3,.22),(a('parede-falsa','falsa')-.1,.18),(a('parede-falsa','cai'),.36),(a('parede-falsa','reconhece')-.3,.02),(a('inteiro','muito')-.4,.0),(a('inteiro','muito'),.46),(a('inteiro','forte')+.1,.42),(f('sino-parado')+.5,.0),(f('teste')-.4,.0),(f('teste')+.3,.26),(a('teste','ficou'),.14),(f('quem-foi')+.3,.20),(a('quem-foi','foi'),.24),(z('quem-foi'),.16),(a('velhinha','depois'),.18),(a('velhinha','santuário')+.2,.28),(a('velhinha','outros'),.18),(z('velhinha')-.2,.10),(a('foi-voce','derrotou'),.16),(a('foi-voce','você')-.15,.34),(a('foi-voce','você'),.50),(a('foi-voce','se'),.22),(a('foi-voce','passou'),.10),(a('foi-voce','passou')+.8,.0),(tot-1.2,.0),(tot-.04,.44)]
    p,q=a('sino-parado','um')-.2,f('bainha')+.1;r=a('foi-voce','passou')-.1;return sorted(T,key=lambda k:k[0]),[(0,0),(tot,0)],[(p,p+14.6,[(0,.34),(3.,.38),(12.,.36),(14.6,.0)]),(q,q+13.4,[(0,.32),(4.,.40),(11.,.42),(13.4,.0)]),(r,r+14.4,[(0,.30),(4.,.40),(12.,.38),(14.4,.0)])],.03
MOMENTO={
 'espada-no-peito':dict(errado='a espada sai, brasa na câmera',jogou='o gigante se levanta',dark='corte: o elmo rola até a câmera'),
 'cemiterio-claro':dict(cemitério='corte: passa pela cruz torta',guerreiro='corte: o Gundyr ajoelhado',ajoelhado='cutuca com o dedo',puxa='corte: puxa a espada',levanta='corte: o gigante levanta',aí='corte: primeira surra',geralmente='corte: segunda surra',você_2='corte: terceira surra'),
 'motivo':dict(acende='a espada acende a fogueira'),
 'parede-falsa':dict(baú='abre o baú',parede='corte: encosta na parede',falsa='a parede vira fumaça',passa='tomba para trás, no vão',cai='corte: cai girando no escuro',reconhece='corte: o chão'),
 'cemiterio-escuro':dict(covas='a mão na cruz torta',caminho='as velas acendem, uma por uma',sol='corte: procura o sol'),
 'inteiro':dict(espada='corte: o peito inteiro',peito='som de coração',acordar='a cabeça vira',muito='corte: levanta sozinho',forte='as velas se apagam'),
 'sino-parado':dict(alma='a armadura vira cinza',um='corte: dentro da luz, o campeão chega',santuário='corte: a fogueira fria',sino='corte: o sino parado',tocava='a areia para'),
 'lado-a-lado':dict(caminho='corte: a cruz torta, nos dois',acender='corte: a mão na fogueira',fogo='só a da direita acende',tarde='o Gundyr abaixa a cabeça',ninguém='corte: o pedestal vazio',lembra='corte: a cinza cobre o elmo'),
 'bainha':dict(gundyr='GUNDYR',armadura='corte: a armadura',um='corte: a sombra e a espada',virou='a espada entra devagar',guardando='corte: as mãos fecham na lâmina',esperança='corte: as estações passam',chama='a brasa cresce'),
 'teste':dict(era='corte: o primeiro voa',perdeu='mais dois voam',ficou='corte: o Donecker chega',merecia='a cabeça se levanta',sua='corte: a areia volta a cair'),
 'quem-foi':dict(jogo='corte: a luz sobe pela sombra',foi='corta antes do rosto',uma='as velas da interrogação acendem',velhinha='corte: a silhueta no trono'),
 'velhinha':dict(depois='a luz começa a mudar, sem corte',santuário='o santuário já está claro',age='ela aponta e sorri',visto='ele olha para trás',muita='corte: duas velas, dois mundos',outros='o mundo apagado',mas='volta para a primeira vela',fica='sopra a segunda'),
 'foi-voce':dict(você='a sombra ganha cor',se='corte: de frente',deixou='larga o cabo e recua',luta='corte: a luta no escuro',motivo='a luz muda, e ele cai de joelhos',passou='corte: as estações passam',você_2='o Donecker aparece no caminho'),
 'desculpa':dict(ele='corte: o quadro do gancho',dessa='corte: a mão no braço dele',desculpa='silêncio, e o Gundyr abaixa a cabeça'),
}
DESC={
 'espada-no-peito':'O Donecker arranca a espada em espiral do peito do Gundyr ajoelhado, com um pé no joelho dele. Brasa na câmera. O gigante se ergue contra o sol fraco. Corte seco: o elmo coroado rola até a câmera, e o Donecker tira o chapéu, sem graça.',
 'cemiterio-claro':'Ele sai do caixão espanando a cinza, passa pela cruz torta e acha o Gundyr ajoelhado. Cutuca com o dedo, puxa a espada, e leva três surras em três ângulos. Na última, só o chapéu volta.',
 'motivo':'A espada em espiral, fincada na lenha, acende a fogueira. Ele se aquece e se levanta.',
 'parede-falsa':'Numa sala escura, ele abre o baú, faz pouco caso e se encosta na parede, que vira fumaça. Cai girando no escuro, com o chapéu mais devagar que ele, e reconhece o chão.',
 'cemiterio-escuro':'A mesma câmera do primeiro cemitério, agora no escuro. A mão na cruz torta, a olhada para trás, e as velas acendendo sozinhas pelo caminho.',
 'inteiro':'O Gundyr ajoelhado, sem espada no peito. A cabeça vira devagar, a lanterna treme, e ele se levanta sozinho, de olhos acesos, enquanto as velas se apagam.',
 'sino-parado':'O Gundyr cai e vira cinza. Na luz que sobra na palma do Donecker passa a lembrança: o campeão chega ao santuário, a fogueira está fria, o sino está coberto de teia, e a areia de uma ampulheta para.',
 'lado-a-lado':'Tela dividida: o Gundyr à esquerda e o Donecker à direita fazem o mesmo caminho. Só a fogueira da direita acende. Depois, um pedestal vazio e o elmo sumindo na cinza.',
 'bainha':'O nome dele. Uma sombra encapuzada finca a espada no peito do Gundyr, devagar, sem raiva. Ele fecha as mãos na lâmina, abaixa a cabeça, e as estações passam em volta.',
 'teste':'Caixões se abrem em fila, e os viajantes voam, um por um. Por último chega o Donecker. O Gundyr levanta a cabeça, e a areia volta a cair.',
 'quem-foi':'A câmera e o Donecker dão a volta na sombra. A luz sobe pela bota, pela capa, pela mão na espada, e corta antes do rosto. Uma interrogação de velas, e a silhueta da serva no trono.',
 'velhinha':'A serva do santuário no trono de pedra. Sem corte, o santuário passa do escuro para o claro, e ela aponta para ele, sorrindo. Depois, duas velas com dois mundos: ele sopra a do mundo apagado.',
 'foi-voce':'O sol nasce, e a sombra ganha cor: é o Donecker. Ele larga o cabo e recua, olhando a própria mão. A luta no escuro vira o cemitério do começo, e as estações passam até ele chegar.',
 'desculpa':'O quadro do gancho, devagar. Ele tira o chapéu, encosta a mão no braço do Gundyr e abaixa a cabeça. Só vento. O Gundyr abaixa a cabeça também. Chapéu, espada, pé no joelho: volta ao primeiro quadro.',
}
