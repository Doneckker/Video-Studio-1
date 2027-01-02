# Teste do Asset Forge (01/01/2027)

Experimento isolado para saber se um gerador local de modelos 3D (Asset Forge, com ComfyUI, FLUX.2 Klein 4B e TRELLIS.2) economiza tokens na produção dos vídeos.
**Conclusão: funciona numa RTX 3070 de 8 GB, mas não economizou tokens. Nada foi integrado ao Video Studio.**

Peças testadas, todas do roteiro `bloodborne-invisivel`: a criatura da torre, a vitrola e a igreja.

## Os três modelos

| | Criatura | Vitrola | Igreja |
|---|---|---|---|
| Tempo do modelo 3D | 2min25 (modo rápido) | 5min10 | 6min06 |
| Pico de VRAM (de 8.192 MiB) | 7.746 | 7.385 | 7.393 |
| Triângulos | 4.000 | 1.200 | 2.500 |
| Qualidade visual | boa | ruim: corneta amassada e solta, sem manivela | média: perdeu os blocos de pedra e ganhou um anexo |
| No estilo do Video Studio? | quase | não | em parte |

- As imagens de conceito levaram cerca de 12 segundos cada e ficaram bem no estilo. A perda acontece na passagem para 3D.
- Os GLB são malhas fechadas e de pé. O motor não usa textura: um conversor separado passou tudo para cor por triângulo.
- A criatura sai como peça única, sem esqueleto: não abraça a torre, não vira a cabeça e não some braço por braço.

## Tokens: Asset Forge contra código, nas mesmas três peças

| Medido na conversa | Asset Forge | Código |
|---|---|---|
| Tokens de saída para as 3 peças | cerca de 8.400 | cerca de 9.100 |
| Passos | 7 | 4 |
| Contexto relido | 2,1 milhões | 1,25 milhão |
| Instalação (uma vez só) | 44.300 de saída, mais 17.000 da pesquisa | nenhuma |

Os passos foram separados por critério nosso; testes extras e textos dos pedidos de imagem ficaram fora da coluna do Asset Forge.
Estimativa: em 13 sessões anteriores, o código de modelagem foi cerca de 5,5% da saída. Esse é mais ou menos o teto da economia possível.

## A criatura refeita pelas imagens do jogo

| | Asset Forge | Em código |
|---|---|---|
| Cabeça em grade | boa, mas muito regular | buracos tortos, mais perto do jogo |
| Olhos | manchas claras, quase sem pupila e apagadas | amarelos, acesos e com pupila |
| Tentáculos | colados no corpo | soltos, abrindo para os lados |
| Abraça a torre | não | sim |
| Triângulos | 6.996 | 7.192 |
| Tempo na placa | 2min47, mais 1 minuto para 6 conceitos | nenhum |

A versão em código foi a usada no vídeo e evoluiu para `criatura`, em `scripts/3d/invisivel.py`.

## O que vale aproveitar

Estátua ou criatura que não se mexe. Ideia não testada: usar só as imagens de conceito como referência para modelar em código.

## O que há aqui

- `resultados/`: conceitos (feitos por IA), modelos GLB, prévias, as peças em código e as cenas comparadas. Nenhuma imagem do jogo.
- `medicoes/`: scripts, tempos, VRAM e contagem de tokens. Nos textos, o nome de usuário do PC virou `USUARIO` e o identificador da conversa virou `ID-DA-CONVERSA`; por isso os scripts não rodam sem acertar os caminhos.
- `configuracao/`: perfis, grafos, estilo e pedidos escritos para este teste. O programa e os modelos não estão aqui; para repetir, é preciso baixar tudo de novo.
