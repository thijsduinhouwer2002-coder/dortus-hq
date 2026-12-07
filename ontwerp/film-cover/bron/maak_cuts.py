# Film-cover Click Cuts voor Gumroad plek 1 (#1115, Beeldmaker, 7 dec 2026). Geen nieuwe opname:
# hergebruikt de echte opname van de Regisseur (release regisseur-32, opname-ruw.mp4: Blender 5.3.0 met interface, Click Cuts
# van main, Horse Statue 01 van Poly Haven CC0; film.json: paard 520 mm hoog, Split to fit 12 stukken, 51 pennen, Check alles groen,
# Export parts schreef piece_01 tot piece_13.stl plus pennen). Stille lus 1920x1080, 30 bps: links kop en drie stappen, rechts het 3D-venster.
# Gebruik: python3 maak_cuts.py <map met opname-ruw.mp4> <uitmap>
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont
RAUW = os.path.join(sys.argv[1], 'opname-ruw.mp4'); UIT = sys.argv[2]; os.makedirs(UIT, exist_ok=True)
TMP = os.path.join(UIT, '_tekst'); os.makedirs(TMP, exist_ok=True)
I = '/usr/share/fonts/opentype/inter/Inter-%s.otf'
def F(stijl, maat): return ImageFont.truetype(I % stijl, maat)
CREME, GOUD, ZACHT, DONKER, VOETK = (255, 246, 230), (255, 205, 96), (206, 194, 222), (46, 31, 58), (170, 156, 188)
DIEP = (30, 20, 40)
# stukken uit de ruwe opname (van, tot, snelheid, crop-x). Tijden uit film.json en GEZIEN: paard steekt boven het bed uit 7 tot 17;
# paard gekozen 25,8, Split to fit 29,8, stukken in kleur tot 43; Check 87,4, alles groen 89,7, Exploded view 95,3, Export parts 100,4.
HOUD = 2.2                      # opening: voor/na-bord (blinde test 22:46: bedkader en resultaat laten zien, minder tekst), vastgehouden
OPEN = 34.0
# nakeuring Daan (#1117): paard groter (schaal 1,33 in plaats van 1,04), per stuk een eigen uitsnede rond het paard (crop-x, crop-y, en voor stuk 1 een bredere uitsnede, want daar draait het beeld en steekt de manen boven uit).
STUK = [(9.0, 16.5, 3.0, 380, 70, 860), (25.0, 33.0, 1.6, 180, 160), (89.5, 100.5, 2.5, 250, 170)]
CW, CH = 812, 782               # uitsnede uit de ruwe 1920x1080: alleen het 3D-venster
VW, VH, VX, VY = 1080, 1040, 820, 20
duur = [(b - a) / s for a, b, s, *_ in STUK]
t1 = HOUD + duur[0]; t2 = t1 + duur[1]; TOT = t2 + duur[2]
STAP = [("Too big?", "it sticks out of your printer bed"),
        ("Split to fit", "one click: parts with pins and holes"),
        ("Check and export", "green: it fits, one STL per part")]
def bord(actief, naam):
    im = Image.new('RGB', (1920, 1080), DIEP); d = ImageDraw.Draw(im)
    for y in range(1080):  # zachte verloop naar rechts onder
        c = tuple(int(DIEP[i] + (DONKER[i] - DIEP[i]) * y / 1080) for i in range(3)); d.line([(0, y), (1920, y)], fill=c)
    L = 96
    d.text((L, 92), "CLICK CUTS  ·  BLENDER ADD-ON", font=F('SemiBold', 26), fill=ZACHT, anchor='lm')
    d.text((L, 196), "Too big to print?", font=F('ExtraBold', 74), fill=CREME, anchor='ls')
    d.text((L, 286), "One click.", font=F('ExtraBold', 74), fill=GOUD, anchor='ls')
    d.text((L, 352), "Cuts your model into parts that fit", font=F('Medium', 30), fill=ZACHT, anchor='ls')
    d.text((L, 394), "your printer bed, pins and holes added.", font=F('Medium', 30), fill=ZACHT, anchor='ls')
    y = 520
    for i, (kop, regel) in enumerate(STAP):
        aan = i == actief
        if aan: d.rounded_rectangle((L - 24, y - 20, VX - 44, y + 118), 26, fill=GOUD)
        d.ellipse((L, y + 8, L + 72, y + 80), fill=DONKER if aan else (70, 52, 86))
        d.text((L + 36, y + 44), str(i + 1), font=F('ExtraBold', 40), fill=GOUD if aan else VOETK, anchor='mm')
        d.text((L + 104, y + 36), kop, font=F('ExtraBold', 42), fill=DONKER if aan else CREME, anchor='lm')
        d.text((L + 104, y + 86), regel, font=F('Medium', 27), fill=DONKER if aan else VOETK, anchor='lm')
        y += 160
    d.text((L, 1036), "Real Blender recording, sped up. Horse Statue 01, Poly Haven (CC0).", font=F('Medium', 19), fill=VOETK, anchor='ls')
    # lijst om het venster
    d.rounded_rectangle((VX - 10, VY - 10, VX + VW + 10, VY + VH + 10), 28, fill=GOUD)
    im.save(naam)
for i in range(-1, 3): bord(i, f'{TMP}/bord{i + 1}.png')  # bord0: zonder actieve stap (onder het openingsbord)
# openingsbord: twee echte beelden uit dezelfde opname. Voor (12,0 s): grijs paard, 520 mm hoog, steekt ver boven het oranje bedkader uit.
# Na (96,0 s): Check groen, Exploded view, 13 delen uit elkaar met pennen. Alleen uitgesneden en geschaald.
def opening(naam):
    im = Image.new('RGB', (1920, 1080), DIEP); d = ImageDraw.Draw(im)
    for y in range(1080):
        c = tuple(int(DIEP[i] + (DONKER[i] - DIEP[i]) * y / 1080) for i in range(3)); d.line([(0, y), (1920, y)], fill=c)
    d.text((960, 70), "CLICK CUTS  ·  BLENDER ADD-ON", font=F('SemiBold', 26), fill=ZACHT, anchor='mm')
    kop1, kop2 = "Too big to print? ", "One click."
    f = F('ExtraBold', 80); w1 = d.textlength(kop1, font=f); w2 = d.textlength(kop2, font=f); x = 960 - (w1 + w2) / 2
    d.text((x, 178), kop1, font=f, fill=CREME, anchor='ls'); d.text((x + w1, 178), kop2, font=f, fill=GOUD, anchor='ls')
    PW, PH, PY = 800, 760, 230
    for j, (t, box, lab, rand) in enumerate([(12.0, (390, 110, 1294, 890), "Before: sticks out of the bed", (110, 98, 124)),
                                             (96.0, (140, 195, 1044, 975), "After: 13 parts that fit, pins added", GOUD)]):
        png = f'{TMP}/open{j}.png'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', RAUW, '-frames:v', '1', png], check=True)
        px = 120 + j * (PW + 80)
        d.rounded_rectangle((px - 8, PY - 8, px + PW + 8, PY + PH + 8), 28, fill=rand)
        fr = Image.open(png).convert('RGB').crop(box).resize((PW, PH - 70), Image.LANCZOS)
        vak = Image.new('RGB', (PW, PH), (40, 40, 40)); vak.paste(fr, (0, 0))
        mk = Image.new('L', (PW, PH), 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, PW - 1, PH - 1), 22, fill=255)
        im.paste(vak, (px, PY), mk)
        d.rounded_rectangle((px, PY + PH - 70, px + PW, PY + PH), 22, fill=rand)
        d.rectangle((px, PY + PH - 70, px + PW, PY + PH - 40), fill=rand)
        d.text((px + PW / 2, PY + PH - 35), lab, font=F('ExtraBold', 34), fill=DONKER if j else CREME, anchor='mm')
    # pijl tussen de twee
    d.polygon([(944, 570), (944, 630), (978, 600)], fill=GOUD)
    d.text((960, 1040), "Real Blender recording. Horse Statue 01, Poly Haven (CC0).", font=F('Medium', 19), fill=VOETK, anchor='ms')
    im.save(naam)
# ronde 4 (7 dec 23:55): het voor/na-bord verloor twee keer van onze eigen Gumroad-cover (blinde test 23:51, Gemini 2,5). Die cover is
# hetzelfde idee als render en wint steeds, dus de film opent nu met precies dat beeld (ontwerp/cuts-hoofdbeeld/beelden/paard-1920x1080.jpg,
# render via de echte Split to fit, GESLAAGD in eerdere blinde tests) en vloeit daarna in de echte opname. Het voor/na-bord blijft hierboven als reserve.
HELD = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../cuts-hoofdbeeld/beelden/paard-1920x1080.jpg')
Image.open(HELD).convert('RGB').resize((1920, 1080)).save(f'{TMP}/opening.png')
# masker met ronde hoeken voor de opname
m = Image.new('L', (VW, VH), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, VW - 1, VH - 1), 20, fill=255); m.save(f'{TMP}/masker.png')
# elk stuk een eigen invoer met -ss (zoeken in de invoer), anders houdt ffmpeg de hele opname in het geheugen
# invoer: 0 tot 3 de borden, 4 het masker, 5 het openingsbord, 6 en verder de stukken uit de opname
inp = []
for i in range(4): inp += ['-loop', '1', '-framerate', '30', '-t', f'{TOT:.3f}', '-i', f'{TMP}/bord{i}.png']
inp += ['-loop', '1', '-framerate', '30', '-t', f'{TOT:.3f}', '-i', f'{TMP}/masker.png']
OPENIN = 5  # het openingsbord is invoer 5, de stukken schuiven een plek op
inp += ['-loop', '1', '-framerate', '30', '-t', f'{TOT:.3f}', '-i', f'{TMP}/opening.png']
fl = ''; delen = []
def knip(j, a, b, s, cx, cy, cw=CW, extra=''):
    global inp
    inp += ['-ss', f'{a:.3f}', '-t', f'{b - a:.3f}', '-i', RAUW]
    return (f"[{5 + j + 1}:v]setpts=(PTS-STARTPTS)/{s},fps=30,crop={cw}:{round(cw * CH / CW)}:{cx}:{cy},"
            f"scale={VW}:{VH}:flags=lanczos{extra},format=yuv420p,setsar=1[s{j}];")
fl += knip(0, STUK[0][0], STUK[0][0] + 0.08, 1.0, STUK[0][3], STUK[0][4], STUK[0][5], f',tpad=stop_mode=clone:stop_duration={HOUD},trim=duration={HOUD}'); delen.append('[s0]')
for j, (a, b, s, cx, cy, *w) in enumerate(STUK, 1): fl += knip(j, a, b, s, cx, cy, *w); delen.append(f'[s{j}]')
fl += f"{''.join(delen)}concat=n={len(delen)}:v=1:a=0,format=rgba[v];[4:v]format=gray[mk];[v][mk]alphamerge[vr];"
fl += f"[1:v][2:v]overlay=0:0:enable='between(t,{t1},{t2})'[b1];[b1][3:v]overlay=0:0:enable='gte(t,{t2})'[b2];"
fl += f"[b2][1:v]overlay=0:0:enable='lt(t,{HOUD})'[b3];[b3][vr]overlay={VX}:{VY}:shortest=1[b4];[{OPENIN}:v]format=rgba,fade=t=out:st={HOUD - 0.3:.2f}:d=0.3:alpha=1[op];[b4][op]overlay=0:0[uit]"
mp4 = os.path.join(UIT, 'cuts-cover-lus-1920x1080.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', fl, '-map', '[uit]', '-an', '-r', '30', '-t', f'{TOT:.3f}',
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', mp4], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mp4, '-frames:v', '1', '-q:v', '2', os.path.join(UIT, 'cuts-cover-eerste-1920x1080.jpg')], check=True)
print('stap 2 vanaf', round(t1, 2), 'stap 3 vanaf', round(t2, 2), 'totaal', round(TOT, 2))
