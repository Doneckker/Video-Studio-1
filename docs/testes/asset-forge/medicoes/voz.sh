cd "/mnt/c/Users/USUARIO/Documents/Alem Da Fogueira/Video-Studio-bloodborne"; P=/opt/video-studio-py/bin/python3
ffmpeg -v error -y -i out/bloodborne-invisivel/bloodborne-invisivel.mp4 -ac 1 -ar 48000 /tmp/v.wav & ffmpeg -v error -y -i public/productions/bloodborne-invisivel/voice/narracao.mp3 -ac 1 -ar 48000 /tmp/n.wav & wait
$P - <<'E'
import numpy as np,wave
L=lambda f:np.frombuffer(wave.open(f).readframes(10**9),np.int16).astype(float)
v,n=L('/tmp/v.wav'),L('/tmp/n.wav');sr=48000;w=sr//2;M=2400;R=[]
ref=np.sqrt((n**2).mean())
for i in range(M,min(len(v),len(n))-w-M,w//2):
    b=n[i:i+w]
    if np.sqrt((b**2).mean())<ref*.5: continue
    a=v[i-M:i+w+M];N=1<<int(np.ceil(np.log2(len(a)+w)));c=np.fft.irfft(np.fft.rfft(a,N)*np.conj(np.fft.rfft(b,N)),N)[:2*M+1];k=int(np.argmax(np.abs(c)));q=a[k:k+w];g=(q*b).sum()/(b*b).sum();s=g*b;R.append((20*np.log10(np.sqrt((s**2).mean())/np.sqrt(((q-s)**2).mean())),i/sr,(k-M)/sr*1000))
D=np.array(R);print(len(D),'janelas de .5 s; meio %.1f dB; atraso mediano %.1f ms'%(np.median(D[:,0]),np.median(D[:,2])))
print('piores:',[(round(t,1),round(d,1)) for d,t,_ in sorted(R)[:12]]);print('gancho:',[(round(t,2),round(d,1)) for d,t,_ in R if 2.5<t<6.5])
E