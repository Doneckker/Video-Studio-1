"""Da cena (dados) ao pacote de render: constroi os modelos, resolve as ancoras e prepara luz e camera."""
import logging
from dataclasses import replace

import numpy as np

from .esquema import Modelo
from .modelos import cenario, donecker, objetos
from .modelos.quebra import fita_de_luz, quebra
from .modelos.malha import V, cor, gira
from .render import ponte

log = logging.getLogger("capas.montagem")

# tipo do modelo na cena -> quem constroi. `motor` entra so em quem le o modelo do video
MODELOS = {
    "donecker": (donecker.monta, True),
    "calcola": (objetos.calcola, False),
    "jaula": (objetos.jaula, False),
    "arvore_dourada": (objetos.arvore_dourada, True),
    "embrulho_aberto": (objetos.embrulho_aberto, True),
    "lajes": (cenario.lajes, False),
    "arco": (cenario.arco, False),
    "coluna": (cenario.coluna, False),
    "pedestal": (cenario.pedestal, False),
    "castelo": (cenario.castelo, True),
    "entulho": (cenario.entulho, False),
    "capim": (cenario.capim, False),
}
ESCALAS = {"esboco": (0.25, 48, 0.08), "previa": (0.5, 96, 0.04), "final": (1.5, 256, 0.02)}
FINAL = {"video": (1.0, 128, 0.03), "media": ESCALAS["final"], "alta": (2.0, 512, 0.012)}  # por `qualidade_3d` da cena
COM_TEXTURA = ("brilho", "calcola", "renda")  # os unicos que nao viram "liso" na qualidade dos videos


class ErroDeCena(ValueError):
    pass


def _ajusta(item, extra):
    """aplica os ajustes de um formato; `parametros` e `materiais` se somam, o resto troca"""
    if not extra:
        return item
    e = dict(extra)
    for k in ("parametros", "materiais"):
        if k in e:
            e[k] = {**getattr(item, k), **e[k]}
    novo = replace(item, **e)
    novo.confere(f"ajuste de {item.id}")
    return novo


class Palco:
    """a cena de um formato, com os modelos no lugar. `pontos` guarda as ancoras: 'donecker.rosto', 'roupa.laco'"""

    def __init__(self, cena, formato):
        self.cena, self.nome, self.formato = cena, formato, cena.formatos[formato]
        self.modelos, self.pontos = [], {}
        for m in cena.modelos:
            m = _ajusta(m, self.formato.modelos.get(m.id))
            if formato in m.formatos:
                self._poe(m)
        if self.formato.quebra:
            self._quebra(self.formato.quebra)
        self.luzes = [_ajusta(x, self.formato.luzes.get(x.id)) for x in cena.luzes]
        self.luzes = [x for x in self.luzes if formato in x.formatos]

    def lugar(self, v):
        if isinstance(v, str):
            v = [v, 0, 0, 0]
        if isinstance(v[0], str):
            if v[0] not in self.pontos:
                raise ErroDeCena(f"ancora {v[0]!r} nao existe; ha {sorted(self.pontos)}")
            return np.asarray(self.pontos[v[0]], float).reshape(-1, 3).mean(0) + V(*v[1:])
        return V(*v)

    def _poe(self, m):
        if m.tipo not in MODELOS:
            raise ErroDeCena(f"modelo {m.tipo!r} desconhecido; ha {sorted(MODELOS)}")
        faz, usa_motor = MODELOS[m.tipo]
        p = dict(m.parametros)
        if m.tipo == "donecker" and self.cena.qualidade_3d == "video":
            p["simples"] = True
        R = gira("y", m.giro) @ gira("z", m.inclina[1]) @ gira("x", m.inclina[0])
        if p.get("toca"):  # os pontos vem no mundo ou em ancoras; o boneco precisa deles no espaco proprio
            dele = lambda v: [round(float(x), 4) for x in (R.T @ (self.lugar(v) - V(*m.pos))) / m.escala]
            p["toca"] = [dict(t, ponto=dele(t["ponto"])) for t in p["toca"]]
        try:
            malha = faz(self.cena.motor, **p) if usa_motor else faz(**p)
        except TypeError as e:
            raise ErroDeCena(f"modelo {m.id}: {e}") from None
        malha = malha.move(m.pos, escala=m.escala, R=R)
        self.modelos.append((m, malha))
        for k, v in malha.pontos.items():
            self.pontos[f"{m.id}.{k}"] = v

    def _quebra(self, q):
        """o plano passa pela camera: na tela ele e uma linha reta, igual para o personagem e para o fundo"""
        olho = V(*self.formato.camera.olho)
        a, b = self.raio(*q.de), self.raio(*q.ate)
        normal = np.cross(b, a) * (1 if q.lado == "esquerda" else -1)
        novos = []
        for m, malha in self.modelos:
            if m.id not in q.blocos:
                novos.append((m, malha))
                continue
            inteira, cubos = quebra(malha, olho, normal, q.blocos[m.id], q.soltos if m.grupo == 0 else 0, q.voo, ve=self._no_quadro)
            novos.append((m, inteira))
            if cubos is not None:
                novos.append((replace(m, id=m.id + "_blocos", tipo="blocos", grupo=1 if m.grupo == 0 else None, parametros={}, materiais={}), cubos))
        if q.distancia:
            fita = fita_de_luz(olho + a * q.distancia, olho + b * q.distancia, olho, q.largura, cor(q.cor), q.forca)
            novos.append((Modelo("linha_de_luz", "linha_de_luz"), fita))
        self.modelos = novos

    def _no_quadro(self, P, folga=160):
        x, y, z = self.na_tela(P).T
        return (z > 0.5) & (np.abs(x - 540) < 540 + folga) & (np.abs(y - 960) < 960 + folga)

    def raio(self, x, y):
        """direcao do ponto (x, y) da tela, com 1 de profundidade: o contrario de na_tela"""
        c = self.camera()
        olho = np.array(c["olho"])
        f = np.array(c["alvo"]) - olho
        f /= np.linalg.norm(f)
        r = np.cross(f, [0, 1, 0])
        r /= np.linalg.norm(r)
        u = np.cross(r, f)
        g = np.radians(c["giro"])
        r, u = r * np.cos(g) + u * np.sin(g), u * np.cos(g) - r * np.sin(g)
        k = 960 / np.tan(np.radians(c["fov"]) / 2)
        return f + r * (x - 540 + c["desloca"][0] * 1920) / k + u * (960 + c["desloca"][1] * 1920 - y) / k

    def camera(self):
        c = self.formato.camera
        olho, alvo = V(*c.olho), self.lugar(c.alvo)
        f = (alvo - olho) / np.linalg.norm(alvo - olho)
        foco = float((self.lugar(c.foco) - olho) @ f) if c.foco is not None else float(np.linalg.norm(alvo - olho))
        return dict(olho=olho.tolist(), alvo=alvo.tolist(), fov=c.fov, giro=c.giro, foco=foco, abertura=c.abertura, desloca=list(c.desloca))

    def na_tela(self, p):
        """pontos do mundo -> (x, y) em 1080x1920 e a distancia"""
        c = self.camera()
        p = np.asarray(p, float).reshape(-1, 3)
        olho = np.array(c["olho"])
        f = np.array(c["alvo"]) - olho
        f /= np.linalg.norm(f)
        r = np.cross(f, [0, 1, 0])
        r /= np.linalg.norm(r)
        u = np.cross(r, f)
        a = np.radians(c["giro"])
        r, u = r * np.cos(a) + u * np.sin(a), u * np.cos(a) - r * np.sin(a)
        d = p - olho
        z = d @ f
        k = 960 / np.tan(np.radians(c["fov"]) / 2)
        return np.stack([540 + k * (d @ r) / z - c["desloca"][0] * 1920, 960 - k * (d @ u) / z + c["desloca"][1] * 1920, z], 1)

    def pacote(self, qualidade, semente=7):
        escala, amostras, ruido = FINAL[self.cena.qualidade_3d] if qualidade == "final" else ESCALAS[qualidade]
        malhas, materiais = [], {}
        for m, malha in self.modelos:
            nomes = [n if not m.materiais.get(n) else f"{n}@{m.id}" for n in malha.nomes]
            for n, base in zip(nomes, malha.nomes):
                if self.cena.qualidade_3d == "video" and base not in COM_TEXTURA:
                    materiais[n] = dict(tipo="liso", ajuste=m.materiais.get(base))
                    continue
                materiais[n] = dict(tipo=base if base != "renda" else "folha", ajuste=m.materiais.get(base) or ({"translucido": 0.45} if base == "renda" else None))
            malhas.append((dict(id=m.id, grupo=m.grupo, materiais=nomes, na_camera=m.na_camera, faz_sombra=m.faz_sombra), malha.vetores()))
        luzes = []
        for x in self.luzes:
            d = dict(id=x.id, tipo=x.tipo, pos=self.lugar(x.pos).tolist(), alvo=self.lugar(x.alvo).tolist(), cor=cor(x.cor).tolist(), forca=x.forca, tamanho=x.tamanho, borda=x.borda, so_em=x.so_em, na_nevoa=x.na_nevoa)
            if x.tipo in ("area", "foco"):
                d["abertura"] = x.abertura if x.tipo == "foco" else 180
            luzes.append(d)
        mundo = dict(baixo=cor(self.cena.mundo["baixo"]).tolist(), alto=cor(self.cena.mundo["alto"]).tolist(), forca=self.cena.mundo.get("forca", 1.0))
        nev = self.cena.nevoa and dict(self.cena.nevoa, cor=cor(self.cena.nevoa.get("cor", "#c8d4ff")).tolist())
        saida = dict(largura=int(1080 * escala), altura=int(1920 * escala), amostras=amostras, ruido=ruido, semente=semente)
        return dict(malhas=malhas, materiais=materiais, luzes=luzes, mundo=mundo, camera=self.camera(), saida=saida, nevoa=nev)

    def renderiza(self, qualidade, guarda=None):
        n = sum(len(m) for _, m in self.modelos)
        log.info("%s %s: %d modelos, %d triangulos", self.nome, qualidade, len(self.modelos), n)
        return ponte.renderiza(guarda=guarda, **self.pacote(qualidade))
