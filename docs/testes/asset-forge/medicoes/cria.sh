export GIT_TERMINAL_PROMPT=0
R="/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira"; U="/mnt/c/Users/USUARIO/.claude/uploads/ID-DA-CONVERSA"
cd "$R/Video-Studio-1"; [ -d ../Video-Studio-bloodborne ] || git worktree add -q -b claude/bloodborne-invisivel ../Video-Studio-bloodborne origin/main
cd "$R/Video-Studio-bloodborne"; git log --oneline -1; ls -la ../Video-Studio-colosso/node_modules | cut -c1-120; [ -e node_modules ] || ln -s ../Video-Studio-1/node_modules node_modules
S=bloodborne-invisivel; mkdir -p productions/$S public/productions/$S/voice; cp "$U/2628acfd-roteiro-video-studio-bloodborne-invisivel.txt" productions/$S/roteiro.md; cp "$U/80209bb1-Bloodborne_criatura.mp3" public/productions/$S/voice/narracao.mp3
ls scripts/3d scripts/3d/cenas productions | tr '\n' ' '; echo
echo '=== README novo'; git diff 268441d origin/main -- scripts/3d/README.md | grep '^[+]' | cut -c2-
echo '=== comandos do ultimo video'; ls productions/shadow-colossus-gigante-sumiu public/productions/shadow-colossus-gigante-sumiu; cat MAPA.md