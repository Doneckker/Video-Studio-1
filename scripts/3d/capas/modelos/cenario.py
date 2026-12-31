"""Cenarios das capas, feitos de blocos: chao de lajes, arco em ruina, colunas, entulho e capim."""
import math

import numpy as np

from . import motor_video as mv
from .malha import V, blocos, congelado, cor, gira, junta, lisa

PEDRA = cor("#8a8791")


def _tons(r, n, base=PEDRA, varia=0.22):
    return base * (1 + r.uniform(-varia, varia, (n, 1))) * (1 + r.uniform(-0.05, 0.05, (n, 3)))


def lajes(x0=-16, x1=16, z0=-26, z1=12, lado=2.5, semente=3):
    """patio de pedra gasta, com lajes de tamanhos diferentes e algumas afundadas"""
    def faz():
        r = np.random.default_rng(semente)
        C, S, G = [], [], []
        z = z0
        while z < z1:
            fundo = lado * r.uniform(0.75, 1.25)
            x = x0 - r.uniform(0, lado)
            while x < x1:
                larg = lado * r.uniform(0.7, 1.6)
                C.append((x + larg / 2, -0.35 + r.uniform(-0.09, 0.03), z + fundo / 2))
                S.append((larg - 0.10, 0.7, fundo - 0.10))
                G.append(gira("x", r.uniform(-1.3, 1.3)) @ gira("z", r.uniform(-1.3, 1.3)))
                x += larg
            z += fundo
        return blocos(C, S, G, _tons(r, len(C)), "pedra", 0.13, 3, semente, 0.012)
    return congelado("lajes", 2, dict(x0=x0, x1=x1, z0=z0, z1=z1, lado=lado, semente=semente), faz)


def arco(vao=9.0, altura=9.0, grosso=1.7, fundo=2.2, falta=(5, 6), semente=5):
    """arco ogival de blocos, com pedras faltando no alto. Pe na origem, frente em +z"""
    def faz():
        r = np.random.default_rng(semente)
        C, S, G = [], [], []
        for s in (-1, 1):
            y = 0.0
            while y < altura:
                h = r.uniform(1.0, 1.5)
                C.append((s * (vao / 2 + grosso / 2) + r.uniform(-0.05, 0.05), y + h / 2, r.uniform(-0.05, 0.05)))
                S.append((grosso * r.uniform(1.0, 1.12), h - 0.05, fundo))
                G.append(gira("y", r.uniform(-2, 2)))
                y += h
            C.append((s * (vao / 2 + grosso / 2), y + 0.2, 0))
            S.append((grosso * 1.45, 0.55, fundo * 1.2))
            G.append(np.eye(3))
            base, R = y + 0.4, vao + grosso / 2
            cx = -s * vao / 2
            fim = math.acos((vao / 2) / R)
            n = 8
            for k in range(n):
                if s > 0 and k in falta:
                    continue
                a = fim * (k + 0.5) / n
                C.append((cx + s * R * math.cos(a), base + R * math.sin(a), 0))
                S.append((grosso * r.uniform(0.95, 1.1), R * fim / n - 0.05, fundo * r.uniform(0.94, 1.03)))
                G.append(gira("z", s * math.degrees(a)))
        return blocos(C, S, G, _tons(r, len(C)), "pedra", 0.16, 3, semente, 0.03)
    return congelado("arco", 2, dict(vao=vao, altura=altura, grosso=grosso, fundo=fundo, falta=list(falta), semente=semente), faz)


def coluna(altura=11.0, raio=1.1, quebrada=True, semente=2):
    def faz():
        r = np.random.default_rng(semente)
        C, S, G = [(0, 0.35, 0), (0, 0.95, 0)], [(raio * 3.0, 0.7, raio * 3.0), (raio * 2.6, 0.5, raio * 2.6)], [np.eye(3)] * 2
        y = 1.2
        while y < altura:
            h = r.uniform(1.2, 1.8)
            for q in range(2):
                C.append((r.uniform(-0.04, 0.04), y + h / 2, r.uniform(-0.04, 0.04)))
                S.append((raio * 1.86, h - 0.05, raio * 1.86))
                G.append(gira("y", 45 * q + r.uniform(-2, 2)))
            y += h
        if quebrada:
            C.append((0.25, y + 0.35, 0.1))
            S.append((raio * 1.3, 1.1, raio * 1.2))
            G.append(gira("z", 24) @ gira("y", 30))
        return blocos(C, S, G, _tons(r, len(C)), "pedra", 0.18, 3, semente, 0.02)
    return congelado("coluna", 2, dict(altura=altura, raio=raio, quebrada=quebrada, semente=semente), faz)


def pedestal(largura=5.4, altura=1.6, fundo=4.2, semente=4):
    """altar baixo de dois andares, para expor um objeto. Topo em y=altura, centro na origem"""
    def faz():
        r = np.random.default_rng(semente)
        C, S, G = [], [], []
        for base, h, folga in ((0.0, altura * 0.45, 0.35), (altura * 0.45, altura * 0.55, 0.0)):
            n = 3
            w = (largura + 2 * folga) / n
            for i in range(n):
                C.append((-(largura + 2 * folga) / 2 + w * (i + 0.5), base + h / 2, r.uniform(-0.04, 0.04)))
                S.append((w - 0.05, h - 0.03, fundo + 2 * folga))
                G.append(gira("y", r.uniform(-0.8, 0.8)))
        return blocos(C, S, G, _tons(r, len(C)), "pedra", 0.13, 3, semente, 0.02)
    return congelado("pedestal", 1, dict(largura=largura, altura=altura, fundo=fundo, semente=semente), faz)


def entulho(n=40, raio=12.0, vazio=4.5, tamanho=(0.18, 0.75), semente=8):
    """pedras soltas em volta do centro; vazio: raio livre no meio"""
    def faz():
        r = np.random.default_rng(semente)
        a, d = r.uniform(0, 2 * math.pi, n), vazio + (raio - vazio) * r.random(n) ** 0.7
        t = r.uniform(*tamanho, n)
        C = [(x * math.sin(b), s * 0.35, x * math.cos(b)) for b, x, s in zip(a, d, t)]
        S = [tuple(s * r.uniform(0.7, 1.3, 3)) for s in t]
        G = [gira("y", r.uniform(0, 360)) @ gira("x", r.uniform(-30, 30)) @ gira("z", r.uniform(-30, 30)) for _ in t]
        return blocos(C, S, G, _tons(r, n), "pedra", 0.10, 2, semente, 0.05)
    return congelado("entulho", 2, dict(n=n, raio=raio, vazio=vazio, tamanho=list(tamanho), semente=semente), faz)


def capim(n=900, area=(-14, 14, -20, 9), livre=((0, 0, 4.0),), altura=(0.35, 1.1), tinta="#4b5a3a", semente=6):
    """folhas finas nas frestas das lajes. livre: circulos (x, z, raio) sem capim"""
    def faz():
        r = np.random.default_rng(semente)
        T, K, c = [], [], cor(tinta)
        moitas = np.stack([r.uniform(area[0], area[1], n // 14), r.uniform(area[2], area[3], n // 14)], 1)
        for x, z in moitas:
            if any(math.hypot(x - a, z - b) < q for a, b, q in livre):
                continue
            for _ in range(14):
                p = V(x + r.normal(0, 0.18), -0.08, z + r.normal(0, 0.18))
                h, g = r.uniform(*altura), r.uniform(0, 2 * math.pi)
                d, l = V(math.sin(g), 0, math.cos(g)), V(math.cos(g), 0, -math.sin(g)) * r.uniform(0.025, 0.05)
                q = [p + d * h * 0.45 * k ** 2 + V(0, h * k * (1 - 0.18 * k), 0) for k in (0, 0.35, 0.7, 1.0)]
                w = [1, 0.85, 0.5, 0.02]
                for i in range(3):
                    a, b, e, f = q[i] - l * w[i], q[i] + l * w[i], q[i + 1] + l * w[i + 1], q[i + 1] - l * w[i + 1]
                    T += [[a, b, e], [a, e, f]]
                K += [c * r.uniform(0.6, 1.4)] * 6
        return lisa(np.array(T), "folha", np.array(K), angulo=0)
    return congelado("capim", 2, dict(n=n, area=list(area), livre=[list(x) for x in livre], altura=list(altura), tinta=tinta, semente=semente), faz)


def castelo(motor, cena="dark_souls_23_minutos", luz=3.0):
    """o patio do castelo do gancho de 23 minutos, o mesmo do video, com as janelas acesas"""
    def faz():
        import importlib
        mv.abre(motor)
        pedra, janelas = importlib.import_module(f"cenas.{cena}")._castelo()
        return junta([mv.acaba(pedra, "pedra"), mv.acaba((janelas[0], janelas[1], np.ones(len(janelas[0]))), "brilho", redondo=False)])
    m = congelado("castelo", 1, dict(cena=cena, fonte=mv.assinatura(motor, [f"cenas/{cena}.py"])), faz)
    m.luz = np.where(m.material == m.nomes.index("brilho"), float(luz), 0.0)
    return m
