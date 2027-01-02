cd "/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Video-Studio-bloodborne"; P=/opt/video-studio-py/bin/python3
$P - <<'E'
import json
d=json.load(open('productions/bloodborne-invisivel/video3d.json'));S=d['scenes'];W=d['words'];print(S[0],W[0])
for i,s in enumerate(S):
    a=s.get('start',s.get('from',0));b=a+s.get('duration',s.get('dur',0)) if not s.get('end') else s['end']
    print(s.get('name',s.get('id')),' '.join(f"{w.get('w',w.get('text',w.get('word')))}{w.get('a',w.get('start',w.get('s')))-a:.2f}" for w in W if a-.01<=w.get('a',w.get('start',w.get('s')))<b-.01))
E
cd scripts/3d
c(){ for n in "$@"; do echo "--- $n"; $P busca.py --codigo $n 2>/dev/null | cut -c1-1100 | sed 1d | head -${H:-9}; done; }
c journey_abismo:estrelinhas truques:notas moderno:nota_musical bloodborne_monstro:rasgado dark_souls_2_elevador:s_janela japao:placa bloodborne_monstro:fila_longe
H=16 c povo:lampiao pecas:folha colossos:sombra_parede 
grep -n "torre(" povo.py japao.py lugares.py pecas.py cenas/quarenta_e_oito.py | head -5 | cut -c1-700
grep -n "'hat'" don.py pecas.py | head -8 | cut -c1-260; grep -n "VAZ=" -r . --include=*.py | head -3 | cut -c1-300; grep -n "^V=\|V=lambda\|^def V" *.py | head