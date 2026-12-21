"""Stilstaand beeld uit het bestaande testbeeld f000: nekkogel buiten beeld, 'Render' naar de balk. Alleen Pillow, geen nieuwe render."""
from scene import bg
from laag import font,W,H
from PIL import Image,ImageDraw
import numpy as np
S=2
def bar(im):
    a=np.zeros((H*S,W*S,4),np.uint8);a[...,:3]=(15,15,30);k=np.clip((np.arange(H*S)/S-478)/50,0,1);a[...,3]=((k*k*(3-2*k))*255)[:,None]
    o=Image.fromarray(a);d=ImageDraw.Draw(o);d.rectangle([W*S//2-2,0,W*S//2+1,H*S],fill=(17,17,33,255))
    b=font('bricolage-grotesque',68*S,800);g=font('bricolage-grotesque',58*S,700)
    for x,p,q in((44,'Hinge knee','0 to 135°'),(684,'Ball shoulder','20° every way')):
        d.text((x*S,609*S),p,font=b,fill=(255,250,240),anchor='ls');d.text((x*S,676*S),q,font=g,fill=(255,179,59),anchor='ls')
    d.text((1248*S,676*S),'Render',font=font('inter',36*S,500),fill=(214,206,240),anchor='rs')
    im=im.convert('RGBA');im.alpha_composite(o.resize((W,H),Image.LANCZOS));return im.convert('RGB')
src=np.asarray(Image.open('testbeeld-los.png').convert('RGB')).copy();B=np.uint8(bg())
src[25:75,1115:1255]=B[25:75,1115:1255]
im=Image.fromarray(src);r=im.crop((641,0,1280,720)).crop((38,0,639,677)).resize((640,721),Image.LANCZOS).crop((0,0,640,720))
im.paste(r,(640,0));im=bar(im);im.save('Detail.png')
c=Image.new('RGB',(1280+20,720+20+260),'white');c.paste(im,(10,10))
for w,x in((390,10),(320,420)): c.paste(im.resize((w,w*9//16),Image.LANCZOS),(x,740))
cl=Image.open('conc/pzicqk6vp8tfimzqkzg2ef72jemg').convert('RGB');c.paste(cl.resize((390,219)),(780,740));c.save('kijk.png')
