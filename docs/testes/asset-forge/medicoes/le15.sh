cd "/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Video-Studio-bloodborne/scripts/3d"
F=cenas/bloodborne_invisivel.py
p(){ sed -n "$1p" $F | cut -c1-1700; echo ------; }
p 14,17; p 35,55; p 151,175; p 299,325; p 458,540
grep -n "def poste" -A4 invisivel.py | cut -c1-500; sed -n 20,32p confere_bracos.py | cut -c1-330
sed -n '/== numero-sobe/,/== lanterna/p;/== agarrado/,/== parede/p' ../../out/bloodborne-invisivel/revisao.txt | cut -c1-200