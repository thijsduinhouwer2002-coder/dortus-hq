# Part 1 opnieuw (blinde test #1069: toren niet indrukwekkend genoeg), nu met een buste van het vrije VRoid-voorbeeldmeisje (CC0).
# Monteert rauw/opname.webm (25 bps, echte opname) tot een stille 1080x1920 film op 30 bps: 1,2 keer versneld (25 x 1,2 = 30, geen dubbele beelden),
# hook als vraag in de eerste 1,5 s, grote ondertitels, eindbeeld dortus.com/tools/split. Geen geluid uit code: stem (ElevenLabs) komt er later onder.
import subprocess, json, os
os.makedirs('tekst', exist_ok=True)
from PIL import Image, ImageDraw, ImageFont
B = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; S = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
START, SNEL = 1.0, 1.2
t = dict(json.load(open('rauw/tijden.json')))
o = lambda n: round((t[n] - START) / SNEL, 2)
EIND = o('eind')
# (tekst, van, tot)
HOOK = 1.5  # koude opening: het resultaat (echte opname, zelfde film) met de vraag; daarna hoe je er komt
subs = [("A 35 cm bust.\nAn 18 cm printer bed.", 0.0, o('split') - 0.1),
        ("Hit Split to fit.", o('split') - 0.1, o('klaar') + 0.2),
        ("3 parts.\nEvery part fits the bed.", o('klaar') + 0.2, o('gedraaid') + 1.6),
        ("4 pins in the zip, and\npin holes on every cut.", o('gedraaid') + 1.6, EIND)]
subs = [(s_, a + HOOK, b + HOOK) for s_, a, b in subs]
LIJST = o('lijst') + HOOK
def bord(txt, naam, maat=78, font=B, kleur=(255,255,255), achter=(19,33,58,235)):
    im = Image.new('RGBA', (1080, 1920), (0,0,0,0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(font, maat)
    bb = d.multiline_textbbox((0,0), txt, font=f, align='center', spacing=14); w, h = bb[2]-bb[0], bb[3]-bb[1]
    x, y = (1080-w)//2, 1480 - h//2
    d.rectangle((0, y-44, 1080, y+h+56), fill=(19,33,58,255))
    d.multiline_text((x, y-bb[1]), txt, font=f, fill=kleur, align='center', spacing=14); im.save(naam)
for i, (s, a, b) in enumerate(subs): bord(s, f'tekst/sub{i}.png')
# hook: vraag bovenaan, groot, eerste 1,5 s
im = Image.new('RGBA', (1080, 1920), (0,0,0,0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(B, 112)
txt = "Too big for\nyour printer?"; bb = d.multiline_textbbox((0,0), txt, font=f, align='center', spacing=10)
w, h = bb[2]-bb[0], bb[3]-bb[1]; x, y = (1080-w)//2, 250
d.rounded_rectangle((x-50, y-40, x+w+50, y+h+56), 34, fill=(255,214,10,245))
d.multiline_text((x, y-bb[1]), txt, font=f, fill=(19,33,58), align='center', spacing=10); im.save('tekst/hook.png')
# reekslabel, hele film
im = Image.new('RGBA', (1080, 1920), (0,0,0,0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(B, 54)
d.rounded_rectangle((420, 14, 660, 98), 22, fill=(88,71,212,255)); d.text((540, 56), "PART 1", font=f, fill='white', anchor='mm'); im.save('tekst/part.png')
# eindbeeld
im = Image.new('RGB', (1080, 1920), (19,33,58)); d = ImageDraw.Draw(im)
d.text((540, 640), "Split it free", font=ImageFont.truetype(B, 110), fill='white', anchor='mm')
d.text((540, 780), "in your browser", font=ImageFont.truetype(B, 110), fill='white', anchor='mm')
d.rounded_rectangle((90, 930, 990, 1090), 30, fill=(255,214,10))
d.text((540, 1010), "dortus.com/tools/split", font=ImageFont.truetype(B, 78), fill=(19,33,58), anchor='mm')
d.text((540, 1210), "No Blender. Nothing uploaded.", font=ImageFont.truetype(S, 58), fill=(200,208,230), anchor='mm')
d.text((540, 1330), "Too big for your printer? Part 1", font=ImageFont.truetype(S, 46), fill=(150,160,190), anchor='mm')
im.save('tekst/eind.png')
# kader om pins_5mm_x4.stl in de bestandenlijst (zelfde plek als in de opname na het scrollen)
im = Image.new('RGBA', (1080, 1920), (0,0,0,0)); d = ImageDraw.Draw(im)
d.rounded_rectangle((532, 1098, 900, 1166), 16, outline=(255,214,10,255), width=8); im.save('tekst/kader.png')
# montage
inp = ['-i', 'rauw/opname.webm', '-loop', '1', '-t', '20', '-i', 'tekst/hook.png', '-loop', '1', '-t', '20', '-i', 'tekst/part.png']
for i in range(len(subs)): inp += ['-loop', '1', '-t', '20', '-i', f'tekst/sub{i}.png']
inp += ['-loop', '1', '-framerate', '30', '-t', '2.6', '-i', 'tekst/eind.png', '-framerate', '30', '-i', 'rauw/hook/%03d.png', '-loop', '1', '-t', '20', '-i', 'tekst/kader.png']
n = 3 + len(subs)
# koude opening: 45 scherpe beelden uit hook.mjs (zelfde knipper, 2x pixels, geen muispijl, hele toren in beeld; K1 en K2 nakeuring #1083)
fl = f"[{n+1}:v]fps=30,crop=600:720:198:20,scale=1080:1296:flags=lanczos,format=yuv420p,trim=end_frame=45[k];"
fl += f"color=c=0x13213a:s=1080x1920:r=30:d={HOOK},format=yuv420p[kb];[kb][k]overlay=0:600:shortest=1[k1];"
fl += f"[0:v]trim=start={START}:end={t['eind']},setpts=(PTS-STARTPTS)/{SNEL},fps=30,scale=1080:1920:flags=lanczos,format=yuv420p,setsar=1[v0m];"
fl += "[k1]setsar=1[k2];[k2][v0m]concat=n=2:v=1:a=0,format=yuv420p[v0];"
fl += f"[v0][{n+2}:v]overlay=0:0:shortest=1:enable='gte(t,{LIJST})'[v0b];"
fl += f"[v0b][2:v]overlay=0:0:shortest=1[v1];[v1][1:v]overlay=0:0:shortest=1:enable='lt(t,{HOOK})'[w0];"
cur = 'w0'
for i, (s, a, b) in enumerate(subs):
    fl += f"[{cur}][{3+i}:v]overlay=0:0:shortest=1:enable='between(t,{a},{b})'[w{i+1}];"; cur = f'w{i+1}'
n = 3 + len(subs)
fl += f"[{n}:v]fps=30,format=yuv420p,setsar=1[e];[{cur}]setsar=1[m];[m][e]concat=n=2:v=1:a=0[uit]"
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', fl, '-map', '[uit]', '-an', '-r', '30', '-c:v', 'libx264',
                '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', 'film-stil.mp4'], check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','film-stil.mp4','-frames:v','1','eerste-beeld.png'], check=True)  # eerste beeld = eerste beeld van de film
print('tijden uit', {k: o(k) for k in t}, 'eind', EIND, 'subs', subs)
