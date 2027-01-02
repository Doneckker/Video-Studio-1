import json,glob,os
D='/mnt/c/Users/USUARIO/.claude/projects/C--Users-USUARIO-Documents-Alem-Da-Fogueira/ID-DA-CONVERSA'
def le(f):
    M={};O=[]
    for l in open(f,encoding='utf-8',errors='replace'):
        if '"assistant"' not in l: continue
        try: d=json.loads(l)
        except ValueError: continue
        if d.get('type')!='assistant': continue
        m=d['message'];u=m.get('usage') or {};k=m.get('id')
        if k not in M: M[k]=[d.get('timestamp','')[:19],0,0,0,0,[],m.get('model')];O.append(k)
        r=M[k];r[1]=max(r[1],u.get('output_tokens',0));r[2]=u.get('input_tokens',0);r[3]=u.get('cache_creation_input_tokens',0);r[4]=u.get('cache_read_input_tokens',0)
        for b in m.get('content') or []:
            if isinstance(b,dict) and b.get('type')=='tool_use': r[5].append(str(b['input'].get('description') or b['input'].get('file_path','').split('\\')[-1] or b['name'])[:44])
    return [M[k] for k in O]
R=le(D+'.jsonl');s=lambda X:(len(X),)+tuple(sum(r[i] for r in X) for i in(1,2,3,4))
print('conversa inteira (passos, saida, entrada, cache escrito, cache lido)',s(R),'de',R[0][0],'ate',R[-1][0])
for f in glob.glob(D+'/subagents/*.jsonl'): print('ajudante',os.path.basename(f)[:24],s(le(f)))
i=next(k for k,r in enumerate(R) if any('Fecha a conta dos tokens' in x for x in r[5]))
print('ate fechar a conta',s(R[:i+1]))
print('--- passos depois')
for r in R[i+1:]: print(r[0][11:],'saida',r[1],'esc',r[3],'lido',r[4],'|',' ; '.join(dict.fromkeys(r[5]))[:170])