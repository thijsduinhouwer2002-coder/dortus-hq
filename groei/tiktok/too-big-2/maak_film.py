# Part 2 (#1161): eigen gedraaide vaas van 40 cm (CC0 Dortus, maak_vaas.py), echte opname van de knipper (Bambu Lab A1 mini, 180 mm),
# opening: hele vaas in de bouwruimte; daarna de 12 echte delen uit elkaar en deel 5 met 4 echte pengaten waar de pennen in schuiven (bewijs.mjs).
# Stil, 1080x1920, 30 bps. Stem van Max (ElevenLabs) komt er later onder.
import subprocess, json, os
os.makedirs('tekst', exist_ok=True)
from PIL import Image, ImageDraw, ImageFont
B = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; S = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
t = dict(json.load(open('rauw/tijden.json')))
HOOK = 1.5
B1, B2 = 1.0, t['klaar'] + 0.9; SN1 = (B2 - B1) / 3.0          # deel B: model erin tot klaar, in 3 s (Daan #1162: korter)
C1, C2, SN2 = t['view'], t['lijst'], (t['lijst'] - t['view']) / 4.5          # deel C: de vier delen in de kijker en de lijst, iets versneld
DB, DC, DD, DE, DF = HOOK, (B2-B1)/SN1, (C2-C1)/SN2, 90/30, 90/30
def bord(txt, naam, y=1480, maat=78):
    im = Image.new('RGBA', (1080, 1920), (0,0,0,0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(B, maat)
    bb = d.multiline_textbbox((0,0), txt, font=f, align='center', spacing=14); w, h = bb[2]-bb[0], bb[3]-bb[1]
    x, yy = (1080-w)//2, y - h//2
    d.rectangle((0, yy-44, 1080, yy+h+56), fill=(19,33,58,255))
    d.multiline_text((x, yy-bb[1]), txt, font=f, fill='white', align='center', spacing=14); im.save(naam)
o = lambda x: HOOK + (x - B1)/SN1
subs = [("A 40 cm vase.\nAn 18 cm printer.", HOOK, o(t['split']) - 0.1, 1500),
        ("Hit Split to fit.", o(t['split']) - 0.1, HOOK + DC, 1500),
        ("12 parts.\nEvery part fits the bed.", HOOK + DC, HOOK + DC + DD, 1500),
        ("12 parts, pulled apart.", HOOK + DC + DD, HOOK + DC + DD + DE, 1640),
        ("Pin holes on the cut faces.\n44 pins in the zip.", HOOK + DC + DD + DE, HOOK + DC + DD + DE + DF, 1560)]
for i, s in enumerate(subs): bord(s[0], f'tekst/sub{i}.png', y=s[3])
im = Image.new('RGBA', (1080, 1920), (0,0,0,0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(B, 112)
txt = "Too big for\nyour printer?"; bb = d.multiline_textbbox((0,0), txt, font=f, align='center', spacing=10)
w, h = bb[2]-bb[0], bb[3]-bb[1]; x, y = (1080-w)//2, 210
d.rounded_rectangle((x-50, y-40, x+w+50, y+h+56), 34, fill=(255,214,10,245))
d.multiline_text((x, y-bb[1]), txt, font=f, fill=(19,33,58), align='center', spacing=10)
# versie 2: labels bij het resultaat (vaas 40 cm in 12 delen, lege bouwruimte 18 cm), posities gemeten in rauw/hook/000.png
g = ImageFont.truetype(B, 60)
for tx, cx, cy in [("40 cm vase,\n12 parts", 300, 1670), ("18 cm\nprinter", 780, 1000)]:
    bb = d.multiline_textbbox((0,0), tx, font=g, align='center', spacing=6); w2, h2 = bb[2]-bb[0], bb[3]-bb[1]
    d.rounded_rectangle((cx-w2//2-28, cy-h2//2-22, cx+w2//2+28, cy+h2//2+30), 22, fill=(19,33,58,235))
    d.multiline_text((cx-w2//2, cy-h2//2-bb[1]), tx, font=g, fill='white', align='center', spacing=6)
im.save('tekst/hook.png')
im = Image.new('RGBA', (1080, 1920), (0,0,0,0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(B, 54)
d.rounded_rectangle((420, 60, 660, 144), 22, fill=(88,71,212,255)); d.text((540, 102), "PART 2", font=f, fill='white', anchor='mm'); im.save('tekst/part.png')
im = Image.new('RGB', (1080, 1920), (19,33,58)); d = ImageDraw.Draw(im)
d.text((540, 640), "Split it free", font=ImageFont.truetype(B, 110), fill='white', anchor='mm')
d.text((540, 780), "in your browser", font=ImageFont.truetype(B, 110), fill='white', anchor='mm')
d.rounded_rectangle((90, 930, 990, 1090), 30, fill=(255,214,10))
d.text((540, 1010), "dortus.com/tools/split", font=ImageFont.truetype(B, 78), fill=(19,33,58), anchor='mm')
d.text((540, 1210), "No Blender. Nothing uploaded.", font=ImageFont.truetype(S, 58), fill=(200,208,230), anchor='mm')
d.text((540, 1330), "Too big for your printer? Part 2", font=ImageFont.truetype(S, 46), fill=(150,160,190), anchor='mm')
im.save('tekst/eind.png')
inp = ['-framerate', '30', '-i', 'rauw/bewijs/%03d.png', '-framerate', '30', '-i', 'rauw/detail/%03d.png', '-i', 'rauw/opname.webm', '-framerate', '30', '-i', 'rauw/hook/%03d.png']
for n in ['hook', 'part', 'sub0', 'sub1', 'sub2', 'sub3', 'sub4']: inp += ['-loop', '1', '-t', '25', '-i', f'tekst/{n}.png']
inp += ['-loop', '1', '-framerate', '30', '-t', '2.6', '-i', 'tekst/eind.png']
V = 'fps=30,scale=1080:1920:flags=lanczos,format=yuv420p,setsar=1'
fl = f"[3:v]setpts=PTS-STARTPTS,{V}[A];[0:v]setpts=PTS-STARTPTS,{V}[D];[1:v]setpts=PTS-STARTPTS,{V}[E];"
fl += f"[2:v]split=2[r0][r1];[r0]trim=start={B1}:end={B2},setpts=(PTS-STARTPTS)/{SN1},crop=420:747:40:140,{V}[Bv];"
fl += f"[r1]trim=start={C1}:end={C2},setpts=(PTS-STARTPTS)/{SN2},crop=500:889:20:20,{V}[Cv];"
fl += "[A][Bv][Cv][D][E]concat=n=5:v=1:a=0[m0];[m0][5:v]overlay=0:0:shortest=1:enable='lt(t,1.5)'[m1];"
fl += f"[m1][4:v]overlay=0:0:shortest=1:enable='lt(t,{HOOK})'[w0];"
cur = 'w0'
for i, s in enumerate(subs):
    fl += f"[{cur}][{6+i}:v]overlay=0:0:shortest=1:enable='gte(t,{s[1]:.2f})*lt(t,{s[2]:.2f})'[w{i+1}];"; cur = f'w{i+1}'
fl += f"[11:v]{V}[e];[{cur}]setsar=1[m];[m][e]concat=n=2:v=1:a=0[uit]"
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', fl, '-map', '[uit]', '-an', '-r', '30', '-c:v', 'libx264',
                '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', 'film-stil.mp4'], check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','film-stil.mp4','-frames:v','1','eerste-beeld.png'], check=True)
print('delen (s):', DB, round(DC,2), round(DD,2), round(DE,2), round(DF,2), 2.6, 'subs', [(s[0][:20], round(s[1],2), round(s[2],2)) for s in subs])
