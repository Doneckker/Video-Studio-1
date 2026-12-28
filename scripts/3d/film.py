"""Motor dos videos 3D: fala, legendas, montagem dos quadros. uso:
  python3 scripts/3d/film.py <slug> stills 540x960 1.5 saida.png cena:0.5 ...     (quadros de teste)
  python3 scripts/3d/film.py <slug> render 1080x1920 1.5 saida.mp4 1/1   (video; 2/4 = segundo quarto; nome-da-cena = so ela)
  python3 scripts/3d/film.py <slug> fila 1080x1920 1.5   (usado pelo estudio.py: le pedidos "cena de ate saida.mp4", um por linha)
Le productions/<slug>/video3d.json (voz pronta) ou plan.json (tempos estimados).
As cenas ficam em cenas/ (um arquivo por video) e as pecas reaproveitaveis em pecas.py."""
import glob,importlib,pecas
from pecas import *
SC={};EMO={};TIT={};MOD={};DONO=None   # cena -> funcao, emocoes por frase, textos na tela, arquivo de origem; DONO = arquivo do proprio video
def carrega(slug=''):
    """junta as cenas de cenas/*.py. As do proprio video valem como estao; as dos outros entram como usa(cena)"""
    global DONO;DONO=None;[d.clear() for d in(SC,EMO,TIT,MOD)]
    dele=slug.replace('-','_');A=[os.path.basename(f)[:-3] for f in sorted(glob.glob(os.path.dirname(os.path.abspath(__file__))+'/cenas/[a-z]*.py'))]
    for n in sorted(A,key=lambda n:n==dele):
        m=importlib.import_module('cenas.'+n)
        for c,f in m.SC.items():
            SC[c]=f;MOD[c]=m;EMO.pop(c,0);TIT.pop(c,0)
            if c in getattr(m,'EMO',{}): EMO[c]=m.EMO[c]
            if hasattr(m,'titulos'): TIT[c]=m.titulos
        if n==dele: DONO=m
        P=momentos(m)
        for c,f in m.SC.items():
            if not isinstance(f,usa): PLANOS[c]=PLANOS[n.replace('_','-')+'/'+c]=dict(f=f,som=getattr(m,'EV',{}).get(c),titulos=TIT.get(c),emo=EMO.get(c),video=n.replace('_','-'),dur=P[c][0],fr=P[c][1])
    if slug:
        for c in list(SC):
            f=SC[c]
            if MOD[c] is not DONO: f=SC[c]=usa(c) if not isinstance(f,usa) else f
            if isinstance(f,usa) and (MOD[c] is DONO or f.cena==c): f.liga(c);EMO.setdefault(c,f.p['emo'] or 'neutro');q=TIT.get(c) if MOD[c] is DONO else None;TIT[c]=lambda a,*k,f=f,q=q:(q(f.titulos(a,*k),*k) if q else f.titulos(a,*k))
def momentos(m):
    """cena -> (duracao, {momento: fracao}) no video de origem: as palavras que a cena consulta com em() ou com o atalho e=em_(cena)"""
    global MOUTH;s=open(m.__file__).read();slug=m.__name__.split('.')[-1].replace('_','-');R={c:(None,{}) for c in m.SC};g=MOUTH
    try: cs,sc,ws=tempos(slug)
    except FileNotFoundError: return R
    MOUTH=g
    for c,(a,d) in zip(cs,sc):
        fr={};F=[(re.sub(r'[^\w]','',w.lower()),b-a,e-a) for w,b,e in ws if a-1e-3<=b<a+d]
        K=re.findall(rf"em\('{re.escape(c)}','([^']+)'(?:,(\d+))?(,fim=True)?\)",s)
        for b in re.split(r'\n(?=def |@)',s):   # atalho e=em_('cena'): vale so dentro da funcao que o criou
            for v in re.findall(rf"\b(\w+)=em_\('{re.escape(c)}'\)",b): K+=re.findall(rf"\b{v}\('([^']+)'(?:,(\d+))?(,(?:fim=)?True)?\)",b)
        for p,n,f in K:
            q=[w for w in F if w[0].startswith(p)]
            if q: fr[p+(f'_{n}' if int(n or 0) else '')+('_fim' if f else '')]=round(q[min(int(n or 0),len(q)-1)][2 if f else 1]/d,3)
        if c in R: R[c]=(round(d,1),dict(sorted(fr.items(),key=lambda k:k[1])))
    return R
def valida(cs,sc):
    """confere as cenas emprestadas antes de renderizar: palavra que falta e erro; ordem trocada e aviso"""
    for c,(a,D) in zip(cs,sc):
        if isinstance(SC.get(c),usa):
            L=SC[c].tempos(D)
            for (p,x),(q,y) in zip(L,L[1:]):
                if y<x+.1 and SC[c].p['fr'][q]-SC[c].p['fr'][p]>.02: print(f'AVISO {c}: "{q}" ({y:.1f}s) deveria vir depois de "{p}" ({x:.1f}s), como em "{SC[c].chave}"')
def voz(t,sc,cs,ws,mouth):
    i=max(j for j,(a,_) in enumerate(sc) if t>=a-1e-6);a,D=sc[i];F=[];ini=None
    for w,b,e in ws:
        if a-1e-3<=b<a+D:
            if ini is None: ini=b
            if re.search(r'[.!?…]$',w): F.append((ini,e));ini=None
    F=F or [(a,a+D)];n=max([0]+[j for j,(b,_) in enumerate(F) if t>=b-.12]);L=EMO.get(cs[i],'neutro').split();g=lambda j:expr(L[min(j,len(L)-1)])
    VOZ['expr']=mixe(g(max(0,n-1)),g(n),sm((t-F[n][0]+.12)/.28))
    k=t*60;j=int(k);m=(mouth[j]*(1-k+j)+mouth[min(j+1,len(mouth)-1)]*(k-j)) if mouth and j<len(mouth) else 0
    fo=0
    for w,b,e in ws:
        if b<=t<e:
            q=re.sub(r'[^a-záàâãéêíóôõúç]','',w.lower());c=q[min(len(q)-1,int((t-b)/(e-b)*len(q)))] if q else 'a';fo={'o':-.9,'ó':-.7,'ô':-1,'õ':-.8,'u':-1,'ú':-1,'i':.8,'í':.8,'e':.6,'é':.5,'ê':.6,'s':.5,'z':.5}.get(c,0)
            if c in 'mbp': m*=.25
            elif c in 'fv': m*=.5
            break
    VOZ['ab']=.6*VOZ.get('_a',0)*(abs(t-VOZ.get('_t',-9))<.05)+(.4 if abs(t-VOZ.get('_t',-9))<.05 else 1)*m;VOZ['_a']=VOZ['ab'];VOZ['forma']=.6*VOZ['forma']+.4*fo;VOZ['_t']=t
    c=int(t/2.7);h=(math.sin(c*91.7)*.5+.5)*1.9+.2;VOZ['pisca']=max(0,1-abs(t-c*2.7-h)/.075)
    b,e=F[n];am=sm((t-b)/.3)*(1-sm((t-e+.1)/.35))*(.72+.28*math.sin(t*5.2));p=n%3;GS[:]=[am*(p!=1),am*(p!=0),0];VOZ['maos']=(GS[0],GS[1])
_V0=dict(VOZ)
def descansa(): VOZ.clear();VOZ.update(_V0);GS[:]=[0,0,0]   # rosto e maos como no comeco de uma cena: a boca e suavizada de um quadro para o outro
# ---- tempos e legendas
MOUTH=None
def falas(cs,sc,ws):
    for c,(a,d) in zip(cs,sc): FALAS[c]=[(re.sub(r'[^\w]','',w.lower()),b-a,e-a) for w,b,e in ws if a-1e-3<=b<a+d]
    return cs,sc,ws
def timeline(slug): return falas(*tempos(slug))
def tempos(slug):
    P=os.path.join(ROOT,'productions',slug);cs=re.findall(r'cena3d:\s*([\w-]+)',re.sub(r'<!--.*?-->','',open(P+'/roteiro.md').read(),flags=re.S))
    v=P+'/video3d.json'
    if os.path.exists(v): d=json.load(open(v));global MOUTH;MOUTH=d.get('mouth');return cs,[(s['start'],s['duration']) for s in d['scenes']],[(w['text'],w['start'],w['end']) for w in d['words']]
    t=0;sc=[];ws=[]
    for c,s in zip(cs,json.load(open(P+'/plan.json'))['scenes']):
        t0=t;t+=.12 if t0==0 else .3
        for w in s['text'].split():
            d=.105+.042*len(w);ws.append((w,t,t+d));t+=d+(.36 if re.search(r'[.!?…]$',w) else .16 if re.search(r'[,:;]$',w) else 0)
        t+={'quarenta-e-oito':1.3,'final':1.6,'parado':.7,'pergunta':.6}.get(c,.15);sc.append((t0,t-t0))
    return cs,sc,ws
def pages(ws,sc):
    fimc=lambda t:sum(sc[si(t)]);P=[];cur=[];si=lambda t:max(i for i,(a,_) in enumerate(sc) if t>=a-1e-6)
    def fl():
        if cur: P.append(list(cur));cur.clear()
    for w in ws:
        if cur and (si(w[1])!=si(cur[0][1]) or len(cur)>=4 or sum(len(x[0])+1 for x in cur)+len(w[0])>20): fl()
        cur.append(w)
        if re.search(r'[.!?…:;]$',w[0]) or (w[0].endswith(',') and len(cur)>1): fl()
    fl();return [(p,p[0][1],min(p[-1][2]+.5,P[i+1][0][1] if i+1<len(P) else 1e9,fimc(p[0][1]))) for i,p in enumerate(P)]
def overlay(a,name,u,D,t,PG):
    im=Image.fromarray(TIT[name](a,name,u,D,t) if name in TIT else a).convert('RGBA');k=pecas.W/1080
    for p,a0,b0 in PG:
        if a0<=t<b0:
            pop=min(1,(t-a0)/.09);f=FT('AlegreyaSans-Black.ttf',84*(.88+.12*pop));W_=[w[0].upper() for w in p];cols=[(255,154,61,255) if w[1]<=t<(p[i+1][1] if i+1<len(p) else b0) else (251,243,230,255) for i,w in enumerate(p)]
            L=[[]]
            for w in W_:
                if L[-1] and f.getlength(' '.join(L[-1]+[w]))>820*k: L.append([])
                L[-1].append(w)
            text(im,L,1390,f,cols);break
    return np.array(im.convert('RGB'))
def quadros(sc,N,i):
    """quadros da cena i, com a mesma conta que o render usa para escolher a cena"""
    de=lambda j:math.ceil((sc[j][0]-1e-6)*FPS) if j<len(sc) else N
    return range(min(N,de(i)),min(N,de(i+1)))
def filma(fr,r,saida):
    """grava os quadros r. O arquivo so aparece quando o ffmpeg termina bem: nunca fica um video pela metade com o nome certo"""
    tmp=f'{saida}.{os.getpid()}.mp4';n=os.environ.get('OMP_NUM_THREADS','')
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{pecas.W}x{pecas.H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',*(['-threads',n] if n else []),tmp],stdin=subprocess.PIPE)
    try:
        try:
            for i in r: p.stdin.write(fr(i/FPS).data)
            p.stdin.close()
        except BrokenPipeError: pass   # o ffmpeg parou antes; o codigo de saida diz
        if p.wait(): raise RuntimeError(f'o ffmpeg falhou ao gravar {saida} (codigo {p.returncode})')
        os.replace(tmp,saida)
    finally:
        if p.poll() is None: p.kill();p.wait()
        if os.path.exists(tmp): os.remove(tmp)
def main():
    slug,mode=sys.argv[1:3];W,H=pecas.W,pecas.H=[int(x) for x in sys.argv[3].split('x')];pecas.SS=float(sys.argv[4]);carrega(slug);cs,sc,ws=timeline(slug);PG=pages(ws,sc);tot=sc[-1][0]+sc[-1][1]
    def fr(t):
        i=max(j for j,(a,_) in enumerate(sc) if t>=a-1e-6);u=t-sc[i][0];voz(t,sc,cs,ws,MOUTH);semente(7);return overlay(SC[cs[i]](u,sc[i][1],t),cs[i],u,sc[i][1],t,PG)
    if mode=='info': print(round(tot,2));print([(c,round(a,2),round(d,2)) for c,(a,d) in zip(cs,sc)]);return
    if mode=='stills':
        im=[]
        for q in sys.argv[6:]: c,x=q.split(':');i=cs.index(c);im.append(fr(sc[i][0]+float(x)*sc[i][1]))
        n=8;im+= [np.zeros_like(im[0])]*(-len(im)%n);cv2.imwrite(sys.argv[5],np.vstack([np.hstack(im[i:i+n]) for i in range(0,len(im),n)])[:,:,::-1]);return
    N=int(tot*FPS)
    if mode=='fila':
        for l in sys.stdin:
            c,a,b,s=l.rstrip('\n').split(' ',3);r=quadros(sc,N,cs.index(c));descansa()
            for i in r[:int(a)]: voz(i/FPS,sc,cs,ws,MOUTH)   # o rosto chega ao quadro a igual a quem desenhou a cena desde o comeco
            filma(fr,r[int(a):int(b)],s);print('@pronto',flush=True)
        return
    q=sys.argv[6]
    if '/' in q: a,b=map(int,q.split('/'));r=range(N*(a-1)//b,N*a//b)
    else: r=quadros(sc,N,cs.index(q))
    filma(fr,r,sys.argv[5])
if __name__=='__main__': main()
