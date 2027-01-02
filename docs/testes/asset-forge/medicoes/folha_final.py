import sys
from PIL import Image,ImageDraw,ImageFont
R=sys.argv[1]+r'\resultados';F=ImageFont.truetype(r'C:\Windows\Fonts\arialbd.ttf',22)
S=Image.new('RGB',(1560,1270),'white');D=ImageDraw.Draw(S)
for x,s in((10,'Imagem de conceito (IA)'),(330,'Asset Forge: GLB com textura'),(950,'Asset Forge no motor do Video Studio')): D.text((x,8),s,fill='black',font=F)
C={'criatura':'conceito_criatura2_texto_31','vitrola':'conceito_vitrola_ref_22','igreja':'conceito_igreja_ref_22'}
for i,n in enumerate(C):
  y=40+i*410;S.paste(Image.open(R+rf'\conceitos\{C[n]}.png').convert('RGB').resize((310,310)),(5,y+45))
  for x,p in((320,rf'\previas\{n}.png'),(940,rf'\motor\{n}.png')):
    im=Image.open(R+p).convert('RGB').crop((0,0,2*Image.open(R+p).size[0]//2,Image.open(R+p).size[0]//2)).resize((612,306));S.paste(im,(x,y+47))
  D.text((10,y+5),n.upper(),fill=(170,20,20),font=F)
S.save(R+r'\PREVIA_TRES_MODELOS.png');print('folha final pronta')