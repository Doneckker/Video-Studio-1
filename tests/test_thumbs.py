"""Render e direcao das thumbs (scripts/3d/thumbs). Nao usa internet; leva poucos segundos."""
import os, sys, unittest
import numpy as np
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts', '3d')
sys.path[:0] = [os.path.join(D, 'thumbs'), D]
import luz, cine, pecas, boneco, titulo
from don import M, box, lathe, srgb
from eng import render


def malha(f):
    m = M(); f(m); return pecas.static(m)


class Acabamento(unittest.TestCase):
    def test_acha_e_arredonda_caixas(self):
        q = malha(lambda m: (box(m, (0, 1, 0), (1, 2, .5), 'x', srgb('#808080')), lathe(m, [(0, 1), (1, 1)], 'x', srgb('#808080'))))
        i, p = luz.caixas(q[0]); self.assertEqual(list(i), [0])
        T, C, E = luz.arredonda(q); a, b = q[0].reshape(-1, 3), T.reshape(-1, 3)
        np.testing.assert_allclose(b.min(0), a.min(0), atol=1e-6); np.testing.assert_allclose(b.max(0), a.max(0), atol=1e-6)
        self.assertGreater(len(E), len(q[2]))

    def test_cinco_dedos_por_mao(self):
        from don import mao, MAOS
        for s in (-1, 1):
            T, pontas = mao(s, MAOS['aberta']); self.assertEqual(len(pontas), 5)
            P = np.array([p for p, _ in pontas]); d = np.linalg.norm(P[:, None] - P[None], axis=2) + np.eye(5) * 9
            self.assertGreater(d.min(), .10, 'dedos colados')

    def test_boneco_do_video_nao_muda(self):
        a = [x.copy() for x in pecas.posed({}, 'neutro', t=0)[:3]]
        cine.donecker_t({}, 'neutro', t=0)
        for x, y in zip(a, pecas.posed({}, 'neutro', t=0)[:3]): np.testing.assert_array_equal(x, y)

    def test_mao_do_close_tem_cinco_dedos_e_cinco_unhas(self):
        for s in (-1, 1):
            for pose in ('aberta', 'apontar', 'pinca', 'punho'):
                P = boneco.mao_(s, boneco.don.MAOS[pose]); self.assertEqual(sum(len(p[0]) == 128 and p[3] == 0 for p in P), 5, pose)
                self.assertEqual(len(boneco.juntas_mao(s, boneco.don.MAOS[pose])), 5)
            t = np.array([q[2] for q in boneco.juntas_mao(s, boneco.don.MAOS['aberta'])]); d = np.linalg.norm(t[:, None] - t[None], axis=2) + np.eye(5) * 9
            self.assertGreater(d.min(), .10, 'dedos colados')

    def test_barba_curta_e_visivel(self):
        self.assertEqual(int(boneco.barba_antiga().sum()), 160, 'sai a faixa da barba do video inteira, e so ela')
        T, C, _, _ = boneco.barba_(); alto = np.ptp(T[..., 1]); self.assertGreater(len(T), 4000); self.assertLess(C.max(), .06, 'a barba precisa ser preta')
        P, W = cine.donecker_t({}, 'neutro', t=0); a = cine.rosto_de(W); q = cine.plano(a, 'close', 0, dist=11, fov=30)
        R = luz.render_luz([P], 150, 150, q['eye'], q['at'], q['fov'], cine.esquema('brasa', a)['luzes'], None, ((.05,) * 3, (.05,) * 3), spp=6, rebate=0)
        self.assertGreater(cine.corpo(R, W, ())['barba'], .8); self.assertGreater(alto, .5)


class Frase(unittest.TestCase):
    def test_fontes_do_projeto(self):
        for tema in titulo.TEMAS: self.assertTrue(titulo.confere_fontes(['ÇÃÊÉÍÓÚ 6'], tema))
        with self.assertRaises(SystemExit): titulo.confere_fontes(['\u4e2d'], 'medieval')

    def test_frase_generica_e_recusada(self):
        for f in (('INÚTIL?',), ('FAKE?',), ('VOCÊ NÃO VAI', 'ACREDITAR!')): self.assertTrue(titulo.confere_frase(f, ('Dark Souls',)), f)

    def test_frases_dos_videos(self):
        import re
        for v in ('colar', 'pote', 'mente', 'gta6', 'porco', 'chute', 'porta', 'elevador', 'gundyr'):
            s = open(os.path.join(D, 'thumbs', v + '.py'), encoding='utf8').read(); assunto = eval(re.search(r'^ASSUNTO=(.+)$', s, re.M)[1]); tit = eval(re.search(r'^TITULO=(.+)$', s, re.M)[1])
            F = [eval(x) for x in re.findall(r"(?:L=|\(L:=)(\('[^)]*\))", s)]; self.assertTrue(F, v)
            for f in F: self.assertEqual(titulo.confere_frase(f, assunto, tit), [], f)

    def test_titulo_cabe_na_area_livre(self):
        cine.tela_(1, 1 / 3)
        im = cine.Image.new('RGB', (pecas.W, pecas.H), '#604838')
        for r in ('shorts', 'tiktok'):
            for f in (('O SEGREDO DO', 'COLAR INÚTIL', 'DE DARK SOULS'), ('GTA 6 GANHOU', 'E DIVIDIU', 'OS JOGADORES'), ('UMA LINHA', 'E OUTRA MAIOR', None)):
                _, c = titulo.titulo(im, *f, r); self.assertEqual(cine.confere('t', r, c), [])
            _, c = titulo.titulo(im, 'ESSA TOUCA ATACA', 'SEM BOTÃO', 'EM ELDEN RING', r); self.assertGreater(c['forte'][1] - c['topo'][3] + 22, 12, 'o til encosta na linha de cima e parece cedilha')   # 22: bordas das duas linhas


class Render(unittest.TestCase):
    def test_camadas_e_sombra(self):
        chao = luz.peca(malha(lambda m: box(m, (0, -.1, 0), (20, .2, 20), 'x', srgb('#909090'))), 0)
        cubo = luz.peca(malha(lambda m: box(m, (0, 1, 0), (2, 2, 2), 'x', srgb('#c02020'))), grupo=0)
        R = luz.render_luz([chao, cubo], 96, 96, (0, 6, 12), (0, 1, 0), 40, [(-6, 8, 0, 3, 3, 3, 9, .3)], spp=16)
        x, y, _ = luz.na_tela(R['cam'], (0, 1, 1)); self.assertGreater(R['mask'][int(y), int(x), 0], .9)
        lado = lambda p: R['cor'][tuple(int(v) for v in luz.na_tela(R['cam'], p)[1::-1])].mean()
        self.assertGreater(lado((-3, 0, 0)), 2 * lado((2.2, 0, 0))); self.assertTrue(np.isfinite(R['cor']).all())


class Areas(unittest.TestCase):
    def test_area_livre_dentro_do_corte(self):
        for r, (a, b) in cine.LIVRE.items(): c, d = cine.CORTE[r]; self.assertTrue(c < a < b < d)

    def test_aviso_de_texto_fora(self):
        self.assertTrue(cine.confere('t', 'shorts', {'nome': (100, 100, 900, 180)})); self.assertFalse(cine.confere('t', 'shorts', {'nome': (100, 200, 900, 280)}))


if __name__ == '__main__': unittest.main()
