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

Depois de cada vídeo aprovado, `python3 scripts/3d/estudio.py planos <slug>` coloca as cenas novas aqui.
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
