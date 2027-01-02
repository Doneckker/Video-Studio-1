# O que aprendemos

Antes de escrever as cenas, ler as quatro primeiras partes. As outras, quando o assunto aparecer: `busca.py --secao Som`.
Lição nova entra na parte certa, em até três linhas.

## Gancho e laço

- **Gancho:** o primeiro quadro já é o impacto, com a ação começada e enchendo a tela. A fala entra em 0,3s.
- **Laço:** na última cena, usar `tt=u-D` como relógio e terminar com a pose e a câmera do primeiro quadro.
- **Pulo para a câmera no laço:** quem está atrás precisa sair do quadro (abaixar e afundar), senão tapa quem pula. O último quadro tem que
  chegar à pose final antes de acabar, com uma folga de uns 0,05s.
- **Repetir o quadro do gancho no fim da história** pede as mesmas funções de câmera e de queda nos dois lugares (`cam_queda`, `inclina`, `pe_queda` no vídeo do Shadow of the
  Colossus). O relógio delas é um só, contado a partir do baque.
- **Primeiro quadro com a arma à mostra:** lâmina erguida reta para cima sai do quadro vertical. Começar com ela apontada para a câmera, um pouco de lado; o golpe desce dali.
- **Laço com o gancho:** a mesma função do golpe, tocada ao contrário no último segundo do vídeo, deixa a pose, a câmera e a luz iguais às do primeiro quadro.

## Câmera, cortes e cenário

- **Cena parada cansa:** mais de 2 segundos sem mudança aparece logo nas folhas de quadros. Abrir perto de alguém e
  revelar o tamanho da cena com a câmera.
- **Tela escura de repente** costuma ser a câmera dentro de um pilar. Feixe de luz forte lava o rosto: usar pouco.
- **Gola e chapéu escondem o rosto.** Com ele ajoelhado ou de cabeça baixa, descer a câmera até a altura do peito.
- **Primeira pessoa:** `sem` com `head` e `cape` deixa só os braços. Foi assim que ele tocou a caixinha.
- **Neblina e câmera longe não combinam.** Quando `perto` ou `alto` afastam a câmera, usar um clima com menos neblina: `limpo(.004,'florada')` é o mesmo clima com a neblina que você quiser.
- **Chão que some perto da câmera:** triângulo que passa por trás da câmera não é desenhado. Fazer piso em pedaços curtos, não em tábuas inteiras.
- **Conferir antes do final:** texto grande que entra com zoom pode cortar nas bordas por um instante; figurante que passa na frente tapa o Donecker; câmera
  parada por 4 segundos cansa; e fundo aceso atrás dele deixa o rosto escuro. Os quatro passaram no vídeo do Demon's Souls.
- **Cortes dentro da cena:** em cena de 8 a 15 segundos, cada corte é um `if u<b1`, com `b1` um pouco antes da palavra (0,12 a 0,30s). O vídeo do colar tem de 2 a 5 por cena.
- **Ele olhando para uma porta:** a câmera fica ao lado da porta e o corpo gira só até 130 graus. Com 160, só se vê a nuca.
- **Calendário como tabuleiro:** filmar bem de cima (uns 55 graus). De lado, sobra vazio em volta e o título some.
- **Trecho parado com ele de frente:** em vez de mexer a câmera, passar alguma coisa atrás dele sem ele ver. A bota na ponta do pé salvou dois segundos parados na cena `receita`.
- **Esconder sem sumir:** robô atrás do prédio precisa deixar uma pontinha para fora (o cano). Escondido de todo, o quadro parece vazio.
- **Piso comprido perto da câmera some:** tábua que passa por trás da câmera é cortada inteira. Dividir em pedaços de umas 5 unidades.
- **Câmera que segue algo que sobe:** a câmera precisa subir no mesmo ritmo do objeto. Com a câmera na cena inteira e o objeto em 1 segundo, ele saía pelo alto do quadro no meio do movimento.
- **Piso até a câmera:** cenário feito para ser visto de longe tem chão curto. Num plano mais perto, a ponta da espada aparecia embaixo do piso e o Donecker parecia flutuar. Prolongar o chão para trás da câmera, em pedaços.
- **Mundo espelhado:** `esp` vira a malha e `vira_pagina` troca uma imagem pela outra como folha de livro. A placa escrita ao contrário é o que conta a piada: sem texto na cena, ninguém percebe que virou.
- **Imagem dentro da imagem (`quadro_tv`) quadricula em tela cheia:** a prévia é pequena e não mostra. Se a foto ou a tela ocupa o quadro todo, usar perto de 360 pontos de largura (`quadro_tv(...,360,520)`); o padrão, 120, é
  para televisão ao fundo. Olhar um quadro do vídeo final em tamanho real antes de entregar.
- **Perseguir a borda:** quem empurra algo grande fica no canto do quadro e é cortado. Enquadrar primeiro a pessoa e deixar a pedra sair do quadro.
- **Partícula perto da câmera vira triângulo gigante:** tirar da malha tudo que estiver a menos de 9 passos do olho (`neve_cinza(...,olho=...)`).
- **Mundo embaçado e linha de luz** (vídeo dos 23 minutos, `cenas/dark_souls_23_minutos.py`): `emb` transforma o quadro em blocos e aceita áreas com blocos menores (`nit`), para rosto e texto continuarem
  legíveis; `varre` passa a linha que deixa tudo nítido. São feitos em `titulos()`, por cima do quadro pronto, então servem também para uma cena reaproveitada com `usa()`.
- **Dois planos quase iguais seguidos parecem defeito.** Se a câmera e a pessoa mudam só um pouco no corte, a imagem dá um pulinho. Emendar: o segundo plano começa exatamente onde o primeiro termina
  (câmera, pose, lugar e objeto na mão), ou então mudar bastante o enquadramento. O `confere_saltos.py` acusa.

## Corpo, mãos e cabelo

- **Close de olhos:** `VOZ['pisca']=0`, para ele não piscar bem na hora.
- **Quem anda, anda de frente para onde vai.** Virar o corpo para o lado do movimento; de costas, só se o roteiro pedir (o dono viu isso em dois trechos do Patches). Nenhum teste acusa: conferir em quadros seguidos.
- **Vizinho colado esconde a mão.** Com gente em volta, abrir uns 2 de espaço de cada lado antes de um gesto com os dedos.
- **Dedo que agarra borda:** curvar pouco (perto de 10 e 20 graus). Com o punho fechado, a ponta entra no objeto e a mão parece cortada.
- **Braço levantado troca o lado do giro:** com `armR` perto de -160, para abrir o braço direito para fora o terceiro número é positivo. Com cabeça grande, `hand=` em
  (-2.15, 8.45, .55) é mais garantido: a mão aparece ao lado da cabeça.
- **Dois lutando de lado:** quem está na frente tapa o outro. Deixar 3 de distância, a câmera andando em volta e o rastro do golpe maior que os corpos. Lâmina comprida parada
  aponta para o chão, senão parece espetar quem está atrás.
- **Rosto deitado:** virar a cabeça para o lado da câmera, uns 35 graus. Virada para o outro lado, só aparecem orelha e cabelo, e parece uma mancha.
- **Queda vista de cima:** o corpo já começa quase deitado, com os pés para longe. De pé, o chapéu tapa o rosto inteiro.
- **Cabelo é mecha, não capacete com espinhos** (pedido do dono do canal). Cada mecha é uma fita curva com quina no meio: um lado claro, outro escuro e brilho perto da raiz. Poucas e
  grandes na franja, abertas para fora nos lados. A referência do Donecker são as poses oficiais em 2D. Para outro personagem, usar `cabelo.gente` ou montar com `mecha`; não voltar ao `spike`.
  Malenia, o homem do pote e o rei têm cabelo próprio, no jeito antigo.
- **Cabelo cheio, com pontas abertas, e sem pele aparecendo** (pedido do dono do canal). O volume que a câmera vê vem dos `tufo` dos lados, com a parte larga virada para a frente e as pontas separadas; tufo de perfil
  some, e tufo largo demais vira um bloco redondo. Todo corte começa pelo `casco`, o fundo escuro que vai até a linha do cabelo. Chapéu, elmo e tiara apertam o cabelo com `dentro`. Conferir com `python3 scripts/3d/confere_cabelo.py`.
  A franja do Donecker é em pontas compridas, com uma mecha descendo entre os olhos (`FRANJA`, em `cabelo.py`): foi a escolha do dono entre três opções.
  As pontas dos lados dele ficam perto da cabeça, menos espetadas que nos outros personagens (pedido do dono).
- **Mão que não acha lugar:** guardar o ponto numa constante e sortear posições vizinhas, medindo cada uma com `confere_bracos.olha`. Em menos de um minuto sai uma pose sem cruzamento (`OMBRO`, `RESG` e `BRA`, no mesmo arquivo).
- **Cambalhota e agachamento:** a pose dobra as pernas, mas não sabe onde está o chão. `pisa(pose,o,yaw)`, no mesmo arquivo, devolve o lugar em que a sola encosta; no giro, subir a malha pelo ponto mais baixo dela.
- **Braço que não alcança o papel:** o braço vai só até 2,4 do ombro. Para riscar um desenho grande, pôr uma vareta com carvão na mão: ela liga a mão ao ponto do traço (`s_mural`, em `cenas/dark_souls_2_elevador.py`).
- **Escolher a posição medindo:** com o braço dentro da corrente, 20 combinações de lugar e giro foram testadas em paralelo com `confere_bracos.py`, em menos de um minuto. Bastava meio passo para o centro.
- **Mão ao lado do corpo entra na mesa:** perto de um tampo, apoiar a mão nele com a palma para baixo (`na_mesa`, no mesmo arquivo). Fica natural e resolve o cruzamento.

## Objetos

- **Objeto na mão:** virar a frente dele para a câmera e segurar abaixo do queixo. De costas, a tampa tapa o rosto.
- **Objeto que passa de mão em mão** costura o vídeo: a mesma peça (`caixa(brasa,t,aberta,poeira)`) em todas as cenas, com a brasa contando como a história vai.
- **Objeto que é a estrela do vídeo:** uma função só para ele e uma só para a luz dele (`segura` e `luz_colar`). Assim ele sai igual em todas as cenas. Conferir em cada uma se
  a legenda, a aba do chapéu ou a capa não o tapam: foi o defeito que mais apareceu no vídeo do colar.
- **Duas folhas quase no mesmo lugar piscam** (letras de um mês apareciam em cima do outro). Desenhar a de baixo só quando a de cima começa a sair.
- **Caneca na mão:** segurar pela alça, com a caneca do lado da palma (`pega` e `caneca`, em `s_na_beira` de `cenas/dark_souls_patches.py`). Com a mão no centro da caneca, os dedos atravessam a madeira.
- **Objeto parceiro de cena:** o elevador sai sempre da mesma função (`elev`), até na miniatura e no cartaz, e toca sempre o mesmo `sininho`. A trilha cai a zero em cada toque.
- **Montar algo peça por peça:** as peças da chave voavam sozinhas até o lugar. O que resolveu: uma caixa de peças na mesa, a peça presa à palma da mão no caminho e só então encaixada (`s_madrugadas`,
  com `chave23(so=i)`). Quem monta fica em pé ao lado da peça, não atrás dela, senão o braço não alcança e a cabeça tapa.
- **Tirar o chapéu:** ele gira preso à mão pela aba, para fora, e desce ao lado do corpo (`ele`, dentro de `s_janela`). Levar em linha reta até o peito atravessa a cabeça.
- **Copo de vidro low poly:** barras em volta inteira viram gaiola. Bastam os dois aros, as duas bordas de lado e dois ou três reflexos finos virados para a câmera (`copo_i` e `az_`, no vídeo do Bloodborne).

## Luz, cor e sombra

- **Figurantes em cores apagadas.** Roupa colorida rouba a atenção do Donecker e quebra o tom.
- **Sombra conta a história sem mostrar violência.** Para ler como fera: cabeça de perfil, braços abertos e poucas sombras por
  vez. Dez juntas viram uma mancha preta.
- **Passagem escura não apaga tudo.** Escurecer a até 45% da luz; quadro preto no meio do vídeo parece defeito e o `confere` acusa.
- **Objeto brilhante em close estoura.** Luz vermelha perto da câmera: força até .5; deixar escuro em volta e só o detalhe aceso.
- **Tela preta contando história** (jogo desligando): manter uma luzinha, poeira e a câmera andando. Mais de meio segundo igual parece travado.
- **Personagem contra o sol some.** Pôr uma luz perto dele, do lado da câmera (`LUZ_M` nas cenas do pote), além da luz geral.
- **Sombra que ganha chifres:** filmar bem de cima, com pouca abertura (perto de 30). De frente, o chapéu tapa a sombra. O sol do clima precisa apontar para o mesmo lado da sombra desenhada.
- **Reflexo só do que está na frente do metal:** no gancho do Gundyr, o Donecker estava atrás do elmo e o "reflexo" dele saiu na frente, como um bonequinho. O dono estranhou, e com razão. Conferir de que lado o personagem está e, na dúvida, não usar reflexo.
- **Papel perto da luz estoura:** nota vermelha virou laranja e papel virou lâmpada. Para capa ou revista grande, luz de até 1 e vermelho escuro (`#a3061a`).
- **Sombra na parede que interage:** achatar a malha com `som_` (em `cenas/dark_souls_patches.py`) e pôr um `halo` claro atrás. O Donecker fica entre a câmera e a parede, longe da sombra, para o chapéu não tapar.
- **Silhueta sem rosto de verdade:** pintar o boneco de preto ainda deixa um traço de olho e de boca visível de perto. Usar uma cor só na malha inteira (`sombra`, em `cenas/demons_souls_porta.py`).
- **Televisão desligada atrás do rosto vira um buraco preto.** Em plano fechado, deixar o jogo passando nela, mesmo que seja só o campo vazio com brasas (`tv_campo`, em `cenas/elden_ring_mente.py`).
- **Luz que conta o estado:** a touca apagada, piscando ou cheia diz sozinha se o comando saiu. `acende(x,n,dur)` acende uma bolinha por vez, e o som `bip` acompanha.

## Texto e legenda

- **Legenda fica a 72% da altura.** O que importa na cena precisa estar acima disso.
- **Letra com til ou acento embaixo de número grande:** descer uns 30, senão o número cobre o til.
- **Texto grande de 6 letras:** tamanho até 180. `VENCEU` com 212 já passou da borda.
- **Texto que bate:** `zoom` deixava o desenho do fundo vazar dentro da letra enquanto ela crescia. Corrigido em `pecas.py`, e vale para todos os vídeos.
- **Rosto na altura da legenda:** com texto grande em cima e o Donecker embaixo, a legenda caiu bem nos olhos dele. Juntar o texto no alto e afastar a câmera até o queixo ficar
  acima dela.
- **Texto deitado no chão:** deixar longe dos pés. A bota tapou metade de um R e VOCÊ MORREU virou outra palavra; só apareceu na conferência do vídeo final.
- **Placa e legenda:** plaquinha em cima da mesa ficou escondida atrás da legenda. Texto do cenário vai na metade de cima do quadro.
- **Texto em placa:** palavra comprida sai pela lateral no quadro vertical. `placa_m` aceita duas linhas (`'NÃO\nPERDOEI'`), com a altura maior.
- **Nome na tela fica na frente de tudo.** No celular, os corações passavam por cima das últimas letras do apelido. O enfeite vai atrás da placa do nome.
- **Relógio com hora escrita:** `crono` tem a plaquinha embaixo do ponteiro, e a legenda passa por cima dela em plano fechado. Com `py=.46` ela sobe para a metade de cima do mostrador.
- **Número ou ícone no canto da tela:** some quando alguma coisa importante sobe para trás dele. No Bloodborne ele cobria a cabeça das criaturas; bastou `al` cair para zero naquela palavra.

## História, piada e pessoas

- **Pessoa real não é retratada.** Aparece só uma parte: `mao_terno` e a sombra da poltrona (`sombra_chefe`), em `objetos.py`. A cor da
  manga separa uma empresa da outra. Quem age na história é o Donecker.
- **Número vira tamanho.** 75 mil e 280 mil viraram uma torre em escala que quebra a placa. Vale mais que um contador sozinho.
- **Quem bate e quem ajuda precisa ficar claro no primeiro segundo.** No gancho do vídeo do pote, o homem do pote pisava ao lado do Donecker caído, e parecia que era ele quem
  tinha derrubado o Donecker. Mostrar o vilão dando o golpe no mesmo quadro, e o amigo entrando entre os dois ou estendendo a mão. Lâmina de amigo não aponta para quem está no chão.
- **Contar no desenho o que a voz diz:** os 242 riscos estão mesmo lá. Quem pausar para contar vai achar o número certo.
- **Piada de "não acontece nada":** a preparação precisa ser enorme (tremor, raios, música subindo) e o resultado, minúsculo e em silêncio. Deixar a trilha em zero por meio segundo.
  O resultado pequeno (um confete) tem que cair longe do rosto e ter cor que não se confunda com a roupa.
- **Mascote que não liga para nada:** o porquinho mastiga em quase todas as cenas, no mesmo ritmo e com o mesmo som. Parar de mastigar por um segundo vira piada, e pular no fim vira susto.
  Bicho que aparece muito precisa caber no quadro ao lado do Donecker: tamanho entre .7 e .95 e sempre com alguma coisa na boca ou o pratinho na frente.
- **Acidente sem batida:** a moto sai do quadro, vem um barulho longe, um segundo de silêncio, e o capacete entra rolando. Foi pedido no roteiro e conta a notícia sem mostrar ninguém ferido.
- **Pessoa real:** só a sombra, toda preta e sem rosto (`pessoa`, em `cenas/fromsoftware_porco.py`). De frente e contra uma parede acesa, continua fácil de entender.
- **Bota como personagem (primeira versão do vídeo do Patches, trocada a pedido do dono pelo corpo inteiro):** ele era só uma bota e uma luva. Uma peça só, com poucos gestos (`cano`, `lado`, `ponta`, `amassa`), rende o vídeo inteiro: ela espera,
  disfarça, treme, agradece e dá tchau. Mostrar a bota no canto do quadro antes de cada chute: a graça é o público ver antes do Donecker.
- **Piada que se repete:** cada chute entra de um lado, com uma câmera e um corte diferentes, e o último é lento e carinhoso. Repetido igual, cansa no terceiro.
- **Objeto como personagem teimoso (vídeo da porta):** a porta não tem rosto nem fala. Ela responde sempre do mesmo jeito: a luz de baixo pisca (`ri`, em `cenas/demons_souls_porta.py`) junto com o
  mesmo risinho (`3d/porta_ri`). Mostrar no gancho e repetir a cada falha: na terceira vez, o público ri antes dela.
- **Letreiro que mostra número inventado:** os 5 e 12 do corvo só querem dizer "poucas". Anotar no `checagem.md` que são nossos.
- **Pensamento é um lugar, não um balão.** O que a pessoa imagina acontece num palco escuro com holofote (`palco_mente`), e o resultado aparece na televisão. O mesmo palco volta em várias cenas, e ninguém precisa explicar.
- **Pessoa com deficiência:** sem pena e sem heroísmo. A cadeira é só a cadeira, a pessoa olha os jogos como qualquer cliente, e o rosto é curioso, não triste.
- **Memória que se apaga:** cada coisa do fundo some em pedaços que o vento leva (`some`), e a cor vai embora junto. Quando não sobra nada, juntar só as malhas que ainda têm triângulos: `join` de lista vazia dá erro.
- **Contagem que só diminui:** calendário, prazo e relógio atravessam vários planos. Cada plano começa no número em que o anterior parou.

## Som

- **Som:** a voz precisa ficar pelo menos 8 dB acima do fundo; o `confere` mede por cena. No vídeo do Dark Souls, o piano
  de "espelho" ficou a 4 dB e a trilha de "mil-anos" a 7: baixar um pouco nos próximos.
- **Música do jogo não entra.** Compor uma melodia própria em `sons.py` com a mesma emoção.
- **Tema que volta:** a mesma melodia em `sons.py`, com notas trocadas, vira a versão alegre (`_lamento(...,maior=1)`). Na hora dela, a trilha cai para quase zero em `curvas`.
- **O piano tem 14,6 segundos e não se repete.** No vídeo do colar, a roda da fogueira ia ficar sem música nenhuma. O `mix.py` agora avisa quando o trecho pedido é maior que ele. Para um
  final longo, usar dois trechos, o segundo entrando na cena mais importante. O começo dele é forte: durante a fala, volume perto de .35 a .45.
- **Melodia junto com a fala:** volume até .6 nos lamentos. Com .85 a .95 a voz ficou só 3 a 6 dB acima. Para corrigir som não precisa gerar o vídeo de novo: `mix.py <slug> pronto.mp4 novo.mp4` leva 15 segundos.
- **Som novo dá erro calado:** `sons.py` para no primeiro que falha e os seguintes não são gravados. Gerar um por vez e conferir se cada `.wav` existe.
- **Som que ensina:** a tosse é sempre o mesmo arquivo. Quem assiste aprende na primeira cena e, na quinta, já sabe o que ela quer dizer antes de ver quem tossiu. A trilha cai
  a zero logo antes de cada uma. Quando a doença acaba, o silêncio é que conta a notícia.
- **Tosse e fala não se misturam:** a tosse entra 0,1s antes do fim da palavra ou logo depois. Precisou de um respiro maior no fim da cena? `EX` do `align.py` aceita `slug/cena`,
  e o respiro vale só para aquele vídeo.
- **Piano na entrada da cena:** o começo dele é forte e a voz ficou só 7,9 dB acima. `curvas` aceita uma lista de volumes no lugar do número: começar em .33 e subir para .44 quando a fala folga.
- **O piano tem 14,6 s e não se repete.** Pedir um trecho maior em `curvas()` deixa silêncio. Usar em dois trechos, com a trilha voltando baixinho no meio.

## Cenas prontas

- **Corte dentro de cena pronta:** a função de `ator` pode mudar `s.giro`, `s.perto` e `s.alto` conforme `s.u` e devolver `None`. Uma cena de 11 segundos ganhou
  três enquadramentos assim (`_cam_ninguem`).
- **Mudar de cena pronta no meio:** `CENA=usa(...)` fora da função, e nela `CENA.liga('nome')` na primeira vez. Serviu para usar `parado` até a metade e terminar com um plano novo.
- **Cena `preco` com alguém no fim da fila:** a função de `com` anda com a malha inteira no lugar da câmera (`com_tres`, em `cenas/sekiro_tosse.py`).
- **Nome de cena repetido** (`cura`, `bolsa`): o último vídeo em ordem alfabética ganha quando se escreve só o nome. Para a outra, usar `'video/cena'`. O `planos` parava com erro
  nesse caso; corrigido.
- **Som e texto de cena que vai para o catálogo:** em `EV` e `titulos`, escrever `em('cena','palavra')` por extenso. O catálogo só enxerga essa forma (e o atalho `e=em_('cena')`
  dentro da própria cena); palavra que ele não vê dispara no começo quando a cena é emprestada.
- **`perto` menor que 1 afasta a câmera**, e ela pode entrar numa coluna que antes ficava atrás dela. Em `com`, tirar da malha o que está entre a câmera e a cena (`com_fogo`, em `cenas/fromsoftware_porco.py`).
- **Cena pronta com outro ritmo:** `usa('nome')` leva 8 segundos para a cor voltar. Chamada de dentro de outra função (`CENA.liga('nome')`), dá para trocar o clima na palavra certa e cortar para uma câmera própria.
- **A cena `contador` fica parada nos últimos 20%.** São quase 2 segundos numa cena de 9. Cortar para um plano novo antes de acabar, como em `s_atraso`: ele caído em cima do relógio.

## Ferramentas e erros

- **Não mexer nos `.py` com o `final` rodando.** Cada cena lê o código de novo e a conferência do fim usa os volumes antigos. Se mexer, rodar `confere` outra vez.
- **Sumir com alguém no meio da ação** (`None` depois que cai) pede a mesma folga da função: a figurante sumiu 2 quadros antes e parou o render.
- **Palavra curta em `em()`** acha a errada: "e" encontra "ele" e "o" encontra "oitenta". Usar a palavra seguinte.
- **`e('de')` também acha "desvia".** A busca é pelo começo da palavra. Antes de usar `e('de',1)`, contar todas as palavras da cena que começam assim. Três cortes caíram na palavra
  errada no vídeo do pote por causa disso. Agora a prévia confere todas no fim e diz qual número usar ("palavras que disparam ações").
- **Mudar peça de arquivo sem mudar a imagem:** o nome da função com `@unico` define o sorteio das cores. Trocou o nome, muda o desenho; por isso `_porao` tem o
  apelido `porao`. Para provar que nada mudou: `estudio.py _mede` antes e depois, e comparar as imagens.
- **Palavra curta e pausa no `align.py`:** ele punha a pausa logo depois de "o", "um", "de". Agora evita: quem lê não para depois de palavra de uma ou duas letras.
- **`compara` contra cópia velha:** ele acusou 96 cenas diferentes porque o `origin/main` da pasta estava atrasado. Agora ele baixa o do GitHub antes. Se muita cena mudar sem motivo,
  desconfiar da base antes de mexer no código.
- **Ver pelos olhos de alguém:** desenhar o boneco e ficar só com os triângulos na frente do peito (`ci[:,2]>...`, em `s_o_pedido`). Sem o corte, a câmera fica dentro da cabeça.
- **Câmera dentro da parede redonda:** sala ou buraco em círculo precisa de um lado aberto para a câmera. Se o quadro sair de uma cor só, é isso.
- **Armadura clara perto de fogo estoura.** Com o personagem claro a 1 ou 2 metros da chama, baixar a cor da luz até os gomos e rebites voltarem a aparecer.
- **Quem cai visto de baixo:** inclinar o corpo todo uns 60 graus para a câmera (`root`), quase sem mexer na cabeça. Virando só a cabeça para trás, aparece a nuca.
- **Quem para de andar:** passar de `walk` para a pose parada com `pm` em 0,4 s. Trocar de uma vez dá um tranco que o `revisa` acusa como salto.
- **Capa furada na gola:** de costas e sem a espada nas costas, a `stance` comum deixa o corpo aparecer perto da gola do Donecker. Inclinar o tronco sem torcer, `spine=(14,0,0)`, e compensar na cabeça.
- **Dois cortes seguidos com o mesmo enquadramento parecem pulo**, mesmo com a ação diferente. Trocar o lado da câmera, ou começar a cena no quadro exato em que a anterior acabou (`decisao` começa onde `tanto-faz` termina).
- **Personagem que entra em plano parado** começa fora do quadro e anda até o lugar. Ligar o boneco já dentro do quadro faz ele surgir do nada.
- **Espada na boca passando por cima de alguém:** medir a distância da lâmina quadro a quadro e erguer o pescoço, em vez de confiar na folha de imagens.
- **Ver um lugar por dentro de um aro** (`buraco`): a câmera de dentro acompanha a distância da de fora; sem isso, quem está lá cresce demais e é cortado pela borda.
- **Gente longe, no fim de tarde, some no fundo:** na primeira versão do `mapa-cheio` os cavaleiros saíram escuros e o aceno não se lia. Roupa e cavalo claros (`_clareia`), pano colorido no punho e braço esticado varrendo do alto ao lado resolveram.
- **Criatura em contorno de luz precisa caber inteira no quadro:** cortada pela borda, vira um monte de riscos (o javali da cena `oito`). Conferir a silhueta toda no momento em que a fala diz o nome dela.
- **Duas funções com o mesmo nome no arquivo das cenas:** a segunda apaga a primeira sem avisar. Ao escrever a outra metade do vídeo, procurar o nome antes de criar. Vale também para arquivo de peças trazido com `import *`: uma função nova chamada `vira` escondeu a que outra cena usava, e o erro só apareceu ao desenhar o vídeo inteiro. Mexeu em peça, rodar o `revisa` sem nome de cena.
- **Cena com dezenas de pessoas:** o `confere_bracos` levou 8 minutos na `procurando`. Deixar terminar, rodando junto com outra coisa, em vez de cortar com limite de tempo.
- **Cena pronta com o mesmo nome da nova:** dentro de `com` e `ator`, `em()` devolve os momentos da cena antiga (tudo 0). Usar `_em('cena','palavra')`, de `pecas`.
- **`em('cena','e')` pega qualquer palavra que comece com `e`** (`então`, `enxergar`). Apoiar o momento numa palavra única e somar ou tirar alguns décimos.
- **Nomes reservados:** função chamada `viajante`, `guerreiro` ou `catarina` no arquivo do vídeo faz o `confere_bracos.py` procurar um corpo próprio e parar com erro de `juntas`. Usar outro nome.
- **Duas mãos no mesmo objeto do `yhorm`:** o `alvo` leva o pulso, não a palma, e a segunda mão fica no ar. Desenhar uma vez, medir onde a palma parou (`I_['mao']`) e corrigir o alvo, como faz `y_facao`.
