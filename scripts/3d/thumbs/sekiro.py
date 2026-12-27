"""Thumbs de "Em Sekiro, quem paga pela sua morte?". uso: python3 scripts/3d/thumbs/sekiro.py <pasta de saida> [escala] [shorts|tiktok]"""
from base import *
from japao import *
from cenas.sekiro_tosse import don_m,peito
def lua_vermelha(o,r): m=M();lathe(m,[(-.1,r),(0,r)],'x',srgb('#ff3a1c'),o,rot('x',90),seg=40);return lum(static(m),1.25)
def cena(F):
    t=.7;z=F.get('z',0);L=[vila(1.),serra(),lua_vermelha((0,F['lua'],-60),F['lua_r']),neva(t,(0,9,-2),(26,24,24),170,.07)]
    q,W=don_m({'spine':(2,0,0),'head':(3,F['cab'],F['cab']*.5)},expr('medo',angL=-.52,angR=-.52,ab=.30),(0,0,0),0,t,wind=.5,fala=False,hand=(('R',(-.95,5.2,1.95)),('L',(.95,5.2,1.95))),maos='aberta',pulso={'R':((.45,.15,1),(.35,1,-.1)),'L':((-.45,.15,1),(-.35,1,-.1))});L.append(q)
    c=W['spine'][0]@V(0,5.65,2.2)+W['spine'][1]
    P=[]
    for nome,x,y,zz,yaw,s in F['doentes']:
        v,I=tossidor(nome,{'spine':(9,0,0),'head':(-8,0,0),'thighL':(-6,0,3),'thighR':(-3,0,-3)},'dor',(x,y,zz),yaw,t,.16,s,mao_='R' if x<0 else 'L' if nome!='escultor' else 'R',fum=.0);L.append(v);P.append(I['g'](I['W']['spine'][0]@V(0,5.9,1.15)+I['W']['spine'][1]))
    for i,p in enumerate(P): d=np.sign(p[0]);L.append(fio([V(*c),V(*c)+V(d*1.3,-.55,.9),V(d*2.9,4.95,1.6),V(*p)+V(-d*.2,-.8,.9),V(*p)],t+i,0,1,.085,'#ffcf72',60,2.3,1,1.0,.08))
    m=M();lathe(m,[(-.36,0),(-.2,.3),(0,.38),(.2,.3),(.36,0)],'x',srgb('#ffe0a0'),c,seg=8,cap=(0,0));L.append(lum(static(m),2.2));L.append(motes(t,26,V(*c)+V(0,-.1,.3),(5.4,1.5,1.2),5,'#ffd27a',.06,1.5,2.6,.3))
    lz=[(c[0],c[1]+.2,c[2]+1.3,1.15,.72,.26,3.2),(3.2,11.5,10,1.5,1.12,.82,9.),(-7,9,-3,1.6,.25,.12,7),(7,9,-3,1.6,.25,.12,7)]+[(p[0],p[1]+1.6,p[2]+3.8,.45,.38,.36,3.6) for p in P]
    G['thumb']=dict(G['vila'],sun=(.4,.6,.55),sunc=(.42,.50,.85,1.1),amb=((.05,.05,.10),(.13,.15,.27)),fog=((.10,.055,.13),.0085,(.016,.018,.06),.95),expo=1.38,bloom=.6)
    im=cam(join(*[q for q in L if q is not None]),F['eye'],F['at'],F['fov'],'thumb',lz,(0,4,0),24);y=np.linspace(0,1,pecas.H)[:,None,None];im=lente(im,.42)*(1-.35*np.clip(1-y/.34,0,1));a=im.astype(np.float32);g=a.mean(2,keepdims=True);a=g+(a-g)*1.16;return np.clip(a,0,255).astype(np.uint8)
D=dict(eye=(0,7.6,21),fov=37,lua=17,lua_r=20,cab=-3)
FMT=dict(
 shorts=dict(D,at=(0,7.85,0),eye=(0,7.8,21.8),doentes=(('escultor',-3.8,.5,-2.6,24,.96),('velhinha',3.8,.7,-2.6,-24,1.04)),nome=(238,132),palavra=(442,1.04),faixa=1612),
 tiktok=dict(D,at=(0,8.1,0),eye=(0,8.0,23.8),cab=4,doentes=(('escultor',-3.95,.6,-2.6,24,.96),('velhinha',3.95,.8,-2.6,-24,1.04)),nome=(328,108),palavra=(504,.9),faixa=1540,letra=80))
def monta(r):
    F=FMT[r];im=Image.fromarray(cena(F));y,a=F['palavra'];im,b=letreiro(im,'CULPADO',y,985,420,'japao',st=11,gira=1.5,alto=a,borda=(206,16,22),halo=(120,0,8));n,s=F['nome'];im,c=letreiro(im,'SEKIRO',n,600,s,'japao',(255,226,150),(255,160,50),st=8);print(r,'nome',c,'palavra',b)
    return faixa(im,('VOCÊ LEVANTA.','ELES ADOECEM.'),F['faixa'],'japao',F.get('letra',88),seco=1.)
if __name__=='__main__':
    sd=sys.argv[1];e=float(sys.argv[2]) if len(sys.argv)>2 else 1.;os.makedirs(sd,exist_ok=True);tela_(2 if e==1 else 1.5,e);q=sys.argv[3:] or list(FMT);A={r:f'{sd}/thumb-{r}.png' for r in q}
    for r in q: monta(r).save(A[r])
    if e==1 and len(A)==2: simula(A,sd+'/simulacao-cortes.png')
