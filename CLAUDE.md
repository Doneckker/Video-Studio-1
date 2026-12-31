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
  Nunca estética futurista como enfeite.
- **Medieval é o padrão, não obrigação** (pedido do dono do canal). Quando a fala trata do mundo real, mostrar a coisa moderna
  como ela é: mídia de jogo é caixa de plástico com capa e disco, internet é celular ou tela, jogador é gente de roupa atual em
  casa ou na loja, com televisão e controle. Trocar por livro, pergaminho ou camponês só confunde.
- **Personagem de jogo é o mais próximo possível do original** (pedido repetido do dono). Vale para vídeo e thumb, e para os objetos marcantes
  dele. Ver imagens antes de modelar; modelar por código, sem arquivo do jogo. Vale mais que "desenho nosso" escrito em roteiro.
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

## Começo do roteiro (3 a 30 segundos)

Pedido do dono em 30/12/2026, depois de comparar a retenção dos Shorts: a maior perda de público acontece nos primeiros 30 segundos.
Vale para todo roteiro novo, 2D ou 3D. Os 3 primeiros segundos continuam como estão.

- **Uma pergunta aberta:** logo depois do gancho, deixar no ar uma pergunta que só se responde no fim do vídeo. Pode ser uma frase que
  cria curiosidade, sem ponto de interrogação ("ele passa a história inteira tentando te avisar de uma coisa").
- **Uma surpresa antes dos 30 segundos:** um fato ou acontecimento novo, que não repete o gancho. São mais ou menos as primeiras 90 palavras.
- **Não parar para explicar:** nome do estúdio, ano e funcionamento do jogo só entram quando a história precisa deles, em poucas palavras.
- **Quem nunca jogou entende o começo:** nada de "lembra do primeiro chefe?" ou "se você jogou". O nome do jogo pode aparecer, mas a
  frase tem que funcionar sem conhecer o jogo.
- **Conferir antes de entregar:** ler só as primeiras 90 palavras e apontar a pergunta e a surpresa. Se faltar uma, reescrever.

## Conteúdo inautêntico (regra do YouTube)

Plano aprovado pelo dono em 29/12/2026. O YouTube pode tirar a monetização do canal inteiro quando os vídeos parecem feitos em
série: modelo pronto, muito parecidos entre si, sem visão própria. Usar IA é permitido. O plano reduz o risco, não garante aprovação.
Regra oficial: https://support.google.com/youtube/answer/1311392?hl=pt-BR (conferir se mudou quando houver dúvida).

- **Quem cuida da variedade é o Claude, sem o dono pedir nem lembrar.** O dono pede "um roteiro"; o Claude escolhe tema, começo, final e
  estrutura, olhando os vídeos anteriores e o que combina melhor com a história.
  1. Antes de escrever: `npm run studio -- variedade` mostra o que está livre, do usado há mais tempo para o mais recente. Escolher o que
     serve melhor ao tema, não o primeiro da lista. As opções e o que cada uma quer dizer ficam em `scripts/pipeline/variedade.mjs`.
  2. No cabeçalho do roteiro: `data`, `comeco`, `final` e `estrutura`.
  3. Depois de escrever: `npm run studio -- variedade <slug>` precisa dar ✔. Conferir na leitura a estrutura e, se houver, a thumb.
     O campo declarado tem que ser verdade: não trocar o nome para o teste passar.
- **Final:** "E você? Escreve aqui embaixo", com o Donecker acenando, em no máximo 1 de cada 3 vídeos. Nos outros, a pergunta vai para o
  comentário fixado: escrever em `<!-- COMENTARIO FIXADO: ... -->` no roteiro.
  Título, descrição, tags e comentário fixado **não entram na entrega do vídeo**: o dono cuida da publicação em outro chat (pedido de 31/12/2026).
- **Ponto de vista:** todo roteiro defende uma ideia, dita ao dono em uma linha na entrega. Ele pode responder com uma opinião ou
  lembrança, e ela entra antes da narração. Não travar esperando resposta. Sem ela, a opinião é do Donecker, como personagem: nunca
  inventar o que o dono viveu ou pensa.
- **Cena pronta:** no máximo 20% das cenas do vídeo, nunca no gancho nem em dois vídeos seguidos. Conta como nova a que conta outra ação e
  muda em pelo menos três pontos (lugar, clima, ator, objeto, câmera), anotados em `<!-- VARIADA: nome-da-cena3d: lugar, ator, camera -->`.
  Trocar só texto, cor ou ângulo não basta. Peças (personagens, cenários, efeitos) podem ser reaproveitadas à vontade.
- **Qualidade antes de volume.** Não fazer vídeos em lote com o mesmo molde nem publicar só para encher o canal.
- **Guardar as provas do trabalho:** roteiro, fontes, `checagem.md` e código das cenas ficam no repositório, para uma contestação.
- **"Sobre" do canal** explica como os vídeos são feitos (com IA, roteiro, personagem e cenas em 3D próprios). Os revisores leem
  também títulos, miniaturas e descrições: nada genérico nem copiado de um vídeo para outro.
- **Aviso de conteúdo alterado ou sintético:** animação claramente irreal, como o nosso low poly, em princípio não precisa. Cena realista
  feita com IA precisa. Regra: https://support.google.com/youtube/answer/14328491?hl=pt-BR

## Onde ficam as coisas

- Cores, tipografia, movimento: `src/config/theme.ts`. Posições e áreas medidas nos cenários:
  `src/config/layout.ts`. Não colocar valores fixos de estilo/posição nos componentes sem motivo.
- Estrutura de pastas: `docs/ESTRUTURA.md`. Processo de produção: `docs/PRODUCAO.md`.
- Catálogo de poses: `public/assets/pose-catalog/README.md` (gerado de `catalog.json`).

## Fluxo de trabalho

- Vídeo 3D: seguir os comandos de `scripts/3d/README.md` (`estudio.py nova`, `cenas`, `previa`, `final`, `confere`). As cenas de
  cada vídeo ficam em `scripts/3d/cenas/<slug>.py`; peças prontas em `pecas.py`, com fotos em `catalogo.png`.
  **Reaproveitar antes de criar:** olhar `scripts/3d/planos/README.md` e usar as cenas prontas com `usa()`; criar do zero só
  o gancho e o que ainda não existe.
  Limite de cenas prontas: 20% do vídeo (ver "Conteúdo inautêntico").
  **Imagens antes do vídeo** (pedido do dono, 29/12/2026): mandar a ele as páginas de `estudio.py cenas <slug>`, já revisadas por nós, e
  esperar o sim. Ele responde pelo número da cena; corrigir e mandar de novo só as que mudaram. Aprovado, a prévia é para a nossa revisão
  e o `final` roda uma vez, sem outra aprovação. O pull request também espera o sim dele.
  **No fim de cada vídeo, sempre, sem o dono pedir:** seguir "No fim de cada vídeo" em `scripts/3d/README.md`. Guardar
  o código novo, e, quando ele fizer o mesmo que um antigo e for mais eficiente (medir com `estudio.py compara`), trocar o antigo
  por ele. Abrir o pull request e só juntar com o sim do dono.
  Pedido ou correção do dono que valha para outros vídeos entra no README do 3D na mesma hora.
- Thumbs ("faz as thumbs desse roteiro"): usar `scripts/3d/thumbs/gera.py` e seguir "Thumbs" em `scripts/3d/README.md`. Com o vídeo já
  feito, reaproveitar os modelos dele. Mostrar primeiro a prévia dos quatro estilos (`--previa`) ao dono; só o escolhido vai para o
  tamanho final, em Shorts e TikTok, com `confere` dando `ok`.
- Todo roteiro, 2D ou 3D, passa por `npm run studio -- variedade <slug>` antes da entrega (ver "Conteúdo inautêntico").
- Novo vídeo 2D: `npm run studio -- new <slug>`, escrever `productions/<slug>/roteiro.md`,
  depois `npm run studio -- make <slug>` (ou etapa por etapa; ver `docs/PRODUCAO.md`).
- Voz: o Donecker interpreta cada frase. Marcar emoções no roteiro com tags em inglês
  (`[excited]`, `[curious]`, `[serious]`, `[surprised+]`...) quando o contexto pedir, e revisar
  `productions/<slug>/interpretacao.md`. Tags nunca são enviadas ao TTS como texto; a conversão
  para cada serviço fica em `scripts/pipeline/emotion.mjs`.
- **Não usar a ElevenLabs** (pedido do dono, 31/12/2026): não gerar nada nela, nem para teste, até ele liberar. Precisou de voz? Perguntar a ele antes.
- Narração padrão: ElevenLabs, voz oficial `o1OFbwdvCgUIEgO4HfqF`, modelo
  `eleven_v4` (`scripts/pipeline/elevenlabs.mjs`). A chave fica só em `ELEVENLABS_API_KEY`
  (`.env`, ignorado pelo git, ou segredo do ambiente): nunca no código, em commits ou no chat.
  `--provider=edge` usa o edge-tts gratuito.
- Novas poses adicionadas manualmente: colocar o PNG (fundo transparente) na categoria certa e
  rodar `npm run catalog`; depois completar descrição, `keywords` e `moods` em `catalog.json`.
- Ao pesquisar um assunto em sessão do Claude Code, apurar com fontes atuais e confiáveis e
  registrar as fontes no comentário do roteiro.

## Skills do YouTube (`.claude/skills/yt-*`)

- Onze skills de terceiros para o trabalho em volta do vídeo (título, retenção, pesquisa de nicho, comentários, plano).
  Origem: `github.com/Jakeschincariol/youtube-agent-skill`, commit `a2feb21`, licença MIT.
- **Adaptadas ao português por nós:** gancho (`hookscore.py`), título e capa (`title.py`) e fórmulas do nicho (`swipe.py`).
  As listas de palavras ficam em `yt-script/pt_br.py` e os padrões das 21 fórmulas em `hooks.json` (`match_pt`). O idioma é
  detectado sozinho, e o inglês dá as mesmas notas de antes. `yt-edit` e `yt-chapters` continuam só em inglês.
- **As regras deste arquivo valem mais que as das skills.** Roteiro, duração, fatos e entrega seguem o fluxo do projeto;
  a voz do canal vem dos roteiros em `productions/`, no lugar do `~/.claude/youtube/voice.md` que elas pedem.
- **A nota de gancho pega clichê e frase vaga, não pega frase chata.** "Dark Souls é um jogo de 2011 feito pela FromSoftware..."
  tira 44, na faixa dos nossos ganchos (39 a 50). Usar para descartar gancho ruim, nunca para escolher o melhor sozinha:
  quem decide é a leitura em voz alta e a cena dos 3 primeiros segundos. Não foi comparada com visualizações.

## Humanizer (`.claude/skills/humanizer`)

- Tira cara de IA de texto em português, sem mudar fatos nem a voz do autor. Escolhido pelo dono. Origem:
  `github.com/vinicq/humanizer`, commit `4dec3fb`, versão 7.0.0, MIT, textos sem alterações. O catálogo em português é `references/pt-br/padroes.md`.
- Usar na revisão de todo roteiro e, quando o dono pedir, em descrição, título e resposta a comentário. O agente
  `humanizer-revisor` (`.claude/agents/`) só aponta problemas, não edita: chamar quando o dono pedir uma segunda opinião.
- **No roteiro, manter o que é estilo do canal:** frase curta de impacto, virada ("Não venceu. Você virou lenha."), pergunta ao
  espectador e o final escolhido em "Conteúdo inautêntico". Os padrões PT14, PT78, PT81 e PT83 apontam essas formas; aqui só
  saem quando estiverem vazias ou repetidas. O Donecker é personagem: a vivência dele na história não é o PT77.
- Nunca mexer em fatos, números, citações, tags de emoção (`[serious]`), linhas `[gancho: ...]` e comentários `<!-- -->`.
- Serve para o texto ficar melhor, não para esconder o uso de IA de quem perguntar ou do aviso que uma plataforma exigir.

## Animação no Blender (`.claude/skills/procedural-blender-animation` e `three-d-*`)

- Treze skills que funcionam juntas. Origem: `github.com/remi-kailli/blender-procedural-animation-skill`, commit `66dc2e9`, MIT, sem
  alterações. Os personagens e filmes daquele repositório não são livres e não foram copiados.
- **O 3D dos vídeos continua em `scripts/3d/`, que não usa Blender.** Não trocar de motor nem refazer o Donecker sem o dono pedir.
  O Blender só entra nas capas (`scripts/3d/capas/`): ali podem ajudar `three-d-lookdev` (luz e material) e `three-d-modeling`,
  sempre abaixo das regras do README das capas.
- **Consultar como guia de movimento** ao animar no nosso motor: `three-d-motion-principles` (uma ficha por problema: peso, impacto,
  queda, caminhada, riso), `three-d-body-animation`, `three-d-hands-contacts` e `three-d-mise-en-scene`. Os scripts que importam
  `bpy` não servem para o nosso motor.
- As etapas de aprovação e os vários agentes que elas pedem não valem aqui: o dono aprova as imagens das cenas e o pull request.
- Vídeo inteiro no Blender não compensa na nuvem, sem placa de vídeo. Medido em 31/12/2026: 17 s por quadro numa cena mínima em
  1080x1920 (Cycles, 16 amostras), cerca de 20 horas para um vídeo de 2min25.

## Verificação

- `npm run lint`, `npm test` e `npm run build` precisam passar. Mexeu no motor 3D: também `npm run test:3d`. Os testes não usam internet nem créditos.
- Para revisar visualmente: `npx remotion still <composição> out/x.png --frame=N`
  (no ambiente de nuvem, `--browser-executable=/opt/pw-browsers/chromium_headless_shell`).
- Manter esta documentação, `STYLE_GUIDE.md` e `docs/` atualizados quando o projeto mudar.
