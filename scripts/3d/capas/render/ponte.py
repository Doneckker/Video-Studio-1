"""Ponte entre o Python do estudio e o Blender, que roda em outro processo com o Python dele.

O Blender e portatil: fica em /opt/blender-studio (ou no caminho de CAPAS_BLENDER) e nao muda o sistema.
"""
import json
import logging
import os
import shutil
import subprocess
import tempfile
import time

import numpy as np

log = logging.getLogger("capas.render")
AQUI = os.path.dirname(os.path.abspath(__file__))
BLENDER = os.environ.get("CAPAS_BLENDER", "/opt/blender-studio/blender")
VERSAO = "5.2"


class ErroDeRender(RuntimeError):
    """o Blender nao entregou a imagem; a mensagem traz o fim do registro dele"""


def ambiente():
    e = dict(os.environ)
    pasta = os.path.join(os.path.dirname(BLENDER), "lib-extra")
    e["LD_LIBRARY_PATH"] = ":".join(x for x in (pasta, "/usr/lib/wsl/lib", e.get("LD_LIBRARY_PATH", "")) if x)
    return e


def confere_blender():
    if not os.path.exists(BLENDER):
        raise ErroDeRender(f"Blender nao encontrado em {BLENDER}. Ver capas/README.md, secao Instalacao.")
    v = subprocess.run([BLENDER, "-b", "--version"], capture_output=True, text=True, env=ambiente()).stdout.split("\n")[0]
    if f"Blender {VERSAO}" not in v:
        raise ErroDeRender(f"esperado Blender {VERSAO}, achado: {v}")
    return v


def grava_pacote(pasta, malhas, materiais, luzes, mundo, camera, saida, nevoa=None):
    """malhas: lista de (dados do item, dicionario de vetores)"""
    itens = []
    for i, (item, vetores) in enumerate(malhas):
        arq = f"malha{i:03d}.npz"
        np.savez(os.path.join(pasta, arq), **vetores)
        itens.append(dict(item, arquivo=arq))
    p = dict(malhas=itens, materiais=materiais, luzes=luzes, mundo=mundo, camera=camera, saida=saida, nevoa=nevoa)
    with open(os.path.join(pasta, "pacote.json"), "w", encoding="utf-8") as f:
        json.dump(p, f, ensure_ascii=False, indent=1)


def renderiza(guarda=None, limite=1800, **pacote):
    """devolve as camadas em luz linear e o que foi usado para render. guarda: pasta para deixar o pacote (depurar)"""
    pasta = guarda or tempfile.mkdtemp(prefix="capas-")
    os.makedirs(pasta, exist_ok=True)
    t0 = time.time()
    try:
        grava_pacote(pasta, **pacote)
        cmd = [BLENDER, "-b", "--factory-startup", "--python-exit-code", "3", "-P", os.path.join(AQUI, "cena_blender.py"), "--", pasta]
        r = subprocess.run(cmd, capture_output=True, text=True, env=ambiente(), timeout=limite)
        with open(os.path.join(pasta, "blender.log"), "w", encoding="utf-8") as f:
            f.write(r.stdout + r.stderr)
        fim = [x for x in r.stdout.splitlines() if x.startswith("CAPAS_OK")]
        if r.returncode or not fim:
            raise ErroDeRender("o Blender falhou:\n" + "\n".join((r.stdout + r.stderr).splitlines()[-25:]))
        with np.load(os.path.join(pasta, "camadas.npz")) as d:
            camadas = {k: d[k] for k in d}
        uso = fim[0].split(" ", 1)[1]
        log.info("render %s em %.0f s (%s)", camadas["cor"].shape[:2][::-1], time.time() - t0, uso)
        camadas["dispositivo"] = uso
        return camadas
    finally:
        if not guarda:
            shutil.rmtree(pasta, ignore_errors=True)
