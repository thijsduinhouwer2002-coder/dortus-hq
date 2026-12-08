# TikTok-versie van de gekeurde YouTube-Short 'Too big for your bed?' (Regisseur, Daan ja #578, Short V4acsu2wQq8).
# Alleen het eindbeeld is anders: geen "Link in related video" en geen prijs (YouTube-dingen), wel dortus.com/click-cuts.
# Beeld en muziek komen uit de bestaande Short (muziek Mixkit, vrije licentie). Niets uit code behalve tekst op het eindbeeld.
import subprocess
from PIL import Image, ImageDraw, ImageFont
BRON = '../../../marketing/wachtrij/2026-12-03-yt-short-cuts-bed-stil.mp4'
KNIP, EIND = 17.17, 3.0           # tot vlak voor het oude eindbeeld (laatste 2,0 s plus 0,2 s overvloei), nieuw eindbeeld 3,0 s
B = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; S = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
subprocess.run(['ffmpeg','-v','error','-y','-ss',str(KNIP-0.05),'-i',BRON,'-frames:v','1','laatste.png'], check=True)
from PIL import ImageFilter, ImageEnhance
im = ImageEnhance.Brightness(Image.open('laatste.png').convert('RGB').filter(ImageFilter.GaussianBlur(18))).enhance(0.35)
d = ImageDraw.Draw(im)
d.text((540, 600), "Too big for your bed?", font=ImageFont.truetype(B, 84), fill='white', anchor='mm')
d.text((540, 760), "Click Cuts", font=ImageFont.truetype(B, 130), fill='white', anchor='mm')
d.text((540, 890), "for Blender", font=ImageFont.truetype(S, 70), fill=(200,208,230), anchor='mm')
d.rounded_rectangle((110, 1010, 970, 1170), 30, fill=(255,214,10))
d.text((540, 1090), "dortus.com/click-cuts", font=ImageFont.truetype(B, 74), fill=(19,33,58), anchor='mm')
d.text((540, 1290), "Link in bio", font=ImageFont.truetype(S, 56), fill=(200,208,230), anchor='mm')
im.save('eind.png')
T = KNIP + EIND
fl = (f"[0:v]trim=0:{KNIP},setpts=PTS-STARTPTS,fps=30,format=yuv420p,setsar=1[a];"
      f"[1:v]fps=30,scale=1080:1920,format=yuv420p,setsar=1[e];[a][e]xfade=transition=fade:duration=0.2:offset={KNIP-0.2}[v];"
      f"[0:a]atrim=0:{T},asetpts=PTS-STARTPTS,afade=t=out:st={T-1.8}:d=1.2,apad[au]")
subprocess.run(['ffmpeg','-v','error','-y','-i',BRON,'-loop','1','-framerate','30','-t',str(EIND+0.2),'-i','eind.png',
                '-filter_complex',fl,'-map','[v]','-map','[au]','-t',f'{T-0.2:.2f}','-r','30','-c:v','libx264','-preset','veryfast','-crf','18',
                '-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','film.mp4'], check=True)
