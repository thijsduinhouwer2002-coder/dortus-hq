# TikTok "Your avatar as a poseable figure, Part 1" (Groei, #1076). Geen nieuwe opname: hergebruikt de echte opname van de Regisseur
# (release regisseur-69-proef, opname-ruw.mp4: Blender 5.3 met interface onder Xvfb, Click Joints Pro 1.2.16 van main, AvatarSample_D CC0,
# echte muis, 30 bps; metingen in film.json: 8 gewrichten, 9 delen, knie stop 135,2, rood tot 150, pose 0 botsingen).
# Stille film 1080x1920 op 30 bps: hook als vraag in 1,5 s, grote ondertitels, eindbeeld dortus.com/avatar. Stem (ElevenLabs) komt er later onder.
# Versie 2 (#1135): tijden op de stem van Max, film ±25,6 s.
# Gebruik: python3 maak_film.py <map met opname-ruw.mp4>      (uitvoer in de map van dit script)
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont
HIER = os.path.dirname(os.path.abspath(__file__)); RAUW = os.path.join(sys.argv[1], 'opname-ruw.mp4')
os.chdir(HIER); os.makedirs('tekst', exist_ok=True)
B = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; S = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
NAVY, GEEL = (19, 33, 58), (255, 214, 10)
# stukken uit de ruwe opname: (van, tot, snelheid). Tijden in de ruwe mp4 (GEZIEN, beelden zelf bekeken): klik Figure from rig 2,85;
# delen in kleur en Exploded view tot 7,3; knie tot de stop 7,7 tot 13,5; rood voorbij de stop 13,5 tot 16,4; kleur en pose 16,4 tot 20,63.
# Versie 2 (#1135): film op de stem van Max (stem-elevenlabs.mp3, 24,8 s). Zinnen in de stem (GEZIEN, silencedetect -35 dB):
# 1 0,0-2,3 | 2 2,9-6,0 | 3 6,6-8,4 | 4 8,9-11,7 | 5 12,4-14,8 | 6 15,3-18,1 | 7 18,8-20,2 | 8 20,7-24,5. Elk stuk duurt tot de volgende zin.
# Stukken: (van, tot, filmduur, vasthouden vooraf, inzoomen). Snelheid = (tot - van) / (filmduur - vasthouden).
HOOK = (19.8, 20.63, 2.9, 0, False)  # pose als eerste beeld (keuring #1097 M2), half zo snel, laatste beeld vast tot 2,9 s
STUK = [(1.9, 2.75, 3.7, 2.85, True),   # zin 2: avatar in Blender, langzaam inzoomen, muis naar Figure from rig
        (2.75, 4.6, 2.34, 0, False),    # zin 3: de klik (ruw 2,75) valt op 6,6 s
        (4.6, 7.4, 3.42, 0, False),     # zin 4: delen in kleur, Exploded view
        (7.6, 13.5, 2.91, 0, False),    # zin 5: knie tot de stop
        (13.5, 16.3, 3.48, 0, False),   # zin 6: rood voorbij de stop
        (16.4, 20.63, 3.25, 0, False)]  # zin 7 en begin zin 8: kleur en pose
HOOKDUUR = HOOK[2]
EIND_DUUR = 3.6                         # zin 8 "dortus dot com slash avatar" valt op het eindbeeld
grens = [HOOKDUUR]
for st in STUK: grens.append(round(grens[-1] + st[2], 2))
KLIK, EIND = grens[1], grens[-1]
subs = [("A free VRoid avatar\nin Blender.", grens[0], grens[1]),
        ("One click:\nFigure from rig.", grens[1], grens[2]),
        ("9 parts and 8 joints,\nmade from her rig.", grens[2], grens[3]),
        ("The knee stops\nat 135°.", grens[3], grens[4]),
        ("Push past it: red shows\nwhere parts would hit.", grens[4], grens[5]),
        ("Pose it\nbefore you print.", grens[5], grens[6])]  # #1097 M3: geen "colour"
def bord(txt, naam, y=430, maat=76):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(B, maat)
    bb = d.multiline_textbbox((0, 0), txt, font=f, align='center', spacing=14); w, h = bb[2]-bb[0], bb[3]-bb[1]
    d.rectangle((0, y - h//2 - 40, 1080, y + h//2 + 48), fill=NAVY + (255,))
    d.multiline_text(((1080-w)//2, y - h//2 - bb[1]), txt, font=f, fill='white', align='center', spacing=14); im.save(naam)
for i, (s, a, b) in enumerate(subs): bord(s, f'tekst/sub{i}.png')
# hook: vraag bovenaan, groot, eerste 1,5 s
im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(B, 96)
txt = "Your avatar as a\nfigure you can pose?"; bb = d.multiline_textbbox((0, 0), txt, font=f, align='center', spacing=10)
w, h = bb[2]-bb[0], bb[3]-bb[1]; x, y = (1080-w)//2, 260
d.rounded_rectangle((x-44, y-40, x+w+44, y+h+56), 34, fill=GEEL + (248,))
d.multiline_text((x, y-bb[1]), txt, font=f, fill=NAVY, align='center', spacing=10); im.save('tekst/hook.png')
# reekslabel, hele film (onder de bovenbalk van TikTok)
im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(B, 50)
d.rounded_rectangle((430, 120, 650, 196), 22, fill=(88, 71, 212, 255)); d.text((540, 158), "PART 1", font=f, fill='white', anchor='mm'); im.save('tekst/part.png')
# eindbeeld: over te typen adres
im = Image.new('RGB', (1080, 1920), NAVY); d = ImageDraw.Draw(im)
d.text((540, 600), "Your avatar as a", font=ImageFont.truetype(B, 96), fill='white', anchor='mm')
d.text((540, 720), "poseable figure", font=ImageFont.truetype(B, 96), fill='white', anchor='mm')
d.rounded_rectangle((140, 880, 940, 1040), 30, fill=GEEL)
d.text((540, 960), "dortus.com/avatar", font=ImageFont.truetype(B, 80), fill=NAVY, anchor='mm')
d.text((540, 1160), "Click Joints Pro for Blender", font=ImageFont.truetype(S, 58), fill=(200, 208, 230), anchor='mm')
d.text((540, 1290), "Your avatar as a poseable figure, Part 1", font=ImageFont.truetype(S, 40), fill=(150, 160, 190), anchor='mm')
im.save('tekst/eind.png')
# montage
inp = ['-i', RAUW, '-loop', '1', '-t', '30', '-i', 'tekst/hook.png', '-loop', '1', '-t', '30', '-i', 'tekst/part.png']
for i in range(len(subs)): inp += ['-loop', '1', '-t', '30', '-i', f'tekst/sub{i}.png']
inp += ['-loop', '1', '-framerate', '30', '-t', str(EIND_DUUR), '-i', 'tekst/eind.png']
n = 3 + len(subs)
fl, delen = '', []
for j, (a, b, duur, vast, zoom) in enumerate([HOOK] + STUK):
    if j == 0:  # hook: figuur groter, half zo snel, laatste beeld vast
        sp = 0.5; extra = f',crop=860:1529:130:200,scale=1080:1920:flags=lanczos,tpad=stop_mode=clone:stop_duration={duur}'
    else:
        sp = (b - a) / (duur - vast); extra = f',tpad=start_mode=clone:start_duration={vast}' if vast else ''
        if zoom: extra += ",zoompan=z='1+0.12*on/" + str(int(duur*30)) + "':x='340-340/zoom':y='900-900/zoom':d=1:s=1080x1920:fps=30"
    fl += f"[0:v]trim=start={a}:end={b},setpts=(PTS-STARTPTS)/{sp},fps=30{extra},trim=duration={duur},setpts=PTS-STARTPTS,format=yuv420p,setsar=1[s{j}];"; delen.append(f'[s{j}]')
fl += f"{''.join(delen)}concat=n={len(delen)}:v=1:a=0[v0];"
fl += f"[v0][2:v]overlay=0:0:shortest=1[v1];[v1][1:v]overlay=0:0:shortest=1:enable='lt(t,{HOOKDUUR})'[w0];"
cur = 'w0'
for i, (s, a, b) in enumerate(subs):
    fl += f"[{cur}][{3+i}:v]overlay=0:0:shortest=1:enable='between(t,{a},{b})'[w{i+1}];"; cur = f'w{i+1}'
fl += f"[{n}:v]fps=30,format=yuv420p,setsar=1[e];[{cur}]setsar=1[m];[m][e]concat=n=2:v=1:a=0[uit]"
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', fl, '-map', '[uit]', '-an', '-r', '30', '-c:v', 'libx264',
                '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', 'film-stil.mp4'], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'film-stil.mp4', '-frames:v', '1', 'eerste-beeld.png'], check=True)
print('grenzen', grens, 'totaal', round(EIND + EIND_DUUR, 2))
