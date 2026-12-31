# Blender e as skills three-d

Ler só para capas no Blender ou para consultar uma ficha de movimento.

## Animação no Blender (`.claude/skills/procedural-blender-animation` e `three-d-*`)

- Treze skills que funcionam juntas. Origem: `github.com/remi-kailli/blender-procedural-animation-skill`, commit `66dc2e9`, MIT, sem
  alterações. Os personagens e filmes daquele repositório não são livres e não foram copiados.
- **O 3D dos vídeos continua em `scripts/3d/`, que não usa Blender.** Não trocar de motor nem refazer o Donecker sem o dono pedir.
  O Blender só entra nas capas (`scripts/3d/capas/`): ali podem ajudar `three-d-lookdev` (luz e material) e `three-d-modeling`,
  sempre abaixo das regras do README das capas.
- **Consultar como guia de movimento** ao animar no nosso motor: `three-d-motion-principles` (uma ficha por problema: peso, impacto,
  queda, caminhada, riso), `three-d-body-animation`, `three-d-hands-contacts` e `three-d-mise-en-scene`. Os scripts que importam
  `bpy` não servem para o nosso motor.
- As etapas de aprovação e os vários agentes que elas pedem não valem aqui: o dono aprova as imagens das cenas e o pull request.
- Vídeo inteiro no Blender não compensa na nuvem, sem placa de vídeo. Medido em 31/12/2026: 17 s por quadro numa cena mínima em
  1080x1920 (Cycles, 16 amostras), cerca de 20 horas para um vídeo de 2min25.
