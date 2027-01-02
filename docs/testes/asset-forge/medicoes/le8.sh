cd "/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Video-Studio-bloodborne"; P=/opt/video-studio-py/bin/python3
grep -n "AMARRA" scripts/3d/align.py | head -5 | cut -c1-300
(ffmpeg -hide_banner -ss 127.6 -t 1.2 -i public/productions/bloodborne-invisivel/voice/narracao.mp3 -af "asetnsamples=2205,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-" -f null - 2>/dev/null | grep RMS_level | sed 's/.*=//' | tr '\n' ' ') 
echo; $P - <<'E'
import json
d=json.load(open('productions/bloodborne-invisivel/video3d.json'))
print({k:(v if not isinstance(v,(list,dict)) else type(v).__name__+str(len(v))) for k,v in d.items()})
for s in d.get('scenes',d.get('cenas',[])):
    w=s.get('words',s.get('palavras',[])); print(s.get('id',s.get('name')),' '.join(f"{(x.get('text') or x.get('w') or x.get('t'))}@{(x.get('start') if 'start' in x else x.get('a',0)):.2f}" if isinstance(x,dict) else str(x) for x in w))
E