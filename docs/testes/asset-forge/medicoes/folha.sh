cd "/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Video-Studio-bloodborne"
o=$1; shift
/opt/video-studio-py/bin/python3 scripts/3d/film.py bloodborne-invisivel stills 360x640 1.5 out/$o.png "$@" > /tmp/$o.log 2>&1 || tail -9 /tmp/$o.log; grep -i "processador" /tmp/$o.log; ls -la out/$o.png