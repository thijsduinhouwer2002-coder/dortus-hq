STATUS: AANGEHOUDEN 12 dec 05:45 door hoofdchat: alle vijf zijn technische uitleg (speling, scharnieren, breken); botst met de lijn van Thijs 11 dec "de droom verkopen, een duidelijk verhaal en geen technisch gelul". Crons 12 tot 16 dec 17:07 weggehaald. Kan terug als Thijs het wil of als een tip herschreven wordt naar de droom. Was: GEKEURD alle vijf. Video 1, 2, 3 en 5: aparte keurder aaeabf9 (keuring en nakeuring); video 4: derde aparte keurder ja na herstel (alles in `commercie/plaatsrij/keuring-2026-12-11-tipvideos.md`). YouTube Shorts: ingepland door de hoofdchat, 17:07 vanaf za 12 dec. TikTok: status "wacht op besluit Thijs" (stopregel vanaf 14 dec in `marketing/REGELS.md`; de hoofdchat legt het Thijs voor). Instagram en X: nee.

# Vijf tipvideo's: gewrichten en figuren printen

Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

**Waarom:** korte tips die een echte vraag van 3D-printers beantwoorden, met het product pas aan het eind, in plaats van productdemo's (opdracht hoofdchat 11 dec, voorbeeld @obloid.app "Why holes print undersized", 157.000 weergaven, GEZIEN door de hoofdchat met curl 11 dec). Vorm overgenomen, niets gekopieerd: eigen onderwerpen, eigen beeld, eigen tekst.

**Vorm per video:** de eerste zin is het probleem en staat vanaf beeld 1 groot bovenin; dan één tip; het slot is "Click Joints places them for you in Blender" met de gratis versie (Get Extensions). Video 3 gaat over het scharnier, en dat zit alleen in Pro: daar zegt het slot "Click Joints Pro places them for you in Blender. Start free, with the ball joints."

## Gemaakt (alle vijf)
- Staand 1080x1920, 30 fps, H.264 + AAC 48 kHz, 17 tot 26 s. Bestanden in `marketing/wachtrij/` (openbare url via raw.githubusercontent, zie de wachtrijkaarten).
- **Beeld, geen AI:** (a) echte opnames van Click Joints in Blender 5.3.0 zonder tekst uit `ontwerp/click-joints/pro/film/staand/` (Bram, 15 en 16 nov: kogel en kom gratis 0.1.1, proefje met speling 0,1 / 0,2 / 0,3 mm gratis 0.1.1, scharnier met eindstop en "past limit" Pro 1.0.1); (b) het slot met het installeren van de gratis versie uit `marketing/wachtrij/2026-12-01-yt-short-gratis-stl-knie.mp4` (eerder gekeurd, Daan ja #606); (c) nieuwe renders uit Blender 5.3.0 met eenvoudige vormen (`commercie/plaatsrij/beelden/2026-12-11-tipvideos/renders.py`): een been met een kogel als knie dat opzij zwaait, een staande staaf met laaglijnen die op een laaglijn breekt, dezelfde staaf liggend, een pop uit vormen die op de naden in delen uit elkaar gaat en plat op het bed komt. Die renders zijn uitleg, geen print: er staat nergens dat wij iets printten of dat het klikt.
- **Stem:** Kokoro v1.0 (Apache 2.0) via kokoro-onnx 0.6.1, modelbestanden met de vaste sha256 uit `.github/workflows/stem-proef.yml` (GEZIEN, gelijk), stem am_michael, snelheid 1,2, zoals `2026-12-10-social-film.md`. Script `beelden/2026-12-11-tipvideos/stem.py`, in elkaar gezet met `maak.py` (loudnorm -16). Het is een AI-stem: YouTube "Altered content" op Yes, TikTok `isAigc` true; niets over AI in titel of tekst (REGELS 23 nov).
- **geluid_check:** zie per video hieronder.
- **Onderschrift:** de gesproken zin in beeld (getallen als 0.2 mm), behalve in het slot, dat zijn eigen tekst heeft ("Free in Blender: Get Extensions", "Search Click Joints", "Install.", eindkaart).
- **Zelf bekeken** (skill kijken): beeld om de 2 s plus eerste en laatste beeld per video, zie "Gekeken" onderaan.

## Bronnen (elke bewering over printen)
| # | Bewering | Bron | Soort |
|---|---|---|---|
| B1 | Te vast of vastgesmolten: meer speling; los en houdt geen pose: minder speling | Click Joints docs, Clearance, "Typical problem": https://dortus.com/click-joints/docs/ (curl 11 dec) | eigen docs |
| B2 | Speling is per kant (0,2 = 0,2 rondom de kogel) | eigen meting in Blender 5.3.0: komstraal = kogelstraal + speling, gemeten 0,1996 mm bij 0,20 (`platformen/blender/tips-nagekeken.md`, Bram 16 nov) | eigen test |
| B3 | Er is geen vaste waarde; hangt af van printer (kalibratie), materiaal en hoe het deel ligt | Prusa Knowledge Base, "Modeling with 3D printing in mind": "There's no single universal value - it all depends on different factors ... Horizontal or vertical orientation ... Calibration ... Properties of the material" https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135 (curl 11 dec) | DERDEN |
| B4 | Print een paar spelingen naast elkaar en neem die zonder wiebel | Click Joints docs: "print it and use the clearance of the one that turns without wobble" (zelfde pagina als B1); Prusa: "You may have to tweak the tolerances until you reach an optimal result" (B3) | eigen docs + DERDEN |
| B5 | De gratis fit test strip gaat van 0,1 tot 0,3 mm | docs: "The free fit test strip on the Click Joints page ... has joints from 0.10 to 0.30 mm" (B1) | eigen docs |
| B6 | Een kogel draait alle kanten op | add-on: Ball "turns in every direction" (`tips-nagekeken.md` tip 6) | eigen product |
| B7 | Scharnier met eindstop buigt één kant op en stopt; alleen in Pro | docs: "A hinge bends one way and stops, like a knee or an elbow", "Hinges PRO" (B1); beeld: Pro-opname met 0 tot 115 graden en "+9° past limit" | eigen docs |
| B8 | Een model in delen splitsen laat elk deel op de beste manier op het bed liggen, mooier en sterker | Prusa KB (B3): "Both the visual and mechanical properties of your model can be improved by splitting it into multiple parts. This way, they can be optimized for better orientation and placement on the print platform." | DERDEN |
| B9 | Zoals hout is een print in de ene richting sterker dan in de andere | Prusa KB (B3): "Like wood, FFF prints are stronger in one direction than another." | DERDEN |
| B10 | Een dun deel dat rechtop geprint is, kan langs een laaglijn breken; leg het neer | Protolabs Network (Hubs), snap-fit-gids: "avoid snap-fit cantilevers built vertically in the Z direction. Anisotropy from layer bonding in 3D printing lowers strength and raises the risk of fracture." https://www.hubs.com/knowledge-base/how-design-snap-fit-joints-3d-printing/ (curl 11 dec); B9 | DERDEN |
| B11 | Click Joints snijdt de figuur op het gewricht (elk gewricht is een snede) en zet kogel en kom; gratis in Get Extensions | docs: "Every joint is cut at the 3D cursor", "Place joint ... Cuts the mesh at the 3D cursor", "Free version: Edit > Preferences > Get Extensions, search for joints" (B1) | eigen docs |

Niet gezegd: hoe sterk iets wordt, getallen over breken, dat wij iets printten of dat het klikt, functies van v1.3.

## Video 1: Ball joint stuck or too loose?
- **Bestand:** `marketing/wachtrij/2026-12-18-tiktok-tip1-speling-geluid.mp4` (20,2 s)
- **Beeld:** 0 s kogel en kom uit elkaar (gratis), 3,3 s proefje met drie spelingen (gratis), 15,1 s slot: gratis versie installeren.
- **Stem (Engels):**
```
Printed ball joint stuck, or too loose to hold a pose? It's the gap between ball and socket. Stuck or fused: more clearance. Floppy: less clearance. And clearance is per side: zero point two means zero point two all around the ball. Click Joints places them for you in Blender. Free in Get Extensions.
```
- **Bronnen:** B1, B2, B11.
- **YouTube-titel:** `Printed ball joint stuck or too loose? (it's the gap) #shorts`
- **YouTube-beschrijving:**
```
Stuck or fused: more clearance. Floppy: less clearance. Clearance is per side: 0.2 mm means 0.2 mm all around the ball.
Click Joints places ball joints for you in Blender. Free: Edit > Preferences > Get Extensions, search Click Joints.
https://dortus.com/yt/?utm_source=yt-tip1

#3dprinting #blender #balljoint #b3d
```
- **TikTok:**
```
Printed ball joint stuck or too loose? Stuck: more clearance. Floppy: less. Clearance is per side. Click Joints places them for you in Blender, free in Get Extensions. dortus.com/tt
#3dprinting #blender #balljoint #b3d #actionfigure #3dprintingtips
```

## Video 2: Which clearance do joints need?
- **Bestand:** `marketing/wachtrij/2026-12-19-tiktok-tip2-speling-testen-geluid.mp4` (19,9 s)
- **Beeld:** proefje met drie spelingen, kogel en kom, proefje, slot.
- **Stem:**
```
What clearance does a printed joint need? There's no single number. Prusa says it depends on your printer, your material, and how the part lies on the bed. So test it: print a few gaps side by side, and keep the one that turns without wobble. Click Joints places them for you in Blender. Free in Get Extensions.
```
- **Bronnen:** B3, B4, B11.
- **YouTube-titel:** `What clearance does a 3D printed joint need? #shorts`
- **YouTube-beschrijving:**
```
There's no single number: Prusa says it depends on your printer, your material and how the part lies on the bed (help.prusa3d.com, Modeling with 3D printing in mind). Print a few gaps side by side and keep the one that turns without wobble.
Click Joints places the joints for you in Blender, free in Get Extensions.
https://dortus.com/yt/?utm_source=yt-tip2

#3dprinting #blender #tolerance #b3d
```
- **TikTok:**
```
What clearance does a printed joint need? No single number: it depends on your printer, material and how the part lies. Print a few gaps, keep the one that turns without wobble. Click Joints places them for you in Blender, free. dortus.com/tt
#3dprinting #blender #tolerance #b3d #balljoint #3dprintingtips
```

## Video 3: Knee flops sideways?
- **Bestand:** `marketing/wachtrij/2026-12-20-tiktok-tip3-knie-geluid.mp4` (18,4 s)
- **Beeld:** 0 s render: been met een kogel als knie dat opzij zwaait; 4 s Pro-opname: scharnier buigt van 0 tot 115 graden en stopt; 10,5 s camera op de stop, voorbij de grens rood "+9° past limit"; 15,5 s slot (gratis).
- **Stem:**
```
Why does your figure's knee flop sideways? A ball joint turns every way. A knee should bend one way, and stop. Use a hinge with an end stop: it bends forward, and stops before it folds too far. Click Joints Pro places them for you in Blender. Start free, with the ball joints.
```
- **Bronnen:** B6, B7, B11. Pro wordt bij naam genoemd waar het scharnier in beeld is.
- **YouTube-titel:** `Why your figure's knee flops sideways #shorts`
- **YouTube-beschrijving:**
```
A ball joint turns every way. A knee should bend one way and stop: use a hinge with an end stop.
Click Joints Pro places hinges with an end stop for you in Blender. Start free with the ball joints (Get Extensions, search Click Joints).
https://dortus.com/yt/?utm_source=yt-tip3

#3dprinting #blender #actionfigure #b3d
```
- **TikTok:**
```
Why does your figure's knee flop sideways? A ball joint turns every way. A knee should bend one way and stop: a hinge with an end stop. Click Joints Pro places them for you in Blender. Start free with the ball joints. dortus.com/tt
#3dprinting #blender #actionfigure #b3d #poseable #3dprintingtips
```

## Video 4: One piece or in parts?
- **Bestand:** `marketing/wachtrij/2026-12-21-tiktok-tip4-delen-geluid.mp4` (17,7 s)
- **Beeld:** 0 s render: de pop al in delen op het bed, van schuin boven, groene kogels aan de gewrichtseinden, delen vullen het beeld; 3 s render: de hele pop gaat op de naden uit elkaar; 7,2 s kogel en kom op de naad (gratis, echte opname); 10,5 s proefje (gratis); 12,6 s slot.
- **Stem:**
```
Print a figure in one piece, or in parts? Prusa says splitting a model into parts lets you lay each part the best way on the bed, so it looks better and holds up better. And the joints are the natural place to split. Click Joints places them for you in Blender. Free in Get Extensions.
```
- **Bronnen:** B8, B11.
- **YouTube-titel:** `Print a figure in one piece or in parts? #shorts`
- **YouTube-beschrijving:**
```
Prusa: splitting a model into parts lets each part lie the best way on the bed, for better looks and strength (help.prusa3d.com, Modeling with 3D printing in mind). The joints are the natural place to split.
Click Joints cuts at the joint and places the ball and socket for you in Blender. Free in Get Extensions.
https://dortus.com/yt/?utm_source=yt-tip4

#3dprinting #blender #actionfigure #b3d
```
- **TikTok:**
```
Print a figure in one piece or in parts? In parts, every part can lie the best way on the bed. And the joints are the natural place to split. Click Joints places them for you in Blender, free in Get Extensions. dortus.com/tt
#3dprinting #blender #actionfigure #b3d #figure #3dprintingtips
```

## Video 5: Where does a printed figure break?
- **Bestand:** `marketing/wachtrij/2026-12-22-tiktok-tip5-breken-geluid.mp4` (20,8 s)
- **Beeld:** 0 s render: staande staaf met laaglijnen, langzame inzoom, breekt op 7,2 s op een laaglijn (één keer); 11 s dezelfde staaf liggend; 14 s kogel en kom en het proefje (gratis, echte opnames); 19,1 s eindkaart gratis versie.
- **Stem:**
```
Where does a printed figure break? Between the layers. Like wood, a print is stronger one way than the other. A thin arm or pin printed standing up can snap along a layer line. Lay it down, so the layers run along the part. Click Joints places them for you in Blender, and cuts the figure into parts at the joints. Free.
```
- **Bronnen:** B9, B10, B11. "can snap" (niet "snaps"): de bron zegt "raises the risk of fracture".
- **YouTube-titel:** `Where does a 3D printed figure break? (between the layers) #shorts`
- **YouTube-beschrijving:**
```
Between the layers. Like wood, a print is stronger one way than the other (Prusa). A thin arm or pin printed standing up can snap along a layer line, so lay it down.
Click Joints places the joints for you in Blender and cuts the figure into parts at the joints. Free in Get Extensions.
https://dortus.com/yt/?utm_source=yt-tip5

#3dprinting #blender #actionfigure #b3d
```
- **TikTok:**
```
Where does a printed figure break? Between the layers. A thin arm printed standing up can snap along a layer line: lay it down. Click Joints places them for you in Blender and cuts the figure into parts at the joints. Free. dortus.com/tt
#3dprinting #blender #actionfigure #b3d #3dprintingtips #figure
```

## Plan (1 per dag per kanaal)
- **YouTube Shorts (hoofdchat, YouTube Studio, @Dortusapps): ingepland door de hoofdchat (11 dec), steeds 17:07 NL:** za 12 dec video 1, zo 13 dec video 2, ma 14 dec video 3, di 15 dec video 4 (gekeurd door de derde keurder), daarna video 5. Altered content: Yes. Niet voor kinderen.
- **TikTok (Roep, Metricool): wacht op besluit Thijs** (stopregel vanaf 14 dec). Kaarten staan klaar. Als Thijs ja zegt: 12 dec 10:00 en 13 tot 17 dec 18:00 zijn al bezet (`marketing/wachtrij/`, `commercie/geplaatst.md`; hooguit 1 per dag). Daarom vr 18 dec tot di 22 dec, 18:00 NL, video 1 tot 5. Voorstel aan de hoofdchat: de opdracht zegt dat tips de productdemo's vervangen; wil de hoofdchat sneller, dan kan zij de Pro-knie-haken van 15, 16 en 17 dec (`tiktok-hook-*-pro-knie*`) laten vervangen door tip 1 tot 3. Dat beslist de hoofdchat, niet ik. Quotum Metricool (20 per maand voor het merk) telt Roep.
- **Meten:** YouTube: bezoek op `/yt` met `utm_source=yt-tip1` tot `yt-tip5` (Amami), weergaven in de RSS. TikTok: de link is daar niet klikbaar; bezoek op `/tt` per plaatsdag, doel in de wachtrijkaart met `utm_source=tiktok-tip1` tot `tiktok-tip5`. Verkoop: Gumroad.

## Gekeken (skill kijken, 11 dec, met Read)
Beelden: `commercie/plaatsrij/beelden/2026-12-11-tipvideos/eerste-beelden.png` (eerste beeld van alle vijf) en `beelden-tip1.png` tot `beelden-tip5.png` (om de 2 s).
- Alle vijf: kop vanaf beeld 1 bovenin leesbaar, onderschrift per zin gecentreerd op y 1400 (boven de knoppen van TikTok), in het slot geen dubbele tekst. ffprobe: 1080x1920, 30/1, h264 + aac (GEZIEN).
- Video 1 en 2: echte opname van kogel en kom en het proefje met drie spelingen; de staafjes lopen in het proefje deels uit beeld (zo opgenomen). Het verschil tussen 0,1 en 0,3 zie je niet; dat zegt de tekst ook niet.
- Video 3: eerste beeld knie al opzij gebogen (eerst stond hij recht, nu start op 0,3 s). Pro-opname met 0 tot 115 graden en rood "+9° past limit" goed leesbaar.
- Video 4 en 5: de renders zijn eenvoudig (vormen, geen figuur van een klant). Zwak: in de pop-render een lichte vlek op de vloer links, en de liggende staaf vult het beeld niet. Laaglijnen en de breuk op een laaglijn zijn goed te zien.
- Stem: Kokoro am_michael. Niet met whisper nagelopen (niet lokaal); de keurder luistert of leest de tekst naast de tijden in `stem.py`.

## Na de keuring (11 dec, Moet 1 tot 5 van de keurder)
1. Video 2: de zin over de fit test strip is weg (ook Kan A8: de landingspagina noemt hem niet bovenaan); video nu 19,9 s, het proefje staat nog 7,5 s in beeld in twee stukken met kogel en kom ertussen, daarna het slot.
2. Video 3: alle renders hebben nu een vullicht van voren (been niet meer half zwart); de video opent op 0,3 s van de wiebel, met de knie al opzij.
3. Video 4: in de pop-render blijven de groene gewrichten aan de ledematen vast terwijl de delen uit elkaar gaan; ruwe vloer (geen lichtvlek), grote vloer (geen strook bovenin). De liggende staaf is eruit; daarna echte opnames: kogel en kom op de naad en het proefje.
4. Video 5: "that can lie flat" is weg in stem, onderschrift, YouTube en TikTok ("cuts the figure into parts at the joints", B11). Onder die zin nu echte opnames uit Click Joints (kogel en kom, proefje), niet de vormenpop.
5. Video 5: de staaf breekt nu één keer (op 7,2 s, bij de zin over staand printen), met een langzame inzoom ervoor; vullicht van voren, zodat beide helften gelijk belicht zijn.
Kan overgenomen: titels met het antwoord bij video 1 en 5. Niet gedaan: "Usually between the layers" (de volgende zin zegt "can snap").
6. Video 4 na de nakeuring (Moet eerste beeld): opent nu op de echte opname van kogel en kom (0 tot 3 s), daarna de pop vanaf 0,8 s van de render (al met groene gewrichten, groter in beeld), dan het proefje. Nog niet opnieuw gekeurd.
7. Video 4 na de keuring van de tweede keurder (Moet: eigen eerste beeld op het onderwerp): nieuwe render `delen_dicht` (renders.py), de pop al in delen op het bed met groene kogels, delen vullen het beeld; daarna de pop die uit elkaar gaat, kogel en kom, kort het proefje. Niet meer de opening van video 1. geluid_check GOED (-15,4 dB, piek -1,4).
