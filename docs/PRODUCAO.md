# Processo de produção

Roteiro → plano → pesquisa → narração → montagem → render. Cada etapa grava um arquivo em
`productions/<slug>/` que pode ser revisado e editado antes da próxima.

```bash
npm run studio -- new meu-video          # cria productions/meu-video/roteiro.md (modelo)
npm run studio -- make meu-video         # todas as etapas e o MP4 em out/meu-video/
```

Etapa por etapa:

```bash
npm run studio -- plan meu-video [--force]
npm run studio -- research meu-video [--ai] [--refresh]
npm run studio -- voice meu-video [--voice=pt-BR-FranciscaNeural] [--rate=+6%] [--provider=elevenlabs]
npm run studio -- build meu-video [--safe-zones]
npm run studio -- render meu-video
npm run studio -- status meu-video
```

Revisão no navegador: `npm run dev` → pasta **Producoes** → `prod-<slug>`.

## 1. Roteiro (`roteiro.md`)

```markdown
---
titulo: GTA 6 no PC? O mistério da Steam
tema: GTA 6 no PC
pesquisa: Rockstar Steam GTA 6 PC
voz: pt-BR-AntonioNeural
---

[gancho: GTA 6 no PC?]
Frase de abertura.

[quadro: O que apareceu | imagem: Grand Theft Auto V]
Texto narrado enquanto as imagens aparecem no quadro.

[numero: 44 | rotulo: entradas no SteamDB]
[manchete | imagem: Grand Theft Auto IV]          (manchete buscada automaticamente)
[manchete: Título real | fonte: Veículo | data: 09/12/2026]
[citacao: "Frase exata" | autor: Pessoa, cargo]
[apresentador: Calma, viajante | pose: defesa-bracos-abertos]
[destaque: Título | midia: productions/slug/media/minha.png | credito: Fonte]
[pergunta: Pergunta exibida no cartão final]
[quadro: Título | emocao: misterioso]             (emoção da voz na cena)
(surpreso) Frase com emoção própria.             (emoção de uma frase)
```

Opções em qualquer cena: `pose`, `fundo: quadro|aberto`, `destaque: palavra, palavra`,
`imagem: consulta; outra consulta`, `midia`, `ilustrativa: sim`. Texto sem marcação vira cenas
automáticas (um parágrafo por cena; parágrafos longos são divididos em frases).

## 2. Plano (`plan.json`)

- Define layout, cenário (quadro para `frame`, aberto para o resto) e pose de cada cena.
- Pose: pontuação por palavras-chave do catálogo + afinidade com o layout − repetição; evita a
  pose da cena anterior e da seguinte. `pose:` no roteiro fixa a escolha.
- Destaques das legendas: nomes próprios e números.
- Consultas de imagem: `imagem:` do roteiro ou nomes próprios da cena (manchetes usam o tema).
- `--force` refaz a partir do roteiro, reaproveitando imagens e manchetes já pesquisadas.

## 3. Pesquisa

| Fonte | Para quê | Licença registrada |
| --- | --- | --- |
| Google Notícias (RSS, últimos 30 dias) | notícias atuais, veículo, data, link | — (só título/veículo citados) |
| Wikipédia (pt/en) | contexto de nomes e termos | — |
| Steam (API da loja) | capturas e arte oficiais de jogos | material oficial de divulgação |
| Wikimedia Commons | fotos e imagens com licença livre | CC0 / CC BY / CC BY-SA / domínio público |
| Openverse | fotos com licença para uso comercial | CC (marcadas como ilustrativas) |

Saídas: imagens em `public/productions/<slug>/media/`, `research.json`, `checagem.md` (cada
afirmação com número, data ou declaração ao lado de possíveis fontes, notícias com data e alerta
de notícia antiga) e, no build, `CREDITOS.md`.

`--ai` acrescenta a checagem com o Claude e busca na web (`scripts/pipeline/ai-check.mjs`):
cada afirmação recebe status (confirmado, não confirmado, contraditório, rumor, desatualizado),
fontes e sugestão de correção. Credenciais: `ant auth login` ou `ANTHROPIC_API_KEY`.
Modelo: `claude-opus-5-5` (troque com `STUDIO_AI_MODEL`).

**Sempre** leia `checagem.md` antes de publicar e ajuste o roteiro se algo não se confirmar.
Uma imagem errada ou fraca pode ser trocada no `plan.json` (`media`) — o crédito vai junto.

## 4. Narração

- Padrão: vozes neurais pt-BR via `edge-tts` (gratuito, sem chave, requer Python + internet):
  `pt-BR-AntonioNeural` (masculina, padrão), `pt-BR-FranciscaNeural`,
  `pt-BR-ThalitaMultilingualNeural`. Instalação: `pip install edge-tts`.
- Vozes multilíngues (mais conversacionais, também falam pt-BR): `en-US-AndrewMultilingualNeural`,
  `en-US-BrianMultilingualNeural`, `en-AU-WilliamMultilingualNeural`, `it-IT-GiuseppeMultilingualNeural`
  (use `voz:` no roteiro ou `--voice=`).
- Alternativa premium, a mais emotiva: ElevenLabs v3 (`--provider=elevenlabs`,
  `ELEVENLABS_API_KEY`, `ELEVENLABS_VOICE_ID`; modelo padrão `eleven_v3`, troque com
  `ELEVENLABS_MODEL`). Recebe as emoções como audio tags e devolve tempos por caractere.
- **Interpretação (voz com emoção):** cada frase é sintetizada separadamente com uma emoção
  (`scripts/pipeline/emotion.mjs`), que vira velocidade, tom e volume no edge-tts ou "audio tag"
  na ElevenLabs v3. A emoção vem, nesta ordem: da marcação no roteiro (`emocao: empolgado` na
  cena ou `(surpreso)` no começo de uma frase), das palavras de reação do catálogo ("calma",
  "inacreditável", "confirmado"), da pose da cena (a voz acompanha o corpo) e da pontuação.
  Emoções: neutro, animado, empolgado, surpreso, enfatico, confiante, misterioso, calmo, serio,
  caloroso, ironico. O ajuste fixo do personagem (`CHARACTER`) deixa a voz um pouco mais jovem.
- As frases são unidas com pausas naturais (mais longas após perguntas e reticências) e o
  áudio final é normalizado (−15 LUFS). Os tempos por palavra alimentam legendas e trocas de
  pose, e a intensidade da voz quadro a quadro anima o apresentador.
- Ajustes de pronúncia ficam em `SPOKEN` (`scripts/pipeline/voice.mjs`), sem mudar as legendas.

## 5. Montagem (`video.json`)

- Tempo de cada cena = duração real da fala + pausa.
- Trocas de pose dentro da cena quando a fala diz uma palavra de reação do catálogo
  ("calma", "inacreditável", "confirmado"...); no encerramento, aceno na última frase.
- Efeitos sonoros por tipo de cena; trilha e ambiente de fogueira baixos, com fade.
- Cena `frame`/`showcase` sem imagem vira `host` (nada de quadro vazio).

## 6. Render

`npm run studio -- render <slug>` → `out/<slug>/<slug>_<AAAAMMDD-HHMMSS>.mp4` (H.264 CRF 18,
AAC 192k). Renders anteriores não são sobrescritos. Sem acesso ao download do Chrome do Remotion,
o script usa um Chromium local (ou `REMOTION_BROWSER=/caminho`).

## Requisitos

- Node.js 20.19+ / 22.13+, `npm i`
- Python 3 com `pip install edge-tts` (narração padrão)
- ffmpeg/ffprobe no PATH (ou o embutido via `npx remotion ffmpeg`)
- Em redes com proxy, o CLI ativa `NODE_USE_ENV_PROXY` automaticamente.

## Limitações conhecidas

- As imagens do apresentador são poses inteiras: não há sincronia labial; a fala anima o corpo.
- A busca de manchetes usa as 10 notícias mais recentes da consulta; se a narração cita um
  veículo que não aparece, informe a manchete no roteiro (`[manchete: … | fonte: …]`).
- Imagens de sites jornalísticos não são baixadas (direitos autorais): manchetes aparecem como
  texto citado com veículo e data.
- O Wikimedia pode limitar downloads (HTTP 429) em redes compartilhadas; rode a pesquisa de novo.
