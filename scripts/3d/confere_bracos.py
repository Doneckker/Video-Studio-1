"""python3 scripts/3d/confere_bracos.py <slug> [cena ...] [--fps 5] [--foto]: procura braco com defeito em cada cena, do primeiro ao ultimo quadro.
Marca antebraco e mao de todo mundo e acusa: solto (braco sem corpo), semcorpo (o braco aparece e o dono esta fora do quadro), atravessa (a mao ou o
antebraco corta outra coisa), dobra (cotovelo ao contrario) e longe (o alvo da mao esta alem do braco: ele estica e o objeto fica no ar).
Sombra chapada na parede nao da para medir: essa se confere em imagem. --foto grava out/<slug>/bracos-<cena>.png, com um quadrado em cada defeito."""
import sys,os,math,cv2,numpy as np,multiprocessing as mp
import don,pecas,film,povo,truques
from don import J
PART={j:i+1 for i,j in enumerate(J)};CAPA=30;SOLTO=31;NOME={v:k for k,v in PART.items()};NOME.update({CAPA:'capa',0:'cena',SOLTO:'solto'})
LADO={p:p[-1] for p in J if p[:3]=='arm' or p[:4] in('fore','hand')};P0=dict(n=0,ev=[],q=None,cam=None,dono={})
U=1e-7
def marca(E,part): return np.asarray(E,float)*0+(np.asarray(E,float) if np.ndim(E) else E)+part*U
def novo(nome): P0['n']+=1;P0['dono'][P0['n']]=nome;return P0['n']*64
def troca(velho,feito):
    """poe a versao marcada no lugar da original em todos os modulos do estudio (eles importam com *)"""
    for m in list(sys.modules.values()):
        f=getattr(m,'__file__',None) or ''
        if '/3d/' in f:
            for k,v in list(vars(m).items()):
                if v is velho: setattr(m,k,feito)
def dobra(W,nome):
    """cotovelo ao contrario: o antebraco indo para tras do braco, medido no corpo"""
    for s,n in((1,'L'),(-1,'R')):
        d0=don.rot('z',s*13)@np.array([0,-1.,0]);a=W['arm'+n][0]@d0;b=W['fore'+n][0]@d0;h=W['hand'+n][0]@d0;R=W['spine'][0];fl=math.degrees(math.acos(np.clip(a@b,-1,1)))
        if fl>12:   # o cotovelo aponta para o lado oposto da dobra; so pode apontar para tras, para fora ou para baixo
            c=(a-b);c/=np.linalg.norm(c);c=R.T@c;Ra=W['arm'+n][0].T@b
            if Ra[2]<-.22 and not P0.get('reach'+n): P0['ev'].append(('dobra',nome,n,round(fl)))
            if c[2]>.80 and c[1]>-.1: P0['ev'].append(('cotovelo',nome,n,round(fl)))
        w=math.degrees(math.acos(np.clip(b@h,-1,1)))
        if w>88: P0['ev'].append(('pulso',nome,n,round(w)))
def instala():
    posed0,mor0,reach0,luva0,nu0,rend0=don.posed,povo.morador,don.reach,truques.luva,truques.braco_nu,pecas.render
    def reach(W,n,T):
        s=1 if n=='L' else -1;Rs,bs=W['spine'];S=Rs@np.array([s*1.12,6.3,0])+bs;d=np.linalg.norm(np.asarray(T)-S)
        if d>2.46+.12: P0['ev'].append(('longe','?',n,round(float(d-2.46),2)))
        P0['reach'+n]=1;return reach0(W,n,T)
    def limpa(): P0.pop('reachL',0);P0.pop('reachR',0)
    def posed(*a,**k):
        limpa();T,C,E,W=posed0(*a,**k);Jn=don._c['b'][2];sem=k.get('sem',()) or (a[10] if len(a)>10 else ());kk=Jn[~np.isin(Jn,list(sem))];b=novo('Donecker');p=np.array([PART[j] for j in kk]);E=np.array(E,float);E[:len(p)]+=(b+p)*U;E[len(p):]+=(b+CAPA)*U;dobra(W,'Donecker');return T,C,E,W
    def morador(nome,*a,**k):
        limpa();q,I_=mor0(nome,*a,**k);tr=k.get('traje');Jn=(povo._corpo(nome,tr) if tr in povo.cabelo.SOB else povo._corpo(nome))[2];b=novo(nome);p=np.array([PART[j] for j in Jn]);E=np.array(q[2],float);E[:len(p)]+=(b+p)*U;E[len(p):]+=(b+CAPA)*U;dobra(I_['W'],nome);return (q[0],q[1],E),I_
    def solto(f,nome):
        def g(*a,**k): q=f(*a,**k);b=novo(nome);r=(q[0],q[1],np.array(q[2],float)+(b+SOLTO)*U);return r if len(q)==3 else (*r,*q[3:])
        return g
    def render(T,C,E,W,H,eye,at,fov,**k): P0['q']=(T,C,E);P0['cam']=(np.array(eye,float),np.array(at,float),fov);return np.zeros((H,W,3),np.uint8) if not P0.get('foto') else rend0(T,C,E,W,H,eye,at,fov,**k)
    for v,f in((posed0,posed),(mor0,morador),(reach0,reach),(luva0,solto(luva0,'luva')),(nu0,solto(nu0,'braco nu')),(rend0,render)): troca(v,f)
    def pronto(nome,mod=pecas):
        """os bonecos de pecas.py (ou de mod) que tem corpo proprio: devolvem a junta de cada triangulo em I_['juntas']"""
        f0=getattr(mod,nome)
        def f(*a,**k): limpa();q,I_=f0(*a,**k);b=novo(nome);p=np.array([PART.get('spine' if j=='manto' else j,CAPA) for j in I_['juntas']]);dobra(I_['W'],nome);return (q[0],q[1],np.array(q[2],float)+(b+p)*U),I_
        troca(f0,f)
    for nome in('trapaceiro','patches'): pronto(nome)
    if 'sif' in sys.modules: pronto('artorias',sys.modules['sif'])
    for m in list(sys.modules.values()):   # personagem com corpo proprio feito dentro das cenas de um video
        for nome in('guerreiro','viajante','catarina'):
            if ('/3d/cenas/' in (getattr(m,'__file__',None) or '') or m.__name__==nome) and getattr(vars(m).get(nome),'__module__','')==m.__name__: pronto(nome,m)
    if 'colossos' in sys.modules: pronto('valus',sys.modules['colossos'])
    if 'siegward' in sys.modules: pronto('sem_armadura',sys.modules['siegward'])
def cruza(P,Q,tri):
    """quais segmentos PQ furam os triangulos: devolve (segmento, triangulo, ponto)"""
    A,B,C=tri[:,0],tri[:,1],tri[:,2];e1,e2=B-A,C-A;S,R=[],[];D=Q-P
    for i in range(0,len(P),64):
        p,d=P[i:i+64,None],D[i:i+64,None];h=np.cross(d,e2[None]);a=(h*e1[None]).sum(-1);ok=np.abs(a)>1e-12;f=1/np.where(ok,a,1);s=p-A[None];u=f*(s*h).sum(-1);q=np.cross(s,e1[None]);v=f*(d*q).sum(-1);t=f*(q*e2[None]).sum(-1)
        x,y=np.nonzero(ok&(u>0)&(v>0)&(u+v<1)&(t>.04)&(t<.96));S.append(np.stack([x+i,y],1));R.append(P[i:i+64][x]+D[i:i+64][x]*t[x,y][:,None])
    return np.concatenate(S),np.concatenate(R)
def tela_(X):
    eye,at,fov=P0['cam'];eye=pecas.olhar(eye,at);f,r,u=pecas.eixos(eye,at);d=X-eye;z=d@f;k=1/np.tan(math.radians(fov)/2);z=np.where(z<.05,np.nan,z);return np.stack([.5+(d@r)*k/z/2*(16/9),.5-(d@u)*k/z/2],-1)
def olha(cena):
    """le o quadro que acabou de ser desenhado e devolve os defeitos [(tipo, quem, com o que, quanto, x, y)]"""
    T,C,E=P0['q'];T=np.asarray(T,float);E=np.asarray(E,float);cod=np.where(E<3e-3,np.round(E/U),0).astype(int);pid,part=cod//64,cod%64;R=[(a,b,c,d,None,None) for a,b,c,d in P0['ev']];ce=T.mean(1);xy=tela_(ce);dentro=(xy>0).all(1)&(xy<1).all(1)
    for i in np.unique(pid[pid>0]):
        dono=P0['dono'].get(i,'?')
        if (part[pid==i]==SOLTO).any():
            k=(pid==i)&dentro
            if k.sum()>12: R.append(('solto',dono,'',int(k.sum()),*np.nanmean(xy[k],0)))
            grupos=[(pid==i)]
        else:
            tr=(pid==i)&np.isin(part,[PART['spine'],PART['head']]);mao_=(pid==i)&np.isin(part,[PART['handL'],PART['handR']]);
            if tr.any() and (mao_&dentro).sum()>30 and (tr&dentro).sum()<.12*tr.sum(): R.append(('semcorpo',dono,'',int((mao_&dentro).sum()),*np.nanmean(xy[mao_&dentro],0)))
            grupos=[(pid==i)&np.isin(part,[PART['fore'+n],PART['hand'+n]]) for n in 'LR']
        for j,g in enumerate(grupos):
            if not g.any(): continue
            t=T[g];lo,hi=t.min((0,1)),t.max((0,1));n='LR'[j] if len(grupos)>1 else ''
            o=~g&(T.max(1)>=lo).all(1)&(T.min(1)<=hi).all(1);
            if n: o&=~((pid==i)&np.isin(part,[PART['arm'+n],CAPA]))
            else: o&=pid!=i
            if not o.any(): continue
            P=t.reshape(-1,3);Q=t[:,[1,2,0]].reshape(-1,3);S,X=cruza(P,Q,T[o])
            if not len(S): continue
            idx=np.nonzero(o)[0][S[:,1]]
            for a in np.unique(cod[idx]):
                z=cod[idx]==a;pt=tela_(X[z]);v=(pt>0).all(1)&(pt<1).all(1)
                if v.sum()<6: continue
                w=np.linalg.norm(np.ptp(X[z],axis=0));alvo=(P0['dono'].get(a//64,'')+' '+NOME.get(a%64,'')) if a else 'cena #'+''.join('%02x'%int(255*min(1,max(0,q))**(1/2.2)) for q in np.median(C[idx[z]],0));R.append(('atravessa',f'{dono} {n}'.strip(),alvo,round(float(v.sum())),*np.nanmean(pt[v],0)))
    return R
def cena(a):
    slug,c,fps,foto=a;pecas.W,pecas.H=(270,480) if foto else (54,96);pecas.SS=1.5 if foto else 1.;P0['foto']=foto;film.carrega(slug);instala();cs,sc,ws=film.timeline(slug);i=cs.index(c);a0,D=sc[i];film.descansa();L=[];n=max(3,int(D*fps));fotos=[]
    for k in range(n):
        u=D*(k+.5)/n;film.voz(a0+u,sc,cs,ws,film.MOUTH);pecas.semente(7);P0.update(n=0,ev=[],dono={},q=None);im=film.SC[c](u,D,a0+u)
        if P0['q'] is None: continue
        r=olha(c);L+=[(round(u,2),*x) for x in r]
        if foto and r:
            im=np.array(im)[...,:3].copy()
            for x in r:
                if x[4] is not None and np.isfinite(x[4]): cv2.circle(im,(int(x[4]*270),int(x[5]*480)),16,(255,0,255),2)
            cv2.putText(im,f'{u:.2f}s',(4,16),0,.5,(255,255,255),1);fotos.append(im)
    return c,round(D,1),L,fotos[::max(1,len(fotos)//16+1)]
def resumo(L):
    g={}
    for u,t,q,o,v,x,y in L: g.setdefault((t,q,o.split('#')[0].strip() if t=='atravessa' else ''),{}).setdefault(u,[]).append((float(v),o.split('#')[1] if '#' in o else ''))
    R=[]
    for (t,q,o),v in g.items():
        cor=[c for x in v.values() for _,c in x if c];R.append(((t,q,o+(' (cor #'+max(set(cor),key=cor.count)+')' if cor else '')),(min(v),max(v),len(v),max(sum(w for w,_ in x) if t=='atravessa' else max(w for w,_ in x) for x in v.values()))))
    return sorted(R,key=lambda x:(-x[1][2]*x[1][3]))
if __name__=='__main__':
    ar=[a for a in sys.argv[1:] if not a.startswith('--')];slug=ar[0];fps=float(sys.argv[sys.argv.index('--fps')+1]) if '--fps' in sys.argv else 5;ar=[a for a in ar if a!=str(fps) and not a.replace('.','').isdigit()];film.carrega(slug);cs=film.timeline(slug)[0];foto='--foto' in sys.argv
    with mp.get_context('fork').Pool(4,maxtasksperchild=1) as p:
        for c,D,L,F in p.imap(cena,[(slug,c,fps,foto) for c in (ar[1:] or cs)],1):
            print(f'== {c} ({D}s)')
            for (t,q,o),(a,b,n,m) in resumo(L): print(f'   {t:10}{q:14}{o:30} de {a:5.2f}s a {b:5.2f}s, {n:3} quadros, maior {m:g}')
            if F: f=f'{film.ROOT}/out/{slug}/bracos-{c}.png';os.makedirs(os.path.dirname(f),exist_ok=True);F+=[np.zeros_like(F[0])]*(-len(F)%8);cv2.imwrite(f,np.vstack([np.hstack(F[i:i+8]) for i in range(0,len(F),8)])[:,:,::-1])
