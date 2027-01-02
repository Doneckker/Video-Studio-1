cd "/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Video-Studio-bloodborne"
for i in $(seq 1 110); do pgrep -f "estudio.py revisa bloodborne-invisivel" >/dev/null || break; sleep 5; done
echo "fim apos $((i*5))s"; ls -la out/bloodborne-invisivel | tail -n +2; cut -c1-300 /tmp/rev.log | tail -n +1 | grep -v "(.*s)$" | head -150