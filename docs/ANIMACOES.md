# Animações prontas (2D)

Tudo o que já foi animado para o canal fica aqui e pode entrar em qualquer vídeo novo: é só escrever no roteiro e
trocar os textos. **Antes de criar uma animação, olhe este catálogo.**

São três formatos:

| Formato | Quando usar | No roteiro |
| --- | --- | --- |
| Cena pronta | a cena inteira já resolvida | `[grafico: cartas \| itens: …]` |
| Animação com placa de título | uma ideia forte por cena, com título no alto | `[animacao: Título \| carimbo: CANCELADO @ cancelou]` |
| Peças soltas | montar uma cena do seu jeito, com vários objetos | `[cena: …]` e uma linha `{placa: …}` por objeto |

Vídeos completos que usam cada um: `productions/gta6-downgrade-graficos` (cenas prontas),
`productions/steam-next-fest-cancelada` (placa de título) e `productions/fortnite-ia-all-in` (peças soltas).
Para ver todas em movimento: `npm run dev` → Estudio → `catalogo-animacoes`.

## Marcar o momento pela fala

A mesma marca vale nos três formatos, depois do `@` ou nas opções `em:`, `ate:` e `tempos:` das peças soltas:

| Marca | Quando |
| --- | --- |
| `palavra` | quando a narração diz a palavra (o começo dela basta: `correç` acha "correções") |
| `palavra#2` | na 2ª vez que ela aparece na cena |
| `palavra>` | quando a palavra termina |
| `palavra+0.3`, `palavra-0.2` | um pouco depois ou antes, em segundos |
| `1.5s` | tempo fixo, contado do início da cena |
| `inicio`, `fim` | começo da cena e fim da fala (em `ate:`, fim da cena) |

Palavra que não é dita na cena gera um aviso (⚠) na montagem.

- Trocar a pose do Donecker numa palavra: `reacao: surpreso @ palavra` na cena, ou uma linha
  `{pose: surpreso | em: palavra}`.
- `legendas: nao` esconde as legendas da cena; `nota: Fonte: …` mostra a fonte de um dado no rodapé.
- `carimbo`, `contador`, `calendario`, `selo` e `pergaminho` existem em mais de um formato, com desenhos diferentes:
  dentro de `[grafico: …]` é um texto daquela cena, como opção (`carimbo: X @ y`) é a animação, e entre chaves
  (`{carimbo: X | em: y}`) é a peça solta.

## Opções das peças soltas

- **Quando:** `em:` (entrada), `ate:` (saída; padrão = fim da cena) e `tempos:` (momentos de dentro, separados por `;`).
- **Onde:** `x:` e `y:` (centro, na tela de 1080×1920), `escala:` e `rotacao:`. `camada: frente` põe o objeto à frente
  do apresentador (o balão já fica).
- **Impacto:** `tremor: 12` (ou `sim`) treme a tela quando o objeto bate; `{tremor | em: palavra | forca: 18}` treme sozinho.
- O título de `[cena: …]` e `[palco: …]` não aparece na tela; ` / ` quebra a linha em placa, balão, pensamento e contador.

<!-- catalogo:inicio (gerado por `npm run animacoes`; não editar aqui) -->

## Cenas prontas

A cena inteira já vem montada: é só trocar os textos. `@palavra` faz cada texto entrar quando a narração diz a palavra.

![Foto de cada animação](animacoes/grafico.jpg)

| Nome | O que acontece | Como preencher |
| --- | --- | --- |
| `comparacao` | Cidade dividida em antes e depois, com lupa; o "depois" borra e um carimbo bate. | `itens`: palavras do título (a 1ª borra o "depois"; texto com "GTA" usa as cores do jogo) · `rotulos`: os dois lados · `carimbo` |
| `feed` | Celular com posts entrando um a um; a cidade ao fundo borra e ganha prédios surgindo do nada. | `titulo`: #tag do celular · `rotulos`: posts · `itens`: alertas (o 1º borra o fundo, o 2º faz os prédios surgirem) |
| `explosao` | Comentários voando por todo lado e uma palavra pegando fogo. | `itens`: comentários (emoji sozinho vira figura) · `titulo`: palavra que acende |
| `pergaminho` | Pergaminho que desenrola com uma lista, lida com lupa, e contadores ao lado. | `titulo`, `nota` (versão ou data) · `itens`: linhas · `rotulos`: contadores (número + texto; 0 fica vermelho) · `carimbo`: linha riscada com X |
| `laboratorio` | Bancada de testes com consoles escaneados um a um, checklist e carimbo. | `titulo`: placa · `rotulos`: consoles · `itens`: checklist · `carimbo` · `nota`: crédito do teste |
| `clima` | A mesma rua alternando sol forte e céu nublado, dentro do quadro oficial. | `titulo`: "PARTE 1: PARTE 2" · `rotulos`: estado 1 e estado 2 (início da troca) · usar com `fundo: quadro` |
| `dejavu` | Chapéu de caubói cai na moldura e a fita rebobina até um caso antigo. | `titulo`: "TEXTO / DESTAQUE" · `rotulos`: etiqueta do caso · `nota`: "2026 → 2019" (contador) |
| `cartas` | Três cartas em leque virando uma a uma, com desenho de lugar, horário ou clima. | `titulo`: placa · `itens`: cartas (a 1ª palavra fica pequena) |
| `escolha` | Pergunta final com duas opções em botões e faíscas subindo da fogueira. | `titulo` · `itens`: as duas opções |

Exemplos para copiar:

```markdown
[grafico: comparacao | itens: PIOROU@piorou; O JOGO?@jogo | carimbo: MITO?@mito | rotulos: ANTES; DEPOIS | pose: reflexao]
O visual piorou no jogo novo ou isso é só mito mesmo?

[grafico: feed | titulo: #SeuJogo | rotulos: FUNDO BORRADO?@postaram; CADÊ A DISTÂNCIA?@fotos; SURGIU DO NADA!@comparando | itens: FUNDO BORRADO@borrado; OBJETOS DO NADA@objetos | pose: apontando-direita]
Jogadores postaram fotos comparando tudo: fundo borrado e objetos surgindo do nada.

[grafico: explosao | titulo: POLÊMICA!@polêmica | itens: SÉRIO?!; NÃO ACREDITO; EU AVISEI; QUE ISSO?; 😡; 🔥🔥🔥; DE NOVO? | pose: irritado]
Aí as redes explodiram: polêmica na certa!

[grafico: pergaminho | titulo: NOTAS DO PATCH | nota: VERSÃO DE EXEMPLO | itens: Travamentos@notas; Salvamento; Clima; Missões@cinco | rotulos: 5 CORREÇÕES@cinco; 0 MUDANÇAS VISUAIS@nenhuma | carimbo: GRÁFICOS@visual | pose: leitura]
As notas do patch tinham só cinco correções, e nenhuma delas era no visual.

[grafico: laboratorio | titulo: O TESTE@testou | rotulos: CONSOLE A@primeiro; CONSOLE B@segundo; CONSOLE C@terceiro | itens: TEXTURAS@texturas; SOMBRAS@sombras; DESEMPENHO@desempenho | carimbo: TUDO IGUAL@igual | nota: Fonte do teste | pose: bracos-cruzados]
Alguém testou no primeiro, no segundo e no terceiro console: texturas, sombras, desempenho, tudo igual.

[grafico: clima | titulo: O CULPADO: O CLIMA@clima | rotulos: SOL@culpado; NUBLADO@muda | fundo: quadro | pose: defesa-bracos-abertos]
O culpado é o clima, que muda a luz inteira da cena.

[grafico: dejavu | titulo: JÁ ACONTECEU / ANTES@vez | rotulos: O CASO ANTIGO@antigo | nota: 2026 → 2019 | pose: descanso-com-caneca]
E não é a primeira vez: um caso antigo foi bem parecido.

[grafico: cartas | titulo: A DICA@dica | itens: MESMO LUGAR@lugar; MESMO HORÁRIO@horário; MESMO CLIMA@clima | pose: maos-abertas]
A dica é usar o mesmo lugar, o mesmo horário e o mesmo clima.

[grafico: escolha | titulo: E VOCÊ? | itens: COMPRO@compra; ESPERO@espera | pose: reflexao]
Então me diz: você compra agora ou espera a promoção?
```

## Animações com placa de título

Uma placa com o título no alto e a animação no meio. Dá para juntar mais de uma na mesma cena. `@ palavra` marca o momento principal. No `[gancho: …]`, o título vira um letreiro grande que entra palavra por palavra.

![Foto de cada animação](animacoes/animacao.jpg)

| Nome | O que acontece | Como preencher |
| --- | --- | --- |
| `enxurrada` | Capinhas de jogos caindo do céu e se amontoando; a placa da loja afunda. | nome na placa da loja |
| `pilha` | Caixas empilhando até estourar a viga do teto. | `@` = estouro |
| `contador` | Número grande que dispara do zero e trava com um estalo. | número + legenda · `@` = início da contagem |
| `carimbo` | Carimbo vermelho que bate na tela e faz tudo tremer. | texto · `@` = batida |
| `selo` | Selo de cera que cai com impacto. | texto · `@` = impacto |
| `faixa` | Faixa de tecido pegando fogo, com as letras derretendo. | "TEXTO / segunda linha" · `@` = início do fogo |
| `estandes` | Estandes de demonstração com as lanternas apagando uma a uma. | quantidade · `@` = primeira a apagar |
| `barras` | Gráfico de barras proporcional; a maior rasga o topo. | "rótulo = valor @ começo .. chegada", separados por `;` · `nota`: fonte do dado |
| `mesa` | Mesa de revisão soterrada por papéis; o carimbo escorrega. | texto do carimbo · `@` = escorregão |
| `pergaminho` | A declaração aparece escrita num pergaminho que desce. | só em `[citacao: …]`; o texto é a origem da frase |
| `esteira` | Forja que cospe jogos todos iguais, com um balão de fala. | texto do balão · `@` = balão |
| `calendario + dev` | Páginas voando até a data final; ao lado, um dev em pixel art sozinho no estande. | `calendario`: páginas separadas por `>` · `@` = última página · `dev` divide a área com o calendário (cada um funciona sozinho) |
| `faiscas` | Faíscas fortes subindo da fogueira. | combina com qualquer cena, inclusive a `[pergunta: …]` |

Exemplos para copiar:

```markdown
[animacao: Jogo que não acaba | enxurrada: STEAM | pose: defesa-bracos-abertos]
Todo dia chega uma enxurrada de jogos novos na loja.

[animacao: Tem jogo demais | pilha: @ demais | pose: reflexao]
O motivo é bem simples: tem jogo demais para todo mundo.

[animacao | contador: 12.345 jogos neste exemplo @ passou | pose: surpreso]
O número passou de doze mil, e ninguém esperava por isso.

[animacao: O evento | carimbo: CANCELADO @ cancelado | pose: surpreso]
E o evento mais esperado do ano foi cancelado de vez.

[animacao: Combinado | selo: PROMESSA @ promessa | pose: sinal-de-vitoria]
Fica aqui a promessa, selada na frente da fogueira.

[animacao: Acabou | faixa: GRANDE EVENTO / FEVEREIRO @ cancelou | pose: surpreso]
A empresa cancelou o evento que ia acontecer em fevereiro.

[animacao: Demos grátis | estandes: 6 @ apagaram | pose: espada-sobre-ombro]
As luzes se apagaram uma por uma, e a feira ficou vazia.

[animacao: Lançamentos | barras: ANO 1 = 21.170 @ antes .. mil; ANO 2 = 29.555 @ agora .. nove | nota: Fonte do dado aqui | pose: maos-abertas]
Antes eram vinte e um mil, e agora já são vinte e nove mil jogos.

[animacao: Sem dar conta | mesa: APROVADO @ não | pose: leitura]
A equipe de revisão simplesmente não deu conta de tanta coisa.

[citacao: "Uma frase dita de verdade, copiada da fonte." | autor: Quem disse | pergaminho: Origem e data | pose: bracos-cruzados]
A resposta oficial foi curta, e não convenceu muita gente.

[animacao | esteira: DE NOVO? @ mesmo | pose: irritado]
É jogo feito em massa, sempre com o mesmo rosto cansado.

[animacao: Próxima chance | dev | calendario: FEV > MAR > ABR > MAI > JUNHO @ junho | pose: meditacao]
A próxima chance dos estúdios pequenos é só em junho agora.

[pergunta: O que você achou? | faiscas | pose: maos-abertas]
Então me conta aqui embaixo: o que você achou dessa história?
```

## Peças soltas

Objetos que você posiciona e combina, um por linha entre chaves. Servem em `[cena: …]` (apresentador menor, à esquerda), em `[palco: …]` (apresentador grande, perto da fogueira) e por cima de qualquer outra cena.

![Foto de cada animação](animacoes/cena.jpg)

| Nome | O que acontece | Como preencher |
| --- | --- | --- |
| `placa` | Placa de madeira entalhada que despenca girando e crava no chão. | ` / ` quebra a linha · `estilo: queda` ou `close` (aproximação lenta) · `sub`: bilhete embaixo · `tremor` |
| `carimbo` | Carimbo vermelho que bate palavra por palavra. | `rotacao` |
| `balao` | Balão de grito que explode na frente do apresentador. | ` / ` quebra a linha · `tremor` |
| `onibus` | Ônibus voador cruzando a tela, nas cores do Fortnite. | `estilo: esquerda` muda o sentido |
| `calendario` | Folhas virando até o dia certo. | texto: mês · `valor`: dia · `sub`: ano · `tempos`: chegada |
| `jogo` | Nome do jogo em letras grandes, com fogos. | `sub`: faixa · `valor`: linha extra |
| `celular` | Celular com posts surgindo em sequência. | texto: #tag · `itens`: posts · `tempos`: momento de cada um |
| `lupa` | Lupa passando por cartões; cada um ganha um "?" vermelho. | `itens` (SKINS, PLACAS e MENUS têm desenho) · `tempos`: um por item, e um a mais acende todos |
| `selo` | Selo de cera que desce, trava no meio e some: algo que não se confirmou. | `sub`: título do documento · `tempos`: quando some |
| `microfone + ficha` | Microfone com canhão de luz e mesa de aposta com a ficha empurrada ao centro. | cada um funciona sozinho · `ficha`: texto · `tempos`: empurrão |
| `pincel + pensamento` | Pincel que paira e cai; balão de pensamento em nuvem. | cada um funciona sozinho · `pincel` com `tempos`: queda · `pensamento` com `estilo: direita` |
| `comentarios` | Chuva de comentários. | `itens` |
| `abaixo-assinado` | Pergaminho com assinaturas sendo escritas e um contador. | texto: título · `sub` · `valor`: número (ex.: +1.500) |
| `fogo` | Palavra pegando fogo. | `tremor` |
| `contador + silencio` | A cena escurece e a trilha baixa; o número dispara, trava e vira um resumo. | `contador`: resumo · `valor`: número exato · `itens`: texto durante a contagem · `sub`: legenda · `tempos`: trava · `silencio` com `ate` e `valor` (0 a 1) |
| `botoes` | Dois botões de escolha com "ou" no meio. | `itens`: 2 botões · `tempos`: quando surgem (2) e quando são ditos (2) |
| `textos na tela` | Placa, fogo, alerta, nome com cargo, data e fonte. | `{texto: … \| estilo: placa ou fogo}`, `{alerta: …}`, `{nome: … \| sub: cargo}`, `{data: …}`, `{fonte: …}` |

Exemplos para copiar:

```markdown
[cena: Placa | pose: apontando-direita]
{placa: ALÉM DA / FOGUEIRA | sub: “bilhete de exemplo” | estilo: queda | tremor: 12}
Essa placa caiu bem no meio do nosso acampamento.

[cena: Carimbo | pose: reflexao]
{carimbo: SERÁ VERDADE? | em: verdade | tremor: 8}
Mas será que é verdade o que estão contando por aí?

[cena: Balão | pose: posicao-de-combate]
{balao: AGORA / VAI | em: agora | y: 660 | tremor: 22}
E todo mundo gritou junto: agora vai de qualquer jeito!

[cena: Ônibus | pose: apontando-direita]
{onibus | y: 420}
O ônibus passou voando por cima da nossa fogueira hoje.

[cena: Data | pose: espada-sobre-ombro]
{calendario: DEZEMBRO | valor: 25 | sub: 2026 | tempos: dezembro}
Tudo isso aconteceu no fim de dezembro, bem no Natal.

[cena: Jogo | pose: sinal-de-vitoria]
{jogo: NOME DO JOGO | sub: NOVA TEMPORADA | valor: 5 DE DEZEMBRO}
Saiu a nova temporada, e o servidor quase não aguentou.

[cena: Celular | pose: reflexao]
{celular: #Fogueira | itens: Viu isso?; Olha só…; Não pode ser!; Cadê todo mundo? | tempos: poucas; horas; jogadores; desconfiar}
Em poucas horas, muitos jogadores começaram a desconfiar da história.

[cena: Lupa | pose: leitura]
{lupa | itens: SKINS?; PLACAS?; MENUS? | tempos: roupas; placas; menu; tudo | y: 740}
Olharam as roupas, as placas, até o menu. Tudo parecia estranho.

[cena: Selo | pose: defesa-bracos-abertos]
{selo: CONFIRMADO | sub: SERÁ? | tempos: nada}
Calma, porque até agora ninguém confirmou nada disso oficialmente.

[cena: Aposta | pose: maos-abertas]
{microfone | y: 520 | escala: 0.8}
{ficha: TUDO | tempos: tudo | y: 960}
O chefe disse que a empresa vai apostar tudo nessa ideia.

[cena: Ideia | pose: reflexao]
{pensamento: E SE / FOSSE EU? | em: sonha | x: 520 | y: 620}
{pincel | tempos: noite | x: 940 | y: 860}
Será que o artista sonha com isso à noite também?

[cena: Comentários | pose: irritado]
{comentarios | itens: SEM ALMA; SÉRIO?; CADÊ OS ARTISTAS?; QUE DECEPÇÃO; EU GOSTEI; DE NOVO NÃO!}
E aí choveu comentário de tudo quanto é lado do reino.

[cena: Abaixo-assinado | pose: irritado]
{abaixo-assinado: ABAIXO-ASSINADO | sub: Motivo do pedido | valor: +1.500 | em: até}
Teve até abaixo-assinado pedindo mudança, com muita gente assinando.

[cena: Fogo | pose: posicao-de-combate]
{fogo: ACABOU | em: acabou | y: 560 | tremor: 10}
E então, de uma hora para outra, acabou para sempre.

[cena: Recorde | pose: surpreso]
{silencio | ate: mesmo | valor: 0.6}
{contador: 19,4 / MILHÕES | valor: 19.436.387 | itens: JOGADORES ONLINE | sub: legenda do número | em: mesmo | tempos: milhões | tremor: 18}
Só que mesmo assim o jogo passou dos milhões de jogadores.

[palco: Pergunta | pose: descanso-com-caneca]
{botoes: E VOCÊ? | itens: PARO DE JOGAR; NEM LIGO | tempos: se; jogo; para; nem | y: 500}
Me diz: se o jogo mudar, você para de jogar ou nem liga?

[cena: Textos | pose: apontando-direita]
{data: 25 DE DEZEMBRO | y: 260}
{nome: NOME DA PESSOA | sub: Cargo dela | y: 400}
{texto: TEXTO DE FOGO | estilo: fogo | y: 560}
{texto: TEXTO NA PLACA | y: 700}
{alerta: ALERTA IMPORTANTE | y: 850}
{fonte: Fonte: veículo e data | y: 980}
Todo tipo de texto pode entrar na hora em que é falado.
```

<!-- catalogo:fim -->

## Regras

- São ilustrações desenhadas em código, no estilo do canal: nada de logotipo, capa real ou arte copiada. O que recria
  algo real (cidade, post, placa de jogo) leva o selo "Imagem ilustrativa" ou "Ilustração" e entra no `CREDITOS.md`
  como produção própria.
- Número, barra e contador sempre com a fonte do dado (`nota:` ou `{fonte: …}`).
- As cores de um jogo aparecem só nos objetos desse jogo.

## Criar uma animação nova

1. Desenhar o componente: `src/graphics/` (cena pronta), `src/effects/` (com placa de título) ou `src/elements/` (peça solta),
   e registrar no `index.tsx` da pasta. Posições em `src/config/layout.ts`, cores em `src/config/theme.ts`.
2. Leitura do roteiro, tempos e sons: `graphics.mjs`, `effects.mjs` ou `elements.mjs`, em `scripts/pipeline/`.
3. Acrescentar um exemplo em `scripts/animacoes/exemplos.mjs` e rodar `npm run animacoes`: ela entra neste catálogo.
