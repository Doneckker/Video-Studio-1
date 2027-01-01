# Progresso: shadow-colossus-gigante-sumiu

- Pasta e branch: `Video-Studio-colosso` · `claude/colosso-que-sumiu`, com a main `235f9e2`
- Etapa: **concluído**. Vídeo final entregue e código guardado, com o sim do dono, em 01/01/2027.

## Pronto (não refazer)

- `roteiro.md`, `plan.json`, narração alinhada (136,07 s no total, 3,2 s depois da última palavra) e `checagem.md` completo (fontes, simplificações, interpretação nossa, o que não dizer).
- Cenas 1 a 13 com som, títulos, emoções e trilha. Consertos da parte 1 feitos: chapéu da cena 2, figurantes e o velho da cena 3, folha no rosto da cena 5.
- Segunda rodada (3, 9, 11 e 13): Donecker inteiro na virada da 3; javali inteiro em contorno (`javali_claro`) no fim da 9; na 11 o criador ergue a peça para fora e sai inteiro, e o chão vai até as rochas do fundo; na 13, seis caçadores claros acenando, quatro a cavalo.
- `revisa` lido inteiro: voz de 10 a 17 dB acima do fundo, nenhum quadro parado demais, laço aceito (5,2 contra 49,4). `npm run build` passou.
- Páginas para o dono: `out/<slug>/cenas/pagina-01.jpg` a `pagina-04.jpg`. Imagens grandes em `out/<slug>/grandes/`. Prévia: `out/<slug>/previa.mp4`.
- `variedade`: aponta o final "frase" como repetido; o roteiro é do dono, não mudar, só avisar.

- Dono aprovou as 13 imagens. `final` em 5min53: 1080x1920, 136,07 s. `confere` deu tudo certo: laço, volume (-14,6 LUFS) e voz acima do fundo.
- Não foi rodado o `confere --fala`: falta o transcritor `sherpa-onnx` nesta máquina.
- Código guardado: `planos`, fotos em `catalogo.py`, `guia/pecas.md` e `guia/aprendido.md`.

## Falta

Nada.

## Onde mexer (cena: `scripts/3d/cenas/shadow_colossus_gigante_sumiu.py`; modelos: `scripts/3d/colossos.py`)

- **8 giz:** parede com 48 desenhos (6 por 8), sobram 24 e depois 16 (4 por 4), nas palavras. **9 oito:** aranha, verme e fênix em contorno, mais cinco ao fundo; os X do mapa acendem.
- **10 casa-vazia:** contornos viram poeira, quatro marcas do javali, mão na beira da marca. **11 maquete:** `CRI` é o lugar do criador; o mundo encolhe e abre.
- **12 creditos:** estações na janela, remake em 2018, "NOMAD COLOSSUS" em dourado, mão na tela. `MONF` é o monitor do fã.
- **13 mapa-cheio:** sentado com `no_banco`, espada fincada ao lado; dobra, sombra, sela, monta e, nos últimos 0,60 s, `gancho(u-D,t)`, que emenda no quadro zero.
- Títulos numa função só, `titulos`. Som em `_ev_giz` a `_ev_mapa`, juntados em `EV`.

## Cuidado

- A parte 1 mexeu em dois arquivos do motor, longe das linhas mudadas na pasta do lobo Sif: `align.py` (respiros deste vídeo e deixa do gancho) e `confere_bracos.py` (o Valus na lista).
- Avisos do `revisa` que não são defeito: sombras correndo aos 5 a 7 s da cena 2 (o dia passando), desenhos de luz se riscando (8, 9 e 12), cortes, "semcorpo" em plano fechado do mapa ou figurante na borda, "longe" quando o mapa ou a pá vai preso às palmas, e na 11 quando o criador ergue a peça para fora do quadro.
- `confere_bracos` na cena 3 leva 8 minutos (dezenas de pessoas): não cortar com limite de tempo.
- Não repetir nome de função entre as partes do arquivo: a segunda apaga a primeira sem avisar.
- A casa de cada um dos oito é suposição de fã, e o 17º é boato: a fala diz "acredita" e "pode".
- Rodar no WSL por arquivo `.sh`: `wsl -d Ubuntu-26.04 -u root -- bash -l <arquivo.sh>`, com `export PATH=/opt/video-studio-py/bin:/opt/node24/bin:$PATH`. Se aparecer "desenhando no processador", resolver antes.
