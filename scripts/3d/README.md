# Donecker 3D (low poly)

Modelo oficial do Donecker em 3D, feito a partir das poses em `public/assets/presenter`.
O modelo é código: não depende de Blender nem de arquivo externo. Veja `modelo.png` (o boneco) e
`catalogo.png` (personagens, efeitos e cenários prontos). As cenas prontas, com fotos, estão em [`planos/`](planos/README.md).

## O que ler em cada etapa

| Etapa | Ler | Não abrir |
| --- | --- | --- |
| 1. Roteiro | `docs/ROTEIRO.md` | os guias do 3D |
| 2. Cenas | este arquivo, os itens 1 a 7 de [`guia/entrega.md`](guia/entrega.md), [`guia/pedidos.md`](guia/pedidos.md), "O básico" e "Mãos" de [`guia/cena.md`](guia/cena.md) e as quatro primeiras partes de [`guia/aprendido.md`](guia/aprendido.md) | `planos/README.md` e `guia/pecas.md` inteiros: usar a busca |
| 3. Correções, final e arquivo | o resto de `guia/entrega.md` | o código das cenas, a não ser para consertar |
| Thumb | [`guia/thumbs.md`](guia/thumbs.md) | o resto |

## Busca

    python3 scripts/3d/busca.py moto capacete          # cenas prontas, funções, peças e lições sobre o assunto
    python3 scripts/3d/busca.py --codigo moderno:moto  # o código de uma função só
    python3 scripts/3d/busca.py --secao Som            # uma parte dos guias

Se a busca não achar, tentar outra palavra do mesmo assunto ("carta", "bilhete", "papel") antes de criar do zero.

## Primeiro reaproveitar, depois criar

Pedido do dono do canal: o que já foi feito em um vídeo serve para os próximos, sem gerar tudo de novo. Para cada cena do
roteiro, nesta ordem:

1. **Cena pronta:** se a busca achar uma que conta a mesma ação, usar `usa('cena', ...)` com as palavras novas. Vêm junto
   câmera, luz e som. Mudar `giro`, `perto` e os textos, para não ficar igual ao outro vídeo.
2. **Peças prontas:** se a ação é outra, montar com personagens, cenários e efeitos de `catalogo.png`.
3. **Do zero:** só o que ainda não existe. No fim, tudo que for novo é guardado: ver "No fim de cada vídeo", em `guia/entrega.md`.

Regra aprovada pelo dono (29/12/2026): gancho sempre novo, no máximo 20% de cenas prontas por vídeo e nenhuma cena repetida em
dois vídeos seguidos. Cena pronta que conta outra ação e muda em três pontos (lugar, clima, ator, objeto, câmera) conta como nova: anotar
`<!-- VARIADA: nome: lugar, ator, camera -->`. Conferir com `npm run studio -- variedade <slug>`. Motivo: "Conteúdo inautêntico", em `docs/ROTEIRO.md`.
Antes de produzir, dizer ao dono quais cenas serão reaproveitadas e quais serão novas.

## Fazer um vídeo

Instalar uma vez: `pip install -r scripts/3d/requirements.txt` (também usa `gcc` com OpenMP e `ffmpeg`).

    npm run studio -- plan <slug>                                  # do roteiro.md para as cenas
    python3 scripts/3d/align.py <slug> narracao.mp3                # tempos das palavras e da boca
    python3 scripts/3d/estudio.py nova <slug>                      # cria cenas/<slug>.py com todas as cenas
    python3 scripts/3d/estudio.py cenas <slug>                     # imagens das cenas para o dono aprovar (segundos)
    python3 scripts/3d/estudio.py previa <slug>                    # vídeo em baixa, com som, e folhas de quadros
    python3 scripts/3d/estudio.py revisa <slug>                    # revisão única: prévia, imagens e todas as conferências, numa lista só
    python3 scripts/3d/estudio.py final <slug>                     # 1080x1920, já conferido
    python3 scripts/3d/estudio.py confere <slug> --fala            # transcreve o vídeo e compara com o roteiro
    python3 scripts/3d/estudio.py fecha <slug>                     # fim do vídeo: catálogo, lint, testes, build e variedade de uma vez
    python3 scripts/3d/andamento.py <slug>                         # em que pé está, conferido nos arquivos; --aprovadas todas anota o sim

O passo a passo completo, com o que conferir antes de mostrar as imagens ao dono, está em [`guia/entrega.md`](guia/entrega.md): ler a partir do item 1 quando for
montar o vídeo e de novo antes do `final`.

## Regras que valem em toda cena

Resumo de [`guia/pedidos.md`](guia/pedidos.md), para conferir no fim. Lá está como resolver cada uma.

- Visual do Donecker não muda. NPC importante é parecido com o original, modelado por nós.
- Braço sempre preso a um corpo que aparece, sem atravessar nada.
- Objeto não voa nem some; pés num chão que aparece na tela.
- Coisa moderna quando a fala é do mundo real. Pessoa real, só em sombra.
- O fim do vídeo emenda no começo. O que importa fica acima de 72% da altura, por causa da legenda.
- Duração: cerca de 3 palavras por segundo, no máximo 3 minutos.
