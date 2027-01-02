cd "/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Video-Studio-bloodborne"; P=/opt/video-studio-py/bin/python3
head -14 /tmp/align.txt; echo ...; grep -n "AMARRA\|^EX\|^INI" scripts/3d/align.py | cut -c1-300
$P - <<'E'
import json
d=json.load(open('productions/bloodborne-invisivel/video3d.json',encoding='utf-8'));print(list(d)[:12])
for s in (d.get('scenes') or d.get('cenas')): print({k:(v if not isinstance(v,(list,dict)) else f'<{len(v)}>') for k,v in s.items()})
E
cat scripts/3d/cenas/bloodborne_invisivel.py | cut -c1-260 | head -75
echo '######## colosso: cabecalho e fim'; F=scripts/3d/cenas/shadow_colossus_gigante_sumiu.py; wc $F; head -40 $F | cut -c1-420