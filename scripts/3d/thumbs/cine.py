"""Direcao das thumbs: personagem pronto para o close, esquemas de luz, planos de camera, revelacao da imagem, textos e conferencia.
Usa o render de luz.py e os textos de base.py. Cada video tem um arquivo com as composicoes (ver colar.py); quem gera e gera.py."""
import contextlib,base,don,pecas
from base import *
from base import _fonte,_cabe
from luz import peca,junta,render_luz,na_tela,arredonda
import boneco
from cenario import ceu_noite,castelo,muralha,torre,pedra,chao_pedra,labareda,fagulhas,bruma
from titulo import titulo,selo,confere_frase,confere_fontes
V=lambda *a:np.array(a,float)
LIVRE=dict(shorts=(190,1730),tiktok=(285,1640))   # onde texto, rosto e objeto precisam ficar (y): o corte de cada rede com folga
# ---------- personagem
def donecker_t(pose,face='neutro',move=(0,0,0),yaw=0,t=.7,grupo=0,**k):
    """o Donecker do projeto, pronto para o close (boneco.py): a malha preparada e as juntas (para achar o rosto e as maos)"""
    return boneco.monta(pose,face,move,yaw,t,grupo,**k)
def ponto(W,j,p): return W[j][0]@V(*p)+W[j][1]   # ponto do corpo (na pose de repouso) -> mundo
def rosto_de(W): return ponto(W,'head',(0,8.15,1.1))
def rosto_caixa(W): return [ponto(W,'head',p) for p in((-1.15,8.75,.9),(1.15,8.75,.9),(-1.0,7.0,.9),(1.0,7.0,.9))]
# ---------- luz. Cada esquema devolve luzes (x,y,z,r,g,b,alcance,tamanho), o ceu e a revelacao. a = para onde a cena olha (o rosto)
def _l(a,dx,dy,dz,c,k,al,tam): c=srgb(c);c=c/c.max()*k;return (a[0]+dx,a[1]+dy,a[2]+dz,*c,al,tam)
def esquema(nome,a,lado=1,cor=None):
    """lado: 1 luz principal vindo da direita da tela, -1 da esquerda. cor: troca a cor da luz de recorte"""
    s=lado
    if nome=='fogueira': return dict(luzes=[_l(a,4.5*s,-1.5,7,'#ffb060',4.6,7,1.3),_l(a,-6*s,5,7,'#8fa8ff',1.0,8,2.5),_l(a,-5*s,3.5,-5,cor or '#ff7a28',11,6,.9),_l(a,5.5*s,4.5,-5.5,'#ffb35c',8,6,.9)],ceu=((.075,.045,.035),(.07,.075,.13)))
    if nome=='misterio': return dict(luzes=[_l(a,6.5*s,3.5,5,'#7f9cff',1.1,7,1.8),_l(a,-5.5*s,3,-4.5,cor or '#5f8cff',10,6,.8),_l(a,5.5*s,3.5,-5,'#ff8a3c',5,6,.8)],ceu=((.02,.018,.022),(.03,.036,.065)))
    if nome=='epico': return dict(luzes=[_l(a,5*s,5,8,'#ffd9a0',2.7,8,1.3),_l(a,-7*s,0,6,'#ff7a3a',1.2,7,2.),_l(a,-4.5*s,5,-6,cor or '#ffb04a',15,7,.9),_l(a,5*s,3,-6,cor or '#ff7a28',13,7,.9)],ceu=((.09,.05,.04),(.10,.09,.15)))
    if nome=='humor': return dict(luzes=[_l(a,4.5*s,5,8.5,'#fff0d8',3.1,8,2.2),_l(a,-6.5*s,2.5,7,'#ffc58a',1.0,8,2.6),_l(a,-5*s,4,-5,cor or '#ffd23c',9,6,1.),_l(a,5.5*s,4,-5,cor or '#ff9a30',9,6,1.)],ceu=((.10,.075,.06),(.13,.12,.15)))
    if nome=='terror': return dict(luzes=[_l(a,1.2*s,-4.2,4.2,'#ff8a3a',5.2,4.5,.7),_l(a,-6*s,3.5,-4.5,cor or '#ff2a1c',13,6,.8),_l(a,6*s,4,-5,cor or '#ff2a1c',7,6,.8)],ceu=((.03,.015,.015),(.018,.02,.04)))
    if nome=='limpo': return dict(luzes=[_l(a,5*s,5,8,'#ffe8c8',3.4,8,1.8),_l(a,-6*s,3,7,'#ffb890',.9,8,2.6),_l(a,-5*s,4,-5,cor or '#ffcf80',10,6,.9)],ceu=((.06,.045,.045),(.09,.08,.11)))
    if nome=='brasa': return dict(luzes=[_l(a,4.2*s,.8,7,'#ffcf9c',4.4,7,1.3),_l(a,-6*s,3,7,'#93abff',.75,8,2.6),_l(a,-5*s,3.2,-4.6,cor or '#ffa258',8,6,.9),_l(a,5.5*s,5,-5,'#b4c6ff',5,6,1.)],ceu=((.035,.022,.018),(.045,.055,.10)))   # noite com luz de fogueira
    raise KeyError(nome)
# ---------- camera
def plano(alvo,nome='medio',yaw=0,**k):
    """camera em volta do alvo. close: o rosto manda; medio: a acao; baixo: de baixo para cima, heroico; detalhe: o objeto na frente. yaw: graus em volta. k ajusta dist, alt, fov, gira"""
    d=dict(close=dict(dist=10.5,alt=.2,fov=30),medio=dict(dist=15.5,alt=.6,fov=36),baixo=dict(dist=12.,alt=-4.6,fov=46),detalhe=dict(dist=7.5,alt=.4,fov=44))[nome];d.update(k);a=math.radians(yaw);at=V(*alvo)
    return dict(eye=at+V(d['dist']*math.sin(a),d['alt'],d['dist']*math.cos(a)),at=at,fov=d['fov'],gira=d.get('gira',0))
# ---------- revelacao (tudo em luz linear, antes de virar imagem)
def _bl(a,s):
    k=max(1,int(s/3));h,w=a.shape[:2];q=cv2.GaussianBlur(cv2.resize(a,(max(2,w//k),max(2,h//k)),interpolation=cv2.INTER_AREA),(0,0),s/k);return cv2.resize(q,(w,h),interpolation=cv2.INTER_LINEAR)
def feixes(R,p,forca=.6,cor='#ffc46a',n=9,alcance=.62,seed=3,atras=(0,)):
    """raios de luz saindo de um ponto do mundo; os grupos em atras tapam os raios"""
    x,y,_=na_tela(R['cam'],p);h,w=R['z'].shape;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);dx,dy=xx-x,yy-y;r=np.hypot(dx,dy)/w;a=np.arctan2(dy,dx);g=np.random.default_rng(seed);s=np.zeros_like(r)
    for i in range(n): c=g.uniform(-math.pi,math.pi);l=g.uniform(.05,.16);d=np.abs((a-c+math.pi)%(2*math.pi)-math.pi);s+=np.exp(-(d/l)**2)*g.uniform(.5,1)
    v=s*np.exp(-r/alcance)*np.clip(r/.10,0,1)*forca+np.exp(-(r/.16)**2)*forca*.7;m=1-np.clip(R['mask'][...,list(atras)].sum(2),0,1)*.93 if len(atras) else 1.;return (v*m)[...,None]*srgb(cor)
def lente_lisa(R):
    """tira o chiado do que esta fora de foco: borra de leve, so entre pontos igualmente desfocados. Devolve a cor e quanto se ve do ceu"""
    c=np.dstack([R['cor'],R['vazio']]).astype(np.float32);ap,fd=R.get('lente',(0,1))
    if ap:
        va=R['vazio'];z=np.maximum((R['z']-400*va)/np.maximum(1-va,.02),.5);q=(R['cam']['fl']*ap*np.abs(z-fd)/(z*fd)*(1-va)).astype(np.float32);e=5.*c.shape[1]/1080
        q=np.where(va>.02,cv2.GaussianBlur(q,(0,0),e)/np.maximum(cv2.GaussianBlur((1-va).astype(np.float32),(0,0),e),1e-2),q)*(cv2.GaussianBlur((1-va).astype(np.float32),(0,0),e)>.01)   # a beira do ceu borra junto com o que esta na frente dele
        for s in(2.,4.5,9.):
            s=s*c.shape[1]/1080;w=np.clip((q-1.7*s)/(1.2*s),0,1).astype(np.float32)
            if w.max()>0: b=cv2.GaussianBlur(c*w[...,None],(0,0),s)/np.maximum(cv2.GaussianBlur(w,(0,0),s),1e-3)[...,None];c=c*(1-w[...,None])+b*w[...,None]
    return c[...,:3],c[...,3:]
def revela(R,expo=1.,brilho=.55,nevoa=None,soma=None,ceu=None,sat=1.14,vinheta=.5,contraste=1.06,centro=(.5,.45),tinta=None,matiz=.62):
    """nevoa: (cor, comeco, fim, forca) pela distancia; soma: luz extra (feixes, labareda, fagulhas); ceu: imagem do fundo (ceu_noite), que entra onde nao ha malha; tinta: (cor das sombras, cor das luzes, quanto)"""
    c,va=lente_lisa(R);h,w=c.shape[:2];z=(R['z'][...,None]-400*va)/np.maximum(1-va,.02) if ceu is not None else R['z'][...,None]
    if nevoa: k=np.clip((z-nevoa[1])/(nevoa[2]-nevoa[1]),0,1)*nevoa[3]*(1-va if ceu is not None else 1);c=c*(1-k)+srgb(nevoa[0])*k
    if ceu is not None: c=c+ceu*va
    if soma is not None: c=c+soma
    c=c*expo;q=np.minimum(np.maximum(c-.85,0),6);c=c+brilho*(.55*_bl(q,w/110)+.32*_bl(q,w/32)+.16*_bl(q,w/10))
    filme=lambda c:c*(2.51*c+.10)/(c*(2.43*c+.59)+.14)   # curva de filme: segura as luzes e da corpo as sombras
    m=np.maximum(c.max(2,keepdims=True),1e-5);c=(1-matiz)*filme(c)+matiz*c*(filme(m)/m)   # matiz: quanto a luz forte guarda a cor (sem isso a pele laranja estoura em amarelo)
    c=np.clip(c,0,1)**(1/2.2);c=np.clip((c-.45)*contraste+.45,0,1);l=(c@V(.3,.59,.11).astype(np.float32))[...,None];c=l+(c-l)*sat
    if tinta: a,b=[V(*[int(t[i:i+2],16)/255 for i in(1,3,5)]) for t in tinta[:2]];c=c*(1-tinta[2])+(c*(a*(1-l)+b*l)*2)*tinta[2]
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32);d=np.hypot((xx/w-centro[0])/.80,(yy/h-centro[1])/.78);c=c*(1-vinheta*np.clip(d-.42,0,1)[...,None]**1.4)
    b=cv2.GaussianBlur(c.astype(np.float32),(0,0),w/900);c=np.clip(c+(c-b)*.55,0,1);return Image.fromarray((c*255+.5).astype(np.uint8))
# ---------- textos
def palavra(im,txt,cx,cy,larg,mx,tema='medieval',c0='#fff6d8',c1='#ffab30',st=9,fundo=16,gira=0.,cor_fundo='#8e1016',R=None,atras=(),halo=.55,centro_h=True):
    """palavra grande com volume (lado escuro que desce) e contorno. atras: grupos do render que passam na frente das letras. Devolve a imagem e a caixa da tinta"""
    k=pecas.W/1080;W_,H_=im.size;arq,_,gr=TEMAS[tema];f=_cabe(txt,larg*k,mx*k,arq);g=int(f.size*gr);x0,y0,x1,y1=f.getbbox(txt,anchor='ls');px=cx*k-(x0+x1)/2;py=cy*k-(y0+y1)/2
    def cam_(e,dy=0):
        m=Image.new('L',(W_,H_),0);ImageDraw.Draw(m).text((px,py+dy),txt,font=f,fill=255,anchor='ls',stroke_width=g+int(e*k),stroke_fill=255);m=m.rotate(gira,Image.BICUBIC,center=(cx*k,cy*k)) if gira else m;return np.asarray(m,np.float32)/255
    face=cam_(0);bor=cam_(st);lado=np.zeros_like(face);le=np.zeros_like(face)
    for i in range(1,int(fundo*k)+1): lado=np.maximum(lado,np.roll(face if False else cam_(st*.35),i,0)) if i%2 or i==int(fundo*k) else lado
    le=np.maximum(bor,np.roll(bor,int(fundo*k),0));le=np.maximum(le,cv2.morphologyEx(le,cv2.MORPH_CLOSE,np.ones((max(3,int(fundo*k)),3),np.uint8)));a=np.asarray(im.convert('RGB'),np.float32);b=Image.fromarray((le*255).astype(np.uint8)).getbbox()
    V3=lambda h:V(*[int(h[i:i+2],16) for i in(1,3,5)]).astype(np.float32);liv=1-np.clip(R['mask'][...,list(atras)].sum(2),0,1)[...,None] if R is not None and len(atras) else 1.
    s=np.clip(cv2.GaussianBlur(np.roll(le,int(16*k),0),(0,0),20*k)*1.25,0,1)[...,None]*halo*liv;a=a*(1-s)
    for m,c in((le,V3('#160609')),(lado,V3(cor_fundo))): m=m[...,None]*liv;a=a*(1-m)+c*m
    yy=np.clip((np.arange(H_)-b[1])/max(1,b[3]-b[1]-fundo*k),0,1)[:,None,None].astype(np.float32);cc=V3(c0)*(1-yy)+V3(c1)*yy;br=np.clip(face-np.roll(face,int(5*k),0),0,1)[...,None];cc=cc+(255-cc)*br*.75;m=face[...,None]*liv;a=a*(1-m)+cc*m
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8)),tuple(int(v/k) for v in b)
def etiqueta(im,txt,cx,cy,mx=74,tema='medieval',gira=-2.,cor=('#d8161e','#8c0812'),letra='#fff8ea',destaque='#ffd23c',larg=940,folga=(34,16),ponta=26):
    """frase curta numa fita com pontas cortadas, do tamanho do texto. *palavra* sai em destaque"""
    k=pecas.W/1080;arq=TEMAS[tema][1];pal=[(p.strip('*'),p.startswith('*')) for p in txt.split(' ')];cru=' '.join(p for p,_ in pal);f=_cabe(cru,(larg-2*folga[0]-2*ponta)*k,mx*k,arq);sp=f.getlength(' ')*1.25;w=sum(f.getlength(p) for p,_ in pal)+sp*(len(pal)-1);h=f.size*.80
    W_,H_=im.size;x0=cx*k-w/2-folga[0]*k;x1=cx*k+w/2+folga[0]*k;y0=cy*k-h/2-folga[1]*k;y1=cy*k+h/2+folga[1]*k;q=ponta*k;P=[(x0-q,y0),(x1+q*.55,y0),(x1+q,y1),(x0-q*.35,y1)]
    L=Image.new('RGBA',im.size,(0,0,0,0));S=Image.new('L',im.size,0);ImageDraw.Draw(S).polygon([(a,b+12*k) for a,b in P],fill=200);d=ImageDraw.Draw(L);d.polygon([(a+(-1 if a<cx*k else 1)*8*k,b+(-1 if b<cy*k else 1)*7*k) for a,b in P],fill='#1a0508');d.polygon(P,fill=cor[1]);d.polygon([(P[0][0]+3*k,P[0][1]),(P[1][0]-1*k,P[1][1]),((P[1][0]+P[2][0])/2,cy*k+h*.28),((P[0][0]+P[3][0])/2,cy*k+h*.28)],fill=cor[0]);x=cx*k-w/2
    for p,e in pal: d.text((x+2*k,cy*k+5*k),p,font=f,fill=(50,0,6,235),anchor='lm',stroke_width=int(2*k),stroke_fill=(50,0,6,235));d.text((x,cy*k),p,font=f,fill=destaque if e else letra,anchor='lm');x+=f.getlength(p)+sp
    ro=lambda m:m.rotate(gira,Image.BICUBIC,center=(cx*k,cy*k));s=np.asarray(ro(S).filter(ImageFilter.GaussianBlur(9*k)),np.float32)[...,None]/255*.65;a=Image.fromarray((np.asarray(im.convert('RGB'),np.float32)*(1-s)).astype(np.uint8)).convert('RGBA');L=ro(L);a.alpha_composite(L);b=L.getbbox();return a.convert('RGB'),tuple(int(v/k) for v in b)
def frase(linhas,f,**k):
    """as tres linhas da thumb (contexto, acontecimento, contexto), prontas para 'textos'"""
    return lambda im,R:titulo(im,*linhas,f,**k)
# ---------- conferencia
def corpo(R,W,mao=('R','L')):
    """o que se ve do Donecker: barba (parte visivel) e pontas dos dedos de cada mao. mao: as que a composicao mostra"""
    h,w=R['z'].shape;za=(R['z']-400*R['vazio'])/np.maximum(1-R['vazio'],.02)
    def ve(p,f): x,y,z=na_tela(R['cam'],p);i,j=int(round(y)),int(round(x));return 0<=i<h and 0<=j<w and abs(za[max(0,i-1):i+2,max(0,j-1):j+2]-z).min()<f
    A,b=W['head'];return dict(barba=float(np.mean([ve(A@p+b,.45) for p in boneco.PONTOS_BARBA()])),dedos={n:sum(ve(p,.30) for p in boneco.pontas_dedos(W,n)) for n in mao})
def confere_corpo(R,W,mao=('R','L')):
    """avisa barba escondida e mao aberta com dedo sumido. Dedo dobrado pode ficar atras da mao; dedo esticado, nao"""
    A=[];q=corpo(R,W,mao)
    if q['barba']<.45: A.append(f"barba escondida: so {q['barba']:.0%} a vista")
    for n,d in q['dedos'].items():
        if W['maos'][n][:8].mean()<40 and d<5: A.append(f'mao {n} aberta com {d} dedos a vista: mudar a pose ou o enquadramento')
        elif d==4: A.append(f'mao {n} com 4 dedos a vista: parece mao de quatro dedos. Mostrar o polegar ou mudar a pose')
    print(f"  barba {q['barba']:.0%} a vista; dedos a vista: "+(', '.join(f'{n} {d}' for n,d in q['dedos'].items()) or 'sem mao na cena'));return A
def confere(nome,formato,textos,R=None,rostos=(),objetos=(),mais=()):
    """avisa o que sai da area livre, o que cobre um rosto e rosto pequeno demais. textos: {nome: caixa}; rostos: listas de pontos do mundo; objetos: {nome: ponto}"""
    A_=list(mais);y0,y1=LIVRE[formato];k=pecas.W/1080
    for n,b in textos.items():
        if b[1]<y0 or b[3]>y1: A_.append(f'texto {n} sai da area livre: y {b[1]}..{b[3]}, permitido {y0}..{y1}')
        if b[0]<24 or b[2]>1056: A_.append(f'texto {n} encosta na lateral: x {b[0]}..{b[2]}')
        if b[3]-b[1]<44: A_.append(f'texto {n} pequeno demais para o celular')
    for i,P in enumerate(rostos):
        q=np.array([na_tela(R['cam'],p)[:2] for p in P])/k;c=(*q.min(0),*q.max(0))
        if c[1]<y0 or c[3]>y1 or c[0]<0 or c[2]>1080: A_.append(f'rosto {i+1} cortado: {[int(v) for v in c]}')
        if c[2]-c[0]<250: A_.append(f'rosto {i+1} pequeno: {int(c[2]-c[0])} px de largura')
        for n,b in textos.items():
            ix=min(c[2],b[2])-max(c[0],b[0]);iy=min(c[3],b[3])-max(c[1],b[1])
            if ix>0 and iy>.06*(c[3]-c[1]): A_.append(f'texto {n} cobre o rosto {i+1}')
    for n,p in dict(objetos).items():
        x,y,_=na_tela(R['cam'],p);x/=k;y/=k
        if not(40<x<1040 and y0<y<y1): A_.append(f'objeto {n} fora da area livre: {int(x)},{int(y)}')
        for m,b in textos.items():
            if b[0]<x<b[2] and b[1]<y<b[3]: A_.append(f'texto {m} cobre o objeto {n}')
    print(f'{nome} {formato}:','ok' if not A_ else '');[print('  AVISO',a) for a in A_];return A_
from PIL import ImageFilter
