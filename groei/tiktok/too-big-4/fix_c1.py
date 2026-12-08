# Versie 2 (keuring Daan #1200, Moet C1): de ondertitel van 4,5 tot 9 s liep van rand tot rand en viel op TikTok onder de knoppen.
# De ruwe opname staat niet in de repo, dus legt dit een nieuwe balk met dezelfde tekst in drie regels over de oude film,
# precies in het venster van de oude regel (beeld 135 tot 268, gemeten in de film). Minstens 150 px vrij links en rechts.
import subprocess, os
from PIL import Image, ImageDraw, ImageFont
B = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
os.makedirs('tekst', exist_ok=True)
im = Image.new('RGBA', (1080, 1920), (0,0,0,0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(B, 74)
txt = "6 parts.\nEvery part fits\nan 18 cm bed."
bb = d.multiline_textbbox((0,0), txt, font=f, align='center', spacing=14); w, h = bb[2]-bb[0], bb[3]-bb[1]
assert w <= 1080 - 2*150, w
top = 1340; d.rectangle((0, top, 1080, top + h + 100), fill=(19,33,58,255))   # dekt de oude balk (1374 tot 1639) helemaal
assert top <= 1374 and top + h + 100 >= 1639
d.multiline_text(((1080-w)//2, top + 44 - bb[1]), txt, font=f, fill='white', align='center', spacing=14)
im.save('tekst/sub2-v2.png'); print('tekstbreedte', w, 'balk', top, top+h+100)
src = 'film-stil-v1.mp4'   # haal hem terug met: git show 73e5089:groei/tiktok/too-big-4/film-stil.mp4 > film-stil-v1.mp4
if not os.path.exists(src): os.rename('film-stil.mp4', src)
# Beeld voor beeld, zodat het venster exact klopt (beeld 135 tot en met 268 tellend vanaf 0; daarbuiten blijft alles gelijk).
import tempfile, glob
tmp = tempfile.mkdtemp()
subprocess.run(['ffmpeg','-v','error','-i',src,'-vsync','0',f'{tmp}/%04d.png'], check=True)
over = Image.open('tekst/sub2-v2.png')
for n in range(135, 269):
    p = f'{tmp}/{n+1:04d}.png'; fr = Image.open(p).convert('RGBA'); fr.alpha_composite(over); fr.convert('RGB').save(p)
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',f'{tmp}/%04d.png','-an','-c:v','libx264','-preset','veryfast',
  '-crf','16','-pix_fmt','yuv420p','-movflags','+faststart','film-stil.mp4'], check=True)
# eerste-beeld.png blijft gelijk (beeld 1 verandert niet, blinde test hoeft niet opnieuw, Daan #1200)
