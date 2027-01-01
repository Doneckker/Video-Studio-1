# Progresso: dark-souls-cebola

- Pasta e branch: `productions/dark-souls-cebola` · `claude/compassionate-euler-sua24j` (contém tudo da `claude/dark-souls-cebola`)
- Etapa: 3 final · terminada em 31/12/2026
- Salvo no GitHub: sim, na branch acima. Falta o sim do dono para juntar na main

## Pronto (não refazer)

- Roteiro, `checagem.md`, narração do dono e as 16 cenas, aprovadas por ele.
- Vídeo final entregue: `out/dark-souls-cebola/dark-souls-cebola.mp4`, 1080x1920, 2min34, -14,6 LUFS, `confere` com "tudo certo". A pasta `out` não vai para o GitHub.
- Código guardado: `planos/`, `catalogo.png`, `catarina.py`, e as poses de sentar em `pecas.py`.

## Falta

1. Juntar na main, com o sim do dono. O pull request 31, da `claude/dark-souls-cebola`, só tem o roteiro.
2. Thumbs, se ele pedir ("faz as thumbs desse roteiro"): `scripts/3d/guia/thumbs.md`.

## Decisões e pedidos do dono neste vídeo

- Aprovou as 16 cenas. Só apontou um corte na voz no fim da 8: "pedir" saía partido. Corrigido no `align.py` (`AMARRA`), que agora avisa.
- Mandou a voz pronta. Não gerar nada na ElevenLabs.
- Pediu para fazer as etapas 2 e 3 na mesma conversa, só neste vídeo.
- Liberou no ambiente três sites de Dark Souls, para ver as imagens do original.

## Cenas

- Novas: todas menos a `fogueira` (8), que é uma variação da pronta, com função própria.
- Laço: na `premio` (16) ele larga a pedra, corre pela praia, pela rampa e pelo pátio, e para na pose do gancho. O último quadro é igual ao primeiro.
- Arquivo: `scripts/3d/cenas/dark_souls_cebola.py`. Que servem para outros vídeos: `comedor`, `prata`, `praia_c`, `salao_anor`, `patio_sen`, `rampa_sen`, `memoria`.

## Cuidado

- Mexeu em fala? Mudar no roteiro e na narração, e rodar o `align.py`.
- Não tirar "o jogo não explica" nem "muita gente acha": é teoria.
