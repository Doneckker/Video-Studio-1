"""Direcao de arte: le a interpretacao do roteiro e as propostas, compara e diz qual vai para a cena.

Quem interpreta o roteiro e da as notas e quem dirige a capa (pessoa ou IA). Este modulo nao inventa ideia nenhuma:
ele cobra que a interpretacao esteja completa, faz a conta das notas e desconta o que repete as ultimas capas.
"""
import json

BRIEFING = ("gancho", "acontecimento", "elemento_visual", "emocao", "protagonista", "objeto_central", "contexto", "proibidos", "spoilers", "deve_ficar_claro", "deve_ficar_misterioso")
CONCEITO = ("id", "familia", "ideia", "protagonista_visual", "secundarios", "composicao", "camera", "escala", "iluminacao", "paleta", "profundidade", "atmosfera", "ponto_focal", "texto", "relacao_texto_imagem", "expressao", "notas")
PESOS = {"impacto": 1.4, "curiosidade": 1.4, "clareza": 1.3, "fidelidade": 1.2, "legibilidade": 1.1, "originalidade": 0.9, "viabilidade": 0.7}
REPETE = {"familia": 0.8, "lugar_do_texto": 0.3, "expressao": 0.3}  # desconto por capa recente igual
MINIMO_DE_PROPOSTAS = 3


class DirecaoIncompleta(ValueError):
    pass


def _le(arquivo):
    with open(arquivo, encoding="utf-8") as f:
        return json.load(f)


def confere_briefing(b):
    falta = [k for k in BRIEFING if b.get(k) in (None, "")]
    if falta:
        raise DirecaoIncompleta(f"briefing sem {falta}")
    return b


def confere_conceitos(C):
    if len(C) < MINIMO_DE_PROPOSTAS:
        raise DirecaoIncompleta(f"so {len(C)} propostas; o minimo e {MINIMO_DE_PROPOSTAS}")
    ids = [c.get("id") for c in C]
    if len(set(ids)) != len(ids):
        raise DirecaoIncompleta("proposta com id repetido")
    for c in C:
        falta = [k for k in CONCEITO if k not in c]
        if falta:
            raise DirecaoIncompleta(f"proposta {c.get('id')!r} sem {falta}")
        if set(c["notas"]) != set(PESOS) or not all(0 <= n <= 10 for n in c["notas"].values()):
            raise DirecaoIncompleta(f"proposta {c['id']!r}: notas de 0 a 10 para {sorted(PESOS)}")
    return C


def nota(conceito, historico=()):
    base = sum(conceito["notas"][k] * p for k, p in PESOS.items()) / sum(PESOS.values())
    desconto = sum(v / (i + 1) for i, h in enumerate(list(historico)[::-1][:4]) for k, v in REPETE.items() if conceito.get(k) and conceito.get(k) == h.get(k))
    return round(base - desconto, 2)


def compara(conceitos, historico=()):
    """[(nota, conceito)] da melhor para a pior; reprovada no esboco sai da disputa"""
    vivos = [c for c in confere_conceitos(conceitos) if not c.get("reprovada")]
    if not vivos:
        raise DirecaoIncompleta("todas as propostas foram reprovadas")
    return sorted(((nota(c, historico), c) for c in vivos), key=lambda x: -x[0])


def dirige(pasta, arquivo_historico, cena):
    """confere a direcao da producao e se a cena monta a proposta vencedora"""
    confere_briefing(_le(f"{pasta}/briefing.json"))
    H = [h for h in _le(arquivo_historico) if h["producao"] != cena.producao]
    r = compara(_le(f"{pasta}/conceitos.json"), H)
    if r[0][1]["id"] != cena.conceito:
        raise DirecaoIncompleta(f"a cena monta {cena.conceito!r}, mas a proposta mais bem avaliada e {r[0][1]['id']!r}")
    return r
