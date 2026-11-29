import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
FONT="/home/claude/dortus-hq/commercie/filmpjes/regisseur-31/fonts/Poppins-ExtraBold.ttf"
naam, uit = sys.argv[1], sys.argv[2]
bg=Image.open("laatste.png").convert("RGB").filter(ImageFilter.GaussianBlur(22))
bg=Image.blend(bg, Image.new("RGB",bg.size,(14,16,20)), 0.62)
d=ImageDraw.Draw(bg); W,H=bg.size
def mid(t,f,y,fill):
    w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=fill)
f1=ImageFont.truetype(FONT,178)
while d.textlength(naam,font=f1)>W-2*126: f1=ImageFont.truetype(FONT,f1.size-6)
mid(naam,f1,640,(255,255,255))
mid("add-on for Blender",ImageFont.truetype(FONT,70),640+f1.size+30,(205,212,222))
# pil
f3=ImageFont.truetype(FONT,62); t="link in related video"
tw=d.textlength(t,font=f3); px,py=(W-tw)/2,1130
d.rounded_rectangle([px-44,py-22,px+tw+44,py+92],radius=40,fill=(255,196,40))
d.text((px,py),t,font=f3,fill=(20,20,24))
# pijl naar linksonder, waar YouTube de gerelateerde video toont
import math
x0,y0,x1,y1=W/2-40,1265,250,1450
d.line([(x0,y0),(x1,y1)],fill=(255,196,40),width=16)
a=math.atan2(y1-y0,x1-x0); L=58
for s in (-0.5,0.5):
    pass
p=[(x1+12*math.cos(a),y1+12*math.sin(a)),(x1-L*math.cos(a-0.45),y1-L*math.sin(a-0.45)),(x1-L*math.cos(a+0.45),y1-L*math.sin(a+0.45))]
d.polygon(p,fill=(255,196,40))
bg.save(uit)
