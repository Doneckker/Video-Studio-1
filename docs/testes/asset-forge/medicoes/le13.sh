cd "/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Video-Studio-bloodborne"
ls out/bloodborne-invisivel/cenas; grep -n "juntas" scripts/3d/*.py | cut -c1-330 | head -20; sed -n '/===== bracos/,/===== confere/p' out/bloodborne-invisivel/revisao.txt | tail -45 | cut -c1-260; sed -n '/===== saltos/,/===== /p' out/bloodborne-invisivel/revisao.txt | cut -c1-330 | head -40; sed -n '/===== confere/,$p' out/bloodborne-invisivel/revisao.txt | cut -c1-300 | head -40
/opt/video-studio-py/bin/python3 -c "
from PIL import Image
for p in ['out/bloodborne-invisivel/saltos.png']: print(Image.open(p).size)"