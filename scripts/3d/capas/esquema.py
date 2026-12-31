"""O formato da cena de uma capa (`cena.json`) e a validacao dele.

Tudo que uma capa precisa esta aqui, com nome e tipo. Campo desconhecido, faltando ou fora do limite e erro
com o caminho do campo, antes de gastar um segundo de render.
"""
import json
from dataclasses import dataclass, field, fields
from typing import Optional

VERSAO = 1
LARGURA, ALTURA = 1080, 1920  # medidas em que os textos e as areas sao escritos; a saida e em 2x
FORMATOS = {
    # visto: parte da imagem que a vitrine mostra (y). seguro: onde texto e assunto podem ficar (x0, y0, x1, y1)
    "youtube": dict(visto=(150, 1770), seguro=(54, 200, 1026, 1720)),
    "tiktok": dict(visto=(240, 1680), seguro=(54, 290, 1010, 1630)),
}


class CenaInvalida(ValueError):
    pass


def _exige(ok, onde, texto):
    if not ok:
        raise CenaInvalida(f"{onde}: {texto}")


def _monta(classe, d, onde):
    _exige(isinstance(d, dict), onde, "precisa ser um objeto")
    nomes = {f.name for f in fields(classe)}
    sobra = set(d) - nomes
    _exige(not sobra, onde, f"campo desconhecido {sorted(sobra)}; aceitos: {sorted(nomes)}")
    try:
        x = classe(**d)
    except TypeError as e:
        raise CenaInvalida(f"{onde}: {e}") from None
    x.confere(onde)
    return x


def _numeros(v, n, onde):
    _exige(isinstance(v, (list, tuple)) and len(v) == n and all(isinstance(x, (int, float)) for x in v), onde, f"precisa de {n} numeros")


def _lugar(v, onde):
    """ponto do mundo [x,y,z] ou ancora: 'modelo.ponto' ou ['modelo.ponto', dx, dy, dz]"""
    if isinstance(v, str) or (isinstance(v, (list, tuple)) and v and isinstance(v[0], str)):
        nome = v if isinstance(v, str) else v[0]
        _exige("." in nome, onde, "ancora no formato 'modelo.ponto'")
        if not isinstance(v, str):
            _numeros(v[1:], 3, onde)
    else:
        _numeros(v, 3, onde)


def _hex(v, onde):
    _exige(isinstance(v, str) and len(v) == 7 and v[0] == "#", onde, "cor no formato '#rrggbb'")


@dataclass
class Modelo:
    id: str
    tipo: str
    pos: list = field(default_factory=lambda: [0, 0, 0])
    giro: float = 0.0
    inclina: list = field(default_factory=lambda: [0, 0])  # graus em x e em z, antes do giro
    escala: float = 1.0
    grupo: Optional[int] = None  # 0 personagem, 1 objeto central, 2 terceiro elemento: vira mascara
    parametros: dict = field(default_factory=dict)
    materiais: dict = field(default_factory=dict)  # ajustes por material, ex.: {"calcola": {"brasa": 2}}
    na_camera: bool = True
    faz_sombra: bool = True
    formatos: list = field(default_factory=lambda: list(FORMATOS))

    def confere(self, o):
        _numeros(self.pos, 3, o + ".pos")
        _exige(self.escala > 0, o + ".escala", "maior que zero")
        _exige(self.grupo in (None, 0, 1, 2), o + ".grupo", "0, 1, 2 ou vazio")
        _exige(all(f in FORMATOS for f in self.formatos), o + ".formatos", f"aceitos: {list(FORMATOS)}")


@dataclass
class Luz:
    id: str
    tipo: str
    pos: list
    cor: str
    forca: float
    alvo: object = field(default_factory=lambda: [0, 0, 0])
    tamanho: object = 1.0
    abertura: float = 60.0
    borda: float = 0.35
    so_em: Optional[list] = None
    na_nevoa: bool = True
    formatos: list = field(default_factory=lambda: list(FORMATOS))

    def confere(self, o):
        _exige(self.tipo in ("area", "ponto", "foco", "sol"), o + ".tipo", "area, ponto, foco ou sol")
        _lugar(self.pos, o + ".pos")
        _lugar(self.alvo, o + ".alvo")
        _hex(self.cor, o + ".cor")
        _exige(self.forca >= 0, o + ".forca", "nao pode ser negativa")
        if self.tipo == "area":
            _numeros(self.tamanho, 2, o + ".tamanho")


@dataclass
class Camera:
    olho: list
    alvo: object
    fov: float
    giro: float = 0.0
    abertura: float = 0.0
    foco: object = None
    desloca: list = field(default_factory=lambda: [0, 0])

    def confere(self, o):
        _numeros(self.olho, 3, o + ".olho")
        _lugar(self.alvo, o + ".alvo")
        _exige(5 <= self.fov <= 110, o + ".fov", "entre 5 e 110 graus")
        _exige(self.abertura == 0 or self.foco is not None, o + ".foco", "com abertura, dizer onde e o foco")


@dataclass
class Texto:
    texto: str
    fonte: str
    x: float
    y: float
    alinha: str = "centro"  # esquerda, centro, direita
    largura: float = 900
    altura: float = 200  # altura maxima da letra maiuscula, por linha
    linhas: int = 1  # maximo de linhas em que a quebra automatica pode dividir
    entrelinha: float = 1.12
    peso: Optional[float] = None
    eixos: dict = field(default_factory=dict)
    tracking: float = 0.0
    kerning: dict = field(default_factory=dict)
    giro: float = 0.0
    inclina: float = 0.0
    cor: str = "#fff4e2"
    cor2: Optional[str] = None
    contorno: float = 0.0
    cor_contorno: str = "#0a0608"
    extrusao: list = field(default_factory=lambda: [0, 0])
    cor_extrusao: str = "#3a0808"
    sombra: float = 0.0
    halo: Optional[str] = None
    halo_forca: float = 0.0
    textura: float = 0.0
    atras_de: list = field(default_factory=list)
    faixa: Optional[str] = None  # cor de uma tarja solida atras do texto
    papel: str = "principal"  # principal ou apoio: muda a exigencia de leitura

    def confere(self, o):
        _exige(self.texto.strip(), o + ".texto", "vazio")
        _exige(self.alinha in ("esquerda", "centro", "direita"), o + ".alinha", "esquerda, centro ou direita")
        _exige(1 <= self.linhas <= 3, o + ".linhas", "de 1 a 3")
        _exige(self.papel in ("principal", "apoio"), o + ".papel", "principal ou apoio")
        for c in (self.cor, self.cor2, self.cor_contorno, self.cor_extrusao, self.halo, self.faixa):
            if c is not None:
                _hex(c, o + ".cor")


@dataclass
class Revelacao:
    exposicao: float = 1.0
    brilho: float = 0.35
    contraste: float = 1.06
    saturacao: float = 1.06
    guarda_matiz: float = 0.6
    vinheta: float = 0.35
    centro: list = field(default_factory=lambda: [0.5, 0.45])
    sombras: Optional[str] = None
    luzes: Optional[str] = None
    tinge: float = 0.0
    nitidez: float = 0.5
    grao: float = 0.012

    def confere(self, o):
        _exige(0.05 <= self.exposicao <= 20, o + ".exposicao", "entre 0.05 e 20")


@dataclass
class Quebra:
    """a imagem quebrada em cubos de um lado de uma linha da tela (medidas em 1080x1920)"""
    de: list
    ate: list
    blocos: dict  # id do modelo -> tamanho do cubo
    lado: str = "esquerda"  # que lado fica quebrado, andando de `de` para `ate`
    distancia: object = 0.0  # da camera ate a linha de luz; 0: sem linha
    largura: float = 0.07
    cor: str = "#ffe6a8"
    forca: float = 12.0
    soltos: float = 0.05
    voo: float = 1.6

    def confere(self, o):
        _numeros(self.de, 2, o + ".de")
        _numeros(self.ate, 2, o + ".ate")
        _exige(list(self.de) != list(self.ate), o + ".ate", "igual a `de`")
        _exige(self.blocos and all(v > 0 for v in self.blocos.values()), o + ".blocos", "tamanho maior que zero para cada modelo")
        _exige(self.lado in ("esquerda", "direita"), o + ".lado", "esquerda ou direita")
        _hex(self.cor, o + ".cor")


@dataclass
class Formato:
    camera: Camera
    textos: list = field(default_factory=list)
    revelacao: Revelacao = field(default_factory=Revelacao)
    modelos: dict = field(default_factory=dict)  # ajustes por id, so neste formato
    luzes: dict = field(default_factory=dict)
    exigencias: dict = field(default_factory=dict)
    quebra: Optional[Quebra] = None

    def confere(self, o):
        _exige(len(self.textos) <= 3, o + ".textos", "no maximo 3 blocos")


@dataclass
class Cena:
    versao: int
    producao: str
    titulo: str
    motor: str
    conceito: str
    modelos: list
    luzes: list
    mundo: dict
    formatos: dict
    nevoa: Optional[dict] = None
    qualidade_3d: str = "video"  # video: boneco e materiais simples, como nos videos; media e alta: com textura e detalhe

    def confere(self, o):
        _exige(self.versao == VERSAO, o + ".versao", f"esta engine le a versao {VERSAO}")
        _exige(self.qualidade_3d in ("video", "media", "alta"), o + ".qualidade_3d", "video, media ou alta")
        ids = [m.id for m in self.modelos]
        _exige(len(ids) == len(set(ids)), o + ".modelos", "id repetido")
        _exige(set(self.formatos) <= set(FORMATOS) and self.formatos, o + ".formatos", f"aceitos: {list(FORMATOS)}")
        for n, f in self.formatos.items():
            for k in f.modelos:
                _exige(k in ids, f"{o}.formatos.{n}.modelos", f"modelo {k!r} nao existe")
            for k in (f.quebra.blocos if f.quebra else ()):
                _exige(k in ids, f"{o}.formatos.{n}.quebra.blocos", f"modelo {k!r} nao existe")
            for k in f.luzes:
                _exige(k in [x.id for x in self.luzes], f"{o}.formatos.{n}.luzes", f"luz {k!r} nao existe")
            for t in f.textos:
                for g in t.atras_de:
                    _exige(g in (0, 1, 2), f"{o}.formatos.{n}.textos", "atras_de usa os grupos 0, 1 e 2")


def _formato(d, onde):
    d = dict(d)
    d["camera"] = _monta(Camera, d.get("camera"), onde + ".camera")
    d["textos"] = [_monta(Texto, t, f"{onde}.textos[{i}]") for i, t in enumerate(d.get("textos", []))]
    d["revelacao"] = _monta(Revelacao, d.get("revelacao", {}), onde + ".revelacao")
    if d.get("quebra"):
        d["quebra"] = _monta(Quebra, d["quebra"], onde + ".quebra")
    return _monta(Formato, d, onde)


def de_dicionario(d):
    d = {k: v for k, v in d.items() if not k.startswith("_")}  # chaves com _ sao anotacoes de quem escreveu
    _exige(isinstance(d.get("modelos"), list) and isinstance(d.get("luzes"), list) and isinstance(d.get("formatos"), dict), "cena", "faltam modelos, luzes ou formatos")
    d["modelos"] = [_monta(Modelo, m, f"cena.modelos[{i}]") for i, m in enumerate(d["modelos"])]
    d["luzes"] = [_monta(Luz, x, f"cena.luzes[{i}]") for i, x in enumerate(d["luzes"])]
    d["formatos"] = {n: _formato(f, f"cena.formatos.{n}") for n, f in d["formatos"].items()}
    return _monta(Cena, d, "cena")


def le(arquivo):
    with open(arquivo, encoding="utf-8") as f:
        return de_dicionario(json.load(f))
