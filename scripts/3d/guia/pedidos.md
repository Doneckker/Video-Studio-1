# Pedidos do dono do canal

Ler inteiro antes de montar as cenas (etapa 2). Pedido novo entra aqui na mesma hora.

Aplicar já no próximo vídeo 3D e riscar daqui quando estiver feito.

- **Palavra partida na troca de cena.** Ouvido pelo dono no vídeo do cavaleiro-cebola (31/12/2026): "pedir" saiu "pe", silêncio, e o "dir" na cena seguinte. O `align.py` agora avisa quando a divisa cai
  em cima da voz (`AVISO: a voz ainda soa na divisa`). **Conferir:** rodar o `align.py` e não seguir com aviso sem ter olhado; o conserto é a `AMARRA`, no mesmo arquivo.
- **Para aprovar as cenas, bastam as imagens.** O dono só quer a prévia em vídeo se ela não gastar muito (31/12/2026). Ela já sai pronta do `revisa`: pode ir junto, mas sem render nem leitura
  a mais por causa dela.
- **Sentado, o pé encosta no chão, não entra nele.** Visto pelo dono na `motivo` do Gundyr (30/12/2026). Resolvido no vídeo do cavaleiro-cebola: usar `no_banco(t,altura,o,yaw)` (tronco ou degrau)
  ou `no_piso(t,o,yaw)` (no chão), em `pecas.py`, que dobram o joelho até a sola tocar em y = 0. `pes_no_chao` faz o mesmo em qualquer pose. A `sitp` e a `SIT` continuam furando o chão: não usar em cena nova.
- **Vale sempre: NPC importante parecido com o original.** Pedido no vídeo do Bloodborne (Padre Gascoigne genérico) e repetido no do homem do pote, em que a
  Malenia saiu como uma silhueta qualquer. Quem conhece o jogo precisa reconhecer o personagem na hora. **O mais próximo possível do original, sempre**, também nos objetos marcantes dele.
  **Se o roteiro disser o contrário** ("desenho nosso", "sem copiar o desenho"), esta regra vale mais: fazer parecido e avisar o dono (ele repetiu o pedido em 30/12/2026, no vídeo do Gundyr). Ver "NPCs importantes", em `cena.md`.
  **Regra do dono (28/12/2026): visual inventado ou escondido é só para pessoa de verdade** (jogador, streamer, criador), para não usar a imagem dela: silhueta, sem rosto.
  Do personagem de jogo só não se copia o arquivo (modelo, textura, imagem, música).

- **Vale sempre: todo braço preso a um corpo que aparece na tela.** Pedido no vídeo do Patches, que saiu com mãos soltas entrando pela lateral, uma manga cortada na janela e braços
  atravessando cabeça, poço e caixa. Nenhum braço atravessa parede, chão, objeto ou personagem, nem fica esticado, torcido ou dobrado ao contrário. Se só um braço aparece, algo na cena
  esconde o ombro (a borda de um poço, por exemplo).
  **Conferir:** `python3 scripts/3d/confere_bracos.py <slug>` e, no olho, imagens grandes do começo, do meio e do fim de **cada** cena. Miniatura não serve: foi nela que os defeitos passaram.
  O conferidor só mede quem ele conhece: Donecker, gente de `povo.py`, `trapaceiro` e `patches`. **Personagem novo com corpo próprio entra na lista `pronto`** de `confere_bracos.py`, senão sai "sem defeito" sem ter sido olhado.
  **Causas de sempre:** mão feita como peça separada (`luva`, em `truques.py`); `reach` para um ponto longe demais ou com o corpo no caminho; espada nas duas mãos (`grip`) e braços cruzados,
  que empurram o outro braço para dentro da cabeça ou do peito.

- **Vale sempre: objeto não voa nem some.** Pedido no vídeo da roupa do Elden Ring, em que o graveto largado de susto caía na frente de tudo e parecia parado no ar. Tudo que alguém segura fica
  na mão ou apoiado em alguma coisa, do começo ao fim da cena. Se for largado, a queda termina no chão, à vista, e o objeto continua lá. Trocou de plano sem corte: o objeto tem que estar nos dois.
  **Conferir:** quadros a cada 0,1 s no momento em que alguém pega, larga ou se assusta, e não só o começo, o meio e o fim. Depois da prévia, rodar
  `python3 scripts/3d/confere_saltos.py <slug>`: ele compara quadro com quadro e grava `out/<slug>/saltos.png` com o antes e o depois de tudo que surge, some ou pula.
  No vídeo da roupa, achou sete defeitos que passaram na olhada das imagens (cadeado que nascia na gaveta, calçola que pulava do cabide para a mão, folha de calendário que sumia).
  **Como resolver:** o objeto vem de algum lugar. Sai da caixa que se abre, de dentro do casaco ou de fora do quadro, já na mão; quem chega ou vai embora do jogo usa `some`.

- **Vale sempre: o fim do vídeo emenda no começo (laço).** Cobrado pelo dono no vídeo dos 23 minutos (31/12/2026), que terminava no relógio da última cena e recomeçava num corte seco. O da roupa do
  Elden Ring saiu com o mesmo defeito. O Short recomeça sozinho: o último quadro tem que ter a mesma pose, câmera, luz e lugar do primeiro, para ninguém notar onde o vídeo recomeça.
  **Como fazer:** planejar o laço ao montar a última cena, não depois. O último segundo volta para o plano do gancho, com um motivo dentro da história, usando a mesma função dele com o relógio
  `tt=u-D`. Se o roteiro pede um final quieto, o final acontece primeiro e a volta ao gancho vem depois da última palavra. Ver "Gancho e laço", em `aprendido.md`.
  **Conferir:** `estudio.py confere` e `revisa` dão `VER` quando a emenda muda mais que 65% de um corte comum (os vídeos com laço ficam em até 55%; sem laço, de 81% para cima). **Nas imagens para aprovação, contar ao dono como o fim volta para o começo.**

- **Vale sempre: quem está em pé pisa num chão que aparece na tela.** Pedido no vídeo dos 23 minutos (31/12/2026), em que a apresentadora flutuava na frente do palco: o pé estava na altura certa
  (y = 0), mas o `_palco()` termina em z = 5 e ela estava em z = 6,4. Altura certa não basta, o chão tem que chegar até embaixo do pé. Nenhum conferidor pega isso.
  **No teatro:** quem fica na frente da cortina precisa do `avental_palco()` (`cenas/dark_souls_23_minutos.py`), que estende o palco. `bob` positivo em quem está parado também tira o pé do chão.
  **Conferir:** em cada plano, olhar os pés e a borda do piso (palco, tablado, calçada, degrau, telhado).

- **Vale sempre: coisa moderna quando a cena pede.** Pedido no vídeo de Sekiro, em que a mídia do jogo parecia um livro numa estante de templo e os jogadores,
  camponeses. Falou de comprar jogo, internet, save, console ou jogador: mostrar a coisa moderna. O medieval fica para o que é do universo do jogo.
  **Já existe:** mídia do jogo (`caixa_jogo`, `disco_jogo` e `fileira`, em `moderno.py`), controle (`objetos.py`), televisão (`sala_tv` em `pecas.py`, `quadro_tv` em `gigantes.py`) e
  escritório (`lugares.py`). **Do vídeo da FromSoftware:** gente de roupa atual e aluno de uniforme (`HOJE`, em `povo.py`), loja de jogos, revista, videogame genérico, computador de tubo, disquete, moto,
  capacete e pátio de escola (`moderno.py`). **Do vídeo da jogadora que usa a mente:** celular, quarto de quem joga, sofá, televisão que mostra uma cena (`na_tv`), cadeira de rodas e loja vista da calçada (`moderno.py`).
  **Não usar mais como mídia de jogo:** a `caixa` preta com brasa (`objetos.py`), que parece livro, nem o trecho da loja na cena `panico`. A `caixa` continua valendo como símbolo no vídeo do Demon's Souls.
  **Conferir:** quem vê a cena sem som reconhece o objeto?

Já atendidos e valendo para todos os vídeos: dedos que se movem ("Mãos"), figurantes trabalhados ("Figurantes") e olhos
brilhando no tamanho e no formato dos olhos do personagem ("Olhos acesos").

## Regras

- Não mude rosto, roupa, cores ou proporção do boneco sem o dono do canal pedir.
- NPC importante é parecido com o original do jogo, mas modelado por nós em low poly, sem arquivo extraído do jogo.
- A arma do personagem também segue o original: ver a imagem dela antes de modelar e, nas cenas, mostrar a parte que a identifica (pedido de 02/01/2027: o facão do Yhorm é um cutelo curvo de lâmina larga, e só o cabo aparecia).
- Duração: cerca de 3 palavras por segundo com a voz do canal. Para 2min15, 405 palavras; o limite é 3 minutos.
