"""Revelacao: da luz linear do render para a imagem. Exposicao, brilho das luzes fortes, curva de filme, cor, vinheta e nitidez."""
import cv2
import numpy as np


def _rgb(h):
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255


def _borra(a, s):
    k = max(1, int(s / 3))
    h, w = a.shape[:2]
    q = cv2.resize(a, (max(2, w // k), max(2, h // k)), interpolation=cv2.INTER_AREA)
    return cv2.resize(cv2.GaussianBlur(q, (0, 0), s / k), (w, h), interpolation=cv2.INTER_CUBIC)


def _filme(c):
    return c * (2.51 * c + 0.03) / (c * (2.43 * c + 0.59) + 0.14)


def revela(camadas, r):
    """camadas de ponte.renderiza e uma Revelacao -> imagem em 0..1 (float), ainda sem texto"""
    c = np.maximum(camadas["cor"].astype(np.float32), 0) * r.exposicao
    h, w = c.shape[:2]
    if r.brilho:
        q = np.clip(c - 0.9, 0, 8)
        c = c + r.brilho * (0.50 * _borra(q, w / 140) + 0.30 * _borra(q, w / 38) + 0.20 * _borra(q, w / 11))
    # a curva por canal queima a cor; guardar a matiz evita vermelho virar laranja e pele virar amarelo
    m = np.maximum(c.max(2, keepdims=True), 1e-6)
    c = (1 - r.guarda_matiz) * _filme(c) + r.guarda_matiz * c * (_filme(m) / m)
    c = np.clip(c, 0, 1) ** (1 / 2.2)
    c = np.clip((c - 0.42) * r.contraste + 0.42, 0, 1)
    l = (c @ np.array([0.30, 0.59, 0.11], np.float32))[..., None]
    c = l + (c - l) * r.saturacao
    if r.tinge and r.sombras and r.luzes:
        alvo = _rgb(r.sombras) * (1 - l) + _rgb(r.luzes) * l
        c = c * (1 - r.tinge) + np.clip(c * alvo * 2, 0, 1.4) * r.tinge
    if r.vinheta:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        d = np.hypot((xx / w - r.centro[0]) / 0.80, (yy / h - r.centro[1]) / 0.72)
        c = c * (1 - r.vinheta * np.clip(d - 0.40, 0, 1)[..., None] ** 1.4)
    if r.nitidez:
        c = c + (c - cv2.GaussianBlur(c.astype(np.float32), (0, 0), w / 1000)) * r.nitidez
    if r.grao:  # grao fino: tira o degrau dos degrades escuros
        g = np.random.default_rng(3).normal(0, r.grao, (h, w, 1)).astype(np.float32)
        c = c + g * (1 - 0.6 * l)
    return np.clip(c, 0, 1).astype(np.float32)
