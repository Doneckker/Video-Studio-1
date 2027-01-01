# Progresso: dark-souls-sif

- Pasta e branch: `C:\Users\DOUGLAS XEON\Documents\Alem Da Fogueira\Video-Studio-sif` · `claude/dark-souls-sif`, criada da main `eaedfb9`
- Etapa: 4, concluída. O dono aprovou as imagens em 01/01/2027; `final` e `confere` sem erro, vídeo entregue (`out/dark-souls-sif/dark-souls-sif.mp4`).
- Código arquivado: `planos`, `catalogo.png`, `guia/pecas.md` e `guia/aprendido.md`. Lint, testes, build e testes do 3D passaram.
- O dono autorizou salvar no GitHub em 01/01/2027: commit, pull request e junção na main.
- O que o `revisa` ainda aponta e já foi olhado: cortes de câmera (`juntos` 4,59s) e o disco de luz que vira lua (`decisao` 8,9 a 9,4s).
- Salvo no GitHub: sim, com o sim do dono em 01/01/2027.

## Pronto (não refazer)

- `roteiro.md` (palavra por palavra, do dono), `plan.json`, narração, `video3d.json` (2min22 com os respiros), `checagem.md`.
- `scripts/3d/sif.py`: Sif, filhote (o mesmo modelo), Artorias, espada, escudo, túmulo, clareira e lua.
- `scripts/3d/cenas/dark_souls_sif.py`: as 16 cenas, `EMO`, `titulos`, `EV`, `curvas`, `DESC`, `MOMENTO`. Todas novas.
- Mudou também: `align.py` (respiros e deixa do gancho), `sons.py` (`uivo`, `ganido`), `confere_bracos.py` (Artorias).

## Como o laço funciona

- `gancho(u,t)` tem relógio próprio. A última cena termina em `gancho(0)`: a luz azul do escudo cresce, vira a lua, ele chega de costas, o lobo levanta a espada e o último quadro é o primeiro.

## Cuidado

- Espada do lobo: na volta (`u` de -1,5 a -0,55) ele ergue o pescoço para a lâmina passar por cima do Donecker.
- `caido()` só encosta no chão com `OC[1]`. `GUARD` deste arquivo é mais alta que a de `pecas.py`.
- Donecker de costas sem a espada nas costas: a `stance` comum fura a capa perto da gola. Usar `spine=(14,0,0)` e compensar na cabeça.
- Cores do `luz=` de `tela()` vão de 0 a 1.
- Rodar no WSL: `wsl -d Ubuntu-26.04 -u root -- bash -l <arquivo.sh>`, com `export PATH=/opt/video-studio-py/bin:/opt/node24/bin:$PATH`. Aspas se perdem no PowerShell: usar arquivo `.sh`.
- Se aparecer "desenhando no processador", a placa falhou: resolver antes de seguir.
