"""Andamento do video (scripts/3d/andamento.py) e medidor de consumo (scripts/consumo.py). Sem internet, render nem registro real de conversa."""
import contextlib
import glob
import io
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path[:0] = [os.path.join(RAIZ, "scripts", "3d"), os.path.join(RAIZ, "scripts")]
import andamento
import consumo

CENAS = '''"""Teste"""
from pecas import *
ALT=3
def _mao(x): return x+ALT
def s_um(u,D,t):
    return _mao(u)
def s_dois(u,D,t): return u*2
def titulos(a,name,u,D,t): return a
SC={'um':s_um,'dois':s_dois}
EMO={'um':'serio','dois':'medo'}
EV={'um':lambda D:[('a.mp3',1,.5)]}
'''
MAO = "# Progresso: teste\n\n## Decisões e pedidos do dono neste vídeo\n\n- \"a 2 está escura\"\n"


class Andamento(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory(prefix="andamento é ")
        self.addCleanup(t.cleanup)
        self.d = t.name
        for p in ("productions/teste", "scripts/3d/cenas", "docs"):
            os.makedirs(f"{self.d}/{p}")
        self.escreve("productions/teste/roteiro.md", "<!-- 3D: x -->\n[cena3d: um]\n<!-- cena3d: nao-conta -->\n[cena3d: dois]\n")
        self.escreve("productions/teste/PROGRESSO.md", MAO)
        self.escreve("scripts/3d/cenas/teste.py", CENAS)
        self.escreve("scripts/3d/pecas.py", "def caixa(): pass\n")
        p = mock.patch.multiple(andamento, ROOT=self.d, AQUI=self.d + "/scripts/3d")
        p.start()
        self.addCleanup(p.stop)

    def escreve(self, f, t):
        with open(f"{self.d}/{f}", "w", encoding="utf-8") as h:
            h.write(t)

    def muda(self, a, b):
        self.assertIn(a, CENAS)
        self.escreve("scripts/3d/cenas/teste.py", CENAS.replace(a, b))

    def dados(self):
        return andamento.separa(andamento.le(andamento.progresso("teste")))

    def test_so_a_cena_mexida_muda(self):
        a = andamento.impressao("teste")
        self.assertEqual(list(a["cenas"]), ["um", "dois"])
        for de, para, mudou in (("u*2", "u*3", {"dois"}), ("ALT=3", "ALT=4", {"um"}), ("'serio'", "'feliz'", {"um"}), ("1,.5)", "2,.5)", {"um"}), ("return a\n", "return a+1\n", set())):
            self.muda(de, para)
            b = andamento.impressao("teste")
            self.assertEqual({c for c in a["cenas"] if a["cenas"][c] != b["cenas"][c]}, mudou, de)
            self.assertEqual(a["geral"] != b["geral"], not mudou, de)

    def test_revisa_sim_e_mudanca_depois(self):
        andamento.anota("teste", "`revisa`", pontos={"um": 2, "dois": 0, "": 0})
        mao, d = self.dados()
        self.assertEqual(mao, MAO.rstrip())
        self.assertEqual(d["pontos"], {"um": 2})
        self.assertIn("revisadas, esperando o sim: todas", andamento.frases(d, andamento.impressao("teste")))
        self.assertIn("aprovadas: 2 dois", andamento.aprovadas("teste", ["2"]))
        self.assertIn("aprovadas: todas", andamento.aprovadas("teste", ["todas"]))
        self.muda("u*2", "u*3")
        mao, d = self.dados()
        self.assertEqual(mao, MAO.rstrip())
        self.assertIn("mudaram depois do sim: mostrar de novo: 2 dois", andamento.frases(d, andamento.impressao("teste")))
        self.assertIn("cena desconhecida", andamento.aprovadas("teste", ["9"]))

    def test_revisa_de_uma_cena_nao_vale_para_as_outras(self):
        andamento.anota("teste", "`revisa`", pontos={"um": 1, "dois": 1})
        self.muda("u*2", "u*3")
        self.escreve("scripts/3d/pecas.py", "def caixa(): return 1\n")
        andamento.anota("teste", "`revisa` de dois", so=["dois"], pontos={"dois": 0, "": 0})
        _, d = self.dados()
        I = andamento.impressao("teste")
        self.assertEqual(d["pontos"], {"um": 1})
        self.assertEqual(andamento.situacao(d, I), {"revisadas, esperando o sim": ["um", "dois"]})
        self.assertNotEqual(d["pecas"], I["pecas"], "a peca mudou e a cena 'um' nao foi olhada de novo: o aviso continua")

    def test_revisa_anota_sozinho_e_so_se_tudo_rodou(self):
        import estudio

        def roda(quebra):
            for f in ("confere_saltos", "confere_bracos", "estudio"):
                self.escreve(f"scripts/3d/{f}.py", "raise ValueError('de proposito')" if f == quebra else "print('')")
            with mock.patch.multiple(estudio, AQUI=andamento.AQUI, ROOT=self.d, monta=lambda *a: "v.mp4", tempos=lambda _: (["um", "dois"], 0, 0), folhas=lambda *a: None, palavras=lambda _: ["dois: 'e',1 nao existe"]), contextlib.redirect_stdout(io.StringIO()):
                return estudio.revisa("teste")

        os.makedirs(self.d + "/out/teste")
        self.assertFalse(roda("confere_bracos"))
        self.assertEqual(self.dados()[1], {}, "conferencia que quebrou nao conta como revisao")
        self.assertTrue(roda(""))
        mao, d = self.dados()
        self.assertEqual((mao, d["pontos"]), (MAO.rstrip(), {"dois": 1}))
        self.assertEqual(list(andamento.situacao(d, andamento.impressao("teste"))), ["revisadas, esperando o sim"])

    def test_bloco_estragado_ou_sem_progresso(self):
        self.escreve("productions/teste/PROGRESSO.md", MAO + "\n" + andamento.MARCA + "\n<!-- dados {\"cenas\":<<<<<<< -->\n")
        self.assertEqual(self.dados(), (MAO.rstrip(), {}))
        os.remove(andamento.progresso("teste"))
        self.assertFalse(andamento.anota("teste", "`revisa`", pontos={}))
        self.assertFalse(os.path.exists(andamento.progresso("teste")))

    def test_outro_computador(self):
        with mock.patch.object(andamento, "computador", lambda: "aaaa"):
            andamento.anota("teste", "`revisa`", pontos={})
        _, d = self.dados()
        falso = lambda *a: {"branch": "claude/x", "cat-file": ""}.get(a[0], "")
        with mock.patch.object(andamento, "computador", lambda: "bbbb"), mock.patch.object(andamento, "git", falso):
            I = andamento.impressao("teste")
            self.assertTrue(any("o codigo das cenas confere" in x for x in andamento.avisos("teste", d, I)[0]))
            self.muda("u*2", "u*3")
            self.assertTrue(any(x.startswith("PARAR") for x in andamento.avisos("teste", d, andamento.impressao("teste"))[0]))
            with mock.patch.object(andamento, "git", lambda *a: None if a[0] == "cat-file" else falso(*a)):
                self.assertTrue(any("ainda nao chegou aqui" in x for x in andamento.avisos("teste", d, I)[0]))

    def test_nome_do_computador_nao_vai_para_o_arquivo(self):
        with mock.patch("platform.node", lambda: "PC-DO-FULANO"):
            andamento.anota("teste", "`revisa`", pontos={})
        self.assertNotIn("FULANO", andamento.le(andamento.progresso("teste")).upper())

    def test_modelo_vira_progresso(self):
        self.escreve("docs/PROGRESSO-modelo.md", andamento_modelo())
        self.assertFalse(andamento.cria("teste"), "nao escreve por cima do que existe")
        os.remove(andamento.progresso("teste"))
        self.assertTrue(andamento.cria("teste"))
        t = andamento.le(andamento.progresso("teste"))
        self.assertIn("# Progresso: teste", t)
        self.assertNotIn("<nome da pasta>", t)


class CenasDoProjeto(unittest.TestCase):
    def test_toda_cena_guardada_e_reconhecida(self):
        for f in glob.glob(RAIZ + "/scripts/3d/cenas/[a-z]*.py"):
            I = andamento.impressao(os.path.basename(f)[:-3].replace("_", "-"))
            self.assertTrue(I["cenas"] and all(I["cenas"].values()), f)

    def test_estudio_e_andamento_concordam(self):
        t = andamento.le(RAIZ + "/scripts/3d/estudio.py")
        self.assertIn("andamento.FERRAMENTAS", t)
        self.assertEqual(t.count("andamento.anota("), 2, "revisa e final anotam")


def andamento_modelo():
    with open(RAIZ + "/docs/PROGRESSO-modelo.md", encoding="utf-8") as f:
        return f.read()


class Consumo(unittest.TestCase):
    SEGREDO = "texto privado da conversa"

    def passo(self, k, h, usos, i=0, w=0, r=0, o=10):
        c = [{"type": "text", "text": self.SEGREDO}, *({"type": "tool_use", "id": f"{k}-{j}", "name": n, "input": q} for j, (n, q) in enumerate(usos))]
        return [{"type": "assistant", "timestamp": f"2027-01-01T0{h}:00:00Z", "message": {"id": k, "model": "m", "content": [b], "usage": dict(input_tokens=i, cache_creation_input_tokens=w, cache_read_input_tokens=r, output_tokens=o)}} for b in c]

    def test_conta_sem_repetir_e_sem_texto(self):
        im = {"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": "b-1", "content": [{"type": "image", "source": {"data": "x"}}]}]}}
        cmd = lambda c: ("PowerShell", {"command": c})
        L = [*self.passo("a", 1, [cmd("python3 scripts/3d/estudio.py revisa meu-video")], 1, 90000, 0),
             *self.passo("b", 2, [cmd("film.py meu-video stills"), ("Read", {"file_path": "C:\\x\\meu-video\\f.png"})], 1, 1000, 90000), im, im,
             *self.passo("c", 3, [("Write", {"file_path": "/t/fim.sh", "content": "python3 scripts/3d/estudio.py final meu-video"}), cmd("bash /t/fim.sh")], 1, 1000, 91000),
             *self.passo("d", 5, [cmd("git status meu-video")], 1, 93000, 0)]
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(d + "/projects/p")
            with open(d + "/projects/p/s.jsonl", "w") as f:
                f.write("\n".join(map(json.dumps, L)))
            with open(d + "/projects/p/outra.jsonl", "w") as f:
                f.write("\n".join(json.dumps(x) for x in self.passo("z", 1, [cmd("echo outro assunto")], 9, 9, 9)))
            s = io.StringIO()
            with mock.patch.object(consumo, "registros", lambda: glob.glob(d + "/projects/p/*.jsonl")), mock.patch.object(consumo, "BASE", d + "/base.json"), contextlib.redirect_stdout(s):
                F, T, n = consumo.mede("meu-video")
                consumo.main(["meu-video", "--guarda"])
            with open(d + "/base.json") as f:
                base = f.read()
        self.assertEqual((n, F["passos"], T["passos"]), (1, 3, 4))
        self.assertEqual((T["entrada"], T["saida"], T["cache_escrito"], T["cache_lido"]), (4, 40, 185000, 181000))
        self.assertEqual((T["imagens"], T["ferramentas"], T["avulsos"], T["cache_perdido"]), (1, 6, 2, 93000))
        self.assertEqual(json.loads(base)["meu-video"]["ate_o_final"]["passos"], 3)
        self.assertNotIn(self.SEGREDO, s.getvalue() + base)


if __name__ == "__main__":
    unittest.main()
