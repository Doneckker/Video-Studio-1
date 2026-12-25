# Processo de produção

Roteiro → plano → pesquisa → narração → montagem → render. Cada etapa grava um arquivo em
`productions/<slug>/` que pode ser revisado e editado antes da próxima.

```bash
npm run studio -- new meu-video          # cria productions/meu-video/roteiro.md (modelo)
npm run studio -- make meu-video         # todas as etapas e o MP4 em out/meu-video/
```

Etapa por etapa:

```bash
npm run studio -- plan meu-video [--force]
npm run studio -- research meu-video [--ai] [--refresh]
npm run studio -- voice meu-video [--voice=pt-BR-FranciscaNeural] [--rate=+6%] [--provider=elevenlabs]
npm run studio -- build meu-video [--safe-zones]
npm run studio -- render meu-video
npm run studio -- status meu-video
```

Revisão no navegador: `npm run dev` → pasta **Producoes** → `prod-<slug>`.

## 1. Roteiro (`roteiro.md`)

```markdown
---
titulo: GTA 6 no PC? O mistério da Steam
tema: GTA 6 no PC
pesquisa: Rockstar Steam GTA 6 PC
voz: pt-BR-AntonioNeural
---

[gancho: GTA 6 no PC?]
Frase de abertura.

[quadro: O que apareceu | imagem: Grand Theft Auto V]
Texto narrado enquanto as imagens aparecem no quadro.

[numero: 44 | rotulo: entradas no SteamDB]
[manchete | imagem: Grand Theft Auto IV]          (manchete buscada automaticamente)
[manchete: Título real | fonte: Veículo | data: 09/12/2026]
[citacao: "Frase exata" | autor: Pessoa, cargo]
[apresentador: Calma, viajante | pose: defesa-bracos-abertos]
[destaque: Título | midia: productions/slug/media/minha.png | credito: Fonte]
[pergunta: Pergunta exibida no cartão final]
[quadro: Título | emocao: serious]                (emoção da voz na cena inteira)
[excited] Você não vai acreditar no que aconteceu! (emoção a partir deste ponto)
[curious] Tudo começou... [surprised+] E então!   (troca no meio do parágrafo; + forte, - suave)
O preço *dobrou*.                                 (ênfase numa palavra)
[grafico: comparacao | itens: PIOROU@piorou; O GTA 6?@GTA | carimbo: MITO?@escondido]
                                                  (gráfico animado; ver "Gráficos animados")
[apresentador: Calma | pose: reflexao | reacao: surpreso@escondido]
                                                  (troca a pose quando a fala diz a palavra)
<!-- comentários de uma ou várias linhas (apuração, fontes) não entram no vídeo -->
```

As tags de emoção nunca são faladas nem aparecem nas legendas (ver seção 4).

Cenas animadas (`[cena: …]` e `[palco: …]`) levam elementos desenhados pelo motor, um por linha
entre chaves (`{placa: …}`, `{lupa | …}`) — ver a seção [Cenas animadas](#cenas-animadas).
Comentários `<!-- … -->` (inclusive de várias linhas, como a lista de fontes) não são narrados.

Opções em qualquer cena: `pose`, `fundo: quadro|aberto`, `destaque: palavra, palavra`,
`imagem: consulta; outra consulta`, `midia`, `ilustrativa: sim`, `nota: Fonte: …` (rodapé
das animações), `legendas: nao`, `reacao: pose @ palavra` (troca de pose quando a palavra é falada;
`@ fim` = depois da última palavra). Texto sem marcação vira cenas automáticas (um parágrafo
por cena; parágrafos longos são divididos em frases). Comentários `<!-- … -->` (inclusive de
várias linhas) são ignorados: use-os para registrar as fontes da apuração.
`fundo:` fixa o cenário; sem ele, manchete sem imagem e citação vão para o quadro quando cabem
(seção 5).

### Animações com placa de título

Para roteiros com storyboard, a cena recebe animações desenhadas em código (`src/effects/`,
no estilo do Style Guide, sem imagens de terceiros). Uma cena `gancho`/`apresentador`/`quadro`/
`destaque` com animação vira o layout `effects`: animação na área central, placa de
título no topo e apresentador menor à esquerda; `[animacao: Título | …]` cria a cena direto.
No gancho, o título vira letreiro grande que entra palavra por palavra junto com a fala.

`@ palavra` amarra o momento principal à primeira palavra da cena que começa assim
(`@ 1.5s` = tempo fixo; `@ fim` = fim da fala da cena). O build converte as marcas em
segundos, gera os efeitos sonoros e os impactos que tremem a tela.

| Opção | Animação | Momento (`@`) |
| --- | --- | --- |
| `enxurrada: STEAM` | capinhas caindo do céu e se amontoando; a placa da loja afunda | — |
| `pilha: @ palavra` | caixas empilhando até estourar a viga do teto | estouro |
| `contador: 29.555 rótulo @ palavra` | número dispara de 0 e trava com estalo (topo da tela) | início da contagem |
| `carimbo: TEXTO @ palavra` | carimbo vermelho batendo, a tela treme | batida |
| `selo: TEXTO @ palavra` | selo de cera caindo com impacto | impacto |
| `faixa: TEXTO / rótulo @ palavra` | faixa de tecido pegando fogo, letras derretendo | início do fogo |
| `estandes: 6 @ palavra` | estandes de demo com lanternas apagando uma a uma | primeira a apagar |
| `barras: 2025 = 21.170 @ a .. b; 2026 = 29.555 @ a .. b` | barras proporcionais; a maior rasga o topo | sobe em `a`, chega ao valor (ou rasga) em `b` |
| `mesa: APROVADO @ palavra` | mesa soterrada por papéis; o carimbo escorrega | escorregão |
| `pergaminho: origem` (em `citacao`) | a citação num pergaminho descendo | — |
| `esteira: TEXTO @ palavra` | forja cuspindo jogos genéricos; balão de fala | balão |
| `calendario: FEV 2027 > … > JUN 2027 @ palavra` | 1ª página riscada, páginas voando até a última | última página |
| `dev` | dev em pixel art sozinho num estande vazio (divide a área com o calendário) | — |
| `faiscas` | faíscas fortes subindo da fogueira | — |

Exemplo completo: `productions/steam-next-fest-cancelada/roteiro.md`. Dados (barras, contador)
levam a fonte em `nota:`; animações são ilustrações e entram no `CREDITOS.md` como produção própria.

### Gráficos animados (`[grafico: tipo]`)

Cenas em que o motor desenha a animação inteira (sem imagem pesquisada), em `src/graphics/`,
com os textos sincronizados à narração. Cada texto pode levar `@palavra`: ele entra quando a
narração diz essa palavra (a primeira ocorrência depois do texto anterior da mesma lista; o
começo da palavra basta, então `@correç` acha "correções"). Textos sem `@` ficam entre os vizinhos que têm; numa lista sem
nenhum, entram em sequência logo no começo da cena. A montagem (`build`) converte tudo em
segundos e avisa (⚠) quando a palavra não aparece na fala da cena.

Grupos de texto: `titulo`, `itens` (lista com `;`), `rotulos` (lista), `carimbo` e `nota`.

| Tipo | Animação | Como usa os textos |
| --- | --- | --- |
| `comparacao` | cidade ilustrativa dividida ANTES/DEPOIS, lupa em movimento desde o 1º quadro, o "depois" borra, palavras grandes e carimbo com tremor | itens: palavras do título (a 1ª também borra o "depois"; texto com "GTA" usa as cores do jogo) · rotulos: os dois lados · carimbo |
| `feed` | celular com posts de comparação entrando um a um; cidade ao fundo borra, perde distância de visão e ganha prédios surgindo do nada | rotulos: posts · itens: alertas (o 1º borra o fundo, o 2º faz prédios surgirem; entre os dois a visão encurta) |
| `explosao` | notificações e balões de comentário voando, palavra pegando fogo | itens: comentários (emoji sozinho vira figura) · titulo: palavra que acende |
| `pergaminho` | notas oficiais num pergaminho que desenrola, lidas com lupa, e contadores ao lado | titulo, nota (versão/data) · itens: linhas · rotulos: contadores ("7 CORREÇÕES": número + texto; 0 fica vermelho) · carimbo: linha riscada com X |
| `laboratorio` | bancada com consoles (silhuetas genéricas, sem logotipo) escaneados um a um, checklist e carimbo | titulo: placa · rotulos: consoles · itens: checklist · carimbo · nota: crédito do teste |
| `clima` | a mesma rua (ilustrativa) alternando sol forte e céu nublado, dentro do quadro oficial | titulo "PARTE 1: PARTE 2" · rotulos: [estado 1, estado 2 (início do ciclo)] |
| `dejavu` | chapéu de caubói cai na moldura, fita rebobina até o caso anterior | titulo "TEXTO / DESTAQUE" · rotulos: etiqueta do caso · nota "2026 → 2019" (contador) |
| `cartas` | três cartas em leque virando uma a uma (ícone pela palavra: lugar, horário, clima) | titulo: placa · itens: cartas ("MESMO LUGAR": 1ª palavra pequena) |
| `escolha` | pergunta final com duas opções em botões e faíscas subindo da fogueira | titulo · itens: as duas opções |

Posições (gráfico, apresentador e legendas) em `GRAPHIC_LAYOUTS` (`src/config/layout.ts`);
efeitos sonoros de cada tipo em `GRAPHIC_SFX` (`scripts/pipeline/graphics.mjs`). Tudo o que é
desenhado leva o selo "Imagem ilustrativa". Para criar um tipo novo: componente em
`src/graphics/`, registro em `GRAPHICS` (`src/graphics/index.tsx`), posições e efeitos.
Exemplo completo: `productions/gta6-downgrade-graficos/roteiro.md`.

## 2. Plano (`plan.json`)

- Define layout, cenário (quadro para `frame`, aberto para o resto) e pose de cada cena.
- Pose: pontuação por palavras-chave do catálogo + afinidade com o layout + afinidade com a
  emoção de abertura da cena − repetição; evita a pose da cena anterior e da seguinte. `pose:` no roteiro fixa a escolha.
- Destaques das legendas: nomes próprios e números.
- Consultas de imagem: `imagem:` do roteiro ou nomes próprios da cena (manchetes usam o tema).
- `--force` refaz a partir do roteiro, reaproveitando imagens e manchetes já pesquisadas.

## 3. Pesquisa

| Fonte | Para quê | Licença registrada |
| --- | --- | --- |
| Google Notícias (RSS, últimos 30 dias) | notícias atuais, veículo, data, link | — (só título/veículo citados) |
| Wikipédia (pt/en) | contexto de nomes e termos | — |
| Steam (API da loja) | capturas e arte oficiais de jogos | material oficial de divulgação |
| Wikimedia Commons | fotos e imagens com licença livre | CC0 / CC BY / CC BY-SA / domínio público |
| Openverse | fotos com licença para uso comercial | CC (marcadas como ilustrativas) |

Fontes escritas à mão (ex.: apuração feita numa sessão do Claude Code) vão em
`productions/<slug>/fontes.md`, uma por linha começando com `- `; o build as inclui no
`CREDITOS.md`.

Saídas: imagens em `public/productions/<slug>/media/`, `research.json`, `checagem.md` (cada
afirmação com número, data ou declaração ao lado de possíveis fontes, notícias com data e alerta
de notícia antiga) e, no build, `CREDITOS.md`.

`--ai` acrescenta a checagem com o Claude e busca na web (`scripts/pipeline/ai-check.mjs`):
cada afirmação recebe status (confirmado, não confirmado, contraditório, rumor, desatualizado),
fontes e sugestão de correção. Credenciais: `ant auth login` ou `ANTHROPIC_API_KEY`.
Modelo: `claude-opus-5-5` (troque com `STUDIO_AI_MODEL`).

**Sempre** leia `checagem.md` antes de publicar e ajuste o roteiro se algo não se confirmar.
Uma imagem errada ou fraca pode ser trocada no `plan.json` (`media`) — o crédito vai junto.
Enquadramento (`fit`): a imagem preenche o quadro (`cover`) quando o corte mantém ao menos 70%
dela; retratos (proporção abaixo de ~1,2) e panorâmicas ou logos (acima de ~2,5) entram inteiros
(`contain`, sobre fundo desfocado). A regra fica em `scripts/lib/media-fit.mjs`; mídia sem `fit`
(ex.: `midia:` no roteiro) é enquadrada no build. Para forçar, edite `fit` no `plan.json`.

## 4. Narração

### ElevenLabs (padrão) — voz oficial do Donecker

- Voz: `o1OFbwdvCgUIEgO4HfqF` (substituiu a Gyro - PT-BR em dez/2026), modelo **`eleven_v4`**, endpoint
  "Create speech with timing" (`/v1/text-to-speech/{voz}/with-timestamps`), que devolve o
  tempo de cada caractere para legendas e animação da fala. Código: `scripts/pipeline/elevenlabs.mjs`.
- **Chave:** `npx -y @elevenlabs/cli@latest onboard init` cria o `.env` (ignorado pelo git) e
  `onboard check` confere a chave. Ela fica só em `ELEVENLABS_API_KEY` (começa com `sk_`; o "ID
  da chave" não funciona). Precisa da permissão Text to Speech. Modelo: `.env.example`.
  No ambiente de nuvem do Claude Code, a chave fica nos segredos de rede do ambiente
  (injetada pelo proxy em `api.elevenlabs.io`) e o `.env` guarda só `proxy-injected`.
- **Plano:** vozes da biblioteca (como a voz oficial) só podem ser usadas pela API em plano pago; no
  plano gratuito a API responde 402 e a etapa para com essa explicação.
- Trocas: `ELEVENLABS_VOICE_ID` / `--voice=ID` e `ELEVENLABS_MODEL` (no `.env` ou no comando).
  `--provider=edge` volta para o edge-tts (gratuito).
- **Modelos** (testados com chamadas reais em dez/2026):

| Modelo | Audio tags de emoção | `language_code` | Contexto entre cenas | Observação |
| --- | --- | --- | --- | --- |
| `eleven_v4` (padrão) | sim, não são faladas | sim | sim (`previous_text`/`next_text`) | maior variação emocional em pt-BR nos testes |
| `eleven_v3` | sim, não são faladas | sim | não usado | emoções mais discretas (curioso ≈ neutro) |
| `eleven_multilingual_v2` | **não** (lê as tags em voz alta) | não aceita | sim | recebe texto puro |

- **Emoções no v4:** cada mudança de emoção vira uma audio tag antes do trecho
  (`[excited]`, `[curious]`, `[surprised]`, `[angry]`, `[sad]`, `[serious]`, `[dramatic]`,
  `[sarcastic]`, `[happy]`, `[nervous]`, `[confident]`, `[whispers]`, `[amused]`,
  `[disappointed]`); neutro não leva tag. Emoções suaves vindas de pistas fracas do texto vão
  sem tag (leitura natural); tags escritas no roteiro sempre vão. Ênfase (`*palavra*`) vira
  MAIÚSCULAS; pausas longas viram "…". As tags são interpretadas pelo modelo e dependem da voz.
  Prosódia, ganho e filtro de sussurro do edge-tts não são aplicados (o modelo interpreta).
- As tags aparecem no alinhamento devolvido com ~0,05 s e são removidas antes das legendas; o
  silêncio das pontas de cada cena é cortado e os tempos das palavras ajustados.

### Narração gerada fora do estúdio (`import-voice`)

Para usar um áudio feito no site da ElevenLabs (ou gravado):

1. Gere o áudio com **exatamente as palavras do roteiro**. Tags de emoção (`[excited]`...)
   podem ser usadas no site, mas nenhuma palavra pode mudar, sair ou entrar.
2. `npm run studio -- import-voice <slug> caminho/do/audio.mp3`
3. `npm run studio -- build <slug>` e `npm run studio -- render <slug>`.

O estúdio envia o áudio e o texto à ElevenLabs Forced Alignment (`/v1/forced-alignment`), que
devolve o tempo de cada palavra. Com isso recalcula o início de cada cena (0,25 s antes da
primeira palavra), legendas, trocas de pose, efeitos e a animação da fala; o volume é
normalizado (−15 LUFS). Se faltar palavra ou o texto não bater, a etapa para com a explicação.
Requer a permissão **Forced Alignment** na chave (ElevenLabs → API Keys).

### edge-tts (alternativa gratuita: `--provider=edge`)

- Vozes neurais pt-BR via `edge-tts` (sem chave, requer Python + internet):
  `pt-BR-AntonioNeural` (padrão do edge), `pt-BR-FranciscaNeural`,
  `pt-BR-ThalitaMultilingualNeural`. Instalação: `pip install edge-tts`.
  Vozes multilíngues também falam pt-BR: `en-US-AndrewMultilingualNeural`,
  `en-US-BrianMultilingualNeural`, `en-AU-WilliamMultilingualNeural`,
  `it-IT-GiuseppeMultilingualNeural` (`voz:` no roteiro ou `--voice=`).
- Ajustes de pronúncia ficam em `SPOKEN` (`scripts/pipeline/voice.mjs`), sem mudar as legendas.

### Interpretação (emoção da voz)

Antes de gerar o áudio, a etapa `voice` analisa o roteiro frase a frase e grava
`productions/<slug>/interpretacao.md`: cada trecho com emoção, intensidade, de onde ela veio
e a prosódia aplicada. Para revisar só a análise, sem gerar áudio:
`npm run studio -- interpret <slug>`.

**Emoções** (tags em inglês; nomes em português também valem, ex. `[surpreso]`):
`neutral`, `excited`, `curious`, `surprised`, `angry`, `sad`, `serious`, `dramatic`,
`sarcastic`, `happy`, `fearful`, `confident`, `whispering`, `amused`, `disappointed`.
Intensidade: `[tag-]` suave, `[tag]` normal, `[tag+]` forte. Ênfase: `*palavra*`.

**De onde vem a emoção** (nesta ordem):
1. tag no roteiro: `[excited]` vale até a próxima tag da cena; `emocao:` vale para a cena;
   `(surpreso)` no começo da frase continua funcionando;
2. análise com IA (`interpret --ai` ou `voice --ai`, grava `interpretacao.json`; precisa de
   `ant auth login` ou `ANTHROPIC_API_KEY`). O Claude lê o roteiro inteiro e escolhe pelo contexto;
3. análise do texto: expressões em português ("não vai acreditar" → surpresa, "absurdo" →
   indignação, "oficialmente" → sério, "adiado" → decepção, "cá entre nós" → sussurro...),
   pontuação e posição (o gancho abre empolgado; a despedida é alegre). Pistas fracas saem
   suaves, e a emoção detectada se estende, mais leve, à frase seguinte;
4. tipo da cena (manchete e citação: sério; número: confiante; pergunta: curioso) ou pose.

**Como cada serviço recebe a emoção** (`scripts/pipeline/emotion.mjs`):

| Recurso | edge-tts | ElevenLabs v4 / v3 |
| --- | --- | --- |
| Emotion tags | não aceita: convertidas pela camada de interpretação | aceita audio tags (`[excited]`, `[whispers]`...) |
| Velocidade, tom, volume | sim, por trecho (`rate`, `pitch`, `volume`) | pela interpretação do modelo |
| Intensidade | escala da prosódia + ganho em dB aplicado no áudio | pela tag e pelo texto |
| Pausas | silêncio das pontas cortado; pausa medida por emoção e pontuação | reticências |
| Ênfase | o trecho da palavra é dito mais lento e mais forte | palavra em MAIÚSCULAS |
| Sussurro | filtro de áudio (som de ar) sobre a voz | `[whispers]` |
| SSML (`<break>`, `<emphasis>`, estilos) | recusado pelo serviço (testado) | — |

No edge-tts, além da prosódia, a interpretação muda a pontuação falada (frase empolgada,
surpresa ou indignada termina em "!"; o suspense termina em "…"), divide a frase dramática
em preparação + pausa + revelação e dá um respiro maior quando o clima muda muito. As legendas
usam sempre o texto original. O ajuste fixo do personagem (`CHARACTER`) mantém a voz jovem.
Os perfis (`EMOTIONS`) são contidos de propósito: emoção clara, sem caricatura.

A voz também mexe no corpo: a pose de cada cena leva em conta a emoção com que ela abre, e
uma virada de emoção no meio da cena (surpresa, empolgação, ironia...) troca a pose naquele
momento. O áudio final é normalizado em duas passagens em modo linear (−15 LUFS), para manter
a diferença de volume entre as emoções. Os tempos por palavra e a intensidade da voz quadro a
quadro continuam alimentando legendas e a animação da fala.

**Comparar:** `npm run studio -- voice <slug> --sem-emocao` gera a mesma narração toda neutra.
Demonstrações: `productions/demo-emocoes` (história fictícia com várias emoções) e
`productions/demo-galeria-emocoes` (a mesma frase nas 15 emoções).


## Cenas animadas

Para roteiros que descrevem o visual de cada cena (placa caindo, carimbo, lupa, contador…), o motor
desenha os elementos em `src/components/graphics/` — madeira, pergaminho, ferro e brasa, sem imagem
gerada por IA — e sincroniza cada um com uma palavra da narração. Exemplo completo:
`productions/fortnite-ia-all-in/roteiro.md`.

```markdown
[cena: Gancho | pose: apontando-direita | destaque: Fortnite]
{onibus | y: 250 | escala: 0.75}
{placa: DON'T PICK THE FLOWERS… / OR ELSE! | sub: “Não colha as flores…” | estilo: queda | tremor: 12}
{carimbo: FEITA POR IA? | em: Fortnite}
{balao: ALL-IN / EM IA | em: em | tremor: 22}
{pose: posicao-de-combate | em: guerra}
Essa placa colocou o Fortnite inteiro em guerra.
```

- `[cena: título]` → layout `motion` (elementos em destaque, apresentador menor à esquerda, legendas à
  direita). `[palco: título]` → layout `stage` (apresentador grande perto da fogueira, elementos no alto).
  O título não aparece na tela: o texto visível vem dos elementos.
- **Quando:** `em:` (entrada), `ate:` (saída; padrão = fim da cena) e `tempos:` (momentos internos,
  separados por `;`) aceitam uma palavra da fala (`placas`), a 2ª ocorrência (`placas#2`), o fim da palavra
  (`guerra>`), deslocamento (`nova-0.15`, `Tim+0.3`), segundos (`1.2s`), `inicio` ou `fim`. Palavra não
  encontrada gera aviso no build e usa o início da cena.
- **Onde:** `x:`, `y:` (centro, em 1080×1920), `escala:`, `rotacao:`; padrões em `GRAPHIC_SPOTS`
  (`src/config/layout.ts`). `camada: frente` põe o elemento à frente do apresentador (o balão já fica).
- `tremor: 12` (ou `sim`) treme a tela no impacto do elemento; `{tremor | em: palavra | forca: 18}` sozinho.
- `{pose: surpreso | em: milhões}` troca a pose do Donecker na palavra (só poses do catálogo).
- Texto com ` / ` quebra a linha (placa, balão, pensamento, contador).

| Elemento | O que faz | Opções principais |
| --- | --- | --- |
| `{placa: texto}` | placa de madeira entalhada (selo "Ilustração") | `estilo: queda` (despenca girando e crava no chão) \| `close` (aproximação lenta); `sub:` bilhete abaixo |
| `{carimbo: texto}` | carimbo vermelho que bate, palavra por palavra | `rotacao:` |
| `{balao: texto}` | balão de grito que explode (à frente do apresentador) | `tremor:` |
| `{onibus}` | ônibus voador nas cores do jogo cruzando a tela | `estilo: esquerda` (sentido) |
| `{calendario: MÊS}` | folhas virando até o dia | `valor:` dia, `sub:` ano, `tempos:` chegada |
| `{jogo: NOME}` | nome do jogo nas cores do jogo, com fogos | `sub:` faixa, `valor:` linha extra |
| `{celular: #tag}` | celular com posts surgindo em sequência (selo "Ilustração") | `itens:` posts, `tempos:` cada post |
| `{lupa}` | lupa passando por cartões; cada um ganha "?" vermelho | `itens:` (SKINS?; PLACAS?; MENUS? têm ícones), `tempos:` um por item + 1 opcional (todos acendem) |
| `{selo: texto}` | selo de cera que desce, trava no meio e some | `sub:` título do documento, `tempos:` quando some |
| `{microfone}` | microfone dourado com canhão de luz | — |
| `{ficha: texto}` | mesa de aposta; a ficha é empurrada ao centro | `tempos:` empurrão |
| `{pincel}` | pincel que paira e cai | `tempos:` queda |
| `{pensamento: texto}` | balão de pensamento em nuvem | `estilo: direita` (bolinhas à direita) |
| `{comentarios}` | chuva de comentários | `itens:` |
| `{abaixo-assinado: título}` | pergaminho com assinaturas e contador | `sub:`, `valor:` (ex.: +1.500) |
| `{fogo: PALAVRA}` | palavra pegando fogo | — |
| `{contador: 19,4 / MILHÕES}` | número que dispara e trava, depois o resumo | `valor:` número exato, `sub:` legenda, `tempos:` trava |
| `{botoes: E VOCÊ?}` | dois botões de escolha com "ou" | `itens:` 2 botões, `tempos:` surgem (2) + são ditos (2) |
| `{texto: …}` | texto na tela | `estilo: placa` (padrão) \| `fogo` \| `alerta` \| `nome` \| `data` \| `fonte` |
| `{nome: NOME}`, `{data: …}`, `{alerta: …}`, `{fonte: …}` | atalhos dos estilos de texto | `sub:` (cargo, no `nome`) |
| `{silencio}` / `{escurecer}` | escurece a cena e baixa a trilha | `valor:` 0..1, `ate:` |

Cores: roxo/azul do jogo (`GAME_COLORS`) só em elementos do jogo; o resto usa a paleta de fogueira e
`PROP_COLORS` (`src/config/theme.ts`). Cada elemento tem efeito sonoro próprio (madeira, carimbo,
whoosh, pergaminho…), definido em `graphicSfx` (`scripts/pipeline/build.mjs`).

## 5. Montagem (`video.json`)

- Tempo de cada cena = duração real da fala + pausa.
- Trocas de pose dentro da cena quando a fala diz uma palavra de reação do catálogo
  ("calma", "inacreditável", "confirmado"...); no encerramento, aceno na última frase.
- Efeitos sonoros por tipo de cena; trilha e ambiente de fogueira baixos, com fade.
- Cena `frame`/`showcase` sem imagem vira `host` (nada de quadro vazio).
- Título da faixa do quadro: a fonte diminui de `TYPE.banner` até `TYPE.bannerMin` para caber.
  Até ~20 caracteres sai no tamanho cheio; acima de ~29 quebra em duas linhas; acima de ~54 nem
  duas linhas bastam, o título termina em reticências e o build avisa. Prefira títulos curtos.
- Manchete sem imagem e citação vão para o cenário com quadro quando o texto cabe na janela
  (medido no render com as fontes do canal, `src/lib/frame-text.ts`): o veículo (ou
  "Declaração") vai na faixa e o texto diminui até `TYPE.headlineMin`/`TYPE.quoteMin` para
  caber; citação curta cresce até `TYPE.quoteFrameMax`. Manchete com imagem, texto longo demais
  ou `fundo: aberto` ficam no painel do cenário aberto, centrado na altura do quadro. O
  `plan.json` mostra o fundo pedido; a troca para o quadro acontece no render.
- Animações (`scripts/pipeline/effects.mjs`): marcas `@ palavra` viram tempos (`at`, `marks`),
  impactos (`hits`, tremor de tela) e efeitos sonoros (impacto, whoosh, riser, pergaminho, estalo).
- Gráficos animados (`scripts/pipeline/graphics.mjs`): `@palavra` vira segundos (`graphic` no `video.json`);
  eles saem em corte seco (3 quadros) com o clarão de brasa.
- `reacao: pose @ palavra` fixa as trocas de pose da cena (substitui as automáticas); `troca:` é o mesmo.
- Elementos soltos (`scripts/pipeline/elements.mjs`): marcas de palavra viram segundos, com tremores de tela (`shakes`), trilha mais baixa
  nos silêncios (`ducks`), trocas de pose (`{pose: …}`) e sons de cada elemento.

## 6. Render

`npm run studio -- render <slug>` → `out/<slug>/<slug>_<AAAAMMDD-HHMMSS>.mp4` (H.264 CRF 18,
AAC 192k). Renders anteriores não são sobrescritos. Sem acesso ao download do Chrome do Remotion,
o script usa um Chromium local (ou `REMOTION_BROWSER=/caminho`).

## Requisitos

- Node.js 20.19+ / 22.13+, `npm i`
- Python 3 com `pip install edge-tts` (narração padrão)
- ffmpeg/ffprobe no PATH (ou o embutido via `npx remotion ffmpeg`)
- Em redes com proxy, o CLI ativa `NODE_USE_ENV_PROXY` automaticamente.

## Limitações conhecidas

- As imagens do apresentador são poses inteiras: não há sincronia labial; a fala anima o corpo.
- A busca de manchetes usa as 10 notícias mais recentes da consulta; se a narração cita um
  veículo que não aparece, informe a manchete no roteiro (`[manchete: … | fonte: …]`).
- Imagens de sites jornalísticos não são baixadas (direitos autorais): manchetes aparecem como
  texto citado com veículo e data.
- O Wikimedia pode limitar downloads (HTTP 429) em redes compartilhadas; rode a pesquisa de novo.
