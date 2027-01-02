cd "/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Video-Studio-bloodborne"; P=/opt/video-studio-py/bin/python3; S=bloodborne-invisivel
(npm run -s studio -- plan $S 2>&1 | tail -6; $P scripts/3d/align.py $S public/productions/$S/voice/narracao.mp3 2>&1 | tail -30; $P scripts/3d/estudio.py nova $S 2>&1 | tail -8) > /tmp/align.txt 2>&1 &
sed -n '1,/^## 8\|^8\. /p' scripts/3d/guia/entrega.md | cut -c1-900
echo; echo '######## PEDIDOS'; cat scripts/3d/guia/pedidos.md
wait; echo '######## ALIGN'; cat /tmp/align.txt