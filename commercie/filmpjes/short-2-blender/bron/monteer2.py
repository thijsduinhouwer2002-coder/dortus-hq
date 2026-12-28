"""Short 2: real Blender recording between two 3D shots. 24 fps, 1080x1920."""
import json,subprocess,sys,os,numpy as np,soundfile as sf
from PIL import Image,ImageDraw,ImageFont
G3,G4,H='/tmp/w/out/g3/','/tmp/w/out/g4/','/tmp/w/out/H/'; N=282; W,Hh=1080,1920
F='/mnt/project-files/riddervideo/lang/font.ttf'; f1=ImageFont.truetype(F,86); k=ImageFont.truetype(F,40)
e=lambda t:max(0,min(1,t))**2*(3-2*max(0,min(1,t)))
C=[(0,33,"DON'T PRINT|FIGURES LIKE THIS",(235,45,40),146),(33,60,"PRINT THEM|LIKE THIS",(20,150,60),146),(60,104,"YOUR RIGGED|CHARACTER",(200,90,0),177),
   (104,132,"ONE CLICK",(25,105,215),1010),(132,157,"JOINTS ADDED",(110,45,195),1150),(157,199,"10 PARTS",(110,45,195),177),(199,223,"PRINT + PAINT",(25,105,215),177),(223,999,"POSE IT",(20,150,60),177)]
L=[]
for a,b,t,c,y in C:
    im=Image.new('RGBA',(W,Hh)); d=ImageDraw.Draw(im)
    for r in t.split('|'):
        w=d.textlength(r,font=f1); assert w<900,(r,w); d.rounded_rectangle((W/2-w/2-30,y,W/2+w/2+30,y+112),21,fill=c+(255,)); d.text((W/2,y+54),r,font=f1,fill='white',anchor='mm'); y+=119
    L.append((a,b,im))
def label(im,t,y=1290):
    d=ImageDraw.Draw(im); d.text((40,y),t,font=k,fill='white',stroke_width=3,stroke_fill=(20,20,30),anchor='lm')
def pijl(im,x,y,s=1.0):
    p=[(0,0),(0,46),(11,36),(19,54),(27,50),(19,33),(34,33)]; ImageDraw.Draw(im).polygon([(x+a*1.5*s,y+b*1.5*s) for a,b in p],fill='white',outline=(0,0,0),width=4)
cache={}
def lees(p):
    if p not in cache: cache.clear(); cache[p]=Image.open(p).convert('RGB').resize((W,Hh),Image.LANCZOS)
    return cache[p]
def zoom(im,z,cx,cy):
    w,h=W/z,Hh/z; x=min(max(cx-w/2,0),W-w); y=min(max(cy-h/2,0),Hh-h); return im.resize((W,Hh),Image.BICUBIC,box=(x,y,x+w,y+h)),x,y
KN=(815,385)  # Figure from rig button
def beeld(i):
    if i<60 or i>=199:
        im=lees(H+f'{i:03d}.jpg').copy(); label(im,'3D render'); return im
    if i<104:
        j=i-60; return lees(G3+(f'a{j+2:02d}' if j<22 else f'b{j-22:02d}')+'.jpg').copy()
    if i<132:
        j=i-104; src=G3+(f'c{j:02d}' if j<12 else 'd0' if j<20 else 'd1' if j<23 else 'd2')+'.jpg'
        im,x,y=zoom(lees(src),1+.42*e((j-3)/17),700,420); z=1+.42*e((j-3)/17); u=e((j-8)/11)
        px,py=560+(KN[0]-560)*u,1000+(KN[1]-1000)*u
        if j>=6: pijl(im,(px-x)*z,(py-y)*z,1.1 if j<23 else .95)
        return im
    if i<157:
        j=i-132; im,x,y=zoom(lees(G4+'e_los.jpg'),1.42-.42*e(j/12),500 if j else 700,560); label(im,'4 min of calculating cut',1330); return im
    return lees(G4+f'f{min(43,int((i-157)*1.05)):02d}.jpg').copy()
if __name__=='__main__':
    if len(sys.argv)>1:
        for i in map(int,sys.argv[1].split(',')):
            im=beeld(i); [im.paste(l,(0,0),l) for a,b,l in L if a<=i<b]; im.save(f'/tmp/w/out/p{i:03d}.jpg')
        sys.exit()
    sr=24000; n=int(sr*N/24); st,_=sf.read('/tmp/w/out/stem.wav'); m=np.zeros(n); m[:min(n,len(st))]=st[:n]
    rng=np.random.default_rng(1); fx=np.zeros(n+sr)
    def plak(fr,x,v): q=int(fr/24*sr); fx[q:q+len(x)]+=x*v
    def tik(fq,d=.09): t=np.arange(int(d*sr))/sr; return np.sin(2*np.pi*fq*t*(1-.8*t))*np.exp(-t*45)
    def krak(): t=np.arange(int(.12*sr))/sr; return rng.normal(size=len(t))*np.exp(-t*60)
    def woesj(d=.35): t=np.linspace(0,1,int(d*sr)); x=np.convolve(rng.normal(size=len(t)),np.ones(14)/14,'same'); return x*np.sin(np.pi*t)**2
    for fr in(1,8): plak(fr,krak(),.22)
    plak(32,woesj(.25),.5); plak(127,tik(1500,.03),.6); plak(132,tik(620),.35); plak(158,woesj(.9),.4)
    for fr in(199,223,247): plak(fr,woesj(.3),.35)
    m=np.tanh((m+fx[:n])*1.05); m*=.9/abs(m).max(); sf.write('/tmp/w/out/geluid2.wav',m,sr)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-i','/tmp/w/out/geluid2.wav','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-movflags','+faststart','-shortest','/tmp/w/out/short2.mp4'],stdin=subprocess.PIPE)
    for i in range(N):
        im=beeld(i)
        for a,b,l in L:
            if a<=i<b: im.paste(l,(0,0),l)
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()
