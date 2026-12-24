"""achtergrond onder een ruw beeld: python onder.py in.png uit.jpg"""
import sys
from PIL import Image,ImageDraw
def grond(w,h):
    k=Image.new('RGB',(w//8,h//8));p=k.load()
    for y in range(k.height):
        for x in range(k.width):
            u=(x/k.width-.5)*1.25;v=(y/k.height-.42)*1.1;t=min(1,(u*u+v*v)**.5*1.45);t=t*t*(3-2*t)
            p[x,y]=tuple(round(a+(b-a)*t) for a,b in zip((150,170,214),(38,48,84)))
    return k.resize((w,h),Image.BICUBIC)
def zet(i,o,g=None):
    a=Image.open(i).convert('RGBA');g=(g or grond(*a.size)).copy();g.paste(a,(0,0),a);g.save(o,quality=94,subsampling=0)
if __name__=='__main__':zet(*sys.argv[1:3])
