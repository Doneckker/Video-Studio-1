"""Em Sekiro, quem paga pela sua morte? (productions/sekiro-tosse)"""
import pecas
from japao import *;from japao import _vila,_braco
from povo import corre,faz,agachado,brilho_mao
from gigantes import espada_na_mao,cabo
LUA=moon((-24,74,-215),16,2.4)
J_=lambda *a:join(*[q for q in a if q is not None])
MB=dict(maos={'L':'punho'})
def don_m(pose,face,move=(0,0,0),yaw=0,t=0,**k):
    """o Donecker com o braco de madeira por cima da manga. Devolve malha e juntas"""
    q=posed(pose,face,move,yaw,t=t,**k);return J_(q[:3],braco_madeira(q[3])),q[3]
def anel(o,x,cor='#c9d6f2',r=12.,dur=.8):
    """onda baixa no chao depois de um baque"""
    if not 0<=x<dur: return None
    k=x/dur;m=M();c=srgb(cor);a,b=r*livre(k)*.86,r*livre(k);P=lambda q,i:V(*o)+V(q*math.sin(i*math.pi/18),.12+.5*(1-k)*(q==b),q*math.cos(i*math.pi/18));[m.quad(P(a,i),P(b,i),P(b,i+1),P(a,i+1),c,'x') for i in range(36)];return lum(static(m),.7*(1-k))
def neve_pula(o,x,s=1.,seed=4): return burst(o,x,44,'#dfe8fb',seed,9*s,.20*s,.9) if x>=0 else None
# ---- 1. o gancho. A pose, a camera e a luz do primeiro quadro voltam no fim do video (cura-ou-guarda)
CAMG=(V(.3,16.6,10.8),V(0,3.6,.3),47);HIT=1.30
FACE_Q=expr('surpreso',ab=.42)
def pose_q(q,m_): return dict(idle(0),head=(-22+14*q,18*(1-q)+16*(1-m_),0),spine=(-14*m_,0,0),armL=(-70+22*q-8*(1-m_),0,64),armR=(-52,0,-72),foreL=(-30*m_-8,0,0),foreR=(-24*m_-8,0,0),thighL=(-46+30*q,0,10),thighR=(-14+6*q,0,-12),shinL=(52-26*q,0,0),shinR=(34-16*q,0,0))
def queda(x,t,face=FACE_Q):
    """ele caindo de costas na direcao da camera. x: segundos ate o baque (-HIT e o primeiro quadro; 0 e o chao). Devolve malha, juntas"""
    k=min(1,max(0,1+x/HIT));q=.50+.50*k**1.7;gy=6.1-4.95*k**2.3+1.0*math.sin(math.pi*min(1,k*1.05))+(.35*max(0,1-abs(x-.14)/.12) if x>0 else 0);z=mix([.6],[.4],k)[0];m_=1-rampa(x,.0,.25);v=t*9*(1-k)
    P=pose_q(q,m_)
    p,mv=no_ar(P,(.1,gy,z),(-46-40*q,3*math.sin(v),9*(1-k)),168);r=posed(p,face,tuple(mv),168,t=t,wind=1.4*(1-k)+.2,maos=('aberta','solta',1-m_),sem=('sword',),fala=False);return r[:3],r[3]
def espada_voa(x):
    """a espada girando no ar, da mao dele ate cravar na neve"""
    k=min(1,max(0,1+x/HIT));p=mix((4.4,7.6,-1.6),(4.1,3.2,-2.4),k)+V(0,4.2*math.sin(math.pi*k),0);return put(espadao(),p,0,.72,eul(20+350*k,20,-60+600*k) if x<0 else eul(10,20,180+4*math.sin(x*40)*math.exp(-x*6)))
LUZG=lambda t:[(4,13,12,1.7,1.35,1.0,17),(-6,7,-5,2.0,1.0,.4,12)]
FIOG=[V(.35,1.9,1.5),V(1.2,6.0,-4),V(3.6,9.5,-22),V(-3.2,9.5,-52),V(3.2,9.,-86),V(6.2,7.6,-114),V(5.2,6.2,-134),V(.3,5.9,-145.7)]
JAN=V(0,0,-146)
def velho_janela(t,x): p,_,_=tossindo(seiza(t,spine=(14,0,0),armL=(4,0,2)),x);p,k,mb=tossindo(seiza(t,spine=(14,0,0),armL=(4,0,2)),x,.35,1.);q,_=morador('escultor',p,'dor',(0,0,0),78,t,1.14,hand=('R',tuple(mix((-1.3,4.2,1.4),BOCA,max(mb,.02)))),maos={'R':'punho'});return J_(q,put(_colo_v(),(0,0,0),78,1.14),bafo((1.9,5.4-1.7*k,0),(1,-.05,0),x,1.2))
from japao import _colo
def _colo_v(): return _colo('#5a4a3c')
def s_fio(u,D,t):
    b=HIT;e=em_('fio');f0=2.74;f1=4.02;x=u-b;q_,W=queda(x,u,FACE_Q if u<b else mixe(expr('dormindo'),expr('surpreso',iris=1.),rampa(u,2.30,2.46)));A=vila(1.);c_=e('pessoa',fim=True)-.10
    pu=rampa(u,1.92,2.30);v_=velho_janela(t,u-c_);L=[A,serra(),LUA,put(janela_vulto((v_[0]-V(1.1,0,0),v_[1],v_[2])),JAN)]
    if u<f0+.75: L+=[q_,espada_voa(x),neve_pula((0,.4,3),x,1.5),anel((0,.05,1),x,r=15),poeirao((0,.1,1.5),x,60,3,.42,1.1,'#c3cee6',.30)]
    if u>b-.12 and u<f0+.6:   # VOCE MORREU cai do ceu e crava no caminho, virado para a camera
        for i,(txt,z,h) in enumerate((('VOCÊ',-11.0,2.15),('MORREU',-7.75,1.72))):
            y=u-b-.03-.10*i;k=max(0,min(1,1+y/.17));L.append(put(letras(txt,h,.8,'#c2242c',cor2='#5a1218',e=.45),mix((.3,16.,z+12),(.3,.2+(.5 if y>0 else 0)*math.exp(-max(0,y)*9)*abs(math.sin(y*22)),z),k**2),0,1.,rot('x',-52))) if y>-.17 else None
    if u>1.92: L.append(fio(FIOG,t,1-pu if u<2.3 else 0,1,.13+.05*rampa(u,f0,f1),e=2.5))
    if 2.24<u<f0+.4: p=W['spine'][0]@V(0,5.7,1.3)+W['spine'][1];g=rampa(u,2.24,2.4);L.append(brasas_peito(p,t,g))
    if u<f0:
        z=rampa(u,b,b+.5);eye,at,fv=mix(CAMG[0],(.3,19.4,14.2),z),mix(CAMG[1],(0,1.6,-1.6),z),CAMG[2];p=(0,3,2);lz=LUZG(t)+([(W['spine'][1][0],4.5,2.5,2.4*rampa(u,2.2,2.4),1.7*rampa(u,2.2,2.4),.7*rampa(u,2.2,2.4),7)] if u>2.2 else [])
    else:   # a camera voa de volta pelo fio, por cima dos telhados
        k=sm((u-f0)/(f1-f0))**1.05;C=[V(.3,19.4,14.2),V(-1.2,16.5,-12),V(-1.0,14.5,-46),V(-.6,13.,-80),V(-.8,10.,-108),V(-.3,6.6,-127)];eye=poly(C,k);at=mix(poly(C,min(1,k+.22))+V(0,-5.*(1-k),-3),(0,6.2,-146),rampa(k,.5,.95));at=mix((0,1.6,-1.6),at,rampa(u,f0,f0+.35));fv=47+19*math.sin(math.pi*min(1,k))**1.2;eye=eye+V(0,0,-2.4*rampa(u,f1-.1,D));p=(eye[0],3,eye[2]-22);lz=luzes_vila(eye,1.,t,7)+[(0,8,eye[2]-6,.5,.45,.5,14)]
    sh=.03+.75*max(0,1-abs(x)/.22)*(x>=0)+.55*max(0,1-abs(x-.17)/.14)+(.10 if f0<u<f1 else 0)
    return tela(J_(*L,neva(t,(eye[0],eye[1]-4,eye[2]-14),(30,26,34),150,.08)),eye,at,fv,'vila' if u<f0 else clima('vila','vila_alta',rampa(u,f0,f0+.3)*(1-rampa(u,f1-.3,f1))),lz,t=t,ext=30 if u<f0 else 44,cen=p,shake=sh,expo=1.3+(1.2*max(0,1-abs(u-2.33)/.12)))
def brasas_peito(p,t,g): return J_(*[(lambda a:lum(put(_faisca(),V(*p)+V(math.cos(a)*(.7+.6*((t*1.9+i*.37)%1)),.3+1.6*((t*1.9+i*.37)%1),math.sin(a)*.8),0,(1-((t*1.9+i*.37)%1))*.22*g),2.6))(i*2.4+t) for i in range(12)])
@unico
def _faisca(): m=M();lathe(m,[(-1,.02),(0,.8),(1,.02)],'x',srgb('#ffe0a0'),seg=4);return static(m)
# ---- 2. cai e levanta
def sobe_cai(u,c,l,pe,t,alto=2.4):
    """cai de costas em c e levanta num pulo em l. Devolve pose, altura extra e quanto esta caido"""
    k=min(1,max(0,(u-c)/.26))**1.6;s=rampa(u,l-.05,l+.34);d=k*(1-s);j=math.sin(math.pi*min(1,max(0,(u-l+.05)/.52)));p=pm(pe,fallpose(1),d);p['head']=tuple(np.array(p.get('head',(0,0,0)))+np.array((4*math.sin(u*30)*max(0,1-(u-c-.26)/.3)*(u>c+.26),0,0)))
    if j>0: p=pm(p,dict(p,thighL=(-70,0,8),thighR=(-52,0,-8),shinL=(84,0,0),shinR=(76,0,0),armL=(-20,0,48),armR=(-20,0,-48)),j*(s>.25)*.8)
    return p,.75*d+alto*j*(s>.1)*sm(s*2.2)+.9*math.sin(math.pi*min(1,max(0,(u-c)/.26)))*(u<c+.26),d
def frente(yaw,k): return rot('y',yaw)@V(0,0,k)
peito=lambda W,z=1.0:W['spine'][0]@V(0,5.7,z)+W['spine'][1]
def fio_volta(o,u,l,t,P=None):
    """o fio que entra no peito um instante antes de ele levantar; ele nem repara"""
    k=rampa(u,l-.30,l+.02);s=rampa(u,l+.10,l+.45);P=P or [V(*o),V(*o)+V(-3,3.,-3),V(*o)+V(-9,6,-14),V(*o)+V(-14,4,-34)];return fio(P,t,max(0,1-k) if s<=0 else 0,1-s*.98,.10,e=2.6) if k>.01 and s<.98 else None
@unico
def _vila_baixo(): q=vila(1.);k=(np.abs(q[0][:,0,0])<62);return q[0][k],q[1][k],q[2][k]
def s_cai_levanta(u,D,t):
    e=em_('cai-levanta');c1,l1,c2,l2=e('cai')-.02,e('levanta')-.02,e('cai',1)-.02,e('levanta',1)-.02;c3,l3=e('errou')+.02,e('levanta',2)-.02;b1=c2-.20;b2=e('parece')-.14;pi=lambda x:(0,1.2,0)
    if u<b1:   # correndo na cumeeira, com a lua atras
        yw=68 if u<l1 else 68-40*rampa(u,l1,l1+.35);x=mix([-15.],[1.2],min(1,u/c1)**.95)[0];ph=u*13.5;am=1-rampa(u,c1-.1,c1);pe=corre(ph,.95) if u<c1 else idle(t,spine=(4,0,0));p,y,d=sobe_cai(u,c1,l1,pe,t);q=posed(p,'determinado' if u<c1 else 'dor' if u<l1-.1 else expr('confiante'),tuple(V(x,.55+y,0)+[4.3*d,0,0]),yw,t=t,wind=1.1 if u<c1 else .4)
        z=sm(u/b1);cx=x if u<c1 else 1.2;o=(cx,5.8,0);L=[telhado_grande(),put(_vila_baixo(),(6,-34,-26)),serra(-190),LUA,q[:3],neva(t,(cx,6,0),(34,24,26),130),neve_pula((x,.6,1),u-c1-.24),fio_volta(peito(q[3]),u,l1,t)]
        return tela(J_(*L),(cx+3.5-5*z,5.4+1.6*z,19.5-2.5*z),(cx+1.2*(1-z),5.6,0),48,'vila',[(cx+5,9,11,1.5,1.25,.95,14),(cx-6,2,5,1.1,.55,.25,9)],t=t,ext=26,cen=(cx,2,0),shake=.02+.4*max(0,1-abs(u-c1-.26)/.14))
    if u<b2:   # na ponte
        x=u-b1;pe=walk(t*8,1.) if u<c2 else idle(t);p,y,d=sobe_cai(u,c2,l2,pe,t);cv=rampa(u,l2+.1,l2+.4);q=posed(p,'surpreso' if u<l2 and d>.1 else expr('confiante',sorr=.6+.3*cv),tuple(V(1.6-1.4*min(1,x/.2),.05+y,.2)+[-3.6*d,0,1.2*d]),-50 if u<l2 else -50+25*cv,t=t,wind=.6)
        z=sm(x/(b2-b1));L=[ponte_jp(),put(chao_neve('#6f86b8'),(0,-9.5,0)),*[put(pinheiro_jp(h,i),(a,-9.6,b)) for i,(a,b,h) in enumerate(((-17,-14,15),(16,-17,16),(-9,-30,17),(9,-34,15),(24,-26,17)))],serra(-120,9,4),q[:3],neva(t),neve_pula((0,.3,.5),u-c2-.24),fio_volta(peito(q[3]),u,l2,t,[peito(q[3]),V(-2,5,2),V(-9,8,-8),V(-15,6,-30)]),*[balanca(lanterna(1.),(a,6.4,-3.3),t,i,6,.8) for i,a in enumerate((-6.8,6.8))]]
        return tela(J_(*L),mix((-6.5,7.2,16.5),(-4.0,6.6,16.),z),(0,5.2,0),47,'vila',[(-5,9,9,1.5,1.2,.9,14),(-6.8,5.,-2,1.6,.8,.3,8),(6.8,5.,-2,1.6,.8,.3,8)],t=t,ext=24,cen=(0,3,0),shake=.02+.4*max(0,1-abs(u-c2-.26)/.14))
    x=u-b2;ab=rampa(u,e('poder')-.18,e('poder')+.16)*(1-rampa(u,c3-.05,c3+.05));pe=idle(t,spine=(-3-9*ab,0,3*math.sin(u*5)*(1-ab)),head=(-4-10*ab+5*max(0,math.sin(u*9))*(1-ab),10*math.sin(u*2.2),0));p,y,d=sobe_cai(u,c3,l3,pe if u<l3 else idle(t),t,3.);li=rampa(u,l3+.46,l3+.62)*(1-rampa(u,l3+1.0,l3+1.12));po=rampa(u,l3+1.02,l3+1.26);k_={}   # na neve, convencido
    if u<c3: k_=dict(hand=(('R',tuple(mix((.42,5.0,1.15),(-3.4,8.0,.6),ab))),('L',tuple(mix((-.42,5.25,1.0),(3.4,8.0,.6),ab)))),maos='punho' if ab<.5 else 'aberta',pulso={'R':((-1,.6,0),(.2,0,1),ab),'L':((1,.6,0),(-.2,0,1),ab)} if ab>.02 else None)
    elif li>.02: k_=dict(hand=('R',tuple(mix((-1.5,4.2,1.),V(.85+.35*math.sin(u*26),6.35,1.0),li))),maos={'R':'reta'},pulso={'R':((1,.1,.1),(0,-1,0),li)})
    f=mixe(expr('confiante'),expr('feliz',ab=.25),ab) if u<c3 else 'surpreso' if u<c3+.3 else 'dor' if u<l3-.05 else expr('ironico',sorr=.8,oy=-.05,ox=.10) if po<.3 else expr('confiante',sorr=1.,ab=.10)
    if po>.02: k_=dict(hand=(('R',tuple(mix((-1.2,4.6,1.4),(-1.62,5.75,1.05),po))),('L',(1.62,4.55,.25))),maos={'R':'punho','L':'punho'},pulso={'R':cabo('R',tuple(mix((0,1,.4),(-.28,.75,-1.),po)),(0,0,1)) if False else ((.2,.9,.3),(1,0,.2))},sem=('sword',))
    yw=-6 if u<c3 else 8-38*d;q=posed(p,f,tuple(V(0,y,0)+frente(yw,4.*d)),yw,t=t,wind=.7,**k_);L=[chao_neve(),torii_(t),serra(-120,9,4),LUA,q[:3],neva(t),neve_pula((0,.4,1.),u-c3-.22,1.5),poeirao((0,.1,.5),u-c3-.24,50,3,.40,1.1,'#c3cee6',.32),fio_volta(peito(q[3]),u,l3,t,[peito(q[3]),V(3,5,-4),V(8,8,-16),V(13,5,-40)])]
    if li>.02: r=u-l3-.5;L.append(burst(q[3]['spine'][0]@V(1.25,6.7,.3)+q[3]['spine'][1],r,16,'#e8eefc',7,4.,.13,.55))
    if po>.02:
        eq,pt=espada_na_mao(q[3],'R');c=palma(q[3],'R',.17,.12,0)[0];d_=V(*mix((0,1,.4),(-.30,.55,-1.),po));from gigantes import _lamina;la=_lamina();R=align(V(0,1.,0),d_/np.linalg.norm(d_))@rot('y',90);L.append((la[0]@R.T+c,la[1],la[2]));s_=u-l3-1.30;L.append(brilhinho(c+R@V(0,3.4,0)+V(0,.2,.5),max(0,1-abs(s_-.12)/.16),V(0,6,16),1.,'#fff3d0',20+200*s_)) if s_>-.05 else None
    z=rampa(u,b2,c3);z2=rampa(u,l3,D);eye=mix(mix((5.6,2.2,15.5),(-2.4,4.6,18.5),z),(-1.0,6.6,12.6),z2)+V(0,3.2*rampa(u,c3,c3+.25)*(1-z2),0);return tela(J_(*L),eye,mix((0,6.0,0),(0,6.6,0),z2),47,'vila',[(5,10,11,1.7,1.4,1.05,15),(-6,5,3,.6,.55,.8,9),(-5.6,8.6,-7,1.7,.85,.32,9),(5.6,8.6,-7,1.7,.85,.32,9)],t=t,ext=26,cen=(0,4,0),shake=.015+.55*max(0,1-abs(u-c3-.24)/.14))
def torii_(t): return J_(put(torii(),(0,-.2,-9)),*[balanca(lanterna(1.),(s*4.4,11.7,-8.6),t,i,5,1.) for i,s in enumerate((-1,1))],*[put(pinheiro_jp(h,i),(a,-.3,b)) for i,(a,b,h) in enumerate(((-15,-10,13),(14,-13,14),(-10,-26,15),(12,-30,14),(-22,-24,16)))])
# ---- 3. a tosse no templo
def bracos(W,t): return braco_madeira(W)
def s_tosse(u,D,t):
    e=em_('tosse');h1=e('tosse',fim=True)-.02;b1=e('velho')-.42;b2=e('antes')-.14;b3=e('agora')-.12
    if u<b1:   # ele abre a porta e entra sorrindo; a tosse vem do escuro, onde a camera esta
        ab=rampa(u,.12,.55);k=rampa(u,.45,h1);pa=1-rampa(u,h1-.1,h1+.08);z=mix([-3.8],[4.2],min(1,max(0,(u-.35)/(h1-.35))))[0];ac=rampa(u,1.0,1.3)*(1-rampa(u,h1,h1+.12));P=pm(idle(t),walk(u*8.2,.95),pa*rampa(u,.3,.5));P.update(head=(-4+6*(1-pa),6*math.sin(t*2)*pa-14*(1-pa),0))
        q,W=don_m(P,mixe(expr('feliz',ab=.12),expr('surpreso',ab=.10,ox=-.10),1-pa),(0,.02,z),0,t,wind=.5+.5*(1-k),hand=('L',tuple(mix((1.5,4.1,1.1),V(2.0+.35*math.sin(u*11)*pa,7.6,.9),ac))) if ac>.02 else None,maos={'L':(.0,) and 'aberta' if ac>.3 else 'solta'},pulso={'L':((.15,1,.1),(0,0,1),ac)} if ac>.02 else None)
        L=[porta_dentro(ab),la_fora(),q,neva(t,(0,7,-16),(30,20,24),120),bafo((-3.2,4.4,12.0),(.35,.25,-1),u-h1,1.5)]
        return tela(J_(*L),mix((2.6,5.0,20.5),(.6,6.4,18.2),k),mix((0,6.4,0),(0,6.8,2),k),47,'templo',[(0,9,-5,.55,.72,1.35,14),(-4,8,12,1.5,.85,.36,13)],t=t,ext=26,cen=(0,5,0),shake=.012+.09*cof(u-h1))
    if u<b2:   # o velho de costas; o Donecker olha o braco novo
        x=u-b1;z=sm(x/(b2-b1));ol=rampa(u,e('braço')-.45,e('braço')-.1);v,I_=escultor(t,u-h1,(-1.9,0,-2.6),176);g=rampa(u,e('novo')-.1,e('novo')+.15)
        q,W=don_m(idle(t,head=(2+10*ol,14+22*ol,0),spine=(3,6,0)),mixe(expr('medo',ab=.05),expr('triste',pal=.28),ol),(1.75,0,1.4),232,t,hand=('L',tuple(mix((1.5,4.1,1.1),(.35,6.1,2.0),ol))),maos={'L':('aberta','punho',g)},pulso={'L':((0,1,.2),(0,0,-1),ol)})
        L=[salao_budas(),velas_t(t),v,put(entalhe(),(-2.1,0,-4.7),0,.9),q];return tela(J_(*L),mix((-5.4,7.4,17.6),(-3.6,7.4,15.8),z),mix((-.3,4.7,-1),(.35,5.3,0),z),47,'templo',luzes_t(t,1.)+[(0,9,9,.75,.62,.60,12),(3,7,-1,.5,.28,.12,6)],t=t,ext=24,cen=(0,4,0),shake=.012)
    if u<b3:   # lembranca, em luz quente: ele ria, e prendeu o braco com orgulho
        x=u-b2;z=sm(x/(b3-b2));ba=max(0,math.sin(x*9));ri=.5+.5*math.sin(t*17);v,I_=escultor(t,-9,(-2.25,0,0),52,pose=seiza(t,spine=(2-3*ri,0,0),head=(-7+4*ri,0,0),armL=(4,0,2)),face=expr('feliz',ab=.16+.2*ri),hand=('R',(-.75,5.0-.25*ba,2.65)),maos={'R':'reta'},pulso={'R':((.5,.1,1),(0,-1,0))})
        q,W=don_m(seiza(t,head=(8,10,0)),expr('feliz',oy=-.10,ab=.12),(2.35,0,.2),-52,t,wind=.05,hand=('L',(1.0,5.5,2.4)),maos={'L':('aberta','punho',rampa(u,e('tava')-.2,e('bem')))},pulso={'L':((-.2,.45,1),(0,1,-.3))});p=palma(W,'L',.1,.1)[0]
        L=[salao_budas(),velas_t(t),v,put(entalhe(),(-6.8,0,-1.4)),q,*[brilhinho(p+V(1.1*math.cos(i*2.1+t*2),.6+.9*math.sin(i*1.7+t*3),1.),max(0,math.sin(t*6+i*2.2)),(0,6,15),.4,'#ffe2a0',30*i+60*t) for i in range(4)]]
        return tela(J_(*L),mix((.6,5.6,18.6),(.2,5.2,16.4),z),(.1,3.9,0),45,'memoria',luzes_t(t,.7)+[(0,8,7,1.3,.95,.60,12)],t=t,ext=24,cen=(0,4,0),v=.62)
    x=u-b3;z=sm(x/(D-b3));h2=e('você',1,True)-.12;f=rampa(u,e('consegue')-.2,e('consegue')+.1);te=f*(1-rampa(u,h2-.2,h2))   # agora: tenta falar, a voz nao sai, tosse, e o cinzel cai
    c0=e('consegue')+.35;y=u-c0;v,I_=escultor(t,u-h2,(-.75,0,1.6),10,fum=.8,face=mixe(expr('triste',pal=.42,ab=.0),expr('triste',pal=.36,ab=.12+.14*max(0,math.sin(u*15))),te),curva=13-3*te,pose=None,voz=te*.25*max(0,math.sin(u*13)),**({} if y>0 else dict(obj=('cinzel','R',(-.3,.2,1)))))
    if y>0:
        g=max(.16,2.6-15*y*y);b_=max(0,y-.40);ci=put(cinzel(),V(-2.9+.5*min(y,.5)-.5*livre(b_/.6),g+.55*abs(math.sin(b_*13))*math.exp(-b_*6),4.6+.7*min(y,.6)),0,1.,rot('y',40+160*livre(b_/.7))@rot('x',90*min(1,y/.38))@rot('z',20))
    else: ci=None
    q,W=don_m(idle(t,head=(10,-8,4),spine=(6,0,0)),expr('triste',pal=.24,oy=-.10),(2.75,0,-3.4),-26,t);L=[salao_budas(),velas_t(t),v,ci,put(entalhe(),(1.5,0,3.9),0,.8),q]
    return tela(J_(*L),mix((1.9,5.8,18.0),(.6,5.0,15.6),z),mix((.55,4.7,0),(.1,4.1,1.),z),46,'templo',luzes_t(t,1.)+[(2.5,7,9,1.05,.80,.62,11)],t=t,ext=24,cen=(0,4,0),shake=.012+.06*cof(u-h2))
povo.OBJ.setdefault('cinzel',lambda:(cinzel(),(0,1.5,0)))
# ---- 4. a bolsa que tosse
def bolsa_na_mao(W,ab,infla,t,s=.84,sobe=0.):
    a,b=palma(W,'L',.12,.12)[0],palma(W,'R',.12,.12)[0];c=(a+b)/2;return put(bolsa(ab,infla),c+V(0,-.95*s+sobe,.05),0,s),c+V(0,-.95*s+sobe,.05)
def fumo_bolsa(o,t,k,s=1.):
    """fumacinha que sai da boca da bolsa e abre para os lados, sem tapar o rosto"""
    return J_(*[fumaca([V(*o),V(*o)+V(d*1.1,.9,.5),V(*o)+V(d*2.5,2.4,.2),V(*o)+V(d*2.9,5.2,-.4)],t+i,int(30*s),.105*s,3+i,.42,'#1b1022',.22,k) for i,d in enumerate((-1.,-.72,.8,1.05))]) if k>.05 else None
def s_bolsa(u,D,t):
    e=em_('bolsa');a1=e('item')-.12;b1=e('descrição')-.30;b2=e('tem')-.16;fe=e('parar',fim=True)-.02;h=fe+.42;ba=lambda x:cof((x%1.62)-.05)
    M0=[templo_fora(0,.8,1.,t),put(patio(),(0,0,0)),neva(t,(0,9,14),(34,24,22),130)];LZ=[luz_l(p-V(0,1.6,0),1.,t,i,9,.9) for i,p in enumerate(LT)]
    H=lambda dy=0,dz=0:(('R',(-.95,4.55+dy,1.95+dz)),('L',(.95,4.55+dy,1.95+dz)));PM=dict(maos='segurar',pulso={'R':((.35,.25,1),(1,.2,0)),'L':((-.35,.25,1),(-1,.2,0))})
    if u<b1:   # abre: a fumaca sai e o rosto fica vermelho
        ab=rampa(u,a1,a1+.28);z=sm(u/b1);re_=ab*rampa(u,e('estranho'),e('estranho')+.4);q,W=don_m(idle(t,head=(15-13*re_,0,0),spine=(4-9*re_,0,0)),mixe(expr('curioso',oy=-.13),expr('medo',oy=-.12,ab=.2),ab),(0,0,17),0,t,hand=H(0,.3*re_),**PM);bo,c=bolsa_na_mao(W,ab,.0,t);g=ab*(.55+.45*ba(u))
        return tela(J_(*M0,q,bo,fumo_bolsa(c+V(0,2.1,0),t,ab*rampa(u,a1+.1,a1+1.1)),put(pedra(g),c+V(0,1.75*ab,0),t*30,.8) if ab>.4 else None),mix((1.7,7.2,31),(.4,7.6,28.2),z),mix((0,6.1,17),(0,6.5,17),z),44,'vila',LZ+[(c[0],c[1]+2.0,c[2]+1.6,1.0*g,.24*g,.22*g,5.),(4,10,27,1.0,.85,.70,12)],t=t,ext=26,cen=(0,5,14))
    if u<b2:   # dentro dela: a pedra bate no ritmo da tosse, e o papel avisa
        x=u-b1;z=sm(x/(b2-b1));g=.25+.75*cof(x-(e('avisa')-b1)-.05)+.75*cof(x-.05);s=rampa(u,e('descrição')+.1,e('descrição')+.55)
        L=[slab((0,-.2,0),(90,.3,90),'#241a20'),put(bolsa(1.,.25*g),(0,0,0),0,1.5),fumo_bolsa((0,3.4,0),t,1.,.55),put(pedra(g),(-.0,3.6+.12*math.sin(t*3),0),t*26,1.35)]
        if s>.02: L.append(put(etiqueta('ALGUÉM TOSSE',3.5,.62),(0,3.45,2.35),0,1.,rot('x',-34+60*(1-s)+4*math.sin(t*2.4))@rot('z',3*math.sin(t*1.7))))
        return tela(J_(*L),mix((1.0,9.0,10.6),(.2,8.0,9.6),z),mix((0,2.1,.4),(0,1.8,.9),z),43,'templo',[(0,5.2,1.6,2.0*g,.40*g,.40*g,4.5),(3,9,7,1.35,1.05,.80,11)],t=t,ext=12,cen=(0,2,0),shake=.01+.05*g)
    x=u-b2;z=sm(x/(D-b2));k=1-rampa(u,fe-.16,fe-.02);olh=(-34 if u<e('tossindo')-.1 else 30)*(1-rampa(u,fe-.35,fe-.15));co=cof(u-h);su=rampa(u,h-.02,h+.10);q,W=don_m(idle(t,head=(4+6*(1-k)*(1-su)-8*su,olh*rampa(u,b2+.1,b2+.35),0),spine=(3-12*su,0,0)),mixe(mixe(expr('medo',ox=.12*np.sign(olh)),expr('serio',oy=-.13,pal=.3),1-k),expr('surpreso',ab=.3,oy=-.08),su),(0,0,17),0,t,hand=H(.1,.85*su),**PM)
    bo,c=bolsa_na_mao(W,k,1.6*co,t,.84,.16*co);L=[*M0,q,bo,fumo_bolsa(c+V(0,2.1,0),t,k) if k>.5 else None,bafo(c+V(0,2.2,.2),(1.,.5,.4),u-h,.62)]   # olha em volta, fecha... e a bolsa tosse
    return tela(J_(*L),mix((-1.6,7.0,29.5),(0,7.4,27.4),z),(0,6.3,17),44,'vila',LZ+[(4,10,27,1.0,.85,.70,12),(c[0],c[1]+2.0,c[2]+1.6,.7*k,.17*k,.15*k,5.)],t=t,ext=26,cen=(0,5,14),shake=.01+.10*co)
# ---- 5. a medica mostra de onde vem a forca
FM=[[V(-6,8,-6),V(-15,11,-20),V(-27,7,-34)],[V(6,9,-6),V(14,10,-14),V(27,6.5,-28)],[V(3,11,-10),V(2,15,-34),V(12,7,-62)],[V(-8,10,-2),V(-20,10,-8),V(-41,8,-14)],[V(-2,12,-14),V(-6,15,-40),V(-12,7,-76)],[V(8,9,-1),V(22,9,-4),V(40,8,-12)],[V(-4,12,-20),V(4,16,-60),V(11,7,-96)],[V(0,13,-24),V(-3,16,-70),V(-12,7,-110)]]
def fios_vila(o,u,L,t,r=.10): return [fio([V(*o),*FM[i]],t,0,rampa(u,a,a+.75),r,puxa=1,nos=.8) for i,a in L if u>a]
def s_medica(u,D,t):
    e=em_('medica');b1=e('você')-.55;b2=e('ela')-.16;b3=e('cada')-.14;DP=V(1.7,0,4.);LZ=[(4,11,16,1.15,.95,.78,15)];VI=[vila(1.),serra(),LUA]
    if u<b1:   # ela ergue a lanterna e olha para o peito dele
        z=sm(u/b1);er=rampa(u,.25,b1-.2);n,I_=emma(t,(-2.0,0,3.2),52,luz=tuple(mix((-1.2,4.3,1.6),(-.75,5.9,2.7),er)),face=mixe(expr('serio',pal=.30),expr('sereno',oy=-.04),er),pose=vive('emma',t,head=(3,6,-3)));q,W=don_m(idle(t,head=(2,18,0)),mixe(expr('curioso'),expr('serio',oy=-.06),er),tuple(DP),-48,t)
        return tela(J_(*VI,n,q,neva(t,(0,8,0),(30,22,24),120)),mix((-.4,7.2,20.5),(.4,7.3,18.6),z),mix((-.4,6.2,3),(0,6.3,3),z),45,'vila',LZ+[luz_l(I_['luz']+V(.4,.2,.9),1.,t,0,8,.9)],t=t,ext=26,cen=(0,4,2))
    if u<b2:   # de costas para nos: a luz mostra o fio saindo dele, e mais um, e mais outro
        x=u-b1;z=sm(x/(b2-b1));f0,f1,f2=e('força')-.15,e('sair')+.02,e('algum')+.12;n,I_=emma(t,(-3.0,0,6.6),158,luz=(-1.6,6.0,2.6),pose=vive('emma',t,head=(4,-16,0)));q,W=don_m(idle(t,head=(4+12*rampa(u,f0,f0+.3)-10*rampa(u,f1+.35,f1+.7),6-30*rampa(u,f1+.35,f1+.7),0)),mixe(expr('serio',oy=-.05),expr('surpreso',oy=-.10+.16*rampa(u,f1+.35,f1+.7),ab=.16),rampa(u,f0,f0+.2)),(1.3,0,2.4),-12,t,hand=(('R',(-1.5,4.3,1.3)),('L',(1.5,4.3,1.3))),maos='aberta');p=peito(W,1.05)
        C=[[p,p+V(1.6,1.0,1.6),V(5.6,8.4,1.),V(9,12,-16)],[p,p+V(-1.4,.8,1.7),V(-3.4,8.6,1.5),V(-9,12.5,-18)],[p,p+V(.3,2.4,1.8),V(1.6,12.6,.6),V(3,16,-22)]];g=rampa(u,f0-.1,f0+.3)
        return tela(J_(*VI,n,q,*[fio(P,t,0,rampa(u,a,a+.8),.085) for P,a in zip(C,(f0,f1+.25,f2))],brasas_peito(p-V(0,.3,0),t,g*.8),neva(t,(0,8,0),(30,22,24),120)),mix((1.6,8.1,21.4),(1.0,7.7,19.),z),mix((-.5,6.7,2),(-.1,7.0,2),z),45,'vila',LZ+[luz_l(I_['luz']+V(.2,0,-.8),1.,t,0,8,.8),(p[0],p[1]+.2,p[2]+1.6,1.2*g,.85*g,.36*g,5)],t=t,ext=26,cen=(0,4,2))
    if u<b3:   # de cima: os fios vao embora para todos os lados da vila
        x=u-b2;k=sm(x/(b3-b2));q,W=don_m(idle(t,head=(-10,20*math.sin(t),0)),'surpreso',(.8,0,2.5),0,t);n,I_=emma(t,(-1.9,0,5.0),160,luz=(-1.35,6.1,2.7));p=peito(W,1.);a0=e('sair')-.1;LV=_vila()[3];pu=np.ones(NV);pp=max(0,math.sin((u-e('pessoas'))*7))*rampa(u,e('pessoas')-.1,e('pessoas'));eye=mix((2.5,13,21),(0,37,29),k)
        return tela(J_(vila(1.-.55*pp),serra(),LUA,n,q,*fios_vila(p,u,[(i,b2-.45+.13*i) for i in range(8)],t,.15),neva(t,(0,20,-8),(50,40,50),200,.12)),eye,mix((0,6,0),(0,0,-26),k),52,'vila_alta',luzes_vila(eye,1.,t,8)+[luz_l(I_['luz'],1.,t)],t=t,ext=70,cen=(0,4,-24))
    x=u-b3;z=sm(x/(D-b3));DG=[e('volta',1),e('pedaço'),e('vida'),e('alguém')];ac=1-sum(.24*rampa(u,d,d+.18) for d in DG);pul=max([max(0,1-abs(u-d-.10)/.16) for d in DG])   # o fio na mao dele; a cada batida, a casa la atras apaga mais um pouco
    q,W=don_m(idle(t,head=(9-13*rampa(u,e('alguém')-.1,e('alguém')+.3),-4-26*rampa(u,e('vida')-.05,e('vida')+.3),0)),mixe(expr('curioso',oy=-.10),expr('triste',oy=-.03),rampa(u,e('pedaço')-.2,e('vida'))),(1.1,0,6.),-14,t,hand=(('R',(-1.45,6.0,2.3)),),maos={'R':'pinca'},pulso={'R':((-.2,.5,1),(.8,0,-.4))});h=palma(W,'R',.10,.42)[0];p=peito(W,1.05);CA=V(-6.4,0,-13.);cq,mk=casa_jp(10.5,7.,5.6,1,.8);cs=put(apaga(cq,mk,ac,1.3),CA,24,1.15);lp=CA+V(5.4,6.4,6.6)
    return tela(J_(chao_neve(),serra(),LUA,cs,*[put(pinheiro_jp(hh,i),(a,-.3,b)) for i,(a,b,hh) in enumerate(((9,-16,14),(14,-9,12),(-17,-20,15),(4,-30,16)))],balanca(lanterna(ac),lp,t,1,4,1.5),q,fio([p,p+V(-.8,.3,1.1),h,h+V(-1.3,.3,-2.4),V(-3.0,7.4,-3.4),lp-V(0,2.4,0)],t,0,1,.07+.06*pul,puxa=1),neva(t,(0,8,0),(30,22,24),120)),mix((.4,7.5,20.6),(-.6,7.2,18.0),z),mix((-.9,6.6,3),(-1.1,6.6,3),z),44,'vila',LZ+[luz_l(lp-V(0,2.2,-1),ac,t,1,9),(h[0],h[1]+.2,h[2]+1.2,.9*pul+.3,.6*pul+.2,.25*pul+.08,4)],t=t,ext=26,cen=(0,4,0),shake=.01+.05*pul)
# ---- 6. a vila vai apagando
ORD=[7,8,12,2,17,13,3,22,18,6,23,1,27,28,11,32,16,33,21,0,37,26,38,31,4,5,9,10,14,15]   # ordem em que as lanternas ficam cinza
def apagadas(n,u=None,T0=None,dt=.13):
    """n ja cinza; a partir de T0, mais uma a cada dt segundos"""
    a=np.ones(NV)
    for i,j in enumerate([j for j in ORD if j<NV]):
        a[j]=0. if i<n else (1-rampa(u,T0+dt*(i-n),T0+dt*(i-n)+.16) if T0 is not None else 1.)
    return a
def don_cai_rua(u,h,t,pe=(0,0,-6.)): p,y,d=sobe_cai(u,h-.24,h+9,idle(t),t);q,W=don_m(p,'dor' if d>.6 else 'determinado',tuple(V(*pe)+[0,y,3.8*d]),0,t);return q,W
def s_espalha(u,D,t):
    e=em_('espalha');h1,h2=e('morre')+.10,e('morre',1)+.10;b1=e('agora')-.16;b2=h2-.34;b3=e('velhinha')-.42;b4=e('pode')-.16;tv,tl=e('vendedor')-.20,e('velhinha')+.16;LV=_vila()[3]
    if u<b1 or b2<=u<b3 or u>=b4:
        if u<b1: n,h,z=1,h1,sm(u/b1);eye,at=mix((0,42,20),(-1.5,33,13),z),mix((0,0,-24),(0,0,-17),z);ac=apagadas(1,u,h1+.10,9)
        elif u<b3: n,h,z=2,h2,sm((u-b2)/(b3-b2));eye,at=mix((9,30,10),(5,26,7),z),mix((0,0,-20),(0,0,-16),z);ac=apagadas(2,u,h2+.10,9)
        else: n,h,z=3,-9,sm((u-b4)/(D-b4));eye,at=mix((-6,24,8),(0,58,30),z),mix((0,0,-24),(0,0,-46),z);ac=apagadas(3,u,b4+.18,.085)
        x=u-h;q,W=don_cai_rua(u,h,t) if h>0 else (None,None);j=ORD[n];L=[vila(ac),serra(),LUA,q,neva(t,(eye[0],eye[1]-16,eye[2]-22),(50,30,50),190,.13)]
        if h>0: L+=[anel((0,.1,-7.),x,r=20,dur=.9),neve_pula((0,.4,-7),x,1.6),fio([V(0,1.9,-7.4),V(*(LV[j]*.5+V(0,7,-5))),LV[j]],t,0,rampa(x,.02,.12)*(1-rampa(x,.45,.8)),.16) if x>.02 else None,brilhinho(LV[j]+V(0,.4,.6),max(0,1-abs(x-.10)/.18),eye,4.,'#ffd9a0',20)]
        return tela(J_(*L),eye,at,52,'vila_alta',luzes_vila(eye,ac,t,9,8),t=t,ext=72,cen=(0,4,-26),shake=.02+.65*max(0,1-abs(x-.02)/.16)*(x>-.02))
    if u<b2:   # o vendedor larga a caixa e tosse
        x=u-tv;z=sm((u-b1)/(b2-b1));y=max(0,x-.02);ca=min(1,max(0,1-(u-b1)/(tv-b1)));cy=max(0,3.9-20*y*y);q_=max(0,y-.44);n,I_=tossidor('vendedor',pm(vive('vendedor',t),walk(u*9,.7),ca),'feliz' if x<-.05 else 'triste',(.6-2.2*ca,0,2.6),12+30*ca,t,x,hand=(('R',(-1.05,4.7,1.75)),('L',(1.05,4.7,1.75))) if x<0 else (('L',(1.3,3.7,.9)),),maos={'R':'segurar','L':'segurar'} if x<0 else None)
        bx=put(caixote_jp(),I_['g'](I_['W']['spine'][0]@V(0,3.95,2.35)+I_['W']['spine'][1]) if x<=.02 else V(.95,cy+.35*abs(math.sin(q_*11))*math.exp(-q_*6),5.3),12+30*ca,1.,eul(0,14,0)@rot('x',-14*min(1,q_/.2)) if x>.02 else rot('y',12+30*ca));fr=[put(_fruta(i),V(.95+(1.5+.4*i%2)*math.sin(i*2.2)*livre(q_/.7),.3+1.6*max(0,math.sin(min(1,q_/.42)*math.pi)),5.4+1.6*math.cos(i*2.2)*livre(q_/.7)*.8)) for i in range(7)] if q_>0 else []
        ac=1-rampa(u,b1,b1+.05);return tela(J_(chao_neve(),put(barraca(ac,t),(0,0,-3.2)),serra(),*[put(pinheiro_jp(hh,i),(a,-.3,b)) for i,(a,b,hh) in enumerate(((-12,-12,14),(13,-14,15)))],n,bx,*fr,poeirao((.95,.05,5.4),q_,26,3,.22,.8,'#c3cee6',.4) if q_>0 else None,neva(t)),mix((3.6,6.8,19.5),(2.6,6.4,17.2),z),mix((.3,5.6,0),(.5,5.4,1),z),46,'vila',[(4,10,13,1.35,1.1,.85,14),(-3,8,2,.5,.45,.55,9)],t=t,ext=24,cen=(0,5,0),shake=.012+.35*max(0,1-abs(y-.45)/.10)*(y>.40)+.05*cof(x))
    x=u-tl;z=sm((u-b3)/(b4-b3));ap=rampa(u,b3+.05,tl)   # a velhinha se apoia na porta e tosse
    n,I_=tossidor('velhinha',vive('velhinha',t,spine=(12+8*ap,0,-8*ap),head=(6,0,4*ap)),'triste',(.4,1.25,2.6),-20,t,x,hand=('L',tuple(mix((1.4,4.4,1.),(2.1,5.7,.75),ap))),maos={'L':'aberta'},pulso={'L':((0,1,.3),(1,0,-.2),ap)});P0=V(2.55,0,2.0)
    return tela(J_(templo_fora(.92,.9,1-ap,t),put(_batente(),P0),patio(),n,neva(t,(0,8,14),(30,22,20),110)),mix((-2.6,6.6,20.4),(-1.4,6.4,17.8),z),mix((.8,5.6,0),(.7,5.4,1),z),45,'vila',[(-4,10,14,1.30,1.05,.82,14),(0,7,-3,1.2,.7,.28,9)],t=t,ext=24,cen=(0,5,3),shake=.012+.05*cof(x))
@unico
def _batente(): m=M();lathe(m,[(1.2,.34),(12.2,.32)],'x',srgb(MAD)*1.3,seg=8);return static(m)
@unico
def _fruta(i): m=M();elipsoide(m,(0,0,0),(.32,.30,.32),'x',srgb(('#e08a2c','#c9482c','#d9a13c')[i%3]),4,7);return static(m)
def alcanca(nome,pose,P,move,yaw,s=1.):
    """ponto do mundo -> espaco do peito, para hand=. nome None: o Donecker"""
    R,b=mats(pose,(0,0,0),0)['spine'];k=s*(povo.TIPOS[nome]['alt'] if nome else 1);return tuple(R.T@(rot('y',yaw).T@(V(*P)-V(*move))/k-b))
def chapa(q,z=0,k=.012): T=q[0].copy();T[...,2]=z+k*(T[...,2]-T[...,2].min());return T,q[1],q[2]
# ---- 7. o placar
MORTES=usa('contador',textos={});MORT_T=lambda n,b:b*.8*((n-1)/46)**(1/1.5)
def com_placar(s,q,F):
    """quatro lanternas no alto do quadro: a cada dez mortes, uma apaga"""
    u,D,t=s.u,s.D,s.t;x=min(.9999,(u/(D*.80))**.8)*9;i=int(x);f=x-i;k=sm((f-.18)/.4) if u<D*.8 else 1;r=np.random.default_rng(i);r.uniform(-150,150);px=r.uniform(-1.5,1.5);ang=math.pi+[.0,.5,-.45,.25,-.7,.7,-.2,.35,0][i%9]
    eye,at=V(15*math.sin(ang),3+r.uniform(1,5),15*math.cos(ang)),V(px,4.6-1.6*k,2);fr,ri,up=eixos(eye,at);R=np.stack([ri,up,-fr],1);L=[];X=[]
    for n in range(4):
        h=MORT_T(10*(n+1),D);a=1-rampa(u,h,h+.10);pu=max(0,1-abs(u-h-.05)/.16);p=eye+fr*10.4+ri*(-1.98+1.32*n)+up*(4.55+.10*pu);l=lanterna(a);sw=(4+22*pu)*math.sin(t*2.2+n*1.7);L.append((l[0]*.50*(1+.25*pu)@(R@rot('z',sw)).T+p-(R@rot('z',sw))@V(0,.95,0),l[1],l[2]))
        if a>.1: X.append((*(p-fr*.6),.5*a,.26*a,.10*a,3))
    return join(q,*L),[*F,*X]
MORTES.com=com_placar;MORTES.ator=lambda s,n,*a,**k:don_m(*a,**k)[0] if not isinstance(n,str) else None
def longe(o): LV=_vila()[3];return np.linalg.norm((LV-V(*o))[:,[0,2]],axis=1)
def s_placar(u,D,t):
    e=em_('placar');b=e('tem')-.14
    if u<b:
        if MORTES.nome is None: MORTES.liga('placar')
        return MORTES(u,b,t)
    h=e('sozinho')+.05;z=sm((u-b)/(D-b));x=u-h;d=longe((0,0,-22));ac=1-np.array([rampa(u,h+.12+v*.011,h+.30+v*.011) for v in d]);er=1-rampa(u,h-.16,h);bt=max(0,1-abs(x)/.2)*(x>=0)   # um chefe so, uma pancada so, e a vila inteira apaga
    pc=pm(idle(t,spine=(26,0,0),head=(-10,0,0)),idle(t,spine=(-14,0,0),head=(-4,0,0)),er);ch,I_=chefao(pc,'bravo',(1.,-.4,-29),0,t,2.1,hand=(('R',tuple(mix((-.8,4.2,3.0),(-2.4,10.2,-.6),er))),),arma=('R',tuple(mix((0,.05,1),(-.1,1,-.35),er))));p,y,dd=sobe_cai(u,h+.24,h+9,idle(t),t);q,W=don_m(p,'surpreso' if x<.2 else 'dor',tuple(V(-.6,y,-4)+frente(178,3.8*dd)),178,t)
    eye=mix((-4.0,9.0,15),(0,21,26),z);return tela(J_(vila(ac),serra(),LUA,ch,q,poeirao((1,.2,-20),x,60,3,1.1,1.5,'#c3cee6',.6),anel((1,.2,-20),x,r=60,dur=1.4),neva(t,(0,8,-4),(34,26,34),150)),eye,mix((0,9.5,-24),(0,6.,-30),z),50,'vila_alta',luzes_vila(eye,ac,t,8,9)+[(-6,14,-12,1.1,.80,.62,20)],t=t,ext=60,cen=(0,6,-18),shake=.02+1.1*bt)
# ---- 8. panico
@unico
def _estante():
    m=M();c=srgb('#6a4634');r=np.random.default_rng(4)
    for i in range(12): box(m,(-11+2*i,7,-1.6),(1.94,15,.3),'x',srgb('#4a3630')*r.uniform(.8,1.15))
    for y in(1.0,4.7,8.4,12.1): box(m,(0,y,0),(17,.35,2.4),'x',c*1.2)
    for x in(-8.4,-2.8,2.8,8.4): box(m,(x,6.4,-.2),(.35,12.6,2.2),'x',c)
    for i in range(10): box(m,(-11+2.4*i,-.15,5),(2.3,.3,14),'x',srgb('#4a3028')*r.uniform(.8,1.2))
    return static(m)
VAGA=V(1.45,6.62,.25)
@unico
def _caixas(): return join(*[put(caixa(0.),(x,y+1.75,.15+.1*((k*7)%3)),((k*37)%9)-4,1.08) for k,(x,y) in enumerate((x,y) for y in(1.0,4.7,8.4) for x in(-7.1,-4.4,-1.45,1.45,4.4,7.1)) if not (x==1.45 and y==4.7)])
def parede_b(u,A0,A1,t,txt=False):
    """paredes de recados: cada um acende na sua hora, de A0 a A1"""
    r=np.random.default_rng(12);L=[]
    for i in range(33):
        l,c=divmod(i,3);x=-4.0+4.0*c+r.uniform(-.45,.45)+(1.2 if l%2 else -.5);y=1.2+1.72*l+r.uniform(-.12,.12);w,h=r.uniform(2.9,4.0),r.uniform(1.25,1.65);ord_=r.uniform();q=(bool(r.uniform()<.42) if txt is None else txt)
        if y>17: continue
        a=A0+(A1-A0)*ord_**.75;k=rampa(u,a,a+.10);p=max(0,1-abs(u-a-.08)/.12);L.append(put(balao(round(w,1),round(h,1),'?' if q else '',i,k*(1 if ord_>.0 else 1)),(x,y,.05*(i%4)+.8*p),2*math.sin(t*1.1+i),.94+.10*k+.10*p))
    return join(*L)
def s_panico(u,D,t):
    e=em_('panico');b1=e('teve')-.16;b2=e('gente',1)-.16;b3=e('e')-.10 if False else e('todo')-.26;b4=e('eles')-.12
    if u<b1:   # um recado, dez, cinquenta
        z=sm(u/b1);return tela(J_(slab((0,8,-1.),(60,60,.3),'#2a2026'),parede_b(u,.06,b1-.35,t),motes(t,30,(0,8,4),(12,14,6),3,'#ffb868',.05,.4)),mix((-2.4,5.2,9.5),(0,8.8,23),z),mix((-3.0,5.4,0),(0,8.8,0),z),46,'templo',[(3,14,11,.85,.62,.42,16)],t=t,ext=26,cen=(0,8,2),shake=.02)
    if u<b2:   # um jogador com a caixa na mao... e devolve
        z=sm((u-b1)/(b2-b1));d0=e('comprar')+.02;k=rampa(u,d0,d0+.42);so=rampa(u,d0+.50,d0+.72);tr=.05*math.sin(u*46)*(1-k);mv=(-.55,0,3.0);yw=22+138*k*0;po=vive('jovem',t,head=(8-10*k,14*k,0),spine=(2,20*k,0));c0=V(-.10+tr,5.4,5.25);c=mix(c0,VAGA,k)+V(0,.5*math.sin(math.pi*k),.4*math.sin(math.pi*k));yb=12*(1-k)
        H=[('R',alcanca('jovem',po,c+V(-1.12*(1-.3*k),-.5,.15),mv,yw)),('L',alcanca('jovem',po,c+V(1.12*(1-.3*k),-.5,.15),mv,yw))];rec=rampa(u,d0+.45,d0+.60)
        if rec>0: H=[(n,tuple(mix(p,(-1.0 if n=='R' else 1.0,6.0,1.7),rec))) for n,p in H]
        q,I_=morador('jovem',po,mixe(expr('medo',oy=-.10),expr('medo',oy=.02,ab=.18),k),mv,yw,t,hand=tuple(H),maos={'R':('segurar','aberta',rec),'L':('segurar','aberta',rec)},pulso={'R':((.25,.35,1),(1,0,.1)),'L':((-.25,.35,1),(-1,0,.1))})
        return tela(J_(_estante(),_caixas(),put(caixa(.75*(1-so),t),tuple(c),yb,1.08),q),mix((3.0,7.1,15.6),(2.4,7.0,13.6),z),mix((.1,6.2,2),(.5,6.2,1.6),z),45,'templo',[(4.5,10,9,1.5,1.12,.78,14),(-4,8,8,.5,.5,.62,11),(c[0],c[1],c[2]+1.2,.45*(1-so),.16*(1-so),.05,3)],t=t,ext=22,cen=(0,6,2),shake=.012)
    if u<b3:   # outro tenta fazer o tempo voltar
        x=u-b2;z=sm(x/(b3-b2));f=rampa(u,b2+.15,e('voltar')+.05);so=rampa(u,e('save')+.05,e('save')+.16);g=-6-42*f+2.4*math.sin(u*34)*f*(1-so);gm=g if so<=0 else g+(360+48)*livre((u-e('save')-.05)/.55);C=V(1.55,6.6,.75);rr=3.5;tip=C+rr*.60*V(math.sin(math.radians(g)),math.cos(math.radians(g)),0)+V(0,0,.55);mv=(-1.75-.35*so,0,2.4);yw=66;po=idle(t,spine=(10-22*so,0,4),head=(-6-8*so,-6,0),thighL=(-20,0,6),shinL=(16,0,0),thighR=(16,0,-6),shinR=(10,0,0))
        H=[(n,tuple(mix(alcanca('moca',po,tip+V(0,d,0),mv,yw),(-1.5 if n=='R' else 1.5,7.0,1.4),so))) for n,d in(('R',.25),('L',-.35))]
        q,I_=morador('moca',po,mixe(expr('bravo',ab=.15),expr('surpreso',ab=.3),so),mv,yw,t,hand=tuple(H),maos={'R':('punho','aberta',so),'L':('punho','aberta',so)})
        return tela(J_(parede_templo(),put(join(relogio(rr),ponteiros(gm/12+128,gm,rr)),tuple(C)),q,poeirao((-1.7,.1,2.),u-e('save')-.05,12,3,.12,.5,'#8a7060',.3)),mix((-1.0,7.4,18.2),(-.4,7.2,16.2),z),mix((.1,6.0,0),(.1,6.3,0),z),45,'templo',[(-4,11,10,1.45,1.08,.76,15),(5,9,7,.55,.5,.55,11)],t=t,ext=24,cen=(0,6,1),shake=.012+.10*max(0,1-abs(u-e('save')-.1)/.15))
    x=u-b3;z=sm(x/(D-b3));fr=rampa(u,b4,b4+.4)   # todos com a mesma pergunta, e ele no meio
    q,W=don_m(idle(t,head=(-10*(1-fr)+6*fr,-24*(1-fr)*math.sin(x*1.9),0),spine=(3*fr,0,0)),mixe(expr('surpreso',oy=.12),expr('medo',oy=-.03,pal=.10),fr),(0,-1.0,4.6),0,t,hand=(('L',tuple(mix((1.5,4.1,1.1),(.55,5.2,1.6),fr))),),maos={'L':'aberta'},pulso={'L':((-.8,.5,.2),(0,.1,-1),fr)} if fr>.02 else None)
    g=rampa(u,e('eles')-.05,e('eles')+.12);p_=max(0,1-abs(u-e('eles')-.06)/.16)
    return tela(J_(slab((0,8,-1.),(60,60,.3),'#2a2026'),slab((0,-1.2,6),(60,.3,30),'#3a2a28'),parede_b(u,b3-.3,b3+1.0,t,True),put(balao(6.6,2.0,'ELES VÃO MORRER?',2,g),(0,12.5,2.6+1.0*p_),0,.86+.12*g) if g>.02 else None,q),mix((1.2,7.6,21.5),(0,8.2,18.4),z),mix((0,8.0,0),(0,8.3,0),z),46,'templo',[(3.5,11,14,1.15,.86,.60,15)],t=t,ext=26,cen=(0,7,3),shake=.012)
# ---- 9. cada erro tem um rosto
@unico
def lamina_g():
    """lamina comprida deitada no eixo x, frente para +z: o fio embaixo, polido"""
    m=M();n=22;X=np.linspace(-15,15,n+1);cv=lambda x:.012*(x+2)**2-.2;a,b,c=srgb('#8f9bb8'),srgb('#5c6684'),srgb('#a4b2d6')
    for i in range(n):
        x,y=X[i],X[i+1];P=lambda q,h,z:V(q,cv(q)+h,z);m.quad(P(x,-1.55,.0),P(y,-1.55,.0),P(y,1.9,.12),P(x,1.9,.12),a*(1+.10*math.sin(i*1.7)),'x');m.quad(P(x,-2.3,-.10),P(y,-2.3,-.10),P(y,-1.55,0),P(x,-1.55,0),c,'x');m.quad(P(x,1.9,.12),P(y,1.9,.12),P(y,2.25,-.12),P(x,2.25,-.12),b*.8,'x')
    return static(m)
def reflexo(nome,face,t,x,s=.80,k=1.):
    """so a cabeca e os ombros de alguem, achatados na lamina, de lado trocado como em espelho"""
    q,_=morador(nome,vive(nome,t,spine=(5,0,0),head=(5+3*math.sin(t*1.3),0,3)),face,(0,0,0),0,t,1/povo.TIPOS[nome]['alt']);i=q[0][...,1].min(1)>5.75;T=q[0][i]*[-1,1,1];T=T[:,::-1]-V(0,7.75,0);q=tint((T*s,q[1][i],q[2][i]),'#9fb0d8',.34);f=chapa(q,.16);T=f[0]+V(x,.012*(x+2)**2-.30-2.6*(1-k),0);T[...,1]=np.maximum(T[...,1],.012*(x+2)**2-1.72);return T,q[1]*(.35+.65*k),np.maximum(q[2],.20*k)
def golpe_lamina(): return lamina_g()
def _espada_chefe(I_,s,d,l=1.):
    c=I_['g'](palma(I_['W'],'R',.12)[0]);d=V(*d)/np.linalg.norm(V(*d));q=_katana();return (q[0]*s*l@(align(V(0,1.,0),d)@rot('y',90)).T+c,q[1],q[2])
@unico
def _katana(): m=M();box(m,(0,-.6,0),(.30,2.0,.34),'x',srgb('#1c1a26'));lathe(m,[(.40,.55),(.55,.55)],'x',srgb('#20202c'),seg=8);[box(m,(.0,1.2+1.1*i,.006*i*i),(.12,1.16,.66-.03*i),'x',srgb('#6a78a0'),rot('x',.8*i)) for i in range(7)];return static(m)
def s_rosto(u,D,t):
    e=em_('rosto');b1=e('antes')-.14;b2=e('agora')-.16;b3=e('você',1)-.14;b4=e('nem')-.14;FU=[chao_neve('#7485ae'),serra(-150,11,5)]
    if u<b1:   # corre para o chefe, que e so uma silhueta contra a lua
        z=u/b1;zz=mix([12.],[-3.],z)[0];er=rampa(u,.5,b1);pc=idle(t,spine=(-6*er,0,0));ch,I_=chefao(pc,'bravo',(1.,-.6,-34),-6,t,2.3,hand=(('R',tuple(mix((-2.2,4.2,1.2),(-2.0,10.2,.2),er))),));sw=_espada_chefe(I_,2.3,mix((-.5,-.4,.6),(-.35,1,.1),er));ch=tint(ch,'#0c0f1c',.93);sw=tint(sw,'#1b2238',.7);I2=I_['W'];q,W=don_m(corre(u*14.,.95),'determinado',(-1.2,0,zz),178,t,wind=1.3)
        return tela(J_(*FU,moon((1,34,-150),24,1.8),ch,sw,q,neva(t,(0,7,zz),(30,22,26),130),*[burst((-1.2+.5*(-1)**i,.2,zz+1.2+i*1.6),.12+.18*i,8,'#dfe8fb',i,5,.12,.7) for i in range(3)]),(3.4,3.4,zz+15.5-2*z),(0,8.2-.6*z,zz-8),50,'vila',[(4,9,zz+8,1.2,1.0,.85,13)],t=t,ext=40,cen=(0,5,zz-10),shake=.05+.05*abs(math.sin(u*14)))
    if u<b2:   # antes: morrer era so esperar um pouco
        x=u-b1;z=sm(x/(b2-b1));f0=e('morrer');f1=e('tempo');g=360*livre((u-b1)/(b2-b1))*1.6;om=rampa(u,f1-.10,f1+.10)*(1-rampa(u,f1+.40,f1+.6));bo=math.sin(u*9)
        q,W=don_m(idle(t,head=(-6+4*bo*(1-om),-20+24*om,6*om),spine=(-5,0,0),thighR=(-6,0,-4)),mixe(expr('ironico',pal=.34,ox=.12),expr('confiante',sorr=.5),om),(-1.7,0,1.6),16,t,wind=.3,hand=(('R',tuple(mix((.42,5.0,1.15),(-2.5,5.5,1.0),om))),('L',tuple(mix((-.42,5.25,1.0),(2.5,5.5,1.0),om)))),maos=('punho','aberta',om),pulso={'R':((-1,.2,.3),(0,1,.2),om),'L':((1,.2,.3),(0,1,.2),om)} if om>.02 else None)
        return tela(J_(*FU,LUA,put(join(relogio(4.6),ponteiros(g/12+40,g,4.6)),(2.0,4.9,-2.2),0,1.,rot('z',-9)@rot('x',-8)),q,neva(t),put(pinheiro_jp(14,1),(-9,-.3,-13)),put(pinheiro_jp(12,2),(11,-.3,-15))),mix((-1.6,6.6,19.5),(-.8,6.9,17.4),z),(.1,6.2,0),45,'vila',[(-3,10,12,1.45,1.2,.98,14)],t=t,ext=26,cen=(0,5,0),shake=.012)
    if u<b3:   # agora: a lamina vem, o tempo quase para, e nela estao os tres
        x=u-b2;z=x/(b3-b2);W3=[(e('cada')-.22,'escultor',-2.55),(e('erro')-.10,'vendedor',.0),(e('rosto')-.02,'velhinha',2.5)];h=14.6-1.75*livre(x/.35)-.50*z;R=rot('z',-5+2.5*z)
        lam=join(golpe_lamina(),*[reflexo(n,'triste',t+i,xx,.86,rampa(u,a,a+.24)) for i,(a,n,xx) in enumerate(W3) if u>a]);q,W=don_m(idle(t*.25,head=(-15,0,0),spine=(-10,0,0)),mixe(expr('determinado',oy=.10),expr('surpreso',oy=.13,ab=.12,pal=0),rampa(u,b2+.15,b2+.5)),(0,0,0),0,t*.3,wind=1.0,hand=(('R',(-1.9,5.2,1.8)),('L',(1.9,5.2,1.8))),maos='aberta')
        br=[brilhinho(R@V(xx,-1.6,.4)+V(0,h,4.2),max(0,1-abs(u-a-.06)/.16),(0,9,20),1.1,'#ffffff',30) for a,n,xx in W3];return tela(J_(*FU,LUA,put(lam,(0,h,4.),0,1.,R),q,neva(t*.18,(0,8,2),(22,20,16),110),*br),mix((.5,7.6,21.6),(-.2,7.8,20.0),z),(0,9.4,2),45,'vila',[(0,13,12,1.3,1.15,1.0,15),(0,5,8,.8,.62,.5,9)],t=t,ext=24,cen=(0,8,2),shake=.02)
    if u<b4:   # pula para tras: a espada crava onde ele estava
        x=u-b3;z=sm(x/(b4-b3));h=b3+.30;k=rampa(u,b3+.02,h+.10);ju=math.sin(math.pi*min(1,max(0,(u-b3-.02)/(h+.08-b3))));y=u-h;an=mix([-62.],[8.],min(1,max(0,x/.30))**2)[0];cu=rampa(u,h+.35,h+.75);ps=pm(idle(t,spine=(14,0,0),thighL=(-34,0,12),shinL=(40,0,0),thighR=(-6,0,-12),shinR=(22,0,0),bob=-.55),dict(idle(t),spine=(24,0,0),thighL=(-80,0,8),shinL=(70,0,0),thighR=(-60,0,-8),shinR=(80,0,0)),ju)
        q,W=don_m(ps,'determinado' if y>.2 else 'surpreso',(1.7-3.6*k,2.6*ju,0),62,t,wind=.8,hand=(('R',(-1.2,4.6,2.2)),('L',(1.5,5.4,2.0))),maos='aberta');kt=_katana();aa=math.radians(an);R_=align(V(0,1.,0),V(-math.cos(aa),-math.sin(aa),0))@rot('y',90);sw=tint((kt[0]*2.6@R_.T+V(24.4,3.6-.25*max(0,min(1,y*6)),-.5),kt[1],kt[2]),'#28324e',.25)
        return tela(J_(*FU,LUA,sw,q,poeirao((3.2,.1,-.4),y,44,3,.36,1.1,'#c3cee6',.45),neve_pula((3.2,.3,-.4),y,1.4),neva(t),put(pinheiro_jp(14,1),(-9,-.3,-13)),put(pinheiro_jp(12,2),(8,-.3,-17))),mix((-1.2,5.2,18.5),(-1.6,5.8,16.6),z),mix((.8,5.4,0),(-.4,5.8,0),z),46,'vila',[(-4,10,12,1.4,1.15,.95,14)],t=t,ext=24,cen=(0,4,0),shake=.015+.75*max(0,1-abs(y-.02)/.15)*(y>-.03))
    x=u-b4;z=sm(x/(D-b4));vr=rampa(u,b4+.10,b4+.55)-.55*rampa(u,D-.62,D-.25)   # olha para tras: a vila acesa
    q,W=don_m(idle(t,head=(2+3*vr,-52*vr,0),spine=(4,-14*vr,0)),mixe(expr('determinado'),expr('triste',pal=.22,ox=-.10),vr),(1.3,0,3.),-6,t,wind=.5);eye=mix((2.6,7.4,19.5),(1.6,7.7,17.4),z);return tela(J_(vila(1.),serra(),LUA,q,neva(t,(0,8,0),(30,22,24),120)),eye,mix((-.4,6.9,0),(-.2,7.1,0),z),45,'vila',luzes_vila((0,0,2),1.,t,5)+[(5,11,14,1.35,1.10,.88,14)],t=t,ext=30,cen=(0,4,-2),shake=.012)
# ---- 10. a fresta e o cha
BU=V(-3.0,0,-1.3),V(.05,0,-3.9),V(3.0,0,-1.3)
def roda_cha(t,xs,ol,ac_,face=None):
    """os tres tomando cha em volta da mesinha. xs: tosse de cada um; ol 0..1: viram para nos; ac_: acenam"""
    L=[salao_budas(),velas_t(t),mesa_cha(),vapor_cha((1.5,2.95,.0),t)];vv=(t*7)
    for i,(n,o,yw,al) in enumerate((('escultor',BU[0],44,-34),('vendedor',BU[1],0,0),('velhinha',BU[2],-44,34))):
        w=ac_*max(0,min(1,1.2-.12*i));m_='R' if i!=2 else 'L';sx=-1 if m_=='R' else 1;ps=seiza(t+i,spine=(8 if i==0 else 4,al*.22*ol,0),head=(5-6*ol,al*.62*ol,0),**({'armL':(4,0,2)} if i==0 else {}));C0=(sx*.72,4.7,1.95);H={m_:tuple(mix(C0,(sx*(2.4 if i!=1 else 2.05),(6.7 if i!=1 else 8.9)+.12*math.sin(vv+i),1.3 if i==1 else -.1),w))}
        k=dict(hand=tuple(H.items()),maos={m_:('segurar','aberta',w)},pulso={m_:((.35*math.sin(vv+i)*w,1,.15),(-sx*(1-w),0,.2+w),1)});q,I_=(escultor(t,xs[i],tuple(o),yw,1.,ps,face or mixe(expr('sereno',pal=.3),expr('feliz',ab=.0),ol),fum=.42,**k) if i==0 else sentado(n,ps,mixe(expr('sereno',pal=.3),expr('feliz',ab=.10*(i==1)),ol),tuple(o),yw,t+i,xs[i],1.,fum=.42,mao_='L' if i!=2 else 'R',**k));L.append(q)
        L.append(put(copo(),tuple(o+rot('y',yw)@V(-sx*.95,2.25,2.15)*V(1,1,1))) if w>.3 else put(copo(),tuple(I_['g'](palma(I_['W'],m_,.42,.18)[0]))));L.append(vapor_cha(tuple(o+rot('y',yw)@V(0,3.4,2.2)),t,i) if w<.3 else None)
    return J_(*L)
def s_fresta(u,D,t):
    e=em_('fresta-cha');b1=e('gente')-.16;b2=e('sabe')-.20;b3=e('nenhuma')-.06;HM=dict(maos={'R':'segurar','L':'segurar'},pulso={'R':((.5,-.2,.6),(.6,0,-.8)),'L':((-.5,-.2,.6),(-.6,0,-.8))})
    FO=[templo_fora(0,.95,1.,t),patio(),neva(t,(0,9,14),(34,24,22),130)];LZ=[luz_l(p-V(0,1.6,0),1.,t,i,9,.9) for i,p in enumerate(LT)]
    if u<b1:   # de costas para a porta, chapeu no peito, sem coragem
        z=sm(u/b1);en=max(0,1-abs(u-.95)/.22);po=idle(t,head=(9-3*en,10*math.sin(u*2.1),0),spine=(7-9*en,0,0),bob=.10*en-.08);q,W=don_m(po,mixe(expr('triste',oy=-.08,pal=.18),expr('medo',ox=.10),rampa(u,1.0,1.4)),(0,1.24,4.2),4,t,sem=('hat',),hand=(('R',(-.95,4.75,1.75)),('L',(.95,4.75,1.75))),**HM)
        return tela(J_(*FO,q,no_peito(W)),mix((1.6,7.6,21.5),(.6,8.2,18.4),z),mix((0,6.8,3),(0,7.4,3),z),45,'vila',LZ+[(3,11,15,1.1,.88,.68,13)],t=t,ext=26,cen=(0,6,3))
    if u<b2:   # vira para a porta e levanta a mao, tremendo
        x=u-b1;z=sm(x/(b2-b1));vi=rampa(u,b1-.1,b1+.45);ma=rampa(u,b1+.55,b1+1.0);q,W=don_m(idle(t,head=(2,-6,0),spine=(4,0,0)),mixe(expr('medo'),expr('medo',oy=-.05,pal=.12),ma),(.9,1.24,3.2),4-134*vi,t,sem=('hat',),hand=(('R',tuple(mix((-.95,4.75,1.75),(-1.0+.03*math.sin(u*40),5.9,2.25),ma))),('L',(.95,4.75,1.6))),maos={'R':('segurar','aberta',ma),'L':'segurar'},pulso={'R':((0,1,.35),(0,-.35,1),ma),'L':((-.5,-.2,.6),(-.6,0,-.8))} if ma>.02 else {'L':((-.5,-.2,.6),(-.6,0,-.8))})
        return tela(J_(*FO,q,no_peito(W,'L')),mix((-10.4,7.6,3.9),(-8.6,7.9,3.7),z),mix((.4,7.0,2.3),(.4,7.4,2.2),z),46,'vila',LZ+[(-5,9,3.6,.95,.74,.55,11)],t=t,ext=26,cen=(0,6,3))
    if u<b3:   # por dentro: uma fresta, e a cara dele nela
        x=u-b2;z=sm(x/(b3-b2));ab=.21*rampa(u,b2+.12,b2+.8)+.02*math.sin(u*31)*(u>b2+.1)*(1-rampa(u,b2+.8,b2+.9));q,W=don_m(idle(t,head=(4,0,-7),spine=(9,0,0)),expr('medo',ab=.05),(-.25,.0,-2.9),0,t,sem=('hat',),hand=('R',(-1.5,6.9,1.75)),maos={'R':'solta'})
        return tela(J_(porta_dentro(ab),la_fora((-34,-1.2,0)),q),mix((1.0,6.6,14.5),(.3,7.0,10.2),z),mix((0,6.5,0),(-.1,7.1,0),z),42,'templo',[(.2,6.6,2.6,1.3*rampa(ab,.03,.14),.86*rampa(ab,.03,.14),.42*rampa(ab,.03,.14),6),(-5,9,8,.45,.32,.24,12),(0,10,-6,.4,.55,.95,9)],t=t,ext=22,cen=(0,6,0),shake=.012)
    x=u-b3;z=sm(x/(D-b3));ol=rampa(u,b3+.98,b3+1.25);ac=rampa(u,b3+1.22,b3+1.5)   # os tres, com o cha: tossem, olham, acenam
    return tela(roda_cha(t,[u-b3-.02,u-b3-.16,u-b3-.32],ol,ac),mix((0,6.4,19.4),(0,6.0,17.4),z),mix((0,3.7,-1.5),(0,3.75,-1.5),z),51.5,'templo',luzes_t(t,1.)+[(0,8,8,1.25,.90,.60,13),(0,4.6,0,.55,.34,.16,6)],t=t,ext=24,cen=(0,3,-2))
def no_peito(W,mao=None):
    """o chapeu dele seguro contra o peito, com a copa para a frente"""
    q=chapeu();a=palma(W,'R',.15,.1)[0] if mao!='L' else None;b=palma(W,'L',.15,.1)[0];R,c=W['spine'];p=(a+b)/2 if a is not None else b+R@V(-.95,0,0);Rr=R@rot('x',78);return (q[0]*.92@Rr.T+p+R@V(0,-.55,.15),q[1],q[2])
def s_fresta_cha(u,D,t): return s_fresta(u,D,t)
# ---- 11. o que ela faz: trava a historia, acaba com a sorte
@unico
def _ralo():
    m=M();ma=srgb(MAD);r=np.random.default_rng(3);box(m,(0,-.7,2),(34,.2,30),'x',ma*.25)
    for i in range(17):
        for k in range(4): box(m,(-16+2*i,-.15,-10+7*k+3*(i%2)),(1.94,.3,6.9),'x',ma*r.uniform(.95,1.35))
    box(m,(1.6,.02,1.6),(3.3,.10,3.3),'x',srgb('#0c0a10'));[box(m,(1.6+s*1.75,.10,1.6),(.32,.34,3.8),'x',srgb('#4a4c5a')) for s in(-1,1)];[box(m,(1.6,.10,1.6+s*1.75),(3.8,.34,.32),'x',srgb('#4a4c5a')) for s in(-1,1)];[box(m,(.75+.85*i,.13,1.6),(.16,.18,3.3),'x',srgb('#5c5f70')) for i in range(3)];return static(m)
@unico
def _parede_f(): m=M();r=np.random.default_rng(5);[box(m,(-15+2*i,7,-9),(1.94,16,.3),'x',srgb('#4e3a32')*r.uniform(.8,1.15)) for i in range(16)];return static(m)
@unico
def _papel(w,h): m=M();c=srgb('#d8c79c');[m.quad(V(-w/2,-(i+1)*h/9,0),V(w/2,-(i+1)*h/9,0),V(w/2,-i*h/9,0),V(-w/2,-i*h/9,0),c*(1-.035*(i%2)),'x') for i in range(9)];[box(m,(s*(w/2-.22),-h/2,.02),(.10,h,.02),'x',srgb('#8f3a2c')) for s in(-1,1)];return static(m)
def rolo(o,ab,t,trava=0.,w=6.4,h=9.6):
    """pergaminho de parede que desce contando a historia dos tres e emperra. ab: quanto ja abriu"""
    H_=max(.3,h*ab);p=_papel(w,h);T=p[0]+0;i=T[...,1].min(1)>-H_-.4;T=T[i].copy();T[...,1]=np.maximum(T[...,1],-H_);L=[(T,p[1][i],p[2][i])];g=M()
    for y,r_ in((0,.26),(-H_,.24+.42*(1-ab))): lathe(g,[(-w/2-.5,.16),(-w/2-.3,r_*.8),(-w/2,r_),(w/2,r_),(w/2+.3,r_*.8),(w/2+.5,.16)],'x',srgb('#6a3a2a') if y==0 else srgb('#c9b484'),(0,y,.12),rot('z',90),seg=9)
    L.append(static(g))
    for n,x,y,s in(('escultor',-1.75,-4.0,.31),('vendedor',.1,-4.15,.31),('velhinha',1.85,-4.05,.36)):
        q,_=morador(n,vive(n,1.7),'sereno',(0,0,0),0,1.2,s);q=tint(q,'#4a2c20',.30);f=chapa(q,.05);T=f[0]+V(x,y,0);k=T[...,1].min(1)>-H_+.1
        if k.any(): L.append((T[k],f[1][k],f[2][k]*0))
    R=rot('z',trava);return put(join(*L),o,0,1.,R)
PLA=[('30%',-1.6,14.3),('20%',1.5,13.4),('10%',-1.6,11.7),('3%',1.45,10.6)]
def s_sorte(u,D,t):
    e=em_('sorte');b1=e('acaba')-.16;b2=e('chance')-.16;b3=e('mas')-.16;b4=e('nunca')-.14
    if u<b1:   # a historia deles desce... e emperra
        h=e('trava')+.10;ab=.12+.52*min(1,u/h)**1.2 if u<h else .64+.02*math.sin((u-h)*26)*math.exp(-(u-h)*5);tr=2.6*math.sin((u-h)*22)*math.exp(-(u-h)*4.5) if u>h else 0;z=sm(u/b1);ca=min(1,max(0,(u-h-.10)/.14))
        L=[parede_templo(),rolo((0,13.2,.6),ab,t,tr)]
        if ca>0: L+=[cadeado((0,mix([13.],[6.4],ca**2)[0]+.25*abs(math.sin((u-h-.24)*15))*math.exp(-max(0,u-h-.24)*8)*(ca>=1),1.6),0,1.55),poeirao((0,6.6,1.6),u-h-.24,14,3,.16,.6,'#8a7060',.3)]
        return tela(J_(*L),mix((-1.6,8.4,20.),(-.4,8.8,17.4),z),mix((0,9.4,0),(0,9.3,0),z),45,'templo',[(-3,12,9,1.35,1.02,.72,14),(5,6,8,.5,.45,.5,10)],t=t,ext=24,cen=(0,8,1),shake=.012+.35*max(0,1-abs(u-h-.25)/.14)+.15*max(0,1-abs(u-h)/.12))
    if u<b2:   # a moeda da sorte escapa da mao, rola e cai no ralo
        x=u-b1;z=sm(x/(b2-b1));f=e('sorte',fim=True)-.10;t0=b1+.22;P=rota([(t0,(-1.5,4.0,-1.9)),(t0+.26,(-1.5,.72,-1.2)),(t0+.42,(-1.35,1.5,-.9)),(t0+.58,(-1.1,.72,-.6)),(f-.28,(1.0,.72,1.0)),(f,(1.18,.86,1.5))],u) if u<f else V(1.18,.86-26*(u-f)**2,1.5)
        gi=(u-t0)*560;Rm=rot('y',38)@rot('x',gi*.9)@rot('z',90) if u<f-.28 else rot('y',38+260*(u-f+.28))@rot('x',gi)@rot('z',90-50*rampa(u,f-.28,f))
        me=rampa(u,t0+.2,t0+.75);p0=agachado(t,1.,head=(-8+4*me,14+10*me,0),spine=(20+8*me,0,0));mvv=(-2.0,0,-4.4);q,W=don_m(p0,mixe(expr('surpreso',oy=-.12),expr('medo',oy=-.12,ox=.08,ab=.25),me),mvv,16,t,hand=(('R',alcanca(None,p0,mix((-1.9,4.4,-1.7),(-.2,2.3,-.5),me),mvv,16)),),maos={'R':('pinca','aberta',rampa(u,t0-.02,t0+.1))});L=[_ralo(),_parede_f(),q]
        if P[1]>-.35: L+=[put(moeda(.72),tuple(P),0,1.,Rm),brilhinho(P+V(.3,.5,.5),max(0,math.sin(u*13))*.6,V(0,5,15),.7,'#ffe6a0',40*u)]
        L.append(brilhinho(V(1.6,.6,2.),max(0,1-abs(u-f-.13)/.12),V(0,5,15),1.1,'#ffd98a',10));return tela(J_(*L),mix((2.4,5.2,16.2),(2.0,4.8,13.4),z),mix((-.5,3.6,-1.6),(.1,3.0,-.6),z),44,'templo',[(-3,9,7,1.35,1.0,.68,13),(P[0]+.4,max(.6,P[1])+1,P[2]+1.6,.40,.27,.10,3)],t=t,ext=22,cen=(0,2,0),shake=.012)
    if u<b3:   # as plaquinhas viram para baixo, uma depois da outra, ate 3%
        x=u-b2;z=sm(x/(b3-b2));T_=[e('trinta')+.02,e('cento')+.0,e('uns')-.02,e('três')-.02];L=[parede_templo()]
        for i,(tx,px,py) in enumerate(PLA):
            y_=u-b2-.10-.22*i;py+=7*(1-livre(max(0,y_)/.30))+(.35*math.sin(y_*17)*math.exp(-y_*4) if y_>.30 else 0);a=T_[i];k=min(1,max(0,(u-a+.10)/.24));vi=180*(1-livre(k))+(14*math.sin((u-a-.14)*20)*math.exp(-(u-a-.14)*6) if u>a+.14 else 0);nx=T_[i+1] if i<3 else 99;ap=rampa(u,nx,nx+.2);g=.80+.24*max(0,1-abs(u-a-.14)/.16)*(u>a)+(.16 if i==3 and u>a else 0);pl=placa(tx if vi<90 else '','#8f1d1a' if i==3 else '#2a1410',vi);pl=(pl[0]*g,pl[1]*(1-.62*ap),pl[2]);L+=[put(pl,(px,py,1.0)),slab((px-.9,py+1.6,.9),(.08,1.8,.08),'#a8342a'),slab((px+.9,py+1.6,.9),(.08,1.8,.08),'#a8342a')]
        ds=rampa(u,T_[3],T_[3]+.25);lv=max([0]+[1-i*.33 for i,a in enumerate(T_) if u<a]);q,W=don_m(idle(t,head=(-20+17*ds,6*math.sin(t*1.4)*(1-ds),0),spine=(-6+7*ds,0,0)),mixe(expr('curioso',oy=.12),expr('triste',oy=.02,pal=.18),ds),(-.1,-2.0,4.2),0,t,hand=(('R',tuple(mix((-.8,5.6,1.9),(-1.4,4.0,.9),ds))),('L',tuple(mix((.8,5.6,1.9),(1.4,4.0,.9),ds)))),maos=('dois','solta',ds))
        p3=max(0,1-abs(u-T_[3]-.12)/.15);return tela(J_(*L,q),mix((-1.0,8.0,23.4),(.2,8.4,21.2),z),mix((0,7.9,0),(0,8.1,0),z),47,'templo',[(-3.5,13,12,1.45,1.10,.78,16),(4,6,10,.45,.42,.45,10)],t=t,ext=26,cen=(0,8,2),shake=.012+.30*p3)
    x=u-b3;z=sm(x/(D-b3));nu=rampa(u,b4-.02,b4+.35);nao=rampa(u,b3+.12,b3+.36)*(1-nu)   # "matar, nao mata": quem responde e ela
    dd=math.sin((u-b3)*13)*nao;q,I_=sentado('velhinha',seiza(t,head=(2,14+7*dd,3*dd),spine=(5,4,0)),mixe(expr('sereno'),expr('feliz',ab=.05,sorr=.6),max(nao,.4)),(-2.05,0,-.4),20,t,-9,1.12,mao_=None,hand=(('R',tuple(mix((-.85,4.7,1.9),(-1.05+.55*dd,6.5,2.0),nao))),('L',(.75,4.55,1.9))),maos={'R':('segurar','um',nao),'L':'segurar'},pulso={'R':((.45*dd,1,.12),(0,0,1),nao)} if nao>.02 else None)
    q2,W=don_m(seiza(t+1,head=(4+9*nu,-26+22*nu,-3),spine=(7+5*nu,0,0)),mixe(expr('curioso',ox=-.12),expr('triste',pal=.26,oy=-.10,sorr=.25),nu),(2.15,0,-.2),-16,t,wind=.05,hand=(('R',(-.62,4.5,1.95)),('L',(.62,4.5,1.95))),maos='segurar');cp=(palma(W,'R',.40,.16)[0]+palma(W,'L',.40,.16)[0])/2
    return tela(J_(salao_budas(),velas_t(t),q,q2,put(copo(),tuple(cp),0,1.15),vapor_cha(cp+V(0,.4,0),t),put(copo('#8f7a6a'),tuple(I_['g'](palma(I_['W'],'L',.45,.2)[0])),0,1.05)),mix((-1.8,5.6,16.8),(1.0,5.2,14.6),z),mix((-.7,3.9,0),(.55,3.9,0),z),45,'templo',luzes_t(t,1.)+[(0,8,9,1.15,.84,.58,13)],t=t,ext=24,cen=(0,3,0),shake=.012)
# ---- 12. o pedido
def s_pedido(u,D,t):
    e=em_('pedido');b1=e('pedir')-.22;b2=e('adoeceu')-.42;VB=(-2.1,0,4.2);SA=[porta_dentro(1.),la_fora(),neva(t,(0,7,-16),(30,20,24),120)];LZ=[(0,9,-5,.45,.62,1.2,14),(-4.5,7,11,1.25,.80,.42,13)]
    if u<b1:   # ele entra devagar, ajoelha, e o rosto foge
        z=sm(u/b1);a0=e('ir')+.05;k=rampa(u,.1,e('difícil')+.3);kn=rampa(u,a0-.05,a0+.65);fo=rampa(u,e('olhar')-.05,e('olhar')+.35);pw=pm(idle(t),walk(u*6.0,.6),(1-rampa(u,e('difícil')+.1,e('difícil')+.4))*rampa(u,0,.2));po=pm(pw,seiza(t),kn);po['head']=tuple(np.array(po.get('head',(0,0,0)))*.4+np.array((10+8*fo,-8+46*fo,0)));po['spine']=(6+8*fo,0,0)
        q,W=don_m(po,mixe(expr('serio',oy=-.06),expr('triste',pal=.30,oy=-.12,ox=.08),max(.3*k,fo)),tuple(mix((2.6,0,-3.6),(2.1,0,3.4),k)),mix([-22.],[-52.],kn)[0],t,wind=.15,sem=('hat',) if False else ())
        v,I_=sentado('velhinha',seiza(t,head=(2-6*(1-kn),26-10*kn,0),spine=(8,0,0)),expr('sereno',pal=.15),VB,38,t,u-1.05,1.15,fum=.6,hand=(('R',(-.55,4.4,1.8)),('L',(.55,4.4,1.8))),maos={'R':'solta','L':'solta'});return tela(J_(*SA,q,v),mix((-1.0,7.2,21.5),(.2,5.4,18.),z),mix((.4,5.6,0),(0,4.1,2.5),z),46,'templo',LZ,t=t,ext=26,cen=(0,4,2),shake=.012)
    HP=V(.10,2.55,6.1)
    if u<b2:   # o vidrinho vazio estendido; ela poe a mao por cima da dele
        x=u-b1;z=sm(x/(b2-b1));es=rampa(u,b1+.02,b1+.45);co=rampa(u,e('amostra')+.10,e('amostra')+.60);tr=.05*math.sin(u*33)*es*(1-co);mv=(2.1,0,3.4);po=seiza(t,spine=(11,0,0),head=(7,34-8*co,-4));hd=HP+V(.55+tr,0,-.15);q,W=don_m(po,mixe(expr('triste',pal=.34,oy=-.13,ox=.10),expr('triste',pal=.62,oy=-.12),co),mv,-52,t,wind=.05,hand=('R',tuple(mix((-.9,4.3,1.4),alcanca(None,po,hd,mv,-52),es))),maos={'R':'segurar'},pulso={'R':((-.1,.35,1),(.2,1,-.1))});vp=palma(W,'R',.42,.12)[0]
        pv=seiza(t,head=(9,12,3),spine=(12+4*co,0,0));vh=vp+V(-.30,.05-.10*co,.42)+V(-.9*(1-co),.25*(1-co),.3*(1-co));v,I_=sentado('velhinha',pv,mixe(expr('sereno',pal=.18,oy=-.08),expr('feliz',ab=0,sorr=.7,pal=.2),co),VB,38,t,-9,1.15,mao_=None,hand=(('L',tuple(mix((.55,4.4,1.8),alcanca('velhinha',pv,vh,VB,38,1.15),rampa(u,e('amostra')-.15,e('amostra')+.5)))),('R',(-.55,4.4,1.8))),maos={'L':'aberta','R':'solta'},pulso={'L':((.95,.10,-.15),(.1,-.45,-1.),1)})
        return tela(J_(*SA,q,v,put(vidrinho(0.),tuple(vp+V(.10,.46,-.02)),0,.92,rot('z',-8)),brilhinho(vp+V(.2,.8,.4),max(0,1-abs(u-b1-.5)/.2),V(0,5,17),.5,'#e6f2ff',20)),mix((.3,5.2,18.0),(.0,4.7,15.6),z),mix((.10,4.4,3.4),(.05,4.05,3.8),z),44,'templo',LZ+[(vp[0],vp[1]+1,vp[2]+2,.35,.28,.22,4)],t=t,ext=24,cen=(0,4,3),shake=.012)
    x=u-b2;z=sm(x/(D-b2));q,W=don_m(idle(t,head=(17-4*z,-6,3),spine=(8,0,0)),mixe(expr('triste',oy=-.14,pal=.26),expr('triste',oy=-.12,pal=.52),rampa(u,e('causa')-.2,e('causa')+.3)),(0,-1.2,4.6),0,t,hand=(('R',(-.55,5.05,2.5)),('L',(.62,4.85,2.35))),maos={'R':'segurar','L':'aberta'},pulso={'R':((.5,.2,1),(.7,.4,-.2)),'L':((-.7,.1,.6),(0,1,-.2))});vp=(palma(W,'R',.40,.12)[0]+palma(W,'L',.35,.12)[0])/2+V(0,.48,.34);g=.45+.55*max(0,math.sin((u-e('adoeceu'))*5.4))**2   # volta fechado, com o brilho escuro
    return tela(J_(*SA,q,put(vidrinho(1.,g),tuple(vp),20*math.sin(t*.7),1.25)),mix((1.2,5.6,16.4),(.3,6.0,13.0),z),mix((0,5.6,3),(0,5.5,3.6),z),42,'templo',[(0,9,-5,.45,.62,1.2,14),(-4.5,8,13,.85,.60,.40,13),(vp[0],vp[1]+.2,vp[2]+1.5,.60*g,.10*g,.20*g,4.2)],t=t,ext=24,cen=(0,4,3),shake=.012)
# ---- 13. a cura
def s_cura(u,D,t):
    e=em_('cura');b1=e('todo')-.10;f0=e('gota')+.12;hi=b1+.22;b2=e('tosse')-.16
    if u<b1:   # uma gota so
        z=sm(u/b1);y=max(0,u-f0);q,W=don_m(idle(t,head=(13+10*rampa(u,f0,f0+.25),8,0),spine=(5,0,0)),mixe(expr('sereno',oy=-.10),expr('surpreso',oy=-.14,ab=.05),rampa(u,f0,f0+.2)),(0,0,1.),0,t,wind=.4,hand=('R',(-.62,6.05,2.75)),maos={'R':('pinca','aberta',rampa(u,f0-.05,f0+.12))},pulso={'R':((.55,.10,1),(.5,-.8,0))});p=palma(W,'R',.10,.62)[0]+V(0,-.55-16*y*y,.05);k=1.+.2*math.sin(t*9)
        return tela(J_(vila(apagadas(99)),serra(),LUA,q,put(gota(k,.62),tuple(p),0),brilhinho(p+V(.25,.35,.4),(.5+.3*math.sin(t*7))*.7,V(0,7,14),.6,'#ffd3e4',30*t),neva(t)),mix((.9,7.0,15.2),(-.1,6.7,12.4),z),mix((0,6.9,0),(-.1,6.3-1.*rampa(u,f0,b1),0),z),44,'vila',[luz_g(p+V(0,.2,1.),1.1,t,5.),(4,11,12,.62,.62,.72,13)],t=t,ext=26,cen=(0,4,0),shake=.012)
    if u<b2:   # a onda atravessa a vila e as lanternas voltam
        x=u-b1;z=sm(x/(b2-b1));d=longe((0,0,-14));w=max(0,u-hi);ra=70*w**1.1;ac=np.array([rampa(ra,v-3,v+4) for v in d]);dy=max(0,1-x/.22);eye,at=mix((0,30,19),(0,46,34),z),mix((0,0,-20),(0,0,-34),z);L=[vila(ac),serra(),LUA,onda((0,.3,-14),ra,t,max(0,1-w/1.5),'#ff9ac0') if w>0 else None,onda((0,.2,-14),ra*.72,t,max(0,.8-w/1.4),'#ffd0a0') if w>.1 else None,put(gota(1.2,1.9),(0,1.2+24*dy,-14)) if dy>0 else None,neva(t,(0,24,-10),(50,34,50),180,.13)];r=np.random.default_rng(2)
        for i in range(30): a=r.uniform(0,6.28);k=(w*1.2-r.uniform(0,.5));L.append(lum(put(_faisca(),(ra*.8*math.sin(a)*r.uniform(.5,1),.5+7*max(0,k)+r.uniform(0,2),-14+ra*.8*math.cos(a)*r.uniform(.5,1)),0,.55*max(0,1-k)),2.)) if 0<k<1 else None
        fl=max(0,1-abs(u-hi)/.14);return tela(J_(*L),eye,at,52,'vila_alta',luzes_vila(eye,ac,t,9,9,1.1)+[(0,6,-14,2.2*max(0,1-w/.9)*(w>0),1.0*max(0,1-w/.9)*(w>0),1.5*max(0,1-w/.9)*(w>0),26)],t=t,ext=74,cen=(0,4,-26),shake=.02+.3*fl,expo=1.3+.9*fl)
    x=u-b2;z=sm(x/(D-b2));sil=rampa(u,e('para')+.30,e('para')+.75);L=[templo_fora(.92,1.,1.,t),patio(),neva(t,(0,9,15),(34,24,22),120)]   # a mao ja ia para a boca... e nada
    for i,(n,x_,z_,yw) in enumerate((('escultor',-2.75,9.2,12),('velhinha',.05,10.2,0),('vendedor',2.75,9.2,-12))):
        a=b2-.10+.10*i;up=rampa(u,a-.1,a+.25)*(1-rampa(u,a+.95+.1*i,a+1.35+.1*i));m_='R' if i!=2 else 'L';sx=-1 if m_=='R' else 1;ol=(0,-1,-1)[i]*24*sil if i!=1 else 20*math.sin((u-e('para'))*2.4)*sil;q,I_=morador(n,vive(n,t,i,spine=(4+(6 if i==0 else 3)*up,0,0),head=(8*up-5*sil,ol+(24 if i==0 else 0)*sil,0)),mixe(mixe(expr('dor'),expr('surpreso',ab=.0),1-up),expr('feliz',ab=.18*(i>0),sorr=.8),sil),(x_,.05,z_),yw,t+i,1.,hand=(m_,tuple(mix((sx*1.55,4.2,1.0),V(*BOCA)*[1 if m_=='R' else -1,1,1]+V(0,-.35,.35),up))),maos={m_:('solta','punho',up)},pulso={m_:((-sx*.9,.45,-.1),(0,-.2,-1.),up)} if up>.02 else None);L.append(q)
    return tela(J_(*L),mix((1.2,6.6,29.),(0,6.2,26.),z),mix((0,6.0,9),(0,5.8,9),z),45,'vila',[luz_l(p-V(0,1.6,0),1.,t,i,9,1.) for i,p in enumerate(LT)]+[(-3,11,22,1.25,1.0,.76,14)],t=t,ext=26,cen=(0,6,9),shake=.010)
# ---- 14. so mais uma
def s_guarda(u,D,t):
    e=em_('guarda');b1=e('então')-.14;h1=e('tosse')+.10;b2=e('pensa')-.12;gu=(e('depois')-.25,e('curo')+.10);tq=velho_v(t,u-h1);P0=(.35,1.24,4.6)
    FO=[templo_fora(0,1.0,1.,t),patio(),neva(t,(0,9,14),(34,24,22),130),vulto_porta(tq)];LZ=[luz_l(p-V(0,1.6,0),1.,t,i,9,.9) for i,p in enumerate(LT)]
    if u<b1:   # uma so, na palma da mao
        z=sm(u/b1);q,W=don_m(idle(t,head=(16,-10,0),spine=(5,0,0)),mixe(expr('curioso',oy=-.12),expr('serio',oy=-.13,pal=.12),rampa(u,e('rara')-.1,e('rara')+.2)),P0,4,t,hand=(('R',(-.55,5.25,2.45)),('L',(.75,4.9,2.2))),maos={'R':'aberta','L':'aberta'},pulso={'R':((.4,.05,1),(.1,1,-.1)),'L':((-.4,.05,1),(-.1,1,-.1))});p=palma(W,'R',.62,.25)[0]+V(.18,.35+.08*math.sin(t*3),0)
        return tela(J_(*FO,q,put(gota(1.,.60),tuple(p),40*t),brilhinho(p+V(.25,.4,.4),.5+.5*math.sin(t*5),V(0,7,18),.7,'#ffd3e4',25*t)),mix((2.0,7.6,17.6),(.8,7.6,15.6),z),mix((.2,6.7,4),(.2,7.0,4),z),43,'vila',LZ+[luz_g(p+V(0,.3,1.0),.55,t,5.),(4,11,16,.85,.72,.62,13)],t=t,ext=26,cen=(0,6,4),shake=.012)
    vi=rampa(u,h1+.12,h1+.50)*(1-rampa(u,b2+.05,b2+.55));ge=rampa(u,e('guarda')-.2,e('guarda')+.2);k=rampa(u,*gu);z=sm((u-b1)/(D-b1))   # a tosse la dentro; ele olha para a porta, para a gota, e guarda
    hd=mix(mix((-.62,5.35,2.35),(-.72,5.15,1.95),ge),(-1.42,3.45,1.25),k);q,W=don_m(idle(t,head=(14-8*vi+3*k,-8-96*vi*.62+14*k,0),spine=(5+3*k,-22*vi,0)),mixe(mixe(expr('serio',oy=-.12,pal=.12),expr('medo',ox=-.12),vi),expr('triste',pal=.42,oy=-.12,ox=.10),k),P0,4,t,hand=('R',tuple(hd)),maos={'R':('aberta','punho',max(.75*ge,k))},pulso={'R':(tuple(mix((.4,.05,1),(.25,-1,.15),k)),tuple(mix((.1,1,-.1),(.9,.1,-.2),k)))});p=palma(W,'R',.36,.12)[0]+V(.05,.22,.05);kg=1-.95*rampa(u,gu[0]+.35,gu[1]-.05)
    return tela(J_(*FO,q,put(gota(kg,.52*max(.02,1-rampa(u,gu[1]-.18,gu[1]))),tuple(p),40*t) if u<gu[1]-.02 else None),mix((-2.6,7.2,20.2),(-1.2,7.0,16.4),z),mix((.1,6.4,3),(.1,6.4,3.6),z),45,'vila',LZ+[luz_g(p+V(0,.3,1.0),.55*kg,t,5.),(4,11,16,.85,.72,.62,13)],t=t,ext=26,cen=(0,6,4),shake=.012+.05*cof(u-h1))
def velho_v(t,x): p,_,mb=tossindo(vive('velhinha',t,spine=(10,0,0)),x);return morador('velhinha',p,'dor',(0,0,0),-72,t,1.05,hand=('R',tuple(mix((-1.3,4.2,1.4),BOCA,max(mb,.02)))),maos={'R':'punho'})[0]
def vulto_porta(q,x=-2.35): T=q[0].copy();T=T+V(x,1.25,0);T[...,2]=.02+.012*np.clip(q[0][...,2],-6,6);return T,np.tile(srgb('#3a1a10'),(len(q[2]),1)),np.full(len(q[2]),.001)
# ---- 15. a fila que perde a cor termina em quem importa
def _x_preco(s): return 1-29.5*sm(s.u/s.D*.98)
def com_tres(s,q,F):
    """a camera passa do ultimo Donecker e chega aos tres, coloridos, com a lanterna acesa. A cena inteira anda no lugar da camera"""
    u,D,t=s.u,s.D,s.t;e=em_(s.nome);x=_x_preco(s);k=rampa(u,e('assustar')-.75,e('fez')+.35);X=mix([x],[-33.45],k)[0];o=e('importar');L=[]
    for i,(n,dx,dz,yw) in enumerate((('escultor',-2.1,-1.0,34),('velhinha',.0,.2,24),('vendedor',2.1,-1.2,20))): ac=rampa(u,o+.1*i,o+.4+.1*i);L.append(morador(n,vive(n,t,i,head=(2-4*ac,8*(1-ac),0)),mixe(expr('triste',pal=.12),expr('sereno',sorr=.5),ac),(-34.6+dx,0,dz),yw*(1-ac)+6*ac,t+i,.84,hand=(('R',(-1.3,5.4,1.9)),) if n=='vendedor' else None,maos={'R':'punho'} if n=='vendedor' else None)[0])
    lp=V(-34.6+2.1-1.0,4.6,.75);L.append(balanca(lanterna(1.),tuple(lp),t,1,4,.62));m_=join(q,*L);d=V(x-X,0,0);F=[(f[0]+d[0],*f[1:]) for f in F];return (m_[0]+d,m_[1],m_[2]),[*F,(-34.6+d[0],9,11,2.2*k,1.65*k,1.1*k,14),(lp[0]+d[0],lp[1]-1,lp[2]+1.2,1.1*k,.6*k,.24*k,6)]
def ator_fila_m(s,n,*a,**k): return don_m(*a,**k)[0] if not isinstance(n,str) else None
# ---- 16. cura ou guarda. Termina na pose e na camera do primeiro quadro
def quase(j,tt,yaw,face):
    """dele em pe (j=0) ate o primeiro quadro do gancho (j=1)"""
    P=pm(idle(0),pose_q(.5,1.),min(1,j*1.5));y0=5.2;p,mv=no_ar(P,tuple(mix((0,y0,0),(.1,6.1,.6),j)+V(0,.6*math.sin(math.pi*j),0)),(-66*j,3*math.sin(tt*9)*j,9*j),yaw);r=posed(p,face,tuple(mv),yaw,t=tt,wind=.4+1.2*j,maos=('solta',('aberta','solta',1.)[0],j) if j>.01 else None,sem=('sword',),fala=False);return r
def s_cura_ou_guarda(u,D,t):
    e=em_('cura-ou-guarda');c1,c2=e('escreve')+.70,e('guarda',1)-.04;b1=e('vê')-.16;co=e('tossindo',fim=True)-.02;vr=co+.22;h=D-.50;fi=D-.05;tt=u-D;Q=[serra(),LUA]
    if u<b1:   # a gota numa mao, a outra no bolso
        z=sm(u/b1);er=.25+.75*max(max(0,1-abs(u-e('curava')-.25)/.5),rampa(u,c1-.1,c1+.1)*(1-rampa(u,c2-.15,c2+.05)));el=max(max(0,1-abs(u-e('guardava')-.3)/.6),rampa(u,c2-.1,c2+.1));q,W=don_m(idle(t,head=(2,-13*er+13*el,2*er-3*el),spine=(2,-5*er+5*el,0)),mixe(expr('curioso',ox=-.07*er+.07*el),expr('ironico',sorr=.7),el*.8),(0,0,0),0,t,wind=.4,hand=(('R',tuple(mix((-1.35,4.9,1.9),(-1.75,6.35,2.0),er))),('L',tuple(mix((1.38,3.35,1.15),(1.62,3.75,1.35),el)))),maos={'R':'aberta','L':'punho'},pulso={'R':((-.2,.35,1),(.1,1,-.3)),'L':((-.2,-1,.1),(-.9,.1,-.2))});p=palma(W,'R',.55,.25)[0]+V(0,.42+.08*math.sin(t*3),0);L=[vila(1.),*Q,q,put(gota(1.,.58),tuple(p),40*t),brilhinho(p+V(.25,.4,.4),.5+.5*math.sin(t*5),V(0,7,20),.7,'#ffd3e4',25*t),neva(t)]
        for tx,a0,sx in(('CURA',e('curava')-.05,-1),('GUARDA',e('guardava')-.05,1)):
            k=min(1,max(0,(u-a0)/.24));g=1+.22*max(0,1-abs(u-(c1 if sx<0 else c2)-.12)/.18)
            if k>0: y=mix([17.],[11.6],1-(1-k)**2.2)[0];pl=placa(tx,'#8f1d3a' if sx<0 else '#2a1410');sw=5*math.sin((u-a0)*6)*math.exp(-(u-a0)*1.6)+1.5*math.sin(t*1.7+sx);pl=put((pl[0]*.86*g,pl[1],pl[2]),(sx*2.12,y,1.6),-sx*8,1.,rot('z',sw));L+=[pl,slab((sx*2.12-.95,y+4,1.5),(.07,6.2,.07),'#a8342a'),slab((sx*2.12+.95,y+4,1.5),(.07,6.2,.07),'#a8342a')]
        return tela(J_(*L),mix((-1.4,7.4,21.6),(.4,7.5,18.9),z),mix((0,7.3,0),(0,7.5,0),z),45,'vila',luzes_vila((0,0,0),1.,t,6)+[luz_g(p+V(0,.3,1.),.8,t,5.),(4,11,15,1.25,1.02,.82,14)],t=t,ext=28,cen=(0,5,-2),shake=.012)
    if u<h:   # pisca para a camera... e a tosse vem de tras
        z=sm((u-b1)/(h-b1));k=rampa(u,vr,vr+.30);di=rampa(u,b1+.05,b1+.28)*(1-rampa(u,e('tem')-.1,e('tem')+.2));su=rampa(u,co,co+.10);dd=math.sin((u-b1)*12)*di;ph=(u-vr)*10
        q,W=don_m(idle(t*(1-k)+0*k,head=(2-3*su,8*dd*.4,3*dd*.5)),mixe(expr('ironico',sorr=.8),expr('surpreso',ox=.12),su),(0,.18*abs(math.sin(math.pi*k))*(k<1),0),168*k,t,wind=.5,hand=('R',(-1.0+.35*dd,6.6,2.1)) if di>.05 else None,maos={'R':'um'} if di>.05 else None,pulso={'R':((.3*dd,1,.15),(0,0,1),di)} if di>.05 else None);eye=mix(mix((-.6,7.4,18.6),(.3,7.7,17.2),z),(.3,9.6,16.4),rampa(u,vr,h))
        return tela(J_(vila(1.),*Q,q,bafo((-3.0,7.2,-15.5),(1,.1,.4),u-co,1.6),neva(t)),eye,mix((0,7.0,0),(0,6.6,0),rampa(u,vr,h)),45,'vila',luzes_vila((0,0,0),1.,t,6)+[(4,11,14,1.35,1.08,.86,14)],t=t,ext=28,cen=(0,5,-2),shake=.012+.05*cof(u-co))
    k=min(1,(u-h)/(fi-h));j=livre(k)*.35+k*.65 if k<1 else 1.;q=quase(j,min(0,tt+.05),168,mixe(expr('dor'),FACE_Q,rampa(k,.05,.5)));c=sm(min(1,k*1.02));eye,at,fv=mix((.3,9.6,16.4),CAMG[0],c),mix((0,6.6,0),CAMG[1],c),mix([45.],[CAMG[2]],c)[0]   # o golpe, e o tombo na direcao da camera
    ep=mix((1.0,8.6,-1.4),(4.4,7.6,-1.6),j)+V(0,1.6*math.sin(math.pi*j),0);tb=min(0,tt+.05);lz=[(a[0],a[1],a[2],*(v*c for v in a[3:6]),a[6]) for a in LUZG(tb)]+[(a[0],a[1],a[2],*(v*(1-c) for v in a[3:6]),a[6]) for a in luzes_vila((0,0,0),1.,t,6)+[(4,11,14,1.35,1.08,.86,14)]]
    return tela(J_(vila(1.),*Q,q[:3],put(espadao(),tuple(ep),0,.72,eul(20-360*(1-j),20,-60-300*(1-j))),talho(V(0,6.4,-1.5),olha_para(eye,V(0,6.4,-1.5),-28),7.5,-30,210,u-h+.06,.30,'#cfe0ff'),neva(tb,(eye[0],eye[1]-4,eye[2]-14),(30,26,34),150,.08)),eye,at,fv,'vila',lz,t=tb,ext=30,cen=mix((0,5,-2),(0,3,2),c),shake=.03+.9*max(0,1-(u-h)/.22),expo=1.3+1.4*max(0,1-abs(u-h-.02)/.09))
SC={'fio':s_fio,'cai-levanta':s_cai_levanta,'tosse':s_tosse,'bolsa':s_bolsa,'medica':s_medica,'espalha':s_espalha,'placar':s_placar,'panico':s_panico,'rosto':s_rosto,'fresta-cha':s_fresta_cha,'sorte':s_sorte,'pedido':s_pedido,'cura':s_cura,'guarda':s_guarda,
 'importar':usa('preco',textos={},ator=ator_fila_m,com=com_tres),'cura-ou-guarda':s_cura_ou_guarda}
EMO={'fio':'surpreso curioso','cai-levanta':'confiante feliz surpreso confiante','tosse':'feliz surpreso curioso triste','bolsa':'medo serio medo','medica':'serio surpreso triste','espalha':'determinado serio serio triste','placar':'ironico surpreso','panico':'surpreso medo medo medo','rosto':'determinado ironico triste triste','fresta-cha':'medo medo curioso surpreso',
 'sorte':'curioso triste serio sereno','pedido':'serio triste','cura':'feliz surpreso feliz','guarda':'serio serio triste','importar':'ironico serio triste','cura-ou-guarda':'curioso ironico confiante surpreso'}
CLARO=(255,240,214)
def titulos(a,name,u,D,t):
    if name=='placar': return MORTES.titulos(a,name,u,em('placar','tem')-.14,t) if u<em('placar','tem')-.14 else a
    if name=='fresta-cha': return np.clip(bate(a.astype(np.float32),'NENHUMA',300,158,u-em('fresta-cha','nenhuma')+.02,CLARO),0,255).astype(np.uint8)
    return a
# ---- para o catalogo planos/: o que cada cena mostra e o que cada palavra dispara
DESC={
 'fio':'Visto de cima, o Donecker cai de costas na neve e VOCÊ MORREU racha embaixo dele. Um fio de luz sai do peito, atravessa a vila e entra na janela de um velho, que tosse. O último quadro do vídeo cai de novo aqui.',
 'cai-levanta':'Ele corre no telhado, cai e levanta; cai na ponte vermelha e levanta; faz pose no portão, leva um golpe e levanta de novo. A cada volta, um fio de luz entra nele sem ele notar.',
 'tosse':'A porta de papel abre e ele acena, até escutar a tosse. O velho de costas, o braço de madeira, uma lembrança dourada dos dois rindo, e o velho agora, que não consegue falar.',
 'bolsa':'A bolsa solta fumaça escura. Dentro, uma pedra pulsa no ritmo da tosse, e a etiqueta diz ALGUÉM TOSSE. Ele fecha depressa, e a bolsa tosse.',
 'medica':'A médica encosta no peito dele, e fios de luz saem dali. A câmera sobe: cada fio vai até uma janela da vila. De volta ao rosto, ele puxa um fio e entende.',
 'espalha':'A vila vista de cima, e ele caindo no meio da rua. A cada morte uma onda corre, uma luz apaga e alguém tosse: o vendedor, a velhinha, e depois janelas de gente sem rosto.',
 'placar':'A cena `contador` com quatro lanternas que apagam a cada dez mortes. Depois, o chefe gigante no meio da vila: uma pancada, e a rua inteira se apaga.',
 'panico':'Balões de conversa se acendem até tapar a parede. Um jogador devolve o jogo para a estante, outra empurra o ponteiro do relógio para trás, e os balões viram interrogação: ELES VÃO MORRER? (O trecho da loja mostra o jogo como um livro: não reaproveitar, usar `caixa_jogo`.)',
 'rosto':'Ele corre para o chefe. Antes, o relógio e um dar de ombros. Agora, a lâmina desce e no aço aparecem os três doentes. Ele salta para trás e olha para a vila.',
 'fresta-cha':'Com o chapéu no peito, ele não tem coragem de abrir a porta. Espia por uma fresta, e os três estão tomando chá. Tossem, olham e acenam. NENHUMA.',
 'sorte':'O pergaminho com os três emperra e ganha um cadeado. A moeda da sorte rola e cai no ralo. As plaquinhas viram de 30% a 3%. E a velhinha faz que não com o dedo.',
 'pedido':'Ele entra devagar, ajoelha, abaixa a cabeça e estende o vidrinho. Ela segura a mão dele. Depois, o rosto dele com o vidro cheio. A coleta não aparece.',
 'cura':'Uma gota cor-de-rosa cai na neve e uma onda de luz acende a vila janela por janela. Os três param de tossir e se olham. Silêncio.',
 'guarda':'A gota brilha na mão dele, com a sombra de alguém tossindo na porta atrás. Ele olha para a porta, olha para a gota, e fecha a mão.',
 'importar':'A cena `preco`: a fila de Doneckers perde a cor, e no fim dela estão os três, coloridos, com uma lanterna acesa.',
 'cura-ou-guarda':'A gota numa mão, a outra fechada, e as plaquinhas CURA e GUARDA caem do céu. Ele pisca para a câmera, escuta a tosse, vira, leva um golpe e cai: emenda no gancho.'}
MOMENTO={
 'fio':dict(pessoa_fim='o velho tosse na janela, no fim da palavra'),
 'cai-levanta':dict(cai='cai no telhado',levanta='o fio entra e ele sobe',cai_1='corte: cai na ponte',levanta_1='sobe de novo',parece='corte: a pose no portão',poder='abre os braços',errou='leva o golpe',levanta_2='sobe e puxa a espada'),
 'tosse':dict(tosse_fim='a tosse vem depois da palavra e ele para de sorrir',velho='corte: o velho de costas',braço='ele olha o braço de madeira',novo='abre e fecha a mão',antes='corte: a lembrança dourada',tava='o velho ri',bem='só o brilho do braço',agora='corte: o velho doente',consegue='ele tenta falar e larga a madeira',você_1_fim='ele tosse no fim da palavra'),
 'bolsa':dict(item='a bolsa abre e solta fumaça',estranho='ele joga o corpo para trás',descrição='corte: dentro da bolsa, e a etiqueta sobe',avisa='a pedra pulsa',tem='corte: ele procura em volta',tossindo='olha para o outro lado',parar_fim='fecha a bolsa, e ela tosse'),
 'medica':dict(você='corte: ela encosta no peito dele',força='os fios saem',sair='o segundo fio',algum='o terceiro fio, para cima',ela='corte: a câmera sobe e a vila aparece',pessoas='os fios chegam às janelas',cada='corte: de volta ao rosto',volta_1='o fio pulsa',pedaço='o fio pulsa',vida='o fio pulsa',alguém='o fio pulsa e ele entende'),
 'espalha':dict(morre='cai, e a onda apaga uma janela',agora='corte: o vendedor na barraca',vendedor='ele tosse e larga a caixa',morre_1='cai de novo',velhinha='corte: a velhinha na porta, tossindo',pode='corte: as janelas se apagam uma a uma'),
 'placar':dict(tem='corte: o chefe no meio da vila',sozinho='a pancada, e a vila se apaga'),
 'panico':dict(teve='corte: o jogador na loja',comprar='devolve o jogo para a estante',gente_1='corte: ela empurra o ponteiro',voltar='o ponteiro anda para trás',save='o ponteiro escapa',todo='corte: os balões viram interrogação',eles='o balão ELES VÃO MORRER?',e='só o som: os balões batendo'),
 'rosto':dict(antes='corte: o relógio',morrer='o ponteiro corre',tempo='ele dá de ombros',agora='corte: a lâmina desce',cada='o rosto do velho no aço',erro='o rosto do vendedor',rosto='o rosto da velhinha',você_1='corte: ele salta e a lâmina bate no chão',nem='corte: ele olha para a vila'),
 'fresta-cha':dict(gente='corte: ele vira e levanta a mão para bater',sabe='corte: por dentro, a porta abre uma fresta',nenhuma='corte: os três tomando chá'),
 'sorte':dict(trava='o pergaminho emperra e o cadeado cai',acaba='corte: a moeda escapa',sorte_fim='a moeda cai no ralo, no fim da palavra',chance='corte: as plaquinhas descem',trinta='vira 30%',cento='vira 20%',uns='vira 10%',três='vira 3%',mas='corte: a velhinha faz que não',nunca='ele abaixa a cabeça e ela sorri'),
 'pedido':dict(difícil='ele para na porta',ir='ajoelha',olhar='abaixa a cabeça',pedir='estende o vidrinho',amostra='ela segura a mão dele',adoeceu='corte: o rosto dele com o vidro cheio',causa='o vidro pulsa'),
 'cura':dict(gota='a gota escorrega da mão',todo='corte: a onda acende a vila',tosse='corte: os três tossindo',para='eles param e se olham'),
 'guarda':dict(rara='só o brilho da gota',então='corte: a sombra na porta atrás dele',guarda='ele puxa a gota para perto',tosse='a sombra tosse',pensa='ele olha para a porta',depois='a mão fecha',curo='a luz da gota se apaga'),
 'importar':dict(assustar='a câmera deixa a fila e chega aos três',fez='os três ganham cor',importar='eles sorriem'),
 'cura-ou-guarda':dict(curava='cai a plaquinha CURA',guardava='cai a plaquinha GUARDA',escreve='a CURA cresce',guarda_1='a GUARDA cresce',vê='corte: ele faz que não com o dedo',tem='o dedo desce',tossindo_fim='a tosse, no fim da palavra, e ele se vira')}
# ---- som. A tosse e sempre o mesmo arquivo: quem assiste aprende a reconhecer antes de ver quem e
CORTE=.35
def _ev_fio(d):
    e=em_('fio');return [('3d/queda',0,.50,1.25),('blade',.02,.55),('3d/taiko',HIT-.03,1.05),('impact',HIT,1.0),('3d/batida',HIT+.13,.55),('3d/fio_puxa',1.86,.70),('3d/plim',2.26,.55),('whoosh',2.70,.75),('3d/vento',2.75,.45,1.5),('3d/tosse',e('pessoa',fim=True)-.10,1.)]
def _ev_cai(d):
    e=em_('cai-levanta');L=[('3d/pe_descalco',.18+.232*i,.24) for i in range(12)];T_=[(e('cai'),e('levanta')),(e('cai',1),e('levanta',1)),(e('errou'),e('levanta',2))]
    for i,(c,l) in enumerate(T_): L+=[('3d/tomba',c+.20,.55,.8),('3d/taiko',c+.21,.34),('3d/fio_puxa',l-.34,.30,.7),('whoosh',l+.0,.40)]
    return L+[('3d/petalas_',e('levanta',2)+.55,.40,.5),('blade',e('levanta',2)+1.08,.50),('3d/plim',e('levanta',2)+1.38,.50)]
def _ev_tosse(d):
    e=em_('tosse');h=e('tosse',fim=True)-.02;c=e('consegue')+.35;return [('3d/porta',.10,.55,.6),('3d/vento',.3,.22,2.),('3d/tosse',h,1.),('3d/koto_curto',e('antes')-.10,.42,e('agora')-e('antes')),('3d/toc',c+.38,.50),('3d/toc',c+.62,.24),('3d/tosse',e('você',1,True)-.12,.90)]
def _ev_bolsa(d):
    e=em_('bolsa');return [('3d/corrente',e('item')-.16,.18,.4),('3d/fumaca_',e('item')-.05,.55,1.3),('3d/coracao',e('descrição')-.25,.42,1.),('3d/tosse_abafada',e('avisa')+.02,.42),('3d/pagina',e('descrição')+.12,.60),('3d/petalas_',e('parar',fim=True)-.16,.40,.3),('3d/tosse_abafada',e('parar',fim=True)+.40,1.)]
def _ev_medica(d):
    e=em_('medica');return [('3d/koto',.0,.30,d),('3d/fio_puxa',e('força')-.20,.42,1.5),('3d/fio_puxa',e('sair')+.24,.36,1.5),('3d/fio_puxa',e('algum')+.10,.40,1.),('whoosh',e('ela')-.10,.40)]+[('3d/coracao',x-.02,.40,.5) for x in(e('volta',1),e('pedaço'),e('vida'),e('alguém'))]
def _ev_espalha(d):
    e=em_('espalha');b=e('pode')-.16;return [x for h in(e('morre')+.10,e('morre',1)+.10) for x in(('3d/taiko',h-.02,1.),('3d/tomba',h,.40,.8),('3d/apaga',h+.12,.50))]+[('3d/tosse',e('vendedor')-.20,.85),('3d/pilha',e('vendedor')+.25,.50,.7),('3d/tosse',e('velhinha')+.16,.85)]+[('3d/apaga',b+.18+.17*i,.30) for i in range(12)]
def _ev_placar(d):
    if MORTES.nome is None: MORTES.liga('placar')
    b=em('placar','tem')-.14;h=em('placar','sozinho')+.05;return [(a[0],a[1],a[2]*.62,*a[3:]) for a in MORTES.som(b)]+[('3d/tosse',MORT_T(10*n,b)-.02,.62,.32) for n in(1,2,3,4)]+[('3d/passo_gigante',b,.60),('3d/rosnado',b+.10,.42,.7),('3d/taiko',h-.03,1.15),('impact',h,1.),('3d/ruir',h+.02,.45,1.2)]+[('3d/apaga',h+.28+.10*i,.34) for i in range(10)]
def _ev_panico(d):
    e=em_('panico');b=e('eles')-.12;s_=e('save')+.05;return [('3d/toc',.08+1.65*(i/22)**.8,.24+.02*(i%5)) for i in range(22)]+[('3d/feira',.2,.20,2.),('3d/batida',e('comprar')+.42,.50)]+[('3d/catraca',e('gente',1)+.0,.35,s_-e('gente',1)),('3d/ricochete',s_,.45,.6),('whoosh',s_,.45)]+[('3d/toc',e('todo')-.22+.11*i,.24) for i in range(10)]+[('impact',b+.05,.60),('3d/taiko',b+.05,.50)]
def _ev_rosto(d):
    e=em_('rosto');h=e('você',1)+.16;return [('3d/pe_descalco',.06+.224*i,.34) for i in range(9)]+[('3d/rosnado',.75,.40,1.),('blade',e('antes')-.42,.50)]+[('3d/tique',e('antes')+.02+.42*i,.42) for i in range(6)]+[('3d/golpe_luz',e('agora')-.20,.40,1.1),('3d/tosse_abafada',e('cada')-.20,.50,.32),('3d/tosse_abafada',e('erro')-.06,.55,.32),('3d/tosse_abafada',e('rosto')+.04,.75),('whoosh',h-.24,.75),('3d/taiko',h,.80),('impact',h,.70),('3d/tomba',h+.02,.35,.8),('3d/vento',e('nem')-.1,.32,1.5)]
def _ev_fresta(d):
    e=em_('fresta-cha');b=e('nenhuma')-.06;return [('3d/coracao',.2,.42,1.),('3d/coracao',1.3,.42,1.),('3d/coracao',2.5,.48,1.),('3d/porta',e('sabe')-.08,.34,.6),('3d/tosse',b+.00,.62),('3d/tosse_abafada',b+.18,.62),('3d/koto_cha',b+.55,.62,d-b-.5),('3d/plim',b+1.3,.34)]
def _ev_sorte(d):
    e=em_('sorte');h=e('trava')+.10;t0=e('acaba')+.06;f=e('sorte',fim=True)-.10;return [('3d/pagina',.0,.70),('3d/batida',h,.40),('3d/cofre',h+.24,.55,.7),('3d/moeda_cai',t0+.24,.70),('3d/moeda_cai',f+.14,.38),('3d/lata',f+.34,.26,.5)]+[('3d/toc',e(w)+.08,.62) for w in('trinta','cento','uns')]+[('impact',e('três')+.08,.62),('3d/batida',e('três')+.08,.55),('3d/koto_cha',e('mas')-.10,.32,d-e('mas'))]
def _ev_pedido(d):
    e=em_('pedido');return [('3d/koto_triste',.0,.48,d),('3d/tosse',1.05,.42)]+[('3d/pe_descalco',.35+.50*i,.24) for i in range(5)]+[('3d/petalas_',e('ir')+.35,.30,.4),('3d/vidro',e('pedir')-.0,.10,.3),('3d/coracao',e('adoeceu')+.02,.34,.6),('3d/coracao',e('causa'),.40,.6)]
def _ev_cura(d):
    e=em_('cura');h=e('todo')+.12;return [('3d/plim',.05,.45),('3d/luz_desce',e('gota')+.10,.30,.9),('3d/plim',h-.02,.80),('3d/cura',h,.62,1.7),('3d/onda',h,.34,1.2)]+[('3d/liga',h+.16+.13*i,.20) for i in range(8)]+[('3d/vento',e('para')+.25,.12,1.6)]
def _ev_guarda(d):
    e=em_('guarda');return [('3d/plim',.10,.45),('3d/plim',e('rara')-.02,.40),('3d/tosse_abafada',e('tosse')+.10,1.),('3d/petalas_',e('depois')+.05,.40,.5),('3d/apaga',e('curo')+.0,.30)]
def _ev_final(d):
    e=em_('cura-ou-guarda');return [('3d/toc',e('curava')+.10,.50),('3d/toc',e('guardava')+.10,.50),('3d/plim',e('curava')-.05,.45),('3d/tosse',e('tossindo',fim=True)-.02,1.),('whoosh',d-.56,.70),('blade',d-.50,.80),('3d/taiko',d-.49,.70),('3d/queda',d-.42,.40,.4)]
EV={'fio':_ev_fio,'cai-levanta':_ev_cai,'tosse':_ev_tosse,'bolsa':_ev_bolsa,'medica':_ev_medica,'espalha':_ev_espalha,'placar':_ev_placar,'panico':_ev_panico,'rosto':_ev_rosto,'fresta-cha':_ev_fresta,'sorte':_ev_sorte,'pedido':_ev_pedido,'cura':_ev_cura,'guarda':_ev_guarda,
 'importar':lambda d:[('3d/vento',0,.24,3.),('3d/koto_triste',em('importar','assustar')-.6,.40,d-em('importar','assustar')+.6),('3d/plim',em('importar','importar')+.05,.45)],'cura-ou-guarda':_ev_final}
def curvas(S,tot):
    """a trilha cai toda vez que alguem tosse, e na cura ela some de vez: o silencio tem que ser notado"""
    a=lambda c,*k:S[c][0]+em(c,*k);f=lambda c:S[c][0];z=lambda c:sum(S[c]);P=[(0,.42),(HIT-.05,.60),(HIT+.02,.0),(1.85,.05),(2.70,.34),(4.0,.40),(a('fio','pessoa',0,True)-.12,.0),(z('fio')-.05,.04)]
    P+=[(f('cai-levanta')+.1,.40),(a('cai-levanta','errou'),.44),(a('cai-levanta','errou')+.25,.10),(a('cai-levanta','levanta',2)+.1,.10),(a('cai-levanta','outra'),.40),(z('cai-levanta'),.30),(a('tosse','tosse'),.26),(a('tosse','tosse',0,True)-.06,.0),(a('tosse','antes')-.2,.05),(a('tosse','agora')-.1,.05),(z('tosse'),.06)]
    P+=[(a('bolsa','item'),.12),(a('bolsa','descrição'),.26),(a('bolsa','tossindo'),.26),(a('bolsa','parar')+.1,.0),(z('bolsa'),.0),(f('medica')+.3,.08),(a('medica','ela'),.14),(z('medica'),.18),(a('espalha','morre')+.1,.34),(z('espalha'),.42),(f('placar')+.2,.36),(a('placar','tem'),.30),(a('placar','sozinho'),.50),(a('placar','adoece'),.24),(z('placar'),.16)]
    P+=[(f('panico')+.3,.34),(a('panico','eles')-.2,.40),(a('panico','eles')+.1,.12),(z('panico'),.10),(f('rosto')+.1,.42),(a('rosto','antes')-.15,.46),(a('rosto','antes')+.05,.08),(a('rosto','agora')-.1,.10),(a('rosto','rosto'),.16),(a('rosto','você',1)-.05,.30),(a('rosto','cuidado'),.24),(z('rosto'),.10)]
    P+=[(a('fresta-cha','gente'),.10),(a('fresta-cha','doença'),.14),(a('fresta-cha','matou',0,True),.10),(a('fresta-cha','nenhuma')-.06,.0),(z('fresta-cha'),.0),(f('sorte')+.4,.24),(a('sorte','três'),.34),(a('sorte','mas')-.1,.06),(z('sorte'),.03),(f('pedido'),.0),(z('pedido'),.04),(f('cura')+.3,.16),(a('cura','todo')-.05,.20),(a('cura','todo')+.15,.62),(a('cura','junto'),.48),(a('cura','para')-.05,.0),(z('cura'),.0)]
    P+=[(f('guarda')+.5,.10),(a('guarda','escuta'),.12),(a('guarda','tosse'),.0),(a('guarda','pensa'),.04),(z('guarda'),.14),(a('importar','medo'),.30),(a('importar','assustar'),.28),(a('importar','fez'),.12),(z('importar'),.12),(f('cura-ou-guarda')+.4,.28),(a('cura-ou-guarda','tem'),.30),(a('cura-ou-guarda','tossindo',0,True)-.08,.0),(tot-.60,.0),(tot-.45,.55),(tot-.03,.42)]
    return sorted(P,key=lambda p:p[0]),[(0,0),(tot,0)],[],.03
