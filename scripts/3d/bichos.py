"""Bichos dos videos 3D: a raposinha do Donecker, um cachorro e um gato, com juntas, expressao e poses proprias; ossinhos de brinquedo; e a
praga que tinge de vermelho. Desenho original. Em pe, a raposinha tem 3.7 de altura (o Donecker tem 10) e olha para +z."""
from pecas import *
# juntas: pai e ponto de giro em repouso
JB={'corpo':(None,(0,1.45,0)),'anca':('corpo',(0,1.5,-.1)),'peito':('corpo',(0,1.5,.1)),'cab':('peito',(0,2.05,.95)),'boca':('cab',(0,2.42,2.02)),'orL':('cab',(.55,3.45,1.05)),'orR':('cab',(-.55,3.45,1.05)),
 'dL':('peito',(.36,1.35,.72)),'dR':('peito',(-.36,1.35,.72)),'dl':('dL',(.36,.72,.70)),'dr':('dR',(-.36,.72,.70)),'tL':('anca',(.40,1.40,-.78)),'tR':('anca',(-.40,1.40,-.78)),'tl':('tL',(.40,.74,-.92)),'tr':('tR',(-.40,.74,-.92)),
 'r1':('anca',(0,1.72,-1.05)),'r2':('r1',(0,1.86,-1.55)),'r3':('r2',(0,2.0,-2.1)),'r4':('r3',(0,2.12,-2.65)),'la':('peito',(.30,2.1,.35)),'lb':('la',(.42,1.9,-.25))}
_bc=lambda pelo,escuro,claro,meia,iris,orelha='bico',rabo=(.20,.40,.52,.46),foc=1.,cach='#c3151c',gord=1.:dict(pelo=pelo,escuro=escuro,claro=claro,meia=meia,iris=iris,orelha=orelha,rabo=rabo,foc=foc,cach=cach,gord=gord)
BICHOS=dict(raposa=_bc('#f0691c','#c9460f','#ffe6c8','#3b1c17','#ffb22c'),
 cachorro=_bc('#8a6242','#5e3f2b','#d9c0a0','#6b4a33','#6b3f1c','caida',(.13,.13,.12,.09),1.25,None,1.08),
 gato=_bc('#7d7a86','#5a5764','#cfcad0','#cfcad0','#9fd05a','curta',(.13,.13,.13,.13),.55,None,.9),
 porco=_bc('#e08c8a','#c86a6e','#eeb0a4','#a5565c','#5a3020','caida',(.13,)*4,1.,None,1.))   # o malhado dele e outro: _porco()
CB=np.array([0,2.78,1.38]);RB=np.array([1.04,.86,.86])   # centro e raios da cabeca
def zb(x,y,cl=1.): return CB[2]+RB[2]*math.sqrt(max(.02,1-abs(x/(RB[0]*cl))**2.2-abs((y-CB[1])/RB[1])**2.2))
def adesivo(m,pts,c,eps,j,zf=zb,e=0):
    """poligono colado numa superficie z=zf(x,y)"""
    pts=[np.array(p,float) for p in pts];ce=sum(pts)/len(pts);k=srgb(c) if isinstance(c,str) else c;f=lambda p:np.array([p[0],p[1],zf(*p)+eps])
    for i in range(len(pts)): a,b=pts[i],pts[(i+1)%len(pts)];ma,mb=(a+ce)/2,(b+ce)/2;m.tri(f(ce),f(ma),f(mb),k,j,e);m.tri(f(ma),f(a),f(b),k,j,e);m.tri(f(ma),f(b),f(mb),k,j,e)
def elipsoide(m,o,r,j,c,n=6,ns=10,R=I,v=.03,cor=None):
    """bola low poly; cor(x,y,z) em -1..1 escolhe a cor de cada face"""
    o=np.array(o,float);r=np.array(r,float);g=[[np.array([math.cos(a)*math.sin(b),math.sin(a),math.cos(a)*math.cos(b)]) for b in(2*math.pi*(i+.5)/ns for i in range(ns))] for a in(-math.pi/2+math.pi*k/n for k in range(n+1))]
    for k in range(n):
        for i in range(ns): q=(i+1)%ns;P_=(g[k][i],g[k][q],g[k+1][q],g[k+1][i]);m.quad(*[o+R@(p*r) for p in P_],cor(*(sum(P_)/4)) if cor else c,j,v=v)
@unico
def _bicho(tipo):
    q=BICHOS[tipo];m=M();pe,es,cl,me=[srgb(q[k]) for k in('pelo','escuro','claro','meia')];g=q['gord'];dz=rot('x',90)
    # corpo: anca e peito se cruzam no meio, para poder curvar
    lathe(m,[(-1.16,.16),(-.98,.44),(-.55,.60*g),(0,.56*g),(.32,.40)],'anca',pe,(0,1.5,0),dz,seg=9,sx=.95);lathe(m,[(-.35,.40),(.05,.56*g),(.55,.66*g),(.95,.52),(1.16,.24)],'peito',pe,(0,1.52,0),dz,seg=9,sx=.93)
    n=len(m.t)
    for i in range(n):   # barriga clara
        if np.mean([p[1] for p in m.t[i]])<1.18: m.c[i]=cl*(.92+.08*(i%2))
    for x,y0,y1,z0,z1,w in((0,1.98,.98,1.02,1.18,.40),(-.24,1.98,1.16,.94,1.02,.34),(.24,1.98,1.16,.94,1.02,.34),(-.42,1.90,1.36,.76,.82,.26),(.42,1.90,1.36,.76,.82,.26)): spike(m,(x,y0,z0),(x*1.1,y1,z1),w,'peito',cl,5,.55)
    # cabeca larga, bochechas claras e focinho
    elipsoide(m,CB,RB,'cab',pe,7,14,v=.015,cor=lambda x,y,z:cl if y<-.18 and z>.18 and abs(x)>.12 else pe)
    f=q['foc'];zn=2.12+.62*f
    P_=lambda r,z,y,a:np.array([r[0]*math.sin(a),y+r[1]*math.cos(a),z]);rg=[((.50,.40),1.98,2.62),((.33,.27),2.12+.28*f,2.54),((.155,.13),zn,2.53)]
    for (r0,z0,y0),(r1,z1,y1) in zip(rg,rg[1:]):
        for i in range(8): a,b=2*math.pi*(i+.5)/8,2*math.pi*(i+1.5)/8;m.quad(P_(r0,z0,y0,a),P_(r0,z0,y0,b),P_(r1,z1,y1,b),P_(r1,z1,y1,a),pe if math.cos((a+b)/2)>.35 else cl,'cab',v=.02)
    elipsoide(m,(0,2.60,zn+.02),(.17,.125,.13),'cab',srgb('#1a0d0c'),4,7)
    for s in(-1,1):
        if tipo!='cachorro':
            for a,b,w in(((.78,2.70,1.50),(1.27,2.60,1.22),.46),((.72,2.44,1.56),(1.12,2.16,1.34),.46),((.52,2.26,1.60),(.78,1.98,1.50),.36)): spike(m,np.array(a)*[s,1,1],np.array(b)*[s,1,1],w,'cab',cl,4,.55)
        for y in(-.055,): adesivo(m,[(s*.02,2.44+y),(s*.20,2.50+y),(s*.20,2.525+y),(s*.02,2.47+y)],'#5a2618',.0,'cab',lambda x,y_:zn-.10-1.2*abs(x))
        # orelhas
        o=np.array([s*.55,3.38,1.05]);or_='or'+('L' if s>0 else 'R')
        if q['orelha']=='caida':
            for (x0,y0,w0),(x1,y1,w1) in zip(((.50,3.46,.30),(.98,3.30,.34),(1.20,2.70,.30)),((.98,3.30,.34),(1.20,2.70,.30),(1.10,2.30,.08))): m.quad(np.array([s*x0,y0,1.1-w0]),np.array([s*x0,y0,1.1+w0]),np.array([s*x1,y1,1.1+w1]),np.array([s*x1,y1,1.1-w1]),es,or_)
        else:
            h=1.18 if q['orelha']=='bico' else .74;w=.40;A,B,Cc,D_=o+[-s*w*.95,-.02,.14],o+[s*w,-.30,.02],o+[s*.02,-.16,-.30],o+[s*.20,h,-.05]
            m.tri(A,B,D_,pe,or_);m.tri(B,Cc,D_,es,or_);m.tri(Cc,A,D_,es*.9,or_);t_=lambda p,k:p*(1-k)+D_*k;ce=(A+B+D_)/3;nn=np.cross(B-A,D_-A);nn/=np.linalg.norm(nn);nn*=math.copysign(1,nn[2])
            m.tri(*[ce+(p-ce)*.66+nn*.03 for p in(A,B,D_)],cl*np.array([1,.80,.72]),or_)
            for p in(0,):   # ponta escura
                a,b,c=t_(A,.70),t_(B,.70),t_(Cc,.70);k=lambda p:D_+(p-D_)*1.10;m.tri(k(a),k(b),D_+[0,.03,0],me,or_);m.tri(k(b),k(c),D_+[0,.03,0],me,or_);m.tri(k(c),k(a),D_+[0,.03,0],me,or_)
    if tipo!='cachorro':   # topete
        for i in range(3): spike(m,(-.12+.12*i,3.56,1.36),(-.26+.26*i,3.96-.10*abs(i-1),1.62),.13,'cab',pe,4,.6)
    # patas: coxa e canela
    for s,N in((1,'L'),(-1,'R')):
        n_=N.lower();lathe(m,[(-.68,.17),(-.35,.21),(.22,.27),(.34,.1)],'d'+N,pe,(s*.36,1.35,.72),seg=6);lathe(m,[(-.60,.17),(.05,.175)],'d'+n_,me,(s*.36,.72,.70),seg=6);box(m,(s*.36,.10,.80),(.40,.20,.52),'d'+n_,me,tap=(.85,.75),shift=(0,-.05))
        lathe(m,[(-.70,.18),(-.30,.33),(.10,.40),(.36,.2)],'t'+N,pe,(s*.42,1.40,-.78),rot('x',11),seg=7);lathe(m,[(-.62,.16),(.06,.18)],'t'+n_,me,(s*.40,.74,-.92),seg=6);box(m,(s*.40,.10,-.80),(.40,.20,.54),'t'+n_,me,tap=(.85,.75),shift=(0,-.05))
    # rabo em quatro gomos
    pv=[np.array(JB[k][1]) for k in('r1','r2','r3','r4')]+[np.array([0,2.18,-3.15 if tipo=='raposa' else -2.95])];w=[.16]+list(q['rabo'])+[0]
    for i in range(4):
        a,b=pv[i],pv[i+1];d=b-a;L_=np.linalg.norm(d);R=align(np.array([0,1.,0]),d);c=pe if i<3 or tipo=='cachorro' else cl if tipo=='raposa' else es
        if i<3: lathe(m,[(-.06,w[i]*.9),(L_*.5,(w[i]+w[i+1])/2*1.05),(L_+.06,w[i+1])],'r%d'%(i+1),c,a,R,seg=7)
        else:
            lathe(m,[(-.06,w[3]),(L_*.25,w[4]),(L_*.7,w[4]*.72),(L_*1.35,.02)],'r4',c,a,R,seg=7)
            if tipo=='raposa': lathe(m,[(-.16,w[3]*1.02),(-.02,w[3]*1.06),(.16,w[3]*1.02)],'r4',pe,a,R,seg=7,cap=(0,0))
    if q['cach']:   # cachecol vermelho igual ao do Donecker, com as pontas soltas
        v,v2=srgb(q['cach']),srgb('#8d0c14');R=rot('x',42);o=(0,1.98,.74)
        lathe(m,[(-.26,.66),(-.10,.76),(.12,.74),(.26,.60),(.16,.46)],'peito',v,o,R,seg=11,sz=.92,cap=(0,0),cols=[v2,v,v,v]);box(m,(.34,2.12,.40),(.34,.30,.30),'peito',v2,rot('y',30))
        for a,b,j,w0,w1 in(((.32,2.12,.34),(.44,1.92,-.24),'la',.15,.20),((.44,1.92,-.24),(.50,1.72,-.84),'lb',.20,.25)):
            a,b=np.array(a),np.array(b)
            for z in(0,.05): m.quad(a+[-w0,z,0],a+[w0,z-.04,0],b+[w1,z-.06,0],b+[-w1,z,0],v if z else v2,j,v=.08)
        for i in range(3): x=.50-.17+.17*i;m.tri(np.array([x-.085,1.74,-.84]),np.array([x+.085,1.72,-.84]),np.array([x,1.68,-1.06]),v,'lb')
    # queixo
    k0=2.02;k1=zn-.10;A=[np.array(p) for p in((-.27,2.36,k0),(.27,2.36,k0),(.09,2.40,k1),(-.09,2.40,k1))];B=[p+np.array([0,-.12,0])*[.8,1,1] for p in A];m.quad(*A,srgb('#5a1a18'),'boca',v=0);m.quad(*B,cl,'boca')
    for i in range(4): m.quad(A[i],A[(i+1)%4],B[(i+1)%4],B[i],cl,'boca')
    T,C,E=static(m);return T,C,np.array(m.j),E
@unico
def _porco():
    """o porquinho mascote: rosa, redondo, orelha caida e rabinho enrolado, nas juntas da raposinha"""
    q=BICHOS['porco'];m=M();pe,es,cl,me=[srgb(q[k]) for k in('pelo','escuro','claro','meia')];r_=np.random.default_rng(3)
    cor=lambda x,y,z:cl if y<-.45 else pe   # barriga mais clara
    elipsoide(m,(0,1.72,-.42),(1.12,1.06,1.22),'anca',pe,8,13,v=.02,cor=cor);elipsoide(m,(0,1.76,.36),(1.08,1.04,1.05),'peito',pe,8,13,v=.02,cor=cor)
    elipsoide(m,CB,RB,'cab',pe,8,14,v=.015)
    for s in(-1,1): elipsoide(m,(s*.62,2.42,1.72),(.42,.34,.42),'cab',pe*1.03,5,8,v=.02);adesivo(m,ell(s*.80,2.47,.17,.12,9),'#ee7f80',.18,'cab',lambda x,y:zb(x*.86,y));lathe(m,[(-.66,.24),(-.25,.31),(.30,.40),(.40,.2)],'d'+('L' if s>0 else 'R'),pe,(s*.52,1.30,.72),seg=7);lathe(m,[(-.52,.25),(.10,.24)],'d'+('l' if s>0 else 'r'),pe,(s*.52,.72,.70),seg=7);lathe(m,[(-.72,.29),(-.42,.27)],'d'+('l' if s>0 else 'r'),me,(s*.52,.72,.70),seg=7)
    for s in(-1,1): lathe(m,[(-.68,.25),(-.25,.34),(.30,.46),(.42,.2)],'t'+('L' if s>0 else 'R'),pe,(s*.56,1.34,-.82),seg=7);lathe(m,[(-.54,.26),(.10,.25)],'t'+('l' if s>0 else 'r'),pe,(s*.56,.74,-.88),seg=7);lathe(m,[(-.74,.30),(-.44,.28)],'t'+('l' if s>0 else 'r'),me,(s*.56,.74,-.88),seg=7)
    # focinho: rolinho com a ponta chata e duas narinas
    lathe(m,[(-.35,.46),(.18,.42),(.32,.46),(.38,.40)],'cab',pe*1.02,(0,2.48,2.18),rot('x',88),seg=14,sx=1.08,sz=.80,cols=[pe,pe*1.05,cl]);n0=V_(0,2.475,2.572)
    for s in(-1,1): P=[n0+V_(s*.15+.066*math.cos(a),.12*math.sin(a),.012) for a in(2*math.pi*i/8 for i in range(8))];[m.tri(n0+V_(s*.15,0,.014),P[i],P[(i+1)%8],srgb('#8a3a42'),'cab') for i in range(8)]
    # orelhas caidas para a frente, com o avesso escuro
    for s in(-1,1):
        o_='or'+('L' if s>0 else 'R');A,B,Cc,D_=[V_(s*x,y,z) for x,y,z in((.30,3.52,1.42),(1.02,3.20,1.02),(1.32,2.74,1.86),(.72,3.02,2.16))];E_=(A+B+Cc+D_)/4+V_(s*.10,.20,.10)
        for a,b in((A,B),(B,Cc),(Cc,D_),(D_,A)): m.tri(a,b,E_,es*r_.uniform(.96,1.06),o_);m.tri(a*[1,1,1]-V_(0,.05,.02),b-V_(0,.05,.02),E_-V_(0,.12,.04),es*.72,o_)
    # rabinho em parafuso
    P=[V_(.20*math.sin(k*1.05),1.98+.20*math.cos(k*1.05)-.1,-1.50-.085*k) for k in range(9)];P[0]=V_(0,1.95,-1.42)
    for i in range(8): d=P[i+1]-P[i];L=np.linalg.norm(d);lathe(m,[(-.03,.085-.004*i),(L+.03,.081-.004*i)],'r1',es,P[i],align(V_(0,1.,0),d),seg=5)
    # queixo
    A=[V_(*p) for p in((-.30,2.26,1.95),(.30,2.26,1.95),(.24,2.24,2.40),(-.24,2.24,2.40))];B=[p*[.8,1,.97]+[0,-.15,0] for p in A];m.quad(*A,srgb('#7a2a2c'),'boca',v=0);m.quad(*B,cl,'boca');[m.quad(A[i],A[(i+1)%4],B[(i+1)%4],B[i],pe,'boca') for i in range(4)]
    T,C,E=static(m);return T,C,np.array(m.j),E
V_=lambda *a:np.array(a,float)
# olho: pal 0 aberto..1 fechado | inc: inclinacao da palpebra (+ bravo, - triste) | arco: fechado para cima (feliz) | pup: pupila | ox,oy: olhar
# orelha: 0 em pe, 1 deitada para tras | cor: altura das sobrancelhas | ang | ab: boca aberta | lin: lingua
_e=lambda pal=0,inc=0,arco=0,pup=1,ox=0,oy=0,orelha=0,cor=0,ang=0,ab=0,lin=0:dict(pal=pal,inc=inc,arco=arco,pup=pup,ox=ox,oy=oy,orelha=orelha,cor=cor,ang=ang,ab=ab,lin=lin)
EB=dict(neutro=_e(.06),alegre=_e(0,0,0,1.1,ab=.75,lin=.6,cor=.05),feliz=_e(1,0,1,ab=.8,lin=.7,cor=.08,orelha=.15),curioso=_e(0,0,0,1.15,cor=.08,ang=-.2),medo=_e(0,0,0,.62,orelha=1,cor=.10,ang=-.7),
 triste=_e(.26,-.55,0,1.1,oy=-.04,orelha=.8,ang=-.8),dormindo=_e(1,0,0,orelha=.45),carinho=_e(1,0,1,orelha=.7,cor=.04),atento=_e(0,0,0,.95,orelha=-.12,cor=.10),lambe=_e(1,0,1,ab=.45,lin=1.3,orelha=.5,cor=.04))
def eb(n,**k): d=dict(EB[n]) if isinstance(n,str) else dict(n);d.update(k);return d
def cara_b(e,iris,pelo,claro):
    """olhos, palpebras e sobrancelhas da raposinha"""
    m=M();pr='#1a0b0a'
    for s in(-1,1):
        x,y=s*.47,2.93;rx,ry=.235,.31;f=lambda k:ell(x,y,rx*k,ry*k,12)
        if e['pal']<.9:
            adesivo(m,ell(x,y,rx+.045,ry+.045,12),pr,.035,'cab');adesivo(m,f(1.),iris,.05,'cab');dx,dy=e['ox']*.6+s*-.012,e['oy']*.6;p=e['pup'];adesivo(m,ell(x+dx,y+dy,rx*.76*p,ry*.80*p,10),pr,.065,'cab')
            adesivo(m,ell(x+dx-.07,y+dy+.115,.066,.08,7),'#ffffff',.082,'cab');adesivo(m,ell(x+dx+.075,y+dy-.10,.035,.042,6),'#ffe9c8',.082,'cab')
            if e['pal']>.02 or abs(e['inc'])>.02:   # palpebra: tapa de cima para baixo
                xs=np.linspace(-1,1,7);w=rx+.06;h=y+ry*1.08-2.1*ry*e['pal'];top=[(x+q*w,y+(ry+.07)*math.sqrt(max(0,1-q*q*.94))) for q in xs];ln=[(a,min(b,max(y-(ry+.05)*math.sqrt(max(0,1-q*q*.94)),h+s*q*e['inc']*.26))) for q,(a,b) in zip(xs,top)];F=lambda p,z:np.array([p[0],p[1],zb(*p)+z])
                for i in range(6): m.quad(F(top[i],.095),F(top[i+1],.095),F(ln[i+1],.095),F(ln[i],.095),pelo,'cab',v=0);m.quad(F((ln[i][0],ln[i][1]+.03),.105),F((ln[i+1][0],ln[i+1][1]+.03),.105),F((ln[i+1][0],ln[i+1][1]-.03),.105),F((ln[i][0],ln[i][1]-.03),.105),srgb(pr),'cab',v=0)
        else:   # fechado: arco para cima (feliz) ou para baixo (dormindo)
            sg=1 if e['arco']>.5 else -1;xs=np.linspace(-1,1,8);L=[(x+q*.25,y-.02+sg*(.17*(1-q*q)-.08)) for q in xs];F=lambda p,z=.05:np.array([p[0],p[1],zb(*p)+z])
            for i in range(7): t0,t1=.05*(1-.5*abs(xs[i])),.05*(1-.5*abs(xs[i+1]));m.quad(F((L[i][0],L[i][1]+t0)),F((L[i+1][0],L[i+1][1]+t1)),F((L[i+1][0],L[i+1][1]-t1)),F((L[i][0],L[i][1]-t0)),srgb(pr),'cab',v=0)
        an=s*e['ang']*.5;by=y+.45+e['cor'];adesivo(m,ell(x-s*.05,by,.14,.065,8,an),claro,.03,'cab')
    if e['lin']>.05:
        l=e['lin'];w=.10;a=np.array([0,2.40,2.30]);b=a+[0,-.05*l,.30*l+.10];c=b+[0,-.20*l,.10];R=srgb('#ef7f78')
        for p,q_ in((a,b),(b,c)): m.quad(p+[-w,0,0],p+[w,0,0],q_+[w*.9,0,0],q_+[-w*.9,0,0],R,'boca',v=0);m.quad(p+[-w,.03,0],p+[w,.03,0],q_+[w*.9,.03,0],q_+[-w*.9,.03,0],R*1.1,'boca',v=0)
    return np.array(m.t),np.array(m.c),np.array(m.j)
def mats_b(pose,J=JB):
    W={}
    for k,(p,pv) in J.items():
        R=eul(*pose.get(k,(0,0,0)));pv=np.array(pv,float)
        if p is None: W[k]=(R,pv-R@pv+np.array(pose.get('o',(0,0,0)),float))
        else: A,b=W[p];W[k]=(A@R,A@(pv-R@pv+np.array(pose.get('o_'+k,(0,0,0)),float))+b)   # o_cab, o_r1...: desloca a junta
    return W
def rabo(t,v=9.,a=18,alto=0): return {f'r{i+1}':((alto if i==0 else alto*.35),a*math.sin(t*v-i*.7)*(1+.25*i),0) for i in range(4)}
def _pano(t,k=1.): return {'la':(18*k+7*math.sin(t*4.1),10*math.sin(t*3.1),0),'lb':(-14*k+12*math.sin(t*4.1-1),14*math.sin(t*3.1-1),0)}
def b_pe(t,**k):
    """em pe, respirando e abanando o rabo"""
    d={'corpo':(0,0,0),'peito':(1.5*math.sin(t*3),0,0),'cab':(-3+2*math.sin(t*1.9),7*math.sin(t*.9),3*math.sin(t*1.3)),'orL':(0,0,3*math.sin(t*2.3)),'orR':(0,0,-4*max(0,math.sin(t*1.7))),**rabo(t,8,16,12),**_pano(t,-.6)};d.update(k);return d
def b_corre(f,am=1.,t=0,**k):
    """galope: f = fase (radianos)"""
    s,c=math.sin(f),math.cos(f);d={'o':(0,.42*am*max(0,s),0),'corpo':(-9*am*c,0,0),'anca':(-16*am*s,0,0),'peito':(12*am*s,0,0),'cab':(6*am*c-4*am*s,0,0),'dL':(-52*am*s-8,0,0),'dR':(-52*am*math.sin(f-.5)-8,0,0),'dl':(34*am*max(0,-c)+6,0,0),'dr':(34*am*max(0,-math.cos(f-.5))+6,0,0),
     'tL':(54*am*s,0,0),'tR':(54*am*math.sin(f-.5),0,0),'tl':(-30*am*max(0,c),0,0),'tr':(-30*am*max(0,math.cos(f-.5)),0,0),'orL':(-22*am,0,0),'orR':(-22*am,0,0),**{q:(v[0]+8*am*c,v[1]*.5,0) for q,v in rabo(t,9,14,4).items()},**_pano(t*2.2,.4*am)};d.update(k);return d
def b_salto(k,t=0,**a):
    """no ar: k 0 = impulso, .5 = esticada, 1 = patas da frente chegando ao chao"""
    e=math.sin(math.pi*min(1,max(0,k)));d={'corpo':(-30+58*k,0,0),'anca':(-12*e,0,0),'peito':(8*e,0,0),'cab':(20-44*k,0,0),'dL':(-78*e-12,0,5),'dR':(-66*e-12,0,-5),'dl':(22*(1-e),0,0),'dr':(22*(1-e),0,0),'tL':(62*e,0,4),'tR':(70*e,0,-4),'tl':(-20*(1-e),0,0),'tr':(-20*(1-e),0,0),'orL':(-30*e,0,0),'orR':(-30*e,0,0),**{q:(v[0]+(14 if q=='r1' else 5),v[1],0) for q,v in rabo(t,7,10,0).items()},**_pano(t*2,1.)};d.update(a);return d
def b_senta(t,**k):
    """sentada, com o rabo enrolado do lado"""
    d={'o':(0,-.10,0),'corpo':(-34,0,0),'anca':(-8,0,0),'peito':(6,0,0),'cab':(30+1.5*math.sin(t*1.7),6*math.sin(t*.8),0),'dL':(30,0,0),'dR':(30,0,0),'dl':(4,0,0),'dr':(4,0,0),'tL':(-46,0,8),'tR':(-46,0,-8),'tl':(88,0,0),'tr':(88,0,0),'orL':(0,0,3*math.sin(t*2.3)),'orR':(0,0,-4*max(0,math.sin(t*1.7))),'r1':(40,10*math.sin(t*5),0),'r2':(12,14*math.sin(t*5-.6),0),'r3':(-8,18*math.sin(t*5-1.2),0),'r4':(-14,22*math.sin(t*5-1.8),0),**_pano(t,-.9)};d.update(k);return d
def b_dorme(t,**k):
    """enrolada no chao; respira devagar"""
    b=math.sin(t*1.5);d={'o':(0,-.92+.03*b,0),'corpo':(0,0,-6),'anca':(0,-38,0),'peito':(2+1.5*b,34,0),'cab':(4+1.2*b,52,-10),'o_cab':(-.10,-1.02,-.25),'dL':(-80,0,0),'dR':(-84,0,0),'dl':(60,0,0),'dr':(60,0,0),'tL':(-80,0,0),'tR':(-74,0,0),'tl':(118,0,0),'tr':(118,0,0),'o_r1':(0,-.35,0),'r1':(-14,-62,0),'r2':(-4,-52,0),'r3':(2,-46,0),'r4':(4,-38,0),**_pano(t*.5,-1.2)};d.update(k);return d
def b_colo(t,**k):
    """deitada de barriga, patas para a frente"""
    d={'o':(0,-.80+.02*math.sin(t*2),0),'corpo':(0,0,0),'cab':(8+2*math.sin(t*1.3),5*math.sin(t*.7),0),'dL':(-74,0,4),'dR':(-74,0,-4),'dl':(-10,0,0),'dr':(-10,0,0),'tL':(-64,0,10),'tR':(-64,0,-10),'tl':(100,0,0),'tr':(100,0,0),**rabo(t,3,14,4),**_pano(t*.7,-1.)};d.update(k);return d
def pmb(a,b,k): return {j:tuple(mix(a.get(j,(0,0,0)),b.get(j,(0,0,0)),k)) for j in set(a)|set(b)}
def bicho(tipo='raposa',pose=None,face='neutro',move=(0,0,0),yaw=0,t=0,s=1.,R=None,k=0):
    """malha e dict(W, g, cab): g leva um ponto dela para o mundo; cab = centro da cabeca. pisca sozinha; k separa o ritmo de duas iguais"""
    T,C,Jn,E=_porco() if tipo=='porco' else _bicho(tipo);q=BICHOS[tipo];e=eb(face);p=dict(b_pe(t) if pose is None else pose);c=(t+k*1.7)%3.1
    if e['pal']<.9: e['pal']=max(e['pal'],max(0,1-abs(c-.4)/.08)*.89)
    o_=e['orelha'];a=p.get('orL',(0,0,0));b=p.get('orR',(0,0,0));p['orL']=(a[0]-52*o_,a[1],a[2]-22*o_);p['orR']=(b[0]-52*o_,b[1],b[2]+22*o_);b_=p.get('boca',(0,0,0));p['boca']=(24*e['ab']+b_[0],b_[1],b_[2]);W=mats_b(p);ft,fc,fj=cara_b(e,srgb(q['iris']),srgb(q['pelo']),srgb(q['claro']))
    o=np.empty_like(T)
    for j in JB: i=Jn==j;o[i]=T[i]@W[j][0].T+W[j][1]
    f=np.empty_like(ft)
    for j in('cab','boca'): i=fj==j;f[i]=ft[i]@W[j][0].T+W[j][1]
    Q=rot('y',yaw) if R is None else R;mv=np.array(move,float);g=lambda x:(np.array(x,float)*s)@Q.T+mv;I_={'W':W,'g':g,'cab':g(W['cab'][0]@CB+W['cab'][1]),'dorso':g(W['corpo'][0]@np.array([0,2.1,-.2])+W['corpo'][1]),'topo':g(W['cab'][0]@np.array([0,3.65,1.35])+W['cab'][1])}
    return (g(np.concatenate([o,f])),np.concatenate([C,fc]),np.zeros(len(o)+len(f))),I_
# ---- a praga: vermelho que toma o corpo a partir de um ponto
def doente(q,k=1.,t=0,de=None,raio=None,cor='#ff1c10',seed=0,onde=None):
    """tinge a malha de vermelho vivo, com faces que acendem e apagam. de+raio: so o que esta a menos de raio do ponto de (o vermelho subindo pela mao). onde(centros): fracao 0..1 de cada face"""
    if k<=0 or q is None or not len(q[2]): return q
    c=q[0].mean(1);w=np.full(len(c),float(k))
    if de is not None: w=k*np.clip((raio-np.linalg.norm(c-np.array(de,float),axis=1))/.5,0,1)
    if onde is not None: w=w*onde(c)
    r=np.random.default_rng(seed).random(len(c));g=q[1].mean(1,keepdims=True);v=srgb(cor);p=.5+.5*np.sin(t*5+r*30);w_=w[:,None]*.72;C=q[1]*(1-w_)+v*(.30+1.5*g**.8)*w_;E=q[2].copy();m=(r<.10)&(w>.5)&(E<=0);C[m]=v*(.45+.55*p[m,None]);E[m]=1.+.9*p[m]*k
    return q[0],C,E
def praga(o,t,k=1.,h=9.,seed=0,n=18): return motes(t+seed*.7,int(n*k),np.array(o,float)+[0,h*.5,0],(3.2,h,3.2),seed+3,'#ff3a26',.09,1.5,2.4,.5) if n*k>=1 else None
def luzp(o,k=1.,t=0,r=4.): f=k*(1+.15*math.sin(t*5));return (o[0],o[1],o[2],2.3*f,.22*f,.14*f,r)
# ---- ossinhos de brinquedo
def osso(m,a,b,r=.13,c='#e2d4b4'):
    a,b=np.array(a,float),np.array(b,float);d=b-a;R=align(np.array([0,1.,0]),d);L=np.linalg.norm(d);c=srgb(c) if isinstance(c,str) else c;lathe(m,[(0,r),(L*.5,r*.78),(L,r)],'x',c,a,R,seg=5)
    for p in(a,b):
        for s in(-1,1): elipsoide(m,p+R@np.array([s*r*.85,0,0]),(r*1.35,)*3,'x',c,2,5)
def caveira(m,o,R=I,s=1.,c='#e8dcc0'):
    """caveirinha simpatica: cabeca redonda, olhos grandes e dentinhos"""
    v=M();c=srgb(c) if isinstance(c,str) else c;elipsoide(v,(0,.72,0),(.66,.58,.62),'x',c,6,10);box(v,(0,.24,.18),(.72,.34,.62),'x',c,tap=(1.12,1.05));zf=lambda x,y:.62*math.sqrt(max(.02,1-(x/.66)**2-((y-.72)/.58)**2))
    for q in(-1,1): adesivo(v,ell(q*.25,.70,.17,.19,8),'#2a1713',.035,'x',zf)
    adesivo(v,[(-.06,.44),(.06,.44),(0,.55)],'#2a1713',.05,'x',zf)
    for i in range(3): box(v,(-.16+.16*i,.19,.50),(.025,.17,.02),'x',srgb('#7a5a44'))
    o=np.array(o,float)
    for t_,k in zip(v.t,v.c): m.tri(*[o+R@(np.array(p)*s) for p in t_],k,'x')
@unico
def ossos(seed=0):
    """montinho de ossos de brinquedo (altura 1.9): a caveirinha em cima, dois ossos cruzados e uns soltos"""
    r=don.rng;m=M();R=eul(-8+r.uniform(-8,8),r.uniform(-28,28),r.uniform(-14,14))
    for i in range(5): a=i*2.51+r.uniform(-.3,.3);L=r.uniform(.8,1.15);y=.18+.10*(i%3);d=np.array([math.sin(a),0,math.cos(a)]);n=np.array([d[2],0,-d[0]])*r.uniform(-.4,.4);osso(m,n-d*L+[0,y,0],n+d*L+[0,y+r.uniform(-.05,.30),0],.13)
    for s in(-1,1): osso(m,(s*.85,.20,.55),(-s*.80,.55,.72),.13)
    for i in range(3): a=-.8+.8*i;elipsoide(m,(1.1*math.sin(a+2.4),.22,1.1*math.cos(a+2.4)),(.30,.20,.24),'x',srgb('#e2d3b4'),3,6)
    caveira(m,(0,.62,.10),R,1.05);return static(m)
@unico
def ossinhos(seed=0):
    """a mesma ideia com 60 triangulos, para multidoes e vistas de cima"""
    r=don.rng;m=M();c=srgb('#e8dcc0')
    for i in range(3): a=r.uniform(0,6.28);box(m,(0,.22+.12*i,0),(.30,.28,2.1),'x',c*(.9+.05*i),eul(r.uniform(-8,8),math.degrees(a),0))
    box(m,(0,.95,.1),(1.05,.95,.95),'x',c,eul(0,r.uniform(-30,30),0),tap=(.8,.8));R=rot('y',0)
    for s in(-1,1): box(m,(s*.24,.98,.56),(.26,.30,.1),'x',srgb('#2a1713'))
    return static(m)
def poeira(o,v,n=16,c='#e9dcc0',seed=0,s=1.): return burst(np.array(o,float)+[0,.4,0],v,n,c,seed,5.5*s,.26*s,.55)
def cai(q,v,o,t=0,rumo=0,seed=0,s=1.,tomba=.34,leve=False,osso_=None):
    """quem cai: v = segundos desde a queda. Tomba na direcao rumo (graus) e vira um montinho de ossos que quica. o = onde esta pisando"""
    o=np.array(o,float);k=min(1,max(0,v/tomba))
    if v<=0: return q
    L=[];mk=ossinhos if leve else ossos
    if v<tomba+.08 and q is not None:
        a=74*k**2;d=math.radians(rumo);ax=np.array([math.cos(d),0,-math.sin(d)]);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);an=math.radians(a);R=np.eye(3)+math.sin(an)*K+(1-math.cos(an))*K@K;z=1-.75*rampa(v,tomba*.72,tomba+.08);L.append(((q[0]-o)*z@R.T+o,q[1],q[2]))
    w=v-tomba*.8
    if w>0: b=min(1,w/.16);h=.9*abs(math.sin(min(w,.62)*10.1))*math.exp(-w*5.5);L.append(put(mk(seed%6),o+[0,h,0],rumo+seed*47+(1-b)*120,s*(.35+.65*b)*(osso_ or 1)));L.append(poeira(o,w,seed=seed,s=s))
    return join(*L)
def ergue(q,v,o,seed=0,s=1.,leve=False,dur=.42):
    """o contrario: os ossos tremem e a pessoa salta de volta. v = segundos desde o inicio"""
    o=np.array(o,float);mk=ossinhos if leve else ossos;k=v/dur
    if k<=0: return put(mk(seed%6),o,seed*47,s)
    if k>=1: return q
    L=[]
    if k<.5: L.append(put(mk(seed%6),o+[.10*math.sin(v*70),.5*k,0],seed*47,s*(1-.5*k)))
    if k>.3: z=rampa(k,.3,.85);y=1+.18*math.sin(math.pi*rampa(k,.4,1));L.append(((q[0]-o)*[z,z*y,z]+o,q[1],q[2]))
    return join(*L,poeira(o,v-dur*.3,12,seed=seed,s=s))
# ---- a praga correndo pelo chao
def onda(o,r,t,k=1.,cor='#ff2a14'):
    """anel vermelho que corre pelo chao, com crista"""
    if r<.3 or k<=.02: return None
    m=M();n=48;c=srgb(cor);o=np.array(o,float);P=lambda q,h,i:o+V(q*math.sin(2*math.pi*i/n),h,q*math.cos(2*math.pi*i/n))
    for i in range(n):
        h=(1.0+.55*math.sin(i*2.4+t*15)+.3*math.sin(i*5.1-t*9))*k*min(1,r/3);m.quad(P(max(0,r-1.7*k),.16,i),P(max(0,r-1.7*k),.16,i+1),P(r,.2,i+1),P(r,.2,i),c*.7,'x',v=.05);m.quad(P(r,.16,i),P(r,.16,i+1),P(r+.25,h*.55,i+1),P(r+.25,h*.55,i),c,'x',v=.05);m.tri(P(r+.25,h*.5,i),P(r+.25,h*.5,i+1),P(r+.55,h*1.25,i+.5),srgb('#ff8a50'),'x')
    return lum(static(m),1.7)
# ---------- o cavalo do Donecker (desenho original): castanho-escuro, estrela clara na testa e manta vermelha com o sol
JC={'corpo':(None,(0,6.2,0)),'anca':('corpo',(0,6.4,-1.)),'peito':('corpo',(0,6.4,1.)),'pesc':('peito',(0,7.1,2.3)),'nuca':('pesc',(0,9.0,3.5)),'cab':('nuca',(0,10.3,4.1)),'boca':('cab',(0,9.75,5.0)),'orL':('cab',(.42,11.05,4.05)),'orR':('cab',(-.42,11.05,4.05)),
 'dL':('peito',(.95,5.5,1.9)),'dR':('peito',(-.95,5.5,1.9)),'dl':('dL',(.95,3.2,1.95)),'dr':('dR',(-.95,3.2,1.95)),'dpL':('dl',(.95,1.05,1.85)),'dpR':('dr',(-.95,1.05,1.85)),
 'tL':('anca',(.95,5.9,-2.5)),'tR':('anca',(-.95,5.9,-2.5)),'tl':('tL',(.95,3.4,-2.75)),'tr':('tR',(-.95,3.4,-2.75)),'tpL':('tl',(.95,1.1,-3.1)),'tpR':('tr',(-.95,1.1,-3.1)),'r1':('anca',(0,7.2,-3.45)),'r2':('r1',(0,6.4,-4.5)),'r3':('r2',(0,4.9,-5.1))}
SELA=V(0,8.25,-.35)   # onde ele monta, na junta corpo
CC=dict(pelo='#7a4429',escuro='#4a2a1f',meia='#2c1a18',crina='#2a1717',crina2='#54291c',claro='#e9d9c0',couro='#8a1a1c')
@unico
def _cavalo():
    m=M();pe,es,me,cr,cl,co,ou=[srgb(CC[k]) for k in('pelo','escuro','meia','crina','claro','couro')]+[srgb('#d79a34')];dz=rot('x',90);u=don.rng.uniform
    lathe(m,[(-2.75,.35),(-2.45,1.10),(-1.5,1.55),(-.2,1.50),(.9,1.42)],'anca',pe,(0,6.45,-1.),dz,seg=10,sx=.98);lathe(m,[(-1.1,1.40),(0,1.50),(1.1,1.55),(1.75,1.15),(2.05,.45)],'peito',pe,(0,6.45,1.),dz,seg=10,sx=.96)
    for i,p in enumerate(m.t):
        if np.mean([q[1] for q in p])<5.45: m.c[i]=es*u(.9,1.1)
    f=lambda a,b,r0,r1,j,c,sx=.72,seg=8: (lambda d:lathe(m,[(-.25,r0),(np.linalg.norm(d)*.5,(r0+r1)/2),(np.linalg.norm(d)+.2,r1)],j,c,a,align(V(0,1,0),d),seg=seg,sx=sx))(V(*b)-V(*a))
    f(V(0,6.9,1.9),V(0,9.0,3.5),1.42,1.0,'pesc',pe,.68);f(V(0,9.0,3.5),V(0,10.45,4.15),1.0,.82,'nuca',pe,.70)
    elipsoide(m,(0,10.40,4.45),(.80,.86,1.0),'cab',pe,6,10,v=.02);H_=lambda r,s,z,y,a:V(r*math.sin(a),y+s*math.cos(a),z);rg_=((.66,.74,4.85,10.32),(.52,.58,5.7,9.92),(.46,.48,6.45,9.55),(.40,.40,6.95,9.32))
    for (r0,s0,z0,y0),(r1,s1,z1,y1) in zip(rg_,rg_[1:]):
        for i in range(8): a,b=2*math.pi*(i+.5)/8,2*math.pi*(i+1.5)/8;m.quad(H_(r0,s0,z0,y0,a),H_(r0,s0,z0,y0,b),H_(r1,s1,z1,y1,b),H_(r1,s1,z1,y1,a),pe if z1<6.6 else es*.9,'cab',v=.03)
    c0=V(0,9.32,6.98)
    for i in range(8): a,b=2*math.pi*(i+.5)/8,2*math.pi*(i+1.5)/8;m.tri(c0,H_(.40,.40,6.95,9.32,a),H_(.40,.40,6.95,9.32,b),es*.8,'cab')
    for a,b,w0,w1 in((V(0,11.02,5.02),V(0,10.62,5.55),.10,.30),(V(0,10.62,5.55),V(0,10.10,6.35),.30,.13)): m.quad(a+[-w0,.03,.05],a+[w0,.03,.05],b+[w1,.03,.05],b+[-w1,.03,.05],cl,'cab',v=.03)   # estrela da testa
    box(m,(0,9.18,6.05),(.62,.30,1.5),'boca',es,rot('x',26),(.9,.9))
    for s in(-1,1):
        elipsoide(m,(s*.24,9.42,6.98),(.09,.12,.07),'cab',srgb('#150b0b'),4,6)
        # olho grande e calmo, no lado da cabeca
        n_=V(s*.86,.12,.50);n_/=np.linalg.norm(n_);o=V(s*.69,10.62,5.02);x_=np.cross(V(0,1,0),n_);x_/=np.linalg.norm(x_);y_=np.cross(n_,x_);E_=lambda rx,ry,dx,dy,e,c,k=10:[m.tri(o+n_*e+x_*dx+y_*dy,*[o+n_*e+x_*(dx+rx*math.cos(q))+y_*(dy+ry*math.sin(q)) for q in(2*math.pi*i/k,2*math.pi*(i+1)/k)],srgb(c),'cab') for i in range(k)]
        E_(.33,.35,0,0,.06,'#160b0a');E_(.25,.28,0,-.01,.075,'#6b3a1c');E_(.16,.20,0,0,.09,'#120908');E_(.075,.09,-.07*s,.11,.105,'#fff6e8',7)
        m.quad(o+n_*.12+x_*-.38+y_*.30,o+n_*.12+x_*.38+y_*.30,o+n_*.13+x_*.34+y_*.16,o+n_*.13+x_*-.34+y_*.16,es,'cab',v=.02)
        N='L' if s>0 else 'R';b=V(s*.42,11.0,4.1);t_=V(s*.62,12.05,4.15)
        for p,q,c in((V(-.20,0,.16),V(.24,0,.10),pe),(V(.24,0,.10),V(.05,0,-.24),es),(V(.05,0,-.24),V(-.20,0,.16),es)): m.tri(b+p,b+q,t_,c,'or'+N)
        m.tri(b+[-.10,.08,.17],b+[.15,.08,.14],b+(t_-b)*.8+[0,0,.05],srgb('#b98a72'),'or'+N)
        # patas
        x=s*.95;k=N.lower();lathe(m,[(-2.35,.40),(-.9,.56),(.35,.80),(.7,.3)],'d'+N,pe,(x,5.5,1.9),seg=7);lathe(m,[(-2.2,.34),(-1.9,.42),(-.2,.42),(.15,.44)],'d'+k,es,(x,3.2,1.95),seg=7,cols=[me,me,es]);lathe(m,[(-1.05,.60),(-.35,.46),(.05,.36)],'dp'+N,me,(x,1.05,1.95),seg=7)
        lathe(m,[(-2.5,.44),(-1.1,.78),(.2,1.08),(.75,.5)],'t'+N,pe,(x,5.9,-2.5),rot('x',5),seg=7);lathe(m,[(-2.35,.35),(-2.0,.42),(-.4,.42),(.15,.48)],'t'+k,es,(x,3.4,-2.75),rot('x',7),seg=7,cols=[me,me,es]);lathe(m,[(-1.1,.60),(-.35,.46),(.05,.36)],'tp'+N,me,(x,1.1,-3.0),seg=7)
        # manta
        P_=lambda y,z:V(s*(1.62-.10*max(0,y-6.6)**2+.10*(6.9-y)*.3),y,z)
        for z0,z1 in((-1.75,-.55),(-.55,.65)):
            m.quad(V(0,8.12,z0),V(0,8.12,z1),P_(7.3,z1),P_(7.3,z0),co*1.15,'corpo');m.quad(P_(7.3,z0),P_(7.3,z1),P_(5.5,z1),P_(5.5,z0),co,'corpo');m.quad(P_(5.5,z0),P_(5.5,z1),P_(5.25,z1)+[s*.03,0,0],P_(5.25,z0)+[s*.03,0,0],ou,'corpo')
            for i in range(4): z=z0+(z1-z0)*(i+.5)/4;m.tri(P_(5.25,z-.13),P_(5.25,z+.13),P_(4.85,z),ou*.9,'corpo')
        for z in(-1.80,.70): m.quad(P_(7.3,z-.10)+[s*.03,0,0],P_(7.3,z+.10)+[s*.03,0,0],P_(5.25,z+.10)+[s*.03,0,0],P_(5.25,z-.10)+[s*.03,0,0],ou,'corpo')
        c=P_(6.4,-.55)+[s*.06,0,0]
        for i in range(8):
            a=math.pi*i/4;g=lambda r,q:c+V(0,r*math.sin(q),r*math.cos(q));m.tri(g(.26,a-.3),g(.26,a+.3),g(.52,a),ou*1.1,'corpo');m.tri(c+[s*.03,0,0],g(.28,a-.4),g(.28,a+.4),ou*1.2,'corpo')
        box(m,(s*1.72,5.2,.05),(.08,1.5,.14),'corpo',srgb('#4a2a1c'));lathe(m,[(-.05,.22),(.05,.22)],'corpo',srgb('#a59a92'),(s*1.74,4.45,.05),rot('z',90),seg=8)
        for a,b in((V(s*.56,9.9,5.8),V(s*.80,10.85,4.35)),(V(s*.80,10.85,4.35),V(0,11.3,4.4))): d=b-a;box(m,(a+b)/2+[s*.03,0,0],(.07,np.linalg.norm(d),.16),'cab',co*.9,align(V(0,1,0),d))
        lathe(m,[(-.05,.15),(.05,.15)],'cab',ou,(s*.56,9.66,6.05),rot('z',90),seg=8)
    lathe(m,[(-.08,.62),(.10,.60)],'cab',co*.9,(0,9.80,5.95),rot('x',64),seg=8,sz=1.08,cap=(0,0))
    box(m,(0,8.20,-.55),(1.5,.30,2.3),'corpo',srgb('#5a3322'),tap=(.8,.95));box(m,(0,8.55,.62),(.9,.75,.30),'corpo',srgb('#6b3f28'),rot('x',-14),(.6,.8));box(m,(0,8.60,-1.72),(1.4,.75,.28),'corpo',srgb('#6b3f28'),rot('x',16),(.7,.8))
    T,C,E=static(m);return T,C,np.array(m.j),E
def _fios(W,t,vento=.3):
    """crina e rabo, que balancam com o vento"""
    m=M();c=[srgb(CC['crina']),srgb(CC['crina2'])];don.rng=np.random.default_rng(3);g=lambda j,p:W[j][0]@V(*p)+W[j][1]
    for i in range(11):
        k=i/10;j='pesc' if k<.55 else 'nuca' if k<.93 else 'cab';a=mix((0,8.0,1.35),(0,9.75,2.85),k/.55) if k<.55 else mix((0,9.75,2.85),(0,11.35,3.95),(k-.55)/.45);o=g(j,a);w=vento*(1.1*math.sin(t*5.2-i*.6)+.6)
        for s in(-1,1): L_=1.55-.35*abs(k-.4);e=g(j,a+[s*(.75+.1*math.sin(i*2.1)),-L_*.62,-.55]);spike(m,o,e+V(s*.10*w,.55*w,-.8*w),.42,'x',c[(i+(s>0))%2],4,.45)
    f=g('cab',(0,11.4,4.35));[spike(m,f,g('cab',(x,10.72+.1*abs(x)*3,5.40))+V(.12*math.sin(t*4+x*3),0,0),.26,'x',c[i%2],4,.5) for i,x in enumerate((-.28,.02,.30))]
    P_=[g('r1',(0,7.25,-3.3)),g('r1',(0,6.5,-4.45)),g('r2',(0,5.0,-5.1)),g('r3',(0,2.9,-5.4))];ro=lambda k:.22*vento*4*math.sin(t*3.4-k*1.4)*k
    for i,w in enumerate((.32,.52,.55)): a=P_[i]+[ro(i/3),0,0];b=P_[i+1]+[ro((i+1)/3),0,0];d=b-a;lathe(m,[(-.05,w),(np.linalg.norm(d)*.6,(.52,.58,.40)[i]),(np.linalg.norm(d)+.1,(.52,.55,.03)[i])],'x',c[i%2],a,align(V(0,1,0),d),seg=6)
    return static(m)
def cavalo(pose,o=(0,0,0),yaw=0,t=0,s=1.,vento=.3,R=None,triste=0):
    """o cavalo inteiro. I_['g'](junta, ponto) leva um ponto dele para o mundo; I_['R'](junta) e o giro. triste: orelhas e cabeca baixas"""
    T,C,Jn,E=_cavalo();p=dict(pose)
    if triste: q=lambda j,d:tuple(V(*p.get(j,(0,0,0)))+V(*d)*triste);p.update(pesc=q('pesc',(16,0,0)),cab=q('cab',(12,0,0)),orL=q('orL',(-30,0,-25)),orR=q('orR',(-30,0,25)))
    W=mats_b(p,JC);Rm=rot('y',yaw)@(np.eye(3) if R is None else R);O=V(*o);q=np.empty_like(T)
    for j in JC:
        i=Jn==j
        if i.any(): q[i]=T[i]@W[j][0].T+W[j][1]
    c=_fios(W,t,vento);r=join((q,C,E),c);f=lambda p:np.asarray(p,float)@Rm.T*s+O;return (f(r[0]),r[1],r[2]),{'W':W,'f':f,'g':lambda j,p:f(W[j][0]@V(*p)+W[j][1]),'R':lambda j:Rm@W[j][0],'s':s}
def c_pe(t,**k):
    b=math.sin(t*1.7);d={'peito':(1.2*b,0,0),'pesc':(3+2.5*math.sin(t*.9),5*math.sin(t*.6),0),'nuca':(4,2*math.sin(t*.6),0),'cab':(8+3*math.sin(t*1.1),0,0),'orL':(8*math.sin(t*2.3),0,-6*max(0,math.sin(t*1.3))),'orR':(-6*math.sin(t*1.9),0,7*max(0,math.sin(t*1.7+1))),'r1':(4*math.sin(t*1.1),9*math.sin(t*1.6),0),'tR':(-4,0,0),'tr':(8,0,0),'tpR':(-6,0,0)};d.update(k);return d
def c_passo(f,am=1.,manca=0,**k):
    """andando; f = fase. manca 0..1: poupa a pata da frente direita e balanca a cabeca"""
    S=lambda a:math.sin(f+a);U=lambda a:max(0,math.cos(f+a));A=dict(dL=0.,tR=.9,dR=math.pi,tL=math.pi+.9);d={'corpo':(1.2*am*math.sin(2*f),0,1.6*am*math.sin(f)),'o':(0,-.10*am*abs(math.cos(f)),0),'pesc':(6+5*am*math.sin(2*f+.6),3*math.sin(f),0),'nuca':(3,0,0),'cab':(8-4*am*math.sin(2*f+.6),0,0),'r1':(6,10*math.sin(f),0),'r2':(4,8*math.sin(f-.7),0)}
    for n,a in A.items(): fr=n[0]=='d';d[n]=(-24*am*S(a)*(1 if fr else .95),0,0);d[n[0]+n[1].lower()]=((44 if fr else -8)*am*U(a)*(1 if fr else 0)+(26*am*U(a) if not fr else 0)+2,0,0);d[n[0]+'p'+n[1]]=((30 if fr else 24)*am*U(a),0,0)
    if manca:
        h=max(0,math.sin(f+math.pi));d['dR']=(-12*S(math.pi)*am-10*manca,0,0);d['dr']=(30*manca+24*U(math.pi)*am,0,0);d['dpR']=(26*manca,0,0);d['o']=(0,-.46*manca*h-.06,0);d['corpo']=(5*manca*h,0,2.2*math.sin(f));x=d['pesc'];d['pesc']=(x[0]+14*manca*(1-1.7*max(0,math.sin(f))),x[1],0)
    d.update(k);return d
def c_galope(f,am=1.,t=0,**k):
    """galope: as de tras empurram, voa encolhido, as da frente puxam"""
    s,c=math.sin(f),math.cos(f);g=lambda a:math.sin(f+a);h=lambda a:max(0,math.cos(f+a));d={'o':(0,.75*am*max(0,s)-.15,0),'corpo':(-7*am*c,0,0),'anca':(-9*am*s,0,0),'peito':(7*am*s,0,0),'pesc':(14+9*am*c,0,0),'nuca':(8,0,0),'cab':(-4-6*am*c,0,0),'orL':(-34*am,0,0),'orR':(-34*am,0,0),'r1':(54*am+8*s,6*math.sin(f*.5),0),'r2':(24*am,0,0),'r3':(12*am,0,0),
     'dL':(-50*am*g(0)-10,0,0),'dR':(-50*am*g(-.6)-10,0,0),'dl':(72*am*h(.5)+6,0,0),'dr':(72*am*h(-.1)+6,0,0),'dpL':(46*am*h(.5),0,0),'dpR':(46*am*h(-.1),0,0),'tL':(46*am*g(.5),0,0),'tR':(46*am*g(-.1),0,0),'tl':(48*am*h(.9)+4,0,0),'tr':(48*am*h(.3)+4,0,0),'tpL':(34*am*h(.9),0,0),'tpR':(34*am*h(.3),0,0)};d.update(k);return d
def c_lanca(k,**a):
    """para de repente e joga a garupa para cima. k 0..1, com o tranco em .45"""
    x=math.sin(min(1,max(0,k))*math.pi);d={'o':(0,.5*x,0),'corpo':(30*x,0,0),'anca':(8*x,0,0),'pesc':(26*x+4,0,0),'nuca':(10*x,0,0),'cab':(12*x,0,0),'dL':(-34*x-6,0,0),'dR':(-26*x-4,0,0),'dl':(4,0,0),'dr':(6,0,0),'tL':(52*x,0,0),'tR':(44*x,0,0),'tl':(30*x,0,0),'tr':(36*x,0,0),'tpL':(30*x,0,0),'tpR':(30*x,0,0),'r1':(50*x,0,0),'r2':(30*x,0,0),'orL':(-30,0,0),'orR':(-30,0,0)};d.update(a);return d
def montado(t,bate=0,**k):
    """pose de quem esta na sela; bate = sobe e desce com o passo"""
    d={'bob':.14*bate,'spine':(5+3*bate,0,0),'head':(-3-2*bate+2*math.sin(t*1.1),6*math.sin(t*.7),0),'thighL':(-62,0,30),'thighR':(-62,0,-30),'shinL':(58,0,-8),'shinR':(58,0,8),'footL':(-10,0,0),'footR':(-10,0,0),'armL':(-26,0,6),'armR':(-26,0,-6),'foreL':(-52,0,-12),'foreR':(-52,0,12)};d.update(k);return d
def na_sela(q3,Ic,s=1.,dy=0,giro=0,dz=0):
    """poe a malha do Donecker (na origem, pose montado) em cima do cavalo; Ic e o dict que cavalo() devolve"""
    R=Ic['R']('corpo')@rot('y',giro);o=Ic['g']('corpo',SELA);return (q3[0]-V(0,4.15-dy,-.1-dz))*s*Ic['s']@R.T+o,q3[1],q3[2]
def sela_mundo(p,Ic,s=1.,dy=0,dz=0): return (V(*p)-V(0,4.15-dy,-.1-dz))*s*Ic['s']@Ic['R']('corpo').T+Ic['g']('corpo',SELA)   # um ponto do Donecker montado, no mundo
def tira(P,w=.10,c='#b8743a',e=None):
    """fita de couro que passa pelos pontos P (redea)"""
    m=M();c=srgb(c)
    for i in range(len(P)-1):
        d=V(*P[i+1])-V(*P[i]);L=np.linalg.norm(d)
        if L>1e-4: box(m,(V(*P[i])+V(*P[i+1]))/2,(w,L+w*.6,w*1.5),'x',c*(1+.12*(i%2)),align(V(0,1,0),d))
    return static(m) if m.t else None
def redeas(Ic,maos_,t,folga=.5,w=.11):
    """das argolas da boca ate cada mao (pontos no mundo)"""
    L=[]
    for s,h in zip((1,-1),maos_):
        a=Ic['g']('cab',(s*.62,9.64,6.05));b=V(*h);n=9;L.append(tira([a+(b-a)*i/n-[0,folga*4*(i/n)*(1-i/n)*(1+.15*math.sin(t*4+i)),0] for i in range(n+1)],w*Ic['s']))
    return join(*L)
def passaro(o,t,voa=1.,yaw=0,s=1.,cor='#efe6d6',bico='#c98a3a',olho='#1a1416'):
    """passarinho: voa=1 bate asas, 0 pousado. Preto e maior, vira corvo"""
    m=M();c=srgb(cor);b=srgb(bico);elipsoide(m,(0,.45,0),(.34,.34,.55),'x',c,4,7);elipsoide(m,(0,.86,.42),(.25,.25,.27),'x',c,4,6);spike(m,(0,.84,.62),(0,.80,.98),.10,'x',b,4,.6);m.tri(V(-.18,.5,-.4),V(.18,.5,-.4),V(0,.55,-1.15),c*.8,'x')
    for s_ in(-1,1):
        w=voa*(.75*math.sin(t*22));box(m,(s_*.13,.93,.60),(.05,.08,.06),'x',srgb(olho));e_=V(s_*(.35+1.25*voa),.5+w*1.1+.05,-.25*voa-.35*(1-voa));m.tri(V(s_*.25,.62,.30),V(s_*.25,.55,-.45),e_,c*.9,'x');m.tri(V(s_*.25,.62,.30),e_,V(s_*(.25+.7*voa),.6+w*.4,.28*voa),c,'x')
    return put(static(m),o,yaw,s)
# ---------- o porquinho: comer e o que ele faz. O resto (poses, caras) vem da raposinha: bicho('porco',b_senta(t),'feliz',...)
@unico
def prato(cor='#5f86a8',cheio=1.):
    """pratinho de racao, com a boca para cima e a base em y=0 (raio 1.0)"""
    m=M();c=srgb(cor);lathe(m,[(0,.72),(.10,.80),(.42,1.0),(.46,.94),(.20,.70)],'x',c,seg=14,cap=(1,0),cols=[c*.7,c,c*1.4,c*.8]);r=don.rng
    if cheio>.02:
        lathe(m,[(.20,.72),(.20+.30*cheio,.66),(.24+.46*cheio,.18)],'x',srgb('#9a6a3a'),seg=9)
        for i in range(int(34*cheio)): a,d=r.uniform(0,6.28),.72*r.random()**.6;box(m,(d*math.sin(a),.28+.42*cheio*(1-d*.8),d*math.cos(a)),(.17,.12,.17),'x',srgb(('#c08a4a','#a87038','#8a5428')[i%3]),eul(*r.uniform(0,90,3)))
    return static(m)
def racao(a,b,t,k=1.,n=26,larg=.35,seed=0):
    """racao caindo de a ate b, em fio continuo. k 0..1: forca do fio"""
    if k<=.02: return None
    a,b=np.array(a,float),np.array(b,float);r=np.random.default_rng(seed);m=M()
    for i in range(int(n*k)): f=(t*2.1+r.random())%1;q=a+(b-a)*f**1.6+np.array([r.normal(0,larg*.5),0,r.normal(0,larg*.5)])*(.4+.6*f);box(m,q,(.19,.15,.19),'x',srgb(('#c08a4a','#a87038','#d8a868')[i%3]),eul(t*300+i*40,i*70,0))
    return static(m)
def come(t,k=1.,vel=8.5,**a):
    """pose e cara de quem mastiga: b,e=come(t); bicho('porco',b,e,...). k 0..1: 0 para no meio da mordida. Cabeca no prato: come(t,baixo=1.)"""
    bx=a.pop('baixo',0.);f=a.pop('cara','neutro');p=a.pop('pose',None) or b_pe(t);s=math.sin(t*vel);p=dict(p);c=p.get('cab',(0,0,0));p['cab']=(c[0]+(2.5*s)*k+48*bx+4*bx*math.sin(t*5)*k,c[1]*(1-bx),c[2]+1.5*math.sin(t*vel*.5)*k);p['boca']=(0,7*math.cos(t*vel)*k,0)
    if bx: p['peito']=(16*bx,0,0);p['corpo']=(5*bx,0,0)
    e=eb('carinho' if bx>.45 and f=='neutro' else f);e['inc']=-.10 if e['pal']<.5 else e['inc'];e['pal']=e['pal'] if bx>.45 else min(e['pal'],.10);e['ab']=max(0,.20+.24*s)*k+.10*(1-k);return {**p,**a},e
# ---- o grilo de cartola (nasceu no video da jogadora que venceu com a mente)
@unico
def _grilo():
    m=M();v=srgb('#7da83c');e=v*.62;b=srgb('#dfe39a');K={}
    elipsoide(m,(0,2.2,-.5),(1.0,1.05,1.9),'x',v,6,10,rot('x',-18),cor=lambda x,y,z:b if y<-.35 else v*(1.12 if int(z*6)%2 else .92));box(m,(0,3.1,-1.3),(1.5,.16,2.9),'x',v*.8,rot('x',-16));K['corpo']=static(m)
    m=M();elipsoide(m,(0,0,.2),(1.15,1.05,1.0),'x',v*1.08,6,11)
    for s in(-1,1): elipsoide(m,(s*.60,.22,.88),(.42,.50,.30),'x',srgb('#fbf6e8'),5,9);elipsoide(m,(s*.56,.20,1.14),(.20,.27,.12),'x',srgb('#1c1512'),4,7);box(m,(s*.60,.86,.92),(.62,.13,.16),'x',e,rot('z',s*-10))
    m.quad(V(-.42,-.42,1.16),V(.42,-.42,1.16),V(.26,-.66,1.10),V(-.26,-.66,1.10),srgb('#5a2320'),'x');[box(m,(s*.10,-.46,1.19),(.17,.12,.05),'x',srgb('#fff6e2')) for s in(-1,1)]
    p=srgb('#26222e');lathe(m,[(0,1.35),(.12,1.30),(.13,.86),(1.6,.95),(1.68,.80)],'x',p,(0,.86,.0),rot('x',-8)@rot('z',7),seg=13);lathe(m,[(.14,.89),(.46,.91)],'x',srgb('#b3322c'),(0,.86,0),rot('x',-8)@rot('z',7),seg=13,cap=(0,0));K['cab']=static(m)
    m=M();c=srgb('#e8a888')   # a orelha, que nao devia existir
    for z0,z1,k,w in((-.12,.0,v,1.),(.0,.05,c,.68)): P=[V(0,0,0),V(.46,.55,0),V(.62,1.35,0),V(.40,2.1,0),V(.0,2.5,0),V(-.34,2.0,0),V(-.40,1.2,0),V(-.28,.5,0)];q=V(.08,1.2,0);R=[q+(p-q)*w for p in P];[(m.tri(q+V(0,0,z1),R[i]+V(0,0,z1),R[(i+1)%8]+V(0,0,z1),k,'x'),m.tri(q+V(0,0,z0),R[(i+1)%8]+V(0,0,z0),R[i]+V(0,0,z0),k*.8,'x'),m.quad(R[i]+V(0,0,z0),R[(i+1)%8]+V(0,0,z0),R[(i+1)%8]+V(0,0,z1),R[i]+V(0,0,z1),k*.7,'x')) for i in range(8)]
    K['orelha']=static(m);m=M();lathe(m,[(0,.42),(1.4,.34),(2.8,.16)],'x',v*.92,seg=7);K['coxa']=static(m);m=M();lathe(m,[(0,.15),(3.0,.10)],'x',e,seg=5);box(m,(0,3.0,.32),(.34,.16,.9),'x',e);K['canela']=static(m);m=M();lathe(m,[(0,.13),(1.5,.09)],'x',e,seg=5);K['mao']=static(m)
    m=M();[m.tri(V(0,0,0),V(s*.75,.42,0),V(s*.75,-.42,0),srgb('#c23a2e'),'x') or m.tri(V(0,0,0),V(s*.75,-.42,0),V(s*.75,.42,0),srgb('#c23a2e'),'x') for s in(-1,1)];K['gravata']=static(m);return K
def grilo(t=0,o=(0,0,0),yaw=0,s=1.,pulo=0.,orelha=0.,cab=(0,0,0),R=None):
    """grilo de cartola e gravata, com orelhas enormes. 6 de altura, frente +z. pulo 0..1: pernas encolhidas (0) a esticadas (1); orelha: graus que elas abanam"""
    K=_grilo();y=.9*pulo;L=[put(K['corpo'],(0,y,0))];Rh=eul(*cab);pc=V(0,3.75+y,.95);L.append((K['cab'][0]@Rh.T+pc,K['cab'][1],K['cab'][2]));L.append(put(K['gravata'],pc+V(0,-1.12,.86),0,.8))
    for l in(-1,1):
        q=K['orelha'];T=q[0]*[l,1,1];T=T if l>0 else T[:,::-1];L.append(((T@(rot('z',-l*(38+orelha))@rot('y',l*12)).T+V(l*.95,.35,.05))@Rh.T+pc,q[1],q[2]))
        jo=V(l*1.25,3.9-1.9*pulo+y,-1.9-.4*pulo);q0=V(l*.75,2.0+y,-.4);d=jo-q0;n=np.linalg.norm(d);c=K['coxa'];L.append(((c[0]*[1,n/2.8,1])@align(V(0,1,0),d).T+q0,c[1],c[2]));pe=V(l*1.5,.1,-.9-1.6*pulo);d=pe-jo;n=np.linalg.norm(d);c=K['canela'];L.append(((c[0]*[1,n/3.0,1])@align(V(0,1,0),d).T+jo,c[1],c[2]))
        for z,f in((.55,0),(.1,2)): q0=V(l*.7,1.75+y,z);pe=V(l*(1.35+.2*math.sin(t*9+f+l)*(z>.3)),(.9 if z>.3 else .05)+y*(z>.3),z+.65+.25*math.sin(t*9+f));d=pe-q0;c=K['mao'];L.append(((c[0]*[1,np.linalg.norm(d)/1.5,1])@align(V(0,1,0),d).T+q0,c[1],c[2]))
        a=pc+Rh@V(l*.35,.72,.75);P=[a+V(l*(.35*k+.5*k*k),1.6*k-.5*k*k,.9*k+.12*math.sin(t*7+l)*k) for k in(0,.33,.66,1)];m=M();[box(m,(p+q)/2,(.07,np.linalg.norm(q-p)+.03,.07),'x',srgb('#4c6a24'),align(V(0,1,0),q-p)) for p,q in zip(P,P[1:])];L.append(static(m))
    q=join(*L);return put(q,o,yaw,s) if R is None else put(q,o,0,s,R)
