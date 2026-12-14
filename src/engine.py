"""Compile the original dispatch probe into an ephemeral directory on demand."""
import ctypes as c
from pathlib import Path
import subprocess
import tempfile
from functools import lru_cache
import numpy as np
P=np.array([0.08333333333333333, 0.25, 0.07, 0.93, 0.97, 3e-05, 1], float)
ARMS=dict(FIX=('fixed',0,1,4,0),SAT=('sat',0,1,4,0),MIX=('sat',1,1,4,0),MIX_1B=('sat',1,0,1,0),
          MIX_AB=('sat',1,1,1,0),MIX_4B=('sat',1,0,4,0),MIX_TOP=('sat',1,1,4,1))

@lru_cache(maxsize=1)
def kernel():
    src = Path(__file__).with_name('dispatch_w8.c')
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)/'probe.so'
        subprocess.run(['cc','-std=c11','-O2','-fPIC','-shared',str(src),'-o',str(path),'-lm'],check=True)
        lib = c.CDLL(str(path))
    I,V=c.c_int,c.c_void_p
    lib.probe.argtypes=[V,I,V,V,V,V,V,I]
    lib.probe.restype=None
    return lib

def probe(G,x,m,p=P,adv=True):
    n=len(x);g=np.ascontiguousarray(G,float);z=np.zeros(22);t=np.zeros((n,16))
    assert x.shape==(n,8) and m.shape==(n,5) and g.shape==(25,) and p.shape==(7,) and m.dtype==np.uint16
    assert all(v.flags.c_contiguous for v in (m,x,p)) and x.dtype==p.dtype==np.float64
    if not (0 <= g[7] <= 12 and g[17] in (1,2,4) and 0 < n <= 1000000):
        raise ValueError("out-of-domain genome or trace")
    kernel().probe(g.ctypes.data,n,*[v.ctypes.data for v in (x,m,p,z,t)],int(adv))
    assert z[14]<1e-9 and np.isfinite(z).all()
    return t,z
