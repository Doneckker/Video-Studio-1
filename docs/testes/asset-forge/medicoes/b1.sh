cd "/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Video-Studio-bloodborne"; P=/opt/video-studio-py/bin/python3
[ -f scripts/3d/cenas/_rascunho.txt ] || cp scripts/3d/cenas/bloodborne_invisivel.py scripts/3d/cenas/_rascunho.txt
/opt/video-studio-py/bin/python3 - <<'E'
r=open('scripts/3d/cenas/_rascunho.txt',encoding='utf8').read();b=open('scripts/3d/cenas/_bloco1.py',encoding='utf8').read()
import re
n=re.findall(r"'([a-z-]+)':(s_\w+|usa\('vazios'\))",r);ok=set(re.findall(r"def (s_\w+)\(",b));corpo=b[:b.index("SC={'agarrado'")]
sc='SC={\n'+''.join(f" '{a}':{f if f in ok else 's_agarrado' if not f.startswith('usa') else f},\n" for a,f in n)+'}\nEMO={}\nCORTE=.35\nEV={}\n'
open('scripts/3d/cenas/bloodborne_invisivel.py','w',encoding='utf8').write(corpo+sc)
E
rm scripts/3d/cenas/_bloco1.py
time $P scripts/3d/film.py bloodborne-invisivel stills 360x640 1.5 out/b1.png agarrado:0.0 agarrado:0.16 agarrado:0.42 agarrado:0.62 agarrado:0.78 agarrado:0.97 parede-vazia:0.05 parede-vazia:0.45 parede-vazia:0.65 parede-vazia:0.88 um-ponto:0.05 um-ponto:0.3 um-ponto:0.5 um-ponto:0.7 um-ponto:0.95 2>&1 | tail -15
ls -la out/b1.png