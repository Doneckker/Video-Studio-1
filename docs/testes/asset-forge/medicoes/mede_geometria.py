import sys,os,time
sys.path.insert(0,os.getcwd())
import numpy as np
import pecas as P
def info(n,q):
    T,C,E=np.asarray(q[0]),np.asarray(q[1]),np.asarray(q[2])
    cores=len(np.unique((np.clip(C.reshape(-1,C.shape[-1]),0,1)**(1/2.2)*31).round().astype(int),axis=0))
    e=T.reshape(-1,3);d=e.max(0)-e.min(0)
    print(f"{n:28s} tri={len(T):6d} formaT={T.shape} formaC={C.shape} cores~{cores:4d} tam(x,y,z)={d.round(1)} ymin={e[:,1].min():.2f} brilho={int((E>0).sum())}")
def tenta(n,f):
    try:
        q=f(); q=q[0] if isinstance(q,tuple) and len(q)==2 else q
        info(n,q[:3])
    except Exception as x: print(f"{n:28s} ERRO {type(x).__name__}: {x}")
tenta('donecker',lambda:P.DN(P.idle(0.),'neutro',t=0.))
tenta('gente (encapuzado)',lambda:P.gente())
tenta('giant',lambda:P.giant(0.))
tenta('rei',lambda:P.rei(0.))
tenta('mesa',lambda:P.mesa())
def tt():
    m=P.M();P.torre(m,0,0,40,5,1);return P.static(m)
tenta('torre',tt)
tenta('casa',lambda:P.casa(10,14,1))
import importlib
def mod(n):
    try: return importlib.import_module(n)
    except Exception as x: print('modulo',n,'ERRO',type(x).__name__,x)
g=mod('gigantes');pv=mod('povo');lg=mod('lugares');jp=mod('japao');mo=mod('moderno');pi=mod('pistas')
if g: tenta('colosso',lambda:g.colosso(g.g_pe(0.),(0,0,0),0,1.,0,0.)); tenta('robo',lambda:g.robo(0.))
if pv: tenta('lampiao',lambda:pv.lampiao()); tenta('esqueleto',lambda:pv.esqueleto(P.idle(0.),(0,0,0),0,0.)); tenta('cavaleiro',lambda:pv.cavaleiro(P.idle(0.),(0,0,0),0,0.))
if lg: tenta('praca',lambda:lg.praca()); tenta('templo',lambda:lg.templo()); tenta('barraca',lambda:lg.barraca())
if jp: tenta('templo_fora',lambda:jp.templo_fora())
if mo: tenta('computador',lambda:mo.computador()); tenta('moto',lambda:mo.moto())
if pi: tenta('cofre',lambda:pi.cofre())