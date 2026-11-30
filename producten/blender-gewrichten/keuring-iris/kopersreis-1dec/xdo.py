import sys,time
from Xlib import X, display
from Xlib.ext import xtest
d=display.Display(); a=sys.argv[1:]; i=0
KEYS={'ctrl':'Control_L','Escape':'Escape'}
from Xlib import XK
def kc(n): return d.keysym_to_keycode(XK.string_to_keysym(KEYS.get(n,n)))
while i<len(a):
  c=a[i]
  if c=='mousemove': d.screen().root.warp_pointer(int(a[i+1]),int(a[i+2])); i+=3
  elif c=='click': b=int(a[i+1]); xtest.fake_input(d,X.ButtonPress,b); d.sync(); xtest.fake_input(d,X.ButtonRelease,b); i+=2
  elif c=='keydown': xtest.fake_input(d,X.KeyPress,kc(a[i+1])); i+=2
  elif c=='keyup': xtest.fake_input(d,X.KeyRelease,kc(a[i+1])); i+=2
  elif c=='key': k=kc(a[i+1]); xtest.fake_input(d,X.KeyPress,k); xtest.fake_input(d,X.KeyRelease,k); i+=2
  else: i+=1
  d.sync()
