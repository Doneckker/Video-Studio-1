"""python3 scripts/3d/confere_saltos.py <slug> [cena ...] [--video caminho]: procura, na previa pronta, coisa que surge, some ou muda de lugar de um quadro para o outro.
Compara cada quadro com os dois de antes e os dois de depois, em blocos: movimento rapido muda varios quadros seguidos, salto muda um so. Troca de cena nao conta.
Lista cena e segundo e grava out/<slug>/saltos.png com o antes e o depois de cada um. Corte de camera, luz que pisca e legenda tambem aparecem: olhar a imagem e decidir."""
import sys,os,subprocess,cv2,numpy as np
import film
W,H,B=216,384,24
def saltos(slug,so=(),video=None,lim=16.):
    film.carrega(slug);cs,sc,ws=film.timeline(slug);ini=[a for a,_ in sc];ruim=[c for c in so if c not in cs]
    if ruim: sys.exit(f'cena que nao existe: {", ".join(ruim)}')
    v=video or f'{film.ROOT}/out/{slug}/previa.mp4'
    if not os.path.exists(v): sys.exit(f'falta {v}: rode a previa antes')
    q=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',v,'-vf',f'scale={W}:{H}','-an','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True,check=True).stdout,np.uint8).reshape(-1,H,W,3).astype(np.int16)
    d=np.stack([np.abs(q[i+1]-q[i]).mean(2).reshape(H//B,B,W//B,B).mean((1,3)) for i in range(len(q)-1)]);L=[]
    for i in range(2,len(d)-2):
        e=d[i]-2.2*np.max([d[i-2],d[i-1],d[i+1],d[i+2]],0);e[11:12]=0   # linha da legenda
        t=(i+1)/30;c=max(j for j,a in enumerate(ini) if a<=t+.02);x=t-ini[c]
        if e.max()>lim and x>=.05 and (not so or cs[c] in so): L.append((i+1,cs[c],x,int((e>lim).sum()),float(e.max())))
    return q,L
def folha(q,L,arq,col=5):
    F=[]
    for f,c,x,*_ in L: im=np.hstack([q[f-1],q[f]]).astype(np.uint8).copy();cv2.putText(im,f'{c[:14]} {x:.2f}',(4,14),0,.42,(255,255,255),1,cv2.LINE_AA);F.append(im)
    while len(F)%col: F.append(np.zeros_like(F[0]))
    cv2.imwrite(arq,np.vstack([np.hstack(F[i:i+col]) for i in range(0,len(F),col)])[:,:,::-1])
if __name__=='__main__':
    a=sys.argv[1:];video=a.pop(a.index('--video')+1) if '--video' in a else None;a=[x for x in a if x!='--video']
    if not a: sys.exit(__doc__)
    q,L=saltos(a[0],a[1:],video)
    for f,c,x,n,e in L: print(f'{c:20s}{x:6.2f}s  {n:2d} blocos  salto {e:4.0f}'+('   OLHAR' if n>=6 or e>60 else ''))
    if L: folha(q,L,f'{film.ROOT}/out/{a[0]}/saltos.png')
    print(f'{len(L)} saltos'+(f': out/{a[0]}/saltos.png' if L else ''))
