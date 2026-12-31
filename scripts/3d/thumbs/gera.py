"""Gera as thumbs de um video. uso, na raiz do projeto:
    python3 scripts/3d/thumbs/gera.py <video> <pasta de saida> [--estilo cine,drama,humor,minimo] [--formato shorts,tiktok] [--previa]
<video>: arquivo desta pasta com ESTILOS (ex.: colar). --previa: 1/3 do tamanho, em segundos, para acertar pose e enquadramento."""
import sys,os,time,argparse,importlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cine import *
def faz(mod,estilo,formato,saida,esc=1.,spp=36):
    t0=time.time();tela_(1,esc);D=mod.ESTILOS[estilo](formato);c=D['cam'];E=D['luz'];foco=float(np.dot(D['foco']-c['eye'],(c['at']-c['eye'])/np.linalg.norm(c['at']-c['eye'])))
    R=render_luz(D['pecas'],pecas.W,pecas.H,c['eye'],c['at'],c['fov'],E['luzes'],E.get('sol'),E['ceu'],D['fundo'],spp,2,D.get('abertura',0),foco,c.get('gira',0));R['lente']=(D.get('abertura',0),foco);im,tx=D['textos'](D['revela'](R),R)
    os.makedirs(saida,exist_ok=True);a=f'{saida}/{estilo}-{formato}.png';im.save(a);mais=(confere_frase(D['frase'],D['assunto'],getattr(mod,'TITULO',None)) if 'frase' in D else [])+(confere_corpo(R,D['W'],D.get('maos',('R','L'))) if 'W' in D else []);confere(estilo,formato,tx,R,D.get('rostos',()),D.get('objetos',{}),mais);print(f'  {a}  {time.time()-t0:.0f}s');return a
def folha(arqs,saida,alt=900):
    """todas lado a lado, ja com o corte da rede, e embaixo no tamanho da grade do celular"""
    I=[(a,f,Image.open(a).convert('RGB')) for a,f in arqs];C=[im.crop((0,int(CORTE[f][0]*im.height/1920),im.width,int(CORTE[f][1]*im.height/1920))) for _,f,im in I];g=[c.resize((int(c.width*alt/c.height),alt),Image.LANCZOS) for c in C];m=[c.resize((120,int(120*c.height/c.width)),Image.LANCZOS) for c in C]
    S=Image.new('RGB',(sum(x.width+16 for x in g)+16,alt+230),(24,24,28));x=16
    for a,b in zip(g,m): S.paste(a,(x,16));S.paste(b,(x+(a.width-120)//2,alt+34));x+=a.width+16
    S.save(saida)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);p.add_argument('video');p.add_argument('saida');p.add_argument('--estilo');p.add_argument('--formato',default='shorts,tiktok');p.add_argument('--previa',action='store_true');o=p.parse_args()
    m=importlib.import_module(o.video);A=[]
    for e in(o.estilo.split(',') if o.estilo else m.ESTILOS):
        for f in o.formato.split(','): A.append((faz(m,e,f,o.saida,1/3 if o.previa else 1.,24 if o.previa else 36),f))
    folha(A,o.saida+'/comparacao.png',700 if o.previa else 900)
