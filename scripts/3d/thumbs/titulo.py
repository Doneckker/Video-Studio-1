"""A frase da thumb: tres linhas que contam o assunto (de quem ou do que se fala, o que aconteceu, onde), com a do meio em destaque.
So as fontes do projeto (TEMAS, em base.py). Nada de fonte trocada sem aviso: confere_fontes para o trabalho se o arquivo, o peso ou um acento faltar."""
import os,re,math,unicodedata,numpy as np,cv2,pecas
from PIL import Image,ImageDraw,ImageFont
from base import TEMAS,_fonte,ROOT
from cenario import ruido,fbm,deg
V=lambda *a:np.array(a,float)
hx=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],np.float32)
FIM=dict(shorts=1722,tiktok=1632)   # ultima linha (y) que o bloco pode ocupar em cada rede; dentro de LIVRE, em cine.py
FOLGA=1.   # espaco para o acento da linha forte. Com menos, o til encosta na linha de cima e vira cedilha (ATACA lido como ATACA com cedilha)
FAMILIA={'Cinzel-Variable.ttf':'Cinzel','AlegreyaSans-Black.ttf':'Alegreya Sans','ProtestRevolution-Regular.ttf':'Protest Revolution','PottaOne-Regular.ttf':'Potta One'}
def confere_fontes(textos,tema='medieval'):
    """abre as fontes do tema de verdade e confere familia, peso e cada letra. Erro aqui para a thumb: melhor que sair com outra letra"""
    for arq in TEMAS[tema][:2]:
        p=os.path.join(ROOT,'public/fonts',arq)
        if not os.path.exists(p): raise SystemExit(f'fonte do projeto nao encontrada: {p}')
        f=_fonte(arq,80);nome=f.getname()[0]
        if not nome.startswith(FAMILIA.get(arq,nome)): raise SystemExit(f'{arq} abriu como {nome}')
        if 'Variable' in arq:
            q=ImageFont.truetype(p,80);q.set_variation_by_axes([400])
            if f.getlength('DARK SOULS')<=q.getlength('DARK SOULS'): raise SystemExit(f'{arq}: o peso 900 nao foi aplicado')
        def ver(c): m=Image.new('L',(150,170),0);ImageDraw.Draw(m).text((20,120),c,font=f,fill=255,anchor='ls');return m
        falta=ver('\U0010fffe').tobytes()
        for c in sorted(set(''.join(textos))-{' ','*'}):
            m=ver(c)
            if not m.getbbox() or m.tobytes()==falta: raise SystemExit(f'{arq} nao tem a letra {c!r}')
    return True
# ---------- frase
VAGAS=('inutil','fake','mentira','serio','nada','chocante','incrivel','absurdo','bizarro','impossivel','segredo','misterio','verdade','o que','por que','como assim','voce nao vai acreditar','ninguem esperava','olha isso','inacreditavel','insano','surreal')
_s=lambda t:re.sub(r'[^a-z0-9 ]','',unicodedata.normalize('NFD',t.lower()).encode('ascii','ignore').decode()).strip()
def confere_frase(linhas,assunto,titulo=None):
    """avisos sobre a frase: precisa dizer do que se trata (uma das palavras de assunto), ser curta e nao ser uma palavra vaga sozinha. assunto: nomes que o publico reconhece, ex. ('Dark Souls','colar')"""
    L=[l for l in linhas if l];t=_s(' '.join(L));n=len(t.split());A=[]
    if _s(t) in VAGAS or (n<=2 and any(_s(v) in t for v in VAGAS)): A.append(f'frase generica: "{" ".join(L)}". Dizer quem ou o que, e o que aconteceu')
    if not any(re.search(rf'\b{re.escape(_s(a))}\b',t) for a in assunto): A.append(f'a frase nao diz o assunto. Falta uma destas: {", ".join(assunto)}')
    if n<4: A.append(f'frase com {n} palavras: curta demais para dar o contexto')
    if n>9: A.append(f'frase com {n} palavras: longa demais para ler de passagem (ate 9)')
    for l in L:
        if len(l)>17: A.append(f'linha longa, a letra fica pequena: "{l}" ({len(l)} letras, ate 17)')
    if titulo and _s(titulo)==t: A.append('a frase repete o titulo inteiro')
    return A
# ---------- letra com volume
def _mascara(txt,f,alto,k):
    x0,y0,x1,y1=f.getbbox(txt,anchor='ls');g=int(24*k)+4;m=Image.new('L',(x1-x0+2*g,y1-y0+2*g),0);ImageDraw.Draw(m).text((g-x0,g-y0),txt,font=f,fill=255,anchor='ls');c=f.getbbox('H',anchor='ls')
    if alto!=1: m=m.resize((m.width,int(m.height*alto)),Image.LANCZOS)
    return np.asarray(m,np.float32)/255,g,int(g*alto),(-c[1])*alto
def _pinta(a,m,x,y,cor):
    """cor (h,w,3) ou (3,) por cima da imagem a, com a mascara m no canto (x,y)"""
    H,W=a.shape[:2];h,w=m.shape;x,y=int(round(x)),int(round(y));x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return
    q=m[y0-y:y1-y,x0-x:x1-x,None];c=cor[y0-y:y1-y,x0-x:x1-x] if getattr(cor,'ndim',1)==3 else cor;a[y0:y1,x0:x1]=a[y0:y1,x0:x1]*(1-q)+c*q
def _cresce(m,r):
    if r<=0: return m
    d=cv2.distanceTransform((m<.5).astype(np.uint8),cv2.DIST_L2,5);return np.maximum(m,np.clip(r-d+.5,0,1))
TONS=dict(claro=('#fff8e6','#f3d9a8','#b98246','#fffdf4'),ouro=('#ffe98f','#f5a81c','#8f4606','#fff7cf'),vermelho=('#ff7a5a','#c3151c','#5a060a','#ffd9c4'))   # luz, meio, sombra do relevo, brilho
def letra(a,txt,cx,cy,f,alto,tom,k,borda=9.,fundo=9.,seed=1):
    """uma linha com relevo: face em metal envelhecido, chanfro que pega luz de cima, borda escura e sombra. Devolve a caixa da tinta (px de 1080)"""
    m,gx,gy,cap=_mascara(txt,f,alto,k);h,w=m.shape;x,y=cx*k-w/2,cy*k-h/2;c0,c1,c2,c3=[hx(t) for t in TONS[tom]];b=_cresce(m,borda*k);fu=int(fundo*k)
    for i in range(1,fu+1): b=np.maximum(b,np.roll(_cresce(m,borda*k),i,0)) if i==1 or i==fu or i%3==0 else b
    sb=cv2.GaussianBlur(np.pad(b,int(40*k)),(0,0),13*k);_pinta(a,np.clip(sb*1.15,0,1)*.80,x-40*k,y-40*k+9*k,hx('#050203'));_pinta(a,b,x,y,hx('#170806'))
    lado=np.zeros_like(m)
    for i in range(1,fu+1): lado=np.maximum(lado,np.roll(m,i,0))
    _pinta(a,lado,x,y,c2*.55)
    e=max(2.,min(.075*cap,9*k));d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5);r=np.sin(np.clip(d/e,0,1)*math.pi/2)*e;r=cv2.GaussianBlur(r,(0,0),max(.6,.7*k));gy_,gx_=np.gradient(r);nz=1/np.sqrt(gx_**2+gy_**2+1);lu=(gx_*.42+gy_*.80)*nz   # luz vinda de cima e da esquerda
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32);t=np.clip((yy-gy)/max(1.,h-2*gy),0,1);ve=fbm(xx/(46*k)+seed*3,yy/(46*k),seed,4);gr=ruido(xx/(1.8*k+.3),yy/(1.8*k+.3),seed+7);C=c0*(1-t[...,None])+c1*t[...,None];C=C*(.86+.22*ve+.09*(gr-.5))[...,None]
    s=np.clip(-lu,0,1)[...,None];l=np.clip(lu,0,1)[...,None];C=C*(1-.80*s)+c2*.80*s;C=C*(1-.75*l)+c3*.75*l;_pinta(a,m,x,y,np.clip(C,0,255));return (int((x+gx-borda*k)/k),int((y+gy-borda*k)/k),int((x+w-gx+borda*k)/k),int((y+h-gy+(borda+fundo)*k)/k))
def pincelada(a,x0,y0,x1,y1,k,cor=('#c8141c','#74070d'),seed=2):
    """faixa vermelha de tinta seca, com as pontas rasgadas. Coordenadas de 1080"""
    H,W=a.shape[:2];o=int(max(0,(y0-30)*k));h=int(min(H,(y1+30)*k))-o;Y,X=np.mgrid[0:h,0:W].astype(np.float32);Y=(Y+o)/k;X=X/k
    dy=8*(fbm(X/90+seed,X*0+1.5,seed,3)-.5);v=(Y-y0-dy)/(y1-y0);b=np.minimum(Y-(y0+dy),(y1+dy*.6)-Y);r1=fbm(Y/17+3,Y*0+seed,seed+3,4);r2=fbm(Y/17+31,Y*0+seed,seed+5,4);es=(r1-.5)*96+(ruido(Y/4.,Y*0,seed+8)-.5)*22;di=(r2-.5)*96+(ruido(Y/4.,Y*0,seed+9)-.5)*22
    d=np.minimum(X-(x0+es),(x1+di)-X);fio=fbm(X/150,Y/5.2,seed+11,3);seco=deg(.40,.62,fio);m=np.clip(b/1.6+.5,0,1)*np.clip(d/2+.5,0,1);bd=1-np.clip(d/130,0,1);m=m*(1-np.clip(bd*1.25-.25,0,1)*(1-seco));m=m*(1-.5*np.clip(1-b/9,0,1)*(1-seco))
    c=hx(cor[0])*(1-np.clip(v,0,1)[...,None])+hx(cor[1])*np.clip(v,0,1)[...,None];c=c*(.70+.60*fio)[...,None];s=cv2.GaussianBlur(m,(0,0),12*k)*.6;_pinta(a,s,0,o+8*k,hx('#060102'));_pinta(a,m*.97,0,o,np.clip(c,0,255))
def _gota(cx,cy,l,h,vira=0.,n=60):
    t=np.linspace(0,1,n);w=l*np.sin(math.pi*t**.62)**1.25;y=cy-h*t;x=vira*h*np.sin(t*math.pi*1.1)*t;return np.concatenate([np.stack([cx+x-w,y],1),np.stack([cx+x+w,y],1)[::-1]])
def enfeite(a,cx,cy,larg,k):
    """dois fios de ouro que afinam para fora e a chama do canal no meio"""
    H,W=a.shape[:2];S=4;y0,y1=int((cy-64)*k),int((cy+34)*k);m=lambda P:(lambda q:(cv2.fillPoly(q,[np.round((P*k-V(0,y0))*S*16).astype(np.int32)],255,cv2.LINE_AA,4),cv2.resize(q,(W,y1-y0),interpolation=cv2.INTER_AREA).astype(np.float32)/255)[1])(np.zeros(((y1-y0)*S,W*S),np.uint8));L=[]
    for s in(-1,1):
        i=cx+s*50;f=cx+s*larg/2;L.append((m(np.array([[i,cy-2.6],[f,cy],[i,cy+2.6]])),'#f2b84b'));L.append((m(np.array([[i-s*4,cy],[i+s*11,cy-7],[i+s*26,cy],[i+s*11,cy+7]])),'#ffd77a'))
    T=[(_gota(cx,cy+16,19,64,.05),'#e2500c'),(_gota(cx-11,cy+16,10,38,-.18),'#e2500c'),(_gota(cx+12,cy+16,9,32,.20),'#e2500c'),(_gota(cx+1,cy+15,13,45,.05),'#ff9a1e'),(_gota(cx+1,cy+14,7.5,26,.04),'#ffe38a')];L+=[(m(P),c) for P,c in T];g=cv2.GaussianBlur(np.max([q for q,_ in L[4:]],0),(0,0),13*k);_pinta(a,g*.55,0,y0,hx('#ff7a1a'))
    for q,c in L: _pinta(a,np.clip(cv2.GaussianBlur(q,(0,0),2.2*k)*1.2,0,1)*.6,0,y0+2*k,hx('#0a0303'))
    for q,c in L: _pinta(a,q,0,y0,hx(c))
def titulo(im,topo,forte,base,formato,tema='medieval',faixa=True,fio=True,escuro=.80,tom='ouro',cx=540,y1=None,cabe=1.):
    """monta a frase na base da imagem. topo e base: contexto, em claro; forte: o acontecimento, em destaque. As medidas saem do tamanho das palavras:
    a linha forte ocupa a largura toda e as outras ficam menores. Devolve a imagem e as caixas de cada linha"""
    confere_fontes([topo or '',forte,base or ''],tema);k=pecas.W/1080;arq=TEMAS[tema][0];y1=y1 or FIM[formato]
    def cabe_(t,larg,cap,estica=1.):
        g=_fonte(arq,400);b=g.getbbox(t,anchor='ls');f=_fonte(arq,max(10,min(cap*k*400/-g.getbbox('H',anchor='ls')[1],larg*k*400/(b[2]-b[0]))))
        c=-f.getbbox('H',anchor='ls')[1]/k;return f,c,min(estica,max(1.,cap/c))
    F,cf,al=cabe_(forte,972*cabe,168,1.24);cf*=al;T=cabe_(topo,850*cabe,min(92,cf*.66)) if topo else None;B=cabe_(base,930*cabe,min(112,cf*.80)) if base else None;ac=lambda t:.30 if any(unicodedata.combining(c) for c in unicodedata.normalize('NFD',t)) and t else 0.   # acento em cima pede folga
    vao=30;alt=(T[1]+vao+ac(forte)*cf*FOLGA if T else 0)+cf+(vao+16+B[1]+ac(base)*B[1]*.6 if B else 0)+(82 if fio else 0);y=y1-alt;a=np.asarray(im.convert('RGB'),np.float32).copy();H,W=a.shape[:2];t0=y-(ac(topo)*T[1] if T else 0)
    yy=np.arange(H,dtype=np.float32)/k;s=deg(t0-230,t0+90,yy)*escuro;a=a*(1-s[:,None,None])+hx('#0b0405')*s[:,None,None]*.55;C={}
    if T: C['topo']=letra(a,topo,cx,y+T[1]/2-_desce(topo,T[0],k),T[0],1.,'claro',k,7,5,1);y+=T[1]+vao+ac(forte)*cf*FOLGA
    w=F.getlength(forte)/k
    if faixa: pincelada(a,max(-20,cx-w/2-46),y-20,min(1100,cx+w/2+46),y+cf+22,k)
    C['forte']=letra(a,forte,cx,y+cf/2-_desce(forte,F,k)*al,F,al,tom,k,10,11,2);y+=cf
    if B: y+=vao+16+ac(base)*B[1]*.6;C['base']=letra(a,base,cx,y+B[1]/2-_desce(base,B[0],k),B[0],1.,'claro',k,8,7,3);y+=B[1]
    if fio: enfeite(a,cx,y+66,760,k)
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8)),C
def _desce(t,f,k):
    """diferenca entre o meio da tinta (com acento e cedilha) e o meio das maiusculas"""
    x0,y0,x1,y1=f.getbbox(t,anchor='ls');c=f.getbbox('H',anchor='ls');return ((c[1]+c[3])/2-(y0+y1)/2)/k
def selo(im,txt,formato,tema='medieval',mx=58):
    """nome do jogo no alto, pequeno. So quando a frase nao diz o jogo"""
    confere_fontes([txt],tema);k=pecas.W/1080;f=_fonte(TEMAS[tema][0],int(mx*k*1.35));a=np.asarray(im.convert('RGB'),np.float32).copy();y=dict(shorts=236,tiktok=330)[formato];H=a.shape[0];yy=np.arange(H,dtype=np.float32)/k;s=(1-deg(y-10,y+190,yy))*.55;a=a*(1-s[:,None,None]);b=letra(a,txt,540,y,f,1.,'claro',k,7,5,5);return Image.fromarray(np.clip(a,0,255).astype(np.uint8)),b
