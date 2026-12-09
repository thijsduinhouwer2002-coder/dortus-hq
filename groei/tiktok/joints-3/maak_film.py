# Joints you can print? Part 3 (#1258): badeend 'Rubber Duck Toy' (Plat251, Poly Haven, CC0) waarvan de kop vanaf beeld 1
# naar de kijker draait op de echte bal uit de gewricht-maker, dan de echte tool (klik op de hals, Make joint, delen),
# dan de twee echte STL's van opzij opengesneden: kop los, terug, knikt. Stil, 1080x1920, 30 bps.
# Andere opening dan Part 1 en 2 (keurder #1250): geen geel vlak, witte tekst met rand recht op het beeld.
import subprocess, json, os
os.makedirs('tekst', exist_ok=True)
from PIL import Image, ImageDraw, ImageFont
B = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; S = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
w = json.load(open('rauw/web.json'))
import glob  # ingezoomde knopbeelden (Lotte #1251) op dezelfde maat als de rest, anders breekt ffmpeg de reeks af
for f in sorted(glob.glob('rauw/web/*.png')):
    im = Image.open(f)
    if im.size != (1000, 1778): im.convert('RGB').resize((1000, 1778), Image.LANCZOS).save(f)
NP, NW, NS, HOOK, DE = 150, w['n'], 210, 1.5, 3.5
tA, tB, tD = NP / 30, NW / 30, NS / 30
def bord(txt, naam, y, maat=68):
    im = Image.new('RGBA', (1080, 1920), (0,0,0,0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(B, maat)
    bb = d.multiline_textbbox((0,0), txt, font=f, align='center', spacing=14); ww, h = bb[2]-bb[0], bb[3]-bb[1]
    x, yy = (1080-ww)//2, y - h//2
    d.rectangle((0, yy-40, 1080, yy+h+52), fill=(19,33,58,255))
    d.multiline_text((x, yy-bb[1]), txt, font=f, fill='white', align='center', spacing=14); im.save(naam)
k1, k2 = tA + w['nKlik'] / 30, tA + w['nMake'] / 30
s0 = tA + tB
subs = [("The head sits\non a ball joint.", HOOK, tA, 300),
        ("Click the neck.", tA, k1, 1400),
        ("Hit Make joint.", k1, k2, 1400),
        ("Ball part +\nsocket part.", k2, s0 + tD * 0.3, 1400),
        ("Cut open:\nthe ball sits\nin the socket.", s0 + tD * 0.3, s0 + tD * 0.56, 1660),
        ("0.20 mm clearance.\nRoom to tilt\n30° each way.", s0 + tD * 0.56, s0 + tD, 1660)]
for i, s in enumerate(subs): assert ImageDraw.Draw(Image.new('L',(1,1))).multiline_textbbox((0,0), s[0], font=ImageFont.truetype(B, 68), spacing=14)[2] < 840, s[0]
for i, s in enumerate(subs): bord(s[0], f'tekst/sub{i}.png', y=s[3])
from PIL import ImageFilter
im = Image.new('RGBA', (1080, 1920), (0,0,0,0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(B, 120)
txt = "Can your print\nturn its head?"; bb = d.multiline_textbbox((0,0), txt, font=f, align='center', spacing=12, stroke_width=10)
ww, h = bb[2]-bb[0], bb[3]-bb[1]; x, y = (1080-ww)//2, 230
sch = Image.new('RGBA', im.size, (0,0,0,0)); ImageDraw.Draw(sch).multiline_text((x+6, y-bb[1]+10), txt, font=f, fill=(0,0,0,150), align='center', spacing=12, stroke_width=10, stroke_fill=(0,0,0,150))
im = Image.alpha_composite(im, sch.filter(ImageFilter.GaussianBlur(9))); d = ImageDraw.Draw(im)
d.multiline_text((x, y-bb[1]), txt, font=f, fill='white', align='center', spacing=12, stroke_width=10, stroke_fill=(19,33,58))
im.save('tekst/hook.png')
im = Image.new('RGBA', (1080, 1920), (0,0,0,0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(B, 54)
d.rounded_rectangle((420, 70, 660, 154), 22, fill=(88,71,212,255)); d.text((540, 112), "PART 3", font=f, fill='white', anchor='mm'); im.save('tekst/part.png')
im = Image.new('RGB', (1080, 1920), (19,33,58)); d = ImageDraw.Draw(im)
d.text((540, 640), "Add a ball joint", font=ImageFont.truetype(B, 104), fill='white', anchor='mm')
d.text((540, 775), "free, in your browser", font=ImageFont.truetype(B, 92), fill='white', anchor='mm')
d.rounded_rectangle((90, 930, 990, 1090), 30, fill=(255,214,10))
d.text((540, 1010), "dortus.com/tools/joint", font=ImageFont.truetype(B, 76), fill=(19,33,58), anchor='mm')
d.text((540, 1210), "No Blender. Nothing uploaded.", font=ImageFont.truetype(S, 58), fill=(200,208,230), anchor='mm')
d.text((540, 1330), "Joints you can print? Part 3", font=ImageFont.truetype(S, 46), fill=(150,160,190), anchor='mm')
im.save('tekst/eind.png')
V = 'fps=30,scale=1080:1920:flags=lanczos,format=yuv420p,setsar=1'
inp = ['-framerate', '30', '-i', 'rauw/eend/%03d.png', '-framerate', '30', '-i', 'rauw/web/%03d.png', '-framerate', '30', '-i', 'rauw/snede/%03d.png']
for n in ['hook', 'part'] + [f'sub{i}' for i in range(len(subs))]: inp += ['-loop', '1', '-t', '30', '-i', f'tekst/{n}.png']
inp += ['-loop', '1', '-framerate', '30', '-t', str(DE), '-i', 'tekst/eind.png']
fl = f"[0:v]{V}[A];[1:v]{V}[Bv];[2:v]{V}[D];[A][Bv][D]concat=n=3:v=1:a=0[m0];"
fl += f"[m0][3:v]overlay=0:0:shortest=1:enable='lt(t,{HOOK})'[m1];[m1][4:v]overlay=0:0:shortest=1:enable='lt(t,{HOOK})'[w0];"
cur = 'w0'
for i, s in enumerate(subs):
    fl += f"[{cur}][{5+i}:v]overlay=0:0:shortest=1:enable='between(t,{s[1]:.3f},{s[2]-0.001:.3f})'[w{i+1}];"; cur = f'w{i+1}'
fl += f"[{5+len(subs)}:v]{V}[e];[{cur}]setsar=1[m];[m][e]concat=n=2:v=1:a=0[uit]"
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', fl, '-map', '[uit]', '-an', '-r', '30', '-c:v', 'libx264',
                '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', 'film-stil.mp4'], check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','film-stil.mp4','-frames:v','1','eerste-beeld.png'], check=True)
print('delen (s):', round(tA,2), round(tB,2), round(tD,2), DE, 'totaal', round(tA+tB+tD+DE,2))
