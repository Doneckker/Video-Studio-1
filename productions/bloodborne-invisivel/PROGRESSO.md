# Progresso: bloodborne-invisivel

- Pasta e branch: `Documents\Alem Da Fogueira\Video-Studio-bloodborne` · `claude/bloodborne-invisivel`
- Etapa: 4 final · terminada. MP4 em `out/bloodborne-invisivel/bloodborne-invisivel.mp4` (só nesta pasta)
- Salvo no GitHub: sim, com o sim do dono em 01/01/2027. O MP4 não vai para lá

## Pronto (não refazer)

- Roteiro e narração do dono (131,3 s, 406 palavras, 16 cenas), alinhados em `video3d.json`
- As 16 cenas, som, trilha, expressões e `MOMENTO`, revisados com `revisa` (nenhum quadro parado nem preto, laço certo, voz de 9 a 16 dB acima do fundo)
- `checagem.md`, lint e testes

## Falta

1. `confere --fala` não rodou: falta o `sherpa-onnx` nesta máquina. No lugar, a narração foi comparada com o som do MP4: 130 trechos no lugar, voz com mediana de 10 dB acima do resto

## Decisões e pedidos do dono neste vídeo

- Fazer o vídeo todo de uma vez, sem parar para aprovar imagens, e contar depois o gasto de tokens só do vídeo
- A criatura segue a do jogo, e não o "sino rachado" do roteiro

## Cenas

- Novas: todas menos `vazios`. Pronta: `vazios` (com a cidade e as criaturas somadas). Laço: em `outro-caminho` ele vem pela outra rua e os pés saem do chão, que é o primeiro quadro de `agarrado`
- Arquivo: `scripts/3d/cenas/bloodborne_invisivel.py`. Peças próprias em `scripts/3d/invisivel.py`: `criatura`, `gaiola`, `rua_i`, `cidade_i`, `olho_i`

## Cuidado

- `npm run studio -- variedade` acusa começo "acao" e final "decisao" repetidos nos últimos vídeos. Vem do roteiro pronto; avisar o dono
- `cumprimento` é o `de_chapeu` do Gundyr com o chapéu mais perto do peito, porque lá a mão fica a .6 da aba