"""Junta video + narracao (se existir) + trilha + efeitos. uso: mix.py <slug> video.mp4 saida.mp4
Efeitos: EV[cena] = lambda d: [(som, instante dentro da cena, volume)]; use em(cena, palavra) para casar com a fala.
AUTO[slug] = curvas de volume (tempo, ganho) da trilha, da fogueira e do piano. Sons novos em sons.py."""
import sys,os,subprocess,re,numpy as np,film
from film import em
R=48000;A=film.ROOT+'/public/audio/'
EV={  # quarenta e oito horas / fogueira
 'mensagem':lambda d:[('blade',d*.82,.9)],'tela':lambda d:[('impact',d*.8,.7)],'motivo':lambda d:[('ember-pop',d*.55,1)],
 'quarenta-e-oito':lambda d:[('whoosh',.25,1),('impact',.85,1.3),('blade',.80,.9),('riser',d-1.9,.8),('impact',d-.08,1.4)],
 'contador':lambda d:[('impact',d*.8*((i+.18)/9)**1.25,.55) for i in range(9)]+[('impact',d*.8,1.2)]}
def _soma(d):
    g=[em('soma','troca')-.32,em('soma','estilo')-.75,em('soma','luta')-.22];f=g[1:]+[d];t1=em('soma','terceiro');al=em('soma','alimentou');L=[('3d/sobe',t1-.05,.8),('3d/ruir',t1-.1,.5),('3d/olho',al-.5,.5)]
    for i,(a,b) in enumerate(zip(g,f)): h=a+min(b-a,1.15)*.5;L+=[('whoosh',h-.38,.9),(('blade','blade','3d/explode')[i],h-.06,(.9,.8,1.)[i]),('impact',h,(.7,.8,.9)[i])]
    return L
EV.update({  # voce virou lenha
 'lenha':lambda d:[('3d/sobe',0,.55),('riser',.22,.55),('3d/explode',1.27,1.25),('impact',1.30,.9),('3d/apaga',em('lenha','venceu')+.10,.7),('impact',em('lenha','lenha')-.02,1.15),('3d/sobe',em('lenha','lenha')-.10,.8)],
 'festa':lambda d:[('3d/apaga',.05,.5),('3d/sobe',em('festa','acendi')+.22,.95),('3d/vento',em('festa','fiquei')+.6,.30),('3d/olho',em('festa','fogo')-.25,.35),('3d/sobe',em('festa','fogo')-.05,1.0)],
 'faisca':lambda d:[('whoosh',em('faisca','começo')-.55,.7),('3d/vento',.4,.42),('ember-pop',em('faisca','nasceu')-.05,1.2),('3d/sobe',em('faisca','nasceu')-.05,.9),('3d/explode',em('faisca','nasceu')+.12,.45),('3d/coroa',em('faisca','virou'),.35),('3d/olho',em('faisca','virou')-.1,.45)],
 'reino':lambda d:[('whoosh',.25,.5),('3d/sobe',em('reino','fogo')-.1,.6),('3d/ruir',em('reino','fogo')+.1,1.0),('impact',em('reino','ergueu')+.35,.5),('ember-pop',em('reino','ele',1)+.05,.9),('ember-pop',em('reino','ele',1)+.35,.7),('3d/apaga',em('reino','ele',1)+.55,1.1),('impact',em('reino','ele',1)+.67,.6)],
 'medo-do-rei':lambda d:[('3d/olho',em('medo-do-rei','porque')-.2,.55),('impact',em('medo-do-rei','nossa'),.7),('whoosh',em('medo-do-rei','então')-.3,.5),('riser',em('medo-do-rei','lenha')-1.15,.6),('3d/explode',em('medo-do-rei','lenha')-.10,1.1)],
 'mil-anos':lambda d:[('3d/sobe',em('mil-anos','voltou')-.1,.8),('whoosh',em('mil-anos','ficou')-.1,.5),('3d/ruir',em('mil-anos','ficou')+.25,.85),('3d/vento',.2,.25),('impact',d-.55,.8)],
 'proxima':lambda d:[('3d/apaga',.35,.6),('3d/olho',em('proxima','maldição')-.2,.5),('3d/racha',em('proxima','levanta')-.05,.55),('whoosh',em('proxima','fogo')-.45,.5),('ember-pop',em('proxima','você'),.8)],
 'profecia':lambda d:[('3d/coroa',.35,.22),('riser',em('profecia','rei')-1.05,.30),('3d/coroa',em('profecia','rei')+.05,.75),('3d/sobe',em('profecia','bonito')+.1,.45),('whoosh',em('profecia','preço')-.30,.7),('3d/sobe',em('profecia','preço')+.2,.7)],
 'outra-voz':lambda d:[('whoosh',.02,.9),('riser',.05,.5),('impact',1.13,1.2),('3d/ruir',1.15,.35),('3d/olho',em('outra-voz','outra')-.15,.95),('3d/apaga',em('outra-voz','apagaram')-.05,.6),('3d/corrente',em('outra-voz','planos')-.50,.95)],
 'cinzas':lambda d:[('3d/porta',.15,.85),('3d/vento',1.4,.35)],
 'espelho':lambda d:[('3d/sobe',em('espelho','futuro')-.62,1.0),('3d/sobe',em('espelho','esperando',fim=True)-.18,.8)],
 'escolha':lambda d:[('3d/sobe',em('escolha','acender')-.1,.9),('whoosh',em('escolha','ou')-.35,.5),('3d/vento',em('escolha','ou')-.2,.45),('3d/olho',em('escolha','jogo')-.2,.35)],
 'soma':_soma,
 'chapeu':lambda d:[('3d/racha',.45,.9),('riser',em('chapeu','tem')-1.15,.45),('3d/racha',em('chapeu','tem')-.12,1.),('3d/explode',em('chapeu','tem')-.08,.8)],
 'todo-mundo':lambda d:[('3d/vento',.1,.35)]+[('ember-pop',x,.45) for x in(.9,1.7,2.6,3.3)]+[('3d/sobe',em('todo-mundo','tentando')+.2,.35)],
 'coragem':lambda d:[('3d/apaga',em('coragem','deixar')+.1,.8),('3d/coroa',em('coragem','descobrir')+.1,.30)],
 'volta':lambda d:[('3d/apaga',em('volta','derrotei')+.25,.6),('3d/queda',em('volta','derrotei')+.73,.55),('3d/coracao',em('volta','estendi')+.05,.9),('3d/coracao',em('volta','estendi')+1.0,1.1)],
 'fogo-ou-escuro':lambda d:[('3d/sobe',em('fogo-ou-escuro','acende')-.05,.7),('3d/apaga',em('fogo-ou-escuro','vai'),.6),('riser',d-1.12,.35),('3d/sobe',em('fogo-ou-escuro','embaixo',fim=True)+.08,.75)]})
def auto(slug,S,tot):
    """curvas de volume: trilha, fogueira, piano -> [(t,ganho)], e entradas do piano [(inicio, fim)]"""
    if slug=='dark-souls-lenha':
        a=lambda c,*k,**q:S[c][0]+em(c,*k,**q);mu,fe,vo,pp=a('cinzas','música')-.12,sum(S['espelho']),S['volta'][0],a('volta','parou')+.02;f=lambda c:S[c][0];z=a('reino','ele',1)+.65
        tr=[(0,.0),(1.25,.10),(1.4,.62),(5.6,.5),(z,.5),(z+.08,.10),(f('medo-do-rei')+.3,.5),(f('cinzas'),.5),(mu-1.6,.30),(mu-.2,0),(fe+.2,0),(fe+2.2,.42),(f('soma'),.5),(f('soma')+1.5,.70),(sum(S['chapeu'])-.2,.66),(f('todo-mundo')+1,.38),(f('volta')-3,.34),(f('volta')-.3,0),(tot,0)]
        fo=[(0,1.5),(5.5,1.),(f('festa')+.75,.10),(a('festa','acendi')+.2,.10),(a('festa','acendi')+.5,.8),(f('faisca')-.05,.9),(f('faisca'),.02),(a('faisca','nasceu'),.02),(a('faisca','nasceu')+.6,.8),(z,.7),(z+.1,.08),(a('medo-do-rei','então'),.45),(a('medo-do-rei','lenha'),1.3),(f('proxima')-.05,1.1),(f('proxima')+1.4,.15),(f('outra-voz')-.05,.35),(f('outra-voz'),0),(f('cinzas')+1,.10),(fe,.35),(f('escolha')+.3,.6),(a('escolha','ou')-.2,.8),(a('escolha','ou')+.6,.12),(f('soma'),.6),(f('soma')+2,1.),(sum(S['chapeu']),.9),(f('todo-mundo')+.3,.15),(f('coragem')+.2,.75),(a('coragem','deixar'),.5),(sum(S['coragem'])-.4,.03),(vo,.55),(pp,.42),(a('volta','estendi'),1.0),(a('volta','parei')-.32,1.2),(a('volta','parei')-.28,.22),(f('fogo-ou-escuro'),.35),(a('fogo-ou-escuro','acende'),.5),(a('fogo-ou-escuro','acende')+.4,1.),(a('fogo-ou-escuro','vai')+.4,.3),(tot-.9,.4),(tot,1.5)]
        return tr,fo,[(mu,fe+1.6,.62),(vo-.05,pp,.62)],.03
    fg=[c for c in S if c in('despertar','fogueira','motivo','guerreiro','mensagem','final')];tr=[(0,.35)];fo=[(0,.10)]
    for c,(a,d) in S.items():
        fo+=[(a,1. if c in fg else .10),(a+d-.01,1. if c in fg else .10)]
        if c=='parado': tr+=[(a+.9,.35),(a+1,.09),(a+d-.1,.09),(a+d,.35)]
    return tr,fo,[],1.5
_l={}
def le(p):
    if p not in _l: _l[p]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(R),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)
    return _l[p]
def curva(p,n): x=np.arange(0,n,64)/R;g=np.interp(x,*zip(*p));return np.repeat(g,64)[:n,None]
def mistura(slug,camadas=None):
    """devolve o audio pronto (n,2); camadas: dict opcional que recebe voz, fundo e efeitos separados"""
    cs,sc,ws=film.timeline(slug);tot=sc[-1][0]+sc[-1][1];n=int(tot*R);S=dict(zip(cs,sc));narr=os.path.join(film.ROOT,'public/productions',slug,'voice/narracao.wav');nv=os.path.exists(narr);voz,fun,efe=(np.zeros((n,2)) for _ in range(3))
    def poe(alvo,x,t,v):
        i=int(t*R)
        if i<0: x=x[-i:];i=0
        k=min(len(x),n-i)
        if k>0: alvo[i:i+k]+=x[:k]*v
    if nv: poe(voz,le(narr),0,1)
    tr,fo,pi,fim=auto(slug,S,tot);laco=lambda x:np.tile(x,(n//len(x)+1,1))[:n]
    fun+=laco(le(A+'music/trilha-fogueira-sombria.mp3'))*curva(tr,n)*(.62 if nv else 1.4)+laco(le(A+'music/fogueira-ambiente.mp3'))*curva(fo,n)*.75
    for a,b,v in pi:
        x=le(A+'music/piano-das-cinzas.mp3')[:int((b-a)*R)].copy();q=min(len(x),int((1.6 if b-a>5 else .07)*R));x[-q:]*=np.linspace(1,0,q)[:,None]**2;poe(fun,x,a,v)
    for i,(c,(a,d)) in enumerate(S.items()):
        L=EV.get(c,lambda d:[])(d)
        if i and slug!='dark-souls-lenha': L=L+[('whoosh',0,.7)]
        for s,t,v in L: poe(efe,le(f'{A}sfx/{s}.wav'),a+t,v*(.55 if nv else 1))
    if nv:   # fundo e efeitos abaixam um pouco enquanto ele fala
        e=np.abs(voz).max(1);j=int(.02*R);e=np.array([e[k:k+j].max() for k in range(0,n,j)])>.03;e=np.convolve(e,np.ones(9)/9,'same');g=1-.38*np.repeat(e,j)[:n,None];fun*=g;efe*=1-.6*(1-g)
    if camadas is not None: camadas.update(voz=voz,fundo=fun,efeitos=efe)
    x=voz+fun+efe;f=min(n,int(fim*R));x[-f:]*=np.linspace(1,0,f)[:,None];return x,tot
def lufs(x):
    r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ac','2','-ar',str(R),'-i','-','-af','ebur128','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode();return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1])
if __name__=='__main__':
    slug,vid,out=sys.argv[1:4];x,tot=mistura(slug);x=x*10**((-14.5-lufs(x))/20)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',vid,'-f','f32le','-ac','2','-ar',str(R),'-i','-','-map','0:v','-map','1:a','-af','alimiter=limit=.84:level=false:attack=3:release=60','-c:v','copy','-c:a','aac','-ar',str(R),'-b:a','256k','-t',str(tot),'-movflags','+faststart',out],input=x.astype(np.float32).tobytes(),check=True);print(out,f'{tot:.2f}s',lufs(le(out)),'LUFS')
