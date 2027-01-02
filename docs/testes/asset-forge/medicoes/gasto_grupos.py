import json,glob
from collections import defaultdict
D='/mnt/c/Users/USUARIO/.claude/projects/C--Users-USUARIO-Documents-Alem-Da-Fogueira/ID-DA-CONVERSA'
FIXO=66821
def grupo(n):
    if n.startswith('mcp__Claude_Browser__'): return 'navegador embutido'
    if n in('WebSearch','WebFetch'): return 'pesquisa na web'
    if n in('Read','Grep','Glob','Write','Edit','SendUserFile'): return 'arquivos e imagens'
    if n=='PowerShell': return 'comandos e codigo'
    if n in('Agent','Task','SubagentHandback'): return 'ajudante'
    return 'conversa, raciocinio e resto'
def tam(c):
    if isinstance(c,str): return len(c)/3.2
    if isinstance(c,list): return sum(1500 if isinstance(b,dict) and b.get('type')=='image' else tam(b.get('text') or b.get('content') or '') if isinstance(b,dict) else 0 for b in c)
    return 0
COD=('Faz as três peças em código','Corrige os dois defeitos','Modela a cabeça','Corrige o brilho','Deixa a grade','testa as três opções')
FOR=('conceito','Gera os modelos','gera a criatura','Gera a criatura','Liga de novo','ComfyUI','Asset Forge','FLUX','perfis','Baixa','Converte','Move os modelos','VAE','Instala','GLB','Blender','prévia','lote')
steps={};ordem=[];dono={};pend=defaultdict(float);vis=set()
for l in open(D+'.jsonl',encoding='utf-8',errors='replace'):
    try: d=json.loads(l)
    except ValueError: continue
    m=d.get('message') or {};c=m.get('content')
    if d.get('type')=='user' and not d.get('isSidechain'):
        if isinstance(c,list):
            for b in c:
                if isinstance(b,dict) and b.get('type')=='tool_result':
                    if b.get('tool_use_id') in vis: continue
                    vis.add(b.get('tool_use_id'));pend[dono.get(b.get('tool_use_id'),'conversa, raciocinio e resto')]+=tam(b.get('content'))
                else: pend['conversa, raciocinio e resto']+=tam([b])
        else: pend['conversa, raciocinio e resto']+=tam(c)
    elif d.get('type')=='assistant' and not d.get('isSidechain'):
        k=m.get('id');u=m.get('usage') or {}
        if k not in steps: steps[k]=dict(h=d.get('timestamp','')[:19],o=0,pend=dict(pend),t=[],x=0);ordem.append(k);pend=defaultdict(float)
        s=steps[k];s['o']=max(s['o'],u.get('output_tokens',0));s['i']=u.get('input_tokens',0);s['w']=u.get('cache_creation_input_tokens',0);s['r']=u.get('cache_read_input_tokens',0)
        for b in c or []:
            if b.get('type')=='tool_use' and b['id'] not in dono:
                n=len(json.dumps(b['input'],ensure_ascii=False))/3.2;dono[b['id']]=grupo(b['name']);s['t'].append((grupo(b['name']),n,str(b['input'].get('description',''))))
G=defaultdict(float);ctx=defaultdict(float);P=defaultdict(float);ant=0
for k in ordem:
    s=steps[k];tot=s['i']+s['w']+s['r']
    if tot<ant*.7: ctx=defaultdict(float)
    ant=tot;e=s['pend'];z=sum(e.values()) or 1
    fx=min(FIXO,s['r']);G['instrucoes fixas']+=fx*.1
    sc=sum(ctx.values());resto=s['r']-fx
    for g,v in(ctx.items() if sc else [('conversa, raciocinio e resto',1)]): G[g]+=.1*resto*v/(sc or 1)
    for g,v in(e.items() if e else [('conversa, raciocinio e resto',1)]): G[g]+=2*s['w']*v/z;ctx[g]+=s['w']*v/z
    G['conversa, raciocinio e resto']+=s['i'];nt=sum(x[1] for x in s['t']);txt=max(s['o']-nt,0);f=s['o']/max(nt+txt,1)
    for g,n,ds in s['t']:
        G[g]+=5*n*f
        q='codigo' if any(w in ds for w in COD) else 'asset forge' if any(w in ds for w in FOR) else 'outros';P[('refeita' if s['h']>'2027-01-02T00:36:40' else 'teste',q)]+=n*f
    G['conversa, raciocinio e resto']+=5*txt*f
for f in glob.glob(D+'/subagents/*.jsonl'):
    M={}
    for l in open(f,encoding='utf-8',errors='replace'):
        d=json.loads(l);m=d.get('message') or {}
        if d.get('type')=='assistant': u=m['usage'];q=M.setdefault(m['id'],[0,0,0,0]);q[0]=max(q[0],u['output_tokens']);q[1]=u.get('cache_creation_input_tokens',0);q[2]=u.get('cache_read_input_tokens',0);q[3]=u.get('input_tokens',0)
    v=sum(5*a+2*b+.1*c+e for a,b,c,e in M.values());G['ajudante']+=v;print('ajudante',len(M),'passos, peso',round(v))
T=sum(G.values());print('PESO TOTAL',round(T))
for g,v in sorted(G.items(),key=lambda x:-x[1]): print(f'{g:32s}{v:12.0f} {100*v/T:5.1f}%')
S=list(steps.values());pz=lambda X:round(sum(5*s['o']+2*s['w']+.1*s['r']+s['i'] for s in X))
A=[s for s in S if s['h']<='2027-01-02T00:36:40'];B=[s for s in S if '2027-01-02T00:36:40'<s['h']<'2027-01-02T00:47:30'];C=[s for s in S if s['h']>='2027-01-02T00:47:30']
for n,X in(('teste ate a conta',A),('relatorio + criatura refeita',B),('esta pergunta',C)): print(n,len(X),'passos, saida',sum(s['o'] for s in X),'peso',pz(X))
print('peso por tipo: saida',sum(5*s['o'] for s in S),'escrita',sum(2*s['w'] for s in S),'releitura',round(sum(.1*s['r'] for s in S)))
for k,v in sorted(P.items()): print('saida em comandos',k,round(v))