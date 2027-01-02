cd "/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Video-Studio-bloodborne/scripts/3d"
sed -n '/^def curvas/,$p' cenas/shadow_colossus_gigante_sumiu.py | cut -c1-1500; grep -n "curvas" film.py som.py estudio.py mix*.py guia/*.md README.md 2>/dev/null | cut -c1-330 | head -14
sed -n 8,40p povo.py | grep "_t('" | sed "s/('[^)]*)//" | cut -c1-120
grep -n "pronto" confere_bracos.py | cut -c1-400 | head; grep -n "def revisa" -A12 estudio.py | cut -c1-260 | head -30