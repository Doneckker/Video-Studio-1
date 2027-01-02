cd "/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Video-Studio-bloodborne/scripts/3d"
grep -n "^def \(sm\|mix\|pm\|join\|CZ\|proj\|sop\|M\b\)\|^sm=\|^mix=\|^pm=\|^CZ=\|^class M\|^def M\|^J_=\|^I=" *.py | cut -c1-330
grep -n "^import\|^from" cenas/shadow_colossus_gigante_sumiu.py cenas/dark_souls_sif.py cenas/dark_souls_cebola.py pecas.py | cut -c1-260
sed -n 493,498p pecas.py | cut -c1-500
grep -n "def ele\|sem=('hat'\|'hat',)" cenas/*.py | cut -c1-330 | head -8
grep -n "def palma" -A3 don.py | cut -c1-500; grep -n "def vira" -A4 don.py | cut -c1-400
/opt/video-studio-py/bin/python3 busca.py --codigo bichos:elipsoide | cut -c1-500 | head -6; grep -n "def lum\|def no_chapeu" -A3 *.py | cut -c1-400 | head -9
grep -n "def zoom" -A3 pecas.py | cut -c1-300; nproc; uptime