"""Folha do modelo: angulos e expressoes. uso: python3 scripts/3d/modelo.py [saida.png]"""
import sys,os
from eng import *;from don import *
L=dict(sun=(-.4,.6,.7),fog=((.09,.09,.11),.0005,(.09,.09,.11),.6),fires=[(4,6,6,1.6,.8,.3,6)]);P0={'armL':(0,0,4),'armR':(0,0,-4),'foreL':(-14,0,0),'foreR':(-14,0,0)}
def rotulo(q,n): q=q.copy();cv2.putText(q,n,(8,24),0,.6,(255,255,255),1,cv2.LINE_AA);return q
cima=[rotulo(render(*posed(P0,'confiante',yaw=y)[:3],400,560,(0,6.2,24),(0,5.1,0),28,**L),n) for y,n in((-20,'frente'),(-90,'lado'),(180,'costas'),(-140,'3/4 costas'))]
cima.append(rotulo(render(*posed({'spine':(4,-10,0),'head':(0,10,0)},'determinado',sword=((-.05,4.75,1.55),(-.6,.8,.45)))[:3],400,560,(0,6.2,24),(0,5.1,0),28,**L),'duas maos'))
baixo=[rotulo(render(*posed({'head':(-2,6,0)},n)[:3],250,250,(1.2,8.3,14),(0,8.25,0),21,**L),n) for n in EX];baixo.append(np.zeros_like(baixo[0]))
f=[np.hstack(cima)]+[np.hstack(baixo[i:i+8]) for i in(0,8)]
cv2.imwrite(sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'modelo.png'),np.vstack(f)[:,:,::-1],[cv2.IMWRITE_PNG_COMPRESSION,9])
