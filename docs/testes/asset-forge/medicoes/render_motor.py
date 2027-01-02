"""desenha malhas no motor do Video Studio (copia). uso: render_motor.py saida.png nome|arquivo.npz ... [--don] [--noite]"""
import sys,os
sys.path.insert(0,os.getcwd())
import numpy as np,cv2,importlib
import pecas as P, eng
def peca(n):
    if n.endswith('.npz'): z=np.load(n);return z['T'],z['C'],z['E']
    if n=='casa': q=P.casa(10,14,1);return (q[0] if len(q)==2 else q)[:3]
    mod,f=n.split('.');m=importlib.import_module(mod)
    q=m.colosso(m.g_pe(0.),(0,0,0),0,1.,0,0.) if f=='colosso' else getattr(m,f)()
    return (q[0] if isinstance(q,tuple) and len(q)==2 else q)[:3]
def foto(q,yaw,pitch,W=640,H=640,noite=False):
    T,C,E=[np.asarray(a,float) for a in q];v=T.reshape(-1,3);lo,hi=v.min(0),v.max(0);c=(lo+hi)/2;d=np.linalg.norm(hi-lo)
    a,b=np.radians(yaw),np.radians(pitch);eye=c+np.array([np.sin(a)*np.cos(b),np.sin(b),np.cos(a)*np.cos(b)])*d*1.75
    k=dict(fog=((.030,.030,.050),.0015,(.020,.022,.045),.6),sunc=(.45,.50,.75,.25),amb=((.07,.06,.08),(.16,.17,.26)),expo=1.15) if noite else dict(fog=((.72,.72,.72),0.,(.72,.72,.72),.6))
    return eng.render(T,C,E,W,H,eye,c,34,sun=(.45,.75,.6),ext=d*.7,cen=tuple(c),**k)
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if not x.startswith('--')];N='--noite' in sys.argv;L=[]
    for n in a[1:]:
        q=peca(n);L.append(np.hstack([foto(q,0,4,noite=N),foto(q,38,16,noite=N)]));print(n,'tri',len(q[0]),'tam',np.ptp(np.asarray(q[0]).reshape(-1,3),axis=0).round(1))
    im=np.vstack(L);cv2.imwrite(a[0],im[...,::-1])