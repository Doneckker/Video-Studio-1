# uso: folhas.sh nome1 cena:x ... -- nome2 cena:x ...   (cada folha num processo)
d="/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Teste-Asset-Forge/medicoes/folha.sh"; a=()
for x in "$@" --; do if [ "$x" = -- ]; then bash "$d" "${a[@]}" & a=(); else a+=("$x"); fi; done; wait