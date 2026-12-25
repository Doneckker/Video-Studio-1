# Instruções do projeto — Além da Fogueira | Video Studio

Estúdio que transforma um roteiro em um vídeo vertical completo (narração, apresentador,
cenário oficial, imagens pesquisadas, legendas, trilha e edição) para o canal Além da Fogueira.

## Formato: 3D ou 2D

- **Vídeos de história** (o Donecker vivendo ou contando algo do universo de um jogo) são feitos em
  **3D low poly**, com o módulo `scripts/3d/`. Ler `scripts/3d/README.md` antes de começar: ele abre com
  os pedidos do dono do canal para os próximos vídeos e traz o que já aprendemos.
- **O formato 2D** (Remotion, com cenários e poses oficiais) continua disponível para notícias,
  curiosidades e quando o dono do canal pedir. Na dúvida sobre qual usar, perguntar.
- No 3D, as regras de **Cenário** e **Apresentador** abaixo mudam: cenários, câmeras, poses e
  expressões novas podem ser criados em código. O visual do Donecker não muda sem o dono pedir:
  usar sempre o modelo de `scripts/3d/don.py` (folha em `scripts/3d/modelo.png`).
- Todas as outras regras (identidade visual, fatos, voz, legendas) valem para os dois formatos.
- Nunca passar de 3 minutos. A duração vem do tamanho do roteiro: cerca de 3 palavras por segundo
  (405 palavras deram 2min15).

## Regras de identidade (obrigatórias)

- Seguir `STYLE_GUIDE.md` em toda cena, template ou produção: fantasia sombria medieval,
  aventura cinematográfica, luz quente de fogueira, tons escuros com vermelho, laranja e dourado.
  Nunca estética tecnológica/futurista.
- **Cenário (2D):** usar somente `public/assets/scenes/background-with-frame.png` e
  `background-without-frame.png`. Não recriar, substituir, editar ou gerar cenários com IA.
  Efeitos (luz, brasas, zoom) são camadas por cima, nunca alterações no arquivo.
- **Apresentador (Donecker, 2D):** usar somente as imagens de
  `public/assets/presenter/`, escolhidas pelo catálogo (`public/assets/pose-catalog/`).
  Não gerar, redesenhar, espelhar ou deformar poses. Preservar chapéu de palha, cabelo, rosto e
  cicatriz, armadura escura, capa vermelha, brasão solar e espada. Sem pose adequada: usar a mais
  próxima do catálogo. Não manter a mesma pose o vídeo inteiro.
- **Fatos:** não inventar informações; não apresentar rumor como fato; em controvérsias, mostrar
  os lados. Conferir `checagem.md` de cada produção antes de publicar.
- **Imagens externas:** priorizar material oficial e licenças livres; registrar fonte, autor,
  licença e URL (o pipeline faz isso). Não presumir que imagem de busca é livre. Imagem que não
  documenta o fato recebe o selo "Imagem ilustrativa".
- Não reutilizar o robô, componentes ou estruturas do Video Studio anterior.

## Onde ficam as coisas

- Cores, tipografia, movimento: `src/config/theme.ts`. Posições e áreas medidas nos cenários:
  `src/config/layout.ts`. Não colocar valores fixos de estilo/posição nos componentes sem motivo.
- Animações 2D prontas, com foto e exemplo de cada uma: `docs/ANIMACOES.md`. Três formatos: cena pronta
  (`[grafico: …]`, `src/graphics/`), com placa de título (`[animacao: …]`, `src/effects/`) e peças soltas
  (`[cena: …]`/`[palco: …]` com linhas `{…}`, `src/elements/`). A leitura do roteiro fica em
  `scripts/pipeline/{graphics,effects,elements}.mjs` e as marcas de tempo em `cues.mjs`.
  Cores de jogo (`GAME_COLORS`) só dentro dos elementos do jogo.
- Estrutura de pastas: `docs/ESTRUTURA.md`. Processo de produção: `docs/PRODUCAO.md`.
- Catálogo de poses: `public/assets/pose-catalog/README.md` (gerado de `catalog.json`).

## Fluxo de trabalho

- Vídeo 3D: seguir os comandos de `scripts/3d/README.md` (`estudio.py nova`, `previa`, `final`, `confere`). As cenas de
  cada vídeo ficam em `scripts/3d/cenas/<slug>.py`; peças prontas em `pecas.py`, com fotos em `catalogo.png`.
  **Reaproveitar antes de criar:** olhar `scripts/3d/planos/README.md` e usar as cenas prontas com `usa()`; criar do zero só
  o gancho e o que ainda não existe. Depois do vídeo aprovado, `estudio.py planos <slug>` cataloga as cenas novas.
  Pedido ou correção do dono que valha para outros vídeos entra no README do 3D na mesma hora.
- Novo vídeo 2D: `npm run studio -- new <slug>`, escrever `productions/<slug>/roteiro.md`,
  depois `npm run studio -- make <slug>` (ou etapa por etapa; ver `docs/PRODUCAO.md`).
- Voz: o Donecker interpreta cada frase. Marcar emoções no roteiro com tags em inglês
  (`[excited]`, `[curious]`, `[serious]`, `[surprised+]`...) quando o contexto pedir, e revisar
  `productions/<slug>/interpretacao.md`. Tags nunca são enviadas ao TTS como texto; a conversão
  para cada serviço fica em `scripts/pipeline/emotion.mjs`.
- Narração padrão: ElevenLabs, voz oficial `o1OFbwdvCgUIEgO4HfqF`, modelo
  `eleven_v4` (`scripts/pipeline/elevenlabs.mjs`). A chave fica só em `ELEVENLABS_API_KEY`
  (`.env`, ignorado pelo git, ou segredo do ambiente): nunca no código, em commits ou no chat.
  `--provider=edge` usa o edge-tts gratuito.
- Vídeo 2D com animações: **reaproveitar antes de criar.** Olhar `docs/ANIMACOES.md` e usar o que já existe,
  trocando os textos; criar só o que falta, desenhado em código no estilo do canal (nada gerado por IA), em um
  dos três formatos. Animação nova entra em `scripts/animacoes/exemplos.mjs`, e `npm run animacoes` refaz o
  catálogo com as fotos.
- Novas poses adicionadas manualmente: colocar o PNG (fundo transparente) na categoria certa e
  rodar `npm run catalog`; depois completar descrição, `keywords` e `moods` em `catalog.json`.
- Ao pesquisar um assunto em sessão do Claude Code, apurar com fontes atuais e confiáveis e
  registrar as fontes no comentário do roteiro.

## Verificação

- `npm run lint` e `npm run build` precisam passar.
- Para revisar visualmente: `npx remotion still <composição> out/x.png --frame=N`
  (no ambiente de nuvem, `--browser-executable=/opt/pw-browsers/chromium_headless_shell`).
- Manter esta documentação, `STYLE_GUIDE.md` e `docs/` atualizados quando o projeto mudar.
