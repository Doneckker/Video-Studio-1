# Donecker 3D (low poly)

Modelo oficial do Donecker em 3D, feito a partir das poses em `public/assets/presenter`.
O modelo é código: não depende de Blender nem de arquivo externo. Veja `modelo.png`.

| Arquivo | Função |
| --- | --- |
| `don.py` | O boneco: corpo, juntas, capa, espada (nas costas ou nas duas mãos) e 15 expressões (`EX`) |
| `r.c`, `eng.py` | Renderizador próprio. O `r.c` é compilado sozinho no primeiro uso |
| `film.py` | Cenas, câmeras, legendas, fala e emoção por frase (`EMO`) |
| `align.py` | Alinha o áudio da narração ao roteiro e mede a abertura da boca |
| `mix.py` | Junta vídeo, narração, trilha e efeitos |
| `modelo.py` | Gera a folha do modelo (`modelo.png`) |

Requer Python 3 com `numpy`, `scipy`, `opencv-python` e `pillow`, além de `gcc` (com OpenMP) e `ffmpeg`.

## Fazer um vídeo

No `roteiro.md`, cada cena escolhe a sua com `cena3d: nome`. O Studio 2D ignora esse campo.

    npm run studio -- plan <slug>
    python3 scripts/3d/align.py <slug> narracao.mp3
    python3 scripts/3d/film.py <slug> render 1080x1920 1.5 video.mp4 1/1
    python3 scripts/3d/mix.py <slug> video.mp4 final.mp4

O `align.py` grava `productions/<slug>/video.json` no formato do 3D, no lugar do que o `build` do Studio 2D gera.
Não rode os dois na mesma produção. Sem áudio, pule o `align.py`: o vídeo sai com tempos estimados e a boca parada.

Testar quadros soltos (cena:fração): `film.py <slug> stills 540x960 1.5 teste.png final:0.5`

## Regras

- Não mude rosto, roupa, cores ou proporção do boneco sem o dono do canal pedir.
- Cena nova é uma função `s_nome(u, D, t)` em `film.py`, registrada em `SC`; a emoção de cada frase vai em `EMO`.
- Respiros extras na narração ficam em `EX`, no `align.py`.
- Duração: cerca de 3 palavras por segundo com a voz do canal. Para 2min15, 405 palavras; o limite é 3 minutos.
