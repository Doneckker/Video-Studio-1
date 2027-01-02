import json,re,glob,os,statistics as st
from multiprocessing import Pool
B='/mnt/c/Users/USUARIO/.claude/projects/C--Users-USUARIO-Documents-Alem-Da-Fogueira'
PRIM=re.compile(r'\b(lathe|box|quad|tube|mecha|static|poly|slab|blocos)\s*\(')
def textos(v):
    if isinstance(v,str): yield v
    elif isinstance(v,dict):
        for k,x in v.items():
            if k!='old_string': yield from textos(x)
    elif isinstance(v,list):
        for x in v: yield from textos(x)
def le(f):
    M={}
    for l in open(f,encoding='utf-8',errors='replace'):
        if '"assistant"' not in l: continue
        try: d=json.loads(l)
        except ValueError: continue
        if d.get('type')!='assistant': continue
        m=d['message'];r=M.setdefault(m.get('id'),[0,{}]);r[0]=max(r[0],(m.get('usage') or {}).get('output_tokens',0))
        for b in m.get('content') or []:
            if isinstance(b,dict): r[1][b.get('id') or json.dumps(b,sort_keys=True)[:300]]=b
    out=dict(mod=0,cena=0,outro=0,nmod=0,ncena=0);razao=[];tot=0
    for o,bl in M.values():
        tot+=o;car=0
        for b in bl.values():
            if b.get('type')=='text': car+=len(b.get('text',''))
            if b.get('type')!='tool_use': continue
            s='\n'.join(textos(b.get('input')));car+=len(s)
            for p in re.split(r'\n(?=def )',s):
                n=re.match(r'def (\w+)',p)
                if not n: out['outro']+=len(p);continue
                if n[1].startswith('s_') or 'tela(' in p: out['cena']+=len(p);out['ncena']+=1
                elif PRIM.search(p): out['mod']+=len(p);out['nmod']+=1
                else: out['outro']+=len(p)
        if car>4000 and o: razao.append(car/o)
    return os.path.relpath(f,B),tot,out,razao
if __name__=='__main__':
    fs=glob.glob(B+'/**/*.jsonl',recursive=True);print('arquivos',len(fs),'MB',sum(map(os.path.getsize,fs))//2**20)
    with Pool(12) as p: R=p.map(le,fs,1)
    rz=sorted(x for r in R for x in r[3]);cpt=st.median(rz[int(len(rz)*.75):]) if rz else 0
    print('caracteres por token: mediana %.2f, quarto superior %.2f, amostras %d'%(st.median(rz),cpt,len(rz)))
    print('%-24s %9s %6s %8s %6s %8s %8s'%('sessao','saida','nMod','tokMod','nCena','tokCena','%mod'))
    S=[0]*5
    for n,tot,o,_ in sorted(R):
        if o['nmod']+o['ncena']==0: continue
        a,b=o['mod']/cpt,o['cena']/cpt
        for i,v in enumerate((tot,o['nmod'],a,o['ncena'],b)): S[i]+=v
        print('%-24s %9d %6d %8d %6d %8d %7.1f%%'%(n[-24:] if 'agent' in n else n[:24],tot,o['nmod'],a,o['ncena'],b,100*a/max(tot,1)))
    print('TOTAL',[round(x) for x in S],'tokens por funcao de modelagem',round(S[2]/max(S[1],1)),'%% modelagem na saida %.1f'%(100*S[2]/S[0]))