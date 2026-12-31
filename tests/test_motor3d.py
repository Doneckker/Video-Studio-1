"""Testes do motor 3D (cerca de meio minuto). Uso, na raiz do projeto:  python3 -m unittest discover tests
Nao gravam nada no projeto: o que precisa de arquivos roda numa pasta temporaria com espaco e acento no nome."""
import glob,json,os,shutil,subprocess,sys,tempfile,unittest
RAIZ=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/..');A3=RAIZ+'/scripts/3d';sys.path.insert(0,A3)
import numpy as np,eng,film,pecas,estudio
from pecas import VOZ,GS
PRONTOS=sorted(os.path.basename(os.path.dirname(f)) for f in glob.glob(RAIZ+'/productions/*/video3d.json'))
def quad(z,cor,l=2.):
    """dois triangulos de frente para a camera, no plano z"""
    a,b,c,d=(-l,-l,z),(l,-l,z),(l,l,z),(-l,l,z);return [[a,b,c],[a,c,d]],[cor]*2
def cena(*qs):
    T=np.array([t for q in qs for t in q[0]],float);C=np.array([c for q in qs for c in q[1]],float);return T,C,np.zeros(len(T))
def desenha(m,W=160,H=160,**k): return eng.render(*m,W,H,(0,0,10),(0,0,0),30,**{'ss':1.5,'cen':(0,0,0),**k})

class Desenhista(unittest.TestCase):
    def test_pecas_no_mesmo_plano(self):
        """a ultima desenhada vence por inteiro, sem chuvisco, qualquer que seja a camera"""
        A,V=(.8,.1,.1),(.1,.8,.1)
        for dx in(0,.013,.31):
            T,C,E=cena(quad(0,A),quad(0,V,1.));im=eng.render(T,C,E,160,160,(dx,.7,10),(0,0,0),30,ss=1.5,cen=(0,0,0),bloom=0).astype(int);m=im[70:90,70:90];self.assertTrue((m[...,1]>m[...,0]).all())
    def test_frente_cobre_fundo(self):
        """0,02 de distancia basta para a peca da frente vencer, mesmo desenhada antes"""
        im=desenha(cena(quad(.02,(.8,.1,.1)),quad(0,(.1,.8,.1))),bloom=0).astype(int);m=im[60:100,60:100];self.assertTrue((m[...,0]>m[...,1]).all())
    def test_pecas_finas(self):
        """figura achatada num pergaminho: 0,0003 de distancia a 10 da camera ainda separa a roupa da perna"""
        im=desenha(cena(quad(.0003,(.8,.1,.1)),quad(0,(.1,.8,.1))),bloom=0).astype(int);m=im[60:100,60:100];self.assertTrue((m[...,0]>m[...,1]).all())
    def test_ceu_e_nada_desenhado(self):
        T,C,E=cena(quad(30,(1,1,1)));im=desenha((T,C,E));self.assertEqual(im.shape,(160,160,3));self.assertLess(int(np.ptp(im.astype(int),axis=1).max()),2)
    def test_mesma_imagem_com_qualquer_numero_de_nucleos(self):
        cod=f"import sys;sys.path.insert(0,{A3!r});import film,pecas,hashlib;from pecas import semente;pecas.W,pecas.H,pecas.SS=180,320,1.5;film.carrega({PRONTOS[0]!r});cs,sc,ws=film.timeline({PRONTOS[0]!r});film.voz(sc[1][0]+1,sc,cs,ws,film.MOUTH);semente(7);print(hashlib.sha1(film.SC[cs[1]](1,sc[1][1],sc[1][0]+1).tobytes()).hexdigest())"
        P=[subprocess.Popen([sys.executable,'-c',cod],stdout=subprocess.PIPE,text=True,env=dict(os.environ,OMP_NUM_THREADS=n)) for n in('1','3','8')];r={p.communicate()[0].strip() for p in P};self.assertEqual(len(r),1);self.assertEqual(len(r.pop()),40)
    def test_acabamento(self):
        """curva de tom e gama em C contra a mesma conta em numpy"""
        import ctypes;o=np.linspace(0,6,3000,dtype=np.float32);b=o[::-1].copy();r=np.empty(3000,np.uint8);eng.lib.acaba(eng.fp(o),eng.fp(b),ctypes.c_long(3000),ctypes.c_float(.5),ctypes.c_float(1.1),r.ctypes.data_as(ctypes.c_void_p));v=(o+.5*b)*1.1;v=np.clip(v*(1+v*.12)/(1+v*.45),0,1)**(1/2.2);self.assertLessEqual(np.abs(r.astype(int)-(v*255+.5).astype(int)).max(),1)
    def test_compila_ao_mesmo_tempo(self):
        """varios processos abrindo o motor pela primeira vez: todos funcionam e nao sobra provisorio"""
        with tempfile.TemporaryDirectory(prefix='motor é ') as d:
            for f in('eng.py','r.c'): shutil.copy(f'{A3}/{f}',d)
            P=[subprocess.Popen([sys.executable,'-c','import eng;eng.lib.render;eng.lib.acaba;print("ok")'],cwd=d,env={**os.environ,'MOTOR3D':'cpu'},stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True) for _ in range(4)];self.assertEqual([p.communicate()[0].strip() for p in P],['ok']*4);self.assertEqual([f for f in os.listdir(d) if '.so.' in f],[])

class Filme(unittest.TestCase):
    def test_quadros_de_cada_cena(self):
        """as cenas dividem o video sem buraco nem repeticao"""
        for s in PRONTOS:
            cs,sc,_=film.tempos(s);N=int(sum(sc[-1])*film.FPS);self.assertEqual([j for i in range(len(cs)) for j in film.quadros(sc,N,i)],list(range(N)),s)
    def test_trecho_igual_a_cena_inteira(self):
        """comecar no meio da cena da o mesmo rosto (boca, piscar, maos) de quem veio desde o comeco"""
        s=PRONTOS[-1];film.carrega(s);cs,sc,ws=film.timeline(s);N=int(sum(sc[-1])*film.FPS)
        def ate(i,k):
            film.descansa()
            for j in film.quadros(sc,N,i)[:k+1]: film.voz(j/film.FPS,sc,cs,ws,film.MOUTH)
            return json.dumps([{k_:VOZ[k_] for k_ in('ab','forma','pisca','maos')},list(GS)],default=float)
        a=ate(1,40)
        for i in(0,2): ate(i,25)   # outras cenas no meio
        self.assertEqual(a,ate(1,40))
    def test_gravacao(self):
        """video gravado por inteiro; quando o ffmpeg falha ha erro e o arquivo anterior fica como estava"""
        with tempfile.TemporaryDirectory(prefix='saída é ') as d:
            W,H=pecas.W,pecas.H;pecas.W,pecas.H=64,96;v=d+"/a 'b.mp4";fr=lambda t:np.full((96,64,3),int(t*300)%255,np.uint8)
            try:
                film.filma(fr,range(12),v);self.assertEqual(estudio.quadros_de(v),12);film.filma(fr,range(9),d+'/c.mp4');estudio.cola([v,d+'/c.mp4'],d+'/junto.mp4');self.assertEqual(estudio.quadros_de(d+'/junto.mp4'),21);antes=open(v,'rb').read()
                pecas.W=63   # largura impar: o x264 recusa
                with open(os.devnull,'w') as nada:
                    velho=os.dup(2);os.dup2(nada.fileno(),2)
                    try:
                        with self.assertRaises(RuntimeError): film.filma(lambda t:np.zeros((96,63,3),np.uint8),range(12),v)
                    finally: os.dup2(velho,2);os.close(velho)
                self.assertEqual(open(v,'rb').read(),antes);self.assertEqual(sorted(os.listdir(d)),["a 'b.mp4",'c.mp4','junto.mp4'])
            finally: pecas.W,pecas.H=W,H
    def test_juncao_no_tempo_certo(self):
        """trechos de qualquer tamanho juntos: cada quadro continua exatamente em n/30 de segundo"""
        with tempfile.TemporaryDirectory(prefix='junta ') as d:
            W,H=pecas.W,pecas.H;pecas.W,pecas.H=64,96;tex=np.random.default_rng(3).integers(0,255,(300,300,3),np.uint8);n=[38,14,11,38,8]   # com imagem lisa o desvio nao aparece
            try:
                P=[f'{d}/{k}.mp4' for k in range(len(n))];[film.filma(lambda t:tex[int(t*20):int(t*20)+96,int(t*30):int(t*30)+64].copy(),range(sum(n[:k]),sum(n[:k+1])),p) for k,p in enumerate(P)]
                estudio.cola(P[:3],d+'/a.mp4');estudio.cola([d+'/a.mp4',*P[3:]],d+'/b.mp4')
            finally: pecas.W,pecas.H=W,H
            t=sorted(float(l) for l in subprocess.run(['ffprobe','-v','error','-show_entries','packet=pts_time','-of','csv=p=0',d+'/b.mp4'],capture_output=True,text=True,check=True).stdout.split());self.assertEqual(len(t),sum(n));self.assertLess(max(abs(a-i/30) for i,a in enumerate(t)),1e-4)
    def test_marcas(self):
        """cena reaproveitada so se tempos, falas, boca e tamanho forem os mesmos; mudar uma cena nao invalida as distantes"""
        s=PRONTOS[0];cs,sc,_=estudio.tempos(s);a,m=estudio.marcas(s,'270x480','1',cs,sc);self.assertEqual(estudio.marcas(s,'270x480','1',cs,sc),(a,m));b,_=estudio.marcas(s,'1080x1920','1.5',cs,sc);self.assertFalse(set(a.values())&set(b.values()));mais=[*sc[:-1],(sc[-1][0],sc[-1][1]+.5)];c,_=estudio.marcas(s,'270x480','1',cs,mais);self.assertEqual([k for k in cs if a[k]!=c[k]],[cs[-1]])
    def test_um_render_por_pasta(self):
        with tempfile.TemporaryDirectory(dir=estudio.ROOT if os.access(estudio.ROOT,os.W_OK) else None,prefix='.teste-') as d:
            t=estudio.reserva(d)
            with self.assertRaises(SystemExit): estudio.reserva(d)
            t.close();estudio.reserva(d).close()

class Imagens(unittest.TestCase):
    def test_paginas_de_cenas(self):
        antes=estudio.ROOT;P=film.pecas;tam=P.W,P.H,P.SS
        with tempfile.TemporaryDirectory() as d:
            os.symlink(antes+'/public',d+'/public');estudio.ROOT=d
            try:
                self.assertEqual(estudio.cenas('dark-souls-patches',['chute','aranha']),1);f=glob.glob(d+'/out/dark-souls-patches/cenas/*.jpg');self.assertEqual(len(f),1)
                im=estudio.np.array(film.Image.open(f[0]));self.assertEqual(im.shape[1],1080);self.assertGreater(im.std(),10)
                with self.assertRaises(SystemExit): estudio.cenas('dark-souls-patches',['nao-existe'])
            finally: estudio.ROOT=antes;P.W,P.H,P.SS=tam
class Revisao(unittest.TestCase):
    SALTOS='jaula                 0.10s   7 blocos  salto   51   OLHAR\njaula                 2.00s   2 blocos  salto   20\naviso                 7.56s  121 blocos  salto  121   OLHAR\n3 saltos: out/x/saltos.png\n'
    BRACOS='== jaula (5.8s)\n   longe     ?                                            de  0.10s a  1.41s,  55 quadros, maior 0.99\n   atravessa Donecker R    cena (cor #4e7883)             de  9.59s a 11.41s,  10 quadros, maior 558\n== aviso (4.0s)\n   semcorpo  golpista                                     de  1.90s a  1.90s,   1 quadros, maior 200\n'
    CONF='ok    ate 3 minutos\nVER   quadros parados: 40\nVER   aviso: enquanto ele fala, trilha e efeitos ficam so 5.0 dB abaixo da voz\nha pontos para ver acima\n'
    def test_lista_unica(self):
        """todo defeito que uma conferencia acusa aparece na cena certa; corte de camera e contato so entram no resumo"""
        A=estudio.junta(['jaula','aviso'],self.SALTOS,self.BRACOS,self.CONF,["aviso: 'e',1 nao existe"])
        self.assertEqual(A[''],['quadros parados: 40'])
        self.assertEqual([l.split()[0] for l in A['jaula']],['salto','braco','contato','imagem']);self.assertIn('longe 0.10 a 1.41s (maior 0.99)',A['jaula'][1])
        self.assertEqual([l.split()[0] for l in A['aviso']],['som','palavra','braco','imagem']);self.assertIn('semcorpo golpista',A['aviso'][2]);self.assertIn('1 trocas da tela inteira',A['aviso'][3])
    def test_conferencia_que_quebra_aparece(self):
        """uma conferencia que para no meio nao pode passar por "sem defeito" """
        import contextlib,io;from unittest import mock
        def corre(quebra):
            with tempfile.TemporaryDirectory(prefix='revisa é ') as d:
                os.makedirs(d+'/out/x')
                for f,t in(('confere_saltos',self.SALTOS),('confere_bracos',self.BRACOS),('estudio',self.CONF)):
                    with open(f'{d}/{f}.py','w') as g: g.write('import sys\n'+('raise ValueError("quebrou de proposito")' if f==quebra else f'print({t!r});sys.exit({int(f=="estudio")} if "confere" in sys.argv else 0)'))
                s=io.StringIO()
                with mock.patch.multiple(estudio,AQUI=d,ROOT=d,monta=lambda *a:'v.mp4',tempos=lambda _:(['jaula','aviso'],0,0),folhas=lambda *a:None,palavras=lambda _:[]),contextlib.redirect_stdout(s): ok=estudio.revisa('x')
                return ok,s.getvalue(),open(d+'/out/x/revisao.txt').read()
        ok,s,arq=corre(None);self.assertTrue(ok);self.assertIn('5 pontos para olhar',s);self.assertNotIn('NAO RODOU',s);self.assertIn('atravessa Donecker R',arq)
        ok,s,_=corre('confere_bracos');self.assertFalse(ok);self.assertIn('NAO RODOU: bracos',s);self.assertIn('quebrou de proposito',s)
class Som(unittest.TestCase):
    def test_efeitos_existem(self):
        """todo efeito pedido por uma cena existe em public/audio/sfx"""
        for s in PRONTOS:
            film.carrega(s);cs,sc,_=film.timeline(s);falta=[]
            for c,(a,d) in zip(cs,sc):
                f=film.SC[c];L=(f.som if isinstance(f,film.usa) and c not in getattr(film.DONO,'EV',{}) else getattr(film.MOD[c],'EV',{}).get(c,lambda d:[]))(d);falta+=[f'{c}: {e[0]}' for e in L if not os.path.exists(f'{RAIZ}/public/audio/sfx/{e[0]}.wav')]
            self.assertEqual(falta,[],s)
    def test_alinhamento(self):
        """align.py refaz o video3d.json versionado, igual, numa copia"""
        s='dark-souls-colar'
        with tempfile.TemporaryDirectory(prefix='alinha é ') as d:
            os.makedirs(d+'/scripts/3d');os.makedirs(f'{d}/productions');os.makedirs(f'{d}/public/productions/{s}/voice');[shutil.copy(f,d+'/scripts/3d') for f in glob.glob(A3+'/*.py')+[A3+'/r.c']];shutil.copytree(A3+'/cenas',d+'/scripts/3d/cenas');shutil.copytree(f'{RAIZ}/productions/{s}',f'{d}/productions/{s}');os.remove(f'{d}/productions/{s}/video3d.json');mp3=f'public/productions/{s}/voice/narracao.mp3';shutil.copy(f'{RAIZ}/{mp3}',f'{d}/{mp3}');os.symlink(RAIZ+'/public/fonts',d+'/public/fonts')
            r=subprocess.run([sys.executable,'scripts/3d/align.py',s,mp3],cwd=d,capture_output=True,text=True);self.assertEqual(r.returncode,0,r.stderr);le=lambda x:json.load(open(f'{x}/productions/{s}/video3d.json'));self.assertEqual(le(d),le(RAIZ));self.assertEqual([f for f in os.listdir(f'{d}/productions/{s}') if f.endswith('.tmp')],[])
if __name__=='__main__': unittest.main()
