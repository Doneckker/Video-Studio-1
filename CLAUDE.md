# Instruções do projeto — Além da Fogueira | Video Studio

Estúdio que transforma um roteiro em um vídeo vertical completo para o canal Além da Fogueira.
Aqui fica só o que vale em toda conversa. O resto está dividido por assunto: ver [`MAPA.md`](MAPA.md) e abrir só o que a tarefa pede.

## Economia de tokens (pedido do dono, 31/12/2026)

Gastar menos sem baixar a qualidade: nenhuma conferência é pulada por economia.

- **Uma conversa por etapa:** 1. roteiro; 2. cenas, até o dono aprovar as imagens; 3. final e arquivo do código. No fim de cada uma, escrever
  `productions/<slug>/PROGRESSO.md` (modelo em `docs/PROGRESSO-modelo.md`, até 40 linhas) e dar ao dono a frase pronta para colar na conversa nova.
  Conversa que começa com "continue o vídeo": ler esse arquivo primeiro e não refazer o que está marcado como pronto.
- **Buscar antes de abrir:** `python3 scripts/3d/busca.py palavra` acha cenas prontas, funções e lições. Não abrir inteiros `planos/README.md`,
  `guia/pecas.md`, `pecas.py`, `video3d.json` nem as cenas de outros vídeos: usar `--codigo nome` ou ler só as linhas indicadas.
- **Não reler** arquivo que já está na conversa e não mudou. Editar só o trecho que muda, sem reescrever o arquivo.
- **Consertar em lote:** juntar todos os defeitos do `revisa`, corrigir de uma vez e rodar só as cenas mexidas.
- **Imagens:** olhar as páginas de `cenas` e as folhas da prévia; abrir em tamanho grande o começo, o meio e o fim de cada cena uma vez e, depois do
  conserto, só as cenas que mudaram.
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
3. **Final:** seguir `scripts/3d/guia/entrega.md`. **No fim de cada vídeo, sempre, sem o dono pedir**, guardar o código novo como está lá.

- Título, descrição, tags e comentário fixado não entram na entrega do vídeo: o dono cuida disso em outro chat.
- Thumbs ("faz as thumbs desse roteiro"): seguir `scripts/3d/guia/thumbs.md`. Mostrar primeiro a prévia dos quatro estilos (`--previa`); só o escolhido vai para
  o tamanho final, em Shorts e TikTok, com `confere` dando `ok`. Com o vídeo já feito, reaproveitar os modelos dele.
- Pedido ou correção do dono que valha para outros vídeos entra em `scripts/3d/guia/pedidos.md` na mesma hora.

## Verificação

- `npm run lint`, `npm test` e `npm run build` precisam passar. Mexeu no motor 3D: também `npm run test:3d`. Os testes não usam internet nem créditos.
- Manter a documentação atualizada quando o projeto mudar, sem engordar este arquivo: regra de um assunto só vai para o guia dele.
