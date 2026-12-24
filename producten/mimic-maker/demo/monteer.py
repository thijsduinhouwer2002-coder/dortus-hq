# Plakt de losse beelden aan elkaar en zet er tekst op. Gebruik: monteer.py <uit.mp4>, of monteer.py proef <beeld> ...
import pathlib,re,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
F=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf',s)
NAAM=re.search(r'NAME = "(.*)"',(pathlib.Path(__file__).parent.parent/'mimic_maker/naam.py').read_text()).group(1)
SCENES=[('kist',140),('groep',216),('wissel',96),('zijkant',90),('slot',96)]
# scene, van, tot, tekst, grootte, hoogte
T=[('kist',4,40,'Just a chest?',78,640),('kist',84,138,'It bites.',88,640),
   ('groep',4,60,'Your own props',74,640),('groep',72,214,'One click. Now they bite.',74,640),
   ('wissel',2,94,'Make each one different',74,640),('zijkant',2,88,'8 moves. Saves as GLB or FBX',70,640),
   ('slot',30,999,NAAM,118,120),('slot',36,999,'for Blender',56,212)]
W,H=1280,720
def laag(t,s,y):
    im=Image.new('RGBA',(W,H)); ImageDraw.Draw(im).text((W//2,y),t,font=F(s),fill='white',anchor='mm',stroke_width=max(2,s//13),stroke_fill=(20,14,24)); b=im.getbbox(); return im.crop(b),b[:2]
L=[(*t[:3],*laag(*t[3:])) for t in T]
def beeld(sc,f):
    im=Image.open(f'film/{sc}_{f:04d}.jpg').convert('RGB')
    for s,a,b,o,p in L:
        if s==sc and a<=f<=b:
            k=min(1,(f-a+1)/5,(b-f+1)/5); im.paste(o.convert('RGB'),p,o.getchannel('A').point(lambda v:int(v*k)))
    return im
if sys.argv[1]=='proef':
    for n in sys.argv[2:]: sc,f=n.split(':'); beeld(sc,int(f)).save(f'/tmp/proef_{sc}_{f}.jpg')
else:
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','slow','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
    for sc,n in SCENES:
        for f in range(n): p.stdin.write(beeld(sc,f).tobytes())
    p.stdin.close(); p.wait()
