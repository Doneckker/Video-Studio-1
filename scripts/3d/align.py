"""Alinha a narracao ao roteiro pelas pausas. uso: align.py <slug> audio.mp3
Gera productions/<slug>/video3d.json (cenas, palavras, abertura da boca) e public/productions/<slug>/voice/narracao.wav"""
import sys,os,re,json,subprocess,numpy as np
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'));slug,aud=sys.argv[1:3];SR=24000;HOP=240
def dec(f,af=None): return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f]+(['-af',af] if af else [])+['-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
x=dec(aud,'loudnorm=I=-16:TP=-1.5:LRA=8,aresample=24000');n=len(x)//HOP;db=20*np.log10(np.sqrt((x[:n*HOP].reshape(n,HOP)**2).mean(1))+1e-6)
db=np.convolve(db,np.ones(3)/3,'same');th=np.percentile(db,90)-27
q=db<th;S=[];i=0
while i<n:
    if q[i]:
        j=i
        while j<n and q[j]: j+=1
        if j-i>=7: S.append((i/100,j/100))
        i=j
    else: i+=1
cs=re.findall(r'cena3d:\s*([\w-]+)',re.sub(r'<!--.*?-->','',open(f'{ROOT}/productions/{slug}/roteiro.md').read(),flags=re.S))
plan=json.load(open(f'{ROOT}/productions/{slug}/plan.json'))['scenes'];W=[];sc=[]
for k,s in enumerate(plan):
    for w in s['text'].split(): W.append(w);sc.append(k)
def falado(w):
    """letras que a voz diz: numero conta por extenso (2005 = dois mil e cinco)"""
    q=re.sub(r'\W','',w)
    if not q.isdigit() or len(q)>4: return len(q)
    n=int(q);U='zero um dois tres quatro cinco seis sete oito nove dez onze doze treze quatorze quinze dezesseis dezessete dezoito dezenove'.split();D='vinte trinta quarenta cinquenta sessenta setenta oitenta noventa'.split();C='cento duzentos trezentos quatrocentos quinhentos seiscentos setecentos oitocentos novecentos'.split()
    f=lambda n:U[n] if n<20 else D[n//10-2]+('e'+U[n%10] if n%10 else '') if n<100 else ('cem' if n==100 else C[n//100-1]+('e'+f(n%100) if n%100 else '')) if n<1000 else ('mil' if n<2000 else U[n//1000]+'mil')+('e'+f(n%1000) if n%1000 else '');return len(f(n))
N=len(W);wt=np.array([.6+falado(w) for w in W],float);cum=np.concatenate([[0],np.cumsum(wt)])
beg=S[0][1] if S[0][0]<.05 else 0;end=S[-1][0] if S[-1][1]>n/100-.1 else n/100;G=[(0,beg)]+[s for s in S if s[0]>beg+.05 and s[1]<end-.05]+[(end,n/100)]
speech=(end-beg)-sum(b-a for a,b in G[1:-1]);rate=cum[-1]/speech
def pen(w,d):   # custo de uma pausa d depois da palavra w
    p=0 if re.search(r'[.!?…]$',w) else .12 if re.search(r'[,:;]$',w) else 1.1+3*max(0,d-.12)+(2 if len(re.sub(r'\W','',w))<3 else 0);return p   # ninguem para depois de "o", "a", "de"
skip=lambda i,j:sum(1.4 if re.search(r'[.!?…]$',w) else .35 if re.search(r'[,:;]$',w) else 0 for w in W[i:j-1])
K=len(G);best=np.full((K,N+1),1e9);bk=np.zeros((K,N+1,2),int);best[0,0]=0
# trecho de fala entre as pausas g0 e g = palavras i ate j (22 no maximo). Coluna: j; linha: i=j-22 ... j-1. As contas que nao dependem das pausas sao feitas uma vez so
# AMARRA: quando o ouvido (ou o desenho do som) mostra que a cena termina em outra pausa: {'slug':{'cena':segundo no audio original em que a ultima palavra dela acaba}}
AMARRA={'dark-souls-cebola':{'fogueira':61.04},'elden-ring-roupa':{'etiqueta':112.32}};PRESA={min(range(1,K),key=lambda g:abs(G[g][0]-v)):max(j for j in range(N) if sc[j]==cs.index(c))+1 for c,v in AMARRA.get(slug,{}).items()}
J=np.arange(N+1);Is=J-np.arange(22,0,-1)[:,None];fora=Is<0;Is=np.maximum(Is,0);est=(cum[J]-cum[Is])/rate;pula=np.array([[0 if f else skip(i,j) for j,(i,f) in enumerate(zip(*l))] for l in zip(Is,fora)],float)
for g in range(1,K):
    fim=np.array([0]+[0 if j==N else pen(W[j-1],G[g][1]-G[g][0]) for j in range(1,N+1)],float)
    for g0 in range(max(0,g-5),g):
        if any(m in PRESA for m in range(g0+1,g)): continue
        ign=sum(.5+6*max(0,G[m][1]-G[m][0]-.12) for m in range(g0+1,g));dur=G[g][0]-G[g0][1]
        c=np.where(fora|(best[g0][Is]>1e8),np.inf,best[g0][Is]+ign+((dur-est)/(.09+.11*est))**2*.5+pula+fim);k=c.argmin(0);c=c[k,J];m=c<best[g]
        if g==K-1: m[:N]=False   # a ultima pausa fecha o texto todo
        if g in PRESA: m[np.arange(N+1)!=PRESA[g]]=False
        best[g,m]=c[m];bk[g,m,0]=g0;bk[g,m,1]=Is[k,J][m]
g,j=K-1,N;seg=[]
while g>0: g0,i=bk[g,j];seg.append((i,j,G[g0][1],G[g][0]));g,j=g0,i
seg=seg[::-1];ws=[]
for i,j,a,b in seg:
    for k in range(i,j): ws.append([W[k],a+(b-a)*(cum[k]-cum[i])/(cum[j]-cum[i]),a+(b-a)*(cum[k+1]-cum[i])/(cum[j]-cum[i])])
print('custo',round(best[K-1,N],1),'pausas',K,'segs',len(seg))
for i,j,a,b in seg: print(f"{a:7.2f}-{b:7.2f} x{(b-a)/((cum[j]-cum[i])/rate):.2f} {' '.join(W[i:j])}")
# respiros extras (cena: segundos) para a acao respirar. Nome de cena que se repete em outro video: 'slug/cena'
EX={**{'dark-souls-3-cebolao/'+k:v for k,v in {'brinde':.30,'feliz-demais':.45,'ceroula':.70,'plaquinha':.45,'dois-ceboloes':.50,'demonio':.75,'barraquinha':.60,'sopa':.75,'cela':.60,'gigante':.70,'velho-amigo':.90,'duas-espadas':.90,'nome':.80,'ultimo-brinde':4.0}.items()},**{'dark-souls-cebola/'+k:v for k,v in {'portao-dois':.55,'quatro-vezes':.50,'tres-portas':.50,'cebola':.40,'espera':1.10,'pedras':.60,'plano':.85,'fogueira':.65,'pegadas':.60,'buraco':.75,'final-um':.65,'final-dois':1.10,'final-tres':1.00,'praia':1.60,'o-pedido':1.20,'premio':3.10}.items()},**{'journey-abismo/'+k:v for k,v in {'empurrao':1.25,'sala-de-testes':.45,'desculpa':.55,'deserto':.45,'panos':.70,'placar':.75,'colher':.55,'nome':.45,'brilho':1.05,'notinha':.75,'ultima-luz':.60,'nome-no-ceu':.70,'mural-a-noite':.60,'carta':1.35,'beira-de-novo':5.0}.items()},**{'dark-souls-23-minutos/'+k:v for k,v in {'linha-de-luz':.95,'aviso-da-empresa':.30,'abaixo-assinado':.75,'oficina':.40,'monitores':.45,'amigos':.55,'estatua':.65,'resposta':.80,'madrugadas':.45,'estudio':.85,'janela-acesa':3.9}.items()},**{'elden-ring-roupa/'+k:v for k,v in {'aviso':.45,'cantinho':.55,'ajuda':.35,'vendedor':.45,'golpe-velho':.50,'volta-sempre':1.10,'balcao':.60,'nao-existe':1.25,'gaveta-esquecida':.45,'revista':.60,'etiqueta':.65,'desconfiado':1.00,'pode-pegar':3.20}.items()},**{'dark-souls-3-gundyr/'+k:v for k,v in {'espada-no-peito':.55,'cemiterio-claro':1.1,'motivo':.35,'parede-falsa':.50,'cemiterio-escuro':.45,'inteiro':.95,'sino-parado':.55,'lado-a-lado':.40,'bainha':.60,'teste':.60,'quem-foi':.35,'velhinha':.45,'foi-voce':.90,'desculpa':2.3}.items()},**{'dark-souls-sif/'+k:v for k,v in {'tumulo':.45,'cheiro':.50,'lembra-de-mim':.35,'lenda':.45,'passado':.50,'venci':.90,'filhote':.55,'escudo':.70,'juntos':.45,'fama':.70,'estacoes':.80,'o-anel':.60,'risco':.65,'tanto-faz':.60,'decisao':2.4}.items()},
 'lixeira':.45,'portinha':.3,'quase-largou':.75,'quarenta-e-oito':1.9,'parado':.7,'final':1.3,'fogo-ou-escuro':.5,'frasco':.4,'lembrou':.3,'broche':.35,'vazia':.7,'verdade-ou-mentira':.75,'raposa':.35,'bolsa':.35,'colo':.8,
 'musica':.5,'escalada':.55,'ponte':.7,'redea':.5,'virou-gigante':1.0,'acorda':.5,'cavalo-volta':.9,'sim-ou-nao':.8,
 'a-chefe':.35,'fila':.25,'senta-ai':.6,'danca':1.15,'proximo':.55,'riscos':.45,'entrevista':.2,'presente':.45,'antes':.7,'duas-maos':.6,'quase':.4,'voltou':.8,'chapeu-no-pote':1.05,
 'colar':.35,'larga-a-chave':.25,'porta-trancada':.35,'tentativas':.35,'quadro':.35,'nao-conta':.25,'portal':.35,'confissao':.55,'desaba':.95,'outra-frase':.3,'lembranca':.3,'roda':.4,'de-novo':1.0,
 'fio':.75,'cai-levanta':.35,'sekiro-tosse/tosse':.80,'sekiro-tosse/bolsa':1.05,'medica':.40,'espalha':.35,'placar':.30,'panico':.30,'rosto':.35,'fresta-cha':1.55,'sorte':.40,'pedido':.70,'sekiro-tosse/cura':1.45,'guarda':.75,'importar':.55,'cura-ou-guarda':1.25,
 **{'shadow-colossus-gigante-sumiu/'+k:v for k,v in {'nuvem':.35,'lugar-vazio':.50,'procurando':.55,'dezesseis':.45,'forum':.50,'tentativas':.55,'represa':.70,'giz':.45,'oito':.90,'casa-vazia':.50,'maquete':.45,'creditos':.70,'mapa-cheio':2.90}.items()},
 'zero-dragao':.40,'fazenda':.50,'moto':1.80,'envelope':.55,'horas-vagas':.35,'robo':.75,'outra-vez':.35,'primeiro-jogo':.60,'revistas':.60,'dobro':.45,'espada-da-lua':.35,'porta-aberta':.45,'ja-viviam':.55,'quem-matou':1.0,
 'chute':.35,'receita':.55,'nome-dele':.45,'robo-medroso':.45,'duas-setas':.50,'confiavel':.45,'carimbo':.60,'aranha':.80,'armadura-roubada':.55,'bandeira':.90,'sem-carimbo':.60,'sombra-de-capuz':.75,'sem-memoria':.40,'ultimo-chute':1.5,'na-beira':.90,'perdoou':1.35,
 'sem-maos':.85,'touca':.45,'ondas':.55,'pedra':.80,'circo':.75,'treino':.50,'atrapalha':.70,'atraso':.60,'fake':.55,'cortina':.45,'zerou':.75,'gaveta':.50,'vitrine':.80,'primeira-vez':.60,'forca':1.25};INI={'nuvem':.22,'nao-passa':.22,'portao-dois':.22,'empurrao':.22,'linha-de-luz':.22,'jaula':.12,'espada-no-peito':.22,'sem-maos':.22,'bota':.22,'porco':.22,'fio':.22,'colar':.22,'pote':.22,'musica':.22,'lixeira':.22,'lenha':.22,'monstro':.22,'raposa':.22};starts=[0]   # INI: silencio antes da primeira palavra
for k in range(1,len(cs)): f=sc.index(k);starts.append(max((ws[f-1][2]+ws[f][1])/2,ws[f][1]-.16))
for k in range(1,len(cs)):   # a divisa das cenas tem que cair no silencio: com som, uma palavra foi partida no meio
    i=int(starts[k]*SR);l=20*np.log10(np.sqrt((x[max(0,i-SR//50):i+SR//50]**2).mean())+1e-6)
    if l>-65: print(f'AVISO: a voz ainda soa na divisa {cs[k-1]} -> {cs[k]} ({starts[k]:.2f}s do audio original, {l:.0f} dB). Ouvir; se a palavra "{ws[sc.index(k)-1][0]}" saiu partida, por em AMARRA o segundo em que ela acaba')
ini=INI.get(cs[0],0);out=[np.zeros(int(ini*SR),np.float32)];sh=ini;scenes=[];tot=len(x)/SR
for k,c in enumerate(cs):
    a=starts[k];b=starts[k+1] if k+1<len(cs) else tot;out.append(x[int(a*SR):int(b*SR)]);
    for m in range(N):
        if sc[m]==k: ws[m][1]+=sh;ws[m][2]+=sh
    e=EX.get(f'{slug}/{c}',EX.get(c,0));out.append(np.zeros(int(e*SR),np.float32));z=ini if k==0 else 0;scenes.append(dict(id=plan[k]['id'],start=round(a+sh-z,3),duration=round(b-a+e+z,3),text=plan[k]['text']));sh+=e
y=np.concatenate(out);V=f'{ROOT}/public/productions/{slug}/voice';os.makedirs(V,exist_ok=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-',V+'/narracao-nova.wav'],input=y.tobytes(),check=True)
# abertura da boca a 60/s: energia 200-3500 Hz
from scipy.signal import butter,sosfiltfilt
v=sosfiltfilt(butter(3,[220,3500],'band',fs=SR,output='sos'),y);H=SR//60;m=len(v)//H;r=np.sqrt((v[:m*H].reshape(m,H)**2).mean(1));r=np.convolve(r,[.25,.5,.25],'same')
lo,hi=np.percentile(r[r>1e-4],12),np.percentile(r,94);mo=np.clip((r-lo)/(hi-lo),0,1)**.7
json.dump(dict(cena3d=True,durationInSeconds=round(len(y)/SR,3),scenes=scenes,words=[dict(text=w,start=round(a,3),end=round(b,3)) for w,a,b in ws],mouth=[round(float(q),2) for q in mo]),open(f'{ROOT}/productions/{slug}/video3d.json.tmp','w'),ensure_ascii=False)
os.replace(f'{ROOT}/productions/{slug}/video3d.json.tmp',f'{ROOT}/productions/{slug}/video3d.json');os.replace(V+'/narracao-nova.wav',V+'/narracao.wav')   # so trocam prontos: sem o WAV, o estudio.py refaz os dois
print('total',len(y)/SR)
