cd "/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Video-Studio-bloodborne/scripts/3d"
F=cenas/bloodborne_invisivel.py
grep -n "^def \|^SC=\|^EMO" $F | cut -c1-110
echo ---- TIT; sed -n '/^def olhos_de/,/^SC=/p' $F | cut -c1-900
echo ---- OUTRA; sed -n '/^def s_outra/,/^def sombra_d/p' $F | cut -c1-1500
echo ---- BERCO; sed -n '/^def quarto_i/,/^def copo_i/p' $F | cut -c1-1300
echo ---- COPO; sed -n '/^def s_copo/,/^def viajante/p' $F | cut -c1-1300
echo ---- GAIOLA; sed -n '/^def gaiola/,/^def braco_g/p' invisivel.py | cut -c1-900
grep -n "pronto(nome" -B2 -A2 confere_bracos.py | cut -c1-500
grep -n "pulso\|longe" ../../out/bloodborne-invisivel/revisao.txt | cut -c1-200; grep -n "pulso" confere_bracos.py | cut -c1-400 | head -6