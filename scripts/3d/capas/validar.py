"""Conferencia da capa. Cada regra devolve um Achado; um achado grave reprovado bloqueia a aprovacao.

Duas partes: o que da para medir (aqui) e o que so olhando se sabe (`avaliacao.json`, preso a imagem pelo sha256).
"""
import hashlib
import json
import os
from dataclasses import asdict, dataclass

import cv2
import numpy as np

from .esquema import ALTURA, FORMATOS, LARGURA

SAIDA = (2160, 3840)
VITRINES = ((320, 568), (160, 284), (80, 142))
CRITERIOS = ("impacto", "curiosidade", "clareza", "hierarquia", "composicao", "iluminacao", "profundidade", "materiais", "tipografia", "miniatura", "identidade", "correspondencia", "originalidade")
INSPECAO = ("maos", "dedos", "anatomia", "objetos_atravessados", "recortes", "texto_combina_com_a_imagem")
NOTA_MINIMA = 7


@dataclass
class Achado:
    regra: str
    ok: bool
    medida: object
    limite: object
    grave: bool = True


def _claridade(im):
    c = np.where(im <= 0.04045, im / 12.92, ((im + 0.055) / 1.055) ** 2.4)
    return c @ np.array([0.2126, 0.7152, 0.0722])


def _contraste(a, b):
    a, b = max(a, b), min(a, b)
    return (a + 0.05) / (b + 0.05)


def _lab(im):
    return cv2.cvtColor(im.astype(np.float32), cv2.COLOR_RGB2LAB)


def _disco(m, x, y, r):
    k = m.shape[1] / LARGURA
    x, y, r = int(x * k), int(y * k), max(1, int(r * k))
    q = m[max(0, y - r):y + r + 1, max(0, x - r):x + r + 1]
    return float(q.mean()) if q.size else 0.0


def arquivo(caminho):
    im = cv2.imread(caminho, cv2.IMREAD_UNCHANGED)
    ok = im is not None
    tam = (im.shape[1], im.shape[0]) if ok else None
    return [Achado("arquivo abre inteiro", ok and im.dtype == np.uint8 and im.shape[2] == 3, tam, "PNG RGB 8 bits"), Achado("resolucao", tam == SAIDA, tam, SAIDA)]


def textos(im, relatos, seguro):
    A = []
    for r in relatos:
        nome, tinta = r["texto"], r["tinta"]
        x0, y0, x1, y1 = r["caixa"]
        A.append(Achado(f"texto {nome!r} na area segura", x0 >= seguro[0] and y0 >= seguro[1] and x1 <= seguro[2] and y1 <= seguro[3], r["caixa"], seguro))
        minimo = 100 if r["papel"] == "principal" else 58
        A.append(Achado(f"tamanho de {nome!r}", r["maiuscula"] >= minimo, r["maiuscula"], minimo))
        A.append(Achado(f"{nome!r} a mostra", r["visivel"] >= 0.85, r["visivel"], 0.85))
        # contraste na miniatura de 320: letra contra o anel em volta dela, no pior trecho (decimo da largura)
        k = 320 / tinta.shape[1]
        m = cv2.resize(tinta, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
        p = _claridade(cv2.resize(im, (m.shape[1], m.shape[0]), interpolation=cv2.INTER_AREA))
        letra = m > 0.75
        anel = (cv2.dilate((m > 0.3).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0) & (m < 0.08)
        xs = np.where(letra.any(0))[0]
        piores = []
        for a in np.array_split(np.arange(xs.min(), xs.max() + 1), 10):
            l, q = letra[:, a], anel[:, a]
            if l.sum() > 3 and q.sum() > 3:
                piores.append(_contraste(np.median(p[:, a][l]), np.median(p[:, a][q])))
        v = round(float(min(piores)), 2) if piores else 0.0
        A.append(Achado(f"contraste de {nome!r}", v >= 4.5, v, 4.5))
    for i, a in enumerate(relatos):
        for b in relatos[i + 1:]:
            q = float(np.minimum(a["tinta"], b["tinta"]).sum())
            A.append(Achado(f"{a['texto']!r} e {b['texto']!r} separados", q < 1, round(q, 1), "sem sobra de tinta em comum"))
    P = [r["maiuscula"] for r in relatos if r["papel"] == "principal"]
    S = [r["maiuscula"] for r in relatos if r["papel"] == "apoio"]
    if P and S:
        A.append(Achado("hierarquia dos textos", max(P) >= 1.4 * max(S), round(max(P) / max(S), 2), 1.4))
    return A


def assunto(im, mascara, relatos, formato):
    """o objeto central (grupo 1): tamanho, corte, texto por cima e se salta do fundo nas miniaturas"""
    m = np.clip(mascara[..., 1], 0, 1).astype(np.float32)
    if m.shape != im.shape[:2]:
        m = cv2.resize(m, im.shape[1::-1], interpolation=cv2.INTER_AREA)
    h = m.shape[0]
    area = float(m.mean())
    A = [Achado("objeto central grande", area >= 0.10, round(area, 3), 0.10)]
    if area < 1e-4:
        return A
    y0, y1 = [int(v * h / ALTURA) for v in FORMATOS[formato]["visto"]]
    dentro = float(m[y0:y1].sum() / m.sum())
    A.append(Achado("objeto central dentro do recorte da vitrine", dentro >= 0.85, round(dentro, 3), 0.85))
    tinta = np.max([r["tinta"] for r in relatos], 0) if relatos else np.zeros_like(m)
    coberto = float((tinta * m).sum() / m.sum())
    A.append(Achado("texto por cima do objeto central", coberto <= 0.06, round(coberto, 3), 0.06))
    for w, a in VITRINES:
        p = _lab(cv2.resize(im, (w, a), interpolation=cv2.INTER_AREA))
        q = cv2.resize(m, (w, a), interpolation=cv2.INTER_AREA)
        perto = (cv2.dilate((q > 0.2).astype(np.uint8), np.ones((3, 3), np.uint8), iterations=max(1, w // 40)) > 0) & (q < 0.1)
        d = float(np.linalg.norm(np.median(p[q > 0.8], 0) - np.median(p[perto], 0)))
        A.append(Achado(f"objeto central salta do fundo em {w}x{a}", d >= 22, round(d, 1), 22))
    return A


def personagem(palco, mascara, relatos):
    """olhos e maos a mostra, dentro do recorte e com cinco pontas de dedo separadas"""
    dono = next((m.id for m, _ in palco.modelos if m.tipo == "donecker"), None)
    if not dono:
        return []
    corpo = mascara[..., 0]
    if any(m.tipo == "blocos" and m.id == f"{dono}_blocos" for m, _ in palco.modelos):
        corpo = corpo + mascara[..., 1]  # a metade em blocos tambem e ele
    A, corpo = [], np.clip(corpo, 0, 1)
    y0, y1 = FORMATOS[palco.nome]["visto"]
    tinta = np.max([r["tinta"] for r in relatos], 0) if relatos else None
    for i, (x, y, _) in enumerate(palco.na_tela(palco.pontos[f"{dono}.olhos"])):
        v = _disco(corpo, x, y, 34)
        A.append(Achado(f"olho {i + 1} a mostra", v >= 0.6 and y0 < y < y1, round(v, 2), 0.6))
        if tinta is not None:
            A.append(Achado(f"olho {i + 1} sem texto por cima", _disco(tinta, x, y, 40) < 0.02, round(_disco(tinta, x, y, 40), 3), 0.02))
    escala = next(m.escala for m, _ in palco.modelos if m.id == dono)
    for n in "LR":
        P = np.asarray(palco.pontos[f"{dono}.dedos{n}"]).reshape(-1, 3)
        d = np.linalg.norm(P[:, None] - P[None], axis=2) + np.eye(len(P)) * 9
        A.append(Achado(f"mao {n} com cinco dedos separados", len(P) == 5 and d.min() > 0.10 * escala, [len(P), round(float(d.min()), 2)], [5, 0.10]))
    boneco = next(m for m, _ in palco.modelos if m.id == dono)
    for t in boneco.parametros.get("toca") or []:  # braco curto demais deixa a mao no ar, atras da barra
        if "barra" in t:
            eixo = np.asarray(t["barra"], float) / np.linalg.norm(t["barra"])
            v = np.asarray(palco.pontos[f"{dono}.dedos{t['mao']}"]).reshape(-1, 3)[1:].mean(0) - palco.lugar(t["ponto"])
            longe = float(np.linalg.norm(v - eixo * (v @ eixo))) / boneco.escala
            A.append(Achado(f"mao {t['mao']} fechada na barra", longe <= 0.43, round(longe, 2), 0.43))
    jaula = next((m for m, _ in palco.modelos if m.tipo == "jaula"), None)
    if jaula:  # da cabeca para cima nada pode chegar nas barras: a aba do chapeu atravessava uma delas
        T = next(malha for m, malha in palco.modelos if m.id == dono).tri.reshape(-1, 3)
        T = T[T[:, 1] > palco.pontos[f"{dono}.caixa_rosto"][:, 1].min()]
        livre = (jaula.parametros.get("raio", 3.9) - jaula.parametros.get("grosso", 0.155)) * jaula.escala
        r = float(np.hypot(T[:, 0] - jaula.pos[0], T[:, 2] - jaula.pos[2]).max())
        A.append(Achado("cabeca e chapeu dentro da jaula", r < livre, round(r, 2), round(livre, 2)))
    roupa = [m.id for m, _ in palco.modelos if m.tipo == "calcola"]
    for r in roupa:  # peca de vestir logo abaixo do rosto parece vestida nele, ainda mais em miniatura
        olhos, caixa = palco.na_tela(palco.pontos[f"{dono}.olhos"])[:, 0], palco.na_tela(palco.pontos[f"{r}.caixa"])[:, 0]
        v = abs(float(olhos.mean() - caixa.mean())) / float(np.ptp(caixa))
        A.append(Achado(f"{r} fora do eixo do corpo, sem parecer vestida", v >= 0.42, round(v, 2), 0.42))
    return A


def imagem(im, camadas):
    """luz estourada, breu, granulado e profundidade"""
    q = cv2.resize(im, (LARGURA, ALTURA), interpolation=cv2.INTER_AREA)
    branco, preto = float((q.min(2) > 0.985).mean()), float((q.max(2) < 0.03).mean())
    A = [Achado("luz estourada", branco <= 0.01, round(branco, 4), 0.01), Achado("areas sem detalhe no escuro", preto <= 0.25, round(preto, 3), 0.25)]
    g = cv2.cvtColor(q.astype(np.float32), cv2.COLOR_RGB2GRAY)
    alto = g - cv2.GaussianBlur(g, (0, 0), 1.5)
    s = np.sqrt(cv2.blur(alto * alto, (15, 15)))
    r = float(np.percentile(s, 20))  # so as partes lisas: o que sobra ali e granulado
    A.append(Achado("granulado nas partes lisas", r <= 0.015, round(r, 4), 0.015))
    f = camadas["fundura"][np.isfinite(camadas["fundura"])]
    f = f[f < 200]
    perto, longe = np.percentile(f, [5, 95])
    A.append(Achado("planos de profundidade", longe / max(perto, 0.1) >= 1.6, round(float(longe / max(perto, 0.1)), 2), 1.6, grave=False))
    return A


def sha(caminho):
    with open(caminho, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def olhar(arquivo_avaliacao, formato, png):
    """a avaliacao feita olhando a imagem final. Sem ela, ou feita para outra imagem, a capa nao passa"""
    if not os.path.exists(arquivo_avaliacao):
        return [Achado("avaliacao visual feita", False, "falta avaliacao.json", "notas para esta imagem")]
    with open(arquivo_avaliacao, encoding="utf-8") as f:
        a = json.load(f).get(formato)
    if not a or a.get("sha256") != sha(png):
        return [Achado("avaliacao visual desta imagem", False, "avaliacao de outra imagem" if a else "falta", "sha256 igual ao do arquivo")]
    A = [Achado(f"olhar: {c}", a["notas"].get(c, 0) >= NOTA_MINIMA, a["notas"].get(c), NOTA_MINIMA) for c in CRITERIOS]
    return A + [Achado(f"inspecao: {c}", a["inspecao"].get(c, "").startswith("ok"), a["inspecao"].get(c, "nao olhado"), "ok") for c in INSPECAO]


def mede(palco, im, camadas, relatos, png=None):
    A = arquivo(png) if png else []
    return A + textos(im, relatos, FORMATOS[palco.nome]["seguro"]) + assunto(im, camadas["mascara"], relatos, palco.nome) + personagem(palco, camadas["mascara"], relatos) + imagem(im, camadas)


def aprovada(achados):
    return all(a.ok or not a.grave for a in achados)


def relatorio(achados):
    return [asdict(a) for a in achados]


def folha_de_miniaturas(im):
    """as tres vitrines no tamanho real, lado a lado, e as mesmas ampliadas em cima para inspecao"""
    alto = 852
    P = []
    for w, h in VITRINES:
        q = cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)
        t = np.full((alto + 20 + 568, 480, 3), 0.10, np.float32)
        t[:alto] = cv2.resize(q, (480, alto), interpolation=cv2.INTER_NEAREST)
        x = (480 - w) // 2
        t[alto + 20:alto + 20 + h, x:x + w] = q
        P.append(t)
    return np.hstack(P)
