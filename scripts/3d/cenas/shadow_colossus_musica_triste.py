"""O jogo que toca musica triste quando voce vence (productions/shadow-colossus-musica-triste)"""
import pecas
from objetos import *
from gigantes import *;from gigantes import _luz_g,_pedestal
# ---- 1. o gancho. A mesma queda volta em virou-gigante (de sombra) e fecha o video em sim-ou-nao
GZ=-33.;BAQUE=1.42   # onde ficam os pes de quem cai e a hora da batida
def inclina(x): return 88*max(0,min(1,(x+2.39)/3.81))**2   # graus; x = segundos no relogio do gancho (0 = primeiro quadro, BAQUE = chao)
def cam_queda(x): k=rampa(x,-1.2,BAQUE);return mix((-2.6,3.2,17.),(-3.4,3.0,16.0),k),mix((-1.6,20.,-12),(-2.6,8.0,-4),k),62
def pe_queda(x): return V(0,4.6*rampa(x,.2,BAQUE),GZ)
def gigante_cai(x,t,luz=1.,**a): return colosso(g_cai(rampa(x,-.5,1.3)),pe_queda(x),0,1.,luz,t,R=rot('x',inclina(x)),**a)
def agarrado(t,I_,k=1.,face='determinado'):
    """o Donecker atras do ombro direito do gigante, segurando na pedra"""
    p=idle(t,spine=(14,0,0),head=(-16+3*math.sin(t*9),4*math.sin(t*3),0),thighL=(40+14*math.sin(t*8),0,10),thighR=(52-14*math.sin(t*8),0,-10),shinL=(30,0,0),shinR=(20,0,0))
    q=posed(p,face,t=t*1.6,wind=1.1,back=1.5,hand=(('L',(1.7,6.0,1.9)),('R',(-1.7,6.1,1.9))),maos='garra',pulso={'L':((-.1,-.3,1),(0,-1,-.3)),'R':((.1,-.3,1),(0,-1,-.3))});return no_gigante(q[:3],I_,'tronco',(-4.9,25.4,-1.3),0,1.,(-14*k,0,0))
def cena_queda(x,t,luz=1.):
    """do comeco ao baque, com o Donecker no ombro"""
    q,I_=gigante_cai(x,t,luz);eye,at,fov=cam_queda(x);L=[campo(),q,agarrado(t,I_)]
    r=np.random.default_rng(3)
    for i in range(9):   # pedrinhas e folhas que se soltam no caminho
        y=(x+3+i*.37)%1.2;o=I_['g']('tronco',(r.uniform(-9,9),r.uniform(20,31),4))+V(r.uniform(-2,2)*y,-9*y*y,3*y);L.append(put(_seixo(),o,x*300+i*50,r.uniform(.5,1.2)))
    return L,I_,eye,at,fov
@unico
def _seixo(): m=M();rocha(m,(0,0,0),(.6,.45,.55),'x',PEDRA2,n=3,ns=6,am=.2);return static(m)
CIMA=V(0,25.8,-6.2)   # onde ele fica em pe, nas costas do gigante deitado
def s_musica(u,D,t):
    e=em_('musica');v=u-BAQUE
    if u<BAQUE+.05:
        L,I_,eye,at,fov=cena_queda(u,t);L.append(poeirao((-2.5,0,7),v+.16,130,2,1.5,1.6,grao=.75) if v>-.16 else None);o=I_['luz'];return tela(join(*L),eye,at,fov,'vale',[luza(o,1.6,t,10),(0,6,12,.55,.42,.30,14)],t=t,ext=56,cen=(0,14,-14),shake=.06+.25*rampa(u,.9,1.4))
    c1=e('até')-.12;cz=rampa(u,2.75,3.35);ap=1-rampa(u,2.7,3.5);q,I_=gigante_cai(BAQUE,t,ap);o=I_['g']('tronco',CIMA);y=o[1]
    ar=pm(idle(t,armL=(-166,0,-16),armR=(-166,0,16),foreL=(-14,0,0),foreR=(-14,0,0),spine=(-6,0,0),head=(-10,0,0)),idle(t,head=(12,0,0),spine=(7,0,0)),rampa(u,3.1,5.2));ol=rampa(u,3.1,3.35)*(1-rampa(u,4.9,5.4));a,b,c_=ar['head'];ar['head']=(a,b*.2+ol*(38*math.sin((u-3.15)*3.0)),c_);ar['bob']=ar['bob']+.35*max(0,math.sin(v*11))*(v<.85)
    f=mixe(expr('feliz'),expr('surpreso',ab=0),rampa(u,2.8,3.05));f=mixe(f,expr('triste'),rampa(u,4.0,5.0));d=posed(ar,f,(o[0],y,o[2]),0,t=t,wind=.35*(1-cz)+.06,maos=('punho','solta',rampa(u,3.1,4.2)))[:3]
    k=(u-2.2)+0*u;cf=confete(t*(.12 if u>2.75 else 1),max(0,min(.62,u-2.15))+.05*max(0,u-2.77),cz,(0,y-6,o[2]+2),150,area=(20,19,12));L=[campo(),q,d,poeirao((0,y-7,o[2]+8),v+.42,190,2,1.5,2.7,grao=.55)]
    if cf is not None:   # parado no ar; depois de 4s comeca a cair devagar
        L.append((cf[0]-V(0,2.6*max(0,u-3.9)**1.3,0),cf[1],cf[2]))
    F=[luza(I_['luz'],1.5*ap,t,10),(-3,y+9,o[2]+9,.70*(1-.6*cz),.50*(1-.45*cz),.32,13)];cl=clima('vale','vale_triste',cz)
    if u<c1: z=v/(c1-BAQUE);eye=mix((-3.6,y+2.0,o[2]+20.5),(.8,y+4.6,o[2]+16.5),sm(z));at=mix((0,y+6.6,o[2]),(0,y+6.6,o[2]),z);fov=48
    else: z=(u-c1)/(D-c1);eye=mix((8.8,2.9,15.5),(6.2,3.4,13.4),sm(z));at=mix((0,y+2.4,-3.4),(.2,y+3.2,-3.4),z);fov=54
    return tela(join(*L),eye,at,fov,cl,F,t=t,ext=56,cen=(0,8,-14),shake=.5*max(0,1-v/.55)**2)
# ---- 2. a sala de testes
@unico
def _tv(): m=M();sala_tv(m);return static(m)
EV0,AV0=V(-5.5,12,24.),V(0,11.5,-6.)
def vale_vencido(x,t,k=0,vira=0,pisca=0):
    """o gigante caido, o Donecker em cima e, la atras, outro gigante de costas que se vira"""
    q,I_=gigante_cai(BAQUE,t,0);o=I_['g']('tronco',CIMA);d=posed(idle(t,head=(10-14*k,18*k,0),spine=(6,0,0)),'triste',o,0,t=t,wind=.10)[:3];b,Ib=colosso(g_pe(t,cab=(2-6*vira,4*math.sin(t*.5)-46*vira,0),tronco=(9,-16*vira,0)),(29,-1,-66),180+146*vira,1.2,pisca,t);return [campo(),q,d,b],Ib
def _na_tela(): L,Ib=vale_vencido(0,1.);return tela(join(*L),EV0,AV0,46,'vale_triste',t=1.,ext=70,cen=(0,8,-14))
@unico
def _mosaico(): return quadro_tv(_na_tela,7.8,5.2)
def s_defeito(u,D,t):
    e=em_('defeito');c1=2.12;pv=e('passa')
    if u<c1:
        ri=1-rampa(u,.42,.62);no=rampa(u,.02,.14);z=max(0,min(1,(u-.95)/(c1-.95)))**2.2;L=[_tv(),lum(put(_mosaico(),(0,6.6,-3.33)),1.7)];bt=max(0,math.sin(u*13))*ri;R_=lambda k:pm(faz('conversa','jovem',.4,k),faz('ri','jovem',t*1.5,k),ri)
        p=R_(1);p['armR']=tuple(mix(p['armR'],(-74,0,-10),.9));p['foreR']=(-6,0,0);p['head']=(p['head'][0],p['head'][1]+60*(1-ri),0);L.append(morador('jovem',p,'feliz' if ri>.5 else 'surpreso',(-4.1,0,1.4),168,t,1.,1,maos={'R':'apontar'},voz=.7*ri,cor=('#0d0a10',.93))[0])
        p=R_(2);p['armL']=(-104-22*bt,0,6);p['foreL']=(-34+16*bt,0,0);p['head']=(-4,-58*(1-ri),0);L.append(morador('bone',p,'feliz' if ri>.5 else 'surpreso',(5.5,0,-1.2),-108,t,1.,2,maos={'L':'aberta'},voz=.7*ri,cor=('#0d0a10',.93))[0])
        w=math.sin(u*17)*no*(1-rampa(u,1.0,1.2));L.append(morador('pai',idle(t,spine=(3,0,0)),'serio',(3.45+3.*rampa(u,1.05,1.5),-1.6,16.2),180,t,1.,3,hand=('L',(3.0+.26*w,7.7,.9)),maos={'L':'um'},pulso={'L':((.42*w,1,.10),(0,0,1))},cor=('#120c12',.86))[0])
        L.append(burst((4.1,8.9,-1.7),(u*13/6.283%1)*.48,8,'#ffe0b0',int(u*3),3,.06,.3) if ri>.6 else None)
        eye=mix((-.9,8.6,24.5),(0,6.6,-3.35+2.6/math.tan(math.radians(23))),z);at=mix((.3,6.6,0),(0,6.6,-3.35),min(1,z*1.6));fl=.92+.08*math.sin(t*31);return tela(join(*L),eye,at,46,'sala',[(0,7,1.8,2.3*fl,1.9*fl,1.6*fl,9),(0,10.5,-2.5,3.2*fl,2.0*fl,1.3*fl,10),(1.5,9.5,12.,.55,.36,.24,7)],t=t,ext=20,cen=(0,6,2),shake=.10*bt*(u<.6))
    x=u-c1;z=x/(D-c1);av=e('tentando')-.25;vi=rampa(u,av,av+1.0);pi=max(0,math.sin((u-e('avisar')+.1)*7.2))**.7*float(u>e('avisar')-.1)+.45*vi;L,Ib=vale_vencido(x,t,rampa(u,pv,pv+.6),vi,min(1.6,pi));o=Ib['luz']
    k=sm(z);eye=mix(mix(EV0,(-9.5,15.5,33),k),(-7,13,25),0);at=mix(AV0,(6.4,17.0,-20),k);L.append(brilhinho(o+V(0,.4,1.),.9*min(1,pi),eye,7.,'#d8f1ff',45*z) if pi>.1 else None)
    return tela(join(*L),eye,at,46,'vale_triste',[luza(o,2.2*pi,t,18)],t=t,ext=80,cen=(0,14,-34))
# ---- 3. a terra proibida
def dupla(t,f,am=.8,vento=.35,solta_=0,segura=0,levanta=0,cabeca=None,galope=0,face=None,manca=0,rk=0):
    """o Donecker montado com a garota no colo, na sela de um cavalo que esta na origem e olha para +z. solta_ 0..1: a mao dela escapa do veu; segura 0..1: ele pega a mao"""
    c,Ic=cavalo(c_passo(f,am,manca),t=t,vento=vento,triste=.10);p=montado(t,.5*math.sin(2*f)*am)
    if cabeca is not None: p['head']=cabeca
    gk=.76;gO=V(.35,4.95,1.55);bal=.12*math.sin(2*f+.8)*am;pu=V(-2.55,mix(.9,-1.55,1-(1-solta_)**2)+.10*math.sin(t*9)*(1-solta_)*(solta_>0),mix(1.0,1.78,min(1,solta_*2))) if solta_>0 else None
    br=(pu+V(bal*.5,0,.10*bal),(.05+bal,-1,.10),(-.2,0,-1)) if solta_>0 else None;g,_=garota(t,0,vento,br,cai=2.0,larg=1.32,dobra=.75,pose='solta',levanta=levanta);g=put(g,gO,0,gk)
    mR=mix(V(-2.05,4.75,2.4),gO+(pu if pu is not None else V(0,0,0))*gk+V(-.30,.02,.50),segura);q=posed(p,face,t=t,wind=vento,back=.4*vento,hand=(('L',(1.75,5.15,2.55)),('R',tuple(mR))),maos={'L':'segurar','R':('segurar',('aberta','segurar',.62),segura)},pulso={'L':((-.5,.1,.85),(-.2,-.9,.2)),'R':(tuple(mix((.6,.25,.8),(.80,.25,.55),segura)),tuple(mix((.1,1,0),(.35,.15,-.9),segura)))})
    j=na_sela(join(q[:3],g),Ic,dy=0);hl=sela_mundo(palma(q[3],'L',.12)[0],Ic);return join(c,j,redeas(Ic,(hl,hl),t,.35)),Ic,q[3]
def s_travessia(u,D,t):
    e=em_('travessia');b1=e('cavalo')-.34;b2=e('garota')-.18
    if u<b1:   # minusculo numa ponte sem fim
        z=u/b1;zz=-26+u*5.;c,_,_=dupla(t,t*6.2,.9);L=[vale_fundo(),ponte_longa(-190,190),(c[0]+V(0,0,zz),c[1],c[2])]
        m=M()
        for i in range(9): o=V(20+i*3.1+3*u,-9+2.2*math.sin(i*1.9),-8-i*5.+6*u);w=.8*math.sin(t*9+i*1.7);[m.tri(o,o+V(.4,.4+w,s*1.5),o+V(-.5,.05,s*.4),srgb('#2f2824'),'x') for s in(-1,1)]
        L.append(static(m));eye=mix((62,9,18),(78,24,40),sm(z));at=mix((0,3,-19),(0,-9,-16),sm(z));return tela(join(*L),eye,at,54,'vale',t=t,ext=90,cen=(0,0,-14))
    zz=-20+(u-b1)*5.2;f=t*6.0;P=lambda *p:V(*p)+V(0,0,zz);ch=[vale_fundo(),ponte_longa(zz-60,zz+44)]
    if u<b2:   # de lado, com a espada nas costas
        x=u-b1;z=x/(b2-b1);h=e('espada');c,Ic,W=dupla(t,f,.9,.45,cabeca=(2,8,0));eye=mix(P(-15.5,8.2,15.5),P(-12.0,11.2,9.0),sm(z));at=mix(P(-.2,8.6,1.6),P(.1,11.0,-.2),sm(z));g=sela_mundo(W['sword'][0]@(V(0,3.1,0)@RW_.T+OW_)+W['sword'][1],Ic)+V(0,0,zz);k=rampa(u,h-.1,h+.12)*(1-rampa(u,h+.35,h+.75))
        return tela(join(*ch,(c[0]+V(0,0,zz),c[1],c[2]),brilhinho(g,k,eye,2.6,giro=90*(u-h))),eye,at,44,'vale',[(*P(-7,12,12),.60,.44,.30,15),(*g,1.2*k,1.*k,.6*k,5)],t=t,ext=26,cen=P(0,5,0))
    x=u-b2;z=x/(D-b2);lv=rampa(x,.0,.45)*(1-rampa(x,1.15,1.9));so=rampa(u,e('acorda')-.30,e('acorda')+.22);sg=rampa(u,e('coisa')-.55,e('coisa')+.10);cab=(16*rampa(x,.5,1.2)-6*rampa(u,e('trazer'),e('volta')),20*rampa(x,.5,1.2)*(1-.7*rampa(u,e('trazer'),e('volta'))),0)
    c,Ic,W=dupla(t,f,.55,.55,so,sg,lv,cab,face=mixe(expr('triste'),mixe(expr('serio'),expr('determinado'),.45),rampa(u,e('trazer')-.2,e('volta'))));eye=mix(P(-11.8,10.4,12.4),P(-8.8,9.6,11.6),sm(z));at=mix(P(-.6,8.8,1.3),P(-.8,9.35,1.5),sm(z))
    return tela(join(*ch,(c[0]+V(0,0,zz),c[1],c[2]),motes(t,30,P(0,9,3),(16,10,14),3,'#ffe6b0',.05,.5,1.6,1.)),eye,at,49,'vale',[(*P(-8,12,12),.62,.46,.34,14)],t=t,ext=22,cen=P(0,6,0))
RW_,OW_=don.RW,don.OW
# ---- 4. o acordo
def fila(t,acesas,caidas=None,tomba=None,**k):
    """as dezesseis estatuas do salao. acesas(i) = brilho; caidas(i) = segundos desde que desabou"""
    L=[];F=[]
    for i,(o,y) in enumerate(LUGAR):
        a=acesas(i);x=caidas(i) if caidas else -1;q,p=idolo(i);s=1.9;c=o+V(0,1.2*s,0);r=put(q,c,y,s);L.append(put(_pedestal(),o,y,s))
        if x>0: r=desmonta(r,x,i+3,1.1,1.2*s*.55,(2.4*(-1 if o[0]>0 else 1),0,0))
        L.append(r);pz=c+rot('y',y)@p*s
        if x<=0: b=_luz_estatua(a,t+i);L.append((b[0]@rot('y',y).T*s+pz,b[1],b[2]));F.append(luza(pz+V(-1.2*np.sign(o[0]),.6,0),.85*a,t+i,6.)) if a>.05 else None
    return L,F
def _luz_estatua(k,t):
    a,b,e=_luz_g();q=k*(1+.10*math.sin(t*3));return a*.33,b*(.12+.88*min(1,k)),np.where(e>0,np.maximum(.001,e*q),0) if k>.02 else e*0
def feixe(P,k,t,r0=2.2,r1=3.4,c=(1.,.86,.62)):
    """a voz: coluna de luz. Devolve o que vai em luz= e as luzes"""
    q=k*(1+.05*math.sin(t*7));return [(FEIXE(P[0],P[2],r0,r1),c,.17*q,50),(FEIXE(P[0],P[2],r0*.45,r1*.5),c,.14*q,26)],[(P[0],15,P[2]+2.,2.3*q,1.8*q,1.15*q,15),(P[0],4,P[2]+4,.75*q,.55*q,.36*q,9)]
def tochas(t,k=1.):
    """duas bacias de fogo na entrada do salao"""
    return [q for s in(-1,1) for q in(put(bacia((0,0,0)),(s*7.4,0,12.6),0,.8),put(fogueira(t+s,1.*k,(0,0,0),34,3+s),(s*7.4,1.5,12.6),0,.8))]
def luz_tochas(t,k=1.): return [(s*7.4,5.,12.8,2.6*k*(1+.12*math.sin(t*11+s)),1.05*k,.30*k,9) for s in(-1,1)]
def s_acordo(u,D,t):
    e=em_('acordo');b1=e('derrube')-.22;b2=e('só')-.16;b3=e('não')-.20;PD=V(0,0,-15.);g=put(garota(t,0,.05,cai=1.9,larg=2.2)[0],ALTAR)
    if u<b1:   # a luz desce
        z=u/b1;k=rampa(u,.35,1.05);L,F=fila(t,lambda i:0);X,F2=feixe(PD,k,t);q=posed(idle(t,head=(-14*k-2,0,0),spine=(-4*k,0,0)),'serio',PD,180,t=t,wind=.10+.2*k)[:3];eye=mix((2.6,5.0,-1.),(-1.6,7.4,14.),sm(z));at=mix((0,6.6,-18),(0,10.5,-20),sm(z))
        return tela(join(salao(),g,q,*L,motes(t,int(60*k),(0,10,-15),(5,18,5),4,'#e8f4ff',.05,-.5,2.2)),eye,at,52,'santuario',F2+F,luz=X,t=t,ext=34,cen=(0,8,-12))
    if u<b2:   # as dezesseis acendem, da porta para o altar
        x=u-b1;z=x/(b2-b1);h=lambda i:e('derrube')+.02+.152*i;a=lambda i:rampa(u,h(i),h(i)+.14)*(1.1+1.2*max(0,1-abs(u-h(i)-.14)/.25));L,F=fila(t,a);PZ_=[o+V(0,2.3,0)+rot('y',y)@idolo(i)[1]*1.9 for i,(o,y) in enumerate(LUGAR)];X,F2=feixe(PD,1,t);q=posed(idle(t,head=(-4,26*math.sin((u-b1)*1.7),0)),'serio',PD,180,t=t,wind=.12)[:3]
        eye=mix((0,13.0,27.0),(0,9.6,11.5),sm(z));at=mix((0,8.4,-6),(0,9.0,-22),sm(z));return tela(join(salao(),g,q,*L,*tochas(t),*[brilhinho(PZ_[i]+V(0,.3,.6),rampa(u,h(i),h(i)+.10)*(.30+.9*max(0,1-abs(u-h(i)-.1)/.22)),eye,2.0,'#d8f1ff',30*u) for i in range(16)],motes(t,50,(0,10,-15),(5,18,5),4,'#e8f4ff',.05,-.5,2.2)),eye,at,60,'santuario',F2+luz_tochas(t)+F,luz=X,t=t,ext=38,cen=(0,8,-8))
    L,F=fila(t,lambda i:1. if i>5 else 0);pr=e('preço');fa=1-.80*max(0,math.sin((u-pr+.05)*13))*(pr-.05<u<pr+.72)*(.6+.4*math.sin(u*41));X,F2=feixe(PD,fa,t,2.4,3.0)
    if u<b3:   # o preco: a luz falha; ele fecha a mao dedo por dedo
        x=u-b2;z=x/(b3-b2);h=e('garoto')-.35;up=rampa(u,h-.45,h+.05);fc=lambda j:rampa(u,h+.02+.17*j,h+.02+.17*j+.15);A=MAOS['aberta'];B=MAOS['punho'];pp=np.concatenate([np.concatenate([np.array(A[2*j:2*j+2])*(1-fc(3-j))+np.array(B[2*j:2*j+2])*fc(3-j) for j in range(4)]),mix(A[8:],B[8:],fc(4))])
        w=mixe(expr('medo',ab=0,olho=1.05),expr('determinado'),rampa(u,e('alto')+.15,e('garoto')+.1));w=mixe(expr('serio'),w,rampa(u,pr-.1,pr+.2));q=posed(idle(t,head=(-7+9*up,-5+2*up,0),spine=(2,0,0)),w,PD,0,t=t,wind=.14,hand=('R',(-1.15-.35*(1-up),3.2+3.3*up,1.4+.9*up)),maos={'R':pp},pulso={'R':((.10,1,.05),(.25,.05,1),up)})[:3]
        eye=mix((3.4,8.4,1.6),(-.9,7.9,-3.4),sm(z));at=mix((0,8.2,-15),(-.25,7.9,-15),sm(z));return tela(join(salao(),g,q,*L,motes(t,40,(0,9,-14),(6,14,6),4,'#e8f4ff',.05,-.5,2.2)),eye,at,40,'santuario',F2+F[:4]+[(3,8,-5,.55*fa,.52*fa,.52,9)],luz=X,t=t,ext=22,cen=(0,6,-14))
    x=u-b3;up=livre(x/.26);d=mix((.7,-.2,.7),(.10,1,.12),up);q=posed(idle(t,head=(-24*up,0,0),spine=(-7*up,0,0),armL=(-10,0,16)),'determinado',PD,0,t=t,wind=.5,hand=('R',tuple(mix((-1.2,4.4,1.8),(-1.35,8.7,.55),up))),sem=('sword',),maos={'R':'punho','L':'punho'},pulso={'R':cabo('R',d,(-.2,.15,1))});s_,pt_=espada_na_mao(q[3]);z=x/(D-b3);eye=mix((3.6,2.6,-3.2),(2.6,2.2,-4.4),z)
    return tela(join(salao(),g,q[:3],s_,*L,brilhinho(pt_,rampa(x,.2,.36)*(.8+.2*math.sin(t*20)),eye,1.9,giro=40*x),motes(t,80,(0,10,-14),(7,18,7),4,'#e8f4ff',.06,2.5,2.4)),eye,(-.2,9.6,-15),58,'santuario',F2+F[:4]+[(2,7,-6,.8,.75,.7,9)],luz=X,t=t,ext=22,cen=(0,7,-14),shake=.10*max(0,1-abs(x-.26)/.2))
# ---- 5. o primeiro
def terra(o,x,n=26,seed=1,s=1.):
    """torroes e capim que escorrem quando o morro levanta. x = segundos desde que comecou"""
    if x<=0: return None
    r=np.random.default_rng(seed);L=[]
    for i in range(n):
        y=x*1.25-r.uniform(0,1.3);p=V(*o)+V(r.uniform(-11,11),r.uniform(8,24),r.uniform(-3,8))*s
        if y>0: yy=max(.2,p[1]-14*y*y);L.append(put(_torrao(i%4),(p[0]*(1+.12*y),yy,p[2]+2.*y),i*50+y*200*(yy>.3),r.uniform(.6,1.7)*s))
    return join(*L) if L else None
@unico
def _torrao(i): m=M();rocha(m,(0,0,0),(.8,.6,.7),'x',(PEDRA2,'#5a4630',PEDRA,'#5a4630')[i],n=3,ns=6,am=.2,musgo=.5);return static(m)
def escalando(t,f,k=1.,**a):
    """pose de escalada: um braco puxa enquanto o outro alcanca. f = fase"""
    s=math.sin(f);c=math.cos(f);return idle(t,**{**dict(spine=(10,6*s,4*s),head=(-22,-8*s,0),thighL=(-58-26*s,0,26),thighR=(-58+26*s,0,-26),shinL=(72+18*s,0,0),shinR=(72-18*s,0,0)),**a}),(('L',(1.25,6.9+1.35*s,1.75)),('R',(-1.25,6.9-1.35*s,1.75)))
GAR={'L':((-.1,1,.15),(0,.1,1)),'R':((.1,1,.15),(0,.1,1))}
def s_escalada(u,D,t):
    e=em_('escalada');b1=e('tamanho')-.25;b2=e('você',1)-.12;b3=e('quase')-.18;b4=e('chega')+.05;h=e('acerta');b5=h-.42;GO=V(0,-1.,-34.);S=1.35
    if u<b1:   # o morro levanta
        k=rampa(u,.40,b1+.35);p=pmb(g_curva(t),g_pe(t,cab=(14,0,0),tronco=(14,0,0)),k);q,I_=colosso(p,GO,0,S,rampa(u,.95,1.35),t,morro=.95*(1-rampa(u,.7,b1+.1)));tr=.10+.30*rampa(u,.35,.7)
        d=posed(idle(t,head=(-4-22*k,0,0),spine=(3-10*k,0,0),bob=.05*math.sin(t*40)*tr*3,armL=(-10-30*k,0,14+16*k),armR=(-10-30*k,0,-14-16*k)),'surpreso',(1.6,0,3-1.8*k),172,t=t,wind=.4,back=.4)[:3];z=u/b1;eye=mix((-5.2,3.4,23),(-4.4,2.2,20),z);at=mix((0,9.5,-16),(0,21.5,-20),sm(rampa(u,.3,b1)))
        return tela(join(campo(),q,d,terra(GO,u-.45,46,1,S)),eye,at,58,'vale',[luza(I_['luz'],2.4*rampa(u,.95,1.35),t,16)],t=t,ext=62,cen=(0,14,-18),shake=tr)
    if u<b2:   # do tamanho de um predio
        x=u-b1;z=x/(b2-b1);p=pmb(g_pe(t,cab=(14,0,0),tronco=(14,0,0)),g_pe(t,cab=(22,0,0),bL=(-20,0,16),bR=(-20,0,-16)),rampa(x,0,.8));q,I_=colosso(p,GO,0,S,1,t);d=posed(idle(t,head=(-30,0,0),spine=(-8,0,0)),'surpreso',(2.2,0,-4),180,t=t,wind=.4)[:3];eye=mix((5.5,1.3,16),(8.5,1.0,13),sm(z));at=mix((0,17,-24),(0,27,-26),sm(z));o=I_['luz']
        return tela(join(campo(),q,d,terra(GO,x+1.4,40,4,S),brilhinho(o+V(0,.6,1.4),.6+.4*math.sin(t*6),eye,5.5,'#d8f1ff',30)),eye,at,66,'vale',[luza(o,2.6,t,18)],t=t,ext=66,cen=(0,18,-18),shake=.10*max(0,1-x/.4))
    if u<b3:   # pelo musgo das costas
        x=u-b2;z=x/(b3-b2);f=x*8.5;y=11.5+6.5*z;sg=rampa(u,e('segura')-.1,e('segura')+.15)*(1-rampa(u,e('firme')+.1,b3));q,I_=colosso(g_anda(t*2.0,.45,tronco=(6+6*sg*math.sin(t*9),10*sg*math.sin(t*6),0)),(0,0,0),0,1.,1,t);p,H_=escalando(t,f);d=posed(p,'determinado' if sg<.5 else 'dor',t=t,wind=.5+.6*sg,back=.6+sg,hand=H_,maos='garra',pulso=GAR)
        A=I_['g']('tronco',(1.0,y+1.5,-7.9+.16*abs(y-15)));d=no_gigante(d[:3],I_,'tronco',(1.0,y,-8.6),0,1.,(8,0,0));R=I_['R']('tronco');E=I_['g']('tronco',(1.0,y+6,-8));eye=E+V(12.5-3.*z,1.0+5.5*z,-19.5+2.5*z);return tela(join(campo(),q,d,motes(t,30,E,(14,16,10),3,'#ffe6b0',.06,-2.,1.6,1.)),eye,E+V(0,.6,0),50,'vale',[(*(E+V(6,6,-10)),.75,.55,.38,13)],t=t,ext=44,cen=tuple(E),shake=.05+.22*sg)
    if u<b4:   # quase cai: tres dedos na beirada
        x=u-b3;z=x/(b4-b3);q,I_=colosso(g_pe(t,tronco=(4+3*math.sin(t*7),6*math.sin(t*5),0)),(0,0,0),0,1.,1,t);K=I_['g']('tronco',(-6.4,30.4,-2.6));sw=16*math.sin(x*6.+.4);cai_=rampa(x,.02,.24)
        # pendurado pela mao direita; o corpo balanca em volta dela
        p=idle(t,head=(4+6*math.sin(t*5),-10,8),spine=(-4,0,8),thighL=(-26+20*math.sin(t*9),0,8),thighR=(4-20*math.sin(t*9),0,-6),shinL=(44,0,0),shinR=(36,0,0),armL=(-30-40*math.sin(t*8),0,50));q3=posed(p,expr('medo',ab=.40*max(0,1-x/.6)),t=t,wind=.8,back=.5,hand=('R',(-2.5,8.1,-1.35)),maos={'R':MAOS_3},pulso={'R':((0,1,-.35),(0,-.3,-1))});c,_=palma(q3[3],'R',.0,.62);R=rot('y',196)@rot('z',-sw*.55-6);d=((q3[0]-c)@R.T+K,q3[1],q3[2]);m=M();rocha(m,K+V(-.3,-.35,1.35),(3.4,.9,1.9),'x',PEDRA,am=.05,musgo=.4)
        [spike(m,K+V(-2.6+i*.7,.35,.3),K+V(-2.6+i*.7+.1,1.3+.2*(i%2),.1),.2,'x',srgb(MUSGO2),4,.5) for i in range(2,8)];eye=K+mix((-3.4,2.2,-12.5),(-1.2,3.2,-11.0),z);return tela(join(campo(),q,d,static(m),terra(K-V(0,14,2),x+.6,14,8,.35)),eye,K+V(-2.3,-3.0,0),50,'vale',[(*(K+V(-3,3,-6)),.85,.62,.42,10)],t=t,ext=40,cen=tuple(K-V(0,8,0)),shake=.06)
    # la em cima: sobe, levanta a espada e crava. A luz apaga
    x=u-b4;y=u-h;ap=1-rampa(u,h+.10,h+.55);q,I_=colosso(g_pe(t,cab=(-2+3*math.sin(t*4)*(y<0)+16*rampa(y,.1,D-h),4*math.sin(t*3)*(y<0),0),tronco=(4+14*rampa(y,.2,D-h),0,0)),(0,0,0),0,1.,ap*(1+.6*max(0,1-abs(y)/.25)),t);k1=rampa(x,.0,.45);k2=rampa(u,b5-.35,b5+.10);k3=rampa(u,h-.12,h+.02);o=I_['luz'];B=I_['g']('cab',(0,34.4,2.0))
    p=pm(pm(agachado(t),stance(.5,spine=(-10,0,0),head=(-4,0,0)),k1),agachado(t,.9,spine=(34,0,0),head=(-14,0,0)),k3);hl=mix(mix((-.1,4.9,1.6),(0,8.7,.5),k2),(0,4.6,2.1),k3);bl=mix(mix((-.35,.9,.5),(.1,-.75,.75),k2),(0,-1,.18),k3);d=posed(p,mixe(expr('determinado'),expr('bravo'),k2) if y<.5 else mixe(expr('bravo'),expr('surpreso',ab=.05),rampa(y,.5,.9)),B+V(0,-3.4*(1-k1),-1.6-1.0*(1-k1)),0,t=t,wind=.7,sword=(tuple(hl),tuple(bl)))[:3]
    z=x/(D-b4);eye=B+mix(mix((-6.5,4.0,15.5),(4.2,3.2,14.5),sm(z)),(3.4,5.8,17.5),rampa(y,.2,1.3));at=B+V(0,4.1+1.6*k2*(1-k3),0)
    L=[campo(),q,d,raios_azuis(o,y,t,60,1.) if y>0 else None,brilhinho(o+V(0,.3,.5),(1.3-1.3*rampa(y,.0,.4))*(y>-.05),eye,4.6,'#d8f1ff',20+80*y),motes(t,40,B+V(0,5,0),(16,14,12),3,'#ffe6b0',.06,-1.,1.6,1.)];fl=max(0,1-abs(y-.02)/.12)
    return tela(join(*L),eye,at,46,clima('vale','vale_triste',.8*rampa(y,.2,1.)),[luza(o,1.5*ap+5*fl,t,11),(*(B+V(4,8,9)),.75*(1-.4*rampa(y,.2,1)),.55,.40,13)],t=t,ext=34,cen=tuple(B),shake=.05+.35*max(0,1-abs(y-.04)/.2))
MAOS_3=np.concatenate([np.array([18,30,22,34,28,38,85,88.]),MAOS['garra'][8:]])
# ---- 6. cade a festa?
def s_festa(u,D,t):
    e=em_('festa');b1=e('só')-.18;q,I_=gigante_cai(BAQUE,t,0,morro=.95*rampa(u,e('gigante')-.4,e('música')));o=I_['g']('tronco',CIMA);y=o[1];nt=rampa(u,e('não')-.18,e('não')+.25)
    lk=34*math.sin(max(0,u-.05)*3.35)*(1-nt);p=idle(t,head=(-2+12*nt,lk,0),spine=(2+4*nt,lk*.3,0));f=mixe(expr('curioso'),expr('triste'),nt);mv=(('L',(1.45+.55*nt,3.9+1.05*nt,.9+.9*nt)),('R',(-1.45-.55*nt,3.9+1.05*nt,.9+.9*nt)));k=.15+.85*nt
    d=posed(p,f,o,0,t=t,wind=.10,hand=mv,maos=('solta','aberta',nt),pulso={'L':((.35,.1,1),(0,1,-.1),k),'R':((-.35,.1,1),(0,1,-.1),k)})[:3];L=[campo(),d,q]
    if u<b1: z=u/b1;eye=mix((-6.5,y+6.4,o[2]+13.5),(1.2,y+7.4,o[2]+12.0),sm(z));at=V(0,y+6.6,o[2]);return tela(join(*L,cinza(t,(0,y+6,o[2]),60)),eye,at,42,'vale_triste',[(-3,y+9,o[2]+9,.42,.36,.32,13)],t=t,ext=30,cen=(0,8,-10))
    x=u-b1;z=sm(x/(D-b1));g=rampa(u,e('gigante')-.1,e('música')+.4)   # o gigante vira morro: capim e flores crescem nas costas dele
    r=np.random.default_rng(12);m=M();don.rng=np.random.default_rng(2)
    for i in range(130):
        a=V(r.uniform(-7.5,7.5),r.uniform(4,31),0);h_=rampa(g*1.5,r.random()*.9,r.random()*.9+.35)
        if h_<=.03: continue
        P_=I_['g']('tronco' if a[1]>15 else 'quadril' if a[1]>12 else 'nL' if a[0]>0 else 'nR',(a[0] if a[1]>12 else math.copysign(4.2,a[0])+r.uniform(-1.5,1.5),a[1],0));top=_alto(P_[0],P_[2],q);tufo(m,(P_[0],top-.1,P_[2]),h_*r.uniform(1.2,2.6),'x',(MUSGO,MUSGO2,'#a09a4c')[i%3],4)
        if i%6==0 and h_>.7: elipsoide(m,(P_[0]+.3,top+h_*1.0,P_[2]),(.26,.26,.26),'x',srgb('#efe6d4'),3,5)
    eye=mix((3.5,y+7.5,o[2]+16),(25,23,31),z);at=mix((0,y+5.5,o[2]),(1.5,6.0,-11),z);return tela(join(*L,static(m),cinza(t,(0,12,-8),110,(50,30,50))),eye,at,mix(44,48,z),'vale_triste',[(-3,y+9,o[2]+9,.42,.36,.32,13)],t=t,ext=62,cen=(0,8,-14))
def _alto(x,z,q):
    """altura mais alta da malha q perto do ponto (x,z)"""
    c=q[0].mean(1);i=np.abs(c[:,0]-x)+np.abs(c[:,2]-z)<1.6;return c[i,1].max() if i.any() else 0

# ---- 7. a baleia do deserto
def mira(t,u,alvo,yaw,puxa,treme=0,solta_=0,face=None,o=(0,0,0),flecha=True,**k):
    """o Donecker com o arco. alvo no mundo; puxa 0..1; depois de solta_ a mao da corda vai para tras"""
    o=V(*o);d=pt(alvo,o,yaw);d=V(*d)-V(0,6.2,0);d/=np.linalg.norm(d);H_=V(.15,6.2,.2)+d*2.15+V(.55,0,0);R=align(V(0,0,1),d);tr=treme*V(.05*math.sin(t*37),.05*math.cos(t*43),0);n=V(0,0,-1.05-1.75*puxa);C_=H_+R@n+tr;C_=mix(C_,V(-1.9,6.3,-.6),solta_)
    a=math.degrees(math.atan2(d[1],math.hypot(d[0],d[2])));q=posed(idle(t,spine=(-a*.18,-16,0),head=(-a*.40,14,0),thighL=(-14,0,8),thighR=(12,0,-8)),face,tuple(o),yaw,t=t,hand=(('L',tuple(H_)),('R',tuple(C_))),maos={'L':'segurar','R':('pinca','aberta',max(solta_,.10*treme*(1+math.sin(t*31))))},pulso={'L':(tuple(d+V(0,.1,0)),(-1,0,0)),'R':(tuple(d),(0,-.2,1) if solta_<.5 else (0,0,1))},**k)
    g=palma(q[3],'L',.16,.05)[0];Rw=rot('y',yaw)@R;A_,nk=arco(g,Rw,puxa*(1-solta_),t,flecha and solta_<=.02);return join(q[:3],A_),q[3],nk,Rw
def s_baleia(u,D,t):
    e=em_('baleia');b1=e('muitos')-.18;b2=e('um')-.22;b3=e('nunca')-.24;b4=e('quem')-.30
    if u<b1:   # ele repara
        z=u/b1;k=rampa(u,e('reparar')-.5,e('reparar')-.05);q=posed(idle(t,head=(2-8*k,-22+44*k,0),spine=(3,0,0)),None,(0,0,0),0,t=t,wind=.35)[:3];return tela(join(deserto(),q,motes(t,40,(0,7,2),(18,12,12),3,'#ffe6b0',.06,.3,1.4,2.2)),mix((3.4,7.6,14.5),(1.6,8.0,11.4),sm(z)),(0,7.8,0),42,'areia',[(4,9,9,.45,.34,.22,14)],t=t,ext=26,cen=(0,5,0))
    if u<b2:   # um gigante sentado, em paz, com um passarinho no dedo
        x=u-b1;z=x/(b2-b1);p=g_senta(t,bR=(-52,0,-6),fR=(-52,0,8),mR=(12,0,0),cab=(20+3*math.sin(t*1.1),-20,-6));q,I_=colosso(p,(0,-.4,0),0,1.,1.,t);K=I_['g']('mR',(-10.0,2.9,.6));L=[campo(),q];r=np.random.default_rng(5)
        for i in range(3):
            fl=rampa(x,.15+.35*i,.9+.35*i);P_=mix(V((-16,24,-4)[i],(22,27,30)[i],(14,16,10)[i]),(K+V(0,.35,.1),I_['g']('tronco',(7.6,32.4,1.)),I_['g']('cab',(-1.4,35.2,3.0)))[i],fl)+V(0,1.2*math.sin(math.pi*fl),0);L.append(passaro(P_,t+i,1-rampa(fl,.93,1.),(20,-30,10)[i],1.15))
        eye=mix((-24,10,54),(-21,15.5,36),sm(z));at=mix((-1,14,2),(-3,16.0,4),sm(z));return tela(join(*L,motes(t,40,(0,14,12),(30,24,16),3,'#ffe6b0',.10,.3,1.6,2.)),eye,at,50,'vale',[luza(I_['luz'],1.2,t,8),(-10,24,26,.75,.55,.36,18)],t=t,ext=44,cen=(0,14,0))
    # a criatura do ceu
    f=lambda w:V(-62+24*w,60+3.*math.sin(w*1.2),-82+4.*w);x=u-b2
    if u<b3:
        z=x/(b3-b2);b_,l=baleia(t,f(x+1.2),80,.95,8*math.sin(t*.8));q=posed(idle(t,head=(-30,-20,0),spine=(-8,0,0)),'surpreso',(0,0,0),205,t=t,wind=.45,back=.3)[:3];eye=mix((5.5,1.8,15.5),(3.5,1.5,13.5),z);at=mix((-3,20,-18),(0,21,-18),sm(z));return tela(join(deserto(),b_,q),eye,at,70,'areia',[luza(l,1.5,t,10),(4,6,8,.45,.34,.22,12)],t=t,ext=80,cen=(0,20,-16))
    if u<b4:   # a sombra passa por cima dele, macia
        y=u-b3;z=y/(b4-b3);b_,l=baleia(t,(33+35*(y-.22),46,23+3*(y-.3)),82,1.,6*math.sin(t*.8));q=posed(idle(t,head=(-34*rampa(y,.1,.6),-16+30*z,0),spine=(-6,0,0)),expr('surpreso',ab=.03),(0,0,0),20,t=t,wind=.5,back=.2)[:3];eye=mix((9,17,22),(6,13,19),sm(z));return tela(join(deserto(),b_,q),eye,mix((0,4.0,-2),(0,5.2,0),z),50,'areia',[(4,9,9,.40,.30,.20,14)],t=t,ext=78,cen=(0,20,0))
    b5=em('baleia','foi',1)-.34;h=e('você')+.05
    if u<b5:   # por tras do ombro: ela segue em paz
        y=u-b4;z=y/(b5-b4);b_,l=baleia(t,V(4+9*y,47+2*math.sin(y),-66),84,.85);q,_,_,_=mira(t,u,V(6,48,-60),176,rampa(y,.0,.6),0,0,'determinado');eye=mix((-3.2,5.0,14.5),(-3.6,5.2,12.5),sm(z));return tela(join(deserto(),q,b_),eye,mix((-1.2,13.0,-6),(-1.0,13.6,-6),z),62,'areia',[(4,9,9,.45,.34,.22,14)],t=t,ext=80,cen=(0,20,-20))
    y=u-b5;z=y/(D-b5);so=rampa(u,h,h+.09);yaw=62;q,W_,nk,Rw=mira(t,u,V(40,52,24),yaw,1,1.4*(1-so),so,mixe(mixe(expr('determinado'),expr('triste',oy=.05),rampa(y,.05,.45)),expr('triste',pal=.45),so));L=[deserto(),q];v=u-h
    if v>.0: d=Rw@V(0,0,1);p_=nk+d*(v*70+1.5);L.append((lambda a:(a[0]@Rw.T+p_,a[1],a[2]))(flecha_()))
    eye=mix((-2.2,7.0,12.8),(-1.4,7.3,11.4),sm(z));at=mix((1.0,8.1,0),(.8,8.2,0),z);return tela(join(*L,motes(t,30,(0,7,2),(16,12,12),3,'#ffe6b0',.05,.3,1.4,2.2)),eye,at,44,'areia',[(-6,10,9,.50,.38,.25,14)],t=t,ext=26,cen=(0,6,0),shake=.03*max(0,1-abs(v)/.1))
def passaro(o,t,voa=1.,yaw=0,s=1.):
    """passarinho branco: voa=1 bate asas, 0 pousado"""
    m=M();c=srgb('#efe6d6');b=srgb('#c98a3a');elipsoide(m,(0,.45,0),(.34,.34,.55),'x',c,4,7);elipsoide(m,(0,.86,.42),(.25,.25,.27),'x',c,4,6);spike(m,(0,.84,.62),(0,.80,.98),.10,'x',b,4,.6);m.tri(V(-.18,.5,-.4),V(.18,.5,-.4),V(0,.55,-1.15),c*.8,'x')
    for s_ in(-1,1):
        w=voa*(.75*math.sin(t*22));box(m,(s_*.13,.93,.60),(.05,.08,.06),'x',srgb('#1a1416'));e_=V(s_*(.35+1.25*voa),.5+w*1.1+.05,-.25*voa-.35*(1-voa));m.tri(V(s_*.25,.62,.30),V(s_*.25,.55,-.45),e_,c*.9,'x');m.tri(V(s_*.25,.62,.30),e_,V(s_*(.25+.7*voa),.6+w*.4,.28*voa),c,'x')
    return put(static(m),o,yaw,s)
# ---- 8. olha pro garoto (usa parado)
def _cam_sombra(s,n,*a,**k):
    e=lambda p:em('sombra',p);u=s.u
    if u<e('quanto')-.12: z=u/e('quanto');s.giro,s.perto,s.alto=-20+14*z,.92+.10*z,(1.2,1.2)
    elif u<e('pele')-.15: z=(u-e('quanto'))/3.3;s.giro,s.perto,s.alto=26-14*z,.86,(-1.2,-1.2)
    else: z=(u-e('pele'))/3.;s.giro,s.perto,s.alto=-14+18*z,1.70+.15*z,(1.8,1.8)
def _com_sombra(s,q,F):
    u,t=s.u,s.t;en=rampa(u,.4,em('sombra','quanto')+.4);L=[q]
    for i in range(8):   # a fumaca vem do chao, dos lados e de tras, e entra no peito
        a=1.1+i*.62;P=[V(8*math.sin(a),.4,8*math.cos(a)),V(5.4*math.sin(a+.5),1.6+.5*(i%3),5.4*math.cos(a+.5)),V(2.6*math.sin(a+1.),4.2,2.4*math.cos(a+1.)),V(.2*math.sin(a),5.1,.75)];L.append(fumaca(P,t+i*3,int(20+34*en),.13,i+2,.5,larg=.35,ate=min(1,en*1.3)))
    return join(*L),F
PARADO=usa('parado',ator=_cam_sombra,com=_com_sombra)
def chifre_sombra(p,chif,o,yaw,dir_,L=1.,cor='#0a0709'):
    """a sombra dele no chao, comprida, com chifres. p: a mesma malha posada dele; dir_: para onde ela cai"""
    q=join(p[:3],chifres(p[3],chif) if chif>.02 else None);T=q[0]@rot('y',yaw).T;d=V(dir_[0],0,dir_[1]);d/=np.linalg.norm(d);n=V(-d[2],0,d[0]);w=T@n;g=d*(T[...,1:2]*L+(T@d)[...,None])+n*w[...,None]+V(o[0],.09,o[2]);return g,np.zeros_like(q[1])+srgb(cor),np.full(len(q[2]),.001)
SOL_B=dict(sun=(.62,.87,.78),sunc=(1.55,1.02,.60,.90),amb=((.12,.09,.09),(.19,.18,.25)),fog=((.36,.26,.21),.0042,(.13,.13,.20),.9),expo=1.10,bloom=.45)
def s_sombra(u,D,t):
    e=em_('sombra');b1=e('dois')-.30;b2=e('ele',1)-.18
    if u<b1: return (PARADO if hasattr(PARADO,'p') else PARADO.liga('sombra'))(u,D,t)   # cena pronta, dentro desta
    ch=rampa(u,e('chifres')-.10,e('nascer')+.30);O=V(2.4,0,5.5);yw=10;d_=(-.62,-.78)
    if u<b2:   # sol baixo: a sombra comprida no chao, e os chifres crescendo so nela
        z=(u-b1)/(b2-b1);p=posed(idle(t,head=(10+4*z,-10,0),spine=(3,0,0)),mixe(expr('triste'),expr('vazio'),.5),t=t,wind=.12,back=.1);c=tint(p[:3],'#8d8a8c',.55);L=[campo(),put(c,O,yw),chifre_sombra(p,1.9*ch,O,yw,d_,1.15)]
        for i in range(5): a=2.2+i*.8;P=[O+V(6*math.sin(a),.3,6*math.cos(a)),O+V(3.4*math.sin(a+.6),1.8,3.4*math.cos(a+.6)),O+V(0,4.9,.5)];L.append(fumaca(P,t+i*3,16,.15,i+2,.4,larg=.3))
        eye=mix((.6,44,24),(-.8,46,19),sm(z));at=mix((-.8,1.2,.8),(-1.9,0,.0),sm(z));return tela(join(*L),eye,at,mix(31,30.5,sm(z)),SOL_B,[],t=t,ext=26,cen=(-1,2,0))
    y=u-b2;z=y/(D-b2);an=rampa(u,e('continua')-.15,e('continua')+.1);zc=6.5*livre(max(0,(u-e('continua')+.15)/.95))*.6   # e continua: passa pela camera
    q=posed(pm(idle(t,head=(8*(1-an),-6*(1-an),0),spine=(3,0,0)),walk(t*1.0),an),mixe(mixe(expr('vazio'),expr('triste'),.65),expr('determinado'),an),t=t,wind=.15+.2*an);c=tint(q[:3],'#8d8a8c',.60);L=[campo(),put(c,(0,0,zc),4),chifre_sombra(q,1.9,V(0,0,zc),4,d_,1.05)]
    for i in range(5): a=1.9+i*.6;P=[V(6*math.sin(a),.6,6*math.cos(a)),V(3.4*math.sin(a+.6),3.4,3.4*math.cos(a+.6)),V(0,5.1,zc+.4)];L.append(fumaca(P,t+i*3,16,.13,i+2,.4,larg=.3))
    return tela(join(*L),mix((-3.0,7.2,14.0),(-2.0,7.5,12.2),sm(z)),mix((-.2,7.2,0),(0,7.5,0),z),44,SOL_B,[(-5,8,9,.30,.25,.24,12)],t=t,ext=26,cen=(-1,3,0))
# ---- 9. so mais um
def s_mais_um(u,D,t):
    e=em_('mais-um');b1=e('mas')-.20;b2=e('sempre')-.16;Z=lambda x:19.-28.5*(x/(e('falta',1)+.2))**1.18 if x<e('falta',1)+.2 else -9.5;zc=Z(u);an=u<e('falta',1)+.15;gz=rampa(u,.3,D-1.);vv=(Z(u+.05)-Z(u-.05))/.1
    qd=[max(.0,min([x/60 for x in range(0,int(D*60)) if Z(x/60)<o[2]-3.0-.0*i] or [99])) for i,(o,_) in enumerate(LUGAR)];qd=[a+(.10 if i%2 else 0) for i,a in enumerate(qd)];qd[14]=qd[15]=99
    L,F=fila(t,lambda i:.9 if qd[i]>u else 0,lambda i:u-qd[i]);am=min(1,abs(vv)/4.6);ol=rampa(u,e('um',1)-.75,e('um',1)-.15);p=pm(walk(-zc*1.02,am,head=(6,0,0)),idle(t,head=(8-6*ol,0,0),spine=(6,0,0)),1-am)
    q=DN(p,mixe(expr('serio'),expr('vazio'),gz),(0,0,zc),180-180*0,t=t,wind=.2) if False else None
    for i in range(16):
        x=u-qd[i];o=LUGAR[i][0];L.append(poeirao((o[0]*.95,.5,o[2]),x-.15,26,i+3,.36,1.5) if 0<x-.15<1.5 else None)
    if u<b1: z=u/b1;px=-1.6;yw=180;eye=V(-5.4+.8*z,4.6,zc-17.5+1.5*z);at=V(.9,6.4,zc+2);fv=60;fc=None   # vindo para a camera, com tudo caindo atras
    elif u<b2: z=(u-b1)/(b2-b1);px=0;yw=180;eye=V(0,12.5-1.5*z,zc+17.5);at=V(0,5.6,zc-6);fv=60;fc=None   # de cima e de tras: as duas fileiras desabam por onde ele passa
    else: x=u-b2;z=x/(D-b2);px=0;yw=180-196*rampa(u,e('falta',1)+.05,e('um',1)-.1);fc=mixe(expr('vazio'),expr('triste',ox=0,oy=.03),ol);eye=mix((-2.6,7.0,6.5),(-.6,7.7,1.6),sm(z));at=mix((0,7.4,zc-3),(0,7.7,zc),sm(z));fv=46   # a ultima. Ele para e olha para a camera
    c=tint(posed(p,fc,(px,0,zc),yw,t=t,wind=.25)[:3],'#77757c',.20+.50*gz)
    fo=[(0,14,zc+(-3 if u<b1 else 3),.95,.74,.50,13),(0,16,-26,1.2,.9,.55,14)]
    return tela(join(salao(),entrada() if u<b2 else None,c,*L,put(garota(t,0,.05,cai=1.9,larg=2.2)[0],ALTAR) if u>=b1 else None),eye,at,fv,'santuario',fo+[f for f in F if abs(f[2]-zc)<26][:12],luz=[(FEIXE(0,-29,3,5),(1.,.86,.62),.14,50)] if u>=b1 else (),t=t,ext=30,cen=(0,7,zc),shake=.05+.10*sum(max(0,1-abs(u-a-.45)/.2) for a in qd if a<90))

# ---- 10. a ponte
ZB=-12.   # onde o cavalo para, no ultimo tramo inteiro
def s_ponte(u,D,t):
    e=em_('ponte');kq=e('joga');b1=e('cavalo')-.30;b2=kq-.26;b3=e('outro')+.30;b4=e('lugar')+.20;V0=30.;zc=ZB-V0*max(0,kq-.12-u);f=u*14.
    qd=lambda z:u-(kq-.62) if z>-8 else u-(e('cai')-.24) if z>-16 else u-1.35-(z+150)/31.
    ch=lambda a,b:join(vale_fundo(),ponte_longa(a,min(b,0),qd),put(penhasco(),(0,0,0)))
    if u<b2:
        c,Ic=cavalo(c_galope(f),(0,0,zc),0,t,vento=1.1);bt=math.sin(f+.6);q=posed(montado(t,.8*bt,spine=(26+4*bt,0,0),head=(-24+3*bt,0,0)),None if u<b1 else mixe(expr('medo'),expr('determinado'),.6),t=t*1.5,wind=1.2,back=1.8,hand=(('L',(.55,4.9,2.35)),('R',(-.55,4.9,2.35))),maos='segurar',pulso={'L':((-.3,.1,.95),(-.3,-.9,.1)),'R':((.3,.1,.95),(.3,-.9,.1))});hs=[sela_mundo(palma(q[3],n,.12)[0],Ic) for n in 'LR'];L=[ch(zc-95,zc+44),c,na_sela(q[:3],Ic),redeas(Ic,hs,t,.2)]
        for i in range(7):   # poeira dos tramos que cedem
            k=qd(zc-11-8*i);L.append(poeirao((0,-1,zc-11-8*i),k-.02,18,i,.34,1.2) if 0<k<1.2 else None)
        if u<b1: z=u/b1;eye=V(-11.5+4.5*z,4.6+1.8*z,zc+18.5-2*z);at=V(.9-.6*z,7.6,zc-3);fv=52
        else: z=(u-b1)/(b2-b1);eye=V(-22+3*z,9.0-2.*z,zc+4.5+5*z);at=V(0,7.6,zc-.6);fv=48
        return tela(join(*L),eye,at,fv,'abismo',[(-8,12,zc+12,.42,.36,.32,15)],t=t,ext=34,cen=(0,2,zc-6),shake=.10+.12*rampa(u,e('desaba'),e('desaba')+.3))
    x=u-b2;kl=min(1,x/.62);yc=0;xq=u-(e('cai')-.24)
    if xq>0: yc=-13.5*xq**1.75
    cav=lambda **k:cavalo(pmb(c_lanca(kl),c_pe(t,pesc=(-14,0,0),cab=(-18,0,0)),rampa(x,.62,1.0)),(.18*yc*0,yc,ZB+.2*xq*(xq>0)),0,t,vento=.5+.5*(xq>0),R=eul(10*rampa(xq,0,1.6),0,7*rampa(xq,0,1.6)) if xq>0 else None,**k)
    if u<b3:   # o tranco: ele voa para a outra margem
        c,Ic=cav();S0=Ic['g']('corpo',SELA)+V(0,-1.6,0);g=(u-kq)/.72;gk=min(1,max(0,g));L=[ch(ZB-60,0),c]
        if g<=0: q=posed(montado(t,0,spine=(20,0,0)),'medo',t=t,wind=.8,back=.6,fala=False,hand=(('L',(.55,4.9,2.3)),('R',(-.55,4.9,2.3))),maos='segurar');L.append(na_sela(q[:3],Ic))
        else:
            pf=V(0,.0,7.);rl=rampa(u,kq+.72,b3+.15);pz=mix(S0,pf,gk)+V(0,6.4*math.sin(math.pi*gk),0)+V(.5*rl,0,3.2*rl);gira=300*gk+390*rl;C0=V(0,4.8,0);h=1.-.0*gk
            q=posed({'bob':0,'spine':(24,0,0),'head':(10,0,0),'thighL':(-70,0,12),'thighR':(-50,0,-12),'shinL':(70,0,0),'shinR':(60,0,0),'armL':(-70,0,30),'armR':(-60,0,-30),'foreL':(-40,0,0),'foreR':(-40,0,0)},'medo',t=t,wind=.9,back=.8,fala=False)[:3];L.append(xf((q[0]-C0,q[1],q[2]),rot('x',gira),pz+V(0,2.4+2.4*(1-gk)*1.,0)));L.append(poeirao((0,.2,7.5),u-kq-.70,22,5,.26,1.2))
        z=x/(b3-b2);eye=mix((10.5,5.2,15.5),(8.5,4.2,19.5),sm(z));at=mix((-.6,7.0,-9),(-.3,5.0,3.6),sm(z*1.15));return tela(join(*L),eye,at,56,'abismo',[(7,10,10,.45,.38,.33,15)],t=t,ext=34,cen=(0,2,0),shake=.22*max(0,1-abs(u-kq)/.2)+.12*max(0,1-abs(u-kq-.75)/.2))
    cc=dict(G['abismo']);cc['fog']=((.50,.47,.46),.021,(.50,.47,.46),.95);c,Ic=cav();no=V(-.9,0,3.0);es=rampa(u,b3+.05,b3+.45);fe=rampa(u,b4+.25,D-.15)
    p=agachado(t,1.,bob=-2.75,spine=(46,8,0),head=(-22,-4,0),thighR=(-20,0,-10),shinR=(112,0,0),armL=(-40,0,24),foreL=(-30,0,0));tr=.05*math.sin(t*23)*es*(1-fe);q=posed(p,mixe(expr('medo',ab=.35),expr('triste'),fe),tuple(no),180,t=t,wind=.5,back=.2,fala=False,hand=('R',(-.75+tr,6.35-.2*(1-es)-.35*fe,mix(1.6,2.45,es)-.35*fe)),maos={'R':('aberta','solta',fe)},pulso={'R':((0,-.42-.4*fe,1),(0,-1,-.42))});L=[ch(ZB-40,0),c,q[:3]];mR=palma(q[3],'R',0,.4)[0]
    for i in range(16): r=np.random.default_rng(i);a=t*.12+i;L.append(None)
    if u<b4: z=(u-b3)/(b4-b3);eye=mix((4.6,11.0,17.0),(4.0,14.0,13.0),sm(z));at=mix((-.3,5.0,-5),(-.1,-2.5,-6),sm(z));fv=54
    else: z=(u-b4)/(D-b4);eye=mR+mix((-2.2,-1.8,-6.8),(-1.6,-1.2,-5.9),sm(z));at=mR+V(-.55,1.15,.9);fv=50   # a mao vazia
    return tela(join(*L),eye,at,fv,cc,[(3,9,9,.42,.36,.32,13)],t=t,ext=30,cen=(0,-2,-4),shake=.05*(xq<.5))
# ---- 11. a redea
def s_redea(u,D,t):
    e=em_('redea');en=rampa(u,e('disse')-.25,e('você')+.15);lv=rampa(u,e('pagar')-.55,D-.12);fol=rampa(u,.1,.75)*(1-rampa(u,.85,1.45));p=pm(agachado(t,1.,bob=-1.95,spine=(12-7*fol,0,0),head=(13-8*fol,0,0)),idle(t,head=(4,0,0),spine=(4-2*fol,0,0)),lv);an=en*2*math.pi*2.2
    hL=mix((.62,5.75,1.95),(.95,4.7,1.5),lv);w=V(hL)[0] if False else V(*hL);hR=w+V(-.75,-.05,.35)*(1-en*.4)+V(.55*math.sin(an),.50*math.cos(an)-.35,.10)*(en>0)*(en<1);hR=mix(hR,(-1.25,4.3,1.0),rampa(u,e('você')+.15,e('você')+.6))
    f=mixe(mixe(expr('triste'),expr('dor',pal=.9),.55*fol),expr('serio',angL=.05,angR=.05),lv);q=posed(p,f,(0,0,3.2),180,t=t,wind=.40,back=.1,hand=(('L',tuple(hL)),('R',tuple(hR))),maos={'L':('segurar','punho',lv),'R':('pinca','solta',rampa(u,e('você')+.2,e('você')+.6))},pulso={'L':((-.75,.35,.55),(-.3,.3,-1),1-lv)})
    W=q[3];L=[vale_fundo(),penhasco(),ponte_longa(-120,-40,lambda z:-1 if z<-62 else 9),q[:3]];mL,mR=palma(W,'L',.1)[0],palma(W,'R',.12,.2)[0]
    L.append(redea_pulso(W,'L',max(.05,en),t,1.2+.5*(1-en),.17));s0=W['fore'+'L'][0]@(V(1.12,6.3,0)+rot('z',13)@V(.45,-1.75,.1))+W['foreL'][1]
    if u<e('você')+.45: L.append(tira([mix(s0,mR,i/8)-V(0,1.1*(i/8)*(1-i/8)*(1.6-en),0) for i in range(9)],.17));L.append(tira([mR+V(.12*math.sin(t*2.4-i*.8)*i/4,-.28*i*(1.5-en),0) for i in range(6)],.17));
    z=sm(u/D);eye=mix((-3.4,4.6,-8.2),(1.8,6.2,-10.4),z);at=mix((.1,4.6,3),(0,6.6,3),mix(z,lv,.6));return tela(join(*L,motes(t,40,(0,5,0),(16,12,14),5,'#d8d2cc',.06,-.2,.9,1.6)),eye,at,mix(46,47,z),'abismo',[(-4,8,-5,.75,.56,.42,12)],t=t,ext=26,cen=(0,4,6))
# ---- 12. cadeados
MESA=[(V((i-(n-1)/2)*1.62+(0),y,z),k) for k,(i,n,y,z) in enumerate([(i,5,4.86,1.05) for i in range(5)]+[(i,6,4.44,2.35) for i in range(6)]+[(i,5,3.80,3.95) for i in range(5)])]
ULT=13   # o decimo sexto: o do meio, na frente
def mini(k,o,t,luz=0,ab=0,R=None,brilha=0,eye=None):
    """miniatura com o cadeado no peito"""
    q,p=idolo(k);s=.205;b=_luz_estatua(luz,t+k);L=[put(q,(0,0,0),0,s),put(b,p*s,0,s),cadeado((0,3.05*s,2.05*s if k*3%8 not in(1,5,7) else 2.9*s),0,.36,ab)];q=join(*L)
    if R is not None: q=(q[0]@R.T,q[1],q[2])
    return q[0]+o,q[1],q[2]
def s_cadeados(u,D,t):
    e=em_('cadeados');ca=e('cai');b1=e('entende')-.30;b2=e('eram',1)-.16;b3=e('cada')-.14;b4=e('voz')+.12;ab=e('abriu')-.04;h=lambda k:ab+.030*((k*7)%16);W_=None;L=[saleta()];ti=rampa(u,ca-.02,ca+.22)**2;ul=1-rampa(u,ca+.05,ca+.30);kt=rampa(u,e('prendia')-.10,e('pedaço')-.05)
    fl=1+.10*math.sin(t*11)+.06*math.sin(t*23);F=[(-7.5,8.5,-4,2.5*fl,1.05*fl,.32*fl,9),(7.5,8.5,-4,2.4*fl,1.0*fl,.30*fl,9),(0,9,9,.62,.44,.30,9)];L+=[q for s_ in(-1,1) for q in(fogo(np.random.default_rng(4+s_).normal(0,.22,(14,3))*[1,.2,1]+[s_*8.2,6.4,-7.6],t,.55,1.7,1.2,4+s_),)]
    for o,k in MESA:
        a=(rampa(u,h(k),h(k)+.10) if u>ab-.1 else 0);R=None
        if k==ULT and u<b3+9: R=rot('z',-84*ti*(u<b2));  # tomba de lado e, no corte seguinte, ja esta de pe com a chave
        L.append(mini(k,o+V(-.35*ti*(k==ULT)*(u<b2),.30*ti*(k==ULT)*(u<b2),.25*ti*(k==ULT)*(u<b2)),t,(ul*1.1 if k==ULT else 0),a,R))
        if u>h(k): L.append(burst(o+V(0,.7,.6),u-h(k),7,'#ffd58a',k,3,.05,.4))
    if u<b2:   # o ultimo cai; ele olha de perto e entende
        z=u/b2;pe=rampa(u,b1,b1+.8);U=MESA[ULT][0];q=posed(idle(t,spine=(12+10*pe,0,0),head=(12-2*pe,0,0)),mixe(mixe(expr('serio'),expr('curioso',ox=0,oy=-.05),rampa(u,ca+.1,ca+.5)),expr('surpreso',ab=.08,olho=1.05),rampa(u,e('monstros')-.2,b2)),(0,0,-6.2 if u<b1 else -1.8),0,t=t,wind=.05);L.append(q[:3]);L.append(poeirao(U+V(0,0,-.4),u-ca-.16,14,3,.05,.9))
        y=u-b1;eye=mix(U+V(2.4,2.0,6.4),U+V(1.4,1.7,5.4),sm(u/b1)) if u<b1 else mix((1.6,7.6,11.6),(-.8,7.9,10.2),sm(y/(b2-b1)));at=U+V(.1,1.35,-.8) if u<b1 else V(0,5.7,.6);fv=46 if u<b1 else 48
    elif u<b3:   # sao cadeados
        x=u-b2;z=x/(b3-b2);eye=mix((-5.2,6.6,8.4),(2.6,6.3,8.0),sm(z));at=mix((-2.2,4.9,2.2),(1.0,4.9,2.4),sm(z));fv=40
        for o,k in MESA: g=x-.05-.5*((o[0]+4)/8);L.append(brilhinho(o+V(.18,.86,.75),max(0,1-abs(g-.12)/.20),eye,.55))
    elif u<b4:   # a chave gira no ultimo
        x=u-b3;z=x/(b4-b3);U=MESA[ULT][0];K=U+V(0,3.05*.205,2.05*.205+.12);ent=rampa(x,.0,.42);kp=K+V(0,0,1.05*(1-ent)+.42);ch_=put(chave(),(0,0,0),0,.42);R=rot('z',-90*kt);L.append(((ch_[0]-V(0,0,-.42*2.3+.42*2.3))@R.T+kp+V(0,.05,.45),ch_[1],ch_[2]));L.append(posed(idle(t,spine=(18,0,0),head=(14,0,0)),mixe(expr('serio'),expr('triste'),.4),(0,0,-1.9),0,t=t,wind=.05)[:3])
        hd=kp+V(-.25,.05,1.15);a_=antebraco_don(hd,(.55,-.05,-.85),rot('z',-90*kt)@V(1,0,0),t);L.append(a_);eye=mix(U+V(3.5,2.3,5.4),U+V(2.7,1.9,4.7),sm(z));at=K+V(-.15,.0,.75);fv=42;F.append((*(K+V(1.2,1.4,2.2)),.55,.40,.24,3))
    else:   # todos abrem: a fumaca sobe e vira uma sombra com chifres
        x=u-ab;z=(u-b4)/(D-b4);g=rampa(x,.10,1.0);q=posed(pm(idle(t,spine=(8,0,0),head=(6,0,0)),idle(t,spine=(-6,0,0),head=(-4,0,0),armL=(-20,0,20),armR=(-20,0,-20)),rampa(x,-.02,.2)),mixe(expr('serio'),expr('medo'),rampa(x,-.02,.2)),(0,0,-1.8),0,t=t,wind=.05+.35*g);L.append(q[:3])
        for i,(o,k) in enumerate(MESA):
            y=u-h(k)
            if y>0: sd=1 if o[0]>0 or(o[0]==0 and k%2) else -1;L.append(fumaca([o+V(0,.9,.2),o+V(sd*1.2,2.6,-1.5),V(sd*3.6,8.+.3*k%3,-6),V(sd*1.6,12.5,-10.2)],t+k,20,.17,k,.75,larg=.5,ate=min(1,y*1.5)))
        if g>.02: L.append(sombra_parede(g,t))
        eye=mix((1.2,6.9,14.5),(-.4,6.2,19.5),sm(min(1,z*1.15)));at=mix((0,6.6,0),(0,9.4,-2),sm(min(1,z*1.15)));fv=52
    return tela(join(*L),eye,at,fv,'taverna_',F,t=t,ext=22,cen=(0,5,0),shake=.10*max(0,1-abs(u-ab-.05)/.25))
def sombra_parede(g,t,s=2.05,z=-10.9):
    """a sombra dele na parede, enorme, com chifres e olhos acesos"""
    p=posed(idle(t*.8,armL=(-24,0,34),armR=(-24,0,-34),foreL=(-30,0,0),foreR=(-30,0,0)),'serio',t=t,wind=.6,fala=False);q=join(p[:3],chifres(p[3],1.35));T=q[0]*V(1,1,.02)*s*(.55+.45*g)*V(1,g**.6,1)+V(.3*math.sin(t*2),-1.0,z);L=[(T,np.zeros_like(q[1])+srgb('#070409'),np.full(len(q[2]),.001))]
    if g>.75: o=olhos_acesos(p[3],'serio','#d9f1ff',1.6*rampa(g,.75,1),'#4aa8ff','#050408');L.append((o[0]*V(1,1,.02)*s*(.55+.45*g)*V(1,g**.6,1)+V(.3*math.sin(t*2),-1.0,z+.25),o[1],o[2]))
    return join(*L)
def antebraco_don(p,dedo,palma_,t):
    """so o antebraco dele, para um close da mao direita"""
    q=posed(idle(0),t=t,sem=('head','hat','cape','sword','spine','hips','root','armL','foreL','handL','armR','thighL','thighR','shinL','shinR','footL','footR'),maos={'R':'pinca'});W=q[3];c,B=palma(W,'R',.18,.40,.10);f=V(*dedo);f/=np.linalg.norm(f);n=V(*palma_);n-=f*(n@f);n/=np.linalg.norm(n);th=np.cross(n,f)*-1;R=np.stack([f,n,th],1)@B.T;return (q[0]-c)@R.T+V(*p),q[1],q[2]

# ---- 13. a virada: ele vira o ultimo gigante e cai no mesmo quadro do gancho
def turma_la(t,medo_,o=(0,0,0),recua=0):
    """os homens pequenos la embaixo"""
    L=[]
    for i,(n,x,z,g) in enumerate((('jovem',-4.6,0,12),('ferreiro',4.4,1.2,-14),('pai',-7.6,-1.4,18),('touca',7.6,-.6,-22),('bone',-10.4,1.2,24),('velho',10.6,1.4,-20))):
        p=faz('medo' if (i*7+int(t*1.2))%3 else 'conversa',n,t,i);p['head']=(-30*medo_,p['head'][1]*.4,0);L.append(morador(n,p,'medo',V(*o)+V(x,0,z+recua*(.8+.15*i)),180+g,t,1.,i,cor=('#4a4348',.45))[0])
    return L
def sombra_cai(x,t,olho_=1.,k=1.):
    """a mesma queda do gigante, agora com ele: de sombra, com chifres"""
    c=rampa(x,-.5,1.3);p=idle(t,spine=(4,3,0),head=(-22-10*c,4,3),armL=(-30-80*c,0,24),armR=(-20-86*c,0,-28),foreL=(-26,0,0),foreR=(-32,0,0),thighL=(8,0,5),thighR=(-6,0,-4),shinL=(14,0,0),shinR=(8,0,0));o=pe_queda(x)*V(1,.45,1);return don_sombra(p,'triste',t,3.75,o,0,rot('x',inclina(x)),k,olho_,.62,wind=.8,back=1.2,fala=False)
def s_virou_gigante(u,D,t):
    e=em_('virou-gigante');b1=e('você',1)-.16;b2=e('vira',1)-.20;b3=e('cai')-.42;tb=e('caíam')-.02;b4=tb+.06
    if u<b1:   # a fumaca entra
        en=e('entra');k=rampa(u,en-.1,b1+.25);z=u/b1;ar=rampa(u,en-.25,en+.25);q=posed(idle(t,spine=(-14*ar,0,0),head=(-20*ar+3*math.sin(t*19)*ar,0,0),armL=(-14-26*ar,0,16+40*ar),armR=(-14-26*ar,0,-16-40*ar),bob=.10*ar*math.sin(t*23)),mixe(expr('medo'),expr('dor',ab=.4),ar),t=t,wind=.3+.8*ar,back=.6*ar,maos=('solta','garra',ar));L=[campo(),sombrio(q[:3],.88*k),chifres(q[3],.55*rampa(u,en+.35,b1))]
        for i in range(12): a=i*.5236;P=[V(15*math.sin(a),1.5+7*(i%3),15*math.cos(a)),V(9*math.sin(a+.5),3+4*(i%3),9*math.cos(a+.5)),V(3.6*math.sin(a+1.1),5.6+1.2*(i%2),3.4*math.cos(a+1.1)),V(0,5.4,.8*(1 if i%4 else -1))];L.append(fumaca(P,t*1.3+i*3,44,.17,i+2,.9,larg=.6,ate=min(1,rampa(u,-.4,en+.1)*1.3)))
        eye=mix((-3.4,6.4,17.5),(1.6,4.4,13.2),sm(z));return tela(join(*L),eye,mix((0,6.4,0),(0,6.9,0),z),50,'vale_triste',[(-6,9,9,.60,.46,.38,13)],t=t,ext=26,cen=(0,5,0),shake=.12*ar)
    gr=lambda x:1+3.0*rampa(x,b1+.05,b2+.15)
    if u<b2:   # ele cresce ate tomar o ceu; os homens recuam
        z=(u-b1)/(b2-b1);s_=gr(u);w=math.sin((u-b1)*6);p=idle(t,armL=(-10,0,22+4*w),armR=(-10,0,-22+4*w),foreL=(-24,0,0),foreR=(-24,0,0),head=(10,0,0));q,_,_=don_sombra(p,'vazio',t,s_,(0,0,-24),0,None,1.,rampa(u,e('sombra')-.3,e('sombra')+.1),.62,wind=.5,fala=False);L=[campo(),q,*turma_la(t,z,(0,0,-7),2.2*z)];r=np.random.default_rng(3)
        for i in range(8): a=i*.785;P=[V(10*math.sin(a),.5,-24+10*math.cos(a)),V(7*s_**.5*math.sin(a+1),4*s_,-24+7*s_**.5*math.cos(a+1)),V(3*s_*math.sin(a+2),8*s_,-24+3*s_*math.cos(a+2))];L.append(fumaca(P,t+i*3,30,.34,i,.8,larg=1.2))
        return tela(join(*L),mix((1.8,3.4,19),(-1.2,2.4,21.5),sm(z)),mix((0,8.0,-12),(0,19.5,-20),sm(z)),58,'vale_triste',[(0,9,14,.55,.44,.36,16)],t=t,ext=50,cen=(0,14,-14),shake=.06+.16*z)
    if u<b3:   # do alto do ombro dele: a mao enorme, os homens pequenos
        x=u-b2;z=x/(b3-b2);p=idle(t,armL=(-10,0,16),head=(18,0,0),spine=(10+3*math.sin(t*5),0,3*math.sin(t*4)));q,f,W=don_sombra(p,'vazio',t,4.,(0,0,-24),0,None,1.,0,.62,wind=.5,fala=False,hand=('R',(-.55,6.1+.18*math.sin(t*2.1),2.45)),maos={'R':('solta','aberta',.5+.5*math.sin(x*2.6))},pulso={'R':((.35,.15,1),(.1,1,-.12))},sem=('head','hat'))
        eye=f(V(1.2-.5*z,9.6,-.3));at=f(V(-.35,5.0-.4*z,3.3));L=[campo(),q,*[put(a_,(0,0,0),0,1) for a_ in turma_la(t,1,(-1.,0,-3),0)]];return tela(join(*L,motes(t,40,(0,24,-14),(30,30,20),5,'#d8d2cc',.10,-.6,.9,1.6)),eye,at,58,'vale_triste',[(0,10,4,.75,.58,.46,18),(-6,34,-4,.9,.8,.9,14)],t=t,ext=50,cen=(0,14,-14),shake=.12)
    x=u-tb+BAQUE;ol=1-rampa(u,tb+.1,tb+.9)
    if u<b4:   # o mesmo quadro do gancho
        q,_,_=sombra_cai(min(x,BAQUE),t,ol);eye,at,fov=cam_queda(x);v=x-BAQUE;L=[campo(),q,poeirao((-2.5,0,7),v+.16,130,2,1.5,1.6,grao=.75) if v>-.16 else None];r=np.random.default_rng(3)
        for i in range(9): y=(x+3+i*.37)%1.2;L.append(put(_seixo(),V(r.uniform(-9,9),24-9*y*y-14*max(0,x),-14+16*max(0,x)),x*300+i*50,r.uniform(.5,1.2)))
        return tela(join(*L),eye,at,fov,'vale_triste',[(0,6,12,.55,.44,.34,14)],t=t,ext=56,cen=(0,14,-14),shake=.06+.25*rampa(x,.9,1.4))
    # silencio. A sombra escorre para o chao e sobra so ele, do tamanho de sempre
    y=u-b4;z=y/(D-b4);k=rampa(u,b4+.35,e('você',2)-.35);q,_,_=sombra_cai(BAQUE,t,0);T=q[0]*V(1+.10*k,max(.004,1-k),1+.06*k)+V(0,.05,0);L=[campo()];mz=T.mean((0,1))
    if k<.995: L.append((T,q[1],q[2]))
    r=np.random.default_rng(4);ce=q[0].mean(1);P0=ce[r.integers(0,len(ce),260)];w_=np.clip((y*.55-r.random(260)*1.1),0,1.4);tm=.42*np.sin(np.pi*np.clip(w_/1.1,0,1));ms=[put(_cinza(),P0[i]*V(1,1-k*.9,1)+V(2.2*w_[i]*math.sin(i),9*w_[i]**1.2,1.5*w_[i]),i*37+t*60,tm[i]) for i in range(260) if tm[i]>.02];L+=ms   # ela vai embora em cinza
    dz=V(-.4,0,-6.);d=posed({'armL':(-8,0,42),'armR':(-8,0,-30),'thighL':(-4,0,8),'thighR':(-16,0,-7),'shinR':(26,0,0),'head':(-4,-36,0)},'dormindo',t=t,wind=.02,fala=False,sem=('sword',));T=d[0]@eul(-90,0,0).T;T=T-V(0,0,-5.);T=T@rot('y',112).T;T=T+V(0,1.35,0);T[...,1]=np.maximum(T[...,1],.06);L.append(tint((T+dz,d[1],d[2]),'#8a8488',.20))
    cf=confete(t*.12,.62,1,(0,-6,0),110,area=(22,22,14));L+=[(cf[0]-V(0,1.5*y,0),cf[1],cf[2]),motes(t,50,(0,8,-4),(26,18,18),5,'#d8d2cc',.08,.8,.9,1.),poeirao((0,-4,-3),y+.40,170,2,1.6,2.1,grao=.42)]
    eye=mix((-5.5,12.5,37),(.8,14.5,5.0),sm(min(1,z*1.08)));at=mix((0,6.4,-6),(-.3,.9,-6.2),sm(min(1,z*1.15)));return tela(join(*L),eye,at,mix(54,50,sm(z)),'vale_triste',[(-4,9,4,.62*k,.50*k,.42*k,13)],t=t,ext=44,cen=(0,6,-6),shake=.5*max(0,1-y/.55)**2)
@unico
def _cinza(): m=M();box(m,(0,0,0),(.5,.5,.5),'x',srgb('#15121a'));return static(m)
# ---- 14. ela acorda
def s_acorda(u,D,t):
    e=em_('acorda');b1=e('garota')-.22;b2=e('só')-.10;lz=rampa(u,e('cumpre')-.2,e('promessa')+.3);X,F=feixe(ALTAR,.35+.65*lz,t,2.8,4.6);F=[(*a[:3],a[3]*.34,a[4]*.34,a[5]*.34,a[6]) for a in F]
    if u<b1:   # a mao se mexe
        m=lambda a:.5-.5*math.cos(min(1,max(0,(u-e('cumpre')+.12-a)/.55))*2*math.pi);A,B=np.array(MAOS['aberta'],float),np.array(MAOS['aberta'],float);A[:8]+=(34,30,30,26,26,24,22,22);A[8]=13;B[8]=17;pp=A.copy()
        for j in range(4): k=m(.10*(3-j))+.55*rampa(u,e('promessa')-.05,b1);pp[2*j:2*j+2]=A[2*j:2*j+2]*(1-k)+B[2*j:2*j+2]*k
        pw=V(1.0,-.30,2.80);g,_=garota(t,0,.05,(pw,(.42,-.86,.24),(-.1,-.30,-1)),cai=1.9,larg=2.2,pose=pp);P=ALTAR+pw;z=sm(u/b1);eye=P+mix((2.6,1.9,5.6),(1.5,1.2,4.3),z);return tela(join(salao(),put(g,ALTAR),motes(t,60,(0,8,-29),(12,14,8),4,'#ffeecb',.05,-.5,2.4)),eye,P+V(.15,-.55,.1),38,'santuario',F+[(P[0]+2,P[1]+3,P[2]+5,.35*lz+.30,.29*lz+.24,.20*lz+.18,8)],luz=X,t=t,ext=20,cen=ALTAR)
    se=rampa(u,e('abre')-.45,e('olhos')+.15);ol=30*math.sin(max(0,u-e('olhos')-.1)*1.5)*rampa(u,e('olhos')+.1,e('olhos')+.5);g,_=garota(t,se,.05,None,ol,1-.35*se,cai=1.9,larg=2.2);g=put(g,ALTAR)
    if u<b2:
        z=(u-b1)/(b2-b1);eye=mix((8.6,8.6,-14.5),(6.4,7.8,-17.0),sm(z));return tela(join(salao(),g,motes(t,70,(0,9,-29),(12,16,8),4,'#ffeecb',.06,.8,2.4)),eye,mix((-1.2,5.6,-31),(-.2,6.6,-31),sm(z)),46,'santuario',F+[(5,11,-20,.50,.42,.30,12)],luz=X,t=t,ext=24,cen=ALTAR)
    # no chao, so a espada e a redea
    z=(u-b2)/(D-b2);k=sm(min(1,z*1.5));O=V(.2,0,-10.);L=[salao(),g];s_=_lamina_();R=eul(90,0,0);T=s_[0]@R.T;T=T@rot('y',62).T+O+V(-.6,.30,0);L.append((T,s_[1],s_[2]));a=np.linspace(0,1,30);P=[O+V(.4+1.5*math.cos(5.2*q)*(1-.35*q)+1.5*q,.12+.05*math.sin(9*q),1.7+.8*math.sin(5.2*q)*(1-.3*q)) for q in a];L.append(tira(P,.17))
    eye=mix((1.4,9.2,2.5),(.5,3.4,1.),k);at=mix((0,5.6,-26),(.1,.55,-14),k);X2,F2=feixe(O,.55*k,t,1.8,3.0);F2=[(*a[:3],a[3]*.4,a[4]*.4,a[5]*.4,a[6]) for a in F2];return tela(join(*L,motes(t,60,(0,8,-14),(12,14,16),4,'#ffeecb',.05,-.3,2.2)),eye,at,54,'santuario',F+F2,luz=X+X2,t=t,ext=30,cen=(0,4,-16))
from gigantes import _lamina as _lamina_
# ---- 15. ate onde voce vai (usa coragem, com a redea no pulso)
def _com_coragem(s,q,F):
    u,D,t=s.u,s.D,s.t;dx=em('coragem','deixar')-.1;ds=em('coragem','descobrir');up=rampa(u,ds-.35,D-.35);p=sitp(t,head=(4+2*math.sin(t*.8)-22*up,16*(1-up)+2,0),spine=(9-13*up,0,0),armR=(-34,0,-6),foreR=(-64+8*up,0,10));W=posed(p,'sereno',(-.9,0,-1.0),22+4*up,t=t,wind=.08)[3];return join(q,redea_pulso(W,'L',1,t,.9,.17)),F
# ---- 16. e o cavalo?
@unico
def la_fora():
    """o dia claro do lado de fora da porta"""
    m=M();c=srgb('#ffd796');m.quad(V(-26,-1,58),V(26,-1,58),V(26,40,58),V(-26,40,58),c,'x',v=0);q=static(m);q[2][:]=1.15;m=M();[box(m,(i*3.1,-.25,30.5+k*3.1),(3.02,.5,3.02),'x',srgb('#a58a62')*don.rng.uniform(.85,1.1)) for i in range(-5,6) for k in range(9)];return join(q,static(m))
def s_cavalo_volta(u,D,t):
    e=em_('cavalo-volta');b1=e('volta')-.12;ps=lambda x:mix(38.5,12.9,livre(min(1,(x+.25)/3.05))*.55+min(1,(x+.25)/3.05)*.45);zc=ps(u);an=min(1,abs(ps(u+.03)-ps(u-.03))/.06/5.5);to=rampa(u,e('mas')-.25,e('volta',1)+.05);c,Ic=cavalo(pmb(c_passo(u*8.6,.75*an,1.),c_pe(t,pesc=(26,0,0),nuca=(22,0,0),cab=(6,0,0)),rampa(u,e('mas')-.5,e('mas')+.1)),(0,0,zc),180,t,vento=.2,triste=.35*(1-to))
    DZ=2.6;fo=Ic['g']('cab',(0,9.55,7.05));w=pt(mix((-1.3,5.4,5.0),fo+V(0,-.55,-.15),to),(0,0,DZ),0);f=mixe(mixe(expr('surpreso',ab=0),expr('triste',sorr=.2),rampa(u,b1,b1+.6)),expr('feliz',baixo=.4),to);q=posed(idle(t,head=(6*to,6*(1-to),0),spine=(6*to,0,0)),f,(0,0,DZ),0,t=t,wind=.18,hand=('R',tuple(w)),maos={'R':('solta','aberta',to)},pulso={'R':((0,.55,1),(0,1,-.5),to)});L=[salao(),entrada(),la_fora(),c,q[:3],redea_pulso(q[3],'L',1,t,.8,.15),motes(t,60,(0,8,14),(14,16,22),4,'#ffe2a8',.05,.3,2.2)]
    luz_=[([V(-4.6,0,27),V(4.6,0,27),V(4.6,19.5,27),V(-4.6,19.5,27)],(1.,.72,.36),.30,60)];F=[(0,11,26,2.0,1.4,.75,13),(-5,9,-5,.42,.33,.26,12)]
    if u<b1: z=u/b1;eye=mix((-7.0,5.4,-9.5),(-6.0,5.8,-7.5),sm(z));at=mix((.9,7.6,14),(.7,7.0,14),z);fv=50
    else: z=(u-b1)/(D-b1);eye=mix((-9.8,6.0,16.),(-8.4,6.9,13.6),sm(z));at=mix((0,6.4,7.4),(0,6.9,4.9),sm(min(1,z*1.2)));fv=mix(58,50,z);F=[(0,11,24,2.2,1.55,.85,14),(-8,10,3,.62,.46,.32,13)];luz_=()
    return tela(join(*L),eye,at,fv,'santuario',F,luz=luz_,t=t,ext=30,cen=(0,6,12))
# ---- 17. sim ou nao? O morro atras deles levanta e emenda no gancho
def s_sim_ou_nao(u,D,t):
    e=em_('sim-ou-nao');tt=u-D;S_,N_=e('sim')-.10,e('não')-.10;k=rampa(u,1.5,3.4);ab=rampa(u,.35,.8);pula=tt+1.22;xg=max(tt,-2.39);p=pmb(pmb(g_curva(t),g_pe(t),k),g_cai(rampa(tt,-.5,1.3)),rampa(tt,-1.9,-.25));y0=pe_queda(tt)
    g,I_=colosso(p,y0,0,1.,rampa(u,2.3,2.8),t,R=rot('x',inclina(xg)) if tt>-2.39 else None,morro=.95*(1-rampa(u,1.7,3.1)));cor=rampa(tt,-1.25,-.15);HX=V(2.6*rampa(tt,-1.0,-.1)+15*rampa(tt,-1.0,-.05),0,1.2+5*rampa(tt,-1.,-.1));su=rampa(tt,-1.75,-1.35)
    c,Ic=cavalo(pmb(c_pe(t,pesc=(-10*su+30*(1-su),0,0),orL=(-30*su,0,0),orR=(-30*su,0,0)),c_galope(t*14),rampa(tt,-1.1,-.9)),HX+V(.3,0,0),-30+68*rampa(tt,-1.15,-.8),t,vento=.3+.6*cor);L=[campo(),g,terra((0,0,GZ),u-1.55,40,2,1.) if u<4 else None]
    if HX[0]<16: L.append(c)
    sb=max(0,1-abs(u-S_-.15)/.32);nb=max(0,1-abs(u-N_-.15)/.32);h=lambda s_,b:(s_*2.75,(6.9 if s_>0 else 7.5)+.45*b+.10*math.sin(t*3+s_),.95);A=ab*(1-rampa(tt,-1.45,-1.25));f=None if tt<-1.6 else 'surpreso'
    TX.clear()
    if pula<0:
        q=posed(montado(t,0,head=(-2-14*su,8*(sb-nb)*1.6+130*0*su,5*(nb-sb)),spine=(2,24*su,0)),f,t=t,wind=.25,hand=(('L',tuple(mix((.9,4.6,2.1),h(1,nb),A))),('R',tuple(mix((-.9,4.6,2.1),h(-1,sb),A)))),maos=('solta','aberta',A),pulso={'L':((.55,.25,.8),(0,1,-.2),max(.01,A)),'R':((-.55,.25,.8),(0,1,-.2),max(.01,A))});L+=[na_sela(q[:3],Ic,giro=0),na_sela(redea_pulso(q[3],'L',1,t,.7,.15),Ic)]
        for s_,n,nm in((-1,'R','SIM'),(1,'L','NÃO')): TX.append((sela_mundo(palma(q[3],n,.9)[0]+V(0,1.15,0),Ic),nm,rampa(u,S_-.02,S_+.12)*A if s_<0 else rampa(u,N_-.02,N_+.12)*A,sb if s_<0 else nb))
    else:   # e la vai ele de novo: pula para o ombro
        w=min(1,pula/1.14);S0=sela_mundo((0,0,0),Ic)*0+V(.5,4.1,1.);A0=agarrado(t,I_)
        if w>=1: L.append(A0)
        else:
            q=posed(idle(t,armL=(-150,0,-10),armR=(-150,0,10),thighL=(-60*(1-w)+20,0,8),thighR=(10,0,-8),shinL=(60*(1-w)+20,0,0),shinR=(40,0,0),spine=(8,0,0)),'determinado',t=t*1.6,wind=1.1,back=1.4)[:3];E_=I_['g']('tronco',(-4.9,25.4,-1.3));P=mix(S0,E_,w)+V(0,9*math.sin(math.pi*w)*(1-.3*w),0);L.append((q[0]@(rot('y',180*(1-rampa(w,.55,.95)))@rot('x',14*(1-w))).T+P,q[1],q[2]))
    z=sm(min(1,u/2.4));c0=mix((-3.4,7.6,24.),(.6,8.6,21.5),z);a0=mix((.2,10.4,0),(0,11.8,0),z);e1,a1,fv=cam_queda(0);m_=rampa(tt,-1.55,-.03);eye=mix(c0,e1,m_);at=mix(a0,a1,m_);fo_=mix(50,fv,m_);TX_CAM[:]=[eye,at,fo_];esc=1-.35*su*(1-rampa(tt,-.6,-.05))
    o=I_['luz'];F=[luza(o,1.6*rampa(u,2.3,2.8),t,10),(-4*(1-m_),mix(11,6,m_),mix(13,12,m_),.62*esc,.47*esc,.33*esc,14)];return tela(join(*L),eye,at,fo_,'vale',F,t=t,ext=56,cen=(0,14,-14),shake=.05*rampa(u,1.5,2.)+.10*su*(1-m_)+.06*m_)
TX=[];TX_CAM=[]

SC={'musica':s_musica,'defeito':s_defeito,'travessia':s_travessia,'acordo':s_acordo,'escalada':s_escalada,'festa':s_festa,'baleia':s_baleia,'sombra':s_sombra,'mais-um':s_mais_um,'ponte':s_ponte,'redea':s_redea,'cadeados':s_cadeados,
 'virou-gigante':s_virou_gigante,'acorda':s_acorda,'ate-onde':usa('coragem',com=_com_coragem,deixar='perder',descobrir='enxergar',giro=-10,perto=1.06),'cavalo-volta':s_cavalo_volta,'sim-ou-nao':s_sim_ou_nao}
EMO={'musica':'surpreso triste','defeito':'serio','travessia':'triste serio','acordo':'serio serio determinado','escalada':'surpreso surpreso determinado','festa':'curioso curioso triste','baleia':'curioso serio triste','sombra':'triste triste vazio vazio vazio triste','mais-um':'determinado curioso serio',
 'ponte':'determinado medo triste','redea':'triste serio','cadeados':'serio curioso surpreso serio','virou-gigante':'medo','acorda':'neutro','ate-onde':'sereno','cavalo-volta':'feliz','sim-ou-nao':'curioso serio confiante'}
def titulos(a,name,u,D,t):
    if name not in SC: return a
    im=a.astype(np.float32);e=em_(name)
    if name=='musica':
        x=u-BAQUE-.02;k=rampa(u,2.75,3.35);c=tuple(np.array((255,206,96))*(1-k)+np.array((128,124,130))*k)
        im=bate(im,'VENCEU',255,182,x,c,1-rampa(u,3.35,4.0),e0=1.3);im=rasga(im,max(0,1-abs(u-e('defeito')-.22)/.30)*.9+.55*rampa(u,D-.35,D-.05),t)
    if name=='defeito':
        x=u-e('shadow')+.05;al=1-rampa(u,e('história')-.30,e('história')+.05)
        if x>0 and al>.01: im=brasa_txt(brasa_txt(brasa_txt(im,'SHADOW',985,178,t,min(1,x/.3),max(0,1-x/.5),al),'OF THE',1095,76,t,min(1,max(0,x-.35)/.2),0,al),'COLOSSUS',1205,158,t,min(1,max(0,u-e('colossus')+.05)/.3),max(0,1-abs(u-e('colossus')-.1)/.4),al)
    if name=='acordo':
        x=u-e('derrube')-.02;i=int(min(15,x/.152)) if x>0 else -1;f=e('só')-.30
        if i>=0 and u<f+.2: im=bate(im,str(i+1),290,330 if i<15 else 400,x-.152*i+.03,(190,226,255) if i<15 else (255,206,96),1-rampa(u,f,f+.18),e0=.35 if i<15 else .8)
    if name=='mais-um':
        f=em('mais-um','sempre')-.22
        for x,al in((u-e('falta')+.05,1-rampa(u,f,f+.15)),(u-em('mais-um','um',1)+.05,1)): im=bate(im,'15 / 16',255,190,x,(190,226,255),al,e0=.7)
    if name=='sim-ou-nao':
        for P,n,al,b_ in TX: im=nome_no(im,TX_CAM,P,n,96+30*b_,al)
    return np.clip(im,0,255).astype(np.uint8)
# ---- som. O lamento (a melodia triste) e nosso: sons.py. Nas entradas dele a trilha some
CORTE=.22
_L16=[em('acordo','derrube')+.02+.152*i for i in range(16)]
EV={
 'musica':lambda d:[('3d/colosso_geme',0,.75,1.5),('3d/vento',0,.35,1.3),('whoosh',1.02,.75),('3d/tomba',BAQUE-.03,1.25),('impact',BAQUE,.95),('3d/fanfarra',1.62,.62),('3d/confete_',2.12,.75),('3d/apaga',2.78,.55),('3d/lamento_curto',3.05,.57),('3d/desliga',em('musica','defeito')+.02,.30,.5),('3d/liga',d-.32,.35)],
 'defeito':lambda d:[('3d/feira',.10,.14,.9),('3d/toc',.55,.55),('3d/toc',.75,.5),('3d/sobe',em('defeito','shadow')-.05,.55),('3d/explode',em('defeito','colossus')-.06,.55),('whoosh',em('defeito','história')-.30,.50),('3d/colosso_geme',em('defeito','tentando')-.20,.42,2.2)],
 'travessia':lambda d:[('3d/vento',0,.45,6.),('3d/casco_manco',.15,.18,3.),('whoosh',em('travessia','garota')-.30,.40),('3d/vento',em('travessia','ele')-.3,.30,2.8)],
 'acordo':lambda d:[('3d/luz_desce',.30,.80)]+[('3d/toc',x,.22) for x in _L16]+[('3d/sobe',_L16[0]-.1,.35),('impact',_L16[15],.55),('3d/coracao',em('acordo','preço')-.05,.5),('blade',em('acordo','não')-.10,.85),('3d/cura',em('acordo','importa')-.05,.22)],
 'escalada':lambda d:[('3d/ruir',.05,.85),('3d/colosso_geme',em('escalada','primeiro')-.25,1.0),('3d/passo_gigante',em('escalada','tamanho')-.1,.95),('3d/passo_gigante',em('escalada','prédio')+.05,1.0),('3d/corrida',em('escalada','escala')-.1,.35,1.2),('3d/racha',em('escalada','quase')-.12,.75),('3d/coracao',em('escalada','cai')-.05,.8),('riser',em('escalada','chega')-.2,.42),('blade',em('escalada','acerta')-.18,.7),('3d/golpe_luz',em('escalada','acerta')+.02,1.05),('3d/colosso_geme',em('escalada','acerta')+.25,.5)],
 'festa':lambda d:[('3d/vento',0,.42,5.),('3d/grilos',.75,.30),('3d/lamento_curto',em('festa','não')-.10,.58)],
 'baleia':lambda d:[('3d/vento',.2,.35,5.),('3d/colosso_geme',em('baleia','muitos')-.2,.28,2.6),('3d/baleia',em('baleia','um')-.35,.80),('3d/vento',em('baleia','deserto')-.2,.45,3.),('3d/corrente',em('baleia','atrás')+.10,.20,.6),('3d/baleia',em('baleia','foi',1)-.6,.38,1.2),('3d/flecha',em('baleia','você')+.05,1.0)],
 'sombra':lambda d:[('3d/vento',0,.28,6.),('3d/fumaca_',em('sombra','gigantes')-1.0,.60),('3d/fumaca_',em('sombra','escuro')-.6,.55),('3d/coracao',em('sombra','cor')-.1,.65),('3d/coracao',em('sombra','cabelo')+.2,.70),('whoosh',em('sombra','dois')-.40,.45),('3d/racha',em('sombra','nascer')-1.1,.45),('3d/olho',em('sombra','nascer')-.7,.50),('3d/coracao',em('sombra','perdendo'),.55),('3d/passo_gigante',em('sombra','continua')+.05,.35)],
 'mais-um':lambda d:[('3d/pedra_cai',x,v) for x,v in((.25,.55),(.85,.6),(1.35,.7),(1.85,.75),(2.35,.8),(2.75,.85),(3.15,.9),(3.5,.9),(3.8,.95),(4.1,.95),(4.35,1.),(4.6,1.))]+[('3d/coracao',em('mais-um','um',1)-.65,.7),('impact',em('mais-um','um',1)-.03,.55)],
 'ponte':lambda d:[('3d/galope',0,1.0),('3d/galope',2.58,.95,2.35),('3d/ruir',.4,.8),('3d/tomba',em('ponte','desaba')-.05,.85),('3d/ruir',em('ponte','carregou'),.7),('3d/relincho',em('ponte','joga')-.35,.85),('whoosh',em('ponte','joga')-.05,.8),('3d/batida',em('ponte','joga')+.70,.8),('3d/ruir',em('ponte','cai')-.25,.75),('3d/relincho',em('ponte','cai')+.10,.28),('3d/vento',em('ponte','cai')+.2,.5,2.)],
 'redea':lambda d:[('3d/vento',0,.50,5.),('3d/corrente',em('redea','disse')-.1,.16,1.3),('3d/batida',em('redea','pagar')-.1,.30)],
 'cadeados':lambda d:[('3d/golpe_luz',em('cadeados','cai')-.05,.60),('3d/lata',em('cadeados','cai')+.12,.28),('3d/toc',em('cadeados','cai')+.17,.6),('3d/duvida',em('cadeados','entende')-.1,.20),('3d/cura',em('cadeados','cadeados')-.05,.32),('3d/chave',em('cadeados','prendia')-.55,.90),('3d/cadeados',em('cadeados','abriu')-.04,1.1),('3d/fumaca_',em('cadeados','abriu')-.3,.8),('3d/olho',em('cadeados','todos')-.05,.95)],
 'virou-gigante':lambda d:[('3d/fumaca_',.05,1.0),('3d/coracao',.9,.8),('3d/turba',em('virou-gigante','cresce')-.3,.24,2.2),('3d/olho',em('virou-gigante','cresce')-.1,.95),('3d/passo_gigante',em('virou-gigante','gigante')-.1,1.),('3d/colosso_geme',em('virou-gigante','cai')-.25,1.),('whoosh',em('virou-gigante','caíam')-.42,.75),('3d/tomba',em('virou-gigante','caíam')-.05,1.25),('impact',em('virou-gigante','caíam')-.02,.9),('3d/lamento',em('virou-gigante','vez')-.05,.50)],
 'acorda':lambda d:[('3d/luz_desce',.25,.30),('3d/cura',em('acorda','olhos')-.3,.22)],
 'ate-onde':lambda d:[('3d/apaga',em('ate-onde','enxergar')-.4,.35)],
 'cavalo-volta':lambda d:[('3d/casco_manco',.05,.85,3.1),('3d/relincho',em('cavalo-volta','ele')-.25,.38),('3d/lamento_alegre',em('cavalo-volta','volta')-.10,.90),('3d/bufada',em('cavalo-volta','volta',1)+.0,.5)],
 'sim-ou-nao':lambda d:[('3d/ruir',1.35,.75),('3d/toc',em('sim-ou-nao','sim')-.05,.6),('3d/toc',em('sim-ou-nao','não')-.05,.6),('3d/colosso_geme',2.1,.55),('3d/relincho',d-1.75,.40),('whoosh',d-1.22,.65),('3d/galope',d-1.0,.5,.95),('riser',d-1.1,.30)]}
def curvas(S,tot):
    """a trilha some no baque do gancho e sempre que o lamento toca; volta para as cenas de acao"""
    a=lambda c,*k:S[c][0]+em(c,*k);f=lambda c:S[c][0];z=lambda c:sum(S[c]);tr=[(0,.46),(1.36,.50),(1.44,.02),(z('musica')-.3,.02),(f('defeito')+.5,.34),(a('defeito','shadow'),.52),(z('defeito')-.3,.46),(f('travessia')+.5,.44),(a('travessia','ele'),.40),(f('acordo')+.4,.30),(a('acordo','dezesseis'),.50),(a('acordo','preço'),.30),(z('acordo')-.2,.55)]
    tr+=[(f('escalada')+.5,.56),(a('escalada','prédio'),.68),(a('escalada','chega'),.72),(a('escalada','acerta')-.1,.70),(a('escalada','acerta')+.08,.03),(z('festa')+.6,.02),(a('baleia','muitos'),.30),(a('baleia','deserto'),.36),(a('baleia','você')-.3,.12),(z('baleia'),.10),(f('sombra')+1.2,.40),(a('sombra','nascer'),.52),(a('sombra','ele',1),.36),(f('mais-um')+.3,.50),(a('mais-um','falta',1)-.2,.62),(a('mais-um','um',1)-.1,.10)]
    tr+=[(f('ponte')+.1,.66),(a('ponte','joga'),.70),(a('ponte','cai')-.25,.60),(a('ponte','cai')+.05,.05),(z('redea')-1.4,.10),(z('redea'),.34),(f('cadeados')+.6,.34),(a('cadeados','eram',1),.44),(a('cadeados','abriu')-.25,.30),(a('cadeados','abriu')+.1,.62),(f('virou-gigante')+.5,.56),(a('virou-gigante','gigante'),.70),(a('virou-gigante','caíam')-.05,.66),(a('virou-gigante','caíam')+.02,.0),(a('ate-onde','pergunta'),.0),(a('ate-onde','onde'),.22),(z('ate-onde')-.5,.24),(f('cavalo-volta')+.3,.03),(a('sim-ou-nao','dezesseis'),.03),(a('sim-ou-nao','escreve'),.44),(tot-.05,.46)]
    fo=[(0,0),(f('acordo'),0),(f('acordo')+.5,.10),(z('acordo'),.0),(f('cadeados'),.0),(f('cadeados')+.3,.22),(z('cadeados')-.2,.20),(z('cadeados'),.0),(f('ate-onde')-.05,.0),(f('ate-onde')+.3,.62),(a('ate-onde','enxergar'),.30),(z('ate-onde'),.0),(tot,.0)]
    return sorted(tr,key=lambda p:p[0]),fo,[],.03
DESC={'musica':'Um gigante de pedra cai na direção da câmera com o Donecker no ombro. VENCEU bate, o confete dourado para no ar e fica cinza, e ele procura a festa em volta.','defeito':'Três silhuetas na frente de uma televisão: duas riem e apontam, a terceira faz que não com o dedo. A câmera entra na tela e, no vale, outro gigante se vira.',
 'travessia':'Uma ponte enorme num vale vazio, ele minúsculo a cavalo. De perto, leva alguém coberto por um véu; o vento levanta o pano, a mão aparece e ele segura.','acordo':'Salão com dezesseis estátuas. Um feixe de luz desce sobre ele, as estátuas acendem contando de 1 a 16, ele fecha a mão dedo por dedo e ergue a espada.',
 'escalada':'O morro se levanta e era um gigante. Ele escala pelo musgo, fica pendurado por três dedos, sobe e crava a espada no ponto de luz, que apaga.','festa':'Silêncio. Ele olha para os dois lados, abre as mãos vazias, e o gigante caído vai virando morro com grama.',
 'baleia':'Um gigante sentado deixa os passarinhos pousarem nele. No deserto, uma baleia de pedra voa em paz, a sombra dela passa por cima dele, e ele puxa o arco, treme e solta.','sombra':'Ele perde a cor enquanto a fumaça escura entra. Visto de cima, a sombra dele no chão ganha dois chifres. Depois ele fecha a cara e segue.',
 'mais-um':'Corredor de estátuas que desabam por onde ele passa. O placar mostra 15 / 16, e ele se vira para a câmera, já cinza.','ponte':'Galope numa ponte que cai atrás dele. O cavalo o joga para a outra margem e cai na neblina, visto de cima. A mão dele não alcança.',
 'redea':'De joelhos na beirada, ele enrola um pedaço de rédea no pulso e se levanta.','cadeados':'Dezesseis miniaturas de gigante numa mesa, cada uma com um cadeado no peito. Ele gira a chave, todos abrem, e uma sombra com chifres cresce na parede.',
 'virou-gigante':'A fumaça entra nele, ele cresce até os homens ficarem pequenos e cai no mesmo quadro do gancho. A sombra escorre para o chão e sobra ele, do tamanho de sempre.','acorda':'Close na mão da garota: os dedos se mexem. Ela se senta coberta pelo véu, e no chão do salão só ficaram a espada e a rédea.',
 'cavalo-volta':'Porta do salão contra a luz, e o cavalo entra mancando. Ele encosta o focinho na mão do Donecker.','sim-ou-nao':'Montado no cavalo, ele oferece SIM numa mão e NÃO na outra. O morro atrás se levanta, ele pula para o ombro do gigante, e emenda no gancho.'}
MOMENTO={
 'musica':dict(até='corte: visto de baixo, em cima do gigante',defeito='a imagem falha, como televisão com defeito'),
 'defeito':dict(shadow='a câmera entra na televisão e entra a primeira palavra',colossus='última palavra em brasa',passa='a câmera começa a chegar perto dele',história='o texto some',tentando='o gigante de trás se vira',avisar='o ponto de luz pisca'),
 'travessia':dict(cavalo='corte: de perto',espada='a espada brilha',garota='corte: a câmera olha para o véu',acorda='o vento levanta o véu e a mão aparece',ele='ele segura a mão dela',coisa='a câmera chega perto',trazer='olhar decidido',volta='fim do movimento da câmera'),
 'acordo':dict(derrube='corte: as estátuas acendem, uma a cada 0,15 s, com o número',só='corte: o rosto dele',preço='olhos arregalados',alto='ele olha a própria mão',garoto='os dedos fecham, um por um',não='corte: ergue a espada',importa='a ponta da espada brilha'),
 'escalada':dict(primeiro='o morro se levanta',tamanho='o gigante termina de ficar de pé',prédio='corte: de baixo, ele minúsculo',você_1='corte: escalando pelo musgo',escala='sobe a primeira vez',segura='o gigante balança',firme='ele se agarra',quase='corte: pendurado por três dedos',cai='quase solta',chega='corte: chega ao ponto de luz e ergue a espada',acerta='o golpe: a luz explode e apaga'),
 'festa':dict(não='abre as mãos vazias e começa o lamento',só='a câmera se afasta',gigante='aparece o gigante caído',música='fim do afastamento'),
 'baleia':dict(reparar='ele vira o rosto',muitos='corte: o gigante sentado e os passarinhos',um='corte: a baleia no céu',deserto='a baleia chama',nunca='corte: a sombra passa por cima dele',quem='corte: de costas, ele pega o arco',atrás='a corda começa a esticar',foi_1='corte: o rosto, os dedos tremendo',você='solta a flecha'),
 'sombra':dict(quanto='a câmera vai para o outro lado',gigantes='só o som: fumaça',escuro='só o som: fumaça',cor='só o som: coração',cabelo='só o som: coração',dois='corte: visto de cima, com a sombra no chão',chifres='os chifres começam a crescer na sombra',nascer='os chifres terminam de crescer',ele_1='corte: o rosto dele',perdendo='só o som: coração',continua='fecha a cara e anda'),
 'mais-um':dict(mas='corte: por trás, as duas fileiras caindo',falta='entra o placar',sempre='corte: de perto, o placar some',falta_1='ele começa a se virar',um_1='olha para a câmera e o placar volta'),
 'ponte':dict(desaba='a ponte cai logo atrás',cavalo='corte: de lado',carregou='só o som: pedras',joga='corte: o cavalo empina e ele voa',outro='corte: a beirada vista de cima',cai='o último pedaço cede e o cavalo cai na neblina',lugar='corte: a mão vazia fecha'),
 'redea':dict(disse='começa a enrolar a rédea',você='termina de enrolar',pagar='ele se levanta'),
 'cadeados':dict(cai='o décimo sexto tomba e a luz dele apaga',entende='corte: ele chega perto',monstros='olhar de surpresa',eram_1='corte: os cadeados brilham',cadeados='só o som: brilho',cada='corte: a chave no último cadeado',prendia='a chave gira',pedaço='a chave termina de girar',voz='corte: a mesa inteira',abriu='os dezesseis abrem',todos='só o som: a sombra acorda'),
 'virou-gigante':dict(entra='a fumaça entra no peito e ele escurece',você_1='corte: visto do chão, atrás dos homens',cresce='só o som: a multidão',sombra='os olhos acendem',vira_1='corte: do alto, a mão enorme',gigante='só o som: um passo',cai='corte: o mesmo quadro do gancho',caíam='o baque, e a sombra começa a escorrer',vez='começa o lamento inteiro',você_2='a sombra termina de sumir'),
 'acorda':dict(cumpre='os dedos se mexem',promessa='a luz aumenta',garota='corte: ela inteira',abre='ela começa a se sentar',olhos='sentada, olha em volta',só='corte: a câmera desce até a espada e a rédea'),
 'cavalo-volta':dict(ele='só o som: relincho ao longe',volta='corte: de lado, e começa a melodia em tom alegre',mas='ele estende a mão e sorri',volta_1='o focinho encosta na mão'),
 'sim-ou-nao':dict(sim='SIM na mão direita',não='NÃO na mão esquerda')}
