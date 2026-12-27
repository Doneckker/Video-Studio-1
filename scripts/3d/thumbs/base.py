"""Base das thumbs 1080x1920: textos, faixa e simulacao dos cortes. Cada video tem um arquivo nesta pasta."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pecas
from pecas import *
CORTE=dict(shorts=(150,1770),tiktok=(240,1680))   # faixa que cada rede mostra (y)
def tela_(ss=2,esc=1.): pecas.W,pecas.H=int(1080*esc),int(1920*esc);pecas.SS=ss
def _fonte(arq,s): return ImageFont.truetype(os.path.join(ROOT,'public/fonts',arq),int(s))
def _cabe(txt,larg,mx,cinzel=False):
    s=mx
    while s>10:
        f=_fonte('Cinzel-Variable.ttf' if cinzel else 'AlegreyaSans-Black.ttf',s)
        if cinzel: f.set_variation_by_axes([900])
        if f.getlength(txt)<=larg: return f
        s-=2
def letreiro(im,txt,cy,larg,mx,c0,c1,cinzel=False,st=10,gira=0,halo=None,alto=1.):
    """texto com degrade c0 (em cima) -> c1, contorno escuro e sombra; alto estica na vertical. Devolve a imagem e a caixa (x0,y0,x1,y1)"""
    k=pecas.W/1080;W_,H_=im.size;f=_cabe(txt,larg*k,mx*k,cinzel);sw=int(st*k)
    def camada(sw,dy=0): m=Image.new('L',(W_,H_),0);ImageDraw.Draw(m).text((W_/2,cy*k+dy),txt,font=f,fill=255,anchor='mm',stroke_width=sw,stroke_fill=255);m=m.transform(m.size,Image.AFFINE,(1,0,0,0,1/alto,cy*k*(1-1/alto)),Image.BICUBIC) if alto!=1 else m;return m.rotate(gira,Image.BICUBIC,center=(W_/2,cy*k)) if gira else m
    a=np.asarray(im.convert('RGB'),np.float32);s=np.asarray(camada(sw,10*k),np.float32)/255;s=np.maximum(s,cv2.GaussianBlur(s,(0,0),16*k)*.9)[...,None]*.85;a=a*(1-s)
    o=camada(sw);m=np.asarray(camada(0),np.float32)/255;b=o.getbbox()
    if halo: g=cv2.GaussianBlur(m,(0,0),34*k)[...,None];a=a+(255-a)*np.clip(g*.75*np.array(halo),0,1)
    oo=np.asarray(o,np.float32)[...,None]/255;a=a*(1-oo)+np.array([16,4,4])*oo;q=np.clip((np.arange(H_)-b[1])/(b[3]-b[1]),0,1)[:,None,None]
    c=np.array(c0,float)*(1-q)+np.array(c1,float)*q;a=a*(1-m[...,None])+c*m[...,None];return Image.fromarray(np.clip(a,0,255).astype(np.uint8)),b
def faixa(im,linhas,cy,mx=92,gira=-2.,alt=1.18,cor=((206,26,30),(140,10,18))):
    """faixa vermelha de ponta a ponta, com fios dourados. linhas: uma ou duas"""
    k=pecas.W/1080;f=min((_cabe(l,900*k,mx*k) for l in linhas),key=lambda f:f.size);h=f.size*alt;hh=h*len(linhas)*.92+26*k;mg=int(80*k);L=Image.new('RGBA',(im.width+2*mg,im.height),(0,0,0,0));d=ImageDraw.Draw(L);y=cy*k-hh/2;cx=L.width/2   # mais larga que a imagem, para o giro nao abrir fresta na borda
    d.rectangle((0,y+14*k,L.width,y+hh+14*k),fill=(0,0,0,120))
    for i in range(int(hh)): q=i/hh;d.rectangle((0,y+i,L.width,y+i+1),fill=tuple(int(a*(1-q)+b*q) for a,b in zip(*cor))+(255,))
    for yy in(y+7*k,y+hh-11*k): d.rectangle((0,yy,L.width,yy+4*k),fill=(255,190,84,255))
    for i,l in enumerate(linhas):
        yy=y+hh/2+(i-(len(linhas)-1)/2)*h*.86;d.text((cx+2*k,yy+5*k),l,font=f,fill=(50,0,4,220),anchor='mm');d.text((cx,yy),l,font=f,fill=(255,244,226,255),anchor='mm')
    L=L.rotate(gira,Image.BICUBIC,center=(cx,cy*k)).crop((mg,0,mg+im.width,im.height));im=im.convert('RGBA');im.alpha_composite(L);return im.convert('RGB')
def simula(arqs,saida):
    """arqs: {'shorts':png,'tiktok':png}. Mostra a imagem inteira com as linhas do corte, a imagem cortada e a miniatura do celular"""
    P=[]
    for r,a in arqs.items():
        im=Image.open(a).convert('RGB');assert im.size==(1080,1920),im.size;y0,y1=CORTE[r];g=im.copy();d=ImageDraw.Draw(g,'RGBA');d.rectangle((0,0,1080,y0),fill=(255,0,80,110));d.rectangle((0,y1,1080,1920),fill=(255,0,80,110))
        c=im.crop((0,y0,1080,y1));P+=[g,c,c.resize((270,(y1-y0)//4),Image.LANCZOS)]
    S=Image.new('RGB',(sum(p.width for p in P)+30*(len(P)+1),1980),(90,90,96));x=30
    for p in P: S.paste(p,(x,30));x+=p.width+30
    S.resize((S.width//2,S.height//2),Image.LANCZOS).save(saida)
