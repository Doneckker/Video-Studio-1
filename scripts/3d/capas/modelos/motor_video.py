"""Porta de entrada para os modelos do video (don.py, presentes.py, pecas.py...). So LE: nada la e alterado.

A pasta do motor vem da cena (`motor`), porque cada video pode ter sido feito com uma copia diferente.
O resultado e sempre congelado pela biblioteca, entao a capa pronta nao depende mais dessa pasta.
"""
import hashlib
import os
import sys

import numpy as np

from .malha import Malha

AQUI = os.path.dirname(os.path.abspath(__file__))
THUMBS = os.path.normpath(os.path.join(AQUI, "..", "..", "thumbs"))
PROJETOS = os.path.normpath(os.path.join(AQUI, "..", "..", "..", "..", ".."))
_aberto = None


def pasta_do_motor(projeto):
    p = os.path.join(PROJETOS, projeto, "scripts", "3d")
    if not os.path.exists(os.path.join(p, "don.py")):
        raise FileNotFoundError(f"motor do video nao encontrado em {p}")
    return p


def abre(projeto):
    """poe a pasta do motor na frente e importa don e eng de la. So um motor por processo, para nao misturar copias"""
    global _aberto
    p = pasta_do_motor(projeto)
    if _aberto and _aberto != p:
        raise RuntimeError(f"este processo ja usa o motor de {_aberto}; nao da para misturar com {p}")
    if not _aberto:
        sys.path[:0] = [p, THUMBS]
        import don
        import eng
        for m in (don, eng):
            if os.path.dirname(os.path.abspath(m.__file__)) != p:
                raise RuntimeError(f"{m.__name__} veio de {m.__file__}, e nao de {p}")
        _aberto = p
    return p


def assinatura(projeto, arquivos):
    """impressao digital dos arquivos de onde um modelo saiu"""
    h = hashlib.sha256()
    for a in arquivos:
        base = THUMBS if a.startswith("thumbs/") else pasta_do_motor(projeto)
        with open(os.path.join(base, a.replace("thumbs/", "")), "rb") as f:
            h.update(f.read())
    return h.hexdigest()[:12]


def de_peca(p, material, tinta=None):
    """converte uma peca de luz.peca. material: nome unico ou lista de nomes por triangulo"""
    tri, normal, tom, luz = [np.asarray(p[i], float) for i in range(4)]
    loc = np.asarray(p[6], float)
    if isinstance(material, str):
        nomes, idx = [material], np.zeros(len(tri), int)
    else:
        nomes = sorted(set(material))
        idx = np.array([nomes.index(m) for m in material])
    if tinta is not None:
        tom = np.broadcast_to(np.asarray(tinta, float), tom.shape)
    return Malha(tri, normal, np.array(tom), loc, idx, nomes, luz)


def acaba(q, material, liso=48.0, tinta=None, redondo=True):
    """malha crua do video (T, C, E) -> Malha, com quinas arredondadas e superficie lisa"""
    from luz import peca
    return de_peca(peca(q, liso, redondo=redondo), material, tinta)
