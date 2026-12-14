# Instruções do projeto — Além da Fogueira | Video Studio

Estúdio que transforma um roteiro em um vídeo vertical completo (narração, apresentador,
cenário oficial, imagens pesquisadas, legendas, trilha e edição) para o canal Além da Fogueira.

## Regras de identidade (obrigatórias)

- Seguir `STYLE_GUIDE.md` em toda cena, template ou produção: fantasia sombria medieval,
  aventura cinematográfica, luz quente de fogueira, tons escuros com vermelho, laranja e dourado.
  Nunca estética tecnológica/futurista.
- **Cenário:** usar somente `public/assets/scenes/background-with-frame.png` e
  `background-without-frame.png`. Não recriar, substituir, editar ou gerar cenários com IA.
  Efeitos (luz, brasas, zoom) são camadas por cima, nunca alterações no arquivo.
- **Apresentador (Donecker):** usar somente as imagens de
  `public/assets/presenter/`, escolhidas pelo catálogo (`public/assets/pose-catalog/`).
  Não gerar, redesenhar, espelhar ou deformar poses. Preservar chapéu de palha, cabelo, rosto e
  cicatriz, armadura escura, capa vermelha, brasão solar e espada. Sem pose adequada: usar a mais
  próxima do catálogo. Não manter a mesma pose o vídeo inteiro.
- **Fatos:** não inventar informações; não apresentar rumor como fato; em controvérsias, mostrar
  os lados. Conferir `checagem.md` de cada produção antes de publicar.
- **Imagens externas:** priorizar material oficial e licenças livres; registrar fonte, autor,
  licença e URL (o pipeline faz isso). Não presumir que imagem de busca é livre. Imagem que não
  documenta o fato recebe o selo "Imagem ilustrativa".
- Não reutilizar o robô, componentes ou estruturas do Video Studio anterior.

## Onde ficam as coisas

- Cores, tipografia, movimento: `src/config/theme.ts`. Posições e áreas medidas nos cenários:
  `src/config/layout.ts`. Não colocar valores fixos de estilo/posição nos componentes sem motivo.
- Estrutura de pastas: `docs/ESTRUTURA.md`. Processo de produção: `docs/PRODUCAO.md`.
- Catálogo de poses: `public/assets/pose-catalog/README.md` (gerado de `catalog.json`).

## Fluxo de trabalho

- Novo vídeo: `npm run studio -- new <slug>`, escrever `productions/<slug>/roteiro.md`,
  depois `npm run studio -- make <slug>` (ou etapa por etapa; ver `docs/PRODUCAO.md`).
- Voz: o Donecker interpreta cada frase. Marcar emoções no roteiro com tags em inglês
  (`[excited]`, `[curious]`, `[serious]`, `[surprised+]`...) quando o contexto pedir, e revisar
  `productions/<slug>/interpretacao.md`. Tags nunca são enviadas ao TTS como texto; a conversão
  para cada serviço fica em `scripts/pipeline/emotion.mjs`.
- Narração padrão: ElevenLabs, voz oficial `o1OFbwdvCgUIEgO4HfqF`, modelo
  `eleven_v4` (`scripts/pipeline/elevenlabs.mjs`). A chave fica só em `ELEVENLABS_API_KEY`
  (`.env`, ignorado pelo git, ou segredo do ambiente): nunca no código, em commits ou no chat.
  `--provider=edge` usa o edge-tts gratuito.
- Roteiro que descreve o visual de cada cena: usar `[cena: …]`/`[palco: …]` com elementos `{…}`
  sincronizados a palavras da fala (`docs/PRODUCAO.md`, "Cenas animadas"). Elementos novos ficam em
  `src/components/graphics/`, desenhados no estilo do canal (nada gerado por IA), com posição padrão em
  `GRAPHIC_SPOTS` (`src/config/layout.ts`).
- Novas poses adicionadas manualmente: colocar o PNG (fundo transparente) na categoria certa e
  rodar `npm run catalog`; depois completar descrição, `keywords` e `moods` em `catalog.json`.
- Ao pesquisar um assunto em sessão do Claude Code, apurar com fontes atuais e confiáveis e
  registrar as fontes no comentário do roteiro.

## Verificação

- `npm run lint` e `npm run build` precisam passar.
- Para revisar visualmente: `npx remotion still <composição> out/x.png --frame=N`
  (no ambiente de nuvem, `--browser-executable=/opt/pw-browsers/chromium_headless_shell`).
- Manter esta documentação, `STYLE_GUIDE.md` e `docs/` atualizados quando o projeto mudar.
