"""qual motor 3D desenha: a placa e o principal, o processador e a reserva"""
import os,subprocess,sys,unittest
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def roda(codigo,motor=''):
    amb=dict(os.environ);amb.pop('MOTOR3D',None)
    if motor: amb['MOTOR3D']=motor
    return subprocess.run([sys.executable,'-c',f"import sys;sys.path.insert(0,{R+'/scripts/3d'!r})\n"+codigo],env=amb,capture_output=True,text=True,timeout=120)
CENA="import numpy as np\nT=np.array([[[-1,0,0],[1,0,0],[0,2,0]]],float);im=eng.render(T,np.ones((1,3)),np.zeros(1),32,32,(0,1,6),(0,1,0),40)\nassert np.asarray(im).shape==(32,32,3)\n"
class Motor(unittest.TestCase):
    def test_cpu_forcado(self):
        p=roda("import eng;assert not eng.GPU\n"+CENA,'cpu');self.assertEqual(p.returncode,0,p.stderr)
    def test_padrao_e_a_placa_quando_ela_existe(self):
        p=roda("import eng,gpu;assert eng.GPU==(not gpu.falta())\n"+CENA);self.assertEqual(p.returncode,0,p.stderr)
    def test_sem_placa_usa_o_processador_e_avisa(self):
        p=roda("import gpu;gpu.falta=lambda:'teste'\nimport eng;assert not eng.GPU\n"+CENA);self.assertEqual(p.returncode,0,p.stderr);self.assertIn('processador',p.stderr)
    def test_placa_que_falha_no_meio_nao_para_o_video(self):
        p=roda("import gpu\ngpu.falta=lambda:''\ndef cai(*a): raise RuntimeError('queda de teste')\ngpu.render=cai\nimport eng;assert eng.GPU\n"+CENA+"assert not eng.GPU\n");self.assertEqual(p.returncode,0,p.stderr);self.assertIn('queda de teste',p.stderr)
if __name__=='__main__': unittest.main()
