"""Coisas do mundo real, para quando a fala sai do universo do jogo: loja, midia, jogador em casa, internet. Desenho generico, sem marca. Fotos em catalogo.png.
Ja existiam em outros arquivos: controle() (objetos.py), sala_tv(m) (pecas.py), quadro_tv(f,w,h) (gigantes.py) e escritorio() (lugares.py)."""
from duelo import *;from povo import *
CW,CH,CD=1.10,1.42,.13   # meia largura, meia altura e meia grossura da caixa: fina, e o que a separa de um livro
def _chapa(m,w,h,z0,z1,c,b=.13,lado=.7,tr=True):
    """placa de cantos redondos no plano xy, de z0 a z1"""
    P_=[]
    for cx,cy,a0 in((w-b,h-b,0),(-w+b,h-b,90),(-w+b,-h+b,180),(w-b,-h+b,270)): P_+=[V(cx+b*math.cos(math.radians(a0+30*i)),cy+b*math.sin(math.radians(a0+30*i)),0) for i in range(4)]
    n=len(P_);a_,b_=V(0,0,z0),V(0,0,z1)
    for i in range(n):
        p,q=P_[i],P_[(i+1)%n];m.tri(b_,p+b_,q+b_,c,'x');m.quad(p+a_,q+a_,q+b_,p+b_,c*lado,'x')
        if tr: m.tri(a_,q+a_,p+a_,c*.8,'x')
def _raios(m,o,r0,r1,n,cor):
    for i in range(n): a,b=2*math.pi*i/n,2*math.pi*(i+1)/n;P=lambda r,g:V(*o)+V(r*math.cos(g),r*math.sin(g),0);m.quad(P(r0,a),P(r0,b),P(r1,b),P(r1,a),cor((a+b)/2),'x') if r0 else m.tri(V(*o),P(r1,a),P(r1,b),cor((a+b)/2),'x')
@unico
def disco_jogo(r=.88,cor='#a8322a'):
    """disco solto: lado que brilha para +z, rotulo da cor dada para -z"""
    from colorsys import hsv_to_rgb
    m=M();pr=srgb('#c9ced8')
    def ar(a): k=abs(math.cos(a-.7))**5;return pr*(.42+.75*k)+np.array(hsv_to_rgb((a*1.4/math.pi)%1,.75,1.))*.30*(1-k)*abs(math.sin(2*a))
    _raios(m,(0,0,.03),.36*r,r,40,ar);_raios(m,(0,0,.03),.13*r,.36*r,40,lambda a:pr*.95)
    lathe(m,[(-.03,r),(.03,r)],'x',pr*.8,(0,0,0),rot('x',90),seg=40,cap=(0,0));q=static(m);m=M();_raios(m,(0,0,.03),.13*r,r,40,lambda a:srgb(cor)*(.85+.3*abs(math.cos(a))));return join(q,put(static(m),(0,0,0),180))
@unico
def _capa(titulo,ceu,astro,chao_,vulto):
    """capa impressa, com a frente em z=0: ceu em faixas, astro, serra, um vulto com espada e o titulo"""
    w,h=CW-.10,CH-.10;m=M();a,b=srgb(ceu[0]),srgb(ceu[1]);y0,y1=-h,h-.30;n=9
    for i in range(n): p,q=y0+(y1-y0)*i/n,y0+(y1-y0)*(i+1)/n;m.quad(V(-w,p,0),V(w,p,0),V(w,q,0),V(-w,q,0),mix(a,b,i/(n-1)),'x')
    _raios(m,(.16,.12,.006),0,.60,22,lambda g:srgb(astro));c=srgb(chao_)
    for x0,x1,p,z,k in((-w,-.05,.10,.010,1.5),(-.55,w,-.10,.012,1.25),(-w,.45,-.32,.014,1.)): m.tri(V(x0,-.80,z),V(x1,-.80,z),V((x0+x1)/2,p,z),c*k,'x')
    m.quad(V(-w,-h,.016),V(w,-h,.016),V(w,-.66,.016),V(-w,-.72,.016),c*.8,'x')
    if vulto:   # de costas, na beira, com a espada para baixo
        v=srgb('#0c0a10');z=.02;X=.16;T_=lambda *p:m.tri(*[V(X+x,y,z) for x,y in p],v,'x');T_((-.24,-.72),(.24,-.72),(0,.10));T_((-.17,-.12),(.17,-.12),(0,-.55));T_((-.11,-.72),(-.02,-.72),(-.08,-.40));_raios(m,(X,.10,z),0,.115,10,lambda g:v);T_((-.12,.13),(.12,.13),(.03,.30));T_((.12,-.10),(.17,-.14),(.50,-.62));T_((.40,-.50),(.52,-.62),(.60,-.76))
    q=[static(m)]
    if titulo: L=letras(titulo,.36,.02,'#f3e6c8');f=min(1.15,1.72*w/np.ptp(L[0][...,0]));q.append(put(L,(0,-h+.20,.03),0,f))
    return join(*q)
@unico
def _caixa_jogo(cor):
    c=srgb(cor);K={};m=M();_chapa(m,CW,CH,-CD,-.02,c);box(m,(-CW+.03,0,0),(.12,2*CH-.2,2*CD),'x',c*1.15);K['fundo']=static(m)
    m=M();_chapa(m,CW-.07,CH-.07,-.02,.0,srgb('#1b1d24'));_raios(m,(.06,0,.004),0,.96,30,lambda a:srgb('#262932'));lathe(m,[(0,.13),(.07,.11)],'x',srgb('#3a3e4a'),(.06,0,.02),rot('x',90),seg=10);K['berco']=static(m)
    m=M();_chapa(m,CW,CH,.02,CD-.02,c)   # a tampa, com a faixa clara do alto e a borda de plastico que pega a luz
    m.quad(V(-CW+.10,CH-.40,CD),V(CW-.10,CH-.40,CD),V(CW-.10,CH-.10,CD),V(-CW+.10,CH-.10,CD),srgb('#dfe6f0'),'x');box(m,(-CW+.42,CH-.25,CD+.004),(.44,.09,.01),'x',c*.8);box(m,(CW-.30,CH-.25,CD+.004),(.20,.09,.01),'x',c*.5)
    for s in(-1,1): box(m,(s*(CW-.05),0,CD-.01),(.08,2*CH-.24,.06),'x',c*1.7);box(m,(0,s*(CH-.05),CD-.01),(2*CW-.24,.08,.06),'x',c*1.7)
    K['tampa']=static(m);m=M();m.quad(V(CW-.14,-CH+.16,.012),V(-CW+.20,-CH+.16,.012),V(-CW+.20,CH-.16,.012),V(CW-.14,CH-.16,.012),srgb('#e9e4d8'),'x')   # encarte, do lado de dentro
    for i,l in enumerate((1.3,1.5,1.1,1.5,.9)): box(m,(.03+(1.5-l)/2,-.10-.2*i,.006),(l,.06,.012),'x',srgb('#8f8a80'))
    box(m,(.03,.62,.006),(1.5,.80,.012),'x',c*.9);K['encarte']=static(m);return K
def caixa_jogo(titulo='',ab=0,disco=True,cor='#2f66b3',ceu=('#d2572a','#2a1b3a'),astro='#f6d79a',chao_='#1d1626',vulto=True,arte=None):
    """midia fisica de um jogo: caixa fina de plastico com capa impressa, frente para +z e centro na origem (2.2 x 2.84 x .26).
    ab: graus da tampa aberta (ate 170), com o encarte de um lado e o disco do outro; disco=False: caixa vazia (usar disco_jogo() solto).
    capa: titulo, ceu=(embaixo, em cima), astro, chao_ e vulto; arte: outra malha no lugar dela, em z=0 e dentro de +-1.0 x (-1.32 a 1.02)"""
    K=_caixa_jogo(cor);L=[K['fundo']];T_=join(K['tampa'],put(arte if arte is not None else _capa(titulo,ceu,astro,chao_,vulto),(0,0,CD+.002)))
    if ab>1: T_=join(T_,K['encarte']);L+=[K['berco'],put(disco_jogo(),(.06,0,.05)) if disco else None]
    return join(*L,xf(T_,rot('y',-ab),(0,0,0),V(-CW,0,0)))
CAPAS=[dict(cor='#2f66b3'),dict(cor='#2f7d46',ceu=('#7fb0a0','#1f3a44'),astro='#eef3d8',chao_='#142a26'),dict(cor='#b3322c',ceu=('#e0a23c','#7a2418'),astro='#fff0c0',chao_='#2a1210'),dict(cor='#2f66b3',ceu=('#6a86c8','#141a38'),astro='#e8eefc',chao_='#0e1226'),dict(cor='#3a3d48',ceu=('#a04a78','#24163a'),astro='#ffc0a0',chao_='#1a1026')]
def fileira(n=5,k0=0,vao=2.45): return join(*[put(caixa_jogo(vulto=(i+k0)%2==0,**CAPAS[(i+k0)%len(CAPAS)]),((i-(n-1)/2)*vao,0,0)) for i in range(n)])   # caixas lado a lado, de frente, para prateleira de loja
# ---------- anos 80 e 90 (nasceu no video da FromSoftware): computador de tubo, disquete, moto, capacete, videogame, revista, escola e loja. Nada tem marca
_pf=ImageFont.load_default_imagefont()
@unico
def letreiro(linhas,w=2.,h=1.5,cor='#5dff8a',e=1.5,col=None,cheio=False):
    """texto de tela antiga, em quadradinhos acesos, no plano xy com o centro na origem. linhas: tupla de textos; col: colunas (padrao: a maior linha)"""
    n=col or max(map(len,linhas));im=Image.new('L',(6*n,11*len(linhas)),0);d=ImageDraw.Draw(im);[d.text((0,11*i),l,font=_pf,fill=255) for i,l in enumerate(linhas)];a=np.asarray(im)>128;H_,W_=a.shape;px=min(w/W_,h/H_) if not cheio else None;px,py=(px,px*1.15) if px else (w/W_,h/H_);m=M();c=srgb(cor)
    for y in range(H_):
        x=0
        while x<W_:
            if a[y,x]:
                b=x
                while b<W_ and a[y,b]: b+=1
                P=lambda i,j:V((i-W_/2)*px,(H_/2-j)*py,0);m.quad(P(x,y+.92),P(b-.06,y+.92),P(b-.06,y+.02),P(x,y+.02),c,'x',v=0);x=b
            else: x+=1
    return lum(static(m),e) if m.t else (np.zeros((0,3,3)),np.zeros((0,3)),np.zeros(0))
TELA=V(0,2.22,1.25);TW,TH=2.24,1.66   # centro e tamanho da tela do computador
@unico
def _computador(cor='#cbbd9c'):
    m=M();c=srgb(cor);e=c*.62;box(m,(0,.40,0),(3.5,.80,3.0),'x',c);[box(m,(x_,.05,z),(.4,.1,.4),'x',e) for x_ in(-1.4,1.4) for z in(-1.1,1.1)]
    for x_ in(-.05,1.05): box(m,(x_,.46,1.51),(.96,.30,.05),'x',c*.86);box(m,(x_,.48,1.54),(.80,.05,.03),'x',srgb('#1a1716'));box(m,(x_+.26,.40,1.55),(.16,.07,.04),'x',e)   # duas entradas de disquete
    for i in range(6): box(m,(-1.45+.13*i,.42,1.51),(.05,.42,.03),'x',e)
    box(m,(0,.90,-.1),(1.5,.22,1.5),'x',e);w,h,y=1.52,1.24,2.22   # monitor: moldura, tubo que afina para tras
    for s in(-1,1): box(m,(s*(w-.18),y,1.05),(.40,2*h,.62),'x',c);box(m,(0,y+s*(h-.18),1.05),(2*w-.7,.40,.62),'x',c)
    P=lambda k,z,a,b:V(a*w*k,y+b*h*k,z)
    for (k0,z0),(k1,z1) in zip(((1.,.76),(.98,.1),(.62,-1.25)),((.98,.1),(.62,-1.25),(.50,-1.45))):
        for (a,b),(a2,b2) in(((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1))): m.quad(P(k0,z0,a,b),P(k0,z0,a2,b2),P(k1,z1,a2,b2),P(k1,z1,a,b),c*.92,'x',v=.03)
    m.quad(P(.5,-1.45,-1,-1),P(.5,-1.45,1,-1),P(.5,-1.45,1,1),P(.5,-1.45,-1,1),e,'x');[box(m,(0,y+1.02+.0*i,.5-.22*i),(1.7,.02+.4*0,.09),'x',e) for i in range(5)]
    box(m,(1.18,y-1.06,1.38),(.16,.10,.06),'x',srgb('#7a1e18'));box(m,(-1.0,y-1.06,1.37),(.5,.07,.03),'x',e)
    m.quad(V(-TW/2,y-TH/2,1.12),V(TW/2,y-TH/2,1.12),V(TW/2,y+TH/2,1.12),V(-TW/2,y+TH/2,1.12),srgb('#141a18'),'x',v=0)
    return static(m)
@unico
def teclado(cor='#cbbd9c'):
    m=M();c=srgb(cor);box(m,(0,.14,0),(3.3,.24,1.15),'x',c,rot('x',5));
    for j in range(4):
        for i in range(13): box(m,(-1.44+.24*i,.32-.022*(j-1.5),-.36+.24*j),(.19,.10,.18),'x',c*(1.22 if 0<i<12 else .80))
    box(m,(0,.27,.52),(1.4,.09,.12),'x',c*1.2);return static(m)
def computador(liga=1.,linhas=None,t=0,tecla=True,cor='#5dff8a',cena=None,e=1.5,fundo=None):
    """computador bege de tubo, com a base em y=0 e a tela para +z (3.5 x 3.5 x 3). liga 0..1: a tela acende abrindo do meio. linhas: textos verdes; cena: outra malha no lugar (use quadro_tv(f,TW,TH)) centrada na origem"""
    L=[_computador(),put(teclado(),(0,0,2.35)) if tecla else None]
    if liga>.01:
        k=rampa(liga,0,.45);k2=rampa(liga,.4,.9);f=.94+.06*math.sin(t*31);hh=TH*(.03+.97*k2);q=slab(TELA+V(0,0,-.115),(TW*k,hh,.01),fundo or '#0c3a20',(.20 if k2>.5 else 1.2)*f);L.append(q)
        if k2>.95 and linhas: L.append(put(letreiro(tuple(linhas),TW*.90,TH*.88,cor,e*f),TELA+V(0,0,-.09)))
        if k2>.95 and cena is not None: L.append(put(cena,TELA+V(0,0,-.09)))
    return join(*L)
def luz_tela(o,k=1.,t=0,r=5.,cor=(.13,.50,.22)): f=k*(1+.05*math.sin(t*27)+.04*math.sin(t*11));return (o[0],o[1],o[2],cor[0]*f,cor[1]*f,cor[2]*f,r)
@unico
def disquete(cor='#2b2c34'):
    """disquete de 3 e meia, frente para +z, 1.8 x 1.9"""
    m=M();c=srgb(cor);_chapa(m,.90,.95,-.05,.05,c,.07);box(m,(.06,.62,.055),(1.05,.62,.03),'x',srgb('#a9adb8'));box(m,(.30,.62,.075),(.20,.46,.02),'x',c*.6);m.quad(V(-.66,-.90,.06),V(.66,-.90,.06),V(.66,.10,.06),V(-.66,.10,.06),srgb('#e6e0d0'),'x');[box(m,(0,-.12-.2*i,.065),(1.05,.035,.01),'x',srgb('#9a4a44')) for i in range(4)];return static(m)
@unico
def capacete(cor='#b8322a'):
    """capacete fechado de moto dos anos 80: centro na origem, viseira para +z, raio perto de 1.2"""
    m=M();c=srgb(cor);b=srgb('#e8e2d6');n,ns=8,16;g=[[V(1.16*math.cos(a)*math.sin(q),1.14*math.sin(a),1.26*math.cos(a)*math.cos(q)) for q in(2*math.pi*i/ns for i in range(ns))] for a in(-math.pi/2*.72+(math.pi/2*1.72)*k/n for k in range(n+1))]
    for k in range(n):
        for i in range(ns):
            p=(g[k][i]+g[k][(i+1)%ns]+g[k+1][i]+g[k+1][(i+1)%ns])/4;vis=p[2]>.42 and -.32<p[1]<.46;m.quad(g[k][i],g[k][(i+1)%ns],g[k+1][(i+1)%ns],g[k+1][i],srgb('#191d28') if vis else b if .52<p[1]<.80 else c,'x',v=.03)
    [box(m,(s*.42,-.60,1.02),(.86,.40,.30),'x',c*.92,rot('y',s*24)@rot('x',-10),(.9,.8)) for s in(-1,1)];[box(m,(s*1.14,.10,.30),(.10,.30,.30),'x',srgb('#9aa0ac'),rot('x',45)) for s in(-1,1)];lathe(m,[(-.10,.98),(.02,.86)],'x',srgb('#141216'),(0,-.92,0),seg=12,cap=(1,0));return static(m)
@unico
def _moto(cor='#b8322a'):
    m=M();c=srgb(cor);fe=srgb('#8d929e');pr=srgb('#17161b')
    for z,y in((2.5,1.25),(-2.3,1.25)):
        for i in range(18):
            a,b=2*math.pi*i/18,2*math.pi*(i+1)/18;P=lambda r,g,x:V(x,y+r*math.sin(g),z+r*math.cos(g));m.quad(P(1.25,a,-.24),P(1.25,a,.24),P(1.25,b,.24),P(1.25,b,-.24),pr,'x')
            for s in(-1,1): m.quad(P(1.25,a,s*.24),P(1.25,b,s*.24),P(.88,b,s*.18),P(.88,a,s*.18),pr*1.3,'x');m.quad(P(.88,a,s*.18),P(.88,b,s*.18),P(.78,b,s*.12),P(.78,a,s*.12),fe,'x')
        for i in range(5): box(m,(0,y,z),(.12,1.62,.12),'x',fe*.8,rot('x',36*i))
        lathe(m,[(-.35,.22),(.35,.22)],'x',fe,(0,y,z),rot('z',90),seg=8)
    def tubo(a,b,r=.11,cc=fe): a,b=V(*a),V(*b);d=b-a;lathe(m,[(0,r),(np.linalg.norm(d),r)],'x',cc,a,align(V(0,1,0),d),seg=6)
    for s in(-1,1): tubo((s*.34,1.25,2.5),(s*.30,3.7,1.65),.12);tubo((s*.30,1.25,-2.3),(s*.28,1.7,.2),.12);tubo((s*.36,1.6,-2.0),(s*.42,3.0,-1.3),.09);tubo((s*.40,1.05,.9),(s*.52,1.05,-2.9),.15,fe*1.1);tubo((0,3.75,1.62),(s*1.25,4.05,1.20),.08);tubo((s*1.15,4.03,1.22),(s*1.62,3.98,1.0),.12,pr)
    box(m,(0,1.65,.25),(1.0,1.25,1.5),'x',fe*.62);[box(m,(0,1.35+.2*i,.25),(1.2,.07,1.6),'x',fe*.9) for i in range(5)]
    lathe(m,[(-1.05,.30),(-.6,.58),(.4,.62),(.95,.35)],'x',c,(0,2.95,.55),rot('x',84),seg=9,sx=.92);box(m,(0,2.80,-1.25),(.95,.36,2.1),'x',pr*1.4,tap=(.85,.94));box(m,(0,2.95,-2.45),(.62,.34,.7),'x',c,rot('x',18));box(m,(0,2.55,2.45),(.62,.10,1.3),'x',c,rot('x',12))
    lathe(m,[(-.35,.30),(.10,.52),(.30,.54)],'x',c*.9,(0,3.35,2.05),rot('x',90),seg=11,cap=(1,0));k=static(m);m=M();lathe(m,[(0,.48),(.03,.40)],'x',srgb('#fff2c8'),(0,3.35,2.32),rot('x',90),seg=11);f=static(m);m=M();box(m,(0,2.75,-2.92),(.34,.24,.1),'x',srgb('#ff2a18'));return k,f,static(m)
FAROL=V(0,3.35,2.5)
def moto(farol=1.,cor='#b8322a'):
    """moto dos anos 80, sem marca, frente para +z, rodas em y=0 (7.3 de comprida). farol: brilho; a luz dele nasce em FAROL"""
    k,f,l=_moto(cor);return join(k,lum(f,.3+4*farol),lum(l,.2+2*farol))
def piloto(t=0,s=.62):
    """quem pilota: so uma sombra de capacete, sentada na moto(). Nunca mostra o rosto"""
    p=dict(idle(0),spine=(26,0,0),head=(-22,0,0),thighL=(-74,0,14),thighR=(-74,0,-14),shinL=(88,0,0),shinR=(88,0,0),footL=(8,0,0),footR=(8,0,0));q,I_=morador('jogador',p,'neutro',(0,0,0),0,t,s,hand=(('R',(-1.95,4.7,2.6)),('L',(1.95,4.7,2.6))),maos='punho');R,b=I_['W']['head'];loc=(q[0].mean(1)/(s*.98)-b)@R;fica=~((loc[:,1]>6.95)&(np.abs(loc[:,2])<3.6)&(np.abs(loc[:,0])<2.8));q=[x[fica] for x in q];cp=capacete();h=((cp[0]*1.42)@R.T+R@V(0,8.12,.05)+b)*s*.98;q=sombrio(q,.96,'#101018')
    return put(join(q,(h,cp[1],cp[2])),(0,2.95-4.55*s,-1.05))
@unico
def videogame(cor='#a3a3ab'):
    """videogame cinza generico, com tampa redonda, frente para +z (3.9 x .9 x 2.8), base em y=0"""
    m=M();c=srgb(cor);box(m,(0,.36,0),(3.9,.62,2.8),'x',c,tap=(.97,.97));box(m,(0,.05,0),(3.6,.1,2.5),'x',c*.45);box(m,(0,.70,0),(3.76,.06,2.66),'x',c*1.12)
    lathe(m,[(0,1.12),(.10,1.12),(.17,1.0),(.18,.0)],'x',c*1.18,(0,.72,-.12),seg=26);lathe(m,[(.165,.42),(.20,.38)],'x',c*.8,(0,.72,-.12),seg=16)
    for s in(-1,1): lathe(m,[(0,.27),(.10,.24)],'x',c*(1.35 if s>0 else .7),(s*1.50,.72,.78),seg=12);box(m,(s*.86,.34,1.40),(1.1,.34,.06),'x',c*.55);box(m,(s*.86,.34,1.42),(.92,.20,.05),'x',srgb('#17161b'))
    [box(m,(x_,.74,-1.12),(.09,.04,.34),'x',c*.55) for x_ in(-1.5,-1.3,-1.1,1.1,1.3,1.5)];q=static(m);m=M();box(m,(1.5,.55,1.41),(.10,.08,.04),'x',srgb('#59ff7a'));return join(q,lum(static(m),2.2))
@unico
def revista(titulo='JOGOS',cor='#c23a2e',cor2='#f0c64a',nota=None,seed=0,grossa=.12):
    """revista de papel de frente para +z, 3 x 4, centro na origem: capa com faixa, desenho e chamadas. nota: carimbo vermelho torto"""
    m=M();c,c2=srgb(cor),srgb(cor2);g=grossa;box(m,(0,0,-g/2-.012),(2.98,3.98,g),'x',srgb('#e9e2d0'));q=lambda x0,x1,y0,y1,z,cc:m.quad(V(x0,y0,z),V(x1,y0,z),V(x1,y1,z),V(x0,y1,z),cc,'x',v=.02)
    q(-1.5,1.5,-2,2,0,c);q(-1.38,1.38,-1.25,.98,.008,srgb('#20243a') if seed%2 else srgb('#efe6d0'));r=np.random.default_rng(seed+3)
    if seed%3==0: _raios(m,(.1,-.05,.012),0,.78,16,lambda a:c2);m.tri(V(-1.38,-1.25,.016),V(.9,-1.25,.016),V(-.3,.35,.016),c*.45,'x')
    elif seed%3==1: [q(-1.1+.55*i,-.65+.55*i,-1.25,-.9+.42*i,.012,c2*(.6+.14*i)) for i in range(4)]
    else: _raios(m,(0,-.12,.012),.42,.86,18,lambda a:c2 if int(a*3)%2 else c);_raios(m,(0,-.12,.014),0,.42,14,lambda a:c*.5)
    for i in range(3): y=-1.42-.17*i;q(-1.32,-1.32+r.uniform(1.2,2.5),y-.05,y+.05,.01,srgb('#f6efe0'))
    L=[static(m)];l=letras(titulo,.62,.02,'#fff6e2');f=min(1.,2.5/np.ptp(l[0][...,0]));L.append(put(l,(0,1.18,.02),0,f))
    if nota: n=letras(nota,.95,.03,'#a3061a');k=min(1.,2.6/np.ptp(n[0][...,0]));m=M();[box(m,(0,s*.86,0),(3.0,.13,.03),'x',srgb('#a3061a')) for s in(-1,1)];[box(m,(s*1.5,0,0),(.13,1.85,.03),'x',srgb('#a3061a')) for s in(-1,1)];b=slab((0,0,-.03),(3.0,1.75,.02),'#f7ecd8');x_=join(b,static(m),put(n,(0,-.46,.02),0,k));L.append(put(x_,(.05,-.32,.12),0,.92,rot('z',9)))
    return join(*L)
CAPA_KF=dict(cor='#8d9098',ceu=('#3f5f63','#141a2a'),astro='#bfe6e0',chao_='#0c1016')   # capa inventada por nos, com o nome do jogo
def jogo_kf(ab=0,**k): return caixa_jogo("KING'S FIELD",ab,**{**CAPA_KF,**k})
@unico
def _jogo_leve():
    """a mesma caixa, fechada, para pilhas grandes"""
    return put(jogo_kf(),(0,CH,0))
def vaga(i,base=5):
    """lugar da caixa i na piramide da loja (a de cima e a ultima)"""
    n=base
    while i>=n: i-=n;n-=1
    k=base-n;return V((i-(n-1)/2)*2.36,k*2.90,-.10*k)
def pilha_jogos(n,base=5,sai=None):
    """piramide de caixas do jogo no balcao, com n caixas (base=5: 15 cheias). sai={i:(ponto, giro)}: caixas no caminho"""
    return join(*[put(_jogo_leve(),vaga(i,base)) for i in range(int(n))],*[put(_jogo_leve(),p,g) for i,(p,g) in (sai or {}).items()])
@unico
def loja_jogos():
    """loja dos anos 90 por dentro: balcao na frente (tampo em y=4.2, z de -1.6 a 1.6), prateleiras com jogos no fundo (z=-8), luz branca de tubo. (malha, lampadas)"""
    m=M();box(m,(0,-.2,0),(50,.4,50),'x',srgb('#8d857a'));[m.quad(V(x_,.01,z),V(x_+2.9,.01,z),V(x_+2.9,.01,z+2.9),V(x_,.01,z+2.9),srgb('#a9a093' if (i+j)%2 else '#7f8a92'),'x') for i,x_ in enumerate(np.arange(-21,21,3)) for j,z in enumerate(np.arange(-8,12,3))]
    box(m,(0,9,-9),(50,20,.6),'x',srgb('#c4b79c'));box(m,(0,15.2,-8.6),(50,1.6,.3),'x',srgb('#b8402f'));box(m,(0,14.1,-8.6),(50,.5,.3),'x',srgb('#e6b740'))
    for y in(4.6,8.3,12.0): box(m,(0,y-.15,-7.8),(34,.25,1.7),'x',srgb('#7a5a3c'))
    for x_ in(-17,-8.5,8.5,17): box(m,(x_,7.4,-7.8),(.35,9.6,1.8),'x',srgb('#6a4c32'))
    box(m,(0,2.0,0),(17,4.0,2.8),'x',srgb('#4f6a7a'));box(m,(0,4.1,0),(17.6,.35,3.4),'x',srgb('#d8cfbb'));box(m,(0,3.2,1.44),(17,.5,.06),'x',srgb('#e6b740'))
    L=[static(m)]
    for j,y in enumerate((4.7,8.4)): L+=[put(caixa_jogo(vulto=(i+j)%2==0,**CAPAS[(i*2+j)%5]),(-15.4+2.55*i,y+CH,-7.6)) for i in range(13)]
    l=M();[box(l,(x_,17.6,-2),(7,.25,.6),'x',srgb('#f4f7ff')) for x_ in(-9,0,9)];return join(*L),lum(static(l),1.8)
@unico
def caixa_reg():
    """caixa registradora bege, frente para -z (a vendedora fica atras do balcao)"""
    m=M();c=srgb('#c9bfa8');box(m,(0,.5,0),(2.3,1.0,2.0),'x',c);box(m,(0,1.25,.35),(2.1,.8,1.1),'x',c*.9,rot('x',-20));box(m,(0,2.0,.75),(1.4,.55,.3),'x',c);box(m,(0,2.0,.92),(1.1,.32,.04),'x',srgb('#1f4a34'));return static(m)
@unico
def patio_escola():
    """patio de escola dos anos 90: predio claro de tres andares com relogio (z=-26), chao de terra batida, arvores e grade. Livre de x=-20 a 36, com z acima de -10"""
    m=static(ground('#a98f6c',90,40,21,.10,24));L=[m];m=M();c=srgb('#cfc5b0');box(m,(0,11,-32),(64,22,10),'x',c);box(m,(0,22.4,-32),(66,1.0,11),'x',c*.7)
    for y in(4,11,18):
        box(m,(0,y-3.0,-26.8),(64,.5,.5),'x',c*.78)
        for i in range(13):
            x_=-28.8+4.8*i
            if abs(x_)<4: continue
            box(m,(x_,y+.4,-26.9),(3.7,4.0,.3),'x',srgb('#6d95ac'));[box(m,(x_+d,y+.4,-26.7),(.14,4.0,.2),'x',c*1.15) for d in(-1.85,0,1.85)]
    box(m,(0,13,-27),(8.6,27,1.6),'x',c*1.08);box(m,(0,26.9,-27),(9.4,.8,2.4),'x',c*.7);box(m,(0,3,-26.1),(5.2,6,.3),'x',srgb('#5a6a72'));box(m,(0,6.8,-25.6),(8,.5,2.2),'x',c*.7);L+=[static(m),put(relogio(2.2),(0,20.5,-26.0)),put(ponteiros(300,60,2.2),(0,20.5,-25.98))]
    m=M();[arvore(m,V(x_,0,z),s_,g,k) for k,(x_,z,s_,g) in enumerate(((-21,-17,1.5,'#6d8a40'),(19,-18,1.6,'#7a9446'),(-31,-10,1.4,'#6d8a40'),(41,-14,1.5,'#6d8a40')))];L.append(static(m));return join(*L)
@unico
def porta_firma(cor='#5d6b7e'):
    """porta de empresa fechada, no plano z=0, com 4.4 x 9.4, dobradica em x=-2.2, macaneta a direita: so a folha"""
    m=M();c=srgb(cor);box(m,(0,4.7,0),(4.4,9.4,.32),'x',c);[box(m,(0,y,.18),(3.4,h,.06),'x',c*1.18) for y,h in((2.4,3.4),(6.6,3.6))];lathe(m,[(0,.24),(.22,.24),(.34,.16)],'x',srgb('#c9a24a'),(1.75,4.6,.16),rot('x',90),seg=10);return static(m)
@unico
def balao_fala(w=3.6,h=2.5,lado=1):
    """balao de quadrinhos vazio, claro, com a ponta para baixo (lado 1: ponta a esquerda). O desenho vai na frente, em z=.2"""
    m=M();c=srgb('#fbf3e2');b=srgb('#3a2a24');_chapa(m,w/2+.12,h/2+.12,-.12,-.06,b,.42);_chapa(m,w/2,h/2,-.06,.06,c,.38);x=-lado*w*.22;m.tri(V(x-.35,-h/2+.05,.05),V(x+.45,-h/2+.05,.05),V(x-lado*.55,-h/2-.85,.05),c,'x');m.tri(V(x-.52,-h/2,-.07),V(x+.62,-h/2,-.07),V(x-lado*.62,-h/2-1.12,-.07),b,'x');q=static(m);return q[0],q[1],np.where(q[1].mean(1)>.5,.45,0.)
G.update(quarto90=dict(sun=(-.4,.7,.5),sunc=(.30,.34,.55,.6),amb=((.06,.05,.07),(.12,.12,.18)),fog=((.05,.045,.075),.010,(.02,.018,.035),.9),expo=1.35,bloom=.5),
 loja90=dict(sun=(.2,.9,.45),sunc=(.62,.62,.60,.55),amb=((.16,.15,.15),(.30,.31,.33)),fog=((.42,.42,.40),.004,(.30,.31,.32),.8),expo=1.12,bloom=.35),
 aurora=dict(sun=(-.75,.34,-.35),sunc=(1.10,.66,.34,.95),amb=((.13,.10,.10),(.26,.23,.30)),fog=((.62,.36,.24),.0062,(.16,.20,.36),.95),expo=1.12,bloom=.5),
 estrada90=dict(sun=(.4,.7,-.4),sunc=(.24,.30,.52,.75),amb=((.03,.03,.05),(.07,.08,.14)),fog=((.050,.062,.115),.0125,(.012,.016,.040),.9),expo=1.4,bloom=.8))
# ---------- casa de hoje, touca de sensores e palco da mente (nasceram no video da jogadora que venceu com a mente)
TVC=V(0,13.,-8.2);TVW,TVH=13.6,7.65   # centro e tamanho da tela da televisao de quarto()
@unico
def quarto():
    """quarto de quem joga hoje, a noite: televisao fina na parede (TVC, TVW x TVH), estante baixa com videogame, prateleiras de jogos, janela e tapete. Livre de z=-5 para a frente"""
    m=M();r=don.rng
    for i in range(-10,11):
        for k in range(8): box(m,(i*2.0,-.2,-7+k*4.6+(2.3 if i%2 else 0)),(1.94,.4,4.54),'x',srgb('#6a4836')*r.uniform(.78,1.10))
    for i in range(-4,5):
        for k in range(5): box(m,(i*1.9,.05,-1+k*2.6),(1.88,.12,2.58),'x',srgb('#7a3a3c' if (i+k)%2 else '#8a4a42'))
    box(m,(0,13,-9.4),(46,28,.6),'x',srgb('#565078'));box(m,(0,.7,-9.0),(46,1.4,.3),'x',srgb('#463f58'));[box(m,(s*20,13,4),(.6,28,28),'x',srgb('#5c5570')) for s in(-1,1)]
    _t=M();_chapa(_t,TVW/2+.22,TVH/2+.22,-.30,-.02,srgb('#15141b'),.2);q=static(_t);L=[(q[0]+TVC,q[1],q[2])]
    box(m,(0,1.7,-7.4),(17,.35,3.0),'x',srgb('#8a5a3c'));box(m,(0,3.2,-7.4),(17,.35,3.0),'x',srgb('#8a5a3c'));[box(m,(x_,1.8,-7.4),(.35,3.2,3.0),'x',srgb('#6d442c')) for x_ in(-8.4,-2.8,2.8,8.4)]
    for s in(-1,1):   # prateleiras dos lados, com caixas de jogo de pe
        for y in(9.6,13.6): box(m,(s*13.2,y-.15,-8.2),(8.6,.3,2.0),'x',srgb('#8a5a3c'));L.append(put(fileira(3,int(y)+s,2.5),(s*13.2,y+CH,-7.9)))
    L+=[put(videogame('#34353f'),(-5.4,3.4,-7.1),6,.95),put(videogame('#8d8d96'),(5.6,3.4,-7.2),-8,.8)]
    return join(static(m),*L)
@unico
def sofa_baixo(cor='#4f6a72'):
    """sofa de hoje, de encosto baixo, para ver quem senta de costas para a camera. Virado para +z, assento em y=2.9"""
    m=M();c=srgb(cor);box(m,(0,1.35,0),(8.4,1.7,5.0),'x',c*.85);box(m,(0,2.5,.3),(6.6,.9,4.4),'x',c*1.15);box(m,(0,3.2,-2.3),(8.4,3.4,1.2),'x',c,rot('x',-6));[box(m,(s*3.8,2.7,0),(1.1,2.6,5.0),'x',c*.95) for s in(-1,1)];[box(m,(s*3.6,.25,z),(.5,.5,.5),'x',srgb('#3a2a22')) for s in(-1,1) for z in(-2,2)];return static(m)
def na_tv(f,nx=170,ny=96,onde=TVC):
    """a imagem de f() (que devolve tela(...)) acesa na televisao do quarto"""
    q=quadro_tv(f,TVW,TVH,nx,ny);return put((q[0],q[1]*1.4,q[2]),V(*onde)+V(0,0,.03))
def tela_apagada(k=0.,cor='#ffcf8a'): return put(slab((0,0,0),(TVW,TVH,.02),cor if k>.02 else '#0b0a10',max(.03,k)),TVC)
_RT=V(1.41,1.345,1.277)
@unico
def _touca(f=1.,topo=True,elev=20):
    P=lambda a,e:_RT*f*V(math.cos(math.radians(e))*math.sin(math.radians(a)),math.sin(math.radians(e)),math.cos(math.radians(e))*math.cos(math.radians(a)));m=M();c=srgb('#d4d6e0')
    def fita(Q): [box(m,(p+q)/2,(.10,np.linalg.norm(q-p)+.05,.17),'x',c,align(V(0,1,0),q-p)) for p,q in zip(Q,Q[1:])]
    fita([P(12*i,elev) for i in range(31)]);B=[P(a,elev) for a in(0,-40,40,-80,80,-120,120,-160,160)]
    if topo: E_=np.linspace(elev,180-elev,13);fita([P(90,e) for e in E_]);fita([P(0,e) for e in E_]);B+=[P(s*90,e) for e in(46,68) for s in(-1,1)]+[P(0,46),P(0,68),P(180,46),P(180,68),P(0,90)]
    return static(m),np.array(B)
@unico
def _bolinha(r): m=M();elipsoide(m,(0,0,0),(r,r,r),'x',V(1,1,1),4,7,v=0);return static(m)
def touca(k=0.,t=0,f=1.,topo=True,elev=20,r=.19,cor='#ffcb5e'):
    """touca de sensores: arco fino com bolinhas de luz, centro da cabeca na origem, frente +z. k: brilho (um numero, ou um por bolinha: 18 com topo, 9 sem). f: tamanho; topo: hastes por cima (sem elas cabe debaixo do chapeu)"""
    a,B=_touca(f,topo,elev);K=np.clip(np.broadcast_to(np.asarray(k,float),(len(B),)),0,1.6);b=_bolinha(r);L=[a]
    for i,p in enumerate(B): v=K[i]*(.92+.08*math.sin(t*8+i*1.7));w=min(1,v);L.append((b[0]+p,np.tile(srgb('#4d4f5c')*(1-w)+srgb(cor)*w,(len(b[2]),1)),np.full(len(b[2]),2.5*v if v>.04 else 0.)))
    return join(*L)
NB=18   # bolinhas da touca inteira
def acende(x,n=NB,dur=1.): return np.clip((x/dur)*(n+1)-np.arange(n),0,1)   # brilho de cada bolinha: uma por uma, em dur segundos
CABECA=V(0,8.147,.05)
def touca_em(W,k=0.,t=0,g=None,f=1.12,topo=True,elev=20,sobe=0.,**a):
    """a touca na cabeca de quem tem as juntas W; g: para morador(), passar I_['g']. sobe: altura acima do lugar"""
    q=touca(k,t,f,topo,elev,**a);A,b=W['head'];T=(q[0]+CABECA+V(0,sobe,0))@A.T+b;return (T if g is None else g(T)),q[1],q[2]
def touca_don(W,k=0.,t=0,sobe=0.): return touca_em(W,k,t,None,1.20,False,14,sobe,r=.17)   # por baixo do chapeu de palha
def luz_na(W,k,p=(0,8.6,3.),g=None,r=5.,cor=(1.5,.95,.36)): A,b=W['head'];q=A@V(*p)+b;q=q if g is None else g(q);return (*q,*(np.array(cor)*k),r)
def sombra_dela(t,pose=None,o=(0,0,0),yaw=0,k=0.,s=1.,cor='#1b1826',tipo='balconista',**a):
    """alguem de verdade, so em sombra e sem rosto, com a touca. k: brilho da touca (None: sem ela). Devolve malha e I_ de morador()"""
    q,I_=morador(tipo,pose,'neutro',o,yaw,t,s,**a);q=(q[0],np.tile(srgb(cor),(len(q[2]),1)),np.zeros(len(q[2])));return (q if k is None else join(q,touca_em(I_['W'],k,t,I_['g'],1.16))),I_
@unico
def punho_gigante(cor='#4b4756',cor2='#8a6a3a'):
    """punho de chefe com braco de ferro: nos dos dedos para +z, 4.6 de largura, o braco vai ate z=-26"""
    m=M();c,d=srgb(cor),srgb(cor2);box(m,(0,0,-1.5),(4.5,3.9,3.4),'x',c)
    for i in range(4):
        x_=-1.68+1.12*i;y=.12*(1-abs(i-1.5));box(m,(x_,.75+y,.55),(1.04,1.9,1.7),'x',c*1.25,rot('x',-6),(.92,.9));box(m,(x_,-.95+y,.75),(1.0,1.6,1.5),'x',c*1.08,rot('x',8));spike(m,(x_,1.05+y,1.25),(x_,1.35+y,2.25),.46,'x',d,5,.5)
    box(m,(-.35,-1.75,1.05),(3.3,1.15,1.25),'x',c*1.18,rot('z',7));box(m,(0,2.05,-1.4),(4.0,.5,2.8),'x',d*.9)
    for z0,z1,r0,r1,k in((-4.6,-3.0,2.75,2.55,d),(-9.5,-4.4,2.5,2.2,c),(-10.4,-9.3,2.9,2.8,d),(-18,-10.2,3.2,2.6,c*.9),(-26,-17.8,3.8,3.1,c*.8)): lathe(m,[(0,r1),(z1-z0,r0)],'x',k,(0,.1,z1),rot('x',-90),seg=9)
    [spike(m,(s*2.5,.1,-6-2.2*i),(s*3.9,.7,-7-2.2*i),.7,'x',d,5,.4) for i in range(2) for s in(-1,1)];return join(static(m),slab((0,-.1,.05),(4.2,3.5,.5),'#ff5a1c',1.9))
RP=26.   # raio do palco
@unico
def palco_mente():
    """dentro da cabeca: palco redondo no meio do nada, tampo em y=0, raio RP, com friso dourado na borda"""
    m=M();r=don.rng;c=srgb('#6b5670');A=np.linspace(0,2*math.pi,41);R_=np.linspace(0,RP,11)
    for i in range(10):
        for j in range(40): P=lambda q,a:V(q*math.sin(a),0,q*math.cos(a));k=c*r.uniform(.80,1.12)*(.86 if (i+j//2)%2 else 1);m.quad(P(R_[i],A[j]),P(R_[i+1],A[j]),P(R_[i+1],A[j+1]),P(R_[i],A[j+1]),k,'x',v=.03)
    lathe(m,[(-1.8,RP+.2),(-.4,RP+.6),(.35,RP+.6),(.35,RP-.1)],'x',srgb('#b98a3e'),seg=40,cap=(0,0));lathe(m,[(-9,RP*.55),(-1.8,RP)],'x',c*.5,seg=40,cap=(1,0));return static(m)
G['mente']=dict(sun=(-.35,.8,.45),sunc=(.26,.24,.40,.5),amb=((.035,.028,.05),(.085,.075,.13)),fog=((.030,.022,.045),.0075,(.010,.008,.020),.9),expo=1.36,bloom=.65)
G['quarto_h']=dict(sun=(-.35,.7,.6),sunc=(.17,.19,.36,.5),amb=((.038,.034,.058),(.080,.078,.145)),fog=((.035,.032,.060),.008,(.014,.013,.028),.9),expo=1.34,bloom=.6)
def holofote(o=(0,0,0),k=1.,r=7.,cor=(1.,.84,.58)):
    """(luzes, luz=) do holofote do palco, caindo em o"""
    x,y,z=o;return [(x,y+15,z+5,2.0*k*cor[0],2.0*k*cor[1],2.0*k*cor[2],15),(x,y+6,z+9,.60*k*cor[0],.58*k*cor[1],.58*k*cor[2],11)],[(FEIXE(x,z,1.2,r,34),cor,.13*k,34)]
@unico
def pedra_mente(r=11.):
    """pedregulho do tamanho de uma casa, apoiado em y=0"""
    m=M();rocha(m,(0,r*.93,0),V(1,1,.96)*r,'x','#8d8296',n=8,ns=13,am=.07,q=.86,musgo=2);return static(m)
@unico
def meio_controle(s=1,cor='#c04a3c'):
    """metade de um controle() partido no meio: s=-1 a esquerda, 1 a direita. A quebra tem dentes e dois fios"""
    m=M();c=srgb(cor);box(m,(s*.62,0,0),(1.02,.5,1.25),'x',c,tap=(.92,.9));[m.tri(V(s*.12,y*.24,-.55+.28*i),V(s*.12,y*.24,-.27+.28*i),V(s*-.10,y*.24,-.41+.28*i),c*.9,'x') for i in range(4) for y in(-1,1)];[m.tri(V(s*.12,y*.24,-.27+.28*i),V(s*.12,y*.24,-.55+.28*i),V(s*-.10,y*.24,-.41+.28*i),c*.9,'x') for i in range(4) for y in(-1,1)]
    lathe(m,[(-.9,.30),(-.2,.46),(.45,.44),(.6,.2)],'x',c*1.05,(s*1.18,-.04,.42),eul(76,0,0)@rot('z',-s*14),seg=8);lathe(m,[(.2,.24),(.42,.18),(.5,.26),(.56,.2)],'x',srgb('#17151c'),(s*.52,0,.36),seg=8)
    if s>0: [lathe(m,[(.2,.11),(.34,.09)],'x',srgb(k),(.86+x*.8,0,-.14+z*.8),seg=6) for x,z,k in((0,-.24,'#f0c04a'),(.24,0,'#d9a13c'),(0,.24,'#5f8f7a'),(-.24,0,'#6f86a8'))]
    else: [box(m,(-.86,.27,-.14),(.52,.12,.17),'x',srgb('#17151c'),rot('y',a)) for a in(0,90)]
    [lathe(m,[(0,.035),(.55,.03)],'x',srgb(k),(s*.1,0,z),rot('z',s*(60+20*j)),seg=5) for j,(z,k) in enumerate(((-.2,'#e0b43a'),(.15,'#4a7ab0')))];return static(m)
def fita_luz(P,w=.10,cor='#ffcf72',e=2.2):
    """linha de luz pelos pontos P, virada para +z"""
    P=np.asarray(P,float);d=np.gradient(P,axis=0);n=np.stack([-d[:,1],d[:,0],0*d[:,0]],1);n/=np.maximum(1e-6,np.linalg.norm(n,axis=1,keepdims=True));a,b=P+n*w/2,P-n*w/2;T=np.concatenate([np.stack([b[:-1],b[1:],a[1:]],1),np.stack([b[:-1],a[1:],a[:-1]],1)]);T=np.concatenate([T,T[:,::-1]]);return T,np.tile(srgb(cor),(len(T),1)),np.full(len(T),float(e))
def onda_certa(x):
    """altura da onda que o computador reconhece. x de 0 a 1"""
    g=lambda c,s:np.exp(-((x-c)/s)**2);return .10*np.sin(x*38)*(1-g(.5,.24))+1.0*g(.40,.045)-.85*g(.50,.042)+.62*g(.60,.045)-.25*g(.68,.04)
def onda_torta(x,t,s=0):
    """onda baguncada do cerebro, que nunca se repete"""
    return .42*np.sin(x*23+t*7+s)+.34*np.sin(x*41-t*11+s*2.3)+.26*np.sin(x*67+t*17+s*4.1)*np.sin(x*9+t*3+s)
@unico
def celular_(w=9.,h=16.):
    """moldura de um celular em pe, com o vao da tela livre (w x h) no plano z=0 e a base em y=0. O que aparece nele fica atras, em z negativo"""
    m=M();c=srgb('#1a1922');[box(m,(s*(w/2+.25),h/2,0),(.5,h+1.,.7),'x',c) for s in(-1,1)];[box(m,(0,y,0),(w,.55,.7),'x',c) for y in(-.25,h+.25)];b=srgb('#4a4a5a');[box(m,(s*(w/2+.52),h/2,0),(.08,h+.6,.5),'x',b) for s in(-1,1)];box(m,(0,h-.42,.1),(2.2,.42,.3),'x',c);box(m,(w/2+.6,h*.66,0),(.1,2.2,.3),'x',b);return static(m)
@unico
def coracao(cor='#e0323c'):
    """coracao cheio, com volume, 2 de largura, centro na origem, frente +z"""
    m=M();c=srgb(cor);n=30;P=[V(.0625*16*math.sin(a)**3,.0625*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))+.12,0) for a in(2*math.pi*i/n for i in range(n))]
    for (k0,z0),(k1,z1) in zip(((1,0),(.86,.30),(.52,.46)),((.86,.30),(.52,.46),(0,.52))):
        for i in range(n):
            a,b=P[i],P[(i+1)%n]
            for s in(1,-1):
                q=[a*k0+V(0,0,s*z0),b*k0+V(0,0,s*z0),b*k1+V(0,0,s*z1),a*k1+V(0,0,s*z1)];q=q[::-1] if s>0 else q
                if k1>0: m.quad(*q,c,'x',v=.04)
                else: m.tri(*(q[2],q[3],q[0]) if s>0 else (q[0],q[1],q[2]),c*1.1,'x')
    return static(m)
def noite_mao(o,t,pose='apontar',s=2.,R=I,ancora='pinca',comp=11.,lado=-1,cor='#1b1826'):
    """mao e braco so em sombra, para gente de verdade"""
    q=mao_terno(o,t,pose,s,R,ancora,comp,lado,cor);return q[0],np.tile(srgb(cor),(len(q[2]),1))*(.85+.3*(np.arange(len(q[2]))%3)/2)[:,None],q[2]
@unico
def lona(r=40.,h=26.):
    """tenda de circo listrada em volta do palco, com o teto em bico"""
    m=M();n=36
    for i in range(n):
        a,b=2*math.pi*i/n,2*math.pi*(i+1)/n;c=srgb('#a8302a' if i%2 else '#dcc9a0');P=lambda q,y,g:V(q*math.sin(g),y,q*math.cos(g))
        for y0,y1 in((-4,8),(8,h)): m.quad(P(r,y0,b),P(r,y0,a),P(r,y1,a),P(r,y1,b),c*.8,'x')
        m.quad(P(r+1,h,b),P(r+1,h,a),P(r*.45,h+9,a),P(r*.45,h+9,b),c,'x');m.tri(P(r*.45,h+9,b),P(r*.45,h+9,a),V(0,h+16,0),c,'x');m.quad(P(r-.3,h-2.6,b),P(r-.3,h-2.6,a),P(r-.3,h+.2,a),P(r-.3,h+.2,b),srgb('#e0a83a')*(1 if i%2 else .8),'x')
    return static(m)
def lampadas(t,k=1.,r=26.4,n=44,y=.9,bat=0):
    """fileira de lampadas em volta do palco, piscando uma sim, uma nao"""
    b=_bolinha(.42);L=[]
    for i in range(n): a=2*math.pi*i/n;v=k*(1. if (i+bat)%2 else .25);c=srgb(('#ffd06a','#ff7a5a','#ffe9b0')[i%3]);L.append((b[0]+V(r*math.sin(a),y,r*math.cos(a)),np.tile(c*(.3+.7*v),(len(b[2]),1)),np.full(len(b[2]),2.2*v)))
    return join(*L)
JAN=V(-5.2,12.2,-9.)   # centro da janela de quarto_fundo(): 7 x 8
@unico
def _quarto_fundo():
    m=M();r=don.rng;p=srgb('#565078')
    for i in range(-10,11):
        for k in range(8): box(m,(i*2.0,-.2,-7+k*4.6+(2.3 if i%2 else 0)),(1.94,.4,4.54),'x',srgb('#6a4836')*r.uniform(.78,1.10))
    x,y=JAN[0],JAN[1];box(m,((-23+x-3.5)/2,13,-9.4),(x-3.5+23,28,.6),'x',p);box(m,((x+3.5+23)/2,13,-9.4),(23-x-3.5,28,.6),'x',p);box(m,(x,(y-4-1)/2,-9.4),(7,y-4+1,.6),'x',p);box(m,(x,(y+4+27)/2,-9.4),(7,27-y-4,.6),'x',p);box(m,(0,.7,-9.0),(46,1.4,.3),'x',srgb('#463f58'))
    b=srgb('#d9cbb4');[box(m,(x+s*3.6,y,-9.0),(.5,8.6,.5),'x',b) for s in(-1,1)];[box(m,(x,y+s*4.1,-9.0),(7.6,.5,.5),'x',b) for s in(-1,1)];box(m,(x,y,-9.05),(.28,8,.3),'x',b);box(m,(x,y+.6,-9.05),(7,.28,.3),'x',b);box(m,(x,y-4.45,-8.6),(8.6,.35,1.3),'x',b*.9)
    for s in(-1,1):
        for i in range(5): x0=x+s*(3.3+.55*i);m.quad(*[V(*q) for q in((x0,y+5,-8.6+.22*(i%2)),(x0,y-6.2,-8.5+.22*(i%2)),(x0+s*.55,y-6.2,-8.5+.22*((i+1)%2)),(x0+s*.55,y+5,-8.6+.22*((i+1)%2)))][::s],srgb('#9a3a3a')*(1 if i%2 else .8),'x')
    box(m,(6.6,7.6,-8.2),(8.6,.3,2.0),'x',srgb('#8a5a3c'));return join(static(m),put(fileira(3,5,2.5),(6.6,7.75+CH,-7.9)))
def ceu_dia(h):
    """cor do ceu e forca do dia (0 noite, 1 dia) na hora h"""
    d=float(np.clip((math.cos((h-13)/24*2*math.pi)+.25)/.6,0,1));c=srgb('#141a3c')*(1-d)+srgb('#8cc6ec')*d;p=max(0,1-abs(d-.45)/.45);return c*(1-.7*p)+srgb('#f08a48')*.7*p,d
def quarto_fundo(h=22.,mi=None):
    """a outra parede do quarto, a de quem esta de frente para a televisao: janela com o ceu da hora h, relogio e jogos"""
    c,d=ceu_dia(h);L=[_quarto_fundo()];m=M();x,y=JAN[0],JAN[1];m.quad(V(x-3.5,y-4,-10.2),V(x+3.5,y-4,-10.2),V(x+3.5,y+4,-10.2),V(x-3.5,y+4,-10.2),c,'x',v=0);q=static(m);q[2][:]=.55+.5*d;L.append(q)
    for f,r,k,e in((13,1.15,'#ffe39a',2.2),(1,.85,'#e6ecff',1.6)):   # o sol e a lua passam pela janela
        a=((h-f+12)%24-12)/7
        if abs(a)<1.1: m=M();lathe(m,[(0,r),(.05,.01)],'x',srgb(k),(x+4.2*a,y+2.4-3.6*a*a,-10.1),rot('x',90),seg=16);q=static(m);q[2][:]=e;L.append(q)
    L.append(put(join(relogio(1.9),ponteiros(h*30,(h*360 if mi is None else mi),1.9)),(6.4,15.2,-8.9)));return join(*L)
def luz_janela(h,k=1.): c,d=ceu_dia(h);w=.35+1.25*d;return (JAN[0]+1,JAN[1]+1,JAN[2]+5.5,*(k*w*(np.array(c)*.8+.25)),17)
@unico
def _radio():
    m=M();c=srgb('#3a3844');box(m,(0,1.7,0),(6.4,3.4,1.5),'x',c);box(m,(0,3.0,.78),(6.0,.6,.1),'x',srgb('#c8c2b8'));[box(m,(-2.4+.6*i,3.0,.86),(.4,.3,.1),'x',srgb(k)) for i,k in enumerate(('#d8402c','#e8a83a','#e8a83a','#5f8f7a'))];box(m,(0,1.45,.78),(1.9,1.5,.1),'x',srgb('#15141b'));[lathe(m,[(0,.34),(.08,.30)],'x',srgb('#d8d0c0'),(s*.45,1.45,.84),rot('x',90),seg=8) for s in(-1,1)]
    [box(m,(s*2.6,4.0,0),(.25,1.4,.3),'x',c*1.4) for s in(-1,1)];box(m,(0,4.7,0),(5.4,.3,.35),'x',c*1.4);lathe(m,[(0,.05),(3.4,.03)],'x',srgb('#c8c2b8'),(2.9,3.4,-.5),rot('z',-24),seg=5);return static(m)
def radio_fita(b=0.):
    """toca-fitas portatil dos anos 80, 6.4 x 5, pe em y=0. b 0..1: batida nas caixas"""
    m=M();[(lathe(m,[(0,1.15),(.14,1.05),(.02+.22*b,.55),(.10+.3*b,.01)],'x',srgb('#6a6674'),(s*2.05,1.55,.76),rot('x',90),seg=14,cols=[srgb('#c8c2b8'),srgb('#4a4654'),srgb('#8a8694')])) for s in(-1,1)];return join(_radio(),static(m))
@unico
def _globo():
    m=M();elipsoide(m,(0,0,0),(1.9,1.9,1.9),'x',srgb('#c9c6d8'),9,16);return static(m)
def globo_festa(t,k=1.):
    """globo de espelhos girando: cada espelho pisca sozinho"""
    q=_globo();n=len(q[2]);f=np.sin(np.arange(n)*2.399+t*3)**8;c=srgb('#ff9a4a')*f[:,None]*1.4+q[1]*(1-.4*f[:,None]);return put((q[0],c,2.6*f*k),(0,0,0),t*50)
@unico
def prato_vara(r=2.7):
    """prato de equilibrista, com gomos coloridos para se ver que gira"""
    m=M();n=16
    for i in range(n):
        a,b=2*math.pi*i/n,2*math.pi*(i+1)/n;P=lambda q,y,g:V(q*math.sin(g),y,q*math.cos(g));c=srgb('#c8322c' if i%2 else '#f2e6cc')
        for r0,y0,r1,y1 in((.0,0,.45,0),(.45,0,.74,.10),(.74,.10,1.,.42)): A=[P(r*r0,y0,a),P(r*r1,y1,a),P(r*r1,y1,b),P(r*r0,y0,b)];m.quad(*A,c,'x');m.quad(*A[::-1],c*.85,'x')
    return static(m)
def vareta(a,b,w=.16,cor='#b98a4a'): a,b=V(*a),V(*b);m=M();box(m,(a+b)/2,(w,np.linalg.norm(b-a),w),'x',srgb(cor),align(V(0,1,0),b-a));return static(m)
@unico
def _gota_suor():
    m=M();lathe(m,[(-.62,.05),(-.50,.34),(-.18,.52),(.16,.42),(.50,.20),(.95,.015)],'x',srgb('#8fd0ff'),seg=10,cols=[srgb(c) for c in('#5fb0ea','#7cc4f4','#98d4fa','#b8e4ff','#dcf4ff')]);return static(m)
def gota_suor(s=1.,e=.35): q=_gota_suor();return q[0]*s,q[1],np.full(len(q[2]),e)
def poca(o,r,cor='#6fb8ea',e=.25,seed=3):
    """poca rasa no chao"""
    if r<.05: return None
    g=np.random.default_rng(seed);R_=r*g.uniform(.72,1.12,14);m=M();o=V(*o);A=[o+V(R_[i]*math.sin(2*math.pi*i/14),.07,R_[i]*math.cos(2*math.pi*i/14)) for i in range(14)];[m.tri(o+V(0,.07,0),A[i],A[(i+1)%14],srgb(cor)*g.uniform(.85,1.15),'x') for i in range(14)];q=static(m);q[2][:]=e;return q
@unico
def nota_musical(i=0,cor='#ffcf6a'):
    """nota de musica acesa, 2 de altura. i par: simples, impar: dupla"""
    m=M();c=srgb(cor);X=(0,) if i%2==0 else(-.5,.6);[(elipsoide(m,(x,.25,0),(.40,.28,.2),'x',c,4,8,rot('z',20),v=0),box(m,(x+.33,1.1,0),(.11,1.7,.11),'x',c)) for x in X]
    if i%2: box(m,(.38,1.9,0),(1.2,.24,.12),'x',c,rot('z',4))
    else: box(m,(.60,1.65,0),(.60,.16,.1),'x',c,rot('z',-38))
    q=static(m);q[2][:]=1.5;return q
@unico
def _bolso(r=8.):
    m=M();d=srgb('#c9963c');lathe(m,[(-.5,r*1.02),(0,r*1.16),(.45,r*1.12),(.55,r*.99)],'x',d,(0,0,0),rot('x',90),seg=30,cap=(1,0));f=M();lathe(f,[(.2,r),(.22,.01)],'x',srgb('#efe2c0'),(0,0,0),rot('x',90),seg=30);f=static(f);f[2][:]=.75
    for i in range(12): a=i*math.pi/6;box(m,(.82*r*math.sin(a),.82*r*math.cos(a),.35),(.10*r if i%3==0 else .05*r,.22*r if i%3==0 else .13*r,.12),'x',srgb('#2b2124'),rot('z',-math.degrees(a)))
    lathe(m,[(r*1.12,r*.13),(r*1.34,r*.16),(r*1.38,r*.10)],'x',d,seg=10)
    for i in range(12): a=2*math.pi*i/12;b=2*math.pi*(i+1)/12;p,q=[V(r*.24*math.sin(g),r*1.55+r*.24*math.cos(g),0) for g in(a,b)];box(m,(p+q)/2,(.055*r,np.linalg.norm(q-p)*1.1,.055*r),'x',d,align(V(0,1,0),q-p))
    return join(static(m),f)
def relogio_bolso(g=0.,r=8.):
    """relogio de bolso, no plano z=0, de frente para +z. g: angulo do ponteiro de segundos"""
    m=M();[box(m,R@V(0,l*r/2,z),(w*r,l*r,.12),'x',srgb(c),R,(.4,1)) for R,l,w,z,c in((rot('z',-305),.45,.09,.45,'#2b2124'),(rot('z',-52),.62,.07,.55,'#2b2124'))];R=rot('z',-g);box(m,R@V(0,.33*r,.7),(.035*r,.92*r,.12),'x',srgb('#c8281e'),R);lathe(m,[(0,.07*r),(.8,.06*r)],'x',srgb('#c8281e'),(0,0,.1),rot('x',90),seg=10);return join(_bolso(r),static(m))
@unico
def papel_fake(w=4.4,h=2.7):
    """folha de papel com FAKE carimbado, frente +z, centro na origem"""
    p=slab((0,0,0),(w,h,.05),'#efe4c8',.12);q=letras('FAKE',h*.52,.05,'#c4231c',e=.35);return join(p,put(q,(0,-h*.26,.05)))
@unico
def lousa(w=9.4,h=6.8,y=8.2):
    """quadro-negro de rodinhas, frente +z, centro do quadro em (0,y,0)"""
    m=M();c=srgb('#8a5a38');box(m,(0,y,-.12),(w,h,.2),'x',srgb('#24443a'));[box(m,(0,y+s*(h/2+.2),0),(w+.8,.42,.5),'x',c) for s in(-1,1)];[box(m,(s*(w/2+.2),y,0),(.42,h+.4,.5),'x',c) for s in(-1,1)];[box(m,(s*(w/2+.2),(y-h/2)/2,0),(.36,y-h/2,.4),'x',c*.75) for s in(-1,1)];[box(m,(s*(w/2+.2),.5,0),(.4,.4,4.2),'x',c*.75) for s in(-1,1)];box(m,(0,y-h/2-.05,.5),(w*.6,.18,.7),'x',c*1.1)
    [lathe(m,[(-.16,.34),(.16,.34)],'x',srgb('#1c1a20'),(s*(w/2+.2),.34,z),rot('z',90),seg=10) for s in(-1,1) for z in(-1.9,1.9)];[box(m,(-.8+.7*i,y-h/2+.12,.55),(.5,.14,.14),'x',srgb(k)) for i,k in enumerate(('#f4efe0','#f0c860','#f4efe0'))];return static(m)
def giz(P,k=1.,o=(0,8.2,0),w=.13,cor='#f4efe0'):
    """risco de giz pelos pontos (x,y) da lousa; k: quanto ja foi desenhado. Devolve a malha e onde esta a ponta"""
    P=np.array([(x,y,0) for x,y in P],float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];s=np.linspace(0,d[-1]*min(1,max(0,k)),max(3,int(d[-1]*5*max(.02,k))));Q=np.stack([np.interp(s,d,P[:,j]) for j in range(3)],1)+V(*o)+V(0,0,.03);return (fita_luz(Q,w,cor,.62) if k>.01 else None),Q[-1]
CABECA_GIZ=[(-2.3,-2.7),(-2.4,-1.5),(-3.0,-.7),(-3.4,.3),(-3.2,1.4),(-2.5,2.2),(-1.4,2.5),(-.5,2.2),(.05,1.5),(.10,.8),(.55,.05),(.15,-.10),(.28,-.50),(.08,-.72),(.12,-1.25),(-.45,-1.55),(-.95,-1.55),(-1.0,-2.7)]
@unico
def espada_jogo(cor='#b8b6c4'):
    """espada de heroi, punho na origem, lamina para +y"""
    m=M();c=srgb(cor);lathe(m,[(-.75,.13),(.55,.13)],'x','wood',seg=6);box(m,(0,.62,0),(1.7,.24,.34),'x',srgb('#b98a3e'))
    for z in(-1,1): m.quad(*[V(*q) for q in((-.36,.7,z*.02),(.36,.7,z*.02),(.30,4.9,z*.02),(-.30,4.9,z*.02))][::z],c*(1 if z>0 else .8),'x');m.tri(*[V(*q) for q in((-.30,4.9,z*.02),(.30,4.9,z*.02),(0,5.7,0))][::z],c*1.1,'x')
    return static(m)
def anel_chao(o,r,w=.5,cor='#ffcf8a',e=1.6):
    """anel de luz rente ao chao"""
    m=M();o=V(*o);[m.quad(*[o+V(q*math.sin(a),.12,q*math.cos(a)) for q,a in((r,g),(r+w,g),(r+w,g+.18),(r,g+.18))],srgb(cor),'x') for g in np.arange(0,6.28,.1745)];return lum(static(m),e)
@unico
def gaveteiro():
    """comoda com o vao da gaveta de cima aberto (a gaveta e gaveta_()): 9 x 8 x 5.4, frente em z=0"""
    m=M();c=srgb('#8a5a3c');[box(m,(s*4.4,4,-2.7),(.35,8,5.4),'x',c) for s in(-1,1)];[box(m,(0,y,-2.7),(9.1,.35,5.4),'x',c*k) for y,k in((.2,.8),(4.35,.9),(7.95,1.2))];box(m,(0,4,-5.3),(9,8,.2),'x',c*.5);box(m,(0,2.3,-.05),(8.3,3.5,.35),'x',c*1.12);lathe(m,[(0,.30),(.35,.36),(.45,.2)],'x',srgb('#d0a24a'),(0,2.5,.12),rot('x',90),seg=9);return static(m)
@unico
def gaveta_():
    """a gaveta de cima do gaveteiro(), fechada: somar o quanto abriu em z"""
    m=M();c=srgb('#9c6a46');box(m,(0,6.15,-.05),(8.3,3.2,.35),'x',c*1.1);box(m,(0,4.75,-2.5),(8.1,.2,4.7),'x',c*.7);[box(m,(s*4.0,5.7,-2.5),(.2,1.9,4.7),'x',c*.8) for s in(-1,1)];box(m,(0,5.7,-4.8),(8.1,1.9,.2),'x',c*.7);lathe(m,[(0,.32),(.35,.38),(.45,.2)],'x',srgb('#d0a24a'),(0,6.3,.12),rot('x',90),seg=9);return static(m)
@unico
def cadeira_rodas(cor='#2f4a63'):
    """cadeira de rodas de hoje, virada para +z; o assento casa com senta() de quem usa cadeira()"""
    m=M();c=srgb(cor);f=srgb('#8f929e');k=srgb('#22222a');box(m,(0,2.55,0),(2.7,.32,2.5),'x',k*1.6);box(m,(0,4.35,-1.2),(2.7,3.3,.26),'x',k*1.6,rot('x',-6))
    def tubo(a,b,r=.09,cc=c): a,b=V(*a),V(*b);d=b-a;lathe(m,[(0,r),(np.linalg.norm(d),r)],'x',cc,a,align(V(0,1,0),d),seg=6)
    def aro(o,r,w,h,cc,n=22):
        for i in range(n): a,b=[2*math.pi*(i+j)/n for j in(0,1)];p,q=[V(*o)+V(0,r*math.cos(g),r*math.sin(g)) for g in(a,b)];box(m,(p+q)/2,(w,np.linalg.norm(q-p)*1.12,h),'x',cc,align(V(0,1,0),q-p))
    for s in(-1,1):
        x=s*1.78;aro((x,2.25,-.55),2.12,.24,.26,k);aro((x+s*.24,2.25,-.55),1.86,.08,.08,f);lathe(m,[(-.2,.26),(.2,.26)],'x',f,(x,2.25,-.55),rot('z',90),seg=8);[tubo((x,2.25,-.55),(x,2.25+2.0*math.cos(a),-.55+2.0*math.sin(a)),.025,f) for a in np.arange(0,6.28,.524)]
        aro((s*1.35,.55,2.2),.46,.22,.18,k,10);tubo((s*1.35,.6,2.2),(s*1.35,2.4,1.5));tubo((s*1.35,2.4,-1.2),(s*1.35,2.4,1.5));tubo((s*1.35,2.4,-1.2),(s*1.35,6.3,-1.62));tubo((s*1.35,6.3,-1.62),(s*1.35,6.35,-2.4),.13,k);tubo((s*1.35,2.4,1.5),(s*.95,.75,2.9));box(m,(s*.62,.62,2.95),(1.0,.14,1.0),'x',k*1.4,rot('x',-10));tubo((s*1.42,3.75,-1.2),(s*1.42,3.75,.9),.16,k*1.4);tubo((s*1.42,2.4,.9),(s*1.42,3.75,.9))
    return static(m)
@unico
def fachada_jogos():
    """loja de jogos de hoje, vista da calcada: vitrine aberta em z=0 (x de -7 a 7, y de 2.4 a 12.4), com jogos dentro, letreiro JOGOS e calcada. O fundo da loja fica em z=-9"""
    r=don.rng;m=M();p=srgb('#3c3a52');[box(m,(s*13,9,-.3),(12,26,.8),'x',p) for s in(-1,1)];box(m,(0,18.6,-.3),(14,12.4,.8),'x',p);box(m,(0,1.1,-.2),(14,2.6,1.0),'x',srgb('#6a3a30'));q=srgb('#c08a44');box(m,(0,2.5,-.6),(14.6,.3,2.2),'x',q);box(m,(0,12.5,0),(14.6,.35,1.),'x',q);[box(m,(s*7.05,7.5,0),(.35,10,1.),'x',q) for s in(-1,1)]
    for i in range(-10,11): [box(m,(i*2.4,-.2,1.4+2.4*k),(2.34,.4,2.34),'x',srgb('#5a5766')*r.uniform(.82,1.1)) for k in range(6)]
    [box(m,(x_,20.6,.2),(3.0,3.4,.3),'x',srgb('#e0a050') if x_==-10 else srgb('#20202e')) for x_ in(-10,-3.4,3.4,10)]
    box(m,(0,7,-9.2),(26,18,.4),'x',srgb('#a88a62'));box(m,(0,1.9,-5),(26,.3,9),'x',srgb('#7a5a44'));[box(m,(s*7.4,7,-4.8),(.4,14,9),'x',srgb('#8a7050')) for s in(-1,1)];[box(m,(0,y-.15,-8.2),(14,.25,1.7),'x',srgb('#6a4630')) for y in(3.6,7.2,10.8)];box(m,(0,13.1,-4.8),(15,.3,9),'x',srgb('#c9b48a'))
    L=[static(m),slab((0,14.6,.35),(9.6,2.7,.3),'#8a2a26',.15),put(letras('JOGOS',1.7,.25,'#ffe2a0',e=1.7),(0,13.75,.6))]
    for y in(3.6,7.2): L+=[put(caixa_jogo(vulto=(i+int(y))%2==0,**CAPAS[(i*2+int(y))%5]),(-5.6+2.8*i,y+CH,-8.1)) for i in range(5)]
    l=M();[box(l,(x_,12.8,-4),(3.4,.2,.6),'x',srgb('#ffe9c4')) for x_ in(-4,4)];return join(*L,lum(static(l),1.8))
@unico
def pedestal(): m=M();lathe(m,[(0,1.15),(.2,1.1),(.3,.4),(1.5,.34),(1.65,.9),(1.8,.9)],'x',srgb('#d8d2c4'),seg=12);lathe(m,[(1.8,.75),(2.3,1.0),(2.9,.95),(3.3,.4)],'x',srgb('#c9c2b2'),seg=10);return static(m)
