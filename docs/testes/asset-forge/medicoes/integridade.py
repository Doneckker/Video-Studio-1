import sys,os,numpy as np,trimesh
from collections import Counter
T=sys.argv[1]
for n in sys.argv[2:]:
    f=T+rf'\resultados\modelos\{n}.glb'
    if not os.path.isfile(f): print(n,'ainda nao existe');continue
    s=trimesh.load(f,process=False);g=s.dump()[0] if isinstance(s,trimesh.Scene) else s;mt=g.visual.material
    tx={k:getattr(getattr(mt,k,None),'size',None) for k in('baseColorTexture','metallicRoughnessTexture','normalTexture','occlusionTexture','emissiveTexture')}
    w=trimesh.Trimesh(np.round(g.vertices,6),g.faces,process=False);w.merge_vertices(merge_tex=True,merge_norm=True,digits_vertex=5)
    e=Counter(map(tuple,np.sort(w.edges,axis=1)));c=Counter(e.values())
    comp=sorted((len(x) for x in trimesh.graph.connected_components(w.face_adjacency,nodes=np.arange(len(w.faces)),min_len=1)),reverse=True)
    print(f'{n}: {os.path.getsize(f)/1e6:.2f} MB, malhas {len(s.geometry) if isinstance(s,trimesh.Scene) else 1}, tri {len(g.faces)}, fechada {w.is_watertight}, arestas de borda {c.get(1,0)}, arestas com 3+ faces {sum(v for k,v in c.items() if k>2)}, degeneradas {int((w.area_faces<1e-12).sum())}, pecas soltas {comp[:6]}, esqueleto {"nao" if b"skins" not in open(f,"rb").read(200000) else "sim"}')
    print('   texturas',{k:v for k,v in tx.items() if v},'| eixos (x,y,z)',np.round(np.ptp(g.vertices,axis=0),3),'| base y',round(float(g.vertices[:,1].min()),3))