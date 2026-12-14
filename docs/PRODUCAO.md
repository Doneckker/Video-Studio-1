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
```

As tags de emoção nunca são faladas nem aparecem nas legendas (ver seção 4).

Cenas animadas (`[cena: …]` e `[palco: …]`) levam elementos desenhados pelo motor, um por linha
entre chaves (`{placa: …}`, `{lupa | …}`) — ver a seção [Cenas animadas](#cenas-animadas).
Comentários `<!-- … -->` (inclusive de várias linhas, como a lista de fontes) não são narrados.

Opções em qualquer cena: `pose`, `fundo: quadro|aberto`, `destaque: palavra, palavra`,
`imagem: consulta; outra consulta`, `midia`, `ilustrativa: sim`. Texto sem marcação vira cenas
automáticas (um parágrafo por cena; parágrafos longos são divididos em frases).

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

Saídas: imagens em `public/productions/<slug>/media/`, `research.json`, `checagem.md` (cada
afirmação com número, data ou declaração ao lado de possíveis fontes, notícias com data e alerta
de notícia antiga) e, no build, `CREDITOS.md`.

`--ai` acrescenta a checagem com o Claude e busca na web (`scripts/pipeline/ai-check.mjs`):
cada afirmação recebe status (confirmado, não confirmado, contraditório, rumor, desatualizado),
fontes e sugestão de correção. Credenciais: `ant auth login` ou `ANTHROPIC_API_KEY`.
Modelo: `claude-opus-5-5` (troque com `STUDIO_AI_MODEL`).

**Sempre** leia `checagem.md` antes de publicar e ajuste o roteiro se algo não se confirmar.
Uma imagem errada ou fraca pode ser trocada no `plan.json` (`media`) — o crédito vai junto.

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
- Cenas animadas: âncoras de palavra viram segundos, com tremores de tela (`shakes`), trilha mais baixa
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
