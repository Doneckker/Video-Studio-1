# Thumbs (YouTube Shorts e TikTok)

Ler só quando o pedido for thumb.

## Sistema novo: luz de verdade e composições por estilo

    python3 scripts/3d/thumbs/gera.py colar <pasta> --previa                       # todos os estilos, 1/3 do tamanho, segundos cada
    python3 scripts/3d/thumbs/gera.py colar <pasta> --estilo cine --formato shorts  # final, 1080x1920

Sai um PNG por estilo e formato e uma `comparacao.png`, já com o corte de cada rede e a miniatura do celular.

| Arquivo | O que faz |
|---|---|
| `luz.c`, `luz.py` | Render só das thumbs: sombra macia, luz rebatida, reflexo no metal e nos olhos, foco de lente. Pega as MESMAS malhas do vídeo, arredonda as quinas das caixas (dedos, botas) e alisa as curvas (chapéu, rosto). O motor do vídeo (`r.c`, `eng.py`) não muda |
| `boneco.py` | O MESMO Donecker de `don.py`, com acabamento para o close: mechas de cabelo, barba curta com volume, chapéu de palha trançada, cachecol com dobras e mãos de cinco dedos em luva de couro. Só a thumb usa |
| `cenario.py` | `ceu_noite` com lua, `castelo` em ruína, `pedra`, `labareda`, `fagulhas` e `bruma` |
| `titulo.py` | A frase em três linhas, com volume, tinta vermelha e a chama; `confere_fontes` e `confere_frase` |
| `cine.py` | Direção: `donecker_t` (o boneco pronto para o close), `esquema` de luz (`brasa`, `fogueira`, `misterio`, `epico`, `humor`, `terror`, `limpo`), `plano` de câmera (`close`, `medio`, `baixo`, `detalhe`), `feixes`, `revela`, `frase` e `confere` |
| `colar.py`, `porco.py`, `mente.py`, `pote.py`, `gta6.py` | Exemplos. `ESTILOS` liga cada estilo a uma função que recebe o formato e devolve peças, câmera, luz e textos |
| `gera.py` | Gera, confere e monta a folha de comparação |

### A frase (pedido do dono, vale sempre)

Quem vê a capa precisa entender de que vídeo se trata. Três linhas, de 4 a 9 palavras no total: contexto, acontecimento, contexto. Só a do meio fica em dourado sobre a tinta vermelha.

| Não | Sim |
|---|---|
| INÚTIL? | O MISTÉRIO DO / **COLAR INÚTIL** / DE DARK SOULS |
| FAKE? | ELA ATACA COM / **A MENTE** / EM ELDEN RING |
| CHEFÃO? | DIZEM: O ESTÚDIO / **DOS PORCOS** / FEZ DARK SOULS |

- Usar um dado do roteiro (número, objeto, quem fez o quê) e o nome do jogo ou do personagem. Escrever uma frase para cada roteiro; não reaproveitar as da tabela.
- Preencher `TITULO`, `ASSUNTO` e `frase`: `confere_frase` avisa frase vaga, sem o assunto, longa demais ou igual ao título. Ele não sabe se o fato está certo: conferir com `checagem.md`.
- Não prometer o que o vídeo desmente: o roteiro do colar termina em "sem segredo", então a capa não diz "O SEGREDO DO COLAR".
- Relato não confirmado leva "dizem". Em controvérsia, a frase não toma partido.
- Letra só de `TEMAS`. `confere_fontes` para o trabalho se faltar arquivo, peso ou acento, em vez de sair com outra letra.

### Composição

- **Vídeo novo:** copiar `colar.py`, trocar a cena e escolher o momento mais interessante do roteiro. Cada estilo tem pose, câmera, luz e frase próprias.
- **De perto:** o rosto dele e um objeto ou personagem que explica a frase. O chapéu ocupa quase toda a largura. Um terceiro elemento, no máximo, atrás e fora de foco.
- **O texto ocupa de y 1250 para baixo no Shorts e de y 1165 no TikTok.** Rosto, mãos e objeto ficam acima disso.
- **Donecker:** cabelo preto, chapéu com faixa vermelha, cicatriz, barba curta visível, cachecol e cinco dedos em cada mão. Passar `W` e `maos` para o `confere` avisar barba escondida ou mão aberta com dedo sumido. Se avisar, mudar a pose ou o enquadramento.
- **A cicatriz fica na bochecha esquerda dele** (direita da tela). Com o rosto virado para a direita ela some: preferir de frente ou virado para a esquerda, e não pôr objeto na frente dela.
- **Mão fechada vista de lado** vira um bloco de dedos colados. Virar os dedos para a câmera (`SEGURA`, em `colar.py`) e conferir no tamanho final: a prévia é pequena demais para ver isso.
- **Silhueta contra a lua** se lê melhor que personagem iluminado no fundo. Escura demais, a Malenia de elmo com asas virou um bode: deixar perto de metade da cor.
- **Touca, faixa ou óculos** não podem passar por cima das sobrancelhas: apagam a expressão.
- **Cada formato tem seu enquadramento:** `f` é `shorts` ou `tiktok`. No TikTok, chegar perto e mudar o ângulo, em vez de afastar a câmera.
- **`confere` avisa** texto fora da área livre, texto em cima de rosto ou objeto, e rosto pequeno ou cortado. Só publicar com `ok`.
- **Cenário fica facetado** (`peca(q,0)`), personagem fica liso (`peca(q)`): o contraste ajuda a separar os dois. `grupo` 0 a 3 dá a máscara de quem fica na frente dos raios.
- **Mão à mostra:** palma virada para a câmera (`pulso`) e longe do chapéu. Mão na frente de cabelo preto some.
- **Pessoa real na thumb:** só a sombra, preta contra parede acesa, com um gesto que se lê de longe (dedos na têmpora). As duas mãos na cabeça parecem desespero. Exemplo: `drama`, em `mente.py`.
- **Chefe atrás dele:** a cabeça com os olhos acesos contra a lua, logo acima do chapéu. Só o punho virou uma parede de blocos no tamanho do celular.
- **Olho lavado de branco** em câmera baixa é reflexo da luz principal: levar essa luz mais para o lado.
- **Luz perto de ouro estoura:** luz extra no objeto de até 1,5. Fundo frio separa melhor quando a cena é toda laranja.
- **Pontinhos no escuro** eram reflexo raro em material fosco. O render não espelha mais o que é fosco (`luz.c`).
- Os arquivos antigos (`base.py`, `sekiro.py`, `fromsoftware_porco.py`) continuam funcionando do mesmo jeito.

## Sistema anterior

A ordem dos textos (nome do jogo, uma palavra, faixa) vale só para as thumbs já feitas assim. Nas novas, seguir "A frase", acima.

`python3 scripts/3d/thumbs/<video>.py <pasta de saida>` gera `thumb-shorts.png`, `thumb-tiktok.png` (1080x1920) e `simulacao-cortes.png`.
`thumbs/base.py` tem os textos, a faixa e a simulação; cada vídeo tem um arquivo com a cena (exemplo: `thumbs/sekiro.py`).

- **Usar os modelos do vídeo:** personagens, cenário e objetos que o vídeo já criou (`japao.py`, `povo.py`, `cenas/<slug>.py`), para a thumb e o vídeo mostrarem a mesma coisa.
- **A letra segue o tema do vídeo** (pedido do dono, vale sempre). `TEMAS`, em `thumbs/base.py`, liga cada tema às fontes: `japao` é pincelada de tinta (Protest Revolution e Potta One),
  `medieval` é a do canal (Cinzel e Alegreya Sans). Tema novo: baixar fonte livre (OFL) que tenha `Ê`, `Ã` e `Ç`, guardar em `public/fonts` com a licença e acrescentar a linha.
- **Chamativa:** rosto grande, uma cor forte e lisa atrás dele (no Sekiro, a lua vermelha), poucos elementos, e a ação no meio (aqui, a vida dos doentes entrando nas mãos dele).

**Modelo aprovado pelo dono, já publicado no YouTube: `thumbs/sekiro.py`.** Manter nas próximas: a mesma ordem (nome do jogo, palavra, rosto, ação, faixa), os mesmos
tamanhos e as posições de `FMT['shorts']`. O corte real na página do canal foi de 2:3 (1080x1620), igual ao da simulação. Mudam a cena, a cor de fundo, a palavra e a letra do tema.
Acessório que o Donecker usa no vídeo (no Sekiro, o braço de madeira) aparece também na thumb.

Segundo exemplo: `thumbs/fromsoftware_porco.py` (letra `medieval`, raios laranja, dois rostos na frente e o cavaleiro atrás). O objeto que explica a frase da faixa (ali, o prato) fica acima dela, nunca tampado.
Relato não confirmado leva "dizem" também na thumb. Importar `letreiro` e `faixa` de `base` depois da cena do vídeo, que pode ter funções com o mesmo nome.

**Para chamar mais atenção** (estilo escolhido pelo dono na thumb do porquinho, no lugar da versão sem raios e com frase longa; feito com a skill `yt-package`, ainda sem número de cliques): faixa curta, de 2 ou 3 palavras em uma linha, que a skill confere com
`python3 .claude/skills/yt-package/title.py --title "..." --thumb "PALAVRA FAIXA"`; `raios()` no fundo; `contorno()` claro em volta de quem importa, com `silhueta()`; e alguém encarando a câmera.
Frase que só descreve a cena ("JANTAR SERVIDO") dispensa o "dizem", porque não afirma o relato.

Pedidos do dono na época: nome do jogo no topo, uma palavra bem grande que dê curiosidade, faixa vermelha com frase curta e um cenário que conte a história.
O texto não repete o título. Sem borda desfocada e sem barra preta. No Shorts só aparece de y 150 a 1770; no TikTok, o que importa fica de y 240 a 1680.
Sempre olhar a simulação antes de mandar. Fumaça sobre rosto e nas bordas não funcionou em tamanho de celular.
