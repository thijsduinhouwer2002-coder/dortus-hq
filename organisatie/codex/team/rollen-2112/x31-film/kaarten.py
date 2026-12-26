"""Kaart voor stap 1: twee bestanden met het figuur erop, avatar.vrm wordt avatar.glb. python3 kaarten.py <beeldmap>
Het plaatje op de bestanden komt uit onze eigen opname (ui/A1/draai.jpg); er wordt geen scherm van een ander programma nagemaakt."""
import os, sys
from PIL import Image, ImageDraw
import montage as m
M = sys.argv[1]; UIT = f"{M}/kaart-bestand.png"; m.kaart_beeld("", [], UIT); im = Image.open(UIT).convert("RGB"); d = ImageDraw.Draw(im)
bron = f"{M}/ui/A1/draai.jpg"; foto = Image.open(bron).convert("RGB") if os.path.exists(bron) else None
def bestand(cx, eind, kleur):
    b, h, y, v = 330, 420, 210, 84; x = cx - b // 2; vel = [(x, y), (x + b - v, y), (x + b, y + v), (x + b, y + h), (x, y + h)]; d.polygon(vel, fill=(236, 240, 246)); d.polygon([(x + b - v, y), (x + b - v, y + v), (x + b, y + v)], fill=(182, 192, 208))
    if foto: k = foto.width / 1920; f = foto.crop([round(q * k) for q in (400, 230, 1000, 830)]).resize((270, 270), Image.LANCZOS); im.paste(f, (x + 30, y + 115))      # 3D-venster, midden
    f1 = m.font(74, "Bold"); w = f1.getlength("avatar") + f1.getlength(eind); d.text((cx - w / 2, 740), "avatar", font=f1, fill=m.WIT, anchor="ls"); d.text((cx - w / 2 + f1.getlength("avatar"), 740), eind, font=f1, fill=kleur, anchor="ls")
bestand(560, ".vrm", m.GRIJS); bestand(1360, ".glb", m.CYAAN)
d.line((860, 420, 1030, 420), fill=m.CYAAN, width=16); d.polygon([(1020, 376), (1096, 420), (1020, 464)], fill=m.CYAAN)
im.save(UIT); print("kaart:", UIT)
