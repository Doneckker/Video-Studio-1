"""Junta video + narracao (se existir) + trilha + efeitos. uso: mix.py <slug> video.mp4 saida.mp4
O som de cada video fica no arquivo dele em cenas/: EV (efeitos por cena), curvas (volumes) e CORTE. Sons novos em sons.py."""
import sys,os,subprocess,re,numpy as np,film
from concurrent.futures import ThreadPoolExecutor
R=48000;A=film.ROOT+'/public/audio/'
def padrao(S,tot): return [(0,.42)],[(0,.35)],[],1.5   # trilha e fogueira baixas do comeco ao fim
_l={}
def le(p):
    if p not in _l: _l[p]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(R),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)
    return _l[p]
def curva(p,n): x=np.arange(0,n,64)/R;g=np.interp(x,*zip(*p));return np.repeat(g,64)[:n,None]
def mistura(slug,camadas=None):
    """devolve o audio pronto (n,2); camadas: dict opcional que recebe voz, fundo e efeitos separados"""
    film.carrega(slug);cs,sc,ws=film.timeline(slug);M=film.DONO;tot=sc[-1][0]+sc[-1][1];n=int(tot*R);S=dict(zip(cs,sc));narr=os.path.join(film.ROOT,'public/productions',slug,'voice/narracao.wav');nv=os.path.exists(narr);voz,fun,efe=(np.zeros((n,2)) for _ in range(3))
    def poe(alvo,x,t,v):
        i=int(t*R)
        if i<0: x=x[-i:];i=0
        k=min(len(x),n-i)
        if k>0: alvo[i:i+k]+=x[:k]*v
    if not nv and os.path.exists(narr[:-3]+'mp3'): sys.exit('falta o narracao.wav: rode align.py com o narracao.mp3 (o estudio.py faz isso sozinho)')
    f_=lambda c:film.SC[c] if isinstance(film.SC[c],film.usa) and c not in getattr(M,'EV',{}) else None;EV={c:list((f_(c).som if f_(c) else getattr(film.MOD[c],'EV',{}).get(c,lambda d:[]))(d)) for c,(a,d) in S.items()}   # efeitos de cada cena
    with ThreadPoolExecutor(8) as ex: list(ex.map(le,dict.fromkeys(([narr] if nv else [])+[A+f'music/{m}.mp3' for m in('trilha-fogueira-sombria','fogueira-ambiente')]+[f'{A}sfx/{e[0]}.wav' for L in EV.values() for e in L])))   # cada arquivo abre um ffmpeg: abre varios ao mesmo tempo
    if nv: poe(voz,le(narr),0,1)
    tr,fo,pi,fim=getattr(M,'curvas',padrao)(S,tot);laco=lambda x:np.tile(x,(n//len(x)+1,1))[:n]
    fun+=laco(le(A+'music/trilha-fogueira-sombria.mp3'))*curva(tr,n)*(.62 if nv else 1.4)+laco(le(A+'music/fogueira-ambiente.mp3'))*curva(fo,n)*.75
    for a,b,v in pi:
        x=le(A+'music/piano-das-cinzas.mp3')[:int((b-a)*R)].copy();len(x)>(b-a-.5)*R or print(f'VER   piano: o trecho de {a:.1f}s a {b:.1f}s pede {b-a:.1f}s e a musica tem {len(x)/R:.1f}s; depois disso fica sem piano');q=min(len(x),int((1.6 if b-a>5 else .07)*R));x[-q:]*=np.linspace(1,0,q)[:,None]**2;poe(fun,x*(curva(v,len(x)) if isinstance(v,list) else v),a,1)   # v: um volume, ou [(segundos desde o comeco do piano, volume), ...]
    for i,(c,(a,d)) in enumerate(S.items()):
        L=EV[c];v=getattr(M,'CORTE',0)
        if i and v: L=L+[('whoosh',0,v)]
        for s,t,v,*k in L:   # 4o valor opcional: corta o som depois de tantos segundos, com saida suave
            x=le(f'{A}sfx/{s}.wav')
            if k: x=x[:int(k[0]*R)].copy();q=min(len(x),int(.25*R));x[-q:]*=np.linspace(1,0,q)[:,None]
            poe(efe,x,a+t,v*(.55 if nv else 1))
    if nv:   # fundo e efeitos abaixam um pouco enquanto ele fala
        e=np.abs(voz).max(1);j=int(.02*R);e=np.array([e[k:k+j].max() for k in range(0,n,j)])>.03;e=np.convolve(e,np.ones(9)/9,'same');g=1-.38*np.repeat(e,j)[:n,None];fun*=g;efe*=1-.6*(1-g)
    if camadas is not None: camadas.update(voz=voz,fundo=fun,efeitos=efe)
    x=voz+fun+efe;f=min(n,int(fim*R));x[-f:]*=np.linspace(1,0,f)[:,None];return x,tot
def lufs(x):
    r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ac','2','-ar',str(R),'-i','-','-af','ebur128','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode();return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1])
if __name__=='__main__':
    slug,vid,out=sys.argv[1:4];tmp=f'{out}.{os.getpid()}.mp4';x,tot=mistura(slug);x=x*10**((-14.5-lufs(x))/20)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',vid,'-f','f32le','-ac','2','-ar',str(R),'-i','-','-map','0:v','-map','1:a','-af','alimiter=limit=.84:level=false:attack=3:release=60','-c:v','copy','-c:a','aac','-ar',str(R),'-b:a','256k','-t',str(tot),'-movflags','+faststart',tmp],input=x.astype(np.float32).tobytes(),check=True);os.replace(tmp,out);print(out,f'{tot:.2f}s',lufs(le(out)),'LUFS')
