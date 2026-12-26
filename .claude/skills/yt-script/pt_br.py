"""pt_br.py - pacote de português do Brasil para hookscore.py, title.py e swipe.py.

Adaptação do canal Além da Fogueira; não existe na skill original. Aqui ficam só as listas de
palavras e as mensagens. Os pesos continuam em hookscore.py e title.py, iguais nos dois idiomas; só
as faixas (CUTS) mudam. Os padrões das 21 fórmulas em português estão em hooks.json, no campo "match_pt".

O idioma é detectado frase por frase; --lang pt ou --lang en força um deles.
"""
import re, unicodedata

I = re.I
INICIO = r"(?:^|[.!?…:]\s+)"          # começo de frase

# Os roteiros escrevem números por extenso por causa da narração: "cem vezes", "duas horas".
# "um" e "uma" ficam de fora porque quase sempre são artigo.
_EXTENSO = (r"(?:dois|duas|três|quatro|cinco|seis|sete|oito|nove|dez|onze|doze|treze|quatorze|catorze|"
            r"quinze|dezesseis|dezessete|dezoito|dezenove|vinte|trinta|quarenta|cinquenta|sessenta|"
            r"setenta|oitenta|noventa|cem|cento|(?:duz|trez|quinh)ent[oa]s|"
            r"(?:quatro|seis|sete|oito|nove)cent[oa]s|mil|milhão|milhões|bilhão|bilhões)")
_NUMERO = (rf"(?:\b\d+(?:[.,]\d+)*(?:\s(?:mil|milhão|milhões|bilhão|bilhões)\b)?"
           rf"|\b{_EXTENSO}(?:\s(?:e\s)?{_EXTENSO})*\b)")

CONCRETE = re.compile(rf"(?:R\$\s?)?{_NUMERO}(?:\s?%|x\b)?", I)

YOU = re.compile(r"\b(?:vocês?|cê|te|ti|contigo|teus?|tuas?|seus?|suas?|presta\s+atenção)\b|"
                 + INICIO + r"(?:olha|imagin[ae]|repar[ae]|pens[ae]|sabe|já\s+(?:parou|pensou|reparou|percebeu))\b", I)

STAKE = re.compile(r"\b(?:perd(?:e|em|er|eu|i|endo|id[oa]s?)|perca|desperdi[cç]\w*|desist\w*|"
                   r"falh(?:a|ar|ou|ei|aram)|fracass\w*|quebr(?:a|ar|ou|ad[oa])|cust(?:a|am|ar|ou)|"
                   r"riscos?|arrisc\w*|antes|par(?:ar|e|em|ei|ou)|nunca|jamais|morr\w+|mort[oae]s?|"
                   r"derrotas?)\b", I)

CURIOSITY = re.compile(r"\b(?:por\s+qu[eê]|porquê|o\s+qu[eê]|qual|quais|antes|até|mas|só\s+que|porém|"
                       r"ninguém|quase|exceto|motivo|razão|na\s+verdade)\b|"
                       + INICIO + r"como\b|"
                       r"\b(?:é|foi|era|sei|sabe\w*|descobr\w*|entend\w*|mostr\w*|explic\w*|ver|veja)\s+como\b", I)

# a frase que já se responde fecha a curiosidade
CLOSED = re.compile(r"\b(?:porque|por\s+isso|ou\s+seja|de\s+modo\s+que)\b|(?<=[a-zà-ú]\s)pra\s+que\b", I)

_ENCHE = re.compile(r"\b(?:basicamente|literalmente|simplesmente|realmente|muito|tipo|né|então|galera|"
                    r"pessoal|bem-vind[oa]s?|hoje|vídeos?|inscrev\w*|canal|sininho|like)\b|"
                    r"(?:^|[.!?…,:]\s+)(?:fala|oi|olá|salve|e\s+aí|gente)\b", I)

_VAGO = (r"incríve(?:l|is)|insan[oa]s?|absurd[oa]s?|louc[oa]s?|loucura|enormes?|gigantesc[oa]s?|"
         r"melhor(?:es)?|segredos?|secret[oa]s?|poderos[oa]s?|definitiv[oa]s?|revolucionári[oa]s?|"
         r"inacreditáve(?:l|is)|sensaciona(?:l|is)|surrea(?:l|is)|imperdíve(?:l|is)|chocantes?|bizarr[oa]s?")
VAGUE = re.compile(rf"\b(?:{_VAGO})\b", I)
VAGUE_TITLE = re.compile(rf"\b(?:{_VAGO}|épic[oa]s?|perfeit[oa]s?|complet[oa]s?|tudo)\b", I)

STOP = set("o a os as um uma uns umas de do da dos das em no na nos nas num numa por pelo pela pra pro "
           "pras pros para com sem e ou é são foi era que se como quando quem qual ao aos à às eu meu "
           "minha você vocês seu sua seus suas isso isto esse essa este esta aquele aquela ele ela".split())

# siglas de jogo não são grito nem ênfase; são nomes
SIGLAS = set("GTA RPG FPS DLC NPC MMO MMORPG PVP PVE HUD PC PS1 PS2 PS3 PS4 PS5 PSP VR IA CEO "
             "II III IV VI VII VIII IX XI XII XIII XIV XV XVI".split())

def words(t):
    return re.findall(r"\d+(?:[.,]\d+)*%?|[^\W\d_]+(?:[-'’][^\W\d_]+)*", t.lower())

def fold(w):
    """sem acento, para comparar LICAO com lição"""
    return "".join(c for c in unicodedata.normalize("NFD", w) if unicodedata.category(c) != "Mn")

def vague(t):  return len(VAGUE.findall(t))
def filler(t): return len(_ENCHE.findall(t))

def names(t):
    """Palavras que parecem nome próprio: maiúscula fora do começo da frase, ou sigla de jogo."""
    toks = [(x, re.sub(r"^\W+|\W+$", "", x)) for x in t.split()]
    longas = [w for _, w in toks if len(w) > 3]
    if len(longas) >= 4 and sum(w[0].isupper() for w in longas) > 0.7 * len(longas):
        return []                       # Título Com Toda Palavra Em Maiúscula: não dá para saber
    out, inicio = [], True
    for bruto, w in toks:
        if w and (w in SIGLAS or (not inicio and w[0].isupper() and not (len(w) > 3 and w.isupper()))):
            out.append(w)
        if w or bruto in "—–-": inicio = bool(re.search(r"[.!?…:—–-][\"'”’)]*$", bruto))
    return out

def pattern(p): return p.replace("{N}", _NUMERO)

# --- detecção -------------------------------------------------------------------------------------
_PT = set("o os que de da dos das em na nos nas um uma não é você vocês com pra pro por isso esse essa "
          "esses essas este esta ele ela eles elas foi era são está tá se mais mas seu sua eu meu minha "
          "quem como quando muito tudo todo toda nada ninguém nunca já só aí então jogo jogos ao aos num "
          "numa pelo pela até também virou sem".split())
_EN = set("the is are was were you your i my we our they he she it its this that these those of and to "
          "in on with at by from not but how why what when who which if just here there will would can "
          "did does have has had nobody everyone never every".split())
# "God of War", "Shadow of the Colossus": nome de jogo em inglês não faz a frase ser inglesa
_NOME_EN = re.compile(r"\b(?:The\s+)?[A-Z]\w*(?:\s+(?:of|the|and|in|to))+\s+[A-Z]\w*")

def is_pt(t):
    pt = sum(w in _PT for w in words(t))
    en = sum(w in _EN for w in re.findall(r"[a-z]+", _NOME_EN.sub(" ", t).lower()))
    return pt >= en if pt else bool(not en and re.search(r"[ãõçáéíóúâêô]", t, I))

# --- textos do relatório --------------------------------------------------------------------------
CODE, MATCH, NAME = "pt", "match_pt", "name_pt"
LABELS = {"SPECIFICITY": "ESPECÍFICO", "ADDRESS": "FALA COM VOCÊ", "STAKES": "RISCO",
          "CURIOSITY": "CURIOSIDADE", "BREVITY": "TAMANHO"}
BANDS = {"STRONG": "FORTE", "WORKABLE": "DÁ PRA USAR", "WEAK": "FRACO"}
# A régua em inglês (72 e 55) chama de fraco quase todo exemplo da própria skill. Esta saiu da medição
# em português: 8 ganchos ruins de propósito ficaram de 21 a 33; os 21 exemplos, de 33 a 64; e 7 ganchos
# do canal, de 39 a 50. Amostra pequena e sem relação medida com visualizações.
CUTS = (50, 36)
FIX = {
 "SPECIFICITY": "troque um adjetivo por um número, um nome ou uma data",
 "ADDRESS": "diga 'você' nas seis primeiras palavras",
 "STAKES": "diga o que a pessoa perde, ou o que está em jogo na história",
 "CURIOSITY": "corte a metade da frase que já entrega a resposta",
 "BREVITY": "de 9 a 24 palavras. Leia em voz alta e pare onde faltar ar",
}
TEXT = {"verdict": "NOTA", "formula": "fórmula", "weakest": "mais fraco", "winner": "melhor",
        "none": "nenhuma fórmula reconhecida; costuma ser resumo, não gancho",
        "unclassified": "Sem fórmula"}
