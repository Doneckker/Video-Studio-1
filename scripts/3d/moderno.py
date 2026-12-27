"""Coisas do mundo real, para quando a fala sai do universo do jogo: loja, midia, jogador em casa, internet. Desenho generico, sem marca. Fotos em catalogo.png.
Ja existiam em outros arquivos: controle() (objetos.py), sala_tv(m) (pecas.py), quadro_tv(f,w,h) (gigantes.py) e escritorio() (lugares.py)."""
from duelo import *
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
