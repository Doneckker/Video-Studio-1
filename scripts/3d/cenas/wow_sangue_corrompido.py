"""O bichinho que derrubou um mundo inteiro: World of Warcraft, 2005 (productions/wow-sangue-corrompido)"""
import pecas
from povo import *;from lugares import *;from bichos import *
V=lambda *a:np.array(a,float)
def rumo(a,b): return math.degrees(math.atan2(b[0]-a[0],b[2]-a[2]))
def poly(P,k):
    """ponto numa curva suave que passa por P; k de 0 a 1"""
    n=len(P)-1;x=min(.99999,max(0,k))*n;i=int(x);f=x-i;q=lambda j:np.array(P[min(n,max(0,j))],float);a,b,c,d=q(i-1),q(i),q(i+1),q(i+2);return .5*((2*b)+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3)
# ---- gente da praca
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
def na_mao(I_,n,q,eixo,sobe=0,s=1.):
    """prende uma peca (cabo na origem, ponta para +y) na mao n do morador; eixo no espaco do personagem"""
    W=I_['W'];c,B=palma(W,n,.12);R=align(V(0,1,0),W['root'][0]@(np.array(eixo,float)/np.linalg.norm(eixo)));return I_['g'](q[0]*s@R.T+c+R@V(0,sobe,0)),q[1],q[2]
_G=[('ferreiro','guerreiro'),('moca','sacerdote'),('velho','mago'),('jovem','cacador'),('loiro','paladino'),('mulher',None),('aba',None),('moca','xama'),('jovem','novato'),('curandeira','sacerdote'),('bone',None),('mae','mago'),('touca',None),('aba','ladino'),('loiro','cacador'),('avo',None),('ferreiro','xama'),('mulher','ladino'),('velho',None),('jovem','guerreiro')]
def _roda():
    """34 pessoas espalhadas: (nome, traje, lugar, giro, acao)"""
    r=np.random.default_rng(5);P=[(-3.4,-1.5),(3.2,-2.4),(0.2,-3.4),(-7.2,-3.6),(7.4,-1.2)];n=0
    while len(P)<34 and n<9000:
        n+=1;q=(r.uniform(-15.5,15.5),r.uniform(-25,3.))
        if min(math.hypot(q[0]-a,q[1]-b) for a,b in P)<3.5 or math.hypot(q[0],q[1]+8)<3.4 or math.hypot(q[0]-FONTE_[0],q[1]-FONTE_[2])<6 or (q[1]>-1 and abs(q[0])<5): continue
        P.append(q)
    return [(*_G[i%len(_G)],V(x,0,z),r.uniform(-60,60),('conversa','ri','acena','conversa','danca','conversa')[i%6]) for i,(x,z) in enumerate(P)]
RODA=_roda()
LONGE=[(V(x,0,z),i) for i,(x,z) in enumerate([(-20,-25),(-6,-30),(-2,-34),(2,-31),(5,-36),(-4,-40),(3,-44),(19,-24),(-21,-12),(21,-8),(0,-50),(-19,-2),(20,3),(-3,-56)])]
@unico
def _longe(i): q=_G[(i*3)%len(_G)];return aventureiro(q[0],q[1],None,'feliz',(0,0,0),0,i*1.3,k=i)[0]
def onda(o,r,t,k=1.,cor='#ff2a14'):
    """anel vermelho que corre pelo chao, com crista"""
    if r<.3 or k<=.02: return None
    m=M();n=48;c=srgb(cor);o=np.array(o,float);P=lambda q,h,i:o+V(q*math.sin(2*math.pi*i/n),h,q*math.cos(2*math.pi*i/n))
    for i in range(n):
        h=(1.0+.55*math.sin(i*2.4+t*15)+.3*math.sin(i*5.1-t*9))*k*min(1,r/3);m.quad(P(max(0,r-1.7*k),.16,i),P(max(0,r-1.7*k),.16,i+1),P(r,.2,i+1),P(r,.2,i),c*.7,'x',v=.05);m.quad(P(r,.16,i),P(r,.16,i+1),P(r+.25,h*.55,i+1),P(r+.25,h*.55,i),c,'x',v=.05);m.tri(P(r+.25,h*.5,i),P(r+.25,h*.5,i+1),P(r+.55,h*1.25,i+.5),srgb('#ff8a50'),'x')
    return lum(static(m),1.7)
# ---- 1. o gancho
VO=24.   # velocidade da onda
def pulo(u):
    """a raposinha no ar: malha, luz e lugar. u=0 enche a tela; pousa em 1.4"""
    k=min(1,u/1.4)**1.25;z=.6+5.4*k;y=2.5*(1-k**1.9);return k,V(0,y,z)
def s_raposa(u,D,t,volta=None):
    e=em_('raposa');po=1.4;to=2.8;ap=3.4;ele=e('ele')-.2;meu=e('meu');k,f0=pulo(u);v=u-po;O=V(0,0,6.);L=[*praca(),agua(FONTE_,t)];F=[]
    if u<po: b,bi=bicho('raposa',b_salto(.26+.74*k,t),eb('alegre',lin=.8),f0,0,t)
    else:
        ta=rampa(u,to,to+.28)-1.7*rampa(u,to+1.0,to+1.3)+.7*rampa(u,to+1.75,to+2.0);am=1-rampa(v,0,.35);se=rampa(u,to-.35,to+.05);vi=rampa(u,meu-.35,meu+.15);p=pmb(b_pe(t),b_senta(t),se);p['o']=tuple(np.array(p.get('o',(0,0,0)))-[0,.34*am*math.sin(min(1,v/.3)*math.pi),0]);h=p['cab'];p['cab']=(h[0]-10*vi,h[1]*.3+62*vi,h[2]+25*ta*(1-vi))
        for i in range(4): q=p[f'r{i+1}'];p[f'r{i+1}']=(q[0],q[1]*(1.5 if u>to else 1.),0)
        b,bi=bicho('raposa',p,'atento' if v<.5 else eb('curioso',lin=0) if u<meu-.2 else 'alegre',O+[0,0,.0],46*vi,t)
    dk=.0 if u<po-.25 else (.55-.2*rampa(u,to,ap))*rampa(u,po-.25,po)*(.7+.3*math.sin(t*6));L.append(doente(b,dk,t));F.append(luzp(bi['dorso']+[0,1.5,2.],1.1*dk*(1-.5*rampa(u,to,ap)),t,6))
    R_=VO*max(0,v);L.append(onda(O,R_,t,1-rampa(R_,34,46)));L.append(burst(O+[0,.2,0],v,70,'#ff5a30',3,13,.22,.7))
    for i,(n,tr,o,g,ac) in enumerate(RODA):
        d=np.hypot(*(o-O)[[0,2]]);x=u-po-d/VO;q=None
        if x<.42:
            fc='medo' if x>-.12 else ('feliz','feliz','surpreso','feliz')[i%4];q=aventureiro(n,tr,faz('medo' if x>-.12 else ac,n,t,i),fc,o,g if ac!='conversa' else rumo(o,(0,0,-8))*(.0)+g,t,k=i,voz=.4*max(0,math.sin(t*9+i))*(ac=='conversa'))[0];q=doente(q,rampa(x,-.10,.06)*.8,t,seed=i)
        L.append(cai(q,x,o,t,rumo(O,o),i))
    for o,i in LONGE: d=np.hypot(*(o-O)[[0,2]]);x=u-po-d/VO;L.append(cai(put(_longe(i),o,i*57%90-45) if x<.42 else None,x,o,t,rumo(O,o),i,leve=True))
    # ele: escondido na multidao ate todo mundo cair
    Dn=V(0,0,-8.);lk=rampa(u,ap,ap+.25);p=idle(t);sw=math.sin((u-ap)*3.3)*(1-rampa(u,ele-.5,ele-.1));p['head']=(3+9*rampa(u,ele-.3,ele+.2),-34*sw*lk,0);p['spine']=(-5*lk+6*rampa(u,meu-.1,meu+.4),-14*sw*lk,0);p['armL']=(-26*lk,0,14);p['armR']=(-26*lk,0,-14);p['foreL']=p['foreR']=(-50*lk-10,0,0)
    ex=mixe(expr('surpreso'),expr('triste'),rampa(u,meu-.15,meu+.35));L.append(DN(p,ex,Dn,0,t=t,wind=.3,maos='aberta'))
    L.append(motes(t,34,(0,6,2),(26,12,26),7,'#ff5a34' if u>po else '#ffd9a0',.055,.7,1.8,.6))
    ck=rampa(u,0,po);z=rampa(u,ap-.15,ap+1.1);w=rampa(u,meu-.5,D);eye=mix((.35,f0[1]+3.6,f0[2]+5.4),(0,2.5,15.8),ck**.8);at=mix((0,f0[1]+2.75,f0[2]),(0,4.4,-2),ck)
    eye=mix(eye,(2.4,5.2,15.4),z);at=mix(at,(-.1,4.7,-4),z);eye=mix(eye,(3.4,5.6,17.2),w);at=mix(at,(-.2,4.2,-3),w);fl=max(0,1-abs(v)/.16)
    return tela(join(*L),eye,at,mix(54,47,z),clima('dia','rubro',rampa(u,po,po+1.1)*(1-.35*rampa(u,ap,D))),F+[(0,2,6,5*fl,1.2*fl,.6*fl,12)],t=t,ext=32,cen=(0,4,-6),shake=.45*max(0,1-abs(v-.05)/.4)*(v>0))
# ---- 2. o mundo
def _terra(p):
    x,y,z=p;return math.sin(2.1*x+.6)*math.cos(1.9*y-.4)+.8*math.sin(2.7*z+1.3*x)*math.cos(1.4*y+2*z)+.35*math.sin(6.1*x+3*y)+.25*math.cos(7*z-4*y)
@unico
def _globo(R=2.7):
    """globo de mesa: mundo inventado, aro de bronze. centro na origem"""
    m=M();n,q=16,26;a_,b_,te,te2,ge=[srgb(c) for c in('#2f5d6b','#2c5866','#b78f4e','#7f8a4a','#d9cdb0')]
    P=lambda i,k:V(math.cos(-math.pi/2+math.pi*k/n)*math.sin(2*math.pi*i/q),math.sin(-math.pi/2+math.pi*k/n),math.cos(-math.pi/2+math.pi*k/n)*math.cos(2*math.pi*i/q))
    for k in range(n):
        for i in range(q):
            v=[P(i,k),P(i+1,k),P(i+1,k+1),P(i,k+1)]
            for T_ in((0,1,2),(0,2,3)): c=sum(v[j] for j in T_)/3;h=_terra(c);l=h>.30;m.tri(*[v[j]*R*(1.03 if l else 1) for j in T_],(ge if abs(c[1])>.9 else te if h<.85 else te2) if l else (a_ if (i+k)%2 else b_),'x')
    return static(m)
@unico
def _suporte(R=2.7):
    m=M();br=srgb('#b8863a');n=28;Q=rot('z',-22)
    for i in range(n): a,b=2*math.pi*i/n,2*math.pi*(i+1)/n;P=lambda r,a,z:Q@V(r*math.sin(a),r*math.cos(a),z);[m.quad(P(R*1.10,a,-s*.18),P(R*1.10,b,-s*.18),P(R*1.10,b,s*.18),P(R*1.10,a,s*.18),br,'x') for s in(1,)];[m.quad(P(R*1.10,a,s*.18),P(R*1.10,b,s*.18),P(R*1.20,b,s*.18),P(R*1.20,a,s*.18),br*1.1,'x') for s in(-1,1)];m.quad(P(R*1.2,a,-.18),P(R*1.2,b,-.18),P(R*1.2,b,.18),P(R*1.2,a,.18),br,'x')
    lathe(m,[(-R*1.62,1.5),(-R*1.52,1.45),(-R*1.45,.4),(-R*1.15,.26)],'x',br*.9,seg=10);return static(m)
_LG=[]
def luzes_globo(k,t,R=2.7,n=900):
    """pontinhos de luz que andam pela terra; k = fracao acesa"""
    if not _LG:
        r=np.random.default_rng(3)
        while len(_LG)<n:
            p=r.normal(size=3);p/=np.linalg.norm(p)
            if _terra(p)>.34 and abs(p[1])<.88: _LG.append((p,r.random(),r.uniform(0,6.28)))
    P=np.array([p for p,_,_ in _LG]);o=np.array([q for _,q,_ in _LG]);f=np.array([q for _,_,q in _LG]);on=np.clip((k*1.15-o)*8,0,1);i=on>0;P,f,on=P[i],f[i],on[i]
    if not len(P): return None
    P=P+.045*np.stack([np.sin(t*.9+f),np.cos(t*.7+2*f),np.sin(t*.8+3*f)],1);P/=np.linalg.norm(P,axis=1,keepdims=True);u=np.cross(P,[0,1,.02]);u/=np.linalg.norm(u,axis=1,keepdims=True);v=np.cross(P,u);s=(.035+.02*np.sin(t*4+f*5))[:,None]*on[:,None];q=P*R*1.055
    return np.stack([q-u*s-v*s*.6,q+u*s-v*s*.6,q+v*s],1),np.tile(srgb('#ffcf7a'),(len(P),1)),np.full(len(P),3.2)
@unico
def gabinete():
    """sala de estudo: assoalho, estantes de livros, janela redonda. A mesa fica por conta de quem usa"""
    r=don.rng;m=M();
    for i in range(-10,11): box(m,(i*1.9,-.2,0),(1.84,.4,34),'x',srgb('#5a3c2a')*r.uniform(.75,1.1))
    box(m,(0,12,-11),(44,26,1),'x',srgb('#4a3a36'))
    for x0 in(-15,-5.4,5.4,15):
        for y in(0,4.2,8.4,12.6): box(m,(x0,y+.2,-9.6),(8.8,.4,2.4),'x',srgb('#5e3d28'))
        for s in(-1,1): box(m,(x0+s*4.4,8.4,-9.6),(.5,17,2.6),'x',srgb('#523422'))
        for y in(.4,4.6,8.8):
            x=x0-4.0
            while x<x0+3.8:
                w=r.uniform(.35,.75);h=r.uniform(2.3,3.4)
                if r.random()<.86: box(m,(x+w/2,y+h/2,-9.3),(w*.94,h,1.6),'x',srgb(('#7a2f28','#8a6a3a','#3f5a52','#4a4466','#6a4a34','#a08a62')[r.integers(6)])*r.uniform(.7,1.1),rot('z',r.uniform(-3,3)))
                x+=w
    return static(m)
def tampo(o,w,d,h=4.,c='#6a4630'):
    m=M();o=np.array(o,float)
    for i in range(5): box(m,o+[(i-2)*w/5,h-.18,0],(w/5-.05,.36,d),'x',srgb(c)*don.rng.uniform(.85,1.15))
    for x in(-1,1):
        for z in(-1,1): box(m,o+[x*(w/2-.4),(h-.3)/2,z*(d/2-.4)],(.42,h-.3,.42),'x',srgb(c)*.75)
    return static(m)
def vara(I_,n,t,alvo):
    """vara de pescar na mao n, com a linha ate o ponto alvo (mundo)"""
    m=M();lathe(m,[(-.6,.10),(1.2,.08),(5.2,.03)],'x','wood',seg=5);q=na_mao(I_,n,static(m),(0,.55,1));p=q[0].reshape(-1,3);b=p[np.argmax(p[:,2]*0+np.linalg.norm(p-I_['g'](I_['W']['hand'+n][0]@V(0,4,0)+I_['W']['hand'+n][1]),axis=1))];a=np.array(alvo,float);m=M();d=a-b;c=(a+b)/2;box(m,c,(.035,np.linalg.norm(d),.035),'x',srgb('#d8cdb8'),align(V(0,1,0),d));elipsoide(m,a,(.18,.2,.18),'x',srgb('#c2352a'),4,6);return join(q,static(m))
def peixe(o,R): m=M();elipsoide(m,(0,0,0),(.26,.36,.72),'x',srgb('#e89a3a'),5,7);spike(m,(0,0,-.6),(0,.5,-1.25),.3,'x',srgb('#d9762a'),4,.3);spike(m,(0,0,-.6),(0,-.5,-1.25),.3,'x',srgb('#d9762a'),4,.3);[box(m,(s*.22,.08,.42),(.05,.14,.14),'x',srgb('#1a1010')) for s in(-1,1)];return put(static(m),o,R=R)
def agachado(t,k=1.,**a):
    """um joelho no chao, corpo inclinado para a frente"""
    d=pm(idle(t),{'bob':-1.95,'spine':(16,0,0),'head':(6,0,0),'thighL':(-84,0,10),'shinL':(84,0,0),'thighR':(-8,0,-6),'shinR':(98,0,0),'footR':(20,0,0),'armL':(-30,0,10),'armR':(-20,0,-10),'foreL':(-50,0,0),'foreR':(-40,0,0)},k);d.update(a);return d
def s_mundo(u,D,t):
    e=em_('mundo');mi=e('milhões');vi=e('vivendo')-.12;a1=vi;a2=e('mundo',1)-.18;a3=e('tempo')-.5;a4=e('cidades')-.38
    if u<a1:
        g=18+u*26+60*rampa(u,.3,1.6);C_=V(1.7,8.4,0);z=rampa(u,1.2,mi);me=rampa(u,mi+.1,vi)**2;p=idle(t,armR=(-74,0,-6+8*math.sin(u*3)),foreR=(-16,0,0),spine=(6,12,0),head=(-2,14,3));q=DN(p,None,(-3.1,0,.7),52,t=t,wind=.1,maos={'R':'aberta'})
        L=[gabinete(),tampo((1.7,0,0),6.6,5.2),put(_globo(),C_,R=rot('z',-22)@rot('y',g)),put(_suporte(),C_-[0,0,0]),q,(lambda x:put(x,C_,R=rot('z',-22)@rot('y',g)) if x else None)(luzes_globo(.10+.90*rampa(u,mi-.2,mi+.7),t)),vela((-.9,4.0,1.6),t,.6),vela((4.4,4.0,1.4),t,.6),motes(t,24,(1,8,3),(12,12,8),4,'#ffc070',.04,.3)]
        eye=mix(mix((-1.6,9.0,19),(1.2,9.2,12.6),z),(1.7,8.6,4.0),me);at=mix(mix((-.4,7.2,0),(1.1,7.9,0),z),C_,me);r_=rampa(u,mi-.2,mi+.7)
        return tela(join(*L),eye,at,46,'salao',[luzt((-.9,6.4,3.4),t,.25,0,6),luzt((4.4,6.4,3.4),t,.7,3,7),(-2,11,13,1.15,.80,.52,16),(1.7,11,4,1.0*r_,.62*r_,.22*r_,7)],t=t,ext=16,cen=(0,6,0),expo=1.45)
    L=[*praca(),agua(FONTE_,t)];X=None
    if u<a2:   # pescam na fonte
        F_=FONTE_;x=u-a1;s_=lambda k,t:sitp(t,armR=(-52+6*math.sin(t*3+k),0,-4),foreR=(-34,0,0),armL=(-40,0,8),foreL=(-46,0,-20),head=(6,-8*(1 if k else -1),0),bob=-2.85)
        for i,(n,tr,a) in enumerate((('velho','mago',145),('jovem','novato',216))):
            o=F_+rot('y',a)@V(0,-.0,5.0);q,I_=aventureiro(n,tr,s_(i%2,t),('feliz','surpreso','sereno')[i],o,a+180,t,k=i,maos={'R':'punho'});al=F_+rot('y',a+rampa(x,.3,.5)*0)@V(0,1.5+.10*math.sin(t*5+i),1.9);j=rampa(x,.30,.95) if i==1 else 0
            if i==1: al=al+[0,3.6*math.sin(math.pi*min(1,j)),0]+rot('y',a)@V(0,0,1.2*j)
            L+=[q,vara(I_,'R',t,al)]
            if i==1: L+=[peixe(al-[0,.5,0],eul(-90+50*math.sin(t*22),t*200,0)),burst(F_+rot('y',a)@V(0,1.5,1.9),x-.30,22,'#bfe0e4',4,6,.14,.6)]
        c=F_+[0,3.4,2.2];k=x/(a2-a1);eye=c+[mix(-1.6,1.2,k),3.4,17.0-1.4*k];at=c+[0,1.0,-2.2];fov=44
    elif u<a3: # dancam
        for i,(n,tr,x,z,g) in enumerate((('moca','xama',0,0,10),('ferreiro','guerreiro',-4.4,-2.6,24),('curandeira','sacerdote',4.2,-2.4,-18),('jovem','ladino',-1.6,-6.5,0),('bone',None,6.8,-7.5,-10),('mulher',None,-7.8,-8.,20))): L.append(aventureiro(n,tr,faz('danca',n,t*(1.18-.05*i),i),'feliz',(x,0,z),g+24*math.sin(t*2.3+i),t,k=i,maos='aberta',voz=.4*max(0,math.sin(t*5+i)))[0])
        k=(u-a2)/(a3-a2);eye=(5-8*k,3.0,15.5-1.5*k);at=(0,5.8,-2);fov=48;L.append(motes(t,40,(0,8,0),(16,14,14),5,'#ffd070',.10,-1.4,.6,1.2))
    elif u<a4: # discutem
        k=(u-a3)/(a4-a3);b=lambda f:max(0,math.sin(t*13+f))
        for i,(n,tr,x,g) in enumerate((('ferreiro','guerreiro',-2.75,62),('loiro','paladino',2.75,-62))):
            s=1 if i else -1;v_=b(0) if (u*2.6%2<1)==(i==0) else 0;p=faz('conversa',n,t*1.6,i);p.update(spine=(19+5*v_,0,0),head=(-10+4*v_,0,0),armR=(-78+16*math.sin(t*9+i),0,-6),foreR=(-28,0,0),armL=(-14,0,22),foreL=(-88,0,-30),thighL=(-18,0,4),shinL=(18,0,0),thighR=(16,0,-4));L.append(aventureiro(n,tr,p,'bravo',(x*1.12,0,0),g,t,k=i,maos={'R':'apontar','L':'punho'},voz=.95*v_)[0])
        for i,(n,tr,x,z) in enumerate((('moca','sacerdote',-6.5,-7),('avo',None,6.2,-6.4),('jovem','novato',0,-10))): L.append(aventureiro(n,tr,faz('ri' if i!=1 else 'conversa',n,t,i),'feliz' if i!=1 else 'surpreso',(x,0,z),-x*4,t,k=i+9)[0])
        eye=(-1.2+2.4*k,6.0,17.5-1.5*k);at=(0,6.5,0);fov=42
    else:      # desce a cidade ate os dois
        k=(u-a4)/(D-a4);s=sm(min(1,k/.72));P=[(8,30,38),(10,13,21),(6.5,6.0,17.5),(1.0,4.6,18.6)];A=[(-2,4,-20),(17,5,-6),(9,4.2,-1),(-.25,4.1,2.4)];eye=poly(P,s);at=poly(A,s);fov=mix(54,44,s)
        for i,(n,tr,o,g,ac) in enumerate(RODA):
            if o[2]>-6 and o[0]>-8: continue
            L.append(aventureiro(n,tr,faz(ac,n,t,i),'feliz',o,g,t,k=i)[0])
        q,I_=aventureiro('aba',None,faz('conversa','aba',t,3),'feliz',(23.6,0,-5.6),-84,t,k=3,voz=.6*max(0,math.sin(t*9)));L.append(q);L.append(aventureiro('jovem','cacador',faz('conversa','jovem',t,7),'curioso',(18.2,0,-2.2),100,t,k=7)[0])
        ac=rampa(u,e('amizades')-.75,e('amizades')-.35);b=math.sin(t*10.5);q=DN(agachado(t,1,head=(2,-6,4*math.sin(t*4)),armL=(-20,0,10)),'feliz',(-3.0,0,2.0),72,t=t,wind=.15,hand=('R',tuple(mix((-1.7,4.2,.8),(-2.0+.1*b,6.3,2.7),ac))),maos={'R':dedos(('solta',mao_acena(t),ac))},pulso={'R':((-.1+.2*b,1,.1),(.05,.1,1),ac)});L.append(q)
        pa=rampa(u,e('amizades')-.1,e('amizades')+.25);pf=b_senta(t);pf['dR']=(30-122*pa+16*math.sin(t*11)*pa,0,-12*pa);pf['dr']=(4+30*pa,0,0);pf['cab']=(pf['cab'][0],pf['cab'][1]+18,10*math.sin(t*4)*pa);L.append(bicho('raposa',pf,'alegre' if pa<.4 else 'feliz',(2.4,0,3.0),-62,t)[0])
    return tela(join(*L),eye,at,fov,'dia',t=t,ext=34,cen=(at[0]*.6,4,at[2]*.6-3))
# ---- 3. o templo novo
MES='SETEMBRO DE 2005'
def porta_templo(k,t):
    """duas lajes que correm para os lados; k = quanto abriu"""
    m=M();c=srgb('#7c8070')
    for s in(-1,1):
        for y in range(4): box(m,(s*(1.8+3.3*k),1.4+2.8*y,-.55),(3.56,2.7,.8),'x',c*(1.05-.06*y),tap=(1,1))
        lathe(m,[(-.1,.9),(.12,.8)],'x',c*1.2,(s*(1.8+3.3*k),5.6,-.1),rot('x',90),seg=8)
    return static(m)
def com_chefe(s,q,f):
    """as correntes trazem a luz vermelha ate ele; um aventureiro do lado adoece"""
    u,t=s.u,s.t;e=em_('templo-novo');c0=s.corte;pg=e('pegava')-c0;al=e('alguém')-c0;ad=e('adoeceu')-c0;L=[q];g=list(f);r=rampa(u,pg+.2,pg+1.1)
    if u>1.15:
        a=rampa(u,1.15,1.5)
        L[0]=doente(q,.78*r,t,onde=lambda c:np.clip((np.abs(c[:,0])-3.4+3.3*rampa(u,pg+.5,ad-.1))/.5,0,1)*(c[:,2]>-2.6)*(c[:,2]<3)*(np.abs(c[:,0])<3.7)*(c[:,1]<11.4)*np.clip((c[:,1]-4.5+6*rampa(u,pg+.8,ad))/1.,0,1))
        for i,(n,tr,x,z,y) in enumerate((('loiro','paladino',-4.7,-1.2,18),('moca','sacerdote',4.6,-1.0,-16))):
            k=rampa(u,ad-.35+.25*i,ad+.2+.25*i);p=pm(faz('medo',n,t,i),faz('fraco',n,t,i),k);z_=rampa(u,1.0,1.7);L.append(doente(aventureiro(n,tr,p,mixe(expr('medo'),expr('dor',pal=.6),k*.7),(x,0,z),y,t,k=i)[0],.8*k,t,seed=i));g.append(luzp((x,6,3),1.1*k,t,5))
        if r>0:
            T=[];m=M()
            for s_ in(-1,1):
                a_,b_=V(s_*2.75,7.4,1.2),V(s_*5.2,27,-3)
                for j in range(9): x=((t*.55+j/9)%1);o=b_+(a_-b_)*x;elipsoide(m,o,(.20,.26,.20),'x',srgb('#ff3a1c'),4,5)
            v=static(m);L.append(lum(v,2.4*r));g+=[luzp((s_*2.7,8,2.4),1.3*r,t,4.5) for s_ in(-1,1)]
        L.append(praga((0,0,1.5),t,r,10,3,40))
    return join(*L),g
class composta(usa):
    """uma cena nossa que, depois de um corte, vira uma cena emprestada"""
def s_templo(u,D,t):
    e=em_('templo-novo');ca=e('fundo')-.30
    if u>=ca: U=CHEFE;U.corte=ca;U.liga('templo-novo');d=D-ca;U.m=dict(outra=(e('chefe')-ca-.05)/d,apagaram=(e('diferente')-ca)/d,planos=(e('pegava')-ca)/d);return U(u-ca,d,t)
    ab=rampa(u,e('abriram')-.1,e('abriram')+1.5);T_=templo();L=[*T_,porta_templo(ab,t),motes(t,40,(0,8,12),(24,16,26),4,'#d8e08a',.06,.25,1.4,1.)];x=u-e('abriram')
    for i,(n,tr,x_,z,y) in enumerate((('ferreiro','guerreiro',-4.6,13.4,172),('velho','mago',4.7,12.4,-170))): L.append(aventureiro(n,tr,faz('conversa' if i else 'para',n,t,i),'surpreso',(x_,0,z),y,t,k=i)[0])
    p=idle(t,head=(-14,0,0));L.append(DN(p,'curioso',(0,0,15.),180,t=t,wind=.25))
    b,_=bicho('raposa',b_senta(t),'curioso',(2.7,0,17.2),168,t);L.append(b)
    if x>0: L+=[burst((s*3.6,.4,.6),x,40,'#a8a890',4+s,6,.3,1.3) for s in(-1,1)]
    z=sm(u/ca);r=ab*(1+.12*math.sin(t*5));eye=mix((-4.2,7.0,43),(-1.2,7.6,33.5),z);at=mix((0,10.8,0),(0,8.4,0),z)
    return tela(join(*L),eye,at,50,'selva',[(0,5,-5,3.2*r,.5*r,.25*r,9),(0,4,2.5,1.5*r,.25*r,.15*r,8)],luz=[([V(-3.3*ab,.1,0),V(3.3*ab,.1,0),V(3.3*ab,11,0),V(-3.3*ab,11,0)],(1,.16,.08),.20*r,60)],t=t,ext=34,cen=(0,7,8))
CHEFE=composta('outra-voz',com=com_chefe,perto=.90)
# ---- 4. a linha do portao
def s_portao(u,D,t):
    e=em_('portao');sa=e('saiu')-.1;ac=e('acabou');pe=e('pelo');ZL=1.6;L=[*templo(),motes(t,30,(0,8,12),(24,16,26),4,'#d8e08a',.06,.25,1.4,1.)];F=[];br=0
    G_=(('ferreiro','guerreiro',-1.9,-.9,8.2),('moca','xama',2.0,.35,8.0),('velho','mago',-2.0,1.35,7.0),('curandeira','sacerdote',2.2,2.6,7.4))
    corte=lambda c:np.clip((ZL-c[:,2])/.35,0,1)
    for i,(n,tr,x,t0,v) in enumerate(G_):
        z=-13+v*(u+1.5-t0);z=min(z,19+i);x_=x+np.sign(x)*4.6*rampa(z,4,12);f=ritmo(n,i)[1]
        if z<-12.5 or z>18.9: continue
        q=aventureiro(n,tr,walk(t*7.4+f,.95),'dor' if z<ZL-1 else 'feliz' if z>ZL+1.5 else 'surpreso',(x_,0,z),np.sign(x)*26*rampa(z,3,8),t,k=i)[0];L.append(doente(q,.85,t,onde=corte,seed=i));br=max(br,1-abs(z-ZL)/2.2)
        if z<ZL: F.append(luzp((x_,6,z+2.5),1.,t,5))
    st=sa+.95;z=-9+15.5*sm((u-.2)/(st-.2)) if u>.2 else -9;w=1-rampa(u,st-.25,st+.1);p=pm(idle(t),walk(u*7.6,.95),w);h=rampa(u,ac-.35,ac+.1)*(1-rampa(u,pe+.75,pe+1.15));v=u-ac
    p['head']=(8*h-2,14*h-6*(1-h),0);p['spine']=(p['spine'][0],6*h,0);md=MAOS['aberta'].copy()
    for f in range(4): b=max(0,math.sin(math.pi*min(1,max(0,(v-.12-.24*f)/.42))));md[2*(3-f):2*(3-f)+2]+=np.array([64,72])*b
    q=DN(p,None if u>ac-.2 else 'serio',(0,0,z),0,t=t,wind=.3,hand=('R',tuple(mix((-1.75,4.1,.4),(-.95,6.5,2.15),h))) if h>.01 else None,maos={'R':dedos(('solta',md,h))} if h>.01 else None,pulso={'R':((-.10,1,.12),(.35,.1,-1),h)} if h>.01 else None);L.append(doente(q,.85,t,onde=corte));br=max(br,1-abs(z-ZL)/2.2)
    if z<ZL: F.append(luzp((0,6,z+2.5),1.2,t,6))
    ru=lambda x:x if u<sa else x
    b,_=bicho('raposa',pmb(b_corre(u*13,.8,t),b_senta(t),1-w),'alegre',(2.8,0,z+.8),-14*(1-w),t);L.append(doente(b,.7,t,onde=corte))
    ga=.5+.5*max(0,br);m=M();box(m,(0,.12,ZL),(8.6,.10,.22),'x',srgb('#ffcf6a'));L+=[lum(static(m),2.4),motes(t,46,(0,5.5,ZL),(7.4,11,.3),8,'#ffd98a',.06,1.6,2.6,.15)]
    k=rampa(u,sa-.6,ac);k2=rampa(u,pe+.8,D-.2);eye=mix(mix((-2.6,4.4,27),(1.4,6.8,21.5),k),(.7,7.2,19.4),k2);at=mix((0,6.8,0),(0,6.7,6.2),k);F+=[(3.5,9,z+9,.85*k,.62*k,.40*k,11),(0,5,ZL+1.2,1.3*ga,.9*ga,.38*ga,7),(0,6,-8,2.2,.3,.18,8)]
    return tela(join(*L),eye,at,mix(50,42,k),'selva',F,luz=[([V(-3.6,.1,ZL),V(3.6,.1,ZL),V(3.6,11,ZL),V(-3.6,11,ZL)],(1,.78,.36),.10+.16*max(0,br),40)] if u<ac else (),t=t,ext=26,cen=(0,6,5))
# ---- 5. a bolsa
@unico
def _bolsa():
    """bolsa de couro: corpo com a boca em y=2.2; aba com dobradica atras. (corpo, aba, costura que acende)"""
    m=M();c,c2=srgb('#7a4a2c'),srgb('#5a3420');lathe(m,[(0,1.15),(.25,1.5),(1.2,1.62),(2.0,1.42),(2.2,1.30)],'x',c,seg=12,sx=1.12,sz=.66,cap=(1,0));lathe(m,[(2.2,1.30),(1.0,1.2),(.4,.9)],'x',srgb('#2a1812'),seg=12,sx=1.08,sz=.62,cap=(0,1));lathe(m,[(2.05,1.46),(2.28,1.40)],'x',c2,seg=12,sx=1.12,sz=.68,cap=(0,0))
    for s in(-1,1): box(m,(s*1.55,1.9,0),(.26,.7,.5),'x',c2)
    a=M();W_=1.62
    for i in range(6): x0,x1=-W_+i*W_/3,-W_+(i+1)*W_/3;y=lambda x:-1.35-.25*(1-(x/W_)**2);a.quad(V(x0,.08,.05),V(x1,.08,.05),V(x1,.12,1.75),V(x0,.12,1.75),c*1.12,'x');a.quad(V(x0,.12,1.75),V(x1,.12,1.75),V(x1,y(x1),1.95),V(x0,y(x0),1.95),c*1.08,'x');a.quad(V(x0,.10,1.72),V(x1,.10,1.72),V(x1,y(x1),1.90),V(x0,y(x0),1.90),c*.6,'x')
    for s in(-1,1): a.quad(V(s*W_,.08,.05),V(s*W_,.12,1.75),V(s*W_,-.45,1.75),V(s*W_,-.35,.2),c2,'x')
    lathe(a,[(-.08,.30),(.08,.26)],'x',srgb('#d9a13c'),(0,-1.12,2.02),rot('x',90),seg=8)
    for i in range(6): r_=i*math.pi/3;spike(a,(0+.2*math.cos(r_),-1.12+.2*math.sin(r_),2.06),(.42*math.cos(r_),-1.12+.42*math.sin(r_),2.06),.13,'x',srgb('#d9a13c'),4,.4)
    l=M()
    for i in range(11): x=-1.5+.3*i;y=-1.27-.25*(1-(x/W_)**2);box(l,(x,y,1.99),(.20,.075,.05),'x',srgb('#ff3a1c'),rot('z',8*x))
    g=M()
    for i in range(9): b=math.radians(-100+25*i);box(g,(1.12*1.62*math.sin(b),1.95-.0*i,.66*1.62*math.cos(b)),(.42,.09,.10),'x',srgb('#ff3a1c'),rot('y',math.degrees(b)))
    return static(m),static(a),static(l),static(g)
def bolsa(ab,k,t,seed=0):
    """ab: 0 fechada, 1 aberta; k: quanto a luz vermelha vaza"""
    m,a,l,g=_bolsa();R=rot('x',-122*ab);H_=V(0,2.24,-.92);pu=k*(.62+.38*math.sin(t*4.6));f=lambda q:(q[0]@R.T+H_,q[1],q[2]);C=lambda q:(q[0],q[1]*(.25+.75*min(1,k)),np.full(len(q[2]),.3+2.8*pu));L=[m,f(a)]
    if k>.02: L+=[f(C(l)),C(g)]
    return join(*L)
def bolsa_em(q3,ab,k,t,s=.62,o=(1.55,3.35,.30),giro=68):
    """bolsa no quadril esquerdo de quem foi posado com posed() (usa W)"""
    A,b=q3[3]['hips'];x=bolsa(ab,k,t);R=rot('y',giro);T=(x[0]*s)@R.T+np.array(o);m=M();P=[V(1.5,4.7,.35),V(.9,5.5,1.0),V(-.2,6.35,1.02),V(-1.0,6.95,.35)];w=.17
    for i in range(3): d=P[i+1]-P[i];n=np.cross(d,[0,0,1.]);n/=np.linalg.norm(n);m.quad(P[i]-n*w,P[i+1]-n*w,P[i+1]+n*w,P[i]+n*w,srgb('#5a3420'),'x')
    S,c=q3[3]['spine'];v=static(m);return join((T@A.T+b,x[1],x[2]),(v[0]@S.T+c,v[1],v[2]) if 0 else None)
@unico
def cripta():
    """salao do chefe: piso, colunas e fundo que some no escuro"""
    m=M();chao(m,-34,34,-40,26,'#57505a',2.6,6,.18)
    for s in(-1,1):
        for i,z in enumerate((-26,-15,-4,8)): pillar(m,(s*(11+(i%2)*1.5),-.2,z),26,1.7,'#5d5560')
    for x in(-24,24): blocos(m,x-14,x+14,0,30,-34,srgb('#4a434e'),4)
    return static(m)
def olhos_chefe(t,ab,o=(0,15.5,-27),w=4.6,lk=0): return [olho((o[0]+s*w*1.24,o[1]+.3*math.sin(t*1.1),o[2]),w,ab,-s*.16+lk,-.35,s,t) for s in(-1,1)]
def guarda(q3,t,k): return None
def s_bolsa(u,D,t):
    e=em_('bolsa');b1=e('bichinhos')-.35;b2=e('muita')-.30;b3=e('eu')-.22;b4=e('guardado')-.10;L=[cripta()];F=[];pu=.5+.5*math.sin(t*4.4);cl=dict(G['breu'],fog=((.055,.018,.020),.016,(.014,.006,.010),.9),expo=1.45,amb=((.045,.03,.04),(.09,.075,.10)),sunc=(.42,.36,.46,.9))
    E=lambda ab=1,**k:olhos_chefe(t,ab*(1-.92*(abs((t%3.1)-1.6)<.06)),**k)
    if u<b1:    # a luta
        z=u/b1;L+=E(o=(0,20.5,-27),w=5.4);F+=[(0,15,-20,2.8,.9,.25,16),(4,10,13,1.1,.76,.5,15)]
        for i,(n,tr,x,z_,g,f_) in enumerate((('ferreiro','guerreiro',-5.4,-5.5,168,5.),('velho','mago',5.6,-3.4,196,4.),('jovem','cacador',-8.0,1.5,160,4.4),('curandeira','sacerdote',7.6,3.6,205,3.6))):
            s=math.sin(t*f_+i*2);p=stance(.9);p.update(armR=(-120+62*s,0,-10),foreR=(-30-20*s,0,0),armL=(-50,0,16),foreL=(-50,0,0),spine=(8+12*s,-16*s,0));q,I_=aventureiro(n,tr,p,'bravo',(x,0,z_),g,t,k=i,maos={'R':'punho'});L.append(doente(q,.55+.3*pu,t,seed=i))
            if i in(0,3): L.append(na_mao(I_,'R',(espadao if i==0 else cajado)(),(-.1,.8,.75),.2,.62))
            if i==1: c,_=palma(I_['W'],'R',.3,.4);c=I_['g'](c);L.append(fogo(c+np.random.default_rng(2).normal(0,.12,(9,3)),t,.42,1.3,1.6,4));F.append((*c,1.8,.8,.25,5))
        sw=math.sin(u*5.2);q=posed(stance(1.,spine=(12,-14-14*sw,0)),'determinado',(0,0,1.5),180-14,t=t,wind=.7,sword=((-.05,4.9+.4*sw,1.5),(-.3+.5*sw,.8,.6)));L.append(q[:3]);L.append(bicho('raposa',b_pe(t),'medo',(2.9,0,3.2),176,t)[0]);r=(u*13)%26;L.append(onda((0,0,-24),r+6,t,.8));F.append(luzp((0,3,-22+r),1.4,t,9))
        L.append(motes(t,60,(0,8,-4),(26,16,26),5,'#ff5a30',.07,2.2,2.6,.8));eye=(-3.0+1.6*z,7.2,25.-2.*z);at=(0,9.4,-8);fov=52;sh=.10
    elif u<b2:  # a raposinha, com medo, comeca a brilhar
        x=u-b1;z=x/(b2-b1);k=rampa(x,.25,1.0);p=b_pe(t);tr=.05*math.sin(t*46);p['o']=(tr,-.30,0);p['cab']=(4,-10+16*math.sin(t*2.2),-6);p['r1']=(-46,10*math.sin(t*4),0);p['r2']=(-24,0,0);b,bi=bicho('raposa',p,'medo',(0,0,0),-12,t);L.append(doente(b,.62*k*(.75+.25*pu),t));L+=E(o=(0,14,-30))
        for x_,z_,g,n,tr in((-3.2,-2.8,150,'ferreiro','guerreiro'),(3.0,-3.4,200,'loiro','paladino')): L.append(aventureiro(n,tr,stance(.9),'bravo',(x_,0,z_),g,t)[0])
        L.append(praga((0,0,0),t,k,5,2,26));F+=[luzp((0,3.4,3),.7*k,t,6),(3,6,7,1.0,.62,.40,10),(0,12,-22,2,.6,.2,14)];eye=(-1.0+.8*z,2.9,8.8-1.4*z);at=(0,2.5,0);fov=44;sh=.05
    elif u<b3:  # cada um guarda o seu
        x=u-b2;z=x/(b3-b2);L+=E(o=(0,17,-28));F+=[(0,13,-20,2.,.6,.2,16),(-2,9,9,1.15,.78,.5,13)]
        for i,(n,tr,bt,x_,z_,g,t0) in enumerate((('jovem','cacador','cachorro',-2.9,.4,34,.35),('moca','xama','gato',3.1,-.6,-30,.95),('bone',None,'gato',-.4,-6.2,8,1.5))):
            k=rampa(x,t0,t0+.55);fe=rampa(x,t0+.60,t0+.85);R=rot('y',g);bo=V(x_,0,z_)+R@V(0,0,2.5);p=agachado(t,1,spine=(12,0,0),head=(4,0,0),armL=(-44,0,2),armR=(-44,0,-2),foreL=(-34,0,-8),foreR=(-34,0,8));L.append(aventureiro(n,tr,p,'medo' if k<.6 else 'sereno',(x_,0,z_),g,t,k=i,maos='segurar')[0]);L.append(put(bolsa(1-fe,.0,t),bo,g,.72))
            if k<1: a=V(*(bo+R@V(1.0*(1 if i==0 else -1),0,2.4)));c=bo+[0,.9,0];o=mix(a,c,k)+[0,3.0*math.sin(math.pi*k),0];s=.66*(1-.55*rampa(k,.5,1));L.append(doente(bicho(bt,b_salto(k,t) if k>0 else b_pe(t),'medo' if k<=0 else 'atento',o,rumo(a,c),t,s)[0],.5*pu,t,seed=i))
        eye=(-1.8+2.6*z,5.6,18.4-1.2*z);at=(0,2.7,-.6);fov=46;sh=.04
    elif u<b4:  # ele guarda o dele
        x=u-b3;ju=e('meu')-b3-.05;k=rampa(x,ju,ju+.42);fe=rampa(x,ju+.55,ju+.95);R=rot('y',18);o0=V(-1.6,0,-1.);bo=o0+R@V(0,0,2.7);L+=E(o=(2,17,-28));F+=[(0,13,-20,1.8,.5,.2,16),(3,8,9,1.2,.8,.5,12)]
        h=tuple(R.T@(bo+R@V(-.9,2.3+.9*(1-fe),.7)-o0));p=agachado(t,1,spine=(12,0,0),head=(-4+8*fe,0,0));q=DN(p,None if x>ju+.4 else 'medo',o0,18,t=t,wind=.2,hand=(('R',(-1.15,3.7+1.1*(1-fe),2.55)),('L',(1.15,3.7,2.5))),maos={'L':'segurar','R':'segurar' if fe<.9 else 'reta'});L+=[q,put(bolsa(1-fe,1.*rampa(x,ju+.35,ju+.7),t),bo,18,.86)]
        if k<1: a=bo+R@V(3.3,0,1.2);c=bo+[0,1.1,0];o=mix(a,c,k)+[0,3.2*math.sin(math.pi*k),0];s=1-.62*rampa(k,.45,1);p=b_salto(k,t) if k>0 else b_pe(t);L.append(doente(bicho('raposa',p,'medo' if k<=0 else 'atento',o,rumo(a,c),t,s)[0],.6,t));F.append(luzp(o+[0,3,2],.7,t,6))
        F.append(luzp(bo+[0,2.6,2],.6*rampa(x,ju+.3,ju+.6),t,5));L.append(burst(bo+[0,2.2,0],x-ju-.40,24,'#ffb070',4,5,.12,.5));z=x/(b4-b3);eye=(4.0-1.6*z,4.4,17.5-1.8*z);at=(.2,3.0,.6);fov=44;sh=.03
    else:       # a costura continua acesa
        x=u-b4;z=x/(D-b4);L+=E(o=(0,18,-30));bo=V(0,0,2.);q=DN(agachado(t,1,spine=(18,0,0),head=(-4,-10,0)),None,(-.6,0,-1.6),10,t=t,wind=.15,hand=(('R',(-1.5,4.5,2.0)),('L',(1.7,4.3,2.0))));mx=.03*math.sin(t*9);L+=[q,put(bolsa(0,1.3,t),bo+[0,0,0],6+2*math.sin(t*2.4),.9+mx),praga(bo,t,.8,4,2,16)];F+=[luzp(bo+[0,.6,2.6],.55*(.4+.6*pu),t,4),(4,8,8,.62,.42,.30,12)];eye=(1.6-.5*z,3.9-.5*z,12.6-3.6*z);at=mix((0,3.0,1),(0,.75,2),sm(z));fov=42;sh=0
    return tela(join(*L),eye,at,fov,cl,F,t=t,ext=20,cen=(0,5,-3),shake=sh)
# ---- 6. um passeio na praca
def s_praca(u,D,t):
    e=em_('praca');b1=e('gente')-.18;b2=e('vendendo')-.55;b3=e('chamei')-.28;b4=e('segundos')-.45;L=[*praca(),agua(FONTE_,t)];F=[]
    def povo_(sem=lambda o:False,**k):
        for i,(n,tr,o,g,ac) in enumerate(RODA):
            if not sem(o): L.append(aventureiro(n,tr,faz(ac,n,t,i),'feliz',o,g,t,k=i,voz=.35*max(0,math.sin(t*8+i*2)))[0])
    if u<b1:     # ele chega
        x=u/b1;z=-13+12.5*x;q=posed(walk(u*7.0,.9,armR=(-8,0,-8)),'feliz',(0,0,z),0,t=t,wind=.35);ac=rampa(u,1.0,1.3);L+=[q[:3],bolsa_em(q,0,1.2,t)];F.append(luzp((2.6,3.6,z+1.6),.9,t,3.2));povo_(lambda o:abs(o[0])<4.8 or o[2]>-1);eye=(1.6-1.4*x,5.0,z+15.5-1.5*x);at=(0,6.0,z);fov=46
        for i,(n,tr,x_,z_,g) in enumerate((('moca','sacerdote',-6.4,-4,50),('ferreiro','guerreiro',7.0,-3.4,-60))): L.append(aventureiro(n,tr,faz('acena',n,t,i),'feliz',(x_,0,z_),g,t,k=i,maos={'R':'aberta'})[0])
    elif u<b2:   # conversa
        x=(u-b1)/(b2-b1)
        for i,(n,tr,x_,z_,g,ac) in enumerate((('velho','mago',-2.9,0,58,'conversa'),('moca','xama',2.6,.3,-62,'ri'),('loiro','paladino',.2,-3.4,4,'ri'))): L.append(aventureiro(n,tr,faz(ac,n,t*1.2,i),'feliz',(x_,0,z_),g,t,k=i,voz=.85*max(0,math.sin(t*11)) if i==0 else .5*max(0,math.sin(t*8+i)))[0])
        povo_(lambda o:math.hypot(o[0],o[2])<7);eye=(-2.0+3.0*x,6.8,13.5);at=(0,6.7,-1.);fov=42
    elif u<b3:   # vende espada
        x=(u-b2)/(b3-b2);es=e('espada')-b2;y=u-b2;sb=rampa(y,es-.35,es+.05);n='aba';p=faz('conversa',n,t,2);p.update(armR=(-60-86*sb,0,-14),foreR=(-40+24*sb,0,0),armL=(-60,0,20),foreL=(-30,0,0));Q=V(22.0,0,-3.2);q,I_=aventureiro(n,None,p,'feliz',Q+[.6,0,-.6],-84,t,k=2,maos={'R':'punho','L':'aberta'},voz=.9*max(0,math.sin(t*12)));sp=na_mao(I_,'R',espadao('#a9acb8','#dfe3ec'),(.05,1,.22),.4,.72);L+=[q,sp];br=max(0,1-abs(y-es-.18)/.22)
        if br>0: tp=sp[0].reshape(-1,3);tp=tp[tp[:,1].argmax()];m=M();[m.tri(tp+rot('y',90)@rot('z',a)@V(-.16,0,0),tp+rot('y',90)@rot('z',a)@V(.16,0,0),tp+rot('y',90)@rot('z',a)@V(0,2.1*br,0),srgb('#fff6da'),'x') for a in range(0,360,45)];L.append(lum(static(m),3))
        for i,(n,tr,x_,z_,g) in enumerate((('jovem','novato',16.2,-7.0,64),)): L.append(aventureiro(n,tr,faz('conversa' if i else 'para',n,t,i),'surpreso' if i==0 else 'feliz',(x_,0,z_),g,t,k=i)[0])
        F.append((13,10,4,1.2,.9,.6,13));eye=(9.0+1.4*x,6.4,5.4-1.0*x);at=(20.6,8.0,-4.0);fov=48
    elif u<b4:   # chama a raposinha
        x=u-b3;ju=e('chamei')-b3+.10;pa=e('passear')-b3;O=V(-3.0,0,1.);R=rot('y',40);bo=O+R@V(0,0,2.6);k=rampa(x,ju,ju+.55);ab=rampa(x,ju-.3,ju-.02);al=V(1.5,0,4.0);p=agachado(t,1,spine=(11,0,0),head=(-4,-8+6*math.sin(t*3),4));q=DN(p,'feliz',O,40,t=t,wind=.2,hand=(('R',(-1.2,4.2+ab*.9,2.4)),('L',(1.3,4.1,2.3))));L+=[q,put(bolsa(ab,1.1,t),bo,40,.86)];F.append(luzp(bo+[0,1.6,2],.35,t,4))
        if x>ju:
            o=mix(bo+[0,1.2,0],al,k)+[0,3.4*math.sin(math.pi*k),0];s=.35+.65*rampa(k,.05,.5);gi=rumo(bo,al)-360*k;y=x-ju-.55;a=rampa(y,0,.2);pf=pmb(b_salto(k,t),b_pe(t),a);gi=gi if y<0 else rumo(bo,al)-360*sm(y/.75)*(1)+50*rampa(y,.7,1.);L.append(doente(bicho('raposa',pf,'feliz',o,gi,t,s)[0],.42*(.6+.4*math.sin(t*5)),t));F.append(luzp(o+[0,3,2],.35,t,5));L.append(burst(bo+[0,2.4,0],x-ju,30,'#ffd070',4,7,.14,.6))
        M_=V(5.6,0,2.4);ch=rampa(x,pa-.55,pa-.05);pm_=pm(faz('ri','moca',t,1),agachado(t,1,spine=(26,0,0),head=(6,0,0)),ch);ta=rampa(x,pa-.15,pa+.2);gg=rumo(M_,al);hp=tuple(rot('y',gg).T@(al+V(.2,3.9+.12*math.sin(t*9),1.0)-M_)/ .98);cg=rampa(x,pa+.25,b4-b3+.1);w,I_=aventureiro('moca','sacerdote',pm_,'feliz',M_,gg,t,k=1,hand=('R',tuple(mix((-1.7,4.2,.6),hp,ta))),maos={'R':'reta'});pt=I_['g'](I_['W']['handR'][0]@V(-1.62,4.1,0)+I_['W']['handR'][1]);w=doente(w,.85,t,pt,.2+3.0*cg) if cg>0 else w;L.append(w);F.append(luzp(pt+[0,.6,1.5],1.1*cg,t,3.5))
        povo_(lambda o:o[2]>-4 and abs(o[0])<11);z=rampa(x,0,b4-b3);eye=mix((1.6,5.2,18.5),(1.6,5.4,17.6),z);at=mix((-.6,3.5,2),(1.5,3.5,2.4),z);fov=46
    else:        # de pessoa em pessoa
        x=u-b4;Z=V(5.2,0,2.2);ca=e('todo')-b4+.25;DS=V(-2.6,0,2.2);q=idle(t);lk=math.sin(x*2.6);q['head']=(-2,46*lk,0);q['spine']=(-4,16*lk,0);L.append(DN(q,'feliz' if x<.5 else 'surpreso' if x<ca else 'medo',DS,14,t=t,wind=.3));fx=bicho('raposa',b_pe(t),'alegre',(1.4,0,4.2),20+30*math.sin(x*2),t);L.append(doente(fx[0],.5,t));H_=[(np.hypot(*(o-Z)[[0,2]]),i) for i,(n,tr,o,g,ac) in enumerate(RODA)];n_=0
        for d,i in sorted(H_):
            n,tr,o,g,ac=RODA[i];ti=.15+d/9.5;c=x-ti;fa=ca+.10+.045*d+.25*((i*7)%5)/5;v=x-fa
            if abs(o[0]+2.6)<2.6 and o[2]>-3: continue
            q=None
            if v<.42: k=rampa(c,0,.35);q=aventureiro(n,tr,pm(faz(ac,n,t,i),faz('fraco' if i%2 else 'medo',n,t,i),rampa(c,.25,.8)),'feliz' if c<.2 else 'surpreso' if c<.7 else 'medo',o,g,t,k=i)[0];q=doente(q,.8*k,t,o+[0,3.5,0]+np.array([Z[0]-o[0],0,Z[2]-o[2]])/max(1,d)*1.5,1+7*k,seed=i) if k>0 else q
            L.append(cai(q,v,o,t,g+90*(1 if i%2 else -1),i))
        k=rampa(x,0,.4);mo=cai(doente(aventureiro('moca','sacerdote',faz('fraco','moca',t,1),'surpreso' if x<1 else 'medo',Z,-60,t,k=1)[0],.85,t) if x<ca+.43 else None,x-ca,Z,t,60,3);L.append(mo);r=x*9.5
        cr=clima('dia','rubro',rampa(x,.3,ca+.5));z=rampa(x,0,D-b4);F.append(luzp((3,5,6),.45,t,9));eye=mix((.4,5.6,19.5),(-2.5,15.5,22.5),z);at=mix((.3,4.3,1),(0,2.5,-5.5),z);return tela(join(*L),eye,at,mix(46,52,z),cr,F,t=t,ext=32,cen=(0,4,-5))
    return tela(join(*L),eye,at,fov,'dia',F,t=t,ext=32,cen=(at[0]*.7,4,at[2]*.7-3))
# ---- 7. tapete de ossos
@unico
def _mini(tipo=0):
    """gente e ossinhos para a cidade vista de cima (24 e 36 triangulos)"""
    m=M()
    if tipo==0: lathe(m,[(0,.42),(1.1,.26)],'x',srgb('#8a8078'),seg=5,cap=(0,0));box(m,(0,1.35,0),(.46,.5,.46),'x',srgb('#d8a884'))
    else: c=srgb('#f0e6cc');box(m,(0,.18,0),(.34,.32,1.9),'x',c*.92,rot('y',38));box(m,(0,.30,0),(.34,.32,1.9),'x',c*.85,rot('y',-44));box(m,(0,.72,.1),(.78,.72,.72),'x',c)
    return static(m)
def espalha(P,S,G_,tipo,cor=None):
    """uma copia de _mini em cada ponto P (x,z), com tamanho S e giro G_"""
    k=S>.02
    if not k.any(): return None
    P,S,G_=P[k],S[k],np.radians(G_[k]);T,C,E=_mini(tipo);n=len(P);c,s=np.cos(G_)[:,None,None],np.sin(G_)[:,None,None];X=T[None]*S[:,None,None,None];Y=np.stack([X[...,0]*c+X[...,2]*s+P[:,0][:,None,None],X[...,1],-X[...,0]*s+X[...,2]*c+P[:,1][:,None,None]],-1);K=np.broadcast_to(C[None],(n,*C.shape)).copy()
    if cor is not None: K[:,:-12]*=cor[k][:,None]
    return Y.reshape(-1,3,3),K.reshape(-1,3),np.zeros(n*len(E))
def s_ossos(u,D,t):
    e=em_('ossos');b1=e('novatos')-.22;b2=e('questão')-.40;c1=e('caíam')-.12;lv=e('levantavam')-.10;c2=e('caíam',1)-.12;F=[]
    if u<b2:
        L=[*praca(),agua(FONTE_,t),motes(t,30,(0,6,0),(24,12,24),7,'#ff5a34',.06,.7,1.8,.6)];cr=clima('dia','rubro',.75)
        for i,(n,tr,o,g,ac) in enumerate(RODA):
            if math.hypot(o[0],o[2]-1)<(6. if u>=b1 else 5.) or o[2]>1.5: continue
            L.append(put(ossos(i%6),o,i*47))
        for o,i in LONGE: L.append(put(ossinhos(i%6),o,i*47))
    if u<b1:    # os fortes aguentam, tremendo
        x=u/b1
        for i,(n,tr,x_,z_,g) in enumerate((('ferreiro','guerreiro',-1.9,.6,14),('loiro','paladino',3.0,-2.2,-12),('pai','guerreiro',-5.6,-4.2,20))):
            a=t*38+i*2;tr_=.045*math.sin(a);p=stance(.75);p.update(spine=(4+2*math.sin(a*.7),8,0),head=(2,-6+2*math.sin(a),0),armL=(-24,0,30),foreL=(-96,0,-24),armR=(-24,0,-30),foreR=(-96,0,24));L.append(doente(aventureiro(n,tr,p,'dor' if (t*1.3+i*.4)%1.6<.25 else 'bravo',(x_+tr_,0,z_),g,t,k=i,maos='punho')[0],.42+.16*math.sin(t*6+i),t,seed=i));L.append(praga((x_,0,z_),t,.8,9,i,16))
        for i,(x_,z_) in enumerate(((4.6,2.6),(-6.2,2.0),(.8,-6))): n,tr=(('mulher',None),('jovem','cacador'),('bone',None))[i];v=u-.25-.45*i;L.append(cai(doente(aventureiro(n,tr,faz('fraco',n,t,i),'medo',(x_,0,z_),-x_*6,t,k=i)[0],.8,t) if v<.42 else None,v,(x_,0,z_),t,90*(1 if x_>0 else -1),i))
        F.append((3,9,10,.7,.5,.35,12));eye=(-2.4+1.6*x,3.4,15.5-1.6*x);at=(-.1,6.1,-.5);fov=48;sh=.05
    elif u<b2:  # os novatos caem, levantam, caem
        y=(u-b1)/(b2-b1);sh=.30*max(0,1-abs(u-c1-.30)/.2)+.30*max(0,1-abs(u-c2-.30)/.2)
        for i,(n,tr,x_,z_,g,dt) in enumerate((('jovem','novato',0,1.2,0,0),('moca','novato',-4.4,-2.0,16,.10),('loiro','novato',4.3,-2.6,-16,.18))):
            o=V(x_,0,z_);a,b,c=c1+dt,lv+dt,c2+dt*.7;q=None
            if u<a+.42 or b<u<c+.42: f_='medo' if u<b else ('surpreso' if u<b+.75 else 'feliz') if u<c-.12 else 'dor';p=faz('fraco',n,t,i) if u<a else pm(faz('medo',n,t,i),faz('acena',n,t*1.3,i),rampa(u,b+.55,b+.85)*(1-rampa(u,c-.15,c)));q=doente(aventureiro(n,tr,p,f_,o,g,t,k=i)[0],.72,t,seed=i)
            L.append(cai(q,u-a,o,t,(75,-80,85)[i],i) if u<b else ergue(q,u-b,o,i) if u<c else cai(q,u-c,o,t,(-80,80,-85)[i],i))
        F.append((3,9,11,.7,.5,.35,12));eye=(1.4-2.4*y,4.6,17.2-1.4*y);at=(0,4.6,0);fov=46
    else:       # a cidade vista de cima, quarteirao por quarteirao
        x=u-b2;z=x/(D-b2);P,d=ruas();r=np.random.default_rng(8);f=r.random(len(P));g=f*360;R_=5+82*rampa(x,.35,e('tapete')-b2+.3)**1.25;k=np.clip((R_-d*(.86+.28*f))/3.2,0,1);pa=np.stack([np.sin(t*1.4+f*40),np.cos(t*1.2+f*50)],1)*.7;co=np.array([srgb(c) for c in('#b0483a','#d0a050','#5f7f9a','#7a9a5a','#c9bfae','#8a6a9a')])[(f*997).astype(int)%6]*2.2
        L=[cidade_alta(),espalha(P+pa*(1-k)[:,None],np.where(k<.35,1.15,0.),g,0,co),espalha(P,np.where(k>=.35,(.65+.75*np.sin(np.pi*np.clip((k-.35)/.65,0,1)*.62))*1.02,0),g,1)]
        a=math.radians(35+125*z);cr=clima('dia','tarde',rampa(z,.2,.8)*.55);cr=dict(cr,sun=(math.sin(a)*.9,.66-.10*z,math.cos(a)*.9),fog=(cr['fog'][0],.0018,cr['fog'][2],cr['fog'][3]))
        W_=[(-22.5,30),(-22.5,7.5),(-7.5,7.5),(-7.5,-7.5),(7.5,-7.5),(7.5,-22.5)];kf=min(.999,z)*5;i=int(kf);b=mix((*W_[i],0),(*W_[i+1],0),kf-i);hd=rumo((W_[i][0],0,W_[i][1]),(W_[i+1][0],0,W_[i+1][1]));o=V(b[0],0,b[1]);L+=[put(bicho('raposa',b_corre(t*13,.8,t),'alegre',(0,0,0),0,t)[0],o,hd,.95)];F=[(o[0],2.6,o[2],2.4,1.1,.35,6)]
        eye=mix((-9,44,46),(4,104,50),sm(z));at=mix((-6,0,6),(0,0,1),z);return tela(join(*L),eye,at,48,cr,F,t=t,ext=mix(44,82,z).item() if hasattr(mix(44,82,z),'item') else 60,cen=(0,0,0))
    return tela(join(*L),eye,at,fov,cr,F,t=t,ext=26,cen=(0,4,-2),shake=sh)
# ---- 8. a quarentena
@unico
def placa():
    """placa de madeira com o desenho de uma caveirinha riscada"""
    m=M();lathe(m,[(0,.24),(8.2,.18)],'x','wood',seg=6);lathe(m,[(-.16,2.0),(.16,2.0)],'x',srgb('#caa06a'),(0,7.2,.3),rot('x',90),seg=12);lathe(m,[(.12,2.0),(.24,2.0),(.24,1.62),(.12,1.62)],'x',srgb('#b02a20'),(0,7.2,.3),rot('x',90),seg=12,cap=(0,0));caveira(m,(0,6.55,.42),I,1.0);box(m,(0,7.2,1.10),(3.4,.34,.16),'x',srgb('#c22d22'),rot('z',38));return static(m)
def corda(a,b,k,t,cai_=.9,c='#c9a56a'):
    """corda de a ate b, com fitas vermelhas; k = quanto ja esticou"""
    if k<=0: return None
    a,b=V(*a),V(*b);n=10;P=[a+(b-a)*k*j/n-[0,cai_*4*(j/n)*(1-j/n)*k*(1+.12*math.sin(t*3)),0] for j in range(n+1)];m=M()
    for j in range(n): d=P[j+1]-P[j];box(m,(P[j]+P[j+1])/2,(.16,np.linalg.norm(d)+.05,.16),'x',srgb(c),align(V(0,1,0),d))
    for j in range(1,n,2): w=.22+.1*math.sin(t*4+j);m.tri(P[j]+[-.3,0,.1],P[j]+[.3,0,.1],P[j]+[w-.2,-1.5,.15],srgb('#b8322a'),'x')
    return static(m)
def mao_do_ceu(o,t,pose='pinca',s=6.):
    """mao gigante que desce das nuvens: a ponta dos dedos fica em o. Manga azul com barra dourada"""
    T,tp=mao(-1,dedos(pose,t,.15));p0=(tp[3][0]+tp[4][0])/2;T=(T-p0)*s;q=(T,np.tile(srgb('#e9b48a'),(len(T),1))*(.9+.2*don.np.random.default_rng(1).random((len(T),1))),np.zeros(len(T)));m=M();c=(V(-1.12,6.3,0)+rot('z',-13)@V(0,-2.0,0)-p0)*s;az,ou=srgb('#34506e'),srgb('#d9a13c');lathe(m,[(0,2.3),(1.6,2.7),(30,5.4)],'x',az,c,rot('z',-13)@I,seg=10,cap=(1,0));lathe(m,[(-.2,2.5),(1.3,2.9)],'x',ou,c,rot('z',-13),seg=10,cap=(0,0));a=static(m);return join((q[0]+V(*o),q[1],q[2]),(a[0]+V(*o),a[1],a[2]))
def s_quarentena(u,D,t):
    e=em_('quarentena');po=e('quarentena')-.45;nf=e('não')-.05;b1=e('estranha')-1.15;ZC=-8.;L=[*praca(),agua(FONTE_,t),motes(t,20,(0,6,0),(24,12,24),7,'#ff5a34',.05,.7,1.8,.6)];F=[];cr=clima('dia','rubro',.45)
    for i,(n,tr,o,g,ac) in enumerate(RODA):
        if abs(o[0])<7.5 or o[2]>2: continue
        L.append(put(ossos(i%6),o,i*47))
    ks=rampa(u,.1,po)**1.;y=15*(1-ks);so=rampa(u,po+.20,po+1.0);L.append(put(placa(),(0,y if u<po else 0,ZC),4*math.sin(u*2)*(u<po)))
    if so<1: L.append(mao_do_ceu((0,8.2+y+34*so**1.6,ZC+.3),t))
    for s in(-1,1): m=M();lathe(m,[(0,.34),(5.6,.26),(5.7,.42),(6.0,.3)],'x','wood',(s*11.5,0,ZC),seg=6);k=rampa(u,po-.05,po+.45);L+=[static(m),corda((0,5.0,ZC),(s*11.5,5.2,ZC),k,t),corda((0,3.0,ZC),(s*11.5,3.2,ZC),k,t+1,.7)]
    if u<b1: L+=[burst((0,.3,ZC),u-po,40,'#d8c8a8',5,9,.22,.8)]
    # quem passa por baixo: (nome, traje, x, hora em que chega na corda)
    for i,(n,tr,x_,tc,v) in enumerate((('bone',None,-3.6,nf+.35,7.6),('moca','xama',3.4,nf+1.15,8.),('loiro','cacador',-6.0,nf+2.6,7.),('jovem','novato',6.2,nf+3.3,8.),('ferreiro','guerreiro',-4.4,nf+4.5,7.))):
        z=ZC+v*(u-tc);z=z if z<-0.5 or i>9 else z
        if z<-24 or z>13: continue
        ab=math.exp(-((z-ZC)/1.7)**2);p=walk(t*7*ritmo(n,i)[0]+i,.85);p['spine']=(p['spine'][0]+58*ab,0,0);p['head']=(-30*ab,(24*math.sin(t*5)) if z<ZC else 0,0);p['bob']=p['bob']-1.9*ab
        for q_ in('L','R'): a=p['thigh'+q_];p['thigh'+q_]=(a[0]-46*ab,0,0);b=p['shin'+q_];p['shin'+q_]=(b[0]+72*ab,0,0)
        L.append(aventureiro(n,tr,p,'curioso' if z<ZC+1 else 'ironico',(x_+(np.sign(x_)*.32*max(0,z+2)),0,z),0,t,k=i)[0])
    zc=ZC+9*(u-nf-2.0)
    if -22<zc<14: L.append(bicho('cachorro',b_corre(u*13,.8,t),'alegre',(-1.6-.25*max(0,zc+2),0,zc),0,t,.85)[0])
    if u<b1: z=sm(u/b1);w=rampa(u,nf-.3,nf+.4);eye=mix(mix((-3,3.4,18),(-1.5,5.,17),z),(1.6,4.4,13.5),w);at=mix(mix((0,11,ZC),(0,6.4,ZC),rampa(u,.2,po)),(0,4.2,ZC+1),w);fov=52
    else:       # ele conta nos dedos e desiste
        x=u-b1;pq=e('porque')-b1;de=e('ninguém')-b1-.1;n_=0 if x<.45 else 1 if x<.95 else 2 if x<pq else 3;f=('punho','um','dois','tres')[n_];x0=(0,.45,.95,pq)[n_];mp=(('punho','um','dois','tres')[max(0,n_-1)],f,min(1,(x-x0)/.12));h=rampa(x,0,.3)*(1-rampa(x,de,de+.25));sh_=rampa(x,de+.1,de+.45);p=idle(t);p['head']=(5*h-3*sh_,-20*h,-5*h+9*sh_);p['armL']=mix(p['armL'],(-24,0,28),sh_);p['armR']=mix(p['armR'],(-24,0,-28),sh_);p['foreL']=mix(p['foreL'],(-84,0,18),sh_);p['foreR']=mix(p['foreR'],(-84,0,-18),sh_);p={k:tuple(v) if not isinstance(v,(int,float)) else v for k,v in p.items()}
        hd=[('R',tuple(mix((-1.75,4.1,.4),(-1.25,6.4,1.9),h)))] if h>.02 else None;L.append(DN(p,None,(.6,0,4.2),-6,t=t,wind=.25,hand=hd,maos={'R':dedos(mp) if h>.02 else 'aberta','L':'solta' if sh_<.5 else 'aberta'},pulso={'R':((-.05,1,.05),(.2,.05,1),h)} if h>.02 else {'R':((-.75,.1,.6),(0,1,.1),sh_),'L':((.75,.1,.6),(0,1,.1),sh_)} if sh_>.02 else None));F.append((4,9,14,.75,.56,.38,10));z=x/(D-b1);eye=(2.0-1.5*z,6.4,20.5-1.5*z);at=(.1,5.9,2);fov=44
    return tela(join(*L),eye,at,fov,cr,F,t=t,ext=26,cen=(0,4,-4),shake=.5*max(0,1-abs(u-po-.05)/.3))
# ---- 9. os que fugiram
def some(q,k,t,cor='#ffd98a',seed=0):
    """a pessoa vira pontinhos de luz que sobem (saiu do jogo). k 0..1; ao contrario, ela volta"""
    if k<=0: return q
    if k>=1: return None
    r=np.random.default_rng(seed).random((len(q[2]),3));c=q[0].mean(1);h=(c[:,1]-c[:,1].min())/max(1e-6,np.ptp(c[:,1]));v=np.clip((k*1.7-.55*(1-h)-.25*r[:,0])/.9,0,1);z=(1-v)**.8*np.where(v>0,1,1);up=np.stack([(r[:,1]-.5)*2.4*v,5.*v**1.5*(.5+r[:,0]),(r[:,2]-.5)*2.4*v],1);T=(q[0]-c[:,None])*z[:,None,None]+c[:,None]+up[:,None];m=v>.03;C=q[1].copy();E=q[2].copy();C[m]=C[m]*(1-np.clip(v[m,None]*3,0,1))+srgb(cor)*np.clip(v[m,None]*3,0,1);E[m]=np.maximum(E[m],2.6*np.clip(v[m]*3,0,1));i=z>.02;return T[i],C[i],E[i]
def s_fuga(u,D,t):
    e=em_('fuga');b1=e('teve',1)-.18;b2=e('voltou')-.32;L=[*estrada()];F=[(0,8,-44,3.2,.7,.35,18),(-8,14,-52,2.6,.6,.3,16)];L.append(motes(t,40,(0,14,-46),(40,26,8),7,'#ff5a34',.22,2.2,2.4,.8))
    if u<b1:
        x=u/b1
        for i in range(13):
            n,tr=_G[(i*3+1)%len(_G)];r=ritmo(n,i+4);x_=((i*37)%13-6)*1.05;v=9.5+2.4*r[0]+(i%3);z=-34+(i*5.1)%30+v*(u-.2);z=z if z<21 else z-54
            if z>16.5: continue
            L.append(aventureiro(n,tr,corre(t*12.5*r[0]+r[1],.95,head=(-10,30*math.sin(t*1.7+i)*(i%3==0),0)),('medo','surpreso','medo','dor')[i%4],(x_+math.sin(z*.13)*.8+(1 if x_>=0 else -1)*6.5*rampa(z,3,16),0,z),0,t,k=i,voz=.6*max(0,math.sin(t*6+i)),maos='aberta')[0])
        eye=(-2.6+1.6*x,3.2,27-2*x);at=(0,7.0,-10);fov=50
    elif u<b2:  # um para, ofega, e sai do jogo
        x=u-b1;sa=e('saiu')-b1-.05;st=.62;O=V(0,0,mix(-7,5,rampa(x,-.1,st)));w=1-rampa(x,st-.2,st+.1);p=pm(faz('medo','loiro',t),corre(t*12.5,1.),w);k=rampa(x,sa,sa+1.05)
        for i in range(5): n,tr=_G[(i*3+2)%len(_G)];z=-30+i*6+11*x;L.append(aventureiro(n,tr,corre(t*12.5+i,.95),'medo',((i%2*2-1)*(5.0+i*.7),0,z),0,t,k=i,maos='aberta')[0])
        p['head']=(-2,38*math.sin((x-st)*4.4)*(1-w),0);q=aventureiro('loiro','cacador',p,'medo',O,0,t,maos='aberta')[0];L+=[some(q,k,t),motes(t,int(50*rampa(x,sa,sa+.4)),(0,9,5),(5,14,5),5,'#ffd98a',.08,3.4,2.8,.4)];F+=[(0,7,8,1.6*k*(1-k)*4*.5+.5,1.2*k*(1-k)*2+.4,.6*k*(1-k)*2+.25,8)];z=x/(b2-b1);eye=(2.2-1.4*z,5.6,20.5-1.6*z);at=(0,6.4+1.2*k,3);fov=44
    else:       # volta so para espiar: so os olhos por cima do muro
        x=u-b2;es=e('espiar')-b2;C_=V(13.4,0,11.6);k=1-rampa(x,0,.55);up=rampa(x,.45,es+.10);an=rampa(x,.1,.8);p=idle(t);sw=math.sin((x-.3)*7.);p['head']=(2,20*sw*up,0);y=-6.6+2.55*up+.07*abs(math.sin(x*16))*(1-up);O=C_+[0,y,0];ex=expr('medo',ox=.10*sw*up,pal=0);h=tuple((V(-1.35,4.25,14-.35)-O)/1.04)if 0 else None
        q=aventureiro('loiro','cacador',p,ex,O,0,t,hand=(('L',(1.25,8.05,1.75)),('R',(-1.25,8.05,1.75))),maos='segurar',pulso={'L':((0,-.2,1),(0,-1,0)),'R':((0,-.2,1),(0,-1,0))})[0];L+=[some(q,k,t,seed=2),motes(t,int(34*(k>.02)+4),(13.4,6,11.6),(4,7,3),5,'#ffd98a',.07,-1.8,2.8,.4)];F+=[(12,7.5,17,1.05,.75,.45,7)];z=x/(D-b2);eye=(12.2+1.0*z,5.3,26-2.2*z);at=(13.2,4.7,13);fov=36
    return tela(join(*L),eye,at,fov,'tarde',F,t=t,ext=34,cen=(at[0],4,-4 if u<b1 else 6))
# ---- 10. os que cuidaram
def brilho_mao(I_,t,k=1.,n='LR'):
    """luz dourada nas maos de quem cura: (malha, luzes)"""
    L,F=[],[]
    for j,h in enumerate(n): c=I_['g'](palma(I_['W'],h,.35,.25)[0]);r=np.random.default_rng(3+j);L.append(fogo(c+r.normal(0,.10,(9,3)),t,.34*k,.9,1.5,j));L.append(motes(t+j,int(14*k),c+[0,1,0],(1.6,3,1.6),j,'#ffe08a',.055,2.,3.,.3));F.append((*(c+[0,.4,.6]),1.05*k,.76*k,.32*k,5.))
    L=[(q[0],np.maximum(q[1],srgb('#ffc84a')*.9),q[2]) for q in L if q is not None];return join(*L) if L else None,F
def s_cuidaram(u,D,t):
    e=em_('cuidaram');b1=e('salvar')-.30;b2=e('teve',1)-.18;F=[]
    if u<b2: L=[*praca(),agua(FONTE_,t),motes(t,34,(0,6,0),(24,12,24),7,'#ff5a34',.06,.7,1.8,.6)];cr=clima('dia','rubro',.8)
    if u<b1:    # contra a corrente
        x=u/b1;zc=-20+22*x**.9;q,I_=aventureiro('curandeira','sacerdote',corre(t*12.5,1.,armL=(-46,0,26),armR=(-46,0,-26),foreL=(-62,0,0),foreR=(-62,0,0)),'determinado',(.0,0,zc),0,t,maos='aberta');g,f=brilho_mao(I_,t);L+=[q,g];F+=f
        for i in range(12):
            n,tr=_G[(i*3+4)%len(_G)];r=ritmo(n,i);s=1 if i%2 else -1;x_=s*(3.1+(i*1.7)%5.5);z=11-(i*4.3)%26-10.5*u*r[0];z=z if z>-30 else z+40
            if z>9: continue
            L.append(doente(aventureiro(n,tr,corre(t*12*r[0]+r[1],.95),'medo',(x_,0,z),180-s*6,t,k=i,maos='aberta')[0],.6 if i%3==0 else 0,t,seed=i))
        for i,(n,tr,o,g_,ac) in enumerate(RODA):
            if i%2 and abs(o[0])>3 and o[2]<0: L.append(put(ossos(i%6),o,i*47))
        eye=(1.8-1.2*x,3.8,15.5+1.*x);at=(0,6.2,-6+4*x);fov=48
    elif u<b2:  # traz um desconhecido de volta
        x=u-b1;sv=e('salvar')-b1+.15;O=V(2.3,0,.6);C_=V(-2.5,0,1.4);k=rampa(x,0,sv);p=agachado(t,1,spine=(16-6*rampa(x,sv,sv+.5),0,0),head=(6-14*rampa(x,sv,sv+.5),0,0));p2=rot('y',74).T;ho=lambda s:tuple(p2@(V(.9+.5*math.sin(t*3)*.3,3.2+1.2*rampa(x,sv-.1,sv+.4),1.2+s*.9)-C_)/1.06);q,I_=aventureiro('curandeira','sacerdote',p,'sereno' if x<sv+.4 else 'feliz',C_,74,t,hand=(('L',ho(-1)),('R',ho(1))),maos='aberta');g,f=brilho_mao(I_,t,.6+.7*k);L+=[q,g];F+=f
        y=x-sv;pp=vive('jovem',t,armL=(-34,0,12),armR=(-34,0,-12),foreL=(-62,0,0),foreR=(-62,0,0),head=(12-16*rampa(y,.7,1.1),-10,0));v=aventureiro('jovem','novato',pp,'surpreso' if y<.8 else 'feliz',O,-52,t,maos='aberta')[0];L.append(ergue(v,y,O,2));L.append(burst(O+[0,1,0],y-.12,60,'#ffd98a',6,11,.2,1.));m=M();rr=7*max(0,y)
        if 0<y<.9:
            for i in range(30): a,b=2*math.pi*i/30,2*math.pi*(i+1)/30;P=lambda r,a:O+V(r*math.sin(a),.14,r*math.cos(a));m.quad(P(rr,a),P(rr,b),P(rr+.5,b),P(rr+.5,a),srgb('#ffcf6a')*(1-y/.9),'x')
            L.append(lum(static(m),2.2*(1-y/.9)))
        F.append((2.4,5,3.5,1.3*rampa(y,-.2,.1)*(1-.6*rampa(y,.2,1)),.92*rampa(y,-.2,.1)*(1-.6*rampa(y,.2,1)),.38*rampa(y,-.2,.1)*(1-.6*rampa(y,.2,1)),9))
        for i,(n,tr,o,g_,ac) in enumerate(RODA):
            if o[2]<-3: L.append(put(ossos(i%6),o,i*47))
        z=x/(b2-b1);eye=(1.6-2.4*z,4.8,20.5-1.6*z);at=(0,4.4,.6);fov=44
    else:       # o velho no portao
        x=u-b2;na=e('não')-b2-.05;L=[*estrada(),motes(t,40,(0,14,-46),(40,26,8),7,'#ff5a34',.22,2.2,2.4,.8)];F+=[(0,8,-46,1.5,.5,.28,13),(3,10,-26,.95,.72,.48,13)];cr='tarde';g_=rampa(x,na-.12,na+.08);b=math.sin(t*9);p=idle(t);p.update(armL=(-8,0,82+6*b*(1-g_)),armR=(-8,0,-82-6*b*(1-g_)),foreL=(-10,0,10),foreR=(-10,0,-10),spine=(2+9*g_,0,0),head=(-4-3*g_,(12*math.sin(t*2.2))*(1-g_),(5*math.sin(t*11))*g_),thighL=(-6,0,12),thighR=(-6,0,-12),shinL=(8,0,0),shinR=(8,0,0));O=V(0,0,-37.)
        L.append(aventureiro('velho',None,p,mixe(expr('medo'),expr('bravo',olho=1.05),g_),O,0,t,maos='aberta',pulso={'L':((.8,.5,.1),(0,0,1)),'R':((-.8,.5,.1),(0,0,1))},voz=min(1,1.35*VOZ['ab'])*(x>na-.15)+.25*max(0,math.sin(t*9))*(x<na-.3))[0])
        for i,(n,tr,x_,z_) in enumerate((('jovem','cacador',-3.7,-29.5),('mulher',None,3.9,-28.6))): w=1-rampa(x,.35,.8);L.append(aventureiro(n,tr,pm(faz('medo' if x>na else 'para',n,t,i),walk(t*7+i,.8),w),'surpreso',(x_,0,z_+4*w),180,t,k=i)[0])
        z=rampa(x,na-.25,na+.15);k=x/(D-b2);eye=mix((-1.6+1.4*k,5.4,-16),(-.3,7.2,-23.8),z);at=mix((0,6.6,-38),(0,7.0,-37),z);return tela(join(*L),eye,at,mix(48,46,z),cr,F,t=t,ext=26,cen=(0,5,-34),shake=.10*g_*(1-rampa(x,na+.3,na+.6)))
    return tela(join(*L),eye,at,fov,cr,F,t=t,ext=28,cen=(0,4,-3))
# ---- 11. os que espalharam
def s_espalharam(u,D,t):
    e=em_('espalharam');b1=e('propósito')-.55;b2=e('saiu')-.15;L=[*praca()];F=[];n='aba'
    if u<b1:    # o sorriso no escuro
        x=u/b1;a=t*9;p=idle(t,spine=(8,0,0),head=(8-10*x,6*math.sin(t*1.5),-6));h=.32*math.sin(a);ex=mixe(expr('ironico',pal=.42,sorr=.5),expr('ironico',pal=.30,sorr=1.35,larg=1.35,angL=.42,angR=.52,inc=.40),rampa(x,.15,.6));L.append(aventureiro(n,None,p,ex,(0,0,0),0,t,hand=(('L',(.26,5.2,1.75+h)),('R',(-.26,5.2,1.75-h))),maos='segurar',pulso={'L':((-.45,.10,.9),(-.9,0,-.45)),'R':((.45,.10,.9),(.9,0,-.45))})[0]);cr=dict(clima('rubro','breu',.80),expo=1.35);F+=[(-3.6,5.2,4.6,1.5,.34,.18,6.5),(3.5,9.5,4,.42,.40,.52,7)];L.append(praga((-3,0,2),t,1,9,2,22));eye=(.8-.5*x,6.5,13.0-2.2*x);at=(0,6.9,0);fov=40
    elif u<b2:  # encosta de proposito
        x=(u-b1)/(b2-b1);O=V(-2.0,0,0);S_=V(2.6,0,.4);k=rampa(x,.05,.35);to=k;g=62;hp=S_+[-.9,6.0,.7];h=tuple(rot('y',g).T@(hp-O)/1.1);q,I_=aventureiro(n,None,idle(t,spine=(6,-10*k,0),head=(0,-28,6)),expr('ironico',pal=.3,sorr=1.3,larg=1.3,angL=.42,angR=.5,inc=.4),O,g,t,hand=('R',tuple(mix((-1.6,4.2,1.),h,k))),maos={'R':'aberta','L':'solta'});L.append(doente(q,.85*rampa(x,.36,.5),t,hp,.3+9*rampa(x,.36,.95)));L.append(doente(aventureiro('moca','novato',faz('fraco','moca',t),'dor',S_,-30,t)[0],.8,t));cr=dict(clima('rubro','breu',.62),expo=1.3);F+=[luzp((1.8,6.4,3),.6,t,6),(-4,9,8,.5,.42,.40,9)];eye=(.6,6.2,14.2-1.2*x);at=(0,6.1,0);fov=42
    else:       # abre caminho de bracos abertos
        x=u-b2;z=-14+4.7*x+2.;w=walk(t*6.2,.9);w.update(armL=(-6,0,86+6*math.sin(t*3)),armR=(-6,0,-86-6*math.sin(t*3)),foreL=(-6,0,0),foreR=(-6,0,0));lg=rampa(u,e('só'),e('só')+.4);w['spine']=(-10*lg+3,8*math.sin(t*3.1),0);w['head']=(-16*lg+3*math.sin(t*16)*lg,0,6*math.sin(t*3.1));q=aventureiro(n,None,w,expr('ironico',pal=.25,sorr=1.4,larg=1.4,angL=.45,angR=.5,inc=.4,ab=.5*lg),(0,0,z),0,t,maos='aberta',voz=.6*lg*max(0,math.sin(t*16)))[0];L.append(doente(q,.62,t));F.append(luzp((0,6.5,z+3),.45,t,8))
        for i in range(18):
            s=1 if i%2 else -1;n_,tr=_G[(i*3+2)%len(_G)];zz=-15+1.75*i;x_=s*(3.9+(i*1.3)%1.5);o=V(x_,0,zz);tq=(zz-(-12.))/4.7;v=x-tq-.55
            if zz>8.5: continue
            k=rampa(x,tq-.1,tq+.2);a=None
            if v<.42: a=doente(aventureiro(n_,tr,pm(faz('conversa',n_,t,i),faz('medo',n_,t,i),k),'feliz' if k<.2 else 'medo',o,-s*70,t,k=i)[0],.8*k,t,seed=i)
            L.append(cai(a,v,o,t,s*90,i))
        cr=clima('dia','rubro',.85);y=x/(D-b2);F.append((3,9,z+11,.6,.42,.3,10));eye=(-1.6+1.6*y,4.0,z+15.5);at=(0,5.9,z);fov=50
    return tela(join(*L),eye,at,fov,cr,F,t=t,ext=26,cen=(0,4,at[2]*.8-2))
# ---- 12. a praca vazia
def s_colo(u,D,t):
    e=em_('colo');aq=e('aquilo')-.35;de=e('era')-.05;L=[*praca(),agua(FONTE_,t),motes(t,26,(0,7,0),(26,14,20),7,'#c9c0c8',.05,.25,.9,.9)];S_=V(0,0,1.);F=[]
    for i,(n,tr,o,g,ac) in enumerate(RODA):
        if math.hypot(o[0],o[2]-3)<3.6: continue
        L.append(put(ossos(i%6),o,i*47))
    for i,(x,z) in enumerate(((-4.6,5.5),(5.0,4.4),(-6.5,8.5),(3.4,-2.),(-3.6,-1.2),(7.2,7.4))): L.append(put(ossos((i+2)%6),(x,0,z),i*70+15,.95))
    for o,i in LONGE: L.append(put(ossinhos(i%6),o,i*47))
    m=M();caixote(m,(0,0,.6),1.7,8);L.append(static(m));no=rampa(u,aq,aq+.45);ol=rampa(u,de,de+.5);ca=.5+.5*math.sin(t*2.1);lb=rampa(u,de+.55,de+.95)
    hR=mix((-.15-.75*ca,3.15+.12*math.sin(t*4.2),2.1),(-1.15,5.0,2.3),no);hR=mix(hR,(.75,3.75,2.75),lb);p=sitp(t,spine=(7-3*no+2*ol,0,0),head=(5-5*no+7*ol,4-24*no+36*ol,-5*ol),armL=(-30,0,12),foreL=(-60,0,-20),bob=-2.95);md=MAOS['aberta'].copy();md[:8]+=10+8*np.sin(t*2.4+np.arange(8)//2)*no
    q=posed(p,mixe(mixe(expr('sereno',sorr=-.1),expr('surpreso',ab=.05),no),expr('triste'),ol),S_,0,t=t,wind=.12,hand=(('R',tuple(hR)),('L',(1.15,3.35,2.0))),maos={'R':dedos(('solta',md,no)),'L':'solta'},pulso={'R':(mix((.8,-.1,.5),(-.05,1,.1),no),mix((0,-1,.1),(.3,0,-1),no),.9)});pt=q[3]['handR'][0]@V(-1.62,3.95,0)+q[3]['handR'][1];kr=rampa(u,aq-.25,aq+.5);L.append(doente(q[:3],.9*kr,t,pt,.55+.7*kr));F.append(luzp(pt+[0,.2,1.2],.55*kr,t,3.4))
    pb=b_colo(t);b=rampa(u,de+.1,de+.6);pb['cab']=(8-30*b+4*math.sin(t*1.3)*(1-b),-28*b+10*math.sin(t*.7)*(1-b),6*b);pb['r1']=(18,-30+14*math.sin(t*2.4),0);fc='carinho' if u<aq+.3 else 'curioso' if u<de+.75 else 'lambe';y=u-de-.75
    if y>0: pb['cab']=(-16+13*math.sin(y*13),-30,8);pb['boca']=(0,0,0)
    bx,bi=bicho('raposa',pb,fc,(-.35,2.0,2.55),70,t,.74);L.append(doente(bx,.22+.08*math.sin(t*3.2),t));F.append((5,10,14,.55,.44,.36,14))
    z=sm(u/(aq+.2));eye=mix((-6.0,8.6,25.5),(2.4,4.9,18.0),z);eye=mix(eye,(1.5,4.7,15.4),rampa(u,aq,D));at=mix((0,4.6,0),(0,4.1,1.5),z);return tela(join(*L),eye,at,44,'deserta',F,t=t,ext=30,cen=(0,4,-4))
# ---- 13. desligar o mundo
def cidadezinha(t,k,fase=None):
    """a praca em miniatura dentro da TV; k = 1 com ossos e vermelho, 0 limpa; fase = segundos de um replay em que caem um por um"""
    L=[slab((0,6.6,-3.33),(7.8,5.2,.1),'#6a2a2c' if k>.5 else '#5f8fc0',.75),slab((0,4.25,-2.6),(7.8,.5,1.5),'#a08d78',.55)]
    for i,(x,h) in enumerate(((-3.0,15),(-1.75,17.5),(1.9,14),(3.1,17.5))): L.append(lum(put(casa(10.2,h,i*5+3,1,CASAS[i%4],.3)[0],(x,4.5,-3.0),0,.115),.62))
    for i,x in enumerate((-3.2,-2.2,-1.2,1.5,2.4,3.3)):
        z=-2.15+.25*(i%2)
        if (k>.5 if fase is None else fase>1.0+.5*i): L.append(lum(put(ossos(i%6),(x,4.5,z),i*50,.26),.9))
        else: n,tr=_G[i];L.append(lum(put(aventureiro(n,tr,faz('danca' if i%2 else 'acena',n,t,i),'feliz',(0,0,0),-x*8,t,k=i)[0],(x,4.5,z),0,.17),.8))
    return L
def s_desligar(u,D,t):
    e=em_('desligar');of=e('desligar')+.12;on=e('ligar')-.05;c1=e('novo')+.42;c2=e('dois')-.32
    if u<c1:
        z=sm(u/of);m=M();sala_tv(m);L=[static(m)];lg=u<of or u>on;w=u-of;v=u-on;F=[(9,14,8,1.0,.60,.36,15)];L.append(slab((3.5,4.0,-1.78),(.14,.14,.05),'#ff3a20',3.))
        if lg:
            L+=cidadezinha(t,1 if u<on else 0);f=min(1,u/.75);cl=1 if u<of else rampa(v,0,.22)
            if u<of: d=posed({'spine':(12,0,0),'armL':(-120+14*math.sin(t*13),0,40),'armR':(-120-14*math.sin(t*12),0,-40),'thighL':(-40,0,10),'thighR':(-14,0,-10),'shinL':(60,0,0),'shinR':(40,0,0)} if f<1 else idle(t,head=(10,16*math.sin(t*2),0)),'medo' if f<1 else 'triste',(0,0,0),0,t=t,wind=.5)[:3];o=mix((-1.0,15,7.),(.1,4.5,-1.95),f**1.5);L.append(lum(put(d,o,(1-f)*200,mix(.9,.34,f).item()),.9 if f>=1 else 0));L.append(lum(put(bicho('raposa',b_senta(t),'triste',(0,0,0),-30,t)[0],(1.0,4.5,-1.95),0,.34),.9) if f>=1 else None)
            if cl<1: L=L[:1]+[(q[0]*[1,cl,1]+[0,6.6*(1-cl),0],q[1],q[2]) for q in L[1:] if q is not None]+[slab((0,6.6,-3.38),(7.8,5.2,.05),'#0a0a0e')]
            co=(1.6,.75,.6) if u<of else (1.2,1.5,2.0);F.append((0,6.6,1.0,.85*co[0],.85*co[1],.85*co[2],9))
        else:
            L.append(slab((0,6.6,-3.35),(7.8,5.2,.1),'#0a0a0e'));k=1-rampa(w,0,.32);L.append(motes(t,34,(0,7,4),(12,9,8),5,'#8f93b8',.05,.35,1.6,.9))
            if k>0: L.append(slab((0,6.6,-3.2),(7.6*min(1,k*1.5)+.1,.16*k+.05,.05),'#fff4e0',3.2));L.append(slab((0,6.6,-3.18),(.5*k,.5*k,.05),'#ffffff',3.5))
            F.append((0,6.6,1.,.9*k,.9*k,1.*k,8));F.append((-8,12,12,.8,.8,1.05,17))
        pu=rampa(u,on+.2,c1)**2;de_=max(0,min(u,on)-of);eye=mix(mix((3.4,7.8,24),(.9,7.0,18.6),z)+V(-1.5*de_,.1*de_,-2.6*de_),(0,6.7,5.2),pu);at=mix((0,6.2,-2.5),(0,6.6,-3),pu);return tela(join(*L),eye,at,40,'breu',F,t=t,expo=1.6 if lg else 2.0)
    if u<c2:    # a praca, limpa de novo
        su=e('sumiu')-.12;os_=e('ossos')-.05;L=[*praca(),agua(FONTE_,t)];kr=1-rampa(u,su-.15,su+.55);O=V(0,0,2);r=30*max(0,u-os_);z=(u-c1)/(c2-c1)
        for i,(n,tr,o,g,ac) in enumerate(RODA):
            d=np.hypot(*(o-O)[[0,2]]);x=u-os_-d/30
            if x<.42: L.append(put(ossos(i%6),o+[.05*math.sin(t*60+i)*(x>-.1),0,0],i*47) if x<0 else ergue(aventureiro(n,tr,faz(ac,n,t,i),'feliz',o,g,t,k=i)[0],x+.08,o,i))
            else: L.append(aventureiro(n,tr,faz('danca' if i%3==0 else 'acena' if i%3==1 else ac,n,t,i),'feliz' if i%4 else 'surpreso',o,g,t,k=i)[0])
        if u>os_: q=onda(O,r,t,1-rampa(r,26,40),'#ffc25a');L.append((q[0],np.tile(srgb('#ffcf70'),(len(q[2]),1)),q[2]) if q else None)
        L.append(motes(t,int(60*kr)+20,(0,7,0),(26,14,24),7,'#ff4a2c' if kr>.5 else '#ffe0a0',.08,.7+6*(1-kr)*kr,2.,.6));return tela(join(*L),(-2.5+3*z,7.5+1.5*z,19+1.5*z),(0,4.4,-4),52,clima('dia','rubro',kr),t=t,ext=32,cen=(0,4,-5))
    # duas silhuetas diante da tela, anotando
    x=u-c2;z=x/(D-c2);m=M();sala_tv(m);L=[static(m),*cidadezinha(t,rampa(x,.3,.9),x)];ol=rampa(u,e('esqueceram')-.45,e('esqueceram')-.05)
    for i in range(3): y=(t*.55+i/3)%1;L.append(slab((0,4.1+5*y,-1.86),(7.7,.05,.02),'#ffb09a',1.3))
    for i,(n,x_,g) in enumerate((('mae',-2.9,172),('loiro',3.0,-172))):
        s=1 if i else -1;p=sitp(t+i,bob=-2.4,spine=(12-3*ol,0,0),head=(2+4*math.sin(t*1.3+i*2),(s*46)*ol*1.0+6*math.sin(t*.9+i),0),armL=(-44,0,2),foreL=(-62,0,-10),armR=(-50+3*math.sin(t*14)*(1-ol),0,0),foreR=(-58,0,14));q,I_=morador(n,p,'curioso',(x_,0,6.4),g,t,k=i,maos={'R':'pinca','L':'segurar'},cor=('#5a5468',.45));L.append(q);c=I_['g'](palma(I_['W'],'L',.25,.1)[0]);m=M();box(m,c+[0,.10,0],(1.5,.10,2.0),'x',srgb('#e8dcc0'),rot('y',g)@rot('x',-28));box(m,c+[0,.02,0],(1.7,.10,2.2),'x',srgb('#6a3a2a'),rot('y',g)@rot('x',-28));c=I_['g'](palma(I_['W'],'R',.15,.3)[0]);box(m,c,(.10,1.3,.10),'x',srgb('#d9a13c'),rot('x',25)@rot('z',20));L.append(static(m));m=M();box(m,(x_,1.3,7.0),(2.6,2.2,2.2),'x',srgb('#4c3222'));box(m,(x_,4.0,8.2),(2.6,4.0,.3),'x',srgb('#4c3222'));L.append(static(m) if 0 else None);m=M();box(m,(x_,1.0,6.4),(2.4,2.0,2.2),'x',srgb('#4c3222'));L.append(static(m))
    return tela(join(*L),(4.6-5.4*z,9.6-1.5*z,25.5-5.*z),(0,6.0,-1),42,'breu',[(0,6.6,1.0,2.4,1.1,.8,12),(-7,12,14,.55,.55,.72,15)],t=t,expo=1.85)
# ---- 14. gente de verdade
def livre(k): return 1-(1-min(1,max(0,k)))**3
FIM4=[V(-2.5,0,-4.6),V(2.5,0,-4.6),V(-2.5,0,2.9),V(2.5,0,2.9)];COR4=['#8fb4d8','#d8b45a','#ffd98a','#ff4a2c']
@unico
def _mapa(lado):
    """metade do mapa de pergaminho (lado -1 ou 1), dobradica em x=0"""
    r=don.rng;m=M();c=srgb('#d8bd8a');n=6
    for i in range(n):
        for k in range(8): x0,x1=4.2*i/n,4.2*(i+1)/n;z0,z1=-6.4+11.6*k/8,-6.4+11.6*(k+1)/8;j=lambda x,z:V(lado*(x+(r.uniform(-.15,.10) if x>4.1 else 0)),.05,z+(r.uniform(-.12,.12) if z<-6.3 or z>5.1 else 0));a=[j(x0,z0),j(x1,z0),j(x1,z1),j(x0,z1)];m.quad(*(a if lado>0 else a[::-1]),c*r.uniform(.88,1.08),'x',v=.03);m.quad(*[p-[0,.06,0] for p in a],c*.6,'x')
    t_=srgb('#8a5a34')
    for k in range(6): z=-5.4+1.9*k;m.quad(V(lado*.2,.075,z),V(lado*3.9,.075,z+.3*lado),V(lado*3.9,.075,z+.3*lado+.05),V(lado*.2,.075,z+.05),t_*1.3,'x')
    f=FIM4[0 if lado<0 else 1],FIM4[2 if lado<0 else 3]
    if lado<0:
        for i in range(3): spike(m,f[0]+[-.5+.5*i,.08,-.2-.1*(i%2)],f[0]+[-.5+.5*i,1.1+.2*(i%2),-.2-.1*(i%2)],.5,'x',srgb('#5f7a3a'),5,1)     # longe: arvores
        for s in(-1,1): lathe(m,[(0,.34),(.10,.36),(.16,.2)],'x',srgb('#c2352a'),f[1]+[s*.28,.08,-.18],seg=9)      # cuidar: coracao
        m.tri(f[1]+[-.60,.2,-.05],f[1]+[.60,.2,-.05],f[1]+[0,.2,.78],srgb('#c2352a'),'x')
    else:
        P=ell(0,0,.85,.42,12);[m.tri(f[0]+[0,.10,0],f[0]+[P[i][0],.10,P[i][1]],f[0]+[P[(i+1)%12][0],.10,P[(i+1)%12][1]],srgb('#f3ead2'),'x') for i in range(12)];lathe(m,[(0,.32),(.12,.30)],'x',srgb('#3a5a78'),f[0]+[0,.06,0],seg=9);lathe(m,[(0,.15),(.16,.14)],'x',srgb('#141014'),f[0]+[0,.06,0],seg=8)   # espiar: olho
        for i in range(8): a=i*math.pi/4;m.tri(f[1]+[.25*math.cos(a+.4),.10,.25*math.sin(a+.4)],f[1]+[.25*math.cos(a-.4),.10,.25*math.sin(a-.4)],f[1]+[.85*math.cos(a),.10,.85*math.sin(a)],srgb('#d8301c'),'x')
        lathe(m,[(0,.36),(.14,.32)],'x',srgb('#d8301c'),f[1]+[0,.06,0],seg=9)
    return static(m)
@unico
def _peao(i):
    m=M();c=srgb(('#b0483a','#d0a050','#5f7f9a','#7a9a5a','#c9bfae','#8a6a9a')[i%6]);lathe(m,[(0,.26),(.10,.25),(.16,.16),(.55,.10),(.60,.17)],'x',c,seg=7);elipsoide(m,(0,.78,0),(.19,.19,.19),'x',c*1.1,4,7);return static(m)
@unico
def _casinha(i): r=don.rng;m=M();h=r.uniform(.5,1.0);c=srgb(CASAS[i%4][1]);t_=srgb(CASAS[i%4][3]);box(m,(0,h/2,0),(.62,h,.62),'x',c);[m.quad(V(-.38,h,s*.38),V(.38,h,s*.38),V(.38,h+.42,0),V(-.38,h+.42,0),t_,'x') for s in(-1,1)];[m.tri(V(s*.31,h,-.31),V(s*.31,h,.31),V(s*.31,h+.38,0),c,'x') for s in(-1,1)];return static(m)
@unico
def revista():
    """revista generica (sem nome nem marca): capa clara, faixa vermelha, caveirinha num circulo com rastros"""
    m=M();w,h=5.6,7.6;box(m,(0,.16,0),(w,.30,h),'x',srgb('#e9dfc8'));box(m,(0,.33,0),(w,.05,h),'x',srgb('#efe6d2'));box(m,(0,.36,-h/2+.75),(w,.04,1.5),'x',srgb('#a52a22'));box(m,(-w/2+.06,.18,0),(.14,.38,h),'x',srgb('#8d1c18'))
    for i,(x,l) in enumerate(((-1.0,2.6),(-1.3,2.0))): box(m,(x,.40,-h/2+.52+.45*i),(l,.03,.18),'x',srgb('#f0dcc0'))
    lathe(m,[(.36,2.0),(.40,1.98)],'x',srgb('#2f4a5a'),(0,0,.35),seg=20)
    for i in range(22): a=i*2.4;r_=.35+1.35*(i/22)**.6;lathe(m,[(.40,.11),(.46,.09)],'x',srgb('#ffcf7a' if i%4 else '#ff4a2c'),(r_*math.cos(a),0,.35+r_*math.sin(a)),seg=6)
    v=M();caveira(v,(0,0,0),I,.82);q=static(v);m.t+=[list((p*[1,1,.28])@rot('x',-90).T+V(0,.44,.85)) for p in q[0]];m.c+=list(q[1]);m.j+=['x']*len(q[1]);m.e+=[0]*len(q[1])
    for i in range(3): box(m,(-.6+.2*(i==2),.37,2.65+.34*i),(3.6-.5*(i==2),.03,.14),'x',srgb('#6a5a4a'))
    return static(m)
def s_mapa(u,D,t):
    e=em_('mapa');ge=e('gente')-.25;es=e('escolhendo')-.10;fz=e('fazer');fo=e('2007')-.62;rv=e('2007')-.02;H_=4.;L=[gabinete(),tampo((0,0,-.4),19,15.5,H_,'#5a3a28')];y0=V(0,H_,0);r=np.random.default_rng(6);n=32;dk=u<rv
    for i,(x,z,g) in enumerate(((-7.4,1.6,14),(7.5,-.6,-20),(-7.2,-3.8,-8),(7.0,4.4,30))): m=M();[box(m,(x+.1*k,H_+.04+.06*k,z+.08*k),(2.6,.05,3.4),'x',srgb('#e0d2b0')*(1-.04*k),rot('y',g+7*k)) for k in range(3)];[box(m,V(x,H_+.20,z)+rot('y',g+14)@V(0,0,-1.1+.42*k),(1.8,.02,.08),'x',srgb('#5a4636'),rot('y',g+14)) for k in range(6)];L.append(static(m))
    L+=[vela((-5.9,H_,-5.0),t,.7),vela((6.3,H_,-4.6),t,.62)];F=[luzt((-5.6,H_+3.4,-3.8),t,.50,0,8),luzt((6.0,H_+3.4,-3.4),t,.45,3,8),(1,16,9,.72,.56,.42,17)]
    if dk:
        f=sm((u-fo)/(rv-fo));L.append(put(_mapa(-1),y0));L.append((_mapa(1)[0]@rot('z',178*f).T+y0+[0,.02,0],*_mapa(1)[1:]));k=rampa(u,ge,ge+.7);vi=1-rampa(u,fo-.35,fo+.05)
        for i in range(n):
            a=i*2.4;d=.35+2.35*math.sqrt(i/n);p=V(d*math.cos(a),.08,d*math.sin(a)*.95-.7);kc=rampa(k,.02*i*.8,.02*i*.8+.45);G4=i%4
            if kc<1: qb=rampa(u,e('jogo')-.1,e('quebrado')+.1);pu_=abs(math.sin(u*(6.5+i%4)+i*1.7));L.append(put(_casinha(i%9),y0+p+V(0,(.10+.55*qb)*pu_*(1 if qb>0 else .6),0),i*31+22*qb*math.sin(u*9+i),(1-kc)))
            if kc>0:
                go=livre((u-es-.02*i)/1.55)*(u>es);T_=FIM4[G4]+V(.95*math.cos(i*1.9),0,.75*math.sin(i*1.9)+.55);q=mix(p,T_,go)+V(0,.16*abs(math.sin(u*13+i))*(0<go<.97),0)+rot('y',90)@((T_-p)/6)*math.sin(go*math.pi)*.5;b=1+.35*math.sin(math.pi*min(1,kc*1.2))*(kc<.84);L.append(put(_peao((3,1,4,0)[G4] if go>.3 else i%6),y0+q,i*20,1.15*b*kc*max(.01,vi)))
        for j in range(4):   # trilhas de luz
            g=livre((u-es)/1.3);m=M();A_=V(0,0,-.7);B_=FIM4[j];sd=rot('y',90)@(B_/6)*.55
            if g>0 and vi>0:
                for q in range(16):
                    if q/16>g: break
                    x0,x1=q/16,(q+.72)/16;P=lambda x:A_+(B_-A_)*x+sd*math.sin(x*math.pi)+[0,.10,0];d=P(x1)-P(x0);w=V(d[2],0,-d[0]);w=w/np.linalg.norm(w)*.11;m.quad(P(x0)-w,P(x0)+w,P(x1)+w,P(x1)-w,srgb(COR4[j]),'x',v=0)
                q=static(m);L.append((q[0]+y0,q[1],np.full(len(q[2]),(1.5+.6*math.sin(t*6+j))*vi)));c=srgb(COR4[j]);F.append((*(y0+B_*g+[0,1.2,0]),1.1*c[0]*vi,1.1*c[1]*vi,1.1*c[2]*vi,3.2))
        z=sm(u/es);w=rampa(u,es,fz+.3);eye=mix((-3.4,14.5,14.5),(0,24.5,8.4),w);eye=mix((3.0,10.4,15.5),eye,z);at=mix(mix((0,H_+.2,-.6),(0,H_,-.2),z),(0,H_,.7),w);fov=mix(44,46,w)
    else:       # a revista
        x=u-rv;z=x/(D-rv);k=livre(x/.6);L.append(put(revista(),y0+[0,2.6*math.sin(math.pi*min(1,x/.6))*.8,0],-8+360*(1-k),.6+.55*k));L.append(burst(y0+[0,.6,0],x,46,'#ffd98a',5,9,.14,.7));fl=max(0,1-x/.3);F.append((0,H_+4,2,2.6*fl,2.*fl,1.1*fl,9))
        pk=rampa(u,e('revistas')-.3,e('revistas')+.2);b=b_pe(t);b['cab']=(6,-14+10*math.sin(t*1.5),12*math.sin(t*1.1));b['dL']=(-62,0,6);b['dR']=(-62,0,-6);b['dl']=(18,0,0);b['dr']=(18,0,0);b['corpo']=(-34,0,0);L.append(bicho('raposa',b,'curioso' if u<e('mundo')-.3 else 'alegre',(3.4,H_-3.9+1.55*pk,-6.6),-18,t,1.15)[0] if pk>0 else None)
        q=DN(sitp(t,bob=-1.3,spine=(6,0,0),head=(-3,10+8*math.sin(t*.8),0),armL=(-30,0,12),armR=(-30,0,-12)),None,(-2.6,-6.5*(1-rampa(x,1.25,1.65))+.35*math.sin(math.pi*rampa(x,1.45,1.9)),-8.6),14,t=t,wind=.1,hand=(('L',(1.3,4.6,2.7)),('R',(-1.3,4.6,2.7))),maos='solta');L.append(q)
        z=rampa(x,1.25,D-rv-.6);eye=mix((1.0,20.5,9.6),(-.6,9.6,15.5),z);at=mix((0,H_,-1.6),(0,H_+1.3,-2.4),z);fov=44
    return tela(join(*L),eye,at,fov,'salao',F,t=t,ext=16,cen=(0,4,0),expo=1.45)
# ---- 15. janelas
FUROS=((1,3),(3,2),(1,1),(3,0));ZP=-14.
@unico
def comodo(cor='#b8794a',porta=0):
    """quarto atras de uma janela, com o centro da janela na origem e o fundo em z=-6"""
    m=M();c=srgb(cor);b=3.6;x=3.3;f=-3.55
    m.quad(V(-x,f,-6),V(x,f,-6),V(x,b,-6),V(-x,b,-6),c,'x');[m.quad(V(s*x,f,-.8),V(s*x,f,-6),V(s*x,b,-6),V(s*x,b,-.8),c*.8,'x') for s in(-1,1)];m.quad(V(-x,f,-.8),V(x,f,-.8),V(x,f,-6),V(-x,f,-6),srgb('#6a4630'),'x');m.quad(V(-x,b,-.8),V(x,b,-.8),V(x,b,-6),V(-x,b,-6),c*.6,'x');box(m,(0,f+.3,-5.9),(6.6,.5,.2),'x',c*.55)
    if porta: box(m,(1.5,-1.0,-5.95),(2.3,5.0,.2),'x',srgb('#1a1620'));[box(m,(1.5+s*1.25,-1.0,-5.9),(.25,5.2,.3),'x',srgb('#e2cfae')) for s in(-1,1)];box(m,(1.5,1.6,-5.9),(2.75,.25,.3),'x',srgb('#e2cfae'));box(m,(3.0,-1.0,-4.9),(.16,4.9,2.2),'x',srgb('#8a5a3a'),rot('y',12))
    else: box(m,(-1.6,.9,-5.9),(1.5,1.9,.12),'x',srgb('#4a3426'));box(m,(-1.6,.9,-5.82),(1.2,1.6,.1),'x',srgb('#7f9a8a'))
    return static(m)
def abajur(o,t=0): m=M();o=V(*o);lathe(m,[(0,.35),(.12,.32),(.18,.07),(1.5,.06)],'x',srgb('#4a3426'),o,seg=7);l=M();lathe(l,[(1.3,.62),(2.15,.36)],'x',srgb('#ffd08a'),o,seg=9);b=static(l);b[2][:]=1.6;return join(static(m),b)
def cortina(x0,x1,t,c='#8a3a30',v=0,z=-.95):
    m=M();n=max(3,int(abs(x1-x0)/.28));k=srgb(c)
    for i in range(n): a,b=x0+(x1-x0)*i/n,x0+(x1-x0)*(i+1)/n;w=lambda x,y:V(x+v*(1-y)*.9*math.sin(t*1.7+x)+v*(1-y)*.7,-2.35+4.7*y,z+.10*(1 if int(round((x-x0)/(x1-x0)*n))%2 else -1)+v*(1-y)*.6);[m.quad(w(a,q/3),w(b,q/3),w(b,(q+1)/3),w(a,(q+1)/3),k*(1 if i%2 else .8),'x',v=.03) for q in range(3)]
    return static(m)
def s_janelas(u,D,t):
    e=em_('janelas');h=[e('fugiram')-.42,e('espiaram')-.42,e('cuidaram')-.42,e('espalharam')-.42];P_=predio(5,4,5,'#6a5450',FUROS);C_=[V((i-2)*JX,6.6+k*JY,ZP) for i,k in FUROS];L=[*rua_hoje(),put(P_[0],(0,0,ZP)),put(P_[1],(0,0,ZP))]
    for i,(x,c) in enumerate(((-36.5,'#4a4a5c'),(36.5,'#5a5048'))): q=predio(5,3+i,9+i,c);L+=[put(q[0],(x,0,ZP-1.5)),put(q[1],(x,0,ZP-1.5))]
    L+=[estrelas(.8,0,500),motes(t,18,(0,12,-4),(26,20,8),4,'#ffd9a0',.05,-.25,1.2,.8)];F=[(x,11.6,-5.6,1.5,1.05,.55,8) for x in(-19,3,25)];ob=[]
    for j,c in enumerate(C_):
        x=u-h[j];ac=rampa(u,.9+j*.75,1.1+j*.75);w=[];ne=u>h[j]-.6 and u<(h[j+1]+.35 if j<3 else 99);k=ac
        if j==0:
            k=ac*(1-rampa(x,.85,.95));go=rampa(x,-.25,.95);p=walk(t*8,.9,head=(-4,-50*(1-rampa(x,.25,.5)),0));q,I_=morador('jovem',p,'medo',(-1.9+3.6*go,-3.5,-3.4),72,t,.5,obj=None,maos={'R':'punho','L':'punho'});w=[q,put(comodo('#b8794a',1)),abajur((-2.4,-3.5,-4.8))];b=I_['g'](palma(I_['W'],'R',.1,.2)[0]);m=M();box(m,b-[0,.62,0],(1.5,1.05,.5),'x',srgb('#6a3a26'),rot('y',72-90));box(m,b-[0,.62,0],(1.55,.16,.55),'x',srgb('#d0a050'),rot('y',72-90));w.append(static(m));w+=[cortina(-1.75,-1.2,t),cortina(1.75,1.2,t)]
        if j==1:
            ab=.16+.42*rampa(x,.05,.4);sw=math.sin((x-.3)*6)*rampa(x,.3,.5);O=V(.05,-3.75,-2.05);q,I_=morador('moca',idle(t,spine=(8,0,0),head=(0,16*sw,0)),expr('medo',ox=.09*sw,pal=.05),O,0,t,.5,k=2,hand=('R',(-1.0,7.0,1.5)),maos={'R':'segurar'});w=[q,put(comodo('#8a5f4a')),abajur((-2.2,-3.5,-4.6)),cortina(-1.75,-ab,t,'#a08a5c'),cortina(1.75,ab,t,'#a08a5c')]
        if j==2:
            b=math.sin(t*2.2);q1,_=morador('avo',sitp(t,armL=(-46,0,-6),armR=(-46,0,6),foreL=(-62,0,-8),foreR=(-62,0,8),bob=-2.4,head=(2,16,0)),'feliz',(-.95,-3.5,-3.2),38,t,.5,maos='segurar');q2,I_=morador('jovem',idle(t,spine=(17+2*b,0,0),head=(4,0,0)),'sereno',(1.45,-3.5,-3.3),-66,t,.5,k=4,hand=(('L',(.42,5.0,2.3)),('R',(-.42,5.0,2.3))),maos='segurar');bw=(I_['g'](palma(I_['W'],'L',.1,.2)[0])+I_['g'](palma(I_['W'],'R',.1,.2)[0]))/2;m=M();lathe(m,[(0,.14),(.12,.32),(.30,.38)],'x',srgb('#d9cdb0'),bw+[0,-.05,0],seg=9);box(m,(-1.0,-3.0,-3.6),(1.5,1.3,1.4),'x',srgb('#6a4a5a'));box(m,(-1.15,-1.8,-4.3),(1.6,3.0,.35),'x',srgb('#6a4a5a'));w=[q1,q2,static(m),put(comodo('#c08a50')),abajur((2.5,-3.5,-5.0)),motes(t,9,bw+[0,.9,0],(.4,1.4,.4),3,'#fff0d8',.05,.9,1.2,.15),cortina(-1.75,-1.35,t,'#7a5a3a'),cortina(1.75,1.35,t,'#7a5a3a')]
        if j==3: w=[put(comodo('#a8703f',1)),abajur((-2.2,-3.5,-4.6)),cortina(-1.75,-.95,t,'#9a8a78',.55),cortina(1.75,1.2,t,'#9a8a78',.35)];m=M();box(m,(-.4,-2.9,-4.2),(1.3,1.1,1.2),'x',srgb('#5a4636'));box(m,(-.4,-1.6,-4.75),(1.3,1.8,.2),'x',srgb('#5a4636'));w.append(static(m))
        s=1 if ne else 1
        for q in w:
            if q is not None: L.append((q[0]+c,q[1]*(.10+.90*k),q[2]*k if (q[2]>0).any() else q[2]))
        F.append((*(c+[-.6,1.6,-2.4]),3.3*k,2.2*k,1.05*k,6.5))
    K=[(V(6,7.5,29),V(0,13,-14),54),(V(1,13,24),V(-1.5,17,-14),52)]+[(c+[.5*(-1)**j,.4,15.6],c+[0,-.55,0],30) for j,c in enumerate(C_)];z=rampa(u,0,h[0]);eye,at,fov=[mix(K[0][i],K[1][i],z) for i in range(3)]
    for j in range(4): a=rampa(u,h[j]-.12,h[j]+.30);n_=K[2+j];eye,at,fov=mix(eye,n_[0],a),mix(at,n_[1],a),mix(fov,n_[2],a)
    x=u-h[3];eye=eye+V(0,0,1.6*rampa(x,.4,D-h[3]));return tela(join(*L),eye,at,float(fov),'hoje',F,t=t,ext=34,cen=(0,12,-10))
# ---- 16. quem voce e
def com_sono(s,q,f):
    """a raposinha dorme enrolada do lado dele"""
    t=s.t;b,_=bicho('raposa',b_dorme(t),'dormindo',(-1.35,0,3.2),58,t,.92);return join(q,b),[*f,(-1.2,3.2,6.2,.34,.27,.24,6)]
# ---- 17. tres dedos, e o pulo que emenda no gancho
def s_tres(u,D,t):
    e=em_('tres-dedos');tt=u-D;fu,cu,es=e('fugia')-.06,e('curava')-.06,e('espalhava')-.06;se=e('seja')-.15;ab=e('embaixo')-.45;pu=D-.62;L=[*praca(),agua(FONTE_,tt),motes(tt,34,(0,6,2),(26,12,26),7,'#ffd9a0',.055,.7,1.8,.6)]
    ab_=1-sm(rampa(u,pu+.05,D-.10))   # os vizinhos abrem espaco para ele e voltam ao lugar do gancho no pulo
    for i,(n,tr,o,g,ac) in enumerate(RODA): o=o+V((1 if o[0]>-.35 else -1)*2.1*ab_*max(0,1-abs(o[2]+3)/5),0,-1.2*ab_*(abs(o[0]+.35)<3.6 and o[2]>-5)) if abs(o[0])<6.5 else o;L.append(aventureiro(n,tr,faz(ac,n,tt,i),('feliz','feliz','surpreso','feliz')[i%4],o,g,tt,k=i,voz=.4*max(0,math.sin(tt*9+i))*(ac=='conversa'))[0])
    for o,i in LONGE: L.append(put(_longe(i),o,i*57%90-45))
    x=u-pu;k=min(1,max(0,x/(D-pu-.045)));O=V(-.35,-9.*rampa(x,.12,.52)**1.3,-1.5);du=rampa(x,.0,.30);h=rampa(u,fu-.30,fu)*(1-rampa(u,se,se+.3));ap=rampa(u,e('escreve')-.12,e('escreve')+.16)*(1-rampa(u,pu-.05,pu+.15));N=('punho','um','dois','tres');j=0 if u<fu else 1 if u<cu else 2 if u<es else 3;x0=(0,fu,cu,es)[j];mp=(N[max(0,j-1)],N[j],min(1,(u-x0)/.12));p=idle(t);G_=gesto(t,(1-h)*(1-ap));p.update({q:G_[q] for q in('foreR','armR')});p['head']=(-2+7*ap+20*du,-12*rampa(u,pu-.5,pu-.2)*(1-du),-3+5*math.sin(t*1.1));p['armL']=(-10,0,10);p['foreL']=(-26,0,0)
    p=pm(p,{'bob':-2.6,'spine':(30,0,0),'head':(18,0,0),'thighL':(-86,0,12),'shinL':(96,0,0),'thighR':(-60,0,-12),'shinR':(104,0,0),'armL':(-60,0,20),'armR':(-60,0,-20),'foreL':(-60,0,0),'foreR':(-60,0,0)},du);H_=None;pl=None;md=dedos(mp) if h>.02 else None
    if h>.02: b=.10*max(0,1-(u-x0)/.2)*(j>0);H_=('R',tuple(mix((-1.75,4.1,.4),(-1.75,6.5+b,2.0),h)));pl={'R':((-.08,1,.06),(.12,.05,1),h)}
    elif ap>.02: H_=('R',tuple(mix((-1.75,4.1,.4),(-1.15,4.9,2.5),ap)));pl={'R':((.12,-1,.30),(.25,.25,1),ap)};md=dedos(('solta','apontar',ap))
    q=posed(p,mixe(VOZ['expr'] or expr('curioso'),expr('surpreso'),rampa(x,-.1,.1)),O,0,t=t,wind=.25,hand=H_,maos={'R':md,'L':'solta'} if md is not None else None,pulso=pl);L.append(q[:3])
    A,b_=q[3]['spine'];sh=A@V(2.02,6.62,.75)+b_*[1,0,1]+[0,b_[1] if x<0 else 0,0];vi=rampa(u,pu-.75,pu-.55);en=rampa(u,pu-.30,pu-.02)*(1-rampa(x,0,.12));kf,f0=pulo(0);pf=b_senta(t)
    pf['cab']=(pf['cab'][0]-4*vi,(-20+14*math.sin(t*1.3))*(1-vi),(8*math.sin(t*1.7))*(1-vi));pf['o']=(0,-.10-.35*en,0);pf['corpo']=(-34+22*en,0,0);pf['r1']=(-6,20+16*math.sin(t*5),0)
    if x<=0: bx=bicho('raposa',pf,'alegre' if vi<.5 else 'atento',sh,-6,t,.46)[0]
    else: y=k**1.15;o=mix(sh,f0,y)+[0,1.5*math.sin(math.pi*y),0];bx=bicho('raposa',pmb(pf,b_salto(.26,tt),rampa(k,0,.45)),'atento' if k<.3 else eb('alegre',lin=.8),o,-6*(1-y),tt,.46+.54*y)[0]
    L.append(bx);z=rampa(u,0,ab);w=sm(k)**1.2;eye=mix(mix((-1.6,6.2,17.4),(.7,6.6,16.2),z),(.35,f0[1]+3.6,f0[2]+5.4),w);at=mix((.15,6.9,-1),(0,f0[1]+2.75,f0[2]),w);return tela(join(*L),eye,at,mix(44,54,w),'dia',t=t,ext=32,cen=(0,4,-6))
SC={'raposa':s_raposa,'mundo':s_mundo,'templo-novo':s_templo,'portao':s_portao,'bolsa':s_bolsa,'praca':s_praca,'ossos':s_ossos,'quarentena':s_quarentena,'fuga':s_fuga,'cuidaram':s_cuidaram,'espalharam':s_espalharam,'colo':s_colo,'desligar':s_desligar,'mapa':s_mapa,'janelas':s_janelas,'quem':usa('coragem',deixar='certo',descobrir='caindo',com=com_sono),'tres-dedos':s_tres}
EMO={'raposa':'surpreso triste','mundo':'curioso curioso feliz','templo-novo':'serio medo surpreso','portao':'confiante confiante feliz ironico','bolsa':'curioso serio sereno triste','praca':'feliz feliz feliz medo','ossos':'serio','quarentena':'serio serio curioso ironico','cuidaram':'medo','espalharam':'bravo','colo':'triste surpreso','desligar':'serio','mapa':'serio','quem':'sereno sereno confiante','tres-dedos':'curioso confiante ironico'}
def titulos(a,name,u,D,t):
    im=a
    if name=='raposa' and u<2.3: k=rampa(u,1.35,2.2);im=zoom(lambda q:queima(q,'2005',250,250,t,k),im.astype(np.float32),1+.10*max(0,1-u/.25)+.03*u,250)
    if name=='templo-novo':
        a0=em('templo-novo','naquele')-.05;b0=em('templo-novo','fundo')-.30
        if a0<u<b0:
            al=rampa(u,a0,a0+.18)*(1-rampa(u,b0-.35,b0-.05));im=im.astype(np.float32)
            for tx,cy,s in(('SETEMBRO',230,132),('DE 2005',352,104)): m=mascara(tx,cy,s);im=pinta(pinta(im,m[1],(10,6,3),.9*al),m[0],(255,206,116),al)
    if name=='mapa':
        a0=em('mapa','2007')-.02
        if a0<u: al=1-rampa(u,a0+1.35,a0+1.7);m=mascara('2007',230,190);im=zoom(lambda q:pinta(pinta(q,m[1],(10,6,3),.9*al),m[0],(255,206,116),al),im.astype(np.float32),1+.25*max(0,1-(u-a0)/.14),230) if al>.01 else im
    if name=='tres-dedos':
        e=em_(name);fe=1-rampa(u,D-.95,D-.7)
        for w,p,cy,c in(('FUGIA','fugia',118,(150,190,226)),('CURAVA','curava',228,(255,210,120)),('ESPALHAVA','espalhava',338,(255,74,44))):
            x=u-e(p)+.04
            if x>0 and fe>.01: m=mascara(w,cy,118);al=fe*rampa(x,0,.1);im=zoom(lambda q:pinta(pinta(q,m[1],(10,5,3),.9*al),m[0],c,al),np.asarray(im,np.float32),1+.25*max(0,1-x/.13),cy)
    return np.clip(im,0,255).astype(np.uint8)
CORTE=.35
EV={
 'raposa':lambda d:[('whoosh',0,.55),('3d/raposinha',.42,.42),('impact',1.38,.62),('3d/onda',1.36,.55),('3d/chuva_ossos',1.78,.36),('3d/duvida',2.92,.55),('3d/vento',3.0,.22,3.2),('3d/coracao',em('raposa','meu')-.05,.5)],
 'mundo':lambda d:[('3d/sobe',.05,.25),('whoosh',em('mundo','milhões')-.35,.4),('3d/feira',em('mundo','mundo',1)-.2,.42,5.),('3d/raposinha',em('mundo','amizades')+.45,.38)],
 'templo-novo':lambda d:[('3d/porta',.55,.42),('3d/ruir',.6,.34,2.6),('3d/vento',2.6,.25,3.),('3d/olho',em('templo-novo','chefe')-.15,.55),('3d/rosnado',em('templo-novo','maldição')-.3,.34),('3d/contagio',em('templo-novo','pegava')-.05,.6),('3d/contagio',em('templo-novo','adoeceu')-.05,.75)],
 'portao':lambda d:[('3d/apaga',em('portao','saiu')+.45,.5),('3d/cura',em('portao','acabou')-.05,.30),('3d/duvida',em('portao','plano')+.05,.36)],
 'bolsa':lambda d:[('blade',.15,.42),('3d/rosnado',.35,.42,1.1),('3d/duvida',em('bolsa','bichinhos')-.05,.5),('whoosh',em('bolsa','guardou')-.35,.38),('3d/porta',em('bolsa','meu')+.25,.22,.5),('3d/toc',em('bolsa','meu')+.30,.6),('3d/coracao',em('bolsa','guardado'),.75),('3d/coracao',em('bolsa','doente')-.02,.95),('3d/contagio',em('bolsa','doente')-.05,.4)],
 'praca':lambda d:[('3d/feira',0,.55,6.),('blade',em('praca','espada')-.12,.45),('3d/raposinha',em('praca','amigo')-.1,.5),('3d/contagio',em('praca','segundos')-.25,.6),('3d/contagio',em('praca','todo')-.15,.7),('3d/onda',em('praca','todo')+.1,.45),('3d/chuva_ossos',em('praca','começou')-.05,.55)],
 'ossos':lambda d:[('3d/coracao',.35,.5),('3d/coracao',em('ossos','aguentavam')+.25,.55),('3d/ossos',.62,.35),('3d/ossos',em('ossos','caíam')+.28,.75),('3d/monta',em('ossos','levantavam')-.42,.62),('3d/ossos',em('ossos','caíam',1)+.28,.80),('3d/chuva_ossos',em('ossos','horas')-.2,.42),('3d/vento',em('ossos','questão')-.2,.30,3.8),('3d/chuva_ossos',em('ossos','tapete')-.5,.30)],
 'quarentena':lambda d:[('whoosh',.25,.5),('impact',em('quarentena','quarentena')-.42,.85),('3d/corrente',em('quarentena','quarentena')-.35,.18,.8),('3d/duvida',em('quarentena','não')+.2,.25),('3d/toc',em('quarentena','estranha')-.7,.4),('3d/toc',em('quarentena','estranha')-.2,.4),('3d/toc',em('quarentena','porque'),.4)],
 'fuga':lambda d:[('3d/corrida',0,.80,2.6),('3d/turba',0,.26,2.5),('3d/sai_do_jogo',em('fuga','saiu')-.1,.62),('3d/sai_do_jogo',em('fuga','voltou')-.45,.30),('3d/toc',em('fuga','só')+.0,.35)],
 'cuidaram':lambda d:[('3d/corrida',0,.70,2.4),('3d/turba',0,.20,2.3),('3d/cura',em('cuidaram','salvar')-.05,.60),('3d/monta',em('cuidaram','salvar')-.35,.45),('impact',em('cuidaram','não')-.05,.45)],
 'espalharam':lambda d:[('3d/rosnado',.1,.18,1.2),('3d/contagio',em('espalharam','propósito')-.12,.85),('3d/feira',em('espalharam','saiu')-.1,.30,2.4),('3d/onda',em('espalharam','só')-.2,.35),('3d/ossos',em('espalharam','ver')+.05,.5),('3d/ossos',em('espalharam','outros')+.1,.55),('3d/ossos',em('espalharam','caírem')+.12,.65)],
 'colo':lambda d:[('3d/vento',0,.42,6.),('3d/duvida',em('colo','entender'),.28),('3d/contagio',em('colo','aquilo')-.35,.35),('3d/coracao',em('colo','era')-.05,.95),('3d/coracao',em('colo','era')+.85,.6)],
 'desligar':lambda d:[('whoosh',.0,.55),('3d/desliga',em('desligar','desligar')+.10,1.0),('3d/liga',em('desligar','ligar')-.05,.80),('3d/cura',em('desligar','sumiu')-.1,.32),('3d/monta',em('desligar','ossos')-.1,.50),('3d/monta',em('desligar','ossos')+.25,.35),('3d/feira',em('desligar','ossos')+.2,.36,1.4),('parchment',em('desligar','cientistas')+.2,.45)],
 'mapa':lambda d:[('parchment',.1,.35)]+[('3d/toc',em('mapa','gente')-.2+.13*i,.45-.05*i) for i in range(5)]+[('whoosh',em('mapa','escolhendo')-.1,.40),('3d/sobe',em('mapa','escolhendo')-.05,.25),('parchment',em('mapa','2007')-.6,.8),('impact',em('mapa','2007')-.03,.5),('3d/raposinha',em('mapa','respeitadas')-.35,.30)],
 'janelas':lambda d:[('3d/vento',0,.30,5.)]+[('3d/toc',em('janelas',w)-.42,.55) for w in('fugiram','espiaram','cuidaram','espalharam')]+[('3d/porta',em('janelas','espalharam')+.35,.20,.8)],
 'quem':lambda d:[('3d/sobe',.05,.18),('3d/apaga',em('quem','certo')+.35,.45),('3d/vento',em('quem','ele')-.2,.24,2.6),('3d/coroa',em('quem','caindo')+.2,.16)],
 'tres-dedos':lambda d:[('3d/feira',0,.34,6.)]+[('impact',em('tres-dedos',w)-.04,v) for w,v in(('fugia',.35),('curava',.42),('espalhava',.55))]+[('3d/duvida',d-1.05,.35),('riser',d-1.2,.40),('whoosh',d-.55,.55),('3d/raposinha',d-.58,.5)]}
def curvas(S,tot):
    """a trilha para quando a cidade cai, quando o mundo desliga e na praca vazia; a fogueira so existe na cena da fogueira"""
    a=lambda c,*k:S[c][0]+em(c,*k);f=lambda c:S[c][0];z=lambda c:sum(S[c]);tr=[(0,.40),(1.30,.46),(1.42,.03),(4.6,.03),(5.6,.30),(f('mundo')+.4,.52)]
    def cala(x,y,v=.5,b=.04,q=.5): tr.extend([(x-q,v),(x,b),(y,b),(y+.7,v)])
    cala(a('bolsa','doente')-.1,z('bolsa')-.1,.48);tr+=[(a('praca','todo')-.3,.50),(a('praca','começou')+.3,.30)];cala(f('colo')+.1,a('colo','era')+.9,.48,.10,.35);cala(a('desligar','desligar')+.10,a('desligar','ligar')-.05,.50,.0,.03)
    cala(f('janelas')+.1,a('janelas','fugiram')-.5,.50,.14);tr+=[(f('quem'),.44),(a('quem','ele'),.44),(z('quem'),.50),(tot-1.,.52),(tot-.05,.40)]
    fo=[(0,.0),(f('mapa')-.1,.0),(f('mapa')+.4,.10),(z('mapa')-.2,.10),(f('janelas'),.0),(f('quem')-.05,.0),(f('quem')+.3,.75),(a('quem','certo')+.3,.75),(a('quem','ele'),.12),(z('quem'),.05),(z('quem')+.2,.0),(tot,.0)]
    return sorted(tr,key=lambda p:p[0]),fo,[],.03
MOMENTO={
 'raposa':dict(meu='ela olha para trás, para ele, e o rosto dele fica triste'),
 'mundo':dict(milhões='a mesa mostra o globo e a câmera chega perto',vivendo='as luzinhas acendem no globo',mundo_1='corte: gente na praça',tempo='corte: outro grupo, danças',cidades='corte: a feira'),
 'templo-novo':dict(fundo='corte: dentro do templo, os olhos do chefe acendem'),
 'portao':dict(saiu='ele passa pela porta do templo',acabou='o vermelho some',pelo='ele olha para a câmera'),
 'bolsa':dict(bichinhos='corte: a raposinha com medo',muita='corte: três jogadores guardam os bichos nas bolsas',eu='corte: ele abre a bolsa',meu='ela pula para dentro',guardado='a bolsa pulsa em vermelho'),
 'praca':dict(gente='corte: grupo conversando',vendendo='corte: vendedor ergue a espada',chamei='corte: ele abre a bolsa e ela salta',passear='ele faz carinho e fica vermelho',segundos='corte: o vermelho pula de um para outro',todo='começam a cair'),
 'ossos':dict(novatos='corte: os novatos',caíam='caem em ossos',levantavam='os ossos viram gente de novo',caíam_1='caem de novo',questão='corte: a cidade vista de cima enche de ossos',tapete='tudo branco'),
 'quarentena':dict(quarentena='a mão gigante finca a placa e as cordas esticam',não='começam a passar por baixo',estranha='corte: ele conta nos dedos',porque='terceiro dedo',ninguém='ele desiste e abre os braços'),
 'fuga':dict(teve_1='corte: um deles para e ofega',saiu='ele vira pontinhos de luz',voltou='corte: volta atrás do muro',espiar='só os olhos por cima do muro'),
 'cuidaram':dict(salvar='corte: a curandeira ergue alguém dos ossos',teve_1='corte: o velho no portão',não='a câmera chega perto e ele grita com a voz da narração'),
 'espalharam':dict(propósito='corte: encosta no doente e fica vermelho',saiu='corte: anda de braços abertos',só='ele ri'),
 'colo':dict(aquilo='ele vê o vermelho nos dedos',era='ela lambe a mão dele'),
 'desligar':dict(desligar='a tela apaga',ligar='a tela acende com a cidade limpa',novo='corte para dentro da praça',sumiu='o vermelho some',ossos='os ossos viram gente',dois='corte: duas silhuetas anotam diante da tela',esqueceram='as duas se olham'),
 'mapa':dict(gente='as casinhas viram pessoas',escolhendo='quatro trilhas de luz',**{'2007':'o mapa dobra e vira a revista'}),
 'janelas':dict(fugiram='primeira janela: alguém sai com a mala',espiaram='segunda: olhos na cortina',cuidaram='terceira: alguém cuida de uma senhora',espalharam='quarta: a janela vazia'),
 'tres-dedos':dict(fugia='um dedo',curava='dois dedos',espalhava='três dedos',seja='a mão desce',embaixo='ele aponta para baixo')}
DESC={'raposa':'A raposinha pula na câmera, pousa, uma onda vermelha sai das patas e a praça inteira cai em ossos. O Donecker aparece atrás, em choque.','mundo':'Globo de mesa com luzinhas e cortes rápidos de gente vivendo na cidade.','templo-novo':'A porta de um templo na selva se abre; no fundo, os olhos do chefe. A maldição passa de um para outro.','portao':'Ele sai doente do templo e o vermelho some na porta.','bolsa':'Na luta, todos guardam os bichinhos nas bolsas. Ele guarda a raposinha, e a bolsa pulsa em vermelho.','praca':'A feira cheia. Ele solta a raposinha para passear e a praga se espalha.','ossos':'Os fortes aguentam, os novatos caem, levantam e caem de novo. De cima, a cidade vira um tapete de ossos.','quarentena':'Uma mão gigante do céu põe placa e cordas, e todo mundo passa por baixo. Ele conta nos dedos e desiste.','fuga':'Gente correndo para longe da cidade. Um some em pontinhos de luz e volta só para espiar por cima do muro.','cuidaram':'Uma curandeira corre contra a multidão e ergue alguém dos ossos. No portão, um velho manda não entrar.','espalharam':'Um sorriso no escuro: ele encosta no doente de propósito e sai de braços abertos derrubando os outros.','colo':'Sozinho na praça vazia, com a raposinha no colo, ele entende de onde veio a praga.','desligar':'O mundo dentro de uma tela que desliga e liga de novo, limpo. Dois cientistas anotam.','mapa':'Pecinhas viram gente num mapa, seguem quatro caminhos, e o mapa vira a capa de uma revista.','janelas':'Rua de hoje, vazia, à noite. Quatro janelas: quem fugiu, quem espiou, quem cuidou e uma vazia.','tres-dedos':'Ele levanta três dedos, um por escolha, com a raposinha no ombro. Ela pula na câmera e emenda no começo.'}
