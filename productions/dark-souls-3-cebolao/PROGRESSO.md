# Progresso: dark-souls-3-cebolao

- Pasta e branch: Video-Studio-cebolao · claude/dark-souls-3-cebolao
- Etapa: concluído · MP4 entregue em 02/01/2027
- Salvo no GitHub: sim, na main com o sim do dono (02/01/2027)

## Pronto (não refazer)

- Roteiro, narração alinhada (142,67 s, com os respiros de `align.py`), checagem, cenas, expressões, textos, sons, trilha, `MOMENTO` e `DESC`.

## Falta

Nada.

Depois do final só mudou a lista `MOMENTO` (anotação, não muda imagem): não precisa renderizar de novo.
`confere --fala` não rodou: falta o `sherpa-onnx` e o modelo neste computador.

## Decisões e pedidos do dono neste vídeo

- "ja tem o cebolão nos arquivos do outro video, tu sabe disso": o Cebolão é o cavaleiro de `catarina.py`, com a armadura do jogo, e não a cebola literal descrita no roteiro.
- "pode": as 14 imagens aprovadas em 02/01/2027.
- "o machado do gigante parece um cutelo no original, tenta daixar mais parecido": `facao` refeito pela ficha da arma e pela imagem do Yhorm no trono (lâmina larga e curva, ferro enrolado nas costas, furo para a mão, as duas mãos nele).

## Criado neste vídeo

- `scripts/3d/siegward.py`: `yhorm` (com `y_pe`, `y_senta`, `y_joelho`, `brasas_y`), `facao`, `trono`, `sala_trono`, `tempestade` (Storm Ruler), `vento_e`, `canecao`, `sem_armadura` (ceroula e balde na cabeça).
- `catarina.py`: parâmetro opcional `arma=` (outra espada no lugar da `espadona`).
- No arquivo das cenas: `cozinha`, `caldeirao`, `concha`, `vapor`, `prisao`, `grade_c`, `encruzilhada`, `duas_portas`, `poco_dentro`, `demonio_f`, `corte_v`, `entrada_y`, `portas_y`, `casca` (armadura vazia).
- Personagens do zero: dois (Yhorm e o Siegward sem armadura).
- Laço: o Donecker encosta a caneca na da armadura vazia, a luz esquenta e corta para `gancho(u-D)`, que termina no primeiro quadro do vídeo.

## Problemas abertos e cuidados

- `facao`: a origem é o furo; usar `y_facao` (duas mãos, ponta no chão) ou `arma=` com `giro_facao` (lâmina erguida), e deixar a lâmina inteira no quadro. O dono aprovou o cutelo novo ("pode", 02/01/2027). `FA_CHAO` é ele caído, nas duas vezes em que o gigante tomba.
- O rosto do Siegward não foi confirmado em imagem do jogo: por isso o balde na cabeça.
- Depois que o gigante cai não há piada, ZZZ nem ronco: não acrescentar.
- `revisa`: os "saltos" que coincidem com corte de câmera e os "contato" de mão com caneca, colher ou barriga já foram olhados e não são defeito.

<!-- AUTOMATICO: escrito pelo estudio.py e pelo andamento.py, nao editar daqui para baixo -->

## Situação das cenas (automático)

- Anotado em 02/01/2027 02:39, depois de: `final`
- Aprovadas: todas
- Pontos que o `revisa` apontou: brinde 1, feliz-demais 5, ceroula 1, plaquinha 1, dois-ceboloes 1, demonio 1, barraquinha 1, sopa 2, cela 2, gigante 1, velho-amigo 1, duas-espadas 3, nome 2, ultimo-brinde 1

<!-- dados {"quando":"02/01/2027 02:39","pc":"21b3","commit":"e95ca33","cenas":{"brinde":["13235f39","13235f39"],"feliz-demais":["af4925b9","af4925b9"],"ceroula":["87ebd518","87ebd518"],"plaquinha":["0876b1b9","0876b1b9"],"dois-ceboloes":["1cefe9bc","1cefe9bc"],"demonio":["aa166a9a","aa166a9a"],"barraquinha":["14c0690f","14c0690f"],"sopa":["997ee6e6","997ee6e6"],"cela":["43394c18","43394c18"],"gigante":["c7ee32e4","c7ee32e4"],"velho-amigo":["819ab5c5","819ab5c5"],"duas-espadas":["a4b33477","a4b33477"],"nome":["32c790f2","32c790f2"],"ultimo-brinde":["eedbb48e","eedbb48e"]},"pontos":{"brinde":1,"feliz-demais":5,"ceroula":1,"plaquinha":1,"dois-ceboloes":1,"demonio":1,"barraquinha":1,"sopa":2,"cela":2,"gigante":1,"velho-amigo":1,"duas-espadas":3,"nome":2,"ultimo-brinde":1},"final":"5998bbb2","geral":"0a0d8b7b","pecas":"4b2afd66","fala":"20a79bd4","arquivo":"5998bbb2"} -->
