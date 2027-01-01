# Progresso: dark-souls-cebola

- Pasta e branch: `productions/dark-souls-cebola` · `claude/compassionate-euler-sua24j` (contém tudo da `claude/dark-souls-cebola`, que tem pull request aberto e ainda não juntado)
- Etapa: 2 cenas · terminada em 31/12/2026, **com as imagens das 16 cenas aprovadas pelo dono**
- Salvo no GitHub: sim, na branch acima

## Pronto (não refazer)

- Roteiro, `checagem.md` e narração do dono (`public/productions/dark-souls-cebola/voice/narracao.mp3`), com os tempos em `video3d.json`: 2min34.
- As 16 cenas, com títulos, sons, trilha, `MOMENTO` e `DESC`. `revisa` rodado e os defeitos vistos, corrigidos.

## Falta

1. Etapa 3: `final` e `confere`, seguindo `scripts/3d/guia/entrega.md`. Antes, `align.py` se o `narracao.wav` não existir (ele não vai para o GitHub).
2. Guardar o código: `estudio.py planos dark-souls-cebola` e o resto de "No fim de cada vídeo".

## Decisões e pedidos do dono neste vídeo

- Aprovou as 16 cenas. Só apontou um corte na voz no fim da 8: "pedir" saía partido. Corrigido no `align.py` (`AMARRA`).
- Mandou a voz pronta. Não gerar nada na ElevenLabs.
- Liberou no ambiente três sites de Dark Souls, para ver as imagens do original.

## Cenas

- Novas: todas menos a `fogueira` (8), que é uma variação da pronta, com função própria.
- Laço: na `premio` (16) ele larga a pedra, corre pela praia, pela rampa e pelo pátio, e para na pose do gancho. O último quadro é igual ao primeiro.
- Arquivo: `scripts/3d/cenas/dark_souls_cebola.py`. Personagens: `scripts/3d/catarina.py`. Cavaleiros de prata: `prata`, sobre `cavaleiro` de `povo.py`.
- Que servem para outros vídeos: `no_banco` e `no_piso` (sentar sem furar o chão), `pe`, `comedor`, `praia_c`, `salao_anor`, `patio_sen`, `rampa_sen`, `memoria`.

## Cuidado

- Mexeu em fala? Mudar no roteiro e na narração, e rodar o `align.py`.
- Não tirar "o jogo não explica" nem "muita gente acha": é teoria.
- O `revisa` acusa "longe" e "atravessa" no cavaleiro: é a mão dele na barriga redonda e o ombro largo. Já olhado em tamanho grande.
