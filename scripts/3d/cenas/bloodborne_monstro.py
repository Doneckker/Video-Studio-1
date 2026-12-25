"""Em Bloodborne, o monstro e voce (productions/bloodborne-monstro)"""
import pecas
from povo import *;from pecas import _mk
G.update(
 noite=dict(sun=(.35,.75,.45),sunc=(.26,.32,.52,.6),amb=((.045,.045,.07),(.10,.115,.18)),fog=((.075,.085,.13),.0145,(.016,.019,.042),.95),expo=1.35,bloom=.6),
 porta=dict(sun=(-.5,.8,.3),sunc=(.05,.06,.10,.25),amb=((.03,.028,.04),(.045,.045,.07)),fog=((.03,.03,.05),.010,(.012,.012,.026),.9),expo=1.3,bloom=.55),
 casa=dict(sun=(.1,.55,-.8),sunc=(.42,.52,.86,.55),amb=((.022,.022,.034),(.04,.042,.066)),fog=((.24,.30,.46),.0195,(.10,.13,.24),.9),expo=1.4,bloom=.6),
 festa=dict(sun=(.55,.60,.55),sunc=(1.15,.78,.44,.6),amb=((.19,.145,.13),(.34,.30,.34)),fog=((.78,.46,.24),.0072,(.20,.17,.30),.95),expo=1.12,bloom=.5),
 cinza_noite=dict(sun=(.4,.8,-.5),sunc=(.40,.42,.55,.6),amb=((.05,.05,.06),(.13,.135,.18)),fog=((.12,.125,.16),.026,(.035,.036,.055),.9),expo=1.3,bloom=.5),
 tumba=dict(sun=(-.45,.7,-.35),sunc=(.34,.42,.62,.7),amb=((.05,.055,.075),(.12,.14,.19)),fog=((.15,.175,.225),.019,(.045,.055,.095),.9),expo=1.3,bloom=.5),
 fila=dict(sun=(.35,.55,.75),sunc=(.62,.50,.42,.55),amb=((.08,.07,.075),(.17,.155,.18)),fog=((.085,.075,.09),.0055,(.03,.026,.036),.9),expo=1.25,bloom=.5),
 caca=dict(sun=(.4,.8,-.5),sunc=(.50,.54,.74,.6),amb=((.07,.07,.085),(.17,.175,.24)),fog=((.10,.11,.16),.0085,(.035,.036,.06),.9),expo=1.3,bloom=.55),
 macro=dict(sun=(-.5,.7,.4),sunc=(.30,.24,.20,.4),amb=((.05,.04,.045),(.09,.08,.10)),fog=((.035,.028,.04),.006,(.012,.010,.018),.9),expo=1.25,bloom=.6))
# ---- cenarios
def blocos(m,x0,x1,y0,y1,z,cor,seed=1,furo=None,h=(1.5,2.1),w=(2.4,4.2),junta=.05):
    """parede de pedra no plano z, virada para +z. furo=(x0,x1,y0,y1) fica aberto"""
    r=np.random.default_rng(seed);c=srgb(cor) if isinstance(cor,str) else cor;y=y0
    while y<y1-.05:
        H_=min(y1-y,r.uniform(*h));x=x0-r.uniform(0,1.5)
        while x<x1:
            W_=r.uniform(*w);a,b=max(x0,x),min(x1,x+W_);x+=W_
            P_=[(a,b,y,y+H_)]
            if furo and b>furo[0] and a<furo[1] and y+H_>furo[2] and y<furo[3]:
                P_=[(a,min(b,furo[0]),y,y+H_),(max(a,furo[1]),b,y,y+H_)]
                if y<furo[2]: P_.append((max(a,furo[0]),min(b,furo[1]),y,furo[2]))
                if y+H_>furo[3]: P_.append((max(a,furo[0]),min(b,furo[1]),furo[3],y+H_))
            k=c*r.uniform(.82,1.14);d=r.uniform(-.07,.05)
            for a_,b_,c_,d_ in P_:
                if b_-a_>.12 and d_-c_>.06: j=junta;m.quad(np.array([a_+j,c_+j,z+d]),np.array([b_-j,c_+j,z+d]),np.array([b_-j,d_-j,z+d]),np.array([a_+j,d_-j,z+d]),k,'x',v=.04)
        y+=H_
def janela_(m,l,x,y,w,h,z,acesa,cor='#ffb455',seed=0):
    """janela de casa: moldura, vidro e cruzeta"""
    mo=srgb('#2b2124');box(m,(x,y,z),(w+.4,h+.4,.22),'x',mo);v=l if acesa else m;box(v,(x,y,z+.10),(w,h,.08),'x',srgb(cor) if acesa else srgb('#20232f'))
    box(m,(x,y,z+.17),(.10,h,.08),'x',mo)
    for k in(-1,1): box(m,(x,y+k*h/6,z+.17),(w,.09,.08),'x',mo)
    box(m,(x,y-h/2-.28,z+.18),(w+.7,.18,.5),'x',mo*1.6)
@unico
def casa(w,h,seed,porta=0):
    """sobrado com vigas, telhado em bico e chamine, virado para +z. porta: 1 fechada, 2 vao para folha() abrir. Devolve parede e janelas acesas"""
    r=np.random.default_rng(seed);m,l=M(),M();pe=srgb(('#5d5862','#655c5c','#565a66')[seed%3]);pl=srgb(('#6b5f55','#5f5a60','#6e6350','#5a5355')[seed%4]);vi=srgb('#30262a');g=5.6
    box(m,(0,g/2,-2.2),(w,g,4),'x',pe*.45);blocos(m,-w/2,w/2,0,g,-.12,pe,seed,(porta*0-1.35,1.35,0,4.9) if porta else None)
    box(m,(0,(g+h)/2,-1.7),(w,h-g,4.6),'x',pl)
    for y in np.arange(g,h+.1,(h-g)/max(1,round((h-g)/4.2))): box(m,(0,y,.66),(w+.2,.36,.3),'x',vi)
    for x in(-w/2+.15,-w/6,w/6,w/2-.15): box(m,(x,(g+h)/2,.66),(.30,h-g,.24),'x',vi)
    n=max(1,round((h-g)/4.2));dy=(h-g)/n
    for i in range(n):
        for x in((-w/3,w/3) if r.random()<.6 else (0,)): janela_(m,l,x,g+dy*(i+.52),1.35,2.2,.62,r.random()<.62,('#ffb455','#ff9c40','#ffc878')[r.integers(3)])
        s=1 if r.random()<.5 else -1
        if n>1: a,b=np.array([-s*w/6,g+dy*i,.68]),np.array([s*w/6,g+dy*(i+1),.68]);d=b-a;box(m,(a+b)/2,(.24,np.linalg.norm(d),.16),'x',vi,align(np.array([0,1.,0]),d))
    t_=srgb('#35333f');H_=h+w*.85
    for s in(-1,1):
        for k in range(4): a,b=k/4,(k+1)/4;P_=lambda q,z:np.array([s*(w/2+.6)*(1-q),h-.5+(H_-h+.5)*q,z]);m.quad(P_(a,1.1+.12*(k%2)),P_(b,1.1),P_(b,-4.4),P_(a,-4.4),t_*r.uniform(.85,1.2),'x',v=.10)
    m.tri(np.array([-w/2,h-.1,.62]),np.array([w/2,h-.1,.62]),np.array([0,H_-.5,.62]),pl*.9,'x');janela_(m,l,0,h+w*.22,.9,1.4,.60,r.random()<.5)
    x=w*r.uniform(-.3,.3);box(m,(x,h+w*.6,-2.6),(1.1,w*.75,1.1),'x',pe*.8);box(m,(x,h+w*.98,-2.6),(1.4,.3,1.4),'x',pe)
    if porta:
        for s in(-1,1): box(m,(s*1.55,2.5,.05),(.42,5.0,.6),'x',pe*1.25)
        box(m,(0,5.15,.05),(3.6,.5,.7),'x',pe*1.3);box(m,(0,.1,.5),(3.4,.3,1.4),'x',pe*1.1)
        if porta==1: q=folha()[0:2];m.t+=[list(x+[-1.3,0,-.05]) for x in q[0]];m.c+=list(q[1]);m.j+=['x']*len(q[1]);m.e+=[0]*len(q[1])
    a,b=static(m),static(l);b[2][:]=1.7;return a,b
@unico
def folha(w=2.6,h=4.85):
    """folha de porta de madeira, dobradica em x=0"""
    m=M();c=srgb('#5a3a28')
    for i in range(4): box(m,(w*(i+.5)/4,h/2,0),(w/4-.05,h,.22),'x',c*don.rng.uniform(.8,1.15))
    for y in(.2,.78): box(m,(w/2,h*y,.0),(w,.22,.32),'x',srgb('#33292a'))
    lathe(m,[(-.05,.14),(.05,.14)],'x',srgb('#9a8455'),(w*.86,h*.48,.18),rot('x',90),seg=7);return static(m)
RX=8.6
PORTAS=[(-1,-3.),(1,-7.),(-1,-13.),(1,-17.),(-1,8.),(1,5.),(1,15.),(-1,18.)]   # lado e z das portas que abrem
@unico
def rua():
    """rua estreita de pedra; devolve (parede e chao, janelas acesas)"""
    r=np.random.default_rng(8);m=M();c=srgb('#5a545c');n=9
    for i in range(-n,n):
        for k in range(-34,18): a=np.array([i*.98+(.4 if k%2 else 0)+.03,r.uniform(-.05,.05),k*1.5]);m.quad(a,a+[.92,0,0],a+[.92,0,1.44],a+[0,0,1.44],c*r.uniform(.7,1.15),'x',v=.03)
    for s in(-1,1):
        for k in range(-18,10): box(m,(s*(RX-.9),.16,k*3.),(1.8,.36,2.92),'x',c*r.uniform(1.0,1.3))
    m.quad(np.array([-60,-.25,-90]),np.array([60,-.25,-90]),np.array([60,-.25,60]),np.array([-60,-.25,60]),c*.3,'x')
    L,Z=[static(m)],[]
    for s in(-1,1):
        ds=[z for q,z in PORTAS if q==s];zs=sorted(ds);z=30.
        while z>-58:
            d=next((q for q in sorted(ds,reverse=True) if abs(q-(z-4.5))<4.6),None);w=8.6
            zc=d if d is not None else z-w/2
            if d is not None: ds=[q for q in ds if q!=d]
            a,b=casa(w+r.uniform(0,.8),r.uniform(13,19),int(z*3)%97+(50 if s>0 else 0),2 if d is not None else 1);f=lambda q:put(q,(s*RX,0,zc),-90*s);L.append(f(a));Z.append(f(b));z=min(z,zc+w/2)-w-.1
    m,l=M(),M()
    for i,(x,z,h,w) in enumerate(((-7,-74,46,3.4),(8,-78,58,3.8),(0,-88,78,5.0),(-17,-86,52,4),(19,-90,60,4.4))): torre(m,x,z,h,w,i*3+1,'#4a4a5c',l)
    L.append(static(m));Z.append(lum(static(l),1.5));return join(*L),join(*Z)
def porta_aberta(i,k,t=0):
    """porta i de PORTAS aberta k (0..1): folha girada, sala acesa atras e luz no chao. devolve malha, luz"""
    s,z=PORTAS[i];o=np.array([s*RX,0,z]);R=rot('y',-90*s);fo=folha();a=-112*k;q=[put((fo[0]@rot('y',a).T+[-1.3,0,-.05],fo[1],fo[2]),o,R=R)]
    q.append(lum(put(slab((0,2.45,-.9),(2.7,4.9,.1),'#ffb050'),o,R=R),1.9*k+.02));p=o+R@np.array([0,3.,1.6]);return join(*q),(*p,2.6*k,1.25*k,.42*k,6)
def paredes_janela(jx,acesa,fechada=0):
    p=_parede(jx);v=put(p[1],(0,0,0));return join(p[0],(v[0],v[1]*max(.03,acesa),np.full(len(v[2]),max(.02,2.0*acesa))))
@unico
def _parede(jx=0.):
    """fachada de pedra vista de perto, com uma janela grande de grade. chao em y=0, parede em z=0, vao da janela centrado em (jx,7)"""
    m,l=M(),M();c=srgb('#5b5661');w,y0,y1=2.5,3.9,10.0;blocos(m,-22,22,0,26,0,c,5,(jx-w,jx+w,y0,y1),(1.6,2.3),(2.8,4.8));r=np.random.default_rng(3)
    m.quad(np.array([-22,0,-.4]),np.array([jx-w,0,-.4]),np.array([jx-w,26,-.4]),np.array([-22,26,-.4]),c*.25,'x');m.quad(np.array([jx+w,0,-.4]),np.array([22,0,-.4]),np.array([22,26,-.4]),np.array([jx+w,26,-.4]),c*.25,'x');m.quad(np.array([jx-w,y1,-.4]),np.array([jx+w,y1,-.4]),np.array([jx+w,26,-.4]),np.array([jx-w,26,-.4]),c*.25,'x');m.quad(np.array([jx-w,0,-.4]),np.array([jx+w,0,-.4]),np.array([jx+w,y0,-.4]),np.array([jx-w,y0,-.4]),c*.25,'x')
    e=c*1.4
    for s in(-1,1): [box(m,(jx+s*(w+.35),y0+.55+1.1*k,.12),(.9 if k%2 else .7,1.04,.7),'x',e*r.uniform(.9,1.1)) for k in range(6)];m.quad(np.array([jx+s*w,y0,.2]),np.array([jx+s*w,y0,-4]),np.array([jx+s*w,y1,-4]),np.array([jx+s*w,y1,.2]),c*.7,'x')
    for k in range(7): a=math.radians(-60+20*k);box(m,(jx+(w+.5)*1.02*math.sin(a),y1-.75+1.25*math.cos(a),.14),(1.0,1.0,.75),'x',e*r.uniform(.9,1.12),rot('z',-math.degrees(a)*.55))
    box(m,(jx,y0-.22,.55),(6.4,.44,1.9),'x',e*1.1);box(m,(jx,y0-.62,.35),(5.6,.4,1.2),'x',e*.8)
    gr=srgb('#1d1a20')
    for k in range(6): x=jx-w+.42+.83*k;lathe(m,[(y0,.07),(y1+.1,.07)],'x',gr,(x,0,.28),seg=5)
    for y in(5.2,8.6): box(m,(jx,y,.28),(2*w,.12,.14),'x',gr)
    for i in range(-14,14):
        for k in range(0,16): a=np.array([i*1.6+(.7 if k%2 else 0)+.04,r.uniform(-.05,.04),k*1.5+.05]);m.quad(a,a+[1.52,0,0],a+[1.52,0,1.42],a+[0,0,1.42],c*r.uniform(.6,.95),'x',v=.03)
    m.quad(np.array([-60,-.2,0]),np.array([60,-.2,0]),np.array([60,-.2,60]),np.array([-60,-.2,60]),c*.2,'x')
    # sala acesa atras do vidro: claro no centro, escuro nas pontas, e as cortinas
    for i in range(10):
        for k in range(10):
            x,y=jx-w-1.5+.8*i,y0-1+.8*k;d=math.hypot((x+.4-jx)/4.2,(y+.4-7.6)/4.6);l.quad(np.array([x,y,-3.6]),np.array([x+.8,y,-3.6]),np.array([x+.8,y+.8,-3.6]),np.array([x,y+.8,-3.6]),srgb('#ffbe62')*max(.16,1.05-.85*d),'x',v=.04)
    for s in(-1,1):
        for k in range(4): x=jx+s*(w-.05-.34*k);l.quad(np.array([x,y0,-.7-.16*(k%2)]),np.array([x-s*.36,y0,-.7-.16*((k+1)%2)]),np.array([x-s*(.36+.10*k),y1,-.7-.16*((k+1)%2)]),np.array([x-s*.10*k,y1,-.7-.16*(k%2)]),srgb('#8a3a20')*(.55 if k%2 else .38),'x',v=.05)
    return static(m),static(l)
def fera_som(pose,k,t,face='bravo',**a):
    """corpo do Donecker virando fera, so para projetar em sombra"""
    q=posed(pose,face,t=t,maos=a.pop('maos','garra'),sem=('hat','sword') if k>.45 else ('sword',),**a);return join(q[:3],pelo(q[3],k) if k>.01 else None)
def incha(q,k,pe=(0,0,0)): pe=np.array(pe,float);return (q[0]-pe)*k+pe,q[1],q[2]
# ---- 1. gancho
def s_monstro(u,D,t): return gancho(u,D,t)
def gancho(u,D,t,laco=0):
    """u<0: preparacao do laco no fim do video (a porta ainda esta fechada, so a luz da rua)"""
    vo=9. if laco else em('monstro','você',1);ab=rampa(u,-.30,.30);k=rampa(u,1.25,2.45);ol=rampa(u,1.75,2.25);fi=rampa(u,vo-.25,vo+.10);susto=rampa(u,-.05,.22)*(1-rampa(u,1.15,1.7))
    # corpo: protege os olhos da luz, depois ergue a mao e olha para ela
    p=idle(t,spine=(-7*susto+3*ol,-12*susto+8*ol,0),head=(-4*susto+12*ol*(1-fi)-2*fi,-14*susto-24*ol*(1-fi)+2*fi,5*ol*(1-fi)),bob=-.10*susto)
    h=mix(mix((-1.75,4.1,.4),(-.75,7.35,2.1),susto),(-2.35,6.75,1.75),ol);h=mix(h,(-1.95,6.7,2.0),fi);pw=max(susto,ol)
    fx=mix((.35,1,.1),(-.22,1,.10),ol);f=mixe(mixe(expr('medo'),expr('curioso'),rampa(u,1.2,1.7)),expr('medo'),rampa(u,2.35,2.7));f=mixe(f,expr('surpreso' if laco else 'vazio'),0 if not laco else 1-susto) if laco else f
    ma=(('solta','aberta',susto) if u<1.6 else (dedos(('solta','aberta',rampa(u,1.9,2.6))),'garra',.45*rampa(u,2.5,3.6)));q=posed(p,f,t=t,wind=.25+.9*max(0,1-abs(u-.2)/.8),hand=(('R',tuple(h)),) if pw>.02 else None,maos={'R':ma} if pw>.02 else None,pulso={'R':(tuple(fx),(.25,.1,1) if ol<.5 else tuple(mix((.75,0,-.62),(.2,0,1),fi)),pw)} if pw>.02 else None)
    L=np.array([.0,3.4,30.]);zp=-7.;pa=put(paredes_janela(-6.4,0),(0,0,zp));X=[pa,q[:3]]
    # a sombra e outra pessoa: ergue os bracos e abre a boca
    pf=pm(p,dict(bob=-.2,spine=(10,-26,0),head=(-14,-62,0),armL=(-14,0,60),armR=(-14,0,-58),foreL=(-10,0,52),foreR=(-10,0,-44),thighL=(-14,0,8),thighR=(10,0,-8)),k);bt=.5+.5*math.sin(t*3.1);pf['armR']=(pf['armR'][0],0,pf['armR'][2]-14*k*bt-22*fi);pf['armL']=(pf['armL'][0],0,pf['armL'][2]+12*k*(1-bt)+22*fi)
    s=fera_som(pf,k,t,maos=('solta','garra',k)) if k>.01 else (q[0],q[1],q[2]);sh=sombra(incha(s,1+.66*k+.06*fi,(0,0,0)),L,(0,0,1),zp+.09,'#070304');sh=(sh[0]+[.5+.5*k,0,0],sh[1],sh[2]);X.append(sh)
    pi=sombra(q[:3],L,(0,1,0),.04,'#0a0605');z=pi[0][...,2].min(1)>zp+.2;X.append(tuple(a[z] for a in pi))
    # a porta do outro lado da rua, bem na frente da camera
    fo=folha(3.4,13.);an=8+98*ab;Pt=[]
    for d in(-1,1): f_=(fo[0]*[-d,1,1],fo[1],fo[2]);Pt.append(((f_[0])@rot('y',d*an).T+[d*3.35,-.2,14.6],f_[1],f_[2]))
    m=M()
    for d in(-1,1): box(m,(d*13.4,8,14.6),(20,30,.6),'x',srgb('#231c20'))
    ba=join(*Pt,static(m));X.append(ba);X.append(lum(sombra(ba,L,(0,0,1),zp+.12,'#060408'),.001))
    kl=ab;fl=max(0,1-abs(u-.12)/.30);z=sm(max(0,u)/2.6);g=rampa(u,vo-.35,vo+.25);eye=mix(mix((-.5,5.6,22.5),(-.9,4.6,21.8),z),(-.4,6.0,16.0),g);at=mix(mix((.1,8.6,-2),(.2,10.6,-4),z),(.15,10.2,-2),g);sk=.16*max(0,1-abs(u-.1)/.35)+.10*max(0,1-abs(u-2.62)/.25)*(u>2.6)+.12*max(0,1-abs(u-vo)/.3)
    return tela(join(*X,motes(t,70,(0,8,4),(16,16,16),5,'#ffd9a0',.05,-.5,1.6*kl+.05)),eye,at,46,'porta',[(1.2,6.5,26,(2.1+2.4*fl)*kl,(1.42+1.6*fl)*kl,(.80+.9*fl)*kl,34),(-4,7,8,.20,.24,.42,10)],t=t,shake=sk,expo=1.3+.5*fl*kl,cen=(0,6,2),ext=26)
def rasgado(im,txt,cy,s,t,k,cor=(214,24,26)):
    """palavra gigante cortada por garras; k = 0 inteira, 1 rasgada"""
    m,o=mascara(txt,cy,s);S=s*W/1080;Y,X=np.mgrid[0:H,0:W].astype(np.float32);x=(X-W/2)/S;y=(Y-cy*W/1080)/S;c=np.zeros((H,W),np.float32);dx=np.zeros((H,W),np.float32)
    for i,b in enumerate((-1.25,-.42,.42,1.25)):   # quatro garras em diagonal
        kk=np.clip(k*1.5-i*.12,0,1);d=(x-b*1.0)*.92+(y)*.42;comp=(y+.62)/1.24<kk;w=.055*np.clip(1-np.abs(y/.62)**3,0,1)*kk;c=np.maximum(c,np.clip((w-np.abs(d))*S*.7+.5,0,1)*comp*(np.abs(y)<.62));dx+=np.where((d>0),1,0)*.05*kk*S
    mx=(X-dx+.10*k*S).astype(np.float32);my=(Y+.02*S*k*np.sign(x)).astype(np.float32);m2=cv2.remap(m.astype(np.float32),mx,my,cv2.INTER_LINEAR);o2=cv2.remap(o.astype(np.float32),mx,my,cv2.INTER_LINEAR)
    im=pinta(im.astype(np.float32),np.clip(o2-c*0,0,1),(10,3,4),.92);n=ruido(7,int(30*W/1080)+1)[...,None];cc=np.array(cor,np.float32)*(.72+.45*n);mm=(m2*(1-c))[...,None];im=im*(1-mm)+cc*mm;im=brilho(im,m2*(1-c),(1,.16,.10),.35,22);return pinta(im,c*np.clip(m2+o2,0,1),(6,2,3),1.)
def titulos(a,name,u,D,t):
    im=a
    if name=='monstro':
        t0=2.6
        if u>t0-.02: x=u-t0;im=zoom(lambda q:rasgado(q,'MONSTRO',330,172,t,rampa(x,.06,.24)),im.astype(np.float32),1+.55*max(0,1-x/.12)+.012*x,330)
    if name=='verdade-ou-mentira':   # as duas respostas, uma de cada lado do rasgo
        e=em_(name);fe=1-rampa(u,D-1.0,D-.75)
        for w,x0,cy,c in(('VERDADE',e('verdade',1)-.05,180,(236,168,64)),('MENTIRA',e('mentira')-.05,308,(206,30,28))):
            x=u-x0
            if x>0 and fe>.02: b=im;im=zoom(lambda q:rasgado(q,w,cy,128,t,rampa(x,.05,.2)*.5,c),im.astype(np.float32),1+.35*max(0,1-x/.12),cy);im=np.asarray(b,np.float32)*(1-fe)+im*fe
    return np.clip(im,0,255).astype(np.uint8)
# ---- 2. a rua
def mao_acena(t,k=1):
    """dedos ondulando num tchau"""
    p=MAOS['aberta'].copy();q=np.arange(8)//2;p[:8]+=k*34*np.clip(np.sin(t*10.5-q*.95),0,1);return p
CHEGA=[('bone','tocha',(-4.5,-2.0)),('velho','forcado',(4.5,-3.6)),('mulher','tocha',(-2.9,-7.6)),('loiro','tocha',(2.9,-8.8)),('aba','forcado',(-4.7,4.0)),('ferreiro','tocha',(4.9,2.6)),('moca','tocha',(3.6,9.0)),('jovem','forcado',(-3.6,9.6))]
def hostil(i,nome,obj,u,t,pos,yaw,anda=0,mira=0,acesa=1,face='bravo',voz=None,**a):
    """morador com tocha ou forcado; anda 0..1 e o tamanho do passo; mira 0..1 abaixa o forcado na direcao de quem esta na frente"""
    v,f=ritmo(nome,i);p=walk(t*7*v+f,.75*anda) if anda>.02 else vive(nome,t,i);b=math.sin(t*4.2*v+f);p['spine']=(8+4*b*(1-mira),(6*b if obj=='tocha' else -16),0);p['head']=(-8+3*b,0,4*math.sin(t*2.3*v+f));vz=voz if voz is not None else .75*max(0,math.sin(t*5.2*v+f))**.6
    if obj=='tocha': h=(('R',(-1.95,6.5+.55*b,1.5)),('L',(1.35,5.4+.5*max(0,-b),2.2)));o=('tocha','R',(-.18+.10*b,1,.42));m={'L':('solta','apontar',rampa(math.sin(t*1.9*v+f),-.2,.4))}
    else: d=mix((-.12+.06*b,1,.12),(.02,.10+.05*b,1),mira);h=(('R',tuple(mix((-1.7,5.2+.3*b,1.6),(-1.0,4.7,1.1+.35*b),mira))),('L',tuple(mix((-1.5,3.9,1.7),(.0,5.0,2.5+.35*b),mira))));o=('forcado','R',tuple(d),.8);m={'L':'segurar'}
    q,I_=morador(nome,p,face,pos,yaw,t,k=i,obj=o,hand=h,maos=m,voz=vz,**a);return join(q,chama(I_['ponta'],t,acesa*(1.+.5*max(0,1-abs(acesa-.6)/.4)),i) if obj=='tocha' else None),I_
def s_oi(u,D,t):
    e=em_('oi');lv=e('levantei')-.15;ru=e('rua')-.30;to=e('tocha')-.15;fo=e('forcado')-.1;an=sm(u/(lv-.1));zd=-9*(1-an);ac=rampa(u,lv,lv+.35);su=rampa(u,ru+.15,ru+.6);ca=rampa(u,to-.55,to-.1);w=1-rampa(u,lv-.45,lv-.05)
    p=pm(idle(t),walk(u*7.2,.8),w);v=max(0,u-ru);lk=-46*rampa(v,.35,.65)+92*rampa(v,1.0,1.4)-46*rampa(v,1.9,2.3);p['head']=(-6*(1-su)+4*su,10*math.sin(u*2.6)*w+lk*(1-ca*.4),(5*math.sin(t*4.5)*ac)*(1-su));p['spine']=(3-13*su,lk*.25,0);p['bob']=p.get('bob',0)-.35*ca
    if ca>0: p['thighL']=(-10*ca,0,6);p['thighR']=(16*ca,0,-8);p['shinR']=(16*ca,0,0)
    b=math.sin(t*10.5);on=(1-su);h=mix((-1.75,4.1,.4),mix((-2.45+.22*b,7.7,1.0),(-2.15,6.7,1.5),su),ac);H_=[('R',tuple(h))];md=MAOS['aberta'].copy()
    if su<=0: md=dedos(('solta',mao_acena(t),ac))
    else:
        for f in range(4): md[2*(3-f):2*(3-f)+2]=mix(md[2*(3-f):2*(3-f)+2],(70,70),rampa(v,.45+.13*f,.62+.13*f)*(1-ca))
    pu={'R':((-.12+.30*b*on,1,.10),(.05,.1,1),ac)};mm={'R':md}
    if ca>0: H_.append(('L',tuple(mix((1.75,4.1,.4),(2.05,6.6,1.7),ca))));pu['L']=((.12,1,.1),(0,.1,1),ca);mm['L']=('solta','aberta',ca)
    f=mixe(mixe(expr('feliz'),expr('surpreso'),su),expr('medo'),rampa(v,.9,1.3));q=posed(p,f,(0,0,zd),0,t=t,wind=.28,hand=H_ if ac>0 else None,maos=mm if ac>0 else None,pulso=pu if ac>0 else None);pa,lz=rua();X=[pa,lz,q[:3]];L=[]
    for i,(nome,ob,(x,z)) in enumerate(CHEGA):
        t0=(.0,.28,.52,.72,.40,.62,1.15,1.0)[i];k=rampa(v,t0,t0+.28) if u>ru else 0;s,zp=PORTAS[i];q_,l=porta_aberta(i,min(1,k*1.0));X.append(q_)
        if k>.02: L.append(l)
        a=rampa(v,t0+.12,t0+1.35)
        if k<=.05: continue
        pos=mix((s*(RX+.6),.12,zp),(x,0,z),a);dz=np.array([0,0,0])-pos;y=math.degrees(math.atan2(dz[0],dz[2]));pos[1]+=.10*abs(math.sin(t*7+i))*(0<a<1);ti=t0+.45;ac_=min(1,max(0,v-ti)/.22) if ob=='tocha' else 0
        m_,I_=hostil(i,nome,ob,u,t,tuple(pos),y,1-abs(2*a-1)**4 if a<1 else 0,rampa(u,fo-.35,fo+.05)*(ob=='forcado'),ac_);X.append(m_)
        if ac_>0: L.append(luzt(I_['ponta'],t,ac_,i,6.5))
    g=rampa(u,ru-.1,ru+1.7);z=sm(u/max(.1,ru));eye=mix((1.5-2.0*z,6.3,zd+16.2-1.2*z),(.6,12.0,26.5),g);at=mix((-.45*ac,6.5,zd),(0,4.6,-1.5),g);eye[2]-=1.6*rampa(u,to-.2,D)
    return tela(join(*X,motes(t,50,(0,7,2),(16,14,26),5,'#ffb070',.05,.9,1.8)),eye,at,42+8*g,'noite',[(2.5,8.5,zd+9,1.35*(1-g),1.0*(1-g),.72*(1-g),9),(-6,7,zd-2,.5*(1-g),.24*(1-g),.10,8)]+L[:12],cen=(0,4,0),ext=24,t=t,shake=.05*rampa(u,to,to+.2))
# ---- 3. os gritos
def s_gritos(u,D,t):
    e=em_('gritos');C=[0]+[x-.10 for x in(e('sai'),e('você'),e('tudo'),e('fera'),e('fera',1),e('estão'))]+[D];i=max(j for j in range(7) if u>=C[j]);v=u-C[i];d=C[i+1]-C[i];k=sm(v/d);pa,lz=rua();X=[pa,lz];L=[];vz=min(1,VOZ['ab']*1.7)
    def fundo(lst,z0=-7):
        for j,(n,o,x,z) in enumerate(lst): m_,I_=hostil(j+20,n,o,u,t,(x,0,z0+z),-math.degrees(math.atan2(x,14)));X.append(m_);(o=='tocha') and L.append(luzt(I_['ponta'],t,1,j,6))
    if i==0:   # o dono da historia pede atencao: indicador erguido e mao na orelha
        a=rampa(v,.25,.6);o_=rampa(v,e('presta')+.35,e('presta')+.75);p=idle(t,spine=(3+6*o_,-16*o_,0),head=(-2,-10*a-14*o_,-9*o_+3*a));q=posed(p,mixe(expr('serio'),expr('curioso'),a),t=t,hand=(('R',tuple(mix((-1.75,4.1,.4),(-2.05,6.5,1.9),a))),('L',tuple(mix((1.75,4.1,.4),(2.05,7.95,.55),o_)))),maos={'R':('solta','um',a),'L':('solta','reta',o_)},pulso={'R':((.10+.06*math.sin(t*6),1,.05),(.1,0,1),a),'L':((-.10,1,.12),(-.25,0,1),o_)});X.append(q[:3])
        fundo((('bone','tocha',-4.4,0),('velho','forcado',4.2,-1),('mulher','tocha',2.0,-5),('ferreiro','tocha',-1.9,-6)),-7.5);eye,at,fv=(1.3-1.0*k,7.0,17.2-2.2*k),(-.1,7.2,0),40;L.append((3,8.5,8,1.5,1.05,.75,8))
    elif i<=4:
        n,o=(('bone','tocha'),('mulher','tocha'),('velho','forcado'),('ferreiro',None))[i-1];b=math.sin(v*13);g=rampa(v,.02,.20);H_=None;ob=None;fv=40;fe=0
        if i==1: sw=rampa(v,.18,.50);ob=('tocha','R',(-.25,1,.2));H_=(('R',(-2.4,6.6,.9)),('L',tuple(mix((.9,7.3,2.2),(2.7,7.5,1.3),sw))));M_={'L':'apontar'};P_={'L':(tuple(mix((-.3,.2,1),(1,.12,.5),sw)),(0,-1,0))};po=vive(n,t,9,spine=(12*g,-10+22*sw,0),head=(-10,6-10*sw,4));eye,at=(-1.6,8.3,11.6-1.1*k),(.55,7.9,0)
        if i==2: ob=('tocha','L',(.25,1,.2));H_=(('L',(2.5,6.5,.8)),('R',(-1.55+.5*b*.7,7.7,2.2)));M_={'R':'um'};P_={'R':((.35*b,1,.1),(0,0,1))};po=vive(n,t,9,spine=(10*g,8,0),head=(-6,13*math.sin(v*12),0));eye,at=(1.5,8.0,11.0-1.1*k),(-.3,7.8,0)
        if i==3: ob=('forcado','L',(.1,1,0),.6);H_=(('L',(2.2,5.6,1.2)),('R',(-1.75+.06*math.sin(v*31),7.5+.06*math.sin(v*37),2.1)));M_={'R':'apontar'};P_={'R':((.42,.10,1),(.3,-1,0))};po=vive(n,t,9,spine=(16*g,10,0),head=(-14,-8,5));eye,at=(-1.0,7.5,10.8-1.0*k),(-.35,7.7,0)
        if i==4: H_=(('L',(2.0,7.4+.2*b,1.9)),('R',(-2.0,7.4-.2*b,1.9)));M_='garra';P_={q:((s*.2,1,.35),(0,0,1)) for q,s in(('L',1),('R',-1))};po=vive(n,t,9,spine=(24*g,0,0),head=(-24*g,0,0));fe=.75*rampa(v,.12,.4);eye,at=(.4,8.0,9.0-1.6*k),(0,8.6,0);vz=max(vz,.75*(v<.55))
        q,I_=morador(n,po,mixe(expr('bravo'),expr('medo'),.25 if i==3 else 0),(0,0,0),0,t,k=3,obj=ob,hand=H_,maos=M_,pulso=P_,voz=vz,fera=fe);X.append(q);L+=[(3.4,9.5,6.5,1.5,.85,.42,7),(-4,7,5,.40,.42,.62,7)]
        if ob and ob[0]=='tocha': X.append(chama(I_['ponta'],t,1,2));L.append(luzt(I_['ponta'],t,1.,1,5))
        fundo({1:(('aba','forcado',3.2,0),('moca','tocha',-3.4,-4)),2:(('loiro','tocha',-3.2,0),('aba','forcado',3.0,-4)),3:(('jovem','tocha',3.4,-1),('bone','tocha',-3.0,-3)),4:(('velho','forcado',-3.4,-1),('mulher','tocha',3.2,-3))}[i],-6.5)
    elif i==5:   # todos apontam juntos; a camera foge de costas ate achar o Donecker
        a=rampa(v,.02,.18);r_=sm((v-.45)/(d-.45))**1.4
        for j,(n,o,x,z) in enumerate((('ferreiro','tocha',0,0),('bone','tocha',-3.1,-1.4),('mulher','tocha',3.1,-1.2),('velho','forcado',-5.4,-3.6),('aba','forcado',5.5,-3.4),('loiro','tocha',-1.6,-5.0),('moca','tocha',1.7,-5.2))):
            w,f=ritmo(n,j);b=math.sin(t*5*w+f);y=-math.degrees(math.atan2(x,16));p=vive(n,t,j,spine=(12*a,10,0),head=(-10,-4,3*b));h=(('L',(2.2,6.6+.2*b,.8)),('R',tuple(mix((-1.75,4.3,.6),(-1.55,7.4+.06*b,2.1),a))));m_,I_=morador(n,p,'bravo',(x,0,z),y,t,k=j,obj=(o,'L',(.2,1,.25)) if o=='tocha' else (o,'L',(.12,1,.1),.7),hand=h,maos={'R':'apontar'},pulso={'R':((.62,.05,1),(.3,-1,0),a)},voz=max(vz,.3*(v<.8)),fera=.8*rampa(v,.25,.7));X.append(m_)
            if o=='tocha': X.append(chama(I_['ponta'],t,1,j));L.append(luzt(I_['ponta'],t,1,j,6))
        q=DN(idle(t,spine=(-5,0,0),head=(0,0,0),armL=(-20,0,20),armR=(-20,0,-20)),'surpreso',(.0,0,16.5),180,t=t,wind=.4);X.append(q);eye,at,fv=(.6+1.6*r_,3.0+5.6*r_,11.5+17.0*r_),(0,8.2-1.2*r_,0),46;L.append((0,7,13,1.2,.7,.35,6))
    else:
        a=rampa(v,.12,.45);o_=rampa(v,.55,.8);h=mix((-1.75,4.1,.4),(-.15,5.75,1.85),a)+[0,0,-.18*abs(math.sin(v*7))*a];q=posed(idle(t,spine=(-3,6*math.sin(v*2),0),head=(3+6*a*(1-o_),-26+30*a,8*a)),mixe(expr('surpreso'),expr('curioso'),o_*.6),t=t,wind=.3,hand=(('R',tuple(h)),('L',tuple(mix((1.75,4.1,.4),(2.6,5.0,1.4),o_)))),maos={'R':('solta','apontar',a),'L':('solta','aberta',o_)},pulso={'R':((.35,.12,-1),(.3,-1,0),a),'L':((.75,.35,.7),(0,1,.3),o_)});X.append(q[:3]);eye,at,fv=(-1.0+.8*k,6.9,13.6-2.0*k),(.05,7.0,0),40;L+=[(2.6,7.5,8,1.9,1.05,.5,8),(-3.5,6,7,1.2,.6,.25,7)]
    im=tela(join(*X,motes(t,36,(0,8,0),(12,12,14),5,'#ffa050',.05,1.6,2.2)),eye,at,fv,'noite',L[:10],cen=(0,5,0),ext=22,t=t,shake=(.07 if 0<i<6 else .0)+.16*max(0,1-v/.14)*(i>0))
    return im
# ---- 4. a fresta
@unico
def quarto():
    """quarto escuro visto de dentro: parede do fundo com o vao da janela em z=0 (x -3.4..3.4, y 3.2..12)"""
    m=M();c=srgb('#4a3f42');x,y0,y1=3.4,3.2,12.4
    for a in(((-14,-1),(-x,-1),(-x,20),(-14,20)),((x,-1),(14,-1),(14,20),(x,20)),((-x,-1),(x,-1),(x,y0),(-x,y0)),((-x,y1),(x,y1),(x,20),(-x,20))): m.quad(*[np.array([*p,0.]) for p in a],c,'x')
    w=srgb('#3a2a24')
    for s in(-1,1): box(m,(s*(x+.2),7.8,.1),(.6,9.6,.7),'x',w);m.quad(np.array([s*x,y0,0]),np.array([s*x,y0,-1.4]),np.array([s*x,y1,-1.4]),np.array([s*x,y1,0]),c*.8,'x')
    box(m,(0,y0-.2,.3),(8.2,.45,1.4),'x',w*1.3);box(m,(0,y1+.2,.1),(7.6,.5,.7),'x',w)
    for q in(0,): box(m,(q,7.8,-1.2),(.16,9.2,.16),'x',w*.6);box(m,(0,8.6,-1.2),(6.8,.16,.16),'x',w*.6)
    for i in range(-8,8): box(m,(i*1.7,-.1,5),(1.62,.2,14),'x',w*don.rng.uniform(.7,1.1))
    box(m,(-7.4,4.2,1.),(2.6,.25,1.6),'x',w);[lathe(m,[(0,.45),(1.1,.5),(1.4,.2),(1.9,.22)],'x',srgb('#5a4a4c'),(-8.1+1.4*i,4.3,1.),seg=7) for i in range(2)];return static(m)
def cortinas(k,t,cor='#5a2622'):
    """duas cortinas; k 0 fechadas, 1 fresta aberta"""
    m=M();c=srgb(cor)
    for s in(-1,1):
        n=11;ab=.10+2.05*k
        for i in range(n):
            f=lambda j,y:np.array([s*(ab*(.55+.45*(12.3-y)/9)+(4.0-ab)*j/n),y,.55+.20*math.sin(j*2.1+s)+.05*math.sin(t*1.4+j*.7+y*.4)])
            for a,b in((2.6,7.4),(7.4,12.3)): m.quad(f(i,a),f(i+1,a),f(i+1,b),f(i,b),c*(1 if i%2 else .72),'x',v=.05)
    lathe(m,[(-4.8,.12),(4.8,.12)],'x',srgb('#6a5236'),(0,12.35,.6),rot('z',90),seg=6);return static(m)
def fumaca(o,t,s=1.,seed=0):
    r=np.random.default_rng(seed);return motes(t+seed,12,np.array(o)+[0,2.*s,0],(.8*s,4*s,.8*s),seed,'#6f7488',.17*s,.9,.55,.35)
@unico
def outro_lado():
    """calcada e casas do outro lado da rua, vistas pela janela"""
    m=M();c=srgb('#5a5a6a')
    for i in range(-12,12):
        for k in range(12): a=np.array([i*1.6+(.8 if k%2 else 0),-1.45,-2-k*1.5]);m.quad(a,a+[1.54,0,0],a+[1.54,0,-1.44],a+[0,0,-1.44],c*don.rng.uniform(.7,1.1),'x',v=.03)
    L=[static(m)]
    for i,(x,h) in enumerate(((-13,15),(-4.2,12.5),(4.8,16),(13.6,13))): a,b=casa(8.6,h,31+i,1);L+=[put(a,(x,-1.4,-19.5)),put((b[0],b[1]*.5,b[2]*.6),(x,-1.4,-19.5))]
    return join(*L)
def s_fresta(u,D,t):
    e=em_('fresta');es=e('estranho')-.35;de=e('derrubando')-.1;um=e('um')-.05;k=.30+.70*rampa(u,.15,es);fc=rampa(u,D-.34,D-.04);k*=1-fc*1.0;x=mix(7.6,1.95,rampa(u,es-.2,de+.55));pr=rampa(u,um-.35,um+.15);X=[outro_lado()]
    p=pm(walk(u*5.6,.7,spine=(6,0,0)),idle(t,spine=(4,0,0)),rampa(u,de+.35,de+.75));p['head']=(4-4*pr,72*pr,0);q=posed(p,'vazio',(x,-1.4,-6.5),-90,t=t,wind=.45,back=.5,sword=((-.55,4.9,1.2),(-.35,.55,-.75)),fala=False);sil=(q[0],q[1].mean(1,keepdims=True)*np.array([.012,.014,.022])+.001,np.full(len(q[2]),2.));X.append(sil)
    if pr>.4: X.append(olhos_acesos(q[3],expr('serio',pal=.30-.12*pr),k=1.7*(pr-.4)/.6))   # so os olhos brilham, olhando para dentro
    L=[(0,9,2.5,.05,.05,.07,6)]
    for i,(a,z) in enumerate(((4.6,-9.5),(1.2,-12),(-3.4,-9),(6.6,-13),(-1.6,-14),(-5.4,-12.5))):   # tochas caidas: apagam uma por uma depois que ele passa
        t0=(.5,1.1,um-.1,1.7,um+.12,um+.32)[i];s=1-rampa(u,t0,t0+.35);o=np.array([a,-1.2,z]);X.append(put(tocha()[0],o,R=rot('y',37*i)@rot('z',86)));pt=o+rot('y',37*i)@rot('z',86)@np.array([0,1.9,0])
        if s>.05: X.append(chama(pt,t,.95*s,i));L.append(luzt(pt,t,.8*s,i,4.5))
        if s<.6: X.append(fumaca(pt,t,1,i))
    # quem espia: uma mulher abraca o filho, de costas para nos
    en=rampa(u,um-.1,um+.35);a,_=morador('touca',vive('touca',t,1,spine=(4+4*en,-8,0),head=(2,-16+10*rampa(u,es,de),0)),'medo',(-2.55,-2.0,3.4),156,t,k=1,hand=(('L',(-.4,4.6,1.6)),('R',tuple(mix((-1.5,4.6,1.5),(-1.9,6.6,2.2),rampa(u,.1,.5)*(1-en))))),maos='segurar');b,_=morador('jovem',vive('jovem',t,2,spine=(3+8*en,0,0),head=(-10+14*en,8,0)),'medo',(2.0,-.6,3.8),192,t,.66,k=2,hand=(('L',(.5,5.4,1.7)),('R',(-.5,5.4,1.7))),maos='punho');X+=[a,b,quarto(),cortinas(k,t)]
    z=sm(u/D);return tela(join(*X,motes(t,30,(0,7,3),(9,9,6),3,'#8f98b8',.03,-.2,.7)),(1.0-1.4*z,7.7,15.4-2.4*z),(-.1,7.3,0),46,'casa',L+[(0,8,-3,.42*k,.52*k,.80*k,5)],v=.55,cen=(0,5,-4),ext=20,t=t)
# ---- 5. a cura
@unico
def frasco():
    """frasco de vidro com liquido vermelho que brilha; base na origem, altura 2"""
    m,l=M(),M();v=srgb('#8fa0a8');lathe(l,[(.06,.40),(.95,.44),(1.12,.30)],'x',srgb('#e01a22'),seg=8);lathe(m,[(-.02,.42),(.06,.47)],'x',v,seg=8);lathe(m,[(1.12,.33),(1.3,.17),(1.62,.17),(1.66,.24),(1.74,.24)],'x',v,seg=8);lathe(m,[(1.7,.15),(1.98,.19)],'x',srgb('#7a5634'),seg=7)
    for i in range(8): a=2*math.pi*i/8;box(m,(.455*math.sin(a),.52,.455*math.cos(a)),(.045,1.0,.045),'x',v*1.2)
    q=static(l);q[2][:]=1.9;return join(static(m),q)
DEG,ALT=1.7,.62
@unico
def escadaria():
    m,l=M(),M();c=srgb('#a08c78');n=14
    for i in range(n): 
        for k in range(6): box(m,(-7.5+3*k,ALT*(i+.5)-1.,-DEG*(i+.5)),(2.94,ALT+2.,DEG),'x',c*don.rng.uniform(.88,1.1))
    y=ALT*n
    for i in range(-4,4):
        for k in range(8): box(m,(i*3+1.5,y-.3,-DEG*n-1.5-3*k),(2.94,.6,2.94),'x',c*don.rng.uniform(.95,1.15))
    for s in(-1,1):
        for i in range(0,n+1,2): lathe(m,[(-1,.62),(1.5,.5),(1.7,.75),(1.95,.75)],'x',c*1.15,(s*9.6,ALT*i,-DEG*i),seg=8);lathe(l,[(0,.30),(.55,.38),(1.1,.05)],'x',srgb('#ffc060'),(s*9.6,ALT*i+2.0,-DEG*i),seg=6)
        a,b=np.array([s*9.6,1.8,0]),np.array([s*9.6,y+1.8,-DEG*n]);d=b-a;box(m,(a+b)/2,(.7,np.linalg.norm(d),.35),'x',c*1.1,align(np.array([0,1.,0]),d))
    # arco no alto
    for s in(-1,1): pillar(m,(s*7.4,y,-DEG*n-9),17,1.25,'#a8937c')
    for k in range(9): a=math.radians(-80+20*k);box(m,(8.0*math.sin(a),y+15.5+7*math.cos(a),-DEG*n-9),(3.2,2.0,2.6),'x',c*don.rng.uniform(1.0,1.2),rot('z',-math.degrees(a)))
    for i in range(-14,14):
        for k in range(26): a=np.array([i*2.4+(1.2 if k%2 else 0),-.05,1.0+k*2.4]);m.quad(a,a+[2.3,0,0],a+[2.3,0,2.3],a+[0,0,2.3],c*don.rng.uniform(.62,.85),'x',v=.03)
    m.quad(np.array([-130,-.3,-130]),np.array([130,-.3,-130]),np.array([130,-.3,130]),np.array([-130,-.3,130]),c*.55,'x')
    for i,(x,z,h,w) in enumerate(((-17,-34,34,3.4),(18,-38,40,3.6),(-27,-52,50,4),(28,-56,54,4.2),(-10,-66,62,4.6),(12,-70,70,5),(0,-84,86,6),(-38,-30,30,3.6),(38,-34,34,3.8),(-24,-14,20,3),(25,-12,22,3))): torre(m,x,z,h,w,i*2+3,'#8f7a70',l)
    q=static(l);q[2][:]=1.9;return static(m),q
def circ(o,r_): return [np.array(o)+[r_*math.cos(a),r_*math.sin(a),0] for a in np.linspace(0,6.283,14,endpoint=False)]
def s_cura(u,D,t):
    e=em_('cura');sg=e('sangue')-.1;cu=e('curar')-.05;vi=e('vinha')-.15;yt=ALT*14;zt=-DEG*14-3.2;pa,lz=escadaria();X=[pa,lz];r=rampa(u,sg,cu+.1);ok=rampa(u,cu,cu+.7);mh=math.sin(t*1.6)
    # quem cura, no alto, com o frasco erguido
    ho=mix((-.4,7.6+.10*mh,1.9),(-.2,5.6,2.6),rampa(u,sg-.2,sg+.5)*(1-rampa(u,cu+.5,cu+1.1)));q,I_=morador('curandeira',vive('curandeira',t,0,spine=(4+8*r*(1-ok),0,0),head=(4+6*r*(1-ok),0,0)),'sereno',(0,yt,zt-3.0),24,t,hand=(('R',tuple(ho)),('L',(.55,ho[1]-.9,ho[2]-.15))),maos={'R':'segurar','L':'segurar'},pulso={'R':((.4,.8,.3),(.7,-.3,.4))});X.append(q);W_=I_['W'];p0=I_['g'](palma(W_,'R',.35,.1)[0]);X.append(put(frasco(),p0-[0,.9,0],0,.95+.05*mh));gl=1+.25*mh+1.2*max(0,1-abs(u-cu)/.5)
    L=[(p0[0],p0[1]+.3,p0[2]+.9,2.6*gl,.35*gl,.32*gl,4.5),(3,yt+9,zt+7,1.1,.75,.45,10)]
    # quem recebe: curvado com a bengala, endireita, solta a bengala e sorri olhando as maos
    en=ok;po=vive('velho',t,0,spine=(44*(1-en)-6*en,0,0),head=(-26*(1-en)-4*en+10*rampa(u,cu+.9,cu+1.3),0,0),bob=-.55*(1-en));h=(('R',tuple(mix((-1.1,4.4,2.3),(-1.9,6.0,1.9),en))),('L',tuple(mix((.8,4.6,2.0),(1.9,6.0,1.9),en))));b_=u<cu+.12;q,I2=morador('velho',po,mixe(expr('triste'),expr('feliz'),en),(0,yt-.0,zt+1.9),176-74*rampa(u,cu+.25,cu+.85),t,hand=h,obj=('bengala','R',(0,1,.12)) if b_ else None,maos={'L':('solta','aberta',en),'R':('segurar','aberta',en)},pulso={'L':((.3,.6,.7),(-.2,.7,-.6),en),'R':((-.3,.6,.7),(.2,.7,-.6),en)} if not b_ else None);lu=max(0,1-abs(u-cu-.15)/.45);X.append((q[0],q[1]*(1-.55*lu)+srgb('#ff4a3a')*.55*lu,q[2]))
    if not b_: w=u-cu-.12;X.append(put(bengala()[0],(-1.6-1.2*min(w,.7),yt+max(.2,3.6-9*w*w),zt+2.2+1.2*min(w,.7)),R=rot('z',min(88,w*150))))
    if r>.05: X.append(motes(t,34,(0,yt+6,zt+.0),(3,7,4),3,'#ff3a34',.07,1.6*(1),2.6))
    X.append(burst((0,yt+6.2,zt+1.6),u-cu,60,'#ff6a50',3,7,.13,.8))
    # a fila
    F=('mulher','ferreiro','avo','loiro','touca','aba','moca','jovem','bone','mae')
    far=u>vi-.3
    for i in range(13 if far else 4):
        n=F[i%10];j=2.0+i*2.15;x=.5*math.sin(i*2.1);st=DEG*14-j*1.05;z=-st if st>0 else -st;y=ALT*max(0,math.ceil((-z)/DEG)) if z<0 else 0;v,f=ritmo(n,i);an=abs(math.sin(t*2.2*v+f));q,_=morador(n,vive(n,t,i,spine=(14+9*math.sin(i*1.7),0,3*math.sin(t*1.3*v+f)),head=(-16,16*math.sin(t*.7*v+f),0)),('triste','curioso','triste','sereno','curioso')[i%5],(x,min(yt,y)+.06*an,z),180+10*math.sin(i*3+t*.5),t,k=i,hand=(('L',(.7,4.9,1.6)),('R',(-.7,4.9,1.6))) if i%3 else None,maos='segurar' if i%3 else None);X.append(q)
    if far: X.append(fila_longe(F))
    g=rampa(u,vi-.35,D-.1);z=sm(u/max(.1,vi));eye=mix(mix((14.5,yt+7.6,zt+4.5),(12.6,yt+7.0,zt+3.2),z),(13.5,14.0,38),g);at=mix(mix((0,yt+7.0,zt-.9),(.0,yt+6.3,zt+.35),z),(0,10.5,-16),g)
    return tela(join(*X,motes(t,70,(0,12 if not far else 9,-14 if far else zt),(26,20,34),5,'#ffd890',.06,.5,1.9)),eye,at,42+8*g,'festa',L,cen=(0,8*(1-g)+4*g,-22*(1-g)),ext=22+16*g,t=t,v=.36,luz=[(circ(p0+[0,.5,0],2.6+.3*mh),(1,.20,.14),.85*g,34),(circ(p0+[0,.5,0],.7),(1,.62,.5),.75*g,8)])
@unico
def fila_longe(F):
    """o resto da fila, parado, ate sumir na nevoa dourada"""
    L=[]
    for i in range(16): L.append(morador(F[i%10],vive(F[i%10],i*3.1,i,spine=(12,0,0)),'curioso',(1.5*math.sin(i*.55),0,5+i*2.6),180,i,k=i,hand=(('L',(.7,4.9,1.6)),('R',(-.7,4.9,1.6))) if i%2 else None)[0])
    return join(*L)
# ---- 6 e 7. cenas prontas com outra gente dentro
FILA=('curado','bone','mulher','aba','ferreiro','moca')
def ator_fila(s,n,pose,rosto,lugar=(0,0,0),giro=0,t=0,wind=0,fala=True):
    """a fila de "preco", com moradores: cada um mais longe de ser gente"""
    g=n/5;nome=('jovem','bone','mulher','aba','ferreiro','velho')[n];v,f=ritmo(nome,n);b=math.sin(s.t*2.1*v+f);tr=math.sin(s.t*19+n)*.06*g
    p=dict(pose);h=None;ma=None;pu=None;p['spine']=(4+22*g,(0,6,-10,8,-6,10)[n]+2*b,0);p['head']=(p['head'][0]*.7-(0,0,0,0,8,26)[n],(8,-6,-14,10,-16,20)[n]+4*b,(3,-4,6,14,-8,0)[n])
    if n==0: h=(('R',(-1.3,6.3,2.2)),('L',(2.0,5.6+.1*b,1.6)));ma={'R':'segurar','L':'aberta'};pu={'R':((.4,.9,.2),(.6,0,.6))};f_='feliz'
    if n==1: h=(('R',(-.35,6.9+.12*abs(math.sin(s.t*8)),1.75)),('L',(.6,5.2,1.6)));ma={'R':'punho','L':'segurar'};f_='dor'   # tosse
    if n==2: h=(('L',(1.0,6.5+tr,2.3)),('R',(-1.9,4.6,1.0)));ma={'L':'garra','R':'garra'};pu={'L':((.25,1,.1),(-.5,0,-1))};f_='medo'   # olha a propria mao
    if n==3: h=(('L',(1.45,8.2+tr,.9)),('R',(-1.45,8.2-tr,.9)));ma='garra';pu={'L':((-.3,1,-.2),(-1,0,0)),'R':((.3,1,-.2),(1,0,0))};f_='dor'   # a cabeca vai embora
    if n==4: h=(('L',(2.2,6.2+.3*b,1.8)),('R',(-2.2,6.2-.3*b,1.8)));ma='garra';f_='bravo'
    if n==5: h=(('L',(1.7,5.0,2.2)),('R',(-1.7,6.6+.2*b,2.2)));ma='garra';f_='bravo'
    q,I_=morador(nome,p,f_,tuple(np.array(lugar)-[1.1*(n==5),0,0]),(6,4,8,0,-12,34)[n],s.t,k=n,hand=h,maos=ma,pulso=pu,voz=.0 if n<1 else (0,.35,.12,.4,.55,.7)[n]*max(0,math.sin(s.t*(8 if n==1 else 4)+n)),fera=max(0,g-.45)*1.7);q=tint(q,'#8a868e',.50*min(1,g*1.1));L=[q]
    if fala is not None: C,E=q[1],q[2];k=E>0;C[k]=srgb('#ffae1c')
    if n==0: L.append(put(frasco(),I_['g'](palma(I_['W'],'R',.3,.05)[0])-[0,.55,0],0,.62))
    # sombra na parede: maior e mais torta a cada pessoa
    c=.10*math.sin(s.t*1.3+n);pf=dict(p);W=mats(pf,(0,0,0),0);W['maos']={x:dedos('garra') for x in 'LR'}
    for x in(h or ()): reach(W,x[0],W['spine'][0]@np.array(x[1],float)+W['spine'][1])
    co=(q[0]-lugar,q[1],q[2]) if g<.3 else join((q[0]-lugar,q[1],q[2]),pelo(W,min(1,(g-.2)*1.3)))
    co=(co[0]@rot('z',-(3+11*g)*g+3*c).T*[1+.12*g,1+.52*g,1],co[1],co[2]);sh=sombra(put(co,lugar),(lugar[0]-9.0,3.4,24.),(0,0,1),-5.86+.012*n,'#0a0709');L.append(sh);return join(*L)
@unico
def muro_longo():
    m=M();blocos(m,-46,12,0,20,-6,'#6a6266',9,None,(1.8,2.6),(3,5.4));m.quad(np.array([-60,-.2,-6.2]),np.array([30,-.2,-6.2]),np.array([30,30,-6.2]),np.array([-60,30,-6.2]),srgb('#2a2428'),'x');return static(m)
def com_muro(s,q,f):
    k=s.u/s.D;x=1-29.5*sm(k*.98);return join(q,muro_longo()),[(x+3,9.5,10,3.6-1.2*k,2.4-.6*k,1.5-.0*k,13),(x-6,5,8,1.0,.85,.95,10)]
def ator_cacadores(s,n,q,lugar=(0,0,0),giro=0,**k):
    """os que vagam em "vazios" viram moradores de tocha, com sombra de fera no chao"""
    if isinstance(n,int):   # o Donecker, no meio: espada na mao, girando a cabeca
        p=dict(q);b=math.sin(s.t*1.3);p.update(spine=(10,-14+8*b,0),bob=-.4,thighL=(-34,0,8),shinL=(36,0,0),thighR=(18,0,-10),shinR=(24,0,0),footR=(-12,0,0));return posed(p,None,t=s.t,wind=.35,sword=((-.1,4.75,1.5),(-.55,.85,.45)))[:3]
    i=int(n[1:]);r=np.random.default_rng(i+40);r.uniform(size=3);h=r.uniform(0,360);nome=('bone','aba','ferreiro','velho','loiro','jovem')[i%6];S=math.sin(s.t*2.2+i);tc=i%3!=2;x,y,z=lugar;D2=math.hypot(x,z);k2=min(1,8.5/max(D2,1e-3)) if D2>8.5 else 1;x,z=x*k2 if D2<14 else x*.8,z*k2 if D2<14 else z*.8
    v,f=ritmo(nome,i);p=walk(s.t*3.6*v+f,.5,spine=(14,10*S,0),head=(-8,26*math.sin(s.t*.9*v+f),6*S));hh=(('R',(-1.9,6.6+.3*S,1.6)),('L',(1.6,4.8,1.7)))
    vr=rampa(s.u,em(s.nome,'só')-.2,em(s.nome,'virando')+.2);q_,I_=morador(nome,p,'bravo',(x,y,z),h,s.t,k=i,obj=('tocha','R',(-.15,1,.35)) if tc else ('forcado','R',(-.1,1,.1)),hand=hh,maos={'L':('solta','garra',vr)},voz=.4*max(0,math.sin(s.t*4*v+f)),fera=vr);L=[q_]
    if tc: L.append(chama(I_['ponta'],s.t,1,i));s.luzes.append(luzt(I_['ponta'],s.t,.9,i,5.5))
    if i in(3,6) and vr>.01:   # so duas sombras, uma de cada lado dele, para dar para ler
        w=math.sin(s.t*3.1*v+f);co=fera_som(pm(idle(s.t),dict(spine=(-4,0,6*w),head=(-10,58 if x<0 else -58,0),armL=(-14,0,44+8*w),armR=(-14,0,-44+8*w),foreL=(-10,0,74),foreR=(-10,0,-70),thighL=(0,0,12),thighR=(0,0,-12)),vr),vr,s.t)
        g=1 if x>0 else -1;co=(co[0]*[.66,1,1],co[1],co[2]);L.append(sombra(put(co,(x,0,z)),(x+1.1*g,21.5,z-4.5-9.*vr),(0,1,0),.12+.004*i,'#040305'))
    return join(*L)
@unico
def patio():
    r=np.random.default_rng(21);m=M();c=srgb('#7d7880')
    for i in range(-22,22):
        for k in range(-16,16): a=np.array([i*1.25+(.5 if k%2 else 0),.05,k*1.75]);m.quad(a,a+[1.19,0,0],a+[1.19,0,1.68],a+[0,0,1.68],c*r.uniform(.72,1.15),'x',v=.03)
    m.quad(np.array([-28,.02,-28]),np.array([28,.02,-28]),np.array([28,.02,28]),np.array([-28,.02,28]),c*.3,'x');return static(m)
def com_tochas(s,q,f): L=s.luzes[:9];s.luzes=[];return join(q,patio()),list(f)+[(0,10,9,.95,.62,.36,13)]+L
# ---- 8. o frasco
def s_frasco(u,D,t):
    e=em_('frasco');pa_=e('mesmo')-.35;gi=rampa(u,pa_-.35,pa_);v=u-D*.0;ol=rampa(u,pa_+.05,pa_+.55);z=sm(u/D);ang=520*(1-(1-min(1,u/pa_))**1.7)*1.0;w=math.sin(u*5.2)*(1-gi)
    md=MAOS['pinca'].copy();md[:8]=(56+9*w,46-6*w,50-10*w,42+8*w,58+6*w,50,66-6*w,58);md[9:15]=(.24,.02,.44,.46,-.22-.05*w,.36)
    p=idle(t,spine=(6,-10,0),head=(10-4*ol,-16-4*ol,2));h=(-1.1,6.15,3.0);q=posed(p,mixe(expr('ironico'),expr('serio'),rampa(u,pa_-.1,pa_+.2)),t=t,wind=.15,hand=('R',h),maos={'R':md},pulso={'R':((.42,.84,.05),(.80,-.42,-.10))});W=q[3];c,B=palma(W,'R',.52,.24,.04);tl=rot('z',-9+4*w)@rot('x',5*math.sin(u*3.7)*(1-gi));SF=.76;fr=xf(put(frasco(),(0,-.66*SF,0),ang,SF),tl,c)
    X=[q[:3],put(fr,(0,0,0))]
    if ol>.02:   # reflexo no vidro: silhueta do chapeu e dois olhos de fera
        m=M();o=c+tl@np.array([.06,-.02,0]);cam=np.array([-.55,.10,1.]);cam/=np.linalg.norm(cam);x=np.cross([0,1.,0],cam);x/=np.linalg.norm(x);y=np.cross(cam,x);f=lambda a,b,d=.0:o+cam*(.50+d)*SF+(x*a+y*b)*SF;k=.92*ol
        dark=srgb('#4a0509')
        for A in([(-.36,.17),(.36,.17),(.22,.24),(-.22,.24)],[(-.17,.24),(.17,.24),(.12,.38),(-.12,.38)],[(-.20,.17),(.20,.17),(.17,-.20),(-.17,-.20)],[(-.17,-.18),(.17,-.18),(.30,-.44),(-.30,-.44)]): m.quad(*[f(a*k,b*k) for a,b in A],dark,'x',v=0)
        n0=len(m.t);ab=min(1,ol*1.2)*(1-.9*(abs(u-pa_-1.15)<.05))
        for s in(-1,1):
            for a,b,d in(((s*.03,.02),(s*.15,.09),(s*.10,-.02)),): m.tri(f(a[0],a[1]+.0,.02),f(b[0],b[1]*ab,.02),f(d[0],d[1],.02),srgb('#ffc23a'),'x',2.6)
        rf=static(m);rf[2][:n0]=.9;X.append(rf)
    gl=1+.12*math.sin(t*4)+.5*ol;eye=mix((-3.0,6.9,10.2),(-2.7,6.9,8.2),sm(u/(pa_+.5)));at=mix((-.75,6.75,1.8),c+[.22,.40,0],rampa(u,.0,pa_+.4));fd=forno('#4a4048')
    return tela(join(*X,fd,motes(t,30,c,(4,5,4),4,'#ff5a4a',.022,.5,2.0)),eye,at,34-5*z,'macro',[(c[0]+.1,c[1]+.1,c[2]+.75,2.0*gl,.22*gl,.20*gl,1.8),(-4.2,9,7,1.35-.5*ol,.98-.45*ol,.70-.3*ol,7),(4,6,-2,.35,.40,.70,6)],t=t,v=.52,cen=(0,6,2),ext=10)
# ---- 9. a janela acesa
@unico
def _figuras(): return {n:put(morador(n,idle(1.,armL=(-10,0,9),armR=(-10,0,-9)),'sereno',(0,0,0),0,0,s=.148 if n!='menina' else .165,maos='solta')[0],(0,0,0)) for n in('pai','mae','menina')}
@unico
def _caixa():
    m=M();w=srgb('#5a3424');o=srgb('#c08a3a');box(m,(0,.72,0),(3.2,1.3,2.4),'x',w)
    for y in(.12,1.36): box(m,(0,y,0),(3.36,.16,2.56),'x',o)
    for x in(-1,1):
        for z in(-1,1): box(m,(x*1.58,.72,z*1.18),(.16,1.3,.16),'x',o*.9)
    for i in range(5): a=2*math.pi*i/5;m.tri(np.array([0,.74,1.23]),np.array([.34*math.sin(a),.74+.34*math.cos(a),1.22]),np.array([.13*math.sin(a+.63),.74+.13*math.cos(a+.63),1.22]),o*1.2,'x');m.tri(np.array([0,.74,1.23]),np.array([.34*math.sin(a),.74+.34*math.cos(a),1.22]),np.array([.13*math.sin(a-.63),.74+.13*math.cos(a-.63),1.22]),o*.9,'x')
    b=static(m);m=M();box(m,(0,.12,1.2),(3.2,.24,2.4),'x',w);box(m,(0,.02,1.2),(3.36,.10,2.56),'x',o);box(m,(0,-.05,1.2),(2.7,.06,1.9),'x',srgb('#7a2430'));t=static(m)
    m=M();lathe(m,[(0,1.02),(.12,1.02),(.14,.94)],'x',o*1.1,(0,1.42,0),seg=16);d=static(m)
    m=M();lathe(m,[(0,.10),(.55,.10)],'x',o,(1.6,.78,0),rot('z',-90),seg=6);c0=static(m);m=M();box(m,(2.14,.78+.36,0),(.12,.86,.16),'x',o);lathe(m,[(0,.13),(.42,.15)],'x',srgb('#e8d6b0'),(2.16,.78+.74,0),rot('z',-90),seg=7);c1=static(m);return b,t,d,c0,c1
def caixinha(giro=0,man=0,tampa=1.,fig=('pai','mae','menina'),brilho_=0):
    """caixinha de musica (3.2 de largura): giro do disco e da manivela em graus, tampa 0..1 aberta, bonecos em cima. fig pode ser {nome: (angulo, raio, tom 0..1 apagado, virado[, quanto desceu])}"""
    b,t,d,c0,c1=_caixa();L=[b,c0,put(d,(0,0,0),giro)];R=rot('x',-104*tampa);L.append(((t[0]-[0,0,0])@R.T+[0,1.44,-1.2],t[1],t[2]));pv=np.array([0,.78,0]);L.append(((c1[0]-pv)@rot('x',man).T+pv,c1[1],c1[2]))
    if not isinstance(fig,dict): fig={n:((0,120,240)[i],.56,0,0) for i,n in enumerate(fig)}
    for n,(a,ra,ap,vi,*de) in fig.items(): a=math.radians(a+giro);q=put(_figuras()[n],(ra*math.sin(a),1.55-(de[0] if de else 0),ra*math.cos(a)),math.degrees(a)+vi);L.append(tint(q,'#3a3640',ap) if ap else q)
    q=join(*L);return (q[0],q[1]*(1+brilho_),q[2])
def manivela(man,s,o,R):
    """onde fica a ponta da manivela no mundo, para os dedos"""
    pv=np.array([0,.78,0]);return R@((rot('x',man)@(np.array([2.36,1.52,0])-pv)+pv)*s)+np.array(o)
@unico
def broche_():
    m,l=M(),M();o=srgb('#c9963c');lathe(m,[(-.05,.40),(.06,.44),(.12,.34)],'x',o,(0,0,0),rot('x',90),seg=12)
    for i in range(8): a=2*math.pi*i/8;spike(m,(.38*math.cos(a),.38*math.sin(a),.02),(.62*math.cos(a),.62*math.sin(a),.0),.12,'x',o,4,.5)
    lathe(l,[(.05,.30),(.18,.24),(.26,.06)],'x',srgb('#d8121c'),(0,0,0),rot('x',90),seg=8);q=static(l);q[2][:]=1.7;return join(static(m),q)
def broche(o,s=1.,R=I,k=1.): q=broche_();return put((q[0],q[1],np.where(q[2]>0,q[2]*k,0)),o,s=s,R=R)
def peito(p,lugar,giro): return tuple(rot('y',giro).T@(np.array(p,float)-np.array(lugar,float)))
def menina_vidro(t,u=0,o=(-.5,1.15,-1.7),giro=8,pose=None,face='triste',esc=.10,hand=None,maos=None,pulso=None,voz=0,s=1.12):
    """a menina atras do vidro: silhueta escura contra a sala acesa; o que passa pela grade ganha cor"""
    q,I_=morador('menina',pose,face,o,giro,t,s=s,hand=hand,maos=maos,pulso=pulso,voz=voz);z=q[0].mean(1)[:,2:3];k=np.clip((z+.15)/.35,0,1);C=q[1]*(esc+(1-esc)*k)+np.array([.010,.004,.002])*(1-k);E=np.where(k[:,0]<.5,.9,0);return (q[0],C,E),I_
def s_janela(u,D,t):
    e=em_('janela');ba=e('do')-.62;me=e('menina')-.55;pa=e('pais')-.1;en=e('entrega')-.15;cx=e('caixinha')+.1;ch=sm(u/(ba-.1));DP=np.array([3.55+6.2*(1-ch),0,2.7+.9*(1-ch)]);gy=-104;w=1-rampa(u,ba-.35,ba);ab=rampa(u,pa,pa+.6)
    kn=sum(max(0,1-abs(u-ba-.10-.20*i)/.075) for i in range(3));bt=rampa(u,ba-.25,ba)*(1-rampa(u,ba+.7,ba+1.0));re=rampa(u,en-.35,en+.25);pg=rampa(u,cx,cx+.35)
    p=pm(idle(t,spine=(5*ab,0,0),head=(-2+6*ab,30*(1-w),0)),walk(u*6.4,.8),w)
    X=[paredes_janela(0,1)];cxp=mix((.75,5.1,-.7),(1.15,5.05,1.55),rampa(u,en,cx))
    if pg>0: cxp=mix(cxp,(1.75,4.75,2.0),pg)
    H_,M_,P_=[],{},{}
    if bt>0 and re<=0: H_.append(('R',tuple(mix((-1.75,4.1,.4),peito((1.55,6.5,.55+.42*(1-kn)),DP,gy),bt))));M_['R']='bater'
    if re>0: H_=[('R',tuple(mix((-1.75,4.1,.4),peito(cxp+[.30,-.42,-.42],DP,gy),re))),('L',tuple(mix((1.75,4.1,.4),peito(cxp+[.30,-.42,.55],DP,gy),re)))];M_={'R':('solta','aberta',re*(1-pg*.6)),'L':('solta','aberta',re*(1-pg*.6))};P_={'R':((-.2,.25,1),(.35,1,-.1),re),'L':((.2,.25,1),(-.35,1,-.1),re)}
    q=posed(p,mixe(mixe(expr('curioso'),expr('surpreso'),rampa(u,me+.2,me+.5)*(1-rampa(u,pa,pa+.4))),expr('triste'),.65*ab*(1-re)),tuple(DP),gy,t=t,wind=.22,hand=H_ or None,maos=M_ or None,pulso=P_ or None);X.append(q[:3])
    su=rampa(u,me,me+.55)
    if su>.01:
        po=vive('menina',t,0,head=(-4+10*max(0,ab-pg),20,6*math.sin(t*1.1)),spine=(4+8*re,0,0));o=np.array([-.55+.35*re,1.35-3.4*(1-su),-1.75+.35*re]);S=1.12*.62;loc=lambda P:tuple((rot('y',14).T@(np.array(P)-o))/S);hh=[('R',tuple(mix((-1.75,4.1,.4),(-1.3,6.6,2.35),rampa(u,me+.45,me+.9))))];mm={'R':'aberta','L':'segurar'};pp={'R':((0,1,.05),(0,0,1))}
        if re>0: hh.append(('L',tuple(mix((1.75,4.1,.4),loc(cxp+[-.35,.05,-.35]),re*(1-pg)))))
        g,_=menina_vidro(t,u,tuple(o),14,po,mixe(expr('curioso'),expr('triste'),ab),hand=hh,maos=mm,pulso=pp);X.append(g)
    if re>0: Rm=rot('y',20)@rot('x',4*math.sin(t*2));X.append(put(caixinha(20,30,.0 if u<cx+.2 else rampa(u,cx+.2,cx+.55),brilho_=.15),cxp-Rm@np.array([0,.28,0]),R=Rm,s=.40))
    z1=rampa(u,.0,ba+.2);z2=rampa(u,en-.55,cx);eye=mix(mix((-5.0,7.4,31),(-6.4,7.0,17.5),z1),(-3.6,6.8,12.4),z2);at=mix(mix((1.0,7.6,0),(1.8,6.7,.8),z1),(2.05,6.1,1.0),z2);eye=eye+np.array([.8*sm((u-ba)/3),0,-1.6*sm((u-ba)/3.5)])*(1-z2)
    return tela(join(*X,motes(t,46,(0,7,6),(16,13,12),5,'#ffcf90',.045,.25,1.4)),eye,at,42,'noite',[(0,7.2,2.4,2.5,1.45,.60,6.5),(DP[0]-1.5,8.5,8,.42,.46,.72,9),(cxp[0],cxp[1]+.8,cxp[2]+.6,1.0*re,.65*re,.25*re,2.5)],luz=[([(-2.6,.05,.2),(2.6,.05,.2),(5.0,.05,9),(-5.0,.05,9)],(1,.66,.30),.10,26)],cen=(1,5,2),ext=16,t=t,v=.5)
# ---- 10. dentro da caixinha
@unico
def mesa():
    m=M();c=srgb('#4a2f24')
    for i in range(-9,9): box(m,(i*1.6,-.25,0),(1.54,.5,16),'x',c*don.rng.uniform(.75,1.15))
    box(m,(0,-.9,8.1),(29,1.0,.4),'x',c*.8);return static(m)
def vela(o,t,s=1.,k=1.):
    m=M();lathe(m,[(0,.9),(.18,.95),(.26,.5)],'x',srgb('#8a6a34'),o,seg=9);lathe(m,[(.2,.36),(2.0,.34)],'x',srgb('#d9c9a6'),o,seg=8);p=np.array(o)+[0,2.1,0];return join(static(m),fogo(p+np.random.default_rng(1).normal(0,.03,(7,3)),t,.30*k,.95,1.5,1) if k>.05 else None)
def s_caixinha(u,D,t):
    e=em_('caixinha');es=e('esquece')-.25;to=e('tocam')-.15;le=e('lembra')-.15;na=e('naquela')-.3;sa=e('saiu')-.2;eq=e('esqueceu')-.15
    ap=rampa(u,es,es+.7)*(1-rampa(u,le-.25,le+.35))+rampa(u,na,na+.5);mu=rampa(u,to,to+.3)*(1-rampa(u,na-.1,na+.5));g0=1-rampa(u,na-.2,na+.7);giro=38*min(u,na)+18*sm((u-na+.2)/.9)*(u>na-.2)*.5
    giro=-34+30*u if u<na-.2 else -34+30*(na-.2)+15*(1-math.exp(-2*(u-na+.2)));gp=giro if u<es else -34+30*es+10*(1-math.exp(-3*(u-es)))   # o pai para de girar com as outras duas
    vp=rampa(u,le-.25,le+.45);gpai=gp*(1-vp)+(giro+360*0)*vp;so=rampa(u,sa,eq+.1);fo=rampa(u,na,na+.7)
    fig={'pai':(gpai-giro,.60,ap,150*rampa(u,es,es+.8)*(1-vp),1.75*fo),'mae':(125,.60+1.25*so,.0+.5*so,-60*so),'menina':(236,.60,.25*so,0)}
    if fo>.98: fig.pop('pai')
    if so>.98: fig.pop('mae')
    S=3.1;X=[put(caixinha(giro,40+260*max(0,min(u,na)-to)*(u>to),1.,fig),(0,0,0),-14,S),mesa()]
    if 0<fo<=.98: pass
    vk=1-rampa(u,eq+.2,eq+.5);X.append(vela((-7.4,0,-3.0),t,1.,vk))
    if mu>.02:
        n=26;i=np.arange(n);ph=((t*.30+i/n)%1);an=i*2.4+t*1.1;P=np.stack([(1.6+2.6*ph)*np.cos(an)*1.0,4.6+7.5*ph,(1.6+2.6*ph)*np.sin(an)],1);sz=.15*np.sin(np.pi*ph)*mu;T=np.stack([P+np.array([math.cos(a),math.sin(a),0])*sz[:,None] for a in(0,2.1,4.2)],1);X.append((T,np.tile(srgb('#ffcf6a'),(n,1)),np.full(n,2.8)))
    # o fundo: um comodo escuro, e a porta por onde ela sai
    m=M();blocos(m,-26,26,-6,30,-17,'#4a3c40',6);box(m,(9.0,6,-16.6),(7.4,22,.5),'x',srgb('#2c2026'));X.append(static(m));po=so;X.append(lum(slab((9.0,6,-16.2),(.35+4.6*po*(1-rampa(u,eq,eq+.35)*.96),19,.1),'#7f97c8'),1.0))
    fr=1-ap*.55;k1=rampa(u,es-.2,es+.7);k2=rampa(u,to-.2,le);k3=rampa(u,na-.1,sa+.6);k4=rampa(u,sa+.5,D-.1);z=sm(u/es)
    eye=mix((-2.6+1.4*z,9.6,14.5-1.6*z),(-3.6,8.8,11.8),k1);at=mix((.1,7.4,0),(-.6,7.5,.6),k1);eye=mix(eye,(2.6,10.2,15.5),k2);at=mix(at,(.2,7.6,0),k2);eye=mix(eye,(-1.8,9.6,17.5),k3);at=mix(at,(.9,6.8,0),k3);eye=mix(eye,(-3.4,11.5,28),k4);at=mix(at,(.6,6.6,-2),k4)
    w=.35+.65*mu+.35*(1-k1)*(u<to);fr2=rampa(u,na-.1,na+.6);fl=1+.10*math.sin(t*11)+.06*math.sin(t*23)
    return tela(join(*X,motes(t,40,(0,8,2),(18,14,14),5,'#ffce88',.05,.3,1.4)),eye,at,40,'macro',[(-6.4,6.0,3.0,2.6*vk*fl*(1-.45*k1*(1-k2)),1.35*vk*fl,.5*vk*fl,9),(1.5,9.5,7,2.3*w*(1-fr2),1.6*w*(1-fr2),.8*w*(1-fr2),8),(5,12,8,.40+.45*fr2,.46+.60*fr2,.72+.95*fr2,11)],t=t,v=.52,cen=(0,5,0),ext=16)
# ---- 11 a 13. o cemiterio
def tumba(m,x,z,g,tp,h,r):
    c=srgb('#6a6d78')*r.uniform(.75,1.1);R=eul(r.uniform(-7,7),g,r.uniform(-8,8));o=np.array([x,0,z]);f=lambda p:o+R@np.array(p,float);box(m,f((0,.2,0)),(2.6,.5,1.3),'x',c*.8,R)
    if tp==0:
        box(m,f((0,h*.4+.3,0)),(2.0,h*.8,.5),'x',c,R)
        for k in range(5): a=math.radians(-72+36*k);box(m,f((.62*math.sin(a),h*.8+.3+.55*math.cos(a)-.2,0)),(.72,.62,.5),'x',c,R@rot('z',-math.degrees(a)))
    elif tp==1: box(m,f((0,h*.55,0)),(.55,h*1.1,.5),'x',c,R);box(m,f((0,h*.78,0)),(1.9,.5,.5),'x',c*1.05,R)
    elif tp==2: box(m,f((0,h*.5+.3,0)),(1.2,h,1.2),'x',c,R,(.62,.62));lathe(m,[(0,.55),(.9,.02)],'x',c*1.1,f((0,h+.3,0)),R,seg=4)
    else: box(m,f((0,h*.35,0)),(2.2,h*.7,.45),'x',c,R@rot('z',9),(.9,1))
@unico
def cemiterio():
    """cemiterio com caminho livre em x=0, muro de capela em z=-12 e arvores secas"""
    r=np.random.default_rng(15);m=ground('#4c5058',80,44,17,.30,8)
    for i in range(46):
        x,z=r.uniform(-26,26),r.uniform(-34,24)
        if abs(x)<4.2 or (abs(x)<11 and -20<z<-9.5) or (x>-1 and z>12): continue
        tumba(m,x,z,r.uniform(-14,14),int(r.integers(4)),r.uniform(2.2,4.4),r)
    for x,z,g,tp,h in((-5.2,1.5,12,0,4.0),(5.4,-2.5,-10,1,4.6),(-5.6,-6.5,8,2,5.2),(6.2,4.5,-16,0,3.4),(-6.4,8.5,18,3,3.6),(8.4,-8.4,-6,2,4.0)): tumba(m,x,z,g,tp,h,r)
    for x,z,h in((-12,-6,17),(13,-4,15),(-19,8,19),(-9,-26,20),(20,-20,21)):
        c=srgb('#2c2a33');a=np.array([x,-.3,z]);b=a+[r.uniform(-1.5,1.5),h*.55,r.uniform(-1,1)];spike(m,a,b+[0,h*.45,0],.8,'x',c,6,1)
        for k in range(8): y=.32+.07*k;q=a*(1-y)+(b+[0,h*.3,0])*y;an=r.uniform(0,6.28);l=h*r.uniform(.20,.36);t_=q+[l*math.cos(an),l*.75,l*math.sin(an)];spike(m,q,t_,.30,'x',c,4,1);mm=q*.45+t_*.55;spike(m,mm,mm+[l*.5*math.cos(an+1.1),l*.42,l*.5*math.sin(an+1.1)],.16,'x',c,4,1)
    blocos(m,-9,9,-.2,17,-12,'#5f606c',8,None,(1.7,2.4),(2.4,4.4));box(m,(0,8,-13.4),(18,17,2.4),'x',srgb('#33333d'))
    for s in(-1,1):
        box(m,(s*8.6,8.5,-11.6),(1.5,17.5,1.2),'x',srgb('#6b6c79'));m.quad(np.array([s*10.2,16.6,-11.2]),np.array([0,23,-11.2]),np.array([0,23,-15]),np.array([s*10.2,16.6,-15]),srgb('#34343f'),'x')
    m.tri(np.array([-9,16.8,-11.9]),np.array([9,16.8,-11.9]),np.array([0,22.6,-11.9]),srgb('#5a5b66'),'x')
    for i in range(20):
        x=-30+3.1*i
        if abs(x)<11: continue
        for k in range(3): spike(m,(x+k,0,-24),(x+k,5.2,-24),.13,'x',srgb('#1f1e26'),4,1)
        box(m,(x+1,3.6,-24),(3.1,.16,.16),'x',srgb('#1f1e26'))
    return static(m)
def pai_(t,pose,lugar,giro,**k): return morador('pai',pose,k.pop('face','serio'),lugar,giro,t,**k)
def nevoa_(t,o,n=16,seed=3,c='#8a93a8'): return None
LUA=moon((-26,42,-120),13,1.9)
def s_cemiterio(u,D,t):
    e=em_('cemiterio');ma=e('machado')-.25;ja=e('já')-.12;ar=math.sin(t*3.4);X=[cemiterio(),LUA]
    if u<ma:   # por cima do ombro do Donecker
        z=sm(u/ma);q=DN(walk(u*4.6,.55*(1-rampa(u,ma-.9,ma-.3)),head=(2,0,0)),'determinado',(1.9,0,14.0-3.6*z),176,t=t,wind=.35);X.append(q);p=idle(t,spine=(20+5*ar,0,3),head=(18,0,0),bob=-.2+.10*ar);a,_=pai_(t,p,(-.4,0,-5.5),184,obj=('machado','R',(-.12,-1,.25),.6),hand=(('R',(-1.9,4.3+.15*ar,.6)),('L',(1.8,4.2,.6))));X.append(a);eye,at,fv=(-1.6-.8*z,7.4-1.2*z,24.5-7*z),(-.2,6.6,-4),40;L=[(5,9,18,.55,.58,.80,9),(-3,6,-1,.35,.42,.62,7)]
    elif u<ja:   # as costas: ombros subindo e descendo, o machado raspa no chao
        v=u-ma;z=sm(v/(ja-ma));p=idle(t,spine=(24+7*ar,6,4),head=(20,0,-4),bob=-.25+.14*ar);a,I_=pai_(t,p,(0,0,-4.5),172,obj=('machado','R',(-.05,-1,.35),.7),hand=(('R',(-2.0,4.2+.2*ar,.8)),('L',(1.9,4.3-.1*ar,.7))),maos={'L':'garra'});X.append(a);X.append(burst(np.array(I_['ponta']),v-.1,26,'#ffb060',3,5,.07,.5));eye,at,fv=(4.4-1.2*z,3.4,9.4-.8*z),(.1,5.5,-4.5),46;L=[(-5,9,-9,.95,1.1,1.6,8),(5,6,4,.42,.40,.50,7)]
    else:   # ele vira o rosto: so os olhos acima da gola
        v=u-ja;d=D-ja;g=rampa(v,.15,1.15);z=sm(v/d);p=idle(t,spine=(14+4*ar,-16*g,0),head=(4-6*g,-2-58*g,3),bob=-.2+.10*ar);a,I_=pai_(t,p,(0,0,-4.5),158-46*g,face=mixe(expr('vazio'),expr('bravo'),rampa(v,.9,1.5)),obj=('machado','R',(-.25,1,.35)),hand=(('R',(-1.9,4.9,1.4)),),fera=.0+1.0*rampa(v,1.0,1.7));X.append(a);h=I_['g'](I_['W']['head'][0]@np.array([0,8.2,.6])+I_['W']['head'][1]);eye=np.array([7.4-1.7*z,9.3,8.6-2.6*z]);at=mix((0,8.4,-4.5),h-[0,.9,0],.8);fv=36;L=[(5.5,12,2.5,1.0,1.12,1.45,7),(-4,8,-8,.7,.85,1.3,7)]
    return tela(join(*X,motes(t,60,(0,5,2),(26,9,26),5,'#aab4cc',.05,.15,.8)),eye,at,fv,'tumba',L,t=t,cen=(0,5,-2),ext=22,v=.5)
def s_lembrou(u,D,t):
    e=em_('lembrou');pa=e('parou')-.25;lv=e('levou')-.05;lb=e('lembrou')-.45;de=e('depois')-.12;fe=e('fera')-.1;mu=rampa(u,.15,.7)*(1-rampa(u,de-.05,de+.35));fr=1-mu;ar=math.sin(t*3.6);X=[cemiterio(),LUA]
    if u<pa:   # os dedos na manivela, e la atras ele vem com o machado
        man=430*u;DP=(-.05,.75,6.75);gy=180;S=.36;oc=np.array([-.02,7.05+.05*math.sin(t*2),4.85]);Rc=rot('x',9)@rot('y',10);mp_=manivela(man,S,oc,Rc);loc=lambda P:peito(P,DP,gy)
        q=posed(idle(t),'determinado',DP,gy,t=t,wind=.0,hand=(('L',loc(oc+[-.72,.02,.30])),('R',loc(mp_+[.20,.02,.28]))),maos={'L':'segurar','R':'pinca'},pulso={'L':((.35,.10,-.9),(.95,.25,.2)),'R':((-.45,-.05,-.85),(-.75,-.55,.3))},fala=False,sem=tuple(k for k in don.J if k[:4] not in('foreL'[:4],'hand'))+('cape',));X+=[q[:3],put(caixinha(man*.35,man,1.5,brilho_=.1),oc,R=Rc,s=S)]
        c=rampa(u,.0,pa);p=walk(u*7.0,.9,spine=(16,0,0),head=(-14,0,0));a,_=pai_(t,p,(-.2,0,-9.5+7.6*c),0,face='bravo',fera=1-.6*rampa(u,pa-.4,pa),obj=('machado','R',(-.1,1,-.45)),hand=(('R',(-1.9,8.0+.2*ar,.6)),),maos={'L':'garra'});X.append(a)
        sw=.10*math.sin(t*2.6);eye,at,fv=np.array([.12+sw,8.75,9.3]),(.05+sw*.5,7.05,0),60;L=[(oc[0]-.2,oc[1]+1.3,oc[2]+.9,1.9*mu,1.2*mu,.45*mu,3.2),(-4,9,3,.7+1.1*mu,.8+.35*mu,1.15-.6*mu,8),(4,9,12,.5,.5,.6,7)]
    else:
        v=u-pa;le=rampa(u,lv,lv+.5)*(1-rampa(u,de+.02,de+.4));ca=v-.18;lm=rampa(u,lb,lb+.45)*(1-rampa(u,de-.02,de+.25));f_=rampa(u,de+.05,fe+.35);tr=.05*math.sin(t*29)*(f_*(1-rampa(u,fe,fe+.2)))
        p=idle(t,spine=(13*le+22*f_*(1-rampa(u,fe,fe+.35))-6*rampa(u,fe,fe+.35),0,0),head=(1*le-5*lm+6*f_*(1-rampa(u,fe,fe+.3))-16*rampa(u,fe,fe+.3),0,8*math.sin(t*1.7)*le),bob=-.9*le*(1-lm*.5)-.6*f_,thighL=(-30*le-20*f_,0,6),shinL=(38*le+30*f_,0,0),thighR=(-20*le+14*f_,0,-6),shinR=(34*le+20*f_,0,0))
        hh=mix((1.75,4.3,.5),(1.12,8.15+tr,1.05),le);h2=mix(hh,(2.55,6.6+tr,1.7),f_);H_=(('L',tuple(h2)),('R',tuple(h2*[-1,1,1]+[0,.1,0])));a,I_=pai_(t,p,(0,0,-4.2),0,face=mixe(mixe(expr('surpreso'),expr('triste'),rampa(u,lv,lb)),expr('bravo'),f_),fera=max(0,.4*(1-rampa(v,0,.5)),f_),hand=H_,maos=('aberta' if f_<.05 else ('aberta','garra',f_)),pulso={'L':((-.30,1,-.05),(-1,0,-.2),le*(1-f_)),'R':((.30,1,-.05),(1,0,-.2),le*(1-f_))} if f_<.5 else {'L':((.3,.8,.5),(-.2,-.2,1),f_),'R':((-.3,.8,.5),(.2,-.2,1),f_)},voz=.9*rampa(u,fe,fe+.2));X.append(a)
        y=max(.35,5.2-14*max(0,ca)**2);X.append(put(machado()[0],(-2.6-.5*min(1,max(0,ca)*2),y,-2.6),R=rot('y',20)@rot('z',-12-74*min(1,max(0,ca)/.6)),s=1.2))
        # a sombra na parede da capela: ele de maos dadas com a filha; depois, a fera
        L0=np.array([-3.4,2.6,16.])
        if lm>.02 or f_<.05:
            po=idle(t,armL=(-6,0,26*lm),foreL=(-8,0,0),head=(0,20*lm,0));b,_=morador('pai',po,'sereno',(0,0,-4.2),0,t);s1=sombra(incha(b,1.02,(0,0,-4.2)),L0,(0,0,1),-11.80,'#120b0c');X.append(s1)
            if lm>.02: c_,_=morador('menina',idle(t,armR=(-6,0,-52),head=(-14,-26,0)),'feliz',(3.3,0,-4.2),0,t,s=1.15);s2=sombra(c_,L0,(0,0,1),-11.78,'#120b0c');s2=(s2[0]-[0,9*(1-lm),0],s2[1],s2[2]);n_=s2[0][...,1].min(1)>-.3;X.append(tuple(q[n_] for q in s2))
        if f_>=.05: pf=dict(p,head=(-20,-58,0),armL=(-14,0,60),armR=(-14,0,-62),foreL=(-10,0,50),foreR=(-10,0,-46));b=fera_som(pf,f_,t);X.append(sombra(put(incha(b,1.15+.5*f_),(0,0,-4.2)),L0,(0,0,1),-11.8,'#070406'))
        z=sm(v/(de-pa));g=rampa(u,fe-.15,fe+.25);eye=mix(mix((2.6,7.6,13.5),(.6,8.0,13.0),z),(0,6.4,8.6),g);at=mix(mix((-.2,7.6,-4),(1.9,7.4,-6),rampa(u,lb-.3,lb+.4)*(1-rampa(u,de,de+.3))),(0,9.6,-4.2),g);fv=44;L=[(1.5,6.4,5.5,3.1*mu+.35,1.75*mu+.45,.62*mu+.85,10),(-6,9,-7,.5+.5*f_,.55+.3*f_,.9,8),(0,3,3,1.6*g,.35*g,.15*g,6)]
    sk=.22*max(0,1-abs(u-fe-.12)/.35)+.10*max(0,1-abs(u-pa-.55)/.12);k=mu
    return tela(join(*X,motes(t,60,(0,6,0),(18,12,20),5,'#ffd08a' if mu>.4 else '#aab4cc',.055,.5,1.0+1.4*mu)),eye,at,fv,clima('tumba','macro',.35*mu),L,t=t,cen=(0,5,-3),ext=20,v=.5,shake=sk)
IN=.42   # inclinacao do telhado
TY=lambda x:11.0+(x-3)*IN
@unico
def telhado():
    m=M();c=srgb('#4b4f60');an=math.degrees(math.atan(IN));R=rot('z',an)
    for i in range(13):
        for k in range(-13,13): x=3+i*.92;box(m,(x,TY(x)-.10,k*1.32+(.66 if i%2 else 0)),(1.16,.24,1.26),'x',c*don.rng.uniform(.72,1.18),R@rot('z',-5))
    m.quad(np.array([3,10.7,-17]),np.array([15,TY(15)-.4,-17]),np.array([15,TY(15)-.4,17]),np.array([3,10.7,17]),c*.4,'x');box(m,(2.7,10.6,0),(.5,.6,34),'x',c*.7);box(m,(9,4,0),(11.4,13,33.4),'x',srgb('#4c4a55'))
    box(m,(12.6,TY(12.6)+1.5,-7),(2.0,5,2.0),'x',srgb('#57525c'));box(m,(12.6,TY(12.6)+4.1,-7),(2.5,.4,2.5),'x',srgb('#6b6670'));return static(m)
def s_broche(u,D,t):
    e=em_('broche');te=e('telhado')-.45;br=e('broche')-.3;pg=e('menina')-.1;jo=e('jogo')-.15;ma=e('mas')-.05;P0=np.array([6.3,TY(6.3)+.35,5.2]);pi=.75+.25*math.sin(t*5);X=[cemiterio(),telhado(),LUA]
    if u<te:   # do alto do telhado, ele pequeno entre as lapides
        z=sm(u/te);lo=rampa(u,te-1.0,te-.4);q=DN(idle(t,spine=(8*(1-lo)-4*lo,0,0),head=(20*(1-lo)-26*lo,10*lo,0)),mixe(expr('triste'),expr('curioso'),lo),(-9.0,0,-6.0),52,t=t,wind=.3);X+=[q,put(machado()[0],(-6.4,.4,-3.6),R=rot('y',50)@rot('z',86),s=1.2)];X.append(broche(P0+[0,.15,0],.9,rot('y',40)@rot('x',-50),.9+.9*pi));eye,at,fv=(11.8-.6*z,18.2-.6*z,12.8-.4*z),(-.1,9.7,-.9),46;L=[(P0[0],P0[1]+.8,P0[2]+.3,1.7*pi,.18*pi,.16*pi,2.0),(-5,10,3,.55,.62,.95,9),(10,20,14,.25,.28,.42,9)]
    else:
        v=u-te;kn=rampa(v,.0,.55);al=rampa(u,br-.1,br+.35);eg=rampa(u,pg-.35,pg+.45);ol=rampa(u,ma-.05,ma+.2);DP=np.array([7.8+1.6*(1-kn)*0,TY(7.8)-.35,3.4]);gy=-38;sb=1-rampa(v,-.2,.5)
        p=dict(idle(t),bob=-2.15,spine=(24-12*eg,-14*(1-eg),0),head=(18-16*eg-2*ol,-8*(1-eg)-4*ol,0),thighL=(-80,0,6),shinL=(92,0,0),thighR=(-12,0,-4),shinR=(98,0,0),footR=(20,0,0));bp=P0+[.0,.12,.0];hp=mix(peito(bp,DP,gy)+np.array([.10,.38,-.42]),(-1.35,6.45,2.25),eg);hp=mix(np.array([-1.6,5.2,1.4]),hp,al)
        q=posed(p,mixe(mixe(expr('curioso'),expr('triste'),rampa(u,br+.3,pg)),expr('serio'),ol*.7),tuple(DP),gy,t=t,wind=.35,hand=(('R',tuple(hp)),('L',(1.3,4.3,2.1))),maos={'R':('aberta','pinca',rampa(u,br+.25,br+.5)),'L':'solta'},pulso={'R':(tuple(mix((.15,-.75,.65),(.55,.85,.1),eg)),tuple(mix((.55,-.4,-.6),(.85,-.5,.12),eg)),al)});W=q[3];c,B=palma(W,'R',.40,.27,.12);fx=rampa(u,br+.35,br+.5);X.append(q[:3]);cd=rot('y',gy)
        fc=np.array([math.sin(math.radians(gy+4)),.10,math.cos(math.radians(gy+4))]);bo=mix(bp,c+cd@np.array([.05,.42,.10]),fx) if fx<1 else c+cd@np.array([.05,.42,.10]);X.append(broche(bo,.62+.14*eg,rot('y',gy+6*math.sin(t*1.4))@rot('x',-52*(1-eg)),1.+.7*pi))
        cl=rampa(u,jo-.4,jo+.7);d=cd@np.array([-.75,.0,1.]);d/=np.linalg.norm(d);he=DP+cd@np.array([0,6.0,.8]);e1=DP+cd@np.array([-7.0,3.6,12.0]);a1=DP+cd@np.array([-.3,2.2,1.2]);e2=DP+cd@np.array([-2.6,5.6,11.0-1.3*sm((u-jo)/(D-jo))]);a2=DP+cd@np.array([-.35,5.0,.8]);g=rampa(u,br+.45,pg+.5);eye=mix(e1,e2,g);at=mix(a1,a2,g);fv=50-14*g;L=[(bo[0]+.5*d[0],bo[1]+.35,bo[2]+.5*d[2],1.2*pi,.14*pi,.12*pi,1.8),(*(DP+cd@np.array([5,9,7])),.95,1.02,1.4,9),(*(DP+cd@np.array([-6,7,4])),.75,.55,.45,8)]
    return tela(join(*X,motes(t,50,(2,12,4),(26,20,26),5,'#aab4cc',.05,.2,.8)),eye,at,fv,'tumba',L,t=t,cen=(2,7,0),ext=22,v=.5)
# ---- 14. o que voce fala?
def s_mentira(u,D,t):
    e=em_('mentira');ai=e('aí')-.22;v=u-ai;X=[]
    if v<0:   # de costas: o broche escondido, a mao dela no vidro
        z=sm(u/ai);DP=(1.75,0,4.4);gy=190;ap=rampa(u,ai-1.3,ai-.8)+.25*math.sin(t*9)*rampa(u,ai-1.0,ai-.6);mh=rampa(u,.3,.8);X.append(paredes_janela(0,1));p=idle(t,spine=(0,0,0),head=(-2,8+6*math.sin(t*1.1),0))
        q=posed(p,'triste',DP,gy,t=t,wind=.10,back=-.35,hand=(('L',(1.95,4.35,-2.15)),),maos={'L':('segurar','punho',min(1,max(0,ap)))},pulso={'L':((-.55,.45,-.6),(.25,.25,-1))},sem=('sword',));X.append(q[:3]);c,B=palma(q[3],'L',.42,.14,.0);pk=.8+.2*math.sin(t*4);X.append(broche(c,.66,rot('y',6)@rot('z',14),1.3*pk))
        g,_=menina_vidro(t,u,(-1.45,1.35,-1.55),14,vive('menina',t,0,head=(-12,16,8*math.sin(t*.9)),spine=(5,0,0)),'curioso',hand=(('R',tuple(mix((-1.75,4.1,.4),(-1.2,6.9,2.05),mh))),('L',tuple(mix((1.75,4.1,.4),(1.35,6.3+.1*math.sin(t*2),2.1),rampa(u,1.0,1.5))))),maos='aberta',pulso={'R':((-.12,1,0),(0,0,1)),'L':((.12,1,0),(0,0,1))},voz=.4*max(0,math.sin(t*8))*(u>1.4));X.append(g)
        eye=mix((-3.6,6.8,18.5),(-3.0,6.2,15.6),z);at=mix((.35,6.7,1),(.15,6.0,1),z);L=[(0,7.2,2.4,2.5,1.45,.60,6.5),(c[0]-.5,c[1]+.3,c[2]+1.1,1.5*pk,.20*pk,.18*pk,1.8),(-5,8,13,.50,.54,.80,9)];im=tela(join(*X,motes(t,40,(0,7,6),(14,13,12),5,'#ffcf90',.045,.25,1.4)),eye,at,40,'noite',L,cen=(1,5,2),ext=16,t=t,v=.5)
    else:   # os olhos dele, do lado de dentro da grade
        VOZ['pisca']=0;d=D-ai;z=sm(v/d);vo=e('você',1)-.05;l=rampa(v,.10,.22)-2*rampa(v,.42,.55)+rampa(u,vo-.1,vo+.05);ex=mixe(expr('medo'),expr('triste'),.55);ex['ox']=.075*l;ex['oy']=-.02*abs(l);ex['pal']=.06;q=posed(idle(t,spine=(5,0,0),head=(2,3*l,4*z)),ex,(0,0,0),0,t=t,wind=.15);X.append(q[:3]);gr=M()
        for x in(-1.55,1.45): lathe(gr,[(3,.075),(12,.075)],'x',srgb('#15121a'),(x,0,3.4),seg=6)
        X.append(static(gr));X.append(put(rua()[0],(0,0,0)));X.append(put(rua()[1],(0,0,0)));eye,at=(.25-.2*z,8.15,8.4-1.5*z),(.05,8.2,0);im=tela(join(*X),eye,at,36,'noite',[(0,7.4,4.6,2.6,1.55,.70,5.5),(-4,9,3,.35,.42,.75,7)],cen=(0,6,0),ext=12,t=t,v=.55)
    return im
# ---- 15. a janela vazia
def metade(f):
    """desenha so meia tela"""
    w=pecas.W;pecas.W=w//2
    try: return f()
    finally: pecas.W=w
def s_vazia(u,D,t):
    e=em_('vazia');ch=e('chora')-.25;mn=e('manda')-.35;ag=e('agradece')-.25;so=e('só')-.15;ap=e('dois')-.05;ju=ap+.75;lz=1-(rampa(u,ap,ap+.10)-.6*max(0,1-abs(u-ap-.17)/.05)) if u<ap+.25 else 0.
    def lado(b):
        X=[paredes_janela(0,lz)];DP=np.array([4.25,0,1.9]);gy=-100
        if b==0:
            en=rampa(u,.25,.95)*(1-rampa(u,ch,ch+.5));c=rampa(u,ch,ch+.45);bp=np.array([1.25-.6*rampa(u,.8,1.2),6.1,.75-.95*rampa(u,.8,1.2)]);q=posed(idle(t,spine=(5,0,0),head=(6+10*c,22,0)),'triste',tuple(DP),gy,t=t,wind=.15,hand=(('R',tuple(mix((-1.75,4.1,.4),peito((1.35,6.05,.95),DP,gy),en))),) if en>0 else None,maos={'R':'pinca'} if en>0 else None,pulso={'R':((.05,.25,1),(.3,1,0),en)} if en>0 else None);X.append(q[:3])
            po=vive('menina',t,0,head=(-6+34*c,18*(1-c),0),spine=(3+16*c+2.2*math.sin(t*13)*c,0,0));k=rampa(u,.55,1.0);h=(('L',tuple(mix(mix((1.75,4.1,.4),(1.35,6.2,2.2),k),(.55,7.35,1.75),c))),('R',tuple(mix((-1.75,4.1,.4),(-.55,7.35,1.75),c))))
            g,I_=menina_vidro(t,u,(-.45,1.45,-1.45),12,po,esc=.42,face=mixe(expr('curioso'),expr('triste'),k),hand=h,maos={'L':('aberta','punho',.7*c),'R':'segurar'},pulso={'L':((-.2*c,1,0),(-.3,0,1-1.9*c)),'R':((.2,1,0),(.3,0,-1),c)});X.append(g);o=bp if u<1.2 else I_['g'](palma(I_['W'],'L',.30,.25)[0]);X.append(broche(o,.46,rot('y',-20),1.2+.4*math.sin(t*4)))
            if c>.5:   # lagrimas de luz
                for i in range(3): a=((t*.75+i/3)%1);hd=I_['g'](I_['W']['head'][0]@np.array([(-1)**i*.5,7.6,1.3])+I_['W']['head'][1]);X.append(lum(slab(hd+[0,-2.4*a*a,.3],(.09,.16,.05),'#bfe0ff'),1.8*(1-a)))
        else:
            en=rampa(u,mn,mn+.5);a_=rampa(u,ag,ag+.4);q=posed(idle(t,spine=(2,14*en,0),head=(0,24-6*en+4*math.sin(t),0)),mixe(expr('sereno'),expr('confiante'),.4),tuple(DP),gy,t=t,wind=.15,hand=(('L',tuple(mix((1.75,4.1,.4),(2.75,7.35,1.2),en))),) if en>0 else None,maos={'L':('solta','apontar',en)},pulso={'L':((1,.35,.2),(0,-1,0),en)} if en>0 else None);X.append(q[:3])
            w=math.sin(t*9)*a_;g,I_=menina_vidro(t,u,(-.45,1.45,-1.45),12,vive('menina',t,0,head=(-8+7*math.sin(t*6)*rampa(u,mn+.6,mn+.8)*(1-a_),20,5*w),spine=(3+10*a_*max(0,1-abs(u-ag-.3)/.4),0,0)),esc=.42,face=mixe(expr('curioso'),expr('feliz'),rampa(u,mn+.5,ag+.2)),hand=(('R',tuple(mix((-1.75,4.1,.4),(-1.7+.25*w,7.4,1.7),a_))),('L',(1.2,6.0,2.1))),maos='aberta',pulso={'R':((.3*w,1,0),(0,0,1),a_),'L':((.1,1,0),(0,0,1))});X.append(g)
        z=sm(u/ap);L=[(0,7.2,2.4,2.5*lz,1.45*lz,.60*lz,6.5),(-2,8,11,.50,.55,.85,9)]
        return tela(join(*X,motes(t,30,(0,7,5),(12,12,10),5+b,'#ffcf90',.05,.25,1.2*lz+.1)),(-.9+.2*z,6.9,17.6-1.4*z),(.30,6.35,0),40,'noite',L,cen=(1,5,2),ext=16,t=t,v=.4)
    if u<ju:
        a,b=metade(lambda:lado(0)),metade(lambda:lado(1));tr=rampa(u,ju-.35,ju)
        en=rampa(u,mn-.35,mn+.05);foco=np.array([1-.62*en*(1-rampa(u,so-.1,so+.2)),1-.62*(1-en)]);a=(a*(foco[0])).astype(np.uint8);b=(b*(foco[1])).astype(np.uint8);im=np.concatenate([a,b],1);w=im.shape[1]
        if w<pecas.W: im=np.concatenate([im,im[:,-1:]],1)
        # o montante da janela no meio da tela
        k=pecas.W/1080;x0=int(pecas.W/2-20*k);x1=int(pecas.W/2+20*k);im[:,x0:x1]=(26,20,24);im[:,x0:x0+max(1,int(6*k))]=(74,56,50);im[:,x1-max(1,int(5*k)):x1]=(10,8,12)
        for y in(.30,.62): yy=int(pecas.H*y);h=max(1,int(15*k));im[yy-h:yy+h,x0-int(14*k):x1+int(14*k)]=(40,31,34)
        return (im*(1-.55*tr)).astype(np.uint8) if tr>0 else im   # escurece sem apagar de todo
    v=u-ju;d=D-ju;z=sm(v/d);X=[paredes_janela(0,0)];X.append(put(caixinha(35,40,1.,('pai','mae','menina')),(-.1,3.92,.62),-10,.42));ba=rampa(u,e('volta')-.3,e('volta')+.3);z2=rampa(u,e('não')+.45,D-.05);DP=(3.5+2.6*(1-ba)+1.9*z2,0,2.6+.6*z2);gy=-112;lo=rampa(u,e('não')-.1,e('não')+.5)
    q=posed(pm(idle(t,spine=(4+4*lo,0,0),head=(6+12*lo,18,0)),walk(u*5.5,.6),1-ba),mixe(expr('curioso'),expr('triste'),lo),DP,gy,t=t,wind=.25);X.append(q[:3]);en=rampa(u,ju,ju+.35)
    im=tela(join(*X,motes(t,40,(0,6,5),(14,12,10),5,'#aab4cc',.05,-.25,.8)),mix(mix((-3.4,7.2,19.0),(-1.3,6.6,16.2),z),(-1.3,5.9,11.6),z2),mix(mix((1.1,6.4,.8),(1.6,6.2,.8),z),(.35,5.3,.8),z2),40,'noite',[(-2.5,8.5,7,.62,.72,1.15,9),(-.4,6.6,3.0,.50,.52,.72,4)],cen=(1,5,2),ext=16,t=t,v=.55);return (im*(.45+.55*en)).astype(np.uint8) if en<1 else im
# ---- 16 e 17. mais duas cenas prontas
def ator_suspeitos(s,n,pose,rosto=None,lugar=(0,0,0),giro=0,t=0,**k):
    e=em_(s.nome);pa=e('pai')-.12;ci=e('cidade')-.12;eu=e('eu')-.12;aj=e('tentei')-.1
    if n==0:
        a=rampa(s.u,pa-.45,pa-.1);d1,d2,d3=rampa(s.u,pa,pa+.16),rampa(s.u,ci,ci+.16),rampa(s.u,eu,eu+.16);vi=rampa(s.u,aj-.05,aj+.4);m=dedos('punho')*(1-d1)+MAOS['um']*d1;m=m*(1-d2)+MAOS['dois']*d2;m=m*(1-d3)+MAOS['tres']*d3;m=m*(1-vi)+MAOS['aberta']*vi;m=m*(1-.35*vi)+MAOS['garra']*.35*vi;b=.10*sum(max(0,1-abs(s.u-x-.1)/.14) for x in(pa,ci,eu))
        p=dict(pose);p['head']=(p['head'][0]+12*vi,(p['head'][1])*(1-vi)-22*vi,5*vi);h=mix((-1.75,4.1,.4),(-1.45,6.35+b,2.25),a);h=mix(h,(-1.55,6.65,2.05),vi)
        return posed(p,None,lugar,giro,t=t,wind=.25,hand=('R',tuple(h)) if a>0 else None,maos={'R':m} if a>0 else None,pulso={'R':(tuple(mix((-.10,1,.08),(-.15,1,.05),vi)),tuple(mix((.05,0,1),(.9,0,-.45),vi)),a)} if a>0 else None)[:3]
    i=int(n[1:]);u=s.u
    if i==1:
        k1=rampa(u,pa-.1,pa+.3);ar=math.sin(t*3.2);q,_=morador('pai',idle(t,spine=(16+4*ar,0,0),head=(-4,0,0),bob=-.2+.1*ar),'bravo',(-4.9,0,-10.),20,t,obj=('machado','R',(-.2,1,.3)),hand=('R',(-1.8,5.1,1.4)),fera=k1);s.luzes.append((-3.4,10,-6.0,1.5*k1,.75*k1,.35*k1,5));return q
    if i in(3,4,5):
        nm,ob,ps=(('mulher','tocha',(3.4,0,-6.0)),('ferreiro','tocha',(6.4,0,-9)),('velho','forcado',(1.6,0,-10.5)))[i-3];k1=rampa(u,ci-.1+.08*(i-3),ci+.2+.08*(i-3));q,I_=hostil(i,nm,ob,u,t,ps,-14,0,0,k1);s.luzes+=[luzt(I_['ponta'],t,k1,i,5.5)] if ob=='tocha' else [];return q
    return (np.zeros((0,3,3)),np.zeros((0,3)),np.zeros(0))
def ator_musica(s,n,pose,rosto=None,lugar=(0,0,0),giro=0,t=0,wind=.08,**k):
    e=em_(s.nome);to=e('toque')-.25;al=rampa(s.u,to-.5,to);S=.42;man=360*max(0,s.u-to)*.9+30;p=dict(pose);b=.05*math.sin(t*2);oc=np.array([-.12,2.55+b+.35*al,2.75]);R=rot('y',-10)@rot('x',7)
    pv=manivela(man,S,oc,R);L=np.array(lugar);p['head']=(p['head'][0]+12*al*(1-rampa(s.u,s.D-1.4,s.D-.9)),p['head'][1]*(1-al*.6),0)
    W=mats(p,(0,0,0),0);A,o=W['spine'];lc=lambda P:np.array(A.T@(np.array(P)-o));lh=mix(lc(pv+np.array([.38,.26,-.05])),(2.0,5.4+.3*math.sin(t*4),1.9),min(1,GS[1]*1.1)*(1-al))
    q=posed(p,None,lugar,giro,t=t,wind=wind,hand=(('R',tuple(lc(oc+[-.84,.12,-.10]))),('L',tuple(lh))),maos={'R':'segurar','L':('aberta','pinca',al)},pulso={'R':((.6,-.05,.75),(.75,.35,-.5)),'L':(tuple(mix((.3,.6,.8),(-.70,-.45,.45),al)),tuple(mix((-.2,.7,-.3),(-.45,-.45,-.80),al)))});bx=put(caixinha(man*.4,man,1.15,brilho_=.1*al),oc,R=R,s=S);bx=put(bx,lugar,giro);s.caixa=np.array(lugar)+rot('y',giro)@oc;s.corpo=(p,lugar,giro);return join(q[:3],bx)
def com_pedra(s,q,f):
    """a pedra atras dele, onde a sombra volta a ser so dele"""
    e=em_(s.nome);to=e('toque')-.2;es=e('esquecer');k=1-rampa(s.u,to+.2,es+.35);p,lu,gi=s.corpo;t=s.t;b=posed(p,'sereno',(0,0,0),gi,t=t,wind=.08,maos='garra' if k>.4 else 'solta',sem=('sword',)+(('hat',) if k>.55 else ()));b=join(b[:3],pelo(b[3],k) if k>.02 else None);b=(b[0]*[1+.18*k,1+.42*k,1+.1*k],b[1],b[2]);sh=sombra(put(b,lu),(1.6,1.6+.12*math.sin(t*7),7.5),(0,0,1),-5.72,'#0a0506');al=rampa(s.u,to-.4,to+.3);c=s.caixa
    return join(q,pedra(),sh),list(f)+[(c[0]+.3,c[1]+1.3,c[2]+1.0,1.5*al,1.0*al,.42*al,2.6),(-3.5,8,4,.9,.5,.24,9)]
@unico
def pedra():
    m=M();blocos(m,-9.5,8,-.3,15.5,-5.9,'#7a665c',12,None,(2.0,2.8),(3.2,5.6),.07);box(m,(-.7,7.4,-7.2),(17.6,15.6,2.4),'x',srgb('#3a302e'));return static(m)
# ---- 18. verdade ou mentira
def s_verdade(u,D,t):
    e=em_('verdade-ou-mentira');tt=u-D;fe=D-.98
    if tt>-.34: return gancho(tt,5.,tt,1)
    ve=e('verdade',1)-.1;mn=e('mentira')-.1;co=e('contou')-.15;aq=e('aqui')-.15;v1=e('verdade')-.05;m1=e('mentiu')-.05;vr=rampa(u,-.15,.42);a=rampa(u,co-.1,co+.35);ba=rampa(u,aq-.05,aq+.3);fi=rampa(u,fe-.1,fe+.42);a*=1-fi
    A=lambda x,y:max(rampa(u,x,x+.2)*(1-rampa(u,x+.6,x+.85)),rampa(u,y,y+.2)*(1-rampa(u,aq-.1,aq+.15)));sv,sm_=A(v1,ve),A(m1,mn);gy=180*(1-vr);p=idle(t,spine=(-2,8*(sm_-sv)+30*vr*(1-vr),0),head=(-2,-10*sv+10*sm_-40*(1-vr)*vr+6*math.sin(t)*(1-a),4*(sm_-sv)))
    hr=mix((-1.75,4.1,.4),(-1.75,5.0+1.35*sv,2.05),a);hl=mix((1.75,4.1,.4),(1.75,5.0+1.35*sm_,2.05),a);hr=mix(hr,(-1.2,4.5+.35*math.sin(t*9),2.2),ba*(1-fi));q=posed(p,mixe(None or dict(VOZ['expr']),expr('medo'),fi*.6),(0,0,0),gy,t=t,wind=.25+.5*vr*(1-vr)*4*.4,hand=(('R',tuple(hr)),('L',tuple(hl))) if a>0 else None,maos={'R':(dedos(('solta','aberta',a)),'apontar',ba),'L':('solta','punho',a)} if a>0 else None,pulso={'R':(tuple(mix((.12,.45,1),(.15,-1,.35),ba)),tuple(mix((.1,1,-.2),(.4,0,-1),ba)),a),'L':((-.25,1,.15),(-.15,.1,1),a)} if a>0 else None);X=[put(paredes_janela(-6.4,0),(0,0,-7.)),q[:3]]
    if a>.5 and ba<.5 and vr>.9: c,B=palma(q[3],'R',.46,.16,.05);X.append(broche(c+[0,.10,0],.70,rot('y',-10)@rot('x',-34),1.4+.4*math.sin(t*4)));bl=(c[0],c[1]+.8,c[2]+.7,1.6,.20,.18,2.0)
    else: bl=(0,0,0,0,0,0,1)
    k=1-fi;cl=1-rampa(u,D-.80,D-.36);an=8+98*cl;fo=folha(3.4,13.)
    if fi>.0:
        for d in(-1,1): f_=(fo[0]*[-d,1,1],fo[1],fo[2]);X.append((f_[0]@rot('y',d*an).T+[d*3.35,-.2,14.6],f_[1],f_[2]))
        m=M();[box(m,(d*13.4,8,14.6),(20,30,.6),'x',srgb('#231c20')) for d in(-1,1)];X.append(static(m))
    z=sm(u/fe);eye=mix(mix((1.2,6.9,16.6),(-.2,6.8,13.8),z),(-.5,5.6,22.5),fi);at=mix(mix((-.5,6.9,0),(0,7.5,0),z),(.1,8.6,-2),fi)
    return tela(join(*X,motes(t,46,(0,8,4),(16,16,16),5,'#ffd9a0',.05,-.5,1.2)),eye,at,42+4*fi,clima('noite','porta',fi),[(3.5,9,9,2.1*k,1.25*k,.55*k,9),(-5,7,7,.55*k,.60*k,.95*k,9),bl,(-4,7,8,.20*fi,.24*fi,.42*fi,10)],t=t,cen=(0,6,0),ext=22,v=.42)
SC={'monstro':s_monstro,'oi':s_oi,'gritos':s_gritos,'fresta':s_fresta,'cura':s_cura,'frasco':s_frasco,'janela':s_janela,'caixinha':s_caixinha,'cemiterio':s_cemiterio,'lembrou':s_lembrou,'broche':s_broche,'mentira':s_mentira,'vazia':s_vazia,'verdade-ou-mentira':s_verdade,
 'suspeitos':usa('pergunta',ator=ator_suspeitos,com=com_tochas,clima='caca',alto=(1.3,1.6),perto=.74),'musica':usa('fogueira',ator=ator_musica,com=com_pedra,perto=.92),
 'cobrou':usa('preco',ator=ator_fila,com=com_muro,clima='fila',perto=.86),
 'cacadores':usa('vazios',ator=ator_cacadores,com=com_tochas,clima='caca',alto=(1.5,11),perto=.95)}
SC['cacadores'].luzes=[];SC['suspeitos'].luzes=[]
EMO={'monstro':'serio medo','oi':'feliz feliz medo','gritos':'curioso bravo bravo bravo bravo bravo surpreso',
 'cobrou':'serio','cacadores':'serio medo','frasco':'ironico serio','suspeitos':'curioso serio serio triste','musica':'sereno serio sereno','verdade-ou-mentira':'curioso serio confiante'}
CORTE=.35
EV={
 'monstro':lambda d:[('3d/arromba',0,1.2),('3d/vento',.15,.25,3.2),('3d/olho',1.25,.38),('3d/arranha',2.54,.9),('impact',2.60,.80),('3d/rosnado',em('monstro','monstro',1)-.10,.36),('3d/olho',em('monstro','você',1)-.25,.35)],
 'oi':lambda d:[('3d/sino_longe',.1,.30),('3d/turba',em('oi','rua')-.1,.50),('3d/arromba',em('oi','inteira')-.1,.40),('3d/arromba',em('oi','veio')+.05,.30),('3d/sobe',em('oi','tocha')-.15,.55),('blade',em('oi','forcado')-.05,.45)],
 'gritos':lambda d:[('3d/turba',0,.45),('3d/turba',4.2,.55),('impact',em('gritos','sai')-.03,.55),('impact',em('gritos','é',1)-.03,.55),('impact',em('gritos','fera')-.03,.75),('3d/sobe',em('gritos','fera',1)-.1,.45)],
 'fresta':lambda d:[('3d/vento',.1,.28,6.5),('3d/coracao',1.2,.45),('3d/olho',em('fresta','estranho')-.2,.32),('blade',em('fresta','derrubando')-.12,.55),('impact',em('fresta','derrubando')+.05,.42),('impact',em('fresta','um',1),.40),('impact',em('fresta','um',2),.45)],
 'cura':lambda d:[('3d/sino_longe',.25,.50),('3d/vidro',em('cura','sangue')-.1,.55),('3d/vidro',em('cura','curar'),.30)],
 'cobrou':lambda d:[('3d/coracao',em('cobrou','cobrava'),.7),('3d/coracao',em('cobrou','corpo'),.8),('3d/olho',em('cobrou','cabeça')-.2,.45),('3d/coracao',em('cobrou','embora'),.9),('3d/rosnado',em('cobrou','inimigo')-.35,.35,.9)],
 'cacadores':lambda d:[('3d/turba',0,.45,4.),('3d/sobe',.1,.4),('3d/olho',em('cacadores','só')-.1,.4),('3d/rosnado',em('cacadores','virando')-.15,.75,1.3)],
 'frasco':lambda d:[('3d/vidro',.15,.5),('3d/vidro',.95,.28),('impact',em('frasco','mesmo')-.05,.8),('3d/olho',em('frasco','mesmo')-.05,.7,1.8)],
 'janela':lambda d:[('3d/vento',.1,.22,5.)]+[('3d/toc',em('janela','do')-.62+.10+.20*i,1.1) for i in range(3)]+[('parchment',em('janela','menina')-.45,.6),('parchment',em('janela','entrega')-.1,.4),('3d/musica',em('janela','caixinha')+.12,.5,.95)],
 'caixinha':lambda d:[('3d/catraca',.05,.35),('3d/olho',em('caixinha','esquece')-.2,.4),('3d/catraca',em('caixinha','elas')-.2,.6),('3d/musica',em('caixinha','tocam')-.10,.72,2.55),('3d/porta',em('caixinha','saiu')-.25,.35,1.7),('3d/vento',em('caixinha','saiu')-.2,.35,2.6),('3d/apaga',em('caixinha','esqueceu')+.05,.55)],
 'cemiterio':lambda d:[('3d/vento',0,.40,6.),('3d/arrasta',em('cemiterio','machado')-.25,.55),('3d/coracao',em('cemiterio','quase'),.7),('3d/rosnado',em('cemiterio','ninguém')-.05,.55,1.0)],
 'lembrou':lambda d:[('3d/catraca',0,.5),('3d/musica',.12,.38,em('lembrou','depois')-.05),('3d/queda',em('lembrou','parou')+.35,.55),('impact',em('lembrou','parou')+.35,.45),('3d/olho',em('lembrou','depois'),.5),('3d/rosnado',em('lembrou','fera')-.05,.58),('impact',em('lembrou','fera')+.02,.6)],
 'broche':lambda d:[('3d/vento',0,.38,8.),('3d/coroa',.35,.28),('whoosh',em('broche','telhado')-.55,.5),('3d/coroa',em('broche','vermelho')-.1,.40),('3d/coracao',em('broche','mas')-.02,.9),('impact',em('broche','sabe')-.05,.5)],
 'mentira':lambda d:[('3d/toc',.10,.5),('whoosh',em('mentira','aí')-.45,.6),('3d/coracao',em('mentira','aí'),1.1),('3d/coracao',em('mentira','você',1)-.1,1.2)],
 'vazia':lambda d:[('3d/coroa',em('vazia','broche')-.1,.22),('whoosh',em('vazia','manda')-.55,.45),('3d/apaga',em('vazia','dois')-.05,1.0),('impact',em('vazia','dois')-.03,.8),('3d/vento',em('vazia','dia')-.2,.42,3.),('3d/musica_fim',em('vazia','ela',3)-.05,.45,d-em('vazia','ela',3))],
 'suspeitos':lambda d:[('impact',em('suspeitos','pai')-.12,.55),('impact',em('suspeitos','cidade')-.12,.6),('impact',em('suspeitos','eu')-.12,.7),('3d/turba',em('suspeitos','cidade')-.1,.28,1.4),('3d/olho',em('suspeitos','tentei')-.2,.6,1.)],
 'musica':lambda d:[('3d/catraca',em('musica','toque')-.45,.5,.8),('3d/musica',em('musica','toque')-.2,.70,d-em('musica','toque')+.2)],
 'verdade-ou-mentira':lambda d:[('3d/coroa',em('verdade-ou-mentira','verdade')-.05,.25),('3d/arranha',em('verdade-ou-mentira','verdade',1)-.10,.55),('impact',em('verdade-ou-mentira','verdade',1)-.05,.6),('3d/arranha',em('verdade-ou-mentira','mentira')-.10,.55),('impact',em('verdade-ou-mentira','mentira')-.05,.7),('3d/porta',d-1.0,.55,.7),('riser',d-1.1,.45)]}
def curvas(S,tot):
    """trilha some quando a caixinha toca (so ela e a voz); a fogueira existe de verdade so na cena da fogueira"""
    a=lambda c,*k:S[c][0]+em(c,*k);f=lambda c:S[c][0];z=lambda c:sum(S[c]);tr=[(0,.06),(1.2,.30),(2.6,.52)]
    def cala(x,y,v=.5,b=.04): tr.extend([(x-.5,v),(x,b),(y,b),(y+.7,v)])
    tr+=[(f('fresta'),.50)];cala(a('janela','caixinha'),z('janela')+.1,.42);cala(a('caixinha','tocam')-.1,a('caixinha','noite'),.42);cala(f('lembrou')+.05,a('lembrou','depois'),.48);tr+=[(f('mentira')+.2,.45),(a('mentira','aí')-.1,.05),(z('mentira'),.05),(z('mentira')+.4,.42),(a('vazia','dois')-.05,.42),(a('vazia','dois'),.03),(f('suspeitos'),.03),(f('suspeitos')+.8,.52)]
    cala(a('musica','toque')-.2,z('musica')-.1,.45);tr+=[(tot-1.,.5),(tot-.05,.06)]
    fo=[(0,.0),(f('oi')+4,.0),(f('oi')+5.5,.45),(z('gritos')-.2,.5),(f('fresta')+.3,.10),(f('cura'),.05),(f('cacadores'),.05),(f('cacadores')+.3,.5),(z('cacadores'),.4),(f('frasco')+.3,.04),(f('suspeitos'),.04),(f('suspeitos')+.5,.35),(f('musica'),.35),(f('musica')+.4,1.1),(z('musica')-.1,1.1),(z('musica')+.4,.05),(tot,.0)]
    return sorted(tr,key=lambda p:p[0]),fo,[],.03
MOMENTO={
 'monstro':dict(monstro_1='só o som: a fera rosna',você_1='ele ergue o rosto para a câmera, que chega perto'),
 'oi':dict(levantei='ele para e levanta a mão, dando tchau',rua='o sorriso some, as portas se abrem e a câmera recua',inteira='só o som: porta',veio='só o som: outra porta',tocha='as tochas acendem e ele levanta as duas mãos',forcado='os forcados apontam para ele'),
 'gritos':dict(presta='antes dos gritos: ele leva a mão à orelha',sai='corte: o homem de boné manda sair',você='corte: a mulher acusa com o dedo',é_1='só o som: batida',tudo='corte: o velho aponta',fera='corte: o ferreiro grita de perto e os olhos acendem',fera_1='corte: todos apontam e a câmera foge para trás',estão='corte: o Donecker aponta para si mesmo'),
 'fresta':dict(estranho='o vulto entra na janela',derrubando='golpe de espada (som) e ele para',um='os olhos dele acendem e viram para dentro; a mãe puxa o filho',um_1='só o som: batida',um_2='só o som: outra batida'),
 'cura':dict(sangue='o frasco é oferecido',curar='clarão: o doente larga a bengala e fica de pé',vinha='a câmera desce e mostra a fila inteira'),
 'frasco':dict(mesmo='o frasco para de girar e a fera aparece no vidro'),
 'janela':dict(do='três batidas na janela, um pouco antes',menina='a menina aparece atrás da grade',pais='os dois ficam tristes',entrega='ela passa a caixinha pela grade',caixinha='ele pega e a tampa abre'),
 'caixinha':dict(esquece='o boneco do pai se afasta e fica de costas',elas='só o som: a manivela',tocam='a música começa e as luzes giram',lembra='o pai volta para perto das duas',naquela='a luz esfria, a música para e o pai some',saiu='a mãe sai pela porta do fundo',esqueceu='a vela apaga e a porta quase fecha'),
 'cemiterio':dict(machado='corte: as costas dele, o machado raspa no chão',já='corte: ele vira o rosto devagar',quase='só o som: coração',ninguém='só o som: rosnado, com os olhos já acesos'),
 'lembrou':dict(parou='corte: ele arregala os olhos e solta o machado',levou='as mãos vão à cabeça',lembrou='na parede, a sombra dele de mãos dadas com a filha',depois='a luz esfria e a sombra vira fera',fera='a câmera chega perto e os olhos acendem'),
 'broche':dict(telhado='corte: ele sobe no telhado e se ajoelha',broche='a mão alcança o broche',vermelho='só o som: brilho',menina='ele ergue o broche e olha',jogo='a câmera chega mais perto',mas='ele olha para a câmera',sabe='só o som: batida'),
 'mentira':dict(aí='corte: close nos olhos, antes disso a mão quase abre',você_1='ele encara a câmera'),
 'vazia':dict(broche='só o som: brilho',chora='lado esquerdo: ela chora',manda='lado direito: ele aponta o caminho',agradece='lado direito: ela sorri e dá tchau',só='os dois lados ficam iguais',dois='a luz apaga nos dois e a tela vira uma janela só',dia='só o som: vento',volta='ele chega à janela',não='ele baixa a cabeça e a câmera vai até a caixinha',ela_3='só o som: a caixinha perde a corda'),
 'verdade-ou-mentira':dict(verdade='a mão com o broche sobe',mentiu='o outro punho sobe',verdade_1='entra o primeiro texto',mentira='entra o segundo texto',contou='as mãos se abrem na frente dele',aqui='ele aponta para baixo')}
DESC={'monstro':'A porta se abre com violência e a luz bate no Donecker. A sombra dele na parede vira uma fera, ele olha a própria mão e a palavra "MONSTRO" aparece rasgada.','oi':'Ele entra na rua de pedra acenando e os moradores saem das casas com tochas e forcados.','gritos':'Moradores gritam direto para a câmera, cada um com gesto e rosto próprios.','fresta':'Visto de dentro de uma casa, pela fresta da cortina: um estranho armado do lado de fora.','cura':'Em luz dourada, moradores fazem fila na escadaria da igreja para receber o frasco.','frasco':'Ele gira o frasco entre os dedos e vê no vidro os olhos de uma fera.','janela':'Janela acesa com grade: ele bate, a menina aparece em silhueta e entrega a caixinha de música.','caixinha':'Dentro da caixinha, pai, mãe e filha giram. O pai escurece, volta com a música, e a mãe sai pela porta.','cemiterio':'O pai de costas entre as lápides, arrastando o machado. Ele vira e só os olhos aparecem acima da gola.','lembrou':'Pelos olhos do Donecker: ele gira a manivela, o pai solta o machado, lembra da filha, e a fera volta.','broche':'Sozinho entre as lápides, ele vê um brilho vermelho no telhado e pega o broche com a ponta dos dedos.','mentira':'A mão da menina no vidro. Ele esconde o broche atrás das costas e aperta os dedos.','vazia':'Tela dividida pela janela: entregar o broche ou indicar o caminho. As duas luzes se apagam e só a caixinha fica.','verdade-ou-mentira':'O broche em uma mão, a outra fechada. No fim a porta se abre e a luz emenda no começo do vídeo.'}
