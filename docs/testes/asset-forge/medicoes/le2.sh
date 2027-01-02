cd "/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Video-Studio-bloodborne"
awk '/^## /{n++} n<=4' scripts/3d/guia/aprendido.md | cut -c1-420
echo '######## CENA'; /opt/video-studio-py/bin/python3 - <<'E'
import re
s=open('scripts/3d/guia/cena.md',encoding='utf-8').read();p=re.split(r'(?m)^(?=#{2,3} )',s)
print('SECOES:',[x.split('\n')[0] for x in p])
for x in p:
    if re.match(r'#{2,3} (O b|M.os)',x): print(x)
E