import sys
from PIL import Image,ImageDraw,ImageFont
R=sys.argv[1]+r'\resultados';F=ImageFont.truetype(r'C:\Windows\Fonts\arialbd.ttf',24);S=Image.new('RGB',(1260,1600),'white');D=ImageDraw.Draw(S)
a=lambda f,b=None:(lambda i:i.crop(b) if b else i)(Image.open(R+f).convert('RGB'))
for x,s,f in((10,'Asset Forge','forge'),(640,'Feita em codigo','codigo')): D.text((x,8),s,fill=(170,20,20),font=F);S.paste(a(rf'\cena_jogo_{f}.png'),(x,45))
S.paste(a(r'\motor\criatura_jogo.png').resize((610,int(610*a(r'\motor\criatura_jogo.png').size[1]/a(r'\motor\criatura_jogo.png').size[0]))).crop((0,0,610,305)),(10,1180));S.paste(a(r'\codigo\folha_jogo.png',(0,0,1280,640)).resize((610,305)),(640,1180))
S.save(R+r'\CRIATURA_FIEL_AO_JOGO.png');print('folha pronta')