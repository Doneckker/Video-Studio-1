"""Voce nao venceu Dark Souls. Voce virou lenha. (productions/dark-souls-lenha)"""
from pecas import *;from pecas import _rei,_brasa,_gente,_mk
# ---- cenas de "voce virou lenha"
VIT=(2.72,8.35,1.05)   # mao erguida do gancho (o ultimo quadro do video termina nela)
CAM0=((3.0,6.9,7.4),(1.95,7.9,.7),38)
def s_lenha(u,D,t):
    ex=1.3;k=rampa(u,ex-.05,ex+.3);vi=em('lenha','virou');c=.25*rampa(u,2.2,3.6)+.75*rampa(u,vi-.25,vi+.45);z=sm(min(1,u/1.15))**.8;b=rampa(u,ex+.35,2.35)
    p=idle(t,spine=(-7*(1-b)+5*b,-10*(1-b),0),head=(-8*(1-b)+(20 if u<vi-.3 else 20-22*rampa(u,vi-.3,vi+.2))*b,16*(1-b),0),armR=(-4-34*b,0,-10-4*b),foreR=(-20-66*b,0,0))
    f=mixe(mixe(expr('feliz'),expr('surpreso'),rampa(u,.85,1.15)),expr('vazio') if u>vi else expr('medo'),rampa(u,2.0,2.5) if u<vi else 1)
    q=posed(p,f,t=t,wind=.35+.7*k*(1-b),hand=('L',tuple(mix(VIT,(1.55,5.5,2.1),b))));Wm=q[3];P,x=pele(Wm,BRACO,120);n=join(carvao(q[:3],c,t),forno(),bacia(),fogueira(t,1.1),fogo(P,t,.58+.1*k,1.7,1.5,1),ardendo(Wm,t,k,260,.62),burst((0,5,.5),u-ex,190,v=24,sz=.24,life=1.),burst((0,5,.5),u-ex,60,'#ff5a14',4,16,.42,.8),motes(t,90,(0,7,0),(15,14,12),8,'#ff9a40',.06,2.2))
    e0,a0,f0=CAM0;v=u-ex;fl=max(0,1-v/.32) if v>0 else 0;g=rampa(u,vi-.2,D);sk=.22*max(0,1-v/.7)*(v>0)
    return tela(n,mix(mix(e0,(1.6,6.4,20.5),z),(.7,7.6,17.5),g),mix(mix(a0,(.2,8.3,0),z),(.1,8.7,0),g),f0+4*z,'forno',[luzf(t,1.1),(1.4,7.5,3.2,2.6*(1-.3*k),1.1,.32,5),(0,5,5,(2.4+7*fl)*k,(1.0+4*fl)*k,(.3+1.6*fl)*k,7)],shake=sk+.012,t=t,expo=1.25+1.1*fl)
def s_festa(u,D,t):
    ac=em('festa','acendi')+.25;es=em('festa','fiquei');fs=em('festa','fogo');rb=1-min(1,u/.75);ag=rampa(u,1.0,1.9)*(1-rampa(u,ac+.35,es));ab=rampa(u,es,es+.55)*(1-rampa(u,fs-.7,fs-.15));x=(u-es-.6)
    k_=dict(bob=-2.15*ag,spine=(24*ag-8*ab,-14*ag,0),thighL=(-80*ag,0,6),shinL=(92*ag,0,0),thighR=(-12*ag,0,-4),shinR=(98*ag,0,0),footR=(20*ag,0,0));olha=(0 if x<.25 else -52*rampa(x,.25,.6)+104*rampa(x,1.0,1.45)-40*rampa(x,1.8,2.1))
    p=idle(t,**k_);p['head']=(-10*ab+16*ag+14*rampa(u,fs-.1,fs+.3),olha*(1-rampa(u,fs-.5,fs-.1))+26*rampa(u,fs-.1,fs+.3)-20*ag,0);p['armR']=(-6-10*ab,0,-8-88*ab);p['foreR']=(-14-26*ab,0,0)
    if rb>0: f='surpreso'
    elif u<es: f='confiante'
    elif u<fs-.1: f=mixe(expr('feliz'),mixe(expr('curioso'),expr('triste'),rampa(x,1.5,2.0)),rampa(x,.75,1.05))
    else: f=mixe(expr('triste'),expr('medo'),rampa(u,fs-.1,fs+.15))
    h=mix((1.75,4.2,.4),(1.0,4.6,2.6),ag);h=mix(h,(3.4,6.5,.5),ab);h=mix(h,(2.0,6.2,2.05),rampa(u,fs-.25,fs+.25));q=posed(p,f,(0,0,0),50*ag,t=t,wind=.18,hand=('L',tuple(h)));Wm=q[3];P,s=pele(Wm,BRACO,110,7);fr=1.05-1.15*rampa(u,fs-.1,D-.25);sz=.5*np.clip((s-fr)*5,0,1)
    fo=1.15*rampa(u,ac,ac+.35)+.9*rb;n=join(q[:3],forno(),bacia(),fogueira(t,fo),burst(BF+[0,1.2,0],u-ac,90,v=13),ardendo(Wm,t,rb,240,.6),burst((0,5,.5),.9*rb if rb<1 else -1,150,v=24,sz=.24,life=1.) if rb>0 else None,fogo(P,t,sz,1.3,1.5,1) if u>fs-.15 else None,cinza(t,(0,8,0),110),motes(t,40,(3.3,5,1),(5,9,5),3) if fo>.3 else None)
    g=rampa(u,0,1.0);w=rampa(u,es,es+1.3);c=rampa(u,fs-.45,fs+.1);eye=mix(mix((1.4,6.2,20),(4.6,4.6,16.5),g),(0.6,8.2,25),w);at=mix(mix((.2,7.8,0),(1.2,4.9,.4),g),(.5,7.4,0),w);eye,at=mix(eye,(2.6,7.2,12.2),c),mix(at,(.9,6.9,.6),c)
    return tela(n,eye,at,40,'forno',[luzf(t,fo),(-5,9,9,.9,.72,.62,9),(2.4,6.8,3.4,2.4*rampa(u,fs,fs+.5),1.0*rampa(u,fs,fs+.5),.3,5)],expo=1.2+1.0*rb**3,shake=.1*rb,t=t)
@unico
def terra():
    """mundo antes do fogo: pedra cinza, arvores de pedra gigantes"""
    rg=semente(5);m=ground('#8d9198',100,60,21,.42,6)
    for x,z in((-8,-15),(9,-20),(-15,-27),(17,-33),(-4,-38),(4,-55),(-24,-46),(27,-50),(-12,14),(15,8),(-20,-5),(22,-10),(-34,-24),(36,-28)):
        r=rg.uniform(1.3,2.6);h=rg.uniform(34,70);k=rg.uniform(-5,5);lathe(m,[(-2,r*2.2),(2,r*1.4),(h*.4,r),(h,r*.8)],'x',srgb('#7f838b'),(x,0,z),rot('z',k),seg=8)
        for j in range(3): b=rg.uniform(0,6.28);y=h*rg.uniform(.4,.75);spike(m,(x,y,z),(x+13*math.sin(b),y+9,z+13*math.cos(b)),r*.5,'x',srgb('#7f838b'),5,1)
    for i in range(70): a=rg.uniform(0,6.28);R=rg.uniform(5,48);rock(m,(R*math.sin(a),-.3,R*math.cos(a)),rg.uniform(.3,2.0),'#7c8088')
    T,C,E=static(m);d=np.hypot(T[...,0].mean(1),T[...,2].mean(1));r=np.random.default_rng(1);K=np.array([srgb(c) for c in('#8a5230','#a0662f','#6d6a34','#7b4327','#5d6b38','#b07a36')])[r.integers(0,6,len(d))];K=K*(C.mean(1,keepdims=True)/C.mean())*1.05;return T,C,E,d,K
def s_faisca(u,D,t):
    t0=em('faisca','nasceu');dz=em('faisca','virou');qm=em('faisca','quem');v=max(0,u-t0);R=17*v**1.25;T,C,E,d,K=terra();k=np.clip((R-d)/3,0,1)[:,None];E=E.copy();C=C*(1-k)+K*k;cr=(np.abs(d-R)<.45+.02*R)&(v>0)&(d<70);C[cr]=srgb('#ff6a18');E[cr]=2.2*max(.0,1-v/3.6)+.4;w=rampa(R,4,52);g=rampa(u,dz-.05,dz+.8)
    L=[(T,C,E)]
    for i,(a,r0) in enumerate(((-52,4.6),(48,5.2),(178,4.8),(118,5.6),(-125,5.4))):
        z=rampa(u,qm-.9-.1*i,qm+.6)
        if z<=0: continue
        r=r0+10*(1-z);a=math.radians(a);x=-62*rampa(u,qm+.2,qm+.8);h,_=gente(('#5a4a44','#4a4650','#5d5140','#54453a','#474a4e')[i],'#c08a62',i,False,True,10+6*z,(0,0,0),(-10+x,0,9),(-10+x,0,-9),(-20,0,0),(-20,0,0));L.append(put(h,(r*math.sin(a),.1*abs(math.sin(t*7+i))*(1-z),r*math.cos(a)),math.degrees(a)+180,.62))
    if u<t0-.6:
        co=em('faisca','começo');h=rampa(u,.5,1.0);c=rampa(u,co-.9,co+.1);p=idle(t,spine=(0,-16*h,0),head=(-3,-30*h,0));L.append(tint(DN(p,mixe(expr('curioso'),expr('surpreso'),c),(0,-.55,38),12,t=t,wind=.5,hand=('R',tuple(mix((-1.75,4.1,.4),(-2.9,6.9,-.6),h)))),'#8f949c',.92*c))
    if g>0: rq,I_=rei(t,(-4,0,0),(6,0,0),(-150*g,0,16),(-20,0,-24),(-14,0,0),(-30,0,0));L+=[put(rq,(0,-14*(1-g),-7),0,2.35*(.55+.45*g)),fogo(np.array(I_['L'])*2.35*(.55+.45*g)+[0,-14*(1-g)+1,-7]+np.random.default_rng(1).normal(0,.7,(26,3)),t,1.5*g,4.5)]
    s=.12*rampa(u,t0-.45,t0)+1.25*rampa(u,t0,t0+.7);cc=clima('nevoa','ouro',w);cc['expo']=1.1+.25*w+.9*max(0,1-abs(u-dz-.1)/.35);fl=max(0,1-v/.5)*(v>0)
    n=join(*L,fogo(np.random.default_rng(3).normal(0,1,(34,3))*[.55*s,.1,.55*s]+[0,.3,0],t,.95*s,2.9,1.2,2) if s>.05 else None,burst((0,.8,0),u-t0,120,v=18),motes(t,int(20+70*w),(0,8,3),(22,18,18),5,'#ffb060' if w>.2 else '#d8dbe0',.06,1.2 if w>.2 else .3,2.4 if w>.2 else .9))
    co=em('faisca','começo');a=rampa(u,co-.55,t0+.15);a0=rampa(u,co-.75,co+.5);b=rampa(u,t0+.2,qm+.3);eye=mix(mix((1.8,7.2,55-1.2*u),(-2.5,15,34),a0),(0,3.0,12),a);eye=mix(eye,(5,7.5,27),b);at=mix(mix((0,7.9,38),(0,9,0),a0),(0,1.8,0),a);at=mix(at,(0,5.0,0),b);eye=mix(eye,(2.5,4.5,31),g);at=mix(at,(0,16,-6),g)
    return tela(n,eye,at,44+8*g,cc,[(3.5,9.5,45,1.5*(1-rampa(u,.9,2.2)),1.0*(1-rampa(u,.9,2.2)),.62*(1-rampa(u,.9,2.2)),7),(0,2.5,0,(3.6*s+9*fl),(1.6*s+5*fl),(.45*s+2*fl),7+6*w),(3.5,32*g,-3,5*g,2.6*g,.9*g,16)],cen=(0,8,0),ext=34,t=t,shake=.12*fl)
@unico
def cidade():
    """torres do reino: lista (malha, janelas, atraso)"""
    don.rng=np.random.default_rng(14);r=np.random.default_rng(14);L=[];P=[(-15,-12,30,2.8),(15,-16,36,3.0),(-22,-28,46,3.6),(22,-30,42,3.4),(-10,-34,58,3.8),(11,-40,64,4.2),(-31,-46,60,4.4),(33,-50,66,4.6),(0,-62,88,5.6),(-19,-58,72,4.6),(20,-66,78,4.8),(-17,6,20,2.2),(18,4,22,2.3)]
    for i,(x,z,h,w) in enumerate(P):
        m,l=M(),M();torre(m,x,z,h,w,i+3,'#6a5a62',l)
        for s in(-1,1): torre(m,x+s*w*1.5,z+1.5,h*r.uniform(.35,.55),w*.55,i*7+s+20,'#5d4f5a',l)
        L.append((static(m),lum(static(l),2.2),i*.11,h))
    return L
@unico
def chao_reino(): return static(ground('#6b5546',130,50,33,.25,40))
def pisca_luz(x): return 1. if x<0 else (.05 if x<.14 else .9 if x<.30 else .05 if x<.52 else .6 if x<.62 else .02)
def s_reino(u,D,t):
    er=em('reino','fogo');ap=em('reino','ele',1)+.05;z=sm(u/D);cr=rampa(u,.25,1.75);b=rampa(u,er-.1,em('reino','ergueu')+.2);l=pisca_luz(u-ap);S=2.25;L=[chao_reino()]
    for q,j,a,h in cidade():
        k=rampa(u,er+.15+a,er+1.15+a);y=-(h*1.25+3)*(1-k)+.12*math.sin(t*40+h)*(0<k<1)
        if k>0: L+=[put(q,(0,y,0)),(j[0]+[0,y,0],j[1]*max(.10,l),j[2]*(.02+.98*l))]
    w=rampa(u,ap,ap+.5);rq,I_=rei(t,(-3*b+7*w,0,0),(-10*b+26*w,-14*w,0),(-10-150*b+30*w,0,14),(-10-38*b,0,-20-20*b),(-22+10*b,0,0),(-30,0,0),vento=.2);R=rot('y',180);L.append(put(rq,(0,0,0),180,S));m=(I_['L']*S)@R.T+[0,1.6,0];fk=(.35+.9*b)*(.25+.75*l)
    L+=[fogo(m+np.random.default_rng(1).normal(0,.75,(34,3)),t,1.5*fk,4.4,1.2)]
    for i in range(6): h,_=gente(('#5a4a44','#4a4650','#5d5140')[i%3],'#a87858',i,False,True,-6);L.append(put(h,(-9+3.5*i+(i>2)*.8,0,17+1.5*(i%2)),180+10*(i-2.5),.30))
    cc=clima('salao','ouro',.25+.75*l);cc['fog']=((.50*(.35+.65*l),.25*(.35+.65*l),.10*(.5+.5*l)),.0068,(.055,.045,.10),.95)
    dust=motes(t,70,(0,3,-6),(50,8,40),4,'#c9a06a',.16,2.5,.9) if er<u<er+3 else None
    return tela(join(*L,dust,motes(t,60,(0,14,16),(30,30,20),5,'#ffb060',.09,1.6)),mix((3.0,2.2,30),(9-6*z,3.0,41-3*z),cr),mix((-.5,3.4,4),(.5,17.5-1.0*z,-6),cr),44+12*cr,cc,[(*m,7*fk,3.3*fk,1.0*fk,16)],cen=(0,14,-6),ext=48,t=t,shake=.10*(er+.1<u<er+2.6))
@unico
def paredao():
    don.rng=np.random.default_rng(41);r=np.random.default_rng(41);m=M();c=srgb('#8a6f5e');y=0
    while y<46:
        h=r.uniform(2.4,3.4);x=-30+r.uniform(-2,0)
        while x<30: w=r.uniform(3.4,6.2);z=r.uniform(-.12,.0);a=np.array([x+.06,y+.06,-10+z]);m.quad(a,a+[w-.12,0,0],a+[w-.12,h-.12,0],a+[0,h-.12,0],c,'x',v=.12);x+=w
        y+=h
    m.quad(np.array([-30,0,-10.3]),np.array([30,0,-10.3]),np.array([30,46,-10.3]),np.array([-30,46,-10.3]),c*.3,'x')
    for i in range(-6,7):
        for k in range(-2,7): a=np.array([i*4.+.05,-.02,k*4.+.05]);m.quad(a,a+[3.9,0,0],a+[3.9,0,3.9],a+[0,0,3.9],c*.72,'x',v=.13)
    m.quad(np.array([-60,-.1,-12]),np.array([60,-.1,-12]),np.array([60,-.1,60]),np.array([-60,-.1,60]),c*.22,'x');return static(m)
def s_medo(u,D,t):
    en=em('medo-do-rei','então')-.12
    if u<en:
        pq=em('medo-do-rei','porque');no=em('medo-do-rei','nossa');k=rampa(u,.1,no+.35);S=1.22;rc=rampa(u,pq,no+.2);L=[paredao()];Lz=np.array([1.5,2.2,20.])
        for i,(x,a,c) in enumerate(((-12.5,.72,'#3a1c10'),(7.5,.84,'#3a1c10'),(-8.6,.86,'#1f0e08'),(1.6,.84,'#1f0e08'),(-3.6,1.,'#0b0403'))):
            mg=1.35+1.75*k**1.2*a;z=Lz[2]-(Lz[2]+9.8)/mg;h,_=gente('#4c4a50','#8a7060',i,False,i%2==1,6+4*math.sin(t*2.4+i),(0,8*math.sin(t+i),0),(-14+16*math.sin(t*4+i),0,12+(62*rampa(u,no-.35,no+.2) if i>2 else 0)),(-14-16*math.sin(t*4+i),0,-12-(62*rampa(u,no-.35,no+.2) if i==4 else 0)),(-26,0,0),(-26,0,0));h=put(h,(Lz[0]+(x*.9-Lz[0])/mg,.18*abs(math.sin(t*4+i)),z),180);L.append(sombra(h,Lz,(0,0,1),-9.75+.05*i,c))
        d=1-.8*rc;rq,_=rei(t,(-13*rc,0,0),(-14*rc,10*math.sin(t*1.3)*(1-rc),0),(-30-52*rc,0,20+16*rc),(-30-60*rc,0,-20-16*rc),(-50-30*rc,0,0),(-50-30*rc,0,0));L.append(put(rq,(4.3+.5*rc,0,-3.5+4.2*rc),200,S))
        f=1+.10*math.sin(t*11)+.07*math.sin(t*23);return tela(join(*L,motes(t,40,(0,8,4),(16,16,14),5,'#ff9a40',.05,1.4)),(4.4-1.6*k,5.4-2.0*k,25+3*k),(.2,10.4+3.0*k,-6),50,'salao',[(1.5,6,26,1.75*f,.92*f,.36*f,46)],v=.5,cen=(0,8,-2),t=t)
    v=u-en;DD=D-en;us=em('medo-do-rei','usou')-en;le=em('medo-do-rei','lenha')-en;vi=rampa(v,.35,us-.2);an=rampa(v,us-.35,le-.1);k=rampa(v,le-.25,le+.25);x=mix(-3.6,3.3,an);S=.95;rq,_=rei(t,(6-10*vi*(1-an)+4*an,0,0),(6*(1-vi)-6*an,(1-vi)*-14,0),(-20-52*an*(1-k),0,18+58*k),(-20-52*an*(1-k),0,-18-58*k),(-50+30*k,0,0),(-50+30*k,0,0),vento=.12+.25*an,medo=v<le)
    q=put(rq,(x,.85*rampa(v,us+.45,le-.1)+.10*abs(math.sin(v*7))*(0<an<1),1.0*an),12+74*vi-70*k,S);P=na_malha(q,170,4,lambda c:(c[:,1]<9.4)|(c[:,1]>12.6));q=carvao(q,.65*k,t,5,.14)
    fl=max(0,1-abs(v-le-.05)/.4);n=join(paredao(),bacia(),q,fogueira(t,.8+.75*k),fogo(P,t,.85*k,2.2,1.4,6) if k>.05 else None,burst((3.3,4,1.),v-le+.12,170,v=22,sz=.25,life=1.),motes(t,70,(2.4,6,1.5),(9,12,6),3))
    c=rampa(v,.35,us+.1);ax=mix(x+2.1,3.0,rampa(v,us,le));return tela(n,mix((-2.6,9.6,12.5),(ax+.4,6.4,25),c),mix((-3.4,9.9,0),(ax,7.9,0),c),40,'salao',[luzf(t,1.15+1.1*k),(3.3,8,5,2.2*k+3.5*fl,.95*k+1.7*fl,.28*k+.6*fl,9),(-6,9,9,.55,.42,.40,10)],t=t,shake=.2*fl,expo=1.3+.5*fl)
@unico
def ruir():
    """torres em blocos soltos, para desabar"""
    don.rng=np.random.default_rng(51);r=np.random.default_rng(51);L=[]
    for j,(x,z,h,w) in enumerate(((-9,-9,24,1.9),(9.5,-11,29,2.0),(-15,-22,36,2.6),(15.5,-24,40,2.7),(-6,-32,46,3.0),(6.5,-38,52,3.2),(-22,-36,44,3.0),(23,-38,48,3.2))):
        n=int(h/3.0)
        for k in range(n):
            m=M();y=h/n;q=w*(1-.22*k/n);lathe(m,[(-y/2,q),(y/2-.15,q*.97),(y/2,q*.92)],'x',srgb('#6d5d64'),seg=7)
            if k==n-1: lathe(m,[(y/2,q*1.15),(y/2+4.5,.05)],'x',srgb('#b07a30'),seg=7)
            elif k%2: box(m,(0,0,q*.93),(q*.4,1.1,.2),'x',srgb('#140d12'))
            L.append((static(m),np.array([x,y*(k+.5),z]),(1-(k+.5)/n)*.62+.05*j+r.uniform(0,.08) if k>r.integers(1,3) else 9,r.uniform(-1,1,3),q))
    return L
def s_milanos(u,D,t):
    a0=em('mil-anos','ficou')-.35;v=max(0,u-a0);k=min(1,v/(D-a0-.35));e=k*k*(3-2*k);A=-.35+6.283*4.0*e+.9;dia=max(0,math.sin(A));L=[chao_reino()];z=sm(u/D)
    for q,o,ct,r,w in ruir():
        x=(e-ct)*5.2
        if x<=0: L.append((q[0]+o,q[1],q[2]));continue
        y=max(w*.45-.5,o[1]-7*x*x);f=min(1,x/.9);L.append(put(q,o*[1,0,1]+[r[0]*5*f,y,abs(r[2])*4*f],R=eul(r[0]*95*f,r[1]*80*f,r[2]*95*f)))
    rq,_=rei(0,(9,0,0),(24,0,0),(-26,0,24),(-26,0,-24),(-34,0,0),(-34,0,0),vento=.0);q=tint(put(rq,(0,1.5,0),0,1.0),'#1a100d',.93);P=na_malha(q,120,4,lambda c:c[:,1]<9.6);r=np.random.default_rng(6);an=r.uniform(0,6.28,60);ra=r.uniform(1.4,3.4,60);B=np.stack([ra*np.sin(an),r.uniform(.4,1.6,60),ra*np.cos(an)],1);m=M();lathe(m,[(-.4,4.6),(.6,4.0),(1.5,2.9)],'x',srgb('#4a3a34'),seg=11)
    f=.55+.45*rampa(u,em('mil-anos','fogo')-.1,em('mil-anos','voltou')+.2);fl=max(0,1-abs(u-em('mil-anos','voltou'))/.35)
    cc=clima('vigilia','ouro',.75*dia);cc['expo']=1.15+.7*fl;sd=np.array([math.cos(A),max(.15,abs(math.sin(A))),.35]);cc['sun']=tuple(sd)
    n=join(*L,q,static(m),fogo(P,t,.62*f,1.9,1.4,2),fogo(B,t,1.25*f,3.4,1.2,3),estrelas(1-.95*dia,A*57.3*.5),disco(A,'#ffb04a',9,1.5) if math.sin(A)>-.15 else None,disco(A+math.pi,'#cfd8ee',7,1.5) if math.sin(A)<.15 else None,motes(t,80,(0,9,2),(16,18,12),8,'#ff9a40',.07,2.4))
    return tela(n,(4.5-7*z,5.2+1.2*z,25+5*z),(0,11.2+.8*z,-2),50,cc,[(0,4,3.4,4.2*f+4*fl,1.8*f+2*fl,.5*f,8),(0,9,-4,2.6*f,1.1*f,.3*f,9)],cen=(0,8,-6),ext=40,t=t)
def s_proxima(u,D,t):
    b1=em('proxima','maldição')-.25;b2=em('proxima','fogo')-.22
    if u<b1:
        k=rampa(u,.1,b1);s=1.35*(1-k)+.16;n=join(forno('#5f5653'),bacia((0,0,0)),fogueira(t,s,np.array([0,0,0])),fogo(np.random.default_rng(2).normal(0,1,(9,3))*[.2,.04,.2]+[0,.98,0],t,.26,.8),motes(t,int(60*(1-k)+8),(0,5,0),(6,10,5),3),cinza(t,(0,6,2),90))
        cc=dict(clima('forno','vigilia',.4+.6*k));return tela(n,(2.4-1.6*k,4.8-1.6*k,13-5.4*k),(0,3.2-1.6*k,0),40,cc,[luzf(t,s,(0,0,0))],t=t)
    if u<b2:
        v=u-b1;mo=em('proxima','morre')-b1;lv=em('proxima','levanta')-b1;L=[GREY];z=sm(v/(b2-b1))
        for i,(x,zz) in enumerate(((0,2.5),(-3.6,-3.5),(3.8,-3),(-1.4,-9),(5.6,-10),(-6.6,-11),(2,-15),(-4,-19),(7.5,-18))):
            f=rampa(v,mo-.35-.05*i,mo+.12)-rampa(v,lv-.05+.04*i,lv+.55+.05*i);dep=v>lv-.05;h,_=gente(('#5f5a63','#525660','#665850','#55565e')[i%4],'#8f8078',i,False,i%3!=1,10,(8,18*math.sin(t+i),0),(-20-46*(1-f)*dep,0,9),(-20-30*(1-f)*dep,0,-9),(-26,0,0),(-26,0,0),'#ff5a1e' if dep else None)
            if dep: h=carvao(h,.75,t,i,.10,False,'#4a4040')
            sg=1 if i%2 else -1;L.append(put(h,(x,.55*f,zz),R=rot('y',-x*4)@rot('x',-84*f)@rot('z',sg*4*math.sin(t*3+i)*(1-f))))
        return tela(join(*L,motes(t,70,(0,6,0),(16,12,18),5,'#ff7a30' if v>lv else '#a8a4a8',.055,1.2 if v>lv else -.7,2.2 if v>lv else .9)),(1.8-2*z,3.2+1.0*z,18-3.0*z),(0,4.6,-2),44,dict(G['cinza'],fog=((.105,.095,.10),.022,(.035,.032,.042),.9),sunc=(.85,.80,.86,.9)),[(0,2,8,2.6,.95,.30,9)] if v>lv else [(4,8,8,1.5,1.15,.9,9)],t=t)
    v=u-b2;DD=D-b2;aq=em('proxima','aqui')-b2;vc=em('proxima','você')-b2;k=rampa(v,.15,1.5);g=rampa(v,1.05,aq-.1);h=rampa(v,vc-.35,vc+.05);o=np.array([2.7,0,3.4])
    p=idle(t,spine=(0,24*rampa(v,.7,1.3)*(1-g),0),head=(-3,62*rampa(v,.55,1.2)*(1-g)+(-10*math.sin((v-aq)*3))*g*(1-h),6*h));q=DN(p,mixe(expr('curioso'),expr('surpreso'),rampa(v,aq-.1,aq+.3)),(-.7,0,-1.0),188-180*g,t=t,wind=.2,hand=('L',tuple(mix((1.75,4.1,.4),(.35,5.75,1.62),h))) if h>0 else None)
    s=.18+.10*h;n=join(forno('#5f5653'),bacia(tuple(o)),q,fogueira(t,s,o,12),motes(t,14,o+[0,3,0],(2,6,2),3),cinza(t,(0,8,2),110));eye=mix((3.0,1.75,7.4),(.4,6.6,18.5),k);at=mix(o+[0,1.0,0],(.0,6.9,-.6),k);r=.6+.5*h
    return tela(n,mix(eye,(.0,7.2,14.5),rampa(v,aq,DD)),mix(at,(-.5,7.0,-.8),rampa(v,aq,DD)),40,clima('forno','vigilia',.55),[(o[0],2.4,o[2],2.3*r,.95*r,.28*r,7),(-5,9,7,.55,.55,.7,9)],t=t)
@unico
def templo():
    rg=semente(61);m=M();c=srgb('#7c716c')
    for k in range(7):
        r0,r1=k*3.2,(k+1)*3.2-.1;n=8+4*k
        for i in range(n): a,b=2*math.pi*i/n+.02,2*math.pi*(i+1)/n-.02;f=lambda r,a:np.array([r*math.sin(a),0,r*math.cos(a)]);m.quad(f(r0,a),f(r1,a),f(r1,b),f(r0,b),c,'x',v=.10)
    m.quad(np.array([-90,-.12,-90]),np.array([90,-.12,-90]),np.array([90,-.12,90]),np.array([-90,-.12,90]),c*.25,'x')
    for i in range(12):
        a=2*math.pi*(i+.5)/12
        if math.cos(a)>.55: continue
        pillar(m,(17*math.sin(a),-.2,17*math.cos(a)),30,1.5,'#6d625e')
    return static(m)
def s_profecia(u,D,t):
    es=em('profecia','escolhido');rr=em('profecia','rei');bo=em('profecia','bonito');pr=em('profecia','preço');k=rampa(u,.1,1.7);cd=rampa(u,es-1.3,rr+.05);b=rampa(u,rr+.1,rr+.5)*(1-rampa(u,pr,pr+.6));up=rampa(u,pr-.35,pr+.85);L=np.array([-7.,27.,-15.])
    p=idle(t,spine=(-6*b-4*k*(1-b),0,0),head=(-20*k*(1-rampa(u,rr,rr+.4))-4*b+30*up,8*b,0),armL=(-6-22*k*(1-b),0,8+20*k*(1-b)+36*b),armR=(-6-22*k*(1-b),0,-8-20*k*(1-b)-36*b),foreL=(-24-82*b,0,0),foreR=(-24-82*b,0,0))
    f=VOZ['expr'] if u<bo-.1 else mixe(expr('ironico'),expr('curioso'),up);q=posed(p,f,t=t,wind=.22);Wm=q[3];P,_=pele(Wm,CORPO+('head',),330,8);fg=rampa(u,rr+.2,pr+.2);N=(0,1,0);cr=coroa_no(q,Wm,11*(1-cd)**1.4)
    F=fogo(P,t,.70,2.3,1.3,4);T=F[0]-L;kk=((.09-L[1])/np.minimum(T[...,1],-.5))[...,None];F2=L+T*kk;F2[...,1]+=.10*np.random.default_rng(1).random((len(F2),1));F2=(F2,F[1]*[1,.8,.7],F[2]*.75);hz=F2[0][...,2].mean(1);F2=[a[hz<3+fg*30] for a in F2]
    n=join(templo(),q[:3],cr,sombra(q[:3],L,N,0,'#0a0504'),sombra(cr,L,N,0,'#0a0504'),F2 if fg>.05 else None,motes(t,110,(0,9,0),(7,18,7),6,'#ffd98a',.055,-.8,2.2),burst(Wm['head'][0]@np.array([0,10.6,0])+Wm['head'][1],u-rr-.03,40,'#ffd070',3,7,.1,.6))
    z=sm(u/D);eye=mix(mix((2.2,3.0,17),(.4,5.4,19),rampa(u,0,rr)),(1.0,8.2,15.0),rampa(u,bo-.4,bo+.3));eye=mix(eye,(3.4,33,19),up);at=mix(mix((0,7.4,0),(0,8.6,0),rampa(u,0,rr)),(0,8.0,0),rampa(u,bo-.4,bo+.3));at=mix(at,(1.3,0,4.6),up)
    S=np.array(L);bm=[(-5.0,60,-24),(3.0,60,-24),(3.9,0,1.5),(-3.9,0,1.5)];bm2=[(-3.6,60,-24),(1.4,60,-24),(2.0,0,.8),(-2.0,0,.8)];a=k*(1-.75*up)
    return tela(n,eye,at,42,dict(G['salao'],sun=tuple(L),sunc=(2.7*k+.1,1.72*k+.1,.62*k+.12,1.0)),[(0,3,7+3*up,.5+1.6*fg,.22+.7*fg,.08+.2*fg,6),(-6,7,9,.35,.28,.30,9)],luz=[(bm,(1,.72,.30),.10*a,30),(bm2,(1,.84,.5),.06*a,18)],cen=(0,4,0),ext=20,t=t)
@unico
def poco():
    don.rng=np.random.default_rng(71);m=M();r=10.5;n=18
    for k in range(24):
        for i in range(n):
            a,b=2*math.pi*(i+.5*(k%2))/n,2*math.pi*(i+1+.5*(k%2))/n;y=k*3.;R=r+don.rng.uniform(-.35,.25);f=lambda q,y:np.array([R*math.sin(q),y,R*math.cos(q)])
            if math.cos((a+b)/2)>.35: continue
            m.quad(f(a+.01,y+.06),f(b-.01,y+.06),f(b-.01,y+2.94),f(a+.01,y+2.94),srgb('#6b6a78'),'x',v=.16)
    return static(m)
def s_outravoz(u,D,t):
    ca=1.15;ou=em('outra-voz','outra');pl=em('outra-voz','planos')-.55;qa=max(0,u-ca);k=rampa(u,ca,ca+.12)*(1-rampa(u,ca+.5,ca+1.1));cl=min(1,u/ca);sc=26*(1-cl)*2.2;ab=rampa(u,ou-.05,ou+.45)*(1-(abs(u-em('outra-voz','apagaram')+.1)<.07)*.9);pu=rampa(u,pl+.45,pl+.95);tw=pu*(1+.12*math.sin(t*5))
    if u<ca: p={'spine':(18,0,0),'head':(-20,0,0),'armL':(-110+18*math.sin(t*13),0,48),'armR':(-110-18*math.sin(t*12),0,-48),'foreL':(-30,0,0),'foreR':(-30,0,0),'thighL':(-50+12*math.sin(t*11),0,14),'thighR':(-22-12*math.sin(t*11),0,-14),'shinL':(66,0,0),'shinR':(46,0,0)};f='medo';y=2.6*(1-cl**2)+.4*0;yaw=26*(1-cl)
    else:
        p=pm(idle(t,head=(0,0,0)),{'bob':-1.75,'spine':(30,0,0),'head':(14,0,0),'thighL':(-74,0,10),'shinL':(80,0,0),'thighR':(-30,0,-10),'shinR':(86,0,0),'armL':(-40,0,20),'armR':(-10,0,-30),'foreL':(-20,0,0)},k);tr=rampa(u,ou+.35,ou+.9)*(1-rampa(u,ou+1.6,ou+2.1));p['spine']=(p['spine'][0],-26*tr,0);p['head']=(p['head'][0]-8*tr,-52*tr+8*math.sin(t*1.6)*(1-tr),4*math.sin(t*1.1));f=VOZ['expr'];y=0;yaw=0
    h=('L',tuple(mix((1.75,4.1,.4),(2.75,7.6,.9),tw))) if pu>0 else None;q=posed(p,f,(0,y,0),yaw,t=t,wind=.25 if u>ca else 1.1,back=0,hand=h);Wm=q[3]
    if pu>0:
        Wm=dict(Wm);mv=(0,0,0);T_=tuple(mix((-1.75,4.1,.4),(-2.75,7.2+.5*math.sin(t*2.3)*pu,.9),tw));T0,C0,Jn,E0=don._c['b'];n0=len(q[0]);W2=mats(p);reach(W2,'R',W2['spine'][0]@np.array(T_)+W2['spine'][1]);T=q[0].copy();
        for j in('armR','foreR','handR'): m_=np.where(Jn==j)[0];T[m_]=T0[m_]@W2[j][0].T+W2[j][1];Wm[j]=W2[j]
        q=(T,q[1],q[2],Wm)
    pun=lambda n,s:Wm['hand'+n][0]@np.array([s*1.52,4.55,0])+Wm['hand'+n][1];po=poco();po=(po[0]+[0,(sc%6)-9,0],po[1],po[2])
    if u>ca-.35: m=ground('#4b4854',30,22,6,.2,5);piso=static(m);piso=(piso[0]+[0,-9*(1-cl)*2.2 if u<ca else 0,0],piso[1],piso[2])
    else: piso=None
    lk=(.10*math.sin(t*.9),.0);L=[po,piso,q[:3]]
    if ab>.02: L+=[olho((s*4.0,14.9+.25*math.sin(t*1.1),-6.0),3.2,ab,-s*.16+lk[0]*.6,-.35,s,t) for s in(-1,1)]
    kk=rampa(u,pl,pl+.75);L+=[corrente(pun('L',1),(5.2,27,-3),kk,t),corrente(pun('R',-1),(-5.2,27,-3),kk,t,2)]
    L+=[motes(t,60,(0,8,0),(12,18,10),4,'#8f93b0',.05,14 if u<ca else .5,.9),burst((0,.3,0),u-ca,50,'#8a8694',5,9,.2,.7)];a=ab*(1+.1*math.sin(t*3));z=sm(u/D);v=rampa(u,ou-.2,ou+.9)
    eye=mix((1.2,13-9*cl,19),(1.4-2.2*z,4.2,21.5),v);at=mix((0,6.4,0),(0,9.0,-2),v);return tela(join(*L),eye,at,46,dict(G['vigilia'],fog=((.020,.020,.034),.012,(.006,.006,.012),.9),expo=1.4),[(0,13,-3.5,1.5*a,.5*a,.12*a,8),(-5,10,8,.42,.46,.62,9),(4,3,8,.35*a,.14*a,.05*a,8)],t=t,shake=.05*(u<ca)+.25*max(0,1-qa/.3)*(u>ca),v=.5)
@unico
def portal():
    don.rng=np.random.default_rng(81);m=M();c=srgb('#5d5250')
    for s in(-1,1):
        for y in range(16): box(m,(s*(13.2+.2*(y%2)),1.5+3*y,0),(14.6,2.9,3.4),'x',c)
        for k in range(8): box(m,(s*6.1,1.6+3.3*k,.9),(1.2,3.1,2.6),'x',c*1.35)
    for y in range(5): box(m,(0,28.6+3*y,0),(12.4,2.9,3.4),'x',c)
    box(m,(0,27.0,.9),(13.6,1.5,2.9),'x',c*1.4)
    for i in range(-5,6):
        for k in range(0,9): box(m,(i*4,-.25,k*4+.5),(3.9,.5,3.9),'x',c*.8)
    f=M()
    for s in(1,):
        for x in range(4): box(f,(s*(.7+1.36*x),13,0),(1.3,26,.5),'x',srgb('#4a3126'))
        for y in(2.5,9,16,23): box(f,(s*2.75,y,.1),(5.4,.7,.75),'x',srgb('#8b6a3e'));[lathe(f,[(0,.24),(.2,.1)],'x',srgb('#c08a34'),(s*(.7+1.36*x),y,.45),rot('x',90),seg=6) for x in range(4)]
        for i in range(8): a=i*math.pi/4;spike(f,(5.4*0+.05,14,.5),(.05+1.7*abs(math.cos(a)),14+2.6*math.sin(a),.45),.35,'x',srgb('#c08a34'),4,.3)
    return static(m),static(f)
def s_cinzas(u,D,t):
    en=em('cinzas','encontra',1)-.25;mu=em('cinzas','música')-.2
    if u<en:
        k=rampa(u,.25,2.1);z=sm(u/en);w,f=portal();L=[w];an=98*k**1.1
        for s in(1,-1): q=(f[0]*[-s,1,1],f[1],f[2]);L.append(put(q,(s*5.5,0,0),0,R=rot('y',0)@np.eye(3)) if False else (((q[0]-[0,0,0])@rot('y',s*an).T)+[s*5.5,0,-.4],q[1],q[2]))
        fo=forno();fk=fo[0][...,2].max(1)<43;L+=[(fo[0][fk]+[0,-.3,-46],fo[1][fk],fo[2][fk]),DN(walk(u*4.2,.55*(1-rampa(u,en-.9,en-.3)),head=(-10,-8,0)),'neutro',(-2.7,.02,12.5-3.2*z),180,t=t,wind=.35+.4*k,back=-.2),motes(t,120,(0,7,2),(16,16,26),7,'#d8c4b0',.06,-.8,1.1)]
        l=k;dz,_=rei(t,(-3,0,0),(0,0,0),(-8,0,26),(-8,0,-26),(-14,0,0),(-14,0,0),vento=.25);o=np.array([15.5,24,-165.]);m=M();[m.tri(o,o+15*np.array([math.cos(i*math.pi/14),math.sin(i*math.pi/14),0]),o+15*np.array([math.cos((i+1)*math.pi/14),math.sin((i+1)*math.pi/14),0]),srgb('#ffa040'),'x',2) for i in range(28)]
        L+=[put(tint(dz,'#1a0f0c',.96),(6.2,-.3,-40),0,1.3),lum(static(m),3.0)];cc=dict(clima('salao','forno',.35+.65*l),expo=1.25);P=[(-5.4*l,.1,0),(5.4*l,.1,0),(7.5*l,.1,20),(-7.5*l,.1,20)];V=[(-5.4*l,.1,0),(5.4*l,.1,0),(5.4*l,25,0),(-5.4*l,25,0)]
        return tela(join(*L),(1.6-.6*z,3.4,31-5*z),(.3,10.2,0),46,cc,[(0,9,-5,5.5*l,2.7*l,1.1*l,11),(0,2,-1.5,3.2*l,1.5*l,.6*l,8),(4,8,24,.8,.6,.6,10)],luz=[(V,(1,.62,.30),.07*l,40),(P,(1,.62,.32),.10*l,30)],cen=(0,8,6),ext=30,t=t)
    if u<mu:
        v=(u-en)/(mu-en);z=sm(v);q,I_=velho(t,36,(-12,0,0));P=na_malha(q,60,3);return tela(join(forno(),put(q,(1.2,0,0),-34),put(fogo(P,t,.24,1.4,.9,2),(1.2,0,0),-34),motes(t,60,(0,6,0),(6,12,6),8,'#ff8a30',.06,1.8),cinza(t,(0,8,4),170)),(3.0-2.6*z,3.8+.8*z,23-3.5*z),(-.6,6.9,0),42,dict(G['forno'],fog=((.17,.085,.05),.016,(.022,.014,.018),.95)),[(2.5,7.5,8,1.5,.85,.5,8),(-6,7,-4,1.6,.7,.3,8)],t=t)
    z=sm((u-mu)/(D-mu));q,_=velho(t);P=na_malha(q,40,3);d=DN(idle(t,head=(8,0,0),spine=(3,0,0)),'triste',(-5.0,0,0),84,t=t,wind=.22,fala=False);n=join(forno(),put(q,(4.6,0,0),-88),put(fogo(P,t,.22,1.3,.9,2),(4.6,0,0),-88),d,cinza(t,(0,9,4),260,(30,22,30),-.7),motes(t,30,(4.6,6,0),(5,12,5),8,'#ff8a30',.07,1.5),disco(math.pi*.5,'#c4431a',14,2.0))
    return tela(n,(1.4-1.4*z,3.6+.6*z,31-2.4*z),(0,7.8,0),44,dict(G['forno'],sunc=(.95,.50,.25,1.1)),[(0,5,6,.7,.45,.35,8)],t=t)
def s_espelho(u,D,t):
    a,b=em('espelho','futuro')-.42,em('espelho','esperando',fim=True)+.02;b=min(b,D-.42);z=sm(u/D);dn=a<=u<b;e=rampa(u,.1,a+.3)
    if not dn:
        q,I_=velho(t,24,(8-24*e,8*(1-e),0),.88,olhos=1);c=I_['cab'];P=na_malha(q,26,3);q=join(q,fogo(P,t,.16,1.1,.9,2))
    else:
        q=posed(idle(t,spine=(16,0,0),head=(-12,3*math.sin(t),0)),mixe(expr('triste'),expr('vazio'),.4),t=t,wind=.2,fala=False);c=q[3]['head'][0]@np.array([0,8.25,.2])+q[3]['head'][1];P,_=pele(q[3],('hat','armL','armR'),60,3);q=join(carvao(q[:3],.80,t,5,.09),fogo(P,t,.34,1.2,1.1,2))
    eye=c+[.9-.7*z,.35,10.0-1.3*z];at=c+[0,.35,0];L=[q,forno(),cinza(t,c+[0,0,2],60,(10,10,8)),motes(t,26,c,(6,8,5),8,'#ff8a30',.05,1.8)]
    for h in(a,b):
        if abs(u-h)<.36: L.append(cortina(eye,at,(h-u)/.36*1.7,t,.75))
    w=max(0,1-abs(u-a)/.3,1-abs(u-b)/.3);return tela(join(*L),eye,at,38,'forno',[(c[0]+3.4,c[1]+1.5,c[2]+3.6,(1.9+3*w),(.85+1.3*w),(.30+.4*w),6),(c[0]-4,c[1]+2,c[2]+2,.6,.38,.34,6)],cen=tuple(c),t=t,v=.55)
@unico
def sala2():
    """sala final: saida da esquerda para o fogo, saida da direita para o nada"""
    don.rng=np.random.default_rng(91);m=M();c=srgb('#6f625e');z=-9.
    for y in range(12):
        h=2.6;o=y*h+h/2
        if o<14: P=[(-13.4,9.2),(0,3.6),(13.4,9.2)]
        else: P=[(-15+5.0*i,4.94) for i in range(7)]
        for x,w in P:
            n=max(1,int(round(w/2.6)));[box(m,(x-w/2+w*(i+.5)/n,o,z),(w/n-.06,h-.06,2.4),'x',c) for i in range(n)]
    for s in(-1,1):
        for x in(1.7,8.9): box(m,(s*x,6.9,z+1.4),(.7,13.8,.8),'x',c*1.3)
        box(m,(s*5.3,14.1,z+1.4),(8.6,1.0,1.0),'x',c*1.35)
        for q in(1.8,8.8): m.quad(np.array([s*q,0,z]),np.array([s*q,0,z-26]),np.array([s*q,13,z-26]),np.array([s*q,13,z]),c*.8,'x')
        m.quad(np.array([s*1.8,13,z]),np.array([s*8.8,13,z]),np.array([s*8.8,13,z-26]),np.array([s*1.8,13,z-26]),c*.5,'x')
    for i in range(-5,6):
        for k in range(-10,7): box(m,(i*3.6,-.25,k*3.6),(3.52,.5,3.52),'x',c*.8)
    b=slab((5.3,6.5,z-9),(7.4,14,.1),'#020101',.001);return join(static(m),b)
def s_escolha(u,D,t):
    ac=em('escolha','acender')-.15;vi=em('escolha','ou')-.1;jg=em('escolha','jogo')-.25;f=rampa(u,ac,ac+.6)*(1-rampa(u,vi,vi+.7));e=rampa(u,vi,vi+.8)*(1-rampa(u,jg,jg+.6));b=rampa(u,jg,jg+.6);z=sm(u/D);s=1+.45*f-.62*e;o=np.array([-5.3,0,-15.])
    lk=26*math.sin((u-jg)*2.1)*b;p=idle(t,spine=(0,(16*f-16*e)+lk*.3,0),head=(-3,42*f-42*e+lk,0),armL=(-6-40*f,0,8+10*f),armR=(-6,0,-8));q=DN(p,None,(0,0,.5),180,t=t,wind=.2+.3*e)
    n=join(sala2(),q,bacia(tuple(o)),fogueira(t,1.25*s,o),motes(t,40,o+[0,4,3],(6,9,10),3),motes(t,40,(5.3,6,-3),(7,12,12),4,'#8890a8',.05,-.4,.9))
    fc=1-.55*e;eye=mix((0,5.6,27.5),(-1.6,5.4,24),f);eye=mix(eye,(1.8,5.4,24),e);eye=mix(eye,(0,7.2,30),b);at=mix((0,8.4,-6),(-1.5,8.0,-7),f);at=mix(at,(1.6,8.0,-7),e);at=mix(at,(0,9.0,-6),b);im=tela(n,eye,at,42,dict(G['salao'],expo=1.45*fc,amb=((.035,.026,.024),(.045,.04,.052)),fog=((.018,.012,.012),.010,(.008,.006,.009),.8)),[(-5.3,4.5,-12,6.2*s,2.7*s,.85*s,9),(-4.6,6,-4,1.7*s,.72*s,.22*s,9),(3,9,14,.42,.40,.52,12)],luz=[([(-8.6,.05,-8),(-1.9,.05,-8),(1.2,.05,6),(-8.2,.05,6)],(1,.55,.22),.13*s,26)],cen=(0,6,-4),t=t)
    return im
def golpe(tp,x):
    """pose e arma do guerreiro no golpe tp, x de 0 (preparo) a 1 (fim)"""
    a=sm((x-.30)/.22);r=sm(x/.28)
    if tp=='espada': return stance(1,.25*a,spine=(8+16*a,-46*r*(1-a)+40*a,0),head=(-8,30*r*(1-a)-34*a,0)),(tp,mix((-.5,6.9,1.0),(.7,4.7,1.8),a),mix((-.55,1,-.75),(.95,-.12,.75),a))
    if tp=='lanca': return stance(1.1,.45*a,spine=(10+14*a,-34+22*a,0),head=(-10,30-20*a,0)),(tp,mix((-.9,5.3,.4),(-.1,5.5,2.1),a),(.12,.06+.02*x,1))
    return stance(.8,-.2+.5*a,spine=(-12*r+36*a,0,0),head=(6-14*a,0,0)),(tp,mix((-.1,7.4,1.0),(0,5.3,2.1),a),mix((0,1,-.25),(0,.55,.95),a))
def s_soma(u,D,t):
    pi=em('soma','sabe',fim=True);t1=em('soma','terceiro');so=em('soma','soma');al=em('soma','alimentou');g1=em('soma','troca')-.32;g2=em('soma','estilo')-.75;g3=em('soma','luta')-.22;S=1.75
    if u<g1:
        k=rampa(u,t1-.1,t1+1.5);ch=rampa(u,so-.6,al+.4);p=pm({'bob':-2.4,'spine':(44,0,0),'head':(26,0,0),'thighL':(-84,0,8),'shinL':(94,0,0),'thighR':(-20,0,-8),'shinR':(100,0,0),'footR':(20,0,0),'armL':(-30,0,16),'armR':(-20,0,-16),'foreL':(-30,0,0),'foreR':(-20,0,0)},idle(t,spine=(-4*ch,0,0),head=(-4,0,0),armL=(-8,0,22+16*ch),armR=(-8,0,-22-16*ch),foreL=(-30,0,0),foreR=(-30,0,0)),k)
        q,Wm,g,_=guerreiro(p,t,s=S);L=[q];pt=na_malha(q,int(70+90*ch),4,lambda c:(c[:,1]<11.5)|(c[:,1]>16));L.append(fogo(pt,t,.40+.35*ch,1.8,1.3,3))
        for i in range(12):
            a=math.radians(48+(i*5%12)*24);d0=so-1.5+.13*i;x=(u-d0)/1.75
            if x<=0 or x>=1: continue
            w=x**1.35;R=17*(1-w)+.6;y=8.6*sm((x-.62)/.38);sc=.82*(1-.72*sm((x-.6)/.4));o=(R*math.sin(a),y+.12*abs(math.sin(t*8+i)),R*math.cos(a)*.9);yw=math.degrees(a)+180
            h=DN(walk(t*8+i,1.),'serio',t=t+i,wind=.3,fala=False) if i%2==0 else gente('#5a5058','#8a7060',i,False,i%3==1,12,(0,0,0),(-20+25*math.sin(t*8+i),0,9),(-20-25*math.sin(t*8+i),0,-9))[0]
            L+=[put(parcial(brasao(h,1.,'#d8400c' if i%2 else '#f5701a',t),1-.5*sm((x-.7)/.3),i),o,yw,sc),fogo(np.array(o)+[0,5*sc,0]+np.random.default_rng(i).normal(0,1,(8,3))*[.5,2*sc,.5],t,.32*sc+.05,1.2,1.4,i)]
        gh=max(0,math.sin((u-al)*7.5))*rampa(u,al-.2,al)
        if gh>.45: L.append(put(brasao(DN(idle(t),'serio',t=t,fala=False),1.,'#ff8420',t),(0,0,1.7),0,S*.80))
        z=sm(u/g1);return tela(join(forno(),*L,motes(t,int(60+90*ch),(0,9,0),(18,20,16),8,'#ff8a30',.08,2.6)),(3.5-3.5*z,2.6+1.6*z,30+3*k),(0,6.5+4.2*k,0),46,'forno',[(0,8,7,1.6+2.6*ch,.65+1.1*ch,.2+.3*ch,9),(-9,8,4,.9,.5,.35,9)],cen=(0,7,0),ext=22,t=t)
    j=2 if u>=g3 else 1 if u>=g2 else 0;tp=('espada','lanca','cajado')[j];g0=(g1,g2,g3)[j];dur=((g2-g1),(g3-g2),(D-g3))[j];v=u-g0;xx=lambda v:min(1.,v/min(dur,1.15));p,arma=golpe(tp,xx(v));y0=[0,150,20][j]*0
    q,Wm,g,pt=guerreiro(p,t,(0,0,0),(-28,34,0)[j],S,arma,vento=.7);L=[q,fogo(na_malha(q,110,4,lambda c:(c[:,1]<11.5)|(c[:,1]>16)),t,.55,1.8,1.4,3)];Q=[]
    for i in range(9):
        w=v-.022*i
        if w<0: break
        pp,ar=golpe(tp,xx(w));_,_,gg,e=guerreiro(pp,t,(0,0,0),(-28,34,0)[j],S,ar);Q.append(e)
    if len(Q)>2 and np.linalg.norm(Q[0]-Q[-1])>1.2:
        m=M();c0=g(Wm['spine'][0]@np.array([0,5.5,.8])+Wm['spine'][1])
        for i in range(len(Q)-1): a,b=Q[i],Q[i+1];k=1-i/9;w0,w1=.30*k,.30*(k-1/9);m.quad(a,b,b+(c0-b)*w1,a+(c0-a)*w0,srgb('#ffc060' if i<3 else '#ff7a1c' if i<6 else '#d8340c'),'x',v=0)
        L.append(lum(static(m),2.0))
    im_=v-min(dur,1.15)*.50;hit=max(0,1-abs(im_)/.22)
    if j==1: L.append(burst(pt,im_,70,v=16));
    if j==2: L+=[fogo(pt+np.random.default_rng(1).normal(0,.5,(30,3)),t,1.0+1.2*rampa(im_,-.1,.1),2.6,1.6,5),burst(pt,im_,190,v=27,sz=.32,life=1.)]
    if j==0: L.append(burst(pt,im_,60,v=15))
    gh=max(0,1-abs(im_-.10)/.20)
    if gh>.35: pd={a:b for a,b in p.items()};d=DN(pd,'bravo',t=t,wind=.5,fala=False,sword=(tuple(arma[1]),tuple(arma[2])) if j==0 else None);L.append(put(brasao(d,1.,'#ff8420',t),np.array([math.sin(math.radians((-28,34,0)[j])),0,math.cos(math.radians((-28,34,0)[j]))])*1.7,(-28,34,0)[j],S*.86))
    z=sm(v/dur);eye=((-9+3*z,3.0,26),(10-4*z,4.2,25),(1.5-1.5*z,2.4,29-3*z))[j];return tela(join(forno(),*L,motes(t,120,(0,9,0),(18,20,16),8,'#ff8a30',.08,2.6)),eye,(0,9.9,0),(52,50,50)[j],'forno',[(0,8,8,3.0+3*hit,1.2+1.4*hit,.35+.4*hit,9),(*((pt+[0,1,1]) if j==2 else (-9,8,4)),(1.2 if j<2 else 4+7*hit),(.6 if j<2 else 2+3*hit),.5,9)],cen=(0,7,0),ext=22,shake=.32*hit,t=t,expo=1.25+.5*hit)
@unico
def meio_elmo(s): don.rng=np.random.default_rng(33);m=M();casco(m,s,'x');q=static(m);f=M();fenda(f,s,'x');return join(q,lum(static(f),3.))
@unico
def cabeca_brasa():
    """cabeca e chapeu do Donecker para dentro do elmo"""
    T,C,Jn,E=don._c['b'];k=np.isin(Jn,['head','hat']);return T[k],C[k],E[k],Jn[k]=='hat'
def s_chapeu(u,D,t):
    if 'b' not in don._c: posed({})
    ra=em('chapeu','fogueira')-.35;ab=em('chapeu','tem')-.08;k=rampa(u,.35,ab);o=min(1,max(0,(u-ab)/.95));o_=1-(1-o)**2.4;z=sm(u/D);S=1.45;p=idle(t,spine=(3,0,0),head=(0,0,0),armL=(-6,0,16),armR=(-6,0,-16));T,C,Jn,E=_brasa(False)
    q,Wm,g,_=guerreiro(p,t,s=S,elmo=False,vento=.2);A,b=Wm['head'];hd=lambda X:(X@A.T+b)*S;L=[q]
    for s in(-1,1):
        T,C,E=meio_elmo(s);pv=np.array([0,6.9,0]);R=eul(-8*o_,s*34*o_,-s*52*o_);T=(T-pv)@R.T+pv+np.array([s*2.3*o_,-.35*o_-2.6*max(0,o-.45)**2,.5*o_]);tr=.012*k*math.sin(t*70)*(o<=0);L.append((hd(T+[tr,0,0]),C,E))
    if o<.35:
        m=M();r=np.random.default_rng(6);pr=lambda y:np.interp(y,[6.75,7.05,7.7,8.5,9.1,9.5],[.72,1.05,1.2,1.15,.8,.2])
        P=lambda a,y:np.array([pr(y)*1.02*math.sin(a),y,1.08*pr(y)*1.02*math.cos(a)])+np.array([math.sin(a),0,math.cos(a)])*(.34*max(0,1-abs(a)/.16)+.03)
        for a0,y0,da,dy,n,at_ in((0,9.4,.0,-.27,10,0),(.05,8.9,.13,-.10,7,.25),(-.05,8.6,-.14,.05,6,.35),(.02,7.6,.13,-.09,6,.5),(-.02,7.4,-.12,-.04,6,.6)):
            a,y=a0,y0;kk=np.clip((k-at_)/(1-at_)*1.15,0,1)*n
            for i in range(n):
                a2=a+da+r.uniform(-.09,.09)*(1 if da else 1.4);y2=min(9.4,y+dy+r.uniform(-.12,.12)*(da!=0))
                if i<kk: w=.05*(1-.6*i/n)+.02;A_,B_=P(a,y),P(a2,y2);n_=np.array([y2-y,-(a2-a),0]);n_=n_/(np.linalg.norm(n_)+1e-6)*w;m.quad(A_-n_,A_+n_,B_+n_,B_-n_,srgb('#ffb040'),'x',v=0)
                a,y=a2,y2
        if m.t: e=lum(static(m),2.6);L.append((hd(e[0]),e[1],e[2]))
    if u>ab-.1:
        T,C,E,ht=cabeca_brasa();X=((T-[0,6.95,0])*.50+[0,6.95+.12*o_,0]);X=hd(X);qq=carvao((X,C,E),.72,t,23,.24,False,'#6a3f22');c=qq[1].copy();c[ht]=c[ht]*.6+C[ht]*np.array([.75,.38,.16])*.8;L.append((X,c,qq[2]))
        ft,fc=rosto(expr('vazio',pal=.25),0,0);h=(q_:=fc.min(1)>.72);fc=fc*.10;fc[h]=srgb('#ffb040');L.append((hd((ft-[0,6.95,0])*.50+[0,6.95+.12*o_,0]),fc,np.where(h,2.4,0)))
        r=np.random.default_rng(3);i=r.choice(np.where(ht)[0],80);Pp=X[i,0];L.append(fogo(Pp,t,.26*rampa(u,ab,ab+.5),1.2,1.3,3))
    c=hd(np.array([0,8.0,0]));L+=[burst(c+[0,.4,1.6],u-ab,130,v=17,sz=.18,life=1.),fogo(na_malha(q,60,4,lambda c:c[:,1]<9),t,.38,1.5,1.3,3),motes(t,70,c,(9,12,8),8,'#ff8a30',.05,2.2)];fl=max(0,1-abs(u-ab-.03)/.3)
    return tela(join(forno(),*L),mix((1.8,c[1]-.5,15),(0,c[1]+.9,11.6),z),c+[0,.1+.2*z,0],38,'forno',[(0,c[1]-.5,4.5,1.3+1.2*k+3*fl,.55+.5*k+1.5*fl,.2+.4*fl,6),(-6,c[1]+4,5,.8,.5,.4,7),(0,c[1],1.2,3*o_,1.2*o_,.3*o_,3)],cen=tuple(c),t=t,shake=.03*k*(o<=0)+.18*fl,expo=1.25+.5*fl)
def tralha(i):
    """as coisas que cada um joga no fogo"""
    don.rng=np.random.default_rng(i);m=M()
    if i==0: box(m,(0,0,0),(1.1,.28,1.5),'x',srgb('#8a2f28'));box(m,(.05,0,0),(1.05,.2,1.4),'x',srgb('#e6dac0'))
    elif i==1: box(m,(0,0,0),(1.3,1.6,.12),'x',srgb('#b0803a'));box(m,(0,0,.05),(1.0,1.3,.08),'x',srgb('#d8cbb0'))
    elif i==2: box(m,(0,0,0),(1.2,1.0,1.0),'x',srgb('#7a5634'));box(m,(0,.52,0),(1.3,.14,1.1),'x',srgb('#96703f'))
    elif i==3: lathe(m,[(-.12,.7),(.12,.7)],'x',srgb('#c9a03a'),R=rot('x',90),seg=10);lathe(m,[(.12,.56),(.14,.56)],'x',srgb('#efe6d0'),R=rot('x',90),seg=10)
    else: lathe(m,[(-1.0,.5),(-.3,.62),(.3,.4),(.9,.46),(1.0,.1)],'x',srgb('#a8642c'),seg=8,sz=.4);box(m,(0,1.9,0),(.22,1.9,.14),'x',srgb('#4a2c1a'))
    return static(m)
TRALHA=unico(tralha)
@unico
def campo():
    rg=semente(101);m=ground('#4a4653',90,48,101,.3,6)
    for x,z in PIRAS:
        for i in range(9): a=i*math.pi*2/9;rock(m,(x+1.9*math.cos(a),.05,z+1.9*math.sin(a)),.45,'#5a5560')
        for i in range(4): box(m,(x,.35,z),(.36,.36,2.5),'x',srgb('#1d1719'),eul(10,i*45,0))
    return static(m)
PIRAS=[(0,0),(-9.5,-11),(9,-14),(-2.5,-25),(16,-27),(-17,-26)]
def s_todomundo(u,D,t):
    b=em('todo-mundo','tentando')-.2;L=[campo()];r=np.random.default_rng(8);cs=('#5c4640','#464b58','#5f5344','#4a4d47','#4d4650');mood=dict(G['vigilia'],fog=((.084,.066,.074),.0125,(.018,.015,.026),.95),expo=1.72)
    if u<b:
        z=sm(u/b)
        for j,(x,zz) in enumerate(PIRAS):
            for i in range(4 if j<3 else 3):
                a=math.radians((205,150,60,-40)[i]+j*37 if j else (218,142,68,-70)[i]);R=4.3+.5*(i%2);jo=(i+j)%3==0;c=(t*.42+.27*i+.61*j)%1;th=sm((c-.30)/.16)*(1-sm((c-.62)/.2));ho=.5*(1-sm((c-.30)/.1));A=-40-70*ho+ -10*th;n=(i+2*j)%5
                h,I_=gente(cs[n],'#9a7a66',i+j*4,jo,i%2==0,10+16*th,(12,0,0),(A,0,6),(A,0,-6),(-60+44*th,0,0),(-60+44*th,0,0));yw=math.degrees(math.atan2(-math.sin(a),-math.cos(a)));o=np.array([x+R*math.sin(a),0,zz+R*math.cos(a)]);L.append(put(h,o,yw))
                Ry=rot('y',yw);p0=((I_['L']+I_['R'])/2+[0,.2,.5])@Ry.T+o;p1=np.array([x,.7,zz])
                if c<.40: L.append(put(TRALHA(n),p0,yw))
                elif c<.60: f=(c-.40)/.20;L.append(put(TRALHA(n),p0*(1-f)+p1*f+[0,5.2*f*(1-f),0],R=eul(260*f,yw,140*f)))
                elif c<.95: f=(c-.60)/.35;L.append(put(TRALHA(n),p1+[0,-.9*f,0],R=eul(260,yw,140)));L.append(burst(p1,(c-.60)*2.4,14,'#ff7a30',i,3.4,.07,.7))
            L.append(motes(t,34,(x,11,zz),(2.0,21,2.0),j,'#6a6472',.17,1.6,.9,.9))
        L.append(motes(t,8,(0,1.2,0),(1.4,1.6,1.4),4,'#ff7a30',.06,.6));return tela(join(*L),(6-5.5*z,9.4+1.0*z,27-3*z),(0,3.4,-6),42,mood,[(0,1.6,0,1.9,.70,.20,4.5),(-9.5,1.6,-11,1.6,.6,.18,4),(9,1.6,-14,1.6,.6,.18,4),(5,14,18,1.5,1.15,.95,15)],cen=(0,4,-6),ext=24,t=t)
    v=u-b;w=D-b;z=sm(v/w);k=rampa(v,.15,.9);h,I_=gente('#6a4a44','#a8826a',3,False,False,4+2*k,(10+16*k,0,0),(-40-14*k,0,2-9*k),(-40-14*k,0,-2+9*k),(-34-56*k,0,-16*k),(-34-56*k,0,16*k));c0=h[0].mean(1);o=np.array([-.4,0,2.2]);hm=(I_['L']+I_['R'])/2;m_=np.linalg.norm(c0-I_['L'],axis=1)<1.15;m_|=np.linalg.norm(c0-I_['R'],axis=1)<1.15;g=carvao(tuple(a[m_] for a in h),.95*k,t,3,.34,False);h=join(tuple(a[~m_] for a in h),g);Y=14;L.append(put(h,o,Y));R=rot('y',Y);hw=hm@R.T+o
    for i,(x,zz,yw) in enumerate(((-5.6,-5,60),(5.4,-6,-50),(1.5,-10,0),(-9,-14,40),(8.5,-15,-30))): L.append(put(gente(cs[(i+1)%5],'#9a7a66',i+30,i%2==0,i%2==1,18,(16,0,0),(-50,0,6),(-50,0,-6),(-30,0,0),(-30,0,0))[0],(x,0,zz),yw))
    L+=[motes(t,20,(0,5,-1.5),(2.5,10,2),2,'#77727e',.15,1.4,.9,.7),motes(t,14,hw+[0,.8,0],(1.4,2.2,1.),7,'#ff8a30',.045,.9)];return tela(join(*L),mix((2.4,7.4,14.0),(.9,7.0,11.4),z),mix((-.3,6.6,1.5),(-.2,6.6,2.2),z),42,mood,[(*(hw+[0,.5,.9]),1.9*k,.75*k,.22*k,2.6),(4,9,11,1.25,.95,.80,9),(-6,8,-5,.4,.5,.9,9)],cen=(0,4,0),t=t)
def s_coragem(u,D,t):
    dx=em('coragem','deixar')-.1;ds=em('coragem','descobrir');k=rampa(u,dx,dx+1.7);e=rampa(u,dx+.9,ds+.9);up=rampa(u,ds-.35,D-.35);s=1.1*(1-k)**1.3+.02;p=sitp(t,head=(4+2*math.sin(t*.8)-22*up,16*(1-up)+2,0),spine=(9-13*up,0,0),armR=(-34,0,-6),foreR=(-64+8*up,0,10));f=mixe(expr('sereno'),expr('surpreso',ab=.12,olho=1.06),rampa(u,ds-.2,ds+.5));f=mixe(f,expr('sereno',sorr=.9),rampa(u,D-1.0,D-.4))
    q=posed(p,f,(-.9,0,-1.0),22+4*up,t=t,wind=.08);Wm=q[3];m=M();lathe(m,[(-.32,.30),(.32,.34)],'x',srgb('#a4532c'),seg=9,cap=(1,0));lathe(m,[(.2,.29),(.21,.02)],'x',srgb('#3a1c10'),seg=9);box(m,(.42,0,0),(.12,.42,.1),'x',srgb('#a4532c'));cn=static(m);A,b=Wm['handR'];cn=(cn[0]+[-1.72,3.98,.52])@A.T+b,cn[1],cn[2]
    es=None
    if u>ds+.55: x=(u-ds-.55)/.75;P0,P1=np.array([60,92,-120.]),np.array([-34,58,-130.]);m=M();[m.tri(P0+(P1-P0)*max(0,x-.16*j)+[0,.5-.1*j,0],P0+(P1-P0)*max(0,x-.16*j)-[0,.5-.1*j,0],P0+(P1-P0)*max(0,x-.16*(j+1)),srgb('#fff4d8'),'x',3) for j in range(3)];es=static(m) if x<1.2 else None
    n=join(CAMP,q[:3],cn,fogueira(t,s,np.array([2.9,-.35,2.2]),40) if s>.05 else None,fogo(np.random.default_rng(2).normal(0,1,(6,3))*[.3,.03,.3]+[2.9,.42,2.2],t,.16,.5,.8),motes(t,int(6+50*(1-k)),(2.4,5,1.5),(6,10,5),3),estrelas(e,u*2.2,1100),es);z=sm(u/D);cc=clima('fogo','vigilia',e);cc['fog']=tuple(mix(cc['fog'][0],(.050,.062,.115),e)),.022,tuple(mix(cc['fog'][2],(.012,.016,.044),e)),.9;cc['sunc']=tuple(mix(cc['sunc'],(.42,.55,.95,1.1),e));cc['expo']=1.25+.25*e
    return tela(n,mix((4.6,3.9,15.5),(2.2,2.7,19.5),up),mix((.6,4.3,.2),(-.1,8.7,-3),up),40+5*up,cc,FIRE(t,1.1*(1-k)+.05),cen=(0,4,-1),t=t)
def s_volta(u,D,t):
    d1=em('volta','derrotei')-.14;d2=em('volta','piano')-.22;d3=em('volta','estendi')-.12;d4=em('volta','parei')-.30
    if u<d1: x=u/d1;q=DN(walk(u*6.2,.8,head=(4,0,0)),'serio',(-2.1,.02,7.5-3.2*u),180,t=t,wind=.35,back=-.1);v_,_=velho(t);return tela(join(forno(),bacia(),fogueira(t,1.0),q,put(v_,(1.0,0,-10),0),cinza(t,(0,8,4),170)),(3.6-1.0*x,4.2,24-1.5*x),(.4,6.4,0),42,'forno',[luzf(t,1.0),(1,8,-5,1.6,.7,.25,6)],t=t)
    if u<d2:
        v=u-d1;w=d2-d1;x=v/w;k=rampa(v,.18,w*.92);q,I_=velho(t,34+16*k,coroa=0,cab=(8+20*k,0,0));q=put(q,(1.4,-2.6*sm(k*1.2),-1),-14);c0=q[0].mean(1);r=np.random.default_rng(3);h=np.clip((1.25*k*13-(13-c0[:,1])*.75-r.random(len(c0))*3.2)/2.6,0,1)[:,None,None];T=q[0]*(1-h)+(c0[:,None]+(q[0]-c0[:,None])*.45)*h+h**1.4*np.stack([2.8+4*r.random(len(c0)),2.6*r.random(len(c0))+1,1.5*r.normal(size=len(c0))],1)[:,None]*1.4;m_=h[:,0,0]<.97;q=(T[m_],q[1][m_],q[2][m_])
        K=_rei()['coroa'];yc=min(1,max(0,v-.32)/.55);cr=((K[0]-[0,11.22,.08])*.98)@eul(74*yc+8,-14+120*yc,30*yc).T+[1.2-.4*yc,8.7*(1-yc**2)+1.02*yc**2+.5*abs(math.sin(max(0,v-.87)*9))*max(0,1-(v-.87)*2.2)*(yc>=1),1.0+2.6*yc],K[1],K[2]
        d=DN(idle(t,spine=(8,14,0),head=(8,-8,0)),'triste',(-3.0,0,-3.2),34,t=t,wind=.3,sword=((-.1,4.6,1.4),(.2,-1,.35)),fala=False);return tela(join(forno(),q,cr,d,burst((.8,.4,3.4),v-.87,24,'#c9b8a8',3,5,.10,.5),cinza(t,(0,8,4),150),motes(t,60,(2.5,7,0),(9,12,6),8,'#ff8a30',.07,1.4)),(2.2-1.0*x,4.0-.6*x,18.5-1.4*x),(.0,5.8-.6*x,0),42,'forno',[(3.5,6,5,1.7,.75,.28,7),(-7,8,2,.9,.6,.45,8)],t=t)
    if u<d3:
        v=u-d2;x=v/(d3-d2);tt=t-u+d2+.38*(1-math.exp(-v/.16));q=DN(idle(tt,head=(6,20,0)),'serio',(-.4,0,0),30,t=tt,wind=.2*(1-x),fala=False);K=_rei()['coroa'];cr=((K[0]-[0,11.22,.08])*.98)@eul(82,106,30).T+[-3.6,1.0,2.6],K[1],K[2];return tela(join(forno(),bacia(),fogueira(tt,.95),cr,q,cinza(tt,(0,8,5),300,(24,20,24)),motes(tt,40,(3,6,1),(6,12,6),8,'#ff8a30',.06,1.6)),(1.2-.5*x,6.0,21-1.0*x),(.5,7.0,0),40,dict(G['forno'],expo=1.12),[luzf(0,.95)],t=0)
    if u<d4:
        v=u-d3;w=d4-d3;x=rampa(v,.05,w*.80);T_=mix((1.9,5.0,1.5),(1.62,5.55,2.33),x);yw=52;q=posed(idle(t,head=(4,14,0),spine=(6*x,0,0)),'serio',(-.9,0,-.7),yw,t=t,wind=.15,hand=('L',tuple(T_)),sem=('handL',),fala=False);Wm=q[3];mo=mao_aberta();mo=(mo[0]@Wm['handL'][0].T+Wm['handL'][1],mo[1],mo[2]);h=Wm['handL'][0]@np.array([1.85,3.15,0])+Wm['handL'][1];o=np.array([h[0]*0+3.45,3.0,1.35]);f=fogo(o+np.random.default_rng(2).normal(0,1,(46,3))*[.42,.3,.42],t,.95,3.0,1.15,2)
        fl=1+.12*math.sin(t*11);return tela(join(forno(),q[:3],mo,bacia((3.45,1.2,1.35)),f,motes(t,40,(2.4,6,1.5),(5,6,4),3)),mix((2.6,6.6,11.8),(2.1,6.0,9.0),sm(v/w)),mix((1.4,5.7,.8),(2.0,5.35,1.1),sm(v/w)),38,dict(G['forno'],sunc=(.34,.22,.20,.7)),[(3.3,5.2,2.2,4.2*fl,1.8*fl,.5*fl,3.6)],cen=(1,5,1),t=t)
    v=u-d4;w=D-d4;x=v/w;VOZ['pisca']=0;q=posed(idle(t,head=(2,14,0),spine=(4,0,0)),expr('serio',ox=.07-.02*x,pal=.18,altL=.02,altR=.02,sorr=-.2),(-.9,0,-.7),20,t=t,wind=.05,fala=True);A,b=q[3]['head'];c=A@np.array([.05,8.16,1.2])+b;f=.85+.25*math.sin(t*13)+.12*math.sin(t*29)
    return tela(join(forno(),q[:3],motes(t,24,c+[1.2,0,1],(4,4,2),3,'#ff9a40',.022,1.)),c+[1.3-.3*x,-.05,6.4-.7*x],c+[.0,-.15,0],34,dict(G['forno'],sunc=(.16,.12,.14,.6),amb=((.05,.035,.035),(.08,.07,.09))),[(c[0]+3.0,c[1]-1.2,c[2]+1.8,3.6*f,1.5*f,.42*f,3.2)],cen=tuple(c),t=t,v=.55)
def s_fogoescuro(u,D,t):
    vo=em('fogo-ou-escuro','você');ac=em('fogo-ou-escuro','acende');va=em('fogo-ou-escuro','vai');eb=em('fogo-ou-escuro','aqui');fm=em('fogo-ou-escuro','embaixo',fim=True);tt=u-D;k=rampa(u,-.05,vo+.25);fo=rampa(u,fm-.02,D-.16);ig=rampa(u,fm+.10,D-.10);cl=rampa(u,fm+.02,D-.02)
    a=rampa(u,ac,ac+.35)*(1-rampa(u,va,va+.35));e=rampa(u,va,va+.35)*(1-rampa(u,va+1.0,va+1.5));ap=rampa(u,eb-.15,eb+.2)*(1-fo);s=1.0+.5*a-.55*e;s=s*(1-cl)+1.1*cl
    p0=idle(tt,spine=(0,0,0),head=(-2,(1-k)*18+20*a-24*e,4*a-4*e),armR=(-8-30*ap,0,-8-6*ap),foreR=(-20-30*ap,0,0));p=pm(p0,idle(tt,spine=(-7,-10,0),head=(-8,16,0)),fo);f=mixe(VOZ['expr'],expr('feliz'),fo);h=('L',tuple(mix((1.75,4.4,.6),VIT,fo))) if fo>0 else None
    q=posed(p,f,(0,0,0),58*(1-k),t=tt,wind=.35,hand=h);Wm=q[3];P,_=pele(Wm,BRACO,120);fr=fogo(P,tt,.58*ig,1.7,1.5,1) if ig>.02 else None;n=join(q[:3],forno(),bacia(),fogueira(tt,s),fr,motes(tt,90,(0,7,0),(15,14,12),8,'#ff9a40',.06,2.2))
    ec=dict(G['forno'],sun=(.75,.35,-.5),sunc=(.10,.07,.08,.5),amb=((.010,.008,.011),(.018,.018,.030)),fog=((.075,.036,.024),.0125,(.012,.008,.012),.95));G['_e']=ec;cc=clima('_e','forno',cl);sd=np.array([5.6,8.0,1.1]);l=(5.2*s)*(1+.10*math.sin(tt*11));z=sm(u/fm)
    e0=mix((1.0,7.9,17.0),(.3,8.1,14.2),z);a0=mix((.2,8.6,0),(0,8.9,0),z);C0,A0,F0=CAM0;fs=[tuple(mix((*sd,l,l*.42,l*.12,4.6),luzf(tt,1.1),cl)),(1.4,7.5,3.2,2.6*ig,1.1*ig,.32*ig,5),(-6,9,-4,.20*(1-cl),.26*(1-cl),.50*(1-cl),9)]
    return tela(n,mix(e0,C0,cl),mix(a0,A0,cl),40+(F0-40)*cl,cc,fs,shake=.012*cl,t=tt,expo=cc['expo'])
SC={'lenha':s_lenha,'festa':s_festa,'faisca':s_faisca,'reino':s_reino,'medo-do-rei':s_medo,'mil-anos':s_milanos,'proxima':s_proxima,'profecia':s_profecia,'outra-voz':s_outravoz,'cinzas':s_cinzas,'espelho':s_espelho,'escolha':s_escolha,'soma':s_soma,'chapeu':s_chapeu,'todo-mundo':s_todomundo,'coragem':s_coragem,'volta':s_volta,'fogo-ou-escuro':s_fogoescuro}
# o que cada momento dispara (aparece em planos/README.md)
MOMENTO={
 'lenha':dict(venceu='a primeira palavra gigante queima',virou='ele olha para o público, já carvão',lenha='a segunda palavra bate'),
 'festa':dict(acendi='a fogueira acende',fiquei='ele abre os braços e olha em volta',fogo='o fogo sobe pelo braço'),
 'faisca':dict(começo='ele some e a câmera vai para o centro',nasceu='a chama nasce e a cor se espalha',quem='as pessoas chegam perto do fogo',virou='o rei surge gigante atrás'),
 'reino':dict(fogo='o rei ergue a mão em chamas e as torres sobem',ergueu='fim do gesto',ele_1='as luzes piscam e apagam'),
 'medo-do-rei':dict(porque='o rei começa a recuar',nossa='as sombras ficam maiores que ele',então='corte para o rosto do rei',usou='ele anda até a fogueira',lenha='ele entra no fogo'),
 'mil-anos':dict(fogo='as chamas crescem',voltou='clarão',ficou='o céu gira, as torres caem e o contador sobe'),
 'proxima':dict(maldição='corte para as pessoas de pé',morre='todas caem',levanta='levantam com os olhos em brasa',fogo='corte para a brasa com ele ao fundo',aqui='ele se vira, surpreso',você='aponta para si mesmo'),
 'profecia':dict(escolhido='a coroa desce',rei='a coroa pousa no chapéu',bonito='ele sorri, câmera perto',preço='a câmera sobe e mostra a sombra em chamas'),
 'outra-voz':dict(outra='os olhos se abrem',apagaram='os olhos piscam',planos='as correntes puxam os pulsos'),
 'cinzas':dict(encontra_1='corte da porta para o velho de perto',música='corte para os dois frente a frente, sol vermelho'),
 'espelho':dict(futuro='o fogo passa e o velho vira o Donecker',esperando_fim='o fogo passa e volta ao velho'),
 'escolha':dict(acender='o lado do fogo cresce, ele olha para lá',ou='o fogo baixa, ele olha para o escuro',jogo='a câmera recua, ele olha os dois lados'),
 'soma':dict(sabe_fim='livre',terceiro='o guerreiro se levanta',soma='silhuetas correm para dentro dele',alimentou='ele fica maior e brilha',troca='golpe de espada',estilo='golpe de lança',luta='golpe de cajado, com explosão'),
 'chapeu':dict(fogueira='o som da rachadura cresce',tem='o elmo se parte'),
 'todo-mundo':dict(tentando='corte para uma pessoa olhando as mãos em brasa'),
 'coragem':dict(deixar='o fogo baixa',descobrir='ele olha para cima e as estrelas aparecem'),
 'volta':dict(derrotei='corte: o velho vira cinza e a coroa cai',piano='corte: tudo congela em volta dele',estendi='corte: a mão se aproxima do fogo',parei='corte: close nos olhos'),
 'fogo-ou-escuro':dict(você='ele termina de se virar',acende='o lado do fogo cresce',vai='o lado escuro cresce',fogo='entra o primeiro texto',ou_1='entra o "OU"',escuro='entra o segundo texto',aqui='ele aponta para baixo',embaixo_fim='ele ergue o braço em chamas e emenda no gancho')}
EMO={'lenha':'serio','faisca':'curioso','profecia':'curioso confiante feliz ironico','outra-voz':'medo surpreso medo triste ironico','coragem':'sereno serio sereno','volta':'serio','fogo-ou-escuro':'curioso ironico sereno'}
def titulos(a,name,u,D,t):
    """textos grandes de 'voce virou lenha', sincronizados com a fala"""
    im=a.astype(np.float32)
    if name=='lenha':
        v=em('lenha','venceu');le=em('lenha','lenha');q=v+.10
        if v-.02<=u: k=min(1,max(0,(u-q)/.95));
        else: return a
        if k<1: im=zoom(lambda i:queima(i,'VENCEU',400,198,t,k),im,1+.28*max(0,1-(u-v)/.12),400)
        if k>.25: b=max(0,1-(u-le)/.55) if u>=le-.02 else 0;im=zoom(lambda i:brasa_txt(i,'LENHA',400,236,t,min(1,(k-.25)/.75),b*1.1),im,1+.20*max(0,1-(u-le)/.14)*(u>=le-.02)+.03*rampa(u,q+1,D),400)
    elif name=='mil-anos':
        a0=em('mil-anos','ficou')-.35;k=min(1,max(0,u-a0)/(D-a0-.35));e=k*k*(3-2*k)
        if u<a0: return a
        n=int(round(1000*e));al=min(1,(u-a0)/.2);b=max(0,1-(u-(D-.35))/.3) if n>=1000 else 0;im=zoom(lambda i:pinta(pinta(i,mascara(f'{n}',330,190)[1],(12,5,3),.85*al),mascara(f'{n}',330,190)[0],(255,190,84),al),im,1+.16*b,330);im=pinta(pinta(im,mascara('ANOS',455,64)[1],(12,5,3),.85*al),mascara('ANOS',455,64)[0],(251,243,230),al)
        for j in[q for q in _mk if isinstance(q[0],str) and q[0].isdigit()]: _mk.pop(j)
    elif name=='escolha':
        ac=em('escolha','acender');vi=em('escolha','ou');jg=em('escolha','jogo');f1=rampa(u,ac-.1,ac+.25)*(1-rampa(u,vi-.25,vi));f2=rampa(u,vi+.25,vi+.7)*(1-rampa(u,jg-.5,jg-.2))
        if f1>.02: im=brasa_txt(im,'ACENDER',380,150,t,f1,0,min(1,f1*1.6))
        if f2>.02: o=mascara('DEIXAR APAGAR',380,104);im=pinta(pinta(im,o[1],(4,3,6),.85*f2),o[0],(150,158,186),f2*(.80+.2*math.sin(t*3)))
    elif name=='fogo-ou-escuro':
        fg=em('fogo-ou-escuro','fogo');es=em('fogo-ou-escuro','escuro');ou=em('fogo-ou-escuro','ou',1);fm=em('fogo-ou-escuro','embaixo',fim=True);al=1-rampa(u,fm-.05,fm+.22)
        if u<fg-.05 or al<=.01: return a
        k=rampa(u,fg-.05,fg+.18);im=zoom(lambda i:brasa_txt(i,'FOGO',300,196,t,k,.8*max(0,1-(u-fg)/.4),al),im,1+.2*max(0,1-(u-fg)/.15),300)
        if u>ou-.03: m=mascara('OU',412,66);im=pinta(pinta(im,m[1],(8,4,4),.85*al),m[0],(251,243,230),al)
        if u>es-.03: m=mascara('ESCURO?',526,168);z=al*rampa(u,es-.03,es+.15);im=zoom(lambda i:pinta(pinta(i,m[1],(4,3,8),.92*z),m[0],(148,158,192),z),im,1+.2*max(0,1-(u-es)/.15),526)
    else: return a
    return np.clip(im,0,255).astype(np.uint8)
# ---- som: EV[cena] = lambda duracao: [(arquivo em public/audio/sfx, instante na cena, volume)]
def _soma(d):
    g=[em('soma','troca')-.32,em('soma','estilo')-.75,em('soma','luta')-.22];f=g[1:]+[d];t1=em('soma','terceiro');al=em('soma','alimentou');L=[('3d/sobe',t1-.05,.8),('3d/ruir',t1-.1,.5),('3d/olho',al-.5,.5)]
    for i,(a,b) in enumerate(zip(g,f)): h=a+min(b-a,1.15)*.5;L+=[('whoosh',h-.38,.9),(('blade','blade','3d/explode')[i],h-.06,(.9,.8,1.)[i]),('impact',h,(.7,.8,.9)[i])]
    return L
EV={
 'lenha':lambda d:[('3d/sobe',0,.55),('riser',.22,.55),('3d/explode',1.27,1.25),('impact',1.30,.9),('3d/apaga',em('lenha','venceu')+.10,.7),('impact',em('lenha','lenha')-.02,1.15),('3d/sobe',em('lenha','lenha')-.10,.8)],
 'festa':lambda d:[('3d/apaga',.05,.5),('3d/sobe',em('festa','acendi')+.22,.95),('3d/vento',em('festa','fiquei')+.6,.30),('3d/olho',em('festa','fogo')-.25,.35),('3d/sobe',em('festa','fogo')-.05,1.0)],
 'faisca':lambda d:[('whoosh',em('faisca','começo')-.55,.7),('3d/vento',.4,.42),('ember-pop',em('faisca','nasceu')-.05,1.2),('3d/sobe',em('faisca','nasceu')-.05,.9),('3d/explode',em('faisca','nasceu')+.12,.45),('3d/coroa',em('faisca','virou'),.35),('3d/olho',em('faisca','virou')-.1,.45)],
 'reino':lambda d:[('whoosh',.25,.5),('3d/sobe',em('reino','fogo')-.1,.6),('3d/ruir',em('reino','fogo')+.1,1.0),('impact',em('reino','ergueu')+.35,.5),('ember-pop',em('reino','ele',1)+.05,.9),('ember-pop',em('reino','ele',1)+.35,.7),('3d/apaga',em('reino','ele',1)+.55,1.1),('impact',em('reino','ele',1)+.67,.6)],
 'medo-do-rei':lambda d:[('3d/olho',em('medo-do-rei','porque')-.2,.55),('impact',em('medo-do-rei','nossa'),.7),('whoosh',em('medo-do-rei','então')-.3,.5),('riser',em('medo-do-rei','lenha')-1.15,.6),('3d/explode',em('medo-do-rei','lenha')-.10,1.1)],
 'mil-anos':lambda d:[('3d/sobe',em('mil-anos','voltou')-.1,.8),('whoosh',em('mil-anos','ficou')-.1,.5),('3d/ruir',em('mil-anos','ficou')+.25,.85),('3d/vento',.2,.25),('impact',d-.55,.8)],
 'proxima':lambda d:[('3d/apaga',.35,.6),('3d/olho',em('proxima','maldição')-.2,.5),('3d/racha',em('proxima','levanta')-.05,.55),('whoosh',em('proxima','fogo')-.45,.5),('ember-pop',em('proxima','você'),.8)],
 'profecia':lambda d:[('3d/coroa',.35,.22),('riser',em('profecia','rei')-1.05,.30),('3d/coroa',em('profecia','rei')+.05,.75),('3d/sobe',em('profecia','bonito')+.1,.45),('whoosh',em('profecia','preço')-.30,.7),('3d/sobe',em('profecia','preço')+.2,.7)],
 'outra-voz':lambda d:[('whoosh',.02,.9),('riser',.05,.5),('impact',1.13,1.2),('3d/ruir',1.15,.35),('3d/olho',em('outra-voz','outra')-.15,.95),('3d/apaga',em('outra-voz','apagaram')-.05,.6),('3d/corrente',em('outra-voz','planos')-.50,.95)],
 'cinzas':lambda d:[('3d/porta',.15,.85),('3d/vento',1.4,.35)],
 'espelho':lambda d:[('3d/sobe',em('espelho','futuro')-.62,1.0),('3d/sobe',em('espelho','esperando',fim=True)-.18,.8)],
 'escolha':lambda d:[('3d/sobe',em('escolha','acender')-.1,.9),('whoosh',em('escolha','ou')-.35,.5),('3d/vento',em('escolha','ou')-.2,.45),('3d/olho',em('escolha','jogo')-.2,.35)],
 'soma':_soma,
 'chapeu':lambda d:[('3d/racha',.45,.9),('riser',em('chapeu','tem')-1.15,.45),('3d/racha',em('chapeu','tem')-.12,1.),('3d/explode',em('chapeu','tem')-.08,.8)],
 'todo-mundo':lambda d:[('3d/vento',.1,.35)]+[('ember-pop',x,.45) for x in(.9,1.7,2.6,3.3)]+[('3d/sobe',em('todo-mundo','tentando')+.2,.35)],
 'coragem':lambda d:[('3d/apaga',em('coragem','deixar')+.1,.8),('3d/coroa',em('coragem','descobrir')+.1,.30)],
 'volta':lambda d:[('3d/apaga',em('volta','derrotei')+.25,.6),('3d/queda',em('volta','derrotei')+.73,.55),('3d/coracao',em('volta','estendi')+.05,.9),('3d/coracao',em('volta','estendi')+1.0,1.1)],
 'fogo-ou-escuro':lambda d:[('3d/sobe',em('fogo-ou-escuro','acende')-.05,.7),('3d/apaga',em('fogo-ou-escuro','vai'),.6),('riser',d-1.12,.35),('3d/sobe',em('fogo-ou-escuro','embaixo',fim=True)+.08,.75)]}
def curvas(S,tot):
    """volumes ao longo do video: trilha, fogueira, entradas do piano (inicio, fim, volume) e fade final"""
    a=lambda c,*k,**q:S[c][0]+em(c,*k,**q);mu,fe,vo,pp=a('cinzas','música')-.12,sum(S['espelho']),S['volta'][0],a('volta','parou')+.02;f=lambda c:S[c][0];z=a('reino','ele',1)+.65
    tr=[(0,.0),(1.25,.10),(1.4,.62),(5.6,.5),(z,.5),(z+.08,.10),(f('medo-do-rei')+.3,.5),(f('cinzas'),.5),(mu-1.6,.30),(mu-.2,0),(fe+.2,0),(fe+2.2,.42),(f('soma'),.5),(f('soma')+1.5,.70),(sum(S['chapeu'])-.2,.66),(f('todo-mundo')+1,.38),(f('volta')-3,.34),(f('volta')-.3,0),(tot,0)]
    fo=[(0,1.5),(5.5,1.),(f('festa')+.75,.10),(a('festa','acendi')+.2,.10),(a('festa','acendi')+.5,.8),(f('faisca')-.05,.9),(f('faisca'),.02),(a('faisca','nasceu'),.02),(a('faisca','nasceu')+.6,.8),(z,.7),(z+.1,.08),(a('medo-do-rei','então'),.45),(a('medo-do-rei','lenha'),1.3),(f('proxima')-.05,1.1),(f('proxima')+1.4,.15),(f('outra-voz')-.05,.35),(f('outra-voz'),0),(f('cinzas')+1,.10),(fe,.35),(f('escolha')+.3,.6),(a('escolha','ou')-.2,.8),(a('escolha','ou')+.6,.12),(f('soma'),.6),(f('soma')+2,1.),(sum(S['chapeu']),.9),(f('todo-mundo')+.3,.15),(f('coragem')+.2,.75),(a('coragem','deixar'),.5),(sum(S['coragem'])-.4,.03),(vo,.55),(pp,.42),(a('volta','estendi'),1.0),(a('volta','parei')-.32,1.2),(a('volta','parei')-.28,.22),(f('fogo-ou-escuro'),.35),(a('fogo-ou-escuro','acende'),.5),(a('fogo-ou-escuro','acende')+.4,1.),(a('fogo-ou-escuro','vai')+.4,.3),(tot-.9,.4),(tot,1.5)]
    return tr,fo,[(mu,fe+1.6,.62),(vo-.05,pp,.62)],.03
