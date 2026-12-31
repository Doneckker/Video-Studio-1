"""O que as thumbs de uma cena so (mente:drama, chute, porta) tem em comum: a letra de cartaz, em Anton e Cinzel, e a ajuda para compor direto em pixels"""
import contextlib
from cine import *
from luz import TEX
from titulo import letra,deg,FIM
from base import _fonte
def _no_quadro(q,x,y,z):
    """ponto do mundo que cai no pixel (x,y) de 1080x1920, a z de distancia da camera q"""
    f=q['at']-q['eye'];f=f/np.linalg.norm(f);r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f);a=math.radians(q['gira']);r,u=r*math.cos(a)+u*math.sin(a),u*math.cos(a)-r*math.sin(a);fl=960/math.tan(math.radians(q['fov'])/2);return q['eye']+f*z+r*(x-540)*z/fl+u*(960-y)*z/fl
def _l_(a,dx,dy,dz,c,k,al,tam=1.): c=srgb(c);c=c/c.max()*k;return (a[0]+dx,a[1]+dy,a[2]+dz,*c,al,tam)
@contextlib.contextmanager
def nariz_do_video():
    """o nariz original de don.py no lugar do redondo de boneco.py, so enquanto esta cena monta o boneco"""
    don.posed({},t=0) if 'b' not in don._c else None;T,C,J=don._c['b'][:3];c=T.mean(1);i=(J=='head')&(C[:,0]>9*C[:,1])&(np.abs(c[:,0])<.12)&(c[:,1]>7.7)&(c[:,2]>1)
    boneco.nariz_();velho=boneco._g['nariz_'];boneco._g['nariz_']=(T[i],C[i],T[i],np.full(int(i.sum()),TEX['pele'],np.int8))
    try: yield
    finally: boneco._g['nariz_']=velho
def _cartaz(linhas,f):
    """letra de cartaz de cinema, so desta thumb: a linha forte em Anton (alta e pesada, le de longe) e as de contexto em Cinzel. Medidas em 1080x1920"""
    topo,forte,base=linhas;AN,CZ='Anton-Regular.ttf','Cinzel-Variable.ttf'
    def cabe(arq,nome,t,larg,cap):
        g=_fonte(arq,400)
        if g.getname()[0]!=nome: raise SystemExit(f'{arq} abriu como {g.getname()[0]}')
        b=g.getbbox(t,anchor='ls');h=-g.getbbox('H',anchor='ls')[1];k=pecas.W/1080;s=min(larg/(b[2]-b[0]),cap/h);return _fonte(arq,400*s*k),h*s
    def faz(im,R):
        k=pecas.W/1080;F,cf=cabe(AN,'Anton',forte,965,215);al=min(1.22,212/cf);cf*=al;T,ct=cabe(CZ,'Cinzel',topo,850,82);B,cb=cabe(CZ,'Cinzel',base,850,82);y=FIM[f]-12-(ct+40+cf+48+cb)
        a=np.asarray(im.convert('RGB'),np.float32).copy();yy=np.arange(a.shape[0],dtype=np.float32)/k;s=deg(y-265,y-15,yy)*.93;a=a*(1-s[:,None,None])+np.array([9,5,10],np.float32)*s[:,None,None]*.6;C={}
        C['topo']=letra(a,topo,540,y+ct/2,T,1.,'claro',k,6,4,1);y+=ct+40;C['forte']=letra(a,forte,540,y+cf/2,F,al,'ouro',k,9,12,2);y+=cf+48;C['base']=letra(a,base,540,y+cb/2,B,1.,'claro',k,6,4,3);return Image.fromarray(np.clip(a,0,255).astype(np.uint8)),C
    return faz
