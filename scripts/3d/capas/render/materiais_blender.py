"""Materiais da engine de capas, em nos do Blender. Roda DENTRO do Blender.

Cada malha diz o nome do material de cada face: nada aqui e adivinhado pela cor.
Atributos que as malhas trazem: `cor` (cor base, linear), `loc` (ponto parado da textura) e, em alguns
modelos, `dado` (3 numeros livres; na calcola: distancia ate a bolinha, altura no pano e costura).
"""
import bpy

# aspereza, metal, relevo (tamanho, forca) e extras de cada material de uso geral
RECEITAS = {
    "padrao": dict(aspereza=0.62),
    "pele": dict(aspereza=0.46, sss=0.22, relevo=(60.0, 0.03)),
    "palha": dict(aspereza=0.62, trama="palha", brilho_pano=0.15),
    "tecido": dict(aspereza=0.88, trama="tecido", brilho_pano=0.12),
    "couro": dict(aspereza=0.50, relevo=(16.0, 0.22), mancha=0.35),
    "metal": dict(aspereza=0.36, metal=0.80, relevo=(9.0, 0.10), mancha=0.45, gasto=0.7),
    "ferro": dict(aspereza=0.48, metal=0.92, relevo=(7.0, 0.28), mancha=0.6, gasto=0.8),
    "ouro": dict(aspereza=0.30, metal=0.75, tinge=(1.25, 0.92, 0.75), relevo=(14.0, 0.05), mancha=0.2),
    "cabelo": dict(aspereza=0.40, trama="fios"),
    "pedra": dict(aspereza=0.88, relevo=(1.6, 0.55), mancha=0.55, gasto=0.45),
    "liso": dict(aspereza=0.72),
    "bloco": dict(aspereza=0.55, relevo=(5.0, 0.04)),
    "barro": dict(aspereza=0.95, relevo=(2.6, 0.8), mancha=0.5),
    "olho": dict(aspereza=0.22, verniz=1.0),
    "esmalte": dict(aspereza=0.35, verniz=0.4),
    "cetim": dict(aspereza=0.34, brilho_pano=0.6, relevo=(5.0, 0.05)),
    "folha": dict(aspereza=0.8, translucido=0.35),
}


class Nos:
    """atalhos para montar uma arvore de nos sem repetir codigo"""

    def __init__(self, nome):
        self.mat = bpy.data.materials.new(nome)
        self.mat.use_nodes = True
        self.arv = self.mat.node_tree
        self.arv.nodes.clear()

    def no(self, tipo, entradas=None, **props):
        n = self.arv.nodes.new(tipo)
        for k, v in props.items():
            setattr(n, k, v)
        for k, v in (entradas or {}).items():
            self.liga(v, n.inputs[k])
        return n

    def liga(self, v, entrada):
        """v pode ser um numero, uma cor ou a saida de outro no"""
        if isinstance(v, bpy.types.NodeSocket):
            self.arv.links.new(v, entrada)
        else:
            entrada.default_value = v

    def atributo(self, nome, saida="Vector", tipo="GEOMETRY"):
        return self.no("ShaderNodeAttribute", attribute_name=nome, attribute_type=tipo).outputs[saida]

    def conta(self, op, a, b=0.0, limita=False):
        n = self.no("ShaderNodeMath", {0: a, 1: b}, operation=op)
        n.use_clamp = limita
        return n.outputs[0]

    def faixa(self, v, a, b, c=0.0, d=1.0, suave=True):
        n = self.no("ShaderNodeMapRange", {0: v, 1: a, 2: b, 3: c, 4: d}, clamp=True)
        if suave:
            n.interpolation_type = "SMOOTHSTEP"
        return n.outputs[0]

    def mistura(self, k, a, b, modo="MIX"):
        n = self.no("ShaderNodeMix", data_type="RGBA", blend_type=modo)
        self.liga(k, n.inputs[0])
        self.liga(a, n.inputs[6])
        self.liga(b, n.inputs[7])
        return n.outputs[2]

    def ruido(self, onde, escala, detalhe=4.0, aspereza=0.55, estica=None):
        if estica:
            onde = self.no("ShaderNodeVectorMath", {0: onde, 1: estica}, operation="MULTIPLY").outputs[0]
        return self.no("ShaderNodeTexNoise", {"Vector": onde, "Scale": escala, "Detail": detalhe, "Roughness": aspereza}).outputs[0]

    def relevo(self, altura, forca, distancia=0.05, normal=None):
        n = self.no("ShaderNodeBump", {"Height": altura, "Strength": forca, "Distance": distancia})
        if normal is not None:
            self.liga(normal, n.inputs["Normal"])
        return n.outputs[0]

    def fecha(self, shader):
        """saida final e a mascara do grupo, usada na conferencia e no texto atras do personagem"""
        s = self.no("ShaderNodeOutputMaterial")
        self.arv.links.new(shader, s.inputs["Surface"])
        a = self.no("ShaderNodeOutputAOV", aov_name="mascara")
        self.liga(self.atributo("mascara", "Color", "OBJECT"), a.inputs["Color"])
        return self.mat


def _principled(n, cor, aspereza, normal, r):
    e = {"Base Color": cor, "Roughness": aspereza, "Metallic": r.get("metal", 0.0)}
    p = n.no("ShaderNodeBsdfPrincipled", e)
    if normal is not None:
        n.liga(normal, p.inputs["Normal"])
    if r.get("sss"):
        p.inputs["Subsurface Weight"].default_value = r["sss"]
        p.inputs["Subsurface Radius"].default_value = (1.0, 0.32, 0.16)
        p.inputs["Subsurface Scale"].default_value = 0.14
    if r.get("verniz"):
        p.inputs["Coat Weight"].default_value = r["verniz"]
        p.inputs["Coat Roughness"].default_value = 0.04
    if r.get("brilho_pano"):
        p.inputs["Sheen Weight"].default_value = r["brilho_pano"]
        p.inputs["Sheen Roughness"].default_value = 0.45
    if r.get("aniso"):
        p.inputs["Anisotropic"].default_value = r["aniso"]
    return p


def _trama(n, tipo, loc):
    """altura do relevo e variacao de tom dos materiais tecidos ou com fios"""
    if tipo == "fios":
        h = n.ruido(loc, 1.0, 3.0, 0.6, estica=(34.0, 0.9, 11.0))
        return h, h, 0.55, 0.030
    if tipo == "palha":
        a = n.no("ShaderNodeTexWave", {"Vector": loc, "Scale": 5.5, "Distortion": 1.2, "Detail": 2.0}, bands_direction="Y").outputs[1]
        b = n.ruido(loc, 1.0, 3.0, 0.6, estica=(5.0, 34.0, 5.0))
        h = n.conta("ADD", n.conta("MULTIPLY", a, 0.6), n.conta("MULTIPLY", b, 0.7))
        return h, h, 0.50, 0.028
    a = n.no("ShaderNodeTexWave", {"Vector": loc, "Scale": 14.0, "Distortion": 0.6}, bands_direction="X").outputs[1]
    b = n.no("ShaderNodeTexWave", {"Vector": loc, "Scale": 14.0, "Distortion": 0.6}, bands_direction="Y").outputs[1]
    h = n.conta("MULTIPLY", a, b)
    return h, n.ruido(loc, 1.4, 4.0), 0.22, 0.012


def geral(nome, receita, ajuste=None):
    r = dict(receita)
    r.update(ajuste or {})
    n = Nos(nome)
    loc = n.atributo("loc")
    cor = n.atributo("cor", "Color")
    asp = r["aspereza"]
    normal = None
    if r.get("tinge"):
        cor = n.mistura(1.0, cor, (*r["tinge"], 1.0), "MULTIPLY")
    if r.get("trama"):
        altura, tom, forca, dist = _trama(n, r["trama"], loc)
        cor = n.mistura(1.0, cor, n.mistura(n.faixa(tom, 0.25, 0.8), (0.55, 0.52, 0.50, 1), (1.18, 1.16, 1.12, 1)), "MULTIPLY")
        normal = n.relevo(altura, forca, dist)
    if r.get("relevo"):
        escala, forca = r["relevo"]
        normal = n.relevo(n.ruido(loc, escala, 6.0, 0.6), forca, 0.10, normal)
    if r.get("mancha"):
        m = n.ruido(loc, 1.1, 6.0, 0.62)
        k = r["mancha"]
        cor = n.mistura(1.0, cor, n.mistura(n.faixa(m, 0.32, 0.68), (1 - k, 1 - k, 1 - k, 1), (1 + k * 0.45,) * 3 + (1,)), "MULTIPLY")
        asp = n.faixa(m, 0.3, 0.7, min(1.0, asp * 1.35), asp * 0.8)
    if r.get("gasto"):
        ponta = n.no("ShaderNodeNewGeometry").outputs["Pointiness"]
        cor = n.mistura(n.conta("MULTIPLY", n.faixa(ponta, 0.515, 0.60), r["gasto"], True), cor, n.mistura(0.55, cor, (0.85, 0.80, 0.74, 1)))
    p = _principled(n, cor, asp, normal, r)
    saida = p.outputs[0]
    if r.get("translucido"):
        t = n.no("ShaderNodeBsdfTranslucent", {"Color": cor}).outputs[0]
        saida = n.no("ShaderNodeMixShader", {0: r["translucido"], 1: saida, 2: t}).outputs[0]
    return n.fecha(saida)


def brilho(nome, ajuste=None):
    """superficie que emite luz de verdade: ilumina o que esta em volta. A forca vem do atributo `luz`"""
    a = dict(forca=1.0)
    a.update(ajuste or {})
    n = Nos(nome)
    f = n.conta("MULTIPLY", n.atributo("luz", "Fac"), a["forca"])
    return n.fecha(n.no("ShaderNodeEmission", {"Color": n.atributo("cor", "Color"), "Strength": f}).outputs[0])


def calcola(nome, ajuste=None):
    """algodao antigo com bolinhas estampadas. O pano deixa passar luz: acesa por dentro, ela brilha pelo tecido"""
    a = dict(pano=(0.80, 0.74, 0.64), bola=(0.56, 0.010, 0.018), passa=0.30, amarelado=0.35, brasa=0.0)
    a.update(ajuste or {})
    n = Nos(nome)
    loc = n.atributo("loc")
    sep = n.no("ShaderNodeSeparateXYZ", {0: n.atributo("dado")})
    dist, alto, costura = sep.outputs[0], sep.outputs[1], sep.outputs[2]
    borda = n.conta("ADD", dist, n.conta("MULTIPLY", n.conta("SUBTRACT", n.ruido(loc, 9.0, 3.0), 0.5), 0.028))
    bola = n.faixa(borda, 0.995, 1.025, 1.0, 0.0)
    velho = n.faixa(n.ruido(loc, 1.3, 6.0, 0.62), 0.42, 0.72)
    pano = n.mistura(n.conta("MULTIPLY", velho, a["amarelado"]), (*a["pano"], 1), (0.60, 0.45, 0.28, 1))
    tinta = n.mistura(n.faixa(n.ruido(loc, 7.0, 4.0), 0.35, 0.75), (*a["bola"], 1), (*[c * 1.5 for c in a["bola"]], 1))
    cor = n.mistura(bola, pano, tinta)
    cor = n.mistura(n.conta("MULTIPLY", costura, 0.55), cor, (0.42, 0.30, 0.20, 1))
    fio_x = n.no("ShaderNodeTexWave", {"Vector": loc, "Scale": 17.0, "Distortion": 0.5}, bands_direction="X").outputs[1]
    fio_y = n.no("ShaderNodeTexWave", {"Vector": loc, "Scale": 17.0, "Distortion": 0.5}, bands_direction="Y").outputs[1]
    nor = n.relevo(n.conta("MULTIPLY", fio_x, fio_y), 0.16, 0.012)
    nor = n.relevo(n.ruido(loc, 2.2, 5.0, 0.55), 0.30, 0.10, nor)
    p = _principled(n, cor, 0.86, nor, dict(brilho_pano=0.35))
    t = n.no("ShaderNodeBsdfTranslucent", {"Color": n.mistura(bola, (0.86, 0.60, 0.46, 1), (0.95, 0.03, 0.03, 1)), "Normal": nor})
    s = n.no("ShaderNodeMixShader", {0: a["passa"], 1: p.outputs[0], 2: t.outputs[0]}).outputs[0]
    if a["brasa"]:
        e = n.no("ShaderNodeEmission", {"Color": (1.0, 0.030, 0.018, 1), "Strength": n.conta("MULTIPLY", bola, a["brasa"])})
        s = n.no("ShaderNodeAddShader", {0: s, 1: e.outputs[0]}).outputs[0]
    return n.fecha(s)


def cria(nome, tipo, ajuste=None):
    if tipo == "brilho":
        return brilho(nome, ajuste)
    if tipo == "calcola":
        return calcola(nome, ajuste)
    if tipo not in RECEITAS:
        raise KeyError(f"material desconhecido: {tipo}")
    return geral(nome, RECEITAS[tipo], ajuste)
