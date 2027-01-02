import sys
from PIL import Image,ImageDraw
R=sys.argv[1]+r'\resultados';S=Image.new('RGB',(1280,1280))
a=lambda f,b=None:(lambda i:i.crop(b) if b else i)(Image.open(R+f).convert('RGB')).resize((1280//2,320))
for i,(f,b) in enumerate(((r'\previas\vitrola.png',None),(r'\motor\vitrola.png',(0,0,1280,640)),(r'\previas\igreja.png',None),(r'\motor\igreja.png',None),(r'\codigo\folha.png',(0,0,1280,640)),(r'\codigo\folha.png',(0,1280,1280,1920)),(r'\codigo\folha.png',(0,640,1280,1280)))): S.paste(a(f,b),((i%2)*640,(i//2)*320))
S.save(R+r'\folha_parcial.png')