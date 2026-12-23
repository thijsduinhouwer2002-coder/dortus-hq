"""Tekst op de beelden en er een mp4 van maken. Geen Blender nodig, wel ffmpeg.
  python montage.py <werkmap> <film> <map met beeld_0000.png ...> <uit.mp4>
MUZIEK=<bestand> zet er rustige, rechtenvrije muziek onder; zonder MUZIEK heeft de film geen geluid. Nooit een nagemaakt klikgeluid."""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
sys.dont_write_bytecode = True
import beweging as B
FONT = "C:/Windows/Fonts/seguisb.ttf"; DONKER, LICHT = (62, 30, 20), (255, 246, 232)
def lettertype(m): return ImageFont.truetype(FONT, m)
def tekstbeeld(film, n):
    """Doorzichtig beeld van 1080 x 1920 met de zin, de nummers en altijd klein '3D render'."""
    im = Image.new("RGBA", (B.BR, B.HO), (*LICHT, 0)); t = n / B.FPS; stukken = []
    for z in film.f["tekst"]:
        if z["van"] <= t < z["tot"]: stukken.append((z["zin"], B.BR / 2, 285, 92 if len(z["zin"]) < 24 else 84, "ma"))
    st = film.staat(n)
    for nr, x, h in st.get("nummers", []): p = B.projectie([[x, 0, h - 96]], st["cam"])[0]; stukken.append((str(nr), p[0], p[1], 46, "ma"))
    stukken.append(("3D render", B.BR / 2, 262, 36, "ms"))
    gloed = Image.new("L", im.size, 0); g = ImageDraw.Draw(gloed)
    for zin, x, y, m, anker in stukken: soort = dict(anchor=anker) if "\n" not in zin else dict(anchor="ma", align="center"); g.multiline_text((x, y), zin, font=lettertype(m), fill=255, stroke_width=7, spacing=6, **soort)
    im.putalpha(gloed.filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v * 0.72))); boven = Image.new("RGBA", im.size, (*DONKER, 0)); d = ImageDraw.Draw(boven)
    for zin, x, y, m, anker in stukken: soort = dict(anchor=anker) if "\n" not in zin else dict(anchor="ma", align="center"); d.multiline_text((x, y), zin, font=lettertype(m), fill=(*DONKER, 255), spacing=6, **soort)
    return Image.alpha_composite(im, boven)
def blad():
    """Overzicht van de tien proefbeelden met de tekst erop: python montage.py blad <werkmap> <film> <map>"""
    werk, nr, map_ = sys.argv[2:5]; F = B.Film(nr, werk); vel = Image.new("RGB", (5 * 360, 2 * 640))
    for j, n in enumerate(B.proefbeelden(F)):
        p = os.path.join(map_, f"beeld_{n:04d}.png")
        if not os.path.exists(p): continue
        im = Image.open(p).convert("RGB").resize((B.BR, B.HO), Image.LANCZOS); t = tekstbeeld(F, n); im.paste(t, (0, 0), t); vel.paste(im.resize((360, 640), Image.LANCZOS), (j % 5 * 360, j // 5 * 640))
    uit = os.path.join(map_, "blad.jpg"); vel.save(uit, quality=90); print(f"[montage] nakijken op telefoonmaat: {uit}")
def main():
    if len(sys.argv) == 5 and sys.argv[1] == "blad": return blad()
    if len(sys.argv) != 5: sys.exit(__doc__)
    werk, nr, map_, uit = sys.argv[1:]; F = B.Film(nr, werk); mist = [n for n in range(F.N) if not os.path.exists(os.path.join(map_, f"beeld_{n:04d}.png"))]
    if mist: sys.exit(f"[montage] {len(mist)} van de {F.N} beelden ontbreken, eerste: {mist[0]}. Draai eerst: bash film.sh vol {nr}")
    muziek = os.environ.get("MUZIEK", ""); duur = F.N / B.FPS
    if muziek and not os.path.isfile(muziek): sys.exit(f"[montage] muziek niet gevonden: {muziek}")
    geluid = ["-stream_loop", "-1", "-i", muziek] if muziek else []; op = ["-map", "1:a", "-af", f"loudnorm=I=-18:TP=-2,afade=t=in:d=0.2,afade=t=out:st={duur - 0.4:.2f}:d=0.4", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-t", f"{duur:.4f}"] if muziek else ["-an"]
    deel = uit + ".deel.mp4"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{B.BR}x{B.HO}", "-framerate", str(B.FPS), "-i", "-", *geluid, "-map", "0:v", *op, "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-threads", "2",
                          "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-movflags", "+faststart", deel], stdin=subprocess.PIPE)
    vorig, laag, vel = None, None, Image.new("RGB", (6 * 216, 2 * 384)); kies = [round(i * (F.N - 1) / 11) for i in range(12)]
    try:
        for n in range(F.N):
            sleutel = (tuple(z["van"] <= n / B.FPS < z["tot"] for z in F.f["tekst"]), bool(F.staat(n).get("nummers")))
            if sleutel != vorig: laag, vorig = tekstbeeld(F, n), sleutel
            im = Image.open(os.path.join(map_, f"beeld_{n:04d}.png")).convert("RGB")
            if im.size != (B.BR, B.HO): im = im.resize((B.BR, B.HO), Image.LANCZOS)
            im.paste(laag, (0, 0), laag); p.stdin.write(im.tobytes())
            if n == 0: im.save(os.path.splitext(uit)[0] + "-eerste.jpg", quality=92)
            if n in kies: j = kies.index(n); vel.paste(im.resize((216, 384), Image.LANCZOS), (j % 6 * 216, j // 6 * 384))
    finally: p.stdin.close(); code = p.wait()
    if code: sys.exit("[montage] ffmpeg gaf een fout")
    os.replace(deel, uit); vel.save(os.path.splitext(uit)[0] + "-blad.jpg", quality=90)
    k = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=width,height,r_frame_rate,nb_read_packets", "-of", "csv=p=0", uit], capture_output=True, text=True, check=True).stdout.strip()
    if k != f"{B.BR},{B.HO},{B.FPS}/1,{F.N}": sys.exit(f"[montage] FOUT: film is {k}")
    print(f"[montage] KLAAR {uit}: {duur:.1f} s, {'met muziek' if muziek else 'zonder geluid'}, nakijken: {os.path.splitext(uit)[0]}-blad.jpg")
if __name__ == "__main__": main()
