import numpy as np,ctypes,cv2,math,os
_d=os.path.dirname(os.path.abspath(__file__))
if not os.path.exists(_d+'/r.so') or os.path.getmtime(_d+'/r.c')>os.path.getmtime(_d+'/r.so'):   # tambem recompila quando r.c muda
    import subprocess;subprocess.run(['gcc','-O3','-march=native','-ffast-math','-fopenmp','-shared','-fPIC',_d+'/r.c','-o',_d+'/r.so','-lm'],check=True)
lib=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'r.so'))
def fp(a): return a.ctypes.data_as(ctypes.POINTER(ctypes.c_float))
A=lambda x:np.ascontiguousarray(x,dtype=np.float32)
def srgb(h):
    h=h.lstrip('#');return (np.array([int(h[i:i+2],16) for i in(0,2,4)])/255.)**2.2
def render(T,C,E,W,H,eye,at,fov,sun=(.45,.75,.5),sunc=(.9,.85,.8,.25),amb=((.10,.08,.10),(.28,.28,.36)),fires=(),fog=((.02,.015,.02),.001,(.02,.02,.03),.6),ext=16,cen=(0,4,0),ss=2,bloom=.5,expo=1.):
    eye=np.array(eye,float);f=np.array(at,float)-eye;f/=np.linalg.norm(f);r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f)
    w,h=int(W*ss),int(H*ss);fl=h/2/math.tan(math.radians(fov)/2)
    cam=A(np.concatenate([eye,r,u,f,[fl]]));L=np.array(sun,float);L/=np.linalg.norm(L)
    out=np.zeros((h,w,3),np.float32);fr=A(np.array(fires).reshape(-1,7) if len(fires) else np.zeros((1,7)))
    T,C,E=A(T),A(C),A(E)
    a=[A(np.concatenate([L,[ext],cen])),A(sunc),A(np.array(amb).ravel()),A([*fog[0],fog[1],*fog[2],0,fog[3]])]
    lib.render(fp(T),fp(C),fp(E),len(E),w,h,fp(cam),fp(a[0]),fp(a[1]),fp(a[2]),fp(fr),len(fires),fp(a[3]),fp(out))
    o=cv2.resize(out,(W,H),interpolation=cv2.INTER_AREA) if ss>1 else out
    if bloom:
        q=cv2.resize(np.maximum(o-.75,0),(W//4,H//4),interpolation=cv2.INTER_AREA)
        b=cv2.GaussianBlur(q,(0,0),W/160)+.7*cv2.GaussianBlur(q,(0,0),W/45);o=o+bloom*cv2.resize(b,(W,H))
    o=o*expo;o=o*(1+o*.12)/(1+o*.45)
    return (np.clip(o,0,1)**(1/2.2)*255+.5).astype(np.uint8)
