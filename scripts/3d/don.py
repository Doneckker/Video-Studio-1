import numpy as np,math
from eng import srgb
import cabelo
rng=np.random.default_rng(4)
P=dict(skin='#ffbd7e',hair='#38231f',hairh='#6b3a2a',straw='#f0ab35',straw2='#d98d22',band='#c51a22',red='#c3151c',red2='#8d0c14',arm='#54393b',arm2='#6d4a47',brz='#b87f45',dark='#2c1f24',belt='#8b4526',steel='#7d6c70',steel2='#a5969a',gold='#f6b420',gold2='#c9780f',white='#f6eee6',iris='#6b2b17',blk='#150c0e',scar='#b5251f',wood='#5b3424',mouth='#4a1210',buck='#b9a9a4')
P={k:srgb(v) for k,v in P.items()}
def col(c,j=.05):
    c=P[c] if isinstance(c,str) else c;return c*(1+rng.uniform(-j,j))
class M:
    def __init__(s): s.t=[];s.c=[];s.j=[];s.e=[]
    def tri(s,a,b,c,co,j,e=0): s.t.append([a,b,c]);s.c.append(co);s.j.append(j);s.e.append(e)
    def quad(s,a,b,c,d,co,j,e=0,v=.05):
        k=col(co,v);s.tri(a,b,c,k,j,e);s.tri(a,c,d,k*(1+rng.uniform(-v,v)*.6),j,e)
def rot(ax,d):
    a=math.radians(d);c,s=math.cos(a),math.sin(a)
    return np.array({'x':[[1,0,0],[0,c,-s],[0,s,c]],'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[ax])
def eul(x=0,y=0,z=0): return rot('y',y)@rot('z',z)@rot('x',x)
I=np.eye(3)
def lathe(m,prof,j,c,o=(0,0,0),R=I,seg=8,sx=1,sz=1,cap=(1,1),ph=.5,cols=None):
    o=np.array(o,float);rings=[]
    for y,r in prof:
        rings.append([o+R@np.array([r*sx*math.sin(2*math.pi*(i+ph)/seg),y,r*sz*math.cos(2*math.pi*(i+ph)/seg)]) for i in range(seg)])
    for k in range(len(prof)-1):
        cc=cols[k] if cols else c
        for i in range(seg):
            q=(i+1)%seg;m.quad(rings[k][i],rings[k][q],rings[k+1][q],rings[k+1][i],cc,j)
    for e,k in((0,0),(1,-1)):
        if cap[e] and prof[k][1]>1e-3:
            ce=o+R@np.array([0,prof[k][0],0])
            for i in range(seg): m.tri(ce,rings[k][i],rings[k][(i+1)%seg],col((cols[k] if cols else c)),j)
def box(m,o,sz,j,c,R=I,tap=(1,1),shift=(0,0)):
    o=np.array(o,float);x,y,z=np.array(sz)/2.
    p=[o+R@np.array([a*x*(tap[0] if b>0 else 1)+(shift[0] if b>0 else 0),b*y,d*z*(tap[1] if b>0 else 1)+(shift[1] if b>0 else 0)]) for b in(-1,1) for a,d in((-1,-1),(1,-1),(1,1),(-1,1))]
    for f in((0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)): m.quad(*[p[i] for i in f],c,j)
def spike(m,b,t,w,j,c,n=4,flat=.6):
    b,t=np.array(b,float),np.array(t,float);d=t-b;d/=np.linalg.norm(d);a=np.cross(d,[0,1,0.3]);a/=np.linalg.norm(a);k=np.cross(d,a)
    rg=[b+w*(a*math.cos(2*math.pi*i/n)+k*flat*math.sin(2*math.pi*i/n)) for i in range(n)]
    for i in range(n): m.tri(rg[i],rg[(i+1)%n],t,col(c,.16),j)
HC=np.array([0,8.0,.05]);HR=np.array([1.24,1.18,1.12])
def fz(x,y): return HC[2]+HR[2]*np.sqrt(np.maximum(.02,1-abs((x-HC[0])/HR[0])**2.3-abs((y-HC[1])/HR[1])**2.3))   # frente do rosto em (x,y); aceita listas de pontos
def colado(p,eps): p=np.asarray(p,float);return np.stack([p[...,0],p[...,1],fz(p[...,0],p[...,1])+eps],-1)   # pontos (x,y) encostados no rosto
def decal(m,pts,c,eps,j='head',e=0):
    """polygon on the face, subdivided so it hugs the head"""
    a=np.array(pts,float);n=len(a);ce=sum(a)/n;k=col(c,0);b=np.roll(a,-1,0);q=colado(np.stack([np.tile(ce,(n,1)),a,b,(a+b)/2,(a+ce)/2,(b+ce)/2],1),eps)   # por lado: centro, a, b, meio de ab, meio de a e de b ate o centro
    m.t+=list(q[:,[[0,4,5],[4,1,3],[4,3,5],[5,3,2]]].reshape(-1,3,3));m.c+=[k]*(4*n);m.j+=[j]*(4*n);m.e+=[e]*(4*n)
def ell(cx,cy,rx,ry,n=10,r=0):
    return [(cx+rx*math.cos(a)*math.cos(r)-ry*math.sin(a)*math.sin(r),cy+rx*math.cos(a)*math.sin(r)+ry*math.sin(a)*math.cos(r)) for a in np.linspace(0,2*math.pi,n,endpoint=False)]
_BOTA=[(.17,1.17,.36,1.18,.20),(.17,1.12,.50,1.08,.34),(.17,.95,.60,.90,.435),(.17,.72,.67,.70,.475),(.17,.55,.72,.585,.475),(.17,.20,.81,.49,.455),(.17,-.22,.90,.43,.445),(.17,-.56,.95,.41,.455),(.55,-.58,.97,.41,.46),(.93,-.54,.98,.40,.45)]   # cortes da ponta ao tornozelo: (y,z) embaixo, (y,z) em cima, meia largura
_SOLA=[(0,1.27),(.21,1.23),(.38,1.09),(.49,.86),(.525,.62),(.505,.36),(.475,.12),(.475,-.12),(.47,-.38),(.36,-.58),(.18,-.66),(0,-.68)]   # contorno da sola (x,z), do bico ao calcanhar
def bota_don(m,k,f):
    """a bota do Donecker: bico redondo, peito que sobe em curva ate o tornozelo, tira e punho de bronze, sola com salto. k: centro em x; f: junta; sola em y=0"""
    global rng
    v,rng=rng,np.random.default_rng(11);n=12
    def corte(q,g=0.):
        yb,zb,yt,zt,w=q;b,t=np.array([k,yb,zb]),np.array([k,yt,zt]);h=(t-b)/2;u=h/np.linalg.norm(h);r=[];f1,f2=(.5,.35) if zb>-.3 else (.8,.8)   # embaixo mais reto, para assentar na sola; calcanhar redondo
        for i in range(n):
            a=2*math.pi*(i+.5)/n;c,s=math.cos(a),math.sin(a);r.append((b+t)/2+(h+u*g)*math.copysign(abs(c)**(.8 if c>0 else f1),c)+np.array([(w+g)*math.copysign(abs(s)**(.8 if c>0 else f2),s),0,0]))
        return r
    def liga(a,b,c,vv=.05):
        for i in range(n): m.quad(a[i],a[(i+1)%n],b[(i+1)%n],b[i],c,f,v=vv)
    R=[corte(q) for q in _BOTA]
    for i in range(len(R)-1): liga(R[i],R[i+1],'arm2' if i<6 else 'arm')
    ce=sum(R[0])/n
    for i in range(n): m.tri(ce,R[0][(i+1)%n],R[0][i],col('arm2'),f)
    a,b=np.array(_BOTA[3]),np.array(_BOTA[4]);A_,B_=corte(a,.035),corte(b,.035);liga(R[3],A_,'brz');liga(A_,B_,'brz');liga(B_,R[4],'brz')   # tira
    lathe(m,[(.74,.485),(.79,.515),(.97,.525),(1.02,.44)],f,'brz',(k,0,-.06),seg=12,cap=(0,1))   # punho
    # sola: o meio sobe um pouco entre a frente e o salto
    P=_SOLA+[(-x,z) for x,z in _SOLA[-2:0:-1]];arco=lambda z:.085 if -.2<z<.2 else 0.
    lo=[np.array([k+x*.96,arco(z),z*.97]) for x,z in P];mi=[np.array([k+x,.10,z]) for x,z in P];hi=[np.array([k+x*.98,.20,z*.985]) for x,z in P];N=len(P)
    for i in range(N): q=(i+1)%N;m.quad(lo[i],lo[q],mi[q],mi[i],'blk',f);m.quad(mi[i],mi[q],hi[q],hi[i],'blk',f)
    for i in range(N//2): m.quad(lo[i],lo[i+1],lo[-i-1],lo[-i],'blk',f);m.quad(hi[i],hi[i+1],hi[-i-1],hi[-i],'blk',f)
    rng=v;rng.bit_generator.advance(84)   # os sorteios da bota antiga: o resto do boneco sai igual ao de antes
def donecker(face='neutro'):
    m=M()
    # ---------- head (superellipsoid)
    n,ns=9,16;g=[]
    sp=lambda v,p:math.copysign(abs(v)**p,v)
    for k in range(n+1):
        a=-math.pi/2+math.pi*k/n;row=[]
        for i in range(ns):
            b=2*math.pi*i/ns;row.append(HC+HR*np.array([sp(math.cos(a),.87)*sp(math.sin(b),.87),sp(math.sin(a),.87),sp(math.cos(a),.87)*sp(math.cos(b),.87)]))
        g.append(row)
    for k in range(n):
        for i in range(ns):
            q=(i+1)%ns;zc=(g[k][i][2]+g[k+1][q][2])/2;yc=(g[k][i][1]+g[k+1][q][1])/2;m.quad(g[k][i],g[k][q],g[k+1][q],g[k+1][i],'hair' if (zc<-.25 and yc>7.15) or (zc>.1 and yc<7.16) else 'skin','head',v=.012)
    lathe(m,[(6.3,.5),(7.2,.5)],'head','skin',seg=8)
    for s in(-1,1): lathe(m,[(-.09,.2),(0,.3),(.1,.2)],'head','skin',(s*1.27,7.85,0),rot('z',90)@rot('y',0),seg=7,sx=1.15)
    decal(m,[(-.05,7.66),(.08,7.66),(.05,7.74)],'scar',.04)
    # beard follows the jaw
    pr=[(-.97,7.46),(-.84,7.28),(-.62,7.12),(-.34,7.0),(0,6.97),(.34,7.0),(.62,7.12),(.84,7.28),(.97,7.46)]
    for i in range(8):
        a,b=pr[i],pr[i+1];cn=lambda p:(p[0]*.93,p[1]+.11+(0.07 if abs(p[0])<.2 else 0));mid=((a[0]+b[0])/2,(a[1]+b[1])/2-.05)
        decal(m,[a,mid,b,cn(b),cn(a)],'hair',.05)
    # scar on his left cheek
    def seg(a,b,w): 
        a,b=np.array(a),np.array(b);d=b-a;q=np.array([-d[1],d[0]])/np.linalg.norm(d)*w;decal(m,[a,(a+b)/2+q,b,(a+b)/2-q],'scar',.055)
    seg((.80,7.86),(.87,7.40),.045);seg((.67,7.68),(.97,7.77),.032);seg((.70,7.52),(.98,7.61),.032)
    # ---------- hair
    cabelo.donecker(m);rng.bit_generator.advance(399)   # os sorteios do cabelo antigo: o resto do boneco sai igual ao de antes
    # ---------- hat
    R=rot('x',-11);o=(0,8.72,-.02)
    lathe(m,[(-.22,2.12),(-.05,2.24),(.12,2.1),(.2,1.42),(.5,1.40),(.55,1.36),(.98,1.12),(1.3,.66),(1.42,0.01)],'hat','straw',o,R,seg=16,sz=.97,cap=(0,0),cols=['straw2','straw','straw','band','band','straw','straw','straw'])
    lathe(m,[(-.22,2.12),(.06,1.38),(.5,1.2)],'hat','straw2',o,R,seg=16,sz=.97,cap=(0,0))
    # ---------- torso
    lathe(m,[(4.55,.86),(5.0,.84),(5.7,1.0),(6.3,1.06),(6.65,.72)],'spine','dark',seg=10,sz=.72)
    lathe(m,[(5.1,.88),(5.7,1.05),(6.25,1.1)],'spine','arm',seg=10,sz=.74,cap=(0,0))
    lathe(m,[(4.72,.94),(5.02,.94)],'spine','belt',seg=10,sz=.76)
    box(m,(0,4.87,.76),(.52,.42,.1),'spine','buck');box(m,(0,4.87,.80),(.32,.23,.1),'spine','belt')
    a=np.array([-.75,5.95,.62]);b=np.array([.62,5.08,.70]);d=b-a;an=math.degrees(math.atan2(d[1],d[0]));box(m,(a+b)/2+[0,0,.09],(np.linalg.norm(d)+.2,.2,.08),'spine','belt',rot('z',an))
    # tassets
    for s in(-1,1):
        for y,w,h,o in((4.42,.86,.55,0),(3.95,.94,.58,.07)):
            Rr=rot('z',s*9)@rot('x',-7);c=np.array([s*(.62+o),y,.42+o])
            box(m,c,(w,h,.16),'hips','arm',Rr,(.93,1));box(m,c+Rr@np.array([0,-h/2+.05,.05]),(w+.04,.12,.16),'hips','brz',Rr)
            box(m,c+Rr@np.array([-s*(w/2-.05),0,.05]),(.1,h,.14),'hips','brz',Rr)
            Rs=rot('y',s*78)@rot('x',-10);c=np.array([s*(.98+o),y,-.12]);box(m,c,(.8,h,.14),'hips','arm',Rs,(.93,1));box(m,c+Rs@np.array([0,-h/2+.05,.04]),(.84,.12,.15),'hips','brz',Rs)
        box(m,(s*.45,4.15,-.55),(.8,.8,.14),'hips','arm',rot('x',9))
    lathe(m,[(4.2,.72),(4.65,.84)],'hips','dark',seg=10,sz=.74)
    # ---------- legs
    for s,n_ in((-1,'R'),(1,'L')):
        x=s*.56;k=s*.62
        lathe(m,[(2.55,.42),(3.0,.60),(3.7,.60),(4.4,.48)],'thigh'+n_,'dark',(x,0,0),seg=8)
        lathe(m,[(.85,.40),(1.1,.40),(2.35,.52),(2.62,.52)],'shin'+n_,'arm',(k,0,0),seg=8,cols=['brz','arm','brz'])
        # pointed knee
        for q in(-1,1): m.tri(np.array([k,3.05,.55]),np.array([k+q*.42,2.62,.42]),np.array([k,2.35,.62]),col('brz'),'shin'+n_);m.tri(np.array([k,2.93,.60]),np.array([k+q*.28,2.62,.52]),np.array([k,2.45,.67]),col('arm2'),'shin'+n_)
        f='foot'+n_
        bota_don(m,k,f)
    # ---------- arms
    for s,n_ in((-1,'R'),(1,'L')):
        Rz=rot('z',s*13);S=np.array([s*1.12,6.3,0]);at=lambda t:S+Rz@np.array([0,-t,0])
        lathe(m,[(-1.25,.31),(0,.36)],'arm'+n_,'dark',S,Rz,seg=8)
        for t,r,h in((.05,.60,.42),(.42,.54,.36),(.76,.46,.30)):
            lathe(m,[(-h,r*1.06),(-h+.1,r*1.06),(-h+.1,r),(0.02,r*.80),(.14 if t<.1 else .02,r*.35 if t<.1 else .3)],'arm'+n_,'arm',at(t),Rz,seg=9,cap=(1,1),cols=['brz','brz','arm','arm2'])
        fo='fore'+n_
        lathe(m,[(-1.05,.34),(-.94,.34),(-.94,.31),(-.2,.42),(-.2,.48),(0,.47)],fo,'arm',at(1.16),Rz,seg=9,cols=['brz','brz','arm','brz','brz'])
        hd='hand'+n_;c=at(2.46);box(m,c,(.50,.52,.56),hd,'dark',Rz,(.9,.9))
        for i in range(4): box(m,c+Rz@np.array([-s*.14,-.30,-.2+i*.135]),(.32,.17,.125),hd,'dark',Rz);box(m,c+Rz@np.array([-s*.30,-.22,-.2+i*.135]),(.12,.2,.12),hd,'skin',Rz)
        box(m,c+Rz@np.array([-s*.2,.02,.33]),(.17,.34,.16),hd,'skin',Rz@rot('x',15))
        box(m,c+Rz@np.array([s*.24,.02,0]),(.07,.38,.4),hd,'arm2',Rz)
    # ---------- scarf and sun
    lathe(m,[(6.3,1.36),(6.52,1.38),(6.78,1.12),(7.0,.86),(6.92,.62)],'spine','red',(0,0,.02),seg=12,sz=.82,cap=(0,0),cols=['red2','red','red','red'])
    lathe(m,[(6.72,.98),(6.95,1.02),(7.14,.82),(7.02,.6)],'spine','red',(0,0,.05),rot('z',4),seg=11,sz=.86,cap=(0,0))
    xs=np.linspace(-1.2,1.28,9);dep=[.12,.35,.3,.6,.68,1.05,.95,1.12,.55]
    pt=lambda x,y,b=0:np.array([x,y,1.02-.42*(abs(x)/1.3)**2+.10*(6.5-y)*0+b])
    for i in range(8):
        a,b=xs[i],xs[i+1];ya,yb=6.55-dep[i],6.55-dep[i+1];mx=(a+b)/2
        m.quad(pt(a,6.78,-.10),pt(b,6.78,-.10),pt(b,6.5,.09),pt(a,6.5,.09),'red','spine',v=.1);m.quad(pt(a,6.5,.09),pt(b,6.5,.09),pt(b,yb),pt(a,ya),'red','spine',v=.1);m.tri(pt(a,ya),pt(b,yb),pt(mx+.03,min(ya,yb)-.28),col('red',.12),'spine')
    sc_=np.array([.62,6.08,1.07]);Rs=rot('y',14)
    for i in range(8):
        a=math.pi*2*i/8;da=.17;rr=.56 if i%2==0 else .5;f=lambda r,q,z=.05:sc_+Rs@np.array([r*math.cos(q),r*math.sin(q),z]);t=f(rr,a,.06);c=f(.32,a,.12)
        m.tri(f(.27,a-da*1.7),t,c,col('gold'),'spine');m.tri(f(.27,a+da*1.7),t,c,col('gold2'),'spine')
    lathe(m,[(0,.30),(.12,.30),(.17,.22)],'spine','gold',sc_,Rs@rot('x',90),seg=12)
    for s in(-1,1): box(m,sc_+Rs@np.array([s*.1,.05,.18]),(.05,.09,.02),'spine','wood',Rs)
    box(m,sc_+Rs@np.array([0,-.1,.18]),(.14,.03,.02),'spine','wood',Rs)
    # ---------- sword on his back, hilt over the right shoulder
    Rw=rot('z',38);o=np.array([.06,5.12,-1.36]);f=lambda x,y,z:o+Rw@np.array([x,y,z])
    w,t=.46,.13;y0,y1,y2=-2.5,1.55,-3.25
    for s in(-1,1):
        for z in(-1,1):
            m.quad(f(0,y0,z*t),f(s*w*.55,y0,z*t),f(s*w*.55,y1,z*t),f(0,y1,z*t),'dark','sword');m.quad(f(s*w*.55,y0,z*t),f(s*w,y0,0),f(s*w,y1,0),f(s*w*.55,y1,z*t),'steel2' if s<0 else 'steel','sword')
            m.tri(f(0,y0,z*t),f(s*w*.55,y0,z*t),f(0,y2,0),col('steel'),'sword');m.tri(f(s*w*.55,y0,z*t),f(s*w,y0,0),f(0,y2,0),col('steel2'),'sword')
    box(m,f(0,1.72,0),(1.35,.44,.42),'sword','arm2',Rw)
    for x in(-.42,0,.42):
        for z in(-1,1): lathe(m,[(0,.13),(.08,.07)],'sword','buck',f(x,1.72,z*.2),Rw@rot('x',90*z),seg=6)
    lathe(m,[(1.94,.14),(3.85,.125)],'sword','wood',o,Rw,seg=7);lathe(m,[(3.85,.21),(4.17,.21)],'sword','steel2',o,Rw,seg=8)
    for q in range(8): lathe(m,[(2.05+q*.23,.165),(2.13+q*.23,.165)],'sword','belt',o,Rw,seg=7)
    for n_ in 'RL': box(m,(0,0,0),(1,1,1),'hand'+n_,'dark')   # base do polegar: a posicao vem de mao()
    T=np.array(m.t);C=np.array(m.c);E=np.array(m.e,float);jj=np.array(m.j);k=np.isin(jj,['head','hat']);pv=np.array([0,6.95,0]);T[k]=(T[k]-pv)*1.14+pv
    return T,C,np.array(m.j),E
J={'root':(None,(0,0,0)),'hips':('root',(0,4.6,0)),'spine':('hips',(0,4.7,0)),'head':('spine',(0,6.95,0)),'hat':('head',(0,8.7,0)),'sword':('spine',(0,5.12,0)),
 'armL':('spine',(1.12,6.3,0)),'armR':('spine',(-1.12,6.3,0)),'foreL':('armL',(1.38,5.17,0)),'foreR':('armR',(-1.38,5.17,0)),'handL':('foreL',(1.62,4.1,0)),'handR':('foreR',(-1.62,4.1,0)),
 'thighL':('hips',(.56,4.3,0)),'thighR':('hips',(-.56,4.3,0)),'shinL':('thighL',(.6,2.7,0)),'shinR':('thighR',(-.6,2.7,0)),'footL':('shinL',(.62,.9,0)),'footR':('shinR',(-.62,.9,0))}
def mats(pose,move=(0,0,0),yaw=0):
    W={}
    for k,(p,pv) in J.items():
        R=eul(*pose.get(k,(0,0,0)));pv=np.array(pv,float);t=pv-R@pv
        if k=='hips': t=t+np.array([0,pose.get('bob',0),0])
        if p is None: R=rot('y',yaw)@R;W[k]=(R,np.array(move,float))
        else: A,b=W[p];W[k]=(A@R,A@t+b)
    return W
RW=rot('z',38);OW=np.array([.06,5.12,-1.36])
def align(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);v=np.cross(a,b);c=a@b
    if c<-.9999: return -np.eye(3)
    K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K+K@K/(1+c)
def grip(W,hilt,blade,roll=0):
    '''sword in both hands: hilt = upper hand, blade = direction, both in chest space'''
    Rs,bs=W['spine'];d=np.array(blade,float);d/=np.linalg.norm(d)
    Rn=align(np.array([0,-1.,0]),d)@rot('y',roll);Rn=Rs@Rn;h=Rs@np.array(hilt,float)+bs;on=h-Rn@np.array([0,2.32,0])
    Q=Rn@RW.T;W['sword']=(Q,on-Q@OW)
    for s,n,y in((-1,'R',2.32),(1,'L',3.30)): reach(W,n,on+Rn@np.array([0,y,0]))
def reach(W,n,T):
    s=1 if n=='L' else -1;Rs,bs=W['spine'];S0=np.array([s*1.12,6.3,0]);d0=rot('z',s*13)@np.array([0,-1.,0]);S=Rs@S0+bs
    a,b=1.16,1.30;v=T-S;L=min(np.linalg.norm(v),a+b-.02);v/=np.linalg.norm(v);x=(a*a-b*b+L*L)/(2*L);hh=math.sqrt(max(0,a*a-x*x))
    p=Rs@np.array([s*1.,-.8,-.3]);p-=v*(p@v);p/=np.linalg.norm(p);E=S+v*x+p*hh;T=S+v*L
    R1=align(Rs@d0,E-S)@Rs;W['arm'+n]=(R1,S-R1@S0);R2=align(R1@d0,T-E)@R1;pe=S0+d0*a
    W['fore'+n]=W['hand'+n]=(R2,E-R2@pe)
# ---------- maos: dedos com juntas. Punho fechado = o desenho original da folha modelo.png
# pose: [indicador 1a e 2a junta, medio, anelar, mindinho (graus: 0 esticado, 90 dobrado)], leque dos dedos (graus) e polegar (meio, ponta)
# polegar: x = para o lado da palma, y = para o pulso, z = para fora
_PL=dict(fechado=((.20,.184,.374),(.20,-.144,.286)),aberto=((.07,.02,.44),(.05,-.17,.70)),solto=((.13,.03,.41),(.20,-.25,.43)),pinca=((.24,.02,.42),(.45,-.28,.25)),segura=((.24,.05,.44),(.43,-.16,.38)),dentro=((.24,.06,.36),(.36,-.16,.06)))
_mp=lambda d,l,p:np.array([*d,l,*sum(_PL[p],())],float)
MAOS={'punho':_mp((90,)*8,0,'fechado'),'aberta':_mp((4,6,2,5,3,6,6,8),9,'aberto'),'reta':_mp((0,)*8,0,'solto'),'solta':_mp((30,36,40,42,48,46,54,50),2,'solto'),'apontar':_mp((2,4)+(90,)*6,0,'fechado'),
 'segurar':_mp((58,62,62,62,66,62,70,62),0,'segura'),'pinca':_mp((65,60,46,40,34,34,24,30),4,'pinca'),'garra':_mp((-12,62,-14,64,-12,62,-8,58),13,'aberto'),
 'um':_mp((2,4)+(90,)*6,0,'dentro'),'dois':_mp((2,4,2,4)+(90,)*4,7,'dentro'),'tres':_mp((2,4,2,4,2,4,90,90),8,'dentro'),'bater':_mp((78,92,80,92,84,92,88,92),0,'fechado')}
_IB=[(p,q) for f in((0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)) for p in((f[0],f[1],f[2]),(f[0],f[2],f[3])) for q in p];_IB=np.array([q for _,q in _IB]).reshape(12,3)
_CB=np.array([(a,b,d) for b in(-1,1) for a,d in((-1,-1),(1,-1),(1,1),(-1,1))],float)/2
def _cx(o,sz,R=I,tap=(1,1)): p=_CB*np.array(sz);k=_CB[:,1]>0;p[k]*=[tap[0],1,tap[1]];return (p@np.asarray(R).T+np.array(o))[_IB]
def dedos(p,t=0,vivo=0,fase=0):
    """pose de mao pelo nome, ou (pose, pose, mistura); vivo = quanto os dedos se mexem sozinhos"""
    if isinstance(p,str): p=MAOS[p]
    elif isinstance(p,tuple): p=dedos(p[0])*(1-p[2])+dedos(p[1])*p[2]
    p=np.array(p,float)
    if vivo: q=np.arange(8)//2;p[:8]+=vivo*(6*np.sin(t*1.5+q*.75+fase)+3*np.sin(t*2.7+q*1.3+fase*2));p[12]+=.02*vivo*math.sin(t*1.7+fase)
    return p
def mao(s,p):
    """malha da mao em repouso (144 triangulos, na ordem do boneco), e a ponta e a direcao de cada dedo. s: 1 esquerda, -1 direita"""
    Rz=rot('z',s*13);c=np.array([s*1.12,6.3,0])+Rz@np.array([0,-2.46,0]);ab=1-min(1,max(0,p[:8].mean()/90));L=[_cx((0,0,0),(.50-.17*ab,.52,.56+.03*ab),I,(.9,.9))];tips=[]
    for i in range(4):   # do mindinho ao indicador
        a,b=p[(3-i)*2],p[(3-i)*2+1];z=-.2+i*.135;R=rot('x',(i-1.5)*-p[8]*(1-min(1,max(0,a)/90)))@rot('z',-s*a);R2=R@rot('z',-s*b);k=np.array([s*.02,-.30,z]);g=.06*(1-min(1,max(0,a)/90));l2=.2+.10*(1-min(1,max(0,b)/90))
        L.append(_cx(k+R@np.array([0,(g-.32)/2,0]),(.17,.32+g,.125),R));j=k+R@np.array([0,-.32,0]);L.append(_cx(j+R2@np.array([0,.02-l2/2,0]),(.12,l2,.12),R2));tips.append((j+R2@np.array([0,.02-l2,0]),R2@np.array([0,-1.,0])))
    B=np.array([-s*.08,.14,.20]);mi=p[9:12]*[-s,1,1];pt=p[12:15]*[-s,1,1];d=pt-mi;n=np.linalg.norm(d);L.append(_cx((mi+pt)/2,(.17,n,.16),align(np.array([0,-1.,0]),d)));tips.append((pt,d/n))
    L.append(_cx((s*(.24-.085*ab),.02,0),(.07,.38,.4)));d=mi-B;n=np.linalg.norm(d);L.append(_cx((B+mi)/2,(.17,n+.08,.19),align(np.array([0,-1.,0]),d)))
    return np.concatenate(L)@Rz.T+c,[(c+Rz@a,Rz@b) for a,b in tips]
def base_mao(s): Rz=rot('z',s*13);return np.stack([Rz@np.array([0,-1.,0]),Rz@np.array([-s,0,0.]),np.array([0,0,1.])],1)   # colunas: dedos, palma, polegar
def vira(W,n,dedo,palma,k=1.,mundo=False):
    """gira o pulso: para onde apontam os dedos e a palma, no espaco do personagem (x = esquerda dele, z = frente). k mistura com a pose natural"""
    s=1 if n=='L' else -1;Q=I if mundo else W['root'][0];f=np.array(dedo,float);f/=np.linalg.norm(f);p=np.array(palma,float);p-=f*(p@f);p/=np.linalg.norm(p);th=np.cross(p,f)*s;R=Q@np.stack([f,p,th],1)@base_mao(s).T;R0=W['hand'+n][0]
    if k<1: u,_,v=np.linalg.svd(R0*(1-k)+R*k);R=u@np.diag([1,1,np.linalg.det(u@v)])@v
    pv=np.array(J['hand'+n][1],float);W['hand'+n]=(R,R0@pv+W['hand'+n][1]-R@pv)
def empunha(W,n,eixo):
    """fecha a mao em volta de um cabo com a direcao eixo (o polegar aponta para ela)"""
    s=1 if n=='L' else -1;Q=W['root'][0];a=np.array(eixo,float);a/=np.linalg.norm(a);f=Q.T@W['fore'+n][0]@base_mao(s)[:,0];f=f-a*(f@a);f/=np.linalg.norm(f);vira(W,n,f,np.cross(f,a)*s)
def palma(W,n,p=0.,f=0.,th=0.):
    """ponto junto da mao: p para fora da palma, f na direcao dos dedos, th para o polegar; e a rotacao da mao (colunas: dedos, palma, polegar)"""
    s=1 if n=='L' else -1;R,b=W['hand'+n];B=R@base_mao(s);Rz=rot('z',s*13);c=np.array([s*1.12,6.3,0])+Rz@np.array([0,-2.46,0]);return R@c+b+B@np.array([f,p,th],float),B
def maos_de(maos,t,sword=None,vivo=.55):
    """poses das duas maos. None = soltas, com vida propria, e abrindo nos gestos da fala; na espada, punho"""
    r={}
    for n,i in(('L',0),('R',1)):
        q=maos.get(n) if isinstance(maos,dict) else maos
        r[n]=dedos(q,t,vivo*.35,i*2.1) if q is not None else MAOS['punho'] if sword else dedos(('solta','aberta',min(1,VOZ['maos'][i]*.95)),t,vivo,i*2.1)
    return r
JAG=np.random.default_rng(9).uniform(0,1,64)
def cape(W,t=0,wind=.25,back=0):
    """cloth sheet attached to the shoulders, waves with time"""
    A,b=W['spine'];Ar,br=W['root'];nx,ny=14,9;g=np.zeros((ny+1,nx+1,3))
    for k in range(ny+1):
        v=k/ny
        for i in range(nx+1):
            u=i/nx*2-1;wd=1.12+1.05*v**1.1;x=u*wd
            top=np.array([u*1.12,6.62-.12*abs(u),-.62+.55*abs(u)**2.5]);tt=A@top+b
            fold=.17*math.sin(u*9+1)*v+wind*v*math.sin(t*3.1-v*3.4+u*1.7)
            z=-.62+.55*abs(u)**2.5*(1-.55*v)-1.0*v**1.2-back*v**1.3+fold;y=6.62-5.35*v
            if k==ny: y+=(-.35 if i%2 else .42)*(.6+JAG[i])
            bod=Ar@np.array([x+.10*wind*4*math.sin(t*2+v*3)*v,y,z])+br
            g[k,i]=tt*(1-min(1,v*1.8))+bod*min(1,v*1.8)
    T=[];C=[];rr=np.random.default_rng(3)
    for k in range(ny):
        for i in range(nx):
            c=P['red']*(1+rr.uniform(-.13,.10))*(1-.25*(i%2))
            T+= [[g[k,i],g[k,i+1],g[k+1,i+1]],[g[k,i],g[k+1,i+1],g[k+1,i]]];C+=[c,c*.92]
    return np.array(T),np.array(C),np.zeros(len(T))
# ---------- rosto animado
# alt/ang: sobrancelha (esq,dir do personagem) | pal: palpebra 0 aberta 1 fechada | inc: inclinacao | baixo: palpebra de baixo
# olho: tamanho | iris | ox,oy: olhar | sorr: cantos da boca | larg | ab: abertura minima | tor: boca torta
BASE=dict(altL=0,altR=0,angL=0,angR=0,pal=.20,inc=.10,baixo=0,olho=1,iris=1,ox=0,oy=0,sorr=.1,larg=1,ab=0,tor=0)
EX={'neutro':dict(angL=.12,angR=.12,inc=.12),
 'confiante':dict(angL=.34,angR=.30,altR=.03,pal=.24,inc=.24,sorr=.6,tor=.35),
 'determinado':dict(angL=.46,angR=.46,altL=-.05,altR=-.05,pal=.30,inc=.32,baixo=.10,sorr=-.12,larg=.85),
 'bravo':dict(angL=.58,angR=.58,altL=-.08,altR=-.08,pal=.30,inc=.42,baixo=.16,iris=.9,sorr=-.7,larg=1.05),
 'serio':dict(angL=.20,angR=.20,altL=-.05,altR=-.05,pal=.32,inc=.14,sorr=-.18,larg=.85),
 'triste':dict(angL=-.46,angR=-.46,altL=.05,altR=.05,pal=.34,inc=-.26,oy=-.05,sorr=-.8,larg=.8),
 'medo':dict(angL=-.44,angR=-.44,altL=.13,altR=.13,pal=0,inc=0,olho=1.14,iris=.70,sorr=-.6,larg=.95,ab=.16),
 'surpreso':dict(angL=-.06,angR=-.06,altL=.22,altR=.22,pal=0,inc=0,olho=1.16,iris=.80,sorr=0,larg=.62,ab=.34),
 'curioso':dict(angL=-.10,angR=.24,altL=.20,altR=-.03,pal=.12,inc=.04,ox=.05,oy=.03,sorr=.2,tor=.3),
 'feliz':dict(angL=-.10,angR=-.10,altL=.12,altR=.12,pal=.10,inc=0,baixo=.30,sorr=1,larg=1.18),
 'ironico':dict(angL=-.02,angR=.34,altL=.16,altR=-.05,pal=.36,inc=.04,ox=-.06,sorr=.5,tor=.9),
 'sereno':dict(angL=-.16,angR=-.16,altL=.05,altR=.05,pal=.34,inc=-.06,baixo=.10,sorr=.5),
 'vazio':dict(angL=-.14,angR=-.14,pal=.50,inc=-.10,iris=.60,oy=-.06,sorr=-.3,larg=.72),
 'dormindo':dict(angL=-.10,angR=-.10,pal=1,inc=-.05,sorr=0,larg=.75),
 'dor':dict(angL=.50,angR=.50,altL=-.10,altR=-.10,pal=1,inc=.30,baixo=.2,sorr=-.8,larg=1.05,ab=.30)}
def expr(n,**k): d=dict(BASE);d.update(EX[n]);d.update(k);return d
def mixe(a,b,k): return {q:a[q]*(1-k)+b[q]*k for q in a}
def strip(m,top,bot,c,eps):
    k=col(c,0) if isinstance(c,str) else c;t,b=colado(top,eps),colado(bot,eps);n=2*len(t)-2
    m.t+=list(np.stack([t[:-1],t[1:],b[1:],t[:-1],b[1:],b[:-1]],1).reshape(-1,3,3));m.c+=[k]*n;m.j+=['head']*n;m.e+=[0]*n
def _olho(m,e,s,S,iris,branco='white',preto='blk',up=0):
    """um olho completo (globo, iris, brilho e palpebras) no lado s; up afasta do rosto"""
    x=s*.47;y=8.02;z=e['olho'];rx,ry=.27*z,.33*z;ab_=e['pal']<.86
    if ab_: decal(m,ell(x,y,rx+.035,ry+.035,12),preto,.03+up);decal(m,ell(x,y-.01,rx,ry,12),branco,.045+up)
    ir=.165*e['iris'],.23*e['iris'];dx=.045-s*.03+e['ox']*1.3;dy=-.02+e['oy']*1.3
    if ab_: decal(m,ell(x+dx,y+dy,*ir,10),iris,.06+up);decal(m,ell(x+dx,y+dy+.02,ir[0]*.55,ir[1]*.6,8),preto,.072+up);decal(m,ell(x+dx-.05,y+dy+.12*e['iris'],.05,.06,6),branco,.085+up)
    xs=np.linspace(-1,1,7)*(rx+.055);w=rx+.055
    h=y+ry*1.05-2.0*ry*min(1,e['pal']);ln=[(x+q,h+s*q/w*e['inc']*.30*(1-.6*max(0,e['pal']-.6)/.4)+(.05*(1-(q/w)**2))*(1-2*(e['pal']>.8))) for q in xs]
    if e['pal']>.03 or abs(e['inc'])>.1:
        arc=[(x+q,max(l[1],y+(ry+.075)*math.sqrt(max(0,1-(q/w)**2*.93)))) for q,l in zip(xs,ln)];
        if ab_:
            for q0,q1 in((0,.34),(.34,.67),(.67,1)): lp=lambda q:[(a[0],a[1]*(1-q)+l[1]*q) for a,l in zip(arc,ln)];strip(m,lp(q0),lp(q1),S,.092+up)
        strip(m,[(a,b+.035) for a,b in ln],[(a,b-.035) for a,b in ln],preto,.10+up)
    if e['baixo']>.03 and ab_:
        g=[(x+q,y-ry-.05+(2*ry)*e['baixo']+.06*(1-(q/w)**2)) for q in xs];strip(m,g,[(x+q,min(l[1],y-(ry+.07)*math.sqrt(max(0,1-(q/w)**2*.93)))) for q,l in zip(xs,g)],S,.09+up)
        if e['pal']<.9: strip(m,[(a,b+.018) for a,b in g],[(a,b-.018) for a,b in g],preto,.095+up)
    return x,y
def rosto(e,ab=0,forma=0,pele=None,iris=None,sobr=None,mm=None):
    """ab: abertura 0..1; forma: -1 bico (o,u) .. 1 larga (i,e). pele, iris, sobr: cores de outros personagens; e['sob']: grossura da sobrancelha"""
    m=mm or M();S=P['skin'] if pele is None else pele;iris=P['iris'] if iris is None else iris;sobr=P['blk'] if sobr is None else sobr
    for s,L in((-1,'R'),(1,'L')):
        x,y=_olho(m,dict(e,pal=e['pal'+L]) if 'pal'+L in e else e,s,S,iris)   # palL e palR: um olho so aberto
        an=s*e['ang'+L];by=y+.37+e['alt'+L];c,si=math.cos(an),math.sin(an)
        g_=e.get('sob',1);p=[(-.34,-.05),(0,-.07),(.34,-.05),(.36,.05),(0,.1),(-.36,.05)];decal(m,[(x+a*c-b*g_*si,by+a*si+b*g_*c) for a,b in p],sobr,.2)
    ab=max(ab,e['ab']);w=.27*e['larg']*(1+.22*forma)*(1-.10*ab);y0=7.43+.05*ab;us=np.linspace(-1,1,9);t=[];b=[]
    for u in us:
        k=(1-u*u);cv=y0+.10*e['sorr']*(u*u-.35)+.05*e['tor']*u;t.append((u*w,cv+(.012+.07*ab)*k**.6));b.append((u*w,cv-(.012+(.25-.04*forma)*ab)*k**.6))
    g=.026;o=lambda L,d:[(a*(1+.10),q+d) for a,q in L];strip(m,o(t,g),o(b,-g),'blk',.05)
    if ab>.10:
        strip(m,t,b,'mouth',.062)
        th=min(.075,.32*ab);tb=[(a,max(q-th,r)) for (a,q),(_,r) in zip(t,b)];strip(m,t[1:-1],tb[1:-1],'white',.072)
        if ab>.32: strip(m,[(a,min(q,r+.09*ab+.02)) for (a,q),(_,r) in zip(t,b)][2:-2],b[2:-2],srgb('#d0504a'),.07)
    T=np.array(m.t);pv=np.array([0,6.95,0]);return (T-pv)*1.14+pv,np.array(m.c)
def olhos_acesos(W,e='serio',cor='#ffc65a',k=1.5,iris='#ff8a1e',palp='#08080c',up=.12):
    """olhos em brasa com o tamanho e o formato exatos dos olhos do boneco na expressao e: palpebra, iris e pupila. Para silhueta e escuro.
    W: juntas que posed() devolve; num morador, passar os pontos por I_['g']. k: brilho; palp: cor da palpebra e do contorno"""
    e=expr(e) if isinstance(e,str) else e;m=M();c,i_,p=srgb(cor),srgb(iris),srgb(palp)
    for s in(-1,1): _olho(m,e,s,p,i_,c,p,up)
    T,C=np.array(m.t),np.array(m.c);pv=np.array([0,6.95,0]);R,o=W['head'];return ((T-pv)*1.14+pv)@R.T+o,C,np.where(np.abs(C-p).max(1)<1e-6,0.,float(k))
VOZ=dict(ab=0,forma=0,pisca=0,expr=None,maos=(0,0))   # preenchido pelo filme a cada quadro
_c={}
def posed(pose,face='neutro',move=(0,0,0),yaw=0,t=0,wind=.25,back=0,sword=None,hand=None,fala=True,sem=(),maos=None,pulso=None):
    """face: nome ou dict de expressao; None usa a emocao da narracao. sem: juntas escondidas
    hand: (lado, ponto) ou varios, no espaco do peito. maos: pose dos dedos, para as duas ou {'L':..,'R':..}; ver MAOS e maos_de()
    pulso: {'R':(para onde apontam os dedos, para onde olha a palma[, mistura])}"""
    global rng
    if 'b' not in _c: v=rng;rng=np.random.default_rng(4);_c['b']=donecker();rng=v   # sorteio fixo: sempre o boneco da folha modelo.png
    T,C,Jn,E=_c['b'];W=mats(pose,move,yaw)
    if sword: grip(W,*sword)
    for h in(() if not hand else (hand,) if isinstance(hand[0],str) else hand): reach(W,h[0],W['spine'][0]@np.array(h[1],float)+W['spine'][1])
    for n,v in(pulso or {}).items(): vira(W,n,*v)
    e=dict((VOZ['expr'] or expr('neutro')) if face is None else expr(face) if isinstance(face,str) else face)
    if e['pal']<.9: e['pal']=e['pal']+(1-e['pal'])*VOZ['pisca']
    ft,fc=rosto(e,VOZ['ab'] if fala else 0,VOZ['forma'] if fala else 0);o=np.empty_like(T);keep=~np.isin(Jn,list(sem));W['maos']=mp=maos_de(maos,t,sword)
    for k in J:
        s=Jn==k
        if s.any(): o[s]=(mao(1 if k=='handL' else -1,mp[k[-1]])[0] if k[:4]=='hand' else T[s])@W[k][0].T+W[k][1]
    ft=ft@W['head'][0].T+W['head'][1]
    a,b,c=cape(W,t,wind,back);a[...,1]=np.maximum(a[...,1],.06)
    if 'head' in sem: ft,fc=ft[:0],fc[:0]   # primeira pessoa: sem rosto
    if 'cape' in sem: a,b,c=a[:0],b[:0],c[:0]
    return np.concatenate([o[keep],ft,a]),np.concatenate([C[keep],fc,b]),np.concatenate([E[keep],np.zeros(len(ft)),c]),W
