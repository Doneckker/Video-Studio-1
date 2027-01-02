import sys,os;sys.path.insert(0,os.getcwd());sys.path.insert(0,sys.argv[1]+'/medicoes')
import numpy as np,cv2,eng
from pecas import put
from criatura_jogo import criatura
S=[]
for n,k in(('inteira',{}),('cabeca virada 55',dict(giro=55)),('1/3 dos olhos',dict(acesos=.33)),('3 bracos',dict(bracos=(0,3,4)))):
    q=put(criatura(**k),(0,0,0));im=eng.render(q[0],q[1],q[2],400,560,(0,15,52),(0,14.5,0),36,sun=(-.35,.7,.6),sunc=(.50,.56,.85,.25),amb=((.16,.15,.18),(.30,.31,.42)),fog=((.035,.035,.060),.0005,(.022,.026,.055),.6),ext=40,cen=(0,14,0),expo=1.35);S.append(im);print(n,len(q[2]),'nan' if np.isnan(q[0]).any() else 'ok')
cv2.imwrite(sys.argv[1]+'/resultados/codigo/criatura_opcoes.png',np.hstack(S)[...,::-1])