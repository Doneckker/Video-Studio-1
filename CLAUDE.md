# Instruções do projeto — Além da Fogueira | Video Studio

Estúdio que transforma um roteiro em um vídeo vertical completo para o canal Além da Fogueira.
Aqui fica só o que vale em toda conversa. O resto está dividido por assunto: ver [`MAPA.md`](MAPA.md) e abrir só o que a tarefa pede.

## Economia de tokens (pedido do dono, 31/12/2026)

Gastar menos sem baixar a qualidade: nenhuma conferência é pulada por economia.

- **O dono manda o roteiro e o áudio em uma mensagem, e o vídeo sai nessa mesma conversa.** Não pedir que ele abra outra nem parar para perguntar o que dá para
  decidir. A única parada é o sim nas imagens das cenas. O roteiro e a narração chegam prontos: não reescrever nem gerar voz.
- **Sem assistentes para fazer cenas.** Testado em 01/01/2027: três assistentes gastaram cerca de 2,6 vezes o vídeo do cavaleiro-cebola, com 293 passos e 201 imagens
  (contra 115 e 54). Cada um relê os guias e o código do anterior. A própria conversa faz tudo, do áudio ao final.
- **Cada passo relê a conversa inteira: fazer mais em cada passo.** Escrever de três a cinco cenas de uma vez, desenhar todas e olhar juntas. Meta: até 120 passos por vídeo.
- **Meta de imagens: até 60 por vídeo.** Juntar em uma folha os momentos de várias cenas; primeiro ler a lista do `revisa`, depois olhar só o que ela aponta e as páginas.
  Abrir sozinha só a imagem com defeito que a folha não deixa entender. Passou da meta: terminar as conferências e contar ao dono, na entrega, o que causou.
- **Até dois personagens ou criaturas feitos do zero por vídeo.** O roteiro pede mais? Antes de modelar, dizer ao dono quais e sugerir o que pode vir do catálogo
  ou aparecer em silhueta. Ele decide.
- **Anotar o andamento** em `productions/<slug>/PROGRESSO.md` (modelo em `docs/PROGRESSO-modelo.md`) depois das cenas e depois do final, para poder continuar se a conversa parar.
- **Conversa que começa com "continue o vídeo":** ler o `PROGRESSO.md` primeiro e não refazer o que está marcado como pronto.
- **Buscar antes de abrir:** `python3 scripts/3d/busca.py palavra` acha cenas prontas, funções e lições. Não abrir inteiros `planos/README.md`,
  `guia/pecas.md`, `pecas.py`, `video3d.json` nem as cenas de outros vídeos: usar `--codigo nome` ou ler só as linhas indicadas.
- **Não reler** arquivo que já está na conversa e não mudou. Editar só o trecho que muda, sem reescrever o arquivo.
- **Consertar em lote:** juntar todos os defeitos do `revisa`, corrigir de uma vez e rodar só as cenas mexidas.
- **Depois do conserto,** olhar só as cenas que mudaram. Começo, meio e fim de cada cena continuam sendo conferidos uma vez em tamanho que dê para ver mãos e pés.
- **Comandos longos:** mandar a saída para um arquivo e mostrar só os erros e as últimas 30 linhas.
- **Assistentes (subagentes):** só para checar fatos ou quando o dono pedir.

## Formato: 3D ou 2D

- **Vídeos de história** (o Donecker vivendo ou contando algo do universo de um jogo): **3D low poly**, em `scripts/3d/`. Começar por `scripts/3d/README.md`.
- **2D** (Remotion): notícias, curiosidades e quando o dono pedir. Ler `docs/2D.md`. Na dúvida sobre qual usar, perguntar.
- Nunca passar de 3 minutos: cerca de 3 palavras por segundo (405 palavras deram 2min15).

## Regras de identidade (obrigatórias)

- Fantasia sombria medieval, luz quente de fogueira, tons escuros com vermelho, laranja e dourado. Nunca estética futurista como enfeite. Detalhes em
  `STYLE_GUIDE.md`: ler ao criar visual novo.
- **Medieval é o padrão, não obrigação.** Quando a fala trata do mundo real, mostrar a coisa moderna como ela é: caixa de plástico com capa e disco, celular,
  tela, gente de roupa atual. Livro, pergaminho ou camponês no lugar só confunde.
- **Personagem de jogo é o mais próximo possível do original**, em vídeo e thumb, com os objetos marcantes dele. Ver imagens antes de modelar; modelar por
  código, sem arquivo do jogo. Vale mais que "desenho nosso" escrito em roteiro.
- **O visual do Donecker não muda sem o dono pedir.** No 3D, sempre o modelo de `scripts/3d/don.py`; no 2D, só as poses oficiais.
- **Fatos:** não inventar; não apresentar rumor como fato; em controvérsia, mostrar os lados. Apurar com fontes atuais e registrar no roteiro. Conferir
  `checagem.md` antes de publicar.
- **Imagens externas:** material oficial e licenças livres, com fonte, autor, licença e URL. Não presumir que imagem de busca é livre. Imagem que não documenta
  o fato recebe o selo "Imagem ilustrativa".
- Não reutilizar o robô, componentes ou estruturas do Video Studio anterior.

## O que precisa do sim do dono

- **Imagens das cenas** antes de renderizar o `final`. Ele responde pelo número da cena.
- **Enviar ao GitHub:** abrir ou juntar pull request.
- **ElevenLabs:** não gerar nada nela, nem para teste, até ele liberar (pedido de 31/12/2026). Precisou de voz? Perguntar antes. A chave fica só em
  `ELEVENLABS_API_KEY`: nunca no código, em commits ou no chat.

## Fluxo

1. **Roteiro:** ler `docs/ROTEIRO.md`. Ele vale para 2D e 3D e traz o começo de 3 a 30 segundos, a variedade entre vídeos e o plano de conteúdo inautêntico.
   Todo roteiro passa por `npm run studio -- variedade <slug>` antes da entrega.
2. **Cenas:** seguir `scripts/3d/README.md`. Reaproveitar antes de criar; no máximo 20% de cenas prontas, nunca no gancho.
3. **Correções e final:** seguir `scripts/3d/guia/entrega.md`. **No fim de cada vídeo, sempre, sem o dono pedir**, guardar o código novo como está lá.

- Título, descrição, tags e comentário fixado não entram na entrega do vídeo: o dono cuida disso em outro chat.
- Thumbs ("faz as thumbs desse roteiro"): seguir `scripts/3d/guia/thumbs.md`. Mostrar primeiro a prévia dos quatro estilos (`--previa`); só o escolhido vai para
  o tamanho final, em Shorts e TikTok, com `confere` dando `ok`. Com o vídeo já feito, reaproveitar os modelos dele.
- Pedido ou correção do dono que valha para outros vídeos entra em `scripts/3d/guia/pedidos.md` na mesma hora.

## Verificação

- `npm run lint`, `npm test` e `npm run build` precisam passar. Mexeu no motor 3D: também `npm run test:3d`. Os testes não usam internet nem créditos.
- Manter a documentação atualizada quando o projeto mudar, sem engordar este arquivo: regra de um assunto só vai para o guia dele.
