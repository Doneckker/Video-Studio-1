import json,time,urllib.request,sys
T=sys.argv[1]
for i in range(45):
    try: d=json.load(urllib.request.urlopen('http://127.0.0.1:8188/object_info',timeout=20));break
    except Exception: time.sleep(2)
else: sys.exit('ComfyUI nao respondeu em 90 s')
g=json.load(open(T+r'\codigo\comfyui-text-to-3d-mcp-main\workflows\native_image_to_3d.json',encoding='utf-8'))
ty={n['type'] for n in g['nodes'] if n.get('mode',0) not in(2,4)}
print('nos no ComfyUI:',len(d),'| faltando no fluxo nativo:',sorted(x for x in ty if x not in d and x not in('Note','MarkdownNote','Reroute')))
for n in ['CLIPLoader','Flux2Scheduler','EmptyFlux2LatentImage','ReferenceLatent','CFGGuider','SamplerCustomAdvanced','ImageScaleToTotalPixels','UNETLoader','VAELoader']:
    if n not in d: print(n,'AUSENTE');continue
    print(n,json.dumps(d[n]['input'])[:520])
s=json.load(urllib.request.urlopen('http://127.0.0.1:8188/system_stats'));print(json.dumps(s)[:900])
from PIL import Image,ImageDraw
F=[('ref_criatura','colosso'),('ref_objeto','moto'),('ref_construcao','casa'),('ref_templo','templo_fora')]
S=Image.new('RGB',(1280,640))
for i,(f,n) in enumerate(F): S.paste(Image.open(T+rf'\estilo\{f}.png').convert('RGB').resize((640,320)),((i%2)*640,(i//2)*320))
S.save(T+r'\estilo\folha_referencias.png')