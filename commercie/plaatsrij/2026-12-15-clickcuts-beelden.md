# Click Cuts: nieuwe winkelbeelden, droom eerst (ridderschild op ware grootte)

STATUS: GEPLAATST 14 dec 20:25 in Gumroad, Superhive, BOOTH, itch (hoofdchat). Was: GEKEURD (nakeurder-cuts-r5, 14 dec 2026, 8/8/8, akkoord ja; blinde test ronde 3 GESLAAGD)

Opdracht: Thijs 14 dec, via de hoofdchat. Plaatsen doet de hoofdchat. Click Cuts staat in de vriezer (live laten, niet promoten); deze beelden vervangen alleen de bestaande beelden op de bestaande pagina's.

## Wat het is
- Hoofdbeeld: links een ridderschild van 1394 mm naast de gouden doos van een Bambu Lab A1 (256 mm), pijl "1 click", rechts hetzelfde schild in 18 delen met gouden pennen. Kop "Life-size shield. Home printer." (Japans: 実物大の盾も、家庭用プリンターで。). Regel "Pick your printer. Click once. Every part fits."
- Galerij: g2 echte schermafbeelding van Blender met het paneel (18 parts, 77 pins), g3 close-up van snijvlak 17-18 met pennen en gegraveerd nummer, g4 de 18 delen plat op 6 bedden uit de echte 3MF-export.
- Elke render draagt "Render in Blender, not a photo of a print." (Japans: Blenderのレンダリング画像です。プリント品の写真ではありません。). g2 draagt "Screenshot of Blender with Click Cuts."

## Bron en licentie
- Model: Kite Shield, Poly Haven (Ulan Cabanilla), CC0, https://polyhaven.com/a/kite_shield (licentie https://polyhaven.com/license). Niet in de repo; de workflow haalt het op.
- Renders: Blender 5.3.0 in GitHub Actions (`.github/workflows/cuts-droom.yml`), add-on Click Cuts uit main, echte knop Split to fit. Uitleg en werkwijze: `ontwerp/cuts-droom/LEESMIJ.md`. Feiten (GEZIEN, uit de renders): `ontwerp/cuts-droom/beelden/held.json`, `bed.json`, `vlak.json`, `paneel.json`.
- Delen rechts in het hoofdbeeld: het echte schild geknipt langs de snijvlakken van de add-on, met de echte textuur in de kleur van het deel (zie LEESMIJ). Aantallen, pennen en maten zijn die van de echte delen.

## Per winkel (map `ontwerp/cuts-droom/beelden/`)
| Winkel | Volgorde |
|---|---|
| Gumroad (duinhouwer8.gumroad.com/l/click-cuts) | 1 held-1920x1080, 2 g2-paneel-1920x1080, 3 g3-vlak-1920x1080, 4 g4-bed-1920x1080; daarna de bestaande covers mogen blijven. Thumbnail: held-vierkant-600x600 |
| Superhive (products/click-cuts) | uitgelicht held-2400x1200; galerij g2-paneel-2400x1200, g3-vlak-2400x1200, g4-bed-2400x1200 |
| BOOTH (item 9304014) | 1 held-vierkant-ja-1200x1200, 2 held-ja-1920x1080, daarna g2, g3, g4 (1920x1080) |
| itch (thijs-dortus.itch.io/click-cuts) | cover held-itch-630x500; screenshots held-1920x1080, g2, g3, g4 (1920x1080) |

## Keuring (commercie/plaatsrij/keuring-2026-12-15-clickcuts-beelden.md)
| Ronde | Wat | Droom/duidelijkheid/vakwerk | Akkoord |
|---|---|---|---|
| 1 | holle helm (Sci-Fi Helmet) | 5/5/5 | nee: niet als helm te herkennen |
| 2 | ridderschild, 18 delen | 7/8/6 | nee: opmaak 2400 en vierkant, gekreukte delen, g4, vlak.json |
| 3 | delen strak met textuur, opmaak hersteld | 8/8/7 | nee: pijltekst over het schild in vierkant en Japans |
| 4 | pijltekst vrij van de schilden | 8/8/7 | nee: pijlpunt raakte merkplaatje (vierkant-ja, itch) |
| 5 | pijl tussen merkplaatje en schilden | 8/8/8 | ja (nakeurder-cuts-r5) |

## Blinde test (organisatie/blindtest/uitslag/)
- Ronde 2: GESLAAGD, Gemini gemiddelde plek 1,5 (een keer 1, een keer 2), tegen het huidige Gumroad-paard, Cleave en Split 3D Print. Mistral deed niet mee (HTTP 402).
- Ronde 3: GESLAAGD, Gemini plek 1,0 (organisatie/blindtest/uitslag/click-cuts-droom-held-r3-2026-12-14-2007.md). Het hoofdbeeld held-1920x1080 is daarna niet meer veranderd.

## Daarna
Daan keurt het hoofdbeeld held-1920x1080 apart (regel in berichten/daan.md staat er al). Wacht met plaatsen van het hoofdbeeld op zijn akkoord.
