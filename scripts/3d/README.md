# Donecker 3D (low poly)

Modelo oficial do Donecker em 3D, feito a partir das poses em `public/assets/presenter`.
O modelo é código: não depende de Blender nem de arquivo externo. Veja `modelo.png` (o boneco) e
`catalogo.png` (personagens, efeitos e cenários prontos). As cenas prontas, com fotos, estão em [`planos/`](planos/README.md).

## Primeiro reaproveitar, depois criar

Pedido do dono do canal: o que já foi feito em um vídeo serve para os próximos, sem gerar tudo de novo. Para cada cena do
roteiro, nesta ordem:

1. **Cena pronta:** se alguma de `planos/` conta a mesma ação, usar `usa('cena', ...)` com as palavras novas. Vêm junto
   câmera, luz e som. Mudar `giro`, `perto` e os textos, para não ficar igual ao outro vídeo.
2. **Peças prontas:** se a ação é outra, montar com personagens, cenários e efeitos de `catalogo.png`.
3. **Do zero:** só o que ainda não existe. No fim, tudo que for novo é guardado: ver "No fim de cada vídeo".

Regra aprovada pelo dono (29/12/2026): gancho sempre novo, no máximo 20% de cenas prontas por vídeo e nenhuma cena repetida em
dois vídeos seguidos. Cena pronta que conta outra ação e muda em três pontos (lugar, clima, ator, objeto, câmera) conta como nova: anotar
`<!-- VARIADA: nome: lugar, ator, camera -->`. Conferir com `npm run studio -- variedade <slug>`. Motivo: "Conteúdo inautêntico", no `CLAUDE.md`.
Antes de produzir, dizer ao dono quais cenas serão reaproveitadas e quais serão novas.

## Pedidos do dono do canal para os próximos vídeos

Aplicar já no próximo vídeo 3D e riscar daqui quando estiver feito.

- **Em aberto: Donecker sentado perto da fogueira com as pernas dentro da terra.** Visto pelo dono na cena `motivo` do vídeo do Gundyr (30/12/2026), que saiu assim com o sim dele.
  Corrigir **antes de usar a pose de novo**: a `sitp` (`pecas.py`) desce o corpo com `bob` fixo de −3,05 e as canelas furam o chão. O pé tem que encostar no chão, não entrar nele: subir o
  corpo, sentar num tronco ou pedra, ou dobrar mais o joelho. Vale para toda cena sentada (`motivo` e as que usam `sitp` ou `SIT`). **Conferir** com `mats`: o ponto mais baixo da sola fica em y ≥ 0.

- **Vale sempre: NPC importante parecido com o original.** Pedido no vídeo do Bloodborne (Padre Gascoigne genérico) e repetido no do homem do pote, em que a
  Malenia saiu como uma silhueta qualquer. Quem conhece o jogo precisa reconhecer o personagem na hora. **O mais próximo possível do original, sempre**, também nos objetos marcantes dele.
  **Se o roteiro disser o contrário** ("desenho nosso", "sem copiar o desenho"), esta regra vale mais: fazer parecido e avisar o dono (ele repetiu o pedido em 30/12/2026, no vídeo do Gundyr). Ver "NPCs importantes".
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
  `tt=u-D`. Se o roteiro pede um final quieto, o final acontece primeiro e a volta ao gancho vem depois da última palavra. Ver "Laço", "Pulo para a câmera no laço" e "Laço com o gancho".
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

## Fazer um vídeo

Instalar uma vez: `pip install -r scripts/3d/requirements.txt` (também usa `gcc` com OpenMP e `ffmpeg`).

    npm run studio -- plan <slug>                                  # do roteiro.md para as cenas
    python3 scripts/3d/align.py <slug> narracao.mp3                # tempos das palavras e da boca
    python3 scripts/3d/estudio.py nova <slug>                      # cria cenas/<slug>.py com todas as cenas
    python3 scripts/3d/estudio.py cenas <slug>                     # imagens das cenas para o dono aprovar (segundos)
    python3 scripts/3d/estudio.py previa <slug>                    # vídeo em baixa, com som, e folhas de quadros
    python3 scripts/3d/estudio.py revisa <slug>                    # revisão única: prévia, imagens e todas as conferências, numa lista só
    python3 scripts/3d/estudio.py final <slug>                     # 1080x1920, já conferido
    python3 scripts/3d/estudio.py confere <slug> --fala            # transcreve o vídeo e compara com o roteiro

1. No `roteiro.md`, cada cena tem `cena3d: nome` e, antes, `<!-- 3D: o que aparece -->`. O Studio 2D ignora esse campo.
   Para reaproveitar uma cena: `<!-- 3D: usa escolha (acender=ficar, ou=partir): o que aparece -->`.
2. Guardar a narração em `public/productions/<slug>/voice/narracao.mp3` e versionar. O WAV é refeito a partir dela.
3. O `nova` já deixa um rascunho que roda: as cenas com `usa` já montadas e, nas outras, o Donecker falando perto da
   fogueira, com a descrição do roteiro em cada função. A partir daí, trocar uma cena por vez, escolhendo peças em `catalogo.png`.
4. Testar quadros soltos: `python3 scripts/3d/film.py <slug> stills 360x640 1.5 teste.png cena:0.1 cena:0.5`.
5. Revisar o movimento nas folhas de quadros da prévia. Mudou só uma cena? `previa <slug> cena` ou `final <slug> cena`
   refaz só ela. As outras são reaproveitadas se os tempos, as falas e o tamanho forem os mesmos (`marcas.json`, na pasta das
   partes); se não forem, são refeitas sozinhas. Quando o motor ou uma peça mudou depois, aparece um AVISO com as cenas antigas.
6. Escrever `checagem.md`, com a fonte de cada afirmação e o que é interpretação nossa.
7. **Mostrar as imagens ao dono antes de renderizar.** Pedido dele (29/12/2026), no lugar do "entregar direto o final" de 26/12.
   **Primeiro a revisão única**, porque ele reclamou da demora no vídeo da roupa, em que os defeitos foram achados e refeitos cena por cena depois do sim:
   `estudio.py revisa <slug>` faz a prévia e as imagens e roda todas as conferências ao mesmo tempo (saltos, braços, voz, quadros e palavras), em 1min32 num vídeo de 2min17.
   Ler a lista e olhar as imagens, consertar **tudo de uma vez** e rodar `revisa <slug> cena cena` só com as cenas mexidas. A lista aponta onde olhar, não diz que é
   defeito: `contato` costuma ser mão segurando objeto. Só então mandar todas as páginas a ele e esperar o sim. Elas saem em `out/<slug>/cenas/`, uma a cada 4 cenas,
   com número, nome, fala e quatro momentos. Se quase todas as cenas forem novas, avisar logo no começo que vai demorar mais. Ele responde pelo número ("a 5 está escura"). Corrigir e mandar só as
   que mudaram: `estudio.py cenas <slug> cena`. Funciona sem narração: aprovar as imagens antes de gastar créditos da ElevenLabs.
   Imagem não mostra movimento nem som: isso já foi conferido na prévia, na revisão única. Depois do sim, rodar o `final` uma vez, sozinho, sem build,
   download ou outro render junto. Se mesmo assim a prévia obrigar a mudar o visual de uma cena aprovada, mostrar a imagem nova antes do `final`.
8. Na entrega, dizer quais cenas são novas e quais são reaproveitadas, e citar os fatos que o roteiro simplifica. Defeito que nós vimos se conserta
   antes de entregar, em vez de virar pergunta para ele.
9. Entregar só o `final` em 1080x1920, sem cópia menor para o celular (pedido do dono: ele trabalha pelo PC). Depois, seguir "No fim de cada vídeo", logo abaixo.

Tempos do vídeo de Sekiro (2min22) num PC de 8 núcleos e 16 processos ao mesmo tempo, medidos em 27/12/2026: a prévia levou 1min14 e o final, 6min36, com uns 6 GB de
memória. Numa máquina de 4 núcleos, o vídeo do Patches (também 2min22) levou 1min10 na prévia e 7min30 no final. O que está
guardado não pesa: abrir as cenas de todos os vídeos soma uns 2 segundos no render inteiro.
Com o motor na placa (RTX 3070 e o mesmo PC de 8 núcleos), o vídeo do Gundyr (2min25) levou 49 s na prévia e 4min09 no final, em 30/12/2026.
O do Journey (2min23) levou 40 s na prévia e 4min28 no final, em 31/12/2026.
Se o `npm run test:3d` der erro dizendo que `don` ou `povo` veio de outra pasta, rodar cada arquivo de `tests/` separado: os testes das capas carregam o código de `Video-Studio-roupa`, e os dois não cabem no mesmo processo.
Sem áudio, pule o `align.py`: o vídeo sai com tempos estimados e a boca parada.
O `align.py` funciona sem internet nem créditos. Ele grava `productions/<slug>/video3d.json`, separado do `video.json`
que o Studio 2D lê.

## No fim de cada vídeo

Pedido do dono do canal: todo vídeo entregue deixa o código guardado para o próximo sair mais rápido. **Fazer sempre, sem
esperar ele pedir.** Guarda-se o código das cenas e das peças, não imagens delas.

1. **Guardar o que é novo.** Preencher `MOMENTO` no arquivo do vídeo (o que cada palavra dispara) e rodar
   `estudio.py planos <slug>`. Peça que serve para outros vídeos vai para `pecas.py`, com foto em `catalogo.py`.
2. **Procurar repetidos.** Para cada função nova, ver em `pecas.py`, `catalogo.png` e `planos/` se já existe uma que faz o mesmo.
3. **Trocar pelo mais eficiente.** Se a nova faz o mesmo e é melhor, o código dela entra no lugar do antigo, **com o mesmo
   nome e os mesmos parâmetros**, para tudo que já usava ganhar a melhora. O antigo é apagado, sem deixar duas versões:
   o histórico do git guarda. Se a antiga for melhor, é a nova que sai.
4. **Medir, não achar.** Mexeu no motor (`film.py`, `eng.py`, `r.c`, `estudio.py`, `align.py`)? Rodar `npm run test:3d`. `estudio.py compara` (de 3 a 5 minutos) desenha todas as cenas prontas com o código do GitHub e
   com o seu, e mostra tempo, diferença de imagem e o que quebrou. Com nomes, `compara escolha soma` mede só elas, com
   mais precisão. Rodar sozinho, sem render, lint ou build ao mesmo tempo: junto, já acusou 47% a mais onde não havia nada. Só fica a troca que:
   - faz a mesma ação e aceita os mesmos momentos e ajustes;
   - tem imagem igual ou melhor (olhar `out/compara.png`): nunca trocar qualidade por velocidade;
   - é mais rápida ou, com o mesmo tempo, mais curta e simples. Numa cena só, menos de 25% costuma ser oscilação da máquina;
   - não quebra nenhuma cena pronta. Movimento e som o `compara` não vê: conferir na prévia.
5. **Anotar.** O que aprendemos e os pedidos novos entram neste README; pedido já atendido sai da lista.
6. **Salvar no GitHub.** Commit, push e pull request só com o que é do vídeo 3D. Contar ao dono, em linguagem simples, o que foi
   guardado e o que foi trocado, com o ganho medido, e perguntar se pode juntar. Só juntar depois do sim dele: conversa nova
   começa do projeto principal e não enxerga o que ficou parado em um branch.

## Arquivos

| Arquivo | Função |
| --- | --- |
| `estudio.py` | Atalhos: rascunho das cenas, imagens para aprovar, prévia, revisão única (`revisa`), final, folhas de quadros, conferência, catálogo e comparação com o GitHub |
| `cenas/<slug>.py` | Tudo que é de um vídeo só: cenas (`SC`), emoções (`EMO`), textos (`titulos`) e som (`EV`, `curvas`, `CORTE`) |
| `planos/` | Catálogo das cenas prontas de cada vídeo, com fotos, momentos e som (gerado por `estudio.py planos`) |
| `povo.py` | Figurantes: 14 moradores com roupa, rosto, mãos e ritmo próprios, objetos na mão, corpo virando fera e 8 trajes de aventureiro (`TRAJES`). NPCs com nome: `malenia`, `escultor`, `emma` e a armadura do `penetrator`. Gente do Japão antigo: `vendedor` e `velhinha`. Gente de hoje: `HOJE` (programadores, alunos, balconista, jogador). `cavaleiro` sombrio de coroa, criação nossa, com espada, e `esqueleto` que assusta e dá de ombros |
| `bichos.py` | A raposinha do Donecker, cachorro e gato: poses, caras, rabo e cachecol. Também a praga (`doente`, `praga`) e quem cai em ossinhos (`cai`, `ergue`), e o cavalo, com passo, galope, empinada e o Donecker montado. O porquinho (`bicho('porco')`), com `come` (mastiga), `prato` e `racao`. O `grilo` de cartola, que pula e abana as orelhas |
| `gigantes.py` | Gigante de pedra que anda, senta, cai e vira morro; baleia do céu; garota do véu; Donecker de sombra, com chifres; fumaça, feixe de luz, poeira, confete, arco, chave e cadeado; vale, deserto, ponte longa, penhasco, salão das estátuas e saleta. `robo` gigante de videogame antigo |
| `duelo.py` | O homem do pote (só o personagem do jogo, nunca o rosto), rastro de golpe (`talho`), pétalas, texto em 3D que racha, campo de flores, porta de névoa, parede de riscos, barra de vida, corpo no ar e de bruços, chapéu solto, microfone e caixa de presente |
| `pistas.py` | Peças de mistério: colar que brilha (na mão, no pescoço ou solto), sombra de quem não é retratado, microfone de haste, balcão com presentes, chave, bomba, anel, luneta, etiqueta, porta com grade, tesouro, chefão, quadro de detetive com fio vermelho, pergaminho, monte de papéis, cofre, calendário que vira, golem de cristal, portal, lago, portão de encaixe e letras soltas |
| `truques.py` | Peças de pegadinha: a `bota` surrada com vida própria (olha com o cano, acena com a ponta, pula com `pulinho`), a luva solta (`luva`, `luva_em`) e o gesto de chamar (`vem`), a `isca` que brilha, o alçapão (`chao_furado`), `seta` e `placa_m` de madeira com texto, `selo_bota`, `bandeirinha`, `poco_pedra` com `balde`, `braco_nu`, a `armadura` redonda que anda sozinha, `notas` de assobio, `peca_qc` de quebra-cabeça, `machado_p`, `espinhos` e `pedrona` |
| `japao.py` | Japão medieval na neve: vila com janelas que se apagam uma a uma, templo por fora e por dentro, portão vermelho, ponte, porta de papel, lanternas, budas, barraca e mesinha de chá. Também a tosse com fumacinha, quem senta sobre os joelhos, o braço de madeira, o fio de luz, a bolsa que tosse, a gota, o vidrinho, plaquinhas e balões de conversa |
| `lugares.py` | Praça de feira, cidade vista de cima, templo na selva, estrada com cidade murada, rua e prédio de hoje, escritório, corredor, porão, palco, loja e mapa de mesa, e os climas deles |
| `presentes.py` | Do vídeo da roupa de Elden Ring: a `calcola` de bolinha que apita, `embrulho` que abre sozinho, `jaula` que cai do céu, o `golpista` de sobretudo sem rosto (`sem_rosto` serve para qualquer morador), `cracha`, `mochila`, `camarao`, lupa, escudo, capacete, `medidor`, botão de apagar, `calendario_dias`, espantalho, foguete, carrinho, guarda-roupa, guarda de pedra, esteira de revista, `parede_luz`, `etiquetao`, estrada à noite e a `arvore_reino`. Também `toca`, que leva a mão até um ponto, e `assenta`, que põe a bota no chão |
| `viajante.py` | Do vídeo do Journey: o `viajante` do deserto, de manto e capuz, com 9 caras (`OLHOS`), cajado com lampião que acende (`aceso`, `luz_v`), cachecol que voa e remendos; o `areal` com ou sem buraco, a duna (`alt_duna`), a montanha com o raio de luz (`monte`, `onde_monte`, `raio_monte`), a placa (`placa_ab`) e o pano que flutua (`pano_b`). Malha nossa, sem arquivo do jogo |
| `confere_saltos.py` | Procura, na prévia pronta, coisa que surge, some ou pula de um quadro para o outro. Grava `saltos.png` com o antes e o depois. Corte de câmera e luz piscando também aparecem: olhar e decidir |
| `confere_bracos.py` | Procura braço solto, sem corpo na tela, atravessando alguma coisa, dobrado ao contrário ou que não alcança o ponto. `--foto` marca cada um na imagem. Sombra chapada ele não mede: olhar |
| `cabelo.py` | Cabelo e barba em mechas, do Donecker e da gente de `povo.py`. Cortes: curto, bagunçado, longo, coque, tranças, juba, rabo e careca. A peça básica é `mecha(m, curva, largura, Tons(cor), sorteio)` |
| `confere_cabelo.py` | Procura pele aparecendo onde devia ter cabelo, de todos os lados, no Donecker e em cada personagem. Rodar sempre que mexer em cabelo ou criar personagem |
| `objetos.py` | Caixa de jogo com brasa, lixeira, mão de terno, gravata, contrato, relógio, controle, gaiola, teias, castelo de blocos, o escritório cheio de gente, texto preso a um ponto da cena (`nome_no`) e imagem com defeito (`rasga`) |
| `moderno.py` | Mundo real: caixa de jogo de plástico com capa impressa, que abre com encarte e disco (`caixa_jogo('TÍTULO', ab=150)`), disco solto (`disco_jogo`) e fileira de caixas para prateleira de loja (`fileira`). Anos 80 e 90: `computador` de tubo com texto ou cena na tela, `disquete`, `videogame` genérico, `revista` com nota carimbada, `loja_jogos` com `pilha_jogos` que some caixa por caixa, `patio_escola`, `porta_firma`, `moto` com `piloto`, `capacete` e `balao_fala`. Quarto de quem joga: `quarto` (parede da televisão), `quarto_fundo(hora)` (janela e relógio de parede), `sofa_baixo`, `gaveteiro` e `na_tv(cena)`. `celular_`, `cadeira_rodas`, `fachada_jogos`, `lousa` com `giz` que desenha, `papel_fake`, `relogio_bolso`, `coracao`. A touca de sensores (`touca`, `touca_don`, `acende`), a sombra de alguém (`sombra_dela`, `noite_mao`) e o palco dentro da cabeça (`palco_mente`, `holofote`, `pedra_mente`, `lona` de circo). Nada tem marca |
| `pecas.py` | Peças que servem para qualquer vídeo: fogo, luz, cenários, personagens, poses e textos grandes. Personagem pronto: `trapaceiro(pose, cara, ...)`, o malandro de capuz remendado, sorriso torto, sacola nas costas e botas grandes, com 10 caras (`CARAS_TRAP`); `cabeca_trap` e `saco_trap` são as partes soltas. E `patches(pose, cara, ...)`, o Patches dos jogos, com os mesmos argumentos, `CARAS_PATCHES`, `cabeca_patches` e `bota_patches` |
| `don.py` | O boneco: corpo, botas de bico redondo (`bota_don`, pedido do dono em 30/12/2026), juntas, dedos (`MAOS`), olhos acesos, capa, espada (nas costas ou nas duas mãos) e 15 expressões (`EX`) |
| `film.py` | Motor: fala, piscar, gestos, legendas e render. No render, o `estudio.py` abre um processo por núcleo e reparte as cenas em trechos |
| `r.c`, `eng.py` | Renderizador próprio. O `r.c` é compilado sozinho no primeiro uso e sempre que muda. Duas peças no mesmo plano: aparece a que entrou por último na cena, então o detalhe vem depois da base |
| `gpu.py`, `r.cu` | **Motor principal** (decisão do dono, 30/12/2026): o mesmo desenho na placa de vídeo NVIDIA, no Linux. O `r.c`, no processador, é a reserva: entra sozinho, com aviso na tela, se não houver placa ou se ela falhar. `MOTOR3D=cpu` força a reserva; `MOTOR3D=gpu` força a placa e dá erro se ela falhar. Precisa de `pip install nvidia-cuda-nvrtc` para compilar o `r.cu`, o que ele faz sozinho no primeiro uso. Um processo cuida da placa e fecha depois de 30 s parado. Mexeu no `r.c`? Repetir no `r.cu` e comparar as imagens |
| `align.py` | Alinha o áudio da narração ao roteiro e mede a abertura da boca |
| `mix.py` | Junta vídeo, narração, trilha e efeitos, e acerta o volume final |
| `sons.py` | Sintetiza os efeitos de `public/audio/sfx/3d/`, a melodia da caixinha, o lamento (triste, curto e alegre), o tema do homem do pote (`tema_pote`, engraçado, e `tema_terno`), o tema de detetive (`tema_colar`), a tosse, o tambor `taiko`, o `koto` (alegre, triste, curto e do chá), o fio de luz e o piano original. Do porquinho: `ronco`, `ronquinho`, `mastiga` e `racao_cai`. Do computador: `teclado`, `bip` e `bip_erro`. Da moto: `moto_anda`, `moto_passa`, `tombo_longe` e `capacete_rola`. `anos80` (música de baile original, 8 segundos) e `tchibum` (gota gigante). Da pegadinha: `sininho` (a isca) e `bota_pisa`. Do moinho: `rangido`, `elevador`, `elevador_meio` (já no meio da subida, para emendar o laço) e `lava_ronca`. `sons.py toc vidro` refaz só esses |
| `modelo.py`, `catalogo.py` | Geram `modelo.png` e `catalogo.png` |

Também dá para usar uma peça que ficou no arquivo de outro vídeo: `from cenas.dark_souls_lenha import templo`.
Em `cenas/demons_souls_porta.py` ficaram: a porta (`porta_(ab,k)`, com `luz_p` e `ri`), o muro com o vão (`muralha`), o beco (`beco`), o castelo que troca de pele (`castelo(k)`), a varanda no céu (`varanda_`),
o corvo de asas e bico que mexem (`corvo`), o ninho, o baú com portinha (`bau`), a chuva de moedas (`chuva_m`), o pote que quebra, a máquina fotográfica no bastão (`camera_b`), o cartão-postal gigante (`postal_`),
a planta do castelo (`planta_`, `mural_`), a parede invisível que ondula (`onda_v`), a lista de conferir (`lista`) e a chave enferrujada (`chave_v`). Fotos em `catalogo.png`.

Em `cenas/journey_abismo.py` ficaram: a prancheta com desenho que se faz sozinho (`prancheta_`, `risco_`, `palito`), o mural de bilhetes (`mural_d`, `bilhete_`), a chuva e o morro de panos (`panos_`, `morro_panos`),
o cadeirão com babador e colher (`cadeirao`, `babador`, `colher_m`), a creche (`creche_`), as notinhas de luz (`nota_`), a placa que vira areia (`tabu_`, `areia_cai`), a sala com lâmpadas que apagam (`sala_vazia`, `lampada_t`),
o cofrinho (`porco_`), as taças (`taca_`), a neve com vento (`neve_`) e o pai com a filha em sombra (`pai_filha`).

**Pessoa de verdade só em sombra (`sombra_dela`):** o `tipo` aparece no contorno. `prog1` mostra óculos e gravata, e `balconista` tem rabo de cavalo; para um homem sem detalhe nenhum, usar `vulto`.

## Escrever uma cena

    def s_nome(u,D,t):      # u: segundos dentro da cena; D: duração dela; t: segundos do vídeo
        fo=em('nome','fogo');z=sm(u/D)       # o fogo cresce quando ele fala "fogo"
        q=DN(idle(t,**gesto(t,1)),None,t=t)      # None = expressão da frase (EMO) e boca da narração
        return tela(join(q,forno(),bacia(),fogueira(t,1+rampa(u,fo,fo+.3))),(2-z,6.8,21-2*z),(0,6.4,0),42,'forno',[luzf(t)],t=t)

- `em('cena', 'palavra')` devolve quando a palavra começa. Aceita só o começo dela; o terceiro argumento escolhe a
  repetição (0 é a primeira) e `fim=True` devolve quando ela termina. Usar sempre isso no lugar de tempos fixos: se a
  narração mudar, imagem e som acompanham. Cuidado com prefixos iguais ("encontra" também acha "encontrar").
- `tela(malha, olho, alvo, abertura, clima, luzes)` é a câmera. Os climas estão em `G`, e `clima(a,b,k)` mistura dois.
- `rampa(u,a,b)` vai de 0 a 1 entre dois instantes; `mix(a,b,k)` e `pm(pose1,pose2,k)` misturam pontos e poses.
- `e=em_('nome')` é um atalho: depois, `e('fogo')` vale por `em('nome','fogo')`. O catálogo de cenas entende os dois.
- Cenário novo: função com `@unico` que começa com `semente(n)`. Assim ele é montado uma vez e sai sempre igual.
- `EV['cena']` lista `(som, instante, volume[, segundos])`; o último valor corta o som com saída suave. `curvas()` traz os volumes da trilha, da fogueira e do piano. O volume do piano pode ser um número ou uma lista `[(segundos desde que ele entrou, volume), ...]`.
- `align.py`: `INI` é o silêncio antes da primeira palavra e `EX`, os respiros no fim de cada cena.

### Mãos

Parado, o Donecker mexe os dedos sozinho, e a mão abre nos gestos da fala. Para um gesto certo:

    q=posed(pose,None,t=t,hand=(('R',(-1.5,6.4,2.2)),),maos={'R':'um'},pulso={'R':((-.1,1,.1),(0,0,1))})

- `hand`: onde o pulso fica, no espaço do peito (x para a esquerda dele, y para cima, z para a frente). Um lado ou os dois.
- `maos`: pose dos dedos, uma de `MAOS` (`punho`, `aberta`, `reta`, `solta`, `apontar`, `segurar`, `pinca`, `garra`, `um`,
  `dois`, `tres`, `bater`) ou `(pose, pose, mistura)`. Vale para as duas mãos ou por lado.
- `pulso`: para onde apontam os dedos e para onde olha a palma. Sem isso, a mão segue o antebraço.
- `palma(W,'R',p,f,th)` devolve o ponto onde o objeto encosta na mão. `peito(ponto,lugar,giro)`, no arquivo do Bloodborne,
  leva um ponto do cenário para o espaço do peito, para a mão alcançar um objeto parado.

### Figurantes

    q,I_=morador('mulher',vive('mulher',t,i),'medo',(3,0,-4),-20,t,k=i,obj=('tocha','R',(-.1,1,.3)),voz=.4)

- `morador()` devolve a malha e um dict com as juntas (`W`), `g` (leva um ponto dele para o mundo) e `ponta` (do objeto).
- `k` muda o ritmo: dois moradores iguais com `k` diferente não piscam nem balançam juntos. `voz` abre a boca, `fera` de 0 a 1
  transforma o rosto, e `pelo(W,k)` acrescenta focinho, orelhas e garras, bom para projetar em sombra.
- Em cena pronta, `usa('cena',ator=f)` troca quem aparece, `com=f` acrescenta malha e luz, `clima='nome'` troca o clima e
  `alto=(a,b)` sobe a câmera. Exemplos em `cenas/bloodborne_monstro.py` (`ator_fila`, `ator_cacadores`, `com_pedra`).

- Com roupa de aventura: `aventureiro('jovem','cacador',...)` recebe o mesmo que `morador()`. Trajes: `guerreiro`, `paladino`, `mago`,
  `cacador`, `ladino`, `sacerdote`, `xama` e `novato`.

- Multidão: `faz('conversa',nome,t,i)` dá a pose no ritmo de cada um (`conversa`, `ri`, `danca`, `acena`, `medo`, `fraco`); `corre(fase)` e
  `agachado(t)` são as outras. `rumo(a,b)` é o giro para um ponto olhar o outro.

### Bichinhos

    b,I_=bicho('raposa',b_senta(t),'curioso',(2,0,3),-30,t,1.)      # também 'cachorro' e 'gato'

- Poses: `b_pe`, `b_corre(fase)`, `b_salto(k)`, `b_senta`, `b_dorme`, `b_colo`; `pmb(a,b,k)` mistura duas. Uma pose é um dict de juntas: dá para
  mudar só a cabeça com `p['cab']=(cima/baixo, lado, inclina)`.
- `eb('alegre',lin=.8)` ajusta uma cara pronta. `I_` traz `dorso`, `cab` e `topo`, para pôr luz ou encostar a mão.
- A raposinha é criação do canal e usa o cachecol do Donecker: manter igual se ela voltar.

### Cavalo e gigantes

    c,Ic=cavalo(c_galope(fase),(0,0,z),0,t,vento=1.1)          # c_pe(t), c_passo(fase,am,manca), c_lanca(k): empina e joga para a frente
    q=posed(montado(t,.8),None,t=t);L+=[c,na_sela(q[:3],Ic)]    # o Donecker na sela; redeas(Ic,(maoL,maoR),t) liga as mãos à boca do cavalo
    g,I_=colosso(g_pe(t),(0,0,-33),0,1.,luz,t,morro=k)          # g_anda, g_senta, g_curva, g_cai(k). morro 0..1: vira morro com grama
    s,f,W=don_sombra(pose,'triste',t,4.,(0,0,-24))              # ele gigante, de sombra; f leva um ponto do corpo para o mundo

- `I_['luz']` é o ponto azul e `I_['g']('tronco',ponto)` acha um lugar no corpo dele, para subir ou se pendurar. `no_gigante(malha,I_,...)` põe alguém lá.
- `garota(t,senta,vento,braco)` só aparece coberta. `braco=(punho,dedos,palma)` mostra o antebraço e a mão; no close, a palma virada para longe da câmera mostra os quatro dedos.
- `fumaca([pontos],t,n,tamanho)` anda por um caminho. Perto da câmera, tamanho até .17: acima disso parecem caixas.
- `poeirao(...,grao=.5)` diminui as pedras sem diminuir a nuvem. Usar sempre que a câmera estiver a menos de 20 do baque.

### Duelo e homem do pote

    q,I_=homem(idle(t),(0,0,0),0,t,espadas=dict(R=((-.35,-1,.3),0),L=((.35,-1,.3),180)))   # direção de cada lâmina e giro
    b,Ib=malenia(idle(t),(0,0,-4),0,t,1.6,espada=(-.35,-1,.35),vento=1.2)                   # Malenia (povo.py): a lâmina fica na mão direita
    L+=[talho(centro,olha_para(olho,centro,30),5,-20,200,u-h+.08,.34),petalas(t,120,(0,8,-2),(26,18,26))]
    D_=letras('DE NOVO',2.5,1.1,'#c2242c',cacos=4);L.append(racham(D_,u-pisada,(0,3,5)))     # texto em pé que racha embaixo do pé

- `homem(...,pote_=0)` é ele sem o pote: só de costas. `tomba=nivel(pose,giro)` deixa o pote reto mesmo com o corpo inclinado; essa é a graça dele.
- Ele nunca tem pressa: `idle(t*.8)`, passos curtos e nada de reação a susto.
- `no_ar(pose,centro,giro)` gira o corpo em volta da barriga e `de_brucos(t)` é o estatelado no chão. Derrota sem violência: voar para fora do quadro.
- `abre_visao(q,olho,rosto,r)` tira as pétalas que passariam na frente do rosto.
- `rota([(tempo,ponto),...],u)` leva alguém por uma lista de pontos, com partida e chegada suaves.

### Colar, sombra e quadro de detetive

    q=posed(pose,None,t=t,hand=(('R',(-1.3,6.6,2.2)),),maos={'R':'pinca'});dm,p=segura(q,1.6,10*math.sin(t*2),0)   # boneco com o colar; p é o centro do pingente
    X=[luz_colar(p,1.,t)]                                                    # a luz é sempre esta: o brilho não muda de uma cena para outra
    s_,g_=vulto(t,(0,1.2),-6.7,1.9,pose)                                      # sombra genérica na parede do plano z
    cal=calendario((0,12,-4.6),x,[3,4,5,6]);cf=cofre((0,3,-2),ab=60,roda=200,dentro=malha)   # x=2.4: a terceira folha no meio da virada

- `segura(q,comprimento,x,z)` pendura o colar na mão, com o balanço em graus; `colar_pescoco(W)` põe no pescoço; `colar(mao,p,queb=True)` é o quebrado.
- `raios(im,cam,p,k,t)` são os raios que saem dele, por cima do quadro. Acima de `k=1.5` lavam o rosto.
- `vulto` recebe `hand`, `maos` e `pulso` como `morador()`. É o jeito de mostrar uma pessoa real: sem rosto, sem nome no desenho e sem traço que a identifique.
- `quadro_pistas()` + `fios_pistas()` são o quadro sem fim. Quanto mais longe a câmera, maior a obsessão. `enrolado(W,t)` prende o fio no boneco.
- `golem(t,x)` se parte em `x=0`; `portal(o,t,k)` abre de 0 a 1; `portao(cor)` tem um encaixe redondo que parece feito para o colar.

### Japão, tosse e fio de luz

    L=[vila(luzes),serra(),neva(t)];lz=luzes_vila((0,0,0),luzes,t)       # luzes: 1. para todas, ou uma lista com o brilho de cada janela
    q,I_=escultor(t,u-hora,(0,0,0),yaw)                                       # u-hora: segundos desde a tosse; -9 = sem tosse
    q,I_=tossidor('vendedor',pose,face,(x,0,z),yaw,t,u-hora)                  # em pé; sentado('velhinha',seiza(t),...) = no chão
    q,W=don_m(pose,face,(0,0,0),0,t);L.append(fio([peito(W),meio,janela],t))  # Donecker com o braço de madeira, e o fio que sai dele

- **A tosse é um relógio só.** `cof(x)` dá a força dela no tempo, e corpo, boca, mão, fumacinha e som usam o mesmo `x`. Mudou a hora, muda tudo junto.
- `mao_=None` tira a mão da boca, para ela segurar outra coisa. `fum` é o tamanho da fumacinha: perto da câmera, .4.
- `maos` e `pulso` desses personagens são sempre por lado (`{'R':'segurar'}`), nunca um nome só.
- `don_m` fica em `cenas/sekiro_tosse.py`: o braço de madeira é só do vídeo de Sekiro, e não muda o modelo do Donecker.

### Cair em ossinhos e levantar

    L.append(cai(malha,u-hora,(x,0,z),t,rumo,i))       # tomba e vira um montinho de ossos de brinquedo
    L.append(ergue(malha,u-hora,(x,0,z),i))            # o contrário

- Serve para qualquer jogo em que o personagem cai e volta, sem mostrar ferimento. Para multidão ao longe, `ossinhos` e `leve=True`.
- `doente(malha,k,t,de=ponto,raio=r)` tinge a partir de um ponto. Acima de `k=.6` some a expressão do rosto.

### Olhos acesos

Pedido do dono do canal: olho que brilha tem o mesmo tamanho e formato do olho normal do personagem. **Nunca usar caixinha ou
quadrado de luz.**

    q=posed(pose,'serio',t=t);X.append(olhos_acesos(q[3],'serio',k=1.5))      # Donecker em silhueta ou no escuro

- `olhos_acesos(W,expressão,cor,k)` desenha o olho inteiro, com pálpebra, íris e pupila, na expressão pedida. `k` é o brilho.
- Morador: `morador(...,fera=1)` já acende a íris no olho dele. Em silhueta, `olhos_acesos(I_['W'],...)` com os pontos por `I_['g']`.
- O rei (`rei`, `velho`) já acende o olho inteiro. Os encapuzados antigos (`gente`) têm olho quadrado: para brilhar, usar `morador`.
- Conferir se nada corta os olhos no quadro, como a barra de uma janela.

### NPCs importantes

Vale para quem tem nome e peso na história (chefe, mercador, família de alguém). Figurante continua sendo `morador()`.

1. **Pesquisar antes de modelar.** Ver imagens oficiais e a wiki do jogo e escrever no `checagem.md`, com a fonte, de 5 a 7 traços:
   silhueta e altura, chapéu ou cabelo, rosto, roupa, cores, arma ou objeto e jeito de se mexer.
2. **Modelar os traços, do mais visível para o menor.** Silhueta, cabeça e arma primeiro: são eles que se reconhecem no celular.
   As cores vêm do original, um pouco apagadas para não competir com o Donecker.
3. **Construir em código, no nosso low poly.** Parecido, mas feito por nós: não usar modelo, textura ou imagem extraída do jogo.
4. **Mostrar ao dono antes do render final:** a foto do NPC ao lado da lista de traços.
5. **Guardar** em `povo.py` com o nome do personagem e foto em `catalogo.py`.

**`trapaceiro`** (em `pecas.py`): personagem nosso, aprovado pelo dono, para qualquer golpista ou ladrão. **Não é o Patches**, e ainda não apareceu em vídeo. **O visual não muda sem o dono pedir.** Usa as poses, as mãos
e o `hand`/`pulso` do Donecker, curvado sozinho; a capinha escorre por cima do braço. Em outro corpo (aranha, robô, armadura), usar `cabeca_trap()` e `truques.bota`.

**`patches`** (em `pecas.py`): o Patches dos jogos, também aprovado pelo dono: careca, sorriso torto, pano cinza no pescoço, couro gasto e ombreira com pontas num lado só. Mesmos argumentos do `trapaceiro`.
O visual não muda sem o dono pedir. Em outro corpo, usar `cabeca_patches()`: a careca e o sorriso são a marca dele. **Como aranha, sem as botas:** as patas terminam em ponta (`pata`, em
`cenas/dark_souls_patches.py`). Exemplos no mesmo arquivo: `armadura_t`, `robo_bota`, `corpo_aranha`, `cav_patches` (dentro de um elmo aberto, `_elmo_a`) e `som_patches` (sombra com o sorriso aceso).

Exemplos prontos: `malenia`, com os sete traços em `productions/elden-ring-pote/checagem.md`; `escultor` e `emma`, em `productions/sekiro-tosse/checagem.md`. Nos dois últimos, barba, cabelo e
cores são de memória: conferir em imagem oficial se eles voltarem. A imagem da Wikipédia abre daqui; as wikis de fãs, não.

**`penetrator`** (em `povo.py`): a armadura do chefe de Demon's Souls, de joelho e apoiada na espada fincada, com os traços em `productions/demons-souls-porta/checagem.md`. É uma peça parada, sem ninguém dentro: para ele andar
ou lutar, falta criar o corpo com juntas.

Padre Gascoigne, para quando ele voltar: homem grande, de chapéu, com faixas cobrindo os olhos, machado de caçador em uma mão
e arma de fogo na outra; com metade da vida, vira fera. Barba, cabelo e lenço ainda precisam ser conferidos em imagem
oficial. O `pai` de `povo.py` é genérico: refazer antes de reaproveitar `caixinha`, `cemiterio` e `lembrou` em outro vídeo de Bloodborne.

## O que aprendemos

- **Gancho:** o primeiro quadro já é o impacto, com a ação começada e enchendo a tela. A fala entra em 0,3s.
- **Laço:** na última cena, usar `tt=u-D` como relógio e terminar com a pose e a câmera do primeiro quadro.
- **Cena parada cansa:** mais de 2 segundos sem mudança aparece logo nas folhas de quadros. Abrir perto de alguém e
  revelar o tamanho da cena com a câmera.
- **Figurantes em cores apagadas.** Roupa colorida rouba a atenção do Donecker e quebra o tom.
- **Tela escura de repente** costuma ser a câmera dentro de um pilar. Feixe de luz forte lava o rosto: usar pouco.
- **Close de olhos:** `VOZ['pisca']=0`, para ele não piscar bem na hora.
- **Som:** a voz precisa ficar pelo menos 8 dB acima do fundo; o `confere` mede por cena. No vídeo do Dark Souls, o piano
  de "espelho" ficou a 4 dB e a trilha de "mil-anos" a 7: baixar um pouco nos próximos.
- **Sombra conta a história sem mostrar violência.** Para ler como fera: cabeça de perfil, braços abertos e poucas sombras por
  vez. Dez juntas viram uma mancha preta.
- **Gola e chapéu escondem o rosto.** Com ele ajoelhado ou de cabeça baixa, descer a câmera até a altura do peito.
- **Quem anda, anda de frente para onde vai.** Virar o corpo para o lado do movimento; de costas, só se o roteiro pedir (o dono viu isso em dois trechos do Patches). Nenhum teste acusa: conferir em quadros seguidos.
- **Objeto na mão:** virar a frente dele para a câmera e segurar abaixo do queixo. De costas, a tampa tapa o rosto.
- **Primeira pessoa:** `sem` com `head` e `cape` deixa só os braços. Foi assim que ele tocou a caixinha.
- **Neblina e câmera longe não combinam.** Quando `perto` ou `alto` afastam a câmera, usar um clima com menos neblina: `limpo(.004,'florada')` é o mesmo clima com a neblina que você quiser.
- **Legenda fica a 72% da altura.** O que importa na cena precisa estar acima disso.
- **Passagem escura não apaga tudo.** Escurecer a até 45% da luz; quadro preto no meio do vídeo parece defeito e o `confere` acusa.
- **Não mexer nos `.py` com o `final` rodando.** Cada cena lê o código de novo e a conferência do fim usa os volumes antigos. Se mexer, rodar `confere` outra vez.
- **Vizinho colado esconde a mão.** Com gente em volta, abrir uns 2 de espaço de cada lado antes de um gesto com os dedos.
- **Objeto brilhante em close estoura.** Luz vermelha perto da câmera: força até .5; deixar escuro em volta e só o detalhe aceso.
- **Pulo para a câmera no laço:** quem está atrás precisa sair do quadro (abaixar e afundar), senão tapa quem pula. O último quadro tem que
  chegar à pose final antes de acabar, com uma folga de uns 0,05s.
- **Tela preta contando história** (jogo desligando): manter uma luzinha, poeira e a câmera andando. Mais de meio segundo igual parece travado.
- **Sumir com alguém no meio da ação** (`None` depois que cai) pede a mesma folga da função: a figurante sumiu 2 quadros antes e parou o render.
- **Música do jogo não entra.** Compor uma melodia própria em `sons.py` com a mesma emoção.
- **Pessoa real não é retratada.** Aparece só uma parte: `mao_terno` e a sombra da poltrona (`sombra_chefe`), em `objetos.py`. A cor da
  manga separa uma empresa da outra. Quem age na história é o Donecker.
- **Objeto que passa de mão em mão** costura o vídeo: a mesma peça (`caixa(brasa,t,aberta,poeira)`) em todas as cenas, com a brasa contando como a história vai.
- **Número vira tamanho.** 75 mil e 280 mil viraram uma torre em escala que quebra a placa. Vale mais que um contador sozinho.
- **Chão que some perto da câmera:** triângulo que passa por trás da câmera não é desenhado. Fazer piso em pedaços curtos, não em tábuas inteiras.
- **Dedo que agarra borda:** curvar pouco (perto de 10 e 20 graus). Com o punho fechado, a ponta entra no objeto e a mão parece cortada.
- **Corte dentro de cena pronta:** a função de `ator` pode mudar `s.giro`, `s.perto` e `s.alto` conforme `s.u` e devolver `None`. Uma cena de 11 segundos ganhou
  três enquadramentos assim (`_cam_ninguem`).
- **Palavra curta em `em()`** acha a errada: "e" encontra "ele" e "o" encontra "oitenta". Usar a palavra seguinte.
- **Quem bate e quem ajuda precisa ficar claro no primeiro segundo.** No gancho do vídeo do pote, o homem do pote pisava ao lado do Donecker caído, e parecia que era ele quem
  tinha derrubado o Donecker. Mostrar o vilão dando o golpe no mesmo quadro, e o amigo entrando entre os dois ou estendendo a mão. Lâmina de amigo não aponta para quem está no chão.
- **Personagem contra o sol some.** Pôr uma luz perto dele, do lado da câmera (`LUZ_M` nas cenas do pote), além da luz geral.
- **`e('de')` também acha "desvia".** A busca é pelo começo da palavra. Antes de usar `e('de',1)`, contar todas as palavras da cena que começam assim. Três cortes caíram na palavra
  errada no vídeo do pote por causa disso. Agora a prévia confere todas no fim e diz qual número usar ("palavras que disparam ações").
- **Braço levantado troca o lado do giro:** com `armR` perto de -160, para abrir o braço direito para fora o terceiro número é positivo. Com cabeça grande, `hand=` em
  (-2.15, 8.45, .55) é mais garantido: a mão aparece ao lado da cabeça.
- **Dois lutando de lado:** quem está na frente tapa o outro. Deixar 3 de distância, a câmera andando em volta e o rastro do golpe maior que os corpos. Lâmina comprida parada
  aponta para o chão, senão parece espetar quem está atrás.
- **Letra com til ou acento embaixo de número grande:** descer uns 30, senão o número cobre o til.
- **Contar no desenho o que a voz diz:** os 242 riscos estão mesmo lá. Quem pausar para contar vai achar o número certo.
- **Conferir antes do final:** texto grande que entra com zoom pode cortar nas bordas por um instante; figurante que passa na frente tapa o Donecker; câmera
  parada por 4 segundos cansa; e fundo aceso atrás dele deixa o rosto escuro. Os quatro passaram no vídeo do Demon's Souls.
- **Mudar peça de arquivo sem mudar a imagem:** o nome da função com `@unico` define o sorteio das cores. Trocou o nome, muda o desenho; por isso `_porao` tem o
  apelido `porao`. Para provar que nada mudou: `estudio.py _mede` antes e depois, e comparar as imagens.
- **Repetir o quadro do gancho no fim da história** pede as mesmas funções de câmera e de queda nos dois lugares (`cam_queda`, `inclina`, `pe_queda` no vídeo do Shadow of the
  Colossus). O relógio delas é um só, contado a partir do baque.
- **Sombra que ganha chifres:** filmar bem de cima, com pouca abertura (perto de 30). De frente, o chapéu tapa a sombra. O sol do clima precisa apontar para o mesmo lado da sombra desenhada.
- **Mudar de cena pronta no meio:** `CENA=usa(...)` fora da função, e nela `CENA.liga('nome')` na primeira vez. Serviu para usar `parado` até a metade e terminar com um plano novo.
- **Rosto deitado:** virar a cabeça para o lado da câmera, uns 35 graus. Virada para o outro lado, só aparecem orelha e cabelo, e parece uma mancha.
- **Texto grande de 6 letras:** tamanho até 180. `VENCEU` com 212 já passou da borda.
- **Tema que volta:** a mesma melodia em `sons.py`, com notas trocadas, vira a versão alegre (`_lamento(...,maior=1)`). Na hora dela, a trilha cai para quase zero em `curvas`.
- **O piano tem 14,6 segundos e não se repete.** No vídeo do colar, a roda da fogueira ia ficar sem música nenhuma. O `mix.py` agora avisa quando o trecho pedido é maior que ele. Para um
  final longo, usar dois trechos, o segundo entrando na cena mais importante. O começo dele é forte: durante a fala, volume perto de .35 a .45.
- **Melodia junto com a fala:** volume até .6 nos lamentos. Com .85 a .95 a voz ficou só 3 a 6 dB acima. Para corrigir som não precisa gerar o vídeo de novo: `mix.py <slug> pronto.mp4 novo.mp4` leva 15 segundos.
- **Som novo dá erro calado:** `sons.py` para no primeiro que falha e os seguintes não são gravados. Gerar um por vez e conferir se cada `.wav` existe.
- **Objeto que é a estrela do vídeo:** uma função só para ele e uma só para a luz dele (`segura` e `luz_colar`). Assim ele sai igual em todas as cenas. Conferir em cada uma se
  a legenda, a aba do chapéu ou a capa não o tapam: foi o defeito que mais apareceu no vídeo do colar.
- **Piada de "não acontece nada":** a preparação precisa ser enorme (tremor, raios, música subindo) e o resultado, minúsculo e em silêncio. Deixar a trilha em zero por meio segundo.
  O resultado pequeno (um confete) tem que cair longe do rosto e ter cor que não se confunda com a roupa.
- **Cortes dentro da cena:** em cena de 8 a 15 segundos, cada corte é um `if u<b1`, com `b1` um pouco antes da palavra (0,12 a 0,30s). O vídeo do colar tem de 2 a 5 por cena.
- **Duas folhas quase no mesmo lugar piscam** (letras de um mês apareciam em cima do outro). Desenhar a de baixo só quando a de cima começa a sair.
- **Texto que bate:** `zoom` deixava o desenho do fundo vazar dentro da letra enquanto ela crescia. Corrigido em `pecas.py`, e vale para todos os vídeos.
- **Palavra curta e pausa no `align.py`:** ele punha a pausa logo depois de "o", "um", "de". Agora evita: quem lê não para depois de palavra de uma ou duas letras.
- **Som que ensina:** a tosse é sempre o mesmo arquivo. Quem assiste aprende na primeira cena e, na quinta, já sabe o que ela quer dizer antes de ver quem tossiu. A trilha cai
  a zero logo antes de cada uma. Quando a doença acaba, o silêncio é que conta a notícia.
- **Tosse e fala não se misturam:** a tosse entra 0,1s antes do fim da palavra ou logo depois. Precisou de um respiro maior no fim da cena? `EX` do `align.py` aceita `slug/cena`,
  e o respiro vale só para aquele vídeo.
- **Queda vista de cima:** o corpo já começa quase deitado, com os pés para longe. De pé, o chapéu tapa o rosto inteiro.
- **Rosto na altura da legenda:** com texto grande em cima e o Donecker embaixo, a legenda caiu bem nos olhos dele. Juntar o texto no alto e afastar a câmera até o queixo ficar
  acima dela.
- **Cabelo é mecha, não capacete com espinhos** (pedido do dono do canal). Cada mecha é uma fita curva com quina no meio: um lado claro, outro escuro e brilho perto da raiz. Poucas e
  grandes na franja, abertas para fora nos lados. A referência do Donecker são as poses oficiais em 2D. Para outro personagem, usar `cabelo.gente` ou montar com `mecha`; não voltar ao `spike`.
  Malenia, o homem do pote e o rei têm cabelo próprio, no jeito antigo.
- **Cabelo cheio, com pontas abertas, e sem pele aparecendo** (pedido do dono do canal). O volume que a câmera vê vem dos `tufo` dos lados, com a parte larga virada para a frente e as pontas separadas; tufo de perfil
  some, e tufo largo demais vira um bloco redondo. Todo corte começa pelo `casco`, o fundo escuro que vai até a linha do cabelo. Chapéu, elmo e tiara apertam o cabelo com `dentro`. Conferir com `python3 scripts/3d/confere_cabelo.py`.
  A franja do Donecker é em pontas compridas, com uma mecha descendo entre os olhos (`FRANJA`, em `cabelo.py`): foi a escolha do dono entre três opções.
  As pontas dos lados dele ficam perto da cabeça, menos espetadas que nos outros personagens (pedido do dono).
- **Reflexo só do que está na frente do metal:** no gancho do Gundyr, o Donecker estava atrás do elmo e o "reflexo" dele saiu na frente, como um bonequinho. O dono estranhou, e com razão. Conferir de que lado o personagem está e, na dúvida, não usar reflexo.
- **Texto deitado no chão:** deixar longe dos pés. A bota tapou metade de um R e VOCÊ MORREU virou outra palavra; só apareceu na conferência do vídeo final.
- **Ele olhando para uma porta:** a câmera fica ao lado da porta e o corpo gira só até 130 graus. Com 160, só se vê a nuca.
- **Cena `preco` com alguém no fim da fila:** a função de `com` anda com a malha inteira no lugar da câmera (`com_tres`, em `cenas/sekiro_tosse.py`).
- **Nome de cena repetido** (`cura`, `bolsa`): o último vídeo em ordem alfabética ganha quando se escreve só o nome. Para a outra, usar `'video/cena'`. O `planos` parava com erro
  nesse caso; corrigido.
- **Som e texto de cena que vai para o catálogo:** em `EV` e `titulos`, escrever `em('cena','palavra')` por extenso. O catálogo só enxerga essa forma (e o atalho `e=em_('cena')`
  dentro da própria cena); palavra que ele não vê dispara no começo quando a cena é emprestada.
- **Mascote que não liga para nada:** o porquinho mastiga em quase todas as cenas, no mesmo ritmo e com o mesmo som. Parar de mastigar por um segundo vira piada, e pular no fim vira susto.
  Bicho que aparece muito precisa caber no quadro ao lado do Donecker: tamanho entre .7 e .95 e sempre com alguma coisa na boca ou o pratinho na frente.
- **Primeiro quadro com a arma à mostra:** lâmina erguida reta para cima sai do quadro vertical. Começar com ela apontada para a câmera, um pouco de lado; o golpe desce dali.
- **Laço com o gancho:** a mesma função do golpe, tocada ao contrário no último segundo do vídeo, deixa a pose, a câmera e a luz iguais às do primeiro quadro.
- **Acidente sem batida:** a moto sai do quadro, vem um barulho longe, um segundo de silêncio, e o capacete entra rolando. Foi pedido no roteiro e conta a notícia sem mostrar ninguém ferido.
- **Pessoa real:** só a sombra, toda preta e sem rosto (`pessoa`, em `cenas/fromsoftware_porco.py`). De frente e contra uma parede acesa, continua fácil de entender.
- **Papel perto da luz estoura:** nota vermelha virou laranja e papel virou lâmpada. Para capa ou revista grande, luz de até 1 e vermelho escuro (`#a3061a`).
- **Placa e legenda:** plaquinha em cima da mesa ficou escondida atrás da legenda. Texto do cenário vai na metade de cima do quadro.
- **`perto` menor que 1 afasta a câmera**, e ela pode entrar numa coluna que antes ficava atrás dela. Em `com`, tirar da malha o que está entre a câmera e a cena (`com_fogo`, em `cenas/fromsoftware_porco.py`).
- **Calendário como tabuleiro:** filmar bem de cima (uns 55 graus). De lado, sobra vazio em volta e o título some.
- **Bota como personagem (primeira versão do vídeo do Patches, trocada a pedido do dono pelo corpo inteiro):** ele era só uma bota e uma luva. Uma peça só, com poucos gestos (`cano`, `lado`, `ponta`, `amassa`), rende o vídeo inteiro: ela espera,
  disfarça, treme, agradece e dá tchau. Mostrar a bota no canto do quadro antes de cada chute: a graça é o público ver antes do Donecker.
- **Piada que se repete:** cada chute entra de um lado, com uma câmera e um corte diferentes, e o último é lento e carinhoso. Repetido igual, cansa no terceiro.
- **Trecho parado com ele de frente:** em vez de mexer a câmera, passar alguma coisa atrás dele sem ele ver. A bota na ponta do pé salvou dois segundos parados na cena `receita`.
- **Esconder sem sumir:** robô atrás do prédio precisa deixar uma pontinha para fora (o cano). Escondido de todo, o quadro parece vazio.
- **Sombra na parede que interage:** achatar a malha com `som_` (em `cenas/dark_souls_patches.py`) e pôr um `halo` claro atrás. O Donecker fica entre a câmera e a parede, longe da sombra, para o chapéu não tapar.
- **Caneca na mão:** segurar pela alça, com a caneca do lado da palma (`pega` e `caneca`, em `s_na_beira` de `cenas/dark_souls_patches.py`). Com a mão no centro da caneca, os dedos atravessam a madeira.
- **Mão que não acha lugar:** guardar o ponto numa constante e sortear posições vizinhas, medindo cada uma com `confere_bracos.olha`. Em menos de um minuto sai uma pose sem cruzamento (`OMBRO`, `RESG` e `BRA`, no mesmo arquivo).
- **Piso comprido perto da câmera some:** tábua que passa por trás da câmera é cortada inteira. Dividir em pedaços de umas 5 unidades.
- **Texto em placa:** palavra comprida sai pela lateral no quadro vertical. `placa_m` aceita duas linhas (`'NÃO\nPERDOEI'`), com a altura maior.
- **Cena pronta com outro ritmo:** `usa('nome')` leva 8 segundos para a cor voltar. Chamada de dentro de outra função (`CENA.liga('nome')`), dá para trocar o clima na palavra certa e cortar para uma câmera própria.
- **Objeto como personagem teimoso (vídeo da porta):** a porta não tem rosto nem fala. Ela responde sempre do mesmo jeito: a luz de baixo pisca (`ri`, em `cenas/demons_souls_porta.py`) junto com o
  mesmo risinho (`3d/porta_ri`). Mostrar no gancho e repetir a cada falha: na terceira vez, o público ri antes dela.
- **Silhueta sem rosto de verdade:** pintar o boneco de preto ainda deixa um traço de olho e de boca visível de perto. Usar uma cor só na malha inteira (`sombra`, em `cenas/demons_souls_porta.py`).
- **Câmera que segue algo que sobe:** a câmera precisa subir no mesmo ritmo do objeto. Com a câmera na cena inteira e o objeto em 1 segundo, ele saía pelo alto do quadro no meio do movimento.
- **Cambalhota e agachamento:** a pose dobra as pernas, mas não sabe onde está o chão. `pisa(pose,o,yaw)`, no mesmo arquivo, devolve o lugar em que a sola encosta; no giro, subir a malha pelo ponto mais baixo dela.
- **Piso até a câmera:** cenário feito para ser visto de longe tem chão curto. Num plano mais perto, a ponta da espada aparecia embaixo do piso e o Donecker parecia flutuar. Prolongar o chão para trás da câmera, em pedaços.
- **Mundo espelhado:** `esp` vira a malha e `vira_pagina` troca uma imagem pela outra como folha de livro. A placa escrita ao contrário é o que conta a piada: sem texto na cena, ninguém percebe que virou.
- **Imagem dentro da imagem (`quadro_tv`) quadricula em tela cheia:** a prévia é pequena e não mostra. Se a foto ou a tela ocupa o quadro todo, usar perto de 360 pontos de largura (`quadro_tv(...,360,520)`); o padrão, 120, é
  para televisão ao fundo. Olhar um quadro do vídeo final em tamanho real antes de entregar.
- **Piano na entrada da cena:** o começo dele é forte e a voz ficou só 7,9 dB acima. `curvas` aceita uma lista de volumes no lugar do número: começar em .33 e subir para .44 quando a fala folga.
- **Letreiro que mostra número inventado:** os 5 e 12 do corvo só querem dizer "poucas". Anotar no `checagem.md` que são nossos.
- **`compara` contra cópia velha:** ele acusou 96 cenas diferentes porque o `origin/main` da pasta estava atrasado. Agora ele baixa o do GitHub antes. Se muita cena mudar sem motivo,
  desconfiar da base antes de mexer no código.
- **Televisão desligada atrás do rosto vira um buraco preto.** Em plano fechado, deixar o jogo passando nela, mesmo que seja só o campo vazio com brasas (`tv_campo`, em `cenas/elden_ring_mente.py`).
- **A cena `contador` fica parada nos últimos 20%.** São quase 2 segundos numa cena de 9. Cortar para um plano novo antes de acabar, como em `s_atraso`: ele caído em cima do relógio.
- **Pensamento é um lugar, não um balão.** O que a pessoa imagina acontece num palco escuro com holofote (`palco_mente`), e o resultado aparece na televisão. O mesmo palco volta em várias cenas, e ninguém precisa explicar.
- **Luz que conta o estado:** a touca apagada, piscando ou cheia diz sozinha se o comando saiu. `acende(x,n,dur)` acende uma bolinha por vez, e o som `bip` acompanha.
- **Pessoa com deficiência:** sem pena e sem heroísmo. A cadeira é só a cadeira, a pessoa olha os jogos como qualquer cliente, e o rosto é curioso, não triste.
- **Nome na tela fica na frente de tudo.** No celular, os corações passavam por cima das últimas letras do apelido. O enfeite vai atrás da placa do nome.
- **Perseguir a borda:** quem empurra algo grande fica no canto do quadro e é cortado. Enquadrar primeiro a pessoa e deixar a pedra sair do quadro.
- **Braço que não alcança o papel:** o braço vai só até 2,4 do ombro. Para riscar um desenho grande, pôr uma vareta com carvão na mão: ela liga a mão ao ponto do traço (`s_mural`, em `cenas/dark_souls_2_elevador.py`).
- **Escolher a posição medindo:** com o braço dentro da corrente, 20 combinações de lugar e giro foram testadas em paralelo com `confere_bracos.py`, em menos de um minuto. Bastava meio passo para o centro.
- **Mão ao lado do corpo entra na mesa:** perto de um tampo, apoiar a mão nele com a palma para baixo (`na_mesa`, no mesmo arquivo). Fica natural e resolve o cruzamento.
- **Partícula perto da câmera vira triângulo gigante:** tirar da malha tudo que estiver a menos de 9 passos do olho (`neve_cinza(...,olho=...)`).
- **Objeto parceiro de cena:** o elevador sai sempre da mesma função (`elev`), até na miniatura e no cartaz, e toca sempre o mesmo `sininho`. A trilha cai a zero em cada toque.
- **Memória que se apaga:** cada coisa do fundo some em pedaços que o vento leva (`some`), e a cor vai embora junto. Quando não sobra nada, juntar só as malhas que ainda têm triângulos: `join` de lista vazia dá erro.
- **Mundo embaçado e linha de luz** (vídeo dos 23 minutos, `cenas/dark_souls_23_minutos.py`): `emb` transforma o quadro em blocos e aceita áreas com blocos menores (`nit`), para rosto e texto continuarem
  legíveis; `varre` passa a linha que deixa tudo nítido. São feitos em `titulos()`, por cima do quadro pronto, então servem também para uma cena reaproveitada com `usa()`.
- **Relógio com hora escrita:** `crono` tem a plaquinha embaixo do ponteiro, e a legenda passa por cima dela em plano fechado. Com `py=.46` ela sobe para a metade de cima do mostrador.
- **Montar algo peça por peça:** as peças da chave voavam sozinhas até o lugar. O que resolveu: uma caixa de peças na mesa, a peça presa à palma da mão no caminho e só então encaixada (`s_madrugadas`,
  com `chave23(so=i)`). Quem monta fica em pé ao lado da peça, não atrás dela, senão o braço não alcança e a cabeça tapa.
- **Tirar o chapéu:** ele gira preso à mão pela aba, para fora, e desce ao lado do corpo (`ele`, dentro de `s_janela`). Levar em linha reta até o peito atravessa a cabeça.
- **Dois planos quase iguais seguidos parecem defeito.** Se a câmera e a pessoa mudam só um pouco no corte, a imagem dá um pulinho. Emendar: o segundo plano começa exatamente onde o primeiro termina
  (câmera, pose, lugar e objeto na mão), ou então mudar bastante o enquadramento. O `confere_saltos.py` acusa.
- **O piano tem 14,6 s e não se repete.** Pedir um trecho maior em `curvas()` deixa silêncio. Usar em dois trechos, com a trilha voltando baixinho no meio.
- **Contagem que só diminui:** calendário, prazo e relógio atravessam vários planos. Cada plano começa no número em que o anterior parou.

## Regras

- Não mude rosto, roupa, cores ou proporção do boneco sem o dono do canal pedir.
- NPC importante é parecido com o original do jogo, mas modelado por nós em low poly, sem arquivo extraído do jogo.
- Duração: cerca de 3 palavras por segundo com a voz do canal. Para 2min15, 405 palavras; o limite é 3 minutos.

## Thumbs (YouTube Shorts e TikTok)

### Sistema novo: luz de verdade e composições por estilo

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

#### A frase (pedido do dono, vale sempre)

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

#### Composição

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

### Sistema anterior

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
