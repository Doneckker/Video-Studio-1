"""Atalhos do video 3D. uso, na raiz do projeto:
  python3 scripts/3d/estudio.py nova <slug>                   cria cenas/<slug>.py com uma cena inicial para cada cena3d do roteiro;
                                                              "<!-- 3D: usa escolha: ... -->" aproveita uma cena pronta (ver planos/README.md)
  python3 scripts/3d/estudio.py cenas <slug> [cena ...]       imagens de cada cena, com a fala, para o dono aprovar antes do video;
                                                              funciona sem narracao; com nomes de cena, mostra so elas
  python3 scripts/3d/estudio.py previa <slug> [cena ...]      video inteiro em baixa, com som, e folhas de quadros (1 a 3 min);
                                                              no fim, avisa se alguma acao caiu na palavra errada
  python3 scripts/3d/estudio.py revisa <slug> [cena ...]      revisao unica, antes de mandar as imagens ao dono: previa, imagens e todas as
                                                              conferencias (saltos, bracos, voz, quadros, palavras) numa lista so, por cena
  python3 scripts/3d/estudio.py final <slug> [cena ...]       video em 1080x1920; com nomes de cena, refaz so elas
  python3 scripts/3d/estudio.py folhas <slug> [video.mp4]     folhas de quadros de um video pronto
  python3 scripts/3d/estudio.py confere <slug> [--fala] [video.mp4]   confere quadros, laco e volume; --fala transcreve e compara com o roteiro
  python3 scripts/3d/estudio.py planos <slug>                 depois do video pronto: poe as cenas dele no catalogo planos/
  python3 scripts/3d/estudio.py fecha <slug>                  fim do video, tudo de uma vez: planos, lint, testes, build, variedade, pecas sem registro
                                                              e dados pessoais nos arquivos mudados; mostra so o que falta ou falhou
  python3 scripts/3d/estudio.py compara [cena ...]            antes de trocar codigo antigo por um melhor: desenha as cenas prontas com a
                                                              versao do GitHub e com a sua, e mostra tempo e diferenca de imagem de cada uma
Os arquivos saem em out/<slug>/."""
import sys,os,re,subprocess,time,json,hashlib,glob,andamento,numpy as np
from concurrent.futures import ThreadPoolExecutor
from threading import Lock
AQUI=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.abspath(AQUI+'/../..');NP=os.cpu_count() or 4
def roda(*c,**k): return subprocess.run([str(x) for x in c],check=True,**k)
def quadros_de(v): return int(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',v],capture_output=True,text=True).stdout.strip() or 0) if os.path.exists(v) else 0
def tempos(slug):
    import film;film.carrega(slug);cs,sc,ws=film.timeline(slug);falta=[c for c in cs if c not in film.SC]
    if falta: sys.exit(f"cenas sem funcao em cenas/: {', '.join(falta)}")
    film.valida(cs,sc)
    N=int(sum(sc[-1])*film.FPS);return cs,sc,[len(film.quadros(sc,N,i)) for i in range(len(cs))]
def nova(slug):
    txt=open(f'{ROOT}/productions/{slug}/roteiro.md').read();out=f"{AQUI}/cenas/{slug.replace('-','_')}.py"
    if os.path.exists(out): sys.exit(f'{out} ja existe')
    L=[];desc=''
    for m in re.finditer(r'<!--\s*(.*?)\s*-->|cena3d:\s*([\w-]+)',txt,re.S):
        if m[1] is not None: desc=re.sub(r'\s+',' ',m[1][3:]).strip() if m[1].startswith('3D:') else desc
        else: L.append((m[2],desc));desc=''
    if not L: sys.exit('o roteiro nao tem nenhum "cena3d: nome"')
    import film;film.carrega();U={}
    for c,d in L:   # "usa <cena>: descricao" ou "usa <cena> (momento=palavra, ...): descricao"
        m=re.match(r'usa\s+([\w/-]+)\s*(?:\(([^)]*)\))?\s*[:.]?\s*(.*)',d)
        if not m: continue
        if m[1] not in film.PLANOS: sys.exit(f'{c}: a cena "{m[1]}" nao existe. Ver scripts/3d/planos/README.md')
        P=film.PLANOS[m[1]];q=dict(x.split('=') for x in re.split(r'\s*,\s*',m[2].strip())) if m[2] else {};q={a.strip():b.strip() for a,b in q.items()};ruim=set(q)-set(P['fr'])
        if ruim: sys.exit(f'{c}: "{m[1]}" nao tem o momento {", ".join(ruim)}. Momentos: {", ".join(P["fr"])}')
        U[c]=f"usa('{m[1]}'"+''.join(f",{k}={q[k]!r}" if k in q else f",{k}={v}" for k,v in P['fr'].items())+')'+f",   # {m[3] or 'cena pronta'}"
    f=lambda c:'s_'+re.sub(r'\W','_',c);tit=re.search(r'^titulo:\s*(.+)$',txt,re.M)
    s=f'"""{tit[1].strip() if tit else slug} (productions/{slug})"""\nfrom pecas import *\n'
    for c,d in L:
        if c not in U: s+=f'''def {f(c)}(u,D,t):
    """{d.replace('"',"'") or 'descrever a cena'}"""
    z=sm(u/D);q=DN(idle(t,**gesto(t,1)),None,t=t)
    return tela(join(q,forno(),bacia(),fogueira(t),motes(t,60,(0,7,0),(15,14,12),8,'#ff9a40',.06,2.2)),(2.2-1.6*z,6.8,21-2*z),(0,6.4,0),42,'forno',[luzf(t)],t=t)
'''
    if U: s+='# cena pronta: cada momento e o comeco da palavra que dispara a acao, ou uma fracao da cena (0 a 1). Ver usa() em pecas.py\n'
    s+='SC={\n'+''.join(f" '{c}':{U.get(c,f(c)+',')}\n" for c,_ in L)+'}\n'
    s+='EMO={}   # cena: uma expressao por frase, ex. \'curioso serio\' (nomes em don.EX)\n'
    s+='# def titulos(a,name,u,D,t): ...        textos grandes na tela (ver dark_souls_lenha.py)\n'
    s+="# ---- som: EV[cena] = lambda duracao: [(arquivo em public/audio/sfx, instante na cena, volume)]\nCORTE=.35   # sopro em cada troca de cena\nEV={}\n"
    open(out,'w').write(s);print(f'{os.path.relpath(out,ROOT)}: {len(L)} cenas iniciais, {len(U)} aproveitadas de outros videos. Ja da para rodar: estudio.py previa {slug}')
    if andamento.cria(slug): print(f'productions/{slug}/PROGRESSO.md criado: preencher a mao so as decisoes do dono, o que falta e os cuidados')
def voz(slug):
    """o WAV da narracao nao vai para o git; refaz a partir do MP3 quando falta"""
    V=f'{ROOT}/public/productions/{slug}/voice/narracao'
    if not os.path.exists(V+'.wav') and os.path.exists(V+'.mp3'): print('refazendo o WAV da narracao');roda(sys.executable,AQUI+'/align.py',slug,V+'.mp3',stdout=subprocess.DEVNULL)
def cola(partes,saida):
    """junta videos do mesmo formato sem recodificar; o arquivo so troca quando fica pronto. A duracao vai escrita porque o ffmpeg arredonda para milesimos, e os quadros sairiam da grade de 30 por segundo"""
    lista,tmp=f'{saida}.{os.getpid()}.txt',f'{saida}.{os.getpid()}.mp4'
    try:
        with open(lista,'w') as f: f.write(''.join("file '"+p.replace("'","'\\''")+f"'\nduration {quadros_de(p)/30:.6f}\n" for p in partes))
        roda('ffmpeg','-y','-loglevel','error','-f','concat','-safe',0,'-i',lista,'-c','copy',tmp);os.replace(tmp,saida)
    finally:
        for f in(lista,tmp):
            if os.path.exists(f): os.remove(f)
def desenha(slug,tam,ss,cs,n,faz,arq):
    """desenha as cenas faz, divididas em trechos, com um processo por nucleo. Quem termina uma cena ajuda a que tem mais trechos por fazer"""
    passo=max(30,-(-sum(n[i] for i in faz)//(NP*4)));T={i:[(a,min(n[i],a+passo)) for a in range(0,n[i],passo)] for i in faz if n[i]};falta={i:len(T[i]) for i in T};pend={i:list(T[i]) for i in T};trava=Lock();erro=[];t0=time.time();parte=lambda i,a:f'{arq(i)[:-4]}.{a}.mp4'
    def pega(i):
        with trava:
            if erro: return None
            if not pend.get(i): i=max(pend,key=lambda k:len(pend[k]),default=None)
            if i is None or not pend[i]: return None
            return i,*pend[i].pop(0)
    def trabalha(_):
        p=subprocess.Popen([sys.executable,AQUI+'/film.py',slug,'fila',tam,ss],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,env=dict(os.environ,OMP_NUM_THREADS='1'));i=None
        try:
            while j:=pega(i):
                i,a,b=j;p.stdin.write(f'{cs[i]} {a} {b} {parte(i,a)}\n');p.stdin.flush()
                while (l:=p.stdout.readline())!='@pronto\n':
                    if not l: raise RuntimeError(f'a cena "{cs[i]}" parou no trecho {a}-{b} (o motivo esta acima)')
                    print(l,end='')
                with trava: falta[i]-=1;ultimo=not falta[i]
                if ultimo:
                    cola([parte(i,a) for a,_ in T[i]],arq(i));print(f'  {cs[i]} ({time.time()-t0:.0f}s)',flush=True)
                    for a,_ in T[i]: os.remove(parte(i,a))
        except Exception as e: erro.append(e)   # os outros param no fim do trecho em que estao
        finally:
            try: p.stdin.close()
            except OSError: pass   # o processo ja tinha morrido; o motivo esta em erro
            p.wait()
    k=min(NP,sum(falta.values()))
    try:
        if k:
            with ThreadPoolExecutor(k) as ex: list(ex.map(trabalha,range(k)))
    finally:   # interrompido: nao deixa trechos soltos na pasta
        for i in T:
            for a,_ in T[i]:
                for f in glob.glob(glob.escape(parte(i,a))+'*'): os.remove(f)   # o trecho e o provisorio de quem morreu gravando
    if erro: sys.exit(f'render interrompido: {erro[0]}')
def reserva(P):
    """um render por vez em cada pasta; o sistema solta a trava sozinho quando o processo acaba"""
    import fcntl;f=open(P+'/.trava','w')
    try: fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
    except OSError: sys.exit(f'ja ha um render em andamento em {os.path.relpath(P,ROOT)}')
    return f
def marcas(slug,tam,ss,cs,sc):
    """impressao digital do que cada cena mostra (tempos, falas, boca, tamanho) e do motor, para nao reaproveitar uma cena velha"""
    import film;h=lambda x:hashlib.sha1(repr(x).encode()).hexdigest()[:12];_,_,ws=film.timeline(slug);b=film.MOUTH or []
    return {c:h((tam,ss,round(a,4),round(d,4),[w for w in ws if a-1<=w[1]<a+d+1],b[int(a*60):int((a+d)*60)+2])) for c,(a,d) in zip(cs,sc)},h([open(f,'rb').read() for f in sorted(glob.glob(AQUI+'/*.py')+[AQUI+'/r.c']) if os.path.basename(f) not in andamento.FERRAMENTAS])
def monta(slug,tam,ss,pasta,saida,so=()):
    voz(slug);cs,sc,n=tempos(slug);P=f'{ROOT}/out/{slug}/{pasta}';os.makedirs(P,exist_ok=True);ruim=[c for c in so if c not in cs]
    if ruim: sys.exit(f"cena desconhecida: {', '.join(ruim)}. Cenas: {', '.join(cs)}")
    trava=reserva(P);arq=lambda i:f'{P}/{i+1:02d}-{cs[i]}.mp4';M=P+'/marcas.json';nova,motor=marcas(slug,tam,ss,cs,sc);t0=time.time()
    velha=json.load(open(M)) if os.path.exists(M) else {c:[nova[c],''] for c in cs}   # pasta feita antes das marcas: vale a conta de quadros
    serve=lambda i:quadros_de(arq(i))==n[i] and velha.get(cs[i],[''])[0]==nova[cs[i]]   # mesmos quadros, tempos e falas
    faz=[i for i in range(len(cs)) if not so or cs[i] in so or not serve(i)];fica={cs[i]:velha[cs[i]] for i in range(len(cs)) if i not in faz};print(f'{len(faz)} de {len(cs)} cenas, {sum(n[i] for i in faz)} quadros')
    antigo=[c for c in fica if fica[c][1]!=motor]
    if antigo: print(f"AVISO: o motor ou as pecas mudaram depois de desenhar {', '.join(antigo)}. Para refazer tudo, rode sem nomes de cena")
    def marca(d):
        with open(M+'.tmp','w') as f: json.dump(d,f)
        os.replace(M+'.tmp',M)
    marca(fica);desenha(slug,tam,ss,cs,n,faz,arq);marca({c:fica.get(c,[nova[c],motor]) for c in cs})   # se parar no meio, as cenas refeitas ficam sem marca e nao sao reaproveitadas
    print(f'  desenho: {time.time()-t0:.0f}s',flush=True);mudo=P+'/mudo.mp4';cola([arq(i) for i in range(len(cs)) if n[i]],mudo);roda(sys.executable,AQUI+'/mix.py',slug,mudo,saida);return saida
def palavras(slug):
    """a busca e pelo comeco da palavra: avisa quando em('cena','e') acha outra ("empresa") ou quando nao ha tantas"""
    import film;film.carrega(slug);film.timeline(slug);F=film.pecas.FALAS;t=open(f"{AQUI}/cenas/{slug.replace('-','_')}.py").read();Q=set(re.findall(r"\b_?em\('([^']+)','([^']+)'(?:,(\d+))?\)",t));L=[]
    for b in re.split(r'\n(?=def )',t):
        m=re.search(r"\be=em_\('([^']+)'\)",b)
        if m: Q|={(m[1],p,n) for p,n in re.findall(r"\be\('([^']+)'(?:,(\d+))?\)",b)}
    for c,p,n in sorted(Q):
        q=[w for w in F.get(c,()) if w[0].startswith(p)];n=int(n or 0)
        if c not in F: continue
        if n>=len(q): L.append(f"{c}: '{p}',{n} nao existe (sao {len(q)}, contando do 0)")
        elif q[n][0]!=p and any(w[0]==p for w in q): L.append(f"{c}: '{p}',{n} caiu em \"{q[n][0]}\" ({q[n][1]:.2f}s); a palavra inteira e a de numero {[w[0] for w in q].index(p)}")
    print(f'palavras que disparam acoes: {len(Q)} conferidas'+(', olhar estas:\n  '+'\n  '.join(L) if L else ', todas certas'));return L
def folhas(slug,v,fps=2,col=12,lin=4):
    """folhas de quadros em sequencia: e assim que se revisa o movimento sem assistir"""
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v],capture_output=True,text=True).stdout);k=col*lin/fps;m=int(np.ceil(d/k));b=os.path.splitext(v)[0]
    def um(i): roda('ffmpeg','-y','-loglevel','error','-ss',i*k,'-t',k,'-i',v,'-vf',f'fps={fps},scale=200:-2,tile={col}x{lin}','-frames:v',1,f'{b}-folha{i+1}.png')
    with ThreadPoolExecutor(NP) as ex: list(ex.map(um,range(m)))
    print(f'{m} folhas: {os.path.relpath(b,ROOT)}-folha1.png a {m} ({k:.0f}s em cada)')
def cenas(slug,so=(),em=(.12,.4,.7,.95),lin=4):
    """paginas para o dono aprovar: uma linha por cena, com numero, nome, fala e quatro momentos na ordem. Nao precisa de narracao nem de render"""
    import film,cv2;P=film.pecas;P.W,P.H,P.SS=270,480,1.5;film.carrega(slug);cs,sc,ws=film.timeline(slug);PG=film.pages(ws,sc);ruim=[c for c in so if c not in cs]
    if ruim: sys.exit(f"cena desconhecida: {', '.join(ruim)}. Cenas: {', '.join(cs)}")
    falta=[c for c in cs if c not in film.SC]
    if falta: sys.exit(f"cenas sem funcao em cenas/: {', '.join(falta)}")
    FT=film.pecas.ImageFont.truetype;fonte=lambda n,t:FT(f'{ROOT}/public/fonts/{n}',t);f1,f2=fonte('AlegreyaSans-Black.ttf',34),fonte('AlegreyaSans-Black.ttf',25);L=[]
    for i,(c,(a,d)) in enumerate(zip(cs,sc)):
        if so and c not in so: continue
        q=[]
        for x in em:
            film.descansa()
            for k in range(9,-1,-1): film.voz(max(a,a+x*d-k/30),sc,cs,ws,film.MOUTH)   # o rosto chega suavizado, como no video
            film.pecas.semente(7);q.append(film.overlay(film.SC[c](x*d,d,a+x*d),c,x*d,d,a+x*d,PG))
        T=[''];fala=' '.join(w[0] for w in ws if a-1e-3<=w[1]<a+d)
        for w in fala.split():
            if T[-1] and f2.getlength(T[-1]+' '+w)>1040: T.append('')
            T[-1]=(T[-1]+' '+w).strip()
        cab=film.Image.new('RGB',(1080,62+31*len(T)),(24,18,15));D=film.ImageDraw.Draw(cab);D.text((18,10),f'{i+1}. {c}',font=f1,fill=(255,154,61))
        for j,t in enumerate(T): D.text((18,52+31*j),t,font=f2,fill=(251,243,230))
        L.append(np.vstack([np.array(cab),np.hstack(q)]))
    O=f'{ROOT}/out/{slug}/cenas';os.makedirs(O,exist_ok=True)
    for f in glob.glob(glob.escape(O)+'/pagina-*.jpg'): os.remove(f)   # nada de uma rodada anterior misturado
    n=-(-len(L)//lin)
    for p in range(n): cv2.imwrite(f'{O}/pagina-{p+1:02d}.jpg',np.vstack(L[p*lin:p*lin+lin])[:,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,90])
    print(f'{len(L)} cenas em {n} paginas: out/{slug}/cenas/');return n
def confere(slug,v,fala=False):
    import mix;cs,sc,n=tempos(slug);ok=True
    def diz(certo,s): nonlocal ok;ok&=bool(certo);print(('ok    ' if certo else 'VER   ')+s)
    r=subprocess.run(['ffmpeg','-v','error','-i',v,'-vf','scale=108:192','-fps_mode','passthrough','-an','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout;q=np.frombuffer(r,np.uint8).reshape(-1,192,108,3).astype(np.int16);d=np.abs(np.diff(q,axis=0)).mean((1,2,3))
    diz(len(q)==sum(n),f'{len(q)} quadros, esperados {sum(n)} ({len(q)/30:.1f}s)');diz(len(q)<=180*30,'ate 3 minutos')
    esc=np.where(q.mean((1,2,3))<8)[0];diz(not len(esc),f'quadros quase pretos: {len(esc)}'+(f', o primeiro em {esc[0]/30:.1f}s' if len(esc) else ''));par=int((d<.02).sum());diz(par<15,f'quadros parados: {par}')
    ini=np.cumsum(n)[:-1];corte=float(np.median(d[ini-1])) if len(ini) else 0;la=float(np.abs(q[-1]-q[0]).mean());diz(not corte or la<=.65*corte,f'laco: do ultimo quadro para o primeiro muda {la:.1f}; numa troca de cena deste video, {corte:.1f}'+('' if la<=.65*corte else '. O fim nao emenda no comeco'))   # medido em 31/12/2026: com laco, ate 0.55 de um corte (elevador, em que so o fundo anda); sem laco, de 0.81 para cima
    C={};x,tot=mix.mistura(slug,C);L=mix.lufs(mix.le(v));diz(-16<L<-13,f'volume geral {L:.1f} LUFS (alvo -14.5)')
    if np.abs(C['voz']).max()<1e-3: diz(False,'sem narracao')
    else:
        R_={};from scipy.signal import butter,sosfilt;F=butter(3,[300,4000],'band',fs=mix.R,output='sos');w=int(.05*mix.R);P=lambda a:(sosfilt(F,a.mean(1))[:len(x)//w*w].reshape(-1,w)**2).mean(1);v_,f_=P(C['voz']),P(C['fundo']+C['efeitos'])   # faixa da voz, so nos trechos em que ele fala
        for c,(a,D) in zip(cs,sc):
            s=slice(int(a*20),int((a+D)*20));m=v_[s]>v_.max()*10**-3;f=10*np.log10(v_[s][m].mean()/f_[s][m].mean()) if m.any() else 99
            if f<8: diz(False,f'{c}: enquanto ele fala, trilha e efeitos ficam so {f:.1f} dB abaixo da voz')
            R_[c]=f
        print('      voz acima do fundo, por cena (dB): '+', '.join(f'{c} {f:.0f}' for c,f in R_.items()))
    if fala: ok&=transcreve(slug,v)
    print('tudo certo' if ok else 'ha pontos para ver acima');return ok
def junta(cs,saltos,bracos,conf,pal,tela=50):
    """le o que cada conferencia escreveu e devolve {cena: [linhas]} e as linhas do video inteiro (''). Corte de camera e mao que segura objeto sao o normal: viram contagem e resumo"""
    A={c:[] for c in ['',*cs]};menor,corte,toca={},{},{}
    for l in conf.splitlines():
        if l.startswith('VER'): s=l[3:].strip();c=s.split(':')[0];A[c if c in A else ''].append('som      '+s[len(c)+2:] if c in A else s)
    for l in pal: c,s=l.split(': ',1);A[c].append('palavra  '+s)
    for m in re.finditer(r'(?m)^(\S+)\s+([\d.]+)s\s+(\d+) blocos\s+salto\s+(\d+)(\s+OLHAR)?',saltos):
        c,x,n=m[1],m[2],int(m[3])
        if n>=tela: corte[c]=corte.get(c,0)+1
        elif m[5]: A[c].append(f'salto    {x}s: algo surge, some ou pula ({n} blocos)')
        else: menor[c]=menor.get(c,0)+1
    c=''
    for l in bracos.splitlines():
        if m:=re.match(r'== (\S+) \(',l): c=m[1];continue
        m=re.match(r'   (\w+)\s+(.*?)\s+de\s+([\d.]+)s a\s+([\d.]+)s,\s+(\d+) quadros, maior (\S+)',l)
        if not m: continue
        q=re.sub(r'\s+',' ',m[2]).replace('?','').strip()
        if m[1]=='atravessa': toca.setdefault(c,[]).append((float(m[6]),f'{q} {m[3]} a {m[4]}s'))
        else: A[c].append(f'braco    {m[1]}{" "+q if q else ""} {m[3]} a {m[4]}s (maior {m[6]})')
    for c in cs:
        if t:=sorted(toca.get(c,[]),reverse=True): A[c].append(f'contato  {len(t)} no total, os maiores: '+'; '.join(s for _,s in t[:3]))
        if k:=[f'{d[c]} {n}' for d,n in((menor,'saltos pequenos'),(corte,'trocas da tela inteira')) if c in d]: A[c].append('imagem   '+' e '.join(k)+', em saltos.png')
    return A
def revisa(slug,so=()):
    """previa e todas as conferencias de uma vez, com uma lista so, por cena. Consertar tudo e rodar de novo ANTES de mandar as imagens ao dono"""
    I=andamento.impressao(slug);v=monta(slug,'270x480','1','partes-previa',f'{ROOT}/out/{slug}/previa.mp4',so);t0=time.time();O=f'{ROOT}/out/{slug}';cs=[c for c in tempos(slug)[0] if not so or c in so]
    py=lambda f,*a: subprocess.run([sys.executable,f'{AQUI}/{f}',*a],capture_output=True,text=True)
    with ThreadPoolExecutor(4) as ex:   # nenhuma depende da outra
        F={k:ex.submit(py,*a) for k,a in dict(saltos=('confere_saltos.py',slug,*so),bracos=('confere_bracos.py',slug,*so),confere=('estudio.py','confere',slug,v),imagens=('estudio.py','cenas',slug,*so)).items()};folhas(slug,v);pal=palavras(slug)
    R={k:f.result() for k,f in F.items()};parou=[k for k,r in R.items() if r.returncode and not(k=='confere' and 'ha pontos para ver' in r.stdout)]   # conferencia que quebrou nao pode passar por "sem defeito"
    A=junta(tempos(slug)[0],R['saltos'].stdout,R['bracos'].stdout,R['confere'].stdout,[l for l in pal if not so or l.split(':')[0] in so]);T=[]
    for k in parou: T.append(f'NAO RODOU: {k}\n   '+'\n   '.join((R[k].stderr or R[k].stdout).strip().splitlines()[-4:]))
    if A['']: T+=['video inteiro',*('   '+s for s in A[''])]
    for i,c in enumerate(tempos(slug)[0]):
        if c in cs: T+=[f'{i+1}. {c}'+('' if A[c] else ': nada a olhar'),*('   '+s for s in A[c])]
    with open(O+'/revisao.txt','w') as f: f.write('\n'.join(T)+''.join(f'\n\n===== {k}\n{r.stdout}{r.stderr}' for k,r in R.items()))
    K={c:sum(s.split()[0] in('braco','salto','palavra','som') for s in A[c]) for c in cs};K['']=len(A['']);n=sum(K.values())
    if not parou: andamento.anota(slug,'`revisa`'+(f" de {', '.join(so)}" if so else ''),I,so=so,pontos=K)   # conferencia que quebrou nao conta como revisao
    print('\n'.join(T)+f'\n{n} pontos para olhar. Conferencias: {time.time()-t0:.0f}s. Em out/{slug}/: revisao.txt (completo), saltos.png, previa-folha*.png e cenas/pagina-*.jpg');return not parou
URL='https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2'
def transcreve(slug,v):
    """ouve o video pronto (whisper local, sem servico pago) e compara cada cena com o roteiro"""
    import difflib
    try: import sherpa_onnx
    except ImportError: print('      --fala pede: pip install sherpa-onnx');return False
    D=os.environ.get('WHISPER_DIR',AQUI+'/.modelos/sherpa-onnx-whisper-small')
    if not os.path.exists(D+'/small-tokens.txt'): os.makedirs(AQUI+'/.modelos',exist_ok=True);print('baixando o modelo de transcricao (uma vez so)');roda('curl','-sSfL','-o',AQUI+'/.modelos/m.tar.bz2',URL);roda('tar','xjf',AQUI+'/.modelos/m.tar.bz2','-C',AQUI+'/.modelos');os.remove(AQUI+'/.modelos/m.tar.bz2')
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',v,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    R=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=D+'/small-encoder.int8.onnx',decoder=D+'/small-decoder.int8.onnx',tokens=D+'/small-tokens.txt',language='pt',task='transcribe',num_threads=NP);lim=lambda s:re.sub(r'[^\w ]','',s.lower()).split();ok=True
    for s in json.load(open(f'{ROOT}/productions/{slug}/video3d.json'))['scenes']:
        a=s['start'];st=R.create_stream();st.accept_waveform(16000,x[int(a*16000):int((a+s['duration'])*16000)]);R.decode_stream(st);A,B=lim(s['text']),lim(st.result.text);k=difflib.SequenceMatcher(None,A,B);bom=k.ratio()>.8;ok&=bom
        print(('ok    ' if bom else 'VER   ')+f"fala {s['id']} {k.ratio():.2f}",[(' '.join(A[i:j]),' '.join(B[p:q])) for o,i,j,p,q in k.get_opcodes() if o!='equal'] or '',flush=True)
    return ok
def desenhista(film,slug):
    """cenas feitas para o video (as emprestadas ficam de fora) e a funcao que desenha a cena c no ponto x (0 a 1)"""
    from pecas import semente,usa,VOZ;M=__import__('cenas.'+slug.replace('-','_'),fromlist=['x']);cs=[c for c,f in M.SC.items() if not isinstance(f,usa)];T={}
    tem=os.path.exists(f'{os.path.dirname(film.__file__)}/../../productions/{slug}/roteiro.md')
    if tem: ordem,sc,ws=film.timeline(slug);T=dict(zip(ordem,sc));cs=[c for c in ordem if c in cs]
    def quadro(c,x):
        a,d=T.get(c,(3,5.));t=a+x*d
        if tem: film.voz(t,sc,ordem,ws,film.MOUTH)
        else: VOZ.update(expr=film.expr((film.EMO.get(c) or 'curioso').split()[0]),ab=.3,forma=0,pisca=0,maos=(0,0));film.pecas.GS[:]=[0,0,0]   # nada do rosto da cena anterior
        semente(7);return film.overlay(film.SC[c](x*d,d,t),c,x*d,d,t,[])
    return cs,quadro
def planos(slug):
    """fotos e tabela das cenas do video em planos/, para reaproveitar depois"""
    import film,cv2;from pecas import PLANOS;P=film.pecas;P.W,P.H,P.SS=150,267,1.5;D=AQUI+'/planos';os.makedirs(D,exist_ok=True);film.carrega(slug if os.path.exists(f'{ROOT}/productions/{slug}/roteiro.md') else '');cs,quadro=desenhista(film,slug);M=film.sys.modules['cenas.'+slug.replace('-','_')];K=[]
    if os.path.exists(f'{ROOT}/productions/{slug}/roteiro.md'):
        txt=open(f'{ROOT}/productions/{slug}/roteiro.md').read();DE={m[2]:re.sub(r'\s+',' ',m[1]) for m in re.finditer(r'<!--\s*3D:\s*([^>]*?)\s*-->\s*\[[^\]]*cena3d:\s*([\w-]+)',txt)}
    else: DE={}
    DE={c:d[:1].upper()+d[1:] for c,d in {**DE,**getattr(M,'DESC',{})}.items()};MO=getattr(M,'MOMENTO',{});nome=film.pecas.ImageFont.truetype(ROOT+'/public/fonts/AlegreyaSans-Black.ttf',17)
    for c in cs:
        for x in(.2,.55,.9):
            im=film.Image.fromarray(quadro(c,x))
            if x==.2: film.ImageDraw.Draw(im).text((6,5),c,font=nome,fill=(255,255,255),stroke_width=2,stroke_fill=(0,0,0))
            K.append(np.array(im))
    n=12;K+=[np.zeros_like(K[0])]*(-len(K)%n);cv2.imwrite(f'{D}/{slug}.png',np.vstack([np.hstack(K[i:i+n]) for i in range(0,len(K),n)])[:,:,::-1],[cv2.IMWRITE_PNG_COMPRESSION,9])
    s=f'## {slug}\n\n![Tres momentos de cada cena]({slug}.png)\n\n| Cena | O que acontece | Segundos | Momentos, na ordem, e o que disparam | Som |\n| --- | --- | --- | --- | --- |\n'
    for c in cs: p=PLANOS[f'{slug}/{c}'];s+=f"| `{c}` | {DE.get(c,'')} | {p['dur'] or 'livre'} | {'<br>'.join(f'`{k}`: {MO.get(c,{}).get(k,"?")}' for k in p['fr']) or 'nenhum: acompanha a duração'} | {'sim' if p['som'] else 'só trilha'} |\n"
    falta=[f'{c}: {k}' for c in cs for k in PLANOS[f'{slug}/{c}']['fr'] if k not in MO.get(c,{})]
    if falta: print('falta dizer em MOMENTO, no arquivo do video, o que cada um dispara: '+', '.join(falta))
    F=D+'/README.md';v=open(F).read() if os.path.exists(F) else '';v=re.sub(rf'(?ms)^## {re.escape(slug)}\n.*?(?=^## |\Z)','',v).rstrip()+'\n\n'+s;open(F,'w').write(v);print(f'{len(cs)} cenas de {slug} em scripts/3d/planos/');return falta
def fecha(slug):
    """fim do video num comando so: cada conferencia destas era um passo da conversa. A saida inteira fica em out/<slug>/fecha.txt"""
    t0=time.time();falta=planos(slug);T,E,_=andamento.partes(andamento.le(andamento.arquivo(slug)));O=f'{ROOT}/out/{slug}';os.makedirs(O,exist_ok=True);S=[]
    for x in falta:   # onde a palavra aparece no codigo, para escrever o MOMENTO sem abrir o arquivo
        c,k=x.split(': ',1);p=re.sub(r'(_\d+)?(_fim)?$','',k);l=next((l.strip() for _,s in andamento.alcance(c,T,E)[0] for l in s.split('\n') if f"'{p}'" in l),'');i=max(0,l.find(f"'{p}'")-70);S.append(f'   {c}: {k}  {l[i:i+170]}')
    if S: S.insert(0,f'MOMENTO a preencher ({len(falta)}), com o codigo de cada um:')
    P={'npm test':('npm','test'),'build':('npm','run','build')}   # os mais demorados primeiro
    for f in sorted(glob.glob(ROOT+'/tests/test_*.py'),key=os.path.getsize,reverse=True): b=os.path.basename(f);P[b]=(sys.executable,'-W','ignore::ResourceWarning','-m','unittest','discover','tests','-p',b)   # um processo por arquivo: juntos, os das capas trazem o don.py de outra pasta
    P.update({'lint':('npm','run','lint'),'variedade':('npm','run','-s','studio','--','variedade',slug)})
    tempo={}
    def um(c):
        t=time.time()
        try: return subprocess.run(c,cwd=ROOT,capture_output=True,text=True)
        except OSError as e: return subprocess.CompletedProcess(c,1,'',f'nao rodou: {e}')
        finally: tempo[c]=time.time()-t
    with ThreadPoolExecutor(4) as ex: R=dict(zip(P,ex.map(um,P.values())))
    for k,r in R.items():
        if r.returncode and k!='variedade': S.append(f'FALHOU: {k}\n   '+'\n   '.join((r.stdout+r.stderr).strip().splitlines()[-15:]))
    S.append('passaram: '+(', '.join(f'{k} {tempo[P[k]]:.0f}s' for k,r in R.items() if not r.returncode and k!='variedade') or 'nenhum'));S+=['variedade:',*('   '+l for l in (R['variedade'].stdout.strip() or R['variedade'].stderr.strip()).splitlines()[-8:])]
    base=andamento.git('merge-base','origin/main','HEAD');novos=(andamento.git('ls-files','--others','--exclude-standard') or '').splitlines();M=sorted({*(andamento.git('diff','--name-only','--diff-filter=d',base or 'HEAD') or '').splitlines(),*novos})
    dif=andamento.git('diff','-U0',base or 'HEAD','--','scripts/3d/*.py',':!scripts/3d/cenas',*(f':!scripts/3d/{x}' for x in andamento.FERRAMENTAS)) or '';D=re.findall(r'(?m)^\+def ([a-z]\w*)\(',dif);ja=andamento.le(AQUI+'/guia/pecas.md')+andamento.le(AQUI+'/catalogo.py');pess=[]
    for f in M:
        try: t=andamento.le(f'{ROOT}/{f}')
        except (UnicodeDecodeError,OSError): continue
        if f in novos and re.fullmatch(r'scripts/3d/\w+\.py',f) and os.path.basename(f) not in andamento.FERRAMENTAS: D+=re.findall(r'(?m)^def ([a-z]\w*)\(',t)
        if m:=re.search(r'[\\/]Users[\\/]+(?!USUARIO\b|\*)[A-Za-z]|[\w.+-]+@(?!.*(?:noreply|example))[\w-]+\.(?:com|br|net)\b',t): pess.append(f'{f}: linha {t[:m.start()].count(chr(10))+1}')
    if q:=[x for x in dict.fromkeys(D) if not re.search(rf'\b{x}\b',ja)]: S.append(f"funcoes novas sem registro em guia/pecas.md nem em catalogo.py ({len(q)}): {', '.join(q[:20])}")
    if pess: S.append('dado pessoal (o repositorio e publico): '+'; '.join(pess[:8]))
    S.append(f'arquivos mudados contra a main ({len(M)}): '+', '.join(M[:25])+(' ...' if len(M)>25 else ''));S.append('falta a mao: foto em catalogo.py para peca nova, licao nova em guia/aprendido.md, checagem.md e o PROGRESSO.md. Commit so com o sim do dono')
    with open(O+'/fecha.txt','w') as g: g.write('\n'.join(S)+''.join(f'\n\n===== {k}\n{r.stdout}{r.stderr}' for k,r in R.items()))
    print('\n'.join(S)+f'\n{time.time()-t0:.0f}s. Saida inteira em out/{slug}/fecha.txt');return not any(r.returncode for r in R.values())
def mede(d,saida,pedidas):
    """(processo separado) desenha tres momentos de cada cena pronta com o codigo da pasta d e grava imagens e tempo por quadro"""
    sys.path[:]=[d]+[p for p in sys.path if os.path.abspath(p or '.')!=AQUI];import glob,film;P=film.pecas;P.W,P.H,P.SS=540,960,1.5;R={}
    for v in sorted(os.path.basename(f)[:-3].replace('_','-') for f in glob.glob(d+'/cenas/[a-z]*.py')):
        film.carrega(v if os.path.exists(f'{d}/../../productions/{v}/roteiro.md') else '');cs,quadro=desenhista(film,v)
        for c in cs:
            if pedidas and c not in pedidas and f'{v}/{c}' not in pedidas: continue
            try:
                quadro(c,.5);im=[];ms=0   # o primeiro quadro monta o cenario e nao conta
                for x in(.2,.55,.9):
                    q=[]
                    for _ in range(5 if pedidas else 2): t0=time.perf_counter();i=quadro(c,x);q.append(time.perf_counter()-t0)
                    im.append(i);ms+=min(q)/3*1000
                R[f'{v}/{c}']=np.array(im);R[f'{v}/{c}|ms']=ms
            except Exception as e: R[f'{v}/{c}|erro']=f'{type(e).__name__}: {e}'
    np.savez(saida,**R)
def compara(pedidas):
    """a versao do GitHub contra a desta pasta: o que ficou mais rapido, o que mudou na imagem e o que quebrou"""
    import tempfile,cv2;subprocess.run(['git','-C',ROOT,'fetch','-q','origin','main'],capture_output=True);ref=next((r for r in('origin/main','main') if subprocess.run(['git','-C',ROOT,'rev-parse','-q','--verify',r],capture_output=True).returncode==0),None)
    if not ref: sys.exit('nao achei a versao do GitHub (origin/main): git fetch origin main')
    with tempfile.TemporaryDirectory() as tmp:
        z=subprocess.run(['git','-C',ROOT,'archive',ref,'scripts/3d','productions','public/fonts'],capture_output=True,check=True).stdout;roda('tar','x','-C',tmp,input=z);L=[]
        for nome,d in(('antes',tmp+'/scripts/3d'),('agora',AQUI)): roda(sys.executable,AQUI+'/estudio.py','_mede',d,f'{tmp}/{nome}.npz',*pedidas);L.append(dict(np.load(f'{tmp}/{nome}.npz')))
    A,B=L;ks=sorted({k.split('|')[0] for k in(*A,*B)});F=[];ruim=[];ta=tb=0
    if not ks: sys.exit('nenhuma cena com esse nome. Ver scripts/3d/planos/README.md')
    print(f'{"cena":44s} {"antes":>7s} {"agora":>7s}   imagem  (ms por quadro em 540x960, contra {ref})')
    for k in ks:
        if k+'|erro' in B: ruim.append(k);print(f'{k:44s} QUEBROU: {B[k+"|erro"]}');continue
        if k not in B: ruim.append(k);print(f'{k:44s} saiu do catalogo: conferir se a cena que entrou no lugar cobre a mesma acao e quem usava esta');continue
        if k not in A: print(f'{k:44s} {"nova":>7s} {float(B[k+"|ms"]):7.0f}');continue
        a,b=float(A[k+'|ms']),float(B[k+'|ms']);ta+=a;tb+=b;df=float(np.abs(A[k].astype(np.int16)-B[k]).mean())
        print(f'{k:44s} {a:7.0f} {b:7.0f}   {"igual" if df<.05 else f"muda {df:.1f} de 255"}')
        if df>=.05: F.append((df,k))
    if ta: print(f'{"total das cenas que existem nas duas":44s} {ta:7.0f} {tb:7.0f}   {"mais rapido" if tb<ta*.95 else "mais lento" if tb>ta*1.05 else "empate"} ({(tb/ta-1)*100:+.0f}%)')
    if F:
        S=[]
        for df,k in sorted(F)[::-1][:12]:
            l=np.hstack([cv2.resize(q,(202,360),interpolation=cv2.INTER_AREA) for p in zip(A[k],B[k]) for q in p]);cv2.putText(l,f'{k}  antes | agora',(8,20),0,.55,(255,255,255),1,cv2.LINE_AA);S.append(l)
        os.makedirs(ROOT+'/out',exist_ok=True);cv2.imwrite(ROOT+'/out/compara.png',np.vstack(S)[:,:,::-1]);print(f'{len(F)} cenas mudaram na imagem: ver out/compara.png (antes | agora, em tres momentos)')
    print('ha cenas para resolver acima' if ruim else 'todas as cenas prontas continuam funcionando');return not ruim
if __name__=='__main__':
    if sys.argv[1:2]==['compara']: sys.exit(0 if compara(sys.argv[2:]) else 1)
    if sys.argv[1:2]==['_mede']: mede(sys.argv[2],sys.argv[3],sys.argv[4:]);sys.exit()
    if len(sys.argv)<3: sys.exit(__doc__)
    cmd,slug,*r=sys.argv[1:];fim=f'{ROOT}/out/{slug}/{slug}.mp4';vid=next((a for a in r if a.endswith('.mp4')),fim)
    if cmd=='nova': nova(slug)
    elif cmd=='cenas': cenas(slug,r)
    elif cmd=='previa': v=monta(slug,'270x480','1','partes-previa',f'{ROOT}/out/{slug}/previa.mp4',r);folhas(slug,v);palavras(slug)
    elif cmd=='revisa': sys.exit(0 if revisa(slug,r) else 1)
    elif cmd=='final':
        I=andamento.impressao(slug)
        ok=confere(slug,monta(slug,'1080x1920','1.5','partes',fim,r));andamento.anota(slug,'`final`'+('' if ok else ', com pontos do `confere` para ver'),I,final=True)
    elif cmd=='fecha': sys.exit(0 if fecha(slug) else 1)
    elif cmd=='folhas': folhas(slug,vid)
    elif cmd=='planos': planos(slug)
    elif cmd=='confere': sys.exit(0 if confere(slug,vid,'--fala' in r) else 1)
    else: sys.exit(__doc__)
