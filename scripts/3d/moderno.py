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
