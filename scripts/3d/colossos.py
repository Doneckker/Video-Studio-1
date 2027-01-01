"""Shadow of the Colossus: o primeiro gigante (peludo, com a clava), o cavalo preto, o mapa dos X, a planicie do gancho com a nuvem em forma de gente,
a arena de pedras com entrada e relogio de sol, as dezesseis silhuetas, os cacadores de longe, a represa e o pano de cenario.
Nasceu em productions/shadow-colossus-gigante-sumiu; tudo modelado olhando fotos (checagem.md), sem arquivo do jogo. O Donecker tem 10 de altura."""
import pecas,cv2
from gigantes import *
from gigantes import _mesa_pedra
from duelo import _contornos,_trapezios,letras,racham,de_brucos,no_ar
from povo import morador,vive,agachado,na_mao,corre,rumo
from truques import balde
from moderno import videogame
from cenas.dark_souls_2_elevador import bolas,dk
from cenas.dark_souls_patches import no_tronco
from PIL import Image,ImageDraw
J_=lambda *a:join(*[q for q in a if q is not None])
Y_=V(0,1.,0)
G.update(
 planicie_=dict(sun=(-.50,.62,.36),sunc=(1.62,1.16,.66,.93),amb=((.13,.11,.10),(.27,.29,.36)),fog=((.93,.70,.42),.0042,(.34,.46,.62),.97),expo=1.05,bloom=.42),
 arena_dia=dict(sun=(.45,.66,.40),sunc=(1.36,1.20,.94,.88),amb=((.15,.14,.13),(.28,.30,.33)),fog=((.79,.78,.66),.0052,(.47,.55,.60),.95),expo=1.04,bloom=.40),
 arena_noite=dict(sun=(-.42,.74,.34),sunc=(.34,.46,.80,.85),amb=((.035,.045,.075),(.08,.11,.19)),fog=((.060,.095,.165),.0070,(.012,.020,.052),.95),expo=1.40,bloom=.60),
 manha_=dict(sun=(.62,.46,.34),sunc=(1.50,1.04,.66,.88),amb=((.12,.12,.13),(.26,.29,.38)),fog=((.86,.66,.50),.0050,(.44,.52,.66),.96),expo=1.05,bloom=.42),
 terra_=dict(sun=(-.55,.50,.52),sunc=(1.28,1.18,.92,.86),amb=((.15,.16,.14),(.30,.33,.34)),fog=((.80,.84,.72),.0036,(.55,.63,.68),.97),expo=1.05,bloom=.48),
 maparado=dict(sun=(-.35,.80,.45),sunc=(.62,.46,.30,.80),amb=((.06,.05,.045),(.11,.10,.12)),fog=((.050,.036,.034),.0065,(.020,.016,.026),.92),expo=1.32,bloom=.66),
 quarto_n=dict(sun=(-.55,.60,.55),sunc=(.15,.18,.32,.7),amb=((.050,.046,.068),(.10,.105,.16)),fog=((.030,.032,.055),.008,(.016,.018,.036),.9),expo=1.34,bloom=.62),
 praia_=dict(sun=(.40,.80,.42),sunc=(1.66,1.40,1.02,.84),amb=((.22,.19,.15),(.34,.38,.44)),fog=((.90,.82,.66),.0050,(.34,.55,.72),.95),expo=.98,bloom=.36),
 entardecer_=dict(sun=(-.66,.34,-.30),sunc=(1.50,.72,.36,.88),amb=((.13,.10,.12),(.24,.22,.32)),fog=((.90,.50,.30),.0054,(.26,.24,.42),.96),expo=1.08,bloom=.52),
 mar_nevoa=dict(sun=(.80,.46,.40),sunc=(.98,.94,.80,.66),amb=((.16,.18,.19),(.30,.34,.37)),fog=((.60,.67,.68),.0062,(.60,.67,.68),.97),expo=1.06,bloom=.48))
# ---------- o cavalo preto do jogo: o nosso cavalo, com pelo preto, crina comprida, losango claro na testa e sela simples de couro
@unico
def _cor_agro():
    from bichos import _cavalo
    T,C,Jn,E=_cavalo();c=C.copy();l=c@V(.35,.5,.15);p=srgb('#2c2832');cla=l>.55
    c=np.where(cla[:,None],srgb('#efe8dc'),p*(.55+2.6*l[:,None]));k=(Jn=='corpo')|((Jn=='cab')&(C[:,0]>6*C[:,1]));y=T[...,1].mean(1)
    co=srgb('#5a3a26');k&=~cla;c[k]=co*(.55+1.5*l[k,None]);m=(Jn=='corpo')&(y<5.6)&(np.abs(T[...,0].mean(1))<1.70);c[m]=p*.8;return c
def agro(pose,*a,**k):
    """o cavalo preto. Mesmo uso de cavalo(): devolve malha e Ic"""
    q,Ic=cavalo(pose,*a,**k);c=_cor_agro();n=len(c);C=q[1].copy();C[:n]=c;C[n:]=srgb('#191620')*(.8+.5*(np.arange(len(C)-n)%3==0))[:,None];return (q[0],C,q[2]),Ic
# ---------- o primeiro colosso. 40 de altura em repouso; no jogo ele tem perto de dez vezes a altura de uma pessoa: usar s=2.3
PD,PD2,PD3='#a39d8c','#7d7a72','#5d5a55'           # pedra clara, media e escura
PL,PL2,PL3='#6a5c36','#4d4229','#857341'           # pelo
JV={'quadril':(None,(0,14,0)),'tronco':('quadril',(0,16,0)),'cab':('tronco',(0,28.5,5.2)),
 'bL':('tronco',(10,27,1.2)),'bR':('tronco',(-10,27,1.2)),'fL':('bL',(12.0,17.2,1.4)),'fR':('bR',(-12.0,17.2,1.4)),'mL':('fL',(12.4,7.6,1.8)),'mR':('fR',(-12.4,7.6,1.8)),
 'cL':('quadril',(4.4,13.4,0)),'cR':('quadril',(-4.4,13.4,0)),'nL':('cL',(4.9,7.6,.4)),'nR':('cR',(-4.9,7.6,.4)),'pL':('nL',(4.9,2.4,0)),'pR':('nR',(-4.9,2.4,0))}
JDON={'tronco':'spine','quadril':'spine','cab':'head','bL':'armL','bR':'armR','fL':'foreL','fR':'foreR','mL':'handL','mR':'handR'}   # nomes do Donecker, para o confere_bracos
@unico
def _valus():
    don.rng=np.random.default_rng(8);m=M();u=don.rng.uniform;pd,p2,p3=srgb(PD),srgb(PD2),srgb(PD3);f0,f1,f2=srgb(PL),srgb(PL2),srgb(PL3)
    def pelos(j,c,r,y0,y1,nl,na,comp,larg,abre=1.16,a0=0,a1=360,tr=None):   # fileiras de pelo em volta de um elipsoide
        for i in range(nl):
            y=y0+(y1-y0)*i/max(1,nl-1);h=(y-c[1])/r[1];k=math.sqrt(max(.06,1-h*h))
            for n in range(na):
                a=math.radians(a0+(a1-a0)*(n+.5*(i%2)+u(-.2,.2))/na);b=V(c[0]+r[0]*k*math.sin(a),y,c[2]+r[2]*k*math.cos(a))
                if tr and not tr(b,a): continue
                L=comp*u(.75,1.25);spike(m,b,(c[0]+r[0]*k*abre*math.sin(a)+u(-.4,.4),y-L,c[2]+r[2]*k*abre*math.cos(a)),larg*u(.85,1.2),j,(f0,f1,f2)[int(u(0,2.99))]*u(.85,1.15),4,.5)
    # quadril, barriga e peito enorme
    rocha(m,(0,13.6,0),(5.6,3.2,4.3),'quadril',PL2,musgo=2,am=.06);rocha(m,(0,18.4,.4),(6.1,4.4,4.6),'tronco',PL2,musgo=2,am=.05);rocha(m,(0,24.8,.2),(9.6,6.4,6.2),'tronco',PL2,n=6,ns=10,musgo=2,am=.05)
    pelos('tronco',(0,24.8,.2),(9.6,6.4,6.2),30.2,19.6,9,19,4.6,1.35);pelos('quadril',(0,13.8,0),(5.7,3.4,4.4),15.4,12.4,3,15,4.0,1.15)
    # tres barras de pedra na barriga, com fivela, e as tiras dos lados
    for i,(y,w) in enumerate(((20.4,7.6),(18.1,8.0),(15.8,7.4))):
        z=5.45-.25*i;box(m,(0,y,z),(w,1.45,1.0),'tronco' if i<2 else 'quadril',pd*u(.92,1.08),rot('x',4),(.96,.9));box(m,(0,y,z+.55),(1.9,1.75,.5),'tronco' if i<2 else 'quadril',p2);[box(m,(s*w*.40,y,z+.50),(.5,1.1,.3),'tronco' if i<2 else 'quadril',p3) for s in(-1,1)]
    for s in(-1,1):
        for k in range(3): x=s*(4.2+.75*k);box(m,(x,11.6-.3*k,4.2-.9*k),(.62,4.4,.22),'quadril',srgb('#54402c')*u(.8,1.2),rot('z',s*5));box(m,(x+s*.18,9.3-.3*k,4.25-.9*k),(.75,.6,.3),'quadril',pd)
    # costas: plataformas de pedra em degraus
    for x,y,z,w,h,d in((0,30.6,-3.6,9.6,1.5,4.4),(0,31.9,-3.8,6.2,1.2,3.2),(-3.0,26.2,-6.3,4.4,3.2,1.6),(3.2,25.2,-6.2,3.8,2.6,1.5),(0,21.6,-5.2,5.4,2.0,1.5)): box(m,(x,y,z),(w,h,d),'tronco',pd*u(.86,1.06),rot('x',-10),(.93,.9))
    for i in range(7): box(m,(-3.9+1.3*i,31.6,-1.5),(.72,.62,.5),'tronco',p2*u(.9,1.1))
    # cabeca baixa, enfiada entre os ombros: pelo em cima, mascara de pedra com focinho de touro
    rocha(m,(0,29.0,6.2),(3.5,3.5,3.4),'cab',PL2,n=6,ns=10,am=.04,q=.8,musgo=2);pelos('cab',(0,29.0,6.0),(3.5,3.5,3.4),31.9,28.2,4,15,2.6,.85,1.22,35,325)
    box(m,(0,30.55,8.85),(6.3,1.25,1.3),'cab',pd,rot('x',-10),(.92,.8));box(m,(0,31.35,8.15),(3.9,.9,1.7),'cab',pd*.93,rot('x',-22),(.8,.7))
    for s in(-1,1):
        lathe(m,[(-.3,1.02),(.9,.92),(1.5,.60),(1.9,.22)],'cab',pd*.96,(s*3.2,30.5,7.6),rot('z',-s*78)@rot('x',-8),seg=7)          # os dois cotocos, feito orelha ou chifre
        box(m,(s*2.15,28.35,8.75),(1.6,3.0,1.1),'cab',p2,rot('y',s*16),(.95,.85));m.quad(V(s*.72,29.92,9.50),V(s*2.35,29.86,9.20),V(s*2.35,28.66,9.28),V(s*.72,28.60,9.58),srgb('#15120f'),'cab',v=0)   # a maca do rosto e o fundo do olho
        for k in range(5): a=math.radians(-60+30*k);spike(m,(s*(2.4+.3*math.cos(a)),27.2-.2*k,7.4-.5*k),(s*(2.9+.25*k),23.6-.3*k,7.6-.5*k),.85,'cab',(f0,f1,f2)[k%3],4,.5)   # a barba dos lados
    box(m,(0,28.9,9.45),(1.55,2.7,1.2),'cab',pd*1.03,rot('x',-14),(.9,.7));box(m,(0,27.15,10.05),(3.5,2.1,2.5),'cab',pd,rot('x',6),(.82,.8));box(m,(0,26.0,9.55),(3.2,.55,2.3),'cab',srgb('#1c1715'),rot('x',6));box(m,(0,25.35,9.3),(3.0,1.0,2.2),'cab',p2,rot('x',6),(1.05,1.05))
    for s in(-1,1): box(m,(s*.85,27.35,11.28),(.72,.62,.25),'cab',srgb('#15110f'),rot('z',s*16));m.quad(V(s*.35,26.55,11.32),V(s*1.35,26.55,11.2),V(s*1.3,26.35,11.2),V(s*.35,26.35,11.32),p3,'cab')
    for s,N in((1,'L'),(-1,'R')):
        # ombro: placa em degraus por cima do pelo
        rocha(m,(s*10.3,27.0,1.0),(4.3,4.2,4.3),'b'+N,PL2,musgo=2,am=.05);pelos('b'+N,(s*10.3,27.0,1.0),(4.3,4.4,4.3),29.6,22.6,6,13,4.2,1.15)
        box(m,(s*10.8,31.0,.6),(6.6,1.3,6.4),'b'+N,pd,rot('z',-s*9),(.92,.92));box(m,(s*10.6,32.0,.4),(4.6,1.0,4.4),'b'+N,pd*.92,rot('z',-s*9),(.9,.9));[box(m,(s*(8.6+1.5*k),30.1-.24*k,3.95),(1.0,1.5,.5),'b'+N,p2*u(.9,1.1)) for k in range(4)]
        rocha(m,(s*11.8,20.0,1.3),(2.35,4.4,2.4),'b'+N,PD2,musgo=2,am=.05);lathe(m,[(-.8,2.9),(.8,2.9)],'b'+N,pd,(s*11.9,18.9,1.3),seg=10)          # argola do braco
        # antebraco comprido, de pedra, com duas argolas e placas quadradas
        lathe(m,[(0,2.5),(2.0,3.0),(6.4,3.25),(8.6,2.6)],'f'+N,p2,(s*12.2,8.2,1.6),seg=10)
        for y,r in((9.0,3.45),(15.4,3.15)): lathe(m,[(-.65,r),(-.4,r+.35),(.4,r+.35),(.65,r)],'f'+N,pd,(s*12.2,y,1.6),seg=12)
        for i in range(8):
            a=2*math.pi*(i+.5)/8;R=rot('y',math.degrees(a));box(m,V(s*12.2,12.2,1.6)+R@V(0,0,3.25),(1.95,4.0,.7),'f'+N,pd*u(.88,1.08),R,(.94,.9));box(m,V(s*12.2,12.2,1.6)+R@V(0,0,3.66),(1.0,2.2,.3),'f'+N,p3,R)
        # mao: palma, quatro dedos e polegar, fechada
        rocha(m,(s*12.4,5.9,2.0),(2.1,2.0,2.3),'m'+N,PD2,am=.04,musgo=2)
        for i in range(4): z=.35+1.10*i;box(m,(s*12.9,3.9,z),(1.5,1.9,.98),'m'+N,pd*u(.86,1.0),rot('z',-s*8));box(m,(s*11.6,2.9,z),(1.9,1.1,.94),'m'+N,pd*u(.80,.94),rot('z',s*10))
        box(m,(s*10.7,4.7,3.7),(1.2,2.5,1.1),'m'+N,pd*.9,rot('z',s*22))
        # pernas curtas: placa na coxa e no joelho, pelo atras da canela e a base redonda entalhada
        rocha(m,(s*4.7,10.6,.2),(3.0,4.2,3.2),'c'+N,PL2,musgo=2,am=.05);pelos('c'+N,(s*4.7,10.8,.2),(3.0,4.0,3.2),12.6,9.0,3,11,3.0,.95);box(m,(s*5.3,10.8,3.2),(3.3,3.6,.8),'c'+N,pd*u(.92,1.04),rot('y',s*14)@rot('x',-6),(.88,.9))
        rocha(m,(s*4.9,5.4,.3),(2.5,3.5,2.6),'n'+N,PD2,musgo=2,am=.05);box(m,(s*4.9,7.9,2.7),(2.9,2.5,1.2),'n'+N,pd,rot('x',-8),(.78,.8));box(m,(s*4.9,5.2,2.75),(2.2,2.8,.7),'n'+N,pd*.9);pelos('n'+N,(s*4.9,5.6,.1),(2.7,3.0,2.8),7.6,5.0,3,9,3.2,.9,1.25,95,265)
        lathe(m,[(0,4.1),(.5,4.25),(1.25,4.25),(1.3,3.75),(2.2,3.6),(2.25,3.15),(3.0,2.9)],'p'+N,pd,(s*4.9,0,.5),seg=14,cols=[p3,p2,pd,pd*.95,p2,pd])
        for i in range(12): a=2*math.pi*(i+.5)/12;R=rot('y',math.degrees(a));box(m,V(s*4.9,.85,.5)+R@V(0,0,4.2),(1.1,.62,.3),'p'+N,p3,R)
    n=len(m.t)
    for s in(-1,1):   # olhos redondos acesos
        o=V(s*1.52,29.26,9.52);[m.tri(o,o+V(.56*math.cos(a),.56*math.sin(a),-.05),o+V(.56*math.cos(a+.79),.56*math.sin(a+.79),-.05),srgb('#8ff2ea'),'cab') for a in np.linspace(0,6.283,9)[:8]]
    n2=len(m.t);o=V(0,32.35,6.2)   # o sinal no alto da cabeca
    for a,b in((V(-1.1,0,-.9),V(1.1,0,-.9)),(V(0,0,-1.5),V(0,0,1.4)),(V(-.8,0,.5),V(0,0,1.4)),(V(.8,0,.5),V(0,0,1.4))): d=b-a;box(m,o+(a+b)/2,(.20,np.linalg.norm(d),.16),'cab',srgb('#a8fbff'),align(V(0,1,0),d))
    T,C,E=static(m);E[n:n2]=2.6;E[n2:]=1.6;return T,C,np.array(m.j),E
@unico
def clava_v():
    """a clava: cabo curto, pescoco que alarga e a cabeca de oito lados, de lajes presas por duas cintas. Mao na origem, cabeca para +y"""
    m=M();c,d,e=srgb('#8f8a7e'),srgb('#6d6a64'),srgb('#4f4c49');r=don.rng
    lathe(m,[(-4.4,.9),(-4.0,1.5),(-3.1,1.5),(-2.9,1.05),(3.0,1.15)],'x',d,seg=8);lathe(m,[(3.0,1.5),(3.7,1.7),(4.0,1.35),(9.0,2.5)],'x',c,seg=8,cols=[e,e,c])
    lathe(m,[(9.0,2.6),(10.2,4.6),(18.4,5.1),(19.6,4.0),(20.2,2.4)],'x',d,seg=8,ph=.5)
    for i in range(8):
        R=rot('y',45*i+45);a=R@V(0,0,1)
        for y in(11.9,16.2): box(m,a*4.62+V(0,y,0),(3.1,3.7,.9),'x',c*r.uniform(.86,1.12),R,(.94,.9))
    for y in(10.0,14.1,18.3): lathe(m,[(-.42,5.05),(-.3,5.45),(.3,5.45),(.42,5.05)],'x',e,(0,y,0),seg=8)
    return static(m)
def v_pe(t,**k):
    """de pe, curvado, respirando"""
    b=math.sin(t*1.05);d={'quadril':(3,0,1.0*math.sin(t*.5)),'tronco':(13+1.3*b,2*math.sin(t*.45),0),'cab':(-8+1.5*math.sin(t*.8),6*math.sin(t*.4),0),'bL':(-16-2*b,0,6+b),'bR':(-16-2*b,0,-7-b),'fL':(-16,0,-2),'fR':(-20,0,2),'mL':(0,0,0),'mR':(0,0,0),'cL':(-10,0,5),'nL':(13,0,0),'pL':(-6,0,-5),'cR':(3,0,-5),'nR':(6,0,0),'pR':(-12,0,5)};d.update(k);return d
def v_deitado(t=0,**k):
    """encolhido no chao, como um morro de pelo e pedra"""
    d={'quadril':(34,0,0),'tronco':(44+.8*math.sin(t*1.1),0,0),'cab':(22,0,0),'cL':(-118,0,9),'nL':(118,0,0),'pL':(-34,0,-9),'cR':(-118,0,-9),'nR':(118,0,0),'pR':(-34,0,9),'bL':(-88,0,6),'bR':(-88,0,-6),'fL':(-22,0,0),'fR':(-22,0,0)};d.update(k);return d
def v_ergue(k,t=0,clava=1.,**a):
    """de encolhido (k=0) a de pe (k=1). clava 0..1: no fim, levanta a clava por cima da cabeca"""
    meio={'quadril':(20,0,0),'tronco':(40,0,0),'cab':(-16,0,0),'cL':(-82,0,9),'nL':(84,0,0),'pL':(-22,0,-9),'cR':(-34,0,-9),'nR':(74,0,0),'pR':(-60,0,9),'bL':(-64,0,10),'bR':(-44,0,-14),'fL':(-14,0,0),'fR':(-30,0,0)}
    p=pm(v_deitado(t),meio,rampa(k,0,.45)) if k<.45 else pm(meio,v_pe(t),rampa(k,.45,1.));g=clava
    if g>0: p=pm(p,v_pe(t,tronco=(2,8,-4),cab=(-20,-4,0),bR=(-148,0,-16),fR=(-26,0,8),mR=(-20,0,0),bL=(-20,0,24),fL=(-34,0,0)),g)
    p.update(a);return p
def valus(pose,o=(0,0,0),yaw=0,s=1.,t=0,clava=True,olhos=1.,cor=None,chao=True,dirc=(.05,-.80,.60)):
    """o primeiro colosso. chao: o pe mais baixo fica em o[1]. dirc: para onde aponta a clava, no espaco da mao direita. Devolve malha e I_: 'g' (junta, ponto), 'R', 'clava' (ponta)"""
    T,C,Jn,E=_valus();W=mats_b(pose,JV);q=np.empty_like(T)
    for j in JV:
        i=Jn==j
        if i.any(): q[i]=T[i]@W[j][0].T+W[j][1]
    dy=-min(q[Jn==p][...,1].min() for p in('pL','pR')) if chao else 0;q[...,1]+=dy;Rm=rot('y',yaw);O=V(*o);f=lambda p:np.asarray(p,float)@Rm.T*s+O;g=lambda j,p:f(W[j][0]@V(*p)+W[j][1]+V(0,dy,0))
    E=np.where(E>0,E*olhos,0);L=[(f(q),C,E)];I_={'W':{**W,**{a+n:W[b+n] for a,b in(('arm','b'),('fore','f'),('hand','m')) for n in 'LR'},'spine':W['tronco'],'head':W['cab']},'juntas':[JDON.get(j,j) for j in Jn],'f':f,'g':g,'R':lambda j:Rm@W[j][0],'s':s}
    if clava: R=W['mR'][0]@align(Y_,V(*dirc));h=W['mR'][0]@V(-11.9,3.5,1.9)+W['mR'][1]+V(0,dy,0);c=clava_v();L.append((f(c[0]@R.T+h),c[1],c[2]));I_['juntas']+=['clava']*len(c[2]);I_['clava']=f(h+R@V(0,15,0))
    r=J_(*L);return (r if cor is None else tint(r,cor[0],cor[1])),I_
# ---------- o mapa dobrado, com os X
MW,MH=3.6,2.7
XM=[(-1.22,.62),(.52,.88),(1.30,-.52),(-.62,-.86),(-.50,.34),(-1.40,-.35),(.34,-.52),(.95,.30),(1.42,.98),(-1.05,-1.02),(.72,-1.02),(-.40,1.04),(1.02,-.16),(-.98,.16),(.26,.34),(1.48,-1.06)]
def _tr(m,a,b,w,z,c): a,b=V(a[0],a[1],z),V(b[0],b[1],z);d=b-a;l=np.linalg.norm(d);box(m,(a+b)/2,(w,l+w*.5,.012),'x',c,align(Y_,d/max(l,1e-6)))
@unico
def _mapa_base():
    """a folha e o desenho da terra (sem os X), centro na origem, frente +z"""
    m=M();r=don.rng;c=srgb('#dcc596');t_=srgb('#5b4030');nx,ny=12,8;X=np.linspace(-MW/2,MW/2,nx+1);Y=np.linspace(-MH/2,MH/2,ny+1);b=lambda i,j:V(X[i]+(r2[i,j] if i in(0,nx) else 0),Y[j]+(r2[j,i] if j in(0,ny) else 0),0);r2=np.random.default_rng(4).uniform(-.05,.05,(nx+1,nx+1))
    for i in range(nx):
        for j in range(ny):
            q=[b(i,j),b(i+1,j),b(i+1,j+1),b(i,j+1)];bd=i in(0,nx-1) or j in(0,ny-1);k=c*(.80 if bd else 1.)*r.uniform(.95,1.05)*(.90 if i in(5,6) and i==5 or j==3 else 1);m.quad(*q,k,'x',v=.02);m.quad(*[p-V(0,0,.03) for p in q[::-1]],c*.74,'x',v=.03)
    z=.016;a0=[(-1.62,-.2),(-1.5,.55),(-1.1,1.05),(-.5,1.2),(.1,1.08),(.75,1.2),(1.3,1.12),(1.64,.6),(1.55,0),(1.66,-.6),(1.3,-1.14),(.6,-1.2),(0,-1.1),(-.7,-1.22),(-1.35,-1.0),(-1.62,-.2)]
    for p,q in zip(a0,a0[1:]):   # a costa, tremida
        n=5;L=[mix(p,q,i/n)+np.append(r.uniform(-.03,.03,2),[])*(0<i<n) for i in range(n+1)];[_tr(m,L[i],L[i+1],.035,z,t_) for i in range(n)]
    for x,y,s in((-.95,.80,1),(-.74,.72,.8),(.16,.62,1.1),(.38,.70,.8),(1.12,.66,1),(-1.22,-.10,.8),(-.2,-.80,1),(.02,-.86,.8),(1.24,-.86,.9),(.60,.05,.7),(-.80,-.5,.9)): h=.17*s;_tr(m,(x-h*.8,y-h*.5),(x,y+h*.6),.030,z,t_);_tr(m,(x,y+h*.6),(x+h*.8,y-h*.5),.030,z,t_);_tr(m,(x+.02,y+h*.35),(x+h*.35,y-h*.45),.018,z,t_)
    P=[(-.06,1.02),(-.12,.5),(.02,.06),(-.06,-.4),(.16,-1.0)];[_tr(m,P[i],P[i+1],.055,z-.002,srgb('#8a9a92')) for i in range(4)]   # rio
    for i in range(9): x=-.02+.155*i;_tr(m,(x,.06+.02*i),(x+.10,.075+.02*i),.050,z,t_*1.4)   # a ponte comprida
    lathe(m,[(0,.10),(.02,.10)],'x',t_,(-.05,.06,z-.01),rot('x',90),seg=8);o=(-1.38,-.80)
    for i in range(4): a=math.pi/2*i;_tr(m,o,(o[0]+.20*math.cos(a),o[1]+.20*math.sin(a)),.03,z,t_)
    return static(m)
@unico
def _traco_x(): m=M();_tr(m,(-.125,-.125),(.125,.125),.062,.030,srgb('#a31f16'));n=len(m.t);_tr(m,(-.125,.125),(.125,-.125),.062,.032,srgb('#a31f16'));T,C,E=static(m);return (T[:n],C[:n],E[:n]),(T[n:],C[n:],E[n:])
def _xis(nx,risca,brilho,t,sx=1.):
    L=[]
    for i in range(min(nx+(risca>0),len(XM))):
        k=1. if i<nx else risca;gi=17*math.sin(i*2.3);P=V(*XM[i],0);b=brilho if np.isscalar(brilho) else brilho[i] if i<len(brilho) else 0
        for n,q in enumerate(_traco_x()):
            f=min(1,max(0,k*2-n))
            if f<=.01: continue
            p0=V(-.125,(-.125 if n==0 else .125),0);T=(q[0]-p0)*[1,1,1];d=V(1,1 if n==0 else -1,0)/math.sqrt(2);a=T@d;T=T-np.minimum(0,f*.36-a)[...,None]*-d;T=(T+p0)*sx@rot('z',gi).T+P;C,E=q[1],q[2]
            if b>0: w=.75+.25*math.sin(t*3+i);C=mix(C,np.tile(srgb('#9fe4ff'),(len(E),1)),min(1,b));E=np.full(len(E),2.4*b*w)
            L.append((T,C,E))
    return J_(*L) if L else None
def mapa(ab=1.,nx=3,risca=0.,brilho=0.,s=1.,t=0,sx=1.,enrola=0.):
    """O OBJETO DO VIDEO: o mapa dele, 3.6 x 2.7, centro na origem e frente para +z. ab: 0 dobrado em quatro, .5 meio aberto, 1 aberto. nx: quantos X ja riscados (ate 16);
    risca 0..1: o proximo X sendo feito (o ponto dele e XM[nx]); brilho: X acesos (numero ou lista, um por X). sx: tamanho dos X"""
    q=J_(_mapa_base(),_xis(nx,risca,brilho,t,sx));T,C,E=q;c=T.mean(1);x=min(1,ab*2);y=max(0,ab*2-1);L=[]
    if ab>=.999: onda=.05*np.sin(T[...,0]*1.7+t*1.3)+.03*np.sin(T[...,1]*2.3+t);return put((T+np.stack([T[...,0]*0,T[...,0]*0,onda],-1),C,E),s=s)
    R1,R2=rot('y',-176*(1-x)),rot('x',176*(1-y))
    for sx_ in(0,1):
        for sy in(0,1):
            k=((c[:,0]>0)==bool(sx_))&((c[:,1]>0)==bool(sy));p=T[k].copy()
            if not sy: p=p@R2.T-V(0,0,.06*(1-y))
            if sx_: p=p@R1.T+V(0,0,.11*(1-x))
            L.append((p,C[k],E[k]))
    r=J_(*L);return put((r[0]+V(MW/4*(1-x),-MH/4*(1-y),0),r[1],r[2]),s=s)
def mapa_sela(Ic,s=1.,nx=3):
    """o mapa dobrado, preso na sela por duas tiras, do lado esquerdo do cavalo (x+), atras da perna de quem monta"""
    m=M();c=srgb('#4a2c1a');q=put(mapa(0.,nx),(0,0,.0),R=rot('y',90)@rot('z',4),s=.86);[box(m,(.10,0,z),(.30,1.42,.16),'x',c) for z in(-.42,.42)];b=static(m);r=J_(q,b);p=V(1.86,6.15,-2.05);R=Ic['R']('corpo');return (r[0]*s*Ic['s']@R.T+Ic['g']('corpo',p),r[1],r[2])
def segura_mapa(pose,face,o=(0,0,0),yaw=0,t=0,ab=1.,nx=3,alto=4.55,frente=2.05,inc=-38,abre=1.,mapa_k=None,so=None,**k):
    """o Donecker com o mapa nas duas maos. inc: inclinacao (0 em pe, -90 deitado virado para cima); o desenho fica virado para o rosto dele. abre: distancia das maos. Devolve (malha, W, centro, R do mapa)"""
    w=(MW/2-.05)*.62*(abre if ab>.9 else mix(.5,abre,max(0,ab-.5)*2))*.98;s_=.62;H=(('L',(w,alto,frente)),('R',(-w,alto,frente)));kw=dict(maos='pinca',pulso={'L':((-.35,.55,.75),(-.8,-.1,.1)),'R':((.35,.55,.75),(.8,-.1,.1))},sem=('sword',));kw.update(k)
    q=posed(pose,face,o,yaw,t=t,hand=H if so is None else tuple(h for h in H if h[0] in so)+tuple(k.get('hand_',())),**{a:b for a,b in kw.items() if a!='hand_'});W=q[3];pL,pR=palma(W,'L',.10,.34)[0],palma(W,'R',.10,.34)[0]
    if so=='L': pR=pL-rot('y',yaw)@V(2*w,0,0)
    if so=='R': pL=pR+rot('y',yaw)@V(2*w,0,0)
    x=pR-pL;x/=np.linalg.norm(x);up=rot('y',yaw)@rot('x',-inc)@V(0,1,0);z=np.cross(x,up);z/=np.linalg.norm(z);up=np.cross(z,x);R=np.stack([x,up,z],1);ce=(pL+pR)/2+up*.25;return J_(q[:3],put(mapa(ab,nx,s=s_,t=t,**(mapa_k or {})),ce,R=R)),W,ce,R
# ---------- a planicie do gancho (e da ultima cena)
def relvado(ext=150,n=64,cores=('#8d8a44','#a89a4c','#75793c'),seed=3,amp=.10,furo=None,pot=1.5,esc=1.):
    """chao de capim com manchas de cor"""
    r=np.random.default_rng(seed);u=np.linspace(-1,1,n);xs=np.sign(u)*np.abs(u)**pot*ext;m=M();C_=[srgb(c) for c in cores];f=r.uniform(0,6.28,6);g=np.zeros((n,n,3))
    for i in range(n):
        for k in range(n): x,z=xs[i],xs[k];d=math.hypot(x,z);j=(ext/n)*.20*min(1,d/20);g[i,k]=[x+r.uniform(-j,j),r.uniform(-amp,0)*min(1,d/5)*(1+d/40),z+r.uniform(-j,j)]
    for i in range(n-1):
        for k in range(n-1):
            x,z=(g[i,k]+g[i+1,k+1])[[0,2]]/2
            if furo and furo(x,z): continue
            v=.5+.28*math.sin(x*.13*esc+f[0]+math.sin(z*.09*esc))+.28*math.sin(z*.17*esc+f[1]+x*.06*esc);c=mix(C_[0],C_[1],min(1,max(0,v*2-.6)));c=mix(c,C_[2],max(0,.45-v)*1.6);m.quad(g[i,k],g[i+1,k],g[i+1,k+1],g[i,k+1],c,'x',v=.07)
    return static(m)
@unico
def _capim(n=900,r0=2.,r1=60.,seed=5,h0=.5,h1=1.3,cores=('#8f8c46','#b3a354','#6f7a3c','#c2ab62'),pot=.75):
    m=M();r=np.random.default_rng(seed);don.rng=np.random.default_rng(seed)
    for i in range(n): a=r.uniform(0,6.283);R=r0+(r1-r0)*r.random()**pot;tufo(m,(R*math.sin(a),-.12,R*math.cos(a)),r.uniform(h0,h1),'x',cores[i%len(cores)],4)
    return static(m)
def venta(q,t,k=1.):
    """capim balancando: desloca o que esta acima do chao"""
    T=q[0].copy();y=np.maximum(0,T[...,1]);w=np.sin(t*2.7+T[...,0]*.21+T[...,2]*.16)+.45*np.sin(t*6.1+T[...,0]*.9);T[...,0]+=k*y*(.16*w+.10);T[...,2]+=k*y*.07*w;return T,q[1],q[2]
@unico
def _fundo_plano(cor='#9a8a6c',perto=150.,seed=12,arcos=True):
    """mesas de pedra de topo reto, ao longe, e um pedaco da ponte comprida"""
    L=[horizonte(-2.,cor,perto)];m=M();c=srgb('#a3967f')
    if arcos:
        for i in range(12): x=-120+21*i;z=-205;box(m,(x,20,z),(4,52,5),'x',c*.95,tap=(.8,.8));box(m,(x+10.5,46,z),(21,4,5.4),'x',c)
    for x,z,s in((-58,-74,1.4),(66,-88,1.7),(-84,20,1.5),(52,46,1.2)): arvore_seca(m,(x,-.3,z),s)
    for x,z,h in((-36,-58,15),(-41,-50,9),(44,-64,17),(50,-57,7)): pillar(m,(x,-.6,z),h,1.9,RUINA,4 if x<0 else -5)
    L.append(static(m));return J_(*L)
def arvore_seca(m,o,s=1.,seed=1,c='#5a4a40'):
    r=np.random.default_rng(seed);o=V(*o);c=srgb(c)
    def g(p,d,L,w,k):
        q=p+d*L;lathe(m,[(0,w),(L,w*.62)],'x',c*r.uniform(.85,1.15),p,align(Y_,d),seg=5)
        if k: [g(q,(lambda v:v/np.linalg.norm(v))(d+V(*r.uniform(-.75,.75,3))*V(1,.5,1)),L*r.uniform(.55,.8),w*.6,k-1) for _ in range(3 if k>1 else 2)]
    g(o,V(.06,1,.02)/1.002,5.*s,.42*s,3)
def planicie(t,o=(0,0,0),vento=1.):
    """O LUGAR DO GANCHO: capim dourado ate perder de vista, mesas de pedra e a ponte no fundo. o: centro do capim alto (segue a camera aos saltos de 40)"""
    return J_(relvado_p(),venta(_capim(1500,1.5,74.,5,.35,1.0),t,vento),_fundo_plano())
@unico
def relvado_p(): return relvado(150,68,('#9a9348','#bda758','#7d8240'),3,.06)
# a nuvem com ombros e cabeca: as mesmas bolas fazem a sombra no chao e a nuvem no ceu. (x, y, raio), altura total perto de 24
NUV=[(0,22.4,3.7),(-1.3,23.9,2.7),(1.4,23.8,2.6),(0,18.6,2.3),(-2.9,16.2,2.5),(2.9,16.2,2.5),(-6.2,15.6,2.9),(6.2,15.6,2.9),(-9.4,14.2,2.9),(9.4,14.2,2.9),(0,13.6,4.3),(-3.9,12.0,3.7),(3.9,12.0,3.7),(0,8.8,4.3),(-2.6,7.0,3.4),(2.6,7.0,3.4),
 (-11.6,10.9,2.3),(-12.4,7.9,2.0),(-12.2,5.0,2.1),(11.6,10.9,2.3),(12.4,7.9,2.0),(12.2,5.0,2.1),(0,4.4,3.9),(-3.4,3.0,3.0),(3.4,3.0,3.0),(-4.6,.2,2.6),(4.6,.2,2.6),(-5.2,-2.4,2.3),(5.2,-2.4,2.3)]
def sombra_nuvem(o,clima_,t=0,s=1.,corre_=1.,h=90.,giro=0,achata=1.,abre=0.):
    """a sombra DE VERDADE: uma placa com o desenho da nuvem, no alto e fora da camera, que tampa o sol. o: onde ficam os pes da sombra no chao; a cabeca aponta para -z (giro=0),
    isto e, para longe de uma camera que olha para -z: na tela ela aparece de pe. corre_: bracos balancando. abre 0..1: vira nuvem comum (as bolas se espalham). Usar ext grande"""
    L=V(*G[clima_]['sun']) if isinstance(clima_,str) else V(*clima_['sun']);L=L/np.linalg.norm(L);m=M();R=rot('y',giro);O=V(*o);d=L*(h/L[1]);b=math.sin(t*9.)*corre_
    for i,(x,y,r) in enumerate(NUV):
        dy=0
        if abs(x)>10 : dy=2.6*b*(1 if x>0 else -1)*(1 if y<11 else .4);x-=math.copysign(1.4*abs(b),x)*(y<8)
        if y<1: dy=1.8*b*(1 if x>0 else -1)
        q=1+.05*math.sin(t*3+i*1.7);x,y=x*(1+.35*abre),(y+dy)*(1-.35*abre)+3*abre;c=O+R@V(x*s,0,-y*s*achata)+d;P=[c+R@V(r*q*s*math.cos(a),0,r*q*s*achata*math.sin(a)) for a in np.linspace(0,2*math.pi,13)[:12]];[m.tri(c,P[k],P[(k+1)%12],srgb('#ffffff'),'x') for k in range(12)]
    return static(m)
def nuvem_gente(o,s=1.,t=0,cor='#fff1dc',e=.42,yaw=0,abre=0.):
    """a nuvem no ceu, com a mesma forma: ombros e cabeca. Centro dos pes em o"""
    r=np.random.default_rng(3);P=[];S=[];R=rot('y',yaw)
    for i,(x,y,q) in enumerate(NUV):
        for k in range(3): P.append(V(*o)+R@(V(x*(1+.35*abre)+r.uniform(-.4,.4)*q,y*(1-.35*abre)+3*abre+r.uniform(-.35,.35)*q,(k-1)*q*.8+r.uniform(-.3,.3)*q)*s));S.append(q*s*r.uniform(.62,1.0)*(1+.03*math.sin(t*1.5+i)))
    q=bolas(P,S,cor,e);y=q[0][...,1].mean(1);k=np.clip((y-o[1])/(22*s),0,1)[:,None];C=q[1]*(.62+.42*k)*mix(srgb('#c9a7a0')/srgb('#ffffff'),V(1,1,1),.5)*1.25;return q[0],C,q[2]
def nuvens(t,seed=2,n=9,R=230.,alto=(60,105),cor='#f3e4d2',e=.34,s=(5,11),vel=.8,arco=(0,360)):
    """nuvens comuns, compridas, ao longe"""
    r=np.random.default_rng(seed);P=[];S=[]
    for i in range(n):
        a=math.radians(r.uniform(*arco)+t*vel);y=r.uniform(*alto);z=r.uniform(*s);w=r.uniform(3,6);u=V(math.cos(a),0,-math.sin(a));c=V(R*math.sin(a),y,R*math.cos(a))
        for k in range(9): x=(k-4)/4;P.append(c+u*x*w*z*.9+V(0,r.uniform(-.2,.5)*z,0));S.append(z*(1.15-.75*x*x)*r.uniform(.7,1.1))
    return bolas(P,S,cor,e,.55)
# ---------- a arena: um circulo enorme de pedras em pe, com entrada solene e um relogio de sol no meio
RA=46.          # raio do circulo
PORTAL=V(0,0,RA)   # a entrada fica em +z
GNO=V(0,0,0)    # pe da pedra do relogio de sol
@unico
def _arena():
    m=M();r=don.rng;c,d,e=srgb('#a8a08c'),srgb('#86816f'),srgb('#6b675c')
    # anel de lajes gastas em volta do centro e os doze riscos do relogio
    for ra,n,w in((15.5,26,3.4),(19.4,32,3.5)):
        for i in range(n):
            if r.random()<.16: continue
            a=2*math.pi*i/n;R=rot('y',math.degrees(a));box(m,R@V(0,-.12+r.uniform(-.06,.05),ra),(w*.95,.5,3.5),'x',c*r.uniform(.80,1.04),R@eul(r.uniform(-2,2),0,r.uniform(-2,2)))
    for i in range(12): a=30*i;R=rot('y',a);box(m,R@V(0,.05,11.4),(.9 if i%3 else 1.5,.34,3.0 if i%3 else 4.0),'x',(d if i%3 else e)*1.05,R)
    box(m,(0,.10,0),(7.,.5,7.),'x',d,rot('y',22),(.93,.93))
    # as pedras em pe, todas diferentes, com alguns travessoes em cima
    N=18
    for i in range(N):
        a=2*math.pi*i/N
        if i in(0,1,N-1): continue   # a entrada
        h=r.uniform(20,30);w=r.uniform(6.,8.4);R=rot('y',math.degrees(a)+r.uniform(-7,7))@rot('z',r.uniform(-4,4))@rot('x',r.uniform(-3,4));p=V(RA*math.sin(a),0,RA*math.cos(a))
        rocha(m,p+V(0,h*.48,0),(w*.5,h*.56,2.9),'x',c*r.uniform(.78,1.06),R,n=7,ns=9,am=.07,q=.46,musgo=.80,corm='#8a8a4a');rocha(m,p+R@V(w*.42,1.2,1.4),V(1.6,1.5,1.5)*r.uniform(.7,1.3),'x',d,n=4,ns=7,musgo=.7)
        for k in range(3): box(m,p+R@V(0,h*(.30+.2*k),-2.95 if False else 0)+R@V(0,0,-3.0),(w*.5,.5,.3),'x',e,R)   # entalhes para dentro
        if i%3==0 and i not in(3,): R2=rot('y',math.degrees(a+math.pi/N));q=V(RA*math.sin(a+math.pi/N),27.,RA*math.cos(a+math.pi/N));box(m,q,(19,4.4,5.4),'x',c*r.uniform(.85,1.),R2@rot('z',r.uniform(-3,3)),(.94,.9))
    # a entrada: degraus, dois pares de pilares e o portal com travessao duplo
    for k in range(4): box(m,(0,-.05+.0*k-.28*k,RA+4+3.0*k),(21+2.*k,.55,3.3),'x',c*r.uniform(.86,1.0))
    for s in(-1,1):
        for k,(x,z,h,w) in enumerate(((10.5,RA,31,6.2),(12.5,RA+14,22,4.6),(14,RA+27,17,4.0))):
            y=0
            while y<h: q=min(h-y,r.uniform(3.6,5.4));box(m,(s*x+r.uniform(-.15,.15),y+q/2-.3*(k>0),z),(w*r.uniform(.94,1.04),q-.12,w*.9*r.uniform(.94,1.04)),'x',c*r.uniform(.80,1.06),rot('y',r.uniform(-3,3)));y+=q
            box(m,(s*x,.5,z),(w*1.35,1.6,w*1.25),'x',d)
            if k: box(m,(s*x,h+.4,z),(w*1.3,1.3,w*1.2),'x',c)
    box(m,(0,32.8,RA),(30,4.2,6.4),'x',c*.98,rot('z',.8),(.96,.9));box(m,(0,36.2,RA),(23,2.6,5.4),'x',d*1.1,rot('z',.8),(.9,.9))
    for s in(-1,1): lathe(m,[(-.25,2.3),(.25,2.3)],'x',e,(0,32.8,RA+s*3.3),rot('x',90),seg=14);lathe(m,[(-.3,1.3),(.3,1.3)],'x',c*1.1,(0,32.8,RA+s*3.4),rot('x',90),seg=14)
    for i in range(46):   # pedacos caidos
        a=r.uniform(0,6.28);R_=r.uniform(24,RA+6)
        if abs(math.sin(a)*R_)<8 and math.cos(a)>0: continue
        rocha(m,(R_*math.sin(a),-.2,R_*math.cos(a)),V(1,.7,1)*r.uniform(.5,1.9),'x',d,n=4,ns=7,musgo=.7)
    return static(m)
@unico
def _gnomo():
    """a pedra do relogio de sol: uma lamina inclinada, mais alta que ele"""
    m=M();c=srgb('#8f8a7a');R=rot('x',-9);rocha(m,(0,6.6,0),(1.9,7.4,1.15),'x',c,R,n=7,ns=8,am=.05,q=.5,musgo=2);rocha(m,(0,.3,0),(3.0,1.0,2.4),'x',c*.8,n=4,ns=8,musgo=2);box(m,(0,8.2,1.35),(1.5,1.5,.3),'x',c*.55,R@rot('z',45));return static(m)
@unico
def _chao_arena(): return relvado(150,70,('#a39a68','#b8ab78','#8c8b56'),9,.07)
def arena(t,noite=0,vento=1.,gno=True):
    """A ARENA VAZIA, de dia ou de noite (a luz vem do clima: arena_dia ou arena_noite). Centro na origem, entrada em +z, raio RA; da para andar por dentro e pelo portal"""
    return J_(_chao_arena(),venta(_capim(620,21.,64.,11,.4,1.15,('#9a9458','#b3a666','#7f8450')),t,vento),_arena(),_gnomo() if gno else None,_penhas_arena())
@unico
def _penhas_arena():
    """os paredoes em volta, com a abertura para a entrada"""
    m=M();r=np.random.default_rng(6)
    for i in range(15):
        a=2*math.pi*(i+.5)/15
        if math.cos(a)>.86: continue
        R=r.uniform(112,142);_mesa_pedra(m,R*math.sin(a),R*math.cos(a),r.uniform(28,42),r.uniform(40,84),-3,'#9a917c',i+30)
    for s in(-1,1): _mesa_pedra(m,s*78,128,30,54,-3,'#9a917c',60+s)
    return J_(static(m),horizonte(-3.,'#8e8a78',240.))
def hora_sol(base,h):
    """o mesmo clima com o sol na hora h do relogio (h=0..1 da a volta inteira): a sombra da pedra gira no chao"""
    g=dict(G[base]) if isinstance(base,str) else dict(base);a=2*math.pi*h;g['sun']=(.85*math.sin(a),.62,.85*math.cos(a));return g
# ---------- as dezesseis silhuetas, desenhadas em poligonos (0 a 100, chao em y=0) e viradas malha
def _bip(x=50,om=17,alt=78,cab=9,perna=40,ped=11,braco=11,curva=6):   # corpo de quem anda em dois pes
    return [('P',[(x-om,alt),(x-om*.5,alt+8),(x+om*.5,alt+8),(x+om,alt),(x+om*.62,perna+2),(x-om*.62,perna+2)]),('L',[(x-om*.42,perna+6),(x-om*.55,perna*.5),(x-om*.5,4)],ped),('L',[(x+om*.42,perna+6),(x+om*.6,perna*.5),(x+om*.55,4)],ped),('P',[(x-om*.5-9,0),(x-om*.5+8,0),(x-om*.5+6,7),(x-om*.5-7,7)]),('P',[(x+om*.55-8,0),(x+om*.55+9,0),(x+om*.55+7,7),(x+om*.55-6,7)])]
def _quad(x0,x1,y,esp,alt,lg=8):   # quatro patas
    return [('L',[(x,y),(x+d,y*.5),(x+d*.4,3)],lg) for x,d in((x0,-3),(x0+.16*(x1-x0),3),(x0+.78*(x1-x0),-2),(x1,4))]+[('E',(x0+x1)/2,y+esp*.55,(x1-x0)/2+6,esp)]
SIL=[
 _bip(46,22,72,9,36,13)+[('E',46,82,9,8),('P',[(34,84),(40,90),(42,80)]),('P',[(58,84),(52,90),(50,80)]),('L',[(25,74),(15,54),(17,32)],12),('E',17,27,8,8),('L',[(67,74),(78,56),(76,36)],12),('L',[(76,44),(84,18)],6),('P',[(76,20),(92,24),(98,4),(80,0)])],
 _quad(26,80,26,20,0,12)+[('E',38,52,24,18),('E',16,42,13,13),('L',[(12,34),(2,26),(1,38)],4),('L',[(20,33),(12,22),(8,34)],4),('P',[(30,66),(36,80),(42,67)]),('P',[(44,66),(51,78),(56,62)]),('P',[(58,60),(65,70),(69,54)]),('L',[(84,40),(94,30),(94,16)],4)],
 _bip(44,13,76,7,44,7)+[('P',[(36,86),(38,98),(50,98),(52,86),(48,82),(40,82)]),('E',32,78,7,7),('E',56,78,7,7),('L',[(31,76),(24,58),(26,42)],6),('L',[(57,76),(68,62),(72,50)],6),('P',[(66,52),(82,50),(88,2),(76,0)])],
 [('L',[(30,46),(26,24),(28,2)],6),('L',[(40,46),(42,24),(38,2)],6),('L',[(70,46),(66,24),(70,2)],6),('L',[(80,46),(84,24),(80,2)],6),('E',55,52,29,11),('L',[(32,54),(22,72),(20,88)],11),('P',[(26,96),(6,84),(4,78),(18,78),(28,86)]),('P',[(22,98),(27,106),(28,92)]),('L',[(30,86),(36,70)],3),('L',[(28,78),(40,62)],3),('L',[(84,54),(94,40),(92,26)],4)],
 [('P',[(50,62),(40,74),(22,84),(2,74),(-6,58),(8,62),(18,56),(30,58),(42,48)]),('P',[(50,62),(60,74),(78,84),(98,74),(106,58),(92,62),(82,56),(70,58),(58,48)]),('E',50,56,8,13),('P',[(44,70),(50,82),(58,70)]),('L',[(50,46),(52,28),(49,10)],5),('P',[(49,16),(38,0),(60,0)])],
 _bip(52,20,74,10,38,12)+[('E',40,82,10,10),('P',[(28,80),(48,76),(44,54),(36,40),(30,56)]),('L',[(34,90),(24,96),(22,104)],4),('L',[(44,91),(48,104)],4),('L',[(36,72),(20,62),(10,70)],10),('E',8,72,7,7),('L',[(70,72),(82,52),(80,34)],11),('E',80,29,7,8)],
 [('L',[(4,40),(14,54),(28,54),(42,40),(56,32),(70,42),(84,58),(100,56)],11),('E',8,44,11,8),('P',[(0,40),(-8,30),(10,34)]),('P',[(25,56),(31,86),(35,56)]),('P',[(50,36),(58,64),(61,38)]),('P',[(76,50),(80,78),(87,58)]),('L',[(96,56),(106,64)],5)],
 [('E',50,52,12,20),('E',50,78,10,9),('P',[(42,84),(50,98),(58,84)]),('L',[(50,36),(58,20),(46,8),(56,-2)],6),('L',[(42,64),(24,70),(16,88)],6),('L',[(58,64),(76,70),(84,88)],6),('L',[(42,42),(24,36),(18,16)],6),('L',[(58,42),(76,36),(82,16)],6),('E',16,90,6,5),('E',84,90,6,5),('E',18,14,6,5),('E',82,14,6,5)],
 [('P',[(12,54),(16,70),(32,86),(56,92),(78,84),(90,66),(90,54)]),('L',[(22,58),(12,34),(18,4)],9),('L',[(40,56),(36,30),(42,6)],8),('L',[(64,56),(70,30),(64,6)],8),('L',[(82,58),(94,34),(88,4)],9),('L',[(16,60),(0,50)],10),('E',-3,48,8,6),('P',[(34,86),(38,100),(44,88)]),('P',[(56,90),(62,103),(66,86)])],
 [('P',[(-4,28),(20,58),(46,56),(50,34),(24,26)]),('P',[(0,18),(24,24),(46,30),(40,10),(16,6)]),('L',[(40,42),(60,48),(76,34),(88,14),(100,6)],18),('P',[(44,56),(52,72),(58,54)]),('P',[(60,54),(70,66),(74,46)]),('P',[(78,42),(88,48),(86,28)]),('P',[(-8,0),(108,0),(108,4),(-8,4)])],
 _quad(28,74,22,17,0,9)+[('E',18,38,15,14),('P',[(8,48),(4,60),(16,52)]),('P',[(24,50),(30,62),(32,48)]),('P',[(4,34),(-2,26),(14,26)]),('L',[(80,38),(94,52),(92,72)],6),('E',92,76,6,7),('P',[(38,50),(46,62),(52,50)]),('P',[(56,50),(64,58),(68,46)])],
 _quad(34,84,22,24,0,12)+[('E',22,46,19,18),('P',[(8,58),(6,90),(16,92),(18,62)]),('P',[(26,62),(28,94),(38,92),(36,60)]),('P',[(6,36),(0,18),(12,30)]),('P',[(20,32),(20,14),(28,30)]),('P',[(-6,0),(110,0),(110,7),(-6,7)])],
 [('L',[(-6,62),(8,56),(22,60),(38,68),(54,64),(70,54),(86,56),(106,66)],8),('P',[(-14,62),(-2,72),(4,56)]),('P',[(20,60),(8,34),(18,38),(28,60)]),('P',[(30,64),(24,40),(34,42),(40,66)]),('P',[(74,56),(66,32),(77,36),(84,56)]),('E',28,54,7,6),('E',48,58,7,6),('E',66,50,7,6),('P',[(100,64),(114,80),(108,64),(118,54)]),('P',[(44,68),(52,86),(56,66)])],
 _quad(32,72,34,14,0,7)+[('P',[(24,44),(4,40),(6,56),(18,70),(32,64)]),('P',[(16,68),(18,84),(28,68)]),('P',[(32,56),(38,74),(46,58)]),('P',[(46,58),(54,72),(60,56)]),('P',[(60,56),(68,66),(72,50)]),('L',[(76,46),(92,54),(104,48)],5)],
 _bip(48,18,76,8,40,11)+[('P',[(38,84),(42,98),(56,98),(58,84)]),('L',[(32,78),(16,86),(14,100)],9),('P',[(4,92),(0,124),(20,126),(24,96)]),('L',[(64,76),(78,58),(74,40)],9),('E',74,36,7,7),('P',[(36,42),(60,42),(64,26),(32,26)])],
 [('P',[(14,0),(86,0),(80,14),(84,16),(74,30),(78,32),(68,46),(72,48),(63,62),(37,62),(28,48),(32,46),(22,32),(26,30),(16,16),(20,14)]),('P',[(38,62),(62,62),(68,84),(32,84)]),('E',50,90,8,9),('P',[(42,94),(36,106),(47,98)]),('P',[(58,94),(64,106),(53,98)]),('L',[(34,80),(16,78),(4,92)],8),('L',[(66,80),(84,76),(92,58)],8),('E',2,95,6,6),('E',93,54,6,6)]]
@unico
def _mk_sil(i):
    S=4.2;W_,H_=int(150*S),int(145*S);im=Image.new('L',(W_,H_),0);d=ImageDraw.Draw(im);p=lambda x,y:((x+25)*S,H_-(y+10)*S)
    for q in(SIL[i] if isinstance(i,int) else CORTADOS[i] if i in CORTADOS else IDEIAS[int(i[1:])] if isinstance(i,str) else i):
        if q[0]=='E': x,y=p(q[1],q[2]);a,b=q[3]*S,q[4]*S;d.ellipse((x-a,y-b,x+a,y+b),fill=255)
        elif q[0]=='P': d.polygon([p(*a) for a in q[1]],fill=255)
        else:
            w=q[2]*S/2;L=[p(*a) for a in q[1]];L=[tuple(poly(L,k/24)[:2]) for k in range(25)] if len(L)>2 else L;d.line(L,fill=255,width=int(2*w),joint='curve');[d.ellipse((x-w,y-w,x+w,y+w),fill=255) for x,y in L]
    a=np.asarray(im);a=cv2.GaussianBlur(a,(0,0),2.2);return np.where(a>127,255,0).astype(np.uint8),S,H_
def _p_sil(h): k=h/100.;return lambda p,z,S,H_:V((p[0]/S-25-50)*k,((H_-p[1])/S-10)*k,z)
@unico
def silhueta(i,h=8.,prof=.35,cor='#1d1a22',e=0.,borda='#ffb95e',eb=1.5):
    """o gigante i (0 a 15, na ordem do jogo) como figura de papelao em pe no plano xy, pe em y=0, centrada. borda: o fio de luz em volta"""
    mk,S,H_=_mk_sil(i);P=_p_sil(h);m=M();c=srgb(cor);ps=_contornos(mk,1.6)
    for t_ in _trapezios(ps): m.tri(*[P(p,prof/2,S,H_) for p in t_],c,'x',e);m.tri(*[P(p,-prof/2,S,H_) for p in t_[::-1]],c,'x',e)
    for p in ps:
        for a in range(len(p)): u,v=p[a],p[(a+1)%len(p)];m.quad(P(u,prof/2,S,H_),P(v,prof/2,S,H_),P(v,-prof/2,S,H_),P(u,-prof/2,S,H_),srgb(borda),'x',eb)
    return J_(static(m),put(contorno(i,h,.13 if h<12 else .010*h,borda,eb),(0,0,prof/2+.02)),put(contorno(i,h,.13 if h<12 else .010*h,borda,eb),(0,0,-prof/2-.02))) if eb>0 else static(m)
@unico
def contorno(i,h=8.,w=.10,cor='#f2ead8',e=1.2,eps=2.2,tremor=0.,seed=0):
    """so o risco em volta da figura (giz ou luz). i: numero do gigante ou uma lista de pecas como as de SIL: ('E',x,y,rx,ry), ('P',[pontos]), ('L',[pontos],grossura)"""
    mk,S,H_=_mk_sil(i);P=_p_sil(h);m=M();c=srgb(cor);r=np.random.default_rng(seed)
    for p in _contornos(mk,eps):
        q=[P(a,0,S,H_)+V(*r.normal(0,1,2),0)*tremor for a in p];n=len(q)
        for a in range(n):
            d=q[(a+1)%n]-q[a];l=np.linalg.norm(d)
            if l>1e-3: box(m,(q[a]+q[(a+1)%n])/2,(w,l+w*.8,w*.6),'x',c*r.uniform(.9,1.1),align(Y_,d/l))
    return lum(static(m),e)
# ---------- os outros cacadores, espalhados pelo mundo
CACA=['aba','jovem','moca','loiro','touca','velho','ferreiro','pai','mulher','avo']
CORC2=['#d0b494','#a9b8a0','#c0a4b0','#d6c69c','#a2b0c0','#c0a68c','#9cae9c','#bca88c']
CORC=['#8a7460','#6f7868','#7a6a72','#8c8266','#66707a','#7c6858','#5f6a62','#756a58']
@unico
def _pa_():
    """pa de cavar, cabo para baixo; mao na origem"""
    m=M();lathe(m,[(-2.2,.10),(2.4,.10)],'x','wood',seg=6);box(m,(0,-2.25,0),(.9,.16,.16),'x','wood');box(m,(0,3.1,0),(.95,1.5,.14),'x',srgb('#8d8a86'),tap=(.7,1));return static(m)
ESC_=1
def cacador(i,acao='procura',o=(0,0,0),yaw=0,t=0,s=.94):
    """um cacador de segredos. acao: procura, risca (mapa numa mao, carvao na outra), cava, bate (na parede a frente, a 2 de distancia), escuta (orelha no chao), acena. Cada um no seu ritmo"""
    n=CACA[i%len(CACA)];f=i*1.7;T_=t+f;cor=None;L=[]
    if acao=='risca':
        h=.10*math.sin(T_*9);q,I_=morador(n,vive(n,t,i,spine=(8,0,0),head=(20,4*math.sin(T_),0)),'curioso',o,yaw,t,s,i,maos={'L':'pinca','R':'pinca'},hand=(('L',(.75,4.9,1.95)),('R',(-.15+h,5.15+h*.5,2.15))),cor=cor)
        p=I_['g'](palma(I_['W'],'L',.1,.3)[0]);Rm=rot('y',yaw)@rot('y',180)@rot('x',-38);L.append(put(mapa(1.,2+i%5,s=.60*s,t=T_),p+rot('y',yaw)@V(-.95,.25,.1)*s,R=Rm))
    elif acao=='cava':
        c=math.sin(T_*3.4);k=.5+.5*c;q,I_=morador(n,agachado(t,.25,spine=(30+10*c,0,0),head=(4,0,0)),'determinado',o,yaw,t,s,i,maos='punho',hand=(('R',(-.5,4.6-.5*k,2.0)),('L',(.45,3.6-.7*k,2.3))),cor=cor);a=I_['g'](palma(I_['W'],'R',.12)[0]);b=I_['g'](palma(I_['W'],'L',.12)[0]);d=b-a;d/=np.linalg.norm(d);L.append(put(_pa_(),(a+b)/2,R=align(Y_,d)@rot('y',90),s=s))
        R=rot('y',yaw);m=M();rocha(m,V(*o)+R@V(1.9,.1,3.4),(1.5,.9,1.3),'x','#7a6644',n=4,ns=8,musgo=2);L.append(static(m));x=(T_*3.4/6.283)%1
        L.append(burst(V(*o)+R@V(.2,.4,4.0),x*.9,10,'#8a7248',i,6,.20,.55));(L[-1] is not None) and L[-1][2].fill(0)
    elif acao=='bate':
        c=max(0,math.sin(T_*7.));q,I_=morador(n,vive(n,t,i,spine=(8,0,0),head=(4,-34,0)),'curioso',o,yaw,t,s,i,maos={'L':'reta','R':'punho'},hand=(('L',(1.0,6.4,1.9)),('R',(-.85,6.6,1.4+.55*c))),cor=cor)
    elif acao=='escuta':
        q,I_=morador(n,de_brucos(t,0,head=(-4,ESC_*(84+5*math.sin(T_*1.3)),0),shinL=(40+14*math.sin(T_*1.8),0,0)),'curioso',V(*o)+V(0,.95*s,0)-rot('y',yaw)@V(0,0,6.*s),yaw,t,s,i,maos='aberta',hand=(('L',(1.7,8.6,.5)),('R',(-1.7,8.6,.5))),cor=cor)
    elif acao=='acena': p=vive(n,t,i,spine=(-4,0,5*math.sin(T_*3.2)),head=(-10,0,0));H,_=_aceno(p,t,i,True);q,I_=morador(n,p,'feliz',o,yaw,t,s,i,hand=H,maos='aberta',cor=cor);return _clareia(q,2.2)
    else: q,I_=morador(n,vive(n,t,i,spine=(4,0,0),head=(4,26*math.sin(T_*.9),0)),'curioso',o,yaw,t,s,i,hand=('R',(-.75,8.5,1.75)),maos={'R':'reta'},pulso={'R':((1,.1,.25),(0,-1,.2))},cor=cor)
    return J_(_clareia(q),*L)
def _clareia(q,k=1.5): return q[0],np.minimum(1.,q[1]*k+.012),q[2]
PEL_=['#6b4a34','#8d8378','#4a3a34','#a08a68','#5c5450']
def _aceno(p,t,i,dois=False):
    """o aceno largo, para se ler de longe: o braco esticado varre do alto ate o lado. Devolve as maos e o angulo (graus a partir do alto) no tempo T"""
    a=lambda T: math.radians(52+25*math.sin(T*7.4+i*1.9));W=mats(p,(0,0,0),0);R,o=W['spine'];H=[]
    for n,g in (('R',-1),('L',1)) if dois else (('R',-1),):
        S=W['arm'+n][0]@V(*don.J['arm'+n][1])+W['arm'+n][1];d=V(g*math.sin(a(t)),math.cos(a(t)),.28);d/=np.linalg.norm(d);H.append((n,tuple(R.T@(S+d*2.34-o))))
    return tuple(H),a
def _pano(P,a,t,cor):
    """um pano preso no punho fechado em P, que corre atras do aceno"""
    m=M();c=srgb(cor);q=V(*P);L=[]
    for k in range(7): d=V(-math.sin(a(t-.045*k)),math.cos(a(t-.045*k)),0);n=V(d[1],-d[0],0);w=(.14,.62,.78,.82,.82,.80,.74)[k];z=V(0,0,.16*math.sin(t*11-k*1.3)*min(1,k/2));L.append((q-n*w+z,q+n*w+z));q=q+d*.60
    for k in range(6):
        (A,B),(C,D)=L[k],L[k+1];x=c*(1.06 if k%2 else .90);m.quad(A,B,D,C,x,'x',v=0);m.quad(C,D,B,A,x*.86,'x',v=0)
    return static(m)
PANO_=['#d8301f','#f08a1c','#ffd23a','#e2452a']
def cacador_cavalo(i,o=(0,0,0),yaw=0,t=0,f=None,acena=False,s=.94):
    """outro cavaleiro, com o mapa dele. f: fase do passo (None: parado)"""
    n=CACA[i%len(CACA)];c,Ic=cavalo(c_pe(t+i) if f is None else c_passo(f),o,yaw,t+i,s);C=c[1];g=(C@V(.35,.5,.15))[:,None];c=(c[0],C*.35+g*srgb(PEL_[i%5])*3.4*.65,c[2]);p=montado(t+i,0 if f is None else .5*math.sin(2*f))
    if acena: p=pm(p,{**p,'spine':(-4,0,5*math.sin(t*3.2+i)),'head':(-8,0,0)},1.);h_,an=_aceno(p,t,i)
    H=[('L',(.55,5.0,2.2))]+(list(h_) if acena else [('R',(-.6,5.1,2.2))]);q,I_=morador(n,p,'feliz' if acena else 'curioso',(0,0,0),0,t,1.,i,maos={'L':'segurar','R':'punho' if acena else 'segurar'},hand=tuple(H),cor=None);a=I_['g']((0,0,0))
    q=na_sela(J_(_clareia(q,2.2),_pano(I_['g'](palma(I_['W'],'R',.10,.3)[0]),an,t,PANO_[i%4])) if acena else _clareia(q),Ic);h=sela_mundo(I_['g'](palma(I_['W'],'L',.12)[0]),Ic);return J_(c,q,redeas(Ic,[h,h],t,.35),mapa_sela(Ic))
# ---------- bichinho, agua e pecas das tentativas
def caranguejo(t,o=(0,0,0),yaw=0,s=1.,garra=0.,anda=0.,cor='#c4502e'):
    """caranguejo de praia, 2.4 de largura, olhos em cima. garra 0..1: as duas pincas erguidas; anda: fase do passo de lado"""
    m=M();c=srgb(cor);d=c*.72;elipsoide(m,(0,.72,0),(1.0,.48,.74),'x',c,5,10,v=.05);elipsoide(m,(0,.56,.05),(.86,.34,.66),'x',srgb('#e8b48a'),4,9)
    for s_ in(-1,1):
        for k in range(3): z=-.42+.38*k;b=.16*max(0,math.sin(anda+k*2.1+(s_>0)*1.5));p0=V(s_*.78,.66,z);p1=V(s_*1.45,1.02+b,z*1.25);p2=V(s_*1.85,.02+b,z*1.45);[lathe(m,[(0,.13),(np.linalg.norm(q-p),.07)],'x',d,p,align(Y_,(q-p)/np.linalg.norm(q-p)),seg=5) for p,q in((p0,p1),(p1,p2))]
        lathe(m,[(0,.07),(.42,.06)],'x',d,(s_*.32,1.05,.42),rot('x',14),seg=6);elipsoide(m,(s_*.32,1.54,.54),(.17,.19,.17),'x',srgb('#f6efe2'),5,8);elipsoide(m,(s_*.33,1.56,.69),(.08,.10,.05),'x',srgb('#14100f'),4,7)
        a=V(s_*.85,.72,.55);h=V(s_*(1.35+.25*garra),.9+1.15*garra+.08*math.sin(t*6+s_),1.25-.45*garra);lathe(m,[(0,.17),(np.linalg.norm(h-a),.13)],'x',d,a,align(Y_,(h-a)/np.linalg.norm(h-a)),seg=6);ab=12+16*abs(math.sin(t*7+s_))*(.3+garra)
        u=V(s_*.18,.35+.75*garra,1-.8*garra);u/=np.linalg.norm(u)
        for q in(-1,1): spike(m,h-u*.1,h+u*.60+V(q*.012*ab,.0,0)+np.cross(u,V(0,0,1) if abs(u[1])>.5 else V(0,1,0))*q*.012*ab,.24,'x',c*1.12,5,.7)
    return put(static(m),o,yaw,s)
@unico
def beirada(h=34.,w=26.,seed=2):
    """paredao com uma beirada em y=h, plano em z=0, frente para +z: a beirada avanca 1.6. Capim em cima e lajes embaixo"""
    m=M();r=don.rng;c=srgb('#9c917d')
    for y in np.arange(-2,h-5,6.2):
        n=7
        for i in range(n): x=(i-(n-1)/2)*w/(n-1)*1.35+r.uniform(-1,1)+(int(y)%2);rocha(m,(x,y+3.2,-4.4+r.uniform(-.9,.5)+1.6*(1-y/h)),(w/n*1.05,4.3,4.4),'x',c*r.uniform(.66,1.02),rot('y',r.uniform(-12,12)),n=5,ns=7,am=.09,q=.55,musgo=.80)
    for i in range(7): x=(i-3)*w/5.2;rocha(m,(x,h-2.3,-2.6+r.uniform(-.2,.2)),(w/9.5,2.35,4.2),'x',c*r.uniform(.96,1.14),n=5,ns=8,am=.05,q=.42,musgo=.55)
    box(m,(0,h-.42,-2.6),(w*1.36,.84,8.4),'x',c*1.10);[box(m,((i-4)*w*.15+r.uniform(-.2,.2),h-.44,1.45),(w*.145,.95,.9),'x',c*r.uniform(1.0,1.22)) for i in range(9)]
    [tufo(m,(r.uniform(-w*.66,w*.66),h-.05,r.uniform(-5.5,1.)),r.uniform(.8,1.7),'x',(MUSGO,MUSGO2)[i%2],4) for i in range(50)]
    for i in range(7): rocha(m,(r.uniform(-w*.6,w*.6),-.2,r.uniform(3,8)),V(1,.8,1)*r.uniform(.5,1.6),'x',PEDRA2,n=4,ns=7)
    return static(m)
# ---------- a borda do mundo: um pano pintado, e o que tem atras
PH,PWX=36.,34.   # altura e meia largura do pano
def pano_mundo(t,ab=0.,onda=0.,lado=1,atras=False,emp=None):
    """a borda do mapa: um pano de cenario em z=0, pintado como o horizonte (ceu, nuvens, mesas de pedra e capim), com uma abertura em x=0. ab 0..1: quanto o vao foi aberto, na altura do peito
    (com ab=1 ele vai de x=-1.6 a x=4.4); onda: o pano inteiro tremendo; emp=(x,y,forca): alguem encostou ali. atras=True: o avesso (lona crua com ripas), para ver do outro lado"""
    m=M()
    def Q(x,y,s,off=0.):
        z=.28*math.sin(x*1.15+.7)*min(1,abs(x)/1.5)+onda*(.9*math.sin(x*.55-t*7)+.5*math.sin(y*.5+t*6))*.5;a=abs(x);g=ab*math.exp(-((y-6.4)/6.6)**2)
        if s>0: f=g*math.exp(-a*.22);x=x+4.4*f;z-=2.2*f*math.exp(-a*.25)
        else: f=g*math.exp(-a*.42);x=x-1.6*f;z-=.5*f
        if emp: z-=emp[2]*math.exp(-(math.hypot(x-emp[0],y-emp[1])/3.2)**2)
        return V(x,y+.02,z+off)
    def malha(s,xa,ya,cor,off):   # xa: colunas; ya(x): alturas de cada coluna
        C=[[Q(x,y,s,off) for y in ya(x)] for x in xa]
        for i in range(len(xa)-1):
            for j in range(len(C[0])-1): p=[C[i][j],C[i+1][j],C[i+1][j+1],C[i][j+1]];m.quad(*(p if xa[1]>xa[0] else p[::-1]),cor((xa[i]+xa[i+1])/2,j),'x',v=.0)
    L=lambda a,b,n:[a+(b-a)*k/n for k in range(n+1)]
    for s in(-1,1):
        xs=[s*PWX*(i/24)**1.25 for i in range(25)];ys=L(0,PH,22)
        if atras: malha(s,xs,lambda x:ys,lambda x,j:srgb('#b5a07c')*(.84+.08*((j+int(abs(x)*1.3))%2)),0);continue
        a,b=srgb('#e6d8ae'),srgb('#8fb0c2');malha(s,xs,lambda x:ys,lambda x,j:mix(a,b,min(1,max(0,(j/22-.30)/.55)))*(.985+.03*((j*7)%2)),0)
        for x0,y0,w in(((-11,27.5,5.5),(-25,23,6.5),(-5.2,21.3,3.6)) if s<0 else ((9,25.5,6.),(22,28.5,7.),(25,20.5,4.5))):   # nuvens
            for dx,dy,k in((0,0,1.),(-.45,.55,.55),(.35,.75,.62)):
                c=(x0+dx*w,y0+dy);pt=[(c[0]+w*k*math.cos(q),c[1]+(1.0 if math.sin(q)>0 else .35)*1.5*k*math.sin(q)) for q in L(0,2*math.pi,14)];[m.tri(Q(*c,s,.06),Q(*pt[i],s,.06),Q(*pt[i+1],s,.06),srgb('#f8f1dc')*(1 if i<7 else .93),'x',0) for i in range(14)]
        for n,(x0,w,h,c) in enumerate(((-24,9.5,16.,'#b9ae90'),(-9.5,7.2,11.5,'#a79c7c')) if s<0 else ((24,9.,13.,'#b9ae90'),(10.5,8.6,17.,'#a1967a'))):   # mesas de pedra
            tp=lambda d:h*(1-max(0,abs(d)-.62)**1.3*2.6+.035*math.sin(d*9+x0))
            malha(s,[x0+w*d for d in(-1,-.86,-.72,-.62,-.3,-.05,.2,.45,.62,.72,.86,1)],lambda x:L(1.,tp((x-x0)/w),7),lambda x,j,c=srgb(c),x0=x0,w=w:c*(1.10 if x<x0-w*.45 else .98 if x<x0+w*.1 else .84),.10+.04*n)
        malha(s,xs,lambda x:L(0,4.5+.7*math.sin(x*.45)+.3*math.sin(x*1.3),4),lambda x,j:srgb('#a9a050')*(.84+.05*j+.07*math.sin(x*1.9)),.2)
        if s>0:   # a bainha da abertura
            for j in range(22): a_,b_=Q(0,ys[j],s,.22),Q(0,ys[j+1],s,.22);d=b_-a_;box(m,(a_+b_)/2,(.34,np.linalg.norm(d)+.04,.16),'x',srgb('#c9b88e')*(.9+.15*(j%2)),align(Y_,d/np.linalg.norm(d)))
    if atras:
        w=srgb('#7a5638');[box(m,(x,PH/2,.5),(.8,PH,.5),'x',w) for x in(-27,-17,-8,8,17,27)];[box(m,(0,y,.62),(2*PWX,.7,.4),'x',w*.9) for y in(18,30)];[box(m,(x,PH*.62,-.1+.0),(3.2,3.6,.1),'x',srgb('#8f7a58')) for x in(-12.5,22)]
    return static(m)
@unico
def represa():
    """a represa esquecida, no meio do mar: muro altissimo de nervuras entre dois rochedos, passarela com arcos em cima, pilares e uma ponte estreita embaixo. Topo em y=118, centro em x=0, frente +z"""
    m=M();r=don.rng;c,d,e=srgb('#7f8580'),srgb('#656c6a'),srgb('#4b5151');W2=58
    for i in range(-10,11):   # nervuras
        x=i*5.6;box(m,(x,50,0),(5.5,124,10),'x',d*r.uniform(.86,1.06),tap=(1,.72));box(m,(x,48,6.2),(1.9,118,3.2),'x',c*r.uniform(.88,1.05),tap=(.9,.4))
    for y in(22,52,82): box(m,(0,y,6.2-.022*y),(2*W2+4,2.0,3.4),'x',c*.92)
    for i in range(-7,8):   # passarela e arcos
        x=i*8.4;box(m,(x-4.2,119,0),(2.2,16,8.5),'x',c);box(m,(x,128.5,0),(8.5,3.4,9.5),'x',c*1.06);[box(m,(x-4.2+s*1.7,125.2,0),(1.8,3.2,8.0),'x',c*.95,rot('z',s*40)) for s in(-1,1)];[box(m,(x-3.0+2.0*k,131.4,s*4.2),(1.1,2.4,.9),'x',d*1.1) for k in range(4) for s in(-1,1)]
    box(m,(0,113,0),(2*W2+6,3.0,13),'x',c*1.02)
    for s in(-1,1):   # torres e rochedos
        box(m,(s*(W2-2),70,5),(13,156,15),'x',d*1.05,tap=(.86,.86));box(m,(s*(W2-2),149,5),(14.5,4.5,16),'x',c);box(m,(s*(W2-2),155,5),(9,8,10),'x',d);[box(m,(s*(W2-2),y,12.6-.02*y),(3.4,7,.8),'x',srgb('#20262a')) for y in(60,92,124)]
        for k in range(16): y=r.uniform(-8,104);rocha(m,(s*(W2+16+r.uniform(-6,34)),y,r.uniform(-16,14)),V(1,1.15,1)*r.uniform(13,24)*(1.1-.004*y),'x','#6b6c66',n=5,ns=8,am=.16,q=.8,musgo=.62,corm='#6f7a50')
    for i in range(3): box(m,((i-1)*26,8,7.6),(10,17,1.5),'x',e);box(m,((i-1)*26,7,8.2),(7.4,14,1.2),'x',srgb('#171d20'))   # as bocas, fechadas
    for i in range(9): x=-60+15*i;box(m,(x,2,34),(3.2,34,3.6),'x',d,tap=(.85,.85));box(m,(x+7.5,20,34),(15.2,2.2,5.0),'x',c*.95)   # ponte estreita
    return static(m)
def mar_n(t,y=-8.,cor='#56696c'):
    """mar escuro e parado, com reflexo"""
    return put(lago_(t*.7,cor),(0,y,0))
def lago_(t,cor='#3d5c66',x=260,z0=-420,z1=90,n=46):
    from pistas import lago;return lago(t,-x,x,z0,z1,cor,None,n,n)
# ---------- as mensagens: folhas que saem da tela, pilhas e o pergaminho sem fim
@unico
def folha(i=0):
    """folha de mensagem impressa, 1.5 x 2, deitada no plano xy, frente +z"""
    m=M();r=np.random.default_rng(i);c=srgb('#efe8d6')*r.uniform(.90,1.04);w,h=.75,1.0;m.quad(V(-w,-h,0),V(w,-h,0),V(w,h,.10),V(-w,h,.10),c,'x',v=.02);m.quad(V(w,-h,-.02),V(-w,-h,-.02),V(-w,h,.08),V(w,h,.08),c*.82,'x',v=.02);t_=srgb('#5a5560')
    box(m,(-.35,.78,.10),(.60,.10,.02),'x',srgb(('#3c6e8a','#8a4a3c','#4f7a4c')[i%3]));[box(m,(-.06*(k%2),.50-.24*k,.085-.012*k),(1.15-.25*((k*7+i)%3==0),.06,.02),'x',t_*1.5) for k in range(6)];return static(m)
@unico
def pilha_f(n=60,seed=0,w=2.3):
    """pilha torta de folhas, pe em y=0: cada camada tem .16. Altura n*.16"""
    r=np.random.default_rng(seed);m=M();x=z=0.
    for i in range(n): x+=r.normal(0,.05)-x*.03;z+=r.normal(0,.05)-z*.03;box(m,(x,.08+.16*i,z),(w*r.uniform(.93,1.03),.145,w*1.28*r.uniform(.94,1.03)),'x',srgb('#e6dec8')*r.uniform(.80,1.05)*(1 if i%7 else .82),rot('y',r.uniform(-9,9)))
    return static(m)
def fita_papel(P,w=1.9,cor='#e9ddbd',linhas=True,lado=None):
    """tira de papel que passa pelos pontos P. lado: vetor da largura (um so, ou um por ponto)"""
    m=M();c=srgb(cor);t_=srgb('#6a5240');n=len(P);P=[V(*p) for p in P]
    S=[V(*(lado[i] if isinstance(lado,list) else lado))*w/2 for i in range(n)] if lado is not None else [V(w/2,0,0)]*n
    for i in range(n-1):
        m.quad(P[i]-S[i],P[i]+S[i],P[i+1]+S[i+1],P[i+1]-S[i+1],c*(1-.05*(i%2)),'x',v=.02)
        if linhas:
            N_=np.cross(S[i],P[i+1]-P[i]);l=np.linalg.norm(N_);N_=N_/l*.03 if l>1e-6 else V(0,0,.03);f=.72-.16*((i*7)%3)
            for q in(N_,-N_): a=mix(P[i],P[i+1],.30);b=mix(P[i],P[i+1],.55);m.quad(a-S[i]*.82+q,a+S[i]*(f*1.6-.82)+q,b+S[i]*(f*1.6-.82)+q,b-S[i]*.82+q,t_,'x',v=0)
    return static(m)
@unico
def tv_tubo():
    """televisao de tubo de quarto, 6 x 5, com a tela em z=+2.1 (centro em (0,2.7), 4.3 x 3.2), pe em y=0"""
    m=M();c=srgb('#2b2831');box(m,(0,2.6,.9),(6.,5.1,2.3),'x',c);box(m,(0,2.7,-1.3),(4.8,4.0,2.4),'x',c*.85,rot('x',0),(.8,.8));box(m,(0,2.75,2.08),(4.9,3.8,.12),'x',c*.5);box(m,(0,.42,2.1),(5.2,.5,.1),'x',c*1.5);[lathe(m,[(0,.16),(.14,.14)],'x',srgb('#77727e'),(1.5+.5*k,.42,2.12),rot('x',90),seg=8) for k in range(2)];[box(m,(x,.08,.9),(.6,.2,1.6),'x',c*.5) for x in(-2.2,2.2)]
    for s in(-1,1): box(m,(s*.9,6.4,-.2),(.07,3.0,.07),'x',srgb('#8a8590'),rot('z',-s*28))
    return static(m)
def tela_tubo(k=1.,cor='#8fb8d8'): return slab((0,2.7,2.16),(4.3,3.2,.03),cor,k)
# ---------- desenho so de risco (giz ou luz): serve de qualquer angulo, porque o contorno dos volumes e refeito para a camera
def cr(P,n):
    """curva suave que passa pelos pontos P, em n pontos"""
    P=np.array(P,float);m=len(P);u=np.linspace(0,m-1,n);i=np.minimum(u.astype(int),m-2);f=(u-i)[:,None];g=lambda j:P[np.clip(j,0,m-1)];a,b,c,d=g(i-1),g(i),g(i+1),g(i+2);return .5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f**2+(3*b-a-3*c+d)*f**3)
def reto(P,n):
    """os mesmos cantos de P, com n pontos igualmente espacados"""
    P=np.array(P,float);l=np.append(0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1)));u=np.linspace(0,l[-1],n);return np.stack([np.interp(u,l,P[:,k]) for k in range(3)],1)
def _un(v): return v/np.maximum(1e-9,np.linalg.norm(v,axis=-1,keepdims=True))
LUZ_G='#cdeeff'   # a cor dos que nunca ficaram prontos
class Riscos:
    """junta linhas, tubos e bolas num desenho de luz. k de cada risco: (comeco, fim) na ordem em que ele se acende (0..1). Tudo no espaco proprio; malha() leva para o mundo"""
    def __init__(s,eye,o=(0,0,0),yaw=0,esc=1.,w=.5,cor=LUZ_G,e=1.5,tremor=.10,seed=0):
        s.o,s.R,s.s=V(*o),rot('y',yaw),esc;s.eye=s.R.T@(V(*eye)-s.o)/esc;s.w,s.cor,s.e,s.tr,s.seed=w/esc,srgb(cor),e,tremor/esc,seed;s.L=[];s.n=0
    def linha(s,P,k=(0,1),w=1.,cor=None,e=1.,fecha=False,falha=.05):
        P=np.array(P,float)
        if fecha: P=np.concatenate([P,P[:1]])
        n=len(P)-1;s.n+=1
        if n<1: return
        r=np.random.default_rng((s.seed,s.n)).random((n+1,7));j=(r[:,:3]-.5)*2*s.tr*w**.5
        if fecha: j[-1]=j[0]
        P=P+j;K=mix(k[0],k[1],(np.arange(n)+.5)/n);c=np.tile(s.cor if cor is None else srgb(cor),(n,1))*(.82+.36*r[:n,3:4]);q=r[:n,4]>falha
        s.L.append(tuple(x[q] for x in(P[:-1],P[1:],s.w*w*(.72+.5*r[:n,5]),c,np.full(n,s.e*e)*(.8+.4*r[:n,6]),K,r[:n,:4])))
    def tubo(s,P,r,k=(0,1),w=1.,cor=None,e=1.,pontas=(1,1),aneis=0,ea=.45):
        """volume comprido: os dois lados que a camera ve, as pontas arredondadas e alguns aneis fracos"""
        P=np.array(P,float);n=len(P);r=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(np.atleast_1d(r))),np.atleast_1d(r)) if np.ndim(r) else np.full(n,float(r));T=_un(np.gradient(P,axis=0));N=_un(np.cross(T,s.eye-P))
        s.linha(P+N*r[:,None],k,w,cor,e);s.linha(P-N*r[:,None],k,w,cor,e)
        for i,g,q in((0,-1,pontas[0]),(-1,1,pontas[1])):
            if q: a=np.linspace(0,math.pi,7)[:,None];s.linha(P[i]+(N[i]*np.cos(a)+g*T[i]*np.sin(a)*q)*r[i],(k[0 if i==0 else 1],)*2,w,cor,e)
        for j in range(aneis): i=int((j+.5)/aneis*n);s.anel(P[i],T[i],r[i],(mix(*k,i/n),)*2,w*.55,cor,e*ea)
    def anel(s,c,t,r,k=(.5,.5),w=1.,cor=None,e=1.,n=14,a0=0,a1=360):
        t=_un(np.array(t,float));u=np.cross(t,[0,1,.02]);u=_un(u) if np.linalg.norm(u)>1e-3 else V(1,0,0);v=np.cross(t,u);a=np.radians(np.linspace(a0,a1,n+1))[:,None];s.linha(V(*c)+(u*np.cos(a)+v*np.sin(a))*r,k,w,cor,e)
    def bola(s,c,r,k=.5,w=1.,cor=None,e=1.,n=9,am=.12):
        d=_un(s.eye-V(*c));u=_un(np.cross(d,[0,1,.02]));v=np.cross(d,u);a=np.linspace(0,2*math.pi,n+1)[:n,None];j=1+am*(np.random.default_rng((s.seed,int(abs(c[0]*7+c[1]*3+c[2]))%999)).random((n,1))-.5)*2;s.linha(V(*c)+(u*np.cos(a)+v*np.sin(a))*r*j,(k,k),w,cor,e,True)
    def malha(s,k=1.,some_=0.,t=0,vento=(1.,.35,-.4),brilho=1.,min_=.0):
        """k: quanto ja se acendeu; some_ 0..1: desfaz em po, levado pelo vento"""
        if not s.L or k<=0 or some_>=1: return None
        A,B,w,C,E,K,r=[np.concatenate(x) for x in zip(*s.L)];q=K<=k;A,B,w,C,E,K,r=[x[q] for x in(A,B,w,C,E,K,r)]
        if not len(A): return None
        A,B=A*s.s@s.R.T+s.o,B*s.s@s.R.T+s.o;w=w*s.s;eye=s.R@s.eye*s.s+s.o;z=np.linalg.norm((A+B)/2-eye,axis=1);f=np.clip((z-np.median(z))/max(1e-6,2.2*z.std()),-1,1)*min(1,z.std()/(.02*np.median(z)));w=w*(1-.28*f);C=C*(1-.22*f[:,None]);E=E*(1-.55*f)*brilho*(1+1.6*np.exp(-((k-K)/.05)**2)*(k<1))*(.90+.10*np.sin(t*2.6+r[:,0]*9));L=[]
        if some_>0:
            x=np.clip((some_-.52*r[:,0]-.10*(1-K))/.38,0,1);m=(A+B)/2;y=x[:,None];d=V(*vento)*(3+13*r[:,1:2])*y**1.25+V(0,1,0)*(r[:,2:3]-.35)*9*y**1.5+np.stack([np.sin(t*2+r[:,3]*20),0*x,np.cos(t*1.7+r[:,3]*17)],1)*1.1*y
            h=(B-A)/2*(1-y)**1.6;g=(x>.03)&(x<.995)   # o risco encolhe e vira grao
            if g.any():
                P=m[g]+d[g]+(r[g,:3]-.5)*3.0*y[g];z=(w[g]*.42*(1-x[g])**.5)[:,None];a=(t*3+r[g,3]*40);L.append((np.stack([P+np.stack([np.cos(a+q),np.sin(a+q),.3*np.cos(a+2*q)],1)*z for q in(0,2.1,4.2)],1),C[g],E[g]*1.15))
            A,B=m-h+d*.55,m+h+d*.55;w=w*(1-x)**.7;q=x<.96;A,B,w,C,E=[v[q] for v in(A,B,w,C,E)]
        if len(A): L.append(_fita(A,B,w,C,E,eye))
        return J_(*L) if L else None
def _fita(A,B,w,C,E,eye):
    """segmentos viram fitas finas viradas para a camera"""
    d=_un(B-A);n=_un(np.cross(d,eye-(A+B)/2))*w[:,None]/2;a,b=A-d*w[:,None]*.3,B+d*w[:,None]*.3;return np.concatenate([np.stack([a-n,b-n,b+n],1),np.stack([a-n,b+n,a+n],1)]),np.tile(C,(2,1)),np.tile(E,2)
BRASA_='#ff8b3c'
def aranha(eye,o=(0,0,0),yaw=0,s=1.,t=0,w=.5,**k):
    """a aranha cortada: corpo pequeno, SEIS pernas finas com o joelho bem acima dele, musgo nas juntas, laminas junto dos pes, oito garras e a coroa de seis lados. 76 de altura, pes a 48 do centro"""
    R=Riscos(eye,o,yaw,s,w,seed=11);y=47+.7*math.sin(t*1.1);h=lambda r,q,f=30,n=6:[(r*math.sin(math.radians(60*i+f)),q,r*math.cos(math.radians(60*i+f))) for i in range(n)]
    for q,r,z in((y+7,4.6,.80),(y+3,7.0,.78),(y-3,6.4,.76)): R.linha(h(r,q),(z,z),1.1,fecha=True,falha=0)
    for a,b,c in zip(h(4.6,y+7),h(7.0,y+3),h(6.4,y-3)): R.linha([a,b,c],(.80,.76),.9,falha=0);R.linha([a,V(*a)*[1.15,1,1.15]+V(0,4.2,0)],(.82,.9),.9,falha=0)
    for x in(-2.7,2.7):
        for r in(2.3,1.5,.7): R.linha([(x+r*math.cos(a),y+.4+r*math.sin(a),7.1) for a in np.linspace(0,6.283,13)[:12]],(.86,.9),.7,e=1.25,fecha=True,falha=0)
    for i in range(4): R.linha([(-2.1+1.4*i,y-2.4,6.8),(-2.3+1.5*i,y-5.6,6.9)],(.88,.9),.9,falha=0)
    for i in range(8): a=6.283*i/8+.2;R.linha(cr([(3.0*math.sin(a),y-4,3.0*math.cos(a)),(4.9*math.sin(a),y-10,4.9*math.cos(a)),(2.4*math.sin(a),y-17,2.4*math.cos(a))],7),(.88,1.),1.7,'#eafaff',1.55,falha=0)
    for i,g in enumerate((32,88,145,-32,-88,-145)):
        a=math.radians(g);d=V(math.sin(a),0,math.cos(a));b=1.2*math.sin(t*.9+i*1.3);P=[d*48,d*44.5+V(0,16,0),d*40+V(0,35+.3*b,0),d*23.5+V(0,74+b,0),d*12+V(0,61+.5*b,0),d*6.2+V(0,y,0)];Q=np.concatenate([reto(P[:3],12),reto(P[2:4],12)[1:],reto(P[3:],9)[1:]])
        R.tubo(Q,[1.0,1.25,1.5,1.25,1.7,1.35,1.5,1.9,1.5,1.3],(0,.76),1.15,pontas=(0,0),aneis=7)
        for c,r,z in((P[2],3.2,.34),(P[3],3.6,.62)):   # musgo
            R.bola(c,r,z,1.0,'#d6f4c8',1.05,11,.22);[R.linha([V(*c)+q*r,V(*c)+q*(r+1.5)],(z,z),.6,'#c8ecb4',.9,falha=0) for q in _un(np.random.default_rng(i*9+int(r*10)).normal(0,1,(9,3)))]
        u=V(d[2],0,-d[0])*2.6;R.linha([d*42.5+u+V(0,31,0),d*45.6+u+V(0,15,0),d*50.5+u+V(0,.3,0),d*43.2+u+V(0,13,0)],(0,.3),1.1,'#eafaff',1.35,fecha=True,falha=0)   # a lamina clara
        for q in(-.5,0,.5): e=rot('y',math.degrees(q))@d;R.linha([d*48+V(0,1.2,0),d*48+e*4.2+V(0,.2,0)],(0,.02),1.,falha=0)
    return R.malha(t=t,**k)
VERME_P=[(0,0,-2),(0,20,-7),(0,42,-5),(0,59,5),(0,64,19),(0,57,32),(0,45,40)]
def verme(eye,o=(0,0,0),yaw=0,s=1.,t=0,sai=1.,w=.5,**k):
    """o verme cortado: sai da areia em arco (sai 0..1), boca redonda cheia de espinhos e coroa de chifres feito dedos. 66 de altura, a boca a 40 na frente da base"""
    R=Riscos(eye,o,yaw,s,w,seed=23);P=cr(VERME_P,64);P=P+np.stack([2.2*np.sin(t*1.1+np.arange(64)*.09)*np.linspace(0,1,64),.8*np.sin(t*1.5+np.arange(64)*.1)*np.linspace(0,1,64),0*np.arange(64)],1);l=max(5,int(64*min(1,sai)));P=P[:l];T=_un(np.gradient(P,axis=0));r=np.interp(np.arange(l),[0,20,64],[7.8,7.2,6.6])
    R.tubo(P,r,(0,.5),1.25,pontas=(0,0))
    for i in range(3,l-3,4):   # gomos: meio anel do lado de quem olha
        N=_un(np.cross(T[i],R.eye-P[i]));F=_un(np.cross(N,T[i]));a=np.linspace(0,math.pi,11)[:,None];R.linha(P[i]+(N*np.cos(a)+F*np.sin(a)-T[i]*.35*np.sin(a))*r[i],(i/128,i/128),.6,e=.55)
        for g in(-1,1): R.linha([P[i]+N*g*r[i],P[i]+N*g*(r[i]+2.2)-T[i]*2.8],(i/128,i/128),.7,e=.8,falha=0)   # placas e pelo nos lados
    H,D=P[-1],T[-1];u=_un(np.cross(D,V(0,1,.02)));v=np.cross(D,u);c=lambda a,q,z:H+(u*math.cos(a)+v*math.sin(a))*q+D*z;A_=np.linspace(0,2*math.pi,21)[:20]
    for q,z,g in((7.3,1.5,1.3),(5.0,.2,.9),(2.9,-1.4,.8)): R.linha([c(a,q,z) for a in A_],(.55,.62),g,fecha=True,falha=0)
    for i in range(14): a=6.283*i/14;R.linha([c(a-.13,7.0,1.5),c(a,3.5,2.4),c(a+.13,7.0,1.5)],(.6,.72),.8,'#eafaff',1.3,falha=0)
    for i in range(9): a=6.283*(i+.5)/9;f=.9+.25*math.sin(i*2.1)+.05*math.sin(t*2+i);R.tubo(cr([c(a,7.4,-1.5),c(a,11.0,1.2),c(a,12.2,5.6*f),c(a,9.6,10.5*f)],9),[1.45,1.25,.8,.12],(.62,.95),1.0,pontas=(0,1))
    for q in(9.5,12.5): R.linha([(q*math.cos(a),.25,q*math.sin(a)-2) for a in A_],(0,.05),.8,'#f0e2c0',.7,fecha=True,falha=.25)
    return R.malha(t=t,**k)
def fenix(eye,o=(0,0,0),yaw=0,s=1.,t=0,asa=1.,w=.5,**k):
    """a fenix cortada: pescoco em S com espinhos, cabeca pequena rachada de brasa, asas largas e rasgadas com a borda de baixo acesa (asa 0 fechada, 1 aberta), cauda comprida. 78 de altura, 124 de asa a asa"""
    R=Riscos(eye,o,yaw,s,w,seed=37);b=math.sin(t*1.3)
    R.tubo(cr([(0,16,-9),(0,27,-4),(0,38,1),(0,44,3)],12),[5.,8.2,7.6,5.2],(.15,.45),1.25,pontas=(1,0),aneis=5)
    N=cr([(0,43,3),(0,52,9.5),(0,61,6),(0,69,2.5),(0,76,7),(0,77.5,13)],26)+V(1,0,0)*np.sin(t*.9+np.arange(26)*.12)[:,None]*.9;R.tubo(N,[5.0,4.0,3.2,2.5,2.1],(.45,.8),1.15,pontas=(0,0),aneis=11);T=_un(np.gradient(N,axis=0))
    for i in range(1,25,2): q=_un(np.cross(T[i],V(1,0,0)));q=q if q[2]<0 else -q;R.linha([N[i]+q*2.4,N[i]+q*6.4-T[i]*2.0],(.45+.35*i/26,)*2,.9,falha=0)
    h=N[-1];F=lambda x,y,z:h+V(x,y,z)
    for g in(-1,1): R.linha([F(g*1.9,1.2,-1.5),F(g*2.3,1.5,2.5),F(g*.5,-.6,9.2),F(g*1.6,-2.0,2.2),F(g*1.7,-1.6,-1.2)],(.82,.95),1.1,falha=0);R.linha([F(g*.6,2.2,-1),F(g*1.4,6.6,-5.5)],(.9,.95),.9,falha=0)
    for P in([(-2.3,1.2,-1),(-1.6,.1,1.),(-2.2,-.8,2.6),(-1.0,-.9,4.6)],[(-1.6,.1,1.),(-.7,1.2,2.6),(-.9,.2,5.)]): R.linha([F(*p) for p in P],(.9,1.),.9,BRASA_,1.9,falha=0)   # a cabeca rachada, com brasa dentro
    R.bola(F(1.9,.4,1.2),.75,.95,.8,'#fff3d8',1.6,8,0)
    for g in(-1,1):
        R.tubo([(g*4.5,19,-5),(g*7.6,13,-2),(g*8.2,8.5,1.5),(g*7.4,1.2,-1)],[4.6,3.6,2.4,1.9],(.0,.16),1.1,pontas=(1,0))
        for a in(-.45,.35,3.14): R.linha(cr([(g*7.4,1.4,-1),(g*7.4+3.2*math.sin(a),1.8,-1+3.2*math.cos(a)),(g*7.4+6.2*math.sin(a),.2,-1+6.2*math.cos(a))],5),(0,.03),1.1,falha=0)
        f=asa+.035*b*asa;J=lambda p,q:V(*p)*(1-f)+V(*q)*f;S,C,Wr,Tp=V(5.5,41,1),J((12,33,-8),(21,55+1.5*b,-3)),J((11,17,-15),(37,67+3*b,-2)),J((8,4,-24),(54,66+4.5*b,-6));G=V(g,1,1)
        B=reto([S,C,Wr,Tp],40);R.linha(B*G,(.5,.9),1.35,falha=0);R.linha((B+V(0,-2.2,.4))*G,(.5,.9),.7,e=.7);n=13;lo=[];r=np.random.default_rng(5)
        for i in range(n):   # penas rasgadas: cada uma desce do osso ate a borda acesa
            x=(i+.6)/n;p=B[int(x*39)];z=mix(mix(11,8,x),(25+9*math.sin(x*3.0))*(1+.22*(-1)**i*(.5+r.random()))*(1-.45*x**3),f);d=_un(mix(V(0,-.55,-.7),V(.20*x+.05,-1,-.12),f));q=p+d*z;q[1]=max(1.,q[1]);R.linha(np.stack([mix(p*G,q*G,a) for a in(0,.2,.4,.6,.8,1.)]),(.5+.4*x,.55+.43*x),.65,e=.62);m=p+d*z*.66+mix(V(0,0,.6),V(2.3,0,0),f);m[1]=max(1.3,m[1]);lo+=[q,m]
        lo=np.array(lo[:-1]);R.linha(reto(lo*G,70),(.6,1.),1.45,BRASA_,1.75,falha=.03);R.linha(reto((lo+V(0,2.0,0))*G,50),(.6,1.),.6,'#ffc27a',.8,falha=.3)
    for i in range(7): x=(i-3)/3;R.linha(cr([(x*3,20,-9),(x*8,15,-22),(x*13,6,-38),(x*17,1.0,-54+6*abs(x)+2.5*(i%2))],12),(.2,.6),.8,e=.7)
    R.linha([( (i-6)/6*17,1.1,-54+6*abs(i-6)/6+(4.5 if i%2 else -1.5)) for i in range(13)],(.55,.62),1.3,BRASA_,1.7,falha=0);return R.malha(t=t,**k)
CASCOS=[(7.4,0,11.),(-7.4,0,11.),(6.8,0,-12.),(-6.8,0,-12.)]   # onde o javali pisa
def javali(eye,o=(0,0,0),yaw=0,s=1.,t=0,w=.5,cab=0.,**k):
    """o javali cortado: quatro patas grossas, costas peludas, mascara de armadura no focinho e nas pernas. 30 de altura, frente +z. cab 0..1: abaixa a cabeca"""
    R=Riscos(eye,o,yaw,s,w,seed=53);b=.35*math.sin(t*1.4);P=cr([(0,15,-18),(0,17.5,-11),(0,18.4,-1),(0,19.6+b,8),(0,17.4+b,14)],22);R.tubo(P,[5.2,7.8,8.6,9.4,7.6],(.35,.75),1.25,pontas=(1,0),aneis=4,ea=.35);r=np.random.default_rng(3)
    for i in range(2,21):   # pelo das costas
        for x in(-.45,0,.45): q=P[i]+V(8.6*math.sin(x),8.6*math.cos(x),0)*(1 if i>5 else .85);R.linha([q,q+V(1.6*x,2.4+2.6*r.random()+(1.6 if i>12 else 0),-2.6-1.4*r.random())],(.6+.01*i,.66+.01*i),.7,e=.85,falha=.0)
    c=V(0,15.6+b-6.5*cab,20.5-1.5*cab);f=V(0,10.2+b-7.8*cab,29.5-4*cab);R.tubo(reto([(0,17.4+b,14),c,f],14),[7.2,6.4,5.0,3.6],(.72,.9),1.2,pontas=(0,0));d=_un(f-c);u=V(1,0,0);v=np.cross(d,u)
    R.linha([f+(u*math.cos(a)*3.5+v*math.sin(a)*2.9) for a in np.linspace(0,6.283,15)[:14]],(.9,.95),1.1,fecha=True,falha=0)
    for g in(-1,1):
        R.linha([f+u*g*(1.3+.6*math.cos(a))+v*.7*math.sin(a)+d*.1 for a in np.linspace(0,6.283,9)[:8]],(.95,.95),.9,fecha=True,falha=0)
        for z in(0,1): R.linha(cr([f-d*(3.+2.6*z)+u*g*3.2+v*1.0,f-d*(1.+2*z)+u*g*6.4+v*.2,f-d*(.2+2*z)+u*g*7.0-v*(4.6-1.4*z)],8),(.9,1.),1.25,'#eafaff',1.4,falha=0)   # presas
        R.linha([c-d*3+u*g*4.6-v*5.,c-d*5+u*g*8.4-v*9.5,c-d*7.+u*g*6.4-v*4.5],(.85,.9),1.,falha=0);R.bola(c+u*g*4.0-v*3.9+d*.6,1.0,.95,.9,'#ffdf9a',1.9,8,0)   # orelha e olho
        R.linha([c-d*4+u*g*1.9-v*6.6,c+d*2+u*g*2.6-v*6.0,f-d*1.5+u*g*2.2-v*3.2,f+u*g*1.5-v*2.6],(.8,.95),1.,falha=0);[R.linha([c+d*x+u*g*2.5-v*(6.2-.28*x),c+d*x+u*g*4.9-v*(3.4-.1*x)],(.85,.9),.7,e=.8,falha=0) for x in(-2,1,4,7)]   # a armadura
    for i,(x,_,z) in enumerate(CASCOS):
        g=1 if x>0 else -1;h=17 if z>0 else 14.5;L=reto([(g*5.2,h,z-(0 if z>0 else -2)),(x*1.06,8.4,z+(1.4 if z>0 else -2.4)),(x,1.4,z)],12);R.tubo(L,[4.6,3.7,2.5,2.3],(.35,.03),1.15,pontas=(0,0))
        for y,q in((10.,3.6),(7.2,3.1),(4.4,2.9)): R.anel(np.array([np.interp(y,L[::-1,1],L[::-1,k_]) for k_ in range(3)]),(0,1,0),q,(.1+.02*y,)*2,.75,e=.8,n=10)
        for q in(-1,1): R.linha([(x+q*.35,.25,z+3.4),(x+q*2.6,.25,z+1.4),(x+q*2.3,.25,z-1.9),(x+q*.4,.25,z-1.2)],(0,.03),1.1,fecha=True,falha=0)
    for g in(-1,1): R.linha(cr([(0,16,-22),(g*.8,13,-26),(-g*.6,9,-26.5),(g*.3,6.5,-28)],8),(.7,.75),.8,falha=0)
    return R.malha(t=t,**k)
def javali_claro(eye,o=(0,0,0),yaw=0,s=1.,t=0,w=.3,cab=0.,**k):
    """o mesmo javali, para quando ele e o assunto do plano: so o contorno que a camera ve, o lado de la bem fraco, e a cara limpa (disco do focinho, presas para cima, orelhas, olho, mascara)"""
    R=Riscos(eye,o,yaw,s,w,e=1.25,seed=53);L_=1 if R.eye[0]>0 else -1;b=.35*math.sin(t*1.4);r=np.random.default_rng(3);u=V(1,0,0)
    P=cr([(0,15,-18),(0,17.5,-11),(0,18.4,-1),(0,19.6+b,8),(0,17.4+b,14)],22);R.tubo(P,[5.2,7.8,8.6,9.4,7.6],(.30,.70),1.25,pontas=(1,0))
    for i in range(1,21):   # a crina alta das costas
        for x in(0,.38*L_): q=P[i]+V(8.6*math.sin(x),8.6*math.cos(x),0)*(1 if i>5 else .85);R.linha([q,q+V(1.6*x,2.6+2.8*r.random()+(2.2 if i>12 else 0),-2.4-1.2*r.random())],(.55+.01*i,.60+.01*i),.8,e=.8,falha=0)
    for i in(7,12): a=np.radians(np.linspace(-35,50,8));R.linha([P[i]+V(L_*math.cos(x),math.sin(x),0)*(8.2 if i<9 else 9.) for x in a],(.55,.6),.5,e=.35,falha=0)   # costelas, fracas
    c=V(0,15.6+b-6.5*cab,20.5-1.5*cab);f=V(0,10.2+b-7.8*cab,29.5-4*cab);d=_un(f-c);v=np.cross(d,u);H=np.linalg.norm(f-c);rh=lambda x: float(np.interp(x,[-5,0,H*.5,H],[7.2,6.6,5.0,3.5]))
    R.tubo(reto([(0,17.4+b,14),c,f],14),[7.4,6.6,5.0,3.5],(.70,.86),1.25,pontas=(0,0));el=lambda q,A,B,n=14:[q+u*math.cos(a)*A+v*math.sin(a)*B for a in np.linspace(0,2*math.pi,n+1)[:n]]
    R.linha(el(f,3.6,3.0),(.86,.90),1.2,fecha=True,falha=0)
    for g in(-1,1):
        m_=1. if g==L_ else .6
        R.linha(el(f+u*g*1.35+d*.1,.55,.85,8),(.9,.92),.8,e=.9,fecha=True,falha=0)   # narinas
        a=cr([f-d*3.6+u*g*3.4-v*2.0,f-d*1.2+u*g*6.6-v*1.9,f+d*.6+u*g*7.9+v*1.6,f+d*.2+u*g*7.2+v*6.0],7);z=cr([f+d*.2+u*g*7.2+v*6.0,f-d*.2+u*g*6.1+v*1.9,f-d*1.6+u*g*4.9+v*.2,f-d*3.6+u*g*3.7+v*.1],7);R.linha(np.concatenate([a,z[1:]]),(.92,.97),1.35,'#fff0c4',1.25*m_,fecha=True,falha=0)   # presa
        R.linha(cr([c+d*.4+u*g*4.4+v*4.8,c-d*.4+u*g*6.4+v*8.6,c-d*3.2+u*g*7.0+v*13.2,c-d*5.6+u*g*5.6+v*9.0,c-d*5.8+u*g*3.8+v*5.4],5),(.86,.91),1.05,e=.9*m_,fecha=True,falha=0)   # orelha
        R.bola(c+d*3.4+(u*g*.80+v*.60)*rh(3.4),.95,.95,1.1,'#ffc76a',1.5*m_,8,0)   # olho
    for x in(1.2,H*.45,H*.74): R.linha([c+d*x+(u*math.cos(a)+v*math.sin(a))*rh(x) for a in np.radians(np.linspace(28,152,9))],(.88,.92),.7,e=.6,falha=0)   # a mascara de armadura
    R.linha([c+d*x+v*rh(x) for x in np.linspace(-3,H,6)],(.86,.92),.7,e=.6,falha=0);R.linha(cr([P[17]+V(0,9.0,0),(0,25.6+b,14),c-d*2.5+v*6.9],6),(.70,.78),1.1,falha=0)   # a mascara, e a nuca que liga as costas a cabeca
    for x,_,z in CASCOS:
        g=1 if x>0 else -1;n_=g==L_;q,y_=(1.2,.95) if n_ else (.75,.45);h=17 if z>0 else 14.5;L=reto([(g*5.2,h,z-(0 if z>0 else -2)),(x*1.06,8.4,z+(1.4 if z>0 else -2.4)),(x,1.4,z)],12);R.tubo(L,[4.6,3.7,2.5,2.3],(.30,.03),q,e=y_,pontas=(0,0))
        for y,p in((8.6,3.4),(4.6,2.9)) if n_ else (): R.anel(np.array([np.interp(y,L[::-1,1],L[::-1,j]) for j in range(3)]),(0,1,0),p,(.1+.02*y,)*2,.7,e=.6,n=10)
        for p in(-1,1): R.linha([(x+p*.35,.25,z+3.4),(x+p*2.6,.25,z+1.4),(x+p*2.3,.25,z-1.9),(x+p*.4,.25,z-1.2)],(0,.03),q,e=y_,fecha=True,falha=0)
    R.linha(cr([(0,16,-22),(.8,13,-26),(-.6,9,-26.5),(.3,6.5,-28)],8),(.65,.70),.9,falha=0)
    return R.malha(t=t,**k)
# ---------- os oito cortados, desenhados nas mesmas pecas das silhuetas (0 a 100). Vistos no livro de arte, pela wiki
def _perna_a(x,jx,jy,fx,w=3.2): return ('L',[(x,46),(jx,jy),((jx+fx)/2+(fx-jx)*.12,jy*.46),(fx,0)],w)
CORTADOS={
 'aranha':[('E',50,46,9,8),('P',[(41,50),(42,62),(46,54),(50,64),(54,54),(58,62),(59,50)]),('L',[(46,40),(44,32),(47,26)],2.4),('L',[(54,40),(56,32),(53,26)],2.4),('L',[(50,40),(50,26)],2.4),_perna_a(45,20,84,2),_perna_a(46,32,92,20),_perna_a(55,80,84,98),_perna_a(54,68,92,80),('L',[(46,46),(36,72),(36,36),(34,0)],3),('L',[(54,46),(64,72),(64,36),(66,0)],3),('E',20,84,5,5),('E',80,84,5,5),('E',32,92,4.5,4.5),('E',68,92,4.5,4.5)],
 'verme':[('L',[(24,0),(18,30),(26,62),(46,80),(66,76),(76,60)],20),('E',78,54,14,13),('P',[(66,62),(62,84),(73,66)]),('P',[(74,66),(77,92),(83,66)]),('P',[(84,64),(96,84),(91,58)]),('P',[(90,58),(108,66),(92,49)]),('P',[(66,50),(56,40),(70,44)]),('P',[(74,43),(72,26),(80,42)]),('P',[(84,42),(92,28),(90,47)]),('P',[(4,0),(46,0),(38,8),(12,8)])],
 'fenix':[('E',50,38,11,15),('L',[(50,48),(58,62),(48,74),(52,88)],6),('P',[(48,92),(58,95),(68,88),(56,84)]),('P',[(44,46),(26,66),(2,72),(-14,60),(-6,54),(0,42),(8,46),(14,32),(22,40),(28,28),(40,34)]),('P',[(56,46),(74,66),(98,72),(114,60),(106,54),(100,42),(92,46),(86,32),(78,40),(72,28),(60,34)]),('L',[(45,28),(40,14),(43,2)],5),('L',[(55,28),(60,14),(57,2)],5),('P',[(34,0),(50,0),(46,6),(38,6)]),('P',[(52,0),(68,0),(62,6),(54,6)]),('P',[(44,30),(30,10),(38,12),(46,24)])],
 'diabo':_bip(50,20,68,8,34,10)+[('E',50,82,9,10),('P',[(42,88),(36,98),(47,92)]),('P',[(58,88),(64,98),(53,92)]),('L',[(32,70),(20,50),(16,22)],8),('L',[(68,70),(80,50),(84,22)],8),('P',[(12,24),(22,24),(20,10),(12,12)]),('P',[(78,24),(88,24),(88,12),(80,10)]),('P',[(36,72),(18,104),(-6,112),(-14,86),(-8,62),(0,74),(8,58),(16,70),(24,60)]),('P',[(64,72),(82,104),(106,112),(114,86),(108,62),(100,74),(92,58),(84,70),(76,60)])],
 'evis':[('P',[(20,54),(30,82),(54,92),(76,84),(88,62),(80,38),(56,34),(34,40)]),('E',22,68,14,14),('P',[(12,78),(10,94),(18,84)]),('P',[(20,82),(22,98),(27,84)]),('P',[(28,82),(34,96),(35,80)]),('L',[(34,58),(24,34),(18,6)],11),('L',[(54,52),(50,30),(44,6)],10),('P',[(6,0),(28,0),(26,10),(10,10)]),('P',[(34,0),(54,0),(52,9),(37,9)]),('L',[(78,46),(88,28),(82,4)],12),('P',[(74,0),(98,0),(92,8),(76,9)]),('P',[(44,90),(50,100),(56,90)]),('P',[(60,90),(68,98),(72,86)])],
 'roc':[('L',[(8,40),(20,52),(36,56),(54,56),(76,50),(104,38)],9),('P',[(-6,42),(10,49),(13,38),(2,36)]),('P',[(8,46),(12,58),(17,48)]),('P',[(32,58),(30,82),(40,104),(64,118),(58,102),(70,104),(62,90),(74,88),(62,76),(72,70),(60,58)]),('P',[(36,54),(44,34),(60,18),(82,12),(74,22),(84,28),(72,32),(78,42),(62,50)]),('P',[(86,46),(98,54),(104,46),(118,48),(108,38),(118,28),(102,32),(90,36)])],
 'javali':_quad(28,80,24,20,0,12)+[('E',20,36,18,16),('P',[(0,34),(-6,20),(8,18),(18,26)]),('L',[(4,24),(-6,26),(-10,38)],4),('L',[(12,20),(4,16),(0,26)],4),('P',[(18,50),(16,64),(28,54)])]+[('P',[(26+8*i,52),(32+8*i,70-abs(i-2)*2),(36+8*i,50)]) for i in range(7)],
 'lagarto':[('L',[(6,44),(22,46),(46,44),(72,40),(92,30),(116,26)],15),('P',[(-10,50),(4,58),(18,54),(18,38),(2,34),(-10,42)]),('L',[(26,42),(14,24),(18,6)],9),('L',[(66,38),(78,22),(70,6)],9),('L',[(38,42),(46,22),(38,8)],8),('L',[(78,36),(92,20),(88,6)],8),('P',[(8,6),(28,6),(30,0),(6,0)]),('P',[(60,6),(80,6),(82,0),(58,0)]),('P',[(30,6),(46,6),(48,0),(28,0)]),('P',[(80,6),(98,6),(100,0),(78,0)])]+[('P',[(16+13*i,50),(21+13*i,68-3*abs(i-2)),(28+13*i,62-3*abs(i-2)),(29+13*i,48)]) for i in range(6)]}
NOMES8=['aranha','verme','fenix','diabo','evis','roc','javali','lagarto']
def _ideias():
    """vinte e quatro rabiscos que nunca passaram de ideia: bichos e gente de pedra, todos diferentes"""
    r=np.random.default_rng(20);u=r.uniform;L=[]
    for i in range(24):
        g=i%6
        if g==0: x=u(44,56);p=_bip(x,u(15,24),u(66,80),8,u(32,42),u(8,14))+[('E',x,u(80,86),u(7,11),u(7,10)),('L',[(x-20,70),(x-u(28,36),50),(x-u(20,34),u(20,34))],u(8,13)),('L',[(x+20,70),(x+u(28,38),u(52,92)),(x+u(22,36),u(30,110))],u(8,12))]+([('P',[(x-9,86),(x-16,104),(x-2,92)]),('P',[(x+9,86),(x+16,104),(x+2,92)])] if i%4 else [('P',[(x-10,90),(x,108),(x+10,90)])])
        elif g==1: p=_quad(u(26,34),u(72,80),u(22,34),u(13,20),0,u(7,12))+[('E',u(14,20),u(40,56),u(11,15),u(10,15)),('L',[(80,42),(94,u(40,60)),(u(90,104),u(20,76))],6)]+[('P',[(34+12*k,52),(40+12*k,u(62,82)),(46+12*k,50)]) for k in range(int(u(1,4.9)))]
        elif g==2: w_=u(60,100);p=[('P',[(50,58),(30,74),(50-w_*.6,w_*.9),(50-w_*.62,52),(28,50),(44,44)]),('P',[(50,58),(70,74),(50+w_*.6,w_*.9),(50+w_*.62,52),(72,50),(56,44)]),('E',50,54,8,u(11,16)),('L',[(50,66),(u(42,58),84)],6),('E',50,88,7,6),('L',[(50,42),(u(44,56),22),(50,u(2,10))],5)]
        elif g==3: a=u(.6,1.3);p=[('L',[(x,46+a*18*math.sin(x*.075+i)) for x in range(-4,106,10)],u(9,15)),('E',-4,46+a*18*math.sin(i-.3),12,10)]+[('P',[(20+22*k,50),(26+22*k,u(74,90)),(33+22*k,50)]) for k in range(4)]
        elif g==4: n=int(u(3,5.9));p=[('E',50,u(46,60),u(18,26),u(13,20))]+[('L',[(50,50),(50+s_*(18+11*k),u(56,84)),(50+s_*(14+15*k),0)],u(4,7)) for k in range(n//2+1) for s_ in(-1,1)]+[('P',[(42,66),(50,u(84,100)),(58,66)])]
        else: p=[('P',[(50-u(20,30),0),(50+u(20,30),0),(50+u(12,18),u(50,66)),(50-u(12,18),u(50,66))]),('E',50,u(70,80),u(12,18),u(12,16)),('L',[(38,56),(u(8,20),u(40,80)),(u(4,22),u(18,104))],u(7,11)),('L',[(62,56),(u(80,92),u(40,80)),(u(78,98),u(18,104))],u(7,11))]
        L.append(p)
    return L
IDEIAS=_ideias()
@unico
def _linhas(nome,eps=2.0):
    """contornos do desenho, em pontos do plano (0 a 100). nome: 0 a 15 (do jogo), um dos CORTADOS ou 'i0' a 'i23'"""
    mk,S,H_=_mk_sil(nome);return [np.array([(p[0]/S-75,(H_-p[1])/S-10,0) for p in q]) for q in _contornos(mk,eps)]
def figura(nome,eye,h=8.,o=(0,0,0),yaw=0,t=0,w=.10,cor='#f2ead8',e=1.2,tremor=.02,ordem='y',dupla=0.,**k):
    """a figura em pe, so de risco, com 100 do desenho = h. ordem: 'y' acende do chao para cima; 'l' desenha como quem risca. Mesmos k e some_ dos Riscos"""
    R=Riscos(eye,o,yaw,1.,w,cor,e,tremor,hash_(nome))
    for P in _linhas(nome):
        Q=reto(np.concatenate([P,P[:1]])*h/100,max(8,int(np.linalg.norm(np.diff(P,axis=0),axis=1).sum()/7)));n=len(Q)-1;a=len(R.L);R.linha(Q,(0,1))
        if ordem=='y' and len(R.L)>a: x=R.L[-1];R.L[-1]=x[:5]+(np.clip((x[0][:,1]+x[1][:,1])/2/h,0,1)*.9,x[6])
        if dupla: R.linha(Q*[.97,.97,1]+V(0,h*.012,-dupla),(0,1),.5,e=.45,falha=.3)
    return R.malha(t=t,**k)
def hash_(n): return sum((i+3)*ord(c) for i,c in enumerate(str(n)))%9973
# ---------- as marcas do javali na arena e o chao sem capim em cima delas
SIR=V(4,0,24.);SYAW=235.;SES=.75   # onde ele fica, para onde olha e o tamanho dele na arena
def cascos(o=None): R=rot('y',SYAW);return [(SIR if o is None else V(*o))+R@V(*c)*SES for c in CASCOS]
def _crista(a): return rot('y',SYAW)@V(3.5*math.sin(a),0,.6+4.5*math.cos(a))*SES   # onde a terra empurrada e mais alta (.44), a partir do meio da marca
@unico
def marcas_javali():
    """as quatro marcas fundas de casco partido, com a terra levantada em volta"""
    m=M();r=don.rng;R=rot('y',SYAW);f,g=srgb('#4b3d28'),srgb('#2f2618')
    for c in cascos():
        for s in(-1,1):
            P=[(s*.34,3.7),(s*.95,4.5),(s*1.9,3.5),(s*2.7,1.3),(s*2.75,-1.0),(s*2.2,-2.9),(s*1.1,-3.2),(s*.5,-1.4)]
            for q,y,k in((1.,.10,f),(.72,.13,g)):
                ce=V(s*1.75,0,.6);Q=[c+R@(ce+(V(x,0,z)-ce)*q)*SES+V(0,y,0) for x,z in P];a=sum(Q)/len(Q);[m.tri(a,Q[i],Q[(i+1)%len(Q)],k*r.uniform(.9,1.1),'x') for i in range(len(Q))];[m.tri(a,Q[(i+1)%len(Q)],Q[i],k*r.uniform(.9,1.1),'x') for i in range(len(Q))]
        N_=26;A_=[2*math.pi*i/N_ for i in range(N_)];K=[[c+_crista(a)*k*(r.uniform(.93,1.10) if y<.05 else 1)+V(0,y+(r.uniform(-.05,.05) if y>.2 else 0),0) for a in A_] for k,y in((.88,.07),(1.0,.44),(1.27,.02))]   # a terra que o casco empurrou para os lados
        for i in range(N_):
            j=(i+1)%N_;e_=srgb('#5d4d30')*r.uniform(.9,1.1);m.tri(c+_crista(0)*0+V(0,.07,0),K[0][i],K[0][j],e_,'x');m.tri(c+V(0,.07,0),K[0][j],K[0][i],e_,'x')
            for q in(0,1): m.quad(K[q][i],K[q][j],K[q+1][j],K[q+1][i],srgb('#85724a')*r.uniform(.82,1.12),'x');m.quad(K[q+1][i],K[q+1][j],K[q][j],K[q][i],srgb('#85724a')*r.uniform(.82,1.12),'x')
    return static(m)
@unico
def _capim_marcas():
    q=_capim(620,21.,64.,11,.4,1.15,('#9a9458','#b3a666','#7f8450'));c=q[0].mean(1);k=np.ones(len(c),bool)
    for p in cascos(): k&=np.hypot(c[:,0]-p[0],c[:,2]-p[2])>4.2
    return q[0][k],q[1][k],q[2][k]
@unico
def _arena_marcas():   # as lajes que estariam embaixo das marcas saem
    q=_arena();c=q[0].mean(1);k=np.ones(len(c),bool)
    for p in cascos(): k&=(np.hypot(c[:,0]-p[0],c[:,2]-p[2])>4.8)|(c[:,1]>1.)
    return q[0][k],q[1][k],q[2][k]
def arena_marcas(t,vento=1.): return J_(_chao_arena(),venta(_capim_marcas(),t,vento),_arena_marcas(),_gnomo(),_penhas_arena(),marcas_javali())
# ---------- a parede de giz
CW8,CH8,X8,Y8=2.28,1.96,-5.70,22.3   # passo da grade (6 colunas x 8 linhas) e o pe da primeira figura
def celula(i): return V(X8+CW8*(i%6),Y8-CH8*(i//6),.14)
def _nomes48():
    """as 48 ideias: nas quatro linhas de cima, os 16 do jogo (colunas 0 a 3) e os 8 cortados (colunas 4 e 5); nas quatro de baixo, 24 que so foram ideia"""
    a=iter(range(16));b=iter(NOMES8);c=iter(range(24));return [(next(a) if i%6<4 else next(b)) if i<24 else f'i{next(c)}' for i in range(48)]
N48=_nomes48()
@unico
def parede_giz8():
    """a parede escura do atelie (plano z=0), o chao, a bancada com a vela e as caixas de giz"""
    m=M();r=don.rng;c=srgb('#57505c')
    for i in range(-7,8):
        for k in range(8): box(m,(i*3.2+(1.6 if k%2 else 0),2.1+4.2*k,-.35),(3.17,4.16,.6),'x',c*r.uniform(.90,1.06))
    for i in range(-9,10):
        for k in range(7): box(m,(i*2.4,-.2,2.3+k*4.6),(2.34,.4,4.54),'x',srgb('#5a4032')*r.uniform(.78,1.1))
    box(m,(0,.5,.1),(48,1.,.5),'x',srgb('#3d3038'));[box(m,(-6.9+.9*x,3.0,2.6+1.*z),(.35,3.0,.35),'x',srgb('#5d3f2c')) for x in(-1.6,1.6) for z in(-.8,.8)];box(m,(-6.9,4.6,2.6),(4.6,.34,2.6),'x',srgb('#7a5238'))
    lathe(m,[(0,.55),(.08,.6),(.10,.32),(1.25,.26)],'x',srgb('#e6d9bd'),(-6.2,4.78,2.9),seg=8);box(m,(-7.9,4.95,2.6),(1.3,.35,.9),'x',srgb('#b9a27c'),rot('y',12));[box(m,(-8.2+.22*k,5.17,2.5),(.13,.13,.7),'x',srgb('#efe9dc'),rot('y',12+4*k)) for k in range(5)]
    return static(m)
def vela8(t): return fogo(V(-6.2,6.0,2.9)+np.random.default_rng(3).normal(0,.03,(5,3)),t,.19,.7,1.4,2)
@unico
def pano_giz():
    """o trapo de apagar, 2.6 de largura, no plano xy"""
    m=M();r=don.rng;n=13;P=[V((1.25+.28*math.sin(a*3+.6)+r.uniform(-.1,.1))*math.cos(a),(.95+.22*math.sin(a*2)+r.uniform(-.1,.1))*math.sin(a),0) for a in np.linspace(0,2*math.pi,n+1)[:n]]
    for i in range(n): a,b=P[i],P[(i+1)%n];m.tri(V(0,0,.16),a,b,srgb('#a59a8a')*(.78+.30*(i%2))*r.uniform(.95,1.05),'x')
    return static(m)
def po_forma(nome,o,h,x,seed=0,cor='#cfc4b2',e=.80,n=120):
    """o po de giz de uma figura apagada: sai da parede, fica no ar com a mesma forma e vai se abrindo devagar. x: segundos desde que o pano passou"""
    if x<=0: return None
    r=np.random.default_rng(seed+91);L=_linhas(nome);l=[np.linalg.norm(np.diff(p,axis=0),axis=1).sum() for p in L];P=np.concatenate([reto(p,max(4,int(n*q/sum(l)))) for p,q in zip(L,l)])*h/100;m=len(P);f=1-math.exp(-x*1.5);z=r.uniform(1.6,5.2);N=r.normal(0,1,(m,3))
    P=P*(1+.04*f)+V(*o)+V(.5*math.sin(seed*1.7)*f+.12*math.sin(x*1.3+seed),-.34*f-.07*x+.06*math.sin(x*1.1+seed*2),z*f)+N*(.012+.020*f+.008*x);g=max(10,m//5);c=r.random((g,3));Q=V(*o)+np.stack([(c[:,0]-.5)*h*1.1,h*c[:,1]-(.5+1.9*c[:,2])*x-.5*x*x*c[:,2],.3+z*.6*f*c[:,1]],1);P=np.concatenate([P,Q]) if x<2.2 else P
    s=(.026+.032*r.random(len(P)))[:,None]*min(1,x*9);a=r.random(len(P))*6.28+x*.7;T=np.stack([P+np.stack([np.cos(a+q),np.sin(a+q),.3*np.sin(a+2*q)],1)*s for q in(0,2.1,4.2)],1);return T,np.tile(srgb(cor),(len(P),1))*(.7+.5*r.random((len(P),1))),np.full(len(P),e*(.72+.28*math.exp(-x)))
# ---------- a sombra de gente de verdade (criador e fa): uma cor so, sem rosto
def gente_sombra(t,pose,o=(0,0,0),yaw=0,s=1.,cor='#14121c',**k):
    """devolve a malha e I_ (W, g). Corpo inteiro, com mao e dedos, tudo na mesma cor"""
    q,I_=morador('vulto',pose,'neutro',tuple(o),yaw,t,s,**k);n=len(q[2]);return (q[0],np.tile(srgb(cor),(n,1)),np.full(n,.001)),I_
def sombra_parede(t,o,z,s=2.2,pose=None,cor='#0b0a10',cor2='#15131c',**k):
    """a sombra projetada na parede do plano z (fica a 0.02 dela). o=(x,y dos pes). Devolve malha e pos(n): onde esta a palma da mao n, na parede"""
    q,I_=morador('vulto',vive('vulto',t) if pose is None else pose,'neutro',(0,0,0),0,t,**k);T=q[0]*s+V(o[0],o[1],0);Z=T[...,2];T[...,2]=z+.02+.05*(Z-Z.min())/max(1e-6,np.ptp(Z));n=len(q[2]);b=np.linspace(0,1,n)[:,None];return (T,np.tile(srgb(cor),(n,1)),np.full(n,.001)),lambda n_:(lambda p:V(p[0]*s+o[0],p[1]*s+o[1],z+.10))(palma(I_['W'],n_,.05,.35)[0])
# ---------- a maquete do mundo: o Donecker tem 10 de altura, as montanhas ate 90, a mesa 1100 de largura e o criador 600
@unico
def _montanha(i):
    """morro de pedra de 1 de altura e 1 de raio, para esticar"""
    r=np.random.default_rng(i+60);n=9;m=M();P=[(1.,0),(.80,.26),(.60,.55),(.36,.80),(.13,1.)];g=[[V(q*r.uniform(.86,1.12)*math.sin(6.283*k/n+j*.2),y+(r.uniform(-.05,.05) if 0<j<4 else 0),q*r.uniform(.86,1.12)*math.cos(6.283*k/n+j*.2)) for k in range(n)] for j,(q,y) in enumerate(P)];c=[srgb(x) for x in('#7f8a4c','#8b8560','#97907c','#aaa597')]
    for j in range(4):
        for k in range(n): l=(k+1)%n;m.quad(g[j][k],g[j][l],g[j+1][l],g[j+1][k],c[j]*r.uniform(.86,1.12),'x',v=.05)
    a=sum(g[4])/n+V(0,.05,0);[m.tri(g[4][k],g[4][(k+1)%n],a,c[3]*1.08,'x') for k in range(n)];return static(m)
def _lugares_m():
    r=np.random.default_rng(4);L=[]
    for i in range(34):
        a=2*math.pi*(i+r.uniform(-.25,.25))/34;f=math.cos(a)>.45;R=r.uniform(128,186);L.append((R*math.sin(a)*1.02,R*math.cos(a)*1.02,r.uniform(22,36),(r.uniform(16,30) if f else r.uniform(48,92)),i%6,r.uniform(0,360)))
    return L
LUG_M=_lugares_m()
PE_M=[(-118,-60),(-78,-104),(-128,28),(-90,86),(-44,126),(8,136),(58,122),(104,80),(128,18),(118,-48),(82,-100),(-60,-30),(66,-22),(-66,46),(70,52),(-30,-128)]   # onde ficam os dezesseis
@unico
def _placa_m():
    """o chao da maquete, 400 x 400, com a terra aparecendo nos lados"""
    q=relvado(200,40,('#8f9450','#b0a65e','#78863f'),21,.25,pot=1.,esc=.22);m=M();c=[srgb(x) for x in('#6d5436','#8a6c46','#5a452e')]
    for a in range(4):
        R=rot('y',90*a)
        for k in range(20):
            for j in range(3): x=-200+20*k;m.quad(*[R@V(p,y,200) for p,y in((x,-4.5*(j+1)),(x+20,-4.5*(j+1)),(x+20,-4.5*j),(x,-4.5*j))],c[j]*don.rng.uniform(.9,1.1),'x')
    return J_(q,static(m))
@unico
def _mesa_m():
    """a mesa de trabalho: tabuas, a folha com o tamanho original do mundo riscado, lapis, regua, cola e pincel, todos do tamanho de gente"""
    m=M();r=don.rng
    for i in range(12): box(m,(-605+110*i,-26,-10),(108,16,760),'x',srgb('#7a5236')*r.uniform(.86,1.1))
    box(m,(0,-17.6,0),(470,1.,460),'x',srgb('#d9cba6'));[box(m,(x,-16.9,z),(w,.5,d),'x',srgb('#5d6f86')) for x,z,w,d in((-201,0,4,406),(201,0,4,406),(0,-201,406,4),(0,201,406,4))];[box(m,(x,-16.8,222),(1.6,.5,14),'x',srgb('#5d6f86')) for x in range(-200,201,25)]
    R=rot('y',20)@rot('z',90);c=V(-40,-10,285);lathe(m,[(-110,7),(80,7)],'x',srgb('#d9932f'),c,R,seg=6);lathe(m,[(80,7),(104,1.2)],'x',srgb('#e8cfa2'),c,R,seg=6);lathe(m,[(-124,7.4),(-110,7.4)],'x',srgb('#b8524a'),c,R,seg=8)
    lathe(m,[(-18,34),(40,34),(46,24),(52,10),(70,8)],'x',srgb('#e9e2d2'),(300,0,120),seg=12);lathe(m,[(70,10),(92,4)],'x',srgb('#c9523c'),(300,0,120),seg=10);lathe(m,[(-18,30),(48,34)],'x',srgb('#5d6f86'),(-300,0,-60),seg=12);[lathe(m,[(0,3),(118+14*k,3)],'x',srgb(k_),(-312+12*k,30,-64),rot('z',9-8*k)@rot('x',6),seg=6) for k,k_ in enumerate(('#c9a06a','#8a5a3a','#d8b878'))]
    return static(m)
def maquete(f,t,mesa=True,treme=0.,estatuas=True,fora=()):
    """o mundo na mesa. fora: estatuas que este plano nao mostra (no aperto, a 12 e a 15 ficam enfiadas nas montanhas e so um pedaco aparece). f: tamanho (1 = o original; menos = espremido: as montanhas chegam perto e crescem). treme: sacode enquanto muda"""
    L=[_mesa_m() if mesa else None];q=_placa_m();L.append((q[0]*[f,1,f],q[1],q[2]));cr_=1+.55*max(0,1-f);j=lambda i:treme*2.2*math.sin(t*47+i*2.3)
    for i,(x,z,w,h,k,a) in enumerate(LUG_M): g=_montanha(k);L.append(put((g[0]*[w*mix(1,f,.35),h*cr_,w*mix(1,f,.35)],g[1],g[2]),(x*f+j(i),-.5,z*f),a+4*treme*math.sin(t*31+i)))
    if estatuas:
        for i,(x,z) in enumerate(PE_M):
            if i not in fora: L.append(put(J_(silhueta(i,30.,2.6,'#b3a690',.0,'#8b7f6c',0),slab((0,.6,0),(15,1.2,8),'#6d5436')),(x*f,0,z*f),math.degrees(math.atan2(-x,260-z))*-.4,s=1.15))
    return J_(*L)
@unico
def extra_m(): return J_(silhueta('evis',58.,4.5,'#efe4cc',.10,'#cdbd9c',0),slab((0,1.,0),(30,2.,14),'#8a6c46'))   # o gigante a mais, ainda de gesso
# ---------- a janela do fa: as estacoes passando
EST=[('#a9cbe8','#8fbf6a','#f0a3bd','#ffd0de'),('#79b4ea','#5fa044','#3f8f38',None),('#dcae7c','#b08a4a','#d86a26','#e88a34'),('#bccada','#eef3f8',None,'#ffffff')]   # ceu, chao, copa, o que cai
def _estacao(i,t):
    """um painel de 7.2 x 8.2 no plano xy, com a mesma arvore em outra estacao"""
    c,g,f,q=EST[i%4];m=M();m.quad(V(-3.6,-4.1,0),V(3.6,-4.1,0),V(3.6,4.1,0),V(-3.6,4.1,0),srgb(c),'x',v=0);m.tri(V(-3.6,-4.1,.03),V(3.6,-4.1,.03),V(3.6,-2.2,.03),srgb(g),'x');m.tri(V(-3.6,-4.1,.03),V(3.6,-2.2,.03),V(-3.6,-1.7,.03),srgb(g)*.92,'x')
    b=srgb('#5a4132') if f else srgb('#6a5c58');L=[((.3,-3.1),(.35,-.6),.55),((.35,-.8),(-1.3,1.1),.26),((.35,-.6),(1.7,1.3),.28),((.35,-.7),(.4,1.9),.22),((-.5,.2),(-1.9,.5),.16),((1.1,.5),(2.3,.4),.16)]
    for a,z,w in L: a,z=V(*a,.06),V(*z,.06);d=z-a;n=V(-d[1],d[0],0)/np.linalg.norm(d)*w/2;m.quad(a-n,a+n,z+n*.6,z-n*.6,b,'x',v=.03);(f is None) and m.quad(z-n*.6+V(0,.05,.01),a-n+V(0,.2,.01),a+n*.2+V(0,.25,.01),z+V(0,.16,.01),srgb('#ffffff'),'x')
    if f:
        r=np.random.default_rng(i%4)
        for k in range(15): x,y,s=r.uniform(-2.0,2.4),r.uniform(.3,3.0),r.uniform(.55,1.05);P=[V(x+s*math.cos(a),y+s*.85*math.sin(a),.09+.002*k) for a in np.linspace(0,6.283,8)[:7]];c_=srgb(f)*r.uniform(.78,1.2);[m.tri(V(x,y,.1+.002*k),P[j],P[(j+1)%7],c_,'x') for j in range(7)]
    if q:
        r=np.random.default_rng(9)
        for k in range(34): v=r.uniform(1.6,3.4);x=(r.uniform(-3.4,3.4)+.5*math.sin(t*2+k)-t*.6)%6.8-3.4;y=4.-((r.uniform(0,8)+t*v)%8.);s=r.uniform(.07,.15);a=t*3+k;m.quad(*[V(x+s*math.cos(a+b_),y+s*math.sin(a+b_)*.8,.16) for b_ in(0,1.57,3.14,4.71)],srgb(q),'x')
    return lum(static(m),.92)
def estacoes(x,t):
    """a fita das estacoes correndo atras do vidro. x: quantas ja passaram"""
    i=math.floor(x);f=x-i;f=sm(min(1,max(0,(f-.30)/.70)));return J_(*[put(_estacao(i+k,t),(JAN_[0]+7.2*(k-f),JAN_[1],-10.0)) for k in(0,1) if k-f<1])
JAN_=(-5.2,12.2)
