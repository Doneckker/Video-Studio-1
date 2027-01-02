import json,os,sys,shutil
T=sys.argv[1];A=T+r'\codigo\comfyui-text-to-3d-mcp-main'
from PIL import Image
def grava(p,d): json.dump(d,open(os.path.join(A,p),'w',encoding='utf-8'),indent=2,ensure_ascii=False)
# referencias: so a vista de 3/4, quadrada
for f in('criatura','objeto','construcao'):
    im=Image.open(T+rf'\estilo\ref_{f}.png').convert('RGB');w,h=im.size;im.crop((w//2,0,w,h)).resize((768,768),Image.LANCZOS).save(A+rf'\profiles\user\estilo_{f}.png')
grava(r'styles\user\donecker_lowpoly.json',{"id":"donecker_lowpoly","title":"Donecker 3D (Video Studio)","status":"experimental",
 "description":"Low poly facetado do Video Studio: uma cor chapada por triangulo, sem textura, poucas cores por material, tons apagados e escuros com acentos quentes.",
 "concept":"Low-poly faceted 3D style made of large flat triangular facets, one flat matte colour per facet, hard edges, only a few plain colours per material, no texture, no noise, no fine detail, no gradients, no gloss. Simple chunky geometric forms built from boxes, cones and prisms. Dark medieval fantasy palette: muted grey-purple stone, dark brown wood, warm amber accents",
 "params":{"crease_angle":30.0,"texture_size":1024,"normal_map_size":512,"ao_size":512}})
grava(r'graphs\user\flux2_klein_ref.json',{
 "1":{"class_type":"UNETLoader","inputs":{"unet_name":"flux-2-klein-4b.safetensors","weight_dtype":"fp8_e4m3fn"}},
 "2":{"class_type":"CLIPLoader","inputs":{"clip_name":"qwen_3_4b_fp4_flux2.safetensors","type":"flux2","device":"default"}},
 "3":{"class_type":"VAELoader","inputs":{"vae_name":"flux2-vae.safetensors"}},
 "4":{"class_type":"CLIPTextEncode","inputs":{"clip":["2",0],"text":""}},
 "5":{"class_type":"ConditioningZeroOut","inputs":{"conditioning":["4",0]}},
 "6":{"class_type":"LoadImage","inputs":{"image":""}},
 "7":{"class_type":"VAEEncode","inputs":{"pixels":["6",0],"vae":["3",0]}},
 "8":{"class_type":"ReferenceLatent","inputs":{"conditioning":["4",0],"latent":["7",0]}},
 "9":{"class_type":"ReferenceLatent","inputs":{"conditioning":["5",0],"latent":["7",0]}},
 "10":{"class_type":"CFGGuider","inputs":{"model":["1",0],"positive":["8",0],"negative":["9",0],"cfg":1.0}},
 "11":{"class_type":"Flux2Scheduler","inputs":{"steps":4,"width":1024,"height":1024}},
 "12":{"class_type":"KSamplerSelect","inputs":{"sampler_name":"euler"}},
 "13":{"class_type":"RandomNoise","inputs":{"noise_seed":0}},
 "14":{"class_type":"EmptyFlux2LatentImage","inputs":{"width":1024,"height":1024,"batch_size":1}},
 "15":{"class_type":"SamplerCustomAdvanced","inputs":{"noise":["13",0],"guider":["10",0],"sampler":["12",0],"sigmas":["11",0],"latent_image":["14",0]}},
 "16":{"class_type":"VAEDecode","inputs":{"samples":["15",0],"vae":["3",0]}},
 "17":{"class_type":"SaveImage","inputs":{"images":["16",0],"filename_prefix":"assetforge/image"}}})
base={"id":"_klein_base","abstract":True,"kind":"image","graph":"../../graphs/user/flux2_klein_ref.json","vram_group":"klein","min_vram_gb":8,
 "params":{"width":1024,"height":1024,"steps":4},"set":{"4.text":"{full_prompt}","11.steps":"{steps}","11.width":"{width}","11.height":"{height}","14.width":"{width}","14.height":"{height}","13.noise_seed":"{seed}","6.image":"{estilo_ref}"},
 "outputs":{"image":{"node":"17","input":"filename_prefix","ext":".png"}}}
grava(r'profiles\user\_klein_base.json',base)
fim="A single object, whole object visible and centered, filling about 80% of the frame, three-quarter front view from slightly above. Chunky solid readable shapes, every part thick and sturdy, parts fused into one solid piece, no loose floating pieces. Soft even studio lighting, no cast shadows, no ground, no text. Plain white background."
sem=json.loads(json.dumps(base));sem.update(id="_klein_sem_ref",graph="../../graphs/user/flux2_klein_txt.json");del sem["set"]["6.image"];grava(r'profiles\user\_klein_sem_ref.json',sem)
g=json.load(open(A+r'\graphs\user\flux2_klein_ref.json'));[g.pop(k) for k in '6789'];g["10"]["inputs"].update(positive=["4",0],negative=["5",0]);grava(r'graphs\user\flux2_klein_txt.json',g)
tris={"criatura":4000,"objeto":1200,"construcao":2500}
for f in tris:
    grava(rf'profiles\user\conceito_{f}.json',{"id":f"conceito_{f}","extends":"_klein_base","title":f"Conceito {f} com referencia de estilo","status":"experimental","input_files":{"estilo_ref":f"estilo_{f}.png"},
      "prompt_template":"Draw a completely new and different object in exactly the same low-poly flat-shaded 3D style as the reference image. Do not copy the object of the reference. New object: {prompt}. {style} "+fim})
    grava(rf'profiles\user\don_{f}.json',{"id":f"don_{f}","extends":"prop_native_trellis2","title":f"Donecker 3D: {f} (8 GB)","status":"experimental","min_vram_gb":8,"image_profile":f"conceito_{f}","params":{"tris":tris[f]},"set":{"319.unet_name":"trellis_2_int8_convrot.safetensors"}})
grava(r'profiles\user\conceito_texto.json',{"id":"conceito_texto","extends":"_klein_sem_ref","title":"Conceito so por texto","status":"experimental","prompt_template":"{prompt}. {style} "+fim})
json.dump({"style_preset":"donecker_lowpoly","output_dir":"resultados"},open(T+r'\assetforge.json','w'),indent=2)
P={"criatura":"A gigantic gaunt crouching creature the colour of wet dark grey stone, thin elongated torso, exactly six very long thin arms, three on each side, with long fingers, all curved forward as if hugging an invisible column, short thin legs, round head shaped like a cracked church bell with small dim yellow glowing lights inside the cracks, no face, no mouth, no clothes",
 "vitrola":"An old wind-up gramophone: square dark wooden box base with a small metal crank on its side, flat turntable with a black record on top, tonearm, and one big wide flower-shaped amber brass horn rising from the back",
 "igreja":"A tall gothic stone church seen as one building: a high plain front wall of grey-purple stone blocks, one large pointed arch window glowing warm amber, a heavy dark wooden door below it, a steep dark slate roof, and one tall square bell tower with a pointed roof on the right side"}
json.dump(P,open(T+r'\estilo\prompts.json','w'),indent=2)
J=[];K={"criatura":"criatura","vitrola":"objeto","igreja":"construcao"}
for n,p in P.items():
    for s in(11,22): J.append({"name":f"conceito_{n}_ref_{s}","kind":"image","profile":f"conceito_{K[n]}","prompt":p,"seed":s})
    J.append({"name":f"conceito_{n}_texto_11","kind":"image","profile":"conceito_texto","prompt":p,"seed":11})
json.dump(J,open(T+r'\estilo\lote_conceitos.json','w'),indent=2);print(len(J),'imagens de conceito no lote')