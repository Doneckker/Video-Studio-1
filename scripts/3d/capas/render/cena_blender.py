"""Monta e renderiza um pacote de cena no Cycles. Roda DENTRO do Blender, chamado por ponte.py:

    blender -b --factory-startup -P cena_blender.py -- <pasta do pacote>

O pacote e uma pasta com `pacote.json` e as malhas em .npz. A saida e `camadas.npz` (luz linear), com
cor, fundura e mascaras. Os eixos do estudio (y para cima, z para a camera) viram os do Blender aqui, e so aqui.
"""
import json
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Matrix, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import materiais_blender as mb  # noqa: E402


def eixo(p):
    p = np.asarray(p, float)
    return np.stack([p[..., 0], -p[..., 2], p[..., 1]], -1)


def limpa():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def escolhe_placa(pedido):
    """usa a placa quando ela existe; devolve o nome do que foi usado, para o registro"""
    c = bpy.context.scene.cycles
    if pedido != "CPU":
        pref = bpy.context.preferences.addons["cycles"].preferences
        for tipo in ("OPTIX", "CUDA"):
            try:
                pref.compute_device_type = tipo
                pref.refresh_devices()
            except TypeError:
                continue
            achados = [d for d in pref.devices if d.type == tipo]
            if achados:
                for d in pref.devices:
                    d.use = d.type == tipo
                c.device = "GPU"
                return f"{tipo}: {achados[0].name}"
    c.device = "CPU"
    return "CPU"


def malha(item, pasta, mats):
    d = np.load(os.path.join(pasta, item["arquivo"]))
    pts, faces = eixo(d["pontos"]), d["faces"]
    me = bpy.data.meshes.new(item["id"])
    me.vertices.add(len(pts))
    me.vertices.foreach_set("co", pts.astype(np.float32).ravel())
    me.loops.add(faces.size)
    me.loops.foreach_set("vertex_index", faces.astype(np.int32).ravel())
    me.polygons.add(len(faces))
    me.polygons.foreach_set("loop_start", np.arange(0, faces.size, 3, dtype=np.int32))
    for nome in item["materiais"]:
        me.materials.append(mats[nome])
    me.polygons.foreach_set("material_index", d["material"].astype(np.int32))
    me.update(calc_edges=True)
    a = me.attributes.new("cor", "FLOAT_COLOR", "CORNER")
    cor = d["cor"].reshape(-1, 3)
    a.data.foreach_set("color", np.concatenate([cor, np.ones((len(cor), 1))], 1).astype(np.float32).ravel())
    for nome in ("loc", "dado"):
        if nome in d:
            a = me.attributes.new(nome, "FLOAT_VECTOR", "CORNER")
            a.data.foreach_set("vector", d[nome].astype(np.float32).ravel())
    if "luz" in d:
        a = me.attributes.new("luz", "FLOAT", "FACE")
        a.data.foreach_set("value", d["luz"].astype(np.float32).ravel())
    if "normais" in d:
        me.polygons.foreach_set("use_smooth", np.ones(len(faces), bool))
        me.normals_split_custom_set(eixo(d["normais"]).reshape(-1, 3).astype(np.float32))
    ob = bpy.data.objects.new(item["id"], me)
    ob["mascara"] = [1.0 if item.get("grupo") == i else 0.0 for i in range(3)]
    ob.visible_camera = item.get("na_camera", True)
    ob.visible_shadow = item.get("faz_sombra", True)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def aponta(ob, olho, alvo, giro=0.0):
    olho, alvo = Vector(eixo(olho)), Vector(eixo(alvo))
    q = (alvo - olho).to_track_quat("-Z", "Y")
    ob.matrix_world = Matrix.Translation(olho) @ q.to_matrix().to_4x4() @ Matrix.Rotation(math.radians(giro), 4, "Z")


def luz(i, d, grupos):
    tipo = {"area": "AREA", "ponto": "POINT", "foco": "SPOT", "sol": "SUN"}[d["tipo"]]
    dado = bpy.data.lights.new(f"luz{i}", tipo)
    dado.color = d["cor"]
    dado.energy = d["forca"]
    if tipo == "AREA":
        dado.shape = "RECTANGLE"
        dado.size, dado.size_y = d["tamanho"]
        dado.spread = math.radians(d.get("abertura", 180))
    elif tipo == "SUN":
        dado.angle = math.radians(d.get("tamanho", 1.0))
    else:
        dado.shadow_soft_size = d.get("tamanho", 0.5)
    if tipo == "SPOT":
        dado.spot_size = math.radians(d.get("abertura", 45))
        dado.spot_blend = d.get("borda", 0.35)
    ob = bpy.data.objects.new(d.get("id", f"luz{i}"), dado)
    bpy.context.scene.collection.objects.link(ob)
    aponta(ob, d["pos"], d.get("alvo", [0, 0, 0]))
    ob.visible_volume_scatter = d.get("na_nevoa", True)
    ob.visible_camera = False
    if d.get("so_em") is not None:
        col = bpy.data.collections.new(f"alvos{i}")
        for g in d["so_em"]:
            for o in grupos.get(g, ()):
                col.objects.link(o)
        ob.light_linking.receiver_collection = col


def mundo(d):
    w = bpy.data.worlds.new("mundo")
    bpy.context.scene.world = w
    w.use_nodes = True
    n = w.node_tree.nodes
    l = w.node_tree.links
    n.clear()
    s = n.new("ShaderNodeOutputWorld")
    cor = n.new("ShaderNodeBackground")
    vet = n.new("ShaderNodeTexCoord")
    sep = n.new("ShaderNodeSeparateXYZ")
    ram = n.new("ShaderNodeValToRGB")
    mp = n.new("ShaderNodeMapRange")
    mp.inputs[1].default_value, mp.inputs[2].default_value = -0.35, 1.0
    ram.color_ramp.elements[0].color = (*d["baixo"], 1)
    ram.color_ramp.elements[1].color = (*d["alto"], 1)
    l.new(vet.outputs["Generated"], sep.inputs[0])
    l.new(sep.outputs[2], mp.inputs[0])
    l.new(mp.outputs[0], ram.inputs[0])
    l.new(ram.outputs[0], cor.inputs[0])
    cor.inputs[1].default_value = d.get("forca", 1.0)
    l.new(cor.outputs[0], s.inputs[0])


def nevoa(d):
    """caixa de ar com densidade que cai com a altura: os feixes nascem das luzes, nao sao pintados"""
    x0, y0, z0, x1, y1, z1 = d["caixa"]
    a, b = eixo([x0, y0, z0]), eixo([x1, y1, z1])
    lo, hi = np.minimum(a, b), np.maximum(a, b)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(lo + hi) / 2)
    ob = bpy.context.object
    ob.scale = hi - lo
    m = bpy.data.materials.new("nevoa")
    m.use_nodes = True
    t = m.node_tree
    t.nodes.clear()
    s = t.nodes.new("ShaderNodeOutputMaterial")
    v = t.nodes.new("ShaderNodeVolumePrincipled")
    v.inputs["Color"].default_value = (*d.get("cor", (0.8, 0.85, 1.0)), 1)
    v.inputs["Anisotropy"].default_value = d.get("frente", 0.35)
    g = t.nodes.new("ShaderNodeNewGeometry")
    sep = t.nodes.new("ShaderNodeSeparateXYZ")
    t.links.new(g.outputs["Position"], sep.inputs[0])
    alt = t.nodes.new("ShaderNodeMapRange")
    alt.inputs[1].default_value, alt.inputs[2].default_value = d.get("rasteira", (0.0, 6.0))
    alt.inputs[3].default_value, alt.inputs[4].default_value = d["densidade"] * d.get("no_chao", 1.0), d["densidade"]
    t.links.new(sep.outputs[2], alt.inputs[0])
    r = t.nodes.new("ShaderNodeTexNoise")
    r.inputs["Scale"].default_value = d.get("escala", 0.16)
    r.inputs["Detail"].default_value = 2.0
    t.links.new(g.outputs["Position"], r.inputs["Vector"])
    k = t.nodes.new("ShaderNodeMapRange")
    k.inputs[1].default_value, k.inputs[2].default_value = 0.35, 0.68
    k.inputs[3].default_value, k.inputs[4].default_value = 1 - d.get("irregular", 0.5), 1 + d.get("irregular", 0.5)
    t.links.new(r.outputs[0], k.inputs[0])
    x = t.nodes.new("ShaderNodeMath")
    x.operation = "MULTIPLY"
    t.links.new(alt.outputs[0], x.inputs[0])
    t.links.new(k.outputs[0], x.inputs[1])
    t.links.new(x.outputs[0], v.inputs["Density"])
    t.links.new(v.outputs[0], s.inputs["Volume"])
    ob.data.materials.append(m)


def camera(d):
    dado = bpy.data.cameras.new("camera")
    dado.sensor_fit = "VERTICAL"
    dado.angle = math.radians(d["fov"])
    dado.clip_end = 2000
    dado.shift_x, dado.shift_y = d.get("desloca", (0.0, 0.0))
    if d.get("abertura"):
        dado.dof.use_dof = True
        dado.dof.focus_distance = d["foco"]
        # abertura e o raio da lente em unidades do estudio
        dado.dof.aperture_fstop = (dado.lens / 1000.0) / (2.0 * d["abertura"])
        dado.dof.aperture_blades = d.get("laminas", 7)
    ob = bpy.data.objects.new("camera", dado)
    bpy.context.scene.collection.objects.link(ob)
    bpy.context.scene.camera = ob
    aponta(ob, d["olho"], d["alvo"], d.get("giro", 0.0))
    return ob


def ajusta(saida, tem_nevoa):
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    s.render.resolution_x, s.render.resolution_y = saida["largura"], saida["altura"]
    s.render.resolution_percentage = 100
    s.render.film_transparent = False
    c = s.cycles
    c.samples = saida["amostras"]
    c.use_adaptive_sampling = True
    c.adaptive_threshold = saida.get("ruido", 0.015)
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces = 10, 5, 4
    c.transmission_bounces, c.transparent_max_bounces = 6, 8
    c.volume_bounces = 1 if tem_nevoa else 0
    c.sample_clamp_indirect = 8.0
    c.caustics_reflective = c.caustics_refractive = False
    c.seed = saida.get("semente", 7)
    c.use_denoising = True
    c.denoiser = "OPENIMAGEDENOISE"
    c.denoising_input_passes = "RGB_ALBEDO_NORMAL"
    c.denoising_prefilter = "ACCURATE"
    if hasattr(c, "denoising_use_gpu"):
        c.denoising_use_gpu = True
    v = s.view_layers[0]
    v.use_pass_z = True
    a = v.aovs.add()
    a.name, a.type = "mascara", "COLOR"
    s.render.image_settings.media_type = "MULTI_LAYER_IMAGE"
    s.render.image_settings.file_format = "OPEN_EXR_MULTILAYER"
    s.render.image_settings.color_depth = "32"


def le_exr(arquivo):
    """camadas do EXR, com nomes simples"""
    import OpenImageIO as oiio
    i = oiio.ImageInput.open(arquivo)
    nomes, partes, k = [], [], 0
    while i.seek_subimage(k, 0):
        sp = i.spec()
        partes.append(np.asarray(i.read_image(k, 0, 0, sp.nchannels, "float")).reshape(sp.height, sp.width, sp.nchannels))
        nomes += [str(n) for n in sp.channelnames]
        k += 1
    i.close()
    tudo = np.concatenate(partes, 2)

    def pega(trecho, canais):
        r = []
        for c in canais:
            j = [q for q, n in enumerate(nomes) if trecho in n and n.split(".")[-1] == c]
            if not j:
                raise KeyError(f"camada {trecho}.{c} nao saiu no render; ha {nomes}")
            r.append(tudo[..., j[0]])
        return np.stack(r, -1)

    try:
        z = pega("Depth", "Z")
    except KeyError:
        z = pega("Depth", "V")
    return dict(cor=pega("Combined", "RGB"), fundura=z[..., 0], mascara=pega("mascara", "RGB"))


def principal(pasta):
    with open(os.path.join(pasta, "pacote.json"), encoding="utf-8") as f:
        p = json.load(f)
    limpa()
    dispositivo = escolhe_placa(p["saida"].get("dispositivo", "GPU"))
    mats = {n: mb.cria(n, d["tipo"], d.get("ajuste")) for n, d in p["materiais"].items()}
    grupos = {}
    for item in p["malhas"]:
        grupos.setdefault(item["id"], []).append(malha(item, pasta, mats))
    for i, d in enumerate(p["luzes"]):
        luz(i, d, grupos)
    mundo(p["mundo"])
    if p.get("nevoa"):
        nevoa(p["nevoa"])
    camera(p["camera"])
    ajusta(p["saida"], bool(p.get("nevoa")))
    exr = os.path.join(pasta, "render.exr")
    bpy.context.scene.render.filepath = exr
    if p["saida"].get("guarda_blend"):
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(pasta, "cena.blend"))
    bpy.ops.render.render(write_still=True)
    np.savez(os.path.join(pasta, "camadas.npz"), **le_exr(exr))
    print("CAPAS_OK", dispositivo, flush=True)


if __name__ == "__main__":
    principal(sys.argv[sys.argv.index("--") + 1])
