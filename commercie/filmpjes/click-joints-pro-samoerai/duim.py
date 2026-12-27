from PIL import Image,ImageDraw,ImageFont
W,H=1920,1080
im=Image.new('RGB',(1,H))
for y in range(H):
    t=y/H; a,b=((14,18,27),(66,82,112)) ; im.putpixel((0,y),tuple(round(p+(q-p)*t**.8) for p,q in zip(a,b)))
im=im.resize((W,H))
e=Image.open('../los/0150.png'); h=Image.open('../los/0330.png'); print(e.size,e.getbbox(),h.getbbox())
def zet(s,hoog,x,y,onder=None):
    s=s.crop(s.getbbox())
    if onder: s=s.crop((0,0,s.width,int(s.height*onder)))
    k=hoog/s.height; s=s.resize((round(s.width*k),hoog),Image.LANCZOS); im.paste(s,(x,y),s); return x+s.width
a=zet(e,1010,560,35); print(a); print(zet(h,1230,1200,20))
d=ImageDraw.Draw(im); P='/usr/share/fonts/opentype/inter/Inter-Black.otf'
for y,t,g,c in((90,'9',330,(62,211,232)),(430,'MOVING',135,'white'),(575,'JOINTS',135,'white')): d.text((50,y),t,font=ImageFont.truetype(P,g),fill=c,stroke_width=9,stroke_fill=(11,14,20))
im.resize((1280,720),Image.LANCZOS).save('duim.jpg',quality=92)
