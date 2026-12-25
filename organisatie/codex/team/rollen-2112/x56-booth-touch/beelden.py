"""X56: BOOTH-beelden Click Together, alleen Pillow, uit bestaande renders. python beelden.py <x46g-map> <NotoSansJP.ttf> <uitmap>"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
G, FT, U = sys.argv[1:4]
CREME, INKT, ROOD, GROEN, GEEL = (255, 248, 238), (24, 33, 52), (178, 52, 42), (22, 110, 66), (255, 214, 92)
def F(g):
    f = ImageFont.truetype(FT, g); f.set_variation_by_axes([800]); return f
def O(p): return Image.open(f"{G}/{p}").convert("RGB")
def snij(i, box, maat):
    w, h = maat; r = i.crop(box); assert abs(r.width / r.height - w / h) < .03, (r.size, maat)
    q = w / r.width; r = r.resize(maat, Image.LANCZOS)
    return r.filter(ImageFilter.UnsharpMask(1.6, 70, 2)) if q > 1.3 else r
def kop(d, t, g=92, y=72):
    while d.textlength(t, font=F(g)) > 1140: g -= 2
    d.text((600, y), t, font=F(g), fill=INKT, anchor="mm")
def chip(d, x, y, t, g, vul, an="la", kl="white"):
    f = F(g); w = d.textlength(t, font=f) + g * .9; h = round(g * 1.55)
    if an[0] == "r": x -= w
    if an[1] == "d": y -= h
    d.rounded_rectangle((x, y, x + w, y + h), h // 4, fill=vul); d.text((x + w / 2, y + h / 2), t, font=f, fill=kl, anchor="mm")
def klein(d, t, x=1190, y=1192, an="rs"): d.text((x, y), t, font=F(24), fill="white", anchor=an, stroke_width=3, stroke_fill=INKT)
def doek(): b = Image.new("RGB", (1200, 1200), CREME); return b, ImageDraw.Draw(b)
def bewaar(b, n):
    os.makedirs(U, exist_ok=True); b.save(f"{U}/{n}", quality=88, optimize=True, progressive=True); print(n, os.path.getsize(f"{U}/{n}") // 1024, "kB")

# 1 hoofdbeeld: zelfde beeld, onderregel als band zodat hij op 200 pixels leest
b = O("booth/1-hoofdbeeld.jpg"); d = ImageDraw.Draw(b); d.rectangle((0, 1062, 1200, 1200), fill=INKT)
d.text((600, 1128), "無料 Blenderアドオン", font=F(96), fill=GEEL, anchor="mm"); klein(d, "3Dレンダー", 1190, 1050); bewaar(b, "1-hoofdbeeld.jpg")

# 2 start boven, resultaat onder
b, d = doek(); kop(d, "ボタンを1回押すだけ"); h = 524; s = O("site/touch/start-and-result-ja.jpg"); hf = O("keuze/high-five-1280x720.jpg")
b.paste(snij(s, (0, 60, 1094, 60 + round(1094 * h / 1200)), (1200, h)), (0, 144)); b.paste(snij(hf, (40, 66, 1280, 66 + round(1240 * h / 1200)), (1200, h)), (0, 676))
d.polygon([(530, 640), (670, 640), (600, 720)], fill=GEEL, outline=INKT, width=5)
chip(d, 812, 158, "押す前", 60, INKT, "ra"); chip(d, 20, 1180, "押したあと", 60, GROEN, "ld"); klein(d, "3Dレンダー・笑顔と目線はあとから追加"); bewaar(b, "2-start-en-resultaat.jpg")

# 3 zweven boven, raken onder
b, d = doek(); kop(d, "浮いた手が、触れる"); z = O("site/touch/floating-and-touching-ja.jpg"); hh = round(796 * h / 1200)
b.paste(snij(z, (0, 226, 796, 226 + hh), (1200, h)), (0, 144)); b.paste(snij(z, (804, 226, 1600, 226 + hh), (1200, h)), (0, 676))
chip(d, 1180, 164, "浮いている（再現）", 56, ROOD, "ra"); chip(d, 1180, 696, "触れている", 60, GROEN, "ra"); klein(d, "3Dレンダー"); bewaar(b, "3-zweven-en-raken.jpg")

# 4 handdruk en opgevangen vuist
b, d = doek(); kop(d, "握手も、パンチも"); p = O("site/touch/six-poses-ja.jpg"); hh = round(592 * h / 1200)
b.paste(snij(p, (604, 34, 1196, 34 + hh), (1200, h)), (0, 144)); b.paste(snij(p, (4, 688, 596, 688 + hh), (1200, h)), (0, 676))
chip(d, 20, 164, "握手", 60, INKT); chip(d, 20, 692, "パンチを受け止める", 52, INKT); klein(d, "3Dレンダー"); bewaar(b, "4-handdruk-en-vuist.jpg")

# 5 zes houdingen met uitslag
b, d = doek(); kop(d, "6つのポーズ、テスト結果", 88, 62); W, H, S = 397, 474, 58
V = [("手をつなぐ", INKT), ("握手", INKT), ("ハイタッチ", INKT), ("パンチを受け止める", INKT), ("ハグ：失敗あり", ROOD), ("肩に腕：失敗例", ROOD)]
for k, (t, kl) in enumerate(V):
    x0 = (3, 603, 1203)[k % 3]; y0 = (3, 678)[k // 3]; bw = round(592 * W / H); mid = {0: 290, 1: 317, 2: 280, 3: 287, 4: 295, 5: 280}[k]; l = min(max(x0 + mid - bw // 2, x0), x0 + 592 - bw)
    x = (0, 401, 803)[k % 3]; y = 126 + k // 3 * (H + S); b.paste(snij(p, (l, y0, l + bw, y0 + 592), (W, H)), (x, y)); g = 42
    while d.textlength(t, font=F(g)) > W - 8: g -= 1
    d.text((x + W / 2, y + H + S / 2 - 2), t, font=F(g), fill=kl, anchor="mm")
klein(d, "3Dレンダー", 1190, 692); bewaar(b, "5-zes-houdingen.jpg")
# kijkblad op 200 pixels, niet plaatsen
K = Image.new("RGB", (5 * 210, 200), "white")
for k, n in enumerate(sorted(q for q in os.listdir(U) if q[0] in "12345" and q.endswith(".jpg"))): K.paste(Image.open(f"{U}/{n}").resize((200, 200), Image.LANCZOS), (k * 210, 0))
K.save(sys.argv[4] if len(sys.argv) > 4 else f"{U}/kijk200.png")
