"""Render e direcao das thumbs (scripts/3d/thumbs). Nao usa internet; leva poucos segundos."""
import os, sys, unittest
import numpy as np
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts', '3d')
sys.path[:0] = [os.path.join(D, 'thumbs'), D]
import luz, cine, pecas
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
