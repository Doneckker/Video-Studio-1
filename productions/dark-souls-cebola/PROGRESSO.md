# Progresso: dark-souls-cebola

- Pasta e branch: `productions/dark-souls-cebola` · `claude/dark-souls-cebola` (sai da main `bef2a7e`)
- Etapa: 1 roteiro · terminada em 31/12/2026
- Salvo no GitHub: sim, na branch acima, com pull request aberto para a main (ainda não juntado)

## Pronto (não refazer)

- `roteiro.md`: 16 cenas, cerca de 2min30. `variedade` deu ✔ (diálogo → virada, perfil).
- `narracao-elevenlabs.txt`: mesmo texto do roteiro, só as falas, com tags em inglês.
- `checagem.md`: fatos, fontes e o que é teoria.

## Falta

1. Opinião do dono sobre o roteiro, se ele quiser mudar algo. Não travar esperando.
2. Etapa 2: ler `scripts/3d/README.md` e `scripts/3d/guia/pedidos.md`, montar as cenas e mostrar as imagens ao dono.
3. Voz: não gerar nada na ElevenLabs sem ele liberar.

## Decisões e pedidos do dono neste vídeo

- Pediu só a etapa 1, com tema escolhido pelo Claude. Ainda não comentou o roteiro.

## Cenas

- Novas: portao-dois, quatro-vezes, tres-portas, cebola, espera, pedras, plano, pegadas, buraco, final-um, final-dois, final-tres, praia, o-pedido, premio.
- Prontas: fogueira (variada: o cavaleiro sentado do outro lado, entregando os presentes).
- Laço: na `premio` ele larga a pedra, corre e entra no plano do gancho; o último quadro é igual ao primeiro.
- Arquivo: `scripts/3d/cenas/dark_souls_cebola.py` (ainda não existe). Para começar: `armadura()` e `_redonda()`, em `truques.py`.

## Cuidado

- Siegmeyer e Sieglinde parecidos com o original: ver imagens antes de modelar e pôr os dois na lista `pronto` do `confere_bracos.py`.
- Ele aparece sentado várias vezes: resolver antes as pernas dentro do chão (`sitp`, em `pedidos.md`).
- Se mudar uma fala, mudar no roteiro e na narração.
- Não tirar "o jogo não explica" nem "muita gente acha": é teoria.
