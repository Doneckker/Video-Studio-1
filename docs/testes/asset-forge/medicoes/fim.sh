cd "/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Video-Studio-bloodborne"; P=/opt/video-studio-py/bin/python3; S=$(date +%s)
(timeout 250 $P scripts/3d/estudio.py confere bloodborne-invisivel --fala > /tmp/conf.log 2>&1; echo "confere $? em $(($(date +%s)-S))s" >> /tmp/conf.log) &
(timeout 250 $P scripts/3d/estudio.py planos bloodborne-invisivel > /tmp/planos.log 2>&1; echo "planos $? em $(($(date +%s)-S))s" >> /tmp/planos.log) &
F=$(ls -t out/bloodborne-invisivel/*.mp4 | grep -v previa | head -1); echo "$F"; ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration -of csv=p=0 "$F"
ffmpeg -v error -y -i "$F" -vf "select='eq(n,0)+eq(n,110)+eq(n,1500)+eq(n,2060)+eq(n,3180)+eq(n,3938)',scale=540:-1,tile=6x1" -vsync 0 -frames:v 1 out/f1.png
wait; cat /tmp/conf.log | cut -c1-300; tail -8 /tmp/planos.log | cut -c1-300
export GIT_OPTIONAL_LOCKS=0; git status --short | head -30