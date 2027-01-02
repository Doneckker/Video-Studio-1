# Aprovação, final e arquivo do código

Ler na etapa 3. Os comandos estão no [README](../README.md).

## Passo a passo completo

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
   Imagem não mostra movimento nem som: isso já foi conferido na prévia, na revisão única. Depois do sim, anotar com `andamento.py <slug> --aprovadas todas` e rodar o `final` uma vez, sozinho, sem build,
   download ou outro render junto. Se mesmo assim a prévia obrigar a mudar o visual de uma cena aprovada, mostrar a imagem nova antes do `final`.
8. Na entrega, dizer quais cenas são novas e quais são reaproveitadas, e citar os fatos que o roteiro simplifica. Defeito que nós vimos se conserta
   antes de entregar, em vez de virar pergunta para ele.
9. Entregar só o `final` em 1080x1920, sem cópia menor para o celular (pedido do dono: ele trabalha pelo PC). Depois, seguir "No fim de cada vídeo", logo abaixo.

Tempos do vídeo de Sekiro (2min22) num PC de 8 núcleos e 16 processos ao mesmo tempo, medidos em 27/12/2026: a prévia levou 1min14 e o final, 6min36, com uns 6 GB de
memória. Numa máquina de 4 núcleos, o vídeo do Patches (também 2min22) levou 1min10 na prévia e 7min30 no final. O que está
guardado não pesa: abrir as cenas de todos os vídeos soma uns 2 segundos no render inteiro.
Com o motor na placa (RTX 3070 e o mesmo PC de 8 núcleos), o vídeo do Gundyr (2min25) levou 49 s na prévia e 4min09 no final, em 30/12/2026.
O do Journey (2min23) levou 40 s na prévia e 4min28 no final, em 31/12/2026.
O do Shadow of the Colossus (2min16) levou 5min53 no final, em 01/01/2027.
Se o `npm run test:3d` der erro dizendo que `don` ou `povo` veio de outra pasta, rodar cada arquivo de `tests/` separado: os testes das capas carregam o código de `Video-Studio-roupa`, e os dois não cabem no mesmo processo.
Sem áudio, pule o `align.py`: o vídeo sai com tempos estimados e a boca parada.
O `align.py` funciona sem internet nem créditos. Ele grava `productions/<slug>/video3d.json`, separado do `video.json`
que o Studio 2D lê.

## No fim de cada vídeo

Pedido do dono do canal: todo vídeo entregue deixa o código guardado para o próximo sair mais rápido. **Fazer sempre, sem
esperar ele pedir.** Guarda-se o código das cenas e das peças, não imagens delas.

1. **Guardar o que é novo.** Preencher `MOMENTO` no arquivo do vídeo (o que cada palavra dispara) e rodar
   `estudio.py fecha <slug>`: ele faz o `planos`, mostra o `MOMENTO` que falta com a linha do código, roda lint, testes, build e variedade juntos e aponta peça nova sem
   registro e dado pessoal. Corrigir tudo e rodar de novo. Peça que serve para outros vídeos vai para `pecas.py`, com foto em `catalogo.py`.
2. **Procurar repetidos.** Para cada função nova, ver com `busca.py` e em `catalogo.png` se já existe uma que faz o mesmo.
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
5. **Anotar.** O que aprendemos e os pedidos novos entram em `pedidos.md` e `aprendido.md`; pedido já atendido sai da lista.
6. **Salvar no GitHub.** Commit, push e pull request só com o que é do vídeo 3D. Contar ao dono, em linguagem simples, o que foi
   guardado e o que foi trocado, com o ganho medido, e perguntar se pode juntar. Só juntar depois do sim dele: conversa nova
   começa do projeto principal e não enxerga o que ficou parado em um branch.
