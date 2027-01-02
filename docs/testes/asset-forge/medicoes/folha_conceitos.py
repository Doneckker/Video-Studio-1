import sys,os
from PIL import Image,ImageDraw
D=sys.argv[1]+r'\resultados\conceitos';S=Image.new('RGB',(1350,1350),'white')
for i,n in enumerate(('criatura','vitrola','igreja')):
  for k,s in enumerate(('ref_11','ref_22','texto_11')):
    f=os.path.join(D,f'conceito_{n}_{s}.png')
    if os.path.isfile(f): S.paste(Image.open(f).convert('RGB').resize((450,450)),(k*450,i*450));ImageDraw.Draw(S).text((k*450+8,i*450+6),n+' '+s,fill='red')
S.save(D+r'\folha.png');print('folha pronta')