"""GLB -> formato do motor (T triangulos, C cor por triangulo em luz linear, E brilho). Nao altera o motor.
uso: converte.py entrada.glb saida.npz altura [cores] [--luz]"""
import sys,json,numpy as np,trimesh
def carrega(f):
    s=trimesh.load(f,process=False);P=[]
    for g in (s.dump() if isinstance(s,trimesh.Scene) else [s]): P.append(g)
    return P
def cor(g,T,F):
    n=len(F);r=np.random.default_rng(1).dirichlet((1,1,1),24);v=g.visual;mat=getattr(v,'material',None);tex=getattr(mat,'baseColorTexture',None) or getattr(mat,'image',None)
    if tex is not None and getattr(v,'uv',None) is not None:
        im=np.asarray(tex.convert('RGB'),float)/255;h,w=im.shape[:2];uv=np.asarray(v.uv)[F];p=np.einsum('sk,nkj->nsj',r,uv)
        x=np.clip((p[...,0]%1)*w,0,w-1).astype(int);y=np.clip((1-p[...,1]%1)*h,0,h-1).astype(int);c=im[y,x]**2.2
        return np.median(c,axis=1),c.std(axis=1).mean()
    if v.kind=='vertex': return ((np.asarray(v.vertex_colors)[F][...,:3]/255.)**2.2).mean(1),0.
    return np.full((n,3),.2),0.
def quantiza(C,k,it=25):
    X=C**(1/2.2);r=np.random.default_rng(2);c=X[r.choice(len(X),min(k,len(X)),replace=False)]
    for _ in range(it):
        i=((X[:,None]-c[None])**2).sum(-1).argmin(1)
        for j in range(len(c)):
            if (i==j).any(): c[j]=X[i==j].mean(0)
    return c[i]**2.2
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if not x.startswith('--')];TT=[];CC=[];var=0
    for g in carrega(a[0]):
        F=np.asarray(g.faces);T=np.asarray(g.vertices)[F];c,var=cor(g,T,F);TT.append(T);CC.append(c)
    T=np.concatenate(TT);C=np.concatenate(CC);ar=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1);ok=ar>1e-12;T,C=T[ok],C[ok]
    v=T.reshape(-1,3);lo,hi=v.min(0),v.max(0);e=float(a[2])/(hi[1]-lo[1]);T=(T-[(lo[0]+hi[0])/2,lo[1],(lo[2]+hi[2])/2])*e
    if len(a)>3 and int(a[3]): C=quantiza(C,int(a[3]))
    E=np.zeros(len(T))
    if '--luz' in sys.argv: s=C**(1/2.2);q=(s[:,0]>.62)&(s[:,0]-s[:,2]>.28);E[q]=1.1;print('triangulos acesos',int(q.sum()))
    np.savez_compressed(a[1],T=T,C=C,E=E);print(json.dumps(dict(tri=len(T),descartados=int((~ok).sum()),extensao_original=[round(float(x),3) for x in hi-lo],tamanho_final=[round(float(x),1) for x in np.ptp(T.reshape(-1,3),axis=0)],variacao_textura=round(float(var),4))))