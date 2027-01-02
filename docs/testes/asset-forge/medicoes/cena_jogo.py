"""mesma camera e mesma luz de noite: pecas do Asset Forge e pecas em codigo"""
import sys,os;sys.path.insert(0,os.getcwd());sys.path.insert(0,sys.argv[1]+'/medicoes')
import numpy as np,cv2,eng,pecas as P
R=sys.argv[1]+'/resultados'
def le(f): z=np.load(f);return z['T'],z['C'],z['E']
def cena(ig,cr):
    v=ig[0].reshape(-1,3);tx=v[v[:,1].argmax()][0];zf=v[(abs(v[:,0]-tx)<3)][:,2].max();m=P.M();c=P.srgb('#4a4650')
    for i in range(12):
        for j in range(9): P.box(m,(-44+8*i,-.5,-20+8*j),(7.9,1,7.9),'x',c*(.85+.3*((i*7+j*5)%4)/3))
    L=[P.static(m),ig,P.put(P.DN(P.idle(0.),'surpreso',t=0.)[:3],(tx-12,0,zf+17),150)]
    if cr is not None: L.append(P.put(cr,(tx,15,zf+.2)))
    q=P.join(*L);eye=(tx-16,7,zf+52);at=(tx-5,25,0)
    return eng.render(q[0],q[1],q[2],608,1080,eye,at,56,sun=(-.35,.7,.6),sunc=(.50,.56,.85,.25),amb=((.08,.07,.09),(.17,.18,.28)),fires=[(tx-9,6,zf+22,1.5,.75,.28,10)],fog=((.035,.035,.060),.0035,(.022,.026,.055),.6),ext=52,cen=(tx,22,0),expo=1.25)
def escala(q,h): T=q[0];return T*h/np.ptp(T[...,1]),q[1],q[2]
from criatura_jogo import criatura
if 'forge' in sys.argv: cv2.imwrite(R+'/cena_jogo_forge.png',cena(escala(le(R+'/motor/igreja.npz'),52),escala(le(R+'/motor/criatura_jogo.npz'),28))[...,::-1])
else: cv2.imwrite(R+'/cena_jogo_codigo.png',cena(le(R+'/codigo/igreja.npz'),criatura(acesos=float(sys.argv[2])))[...,::-1])
print('cena pronta')
