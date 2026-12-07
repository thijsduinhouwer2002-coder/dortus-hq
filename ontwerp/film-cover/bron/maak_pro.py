# Film-cover Click Joints Pro voor Gumroad plek 1 (#1115, Beeldmaker, 7 dec 2026). Geen nieuwe opname:
# hergebruikt de echte opname van de Regisseur (release regisseur-69-proef, opname-ruw.mp4: Blender 5.3 met interface,
# Click Joints Pro 1.2.16, echte muis, AvatarSample_D CC0; film.json: 8 gewrichten, 9 delen, knie stopt op 135,2, rood tot 150).
# Stille lus 1920x1080, 30 bps: links kop en drie stappen (actieve stap licht op), rechts de opname (alleen het 3D-venster).
# Gebruik: python3 maak_pro.py <map met opname-ruw.mp4> <uitmap>
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont
RAUW = os.path.join(sys.argv[1], 'opname-ruw.mp4'); UIT = sys.argv[2]; os.makedirs(UIT, exist_ok=True)
TMP = os.path.join(UIT, '_tekst'); os.makedirs(TMP, exist_ok=True)
I = '/usr/share/fonts/opentype/inter/Inter-%s.otf'
def F(stijl, maat): return ImageFont.truetype(I % stijl, maat)
CREME, GOUD, ZACHT, DONKER, VOETK = (255, 246, 230), (255, 205, 96), (206, 194, 222), (46, 31, 58), (170, 156, 188)
DIEP = (30, 20, 40)
# stukken uit de ruwe opname (van, tot, snelheid, crop-x). Tijden GEZIEN (beelden zelf bekeken): klik Figure from rig 2,75;
# delen in kleur tot 7,4; knie tot de stop en rood voorbij 7,6 tot 16,3; vanaf 17,0 paneel weg, 3D-venster op volle breedte,
# avatar in kleur en pose tot 20,63. Tot 16,3 staat de figuur links (venster x 0 tot 687), daarna in het midden.
HOUD = 1.2                      # opening: de figuur van voren in gekleurde printdelen (beeld 6,1), vastgehouden
# nakeuring Daan (#1117): venster groter (960 breed), per stuk een eigen uitsnede (crop-y). Stuk 2 stopt boven y 1150, want het
# rode label van de add-on ligt in de opname zelf over het witte label heen ("5° past limit"); dat deel laten we weg.
# Stuk 3 begint pas op 19,2 (net voor de figuur gaat poseren), zodat "Pose it" niet oplicht bij een T-pose.
STUK = [(1.9, 7.4, 1.5, 0, 610), (7.6, 16.3, 2.0, 0, 405), (19.2, 20.63, 1.0, 197, 620)]
CW, CH = 687, 744               # uitsnede uit de ruwe 1080x1920 (schaal 1,4)
VW, VH, VX, VY = 960, 1040, 930, 20
duur = [(b - a) / s for a, b, s, _, _ in STUK]
t1 = HOUD + duur[0]; t2 = t1 + duur[1]; TOT = t2 + duur[2]
STAP = [("Figure from rig", "one click: joints from your rig"),
        ("Check the bend", "the knee stops at 135°, red past it"),
        ("Pose it", "then export STL or 3MF")]
def bord(actief, naam):
    im = Image.new('RGB', (1920, 1080), DIEP); d = ImageDraw.Draw(im)
    for y in range(1080):  # zachte verloop naar rechts onder
        c = tuple(int(DIEP[i] + (DONKER[i] - DIEP[i]) * y / 1080) for i in range(3)); d.line([(0, y), (1920, y)], fill=c)
    L = 96
    d.text((L, 92), "CLICK JOINTS PRO  ·  BLENDER ADD-ON", font=F('SemiBold', 26), fill=ZACHT, anchor='lm')
    d.text((L, 200), "Your avatar as a", font=F('ExtraBold', 84), fill=CREME, anchor='ls')
    d.text((L, 300), "poseable figure.", font=F('ExtraBold', 84), fill=GOUD, anchor='ls')
    d.text((L, 370), "Turns a rigged character into printable parts", font=F('Medium', 30), fill=ZACHT, anchor='ls')
    d.text((L, 416), "with ball joints and hinges at every bend.", font=F('Medium', 30), fill=ZACHT, anchor='ls')
    y = 520
    for i, (kop, regel) in enumerate(STAP):
        aan = i == actief
        if aan: d.rounded_rectangle((L - 24, y - 20, VX - 44, y + 118), 26, fill=GOUD)
        d.ellipse((L, y + 8, L + 72, y + 80), fill=DONKER if aan else (70, 52, 86))
        d.text((L + 36, y + 44), str(i + 1), font=F('ExtraBold', 40), fill=GOUD if aan else VOETK, anchor='mm')
        d.text((L + 104, y + 36), kop, font=F('ExtraBold', 46), fill=DONKER if aan else CREME, anchor='lm')
        d.text((L + 104, y + 86), regel, font=F('Medium', 30), fill=DONKER if aan else VOETK, anchor='lm')
        y += 160
    d.text((L, 1036), "Real Blender recording, sped up. Free VRoid sample avatar (CC0).", font=F('Medium', 22), fill=VOETK, anchor='ls')
    # lijst om het venster
    d.rounded_rectangle((VX - 10, VY - 10, VX + VW + 10, VY + VH + 10), 28, fill=GOUD)
    im.save(naam)
for i in range(-1, 3): bord(i, f'{TMP}/bord{i + 1}.png')  # bord0: opening zonder actieve stap
# masker met ronde hoeken voor de opname
m = Image.new('L', (VW, VH), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, VW - 1, VH - 1), 20, fill=255); m.save(f'{TMP}/masker.png')
# elk stuk een eigen invoer met -ss (zoeken in de invoer), anders houdt ffmpeg de hele opname in het geheugen
# invoer: 0 tot 3 de borden, 4 het masker, 5 en verder de stukken uit de opname
inp = []
for i in range(4): inp += ['-loop', '1', '-framerate', '30', '-t', f'{TOT:.3f}', '-i', f'{TMP}/bord{i}.png']
inp += ['-loop', '1', '-framerate', '30', '-t', f'{TOT:.3f}', '-i', f'{TMP}/masker.png']
fl = ''; delen = []
def knip(j, a, b, s, cx, cy, extra=''):
    global inp
    inp += ['-ss', f'{a:.3f}', '-t', f'{b - a:.3f}', '-i', RAUW]
    return (f"[{4 + j + 1}:v]setpts=(PTS-STARTPTS)/{s},fps=30,crop={CW}:{CH}:{cx}:{cy},"
            f"scale={VW}:{VH}:flags=lanczos{extra},format=yuv420p,setsar=1[s{j}];")
fl += knip(0, 6.10, 6.18, 1.0, 0, 610, f',tpad=stop_mode=clone:stop_duration={HOUD},trim=duration={HOUD}'); delen.append('[s0]')
for j, (a, b, s, cx, cy) in enumerate(STUK, 1): fl += knip(j, a, b, s, cx, cy); delen.append(f'[s{j}]')
fl += f"{''.join(delen)}concat=n={len(delen)}:v=1:a=0,format=rgba[v];[4:v]format=gray[mk];[v][mk]alphamerge[vr];"
fl += f"[1:v][2:v]overlay=0:0:enable='between(t,{t1},{t2})'[b1];[b1][3:v]overlay=0:0:enable='gte(t,{t2})'[b2];"
fl += f"[b2][0:v]overlay=0:0:enable='lt(t,{HOUD})'[b3];[b3][vr]overlay={VX}:{VY}:shortest=1[uit]"
mp4 = os.path.join(UIT, 'pro-cover-lus-1920x1080.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', fl, '-map', '[uit]', '-an', '-r', '30', '-t', f'{TOT:.3f}',
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', mp4], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mp4, '-frames:v', '1', '-q:v', '2', os.path.join(UIT, 'pro-cover-eerste-1920x1080.jpg')], check=True)
print('stap 2 vanaf', round(t1, 2), 'stap 3 vanaf', round(t2, 2), 'totaal', round(TOT, 2))
