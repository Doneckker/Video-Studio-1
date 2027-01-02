# Consumo de tokens por vídeo

Pedido do dono (02/01/2027): gastar menos tokens sem perder qualidade, e provar com dados. **O resultado ainda não foi medido:** falta a próxima produção real.

## Como medir

    python3 scripts/consumo.py <slug>             # no computador em que o vídeo foi feito, depois do final
    python3 scripts/consumo.py <slug> --guarda    # também põe o resultado em base.json

O Claude Code grava o uso de cada passo em `.claude/projects`. O script lê só números e nomes de arquivo e de ferramenta. O custo em dinheiro não está nesses registros.
"Peso" é uma conta nossa, para somar tudo num número só: entrada 1, saída 5, cache escrito 2, cache lido 0,1. A chamada que faz cada resumo automático não aparece nos registros.

## Auditoria do fluxo anterior (oito conversas, 27/12/2026 a 01/01/2027)

Peso: 42% cache escrito, 38% contexto relido, 20% texto gerado. Cada passo relê em média 250 mil tokens.

| Desperdício | Tamanho medido | O que foi feito |
|---|---|---|
| Passos que cabiam em outro | Abrir a imagem um passo depois de desenhar: 1,5% a 5,9% do vídeo. No Bloodborne, 15 dos 52 passos eram comandos avulsos seguidos. Guardar o vídeo levou 7 passos no Sif | regra no `CLAUDE.md`; `estudio.py fecha` |
| Reconstruir o que já se sabia | Depois de um resumo automático, 3,4% a 8,5% do vídeo foi reler arquivos já lidos (o próprio arquivo de cenas, `pecas.py`, `README.md`, `roteiro.md`). Guias de pasta antiga: 17 mil tokens por leitura, contra 1,5 mil dos atuais | `andamento.py`, registro automático no `PROGRESSO.md`, "Compact Instructions" |
| Contexto fixo e cache perdido | 90 mil tokens já no primeiro passo (14% do peso), cerca de metade de conectores. Pausa de mais de 1 hora regravou até 272 mil tokens, até 10% de um vídeo | aviso de `/compact` antes de pausa longa; conectores dependem do dono |

O que **não** era desperdício: a mesma imagem quase nunca foi reaberta (0 a 4 por vídeo), nem a mesma parte de um arquivo sem mudança (0 a 6). Resumir mais vezes quase não ajuda:
simulado sobre os registros, compactar nas imagens e no final daria de 0% a 4,6%. Por isso a regra pede `/compact` só antes de pausa longa.

## Antes e depois

Até o final entregue. As duas referências são do fluxo de 01/01/2027, com 16 cenas e uma conversa só. Os outros vídeos medidos estão em `base.json`.

| Métrica | Antes: Sif | Antes: Bloodborne | Depois: Dark Souls 3, Cebolão |
|---|---:|---:|---:|
| Cenas (novas) | 16 (16) | 16 (15) | 14 (14) |
| Tokens de entrada | 264 | 126 | 128 |
| Tokens de saída | 330.562 | 182.727 | 280.202 |
| Cache escrito | 1.334.593 | 631.390 | 844.953 |
| Cache de leitura | 24.549.425 | 12.633.426 | 10.501.484 |
| Etapas | 114 | 52 | 47 |
| Imagens analisadas | 106 | 18 | 46 |
| Chamadas de ferramentas | 331 | 75 | 144 |
| Peso | 6.777.202 | 3.439.884 | 4.141.192 |
| Qualidade visual | aprovado pelo dono | entregue sem parada para aprovar imagens | aprovado pelo dono, com um pedido de correção (a arma do gigante) |

**Primeira medida depois da mudança (02/01/2027):** peso 19% abaixo da média das duas referências, com todas as cenas novas e um pedido de correção. Fica dentro da diferença normal entre vídeos: ainda não prova economia.

**Cuidado ao concluir:** as duas referências diferem quase duas vezes entre si. No Bloodborne, três peças foram modeladas antes, num teste na mesma conversa, e não houve parada para aprovação.
Um vídeo só não prova economia menor que uns 30%; são precisos pelo menos três.

## Protocolo do próximo vídeo

1. Fazer o vídeo no fluxo normal, com todas as conferências. Nada de pular etapa para o número ficar bonito.
2. Depois do final, rodar `consumo.py <slug>`, com `--desde` se a conversa tratou de outra coisa antes.
3. Anotar aqui: cenas novas, criaturas novas, pontos do último `revisa`, cenas que o dono mandou refazer e defeitos achados depois da entrega. Se algum desses piorar, a economia não vale.
4. Com três vídeos medidos, comparar as médias e decidir o que fica.
