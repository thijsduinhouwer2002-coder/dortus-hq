# Will it fit your printer? Part 3: betonnen kat 32 cm (Riley Queen, Poly Haven, CC0, maak_model.py), echte opname van de bedpasser dortus.com/tools/fit/ en daarna de knipper (opname.mjs).
# Opening: echt beeld uit de opname (A1 mini te groot, rode doos) met de vraag. Stil, 1080x1920, 30 bps, ongeveer 18 s.
import subprocess, json, os
os.makedirs('tekst', exist_ok=True)
from PIL import Image, ImageDraw, ImageFont
B = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; S = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
t = dict(json.load(open('rauw/tijden.json')))
HOOK = 1.5
# stukken uit de opname: [begin, eind, duur in de film]
SEG = [(t['start'] - 0.3, t['lijst-in-beeld'] + 0.2, 1.5),             # model erin
       (t['lijst-in-beeld'] + 0.2, t['toon Bambu Lab H2D'], 2.0),     # de lijst telt de delen
       (t['toon Bambu Lab H2D'], t['toon Bambu Lab A1 mini'], 1.5),    # H2D past
       (t['toon Bambu Lab A1 mini'], t['toon Bambu Lab A1 mini'] + 1.7, 1.7),  # A1 mini te groot, rode doos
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
subs = [("A 32 cm cat statue. One file.", STA[0], STA[1], 820),
        ("Only 1 of 9 printers fits it.", STA[1], STA[2] + 0.15, 820),
        ("Bambu H2D: fits.", STA[2] + 0.15, STA[3] + 0.35, 820),   # de kijker tekent het zware model iets later
        ("Bambu A1 mini: too big.", STA[3] + 0.35, STA[4], 820),
        ("Tap \"Split it for this printer\"", STA[4], STA[5], 1450),
        ("4 parts. Each fits the A1 mini.", STA[5], STA[6], 1450)]
for i, s in enumerate(subs): bord(s[0], f'tekst/sub{i}.png', y=s[3])
# opening: echt beeld uit de opname (A1 mini te groot) met de vraag en 'Free, in your browser'
subprocess.run(['ffmpeg','-v','error','-y','-ss', f"{t['toon Bambu Lab A1 mini'] + 1.4:.2f}", '-i','rauw/opname.webm','-frames:v','1','-vf','crop=540:960:0:0,scale=1080:1920:flags=lanczos','tekst/hookbg.png'], check=True)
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
d.rounded_rectangle((790, 190, 1010, 266), 22, fill=(88,71,212,255)); d.text((900, 228), "PART 3", font=f, fill='white', anchor='mm'); im.save('tekst/part.png')
im = Image.new('RGB', (1080, 1920), (19,33,58)); d = ImageDraw.Draw(im)
d.text((540, 600), "Check yours free", font=ImageFont.truetype(B, 104), fill='white', anchor='mm')
d.text((540, 730), "in your browser", font=ImageFont.truetype(B, 104), fill='white', anchor='mm')
d.rounded_rectangle((140, 880, 940, 1040), 30, fill=(255,214,10))
d.text((540, 960), "dortus.com/tools", font=ImageFont.truetype(B, 88), fill=(19,33,58), anchor='mm')
d.text((540, 1160), "Will it fit? + free splitter", font=ImageFont.truetype(S, 58), fill=(200,208,230), anchor='mm')
d.text((540, 1250), "No Blender. Nothing uploaded.", font=ImageFont.truetype(S, 58), fill=(200,208,230), anchor='mm')
d.text((540, 1370), "Will it fit your printer? Part 3", font=ImageFont.truetype(S, 46), fill=(150,160,190), anchor='mm')
im.save('tekst/eind.png')
inp = ['-loop','1','-framerate','30','-t',str(HOOK),'-i','tekst/hookbg.png', '-i','rauw/opname.webm']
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
