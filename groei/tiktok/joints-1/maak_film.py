# Joints you can print? Part 1 (#1171): echte opname van de gratis gewricht-maker (dortus.com/tools/joint/, voorbeeldarm Dortus CC0),
# daarna de twee echte STL's uit de tool doorgesneden: bal zakt in de kom en kantelt (bewijs.mjs). Stil, 1080x1920, 30 bps.
import subprocess, json, os
os.makedirs('tekst', exist_ok=True)
from PIL import Image, ImageDraw, ImageFont
B = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; S = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
t = dict(json.load(open('rauw/tijden.json')))
HOOK = 1.5
B1, B2, SN1 = t['klik-voorbeeld'] - 0.5, t['klaar'] + 0.5, 1.35          # arm laden, klikken, Make joint
ND = 84                                                                   # twee delen in de kijker met de uitslag (rauw/delen, 2x scherp)
NB = 210
DB, DC, DD, DE = (B2 - B1) / SN1, ND / 30, NB / 30, 2.8
def bord(txt, naam, y=1700, maat=74):
    im = Image.new('RGBA', (1080, 1920), (0,0,0,0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(B, maat)
    bb = d.multiline_textbbox((0,0), txt, font=f, align='center', spacing=14); w, h = bb[2]-bb[0], bb[3]-bb[1]
    x, yy = (1080-w)//2, y - h//2
    d.rectangle((0, yy-40, 1080, yy+h+52), fill=(19,33,58,255))
    d.multiline_text((x, yy-bb[1]), txt, font=f, fill='white', align='center', spacing=14); im.save(naam)
oB = lambda x: HOOK + (x - B1) / SN1
s0 = HOOK + DB + DC
subs = [("Load your STL.\nClick where it should bend.", HOOK, oB(t['make']) - 0.15, 1720),
        ("Hit Make joint.", oB(t['make']) - 0.15, HOOK + DB, 1720),
        ("Ball on one part.\nSocket on the other.", HOOK + DB, s0, 1640),
        ("Cut in half:\nthe ball sits in the socket.", s0, s0 + DD * 0.5, 1640),
        ("0.20 mm clearance.\nRoom to tilt 30° each way.", s0 + DD * 0.5, s0 + DD, 1640)]
for i, s in enumerate(subs): bord(s[0], f'tekst/sub{i}.png', y=s[3])
im = Image.new('RGBA', (1080, 1920), (0,0,0,0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(B, 112)
txt = "Want your\nprint to move?"; bb = d.multiline_textbbox((0,0), txt, font=f, align='center', spacing=10)
w, h = bb[2]-bb[0], bb[3]-bb[1]; x, y = (1080-w)//2, 230
d.rounded_rectangle((x-50, y-40, x+w+50, y+h+56), 34, fill=(255,214,10,245))
d.multiline_text((x, y-bb[1]), txt, font=f, fill=(19,33,58), align='center', spacing=10); im.save('tekst/hook.png')
im = Image.new('RGBA', (1080, 1920), (0,0,0,0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(B, 54)
d.rounded_rectangle((420, 70, 660, 154), 22, fill=(88,71,212,255)); d.text((540, 112), "PART 1", font=f, fill='white', anchor='mm'); im.save('tekst/part.png')
im = Image.new('RGB', (1080, 1920), (19,33,58)); d = ImageDraw.Draw(im)
d.text((540, 640), "Add a ball joint", font=ImageFont.truetype(B, 104), fill='white', anchor='mm')
d.text((540, 775), "free, in your browser", font=ImageFont.truetype(B, 92), fill='white', anchor='mm')
d.rounded_rectangle((90, 930, 990, 1090), 30, fill=(255,214,10))
d.text((540, 1010), "dortus.com/tools/joint", font=ImageFont.truetype(B, 76), fill=(19,33,58), anchor='mm')
d.text((540, 1210), "No Blender. Nothing uploaded.", font=ImageFont.truetype(S, 58), fill=(200,208,230), anchor='mm')
d.text((540, 1330), "Joints you can print? Part 1", font=ImageFont.truetype(S, 46), fill=(150,160,190), anchor='mm')
im.save('tekst/eind.png')
# hook: het kantelbeeld uit het bewijs (beeld 150), 1,5 s stil met een lichte zoom
inp = ['-loop', '1', '-framerate', '30', '-t', str(HOOK), '-i', 'rauw/bewijs/150.png', '-i', 'rauw/opname.webm', '-framerate', '30', '-i', 'rauw/bewijs/%03d.png', '-framerate', '30', '-i', 'rauw/delen/%03d.png']
for n in ['hook', 'part', 'sub0', 'sub1', 'sub2', 'sub3', 'sub4']: inp += ['-loop', '1', '-t', '30', '-i', f'tekst/{n}.png']
inp += ['-loop', '1', '-framerate', '30', '-t', str(DE), '-i', 'tekst/eind.png']
V = 'fps=30,scale=1080:1920:flags=lanczos,format=yuv420p,setsar=1'
fl = f"[0:v]scale=1080:1920,zoompan=z='1+0.08*on/45':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=30,{V}[A];"
fl += f"[2:v]setpts=PTS-STARTPTS,{V}[D];"
fl += f"[1:v]trim=start={B1}:end={B2},setpts=(PTS-STARTPTS)/{SN1},crop=540:960:0:0,{V}[Bv];"
fl += f"[3:v]setpts=PTS-STARTPTS,{V}[Cv];"
fl += "[A][Bv][Cv][D]concat=n=4:v=1:a=0[m0];[m0][5:v]overlay=0:0:shortest=1:enable='lt(t,1.5)'[m1];"
fl += f"[m1][4:v]overlay=0:0:shortest=1:enable='lt(t,{HOOK})'[w0];"
cur = 'w0'
for i, s in enumerate(subs):
    fl += f"[{cur}][{6+i}:v]overlay=0:0:shortest=1:enable='between(t,{s[1]:.2f},{s[2]:.2f})'[w{i+1}];"; cur = f'w{i+1}'
fl += f"[11:v]{V}[e];[{cur}]setsar=1[m];[m][e]concat=n=2:v=1:a=0[uit]"
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', fl, '-map', '[uit]', '-an', '-r', '30', '-c:v', 'libx264',
                '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', 'film-stil.mp4'], check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','film-stil.mp4','-frames:v','1','eerste-beeld.png'], check=True)
print('delen (s):', HOOK, round(DB,2), round(DC,2), round(DD,2), DE, 'subs', [(s[0][:24], round(s[1],2), round(s[2],2)) for s in subs])
