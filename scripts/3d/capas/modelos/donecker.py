"""O Donecker das capas: o MESMO boneco de don.py (juntas, proporcoes, cores e desenho do rosto), com acabamento de close.

O que muda em relacao ao video: olhos com volume, brilho e palpebra de verdade; sobrancelhas de pelo; juntas sem fresta;
capa lisa; material pelo nome. O modelo do video nao e alterado: este arquivo so le de don.py e de boneco.py.
"""
import math

import numpy as np

from . import motor_video as mv
from .malha import V, congelado, cor, esfera, grade, junta, lisa

VERSAO = 5
FONTES = ["don.py", "cabelo.py", "thumbs/boneco.py"]
# material de cada cor da paleta de don.py
MATERIAL = dict(skin="pele", scar="esmalte", straw="palha", straw2="palha", band="tecido", red="tecido", red2="tecido", arm="couro", arm2="metal", brz="metal", dark="couro",
                belt="couro", steel="metal", steel2="metal", gold="ouro", gold2="ouro", buck="metal", wood="couro", hair="cabelo", hairh="cabelo", blk="couro", white="esmalte", iris="esmalte", mouth="esmalte")


def _nomes(don, C):
    """material de cada triangulo, pela cor da paleta com que don.py o pintou. Cor desconhecida e erro, nunca palpite"""
    chaves = list(MATERIAL)
    pal = np.stack([don.P[k] for k in chaves]) + 1e-4
    d = np.abs(np.log(C + 1e-4)[:, None] - np.log(pal)[None])
    d = (d - d.mean(2, keepdims=True) * 0.6).__abs__().max(2)
    j = d.argmin(1)
    if d.min(1).max() > 0.45:
        raise ValueError("o boneco do video tem uma cor fora da paleta: atualizar MATERIAL em capas/modelos/donecker.py")
    return [MATERIAL[chaves[i]] for i in j]


# ---------- rosto: o desenho e as contas sao os de don.rosto(); aqui ele ganha volume
def _elipse(don, cx, cy, rx, ry, altura, n=56, m=14):
    a = np.linspace(0, 2 * math.pi, n + 1)
    r = np.linspace(0.0001, 1, m)[:, None]
    x, y = cx + r * rx * np.cos(a), cy + r * ry * np.sin(a)
    return grade(don.colado(np.stack([x, y], -1), altura(np.broadcast_to(r, x.shape), x, y))), r


def _faixa(don, cima, baixo, eps, linhas=8):
    """pele ou traco entre duas linhas. eps(k): altura da linha k (0 em cima, 1 embaixo)"""
    c, b = np.asarray(cima, float), np.asarray(baixo, float)
    k = np.linspace(0, 1, linhas)[:, None, None]
    P = c * (1 - k) + b * k
    return grade(don.colado(P, np.broadcast_to(eps(k[..., 0]), P.shape[:2])))


def _olho(don, e, s, pele, partes):
    x, y, z = s * 0.47, 8.02, e["olho"]
    rx, ry = 0.27 * z, 0.33 * z
    aberto = e["pal"] < 0.86
    bojo = lambda px, py: 0.045 + 0.075 * np.sqrt(np.maximum(0, 1 - np.minimum(1, ((px - x) / rx) ** 2 + ((py - y) / ry) ** 2)))
    if aberto:
        T, _ = _elipse(don, x, y, rx + 0.036, ry + 0.036, lambda r, a, b: np.full(a.shape, 0.040))
        partes.append(lisa(T, "esmalte", don.P["blk"]))
        T, _ = _elipse(don, x, y - 0.01, rx, ry, lambda r, a, b: bojo(a, b + 0.01))
        partes.append(lisa(T, "olho", don.P["white"] * 0.92))
        ix, iy = 0.165 * e["iris"], 0.23 * e["iris"]
        cx, cy = x + 0.045 - s * 0.03 + e["ox"] * 1.3, y - 0.02 + e["oy"] * 1.3
        T, _ = _elipse(don, cx, cy, ix, iy, lambda r, a, b: bojo(a, b) + 0.004)
        c = T - V(cx, cy, 0)
        r = np.hypot(c[..., 0] / ix, c[..., 1] / iy)[..., None]
        fundo = np.clip(0.5 - c[..., 1:2] / iy * 0.6, 0, 1)
        tom = don.P["iris"] * (0.55 + 1.9 * fundo) * np.where(r > 0.82, 0.30, 1.0)
        partes.append(lisa(T, "olho", tom))
        T, _ = _elipse(don, cx, cy + 0.02, ix * 0.55, iy * 0.6, lambda r, a, b: bojo(a, b) + 0.008)
        partes.append(lisa(T, "olho", don.P["blk"] * 0.5))
        for bx, by, br in ((-0.055, 0.115, 0.055), (0.055, -0.10, 0.026)):
            T, _ = _elipse(don, cx + bx * e["iris"], cy + by * e["iris"], br, br * 1.2, lambda r, a, b: bojo(a, b) + 0.012, 24, 5)
            partes.append(lisa(T, "brilho", V(1, 0.97, 0.92), luz=1.0))
    # palpebras: a mesma linha de don._olho, com mais pontos e grossura
    w = rx + 0.055
    q = np.linspace(-1, 1, 41) * w
    alto = y + ry * 1.05 - 2.0 * ry * min(1, e["pal"])
    fecha = e["pal"] > 0.8
    ln = np.stack([x + q, alto + s * q / w * e["inc"] * 0.30 * (1 - 0.6 * max(0, e["pal"] - 0.6) / 0.4) + 0.05 * (1 - (q / w) ** 2) * (1 - 2 * fecha)], -1)
    if e["pal"] > 0.03 or abs(e["inc"]) > 0.1:
        arco = np.stack([x + q, np.maximum(ln[:, 1], y + (ry + 0.075) * np.sqrt(np.maximum(0, 1 - (q / w) ** 2 * 0.93)))], -1)
        partes.append(lisa(_faixa(don, arco, ln, lambda k: 0.022 + 0.118 * np.sin(k * math.pi / 2) ** 0.8, 12), "pele", pele * 0.93))
        g = 0.040 * (1 - 0.55 * np.abs(q / w) ** 3)[:, None] * V(0, 1)
        partes.append(lisa(_faixa(don, ln + g, ln - g, lambda k: 0.140 + 0.016 * np.sin(k * math.pi), 6), "esmalte", don.P["blk"]))
    if e["baixo"] > 0.03 and aberto:
        g = np.stack([x + q, y - ry - 0.05 + 2 * ry * e["baixo"] + 0.06 * (1 - (q / w) ** 2)], -1)
        chao = np.stack([x + q, np.minimum(g[:, 1], y - (ry + 0.07) * np.sqrt(np.maximum(0, 1 - (q / w) ** 2 * 0.93)))], -1)
        partes.append(lisa(_faixa(don, g, chao, lambda k: 0.022 + 0.105 * np.cos(k * math.pi / 2) ** 0.8, 10), "pele", pele * 0.93))
        partes.append(lisa(_faixa(don, g + V(0, 0.012), g - V(0, 0.012), lambda k: np.full(k.shape, 0.132), 3), "esmalte", don.P["blk"]))
    return x, y


def _sobrancelha(don, x, y, s, ang, alt, tinta, sorteio):
    """o mesmo contorno de don.py, feito de pelos curtos sobre um fundo escuro"""
    an, by = s * ang, y + 0.37 + alt
    c, si = math.cos(an), math.sin(an)
    u = np.linspace(-1, 1, 41)
    cima, baixo = 0.075 + 0.030 * (1 - u ** 2) - 0.02 * np.abs(u) ** 4, -0.055 - 0.015 * (1 - u ** 2) + 0.05 * np.abs(u) ** 6
    poe = lambda a, b: np.stack([x + a * c - b * si, by + a * si + b * c], -1)
    partes = [lisa(_faixa(don, poe(u * 0.35, cima), poe(u * 0.35, baixo), lambda k: 0.030 + 0.075 * np.sin(k * math.pi) ** 0.6, 9), "cabelo", tinta)]
    fio = []
    for _ in range(90):
        a, k = sorteio.uniform(-0.98, 0.92), sorteio.uniform(0, 1)
        b = np.interp(a, u, baixo) * (1 - k) + np.interp(a, u, cima) * k
        p0, p1 = poe(a * 0.35, b), poe(a * 0.35 + 0.085 * s, b + sorteio.uniform(0.0, 0.028))
        t = np.linspace(0, 1, 5)[:, None]
        P = p0 * (1 - t) + p1 * t
        d = (p1 - p0) / np.linalg.norm(p1 - p0)
        l = V(-d[1], d[0]) * 0.010 * (1 - t ** 2)
        h = 0.105 + 0.012 * np.sin(t[:, 0] * math.pi)
        fio.append(grade(np.stack([don.colado(P - l, h - 0.02), don.colado(P, h), don.colado(P + l, h - 0.02)], 1)))
    partes.append(lisa(np.concatenate(fio), "cabelo", tinta * 1.5))
    return partes


def _boca(don, e, partes):
    ab = e["ab"]
    w = 0.27 * e["larg"] * (1 - 0.10 * ab)
    y0 = 7.43 + 0.05 * ab
    u = np.linspace(-1, 1, 41)
    k = 1 - u * u
    cv = y0 + 0.10 * e["sorr"] * (u * u - 0.35) + 0.05 * e["tor"] * u
    t = np.stack([u * w, cv + (0.012 + 0.07 * ab) * k ** 0.6], -1)
    b = np.stack([u * w, cv - (0.012 + 0.25 * ab) * k ** 0.6], -1)
    g = 0.024 * (1 - 0.6 * np.abs(u) ** 4)[:, None] * V(0, 1)
    partes.append(lisa(_faixa(don, t * V(1.1, 1) + g, b * V(1.1, 1) - g, lambda q: 0.026 + 0.016 * np.sin(q * math.pi), 6), "esmalte", don.P["blk"]))
    if ab > 0.10:
        partes.append(lisa(_faixa(don, t, b, lambda q: np.full(q.shape, 0.046), 6), "esmalte", don.P["mouth"]))
        d = np.stack([t[:, 0], np.maximum(t[:, 1] - min(0.075, 0.32 * ab), b[:, 1])], -1)
        partes.append(lisa(_faixa(don, t[4:-4], d[4:-4], lambda q: 0.050 + 0.014 * np.sin(q * math.pi), 6), "olho", don.P["white"] * 0.9))
        if ab > 0.32:
            l = np.stack([t[:, 0], np.minimum(t[:, 1], b[:, 1] + 0.09 * ab + 0.02)], -1)
            partes.append(lisa(_faixa(don, l[8:-8], b[8:-8], lambda q: 0.050 + 0.02 * np.sin(q * math.pi), 6), "olho", cor("#b8433c")))


def _rosto(don, boneco, e):
    """rosto na cabeca em repouso, ja no tamanho dela"""
    partes, sorteio = [], np.random.default_rng(8)
    tinta = boneco.negro(don.P["blk"][None])[0]
    for s, L in ((-1, "R"), (1, "L")):
        q = dict(e, pal=e.get("pal" + L, e["pal"]))
        x, y = _olho(don, q, s, don.P["skin"], partes)
        partes += _sobrancelha(don, x, y, s, e["ang" + L], e["alt" + L], tinta, sorteio)
    _boca(don, e, partes)
    m = junta(partes)
    m.tri = boneco.cabeca(m.tri)
    return m


# ---------- corpo
def _prende(m, W, j):
    A, b = W[j]
    m.tri = m.tri @ A.T + b
    m.normal = m.normal @ A.T
    return m


def _corpo(don, boneco, W, sem):
    """as pecas do video que continuam, junta por junta; cabelo, chapeu, cachecol, barba e maos voltam refeitos"""
    from luz import peca
    T0, C0, J0, E0 = don._c["b"]
    h0 = int(np.argmax(J0 == "hat"))
    sai = np.zeros(len(T0), bool)
    sai[h0 - boneco.triangulos_do_cabelo():h0] = True
    sai |= (J0 == "hat") | np.isin(J0, ["handL", "handR"]) | boneco.barba_antiga()
    sai |= (J0 == "spine") & (C0[:, 0] > 20 * C0[:, 1]) & (T0[:, :, 1].max(1) > 5.2)
    partes = []
    for j in don.J:
        i = (J0 == j) & ~sai
        if j in sem or not i.any():
            continue
        c = C0[i]
        nomes = np.array(_nomes(don, c))
        for n in sorted(set(nomes)):
            k = nomes == n
            tom = boneco.negro(c[k]) if n == "cabelo" else c[k]
            p = peca((T0[i][k], tom, E0[i][k]), tex="nada")
            partes.append(_prende(mv.de_peca(p, n), W, j))
    return partes


def _pecas_altas(don, boneco, W, sem):
    partes = []
    itens = [("head", boneco.cabelo_, "cabelo", "head"), ("head", boneco.barba_, "cabelo", "head"), ("hat", boneco.chapeu_, None, "hat"), ("spine", boneco.cachecol_, "tecido", "spine")]
    nome_da_textura = {boneco.TEX[k]: v for k, v in dict(palha="palha", tecido="tecido", nada="palha").items()}
    for onde, faz, mat, parte in itens:
        if parte in sem:
            continue
        X, c, loc, tx = faz()
        m = lisa(X, "x", c, loc, angulo=70)
        if mat:
            m.nomes = [mat]
        else:
            nomes = [nome_da_textura[int(t)] for t in tx]
            m.nomes = sorted(set(nomes))
            m.material = np.array([m.nomes.index(n) for n in nomes])
        partes.append(_prende(m, W, onde))
    return partes


def _maos(don, boneco, W, sem, escala):
    partes, pontos = [], {}
    for n, s in (("L", 1), ("R", -1)):
        if "hand" + n in sem:
            continue
        A, b = W["hand" + n]
        for X, N, c, tx, loc in boneco.mao_(s, W["maos"][n], escala):
            mat = "couro" if tx == boneco.TEX["couro"] else "esmalte" if tx == 0 else "pele"
            c = c / boneco.PELE_MAO if mat != "couro" else c
            partes.append(lisa(X @ A.T + b, mat, c, loc, normal=N @ A.T))
        X, c, e = boneco.placa_mao(s, W["maos"][n], escala)
        p = _acaba_placa(X, c, e)
        partes.append(_prende(p, W, "hand" + n))
        pontos["dedos" + n] = np.array(boneco.pontas_dedos(W, n, escala))
        pontos["ponta" + n] = pontos["dedos" + n][3]
    return partes, pontos


def _acaba_placa(X, c, e):
    from luz import peca
    return mv.de_peca(peca((X, c * 0.45, e)), "metal")


def _juntas(don, W, sem):
    """pano escuro por dentro de ombros, cotovelos, pulsos e pescoco: a pose forte nao abre mais fresta"""
    partes = []
    for n in "LR":
        for j, r in (("arm", 0.40), ("fore", 0.33), ("hand", 0.235)):
            if j + n not in sem:
                A, b = W[j + n]
                partes.append(esfera(A @ np.array(don.J[j + n][1], float) + b, r, "couro", don.P["dark"]))
    A, b = W["spine"]
    partes.append(esfera(A @ V(0, 6.45, 0) + b, (0.95, 0.40, 0.60), "couro", don.P["dark"]))
    return partes


def _capa(don, W, t, vento, recuo):
    """a mesma capa de don.cape, com a curva alisada e as pontas rasgadas mantidas"""
    from scipy.interpolate import RectBivariateSpline
    nx, ny = 14, 9
    T = don.cape(W, t, vento, recuo)[0].reshape(ny, nx, 2, 3, 3)
    g = np.zeros((ny + 1, nx + 1, 3))
    g[:-1, :-1], g[:-1, 1:], g[1:, 1:], g[1:, :-1] = T[:, :, 0, 0], T[:, :, 0, 1], T[:, :, 0, 2], T[:, :, 1, 2]
    i = np.arange(nx + 1)
    rasgo = np.where(i % 2 == 1, -0.35, 0.42) * (0.6 + don.JAG[:nx + 1])
    g[-1, :, 1] -= rasgo
    v, u = np.linspace(0, ny, 91), np.linspace(0, nx, 281)
    P = np.stack([RectBivariateSpline(np.arange(ny + 1), i, g[..., c], kx=3, ky=3)(v, u) for c in range(3)], -1)
    ponta = np.clip(v - (ny - 1), 0, 1)[:, None] ** 1.5
    P[..., 1] += np.interp(u, i, rasgo) * ponta + 0.10 * ponta * np.random.default_rng(2).normal(size=len(u)).cumsum() * 0.12
    P[..., 2] += 0.05 * np.sin(u * 2.3 + v[:, None] * 0.35) * (v[:, None] / ny)
    P[..., 1] = np.maximum(P[..., 1], 0.05)
    loc = grade(np.stack([np.broadcast_to(u * 0.2, P.shape[:2]), np.broadcast_to(v[:, None] * 0.6, P.shape[:2]), np.zeros(P.shape[:2])], -1))
    return lisa(grade(P), "tecido", don.P["red"] * 0.80, loc, angulo=80)


def monta(motor, pose, face, maos=None, pulso=None, hand=None, vento=0.3, recuo=0.0, t=0.7, sem=(), mao_k=1.0, toca=None, simples=False):
    """simples: a malha do proprio video, sem o acabamento de close.
    pose e juntas: os mesmos nomes de don.py. face: nome da expressao ou [nome, {ajustes}].
    toca: lista de {'mao','ponto','dedo','palma'}: leva a ponta do indicador ao ponto (no espaco do boneco);
    com 'barra' (direcao) no lugar de 'palma', a mao segura um cabo que passa pelo ponto"""
    pronto = dict(pose=pose, face=face, maos=maos, pulso=pulso, hand=hand, vento=vento, recuo=recuo, t=t, sem=list(sem), mao_k=mao_k, toca=toca, fonte=mv.assinatura(motor, FONTES))
    if simples:
        pronto["simples"] = 2
    return congelado("donecker", VERSAO, pronto, lambda: _faz(motor, pose, face, maos or {}, pulso or {}, hand or [], vento, recuo, t, tuple(sem), mao_k, toca, simples))


def _faz(motor, pose, face, maos, pulso, hand, vento, recuo, t, sem, mao_k, toca, simples=False):
    mv.abre(motor)
    import boneco
    import don
    e = don.expr(face) if isinstance(face, str) else don.expr(face[0], **face[1])
    maos, pulso, hand = dict(maos), dict(pulso), [tuple(h) for h in hand]
    for q in toca or ():
        import presentes
        n = q["mao"]
        if "barra" in q:  # fecha a mao em volta de um cabo ou grade com esta direcao
            from gigantes import cabo
            dedo, palma = cabo(n, tuple(q["barra"]), tuple(q["dedo"]))
            jeito, folga, modo = q.get("pose", "segurar"), q.get("folga", 0.17), "palma"
        else:
            dedo, palma, jeito, folga, modo = tuple(q["dedo"]), tuple(q["palma"]), q.get("pose", "apontar"), 0.1, "ponta"
        h, p = presentes.toca(pose, q["ponto"], n=n, dedo=dedo, palma_=palma, pose_mao=jeito, modo=modo, folga=folga)
        hand.append(h)
        pulso[n], maos[n] = p, jeito
    T, tom, _, W = don.posed(pose, e, t=t, wind=vento, back=recuo, hand=tuple(hand) or None, maos=maos or None, pulso=pulso, fala=False, sem=sem if simples else ())
    W["mao_k"] = mao_k
    if simples:
        W["mao_k"] = mao_k = 1.0
        partes = [lisa(T, "liso", tom, angulo=0)]
        pontos = {"dedos" + n: np.array(boneco.pontas_dedos(W, n, 1.0)) for n in "LR" if "hand" + n not in sem}
        pontos.update({"ponta" + n[-1]: pontos[n][3] for n in list(pontos)})
        return _com_pontos(partes, pontos, W)
    partes = _corpo(don, boneco, W, sem) + _pecas_altas(don, boneco, W, sem) + _juntas(don, W, sem)
    m, pontos = _maos(don, boneco, W, sem, mao_k)
    partes += m
    if "head" not in sem:
        partes.append(_prende(_rosto(don, boneco, e), W, "head"))
    if "cape" not in sem:
        partes.append(_capa(don, W, t, vento, recuo))
    return _com_pontos(partes, pontos, W)


def _com_pontos(partes, pontos, W):
    A, b = W["head"]
    na = lambda *p: A @ V(*p) + b
    pontos.update(rosto=na(0, 8.15, 1.1), caixa_rosto=np.array([na(*p) for p in ((-1.15, 8.75, 0.9), (1.15, 8.75, 0.9), (-1.0, 7.0, 0.9), (1.0, 7.0, 0.9))]),
                  olhos=np.array([na(-0.54, 8.17, 1.3), na(0.54, 8.17, 1.3)]), topo=na(0, 10.6, -0.3), aba=np.array([na(-2.5, 8.9, 0), na(2.5, 8.9, 0)]))
    r = junta(partes)
    r.pontos = pontos
    return r
