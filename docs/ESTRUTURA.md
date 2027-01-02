# Estrutura de pastas

```
public/                         Arquivos servidos ao Remotion (caminhos relativos a public/)
  assets/
    scenes/                     Cenários oficiais (cópias exatas do ZIP, não editar)
      background-with-frame.png
      background-without-frame.png
    presenter/                  Apresentador oficial, uma pasta por categoria
      references/               pranchas de referência (não são poses de cena)
      presentation/             bem-vindo, maos-abertas, leitura
      gestures/                 aceno, apontando-direita, sinal-de-vitoria, bracos-cruzados
      reactions/                surpreso, joinha, defesa-bracos-abertos
      emotions/                 reflexao, gargalhada, irritado
      action/                   avanco-de-combate, posicao-de-combate, espada-sobre-ombro
      rest/                     descanso-com-caneca, meditacao
      objects/                  (vazia — adereços futuros)
    pose-catalog/               catalog.json (fonte), README.md e index.html (gerados)
  fonts/                        Cinzel e Alegreya Sans; Protest Revolution e Potta One, das thumbs de tema japonês (OFL)
  audio/sfx/, audio/music/      Efeitos e trilha próprios (gerados por npm run audio:generate)
  audio/sfx/3d/                 Efeitos dos vídeos 3D e piano (gerados por scripts/3d/sons.py)
  productions/<slug>/           Mídia baixada e narração de cada vídeo (gerado pelo pipeline)

productions/<slug>/             Texto e dados de cada vídeo
  roteiro.md                    ENTRADA: roteiro escrito à mão
  plan.json                     cenas, layouts, poses, consultas e mídia (editável)
  research.json, checagem.md    notícias, contexto, imagens e conferência de fatos
  interpretacao.md              emoção de cada trecho da narração (gerado; revisar)
  interpretacao.json            análise emocional feita com IA (opcional, --ai)
  voice.json                    tempos da narração por cena, por trecho (com emoção) e por palavra
  video.json                    dados finais lidos pelo Remotion
  video3d.json                  tempos da voz e abertura da boca, lidos por scripts/3d
  CREDITOS.md                   fontes e créditos para a descrição do vídeo

references/source/AVATAR REFERENCIA.zip   Arquivo original do canal (preservado, não alterar)
references/estilo-visual/       Capturas de referência anteriores

scripts/
  studio.mjs                    CLI da linha de produção (npm run studio -- …)
  catalog.mjs                   atualiza o catálogo de poses (npm run catalog)
  pipeline/                     roteiro, plan, sources, research, ai-check, emotion (interpretação
                                da voz), ai-emotion, elevenlabs, voice, build, render
  3d/                           Donecker em 3D low poly: modelo, peças prontas, sincronia da boca, mixagem
    cenas/                      um arquivo por vídeo 3D: cenas, emoções, textos e som
    planos/                     catálogo das cenas prontas, para usar em outros vídeos
    thumbs/                     thumbs do Shorts e do TikTok, com letra por tema e simulação dos cortes; `gera.py` com luz própria, boneco com acabamento de close, frase em três linhas e um estilo por composição
    povo.py                     figurantes: moradores com rosto, mãos, roupa e ritmo próprios
    bichos.py                   raposinha, cachorro e gato, cavalo, a praga e quem cai em ossinhos
    gigantes.py                 gigante de pedra, baleia, garota do véu, sombra com chifres, vale, ponte, salão e deserto
    pistas.py                   colar que brilha, sombra de quem não é retratado, chefão, quadro de detetive, cofre, calendário, golem e portal
    truques.py                  a bota com vida própria, a luva, a isca que brilha, alçapão, setas e placas, armadura redonda, poço e armadilhas
    lugares.py                  praça, cidade de cima, templo, estrada, rua de hoje, escritório, porão, palco, loja e mapa
    objetos.py                  caixa de jogo, lixeira, mão de terno, gravata, contrato, relógio, controle, gaiola e outros
    cabelo.py                   cabelo e barba em mechas, do Donecker e dos outros personagens
    confere_cabelo.py           procura pele aparecendo onde devia ter cabelo
    moderno.py                  coisas do mundo real: caixa de jogo com capa e disco, para falar de mídia, loja e jogadores
    estudio.py                  atalhos: nova, cenas, previa, revisa, final, folhas, confere, planos, fecha, compara
    andamento.py                em que pé está o vídeo, conferido nos arquivos; anota o bloco automático do PROGRESSO.md
  consumo.py                    mede os tokens gastos em um vídeo e compara com os anteriores (docs/testes/consumo)
  tts/edge_tts_words.py         voz neural com tempos por palavra
  audio/generate-audio.mjs      síntese da trilha e dos efeitos
  lib/                          utilidades (PNG, tamanho de imagem, ffmpeg/navegador)

src/                            Motor de vídeo (Remotion + React)
  config/                       video.ts (formato), theme.ts (identidade), layout.ts (posições)
  components/                   Scenery, Embers, Presenter, Captions, MediaView, Panel, Plaque,
                                AudioTrack, SceneFlash, SafeZones, FontLoader
  scenes/                       um componente por layout (Host, Frame, Showcase, Headline,
                                Fact, Quote, Outro)
  lib/                          catálogo, linha do tempo, movimento, assets, páginas das legendas (captions.ts)
                                e tamanho da letra para títulos longos (text.ts)
  Video.tsx                     ordem das camadas
  Root.tsx, productions.ts      registra uma composição por productions/<slug>/video.json
  preview.ts                    composição "preview-layouts" com todos os layouts

tests/                          Testes automáticos: `npm test` (pipeline e 2D) e `npm run test:3d` (motor 3D e edge-tts).
                                elevenlabs-falsa.mjs faz o papel da ElevenLabs, sem rede nem créditos

.claude/skills/yt-*/            Skills de YouTube de terceiros (MIT), com gancho e título adaptados
                                ao português (yt-script/pt_br.py); uso e limites em docs/ROTEIRO.md
.claude/skills/humanizer/       Revisão de texto em português (MIT); o revisor fica em .claude/agents/
.claude/skills/procedural-blender-animation/ e three-d-*/  Guias de animação 3D (MIT); o motor dos vídeos continua em scripts/3d

out/<slug>/<slug>_<data>.mp4    vídeos renderizados (ignorado pelo Git)
```

## Origem dos assets do ZIP

| Arquivo no projeto | Original no ZIP |
| --- | --- |
| scenes/background-with-frame.png | 00_Cenario e Quadro/Alem_da_Fogueira_Fundo_Com_Quadro_Atualizado_1080x1920.png |
| scenes/background-without-frame.png | 00_Cenario e Quadro/Alem_da_Fogueira_Fundo_Sem_Quadro_Atualizado_1080x1920.png |
| presenter/presentation/bem-vindo.png | 01_Apresentacao/01_BemVindo_Apresentacao.png |
| presenter/presentation/maos-abertas.png | 01_Apresentacao/02_MaosAbertas_Apresentando.png |
| presenter/gestures/sinal-de-vitoria.png | 01_Gestos/01_Sinal_de_Vitoria.png |
| presenter/gestures/apontando-direita.png | 02_Enfase/03_Apontando_Direita.png |
| presenter/gestures/aceno.png | 04_Saudacao/04_Aceno.png |
| presenter/reactions/surpreso.png | 03_Reacoes/04_Surpreso.png |
| presenter/reactions/joinha.png | 04_Aprovacao/05_Joinha_Confirmacao.png |
| presenter/reactions/defesa-bracos-abertos.png | 02_Defesa/02_Defesa_com_Bracos_Abertos.png |
| presenter/action/avanco-de-combate.png | 03_Acao/03_Avanco_de_Combate.png |
| presenter/rest/descanso-com-caneca.png | 05_Descanso/05_Descanso_com_Caneca.png |

Poses adicionadas depois, a partir de `Donecker_Novas_Poses_20261213.zip` (PNGs individuais
1087 × 1447, sem pastas; o ZIP não fica no repositório):

| Arquivo no projeto | Original no ZIP |
| --- | --- |
| presenter/gestures/bracos-cruzados.png | 01_bracos_cruzados.png |
| presenter/emotions/reflexao.png | 02_reflexao.png |
| presenter/emotions/gargalhada.png | 03_gargalhada.png |
| presenter/emotions/irritado.png | 04_irritado.png |
| presenter/action/posicao-de-combate.png | 05_posicao_de_combate.png |
| presenter/action/espada-sobre-ombro.png | 06_espada_sobre_ombro.png |
| presenter/presentation/leitura.png | 07_leitura.png |
| presenter/rest/meditacao.png | 10_meditacao.png |

Todos são cópias byte a byte (o `sha256` de cada pose está em `catalog.json`). Poses agachadas
ou sentadas usam `heightFactor` < 1 no catálogo para a cabeça manter o tamanho das poses de pé.
