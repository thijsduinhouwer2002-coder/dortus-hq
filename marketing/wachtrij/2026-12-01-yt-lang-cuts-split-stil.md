# Lange video Click Cuts zonder stem: How to split a model for 3D printing in Blender (#527)

- status: KEURING ronde 2 (Daan #536 nee 7 op regel 20, nakeuring in nieuw keurissue)
- kanaal: yt-lang (gewone video, liggend, geen Short)
- soort: video
- product: click-cuts
- issue: #527 (de echte zoekvideo met stem blijft #332)
- bestand: `marketing/wachtrij/2026-12-01-yt-lang-cuts-split-stil.mp4` (zelfde film als release `regisseur-37`, `cuts-stil.mp4`) (r2, run 46266998717: 1920x1080, 30/1, 2696 beelden, 89,87 s, 0 tijdstempels buiten 1/30 s, GEZIEN met ffprobe; bijna gelijke beelden hooguit 6 achter elkaar bij het afremmen van de hand)
- thumbnail: `ontwerp/cuts-yt-zoek/beelden/yt-zoek-r1a-1280x720.jpg` (Beeldmaker, echte Blender-renders), blinde test GESLAAGD Gemini 1,5 tegen de echte top 3 op dit zoekwoord (`organisatie/blindtest/uitslag/click-cuts-yt-zoek-2026-11-28-1544.md`), Daan ja #391. Gemaakt voor precies deze zoekvraag en dit paard.
- beeld: echte schermopname van Blender 5.3.0 met de gewone interface onder Xvfb 1920x1080, Click Cuts van main, Horse Statue 01 van Poly Haven (CC0). Opname `commercie/filmpjes/regisseur-32/cuts_lang.py` op de tijdlijn van `commercie/filmpjes/regisseur-37/tekst.md`: beeld voor beeld op een klok van 1/30 s, echte X-muis en echte kliks (XTest). In beeld: paard steekt boven het bed van de A1 uit, N, printer kiezen, paard klikken, Split to fit, Draw cut over de hals met Flip side, Cut piece, More settings, Make fit test, een speling klikken, Colors op Check klikken zodat het paard groen kleurt (alle 13 delen status groen) met de lijst ernaast, Exploded view, Export parts (STL). 11 echte kliks op hun regel, vangnet leeg (elke klik raakte echt), 12 delen en 48 pennen na Split to fit, 14 STL-bestanden geschreven (`regisseur-37/film.json`, GEZIEN).
- Eerlijk over de opname: de muiswijzer is in de montage op de echte plek getekend (mss neemt de wijzer niet op). Drie stappen vielen ±1 s na het begin van hun regel (Cut piece, twee keer bij Export parts), de klik zelf valt steeds binnen de regel die hem noemt. Nergens staat dat wij printten of dat iets past.
- tekst in beeld (geen stem): 24 regels uit `regisseur-37/tekst.md`, Poppins ExtraBold 58 px (OFL), onderin het 3D-venster zodat het paneel met de knoppen vrij blijft, hooguit 6 woorden per regel, gele hoofdstuklabels.
- geluid: muziek "Deep Urban", Eugenio Mininni (Mixkit, https://assets.mixkit.co/music/623/623.mp3), vanaf 128 s (het gelijkmatige stuk), zacht in en uit, plus een zacht tikje bij elke echte klik. Licentie: Mixkit Stock Music Free License (DERDEN, https://mixkit.co/license/#musicFree). geluid_check GOED: gemiddeld -16,9 dB, piek -4,5 dB (GEZIEN).
- plaatsen: als gewone video op YouTube. Daarna in YouTube Studio als **Related video** zetten bij de Short lpwzHKMwZ-s (Draw cut, live) en bij de Fit test-Short (`2026-12-01-yt-short-cuts-fittest-eind.mp4` mag pas live met een gerelateerde video eraan). Zie `marketing/shorts-naar-winkel.md`.
- gemaakt_door: Regisseur (29 nov 2026)

## Titel
How to split a model for 3D printing in Blender (with pins and a fit test)

## Tekst
```
https://duinhouwer8.gumroad.com/l/click-cuts?utm_source=youtube-long

How to split a model for 3D printing in Blender: cut it into parts that fit your printer bed, and put pins in every cut so the parts line up again.

In this video: Click Cuts, an add-on for Blender, on a horse statue that is too tall for a Bambu Lab A1. Pick your printer, click Split to fit, and every part fits the bed, with pins, pin holes and a part number on the cut faces. Want a cut somewhere else? Draw cut lets you drag a line across a part. Then make the fit test, so you can pick the clearance for your printer, and export one STL file per part.

Print the Fit test strip first: every printer is different.

0:00 The short answer
0:10 Pick your printer and split
0:29 Draw your own cut
0:44 Pins that fit your printer
1:05 Check and export

Works in Blender 4.2 and newer. Recorded in Blender 5.3 with the add-on itself.
Model: Horse Statue 01 by Poly Haven (CC0).
Music: "Deep Urban" by Eugenio Mininni (Mixkit)

#blender #3dprinting #b3d #blenderaddon
```

## Bron per bewering
| Bewering | Bron |
|---|---|
| parts that fit your printer bed, pins, pin holes, part number on the cut faces | `producten/blender-splitser/winkel/docs.md` "Your first split" stap 3 (gekeurd Daan #169) |
| Draw cut, drag a line across a part; Flip side; Cut piece | docs.md "Choose where it cuts: Draw cut" |
| fit test: block with four holes, clearance engraved, four pins; remembers per printer and material | docs.md "Print the fit test first" |
| green: fits the bed, watertight, enough wall around its holes | docs.md "4 Check and export" |
| one STL file per part | docs.md stap 4 |
| Blender 4.2 and newer | `blender_manifest.toml` blender_version_min 4.2.0 |
| too tall for a Bambu Lab A1 | opname: paard 520 mm hoog, bed 256 mm (`regisseur-37/film.json`, GEZIEN) |
| Recorded in Blender 5.3 | workflow `regisseur-37.yml`, Blender 5.3.0 |

Bewust niet: geen "it clicks", niets over printen door ons, geen "not print tested", geen prijs, geen AI. Hoofdstukken: het laatste stuk ("Where to get it", vanaf 1:20) staat niet in de lijst, want YouTube wil elk hoofdstuk minstens 10 s. Titel uit YouTube-suggesties (28 nov, GEZIEN, zie `commercie/filmpjes/regisseur-32/wachtrij-concept.md`).
