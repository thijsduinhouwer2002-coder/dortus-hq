# Will it fit Part 4, versie 2 (Lotte #1254): nieuwe opening van 1,5 s uit opening.mjs (echte kijker van de knipper, 1080x874,
# zijaanzicht, geen muispijl, alleen 1,15 keer bijgesneden), daarna de rest van film-stil.mp4 van versie 1 vanaf 1,5 s, ongewijzigd.
# Gebruik: node opening.mjs (N=46 STAP=1.5 UIT=0) en dan python3 maak_opening.py. Schrijft film-stil.mp4 en eerste-beeld.png.
import subprocess, os, glob, shutil
from PIL import Image, ImageDraw, ImageFont
os.makedirs('tekst/open', exist_ok=True)
B = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
HOOK = 1.5
OUD = 'rauw/film-v1.mp4'
if not os.path.exists(OUD): shutil.copy('film-stil.mp4', OUD)
# 1. beelden: bijsnijden rond de olifant (zit iets links van het midden), op de achtergrond van versie 1
bg0 = Image.new('RGB', (1080, 1920), (236, 238, 244))
BRON = os.environ.get('BRON', 'rauw/open4')   # rauw/open4 = toon_delen.mjs (versie 4), rauw/open = opening.mjs (versie 3)
fr = sorted(glob.glob(BRON + '/f*.png'))[:45]
for i, f in enumerate(fr):
    im = Image.open(f).convert('RGB'); w, h = 940, 761; cx, cy = 515, 450
    if BRON == 'rauw/open': im = im.crop((cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2)).resize((1080, 874), Image.LANCZOS)
    b = bg0.copy(); b.paste(im, (0, 1380 - im.size[1]) if BRON != 'rauw/open' else (0, 380)); b.save(f'tekst/open/{i:03d}.png')
# 2. teksten zoals versie 1: gele vraag, PART 4, band "Free, in your browser"
im = Image.new('RGBA', (1080, 1920), (0,0,0,0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(B, 74)
txt = "Will it fit your printer?"; bb = d.textbbox((0,0), txt, font=f); w, h = bb[2]-bb[0], bb[3]-bb[1]; x, y = (1080-w)//2, 58
d.rounded_rectangle((x-30, y-26, x+w+30, y+h+34), 26, fill=(255,214,10,245)); d.text((x, y-bb[1]), txt, font=f, fill=(19,33,58))
g = ImageFont.truetype(B, 64); tx = "Free, in your browser"; bb = d.textbbox((0,0), tx, font=g); w2, h2 = bb[2]-bb[0], bb[3]-bb[1]; cy = 1450
d.rectangle((0, cy-h2//2-36, 1080, cy+h2//2+46), fill=(19,33,58,250)); d.text(((1080-w2)//2, cy-h2//2-bb[1]), tx, font=g, fill='white')
f = ImageFont.truetype(B, 50); d.rounded_rectangle((790, 190, 1010, 266), 22, fill=(88,71,212,255)); d.text((900, 228), "PART 4", font=f, fill='white', anchor='mm')
if BRON != 'rauw/open':
    s = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', 44); lb = "The 4 parts + 12 pins it makes"
    d.text((540, 340), lb, font=s, fill=(19,33,58), anchor='mm')
im.save('tekst/hook2.png')
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i','tekst/open/%03d.png','-i','tekst/hook2.png',
  '-filter_complex','[0:v][1:v]overlay=0:0,format=yuv420p,setsar=1[u]','-map','[u]','-t',str(HOOK),'-r','30',
  '-c:v','libx264','-preset','veryfast','-crf','16','tekst/hook2.mp4'], check=True)
# 3. aan elkaar: nieuwe opening plus versie 1 vanaf 1,5 s
subprocess.run(['ffmpeg','-v','error','-y','-i','tekst/hook2.mp4','-i',OUD,'-filter_complex',
  f'[1:v]trim=start={HOOK},setpts=PTS-STARTPTS,setsar=1[r];[0:v][r]concat=n=2:v=1:a=0[uit]','-map','[uit]','-an','-r','30',
  '-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart','film-stil.mp4'], check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','film-stil.mp4','-frames:v','1','eerste-beeld.png'], check=True)
print('klaar')
