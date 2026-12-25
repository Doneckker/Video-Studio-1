# Style Guide — Além da Fogueira

A sensação de cada vídeo: uma história contada ao redor da fogueira. Os valores implementados
estão em `src/config/theme.ts` (cores, fontes, movimento) e `src/config/layout.ts` (posições).

> As seções 3, 5 e 6 (cenário, layouts e apresentador) valem para o formato 2D. Vídeos de história são em
> 3D: ver "Formato: 3D ou 2D" no `CLAUDE.md` e `scripts/3d/README.md`.

## 1. Formato

| Item | Padrão |
| --- | --- |
| Resolução / proporção | 1080 × 1920, 9:16 |
| FPS | 30 |
| Arquivo | MP4 (H.264 + AAC) |
| Prioridade | YouTube Shorts (serve também para TikTok e Reels) |
| Duração | a que o assunto pede, sem enrolação |

Áreas cobertas pela interface dos apps (topo 210 px, base 380 px, coluna direita
x > 930 entre y 1000–1700) não recebem texto importante. Revise com `--safe-zones` no build.

## 2. Identidade visual

- Fantasia sombria medieval, aventura, linguagem cinematográfica.
- Luz quente de fogueira; contraste forte entre luz e sombra.
- Paleta: noite/carvão (`#0b0705`, `#140d09`), brasa (`#ff7a1a`), dourado (`#f2b84b`),
  vermelho-sangue (`#b3141b`), texto claro (`#fbf3e6`).
- Âmbar e dourado são luz e acabamento (bordas, reflexos, números); texto corrido é claro.
- Proibido: estética tecnológica/futurista, neon, interfaces "sci-fi", fundos genéricos.
- Exceção controlada: as cores de um jogo citado (ex.: rosa e ciano de Vice City no GTA 6)
  podem aparecer **só dentro dos elementos desse jogo** (a cidade ilustrativa, "GTA 6" escrito
  na tela), definidas em `GAME_COLORS` (`src/config/theme.ts`). Placas, legendas, painéis,
  apresentador e cenário continuam na paleta do canal. Vermelho-sangue marca alertas.

## 3. Cenário oficial (permanente)

Dois arquivos, usados em todos os vídeos, sem modificação:

- **Com quadro** (`background-with-frame.png`): o quadro de ferro exibe a mídia da notícia e
  também manchetes sem imagem e declarações, quando o texto cabe na janela.
  Área interna medida: x 128, y 532, 824 × 474 (`FRAME_WINDOW`). A faixa vermelha recebe o
  título da cena (`FRAME_BANNER`): até ~20 caracteres no tamanho cheio; até ~29 a letra diminui;
  acima disso quebra em duas linhas (nada é cortado). Títulos curtos leem melhor.
- **Sem quadro** (`background-without-frame.png`): céu, ruínas e fogueira livres para o
  apresentador, cartões flutuantes, manchetes com imagem e números. Painéis de manchete e
  citação no cenário aberto ficam centrados na altura do quadro (`FRAME_CENTER_Y`), nunca
  colados no topo com um vazio no meio da tela.

O motor só adiciona camadas: pulsação da luz da fogueira, brasas subindo, vinheta e um zoom
muito lento. O conteúdo das cenas (mídia no quadro, faixa, painéis) acompanha esse zoom para
continuar alinhado ao cenário; apresentador e legendas ficam fixos. A troca entre os dois cenários é uma fusão suave. A fogueira deve ficar visível na
maior parte do tempo (o apresentador fica à esquerda dela).

## 4. Tipografia

- Títulos, placas e números: **Cinzel** (serifada de inscrição romana/medieval), peso 800–900.
- Legendas e textos: **Alegreya Sans** Black/ExtraBold — humanista, forte e legível.
- Legendas em caixa alta, 3–4 palavras por vez, contorno escuro; a palavra falada fica em laranja
  brasa, nomes e números do roteiro em dourado.
- Fontes em `public/fonts/` (licença OFL).

## 5. Layouts de cena

| Layout | Cenário | Uso |
| --- | --- | --- |
| `host` | sem quadro | gancho com título de impacto; comentários do apresentador |
| `frame` | com quadro | imagens/capturas da notícia dentro do quadro oficial |
| `showcase` | sem quadro | imagem grande em cartão de ferro flutuante |
| `headline` | com quadro se couber | manchete real: veículo na faixa, data e título na janela; com imagem, painel no cenário aberto |
| `fact` | sem quadro | número em destaque com contagem |
| `quote` | com quadro se couber | declaração com autoria (faixa: "Declaração"); longa demais, painel no cenário aberto |
| `outro` | sem quadro | pergunta final + "Conta nos comentários" |
| `graphic` | conforme o tipo | animação: cena pronta (comparação, celular, pergaminho, bancada de testes, cartas…) |
| `effects` | sem quadro | animação com placa de título; no gancho, letreiro palavra por palavra |
| `motion` | sem quadro | animação montada com peças soltas (placa, carimbo, lupa, selo, contador…) |
| `stage` | sem quadro | apresentador grande perto da fogueira com peças no alto (pergunta final, conversa) |

Ritmo típico de um Short: gancho (`host`) → contexto com imagens (`frame`) → evidência
(`headline`/`fact`) → comentário (`host`) → o que é oficial (`frame`/`showcase`) → pergunta.
Não repetir o mesmo layout em sequência sem motivo.

Todas as animações, com foto e como escrever cada uma: `docs/ANIMACOES.md`.

Peças soltas (`src/elements/`): objetos do mundo da fogueira — madeira entalhada,
pergaminho, cera, ferro e ouro — com entrada de mola, impacto com poeira/tremor e brilho de brasa.
Roxo/azul de um jogo só no que representa o jogo (ônibus, nome, ícones). Desenho que recria algo real
(placa do jogo, post de rede social) leva o selo "Ilustração".

## 6. Apresentador oficial — Donecker

Personagem com chapéu de palha de aba larga e faixa vermelha, cabelo escuro espetado,
rosto com cicatriz, armadura escura segmentada, capa vermelha com brasão solar e espada grande
nas costas. Esse design é fixo.

- Só imagens do catálogo; nunca gerar poses novas, redesenhar ou espelhar (espelhar inverte
  cicatriz e brasão).
- Pose por contexto: introdução → bem-vindo; explicação → mãos abertas; evidência → apontando;
  revelação → surpreso; cautela/rumor → defesa; confirmação → joinha; conquista → sinal de vitória;
  energia/lançamento → avanço de combate; reflexão/pergunta → descanso com caneca; despedida → aceno;
  dúvida/mistério → reflexão; opinião firme → braços cruzados; humor/ironia → gargalhada;
  polêmica/indignação → irritado; desafio/confronto → posição de combate; começo de jornada →
  espada sobre o ombro; lore/documento → leitura; calma/paciência → meditação.
- Movimento sutil: respiração, leve balanço, salto suave acompanhando a intensidade da voz,
  "pop" curto na troca de pose. Desliza entre posições quando o layout muda.
- Nunca cobrir a informação principal; fica à esquerda, de pé sobre o chão do cenário.

## 7. Imagens externas

- Ordem de preferência: material oficial (ex.: capturas da página da Steam) → licenças livres
  (Wikimedia Commons, Openverse com uso comercial) → imagem fornecida manualmente.
- Todo item leva crédito na tela e entra em `CREDITOS.md` (descrição do vídeo).
- Selo "Imagem ilustrativa" em tudo que não for registro do fato narrado.
- Imagens ganham zoom/pan lento (Ken Burns) e uma leve correção quente para integrar ao cenário.

Cenas prontas (`graphic`) seguem as mesmas regras: ferro, brasa, dourado e pergaminho;
"telas" (celular, scanner) ganham acabamento de ferro e luz de brasa, nunca brilho azul de
ficção científica. Ilustrações são genéricas (sem logotipos nem arte copiada dos jogos) e levam
o selo "Imagem ilustrativa".

## 8. Movimento e edição

- Corte por cena acompanhando a narração, com clarão de brasa e "whoosh".
- Elementos entram com mola e saem nos últimos quadros da cena; nada fica parado.
- Mais de uma imagem por cena alterna com deslize + fusão.
- Efeitos discretos: nada que prejudique a leitura.

### Animações com placa de título

- Desenhadas em código no estilo do canal: ferro, madeira, pergaminho, cera, fogo e Cinzel.
  Capinhas de jogos são genéricas (cor + emblema), nunca capas reais; jogo "feito em massa" é
  cinza, todo igual, escrito JOGO.
- Azul da loja (`STORE` em `theme.ts`) só em elementos que representam a loja (ex.: placa STEAM).
- Gráficos são proporcionais e com base zero; a barra que "rasga o teto" rasga a moldura do
  gráfico, sem distorcer a proporção. Dados levam fonte no rodapé (`nota`).
- Impactos (carimbo, selo, estouro) tremem a tela por menos de meio segundo.
- Todo texto se ajusta ao espaço da peça: usar `useFitSize` (`src/lib/use-fit-size.ts`) em animação nova.

## 9. Narração e áudio

- A voz é a do personagem: jovem, calorosa e com energia de aventureiro contando uma história.
  Ele interpreta o que conta: empolgado com novidades, curioso diante de um mistério, surpreso
  com uma reviravolta, sério com o que é oficial, indignado com uma polêmica, sensível com uma
  notícia triste, irônico e divertido nos comentários, e cria expectativa antes de revelar algo.
- A emoção muda ao longo do vídeo, frase a frase, sem saltos bruscos e sem exagero. Nunca
  monótona, nunca grave demais, nunca caricata. Corpo e voz combinam (pose acompanha a emoção).
- Loudness normalizado sem achatar a dinâmica; pausas naturais, medidas pela emoção e pela
  pontuação, e respiro maior antes do fim.
- Trilha própria (alaúde, tambor, pad grave em Ré menor) muito baixa; ambiente de fogueira baixo.
- Efeitos próprios em todos os vídeos: whoosh nos cortes, impacto em números e no gancho,
  pergaminho em manchetes, lâmina em citações e no encerramento, estalo de brasa nas trocas de pose.

## 10. Texto e conteúdo

- Gancho forte nos 3 primeiros segundos.
- Frases curtas, linguagem de conversa ao redor da fogueira ("viajante").
- Rumores identificados como rumores; separar o que é oficial do que é especulação.
- Encerrar com pergunta simples que convide a comentar.
