cd "/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Video-Studio-bloodborne/scripts/3d"; P=/opt/video-studio-py/bin/python3
c(){ for n in "$@"; do echo "--- $n"; $P busca.py --codigo $n 2>/dev/null | cut -c1-900 | head -${H:-22}; done; }
sed -n 1,17p cenas/bloodborne_monstro.py | cut -c1-700
H=20 c bloodborne_monstro:rua bloodborne_monstro:cemiterio bloodborne_monstro:fumaca bloodborne_monstro:titulos
H=14 c pecas:tela pecas:cam pecas:idle pecas:walk pecas:DN pecas:olhar pecas:no_piso pecas:gesto pecas:vela pecas:janela_ pecas:figurante pecas:text pecas:brasa_txt pecas:gente pecas:motes pecas:burst
H=30 c pecas:usa pecas:G don:posed don:reach don:lathe
H=12 c bichos:caveira bichos:poeira objetos:nome_no objetos:bate moderno:letreiro povo:morador povo:vive gigantes:poeirao gigantes:fumaca sif:lua_c lugares:barraca wow_sangue_corrompido:some
grep -n "'vazios'" cenas/*.py | cut -c1-400 | head; ls ../../public/audio/sfx/3d | sed 's/.wav//' | tr '\n' ' '; ls ../../public/audio/sfx | tr '\n' ' '