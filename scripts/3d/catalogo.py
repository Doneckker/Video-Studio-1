"""Folha das pecas prontas de pecas.py e dos cenarios de cada video. uso: python3 scripts/3d/catalogo.py [saida.png]"""
import sys,os,pecas
from pecas import *
from cenas import dark_souls_lenha as ds,quarenta_e_oito as qo,bloodborne_monstro as bb
from povo import *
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
esc=lambda q:(q[0],q[1].mean(1,keepdims=True)*np.array([.05,.055,.08])+.002,np.zeros(len(q[2])))
foto('olhos_acesos(W,e)',join(chao(),esc(D),olhos_acesos(Wm,'serio')),(1.4,8.6,13),(0,7.4,0),36,'noite')
for n in MAOS:
    q=posed(idle(t),'neutro',t=t,maos=n,hand=('L',(1.6,6.6,2.0)),pulso={'L':((0,1,0),(0,0,1))});c=palma(q[3],'L')[0];foto(f"maos='{n}'",q[:3],c+np.array([-2.2,.4,3.6]),c+np.array([0,.12,0]),26,'forno',[(4,8,8,1.6,1.1,.7,9)])
OB=dict(bone='tocha',velho='forcado',ferreiro='tocha',pai='machado',curandeira='lampiao')
for i in range(0,len(NOMES),3):
    X=[]
    for j,n in enumerate(NOMES[i:i+3]): o=OB.get(n);q,I_=morador(n,None,('bravo','medo','feliz','triste','serio')[(i+j)%5],((j-1)*4.4,0,0),0,t,k=j,obj=(o,'R',(-.1,1,.25)) if o else None,hand=('R',(-1.9,5.6,1.6)) if o else None);X+=[q,chama(I_['ponta'],t) if o=='tocha' else None]
    foto(' '.join(NOMES[i:i+3]),join(chao(),*X),(0,6.6,27),(0,5.2,0),36,'salao',[(5,9,12,2.4,1.7,1.1,14)])
foto('bb.fera_som(...) em sombra',join(ds.paredao(),sombra(put(bb.fera_som(idle(t,armL=(-14,0,60),armR=(-14,0,-58),foreL=(-10,0,52),foreR=(-10,0,-44),head=(-14,-62,0)),1,t),(0,0,-2)),(0,4,18),(0,0,1),-9.7)),(0,8,24),(0,8,-6),50,'salao',[(3,6,18,2.2,1.4,.8,30)])
for n,q,e,a,f_,m,l in(('bb.rua()',join(*bb.rua()),(0,6,24),(0,8,0),52,'noite',[(0,9,10,1.6,1.0,.5,12)]),('bb.paredes_janela(x,acesa)',bb.paredes_janela(0,1),(-3,7,18),(0,7,0),42,'noite',[(0,7,3,2.4,1.4,.6,7)]),('bb.cemiterio()',bb.cemiterio(),(5,9,22),(0,6,-4),48,'tumba',[(5,9,14,.6,.6,.8,12)]),('bb.telhado()',join(bb.cemiterio(),bb.telhado()),(-6,19,18),(7,12,0),46,'tumba',[(0,20,10,.6,.6,.8,14)]),('bb.escadaria()',join(*(lambda x:x if isinstance(x[0],tuple) else (x,))(bb.escadaria())),(-3,8,30),(0,9,-4),50,'festa',[]),
    ('bb.caixinha(giro,man)',put(bb.caixinha(20,60),(0,0,0),-20,2.4),(0,8,13),(0,4.4,0),44,'macro',[(4,9,8,2.4,1.6,.9,12)]),('bb.frasco()',bb.frasco(),(0,1.8,5),(0,1.0,0),32,'macro',[(1,2,2,1.4,.3,.3,3)]),('bb.broche()',bb.broche((0,0,0)),(.6,.4,3),(0,0,0),30,'macro',[(1,1,2,1.2,.7,.5,3)])): foto(n,q,e,a,f_,m,l,t=t)
from bichos import *
import lugares as lg
from povo import aventureiro,TRAJES
SOL=[(5,9,12,1.2,.9,.6,14)]
for n,po,fc in(('b_pe',b_pe(t),'alegre'),('b_senta',b_senta(t),'curioso'),('b_corre',b_corre(2.2,1.,t),'alegre'),('b_salto',b_salto(.4,t),'atento'),('b_dorme',b_dorme(t),'dormindo'),('b_colo',b_colo(t),'carinho')): foto(f"bicho('raposa',{n})",join(chao(),bicho('raposa',po,fc,(0,.0 if n!='b_salto' else 1.,0),-32,t)[0]),(1.5,5.5,14),(0,2.4,0),36,'dia',SOL)
foto("bicho('cachorro') ('gato')",join(chao(),bicho('cachorro',b_pe(t),'alegre',(-2.2,0,0),-20,t)[0],bicho('gato',b_senta(t),'curioso',(2.2,0,0),20,t)[0]),(0,5.5,17),(0,2.4,0),38,'dia',SOL)
foto('ossos() ossinhos() doente()',join(chao(),put(ossos(1),(-2.6,0,1)),put(ossinhos(2),(0,0,3)),doente(aventureiro('jovem','novato',None,'medo',(2.2,0,0),-12,t)[0],.55,t)),(0,6,22),(0,3.8,0),40,'dia',SOL)
TR=list(TRAJES)
for i in range(0,len(TR),2): foto('aventureiro: '+' '.join(TR[i:i+2]),join(chao(),*[aventureiro(('jovem','loiro','velho','moca','aba','curandeira','mae','bone')[i+j],n,None,'feliz',(-2.4+4.8*j,0,0),0,t,k=i+j)[0] for j,n in enumerate(TR[i:i+2])]),(0,6.4,21),(0,5.0,0),36,'dia',SOL)
for n,q,e,a,f_,m in(('lg.praca()',lg.praca(),(0,9,24),(0,6,-6),54,'dia'),('lg.cidade_alta()',(lg.cidade_alta(),),(4,84,50),(0,0,1),46,'tarde'),('lg.templo()',lg.templo(),(2,6,26),(0,9,0),52,'selva'),('lg.estrada()',lg.estrada(),(0,5,26),(0,9,-20),52,'tarde'),('lg.rua_hoje() + predio()',(*lg.rua_hoje(),*[put(x,(0,0,-14)) for x in lg.predio(5,4,5,'#6a5450')[:2]]),(6,8,29),(0,13,-14),54,'hoje')): foto(n,join(*q),e,a,f_,m,SOL)
foto('mao_do_ceu(o,t)',join(chao(),mao_do_ceu((0,5,0),t)),(0,10,38),(0,12,0),46,'dia',SOL);foto("some(q,k,t)",join(chao(),some(aventureiro('loiro','cacador',None,'medo',(0,0,0),0,t)[0],.45,t)),(0,6.4,21),(0,6.0,0),42,'tarde',SOL)
foto('corda(a,b,k,t)',join(chao(),corda((-5,5,0),(5,5,0),1,t),corda((-5,3,0),(5,3,0),.6,t)),(1,5,20),(0,3.6,0),40,'dia',SOL)
foto('lg.gabinete() lg.tampo()',join(lg.gabinete(),lg.tampo((0,0,0),12,8,4.,'#6a4630'),vela((-3,4,0),t,.7)),(2,10,20),(0,5,-2),46,'salao',[(-2.6,7,1.2,1.6,1.0,.5,12)])
foto('lg.comodo() abajur() pano_janela()',join(lg.comodo('#b8794a',1),lg.abajur((-2.2,-3.5,-4.6)),lg.pano_janela(-1.75,-.8,t),lg.pano_janela(1.75,.8,t)),(.4,.4,11),(0,-.2,-2),40,'salao',[(-1,1.6,-2.4,2.6,1.7,.8,7)])
q_,I_=aventureiro('curandeira','sacerdote',corre(2.2),'determinado',(0,0,0),0,t,maos='aberta');g_,f_=brilho_mao(I_,t);foto("corre() + brilho_mao(I_,t)",join(chao(),q_,g_),(2,6,22),(0,5.2,0),40,'tarde',[*SOL,*f_])
from objetos import *
from objetos import _mesa_gris
chao=lambda:static(ground('#6b5546',60,30,33,.2,8))   # objetos traz o chao() de lugares
SA=[(4,12,12,1.5,1.1,.7,14)];cx=lambda *k,o=(0,0,0),g=0: put(caixa(*k),o,g)
foto('caixa(br,t,ab,poeira)',join(cx(1.1,t,o=(-1.4,3.7,0),g=14),cx(1.2,t,70,o=(1.6,3.7,0),g=-10),cx(0,t,0,1,o=(-1.4,.4,0),g=14),faiscas((1.6,3.7,0),t,20)),(0,2.4,11),(0,2.2,0),40,'sala',[(2,5,6,1.2,.9,.6,8)])
foto('lixeira() papel() fundo_lixo()',join(lixeira(),put(fundo_lixo(),(0,6.4,0)),put(papel(1),(5.4,.9,2)),sala_chefe()),(2,14,24),(0,5,0),46,'sala',SA)
foto("mao_terno(o,t,pose) papel_()",join(mao_terno((1.4,4.2,.2),t,'pinca',3.,eul(0,0,-60)),put(papel_(),(-.2,3.2,0),8,1.1)),(0,4.4,13),(.6,4.0,0),42,'sala',SA)
foto('sala_chefe() sombra_chefe()',join(sala_chefe(),sombra_chefe()),(0,9,22),(-1,8,-8),50,'sala',SA)
q3=posed(idle(t),'neutro',t=t);foto('gravata(q3) donec(q3,t)',join(chao(),put(join(q3[:3],gravata(q3,t)),(-2.6,0,0),14),put(donec(q3,t),(2.6,0,0),-14)),(0,6.6,20),(0,5.6,0),38,'escrit',SA)
foto('lg.escritorio() turma(fase)',join(escritorio(),*turma(.2),_mesa_gris()),(0,11,17),(0,6,-8),52,'escrit')
foto('relogio() ponteiros() controle()',join(relogio(),ponteiros(60,150),put(controle(),(0,-3.4,1),0,1.1,eul(50,0,0))),(0,-1,11),(0,-1.2,0),40,'sala',[(2,5,8,1.4,1.0,.7,10)])
foto('gaiola() moeda() castelo(o,t)',join(chao(),put(gaiola(),(-3.2,0,0)),cx(1.1,t,o=(-3.2,1.6,0)),castelo((3.2,0,0),t),*[put(moeda(),(-.2,.1+.18*i,3.2)) for i in range(8)]),(0,6.5,17),(0,2.6,0),42,'sala',SA)
A_,B_=corredor(1,t);foto('lg.corredor(ab,t)',join(*A_),(0,7,15),(0,5,-10),48,'sala',B_)
foto('lg.porao() teias() presa() portas()',join(porao(),*portas(0),put(cx(0,t,0,1),BX),put(teias(),BX),*presa(t)),(2.6,8.6,17),(0,6.4,-6),50,'tumba',LUZP)
foto('lg.palco() pano(ab,t) cadeira()',join(palco(),pano(.6,t),*[put(cadeira(),(x,-4.2,12),180) for x in(-5.4,-1.8,1.8,5.4)]),(0,8,34),(0,8,0),48,'sala',[(0,16,8,2.2,1.6,1.,14),(0,6,24,.7,.5,.4,14)])
A_,B_=loja();foto('lg.loja() porta_loja(ab)',join(A_,B_,porta_loja(.5)),(0,8,27),(0,7,0),48,'noite_',[(-1.7,6,3,2.2,1.3,.6,9)])
foto('lg.mapa() lg.mesa_mapa()',join(mapa(),mesa_mapa()),(0,17,13),(0,0,-10),52,'sala',[(0,14,-4,2.0,1.5,1.,18)])
foto('lg.ponte()',ponte(),(-1.4,4.4,15.5),(0,5.6,0),50,'ouro');foto('arvore_ouro()',join(chao(),arvore_ouro()),(0,5,14),(0,3,0),42,'noite',[(0,5,4,1.4,1.,.4,8)])
foto('po(o,x)',join(sala_chefe(),po((0,4,0),.35)),(0,5,14),(0,4,0),42,'sala',SA)
from gigantes import *
from gigantes import _pedestal
from bichos import cavalo,c_pe,c_galope,c_lanca,montado,na_sela,redeas
chao=lambda:static(ground('#6b5546',60,30,33,.2,8));VZ=[(4,12,16,.6,.46,.36,16)]
g_,I_=colosso(g_pe(t),(0,0,-12),0,1.,1.,t);foto('colosso(g_pe(t))',join(campo(),g_),(-4,5,30),(0,15,-12),56,'vale',[luza(I_['luz'],1.6,t,10)],ext=50,cen=(0,14,-12))
g_,I_=colosso(g_senta(t),(0,0,-12),20,1.,1.,t);foto('colosso(g_senta(t))',join(campo(),g_),(-14,8,28),(0,10,-10),52,'vale',[luza(I_['luz'],1.4,t,10)],ext=50,cen=(0,10,-12))
b_,l_=baleia(t,(0,30,-30),70,.6);foto('baleia() deserto()',join(deserto(),b_),(0,5,22),(0,20,-20),62,'areia',[luza(l_,1.5,t,10)],ext=70,cen=(0,20,-24))
q_,f_,W_=don_sombra(idle(t),'vazio',t,3.,(0,0,-14),0);foto('don_sombra() fumaca()',join(campo(),q_,fumaca([V(-14,1,-10),V(-7,10,-8),V(0,17,-12)],t,60,.4)),(0,4,24),(0,16,-14),56,'vale_triste',[(0,10,8,.6,.5,.4,16)],ext=50,cen=(0,14,-14))
c_,Ic=cavalo(c_pe(t),(0,0,0),50,t);foto('cavalo(c_pe(t))',join(chao(),c_),(0,7,26),(0,5.4,0),42,'dia',SOL)
c_,Ic=cavalo(c_galope(2.2),(0,0,0),70,t,vento=1.1);q_=posed(montado(t,.8),'determinado',t=t,wind=.9);foto('c_galope() montado() na_sela()',join(chao(),c_,na_sela(q_[:3],Ic)),(0,7,30),(0,7,0),44,'dia',SOL)
c_,Ic=cavalo(c_lanca(.45),(0,0,0),60,t,vento=1.);foto('cavalo(c_lanca(k))',join(chao(),c_),(0,6,28),(0,6.4,0),44,'dia',SOL)
foto('garota(t,0) garota(t,1)',join(chao(),put(garota(t,0,.1)[0],(0,2.2,-3)),put(garota(t,1,.1)[0],(-1.5,2.2,4))),(5,9,21),(-.5,3.6,0),44,'santuario',[(5,10,9,.9,.75,.6,14)])
foto('ponte_longa(z0,z1)',join(vale_fundo(),ponte_longa(-150,60)),(46,22,44),(0,-6,-20),54,'vale',ext=90,cen=(0,0,-14));foto('penhasco()',join(vale_fundo(),penhasco()),(-20,9,-26),(0,2,8),54,'abismo',VZ,ext=40)
foto('salao() estatua(i,o)',join(salao(),*[estatua(i,(-9+6*i,0,-14),0,3.)[0] for i in range(4)]),(0,11,24),(0,8,-14),56,'santuario',[(0,12,2,.9,.8,.7,22)],ext=34,cen=(0,8,-12))
q_=posed(idle(t,armL=(-46,0,20),foreL=(-44,0,0)),'triste',t=t);c_=palma(q_[3],'L')[0];foto('redea_pulso(W)',join(chao(),q_[:3],redea_pulso(q_[3],'L',1,t)),c_+V(3.6,.6,5.4),c_+V(-.3,-.3,-.3),42,'dia',[(5,7,8,.4,.3,.2,10)])
A_,n_=arco((0,4,0),rot('y',60),.7,t);foto('arco(p,R,puxa)',join(chao(),A_),(0,4.6,12),(0,4,0),42,'areia',VZ)
ch_=put(chave(),(1.7,1.4,0),0,.6,rot('x',62));foto('cadeado(ab) chave()',join(cadeado((-1.5,1.4,0),0,1.,0),cadeado((-.1,1.4,0),0,1.,1),ch_),(0,1.9,8.4),(0,1.6,0),42,'taverna_',[(2,4,5,1.2,.9,.6,9)])
foto('confete(t,k,cinza) poeirao(o,x)',join(campo(),poeirao((0,0,-6),.5,90,2,.7,1.8,grao=.6),confete(t,1.1,0,(0,0,0),130)),(0,7,24),(0,8,-4),52,'vale',VZ,ext=40)
foto('saleta()',saleta(),(0,9,17),(0,6,-4),52,'taverna_',[(0,9,6,1.6,1.1,.7,14)])
from duelo import *
chao=lambda:static(ground('#6b5546',60,30,33,.2,8));LF_=[(4,9,14,1.,.8,.6,16)];cam=lambda:join(campo_flores(),sol_branco())
foto('homem(pose) espadas=',join(cam(),homem(idle(t),(0,0,0),0,t,espadas=dict(R=((-.35,-1,.3),0),L=((.35,-1,.3),180)))[0]),(1,5.6,20),(0,5.4,0),42,'florada',LF_)
foto('malenia(pose,espada=) talho()',join(cam(),malenia(idle(t),(0,0,-2),-14,t,1.5)[0],talho((-1,6,3),rot('x',60),5,0,180,.12,.3)),(1,6,27),(0,7.4,0),46,'florada',LF_)
foto('petalas() vira_petalas(q,k,t)',join(cam(),vira_petalas(malenia(idle(t),(0,0,0),0,t,1.3)[0],.5,t),petalas(t,120,(0,7,0),(16,14,12),3)),(0,6,22),(0,6.6,0),46,'florada',LF_)
foto("letras(txt) racham(L,x,o)",join(chao(),racham(letras('POTE',2.5,1.,'#c2242c',cacos=4,seed=2,cor2='#5a1218'),.35,(0,1.2,0),0,(0,2.5))),(1,5,20),(0,2.8,0),42,'dia',SOL)
foto('porta_nevoa(t) vapor()',join(muro(),porta_nevoa(t,(0,0,1.2)),vapor((0,0,2),t,40)),(2,6,28),(0,6,0),46,'cela',[(0,6,4,2,1.4,.7,13)])
foto('riscos(n,sobe=True) muro()',join(muro(),put(riscos(243,10,sobe=True,z=.09),(0,1.4,0))),(0,7,24),(0,7,0),44,'cela',[(-5,12,12,1.5,1.1,.8,18)])
foto('engradado(o,ab) catana()',join(chao(),engradado((0,0,0),110,20,1.2),put(catana(),(3.6,3.4,0),R=eul(0,0,180))),(1,6,17),(0,2.4,0),42,'dia',SOL)
foto('microfone() espada_partida()',join(chao(),put(microfone(),(-2,.4,0),0,1.4),*[put(x,(2,1.6,0)) for x in espada_partida()[:1]],pedra_banco()),(0,3.4,13),(0,1.6,0),40,'dia',SOL)
foto('pote() no_chapeu(W,q=pote())',join(chao(),D,no_chapeu(Wm,0,(0,0,0),pote(),.05,6.72),put(pote(),(4.,0,1))),(1,6.4,22),(.8,5,0),42,'dia',SOL)
foto('flecha(p,d) pote_dentro()',join(chao(),flecha(V(-2,3,0),V(1,.2,.1),1.4),put(pote_dentro(),(1.6,.6,0))),(0,3.6,14),(0,2.2,0),40,'dia',SOL)
im=np.full((*K[0].shape[:2],3),40,np.float32);im=barra(im,.62,.8,520,'CHEFE',t=t);im=Image.fromarray(np.clip(im,0,255).astype(np.uint8));ImageDraw.Draw(im).text((8,8),'barra(im,k,atraso,y,nome)',font=ImageFont.truetype(os.path.join(ROOT,'public/fonts/AlegreyaSans-Black.ttf'),19),fill=(255,255,255));K.append(np.array(im))
from pistas import *
chao=lambda:static(ground('#6b5546',60,30,33,.2,8));LP=[(3,9,12,1.8,1.3,.9,16)];PM=lambda z=-3:put(muro(),(0,0,z))
q_=posed(idle(t),'feliz',t=t,hand=(('R',(-1.5,6.6,2.3)),),maos={'R':'pinca'});dm,p_=segura(q_,1.6,8,0);foto('segura(q,comp,x,z) luz_colar(p)',join(PM(),dm),(.4,6.6,15),(-.2,5.8,0),42,'vigilia',[*LP,luz_colar(p_,1.,t)])
a_,p_=colar_pescoco(Wm);foto('colar_pescoco(W)',join(PM(),D,a_),(0,6.4,13),(0,5.6,0),40,'vigilia',[*LP,luz_colar(p_,1.,t)])
foto('colar(mao,p) colar(queb=True)',join(PM(),colar((-1.4,6.2,1),(-1.4,3.4,1)),colar((1.4,6.2,1),(1.4,3.4,1),queb=True)),(0,4.2,9),(0,4.2,0),42,'vigilia',[*LP,luz_colar(V(-1.4,3.4,1),1.,t)])
foto('vulto(t,o,z) micro(o,alvo)',join(PM(-7),vulto(t,(0,1.2),-6.7,1.7,idle(t))[0],*[micro((x,4.6,3),(x*.4,8.5,-6)) for x in(-2.4,0,2.4)]),(0,7.5,18),(0,8,-5),50,'estudio',LP)
foto('balcao(n) + presentes',join(PM(),balcao(5,3.),*[put(m_,lugar_presente(i)+V(0,y,0),25) for i,(m_,y) in enumerate(((chave_ouro(),1.35),(bomba((0,0,0),t),.9),(anel(),.7),(luneta(),.7),(tesouro(),0)))if i<4],colar(lugar_presente(4)+V(0,3.2,0),lugar_presente(4)+V(0,1.3,0))),(3.4,9.4,27),(0,4.6,0),46,'vigilia',LP)
foto('porta_grade(ab) tesouro()',join(porta_grade(0),put(tesouro(),(0,0,-6))),(1.2,7.2,17),(0,5.8,0),44,'vigilia',[*LP,(0,5,-4,2.,1.4,.6,9)]);foto('etiqueta(txt)',join(PM(),put(etiqueta('SEM EFEITO',4.6,.62),(0,5.4,0))),(0,4.6,9),(0,4.6,0),42,'vigilia',LP)
foto('chefao(pose,arma=) clava()',join(chao(),chefao(idle(t),'bravo',(0,0,0),-14,t,2.0,arma=('R',(-.5,1,.2)))[0],put(D,(5.4,0,5),-120)),(3,8,36),(0,8.4,0),46,'dia',SOL)
foto('quadro_pistas() fios_pistas()',join(quadro_pistas(),fios_pistas()),(0,0,24),(0,0,0),50,'quadro',[(0,2,10,1.8,1.3,.8,18)]);foto('enrolado(W,t) rolo(o,k)',join(PM(),put(join(D,enrolado(Wm,t)),(-2,0,0)),rolo((3.6,10.4,-1.5),.7)),(0,6.6,20),(0,6,0),42,'vigilia',LP)
foto('monte() papeis_ar(t,n,c0,size)',join(PM(),monte(),papeis_ar(t,16,(0,8,1),(12,8,6))),(0,7,20),(0,5,0),46,'vigilia',LP);foto('cofre(o,ab,roda,dentro=)',join(PM(),cofre((0,3,0),70,40,-16,1.0)),(3,6.4,22),(0,3.6,0),46,'vigilia',LP)
foto('calendario(o,x,meses)',join(PM(),calendario((0,9,-2.6),1.45,[3,4,5,6])),(0,6.6,13),(0,6.6,0),44,'vigilia',LP);foto('golem(t,x)',join(chao(),golem(t,-1,(-4,0,0),0,.75),golem(t,.35,(5,0,-1),0,.75)),(0,7,36),(0,7,0),48,'cristal',LP)
foto('portal(o,t,k) lago(t)',join(lago(t),portal((0,6,-6),t)),(0,6.4,20),(0,5.4,-4),48,'cristal',[(0,6,-3,.6,.6,1.4,14)]);foto('portao(cor)',portao(),(0,8,26),(0,8,0),48,'vigilia',LP)
foto('letras_soltas(txt)',join(chao(),*[put(m_,(x_,.2+.7*abs(math.sin(i*1.7)),0),0,1.,rot('z',9*math.sin(i*2.3))) for i,(m_,x_) in enumerate(letras_soltas('SOLTAS',2.))]),(1,5,25),(0,2,0),42,'dia',SOL)
from japao import *
chao=lambda:static(ground('#6b5546',60,30,33,.2,8));NE=[(4,11,14,1.1,.9,.75,15)];u_=.42   # u_: segundos depois do comeco da tosse
foto('escultor(t,x)',join(salao_budas(),velas_t(t),escultor(t,u_,(0,0,1.),18)[0]),(.4,5.6,15),(0,4.2,1),42,'templo',[*luzes_t(t),(-4,11,10,1.2,.9,.62,14)],cen=(0,4,0));foto('emma(t,luz=)',join(chao_neve(),emma(t,(0,0,0),12,luz=(-1.5,5.6,2.4))[0],neva(t)),(0,7,20),(0,5.4,0),42,'vila',[*NE,luz_l((-1.5,5,2.6),1.,t)])
foto("tossidor('vendedor',...,x) barraca()",join(chao_neve(),barraca(1.,t),tossidor('vendedor',vive('vendedor',t),'dor',(0,0,4),0,t,u_)[0]),(1,7,27),(0,6,2),46,'vila',NE);foto("sentado('velhinha',...) mesa_cha()",join(salao_budas(),velas_t(t),sentado('velhinha',seiza(t),'sereno',(-2.6,0,-1),30,t)[0],mesa_cha(),put(copo(),(-1.3,2.75,.7)),vapor_cha((1.4,2.95,0),t)),(1,6,17),(-.4,3.6,-.6),46,'templo',luzes_t(t))
foto('vila(ac) luzes_vila() serra()',join(vila(np.where(np.arange(NV)%3==0,0.,1.)),serra(),neva(t)),(0,26,30),(0,2,-22),52,'vila',luzes_vila((0,0,0),1.,t,6),ext=60,cen=(0,2,-20));foto('templo_fora(ab) patio()',join(templo_fora(.5,1.,1.,t),patio()),(4,9,34),(0,8,0),50,'vila',[luz_l(p-V(0,1.6,0),1.,t,i,9,.9) for i,p in enumerate(LT)],ext=40)
foto('torii() pinheiro_jp() cerejeira()',join(chao_neve(),torii(),put(pinheiro_jp(),(-8,0,-7)),put(cerejeira(),(9,0,-6))),(3,8,34),(0,7.5,0),50,'vila',NE,ext=40);foto('ponte_jp()',join(chao_neve(),ponte_jp()),(16,12,28),(0,3,0),50,'vila',NE,ext=40)
foto('porta_dentro(ab) la_fora()',join(porta_dentro(.6),la_fora()),(1,6.6,20),(0,6.5,0),48,'templo',[(3,9,9,1.1,.8,.55,14)]);foto('janela_vulto(q)',janela_vulto(escultor(t,u_,(0,0,0),62)[0]),(0,4.4,17),(0,4.4,0),44,'vila',NE)
W1=posed(idle(t),'neutro',t=t);foto('braco_madeira(W)',join(chao(),W1[:3],braco_madeira(W1[3])),(5,6.6,14),(.6,5.6,0),40,'dia',SOL)
foto('fio([pontos],t)',join(chao_neve(),fio([V(-5,2,2),V(-1,9,-2),V(5,4,0)],t,r=.12)),(0,6,18),(0,5,0),46,'vila',NE);foto('bolsa(ab) pedra(k)',join(chao(),put(bolsa(1.),(-2.6,0,0)),put(pedra(.8),(-2.6,2.5,0),0,.9),put(bolsa(0.,.6),(2.6,0,0))),(0,6,13),(0,1.8,0),42,'templo',LP)
foto('gota() vidrinho(cheio)',join(chao(),put(gota(1.,.8),(-2.4,1.6,0)),put(vidrinho(0.),(.2,1.2,0)),put(vidrinho(1.),(2.6,1.2,0))),(0,3,13),(0,1.6,0),42,'templo',[*LP,luz_g(V(-2.4,2,1.),.6,t)])
foto('placa(txt) balao(w,h,txt) lanterna(ac)',join(chao(),put(placa('CURA','#8f1d3a'),(-2.6,5.6,0)),put(balao(3.4,1.9,'?',1),(2.4,6.0,0)),put(lanterna(1.),(-1.6,2.2,1)),put(lanterna(0.),(1.8,2.2,1))),(0,4.6,18),(0,4.4,0),46,'templo',LP)
# ---- mundo real (moderno.py)
from moderno import caixa_jogo,disco_jogo,fileira
LM=[(4,8,10,1.3,1.05,.8,14)];CM=static(ground('#6b5546',60,30,33,.2,8))
foto("caixa_jogo('AVENTURA')",join(CM,put(caixa_jogo('AVENTURA'),(0,2.2,0),16)),(0,3.2,9.5),(0,2.2,0),34,'sala',LM)
foto("caixa_jogo(...,ab=150)",join(CM,put(caixa_jogo('AVENTURA',ab=150),(1.0,2.2,0),-8)),(0,3,12.5),(0,2.2,0),34,'sala',LM)
foto('fileira(n) disco_jogo()',join(CM,put(fileira(),(0,4.6,0)),put(disco_jogo(),(0,1.5,2.6),25)),(0,3.4,15),(0,3.0,0),42,'sala',LM)
# ---- anos 80 e 90, gente de hoje e o porquinho (video da FromSoftware)
import moderno as mo
from bichos import bicho,prato,come
from gigantes import robo
from povo import cavaleiro,esqueleto,morador,HOJE
no=lambda *a:join(*[q for q in a if q is not None]);LP=[(4,9,12,1.2,1.0,.8,16)]
ps,fc=come(t);foto("bicho('porco') prato()",no(CM,bicho('porco',ps,fc,(0,0,0),-24,t)[0],put(prato(cheio=.8),(-.9,0,3.4))),(1,4,14),(0,2.2,.5),36,'sala',LP)
foto('cavaleiro(espada=...)',no(CM,cavaleiro(stance(1.),'bravo',(0,0,0),12,t,1.5,hand=('R',(-1.2,6.2,2.2)),maos='punho',espada=('R',(-.25,1,.15),0))[0]),(3,8,34),(0,9,0),42,'noite',LP)
foto('esqueleto()',no(CM,esqueleto(idle(t),(0,0,0),10,t,hand=(('R',(-2.7,6.4,1.3)),('L',(2.7,6.4,1.3))),maos='aberta')[0]),(1,6,20),(0,5.2,0),40,'sala',LP)
foto('robo()',no(CM,robo(walk(1.2,.8),(0,0,0),14,1.)[0]),(3,7,29),(0,6.2,0),42,'sala',LP)
for G_ in(list(HOJE)[:5],list(HOJE)[5:]): foto('HOJE: '+' '.join(G_[:3]),no(CM,*[put(morador(n_,vive(n_,t,i),'neutro',(0,0,0),0,t,k=i)[0],((i-2)*3.4,0,-1.2*(i%2))) for i,n_ in enumerate(G_)]),(0,7,42),(0,5,0),38,'sala',LP)
foto('computador(liga,linhas,t)',no(CM,put(mo.computador(1.,('> OLA','1986'),t),(0,0,0),-14),put(mo.disquete(),(3.0,.9,2.6),0,.9)),(1,5,16),(0,2.4,0),38,'sala',LP)
foto('videogame() revista(nota)',no(CM,put(mo.videogame(),(-1.6,0,1),-14,.8),put(mo.revista('JOGOS','#8a2a2a','#c9a24a','2 DE 5',3),(2.2,2.2,0),-10)),(0,5,16),(0,1.8,0),40,'sala',LP)
foto('moto() piloto() capacete()',no(CM,put(no(mo.moto(1.),mo.piloto(t)),(-.6,0,0),38),put(mo.capacete(),(4.2,1.1,4.0),-30)),(2,6,28),(.6,3.6,0),40,'noite',LP)
for n_,q_,e_,a_ in(('loja_jogos() pilha_jogos(n)',no(*mo.loja_jogos(),put(mo.pilha_jogos(15),(-1.5,4.28,.1),0,.66)),(-1,9,25),(0,7.6,0)),('patio_escola()',mo.patio_escola(),(4,9,34),(2,8,0)),('porta_firma() balao_fala()',no(CM,put(mo.porta_firma('#5d6b7e'),(-1.6,0,0)),put(mo.balao_fala(),(3.4,7.4,.5))),(1,6,24),(.6,5,0))): foto(n_,q_,e_,a_,46,'dia' if 'patio' in n_ else 'loja90' if 'loja' in n_ else 'sala',LP)
# ---- pecas de pegadinha (truques.py)
import truques as tq
VT=lambda *q:np.array(q,float);LT=[(5,9,12,1.6,1.2,.8,16)]
foto('bota(cano,lado,ponta)',no(CM,tq.bota((-2.6,0,0),30,1.3),tq.bota((.4,0,1),30,1.3,cano=46),tq.bota((3.2,0,-.5),30,1.3,ponta=24,lado=18)),(0,5,19),(.4,2.2,0),40,'dia',LT)
foto('luva_em(...) vem(t) selo_bota()',no(CM,tq.luva_em((1.6,4.2,1),(-1,.25,0),(0,1,0),t,tq.vem(t)[0],2.3),put(tq.selo_bota(),(-2.6,4.4,0),0,1.1)),(0,5,18),(0,3.8,0),42,'dia',LT)
q_,F_=tq.isca((0,-1.2,0),t,VT(0,14,17),1.,1.7,t-1.3);foto('chao_furado() isca()',no(tq.chao_furado(4.2,fundo=20),q_),(0,14,17),(0,0,0),44,'noite',[*F_,(0,1.4,0,2.,1.3,.45,8),*LT])
foto('seta(txt) placa_m(txt)',no(CM,put(tq.seta('TESOURO',poste=5.2),(-1.4,0,-1)),put(tq.placa_m('CUIDADO',5.2,1.8),(1.6,5.4,2.4))),(0,5,21),(0,4.2,0),42,'dia',LT)
foto('armadura(ph,maos)',no(CM,tq.armadura((0,0,0),24,t,ph=1.0,maos=((-1.6,6.4,3.4),(1.6,6.0,3.4)),pose='garra')),(1,6.5,28),(0,5.6,0),42,'dia',LT)
foto('poco_pedra() balde() braco_nu()',no(CM,tq.poco_pedra(),put(tq.balde(),(0,6.5,0)),tq.braco_nu((-.9,5.4,.4),(0,1,0),(0,0,1),t)),(2,8,24),(0,4.6,0),42,'dia',LT)
foto('peca_qc(i) notas(o,x)',no(CM,*[put(tq.peca_qc(i),((-1.6,1.6)[i%2]*(1.12 if i==1 else 1),(6.6,3.4)[i//2]+(.5 if i==1 else 0),0)) for i in range(4)],tq.notas((-4.4,3,0),1.3)),(0,5,19),(0,5,0),42,'dia',LT)
foto('machado_p() espinhos() pedrona()',no(CM,put(tq.machado_p(),(-2.4,14,0),0,1.,rot('z',20)),put(tq.espinhos(),(1,0,3)),put(tq.pedrona(2.3),(4,2.3,-2)),put(tq.bandeirinha(t),(-4,0,4))),(0,6,26),(0,5,0),42,'dia',LT)
# ---- o trapaceiro: personagem pronto de pecas.py (guardado para outros videos; o Patches e outro, logo abaixo)
PT={'armL':(0,0,4),'armR':(0,0,-4),'foreL':(-14,0,0),'foreR':(-14,0,0)}
foto("trapaceiro(pose,'malandro')",no(CM,trapaceiro(PT,'malandro',(0,0,0),-24,t)[0]),(0,6.2,25),(0,4.95,0),27,'sala',LP)
foto('trapaceiro(...) de costas',no(CM,trapaceiro(PT,'malandro',(0,0,0),158,t)[0]),(0,6.2,25),(0,4.95,0),27,'sala',LP)
foto('CARAS_TRAP: sorrisao medo perdido',no(CM,*[put(cabeca_trap(n_,t=t),((i-1)*3.5,(4.6,1.2,4.6)[i],0),(12,0,-12)[i]) for i,n_ in enumerate(('sorrisao','medo','perdido'))]),(0,5,17),(0,4.6,0),36,'sala',LP)
foto('cabeca_trap(so_capuz=True) saco_trap()',no(CM,cabeca_trap(o=(-1.9,2.0,0),yaw=20,so_capuz=True),put(saco_trap(),(2.1,1.8,0),160)),(0,4,15),(0,2.9,0),40,'sala',LP)
# ---- o Patches dos jogos: personagem pronto de pecas.py
foto("patches(pose,'malandro')",no(CM,patches(PT,'malandro',(0,0,0),-24,t)[0]),(0,6.2,25),(0,4.95,0),27,'sala',LP)
foto('patches(...,sacola=1.3)',no(CM,patches(PT,'assobio',(0,0,0),-140,t,sacola=1.3)[0]),(0,6.2,25),(0,4.95,0),27,'sala',LP)
foto('CARAS_PATCHES: sorrisao medo pedinte',no(CM,*[put(cabeca_patches(n_,t=t),((i-1)*3.5,(4.6,1.2,4.6)[i],0),(12,0,-12)[i]) for i,n_ in enumerate(('sorrisao','medo','pedinte'))]),(0,5,17),(0,4.6,0),36,'sala',LP)
foto('cabeca_patches(pano=0) bota_patches()',no(CM,cabeca_patches('malandro',(-1.9,2.0,0),20,t=t,pano=0),put(bota_patches(),(2.1,.6,0),50,1.1)),(0,4,15),(0,2.9,0),40,'sala',LP)
from bichos import grilo   # do video da jogadora que usa a mente
TL=[(2,12,10,1.6,1.2,.8,18)];dn=posed(idle(t),'neutro',t=t);_tv=lambda:no(mo.quarto(),mo.na_tv(lambda:tela(no(forno(),put(giant(t,150),(0,-1,-24),180)),(0,6,19),(0,11,-10),58,'forno',[(0,18,-34,3.4,1.5,.6,26)],t=t)))
foto('quarto() na_tv(cena)',no(_tv(),put(mo.sofa_baixo(),(0,0,5),180)),(2,9,27),(0,7.5,0),50,'quarto_h',TL);foto('quarto_fundo(hora) gaveteiro()',no(mo.quarto_fundo(22.6),put(mo.gaveteiro(),(0,0,0)),put(mo.gaveta_(),(0,0,2.6))),(1,13,24),(0,8,0),48,'quarto_h',TL)
foto('touca_don(W,k) acende(x)',no(CM,dn[:3],mo.touca_don(dn[3],mo.acende(.6,9),t)),(1,8,13),(0,7.4,0),40,'sala',LP);foto('sombra_dela() cadeira()',no(CM,mo.sombra_dela(t,idle(t),(0,0,0),20,1.,1.)[0]),(1,6,19),(0,5.4,0),40,'sala',LP)
foto('palco_mente() pedra_mente(r)',no(mo.palco_mente(),put(mo.pedra_mente(5.),(3.5,4.6,-2)),put(dn[:3],(-4.4,0,2),50)),(0,8,34),(0,7,0),46,'mente',TL);foto('lona() grilo()',no(mo.palco_mente(),mo.lona(),grilo(t,(1.6,0,2),-20)),(0,5,20),(0,4.4,0),46,'mente',TL)
foto('celular_() coracao()',no(CM,put(mo.celular_(),(-1.6,0,0),14,.62),put(mo.coracao(),(4.0,4.6,1),-14,1.5)),(0,6,24),(0,4.8,0),42,'sala',LP);foto('lousa() relogio_bolso(g)',no(CM,put(mo.lousa(7,5,3),(-3.2,0,0),12),put(mo.relogio_bolso(70),(4.4,3.4,1),-12,.30)),(0,7,28),(0,5,0),44,'sala',LP)
foto('fachada_jogos() cadeira_rodas()',no(mo.fachada_jogos(),put(mo.cadeira_rodas(),(0,0,6),150)),(-3,8,29),(0,8.4,0),50,'sala',[(0,10,-3,1.8,1.4,.85,14),(2,9,14,1.,.8,.6,14)])
import presentes as pr   # do video da roupa de Elden Ring
LE=[(4,10,13,1.5,1.2,.9,18)];_g=pr.golpista(PT,(0,0,0),0,t,hand=(('L',(2.1,5.2,1.2)),('R',(-2.1,5.2,1.2))));_c=pr.casaco_aberto(_g[1],t)[0]
foto('calcola(perigo,infla) no_chao_()',no(CM,pr.calcola((-1.9,6.4,0),t,1.,-14),pr.no_chao_((3.2,0,3),t,.8,20,.7)),(0,6,20),(0,4,0),42,'sala',LE);foto('embrulho(ab=0..1) jaula()',no(CM,pr.embrulho((-4.4,0,4),20),pr.embrulho((4.6,0,4),-16,ab=1.),pr.jaula((0,0,-3))),(0,9,30),(0,5.4,0),44,'sala',LE)
foto('golpista() casaco_aberto()',no(CM,_g[0],_c),(0,6.4,22),(0,5,0),38,'sala',LE);foto('cracha() plaquinha(txt) etiquetao()',no(CM,put(pr.cracha(),(-3.2,7.2,0),12,1.7),put(pr.plaquinha('NÃO COLOU'),(3.0,4.6,0),-10),put(pr.etiquetao(),(-1.2,2.4,2),6,.8)),(0,6,21),(0,4.8,0),44,'sala',LE)
foto('mochila() camarao() vaporzinho()',no(CM,pr.mochila((-2.6,2.3,0),24),put(pr.camarao(),(2.9,3.4,1),0,1.5),pr.vaporzinho((2.9,4.8,1),t,1.,1.4)),(0,5,18),(0,3.2,0),40,'sala',LE);foto('lupa tenaz escudo capacete oculos',no(CM,put(pr.lupa(),(-4.2,4.6,1),0,1.3),put(pr.tenaz(),(-1.9,2.6,2)),put(pr.escudo(),(2.6,0,-1),-14),put(pr.capacete(),(-1.4,6.6,0)),pr.oculos(o=(-3.6,1.6,3),s=1.5)),(0,6,21),(0,4.2,0),44,'sala',LE)
foto('medidor(k) botao_apagar() sineta_()',no(CM,pr.medidor((-2.6,6.6,0),.8,'EXISTE?','SIM','NÃO'),*[put(q,(2.6,1.2,1),-10,1.3) for q in pr.botao_apagar()],put(pr.sineta_(),(-2.6,1.2,2),0,1.6)),(0,6,19),(0,4.2,0),42,'sala',LE);foto('espantalho feno calendario_dias',no(CM,put(pr.espantalho(),(-4.2,0,0),14),pr.feno((1.2,1.5,4),30),pr.calendario_dias((4.6,8.6,0),.35,[180,179])),(0,6,27),(0,5,0),42,'sala',LE)
foto('foguete(fogo_) pa() carrinho()',no(CM,pr.foguete((-4.6,1.4,2),t,1.),put(pr.pa(),(-1.6,6.2,1),0,1.,rot('z',10)),pr.carrinho((3.2,0,0),60)),(0,7,25),(0,3.8,0),42,'dia',LE);foto('guarda_roupa roupa_cabide lixeira',no(CM,pr.guarda_roupa(),*[no(pr.cabide((x,16.2,-2.4)),put(pr.roupa_cabide(c),(x,15.25,-2.4))) for x,c in((-3,'#4a5a78'),(2.6,'#7a4a5e'))],put(pr.pe_de_cabra(),(-7.6,3,3),0,1.5,rot('z',-20)),pr.lixeira((7.2,0,3))),(0,10,38),(0,8.6,0),42,'sala',LE)
foto('guarda_pedra lanterna esteira',no(CM,pr.guarda_pedra(PT,(-3.4,0,-2),14,t)[0],pr.esteira(),pr.cordao(),put(pr.lanterna(),(3.4,4.2,0),0,1.4,rot('z',-50))),(0,8,27),(0,4.6,0),42,'sala',LE);foto('parede_luz(toques)',no(CM,pr.parede_luz((0,0,0),24,toques=((.15,1.,6.),))),(0,7,27),(0,6.2,0),44,'sala',LE)
foto('noite_estrada() arvore_reino()',no(pr.noite_estrada(),put(pr.arvore_reino(),(0,0,-88),0,9.)),(0,11,38),(0,20,-40),56,'lua',LE)
# ---- a porta que nao existia (video do Demon's Souls)
import cenas.demons_souls_porta as pt
from povo import penetrator
VP=lambda *q:np.array(q,float);LB=[*pt.luz_beco(t),*pt.luz_p(1.3,t)]
foto('penetrator()',no(CM,put(penetrator(),(0,0,0),18)),(2,9,34),(0,7.4,0),42,'tarde',[(6,12,14,1.6,1.3,1.0,18)])
foto('pt.outro_lado(t,eye) varanda_()',*(lambda r:(r[0],(4,10,16),(.4,6.5,-9),46,'varanda',r[1]))(pt.outro_lado(t,VP(4,10,16))))
foto('pt.beco() porta_(ab=0)',no(pt.beco(t),pt.porta_(0,1.3,t)),(3,8,30),(0,7.4,0),46,'viela',LB,luz=[pt.chao_luz(1.)])
foto('pt.castelo(k=.55)',no(pt.terreno(),pt.castelo(.55,t)),(0,14,78),(0,16,-4),46,'tarde')
foto('pt.corvo() ninho_()',no(pt.pedra_c(),pt.ninho_(),pt.corvo((0,1.0,0),t,-14,1.,cab=(0,12,8))[0]),(0,6,24),(0,3.4,0),42,'tarde',[(5,9,12,1.6,1.3,1.0,16)])
foto('pt.bau(ab,porta) chuva_m()',no(CM,pt.bau((0,0,0),-14,100,80),pt.chuva_m(.9,40,VP(0,0,0),4.2,7.4,4,.01)),(-2,8,27),(0,3.6,0),42,'sala',LP)
foto('pt.camera_b() postal_()',no(CM,put(pt.postal_(t),(2.4,0,-3),-8,.72),pt.camera_b(VP(-3.2,0,1),VP(-3.2,7.2,1),7.2)),(0,7,28),(0,5.6,0),42,'sala',LP)
foto('pt.moeda_b() chave_v() lista(3)',no(CM,put(pt.moeda_b(),(-2.2,1.6,1),20,1.5),put(pt.chave_v(),(.4,2.2,1.5),14,1.3),put(pt.lista(3),(2.9,3.0,-.5),-12)),(0,4.4,16),(.2,2.6,0),42,'sala',LP)
import catarina as ct
from cenas import dark_souls_cebola as ce
foto('catarina()',no(CM,ct.catarina(idle(t),(0,0,0),18,t,espada=None,escudo=None)[0]),(2,8,30),(0,6.0,0),42,'tarde',LP);foto('catarina(senta) tora()',no(CM,ce.k_sentado(t,(0,0,0),-16)[0],put(slab((0,1.0,-.6),(7,2.0,2.4),'#6a5138',.1))),(2,7,28),(0,4.6,0),42,'tarde',LP)
foto('no_banco(t,h) no_piso(t)',no(CM,put(slab((-3,.95,-.5),(4,1.9,2.2),'#6a5138',.1)),posed(no_banco(t,1.9,(-3,0,0),14),'feliz',(-3,0,0),14,t=t)[:3],posed(no_piso(t,(3.2,0,0),-14),'sereno',(3.2,0,0),-14,t=t)[:3]),(0,7,28),(0,4.0,0),42,'tarde',LP)
foto('ct.elmo_c() escudo_c() espadona()',no(CM,put(ct.elmo_c(),(-3.0,.3,0),20),put(ct.escudo_c(),(1.0,2.4,0),-14),put(ct.espadona(),(4.0,5.4,0),0,1.0,R=rot('x',180))),(0,6,26),(.3,3.4,0),42,'tarde',LP)
foto('ct.papel_plano(1) carta()',no(CM,put(ct.papel_plano(1.,1.6),(-1.9,3.4,0)),put(ct.carta(1.8),(2.3,3.2,0))),(0,4.4,16),(.2,3.2,0),42,'tarde',LP)
foto('ce.comedor() ce.prata()',no(CM,ce.comedor((-3.2,0,0),(.1,1,.5),t),ce.prata(idle(t),(3,0,-1),-12,t)[0]),(0,8,32),(0,5.0,0),42,'tarde',LP)
# ---- o lobo que te reconhece (video do Dark Souls)
import sif as sf
from cenas import dark_souls_sif as ss
LU=[sf.FRENTE(4,11,16,1.3,24)]
foto('sif(espada=1)',no(sf.clareira(),sf.lua_c(),sf.sif(sf.l_guarda(t),(0,0,0),14,t,1.,espada=1.)[0]),(3,7,34),(0,8,0),46,'clareira',LU,ext=40);foto('filhote() reconhece(p,1)',no(CM,sf.filhote(sf.reconhece(sf.l_senta(t),1.),(-2.6,0,0),20,t,.45)[0],sf.filhote(sf.l_cheira(t),(2.6,0,0),-40,t,.45)[0]),(0,5,20),(0,2.8,0),42,'tarde',LP)
foto('l_uiva l_deita l_cai',no(CM,sf.sif(sf.l_uiva(t),(-6.4,0,-2),60,t,.6)[0],sf.sif(sf.l_deita(t),(1.2,0,-1),-50,t,.6)[0],sf.sif(sf.l_cai(1.,t),(6.6,0,-3),-40,t,.6)[0]),(0,9,32),(0,4.0,0),42,'tarde',LP);foto('artorias() escuridao()',*(lambda a:(no(CM,a[0],sf.escuridao(a[1],t)),(3,8,34),(0,8,0),44,'oolacile',LP))(sf.artorias(sf.art_pe(t),(0,0,0),10,t)))
foto('sf.espadona() escudo_a(luz) anel_a()',no(CM,put(sf.espadona(),(-3.6,7.4,0),0,.8,rot('x',180)),put(sf.escudo_a(1.),(.6,1.4,0),-10,.8),put(sf.anel_a(.5),(4.6,2.6,1),30,2.2)),(0,6,26),(0,4.4,0),42,'sala',LP);foto('sf.tumulo_a(musgo)',no(CM,sf.tumulo_a(1.)),(3,7,28),(0,5.6,0),44,'tarde',LP)
foto('ss.vitral() bardo()',no(ss.vitral(1.,1.,1.,t),ss.bardo(t,(-4.5,ss.FL,7.5),40)),(.5,4.6,36),(0,6.9,0),47,'vidro',[(0,5,19,1.05,.78,.50,14)]);foto('ss.manus()',no(ss.gruta_m(),ss.manus((0,0,-16),t)),(0,9,36),(0,12.5,-16),50,'abismo',[(0,10,9,.62,.72,1.,18)])
def _est(h,w):   # uma faixa de cada estacao, lado a lado, do tumulo
    L=[];f=w//5
    for i in range(5): q=cv2.resize(np.asarray(ss.estacao_s(i,.6,t))[:,:,:3],(w,h));x=int(w*(.24+.02*i));L.append(q[:,x:x+f])
    return np.hstack(L)
foto('ss.estacao_s(0..4)',sf.tumulo_a(1.),(0,7,20),(0,6,0),46,'clareira');_k=K[-1].copy();K[-1]=_est(*K[0].shape[:2]);K[-1][:30]=np.where(_k[:30].max(2,keepdims=True)>200,_k[:30],K[-1][:30])
foto('ss.bifurca() placa()',no(ss.bifurca(),ss.placa(),ss.longe_e(t),ss.longe_d(t)),(.4,8.6,33),(-.2,4.6,-8),50,'clareira',[sf.FRENTE(3,10,16,1.15,20),ss.luz_d(t)],ext=44);foto('ss.sombra_h() redoma()',no(ss.gruta_a(),ss.redoma((0,0,-4),t),*[ss.sombra_h((x,0,2),t,i,9.,(0,7,30)) for i,x in enumerate((-5.5,5.5))]),(0,7,30),(0,5,0),46,'abismo',[(0,8,10,.6,.8,1.2,16)])
# ---- o gigante que sumiu (video do Shadow of the Colossus): colossos.py. O clima mesa_n, da maquete, vem do arquivo do video
import colossos as co
import cenas.shadow_colossus_gigante_sumiu
v_,_=co.valus(co.v_pe(t),(0,0,-16),-18,1.0,t);foto('co.valus(co.v_pe(t)) planicie(t)',no(co.planicie(t),v_),(3,9,36),(0,19,-16),58,'planicie_',ext=60,cen=(0,14,-16))
a_,Ic=co.agro(c_pe(t),(0,0,0),50,t);foto('co.agro(c_pe(t))',no(chao(),a_),(0,7,26),(0,5.4,0),42,'dia',SOL)
foto('co.arena(t)',co.arena(t),(2.5,19,co.RA+17),(0,6.5,-4),54,'arena_dia',ext=50,cen=(0,4,co.RA-8))
foto('co.mapa(nx=8) (os X)',no(CM,put(co.mapa(1.,8,sx=1.25),(0,1.2,0),R=rot('x',-74))),(0,9,5.5),(0,1.0,0),40,'sala',LP)
foto('co.cacador(i,acao) cacador_cavalo(i)',no(co.planicie(t),co.cacador(0,'procura',(-6,0,2),20,t),co.cacador(5,'risca',(0,0,4),0,t),co.cacador_cavalo(1,(7,0,-3),-34,t,2.)),(1,7,30),(0,5,0),44,'manha_',ext=36,cen=(0,4,0))
e_=V(0,13,41);foto('co.aranha verme fenix (luz)',no(co.arena(t,gno=False),co.aranha(e_,(-11,0,2),25,.34,t,w=.2,k=1.),co.verme(e_,(1,0,-14),0,.36,t,w=.2,k=1.,sai=1.),co.fenix(e_,(11,7,0),-30,.30,t,w=.2,k=1.,asa=1.)),e_,(0,10,-6),60,'arena_noite',ext=60,cen=(0,8,0))
foto('co.represa() mar_n(t)',no(co.mar_n(t),put(co.represa(),(-34,0,-250),8)),(2.6,9.9,0),(-9,30,-90),58,'mar_nevoa',ext=150,cen=(-34,50,-240))
foto('co.maquete(f,t)',co.maquete(1.,t),(-250,300,640),(12,92,-60),43,'mesa_n',[(40,420,60,1.05,.78,.50,560)],ext=380,cen=(0,0,-40))
# ---- a promessa do Cebolao (video do Dark Souls 3): siegward.py. Os climas trono, frio_c e lembra vem do arquivo do video
import siegward as sw
from cenas import dark_souls_3_cebolao as d3
foto('d3.y_trono(t) sw.trono()',no(sw.sala_y(),put(sw.trono(),(0,0,-40)),d3.y_trono(t)[0]),(1,8,24),(0,15,-34),47,'trono',d3.luz_y(t,1.1))
y_,Iy=d3.y_facao(sw.y_pe(t),VP(0,0,-27),t,(-2.4,17.4,11.5),(.12,1,-.14));foto('d3.y_facao(y_pe) brasas_y',no(sw.sala_y(),y_,sw.brasas_y(Iy,t)),(1,6,27),(0,15,-20),48,'trono',d3.luz_y(t,1.1,-18))
foto('sw.yhorm(y_joelho,inteiro=1)',no(sw.sala_y(),sw.yhorm(sw.y_joelho(t),(1.5,0,-12),0,1.,t,0.,.3,1.,'aberta')[0]),(-1,17,27),(0,15,-4),47,'lembra',[(-7,16,14,1.5,1.2,.9,26),(8,10,12,1.1,.9,.7,20)])
foto('sw.facao() tempestade()',no(CM,put(sw.facao(),(-3.0,8.6,0),0,.5),put(sw.tempestade(),(4.0,2.6,0),0,.8)),(0,7,32),(.4,6.6,0),42,'tarde',LP)
foto('sw.sem_armadura() canecao()',no(CM,sw.sem_armadura(idle(t),(-1.6,0,0),14,t)[0],put(sw._canecao(1),(3.4,1.5,2),20,1.5)),(0,7,28),(.2,5.4,0),42,'tarde',LP)
foto('d3.cozinha() caldeirao()',no(d3.cozinha(),put(d3.caldeirao(),tuple(d3.CALD)),d3.vapor(VP(*d3.CALD)+VP(0,3.5,0),t)),(0,8,27),(0,7,0),42,'masmorra',[(-3,8,11,1.1,.86,.56,15),(5,8,10,.9,.7,.5,14)])
foto('d3.prisao() grade_c()',no(d3.prisao(),put(d3.grade_c(),(2.35,0,-.9),230)),(0,7.4,24),(.1,6.7,0),42,'masmorra',[(-2,8,11,1.0,.8,.58,16)]);foto('d3.encruzilhada()',d3.encruzilhada(),(0,8.6,25),(0,6.5,-4),42,'masmorra',[(4.5,8,-4.5,2.3,1.75,.95,12),(-3.85,-2,-15,3.6,1.15,.34,16),(0,9,12,.75,.7,.8,15)])
foto('d3.demonio_f(t,1) cinzas()',no(d3.cinzas(),d3.demonio_f(t,1.,(0,0,-18),.72)[0]),(0,9,24),(0,12,-12),47,'cova',[(0,24,-4,4.6,2.4,1.0,34)]);foto('d3.casca() degrau_y()',no(sw.sala_y(),d3.degrau_y(),d3.casca()),(1,7,24),(.8,5.4,0),42,'ash_f',[(-5,9,12,.7,.78,.95,16),(5,8,11,.5,.6,.8,15)])
foto('d3.duas_portas()',d3.duas_portas(),(0,8,25),(0,7.6,0),42,'forno',[(-4,9,13,1.3,1.05,.8,18)]);foto('d3.portas_y(a) entrada_y()',no(d3.entrada_y(),*d3.portas_y(.8)),(1,7,24),(0,9,-8),46,'trono',[(0,9,-12,3.8,2.6,1.2,22),(-4,8,13,.72,.76,1.,14)])
n=8;K+=[np.zeros_like(K[0])]*(-len(K)%n);cv2.imwrite(sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'catalogo.png'),np.vstack([np.hstack(K[i:i+n]) for i in range(0,len(K),n)])[:,:,::-1],[cv2.IMWRITE_PNG_COMPRESSION,9])   # um terco menor, sem perda; demora uns 40 s a mais
