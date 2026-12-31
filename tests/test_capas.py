"""Engine das capas (scripts/3d/capas). Sem internet. O teste de render so roda onde ha o Blender portatil."""
import copy
import json
import os
import sys
import tempfile
import unittest

import numpy as np

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(RAIZ, "scripts", "3d"))
from capas import capa, direcao, esquema, letras, montagem, revelar, validar
from capas.modelos.malha import V, cor, esfera, junta
from capas.render import ponte

PILOTO = os.path.join(RAIZ, "scripts", "3d", "capas", "producoes", "elden-ring-roupa")


def le(nome):
    with open(os.path.join(PILOTO, nome), encoding="utf-8") as f:
        return json.load(f)


def simples():
    luz = dict(id="chave", tipo="area", pos=[4, 8, 8], alvo="roupa.meio", cor="#ffffff", forca=900, tamanho=[2, 2])
    camera = dict(olho=[0, 3, 14], alvo="roupa.meio", fov=40)
    return dict(versao=1, producao="teste", titulo="t", motor="Video-Studio-roupa", conceito="x", mundo=dict(baixo="#101018", alto="#303048"), luzes=[luz],
                modelos=[dict(id="roupa", tipo="calcola", grupo=1, pos=[0, 3.8, 0]), dict(id="chao", tipo="lajes")], formatos=dict(youtube=dict(camera=camera)))


class Esquema(unittest.TestCase):
    def test_piloto_e_valido(self):
        c = esquema.le(os.path.join(PILOTO, "cena.json"))
        self.assertEqual(set(c.formatos), {"youtube", "tiktok"})

    def test_erro_diz_o_campo(self):
        for muda, trecho in ((lambda d: d["modelos"][0].update(escalla=2), "modelos[0]"), (lambda d: d["luzes"][0].update(cor="azul"), "luzes[0].cor"),
                             (lambda d: d["formatos"]["youtube"]["camera"].update(fov=200), "youtube.camera.fov"), (lambda d: d["modelos"].append(d["modelos"][0]), "id repetido")):
            d = simples()
            muda(d)
            with self.assertRaises(esquema.CenaInvalida) as e:
                esquema.de_dicionario(d)
            self.assertIn(trecho, str(e.exception))

    def test_ancora_e_modelo_desconhecidos(self):
        d = simples()
        d["formatos"]["youtube"]["camera"]["alvo"] = "roupa.bolso"
        with self.assertRaises(montagem.ErroDeCena):
            montagem.Palco(esquema.de_dicionario(d), "youtube").camera()
        d["modelos"][0]["tipo"] = "dragao"
        with self.assertRaises(montagem.ErroDeCena):
            montagem.Palco(esquema.de_dicionario(d), "youtube")


class Qualidade(unittest.TestCase):
    def test_a_dos_videos_e_o_padrao_e_o_arquivo_sai_no_tamanho_cheio(self):
        tamanho = {}
        for q in ("video", "media", "alta"):
            d = simples() if q == "video" else dict(simples(), qualidade_3d=q)
            s = montagem.Palco(esquema.de_dicionario(d), "youtube").pacote("final")["saida"]
            tamanho[q] = (s["largura"], s["altura"])
        self.assertEqual(tamanho, dict(video=(1080, 1920), media=(1620, 2880), alta=(2160, 3840)))
        c = dict(cor=np.ones((2880, 1620, 3), np.float32), mascara=np.ones((2880, 1620, 3), np.float32), fundura=np.ones((2880, 1620), np.float32), dispositivo="x")
        self.assertEqual([capa.amplia(c)[k].shape[:2] for k in ("cor", "mascara", "fundura")], [(3840, 2160)] * 3)
        with self.assertRaises(esquema.CenaInvalida):
            esquema.de_dicionario(dict(simples(), qualidade_3d="baixa"))


class MesmaImagem(unittest.TestCase):
    def test_aceita_granulado_e_reprova_mudanca(self):
        r = np.random.default_rng(1)
        a = np.full((960, 540, 3), 120, np.uint8)
        self.assertTrue(capa.mesma_imagem(a, (a + r.integers(-2, 3, a.shape)).astype(np.uint8)))
        b = a.copy()
        b[400:430, 200:230] = 200
        self.assertFalse(capa.mesma_imagem(a, b))
        self.assertFalse(capa.mesma_imagem(a, a[:-8]))


class Quebra(unittest.TestCase):
    def cena(self, **k):
        d = simples()
        d["modelos"][0]["grupo"] = 0
        d["formatos"]["youtube"]["quebra"] = dict(dict(de=[540, 1920], ate=[540, 0], blocos=dict(roupa=0.3), distancia=8, soltos=0), **k)
        return esquema.de_dicionario(d)

    def test_cada_lado_da_linha_fica_no_seu_lugar(self):
        for lado, sinal in (("esquerda", 1), ("direita", -1)):
            p = montagem.Palco(self.cena(lado=lado), "youtube")
            m = {x.id: malha for x, malha in p.modelos}
            inteira, cubos = [p.na_tela(m[k].tri.mean(1))[:, 0] for k in ("roupa", "roupa_blocos")]
            self.assertGreater((sinal * (inteira - 540)).min(), -1)
            self.assertLess((sinal * (cubos - 540)).max(), 45)  # o cubo da beira passa um pouco da linha
            self.assertEqual(next(x.grupo for x, _ in p.modelos if x.id == "roupa_blocos"), 1)
            self.assertIn("linha_de_luz", m)

    def test_raio_e_o_contrario_de_na_tela(self):
        p = montagem.Palco(self.cena(), "youtube")
        x, y, z = p.na_tela(np.array(p.camera()["olho"]) + p.raio(200, 1500) * 7)[0]
        self.assertAlmostEqual(x, 200, places=4)
        self.assertAlmostEqual(y, 1500, places=4)
        self.assertAlmostEqual(z, 7, places=6)

    def test_modelo_que_nao_existe_e_erro(self):
        with self.assertRaises(esquema.CenaInvalida):
            self.cena(blocos=dict(bota=0.3))


class Direcao(unittest.TestCase):
    def test_piloto_monta_a_melhor_proposta(self):
        r = direcao.dirige(PILOTO, os.path.join(RAIZ, "scripts", "3d", "capas", "historico.json"), esquema.le(os.path.join(PILOTO, "cena.json")))
        self.assertGreaterEqual(len(r), direcao.MINIMO_DE_PROPOSTAS)

    def test_repetir_a_ultima_capa_custa_nota(self):
        c = le("conceitos.json")[0]
        igual = {k: c[k] for k in direcao.REPETE}
        self.assertLess(direcao.nota(c, [igual]), direcao.nota(c))

    def test_incompleto_e_erro(self):
        C = le("conceitos.json")
        with self.assertRaises(direcao.DirecaoIncompleta):
            direcao.compara(C[:2])
        C[0].pop("paleta")
        with self.assertRaises(direcao.DirecaoIncompleta):
            direcao.compara(C)


class Letras(unittest.TestCase):
    def texto(self, **k):
        return esquema.Texto(**{**dict(texto="BANIDO", fonte="cinzel", x=540, y=400), **k})

    def test_todas_as_fontes_tem_portugues_e_licenca(self):
        for nome, c in letras.catalogo().items():
            with self.subTest(nome):
                letras.confere_glifos(nome, letras.PORTUGUES)
                self.assertTrue(os.path.exists(os.path.join(letras.FONTES, c["licenca"])))

    def test_glifo_que_falta_e_erro(self):
        with self.assertRaises(letras.ErroDeTexto):
            letras.confere_glifos("anton", "BAN漢")

    def test_quebra_nao_deixa_palavra_solta_no_fim(self):
        linhas, _ = letras.quebra(self.texto(texto="A PORTA DO CASTELO SUMIU", linhas=2, largura=600))
        self.assertNotIn(linhas[0].split()[-1], letras.SOLTAS)

    def test_cabe_na_largura_e_no_lugar(self):
        im = np.full((960, 540, 3), 0.2, np.float32)
        _, r = letras.escreve(im, self.texto(largura=600, peso=900))
        x0, y0, x1, y1 = r["caixa"]
        self.assertLessEqual(x1 - x0, 606)
        self.assertAlmostEqual((x0 + x1) / 2, 540, delta=12)
        self.assertAlmostEqual((y0 + y1) / 2, 400, delta=12)

    def test_passa_atras_do_personagem(self):
        im, m = np.full((960, 540, 3), 0.2, np.float32), np.zeros((960, 540, 3), np.float32)
        m[:, :270, 0] = 1
        _, r = letras.escreve(im, self.texto(atras_de=[0]), m)
        self.assertLess(r["visivel"], 0.65)
        self.assertEqual(r["tinta"][:, :268].max(), 0)


class Validacao(unittest.TestCase):
    def cartaz(self, fundo, **k):
        im = np.full((960, 540, 3), fundo, np.float32)
        return letras.escreve(im, esquema.Texto(**{**dict(texto="BANIDO", fonte="anton", x=540, y=500, largura=800, cor="#ffffff"), **k}))

    def falhas(self, im, r):
        return [a.regra for a in validar.textos(im, [r], esquema.FORMATOS["youtube"]["seguro"]) if not a.ok]

    def test_texto_bom_passa_e_ruim_bloqueia(self):
        self.assertEqual(self.falhas(*self.cartaz(0.1)), [])
        self.assertTrue(any("contraste" in x for x in self.falhas(*self.cartaz(0.9))))
        self.assertTrue(any("area segura" in x for x in self.falhas(*self.cartaz(0.1, y=150))))
        self.assertTrue(any("tamanho" in x for x in self.falhas(*self.cartaz(0.1, altura=40))))

    def test_objeto_pequeno_ou_camuflado_bloqueia(self):
        im, m = np.full((960, 540, 3), 0.3, np.float32), np.zeros((960, 540, 3), np.float32)
        m[400:700, 100:400, 1] = 1
        self.assertTrue(any("salta" in a.regra and not a.ok for a in validar.assunto(im, m, [], "youtube")))
        im[400:700, 100:400] = (0.95, 0.9, 0.9)
        self.assertTrue(validar.aprovada(validar.assunto(im, m, [], "youtube")))
        m[:, :, 1] = 0
        m[400:430, 100:130, 1] = 1
        self.assertFalse(validar.aprovada(validar.assunto(im, m, [], "youtube")))

    def test_luz_estourada_e_granulado_bloqueiam(self):
        cam = dict(fundura=np.linspace(5, 40, 960 * 540).reshape(960, 540))
        im = np.full((960, 540, 3), 0.4, np.float32)
        self.assertTrue(validar.aprovada(validar.imagem(im, cam)))
        q = im.copy()
        q[:200] = 1
        self.assertFalse(validar.aprovada(validar.imagem(q, cam)))
        q = np.clip(im + np.random.default_rng(1).normal(0, 0.12, im.shape), 0, 1).astype(np.float32)
        self.assertFalse(validar.aprovada(validar.imagem(q, cam)))

    def test_avaliacao_de_outra_imagem_nao_vale(self):
        with tempfile.TemporaryDirectory() as d:
            png, av = os.path.join(d, "a.png"), os.path.join(d, "a.json")
            with open(png, "wb") as f:
                f.write(b"x")
            ficha = dict(sha256=validar.sha(png), notas={c: 8 for c in validar.CRITERIOS}, inspecao={c: "ok" for c in validar.INSPECAO})
            for f2, esperado in ((ficha, True), (dict(ficha, sha256="0"), False), (dict(ficha, inspecao=dict(ficha["inspecao"], maos="dedo colado")), False)):
                with open(av, "w") as f:
                    json.dump(dict(youtube=f2), f)
                self.assertEqual(validar.aprovada(validar.olhar(av, "youtube", png)), esperado)


class Modelos(unittest.TestCase):
    def test_face_virada_e_corrigida(self):
        m = esfera((0, 0, 0), 1, "pele", cor("#ffffff"), 8)
        t = junta([m]).vetores()
        self.assertTrue(all(np.isfinite(v).all() for v in t.values() if np.asarray(v).dtype.kind == "f"))

    def test_piloto_mao_e_roupa(self):
        c = esquema.le(os.path.join(PILOTO, "cena.json"))
        if not os.path.isdir(os.path.join(RAIZ, "..", c.motor)):
            self.skipTest("a pasta do video nao esta nesta maquina")
        for f in c.formatos:
            p = montagem.Palco(c, f)
            corpo = np.zeros((960, 540, 3), np.float32)
            corpo[..., 0] = 1
            ruins = [a.regra for a in validar.personagem(p, corpo, []) if not a.ok]
            self.assertEqual(ruins, [])

    def test_mao_no_ar_e_chapeu_na_grade_bloqueiam(self):
        for z, spine, head, regra in ((0.95, 5, 1, "fechada na barra"), (1.35, 7, 4, "dentro da jaula")):
            c = esquema.le(os.path.join(PILOTO, "cena.json"))
            if not os.path.isdir(os.path.join(RAIZ, "..", c.motor)):
                self.skipTest("a pasta do video nao esta nesta maquina")
            c.formatos["youtube"].modelos["donecker"] = dict(pos=[-1.25, 0, z], parametros=dict(pose=dict(spine=[spine, 0, 1], head=[head, -2, 5])))
            A = validar.personagem(montagem.Palco(c, "youtube"), np.ones((960, 540, 3), np.float32), [])
            self.assertTrue(any(regra in a.regra and not a.ok for a in A), regra)

    def test_roupa_embaixo_do_rosto_bloqueia(self):
        c = esquema.le(os.path.join(PILOTO, "cena.json"))
        if not os.path.isdir(os.path.join(RAIZ, "..", c.motor)):
            self.skipTest("a pasta do video nao esta nesta maquina")
        c = copy.deepcopy(c)
        c.formatos["youtube"].modelos["roupa"]["pos"] = [-1.0, 3.6, 6.0]
        p = montagem.Palco(c, "youtube")
        self.assertTrue(any("vestida" in a.regra and not a.ok for a in validar.personagem(p, np.ones((960, 540, 3), np.float32), [])))


@unittest.skipUnless(os.path.exists(ponte.BLENDER), "sem Blender")
class Render(unittest.TestCase):
    def test_render_de_verdade(self):
        p = montagem.Palco(esquema.de_dicionario(simples()), "youtube")
        c = p.renderiza("esboco")
        self.assertEqual(c["cor"].shape[:2], (480, 270))
        self.assertGreater(c["mascara"][..., 1].mean(), 0.05)
        im = revelar.revela(c, esquema.Revelacao())
        x, y, _ = p.na_tela(V(0, 2.6, 1.8))[0]
        self.assertGreater(c["mascara"][int(y / 4), int(x / 4), 1], 0.5, "a camera do Python e a do Blender discordam")
        self.assertGreater(im.std(), 0.05)

    def test_blender_que_falha_vira_erro(self):
        pacote = montagem.Palco(esquema.de_dicionario(simples()), "youtube").pacote("esboco")
        pacote["camera"] = {}
        with self.assertRaises(ponte.ErroDeRender):
            ponte.renderiza(**pacote)


if __name__ == "__main__":
    unittest.main()
