# Além da Fogueira — Video Studio

Transforma um roteiro em um vídeo vertical completo para o canal **Além da Fogueira**:
narração neural em português, apresentador oficial (Donecker) com poses escolhidas
pelo contexto, cenário oficial com fogueira viva, notícias e imagens pesquisadas na internet
com créditos e licenças, legendas sincronizadas palavra por palavra, trilha e efeitos próprios.

- Formato: 1080×1920, 9:16, 30 fps, MP4 (prioridade YouTube Shorts).
- Motor: [Remotion](https://remotion.dev) (React). Pipeline em scripts Node.
- Voz oficial: ElevenLabs, voz `o1OFbwdvCgUIEgO4HfqF`, modelo `eleven_v4`, com emoções por frase
  (requer chave e plano que libere vozes da biblioteca pela API). Alternativa gratuita:
  edge-tts (`--provider=edge`). Opcional: checagem e análise emocional com o Claude (`--ai`).

## Começo rápido

```bash
npm i
npx -y @elevenlabs/cli@latest onboard init   # cria o .env com ELEVENLABS_API_KEY (não versionado)
pip install edge-tts                         # só para a alternativa gratuita (--provider=edge)
npm run studio -- new meu-video        # edite productions/meu-video/roteiro.md
npm run studio -- make meu-video       # pesquisa, narração, montagem e render
```

O vídeo sai em `out/meu-video/`. Antes de publicar, leia `productions/meu-video/checagem.md`
e use `CREDITOS.md` na descrição.

Exemplo completo: `productions/gta6-pc-rumor-steam/` (primeiro vídeo do canal). Roteiro com cenas
animadas cena a cena (placa, carimbo, lupa, contador…) e narração importada:
`productions/fortnite-ia-all-in/`. Todas as animações prontas, com foto: [`docs/ANIMACOES.md`](docs/ANIMACOES.md).

## Comandos

| Comando | O que faz |
| --- | --- |
| `npm run studio -- <etapa> <slug>` | linha de produção (`new`, `plan`, `research`, `interpret`, `voice`, `import-voice`, `build`, `render`, `make`, `status`) |
| `npm run dev` | Remotion Studio: prévia das produções e da composição `preview-layouts` |
| `npm run animacoes` | refaz o catálogo das animações 2D (`docs/ANIMACOES.md` e fotos) |
| `npm run catalog` | atualiza o catálogo de poses após adicionar imagens do apresentador |
| `npm run audio:generate` | regera a trilha e os efeitos sonoros próprios |
| `npm run lint` | ESLint + TypeScript |
| `npm run build` | bundle do Remotion (verificação) |

## Documentação

- [`CLAUDE.md`](CLAUDE.md) — regras de desenvolvimento.
- [`STYLE_GUIDE.md`](STYLE_GUIDE.md) — identidade visual, layouts, apresentador, áudio.
- [`docs/PRODUCAO.md`](docs/PRODUCAO.md) — processo de produção, formato do roteiro, fontes de pesquisa.
- [`docs/ANIMACOES.md`](docs/ANIMACOES.md) — catálogo das animações 2D, com foto e exemplo para copiar.
- [`docs/ESTRUTURA.md`](docs/ESTRUTURA.md) — pastas e origem dos assets.
- [`public/assets/pose-catalog/README.md`](public/assets/pose-catalog/README.md) — catálogo de poses.

## Licenças de terceiros

- Fontes Cinzel e Alegreya Sans: SIL Open Font License (`public/fonts/OFL-*.txt`).
- Remotion: algumas empresas precisam de licença comercial —
  [termos](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md).
- Imagens pesquisadas: licença e fonte registradas por produção em `research.json` e `CREDITOS.md`.
