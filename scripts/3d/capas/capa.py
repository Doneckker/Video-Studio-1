#!/usr/bin/env python3
"""Linha de comando das capas. Uso: capa.py <direcao|esboco|previa|final|confere> <producao> [--formato youtube|tiktok]

Codigo de saida: 0 tudo certo; 1 capa reprovada na conferencia; 2 erro de cena, texto, direcao ou render.
"""
import argparse
import hashlib
import json
import logging
import os
import sys

import cv2
import numpy as np

if __package__ in (None, ""):
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from capas import direcao, esquema, letras, montagem, revelar, validar
from capas.render import ponte

AQUI = os.path.dirname(os.path.abspath(__file__))
PROJETO = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
HISTORICO = os.path.join(AQUI, "historico.json")
log = logging.getLogger("capas")


def _assinatura(pacote):
    """muda quando muda qualquer coisa que entra no render; texto e revelacao nao entram"""
    h = hashlib.sha256()
    for item, v in pacote["malhas"]:
        h.update(json.dumps(item, sort_keys=True).encode())
        for k in sorted(v):
            h.update(np.ascontiguousarray(v[k]).tobytes())
    h.update(json.dumps({k: x for k, x in pacote.items() if k != "malhas"}, sort_keys=True).encode())
    with open(os.path.join(AQUI, "render", "cena_blender.py"), "rb") as f:
        h.update(f.read())
    with open(os.path.join(AQUI, "render", "materiais_blender.py"), "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def renderiza(palco, qualidade, trabalho):
    """render com memoria: trocar so o texto nao refaz a imagem 3D"""
    pacote = palco.pacote(qualidade)
    marca, arq = _assinatura(pacote), os.path.join(trabalho, f"{palco.nome}-{qualidade}.npz")
    if os.path.exists(arq):
        with np.load(arq) as d:
            if str(d["assinatura"]) == marca:
                log.info("%s: render igual ja pronto, reaproveitado", palco.nome)
                return {k: d[k] for k in d if k != "assinatura"}
    c = ponte.renderiza(**pacote)
    np.savez(arq, assinatura=marca, **c)
    return c


def amplia(camadas):
    """o 3D do final em qualidade media sai menor; aqui ele cresce, e o texto entra depois, no tamanho cheio"""
    l, a = validar.SAIDA
    if camadas["cor"].shape[:2] == (a, l):
        return camadas
    r = {k: np.asarray(v) for k, v in camadas.items()}
    r["cor"] = np.maximum(cv2.resize(r["cor"], (l, a), interpolation=cv2.INTER_CUBIC), 0)
    r["mascara"] = cv2.resize(r["mascara"], (l, a), interpolation=cv2.INTER_LINEAR)
    r["fundura"] = cv2.resize(r["fundura"], (l, a), interpolation=cv2.INTER_NEAREST)
    return r


def compoe(palco, camadas):
    im, relatos = revelar.revela(camadas, palco.formato.revelacao), []
    for t in palco.formato.textos:
        im, r = letras.escreve(im, t, camadas["mascara"])
        relatos.append(r)
    return np.clip(im, 0, 1), relatos


def _grava(caminho, im):
    if not cv2.imwrite(caminho, (im[..., ::-1] * 255 + 0.5).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 6]):
        raise OSError(f"nao consegui gravar {caminho}")


def mesma_imagem(a, b):
    """igual a olho nu. A placa nao repete um render ponto a ponto, entao refazer o 3D muda um tico do granulado;
    texto, pose ou objeto fora do lugar muda blocos inteiros, e reprova"""
    if a.shape != b.shape:
        return False
    p, q = [cv2.resize(x, None, fx=1 / 8, fy=1 / 8, interpolation=cv2.INTER_AREA).astype(float) for x in (a, b)]
    d = np.abs(p - q).max(2)
    log.info("diferenca para o arquivo pronto: media %.2f, maior %.1f (de 255)", d.mean(), d.max())
    return d.mean() <= 0.5 and d.max() <= 12


def faz(producao, comando, formatos):
    pasta = os.path.join(AQUI, "producoes", producao)
    cena = esquema.le(os.path.join(pasta, "cena.json"))
    ordem = direcao.dirige(pasta, HISTORICO, cena)
    for n, c in ordem:
        log.info("proposta %.2f %s", n, c["id"])
    if comando == "direcao":
        return True
    saida = os.path.join(PROJETO, "out", f"thumb-{producao}")
    trabalho = os.path.join(saida, "trabalho")
    os.makedirs(trabalho, exist_ok=True)
    qualidade, tudo_certo = "final" if comando == "confere" else comando, True
    for f in formatos or list(cena.formatos):
        palco = montagem.Palco(cena, f)
        final = qualidade == "final"
        png = os.path.join(saida, f"{producao}-{f}.png") if final else os.path.join(trabalho, f"{f}-{qualidade}.png")
        camadas = renderiza(palco, qualidade, trabalho)
        if final:
            camadas = amplia(camadas)
        im, relatos = compoe(palco, camadas)
        if comando == "confere":
            pronto = cv2.imread(png)
            if pronto is None or not mesma_imagem(pronto, (im[..., ::-1] * 255 + 0.5).astype(np.uint8)):
                raise montagem.ErroDeCena(f"{png} nao corresponde a cena atual; rode `final` antes")
        else:
            _grava(png, im)
            _grava(os.path.join(trabalho, f"{f}-miniaturas.png"), validar.folha_de_miniaturas(im))
        achados = validar.mede(palco, im, camadas, relatos, png if final else None)
        if comando == "confere":
            achados += validar.olhar(os.path.join(pasta, "avaliacao.json"), f, png)
        ok = validar.aprovada(achados)
        with open(os.path.join(trabalho, f"{f}-{qualidade}-relatorio.json"), "w", encoding="utf-8") as g:
            json.dump(dict(formato=f, imagem=png, sha256=validar.sha(png), render=str(camadas["dispositivo"]), aprovada=ok, achados=validar.relatorio(achados)), g, ensure_ascii=False, indent=1, default=lambda x: np.asarray(x).tolist())
        for a in achados:
            if not a.ok:
                log.warning("%s %s: %s (limite %s)", "BLOQUEIA" if a.grave else "aviso", a.regra, a.medida, a.limite)
        log.info("%s: %s, %d regras, sha %s", f, "ok" if ok else "REPROVADA", len(achados), validar.sha(png)[:12])
        tudo_certo &= ok
    return tudo_certo


def main(argv=None):
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("comando", choices=("direcao", "esboco", "previa", "final", "confere"))
    a.add_argument("producao")
    a.add_argument("--formato", action="append", choices=list(esquema.FORMATOS))
    p = a.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    try:
        return 0 if faz(p.producao, p.comando, p.formato) else 1
    except (ValueError, OSError, ponte.ErroDeRender) as e:
        log.error("%s", e)
        return 2


if __name__ == "__main__":
    sys.exit(main())
