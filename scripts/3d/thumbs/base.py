"""Base das thumbs 1080x1920: textos, faixa e simulacao dos cortes. Cada video tem um arquivo nesta pasta."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pecas
from pecas import *
CORTE=dict(shorts=(150,1770),tiktok=(240,1680))   # faixa que cada rede mostra (y)
def tela_(ss=2,esc=1.): pecas.W,pecas.H=int(1080*esc),int(1920*esc);pecas.SS=ss
# letra de cada tema: (palavra grande e nome do jogo, frase da faixa, quanto engrossar). Tema novo: baixar a fonte livre (OFL) em public/fonts com a licenca
TEMAS=dict(japao=('ProtestRevolution-Regular.ttf','PottaOne-Regular.ttf',.018),medieval=('Cinzel-Variable.ttf','AlegreyaSans-Black.ttf',0))
def _fonte(arq,s):
    f=ImageFont.truetype(os.path.join(ROOT,'public/fonts',arq),int(s))
    if 'Variable' in arq: f.set_variation_by_axes([900])
    return f
def _cabe(txt,larg,mx,arq):
    s=mx
    while s>10 and _fonte(arq,s).getlength(txt)>larg: s-=2
    return _fonte(arq,s)
def letreiro(im,txt,cy,larg,mx,tema,c0=(255,255,250),c1=(255,196,84),st=12,gira=0,alto=1.,borda=None,halo=None):
    """palavra na letra do tema: degrade c0 -> c1, contorno escuro, segunda borda colorida e brilho. alto estica na vertical. Devolve a imagem e a caixa da tinta"""
    k=pecas.W/1080;W_,H_=im.size;arq,_,gr=TEMAS[tema];f=_cabe(txt,larg*k,mx*k,arq);g=int(f.size*gr);x0,y0,x1,y1=f.getbbox(txt,anchor='ls');px,py=W_/2-(x0+x1)/2,cy*k-(y0+y1)/2
    def cam_(e):
        m=Image.new('L',(W_,H_),0);ImageDraw.Draw(m).text((px,py),txt,font=f,fill=255,anchor='ls',stroke_width=g+int(e*k),stroke_fill=255)
        a=np.array(m);n_,l_,st_,_c=cv2.connectedComponentsWithStats((a<128).astype(np.uint8));fu=[i for i in range(1,n_) if st_[i,4]<(f.size*.05)**2];a[np.isin(l_,fu)]=255;m=Image.fromarray(cv2.max(a,cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((max(1,int(f.size*.012)),)*2,np.uint8))))   # tapa os furinhos da pincelada e deixa a borda aspera
        if alto!=1: m=m.transform(m.size,Image.AFFINE,(1,0,0,0,1/alto,cy*k*(1-1/alto)),Image.BICUBIC)
        return m.rotate(gira,Image.BICUBIC,center=(W_/2,cy*k)) if gira else m
    n=lambda m:np.asarray(m,np.float32)[...,None]/255;a=np.asarray(im.convert('RGB'),np.float32);fora=cam_(st+(12 if borda else 0));b=fora.getbbox();bl=lambda m,r:cv2.GaussianBlur(m[...,0],(0,0),r*k)[...,None]
    if halo: h=np.clip(bl(n(fora),46)*1.1,0,1);a=a*(1-h*.55)+np.array(halo,float)*h*.55
    s=np.roll(n(fora),int(14*k),0);s=np.maximum(s,bl(s,14)*.9)*.8;a=a*(1-s)
    if borda: q=n(fora);a=a*(1-q)+np.array(borda,float)*q
    q=n(cam_(st));a=a*(1-q)+np.array([14,5,8])*q;t=np.clip((np.arange(H_)-b[1])/(b[3]-b[1]),0,1)[:,None,None];q=n(cam_(0));a=a*(1-q)+(np.array(c0,float)*(1-t)+np.array(c1,float)*t)*q
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8)),b
def faixa(im,linhas,cy,tema,mx=92,gira=-2.,alt=1.2,cor=((214,22,28),(138,6,16)),seco=0.):
    """faixa vermelha de ponta a ponta. seco 0..1: bordas de pincelada em vez de retas"""
    k=pecas.W/1080;arq=TEMAS[tema][1];f=min((_cabe(l,930*k,mx*k,arq) for l in linhas),key=lambda f:f.size);h=f.size*alt;hh=h*len(linhas)*.92+34*k;mg=int(80*k);W_=im.width+2*mg;cx=W_/2;y=cy*k-hh/2;yy_,xx=np.mgrid[0:im.height,0:W_].astype(np.float32)
    r=np.random.default_rng(11);on=lambda n,am:np.interp(np.arange(W_),np.linspace(0,W_,n),r.uniform(-am,am,n));e0=(on(9,10)+on(60,5)+on(300,3))*seco*k;e1=(on(9,10)+on(60,5)+on(300,3))*seco*k
    m=np.clip(np.minimum(yy_-(y+e0),(y+hh+e1)-yy_)+.5,0,1);q=np.clip((yy_-y)/hh,0,1)[...,None]
    if seco: fio_=cv2.resize(r.random((im.height//max(1,int(5*k))+1,14)).astype(np.float32),(W_,im.height),interpolation=cv2.INTER_CUBIC);bd=np.clip(1-np.minimum(yy_-y,y+hh-yy_)/(24*k),0,1);m=m*(1-np.clip((fio_-.62)*5,0,1)*bd*seco)
    c=np.array(cor[0],float)*(1-q)+np.array(cor[1],float)*q;L=np.concatenate([c,m[...,None]*255],2)
    if not seco:
        for yy in(y+7*k,y+hh-11*k): L[int(yy):int(yy+4*k),:,:3]=(255,190,84)
    s=cv2.GaussianBlur(np.roll(m,int(14*k),0),(0,0),7*k)*.6;S=Image.fromarray(np.concatenate([np.zeros_like(c),s[...,None]*255],2).astype(np.uint8),'RGBA');S.alpha_composite(Image.fromarray(L.astype(np.uint8),'RGBA'));d=ImageDraw.Draw(S)
    for i,l in enumerate(linhas):
        yy=y+hh/2+(i-(len(linhas)-1)/2)*h*.88;d.text((cx+2*k,yy+6*k),l,font=f,fill=(40,0,4,230),anchor='mm',stroke_width=int(3*k),stroke_fill=(40,0,4,230));d.text((cx,yy),l,font=f,fill=(255,250,236,255),anchor='mm')
    S=S.rotate(gira,Image.BICUBIC,center=(cx,cy*k)).crop((mg,0,mg+im.width,im.height));im=im.convert('RGBA');im.alpha_composite(S);return im.convert('RGB')
def raios(o,r,c0='#ff9a14',c1='#c2330a',n=18,e=1.2,gira=5):
    """leque de raios atras da cena, aceso; o = centro"""
    m=M();A=[2*math.pi*i/(2*n)+math.radians(gira) for i in range(2*n+1)];q=lambda a:np.array(o,float)+[r*math.cos(a),r*math.sin(a),0]
    for i in range(2*n): m.tri(np.array(o,float),q(A[i]),q(A[i+1]),srgb(c1 if i%2 else c0),'x')
    return lum(static(m),e)
def silhueta(q,eye,at,fov,tapa):
    """mascara 0..1 de uma malha, vista pela mesma camera; tapa: o que fica na frente ou esconde (o chao)"""
    im=render(np.concatenate([q[0],tapa[0]]),np.concatenate([np.ones_like(q[1]),tapa[1]*0]),np.concatenate([np.full(len(q[2]),6.),tapa[2]*0]),pecas.W,pecas.H,np.array(eye,float),np.array(at,float),fov,sunc=(0,0,0,0),amb=((0,0,0),(0,0,0)),fog=((0,0,0),0,(0,0,0),0),ss=pecas.SS,bloom=0);return np.clip(np.asarray(im,np.float32).max(2)/160,0,1)
def contorno(im,m,larg=9,cor=(255,246,224),sombra=.55):
    """contorno claro de adesivo em volta de quem importa, com sombra atras: separa do fundo no tamanho do celular"""
    k=pecas.W/1080;d=cv2.distanceTransform((m<.5).astype(np.uint8),cv2.DIST_L2,5);n=np.clip(larg*k-d+.5,0,1)*(1-m);s=cv2.GaussianBlur(np.maximum(n,m),(0,0),26*k)*(1-np.maximum(n,m))*sombra;a=np.asarray(im,np.float32)*(1-s[...,None]);n=n[...,None];return (a*(1-n)+np.array(cor,float)*n).clip(0,255).astype(np.uint8)
def simula(arqs,saida):
    """arqs: {'shorts':png,'tiktok':png}. Mostra a imagem inteira com as linhas do corte, a imagem cortada e a miniatura do celular"""
    P=[]
    for r,a in arqs.items():
        im=Image.open(a).convert('RGB');assert im.size==(1080,1920),im.size;y0,y1=CORTE[r];g=im.copy();d=ImageDraw.Draw(g,'RGBA');d.rectangle((0,0,1080,y0),fill=(255,0,80,110));d.rectangle((0,y1,1080,1920),fill=(255,0,80,110))
        c=im.crop((0,y0,1080,y1));P+=[g,c,c.resize((270,(y1-y0)//4),Image.LANCZOS)]
    S=Image.new('RGB',(sum(p.width for p in P)+30*(len(P)+1),1980),(90,90,96));x=30
    for p in P: S.paste(p,(x,30));x+=p.width+30
    S.resize((S.width//2,S.height//2),Image.LANCZOS).save(saida)
