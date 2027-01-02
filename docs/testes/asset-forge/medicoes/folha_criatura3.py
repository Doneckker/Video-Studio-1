import sys
from PIL import Image
R=sys.argv[1]+r'\resultados\conceitos';S=Image.new('RGB',(1536,1024),'white')
for i,n in enumerate([a+'_'+str(s) for a in('ref','texto') for s in(41,42,43)]): S.paste(Image.open(R+rf'\conceito_criatura3_{n}.png').convert('RGB').resize((512,512)),((i%3)*512,(i//3)*512))
S.save(R+r'\folha_criatura3.png');print('folha pronta')