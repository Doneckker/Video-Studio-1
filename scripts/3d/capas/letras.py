"""Tipografia das capas: um motor so, para qualquer posicao, fonte e quantidade de linhas.

As medidas da cena sao em 1080x1920; aqui elas crescem para o tamanho da saida.
"""
import functools
import itertools
import json
import math
import os

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FONTES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fontes")
PORTUGUES = "ABCDEFGHIJKLMNOPQRSTUVWXYZÁÂÃÀÇÉÊÍÓÔÕÚÜ0123456789!?.,:-"
SOLTAS = {"A", "O", "E", "DE", "DO", "DA", "NO", "NA", "EM", "POR", "UM", "UMA", "QUE", "COM", "SEM", "PRA", "SE"}
ETIQUETA = {b"Weight": "wght", b"Width": "wdth", b"Optical size": "opsz", b"Optical Size": "opsz", b"Slant": "slnt"}


class ErroDeTexto(ValueError):
    pass


@functools.lru_cache(None)
def catalogo():
    with open(os.path.join(FONTES, "catalogo.json"), encoding="utf-8") as f:
        return {k: v for k, v in json.load(f).items() if not k.startswith("_")}


@functools.lru_cache(256)
def _abre(nome, tamanho, eixos):
    c = catalogo()
    if nome not in c:
        raise ErroDeTexto(f"fonte {nome!r} fora do catalogo; ha {sorted(c)}")
    f = ImageFont.truetype(os.path.join(FONTES, c[nome]["arquivo"]), tamanho)
    tem = c[nome].get("eixos", {})
    pedido = dict(eixos)
    if set(pedido) - set(tem):
        raise ErroDeTexto(f"a fonte {nome!r} nao tem o eixo {sorted(set(pedido) - set(tem))}")
    if tem:
        padrao = {k: (v[1] if k in ("wght", "opsz") else min(100, v[1])) for k, v in tem.items()}
        f.set_variation_by_axes([min(max(pedido.get(k, padrao[k]), tem[k][0]), tem[k][1]) for k in (ETIQUETA[a["name"]] for a in f.get_variation_axes())])
    return f


def fonte(nome, tamanho, peso=None, eixos=None):
    e = dict(eixos or {})
    if peso is not None:
        e["wght"] = peso
    return _abre(nome, int(tamanho), tuple(sorted(e.items())))


def confere_glifos(nome, texto):
    """erro se a fonte nao tem alguma letra: sem isso ela sai como um quadrado"""
    f = fonte(nome, 60)
    vazio = bytes(f.getmask("\U000fffff"))
    falta = [c for c in sorted(set(texto)) if not c.isspace() and (bytes(f.getmask(c)) == vazio or f.getmask(c).getbbox() is None)]
    if falta:
        raise ErroDeTexto(f"a fonte {nome!r} nao tem {''.join(falta)!r}")


# ---------- composicao da linha e quebra automatica
def _posicoes(f, linha, tracking, kerning):
    """x de cada letra: avanco da fonte, com o kerning dela, mais o tracking e os pares ajustados na cena"""
    x, r = 0.0, []
    for i, c in enumerate(linha):
        r.append(x)
        if i + 1 < len(linha):
            par = c + linha[i + 1]
            x += f.getlength(par) - f.getlength(linha[i + 1]) + (tracking + kerning.get(par, 0)) * f.size
    return r, x + f.getlength(linha[-1])


def _capitular(f):
    a = f.getbbox("H", anchor="ls")
    return -a[1]


def quebras(texto, maximo):
    """todas as divisoes possiveis em ate `maximo` linhas; quebra escrita com | e obrigatoria"""
    if "|" in texto:
        return [[p.strip() for p in texto.split("|")]]
    p = texto.split()
    r = []
    for n in range(1, min(maximo, len(p)) + 1):
        for c in itertools.combinations(range(1, len(p)), n - 1):
            k = (0, *c, len(p))
            r.append([" ".join(p[a:b]) for a, b in zip(k, k[1:])])
    return r


def quebra(t, linhas_possiveis=None):
    """escolhe a divisao que deixa a letra maior, sem palavra solta no fim da linha nem linhas muito desiguais"""
    melhor = None
    f = fonte(t.fonte, 200, t.peso, t.eixos)
    cap = _capitular(f)
    for L in linhas_possiveis or quebras(t.texto, t.linhas):
        larg = [_posicoes(f, x, t.tracking, t.kerning)[1] for x in L]
        escala = min(t.largura / max(larg), t.altura / cap)
        nota = escala * (1 - 0.35 * sum(x.split()[-1] in SOLTAS for x in L[:-1])) * (0.90 + 0.10 * min(larg) / max(larg))
        if melhor is None or nota > melhor[0]:
            melhor = (nota, L, escala)
    return melhor[1], 200 * melhor[2]


# ---------- desenho
def _hex(h):
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255


def _ruido(h, w, escala, semente=5):
    r = np.random.default_rng(semente)
    s = np.zeros((h, w), np.float32)
    for k in range(4):
        q = r.random((max(2, int(h / escala * 2 ** k)), max(2, int(w / escala * 2 ** k)))).astype(np.float32)
        s += cv2.resize(q, (w, h), interpolation=cv2.INTER_CUBIC) / 2 ** k
    return (s - s.min()) / (np.ptp(s) + 1e-6)


def _mascara(t, k, w, h):
    """a tinta das letras (0..1) no quadro inteiro, ja girada, e a altura da maiuscula em px de 1080"""
    linhas, tam = quebra(t)
    f = fonte(t.fonte, tam * k, t.peso, t.eixos)
    cap = _capitular(f)
    im = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(im)
    passo = cap * t.entrelinha + cap * 0.12
    y = t.y * k - (passo * (len(linhas) - 1)) / 2 + cap / 2
    for linha in linhas:
        X, larg = _posicoes(f, linha, t.tracking, t.kerning)
        x0 = t.x * k - dict(esquerda=0, centro=larg / 2, direita=larg)[t.alinha]
        for c, dx in zip(linha, X):
            d.text((x0 + dx, y), c, font=f, fill=255, anchor="ls")
        y += passo
    m = np.asarray(im, np.float32) / 255
    if t.giro or t.inclina:
        c = (t.x * k, t.y * k)
        A = cv2.getRotationMatrix2D(c, t.giro, 1.0)
        s = math.tan(math.radians(t.inclina))
        A = A @ np.array([[1, -s, s * c[1]], [0, 1, 0], [0, 0, 1]])
        m = cv2.warpAffine(m, A, (w, h), flags=cv2.INTER_CUBIC)
    return np.clip(m, 0, 1), cap / k, linhas


def _engorda(m, r):
    """contorno de largura r, com a beira lisa"""
    if r <= 0:
        return m
    d = cv2.distanceTransform((m < 0.5).astype(np.uint8), cv2.DIST_L2, 5)
    return np.maximum(m, np.clip(r + 0.5 - d, 0, 1))


def _anda(m, dx, dy):
    return cv2.warpAffine(m, np.float32([[1, 0, dx], [0, 1, dy]]), (m.shape[1], m.shape[0]))


def _caixa(m, k):
    y, x = np.where(m > 0.4)
    if not len(x):
        raise ErroDeTexto("o texto ficou fora do quadro")
    return [round(float(v) / k, 1) for v in (x.min(), y.min(), x.max(), y.max())]


def escreve(im, t, mascaras=None):
    """im: imagem 0..1; t: Texto da cena; mascaras: camadas do render, para o texto passar atras dos grupos.
    Devolve a imagem e o relato usado na conferencia"""
    h, w = im.shape[:2]
    k = w / 1080
    confere_glifos(t.fonte, t.texto.replace("|", ""))
    m, cap, linhas = _mascara(t, k, w, h)
    inteira = float(m.sum())
    livre = 1.0
    if t.atras_de:
        q = np.clip(mascaras[..., t.atras_de].sum(2), 0, 1)
        livre = 1 - (cv2.resize(q, (w, h)) if q.shape != (h, w) else q)
    corpo = m
    n = int(max(abs(t.extrusao[0]), abs(t.extrusao[1])) * k)
    for i in range(1, n + 1):
        corpo = np.maximum(corpo, _anda(m, t.extrusao[0] * k * i / n, t.extrusao[1] * k * i / n))
    borda = _engorda(corpo, t.contorno * k)
    poe = lambda base, cor, a: base * (1 - (a * livre)[..., None]) + cor * (a * livre)[..., None]
    if t.halo and t.halo_forca:
        g = sum(cv2.GaussianBlur(m, (0, 0), s * k) * p for s, p in ((10, 0.5), (34, 0.6), (90, 0.5)))
        im = 1 - (1 - im) * (1 - np.clip(g * livre, 0, 1)[..., None] * _hex(t.halo) * t.halo_forca)
    if t.sombra:
        im = poe(im, np.zeros(3, np.float32), np.clip(cv2.GaussianBlur(_anda(borda, 0, 10 * k), (0, 0), 16 * k) * 1.4, 0, 1) * t.sombra)
    if t.faixa:
        x0, y0, x1, y1 = [v * k for v in _caixa(m, k)]
        fx, fy = 0.24 * cap * k, 0.22 * cap * k
        P = np.array([[x0 - fx, y0 - fy], [x1 + fx, y0 - fy], [x1 + fx, y1 + fy], [x0 - fx, y1 + fy]])
        tarja = np.zeros((h, w), np.uint8)
        cv2.fillConvexPoly(tarja, np.int32(P * 16), 255, cv2.LINE_AA, 4)
        im = poe(im, _hex(t.faixa), tarja.astype(np.float32) / 255)
    if t.contorno:
        im = poe(im, _hex(t.cor_contorno), borda)
    if n:
        im = poe(im, _hex(t.cor_extrusao), corpo)
    y = np.where(m.max(1) > 0.4)[0]
    grau = np.clip((np.arange(h) - y[0]) / max(1, y[-1] - y[0]), 0, 1).astype(np.float32)[:, None, None]
    tinta = _hex(t.cor) * (1 - grau) + _hex(t.cor2 or t.cor) * grau
    tinta = np.broadcast_to(tinta, (h, w, 3))
    if t.textura:
        r = _ruido(h, w, 70 * k)[..., None]
        tinta = tinta * (1 - t.textura * np.clip((r - 0.45) * 2.2, 0, 1))
    luz = np.clip(m - _anda(m, 0, 3 * k), 0, 1)[..., None]  # fio de luz no alto da letra
    im = poe(im, np.clip(tinta + luz * 0.25, 0, 1), m)
    visivel = float((m * livre).sum()) / max(inteira, 1)
    return im, dict(texto=t.texto, linhas=linhas, papel=t.papel, caixa=_caixa(m, k), maiuscula=round(cap, 1), visivel=round(visivel, 3), tinta=np.clip(m * livre, 0, 1))
