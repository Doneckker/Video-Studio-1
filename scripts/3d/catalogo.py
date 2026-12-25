"""Folha das pecas prontas de pecas.py e dos cenarios de cada video. uso: python3 scripts/3d/catalogo.py [saida.png]"""
import sys,os,pecas
from pecas import *
from cenas import dark_souls_lenha as ds,quarenta_e_oito as qo
W,H=pecas.W,pecas.H=300,400;pecas.SS=1.5;t=2.3;K=[]
def foto(nome,q,eye,at,fov=42,mood='forno',fires=(),**k):
    semente(7);im=tela(q,eye,at,fov,mood,fires,**k);im=Image.fromarray(im);ImageDraw.Draw(im).text((8,8),nome,font=ImageFont.truetype(os.path.join(ROOT,'public/fonts/AlegreyaSans-Black.ttf'),19),fill=(255,255,255),stroke_width=2,stroke_fill=(0,0,0));K.append(np.array(im))
chao=lambda:static(ground('#6b5546',60,30,33,.2,8));L1=[(5,9,12,2.6,1.7,1.0,14)]
P=posed(idle(t),'neutro',t=t);D=P[:3];Wm=P[3]
foto('rei()',join(chao(),rei(t)[0]),(3,7,30),(0,7.4,0),40,'salao',L1);foto('rei(medo=1)',join(chao(),rei(t,medo=1,bl=(-70,0,30),br=(-70,0,-30))[0]),(1,10,17),(0,9.5,0),40,'salao',L1)
foto('velho()',join(chao(),velho(t)[0]),(3,6,27),(0,6.4,0),40,'forno',L1);foto('guerreiro()',join(chao(),guerreiro(idle(t),t,s=1.5)[0]),(3,6,30),(0,7.4,0),40,'forno',L1)
foto('gente(...)',join(chao(),*[put(gente(c,'#a87858',i,i==3,i%2==0,8)[0],(x,0,z)) for i,(c,x,z) in enumerate((('#5c4640',-3.6,0),('#464b58',0,1.5),('#5f5344',3.6,0),('#4a4d47',-1.8,5)))]),(1,6,24),(0,4.4,0),44,'salao',L1)
foto('wanderer(...)',join(chao(),*[put(q,(x,0,0)) for q,x in((VAZ[0],-3.2),(HELP[0],0),(HELP[2],3.2))]),(1,6,22),(0,4.4,0),44,'lua',L1);foto('giant(t)',join(RUIN,giant(t)),(6,6,62),(0,15,0),44,'lua')
foto('ardendo(Wm,t,k)',join(chao(),D,ardendo(Wm,t,1)),(2,7,22),(0,6,0),42);foto('carvao(q,k,t)',join(chao(),carvao(D,1,t)),(2,7,22),(0,6,0),42);foto('brasao(q)',join(chao(),brasao(D,1.,'#ff8420',t)),(2,7,22),(0,6,0),42)
foto('sombra(q,L,n,d)',join(ds.paredao(),put(D,(1,0,-2)),sombra(put(D,(1,0,-2)),(3,3,16),(0,0,1),-9.7)),(-2,8,24),(0,9,-6),50,'salao',[(3,4,18,2.2,1.2,.5,30)])
foto('olho() + corrente()',join(ds.poco(),D,olho((-4,14,-6),3.2,1,0,-.3,-1,t),olho((4,14,-6),3.2,1,0,-.3,1,t),corrente((-2,5,1),(-5,24,-3),1,t),corrente((2,5,1),(5,24,-3),1,t)),(1,5,25),(0,9,-2),46,'vigilia',[(0,13,-3,1.5,.5,.12,8),(-5,10,9,.8,.8,1.,9)])
for n,q,e,a,f,m,l in(('forno() bacia() fogueira()',join(forno(),bacia(),fogueira(t)),(2,8,30),(1,6,0),46,'forno',[luzf(t)]),('ds.terra()',ds.terra()[:3],(5,8,34),(0,9,0),50,'nevoa',()),('ds.cidade()',join(ds.chao_reino(),*[x for c in ds.cidade() for x in c[:2]]),(4,8,44),(0,24,-20),60,'ouro',()),('ds.templo()',ds.templo(),(3,10,26),(0,8,0),52,'salao',[(0,9,6,3,2,1,14)]),('ds.portal()',ds.portal()[0],(2,8,34),(0,12,0),52,'salao',[(3,9,14,3,2,1.2,16)]),('ds.sala2()',ds.sala2(),(0,8,24),(0,8,-6),52,'salao',[(-5,4,-12,3,1.4,.5,9),(3,8,10,1.6,1.,.6,14)]),('ds.campo()',ds.campo(),(6,12,34),(0,3,-6),48,'vigilia',[(5,14,18,1.5,1.1,.9,15)]),('CAMP',join(CAMP,flame((2.9,.5,2.2),t)),(4,8,26),(0,4,0),46,'fogo',FIRE(t)),('RUIN',RUIN,(4,9,40),(0,6,0),50,'lua',()),('SNOW + TREES + MOON',join(SNOW,TREES,MOON),(-2,9,-26),(4,14,40),54,'neve',()),('CAR',join(chao(),CAR),(9,7,17),(0,2,0),44,'lua',L1),('estrelas(1)',join(chao(),estrelas(1),D),(0,4,26),(0,13,0),56,'vigilia',L1)): foto(n,q,e,a,f,m,l)
n=8;K+=[np.zeros_like(K[0])]*(-len(K)%n);cv2.imwrite(sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'catalogo.png'),np.vstack([np.hstack(K[i:i+n]) for i in range(0,len(K),n)])[:,:,::-1])
