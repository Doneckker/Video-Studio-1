"""Quebra em blocos: a imagem mal ampliada do jogo, feita em 3D. De um lado de um plano o modelo continua inteiro; do outro vira cubos."""
import numpy as np

from .malha import Malha, blocos, junta, lisa


def _filtra(m, k):
    return Malha(m.tri[k], m.normal[k], m.tinta[k], m.loc[k], m.material[k], m.nomes, m.luz[k], m.dado[k], m.pontos)


def _amostras(m, passo, r):
    """pontos espalhados pela superficie, com cor e luz de cada um; triangulo pequeno entra ao menos uma vez"""
    a = np.linalg.norm(np.cross(m.tri[:, 1] - m.tri[:, 0], m.tri[:, 2] - m.tri[:, 0]), axis=1) / 2
    i = np.repeat(np.arange(len(m)), np.clip(np.ceil(a / passo ** 2), 1, 60000).astype(int))
    u = r.random((len(i), 2))
    u = np.where(u.sum(1, keepdims=True) > 1, 1 - u, u)
    w = np.concatenate([1 - u.sum(1, keepdims=True), u], 1)[..., None]
    return (m.tri[i] * w).sum(1), (m.tinta[i] * w).sum(1), m.luz[i]


def quebra(m, ponto, normal, lado, soltos=0.05, voo=1.6, semente=3, ve=None):
    """(parte inteira, parte em cubos). normal aponta para o lado quebrado; lado: tamanho do cubo; soltos: fracao que se desprende.
    ve(pontos): quais centros a camera enxerga; cubo fora do quadro so gasta memoria"""
    ponto, normal = np.asarray(ponto, float), np.asarray(normal, float) / np.linalg.norm(normal)
    r = np.random.default_rng(semente)
    inteira = _filtra(m, (m.tri.mean(1) - ponto) @ normal < 0)
    P, C, L = _amostras(m, lado / 9, r)
    celula = np.floor(P / lado).astype(int)
    k = ((celula + 0.5) * lado - ponto) @ normal > -lado * 0.35
    if ve is not None:
        k &= ve((celula + 0.5) * lado)
    P, C, L, celula = P[k], C[k], L[k], celula[k]
    if not len(P):
        return inteira, None
    chaves, inv = np.unique(celula, axis=0, return_inverse=True)
    inv, n = inv.ravel(), len(chaves)
    # a cor e a do que se ve de frente: em cada pedacinho da celula vale so o ponto mais a frente (a iris, e nao o branco por baixo)
    pedaco = np.floor(P[:, :2] / (lado / 5)).astype(int) % 5
    chave = inv * 25 + pedaco[:, 0] * 5 + pedaco[:, 1]
    ordem = np.lexsort((P[:, 2], chave))
    ultimo = np.r_[chave[ordem][1:] != chave[ordem][:-1], True]
    w = np.zeros(len(P))
    w[ordem[ultimo]] = 1
    frente = np.full(n, -np.inf)
    np.maximum.at(frente, inv, P[:, 2])
    w *= P[:, 2] > frente[inv] - 0.5 * lado
    soma = np.bincount(inv, w, n)
    tom = np.stack([np.bincount(inv, w * C[:, c], n) for c in range(3)], 1) / soma[:, None]
    luz = np.bincount(inv, w * L, n) / soma
    centro = (chaves + 0.5) * lado
    longe = (centro - ponto) @ normal
    solta = (r.random(n) < soltos * np.clip(longe / (4 * lado), 0, 2)) if soltos else np.zeros(n, bool)
    d = normal * r.uniform(0.3, 1.0, (n, 1)) * voo + r.normal(0, 0.28, (n, 3)) * voo
    centro = centro + d * solta[:, None]
    tam = np.where(solta, r.uniform(0.5, 0.9, n), 0.965)
    cubo = blocos([(0, 0, 0)], [(lado,) * 3], [np.eye(3)], [(1, 1, 1)], "bloco", 0.07 * lado, 1)
    partes = []
    for aceso in (False, True):
        q = np.where((luz > 0.5) == aceso)[0]
        if len(q):
            f = len(cubo)
            T = (cubo.tri[None] * tam[q, None, None, None] + centro[q, None, None]).reshape(-1, 3, 3)
            loc = (cubo.tri[None] + r.uniform(-40, 40, (len(q), 1, 1, 3))).reshape(-1, 3, 3)
            partes.append(lisa(T, "brilho" if aceso else "bloco", np.repeat(tom[q], f, 0), loc, normal=np.tile(cubo.normal, (len(q), 1, 1)), luz=0))
            partes[-1].luz = np.repeat(np.where(aceso, luz[q], 0.0), f)
    return inteira, junta(partes)


def fita_de_luz(a, b, olho, largura, tinta, forca):
    """tira fina e acesa de a ate b, sempre de frente para a camera"""
    a, b, olho = [np.asarray(x, float) for x in (a, b, olho)]
    d = np.cross(b - a, olho - (a + b) / 2)
    d = d / np.linalg.norm(d) * largura / 2
    T = np.array([[a - d, a + d, b + d], [a - d, b + d, b - d]])
    return lisa(T, "brilho", np.asarray(tinta, float), angulo=0, luz=forca)

