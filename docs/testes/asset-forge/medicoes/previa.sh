export LD_LIBRARY_PATH=$(find /opt/blender-studio/lib-extra -name '*.so*' -printf '%h\n' | sort -u | paste -sd:)
T="/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Teste-Asset-Forge"; mkdir -p "$T/resultados/previas"
for n in "$@"; do timeout 50 /opt/blender-studio/blender -b --factory-startup -P "$T/medicoes/previa_blender.py" -- "$T/resultados/modelos/$n.glb" "$T/resultados/previas/$n.png" 512 2>&1 | tail -3 & done; wait; ls -la "$T/resultados/previas"
