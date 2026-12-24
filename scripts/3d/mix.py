"""Junta video + trilha + efeitos (+ narracao.mp3, se existir). uso: mix.py <slug> video.mp4 saida.mp4"""
import sys,os,subprocess,film
slug,vid,out=sys.argv[1:4];cs,sc,ws=film.timeline(slug);tot=sc[-1][0]+sc[-1][1];A=film.ROOT+'/public/audio/'
S={c:a for c,a in zip(cs,sc)};ev=[('whoosh',a,.7) for a,_ in sc[1:]]
ev+=[('whoosh',.25,1),('impact',.85,1.3),('blade',.80,.9),('riser',sum(S['quarenta-e-oito'])-1.9,.8),('impact',sum(S['quarenta-e-oito'])-.08,1.4),('blade',sum(S['mensagem'])*1-S['mensagem'][1]*.18,.9),('impact',S['tela'][0]+S['tela'][1]*.8,.7),('ember-pop',S['motivo'][0]+S['motivo'][1]*.55,1)]
a,d=S['contador'];ev+=[('impact',a+d*.8*((i+.18)/9)**1.25,.55) for i in range(9)]+[('impact',a+d*.8,1.2)]
camp=[c for c in S if c in('despertar','fogueira','motivo','guerreiro','mensagem','final')]
fire='+'.join(f'between(t,{S[c][0]:.2f},{sum(S[c]):.2f})' for c in camp)
q=S['parado'];duck=f"if(between(t,{q[0]+1:.2f},{sum(q):.2f}),0.25,1)"
narr=os.path.join(film.ROOT,'public/productions',slug,'voice/narracao.wav');nv=os.path.exists(narr)
cmd=['ffmpeg','-y','-loglevel','error','-i',vid,'-stream_loop','-1','-i',A+'music/trilha-fogueira-sombria.mp3','-stream_loop','-1','-i',A+'music/fogueira-ambiente.mp3']
g=[f"[1:a]volume='{.35 if nv else .8}*{duck}':eval=frame[m]",f"[2:a]volume='0.10+0.9*({fire})':eval=frame[f]"];L='[m][f]'
for i,(n,t,v) in enumerate(ev): cmd+=['-i',f'{A}sfx/{n}.wav'];g.append(f'[{i+3}:a]volume={v*(.6 if nv else 1)},adelay={int(max(0,t)*1000)}:all=1[e{i}]');L+=f'[e{i}]'
k=len(ev)+2
if nv: cmd+=['-i',narr];g.append(f'[{k+1}:a]anull[n]');L+='[n]';k+=1
g.append(f'{L}amix={k}:duration=longest:normalize=0,atrim=0:{tot},afade=t=out:st={tot-1.5}:d=1.5,alimiter=limit=.9[o]')
subprocess.run(cmd+['-filter_complex',';'.join(g),'-map','0:v','-map','[o]','-c:v','copy','-c:a','aac','-b:a','192k','-t',str(tot),'-movflags','+faststart',out],check=True)
