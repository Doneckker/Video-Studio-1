"""gasto do video, so a partir do pedido dele; e, para comparar, as outras conversas da pasta"""
import json,glob,os,sys
P='/mnt/c/Users/USUARIO/.claude/projects/C--Users-USUARIO-Documents-Alem-Da-Fogueira/';ID='ID-DA-CONVERSA';INI='2027-01-02T00:50:40'
def le(f,ini=''):
    M={};img=0;vis=set();txt=''
    for l in open(f,encoding='utf-8',errors='replace'):
        try: d=json.loads(l)
        except ValueError: continue
        h=(d.get('timestamp') or '')[:19];m=d.get('message') or {};c=m.get('content')
        if d.get('type')=='user' and not txt:
            q=c if isinstance(c,str) else ' '.join(b.get('text','') for b in c or [] if isinstance(b,dict));txt=q.strip()[:110].replace('\n',' ')
        if h<ini: continue
        if d.get('type')=='user' and isinstance(c,list):
            for b in c:
                if isinstance(b,dict) and b.get('type')=='tool_result' and b.get('tool_use_id') not in vis:
                    vis.add(b.get('tool_use_id'));k=b.get('content');img+=sum(1 for z in k if isinstance(z,dict) and z.get('type')=='image') if isinstance(k,list) else 0
        if d.get('type')=='assistant' and not d.get('isSidechain'):
            u=m.get('usage') or {};k=m.get('id');r=M.setdefault(k,[h,0,0,0,0]);r[1]=max(r[1],u.get('output_tokens',0));r[2]=u.get('input_tokens',0);r[3]=u.get('cache_creation_input_tokens',0);r[4]=u.get('cache_read_input_tokens',0)
    return list(M.values()),img,txt
S=lambda R:tuple(sum(r[i] for r in R) for i in(1,2,3,4));W=lambda R:sum(5*r[1]+r[2]+2*r[3]+.1*r[4] for r in R)
R,im,_=le(P+ID+'.jsonl',INI);print('VIDEO passos',len(R),'imagens',im,'saida/entrada/escrita/lida',S(R),'peso',round(W(R)),R[0][0],R[-1][0]);print('  peso por tipo: saida',5*S(R)[0],'escrita',2*S(R)[2],'releitura',round(.1*S(R)[3]))
for f in glob.glob(P+ID+'/subagents/*.jsonl'):
    A,_,_=le(f,INI)
    if not A:
        A=[]
        for l in open(f,encoding='utf-8'):
            d=json.loads(l)
            if (d.get('timestamp') or '')[:19]>=INI and d.get('type')=='assistant': u=d['message']['usage'];A.append((d['message']['id'],u))
        D={k:u for k,u in A};A=[['',u.get('output_tokens',0),u.get('input_tokens',0),u.get('cache_creation_input_tokens',0),u.get('cache_read_input_tokens',0)] for u in D.values()]
    if A: print('  ajudante',len(A),S(A),'peso',round(W(A)))
T,_,_=le(P+ID+'.jsonl');print('CONVERSA INTEIRA',len(T),S(T),'peso',round(W(T)))
if '--outras' in sys.argv:
    for f in sorted(glob.glob(P+'*.jsonl'),key=os.path.getmtime)[-14:]:
        if ID in f: continue
        R,im,tx=le(f)
        if len(R)>40: print(os.path.basename(f)[:8],len(R),'passos',im,'img','peso',round(W(R)),S(R),'|',tx)