import numpy as np,ctypes,cv2,math,os,sys
_d=os.path.dirname(os.path.abspath(__file__))
def compila(c=_d+'/r.c',so=_d+'/r.so'):
    """compila r.c se o r.so falta ou se r.c mudou. O r.so so troca depois de pronto: outro processo nunca abre um arquivo pela metade"""
    if os.path.exists(so) and os.path.getmtime(c)<=os.path.getmtime(so): return so
    import subprocess;tmp=f'{so}.{os.getpid()}'
    try: r=subprocess.run(['gcc','-O3','-march=native','-ffast-math','-fopenmp','-shared','-fPIC',c,'-o',tmp,'-lm'],capture_output=True,text=True)
    except FileNotFoundError: raise SystemExit('o motor 3D precisa do gcc (no Ubuntu: apt install gcc)')
    if r.returncode: raise SystemExit('r.c nao compilou:\n'+r.stderr)
    os.replace(tmp,so);return so
lib=ctypes.CDLL(compila());lib.acaba.restype=None
if os.environ.get('OMP_NUM_THREADS','').isdigit(): cv2.setNumThreads(int(os.environ['OMP_NUM_THREADS']))   # no render, um nucleo por processo tambem no OpenCV
MOTOR=os.environ.get('MOTOR3D','')   # vazio: placa de video (gpu.py e r.cu) e, se ela faltar ou falhar, processador (r.c). 'cpu': so processador. 'gpu': so placa, com erro se falhar
def _escolhe():
    if MOTOR in('gpu','cpu'): return MOTOR=='gpu'
    import gpu;f=gpu.falta()
    if f: print(f'motor 3D: desenhando no processador, o de reserva ({f})',file=sys.stderr,flush=True)
    return not f
GPU=_escolhe()
def _na_placa(*a):
    """desenha na placa; se ela falhar no meio, avisa e este processo segue no processador"""
    global GPU
    import gpu
    try: return gpu.render(*a)
    except Exception as e:
        if MOTOR=='gpu': raise
        GPU=False;print(f'motor 3D: a placa falhou, seguindo no processador ({str(e).strip()[-300:]})',file=sys.stderr,flush=True)
def fp(a): return a.ctypes.data_as(ctypes.POINTER(ctypes.c_float))
A=lambda x:np.ascontiguousarray(x,dtype=np.float32)
def srgb(h):
    h=h.lstrip('#');return (np.array([int(h[i:i+2],16) for i in(0,2,4)])/255.)**2.2
def render(T,C,E,W,H,eye,at,fov,sun=(.45,.75,.5),sunc=(.9,.85,.8,.25),amb=((.10,.08,.10),(.28,.28,.36)),fires=(),fog=((.02,.015,.02),.001,(.02,.02,.03),.6),ext=16,cen=(0,4,0),ss=2,bloom=.5,expo=1.):
    eye=np.array(eye,float);f=np.array(at,float)-eye;f/=np.linalg.norm(f);r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f)
    w,h=int(W*ss),int(H*ss);fl=h/2/math.tan(math.radians(fov)/2)
    cam=A(np.concatenate([eye,r,u,f,[fl]]));L=np.array(sun,float);L/=np.linalg.norm(L)
    fr=A(np.array(fires).reshape(-1,7) if len(fires) else np.zeros((1,7)))
    T,C,E=A(T),A(C),A(E)
    a=[A(np.concatenate([L,[ext],cen])),A(sunc),A(np.array(amb).ravel()),A([*fog[0],fog[1],*fog[2],0,fog[3]])]
    if GPU and ss>=1 and W>=4 and H>=4 and len(E):
        o=_na_placa(T,C,E,np.concatenate([cam,*a]),fr[:len(fires)],w,h,W,H,bloom,expo)
        if o is not None: return o
    out=np.empty((h,w,3),np.float32)
    if lib.render(fp(T),fp(C),fp(E),len(E),w,h,fp(cam),fp(a[0]),fp(a[1]),fp(a[2]),fp(fr),len(fires),fp(a[3]),fp(out)): raise MemoryError(f'faltou memoria para desenhar {w}x{h}')
    o=b=cv2.resize(out,(W,H),interpolation=cv2.INTER_AREA) if ss>1 else out
    if bloom:
        q=cv2.resize(np.maximum(o-.75,0),(W//4,H//4),interpolation=cv2.INTER_AREA)
        b=cv2.resize(cv2.GaussianBlur(q,(0,0),W/160)+.7*cv2.GaussianBlur(q,(0,0),W/45),(W,H))
    im=np.empty((H,W,3),np.uint8);lib.acaba(fp(o),fp(b),ctypes.c_long(o.size),ctypes.c_float(bloom),ctypes.c_float(expo),im.ctypes.data_as(ctypes.c_void_p));return im
