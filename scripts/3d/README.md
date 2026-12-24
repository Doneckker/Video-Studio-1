# Donecker 3D (low poly)

Modelo oficial do Donecker em 3D, feito a partir das poses em `public/assets/presenter`.
O modelo é código: não depende de Blender nem de arquivo externo. Veja `modelo.png`.

| Arquivo | Função |
| --- | --- |
| `don.py` | O boneco: corpo, juntas, capa, espada (nas costas ou nas duas mãos) e 15 expressões (`EX`) |
| `r.c`, `eng.py` | Renderizador próprio. O `r.c` é compilado sozinho no primeiro uso |
| `film.py` | Cenas, câmeras, legendas, fala e emoção por frase (`EMO`) |
| `align.py` | Alinha o áudio da narração ao roteiro e mede a abertura da boca |
| `mix.py` | Junta vídeo, narração, trilha e efeitos. `EV` guarda os efeitos de cada cena |
| `sons.py` | Sintetiza os efeitos de `public/audio/sfx/3d/` e o piano original |
| `modelo.py` | Gera a folha do modelo (`modelo.png`) |

Requer Python 3 com `numpy`, `scipy`, `opencv-python` e `pillow`, além de `gcc` (com OpenMP) e `ffmpeg`.

## Fazer um vídeo

No `roteiro.md`, cada cena escolhe a sua com `cena3d: nome`. O Studio 2D ignora esse campo.

    npm run studio -- plan <slug>
    python3 scripts/3d/align.py <slug> narracao.mp3
    python3 scripts/3d/film.py <slug> render 1080x1920 1.5 video.mp4 1/1
    python3 scripts/3d/mix.py <slug> video.mp4 final.mp4

O `align.py` grava `productions/<slug>/video3d.json`, separado do `video.json` que o Studio 2D lê.
Sem áudio, pule o `align.py`: o vídeo sai com tempos estimados e a boca parada.

O render usa todos os núcleos. Em máquina de 4 núcleos, 2min15 em 1080x1920 é mais rápido em 4 partes
(`1/4` a `4/4`, com `OMP_NUM_THREADS=1`), unidas depois com `ffmpeg -f concat -c copy`.

Testar quadros soltos (cena:fração): `film.py <slug> stills 540x960 1.5 teste.png final:0.5`

## Casar imagem e som com a fala

- `em('cena', 'palavra')` devolve o instante, dentro da cena, em que a palavra começa. Aceita só o começo dela;
  o terceiro argumento escolhe a repetição (0 é a primeira) e `fim=True` devolve quando ela termina. Use sempre
  isso no lugar de tempos fixos: se a narração mudar, a cena acompanha. Cuidado com prefixos iguais
  ("encontra" também acha "encontrar").
- `titulos()` desenha os textos gigantes (Cinzel, com letra que queima).
- Em `mix.py`, `EV['cena']` lista `(som, instante, volume)` e `auto()` traz as curvas da trilha, da fogueira e do piano.
- `align.py`: `INI` dá o silêncio antes da primeira palavra e `EX` os respiros no fim de cada cena.

Peças prontas para reaproveitar em `film.py`: `fogo` (chamas), `ardendo` (corpo em chamas), `carvao` (pele em brasa),
`cinza`, `brasao` (silhueta de brasa), `sombra` (sombra projetada em parede ou chão), `forno`, `bacia` e `fogueira`
(cenário), `rei`, `velho`, `guerreiro` e `gente` (personagens originais), `clarao` (feixe de luz) e `lente` (vinheta).

## Regras

- Não mude rosto, roupa, cores ou proporção do boneco sem o dono do canal pedir.
- Cena nova é uma função `s_nome(u, D, t)` em `film.py`, registrada em `SC`; a emoção de cada frase vai em `EMO`.
- Respiros extras na narração ficam em `EX`, no `align.py`.
- Duração: cerca de 3 palavras por segundo com a voz do canal. Para 2min15, 405 palavras; o limite é 3 minutos.
