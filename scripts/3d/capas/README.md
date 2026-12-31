# Capas (engine nova de thumbs)

Produz as capas de Shorts e TikTok em 2160×3840, com render físico no Blender (Cycles) e texto aplicado depois.
O sistema antigo (`scripts/3d/thumbs/`) continua no lugar e funcionando.

## Como fazer uma capa

1. Ler o roteiro e escrever `producoes/<slug>/briefing.json` (o que é o gancho, o objeto central, o que é proibido, o que não pode ser revelado).
2. Escrever pelo menos três propostas em `producoes/<slug>/conceitos.json`, com notas. Vale fazer esboços 3D antes de dar as notas.
3. Montar a melhor em `producoes/<slug>/cena.json`. Cada formato tem câmera, texto e ajustes próprios.
4. Rodar, no WSL:

```bash
P=/opt/video-studio-py/bin/python
$P scripts/3d/capas/capa.py direcao <slug>   # confere a direção e mostra o placar
$P scripts/3d/capas/capa.py previa <slug>    # 540×960, para acertar a composição
$P scripts/3d/capas/capa.py final <slug>     # 2160×3840 em out/thumb-<slug>/
$P scripts/3d/capas/capa.py confere <slug>   # medidas + avaliação visual; 0 = aprovada, 1 = reprovada, 2 = erro
```

5. Olhar a imagem final em tamanho cheio (mãos, rosto, texto) e as miniaturas, e escrever `producoes/<slug>/avaliacao.json` com o
   sha256 do arquivo. Mudou a imagem, a avaliação deixa de valer.
6. Acrescentar a capa em `historico.json`: repetir família, lugar do texto ou expressão das últimas capas desconta nota.

Qualidade do 3D (`qualidade_3d` em `cena.json`), a pedido do dono em 31/12/2026: o padrão é `video`, com o boneco e os materiais
simples dos vídeos, 3D em 1080×1920 e texto em 2160×3840. `media` e `alta` (textura e detalhe) só se ele pedir; as duas primeiras
capas ficaram nelas porque já estavam prontas.

Gastar pouco: uma prévia dos dois formatos, olhada numa folha só; corrigir tudo de uma vez; e o final. Peça nova só quando a ideia pede.

Trocar só o texto não refaz o 3D: o render fica guardado em `out/thumb-<slug>/trabalho/`.

## Módulos

| Arquivo | O que faz |
| --- | --- |
| `esquema.py` | formato da cena, tipos e limites; erro com o caminho do campo |
| `direcao.py` | briefing, propostas, notas e desconto por repetição |
| `montagem.py` | cena → modelos no lugar, âncoras (`donecker.rosto`, `roupa.laco`), luz e câmera |
| `modelos/` | Donecker, objetos e cenários; cada peça tem versão e fica congelada em `modelos/congelados/` |
| `modelos/quebra.py` | metade do modelo em cubos, de um lado de uma linha da tela (`quebra` no formato da cena), com a linha de luz |
| `modelos/motor_video.py` | adaptador que só lê o motor do vídeo; nada do vídeo é alterado |
| `render/` | `ponte.py` (Python do estúdio) chama `cena_blender.py` e `materiais_blender.py` (dentro do Blender) |
| `revelar.py` | exposição, brilho, curva, cor, vinheta, nitidez |
| `letras.py` | fontes, quebra, kerning, contorno, extrusão, halo, textura, texto atrás do personagem |
| `validar.py` | regras medidas e avaliação visual; achado grave bloqueia |
| `capa.py` | linha de comando |

## Regras que aprendemos

- Peça de vestir nunca fica logo abaixo do rosto: em miniatura parece vestida. Há uma regra que bloqueia.
- Olhar sempre as miniaturas antes do final. Plano de cima deforma a silhueta dos objetos.
- As propostas e as notas são de quem dirige; o código confere e faz a conta, não cria ideia.
- O motor não mede anatomia nem se a ideia é boa. Isso é a parte de olhar.

## Instalação

Blender 5.2 LTS portátil em `/opt/blender-studio/` (outro caminho: `CAPAS_BLENDER`). Não é instalado no sistema.
No WSL a placa funciona por CUDA; OptiX falhou nesta máquina (erro 7805).
Fontes em `fontes/`, todas SIL OFL, com a licença ao lado.

## Testes

`python -m unittest tests.test_capas` (inclui um render pequeno de verdade quando há Blender).
