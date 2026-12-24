from PIL import Image,ImageDraw,ImageFont
F='/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf'; import os
F=F if os.path.exists(F) else '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
f=lambda s:ImageFont.truetype(F,s)
def tekst(im,t,x,y,s,c='white',a='mm'):
    ImageDraw.Draw(im).text((x,y),t,font=f(s),fill=c,anchor=a,stroke_width=max(2,s//14),stroke_fill=(20,14,24))
def bew(im,n): im.save(f'beeld/{n}.jpg',quality=92,subsampling=0)
g=Image.open('still/groep_0118.jpg').convert('RGB'); tekst(g,'Your props. Now they bite.',960,968,104); bew(g,'1-negen-voorwerpen')
s=Image.new('RGB',(1920,1080))
a,b=[Image.open(f'still/kist_00{q}.jpg').convert('RGB') for q in ('00','86')]
def helft(i,cx,w):
    h=int(w*1080/960); y=max(0,min(720-h,(720-h)//2)); return i.crop((cx-w//2,y,cx-w//2+w,y+h)).resize((960,1080),Image.LANCZOS)
s.paste(helft(a,610,600),(0,0)); s.paste(helft(b,640,600),(960,0)); ImageDraw.Draw(s).rectangle((956,0,964,1080),fill=(20,14,24))
tekst(s,'Your prop',480,990,88); tekst(s,'One click later',1440,990,88); bew(s,'2-kist-voor-na')
if os.path.exists('film/wissel_0090.jpg'):
    s=Image.new('RGB',(1920,1080))
    for k in range(6): s.paste(Image.open(f'film/wissel_{k*16+8:04d}.jpg').convert('RGB').crop((160,20,1120,560)).resize((640,360),Image.LANCZOS),(640*(k%3),360*(k//3)+(180 if False else 0)))
    s=s.crop((0,0,1920,720)); t=Image.new('RGB',(1920,1080),(27,22,32)); t.paste(s,(0,0)); tekst(t,'One chest, six monsters',960,900,96); bew(t,'3-zes-varianten')
t=Image.new('RGB',(1920,1080),(27,22,32))
for k,n in enumerate(('Disguise','Wake','Idle','Hop','Chomp','Hurt','Hide','Death')):
    x,y=480*(k%4),(k//4)*420; t.paste(Image.open(f'still/c_{n}.jpg').convert('RGB').resize((480,360),Image.LANCZOS),(x,y)); tekst(t,n,x+240,y+388,40)
tekst(t,'8 moves in every file. GLB and FBX',960,955,76); bew(t,'4-acht-clips')

import glob
q='/tmp/gf/f00000095.png'
if os.path.exists(q):
    t=Image.open(q).convert('RGB').resize((1920,1080)); tekst(t,'Opens in Godot. Bones, colors, moves.',960,985,84); bew(t,'6-godot')
