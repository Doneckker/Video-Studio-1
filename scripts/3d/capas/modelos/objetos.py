"""Objetos das capas. O primeiro e a calcola proibida: antiga, enorme, branca de bolinha vermelha, com lacinho.

As medidas seguem a peca do video (presentes.py), para a capa mostrar o mesmo objeto que o publico vai ver.
Ela aparece sempre sozinha: ninguem veste.
"""
import math

import numpy as np

from . import motor_video as mv
from .malha import V, congelado, cor, esfera, gira, grade, junta, lisa, superficie

CORPO = [(-2.00, 0.90), (-1.80, 1.42), (-1.48, 1.88), (-1.02, 2.06), (-0.55, 1.92), (-0.20, 1.55), (0.0, 1.42), (0.3, 1.42)]  # altura, raio
PERNA = [(-3.70, 0.80), (-3.42, 0.82), (-2.95, 1.12), (-2.40, 1.20), (-1.70, 1.10), (-1.0, 0.74)]
ACHATA = 0.66
ABRE = 1.18  # distancia de cada perna ao meio, na altura do gancho; para baixo elas abrem


def _eixo_da_perna(y):
    return ABRE + 0.20 * np.maximum(0, -1.9 - y)



RENDA, LACO, ELASTICO = cor("#efe2cc"), cor("#c01522"), cor("#d98a88")


def _une(a, b, k):
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b * (1 - h) + a * h - k * h * (1 - h)


def _raio(perfil, y):
    from scipy.interpolate import PchipInterpolator
    a, r = zip(*perfil)
    return PchipInterpolator(a, r)(np.clip(y, a[0], a[-1]))


def _campo(X):
    """pano estufado, com franzido no elastico da cintura e no das pernas"""
    x, y, z = X[..., 0], X[..., 1], X[..., 2]
    a = np.arctan2(x, z / ACHATA)
    franze = 0.070 * np.exp(-np.maximum(0, -y) / 0.55) * np.sin(27 * a + 1.6 * np.sin(3 * a)) + 0.045 * np.sin(5 * a + 2.1 * y) * np.exp(-((y + 0.9) / 0.6) ** 2)
    corpo = np.hypot(x, z / ACHATA) - _raio(CORPO, y) - franze
    corpo = np.maximum(corpo * 0.8, -2.0 - y)
    r = corpo
    for s in (-1, 1):
        cx = s * _eixo_da_perna(y)
        b = np.arctan2(x - cx, z)
        franze = 0.060 * np.exp(-np.maximum(0, y + 3.45) / 0.45) * np.sin(17 * b + 1.4 * np.sin(2 * b)) + 0.030 * np.sin(4 * b + 2.6 * y + s)
        perna = np.hypot(x - cx, z / 1.02) - _raio(PERNA, y) - franze
        r = _une(r, np.maximum(perna, y + 1.0), 0.10)
    ruga = 0.035 * np.sin(2.1 * x + 3.4 * y + 1.3 * np.sin(2.3 * z)) + 0.022 * np.sin(5.2 * y - 3.1 * x + 2.2 * np.sin(1.7 * x))
    return r - ruga


def _bolinhas(P, raio, vao, semente):
    """centros espalhados pelo pano, longe uns dos outros, e a distancia de cada ponto ao centro mais perto (1 = beira)"""
    from scipy.spatial import cKDTree
    r = np.random.default_rng(semente)
    C = []
    # a frente primeiro: e ela que a camera ve, entao o desenho dela tem que ficar inteiro
    ordem = np.argsort(-P[:, 2] + r.uniform(0, 3.0, len(P)))
    for p in P[ordem][::7]:
        if abs(p[0]) < 0.60 and -2.6 < p[1] < -1.25:  # nada de bolinha no gancho: ali o pano dobra e o desenho fica estranho
            continue
        if p[1] > -0.42 or p[1] < -3.22:
            continue
        if not C or np.min(np.linalg.norm(np.array(C) - p, axis=1)) > vao:
            C.append(p)
    d, _ = cKDTree(np.array(C)).query(P)
    return d / raio


def _babado(centro, y0, r0, y1, r1, sx, sz, ondas, giro=0.0, amp=0.10):
    """renda franzida: presa numa ponta, solta na outra, com a beira em bicos"""
    a = np.linspace(0, 2 * math.pi, ondas * 16 + 1)
    v = np.linspace(0, 1, 16)[:, None]
    onda = amp * v ** 1.2 * np.sin(ondas * a + 0.9 * np.sin(3 * a + giro))
    r = r0 + (r1 - r0) * v + onda
    y = y0 + (y1 - y0) * v + (0.050 * np.abs(np.sin(ondas * 1.5 * a)) * v ** 3) * np.sign(y1 - y0)
    return grade(np.stack([centro[0] + r * sx * np.sin(a), centro[1] + np.broadcast_to(y, r.shape), centro[2] + r * sz * np.cos(a)], -1))


def _cordao(centro, y, r, sx, sz, grosso, n=160):
    a, b = np.linspace(0, 2 * math.pi, n + 1), np.linspace(0, 2 * math.pi, 13)[:, None]
    k = r + grosso * np.cos(b) * (1 + 0.12 * np.sin(40 * a))
    return grade(np.stack([centro[0] + k * sx * np.sin(a), np.broadcast_to(centro[1] + y + 1.5 * grosso * np.sin(b), (13, n + 1)), centro[2] + k * sz * np.cos(a)], -1))


def _laco(k=1.0):
    """laco de cetim com o no na origem: duas alcas ocas, duas pontas cortadas em V"""
    T, tom = [], []
    u, v = np.linspace(0.05, 2 * math.pi - 0.05, 90), np.linspace(-1, 1, 25)[:, None]
    for s in (-1, 1):
        m = (1 - np.cos(u)) / 2
        x = 1.12 * m ** 0.85
        larg = 0.10 + 0.40 * m ** 0.75
        dobra = 0.055 * np.cos(v * 7.5 + 0.8 * s) * (1 - m) + 0.02 * np.sin(v * 11 + 3 * m)
        z = 0.27 * np.sin(u) * (0.35 + 0.65 * m ** 0.4) + dobra
        y = v * larg + 0.16 * m
        P = np.stack([np.broadcast_to(s * x, y.shape), y, z], -1)
        T.append(grade(P if s > 0 else P[:, ::-1]))
        t = np.linspace(0, 1, 40)[:, None]
        w = np.linspace(-1, 1, 25)
        larg = 0.10 + 0.17 * t ** 0.8
        cx, cy = s * (0.10 + 0.42 * t + 0.05 * np.sin(4 * t)), -0.04 - 1.12 * t
        corte = 0.20 * (1 - np.abs(w)) * np.clip((t - 0.80) / 0.20, 0, 1)
        P = np.stack([cx + w * larg, cy + corte + 0.06 * s * w, 0.06 + 0.46 * t ** 0.8 + 0.05 * np.sin(t * 6 + s) * t + 0.03 * np.sin(w * 5)], -1)
        T.append(grade(P))
    T = np.concatenate(T) * k
    no = esfera((0, 0.02, 0.10 * k), V(0.20, 0.23, 0.20) * k, "cetim", LACO * 1.1)
    return junta([lisa(T, "cetim", LACO, angulo=75), no])


def calcola(semente=4, bola=0.265, vao=0.80, laco=1.0, passo=0.034):
    """a cintura fica na origem e o pano para baixo; frente em +z. 4.8 de largura, 4.2 de altura"""
    p = dict(semente=semente, bola=bola, vao=vao, laco=laco, passo=passo)
    return congelado("calcola", 7, p, lambda: _faz_calcola(**p))


def _faz_calcola(semente, bola, vao, laco, passo):
    T, N = superficie(_campo, (-2.95, -3.52, -1.75), (2.95, 0.10, 1.75), passo)
    c = T.mean(1)
    fica = (c[:, 1] < 0.02) & (c[:, 1] > -3.46)
    T, N = T[fica], N[fica]
    P = T.reshape(-1, 3)
    d = _bolinhas(P, bola, vao, semente)
    meio = np.exp(-(P[:, 0] / 0.022) ** 2) * (P[:, 2] > 0) * (P[:, 1] < -0.3)
    dado = np.stack([np.minimum(d, 3), np.clip(-P[:, 1] / 3.3, 0, 1), meio * 0.7], -1).reshape(-1, 3, 3)
    pano = lisa(T, "calcola", V(1, 1, 1), P.reshape(-1, 3, 3) * 1.0, dado, normal=N)
    renda = [_babado((0, 0, 0), -0.02, 1.47, 0.36, 1.66, 1, ACHATA, 30), _babado((0, 0, 0), -0.04, 1.49, -0.30, 1.72, 1, ACHATA, 30, 2.0, 0.07)]
    fita = [_cordao((0, 0, 0), -0.02, 1.50, 1, ACHATA, 0.055)]
    for s in (-1, 1):
        o = (s * _eixo_da_perna(-3.42), 0, 0)
        renda += [_babado(o, -3.40, 0.84, -3.80, 1.10, 1, 1.02, 22, s, 0.09), _babado(o, -3.37, 0.86, -3.66, 1.16, 1, 1.02, 22, s + 2, 0.07)]
        fita.append(_cordao(o, -3.40, 0.87, 1, 1.02, 0.050))
    L = _laco(laco).move((0, -0.16, 1.50 * ACHATA + 0.16))
    m = junta([pano, lisa(np.concatenate(renda), "renda", RENDA, angulo=75), lisa(np.concatenate(fita), "cetim", ELASTICO, angulo=75), L])
    m.pontos = dict(meio=V(0, -1.5, 1.3), laco=V(0, -0.1, 1.3), cintura=V(0, 0, 0), topo=V(0, 0.36, 0), dentro=V(0, -1.3, 0), pernaE=V(-1.48, -3.0, 0), pernaD=V(1.48, -3.0, 0), pe=V(0, -3.8, 0), caixa=np.array([V(-2.1, 0.3, 0), V(2.1, 0.3, 0), V(-2.6, -3.8, 0), V(2.6, -3.8, 0)]))
    return m


def _tubo(P, r, lados=14):
    """tubo redondo ao longo dos pontos P; r pode variar"""
    P = np.asarray(P, float)
    t = np.gradient(P, axis=0)
    t /= np.linalg.norm(t, axis=1, keepdims=True)
    a = np.cross(t, V(0.31, 0.12, 0.94))
    a /= np.linalg.norm(a, axis=1, keepdims=True)
    b = np.cross(t, a)
    q = np.linspace(0, 2 * math.pi, lados + 1)
    r = np.broadcast_to(r, len(P))[:, None, None]
    return grade(P[:, None] + r * (a[:, None] * np.cos(q)[None, :, None] + b[:, None] * np.sin(q)[None, :, None]))


def _cinta(raio, y, alto, grosso, n=120):
    """aro chato de ferro batido, com a beira arredondada"""
    a = np.linspace(0, 2 * math.pi, n + 1)
    k = np.linspace(0, 2 * math.pi, 25)[:, None]
    e = lambda f: np.sign(f) * np.abs(f) ** 0.45
    r = raio + grosso / 2 * e(np.cos(k)) + 0.012 * np.sin(9 * a)
    return grade(np.stack([r * np.sin(a), np.broadcast_to(y + alto / 2 * e(np.sin(k)), r.shape), r * np.cos(a)], -1))


def jaula(raio=3.9, altura=11.0, barras=10, grosso=0.155, cinta=0.36):
    """jaula de ferro batido: barras, tres aros com rebites, cupula e argola. O vao entre duas barras fica de frente (+z)"""
    p = dict(raio=raio, altura=altura, barras=barras, grosso=grosso, cinta=cinta)
    return congelado("jaula", 4, p, lambda: _faz_jaula(**p))


def angulos_das_barras(barras):
    return [2 * math.pi * (i + 0.5) / barras for i in range(barras)]


def _faz_jaula(raio, altura, barras, grosso, cinta):
    escuro = cor("#4a4750")
    T, B, pontos = [], [], {}
    for i, a in enumerate(angulos_das_barras(barras)):
        y = np.linspace(0, altura, 30)
        jeito = 0.03 * np.sin(y * 1.3 + i * 2)
        T.append(_tubo(np.stack([(raio + jeito) * math.sin(a), y, (raio + jeito) * math.cos(a)], -1), grosso * (1 + 0.05 * np.sin(y * 2.1 + i))))
        k = np.linspace(0, math.pi / 2 * 0.97, 26)
        T.append(_tubo(np.stack([raio * np.cos(k) * math.sin(a), altura + 2.7 * np.sin(k), raio * np.cos(k) * math.cos(a)], -1), grosso * 0.85))
        for y0 in (0.2, altura * 0.36, altura):
            B.append(esfera(((raio + 0.20) * math.sin(a), y0, (raio + 0.20) * math.cos(a)), 0.115, "ferro", escuro * 1.6, 9))
        lado = "E" if math.sin(a) < 0 else "D"
        if math.cos(a) > math.cos(2.0 * math.pi / barras):
            pontos["barra" + lado] = V(raio * math.sin(a), 5.6, raio * math.cos(a))
    T += [_cinta(raio, 0.2, cinta * 1.25, 0.26), _cinta(raio, altura * 0.36, cinta, 0.24), _cinta(raio, altura, cinta * 1.25, 0.26), _cinta(0.62, altura + 2.66, 0.34, 0.5)]
    q = np.linspace(0, 2 * math.pi, 60)
    T.append(_tubo(np.stack([0.62 * np.sin(q), altura + 3.5 + 0.62 * np.cos(q), 0 * q], -1), 0.12))
    m = junta([lisa(np.concatenate(T), "ferro", escuro, angulo=70)] + B)
    m.pontos = pontos
    return m


def arvore_dourada(motor, luz=1.0):
    """a grande arvore de Elden Ring no horizonte, a mesma do video"""
    def faz():
        mv.abre(motor)
        import presentes
        T, C, _ = presentes.arvore_reino()
        return mv.acaba((T, C, np.full(len(T), 1.0)), "brilho")
    m = congelado("arvore", 1, dict(fonte=mv.assinatura(motor, ["presentes.py"])), faz)
    m.luz = np.full(len(m), float(luz))
    return m


def embrulho_aberto(motor, w=6.2, h=1.6):
    """papel do presente desfeito no chao, em volta da roupa"""
    def faz():
        mv.abre(motor)
        import presentes
        return mv.acaba(presentes.embrulho(ab=1.0, w=w, h=h, tampa=(-6.5, 0.0, -2.0, 0)), "couro")
    return congelado("embrulho", 1, dict(w=w, h=h, fonte=mv.assinatura(motor, ["presentes.py"])), faz)


__all__ = ["calcola", "jaula", "arvore_dourada", "embrulho_aberto", "gira"]
