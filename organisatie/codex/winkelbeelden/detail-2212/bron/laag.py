from PIL import Image,ImageDraw,ImageFont
import numpy as np
W,H=1280,720
def font(n,s,w):
    f=ImageFont.truetype(n+'-latin-wght-normal.woff2',s);f.set_variation_by_axes([w]);return f
def overlay(knee,shoulder):
    S=2;im=Image.new('RGBA',(W*S,H*S),(0,0,0,0));a=np.zeros((H*S,W*S,4),np.uint8);a[...,:3]=(15,15,30)
    y=np.arange(H*S)/S;k=np.clip((y-478)/50,0,1);k=k*k*(3-2*k)*1.0;a[...,3]=(k*255)[:,None]
    im=Image.fromarray(a);d=ImageDraw.Draw(im)
    d.rectangle([W*S//2-2,0,W*S//2+1,H*S],fill=(17,17,33,255))
    b=font('bricolage-grotesque',68*S,800);g=font('bricolage-grotesque',58*S,700)
    for x,(p,q) in((44,('Hinge knee',knee)),(684,('Ball shoulder',shoulder))):
        d.text((x*S,609*S),p,font=b,fill=(255,250,240),anchor='ls');d.text((x*S,676*S),q,font=g,fill=(255,179,59),anchor='ls')
    d.text((1248*S,676*S),'Render',font=font('inter',36*S,500),fill=(214,206,240),anchor='rs')
    return im.resize((W,H),Image.LANCZOS)
def put(fr,ov): 
    i=Image.fromarray(np.uint8(np.clip(fr,0,255))).convert('RGBA');i.alpha_composite(ov);return i.convert('RGB')
