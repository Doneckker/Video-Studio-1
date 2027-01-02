export GIT_TERMINAL_PROMPT=0
R="/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira"
git config --global --get-all safe.directory | head -3
cd "$R/Video-Studio-1"; git status -sb | head -8; git fetch -q origin main && git log --oneline -5 origin/main; git worktree list
cd "$R/Video-Studio-colosso"; ls -la | head -40; git status -sb | head -5; git remote -v | head -2; git log --oneline -2; git diff --stat HEAD origin/main 2>/dev/null | tail -2
wc -c "$R/Video-Studio-1/CLAUDE.md" "$R/Video-Studio-1/scripts/3d/README.md"; cat "$R/Video-Studio-1/CLAUDE.md"
df -h /mnt/c | tail -1; nproc; free -g | sed -n 2p; cat "$R/sincronizacao.txt" | tail -5