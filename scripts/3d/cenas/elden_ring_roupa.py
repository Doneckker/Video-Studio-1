"""Elden Ring: nao pegue essa roupa do chao (productions/elden-ring-roupa)"""
import pecas,cv2
from pecas import _em
from moderno import *
from presentes import *
from povo import vive,corre,agachado,rumo,morador
from gigantes import cabo,poeirao,brilhinho,cadeado
from objetos import bate,castelo
from pistas import etiqueta,confetinho,vulto
from truques import placa_m,notas,poco_pedra
from lugares import estrada,arvore,chao,caixote,barril,cadeira
from gigantes import campo,horizonte
from duelo import pedra_banco
from truques import _texto
from cenas.dark_souls_2_elevador import dk,pega,bolas,bafos
from cenas.dark_souls_patches import no_tronco
J_=lambda *a:join(*[q for q in a if q is not None])
FILL=lambda x,y,z,k=1.,r=16:(x,y,z,.80*k,.70*k,.58*k,r)
D3=lambda g:V(math.sin(math.radians(g)),0,math.cos(math.radians(g)))   # direcao de um giro
G.update(
 ruina_=dict(sun=(.45,.55,.70),sunc=(1.15,.84,.58,.95),amb=((.115,.10,.125),(.20,.205,.29)),fog=((.46,.34,.36),.0085,(.15,.135,.235),.9),expo=1.16,bloom=.45),
 jogo_=dict(sun=(-.45,.60,.62),sunc=(1.10,.95,.66,.9),amb=((.10,.10,.10),(.20,.23,.25)),fog=((.60,.52,.34),.0085,(.26,.33,.36),.9),expo=1.12,bloom=.45),
 sala_r=dict(sun=(.3,.8,.6),sunc=(.30,.27,.36,.6),amb=((.075,.06,.075),(.13,.115,.17)),fog=((.05,.04,.06),.008,(.03,.025,.04),.85),expo=1.28,bloom=.55))
# ---- 1. o gancho
BIPS=(1.50,1.78,2.04)
PC,OJ,OF,CJ=V(-1.9,0,1.2),V(2.3,0,-.5),V(.9,0,1.9),V(.35,0,.35)
def s_jaula(u,D,t):
    e=em_('jaula');h=e('não')+.05;s6=e('seis')+.02;x=u-h;L=[RUIN,put(embrulho(ab=min(1,.34+u/.45),w=3.4,h=2.0),PC,8)];inf=.30+.85*livre(u/.42)+.10*math.exp(-u*5)*math.sin(u*24);per=pisca_(u,BIPS,4.) if x<0 else .30+.45*pisca_(u,[h+.3+.62*i for i in range(9)],3.5);k=rampa(x,.12,.58);sus=max(0,1-abs(u-1.60)/.14)*(u>1.48)
    laco=26*math.sin(u*17)*math.exp(-max(0,u-1.5)*3)*(u>1.5)+5*math.sin(t*3)
    if k<.02:
        p=agachado(t,1.,spine=(20-5*sus,0,0),head=(2-10*sus,26,0));o,yaw=OJ,-69;s=1.15*inf/1.15;al=PC+V(1.50*s,3.30*s-.20,.25);re=rampa(u,.62,1.48);P=mix(al+V(1.7,.5,-.1),al,re)+V(0,.03*math.sin(t*19),0)*(1-re);H,pu=toca(p,P,o,yaw,'R',(-.10,-.22,1),(0,-1,-.2));f=mixe(expr('curioso',pal=.26),expr('surpreso'),rampa(u,1.48,1.58))
        q,W=dk(p,f,o,yaw,t,wind=.35,hand=(H,('L',(1.5,4.7,1.2))),maos={'R':'apontar','L':'solta'},pulso={'R':pu});L+=[q,calcola(PC+V(0,.12+3.36*s,0),t,s,yaw=6,laco=laco,infla=.10*math.sin(u*5),perigo=per)];pl=PC+V(0,2,1.5)
    else:   # dentro da jaula: de pe, a calcola pendurada no dedo, a outra mao na grade
        p=pm(agachado(t,1.),idle(t,spine=(6,0,0),head=(-3,4+3*math.sin(t*1.7),3)),k);o=mix(OJ,OF,k);o[1]=.9*math.sin(math.pi*k)*(k<1);yaw=mix(-69,-3,k);a=math.radians(38.6);gr=CJ+V(4.5*math.sin(a),6.0,4.5*math.cos(a));kg=rampa(x,.62,.95)
        HR=tuple(mix((-1.0,4.6,2.0),(-1.75,6.55,1.45),k));HL,pg=toca(p,gr+V(0,0,-.05),o,yaw,'L',cabo('L',(0,1,0),(0,.1,1))[0],cabo('L',(0,1,0),(0,.1,1))[1],'segurar','palma',.17);HL=('L',tuple(mix((1.6,4.8,1.2),HL[1],kg)))
        f=mixe(expr('surpreso',ab=.5),mixe(expr('medo'),expr('triste',pal=.42,altR=.18),rampa(u,s6-.5,s6)),rampa(x,.7,1.1));q,W=dk(p,f,o,yaw,t,wind=.35+.5*(1-k),hand=(('R',HR),HL),maos={'R':'apontar','L':('aberta','segurar',kg)},pulso={'R':((-.25,-.45,1),(0,-1,-.3)),'L':(*pg,max(.01,kg))});pt,_=ponta(W,'R');s=mix(1.15,.80,k);cp=mix(PC+V(0,.12+3.36*1.15,0),pt+V(0,.10,-.10),k);bal=9*math.sin(t*2.6)+22*math.exp(-max(0,x-.5)*2.4)*math.sin(x*8)
        L+=[q,calcola(cp,t,s,R=rot('y',6*(1-k)-14*k)@rot('z',bal*k),chato=mix(1,.55,k),perigo=per,pv=tuple(mix((0,0,0),(0,-.02,.93),k)))];pl=cp+V(0,-1.4,1.2)
    y=34*min(1,max(0,-x/.30))**1.6 if x<0 else .55*abs(math.sin(x*15))*math.exp(-x*7)
    if x>-.30: L.append(jaula(CJ+V(0,y,0),4.5,12.4,16,4.85,rot('z',2.2*math.sin(x*21)*math.exp(-x*5)) if x>0 else None))
    L+=[poeirao(CJ,x,60,4,.42,1.3,'#8f8088',.55),motes(t,40,(0,5,0),(16,11,12),8,'#ffb070',.05,.8,1.6)]
    xb=u-s6;sh=1.0*math.exp(-x*6.5)*(x>0)+.55*math.exp(-xb*8)*(xb>0)
    if xb>-.14: z=9.5*max(0,-xb/.14)**1.4;q=_seis();b=.0 if xb<0 else .10*math.exp(-xb*7)*math.sin(xb*40);L.append(put(q,CJ+V(.0,10.15,4.75+z+b),0,1.,rot('z',-1.5)@rot('x',-2)));L.append(burst(CJ+V(0,11,5),xb,50,'#ffd27a',3,16,.16,.5) if xb>0 else None)
    zc=rampa(x,-.1,.5);eye=rota([(0,(-1.5,3.0,11.6)),(.22,(-1.4,3.1,11.9)),(.82,(.1,5.4,20.6)),(1.6,(.1,5.2,19.8))],u);at=rota([(0,(-1.75,2.5,1)),(.22,(-1.7,2.6,1)),(.82,(.25,5.3,0)),(1.6,(.25,5.2,0))],u);z2=rampa(x,.9,D-h);eye=mix(eye,mix((.35,7.0,21.2),(.35,7.1,19.6),z2),zc);at=mix(at,(.35,7.0,0),zc)
    return tela(J_(*L),eye,at,50,'ruina_',[luz_p(pl,1.25*per,8.),FILL(3,8,12,.55),(0,12,10,1.1*math.exp(-xb*5)*(xb>0),.8*math.exp(-xb*5)*(xb>0),.35*math.exp(-xb*5)*(xb>0),13)],t=t,cen=(0,5,0),ext=15,shake=sh)
@unico
def _seis():
    q=letras('6 MESES',2.15,.75,'#ffc24a',cor2='#8a3a14');f=6.7/np.ptp(q[0][...,0]);return lum((q[0]*V(f,1.05*f+.12,1),q[1],q[2]),.42)
# ---- 2. a pergunta: lupa, pinca, escudo e graveto
BLOCO=lambda o,s=1.:_bloco(o,s)
@unico
def _bloco(o,s): return slab(V(*o)+V(0,.5*s,0),(5.0*s,1.0*s,3.8*s),'#6f6872')
PQ,OQ=V(-2.7,1.,1.5),V(2.7,0,-1.6)
def atras_do_escudo(u,t,baixa=0.,face='serio',cut=0.,o=OQ,alvo=None,lado=0.,tr=0.,incl=0.,cai=-1.):
    """de capacete, com o escudo na mao direita e o graveto na esquerda. baixa: quanto se encolhe. lado: quanto sai de tras do escudo. cai: segundos desde o susto (puxa o graveto para junto do corpo, sem largar)"""
    yaw=rumo(o,PQ);d=D3(yaw);sd=V(-d[2],0,d[0]);sd=sd if sd[2]>0 else -sd   # sd: o lado esquerdo dele
    q0=o+sd*lado-d*.95*baixa;p=pm(idle(t,spine=(8+incl,0,0),head=(-4-incl*.5,14,0)),agachado(t,1.,spine=(6,0,0),head=(8,6,0)),baixa);es=o+d*2.15-sd*.75+V(0,.05*abs(math.sin(t*31))*tr,0);pe=es-d*.42+V(0,mix(4.5,3.4,baixa),0)-sd*.5*baixa;HR,pr=toca(p,pe,q0,yaw,'R',(.2,.55,1),(0,-.3,1),'aberta','palma',.05)
    al=(PQ+V(.15,3.05,1.15)) if alvo is None else V(*alvo);S=o+sd*lado+V(0,5.1,0)+sd*1.35+d*1.45;ax=al-S;ax/=np.linalg.norm(ax);Q=rot('y',-yaw);pu=cabo('L',Q@ax,(0,-.4,1));cu=.42*max(0,math.sin(u*7.5))*cut;pg_=al-ax*(5.05+.55*(1-cut))-ax*(cu-.42)
    if cai>0: k=rampa(cai,0,.15);a2=V(0,1,0)+sd*(.20+.03*math.sin(t*31))-d*.06;ax=mix(ax,a2/np.linalg.norm(a2),k);ax/=np.linalg.norm(ax);pg_=mix(pg_,q0+V(0,3.75,0)+sd*1.75+d*1.25,k);pu=cabo('L',Q@ax,(0,-.4,1))
    HL,pl=toca(p,pg_,q0,yaw,'L',pu[0],pu[1],'punho','palma',.17)
    q,W=dk(p,face,q0,yaw,t,wind=.25,sem=('hat','sword'),hand=(HR,HL),maos={'R':'aberta','L':'punho'},pulso={'R':pr,'L':pl});c=capacete();L=[q,no_chapeu(W,q=(c[0]*V(1.22,1.20,1.22),c[1],c[2]),y=8.35),put(escudo(),es,yaw,.86)]
    L.append(pega(W,'L',graveto()))
    return J_(*L),W
def s_pergunta(u,D,t):
    e=em_('pergunta-no-ar');c1=e('nem')-.05;c2=e('aconteceu')-.12;c3=e('ninguém')-.18;bi=e('perigoso',fim=True)+.02;L=[RUIN,motes(t,30,(0,5,0),(16,11,12),8,'#ffb070',.05,.8,1.6)]
    if u<c1:   # a lupa: o olho enorme
        z=u/c1;p=idle(t,spine=(20+4*z,0,0),head=(4,-4,-6*math.sin(u*4)));H=mats(p,(0,0,0),0)['head'];ol=H[0]@V(-.50,7.92,3.15)+H[1]+V(.10*math.sin(u*6),0,0);HR,pr=toca(p,ol-V(0,1.72,0),(0,0,0),0,'R',*cabo('R',(0,1,0),(.7,0,1)),'punho','palma',.17);q,W=dk(p,expr('curioso',pal=.10),(0,0,0),0,t,wind=.2,hand=(HR,('L',(1.1,4.6,1.5))),maos={'R':'punho','L':'solta'},pulso={'R':pr});c,B=palma(W,'R',.17,.12,0)
        L+=[q,put(lupa(dentro='olho'),c,s=.84),_bloco((.5,-.2,6.2),1.),calcola((.5,4.05,6.2),t,1.,yaw=180,laco=6*math.sin(t*5),vento=.05)];return tela(J_(*L),mix((1.7,8.8,14.6),(1.0,8.6,13.4),z),(-.05,6.5,1.5),42,'ruina_',[FILL(4,9,7,.55)],t=t,cen=(0,5,2),ext=11)
    if u<c2:   # a pinca, com nojo
        x=u-c1;p=idle(t,spine=(-7,0,4),head=(-6,-10,8));o=V(1.9,0,0);yaw=-24;ax=V(-.86,.40,.30);ax/=np.linalg.norm(ax);HR,pr=toca(p,o+V(-2.2,6.0,1.35),o,yaw,'R',*cabo('R',rot('y',-yaw)@ax,(0,-.6,1)),'punho','palma',.17);q,W=dk(p,expr('triste',inc=.1,olho=.9,sorr=-1,ox=-.10),o,yaw,t,wind=.2,hand=(HR,('L',(1.5,5.6,1.2))),maos={'R':'punho','L':'aberta'},pulso={'R':pr});c,B=palma(W,'R',.17,.12,0);R=align(V(0,1,0),B[:,2]);tp=c+R@V(0,3.0,0)
        L+=[q,put(tenaz(),c,s=.70,R=R),calcola(tp,t,.84,R=rot('y',14)@rot('z',7*math.sin(t*3.4)),chato=.62,pv=(0,-.05,.80))];return tela(J_(*L),(-.9,6.8,20.4-1.2*x),(-.85,6.1,0),46,'ruina_',[FILL(3,9,11,.55)],t=t,cen=(0,5,0),ext=12)
    if u<c3:   # capacete, escudo e graveto: so o lacinho balanca
        x=u-c2;z=sm(x/(c3-c2));q,W=atras_do_escudo(u,t,.0,mixe(expr('serio'),expr('curioso'),rampa(x,1.2,2.)),rampa(x,.1,.4),tr=.5);L+=[q,_bloco(tuple(PQ*[1,0,1]),1.),calcola(PQ+V(0,3.3,0),t,1.,yaw=10,laco=26*max(0,math.sin(u*7.5-.9)))]
        return tela(J_(*L),mix((-2.7,6.4,20.4),(-1.6,5.8,18.4),z),mix((-.35,4.9,0),(-.5,4.7,0),z),47,'ruina_',[FILL(5,8,10,.55)],t=t,cen=(0,5,0),ext=13)
    x=u-c3;y=u-bi;ch=rampa(x,.3,2.2)*(1-rampa(y,.04,.16));per=pisca_(u,(bi,bi+.28,bi+.56,bi+.84),4.);es=rampa(y,.04,.17);z=sm(x/(bi-c3));o=OQ+V(-1.0,0,.6)*rampa(x,.3,2.2);f=mixe(expr('curioso',pal=.22),expr('medo'),es)
    q,W=atras_do_escudo(u,t,es*.62,f,.0,o,PQ+V(1.2,2.6,.6),lado=1.35*ch-.55*es,tr=2.2*es,incl=16*ch,cai=y-.04);sq=.12*math.exp(-max(0,y)*6)*(y>0);L+=[q,_bloco(tuple(PQ*[1,0,1]),1.),calcola(PQ+V(0,3.3*(1-sq),0),t,1.,yaw=22,laco=(30*math.sin(y*26)*math.exp(-y*4) if y>0 else 3*math.sin(t*3)),infla=sq,perigo=per)]
    return tela(J_(*L),mix((-5.6,6.6,16.6),(-4.3,5.6,14.0),z),mix((-.2,4.8,0),(-.3,4.6,.2),z),46,'ruina_',[luz_p(PQ+V(0,2,1.5),1.2*per,8.),FILL(4,8,11,.5)],t=t,cen=(0,5,0),ext=13,shake=.12*math.exp(-y*6)*(y>0))
# ---- 3. o aviso: a sala do jogador, a partida e a tela vermelha
RELOGIO=V(0,20.3,-8.9)
def jogador_(t,susto=0.,s=1.):
    """quem joga, so em sombra, de costas para a camera, no sofa"""
    p={**sitp(t),'bob':-1.15,'spine':(5-9*susto,0,0),'head':(-6-8*susto,0,0),'thighL':(-84,0,9),'thighR':(-84,0,-9)};H=(('R',tuple(mix((-.74,5.3+.05*math.sin(t*17),2.2),(-2.2,8.2+.10*math.sin(t*23),.5),susto))),('L',tuple(mix((.74,5.3+.05*math.sin(t*19),2.2),(2.2,8.2+.10*math.sin(t*21),.5),susto))));q,I_=sombra_dela(t,p,(0,0,3.6),180,None,1.12,'#17141f','jogador',hand=H,maos='segurar' if susto<.3 else 'aberta');return q,I_
def tv_jogo(t):
    return tela(J_(RUIN,dk(walk(t*7),None,(0,0,0),20,t,wind=.5,fala=False)[0],put(arvore_reino(),(7,-6,120),0,7.5)),(-3,5.5,-15),(0,5.2,0),44,'jogo_',[FILL(2,8,-9,.6)],t=t,ext=16)
def tv_aviso(t,k):
    f=.75+.25*math.sin(t*14);q=J_(slab((0,0,-.3),(30,18,.2),'#c01418',.95*f*k),put(_aviso(),(0,0,.1),0,1.));return tela(q,(0,0,12.6),(0,0,0),34.8,'breu',[(0,0,6,2.2*k,1.6*k,1.5*k,20)],t=t,v=.1)
@unico
def _aviso():
    a=letras('TRAPAÇA',2.35,.25,'#fff3e6');b=letras('DETECTADA',1.95,.25,'#fff3e6');f=lambda q,w,y:put(q,(0,y,0),0,w/np.ptp(q[0][...,0]));m=M();[m.quad(V(-6.5,y,.0),V(6.5,y,.0),V(6.5,y+.16,.0),V(-6.5,y+.16,.0),srgb('#fff3e6'),'x') for y in(-2.95,2.75)];return lum(J_(f(a,11.2,.25),f(b,11.8,-2.35),static(m)),1.1)
def s_aviso(u,D,t):
    e=em_('aviso');c1=e('um',1)-.15;c2=e('pouco')-.16;la=e('presente')-.12;pg=e('pegou')-.05;tr=e('trapaça')-.04
    if u<c1:   # duzentas e vinte horas
        z=rampa(u,c1-.45,c1);q,_=jogador_(t);g=30*360*(1-(1-min(1,u/1.95))**2);L=[quarto(),na_tv(lambda:tv_jogo(t)),put(sofa_baixo('#4a5a78'),(0,0,3.6),180),q,put(J_(relogio(1.7),ponteiros(g/12,g,1.7)),RELOGIO)]
        eye=mix(mix((1.6,11.6,29.5),(.6,12.0,27.4),sm(u/c1)),(0,13,4.5),z**2);return tela(J_(*L),eye,mix((0,11.6,-6),TVC,z),50,'sala_r',[(0,12.5,-4.5,1.0,.95,.80,14),(-9,12,13,.75,.52,.34,16)],t=t,ext=26,cen=(0,8,2))
    if u<c2:   # dentro da partida: o estranho chega na luz vermelha, larga o presente e vai embora
        x=u-c1;z=sm(x/(c2-c1));y=u-la;px=u-pg;k=rampa(px,-.55,-.05);k2=rampa(px,.10,.50);PP=V(-.3,0,1.7);L=[RUIN,REINO()];apa=rampa(x,.10,.75);anda=rampa(x,.75,1.75);a0,a1=V(-4.9,0,-3.2),V(-3.5,0,-.4);yc=rumo(a0,a1)
        a=mix(a0,a1,anda);gp=walk(x*9,.8,spine=(8,0,0)) if 0<anda<1 else idle(t,spine=(8,0,0),head=(-2,10,0));gp=pm(gp,idle(t,spine=(24,0,0),head=(4,0,0)),max(0,1-abs(y+.05)/.5)) if x>1.6 else gp;gy=mix(mix(yc,64,rampa(x,1.4,1.8)),-118,rampa(y,.55,1.0));an=max(0,y-.8)*4.2
        if an>0: a=a+D3(-118)*an;gp=walk(t*10,.9,spine=(10,0,0))
        g,I_=golpista(gp,tuple(a),gy,t,1.02,hand=(('R',(-.95,4.9,1.95)),('L',(.95,4.9,1.95))) if y<.12 else None,maos='aberta' if y<.12 else 'solta');bx=I_['sp']((0,4.05,2.95));o=V(3.0,0,-.4);yw=rumo(o,PP)
        if y<0: g=J_(g,embrulho(tuple(bx),gy,.80))
        if an<7: L.append(some(g,1-apa,t,'#ff5a3a',2) if apa<1 else g)
        L.append(motes(t,int(50*max(0,1-abs(x-.5)/.7)),a0+V(0,5,0),(3,10,3),6,'#ff4a2a',.09,5,2.6) if abs(x-.5)<.66 else None)
        if y>=0:
            dr=min(1,y/.30)
            if px<.12: L.append(embrulho(tuple(mix(bx,PP,dr)*[1,0,1]+V(0,mix(bx[1],0,dr*dr),0)),mix(64,10,dr),.80,ab=rampa(px,-.25,.12)))
            else: L.append(embrulho(tuple(PP),10,.80,ab=1.))
        ola=rampa(x,1.0,1.25)*(1-rampa(x,2.1,2.4));sc=.92*max(.04,rampa(px,-.16,.10));na_cx=PP+V(0,3.28*sc+.05,0)   # sai da caixa que se abre
        if px>-.16 and k2<.02: L.append(calcola(na_cx,t,sc,yaw=10,chato=.42))
        if k2<.02:
            p=pm(vive('heroi_',t,head=(4,14,0)),agachado(t,1.,head=(6,10,0)),k);HH=(('R',tuple(mix((-1.5,4.4,.6),(-.7,4.2,2.2),k))),('L',tuple(mix(mix((1.5,4.4,.6),(2.6,7.6+.1*math.sin(t*9),.9),ola),(.7,4.2,2.2),k))));f=mixe(expr('curioso'),expr('feliz'),max(ola,rampa(y,.2,.7)));q,W=dk(p,f,tuple(o),yw,t,wind=.4,fala=False,hand=HH,maos='aberta',pulso={'L':((-.25*math.sin(t*9),1,.1),(0,0,1),max(.01,ola))})
        else:   # estende o presente, todo feliz
            w=o+V(-1.7,0,.8);p=pm(agachado(t,1.),idle(t,spine=(-3,0,0),head=(-2,6*math.sin(t*3),5*math.sin(t*4))),k2);yy=mix(yw,-10,k2);up=.18*abs(math.sin(t*6));q,W=dk(p,mixe(expr('feliz',ab=.4),expr('surpreso'),rampa(px,.95,1.05)),tuple(mix(o,w,k2)),yy,t,wind=.5,fala=False,hand=(('R',tuple(mix((-.7,4.2,2.2),(-1.25,5.75+up,1.85),k2))),('L',tuple(mix((.7,4.2,2.2),(1.25,5.75+up,1.85),k2)))),maos='segurar',pulso={'R':((.1,.8,.6),(1,0,0),max(.01,k2)),'L':((-.1,.8,.6),(-1,0,0),max(.01,k2))});cc=(palma(W,'R',.1)[0]+palma(W,'L',.1)[0])/2;per=pisca_(u,(pg+.86,pg+1.08),4.);k3=rampa(px,.13,.42);L.append(calcola(mix(na_cx,cc+V(0,.12,.05),k3),t,.92,yaw=mix(10,yy,k3),laco=10*math.sin(t*7),perigo=per,chato=.42));L.append(brilhinho(cc+V(1.7,1.0,1.4),max(0,1-abs(px-.62)/.22),V(0,6,18),1.3))
        L.append(q);return tela(J_(*L),mix((-1.0,5.8,21.6),(-.2,6.0,19.0),z),mix((-.3,5.3,0),(.1,5.5,0),z),50,'jogo_',[FILL(4,8,10,.5),(a0[0],5,-2,1.8*max(0,1-abs(x-.5)/.7),.3*max(0,1-abs(x-.5)/.7),.15*max(0,1-abs(x-.5)/.7),9)],t=t,ext=14,cen=(0,5,0))
    x=u-c2;y=u-tr;z=sm(x/(D-c2));av=y>=0;su=rampa(y,.10,.32);q,_=jogador_(t,su);g=(x if not av else tr-c2)*420;cor=(1.9,.22,.14) if av else (.95,.9,.78);f=(1.+.22*math.sin(t*14)) if av else 1.
    L=[quarto(),na_tv(lambda:tv_aviso(t,1.) if av else tv_mala(t,max(0,-y))),put(sofa_baixo('#4a5a78'),(0,0,3.6),180),q,put(J_(relogio(1.7),ponteiros(g/12+60,g+(5*math.sin(y*50)*math.exp(-y*9) if av else 0),1.7)),RELOGIO)]
    if su>.02: L.append(put(controle('#8a4a5a'),V(1.9+1.6*min(1,y/.5),max(3.0,7.4+5*y-15*y*y),4.6),0,1.2,eul(200*min(1,y),90,160*min(1,y))))
    eye=mix((0,12.2,28.6),(0,12.4,25.4),z);return tela(J_(*L),eye,(0,11.9,-6),50,'sala_r',[(0,12.8,-3.5,cor[0]*f*(1+1.2*math.exp(-max(0,y)*4)*av),cor[1]*f,cor[2]*f,17 if av else 14),(-9,12,13,.75*(1-.7*av),.52*(1-.7*av),.34*(1-.7*av),16)],t=t,ext=26,cen=(0,8,2),shake=.5*math.exp(-max(0,y)*5)*av)
def tv_mala(t,falta):
    per=pisca_(-falta,[-.9,-.6,-.3],4.);q,W=dk(idle(t),'feliz',(1.6,0,0),200,t,wind=.4,fala=False);return tela(J_(RUIN,put(arvore_reino(),(12,-6,120),0,7.5),q,calcola((-2.4,4.6,-1),t,1.2,yaw=190,perigo=per)),(-1,5.4,-15),(-.4,4.9,0),40,'jogo_',[FILL(2,8,-9,.6),luz_p((-2.4,3,-4),per,8)],t=t,ext=16)
MOON_J=lambda:put(MOON,(0,0,0),180)
REINO=lambda x=-7.5,z=-62,s=3.8:put(arvore_reino(),(x,-3,z),0,s)
@unico
def sala_vazia():
    """galpao de pedra enorme e vazio: parede do fundo em z=-22, lados em x=+-19"""
    m=M();chao(m,-22,22,-24,34,'#6d7280',2.6,4,.10);blocos(m,-22,22,0,30,-22,'#5c6170',3,None,(2.2,2.8),(4,6));c=srgb('#4b505e')
    for s in(-1,1):
        for k in range(8): box(m,(s*20,13,-20+k*7),(1.6,27,6.7),'x',c*don.rng.uniform(.85,1.1));box(m,(s*18.7,13,-23.2+k*7),(1.5,27,1.2),'x',c*1.25)
    for k in range(6): box(m,(0,26.5,-18+k*9),(42,1.4,1.4),'x',srgb('#3a3036'))
    return static(m)
def andando(d,am=1.,**k): return walk(d*.80,am,**k)
def sentado_(t,**a): return {**sitp(t),'bob':-1.55,'spine':(4,0,0),'head':(2,0,0),'thighL':(-88,0,8),'thighR':(-88,0,-8),'shinL':(86,0,0),'shinR':(86,0,0),**a}
GS=36;MOCH=V(-3.1,1.64,.5)   # o giro da cadeira e o lugar da mochila
def s_cantinho(u,D,t):
    e=em_('cantinho');c1=e('você')-.16;pl=e('cantinho')-.10;c2=e('teve')-.16;c3=e('vazio')-.22;c4=e('ninguém')-.02
    if u<c1:   # as folhas correm ate 180
        z=u/c1;dias=[1,7,30,60,90,120,150,180];x=7*rampa(u,.15,e('oitenta')+.22);y=u-e('oitenta')-.22;p=idle(t,spine=(-4,0,0),head=(-13,-4,0));o=V(2.35,0,2.2);q,W=dk(p,mixe(expr('curioso'),expr('triste',ab=.45,olho=1.12),rampa(y,-.2,.1)),tuple(o),-138,t,wind=.15,sem=('sword','cape'),hand=(('R',(-1.0,5.9,1.0)),('L',(1.0,5.9,1.0))),maos='punho')
        L=[sala_vazia(),q,nas_costas(W),calendario_dias((-1.1,17.6,-21.2+13),x,dias,1.40,4+1.2*math.exp(-max(0,y)*5)*math.sin(y*30)*(y>0),alto='CASTIGO'),slab((-.7,12,-9.2),(13,26,1.4),'#525766')]
        return tela(J_(*L),mix((.2,8.4,24.0),(.0,8.6,21.6),z),(.0,9.6,-3),47,'cantinho_',[FILL(-4,13,3,.9,13),FILL(4,9,10,.4)],t=t,cen=(0,8,-2),ext=16,shake=.18*math.exp(-max(0,y)*7)*(y>0))
    if u<c2:   # entra, larga a mochila e senta; a placa desce
        x=u-c1;d=7.2*min(1,x/1.75);an=1-rampa(x,1.55,1.85);tu=rampa(x,1.70,2.10);se=rampa(x,2.05,2.55);y=u-pl;o=V(-7.2+d,0,2.1*(1-se))+D3(GS)*.35*se;p=pm(idle(t),andando(d*1.15,1.),an) if se<=0 else pm(idle(t),sentado_(t,head=(2-26*rampa(y,.15,.45),0,0)),se);yaw=mix(88,GS,tu);f=mixe(expr('triste'),mixe(expr('surpreso'),expr('ironico'),rampa(y,.9,1.3)),rampa(y,.1,.3));sm_=rampa(x,1.75,2.10)
        q,W=dk(p,f,tuple(o),yaw,t,wind=.3*an+.05,sem=('sword','cape') if sm_<1 else ('sword',),hand=(('R',tuple(mix((-1.0,5.9,1.0),(-1.1,4.75,1.95),se))),('L',tuple(mix((1.0,5.9,1.0),(1.1,4.75,1.95),se)))) if x<1.75 or se>0 else None,maos='solta' if se>.3 else 'punho')
        L=[sala_vazia(),put(cadeira('#7a4a3a'),(0,0,0),GS),q];A,b=W['spine'];mp=A@V(0,5.25,-1.72)+b
        if sm_<=0: L.append(nas_costas(W))
        else: L.append(mochila(tuple(mix(mp,MOCH,sm_)+V(0,1.1*math.sin(math.pi*sm_),0)),mix(yaw+180,380,sm_),.92))
        if y>-.02: k=min(1,y/.26);yb=(1-k*k)*13+.9*abs(math.sin(max(0,y-.26)*11))*math.exp(-max(0,y-.26)*5);L+=[put(placa_m('CANTINHO DOS\nTRAPACEIROS',9.4,3.6,'#7a5236','#ffe2a0',1.30,3.4,.35),(0,18.0+yb,-1.5),0,1.,rot('z',3.0*math.sin(y*9)*math.exp(-max(0,y)*2)))]+[confetinho(((-4.1,3.9,-3.3,4.4,3.2)[i]+.4*math.sin(t*2+i),11.4-3.2*(y-.35)-.8*(i%3),1.5+.6*(i%2)),t*.5+i,1.4,('#ff4a36','#ffc24a','#6fb8ea')[i%3],70*i) for i in range(5) if y>.35]
        z=rampa(u,pl-.5,pl+.2);eye=mix(mix((-1.4,6.4,24.5),(-.8,6.0,21.5),sm(x/3)),(-.2,7.2,22.8),z);return tela(J_(*L),eye,mix((-.6,5.6,0),(-.2,8.6,0),z),47,'cantinho_',[FILL(4,10,10,.75),(0,16,3,.55*z,.42*z,.22*z,14)],t=t,cen=(0,6,0),ext=14,shake=.22*math.exp(-max(0,y-.26)*7)*(y>.26))
    if u<c3:   # passa o feno; ele levanta a mao para cumprimentar alguem
        x=u-c2;ac=rampa(x,.75,1.05);z=sm(x/(c3-c2));fx=-9+6.6*x;fy=1.25+1.1*abs(math.sin(x*4.6));p=sentado_(t,head=(-4,mix(-46+58*math.sin(min(1,x/.9)*1.5),14,ac),-4*ac),spine=(4,8*ac,0));q,W=dk(p,mixe(expr('triste'),expr('feliz',ab=.25),ac),tuple(D3(GS)*.35),GS,t,wind=.45,sem=('sword',),hand=(('R',(-1.1,4.75,1.95)),('L',tuple(mix((1.1,4.75,1.95),(2.6+.20*math.sin(t*10),7.6,.9),ac)))),maos={'R':'solta','L':('solta','aberta',ac)},pulso={'L':((.3*math.sin(t*10),1,0),(0,0,1),max(.01,ac))})
        L=[sala_vazia(),put(cadeira('#7a4a3a'),(0,0,0),GS),q,mochila(tuple(MOCH),20,.92),feno((fx,fy,5.4),x*300,1.05),motes(t*3,26,(0,3,3),(22,5,10),4,'#b8a888',.05,.2,.5,1.2)];return tela(J_(*L),mix((.6,6.2,21.6),(1.4,6.2,20.0),z),(.2,5.4,0),47,'cantinho_',[FILL(4,9,10,.8)],t=t,cen=(0,6,0),ext=14)
    if u<c4:   # era um espantalho
        x=u-c3;z=sm(x/(c4-c3));cai=rampa(x,.45,1.0);p=sentado_(t,head=(-2+16*cai,mix(6,-52,cai),0),spine=(4+8*cai,8,0));o=V(-2.2,0,2.8);q,W=dk(p,mixe(expr('feliz'),'vazio' if False else expr('ironico',pal=.45),cai),tuple(o),62,t,wind=.45,sem=('sword',),hand=(('R',(-1.1,4.75,1.95)),('L',tuple(mix((2.6+.20*math.sin(t*10)*(1-cai),7.6,.9),(1.1,4.75,1.95),cai)))),maos={'R':'solta','L':('aberta','solta',cai)},pulso={'L':((0,1,0),(0,0,1),max(.01,1-cai))})
        es=espantalho();L=[sala_vazia(),put(cadeira('#7a4a3a'),(o[0]-.3,0,o[2]-.17),62),q,put(es,(3.6,0,-4.4),-38,1.,rot('y',-38)@rot('z',2.2*math.sin(t*2.6))),motes(t*3,26,(0,3,3),(22,5,10),4,'#b8a888',.05,.2,.5,1.2)];return tela(J_(*L),mix((.6,7.0,23.0),(1.0,6.8,20.2),z),mix((.2,5.8,0),(.7,5.9,-1),z),47,'cantinho_',[FILL(5,10,5,.9),FILL(-6,8,11,.4)],t=t,cen=(0,6,0),ext=15)
    x=u-c4;f=rampa(x,.30,.80);y=x-.80;p=sentado_(t,head=(14,6,0),spine=(12,0,0));q,W=dk(p,'vazio',(2.5,0,.9),-20,t,wind=.2,sem=('sword',),hand=(('R',(-.5,4.2,1.9)),('L',(.5,4.2,1.9))),maos='solta');L=[sala_vazia(),slab((-.7,12,-9.2),(13,26,1.4),'#525766'),calendario_dias((-1.1,17.0,-8.2),.999*f if f<1 else 1.,[180,179],1.40,4,alto='FALTAM'),put(cadeira('#7a4a3a'),(2.62,0,.57),-20),q]
    return tela(J_(*L),mix((.2,8.4,23.4),(.1,8.8,21.6),sm(x/(D-c4))),(.0,9.2,-3),47,'cantinho_',[FILL(-4,13,3,.9,13),FILL(4,9,10,.45)],t=t,cen=(0,8,-2),ext=16)
AJ={}
def _luz_fig(q,k): d=tint(q,'#ffc04a',1);return d[0],d[1]*k+.001,np.full(len(d[2]),1.0+.35*k)
def _acena_aj(s,i):
    """0..1: quanto o aliado i ja levantou a mao, e os tempos da fala"""
    la=_em('ajuda','larga')-.05+.16*i;return rampa(s.u,la+.55,la+.85),la
def _caixa_aj(i,p,A,b,pe):
    """o presente i do chao ate os bracos, levado pela mao"""
    return mix(p,A@V(0,3.55+1.18*i,1.62)+b,pe)+V(0,.30*math.sin(math.pi*pe),-.95*math.sin(math.pi*pe))
def ator_ajuda(s,n,pose,face,lugar=(0,0,0),giro=0,**k):
    if 'hat' in (k.get('sem') or ()):   # o aliado da esquerda
        a,la=_acena_aj(s,0);k.pop('sword',None);r=rampa(s.u,la-.4,la);p=pm(stance(),idle(s.t,head=(-4,-30,0)),r);H=(('L',tuple(mix(mix((1.0,4.9,1.8),(.9,3.4,1.9),max(0,1-abs(s.u-la)/.4)),(1.7+.3*math.sin(s.t*9),8.7,.3),a))),('R',tuple(mix((-1.0,4.9,1.8),(-1.4,4.2,.7),rampa(s.u,la,la+.3)))));sw=() if r>0 else ('x',);k['sem']=('hat','sword')
        return posed(p,'feliz',lugar,giro+mix(0,40,r),hand=H,maos='aberta',**k)[:3]
    ab=rampa(s.u,s.D*.80,s.D*.80+.55);pe=rampa(s.u,s.D*.80+.45,s.D*.80+1.15);AJ['ab']=ab;AJ['pe']=pe
    if ab<=0: AJ['W']=None;return None
    k.pop('sword',None);k['sem']=tuple(k.get('sem') or ())+(('sword',) if ab<.85 else ());yaw=mix(0,168,ab);lugar=tuple(np.array(lugar,float)+V(0,0,-1.7*rampa(s.u,s.D*.80,s.D*.80+.42)));ag=rampa(s.u,s.D*.80+.10,s.D*.80+.42)*(1-rampa(s.u,s.D*.80+.52,s.D*.80+1.12));p=pm(pm(stance(1-ab),idle(s.t,head=(-4+4*math.sin(s.t*5),0,7*math.sin(s.t*3.2)),spine=(-3,0,5*math.sin(s.t*3.2))),ab),agachado(s.t,1.,spine=(60,0,0),head=(-34,0,0)),ag);A,b=mats(p,lugar,yaw)['spine'];w=rampa(s.u,s.D*.80+.18,s.D*.80+.44)*(1-rampa(pe,.80,1.));m_=[A.T@(_caixa_aj(i,V(x*2.15,.05,-3.4),A,b,pe)+V(-x*.30,1.30,0)-b) for i,x in enumerate((-1,1))];H=(('R',tuple(mix(mix((-.6,5.0,1.7),(-.62,4.75,2.02),pe),m_[1],w))),('L',tuple(mix(mix((.6,5.0,1.7),(.62,4.75,2.02),pe),m_[0],w))));r=posed(p,mixe(expr('surpreso'),expr('feliz'),rampa(s.u,s.D*.80+.5,s.D*.80+.8)),lugar,yaw,hand=H,maos='aberta',pulso={'R':((1,.12,.45),(.2,0,-1)),'L':((-1,.12,.45),(-.2,0,-1))},**k);AJ['W']=r[3];return r[:3]
def com_ajuda(s,malha,luzes):
    u,D,t=s.u,s.D,s.t;k=sm((u-D*.18)/(D*.12))*(1-sm((u-D*.80)/(D*.14)));T,C,E=malha;L=[];kk=rampa(k,.3,.85)   # kk: quanto da pessoa de luz ja se formou
    if .3<k and kk<1: fe=(np.abs(E-(1+.35*k))<1e-4)&(T.mean(1)[:,0]<0);qe=some((T[fe],C[fe],E[fe]),1-kk,t,'#ffd98a',3);T,C,E=T[~fe],C[~fe],E[~fe];L+=[qe] if qe is not None else []
    if k>.3:   # o aliado da direita ganha bracos: troca o vulto pronto por uma pessoa de luz
        ce=T.mean(1);fo=(E>.99)&(ce[:,0]>2.3)&(ce[:,0]<6.4)&(np.abs(ce[:,2]+1)<2.2)&(ce[:,1]<10.5)&(np.ptp(T.reshape(len(T),-1)[:,[1,4,7]],axis=1)>.0)&~(E>1.36)
        T,C,E=T[~fo].copy(),C[~fo],E[~fo];ba=(np.abs(E-(1+.35*k))<1e-4)&(T.mean(1)[:,0]>2.3);c0=V(4.3,0,-1);T[ba]=(T[ba]-c0)*V(kk,1,kk)+c0;a,la=_acena_aj(s,1);r=rampa(u,la-.4,la);ab=max(0,1-abs(u-la)/.4);q,I_=sem_rosto('heroi_',pm(vive('heroi_',t,spine=(4,0,0)),idle(t,spine=(16*ab,0,0),head=(-4,30,0)),r),'neutro',(4.3,.06*math.sin(t*3),-1),mix(0,-40,r),t,.96,hand=(('R',tuple(mix(mix((-1.0,4.9,1.8),(-.9,3.4,1.9),ab),(-1.7+.3*math.sin(t*9),8.7,.3),a))),('L',tuple(mix((1.0,4.9,1.8),(1.4,4.2,.7),rampa(u,la,la+.3))))),maos='aberta');q=some(_luz_fig(q,k),1-kk,t,'#ffd98a',4);L+=[q] if q is not None else []
    for i,s_ in enumerate((-1,1)):   # os presentes: caem perto dele e, no fim, vao para os bracos
        a,la=_acena_aj(s,i);y=u-la
        if y<-.35: continue
        P0,P1=V(s_*3.4,3.6,-2.6),V(s_*2.15,.05,-3.4);d=min(1,max(0,y)/.28);p=mix(P0,P1,d)*[1,0,1]+V(0,mix(P0[1],P1[1],d*d)+.35*abs(math.sin(max(0,y-.28)*12))*math.exp(-max(0,y-.28)*7)*(y>.28),0);sz=.62*rampa(y,-.35,-.05);W=AJ.get('W');g=s_*14
        if W is not None and AJ['pe']>0: A,b=W['spine'];p=_caixa_aj(i,p,A,b,AJ['pe']);g=mix(g,168+(8 if i else -6),AJ['pe']);sz=mix(sz,.56,AJ['pe'])
        L.append(embrulho(tuple(p),g,max(.02,sz),cor=('#c68a3c','#4f7a86')[i],fita=('#a81e2a','#f0dcae')[i]))
        if y>0: luzes=list(luzes)+[(p[0],p[1]+2.5,p[2]-1.5,.9*math.exp(-y*.8)+.25,.65*math.exp(-y*.8)+.18,.25*math.exp(-y*.8)+.08,5)]
    if AJ.get('ab',0)>.3: luzes=list(luzes)+[(0,9,-8,.75*AJ['ab'],.62*AJ['ab'],.46*AJ['ab'],13)]
    return join((T,C,E),*L),luzes
@unico
def beco():
    """beco de casas: paredes em x=+-8, fundo em z=-20"""
    m=M();chao(m,-9,9,-22,26,'#5a5766',2.1,7,.14);L=[]
    for s in(-1,1):
        for k in range(4): a,b=casa(10,(17,21,15,19)[(k+(s>0)*2)%4],k*3+(5 if s>0 else 0),0,('#565161','#5f5566','#2a2028','#322a3a'),.35);L.append(put(join(a,lum(b,1.2)) if len(b[2]) else a,(s*10,0,-17+k*10.4),-90*s))
    a,b=casa(20,19,4,0,('#4b4757','#574f60','#2a2028','#322a3a'),.4);L.append(put(join(a,lum(b,1.1)),(0,0,-20)))
    for x,z,s in((-6.4,-5.5,1.5),(-5.2,-8.2,1.2),(6.2,-9,1.5)): barril(m,(x,0,z),s)
    caixote(m,(6.0,0,-4.6),2.6,14);caixote(m,(5.4,2.6,-4.8),1.9,-10);caixote(m,(-6.3,0,-12),2.8,8);return join(static(m),*L)
LAMP=V(-5.9,12.2,-3.5)
@unico
def _lampiao_b(): m=M();box(m,(LAMP[0]-1.1,LAMP[1]+1.4,LAMP[2]),(2.4,.2,.2),'x',srgb('#2a262e'));box(m,LAMP+V(0,.85,0),(1.3,.22,1.3),'x',srgb('#2a262e'));l=M();lathe(l,[(-.7,.42),(.6,.58)],'x',srgb('#ffc070'),LAMP,seg=6);return join(static(m),lum(static(l),2.))
def luz_beco(t,k=1.): f=k*(1+.05*math.sin(t*13)+.04*math.sin(t*29));return [(LAMP[0]+.8,LAMP[1]-.8,LAMP[2]+1.5,1.5*f,.92*f,.42*f,13),(3,9,13,.42,.44,.62,15)]
def ponta_pe(d,am=1.,**k):
    """andar na ponta dos pes, joelho alto, bracos encolhidos"""
    a,b=math.sin(d),math.sin(d+math.pi);q=dict(bob=.10+.22*abs(math.cos(d)),spine=(12,-6*a,0),head=(-8,6*math.sin(d*.5),0),thighL=(-20-34*a,0,4),thighR=(-20-34*b,0,-4),shinL=(22+44*max(0,a),0,0),shinR=(22+44*max(0,b),0,0),footL=(28,0,0),footR=(28,0,0),armL=(-24,0,22),armR=(-24,0,-22),foreL=(-88,0,0),foreR=(-88,0,0));q.update(k);return q
def cracha_em(I_,t,s=1.,frente=1.55,y=5.35,x=0.,giro=0.):
    R=I_['W']['spine'][0];p=I_['sp']((x,y,frente));a,b=I_['sp']((-.45,6.5,.95)),I_['sp']((.45,6.5,.95));top=p+R@V(0,.68*s,0);m=M()
    for c in(a,b): d=top-c;box(m,(top+c)/2,(.10,np.linalg.norm(d),.06),'x',srgb('#c8a24a'),align(V(0,1,0),d))
    return J_(static(m),put(cracha(),p,0,s,R@rot('z',giro)))
def s_vendedor(u,D,t):
    e=em_('vendedor');ar=e('armadilha')-.18;c1=e('um')-.16;la=e('largar')+.12;c2=e('apelido')-.38;ve=e('vendedor')-.06;c3=e('super')-.14;L=[beco(),_lampiao_b()];bl=luz_beco(t)
    if u<c1:   # abre o casaco
        ab=livre(max(0,u-ar)/.24);z=sm(u/c1);p=idle(t,spine=(3-5*ab,0,0),head=(4-8*ab,0,0));H=(('R',tuple(mix((-.35,5.5,1.35),(-3.0,6.0,.95),ab))),('L',tuple(mix((.35,5.2,1.35),(3.0,6.0,.95),ab))));g,I_=golpista(p,(0,0,0),0,t,1.05,hand=H,maos='punho');L.append(g)
        if ab>.12: c,F=casaco_aberto(I_,t,3,ab);L.append(c);bl=bl+F+[(0,5,6,1.1*ab,.12*ab,.08*ab,11)]
        k=max(0,1-abs(u-ar-.22)/.2);return tela(J_(*L),mix((.6,5.0,20.5),(.1,5.6,17.6),z),mix((0,5.6,0),(0,5.7,0),z),46,'beco_',bl,t=t,cen=(0,6,0),ext=14,shake=.12*k)
    if u<c2:   # invade, larga a roupa e sai assobiando na ponta dos pes; o Donecker ve tudo de tras dos caixotes
        x=u-c1;y=u-la;a0,a1=V(-3.6,0,-6.5),V(-.6,0,1.0);apa=rampa(x,.05,.5);an=rampa(x,.55,1.85);sai=max(0,y-.75);yc=rumo(a0,a1);o=mix(a0,a1,an);gp=pm(idle(t,spine=(8,0,0),head=(0,20*math.sin(t*2.6),0)),ponta_pe(x*9),rampa(x,.5,.6)*(1-rampa(x,1.65,1.9)));yaw=mix(yc,20,rampa(x,1.7,2.0))
        if sai>0: yaw=mix(20,-62,rampa(sai,0,.25));o=a1+D3(-62)*max(0,sai-.12)*4.6;gp=pm(gp,ponta_pe(t*8.5),rampa(sai,0,.22))
        es=rampa(y,-.55,-.15)*(1-rampa(y,.25,.6));gp=pm(gp,idle(t,spine=(10,0,0),head=(6,0,0)),es);g,I_=golpista(gp,tuple(o),yaw,t,1.0,hand=((('R',tuple(mix(mix(mix((-1.0,5.4,1.6),(.35,6.2,1.25),rampa(y,-.85,-.58)),(-1.5,5.9,2.0),rampa(y,-.50,-.18)),(-1.6,4.05,.55),rampa(y,.28,.62)))),) if -.85<y<.80 else ())+(('L',(1.6,4.05,.5+.35*math.sin(t*9)*(1-es))),),maos={'R':'pinca','L':'solta'});L.append(some(g,1-apa,t,'#ff4a2a',2) if apa<1 else g);hd=I_['mao']['R']
        if y>-.54:   # sai de dentro do casaco, crescendo com a mao
            h0=hd;k=min(1,max(0,y)/.34);q=calcola(h0+V(0,.1,.1),t,.62*max(.06,rampa(y,-.54,-.24)),yaw=10,chato=.6,perigo=.35) if y<0 else calcola(mix(h0+V(0,.1,.1),(-1.0,.1+2.06*(1-.10*math.exp(-(y-.34)*6)*(y>.34)),3.1),k),t,.62,yaw=10,chato=mix(.6,.8,k),laco=20*math.sin(y*20)*math.exp(-y*3),perigo=.25+.6*pisca_(u,[la+.36+.5*i for i in range(4)],4.));L.append(q);bl=bl+[luz_p((-1.0,2,4),.8*pisca_(u,[la+.36+.5*i for i in range(4)],4.),6)]
        if sai>.05: L.append(notas(o+V(-.4,8.4,1.2),sai,4,'#ffe2a0',.9,(.5,.9,.2)))
        vi=rampa(y,.3,.6);p=agachado(t,1.,spine=(14,0,0),head=(0,-24+10*vi,-10));q,W=dk(p,mixe(expr('curioso'),expr('bravo'),vi),(3.9,0,-1.6),-30,t,wind=.1,fala=True,hand=(('R',(-1.0,5.0,1.8)),('L',(1.15,5.1,1.8))),maos='solta');L.append(q);z=sm(x/(c2-c1))
        L.append(motes(t,int(40*max(0,1-abs(x-.3)/.5)),a0+V(0,5,0),(3,10,3),6,'#ff4a2a',.09,5,2.6) if abs(x-.3)<.48 else None);return tela(J_(*L),mix((-.6,6.6,21.5),(.2,5.8,18.6),z),mix((-.1,4.9,0),(.2,4.7,0),z),47,'beco_',bl+[FILL(5,8,8,.5,12)],t=t,cen=(0,5,0),ext=14)
    if u<c3:   # o cracha
        x=u-c2;y=u-ve;z=rampa(y,-.10,.08);mo=rampa(y,-.42,-.18);g,I_=golpista(idle(t,spine=(-2,4,0),head=(-2,-6,0)),(-1.5,0,0),14,t,1.05,hand=(('R',tuple(mix((-.10,5.2,2.05),(-1.9,4.2,.9),mo))),('L',(1.5,4.0,.5))),maos={'R':('aberta','solta',mo),'L':'solta'},pulso={'R':((1,.35,.1),(0,0,-1),max(.01,1-mo))});L+=[g,cracha_em(I_,t,1.28,1.50,5.05,0,4*math.sin(t*4)*math.exp(-max(0,y)*1.5))]
        o=V(3.0,0,.6);in_=rampa(x,.3,.9);p=idle(t,spine=(16*in_,0,0),head=(2+6*in_,0,-9*in_));q,W=dk(p,mixe(expr('curioso',pal=.05),expr('surpreso'),rampa(y,.1,.3)),tuple(o),-70,t,wind=.1,hand=(('R',(-.9,4.5,1.5)),('L',(1.35,4.4,.9))),maos='solta');L.append(q);cp=I_['sp']((0,5.0,1.6));e1,a1_=mix((.6,6.6,18.0),(.5,6.4,16.6),sm(x/2)),V(.5,5.8,0);e2=cp+D3(14)*(6.7-.45*max(0,y))+V(0,.25,0)
        return tela(J_(*L),mix(e1,e2,z),mix(a1_,cp+V(0,-.35,0),z),46,'beco_',bl+[FILL(3,8,10,.55),FILL(*(cp+D3(14)*4+V(1,2,0)),.45*z,8)],t=t,cen=(0,5,0),ext=13,shake=.10*max(0,1-abs(y-.05)/.2))
    x=u-c3;q,W=dk(idle(t,spine=(0,0,0),head=(2,0,0)),expr('ironico',pal=.50,tor=.2,sorr=-.1),(1.1,0,2.2),-2,t,wind=.1,hand=(('R',(.55,5.0,1.45)),('L',(-.55,5.3,1.30))),maos='punho');d=x*3.6;o=V(3.4-d,0,-5.0);g,I_=golpista(ponta_pe(t*8.5),tuple(o),-90,t,1.0);L+=[q,g,notas(o+V(-1.2,8.6,.6),x+.3,4,'#ffe2a0',.9,(-.5,.9,.2)),calcola(I_['sp']((.9,3.6,-.5)),t,.42,yaw=-60,chato=.5,perigo=.5+.4*math.sin(t*8))]
    return tela(J_(*L),mix((-.1,7.4,16.2),(.3,7.6,13.6),sm(x/(D-c3))),(.35,6.9,0),46,'beco_',bl+[FILL(3,9,10,.75)],t=t,cen=(0,5,0),ext=13)
CLIMAS2=dict(cantinho_=dict(sun=(.25,.85,.45),sunc=(.62,.66,.80,.85),amb=((.075,.08,.105),(.145,.16,.21)),fog=((.115,.13,.175),.0085,(.05,.06,.09),.9),expo=1.30,bloom=.45),beco_=dict(sun=(-.35,.75,.45),sunc=(.42,.50,.82,.85),amb=((.06,.055,.085),(.12,.125,.20)),fog=((.075,.075,.125),.012,(.03,.032,.065),.9),expo=1.34,bloom=.55),linha_=dict(sun=(-.42,.62,.60),sunc=(1.20,1.0,.72,.95),amb=((.12,.105,.10),(.22,.23,.27)),fog=((.66,.55,.42),.0062,(.30,.36,.44),.9),expo=1.10,bloom=.42));G.update(CLIMAS2)
CLIMAS3=dict(campo_=dict(sun=(.48,.66,.58),sunc=(1.22,1.08,.80,.9),amb=((.13,.13,.12),(.27,.31,.36)),fog=((.70,.68,.56),.0042,(.36,.50,.62),.9),expo=1.04,bloom=.35),balcao_=dict(sun=(.35,.8,.55),sunc=(.66,.58,.52,.8),amb=((.085,.075,.085),(.16,.15,.19)),fog=((.12,.10,.12),.006,(.06,.05,.075),.9),expo=1.28,bloom=.45),lab_=dict(sun=(-.3,.85,.5),sunc=(.52,.60,.62,.8),amb=((.07,.085,.09),(.14,.17,.19)),fog=((.07,.10,.11),.010,(.03,.05,.06),.9),expo=1.32,bloom=.55),basti_=dict(sun=(-.4,.75,.6),sunc=(.80,.62,.44,.85),amb=((.07,.055,.065),(.14,.12,.17)),fog=((.07,.05,.07),.010,(.03,.022,.04),.9),expo=1.32,bloom=.5));G.update(CLIMAS3)
EC=2.3
@unico
def linha_tempo():
    """estrada ao longo de x, com tres castelos de brinquedo em x=-17, 0 e 17 (z=-7)"""
    m=M();r=np.random.default_rng(7);c=srgb('#a5865e')
    for k in range(60):
        x=-60+k*2
        for s in(-1,1): w=lambda q:3.1+.4*math.sin(q*1.1+s);m.quad(V(x,.06,0),V(x,.05,s*w(x)),V(x+2,.05,s*w(x+2)),V(x+2,.06,0),c*r.uniform(.88,1.08),'x') if s>0 else m.quad(V(x+2,.06,0),V(x+2,.05,s*w(x+2)),V(x,.05,s*w(x)),V(x,.06,0),c*r.uniform(.88,1.08),'x')
    for i in range(46): x=r.uniform(-42,42);z=r.choice([-1,1])*r.uniform(3.6,5.6);rock(m,(x,0,z),r.uniform(.15,.5),'#8a8172')
    L=[static(ground('#7f8048',150,60,9,.16,60)),static(m),horizonte(0,'#7a7466',250.)]
    for x in(-17,0,17):
        m=M();box(m,(0,1.05,.42),(1.12,2.1,.16),'x',srgb('#4a2f22'));box(m,(0,2.16,.44),(1.34,.22,.22),'x',srgb('#7a5236'));[box(m,(s*.62,1.05,.44),(.16,2.1,.22),'x',srgb('#7a5236')) for s in(-1,1)];L+=[put(castelo((0,0,0),0),(x,0,-7),0,EC),put(static(m),(x,0,-7),0,EC)]
    m=M();[arvore(m,(x,0,z),q,'#6f7f38',i) for i,(x,z,q) in enumerate(((-26,-13,1.5),(-8.6,-13,1.3),(8.4,-12,1.4),(26,-14,1.6),(-34,-9,1.2),(36,-10,1.3)))];return join(*L,static(m))
def marco(txt,x): return put(J_(*[slab((s*4.35,7.4,0),(.5,14.8,.5),'#6a4630') for s in(-1,1)],slab((0,13.6,.1),(9.6,2.5,.4),'#8a5a38'),slab((0,14.95,.1),(10.2,.3,.7),'#5a3a28'),lum(put(_texto(txt,8.7,1.75,'#ffe9b8'),(0,13.6,.34)),.35)),(x,0,-3.9),0,1.)   # portico com o nome da epoca
def s_golpe(u,D,t):
    e=em_('golpe-velho');v0=e('já')-.05;v1=e('dark')-.02;c1=e('um')-.12;c2=e('herói')-.30;L=[]
    if u<c1:
        k=sm((u-v0)/(v1-v0));L=[linha_tempo(),marco('ELDEN RING',16.7),marco('DARK SOULS 2',-16.6)];cx=mix(16.4,-16.2,k);P=lambda x,z,g,s,i,y=0.:embrulho((x,y,z),g,s,cor=('#c68a3c','#4f7a86','#8a3a5a')[i%3],fita=('#a81e2a','#e6d8b8','#e0b04a')[i%3])
        if u<v1:   # hoje: o carrinho de entregas
            gx=13.2+3.6*u;g,I_=golpista(walk(u*9,1.,spine=(12,0,0)),(gx,0,.3),90,t,1.,hand=(('R',(-1.0,4.1,1.75)),('L',(1.0,4.1,1.75))),maos='punho');L+=[g,carrinho((gx+4.35,0,.3),90,gx*55,7,.86)]
            for i in range(3): L.append(P(15.3+1.9*i,-4.3+.3*(i%2),(12,-9,20)[i],.62,i))
            for i in range(2):
                y=(u-.12-.55*i)/.5
                if 0<y<1: L.append(P(mix(gx+4,16.6+1.4*i,y),mix(.3,-3.4,y),200*y,.56,i+1,3.4+4.5*y-7.9*y*y))
        gx=-3.2+3.1*(u-1.4);y=(u-2.0)/.45;g,I_=golpista(walk(t*8,.9,spine=(-4,0,0)),(gx,0,-.4),90,t,1.,hand=(('R',(-1.5,5.6,1.0) if y<0 else (-2.1,6.2,.5)),),maos='aberta');L.append(g)
        if v0<u<v1+.3: L.append(P(mix(I_['mao']['R'][0],.6,max(0,min(1,y))),mix(I_['mao']['R'][2],-4.0,max(0,min(1,y))),160*max(0,min(1,y)),.62,0,max(0,mix(I_['mao']['R'][1]+.1,0,max(0,min(1,y)))+3*max(0,y)*(1-min(1,y)))))
        x=u-v1+.5;an=min(1,max(0,x)/.75);o=V(-19.4+3.0*an,0,-2.1);d=u-(v1+.42);ab=rampa(d,-.12,.1)*(1-rampa(d,.35,.6));gp=ponta_pe(x*9) if an<1 else pm(idle(t,spine=(8,0,0),head=(0,46*math.sin(max(0,d-.4)*5.2),0)),idle(t,spine=(34,0,0)),ab);g,I_=golpista(gp,tuple(o),mix(90,100,an),t,1.,hand=(('R',(-.75,4.3,1.75)),('L',(.75,4.3,1.75))) if d<.18 else None,maos='aberta' if d<.18 else 'solta');b=I_['sp']((0,3.55,2.2));L.append(g);kd=min(1,max(0,d-.18)/.2);L.append(P(*(mix(b,V(-14.9,0,-3.4),kd)[[0,2]]),90*(1-kd),.62,0,mix(b[1],0,kd**2)))
        z=rampa(u,v1,c1);return tela(J_(*L),V(cx,mix(7.6,7.0,z),mix(19.4,18.2,z)),V(cx+mix(0,-.2,z),mix(7.6,7.2,z),-2),mix(50,49,z),'linha_',[FILL(cx+4,9,8,.35)],t=t,cen=(cx,5,-2),ext=16)
    if u<c2:   # o discurso do heroi mascarado, para uma plateia vazia
        x=u-c1;ne=e('necessário');ob=e('obrigar');z=sm((u-ob+.55)/1.5);O=V(0,2.6,-9);pt=rampa(u,ne-.15,ne+.1)*(1-rampa(u,ob-.1,ob+.2));ap=rampa(u,ob,ob+.3);g=math.sin(t*5.2)
        HR=mix(mix((-2.55,6.5+.3*g,1.0),(-2.05,8.45,.7),pt),(-2.3,6.6+.35*g,1.2),ap);HL=mix(mix((.35,5.6,1.35),(.35,5.6,1.35),pt),(2.2,6.3-.35*g,1.3),ap);q,I_=sem_rosto('heroi_',vive('heroi_',t,spine=(-5,6*math.sin(t*1.7),0),head=(-7,8*math.sin(t*2.1),0)),'neutro',tuple(O),0,t,1.08,hand=(('R',tuple(HR)),('L',tuple(HL))),maos={'R':('aberta','apontar',pt),'L':'aberta'},pulso={'R':((0,1,.1),(0,0,1),max(.01,pt))})
        m=M();caixote(m,(0,0,-9),2.6,8);L=[linha_tempo_b(),static(m),q,mascara_heroi(I_),capa_de(I_,t,1.5)];DO=V(1.75,0,3.0)
        for r in range(3):
            for i in range(5):
                p=V(-7+3.5*i+(0 if r!=1 else 0),0,-1.4+4.4*r)
                if r==1 and i==3: p=p*[0,1,0]+V(DO[0]+1.75,0,DO[2])
                L.append(put(cadeira('#7a4a3a'),p,180))
        qd,W=dk(sentado_(t,head=(-10,0,3*math.sin(t*2))),None,(3.5,0,2.65),180,t,wind=.4,fala=False,sem=('sword',),hand=(('R',(-1.1,4.75,1.95)),('L',(1.1,4.75,1.95))),maos='solta');L.append(qd)
        return tela(J_(*L),mix((-1.0,8.2,6.6),(.9,10.8,20.5),z),mix((0,9.3,-9),(.7,6.6,-4),z),48,'linha_',[FILL(5,12,2,.55),(0,14,-14,.5,.42,.25,12)],t=t,cen=(0,6,-3),ext=17)
    x=u-c2;k=livre((x-.02)/.42);p=sentado_(t,spine=(-3,0,0),head=(-3,-5,4));HR=mix((-2.5,4.2,1.2),(-2.45,8.25+.10*math.sin(t*6),.75),k);yaw=-8;q,W=dk(p,expr('ironico',pal=.42,tor=.25,altR=.2),tuple(D3(yaw)*.35),yaw,t,wind=.35,sem=('sword',),hand=(('R',tuple(HR)),('L',(1.1,4.8,1.95))),maos={'R':'punho','L':'solta'},pulso={'R':cabo('R',(.24,1,0),(.2,0,1))});c,_=palma(W,'R',.17,.12,0);L=[linha_tempo_b(),put(cadeira('#7a4a3a'),(0,0,0),yaw),q,put(plaquinha('NÃO COLOU',6.6,2.5),c+rot('z',mix(66,-15,k))@V(0,.95,0),0,.92,rot('z',mix(66,-15,k)+3*math.sin(t*6)*k))]
    for r in range(3):
        for i in range(5):
            if r or i!=2: L.append(put(cadeira('#7a4a3a'),(-7+3.5*i,0,-4.6*r),yaw*0))
    return tela(J_(*L),mix((.2,8.6,20.4),(.0,8.4,18.8),sm(x/(D-c2))),(-.35,7.3,0),47,'linha_',[FILL(4,9,10,.55)],t=t,cen=(0,5,0),ext=15)
@unico
def linha_tempo_b():
    """o fim da estrada: so o ultimo castelo, ao fundo"""
    m=M();[arvore(m,(x,0,z),q,'#6f7f38',i) for i,(x,z,q) in enumerate(((-12,-16,1.5),(12.5,-18,1.7),(-20,-6,1.4),(20,-9,1.5)))];return join(static(ground('#7f8048',150,60,9,.16,60)),static(m),horizonte(0,'#7a7466',250.),put(castelo((0,0,0),0),(0,0,-24),0,3.2))
@unico
def _monte_terra(): m=M();c=srgb('#6d4c34');lathe(m,[(0,2.1),(.45,1.75),(.85,1.0),(1.05,.05)],'x',c,seg=10);r=np.random.default_rng(3);[rock(m,(1.9*math.sin(a),.05,1.7*math.cos(a)),r.uniform(.14,.3),'#5d4230') for a in r.uniform(0,6.28,16)];return static(m)
def cai_no_chapeu(W,x,t,alto=9.,dur=.34,**k):
    """x: segundos ate pousar (negativo) e depois"""
    if x<-dur: return None
    y=min(1,(x+dur)/dur);q=math.exp(-max(0,x)*9)*(x>0);return no_topo(W,t=t,s=.82,sobe=alto*(1-y)**1.0*(1+.0*y)+.02,laco=20*math.sin(x*22)*math.exp(-max(0,x)*4)*(x>0),infla=.18*q,vento=.10+.25*(x<0),**k)
def s_volta(u,D,t):
    e=em_('volta-sempre');c1=e('uns')-.08;c2=e('outro')-.10;c3=e('continuou')-.14;L=[campo(),put(arvore_reino(),(-10,-3,-75),0,4.6)]
    if u<c1:   # no poco
        po=1.00;x=u-po;q_=math.exp(-max(0,x)*7)*(x>0);j=rampa(u,.0,.16);lim=rampa(u,.42,.55)*(1-rampa(u,.80,.9));o=V(2.35,0,.9);p=idle(t,spine=(12*(1-rampa(u,.35,.5))+8*q_,0,0),head=(6-10*rampa(x,-.12,.05)+12*q_,16*(1-lim),0));cl=.45*math.sin(t*34);HR=mix(mix((-.7,5.6,2.3),(-1.4,5.2,1.6),rampa(u,.25,.42)),(-.16,5.0+cl,1.7),lim);HL=mix(mix((.7,5.6,2.3),(1.4,5.2,1.6),rampa(u,.25,.42)),(.16,5.0-cl,1.7),lim);q,W=dk(p,mixe(expr('feliz',ab=.2),expr('surpreso',oy=.12),rampa(x,-.02,.08)),tuple(o),mix(-62,-24,rampa(u,.35,.6)),t,wind=.4,hand=(('R',tuple(HR)),('L',tuple(HL))),maos='aberta')
        k=min(1,(u+.10)/.42);cp=mix(V(.2,6.2,1.6),V(-3.0,3.4,-.6),k)+V(0,2.6*k*(1-k)*2,0)-V(0,max(0,u-.32)*18,0);L+=[put(poco_pedra(),(-3.0,0,-.6),20,.84),q,calcola(cp,t,.80,R=rot('z',-150*k)@rot('y',20),pv=(0,-1.6,0)) if cp[1]>1.2 else None,burst((-3.0,2.0,-.6),u-.46,46,'#8fd0ff',4,8,.13,.55) if u>.46 else None,cai_no_chapeu(W,x,t)]
        return tela(J_(*L),mix((.4,6.8,21.5),(.1,6.8,20.4),u/c1),(-.35,6.3,0),48,'campo_',[FILL(4,9,10,.35)],t=t,cen=(0,5,0),ext=14,shake=.10*q_)
    if u<c2:   # enterrada
        x0=u-c1;po=1.06;x=x0-po;q_=math.exp(-max(0,x)*7)*(x>0);b=abs(math.sin(x0*11))*(1-rampa(x0,.55,.68));o=V(1.7,0,.2);yaw=-52;p=idle(t,spine=(12-6*rampa(x0,.55,.75)+8*q_,0,0),head=(8-8*rampa(x0,.55,.75)-8*rampa(x,-.1,.05)+12*q_,14+16*rampa(x0,.6,.8),0));ax=V(.40,1,.10);ax/=np.linalg.norm(ax);g=V(-1.0,5.55+.75*b,1.75);pu=cabo('R',rot('y',-yaw)@ax,(0,-.3,1));HR,pr=toca(p,g,tuple(o),yaw,'R',*pu,'punho','palma',.17);pl=cabo('L',rot('y',-yaw)@ax,(0,-.3,1));HL,pl=toca(p,g+ax*.95,tuple(o),yaw,'L',*pl,'punho','palma',.17)
        q,W=dk(p,mixe(expr('feliz',ab=.15),expr('ironico',oy=.12,pal=.3),rampa(x,-.02,.08)),tuple(o),yaw,t,wind=.4,hand=(HR,HL),maos='punho',pulso={'R':pr,'L':pl});c,_=palma(W,'R',.17,.12,0);L+=[put(_monte_terra(),(-2.6,0,1.6),0,V(1,.90+.10*b,1)[1]),q,put(pa(),c,s=.92,R=align(V(0,1,0),ax)@rot('y',35)),poeirao(V(-2.6,.6,1.8),(x0*3.5)%1.0,12,3,.22,.5,'#8a6a4c',.5) if x0<.62 else None,cai_no_chapeu(W,x,t)]
        return tela(J_(*L),mix((-.6,6.8,20.6),(-.3,6.8,19.6),x0/(c2-c1)),(-.35,6.0,0),48,'campo_',[FILL(4,9,10,.35)],t=t,cen=(0,5,0),ext=14,shake=.10*q_)
    if u<c3:   # no foguete
        x0=u-c2;po=.94;x=x0-po;q_=math.exp(-max(0,x)*7)*(x>0);y=max(0,x0-.10);h=60*y*y+2*y;o=V(2.2,0,.4);ol=rampa(x0,.1,.35);p=idle(t,spine=(-6*ol+8*q_,0,0),head=(-16*ol+18*rampa(x,-.1,.0)+12*q_,-6,0));q,W=dk(p,mixe(expr('feliz',ab=.4,oy=.10),expr('bravo',oy=.10),rampa(x,-.02,.08)),tuple(o),mix(-40,-18,ol),t,wind=.4+.8*max(0,1-abs(x0-.3)/.3),hand=(('R',tuple(mix((-1.6,4.6,1.2),(-2.1,8.3,.4),ol*(1-rampa(x,-.05,.12))))),('L',tuple(mix((1.6,4.6,1.2),(2.1,8.3,.4),ol*(1-rampa(x,-.05,.12)))))),maos='aberta');F=V(-2.6,.55+h,.2);R=rot('z',2*math.sin(x0*30))
        L+=[q,J_(foguete(F,t,1.,1.12,R),calcola(F+V(0,4.3,1.15),t,.62,chato=.42,vento=.2+.3*ol),*[put(slab((0,0,0),(2.1,.14,2.1),'#c9a56a'),F+V(0,yy,.05),R=R) for yy in(3.9,)]) if h<24 else None,poeirao(V(-2.6,.1,.2),x0-.05,110,4,.50,1.2,'#d8d2c6',.42),cai_no_chapeu(W,x,t,perigo=.0)];return tela(J_(*L),mix((-.4,6.6,21.5),(-.2,7.0,20.6),x0/(c3-c2)),(-.2,6.9,0),48,'campo_',[FILL(4,9,10,.35),(F[0],F[1]-1.5,2,1.6*(h<20),.9*(h<20),.35*(h<20),9)],t=t,cen=(0,5,0),ext=14,shake=.22*math.exp(-max(0,x0-.1)*4)*(x0>.1)+.10*q_)
    x0=u-c3;po=1.12;x=x0-po;y=min(1,max(0,x0-.06)/(po-.06));q_=math.exp(-max(0,x)*7)*(x>0);per=.0 if x<.3 else .85*pisca_(u,[c3+po+.34+.42*i for i in range(3)],4.);al=9.5*(1-y);p=idle(t*.3,spine=(0,0,0),head=(2+9*q_,0,0));q,W=dk(p,expr('ironico',pal=.52 if x<0 else .66,tor=.12,sorr=-.5,oy=.0),(0,0,0),0,t,wind=.4,hand=(('R',(.55,5.0,1.45)),('L',(-.55,5.3,1.30))),maos='punho')
    b=14*math.sin(x0*5.5)*(1-y);c=no_topo(W,t=t,s=.86,sobe=al+.02,infla=.16*q_,perigo=per,laco=18*math.sin(x*20)*math.exp(-max(0,x)*4)*(x>0),vento=.10+.25*(1-y));c=(c[0]+V(.12*b*(1-y*.4),0,0),c[1],c[2]);L+=[q,c,fumaca([W['head'][0]@V(0,10.6,0)+W['head'][1]+V(0,al,0)],t,8,.16,3,.7) if False else None]
    return tela(J_(*L),mix((.2,8.2,19.0),(0,8.4,15.6),sm(x0/(D-c3))),mix((0,7.9,0),(0,8.5,0),sm(x0/(D-c3))),47,'campo_',[FILL(4,9,10,.4),luz_p((0,12,3),per,7)],t=t,cen=(0,6,0),ext=14,shake=.10*q_)
BT=4.2   # altura do tampo
@unico
def sala_balcao():
    """sala de atendimento: balcao ao longo de x em z=0, parede do fundo em z=-22"""
    m=M();chao(m,-24,24,-24,24,'#8a7466',2.4,5,.12);blocos(m,-24,24,0,26,-22,'#6f6270',5,None,(2.4,3.),(4,6));c=srgb('#7a4e36');box(m,(0,2.0,0),(15,4,2.5),'x',c);box(m,(0,BT-.15,0),(15.6,.32,3.6),'x',c*1.35)
    for i in range(6): box(m,(-6.2+2.48*i,2.0,1.28),(1.9,2.9,.12),'x',c*.78);box(m,(-6.2+2.48*i,2.0,-1.28),(1.9,2.9,.12),'x',c*.78)
    for s in(-1,1): blocos_l(m,s)
    return static(m)
def blocos_l(m,s):
    for k in range(6): box(m,(s*20,13,-20+7*k),(1.2,26,6.8),'x',srgb('#655a68')*(1+.05*(k%2)))
KC,KE=V(1.3,0,-14.5),2.7
def _castelao(t,cai_=-1.,sobe_=0.):
    """o castelo de 220 horas com a placa e um bloquinho solto. cai_: segundos desde que ele escorregou"""
    h0=7.42;b=V(1.68,h0,.2)   # em cima da ameia da direita
    if cai_>=0: g=cai_;tq=math.sqrt((h0-.55)/13);r=max(0,g-tq);b=V(1.68-1.5*min(g,1.5),h0-13*g*g if g<tq else .55+1.7*abs(math.sin(r*7))*math.exp(-r*4),.2+3.6*min(g,1.5))
    return J_(put(castelo((0,0,0),t),KC,0,KE),put(slab((0,0,0),(1.15,1.05,1.15),'#c2553f'),KC+b,R=eul(260*max(0,min(cai_,1.25)),30,190*max(0,min(cai_,1.25))) if cai_>=0 else rot('y',12)),put(placa_m('220 HORAS',9.4,2.9,'#7a4e2e','#ffe2a0',2.0,1.6,.45),KC+V(0,17.0+sobe_,2.6)))
def s_balcao(u,D,t):
    e=em_('balcao');pe=e('pediu')-.05;c1=e('resposta')-.55;ap=e('apaga')-.03;co=e('começa');c2=e('por')-.10;cb=e('roupa')+.05;L=[sala_balcao(),put(sineta_(),(-.9,BT,-.55),0,1.15)]
    if u<c1:   # toca a campainha: ding, ding, ding
        ds=[pe+.10+.26*i for i in range(5)];d=max([0]+[1-abs(u-a)/.09 for a in ds]);ch=rampa(u,1.1,pe);o=V(1.1,0,-3.0);p=idle(t,spine=(12*ch,0,0),head=(-4,-10+6*math.sin(t*3),0));P=V(-.9,BT+1.95-.62*d-.0,-.55);HR,pr=toca(p,P,o,0,'R',(0,-.35,1),(0,-1,0),'aberta','palma',.05);HR=('R',tuple(mix((-1.5,4.8,1.2),HR[1],ch)));q,W=dk(p,mixe(expr('triste',ab=.2),expr('medo',ab=.3),rampa(u,pe-.1,pe+.2)),tuple(o),0,t,wind=.1,sem=('sword',),hand=(HR,('L',tuple(mix((1.5,4.8,1.2),(1.0,5.0,2.0),ch)))),maos={'R':'aberta','L':'aberta'},pulso={'R':(*pr,max(.01,ch))})
        a,I_=sem_rosto('atendente_',vive('atendente_',t,head=(6,4*math.sin(t*1.3),0)),'neutro',(-2.75,0,4.0),172,t,1.02,hand=(('R',(-.9,4.9,1.6)),('L',(.9,4.9,1.6))),maos='solta');dz=e('duzentas')-.02;L+=[q,a,_castelao(t,-1.,(12*max(0,1-(u-dz+.25)/.25)**1.6 if u<dz else .7*abs(math.sin((u-dz)*13))*math.exp(-(u-dz)*6)))];L.append(notas(V(-.9,BT+1.4,-.4),u-pe,3,'#ffe9b0',.45,(.3,.9,.2)) if u>pe+.1 else None)
        return tela(J_(*L),mix((1.6,9.0,19.6),(1.1,8.8,17.6),sm(u/c1)),mix((.45,8.9,-4),(.3,8.4,-4),sm(u/c1)),50,'balcao_',[FILL(3,10,6,.8,13),(4,14,-6,.9,.68,.40,15)],t=t,cen=(0,6,-5),ext=20)
    if u<c2:   # o botao gigante escorrega pelo balcao
        x=u-c1;k=rampa(u,c1+.25,ap-.12);B0,B1=V(-2.1,BT,.45),V(-.15,BT,-.05);b=mix(B0,B1,k);base,cog=botao_apagar();o=V(1.75,0,-3.3);vi=rampa(u,co-.35,co)*(1-rampa(u,co+.75,co+1.0));sus=rampa(u,ap,ap+.15);p=idle(t,spine=(8-10*sus,-20*vi,0),head=(8,-24-26*vi,0));q,W=dk(p,mixe(expr('curioso'),expr('medo',ab=.25),sus),tuple(o),-14,t,wind=.1,sem=('sword',),hand=(('R',tuple(mix((-1.3,4.7,1.5),(-1.3,6.6,1.6),sus))),('L',tuple(mix((1.3,4.7,1.5),(1.3,6.6,1.6),sus)))),maos='aberta')
        ao=V(-3.6,0,3.1);ay=148;ap_=vive('atendente_',t,spine=(10+10*k,0,0),head=(8,0,0));hp=b+V(-1.15,.72,.95);HR,pr=toca_m('atendente_',ap_,hp,ao,ay,1.02,'R',(.2,-.1,1),(.3,-.2,1),'aberta','palma',.05);a,I_=sem_rosto('atendente_',ap_,'neutro',tuple(ao),ay,t,1.02,hand=(HR,('L',(1.1,4.8,1.4))),maos={'R':'aberta','L':'solta'},pulso={'R':pr});g=pisca_(u,[ap,ap+.35,ap+.72,co,co+.4],3.)
        L+=[q,a,_castelao(t),put(J_(base,lum(cog,.35+.9*g)),b,14,.80)];z=rampa(u,ap-.35,ap+.25);z2=rampa(u,co-.3,co+.5);return tela(J_(*L),mix(mix((1.4,9.8,17.2),(.9,8.0,11.8),z),(.7,9.0,18.6),z2),mix(mix((-.1,6.8,-2),(-.1,6.0,-1),z),(.5,7.0,-4),z2),50,'balcao_',[FILL(3,10,6,.75,13),(4,14,-6,.9,.68,.40,15),luz_p(b+V(0,2,1),.9*g,7)],t=t,cen=(0,6,-4),ext=19,shake=.12*math.exp(-max(0,u-ap)*8)*(u>ap))
    x=u-c2;y=u-cb;o=V(-2.7,0,-9.2);ol=rampa(y,.35,.8);p=idle(t,spine=(4+8*ol,0,0),head=(-8+30*ol,14-6*ol,0));q,W=dk(p,mixe(expr('triste'),expr('triste',pal=.45,oy=-.10),ol),tuple(o),mix(76,60,ol),t,wind=.1,sem=('sword',),hand=(('R',tuple(mix((-1.4,4.6,1.0),(-.5,4.6,1.7),ol))),('L',tuple(mix((1.4,4.6,1.0),(.5,4.6,1.7),ol)))),maos='solta');L=[sala_balcao(),q,_castelao(t,y),poeirao(KC+V(.6,.1,2.9),y-.72,14,5,.22,.7,'#a08c80',.5) if y>.72 else None]
    return tela(J_(*L),mix((.7,8.8,13.6),(.5,8.0,11.4),sm(x/(D-c2))),mix((.6,8.6,-13),(.4,7.4,-13),sm(x/(D-c2))),50,'balcao_',[FILL(1,11,-3,.9,13),(6,14,-8,.8,.6,.36,14)],t=t,cen=(0,6,-11),ext=17)
@unico
def laboratorio():
    m=M();chao(m,-20,20,-14,24,'#6f8086',2.2,6,.10);blocos(m,-22,22,0,28,-9,'#54686e',6,None,(2.4,3.),(3.4,5));c=srgb('#8d939c');box(m,(0,3.45,0),(9.6,.34,4.4),'x',c*1.1);[box(m,(s*4.4,1.7,z),(.4,3.4,.4),'x',c*.6) for s in(-1,1) for z in(-1.8,1.8)];box(m,(0,1.3,0),(9.0,.2,3.8),'x',c*.7);l=M()
    for i,(x,k) in enumerate(((-4.25,'#7fe0a0'),(4.3,'#ff9a5a'),(3.6,'#8ac6ff'))): lathe(l,[(0,.34),(.5,.40),(.95,.14)],'x',srgb(k),(x,3.62,1.25-.3*(i%2)),seg=8);lathe(m,[(.93,.12),(1.45,.13),(1.5,.19)],'x',srgb('#c8d4d6'),(x,3.62,1.25-.3*(i%2)),seg=8)
    [box(m,(x,.9+.0*x,-6.6),(3.4,1.8,2.4),'x',srgb('#4a5a62')) for x in(-13,13)];return join(static(m),lum(static(l),.55))
def s_nao_existe(u,D,t):
    e=em_('nao-existe');na=e('nada')-.02;c1=e('problema')-.22;nn=e('não')-.05;ex=e('existir')+.12;TM=3.62;s=1.02;L=[laboratorio()]
    if u<c1:
        z=sm(u/c1);cp=V(-1.0,TM+3.36*s,.2);L.append(calcola(cp,t,s,yaw=8,laco=6*math.sin(t*4),infla=.04*math.sin(t*9)*(u<na)));qd=1-rampa(u,na-.12,na+.10);y=u-na
        for i,(tx,x) in enumerate((('VENENO',-3.45),('MAGIA',0),('DANO',3.45))):
            k=max(0,(.52+.30*math.sin(t*(7+2*i)+i*2)+.14*math.sin(t*19+i))*qd+.05*abs(math.sin(max(0,y)*24))*math.exp(-max(0,y)*8));G_=V(x,14.3,-3.2);L+=[medidor(G_,k,tx,'0','99',1.55),fio_(G_+V(0,-1.7,.1),cp+V(-.9+.9*i,-.3,-.7),.9+.4*(i%2))]
        L.append(slab((0,14.2,-3.9),(11.6,4.6,.5),'#3a4a52'));p=idle(t,spine=(16,0,0),head=(2-10*rampa(u,.1,.5),-26,0));o=V(3.5,0,-1.9);q,W=dk(p,mixe(expr('curioso'),expr('surpreso',ab=.1),rampa(y,0,.15)),tuple(o),-34,t,wind=.1,sem=('sword',),hand=(('R',(-1.0,4.9,1.9)),('L',(1.0,4.9,1.8))),maos='aberta');L+=[q,oculos(W)]
        return tela(J_(*L),mix((-.2,9.8,24.0),(0,9.8,22.4),z),(0,9.2,-1),48,'lab_',[FILL(3,12,9,.55),(0,15,2,.35,.42,.42,12)],t=t,cen=(0,8,0),ext=16)
    x=u-c1;k=mix(.10+.05*math.sin(t*9),1.,sm((u-nn+.35)/(ex-nn+.35)));fl=max(pisca_(u,[nn,nn+.32],7.),rampa(u,ex-.30,ex));cp=V(-1.7,TM+3.36*s+.55*rampa(u,ex-.2,ex+.6)+.10*math.sin(t*3),.6);y=u-ex-.16;ti=rampa(y,0,.35);o=V(3.0,0,-.9);p=idle(t,spine=(8,0,0),head=(-3+5*ti,-20,0));yaw=-22;gl=V(-.95,0,.35)
    q,W=dk(p,mixe(expr('curioso'),expr('surpreso',sorr=-.4),ti),tuple(o),yaw,t,wind=.1,sem=('sword',),hand=(('R',tuple(mix(mix((-1.0,4.7,1.7),(-1.45,7.4,1.75),rampa(y,-.4,-.08)),(-1.3,5.6,2.0),ti))),('L',(1.0,4.6,1.7))),maos={'R':'segurar','L':'aberta'},pulso={'R':((.35,1,.1),(1,0,-.2),max(.01,rampa(y,-.4,-.08)))});g=medidor(V(-.4,14.4,-3.2),k,'EXISTE?','SIM','NÃO',2.7);L+=[slab((-.4,14.3,-4.0),(7.6,7.0,.5),'#3a4a52'),g,fio_(V(-1.6,11.7,-3.1),cp+V(0,-.2,-.8),1.2),fantasma(calcola(cp,t,s,yaw=14,laco=5*math.sin(t*4)),fl,t),q]
    if y<=0: L.append(oculos(W))
    else: a,b=W['head'];h=a@V(0,8.02,1.22)+b;c=palma(W,'R',.1)[0]+V(.75,.15,.35);c0=h;kk=min(1,y/.10);L.append(oculos(o=mix(c0,c,kk),R=W['head'][0]@rot('x',30*ti)))
    z=sm(x/(D-c1));return tela(J_(*L),mix((-.1,9.8,23.2),(0,9.6,20.8),z),mix((.1,9.4,-1),(.1,9.2,-1),z),48,'lab_',[FILL(3,12,9,.55),(0,16,2,.38,.45,.45,12),(cp[0],cp[1]-1,3.5,.25*fl,.55*fl,.85*fl,8)],t=t,cen=(0,8,0),ext=16)
@unico
def bastidores():
    m=M();chao(m,-22,22,-14,24,'#6d5240',1.5,4,.14)
    for k in range(22): box(m,(-23+2.2*k,14,-9.5),(2.1,28,.4),'x',srgb('#4a3440')*(1.12 if k%2 else .88))
    for x,h,c in((-11,13,'#5a6a4c'),(12.5,16,'#4c5a78')): box(m,(x,h/2,-7.6),(6,h,.3),'x',srgb(c));[box(m,(x+dx,h/2,-7.9),(.3,h,.3),'x',srgb('#8a6a48')) for dx in(-2.6,2.6)];m.tri(V(x-2.4,1,-7.4),V(x+2.4,1,-7.4),V(x,h*.8,-7.4),srgb(c)*1.4,'x')
    return static(m)
def _armario(ab,cad=None,calc=None,per=0.,t=0):
    """o guarda-roupa com a gaveta: ab: quanto a gaveta saiu; cad: abertura do cadeado (None: sem)"""
    L=[guarda_roupa(),put(gaveteiro(),(0,0,.55)),put(gaveta_(),(0,0,.55+ab)),put(etiqueta_g('ARQUIVOS'),(0,7.05,.55+ab+.16)),put(_texto('PERSONAGENS',8.6,1.0,'#ffe2a0'),(0,18.1,.45))]
    for x,c,d in((-3.55,'#4a5a78','#c9a24a'),(3.55,'#6a3a4a','#d8c6a2')): L+=[cabide((x,16.25,-1.6),0,1.15),put(roupa_cabide(c,d),(x,15.15,-1.6),0,1.15)]
    if cad is not None: L.append(cadeado((2.7,7.6 if cad<=0 else 7.6,.55+.45),0,1.25,cad))
    return J_(*L)
@unico
def etiqueta_g(txt): return J_(slab((0,0,0),(4.6,.95,.10),'#e6d8b8'),put(_texto(txt,4.0,.62,'#3a1d14'),(0,0,.07)))
def s_gaveta(u,D,t):
    e=em_('gaveta-esquecida');t0=e('mas')-.05;lx=e('lançamento')-.25;so=e('só')-.10;de=e('dentro');fe=e('arquivos')-.10;ca=fe+.50;c1=e('pra')-.10;tr=e('trapaceando')+.12;HG=V(0,16.25,-1.6);S=1.62
    if u<c1:
        g=rampa(u,so+.05,so+.55)*(1-rampa(u,fe-.28,fe));ab=3.3*g;o=V(5.9-.45*rampa(u,.35,t0-.1)*(1-rampa(u,t0+.15,lx)),0,3.4);yaw=-112;des=rampa(u,so+.85,de-.1);vol=rampa(u,de+.05,fe-.35);emp=rampa(u,fe-.42,fe-.28);so_=rampa(u,ca,ca+.35)
        P0=HG+V(.35,-1.15,.5);PL=V(1.9,8.6,5.2);PU=V(1.7,11.5,2.3);PG=V(1.4,8.0,2.2);PF=V(1.4,6.6,.55+ab+.75);P=mix(mix(mix(V(2.6,10.5,3.2),P0,rampa(u,.55,t0)),PL,rampa(u,t0+.22,lx)),PU,rampa(u,so-.32,so+.18));P=mix(P,PG,rampa(u,so+.50,so+.92));P=mix(P,V(1.2,6.9,2.1),des);P=mix(P,V(1.8,9.4,3.6),vol);P=mix(P,PF,emp);LP=V(2.7,7.6,1.0);PC=LP+V(.78,-.02,.42);P=mix(P,V(6.5,6.0,2.1),rampa(u,fe-.04,fe+.20));P=mix(P,PC,rampa(u,fe+.20,ca-.02));P=mix(P,V(3.4,9.6,4.4),so_)
        bx=max(rampa(u,so+.25,so+.8),emp)*(1-so_);p=vive('criador_',t,spine=(10+20*bx,0,0),head=(4+14*bx,10,0));segura_=t0<u<de+.02 or fe+.14<u<ca+.05;H,pu=toca_m('criador_',p,P,o,yaw,S,'R',(0,-.15,1),(0,-1,.1),'segurar' if segura_ else 'aberta','palma',.05);q,I_=sem_rosto('criador_',p,'neutro',tuple(o),yaw,t,S,hand=(H,('L',(1.2,4.4,.9))),maos={'R':'segurar' if segura_ else 'aberta','L':'solta'},pulso={'R':pu});mao_=I_['g'](palma(I_['W'],'R',.1)[0])
        L=[bastidores(),_armario(ab,.14*max(0,1-(u-ca)/.07) if u>ca else None),q,cadeado(LP+(mao_-PC),0,1.25,.14) if fe+.18<u<=ca else None,cabide(tuple(HG),12*math.sin((u-t0)*9)*math.exp(-max(0,u-t0)*2)*(u>t0),1.15),lixeira((1.5,0,6.0),0,1.0)]
        if u<t0: L.append(calcola(HG+V(0,-1.08,.25),t,.86,yaw=0,chato=.5,laco=5*math.sin(t*3)))
        elif u<de+.02: kp=rampa(u,t0,t0+.26);L.append(calcola(mix(HG+V(0,-1.08,.25),mao_+V(-.25,-.10,.25),kp),t,.86,yaw=-10*kp,chato=.5,vento=.1+.1*kp))
        elif u<fe: k=min(1,(u-de)/.22);L.append(calcola(mix(mao_+V(-.25,-.10,.25),V(-.2,6.7,.55+ab-1.8),k),t,mix(.86,.72,k),yaw=-10,chato=.6,pv=(0,-.8*k,0)))
        dp=u-ca;z=rampa(u,so-.1,so+.6);eye=mix(mix((-1.6,10.6,28.5),(-1.0,10.8,26.5),sm(u/so)),(-1.4,10.2,20.5),z);at=mix((-.2,10.2,0),(-.1,8.2,0),z)
        return tela(J_(*L),eye,at,50,'basti_',[FILL(-4,14,11,.75,15),(0,17,4,.9,.66,.36,10),(-3,8,8,.3,.22,.15,10)],t=t,cen=(0,8,0),ext=19,shake=.16*math.exp(-max(0,u-fe)*8)*(u>fe)+.08*math.exp(-max(0,dp)*9)*(dp>0))
    # o pe de cabra
    x=u-c1;y=u-tr;fo=rampa(x,.45,.8);ab=1.9*livre(y/.22);per=.85*rampa(y,0,.12)+.15*math.sin(t*9)*(y>0);o=V(-4.35-.35*rampa(y,.15,.6),0,4.5+.4*rampa(y,.15,.6));yaw=118;ap=V(2.1,7.55,1.05+ab*.9);ala=mix(9,20,rampa(y,-.15,.05))+(4*math.sin(x*16)*(fo>.95) if y<-.15 else 0);p=idle(t,spine=(10+8*rampa(y,-.2,0),0,0),head=(0,-10,0));an=rampa(x,0,.45);o=o+V(-3.6,0,1.2)*(1-an);p=pm(p,ponta_pe(x*11),1-rampa(x,.38,.5));ax=V(.92,.18+.012*ala,-.36);ax/=np.linalg.norm(ax);g0=mix(o+V(1.6,5.4,-.4),ap-ax*5.0,fo)
    pu=cabo('R',rot('y',-yaw)@ax,(.2,0,1));HR,pr=toca_m('golpista',p,g0,o,yaw,1.,'R',*pu,'punho','palma',.17);pl=cabo('L',rot('y',-yaw)@ax,(0,-.2,1));HL,pl=toca_m('golpista',p,g0-ax*1.15,o,yaw,1.,'L',*pl,'punho','palma',.17);q,I_=golpista(p,tuple(o),yaw,t,1.,hand=(HR,HL),maos='punho',pulso={'R':pr,'L':pl});c=I_['g'](palma(I_['W'],'R',.17,.12,0)[0]);d=ap-c;l=np.linalg.norm(d);R=align(V(0,1,0),d/l) if fo>.6 else align(V(0,1,0),ax)
    L=[bastidores(),_armario(ab,None if y>.02 else 0.),q,put(pe_de_cabra(),c,s=1.25,R=R),cabide(tuple(HG),0,1.15)]
    if y>0: L+=[cadeado(V(2.7+2.4*y,7.6+5*y-16*y*y,1.6+5*y),300*y,1.25,1.) if y<1.0 else None,burst((2.6,7.6,1.4),y,30,'#ffd27a',3,9,.12,.4),calcola(V(-.1,8.0+1.4*livre(y/.3),.55+ab-1.9),t,.86,yaw=-8,chato=.7,perigo=per,laco=22*math.sin(y*16)*math.exp(-y*2),pv=(0,-.6,0))]
    return tela(J_(*L),mix((-.2,10.2,21.2),(-.3,9.6,18.4),sm(x/(D-c1))),mix((-1.3,7.4,0),(-1.0,7.2,0),sm(x/(D-c1))),50,'basti_',[FILL(-4,13,11,.7,15),(0,17,4,.5,.38,.22,10),luz_p((-.1,9,ab+.5),1.2*per,8.)],t=t,cen=(0,8,0),ext=17,shake=.22*math.exp(-max(0,y)*7)*(y>0))
CLIMAS4=dict(revista_=dict(sun=(.3,.85,.5),sunc=(.70,.68,.66,.8),amb=((.08,.08,.095),(.16,.165,.20)),fog=((.16,.16,.20),.0075,(.09,.09,.12),.9),expo=1.24,bloom=.42),tarde_=dict(sun=(.42,.34,-.60),sunc=(1.7,.92,.44,.9),amb=((.14,.10,.10),(.26,.22,.27)),fog=((.92,.56,.32),.0052,(.44,.33,.42),.92),expo=1.10,bloom=.5),noite_=dict(sun=(-.35,.62,.55),sunc=(.52,.62,.92,.8),amb=((.065,.075,.12),(.15,.18,.30)),fog=((.16,.20,.36),.0050,(.045,.065,.16),.92),expo=1.36,bloom=.6));G.update(CLIMAS4)
@unico
def sala_revista():
    m=M();chao(m,-24,24,-22,22,'#7a7f8c',2.4,6,.10);blocos(m,-24,24,0,28,-20,'#666b7a',8,None,(2.4,3.),(4,6));[box(m,(x,14,-19.4),(1.6,28,1.4),'x',srgb('#525766')) for x in(-15,-5,5,15)];return J_(static(m),esteira(),slab((0,.95,-11.2),(48,1.9,5.6),'#565b6b'),slab((0,1.98,-8.5),(48,.16,.5),'#8a8f9e'),put(cordao(-14,14,4.),(0,2.0,-8.8)))   # atras, a passarela de quem nao passa pela revista
def s_revista(u,D,t):
    e=em_('revista');mo=e('mochila')-.02;tp=e('trapaceou')-.35;c1=e('ele')-.14;L=[sala_revista(),put(placa_m('REVISTA',7.6,2.3,'#4a5468','#f4ead2',1.55,2.0,.4),(-.2,19.5,-3.6)),*[slab((x,14.4,-3.5),(.10,1.6,.10),'#3a3d49') for x in(-.65,.25)]];EH=3.24
    k=rampa(u,.55,1.30);x1=-7.6*k;x2=mix(5.8,.1,k);ver=u<mo+.04;per=pisca_(u,[mo+.06+.30*i for i in range(16)],4.5);sal=u-tp;pul=.14*abs(math.sin(u*26))*(mo<u<tp+.1);GD=V(-3.7,0,-2.5);al=V(.1,EH+3.3,.1) if u<tp+.3 else V(.0,EH+2.4,.9);p=idle(t*.4,spine=(13,8,0),head=(10,24,0));HL=('L',(1.35,6.7,1.9))
    g,I_=guarda_pedra(p,tuple(GD),16,t,1.10,hand=(HL,('R',(-1.3,4.0,.8))),maos={'L':'punho','R':'solta'},pulso={'L':cabo('L',(.62,-.30,.72),(-.4,.2,1))});c=I_['mao']['L'];d=al-c;d/=np.linalg.norm(d);L+=[g,put(lanterna(),c,s=1.15,R=align(V(0,1,0),d))]
    cl=(.35,1.1,.45) if ver and .12<u<.62 else (1.1,.95,.62);F=[(*(al+V(-.3,.8,1.6)),cl[0]*(1-min(1,per)),cl[1]*(1-min(1,per)),cl[2]*(1-min(1,per)),6),luz_p(al+V(0,.5,1.5),1.1*per,8.),FILL(4,11,10,.65),(-6,13,6,.35,.38,.48,14)]
    L.append(lum(slab((-.2,13.2,-3.3),(1.5,.9,.7),'#ff3a24' if not ver else '#5dff8a'),(.35+2.2*min(1,per)) if not ver else (.35+1.6*max(0,1-abs(u-.35)/.3))))
    if k<1: L.append(mochila((x1+.1,EH+1.60,-.45),0,.92,cor='#4a6a8a'))
    L.append(mochila((x2,EH+1.60+pul,-.45),4+5*math.sin(u*40)*(mo<u<tp+.1),.92,R=rot('x',-10*max(0,1-abs(sal-.1)/.25))))
    if sal>0:   # a calcola pula para fora
        q=min(1,sal/.62);h=mix(EH+3.2,EH+2.35,q)+3.6*4*q*(1-q)*.72;sq=.16*math.exp(-max(0,sal-.62)*8)*(sal>.62);L.append(calcola((mix(.1,-.1,q),h,mix(.0,.62,q)),t,.66*min(1,.35+sal*3),yaw=14+360*(1-q)*(q<1),laco=24*math.sin(sal*16)*math.exp(-sal*1.5),infla=sq,perigo=.12+.75*per))
    fi,_=morador('mulher',vive('mulher',t,1),'serio',(6.6,0,-5.2),-30,t,.98,k=1);L.append(fi)
    sus=rampa(u,mo+.05,mo+.2);y=u-c1;ap=rampa(y,.08,.30)
    if y<0: p=idle(t,spine=(4-8*sus,0,0),head=(6-6*sus,-16,0));f=mixe(expr('neutro'),expr('medo'),sus);H=(('R',tuple(mix((-1.35,4.4,.8),(-1.5,6.8,1.5),sus))),('L',tuple(mix((1.35,4.4,.8),(1.5,6.8,1.5),sus))));yaw=-18;kw={'maos':'aberta','hand':H}
    else: b=.22*math.sin(t*15);p=idle(t,spine=(4,14,6),head=(-2,-34+10*math.sin(t*7),0));f=expr('bravo',ab=.5);yaw=-10;kw={'maos':{'R':'apontar','L':'aberta'},'hand':(('R',tuple(mix((-1.5,6.8,1.5),(-2.45,8.75+b,.75),ap))),('L',(1.5,6.4+b,1.5))),'pulso':{'R':((-.72,.62,-.32),(-.4,-.6,.7),max(.01,ap))}}
    q,W=dk(p,f,(3.7,0,-2.3),yaw,t,wind=.1,sem=('sword',),**kw);L.append(q)
    if y>-.1:   # o sujeito passa assobiando do lado de fora
        x=3.3-1.75*max(0,y);g,I2=golpista(walk(t*5.6,.62,spine=(-4,0,0),head=(-6,0,4*math.sin(t*5))),(x,1.9,-10.9),-90,t,1.02,hand=(('R',(-1.85,4.1,.7)),),maos='solta');L+=[g,notas(V(x-2.0,10.6,-9.8),y+.1,4,'#ffe2a0',1.15,(-.3,.9,.2))]
    z=rampa(u,mo-.35,mo+.25)*(1-rampa(u,c1-.12,c1+.35));z2=rampa(u,c1,D);eye=mix(mix((.4,9.2,22.6),(.5,8.6,17.8),z),(.1,9.6,21.4),z2*(1-z));at=mix(mix((.1,6.6,-2),(.35,5.7,-1),z),(.0,6.5,-3),z2*(1-z))
    return tela(J_(*L),eye,at,50,'revista_',F,t=t,cen=(0,6,-3),ext=17,shake=.10*math.exp(-max(0,sal)*7)*(sal>0))
def na_cara(I_,t,s=.78,k=0.):
    """a calcola aberta em cima do rosto dele. k: quanto ja escorregou"""
    W=I_['W'];return I_['g'](W['head'][0]@V(0,9.25-1.6*k,.80+.8*k)+W['head'][1])
def s_etiqueta(u,D,t):
    e=em_('etiqueta');at_=e('atualização')+.05;T1=e('acabou')+.05;T2=e('passar')-.02;c1=e('meses')-.16;er=e('erro')+.02;L=[RUIN,REINO()];PW=V(0,0,-1.6);GY=-70;PL=lambda x,y,z=0.:PW+rot('y',GY)@V(x,y,z);H1,H2=PL(2.6,5.9,-.8),PL(2.4,6.3,-.8);tchau=lambda k:(('L',(1.35,4.4,.9)),('R',tuple(mix((-1.35,4.4,.9),(-2.6+.22*math.sin(t*11),7.5,.9),k))))
    if u<c1:
        o=V(-3.7,0,1.2);a0=V(-6.6,0,2.0);an=rampa(u,0,1.15);y1,y2=u-T1,u-T2;yaw=rumo((-3.7,0,1.2),(0,0,.6));b1=rampa(y1,.40,.48)*(1-rampa(y1,1.15,1.4));b2=rampa(y2,.36,.42)*(1-rampa(y2,.95,1.15));bt=max(math.exp(-max(0,y1-.52)*5)*rampa(y1,.36,.52),math.exp(-max(0,y2-.48)*4)*rampa(y2,.32,.48));lan=max(max(0,1-abs(y1+.02)/.16),max(0,1-abs(y2+.02)/.16));arm=max(rampa(y1,-.40,-.12)*(y1<0),rampa(y2,-.45,-.12)*(y2<0))
        p=pm(idle(t,spine=(6+14*lan-8*arm-22*bt,0,0),head=(-2-16*bt,0,0)),ponta_pe(u*9),1-an if an<1 else 0) if u<1.15 else idle(t,spine=(6+16*lan-10*arm-22*bt,0,0),head=(-2-16*bt,0,0));o=mix(a0,o,an)+V(-.8*bt,0,.2*bt);jg=lan>0 and (y1>0 and y1<.5 or y2>0 and y2<.5);segur=(-9<y1<0) or (1.15<y1 and y2<0);Hh=mix(mix((0,5.0,1.9),(0,6.1,.9),arm),(0,5.7,2.35),lan) if segur or lan>0 else V(0,5.2,1.6);tir=max(rampa(y1,.75,1.1)*(y1<1.5)*(y2<-.5),rampa(y2,.6,.9)*(y2>0));Hh=mix(Hh,V(0,7.6,1.9),max(b1*rampa(y1,.7,.95),b2*rampa(y2,.6,.8)))
        g,I_=golpista(p,tuple(o),yaw if an>=1 else 95,t,1.02,hand=(('R',tuple(Hh+V(-.85,0,0))),('L',tuple(Hh+V(.85,0,0)))),maos='segurar');L.append(g);mid=(I_['mao']['R']+I_['mao']['L'])/2;cara=na_cara(I_,t)
        def voo(y,H):   # vai, bate e volta na cara
            if y<.20: k=y/.20;return mix(mid,H,k),0.
            k=min(1,(y-.20)/.20);return mix(H,cara,k)+V(0,.9*k*(1-k)*4*.5,0),k
        rG=yaw
        if y1<0: cp,ch,yw=mid+V(0,.1,0),.5,rG
        elif y1<1.15: cp,_=voo(y1,H1);ch,yw=.45,mix(rG,rG,1)
        elif y2<0: k=rampa(y1,1.15,1.35);cp,ch,yw=mix(cara,mid+V(0,.1,0),k),.5,rG
        elif y2<.95: cp,_=voo(y2,H2);ch,yw=.45,rG
        else: k=min(1,(y2-.95)/.35);cp,ch,yw=mix(cara,V(-1.9,2.4,2.6),k*k),.6,rG
        sq=.22*max(math.exp(-abs(y1-.20)*22)*(y1>0),math.exp(-abs(y2-.20)*22)*(y2>0));L.append(calcola(cp,t,.80,yaw=yw-34,chato=min(1.,ch*1.75)*(1-1.8*sq),infla=1.2*sq,laco=22*bt*math.sin(t*20),perigo=.30+.22*math.sin(t*8)))
        ya=u-at_;hy=26*max(0,-ya/.30)**1.6 if ya<0 else .35*abs(math.sin(ya*16))*math.exp(-ya*8)
        if ya>-.30: L.append(parede_luz(PW+V(0,hy,0),GY,10,13.4,((y1-.20,2.6,4.9),(y2-.20,2.4,5.3))))
        oD=V(3.65,0,-1.6);sus=rampa(ya,-.02,.12)*(1-rampa(ya,.45,.7));tc=rampa(y1,.55,.85);q,W=dk(idle(t,spine=(-2,0,0),head=(0,-14,6*math.sin(t*4)*tc)),mixe(mixe(expr('serio'),expr('surpreso'),sus),expr('feliz',ab=.25),tc),tuple(oD),-24,t,wind=.4,hand=tchau(tc),maos={'R':'aberta','L':'solta'},pulso={'R':((.3*math.sin(t*11),1,.1),(0,0,1),max(.01,tc))});L+=[q,burst(H1,y1-.20,26,'#dff4ff',3,7,.11,.4),burst(H2,y2-.20,30,'#dff4ff',5,8,.11,.4)]
        F=[FILL(3,9,10,.85),(*PL(0,6,3),.35*math.exp(-max(0,ya)*3)*(ya>0),.55*math.exp(-max(0,ya)*3)*(ya>0),.8*math.exp(-max(0,ya)*3)*(ya>0),11)];z=sm(u/c1);return tela(J_(*L),mix((-.2,6.8,22.2),(-.4,6.4,20.4),z),mix((-.15,6.2,0),(-.35,5.9,0),z),50,'jogo_',F,t=t,ext=15,cen=(0,5,0),shake=.22*math.exp(-max(0,ya)*7)*(ya>0)+.09*math.exp(-max(0,y1-.2)*9)*(y1>.2)+.11*math.exp(-max(0,y2-.2)*9)*(y2>.2))
    x=u-c1;y=u-er;an=rampa(x,.35,1.5);CP=V(-1.1,0,2.5);o=mix(V(-6.0,0,.4),V(-3.9,0,.6),an);pg=rampa(y,-1.05,-.55)*(1-rampa(y,-.34,-.16));sal=rampa(y,0,.10)*(1-rampa(y,.35,.6));p=pm(idle(t,spine=(8+18*pg-20*sal,0,0),head=(2,24*math.sin(x*3.4)*(1-pg)*(y<0),0),bob=.0+.9*sal),ponta_pe(x*8.5),(1-rampa(x,1.35,1.55)));o=o+V(-.45*rampa(y,0,.3),0,0)
    g,I_=golpista(p,tuple(o),70,t,1.0,hand=(('R',tuple(mix(mix((-1.0,5.0,1.6),(-.6,4.0,2.4),pg),(-2.0,8.2,.6),max(sal,0)))),('L',tuple(mix(mix((1.0,5.0,1.6),(.6,4.0,2.4),pg),(2.0,8.2,.6),max(sal,0))))),maos='aberta');q,W=dk(idle(t,spine=(-3+3*math.sin(t*9)*(y>.1),0,0),head=(-2,-20,6*math.sin(t*4))),mixe(expr('ironico'),expr('feliz',ab=.4),rampa(y,.05,.3)),(3.65,0,-1.6),-26,t,wind=.4,hand=tchau(1.),maos={'R':'aberta','L':'solta'},pulso={'R':((.3*math.sin(t*11),1,.1),(0,0,1))})
    hy=24*max(0,-y/.24)**1.5 if y<0 else .5*abs(math.sin(y*15))*math.exp(-y*8);am=rampa(y,-.01,.03);cal=calcola(CP+V(0,mix(2.62,.62,am),0),t,.80,yaw=20,chato=mix(.7,1.15,am),laco=8*math.sin(t*4),perigo=(.30+.25*math.sin(t*7))*(1-am));
    if am>0: cal=((cal[0]-CP)*V(1+.25*am,1-.70*am,1+.30*am)+CP,cal[1],cal[2])
    L+=[parede_luz(PW,-80,10,13.4),g,q,cal,put(etiquetao('ERRO'),CP+V(.30,2.10+hy,.75),6,.82,rot('z',-5+4*math.sin(y*22)*math.exp(-max(0,y)*6)*(y>0))) if y>-.24 else None,poeirao(CP+V(0,.1,.4),y,34,4,.26,.8,'#8a8a90',.40) if y>0 else None]
    z=rampa(y,-.25,.45);return tela(J_(*L),mix(mix((-.4,6.0,21.6),(-.3,5.4,20.4),sm(x/max(.1,er-c1))),(-.15,4.7,19.6),z),mix(mix((-.35,4.6,0),(-.25,3.6,0),sm(x/max(.1,er-c1))),(-.10,2.9,0),z),50,'jogo_',[FILL(3,9,10,.85),(CP[0],5,10,.22*z,.17*z,.12*z,12)],t=t,ext=14,cen=(0,5,0),shake=.38*math.exp(-max(0,y)*7)*(y>0))
def s_desconfiado(u,D,t):
    e=em_('desconfiado');c1=e('depois')-.16;pa_=e('aceitar')+.10;A,B=estrada();L=[A,B,motes(t,36,(0,5,0),(18,11,14),8,'#ffc070',.055,.6,1.8,.6)];PK=V(0,0,1.6);br=.85+.15*math.sin(t*3);LP=(PK[0],2.6,PK[2]+1.2,1.5*br,1.0*br,.42*br,7)
    if u<c1:   # para, olha, da a volta, estica o graveto e desiste
        en=rampa(u,-.4,.62);vo=rampa(u,1.45,2.75);a=math.radians(mix(118,248,vo));R_=3.35;P=PK+V(R_*math.sin(a),0,R_*math.cos(a));o=mix(V(7.2,0,-.8),PK+V(R_*math.sin(math.radians(118)),0,R_*math.cos(math.radians(118))),en) if u<.62 else P;an=(1-en) if u<.62 else 4*vo*(1-vo);an=min(1,an*1.6);es=rampa(u,2.65,3.05);rec=rampa(u,3.42,3.62);ol=rampa(u,.66,.85)*(1-rampa(u,1.38,1.55));yaw=rumo(o,PK) if u>=.62 else mix(-92,rumo(o,PK),rampa(u,.42,.62));tg=PK+V(0,2.35,0)
        p=pm(idle(t,spine=(5+9*es-12*rec,0,0),head=(4,48*math.sin((u-.66)*8.4)*ol,0)),walk(u*8.5,.8),an);d=D3(yaw);g=o+d*(1.9+.5*es-.7*rec)+V(0,5.0,0)-rot('y',yaw)@V(1.05,0,0);ax=(tg+V(0,.35*math.sin(t*13)*es*(1-rec),0)-g);ax/=np.linalg.norm(ax);ax=mix(rot('y',yaw)@mix(V(-.66,.62,.42),V(-.25,-.42,.87),rampa(u,2.7,2.95)),ax,es*(1-rec));ax/=np.linalg.norm(ax);pu=cabo('R',rot('y',-yaw)@ax,(.1,-.4,1));HR,pr=toca(p,g,tuple(o),yaw,'R',*pu,'punho','palma',.17);f=mixe(expr('curioso',pal=.2),mixe(expr('serio',pal=.35),expr('triste',pal=.4),rec),rampa(u,1.5,1.9))
        q,W=dk(p,f,tuple(o),yaw,t,wind=.7,hand=(HR,('L',(1.4,4.6,1.0))),maos={'R':'punho','L':'solta'},pulso={'R':pr});c,_=palma(W,'R',.17,.12,0);l=.66;L+=[q,put(graveto(),c,s=l,R=align(V(0,1,0),ax)),embrulho(tuple(PK),10,.92),brilhinho(PK+V(1.0,2.0,1.0),max(0,math.sin(t*2.6))**3,V(0,5,20),.9)]
        z=sm(u/c1);return tela(J_(*L),mix((1.3,5.2,20.2),(-.6,5.2,18.8),z),mix((.6,3.7,0),(-.3,3.6,0),z),50,'tarde_',[LP,FILL(3,8,11,.85)],t=t,cen=(0,5,0),ext=15)
    GA=V(.62,-.66,-.10);GA/=np.linalg.norm(GA);x=u-c1;pa=pa_-c1;v=3.6;d=v*min(x,pa)-.5*v*max(0,0);dz=-1.6-d;an=1-rampa(x,pa-.25,pa+.12);o=V(.5*math.sin(d*.25),0,dz);hd=rampa(x,pa+.35,pa+.95);p=pm(idle(t,spine=(4+3*hd,0,0),head=(4+13*hd,-10*hd,0)),walk(d*.86,.85),an);q,W=dk(p,'triste',tuple(o),180,t,wind=.45+.22*rampa(x,pa,pa+.6),sem=('sword',),fala=False,hand=(('R',(-1.95,4.05,.5+.6*math.sin(d*.86)*an)),('L',(1.95,4.05,.5-.6*math.sin(d*.86)*an))),maos={'R':'punho','L':'solta'},pulso={'R':cabo('R',rot('y',-180)@GA,(0,-.3,1))});c,B_=palma(W,'R',.17,.12,0);L+=[q,put(graveto(),c,s=.66,R=align(V(0,1,0),GA)),embrulho(tuple(PK),10,.92),brilhinho(PK+V(1.0,2.0,1.0),max(0,math.sin(t*2.6))**3,V(0,5,20),.9),petalas_t(t)]
    z=sm(x/(D-c1));return tela(J_(*L),mix((1.0,4.6,16.4),(2.2,5.4,14.6),z),mix((.2,3.7,-3),(.5,4.3,-8),z),50,'tarde_',[LP,(o[0]+2,8,o[2]+7,.62,.42,.30,13)],t=t,cen=(0,5,-5),ext=20)
def petalas_t(t):
    """folhas secas no vento"""
    r=np.random.default_rng(6);L=[]
    for i in range(16): a=r.random(4);x=(t*(.16+.08*a[0])+a[1])%1;L.append(confetinho((mix(-13,13,x),1.2+8*a[2]+1.2*math.sin(t*1.7+i),-9+13*a[3]),t*.6+i,.95,('#c8742c','#a8502a','#d9a04a')[i%3],60*i))
    q=join(*L);return q[0],q[1],q[2]*.25
@unico
def _noite(): return J_(noite_estrada(),put(horizonte(0,'#39435e',190.),(0,0,0)))
def noite_ceu(t): return [_noite(),estrelas(1.,0,620),put(MOON,(0,0,0),196),lum(put(arvore_reino(),(5.5,-4,-92),0,7.2),1.7),motes(t,46,(0,4.5,-2),(20,9,16),8,'#ffd98a',.06,.5,2.6,.6)]
def pequeno(pose,face,o,yaw,t,**k): return morador('pequeno_',pose,face,tuple(o),yaw,t,1.,**k)
def s_pode_pegar(u,D,t):
    e=em_('pode-pegar');c1=e('alguém')-.30;c2=e('pode')-.20;c3=e('é')-.10;c4=e('camarão',fim=True)+.72;c5=c4+1.40;L=noite_ceu(t);S_=.64;PB=V(-3.2,0,.2);YB=42;PP=V(-.25,0,2.9);b_=lambda k=1.:(PP[0],3.6,PP[2]+2.8,1.3*k,.92*k,.46*k,8.);MF=[FILL(4,9,10,.42),(-6,10,4,.30,.36,.55,14)]
    sent=lambda **k:{**sitp(t),'bob':-1.55,'spine':(8,0,0),'head':(4,0,0),'thighL':(-88,0,7),'thighR':(-88,0,-7),'shinL':(86,0,0),'shinR':(86,0,0),**k};pedra=put(pedra_banco(),PB-D3(YB)*.25,YB,1.12);esp=put(espada_jogo(),PB+V(-1.35,6.95,-1.7),25,1.28,rot('z',174)@rot('y',25));bo=PB+D3(YB)*1.0
    S2=TIPOS['pequeno_']['alt'];G1=bo+rot('y',YB)@(V(-1.30,2.85,1.95)*S2);A1=rot('y',YB)@V(-.10+.16*math.sin(t*1.9),-1.75,1.05);A1/=np.linalg.norm(A1)   # o graveto riscando o chao, a toa
    def segura_g(ps,gp,ax): return toca_m('pequeno_',ps,gp,bo,YB,1.,'R',*cabo('R',rot('y',-YB)@ax,(.1,-.4,1)),'punho','palma',.17)
    def grav(I_,ax): return put(graveto(),I_['g'](palma(I_['W'],'R',.17,.12,0)[0]),s=.40,R=align(V(0,1,0),ax))
    if u<c1:   # passa direto... e para
        z=u/c1;a=min(1,u/1.35);x=mix(-6.8,2.9,a);an=1-rampa(u,1.15,1.40);vi=rampa(u,1.42,1.72);yaw=mix(90,-52,vi);p=pm(idle(t,head=(2,-14*vi,0)),walk(u*8.2,.9),an);q,W=dk(p,mixe(expr('neutro'),expr('curioso'),vi),(x,0,-3.4),yaw,t,wind=.6);hy=rampa(u,.3,.9)*(1-rampa(u,1.3,1.6))
        ps=sent(spine=(20,0,0),head=(14-8*hy,6+30*rampa(u,.5,1.5),0));HR,pr=segura_g(ps,G1,A1);g,I_=pequeno(ps,'triste',bo,YB,t,hand=(HR,('L',(.60,6.0,1.6))),maos='punho',pulso={'R':pr});L+=[pedra,esp,g,q,grav(I_,A1)];return tela(J_(*L),mix((-.2,5.2,21.5),(-.1,5.2,19.6),sm(z)),mix((-.1,5.8,-1),(0,5.7,-1),sm(z)),50,'noite_',MF,t=t,cen=(0,5,0),ext=16)
    if u<c2:   # volta e deixa o presente
        x=u-c1;pz=e('presente')+.05;y=u-pz;an=1-rampa(x,.55,.80);k=rampa(u,pz-.55,pz-.05);so=rampa(y,.10,.45);o=mix(V(4.6,0,-1.6),V(2.7,0,1.1),rampa(x,-.1,.75));yaw=rumo(o,PP) if x>.4 else mix(-52,rumo(o,PP),x/.4);p=pm(pm(idle(t,head=(4,0,0)),walk(u*8.2,.8),an),assenta(agachado(t,1.,head=(4+4*so,14,0))),k);HH=mix(V(0,4.6,1.95),V(0,3.6,2.15),k);q,W=dk(p,mixe(expr('curioso'),expr('feliz'),rampa(x,.3,.8)),tuple(o),yaw,t,wind=.5,hand=(('R',tuple(HH+V(-.95,.1,0)+V(-.15,.4,-.5)*so)),('L',tuple(HH+V(.95,.1,0)+V(.15,.4,-.5)*so))),maos='aberta');A_,b=W['spine'];m_=A_@(HH+V(0,-.75,1.0))+b
        bx=mix(m_,PP,rampa(y,-.26,.02)) if y<.02 else PP;ps=sent(spine=(4-8*k,8,0),head=(-8+10*so,26,0));HR,pr=segura_g(ps,G1,A1);g,I_=pequeno(ps,mixe(expr('surpreso'),expr('curioso'),so),bo,YB,t,hand=(HR,('L',(1.05,4.95,1.95))),maos={'R':'punho','L':'solta'},pulso={'R':pr});L+=[pedra,esp,g,q,grav(I_,A1),embrulho(tuple(bx),mix(yaw,14,rampa(y,-.12,.02)),.74),brilhinho(PP+V(.8,1.8,1.),max(0,1-abs(y-.2)/.25),V(0,5,18),1.)];z=sm(x/(c2-c1));return tela(J_(*L),mix((.5,5.4,20.4),(.4,5.0,18.4),z),mix((.2,4.7,0),(.3,3.8,0),z),50,'noite_',MF+[b_(.55*rampa(y,-.1,.3))],t=t,cen=(0,4,0),ext=14)
    o=V(2.7,0,1.1);yaw=rumo(o,PP)
    if u<c4:   # o graveto, o sim com a cabeca e o camarao
        x=u-c2;y=u-c3;ab=rampa(y,-.05,.42);sai=1-rampa(y,-.30,-.05);cu=.30*abs(math.sin(x*13))*sai;no=math.sin(x*12)*(1-rampa(x,.75,1.0));p=assenta(agachado(t,1.,head=(4+9*no,12,0)));q,W=dk(p,expr('feliz',ab=.35*(x<.7),pal=.25),tuple(o),yaw,t,wind=.5,hand=(('R',tuple(mix((-1.10,4.1,1.65),(-1.2,4.7,1.6),rampa(x,0,.26)))),('L',tuple(mix((1.10,4.1,1.65),(1.25,5.35,1.75),rampa(x,0,.26))))),maos='solta')
        co=rampa(y,.75,1.15);ps=sent(spine=(mix(-4,12,rampa(x,0,.26))+6*ab,4,0),head=(4+4*ab,mix(20,2,ab),0));al=PP+V(-.35,1.75+cu*.4,.0);gp=bo+rot('y',YB)@(V(-.75,4.7,2.3)*S2);ax=al-gp;ax/=np.linalg.norm(ax);gp=al-ax*(2.05-cu);k0=rampa(x,0,.24);gp=mix(G1,gp,k0);ax=mix(A1,ax,k0);ax/=np.linalg.norm(ax);HR,pr=segura_g(ps,gp,ax);pega_=rampa(y,-.12,.20);HR=('R',tuple(mix(mix(HR[1],(-.95,4.9,1.9),1-sai),(-.62,4.75,2.0),pega_)));g,I_=pequeno(ps,mixe(expr('curioso',pal=.25),expr('surpreso',ab=.4) if y<.9 else expr('feliz',ab=.3),max(0,ab)),bo,YB,t,hand=(HR,('L',tuple(mix((1.05,4.95,1.95),(.62,4.75,2.0),pega_)))),maos={'R':'punho' if sai>.9 else 'aberta','L':'aberta'},pulso={'R':(*pr,sai) if sai>.5 else ((.25,.15,1),(0,1,.1),max(.01,pega_)),'L':((-.25,.15,1),(0,1,.1),max(.01,pega_))})
        L+=[pedra,esp,g,q,embrulho(tuple(PP),14,.74,ab=ab)]
        if sai>.999: L.append(grav(I_,ax))
        else: kq=min(1,(y+.30)/.22);ad=V(1,0,.12);aq=mix(ax,ad/np.linalg.norm(ad),kq);L.append(put(graveto(),mix(gp,V(-2.75,0,4.3),kq)*V(1,0,1)+V(0,mix(gp[1],.10,kq*kq),0),s=.40,R=align(V(0,1,0),aq/np.linalg.norm(aq))))   # escorrega da mao e fica no chao
        if ab>.05: mm=(I_['g'](palma(I_['W'],'R',.12)[0])+I_['g'](palma(I_['W'],'L',.12)[0]))/2+V(0,.30,.10);kc=rampa(y,.26,.56);cp=mix(PP+V(0,.55+2.3*math.sin(1.57*min(1,max(0,y-.02)/.30)),0),mm,kc)+V(0,.45*math.sin(math.pi*kc),0);L+=[put(camarao(),cp,14+20*kc,mix(.92,.66,kc)*rampa(ab,.05,.6)+.01),vaporzinho(cp+mix(V(0,.9,0),V(.55,.55,.25),kc),t,rampa(y,.15,.5),mix(.85,.42,kc)),brilhinho(cp+V(.9,.9,.8),max(0,1-abs(y-.45)/.25),V(0,5,18),.8)]
        z=rampa(y,-.10,.40);return tela(J_(*L),mix(mix((.45,5.0,18.2),(.45,4.9,17.4),sm(x/(c3-c2))),mix((.5,4.7,16.0),(.45,4.6,15.0),rampa(y,.4,1.4)),z),mix((.35,3.7,0),(.35,3.3,1.0),z),50,'noite_',MF+[b_(.55-.10*ab)],t=t,cen=(0,4,0),ext=13)
    # de pe, lado a lado: primeiro de frente, comendo; depois de costas, olhando a estrada
    x=u-c4;fr=u<c5;Y=0 if fr else 180;z=sm(x/(c5-c4)) if fr else sm((u-c5)/(D-c5));mo=lambda f:max(0,math.sin(t*2.6+f))**2;oa,ob=V(1.65,0,1.0),V(-1.75,0,1.3);lk=rampa(x,.10,.40)*(1-rampa(x,1.0,1.35));m1,m2=mo(0),mo(1.7);p=idle(t,spine=(0,0,0),head=(2+8*lk-4*m1,(-30 if fr else 34)*lk,0));q,W=dk(p,expr('feliz',ab=.35*(m1>.75),pal=.2),tuple(oa),Y,t,wind=.55,fala=False,hand=(('R',(-1.85,4.3,.6)),('L',tuple(mix((1.25,5.6,1.6),(.85,7.0,1.75),m1)))),maos={'R':'solta','L':'segurar'});c=palma(W,'L',.12)[0];L+=[q,put(camarao(),c+(V(.12,.42,.30) if fr else V(-.15,.42,-.25)),20 if fr else 150,.60),vaporzinho(c+V(0,.9,.1),t,.9,.55)]
    g,I_=pequeno(idle(t+.7,spine=(0,0,0),head=(-2-16*lk-3*m2,(38 if fr else -40)*lk,0)),expr('feliz',ab=.4*(m2>.75)),ob,Y,t,hand=(('L',(1.75,4.3,.6)),('R',tuple(mix((-1.25,5.6,1.6),(-.85,7.0,1.75),m2)))),maos={'R':'segurar','L':'solta'});c=I_['g'](palma(I_['W'],'R',.12)[0]);W2=I_['W'];sp=I_['g'](W2['spine'][0]@V(1.15,7.6,-1.25)+W2['spine'][1]);L+=[g,put(camarao(),c+(V(-.1,.36,.26) if fr else V(.1,.36,-.2)),160 if fr else 30,.50),vaporzinho(c+V(0,.75,.1),t+1,.9,.48),put(espada_jogo(),sp,0,1.12,rot('y',Y)@rot('z',180-26))]
    if fr: return tela(J_(*L),mix((.2,5.3,18.2),(.1,5.2,17.0),z),mix((.05,4.9,0),(0,4.8,0),z),50,'noite_',MF+[(0,6,8,.42,.36,.30,11)],t=t,cen=(0,5,0),ext=14)
    return tela(J_(*L),mix((.2,5.8,19.0),(.1,7.0,22.5),z),mix((.1,6.4,-6),(.3,7.8,-14),z),50,'noite_',[(0,9,11,.46,.44,.52,17),(4,10,-6,.75,.52,.22,14)],t=t,cen=(0,5,0),ext=16)
SC={'jaula':s_jaula,'pergunta-no-ar':s_pergunta,'aviso':s_aviso,'cantinho':s_cantinho,'ajuda':usa('ajuda',com=com_ajuda,ator=ator_ajuda),'vendedor':s_vendedor,'golpe-velho':s_golpe,'volta-sempre':s_volta,'balcao':s_balcao,'nao-existe':s_nao_existe,'gaveta-esquecida':s_gaveta,'revista':s_revista,'etiqueta':s_etiqueta,'desconfiado':s_desconfiado,'pode-pegar':s_pode_pegar}
EMO={'jaula':'serio medo','pergunta-no-ar':'curioso serio curioso','aviso':'serio','cantinho':'serio triste ironico triste','ajuda':'curioso feliz feliz feliz','vendedor':'serio bravo curioso ironico','golpe-velho':'serio ironico','volta-sempre':'feliz feliz serio','balcao':'serio medo triste','nao-existe':'curioso surpreso serio','gaveta-esquecida':'serio','revista':'serio medo bravo','etiqueta':'serio feliz','desconfiado':'curioso triste','pode-pegar':'curioso feliz'}
CLARO,OURO_T,FOGO_T,VERM_T=(255,240,214),(255,206,92),(255,122,44),(255,70,52)
def cabe(txt,s,larg=960): return min(s,s*larg*pecas.W/1080/max(1,CZ(s).getlength(txt)))
def titulos(a,name,u,D,t):
    b=lambda tx,cy,tam,x,cor,al,e0=.12:np.clip(bate(a.astype(np.float32),tx,cy,tam,x,cor,al,.16,e0),0,255).astype(np.uint8)
    if name=='aviso':
        e=em_('aviso');h=e('elden')-.04;c1=e('um',1)-.15
        if .30<=u<h: n=int(round(220*(1-(1-min(1,(u-.30)/1.45))**2)));return b(f'{n} HORAS',215,cabe('220 HORAS',150,800),u-.30,CLARO,1-rampa(u,h-.10,h),.06)
        if h<=u<c1: return b('ELDEN RING',215,cabe('ELDEN RING',190,920),u-h,OURO_T,1-rampa(u,c1-.14,c1),.16)
    return a
# ---- som: EV[cena] = lambda duracao: [(arquivo em public/audio/sfx, instante na cena, volume[, segundos])]
CORTE=.35   # sopro em cada troca de cena
def _ev_jaula(d):
    h=em('jaula','não')+.05;return [('whoosh',0,.55),('3d/petalas_',.02,.55),('3d/vento',0,.22,3.)]+[('3d/bip',b,.56) for b in BIPS]+[('3d/bip_erro',h-.02,.36),('3d/corrente',h-.02,.42),('impact',h+.02,1.0),('3d/cadeados',h+.14,.34,1.2),('3d/bip',h+.92,.25),('3d/bip',h+1.54,.25),('3d/carimbo',em('jaula','seis')+.02,.70)]
def _ev_golpe(d):
    e=em_('golpe-velho');return [('3d/catraca',0,.34,1.2),('whoosh',e('já')-.05,.70),('3d/corte_luz2',e('já')+.2,.30),('3d/sininho',e('souls')+.05,.34),('3d/toc',e('dois')+.25,.45),('3d/bota_pisa',e('um')-.10,.55),('3d/feira',e('um'),.12,4.),('3d/petalas_',e('trapaceiro')-.05,.34),('3d/plim',e('necessário')-.05,.50),('whoosh',e('obrigar')-.1,.36),('3d/grilos',e('jogo')+.35,.40,2.4),('whoosh',e('herói')-.32,.45),('3d/toc',e('herói')+.15,.50),('3d/duvida',e('hein')+.02,.34)]
def _ev_balcao(d):
    e=em_('balcao');pe=e('pediu')-.05;return [('3d/corrente',e('duzentas')-.28,.40,.7),('3d/toc',e('duzentas')-.02,.75)]+[('3d/sineta',pe+.10+.26*i,.42) for i in range(5)]+[('3d/arrasta',e('resposta')-.05,.32,.7),('3d/toc',e('foi')-.02,.65),('3d/desliga',e('apaga')-.03,.50),('impact',e('apaga')-.03,.45),('3d/duvida',e('começa')+.02,.30),('3d/vento',e('por')-.1,.24,2.4),('3d/tique',e('por')+.25,.35),('3d/blocos',e('roupa')+.72,.55,.9)]
def _ev_pode(d):
    e=em_('pode-pegar');c2=e('pode')-.20;c3=e('é')-.10;c4=e('camarão',fim=True)+.72;return [('3d/grilos',0,.16,5.),('3d/bota_pisa',.25,.22),('3d/bota_pisa',.62,.22),('3d/bota_pisa',1.0,.24),('3d/toc',e('presente')+.05,.45),('3d/sininho',e('presente')+.15,.26)]+[('3d/toc',c2+.08+.24*i,.30) for i in range(2)]+[('3d/petalas_',c3-.02,.42),('3d/cura',c3+.12,.36),('3d/plim',c3+.42,.30),('3d/mastiga',c4+.25,.34),('3d/mastiga',c4+1.0,.24)]
EV={
 'jaula':_ev_jaula,
 'pergunta-no-ar':lambda d:[('3d/vento',0,.20,5.),('3d/duvida',.15,.30),('whoosh',em('pergunta-no-ar','nem')-.10,.34),('3d/toc',em('pergunta-no-ar','aconteceu')+.02,.40),('3d/feira',em('pergunta-no-ar','ninguém')-.18,.12,2.),('3d/bip',em('pergunta-no-ar','perigoso',0,True)+.02,.85),('impact',em('pergunta-no-ar','perigoso',0,True)+.06,.35)],
 'aviso':lambda d:[('3d/tique',.25,.45),('3d/catraca',.30,.34,1.4),('3d/plim',em('aviso','elden')-.04,.60),('3d/olho',em('aviso','um',1)-.10,.34),('3d/batida',em('aviso','presente')+.16,.50),('3d/petalas_',em('aviso','pegou')-.20,.45),('3d/desliga',em('aviso','pouco')-.10,.45),('3d/carimbo',em('aviso','trapaça')-.02,.85),('impact',em('aviso','trapaça')-.04,.55)],
 'cantinho':lambda d:[('3d/pagina',.12,.40),('3d/pagina',.40,.40),('3d/pagina',.68,.40),('3d/carimbo',em('cantinho','oitenta')+.22,.70),('3d/vento',em('cantinho','você'),.34,7.),('3d/corrente',em('cantinho','cantinho')-.10,.45,.8),('impact',em('cantinho','cantinho')+.16,.60),('3d/confete_murcho',em('cantinho','cantinho')+.35,.45),('3d/grilos',em('cantinho','vazio')-.10,.36,3.),('3d/rangido',em('cantinho','ninguém')+.0,.40)],
 'ajuda':lambda d:[('3d/vento',0,.16,4.),('3d/risca',.25,.34),('3d/cura',d*.20,.42),('3d/golpe_luz',d*.30,.28),('3d/cura',d*.44,.32),('3d/duvida',d*.80,.30),('3d/petalas_',d*.80+.45,.45),('3d/bip',d*.80+.95,.45)],   # os dois aliados de luz surgem e, no fim, a calcola
 'vendedor':lambda d:[('3d/vento',0,.16,4.),('3d/petalas_',em('vendedor','armadilha')-.20,.60),('impact',em('vendedor','armadilha')-.16,.75),('whoosh',em('vendedor','um')-.16,.34),('3d/batida',em('vendedor','largar')+.28,.50),('3d/bip',em('vendedor','largar')+.62,.45),('3d/liga',em('vendedor','apelido')-.38,.34),('3d/plim',em('vendedor','vendedor')-.06,.65),('3d/duvida',em('vendedor','super')-.05,.36)],
 'golpe-velho':_ev_golpe,
 'volta-sempre':lambda d:[('whoosh',.05,.40),('3d/tchibum',.44,.70),('3d/toc',1.02,.75),('3d/passo_gigante',em('volta-sempre','uns')+.55,.45),('3d/bota_pisa',em('volta-sempre','uns')+.15,.50),('3d/toc',em('volta-sempre','resolvia')+.35,.75),('3d/explode',em('volta-sempre','outro')-.02,.50,1.2),('whoosh',em('volta-sempre','jogou')-.05,.55),('3d/toc',em('volta-sempre','jogou')+.52,.80),('3d/sininho',em('volta-sempre','continuou')-.1,.34),('3d/duvida',em('volta-sempre','castigo'),.32)],
 'balcao':_ev_balcao,
 'nao-existe':lambda d:[('3d/liga',.05,.30),('3d/bip',.45,.30),('3d/bip',.75,.30),('3d/bip',1.05,.30),('3d/bip_erro',em('nao-existe','nada')-.02,.44),('whoosh',em('nao-existe','problema')-.22,.34),('3d/bip',em('nao-existe','não')-.05,.58),('3d/bip_erro',em('nao-existe','existir')+.12,.50),('3d/sopro',em('nao-existe','existir')+.14,.40)],
 'gaveta-esquecida':lambda d:[('3d/feira',0,.07,4.),('3d/petalas_',em('gaveta-esquecida','mas')+.20,.45),('3d/arrasta',em('gaveta-esquecida','só')-.05,.40,.8),('3d/batida',em('gaveta-esquecida','arquivos')-.10,.70),('3d/cadeados',em('gaveta-esquecida','arquivos')+.40,.40,.7),('whoosh',em('gaveta-esquecida','pra')-.10,.34),('3d/arromba',em('gaveta-esquecida','trapaceando')+.08,.70),('3d/olho',em('gaveta-esquecida','trapaceando')+.30,.40)],
 'revista':lambda d:[('3d/catraca',.40,.26,.9),('3d/plim',.32,.34)]+[('3d/bip',em('revista','mochila')+.04+.30*i,.46-.05*i) for i in range(5)]+[('3d/petalas_',em('revista','trapaceou')-.37,.60),('3d/toc',em('revista','trapaceou')+.27,.55),('3d/assobio',em('revista','ele')-.05,.55),('3d/bota_pisa',em('revista','roupa'),.20),('3d/bota_pisa',em('revista','quem'),.20)],
 'etiqueta':lambda d:[('3d/bota_pisa',.12,.24),('3d/bota_pisa',.55,.24),('3d/luz_desce',em('etiqueta','atualização')-.25,.30,1.3),('impact',em('etiqueta','atualização')+.04,.70),('3d/toc',em('etiqueta','acabou')+.24,.95),('3d/petalas_',em('etiqueta','acabou')+.42,.50),('3d/toc',em('etiqueta','passar')+.17,.95),('3d/ricochete',em('etiqueta','passar')+.17,.34),('3d/petalas_',em('etiqueta','passar')+.34,.55),('whoosh',em('etiqueta','erro')-.28,.45),('3d/carimbo',em('etiqueta','erro')+.0,1.0),('impact',em('etiqueta','erro')+.02,.85)],
 'desconfiado':lambda d:[('3d/vento',0,.20,4.),('3d/bota_pisa',.10,.22),('3d/bota_pisa',.45,.22),('3d/sininho',.80,.20),('3d/vento',em('desconfiado','depois')-.16,.42,4.6)]+[('3d/bota_pisa',em('desconfiado','depois')+.05+.42*i,.24-.02*i) for i in range(5)],
 'pode-pegar':_ev_pode}
def curvas(S,tot):
    """trilha curiosa ate a etiqueta de erro; some quando ele diz "mas pensa"; piano do presente recusado ate o camarao"""
    a=lambda c,*k:S[c][0]+em(c,*k);f=lambda c:S[c][0];z=lambda c:sum(S[c])
    T=[(0,.42),(a('jaula','não')-.05,.42),(a('jaula','não')+.05,.10),(a('jaula','seis'),.34),(z('jaula'),.40),(f('pergunta-no-ar')+.4,.30),(z('pergunta-no-ar'),.36),(a('aviso','um',1),.22),(a('aviso','trapaça')-.1,.16),(z('aviso'),.32),(f('cantinho')+.4,.30),(a('cantinho','cantinho'),.24),(a('cantinho','vazio')-.2,.06),(z('cantinho'),.10),(f('ajuda')+.4,.28),(z('ajuda'),.34),(a('vendedor','armadilha')-.1,.20),(a('vendedor','armadilha')+.1,.42),(z('vendedor'),.36),(f('golpe-velho')+.4,.34),(a('golpe-velho','jogo'),.30),(a('golpe-velho','jogo')+.35,.02),(a('golpe-velho','herói')-.3,.02),(a('golpe-velho','herói'),.30),(f('volta-sempre')+.2,.42),(z('volta-sempre'),.36)]
    T+=[(f('balcao')+.4,.28),(a('balcao','resposta')-.2,.16),(a('balcao','apaga'),.30),(a('balcao','por')-.1,.04),(z('balcao'),.10),(f('nao-existe')+.4,.30),(z('nao-existe'),.34),(f('gaveta-esquecida')+.4,.26),(a('gaveta-esquecida','pra'),.32),(z('gaveta-esquecida'),.38),(f('revista')+.4,.34),(a('revista','mochila')+.02,.12),(a('revista','ele'),.30),(z('revista'),.34),(f('etiqueta')+.4,.32),(a('etiqueta','erro')-.1,.40),(a('etiqueta','erro')+.05,.14),(z('etiqueta'),.10),(f('desconfiado')+.5,.0),(tot,0)]
    p=a('desconfiado','depois')-.35;q=tot-p;return sorted(T,key=lambda k:k[0]),[(0,0),(tot,0)],[(p,tot,[(0,.30),(3.4,.36),(a('pode-pegar','camarão',0,True)-p,.36),(a('pode-pegar','camarão',0,True)-p+.7,.46),(q-1.2,.44),(q-.04,.12)])],.03
DESC={
 'jaula':'O Donecker estica o dedo para uma calçola gigante de bolinhas num embrulho aberto. Ela brilha, apita três vezes e uma jaula cai em cima dele.',
 'pergunta-no-ar':'O olho enorme dele na lupa; ele procura armadilha na calçola com tudo que é ferramenta, ela não faz nada, e no fim apita.',
 'aviso':'Um jogador sem rosto na TV, com o relógio correndo 220 horas. No jogo, um estranho larga um presente. A tela dele vira aviso de trapaça.',
 'cantinho':'As folhas do calendário correm até 180. Sala vazia, cadeira, placa CANTINHO DOS TRAPACEIROS e um feno rolando.',
 'vendedor':'Beco: o sujeito sem rosto abre o casaco cheio de calçolas. Depois larga uma na estrada, e o crachá brilha: VENDEDOR DE CALCINHA.',
 'golpe-velho':'A câmera volta no tempo pelos castelinhos. O trapaceiro mascarado discursa como herói para cadeiras vazias, e o Donecker levanta a placa NÃO COLOU.',
 'volta-sempre':'Ele joga a calçola no poço, enterra e manda num foguete. Ela sempre volta e pousa no chapéu.',
 'balcao':'Ele toca a campainha do balcão; a resposta é um botão gigante de apagar. Atrás dele, o castelo de 220 horas perde um bloco.',
 'nao-existe':'Num laboratório, três medidores testam a calçola e não acusam nada. A etiqueta dela diz que não existe.',
 'gaveta-esquecida':'Um criador sem rosto tira a calçola do armário e esconde na gaveta de arquivos. Anos depois, o golpista arromba com um pé de cabra.',
 'revista':'Fila de revista. O guarda de pedra ilumina as mochilas; a do Donecker apita e a calçola pula. O golpista passa assobiando por trás, e o guarda nem olha.',
 'etiqueta':'Uma parede de vidro cai entre os dois. A calçola bate nela e volta na cara do golpista, duas vezes. Do céu cai uma etiqueta: ERRO.',
 'desconfiado':'Entardecer: ele cutuca o ar perto de um embrulho com o graveto, desiste e vai embora, de costas, com o vento na capa.',
 'pode-pegar':'Noite clara: ele deixa um presente para um viajante pequeno e perdido. É um camarão cozido. Os dois comem juntos, de pé, olhando a estrada.'}
MOMENTO={
 'jaula':dict(não='a jaula cai',seis='o corpo afunda e a placa fica'),
 'pergunta-no-ar':dict(nem='corte: as ferramentas',aconteceu='corte: a calçola parada',ninguém='corte: ele olha em volta',perigoso_fim='ela apita e ele some atrás do escudo'),
 'aviso':dict(elden='o nome do jogo',um_1='a câmera entra na televisão',um_2='corte: o estranho chega',presente='larga o embrulho',pegou='ele pega',pouco='corte: a tela muda',trapaça='o aviso carimba'),
 'cantinho':dict(oitenta='o calendário para em 180',você='corte: a sala vazia',cantinho='a placa desce',teve='corte: o feno passa',vazio='corte: era um espantalho',ninguém='a cabeça de palha cai'),
 'vendedor':dict(armadilha='abre o casaco',um='corte: a estrada',largar='larga a calçola',apelido='corte: o crachá',vendedor='o crachá brilha',super='corte: o Donecker reage'),
 'golpe-velho':dict(já='a câmera volta no tempo',dark='o castelo antigo',souls='som: sininho',dois='som: o embrulho na porta',um='corte: o discurso',trapaceiro='som: a capa balança',necessário='o dedo para cima',obrigar='abre os braços',jogo='som: grilos, ninguém aplaude',herói='corte: a placa NÃO COLOU',hein='som: dúvida'),
 'volta-sempre':dict(uns='corte: enterra',resolvia='ela cai de volta no chapéu',outro='corte: o foguete',jogou='sobe',continuou='corte: com ela no chapéu',castigo='som: dúvida'),
 'balcao':dict(duzentas='a placa 220 HORAS desce',pediu='toca a campainha',resposta='empurra o botão',foi='o botão para na frente dele',apaga='corte: o botão acende',começa='ele se vira para o castelo',por='corte: olhando o castelo',roupa='um bloco cai'),
 'nao-existe':dict(nada='os ponteiros desistem',problema='corte: a etiqueta',não='a etiqueta acende',existir='ela some por um instante'),
 'gaveta-esquecida':dict(mas='tira do cabide',lançamento='quase joga no lixo',só='abre a gaveta',dentro='larga lá dentro',arquivos='fecha e tranca',pra='corte: o golpista chega',trapaceando='a gaveta arrebenta'),
 'revista':dict(mochila='a mochila apita',trapaceou='a calçola pula',ele='o golpista passa por trás',roupa='som: passo dele',quem='som: passo dele'),
 'etiqueta':dict(atualização='o vidro cai',acabou='primeira batida',passar='segunda batida',meses='corte: a calçola no chão',erro='a etiqueta cai'),
 'desconfiado':dict(depois='corte: ele vai embora, de costas',aceitar='para, e a cabeça abaixa'),
 'pode-pegar':dict(alguém='corte: volta com o embrulho',presente='o embrulho toca o chão',pode='corte: o graveto e o sim com a cabeça',é='o embrulho se abre',camarão_fim='corte: os dois comendo e, depois, indo embora pela estrada')}
