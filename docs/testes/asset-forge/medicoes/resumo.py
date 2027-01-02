import json,sys
for n in sys.argv[2:]:
    j=json.load(open(sys.argv[1]+rf'\medicoes\{n}.json',encoding='utf-8-sig'));r=j if isinstance(j,list) else next((x for x in j.values() if isinstance(x,list) and x and isinstance(x[0],dict)),[j])
    for x in r:
        m=x.get('mesh') or {};print(n,'|',x.get('name'),'|',x.get('status'),'| img',x.get('seconds'),'| modelo',(x.get('timings') or {}).get('model_s'),'| tri',m.get('triangles'),'pecas',m.get('loose_pieces'),'maior',m.get('largest_piece_ratio'),'ext',m.get('extents'),'| probl',x.get('problems'),x.get('error',''),str(x.get('preview_error',''))[:80],'| vram',x.get('limited_by_vram'))
        for a in x.get('attempts',[]): print('    tentativa',a['seconds'],'s',a['slowest_steps'])