# Direção visual oficial do estúdio

Documento normativo para templates, cenas e produções de Além da Fogueira. A direção estética é dark fantasy/aventura sombria, cinematográfica e dinâmica, com iluminação quente de fogueira. Os valores técnicos implementados permanecem em `src/config/theme.ts` e `src/config/layout.ts`; quando uma alteração visual exigir mudança de código, atualizar esses arquivos conscientemente.

## Princípios
- **Fantasia sombria com calor de fogueira:** fundos escuros, materiais com textura e luz quente localizada.
- **A informação conduz; Donecker apresenta:** evidências visuais e demonstrações explicam o assunto; o mascote reage e conduz nos momentos importantes.
- **Dinâmico, nunca confuso:** cada quadro tem movimento útil, hierarquia clara e espaço para leitura.
- **Proibido:** transformar o canal em estética futurista/tecnológica genérica, usar o robô antigo como mascote oficial ou apresentar imagens inventadas como registros reais.

## Tema
O tema escuro é a identidade principal.

| Função | Diretriz |
| --- | --- |
| Fundo | Preto, carvão e marrom muito escuro |
| Atmosfera | Texturas discretas de pedra, metal, couro, madeira e fumaça |
| Luz | Fogueira, brasa e tochas; âmbar como iluminação de ambiente |
| Texto | Branco/cinza claro para leitura |
| Destaque | Laranja da marca em pontos informativos, sem excesso |
| Cores narrativas | Vermelho e dourado podem aparecer em elementos do personagem/cena |

O âmbar deve funcionar principalmente como luz e reflexo ambiental, não como cor padrão de texto. Evitar muitos acentos simultâneos.

## Tipografia
- Tipografia sans-serif moderna, forte e legível.
- Frases curtas, sincronizadas com a narração.
- Branco para leitura principal; laranja para palavras-chave pontuais.
- Código e dados técnicos podem usar fonte monoespaçada quando necessário.

## Composição (1080×1920)
A composição pode variar conforme a história, mantendo a hierarquia:
1. Narração e frase curta em área segura.
2. Evidência visual principal (captura, interface, documento, gráfico, comentário ou ilustração).
3. Donecker como apresentador em posição secundária, sem encobrir informação.

Não fixar todas as cenas em uma única composição. Alternar planos e escalas de acordo com o ritmo e com o conteúdo.

## Mascote oficial: Donecker
Donecker é o personagem definitivo de Além da Fogueira. Usar a arte aprovada pelo usuário como referência obrigatória.

- Personagem chibi de fantasia/aventura.
- Chapéu de palha de aba larga com faixa vermelha.
- Cabelo escuro espetado, expressão determinada e cicatriz facial.
- Capa vermelha com brasão solar.
- Armadura escura segmentada, com correias, fivelas e detalhes metálicos.
- Espada grande de duas mãos, com lâmina larga e pesada.

Preservar proporções, silhueta, chapéu, cabelo, cicatriz, brasão, capa, armadura e espada. Não inventar variações de design sem aprovação.

### Animação e rig
- Usar peças separadas da prancha de rig aprovada quando a animação por camadas for implementada.
- Manter pivôs e articulações coerentes; evitar deformações e interseções visíveis.
- Expressões e bocas devem acompanhar a intenção da fala.
- Gestos devem ser claros: apontar, explicar, enfatizar, pensar e reagir.
- Movimento sutil de respiração/balanço entre ações; evitar animação excessiva.

Arte principal prevista: `public/mascot/donecker.png`. A prancha completa de rig é referência de produção, não uma pose final para inserir diretamente no vídeo.

## Movimento e ritmo
- Cortes e transições acompanham a narração.
- Imagens estáticas recebem zoom, pan ou parallax discretos quando apropriado.
- Cartões, interfaces e gráficos entram em sequência para explicar o conteúdo.
- Efeitos de fogo, partículas e brilhos devem ser discretos e servir à atmosfera.
- Evitar telas paradas por longos períodos e efeitos que prejudiquem a leitura.

## Elementos de assinatura
- Luz quente localizada atrás ou ao redor de elementos importantes.
- Contornos e detalhes em laranja da marca, com parcimônia.
- Texturas e partículas discretas que remetam a brasa/fumaça.
- Pergunta final destacada, com contraste e movimento visual discreto.

## Referências
- `STYLE_GUIDE.md`
- `CLAUDE.md`
- `src/config/theme.ts`
- `src/config/layout.ts`
- `public/mascot/donecker.png`
