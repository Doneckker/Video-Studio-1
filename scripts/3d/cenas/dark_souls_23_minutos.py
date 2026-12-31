"""Dark Souls: consertado em 23 minutos (productions/dark-souls-23-minutos)
O embacado: o mundo do jogo aparece em blocos grandes ate a linha de luz passar. emb() e varre() trabalham na imagem pronta."""
import pecas,cv2
from pecas import _em
from moderno import *
from moderno import _bolso
from presentes import *
from povo import vive,corre,agachado,rumo,morador
from gigantes import cabo,poeirao,brilhinho,cadeado,espada_na_mao,quadro_tv
from objetos import bate
from pistas import confetinho,rolo,papeis_ar
import povo
from truques import placa_m,_texto
from duelo import abre_visao,no_chapeu,chapeu
from lugares import _palco,pano,cadeira,abajur,tampo,chao
from cenas.dark_souls_2_elevador import dk,pega,bolas,bafos
J_=lambda *a:join(*[q for q in a if q is not None])
FILL=lambda x,y,z,k=1.,r=16:(x,y,z,.80*k,.70*k,.58*k,r)
D3=lambda g:V(math.sin(math.radians(g)),0,math.cos(math.radians(g)))
G.update(
 castelo_=dict(sun=(-.50,.55,.62),sunc=(1.05,.86,.62,.9),amb=((.115,.105,.12),(.21,.22,.30)),fog=((.47,.38,.34),.0075,(.20,.24,.36),.92),expo=1.14,bloom=.42),
 alvorada=dict(sun=(.62,.30,-.42),sunc=(1.25,.74,.40,.95),amb=((.115,.095,.115),(.23,.20,.27)),fog=((.96,.55,.33),.0072,(.47,.34,.42),.95),expo=1.08,bloom=.55),
 noite23=dict(sun=(.3,.8,.6),sunc=(.30,.29,.40,.6),amb=((.075,.065,.085),(.13,.125,.19)),fog=((.05,.045,.07),.008,(.03,.028,.045),.85),expo=1.30,bloom=.55),
 sala23=dict(sun=(.3,.8,.6),sunc=(.42,.38,.42,.6),amb=((.12,.10,.11),(.20,.18,.23)),fog=((.07,.06,.08),.006,(.03,.028,.045),.85),expo=1.34,bloom=.5),
 breu23=dict(sun=(.3,.8,.5),sunc=(.16,.15,.20,.5),amb=((.045,.036,.045),(.075,.068,.10)),fog=((.030,.022,.034),.017,(.014,.011,.020),.9),expo=1.34,bloom=.6),
 teatro=dict(sun=(-.35,.75,.65),sunc=(.52,.42,.34,.6),amb=((.085,.065,.07),(.15,.125,.15)),fog=((.07,.04,.045),.009,(.03,.022,.03),.9),expo=1.30,bloom=.55))
# ---- o embacado e a linha de luz
def emb(im,n=46,nit=()):
    """a imagem em blocos de n pontos (na largura de 1080). nit: [(x,y,raio,bloco)] em pontos da tela, com blocos menores (0: nitido), para rosto e textos"""
    H,W=im.shape[:2];k=W/1080
    def f(b): b=max(1.,b*k);w,h=max(2,round(W/b)),max(2,round(H/b));return cv2.resize(cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA),(W,H),interpolation=cv2.INTER_NEAREST),w,h
    o,w,h=f(n);o=o.copy()
    for x,y,r,b in nit:
        X,Y=np.meshgrid((np.arange(w)+.5)*W/w,(np.arange(h)+.5)*H/h);m=cv2.resize(((X-x)**2+(Y-y)**2<r*r).astype(np.uint8),(W,H),interpolation=cv2.INTER_NEAREST)>0;o[m]=(im if b<=0 else f(b)[0])[m]
    return o
def varre(im,x,n=46,nit=(),cor=(255,226,160)):
    """a linha de luz na posicao x (0 a esquerda, 1 a direita): atras dela tudo nitido, na frente em blocos"""
    if x>=1.12: return im
    H,W=im.shape[:2];o=emb(im,n,nit) if x<1 else im
    if x<=-.08: return o
    X=(np.arange(W)+.5)/W;o=np.where((X<x)[None,:,None],im,o).astype(np.float32);g=(np.exp(-((X-x)/.008)**2)*.95+np.exp(-((X-x)/.05)**2)*.42)[None,:,None];return np.clip(o+(255-o)*g*np.array(cor,np.float32)/255*1.15,0,255).astype(np.uint8)
def rosto_em(W,cam_,r=1.9,b=15): p=W['head'][0]@V(0,8.05,1.0)+W['head'][1];a=proj(*cam_,p)[0];q=proj(*cam_,p+V(0,r,0))[0];return (a[0],a[1],abs(a[1]-q[1]),b)
# ---- o cronometro: o relogio de bolso, com ponteiros de minuto e segundo e a plaquinha
def crono(mn,sg=0.,r=8.,txt=None,cor='#fff0c8',py=-.44):
    """relogio de bolso de frente para +z. mn: minutos (0 a 60), sg: angulo do ponteiro vermelho, txt: o que a plaquinha diz (padrao: os minutos)"""
    m=M()
    for g,l,w,z,c in((mn*6,.80,.10,.50,'#2b2124'),(sg,.90,.040,.68,'#c8281e')): R=rot('z',-g);box(m,R@V(0,(l/2-.08)*r,z),(w*r,l*r,.12),'x',srgb(c),R,(.55,1))
    lathe(m,[(0,.085*r),(.8,.075*r)],'x',srgb('#c8281e'),(0,0,.1),rot('x',90),seg=10);box(m,(0,py*r,.86),(1.02*r,.40*r,.16),'x',srgb('#2b2124'));txt=f'{int(mn):02d}:{int(mn*60)%60:02d}' if txt is None else txt
    return J_(_bolso(r),static(m),lum(put(_texto(txt,.90*r,.27*r,cor),(0,py*r,.98)),.95))
def na_tela(eye,at,fov,x,y,d,q,s=1.):
    """prende a malha q num ponto da tela (x,y de -1 a 1), a d de distancia da camera, sempre de frente"""
    f,r,u=eixos(eye,at);h=math.tan(math.radians(fov)/2)*d;R=np.stack([r,u,-f],1);return (q[0]*s@R.T+V(*eye)+f*d+r*x*h*9/16+u*y*h,q[1],q[2])
# ---- o castelo do gancho e do final
TJ=V(9.6,29.2,-30.9)   # a janela acesa do estudante, na torre da direita
@unico
def _castelo():
    m=M();l=M();r=np.random.default_rng(4);pe='#8a8494';chao(m,-13,13,-44,30,'#8f8798',2.3,5,.12);p=srgb(pe)
    blocos(m,-24,24,0,15.5,-34,pe,3,(-4.4,4.4,0,9.6),(1.7,2.4),(2.6,4.4));[box(m,(x,16.5,-34.2),(1.9,2.2,1.8),'x',p*r.uniform(.9,1.15)) for x in np.arange(-22,23,3.7)]
    box(m,(0,6,-38),(10,13,.5),'x',srgb('#15121a'));[box(m,(s*4.9,5,-33.3),(1.1,10.4,1.6),'x',p*1.2) for s in(-1,1)];box(m,(0,10.5,-33.3),(11.4,1.4,1.8),'x',p*1.25)
    for x in(-2.9,-1.45,0,1.45,2.9): box(m,(x,8.2,-34.5),(.26,4.4,.26),'x',srgb('#4a4650'))
    torre(m,-11.5,-36,31,4.2,5,pe,l);torre(m,-24,-58,52,7,7,'#7d7a90',l);torre(m,3,-74,72,8.5,8,'#77768e',l);torre(m,30,-62,44,7,11,'#7d7a90',l)
    # a torre da direita, com uma janela so
    x,z=TJ[0]+.4,-36.;lathe(m,[(-2,5.),(5,4.4),(5.6,4.0),(23,4.2),(24.2,5.5),(34.6,5.4),(35.2,6.1),(36.8,6.1)],'x',p*1.08,(x,0,z),seg=8,ph=.5);lathe(m,[(36.8,5.8),(48.5,.05)],'x',srgb('#6a3a42'),(x,0,z),seg=8)
    for s in(-1,1):
        for i in range(5):
            zz=-28+i*10.5;box(m,(s*10.6,.5,zz),(2.4,1.0,2.4),'x',p*.9);lathe(m,[(1.0,.95),(11,.82)],'x',p*r.uniform(.95,1.15),(s*10.6,0,zz),seg=8);box(m,(s*10.6,11.5,zz),(2.3,1.0,2.3),'x',p*1.15)
            if i<4: box(m,(s*10.6,12.6,zz+5.2),(1.8,1.3,12.7),'x',p*r.uniform(.9,1.05))
        for zz in(-22.8,-1.8): m.quad(V(s*9.6,11.8,zz-1.5),V(s*9.6,11.8,zz+1.5),V(s*9.6,5.2,zz+1.5),V(s*9.6,5.2,zz-1.5),srgb('#a8322c'),'x',v=.05);m.quad(V(s*9.6,11.8,zz+1.5),V(s*9.6,11.8,zz-1.5),V(s*9.6,5.2,zz-1.5),V(s*9.6,5.2,zz+1.5),srgb('#a8322c'),'x',v=.05)
    for i in range(26): a=r.uniform(-1,1);rock(m,(math.copysign(12.5+7*abs(a),a),-.2,r.uniform(-30,20)),r.uniform(.5,1.6),'#6f6a70')
    m.quad(V(-150,-.35,60),V(150,-.35,60),V(150,-.35,-170),V(-150,-.35,-170),srgb('#5c6152'),'x')
    for i in range(12): x=-150+i*27;spike(m,(x,-3,-160),(x+r.uniform(-8,8),r.uniform(20,46),-160),r.uniform(20,30),'x',srgb('#5d5f78'),5,1)
    q=static(l);q[2][:]=1.1;return static(m),q
CASTELO=lambda luz=1.:J_(_castelo()[0],lum(_castelo()[1],1.1) if luz else None)
# ---- 1. o gancho
QB=V(.25,0,1.5)   # o quadradao em que ele tropeca
def s_linha(u,D,t):
    e=em_('linha-de-luz');tr=e('quebrado')-.10;li=e('estudante')-.02;tv=e('três')-.03;cp=tv+.42;bj=max(e('minutos',fim=True)+.05,cp+.62);x=u-tr;L=[CASTELO(),slab(QB+V(0,.85,0),(2.6,1.7,2.0),'#7a7486'),motes(t,30,(0,6,0),(18,12,16),8,'#ffd9a0',.05,.8,1.4)]
    esp=dict(sem=('sword',));kq=rampa(x,0,.34);lv=rampa(x,.62,1.10)
    if x<0: z=.2-10.2*(-x);p=corre(u*11.5,1.);o=V(0,0,z);yaw=0
    else:   # voa por cima do quadradao, cai de joelho e levanta
        z=.2+5.6*rampa(x,0,.42);o=V(.0,1.0*math.sin(math.pi*min(1,x/.40)),z);voo={**corre(tr*11.5,1.),'spine':(38,8,0),'head':(-34,0,0),'armL':(-150+30*math.sin(x*34),0,28),'armR':(-130-30*math.sin(x*34),0,-28),'foreL':(-10,0,0),'foreR':(-10,0,0),'thighL':(20,0,4),'thighR':(34,0,-4),'shinL':(34,0,0),'shinR':(24,0,0)}
        p=pm(pm(corre(tr*11.5,1.),voo,rampa(x,0,.14)),agachado(t,1.,spine=(34,0,0),head=(-20,0,0)),rampa(x,.28,.44));p=pm(p,idle(t,spine=(3,0,0),head=(16,8,0)),lv);yaw=0
    H=[];pu={};mm={'R':'punho','L':'punho' if x<0 else 'aberta'}
    if x>=0 and lv>.02:   # olha as proprias maos: antes em blocos, depois nitidas; a capa; o beijo na espada
        nt=rampa(u,li+.10,li+.36);kc=rampa(u,cp,cp+.28)*(1-rampa(u,bj-.25,bj));kb=rampa(u,bj-.15,bj+.28);sob=.35*abs(math.sin((u-li)*8))*math.exp(-max(0,u-li-.1)*3)*(u>li+.1)
        hl=mix(mix(V(.75,6.15,2.55),V(1.05,6.75,2.45),nt),V(1.75,4.7,.35),kc);hl=mix(hl,V(1.2,4.7,1.9),kb);hr=mix(mix(V(-.95,5.75,2.35),V(-1.35,5.9,2.25),nt),V(-2.05,6.75,2.05),kb);H=[('L',tuple(mix(V(1.6,4.3,.8),hl,lv))),('R',tuple(mix(V(-1.6,4.3,.8),hr,lv)))]
        gi=.35*math.sin(t*5);pu={'L':((.05*gi,1,.15),(gi*(1-nt),.25,-1),max(.01,lv*(1-kc)*(1-kb)))}
        p=dict(p);p['head']=tuple(mix(mix(mix(V(16,8,0),V(8,6,0),nt),V(20,46,0),kc),V(17-4*math.sin(max(0,u-bj-.3)*9)*(u<bj+.66),-3,0),kb)*lv+V(-20,0,0)*(1-lv));p['spine']=tuple(mix(V(3,0,0),V(4,18,0),kc)*lv+V(34,0,0)*(1-lv));p['bob']=p.get('bob',0)+sob*.25
        eR=mix(V(-.55,.62,.55),V(1,.10,.12),kb);pu['R']=cabo('R',tuple(eR),(.2,.3,1) if kb>.5 else (.4,-.3,1))
        f=mixe(mixe(mixe(expr('dor'),expr('triste',pal=.25),rampa(x,.7,1.1)),expr('surpreso',ab=.75),nt),expr('feliz'),rampa(u,cp+.1,cp+.4));f=mixe(f,expr('sereno'),rampa(u,bj,bj+.25))
    else: pu={'R':cabo('R',(-.35,.55,.75),(.3,-.4,1))};f=expr('determinado') if x<0 else mixe(expr('surpreso',ab=.6),expr('dor'),rampa(x,.3,.45))
    q,W=dk(p,f,tuple(o),yaw,t,wind=.9-.55*lv,hand=tuple(H) or None,maos=mm,pulso=pu,**esp);es,pt=espada_na_mao(W,'R');L+=[q,es]
    L+=[poeirao(V(0,0,5.6),x-.36,50,4,.34,1.1,'#a39a94',.5)]
    if u>bj+.30: y=u-bj-.30;L.append(brilhinho(W['head'][0]@V(1.5,7.3,2.9)+W['head'][1],max(0,1-abs(y-.16)/.24),(0,6,24),1.2))
    ze=o[2] if x<0 else .2+5.6*sm(min(1,x/.55));zz=mix(16.8,15.2,rampa(u,li,D));eye=V(mix(1.3,.4,rampa(u,.2,tr)),mix(3.4,5.6,rampa(u,.3,tr+.5)),ze+zz);at=V(0,mix(5.6,6.1,rampa(u,.3,tr+.5)),ze);fov=48
    # o relogio no canto: dispara, trava em 23:00 e da um tranco
    k=min(1,u/tv);mn=23*(k**1.15);y=u-tv;pl=1+.42*math.exp(-max(0,y)*5)*(y>0);sg=(u*1300)%360 if y<0 else 9*math.sin(y*46)*math.exp(-y*8);ck=na_tela(eye,at,fov,.66,.765,9.,put(crono(mn,sg,.86,None if y<0 else '23:00',cor='#fff0c8' if y<0 else '#ffd257'),R=rot('z',4*math.sin(t*9) if y<0 else 0)),.92*pl);L.append(ck)
    im=tela(J_(*L),eye,at,fov,'castelo_',[FILL(4,9,ze+11,.6)],t=t,cen=(0,5,o[2]),ext=15,shake=.95*math.exp(-max(0,x-.02)*6)*(x>.02)+.7*math.exp(-max(0,x-.36)*7)*(x>.36))
    cm=(eye,at,fov);a=proj(*cm,ck[0].reshape(-1,3).mean(0))[0];lin=-.1+1.25*rampa(u,li,li+.42)
    return varre(im,lin,50,[rosto_em(W,cm,2.0,17),(a[0],a[1],im.shape[1]*.205*pl,0)])
# ---- 2. o quarto do estudante
@unico
def caneca_(cor='#c8503a',s=1.):
    """caneca de cafe, pe em y=0, 1.0 de altura"""
    m=M();c=srgb(cor);lathe(m,[(0,.36),(.05,.40),(.95,.42),(.96,.35),(.80,.34)],'x',c,seg=12,cap=(1,0));lathe(m,[(.78,.345),(.80,.01)],'x',srgb('#2a1712'),seg=12)
    for i in range(5): a,b=[V(.40+.30*math.sin(q),.50+.30*math.cos(q),0) for q in(math.pi*i/5,math.pi*(i+1)/5)];d=b-a;box(m,(a+b)/2,(.10,np.linalg.norm(d)*1.15,.12),'x',c*1.1,align(V(0,1,0),d))
    return static(m)
@unico
def livros(n=15,seed=3,w=2.5):
    """pilha torta de livros grossos, pe em y=0"""
    r=np.random.default_rng(seed);m=M();y=0.;C=('#8a3a34','#3f5a7a','#4f6a4a','#a07a3c','#5a4468','#7a5236')
    for i in range(n):
        h=r.uniform(.42,.74);R=rot('y',r.uniform(-16,16));o=V(r.uniform(-.14,.14),y+h/2,r.uniform(-.1,.1));c=srgb(C[i%6])*r.uniform(.9,1.25);ww=w*r.uniform(.84,1.05);box(m,o,(ww,h,1.9),'x',c,R);box(m,o+R@V(.05,0,.06),(ww-.05,h*.72,1.9),'x',srgb('#e6dcc2'),R);box(m,o+R@V(0,0,.99),(ww*.5,h*.22,.05),'x',c*1.7,R) if i%2 else None;y+=h
    return static(m)
@unico
def _monitor(w,h,pe=1,cor='#1d1c24'):
    m=M();c=srgb(cor);b=.10+.035*w;[box(m,(s*(w/2+b/2),0,-.05),(b,h+2*b,.40),'x',c) for s in(-1,1)];[box(m,(0,s*(h/2+b/2),-.05),(w,b,.40),'x',c*1.1) for s in(-1,1)];box(m,(0,0,-.18),(w,h,.2),'x',srgb('#07070a'));box(m,(0,0,-.45),(w*.62,h*.62,.5),'x',c*.8)
    if pe: box(m,(0,-h/2-.75,-.55),(.09*w,1.7,.28),'x',c*1.2);box(m,(0,-h/2-1.52,-.25),(w*.36,.14,1.5),'x',c*1.2)
    return static(m)
def monitor(o,w,h,img=None,yaw=0,pe=1,k=1.35,R=None):
    """monitor fino de hoje, centro da tela em o; o pe termina 1.6 abaixo da tela. img: quadro_tv(f,w,h,nx,ny)"""
    return put(J_(_monitor(w,h,pe),None if img is None else (img[0]+V(0,0,.0),img[1]*k,img[2])),o,yaw,1.,R)
def sentado_(t,**a): return {**sitp(t),'bob':-1.55,'spine':(4,0,0),'head':(2,0,0),'thighL':(-88,0,8),'thighR':(-88,0,-8),'shinL':(86,0,0),'shinR':(86,0,0),**a}
def quarto_(h):
    q=quarto_fundo(h,0);c=q[0].mean(1);k=(np.hypot(c[:,0]-6.4,c[:,1]-15.2)<2.6)&(c[:,2]>-9.08);return q[0][~k],q[1][~k],q[2][~k]
def estudante_(t,pose,o,yaw,s=1.,cor='#1f253d',**k): return sombra_dela(t,pose,o,yaw,None,s,cor,'jogador',**k)   # sempre so sombra, sem rosto
def tecla_(t,n,v=9.): return .13*max(0,math.sin(t*v+(1.7 if n=='L' else 0)))*(1 if math.sin(t*1.3+(2 if n=='L' else 0))>-.6 else .2)
def digitando(t,o,yaw=180,hy=5.85,hz=2.75,head=(4,0,0),coca=0.,pose=None):
    """o estudante sentado, digitando. coca 0..1: a mao direita vai para a nuca"""
    p=sentado_(t,spine=(9,0,0),head=head) if pose is None else pose;H=(('R',tuple(mix((-.72,hy+tecla_(t,'R'),hz),(-1.15,8.6+.12*math.sin(t*13),-.35),coca))),('L',(.72,hy+tecla_(t,'L'),hz)));return estudante_(t,p,o,yaw,hand=H,maos={'R':'solta','L':'solta'})
def no_vidro(t,u,perto=0.):
    """o jogo visto do lado de fora: o Donecker com o rosto e as maos colados no vidro"""
    ox=.30*math.sin(u*1.7);y=.10*math.sin(u*2.6);p=idle(t,spine=(12,0,5*math.sin(u*1.7)),head=(-4,16*math.sin(u*1.7),7*math.sin(u*1.3)));q,W=dk(p,expr('curioso',pal=.05,ab=.12+.1*math.sin(u*2)),(ox,y,0),0,t,wind=.3,fala=False,sem=('sword',),hand=(('R',(-1.95,7.3+.12*math.sin(u*3),2.9)),('L',(1.95,6.9+.12*math.sin(u*3+1),2.9))),maos='aberta',pulso={'R':((-.12,1,.1),(0,0,1)),'L':((.12,1,.1),(0,0,1))})
    return tela(J_(put(CASTELO(),(0,0,-8)),q),(ox*.4,8.1,8.2),(ox*.3,7.85,0),43,'castelo_',[FILL(2,9,8,.8)],t=t,v=.15,ext=9,cen=(0,6,0))
MESA_Y=4.
def s_estudante(u,D,t):
    e=em_('estudante');c1=e('então')-.10;z=sm(u/c1);z2=rampa(u,c1-.1,D);y=u-c1;mn=23. if y<0 else 23*(1-min(1,y/(e('sair')-c1))**.9);sg=(6*math.sin(t*2) if y<0 else -(y*1500)%360);co=rampa(u,e('nunca'),e('nunca')+.3)*(1-rampa(u,c1+.2,c1+.6))
    ES=V(-2.7,0,-.9);q,_=digitando(t,tuple(ES),180,head=(4,-14*rampa(u,.4,.9)+10*co,-7*co),coca=co);w,h=7.0,4.55;im=quadro_tv(lambda:no_vidro(t,u),w,h,64,42)
    L=[quarto_(23.6),tampo((0,0,-5.3),12.6,3.9,MESA_Y,'#74503a'),put(livros(17,3),(-4.95,MESA_Y,-5.7)),put(livros(4,8,2.2),(4.9,MESA_Y,-4.6)),put(cadeira('#3c4658'),(ES[0],0,ES[2]+.35),180),q,monitor((1.75,MESA_Y+1.6+h/2,-6.0),w,h,im,-6),put(teclado('#2b2a33'),(-1.95,MESA_Y,-3.75),0,.85),put(caneca_('#c8503a'),(1.0,MESA_Y,-3.9),20,1.)]
    gz=2.1*math.sin(t*2.2)*(1 if y<0 else 0)+(7*math.sin(y*30)*math.exp(-y*3) if y>0 else 0);L+=[put(crono(mn,sg,2.25),(2.6,14.9,-8.5),0,1.,rot('z',gz)),motes(t,18,(0,9,0),(14,10,8),3,'#c8d0ff',.035,.2,.8)]
    eye=mix(mix((.6,10.2,19.5),(.5,9.9,17.6),z),(.6,10.6,15.0),z2);at=mix(mix((.2,8.6,-5),(.3,8.7,-5),z),(1.1,10.0,-6),z2)
    return tela(J_(*L),eye,at,50,'noite23',[(1.8,8.4,-2.6,.60,.72,.95,11),luz_janela(23.6,.7),FILL(4,14,6,.45,18),(2.6,15,-5.5,.55,.42,.24,8)],t=t,ext=22,cen=(0,7,-2))
# ---- 3. o palco
def gravata(I_,cor='#b0322a'): m=M();c=srgb(cor);box(m,(0,6.55,1.13),(.34,.30,.16),'x',c);box(m,(0,5.55,1.22),(.46,1.7,.10),'x',c,I,(1.5,1));R,b=I_['W']['spine'];q=static(m);return I_['g'](q[0]@R.T+b),q[1],q[2]
def exec_(t,pose,o,yaw,s=1.05,cor='#15131b',**k): q,I_=sombra_dela(t,pose,o,yaw,None,s,cor,'balconista',**k);return J_(q,gravata(I_)),I_
def caixote_ds(t,cai=0.):
    """a caixa do jogo, enorme e amassada, num carrinho com uma roda faltando"""
    R=rot('z',-7+1.1*math.sin(t*9))@rot('x',-3);c=caixa_jogo('',0,True,cor='#3a3d48',ceu=('#c8702a','#2a1a24'),astro='#ffb43a',chao_='#120e14');T=c[0]*V(3.3,3.3,5.);y=T[...,1];T=T.copy();T[...,0]+=.34*np.sin(y*1.5+.7)+.16*np.sin(y*3.3);T[...,2]+=.40*np.sin(T[...,0]*1.1+1)*np.cos(y*.9);m=M();b=srgb('#6a4a34');box(m,(0,-5.1,0),(8.6,.55,3.8),'x',b)
    L=[(T,np.minimum(c[1],.42),np.minimum(c[2],.25))]
    for x,z in((-3.3,1.5),(-3.3,-1.5),(3.3,-1.5)): lathe(m,[(-.22,.95),(.22,.95)],'x',srgb('#2a2630'),(x,-6.0,z),rot('x',90),seg=12);lathe(m,[(-.28,.35),(.28,.35)],'x',srgb('#a8a2b0'),(x,-6.0,z),rot('x',90),seg=8)
    lathe(m,[(-.2,.16),(.75,.16)],'x',srgb('#a8a2b0'),(3.3,-5.5,1.3),rot('x',90),seg=6);[box(m,(x,y_,1.05),(1.5,.36,.1),'x',srgb('#d8c49a'),rot('z',g)) for x,y_,g in((-2.6,2.6,38),(2.4,-1.8,-30))]
    return put(J_(*L,static(m)),(0,7.0,0),0,1.,R)
@unico
def avental_palco(zf=9.6):
    """a parte do palco na frente da cortina: continua o _palco() de z=5 ate zf, com o chao em y=0. Quem apresenta fica aqui"""
    r=np.random.default_rng(8);m=M()
    for i in range(-8,9): box(m,(i*1.9,-.3,(4.9+zf)/2),(1.84,.6,zf-4.9),'x',srgb('#8a5a38')*r.uniform(.85,1.12));box(m,(i*1.9,-2.4,zf-.1),(1.84,3.8,.3),'x',srgb('#5a3626')*r.uniform(.85,1.1))
    return static(m)
def s_aviso23(u,D,t):
    e=em_('aviso-da-empresa');pu=e('doido')-.12;c1=e('meses')-.16;c2=e('ele')-.14;pr=e('problema')-.05
    if c1<=u<c2:   # a plateia: ele para de bater palma no meio
        x=u-c1;z=sm(x/(c2-c1));pa=rampa(x,.34,.44);ph=max(0,math.cos(x*22))*(1-pa);g=.12+.75*ph if pa<.5 else .12+.33*pa;L=[put(cadeira('#8a2f34'),(i*3.1+.0,0,-3.2*k-.2+(.0)),0) for i in range(-2,3) for k in range(3)]
        p=sentado_(t,spine=(3,0,0),head=(-8+4*pa,-9*pa,9*pa));f=mixe(expr('feliz'),expr('ironico',ab=.12),pa);q,W=dk(p,f,(0,0,.15),0,t,wind=.1,sem=('sword','cape'),hand=(('R',(-g,5.7,2.5)),('L',(g,5.7+.05,2.5))),maos='reta',pulso={'R':((.1,.8,.6),(1,0,0)),'L':((-.1,.8,.6),(-1,0,0))});L+=[q,slab((0,-.3,0),(60,.5,60),'#4a3036'),slab((0,12,-22),(60,40,1),'#3a2028')]
        for i,k in((-2,0),(2,0),(-1,1),(1,1),(0,2),(2,2),(-2,2)):
            v,_=sem_rosto('vulto',sentado_(t+i),'neutro',(i*3.1,0,-3.2*k),0,t+i*.7,1.);L.append((v[0],np.tile(srgb('#1c1622'),(len(v[2]),1)),v[2]*0))
        return tela(J_(*L),mix((1.2,7.2,14.6),(.7,7.1,12.6),z),(0,6.1,0),44,'teatro',[(0,11,9,1.0,.78,.55,15)],t=t,cen=(0,5,0),ext=12)
    x=u-pu;ab=rampa(x,0,.42);A=u<c1;y=u-pr;EX=V(-4.1,0,6.4);so=rampa(u,c2+.08,c2+.38)
    if A: ap=rampa(x,.55,.80);cd=mix(1,0,rampa(x,-.35,.05));p=idle(t,spine=(-3-4*ap,16*ap,0),head=(-6,30*ap,0));H=(('R',tuple(mix(mix((-1.5,7.9,1.2),(-1.7,5.1,1.0),rampa(x,-.2,.16)),(-1.25,5.0,.9),ap))),('L',tuple(mix((1.6,4.3,.6),(3.1,7.0+.12*math.sin(t*8),.9),ap))));pu_={'L':((1,.2,.1),(0,-.3,1),max(.01,ap))};mo={'R':'punho' if ap<.5 else 'solta','L':'aberta'}
    else: p=idle(t,spine=(2,10,0),head=(6,8,11*so));H=(('R',tuple(mix((-1.5,4.6,.8),(-2.35,5.6,1.5),so))),('L',tuple(mix((1.5,4.6,.8),(2.35,5.6,1.5),so))));pu_={'R':((-1,.15,.35),(0,1,.2),max(.01,so)),'L':((1,.15,.35),(0,1,.2),max(.01,so))};mo='aberta'
    q,I_=exec_(t,p,tuple(EX),8,1.05,hand=H,maos=mo,pulso=pu_);L=[_palco(),avental_palco(),pano(ab*.98,t),q];BX=V(2.3,0,-2.2)
    if ab>.02: L+=[put(caixote_ds(t),BX,-10,.90),bafos(BX+V(1.6,11.6,.4),t,15,1.25,7.5,1.1,3,.55,'#7d747c'),bafos(BX+V(-3.4,8.0,1.),t,9,.75,5.,.6,5,.6,'#6a626c')]
    if y>0: L+=[burst(BX+V(1.4,11.4,1.5),y,46,'#ffb050',4,13,.17,.6)]
    if A and x<.9:   # a corda da cortina, na mao dele
        hd=I_['g'](palma(I_['W'],'R',.12)[0]);m=M();a=V(hd[0],20,hd[2]);box(m,(a+hd)/2,(.16,a[1]-hd[1],.16),'x',srgb('#d8a84a'));L.append(static(m)) if ap<.45 else None
    z=sm(u/c1) if A else sm((u-c2)/(D-c2));eye=mix((.0,8.6,33.5),(.0,8.6,30.5),z) if A else mix((-.7,8.0,30.5),(-.5,8.1,28.4),z);at=(-.4,8.2,0) if A else (-.8,7.9,0);lz,fx=holofote(tuple(BX+V(0,0,3)),.62*ab,6.)
    return tela(J_(*L),eye,at,47,'teatro',[*lz,(EX[0]+2,9,EX[2]+6,.55,.44,.34,11),FILL(0,10,16,.4,18)],luz=fx,t=t,cen=(0,6,2),ext=17,shake=.30*math.exp(-max(0,y)*7)*(y>0))
# ---- 4. o abaixo-assinado
@unico
def _muralha():
    """muro com o vao do portao (x -4 a 4, 10 de altura) em z=0 e o patio dourado atras"""
    m=M();r=np.random.default_rng(9);pe='#80798c';p=srgb(pe);blocos(m,-22,22,0,17,0,pe,4,(-4.,4.,0,10.),(1.7,2.4),(2.4,4.2));box(m,(0,13.6,-1.2),(44,6.8,1.6),'x',p*.5);[box(m,(s*13,5,-1.2),(18,10,1.6),'x',p*.5) for s in(-1,1)]
    [box(m,(x,18,-.3),(1.9,2.2,1.9),'x',p*r.uniform(.9,1.15)) for x in np.arange(-20,21,3.6)];[box(m,(s*4.6,5.2,.5),(1.2,10.6,1.6),'x',p*1.2) for s in(-1,1)];box(m,(0,10.9,.5),(10.6,1.5,1.8),'x',p*1.25);torre(m,-13,-4,30,4.6,7,pe);torre(m,13,-4,30,4.6,10,pe)
    return static(m)
@unico
def _patio():
    m=M();box(m,(0,8,-24),(40,24,.5),'x',srgb('#e2a24a'));q=static(m);q[2][:]=.55;m=M();box(m,(0,-.12,-12),(20,.3,24),'x',srgb('#a89078'));return join(q,static(m))
def portal23(ab=0.,balanca=0.):
    f=folha(3.98,10.);L=[_muralha(),_patio()] if ab>0 else [_muralha()];g=-108*ab
    L+=[put(f,(-3.98,0,-.35),-g),put(f,(3.98,0,-.35),180+g,1.) if 0 else put((f[0]*V(-1,1,1),f[1],f[2]),(3.98,0,-.35),g)]
    return J_(*L,put(placa_m('SÓ\nVIDEOGAME',7.6,3.7,'#7a5236','#ffe2a0',1.45,1.5,.45),(0,16.4,1.9),0,1.,rot('z',balanca)))
INC=.36   # descida da colina, para +z
def morro(z): return -INC*max(0.,z-1.)
@unico
def _colina():
    m=M();r=np.random.default_rng(2);zs=[-14,1,6,12,18,25,34];xs=[-40,-22,-12,-7,-3.6,3.6,7,12,22,40]
    for a,b in zip(zs,zs[1:]):
        for c,d in zip(xs,xs[1:]):
            y=lambda x,z:morro(z)+(0 if abs(x)<8 else .9*math.sin(x*.7+z));k=srgb('#a08f7c' if abs(c+d)<1 else '#66704a')*r.uniform(.88,1.12);m.quad(V(c,y(c,b),b),V(d,y(d,b),b),V(d,y(d,a),a),V(c,y(c,a),a),k,'x')
    for i in range(30): x=r.uniform(5.5,20)*r.choice((-1,1));z=r.uniform(2,24);rock(m,(x,morro(z)-.2,z),r.uniform(.3,.9),'#6f6a70')
    return static(m)
def papelao(k,P0,larg=3.4,n=46,fim=30.):
    """o abaixo-assinado: das maos (P0) ate o chao e colina abaixo. k 0..1: quanto ja desenrolou"""
    A=[V(*P0),V(P0[0]*.6,P0[1]*.5,P0[2]+.55),V(0,morro(4.2)+.10,4.2)]+[V(0,morro(z)+.10,z) for z in np.linspace(4.9,fim,n-3)];S=[0.]
    for a,b in zip(A,A[1:]): S.append(S[-1]+np.linalg.norm(b-a))
    A=np.array(A);S=np.array(S);cm=mix(3.,S[-1],k);f=lambda s_:V(*[np.interp(s_,S,A[:,i]) for i in range(3)]);m=M();c=srgb('#efe3c4');ti=srgb('#3a3560');N=max(2,int(cm/.7));r=np.random.default_rng(6)
    for i in range(N): a,b=f(cm*i/N),f(cm*(i+1)/N);x=V(larg/2,0,0);cc=c*(1 if i%2 else .95);m.quad(b-x,b+x,a+x,a-x,cc,'x',v=.01);m.quad(b+x,b-x,a-x,a+x,cc*.8,'x',v=.01)
    s_=1.1
    while s_<cm-.4:
        a=f(s_);d=f(s_+.1)-a;d/=np.linalg.norm(d);up=np.cross(V(1,0,0),d);up=up if up[1]>0 or up[2]>0 else -up;nn=np.cross(d,V(1,0,0));nn=nn if nn[1]+nn[2]>0 else -nn
        for col in(-1,1):   # uma assinatura: rabisco de quatro tracos
            x0=col*larg*.25-larg*.17+r.uniform(-.1,.1);g=r.uniform(.12,.24,5);w=larg*r.uniform(.06,.088);P=[a+V(x0+w*i,0,0)+d*(g[i]*(1 if i%2 else -1))+nn*.03 for i in range(5)]
            for p,q in zip(P,P[1:]): e=np.cross(q-p,nn);e/=np.linalg.norm(e)+1e-9;e*=.055;m.quad(p-e,q-e,q+e,p+e,ti,'x',v=0);m.quad(p+e,q+e,q-e,p-e,ti,'x',v=0)
        s_+=.95
    if k<.995: R=.28+.62*(1-k);o=f(cm)+V(0,R,.1);lathe(m,[(-larg/2-.08,R),(larg/2+.08,R)],'x',c*.92,o,rot('z',90)@rot('y',cm*60),seg=10)
    return static(m)
FAS=(('jogador',-4.5,3.0),('mulher',4.6,3.2),('loiro',-5.4,6.6),('jovem',5.3,7.0),('bone',-3.9,-.8),('touca',4.0,-1.0))
def s_abaixo(u,D,t):
    e=em_('abaixo-assinado');c1=e('aí')-.16;c2=e('empresa')-.28;tp=e('topou')-.06
    if u<c1:   # chega, bate no portao, a placa balanca
        an=rampa(u,-.4,1.45);x0=-6.6+5.0*min(1,(u+.35)/1.5);vi=rampa(u,1.05,1.45);kn=e('sair');ba=[kn+.05+.24*i for i in range(4)];b=max([0.]+[math.exp(-(u-q)*9) for q in ba if u>q]);o=V(x0,0,3.7);yaw=mix(90,158,vi);am=1-rampa(u,1.1,1.4)
        p=pm(walk(u*8.6,.95),idle(t,spine=(3,0,0),head=(-20+16*rampa(u,kn-.35,kn),-16,0)),1-am);lb=rampa(u,kn-.35,kn-.05);H=[('R',tuple(mix((-1.4,4.4,.9),(-.55,6.7,2.75+.45*b-.25),lb))),('L',(1.0,4.9,1.5))]
        q,W=dk(p,mixe(expr('curioso'),expr('irritado') if 0 else expr('serio'),rampa(u,1.5,2.)),tuple(o),yaw,t,wind=.35,hand=tuple(H),maos={'R':('solta','punho',lb),'L':'punho'},pulso={'R':((0,.8,.6),(0,-.2,1),max(.01,lb))})
        L=[_colina(),portal23(0,7*math.sin(u*2.6)*math.exp(-u*.5)+5*sum(math.exp(-(u-q)*3)*math.sin((u-q)*15) for q in ba if u>q)),q,pega(W,'L',papel_rolo())]
        L+=[poeirao(V(o[0]+.6,6.7,.4),u-ba[0],14,2,.12,.5,'#a99c90',.4)];z=sm(u/c1);return tela(J_(*L),mix((-2.6,6.0,25.5),(-1.4,6.4,23.6),z),(0,8.1,0),48,'castelo_',[FILL(-3,9,12,.75)],t=t,cen=(0,7,0),ext=17,shake=.10*b*(u>ba[0]))
    if u<c2:   # o papel desce a colina, a fila cresce
        x=u-c1;k=rampa(x,.15,3.3)**1.15;z=sm(x/(c2-c1));imp=e('implorando')-c1;je=rampa(x,imp-.1,imp+.25);p=idle(t,spine=(-3-3*math.sin(t*9)*.4,0,0),head=(-5+4*math.sin(t*4.5),0,7*math.sin(t*2.2)));p['bob']=.28*abs(math.sin(t*6.2))*(1-je)
        p=pm(p,agachado(t,1.,spine=(0,0,0),head=(-14,0,0)),je);hy=5.75;H=(('R',(-1.55,hy,2.35)),('L',(1.55,hy,2.35)));q,W=dk(p,mixe(expr('feliz',ab=.4),expr('triste',pal=.1),je),(0,0,0),0,t,wind=.6,hand=H,maos='segurar',pulso={'R':((.35,.2,1),(.2,-1,0)),'L':((-.35,.2,1),(-.2,-1,0))});P0=(palma(W,'R',.10,.25)[0]+palma(W,'L',.10,.25)[0])/2
        L=[_colina(),put(portal23(0,2*math.sin(t*2)),(0,0,-7.5)),q,papelao(k,P0+V(0,.05,.10))]
        for i,(n,xf_,zf) in enumerate(FAS): a=rampa(x,.1+.32*i,1.0+.32*i);xx=mix(math.copysign(11,xf_),xf_,a);pz=povo.faz('acena' if i%2 else 'danca',n,t,i) if a>=1 else walk(t*9+i,.9);L.append(morador(n,pz,'feliz',(xx,morro(zf),zf),mix(-90*np.sign(xf_),-22*np.sign(xf_),rampa(x,.8+.32*i,1.2+.32*i)),t,.92,i)[0])
        return tela(J_(*L),mix((.9,.6,27.0),(-.6,-.6,28.5),z),mix((0,4.0,0),(0,4.2,0),z),47,'castelo_',[FILL(-3,6,14,.8)],t=t,cen=(0,3,3),ext=17)
    x=u-c2;y=u-tp;ab=rampa(y,0,.30);ca=rampa(y,.14,.62)**1.6;p=pm(idle(t,spine=(-7,0,0),head=(-3,8*math.sin(t*2),0)),{**idle(t),'spine':(8,0,0),'head':(14,0,0),'armL':(-150+30*math.sin(y*22),0,-34),'armR':(-150-30*math.sin(y*22),0,34),'thighL':(-62,0,8),'thighR':(-44,0,-8),'shinL':(30,0,0),'shinR':(52,0,0)},ca)
    qk=rampa(y,.62,.9);H=(('R',(-.75,5.0,1.75)),('L',(.75,5.0,1.75))) if ca<.02 else None;q,W=dk(p,mixe(expr('triste'),expr('surpreso',ab=.8),rampa(y,-.05,.1)),(0,0,0),0,t,wind=.5,sem=('sword',),hand=H,maos='segurar' if ca<.02 else 'aberta');R=rot('x',-84*ca);o=V(0,.95*ca+.5*abs(math.sin(max(0,y-.62)*10))*math.exp(-max(0,y-.62)*6)*(y>.62),1.55-1.2*ca);f=lambda q_:(q_[0]@R.T+o,q_[1],q_[2])
    L=[_colina(),portal23(ab,3*math.sin(t*2)+8*math.exp(-max(0,y)*2)*math.sin(y*14)*(y>0)),f(q)]
    if ca<.02: c=(palma(W,'R',.1)[0]+palma(W,'L',.1)[0])/2;L.append(put(bolo_papel(),c+o+V(0,.15,.1),8))
    else: L.append(abre_visao(papeis_ar(t,int(34*min(1,y*4)),(0,7,1.5),(9,15,7),4,3.2,.62,1.3),(0,6.9,19.),W['head'][0]@V(0,8,0)@R.T+W['head'][1]@R.T+o,2.6))
    if y>.62: L.append(poeirao(V(0,.2,-5),y-.62,40,3,.30,1.2,'#c8b090',.5))
    z=sm(x/(D-c2));return tela(J_(*L),mix((.3,6.6,21.5),(.0,6.9,19.0),z),mix((0,7.4,0),(0,6.6,-1),z),48,'castelo_',[FILL(2,8,11,.7),(0,8,-6,1.5*ab,1.1*ab,.6*ab,15)],t=t,cen=(0,6,0),ext=16,shake=.35*math.exp(-max(0,y-.62)*7)*(y>.62))
@unico
def papel_rolo(): m=M();c=srgb('#efe3c4');lathe(m,[(-1.5,.34),(1.9,.34)],'x',c,seg=9);lathe(m,[(-.1,.37),(.35,.37)],'x',srgb('#b0322a'),seg=9);return static(m)
@unico
def bolo_papel():
    m=M();r=np.random.default_rng(3);c=srgb('#efe3c4')
    for i in range(9): box(m,(r.uniform(-.1,.1),-.7+.17*i,r.uniform(-.1,.1)),(2.5,.13,1.7),'x',c*r.uniform(.85,1.08),rot('y',r.uniform(-9,9)))
    return static(m)
# ---- 5. a oficina
@unico
def _oficina():
    m=M();r=np.random.default_rng(5);chao(m,-15,15,-10,22,'#7c7068',2.4,6,.10);blocos(m,-17,17,0,26,-9.5,'#6f625c',8,None,(1.1,1.5),(2.2,3.4));c=srgb('#7a5236')
    box(m,(5.2,12.5,-9.1),(8.4,6.0,.3),'x',c)
    for x,h,k in((2.3,3.0,'#8d8a94'),(3.7,2.3,'#a04a34'),(5.2,3.4,'#8d8a94'),(6.7,2.6,'#c8963c'),(8.1,3.1,'#8d8a94')): box(m,(x,12.6,-8.85),(.34,h,.24),'x',srgb(k));box(m,(x,12.6+h/2,-8.8),(1.0,.55,.34),'x',srgb('#5a5660'))
    for y in(6.6,): box(m,(-8.5,y,-8.3),(8,.35,2.2),'x',c);[box(m,(-11.4+1.5*i,y+.8,-8.3),(1.2,r.uniform(.9,1.6),1.4),'x',srgb(('#8a3a34','#3f5a7a','#a07a3c','#5f6a5a')[i%4])) for i in range(5)]
    box(m,(-1.2,1.55,0),(8.2,.5,5.6),'x',c*1.1);[box(m,(-1.2+s*3.7,.7,z),(.5,1.5,.5),'x',c*.7) for s in(-1,1) for z in(-2.2,2.2)];l=M();lathe(l,[(19.2,1.9),(20.8,.5)],'x',srgb('#ffcf8a'),(0,0,1),seg=9);box(m,(0,23.5,1),(.12,6,.12),'x',srgb('#2a2630'));q=static(l);q[2][:]=1.3;return join(static(m),q)
@unico
def _torre_pc(cor='#4a4854',limpo_=0):
    """gabinete de computador, pe em y=0, 5.0 x 7.4 x 4.6, com a boca (y 3.2 a 4.7) virada para +x"""
    m=M();c=srgb(cor);W_,H_,Z=5.,7.4,4.6;box(m,(-.35,H_/2,0),(W_-.7,H_,Z),'x',c);x=W_/2-.35;box(m,(x,1.6,0),(.7,3.2,Z),'x',c*1.15);box(m,(x,6.05,0),(.7,2.7,Z),'x',c*1.15);[box(m,(x,3.95,s*2.0),(.7,1.5,.6),'x',c*1.15) for s in(-1,1)];box(m,(x-.4,3.95,0),(.1,1.5,3.4),'x',srgb('#0d0c12'))
    for y in(5.5,6.2): box(m,(W_/2+.02,y,.3),(.08,.42,2.8),'x',c*.6)
    for i in range(6): box(m,(-2.2+.62*i,1.6,Z/2+.02),(.34,1.7,.08),'x',c*.5)
    box(m,(-.4,5.2,Z/2+.03),(2.6,2.4,.06),'x',c*1.3);l=M();box(l,(W_/2+.05,6.9,-1.5),(.08,.24,.24),'x',srgb('#59ff7a'));q=static(l);q[2][:]=2.;return join(static(m),q)
def remendo(t=0.,ent=1.,fita=0.,treme=0.):
    """o computador com o videogame enfiado na boca. ent 0..1: quanto entrou; fita 0..1: quanta fita adesiva ja passou"""
    v=videogame();L=[_torre_pc(),put((v[0]*1.12,v[1],v[2]),(mix(7.0,3.55,ent),3.45,0),90,1.,rot('z',8*ent+treme)@rot('y',90))]
    if fita>0:
        m=M();c=srgb('#9da2ad')
        for i,(x,y,w,g) in enumerate(((1.2,3.7,7.2,6),(1.0,4.9,6.6,-13),(1.2,2.8,6.9,17),(-.6,6.4,4.8,-4))):
            k=min(1,max(0,fita*4-i));w2=w*k
            if k>.02: box(m,(x-w/2+w2/2,y,2.38+.02*i),(w2,.40,.03),'x',c*(1+.06*i),rot('z',g))
        if fita>.55: k=min(1,(fita-.55)*3);[box(m,(1.6,3.7,2.4-4.8*k/2),(.55,.08,4.8*k),'x',c),box(m,(3.0,3.45+.62,2.4-4.8*k/2),(.5,.06,4.8*k),'x',c)]
        L.append(static(m))
    return J_(*L)
def obreiro(t,pose,o,yaw,s=1.,cor='#17141c',tipo='balconista',elmo='#e2a52e',**k):
    """sombra de quem trabalha, de capacete de obra"""
    q,I_=sombra_dela(t,pose,o,yaw,None,s,cor,tipo,**k);R,b=I_['W']['head'];c=_elmo(elmo);return J_(q,(I_['g'](c[0]@R.T+b),c[1],c[2])),I_
@unico
def _elmo(cor):
    m=M();c=srgb(cor);lathe(m,[(8.50,2.25),(8.68,2.30),(8.85,2.02),(9.8,1.84),(10.55,1.2),(10.85,.05)],'x',c,(0,0,-.05),seg=12);box(m,(0,9.95,0),(.42,1.72,3.7),'x',c*1.2);return static(m)
from povo import na_mao
from cenas.dark_souls_2_elevador import martelo_
from presentes import pe_de_cabra
@unico
def manual_():
    """manual aberto, de cabeca para baixo: capa para +z com a palavra MANUAL"""
    m=M();c=srgb('#c23a2e');[box(m,(s*1.45,0,-.12*0),(2.9,3.7,.12),'x',c,rot('y',s*-14)) for s in(-1,1)];q=put(_texto('MANUAL',2.45,.80,'#fff0c8'),(-1.45,-.75,.42),0,1.,rot('y',14));q2=put(_texto('?',1.3,1.2,'#fff0c8'),(-1.45,.65,.42),0,1.,rot('y',14));return put(J_(static(m),lum(q,.25),lum(q2,.25)),(0,0,0),0,1.,rot('z',180))
def s_oficina(u,D,t):
    e=em_('oficina');c1=e('eles')-.16;c2=e('depois')-.16;c3=e('ficou')-.20;pr=e('tinha',1)-.1;BA=1.8;mv=[.42+.46*i for i in range(20)];g=max([0.]+[math.exp(-(u-q)*8) for q in mv if u>q]);ph=(u-.42)%.46/.46 if u>.42 else 0
    lv=math.sin(math.pi*min(1,ph*1.12)) if u>.42 else 1.;cal=lambda x_:calendario_dias((-3.6,18.2,-9.0),x_,list(range(30,0,-1)),.95,3,alto='PRAZO')
    if u<c1:   # empurra e martela: o videogame nao cabe
        z=sm(u/c1);n=sum(u>q for q in mv);ent=min(.62,.10*n+.0);tr=2.4*g*math.sin(u*70);P=V(-2.9,BA,0);cx=P[0]+mix(7.0,3.55,ent)
        W1=V(cx+4.35,0,0);a,I1=obreiro(t,walk(0,0,spine=(20,0,0),head=(-8,0,0),thighL=(-34,0,4),shinL=(26,0,0),thighR=(24,0,-4),shinR=(14,0,0),bob=-.5),tuple(W1),-90,hand=(('R',(-.7,5.3,2.75)),('L',(.7,5.3,2.75))),maos='aberta',pulso={'R':((0,1,.1),(0,0,1)),'L':((0,1,.1),(0,0,1))})
        b,I2=obreiro(t,idle(t,spine=(8,0,0),head=(10,-8,0)),(cx-.1,0,-3.9),0,1.,'#1b1720','jogador','#d8d4c8',hand=(('R',tuple(mix((-.55,6.2,2.9),(-1.5,8.8,.9),lv))),('L',(1.2,4.6,1.4))),maos={'R':'punho','L':'solta'});L=[_oficina(),put(remendo(t,ent,0,tr),P),a,b,na_mao(I2,'R',martelo_(),tuple(mix((.1,-.10,1),(-.1,.95,.3),lv)),0,.9),cal(3+max(0,u-pr)*9 if u>pr else 3)]
        L.append(papeis_ar(t,int(7*rampa(u,pr,pr+.5)),(-3.6,10,-6.5),(6,14,3),4,5.,.75,1.6) if u>pr else None);L.append(burst(V(cx-.4,BA+4.6,.4),min([u-q for q in mv if u>=q] or [9]),12,'#ffd27a',int(n),7,.09,.3))
        return tela(J_(*L),mix((1.0,8.6,26.5),(.8,8.6,24.6),z),(.75,8.4,0),48,'teatro',[(0,17,5,1.0,.76,.48,20),FILL(5,8,13,.5)],t=t,cen=(0,6,0),ext=16,shake=.18*g)
    if u<c2:   # o manual de cabeca para baixo; atras, o pe de cabra
        x=u-c1;z=sm(x/(c2-c1));co=rampa(x,.9,1.2);p=idle(t,spine=(5,0,0),head=(10,12*math.sin(t*1.6),10*math.sin(t*1.1)));a,I1=obreiro(t,p,(-1.5,0,5.0),0,1.,'#1b1720','jogador','#d8d4c8',hand=(('R',(-1.45,5.6,2.35)),('L',tuple(mix((1.45,5.6,2.35),(1.25+.1*math.sin(t*14),9.3,1.0),co)))),maos={'R':'segurar','L':('segurar','garra',co)})
        man=I1['g'](np.array([palma(I1['W'],'R',.15)[0]]))[0]+V(2.0,.55,.35);fo=math.sin(t*7);b,I2=obreiro(t,idle(t,spine=(16+7*fo,0,0),head=(-4,0,0)),(4.9,0,-.6),-72,hand=(('R',(-.4,5.2+.5*fo,2.6)),('L',(.4,4.6+.4*fo,2.3))),maos='punho')
        c,I3=obreiro(t,idle(t,spine=(8,0,0),head=(8,0,0)),(1.4,0,-4.3),0,1.,hand=(('R',tuple(mix((-.5,7.6,2.6),(-1.4,9.2,.8),lv))),('L',(1.2,4.6,1.4))),maos={'R':'punho','L':'solta'})
        L=[_oficina(),put(remendo(t,.62,0,3*fo),(-2.9,BA,0)),a,put(manual_(),man+V(0,.15,0),6,.84,rot('y',6)@rot('x',-14)),b,na_mao(I2,'R',pe_de_cabra(),(-.35,.25+.2*fo,1),0,1.),c,na_mao(I3,'R',martelo_(),tuple(mix((.1,-.10,1),(-.1,.95,.3),lv)),0,.9),cal(18+min(8,x*3.2)),papeis_ar(t,7,(-3.6,10,-6.5),(6,14,3),4,5.,.75,1.6)]
        return tela(J_(*L),mix((1.0,8.0,25.6),(.6,7.8,23.4),z),(.35,7.6,1),46,'teatro',[(0,17,5,1.0,.76,.48,20),FILL(3,9,15,.55)],t=t,cen=(0,6,2),ext=16,shake=.08*g)
    if u<c3:   # fita adesiva
        x=u-c2;z=sm(x/(c3-c2));fi=rampa(x,.15,2.2);vx=math.sin(x*5.2);a,I1=obreiro(t,idle(t,spine=(10,8*vx,0),head=(6,0,0)),(4.0,0,4.0),-140,hand=(('R',(-.9+1.0*vx,5.6+.5*math.sin(x*9),2.6)),('L',(.9+.6*vx,5.0,2.5))),maos='segurar');rl=I1['g'](np.array([palma(I1['W'],'R',.25)[0]]))[0];b,I2=obreiro(t,idle(t,spine=(6,0,0),head=(8,-10,0)),(-5.0,0,-1.2),66,1.,'#1b1720','jogador','#d8d4c8',hand=(('R',(-.8,6.1,2.5)),('L',(.8,6.1,2.5))),maos='aberta')
        m=M();lathe(m,[(-.22,.55),(.22,.55)],'x',srgb('#b9bcc4'),(0,0,0),rot('x',90),seg=12);L=[_oficina(),put(remendo(t,.62,fi,1.2*math.sin(t*20)*(1-fi)),(-1.7,BA,0)),a,put(static(m),rl),b,cal(26+x*.7)];return tela(J_(*L),mix((-2.0,8.2,24.0),(-1.0,8.0,22.0),z),(.1,7.4,0),46,'teatro',[(0,17,5,1.0,.76,.48,20),FILL(-3,9,14,.6)],t=t,cen=(0,6,0),ext=15)
    x=u-c3;z=sm(x/(D-c3));sa=rampa(x,.0,.62);fe=rampa(x,.85,1.15);ba=max(0,x-.62);cx_=e('coxas')-c3+.1;pz=V(0,0,mix(-6.5,2.6,sa));bl=3.5*math.sin(ba*13)*math.exp(-ba*2.6);yk=x-cx_   # empurram pela porta, e o Donecker recebe
    a,I1=obreiro(t,walk(x*8,.7*(1-fe),spine=(16*(1-sa*.5),0,0)),(0,0,pz[2]-5.0 if x<.7 else mix(-2.4,-5.0,rampa(x,.7,.95))),0,hand=(('R',(-1.0,5.2,2.6)),('L',(1.0,5.2,2.6))),maos='aberta')
    p=idle(t,spine=(4,0,0),head=(8+4*rampa(yk,.0,.3),20,8*rampa(yk,0,.3)));q,W=dk(p,mixe(expr('curioso'),expr('ironico',pal=.35),rampa(x,.8,1.1)),(-4.6,0,4.2),58,t,wind=.2,hand=(('R',(-1.5,4.6,.8)),('L',(1.5,4.6,.8))),maos='solta')
    df=porta_firma('#6a5240');m=M();blocos(m,-14,14,0,24,-.6,'#6f625c',3,(-3.4,3.4,0,10.4),(1.2,1.6),(2.2,3.6));chao(m,-14,14,0,24,'#8a7f78',2.4,6,.10);box(m,(0,8,-8),(16,22,.4),'x',srgb('#3a2c2a'));box(m,(0,-.1,-4),(8,.3,8),'x',srgb('#5a4a44'));[box(m,(s*3.6,5.2,-.1),(.6,10.6,1.),'x',srgb('#4a3426')) for s in(-1,1)];box(m,(0,10.6,-.1),(7.8,.6,1.),'x',srgb('#4a3426'));pr_=static(m)
    L=[pr_,put((df[0]*V(1.52,1.1,1),df[1],df[2]),(-3.34+3.34*0,0,-.3),0,1.,rot('y',0)) if 0 else xf((df[0]*V(1.52,1.09,1),df[1],df[2]),rot('y',98*(1-fe)),(0,0,-.35),(-3.34,0,0)),a if fe<.98 else None,q,put(remendo(t,.62,1.,2*math.sin(ba*17)*math.exp(-ba*2)),pz+V(.4,.0,0),0,.86,rot('y',-52*sa)@rot('z',bl))]
    if yk>0: k=min(1,yk/.3);m=M();lathe(m,[(-.1,.34),(.1,.34)],'x',srgb('#c8c2cc'),seg=6);L+=[put(static(m),(2.7+.9*min(1,yk/.6),max(.2,3.2-9*yk*yk)+.7*abs(math.sin(max(0,yk-.58)*9))*math.exp(-max(0,yk-.58)*5)*(yk>.58),4.6),0,1.,eul(yk*400,0,yk*200)),bafos(pz+V(1.5,6.4,0),t,int(10*min(1,yk*2)),.6,5.,.7,3,.6,'#7d747c')]
    return tela(J_(*L),mix((.4,7.3,27.0),(-.1,7.1,25.2),z),(-1.15,5.9,1),47,'castelo_',[FILL(-2,9,14,.6),(0,8,-4,.9,.62,.34,10)],t=t,cen=(0,5,2),ext=15,shake=.22*math.exp(-abs(x-.62)*9))
# ---- 6. os monitores
def eu_blocos(t,nx,ny,w,h,tr=0.):
    """a mesma imagem dele, com nx por ny quadrados, esticada para w x h"""
    f=lambda:tela(J_(put(CASTELO(),(0,0,-8)),dk(idle(t,head=(-3,10*math.sin(t*1.5),6*math.sin(t*2.1))),expr('feliz',ab=.2),(0,0,0),0,t,wind=.5,fala=False,sem=('sword',),hand=('L',(2.3,7.2+.3*math.sin(t*7),1.4)),maos='aberta',pulso={'L':((.3*math.sin(t*7),1,0),(0,0,1))})[0]),(.3,7.8,11.4),(.2,7.1,0),44,'castelo_',[FILL(2,9,8,.8)],t=t,v=.1,ext=9,cen=(0,6,0));return quadro_tv(f,w,h,nx,ny)
def seis(w,h):
    """o rosto dele em seis quadrados: chapeu, cabelo e pele, cachecol"""
    m=M();C=(('#e8ad2c','#f0bc3c'),('#5a3428','#e2aa7e'),('#c81e24','#a81a22'))
    for j in range(3):
        for i in range(2): x=(i-.5)*w/2;y=(1-j)*h/3;m.quad(V(x-w/4,y-h/6,0),V(x+w/4,y-h/6,0),V(x+w/4,y+h/6,0),V(x-w/4,y+h/6,0),srgb(C[j][i]),'x',v=0)
    return lum(static(m),.85)
@unico
def _sala_mon():
    m=M();chao(m,-26,26,-30,24,'#5f5866',2.6,4,.10);blocos(m,-30,30,0,46,-24,'#4c4658',6,None,(2.0,2.8),(3.4,5.6));return static(m)
MONS=((-3.0,3.0,3.2,2.4),(2.9,-.6,5.0,3.75),(-1.7,-6.0,8.4,6.3))   # x, z, largura, altura
BASE_M=(2.5,0,0)
def cai_mon(i,x,t,n=(12,9)):
    """o monitor i cai de cima e assenta; x: segundos desde a batida no chao"""
    X,z,w,h=MONS[i];k=w/3.2;y=BASE_M[i] if x>=0 else BASE_M[i]+16*(x/.32)**2;q=.10*math.exp(-max(0,x)*7)*math.sin(max(0,x)*34);return put(monitor((0,1.6*k+h/2+.0,0),w,h,(lambda a:(a[0],a[1],a[2]))(eu_blocos(t,*n,w,h)),0,1),(X,y,z),(8,-9,3)[i],1.,rot('y',(8,-9,3)[i])@rot('z',4*q*10))
def s_monitores(u,D,t):
    e=em_('monitores');c1=e('você')-.14;c2=e('ia')-.14;q1=e('travada')-.1;q2=e('esticada')-.05;q3=e('tela')-.05;b=max([0.]+[math.exp(-(u-q)*7) for q in(.42,q2,q3) if u>q])
    if u<c1:   # um maior que o outro, a mesma imagem esticada
        L=[_sala_mon(),slab((-3.0,1.25,2.8),(3.3,2.5,2.4),'#6a4a34'),slab((-3.0,2.42,2.8),(3.6,.2,2.7),'#8a6244')]+[cai_mon(i,u-q,t) for i,q in enumerate((.42,q2,q3)) if u-q>-.32]+[poeirao(V(MONS[i][0],BASE_M[i],MONS[i][1]+.8),u-q,26,3+i,.22+.10*i,.9,'#9a92a6',.45) for i,q in enumerate((.42,q2,q3))]
        lim=rampa(u,1.05,1.3)*(1-rampa(u,q2-.30,q2-.05));su=rampa(u,q2-.05,q2+.12);vi=rampa(u,q3-.1,q3+.15);o=V(.1,0,3.9);wi=math.sin(u*17);p=idle(t,spine=(4*lim,0,3*lim),head=(6*lim-10*vi,-34*(1-su)-(-30)*su*(1-vi)-26*vi,0));yaw=mix(-22,28,su);yaw=mix(yaw,168,vi)
        P=V(-2.25+.62*wi*lim,5.35+.35*math.cos(u*17)*lim,3.16);HL=('L',(1.5,4.4,.8));Q=rot('y',-yaw);HR,pr=toca(p,P,o,yaw,'R',tuple(Q@V(-.9,.35,-.05)),tuple(Q@V(0,0,-1)),'aberta','palma',.12);HR=('R',tuple(mix((-1.5,4.4,.8),HR[1],lim)))
        q,W=dk(p,mixe(mixe(expr('curioso'),expr('serio'),lim),expr('surpreso'),su),tuple(o),yaw,t,wind=.25,hand=(HR,HL),maos={'R':'aberta','L':'solta'},pulso={'R':(*pr,max(.01,lim))});L.append(q)
        if lim>.3: c,B=palma(W,'R',.10);m=M();[m.quad(*[c+B@V(*v) for v in w_],srgb('#c81e24'),'x') for w_ in(((-.5,-.0,-.6),(.7,.0,-.6),(.7,.0,.6),(-.5,.0,.6)),((-.5,-.0,.6),(.7,.0,.6),(.7,.0,-.6),(-.5,.0,-.6)))];L.append(static(m))
        z1=rampa(u,q2-.35,q2+.25);z2=rampa(u,q3-.35,q3+.25);eye=mix(mix((-1.4,6.6,20.0),(-.2,6.6,21.0),z1),(-.2,7.0,24.4),z2);at=mix(mix((-1.5,5.6,2),(.1,5.4,1),z1),(-.2,6.2,-2),z2)
        return tela(J_(*L),eye,at,47,'noite23',[(-2,6,7,.75,.75,.85,13),FILL(4,10,12,.6)],t=t,cen=(0,5,0),ext=15,shake=.34*b)
    if u<c2:   # os oculos: poe, tira, limpa, poe
        x=u-c1;d=c2-c1;z=sm(x/d);po=rampa(x,.25,.5)*(1-rampa(x,.95,1.15));li=rampa(x,1.15,1.35);o=V(0,0,3.2);fr=math.sin(x*21)*li;og=V(0,0,0);p=idle(t,spine=(3,0,0),head=(-4+22*li,10*math.sin(t*2)*(1-li),0))
        hx=mix((.0,8.0,2.75),(0,5.7,2.7),max(1-rampa(x,0,.25),li));H=(('R',tuple(hx+V(-1.30+.16*fr,-.05,0))),('L',tuple(hx+V(1.30,-.05+.10*fr,0))));sg=rampa(x,.5,.6)*(1-rampa(x,.85,.95));H=tuple((n,tuple(mix(h_,(s*1.5,4.6,.9),sg))) for (n,h_),s in zip(H,(-1,1)))
        q,W=dk(p,mixe(mixe(expr('curioso',pal=.05),expr('serio',pal=.45),po),expr('triste',pal=.3),li),tuple(o),0,t,wind=.2,hand=H,maos='pinca');mo=(palma(W,'R',.1,.3)[0]+palma(W,'L',.1,.3)[0])/2;ro=W['head'][0]@V(0,8.02,1.22)+W['head'][1];kk=max(po,sg);L=[_sala_mon(),q,cai_mon(2,9.,t),put(oculos(None,tuple(mix(mo,ro,kk)),R=W['head'][0] if kk>.5 else rot('x',18*(1-kk))),(0,0,0))]
        w2=math.sin(t*1.4);return tela(J_(*L),mix((.9,8.0,15.0),(.5,7.9,13.2),z),(-.1,7.3,1),46,'noite23',[(-2,8,4,.75,.75,.85,12),FILL(4,11,12,.75)],t=t,cen=(0,6,0),ext=11)
    x=u-c2;z=sm(x/(D-c2));bo=e('borrado')-c2;tu=rampa(x,bo+.12,bo+.42);w,h=13.4,20.1;p=idle(t,spine=(-6*(1-tu),0,0),head=(mix(-26,2,tu),mix(0,0,tu),8*tu));q,W=dk(p,expr('ironico',pal=.38),(-.3,0,6.4),mix(180,18,tu),t,wind=.3,hand=(('R',tuple(mix((-1.5,4.4,.8),(-2.3,5.5,1.4),tu))),('L',tuple(mix((1.5,4.4,.8),(2.3,5.5,1.4),tu)))),maos='aberta',pulso={'R':((-1,.15,.35),(0,1,.2),max(.01,tu)),'L':((1,.15,.35),(0,1,.2),max(.01,tu))})
    m=M();r=srgb('#8a4a3a');L=[_sala_mon(),monitor((0,2.0+h/2,-7),w,h,seis(w,h),0,0,1.0),slab((0,1.0,-7.4),(16,2.0,2.4),'#1d1c24'),q];return tela(J_(*L),mix((.8,4.4,24.5),(.3,5.0,27.5),z),mix((0,9.4,-4),(0,9.8,-4),z),50,'noite23',[(0,11,1,1.0,.72,.5,20),FILL(4,8,15,.55)],t=t,cen=(0,8,0),ext=19)
# ---- 7. os amigos
@unico
def sofa_4(cor='#8fa9a6'):
    """sofa de quatro lugares, virado para +z, assento em y=2.9, almofadas em x=-6.3, -2.1, 2.1 e 6.3 vezes .62"""
    m=M();c=srgb(cor);w=13.;box(m,(0,1.35,0),(w+1.4,1.7,4.8),'x',c*.85);[box(m,((i-1.5)*3.2,2.5,.3),(3.1,.9,4.2),'x',c*(1.15+.05*(i%2))) for i in range(4)];[box(m,((i-1.5)*3.2,4.9,-2.0),(3.1,4.4,1.1),'x',c*(1.05+.05*(i%2)),rot('x',-7)) for i in range(4)];[box(m,(s*(w/2+.35),2.9,0),(1.2,3.0,4.8),'x',c*.92) for s in(-1,1)];return static(m)
LUG=lambda i:(i-1.5)*3.2*.80
@unico
def caderno_(): m=M();c=srgb('#8f94a4');box(m,(0,0,0),(3.0,2.1,.22),'x',c);box(m,(0,0,.13),(.7,.5,.04),'x',c*1.5);return static(m)   # notebook fechado
@unico
def jornal_(tit='SÓ 1024 x 720?'):
    """jornal dobrado, frente +z, 4.4 x 5.6, centro na origem"""
    m=M();c=srgb('#e9e0cc');box(m,(0,0,-.06),(4.4,5.6,.10),'x',c);ti=srgb('#4a4448');[box(m,(-1.1+2.2*(i%2),-1.0-.30*(i//2),.0),(1.8,.10,.02),'x',ti) for i in range(10)];box(m,(0,2.45,.0),(4.0,.06,.02),'x',ti);box(m,(0,.55,.0),(4.0,2.3,.02),'x',srgb('#2a2630'));return J_(static(m),put(_texto(tit,3.9,.62,'#1b1720'),(0,2.05,.02)))
def s_amigos(u,D,t):
    e=em_('amigos');c1=e('fazia')-.16;c2=e('quando')-.10;c3=e('era')-.12;c4=e('não',1)-.12;AZ='#232a47';AM=[(0,'balconista'),(1,'vulto'),(3,'balconista')];cai=c2+.22;ri=e('ele')-.06
    def turma(olha=0.,o=0.,s=1.):
        L=[]
        for j,(i,n) in enumerate(AM):
            yy=(LUG(2)-LUG(i));p=sentado_(t*.9+j,spine=(6,0,0),head=(12*(1-olha)+4*math.sin(t*1.1+j*2),mix(8*math.sin(t*.8+j),52*np.sign(yy),olha),0));q,I_=sombra_dela(t+j,p,(LUG(i),0,.4),0,None,1.,('#1d1822','#261d24','#1f1b28')[j],n,hand=(('R',(-.70,5.2,2.3)),('L',(.70,5.2,2.3))),maos='segurar');c=I_['g'](np.array([(palma(I_['W'],'R',.1)[0]+palma(I_['W'],'L',.1)[0])/2]))[0];L+=[q,put(controle(('#5a5a64','#7a5a5a','#5a6a7a')[j]),c+V(0,.05,.1),0,1.05,rot('x',52))]
        return L
    S=[quarto_(20.5),sofa_4_(),abajur_chao((-7.2,0,-4.5))]
    ms=[put(tampo_baixo(),(0,0,7.2))]
    if u<c1:   # chega com o notebook debaixo do braco
        z=sm(u/c1);x=mix(9.2,LUG(2)+.1,min(1,u/(c1+.1)));q,I_=estudante_(t,walk(u*8.4,.9),(x,0,5.0),-90,hand=(('L',(1.35,4.7,.55)),('R',(-1.3,4.3,.6+.5*math.sin(u*8.4)))),maos={'L':'segurar','R':'solta'},cor=AZ);c=I_['g'](np.array([I_['W']['spine'][0]@V(1.45,5.2,.2)+I_['W']['spine'][1]]))[0]
        return tela(J_(*S,*turma(rampa(u,.5,1.1)),q,put(caderno_(),c,0,1.,rot('y',180+0)@rot('z',4)),*ms),mix((1.0,8.2,24.0),(.6,8.0,22.4),z),(.4,6.4,0),48,'sala23',[luz_janela(20.5,.8),(-5,11,3,1.5,1.05,.62,19),FILL(4,11,14,.85)],t=t,ext=18,cen=(0,6,1))
    ES=(LUG(2),0,.4)
    if u<c2:   # senta no lugar vazio; todos olham para o controle desligado
        x=u-c1;z=sm(x/(c2-c1));se=rampa(x,.05,.55);nt=rampa(x,.45,.9);ol=rampa(x,1.5,1.9);tr_=rampa(u,e('não')-.1,e('não')+.15);p=pm(pm(walk(u*8.4,.9),idle(t),rampa(x,0,.2)),sentado_(t,spine=(5,0,0),head=(4,-34*rampa(x,1.6,2.0)*(1-tr_)+18*tr_,0)),se);zz=mix(5.0,.4,se);q,I_=estudante_(t,p,(LUG(2)+.1*(1-se),0,zz),mix(-90,0,rampa(x,0,.4)),hand=(('L',tuple(mix((1.35,4.7,.55),(1.25,5.0,2.2),nt))),('R',tuple(mix((-1.3,4.3,.6+.5*math.sin(u*8.4)*(1-rampa(x,0,.2))),(-1.25,5.0,2.2),nt)))),maos='segurar',cor=AZ)
        c0=I_['g'](np.array([I_['W']['spine'][0]@V(1.45,5.2,.2)+I_['W']['spine'][1]]))[0];c=V(LUG(2),3.95,2.9);nb=put(caderno_(),mix(c0,c,nt),0,1.,rot('y',180+90*rampa(x,0,.4)*(1-nt)+180*nt)@rot('z',4*(1-nt))@rot('x',-86*nt))
        ab=rampa(x,1.0,1.4);L=turma((1-rampa(x,.6,1.1)));L.append(q)
        if ab<=0: L.append(nb)
        else: L+=[put(caderno_(),c,0,1.,rot('x',-86)),put(caderno_(),c+V(0,.05,1.05),0,1.,rot('x',-86+0)@I if 0 else rot('x',mix(-86,-196,ab))) if 0 else put((caderno_()[0]+V(0,1.05,0),caderno_()[1],caderno_()[2]),c+V(0,.12,1.0),0,1.,rot('x',mix(90,18,ab)))]
        return tela(J_(*S,*L,*ms),mix((.6,8.0,22.4),(.3,7.9,19.4),z),mix((.4,6.4,0),(.2,6.2,0),z),48,'sala23',[luz_janela(20.5,.8),(-5,11,3,1.5,1.05,.62,19),FILL(4,11,14,.85),(LUG(2),5.2,2.2,.35*ab,.45*ab,.65*ab,5)],t=t,ext=18,cen=(0,6,1))
    y=u-cai;k=min(1,max(0,y/.34+1)) if y<0 else 1;JP=V(LUG(2)-.6,3.05,6.9);risada=rampa(u,ri,ri+.2)*(1-rampa(u,c4-.05,c4+.2));lei=rampa(u,c4-.6,c4-.2);bz=abs(math.sin(u*13))*risada
    jn=lambda o,R,s=1.:put(J_(jornal_(),put(eu_blocos(t,20,11,3.9,2.15),(0,.55,.02))),o,0,s,R)
    if c3<=u<c4:   # a noticia, de perto: a foto borrada
        x=u-c3;z=sm(x/(c4-c3));L=[tampo_baixo(),jn((0,3.72,.2),rot('y',-5)@rot('x',-90),1.)];return tela(J_(*L),mix((.5,12.6,5.4),(.2,10.6,3.8),z),mix((.1,3.6,.2),(0,3.6,-.4),z),40,'noite23',[(-3,9,4,1.0,.8,.6,14),(3,8,3,.5,.55,.7,12)],t=t,ext=8,cen=(0,3,0))
    x=u-(c4 if u>=c4 else c2);pa=u>=c4;ca=V(LUG(2),2.9,1.4);p=sentado_(t,spine=(mix(16,-10,risada)+5*bz,0,0),head=(mix(14,-20,risada)+8*bz,0,0));p=pm(p,sentado_(t,spine=(20,0,0),head=(24,0,0)),rampa(u,c4,c4+.25)) if pa else p
    H=(('R',tuple(mix((-1.1,4.7,2.0),(-.7,4.4,1.3),risada))),('L',tuple(mix((1.1,4.7,2.0),(1.9,5.6+.5*bz,2.3),risada))));q,I_=estudante_(t,p,ES,0,hand=H,maos={'R':'solta','L':'aberta'},cor=AZ)
    pj=JP if y>=0 else JP+V(1.2*math.sin(y*9),18*(y/.55)**2,0);Rj=rot('y',8)@rot('x',-90+(26*math.sin(y*12) if y<0 else 0))
    L=turma(1. if pa else rampa(y,.0,.3)*(1-risada)+risada*.9);L+=[q,jn(pj+V(0,.7,0),Rj,.62) if y>-.55 else None,put(caderno_(),(LUG(2)-4.0,3.78,7.0),0,1.,rot('y',-12)@rot('x',-90))];z=sm(x/((D-c4) if pa else (c3-c2)))
    eye=mix((.8,8.6,20.5),(1.2,8.3,17.6),z) if not pa else mix((1.5,8.2,19.0),(1.6,7.9,16.4),z);at=mix((.6,5.8,0),(1.2,5.8,0),z) if not pa else (1.2,6.0,0)
    return tela(J_(*S,*L,*ms),eye,at,48,'sala23',[luz_janela(20.5,.8),(-5,11,3,1.5*(1-.3*pa),1.05*(1-.3*pa),.62*(1-.3*pa),19),FILL(4,11,14,.85-.25*pa)],t=t,ext=18,cen=(0,6,1))
def sofa_4_(): q=sofa_4();return put((q[0]*V(.80,1,1),q[1],q[2]),(0,0,0))
@unico
def tampo_baixo():
    m=M();c=srgb('#7a5a3c');[box(m,((i-1.5)*2.0,3.5,0),(1.96,.3,3.4),'x',c*(1+.08*(i%2))) for i in range(4)];[box(m,(s*3.5,1.7,z),(.35,3.4,.35),'x',c*.7) for s in(-1,1) for z in(-1.2,1.2)];return static(m)
@unico
def abajur_chao(o):
    m=M();lathe(m,[(0,1.2),(.2,1.1),(.3,.12),(9.0,.12)],'x',srgb('#3a2a26'),o,seg=8);l=M();lathe(l,[(8.6,1.7),(11.0,1.0)],'x',srgb('#ffd08a'),o,seg=10);q=static(l);q[2][:]=1.4;return join(static(m),q)
def janela_acesa(t,k=1.):
    """a janela da torre, com a sombra do estudante trabalhando. k: quanto da luz esta acesa"""
    w,h=3.1,4.4;m=M();[box(m,(sx*(w/2+.18),0,.05),(.36,h+.7,.5),'x',srgb('#5a5262')) for sx in(-1,1)];[box(m,(0,sy*(h/2+.18),.05),(w+.7,.36,.6),'x',srgb('#5a5262')) for sy in(-1,1)];fr=static(m);p=slab((0,0,-.10),(w,h,.05),'#ffc766' if k>.02 else '#1a1c2c',.10+1.9*k)
    q,_=vulto(t,(-.45,-3.15),.02,.50,sentado_(t,spine=(14,0,0),head=(6+3*math.sin(t*1.3),0,0)),'#120d10','#1c1418',90,hand=(('R',(-.6,5.6+tecla_(t,'R'),2.6)),('L',(.6,5.6+tecla_(t,'L'),2.6))));c=q[0].mean(1);b=(c[:,1]>-h/2)&(np.abs(c[:,0])<w/2)
    m=M();box(m,(1.0,-.25,.10),(.12,1.25,.06),'x',srgb('#120d10'));box(m,(.98,-1.05,.10),(.10,.6,.06),'x',srgb('#120d10'));box(m,(.45,-1.45,.10),(2.3,.16,.06),'x',srgb('#120d10'));[box(m,(-1.15,-2.1+.22*i,.12),(.62-.05*(i%2),.17,.05),'x',srgb('#120d10')) for i in range(9)];return put(J_(fr,p,(q[0][b],q[1][b],q[2][b]) if k>.05 else None,static(m) if k>.05 else None),TJ)
from pistas import vulto
# ---- 8. a corrida
def estoura(q,x,o,forca=15.,cel=1.7,seed=3,chao_=0.):
    """a malha se parte em blocos que voam de o e caem. x: segundos desde o estouro"""
    if x<=0: return q
    T,C,E=q;c=T.mean(1);k=np.floor(c/cel).astype(int);_,v=np.unique(k,axis=0,return_inverse=True);v=v.ravel();r=np.random.default_rng(seed);L=[]
    for j in range(v.max()+1):
        b=v==j;ct=c[b].mean(0);d=ct-V(*o);d=d/(np.linalg.norm(d)+.3)+r.normal(0,.25,3)+V(0,.45,.35);R=eul(*(r.uniform(-420,420,3)*x));p=ct+d*forca*x*r.uniform(.7,1.3)-V(0,17*x*x,0);p[1]=max(p[1],chao_+.3);L.append(((T[b]-ct)@R.T*max(.15,1-.35*x)+p,C[b],E[b]))
    return join(*L)
def cadeadao(t,treme=0.):
    """o cadeado enorme da resolucao, pe em y=0"""
    q=cadeado((0,0,0),0,8.);p=J_(slab((0,2.72,2.35),(8.6,2.0,.3),'#2b2124'),lum(put(_texto('1024 x 720',7.2,1.35,'#ffd257'),(0,2.72,2.55)),.8));T=J_(q,p);return put(T,(0,4.3,0),0,1.,rot('z',treme))
def grao(o,s=1.,yaw=0,t=0): return J_(put(J_(slab((0,0,0),(.30,.40,.05),'#fff3c4',2.0),slab((0,.05,.03),(.18,.04,.02),'#c87a1e',.8),slab((0,-.06,.03),(.18,.04,.02),'#c87a1e',.8)),o,yaw,s,rot('y',yaw)@rot('z',12*math.sin(t*5))),motes(t,10,o,(.9*s,.9*s,.9*s),3,'#ffe08a',.03,.6,2.4))
def trilho(z0,z1,t,x=0.):
    """linha de luz no chao, em pedacos: um por tecla"""
    m=M();c=srgb('#ffd98a');z=z0
    while z<z1-.1: box(m,(x+.0,.06,z+.95),(.75,.08,1.7),'x',c);z+=2.1
    q=static(m);return lum(q,1.9) if len(q[2]) else None
@unico
def foto_(w=2.0,h=3.5):
    """uma foto de celular: entardecer na serra"""
    m=M();q=lambda x0,x1,y0,y1,z,c:m.quad(V(x0,y0,z),V(x1,y0,z),V(x1,y1,z),V(x0,y1,z),srgb(c),'x',v=0);[q(-w/2,w/2,-h/2+h*i/6,-h/2+h*(i+1)/6,0,c) for i,c in enumerate(('#2a4a3a','#3f6a4a','#e8925a','#f0b070','#8ab0d0','#5a8ac0'))];[m.tri(V(-w*.5+w*.28*i,-h*.17,.01),V(-w*.5+w*.28*(i+2),-h*.17,.01),V(-w*.5+w*.28*(i+1),h*(.10+.07*(i%2)),.01),srgb(('#4a4a6a','#3a3a58','#5a4a68')[i%3]),'x') for i in range(3)];lathe(m,[(.012,.26),(.013,.01)],'x',srgb('#ffe9a8'),(.4,.55,0),rot('x',90),seg=14);return lum(static(m),.8)
def celular23(o,yaw=0,s=1.,R=None): m=M();box(m,(0,0,-.09),(2.24,4.3,.2),'x',srgb('#17161c'));return put(J_(static(m),put(foto_(),(0,0,.03))),o,yaw,s,R)
def parede_mon(t,on,n=(3,5)):
    """muitas telas no escuro, que vao acendendo com ele nitido. on: quantas ja acenderam"""
    w,h=4.4,3.0;im=quadro_tv(lambda:tela(J_(put(CASTELO(),(0,0,-8)),dk(idle(t,head=(-3,8*math.sin(t*1.7),5*math.sin(t*2.6))),expr('feliz',ab=.35),(0,.25*abs(math.sin(t*6)),0),0,t,wind=.6,fala=False,sem=('sword',),hand=(('L',(2.3,7.6+.3*math.sin(t*9),1.2)),('R',(-1.5,4.6,.9))),maos='aberta',pulso={'L':((.35*math.sin(t*9),1,0),(0,0,1))})[0]),(.2,7.2,12.4),(.1,6.9,0),44,'castelo_',[FILL(2,9,8,.9)],t=t,v=.1,ext=9,cen=(0,6,0)),w,h,66,45);L=[];r=np.random.default_rng(7);od=sorted(range(n[0]*n[1]),key=lambda i:abs(i%3-1)*1.1+abs(i//3-2)*1.4+r.uniform(0,.7))
    for g,i in enumerate(od): x=(i%3-1)*5.3+.35*((i//3)%2-.5);y=(i//3-2)*4.0;k=min(1,max(0,on-g));q=_monitor(w,h,0);L.append(put(J_(q,(im[0]*V(1,min(1,k*2.5),1)+V(0,0,.02),im[1]*1.35,im[2]) if k>.05 else None),(x,y,-.5*abs(i%3-1)),(i%3-1)*-7))
    return join(*L)
def s_corrida(u,D,t):
    e=em_('corrida');c0=e('relógio')-.14;c1=e('contar')-.02;c2=e('ele')-.14;c3=e('com',1)-.10;c4=e('ele',1)-.16;c5=e('botou')-.16;co=e('começa')-.05;dv=e('destrava')+.30;im_=e('imagem')-.02;ES=V(-2.7,0,-.9);w,h=7.0,4.55
    if u<c0:   # a noite do lancamento: o jogo acende na tela
        z=sm(u/c0);li=rampa(u,e('sai')-.12,e('sai')+.02);q,_=digitando(t,tuple(ES),180,head=(3,-12,0));q2=quadro_tv(lambda:no_vidro(t,u),w,h,64,42) if li>.02 else None
        if q2 is not None: q2=(q2[0]*V(1,li,1),q2[1],q2[2])
        L=[quarto_(24.),tampo((0,0,-5.3),12.6,3.9,MESA_Y,'#74503a'),put(livros(17,3),(-4.95,MESA_Y,-5.7)),put(livros(4,8,2.2),(4.9,MESA_Y,-4.6)),put(cadeira('#3c4658'),(ES[0],0,ES[2]+.35),180),q,monitor((1.75,MESA_Y+1.6+h/2,-6.0),w,h,q2,-6),put(teclado('#2b2a33'),(-1.95,MESA_Y,-3.75),0,.85),put(caneca_('#c8503a'),(1.0,MESA_Y,-3.9),20,1.),put(crono(0,0,2.25),(2.6,14.9,-8.5),0,1.,rot('z',1.5*math.sin(t*2)))]
        return tela(J_(*L),mix((1.6,10.4,17.6),(1.5,10.6,14.6),z),mix((.6,9.2,-5),(1.2,9.6,-6),z),50,'noite23',[(1.8,8.4,-2.6,.15+.45*li,.18+.54*li,.24+.71*li,11),luz_janela(24.,.7),FILL(4,14,6,.45,18),(2.6,15,-5.5,.55,.42,.24,8)],t=t,ext=22,cen=(0,7,-2))
    if u<c1:   # as maos no teclado; o relogio dispara
        x=u-c0;z=sm(x/(c1-c0));y=u-co;q,I_=digitando(t*1.5,tuple(ES),180,head=(12,4*math.sin(t*2),0));m=M();r=np.random.default_rng(int(t*16));B=V(-1.95,MESA_Y,-3.75)
        for _ in range(3): box(m,B+V((-1.44+.24*r.integers(0,13))*.85,.36,(-.36+.24*r.integers(0,4))*.85),(.17,.06,.16),'x',srgb('#ffd98a'))
        mn=max(0,y)**1.6*2.4;L=[slab((0,13,12),(60,40,.5),'#3f3a58'),tampo((0,0,-5.3),12.6,3.9,MESA_Y,'#74503a'),put(cadeira('#3c4658'),(ES[0],0,ES[2]+.35),180),q,put(teclado('#4a4854'),B,0,.85),lum(static(m),2.2)]
        eye=mix((-6.6,9.6,-13.4),(-6.0,9.0,-12.2),z);at=(-1.7,7.0,-2.6);L.append(na_tela(eye,at,44,.36,.68,8.,put(crono(mn,(max(0,y)*1100)%360,1.),R=rot('z',5*math.sin(t*22)*math.exp(-max(0,y)*3)*(y>0)))))
        return tela(J_(*L),eye,at,44,'sala23',[(-1.9,6.4,-6.4,1.0,1.1,1.4,11),FILL(2,11,-9,.9)],t=t,cen=(-2,5,-2),ext=10)
    if u<c2:   # dentro do jogo: ele corre atras da linha de luz
        x=u-c1;z0=-27+11.2*x;fr=z0+4.6+.9*math.sin(x*3)+2.1*int(max(0,x*5.3)%1<.5);p=corre(u*11.5,1.,head=(6,0,0));q,W=dk(p,mixe(expr('determinado'),expr('feliz'),.35),(0,0,z0),0,t,wind=1.,sem=('sword',),hand=('R',(-.75,5.6,3.0)),maos={'R':'aberta','L':'punho'})
        L=[CASTELO(),q,trilho(-30,fr,t),motes(t,30,(0,5,z0+4),(12,10,16),8,'#ffd9a0',.06,.8,2.)];eye=V(1.1,4.0,z0+18.0);at=V(.1,5.0,z0);k=x/(c2-c1);mn=4+17.5*k;ck=na_tela(eye,at,48,.62,.75,9.,put(crono(mn,(u*1300)%360,.86),R=rot('z',4*math.sin(t*9))));L.append(ck);cm=(eye,at,48)
        im=tela(J_(*L),eye,at,48,'castelo_',[FILL(4,9,z0+11,.6),(0,2,fr-1,1.0,.75,.35,9)],t=t,cen=(0,5,z0),ext=15,shake=.10);a=proj(*cm,ck[0].reshape(-1,3).mean(0))[0];return emb(im,50,[rosto_em(W,cm,2.0,17),(a[0],a[1],im.shape[1]*.205,0)])
    if u<c3:   # o cadeado da resolucao
        x=u-c2;y=u-dv;z=sm(x/(c3-c2));OC=V(2.15,0,-13);BF_=OC+V(0,4.3+.05*8,2.6);o=V(-2.75,0,-5.4);es=rampa(y,-.02,.08);p=idle(t,spine=(4-10*es,0,0),head=(-10,14,0));q,W=dk(p,mixe(expr('curioso'),expr('surpreso',ab=.7),es),tuple(o),mix(26,14,es),t,wind=.5+.6*es,sem=('sword',),hand=(('R',tuple(mix((-1.4,4.6,.8),(-1.5,7.6,1.7),es))),('L',tuple(mix((1.5,4.8,1.6),(1.5,7.6,1.7),es)))),maos={'R':'aberta','L':'aberta'})
        L=[CASTELO(),q];tre=1.4*math.sin(t*40)*rampa(y,-.30,-.02)
        lk=put(cadeadao(t,tre),OC);L.append(lk if y<=0 else abre_visao(estoura(lk,y,OC+V(0,4.5,-2)),(-.2,6.2,14.),W['head'][0]@V(0,8,0)+W['head'][1],2.8))
        if y<0: k=1-min(1,-y/.62);L.append(grao(mix(V(6.5,15,2),BF_,k**1.5)+V(0,1.6*math.sin(math.pi*k),0),2.0,0,t)) if y>-.62 else None
        if y>0: L+=[burst(OC+V(0,5,2),y,110,'#ffd27a',4,22,.24,.8),grao(mix(BF_,V(-1.2,8.0,-2.2),rampa(y,.2,.9)),2.0,0,t)]
        eye=mix((-.2,6.2,16.4),(-.3,6.4,15.0),z);at=mix((.2,5.4,-8),(.1,5.2,-8),z);cm=(eye,at,48);mn=21.5+1.5*rampa(u,c2,dv);ck=na_tela(eye,at,48,-.60,.80,9.,put(crono(mn,(u*1300)%360 if y<0 else 9*math.sin(y*46)*math.exp(-y*8),.86,None if y<0 else '23:00',cor='#fff0c8' if y<0 else '#ffd257')),1+.4*math.exp(-max(0,y)*5)*(y>0));L.append(ck)
        im=tela(J_(*L),eye,at,48,'castelo_',[FILL(2,9,7,.6),(*(OC+V(0,6,5)),2.2*math.exp(-max(0,y)*3)*(y>0),1.6*math.exp(-max(0,y)*3)*(y>0),.8*math.exp(-max(0,y)*3)*(y>0),20)],t=t,cen=(0,5,-6),ext=16,shake=.8*math.exp(-max(0,y)*5)*(y>0));a=proj(*cm,ck[0].reshape(-1,3).mean(0))[0];tx=proj(*cm,OC+V(0,7.02,2.6))[0];r=im.shape[1]*.205
        nit=[rosto_em(W,cm,2.0,15),(a[0],a[1],r*(1+.4*math.exp(-max(0,y)*5)*(y>0)),0)]+([(tx[0]+dx*r,tx[1],r*.58,0) for dx in(-.95,-.3,.35,.95)] if y<0 else []);return varre(im,-.1+1.25*rampa(u,im_,im_+.42),46,nit)
    if u<c4:   # menor que uma foto de celular
        x=u-c3;z=sm(x/(c4-c3));fo=rampa(u,e('foto')-.30,e('foto')+.02);ri=rampa(u,e('celular')+.1,e('celular')+.4);p=idle(t,spine=(5,0,0),head=(mix(6,2,ri)+3*math.sin(t*11)*ri,mix(-24,14,fo),4*math.sin(t*1.6)));q,W=dk(p,mixe(expr('curioso',pal=.32),expr('feliz',ab=.4),ri),(0,0,0),0,t,wind=.35,sem=('sword',),hand=(('R',(-1.55,6.95+.05*math.sin(t*3),2.75)),('L',tuple(mix((1.7,3.9,1.0),(2.3,4.7,1.75),fo)))),maos={'R':'pinca','L':'segurar'},pulso={'R':((.2,.9,.45),(.5,-.2,1)),'L':((-.1,.75,.65),(-1,.1,.1),max(.01,fo))})
        gp=palma(W,'R',.05,.62)[0]+V(.10,.42,.12);L=[CASTELO(),q,grao(gp,1.25,0,t),put(celular23((0,0,0)),palma(W,'L',.16,.10)[0]+V(-.30,1.05,.22),-6,.66),brilhinho(gp+V(0,.1,.3),.5+.5*abs(math.sin(t*4)),(0,8,14),.75)]
        return tela(J_(*L),mix((.2,8.0,15.8),(.2,7.8,13.6),z),(.15,7.2,0),44,'castelo_',[FILL(3,9,9,.75),(gp[0],gp[1],gp[2]+1.2,.9,.7,.35,4)],t=t,cen=(0,6,0),ext=11)
    if u<c5:   # testa por mais algumas horas: o ceu clareia e as canecas aumentam
        x=u-c4;z=sm(x/(c5-c4));k=rampa(x,.1,c5-c4-.1);hh=24+5.8*k;q,_=digitando(t*1.4,tuple(ES),180,head=(4,-12+6*math.sin(t*3),0));f=lambda:tela(J_(put(CASTELO(),(0,0,-8)),dk(corre(t*11),expr('feliz',ab=.4),(3.2*math.sin(t*2.6),1.4*abs(math.sin(t*5.2)),0),70*math.cos(t*2.6),t,wind=.9,fala=False,sem=('sword',))[0]),(.0,6.6,17),(0,5.8,0),44,'castelo_',[FILL(2,9,8,.8)],t=t,v=.15,ext=10,cen=(0,6,0))
        L=[quarto_(hh%24),tampo((0,0,-5.3),12.6,3.9,MESA_Y,'#74503a'),put(livros(17,3),(-4.95,MESA_Y,-5.7)),put(livros(4,8,2.2),(4.9,MESA_Y,-4.6)),put(cadeira('#3c4658'),(ES[0],0,ES[2]+.35),180),q,monitor((1.75,MESA_Y+1.6+h/2,-6.0),w,h,quadro_tv(f,w,h,140,91),-6),put(teclado('#2b2a33'),(-1.95,MESA_Y,-3.75),0,.85)]+[put(caneca_(('#c8503a','#4f7a86','#d8a84a')[i]),((1.0,2.0,.4)[i],MESA_Y,(-3.9,-4.1,-4.6)[i]),20+70*i,1.) for i in range(1+int(k*2.6))]
        L.append(put(crono((60*k*4)%60,(k*1440/2)%360,2.25,f'{int(1+3*k):02d} H'),(2.6,14.9,-8.5)));d=ceu_dia(hh%24)[1];return tela(J_(*L),mix((.9,10.4,19.0),(.8,10.4,17.4),z),(.6,9.1,-5),50,'noite23',[(1.8,8.4,-2.6,.60,.72,.95,11),luz_janela(hh%24,.9),FILL(4,14,6,.45+.3*d,18),(2.6,15,-5.5,.55,.42,.24,8)],t=t,ext=22,cen=(0,7,-2))
    x=u-c5;z=sm(x/(D-c5));on=1+14.5*rampa(u,e('internet')-.1,e('mundo')+.35);L=[parede_mon(t,on),slab((0,0,-3),(60,60,.4),'#1b1926')];gx=rampa(x,0,.42)
    if gx<1: L.append(grao(mix(V(1.5,-9,9),V(0,0,.6),gx),2.4,0,t))
    return tela(J_(*L),mix((.0,-.2,12.),(.0,-.3,25.5),sm(min(1,x/1.9))),(0,-.3,0),44,'noite23',[(0,0,9,.35+.045*on,.32+.040*on,.36+.040*on,24)],t=t,cen=(0,0,0),ext=20)
# ---- 10. a estatua
def ouro_(q): g=q[1].mean(1,keepdims=True)**.35;return q[0],srgb('#e8a92e')*(.55+.9*g),np.full(len(q[2]),.10)
@unico
def _raio():
    P=[(.1,2.6),(-.75,.35),(-.05,.35),(-.45,-1.9),(.95,.85),(.20,.85),(.75,2.6)];m=M();c=srgb('#fff0a8')
    for z,n in((.14,1),(-.14,-1)):
        for a,b,d in((0,1,2),(0,2,5),(0,5,6),(2,3,4),(2,4,5)): q=[V(*P[i],z) for i in(a,b,d)];m.tri(*(q if n>0 else q[::-1]),c,'x')
    for i in range(7): a,b=P[i],P[(i+1)%7];m.quad(V(*a,.14),V(*a,-.14),V(*b,-.14),V(*b,.14),c*.7,'x');m.quad(V(*a,-.14),V(*a,.14),V(*b,.14),V(*b,-.14),c*.7,'x')
    return lum(static(m),1.5)
@unico
def _base_est():
    m=M();c=srgb('#7a7484');box(m,(0,.35,0),(7.4,.7,6.0),'x',c);box(m,(0,2.1,0),(6.2,3.0,4.8),'x',c*1.12,tap=(.95,.95));box(m,(0,3.75,0),(6.8,.5,5.4),'x',c*1.25);box(m,(0,2.1,2.42),(5.3,2.3,.16),'x',srgb('#c9963c'));box(m,(0,2.1,2.50),(4.9,1.95,.12),'x',srgb('#2b2124'))
    return J_(static(m),lum(put(_texto('O GÊNIO',4.0,.62,'#ffd257'),(0,2.55,2.60)),.7),lum(put(_texto('DOS 23 MINUTOS',4.5,.50,'#ffd257'),(0,1.65,2.60)),.7))
def bilhete_est(o,R=I,s=1.):
    """papel com barbante: o alto do barbante na origem"""
    m=M();c=srgb('#e9ddc0');b=srgb('#c9ae7c');box(m,(0,-3.1,0),(4.4,2.3,.08),'x',c)
    for sx in(-1,1): a=V(sx*.75,.1,-.5);d=V(sx*1.7,-2.0,0);e_=d-a;box(m,(a+d)/2,(.07,np.linalg.norm(e_),.07),'x',b,align(V(0,1,0),e_))
    return put(J_(static(m),put(_texto('NÃO FOI',3.6,.72,'#8a1c1c'),(0,-2.62,.07)),put(_texto('BEM ASSIM',3.9,.72,'#8a1c1c'),(0,-3.58,.07))),o,0,s,R)
def s_estatua(u,D,t):
    e=em_('estatua');c1=e('só')-.16;pe=e('desmentiu')+.05;SE=1.32;YB=4.0
    ps=idle(0,spine=(-4,0,0),head=(-10,10,0),thighL=(-14,0,8),thighR=(10,0,-8));est,I_=sem_rosto('jogador',ps,'neutro',(0,0,0),0,0,1.,hand=(('R',(-1.7,9.3,1.0)),('L',(1.45,4.7,-.1))),maos={'R':'punho','L':'punho'},pulso={'R':((0,.5,1),(1,0,0))});hr=I_['g'](np.array([palma(I_['W'],'R',.1,.1)[0]]))[0];est=J_(ouro_(est),put(_raio(),hr+V(0,.2,.2),0,1.,rot('z',14)));E_=lambda q:put(q,(0,YB,0),0,SE)
    A=u<c1;L=[CASTELO(),_base_est(),E_(est),motes(t,24,(0,12,2),(12,16,6),8,'#ffd98a',.06,1.,2.)]
    GEN=(('loiro',4.7,4.6),('mulher',-5.7,.4),('jogador',-3.9,-4.4),('jovem',-7.0,-4.2),('touca',7.3,-4.8));m=M();[box(m,(4.9+sx,3.4,-1.25),(.26,6.8,.26),'x',srgb('#6a4630')) for sx in(-1.05,1.05)];[box(m,(4.9,.6+1.1*i,-1.25),(2.1,.2,.34),'x',srgb('#8a6244')) for i in range(6)];L.append(static(m))
    if A:   # a festa; atras, a sombra dele chega e sobe
        z=sm(u/c1);p=povo.faz('danca','jogador',t*1.15);q,W=dk(p,expr('feliz',ab=.55),(-3.9,.25*abs(math.sin(t*6)),4.6),16,t,wind=.6,sem=('sword',));L.append(q)
        for i,(n,x,zz) in enumerate(GEN): L.append(morador(n,povo.faz('danca' if i%2 else 'acena',n,t,i),'feliz',(x,.2*abs(math.sin(t*6+i)),zz),-10*np.sign(x),t,.88,i)[0])
        an=min(1,max(0,(u-1.0)/1.5));sb=min(1,max(0,(u-2.7)/(c1-2.9)));f=1-abs(2*sb-1)**6 if 0<sb<1 else 0;p=pm(walk(u*8.6,.8) if an<1 else idle(t),walk(sb*19,1.1,spine=(8,0,0)),f);q,_=estudante_(t,p,(mix(10.6,4.9,an),6.2*sb,-1.15),mix(-90,-35,rampa(u,2.4,2.8)),1.,'#1c2036',hand=(('R',(-.7,6.6+.8*math.sin(sb*19),1.9)),('L',(.7,6.6-.8*math.sin(sb*19),1.9))) if f>.3 else None);L.append(q)
        r=np.random.default_rng(4)
        for i in range(11):   # os chapeus sobem das maos e voltam
            f=(t*.62+i*.37)%1;x=r.uniform(-6,6);zz=r.uniform(-2.5,2.6);h=chapeu();L.append(put((h[0],h[1]*(srgb(('#e8b84a','#a8483a','#4f7a86','#7a9a5a')[i%4])/srgb('#e8b84a')),h[2]),(x,8.5+24*f*(1-f)*(1.+.3*(i%3)),zz),0,.62,eul(f*300+i*40,i*50,f*200)))
        L+=[confetinho((r.uniform(-6,6),18-((t*3+i*1.3)%15),r.uniform(-2,3)),t*.5+i,1.3,('#ff4a36','#ffc24a','#6fb8ea')[i%3],70*i) for i in range(22)]
        return tela(J_(*L),mix((.6,5.4,29.5),(.2,5.9,27.0),z),mix((-.1,9.4,0),(-.1,9.3,0),z),51,'castelo_',[FILL(3,9,14,.75),(0,17,8,1.0,.78,.42,14)],t=t,cen=(0,8,2),ext=17)
    x=u-c1;y=u-pe;z=sm(x/(D-c1));so=rampa(x,.05,.45);ho=rampa(y,-.28,.02);de=rampa(y,.10,.5);vi=rampa(y,.10,.45);lb=rampa(y,.35,.75)   # do alto da escada ele laca o pescoco da estatua
    ne=I_['W']['head'][0]@V(0,6.95,.75)+I_['W']['head'][1];NE=V(*I_['g'](np.array([ne]))[0])*SE+V(0,YB,.55);OS=V(4.9,6.2,-1.15);RY=rot('y',-35);hm=mix(V(.9,6.0,1.9),V(.9,7.95,1.6),so);hm=mix(hm,V(.6,7.3,2.0),ho);bp=mix(OS+RY@V(0,hm[1],hm[2]+.1)+V(0,0,.55),NE,ho)+V(0,1.3*math.sin(math.pi*ho),0)
    es_,_=estudante_(t,idle(t,spine=(8*ho*(1-de),0,0),head=(4,-10,8*math.sin(t*1.5))),tuple(OS),-35,1.,'#1c2036',hand=tuple((n,tuple(mix(V(sx*hm[0],hm[1],hm[2]),V(sx*1.45,4.5,.8),de))) for n,sx in(('R',-1),('L',1))),maos='pinca' if de<.4 else 'solta');L+=[es_,bilhete_est(bp,rot('z',7*math.sin(max(0,y)*6)*math.exp(-max(0,y)*1.8)),1.0)]
    for i,(n,gx,zz) in enumerate(GEN): L.append(morador(n,pm(povo.faz('danca' if i%2 else 'acena',n,t,i),idle(t+i,head=(-16,0,0)),rampa(y,.05+.05*i,.4+.05*i)),'surpreso' if y>.15 else 'feliz',(gx,0,zz),mix(-10*np.sign(gx),-10*np.sign(gx)-150*np.sign(gx),rampa(y,.10+.06*i,.5+.06*i)),t,.88,i)[0])
    p=pm(povo.faz('danca','jogador',t*1.15),idle(t,spine=(-3,0,0),head=(-20*vi*(1-lb)+4*lb,20*vi*(1-lb),0)),vi);yaw=mix(mix(10,150,vi),24,rampa(u,D-1.15,D-.75));q,W=dk(p,mixe(expr('feliz',ab=.5),expr('ironico',pal=.2),vi),(-4.6,0,4.6),yaw,t,wind=.35,sem=('sword',),hand=None);L.append(q)
    return tela(J_(*L),mix((.4,8.2,27.0),(-.1,8.5,25.2),z),mix((-.2,9.9,0),(-.3,9.7,0),z),50,'castelo_',[FILL(3,12,13,.8),(1,17,8,.8,.64,.38,13)],t=t,cen=(0,9,1),ext=16)
# ---- 11. a resposta: a fila de relogios
HORAS=[(4,10),(2,35),(5,5),(1,20),(3,50),(0,45),(4,40),(2,10),(3,15),(5,30),(1,55),(4,25),(0,30),(3,35),(2,50),(5,15),(1,5),(4,55),(3,0),(2,20)]
PF=lambda i:V(-1.45+1.10*i,6.3,4.5-6.4*i)
def s_resposta(u,D,t):
    e=em_('resposta');c1=e('não')-.10;an=e('ele')-.1;L=[slab((8,-.3,-50),(120,.5,160),'#2a2632')];R0=2.5;k=rampa(u,c1,c1+1.9);an_=max(0,u-an);fz=[]
    WZ=lambda x_:PF(1)[2]-3.0+6.0*x_   # onde ele esta, andando para a frente
    zd=mix(PF(3)[2]-1.0,PF(0)[2]-2.6,rampa(u,an,e('sorte')+.1)**1. if 0 else min(1,max(0,(u-an)/(e('sorte')-an+.35))));xd=np.interp(-zd,[-PF(0)[2],-PF(8)[2]],[PF(0)[0],PF(8)[0]])+3.55
    for i in range(21):
        P=PF(i);d=zd-P[2];ba=5.5*math.sin((d-.4)*2.1)*math.exp(-(d-.4)*.55) if d>.4 and i>0 else 0;ch=slab((0,R0*1.55+9,0),(.10,18,.10),'#c9963c')
        if i==0: q=crono(23,0,R0,'23:00','#ffd257',py=.46)
        else: h_,m_=HORAS[i-1];mm=(m_+t*.4)%60;q=crono(mm,(h_+mm/60)*30,R0,f'{h_:02d}:{m_:02d}',py=.46)
        L.append(put(J_(q,ch),P+V(0,9,0),0,1.,rot('z',ba+.8*math.sin(t*1.1+i)) if 0 else None) if 0 else (lambda a,R:(((a[0]-V(0,14,0))@R.T+V(0,14,0)+P),a[1],a[2]))(J_(q,ch),rot('z',ba+.7*math.sin(t*1.1+i))))
        if k>.02 and i<7: fz.append((P[0]+.5,P[1]+3,P[2]+4,.85*k,.62*k,.34*k,9))
    if k>.02:
        se=rampa(u,e('sem')-.2,e('mágica'));par=rampa(u,e('sorte')-.1,e('sorte')+.35);i_=min(range(1,4),key=lambda j:abs(PF(j)[2]-zd-.8));p=pm(walk(-zd*-.80,.75,head=(2,-20,0)),idle(t,spine=(2,0,0),head=(5,mix(-22,0,par),0)),par);o=V(xd,0,zd);tq=max(range(0,5),key=lambda j:-abs(PF(j)[2]-zd-1.2));Q=PF(tq)+V(R0*1.10,-.1,.1);al=max(0,1-abs(PF(tq)[2]-zd-1.2)/2.6);HR,pr=toca(p,Q,tuple(o),0,'R',(-.5,.4,.8),(-1,0,-.1),'aberta','palma',.12);HR=('R',tuple(mix((-1.6,4.9,1.1),HR[1],sm(min(1,al*1.6)))))
        q,W=dk(p,mixe(expr('curioso'),expr('serio',pal=.12),se),tuple(o),0,t,wind=.25,sem=('sword',),hand=(HR,('L',(1.5,4.5,.6))),maos={'R':'aberta','L':'solta'},pulso={'R':(*pr,max(.01,.6*sm(min(1,al*1.6))))});L.append(q);fz.append((o[0]+2.5,9.5,o[2]+6,.95*k,.78*k,.58*k,11))
    L.append(motes(t,40,(4,7,-8),(18,14,40),8,'#ffd98a',.05,.4,1.4));P0=PF(0);a0=mix(P0+V(0,-.2,10.4),P0+V(0,-.35,8.6),rampa(u,0,c1));e1=V(2.9,15.0,25.5);e2=V(1.9,12.2,22.0);eye=mix(a0,mix(e1,e2,rampa(u,c1+1.9,D)),k);at=mix(P0+V(0,-.65,0),mix(V(2.3,6.6,-12),V(1.3,6.4,-6),rampa(u,c1+1.9,D)),k)
    return tela(J_(*L),eye,at,46,'breu23',[(P0[0]+1.5,P0[1]+3,P0[2]+6,.95,.74,.46,11),*fz],t=t,cen=(1,5,-3),ext=18)
# ---- 12. as madrugadas
def chave23(n=6.,t=0,so=None):
    """a chave que ele monta, em pe, com a argola em cima e 4.4 de altura; n: pecas ja encaixadas (0 a 6)"""
    P=[];c=srgb('#e0a63c')
    def f(g):
        m=M();g(m);return static(m)
    def anel(m):
        for i in range(14): a,b=[V(.72*math.cos(q),1.55+.72*math.sin(q),0) for q in(2*math.pi*i/14,2*math.pi*(i+1)/14)];d=b-a;box(m,(a+b)/2,(.26,np.linalg.norm(d)+.08,.30),'x',c,align(V(0,1,0),d))
    P=[lambda m:lathe(m,[(-2.2,.20),(.75,.21)],'x',c,seg=9),anel,lambda m:[lathe(m,[(y-.10,.33),(y+.10,.33)],'x',c*1.15,seg=9) for y in(.42,.05)],lambda m:box(m,(.52,-1.95,0),(.80,.30,.24),'x',c*1.1),lambda m:box(m,(.42,-1.45,0),(.60,.30,.24),'x',c*1.1),lambda m:box(m,(.58,-.95,0),(.92,.30,.24),'x',c*1.1)];L=[]
    for i,g in enumerate(P):
        k=min(1,max(0,n-i)) if so is None else float(i==so)   # so: apenas a peca i, ja no lugar dela
        if k>0: q=f(g);L.append((q[0]+V(1.6*(1-k)*(1 if i%2 else -1),1.4*(1-k),.5*(1-k)),q[1]*(1+.8*(1-k)),q[2]+.0))
    return J_(*L) if L else None
@unico
def recorte_():
    """recorte de jornal com o desenho da fechadura, frente +z, 4.6 x 5.4"""
    m=M();c=srgb('#e6dcc4');box(m,(0,0,0),(4.6,5.4,.06),'x',c,rot('z',0));ti=srgb('#4a4448');[box(m,(0,-1.85-.28*i,.04),(3.7-.7*(i%2),.09,.02),'x',ti) for i in range(3)];[lathe(m,[(-.02,.18),(.12,.14)],'x',srgb('#b0322a'),(sx*1.95,2.4,.05),rot('x',90),seg=8) for sx in(-1,1)]
    a=cadeado((0,0,0),0,1.5);a=(a[0]*V(1,1,.12),srgb('#3a3438')*(.5+1.2*a[1].mean(1,keepdims=True)),a[2]);return J_(static(m),put(a,(0,-.70,.10)),put(_texto('1024 x 720?',3.4,.55,'#8a1c1c'),(0,1.95,.05)))
def jogo_fechado(o,yaw=0,s=1.,ab=0.,R=None):
    """a caixa do jogo que acabou de chegar, com o cadeado na frente"""
    q=caixa_jogo('',0,True,cor='#3a3d48',ceu=('#c8702a','#2a1a24'),astro='#ffb43a',chao_='#120e14');q=(q[0],np.minimum(q[1],.5),np.minimum(q[2],.3));t_=lum(put(_texto('DARK SOULS',1.8,.34,'#ffd98a'),(0,.92,.16)),.5);return put(J_(q,t_,cadeado((0,-.62,.32),0,.66,ab)),o,yaw,s,R)
def s_madrugadas(u,D,t):
    e=em_('madrugadas');c1=e('problema')-.55;c2=e('quando')-.18;c3=e('era')-.16
    if u<c1:   # os dias e as noites correm; a chave ganha pecas; as canecas se juntam
        k=u/c1;hh=(20+24*5.5*k)%24;d=ceu_dia(hh)[1];pe_=(c1-.55)/5;n=1+min(5,max(0,(u-.05)/pe_));nc=1+int(9*k);fr=n%1 if n<6 else 1.;ip=min(5,int(n));ES=V(-.3,0,-3.9);EK=.8;KP=V(1.8,MESA_Y+.53+2.2*EK,-1.8);CX=V(-.1,MESA_Y+.95,-1.8)
        GP=[None,(-.72,1.55,0),(-.33,.23,0),(-.92,-1.95,0),(-.72,-1.45,0),(-1.04,-.95,0)];AL=KP+V(*GP[ip])*EK;va=sm(min(1,fr/.58));vo=sm(max(0,(fr-.68)/.32));bal=math.sin(u*9);P=mix(CX,AL,va)+V(0,.45*math.sin(math.pi*va),.25*math.sin(math.pi*va)) if vo<=0 else mix(AL,CX,vo)+V(-.2,.3,.35)*math.sin(math.pi*vo)
        p=idle(t,spine=(7+1.5*bal,0,0),head=(10+3*bal,24+6*(va-vo),0));H,pu=toca_m('jogador',p,P,tuple(ES),0,1.,'L',(.55,.10,.85),(.25,-.95,.05),'pinca','palma',.10);q,I_=estudante_(t,p,tuple(ES),0,1.,'#1b1930',hand=(('R',(-1.35,4.75,1.9)),H),maos={'R':'solta','L':'pinca'},pulso={'L':pu});c=I_['g'](np.array([palma(I_['W'],'L',.10)[0]]))[0]
        m=M();box(m,(KP[0],MESA_Y+.28,KP[2]),(2.0,.5,1.2),'x',srgb('#5a4a44'));[box(m,(CX[0]+x_,MESA_Y+.32,CX[2]+z_),(w_,.62,d_),'x',srgb('#8a6244')) for x_,z_,w_,d_ in((0,.55,1.7,.1),(0,-.55,1.7,.1),(.8,0,.1,1.1),(-.8,0,.1,1.1))];box(m,(CX[0],MESA_Y+.06,CX[2]),(1.6,.1,1.1),'x',srgb('#4a3426'))
        L=[quarto_(hh),tampo((0,0,-1.0),12.4,3.8,MESA_Y,'#74503a'),q,put(chave23(ip if fr<.58 else ip+1),KP,180,EK),static(m),put(livros(9,5,2.3),(-4.6,MESA_Y,-1.5)),put(abajur((0,0,0)),(4.4,MESA_Y,-1.2),0,1.5)]
        if fr<.58: L.append(put(chave23(so=ip),KP+(P-AL)+(c-P)*(1-va),180,EK))
        for i in range(nc): x_=-3.0+.95*(i%4)-.2*(i//4);L.append(put(caneca_(('#c8503a','#4f7a86','#d8a84a','#6a8a5a')[i%4]),(x_ if i<4 else (-2.7+1.0*(i%4)) if i<8 else -1.9+.9*(i-8),MESA_Y+(0 if i<4 else 0 if i>=8 else 1.0),(.35 if i<8 else -.7)),i*73,1.))
        L.append(burst(AL,(fr-.58)*pe_ if fr>=.58 and n<6 else 9,16,'#ffd27a',int(n),6,.07,.3));z=sm(k);return tela(J_(*L),mix((.5,8.2,17.4),(.4,8.2,15.4),z),mix((-.3,7.3,-3),(.0,7.0,-3),z),50,'noite23',[luz_janela(hh,1.1),(4.4,7.4,1.2,.95*(1-.6*d),.62*(1-.6*d),.30*(1-.6*d),10),FILL(2,11,10,.45+.4*d)],t=t,cen=(0,7,-2),ext=17)
    if u<c2:   # o problema que so existe num recorte
        x=u-c1;z=sm(x/(c2-c1));cp=.5+.5*math.sin(x*2.6);PR=V(-1.3,10.6,-8.95);ES=V(2.6,0,-3.6);kp=mix(V(1.6,8.6,-5.2),V(.6,9.6,-6.8),cp);p=idle(t,spine=(-2,0,0),head=(-14,mix(10,24,cp),8*math.sin(t*1.7)));yaw=-150;R=rot('y',-yaw);lo=R@(kp-V(0,.9,0)-ES);q,I_=estudante_(t,p,tuple(ES),yaw,1.,'#1b1930',hand=(('L',(lo[0],lo[1],lo[2])),('R',(-1.5,4.6,.8))),maos={'L':'punho','R':'solta'});c=I_['g'](np.array([palma(I_['W'],'L',.15)[0]]))[0]
        L=[slab((0,13,-9.4),(46,28,.6),'#565078'),slab((0,-.2,4),(46,.4,28),'#6a4836'),q,put(recorte_(),PR,0,1.35,rot('z',2.2+.8*math.sin(t*1.3))),put(chave23(6),c+V(0,2.0,.0),0,1.1,rot('y',-18)@rot('z',6*math.sin(x*3)))];return tela(J_(*L),mix((1.6,9.4,9.8),(1.0,9.7,7.4),z),mix((.1,8.8,-7),(-.3,9.4,-8),z),50,'noite23',[luz_janela(2.5,.8),(1.5,12.5,-3.6,1.05,.74,.42,10),FILL(3,11,6,.4)],t=t,cen=(0,8,-6),ext=12)
    PT=V(-3.1,0,-8.9)
    if u<c3:   # a porta se abre e a caixa chega
        x=u-c2;z=sm(x/(c3-c2));ch=e('chegou')-c2;ab=rampa(x,.0,.28);de=1-(1-min(1,max(0,(x-.14)/(ch+.12))))**2.2;df=porta_firma('#6a5240');m=M();blocos_=srgb('#565078');box(m,(-12.7,13,-9.4),(14.8,28,.6),'x',blocos_);box(m,(9.4,13,-9.4),(20.6,28,.6),'x',blocos_);box(m,(-3.1,19,-9.4),(4.8,18.4,.6),'x',blocos_);[box(m,(-3.1+sx*2.45,4.8,-9.0),(.5,9.9,.5),'x',srgb('#d9cbb4')) for sx in(-1,1)];box(m,(-3.1,9.9,-9.0),(5.4,.5,.5),'x',srgb('#d9cbb4'))
        for i in range(-10,11):
            for k_ in range(9): box(m,(i*2.0,-.2,-13+k_*4.6+(2.3 if i%2 else 0)),(1.94,.4,4.54),'x',srgb('#6a4836')*(1+.12*math.sin(i*3+k_*5)))
        fz=slab((-3.1,6,-15),(12,16,.3),'#f0b45a',1.0);bx=mix(V(-3.1,2.95,-13.5),V(-1.9,2.95,-1.6),de);ES=V(3.0,0,-2.6);vi=rampa(x,.05,.35);le=rampa(x,ch+.25,ch+.65);p=idle(t,spine=(3+4*le,0,0),head=(mix(-2,14,le),0,0));q,I_=estudante_(t,p,tuple(ES),mix(-10,-62,vi),1.,'#1b1930',hand=(('R',tuple(mix((-1.0,5.4,2.0),(-1.0,7.2,2.3),le))),('L',(1.4,4.6,.8))),maos={'R':'punho','L':'solta'});c=I_['g'](np.array([palma(I_['W'],'R',.15)[0]]))[0]
        L=[static(m),xf(df,rot('y',-104*ab),PT,(-2.2,0,0)),fz,q,put(chave23(6),c+V(0,1.7,0),0,1.0,rot('y',-30)@rot('z',4*math.sin(t*3))),jogo_fechado(tuple(bx),10*de,2.05,0,rot('y',12*de)@rot('x',-5*(1-de))),poeirao(V(bx[0],.1,bx[2]),x-ch-.1,18,2,.16,.7,'#b8a88e',.5)]
        return tela(J_(*L),mix((.9,6.4,18.4),(.6,6.0,16.4),z),mix((.2,5.2,-4),(.2,4.6,-3),z),49,'noite23',[(-3.1,7,-6,1.9*ab,1.3*ab,.62*ab,15),FILL(4,11,9,.65)],t=t,cen=(0,5,-4),ext=16)
    x=u-c3;z=sm(x/(D-c3));en=rampa(x,.0,e('encaixar')-c3+.10);gi=rampa(x,e('encaixar')-c3+.18,e('encaixar')-c3+.42);y=x-(e('encaixar')-c3+.42);ab=rampa(y,0,.22);S=2.05;YK=20.;K=V(-1.0,3.66+1.42*S,-.2);RK=rot('y',YK);n_=RK@V(0,0,1);FC=K+RK@V(0,-.70*S,.50*S);kp=FC+n_*mix(4.6,1.55,en);RQ=RK@rot('z',-90*gi)@rot('x',90)
    L=[tampo_baixo(),jogo_fechado(tuple(K),0,S,ab,RK),slab((0,13,-7),(46,28,.4),'#565078'),slab((0,-.2,4),(46,.4,28),'#6a4836'),put(chave23(6),kp,0,.9,RQ)];h=kp+n_*1.38+V(.42,0,0);ES=V(h[0]+2.35,0,h[2]+1.55);yaw=rumo(ES,h)+16;Q=rot('y',-yaw);H,pu=toca_m('jogador',idle(t,spine=(8,0,0),head=(12,-6,0)),h,tuple(ES),yaw,1.,'L',tuple(Q@V(-.95,.05,-.30)),tuple(Q@V(-.25,-.2*(1-gi),.95)),'pinca','palma',.06)
    sq,I_=estudante_(t,idle(t,spine=(8,0,0),head=(12,-6,0)),tuple(ES),yaw,1.,'#1b1930',hand=(H,('R',(-1.5,4.5,.8))),maos={'L':'pinca','R':'solta'},pulso={'L':pu});L+=[sq,burst(FC,y,60,'#ffd98a',4,12,.12,.7),motes(t,int(40*ab),(-1,8,1),(7,8,4),5,'#ffe08a',.07,2.5,2.4) if ab>.02 else None]
    return tela(J_(*L),mix((-3.4,8.0,21.5),(-2.6,7.6,19.0),z),(.7,6.0,1.5),44,'noite23',[(-3,12,9,1.0,.78,.50,16),(FC[0],FC[1]+1,FC[2]+2.5,1.7*ab,1.25*ab,.55*ab,11),FILL(4,9,14,.5)],t=t,cen=(0,5,2),ext=12,shake=.16*math.exp(-max(0,y)*7)*(y>0))
# ---- 13. o estudio
@unico
def caixa_quebrada(i=0):
    """caixa de jogo com um pedaco faltando e remendada"""
    q=caixa_jogo('',0,True,**CAPAS[i%len(CAPAS)]);c=q[0].mean(1);k=~((c[:,0]>.35)&(c[:,1]>.75+.3*np.sin(c[:,0]*9)));m=M();[box(m,(x,y,.16),(1.3,.20,.04),'x',srgb('#b9bcc4'),rot('z',g)) for x,y,g in((-.2,.2,34),(.1,-.6,-22))];return J_((q[0][k],np.minimum(q[1][k],.5),np.minimum(q[2][k],.3)),static(m))
@unico
def _corredor():
    m=M();c=srgb('#6a6282');x0,x1=1.9,6.5;box(m,((x0-24)/2,12,-2),(24+x0,26,.6),'x',c);box(m,((x1+24)/2,12,-2),(24-x1,26,.6),'x',c);box(m,((x0+x1)/2,18,-2),(x1-x0,15.,.6),'x',c);b=srgb('#d9cbb4');[box(m,(x,5.2,-1.6),(.5,10.6,.5),'x',b) for x in(x0,x1)];box(m,((x0+x1)/2,10.6,-1.6),(5.1,.5,.5),'x',b);box(m,(0,.6,-1.6),(0.01,.01,.01),'x',b)
    for i in range(-10,11):
        for k in range(8): box(m,(i*2.4,-.2,-9+k*4.),(2.34,.4,3.94),'x',srgb('#5a4a4a')*(1+.10*math.sin(i*3+k*5)))
    box(m,(-3.5,10.8,-1.6),(3.4,4.2,.16),'x',srgb('#8a5a3c'));box(m,(-3.5,10.8,-1.5),(2.8,3.6,.12),'x',srgb('#7f9ab0'));return static(m)
@unico
def _tres_mesas():
    m=M();[box(m,(0,13,-22),(44,30,.5),'x',srgb('#c8925a')),box(m,(0,-.2,-10),(44,.4,26),'x',srgb('#7a5a44'))];[box(m,(sx*13,13,-10),(.5,30,26),'x',srgb('#b8804e')) for sx in(-1,1)];q=static(m);return J_(q,*[tampo((x,0,z),4.6,2.6,4.,'#8a5f42') for x,z in((-3.6,-10.5),(3.7,-10.5),(0,-15.5))])
def polido(t=0.,laco=1.):
    """o mesmo videogame da oficina, agora inteiro, polido e com laco"""
    m=M();o=srgb('#e8b84a');[box(m,(0,y,2.36),(5.0,.16,.08),'x',o) for y in(.5,7.0)];box(m,(-.4,5.2,2.42),(2.7,.14,.08),'x',o);r=srgb('#c8281e');q=[_torre_pc('#a9a294'),static(m)]
    if laco: m=M();box(m,(0,3.75,2.44),(.85,7.5,.07),'x',r);box(m,(0,7.46,0),(.85,.08,4.8),'x',r);box(m,(2.55,3.75,0),(.08,.85,4.75),'x',r) if 0 else None;[elipsoide(m,(sx*1.05,8.15,.6),(1.05,.62,.42),'x',r*1.1,6,10,rot('z',sx*24)) for sx in(-1,1)];elipsoide(m,(0,7.95,.7),(.36,.36,.36),'x',r*1.3,5,8);q.append(static(m))
    return J_(*q)
def corta_x(q,x,esq): c=q[0].mean(1)[:,0];k=(c<x) if esq else (c>=x);return (q[0][k],q[1][k],q[2][k]) if k.any() else None
def aberto(o,yaw=0,s=1.):
    """notebook aberto numa mesa, com a tela virada para quem esta em +z"""
    m=M();c=srgb('#8f94a4');box(m,(0,.08,0),(2.8,.16,1.9),'x',c);R=rot('x',-14);box(m,(0,1.0,-1.15),(2.8,1.9,.12),'x',c*.9,R);l=M();box(l,(0,1.02,-1.07),(2.5,1.6,.04),'x',srgb('#cfe0ff'),R);q=static(l);q[2][:]=1.1;return put(J_(static(m),q),o,yaw,s)
def s_estudio(u,D,t):
    e=em_('estudio');c1=e('anos')-.16;c2=e('pra')-.16;c3=e('do')-.14
    if u<c1:   # a fila na porta do quarto
        z=sm(u/c1);av=1.5*rampa(u,.3,1.5);L=[_corredor(),slab((4.2,8,-9),(14,20,.3),'#3f3a5e'),slab((4.2,-.1,-5),(8,.3,8),'#5a4236')];su=rampa(u,.9,1.3);q,I_=estudante_(t,idle(t,spine=(-2-5*su,0,0),head=(-4,0,0)),(4.2,0,-2.6),-58,1.,'#1c2239',hand=(('R',tuple(mix((-1.5,4.6,.8),(-1.5,7.3,1.6),su))),('L',tuple(mix((1.5,4.6,.8),(1.5,7.3,1.6),su)))),maos='aberta');L.append(q)
        for i in range(5):
            x=-.75-3.35*i+av;w_=0<av<1.5;zz=1.4+.25*(i%2);p=walk(u*9+i,.55) if w_ else idle(t+i,head=(-2,8*math.sin(t*1.3+i*2),0));q,I_=exec_(t+i,p,(x,0,zz),90,1.,('#17141d','#1d1822','#141620')[i%3],hand=(('R',(-1.45,4.75,.75)),('L',(1.4,4.4,.7+.25*math.sin(u*9+i)*w_))),maos={'R':'segurar','L':'solta'});b=I_['W']['spine'];c=I_['g'](np.array([b[0]@V(-1.75,5.3,.35)+b[1]]))[0];L+=[q,put(caixa_quebrada(i),c+V(0,0,.12),0,1.05,rot('y',0)@rot('z',14-9*(i%3)))]
        return tela(J_(*L),mix((-.6,7.6,24.5),(.6,7.4,22.0),z),mix((-.4,6.6,0),(.8,6.6,0),z),48,'sala23',[(4.2,8,-4.5,.8,.62,.42,11),FILL(-2,11,12,.85,18),(-6,12,6,.7,.55,.4,14)],t=t,cen=(0,6,0),ext=17)
    if u<c2:   # a porta do quarto vira a porta de um estudio
        x=u-c1;vr=rampa(u,e('abriu')-.12,e('abriu')+.30);ab=rampa(u,e('próprio')-.05,e('estúdio')+.10);z=rampa(u,e('próprio'),c2+.1);df=porta_firma('#8a5a3c');cx=4.2;L=[_corredor(),put(_tres_mesas(),(cx,0,0)),xf((df[0]*V(1.02,1.1,1),df[1],df[2]),rot('y',112*ab),(cx,0,-1.9),(-2.24,0,0))]
        for i,(a,b,n) in enumerate(((-3.6,-10.5,'jogador'),(3.7,-10.5,'balconista'),(0,-15.5,'vulto'))):
            q,I_=sombra_dela(t+i,sentado_(t+i,spine=(8,0,0),head=(4,6*math.sin(t+i),0)),(cx+a,0,b-3.2),0,None,1.,('#1c2239','#241c28','#1f2430')[i],n,hand=(('R',(-.7,5.85+tecla_(t+i,'R'),2.8)),('L',(.7,5.85+tecla_(t+i,'L'),2.8))),maos='solta');L+=[q,aberto((cx+a,4.0,b+.1),180,.95),put(caneca_(),(cx+a-.6,4.0,b+.9),0,1.)]
        pl=J_(put(placa_m('QUARTO',4.6,1.7,'#7a5236','#ffe2a0',1.0,.9,.3),(0,0,.12)),put(placa_m('ESTÚDIO',5.0,1.8,'#a83a2e','#ffe9b0',1.05,.9,.5),(0,0,-.12),180));L.append(put(pl,(cx,14.2,-1.2),0,1.,rot('z',1.6*math.sin(t*2.3))@rot('y',180*vr+10*math.sin((u-e('abriu')-.3)*12)*math.exp(-max(0,u-e('abriu')-.3)*4)*(vr>=1))))
        eye=mix((cx-1.6+.55*(u-c1),7.6,17.9-.7*(u-c1)),(cx,7.7,5.6),z);at=mix((cx-.2,7.8,-2),(cx,7.0,-12),z);return tela(J_(*L),eye,at,48,'sala23',[(cx,13,-9,1.6,1.15,.70,20),FILL(cx-3,11,11,.8*(1-.5*z),16)],t=t,cen=(cx,6,-6),ext=17)
    x=u-c2;c0=e('jogo')-c2;va=rampa(x,.55,1.35);lx=mix(-3.4,5.2,va);BA=1.0;mm=V(0,BA,0);L=[put(_tres_mesas(),(0,0,-2)),tampo((0,0,0),9.6,6.4,BA,'#8a5f42')]
    if u<c3:   # a linha de luz passa e o remendo vira um videogame novo
        z=sm(x/(c3-c2));q=J_(corta_x(polido(t),lx,True),corta_x(remendo(t,.62,1.,1.5*math.sin(t*22)*(1-va)),lx,False)) if va<1 else polido(t);tr=.0;L.append(put(q,mm))
        if 0<va<1: L+=[slab(mm+V(lx,4.4,0),(.10,9.6,5.4),'#ffe9a8',2.6),motes(t,40,mm+V(lx,4.5,1.5),(.8,9,5),5,'#ffe08a',.08,1.5,2.6)]
        ES=V(-5.3,0,-2.2);q,_=estudante_(t,idle(t,spine=(8,0,0),head=(4,0,0)),tuple(ES),52,1.,'#1c2239',hand=(('R',(-.9+.2*math.sin(t*9),5.6,2.5)),('L',(.9,5.2+.3*math.sin(t*9),2.5))),maos='aberta');L.append(q)
        if va>=1: L+=[brilhinho(mm+V(2.0,6.4,2.7),max(0,1-abs(x-1.5)/.25),(0,6,20),1.3)]
        return tela(J_(*L),mix((-1.6,7.0,22.0),(.2,6.8,20.0),z),mix((-.4,5.7,0),(0,5.9,0),z),46,'sala23',[(0,15,5,.95,.70,.46,19),FILL(3,8,12,.5),(lx,5,3.5,1.3*(0<va<1),1.0*(0<va<1),.5*(0<va<1),9)],t=t,cen=(0,5,0),ext=13)
    x=u-c3;pu=rampa(x,.02,.62);re=rampa(x,.85,1.25);z=sm(x/(D-c3));o=V(0,mix(BA+.2,0,pu)+6.0*math.sin(math.pi*pu),mix(0,6.4,pu));s_=mix(.55,1.,min(1,pu*2));voo=idle(t,spine=(-8,0,0),head=(-6,0,0),armL=(-140,0,-24),armR=(-140,0,24),thighL=(-46,0,8),thighR=(-30,0,-8),shinL=(56,0,0),shinR=(48,0,0));aj=max(0,1-abs(x-.72)/.16);p=pm(voo,idle(t),rampa(x,.45,.62));p=pm(p,agachado(t,.35),aj);p=pm(p,idle(t,spine=(46,0,0),head=(-16,0,4),thighR=(14,0,-4),shinR=(4,0,0),thighL=(-10,0,3)),re*(1-rampa(u,D-.55,D-.15)))
    q,W=dk(p,expr('feliz',ab=.4),(0,0,0),0,t,wind=.6,sem=('sword',),hand=(('R',tuple(mix((-1.6,4.6,.8),(.55,4.7,1.55),re))),('L',tuple(mix((1.6,4.6,.8),(3.0,5.4,-.8),re)))) if x>.62 else None,maos='aberta',pulso={'R':((1,.15,.2),(0,0,-1),max(.01,re))} if x>.62 else None);q=(q[0]*s_+o,q[1],q[2]);g=polido(t,1.);sq=1+.10*math.sin(x*22)*math.exp(-x*5)
    L+=[put((g[0]*V(2-sq,sq,2-sq),g[1],g[2]),mm+V(0,0,-.4)),q,burst(mm+V(0,7.6,0),x-.05,60,'#ffd98a',3,14,.14,.8),poeirao(V(0,0,6.4),x-.62,30,4,.24,.9,'#d8b890',.5)]+[confetinho((((i*2.7)%11)-5.5,14.5-3.6*max(0,x-.1)-.9*(i%4),2+.7*(i%5)),t*.5+i,1.4,('#ff4a36','#ffc24a','#6fb8ea')[i%3],70*i) for i in range(16)]
    return tela(J_(*L),mix((.6,6.6,24.5),(.2,6.6,22.6),z),(0,6.3,1),47,'sala23',[(0,14,6,1.3,.98,.62,19),FILL(3,8,15,.8)],t=t,cen=(0,5,2),ext=14,shake=.22*math.exp(-abs(x-.62)*10))
# ---- 14. a janela acesa
def s_janela(u,D,t):
    e=em_('janela-acesa');c1=e('lembra')-.16;c2=e('todo')-.18;c3=e('quase')-.20;c4=e('horas',fim=True)+.25;ap=c4+.40;k=1-rampa(u,ap,ap+1.35);c5=ap+1.45;tq=c5+.45;y=u-tq;ti=max(0,y);sg=6*(int(ti)+min(1,(ti%1)*9)) if y>0 else 0
    SOL=disco(.10,'#ffd9a0',9,2.0) if 0 else None;L=[_castelo()[0],lum(_castelo()[1],.55),janela_acesa(t,k),motes(t,26,(0,8,0),(20,16,20),8,'#ffd9a0',.05,.7,1.3)];FJ=lambda a:(TJ[0],TJ[1],TJ[2]+5,2.2*k*a,1.5*k*a,.65*k*a,16)
    def ele(p,f,o,yaw,hat=0.,lh=(1.3,5.0,2.0),**kw):
        """de pe, com o relogio na mao esquerda; hat 0..1: tira o chapeu e leva ao peito"""
        cab=mats(p,tuple(o),yaw)['head'];A,b=cab;a0=A@V(-1.75,9.15,.35)+b;H=[('L',lh)];pul={'L':((-.15,.55,.85),(-.35,.45,-1))};mao_={'L':'segurar'}
        rh=mix(mix(V(-1.5,4.5,.7),V(-1.85,9.0,.75),rampa(hat,0,.30)),V(-2.25,4.7,.75),rampa(hat,.50,1.));H.append(('R',tuple(rh)));mao_['R']=('solta','segurar',rampa(hat,.1,.3));pul['R']=(tuple(mix(V(0,1,.2),V(-.1,-1,.35),rampa(hat,.50,.9))),tuple(V(1,0,.1)),max(.01,rampa(hat,.05,.3)))
        so=hat>.30;q,W=dk(p,f,tuple(o),yaw,t,hand=tuple(H),maos=mao_,pulso=pul,sem=('sword','hat') if so else ('sword',),**kw);Q=[q]
        if so:
            h=chapeu();c,B=palma(W,'R',.10,.25);g=min(1,max(0,(hat-.30)/.70));B0=mix(A,rot('y',yaw),min(1,g*4));U,_,Vt=np.linalg.svd(B0);R=U@Vt@rot('z',75*rampa(g,0,.32)+195*rampa(g,.34,1.))@rot('x',85*rampa(g,.22,.62));p1=c+R@V(1.75,-.23,-.37);Q.append((h[0]@R.T+p1,h[1],h[2]))
        c,B=palma(W,'L',.42,.45);rl=put(crono(23+sg/360,sg,.80,f'23:{int(sg/6):02d}','#ffd257'),(0,0,0),0,1.,rot('y',yaw)@rot('x',-14));Q.append((rl[0]+c+V(0,.55,.12),rl[1],rl[2]));return J_(*Q),W,c+V(0,.55,.12)
    if u<c2:   # olha o relogio parado; ergue os olhos
        z=sm(u/c2);ol=rampa(u,c1,c1+.45);o=V(-1.0,0,2.);p=idle(t,spine=(3-4*ol,0,0),head=(mix(17,-13,ol),mix(9,30,ol),0));q,W,c=ele(p,mixe(expr('serio',oy=-.10),expr('curioso'),ol),o,mix(-6,10,ol),lh=(1.15,4.25+.15*ol,2.0),wind=.45);L.append(q)
        return tela(J_(*L),mix((-.2,7.9,18.6),(-.6,7.5,16.6),z),mix((-.5,6.9,1),(-.55,7.0,1),z),44,'alvorada',[FILL(-4,9,12,.85),FJ(1.)],t=t,cen=(0,6,0),ext=13)
    if u>=c5:   # o relogio volta a andar na mao dele
        x=u-c5;z=sm(x/(D-c5));q,W,c=ele(idle(t,spine=(1,0,0),head=(12,20,0)),expr('sereno',pal=.18,oy=-.08),V(-.6,0,2.),8,1.,(1.45,4.55,2.3),wind=.40);L.append(q);return tela(J_(*L),mix((.3,7.6,16.6),(.3,7.5,15.0),z),mix((.0,6.9,1),(.05,6.8,1),z),43,'alvorada',[FILL(-4,9,11,.75)],t=t,cen=(0,6,0),ext=12)
    if u<c3 or c4<=u:   # de costas, pequeno, diante da torre
        a=u>=c4;x=u-(c4 if a else c2);z=sm(x/((c5-c4) if a else (c3-c2)));o=V(.2,0,-2.);q,W,c=ele(idle(t,spine=(-2,0,0),head=(-20,14,0)),expr('sereno') if a else expr('curioso'),o,168-6*a,1. if a else 0.,(1.3,5.0,1.8),wind=.5);L.append(q)
        eye=mix((-3.4,3.6,17.5),(-3.0,3.8,15.8),z) if not a else mix((-3.2,3.6,17.0),(-3.9,4.4,20.0),z);at=mix((4.0,14.8,-20),(4.3,15.2,-20),z) if not a else mix((4.2,15.0,-20),(3.8,14.6,-20),z)
        return tela(J_(*L),eye,at,49,'alvorada',[FILL(-4,8,10,.55),FJ(1.)],t=t,cen=(0,6,-4),ext=17)
    x=u-c3;z=sm(x/(c4-c3));ht=rampa(x,.30,1.55);o=V(-.6,0,2.);p=idle(t,spine=(-1+3*rampa(ht,.6,1),0,0),head=(mix(-12,-4,ht),26,0));q,W,c=ele(p,mixe(expr('curioso'),expr('sereno',pal=.10),rampa(x,.3,1.1)),o,8,ht,(1.75,5.35,1.75),wind=.45);L.append(q)   # tira o chapeu para ela
    return tela(J_(*L),mix((.4,7.6,16.4),(.2,7.8,14.8),z),mix((-.2,7.0,1),(-.2,7.2,1),z),45,'alvorada',[FILL(-4,9,11,.75),(5.5,13,9,1.15*k,.80*k,.36*k,15),FJ(1.)],t=t,cen=(0,6,0),ext=12)
# ---- 9. a cena pronta, comecando em blocos
def _c1(D): return max(1.2,D-1.9)
CAS48=V(-2.0,-3.2,-26);REC48=V(0,0,-6.)   # o castelo ao fundo do close
@unico
def _pedras48():
    m=M();blocos(m,-14,-2.6,-1,9.2,-26,'#8a8494',5,None,(1.3,1.8),(1.8,3.0));[box(m,(-12.6+2.6*i,9.8+.4*(i%2),-26.3),(1.5,1.7,1.3),'x',srgb('#8a8494')*(1+.1*(i%3))) for i in range(4)];l=M();torre(m,-5.3,-32,18.5,2.5,5,'#9a92a6',l);return J_(static(m),lum(static(l),1.3))
def com_48(s,malha,luzes):
    if s.u>=_c1(s.D): return malha,luzes
    q=_castelo();f=lambda a:(a[0]+CAS48,a[1],a[2]);return join((malha[0]+REC48,malha[1],malha[2]),f(q[0]),lum(f(q[1]),1.),_pedras48()),[(l[0],l[1],l[2]-6.,*l[3:]) for l in luzes]+[(-7,10,-17,.9,.75,.6,13),(-3.5,14,-25,1.5,1.2,.95,13)]
def blocos_48(a,u,D):
    """tudo em blocos; a lente mostra a armadura, a pedra e o castelo; no meio do salto a linha de luz passa"""
    C1=_c1(D);k48=pecas.W/1080
    if u>=C1: j=(D-C1)*.52;return varre(a,-.1+1.25*rampa(u,C1+j+.06,C1+j+.46),42)
    k=sm(u/C1);cm=((1.9-1.1*k,7.4,-1.6-2.6*k),(-.1,7.35,-14),40);p=lambda P:proj(*cm,P)[0];c=p((0,8.0,-19));r=abs(p((0,10.2,-19))[1]-c[1]);nit=[(c[0],c[1],r,16)];e=lambda w,n=0,f=False:_em('quarenta-e-oito',w,n,f)
    t0=e('armaduras')-.18;t1=e('pedras')-.20;t2=e('castelos')-.20;fim=e('dentro',0,True)+.25;al=rampa(u,t0-.15,t0+.05)*(1-rampa(u,fim,fim+.2));o=emb(a,46,nit)
    if al>.02:
        A,B,C=p((1.2,5.9,-19.2)),p((-4.6,6.6,-26)),p((-5.3,13.6,-30));P=mix(mix(A,B,rampa(u,t1,t1+.28)),C,rampa(u,t2,t2+.28));R=185*k48*al*(1+.03*math.sin(u*7));H,W=a.shape[:2];Y,X=np.mgrid[0:H,0:W];d=np.hypot(X-P[0],Y-P[1]);m=np.clip(R-d+.5,0,1)[...,None];g=np.clip(1-np.abs(d-R)/(9*k48),0,1)[...,None]**.6;o=np.clip((o*(1-m)+a*m)*(1-g)+np.array((255,206,110),np.float32)*g,0,255).astype(np.uint8)
    return o
SC={'linha-de-luz':s_linha,'estudante':s_estudante,'aviso-da-empresa':s_aviso23,'abaixo-assinado':s_abaixo,'oficina':s_oficina,'monitores':s_monitores,'amigos':s_amigos,'corrida':s_corrida,'estatua':s_estatua,'resposta':s_resposta,'madrugadas':s_madrugadas,'estudio':s_estudio,'janela-acesa':s_janela,'quarenta-e-oito':usa('quarenta-e-oito',com=com_48)}
EMO={'linha-de-luz':'serio surpreso','estudante':'curioso curioso','aviso-da-empresa':'ironico','abaixo-assinado':'serio curioso feliz feliz','oficina':'serio serio ironico','monitores':'triste curioso triste','amigos':'curioso feliz feliz ironico triste','corrida':'serio determinado determinado feliz feliz','quarenta-e-oito':'feliz curioso determinado determinado','estatua':'confiante confiante serio','resposta':'curioso serio serio serio serio','madrugadas':'serio serio serio','estudio':'confiante confiante feliz feliz','janela-acesa':'serio sereno sereno'}
CLARO,OURO_T,VERM_T=(255,240,214),(255,206,92),(255,84,62)
def cabe(txt,s,larg=960): return min(s,s*larg*pecas.W/1080/max(1,CZ(s).getlength(txt)))
def mil(n): return f'{int(n):,}'.replace(',','.')
def titulos(a,name,u,D,t):
    b=lambda im,tx,cy,tam,x,cor,al,e0=.14:np.clip(bate(im.astype(np.float32),tx,cy,tam,x,cor,al,.16,e0),0,255).astype(np.uint8)
    e=lambda w,n=0,f=False:_em(name,w,n,f)
    if name=='abaixo-assinado':
        h=e('dark')-.04;c1=e('aí')-.16;c2=e('empresa')-.28;p=e('mais')
        if h<=u<c1: return b(a,'DARK SOULS',118,cabe('DARK SOULS',150,930),u-h,OURO_T,1-rampa(u,e('ele')+.25,e('ele')+.5),.18)
        if p<=u<c2: k=rampa(u,p,e('mil')+.15);n=int(round(90000*k));al=1-rampa(u,c2-.14,c2);a=b(a,('+' if k>=1 else '')+mil(n),135,cabe('+90.000',165,800),u-p if k<1 else u-e('mil')-.15+.02,OURO_T if k>=1 else CLARO,al,.08);return b(a,'ASSINATURAS',250,58,u-p,CLARO,al,.05)
    if name=='amigos':
        h=e('durante')-.05;c1=e('fazia')-.16
        if h<=u<c1: return b(a,'DURANTE',210,cabe('DURANTE',165,820),u-h,OURO_T,1-rampa(u,c1-.12,c1),.18)
    if name=='corrida':
        h=e('arquivo')-.04;c4=e('ele',1)-.16
        if h<=u<c4: return b(a,'80 KB',165,190,u-h,OURO_T,1-rampa(u,c4-.14,c4),.18)
    if name=='quarenta-e-oito':
        a=blocos_48(a,u,D);p=e('foram');f=e('sabe')
        if p<=u<f+.2: k=rampa(u,p,e('mil')+.10);al=1-rampa(u,f,f+.2);a=b(a,mil(round(150000*k)),130,cabe('150.000',175,800),u-p if k<1 else u-e('mil')-.10+.02,OURO_T if k>=1 else CLARO,al,.08);return b(a,'DOWNLOADS',248,58,u-p,CLARO,al,.05)
    if name=='madrugadas':
        h=e('trinta')-.04;f=e('montando')-.1
        if h<=u<f: return b(a,'30 A 40 HORAS',165,cabe('30 A 40 HORAS',140,960),u-h,OURO_T,1-rampa(u,f-.15,f),.16)
    return a
# ---- som: EV[cena] = lambda duracao: [(arquivo em public/audio/sfx, instante na cena, volume[, segundos])]
CORTE=.35
def _tiques(a,b,p,v): return [('3d/tique',a+p*i,v) for i in range(int(max(0,(b-a)/p)))]
def _ev_linha(d):
    e=em_('linha-de-luz');tr=e('quebrado')-.10;li=e('estudante')-.02;tv=e('três')-.03;return [('whoosh',0,.55)]+[('3d/bota_pisa',.05+.273*i,.40) for i in range(5)]+_tiques(.05,tv,.17,.26)+[('3d/toc',tr,.85),('impact',tr+.02,.75),('3d/pedra_cai',tr+.34,.60),('impact',tr+.36,.50),('3d/corte_luz',li,.75),('3d/liga',li+.12,.40),('3d/plim',li+.40,.45),('3d/carimbo',tv,.85),('3d/sineta',tv+.03,.45),('3d/petalas_',tv+.50,.35),('3d/plim',max(e('minutos',fim=True)+.05,tv+1.04)+.42,.50)]
def _ev_corrida(d):
    e=em_('corrida');c1=e('contar')-.02;c2=e('ele')-.14;dv=e('destrava')+.30;im=e('imagem')-.02;c5=e('botou')-.16;n0,n1=e('internet')-.1,e('mundo')+.35;return [('3d/teclado',0,.24,1.2),('3d/liga',e('sai')-.10,.60),('3d/sino_longe',.1,.30),('3d/carimbo',e('começa')-.05,.60),('3d/teclado',e('relógio')-.1,.62,1.1)]+_tiques(e('começa'),dv,.15,.30)+[('3d/bota_pisa',c1+.05+.273*i,.36) for i in range(8)]+[('3d/golpe_luz',c1+.05+.19*i,.16) for i in range(11)]+[('riser',dv-1.25,.40),('whoosh',dv-.62,.50),('3d/chave',dv-.12,.60),('3d/explode',dv,.75,1.6),('impact',dv,.95),('3d/cadeados',dv+.05,.45,.9),('3d/corte_luz',im,.70),('3d/plim',e('arquivo')-.03,.50),('3d/petalas_',e('foto')-.28,.40),('3d/toc',e('foto')+.02,.35),('3d/teclado',e('ele',1)-.1,.34,1.8),('3d/catraca',e('testou')-.1,.24,1.2),('whoosh',c5,.45)]+[('3d/liga',n0+(n1-n0)*k,.20+.02*i) for i,k in enumerate((0,.12,.24,.38,.52,.66,.80,.94))]
def _ev_janela(d):
    e=em_('janela-acesa');c4=e('horas',fim=True)+.25;ap=c4+.40;tq=ap+1.90;return [('3d/vento',0,.22,5.),('3d/petalas_',e('quase')+.15,.34),('3d/vento',e('todo'),.16,5.),('3d/desliga',ap+1.05,.24)]+[('3d/tique',tq+i,.70) for i in range(3) if tq+i<d-.05]
def _ev_oficina(d):
    e=em_('oficina');c1=e('eles')-.16;c2=e('depois')-.16;c3=e('ficou')-.20;y=e('coxas')+.1;return [('3d/toc',.42+.46*i,.62) for i in range(int((c1-.42)/.46)+1)]+[('3d/lata',.45+.92*i,.30) for i in range(4)]+[('3d/pagina',e('tinha',1)+.11*i,.30) for i in range(8)]+[('3d/toc',c1+.2+.46*i,.38) for i in range(6)]+[('3d/rangido',c1+.5,.36),('3d/duvida',c1+.95,.30),('3d/arranha',c2+.20,.45,.6),('3d/arranha',c2+.80,.45,.6),('3d/arranha',c2+1.40,.45,.6),('3d/arrasta',c3,.55,.7),('3d/batida',c3+.60,.55),('3d/porta',c3+1.02,.60),('3d/moeda_cai',y+.42,.50),('3d/fumaca_',y+.1,.30)]
EV={'linha-de-luz':_ev_linha,'corrida':_ev_corrida,'janela-acesa':_ev_janela,'oficina':_ev_oficina,
 'estudante':lambda d:[('3d/teclado',0,.30,3.2),('3d/grilos',0,.10,3.),('3d/toc',.55,.20),('3d/toc',1.6,.20),('3d/catraca',em('estudante','então')-.08,.34,1.4)]+_tiques(em('estudante','então'),em('estudante','sair')+.1,.16,.26)+[('3d/duvida',em('estudante','sair')+.1,.32)],
 'aviso-da-empresa':lambda d:[('3d/corrente',em('aviso-da-empresa','doido')-.14,.40,.6),('3d/fanfarra',em('aviso-da-empresa','doido')+.18,.30,1.6),('3d/lata_treme',em('aviso-da-empresa','própria'),.34,1.4)]+[('3d/batida',em('aviso-da-empresa','meses')-.16+.286*i,.34) for i in range(2)]+[('3d/confete_murcho',em('aviso-da-empresa','antes')+.05,.36),('3d/lata',em('aviso-da-empresa','problema')-.05,.60),('3d/fumaca_',em('aviso-da-empresa','problema'),.40)],
 'abaixo-assinado':lambda d:[('3d/bota_pisa',.12,.30),('3d/bota_pisa',.48,.30),('3d/bota_pisa',.84,.30),('3d/sininho',em('abaixo-assinado','dark')-.04,.45)]+[('3d/toc',em('abaixo-assinado','sair')+.05+.24*i,.62) for i in range(4)]+[('3d/rangido',em('abaixo-assinado','sair')+.4,.30),('3d/papelada',em('abaixo-assinado','aí')-.05,.55),('3d/risca_muitos',em('abaixo-assinado','mais'),.40,1.4),('3d/turba',em('abaixo-assinado','mais')+.2,.22,3.2),('3d/carimbo',em('abaixo-assinado','mil')+.15,.65),('3d/porta',em('abaixo-assinado','topou')-.08,.75),('whoosh',em('abaixo-assinado','topou')+.15,.50),('impact',em('abaixo-assinado','topou')+.56,.60),('3d/papelada',em('abaixo-assinado','topou')+.2,.45)],
 'monitores':lambda d:[('impact',.42,.45),('3d/batida',.42,.50),('3d/arranha',1.05,.30,.8),('impact',em('monitores','esticada')-.05,.62),('3d/batida',em('monitores','esticada')-.05,.60),('impact',em('monitores','tela')-.05,.90),('3d/pedra_cai',em('monitores','tela'),.40),('3d/toc',em('monitores','você')+.40,.34),('3d/arranha',em('monitores','você')+1.05,.30,1.0),('whoosh',em('monitores','ia')-.14,.40),('3d/duvida',em('monitores','borrado')+.12,.36)],
 'amigos':lambda d:[('3d/bota_pisa',.15+.37*i,.24) for i in range(7)]+[('3d/sininho',em('amigos','durante')-.05,.45),('3d/toc',em('amigos','fazia')+.40,.40),('3d/liga',em('amigos','fazia')+.95,.34),('3d/bip_erro',em('amigos','não')+.0,.26),('3d/petalas_',em('amigos','quando')-.20,.45),('3d/batida',em('amigos','quando')+.12,.50),('3d/pagina',em('amigos','era')-.12,.50),('3d/duvida',em('amigos','era',1),.32)],
 'quarenta-e-oito':lambda d:[('whoosh',.25,.35),('blade',.80,.40),('3d/moedas',em('quarenta-e-oito','foram'),.30,1.2),('3d/carimbo',em('quarenta-e-oito','mil')+.10,.60),('3d/plim',em('quarenta-e-oito','armaduras')-.18,.45),('3d/plim',em('quarenta-e-oito','pedras')-.15,.45),('3d/plim',em('quarenta-e-oito','castelos')-.15,.45),('riser',d-1.9,.60),('3d/corte_luz',d-1.9+1.9*.52+.06,.70),('impact',d-.08,.85)],
 'estatua':lambda d:[('3d/fanfarra',0,.45,2.6),('3d/turba',0,.30,4.6),('3d/confete_',.3,.40),('3d/confete_',2.2,.34),('3d/confete_murcho',em('estatua','só')+.05,.45),('3d/corrente',em('estatua','desmentiu')-.2,.24,.5),('3d/toc',em('estatua','desmentiu')+.07,.55),('3d/petalas_',em('estatua','desmentiu'),.34)],
 'resposta':lambda d:_tiques(.1,em('resposta','não')-.2,.5,.45)+[('3d/luz_desce',em('resposta','não')-.10,.36,1.6),('3d/vento',em('resposta','não'),.18,6.)]+[('3d/tique',em('resposta','ele')+.23*i,.10+.05*(i%3)) for i in range(20)]+[('3d/bota_pisa',em('resposta','ele')+.62*i,.24) for i in range(8)],
 'madrugadas':lambda d:[('3d/catraca',.05,.24,1.2)]+[('3d/toc',.05+(em('madrugadas','problema')-1.10)/5*(i+.58),.42) for i in range(5)]+[('3d/monta',em('madrugadas','montando')-.05,.50),('3d/pagina',em('madrugadas','problema')-.5,.40),('3d/grilos',em('madrugadas','ele'),.14,2.2),('3d/porta',em('madrugadas','quando')-.14,.55),('3d/arrasta',em('madrugadas','jogo')-.05,.50,.7),('3d/toc',em('madrugadas','pronta')-.1,.30),('3d/chave',em('madrugadas','encaixar')-.05,.85),('3d/cadeados',em('madrugadas','encaixar')+.42,.45,.8),('3d/golpe_luz',em('madrugadas','encaixar')+.42,.40)],
 'estudio':lambda d:[('3d/bota_pisa',.5+.30*i,.24) for i in range(4)]+[('3d/feira',0,.12,2.4),('3d/toc',em('estudio','abriu')+.28,.45),('whoosh',em('estudio','abriu')-.12,.40),('3d/porta',em('estudio','próprio')-.05,.50),('3d/teclado',em('estudio','estúdio')-.1,.22,1.0),('3d/lata_treme',em('estudio','pra')-.1,.26,.6),('3d/corte_luz2',em('estudio','jogo')-.05,.60),('3d/plim',em('estudio','computador')+.1,.50),('3d/confete_',em('estudio','do')-.10,.50),('whoosh',em('estudio','do')-.12,.45),('3d/batida',em('estudio','do')+.48,.50)]}
def curvas(S,tot):
    """trilha de aventura ate a estatua; some no "nao conserta"; piano da fila de relogios ate a luz apagar, e no fim so o relogio"""
    a=lambda c,*k:S[c][0]+em(c,*k);f=lambda c:S[c][0];z=lambda c:sum(S[c])
    T=[(0,.42),(a('linha-de-luz','estudante')-.05,.40),(a('linha-de-luz','três')-.05,.34),(a('linha-de-luz','três')+.05,.12),(a('linha-de-luz','minutos')+.3,.34),(z('linha-de-luz'),.40),(f('estudante')+.4,.28),(z('estudante'),.32),(f('aviso-da-empresa')+.4,.32),(a('aviso-da-empresa','antes'),.12),(z('aviso-da-empresa'),.34),(f('abaixo-assinado')+.4,.32),(a('abaixo-assinado','topou')-.15,.22),(a('abaixo-assinado','topou')+.1,.42),(z('abaixo-assinado'),.38),(f('oficina')+.4,.32),(z('oficina'),.32),(f('monitores')+.4,.28),(z('monitores'),.24),(f('amigos')+.4,.28),(a('amigos','não',1)-.1,.24),(a('amigos','não',1)+.05,.04),(z('amigos'),.12)]
    T+=[(a('corrida','relógio'),.26),(a('corrida','contar'),.42),(a('corrida','destrava')+.25,.46),(a('corrida','destrava')+.34,.14),(a('corrida','imagem')+.3,.36),(z('corrida'),.40),(f('quarenta-e-oito')+.4,.32),(a('quarenta-e-oito','ver',0,True),.34),(z('quarenta-e-oito'),.46),(f('estatua')+.3,.40),(a('estatua','só')-.12,.36),(a('estatua','só')+.05,.08),(z('estatua'),.05),(f('resposta')+.4,.0),(a('madrugadas','quando')-.4,.0),(a('madrugadas','pronta'),.22),(a('madrugadas','encaixar')+.42,.36),(z('madrugadas'),.28),(f('estudio')+.8,.22),(a('estudio','do'),.34),(z('estudio')-.2,.28),(f('janela-acesa')+.5,.0),(tot,0)]
    p=a('resposta','não')-.12;q=f('janela-acesa')-.05;ap=a('janela-acesa','horas',0,True)+.65;P1=[(0,.30),(.8,.36),(12.4,.36),(14.6,.0)];P2=[(0,.24),(1.2,.36),(a('janela-acesa','horas')-q,.42),(ap-q,.40),(ap+1.75-q,.0)]
    return sorted(T,key=lambda k:k[0]),[(0,0),(tot,0)],[(p,p+14.6,P1),(q,ap+1.8,P2)],.03
DESC={'linha-de-luz':'correndo num castelo todo em blocos, ele tropeca; uma linha de luz passa, tudo fica nitido e o relogio trava em 23:00',
 'estudante':'a sombra do estudante no computador, com ele dentro do monitor espiando pelo vidro e o relogio andando para tras',
 'aviso-da-empresa':'num palco, a sombra de gravata puxa o pano e mostra orgulhosa uma caixa de jogo amassada, com cadeado e fumaca',
 'abaixo-assinado':'portao SO VIDEOGAME fechado, o papel de assinaturas desenrola colina abaixo e o portao abre com ele junto',
 'oficina':'sombras de capacete enfiam um videogame dentro de um computador, com martelo, manual ao contrario e fita',
 'monitores':'monitores cada vez maiores e a mesma imagem em blocos; no maior, o rosto dele sao seis quadrados',
 'amigos':'tres sombras no sofa com controles, o estudante chega com o notebook, le o jornal, ri e para de rir',
 'corrida':'o relogio dispara, ele corre em blocos atras da linha de luz e um arquivinho estoura o cadeado 1024 x 720',
 'estatua':'festa em volta da estatua dourada do genio, ate a sombra de verdade pendurar NAO FOI BEM ASSIM nela',
 'resposta':'o relogio parado em 23:00 e, atras dele, uma fila enorme de relogios de madrugada por onde ele caminha',
 'madrugadas':'dias e noites passam na janela enquanto a sombra monta uma chave; a caixa chega e a chave entra de primeira',
 'estudio':'fila de gravatas com jogos quebrados, a porta do quarto vira estudio e o videogame remendado sai com laco',
 'janela-acesa':'ao amanhecer ele tira o chapeu para a janela acesa da torre, a luz se apaga e o relogio volta a andar'}
MOMENTO={'linha-de-luz':{'quebrado':'tropeca num quadradao','estudante':'a linha de luz deixa tudo nitido','três':'o relogio trava em 23:00','minutos_fim':'beija a propria espada'},
 'estudante':{'nunca':'ele encosta o rosto no vidro para ver quem e','então':'o relogio comeca a andar para tras','sair':'o relogio chega a 00:00'},
 'aviso-da-empresa':{'doido':'o pano abre e mostra a caixa','própria':'a apresentadora mostra a caixa','meses':'corta para ele na plateia','antes':'ele para de bater palma','ele':'volta para o palco','problema':'a caixa solta faisca'},
 'abaixo-assinado':{'dark':'titulo DARK SOULS','sair':'bate no portao','aí':'o papel desenrola','mais':'o contador comeca','mil':'contador chega a 90.000','implorando':'ele se ajoelha','empresa':'corta para perto do portao','topou':'o portao abre'},
 'oficina':{'tinha_1':'o calendario dispara','eles':'manual de cabeca para baixo','depois':'fita adesiva','ficou':'corta para a porta','coxas':'cai um parafuso e sai fumaca'},
 'monitores':{'travada':'ele limpa a tela com a capa','esticada':'cai um monitor maior','tela':'cai o monitor gigante','você':'poe os oculos','ia':'olha o maior de todos','borrado':'ele se vira e abre os bracos'},
 'amigos':{'durante':'nome DURANTE','fazia':'ele se senta e abre o notebook','não':'ele olha para o controle desligado','quando':'o jornal cai na mesa','ele':'ele ri','era':'o jornal de perto','não_1':'para de rir','era_1':'som de duvida'},
 'corrida':{'sai':'a tela acende','relógio':'corta para as maos no teclado','começa':'o relogio dispara','contar':'corre atras da linha de luz','ele':'chega ao cadeado','destrava':'o cadeado estoura','imagem':'a linha de luz varre tudo','com_1':'mostra o arquivo minusculo','arquivo':'texto 80 KB','foto':'compara com o celular','celular':'ele ri','ele_1':'volta para o quarto','testou':'as horas passam no relogio','botou':'o arquivo sai da tela','internet':'as telas acendem','mundo':'todas as telas acesas'},
 'quarenta-e-oito':{'mil':'contador chega a 150.000','armaduras':'a lente mostra a armadura','pedras':'a lente mostra a muralha','castelos':'a lente mostra a torre'},
 'estatua':{'só':'a sombra, no alto da escada, levanta o bilhete','desmentiu':'pendura o bilhete no pescoco da estatua'},
 'resposta':{'não':'a camera se afasta e aparece a fila de relogios','ele':'ele caminha pela fila','sem':'vai ficando serio','mágica':'ja esta serio','sorte':'para e encara a camera'},
 'madrugadas':{'trinta':'texto 30 A 40 HORAS','montando':'as ultimas pecas da chave','problema':'o recorte da fechadura','ele':'olha do recorte para a chave','quando':'a porta abre','jogo':'a caixa entra','chegou':'a caixa para na frente dele','pronta':'ele levanta a chave','era':'corta para a fechadura','encaixar':'a chave entra e gira'},
 'estudio':{'atrás':'a fila de gravatas','anos':'corta para a porta com a placa QUARTO','abriu':'a placa vira ESTUDIO','próprio':'a porta se abre','estúdio':'a equipe trabalhando','pra':'o remendo na mesa','jogo':'a linha de luz conserta o remendo','computador':'o presente pronto','do':'ele salta de dentro'},
 'janela-acesa':{'lembra':'olha para a torre','todo':'a janela acesa, vista de tras dele','quase':'tira o chapeu','horas_fim':'a luz se apaga devagar'}}
