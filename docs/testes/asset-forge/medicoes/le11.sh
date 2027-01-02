cd "/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Video-Studio-bloodborne/scripts/3d"
sed -n 8,22p povo.py | cut -c1-60; sed -n 8,30p povo.py | grep -o "^ [a-z_]*=_t([^)]*)" | cut -c1-200 | head -3; grep -n "^HC\|^HR\|HC=\|HR=" don.py | cut -c1-200
sed -n 240,247p cenas/dark_souls_3_gundyr.py | cut -c1-1100; sed -n 78,81p pecas.py | cut -c1-500; grep -n "^def moon" pecas.py | cut -c1-200
/opt/video-studio-py/bin/python3 busca.py --codigo lugares:barraca | sed -n 12,24p | cut -c1-300
sed -n 176,186p povo.py | cut -c1-700