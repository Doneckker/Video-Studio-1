"""Em que pe esta o video, conferido nos arquivos. uso, na raiz do projeto:
  python3 scripts/3d/andamento.py <slug>                        avisos, cenas, pontos abertos, arquivos e o PROGRESSO.md, em uma tela
  python3 scripts/3d/andamento.py <slug> --aprovadas todas      o dono aprovou as imagens; ou so algumas: --aprovadas 1 3 jaula
Rodar ao continuar um video, depois de um resumo automatico da conversa e ao trocar de computador, no lugar de reler guias, roteiro e codigo.
O registro continua sendo so o productions/<slug>/PROGRESSO.md: a parte escrita a mao fica como esta, e o revisa, o final e o --aprovadas trocam o bloco automatico do fim."""
import ast,glob,hashlib,json,os,platform,re,subprocess,sys,time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
AQUI=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.abspath(AQUI+'/../..')
FERRAMENTAS=('estudio.py','mix.py','align.py','catalogo.py','sons.py','andamento.py')   # nao mudam a imagem das cenas
MARCA='<!-- AUTOMATICO: escrito pelo estudio.py e pelo andamento.py, nao editar daqui para baixo -->'
GERAIS={'SC','EMO','EV','DESC','MOMENTO','titulos','curvas','CORTE'}
def le(f):
    with open(f,encoding='utf-8') as h: return h.read()
def h(s): return hashlib.sha1((s if isinstance(s,bytes) else s.encode())).hexdigest()[:8]
def computador(): return h(platform.node().lower())[:4]   # o repositorio e publico: guarda um codigo, nao o nome da maquina
def progresso(slug): return f'{ROOT}/productions/{slug}/PROGRESSO.md'
def arquivo(slug): return f"{AQUI}/cenas/{slug.replace('-','_')}.py"
def ordem(slug):
    f=f'{ROOT}/productions/{slug}/roteiro.md'
    return list(dict.fromkeys(re.findall(r'cena3d:\s*([\w-]+)',re.sub(r'<!--.*?-->','',le(f),flags=re.S)))) if os.path.exists(f) else []
def partes(t):
    """divide o arquivo de cenas: nome -> trechos do primeiro nivel, e as entradas de SC, EMO e EV por cena"""
    L=t.split('\n');T,E,resto={},{},[]
    for n in ast.parse(t).body:
        s='\n'.join(x.rstrip() for x in L[min([n.lineno,*(d.lineno for d in getattr(n,'decorator_list',[]))])-1:n.end_lineno])
        q=[n.name] if isinstance(n,(ast.FunctionDef,ast.ClassDef)) else [a.id for a in n.targets if isinstance(a,ast.Name)] if isinstance(n,ast.Assign) else []
        if q and q[0] in('SC','EMO','EV') and isinstance(n.value,ast.Dict) and all(isinstance(k,ast.Constant) for k in n.value.keys):
            for k,v in zip(n.value.keys,n.value.values): E.setdefault(k.value,[]).append((v,ast.get_source_segment(t,v) or ''))
        elif q and q[0] not in GERAIS:
            for a in q: T.setdefault(a,[]).append((n,s))
        elif not q or q[0] not in('DESC','MOMENTO'): resto.append(s)   # anotacao para o catalogo nao muda a cena
    return T,E,resto
def alcance(c,T,E):
    """o codigo de que a cena depende dentro do arquivo do video: a funcao dela, o som, as emocoes e tudo que eles chamam"""
    fila=list(E.get(c,()));visto=set();S=[]
    if not fila: fila=list(T.get('s_'+re.sub(r'\W','_',c),()))
    while fila:
        n,s=fila.pop(0);S.append((n,s))
        for x in ast.walk(n):
            if isinstance(x,ast.Name) and x.id in T and x.id not in visto: visto.add(x.id);fila+=T[x.id]
    return S,visto
def impressao(slug):
    """o estado do codigo agora: uma marca por cena, a do que vale para o video inteiro, a das pecas e a da fala. None se o video ainda nao tem cenas"""
    f=arquivo(slug)
    if not os.path.exists(f): return None
    t=le(f);T,E,resto=partes(t);cs=ordem(slug) or list(E);C={};usados=set()
    for c in cs: S,v=alcance(c,T,E);usados|=v;C[c]=h('\n'.join(s for _,s in S)) if S else ''
    geral=resto+[s for k in T if k not in usados for _,s in T[k]];v3=f'{ROOT}/productions/{slug}/video3d.json'
    mot=[Path(x).read_bytes().replace(b'\r\n',b'\n') for x in sorted(glob.glob(AQUI+'/*.py'))+[AQUI+'/r.c'] if os.path.basename(x) not in(*FERRAMENTAS,'busca.py') and os.path.exists(x)]
    return dict(cenas=C,geral=h('\n'.join(geral)),pecas=h(b''.join(mot)),fala=h(le(v3)) if os.path.exists(v3) else '',arquivo=h(t))
def separa(t):
    """a parte escrita a mao e os dados do bloco automatico"""
    mao,_,auto=t.partition(MARCA);m=re.search(r'<!-- dados (\{.*\}) -->',auto)
    try: d=json.loads(m[1]) if m else {}
    except ValueError: d={}   # bloco cortado por uma juncao do git: vale como nao anotado
    return mao.rstrip(),d
def situacao(d,I):
    """grupo -> cenas, comparando o que foi anotado com o codigo de agora"""
    G={k:[] for k in('aprovadas','revisadas, esperando o sim','mudaram depois do sim: mostrar de novo','mudaram depois do revisa','sem revisar','sem codigo')}
    for c,x in I['cenas'].items():
        rev,apr=(d.get('cenas',{}).get(c) or ['',''])[:2]
        G['sem codigo' if not x else 'aprovadas' if apr==x else 'mudaram depois do sim: mostrar de novo' if apr else 'revisadas, esperando o sim' if rev==x else 'mudaram depois do revisa' if rev else 'sem revisar'].append(c)
    return {k:v for k,v in G.items() if v}
def frases(d,I):
    n={c:i+1 for i,c in enumerate(I['cenas'])}
    return [f"{k}: "+('todas' if len(v)==len(n) else ', '.join(f'{n[c]} {c}' for c in v)) for k,v in situacao(d,I).items()]
def git(*a):
    try: r=subprocess.run(['git','-C',ROOT,*a],capture_output=True,text=True,timeout=60,env=dict(os.environ,GIT_OPTIONAL_LOCKS='0',GIT_TERMINAL_PROMPT='0'))
    except (OSError,subprocess.TimeoutExpired): return None
    return r.stdout.rstrip() if r.returncode==0 else None   # so o fim: no status, o espaco do comeco da linha faz parte
def anota(slug,motivo,I=None,so=(),pontos=None,aprova=(),final=False):
    """atualiza so o bloco automatico. Sem PROGRESSO.md (video antigo) ou sem cenas, nao faz nada"""
    f=progresso(slug);I=I or impressao(slug)
    if not I or not os.path.exists(f): return False
    mao,d=separa(le(f));C={c:list(d.get('cenas',{}).get(c) or ['','']) for c in I['cenas']};P={c:n for c,n in d.get('pontos',{}).items() if c in C or c==''}
    if pontos is not None:
        for c in so or C:
            if c in C: C[c][0]=I['cenas'][c];P.pop(c,None)
        P.pop('',None);P.update({c:n for c,n in pontos.items() if n})
    for c in aprova: C[c][1]=I['cenas'][c]
    n=dict(quando=time.strftime('%d/%m/%Y %H:%M'),pc=computador(),commit=git('rev-parse','--short','HEAD') or '',cenas=C,pontos=P,final=I['arquivo'] if final else d.get('final',''),**{k:I[k] for k in('geral','pecas','fala','arquivo')})
    if (pontos is None or so) and d: n.update({k:d[k] for k in('geral','pecas','fala') if k in d})   # so o revisa do video inteiro apaga o aviso de peca mudada
    t=f"{mao}\n\n{MARCA}\n\n## Situação das cenas (automático)\n\n- Anotado em {n['quando']}, depois de: {motivo}\n"+''.join(f'- {x[:1].upper()+x[1:]}\n' for x in frases(n,I))
    if P: t+='- Pontos que o `revisa` apontou: '+', '.join(f"{c or 'vídeo inteiro'} {k}" for c,k in P.items())+'\n'
    t+=f"\n<!-- dados {json.dumps(n,ensure_ascii=False,separators=(',',':'))} -->\n"
    with open(f+'.tmp','w',encoding='utf-8',newline='\n') as g: g.write(t)
    os.replace(f+'.tmp',f);return True
def cria(slug):
    """PROGRESSO.md a partir do modelo, ja com a pasta (so o nome, porque o repositorio e publico) e a branch"""
    f=progresso(slug)
    if os.path.exists(f): return False
    t=le(ROOT+'/docs/PROGRESSO-modelo.md').replace('<slug>',slug).replace('<nome da pasta>',os.path.basename(ROOT)).replace('<branch>',git('branch','--show-current') or '<branch>')
    with open(f,'w',encoding='utf-8',newline='\n') as g: g.write(t)
    return True
def avisos(slug,d,I):
    """o que pode fazer a conversa seguir com informacao velha: pasta atras da main, outro computador, arquivos que nao viajam"""
    b=git('branch','--show-current');P=dict(atras=('rev-list','--count','HEAD..origin/main'),guias=('diff','--name-only','HEAD...origin/main','--','CLAUDE.md','MAPA.md','docs','scripts/3d'),falta=('rev-list','--count',f'HEAD..origin/{b}'),sobra=('rev-list','--count',f'origin/{b}..HEAD'),sujo=('status','--porcelain'),comum=('rev-parse','--git-common-dir'),conhece=('cat-file','-e',(d.get('commit') or 'HEAD')+'^{commit}'))
    with ThreadPoolExecutor(4) as ex: R=dict(zip(P,ex.map(lambda a:git(*a),P.values())))
    A=[];outro=bool(d) and d.get('pc')!=computador()
    if b is None: return ['git nao respondeu nesta pasta: rodar pelo mesmo Linux das outras vezes'],R
    if outro and R['conhece'] is None: A.append(f"PARAR: anotado em outro computador, no commit {d['commit']}, que ainda nao chegou aqui. Sincronizar antes de continuar")
    elif outro and I and d.get('arquivo')!=I['arquivo']: A.append('PARAR: anotado em outro computador e o codigo das cenas aqui e diferente. Falta sincronizar, ou houve trabalho sem commit no outro')
    elif outro: A.append('anotado em outro computador; o codigo das cenas confere. Previa e final sao refeitos aqui (out/ nao viaja)')
    if int(R['falta'] or 0): A.append(f"PARAR: o GitHub tem {R['falta']} commits desta branch que nao estao aqui")
    if R['guias']: A.append(f"a main tem {R['atras']} commits que esta pasta nao tem, com mudanca em guias ou no 3D ({len(R['guias'].splitlines())} arquivos): trazer antes de montar cenas")
    if R['sujo']: A.append(f"{len(R['sujo'].splitlines())} arquivos sem commit: so existem neste computador")
    if int(R['sobra'] or 0): A.append(f"{R['sobra']} commits ainda nao estao no GitHub: o outro computador nao ve")
    x=os.path.join(ROOT,R['comum'] or '.git','FETCH_HEAD')
    if not os.path.exists(x) or time.time()-os.path.getmtime(x)>6*3600: A.append('faz mais de 6 horas que esta pasta nao confere o GitHub: os avisos acima podem estar velhos')
    if I and not I['fala']: A.append('sem video3d.json: a narracao ainda nao foi alinhada (align.py)')
    if I and d:
        for k,s in(('geral','titulos, camera ou ajustes do video inteiro'),('pecas','pecas ou motor'),('fala','a narracao ou os tempos')):
            if d.get(k) and d[k]!=I[k]: A.append(f'{s}: mudou depois do ultimo revisa do video inteiro')
    return A,R
def usadas(slug):
    """funcoes prontas que o video usa, por arquivo, fora as de pecas.py e don.py, que todo video usa"""
    N={x.id for x in ast.walk(ast.parse(le(arquivo(slug)))) if isinstance(x,ast.Name)};t=le(arquivo(slug));dele={n.name for n in ast.parse(t).body if isinstance(n,ast.FunctionDef)};S=[]
    for f in sorted(glob.glob(AQUI+'/*.py')):
        b=os.path.basename(f)[:-3]
        if b in('pecas','don','eng','film','gpu','busca') or b+'.py' in FERRAMENTAS or not re.search(rf'(?m)^\s*(?:from|import)\b.*\b{b}\b',t): continue
        q=[n.name for n in ast.parse(le(f)).body if isinstance(n,ast.FunctionDef) and len(n.name)>3 and n.name not in dele and (n.name in N or f'{b}.{n.name}' in t)]
        if q: S.append(f"{b}: {', '.join(q[:12])}"+(f' e mais {len(q)-12}' if len(q)>12 else ''))
    return S
def mostra(slug):
    f=progresso(slug)
    if not os.path.isdir(f'{ROOT}/productions/{slug}'): return f'nao existe productions/{slug} nesta pasta ({os.path.basename(ROOT)}). Outra pasta ou branch?'
    mao,d=separa(le(f)) if os.path.exists(f) else ('',{});I=impressao(slug);A,R=avisos(slug,d,I)
    T=[f"{slug} · pasta {os.path.basename(ROOT)} · {git('branch','--show-current') or 'sem branch'} @ {git('rev-parse','--short','HEAD') or '?'}",*('AVISO: '+a for a in A)]
    if I:
        T.append(f"cenas ({len(I['cenas'])}) "+('conferidas no codigo, anotado em '+d['quando'] if d else 'sem anotacao automatica: o estado vale pelo texto abaixo'))
        if d: T+=['  '+x for x in frases(d,I)]
        if d.get('pontos'): T.append('  pontos do ultimo revisa: '+', '.join(f"{c or 'video inteiro'} {n}" for c,n in d['pontos'].items())+f'. Lista em out/{slug}/revisao.txt')
        v=f'{ROOT}/out/{slug}/{slug}.mp4';T.append('final: '+(('feito com o codigo de agora' if d.get('final')==I['arquivo'] else 'feito antes da ultima mudanca nas cenas' if d.get('final') else 'existe, sem anotacao') if os.path.exists(v) else 'feito, mas o MP4 nao esta neste computador' if d.get('final') else 'ainda nao'))
        if u:=usadas(slug): T.append('pecas prontas em uso · '+' · '.join(u))
    else: T.append('ainda sem arquivo de cenas: estudio.py nova '+slug)
    m=[x for x in((git('diff','--name-only','origin/main...HEAD') or '').splitlines()+[l[3:].strip('"') for l in (R.get('sujo') or '').splitlines()]) if x]
    if m: m=list(dict.fromkeys(m));T.append(f'arquivos mudados contra a main ({len(m)}): '+', '.join(m[:14])+(' ...' if len(m)>14 else ''))
    return '\n'.join(T)+(f'\n\n----- PROGRESSO.md\n{mao}' if mao else '\n\nsem PROGRESSO.md: criar a partir de docs/PROGRESSO-modelo.md')
def aprovadas(slug,q):
    I=impressao(slug)
    if not I: return 'o video ainda nao tem cenas'
    cs=list(I['cenas']);A=cs if q==['todas'] else [cs[int(x)-1] if x.isdigit() and 0<int(x)<=len(cs) else x for x in q];ruim=[x for x in A if x not in cs]
    if ruim or not A: return f"cena desconhecida: {', '.join(ruim) or 'nenhuma'}. Cenas: {', '.join(f'{i+1} {c}' for i,c in enumerate(cs))}"
    if not os.path.exists(progresso(slug)): cria(slug)
    anota(slug,'sim do dono nas imagens',I,aprova=A);_,d=separa(le(progresso(slug)));return 'anotado. '+'; '.join(frases(d,I))
if __name__=='__main__':
    a=sys.argv[1:]
    if not a or a[0].startswith('-'): sys.exit(__doc__)
    print(aprovadas(a[0],a[2:]) if a[1:2]==['--aprovadas'] else mostra(a[0]))
