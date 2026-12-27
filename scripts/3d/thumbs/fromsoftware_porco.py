"""Thumbs de "Antes de Dark Souls, tinha um porco". uso: python3 scripts/3d/thumbs/fromsoftware_porco.py <pasta de saida> [escala] [shorts|tiktok]"""
from base import *
from cenas.fromsoftware_porco import *
from base import letreiro,faixa,simula,tela_   # o video tem nomes iguais
def sol_brasa(o,r): m=M();lathe(m,[(-.1,r),(0,r)],'x',srgb('#ff8a12'),o,rot('x',90),seg=40);return lum(static(m),1.3)
def cena(F):
    t=.7;L=[chao_ds(),sol_brasa((0,F['sol'],-60),F['sol_r'])]
    # o cavaleiro, ajoelhado atras, com um dedo so na cabeca do porquinho
    px,pz,ps_=F['porco'];b,e=come(t,baixo=F['baixo']);b['cab']=F['cabp'];pg,I_=bicho('porco',b,'feliz',(px,F['pedra'],pz),F['yawp'],t,ps_);L.append(pg);topo=V(*I_['topo'])
    aba=dict(idle(t),bob=-2.65,spine=(F['curva'],0,0),head=(F['cabk'],8,0),thighL=(-96,0,8),shinL=(100,0,0),thighR=(-20,0,-8),shinR=(108,0,0),footR=(30,0,0));o=V(*F['cav']);al=topo+V(.1,.12,.75)
    kw=dict(maos={'L':'apontar','R':'solta'},pulso={'L':((-.35,-1,.35),(0,-.3,-1))},vento=.2,olhos=2.6);h=al+V(.9,2.4,-.9)
    for _ in range(4): q,K=cavaleiro(aba,'sereno',o,0,t,F['ks'],hand=('L',no_tronco(aba,h,o,0,F['ks'])),**kw);h=h+(al-K['dedo']['L'])
    L.append(q);py=F['pedra'];pr=V(px,py,pz)+V(*F['prato']);L.append(put(prato(cheio=.95),pr,s=F['pr_s']))
    m=M();lathe(m,[(-.4,3.0),(py-.35,2.75),(py,2.5)],'x',srgb('#6d6470'),(px-.1,0,pz+.9),seg=9);L.append(static(m))   # a pedra do chefao
    # o Donecker, encolhido, de olho no porquinho
    d,_=encolhido(t,expr('medo',ab=.35,ox=.16,oy=-.02),(F['dx'],F['dy'],F['dz']),F['dyaw'],1.);L+=[d,motes(t,46,(0,7,-14),(20,16,5),5,'#ffb347',.07,1.5,2.4,.3)]
    lz=[(F['dx']+1,7.5,F['dz']+6,1.0,.72,.46,8),(px,5.5,pz+5.5,.62,.46,.32,6.5),(0,16,o[2]+9,1.5,1.0,.6,10),(-9,10,-6,2.2,.8,.2,9),(9,10,-6,2.2,.8,.2,9)]
    G['thumb']=dict(G['golpe_'],sun=(.35,.7,.55),sunc=(.80,.70,.80,1.0),amb=((.09,.06,.06),(.20,.15,.18)),fog=((.30,.10,.04),.007,(.10,.03,.02),.9),expo=1.36,bloom=.5)
    im=cam(join(*[q for q in L if q is not None]),F['eye'],F['at'],F['fov'],'thumb',lz,(0,4,0),26);y=np.linspace(0,1,pecas.H)[:,None,None];im=lente(im,.40)*(1-.40*np.clip(1-y/.34,0,1));a=im.astype(np.float32);g=a.mean(2,keepdims=True);a=g+(a-g)*1.15;return np.clip(a,0,255).astype(np.uint8)
D=dict(fov=37,sol=20,sol_r=23,porco=(2.05,1.0,.92),yawp=-20,baixo=.0,cabp=(4,0,0),prato=(-.7,.0,1.75),pr_s=1.0,pedra=1.95,cav=(2.35,-.75,-8.0),ks=1.72,curva=34,cabk=-22,dx=-2.15,dy=-.1,dz=.6,dyaw=14)
FMT=dict(
 shorts=dict(D,eye=(0,5.3,21.8),at=(0,4.95,0),nome=(224,112),palavra=(405,1.12),faixa=1612),
 tiktok=dict(D,eye=(0,5.2,23.6),at=(0,4.95,0),nome=(312,96),palavra=(490,1.),faixa=1540,letra=80))
def monta(r):
    F=FMT[r];im=Image.fromarray(cena(F));y,a=F['palavra'];im,b=letreiro(im,'CHEFÃO?',y,975,420,'medieval',st=12,gira=1.5,alto=a,borda=(206,16,22),halo=(110,20,0));n,s=F['nome'];im,c=letreiro(im,'DARK SOULS',n,760,s,'medieval',(255,232,170),(255,170,60),st=8);print(r,'nome',c,'palavra',b)
    return faixa(im,('DIZEM QUE O ESTÚDIO','CUIDAVA DO JANTAR.'),F['faixa'],'medieval',F.get('letra',88))
if __name__=='__main__':
    sd=sys.argv[1];e=float(sys.argv[2]) if len(sys.argv)>2 else 1.;os.makedirs(sd,exist_ok=True);tela_(2 if e==1 else 1.5,e);q=sys.argv[3:] or list(FMT);A={r:f'{sd}/thumb-{r}.png' for r in q}
    for r in q: monta(r).save(A[r])
    if e==1 and len(A)==2: simula(A,sd+'/simulacao-cortes.png')
