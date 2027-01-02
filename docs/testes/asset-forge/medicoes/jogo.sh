export PYTHONDONTWRITEBYTECODE=1
T="/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Teste-Asset-Forge"; O="$T/resultados/codigo"; P=/opt/video-studio-py/bin/python3; cd "$T/referencia-copia/scripts/3d"
grep -n -A3 'def lathe' pecas.py don.py | cut -c1-260
$P "$T/medicoes/criatura_jogo.py" "$O" && $P "$T/medicoes/render_motor.py" "$O/folha_jogo.png" "$O/criatura_jogo.npz" "$O/cabeca_jogo.npz"
