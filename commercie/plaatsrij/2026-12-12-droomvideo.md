# Droomvideo VRoid (Cleave-stijl), za 12 dec

STATUS: GEPLAATST YouTube 11 dec door hoofdchat: https://youtube.com/shorts/B2oYTvPmOfU (link naar dortus.com/yt/?utm_source=yt-droom1, meetadres volgens marketing/REGELS.md; AI-vraag eerlijk Ja om de zelfgemaakte muziek uit door Claude geschreven code). TikTok: Roep via Metricool, tt-droom1. Was: GEKEURD (versie 4, nakeuring vr 11 dec: 8/8/8, akkoord ja, zie `keuring-2026-12-12-droomvideo-v3b.md`). Klaar om te plaatsen door de hoofdchat; YouTube en TikTok elk met eigen utm (yt-droom1, tt-droom1).

Bestand: `marketing/wachtrij/2026-12-12-droom-vroid.mp4` (1080x1920, 10,7 s, 30 fps, -15,5 LUFS, md5 893868fb), poster `marketing/wachtrij/2026-12-12-droom-vroid.jpg` (beeld 3,8 s: 9 gewrichten lichten op). Bron en scripts: `dortus-uitgaven/werk-droomvideo/` (scene.py met blok v4, beelden4/, montage.py, maak4.sh, tekst_v3b.py).

## Wat je ziet (versie 4, opdracht Thijs 11 dec: duidelijk verhaal, geen technisch gelul, aandikken mag)
Eén verhaal: je avatar zit vast op een scherm, wordt een figuur, krijgt 9 gewrichten, je print hem, hij poseert, en ligt in je hand.
- 0 tot 1,1 s: de VRoid-voorbeeldavatar AvatarSample_D (CC0) op een telefoonscherm dat snel inzoomt en in twee stappen barst (glasgeluid). "Stuck on a screen?"
- 1,1 s: flits, het glas spat in scherven uit elkaar, de figuur na Click Joints Pro 1.2.21 "Figure from rig" staat er. "Now a figure."
- De figuur draagt de echte textuur van de avatar (UV per hoekpunt uit het origineel, materialen van het origineel); de gele vlakken bij knie en schouder zijn de gewrichten van de add-on.
- 2,1 s: drop in de muziek, de delen springen uit elkaar. "9 JOINTS", daarna lichten de 9 gewrichten één voor één geel op.
- 3,9 s: de delen gaan terug. "Print it."
- 4,5 tot 8,2 s: drie poses met inzoomen: "Say hi.", "Walk.", "Strike a pose."
- 8,2 tot 10,7 s: eindkaart "Your avatar. / In your hand." en "Click Joints Pro / No Blender experience needed / link in bio".
- De hele video linksonder: "Render".
- Muziek: zelfgemaakt in Python, 128 bpm, opbouw tot de drop op "9 JOINTS", klap op de eindkaart.

## Eerlijkheid (GEZIEN in de bouwlog, scratch `droom/bouw.py`)
- Uitslag van Figure from rig op deze avatar: 9 gewrichten. Ellebogen en knieën scharnier 0 tot 135, heupen scharnier 0 tot 60 (alleen naar voren), schouders en nek kogel ±20. Niets overgeslagen.
- Poses blijven daarbinnen: elleboog hooguit 115, knie hooguit 70, heup hooguit 50 naar voren, kogels hooguit 18 kantelen plus draaien om de eigen as van de kogel (zo buigt de elleboog omhoog of omlaag). Die draai om de as is niet apart gemeten in de add-on (Pro toetst de zwaai van ±20); een bol in een kom draait wel om zijn as.
- Ogen: de oogtextuur van de avatar is als dunne laag op de kop gelegd (zoals geverfde ogen); de rest van de kleuren komt per vlak uit haar eigen textuur, rok in één donkerblauw.
- Geen claim dat het geprint is of dat het klikt; geen klikgeluid. Geen AI-beelden, geen v1.3-functies.
- Muziek: zelfgemaakt in Python (versie 3c: drums, bas en akkoordstoten, `tekst_v3b.py`), eigen werk, geen rechten van derden.
- "In your hand" staat na "Print it.": het is de belofte dat je hem zelf print, geen bewering dat wij printten. Label "Render" de hele video.

## YouTube Short
Titel:
> Your avatar, off the screen and in your hand #shorts

Beschrijving:
> Your VRoid avatar as a figure you print yourself, with 9 joints so it can wave, walk and strike a pose. Click Joints Pro is a Blender add-on, no Blender experience needed.
> Render, not a print.
> https://dortus.com/yt/?utm_source=yt-droom1
> Sample avatar: AvatarSample_D by VRoid (CC0). Music and sound: our own.

Altered content: nee (geen AI-stem, geen AI-beeld; de muziek is zelfgemaakt in Python).

## TikTok-bijschrift
> Your avatar, off the screen and in your hand. 9 joints, print it yourself. Click Joints Pro, no Blender experience needed. Link in bio. (Render) #vroid #vtuber #3dprinting #blender #bjd

## TikTok-bio
Link in de bio voor deze video: https://dortus.com/click-joints/?utm_source=tt-droom1 (los te meten van YouTube).

## Keuring
- Versie 3 (na nakeuring versie 2, opdracht hoofdchat): haak met delen die samenkomen en een vraag, haar donkerblauw (tint van de VRoid-materialen goed gelezen), vest egaal (vaste tinten per materiaal, matter plastic), gewrichten lichten op bij het uiteenvallen. Keuring door een nieuwe aparte keurder: zie `keuring-2026-12-12-droomvideo-v3b.md` (3b: 6/6/6; nakeuring 3c: 7/7/7, akkoord nee).
- Ronde 1 (aparte keurder): akkoord nee, zie `keuring-2026-12-12-droomvideo.md`. Verwerkt: ogen terug op de kop, rok dicht in één kleur, warme muur met plint en houten blad, lagere camera en figuur groter, beweging vanaf beeld 1 (camera zwaait in), grotere stap (heup 50, knie 70), tekst bovenin zodat hij geen gewricht bedekt, eindkaart lichter.
- Nakeuring: akkoord nee. Over voor een 8: (1) spanning in seconde 0, bijv. haak "Your VRoid avatar, as a figure?"; (2) haar donkerblauw zoals de avatar (een haartextuur mist de tint) en vest egaal; (3) bij "9 joints" de gewrichten of delen fel laten oplichten. Alle drie zijn kleine wijzigingen in scene.py en tekst.py plus een nieuwe render van ±22 min.
