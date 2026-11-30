"""Maakt de 14 TikTok-.md's van issue #696 (Regisseur, 30 nov 2026). Controleert tekstlengte en hashtags."""
import re, sys
from pathlib import Path

RAW = "https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/marketing/wachtrij/"
REL = "https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/download/"
PRO = "https://dortus.com/tt/?utm_source=tiktok&utm_medium=video&utm_campaign={c}"
CJ = "https://dortus.com/click-joints/?utm_source=tiktok&utm_medium=video&utm_campaign={c}"
CC = "https://dortus.com/click-cuts/?utm_source=tiktok&utm_medium=video&utm_campaign={c}"
EBB = "https://dortus.com/ebb/?utm_source=tiktok&utm_medium=video&utm_campaign={c}"

# dag, naam, product, bestand, bron-md, lengte s, beelden, geluid, keuring, voorwaarde, tekst, doel
D = [
 ("01", "pro-rig-naar-figuur", "click-joints-pro", RAW + "2026-11-28-yt-short-pro-sale-v8c-geluid.mp4",
  "2026-11-28-yt-short-pro-sale-v8c.md", "16,9", 508, "-13,4 dB, piek -2,6 dB",
  "YouTube-Short zvXOQ5GpgF4 (1.282 weergaven, GEZIEN 30 nov). Daan ja #269 (v8c lost M1 op), eerste beeld GESLAAGD (set pro-sale-proces-v7/v8b)",
  "", "Rig in, poseable figure out: one click gives every joint a hinge or ball. Click Joints Pro: dortus.com/tt #blender #3dprinting #b3d #actionfigure", PRO),
 ("02", "cuts-draw-cut", "click-cuts", RAW + "2026-11-30-yt-short-cuts-draw-cut.mp4",
  "2026-11-30-yt-short-cuts-draw-cut.md", "16,0", 480, "-13,4 dB, piek -2,0 dB",
  "YouTube-Short lpwzHKMwZ-s (562 weergaven, GEZIEN 30 nov). Daan ja 8 #393, eerste beeld GESLAAGD (Gemini 1,5)",
  "", "No seam through the face? Draw your own cut with Click Cuts for Blender. dortus.com/click-cuts #blender #3dprinting #b3d #3dprint #blenderaddon", CC),
 ("03", "gratis-get-extensions", "click-joints (gratis)", RAW + "2026-11-30-yt-short-gratis-get-extensions.mp4",
  "2026-11-30-yt-short-gratis-get-extensions.md", "24,0", 721, "-13,4 dB, piek -2,1 dB",
  "Daan ja 8 #591, eerste beeld GESLAAGD (Gemini 1,0)",
  "", "Free ball joints for 3D printed figures: in Blender, Get Extensions, search Click Joints. #blender #3dprinting #b3d #articulated #blenderaddon", CJ),
 ("04", "pro-stl-knie", "click-joints-pro", RAW + "2026-12-02-yt-short-pro-stl-stil.mp4",
  "2026-12-02-yt-short-pro-stl-stil.md", "31,7", 951, "-13,6 dB, piek -1,5 dB",
  "Daan ja #502 (versie B), eerste beeld GESLAAGD (Gemini 1,0)",
  "", "STL with no rig? Click the knee, then Knee: a hinge with an end stop. Click Joints Pro: dortus.com/tt #blender #3dprinting #b3d #stl #actionfigure", PRO),
 ("05", "cuts-fittest", "click-cuts", RAW + "2026-12-01-yt-short-cuts-fittest.mp4",
  "2026-12-01-yt-short-cuts-fittest.md", "20,4", 612, "-13,4 dB, piek -2,1 dB",
  "Daan ja 8 #480, eerste beeld GESLAAGD (Gemini 1,5). Bestand zonder eindbeeld (de versie -eind zegt 'link in related video')",
  "", "Print one small block first and pick the clearance that fits your printer. Click Cuts: dortus.com/click-cuts #blender #3dprinting #b3d #3dprint #prusa", CC),
 ("06", "pro-een-knop", "click-joints-pro", RAW + "2026-12-06-tiktok-pro-een-knop-geluid.mp4",
  "2026-11-27-yt-short-pro-sale-een-knop.md", "24,9", 746, "-17,4 dB, piek -1,4 dB",
  "Origineel: Daan ja #111, eerste beeld GESLAAGD (Gemini 1,0, ChatGPT 1,0). TikTok-versie zonder sale: nakeuring Daan #702 en blinde test van het eerste beeld zonder geel plaatje (set pro-tiktok-zonder-sale)",
  "Alleen plaatsen als de nakeuring van Daan ja is en het eerste beeld zonder plaatje GESLAAGD staat.",
  "Still cutting your figure apart by hand? Figure from rig does it in one click. dortus.com/tt #blender #3dprinting #b3d #rigging #actionfigure", PRO),
 ("07", "gratis-stl-knie", "click-joints (gratis)", RAW + "2026-12-01-yt-short-gratis-stl-knie.mp4",
  "2026-12-01-yt-short-gratis-stl-knie.md", "20,9", 626, "-13,4 dB, piek -2,1 dB",
  "Daan ja 8 #606, eerste beeld GESLAAGD (Gemini 1,0)",
  "", "Figure STL that can't bend? Free Click Joints adds a ball joint: Blender, Get Extensions. #blender #3dprinting #b3d #stl #articulated", CJ),
 ("08", "cuts-bed", "click-cuts", RAW + "2026-12-08-tiktok-cuts-bed-geluid.mp4",
  "2026-12-03-yt-short-cuts-bed-stil.md", "17,2", 515, "-13,3 dB, piek -2,1 dB",
  "Origineel: Daan ja 8 #578, eerste beeld GESLAAGD. TikTok-versie: zelfde film tot beeld 515, eindbeeld ($19, 'Link in related video') eraf; niets nieuws in beeld, eerste beeld gelijk",
  "", "Too big for your bed? Click Cuts splits it into numbered parts with pins. dortus.com/click-cuts #blender #3dprinting #b3d #3dprint #bambulab", CC),
 ("09", "pro-mixamo", "click-joints-pro", RAW + "2026-12-09-tiktok-pro-mixamo-geluid.mp4",
  "2026-12-14-yt-short-pro-mixamo-stil.md", "24,9", 747, "-13,3 dB, piek -2,1 dB",
  "Origineel: Daan ja 8 #567, eerste beeld GESLAAGD (Gemini 1,0). TikTok-versie: zelfde film tot beeld 747, eindbeeld ('Link in related video') eraf; eerste beeld gelijk",
  "Pas plaatsen als Pro 1.2.12 of nieuwer in de winkel staat (zelfde voorwaarde als de YouTube-versie).",
  "Mixamo rig? Figure from rig reads the bone names and adds every joint. Click Joints Pro: dortus.com/tt #blender #mixamo #3dprinting #b3d #actionfigure", PRO),
 ("10", "cuts-paard", "click-cuts", RAW + "2026-12-01-yt-short-cuts-v8b.mp4",
  "2026-12-01-yt-short-cuts-paard.md", "17,2", 516, "-13,4 dB, piek -2,1 dB",
  "Daan ja 8 #292 (v8b verwerkt zijn twee kan-punten), eerste beeld GESLAAGD (Poppins, Gemini 1,0). Eindtekst 'Click Cuts, add-on for Blender', geen link",
  "", "Too big for your printer? One click splits it to fit your bed, with pins. dortus.com/click-cuts #blender #3dprinting #b3d #3dprint #blenderaddon", CC),
 ("11", "pro-eindstop", "click-joints-pro", RAW + "2026-12-11-tiktok-pro-eindstop-geluid.mp4",
  "2026-11-27-yt-short-pro-sale-eindstop.md", "23,9", 717, "-17,9 dB, piek -1,4 dB",
  "Origineel: Daan ja #111, eerste beeld (met inzet) GESLAAGD. TikTok-versie zonder sale: nakeuring Daan #702 en blinde test van het eerste beeld zonder geel plaatje (set pro-tiktok-zonder-sale)",
  "Alleen plaatsen als de nakeuring van Daan ja is en het eerste beeld zonder plaatje GESLAAGD staat.",
  "Knee bends too far? Click Joints Pro gives it an end stop from your rig. dortus.com/tt #blender #3dprinting #b3d #rigging #actionfigure", PRO),
 ("12", "ebb-dieren", "ebb", REL + "regisseur-25/ebb-dieren.mp4",
  "2026-11-26-yt-short-ebb-alle-dieren.md", "22,1", 663, "-18,4 dB, piek -4,4 dB",
  "Daan ja #118, eerste beeld GESLAAGD (Gemini 1,5, ChatGPT 1,0). Bestand eindigt niet op -geluid.mp4 maar heeft een geluidsspoor, geluid_check GOED",
  "", "Which sea animal breathes with you tonight? Ebb, breathing app for Garmin: search Ebb in Connect IQ. #garmin #breathing #breathwork #calm #smartwatch", EBB),
 ("13", "pro-rig-export", "click-joints-pro", RAW + "2026-12-13-tiktok-pro-rig-export-geluid.mp4",
  "2026-12-15-yt-short-pro-rig-export.md", "28,1", 843, "-13,4 dB, piek -2,1 dB",
  "Origineel: Daan ja 8 #640, eerste beeld GESLAAGD (Gemini 1,0). TikTok-versie: zelfde film tot beeld 843, eindbeeld ('Link in related video') eraf; eerste beeld gelijk",
  "Pas plaatsen als Pro 1.2.12 of nieuwer in de winkel staat (zelfde voorwaarde als de YouTube-versie).",
  "Rigged character? One click adds the joints, Export STL gives one file per part. dortus.com/tt #blender #rigging #3dprinting #b3d #stl", PRO),
 ("14", "cuts-lite-gratis", "click-cuts (gratis Lite)", RAW + "2026-12-04-yt-short-cuts-lite-get-extensions.mp4",
  "2026-12-04-yt-short-cuts-lite-get-extensions.md", "25,9", 777, "-13,4 dB, piek -2,1 dB",
  "Daan ja 8 #620, eerste beeld GESLAAGD (Gemini 2,0). Eindbeeld 'Get Extensions > Click Cuts Lite', geen link",
  "Pas plaatsen als Click Cuts Lite live staat: `curl -s -o /dev/null -w '%{http_code}' https://extensions.blender.org/add-ons/click-cuts-lite/` geeft 200 (30 nov 22:30: 404, GEZIEN). Anders deze dag niets op TikTok.",
  "Too big for your printer? Free Click Cuts Lite cuts it with pins. Get Extensions, search Click Cuts Lite. #blender #3dprinting #b3d #3dprint #free", CC),
]

DAG = {"01": "di", "02": "wo", "03": "do", "04": "vr", "05": "za", "06": "zo", "07": "ma",
       "08": "di", "09": "wo", "10": "do", "11": "vr", "12": "za", "13": "zo", "14": "ma"}

fout = 0
uit = Path(sys.argv[1])
for dag, naam, prod, best, bron, lengte, beelden, geluid, keur, voorw, tekst, doel in D:
    tags = re.findall(r"#\w+", tekst)
    bad = [w for w in ("print tested", "tested by us", " AI", "link in bio", "https", "gumroad", "25%", "off this week") if w.lower() in tekst.lower()]
    if len(tekst) > 150 or not 3 <= len(tags) <= 5 or bad:
        print("FOUT", dag, naam, len(tekst), len(tags), bad); fout += 1
    c = f"{naam}-dec{dag}"
    status = "concept, wacht op nakeuring Daan #702" if "nakeuring" in keur else "klaar om te plaatsen (TikTok, Maker van Roep)"
    if dag in ("01", "02"):
        status = "keuring Daan #702 (TikTok-tekst), daarna klaar om te plaatsen"
    md = f"""# TikTok {DAG[dag]} {int(dag)} dec: {naam}

- status: {status}
- kanaal: tiktok (@dortusstudio, via Metricool, plaatst de Maker van Roep)
- soort: video
- product: {prod}
- bestand: {best}
- bron-Short: `marketing/wachtrij/{bron}`
- lengte: {lengte} s, staand 1080x1920, 30/1, {beelden} beelden, 0 tijdstempels buiten 1/30 s (ffprobe, GEZIEN 30 nov)
- geluid_check: GOED (gemiddeld {geluid}), 30 nov 2026 ±22:30 NL op dit bestand
- tijd: 2026-12-{dag}T18:00:00+01:00
- doel: {doel.format(c=c)} (in de tekst staat het over te typen adres zonder https; TikTok heeft geen klikbare link)
- isAigc: {"true (stem Max van ElevenLabs; geen tekst over AI in de beschrijving)" if naam in ("pro-een-knop", "pro-eindstop") else "false"}
- eerste reactie: leeg
- gemaakt_door: Regisseur (issue #696)
{"- voorwaarde: " + voorw if voorw else ""}

## Tekst ({len(tekst)} tekens, {len(tags)} hashtags)
```
{tekst}
```

## Keuring
- {keur}
- Beeld: geen YouTube-eindkaart, geen 'link in description' of 'link in related video', geen prijs of korting in beeld (zelf bekeken: beeld om de 2 s plus het laatste beeld, GEZIEN 30 nov).
- Tekst: geen 'print tested', geen AI, geen https of 'link in bio' (controle in `commercie/filmpjes/regisseur-26/tiktok/maak_md.py`).

## Na plaatsen
(alleen de Maker: regel onderaan `commercie/geplaatst.md`)
"""
    md = md.replace("\n\n\n", "\n\n")
    (uit / f"2026-12-{dag}-tiktok-{naam}.md").write_text(md)
    print(dag, naam, len(tekst), len(tags))
sys.exit(1 if fout else 0)
