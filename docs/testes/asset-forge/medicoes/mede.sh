#!/bin/bash
export PYTHONDONTWRITEBYTECODE=1
T="/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Teste-Asset-Forge"
echo "== blender:"; ls -d /opt/*lender* 2>/dev/null; command -v blender; /opt/video-studio-py/bin/python3 -c "import bpy;print('bpy',bpy.app.version_string)" 2>/dev/null
echo "== python:"; /opt/video-studio-py/bin/python3 --version
/opt/video-studio-py/bin/python3 -c "import trimesh" 2>/dev/null && echo "trimesh sim" || echo "trimesh nao"
df -h / | tail -1; free -g | head -2
cd "$T/referencia-copia/scripts/3d" && /opt/video-studio-py/bin/python3 "$T/medicoes/mede_geometria.py"