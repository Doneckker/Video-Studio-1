"""A malha da engine de capas: triangulos com normal, cor, material pelo NOME e ponto de textura.

Aqui ficam tambem as formas basicas e as contas de superficie usadas por mais de um modelo.
"""
import hashlib
import json
import math
import os
from dataclasses import dataclass, field

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
GUARDA = os.path.join(AQUI, "congelados")
V = lambda *a: np.array(a, float)


def cor(h):
    """'#rrggbb' para luz linear"""
    c = np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)]) / 255.0
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def gira(eixo, graus):
    a = math.radians(graus)
    c, s = math.cos(a), math.sin(a)
    return np.array({"x": [[1, 0, 0], [0, c, -s], [0, s, c]], "y": [[c, 0, s], [0, 1, 0], [-s, 0, c]], "z": [[c, -s, 0], [s, c, 0], [0, 0, 1]]}[eixo])


@dataclass
class Malha:
    """tri (n,3,3); normal (n,3,3); tinta (n,3,3); loc (n,3,3); material (n,) indices em nomes; luz (n,); dado (n,3,3)"""
    tri: np.ndarray
    normal: np.ndarray
    tinta: np.ndarray
    loc: np.ndarray
    material: np.ndarray
    nomes: list
    luz: np.ndarray = None
    dado: np.ndarray = None
    pontos: dict = field(default_factory=dict)  # lugares com nome (rosto, ponta do dedo), usados na conferencia

    def __post_init__(self):
        n = len(self.tri)
        if self.luz is None:
            self.luz = np.zeros(n)
        if self.dado is None:
            self.dado = np.zeros((n, 3, 3))
        self._orienta()

    def _orienta(self):
        """a ordem dos cantos tem que concordar com a normal; sem isso o Cycles ve a face do avesso"""
        g = np.cross(self.tri[:, 1] - self.tri[:, 0], self.tri[:, 2] - self.tri[:, 0])
        vira = np.einsum("ij,ij->i", g, self.normal.mean(1)) < 0
        for nome in ("tri", "normal", "tinta", "loc", "dado"):
            a = getattr(self, nome).copy()
            a[vira] = a[vira][:, ::-1]
            setattr(self, nome, a)

    def __len__(self):
        return len(self.tri)

    def move(self, pos=(0, 0, 0), giro=0.0, escala=1.0, R=None):
        R = gira("y", giro) if R is None else R
        f = lambda p: (np.asarray(p, float) * escala) @ R.T + V(*pos)
        return Malha(f(self.tri), self.normal @ R.T, self.tinta, self.loc, self.material, self.nomes, self.luz, self.dado, {k: f(p) for k, p in self.pontos.items()})

    def tamanho(self):
        p = self.tri.reshape(-1, 3)
        return p.min(0), p.max(0)

    def vetores(self):
        """no formato do pacote de render, com os pontos repetidos ja unidos"""
        p = self.tri.reshape(-1, 3)
        _, i, inv = np.unique(np.round(p * 20000).astype(np.int64), axis=0, return_index=True, return_inverse=True)
        f = inv.reshape(-1, 3)
        boa = (f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2])
        c3 = lambda a: a[boa].astype(np.float32)
        return dict(pontos=p[i].astype(np.float32), faces=f[boa].astype(np.int32), normais=c3(self.normal), cor=c3(self.tinta).reshape(-1, 3),
                    loc=c3(self.loc).reshape(-1, 3), dado=c3(self.dado).reshape(-1, 3), luz=c3(self.luz), material=self.material[boa].astype(np.int32))


def junta(partes):
    partes = [p for p in partes if p is not None and len(p)]
    nomes, mats, pontos = [], [], {}
    for p in partes:
        for n in p.nomes:
            if n not in nomes:
                nomes.append(n)
        mats.append(np.array([nomes.index(n) for n in p.nomes])[p.material])
        pontos.update(p.pontos)
    f = lambda nome: np.concatenate([getattr(p, nome) for p in partes])
    return Malha(f("tri"), f("normal"), f("tinta"), f("loc"), np.concatenate(mats), nomes, f("luz"), f("dado"), pontos)


def lisa(tri, material, tinta, loc=None, dado=None, angulo=60.0, luz=0.0, normal=None):
    """monta uma Malha de uma superficie so, com a normal alisada entre vizinhos que dobram menos que `angulo`"""
    tri = np.asarray(tri, float)
    n = len(tri)
    tinta = np.asarray(tinta, float)
    if tinta.ndim == 1:
        tinta = np.broadcast_to(tinta, (n, 3, 3))
    elif tinta.ndim == 2:
        tinta = np.repeat(tinta[:, None], 3, 1)
    if normal is None:
        normal = normais(tri, angulo)
    return Malha(tri, normal, np.array(tinta), tri.copy() if loc is None else np.asarray(loc, float), np.zeros(n, int), [material], np.full(n, float(luz)), dado)


def normais(tri, angulo):
    g = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    u = g / np.maximum(np.linalg.norm(g, axis=1, keepdims=True), 1e-12)
    plana = np.repeat(u[:, None], 3, 1)
    if angulo <= 0:
        return plana
    _, inv = np.unique(np.round(tri.reshape(-1, 3) * 4000).astype(np.int64), axis=0, return_inverse=True)
    inv = inv.ravel()
    soma = np.stack([np.bincount(inv, np.repeat(g[:, c], 3)) for c in range(3)], 1)
    m = soma[inv].reshape(-1, 3, 3)
    m /= np.maximum(np.linalg.norm(m, axis=2, keepdims=True), 1e-12)
    ok = np.einsum("aij,aij->ai", m, plana) > math.cos(math.radians(angulo))
    return np.where(ok[..., None], m, plana)


def grade(P, fecha=False):
    """triangulos de uma grade de pontos (linhas, colunas, 3)"""
    a, b = P[:-1], P[1:]
    d = (lambda x: np.roll(x, -1, 1)) if fecha else (lambda x: x[:, 1:])
    e = (lambda x: x) if fecha else (lambda x: x[:, :-1])
    return np.concatenate([np.stack([e(a), d(a), d(b)], 2).reshape(-1, 3, 3), np.stack([e(a), d(b), e(b)], 2).reshape(-1, 3, 3)])


def esfera(centro, raio, material, tinta, n=20):
    a, b = np.meshgrid(np.linspace(0, 2 * math.pi, 2 * n + 1), np.linspace(0, math.pi, n + 1))
    P = V(*centro) + np.broadcast_to(raio, 3) * np.stack([np.sin(b) * np.sin(a), np.cos(b), np.sin(b) * np.cos(a)], -1)
    return lisa(_sem_nulos(grade(P)), material, tinta)


def _sem_nulos(T):
    return T[np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1) > 1e-10]


def blocos(centros, tamanhos, giros, tintas, material="pedra", raio=0.12, n=3, semente=1, torto=0.0):
    """caixas de quinas gastas. giros: matrizes (k,3,3). torto: quanto cada bloco foge da forma perfeita"""
    u = np.linspace(-1, 1, 2 * n + 2)
    faces = []
    for eixo in range(3):
        for s in (-1, 1):
            a, b = np.meshgrid(u, u, indexing="ij")
            P = np.zeros((*a.shape, 3))
            P[..., eixo], P[..., (eixo + 1) % 3], P[..., (eixo + 2) % 3] = s, a, b
            faces.append(grade(P))
    B = np.concatenate(faces)
    r = np.random.default_rng(semente)
    T = []
    for c, t in zip(centros, tamanhos):
        h = np.asarray(t, float) / 2
        rr = min(raio, h.min() * 0.8)
        p = B * h
        dentro = np.clip(p, -(h - rr), h - rr)
        d = p - dentro
        l = np.linalg.norm(d, axis=-1, keepdims=True)
        fora = np.abs(d).max(-1, keepdims=True)
        p = dentro + d / np.maximum(l, 1e-9) * np.where(l > 1e-9, np.minimum(rr, np.maximum(fora, rr)), 0)
        if torto:
            f = r.uniform(-1, 1, (3, 3))
            p = p + torto * np.sin(p @ f.T * 2.2 + r.uniform(0, 6, 3))
        T.append(p)
    k = len(B)
    tri = np.concatenate([t @ np.asarray(R).T + V(*c) for t, R, c in zip(T, giros, centros)])
    loc = np.concatenate([t + r.uniform(-40, 40, 3) for t in T])
    return lisa(tri, material, np.repeat(np.asarray(tintas), k, 0), loc, angulo=50)


# ---------- superficie de um campo: usada para pano e formas moles
_CUBO = np.array([(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0), (0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)])
_TETRA = ((0, 5, 1, 6), (0, 1, 2, 6), (0, 2, 3, 6), (0, 3, 7, 6), (0, 7, 4, 6), (0, 4, 5, 6))


def superficie(campo, lo, hi, passo):
    """triangulos e normais onde campo(pontos) vale zero (negativo por dentro)"""
    eixos = [np.arange(a, b + passo, passo) for a, b in zip(lo, hi)]
    D = np.stack([campo(np.stack(np.meshgrid([x], eixos[1], eixos[2], indexing="ij"), -1))[0] for x in eixos[0]])
    n = np.array(D.shape) - 1
    c = np.stack([D[a:a + n[0], b:b + n[1], d:d + n[2]] for a, b, d in _CUBO], -1)
    k = np.argwhere((c.min(-1) < 0) & (c.max(-1) > 0))
    dc = c[tuple(k.T)]
    pc = np.asarray(lo, float) + (k[:, None] + _CUBO[None]) * passo
    partes = []
    for t in _TETRA:
        d, p = dc[:, t], pc[:, t]
        q = (d < 0).sum(1)
        o = np.argsort(d, axis=1)
        d = np.take_along_axis(d, o, 1)
        p = np.take_along_axis(p, o[..., None], 1)
        e = lambda m, i, j: p[m, i] + (p[m, j] - p[m, i]) * (d[m, i] / (d[m, i] - d[m, j]))[:, None]
        m = q == 1
        partes.append(np.stack([e(m, 0, 1), e(m, 0, 2), e(m, 0, 3)], 1))
        m = q == 3
        partes.append(np.stack([e(m, 0, 3), e(m, 1, 3), e(m, 2, 3)], 1))
        m = q == 2
        a, b, x, y = e(m, 0, 2), e(m, 0, 3), e(m, 1, 3), e(m, 1, 2)
        partes += [np.stack([a, b, x], 1), np.stack([a, x, y], 1)]
    T = _sem_nulos(np.concatenate(partes))
    x, u = T.reshape(-1, 3), passo * 0.5
    N = np.stack([campo(x + u * np.eye(3)[i]) - campo(x - u * np.eye(3)[i]) for i in range(3)], -1)
    return T, (N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)).reshape(-1, 3, 3)


# ---------- modelos congelados: a peca pronta fica guardada com a versao de quem a fez
def _chave(nome, versao, parametros):
    t = json.dumps([nome, versao, parametros], sort_keys=True, default=lambda x: np.asarray(x).tolist())
    return hashlib.sha256(t.encode()).hexdigest()[:12]


def congelado(nome, versao, parametros, faz):
    """le a peca guardada ou faz e guarda. Uma capa antiga continua igual mesmo que o motor do video mude"""
    arq = os.path.join(GUARDA, f"{nome}-v{versao}-{_chave(nome, versao, parametros)}.npz")
    if not os.path.exists(arq):
        m = faz()
        os.makedirs(GUARDA, exist_ok=True)
        pts = {f"ponto_{k}": np.asarray(p) for k, p in m.pontos.items()}
        f = lambda a: np.asarray(a, np.float32)
        np.savez_compressed(arq, tri=f(m.tri), normal=np.round(f(m.normal), 3), tinta=np.round(f(m.tinta), 4), loc=f(m.loc), material=m.material.astype(np.int16),
                            nomes=np.array(m.nomes), luz=f(m.luz), dado=np.round(f(m.dado), 4), **pts)
    with np.load(arq) as d:
        return Malha(d["tri"].astype(float), d["normal"].astype(float), d["tinta"].astype(float), d["loc"].astype(float), d["material"].astype(int), [str(x) for x in d["nomes"]],
                     d["luz"].astype(float), d["dado"].astype(float), {k[6:]: d[k] for k in d if k.startswith("ponto_")})
