# Cenas prontas

Toda cena já feita pode entrar em outro vídeo, com câmera, ação, luz e som. Só mudam as palavras que disparam cada ação.
As fotos mostram o começo, o meio e o fim de cada uma.

**No roteiro**, escrever `usa` e o nome antes da cena:

    <!-- 3D: usa escolha (acender=ficar, ou=partir): ele olha para os dois caminhos -->
    [apresentador: Dois caminhos | cena3d: caminhos | pose: reflexao]

O `estudio.py nova` monta a cena. Momento que não for dito fica na mesma proporção do vídeo original.

**Em `cenas/<slug>.py`**, para ajustar:

    SC={
     'caminhos':usa('escolha',acender='ficar',ou='partir',jogo=.8,textos={'ACENDER':'FICAR','DEIXAR APAGAR':'PARTIR'},giro=12,perto=1.1),
    }

- Cada momento recebe o começo da palavra nova, `(palavra, repetição, fim)` ou uma fração da cena, de 0 a 1.
- `textos` troca os textos grandes. Sem ele, a cena entra sem texto.
- `giro` (graus, de -15 a 15) e `perto` (de 0.9 a 1.2) mudam a câmera, para a cena não ficar igual à do outro vídeo.
- A expressão de cada frase vem da cena original; para trocar, preencher `EMO['caminhos']`.
- Trocar o som: preencher `EV['caminhos']`.
- `ator`, `com`, `clima` e `alto` trocam os personagens, somam cenário e luz, mudam o clima e sobem a câmera: ver
  "Figurantes" no [README do 3D](../README.md).

Depois de cada vídeo, `python3 scripts/3d/estudio.py planos <slug>` coloca as cenas novas aqui.
Se uma cena nova fizer o mesmo que uma daqui, fica só a melhor: ver "No fim de cada vídeo" no [README do 3D](../README.md).

## quarenta-e-oito

![Tres momentos de cada cena](quarenta-e-oito.png)

| Cena | O que acontece | Segundos | Momentos, na ordem, e o que disparam | Som |
| --- | --- | --- | --- | --- |
| `queda` | O gigante acerta o Donecker, ele voa e cai. Texto "VOCÊ MORREU". | livre | nenhum: acompanha a duração | só trilha |
| `contador` | Mortes em sequência, em ângulos diferentes, com um número grande que sobe. | livre | nenhum: acompanha a duração | sim |
| `despertar` | Ele acorda deitado no acampamento e se levanta. | livre | nenhum: acompanha a duração | só trilha |
| `fogueira` | Sentado perto da fogueira, contando a história. A câmera dá a volta. | livre | nenhum: acompanha a duração | só trilha |
| `maldicao` | Um anel de fogo gira atrás dele. Ele cai e levanta várias vezes. | livre | nenhum: acompanha a duração | só trilha |
| `preco` | Fila de Doneckers perdendo a cor, um depois do outro. | livre | nenhum: acompanha a duração | só trilha |
| `vazios` | Ele no meio de uma multidão de encapuzados que vagam sem rumo. | livre | nenhum: acompanha a duração | só trilha |
| `nome` | Rosto de um encapuzado sem vida que, por um instante, volta a ter cor. | livre | nenhum: acompanha a duração | só trilha |
| `pergunta` | Ele olha para a câmera e faz uma pergunta, com encapuzados ao fundo. | livre | nenhum: acompanha a duração | só trilha |
| `motivo` | Quase apagada, a fogueira cresce e ele se levanta. | livre | nenhum: acompanha a duração | sim |
| `guerreiro` | Ele encontra um guerreiro sentado que ri. No fim, o guerreiro aparece perdido nas ruínas. | livre | nenhum: acompanha a duração | só trilha |
| `tela` | Ele cai dentro de uma televisão numa sala escura, e a tela desliga. | livre | nenhum: acompanha a duração | sim |
| `parado` | Ele perde a cor, imóvel. A câmera se afasta e tudo escurece. | livre | nenhum: acompanha a duração | só trilha |
| `neve` | Carro atolado na neve. Três encapuzados chegam e empurram. | livre | nenhum: acompanha a duração | só trilha |
| `sumiram` | O carro sobe a ladeira e os três somem na neve. | livre | nenhum: acompanha a duração | só trilha |
| `ajuda` | Dois aliados de luz surgem ao lado dele diante do gigante. | livre | nenhum: acompanha a duração | só trilha |
| `mensagem` | Sentado na fogueira, vê um aliado de luz, levanta e saca a espada. | livre | nenhum: acompanha a duração | sim |
| `quarenta-e-oito` | Close decidido. Depois corre, salta e ataca o gigante. | livre | nenhum: acompanha a duração | sim |
| `final` | De pé no acampamento, fala com o público e segura o chapéu. Olhos vermelhos se abrem no escuro. | livre | nenhum: acompanha a duração | só trilha |

## dark-souls-lenha

![Tres momentos de cada cena](dark-souls-lenha.png)

| Cena | O que acontece | Segundos | Momentos, na ordem, e o que disparam | Som |
| --- | --- | --- | --- | --- |
| `lenha` | Donecker ergue o braço em vitória e ele já está pegando fogo. O fogo explode. A palavra VENCEU queima e vira LENHA. | 5.7 | `venceu`: a primeira palavra gigante queima<br>`virou`: ele olha para o público, já carvão<br>`lenha`: a segunda palavra bate | sim |
| `festa` | Volta no tempo. Ele acende uma fogueira apagada, abre os braços esperando aplauso, olha em volta: ninguém. O fogo sobe pela mão. | 8.2 | `acendi`: a fogueira acende<br>`fiquei`: ele abre os braços e olha em volta<br>`fogo`: o fogo sobe pelo braço | sim |
| `faisca` | Mundo cinza e coberto de neblina. Uma faísca nasce no centro e a cor se espalha pelo chão em onda. | 8.9 | `começo`: ele some e a câmera vai para o centro<br>`nasceu`: a chama nasce e a cor se espalha<br>`quem`: as pessoas chegam perto do fogo<br>`virou`: o rei surge gigante atrás | sim |
| `reino` | Um rei colossal de costas, torres subindo do chão ao redor dele. No fim, todas as luzes piscam ao mesmo tempo. | 7.3 | `fogo`: o rei ergue a mão em chamas e as torres sobem<br>`ergueu`: fim do gesto<br>`ele_1`: as luzes piscam e apagam | sim |
| `medo-do-rei` | A sombra de pessoas comuns cresce na parede até ficar maior que o rei. Ele recua, vira para a chama e entra nela. | 9.5 | `porque`: o rei começa a recuar<br>`nossa`: as sombras ficam maiores que ele<br>`então`: corte para o rosto do rei<br>`usou`: ele anda até a fogueira<br>`lenha`: ele entra no fogo | sim |
| `mil-anos` | Silhueta do rei no fogo, imóvel. Em volta, o céu gira e as torres viram ruína em segundos. | 5.2 | `fogo`: as chamas crescem<br>`voltou`: clarão<br>`ficou`: o céu gira, as torres caem e o contador sobe | sim |
| `proxima` | A chama encolhe até virar uma brasa. A câmera sai dela e encontra o Donecker olhando para trás, sem entender. | 10.3 | `maldição`: corte para as pessoas de pé<br>`morre`: todas caem<br>`levanta`: levantam com os olhos em brasa<br>`fogo`: corte para a brasa com ele ao fundo<br>`aqui`: ele se vira, surpreso<br>`você`: aponta para si mesmo | sim |
| `profecia` | Uma luz dourada desce sobre o Donecker e uma coroa pousa no chapéu. A sombra dele no chão já está em chamas. | 9.9 | `escolhido`: a coroa desce<br>`rei`: a coroa pousa no chapéu<br>`bonito`: ele sorri, câmera perto<br>`preço`: a câmera sobe e mostra a sombra em chamas | sim |
| `outra-voz` | Ele cai num poço escuro. Dois olhos enormes se abrem atrás dele. Correntes finas aparecem presas aos pulsos dele. | 9.3 | `outra`: os olhos se abrem<br>`apagaram`: os olhos piscam<br>`planos`: as correntes puxam os pulsos | sim |
| `cinzas` | Porta gigante abre para um deserto de cinzas. No centro, um velho curvado, ainda soltando brasas, segura uma espada quase caindo. | 9.6 | `encontra_1`: corte da porta para o velho de perto<br>`música`: corte para os dois frente a frente, sol vermelho | sim |
| `espelho` | Close no rosto do velho. O fogo passa na frente e, por um instante, é o Donecker queimado que está ali. | 3.7 | `futuro`: o fogo passa e o velho vira o Donecker<br>`esperando_fim`: o fogo passa e volta ao velho | sim |
| `escolha` | Donecker de costas entre duas saídas. Esquerda: a fogueira. Direita: um corredor sem luz nenhuma. | 10.8 | `acender`: o lado do fogo cresce, ele olha para lá<br>`ou`: o fogo baixa, ele olha para o escuro<br>`jogo`: a câmera recua, ele olha os dois lados | sim |
| `soma` | Um guerreiro feito de brasa se levanta e troca de arma a cada golpe: espada, lança, cajado. Doneckers em silhueta aparecem dentro dele. | 9.6 | `sabe_fim`: livre<br>`terceiro`: o guerreiro se levanta<br>`soma`: silhuetas correm para dentro dele<br>`alimentou`: ele fica maior e brilha<br>`troca`: golpe de espada<br>`estilo`: golpe de lança<br>`luta`: golpe de cajado, com explosão | sim |
| `chapeu` | O capacete do guerreiro racha. Lá dentro, a aba de um chapéu de palha em brasa. | 3.6 | `fogueira`: o som da rachadura cresce<br>`tem`: o elmo se parte | sim |
| `todo-mundo` | Silhuetas de pessoas comuns em volta de fogueiras que já apagaram, jogando nelas as próprias coisas. Uma delas para e olha as mãos. | 6.9 | `tentando`: corte para uma pessoa olhando as mãos em brasa | sim |
| `coragem` | Donecker sentado na fogueira de sempre. O fogo baixa devagar e, no escuro, as estrelas aparecem pela primeira vez. | 6.0 | `deixar`: o fogo baixa<br>`descobrir`: ele olha para cima e as estrelas aparecem | sim |
| `volta` | A mesma cena do gancho. Ele estende a mão para a chama, os dedos param a um palmo do fogo. Close nos olhos. Corte seco. | 6.3 | `derrotei`: corte: o velho vira cinza e a coroa cai<br>`piano`: corte: tudo congela em volta dele<br>`estendi`: corte: a mão se aproxima do fogo<br>`parei`: corte: close nos olhos | sim |
| `fogo-ou-escuro` | Ele se vira para a câmera. Metade do rosto iluminada pelo fogo, metade no escuro. No último quadro o braço começa a pegar fogo e emenda no começo. | 5.2 | `você`: ele termina de se virar<br>`acende`: o lado do fogo cresce<br>`vai`: o lado escuro cresce<br>`fogo`: entra o primeiro texto<br>`ou_1`: entra o "OU"<br>`escuro`: entra o segundo texto<br>`aqui`: ele aponta para baixo<br>`embaixo_fim`: ele ergue o braço em chamas e emenda no gancho | sim |

## bloodborne-monstro

![Tres momentos de cada cena](bloodborne-monstro.png)

| Cena | O que acontece | Segundos | Momentos, na ordem, e o que disparam | Som |
| --- | --- | --- | --- | --- |
| `monstro` | A porta se abre com violência e a luz bate no Donecker. A sombra dele na parede vira uma fera, ele olha a própria mão e a palavra "MONSTRO" aparece rasgada. | 5.5 | `monstro_1`: só o som: a fera rosna<br>`você_1`: ele ergue o rosto para a câmera, que chega perto | sim |
| `oi` | Ele entra na rua de pedra acenando e os moradores saem das casas com tochas e forcados. | 7.3 | `levantei`: ele para e levanta a mão, dando tchau<br>`rua`: o sorriso some, as portas se abrem e a câmera recua<br>`inteira`: só o som: porta<br>`veio`: só o som: outra porta<br>`tocha`: as tochas acendem e ele levanta as duas mãos<br>`forcado`: os forcados apontam para ele | sim |
| `gritos` | Moradores gritam direto para a câmera, cada um com gesto e rosto próprios. | 9.2 | `presta`: antes dos gritos: ele leva a mão à orelha<br>`sai`: corte: o homem de boné manda sair<br>`você`: corte: a mulher acusa com o dedo<br>`é_1`: só o som: batida<br>`tudo`: corte: o velho aponta<br>`fera`: corte: o ferreiro grita de perto e os olhos acendem<br>`fera_1`: corte: todos apontam e a câmera foge para trás<br>`estão`: corte: o Donecker aponta para si mesmo | sim |
| `fresta` | Visto de dentro de uma casa, pela fresta da cortina: um estranho armado do lado de fora. | 7.1 | `um`: os olhos dele acendem e viram para dentro; a mãe puxa o filho<br>`estranho`: o vulto entra na janela<br>`derrubando`: golpe de espada (som) e ele para<br>`um_1`: só o som: batida<br>`um_2`: só o som: outra batida | sim |
| `cura` | Em luz dourada, moradores fazem fila na escadaria da igreja para receber o frasco. | 7.8 | `sangue`: o frasco é oferecido<br>`curar`: clarão: o doente larga a bengala e fica de pé<br>`vinha`: a câmera desce e mostra a fila inteira | sim |
| `frasco` | Ele gira o frasco entre os dedos e vê no vidro os olhos de uma fera. | 5.0 | `mesmo`: o frasco para de girar e a fera aparece no vidro | sim |
| `janela` | Janela acesa com grade: ele bate, a menina aparece em silhueta e entrega a caixinha de música. | 8.9 | `do`: três batidas na janela, um pouco antes<br>`menina`: a menina aparece atrás da grade<br>`pais`: os dois ficam tristes<br>`entrega`: ela passa a caixinha pela grade<br>`caixinha`: ele pega e a tampa abre | sim |
| `caixinha` | Dentro da caixinha, pai, mãe e filha giram. O pai escurece, volta com a música, e a mãe sai pela porta. | 11.3 | `esquece`: o boneco do pai se afasta e fica de costas<br>`elas`: só o som: a manivela<br>`tocam`: a música começa e as luzes giram<br>`lembra`: o pai volta para perto das duas<br>`naquela`: a luz esfria, a música para e o pai some<br>`saiu`: a mãe sai pela porta do fundo<br>`esqueceu`: a vela apaga e a porta quase fecha | sim |
| `cemiterio` | O pai de costas entre as lápides, arrastando o machado. Ele vira e só os olhos aparecem acima da gola. | 6.1 | `machado`: corte: as costas dele, o machado raspa no chão<br>`já`: corte: ele vira o rosto devagar<br>`quase`: só o som: coração<br>`ninguém`: só o som: rosnado, com os olhos já acesos | sim |
| `lembrou` | Pelos olhos do Donecker: ele gira a manivela, o pai solta o machado, lembra da filha, e a fera volta. | 8.1 | `parou`: corte: ele arregala os olhos e solta o machado<br>`levou`: as mãos vão à cabeça<br>`lembrou`: na parede, a sombra dele de mãos dadas com a filha<br>`depois`: a luz esfria e a sombra vira fera<br>`fera`: a câmera chega perto e os olhos acendem | sim |
| `broche` | Sozinho entre as lápides, ele vê um brilho vermelho no telhado e pega o broche com a ponta dos dedos. | 8.8 | `telhado`: corte: ele sobe no telhado e se ajoelha<br>`broche`: a mão alcança o broche<br>`vermelho`: só o som: brilho<br>`menina`: ele ergue o broche e olha<br>`jogo`: a câmera chega mais perto<br>`mas`: ele olha para a câmera<br>`sabe`: só o som: batida | sim |
| `mentira` | A mão da menina no vidro. Ele esconde o broche atrás das costas e aperta os dedos. | 5.1 | `aí`: corte: close nos olhos, antes disso a mão quase abre<br>`você_1`: ele encara a câmera | sim |
| `vazia` | Tela dividida pela janela: entregar o broche ou indicar o caminho. As duas luzes se apagam e só a caixinha fica. | 10.3 | `broche`: só o som: brilho<br>`chora`: lado esquerdo: ela chora<br>`manda`: lado direito: ele aponta o caminho<br>`agradece`: lado direito: ela sorri e dá tchau<br>`só`: os dois lados ficam iguais<br>`dois`: a luz apaga nos dois e a tela vira uma janela só<br>`dia`: só o som: vento<br>`volta`: ele chega à janela<br>`ela_3`: só o som: a caixinha perde a corda<br>`não`: ele baixa a cabeça e a câmera vai até a caixinha | sim |
| `verdade-ou-mentira` | O broche em uma mão, a outra fechada. No fim a porta se abre e a luz emenda no começo do vídeo. | 6.4 | `contou`: as mãos se abrem na frente dele<br>`verdade`: a mão com o broche sobe<br>`mentiu`: o outro punho sobe<br>`verdade_1`: entra o primeiro texto<br>`mentira`: entra o segundo texto<br>`aqui`: ele aponta para baixo | sim |

## wow-sangue-corrompido

![Tres momentos de cada cena](wow-sangue-corrompido.png)

| Cena | O que acontece | Segundos | Momentos, na ordem, e o que disparam | Som |
| --- | --- | --- | --- | --- |
| `raposa` | A raposinha pula na câmera, pousa, uma onda vermelha sai das patas e a praça inteira cai em ossos. O Donecker aparece atrás, em choque. | 6.5 | `ele`: ele olha para ela, ainda em choque<br>`meu`: ela olha para trás, para ele, e o rosto dele fica triste | sim |
| `mundo` | Globo de mesa com luzinhas e cortes rápidos de gente vivendo na cidade. | 10.6 | `milhões`: a mesa mostra o globo e a câmera chega perto<br>`vivendo`: as luzinhas acendem no globo<br>`mundo_1`: corte: gente na praça<br>`tempo`: corte: outro grupo, danças<br>`cidades`: corte: a feira<br>`amizades`: só o som: latidinho | sim |
| `templo-novo` | A porta de um templo na selva se abre; no fundo, os olhos do chefe. A maldição passa de um para outro. | 10.7 | `naquele`: entra o texto com o mês<br>`abriram`: os olhos da porta de pedra acendem<br>`fundo`: corte: dentro do templo, os olhos do chefe acendem<br>`chefe`: os olhos enormes se abrem no escuro<br>`maldição`: só o som: rosnado<br>`diferente`: as correntes aparecem presas aos pulsos dele<br>`pegava`: a luz vermelha desce pelas correntes e ele fica vermelho<br>`alguém`: o vermelho começa a passar para os vizinhos<br>`adoeceu`: os vizinhos ficam vermelhos | sim |
| `portao` | Ele sai doente do templo e o vermelho some na porta. | 6.6 | `saiu`: ele passa pela porta do templo<br>`acabou`: o vermelho some<br>`pelo`: ele olha para a câmera<br>`plano`: só o som: a raposinha estranha | sim |
| `bolsa` | Na luta, todos guardam os bichinhos nas bolsas. Ele guarda a raposinha, e a bolsa pulsa em vermelho. | 9.6 | `bichinhos`: corte: a raposinha com medo<br>`muita`: corte: três jogadores guardam os bichos nas bolsas<br>`guardou`: os bichos pulam para dentro das bolsas<br>`eu`: corte: ele abre a bolsa<br>`meu`: ela pula para dentro<br>`guardado`: a bolsa pulsa em vermelho<br>`doente`: só o som: coração e chiado | sim |
| `praca` | A feira cheia. Ele solta a raposinha para passear e a praga se espalha. | 9.8 | `gente`: corte: grupo conversando<br>`vendendo`: corte: vendedor ergue a espada<br>`espada`: o vendedor levanta a espada inteira<br>`chamei`: corte: ele abre a bolsa e ela salta<br>`amigo`: só o som: latidinho<br>`passear`: ele faz carinho e fica vermelho<br>`segundos`: corte: o vermelho pula de um para outro<br>`todo`: começam a cair<br>`começou`: a queda em ossos se espalha | sim |
| `ossos` | Os fortes aguentam, os novatos caem, levantam e caem de novo. De cima, a cidade vira um tapete de ossos. | 9.9 | `aguentavam`: só o som: coração<br>`novatos`: corte: os novatos<br>`caíam`: caem em ossos<br>`levantavam`: os ossos viram gente de novo<br>`caíam_1`: caem de novo<br>`questão`: corte: a cidade vista de cima enche de ossos<br>`horas`: só o som: ossos caindo ao longe<br>`tapete`: tudo branco | sim |
| `quarentena` | Uma mão gigante do céu põe placa e cordas, e todo mundo passa por baixo. Ele conta nos dedos e desiste. | 8.1 | `quarentena`: a mão gigante finca a placa e as cordas esticam<br>`não`: começam a passar por baixo<br>`estranha`: corte: ele conta nos dedos<br>`porque`: terceiro dedo<br>`ninguém`: ele desiste e abre os braços | sim |
| `fuga` | Gente correndo para longe da cidade. Um some em pontinhos de luz e volta só para espiar por cima do muro. | 5.9 | `teve_1`: corte: um deles para e ofega<br>`saiu`: ele vira pontinhos de luz<br>`voltou`: corte: volta atrás do muro<br>`só`: só o som: passo na ponta dos pés<br>`espiar`: só os olhos por cima do muro | sim |
| `cuidaram` | Uma curandeira corre contra a multidão e ergue alguém dos ossos. No portão, um velho manda não entrar. | 7.4 | `salvar`: corte: a curandeira ergue alguém dos ossos<br>`teve_1`: corte: o velho no portão<br>`não`: a câmera chega perto e ele grita com a voz da narração | sim |
| `espalharam` | Um sorriso no escuro: ele encosta no doente de propósito e sai de braços abertos derrubando os outros. | 5.0 | `propósito`: corte: encosta no doente e fica vermelho<br>`saiu`: corte: anda de braços abertos<br>`só`: ele ri<br>`ver`: só o som: ossos<br>`outros`: só o som: ossos<br>`caírem`: só o som: ossos | sim |
| `colo` | Sozinho na praça vazia, com a raposinha no colo, ele entende de onde veio a praga. | 6.8 | `entender`: só o som: gemidinho da raposinha<br>`aquilo`: ele vê o vermelho nos dedos<br>`era`: ela lambe a mão dele | sim |
| `desligar` | O mundo dentro de uma tela que desliga e liga de novo, limpo. Dois cientistas anotam. | 10.7 | `desligar`: a tela apaga<br>`ligar`: a tela acende com a cidade limpa<br>`novo`: corte para dentro da praça<br>`sumiu`: o vermelho some<br>`ossos`: os ossos viram gente<br>`dois`: corte: duas silhuetas anotam diante da tela<br>`cientistas`: só o som: papel<br>`esqueceram`: as duas se olham | sim |
| `mapa` | Pecinhas viram gente num mapa, seguem quatro caminhos, e o mapa vira a capa de uma revista. | 10.7 | `jogo`: as casinhas começam a pular<br>`quebrado`: as casinhas pulam no máximo<br>`gente`: as casinhas viram pessoas<br>`escolhendo`: quatro trilhas de luz<br>`fazer`: a câmera termina de subir<br>`2007`: o mapa dobra e vira a revista<br>`revistas`: a raposinha aparece atrás da mesa<br>`respeitadas`: só o som: latidinho<br>`mundo`: a raposinha fica contente | sim |
| `janelas` | Rua de hoje, vazia, à noite. Quatro janelas: quem fugiu, quem espiou, quem cuidou e uma vazia. | 9.6 | `fugiram`: primeira janela: alguém sai com a mala<br>`espiaram`: segunda: olhos na cortina<br>`cuidaram`: terceira: alguém cuida de uma senhora<br>`espalharam`: quarta: a janela vazia | sim |
| `tres-dedos` | Ele levanta três dedos, um por escolha, com a raposinha no ombro. Ela pula na câmera e emenda no começo. | 7.8 | `fugia`: um dedo<br>`curava`: dois dedos<br>`espalhava`: três dedos<br>`seja`: a mão desce<br>`escreve`: ele aponta para baixo<br>`embaixo`: a raposinha se encolhe para pular | sim |

## demons-souls-lixo

![Tres momentos de cada cena](demons-souls-lixo.png)

| Cena | O que acontece | Segundos | Momentos, na ordem, e o que disparam | Som |
| --- | --- | --- | --- | --- |
| `lixeira` | Uma caixa preta com brasa dentro cai numa lixeira, vista do fundo. A palavra LIXO bate e queima, a lixeira pega fogo e o Donecker agarra a borda e aparece. | 6.7 | `lixo`: ele surge de dentro da lixeira e o texto volta em brasa | sim |
| `duas-horas` | Televisão com um bonequinho preso na primeira porta e um relógio dando duas voltas. Depois ele mostra a caixa, e a brasa acende três fogueiras com nomes. | 10.9 | `começo`: o relógio termina a segunda volta<br>`esse`: corte: ele mostra a caixa<br>`demons`: entra o texto grande<br>`sem`: corte: a caixa se abre diante de três fogueiras apagadas<br>`dark`: primeira fogueira e nome<br>`bloodborne`: segunda<br>`elden`: terceira<br>`talvez`: os três fogos começam a sumir<br>`nem`: a câmera chega perto da caixa<br>`existissem`: tudo escuro, só a caixa acesa | sim |
| `escritorio` | Escritório cinza sem fim, todos carimbando juntos. Só o chapéu do Donecker tem cor. | 9.1 | `ganhava`: moedas caem na mesa<br>`nunca`: ele para de carimbar e olha para o lado | sim |
| `ico` | Um amigo empurra um controle pela mesa, a cor se espalha pelo escritório, e três portas batem na cara dele. | 9.5 | `jogo`: corte: a ponte dentro da tela<br>`pensou`: corte: o rosto dele, em cinza<br>`isso`: a cor começa a se espalhar<br>`fazer`: tudo colorido<br>`mas`: corte: primeira porta<br>`contratar`: a primeira porta bate<br>`vinte`: a segunda porta bate<br>`sem`: a terceira porta bate | sim |
| `portinha` | Portinha acesa no fim do corredor, pilhas de moedas indo embora, ele joga a gravata fora e entra. | 9.2 | `pequena`: a portinha começa a abrir<br>`topou`: porta aberta<br>`fromsoftware`: entra o nome<br>`com`: corte: as pilhas de moedas<br>`oitenta`: as pilhas vão embora e entra o texto<br>`menor`: sobram duas<br>`ele`: corte: ele olha para a porta<br>`foi`: joga a gravata fora<br>`nome`: corte: ele anda até a porta<br>`hidetaka`: primeiro nome em brasa<br>`miyazaki`: segundo nome em brasa | sim |
| `porao` | Caixa coberta de teias e correntes num porão. Gente aponta e desiste na porta. Um castelo de blocos desaba duas vezes. | 10.5 | `fantasia`: corte: o castelo de blocos<br>`problemas`: o castelo desaba<br>`mostrar`: desaba de novo, depois de remontado<br>`todo`: corte: três pessoas na porta, que se fecha | sim |
| `contramao` | Todos correm para fora e ele vem ao contrário, tira as teias, sopra a poeira e a brasa acende. | 9.3 | `porque`: corte: ele tira as teias<br>`se`: as correntes caem<br>`fracasso`: corte: ele sopra a caixa<br>`então`: corte: rosto iluminado por baixo<br>`eu_1`: só o som: coração<br>`meu`: o sorriso se abre<br>`jeito`: o sorriso termina de abrir | sim |
| `palco` | Cortina abre, ele mostra a caixa, a plateia boceja e vai embora, uma lixeira cai ao lado dele, e uma gaiola prende a caixa em cima do Japão. | 8.5 | `reação`: corte: a plateia<br>`péssima`: só o som: grilos<br>`depois`: corte: de volta ao palco<br>`lixo`: a lixeira cai ao lado dele<br>`decidiu`: corte: o mapa e a gaiola<br>`não`: a gaiola prende a caixa | sim |
| `boca` | Loja à noite, alguém leva a caixa da vitrine, um conta para outro, as luzinhas tomam a cidade e um jogador empurra a caixa para a câmera. | 10.2 | `trinta`: entra o texto<br>`cópias`: alguém pega a caixa<br>`semana`: o texto some<br>`só`: corte: a conversa na rua<br>`contava`: a luz passa para outra pessoa<br>`outro`: corte: a cidade vista de cima<br>`cara`: corte: os dois jogadores<br>`matou`: passa a mão no pescoço<br>`vinte`: abre os braços<br>`vezes`: o amigo também acende<br>`você`: corte: ele mostra a caixa para a câmera<br>`jogar`: a caixa chega bem perto | sim |
| `oceano` | Uma linha de fogo atravessa o mapa até os Estados Unidos, uma torre de caixas quebra a placa da meta, e a mão de terno tira a caixa da lixeira. | 12.6 | `estados`: o fogo chega ao outro lado<br>`esperava`: corte: a placa desce<br>`setenta`: a placa encaixa<br>`mil`: a torre chega perto da placa<br>`vendeu`: a placa quebra<br>`duzentas`: a câmera sobe<br>`mil_1`: a torre termina<br>`chefe`: corte: a mão de terno e a lixeira<br>`admitiu`: a mão entra na lixeira<br>`maiores`: a mão sai com a caixa<br>`naquela`: o Donecker chega e pega a caixa | sim |
| `contrato` | Uma mão de terno oferece um contrato, ele diz não com o dedo e vai embora. Na parede, a sombra da caixa vira uma fogueira com uma espada. | 8.8 | `fromsoftware`: corte: mais perto dele<br>`decepcionada`: rosto triste<br>`disse`: levanta o dedo<br>`não`: o dedo balança<br>`foi`: ele dá as costas e vai embora<br>`outra`: só o som: papel caindo<br>`nome`: corte: a sombra na parede<br>`nova`: a sombra vira fogueira e espada<br>`dark`: a sombra pega fogo e entra o texto<br>`souls`: segunda palavra | sim |
| `quase-largou` | Sentado na borda da lixeira, joga a caixa para cima, e na última vez ela cai lá dentro: emenda no gancho. | 6.6 | `você`: joga a caixa a primeira vez<br>`largou`: joga a segunda vez<br>`escreve`: aponta para baixo<br>`aqui`: a caixa escapa<br>`embaixo`: só o som | sim |

## shadow-colossus-musica-triste

![Tres momentos de cada cena](shadow-colossus-musica-triste.png)

| Cena | O que acontece | Segundos | Momentos, na ordem, e o que disparam | Som |
| --- | --- | --- | --- | --- |
| `musica` | Um gigante de pedra cai na direção da câmera com o Donecker no ombro. VENCEU bate, o confete dourado para no ar e fica cinza, e ele procura a festa em volta. | 7.6 | `até`: corte: visto de baixo, em cima do gigante<br>`defeito`: a imagem falha, como televisão com defeito | sim |
| `defeito` | Três silhuetas na frente de uma televisão: duas riem e apontam, a terceira faz que não com o dedo. A câmera entra na tela e, no vale, outro gigante se vira. | 6.8 | `shadow`: a câmera entra na televisão e entra a primeira palavra<br>`colossus`: última palavra em brasa<br>`passa`: a câmera começa a chegar perto dele<br>`história`: o texto some<br>`tentando`: o gigante de trás se vira<br>`avisar`: o ponto de luz pisca | sim |
| `travessia` | Uma ponte enorme num vale vazio, ele minúsculo a cavalo. De perto, leva alguém coberto por um véu; o vento levanta o pano, a mão aparece e ele segura. | 9.6 | `cavalo`: corte: de perto<br>`espada`: a espada brilha<br>`garota`: corte: a câmera olha para o véu<br>`acorda`: o vento levanta o véu e a mão aparece<br>`ele`: ele segura a mão dela<br>`coisa`: a câmera chega perto<br>`trazer`: olhar decidido<br>`volta`: fim do movimento da câmera | sim |
| `acordo` | Salão com dezesseis estátuas. Um feixe de luz desce sobre ele, as estátuas acendem contando de 1 a 16, ele fecha a mão dedo por dedo e ergue a espada. | 10.1 | `derrube`: corte: as estátuas acendem, uma a cada 0,15 s, com o número<br>`só`: corte: o rosto dele<br>`preço`: olhos arregalados<br>`alto`: ele olha a própria mão<br>`garoto`: os dedos fecham, um por um<br>`não`: corte: ergue a espada<br>`importa`: a ponta da espada brilha | sim |
| `escalada` | O morro se levanta e era um gigante. Ele escala pelo musgo, fica pendurado por três dedos, sobe e crava a espada no ponto de luz, que apaga. | 8.9 | `primeiro`: o morro se levanta<br>`tamanho`: o gigante termina de ficar de pé<br>`prédio`: corte: de baixo, ele minúsculo<br>`você_1`: corte: escalando pelo musgo<br>`escala`: sobe a primeira vez<br>`segura`: o gigante balança<br>`firme`: ele se agarra<br>`quase`: corte: pendurado por três dedos<br>`cai`: quase solta<br>`chega`: corte: chega ao ponto de luz e ergue a espada<br>`acerta`: o golpe: a luz explode e apaga | sim |
| `festa` | Silêncio. Ele olha para os dois lados, abre as mãos vazias, e o gigante caído vai virando morro com grama. | 7.6 | `não`: abre as mãos vazias e começa o lamento<br>`só`: a câmera se afasta<br>`gigante`: aparece o gigante caído<br>`música`: fim do afastamento | sim |
| `baleia` | Um gigante sentado deixa os passarinhos pousarem nele. No deserto, uma baleia de pedra voa em paz, a sombra dela passa por cima dele, e ele puxa o arco, treme e solta. | 9.7 | `você`: solta a flecha<br>`reparar`: ele vira o rosto<br>`muitos`: corte: o gigante sentado e os passarinhos<br>`um`: corte: a baleia no céu<br>`deserto`: a baleia chama<br>`nunca`: corte: a sombra passa por cima dele<br>`quem`: corte: de costas, ele pega o arco<br>`atrás`: a corda começa a esticar<br>`foi_1`: corte: o rosto, os dedos tremendo | sim |
| `sombra` | Ele perde a cor enquanto a fumaça escura entra. Visto de cima, a sombra dele no chão ganha dois chifres. Depois ele fecha a cara e segue. | 14.3 | `quanto`: a câmera vai para o outro lado<br>`gigantes`: só o som: fumaça<br>`escuro`: só o som: fumaça<br>`cor`: só o som: coração<br>`cabelo`: só o som: coração<br>`dois`: corte: visto de cima, com a sombra no chão<br>`chifres`: os chifres começam a crescer na sombra<br>`nascer`: os chifres terminam de crescer<br>`ele_1`: corte: o rosto dele<br>`perdendo`: só o som: coração<br>`continua`: fecha a cara e anda | sim |
| `mais-um` | Corredor de estátuas que desabam por onde ele passa. O placar mostra 15 / 16, e ele se vira para a câmera, já cinza. | 7.4 | `mas`: corte: por trás, as duas fileiras caindo<br>`sempre`: corte: de perto, o placar some<br>`falta_1`: ele começa a se virar<br>`um_1`: olha para a câmera e o placar volta | sim |
| `ponte` | Galope numa ponte que cai atrás dele. O cavalo o joga para a outra margem e cai na neblina, visto de cima. A mão dele não alcança. | 8.7 | `desaba`: a ponte cai logo atrás<br>`cavalo`: corte: de lado<br>`carregou`: só o som: pedras<br>`joga`: corte: o cavalo empina e ele voa<br>`outro`: corte: a beirada vista de cima<br>`cai`: o último pedaço cede e o cavalo cai na neblina<br>`lugar`: corte: a mão vazia fecha | sim |
| `redea` | De joelhos na beirada, ele enrola um pedaço de rédea no pulso e se levanta. | 5.0 | `disse`: começa a enrolar a rédea<br>`você`: termina de enrolar<br>`pagar`: ele se levanta | sim |
| `cadeados` | Dezesseis miniaturas de gigante numa mesa, cada uma com um cadeado no peito. Ele gira a chave, todos abrem, e uma sombra com chifres cresce na parede. | 10.9 | `cai`: o décimo sexto tomba e a luz dele apaga<br>`entende`: corte: ele chega perto<br>`monstros`: olhar de surpresa<br>`eram_1`: corte: os cadeados brilham<br>`cadeados`: só o som: brilho<br>`cada`: corte: a chave no último cadeado<br>`prendia`: a chave gira<br>`pedaço`: a chave termina de girar<br>`voz`: corte: a mesa inteira<br>`abriu`: os dezesseis abrem<br>`todos`: só o som: a sombra acorda | sim |
| `virou-gigante` | A fumaça entra nele, ele cresce até os homens ficarem pequenos e cai no mesmo quadro do gancho. A sombra escorre para o chão e sobra ele, do tamanho de sempre. | 11.5 | `entra`: a fumaça entra no peito e ele escurece<br>`você_1`: corte: visto do chão, atrás dos homens<br>`cresce`: só o som: a multidão<br>`sombra`: os olhos acendem<br>`vira_1`: corte: do alto, a mão enorme<br>`gigante`: só o som: um passo<br>`cai`: corte: o mesmo quadro do gancho<br>`caíam`: o baque, e a sombra começa a escorrer<br>`vez`: começa o lamento inteiro<br>`você_2`: a sombra termina de sumir | sim |
| `acorda` | Close na mão da garota: os dedos se mexem. Ela se senta coberta pelo véu, e no chão do salão só ficaram a espada e a rédea. | 7.1 | `cumpre`: os dedos se mexem<br>`promessa`: a luz aumenta<br>`garota`: corte: ela inteira<br>`abre`: ela começa a se sentar<br>`olhos`: sentada, olha em volta<br>`só`: corte: a câmera desce até a espada e a rédea | sim |
| `cavalo-volta` | Porta do salão contra a luz, e o cavalo entra mancando. Ele encosta o focinho na mão do Donecker. | 4.4 | `ele`: só o som: relincho ao longe<br>`volta`: corte: de lado, e começa a melodia em tom alegre<br>`mas`: ele estende a mão e sorri<br>`volta_1`: o focinho encosta na mão | sim |
| `sim-ou-nao` | Montado no cavalo, ele oferece SIM numa mão e NÃO na outra. O morro atrás se levanta, ele pula para o ombro do gigante, e emenda no gancho. | 6.3 | `sim`: SIM na mão direita<br>`não`: NÃO na mão esquerda | sim |
