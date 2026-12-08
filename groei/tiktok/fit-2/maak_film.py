# Will it fit your printer? Part 2: tuinkabouter 26 cm (versie 2: alleen 2 van de 9 printers passen) (Bhargav Kubal, Poly Haven, CC0, maak_model.py), echte opname van de bedpasser dortus.com/tools/fit/ (opname.mjs).
# Opening: het echte eindbeeld van de opname (A1 mini te groot, de lijst) met de vraag. Stil, 1080x1920, 30 bps, 15 s.
import subprocess, json, os
os.makedirs('tekst', exist_ok=True)
from PIL import Image, ImageDraw, ImageFont
B = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; S = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
t = dict(json.load(open('rauw/tijden.json')))
HOOK = 1.5
B1, B2 = t['start'] - 0.3, t['lijst-in-beeld'] + 0.2; DB = 1.5; SN1 = (B2 - B1) / DB      # model erin tot de lijst, in 3 s
C1, C2 = B2, t['eind']; DC = 9.0; SN2 = (C2 - C1) / DC                                     # drie printers aanklikken
o = lambda x: HOOK + DB + (x - C1) / SN2 + 0.15   # Part 2: de kijker tekent het zware model een paar beelden later
# versie 2: ondertitel op de vloer van de kijker, zodat geen printerrij bedekt is (Daan #1218 C3)
def bord(txt, naam, y=820, maat=64):
    im = Image.new('RGBA', (1080, 1920), (0,0,0,0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(B, maat)
    bb = d.multiline_textbbox((0,0), txt, font=f, align='center', spacing=12); w, h = bb[2]-bb[0], bb[3]-bb[1]
    x, yy = (1080-w)//2, y - h//2
    d.rectangle((0, yy-36, 1080, yy+h+46), fill=(19,33,58,250))
    d.multiline_text((x, yy-bb[1]), txt, font=f, fill='white', align='center', spacing=12); im.save(naam)
subs = [("A 26 cm garden gnome. One file.", HOOK, HOOK + DB),
        ("Only 2 of 9 printers fit it.", HOOK + DB, o(t['toon Prusa Core One'])),
        ("Prusa Core One: fits.", o(t['toon Prusa Core One']), o(t['toon Bambu Lab H2D'])),
        ("Bambu H2D: fits.", o(t['toon Bambu Lab H2D']), o(t['toon Bambu Lab A1'])),
        ("Bambu A1: too big.", o(t['toon Bambu Lab A1']), HOOK + DB + DC)]
for i, s in enumerate(subs): bord(s[0], f'tekst/sub{i}.png')
# opening: echt beeld uit de opname (A1 mini te groot) met de vraag en 'Free, in your browser'
subprocess.run(['ffmpeg','-v','error','-y','-ss', f"{t['eind'] - 0.2:.2f}", '-i','rauw/opname.webm','-frames:v','1','-vf','crop=540:960:0:0,scale=1080:1920:flags=lanczos','tekst/hookbg.png'], check=True)
im = Image.new('RGBA', (1080, 1920), (0,0,0,0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(B, 74)
txt = "Will it fit your printer?"; bb = d.multiline_textbbox((0,0), txt, font=f, align='center', spacing=10)
w, h = bb[2]-bb[0], bb[3]-bb[1]; x, y = (1080-w)//2, 58
d.rounded_rectangle((x-30, y-26, x+w+30, y+h+34), 26, fill=(255,214,10,245))
d.multiline_text((x, y-bb[1]), txt, font=f, fill=(19,33,58), align='center', spacing=10)
g = ImageFont.truetype(B, 64); tx = "Free, in your browser"
bb = d.textbbox((0,0), tx, font=g); w2, h2 = bb[2]-bb[0], bb[3]-bb[1]; cy = 820
d.rectangle((0, cy-h2//2-36, 1080, cy+h2//2+46), fill=(19,33,58,250)); d.text(((1080-w2)//2, cy-h2//2-bb[1]), tx, font=g, fill='white')
im.save('tekst/hook.png')
im = Image.new('RGBA', (1080, 1920), (0,0,0,0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(B, 50)
d.rounded_rectangle((790, 190, 1010, 266), 22, fill=(88,71,212,255)); d.text((900, 228), "PART 2", font=f, fill='white', anchor='mm'); im.save('tekst/part.png')
im = Image.new('RGB', (1080, 1920), (19,33,58)); d = ImageDraw.Draw(im)
d.text((540, 600), "Check yours free", font=ImageFont.truetype(B, 104), fill='white', anchor='mm')
d.text((540, 730), "in your browser", font=ImageFont.truetype(B, 104), fill='white', anchor='mm')
d.rounded_rectangle((140, 880, 940, 1040), 30, fill=(255,214,10))
d.text((540, 960), "dortus.com/tools", font=ImageFont.truetype(B, 88), fill=(19,33,58), anchor='mm')
d.text((540, 1160), "Will it fit? + free splitter", font=ImageFont.truetype(S, 58), fill=(200,208,230), anchor='mm')
d.text((540, 1250), "No Blender. Nothing uploaded.", font=ImageFont.truetype(S, 58), fill=(200,208,230), anchor='mm')
d.text((540, 1370), "Will it fit your printer? Part 2", font=ImageFont.truetype(S, 46), fill=(150,160,190), anchor='mm')
im.save('tekst/eind.png')
inp = ['-loop','1','-framerate','30','-t',str(HOOK),'-i','tekst/hookbg.png', '-i','rauw/opname.webm']
for n in ['hook', 'part'] + [f'sub{i}' for i in range(len(subs))]: inp += ['-loop', '1', '-t', '25', '-i', f'tekst/{n}.png']
inp += ['-loop', '1', '-framerate', '30', '-t', '3.0', '-i', 'tekst/eind.png']
V = 'fps=30,scale=1080:1920:flags=lanczos,format=yuv420p,setsar=1'
fl = f"[0:v]{V}[A];[1:v]split=2[r0][r1];"
fl += f"[r0]trim=start={B1}:end={B2},setpts=(PTS-STARTPTS)/{SN1},crop=540:960:0:0,{V}[Bv];"
fl += f"[r1]trim=start={C1}:end={C2},setpts=(PTS-STARTPTS)/{SN2},crop=540:960:0:0,{V}[Cv];"
fl += f"[A][Bv][Cv]concat=n=3:v=1:a=0[m0];[m0][2:v]overlay=0:0:shortest=1:enable='lt(t,{HOOK})'[m1];[m1][3:v]overlay=0:0:shortest=1:enable='lt(t,{HOOK})'[w0];"
cur = 'w0'
for i, s in enumerate(subs):
    fl += f"[{cur}][{4+i}:v]overlay=0:0:shortest=1:enable='gte(t,{s[1]:.2f})*lt(t,{s[2]:.2f})'[w{i+1}];"; cur = f'w{i+1}'
fl += f"[{4+len(subs)}:v]{V}[e];[{cur}]setsar=1[m];[m][e]concat=n=2:v=1:a=0[uit]"
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', fl, '-map', '[uit]', '-an', '-r', '30', '-c:v', 'libx264',
                '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', 'film-stil.mp4'], check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','film-stil.mp4','-frames:v','1','eerste-beeld.png'], check=True)
print('subs', [(s[0][:24], round(s[1],2), round(s[2],2)) for s in subs])
