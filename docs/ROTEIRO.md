# Roteiro

Ler na etapa 1 (roteiro) de todo vídeo, 2D ou 3D.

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
