import sys
from PIL import Image,ImageDraw
D=sys.argv[1]+r'\resultados\conceitos';S=Image.new('RGB',(1350,900),'white')
for i,k in enumerate(('ref','texto')):
  for j,s in enumerate((31,32,33)):
    S.paste(Image.open(D+rf'\conceito_criatura2_{k}_{s}.png').convert('RGB').resize((450,450)),(j*450,i*450));ImageDraw.Draw(S).text((j*450+8,i*450+6),f'{k} {s}',fill='red')
S.save(D+r'\folha_criatura2.png');print('FOLHA CRIATURA PRONTA')