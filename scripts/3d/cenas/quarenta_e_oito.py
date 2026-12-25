"""Primeiro video 3D: o jogador que morreu 47 vezes (cenas queda ... final)"""
from pecas import *
# ---- cenas: f(tempo na cena, duracao, tempo total)
def s_queda(u,D,t):
    hit=.85;a=172-112*min(1,max(0,(u-.12)/(hit-.12)))**2.6;k=sm((u-hit)/.45);fly=max(0,u-hit);sl=min(1,fly/.7)
    y=max(0,7*sl*(1-sl))+.75*k;d=DN(stance() if u<hit else fallpose(k),('medo' if u<hit+.1 else 'dor'),(0,y,-2.5*sm(fly/.8)),t=t,wind=.5+.8*(u>hit),back=.4,sword=GUARD if u<hit else None)
    q=join(RUIN,d,put(giant(t,a),(-5.2,-.4,21)),MOON,burst((0,.5,1),u-hit,130,v=26,sz=.3),burst((0,.5,1),u-hit,60,'#8fa0c0',5,18,.5,1.2),motes(t,40,(0,8,6),(22,16,24),8,'#9fc0ff',.045,.35))
    fl=max(0,1-fly/.35) if u>hit else 0
    return cam(q,(4.5-4*sm(u/D),2.6+7*sm(fly/1.4),-15.5-6.5*sm(fly)),(-1.0,8.6-2.4*sm(fly/1.5),6),56,'lua',[(0,3,0,9*fl,5*fl,2*fl,9),(-5,28,12,1.6,.35,.12,5)],(0,6,4),26,.5*max(0,1-fly/.6)*(u>hit),t,expo=1.35+1.6*fl)
def s_contador(u,D,t):
    n=9;x=min(.9999,(u/(D*.80))**.8)*n;i=int(x);f=x-i;k=sm((f-.18)/.4) if u<D*.8 else 1;r=np.random.default_rng(i);y=r.uniform(-150,150);p=(r.uniform(-1.5,1.5),.75*k+5*k*(1-k),0)
    d=DN(fallpose(k),'dor' if k>.35 else ('surpreso','medo','bravo','medo','ironico')[i%5],p,y,t=t,wind=.8,fala=k<.35);ang=math.pi+[.0,.5,-.45,.25,-.7,.7,-.2,.35,0][i%9]
    q=join(GREY,MOON,put(giant(t,60+110*(1-min(1,f*5)) if u<D*.8 else 40),(p[0]-5,-.4,24)),d,burst((p[0],3,0),(f-.15)*D*.8/n,50,seed=i,v=16),motes(t,30,(0,6,0),(20,14,20),4,'#ff7a40',.05,.8))
    fl=max(0,1-abs(f-.2)/.12) if u<D*.8 else 0
    return cam(q,(15*math.sin(ang),3+r.uniform(1,5),15*math.cos(ang)),(p[0],4.6-1.6*k,2),50,'lua',[(p[0]+2,4,3,6*fl,2*fl,1*fl,8)],shake=.3*fl,t=t)
def s_despertar(u,D,t):
    k=sm((u-D*.42)/(D*.42));a=1-sm((u-D*.4)/(D*.3));p={'root':(-86*a,0,0),'bob':-3.05*math.sin(math.pi*k)*.55,'thighL':(-70*math.sin(math.pi*k),0,4),'thighR':(-60*math.sin(math.pi*k),0,-4),'shinL':(72*math.sin(math.pi*k),0,0),'shinR':(66*math.sin(math.pi*k),0,0),'spine':(16*math.sin(math.pi*k),0,0),'head':(4,30*k,0),'armL':(-20*a,0,25*a+4),'armR':(-20*a,0,-25*a-4)}
    q=join(CAMP,DN(p,mixe(expr('dormindo'),expr('surpreso') if u<D*.72 else VOZ['expr'],sm((u-D*.36)/.25)),(-.9,.75*a,1.2+3*a),25,t=t,wind=.12),flame((2.9,.35,2.2),t),motes(t,46,(2.4,5,1.5),(6,10,5),3))
    return cam(q,(-3+3*sm(u/D),2.2+3*k,16.5),(.8,2.2+2.4*k,1),42,'fogo',FIRE(t),(0,4,-1),expo=1.25*sm((u-D*.18)/(D*.2)))
def s_fogueira(u,D,t):
    k=sm(u/D);q=join(CAMP,DN(sitp(t,**gesto(t,.8,-42,-28)),None,(-.9,0,-1.0),38,t=t,wind=.08),flame((2.9,.35,2.2),t,1.1),motes(t,60,(2.4,5,1.5),(6,10,5),3));a=math.radians(48-52*k)
    return cam(q,(1+13.5*math.sin(a),4.6-.6*k,.6+13.5*math.cos(a)),(.6,3.5,.2),38,'fogo',FIRE(t,1.1),(0,4,-1))
def s_maldicao(u,D,t):
    c=D*.42;x=max(0,u-c)/(D-c)*3;f=x%1;k=0 if u<c else (sm(f/.35) if f<.5 else 1-sm((f-.55)/.4));gl=.5+.5*math.sin(t*5);m=M()
    for i in range(30):
        a=i*math.pi/15+t*.5;r=4.5+.18*math.sin(i*3+t*7);p=lambda r,a:np.array([r*math.cos(a),7.2+r*math.sin(a),-5.]);h=.55+.45*math.sin(i*2.3+t*9)
        m.tri(p(r-.16,a),p(r-.16,a+.22),p(r+h,a+.17),srgb('#ff6a1c'),'x',2.6)
    d=DN(idle(t,**gesto(t,.5)) if k<=0 else fallpose(k),mixe(VOZ['expr'],expr('dor'),sm(k*2)),(0,.75*k,0),t=t,wind=.4)
    z=sm(u/D);q=join(GREY,d,static(m),motes(t,60,(0,6,-2),(14,14,8),3,'#ff7a30',.06,2.4));return cam(q,(1.5-3*z,3.4,21-3.5*z),(0,5.4-.8*k,0),40,'breu',[(0,7.2,-3.5,2.6+gl,.9,.2,6),(-5,3,7,.55,.25,.12,7)])
def s_preco(u,D,t):
    k=u/D;L=[]
    for i in range(6):
        g=i/5;p=idle(t*(1-g*.7)+i,spine=(4+20*g,0,0),head=(6+26*g,8*math.sin(t*.6+i)*(1-g),0));L.append(tint(DN(p,('ironico','serio','triste','medo','vazio','vazio')[i],(-5.6*i,0,0),t=t+i,wind=.2*(1-g),fala=i<4),'#77757c',min(1,g*1.15)))
    x=1-29.5*sm(k*.98);q=join(GREY,*L,motes(t,90,(x,6,2),(22,14,14),5,'#a8a4a8',.07,-.9,.9));return cam(q,(x+4.5,5.4,14.5),(x-.8,5.2,0),40,'cinza',[(3,6,7,1.9,.9,.35,6)],(x,4,0))
def s_vazios(u,D,t):
    k=sm(u/D);L=[]
    for i in range(17):
        r=np.random.default_rng(i+40);a,R=r.uniform(0,6.28),r.uniform(6,24);v=r.uniform(.5,1.1);h=r.uniform(0,360);x=R*math.cos(a)+math.sin(math.radians(h))*v*(u-D/2);z=R*math.sin(a)-4+math.cos(math.radians(h))*v*(u-D/2)
        if math.hypot(x,z)<3.2 or (z>8 and abs(x)<5): continue
        L.append(figurante(i,VAZ[i%4],(x,.12*abs(math.sin(t*2.2+i)),z),0,R=rot('y',h)@rot('z',5*math.sin(t*2.2+i))))
    q=join(GREY,DN(idle(t,head=(-2,50*math.sin(u*.9),0)),None,t=t,wind=.25),*L,motes(t,80,(0,6,2),(26,14,20),5,'#a8a4a8',.06,-.7,.9));return cam(q,(-3+4*k,4.2+4.5*k,13+9*k),(0,4.8,0),46,'cinza',[(2,6,6,1.0,.55,.25,6)],ext=26)
def s_nome(u,D,t):
    k=sm((u-D*.42)/(D*.14))*(1-sm((u-D*.90)/(D*.08)));z=sm(u/D);n=put(DEAD if k<.5 else LIVE,(0,.03*math.sin(t*2),0),-14+5*math.sin(t*.7));n=(n[0],n[1],n[2])
    L=[put(VAZ[i%4],(-9+i*5,0,-9-3*(i%2)),30*i) for i in range(5)] if k<.5 else []
    q=join(GREY if k<.5 else CAMP,n,*L,motes(t,60,(0,6,2),(12,12,10),5,'#ffb060' if k>.5 else '#a8a4a8',.05,1 if k>.5 else -.7,2.2 if k>.5 else .9))
    fl=max(0,1-abs(k-.5)*3) if 0<k<1 else 0
    return cam(q,(2.2-1.2*z,7.4,11-2.8*z),(0,6.7,0),40,'fogo' if k>.5 else 'cinza',[(4,6,6,3.2,1.6,.6,7)] if k>.5 else [],expo=1.3+3*fl)
def s_pergunta(u,D,t):
    k=sm(u/D);q=join(GREY,DN(idle(t,head=(0,-34+38*sm(u/(D*.5)),0),**gesto(t,1)),None,t=t,wind=.25),*[figurante(i,VAZ[i%4],(-12+i*4.6,.1*abs(math.sin(t*2+i)),-10-4*(i%2)),40*i+t*6) for i in range(6)],motes(t,60,(0,7,2),(14,12,10),5,'#a8a4a8',.05,-.7,.9))
    return cam(q,(1.6-1.4*k,7.2,11.5-3*k),(0,7.5,0),42,'cinza',[(4,8,7,1.7,.85,.35,7)])
def s_motivo(u,D,t):
    k=sm((u-D*.5)/(D*.4));s=.16+.95*k;up=sm((u-D*.72)/(D*.24))
    p=sitp(t);b=idle(t,head=(4,24,0));p={j:tuple(mix(p.get(j,(0,0,0)),b.get(j,(0,0,0)),up)) if j!='bob' else p['bob']*(1-up) for j in set(p)|set(b)}
    q=join(CAMP,DN(p,None,(-.9,0,-1+.9*up),40,t=t,wind=.1+.2*up),flame((2.9,.35,2.2),t,s),motes(t,int(8+70*k),(2.4,5,1.5),(6,10,5),3));z=sm(u/D);return cam(q,(6-4*z,3.2+1.8*up,12.5+3*up),(1.1,2.7+1.9*up,.5),38,'fogo',FIRE(t,.22+1.0*k),(0,4,-1),expo=1.05+.25*k)
def s_guerreiro(u,D,t):
    if u<D*.66:
        k=u/(D*.66);laugh=.05*math.sin(t*19)*(1 if .28<k<.5 else 0)
        q=join(CAMP,put(SIT,(-.5,laugh,-1.0),38),DN(idle(t,head=(4,0,0),**gesto(t,.6)),None,(6.6,0,.2),-75,t=t,wind=.15),flame((2.9,.35,2.2),t),motes(t,46,(2.4,5,1.5),(6,10,5),3));return cam(q,(5.5-4*sm(k),5.0,27-2.5*k),(2.9,4.3,0),42,'fogo',FIRE(t),(1,4,-1))
    v=u-D*.66;Dd=D*.34;k=sm(v/Dd);q=join(RUIN,put(LOST,(0,.05*math.sin(t*3),4-2.5*k),180,R=rot('y',180)@rot('z',6*math.sin(t*1.7))),DN(idle(t,head=(-2,0,0)),'medo',(2.6,0,-6),t=t,wind=.3),motes(t,40,(0,6,2),(18,12,16),8,'#9fc0ff',.045,.35))
    return cam(q,(-2.6+1*k,7.2,-20+2.5*k),(.9,5.4,2),42,'lua',[(0,8,0,.9,.25,.1,4)],(0,4,0),expo=1.15)
def s_tela(u,D,t):
    off=u>D*.80;z=sm(u/(D*.8));m=M()
    box(m,(0,-.3,0),(40,.6,40),'x',srgb('#3a2c2a'));box(m,(0,9,-6),(40,20,.5),'x',srgb('#2c2734'));box(m,(0,3,-2.2),(11,.4,5),'x',srgb('#6a4630'))
    for x in(-5,5): box(m,(x,1.4,-2.2),(.4,2.8,4.4),'x',srgb('#4c3222'))
    box(m,(0,3.5,-2.6),(2.4,.6,1.2),'x',srgb('#17161b'));
    for x in(-4.05,4.05): box(m,(x,6.6,-2.6),(.4,5.4,1.6),'x',srgb('#17161b'))
    for y in(3.95,9.25): box(m,(0,y,-2.6),(8.5,.4,1.6),'x',srgb('#17161b'))
    for x,y,c in((-7.5,9.5,'#7a2c22'),(7.4,10,'#2d4c60')): box(m,(x,y,-5.6),(2.6,3.6,.1),'x',srgb(c))
    box(m,(1.4,3.35,-.6),(1.5,.28,.7),'x',srgb('#26242c'));box(m,(-4.4,3.7,-.9),(.7,1,.7),'x',srgb('#a4452c'))
    back=slab((0,6.6,-3.35),(7.8,5.2,.1),'#0a0a0e' if off else '#2a3654',0 if off else 1);L=[static(m),back]
    if not off:
        n=int(u*1.15);f=u*1.15-n;k=sm((f-.55)/.2);d=DN(fallpose(k) if k else walk(u*7),'dor' if k>.3 else 'determinado',(0,.75*k,0),62,t=t,wind=.3);L+=[put(d,(-1.6+f*2.6,4.2,-2.5),s=.42),put(flame((0,0,0),t,.6),(2.9,4.2,-2.5))]
    on=0 if off else 1;fl=1 if off and u<D*.80+.06 else 0
    q=join(*L);return cam(q,(4.5-4.4*z,8.2,31-11.5*z),(0,6.0,-2.5),40,'breu',[(0,6.6,1.0,.9*on,1.2*on,2.0*on,8),(9,14,8,1.0,.55,.32,14)],expo=1.5 if on else 1.5+2*fl)
def s_parado(u,D,t):
    k=sm(u/D);p=idle(1.0,spine=(9,0,0),head=(18,0,0));q=join(GREY,tint(DN(p,mixe(expr('triste'),expr('vazio'),sm(u/(D*.7))),t=1+.15*u,wind=.05,fala=u<D*.45),'#77757c',.35+.65*sm(u/(D*.6))),motes(t,150,(0,8,4),(26,18,26),5,'#b5b0b4',.075,-1.3,.9));l=1-sm((u-D*.35)/(D*.5));return cam(q,(1.5*k,6.2+3*k,12+17*k),(0,5.2,0),40,'cinza',[(3,8,6,1.5*l,.9*l,.4*l,7)],expo=1.2-.72*sm((u-D*.35)/(D*.6)))
def snow(t,c): return motes(t,190,c,(34,24,34),6,'#eef4ff',.09,-4,1.1,1.2)
def s_neve(u,D,t):
    a=D*.60;k=sm((u-a)/(D-a));z=-3+.12*math.sin(t*23)*(u<a)+7*k;Rc=rot('x',-math.degrees(math.atan(SL)));o=lambda z:(0,SL*z+.05,z);L=[put(CAR,o(z),R=Rc)];cm=sm((u-a+.6)/1.)
    for i in range(3 if cm>.01 else 0):
        zz=z-6.2-9*(1-cm)-.4*abs(i-1);L.append(put(HELP[i],(-2.1+2.1*i+(1-cm)*(i-1)*3,SL*zz+.12*abs(math.sin(t*6+i)),zz),R=rot('x',14*cm)))
    q=join(SNOW,TREES,*L,snow(t,(0,8,0)),motes(t,60,(0,SL*z+1.2,z-4.6),(4.5,2.4,3),3,'#ffffff',.13,7,1.1,.8) if u<a+.8 else None);v=sm(u/D)
    if u<a*.52: c=u/(a*.52);return cam(q,(9.5-3.5*c,5.6-1.2*c,z+17-3*c),(-.3,2.6+SL*z,z),40,'neve',[(0,2.5+SL*z,z+8,3,2.4,1.2,7)],(0,3,0),26,.05,t)
    return cam(q,(23-3*v,8.5+1*v,1-7*v),(0,3.2+SL*z,z-2.6*cm),42,'neve',[(0,2.5+SL*z,z+9,4.5,3.6,1.8,8),(0,2.5+SL*z,z-6,2.2,.35,.2,5)],(0,3,0),26,.05*(u<a),t)
def s_sumiram(u,D,t):
    k=sm(u/D);z=10+13*k;Rc=rot('x',-math.degrees(math.atan(SL)));L=[put(CAR,(0,SL*z+.05,z),R=Rc)];f=sm((u-D*.5)/(D*.45))
    for i in range(3):
        zz=-3-1.2*abs(i-1)-6*f;q=put(HELP[i],(-3+3*i,SL*zz,zz),180*sm((u-D*.42)/(D*.15)));L.append((q[0],q[1]*(1-f)+np.array([.20,.25,.36])*f*1.2,q[2]))
    if f>.93: L=L[:1]
    q=join(SNOW,TREES,*L,snow(t,(0,8,0)));return cam(q,(7.5-2*k,9.5+1.5*k,-25-2*k),(0,4.6,3),44,'neve',[(0,2.5+SL*z,z+9,4.5,3.6,1.8,8),(0,2.5+SL*z,z-6,2.6,.4,.2,6)],(0,3,0),28)
def s_ajuda(u,D,t):
    k=sm((u-D*.18)/(D*.12))*(1-sm((u-D*.80)/(D*.14)));L=[]
    if k>.02:
        for x,i in((-4.3,0),(4.3,1)):
            p=stance();d=tint(DN(p,'determinado',(x,.0,-1),t=t+i,wind=.4,back=.3,sword=GUARD,sem=('hat',),fala=False) if i==0 else put(HELP[1],(x,.06*math.sin(t*3),-1),8*math.sin(t)),'#ffc04a',1);L.append((d[0],d[1]*1.0*k+.001,np.full(len(d[2]),1.0+.35*k)))
    q=join(RUIN,DN(stance(head=(-14,16*math.sin(u*1.4),0)),None,(0,0,0),t=t,wind=.4,back=.3,sword=GUARD),*(L if k>.3 else []),put(giant(t),(5,-.4,33)),MOON,motes(t,int(30+80*k),(0,5,-1),(15,12,8),8,'#ffcf6a',.07,1.8));v=sm(u/D)
    return cam(q,(-2.5+3.5*v,4.8,-24+2*v),(.4,8.0,6),50,'lua',[(-4.6,5,-1,2.2*k,1.4*k,.4*k,6),(4.6,5,-1,2.2*k,1.4*k,.4*k,6),(5,28,26,1.6,.35,.12,5)],(0,6,4),26)
def s_mensagem(u,D,t):
    up=sm((u-D*.66)/(D*.16));dr=sm((u-D*.80)/(D*.14));p=sitp(t);b=idle(t,head=(0,0,0),spine=(0,0,0));p={j:tuple(mix(p.get(j,(0,0,0)),b.get(j,(0,0,0)),up)) if j!='bob' else p['bob']*(1-up) for j in set(p)|set(b)}
    gh=sm((u-D*.42)/(D*.08))*(1-sm((u-D*.86)/(D*.1)));L=[]
    if gh>.3: d=put(HELP[0],(-5.4,.05*math.sin(t*2),.2),62);d=tint(d,'#ffc04a',1);L=[(d[0],d[1]*gh,np.full(len(d[2]),1.25))]
    sw=(tuple(mix((-.2,5.2,1.5),(-.1,5.6,1.6),dr)),(-.62,1,.2)) if u>D*.80 else None
    q=join(CAMP,DN(p,None,(-.9,0,-1+.9*up),22-14*up,t=t,wind=.1+.25*up,sword=sw),flame((2.9,.35,2.2),t,1+.35*dr),*L,motes(t,60,(1,5,1.5),(11,10,6),3));v=sm(u/D);return cam(q,(-2+2.4*v,3.6+1.4*up,17+1.5*up),(-.2,3.4+1.9*up,0),42,'fogo',FIRE(t,1+.3*dr)+[(-5.4,5,1,1.3*gh,.8*gh,.2*gh,4)],(0,4,-1))
def s_48(u,D,t):
    C1=max(1.2,D-1.9)
    if u<C1:
        k=sm(u/C1);q=join(RUIN,DN(stance(.8,head=(-4,10,0)),None,(0,0,-14),0,t=t,wind=.5,back=.5,sword=((-.1,4.75,1.6),(-.75,.8,.35))),motes(t,40,(0,7,-12),(12,12,10),8,'#ffb060',.05,1.2))
        return cam(q,(1.9-1.1*k,7.4,-1.6-2.6*k),(-.1,7.35,-14),40,'cara',[(4,9,-7,2.2,1.0,.4,8)],(0,5,-14),t=t)
    u-=C1;D-=C1
    j=D*.52;run=min(u,j);ph=run*11;z=-9+7.5*run;fly=max(0,u-j)/(D-j);y=10*fly;z+=8*fly;a=60+110*sm(u/j)-75*sm((u-j)/(D-j))
    if fly<=0: d=DN(walk(ph,1.25,spine=(16,0,0),head=(-20,0,0)),'bravo',(0,0,z),t=t,wind=.6,back=1.6,sword=((-.5,4.9,1.3),(-.45,.45,-.75)))
    else:
        h=sm(fly*1.3);d=DN({'spine':(-14+34*h,0,0),'head':(-18,0,0),'thighL':(-60,0,0),'shinL':(70,0,0),'thighR':(10,0,0),'shinR':(60,0,0)},'bravo',(0,y,z),t=t,wind=.8,back=1.4,sword=((0,8.1-1.9*h,1.2+.7*h),tuple(mix((.22,1,-.25),(.1,.75,.8),h))))
    q=join(RUIN,d,put(giant(t,a),(-3,-.4,26)),MOON,motes(t,60,(0,8,z+4),(18,16,20),8,'#ffb060',.06,1.2));return cam(q,(8.5-2*sm(u/D),3.0+1.0*fly,z-17-2*fly),(-.6,8.5+4*fly,z+8),54,'lua',[(-3,28,18,1.8,.4,.14,6),(0,y+8,z+3,2.5*fly,1.5*fly,.6*fly,8)],(0,8,z+4),28,.05,t,expo=1.35+6*max(0,(fly-.86)/.14))
def s_final(u,D,t):
    k=sm(u/D);e=sm((u-D*.45)/(D*.3));m=M()
    for s in(-1,1): box(m,(-3.6+s*.8,15.2,-24),(.95,.34*e+.01,.3),'x',srgb('#ff4a22'),rot('z',-s*14))
    T,C,E=static(m);E[:]=6;q=join(CAMP,DN(idle(t,head=(0,-4+4*math.sin(t*.8),3*math.sin(t*2.2)),**gesto(t,.9)),None,(-.7,0,0),8,t=t,wind=.16,hand=('R',tuple(mix((-1.75,4.1,.4),(-2.35+.38*math.sin(t*9),8.0,.9),sm((u-D*.56)/.45)))) if u>D*.56 else None,sword=((-.05,4.9,1.6),(-.05,-1,.12)) if False else None),flame((2.9,.35,2.2),t,1.1),(T,C,E) if e>.02 else None,motes(t,60,(2.4,5,1.5),(8,10,6),3));return cam(q,(1.2-1.*k,5.6,19-3.4*k),(.3-.75*sm((u-D*.5)/.6),6.3,0),42,'fogo',FIRE(t,1.1),(0,4,-3))
SC={'queda':s_queda,'contador':s_contador,'despertar':s_despertar,'fogueira':s_fogueira,'maldicao':s_maldicao,'preco':s_preco,'vazios':s_vazios,'nome':s_nome,'pergunta':s_pergunta,'motivo':s_motivo,'guerreiro':s_guerreiro,'tela':s_tela,'parado':s_parado,'neve':s_neve,'sumiram':s_sumiram,'ajuda':s_ajuda,'mensagem':s_mensagem,'quarenta-e-oito':s_48,'final':s_final}
DESC={'queda':'O gigante acerta o Donecker, ele voa e cai. Texto "VOCÊ MORREU".','contador':'Mortes em sequência, em ângulos diferentes, com um número grande que sobe.','despertar':'Ele acorda deitado no acampamento e se levanta.','fogueira':'Sentado perto da fogueira, contando a história. A câmera dá a volta.',
'maldicao':'Um anel de fogo gira atrás dele. Ele cai e levanta várias vezes.','preco':'Fila de Doneckers perdendo a cor, um depois do outro.','vazios':'Ele no meio de uma multidão de encapuzados que vagam sem rumo.','nome':'Rosto de um encapuzado sem vida que, por um instante, volta a ter cor.',
'pergunta':'Ele olha para a câmera e faz uma pergunta, com encapuzados ao fundo.','motivo':'Quase apagada, a fogueira cresce e ele se levanta.','guerreiro':'Ele encontra um guerreiro sentado que ri. No fim, o guerreiro aparece perdido nas ruínas.','tela':'Ele cai dentro de uma televisão numa sala escura, e a tela desliga.',
'parado':'Ele perde a cor, imóvel. A câmera se afasta e tudo escurece.','neve':'Carro atolado na neve. Três encapuzados chegam e empurram.','sumiram':'O carro sobe a ladeira e os três somem na neve.','ajuda':'Dois aliados de luz surgem ao lado dele diante do gigante.',
'mensagem':'Sentado na fogueira, vê um aliado de luz, levanta e saca a espada.','quarenta-e-oito':'Close decidido. Depois corre, salta e ataca o gigante.','final':'De pé no acampamento, fala com o público e segura o chapéu. Olhos vermelhos se abrem no escuro.'}
EMO={'fogueira':'curioso serio triste','maldicao':'serio medo bravo bravo triste','preco':'ironico','vazios':'medo serio','pergunta':'curioso serio','motivo':'curioso sereno serio sereno confiante','guerreiro':'curioso bravo ironico triste triste','despertar':'curioso','ajuda':'determinado','mensagem':'serio sereno feliz determinado','quarenta-e-oito':'determinado','final':'curioso curioso feliz'}
def titulos(a,name,u,D,t):
    if name not in('queda','contador'): return a
    im=Image.fromarray(a).convert('RGBA');k=im.size[0]/1080
    if name=='queda' and u>1.05 :
        f=ImageFont.truetype(os.path.join(ROOT,'public/fonts/Cinzel-Variable.ttf'),int((148+60*max(0,1-(u-1.05)/.15))*k));f.set_variation_by_axes([900]);al=min(1,(u-1.05)/.1)*(1 if u<D-.5 else max(0,(D-u)/.5))
        b=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(b).rectangle((0,int(430*k),im.size[0],int(830*k)),fill=(8,3,4,int(120*al)));im.alpha_composite(b);text(im,[['VOCÊ'],['MORREU']],630,f,[(206,28,30,255)]*2,8,al)
    if name=='contador':
        n=min(47,1+int(46*min(1,(u/(D*.80)))**1.5));p=1+.10*max(0,1-((u*9)%1)*3) if n<47 else 1+.35*max(0,1-(u-D*.8)/.18)
        f=ImageFont.truetype(os.path.join(ROOT,'public/fonts/Cinzel-Variable.ttf'),int(300*p*k));f.set_variation_by_axes([900]);text(im,[[str(n)]],470,f,[(255,190,80,255) if n<47 else (222,34,30,255)],10);g=ImageFont.truetype(os.path.join(ROOT,'public/fonts/Cinzel-Variable.ttf'),int(60*k));g.set_variation_by_axes([900]);text(im,[['MORTES']],655,g,[(251,243,230,255)],5)
    return np.array(im.convert('RGB'))
# ---- som: EV[cena] = lambda duracao: [(arquivo em public/audio/sfx, instante na cena, volume)]
CORTE=.7   # sopro em cada troca de cena
EV={
 'mensagem':lambda d:[('blade',d*.82,.9)],'tela':lambda d:[('impact',d*.8,.7)],'motivo':lambda d:[('ember-pop',d*.55,1)],
 'quarenta-e-oito':lambda d:[('whoosh',.25,1),('impact',.85,1.3),('blade',.80,.9),('riser',d-1.9,.8),('impact',d-.08,1.4)],
 'contador':lambda d:[('impact',d*.8*((i+.18)/9)**1.25,.55) for i in range(9)]+[('impact',d*.8,1.2)]}
def curvas(S,tot):
    fg=[c for c in S if c in('despertar','fogueira','motivo','guerreiro','mensagem','final')];tr=[(0,.35)];fo=[(0,.10)]
    for c,(a,d) in S.items():
        fo+=[(a,1. if c in fg else .10),(a+d-.01,1. if c in fg else .10)]
        if c=='parado': tr+=[(a+.9,.35),(a+1,.09),(a+d-.1,.09),(a+d,.35)]
    return tr,fo,[],1.5
