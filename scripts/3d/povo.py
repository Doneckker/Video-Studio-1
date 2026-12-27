"""Gente dos videos 3D: moradores com rosto vivo, dedos, pernas, roupa e ritmo proprios; objetos de mao; e a fera das sombras.
Usam as mesmas juntas, poses e expressoes do Donecker (mats, idle, walk, stance, EX, MAOS). Desenho original."""
from pecas import *
from bichos import elipsoide
_t=lambda pele,cabelo,cor,cab=None,chap=None,barba=None,roupa='casaco',larg=1.,alt=1.,iris='#5a4030',olho=.84,nariz=.26:dict(pele=pele,cabelo=cabelo,cor=cor,cab=cab,chap=chap,barba=barba,roupa=roupa,larg=larg,alt=alt,iris=iris,olho=olho,nariz=nariz)
# pele, cabelo, (roupa, camisa, calca/saia, detalhe)
TIPOS=dict(
 bone=_t('#c08e6c','#3b2a22',('#5a4a3c','#8f8470','#3a3430','#6b3f2c'),'curto','bone','bigode','colete',1.08,1.05),
 velho=_t('#c79c80','#a9a196',('#4d4a44','#7e7464','#38332f','#5d5140'),'careca',None,'longa','casaco',.96,1.0,'#5f6a70',.76,.36),
 mulher=_t('#cfa184','#5a3626',('#5e3f3a','#a3937c','#4a3a38','#7a6a58'),'coque',None,None,'vestido',.94,1.0,'#4f5a3c',.92,.18),
 jovem=_t('#b98260','#6a3f22',('#4b5048','#8a7f6c','#40382f','#55402e'),'baguncado',None,None,'colete',.92,1.0,'#6b4a26',.95,.2),
 aba=_t('#b98a6a','#2c2320',('#3f3d48','#77706a','#2e2b30','#5a3a30'),'curto','aba','costeleta','casaco',1.04,1.1,'#4a4a52',.78,.32),
 touca=_t('#d3a88c','#7b5a3c',('#4e5358','#a59a86','#454046','#8b8272'),'curto','touca',None,'vestido',1.02,.96,'#4a5a68',.9,.2),
 ferreiro=_t('#a87450','#241a17',('#6a5340','#5e5348','#35302e','#3f2f26'),'curto','faixa','cheia','avental',1.25,1.08,'#4a2f1c',.76,.34),
 avo=_t('#c9a48c','#c2bbb0',('#54424c','#8c8078','#3f363c','#6f6470'),'coque','xale',None,'vestido',1.0,.9,'#6a7078',.74,.32),
 loiro=_t('#cf9f7e','#9c7a48',('#54503c','#8a8068','#3a342c','#6a4a30'),'baguncado','bone',None,'casaco',.98,1.04,'#4c6070',.88,.24),
 moca=_t('#8e5d42','#1f1715',('#6a5638','#a08c70','#4c4030','#7c4a34'),'longo',None,None,'vestido',.94,.98,'#3a2418',.95,.18),
 menina=_t('#dcae90','#8a6238',('#8a7f86','#c8bdb0','#77706c','#a88f7c'),'trancas',None,None,'vestido',.9,.62,'#5a4630',1.02,.13),
 pai=_t('#b4907a','#4a4340',('#2f2b30','#4a4348','#26232a','#4b3a2c'),'longo',None,'cheia','gola',1.2,1.22,'#6a5a3a',.80,.30),
 curandeira=_t('#d8b096','#6a5a48',('#b9ab92','#d8cbb0','#a89a82','#8a3a34'),'coque','xale',None,'vestido',.96,1.06,'#5a5a4a',.88,.2),
 mae=_t('#d6a88c','#4c3024',('#6b4650','#b5a596','#5a3c46','#8a7468'),'coque',None,None,'vestido',.92,1.0,'#5a4a38',.92,.18))
NOMES=list(TIPOS)
# gente do Japao antigo (nasceu no video do Sekiro): fora de NOMES para nao mudar as multidoes dos outros videos. escultor e emma sao NPCs do jogo: ver japao.py
TIPOS.update(escultor=_t('#b98a68','#8f8a80',('#5a4a3c','#8a7c68','#3c322a','#2e2622'),'juba',None,'longa','quimono',1.02,.98,'#4a3a2c',.80,.36),
 emma=_t('#dcb79e','#1f1b22',('#77806c','#ddd5c4','#cfc6b4','#6d4a3c'),'rabo',None,None,'quimono',.88,1.02,'#4a3a30',.92,.15),
 vendedor=_t('#c4936e','#2b2320',('#7a4a30','#b9a88a','#4a4650','#a89a80'),'curto','faixa','bigode','happi',1.08,1.0,'#3e2c20',.86,.28),
 velhinha=_t('#cfa88c','#c9c4bc',('#6e5a78','#cfc4b4','#5e4c68','#9a7a4a'),'coque',None,None,'quimono',.98,.84,'#5a5048',.70,.26))
TIPOS['escultor']['sem']='L';TIPOS['emma']['sob']=.45;TIPOS['velhinha']['sob']=.6   # a manga esquerda dele e vazia; sobrancelha mais fina nas duas
FONTE=dict(hp=lambda az,el,r=1.02:HC+HR*r*np.array([math.cos(math.radians(el))*math.sin(math.radians(az)),math.sin(math.radians(el)),math.cos(math.radians(el))*math.cos(math.radians(az))]))
@unico
def _corpo(nome):
    q=TIPOS[nome];m=M();c1,c2,c3,c4=[srgb(c) for c in q['cor']];pe,ca=srgb(q['pele']),srgb(q['cabelo']);w=q['larg'];bt=srgb('#2a211e') if q['roupa']!='quimono' else srgb(q['cor'][2 if nome=='emma' else 0])*.8;hp=FONTE['hp'];rp=q['roupa'];g=don.rng;sp=lambda v,p:math.copysign(abs(v)**p,v)
    # cabeca
    n,ns=8,14;G_=[[HC+HR*np.array([sp(math.cos(a),.87)*sp(math.sin(b),.87),sp(math.sin(a),.87),sp(math.cos(a),.87)*sp(math.cos(b),.87)]) for b in(2*math.pi*i/ns for i in range(ns))] for a in(-math.pi/2+math.pi*k/n for k in range(n+1))]
    for k in range(n):
        for i in range(ns): j=(i+1)%ns;m.quad(G_[k][i],G_[k][j],G_[k+1][j],G_[k+1][i],ca if q['cab']!='careca' and (G_[k][i][2]+G_[k+1][j][2])/2<-.25 and (G_[k][i][1]+G_[k+1][j][1])/2>7.15 else pe,'head',v=.012)
    lathe(m,[(6.3,.46),(7.2,.46)],'head',pe,seg=8)
    for s in(-1,1): lathe(m,[(-.09,.2),(0,.3),(.1,.2)],'head',pe,(s*1.27,7.82,0),rot('z',90),seg=7,sx=1.15)
    nz=q['nariz'];z0=fz(0,7.76)-.04;A,B,Cc,D_=np.array([0,7.98,z0+.02]),np.array([-.5*nz,7.62,z0]),np.array([.5*nz,7.62,z0]),np.array([0,7.64,z0+nz]);m.tri(A,B,D_,pe*.93,'head');m.tri(A,Cc,D_,pe*1.05,'head');m.tri(B,Cc,D_,pe*.72,'head')
    fio=lambda az,el,le,dr=0,ww=.33,r=1.12,cc=ca:spike(m,hp(az,el,1.03),hp(az+dr,el-le*52,r),ww,'head',cc,4,.45);cb=q['cab']
    if cb!='careca':
        lathe(m,[(-.25,1.25),(.45,1.2),(.85,.85),(1.12,.2)],'head',ca,(0,8.3,-.14),seg=12,cap=(0,1))
        for az in range(80,285,22): la=abs(math.sin(math.radians(az)))>.8;fio(az,30,1.0,0,.36,1.05 if la else 1.12);fio(az+8,0,.8 if cb!='longo' else 1.5,0,.36,1.03 if la else 1.14)
    else:
        for az in range(94,270,20): fio(az,2,.7,0,.30,1.05)
    if cb in('curto','baguncado','longo'):
        for az,el,le,dr in((-46,48,.62,-12),(-20,54,.55,-8),(8,54,.6,10),(34,50,.6,10),(58,40,.9,8),(-64,38,.9,-8)): fio(az,el,le*(1.15 if cb=='baguncado' else .9),dr*(1.6 if cb=='baguncado' else 1),.36)
    if cb=='baguncado' and not q['chap']:
        for i in range(11): a=g.uniform(0,360);b=hp(a,60,1.05);spike(m,b,b+np.array([.55*math.sin(math.radians(a)),g.uniform(.3,.8),.55*math.cos(math.radians(a))]),.3,'head',ca,4,.5)
    if cb in('coque','trancas'):
        for az,dr in((-30,-40),(30,40),(-8,-46),(8,46)): fio(az,60,.55,dr,.42,1.08)
    if cb=='coque': lathe(m,[(-.5,.2),(-.2,.55),(.2,.55),(.5,.2)],'head',ca,(0,9.25,-.62),rot('x',-30),seg=8)
    if cb=='trancas':
        for s in(-1,1):
            for k in range(4): lathe(m,[(-.24,.10),(0,.25),(.2,.12)],'head',ca if k<3 else srgb('#b9a98f'),(s*(1.22+.05*k),7.5-.42*k,-.05+.10*k),seg=6)
    if cb=='longo' and q['roupa']=='vestido':
        for s in(-1,1):
            for k in range(3): spike(m,(s*(1.05-.05*k),7.9,-.1-.35*k),(s*(1.25-.2*k),5.9,.1-.5*k),.4,'head',ca,4,.5)
    if cb=='juba':   # cabeleira grisalha ate os ombros, desgrenhada
        for i in range(30):
            a=math.radians(52+i*256/29);tr=1-abs(i-14.5)/14.5;y=8.75-.35*g.random();r1=g.uniform(1.42,1.78);p=np.array([1.05*math.sin(a),y,1.02*math.cos(a)-.05]);L_=g.uniform(1.9,2.6)+.5*tr;spike(m,p,(r1*math.sin(a)+g.uniform(-.18,.18),y-L_,r1*.92*math.cos(a)-.12-.25*tr),.38,'head',ca*g.uniform(.72,1.12),4,.55)
        for i in range(26): a=g.uniform(.9,5.4);p=np.array([.75*math.sin(a),9.12-.25*g.random(),.75*math.cos(a)-.12]);spike(m,p,p+np.array([.95*math.sin(a+g.uniform(-.5,.5)),g.uniform(-.85,.28),.95*math.cos(a)-.1]),.42,'head',ca*g.uniform(.8,1.2),4,.5)
        for az,le,dr in((-58,1.2,-4),(-38,.66,-16),(-17,.52,14),(4,.60,-10),(22,.50,14),(41,.70,10),(60,1.25,4)): fio(az,60,le,dr,.38,1.13,ca*g.uniform(.85,1.12))
    if cb=='rabo':   # preso atras com fita, com duas mechas dos lados do rosto
        for az,el,le,dr in((-88,56,1.5,2),(-72,58,1.45,0),(-58,62,1.12,-6),(-42,62,.92,-12),(-26,62,.72,-18),(-10,62,.56,-18),(6,62,.50,22),(18,62,.66,20),(32,62,.84,16),(46,62,.98,10),(60,62,1.2,6),(74,58,1.45,0),(90,56,1.5,-2)): fio(az,el,le,dr,.42,1.10)
        for s in(-1,1): spike(m,(s*1.10,8.45,.62),(s*1.16,6.35,.92),.17,'head',ca,4,.6);spike(m,(s*1.06,8.55,.42),(s*1.20,7.0,.70),.20,'head',ca*1.2,4,.6)
        lathe(m,[(-.16,.30),(.16,.30)],'head',c4*1.7,(0,8.72,-1.28),rot('x',62),seg=7)
        for i,(x,l) in enumerate(((-.16,2.6),(.0,3.1),(.16,2.7),(-.05,2.2))): spike(m,(x,8.62,-1.40-.05*i),(x*2.2,8.6-l,-1.75-.10*i),.30,'head',ca*(1+.12*(i%2)),5,.7)
    bb=q['barba']
    if bb in('cheia','longa'):
        L=1.0 if bb=='longa' else .5
        for x in np.linspace(-1,1,9): x_=x*.96;y=7.02+.42*abs(x)**2;z=fz(x_,max(7.05,y));spike(m,(x_,y+.10,z-.04),(x_*(.55 if bb=='longa' else .9),y-L*(1.15-.5*abs(x)),z+.12),.25,'head',ca*(1+.1*(-1)**int(4*x)),4,.6)
    if bb in('bigode','longa','cheia'):
        for s in(-1,1): spike(m,(s*.03,7.60,fz(0,7.6)+.07),(s*.56,7.44,fz(.5,7.44)+.10),.10,'head',ca,4,.7)
    if bb in('costeleta','cheia'):
        for s in(-1,1): spike(m,(s*1.08,7.95,.42),(s*.92,7.12,.72),.24,'head',ca,4,.6)
    ch=q['chap'];o=(0,8.62,-.03);R=rot('x',-8);cc=c4
    if ch=='bone': lathe(m,[(-.12,1.24),(.08,1.46),(.38,1.36),(.62,.7),(.66,.05)],'hat',cc,o,R,seg=11);box(m,np.array(o)+R@np.array([0,-.02,1.42]),(1.5,.10,.75),'hat',cc*.75,R@rot('x',14),(.72,1))
    if ch=='aba': lathe(m,[(-.10,1.78),(.02,1.86),(.09,1.74),(.13,1.14),(.75,1.02),(.98,.8),(.88,.05)],'hat',cc*.8,o,R@rot('z',4),seg=12);lathe(m,[(.12,1.17),(.34,1.15)],'hat',cc*.45,o,R@rot('z',4),seg=12,cap=(0,0))
    if ch=='touca':
        lathe(m,[(-.05,1.34),(.45,1.38),(.85,1.1),(1.05,.3)],'hat',c2,(0,8.3,-.16),rot('x',-10),seg=12)
        for i in range(13): a=-78+13*i;p0,p1=hp(a,46,1.05),hp(a+13,46,1.05);m.quad(p0,p1,p1*[1.12,1,1]+[0,.32,.18],p0*[1.12,1,1]+[0,.32,.18],c2*(1.08 if i%2 else .92),'hat')
    if ch=='faixa': lathe(m,[(-.12,1.26),(.18,1.24)],'hat',c4*1.6,(0,8.45,-.05),rot('x',-6),seg=12,cap=(0,0));spike(m,(.3,8.5,-1.2),(.7,7.5,-1.7),.2,'hat',c4*1.6)
    if ch=='xale':
        for i in range(8):
            a,b=math.radians(52+i*32),math.radians(84+i*32);P_=lambda r,h,a:np.array([r*math.sin(a),h,r*math.cos(a)-.08]);V=[(1.55,6.7),(1.50,8.5),(1.22,9.35)]
            for (r0,h0),(r1,h1) in zip(V,V[1:]): m.quad(P_(r0,h0,a),P_(r0,h0,b),P_(r1,h1,b),P_(r1,h1,a),c1*.95,'head')
            m.tri(P_(1.22,9.35,a),P_(1.22,9.35,b),np.array([0,9.85,-.3]),c1*1.0,'head')
        P_=lambda r,h,a:np.array([r*math.sin(a),h,r*math.cos(a)-.08]);A,B=math.radians(52),math.radians(-52);m.tri(P_(1.22,9.35,A),P_(1.22,9.35,B),np.array([0,9.85,-.3]),c1,'head');m.quad(P_(1.5,8.5,A),np.array([.55,9.0,1.28]),np.array([.3,9.45,.9]),P_(1.22,9.35,A),c1*1.08,'head');m.quad(P_(1.5,8.5,B),np.array([-.55,9.0,1.28]),np.array([-.3,9.45,.9]),P_(1.22,9.35,B),c1*1.08,'head');m.quad(np.array([-.55,9.0,1.28]),np.array([.55,9.0,1.28]),np.array([.3,9.45,.9]),np.array([-.3,9.45,.9]),c1*1.12,'head')
    # tronco
    ve=rp=='vestido';lathe(m,[(4.45,.86*w),(5.0,.88*w),(5.8,1.05*w),(6.35,1.08*w),(6.78,.6)],'spine',c1,seg=10,sz=.78)
    f=lambda x,y,z=0:np.array([x*w,y,(.86-.10*abs(x))*w*(.92 if y<5.2 else 1.0)+z])
    if rp in('casaco','colete','avental'):
        m.quad(f(-.30,6.6,-.05),f(.30,6.6,-.05),f(.12,5.0,.05),f(-.12,5.0,.05),c2,'spine')
        for s in(-1,1): m.quad(f(s*.12,6.72,-.02),f(s*.62,6.62,-.10),f(s*.52,5.7,.03),f(s*.10,5.0,.10),c1*1.25,'spine')
        for k in range(3): box(m,f(.24,4.75+.34*k,.10),(.10,.10,.06),'spine',c4*1.4)
    lathe(m,[(4.42,.92*w),(4.68,.92*w)],'spine',c4*.8,seg=10,sz=.80)
    if rp=='avental':
        ap=srgb('#5d4c3e');m.quad(f(-.62,6.0,.03),f(.62,6.0,.03),f(.75,4.6,.12),f(-.75,4.6,.12),ap,'spine');m.quad(np.array([-.78*w,4.55,.92*w]),np.array([.78*w,4.55,.92*w]),np.array([.9*w,2.3,1.02*w]),np.array([-.9*w,2.3,1.02*w]),ap,'hips')
    if rp=='gola':   # gola alta que esconde o rosto abaixo dos olhos
        for i in range(11):
            a,b=math.radians(-150+i*30),math.radians(-120+i*30)
            if i==5: continue
            P_=lambda r,h,a:np.array([r*math.sin(a),h,.95*r*math.cos(a)]);hh=8.0-.35*(abs(math.cos((a+b)/2)-1)>1.2);m.quad(P_(1.05*w,6.35,a),P_(1.05*w,6.35,b),P_(1.52*w,hh,b),P_(1.52*w,hh,a),c1*(1.25 if i%2 else 1.05),'spine')
        for z,y0,k in((1.78,7.92,1.15),): m.quad(np.array([-.98,y0-.10,z]),np.array([.98,y0,z]),np.array([.62,6.3,1.30]),np.array([-.62,6.3,1.30]),c1*k,'spine')
        for s in(-1,1): lathe(m,[(-.35,.85),(.1,.95),(.45,.5),(.5,.1)],'spine',c1*1.15,(s*1.25*w,6.35,-.05),rot('z',-s*20),seg=7)
        box(m,f(0,5.5,.1),(.16,1.9,.06),'spine',c4);box(m,f(0,4.55,.06),(.42,.36,.10),'spine',srgb('#8a7a58'))
    if ve:   # xale ou gola clara
        lathe(m,[(6.25,1.2*w),(6.5,1.18*w),(6.9,.72)],'spine',c4 if q['chap']!='xale' else c1*.9,seg=10,sz=.84,cap=(0,0));m.tri(f(-.5,6.3,.18),f(.5,6.3,.18),f(0,5.5,.22),c4,'spine')
    jp=rp in('quimono','happi')
    if jp:   # gola cruzada (a esquerda por cima), faixa larga na cintura
        F=lambda x,y,z:np.array([x*w,y,z*w]);lathe(m,[(6.05,1.10*w),(6.45,1.02*w),(6.86,.66)],'spine',c1*1.06,seg=10,sz=.84,cap=(0,0))
        for s,z,k in((-1,.0,.82),(1,.07,1.)):
            for a,b_,cc,dz in((.17,.36,c2,.05),(.36,.60,c1*1.28*k,.0)): m.quad(F(s*a,6.80,.64+z+dz),F(s*b_,6.74,.56+z+dz),F(-s*(.62-b_),5.12,.86+z+dz),F(-s*(.62-a+.12),5.12,.84+z+dz),cc*k,'spine')
        lathe(m,[(4.42,.98*w),(5.18,.97*w)],'spine',c4,seg=11,sz=.84,cap=(0,0));lathe(m,[(4.72,1.0*w),(4.88,1.0*w)],'spine',c4*.55,seg=11,sz=.86,cap=(0,0))
        if rp=='quimono' and not bb: box(m,(0,4.86,-.98*w),(1.05,.95,.34),'spine',c4*1.15,tap=(1.1,1))   # laco atras, nas mulheres
    # saia, casaco comprido ou calca
    if rp=='quimono':
        lathe(m,[(.14,1.32*w),(1.6,1.24*w),(3.4,1.14*w),(4.55,.92*w)],'hips',c3 if nome=='emma' else c1*.94,seg=12,sz=.86)
        m.quad(np.array([-.30,4.5,.80*w]),np.array([.42,4.5,.80*w]),np.array([.62,.16,1.13*w]),np.array([.16,.16,1.15*w]),(c3*.86 if nome=='emma' else c1*.62),'hips')
        if nome=='emma':   # haori: casaco aberto por cima do quimono claro
            for i in range(11):
                a,b_=math.radians(34+i*292/11),math.radians(34+(i+1)*292/11);P_=lambda r,h,a:np.array([r*w*math.sin(a),h,.88*r*w*math.cos(a)]);m.quad(P_(1.46,1.7,a),P_(1.46,1.7,b_),P_(1.10,4.7,b_),P_(1.10,4.7,a),c1*(.92 if i%2 else 1.08),'hips');m.quad(P_(1.10,4.6,a),P_(1.10,4.6,b_),P_(1.18,6.3,b_),P_(1.18,6.3,a),c1*(.95 if i%2 else 1.05),'spine')
    elif rp=='happi':
        for i in range(12):
            a,b_=2*math.pi*(i+.5)/12,2*math.pi*(i+1.5)/12;P_=lambda r,h,a:np.array([r*w*math.sin(a),h,.86*r*w*math.cos(a)]);m.quad(P_(1.22,3.0,a),P_(1.22,3.0,b_),P_(.95,4.6,b_),P_(.95,4.6,a),c1*(.94 if i%2 else 1.05),'hips')
        lathe(m,[(3.02,1.24*w),(3.26,1.22*w)],'hips',c2,seg=12,sz=.88,cap=(0,0))
    elif ve:
        lathe(m,[(.12,1.72*w),(1.4,1.52*w),(3.2,1.16*w),(4.55,.86*w)],'hips',c3,seg=11,sz=.88);m.quad(np.array([-.55,4.5,.80*w]),np.array([.55,4.5,.80*w]),np.array([.85,1.0,1.42*w]),np.array([-.85,1.0,1.42*w]),c2*.95,'hips')
    elif rp in('casaco','gola'):
        y0=1.1 if rp=='gola' else 2.2
        for i in range(12):
            a,b=2*math.pi*(i+.5)/12,2*math.pi*(i+1.5)/12
            if abs(math.sin((a+b)/2))<.2 and math.cos((a+b)/2)>0: continue
            P_=lambda r,h,a:np.array([r*w*math.sin(a),h,.84*r*w*math.cos(a)]);dy=.28*((i%2)-.5) if rp=='gola' else 0;m.quad(P_(1.42,y0+dy,a),P_(1.42,y0-dy,b),P_(.94,4.6,b),P_(.94,4.6,a),c1*(.95 if i%2 else 1.05),'hips')
    else: lathe(m,[(3.75,.98*w),(4.55,.90*w)],'hips',c3,seg=10,sz=.82)
    lathe(m,[(3.9,.80*w),(4.5,.82*w)],'hips',c3*.8,seg=9,sz=.8)
    for s,N in((-1,'R'),(1,'L')):
        if jp and q.get('sem')==N:   # manga vazia, dobrada
            S=np.array([s*1.12,6.3,0]);Rz=rot('z',s*9);lathe(m,[(-2.35,.20),(-2.0,.46),(-1.0,.44*w),(-.1,.46*w),(.18,.22)],'arm'+N,c1,S,Rz,seg=7,sz=.62)
        x=s*.56*w;k=s*.62*w;lathe(m,[(2.5,.44),(3.2,.56),(4.35,.52)],'thigh'+N,c3,(x,0,0),seg=7);lathe(m,[(.75,.36),(2.0,.46),(2.62,.46)],'shin'+N,c3 if rp!='quimono' else bt,(k,0,0),seg=7);lathe(m,[(.2,.44),(1.5,.47)],'shin'+N,bt,(k,0,0),seg=7);box(m,(k,.24,.30),(.78,.46,1.5),'foot'+N,bt,tap=(.8,.72),shift=(0,-.14)) if not jp else (box(m,(k,.26,.12),(.56,.36,.98),'foot'+N,srgb('#b9b0a2'),tap=(.8,.72),shift=(0,-.1)),box(m,(k,.07,.14),(.66,.10,1.2),'foot'+N,srgb('#6a4a30')))
        Rz=rot('z',s*13);S=np.array([s*1.12,6.3,0]);at=lambda t:S+Rz@np.array([0,-t,0]);mg=c2 if rp in('colete','avental') else c1
        if jp:
            if q.get('sem')==N: continue
            lathe(m,[(-1.25,.44*w),(-.1,.47*w),(.18,.24)],'arm'+N,c1,S,Rz,seg=8);lathe(m,[(-.92,.66 if rp=='quimono' else .46),(-.25,.50*w),(.12,.40*w)],'fore'+N,c1,at(1.16),Rz,seg=8,sz=1.15,cap=(0,1));lathe(m,[(-.92,.68 if rp=='quimono' else .48),(-.78,.64 if rp=='quimono' else .46)],'fore'+N,c1*1.3,at(1.16),Rz,seg=8,sz=1.15,cap=(0,0));lathe(m,[(-1.12,.24),(-.3,.29)],'fore'+N,pe,at(1.16),Rz,seg=7);continue
        lathe(m,[(-1.3,.36*w),(-.1,.44*w),(.18,.22)],'arm'+N,mg,S,Rz,seg=7);lathe(m,[(-1.04,.33),(-.2,.40*w),(.05,.36*w)],'fore'+N,mg if rp!='avental' else pe,at(1.16),Rz,seg=7);lathe(m,[(-1.10,.37),(-.84,.39)],'fore'+N,c4 if rp!='avental' else srgb('#4a3528'),at(1.16),Rz,seg=7)
    for s,N in((-1,'R'),(1,'L')):
        if q.get('sem')==N: continue
        k=pe if rp!='gola' else srgb('#3a2e28')
        for _ in range(12): box(m,(0,0,0),(1,1,1),'hand'+N,k)
    T=np.array(m.t);j=np.array(m.j);k=np.isin(j,['head','hat']);pv=np.array([0,6.95,0]);T[k]=(T[k]-pv)*1.14+pv;return T,np.array(m.c),j,np.array(m.e,float)
def ritmo(nome,k=0): r=np.random.default_rng(crc32(f'{nome}{k}'.encode()));return r.uniform(.8,1.25),r.uniform(0,6.28)
def vive(nome,t,k=0,**p):
    """parado, mas vivo: respiracao, peso do corpo e cabeca no ritmo de cada um"""
    v,f=ritmo(nome,k);a=t*v+f;d=idle(a,hips=(0,4*math.sin(a*.6),2.2*math.sin(a*.9)),spine=(2+1.5*math.sin(a*1.3),-3*math.sin(a*.6),-2*math.sin(a*.9)));d.update(p);return d
def morador(nome,pose=None,face='neutro',move=(0,0,0),yaw=0,t=0,s=1.,k=0,maos=None,hand=None,pulso=None,obj=None,voz=0,fera=0,corpo=0,cor=None):
    """uma pessoa de TIPOS. k separa o ritmo de duas iguais; voz = boca aberta; fera 0..1 acende os olhos; corpo 0..1 faz crescer pelo, orelhas e garras
    obj=(objeto, mao, direcao do cabo[, deslize]) usa um item de OBJ. Devolve a malha e dict(W, g, ponta): g leva um ponto do boneco para o mundo"""
    q=TIPOS[nome];T,C,Jn,E=_corpo(nome);v,f=ritmo(nome,k);W=mats(vive(nome,t,k) if pose is None else pose,(0,0,0),yaw);S=s*q['alt'];I_={'W':W}
    for h in(() if not hand else (hand,) if isinstance(hand[0],str) else hand): reach(W,h[0],W['spine'][0]@np.array(h[1],float)+W['spine'][1])
    for n,x in(pulso or {}).items(): vira(W,n,*x)
    mp={n:dedos((maos.get(n) if isinstance(maos,dict) else maos) or 'solta',t*v,.55,f+i*2) for i,n in enumerate('LR')};L=[]
    if obj:
        for ob in((obj,) if isinstance(obj[0],str) else obj):
            n=ob[1];empunha(W,n,ob[2]);mp[n]=dedos('punho');c,B=palma(W,n,.12);R=align(np.array([0,1.,0]),W['root'][0]@(np.array(ob[2],float)/np.linalg.norm(ob[2])));o=c+R@np.array([0,ob[3] if len(ob)>3 else 0,0]);M_,pt=OBJ[ob[0]]();L.append(put(M_,o,R=R));I_['ponta']=o+R@np.array(pt,float)
    e=expr(face) if isinstance(face,str) else dict(face);e['olho']*=q['olho'];e['sob']=q.get('sob',1);c=(t*v+f)%(2.1+1.3*v);pk=max(0,1-abs(c-.3)/.09)
    if e['pal']<.9: e['pal']+=(1-e['pal'])*pk
    if fera: e['iris']*=1-.3*fera
    ir=srgb(q['iris'])*(1-fera)+srgb('#ffae1c')*fera;ft,fc=rosto(e,voz,.2,srgb(q['pele']),ir,srgb(q['cabelo'])*.8);fe=np.zeros(len(ft))
    if fera>.3: fe[np.abs(fc-ir).max(1)<1e-4]=2.4*fera
    o=np.empty_like(T)
    for j in J:
        i=Jn==j
        if i.any(): o[i]=(mao(1 if j=='handL' else -1,mp[j[-1]])[0] if j[:4]=='hand' else T[i])@W[j][0].T+W[j][1]
    W['maos']=mp;L=[(o,C,E),(ft@W['head'][0].T+W['head'][1],fc,fe)]+L
    if corpo>0: x=pelo(W,corpo,srgb(q['cabelo'])*.8);L.append(x)
    r=join(*L);mv=np.array(move,float);r=(r[0]*S+mv,r[1],r[2]);g=lambda p:np.array(p)*S+mv;I_['g']=g
    if 'ponta' in I_: I_['ponta']=g(I_['ponta'])
    if cor is not None: r=tint(r,cor[0],cor[1])
    return r,I_
# ---------- fera (desenho original): partes que crescem no corpo de qualquer um. Feita para ser vista em sombra
@unico
def _pelo():
    """espinhos (junta, base, ponta, grossura)"""
    L=[('head',(s*.80,8.95,-.25),(s*1.45,10.75,-.5),.66) for s in(-1,1)]+[('head',(0,7.75,.7),(0,7.35,3.0),.95),('head',(0,7.25,.6),(0,6.75,2.35),.52),('head',(-.2,7.45,2.3),(-.2,6.95,2.45),.13),('head',(.2,7.45,2.3),(.2,6.95,2.45),.13),('head',(0,7.1,1.8),(0,7.5,2.0),.12)]
    for i in range(9): a=math.radians(100+i*20);L.append(('head',(1.0*math.sin(a),8.4-.2*(i%2),1.0*math.cos(a)),(2.0*math.sin(a),7.0-.5*(i%2),2.1*math.cos(a)-.2),.5))
    for i in range(7): x=-1.05+.35*i;L.append(('spine',(x,6.7-.2*abs(x),-.55),(x*1.7,8.1-.9*abs(x),-2.0),.55))
    for i in range(6): L.append(('spine',((-1)**i*.45,6.2-.32*i,-.6),((-1)**i*.7,6.0-.32*i,-1.9),.42))
    for s,n in((1,'L'),(-1,'R')):
        Rz=rot('z',s*13)
        for i in range(4): b=np.array([s*1.12,6.3,0])+Rz@np.array([s*.2,-.1-.36*i,-.1]);L.append(('arm'+n,b,b+Rz@np.array([s*.85,-.55,-.3]),.46))
        for i in range(4): b=np.array([s*1.12,6.3,0])+Rz@np.array([s*.15,-1.2-.28*i,-.15]);L.append(('fore'+n,b,b+Rz@np.array([s*.75,-.75,-.45]),.42))
        for i in range(3): L.append(('shin'+n,(s*.75,2.5-.5*i,-.1),(s*1.4,1.7-.5*i,-.7),.45));L.append(('thigh'+n,(s*.8,4.1-.5*i,-.1),(s*1.5,3.4-.5*i,-.5),.45))
    return L
def pelo(W,k,cor=None,garra=1.):
    """malha das partes de fera no corpo W, crescidas k (0..1)"""
    m=M();c=srgb('#1a1310') if cor is None else cor;v=don.rng;don.rng=np.random.default_rng(3)
    for j,b,t,w in _pelo():
        R,o=W[j];b,t=np.array(b,float),np.array(t,float)
        if j=='head': pv=np.array([0,6.95,0]);b,t=(b-pv)*1.14+pv,(t-pv)*1.14+pv
        spike(m,R@b+o,R@(b+(t-b)*max(.02,k))+o,w*min(1,k*1.4),'x',c,5,.8)
    for n,s in(('L',1),('R',-1)):
        R,o=W['hand'+n]
        for p,d in mao(s,W['maos'][n])[1]: p,d=R@p+o,R@d;spike(m,p-d*.15,p+d*1.05*k*garra,.13*min(1,k*2),'x',c,4,1)
    don.rng=v;return static(m)
# ---------- objetos de mao: funcao -> (malha com o cabo em +y e a mao na origem, ponto util)
@unico
def tocha(): m=M();lathe(m,[(-1.5,.10),(1.3,.15)],'x','wood',seg=6);lathe(m,[(1.15,.18),(1.35,.32),(1.85,.34),(2.0,.2)],'x',srgb('#4a3426'),seg=7);return static(m),(0,1.95,0)
@unico
def forcado():
    m=M();lathe(m,[(-3.6,.10),(3.0,.10)],'x','wood',seg=6);k=srgb('#6f6a70');box(m,(0,3.05,0),(1.5,.16,.16),'x',k)
    for x in(-.68,0,.68): spike(m,(x,3.05,0),(x*1.08,5.0,.12),.10,'x',k,4,1)
    return static(m),(0,4.4,0)
@unico
def machado():
    m=M();lathe(m,[(-2.4,.13),(3.0,.13)],'x','wood',seg=6);k=srgb('#77737c');lathe(m,[(-2.6,.18),(-2.4,.18)],'x',k,seg=6)
    for z in(-1,1): P_=[(.10,1.75),(.55,1.7),(1.75,1.05),(1.95,2.35),(1.6,3.35),(.5,2.75),(.10,2.75)];c=np.array([.9,2.2,z*.16]);[m.tri(c,np.array([*P_[i],z*.02 if 1<i<5 else z*.13]),np.array([*P_[(i+1)%7],z*.02 if 1<(i+1)%7<5 else z*.13]),k*(1.25 if i in(2,3) else .85),'x') for i in range(7)]
    box(m,(-.35,2.25,0),(.5,.7,.34),'x',k*.7);return static(m),(1.6,2.2,0)
@unico
def bengala(): m=M();lathe(m,[(-3.4,.09),(.2,.12)],'x','wood',seg=6);lathe(m,[(.1,.12),(.3,.22),(.5,.1)],'x',srgb('#6a5a44'),seg=6);return static(m),(0,-3.4,0)
@unico
def lampiao():
    m=M();k=srgb('#3a3230');lathe(m,[(-.35,.03),(.1,.03)],'x',k,seg=4);lathe(m,[(-.62,.36),(-.35,.08)],'x',k,seg=6);lathe(m,[(-1.6,.34),(-1.45,.36)],'x',k,seg=6)
    for i in range(6): a=2*math.pi*(i+.5)/6;box(m,(.31*math.sin(a),-1.05,.31*math.cos(a)),(.05,.85,.05),'x',k)
    l=M();lathe(l,[(-1.42,.2),(-1.0,.24),(-.66,.14)],'x',srgb('#ffb850'),seg=6);return join(static(m),lum(static(l),2.2)),(0,-1.05,0)
OBJ=dict(tocha=tocha,forcado=forcado,machado=machado,bengala=bengala,lampiao=lampiao)
# ---------- aventureiros: a mesma gente com armadura, manto, chapeu e arma nas costas (desenho original)
TRAJES=dict(guerreiro=('#7c7f88','#5a4038','#8f2f28'),paladino=('#b8954a','#8a8074','#3d5a78'),mago=('#4a3f66','#a98a4a','#5f4d86'),cacador=('#4d5a3c','#6a4a30','#3f4a34'),ladino=('#3a3238','#6b2f2c','#2f2a32'),sacerdote=('#cfc4ac','#b8954a','#d8d0bc'),xama=('#6a4a36','#4f8a86','#7a3f2c'),novato=('#8a6a48','#6a5236','#7a5a3c'))
@unico
def _traje(nome,larg):
    c1,c2,c3=[srgb(c) for c in TRAJES[nome]];m=M();w=larg;om=lambda k,c,pt=0,sz=1.:[(lathe(m,[(-.52*sz,.70*sz),(-.42*sz,.80*sz),(.05*sz,.66*sz),(.38*sz,.2*sz)],'arm'+n,c,(s*1.24*w,6.22,0),rot('z',s*(16+k)),seg=8,cols=[c2,c,c]),spike(m,(s*1.35*w,6.45,0),(s*(1.75+.25*pt)*w,6.7+.75*pt,0),.26,'arm'+n,c2,4,.8) if pt else None) for s,n in((1,'L'),(-1,'R'))]
    def capa(c,l=4.6):
        for i in range(6): x0,x1=-1+i/3,-1+(i+1)/3;f=lambda x,k:np.array([x*(1.05+.45*k)*w,6.6-l*k,-.86-.55*k+.16*(i%2)*k]);m.quad(f(x0,0),f(x1,0),f(x1,1),f(x0,1),c*(1 if i%2 else .84),'spine',v=.05)
    def espada(R,o,l=3.6,larg_=.30):
        f=lambda x,y,z:np.array(o)+R@np.array([x,y,z]);lathe(m,[(l*.55,.10),(l*.55+1.1,.10)],'spine','wood',o,R,seg=5);box(m,f(0,l*.55,0),(1.1,.2,.26),'spine',srgb('#a8874a'),R)
        for z in(-1,1): m.quad(f(-larg_,-l*.45,z*.07),f(larg_,-l*.45,z*.07),f(larg_,l*.55,z*.07),f(-larg_,l*.55,z*.07),srgb('#8b8a96'),'spine');m.tri(f(-larg_,-l*.45,z*.07),f(larg_,-l*.45,z*.07),f(0,-l*.62,0),srgb('#a3a2ae'),'spine')
    if nome in('guerreiro','paladino'):
        om(0,c1,1 if nome=='guerreiro' else 0,1.08);lathe(m,[(4.7,.98*w),(5.6,1.14*w),(6.4,1.16*w),(6.7,.7)],'spine',c1,seg=9,sz=.82,cap=(0,0));lathe(m,[(5.0,1.02*w),(5.25,1.08*w)],'spine',c2,seg=9,sz=.84,cap=(0,0))
        o=(0,8.42,-.04);lathe(m,[(-.05,1.34),(.45,1.36),(.95,1.0),(1.28,.2)],'hat',c1,o,rot('x',-6),seg=9);lathe(m,[(-.12,1.38),(.10,1.40)],'hat',c2,o,rot('x',-6),seg=9,cap=(0,0));spike(m,(0,9.3,-.2),(0,10.35,-.7),.30,'hat',c3,4,.4)
        if nome=='guerreiro': espada(rot('z',-36),(0,5.3,-1.15),4.2,.36);capa(c3,3.6)
        else: capa(c3);lathe(m,[(-.10,1.25),(.05,1.15),(.16,.3)],'spine',c1,(0,5.3,-1.45),rot('x',-90),seg=8);box(m,(0,5.3,-1.66),(.28,1.5,.1),'spine',c2);box(m,(0,5.3,-1.66),(1.5,.28,.1),'spine',c2)
    if nome=='mago':
        R=rot('x',-12);o=(0,8.72,-.02);lathe(m,[(-.10,1.95),(.02,2.0),(.10,1.2),(.9,.85),(1.9,.42),(2.7,.03)],'hat',c1,o,R,seg=10,cols=[c1,c1,c1,c1,c1*1.1]);lathe(m,[(.10,1.23),(.42,1.12)],'hat',c2,o,R,seg=10,cap=(0,0));om(4,c1,0,.92);capa(c1,5.2)
    if nome=='cacador':
        for i in range(8): a,b=math.radians(56+i*31),math.radians(87+i*31);P_=lambda r,h,a:np.array([r*math.sin(a),h,r*math.cos(a)-.08]);m.quad(P_(1.52,6.7,a),P_(1.52,6.7,b),P_(1.44,8.4,b),P_(1.44,8.4,a),c1*(.9+.1*(i%2)),'head');m.quad(P_(1.44,8.4,a),P_(1.44,8.4,b),np.array([0,9.7,-.45]),np.array([0,9.7,-.45]),c1,'head')
        m.tri(P_(1.44,8.4,math.radians(56)),P_(1.44,8.4,math.radians(-56)),np.array([0,9.7,-.45]),c1,'head');lathe(m,[(-1.4,.34),(1.1,.38)],'spine',c2,(.35,5.6,-1.2),rot('z',-24),seg=7);[box(m,(.35+.75+.12*i,7.0+.05*i,-1.2+.1*(i%2)),(.10,.5,.10),'spine',srgb('#c9b48a'),rot('z',-24)) for i in range(3)];capa(c3,4.0)
    if nome=='ladino': lathe(m,[(7.05,1.20),(7.62,1.27)],'head',c2,(0,0,.04),seg=12,cap=(0,0));om(6,c1,0,.86);[espada(rot('z',s*140),(s*.3,5.2,-1.05),1.9,.15) for s in(-1,1)]
    if nome=='sacerdote': om(2,c2,0,.86);capa(c1,5.2);lathe(m,[(-.05,1.33),(.18,1.36)],'hat',c2,(0,8.5,-.05),rot('x',-6),seg=10,cap=(0,0));lathe(m,[(-.12,.22),(.12,.22)],'hat',srgb('#e8b23a'),(0,8.62,1.26),rot('x',90),seg=6)
    if nome=='xama': om(8,c1,1,1.);lathe(m,[(-.05,1.32),(.22,1.34)],'hat',c2,(0,8.45,-.05),rot('x',-6),seg=10,cap=(0,0));[spike(m,(x,8.6,-.9),(x*1.9,10.5-abs(x),-1.5),.22,'hat',c,4,.4) for x,c in((-.5,c3),(0,c2),(.5,c3))];capa(c3,3.4)
    if nome=='novato': espada(rot('z',-30),(0,5.5,-1.0),2.2,.16);box(m,(0,5.4,.92*w),(.24,2.4,.06),'spine',c2,rot('z',34))
    T=np.array(m.t);j=np.array(m.j);k=np.isin(j,['head','hat']);pv=np.array([0,6.95,0]);T[k]=(T[k]-pv)*1.14+pv;return T,np.array(m.c),j
def aventureiro(nome,traje=None,*a,**k):
    """morador() com um traje de TRAJES por cima. Bone, touca e chapeu do morador somem quando o traje cobre a cabeca"""
    q,I_=morador(nome,*a,**k)
    if traje is None: return q,I_
    T,C,Jn=_traje(traje,TIPOS[nome]['larg']);o=np.empty_like(T);W=I_['W']
    for j in set(Jn): i=Jn==j;o[i]=T[i]@W[j][0].T+W[j][1]
    return join(q,(I_['g'](o),C,np.zeros(len(o)))),I_
def chama(o,t,s=1.,seed=0):
    """fogo de tocha no ponto o"""
    if s<.05: return None
    r=np.random.default_rng(seed);return fogo(np.array(o)+r.normal(0,.10,(13,3))*[1,.6,1]*s,t+seed*.37,.46*s,1.25*s,1.6,seed)
def luzt(o,t,k=1.,seed=0,r=6.): f=k*(1+.12*math.sin(t*11+seed)+.08*math.sin(t*23+seed*2));return (o[0],o[1]+.5,o[2],1.7*f,.74*f,.23*f,r)
# ---- o que a multidao faz: conversar, rir, dancar, correr, agachar; objeto e luz na mao
def rumo(a,b): return math.degrees(math.atan2(b[0]-a[0],b[2]-a[2]))
def faz(acao,nome,t,k=0):
    """pose de quem esta na praca, no ritmo de cada um"""
    v,f=ritmo(nome,k);a=t*v+f;p=vive(nome,t,k)
    if acao=='conversa': g=sm(.5+.9*math.sin(a*1.1));p.update(armR=(-26*g-4,0,-8-6*g),foreR=(-30-52*g+10*math.sin(a*5)*g,0,0),armL=(-12,0,8),foreL=(-30-26*(1-g),0,0),head=(-2+4*math.sin(a*2.2),8*math.sin(a*.8),3*math.sin(a*1.5)))
    elif acao=='ri': b=abs(math.sin(a*6));p.update(spine=(-7+5*b,0,0),head=(-12+7*b,0,0),armL=(-20,0,10),foreL=(-62,0,0),armR=(-20,0,-10),foreR=(-62,0,0))
    elif acao=='danca':
        b=a*4.6;s,c=math.sin(b),math.cos(b);p.update(bob=-.32*abs(s),hips=(0,16*s,7*s),spine=(3,-14*s,-9*s),head=(-6,8*s,8*s),armL=(-138-30*s,0,-22),armR=(-138+30*s,0,22),foreL=(-26,0,0),foreR=(-26,0,0),thighL=(-34*max(0,c),0,6),shinL=(48*max(0,c),0,0),thighR=(-34*max(0,-c),0,-6),shinR=(48*max(0,-c),0,0))
    elif acao=='acena': p.update(armR=(-150,0,-24+10*math.sin(a*7)),foreR=(-22,0,-14*math.sin(a*7)),head=(-6,6*math.sin(a),0))
    elif acao=='medo': p.update(spine=(-10,0,0),armL=(-62,0,16),armR=(-62,0,-16),foreL=(-70,0,0),foreR=(-70,0,0),head=(-4,14*math.sin(a*2.4),0),thighL=(-10,0,4),thighR=(12,0,-4))
    elif acao=='fraco': p.update(spine=(24+4*math.sin(a*3),0,5*math.sin(a*2)),head=(16,6*math.sin(a*2),0),armL=(-18,0,12),armR=(-44,0,10),foreR=(-86,0,0),bob=-.35,thighL=(-20,0,4),shinL=(30,0,0),thighR=(-8,0,-4),shinR=(22,0,0))
    return p
def corre(ph,am=1.,**k):
    s,c=math.sin(ph),math.cos(ph);d={'bob':.28*abs(c)*am,'hips':(0,8*s*am,0),'spine':(17*am,-10*s*am,0),'head':(-13*am,4*s,0),'thighL':(-50*s*am-6,0,2),'thighR':(50*s*am-6,0,-2),'shinL':(am*(26+44*max(0,c)),0,0),'shinR':(am*(26+44*max(0,-c)),0,0),'armL':(50*s*am,0,10),'armR':(-50*s*am,0,-10),'foreL':(-78*am-10,0,0),'foreR':(-78*am-10,0,0)};d.update(k);return d
def agachado(t,k=1.,**a):
    """um joelho no chao, corpo inclinado para a frente"""
    d=pm(idle(t),{'bob':-1.95,'spine':(16,0,0),'head':(6,0,0),'thighL':(-84,0,10),'shinL':(84,0,0),'thighR':(-8,0,-6),'shinR':(98,0,0),'footR':(20,0,0),'armL':(-30,0,10),'armR':(-20,0,-10),'foreL':(-50,0,0),'foreR':(-40,0,0)},k);d.update(a);return d
def na_mao(I_,n,q,eixo,sobe=0,s=1.):
    """prende uma peca (cabo na origem, ponta para +y) na mao n do morador; eixo no espaco do personagem"""
    W=I_['W'];c,B=palma(W,n,.12);R=align(V(0,1,0),W['root'][0]@(np.array(eixo,float)/np.linalg.norm(eixo)));return I_['g'](q[0]*s@R.T+c+R@V(0,sobe,0)),q[1],q[2]
def brilho_mao(I_,t,k=1.,n='LR'):
    """luz dourada nas maos de quem cura: (malha, luzes)"""
    L,F=[],[]
    for j,h in enumerate(n): c=I_['g'](palma(I_['W'],h,.35,.25)[0]);r=np.random.default_rng(3+j);L.append(fogo(c+r.normal(0,.10,(9,3)),t,.34*k,.9,1.5,j));L.append(motes(t+j,int(14*k),c+[0,1,0],(1.6,3,1.6),j,'#ffe08a',.055,2.,3.,.3));F.append((*(c+[0,.4,.6]),1.05*k,.76*k,.32*k,5.))
    L=[(q[0],np.maximum(q[1],srgb('#ffc84a')*.9),q[2]) for q in L if q is not None];return join(*L) if L else None,F
# ---- Malenia (Elden Ring). Tracos conferidos na imagem oficial: elmo dourado com asas cobrindo os olhos, cabelo ruivo ao vento, braco direito
# e pernas de metal dourado, lamina comprida, capa vermelha com gola de pele, vestido cor de bronze aberto na frente. Malha nossa, feita em codigo.
OURO,OURO2,OURO3='#95774a','#b3965f','#64502f'
def _pluma(m,b,t,w,j,c,esp=.05):
    """pena de metal: folha com nervura no meio"""
    b,t=V(*b),V(*t);d=t-b;n=np.cross(d,V(.25,0,1));n/=np.linalg.norm(n);k=np.cross(n,d);k/=np.linalg.norm(k);p,q,o=b+d*.45+n*w,b+d*.38-n*w,b+d*.42
    for s in(1,-1): [m.tri(*x,col(c,.10),j) for x in((b,p,o+k*esp*s),(p,t,o+k*esp*s),(t,q,o+k*esp*s),(q,b,o+k*esp*s))]
@unico
def lamina_longa():
    """a lamina dela: punho na origem, ponta para +y, comprida e fina, levemente curva, com o fio aceso"""
    m=M();x=lambda y:-.012*max(0,y-1.)**2;w=lambda y:.17*(1 if y<7.6 else max(0,1-(y-7.6)/1.6));lathe(m,[(-1.7,.07),(-1.5,.12),(1.0,.11)],'x',srgb('#5a3a22'),seg=6);lathe(m,[(-1.0,.13),(-.8,.13)],'x',srgb(OURO),seg=6);lathe(m,[(.86,.14),(.98,.34),(1.10,.34),(1.2,.14)],'x',srgb(OURO2),seg=8,sz=.8);ys=[1.,2.4,3.8,5.2,6.4,7.6,9.2]
    for z in(-1,1): [m.quad(V(x(a)-w(a),a,z*.03),V(x(b)-w(b),b,z*.03),V(x(b)+w(b)*.3,b,z*.05),V(x(a)+w(a)*.3,a,z*.05),srgb('#b9ae9c'),'x') for a,b in zip(ys,ys[1:])]
    n=len(m.t)
    for z in(-1,1): [m.quad(V(x(a)+w(a)*.3,a,z*.05),V(x(b)+w(b)*.3,b,z*.05),V(x(b)+w(b)*1.15,b,0),V(x(a)+w(a)*1.15,a,0),srgb('#fff0d8'),'x') for a,b in zip(ys,ys[1:])]
    q=static(m);q[2][n:]=1.1;return q
@unico
def _malenia():
    m=M();ou,o2,o3=srgb(OURO),srgb(OURO2),srgb(OURO3);pe=srgb('#dcb598');ve,v2=srgb('#7d6539'),srgb('#5f4b29');la=srgb('#b7ad9b');ra=math.radians
    # rosto: so a boca e o queixo aparecem
    lathe(m,[(6.35,.30),(6.7,.24),(7.3,.24)],'head',pe*.93,seg=8);elipsoide(m,(0,7.72,.04),(.60,.76,.62),'head',pe,8,10);box(m,(0,7.30,.565),(.27,.055,.06),'head',srgb('#a04a42'),rot('x',-18));box(m,(0,7.225,.55),(.19,.05,.06),'head',srgb('#c06a58'),rot('x',-22))
    # elmo: cupula, aba da nuca e viseira em bico cobrindo os olhos
    lathe(m,[(7.72,.72),(8.05,.76),(8.38,.66),(8.62,.42),(8.74,.12)],'head',ou,(0,0,-.02),seg=12,sz=1.08,cols=[ou,o2,ou,o2]);n=10;A=[ra(-82+164*i/n) for i in range(n+1)];bx=lambda a:7.30+.62*(abs(a)/ra(82))**1.15;R=lambda a:.72+.30*(1-abs(a)/ra(82))**1.5
    T_=[V(.77*math.sin(a),8.12,.83*math.cos(a)-.02) for a in A];M_=[V((R(a)+.07)*math.sin(a),(8.12+bx(a))/2+.02,(R(a)+.03)*math.cos(a)) for a in A];B_=[V(R(a)*.86*math.sin(a),bx(a),R(a)*.98*math.cos(a)) for a in A]
    for i in range(n): m.quad(M_[i],M_[i+1],T_[i+1],T_[i],o2 if i%2 else ou,'head');m.quad(B_[i],B_[i+1],M_[i+1],M_[i],ou*1.05,'head');m.quad(B_[i],B_[i]+V(0,.07,.05),B_[i+1]+V(0,.07,.05),B_[i+1],o3,'head')
    for s in(-1,1):   # frestas da viseira e as duas asas
        for i in range(5): a=ra(s*(13+11*i));r=R(a)+.075;y=(8.12+bx(a))/2;m.quad(V(r*math.sin(a),y-.19+.02*i,r*math.cos(a)-.02),V(r*math.sin(a+.06),y-.19+.02*i,r*math.cos(a+.06)-.02),V(r*math.sin(a+.06),y+.10,r*math.cos(a+.06)-.005),V(r*math.sin(a),y+.10,r*math.cos(a)-.005),srgb('#3a2a16'),'head')
        b=V(s*.70,7.98,.12);elipsoide(m,b,(.20,.34,.34),'head',o2,4,7)
        for i,(x,y,z,w) in enumerate(((1.22,9.98,-.42,.19),(1.42,9.66,-.72,.20),(1.50,9.28,-.95,.20),(1.46,8.90,-1.08,.18),(1.32,8.54,-1.10,.16))): _pluma(m,b+V(s*.04,.05-.05*i,-.05*i),V(s*x,y,z),w,'head',(o2,ou)[i%2]*(1.06-.05*i))
    # corpete em pregas, cinto e tira de couro
    n=16
    for i in range(n):
        a,b=2*math.pi*i/n,2*math.pi*(i+1)/n;Q=[(4.45,.66,.52),(4.95,.47,.40),(5.45,.68,.55),(5.95,.86,.66),(6.35,.80,.50),(6.62,.40,.32)];f=lambda q,a:V(q[1]*math.sin(a),q[0],q[2]*math.cos(a))
        for q,r in zip(Q,Q[1:]): m.quad(f(q,a),f(q,b),f(r,b),f(r,a),ve if i%2 else v2*1.12,'spine',v=.04)
    for s in(-1,1): elipsoide(m,(s*.34,5.86,.42),(.36,.33,.30),'spine',ve*1.08,5,8)
    lathe(m,[(4.86,.50),(5.0,.50)],'spine',la,seg=12,sz=.86,cap=(0,0));lathe(m,[(4.56,.66),(4.68,.62)],'spine',la*.85,seg=12,sz=.82,cap=(0,0));elipsoide(m,(.08,4.93,.44),(.13,.13,.07),'spine',o2,4,6)
    P,Q=V(-.62,6.36,.46),V(.62,5.05,.42);[box(m,P+(Q-P)*k+V(0,0,.30*math.sin(math.pi*k)),(.13,.34,.05),'spine',srgb('#4a2f20'),align(V(0,1,0),Q-P)) for k in np.linspace(.32,.96,5)]
    # gola de pele por cima da capa
    r=np.random.default_rng(4)
    for i in range(26):
        a=2*math.pi*i/26;o=V(.92*math.sin(a),6.60-.05*math.cos(a),.62*math.cos(a)+.02);[spike(m,o+V(0,.04*k,0),o+V(.32*math.sin(a)+r.uniform(-.07,.07),.06-.20*k+r.uniform(-.04,.04),.30*math.cos(a)+r.uniform(-.08,.08)),.21,'spine',srgb(('#cfc4b3','#b3a692')[(i+k)%2]),4,.8) for k in range(2)]
    elipsoide(m,(.62,6.42,.74),(.13,.13,.08),'spine',o2,4,7)
    X=np.linspace(-1.02,.92,9);cu=lambda x,k:V(x,6.52-(.52+.16*math.sin((x+1.)*2.6))*k*(1-abs(x)*.28),.60-.18*x*x+.10*k+(.07 if int(round((x+1.02)*4.124))%2 else 0))
    for i,(a,b) in enumerate(zip(X,X[1:])): [m.quad(cu(a,k),cu(b,k),cu(b,k+.5),cu(a,k+.5),srgb('#8a1e24')*((1.14,.84)[i%2]-.10*k),'spine') for k in(0,.5)]   # dobra da capa no peito
    # bracos: o direito e todo de metal, com ombreira grande; o esquerdo, pele e renda
    for s,n in((-1,'R'),(1,'L')):
        Rz=rot('z',s*13);S=V(s*1.12,6.3,0);at=lambda t:S+Rz@V(0,-t,0)
        if s<0:
            elipsoide(m,(s*1.20,6.42,0),(.60,.52,.60),'armR',o2,6,10);lathe(m,[(-.52,.50),(-.38,.56),(-.24,.52)],'armR',o3*1.2,S,Rz,seg=10);elipsoide(m,(s*1.30,6.46,.46),(.27,.27,.18),'armR',ou,4,8);elipsoide(m,(s*1.32,6.46,.60),(.12,.12,.09),'armR',o3,3,6)
            lathe(m,[(-1.22,.27),(-1.0,.30),(-.5,.35),(-.2,.30)],'armR',ou,S,Rz,seg=8,cols=[o3,ou,o2]);lathe(m,[(-1.16,.22),(-1.0,.27),(-.72,.37),(-.42,.38),(-.30,.34),(-.18,.40),(-.02,.38),(.12,.28)],'foreR',ou,at(1.16),Rz,seg=8,cols=[o3,ou,ou,o2,o3,o2,ou])
            for k in(.0,.16): lathe(m,[(-.72+k,.385),(-.66+k,.40)],'foreR',o3,at(1.16),Rz,seg=8,cap=(0,0))
        else:
            lathe(m,[(-1.02,.28),(-.8,.36),(-.3,.38),(.0,.30),(.12,.16)],'armL',ve,S,Rz,seg=9,cols=[la,ve,ve,v2]);lathe(m,[(-1.22,.18),(-.95,.21)],'armL',pe,S,Rz,seg=7);lathe(m,[(-1.1,.17),(-.7,.21),(-.2,.23),(.05,.19)],'foreL',pe,at(1.16),Rz,seg=8,cols=[la,la*.9,la]);
        for _ in range(12): box(m,(0,0,0),(1,1,1),'hand'+n,ou if s<0 else pe)
    # pernas de metal
    for s,n in((-1,'R'),(1,'L')):
        x,k=s*.40,s*.46;lathe(m,[(2.55,.27),(3.2,.36),(4.3,.42)],'thigh'+n,ou,(x,0,0),seg=8,cols=[o2,ou]);elipsoide(m,(k,2.66,.06),(.29,.30,.31),'shin'+n,o2,5,8);lathe(m,[(.72,.17),(1.3,.23),(1.9,.30),(2.5,.26)],'shin'+n,ou,(k,0,-.02),seg=8,cols=[o3,ou,o2])
        lathe(m,[(.40,.23),(.80,.20)],'foot'+n,o3*1.2,(k,0,-.05),seg=7);box(m,(k,.22,.22),(.42,.34,.86),'foot'+n,ou,tap=(.8,.7),shift=(0,-.12));[box(m,(k+(i-1.5)*.115,.13,.76),(.10,.20,.34),'foot'+n,o2 if i%2 else ou,tap=(.8,.6)) for i in range(4)]
    return static(m)[0],np.array(m.c),np.array(m.j)
def _mecha(P,r,cor):
    """mecha de cabelo: tubo de 3 lados pelos pontos P, com raio r por ponto"""
    d=np.gradient(P,axis=0);d/=np.linalg.norm(d,axis=1)[:,None]+1e-9;a=np.cross(d,V(.2,.1,1.));a/=np.linalg.norm(a,axis=1)[:,None]+1e-9;b=np.cross(d,a);G_=[P+(a*math.cos(k)+b*math.sin(k))*r[:,None] for k in(0,2.094,4.189)];T=[]
    for i in range(3): u,v=G_[i],G_[(i+1)%3];T+=[np.stack([u[:-1],v[:-1],v[1:]],1),np.stack([u[:-1],v[1:],u[1:]],1)]
    n=len(P)-1;return np.concatenate(T),np.concatenate([np.tile(srgb(cor)*k,(2*n,1)) for k in(1.12,.92,.72)])
def _pano(G_,cor):
    """pano em grade [coluna][linha], uma cor por coluna"""
    T,C=[],[]
    for i in range(len(G_)-1): a,b=G_[i],G_[i+1];T+=[np.stack([a[:-1],b[:-1],b[1:]],1),np.stack([a[:-1],b[1:],a[1:]],1)];C+=[np.tile(cor[i],(len(a)-1,1)),np.tile(cor[i]*.93,(len(a)-1,1))]
    return np.concatenate(T),np.concatenate(C)
def malenia(pose,move=(0,0,0),yaw=0,t=0,s=1.6,hand=None,espada=(-.35,-1,.35),giro=0,vento=1.,maos=None):
    """a Malenia. espada: direcao da lamina no espaco dela (None = sem). hand: como em posed. Devolve malha e dict(W, g, ponta, mao, cabeca)"""
    T,C,Jn=_malenia();W=mats(pose,(0,0,0),yaw);I_={'W':W};L=[];mp={n:dedos((maos or {}).get(n,'solta'),t,.4,i) for i,n in enumerate('LR')}
    for h in(() if not hand else (hand,) if isinstance(hand[0],str) else hand): reach(W,h[0],W['spine'][0]@V(*h[1])+W['spine'][1])
    if espada is not None: d=V(*espada);d/=np.linalg.norm(d);empunha(W,'R',d);mp['R']=dedos('punho');c,_=palma(W,'R',.12);R=align(V(0,1.,0),W['root'][0]@d)@rot('y',giro);L.append(put(lamina_longa(),c,s=.86,R=R));I_['ponta']=c+R@V(-.7,9.2,0)*.86;I_['mao']=c
    o=np.empty_like(T)
    for j in J:
        i=Jn==j
        if i.any():
            q=T[i]
            if j[:4]=='hand': e=1 if j=='handL' else -1;c=V(e*1.12,6.3,0)+rot('z',e*13)@V(0,-2.46,0);q=(mao(e,mp[j[-1]])[0]-c)*(.76 if e>0 else .92)+c   # maos menores que as do Donecker
            o[i]=q@W[j][0].T+W[j][1]
    Rh,bh=W['hips'];Rr=W['root'][0];Rs,bs=W['spine'];Rc,bc=W['head'];Z=[];ra=math.radians;mist=lambda P,k,R,b:(P@R.T+b)*(1-k[:,None])+(P@Rr.T)*k[:,None]
    # saia: bronze dos lados, aberta na frente, com renda clara por dentro
    v=np.linspace(0,1,7);k=np.clip(v*1.4,0,1)
    def saia(a0,a1,n,cores,r0,r1,y1,fr):
        G_=[]
        for i in range(n+1): a=ra(a0+(a1-a0)*i/n);r=r0+(r1-r0)*v**1.2+.05*(i%2)*v+.10*np.sin(t*2.3+i*1.3)*v*vento;P=np.stack([r*math.sin(a),4.72-(4.72-y1-.30*fr*(i%2))*v,.82*r*math.cos(a)-.75*vento*v**1.7*(1+.2*np.sin(t*2.1+v*4+i*.7))],1);Q=mist(P,k,Rh,bh);Q[:,1]=np.maximum(Q[:,1],.06);G_.append(Q)
        Z.append(_pano(G_,[srgb(cores[i%len(cores)]) for i in range(n)]))
    saia(-46,46,8,('#a39a88','#857c6c'),.60,1.02,.95,.6);saia(30,330,18,('#7d6539','#5f4b29','#6e5832'),.68,1.50,.42,1.)
    # capa: presa na gola, cobre as costas e o ombro esquerdo
    v=np.linspace(0,1,9);k=np.clip(v*1.25-.12,0,1);G_=[];n=15
    for i in range(n+1):
        a=ra(66+(262-66)*i/n);c_,s_=math.cos(a),math.sin(a);om=np.clip(v*7,0,1);rx=.75+.72*om+.95*v**1.3;rz=.50+.36*om+.55*v**1.2;y=6.66-.42*om-5.35*v-(.55*(i%3==1)-.35*(i%4==2))*v**3;P=np.stack([rx*s_+.16*np.sin(t*2.2+i*.9+v*4)*v*vento,y,rz*c_-(.10+1.75*vento*v**1.55)*(.55-.45*c_)*(1+.22*np.sin(t*2.0+v*5+i*.6))-.12*v],1);P[:,1]+=.55*vento*v**2*(.5-.5*c_)*(1+.4*np.sin(t*2.4+i*.5));Q=mist(P,k,Rs,bs);Q[:,1]=np.maximum(Q[:,1],.06);G_.append(Q)
    Z.append(_pano(G_,[srgb('#8a1e24')*(1.12 if i%2 else .86) for i in range(n)]))
    # cabelo ruivo, comprido, levado pelo vento para a esquerda dela
    v=np.linspace(0,1,9);r=np.random.default_rng(7);cs=('#9a3222','#b54427','#7e2620','#a83a24')
    for i in range(20):
        a=ra(74+212*(i+.5)/20);y0=8.0-.55*r.random();c=r.uniform(2.9,4.3);f=r.uniform(0,6.28);w=np.sin(t*2.1*vento**.4+f+v*5.5)*v;P=np.stack([.60*math.sin(a)*(1+.75*v**.7)+(.55+.75*vento)*v**1.4+.30*w,y0-c*(1-.13*vento)*v**1.05+.22*np.cos(t*1.7+f+v*5)*v,.60*math.cos(a)-.12-(.30+.75*vento)*v**1.1*(.8+.4*r.random())+.24*np.sin(t*1.9+f*2+v*4)*v],1)
        P[:,2]=np.minimum(P[:,2],np.where(v>.35,-.55-.25*v,P[:,2]));kk=np.clip(v*1.6-.1,0,1)[:,None];Q=(P@Rc.T+bc)*(1-kk)+(P@Rs.T+bs)*kk;q=np.clip((v-.45)/.55,0,1)[:,None]*.6;Q=Q*(1-q)+(P@Rr.T+(bs*0))*q;Z.append(_mecha(Q,(.24*(1-v**1.8)+.02)*r.uniform(.8,1.25),cs[i%4]))
    q=join((o,C,np.zeros(len(o))),*[(a,b,np.zeros(len(b))) for a,b in Z],*L);mv=V(*move);g=lambda p:np.asarray(p,float)*s+mv;I_['g']=g;I_['cabeca']=g(Rc@V(0,7.9,0)+bc)
    for n in('ponta','mao'):
        if n in I_: I_[n]=g(I_[n])
    return (g(q[0]),q[1],q[2]),I_
