"""Mede o consumo real do Claude Code em um video, pelos registros que ele grava neste computador. uso, na raiz do projeto:
  python3 scripts/consumo.py <slug>                      mede ate o final entregue e a conversa inteira, ao lado dos videos da base
  python3 scripts/consumo.py <slug> --guarda             tambem poe o resultado em docs/testes/consumo/base.json
  --desde 2027-01-02T00:50  --ate 2027-01-02T03:00       so um trecho, em UTC, quando a conversa tratou de outras coisas
Le so numeros, nomes de ferramenta e nomes de arquivo; nada do texto das conversas e mostrado ou guardado.
Medido: tokens, passos, ferramentas, imagens. Calculado: 'peso', que soma tudo numa conta so (entrada 1, saida 5, cache escrito 2, cache lido 0,1)."""
import glob,json,os,re,sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
ROOT=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/..');BASE=ROOT+'/docs/testes/consumo/base.json'
CAMPOS=(('passos','Etapas (passos)'),('entrada','Tokens de entrada'),('saida','Tokens de saída'),('cache_escrito','Cache escrito'),('cache_lido','Cache lido'),('peso','Peso (calculado)'),('imagens','Imagens analisadas'),('ferramentas','Chamadas de ferramentas'),
 ('arquivos','Arquivos abertos'),('contexto_medio','Contexto médio por passo'),('compactacoes','Resumos automáticos'),('cache_perdido','Tokens reescritos após pausa'),('avulsos','Passos com uma ferramenta só'),('comando_seguido','Comando sozinho depois de comando'),('imagem_separada','Imagem aberta um passo depois'))
def registros():
    P=[os.environ.get('CLAUDE_CONFIG_DIR',''),os.path.expanduser('~/.claude'),*glob.glob('/mnt/c/Users/*/.claude')]
    return sorted({os.path.realpath(f) for p in P if p for f in glob.glob(glob.escape(p)+'/projects/**/*.jsonl',recursive=True)})
def imagens(c): return sum(1 if b.get('type')=='image' else imagens(b.get('content')) if b.get('type')=='tool_result' else 0 for b in c if isinstance(b,dict)) if isinstance(c,list) else 0
def passos(a):
    """(arquivo, passos, vezes em que o slug aparece em comando ou arquivo). Um passo = uma resposta do modelo"""
    f,slug=a
    with open(f,'rb') as h:
        if slug.encode() not in h.read(): return f,[],0
    S=[];ids={};sh={};img=0;vis=set();n=0;voz=slug.replace('-','_')
    for l in open(f,encoding='utf-8',errors='replace'):
        try: d=json.loads(l)
        except ValueError: continue
        m=d.get('message') or {};c=m.get('content')
        if d.get('type')=='user':
            for b in c if isinstance(c,list) else ():
                if isinstance(b,dict) and b.get('type') in('tool_result','image') and (b.get('tool_use_id') is None or b['tool_use_id'] not in vis): vis.add(b.get('tool_use_id'));img+=imagens([b])
        if d.get('type')!='assistant' or not m.get('id') or m.get('model')=='<synthetic>': continue
        u=m.get('usage') or {}
        if m['id'] not in ids: ids[m['id']]=len(S);S.append(dict(h=(d.get('timestamp') or '')[:19],o=0,img=img,uso=[],final=False,v=set()));img=0
        s=S[ids[m['id']]];s.update(o=max(s['o'],u.get('output_tokens',0)),i=u.get('input_tokens',0),w=u.get('cache_creation_input_tokens',0),r=u.get('cache_read_input_tokens',0))
        for b in c or ():
            if b.get('type')!='tool_use' or b.get('id') in s['v']: continue
            s['v'].add(b.get('id'));q=b.get('input') or {};t=b['name'];a=str(q.get('file_path') or '').replace('\\','/');cm=str(q.get('command') or '')
            if t=='Write' and a.endswith(('.sh','.ps1','.py')): sh[a.split('/')[-1]]=str(q.get('content') or '')
            for x in set(re.findall(r'[\w.-]+\.(?:sh|ps1|py)',cm)): cm+='\n'+sh.get(x,'')   # o comando costuma estar num arquivo .sh escrito antes
            n+=slug in a or voz in a or slug in cm;s['final']|=bool(re.search(rf'estudio\.py["\']?\s+final\s+["\']?{re.escape(slug)}',cm))
            s['uso'].append(('img' if t=='Read' and a.lower().endswith(('.png','.jpg','.jpeg','.webp')) else 'cmd' if t in('PowerShell','Bash') else t,a if t=='Read' else ''))
    for s in S: s.pop('v')
    return f,S,n
def soma(S):
    """S: passos em ordem, de uma conversa so"""
    X=lambda k:sum(s[k] for s in S);ctx=[s['i']+s['w']+s['r'] for s in S];n=len(S);f=[[u[0] for u in s['uso']] for s in S]
    return dict(passos=n,entrada=X('i'),saida=X('o'),cache_escrito=X('w'),cache_lido=X('r'),peso=round(5*X('o')+X('i')+2*X('w')+.1*X('r')),imagens=X('img'),ferramentas=sum(map(len,f)),arquivos=len({u[1] for s in S for u in s['uso'] if u[1] and u[0]!='img'}),
     _ctx=sum(ctx),compactacoes=sum(1 for a,b in zip(ctx,ctx[1:]) if 0<b<.7*a),cache_perdido=sum(S[k]['w'] for k in range(1,n) if ctx[k]>60000 and S[k]['w']>.5*ctx[k] and ctx[k]>=.7*ctx[k-1]),
     avulsos=sum(len(x)==1 for x in f),comando_seguido=sum(x==['cmd'] and y==['cmd'] for x,y in zip(f,f[1:])),imagem_separada=sum(bool(y) and 'img' in y and 'cmd' not in y[:y.index('img')] and bool(x) and x[-1]=='cmd' for x,y in zip(f,f[1:])))
def junta(L):
    R=Counter()
    for x in L: R.update(x)
    R=dict(R);R['contexto_medio']=round(R.pop('_ctx',0)/max(R.get('passos',0),1));return {k:R.get(k,0) for k,_ in CAMPOS}
def mede(slug,desde='',ate=''):
    """conversas em que o video e o assunto principal, com os ajudantes delas: (ate o final, inteira, quantas conversas e ajudantes)"""
    F=registros()
    with ProcessPoolExecutor(min(8,os.cpu_count() or 4)) as ex: L=[x for x in ex.map(passos,[(f,slug) for f in F]) if x[1]]
    dona=lambda f:f.split('/subagents/')[0].removesuffix('.jsonl');C={}
    for f,S,n in L: C.setdefault(dona(f),[0,[]]);C[dona(f)][0]+=n;C[dona(f)][1].append((f,[s for s in S if s['h']>=desde and (not ate or s['h']<=ate)]))
    mx=max((n for n,_ in C.values()),default=0);Q=[S for n,V in C.values() if n>=max(5,mx*.34) for _,S in V if S]   # citar o video de passagem nao conta
    fim=max((s['h'] for S in Q for s in S if s['final']),default='');T=[[s for s in S if s['h']<=fim] for S in Q] if fim else []
    return junta(map(soma,filter(None,T))) if fim else None,junta(map(soma,Q)) if Q else None,len(Q)
def num(x): return f'{x:,}'.replace(',','.')
def tabela(V,extra=()):
    print('| Métrica | '+' | '.join(V)+' |\n|---|'+'---:|'*len(V));print('| Cenas (novas) | '+' | '.join(f"{x.get('cenas','?')} ({x.get('novas','?')})" if x else '' for x in extra)+' |') if extra else None;[print(f'| {t} | '+' | '.join(num(v.get(k,0)) if v else 'sem dado' for v in V.values())+' |') for k,t in CAMPOS]
def main(a):
    if not a or a[0].startswith('-'): sys.exit(__doc__)
    op=lambda k:a[a.index(k)+1] if k in a and a.index(k)+1<len(a) else '';slug=a[0];F,T,n=mede(slug,op('--desde'),op('--ate'));B=json.load(open(BASE,encoding='utf-8')) if os.path.exists(BASE) else {}
    if not T: sys.exit(f'nenhuma conversa sobre {slug} nos registros deste computador. O video foi feito no outro? Rodar la')
    print(f'{slug}: {n} conversa(s) ou ajudante(s). Tokens, passos, imagens e ferramentas sao medidos; o peso e conta nossa. Custo em dinheiro: o registro nao informa.\n')
    R=[k for k,v in B.items() if k!=slug and v.get('referencia')];V={**{k:B[k]['ate_o_final'] for k in R},**({slug+' até o final':F} if F else {}),slug+' inteiro':T};tabela(V,[B.get(k,B.get(slug,{})) for k in V] if B else ())
    if R and F:
        m=sum(B[k]['ate_o_final']['peso'] for k in R)/len(R);print(f"\nPeso até o final contra a média das referências: {F['peso']/m-1:+.0%}. Um vídeo só não prova: comparar também cenas novas, criaturas novas e pedidos de correção.")
    if '--guarda' in a:
        B[slug]={**{k:v for k,v in B.get(slug,{}).items() if k not in('ate_o_final','conversa_inteira')},'ate_o_final':F,'conversa_inteira':T};os.makedirs(os.path.dirname(BASE),exist_ok=True)
        with open(BASE,'w',encoding='utf-8',newline='\n') as g: json.dump(B,g,ensure_ascii=False,indent=1);g.write('\n')
        print('\nguardado em docs/testes/consumo/base.json')
if __name__=='__main__': main(sys.argv[1:])
