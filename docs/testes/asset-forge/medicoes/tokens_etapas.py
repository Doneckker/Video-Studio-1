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
# etapas pelo horario do registro (UTC)
E=[('analise do projeto e linha de base',lambda h:h>='23:43' and h<'23:46:00' or '00:15:21'<=h<'00:15:50'),('instalar e configurar (1 vez so)',lambda h:'23:46:00'<=h or h<'00:15:21' or '00:15:50'<=h<'00:19:00'),('usar o Asset Forge nos 3 assets',lambda h:'00:19:00'<=h<'00:30:22' or '00:31:41'<=h<'00:31:55' or h>='00:32:11'),('fazer as 3 pecas em codigo',lambda h:'00:30:22'<=h<'00:31:41' or '00:31:55'<=h<'00:32:11')]
G={n:[0,0,0,0] for n,_ in E}
for k in O:
    r=M[k]
    for n,f in E:
        if f(r[0]): g=G[n];g[0]+=1;g[1]+=r[1];g[2]+=r[3];g[3]+=r[4];break
for n,g in G.items(): print(f'{n:36s} passos {g[0]:3d} saida {g[1]:6d} cache escrito {g[2]:7d} cache lido {g[3]:8d}')
print('TOTAL passos',len(O),'saida',sum(M[k][1] for k in O),'escrito',sum(M[k][3] for k in O),'lido',sum(M[k][4] for k in O))
for k in O[-9:]: print(M[k][0],M[k][1],' ; '.join(M[k][5])[:90])