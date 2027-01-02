export PYTHONDONTWRITEBYTECODE=1
T="/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Teste-Asset-Forge"; O="$T/resultados/codigo"; P=/opt/video-studio-py/bin/python3; cd "$T/referencia-copia/scripts/3d"
$P "$T/medicoes/pecas_codigo.py" "$O" && $P "$T/medicoes/render_motor.py" "$O/folha.png" "$O/vitrola.npz" "$O/criatura.npz" "$O/igreja.npz"
