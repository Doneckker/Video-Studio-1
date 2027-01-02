import json,os
B='/mnt/c/Users/USUARIO/.claude/projects/C--Users-USUARIO-Documents-Alem-Da-Fogueira/ID-DA-CONVERSA.jsonl'
M={};O=[]
for l in open(B,encoding='utf-8',errors='replace'):
    if '"assistant"' not in l: continue
    try: d=json.loads(l)
    except ValueError: continue
    if d.get('type')!='assistant': continue
    m=d['message'];u=m.get('usage') or {};k=m.get('id')
    if k not in M: M[k]=[d.get('timestamp','')[11:19],0,0,0,0,[]];O.append(k)
    r=M[k];r[1]=max(r[1],u.get('output_tokens',0));r[2]=u.get('input_tokens',0);r[3]=u.get('cache_creation_input_tokens',0);r[4]=u.get('cache_read_input_tokens',0)
    for b in m.get('content') or []:
        if isinstance(b,dict) and b.get('type')=='tool_use': r[5].append(str(b['input'].get('description') or b['input'].get('file_path','').split('\\')[-1] or b['name'])[:46])
for k in O: r=M[k];print(r[0],'saida',r[1],'escrito',r[3],'lido',r[4],'|',' ; '.join(dict.fromkeys(r[5]))[:150])
print('TOTAL passos',len(O),'saida',sum(M[k][1] for k in O),'entrada',sum(M[k][2] for k in O),'escrito',sum(M[k][3] for k in O),'lido',sum(M[k][4] for k in O))