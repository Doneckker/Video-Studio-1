cd "/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Video-Studio-bloodborne"; P=/opt/video-studio-py/bin/python3
find / -xdev \( -iname "sherpa*" -o -iname "*sherpa-onnx*" \) -not -path "/proc/*" 2>/dev/null | head; grep -rn "sherpa" --include=*.md --include=*.txt --include=*.py . 2>/dev/null | cut -c1-220 | head -6
grep "falta dizer" /tmp/planos.log
ffmpeg -v error -y -i out/bloodborne-invisivel/bloodborne-invisivel.mp4 -ac 1 -ar 8000 /tmp/v.wav & ffmpeg -v error -y -i public/productions/bloodborne-invisivel/voice/narracao.mp3 -ac 1 -ar 8000 /tmp/n.wav & wait
$P - <<'E'
import numpy as np,wave,json
L=lambda f:np.frombuffer(wave.open(f).readframes(10**9),np.int16).astype(float)
v,n=L('/tmp/v.wav'),L('/tmp/n.wav');sr=8000;print('duracao video/narracao',len(v)/sr,len(n)/sr)
F=lambda x:np.convolve(np.abs(np.diff(x)),np.ones(160)/160,'same')
ruins=[];tot=0
for i in range(0,min(len(v),len(n))-2*sr,sr):
    b=n[i:i+2*sr]
    if np.sqrt((b**2).mean())<250: continue
    a=v[max(0,i-800):i+2*sr+800];c=np.correlate(a,b,'valid');e=np.sqrt(np.convolve(a**2,np.ones(len(b)),'valid')*(b**2).sum())+1;r=c/e;k=int(np.argmax(r));tot+=1
    d=(k-(800 if i>=800 else i))/sr*1000
    if r[k]<.6 or abs(d)>40: ruins.append((i/sr,round(float(r[k]),2),round(d)))
print(tot,'trechos de 2 s conferidos; fora do lugar ou encobertos:',ruins)
E