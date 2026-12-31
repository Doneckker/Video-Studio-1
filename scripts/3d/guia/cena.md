# Escrever uma cena

Ler "O básico" e "Mãos". O resto, só quando a cena usar: `busca.py --secao Cavalo`.

## O básico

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

## Mãos

Parado, o Donecker mexe os dedos sozinho, e a mão abre nos gestos da fala. Para um gesto certo:

    q=posed(pose,None,t=t,hand=(('R',(-1.5,6.4,2.2)),),maos={'R':'um'},pulso={'R':((-.1,1,.1),(0,0,1))})

- `hand`: onde o pulso fica, no espaço do peito (x para a esquerda dele, y para cima, z para a frente). Um lado ou os dois.
- `maos`: pose dos dedos, uma de `MAOS` (`punho`, `aberta`, `reta`, `solta`, `apontar`, `segurar`, `pinca`, `garra`, `um`,
  `dois`, `tres`, `bater`) ou `(pose, pose, mistura)`. Vale para as duas mãos ou por lado.
- `pulso`: para onde apontam os dedos e para onde olha a palma. Sem isso, a mão segue o antebraço.
- `palma(W,'R',p,f,th)` devolve o ponto onde o objeto encosta na mão. `peito(ponto,lugar,giro)`, no arquivo do Bloodborne,
  leva um ponto do cenário para o espaço do peito, para a mão alcançar um objeto parado.

## Figurantes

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

## Bichinhos

    b,I_=bicho('raposa',b_senta(t),'curioso',(2,0,3),-30,t,1.)      # também 'cachorro' e 'gato'

- Poses: `b_pe`, `b_corre(fase)`, `b_salto(k)`, `b_senta`, `b_dorme`, `b_colo`; `pmb(a,b,k)` mistura duas. Uma pose é um dict de juntas: dá para
  mudar só a cabeça com `p['cab']=(cima/baixo, lado, inclina)`.
- `eb('alegre',lin=.8)` ajusta uma cara pronta. `I_` traz `dorso`, `cab` e `topo`, para pôr luz ou encostar a mão.
- A raposinha é criação do canal e usa o cachecol do Donecker: manter igual se ela voltar.

## Cavalo e gigantes

    c,Ic=cavalo(c_galope(fase),(0,0,z),0,t,vento=1.1)          # c_pe(t), c_passo(fase,am,manca), c_lanca(k): empina e joga para a frente
    q=posed(montado(t,.8),None,t=t);L+=[c,na_sela(q[:3],Ic)]    # o Donecker na sela; redeas(Ic,(maoL,maoR),t) liga as mãos à boca do cavalo
    g,I_=colosso(g_pe(t),(0,0,-33),0,1.,luz,t,morro=k)          # g_anda, g_senta, g_curva, g_cai(k). morro 0..1: vira morro com grama
    s,f,W=don_sombra(pose,'triste',t,4.,(0,0,-24))              # ele gigante, de sombra; f leva um ponto do corpo para o mundo

- `I_['luz']` é o ponto azul e `I_['g']('tronco',ponto)` acha um lugar no corpo dele, para subir ou se pendurar. `no_gigante(malha,I_,...)` põe alguém lá.
- `garota(t,senta,vento,braco)` só aparece coberta. `braco=(punho,dedos,palma)` mostra o antebraço e a mão; no close, a palma virada para longe da câmera mostra os quatro dedos.
- `fumaca([pontos],t,n,tamanho)` anda por um caminho. Perto da câmera, tamanho até .17: acima disso parecem caixas.
- `poeirao(...,grao=.5)` diminui as pedras sem diminuir a nuvem. Usar sempre que a câmera estiver a menos de 20 do baque.

## Duelo e homem do pote

    q,I_=homem(idle(t),(0,0,0),0,t,espadas=dict(R=((-.35,-1,.3),0),L=((.35,-1,.3),180)))   # direção de cada lâmina e giro
    b,Ib=malenia(idle(t),(0,0,-4),0,t,1.6,espada=(-.35,-1,.35),vento=1.2)                   # Malenia (povo.py): a lâmina fica na mão direita
    L+=[talho(centro,olha_para(olho,centro,30),5,-20,200,u-h+.08,.34),petalas(t,120,(0,8,-2),(26,18,26))]
    D_=letras('DE NOVO',2.5,1.1,'#c2242c',cacos=4);L.append(racham(D_,u-pisada,(0,3,5)))     # texto em pé que racha embaixo do pé

- `homem(...,pote_=0)` é ele sem o pote: só de costas. `tomba=nivel(pose,giro)` deixa o pote reto mesmo com o corpo inclinado; essa é a graça dele.
- Ele nunca tem pressa: `idle(t*.8)`, passos curtos e nada de reação a susto.
- `no_ar(pose,centro,giro)` gira o corpo em volta da barriga e `de_brucos(t)` é o estatelado no chão. Derrota sem violência: voar para fora do quadro.
- `abre_visao(q,olho,rosto,r)` tira as pétalas que passariam na frente do rosto.
- `rota([(tempo,ponto),...],u)` leva alguém por uma lista de pontos, com partida e chegada suaves.

## Colar, sombra e quadro de detetive

    q=posed(pose,None,t=t,hand=(('R',(-1.3,6.6,2.2)),),maos={'R':'pinca'});dm,p=segura(q,1.6,10*math.sin(t*2),0)   # boneco com o colar; p é o centro do pingente
    X=[luz_colar(p,1.,t)]                                                    # a luz é sempre esta: o brilho não muda de uma cena para outra
    s_,g_=vulto(t,(0,1.2),-6.7,1.9,pose)                                      # sombra genérica na parede do plano z
    cal=calendario((0,12,-4.6),x,[3,4,5,6]);cf=cofre((0,3,-2),ab=60,roda=200,dentro=malha)   # x=2.4: a terceira folha no meio da virada

- `segura(q,comprimento,x,z)` pendura o colar na mão, com o balanço em graus; `colar_pescoco(W)` põe no pescoço; `colar(mao,p,queb=True)` é o quebrado.
- `raios(im,cam,p,k,t)` são os raios que saem dele, por cima do quadro. Acima de `k=1.5` lavam o rosto.
- `vulto` recebe `hand`, `maos` e `pulso` como `morador()`. É o jeito de mostrar uma pessoa real: sem rosto, sem nome no desenho e sem traço que a identifique.
- `quadro_pistas()` + `fios_pistas()` são o quadro sem fim. Quanto mais longe a câmera, maior a obsessão. `enrolado(W,t)` prende o fio no boneco.
- `golem(t,x)` se parte em `x=0`; `portal(o,t,k)` abre de 0 a 1; `portao(cor)` tem um encaixe redondo que parece feito para o colar.

## Japão, tosse e fio de luz

    L=[vila(luzes),serra(),neva(t)];lz=luzes_vila((0,0,0),luzes,t)       # luzes: 1. para todas, ou uma lista com o brilho de cada janela
    q,I_=escultor(t,u-hora,(0,0,0),yaw)                                       # u-hora: segundos desde a tosse; -9 = sem tosse
    q,I_=tossidor('vendedor',pose,face,(x,0,z),yaw,t,u-hora)                  # em pé; sentado('velhinha',seiza(t),...) = no chão
    q,W=don_m(pose,face,(0,0,0),0,t);L.append(fio([peito(W),meio,janela],t))  # Donecker com o braço de madeira, e o fio que sai dele

- **A tosse é um relógio só.** `cof(x)` dá a força dela no tempo, e corpo, boca, mão, fumacinha e som usam o mesmo `x`. Mudou a hora, muda tudo junto.
- `mao_=None` tira a mão da boca, para ela segurar outra coisa. `fum` é o tamanho da fumacinha: perto da câmera, .4.
- `maos` e `pulso` desses personagens são sempre por lado (`{'R':'segurar'}`), nunca um nome só.
- `don_m` fica em `cenas/sekiro_tosse.py`: o braço de madeira é só do vídeo de Sekiro, e não muda o modelo do Donecker.

## Cair em ossinhos e levantar

    L.append(cai(malha,u-hora,(x,0,z),t,rumo,i))       # tomba e vira um montinho de ossos de brinquedo
    L.append(ergue(malha,u-hora,(x,0,z),i))            # o contrário

- Serve para qualquer jogo em que o personagem cai e volta, sem mostrar ferimento. Para multidão ao longe, `ossinhos` e `leve=True`.
- `doente(malha,k,t,de=ponto,raio=r)` tinge a partir de um ponto. Acima de `k=.6` some a expressão do rosto.

## Olhos acesos

Pedido do dono do canal: olho que brilha tem o mesmo tamanho e formato do olho normal do personagem. **Nunca usar caixinha ou
quadrado de luz.**

    q=posed(pose,'serio',t=t);X.append(olhos_acesos(q[3],'serio',k=1.5))      # Donecker em silhueta ou no escuro

- `olhos_acesos(W,expressão,cor,k)` desenha o olho inteiro, com pálpebra, íris e pupila, na expressão pedida. `k` é o brilho.
- Morador: `morador(...,fera=1)` já acende a íris no olho dele. Em silhueta, `olhos_acesos(I_['W'],...)` com os pontos por `I_['g']`.
- O rei (`rei`, `velho`) já acende o olho inteiro. Os encapuzados antigos (`gente`) têm olho quadrado: para brilhar, usar `morador`.
- Conferir se nada corta os olhos no quadro, como a barra de uma janela.

## NPCs importantes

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
