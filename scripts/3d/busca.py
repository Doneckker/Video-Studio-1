"""Acha uma cena, peca ou licao sem abrir os arquivos inteiros. uso, na raiz do projeto:
  python3 scripts/3d/busca.py moto capacete          cenas prontas, funcoes, pecas e licoes que falam de moto OU capacete
  python3 scripts/3d/busca.py moto capacete --todas  so o que tem todas as palavras
  python3 scripts/3d/busca.py --codigo caixa_jogo    o codigo de uma funcao so (ou arquivo:funcao, quando o nome se repete)
  python3 scripts/3d/busca.py --secao Som            uma parte dos guias (guia/, planos/ e README)
A palavra vale inteira, no singular ou no plural; 'acend*' vale pelo comeco. --max N muda o limite de linhas de cada grupo (padrao 12); --longo nao corta as linhas."""
import ast,glob,os,re,sys,unicodedata
AQUI=os.path.dirname(os.path.abspath(__file__))
def liso(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
def le(f):
    with open(f,encoding='utf-8') as h: return h.read()
def nome(f): return os.path.relpath(f,AQUI).replace(os.sep,'/')
def guias(): return [AQUI+'/README.md',*sorted(glob.glob(AQUI+'/guia/*.md')),AQUI+'/planos/README.md']
def codigos(): return sorted(glob.glob(AQUI+'/*.py'))+sorted(glob.glob(AQUI+'/cenas/*.py'))
def funcoes():
    """(arquivo, no, texto) de cada funcao e constante escrita no primeiro nivel dos arquivos"""
    for f in codigos():
        t=le(f)
        for n in ast.parse(t).body:
            if isinstance(n,(ast.FunctionDef,ast.ClassDef)): yield f,n.name,n,t
            elif isinstance(n,ast.Assign):
                for a in n.targets:
                    if isinstance(a,ast.Name): yield f,a.id,n,t
def assinatura(n,quem):
    if not isinstance(n,ast.FunctionDef): return quem
    return f'{quem}({ast.unparse(n.args)})'
def blocos(t):
    """uma licao por item: junta as linhas de continuacao ao comeco dela"""
    B=[]
    for l in t.split('\n'):
        if l.startswith(('  ','\t')) and B and B[-1].startswith(('-','  -')) and not l.startswith('    '): B[-1]+=' '+l.strip()
        else: B.append(l)
    return B
def padrao(p):
    """a palavra inteira, no singular ou no plural ('moto' nao acha 'motor'); com * no fim vale o comeco ('acend*')"""
    p=liso(p);return re.compile(r'(?<![a-z0-9])'+(re.escape(p[:-1]) if p.endswith('*') else re.escape(p)+r'(e?s)?(?![a-z0-9])'))
def corta(s,pal,n=330):
    """linha comprida: o comeco dela e o trecho em volta da primeira palavra achada"""
    if len(s)<=n: return s
    x=[m.start() for p in pal if (m:=padrao(p).search(liso(s)))];i=min(x) if x and len(liso(s))==len(s) else 0
    return s[:n-3]+'...' if i<n-60 else s[:70]+' ... '+s[max(70,i-90):i+n-165]+'...'
def procura(pal,todas=False):
    P=[padrao(p) for p in pal];junta=all if todas else any
    tem=lambda s:junta(p.search(s) for p in P);conta=lambda s:sum(bool(p.search(s)) for p in P)
    G={'cenas prontas':[],'funcoes':[],'pecas e licoes':[]};video=''
    for l in le(AQUI+'/planos/README.md').split('\n'):
        if l.startswith('## '): video=l[3:]
        elif l.startswith('| `') and tem(liso(l)):
            c=[x.strip() for x in l.strip('|').split('|')];G['cenas prontas'].append((conta(liso(l)),f"{video}/{c[0].strip('`')} ({c[2]} s): {c[1]} Momentos: {', '.join(re.findall(r'`([^`]+)`:',c[3])) or 'nenhum'}"))
    for f,q,n,t in funcoes():
        d=(ast.get_docstring(n) or '').split('\n')[0] if isinstance(n,(ast.FunctionDef,ast.ClassDef)) else ''
        s=liso(q.replace('_',' ')+' '+q+' '+d)
        if tem(s): G['funcoes'].append((conta(s),f'{nome(f)}:{n.lineno} {assinatura(n,q)}'+(f'  # {d}' if d else '')))
    for f in guias()[:-1]:
        parte=''
        for b in blocos(le(f)):
            if b.startswith('#'): parte=b.lstrip('# ')
            elif tem(liso(b)): G['pecas e licoes'].append((conta(liso(b)),f'{nome(f)} [{parte}] {b.strip()}'))
    return {k:[x for _,x in sorted(v,key=lambda y:-y[0])] for k,v in G.items()}
def codigo(alvo):
    arq,_,q=alvo.rpartition(':');A=[(f,n,t) for f,k,n,t in funcoes() if k==q and (not arq or liso(arq).replace('.py','') in liso(nome(f)))]
    if not A: return f'nenhuma funcao chamada "{q}". Procurar com: busca.py {q}'
    if len(A)>1: return f'"{q}" existe em mais de um arquivo; escolher um:\n'+'\n'.join(f"  --codigo {nome(f)}:{q}" for f,_,_ in A)
    f,n,t=A[0];a=min([n.lineno,*(d.lineno for d in getattr(n,'decorator_list',[]))]);return f'# {nome(f)}, linhas {a} a {n.end_lineno}\n'+'\n'.join(t.split('\n')[a-1:n.end_lineno])
def secao(q):
    S=[]
    for f in guias():
        t=le(f).split('\n');i=0
        while i<len(t):
            m=re.match(r'(#+) (.*)',t[i])
            if m and liso(q) in liso(m[2]):
                j=i+1
                while j<len(t) and not ((x:=re.match(r'(#+) ',t[j])) and len(x[1])<=len(m[1])): j+=1
                S.append(f'# {nome(f)}\n'+'\n'.join(t[i:j]).strip());i=j
            else: i+=1
    if E:=[s for s in S if liso(s.split('\n')[1].lstrip('# '))==liso(q)]: S=E   # titulo igual ganha do parecido
    if len(S)>3: return f'{len(S)} partes tem "{q}" no titulo; escrever mais do nome:\n'+'\n'.join('  '+' > '.join(s.split('\n')[:2]) for s in S)
    return '\n\n'.join(S) or f'nenhuma parte com "{q}" no titulo'
def main(a):
    mx,longo,todas=12,'--longo' in a,'--todas' in a;a=[x for x in a if x not in('--longo','--todas')]
    if '--max' in a: i=a.index('--max');mx=int(a[i+1]);del a[i:i+2]
    if len(a)>1 and a[0]=='--codigo': return '\n\n'.join(codigo(x) for x in a[1:])
    if len(a)>1 and a[0]=='--secao': return secao(' '.join(a[1:]))
    if not a or a[0].startswith('-'): return __doc__
    T=[]
    for k,v in procura(a,todas).items():
        T.append(f'== {k}: {len(v)}'+(f', mostrando {mx}' if len(v)>mx else ''));T+=[x if longo else corta(x,a) for x in v[:mx]]
    return '\n'.join(T)
if __name__=='__main__': print(main(sys.argv[1:]))
