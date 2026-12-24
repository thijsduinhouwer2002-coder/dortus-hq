# Zes winkelbeelden van 2400 bij 1200 (Superhive wil precies 2:1)
from PIL import Image,ImageDraw,ImageFont
import os
F='/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf'; f=lambda s:ImageFont.truetype(F,s); D=(27,22,32); W,H=2400,1200
os.makedirs('beeld2',exist_ok=True)
def tekst(im,t,x,y,s,a='mm'): ImageDraw.Draw(im).text((x,y),t,font=f(s),fill='white',anchor=a,stroke_width=max(2,s//14),stroke_fill=(20,14,24))
def op(p,w=None,h=None):
    im=Image.open(p).convert('RGB'); return im.resize((w,h),Image.LANCZOS) if w else im
def bew(im,n): assert im.size==(W,H); im.save(f'beeld2/{n}.jpg',quality=92,subsampling=0)
def merk(im,t,x,y,s):
    d=ImageDraw.Draw(im); w=d.textlength(t,font=f(s)); d.rounded_rectangle((x,y,x+w+s*1.3,y+s*1.75),s*.45,fill=(232,125,13)); d.text((x+s*.65,y+s*.88),t,font=f(s),fill='white',anchor='lm')
g=op('still2/groep_0118.jpg'); tekst(g,'Your props. Now they bite.',1200,1092,124); merk(g,'Blender add-on',56,52,58); bew(g,'1-hoofdbeeld')
s=Image.new('RGB',(W,H),D); s.paste(op('still2/voorna_0000.jpg'),(0,0)); s.paste(op('still2/voorna_0018.jpg'),(1200,0)); ImageDraw.Draw(s).rectangle((1195,0,1205,H),fill=D)
tekst(s,'Your prop',600,1090,104); tekst(s,'One click later',1800,1090,104); bew(s,'2-voor-na')
s=Image.new('RGB',(W,H),D)
for k,q in enumerate((8,24,40,62,72,88)): s.paste(op(f'still2/wissel_{q:04d}.jpg'),(800*(k%3),520*(k//3)))
tekst(s,'One chest, six monsters',1200,1120,96); bew(s,'3-zes-varianten')
s=Image.new('RGB',(W,H),D)
for k,n in enumerate(('Disguise','Wake','Idle','Hop','Chomp','Hurt','Hide','Death')):
    s.paste(op(f'still2/c_{n}.jpg'),(600*(k%4),530*(k//4))); tekst(s,n,600*(k%4)+300,530*(k//4)+462,54)
tekst(s,'8 moves in every file. GLB and FBX',1200,1125,84); bew(s,'4-acht-clips')
if os.path.exists('/tmp/art/2-na.jpg') and op('/tmp/art/2-na.jpg').size==(W,H): bew(op('/tmp/art/2-na.jpg'),'5-paneel')
if os.path.exists('still2/spel.png'):
    s=op('still2/spel.png'); tekst(s,'Here it chases you in Godot.',1200,1095,92); bew(s,'6-godot')
