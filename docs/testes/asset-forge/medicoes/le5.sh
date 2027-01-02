cd "/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Video-Studio-bloodborne/scripts/3d"; P=/opt/video-studio-py/bin/python3
echo '### pecas.py'; awk '/^(@|def )/{d=$0; if(d ~ /^def/){getline n; if(n ~ /"""/){gsub(/^ +/,"",n); print substr(d,1,135) " :: " substr(n,1,120)} else print substr(d,1,175)}}' pecas.py
echo '### don.py'; grep -n "^def \|^EX\b\|^MAOS" don.py | cut -c1-200; $P -c "
import don,pecas;print('EX',list(don.EX));print('MAOS',list(don.MAOS));print('G',list(pecas.G))"
echo '### bloodborne_monstro'; grep -n "^def " cenas/bloodborne_monstro.py | cut -c1-150
echo '### fim do colosso'; F=cenas/shadow_colossus_gigante_sumiu.py; grep -n "^SC=\|^EV\|^def curvas\|^def titulos\|^EMO\|^CORTE\|^VOZ\|^MOMENTO\|^TIT" $F | cut -c1-160; L=$(grep -n "^SC=" $F | cut -d: -f1); tail -n +$L $F | cut -c1-520 | head -75