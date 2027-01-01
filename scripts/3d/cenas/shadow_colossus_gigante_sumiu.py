"""Shadow of the Colossus: o gigante que sumiu (productions/shadow-colossus-gigante-sumiu). Modelos e lugares em colossos.py"""
import pecas,cv2
from colossos import *
from colossos import _capim,_mesa_pedra,_linhas,_crista,_tr
from objetos import bate,nome_no
from lugares import tampo
from moderno import quarto_fundo,teclado,letreiro
from pistas import lago
from cenas.dark_souls_2_elevador import bafos
F_=lambda a,b,k:mixe(expr(a) if isinstance(a,str) else a,expr(b) if isinstance(b,str) else b,min(1,max(0,k)))
def redea_maos(n='LR'): return {'L':((-.3,.1,.95),(-.3,-.9,.1)),'R':((.3,.1,.95),(.3,-.9,.1))}
def a_cavalo(pose_c,o,yaw,t,face=None,pose=None,esp=None,nx=4,vento=1.,hand=None,cav=None,mapa_=True,**k):
    """o Donecker montado no cavalo preto, com redeas e o mapa preso na sela. esp=(ponto da mao direita no peito, direcao da ponta): espada na mao. Devolve malha, Ic, W"""
    c,Ic=(cav or agro)(pose_c,o,yaw,t,vento=vento);p=montado(t,0) if pose is None else pose;H=[('L',(.50,4.9,2.35)),('R',(-.50,4.9,2.35))] if hand is None else list(hand);ms={'L':'segurar','R':'segurar'};pu=redea_maos();sem=()
    if esp: H[1]=('R',esp[0]);ms['R']='punho';pu['R']=cabo('R',esp[1],(0,-.25,1) if abs(esp[1][2])<.8 else (0,1,.2));sem=('sword',)
    k={**dict(t=t,wind=.35*vento,back=.6*vento),**k};q=posed(p,face,hand=tuple(H),maos=ms,pulso=pu,sem=sem,**k);B=J_(q[:3],espada_na_mao(q[3],'R')[0]) if esp else q[:3]
    hs=[sela_mundo(palma(q[3],n,.12)[0],Ic) for n in('LL' if esp else 'LR')];return J_(c,na_sela(B,Ic),redeas(Ic,hs,t,.25),mapa_sela(Ic,nx=nx) if mapa_ else None),Ic,q[3]
def poeira_casco(pos,x,t,n=5,passo=.20,s=.24,cor='#cdb680'):
    """tufos de poeira que ficam para tras do galope. pos(segundo) da o lugar do cavalo"""
    L=[];b=math.floor(x/passo)
    for i in range(n): tb=(b-i)*passo;L.append(poeirao(V(*pos(tb))+V(.8*(-1)**(b-i),.05,-2.6),x-tb,12,int(b-i)%97,s,passo*n,cor,.8))
    return J_(*L) if any(q is not None for q in L) else None
# ================= 1. O GANCHO. Relogio proprio: gancho(0) e o primeiro quadro do video; com tempo negativo ele ja vem galopando (a cena 13 termina nele)
TS,TQ,TT=1.38,2.48,2.72   # salta da sela, cara na grama, NAO EXISTE bate no chao
CHAO_G=V(0,0,-24)
def _z_cav(x): return -27.+25.*(x-TS) if x<TS+.05 else -25.75+25.*.34*(1-math.exp(-(x-TS-.05)/.34))
def _voo(x):
    k=(x-TS)/(TQ-TS);return mix((0,9.5,-27.),(0,1.31,0),k)+V(0,8.2*4*k*(1-k)*.62,0),k
@unico
def _nao_existe(): return letras('NÃO',3.3,1.2,'#f6ead2',cacos=2,seed=3,cor2='#7d5638'),letras('EXISTE',2.95,1.2,'#f6ead2',cacos=2,seed=5,cor2='#7d5638')
def _texto_g(x,xc):
    """as duas palavras caindo do ceu (x: segundos desde a batida) e se partindo (xc)"""
    if x<-.24: return None
    a,b=_nao_existe();y=-.38 if x>=0 else -.38+34*(-x/.24)**1.3;y+=.22*math.sin(x*38)*math.exp(-x*11) if x>0 else 0;o=V(.3,y,-13.);L=[]
    if xc<=0: L=[put(J_(*[q for q,_ in a]),o+V(0,3.2,0)),put(J_(*[q for q,_ in b]),o)]
    else: L=[put(racham(a,xc,(0,0,0),0,(0,0),1.1,1.,4,1.,-3.0),o+V(0,3.2,0)),put(racham(b,max(0,xc-.06),(0,0,0),0,(0,0),1.1,1.,6,1.,.55),o)]
    if x>=0:   # o chao afunda: cratera de torroes em volta
        k=livre(x/.13);m=M();r=np.random.default_rng(6);ce=V(.3,0,-13.)
        for i in range(30):
            a_=2*math.pi*i/30;d=V(math.sin(a_)*r.uniform(5.4,7.0),0,math.cos(a_)*r.uniform(1.7,2.9));h=r.uniform(.5,1.25)*k;box(m,ce+d+V(0,h*.25,0),(r.uniform(1.1,2.1),h,r.uniform(.6,1.1)),'x',srgb('#6f5634')*r.uniform(.8,1.25),rot('y',math.degrees(a_))@rot('x',-28*k+r.uniform(-9,9)))
        m.quad(ce+V(-5.8*k,.05,2.2*k),ce+V(5.8*k,.05,2.2*k),ce+V(5.8*k,.05,-2.2*k),ce+V(-5.8*k,.05,-2.2*k),srgb('#4a3822'),'x',v=.03)
        for i in range(9): a_=r.uniform(0,6.28);l=r.uniform(3.5,7.5)*k;p=ce+V(math.sin(a_)*5.5,.06,math.cos(a_)*2.2);q=p+V(math.sin(a_)*l,0,math.cos(a_)*l*.8);n=V(math.cos(a_),0,-math.sin(a_))*.26;m.tri(p-n,p+n,q,srgb('#3c2c1a'),'x')
        L+=[static(m),poeirao(ce-V(0,0,2.5),x,46,3,.62,1.2,'#cdb486',.42)]
    return J_(*L)
def capim_rosto(W,k=1.):
    """a grama que ficou no rosto e no chapeu"""
    m=M();r=np.random.default_rng(7)
    for p,q in(((-.25,7.28,1.15),(-1.15,6.95,1.75)),((.0,7.24,1.2),(.9,6.75,1.9)),((.12,7.28,1.18),(1.35,7.3,1.5)),((-.1,7.24,1.18),(-.5,6.5,1.9))): spike(m,V(*p),V(*q),.10,'x',srgb('#8a9440'),4,.4)
    for i in range(7): a=r.uniform(-1.6,1.6);p=V(1.9*math.sin(a),9.0,1.9*math.cos(a));spike(m,p,p+V(r.uniform(-.5,.5),r.uniform(.5,1.1),r.uniform(-.3,.3)),.13,'x',srgb('#9aa04a'),4,.4)
    q=static(m);R,b=W['head'];return q[0]@R.T+b,q[1],q[2]
def gancho(tt,t):
    """O GANCHO inteiro (0 a 6,25 s), com relogio proprio. Aceita tt negativo: antes de zero ele ja vem no galope, com a mesma camera, luz e lugar"""
    f=tt*14.;zc=_z_cav(tt);P=lambda x:(0,0,_z_cav(x));so=.66;zs=zc+1.0+(0 if tt<TS else 25*(tt-TS)-(zc+27.))   # a sombra nao freia
    sb=lambda **k:sombra_nuvem((0,0,zs+26.5*so*1.05),'planicie_',tt,so,1.,70.,achata=1.05,**k);L=[planicie(t,vento=1.3)]
    if tt<1.30:   # galope na direcao da camera, atras da sombra
        bt=math.sin(f+.6);er=rampa(tt,.95,1.30);p=montado(t,.8*bt,spine=(24+4*bt-10*er,0,0),head=(-22+3*bt,0,0));p=pm(p,{**p,'bob':1.5,'thighL':(-40,0,26),'thighR':(-40,0,-26),'shinL':(52,0,-8),'shinR':(52,0,8)},er)
        q,Ic,W=a_cavalo(c_galope(f),(0,0,zc),0,t,mixe(expr('determinado',ab=.3),expr('bravo',ab=.5),er),p,esp=((-1.95+.25*er,6.9+1.2*er+.12*bt,.95),(-.42+.2*er,.9,.25)),wind=1.1,back=1.7);L+=[q,sb(),poeira_casco(P,tt,t)]
        z=tt/1.3;eye=V(-3.0+1.6*z,20.5-2.6*z,zc+34.-3.*z);at=V(.1,2.6+1.2*z,zc+5.);return tela(J_(*L),eye,at,53,'planicie_',t=t,ext=46,cen=(0,2,zc+6),shake=.10)
    c0,k=_voo(tt);cv,Ic=agro(pmb(c_galope(f,1-.6*rampa(tt,TS,TS+.5)),c_pe(t,pesc=(-10,0,0)),rampa(tt,TS+.45,TS+.95)),(-6.4*rampa(tt,TS,TS+.9),0,zc),0,t,vento=.9);L+=[cv,mapa_sela(Ic,nx=4),redeas(Ic,[Ic['g']('corpo',(s*.5,8.9,.9)) for s in(1,-1)],t,.5)]
    if tt<2.34:   # ele no ar, procurando onde se agarrar: atras dele, a nuvem
        c0=_voo(max(tt,TS))[0] if tt>=TS else c0;su=rampa(tt,1.86,2.06);de=rampa(tt,1.98,TQ);pd=math.sin(tt*26)
        p=pm({'spine':(-6,0,0),'head':(-16,0,0),'armL':(-128,0,10),'foreL':(-20,0,0),'thighL':(-64,0,12),'shinL':(72,0,0),'thighR':(22,0,-10),'shinR':(44,0,0)},{'spine':(4,0,0),'head':(-34,0,0),'armL':(-92+30*pd,0,62),'foreL':(-30,0,0),'thighL':(-26+30*pd,0,16),'shinL':(40,0,0),'thighR':(-26-30*pd,0,-16),'shinR':(40,0,0)},su)
        p,mv=no_ar(p,c0,(8+70*de,0,0));q=posed(p,F_('bravo',expr('surpreso',ab=.75),su),tuple(mv),0,t=t,wind=1.3,back=1.2,fala=False,sem=('sword',),hand=(('R',(-1.5-.5*su,8.1,1.0)),),maos={'R':'punho','L':'garra'},pulso={'R':cabo('R',(-.30,.92,.25),(0,-.3,1))})
        L+=[q[:3],espada_na_mao(q[3],'R')[0],nuvem_gente((9,47,-138),2.5,t),nuvens(t),sombra_nuvem((0,0,-20+18*rampa(tt,1.3,2.3)),'planicie_',tt,.9,.2,70.)]
        z=rampa(tt,1.30,2.34);eye=V(3.0-1.0*z,2.2,10.5+2.5*z);al=mix((.6,12.5,-20),(1.5,14.6,-12),rampa(tt,1.30,1.80));al=mix(al,(.9,10.9,-9.),rampa(tt,2.04,2.34));return tela(J_(*L),eye,al,60,'planicie_',t=t,ext=46,cen=(0,2,-4),shake=.05)
    x=tt-TQ;xt=tt-TT;xc=tt-3.62   # cara na grama, e a palavra enorme cai do lado
    if tt<TQ: p,mv=no_ar(pm({'head':(-50,0,0),'armL':(-140,0,20),'foreL':(-20,0,0),'thighL':(-10,0,14),'shinL':(30,0,0),'thighR':(-14,0,-14),'shinR':(44,0,0)},de_brucos(t),rampa(tt,2.34,TQ)),c0,(mix(74,86,rampa(tt,2.34,TQ)),0,0));cara=expr('surpreso',ab=.8)
    else:
        b=.55*math.sin(min(1,x/.20)*math.pi)*(x<.20)+(.60*math.sin(min(1,xt/.26)*math.pi) if 0<xt<.26 else 0);tr_=10*math.sin(min(1,xt/.26)*math.pi)*(0<xt<.26);al=rampa(tt,3.70,4.15);p=de_brucos(t,cab=-46-34*al+tr_,head=(-46-34*al,-30*al*rampa(tt,3.9,4.3),0),shinL=(9+60*b,0,0),shinR=(24+70*b,0,0),spine=(-6-16*al,0,0));mv=V(0,.95+b-.02,-5.19+1.5*livre(x/.35));cara=F_(expr('dor'),expr('neutro',pal=.25),al)
    if tt<3.62:
        q=posed(p,cara,tuple(mv),0,t=t,wind=.6,back=.5,fala=False,sem=('sword',),hand=(('R',(-1.5,8.6,.4)),),maos={'R':'punho','L':'aberta'},pulso={'R':cabo('R',(-.35,.94,-.05),(0,0,-1))});L+=[q[:3],espada_na_mao(q[3],'R')[0],capim_rosto(q[3]) if x>.05 else None,_texto_g(xt,0),poeirao((0,.1,1.5),x,46,8,.36,1.1,'#b9b060',.55),burst((0,.6,3.2),x,46,'#8f9a3c',3,11,.28,.8),sombra_nuvem((0,0,26+22*(tt-2.3)),'planicie_',tt,.9,.2,70.)]
        for a_ in L[-2:-1]:
            if a_ is not None: a_[2][:]=0
        z=rampa(tt,2.34,3.62);eye=V(-2.4+1.4*z,11.6-.9*z,20.-1.8*z);return tela(J_(*L),eye,(.15,2.9,-5),52,'planicie_',t=t,ext=40,cen=(0,2,-2),shake=.06+.42*max(0,1-abs(xt-.05)/.22)+.16*max(0,1-abs(x-.04)/.14))
    L=[L[0]];an=rampa(tt,3.60,4.35);hz=mix(-13,1.9,an);ch=rampa(tt,4.10,4.45)   # o cavalo chega do lado e olha para ele
    if tt<4.72:
        cv,Ic=agro(pmb(c_passo(tt*9.,1.),c_pe(t,pesc=(50,0,0),nuca=(26,0,0),cab=(26+5*math.sin(t*5),0,6*math.sin(t*2)),orL=(10,0,0),orR=(10,0,0)),ch),(-8.2,0,hz),mix(18,72,an),t,vento=.5);q=posed(p,F_(cara,'ironico',.4*rampa(tt,4.3,4.6)),tuple(mv),0,t=t,wind=.4,back=.2,sem=('sword',),hand=(('R',(-1.5,8.6,.4)),),maos={'R':'punho','L':'aberta'},pulso={'R':cabo('R',(-.35,.94,-.05),(0,0,-1))})
        L+=[cv,mapa_sela(Ic,nx=4),redeas(Ic,[Ic['g']('corpo',(s*.5,8.9,.9)) for s in(1,-1)],t,.5),q[:3],espada_na_mao(q[3],'R')[0],capim_rosto(q[3]),_texto_g(xt,xc)];z=(tt-3.62)/1.1
        return tela(J_(*L),(7.2-1.0*z,4.6+.3*z,16.0-1.2*z),(-2.1,3.7,.8),50,'planicie_',t=t,ext=34,cen=(0,2,0))
    z=rampa(tt,4.60,6.30);p=no_piso(t,(0,0,0),20,spine=(8,0,0),head=(-6+4*math.sin(t*1.5),34*math.sin((tt-4.7)*2.6),0),armL=(-14,0,20),armR=(-14,0,-20));q=posed(p,None,(0,0,0),20,t=t,wind=.7,back=.4);cv,Ic=agro(c_pe(t,pesc=(4,14*math.sin(tt*2),0)),(-5.2,0,-1.5),40,t,vento=.6)
    L+=[cv,mapa_sela(Ic,nx=4),redeas(Ic,[Ic['g']('corpo',(s*.5,8.9,.9)) for s in(1,-1)],t,.5),q[:3],capim_rosto(q[3]),_texto_g(xt,xc),sombra_nuvem((-10-9*(tt-4.7),0,-26-20*(tt-4.7)),'planicie_',tt,1.2,.2,70.,abre=.5)]
    return tela(J_(*L),mix((5,9.5,20),(9,30,40),z),mix((-1,4,0),(-2,4,-14),z),50,limpo(.0034,'planicie_'),t=t,ext=64,cen=(0,0,-14))
def s_nuvem(u,D,t):
    """O gancho: a sombra enorme, o salto com a espada, a nuvem, a cara na grama e NÃO EXISTE"""
    return gancho(u,t)
# ================= 2. o lugar vazio
def s_lugar_vazio(u,D,t):
    """Ele entra a cavalo na arena, saca a espada, espera. A sombra da pedra da a volta inteira. Abre o mapa e risca um X"""
    e=em_('lugar-vazio');b1=e('eu')-.20;b2=e('e_',0) if False else 5.08;b3=e('então')-.22
    if u<b1:   # a entrada solene, de tras dele
        z=u/b1;zc=RA+21-25*z;f=u*6.4;q,Ic,W=a_cavalo(c_passo(f),(0,0,zc),180,t,'curioso',montado(t,.5*math.sin(2*f),head=(-10,18*math.sin(u*1.9),0)),vento=.7);L=[arena(t),q]
        return tela(J_(*L,cinza(t,(0,12,RA),90,(40,26,60),-.5,.06,'#e8dcb8')),mix((2.5,5.5,RA+46),(0,19.,RA+17),sm(z)),mix((0,13,RA-4),(0,6.5,-4),sm(z)),54,'arena_dia',t=t,ext=50,cen=(0,4,RA-8))
    if u<b2:   # espada na mao, esperando a luta
        x=u-b1;z=x/(b2-b1);pu=e('puxei')-.02;k=rampa(u,pu,pu+.52);ol=30*math.sin((u-4.1)*2.3)*rampa(u,4.15,4.4);p=pm(idle(t),stance(1.,head=(-4,12+ol,0)),k);sj=sm(min(1,max(0,(k-.45)/.55)));o=V(0,0,12.);cy,Ic=agro(c_pe(t),(9.5,0,-3),-62,t,vento=.5)
        if k<.45: q=posed(p,'determinado',tuple(o),0,t=t,wind=.7,back=.5,hand=(('R',tuple(mix((-1.3,5.2,.8),(-1.35,8.0,-.5),sm(k/.45)))),),maos={'R':'punho'});B=q[:3]
        else: q=posed(p,F_('bravo','curioso',rampa(u,4.5,4.9)),tuple(o),0,t=t,wind=.7,back=.5,sword=(tuple(mix((-1.0,7.5,.9),(-.15,5.0,1.6),sj)),tuple(mix((-.30,1.,-.55),(-.62,.74,.25),sj))));B=q[:3]
        L=[arena(t),B,cy,mapa_sela(Ic,nx=4),brilhinho(V(*o)+V(-4.5,7.8,3.1),max(0,1-abs(u-pu-.58)/.20),(2,4,26),1.5)]
        return tela(J_(*L,cinza(t,(0,8,10),80,(26,18,26),-.4,.05,'#e8dcb8')),(-3.4+1.4*z,4.2+.5*z,28.5-3.0*z),(-.2,6.6,6),50,'arena_dia',t=t,ext=40,cen=(0,4,4))
    o=V(6.3,0,5.4);ya=20
    if u<b3:   # o dia inteiro passa no relogio de sol
        x=(u-b2)/(b3-b2);h=.12+1.0*sm(x*1.02);g=hora_sol('arena_dia',h);oc=max(0,math.cos(2*math.pi*(h-.12)))
        g['sunc']=(1.36,.78+.42*oc,.46+.48*oc,.90);a,b,c=rampa(x,.16,.24),rampa(x,.50,.58),0
        p0=stance(.7,head=(-4,20*math.sin(u*5),0));p1=no_piso(t,o,ya,head=(4,-20,8),spine=(10,0,0));p2={'bob':-3.55,'spine':(-62,0,0),'head':(38,0,0),'thighL':(-88,0,8),'thighR':(-88,0,-12),'shinL':(58,0,0),'shinR':(20,0,0),'footL':(10,0,0),'footR':(-10,0,0),'armL':(-150,0,20),'armR':(-150,0,-20),'foreL':(-70,0,0),'foreR':(-70,0,0)}
        p=pm(pm(p0,p1,a),p2,b);q=posed(p,F_('serio',expr('vazio',pal=.5),a),tuple(o),ya,t=t,wind=.4,back=.1);cy,Ic=agro(c_pe(t,pesc=(56,0,0),nuca=(30,0,0),cab=(18+6*math.sin(t*6),0,0)),(-9,0,-8),40+50*x,t,vento=.5)
        return tela(J_(arena(t),q[:3],cy,mapa_sela(Ic,nx=4)),(9-2.5*x,39-2.*x,31-1.5*x),(.6,0,2.6),42,g,t=t,ext=36,cen=(0,3,0))
    x=u-b3;z=rampa(u,e('ali'),D);o=V(.2,0,12.9);ri=(u-e('então')-.02)/.50;ri=min(1,max(0,ri));le=rampa(u,e('então')+.56,e('morava')+.16)   # o X no mapa, e os olhos no lugar vazio
    nx=4;X=V(*XM[nx],0);ms=1.62;Rm=rot('x',-74);mc=V(.0,.80,16.6);pt=lambda p:mc+Rm@(V(*p)*ms);a1=rampa(ri,0,.48);a2=rampa(ri,.52,1.);d=V(-.125,-.125,0)+V(.25,.25,0)*a1 if ri<.5 else V(-.125,.125,0)+V(.25,-.25,0)*a2;al=pt(X+d)+V(0,.16+.7*le,0)
    p=agachado(t,1.,spine=(47-31*le,0,0),head=(-16,16*math.sin(x*1.3)*le,0));H=(('R',tuple(mix(no_tronco(p,al+V(-.1,.55,-.50),tuple(o),0),(-1.0,4.9,1.75),le))),('L',tuple(mix(no_tronco(p,pt((1.0,1.25,0))+V(0,.2,-.1),tuple(o),0),(1.25,4.3,1.7),le))))
    q=posed(p,F_('serio','curioso',le),tuple(o),0,t=t,wind=.5,back=.3,hand=H,maos={'R':'pinca','L':'aberta'},pulso={'L':((.2,-.3,1),(0,-1,-.2))});m=M();W=q[3];a=palma(W,'R',.08,.40)[0];b=al if le<.02 else a+V(.05,-.55,.35);lathe(m,[(0,.12),(np.linalg.norm(b-a),.05)],'x',srgb('#2a211e'),a,align(Y_,(b-a)/np.linalg.norm(b-a)),seg=6)
    L=[arena(t),q[:3],static(m),put(mapa(1.,nx,ri if ri<1 else 1.,s=ms,t=0,sx=1.25),mc,R=Rm)];z0=rampa(u,b3,e('morava'));eye=mix(mix((3.0,7.0,27.4),(2.4,5.2,27.4),le),(.5,14.5,42),z);at=mix(mix((-.1,2.1,15.2),(-.1,5.0,12.),le),(0,9.0,0),z)
    return tela(J_(*L,cinza(t,(0,8,10),80,(26,18,26),-.4,.05,'#e8dcb8')),eye,at,48,hora_sol('arena_dia',.42),t=t,ext=24,cen=(0,3,13))
# ================= 3. um monte de gente procurando
@unico
def _mundo_caca():
    """a planicie vista de cima, com ruinas, buracos e pedras"""
    m=M();r=don.rng
    for i in range(70): a=r.uniform(0,6.28);R=14+110*r.random()**.7;rocha(m,(R*math.sin(a),-.3,R*math.cos(a)),V(1,.8,1)*r.uniform(.7,3.0),'x',PEDRA2,n=4,ns=7)
    for x,z,h in((-24,-30,9),(-20,-33,6),(30,-22,12),(34,-27,7),(-40,16,10),(44,24,8),(12,-62,13),(17,-60,8),(-14,58,9)): pillar(m,(x,-.5,z),h,1.5,RUINA,r.uniform(-5,5))
    for x,z,yw in((11.4,-17.4,-28),(-46,-44,20),(58,-50,-30)):   # paredes em que eles batem
        for k in range(4):
            for j in range(3): box(m,V(x,1.6+3.2*j-.1,z)+rot('y',yw)@V((k-1.5)*3.3+(j%2)*1.2,0,0),(3.2,3.1,1.5),'x',srgb(RUINA)*r.uniform(.78,1.05),rot('y',yw+r.uniform(-2,2)))
    return J_(relvado(190,76,('#9c9a56','#bca865','#7f8646'),21,.06),static(m),_capim(900,10,110,23,.5,1.5),horizonte(-2.,'#a08f74',260.))
def _cam3(u):
    """a camera que sobe: olho, alvo e quanto ja subiu"""
    e=em_('procurando');b1=e('tinha')-.14;b2=e('mundo')-.02;k=rampa(u,b2-.15,7.18);z=rampa(u,b1,b2);return mix(mix((-2.0,7.9,26.4),(-1.,8.5,28.),z),(4,128,62),k**1.15),mix(mix((1.55,2.9,0),(1.6,2.5,0),z),(0,0,-7),k**.8),k
def _cortado3(p,meia):
    """alguem grande na tela passaria pela borda enquanto a camera sobe?"""
    for u in np.linspace(em('procurando','mundo'),6.9,34):
        E,A,_=_cam3(u);f=A-E;f=f/np.linalg.norm(f);s=np.cross(f,(0,1,0));s/=np.linalg.norm(s);up=np.cross(s,f);d=V(p[0],4.,p[1])-E;w=d@f
        if w<2: continue
        q=w*math.tan(math.radians(23));x=(d@s)/(q*9/16);y=(d@up)/q;m=meia/(q*9/16);h=4.3/q
        if h>.155 and abs(y)<1+h and abs(abs(x)-1)<m: return True
    return False
@unico
def _lugares_caca():
    r=np.random.default_rng(14);L=[];ac=('procura','cava','risca','escuta','cava','risca','procura','cava')
    while len(L)<46:
        p=r.uniform(-1,1,2)*[66,104]+[0,-22]
        if _cortado3(p,4.6 if len(L)%6==0 or ac[len(L)%8]=='escuta' else 2.4): continue
        if (abs(p[0]-3)<17 and abs(p[1]+26)<10) or np.hypot(*p)<17 or any(np.hypot(*(p-q[0]))<(13.5 if len(L)%6==0 or k%6==0 else 9) for k,q in enumerate(L)): continue
        L.append((p,ac[len(L)%8],r.uniform(0,360)))
    return L
def s_procurando(u,D,t):
    """Ele ergue a cabeca e ve outro cavaleiro com outro mapa; depois mais um, e mais um. A camera sobe: dezenas deles, e os anos passando"""
    e=em_('procurando');b1=e('tinha')-.14;b2=e('mundo')-.02;ce=e('anos')-.25;L=[_mundo_caca()]
    if u<b1:   # ele, e o outro la atras fazendo a mesma coisa
        z=u/b1;le=rampa(u,.30,.62);vi=rampa(u,e('único')-.10,e('único')+.22);o=V(-2.3,0,8);q,W,ce_,R_=segura_mapa(idle(t,head=(24-26*le,-34*le*(1-vi)+4*vi,0),spine=(8-6*le,0,0)),F_(F_('serio','curioso',le),expr('surpreso',ab=.35),vi),tuple(o),14,t,nx=5,wind=.6,back=.4,sem=())
        f=u*6.2;c2=cacador_cavalo(1,(9.5-4.2*z,0,-15+5*z),-34,t,f);c3=cacador(0,'risca',(-1.8,0,-21),14,t);return tela(J_(*L,q,c2,c3),(.5-.5*z,7.6,26.5-1.5*z),(.1,6.3,0),48,'manha_',t=t,ext=36,cen=(0,4,0))
    k=rampa(u,b2-.15,D+.2);G_=[('cava',(-3.4,0,-8.),30,3),('escuta',(.3,0,-1.6),-78,5),('bate',(7.8,0,-15.2),152,2),('risca',(-4.9,0,-17),60,1),('procura',(2.6,0,-12.5),-30,0)]
    for a,o,y,i in G_: L.append(cacador(i,a,o,y,t))
    L.append(cacador_cavalo(4,(-1.5+5*(u-b1)*.4,0,-26),75,t,u*6.))
    q=segura_mapa(idle(t,head=(-30*k,20*math.sin(t*1.6)*(1-k)+20*math.sin(t)*k,0)),expr('surpreso',ab=.4),(3.2,0,5.),-10,t,nx=5,wind=.5,sem=());L.append(q[0])   # ele, inteiro no quadro desde o corte, e a turma atras
    if u>=b1:
        for i,(p,a,y) in enumerate(_lugares_caca()): L.append(cacador(i+3,a,(p[0],0,p[1]),y,t+i) if i%6 else cacador_cavalo(i,(p[0]+3.*math.sin(t*.5+i),0,p[1]),90 if math.cos(t*.5+i)>0 else -90,t,t*5+i))
    eye,at,k=_cam3(u);g='manha_'
    if u>ce-.1: x=rampa(u,ce,D);g=hora_sol('manha_',.17+1.55*x);g['sunc']=(1.5,1.04-.34*math.sin(x*9)**2,.66-.30*math.sin(x*9)**2,.88)   # os anos: o sol da voltas
    return tela(J_(*L),eye,at,46,limpo(.0022,g) if isinstance(g,str) else {**g,'fog':limpo(.0022,'manha_')['fog']},t=t,ext=mix(32,82,k),cen=(0,2,mix(0,-26,k)))
# ================= 4. o nome do jogo, os dezesseis e o boato
LG=[(-14.5,-25),(-4.9,-27),(4.9,-25),(14.5,-27),(-9.8,-15),(0,-16),(9.8,-15),(-14.5,-4),(-4.9,-5),(4.9,-4),(14.5,-5),(-9.8,7),(0,6),(9.8,7),(-12.7,17.5),(12.9,17.5)];L17=V(0,0,18.2)
ORD=[0,5,9,2,12,7,14,3,10,1,6,15,4,11,8,13]
@unico
def terra_mapa():
    """o mapa da terra inteira, do tamanho de uma praca (46 x 64), com montanhas em relevo de papel, rio, ponte e costa"""
    m=M();r=don.rng;c=srgb('#d9c08e');t_=srgb('#6a4a34');nx,nz=23,32
    for i in range(nx):
        for k in range(nz):
            x,z=-23+2*i,-36+2*k;bd=min(i,nx-1-i,k,nz-1-k);m.quad(V(x,0,z+2),V(x+2,0,z+2),V(x+2,0,z),V(x,0,z),c*(.72 if bd==0 else .88 if bd==1 else 1)*r.uniform(.94,1.05)*(.93 if i==11 or k==15 else 1),'x',v=.02)
    for s in(-1,1): lathe(m,[(-24,.9),(24,.9)],'x',c*.85,(0,.5,-4+s*32.6),rot('z',90),seg=10)
    def tr(P,w,cor,y=.06):
        for a,b in zip(P,P[1:]): a,b=V(a[0],y,a[1]),V(b[0],y,b[1]);d=b-a;l=np.linalg.norm(d);box(m,(a+b)/2,(l+w*.6,.06,w),'x',srgb(cor)*r.uniform(.9,1.12),align(V(1,0,0),d/l))
    co=[(21*math.cos(a)+1.3*math.sin(a*7),-4+29.5*math.sin(a)+1.2*math.cos(a*5)) for a in np.linspace(0,2*math.pi,46)];tr(co,.34,'#6a4a34');tr([(.9*x,-4+(z+4)*.93) for x,z in co][4:16],.14,'#8a6a4a')
    tr([(-1,-33),(-2.5,-24),(.5,-20),(-1,-11),(2.4,-2),(-2.4,2),(-1.5,11),(4,22),(3,25)],.75,'#8fa59c',.03);tr([(2,-10.5),(8,-9.9),(14,-10.6),(20,-9.8)],.6,'#7a5a40',.5);[box(m,(x,.25,-10.3),(.35,.6,.5),'x',t_) for x in(5,9,13,17)]
    for x,z,s in((-19,-16,1.),(-16.5,-18,.8),(18.6,-17.5,1.),(19.4,2,1.),(17.6,4,.7),(-19,5,1.),(-18,8,.8),(-5,-10.5,.7),(5.2,1.2,.7),(-5,12,.8),(-20,-30,.7),(19.6,-32,.7),(6.6,13,.7),(-7,24,.9),(7.5,24,.8),(20,12,.8)): _mesa_pedra(m,x,z,1.9*s,3.6*s,0,'#cdb384',int(x*7+z*3)%50)
    lathe(m,[(0,1.5),(1.,1.5),(1.,1.15),(3.4,.95),(3.4,1.2),(4.,1.2),(5.2,.1)],'x',c*.92,(1.8,0,-10.4),seg=8)
    for i in range(44): x,z=r.uniform(-20,20),r.uniform(-32,24);lathe(m,[(0,.42),(.9,.05)],'x',srgb('#a89a62')*r.uniform(.8,1.1),(x,0,z),seg=5)
    return static(m)
def marca(i,k,t,inc=0.,ap=1.):
    """uma marca acesa no mapa: disco, risco de luz e a figura do gigante que se levanta. k 0..1"""
    if k<=0: return None
    x,z=LG[i];b=1+.9*max(0,1-abs(k-.5)*3);h=8.2 if ORD[i] not in(4,12) else 7.4;m=M();lathe(m,[(0,1.9*min(1,k*2)),(.10,1.6*min(1,k*2))],'x',srgb('#ffb95e'),(0,.08,0),seg=18);d=lum(static(m),1.3*b);q=silhueta(ORD[i],h,.35,'#241d22',0.,'#ffc36a',1.7);a=-90+(90-inc)*livre(min(1,k*1.25))+10*math.sin(min(1,k)*math.pi)
    q=(q[0]@rot('x',a*(1 if True else -1)).T,q[1],q[2]*(.35+.65*k)*b*ap);y=3.2*(ORD[i] in(4,12))*math.cos(math.radians(inc));return put(J_(d,(q[0]+V(0,.15+y*min(1,k),0),q[1],q[2])),(x,0,z),-x*.55)
@unico
def _mesa_breu(): m=M();r=don.rng;[box(m,(-70+7*i,-1.2,-10+20*(i%2)),(6.9,1.2,190),'x',srgb('#4a3226')*r.uniform(.7,1.1)) for i in range(21)];return static(m)
def _boato(t,k,pis):
    """o decimo setimo: risco falhando, com uma interrogacao"""
    if k<=0: return None
    a=letras('?',7.2,.35,'#cfeeff',cor2='#8fe6ff');q=(a[0],mix(np.tile(srgb('#39414c'),(len(a[2]),1)),a[1],min(1,.15+pis)),np.full(len(a[2]),.05+1.35*pis));r=np.random.default_rng(int(t*24));m=M()
    for i in range(18):
        b=2*math.pi*i/18
        if r.random()<.30+.5*(1-pis): continue
        p=V(1.9*math.sin(b),.12,1.9*math.cos(b));n=V(1.9*math.sin(b+.30),.12,1.9*math.cos(b+.30));d=n-p;box(m,(p+n)/2,(.16,np.linalg.norm(d),.16),'x',srgb('#9fe9ff'),align(Y_,d/np.linalg.norm(d)))
    dx=.35*(r.random()-.5)*(1-pis);ql=(q[0]*[1,max(.02,k),1]+V(dx,.15,0),q[1],q[2]);keep=r.random(len(q[2])//4+1).repeat(4)[:len(q[2])]>.45*(1-pis);ql=tuple(x[keep] for x in ql);return put(J_(ql,lum(static(m),1.8*pis) if m.t else None),L17)
def _piscada(u,a):
    """a luz que falha: liga, tremula, apaga"""
    x=u-a
    if x<0: return 0.
    return float(np.clip(.55+.45*math.sin(x*23)*math.sin(x*7.3+1),0,1))*(0 if int(x*9)%4==3 else 1)
def s_dezesseis(u,D,t):
    """SHADOW OF THE COLOSSUS: a terra vazia, os dezesseis no mapa, o primeiro gigante de pe com a clava, e o decimo setimo, que falha"""
    e=em_('dezesseis');b1=e('um')-.14;b2=e('só')-.16;b3=e('cada')-.16;b4=e('só',1)-.14
    if u<b1:   # no alto, diante da terra inteira
        z=u/b1;q,Ic,W=a_cavalo(c_pe(t),(-2.2,0,0),158,t,'sereno',montado(t,0,head=(-6,-16,0)),vento=1.3);return tela(J_(terra_alta(t),q,nuvens(t,4,7,300,(70,120),arco=(120,240))),mix((4.5,10.5,25),(1.5,12.2,21),sm(z)),mix((.6,10.2,-20),(0,9.6,-20),sm(z)),52,limpo(.0019,'terra_'),t=t,ext=34,cen=(0,4,0))
    if u<b2:   # um pontinho atravessando o mundo
        x=u-b1;z=x/(b2-b1);f=u*14;zc=40-26*x;xc=6*math.sin(x*.5);q,Ic,W=a_cavalo(c_galope(f),(xc,0,zc),180,t,'sereno',montado(t,.6*math.sin(f+.6),spine=(22,0,0)),vento=1.1);P=lambda a:(xc,0,40-26*(a-b1))
        po_=[poeirao(V(xc,.05,40-26*((math.floor(x/.2)-i)*.2)+2.5),x-(math.floor(x/.2)-i)*.2,10,i,.24,1.,'#d8cba0',.8) for i in range(5)]
        return tela(J_(mundo_alto(t),q,*po_),mix((20,30,zc+38),(40,88,zc+70),sm(z)),mix((0,4,zc-8),(0,0,zc-60),sm(z)),50,limpo(.0019,'terra_'),t=t,ext=52,cen=(6,0,zc-20))
    if b3<=u<b4:   # o primeiro se levanta inteiro
        x=u-b3;k=rampa(x,.05,1.15);cl=rampa(x,1.02,1.50);z=x/(b4-b3);v,Iv=valus(v_ergue(k,t,cl),(0,0,-62),0,2.3,t,dirc=mix((.05,-.80,.60),(.10,-.78,.30),cl),olhos=.3+.9*rampa(x,.5,.9));rc=rampa(x,.55,1.1)
        q=posed(pm(idle(t),stance(.9,head=(-24,0,0)),.6),expr('surpreso',ab=.6),(-2.6,0,13.5-3.*rc),176,t=t,wind=1.3,back=.3);L=[planicie_v(t),v,q[:3],poeirao((-6,0,-66),x-.10,44,2,1.9,1.5,'#c9c0a0',.45),poeirao((9,0,-66),x-.78,44,5,2.0,1.5,'#c9c0a0',.45)]
        for i in range(16): r=np.random.default_rng(i);a=V(r.uniform(-32,32),0,-62+r.uniform(-10,18));y=r.uniform(40,80)*k-16*max(0,x-.3-r.uniform(0,.5))**2*2;(y>1) and L.append(put(papel_pedra(i%4),a+V(0,y,0),s=r.uniform(.6,1.8)))
        return tela(J_(*L),mix((5.0,4.8,40),(3.0,3.2,48),sm(z)),mix((.8,20,-50),(-2.5,49,-50),rampa(x,.05,1.15)),63,'terra_',t=t,ext=84,cen=(0,40,-40),shake=.20*max(0,1-abs(x-.10)/.25)+.24*max(0,1-abs(x-.80)/.25)+.05)
    L=[_mesa_breu(),terra_mapa()];lz=[(0,30,-2,1.0,.72,.46,52)]
    if u<b2+5 and u<b3:   # as dezesseis marcas, uma por uma
        a0=e('só')-.02;ps=(e('inimigos')+.12-a0)/16
        for i in range(16): k=min(1,max(0,(u-a0-i*ps)/.30));L.append(marca(i,k,t,34))
        z=rampa(u,b2,b3);q=posed(idle(t,head=(4,-18+10*math.sin(u*3),0)),expr('surpreso',ab=.35),(-1.5,0,28.0),172,t=t,wind=.2);L.append(q[:3]);return tela(J_(*L,motes(t,40,(0,8,0),(50,20,60),5,'#ffcf8a',.10,.8)),mix((2.5,56,52),(0,66,41),z),mix((0,0,0),(0,0,-1),z),50,'maparado',lz,t=t,ext=48,cen=(0,2,-2))
    x=u-b4;z=rampa(u,b4,e('existia'));z2=rampa(u,e('existia')-.1,D);a0=e('existia')+.12;ap=rampa(u,D-.62,D-.50);pi_=_piscada(u,a0)*(1-ap);ch=rampa(u,e('décimo')-.05,e('décimo')+.55)   # o boato
    for i in range(16): L.append(marca(i,1.,t,18,1-.72*ch))
    ap2=rampa(u,e('décimo')+.38,e('décimo')+.70);o=mix((-9.0,0,29.0),(-4.3,0,26.5),ch);p=pm(pm(idle(t,head=(6,-10,0)),walk(u*9),math.sin(min(1,ch)*math.pi)),stance(.5,spine=(18,0,0),head=(-4,0,0)),ch*.8);q=posed(p,F_('curioso',expr('surpreso',ab=.3),ch),tuple(o),mix(165,152,ch),t=t,wind=.25,hand=(('R',tuple(mix((-1.6,4.4,.9),(-.9,5.6,2.9),ap2))),),maos={'R':('solta','apontar',ap2)})
    L+=[_boato(t,rampa(u,a0,a0+.18),pi_),q[:3]];lz=[(0,30,-2,1.0-.45*ch,.72-.34*ch,.46-.16*ch,52),(L17[0],4.5,L17[2]+2.5,.30*pi_,.62*pi_,.85*pi_,12)]
    return tela(J_(*L,motes(t,40,(0,8,0),(50,20,60),5,'#ffcf8a',.10,.8)),mix(mix((8,32,54),(6.5,25,52),z),(5.2,12.5,48),z2),mix(mix((-1,2,2),(-1,2,8),z),(-1.9,5.0,18),z2),46,'maparado',lz,t=t,ext=48,cen=(0,2,4))
@unico
def papel_pedra(i): m=M();rocha(m,(0,0,0),(1.2,.8,1.),'x','#8c7f66',n=4,ns=7,musgo=2);return static(m)
@unico
def _terra_alta():
    """beira de um penhasco e, la embaixo, a terra inteira: a ponte comprida, mesas de pedra, lago e o templo no meio"""
    m=M();r=don.rng;c=srgb('#9a917c')
    for i in range(-7,8): x=i*5.2;rocha(m,(x+r.uniform(-.6,.6),-4.4,-9+r.uniform(-1.2,1.2)),(3.6,4.9,4.6),'x',c*r.uniform(.72,1.05),n=5,ns=8,am=.09,q=.55,musgo=.6)
    Y=-64
    for x,z,w,h in((-96,-210,40,70),(96,-240,46,92),(-150,-330,60,120),(40,-370,50,84),(150,-340,60,130),(-60,-420,60,104),(-28,-150,16,26),(70,-130,20,34)): _mesa_pedra(m,x,z,w,h,Y,'#a59a80',int(x+z)%40)
    for k,(h,w) in enumerate(((58,17),(84,11),(104,6))): box(m,(-6,Y+h/2,-262),(w,h,w),'x',srgb('#b0a78f')*(1-.05*k),tap=(.86,.86))   # a torre do templo
    for i in range(14):
        x=8+17*i;z=-262-3.5*i;box(m,(x,Y+46,z),(17.6,3.4,6),'x',srgb('#b5aa90'),rot('y',11.6));box(m,(x,Y+22,z),(3.4,46,4.6),'x',srgb('#a59a80'),tap=(.8,.8))
    return J_(static(m),put(relvado(420,60,('#a6a56a','#c2b67c','#8d935c'),31,.3,pot=1.2),(0,Y,-200)),put(relvado(26,26,('#9a9a50','#b0a25a','#7f8646'),32,.05,furo=lambda x,z:z<-9 or abs(x)>25),(0,0,0)))
def terra_alta(t): return J_(_terra_alta(),venta(_capim(260,2.,13.,33,.4,1.1),t,1.2),put(lago_(t,'#8fb0b8',60,-60,10,20),(34,-63.4,-120)))
@unico
def _mundo_alto():
    m=M();r=don.rng
    for i in range(40): a=r.uniform(0,6.28);R=r.uniform(26,190);rocha(m,(R*math.sin(a),-.4,R*math.cos(a)),V(1,.8,1)*r.uniform(1,4.5),'x',PEDRA2,n=4,ns=7)
    for x,z,w,h in((-92,-60,26,38),(96,-20,30,52),(-120,50,30,46),(84,-150,34,60),(-70,-190,30,56)): _mesa_pedra(m,x,z,w,h,-1,'#a59a80',int(x+z)%40)
    for i in range(10): box(m,(-60,8,60-30*i),(4,17,5),'x',srgb('#b0a58c'),tap=(.8,.8));box(m,(-60,17.5,45-30*i),(6.5,2.6,30.4),'x',srgb('#b5aa90'))
    for x,z,s in((30,-40,1.6),(-26,-88,1.9),(44,-96,1.5),(-34,10,1.3)): arvore_seca(m,(x,-.3,z),s,int(x)%9+10)
    return J_(static(m),relvado(330,92,('#a6a56a','#c6b87c','#8a9158'),41,.05,pot=1.15),horizonte(-2.,'#a59a84',330.))
def mundo_alto(t): return _mundo_alto()
@unico
def _planicie_v():
    return J_(relvado(160,60,('#9a9a5c','#b4a868','#7f8650'),51,.08),_capim(700,3,70,52,.5,1.4,('#9a9a5c','#b3a868','#7f8650')),horizonte(-2.,'#948c78',210.))
def planicie_v(t): return _planicie_v()
# ================= 5. o forum: quarto de hoje, a noite
MY=4.   # altura do tampo
MON=V(1.5,MY+3.55,-6.1);MLW,MLH=7.4,4.7   # centro e tamanho da tela
@unico
def _pagina(n=0):
    """pagina do forum no plano xy, MLW x MLH: cabecalho e mensagens, com o rosto de cada um em quadradinho"""
    r=np.random.default_rng(n+3);m=M();box(m,(0,0,-.03),(MLW,MLH,.02),'x',srgb('#1c2a3c'));box(m,(0,MLH/2-.42,0),(MLW,.84,.02),'x',srgb('#35648c'));L=[lum(static(m),.85)]
    L.append(put(letreiro(('CAÇADORES DE SEGREDO',),MLW*.86,.60,'#ffe9b8',1.5),(-.2,MLH/2-.42,.03)));m=M()
    for i in range(4):
        y=MLH/2-1.42-i*.98;box(m,(0,y,0),(MLW-.35,.84,.02),'x',srgb('#2a3d55'));box(m,(-MLW/2+.62,y,.02),(.60,.60,.02),'x',srgb(('#d28a4a','#6fae7c','#b46a8c','#7a8fd0','#d0b45a')[(i+n)%5]));box(m,(-MLW/2+.62,y+.02,.035),(.26,.26,.02),'x',srgb('#f4e6cf'));box(m,(-MLW/2+.62,y-.20,.035),(.42,.16,.02),'x',srgb('#f4e6cf'))
        box(m,(-MLW/2+2.0,y+.24,.02),(1.5,.13,.02),'x',srgb('#ffd58a'));[box(m,(-MLW/2+1.25+w/2,y-.02-.20*k,.02),(w,.09,.02),'x',srgb('#c9d8ea')) for k,w in enumerate(r.uniform(2.6,5.3,2))]
    L.append(lum(static(m),1.05));return J_(*L)
@unico
def _monitor5(): m=M();c=srgb('#26242c');box(m,(0,0,-.16),(MLW+.5,MLH+.5,.28),'x',c);box(m,(0,-MLH/2-.85,-.35),(1.1,1.4,.3),'x',c);box(m,(0,-3.45,-.2),(3.2,.16,1.8),'x',c*1.2);return static(m)
def monitor5(u,k=1.):
    """o monitor com a pagina rolando (centro em MON)"""
    n=int(u/1.1)%4;q=_pagina(n);return put(J_(_monitor5(),(q[0]+V(0,0,.02),q[1]*k,q[2]*k)),MON,-4)
@unico
def _lado_tv():
    """a outra parede do quarto: televisao de tubo no caixote, videogame, cama, cartaz com um gigante e o mapa do jogo cheio de alfinetes. Parede em z=+14"""
    m=M();r=don.rng;p=srgb('#565078');box(m,(0,13,14.3),(46,28,.6),'x',p);box(m,(0,.7,13.9),(46,1.4,.3),'x',srgb('#463f58'));[box(m,(s*20,13,4),(.6,28,28),'x',p*.9) for s in(-1,1)]
    for i in range(-10,11): box(m,(i*2.,-.2,12),(1.94,.4,8),'x',srgb('#6a4836')*r.uniform(.78,1.10))
    box(m,(6.8,1.5,11.2),(8.6,3.,4.2),'x',srgb('#7a5236'));box(m,(6.8,1.5,9.05),(7.6,2.1,.1),'x',srgb('#3a2a20'));box(m,(-8.6,1.6,9.6),(9.,1.8,7.6),'x',srgb('#6a4a34'));box(m,(-8.6,2.9,9.6),(8.6,1.2,7.3),'x',srgb('#4a5a7a'));box(m,(-8.6,3.8,12.2),(6.4,1.0,2.0),'x',srgb('#d8cfc0'))
    box(m,(-7.6,14.2,13.9),(6.4,8.6,.1),'x',srgb('#d9c79c'));[box(m,(-7.6+3.4*a,14.2+4.5*b,13.8),(.5,.5,.1),'x',srgb('#b0322a')) for a,b in((-1,1),(1,1),(1,-1),(-1,-1))];box(m,(6.9,14.6,13.9),(7.6,6.,.1),'x',srgb('#e0d2aa'))
    L=[static(m),put(tv_tubo(),(6.0,3.,11.8),180),put(videogame('#3a3a44'),(8.0,3.,9.35),186,.62),put(silhueta(0,7.4,.05,'#3a3142',0.,'#3a3142',0),(-7.6,10.6,13.8),180),put(J_(_mapa_b(),),(6.9,14.6,13.78),180,2.)]
    a=M();r=np.random.default_rng(3)
    for i in range(13): x,y=r.uniform(-3.2,3.2),r.uniform(-2.3,2.3);lathe(a,[(0,.16),(.14,.13)],'x',srgb(('#c8382c','#3c7ab0','#d8a83a')[i%3]),(6.9+x,14.6+y,13.7),rot('x',-90),seg=7)
    return J_(*L,static(a))
def _mapa_b(): return mapa(1.,9)
CAD=V(-1.5,0,-.7)   # a cadeira dele
def _sentado5(t,**a): return pes_no_chao({'bob':-1.0,'spine':(6,0,0),'head':(0,0,0),'armL':(-28,0,6),'armR':(-28,0,-6),'foreL':(-52,0,0),'foreR':(-52,0,0),**a},tuple(CAD),180,.8,2.0)
@unico
def _cadeira5(): m=M();c=srgb('#3c4658');box(m,(0,3.15,.2),(3.0,.45,2.9),'x',c);box(m,(0,5.3,-1.45),(2.8,3.0,.4),'x',c*1.1,rot('x',-7));lathe(m,[(.4,.22),(3.,.18)],'x',srgb('#22222a'),seg=7);[box(m,rot('y',72*i)@V(0,.35,1.0),(.3,.25,2.0),'x',srgb('#22222a'),rot('y',72*i)) for i in range(5)];return static(m)
def quarto5(t,u,lado=0,tela_=1.):
    """o quarto do cacador. lado 0: a mesa com o computador, debaixo da janela; 1: a parede da televisao de tubo"""
    L=[tampo((.3,0,-5.3),13.,4.2,MY,'#74503a'),monitor5(u,tela_) if lado==0 else None,put(teclado('#2b2a33'),(.6,MY,-3.95),0,.82),put(_cadeira5(),tuple(CAD),180)]
    if lado==0: L.insert(0,quarto_fundo(23.3,0))
    else: L[0:0]=[_lado_tv(),put(J_(tela_tubo(.9+.25*math.sin(t*19)*math.sin(t*7),'#7fa8c8')),(6.0,3.,11.8),180)]
    return J_(*L)
LZ5=lambda t,k=1.:[(MON[0],MON[1]-.3,MON[2]+3.0,.46*k,.66*k,.96*k,14),(-9,13,4,.30,.22,.16,20),(7,10,8,.26,.30,.42,14)]
def _jato(t,x,n,alvo,seed=0,vel=1.15,de=None):
    """folhas que saem da tela e voam ate as pilhas. x: segundos desde a primeira; n por segundo"""
    L=[];T=1/vel
    for i in range(int(max(0,(x-T)*n)),int(x*n)+1):
        k=(x-i/n)*vel
        if not 0<k<1: continue
        r=np.random.default_rng(i+seed*997);p0=MON+V(r.uniform(-3,3),r.uniform(-1.8,1.8),.2) if de is None else V(*de);p1=V(*alvo(i,r));pm_=(p0+p1)/2+V(r.uniform(-3,3),r.uniform(3,7.5),r.uniform(1,4));L.append(put(folha(i%6),poly([p0,pm_,p1],k),s=mix(.55,1.1,min(1,k*3)),R=eul(*(r.uniform(-60,60,3)*min(1,k*2)+V(70*k,r.uniform(0,360),40*k)))))
    return J_(*L) if L else None
PI5=[(-7.6,-5.6),(8.8,-5.8),(-9.8,-.6),(-6.8,2.2),(6.6,-.4),(9.6,-2.0),(12.6,-3.4),(-11.4,-4.6),(11.4,1.4),(-10.6,4.2)]
def _pilhas5(k,teto=20.):
    L=[]
    for i,(x,z) in enumerate(PI5):
        q=min(1,max(0,k*1.5-.05*i));h=teto*(.72+.28*((i*37)%10)/10)*q;n=int(h/.16)
        if n>0: L.append(put(_corta(pilha_f(130,i),n),(x,0,z)))
    return J_(*L) if L else None
def _corta(q,n): k=12*n;return q[0][:k],q[1][:k],q[2][:k]
def _rolo_p(u,a,b,eixo,t,fim=0.):
    """o pergaminho: sai da tela, passa por cima e se enrola nele, dos pes ao pescoco. a, b: comeco e fim; eixo: onde ele esta de pe"""
    E=V(*eixo);P=[];S=[];v=5.;N=int(v*26);r0=2.05
    Q=[MON+V(0,0,.2),MON+V(-.6,2.2,3.5),E+V(5.2,8.6,2.6),E+V(4.4,3.0,3.0),E+V(1.97,1.0,1.54)];k=rampa(u,a,a+.95);n1=34;n1_=int(n1*min(1,k*1.0))
    for i in range(n1_+1): P.append(poly(Q,i/n1)+V(0,.25*math.sin(t*3+i*.3),0));S.append(V(0,1,0))
    w=rampa(u,a+.75,b)
    if w>0:
        for i in range(1,int(N*w)+1): f=i/26;ang=math.radians(52)+f*2*math.pi;y=1.0+5.3*(i/N);R=r0+.10*math.sin(f*9)+.45*max(0,1-i/12);P.append(E+V(R*math.sin(ang),y,R*math.cos(ang)));S.append(V(0,1,0))
    return fita_papel(P,1.75,'#eadcb4',True,S) if len(P)>2 else None
def s_forum(u,D,t):
    """Quarto de hoje, a noite. As mensagens saem da tela como folhas e empilham ate o teto; uma e um pergaminho tao comprido que ele se enrola nele"""
    e=em_('forum');b1=e('e_',0) if False else e('chamavam')-.32;b2=e('quase')-.16;b3=e('um')-.14;b4=e('isso')-.14;tc=lambda n:.12*max(0,math.sin(t*15+(1.7 if n=='L' else 0)))
    if u<b2:
        dig=_sentado5(t,head=(-4,-14+5*math.sin(u*2),0));HD=(('R',(-.62,5.1+tc('R'),2.35)),('L',(.62,5.1+tc('L'),2.35)));kd=dict(sem=('sword',),maos='solta',pulso={'L':((-.1,-.25,1),(0,-1,-.2)),'R':((.1,-.25,1),(0,-1,-.2))},wind=.08)
    if u<b1:   # por cima do ombro: a pagina do forum
        z=u/b1;q=posed(dig,'curioso',tuple(CAD),180,t=t,hand=HD,**kd);return tela(J_(quarto5(t,u),q[:3],put(pilha_f(14,2,1.9),(-4.6,MY,-5.2)),motes(t,18,(0,9,0),(14,10,8),3,'#c8d0ff',.035,.2,.8)),mix((4.6,10.6,15.0),(4.0,9.2,9.6),sm(z)),mix((.0,8.0,-6),(.9,7.6,-6),sm(z)),48,'quarto_n',LZ5(t),t=t,ext=20,cen=(0,6,-2))
    if u<b2:   # o rosto dele, na luz da tela; atras, a televisao de tubo
        x=u-b1;z=x/(b2-b1);fe=rampa(u,e('caçadores')-.1,e('caçadores')+.2);p=_sentado5(t,spine=(13+3*fe,0,0),head=(-2,8*math.sin(x*2.3),3*math.sin(x*1.7)));q=posed(p,F_('curioso',expr('feliz',ab=.25),fe),tuple(CAD),180,t=t,hand=HD,**kd);L=[quarto5(t,u,1),q[:3]]
        for i,(a,lx) in enumerate(((.45,3.0),(.95,3.8),(1.40,2.8),(1.80,3.5))):   # as primeiras mensagens passam voando
            k=(x-a)/1.1
            if 0<k<1.3: L.append(put(folha(i),poly([MON+V(lx*.95,.6,.5),V(lx*1.12,10.4-i*.4,-1.5),V(lx*1.9,5.5,5),V(lx*2.,.3,8)],min(1,k)),s=1.05,R=eul(-20+120*k,160+60*k*(-1)**i,20*math.sin(k*6))))
        return tela(J_(*L),mix((-5.0,9.3,-17.5),(-4.4,9.1,-15.0),sm(z)),mix((.25,7.3,0),(.0,7.2,0),sm(z)),44,'quarto_n',LZ5(t,1.15),t=t,ext=20,cen=(0,6,2))
    if u<b3:   # quase seis mil mensagens
        x=u-b2;z=x/(b3-b2);k=rampa(x,.05,b3-b2-.15);p=_sentado5(t,spine=(-7,0,0),head=(-20,16*math.sin(x*4),0));q=posed(p,expr('surpreso',ab=.75),tuple(CAD),180+34*rampa(x,0,.4),t=t,wind=.5,sem=('sword',),hand=(('R',(-1.9,6.6,1.0)),('L',(1.9,6.6,1.0))),maos='aberta',pulso={'L':((.1,1,.1),(0,0,1)),'R':((-.1,1,.1),(0,0,1))});al=lambda i,r:(PI5[i%10][0]+r.uniform(-.5,.5),.3+19*k*r.uniform(.5,.95),PI5[i%10][1])
        return tela(J_(quarto5(t,u),q[:3],_pilhas5(k),_jato(t,x+.5,62,al)),mix((6.2,8.6,15),(3.4,13.5,23.5),sm(z)),mix((.2,7.2,-3),(0,9.4,-3),sm(z)),54,'quarto_n',LZ5(t,1.3),t=t,ext=26,cen=(0,8,0),shake=.07)
    E=V(-.6,0,3.4);en=rampa(u,b3+.72,b4-.25);eb=e('livro')
    if u<b4:   # o pergaminho sem fim
        x=u-b3;z=x/(b4-b3);gi=48-390*en;ab=mix(.55,.25,en);p=pm(idle(t,head=(-14,0,0)),idle(t,spine=(0,0,4*math.sin(u*9)),head=(-4,0,6*math.sin(u*9)),armL=(-2,0,3),armR=(-2,0,-3),foreL=(-10,0,0),foreR=(-10,0,0)),en);q=posed(p,F_(expr('curioso',ab=.2),expr('surpreso',ab=.5),rampa(u,b3+.6,b3+1.2)),tuple(E),gi,t=t,wind=.3,sem=('sword','cape') if en>.02 else ('sword',))
        return tela(J_(quarto5(t,u),_pilhas5(1.),q[:3],_rolo_p(u,b3-.05,b4-.25,E,t)),mix((-5.4,8.4,19.5),(3.2,7.9,18.),sm(z)),mix((.4,7.6,0),(-.4,6.0,2.4),sm(min(1,z*1.3))),50,'quarto_n',LZ5(t,1.1)+[(1,11,12,.46,.38,.30,13)],t=t,ext=24,cen=(0,7,0))
    x=u-b4;pu=max(0,math.sin(max(0,u-eb+.10)*13))*.55*(eb-.10<u<eb+.38);to=rampa(u,eb+.42,eb+.80)   # enrolado ate o pescoco: pula de raiva e tomba
    q=posed(idle(t,spine=(0,0,3*math.sin(u*8)*(1-to)),head=(-6,0,5*math.sin(u*8)*(1-to)),armL=(-2,0,3),armR=(-2,0,-3),foreL=(-10,0,0),foreR=(-10,0,0)),F_(None if False else 'bravo',expr('surpreso',ab=.6),to),(0,0,0),6,t=t,sem=('sword','cape'));r=_rolo_p(99,0,1,(0,0,0),t);n=34*6;r=tuple(a[n+6:] for a in r);B=J_(q[:3],r);tb=86*to**1.7-9*max(0,u-eb-.80)*0;B=xf(B,rot('z',-tb),tuple(E+V(0,pu+.9*math.sin(math.pi*to)*.6+1.9*to,0)))
    po_=poeirao(E+V(4,.1,0),u-eb-.78,16,3,.3,.8,'#d8cdb4',.6);z=x/(D-b4)
    return tela(J_(quarto5(t,u),_pilhas5(1.),B,po_,_jato(t,u-eb-.78,26,lambda i,r:(E[0]+r.uniform(-7,9),.2,E[2]+r.uniform(-4,5)),5,1.3,E+V(4.5,1.,0)) if u>eb+.78 else None),mix(mix((1.4,7.6,15.4),(1.0,7.3,16.4),sm(z)),(3.4,8.4,25.5),to),mix((-.5,6.9,3),(4.1,4.2,3),to),mix(48,54,to),'quarto_n',LZ5(t)+[(1,10,12,.52,.42,.32,13)],t=t,ext=22,cen=(0,6,0),shake=.12*(pu>0)+.3*max(0,1-abs(u-eb-.80)/.12))
# ================= 6. as tres tentativas
@unico
def _praia():
    m=M();r=don.rng
    for i in range(34): a=r.uniform(0,6.28);R=r.uniform(9,80);rocha(m,(R*math.sin(a),-.2,R*math.cos(a)),V(1,.6,1)*r.uniform(.3,2.0),'x','#b39a78',n=4,ns=7,musgo=2)
    for i in range(30): a=r.uniform(0,6.28);R=r.uniform(5,40);tufo(m,(R*math.sin(a),-.1,R*math.cos(a)),r.uniform(.4,1.0),'x','#b8ab68',3)
    return J_(static(m),relvado(150,64,('#e0c68e','#ecd6a2','#d2b47c'),61,.10),horizonte(-4.,'#b39c7c',190.))
def praia(t): return J_(_praia(),)
@unico
def _margem():
    """a beira do lago: capim em z<0, areia na borda e a agua de z=1.5 para a frente"""
    m=M();r=don.rng
    for i in range(26): x=-30+2.4*i;rocha(m,(x+r.uniform(-.5,.5),-.55,1.6+r.uniform(-.5,.6)),(1.7,.75,1.1),'x','#8d8672',n=4,ns=7,musgo=.5)
    for i in range(50): rocha(m,(r.uniform(-60,60),-.3,-r.uniform(4,70)),V(1,.7,1)*r.uniform(.4,2.4),'x',PEDRA2,n=4,ns=7)
    for x,z,s in((-16,-22,1.3),(21,-30,1.6),(9,-48,1.4)): arvore_seca(m,(x,-.3,z),s,int(abs(x)))
    return J_(static(m),relvado(150,64,('#8d9050','#a6a05c','#75803f'),71,.08,furo=lambda x,z:z>2.2),_capim_z(),horizonte(-3.,'#8f8774',170.))
@unico
def _capim_z(): q=_capim(900,1,60,73,.5,1.4,('#8d9050','#a8a260','#6f7a3c'));k=q[0][...,2].max(1)<.6;return q[0][k],q[1][k],q[2][k]
@unico
def _paredao(): return J_(beirada(23.,40.),relvado(150,60,('#a39a5c','#b8a868','#87884e'),81,.08,furo=lambda x,z:z<-3),horizonte(-3.,'#9c7f6c',190.))
def _balde_na(W,n,gira=0,cheio=0.,R0=None):
    """o baldinho pendurado na mao"""
    c,_=palma(W,n,.12);R=(np.eye(3) if R0 is None else R0)@rot('x',gira);q=balde();L=[(q[0]*.82@R.T+c,q[1],q[2])]
    if cheio>0: m=M();lathe(m,[(-.92,.68),(-.90,.0)],'x',srgb('#5fa8c4'),seg=11);w=static(m);L.append((w[0]*.82@R.T+c,w[1],np.full(len(w[2]),.25)))
    return J_(*L)
@unico
def _monte_areia(): m=M();rocha(m,(0,0,0),(1.9,.75,1.6),'x','#d2b27a',n=4,ns=9,musgo=2);[rocha(m,(1.9*math.sin(a),0,1.6*math.cos(a)),(.5,.35,.5),'x','#dcc08a',n=3,ns=6,musgo=2) for a in np.linspace(0,6,9)];return static(m)
def s_tentativas(u,D,t):
    """Tres tentativas: a espada na areia (sai um caranguejo), o baldinho no lago (que continua igual) e o cavalo de trampolim (ele fica pendurado, e o cavalo vai embora)"""
    e=em_('tentativas');b1=e('teve')-.16;b2=e('teve',1)-.16;b3=e('gente')-.34
    if u<b1:   # a expedicao, com tudo o que tinha em casa
        z=u/b1;f=u*8.4;o=V(-.3,0,-6+8.2*u);p=walk(f,1.,spine=(2,6*math.sin(f),0),head=(-4,-5*math.sin(f),0));q=posed(p,'confiante',tuple(o),0,t=t,wind=.6,back=.4,hand=(('L',(1.35,6.5,1.25)),('R',(-1.75,4.0,.5+.5*math.sin(f)))),maos={'L':'punho','R':'punho'},pulso={'L':cabo('L',(.35,.75,-.75),(0,-.4,1))});c,_=palma(q[3],'L',.12);d=V(.30,.72,-.62);d/=np.linalg.norm(d)
        L=[praia(t),q[:3],put(_pa_g(),c+d*.9,R=align(Y_,d)@rot('y',90)),_balde_na(q[3],'R',16*math.sin(f+.6)),cacador(1,'procura',o+V(-4.3,0,-9.0),4,t),cacador(5,'risca',o+V(4.6,0,-9.5),-6,t)];return tela(J_(*L),mix((-2.8,4.6,13.5),(-1.6,5.4,19.5),sm(z)),(0,6.0,o[2]),46,'praia_',t=t,ext=30,cen=(0,3,o[2]-3))
    if u<b2:   # a espada na areia
        x=u-b1;fi=e('espetar')+.16;k=rampa(u,fi-.55,fi-.16);en=rampa(u,fi-.13,fi);su=e('especial')+.10;ca=e('espada')+.16;cr=rampa(u,ca,ca+.20);sus=rampa(u,su,su+.14);o=V(0,0,0)
        h=mix(mix((-.1,5.4,2.0),(0,6.7,2.35),k),(0,4.15,2.05),en);bl=mix(mix((-.2,-.9,.35),(0,-1,.16),k),(0,-1,.10),en);bl=V(*bl)/np.linalg.norm(bl);tr_=.06*math.sin(u*60)*max(0,1-(u-fi)/.3)*(u>fi)
        p=pm(pm(idle(t),stance(.6,spine=(-8,0,0),head=(-4,0,0)),k),stance(.9,.35,spine=(22,0,0),head=(10,0,0)),en);p=pm(p,stance(.5,0,spine=(-10,0,0),head=(-12,-8,0)),sus)
        if sus<.5: q=posed(p,F_('determinado','curioso',rampa(u,ca+.05,ca+.3)),tuple(o+V(0,0,-.0)),0,t=t,wind=.5,sword=(tuple(h+V(tr_,0,0)),tuple(bl),180));B=q[:3];guarda['s']=None
        else: q=posed(p,expr('surpreso',ab=.9),tuple(o+V(0,.5*math.sin(min(1,(u-su-.05)/.25)*math.pi),-.9*sus)),0,t=t,wind=.6,sem=('sword',),hand=(('L',(1.9,6.9,1.2)),('R',(-1.9,6.9,1.2))),maos='aberta');B=J_(q[:3],_espada_fincada())
        L=[praia(t),B,poeirao((0,0,2.9),u-fi,16,3,.16,.8,'#dcc08a',.6)]
        if u>fi: L.append(put(_monte_areia(),(.3,-.2,3.3),0,(.25+.75*rampa(u,ca-.55,ca))*(1+.05*math.sin(u*50)*(u<ca))))
        if cr>0: y=.45+1.5*math.sin(min(1,(u-ca)/.34)*math.pi)*(u<ca+.34);fg=rampa(u,su+.45,b2);L.append(caranguejo(t,(1.9+5.*fg,y*(1-fg)+.0,3.7),-8,.80,garra=rampa(u,ca+.1,ca+.35)*(1-.5*fg),anda=u*22*(fg>0)))
        br=max(0,1-abs(u-e('especial')-.12)/.3);L.append(brilhinho(V(.1,3.3,2.8),br,(3,6,16),1.4));z=x/(b2-b1);return tela(J_(*L),mix((4.2,5.6,16.5),(3.0,4.6,14.0),sm(z)),mix((0,5.6,.5),(.35,4.0,1.4),rampa(u,fi-.1,ca+.2)),48,hora_sol('praia_',.07),t=t,ext=20,cen=(0,3,1),shake=.16*max(0,1-abs(u-fi-.03)/.15))
    if u<b3:   # o lago e o baldinho
        x=u-b2;lg=rampa(u,e('achar')-.15,b3-.12);cy=x*1.95;c=cy%1;ab=rampa(c,0,.30)*(1-rampa(c,.34,.62));jo=rampa(c,.40,.66)*(1-rampa(c,.84,1.));pa=rampa(u,e('fundo')-.25,e('fundo')+.05);ab*=1-pa;jo*=1-pa
        p=pm(pm(stance(.7,head=(0,0,0)),stance(1.,.5,spine=(44,0,0),head=(-16,0,0)),ab),stance(.6,0,spine=(-12,-20,0),head=(-4,8,0)),jo);H=mix(mix((-.3,4.5,2.1),(-.35,3.7,2.3),ab),(-1.5,7.9,.3),jo);H=mix(H,(-.5,5.3,2.1),pa);o=V(0,0,.1);q=posed(p,F_('determinado',expr('ironico'),pa),tuple(o),0,t=t,wind=.3,sem=('sword',),hand=(('R',tuple(H)),('L',tuple(H+V(.95,-.1,0)) if jo<.5 else (1.5,4.8,1.6))),maos={'R':'punho','L':'aberta'});L=[_margem(),put(lago(t,-190,190,1.2,150,'#4f93a8',((0,0,2.6),(c-.25)/1.95) if .25<c else None,46,54),(0,-.55,0)),q[:3],_balde_na(q[3],'R',60*ab-105*jo,1. if .30<c<.50 and pa<.1 else 0.)]
        for i in range(2):   # agua que voa por cima do ombro
            b=(math.floor(cy)-i+.52)/1.95;k=x-b
            if 0<k<.8 and b<e('fundo')-.3-b2: s=burst((-.8,8.2,-1.6),k,46,'#8fd0e4',i+50+int(b*9),8,.34,.8);L.append((s[0]+V(0,2.*k,-7*k),s[1],np.full(len(s[2]),.5)))
        return tela(J_(*L),mix((-2.6,5.4,15.5),(-6,40,92),lg**1.3),mix((0,4.9,0),(0,0,16),lg),50,limpo(.0030,'terra_'),t=t,ext=mix(24,60,lg),cen=(0,2,mix(2,14,lg)))
    x=u-b3;pu=e('trampolim')-.08;ag=pu+.52;LD=V(0,23.,1.9);bR=rampa(u,ag,ag+.05);z0=40.;f=u*14   # o cavalo de trampolim
    zc=lambda s:5.6+max(0,(pu-.10-s))*24.;ir=rampa(u,ag+.15,ag+.75);zv=zc(u)+6.6*max(0,u-ag-.35);yw=180-165*rampa(u,ag+.15,ag+.95)
    if u<pu: ps=c_galope(f,1-.55*rampa(u,pu-.45,pu))
    else: ps=pmb(pmb(pmb(c_galope(f,.45),{**c_lanca(.45),'corpo':(-10,0,0)},rampa(u,pu,pu+.16)),c_pe(t),rampa(u,pu+.1,pu+.5)),c_passo(u*8.2,1.),ir)
    sb=rampa(u,pu-.95,pu-.50);ba=math.sin(f+.6)
    if u<pu:   # de pe em cima da sela
        cv,Ic=agro(ps,(0,0,zc(u)),180,t,vento=1.);p=pm(montado(t,.8*ba,spine=(22,0,0)),stance(.8,.5,spine=(20,0,0),head=(-22,0,0),thighL=(-62,0,10),shinL=(66,0,0),thighR=(-20,0,-10),shinR=(64,0,0)),sb);q=posed(p,F_('determinado',expr('bravo',ab=.5),sb),(0,0,0),0,t=t,wind=1.2,back=1.4,hand=tuple((n,tuple(mix((s*.5,4.9,2.35),(s*2.2,6.2,.4+.3*ba),sb))) for n,s in(('L',1),('R',-1))),maos='aberta' if sb>.5 else 'segurar',sem=('sword',))
        if sb<=0: hs=[sela_mundo(palma(q[3],n,.12)[0],Ic) for n in 'LR'];L=[na_sela(q[:3],Ic),redeas(Ic,hs,t,.2)]
        else: L=[na_sela(q[:3],Ic,dy=5.3*sb-.1),redeas(Ic,[Ic['g']('corpo',(s*.5,8.9,.9)) for s in(1,-1)],t,.5)]
        P=lambda a:(0,0,zc(a));L+=[cv,mapa_sela(Ic,nx=4)];k=[poeirao(V(0,.05,zc((math.floor(u/.2)-i)*.2)+2.6),u-(math.floor(u/.2)-i)*.2,12,i,.24,1.,'#d8b98c',.8) for i in range(5)];L+=k
    else:
        cv,Ic=agro(ps,(1.6*ir,0,zv),yw,t,vento=.5);L=[cv,mapa_sela(Ic,nx=4),redeas(Ic,[Ic['g']('corpo',(s*.5,8.9,.9)) for s in(1,-1)],t,.5)];g=min(1,(u-pu)/(ag-pu));alvo=LD+V(0,-8.42,1.0);ini=V(0,9.6,zc(pu)+.2)
        if g<1: p=pm(stance(.8,.5,spine=(20,0,0),head=(-22,0,0),thighL=(-62,0,10),shinL=(66,0,0),thighR=(-20,0,-10),shinR=(64,0,0)),{'bob':0,'spine':(-8,0,0),'head':(-18,0,0),'armL':(-168,0,6),'armR':(-168,0,-6),'foreL':(-10,0,0),'foreR':(-10,0,0),'thighL':(-50,0,8),'shinL':(60,0,0),'thighR':(16,0,-8),'shinR':(30,0,0)},rampa(g,0,.35));q=posed(p,expr('bravo',ab=.6),tuple(mix(ini,alvo,g)+V(0,3.2*math.sin(math.pi*g)*(1-.3*g),0)),180,t=t,wind=1.3,back=.8+.6*(1-rampa(g,0,.35)),hand=tuple((n,tuple(mix((s*2.2,6.2,.4+.3*ba),(s*1.3,8.66,.45),rampa(g,0,.42)))) for n,s in(('L',1),('R',-1))),maos='aberta',sem=('sword',));L.append(q[:3])
        else:
            y=u-ag;c=math.sin(u*9)*(1-.45*rampa(y,.7,1.5));es=rampa(u,e('onde')+.25,e('onde')+.50)*(1-rampa(u,e('onde')+1.0,e('onde')+1.35));ol=rampa(y,.35,.65);sw=7*math.sin(y*6.5)*math.exp(-y*1.3);p=idle(t,root=(sw*.6,0,2.0*math.sin(y*3.3)),spine=(-4,0,0),head=(-8+16*ol,-74*ol,0),thighL=(-22-26*c,0,8),shinL=(44+20*c,0,0),thighR=(-22+26*c,0,-8),shinR=(44-20*c,0,0))
            mv=alvo+V(0,-.35*math.sin(min(1,y/.2)*math.pi)*(y<.2),0);H=[('L',no_tronco(p,LD+V(-1.95,.10,.42),tuple(mv),180)),('R',no_tronco(p,mix(LD+V(1.95,.10,.42),LD+V(2.4,-1.9+.3*math.sin(u*22),2.1),es),tuple(mv),180))];q=posed(p,F_(expr('surpreso',ab=.3),expr('medo',ab=.5),max(es,rampa(y,.7,1.0)*.7)),tuple(mv),180,t=t,wind=.4,back=.3,hand=tuple(H),maos={'L':'garra','R':('garra','aberta',es)},sem=('sword',));L.append(q[:3])
        L.append(poeirao((0,.05,zc(pu)),u-pu,20,7,.34,1.1,'#d8b98c',.7))
    L.append(_paredao());z=rampa(u,pu-.15,ag+.1);z2=rampa(u,ag+.35,D);eye=mix(mix((25.,7.6,zc(u)*.72+8.5),(24.,15.5,14.),z),(19.5,17.5,9.5),z2);at=mix(mix((0,10.4,zc(u)+.6),(0,16.6,3.4),z),(.2,15.2,3.6),z2)
    return tela(J_(*L),eye,at,mix(50,58,z2),hora_sol('entardecer_',.21),t=t,ext=40,cen=(0,11,8),shake=.14*max(0,1-abs(u-ag-.04)/.15))
guarda={}
@unico
def _pa_g(): m=M();lathe(m,[(-3.0,.12),(2.6,.12)],'x','wood',seg=6);box(m,(0,-3.05,0),(1.0,.18,.18),'x','wood');box(m,(0,3.4,0),(1.1,1.8,.16),'x',srgb('#9a9793'),tap=(.7,1));return static(m)
@unico
def _espada_fincada():
    """a espada dele em pe, fincada na areia, no lugar em que ele largou"""
    from gigantes import _lamina
    q=_lamina();return q[0]@np.array([[1,0,0],[0,-.96,-.28],[0,.28,-.96]])+V(0,3.128,1.829),q[1],q[2]
# ================= 7. a represa atras do pano
@unico
def _palco():
    """o chao do mundo ate a borda (z=0), com a espessura de terra aparecendo do lado de fora"""
    m=M();r=don.rng
    for i in range(-9,10): box(m,(i*4,-1.4,-.1),(3.96,2.4,1.2),'x',srgb('#6a5236')*r.uniform(.75,1.15));[spike(m,(i*4+r.uniform(-1.5,1.5),-2.4,-.1),(i*4+r.uniform(-1.5,1.5),-4.2-2*r.random(),-.1),.35,'x',srgb('#5a4430'),5) for _ in range(2)]
    return static(m)
@unico
def _chao_borda(): return J_(relvado(60,50,('#a39a4c','#b3a658','#8a8a46'),91,.05,furo=lambda x,z:z<.1),_frente(_capim(420,2,46,93,.4,1.1,('#a39a4c','#b8a95c','#808440'))))
def _frente(q): k=q[0][...,2].min(1)>.9;return q[0][k],q[1][k],q[2][k]
def s_represa(u,D,t):
    """Ele empurra a borda do mapa como um pano de cenario e enfia a cabeca. Do outro lado, no mar e na nevoa, a represa. Ele volta, olha para a camera, e enfia de novo"""
    e=em_('represa');b1=e('fora')-.16;b2=e('tinha')-.14;c2=e('gigante')-.30;c3=e('mas')-.20;b3=e('nada')-.34;L=[_chao_borda()]
    if u<b1:   # ele se encosta no horizonte, e o horizonte balanca
        en=rampa(u,e('acharam')-.30,e('acharam')+.02);sus=rampa(u,e('acharam')+.06,e('acharam')+.26);on=max(0,1-abs(u-e('acharam')-.25)/.75)*(u>e('acharam')-.1);o=V(-2.6-.7*en,0,mix(5.4,2.4,en))
        p=pm(pm(walk(u*8,.5*(1-en)),idle(t,spine=(-9,0,4),head=(2,0,0),thighL=(-14,0,4),shinL=(6,0,0),thighR=(-4,0,-4)),en),idle(t,spine=(-3,24,0),head=(-4,34,0)),sus);q=posed(p,F_('ironico',expr('surpreso',ab=.45),sus),tuple(o),0,t=t,wind=.4,hand=(('L',tuple(mix((1.5,4.4,1.6),(1.9,6.6,-.3),en))),('R',tuple(mix((-1.3,5.4,1.9),(-1.3,5.0,2.0),en)))),maos='aberta',sem=('sword',))
        L+=[pano_mundo(t,0.,on,emp=(-3.2,6.0,.9*en)),q[:3]];z=u/b1;return tela(J_(*L),mix((3.4,9.4,33.),(.6,8.2,24.),sm(z)),mix((.4,10.4,0),(-1.4,8.2,0),sm(z)),48,limpo(.0016,'terra_'),t=t,ext=26,cen=(0,6,3))
    def curva(k,y=0.,lado=1):   # o corpo dobrado para a frente, entrando pelo vao
        return pm(stance(.5,head=(-4,0,0)),stance(.9,.3,spine=(50,0,0),head=(-44,y,0)),k)
    if u<b2:   # empurra a borda e enfia a cabeca
        ab=rampa(u,b1+.10,b1+.80);k=rampa(u,b1+1.0,b1+1.50);an=rampa(u,b1,b1+.45);o=V(mix(.5,1.15,k),0,mix(mix(4.6,3.3,an),1.0,k));p=pm(walk(u*8,.6*(1-an)),curva(k),an);H=(('R',no_tronco(p,V(mix(1.2,4.2,ab),7.0,mix(.5,-.6,ab)),tuple(o),180)),('L',no_tronco(p,V(-1.5,6.0,.55),tuple(o),180)))
        q=posed(p,'curioso',tuple(o),180,t=t,wind=.3+.7*ab,back=.2+.5*ab,hand=H,maos='aberta',pulso={'L':((0,.9,.4),(0,0,1)),'R':((-.4,.6,.5),(-.6,0,.8))},sem=('sword',));L+=[pano_mundo(t,ab,.25*ab),q[:3],mar_n(t),_palco()];z=(u-b1)/(b2-b1);lz=[(1.4,6.5,-1.2,.9*ab,1.2*ab,1.25*ab,8)]
        return tela(J_(*L,motes(t,40,(.8,7,2),(5,9,8),4,'#e6f2f2',.05,.3,1.2) if ab>.3 else None),mix((-13.,8.8,13.5),(-11.5,7.6,5.8),sm(z)),mix((.6,6.8,1),(1.2,6.2,.4),sm(z)),48,limpo(.0016,'terra_'),lz,t=t,ext=24,cen=(0,6,2))
    if u<b3:
        W2=V(-34,0,-250);rp=put(represa(),tuple(W2),8);o=V(1.15,0,1.0);ol=rampa(u,b2+.35,b2+.75);cl=limpo(.0019,'mar_nevoa')
        if u<c2:   # do outro lado do pano: so a cabeca aparece
            p=curva(1.,-16+30*ol);q=posed(p,F_('curioso',expr('surpreso',ab=.6),ol),tuple(o),180,t=t,wind=.8,back=-.3,hand=(('R',no_tronco(p,V(4.2,7.0,-.6),tuple(o),180)),('L',no_tronco(p,V(-1.5,6.2,.1),tuple(o),180))),maos='aberta',sem=('sword',));z=(u-b2)/(c2-b2)
            return tela(J_(pano_mundo(t,1.,.25,atras=True),_palco(),mar_n(t),q[:3]),mix((-5.4,8.4,-16.5),(-2.8,7.7,-13.4),sm(z)),mix((1.5,6.6,0),(1.2,6.5,0),sm(z)),46,cl,[(-3,11,-9,.9,.92,.86,14)],t=t,ext=24,cen=(0,6,-2))
        if u<c3:   # a represa inteira, na nevoa, e ele pequenininho na frente
            p=curva(1.,0);q=posed(p,'surpreso',tuple(o),180,t=t,wind=.8,back=-.3,hand=(('R',no_tronco(p,V(4.2,7.0,-.6),tuple(o),180)),('L',no_tronco(p,V(-1.5,6.2,.1),tuple(o),180))),maos='aberta',sem=('sword',));z=(u-c2)/(c3-c2);qx=q[0].max(1)[:,2]<-.25;q_=(q[0][qx],q[1][qx],q[2][qx])
            return tela(J_(mar_n(t),rp,q_,nuvens(t,6,5,420,(60,120),'#dfe6e6',.45,(14,26),arco=(150,230)),*[ave(t,i,V(-34,100,-170)) for i in range(5)]),mix((3.4,9.9,-.45),(1.4,10.6,4.4) if False else (2.6,9.9,-.40),sm(z)),mix((-3,16,-60),(-9,30,-90),sm(min(1,z*1.25))),58,cl,t=t,ext=150,cen=(-34,50,-240))
        z=(u-c3)/(b3-c3);return tela(J_(mar_n(t),rp,*[ave(t,i,V(-34,140,-238)) for i in range(4)]),W2+mix((-66,152,70),(-30,146,46),sm(z)),W2+mix((6,118,-4),(30,121,-4),sm(z)),52,cl,t=t,ext=110,cen=tuple(W2+V(0,110,0)))   # a passarela, sem ninguem
    vo=rampa(u,b3+.02,b3+.30);de=e('mesmo')+.02;k=rampa(u,de,de+.26);ab=1-.55*vo+.55*k;o=V(mix(1.15,-.6,vo*(1-k)),0,mix(mix(1.0,4.1,vo),1.0,k))   # volta, olha para a camera, e enfia de novo
    gi=mix(180,352,vo) if k<=0 else mix(-8,-180,k);om=rampa(u,e('boato')-.35,e('boato'))*(1-rampa(u,de-.22,de));p=pm(pm(curva(1.),idle(t,spine=(2,0,0),head=(-2+6*om,0,7*om)),vo),curva(1.),k);H=tuple((n,tuple(mix((s*1.4,4.3,1.3),(s*2.3,5.4,1.4),om))) for n,s in(('L',1),('R',-1))) if .0<vo and k<.5 else (('R',no_tronco(p,V(4.2,7.0,-.6),tuple(o),180)),('L',no_tronco(p,V(-1.5,6.0,.5),tuple(o),180)))
    q=posed(p,F_(expr('neutro',pal=.1),None or 'ironico',om),tuple(o),gi,t=t,wind=.5,back=.2,hand=H,maos='aberta',pulso={'L':((.5,.2,.9),(0,1,.1)),'R':((-.5,.2,.9),(0,1,.1))} if om>.3 and k<.3 else None,sem=('sword',));L+=[pano_mundo(t,ab,.5*max(0,1-(u-b3)/.6)+.6*max(0,1-abs(u-de-.2)/.5)),q[:3],mar_n(t),_palco()];z=rampa(u,b3,D)
    return tela(J_(*L),mix((-2.4,7.6,17.5),(-4.2,7.2,14.5),z),mix((-.3,6.9,1),(.1,5.9,.6),z),48,limpo(.0016,'terra_'),[(1.2,6.5,-1.2,.7*ab,.95*ab,1.*ab,8)],t=t,ext=24,cen=(0,6,2))
def ave(t,i,c):
    """gaivota ao longe, em circulos"""
    a=t*.35+i*1.9;R=16+7*i;p=V(*c)+V(R*math.sin(a),4*math.sin(a*1.3+i),R*.6*math.cos(a));return passaro(p,t*.33+i*.4,1.,math.degrees(a)+90,2.2,'#dfe3e2')
# ---- textos grandes
def titulos(a,name,u,D,t):
    im=a.astype(np.float32);e=em_(name)
    if name=='dezesseis':
        x=u-e('shadow')+.05;al=1-rampa(u,e('mundo')+.05,e('mundo')+.28)
        if x>0 and al>.01: im=brasa_txt(brasa_txt(brasa_txt(im,'SHADOW',250,182,t,min(1,x/.3),max(0,1-x/.5),al),'OF THE',372,80,t,min(1,max(0,u-e('of')+.05)/.2),0,al),'COLOSSUS',492,162,t,min(1,max(0,u-e('colossus')+.05)/.3),max(0,1-abs(u-e('colossus')-.1)/.4),al)
    if name=='forum':
        x=u-e('seis')+.06;al=1-rampa(u,e('mensagens')+.55,e('mensagens')+.72);im=bate(im,'QUASE 6.000',250,124,x,(255,214,130),al,e0=.8)
    if name=='giz':   # os numeros da conta, na hora em que sao falados
        x=u-e('quarenta');v=u-e('vinte');d=u-e('dezesseis')
        im=bate(im,'16',132,178,d,(255,206,120)) if d>=0 else bate(im,'24',132,178,v) if v>=0 else bate(im,'48',132,178,x,al=1-rampa(u,e('cortou'),e('vinte')))
    if name=='oito' and u<e('tinha')-.14:
        x=u-e('conta');o=u-e('oito');im=bate(im,'24 - 16 = 8',128,128,o,(190,236,255)) if o>=0 else bate(im,'24 - 16',128,128,x)
    if name=='creditos' and u<e('nos')-.20: im=bate(im,'2018',132,150,u-e('dezoito'),(255,222,150),1-rampa(u,e('inteiro'),e('inteiro')+.25))
    return np.clip(im,0,255).astype(np.uint8)
# ================= 8. a parede de giz: 48, 24, 16
G['atelie_n']=dict(sun=(-.55,.42,.72),sunc=(.50,.36,.24,.55),amb=((.060,.050,.056),(.115,.100,.125)),fog=((.035,.028,.036),.0055,(.016,.014,.022),.9),expo=1.30,bloom=.55)
def _tempos8():
    """quando o pano passa em cada figura: 24 a 47 na primeira passada, as colunas 4 e 5 na segunda"""
    e=em_('giz');a,b=e('cortou')+.06,e('quatro')+.02;c,d=e('depois')+.02,e('dezesseis')-.02;A=np.full(48,99.)
    for i in range(24,48): A[i]=a+(b-a)*((i%6)+.5+.06*(i//6-5))/6.1
    for i in range(24):
        if i%6>3: A[i]=c+(d-c)*((i//6)+.5+.12*(i%6-4))/4.1
    return A,a,b,c,d
def s_giz(u,D,t):
    """O atelie a noite: ele se arrepia, e a sombra do criador cresce na parede. Quarenta e oito figuras de giz se acendem; o pano passa e sobram 24; passa de novo e sobram 16. O po fica no ar com a forma dos que sumiram"""
    e=em_('giz');A,a1,b1,a2,b2=_tempos8();c1=e('lá')-.16;L=[parede_giz8(),vela8(t)];S=2.55;fl=1+.07*math.sin(t*11)+.04*math.sin(t*23);lz=[(-5.6,7.6,6.2,1.15*fl,.70*fl,.40*fl,15),(3,15,13,.30,.27,.34,22)]
    if u<c1:   # ele de frente; atras, a sombra de alguem cresce na parede
        z=sm(u/c1);ar=rampa(u,e('arrepiou')-.18,e('arrepiou')+.10);tr_=ar*math.sin(u*47);k=rampa(u,.35,1.75);p=idle(t,head=(-3+3*ar,14*(1-ar)*math.sin(u*2.2)+2.5*tr_,0),spine=(3+3*ar,0,.9*tr_),bob=.10*ar);q=posed(p,F_('curioso',expr('medo',ab=.12),ar),(.3,0,11.),4,t=t,wind=.15+.3*ar,sem=('sword',),hand=(('L',tuple(mix((1.5,4.3,1.1),(-.55,5.35,1.75),ar))),('R',tuple(mix((-1.5,4.3,1.1),(.55,4.75,1.95),ar)))),maos={'L':('solta','aberta',ar),'R':('solta','aberta',ar)})
        w,_=sombra_parede(t,(-.6,-25+25*k),0,S,idle(t*.8,head=(6,0,4*math.sin(t)),armL=(-6,0,12),armR=(-6,0,-12)));L+=[w,q[:3],motes(t,26,(0,9,8),(16,16,10),3,'#ffdcae',.035,.25,.9)]
        return tela(J_(*L),mix((-1.2,7.0,26.5),(-.4,8.4,31.),z),mix((.3,7.6,4),(0,9.6,2),z),46,'atelie_n',[*lz,(1.5,10,20,.62,.50,.42,15)],t=t,ext=24,cen=(0,8,4))
    # o que a sombra faz: abre os bracos imaginando, leva a mao a testa, apaga
    im_=rampa(u,c1,e('oito'));ab=rampa(u,c1+.1,e('quarenta')+.1);nao=rampa(u,e('era')-.1,e('era')+.15)*(1-rampa(u,e('ele')-.12,e('ele')+.18));k1=min(1,max(0,(u-a1)/(b1-a1)));k2=min(1,max(0,(u-a2)/(b2-a2)));p1=rampa(u,e('ele')-.05,a1+.02);volta=rampa(u,b1+.04,a2);fim=rampa(u,b2+.08,b2+.5)
    T1=V(mix(-6.3,6.5,k1),12.1+2.9*math.sin(k1*2*math.pi*2.5+.3),0);T2=V(5.0+1.3*math.sin(k2*2*math.pi*2.2),mix(22.9,15.9,k2),0);T=mix(T1,T2,volta);ox=mix(mix(0,T1[0]-4.7,p1),T2[0]-3.9,volta);oy=mix(-3.1*p1,.4,volta);ox=mix(ox,-9.5,fim*.0);O=(ox,oy)
    al=V((T[0]-O[0])/S,(T[1]-O[1])/S,.45);hL=mix(mix((1.5,4.3,.5),(2.9,7.9,.4),ab),(.35,7.9,1.3),nao);hL=mix(hL,al,p1);hL=mix(hL,(1.7,3.9,.5),fim);hR=mix((-1.5,4.3,.5),(-2.9,7.9,.4),ab*(1-nao)*(1-p1));p=vive('vulto',t,0,head=(-10*ab*(1-nao)+10*nao,16*math.sin(u*9)*nao+12*p1,0),spine=(0,0,-5*p1*(1-fim)))
    w,pos=sombra_parede(t,O,0,S,p,hand=(('L',tuple(hL)),('R',tuple(hR))),maos={'L':'punho' if p1>.4 else 'aberta','R':'aberta' if ab>.5 and p1<.3 else 'solta'});L.append(w);M_=pos('L')
    if p1>.15: L.append(put(pano_giz(),M_+V(.25,-.35,.25),s=1.12*min(1,(p1-.15)*4),R=rot('z',18*math.sin(u*13)*(0<k1<1 or 0<k2<1)-12)))
    z1=rampa(u,c1,e('imaginou'));z2=rampa(u,b2-.3,D);eye=mix(mix((-.2,15.2,25.),(0,13.9,35.0),z1),(-1.0,15.3,31.),z2);at=mix(mix((-.2,16.6,0),(0,13.9,0),z1),(-1.0,15.3,0),z2);H_=1.40
    for i,n in enumerate(N48):
        o=celula(i)+V(.03*math.sin(i*5),.04*math.sin(i*3),0);d=math.hypot(o[0],o[1]+.7-19.5);a0=c1+.25+(e('oito')-.35-c1)*min(1,d/12.2)**.85;k=rampa(u,a0,a0+.42);x=u-A[i]
        if x<0: L.append(figura(n,eye,H_,o,0,t,.085,'#f4eddd',1.15+.9*max(0,1-abs(u-a0-.42)/.3)+(.35*fim if A[i]>90 else 0),.012,'l',k=k))
        else: L.append(po_forma(n,o,H_,x,i))
        if x>0: L.append(_borrao8(i,min(1,x*8)))
    q=posed(no_piso(t,(3.3,0,5.2),190,head=(-26+6*fim,10*math.sin(t*.8),0),spine=(-5,0,0)),'surpreso',(3.3,0,5.2),190,t=t,wind=.15,sem=('sword',));L+=[q[:3],motes(t,30,(0,12,6),(18,20,10),3,'#ffdcae',.035,.2,.9)]
    return tela(J_(*L),eye,at,46,'atelie_n',lz,t=t,ext=30,cen=(0,12,3))
@unico
def _borrao_b(i):
    r=np.random.default_rng(i+5);m=M();g=i<24   # fica na parede, atras da sombra
    for k in range(9): a=(-9 if not g else 78)+r.uniform(-16,16);R=rot('z',a);l=r.uniform(.5,1.5);w=r.uniform(.05,.14);c=V(r.uniform(-.6,.6),r.uniform(.15,1.25),-.132+.001*k);P=[c+R@V(x,y,0) for x,y in((-l/2,0),(-l*.2,w/2),(l*.3,w*.4),(l/2,0),(l*.2,-w/2),(-l*.3,-w*.4))];[m.tri(P[0],P[j+1],P[j],srgb('#57505c')*(1.16+.05*(k%4)),'x') for j in range(1,5)]
    return static(m)
def _borrao8(i,k): q=_borrao_b(i);return put((q[0]*[k,1,1],q[1],q[2]),celula(i))
# ================= 9. os oito
AR9=V(3.,0,10.)   # onde ele esta, na arena
def adiante(o,yaw,z): a=math.radians(yaw);return V(*o)+V(math.sin(a),0,math.cos(a))*z
HE9=adiante(SIR,SYAW,28.)   # o lugar dele na frente do javali
PERTO={0:(tuple(AR9+V(33.5,0,-6)),-80,.85),1:((-2,0,-54),32,1.1),2:((-59,20,4),62,.74)}   # no chao, um de cada vez
LONGE={0:((37,0,14),150,.50),1:((-36,0,-34),130,.62),2:((-37,10,20),165,.47),3:((43,16,94),180,33.),4:((-41,18,96),180,33.),5:((2,46,98),180,33.),7:((33,0,-36),180,25.)}   # do alto, os oito em volta
def cortado(i,eye,t,w=.5,onde=None,sobe=0.,**k):
    """o cortado numero i (ordem de NOMES8). Volume (aranha, verme, fenix, javali) ou figura em pe"""
    o,y,s=(onde or PERTO)[i];o=V(*o)+V(0,sobe,0);n=NOMES8[i]
    if n in('aranha','verme','fenix'): return dict(aranha=aranha,verme=verme,fenix=fenix)[n](eye,o,y,s,t,w=w,**k)
    return figura(n,eye,s,o,y,t,w*1.1,LUZ_G,1.35,.25,'y',1.2,**k)
def o_javali(eye,t,w=.3,**k): return javali(eye,tuple(SIR),SYAW,SES,t,w=w,**k)
def os_oito(eye,t,w=.5,**k):
    """lista dos oito, vistos do alto; k(i) da os argumentos de cada um"""
    q=k.get('arg',lambda i:dict(k=1.));return [(o_javali(eye,t,w*.8,**q(6)) if i==6 else cortado(i,eye,t,w,LONGE,**q(i))) if q(i) is not None else None for i in range(8)]
def ceu9(t,k=1.): return estrelas(k,t*.4+20,620,5,400,1.0)
def s_oito(u,D,t):
    """A arena vazia, a noite. Os X do mapa se acendem; em volta dele se levantam, so de luz, a aranha, o verme e a fenix. O fa (sombra) procura nos arquivos e poe os oito no mapa do mundo. De volta a arena, o javali abaixa a cabeca ate ele"""
    e=em_('oito');b1=e('tinha')-.14;c1=e('revirou')-.10;c2=e('acredita')-.14;b4=e('aquela')-.14;b5=e('pode')-.14;nn=8
    if u<b1:   # faz a conta: um X, e depois todos
        k1=e('não')-.10;k2=e('oito')-.12;ab=rampa(u,.05,.75);a0=e('faltavam');ps=(k2-.05-a0)/6;ti=[e('um')-.04]+[a0+i*ps for i in range(7)];B=[rampa(u,x,x+.10) for x in ti];S=sum(B)/8;su=rampa(u,k2-.05,k2+.15);o=tuple(AR9)
        q,W,ce,R_=segura_mapa(idle(t,head=(16-34*su,5*math.sin(u*1.6),0),spine=(6-5*su,0,0)),F_(F_('curioso','serio',rampa(u,.8,1.1)),expr('surpreso',ab=.6),su),o,0,t,ab=ab,nx=nn,alto=4.5+.2*su,frente=2.45,inc=-62+6*su,mapa_k=dict(brilho=B,sx=1.25),wind=.5,back=.3)
        lz=[(*(ce+V(0,1.3,.2)),.55*S,1.0*S,1.35*S,7.5)]+[(AR9[0]+4,9,AR9[2]+10,.20,.24,.36,14)];L=[arena(t),ceu9(t),q]
        if u<k1: z=u/k1;return tela(J_(*L,motes(t,40,tuple(AR9+V(0,7,0)),(16,12,12),4,'#bfe6ff',.05,.9,.4)),AR9+mix((3.4,6.6,13.4),(2.7,6.8,11.9),z),AR9+mix((0,6.6,.3),(0,6.7,.4),z),44,'arena_noite',lz,t=t,ext=26,cen=tuple(AR9+V(0,4,0)))
        if u<k2:   # o mapa, de cima
            z=(u-k1)/(k2-k1);g=[brilhinho(ce+R_@(V(*XM[i],.05)*.62),max(0,1-abs(u-x-.06)/.18),AR9+V(.5,14,7),.34,'#dff6ff',10*i) for i,x in enumerate(ti)];return tela(J_(*L,*g,motes(t,30,tuple(AR9+V(0,6,3)),(10,6,8),4,'#bfe6ff',.04,.9,1.4*S+.2)),AR9+mix((1.3,15.4,8.6),(.5,14.2,8.2),sm(z)),AR9+mix((0,4.6,2.7),(0,4.6,2.9),sm(z)),mix(31,27,sm(z)),'arena_noite',lz,t=t,ext=24,cen=tuple(AR9+V(0,4,0)),shake=.04*rampa(u,a0,k2))
        z=(u-k2)/(b1-k2);return tela(J_(*L,cortado(0,AR9+V(-2,3,10),t,.35,k=.30*z),motes(t,50,tuple(AR9+V(0,7,0)),(16,12,12),4,'#bfe6ff',.05,1.6,2.)),AR9+mix((-2.6,4.9,11.2),(-2.3,4.8,9.9),sm(z)),AR9+mix((0,7.2,.5),(.1,7.5,.5),sm(z)),48,'arena_noite',lz,t=t,ext=26,cen=tuple(AR9+V(0,4,0)),shake=.06*(1-z))
    if u<c1:   # a aranha, o verme, a fenix: a camera e ele giram
        v=rampa(u,e('um',2)-.12,e('verme')+.06);f=rampa(u,e('uma',1)-.12,e('fênix')-.02);az=math.radians(-80+80*v+85*f);rel=mix(mix(152,132,v),126,f);hy=mix(mix(-14,-22,v),-26,f);o=AR9;eye=o+V(25.5*math.sin(az),2.4,25.5*math.cos(az));d=V(-math.sin(az),0,-math.cos(az));up=mix(mix(.50,.47,v),.49,f);at=eye+d*20+V(0,20*up,0);yw=math.degrees(az)+rel
        q,W,ce,_=segura_mapa(idle(t,head=(-24,hy,0),spine=(-6,0,0)),expr('surpreso',ab=.65),tuple(o),yw,t,nx=nn,so='L',alto=4.2,frente=1.75,inc=-30,mapa_k=dict(brilho=1.,sx=1.2),hand_=(('R',(-1.9,5.0,1.1)),),wind=.9,back=.5,maos={'L':'pinca','R':'aberta'})
        L=[arena(t),ceu9(t),q,cortado(0,eye,t,.5*(1-rampa(v,.35,.85)),k=rampa(u,b1-.25,e('aranha')+.10)) if v<.84 else None,cortado(1,eye,t,.5,k=1.,sai=rampa(u,e('um',2)-.15,e('verme')+.26)) if u>e('um',2)-.15 else None,cortado(2,eye,t,.46,k=rampa(u,e('uma',1)-.22,e('fênix')),asa=rampa(u,e('uma',1)+.10,e('fênix')+.24),sobe=-26*(1-rampa(u,e('uma',1)-.2,e('fênix')+.12))) if u>e('uma',1)-.22 else None,poeirao((-2,0,-54),u-e('um',2)+.1,50,3,1.5,1.6,'#9fb2c8',.7)]
        return tela(J_(*L,motes(t,70,(0,20,0),(90,40,90),4,'#bfe6ff',.16,1.6,1.3)),eye,at,68,limpo(.0024,'arena_noite'),[(*(ce+V(0,.8,0)),.35,.62,.85,7),(*(eye+V(2,7,0)),.20,.25,.36,26)],t=t,ext=44,cen=(0,8,0),shake=.10)
    if u<c2:   # o fa, so sombra, procurando nos arquivos do jogo
        x=u-c1;z=x/(c2-c1);n=int((u-c1)/.30);f=['diabo','aranha','verme','roc','fenix','javali'][min(5,n)];q,I_=fa_sentado(t,7*math.sin(x*3),.9);return tela(J_(quarto_fa(t,tela_arquivos(u,f,(u-c1)%.30/.30)),q,motes(t,18,(0,9,0),(14,10,8),3,'#c8d0ff',.035,.2,.8)),mix((-7.6,13.4,10.0),(-5.4,12.6,6.6),sm(z)),mix((.5,6.9,-6),(1.1,7.0,-6),sm(z)),46,'quarto_n',LZ5(t),t=t,ext=20,cen=(0,6,-2))
    if u<b4:   # e poe cada um no mapa do mundo, sem ter certeza
        x=u-c2;z=x/(b4-c2);a0=e('achou')-.34;ps=(e('morar')+.02-a0)/8;L=[_mesa_breu(),terra_mapa()];eye=mix((-9,72,58),(-5,64,55),sm(z));nx_=min(7,max(0,(u-a0)/ps))
        for i,n in enumerate(NOMES8):
            k=rampa(u,a0+i*ps,a0+i*ps+.30);o=quadra(n)+V(*{'diabo':(-2.6,0,-1.6),'aranha':(1.6,0,1.2)}.get(n,(0,0,0)))
            if k>0: pi_=.72+.28*math.sin(t*9+i*2.1)*math.sin(t*3.1+i);L+=[figura(n,eye,7.0,V(*o)+V(0,.25+5*(1-k)**2,0),-8,t,.42,'#e6f8ff',2.4*pi_,.05,'y',k=min(1,k*1.05)),_rodela(o,k,t,i)]
        i=int(nx_);f=nx_-i;P=mix(quadra(NOMES8[i]),quadra(NOMES8[min(7,i+1)]),sm(f));o=V(8.5+.16*P[0],-9,40.);p=vive('vulto',t,1,spine=(20,0,0),head=(-4,16,0));hd=V(2.3-P[0]*.016,6.9+.4*math.sin(u*5),2.1);q,I_=gente_sombra(t,p,tuple(o),180,2.5,hand=(('R',(-1.5,4.4,1.5)),('L',tuple(hd))),maos={'L':'apontar','R':'solta'});L.append(q)
        return tela(J_(*L,motes(t,40,(0,8,0),(50,20,60),5,'#ffcf8a',.10,.8)),eye,mix((-.5,0,6.5),(0,0,7.5),sm(z)),53,'maparado',[(4,30,4,.46,.34,.27,50)],t=t,ext=48,cen=(0,2,-2))
    if u<b5:   # a arena vista do alto, com os oito em volta
        z=(u-b4)/(b5-b4);eye=mix((34,138,-172),(12,126,-172),sm(z));q,W,ce,_=segura_mapa(idle(t,head=(-20,20*math.sin(u*2),0)),expr('surpreso',ab=.6),tuple(HE9),30*math.sin(u)+60*z,t,nx=nn,so='L',alto=4.2,frente=1.75,inc=-30,mapa_k=dict(brilho=1.),wind=.6)
        return tela(J_(arena_marcas(t),ceu9(t),q,*os_oito(eye,t),motes(t,90,(0,30,0),(150,60,150),4,'#bfe6ff',.3,1.6,1.3)),eye,mix((0,7,4),(0,8,4),sm(z)),50,limpo(.0011,'arena_noite'),[(*(HE9+V(0,8,2)),.8,1.1,1.4,16)],t=t,ext=84,cen=(0,8,0))
    x=u-b5;z=x/(D-b5);ab_=.05+.30*rampa(u,e('sido')-.1,e('casa')+.35);mao=rampa(u,e('casa'),e('deles')-.05);eye=mix((-24.6,10.8,-35.5),(-23.4,9.8,-32.5),sm(z));o=HE9;yw=SYAW-180   # e o javali abaixa a cabeca ate ele
    q,W,ce,_=segura_mapa(idle(t,head=(-24+10*ab_,0,0),spine=(-5+3*mao,0,0)),F_(expr('surpreso',ab=.55),expr('feliz',ab=.35),mao),tuple(o),yw,t,nx=nn,so='L',alto=3.9,frente=1.5,inc=-30,mapa_k=dict(brilho=1.,sx=1.2),hand_=(('R',tuple(mix((-1.55,4.2,.9),(-.95,7.0,2.15),mao))),),maos={'L':'pinca','R':('solta','aberta',mao)},wind=.9,back=.4)
    return tela(J_(arena_marcas(t),ceu9(t),q,javali_claro(eye,tuple(SIR),SYAW,SES,t,w=.30,k=rampa(u,b5-.35,e('casa')-.1),cab=ab_),motes(t,70,(0,14,18),(50,30,40),4,'#bfe6ff',.12,1.4,1.5)),eye,mix((-5.6,7.9,18),(-5.9,7.9,18),sm(z)),61,limpo(.0024,'arena_noite'),[(*adiante(o,yw,4)+V(0,7,0),.55,.90,1.15,15),(-22,9,-6,.20,.25,.36,24)],t=t,ext=50,cen=(0,8,14))   # de longe: o bicho inteiro em contorno, ele minusculo no focinho, a entrada atras
def quadra(n):
    """o lugar de cada um na grade do mapa do jogo (letra = coluna, A a I; numero = linha, 1 a 8), segundo a wiki"""
    c,l=dict(diabo=(3,2),evis=(8,1),fenix=(8,4),roc=(3,6),javali=(4,8),aranha=(3,3),verme=(6,1),lagarto=(1,3))[n];return V(-23+46*(c+.5)/9,0,-34+58*(l-.5)/8)
def _rodela(o,k,t,i): m=M();[box(m,V(*o)+V(2.3*math.sin(a),.16,2.3*math.cos(a)),(.16,.10,.9),'x',srgb(LUZ_G),rot('y',math.degrees(a)+90)) for j,a in enumerate(np.linspace(0,6.283,15)[:14]) if (j+int(t*3))%3];return lum(static(m),1.3*k)
# ---- o quarto do fa: a mesma mesa da cena 5, outra pessoa (so sombra) e outra tela
CADF=V(1.0,0,-.9)
def fa_sentado(t,cab=0.,dig=1.,ab=1.,**k):
    """a sombra do fa, de costas para nos, na cadeira, com as maos no teclado"""
    p=pes_no_chao({'bob':-1.0,'spine':(8,0,0),'head':(-4,cab,0)},tuple(CADF),180,.8,2.0);tc=lambda n:.12*dig*max(0,math.sin(t*15+(1.7 if n else 0)));return gente_sombra(t,p,tuple(CADF),180,1.,hand=(('R',(-.55,5.1+tc(0),2.3)),('L',(.55,5.1+tc(1),2.3))),maos='solta',**k)
def quarto_fa(t,tela_,fundo=None,cad=True):
    return J_(quarto_fundo(23.3,0) if fundo is None else fundo,tampo((.3,0,-5.3),13.,4.2,MY,'#74503a'),put(J_(_monitor5(),tela_),MON),put(teclado('#2b2a33'),(.9,MY,-3.95),0,.82),put(_cadeira5(),tuple(CADF),180) if cad else None)
@unico
def _pastas(n):
    """janela de arquivos: lista de pastinhas do lado, e o espaco escuro onde aparece a figura"""
    r=np.random.default_rng(n+40);m=M();box(m,(0,0,-.03),(MLW,MLH,.02),'x',srgb('#141a24'));box(m,(0,MLH/2-.22,0),(MLW,.44,.02),'x',srgb('#3a4658'));[box(m,(-MLW/2+.3+.34*k,MLH/2-.22,.02),(.18,.18,.02),'x',srgb(c)) for k,c in enumerate(('#d0604a','#d8a83a','#6fae7c'))];box(m,(-MLW/2+1.25,-.22,0),(2.3,MLH-.60,.02),'x',srgb('#222c3a'))
    for i in range(8): y=MLH/2-.86-.50*i;a=i==n%8;(a and box(m,(-MLW/2+1.25,y,.015),(2.2,.44,.01),'x',srgb('#4a6a92')));box(m,(-MLW/2+.48,y,.03),(.40,.28,.02),'x',srgb('#e0b45a'));box(m,(-MLW/2+.38,y+.17,.03),(.18,.08,.02),'x',srgb('#e0b45a'));box(m,(-MLW/2+.85+r.uniform(.9,1.3)/2,y,.03),(r.uniform(.8,1.2),.11,.02),'x',srgb('#c9d8ea'))
    return lum(static(m),.95)
def tela_arquivos(u,nome,k):
    f=figura(nome,(0,0,20),3.3,(1.15,-2.05,.06),0,u,.055,LUZ_G,1.5,.01,'l',k=min(1,.25+k*1.6));return J_(_pastas(int(u/.15)),f)
# ================= 10. a casa ficou
G['alba_']=dict(sun=(.30,.34,.80),sunc=(1.02,.66,.52,.84),amb=((.075,.070,.095),(.17,.18,.27)),fog=((.56,.40,.42),.0046,(.20,.22,.40),.95),expo=1.16,bloom=.50)
def s_casa_vazia(u,D,t):
    """Os oito se desfazem em po, um por um. Fica a arena, o capim, e as marcas das quatro patas. Ele se abaixa e poe a mao no chao"""
    e=em_('casa-vazia');b1=e('então')-.16;b2=e('parecia')-.16
    if u<b1:   # do alto: oito luzes se apagando, e sobra so ele
        z=u/b1;eye=mix((12,126,-172),(-10,62,-96),sm(z)**1.1);at=mix((0,8,4),(-9,4,6),sm(z));OR=[5,3,4,1,0,7,2,6];a0=.02;ps=(e('ficou')-.55-a0)/7
        def arg(i): x=u-a0-OR.index(i)*ps;s_=min(1,max(0,x/.95));return dict(k=1.,some_=s_,vento=(1.,.25,-.3)) if s_<1 else None
        q,W,ce,_=segura_mapa(idle(t,head=(-14+18*z,30*math.sin(u*1.5),0),spine=(4*z,0,0)),F_(expr('surpreso',ab=.2),'triste',z),tuple(HE9),90-30*z,t,nx=8,so='L',alto=4.1,frente=1.6,inc=-30,mapa_k=dict(brilho=1-rampa(u,.3,2.2)),wind=.8)
        return tela(J_(arena_marcas(t),ceu9(t,1-.5*z),*os_oito(eye,t,arg=arg),q,motes(t,90,(0,26,0),(150,50,150),4,'#bfe6ff',.28,-1.6,1.1)),eye,at,50,clima9(.35*z,mix(.0011,.0018,z)),[(*(HE9+V(0,8,2)),.8*(1-z)+.1,1.1*(1-z)+.1,1.4*(1-z)+.1,16)],t=t,ext=84,cen=(0,8,0))
    if u<b2:   # as quatro marcas, com ele no meio
        x=u-b1;z=x/(b2-b1);f=x*5.2;an=1-rampa(u,b2-.75,b2-.35);o=adiante(SIR,SYAW,9.6-min(x,b2-b1-.55)*6.0);yw=SYAW-180;p=pm(idle(t,head=(22,0,0)),walk(f,.8,spine=(6,0,0),head=(20,22*math.sin(u*3),0)),an);q=posed(p,'serio',tuple(o),yw,t=t,wind=.6,back=.3,sem=('sword',),hand=(('L',(1.55,4.2,.9)),));pg=_mapa_na(q[3],'L',8)
        return tela(J_(arena_marcas(t),q[:3],pg,motes(t,40,tuple(SIR+V(0,8,0)),(30,16,30),4,'#d8ecff',.07,-.9,1.2*(1-z))),SIR+mix((-15,43,-23),(-11,40,-20),sm(z)),SIR+mix((-.2,0,-2.5),(-.2,0,-2.),sm(z)),45,clima9(.35+.3*z,.0030),[(*(SIR+V(-4,16,-6)),.20,.22,.30,26)],t=t,ext=36,cen=tuple(SIR+V(0,3,0)))
    x=u-b2;z=x/(D-b2);ab=rampa(u,b2-.05,b2+.55);to=rampa(u,b2+.45,e('alguém')-.05);C=cascos()[1];cara=rampa(u,e('porque')-.15,e('porque')+.25)   # a mao no chao
    yw=-20;R_=rot('y',yw);B_=min((C+_crista(a) for a in np.linspace(0,6.283,60)),key=lambda p_:np.linalg.norm(p_-(C-R_@V(0,0,6))));h_=V(-.30,0,2.45);o=B_-R_@h_;o[1]=0;em_pe=idle(t,spine=(6,0,0),head=(4,0,0));ag_=pes_no_chao({**em_pe,'bob':-3.15,'spine':(46-4*cara,0,0),'head':(-14-16*cara,-18*cara,4*cara)},tuple(o),yw,1.35,.75);p=pm(pes_no_chao(em_pe,tuple(o),yw,1.15,.1),ag_,ab);p['bob']=mix(0,-3.15,ab);p=pes_no_chao(p,tuple(o),yw,mix(1.1,1.35,ab),mix(.1,.75,ab));P=V(*o)+R_@h_;P[1]=.40;q=posed(p,F_('triste','sereno',cara),tuple(o),yw,t=t,wind=.7,back=.35,sem=('sword',),hand=(('R',tuple(mix((-1.5,4.15,1.15),no_tronco(p,P,tuple(o),yw),to))),('L',tuple(mix((1.5,4.2,1.),(1.35,4.1,1.55),ab)))),maos={'R':('solta','aberta',to),'L':'segurar'},pulso={'R':((0,-.18,1),(0,-1,-.15),max(.01,to))});pg=_mapa_na(q[3],'L',8)
    return tela(J_(arena_marcas(t,1.5),q[:3],pg,po_chao(P,u-b2-1.25),motes(t,36,tuple(o+V(0,5,0)),(18,10,16),4,'#ffe2c0',.045,.35,1.)),o+rot('y',yw)@mix((-7.5,4.4,14.6),(-5.2,4.4,12.6),sm(z)),o+rot('y',yw)@(mix((-.3,3.4,1.2),(-.2,1.5,1.0),ab)+V(0,.1*z,0)),46,clima9(.72+.28*z,.0040),[(*(o+rot('y',yw)@V(-3,7,9)),.42,.36,.36,14)],t=t,ext=26,cen=tuple(o+V(0,3,0)))
def clima9(k,nevoa): g=clima('arena_noite','alba_',k);f=g['fog'];g['fog']=(f[0],nevoa,f[2],f[3]);return g
def po_chao(P,x): return poeirao(tuple(P),x,9,3,.10,.9,'#b8a888',.5)
def _mapa_na(W,n,nx,giro=0,ab=0.):
    """o mapa dobrado, seguro na mao n"""
    c,B=palma(W,n,.16,.30);R=np.stack([B[:,2],B[:,0],B[:,1]],1);return put(mapa(ab,nx,s=.62),c+B[:,0]*.10,R=R@rot('z',giro))
# ================= 11. a maquete
G['mesa_n']=dict(sun=(.36,.80,.46),sunc=(1.35,1.02,.66,.90),amb=((.080,.066,.062),(.19,.17,.165)),fog=((.055,.042,.040),.00022,(.040,.032,.036),.9),expo=1.16,bloom=.42)
CRI=V(132,-205,-262);ESC_C=60.   # o criador: pes no chao da sala, atras da mesa
def criador(t,P,lean=30,rec=0.,cab=0.,olha=18):
    """a sombra do criador, com a mao direita no ponto P do mundo. rec 0..1: sai de lado, para a direita"""
    o=CRI+V(330*rec,0,0);p=vive('vulto',t,0,spine=(lean,0,0),head=(olha-lean*.5,cab,0));h=no_tronco(p,(V(*P)-o)/ESC_C,(0,0,0),0);h=tuple(h);q,I_=gente_sombra(t,p,tuple(o),0,ESC_C,hand=(('R',h),('L',(1.9,4.0,1.2))),maos={'R':'pinca','L':'aberta'},pulso={'R':((-.25,-.92,.35),(.1,-.35,-1))})
    W=I_['W'];j=lambda n:I_['g'](W[n][0]@V(*don.J[n][1])+W[n][1]);S_,E_,H_,C_=j('armR'),j('foreR'),j('handR'),j('head');m=M()   # fecha o vao entre o braco e o peito: por ele aparecia um pedaco de ceu solto
    for a,b,c in((S_,E_,H_),(E_,H_,C_),(S_,H_,C_),(S_,E_,C_)): m.tri(a,b,c,srgb('#14121c'),'x');m.tri(a,c,b,srgb('#14121c'),'x')
    f=static(m);return J_(q,(f[0],np.tile(srgb('#14121c'),(len(f[2]),1)),np.full(len(f[2]),.001))),I_['g'](palma(W,'R',.14,.62)[0])
def s_maquete(u,D,t):
    """A mesa com a maquete do mundo. A sombra do criador pousa um gigante a mais, e o mundo inteiro encolhe em volta do Donecker, que cavalga la dentro. Ele tira, e tudo se abre ate o horizonte"""
    e=em_('maquete');c0=e('com')-.14;c1=e('mundo')-.22;c2=e('hoje')-.14;c3=e('coisas')-.10;E0=V(-4,0,-96)   # onde ele pousa o gigante
    if u<c2:
        pou=rampa(u,e('criador')+.1,e('gigantes')+.02);x=u-e('gigantes')-.02;mn=rampa(u,c1+.06,e('menor')+.18);f=1-.47*mn-.05*(x>0)*math.exp(-max(0,x)*5)*math.cos(x*22);tr_=(0<mn<1)*.8+.6*max(0,1-abs(x-.06)/.16);B=mix(E0+V(34,128+5*math.sin(t*1.3),-34),E0*[1,1,mix(1,f,.9)],pou);pegada=B+V(0,97,0)
        q,M_=criador(t,pegada,lean=mix(16,31,pou),cab=-22+5*math.sin(t*.8),olha=mix(14,26,pou));g=put(extra_m(),M_-V(0,58.5,0),0);fq=14*u;zr=mix(60,-8,rampa(u,0,c1))*mix(1,f,.5)
    lz=[(40,420,60,1.05,.78,.50,560)]
    if u<c0 or c1<=u<c2:   # a mesa inteira
        if u<c0: z=u/c0;eye,at,fv=mix((-250,300,640),(-170,262,560),sm(z)),mix((12,92,-60),(6,76,-60),sm(z)),43
        else: z=(u-c1)/(c2-c1);eye,at,fv=mix((-60,390,430),(-30,350,395),sm(z)),mix((0,8,-34),(0,4,-22),sm(z)),44
        r_,_,_=a_cavalo(c_passo(fq*.6),(6,0,zr),180,t,'sereno',montado(t,0),vento=.4);return tela(J_(maquete(f,t,treme=tr_),q,g,r_,_parede_m()),eye,at,fv,'mesa_n',lz,t=t,ext=380,cen=(0,0,-40),shake=.5*tr_)
    if u<c1:   # la dentro: a mao do tamanho do ceu pousa o gigante na frente dele
        z=(u-c0)/(c1-c0);su=rampa(u,e('gigantes')-.3,e('gigantes')+.05);r_,_,_=a_cavalo(c_pe(t,pesc=(-16*su,0,0)),(-2,0,2),184,t,None,montado(t,.6*max(0,1-abs(x-.06)/.15),head=(-26,6,0),spine=(-3*su,0,0)),vento=.5+.8*su)
        return tela(J_(maquete(f,t,False,tr_),q,g,r_,poeirao((-4,0,-88),x,46,4,2.0,1.5,'#cbbd92',.6),_parede_m()),mix((2.8,6.0,32),(2.0,5.4,29),z),mix((3.6,30,-90),(2.,26,-90),z),62,'mesa_n',lz,t=t,ext=190,cen=(0,20,-50),shake=.10+.75*max(0,1-abs(x-.06)/.20))
    # hoje: ele ergue o gigante para fora do quadro (a mao sai por cima, junto com a peca), depois o corpo sai de lado, e tudo se abre
    tira_=rampa(u,c2+.02,c2+.66);ab=rampa(u,c2+.22,c3+.1);k=rampa(u,c2+.15,c3)
    if u<c3:
        f=.53+1.05*ab+.10*math.sin(min(1,ab)*math.pi*2)*(1-ab);y=240*tira_**1.25;B=E0*[1,1,.62]+V(34*tira_,y,-20*tira_);rec=rampa(u,c2+.38,c2+.98);q,M_=criador(t,B+V(330*rec,97,0),lean=mix(31,24,tira_),rec=rec,olha=20);g=put(extra_m(),M_-V(0,58.5,0),0);z=(u-c2)/(c3-c2);r_,_,_=a_cavalo(pmb(c_pe(t,pesc=(-8,0,0)),c_passo(u*9),rampa(u,c2+.6,c2+1.)),(-2,0,2-3*max(0,u-c2-.8)),184-4*ab,t,None,montado(t,0,head=(-24+18*ab,10*math.sin(u*2)*(1-ab),0)),vento=.5+.8*ab)
        kk=rampa(u,c2+.35,c3);fica=u<c2+.545;return tela(J_(maquete(f,t,False,.9*(0<tira_<.5),fora=(12,15)),q if fica else None,g if fica else None,r_,put(nuvens(t,4,7,620,(150,260),s=(20,36)),(0,-230*(1-rampa(u,c2+.55,c3)),0)) if u>c2+.55 else None),mix((2.0,5.4,29),(1.8,7.4,33),sm(z)),mix((2.,26,-90),(2.,19,-90),sm(z)),61,clima('mesa_n','manha_m',kk),[(40,420,60,1.05*(1-k),.78*(1-k),.50*(1-k),560)] if k<.95 else [],t=t,ext=190,cen=(0,20,-50),shake=.5*(1-ab)*(tira_>0))
    x=u-c3;z=x/(D-c3);fq=14*u;zr=-16*x;P=lambda a:(0,0,-16*(a-c3));r_,_,_=a_cavalo(c_galope(fq),P(u),180,t,'sereno',montado(t,.5*math.sin(fq+.6),spine=(16,0,0)),vento=1.)   # sozinho, com o horizonte inteiro
    return tela(J_(mundo_alto(t),_chao_longe(),r_,poeira_casco(lambda a:V(*P(a))+V(0,0,5),u,t),nuvens(t,4,9,430,(70,170),s=(10,22))),V(0,0,zr)+mix((6,10,27),(17,40,62),sm(z)),V(0,0,zr)+mix((2,7,-30),(4,-4,-64),sm(z)),mix(57,54,z),limpo(.0021,'manha_'),t=t,ext=64,cen=(6,0,zr-16))
@unico
def _chao_longe(): return put(relvado(820,44,('#a6a56a','#c6b87c','#8a9158'),43,.02,pot=1.15),(0,-1.3,0))   # a planicie continua ate debaixo das rochas do horizonte
@unico
def _parede_m():
    m=M();r=don.rng;[m.quad(V(-1500+150*i,-420,-760),V(-1350+150*i,-420,-760),V(-1350+150*i,1100,-760),V(-1500+150*i,1100,-760),srgb('#6a4c40')*r.uniform(.90,1.06),'x',v=0) for i in range(20)];return static(m)
G['manha_m']=dict(limpo(.0016,'manha_'))
# ================= 12. os creditos
MONF=MON+V(0,0,1.0)   # o monitor do fa, um pouco mais perto da borda da mesa
def quarto12(t,tela_,x,o,papeis=0.,cad=0.):
    """o quarto do fa, com as estacoes correndo na janela e os papeis juntando na parede"""
    q=quarto_fundo(13.,0);L=[J_(q,estacoes(x,t)) if x is not None else quarto_fundo(23.3,0),tampo((.3,0,-5.3),13.,4.2,MY,'#74503a'),put(J_(_monitor5(),tela_),MONF),put(teclado('#2b2a33'),(o[0]-.1,MY,-3.85),0,.70),put(_cadeira5(),tuple(V(*o)+V(0,0,cad)),180)]
    r=np.random.default_rng(8)
    for i in range(18):
        k=rampa(papeis*19,i,i+.9);P=V(-.6+1.55*(i%5)+r.uniform(-.15,.15),16.2-1.45*(i//5)+r.uniform(-.15,.15),-8.86+.006*i);a=r.uniform(-9,9)
        if k>.02: L.append(put(_papel12(i%5),P+V(0,0,.1*(1-k)),s=k,R=rot('z',a)))
    return J_(*L)
@unico
def _papel12(i):
    r=np.random.default_rng(i);m=M();box(m,(0,0,0),(1.25,1.1,.02),'x',srgb(('#e9ddbd','#d9e2ea','#efe6cf','#e4d3a8','#dfe6d4')[i]));box(m,(0,.45,.03),(.14,.14,.05),'x',srgb('#c33a2c'))
    if i%2==0: _tr(m,(-.15,-.15),(.15,.15),.07,.02,srgb('#a31f16'));_tr(m,(-.15,.15),(.15,-.15),.07,.022,srgb('#a31f16'))
    else: [_tr(m,(-.4,.2-.2*k),(.4*r.uniform(.2,1),.2-.2*k),.05,.02,srgb('#5a6a80')) for k in range(3)]
    return static(m)
@unico
def _nome12(): return letras('NOMAD',.86,.06,'#ffcf5a',e=1.),letras('COLOSSUS',.80,.06,'#ffcf5a',e=1.)
@unico
def _linhas12():
    """os nomes que sobem, longe demais para ler: dois tracos por linha"""
    r=np.random.default_rng(6);m=M()
    for i in range(44): y=-.52*i;a,b=r.uniform(.8,1.9),r.uniform(1.,2.3);(i%6==0) and box(m,(0,y+.02,0),(2.6,.14,.01),'x',srgb('#c9b27a'));(i%6) and (box(m,(-.25-a/2,y,0),(a,.10,.01),'x',srgb('#9aa0ac')),box(m,(.25+b/2,y,0),(b,.10,.01),'x',srgb('#d5d9e0')))
    return static(m)
def tela_creditos(u,ac,x):
    """a tela preta com os creditos subindo; x: quanto ja subiu; ac 0..1: o nome aceso em dourado"""
    q=_linhas12();y0=-2.2+x;c=q[0][...,1].mean(1)+y0;yn=-5.4+x;k=(abs(c)<MLH/2-.12)&(abs(c-yn)>1.5);L=[(lambda s_:(s_[0],mix(s_[1],srgb('#7a5320')*np.ones_like(s_[1]),.75*ac),s_[2]*(1+.7*ac)))(slab((0,0,0),(MLW,MLH,.02),'#0a0b10',.5)),(q[0][k]+V(0,y0,.03),q[1][k]*(1-.55*ac),np.full(k.sum(),1.0*(1-.45*ac)))]
    if abs(yn)<2.9:
        a,b=_nome12()
        for g,y in((a,.10),(b,-.92)):
            T=g[0]*[.74,.74,1]+V(-1.42,yn+y*.93,.05);w=(T[...,1].max(1)<MLH/2-.05)&(T[...,1].min(1)>-MLH/2+.05);L.append((T[w],mix(srgb('#8d8a84'),srgb('#ffc94e'),ac)*np.ones((w.sum(),1)),np.full(w.sum(),.75+1.15*ac)))
        L.append(lum(slab((-1.42,yn+1.08,.04),(3.0,.10,.01),'#c9b27a',1.),.8+.6*ac))
    return J_(*[q for q in L if len(q[2])])
def jogo12(t,x):
    """o jogo na tela inteira: o primeiro gigante na planicie e um cavaleiro pequeno"""
    f=14*t;v,_=valus({**v_pe(t),},(6,0,-58),-14,2.0,t,dirc=(.10,-.78,.30),olhos=1.);zc=14-9*x;r_,_,_=a_cavalo(c_galope(f),(-7+3*x,0,zc),176,t,'sereno',montado(t,.5*math.sin(f+.6),spine=(16,0,0)),vento=1.)
    return tela(J_(planicie(t),v,r_,nuvens(t,4,8,300,(60,120))),mix((3,7.,44),(0,7.5,40),x/3),(1,21,-40),58,limpo(.0024,'manha_'),t=t,ext=84,cen=(0,30,-36))
def s_creditos(u,D,t):
    """O quarto do fa. As estacoes correm pela janela enquanto os papeis juntam na parede. O jogo volta, refeito. Nos creditos um nome acende em dourado, e a sombra se levanta e poe a mao na tela"""
    e=em_('creditos');b1=e('aí')-.14;b2=e('nos')-.20;o=V(1.0,0,-.9)
    if u<b1:   # mais de dez anos
        z=u/b1;x=.1+11.6*rampa(u,.1,b1+.1)**1.05 if u>.1 else .1;n=int(u/.55);q,_=fa_sentado(t,10*math.sin(u*1.4),.9);c=srgb(EST[int(x+.35)%4][0]);return tela(J_(quarto12(t,tela_arquivos(u,NOMES8[(n*3)%8],(u%.55)/.55),x,CADF,rampa(u,.3,b1)),q,motes(t,18,(0,9,0),(14,10,8),3,'#fff0d8',.035,.2,.7)),mix((3.4,12.6,15.5),(2.2,12.2,12.5),sm(z)),mix((-1.0,9.6,-7),(-.7,9.9,-7),sm(z)),50,'quarto_n',LZ5(t)+[(-5.2,12,-6.,.95*c[0]+.2,.95*c[1]+.2,.95*c[2]+.2,15)],t=t,ext=20,cen=(0,6,-2))
    if u<b2:   # o mesmo mundo, velho de um lado e refeito do outro
        x=u-b1;k=rampa(u,e('refizeram')-.15,e('inteiro')+.10);im=np.array(jogo12(t,x));h,w=im.shape[:2];P=max(4,w//64);y=cv2.resize(cv2.resize(im,(w//P,h//P),interpolation=cv2.INTER_AREA),(w,h),interpolation=cv2.INTER_NEAREST).astype(np.float32);y=(y*.62+y.mean(2,keepdims=True)*.38)*.90;y=np.round(y/12)*12
        X=max(0,int(w*mix(-.02,1.02,k)));o_=im.astype(np.float32).copy();o_[:,X:]=y[:,X:]
        if 0<X<w: g=np.exp(-((np.arange(w)-X)/(w*.010))**2)[None,:,None];o_=o_+g*np.array([255,214,140.])*.95+np.exp(-((np.arange(w)-X)/(w*.06))**2)[None,:,None]*np.array([90,60,24.])
        return np.clip(o_,0,255).astype(im.dtype)
    x=u-b2;z=x/(D-b2);ac=rampa(u,e('agradecimento')-.05,e('agradecimento')+.35);le=rampa(u,e('tinha')-.05,e('pra')-.02);ma=rampa(u,e('agradecimento')+.45,e('ele')+.10);so=5.25*min(1,max(0,x/(e('agradecimento')-b2)))**.92   # a tela para de subir quando o nome chega ao meio
    o=V(4.55,0,mix(-.9,-2.55,le));yw=180;pe=-2.9;p=pm({'bob':-1.0,'spine':(8,0,0),'head':(-2,0,0)},{'bob':0,'spine':(4+20*ma,4*ma,0),'head':(4-10*ma,10*ma,0)},le);p['bob']=-1.0*(1-le)-.12*math.sin(le*math.pi);p=pes_no_chao(p,tuple(o),yw,.8,-(pe-o[2])*1.,.0)
    T_=MONF+V(1.30,-1.30,.10);hL=mix(mix((.55,5.1,2.3),(1.45,4.2,1.1),le),no_tronco(p,T_,tuple(o),yw),ma);q,I_=gente_sombra(t,p,tuple(o),yw,1.,cor='#1b1824',hand=(('L',tuple(hL)),('R',tuple(mix((-.55,5.1,2.3),(-1.45,4.2,1.0),le)))),maos={'L':('solta','reta',ma),'R':'solta'},pulso={'L':((0,1,.12),(0,0,-1),max(.01,ma))})
    return tela(J_(quarto12(t,tela_creditos(u,ac,so),None,(4.55,0,-.9),1.,cad=.9*le),q,motes(t,40,tuple(MONF+V(0,0,3)),(9,7,6),3,'#ffd27a',.045,.8,1.6*ac+.1)),mix((-2.0,10.6,15.0),(-2.2,9.8,13.2),sm(z)),mix((1.9,7.7,-6),(1.7,7.4,-6),sm(z)),46,'quarto_n',[(1.5,7.6,-3.6,.42+.95*ac,.46+.50*ac,.60-.25*ac,13),(-6,14,6,.30,.26,.40,18)],t=t,ext=20,cen=(0,6,-2))
# ================= 13. o mapa cheio
G['tarde_l']=dict(limpo(.0016,'entardecer_'))
SEN=V(-1.5,0,-4.2);HPE=2.9   # a pedra em que ele se senta, na beira
CAV13=V(6.5,0,.5)
@unico
def _pedra13(): m=M();rocha(m,V(*SEN)+V(0,1.05,.35),(2.9,1.85,2.3),'x',PEDRA2,n=5,ns=9,am=.05,q=.45,musgo=.6);return static(m)
LA=[(23,-64,-90,2.2,1),(-25,-64,-112,2.1,1),(41,-64,-208,2.7,1),(-9,-64,-240,2.8,1),(-3,-64,-117,2.2,0),(-28,-38,-150,2.3,0)]   # cada um num canto: x, chao, z, tamanho, a cavalo? (perto, a esquerda, do outro lado do lago, no pe do templo, no meio, em cima da mesa de pedra)
def caca13(t): return J_(*[(cacador_cavalo(i+2,(x,y,z),g,t,None,True,s) if c else cacador(i+4,'acena',(x,y,z),g,t,s)) for i,(x,y,z,s,c) in enumerate(LA) for g in [math.degrees(math.atan2(SEN[0]-x,SEN[2]-z))*.8]])
def terra13(t): return J_(_terra_alta(),venta(_capim(260,2.,13.,33,.4,1.1),t,1.2),put(lago_(t,'#8fb0b8',32,-25,25,18),(58,-63.4,-150)))   # o mesmo vale, com o lago so a direita: ninguem dentro da agua
@unico
def _espada13():
    """a espada fincada ao lado da pedra, enquanto ele esta sentado"""
    from don import J as JJ
    return tuple(a for a in posed(idle(0),'neutro',tuple(SEN+V(-2.85,0,-1.35)),180,t=0,sword=((0,5.35,0),(.10,-.99,.06)),sem=tuple(j for j in JJ if j!='sword')+('cape',))[:3])
def _sentado13(t,**k): return no_banco(t,HPE,tuple(SEN),180,**k)
def _capa_na_pedra(q):
    """a capa cai por fora da pedra, sem entrar nela e sair embaixo"""
    T=np.array(q[0],float);n=int((np.asarray(don._c['b'][2])!='sword').sum());P=T[n:].reshape(-1,3);z1=SEN[2]+.35+2.3+.62;k=np.clip((4.2-P[:,1])/1.3,0,1);k=k*k*(3-2*k);v=(P[:,2]>SEN[2]-.9)&(P[:,2]<z1)&(k>0);P[v,2]+=(z1-P[v,2])*k[v];return (T,*q[1:])
def s_mapa_cheio(u,D,t):
    """Fim de tarde, no alto. O mapa cheio de X nos joelhos; la embaixo os outros acenam, cada um de um canto. Depois da fala ele dobra o mapa, a sombra enorme passa, ele corre, guarda o mapa na sela, monta, e a cena cai no primeiro quadro do gancho"""
    e=em_('mapa-cheio');b1=e('mas')-.14;b2=e('tem')-.14;b3=e('outra',fim=True)+.04;b4=b3+1.10;b5=D-.60;o=tuple(SEN)
    if u>=b5: return gancho(u-D,t)
    cl=clima('entardecer_','planicie_',.55*rampa(u,b3,b5));cv=lambda **k:(lambda c:J_(c[0],mapa_sela(c[1],nx=4) if k.get('mapa') else None,redeas(c[1],[c[1]['g']('corpo',(s*.5,8.9,.9)) for s in(1,-1)],t,.5)))(agro(c_pe(t,pesc=k.get('pesc',(8,0,0))),tuple(CAV13),k.get('yaw',-90),t,vento=.7));nv=nuvens(t,4,8,300,(60,120),arco=(0,360))
    if u<b1:   # ele, o mapa nos joelhos
        z=u/b1;p=_sentado13(t,head=(10-8*rampa(u,e('achei'),e('achei')+.3),8*math.sin(u*1.3),4));nv=J_(nv,_espada13());q,W,ce,_=segura_mapa(p,F_('triste','ironico',rampa(u,e('achei')+.1,e('gigante')+.1)),o,180,t,nx=16,alto=4.15,frente=2.5,inc=-58,mapa_k=dict(sx=1.25),wind=.9,back=.3);return tela(J_(terra_alta(t),_pedra13(),q,cv(),nv),V(*o)+mix((-7.0,5.2,-12.6),(-5.2,5.0,-10.6),sm(z)),V(*o)+mix((.3,4.2,0),(.2,4.3,0),sm(z)),46,cl,t=t,ext=24,cen=(0,3,-3))
    if u<b2:   # por cima do ombro: o mapa, e cada canto com alguem acenando
        z=(u-b1)/(b2-b1);ol=rampa(u,e('canto')-.3,e('canto')+.2);ss=sm(rampa(u,e('conheci')+.1,b2-.80));p=_sentado13(t,head=(16-20*ol,10*math.sin(u*1.1)*ol,0));q,W,ce,_=segura_mapa(p,'feliz',o,180,t,nx=16,alto=4.15,frente=2.5,inc=-66,mapa_k=dict(sx=1.25),wind=1.,back=.5)
        return tela(J_(terra13(t),_pedra13(),_capa_na_pedra(q),caca13(t),nv),V(*o)+mix((7.0,8.2,-5.2),(4.0,19.5,12.),ss**.7),V(*o)+mix((-.3,3.5,-1.7),(1.2,-22,-46),ss**1.7)+V(-5.5*math.sin(math.pi*ss),0,0),mix(42,55,ss),'tarde_l',[(0,-18,-62,1.15*ss,.92*ss,.66*ss,190)],t=t,ext=mix(24,78,ss),cen=mix((0,2,-6),(0,-40,-66),ss))
    if u<b3:   # o que ele enxergou
        z=(u-b2)/(b3-b2);ol=rampa(u,e('gente')-.1,e('enxerga')+.1);p=_sentado13(t,head=(9-15*ol,-14+34*ol,0),spine=(6-4*ol,0,0));bc=e('porque')-.10
        if u>=bc:   # de longe: ele, a pedra, a espada e o cavalo, no fim da tarde
            z=(u-bc)/(b3-bc);q=segura_mapa(_sentado13(t,head=(-4+16*rampa(u,e('outra'),b3),20*math.sin(u*1.1),0)),expr('feliz',ab=.2),o,180,t,nx=16,alto=4.15,frente=2.3,inc=-58,mapa_k=dict(sx=1.25),wind=1.3,back=.7)[0]
            return tela(J_(terra_alta(t),_pedra13(),q,cv(pesc=(44,0,0)),nv,_espada13(),motes(t,40,tuple(V(*o)+V(2,6,0)),(24,10,18),4,'#ffcf9a',.07,.4,1.2)),V(*o)+mix((-10.5,5.2,-18.5),(-9.5,5.8,-17.),sm(z)),V(*o)+mix((1.6,3.0,0),(1.5,3.0,0),sm(z)),46,cl,t=t,ext=34,cen=(2,3,-2))
        q,W,ce,_=segura_mapa(p,F_('serio',expr('feliz',ab=.25),ol),o,180,t,nx=16,alto=4.05,frente=2.4,inc=-52,mapa_k=dict(sx=1.25),wind=1.1,back=.5);return tela(J_(terra_alta(t),_pedra13(),q,nv,_espada13(),motes(t,40,tuple(V(*o)+V(0,6,-4)),(18,10,14),4,'#ffcf9a',.05,.4,1.2)),V(*o)+mix((7.8,5.0,-13.4),(5.6,5.6,-11.2),sm(z)),V(*o)+mix((-.1,4.7,0),(-.5,5.0,0),sm(z)),44,cl,t=t,ext=24,cen=(0,3,-3))
    x=u-b3
    if u<b4:   # dobra o mapa; a sombra enorme passa por cima dele
        z=x/(b4-b3);ab=1-rampa(x,.02,.42);le=rampa(x,.62,.92);oz=mix(40,-26,min(1,max(0,(x-.12)/.90)));sb=sombra_nuvem((SEN[0]+1.5,0,oz+2),cl,t,.90,1.,30.,giro=180);olh=rampa(x,.44,.66);ps=V(*o)+V(0,0,-1.45*le);p0=_sentado13(t,head=(14-30*olh,-6,0));p1=pes_no_chao(idle(t,spine=(8,0,0),head=(-14,0,0)),tuple(ps),180,.75,.9);p=pm(p0,p1,le);p['bob']=mix(HPE+.52-4.3,0,le);p=pes_no_chao(p,tuple(ps),180,.80,1.65-1.45*le)
        q,W,ce,_=segura_mapa(p,F_('sereno',expr('surpreso',ab=.45),olh),tuple(ps),180,t,ab=ab,nx=16,alto=4.15,frente=2.3,inc=-58,mapa_k=dict(sx=1.25),wind=1.3,back=.7)
        return tela(J_(terra_alta(t),_pedra13(),q,sb,nv,_espada13()),V(*o)+mix((-6.0,10.0,-15.5),(-5.4,9.6,-15.0),z),V(*o)+mix((.6,3.2,2.0),(.5,3.8,2.0),z),52,cl,t=t,ext=40,cen=(0,2,2),shake=.05+.10*max(0,1-abs(x-.62)/.2))
    x=u-b4;T1,T2,T3,T4=.30,.52,.60,.98;M_=CAV13+V(1.25,0,3.15);ho=CAV13.copy();yh=-90.;ga=max(0,x-T4)   # corre, prende o mapa na sela, monta e sai
    c_=pmb(c_pe(t,pesc=(-6,0,0)),c_galope(14*u),rampa(x,T4,T4+.12)) if ga>0 else c_pe(t,pesc=(-6,10,0));yh=-90+14*rampa(x,T4,T4+.40);ho=ho+V(-10*ga-30*ga*ga,0,3*ga*ga);L=[terra_alta(t),_pedra13(),nv];lk=dict(shake=.06);mt=rampa(x,T3-.05,T4);eye=mix((15.5,6.4,17.0),(14.0,8.0,22.5),mt);at=mix((6.9,5.3,1.2),(4.6,7.6,.5),mt)
    if x<T3:   # a pe
        k=min(1,x/T1);an=1-rampa(x,T1-.06,T1+.06);ps=mix(V(1.2,0,4.0),M_,k);yw=mix(112,180,rampa(x,T1-.14,T1+.06));pr=rampa(x,T1-.02,T2-.03);ag,Ic=agro(c_,tuple(ho),yh,t,vento=.8);al=Ic['g']('corpo',V(1.86,6.15,-2.05))+V(0,.1,.35);p=pm(idle(t,spine=(5,0,0),head=(2,-16,0)),corre(x*17,1.),an);hr=mix((-1.1,5.0,1.9),no_tronco(p,al,tuple(ps),yw),pr)
        q=posed(p,'determinado',tuple(ps),yw,t=t,wind=1.2,back=1.4*an+.3,hand=(('R',tuple(hr)),),maos={'R':'pinca'});L+=[ag,redeas(Ic,[Ic['g']('corpo',(s*.5,8.9,.9)) for s in(1,-1)],t,.5),q[:3],mapa_sela(Ic,nx=4) if x>=T2 else _mapa_na(q[3],'R',4)]
    elif x<T4:   # sobe
        k=(x-T3)/(T4-T3);ks=sm(k);ag,Ic=agro(c_pe(t,pesc=(-6,6,0)),tuple(ho),yh,t,vento=.8);R_=rot('y',yh);mF=Ic['g']('corpo',SELA)-R_@V(0,4.15,-.1);sa=dict(idle(t));sa.update(spine=(16,0,0),head=(-6,0,0),thighL=(-30,0,10),shinL=(46,0,0),thighR=(-16,0,-62),shinR=(40,0,0),armL=(-70,0,20),armR=(-60,0,-20),foreL=(-40,0,0),foreR=(-40,0,0));p=pm(pm(idle(t,spine=(14,0,0)),sa,min(1,k*3)),montado(t,0),sm(max(0,(k-.45)/.55)));ps=mix(M_,mF,ks)+V(0,2.5*math.sin(math.pi*min(1,ks))*(1-.35*ks),0);yw=mix(180,270,sm(min(1,k*1.15)))
        q=posed(p,'determinado',tuple(ps),yw,t=t,wind=1.2,back=.9,hand=(('L',tuple(mix((.9,5.4,2.1),(.50,4.9,2.35),k))),('R',tuple(mix((-.9,5.4,2.1),(-.50,4.9,2.35),k)))),maos='segurar');L+=[ag,redeas(Ic,[Ic['g']('corpo',(s*.5,8.9,.9)) for s in(1,-1)],t,.5),mapa_sela(Ic,nx=4),q[:3]]
    else:
        f=14*u;q,Ic,W=a_cavalo(c_,tuple(ho),yh,t,expr('determinado',ab=.3),montado(t,.6*math.sin(f+.6),spine=(5+17*rampa(x,T4,T4+.2),0,0),head=(-12,0,0)),vento=1.1);L+=[q,poeirao(tuple(CAV13+V(2,0,0)),x-T4,34,4,.15,1.0,'#cdb680',.8)]
    return tela(J_(*L),eye,at,48,cl,t=t,ext=26,cen=tuple(CAV13+V(-2,3,1)),**lk)
SC={
 'nuvem':s_nuvem,
 'lugar-vazio':s_lugar_vazio,
 'procurando':s_procurando,
 'dezesseis':s_dezesseis,
 'forum':s_forum,
 'tentativas':s_tentativas,
 'represa':s_represa,
 'giz':s_giz,
 'oito':s_oito,
 'casa-vazia':s_casa_vazia,
 'maquete':s_maquete,
 'creditos':s_creditos,
 'mapa-cheio':s_mapa_cheio,
}
EMO={'nuvem':'determinado ironico','lugar-vazio':'curioso determinado neutro serio curioso','procurando':'ironico surpreso serio','dezesseis':'sereno curioso surpreso curioso','forum':'feliz surpreso curioso bravo','tentativas':'confiante determinado ironico medo','represa':'ironico surpreso ironico','giz':'curioso medo surpreso','oito':'curioso serio surpreso feliz','casa-vazia':'surpreso triste serio sereno','maquete':'sereno surpreso','creditos':'sereno','mapa-cheio':'triste ironico feliz serio sereno surpreso determinado'}
# ---- para o catalogo de cenas (estudio.py planos): o que aparece e o que cada palavra dispara
DESC={c:' '.join(f.__doc__.split()) for c,f in SC.items()}
MOMENTO={
 'nuvem':dict(culpa='o cavalo chega do lado e olha para ele'),
 'lugar-vazio':dict(eu='corte: parado, esperando a luta',puxei='ergue a espada',então='corte: abre o mapa e risca o X',morava='olha para o lugar vazio',ali='a camera se abre para a arena'),
 'procurando':dict(único='ve o outro cavaleiro com outro mapa',tinha='corte: mais gente atras',mundo='a camera comeca a subir',inteiro='dezenas de cacadores',anos='o sol da voltas: os anos passam'),
 'dezesseis':dict(shadow='SHADOW em brasa',colossus='COLOSSUS em brasa',um='corte: um pontinho atravessa o mundo',só='corte: o mapa, e as marcas acendem',inimigos='a ultima das dezesseis marcas',cada='corte: o primeiro gigante se levanta',só_1='corte: de volta ao mapa, a decima setima',existia='a marca que falta pisca, falhando',décimo='ele chega perto e as outras apagam',sétimo='soa a duvida'),
 'forum':dict(fórum='bipe na tela',chamavam='corte: o rosto dele, mensagens voando',caçadores='sorri',quase='corte: pilhas ate o teto e QUASE 6.000',um='corte: o pergaminho se enrola nele',teoria='som de papelada',vinte='o pergaminho arrasta',isso='corte: enrolado ate o pescoco',livro='pula de raiva e tomba'),
 'tentativas':dict(teve='corte: espada na areia',espetar='crava a espada',espada='sai o caranguejo',especial='a espada brilha e ele se assusta',teve_1='corte: o baldinho no lago',achar='a camera se afasta e o lago continua igual',fundo='para, desanimado',gente='corte: o cavalo de trampolim',trampolim='pula da sela e se agarra',onde='tenta alcancar com uma mao'),
 'represa':dict(acharam='empurra o horizonte, que balanca',fora='corte: abre a borda e enfia a cabeca',tinha='corte: do outro lado do pano',gigante='corte: a represa inteira na nevoa',mas='corte: a passarela vazia',nada='volta e olha para a camera',boato='abre as maos',mesmo='enfia a cabeca de novo'),
 'giz':dict(arrepiou='ele se arrepia',lá='corte: a parede inteira, a sombra do criador cresce',imaginou='a camera termina de abrir',quarenta='numero 48',oito='as 48 figuras de giz acesas',era='a sombra faz que nao',impossível='soa a duvida',ele='a sombra pega o pano',cortou='o pano passa',vinte='numero 24',quatro='fim da primeira passada',depois='segunda passada',dezesseis='numero 16'),
 'oito':dict(conta='24 - 16',não='corte: o mapa de cima',um='o primeiro X acende',faltavam='os outros X acendem um por um',oito='24 - 16 = 8 e a primeira luz se levanta',tinha='corte: a aranha',aranha='a aranha fica inteira',um_2='o verme comeca a sair da terra',verme='o verme fica de pe',uma_1='a fenix sobe',fênix='a fenix abre as asas',revirou='corte: a sombra do fa nos arquivos',arquivos='bipe',acredita='corte: o mapa do mundo',achou='os oito aparecem no mapa, um por um',morar='o ultimo dos oito',aquela='corte: a arena do alto com os oito em volta',pode='corte: o javali em contorno',sido='o javali abaixa a cabeca',casa='ele ergue a mao',deles='a mao chega no focinho'),
 'casa-vazia':dict(foram='lamento',ficou='o ultimo dos oito vira po',então='corte: as quatro marcas, ele andando',parecia='corte: ele se abaixa',alguém='a mao encosta no chao',porque='o rosto serena'),
 'maquete':dict(criador='a sombra do criador comeca a baixar o gigante',com='corte: dentro da maquete',gigantes='o gigante pousa',mundo='corte: a mesa inteira',parecer='som de rachadura',menor='o mundo termina de encolher',hoje='o criador ergue o gigante para fora',coisas='corte: galope com o horizonte inteiro'),
 'creditos':dict(aí='corte: o jogo velho de um lado e refeito do outro',dezoito='numero 2018',refizeram='a linha do refeito atravessa a tela',inteiro='o jogo todo refeito',nos='corte: os creditos sobem',tinha='a sombra se levanta',agradecimento='o nome acende em dourado',pra='ja esta de pe',ele='a mao chega na tela'),
 'mapa-cheio':dict(achei='ergue um pouco o rosto',gigante='fica ironico',mas='corte: por cima do ombro, o mapa',conheci='a camera sobe sobre o vale',canto='olha para baixo, os outros acenam',mundo='assobio ao longe',procurando='relincho ao longe',tem='corte: o rosto dele',gente='olha para o lado',enxerga='sorri',porque='corte: de longe, ele na pedra',outra='ultima olhada para o horizonte',outra_fim='dobra o mapa, a sombra passa, corre, monta e emenda no gancho'),
}
# ---- som: EV[cena] = lambda duracao: [(arquivo em public/audio/sfx, instante na cena, volume)]
CORTE=.35   # sopro em cada troca de cena
L16_=lambda:[em('dezesseis','só')-.02+.12+i*(em('dezesseis','inimigos')+.12-em('dezesseis','só')+.02)/16 for i in range(16)]   # instante de cada marca
def _ev_nuvem(d):
    e=em_('nuvem');return [('3d/galope',0,.60,1.45),('3d/vento',0,.24,2.4),('whoosh',TS-.06,.75),('blade',TS+.04,.50),('3d/sopro',1.92,.45),('3d/tomba',TQ-.02,.70,1.2),('3d/barro',TQ,.55),('impact',TT,1.0),('3d/ruir',TT+.04,.55,1.1),('3d/pedra_cai',TT+.20,.35,1.2),('3d/casco_manco',3.62,.30,.7),('3d/bufada',e('culpa')+.25,.55),('3d/vento',3.4,.26,d-3.4)]
def _ev_lugar(d):
    e=em_('lugar-vazio');b=e('então');return [('3d/casco_manco',0,.40,2.7),('3d/vento',0,.22,d),('blade',e('puxei')+.22,.75),('whoosh',5.06,.38),('3d/tique',5.25,.30,2.0),('3d/pagina',b-.18,.55),('3d/risca',b+.02,.60,.28),('3d/risca',b+.28,.60,.30)]
def _ev_procurando(d):
    e=em_('procurando');return [('3d/risca',.05,.34,.5),('3d/casco_manco',.35,.30,1.3),('3d/relincho',1.02,.26,.9),('3d/barro',1.75,.32),('3d/barro',2.6,.28),('3d/toc',e('inteiro')+.05,.32),('3d/toc',e('inteiro')+.35,.28),('whoosh',e('inteiro')-.10,.45),('3d/vento',e('inteiro'),.34,d-e('inteiro'))]
def _ev_dezesseis(d):
    e=em_('dezesseis');g=e('cada')-.16;r=e('existia')+.12
    return [('3d/vento',0,.34,4.5),('3d/sobe',e('shadow')-.10,.45),('3d/explode',e('colossus')-.06,.45),('3d/galope',e('um')-.10,.24,2.1),('3d/luz_desce',e('só')-.20,.28,2.0)]+[('3d/toc',x,.26) for x in L16_()]+[('3d/ruir',g+.05,.60,2.0),('3d/colosso_geme',g+.20,.62,2.0),('3d/passo_gigante',g+.10,.85),('3d/passo_gigante',g+.78,.95),('3d/desliga',e('só',1)-.10,.35),('3d/bip_erro',r,.38),('3d/bip_erro',r+.75,.26),('3d/duvida',e('sétimo')+.05,.45),('3d/apaga',d-.60,.45)]
def _ev_forum(d):
    e=em_('forum');q=e('quase');l=e('livro');return [('3d/teclado',0,.42,1.6),('3d/teclado',1.8,.34,1.6),('3d/grilos',0,.10,2.5),('3d/bip',e('fórum')-.05,.28),('3d/pagina',2.3,.40),('3d/pagina',2.9,.40),('3d/pagina',3.4,.40),('3d/papelada',q-.14,.65,2.2),('3d/pilha',q+.30,.40),('whoosh',e('um')+.05,.45),('3d/papelada',e('teoria')-.25,.42,2.4),('3d/arrasta',e('vinte')-.1,.22,1.5),('3d/bota_pisa',l+.05,.45),('3d/tomba',l+.76,.85,1.0),('3d/papelada',l+.80,.50,.6)]
def _ev_tentativas(d):
    e=em_('tentativas');f=e('espetar')+.03;c=e('espada')+.16;b=e('teve',1)-.16;p=e('trampolim')-.08
    return [('3d/lata_treme',0,.30,1.5),('3d/bota_pisa',.15,.30),('3d/bota_pisa',.90,.30),('3d/onda',1.6,.26),('blade',f-.12,.60),('3d/barro',f,.75),('3d/plim',e('especial')+.02,.34,1.0),('3d/toc',c,.50),('3d/toc',c+.14,.45),('whoosh',e('especial')+.10,.40),('3d/tchibum',b+.15,.42,.7),('whoosh',b+.24,.34),('3d/tchibum',b+.67,.42,.7),('whoosh',b+.76,.34),('3d/tchibum',b+1.18,.34,.7),('3d/vento',e('achar'),.34,1.6),('3d/galope',e('gente')-.30,.55,p-e('gente')+.25),('whoosh',p,.65),('3d/relincho',p+.02,.28,.8),('3d/batida',p+.52,.75),('3d/pedra_cai',p+.60,.50,1.4),('3d/casco_manco',p+.95,.36,1.5),('3d/vento',p+.6,.26,d-p-.6)]
def _ev_represa(d):
    e=em_('represa');a=e('acharam');b=e('fora')-.16;o=e('tinha')-.14;n=e('nada')-.34;m=e('mesmo')+.02
    return [('3d/batida',a-.02,.35,.5),('3d/sopro',a+.04,.55),('3d/arrasta',b+.10,.42,1.0),('3d/vento',b+.5,.30,o-b-.5),('3d/vento',o,.60,n-o),('3d/onda',o+.1,.42),('3d/onda',o+2.2,.38),('3d/passo_gigante',e('gigante')-.30,.42),('whoosh',n,.40),('3d/arrasta',n+.05,.28,.4),('3d/duvida',e('nada')+.10,.34),('3d/arrasta',m,.38,.6),('whoosh',m,.34),('3d/vento',m+.2,.36,max(.1,d-m-.2))]
def _ev_giz(d):
    e=em_('giz');_,a1,b1,a2,b2=_tempos8();c=e('lá')-.16
    return [('3d/vento',0,.16,d),('3d/sobe',.35,.30,1.4),('3d/sino_longe',e('arrepiou')-.05,.34,1.6),('whoosh',c,.34),('3d/risca_muitos',c+.25,.55,e('oito')-c-.1),('3d/taiko',e('quarenta'),.50),('3d/duvida',e('impossível')+.05,.30),('3d/arrasta',a1,.50,b1-a1),('3d/sopro',a1+.25,.36),('3d/taiko',e('vinte'),.50),('3d/arrasta',a2,.50,b2-a2),('3d/sopro',a2+.22,.36),('3d/taiko',e('dezesseis'),.62),('3d/luz_desce',e('dezesseis')+.35,.26,1.0)]
def _ev_oito(d):
    e=em_('oito');a0=e('faltavam');k2=e('oito')-.12;ps=(k2-.05-a0)/6;b1=e('tinha')-.14;c1=e('revirou')-.10;c2=e('acredita')-.14;b4=e('aquela')-.14;b5=e('pode')-.14;m0=e('achou')-.34;mp=(e('morar')+.02-m0)/8
    return [('3d/vento',0,.18,b1),('3d/pagina',.08,.40),('3d/toc',e('conta')+.02,.36)]+[('3d/plim',x,.30,.8) for x in [e('um')-.04]+[a0+i*ps for i in range(7)]]+[('riser',a0-.1,.26,k2-a0+.1),('3d/explode',k2,.42),('3d/sobe',b1-.10,.42),('3d/passo_gigante',e('aranha')-.05,.75),('3d/passo_gigante',e('aranha')+.30,.55),('3d/ruir',e('um',2)-.10,.55,1.1),('3d/colosso_geme',e('verme')-.05,.48,1.2),('3d/onda',e('uma',1)-.10,.42,1.0),('whoosh',e('uma',1)+.12,.55),('3d/sobe',e('fênix')-.15,.36),('3d/vento',b1,.34,c1-b1),('3d/teclado',c1,.40,c2-c1),('3d/bip',e('arquivos'),.22),('whoosh',c2,.30)]+[('3d/toc',m0+i*mp+.12,.34) for i in range(8)]+[('3d/luz_desce',b4,.34,1.2),('3d/vento',b4,.36,d-b4),('3d/passo_gigante',b5+.05,.55),('3d/passo_gigante',b5+.55,.45),('3d/rosnado',e('casa')+.05,.30,1.0)]
def _ev_casa(d):
    e=em_('casa-vazia');b1=e('então')-.16;b2=e('parecia')-.16;ps=(e('ficou')-.57)/7;to=e('alguém')-.05
    return [('3d/vento',0,.34,d)]+[('3d/sopro' if i%2 else '3d/apaga',.02+i*ps,.34) for i in range(8)]+[('3d/lamento_curto',e('foram')+.05,.30)]+[('3d/bota_pisa',b1+.12+.60*i,.36) for i in range(3)]+[('3d/bota_pisa',b2+.10,.34),('3d/barro',to-.12,.46),('3d/coracao',e('porque')+.05,.30,1.4)]
def _ev_maquete(d):
    e=em_('maquete');c0=e('com')-.14;g=e('gigantes')+.02;c1=e('mundo')-.22;c2=e('hoje')-.14;c3=e('coisas')-.10
    return [('3d/casco_manco',0,.24,c0),('3d/toc',e('criador')-.05,.26),('whoosh',c0-.04,.42),('3d/tomba',g-.03,.70,1.0),('3d/passo_gigante',g,.90),('3d/pedra_cai',g+.10,.42,1.1),('3d/bufada',g+.30,.32),('3d/ruir',c1+.08,.55,e('menor')-c1+.1),('3d/racha',e('parecer'),.34),('3d/arrasta',c2+.02,.42,.7),('whoosh',c2+.12,.45),('3d/ruir',c2+.25,.30,.9),('3d/sobe',c2+.35,.34),('3d/vento',c2+.3,.46,d-c2-.3),('3d/galope',c3-.05,.42,d-c3+.05)]
def _ev_creditos(d):
    e=em_('creditos');b1=e('aí')-.14;b2=e('nos')-.20;a=e('agradecimento')
    return [('3d/teclado',0,.34,1.8),('3d/teclado',2.4,.26,1.8),('3d/tique',.1,.22,b1-.1),('3d/vento',0,.14,b1)]+[('3d/pagina',.5+.62*i,.28) for i in range(7)]+[('3d/liga',b1,.40),('3d/passo_gigante',b1+.25,.45),('3d/galope',b1+.05,.28,b2-b1),('3d/taiko',e('dezoito'),.40),('3d/sobe',e('refizeram')-.15,.48),('3d/sininho',e('inteiro')+.05,.34),('3d/liga',b2,.24),('3d/rangido',e('tinha')+.10,.26),('3d/plim',a-.03,.50),('3d/fanfarra',a+.10,.24),('3d/toc',e('ele')+.06,.44),('3d/sininho',e('ele')+.12,.34)]
def _ev_mapa(d):
    e=em_('mapa-cheio');b2=e('tem')-.14;b3=e('outra',fim=True)+.04;b4=b3+1.10;g=b4+.96
    return [('3d/vento',0,.30,b4),('3d/pagina',.08,.34),('3d/bufada',e('gigante')+.15,.24),('whoosh',e('canto')-.10,.36),('3d/vento',e('canto'),.28,b2-e('canto')),('3d/assobio',e('mundo')+.05,.20,1.0),('3d/relincho',e('procurando')+.1,.16,.9),('3d/pagina',b3+.02,.50),('3d/pagina',b3+.22,.44),('whoosh',b3+.42,.50),('3d/colosso_geme',b3+.38,.42,1.3),('3d/corrida',b4,.50,.32),('3d/toc',b4+.50,.44),('3d/monta',b4+.58,.50),('3d/relincho',b4+.78,.36,.9),('3d/galope',g,.58,d-g)]
EV={'nuvem':_ev_nuvem,'lugar-vazio':_ev_lugar,'procurando':_ev_procurando,'dezesseis':_ev_dezesseis,'forum':_ev_forum,'tentativas':_ev_tentativas,'represa':_ev_represa,'giz':_ev_giz,'oito':_ev_oito,'casa-vazia':_ev_casa,'maquete':_ev_maquete,'creditos':_ev_creditos,'mapa-cheio':_ev_mapa}
def curvas(S,tot):
    """trilha por cena. Some no NÃO EXISTE e do outro lado do pano, na represa; cresce nos oito, baixa na casa vazia, abre no horizonte e no nome, e termina no volume em que o gancho comeca"""
    a=lambda c,*k:S[c][0]+em(c,*k);f=lambda c:S[c][0];z=lambda c:sum(S[c])
    tr=[(0,.50),(TS+.9,.52),(TT-.06,.50),(TT+.04,.04),(3.7,.06),(a('nuvem','lugar'),.26),(f('lugar-vazio')+.4,.36),(a('lugar-vazio','espada'),.44),(a('lugar-vazio','esperei')+.3,.20),(a('lugar-vazio','apareceu'),.12),(a('lugar-vazio','então')-.1,.08),(z('lugar-vazio')-.2,.16),(f('procurando')+.3,.36),(a('procurando','inteiro'),.44),(a('procurando','por'),.52)]
    tr+=[(f('dezesseis')+.2,.50),(a('dezesseis','colossus'),.60),(a('dezesseis','mundo'),.42),(a('dezesseis','só'),.38),(a('dezesseis','cada')-.2,.44),(a('dezesseis','tamanho'),.60),(a('dezesseis','prédio'),.60),(a('dezesseis','só',1),.20),(z('dezesseis')-.5,.20),(f('forum')+.4,.34),(a('forum','quase'),.42),(a('forum','vinte'),.46),(a('forum','isso')-.1,.40),(a('forum','livro')+.8,.14)]
    tr+=[(f('tentativas')+.3,.46),(a('tentativas','gente'),.46),(a('tentativas','trampolim'),.54),(a('tentativas','trampolim')+.5,.20),(f('represa')+.3,.30),(a('represa','fora'),.28),(a('represa','tinha')-.15,.06),(a('represa','gigante'),.26),(a('represa','esquecida'),.24),(a('represa','nada')-.3,.06),(a('represa','era'),.10),(z('represa'),.24),(f('giz')+.5,.32),(a('giz','arrepiou'),.26),(a('giz','quarenta'),.48),(a('giz','era'),.32),(a('giz','cortou'),.40),(a('giz','dezesseis'),.30),(z('giz')-.2,.24)]
    tr+=[(f('oito')+.3,.28),(a('oito','faltavam'),.36),(a('oito','oito'),.60),(a('oito','aranha'),.62),(a('oito','fênix'),.64),(a('oito','revirou'),.34),(a('oito','achou'),.38),(a('oito','aquela'),.50),(a('oito','casa'),.42),(f('casa-vazia')+.4,.26),(a('casa-vazia','ficou'),.12),(a('casa-vazia','então'),.18),(a('casa-vazia','parecia'),.24),(a('casa-vazia','mesmo'),.34)]
    tr+=[(f('maquete')+.3,.40),(a('maquete','gigantes')-.1,.44),(a('maquete','gigantes')+.1,.18),(a('maquete','menor'),.14),(a('maquete','hoje'),.30),(a('maquete','coisas'),.58),(z('maquete')-.2,.54),(f('creditos')+.4,.40),(a('creditos','aí'),.44),(a('creditos','refizeram'),.56),(a('creditos','nos'),.30),(a('creditos','agradecimento'),.58),(a('creditos','ele'),.62),(z('creditos')-.2,.48)]
    tr+=[(f('mapa-cheio')+.4,.40),(a('mapa-cheio','mas'),.46),(a('mapa-cheio','mundo'),.56),(a('mapa-cheio','tem'),.40),(a('mapa-cheio','outra')+.45,.34),(z('mapa-cheio')-1.2,.50),(tot-.05,.50)]
    return sorted(tr,key=lambda p:p[0]),[(0,0),(tot,0)],[],.03
