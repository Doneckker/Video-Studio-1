import sys,ast,re,glob,json,os
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tokens_modelagem import B,PRIM,textos
N={'05541864':'Elden Ring mente','323b41d8':'sessao 29/12 a','f9691ba7':'sessao 29/12 b','8cbd9876':'Gundyr (VM placa)','f2c3f94c':'roupa Elden Ring','60ca4ec6':'23 minutos','d5056ee9':'Journey','714b5c66':'lobo Sif'}
def le(f):
    M={}
    for l in open(f,encoding='utf-8',errors='replace'):
        if '"assistant"' not in l: continue
        try: d=json.loads(l)
        except ValueError: continue
        if d.get('type')!='assistant': continue
        m=d['message'];u=m.get('usage') or {};r=M.setdefault(m.get('id'),[0,0,0,{}])
        r[0]=max(r[0],u.get('output_tokens',0));r[1]=u.get('cache_read_input_tokens',0);r[2]=u.get('cache_creation_input_tokens',0)
        for b in m.get('content') or []:
            if isinstance(b,dict) and b.get('type')=='tool_use': r[3][b.get('id')]='\n'.join(textos(b.get('input')))
    P=dict(passos=0,saida=0,lido=0,escrito=0);Q=dict(P);R=dict(P)
    def soma(D,r): D['passos']+=1;D['saida']+=r[0];D['lido']+=r[1];D['escrito']+=r[2]
    for r in M.values():
        soma(P,r);s='\n'.join(r[3].values());mod=0
        for p in re.split(r'\n(?=def )',s):
            n=re.match(r'def (\w+)',p)
            if n and not n[1].startswith('s_') and 'tela(' not in p and PRIM.search(p): mod+=len(p)
        if mod: soma(Q,r)
        if mod and mod>.5*len(s): soma(R,r)
    return os.path.basename(f)[:8],P,Q,R
if __name__=='__main__':
    fs=[f for f in glob.glob(B+'/*.jsonl') if os.path.basename(f)[:8] in N]
    with Pool(8) as p: L=p.map(le,fs,1)
    print('%-20s %6s %8s %10s | com modelagem: %5s %8s %10s | so modelagem: %4s %8s'%('sessao','passos','saida','cache lido','pass.','saida','cache lido','pass','saida'))
    S=[0]*8
    for n,P,Q,R in sorted(L,key=lambda x:N[x[0]]):
        v=[P['passos'],P['saida'],P['lido'],Q['passos'],Q['saida'],Q['lido'],R['passos'],R['saida']];S=[a+b for a,b in zip(S,v)]
        print('%-20s %6d %8d %10d | %19d %8d %10d | %17d %8d'%(N[n],*v))
    print('TOTAL',S,'| passos com modelagem %.1f%%, saida %.1f%%, cache lido %.1f%%'%(100*S[3]/S[0],100*S[4]/S[1],100*S[5]/S[2]))
    D=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'referencia-copia/scripts/3d')
    def fonte(a,ns):
        s=open(a,encoding='utf-8').read();return {n.name:len(ast.get_source_segment(s,n) or '') for n in ast.parse(s).body if isinstance(n,ast.FunctionDef) and re.search(ns,n.name)}
    for a,ns in((D+'/gigantes.py','coloss|^g_|^_g|pedra'),(D+'/moderno.py','^_?moto$|roda'),(D+'/pecas.py','^casa$|^blocos$|^janela_$'),('/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Video-Studio-colosso/scripts/3d/cenas/dark_souls_2_elevador.py','^_catedral$')):
        f=fonte(a,ns);print(os.path.basename(a),{k:f'{v} car ~{round(v/1.75)} tok' for k,v in f.items()})