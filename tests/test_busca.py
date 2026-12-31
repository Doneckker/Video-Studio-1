"""Busca do 3D (scripts/3d/busca.py) e a divisao da documentacao por assunto. Sem internet nem render."""
import glob
import os
import re
import sys
import unittest

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(RAIZ, "scripts", "3d"))
import busca


class Busca(unittest.TestCase):
    def test_acha_cena_funcao_e_licao(self):
        g = busca.procura(["moto"])
        self.assertTrue(any(x.startswith("fromsoftware-porco/moto ") for x in g["cenas prontas"]))
        self.assertTrue(any("moderno.py" in x and " moto(" in x for x in g["funcoes"]))
        self.assertFalse(any("MOTOR" in x for x in g["funcoes"]))
        self.assertTrue(any("Acidente sem batida" in x for x in g["pecas e licoes"]))

    def test_acento_e_comeco_de_palavra(self):
        self.assertEqual(busca.procura(["calendário"]), busca.procura(["calendario"]))
        self.assertGreater(len(busca.procura(["acend*"])["funcoes"]), len(busca.procura(["acend"])["funcoes"]))

    def test_codigo_de_uma_funcao(self):
        self.assertIn("def caixa_jogo(", busca.codigo("caixa_jogo"))
        self.assertIn("mais de um arquivo", busca.codigo("capacete"))
        self.assertIn("def capacete(", busca.codigo("moderno:capacete"))

    def test_secao(self):
        self.assertIn("Som que ensina", busca.secao("Som"))
        self.assertEqual(busca.secao("Som").count("# guia/"), 1)

    def test_claude_md_curto(self):
        with open(os.path.join(RAIZ, "CLAUDE.md"), encoding="utf-8") as f:
            self.assertLess(len(f.read()), 9000, "regra de um assunto so vai para o guia dele, nao para o CLAUDE.md")

    def test_links_dos_guias_existem(self):
        for f in [os.path.join(RAIZ, "MAPA.md"), os.path.join(RAIZ, "CLAUDE.md"), *busca.guias()]:
            with open(f, encoding="utf-8") as h:
                t = h.read()
            for l in re.findall(r"\]\((?!http)([^)#\s]+\.(?:md|png))\)", t):
                self.assertTrue(os.path.exists(os.path.join(os.path.dirname(f), l)), f"{f}: {l}")


if __name__ == "__main__":
    unittest.main()
