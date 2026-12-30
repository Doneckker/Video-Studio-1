"""Desenho na placa NVIDIA. E o motor principal; quem escolhe e o eng.py (MOTOR3D=cpu usa so o r.c, no processador).
Um so processo conversa com a placa (varios ao mesmo tempo disputam e ficam lentos). Os outros mandam a cena por memoria
compartilhada e recebem a imagem pronta. Ele abre sozinho no primeiro quadro e fecha apos 30 s sem ninguem ligado."""
import ctypes as C,numpy as np,os,sys,socket,struct,mmap,threading,time,math,hashlib,glob,tempfile
D=os.path.dirname(os.path.abspath(__file__));FONTE=D+'/r.cu'
CAB=struct.Struct('8i2f');PAR=39   # n,w,h,W,H,nf,ss>1,tamanho do nome; bloom,expo.  cam13 sol7 cor4 ceu6 nevoa9
class Cena(C.Structure):
    _fields_=[(n,C.c_float*k) for n,k in(('e',3),('r',3),('u',3),('f',3),('fl',1),('sun',7),('suncol',4),('amb',6),('fog',9),('t',3),('v',3))]+[(n,C.c_int) for n in('W','H','n','nf')]
def compilador(): return [f for p in sys.path for f in glob.glob(p+'/nvidia/cu13/lib/libnvrtc.so.*')+glob.glob(p+'/nvidia/cuda_nvrtc/lib/libnvrtc.so.*') if 'builtins' not in f]
def pronto(): return f"{D}/.r-{hashlib.sha1(open(FONTE,'rb').read()).hexdigest()[:12]}.ptx"
def falta():
    """o que impede de usar a placa aqui, ou '' se da. Nao abre a placa: so olha se o driver e o compilador existem"""
    if not sys.platform.startswith('linux'): return 'a placa so funciona no Linux'
    try: C.CDLL('libcuda.so.1')
    except OSError: return 'sem placa NVIDIA ou sem driver'
    return '' if os.path.exists(pronto()) or compilador() else 'falta o compilador da placa: pip install nvidia-cuda-nvrtc'
def ptx():
    """compila r.cu com o NVRTC e guarda o resultado"""
    fonte=open(FONTE,'rb').read();s=pronto()
    if os.path.exists(s): return open(s,'rb').read()
    L=compilador()
    if not L: raise RuntimeError('falta o compilador da placa: pip install nvidia-cuda-nvrtc')
    n=C.CDLL(L[0]);p=C.c_void_p();n.nvrtcCreateProgram(C.byref(p),fonte,b'r.cu',0,None,None);o=(C.c_char_p*1)(b'--gpu-architecture=compute_75');e=n.nvrtcCompileProgram(p,1,o);k=C.c_size_t()
    if e: n.nvrtcGetProgramLogSize(p,C.byref(k));b=C.create_string_buffer(k.value);n.nvrtcGetProgramLog(p,b);raise RuntimeError('r.cu nao compilou:\n'+b.value.decode())
    n.nvrtcGetPTXSize(p,C.byref(k));b=C.create_string_buffer(k.value);n.nvrtcGetPTX(p,b)
    with open(f'{s}.{os.getpid()}','wb') as f: f.write(b.raw)
    os.replace(f'{s}.{os.getpid()}',s);return b.raw
class Motor:
    def __init__(s):
        s.cu=C.CDLL('libcuda.so.1');s.ctx=C.c_void_p();d=C.c_int();m=C.c_void_p();s.ok(s.cu.cuInit(0));s.ok(s.cu.cuDeviceGet(C.byref(d),0));s.ok(s.cu.cuCtxCreate_v2(C.byref(s.ctx),4,d))   # 4: espera sem gastar processador
        s.ok(s.cu.cuModuleLoadData(C.byref(m),ptx()));s.f={};s.mem={};s.cap=1<<20;s.g={}
        for n in('limpa','projeta','pequenos','grandes','luz','reduz','borra','acaba'): f=C.c_void_p();s.ok(s.cu.cuModuleGetFunction(C.byref(f),m,n.encode()));s.f[n]=f
    def ok(s,e):
        if e: raise RuntimeError(f'placa de video: erro CUDA {e}')
    def b(s,nome,tam):
        """memoria na placa, reaproveitada de um quadro para o outro"""
        p,t=s.mem.get(nome,(None,0))
        if t<tam:
            if p: s.ok(s.cu.cuMemFree_v2(p));del s.mem[nome]
            p=C.c_uint64();t=int(tam*1.25)+256;s.ok(s.cu.cuMemAlloc_v2(C.byref(p),C.c_size_t(t)));s.mem[nome]=(p,t)
        return p
    def sobe(s,nome,a):
        p=s.b(nome,max(a.nbytes,4));a.nbytes and s.ok(s.cu.cuMemcpyHtoD_v2(p,C.c_void_p(a.ctypes.data),C.c_size_t(a.nbytes)));return p
    def vai(s,nome,qtd,*args,bloco=256):
        a=[C.c_int(x) if isinstance(x,int) else C.c_float(x) if isinstance(x,float) else C.c_uint64(0) if x is None else x for x in args];p=(C.c_void_p*len(a))(*[C.addressof(x) for x in a])
        if qtd>0: s.ok(s.cu.cuLaunchKernel(s.f[nome],-(-qtd//bloco),1,1,bloco,1,1,0,None,p,None))
    def conta(s): v=C.c_int();s.ok(s.cu.cuMemcpyDtoH_v2(C.byref(v),s.b('conta',4),C.c_size_t(4)));return v.value
    def rast(s,S,em,n,W,H,z,id,persp):
        while 1:
            s.vai('limpa',W*H,z,id,W*H);s.ok(s.cu.cuMemsetD32_v2(s.b('conta',4),0,C.c_size_t(1)));fila=s.b('fila',s.cap*12);A=lambda k:(S,em,n,W,H,z,id,persp,k,fila,s.cap,s.b('conta',4))
            s.vai('pequenos',n,*A(0));q=s.conta()
            if q<=s.cap: break
            s.cap=int(q*1.25)   # fila pequena: aumenta e refaz
        s.vai('grandes',q*64,S,W,H,z,id,persp,0,fila,bloco=64)
        if persp: s.vai('pequenos',n,*A(1));s.vai('grandes',q*64,S,W,H,z,id,persp,1,fila,bloco=64)
    def gauss(s,sig):
        if sig not in s.g:
            import cv2;k=int(round(sig*8+1))|1;s.g[sig]=(s.sobe(f'g{sig}',cv2.getGaussianKernel(k,sig,cv2.CV_32F).ravel().astype(np.float32)),k//2)
        return s.g[sig]
    def desenha(s,tri,col,em,par,fires,w,h,W,H,bloom,expo,saida):
        """saida: vista uint8 H*W*3 que recebe a imagem"""
        s.ok(s.cu.cuCtxSetCurrent(s.ctx));n=len(em);c=Cena();C.memmove(C.byref(c),par.ctypes.data,PAR*4);L=par[13:16];t=np.array([L[2],0,-L[0]])/math.hypot(L[0],L[2]);c.t[:]=t.tolist();c.v[:]=[float(L[1]*t[2]-L[2]*t[1]),float(L[2]*t[0]-L[0]*t[2]),float(L[0]*t[1]-L[1]*t[0])];c.W,c.H,c.n,c.nf=w,h,n,len(fires)
        T,K,E,R=s.sobe('tri',tri),s.sobe('col',col),s.sobe('em',em),s.sobe('fires',fires);S,Z=s.b('s',n*36),s.b('l',n*36);z,id,sm,o=s.b('z',w*h*4),s.b('id',w*h*4),s.b('sm',4<<22),s.b('o',w*h*12)
        s.vai('projeta',n*3,c,T,S,Z);s.rast(S,E,n,w,h,z,id,1);s.rast(Z,E,n,2048,2048,sm,None,0);s.vai('luz',w*h,c,T,K,E,R,z,id,sm,o)
        if (w,h)!=(W,H): r=s.b('r',W*H*12);s.vai('reduz',W*H,o,w,h,r,W,H,0,0.);o=r
        b=None;a_,l_=W//4,H//4
        if bloom:
            q,x,b=[s.b(k,a_*l_*12) for k in('q','x','b')];N=a_*l_;s.vai('reduz',N,o,W,H,q,a_,l_,1,.75);g,r=s.gauss(W/160);s.vai('borra',N,q,x,a_,l_,g,r,0,1.,None);s.vai('borra',N,x,b,a_,l_,g,r,1,1.,None)
            g,r=s.gauss(W/45);y=s.b('y',N*12);s.vai('borra',N,q,x,a_,l_,g,r,0,1.,None);s.vai('borra',N,x,y,a_,l_,g,r,1,.7,b);b=y
        i=s.b('im',W*H*3);s.vai('acaba',W*H,o,b,a_,l_,W,H,float(bloom),float(expo),i);s.ok(s.cu.cuMemcpyDtoH_v2(C.c_void_p(saida.ctypes.data),i,C.c_size_t(W*H*3)))
# ---- quem serve e quem pede
PONTO=f"{tempfile.gettempdir()}/motor3d-{os.getuid()}-{hashlib.sha1(D.encode()+b''.join(open(f,'rb').read() for f in(FONTE,os.path.abspath(__file__)) if os.path.exists(f))).hexdigest()[:10]}.sock"
def recebe(k,n):
    b=b''
    while len(b)<n:
        p=k.recv(n-len(b))
        if not p: return None
        b+=p
    return b
def partes(m,n,nf,W,H):
    """onde fica cada coisa na memoria compartilhada"""
    a=np.frombuffer(m,np.float32,PAR+7*nf+13*n);i=PAR+7*nf;return a[:PAR],a[PAR:i].reshape(-1,7),a[i:i+9*n],a[i+9*n:i+12*n],a[i+12*n:],np.frombuffer(m,np.uint8,W*H*3,4*len(a))
def serve():
    M=Motor();trava=threading.Lock();vivos=[0,time.time(),0,0.];
    if os.path.exists(PONTO): os.remove(PONTO)
    S=socket.socket(socket.AF_UNIX);S.bind(PONTO);os.chmod(PONTO,0o600);S.listen(64);S.settimeout(5)
    def atende(k):
        nome=m=None
        try:
            while b:=recebe(k,CAB.size):
                n,w,h,W,H,nf,tam,_,bloom,expo=CAB.unpack(b);q=recebe(k,tam).decode()
                if q!=nome:
                    with open(q,'r+b') as f: m=mmap.mmap(f.fileno(),0)
                    nome=q
                try:
                    p,fi,t,c,e,o=partes(m,n,nf,W,H)
                    with trava: t0=time.perf_counter();M.desenha(t,c,e,p,fi,w,h,W,H,bloom,expo,o);vivos[2]+=1;vivos[3]+=time.perf_counter()-t0
                    k.sendall(b'\0')
                except Exception as x: print(repr(x),flush=True);k.sendall(b'\1')
        except OSError: pass
        finally:
            k.close()
            with trava: vivos[0]-=1;vivos[1]=time.time()
    while 1:
        try: k,_=S.accept();k.settimeout(None)
        except socket.timeout:
            if not vivos[0] and time.time()-vivos[1]>30: break
            continue
        with trava: vivos[0]+=1
        threading.Thread(target=atende,args=(k,),daemon=True).start()
    os.remove(PONTO);print(f'{vivos[2]} quadros, {1000*vivos[3]/max(1,vivos[2]):.1f} ms cada na placa',flush=True)
class Pede:
    def __init__(s): s.k=s.liga();s.m=None;s.nome=''
    def liga(s):
        def tenta():
            k=socket.socket(socket.AF_UNIX)
            try: k.connect(PONTO);return k
            except OSError: k.close()
        import fcntl,subprocess
        if k:=tenta(): return k
        with open(PONTO+'.trava','w') as f:
            fcntl.flock(f,fcntl.LOCK_EX)   # so um processo abre o servidor; os outros esperam aqui
            if k:=tenta(): return k
            with open(PONTO+'.log','w') as r: p=subprocess.Popen([sys.executable,os.path.abspath(__file__)],stdin=subprocess.DEVNULL,stdout=r,stderr=r,start_new_session=True,close_fds=True)
            for _ in range(600):
                if k:=tenta(): return k
                if p.poll() is not None: break
                time.sleep(.1)
        raise RuntimeError('o servidor da placa nao abriu:\n'+open(PONTO+'.log').read()[-1500:])
    def render(s,T,K,E,par,fires,w,h,W,H,bloom,expo):
        n,nf=len(E),len(fires);tam=4*(PAR+7*nf+13*n)+W*H*3
        if s.m is None or len(s.m)<tam:
            f,novo=tempfile.mkstemp(prefix='motor3d-',dir='/dev/shm');os.ftruncate(f,int(tam*1.4));s.solta();s.m=mmap.mmap(f,0);os.close(f);s.nome=novo
        p,fi,t,c,e,o=partes(s.m,n,nf,W,H);p[:]=par;fi[:]=fires;t[:]=T.ravel();c[:]=K.ravel();e[:]=E.ravel();q=s.nome.encode();s.k.sendall(CAB.pack(n,w,h,W,H,nf,len(q),0,bloom,expo)+q)
        if recebe(s.k,1)!=b'\0': raise RuntimeError('a placa nao desenhou o quadro; motivo em '+PONTO+'.log')
        return o.reshape(H,W,3).copy()
    def solta(s):
        if s.nome and os.path.exists(s.nome): os.remove(s.nome)
_p=None
def render(*a):
    global _p
    if _p is None or _p.pid!=os.getpid(): import atexit;_p=Pede();_p.pid=os.getpid();atexit.register(_p.solta)
    return _p.render(*a)
if __name__=='__main__': serve()
