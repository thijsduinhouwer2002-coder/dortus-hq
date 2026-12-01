# Ronde 2 nieuw begin (Daan #753): beeld 0 houden, daarna meteen naar de eerste handeling knippen.
# Gebruik: python3 knip_r2.py bron.mp4 doel.mp4 "0,28-625" [kader_van_beeld:y1:y2:x1:x2 kader_op=a-b]
# Lijst = beeldnummers uit de bron in de volgorde waarin ze in de nieuwe film komen.
# Optie KADER=0:180:483:22:1062 plakt het tekstkader van beeld 0 over de beelden in KADER_OP (bijv. 405-447),
# zodat de hookvraag blijft staan terwijl daaronder de echte opname doorloopt.
# Geluid: dezelfde muziek vanaf 0 doorlopend (er zitten geen klikken aan het beeld vast), aan het eind 0,5 s uitgefaded.
import cv2, sys, os, subprocess, numpy as np
src, dst, lijst = sys.argv[1], sys.argv[2], sys.argv[3]
volg = []
for deel in lijst.split(','):
    if '-' in deel:
        a, b = map(int, deel.split('-')); volg += list(range(a, b + 1))
    else:
        volg.append(int(deel))
kader = os.environ.get('KADER'); kader_op = set()
if kader:
    kb, y1, y2, x1, x2 = map(int, kader.split(':'))
    a, b = map(int, os.environ['KADER_OP'].split('-')); kader_op = set(range(a, b + 1))
nodig = set(volg)
# Eerste ronde: beelden die eerder in de film komen dan een lager beeldnummer (bijv. 405-447 vóór 28) apart bewaren.
vroeg = {volg[k] for k in range(len(volg) - 1) if volg[k] > min(volg[k + 1:])}
cache = {}
if vroeg:
    c0 = cv2.VideoCapture(src); j = 0
    while j <= max(vroeg):
        ok, f = c0.read()
        if not ok: break
        if j in vroeg: cache[j] = f
        j += 1
cap = cv2.VideoCapture(src); W = int(cap.get(3)); H = int(cap.get(4))
# Lees één keer en bewaar alleen beelden die vóór hun bronvolgorde nodig zijn; de rest stroomt.
pos_in_volg = {}
for k, n in enumerate(volg): pos_in_volg.setdefault(n, []).append(k)
uit = {}  # positie -> beeld, voor wat nog niet geschreven kan worden
enc = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', '30', dst + '.beeld.mp4'], stdin=subprocess.PIPE)
volgende = 0; i = 0; kaderbeeld = None
while volgende < len(volg):
    ok, f = cap.read()
    if not ok: break
    if kader and i == kb: kaderbeeld = f[y1:y2, x1:x2].copy()
    if i in nodig and i not in vroeg:
        g = f
        if i in kader_op:
            g = f.copy(); g[y1:y2, x1:x2] = kaderbeeld
        for k in pos_in_volg[i]: uit[k] = g
    for j in list(cache):
        if kaderbeeld is not None or not kader:
            g = cache.pop(j)
            if j in kader_op: g = g.copy(); g[y1:y2, x1:x2] = kaderbeeld
            for k in pos_in_volg[j]: uit[k] = g
    while volgende in uit:
        enc.stdin.write(uit.pop(volgende).tobytes()); volgende += 1
    i += 1
enc.stdin.close(); enc.wait()
n = len(volg); dur = n / 30
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', dst + '.beeld.mp4', '-i', src, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                '-af', f'atrim=0:{dur:.4f},afade=t=out:st={dur-0.5:.4f}:d=0.5', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', dst], check=True)
os.remove(dst + '.beeld.mp4'); print('beelden', n, 'lengte', round(dur, 2))
