"""python3 scripts/3d/confere_cabelo.py [tipos]: procura pele aparecendo onde devia ter cabelo, no Donecker e em cada tipo de povo.py.
Pinta de rosa a parte da cabeca que e do cabelo, olha de 12 lados e 3 alturas e conta os pontos rosa. A folha fica em out/cabelo.png"""
import sys,os,math,cv2,numpy as np,multiprocessing as mp
import povo;from pecas import *
from cabelo import CC,CR
LIMITE=60;PV=np.array([0,6.95,0]);LZ=dict(sun=(0,1,.3),sunc=(.8,.8,.8,.9),amb=((.4,.4,.4),(.5,.5,.5)),fog=((.03,.03,.03),.0005,(.03,.03,.03),.7),fires=[],expo=1.)
def do_cabelo(P,careca):
    """quais pontos do cranio ficam acima da linha do cabelo: testa, tempora, volta da orelha e nuca"""
    d=(P-CC)/CR;r=np.linalg.norm(d,axis=1);az=np.abs(np.degrees(np.arctan2(d[:,0],d[:,2])));el=np.degrees(np.arcsin(np.clip(d[:,1]/r,-1,1)))
    k=(el>np.interp(az,[0,40,62,76,84,100,112,180],[46,42,30,12,12,12,-22,-30]))&(r<1.09);return k&(az>100)&(el<8) if careca else k
def confere(n):
    q=povo.TIPOS.get(n)
    if q: o,C,J,E=povo._corpo(n);k=np.isin(J,['head','hat']);T,C,E=o[k],C[k],E[k]
    else: T,C,E=posed({},'neutro',sem=('hat','sword'))[:3]
    T,C,E=[np.array(v,float) for v in(T,C,E)];casa=lambda P:(P-PV)/1.14+PV;d=np.abs((casa(T)-CC)/CR)**(2/.87);cr=(np.abs(d.sum(-1)-1)<.012).all(1);t,c=T[cr],C[cr]   # cranio: os 3 cantos na superficie da cabeca
    for _ in range(2): a,b,e=t[:,0],t[:,1],t[:,2];x,y,z=(a+b)/2,(b+e)/2,(e+a)/2;t=np.concatenate([np.stack(v,1) for v in((a,x,z),(x,b,y),(z,y,e),(x,y,z))]);c=np.tile(c,(4,1))
    ok=do_cabelo(casa(t.mean(1)),bool(q) and q['cab']=='careca');c[ok]=(1,0,1);T=np.concatenate([T[~cr],t]);C=np.concatenate([C[~cr],c]);E=np.concatenate([E[~cr],ok*1.]);L=[];s=0
    for alt in(-8,25,62):
        for lado in range(0,360,30):
            a,b=math.radians(lado),math.radians(alt);m=np.array([0,8.35,0]);i=render(T,C,E,170,170,tuple(m+11*np.array([math.sin(a)*math.cos(b),math.sin(b),math.cos(a)*math.cos(b)])),tuple(m),25,ss=2,**LZ).copy();s+=int(((i[...,0]>150)&(i[...,2]>150)&(i[...,1]<120)).sum());L.append(i)
    return n,s,np.vstack([np.hstack(L[j:j+12]) for j in(0,12,24)])
if __name__=='__main__':
    with mp.Pool(4) as p: R=p.map(confere,sys.argv[1:] or ['donecker',*povo.TIPOS],1)
    for n,s,_ in R: print(f'{n:14}{s:6}  {"ok" if s<=LIMITE else "PELE APARECENDO: ver out/cabelo.png"}')
    f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../out');os.makedirs(f,exist_ok=True);cv2.imwrite(f+'/cabelo.png',np.vstack([x[2] for x in R])[:,:,::-1]);sys.exit(any(s>LIMITE for _,s,_ in R))
