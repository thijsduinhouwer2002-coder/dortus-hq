# Will it fit your printer? Part 4: houten olifant 34 cm hoog, 39 cm lang (Greg Zaal, Poly Haven, CC0, maak_model.py), echte opname van de bedpasser dortus.com/tools/fit/ en daarna de knipper (opname.mjs).
# Opening: de echte 4 delen uit de knipper (uitsnede van de kijker uit de opname) met de vraag. Stil, 1080x1920, 30 bps, ongeveer 18 s.
import subprocess, json, os
os.makedirs('tekst', exist_ok=True)
from PIL import Image, ImageDraw, ImageFont
B = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; S = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
t = dict(json.load(open('rauw/tijden.json')))
HOOK = 1.5
# stukken uit de opname: [begin, eind, duur in de film]
SEG = [(t['start'] - 0.3, t['lijst-in-beeld'] + 0.2, 1.5),             # model erin
       (t['lijst-in-beeld'] + 0.2, t['toon Bambu Lab A1 mini'], 2.0),     # de lijst telt de delen
       (t['toon Bambu Lab A1 mini'], t['toon Bambu Lab A1'], 1.5),    # A1 mini te groot
       (t['toon Bambu Lab A1'], t['toon Bambu Lab A1'] + 1.7, 1.7),  # A1 te groot, rode doos
       (t['naar-split'] - 1.0, t['delen'], 3.5),                        # tik op 'Split it', knipper opent, Split to fit
       (t['delen'], t['eind'], 3.5)]                                    # de 4 delen in beeld, de kijker draait
STA = [HOOK]
for sg in SEG: STA.append(STA[-1] + sg[2])
def o(x, k):  # tijd in de opname naar tijd in de film, binnen stuk k
    sg = SEG[k]; return STA[k] + (x - sg[0]) / ((sg[1] - sg[0]) / sg[2]) + 0.15
def bord(txt, naam, y=820, maat=64):
    im = Image.new('RGBA', (1080, 1920), (0,0,0,0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(B, maat)
    bb = d.multiline_textbbox((0,0), txt, font=f, align='center', spacing=12); w, h = bb[2]-bb[0], bb[3]-bb[1]
    x, yy = (1080-w)//2, y - h//2
    d.rectangle((0, yy-36, 1080, yy+h+46), fill=(19,33,58,250))
    d.multiline_text((x, yy-bb[1]), txt, font=f, fill='white', align='center', spacing=12); im.save(naam)
subs = [("A 39 cm elephant. One file.", STA[0], STA[1], 1450),
        ("Not one of 9 printers fits it.", STA[1], STA[2] + 0.15, 1450),
        ("Bambu A1 mini: way too big.", STA[2] + 0.15, STA[3] + 0.35, 1450),   # de kijker tekent het zware model iets later
        ("Bambu A1: too big.", STA[3] + 0.35, STA[4], 1450),
        ("Tap \"Split it for this printer\"", STA[4], o(t['knipper-open'], 4), 1450),
        ("4 parts, 12 pins.\nEach fits the A1.", STA[5], STA[6], 1450)]
for i, s in enumerate(subs): bord(s[0], f'tekst/sub{i}.png', y=s[3])
# opening (Gemini bij fit-3: laat het model echt in delen zien): de echte kijker uit de opname met de 4 genummerde delen, groot in beeld
subprocess.run(['ffmpeg','-v','error','-y','-ss', f"{t['eind'] - 0.4:.2f}", '-i','rauw/opname.webm','-frames:v','1','-vf','crop=420:340:60:96,scale=1080:874:flags=lanczos','tekst/kijker.png'], check=True)
bg = Image.new('RGB', (1080, 1920), (236,238,244)); bg.paste(Image.open('tekst/kijker.png'), (0, 330)); bg.save('tekst/hookbg.png')
h0, h1 = t['eind'] - 6.4, t['eind'] - 0.2
subprocess.run(['ffmpeg','-v','error','-y','-i','rauw/opname.webm','-f','lavfi','-i','color=c=0xECEEF4:s=1080x1920:r=30',
  '-filter_complex', f"[0:v]trim=start={h0:.2f}:end={h1:.2f},setpts=(PTS-STARTPTS)/{(h1-h0)/HOOK:.4f},fps=30,crop=420:340:60:96,scale=1080:874:flags=lanczos[k];[1:v][k]overlay=0:330,trim=duration={HOOK},format=yuv420p,setsar=1[u]",
  '-map','[u]','-an','-c:v','libx264','-preset','veryfast','-crf','16','tekst/hook.mp4'], check=True)
im = Image.new('RGBA', (1080, 1920), (0,0,0,0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(B, 74)
txt = "Will it fit your printer?"; bb = d.multiline_textbbox((0,0), txt, font=f, align='center', spacing=10)
w, h = bb[2]-bb[0], bb[3]-bb[1]; x, y = (1080-w)//2, 58
d.rounded_rectangle((x-30, y-26, x+w+30, y+h+34), 26, fill=(255,214,10,245))
d.multiline_text((x, y-bb[1]), txt, font=f, fill=(19,33,58), align='center', spacing=10)
g = ImageFont.truetype(B, 64); tx = "Free, in your browser"
bb = d.textbbox((0,0), tx, font=g); w2, h2 = bb[2]-bb[0], bb[3]-bb[1]; cy = 1450
d.rectangle((0, cy-h2//2-36, 1080, cy+h2//2+46), fill=(19,33,58,250)); d.text(((1080-w2)//2, cy-h2//2-bb[1]), tx, font=g, fill='white')
im.save('tekst/hook.png')
im = Image.new('RGBA', (1080, 1920), (0,0,0,0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(B, 50)
d.rounded_rectangle((790, 190, 1010, 266), 22, fill=(88,71,212,255)); d.text((900, 228), "PART 4", font=f, fill='white', anchor='mm'); im.save('tekst/part.png')
im = Image.new('RGB', (1080, 1920), (19,33,58)); d = ImageDraw.Draw(im)
d.text((540, 600), "Check yours free", font=ImageFont.truetype(B, 104), fill='white', anchor='mm')
d.text((540, 730), "in your browser", font=ImageFont.truetype(B, 104), fill='white', anchor='mm')
d.rounded_rectangle((140, 880, 940, 1040), 30, fill=(255,214,10))
d.text((540, 960), "dortus.com/tools", font=ImageFont.truetype(B, 88), fill=(19,33,58), anchor='mm')
d.text((540, 1160), "Will it fit? + free splitter", font=ImageFont.truetype(S, 58), fill=(200,208,230), anchor='mm')
d.text((540, 1250), "No Blender. Nothing uploaded.", font=ImageFont.truetype(S, 58), fill=(200,208,230), anchor='mm')
d.text((540, 1370), "Will it fit your printer? Part 4", font=ImageFont.truetype(S, 46), fill=(150,160,190), anchor='mm')
im.save('tekst/eind.png')
inp = ['-i','tekst/hook.mp4', '-i','rauw/opname.webm']
for n in ['hook', 'part'] + [f'sub{i}' for i in range(len(subs))]: inp += ['-loop', '1', '-t', '25', '-i', f'tekst/{n}.png']
inp += ['-loop', '1', '-framerate', '30', '-t', '3.0', '-i', 'tekst/eind.png']
V = 'fps=30,scale=1080:1920:flags=lanczos,format=yuv420p,setsar=1'
fl = f"[0:v]{V}[A];[1:v]split={len(SEG)}" + ''.join(f'[r{i}]' for i in range(len(SEG))) + ';'
for i, (b0, b1, d) in enumerate(SEG):
    fl += f"[r{i}]trim=start={b0:.3f}:end={b1:.3f},setpts=(PTS-STARTPTS)/{(b1-b0)/d:.4f},crop=540:960:0:0,{V},trim=duration={d}[s{i}];"
fl += "[A]" + ''.join(f'[s{i}]' for i in range(len(SEG))) + f"concat=n={len(SEG)+1}:v=1:a=0[m0];[m0][2:v]overlay=0:0:shortest=1:enable='lt(t,{HOOK})'[m1];[m1][3:v]overlay=0:0:shortest=1:enable='lt(t,{HOOK})'[w0];"
cur = 'w0'
for i, s in enumerate(subs):
    fl += f"[{cur}][{4+i}:v]overlay=0:0:shortest=1:enable='gte(t,{s[1]:.2f})*lt(t,{s[2]:.2f})'[w{i+1}];"; cur = f'w{i+1}'
fl += f"[{4+len(subs)}:v]{V}[e];[{cur}]setsar=1[m];[m][e]concat=n=2:v=1:a=0[uit]"
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', fl, '-map', '[uit]', '-an', '-r', '30', '-c:v', 'libx264',
                '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', 'film-stil.mp4'], check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','film-stil.mp4','-frames:v','1','eerste-beeld.png'], check=True)
print('subs', [(s[0][:24], round(s[1],2), round(s[2],2)) for s in subs])
