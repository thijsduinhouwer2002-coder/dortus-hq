"""Start proef_signalen.py en stopt hem boven 300 MB."""
import subprocess, sys, time, ctypes
from ctypes import wintypes
class C(ctypes.Structure):
    _fields_=[("cb",wintypes.DWORD),("f",wintypes.DWORD)]+[(x,ctypes.c_size_t) for x in ("piek","nu","a","b","c","d","pf","ppf")]
G=ctypes.WinDLL("psapi").GetProcessMemoryInfo; G.argtypes=[wintypes.HANDLE,ctypes.POINTER(C),wintypes.DWORD]
for n in sys.argv[1:]:
    p=subprocess.Popen([sys.executable,"-B","-X","utf8","proef_signalen.py",n]); t=time.time(); m=C()
    while p.poll() is None:
        G(int(p._handle),ctypes.byref(m),ctypes.sizeof(m))
        if m.nu>300e6 or time.time()-t>240: p.kill(); print(n,"GESTOPT",m.nu/1e6,time.time()-t); break
        time.sleep(.1)
    print(n,"piek MB",round(m.piek/1e6),"s",round(time.time()-t),flush=True)
