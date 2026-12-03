# Voorwaarde Daan #785: de lege gele loep (beeld 361 t/m 410, 12,03 tot 13,67 s) weg.
# De scène staat daar stil; de strook onder de loep (rij 1425 t/m 1545) komt uit beeld 411,
# het eerste beeld zonder loep van dezelfde opname. Geluid ongewijzigd gekopieerd.
# Gebruik: python3 loep53.py <oud.mp4> <nieuw.mp4>
import subprocess, sys
import numpy as np
OUD, NIEUW = sys.argv[1], sys.argv[2]
W, H, A, B, Y0, Y1, BRON = 1080, 1920, 361, 410, 1425, 1546, 411
lees = subprocess.Popen(['ffmpeg','-v','error','-i',OUD,'-f','rawvideo','-pix_fmt','rgb24','-'], stdout=subprocess.PIPE)
fr = []
while True:
    b = lees.stdout.read(W*H*3)
    if len(b) < W*H*3: break
    fr.append(np.frombuffer(b, np.uint8).reshape(H, W, 3).copy())
lap = fr[BRON][Y0:Y1].copy()
for n in range(A, B+1): fr[n][Y0:Y1] = lap
sch = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-',
    '-i',OUD,'-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',
    '-c:a','copy','-movflags','+faststart',NIEUW], stdin=subprocess.PIPE)
for f in fr: sch.stdin.write(f.tobytes())
sch.stdin.close(); sch.wait()
print('beelden', len(fr), 'vervangen', B-A+1)
