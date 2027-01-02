cd "/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Video-Studio-bloodborne"; P=/opt/video-studio-py/bin/python3
cat > /tmp/mede.py <<'E'
import numpy as np,wave
L=lambda f:np.frombuffer(wave.open(f).readframes(10**9),np.int16).astype(float)
v,n=L('/tmp/v.wav'),L('/tmp/n.wav');sr=8000
i,j=10*sr,120*sr;g=(v[i:j]*n[i:j]).sum()/(n[i:j]**2).sum()
for a,b,w in((4.55,5.0,'E ela'),(5.0,5.5,'sempre'),(5.5,6.3,'esteve ali')):
    s=n[int(a*sr):int(b*sr)]*g;q=v[int(a*sr):int(b*sr)]-s;print(w,'voz acima do resto: %.1f dB'%(20*np.log10(np.sqrt((s**2).mean())/np.sqrt((q**2).mean()))))
E
echo antes; $P /tmp/mede.py
S=$(date +%s); $P scripts/3d/estudio.py final bloodborne-invisivel agarrado > /tmp/final2.log 2>&1; echo "final $? em $(($(date +%s)-S))s"; cut -c1-240 /tmp/final2.log | tail -14
ffmpeg -v error -y -i out/bloodborne-invisivel/bloodborne-invisivel.mp4 -ac 1 -ar 8000 /tmp/v.wav; echo depois; $P /tmp/mede.py