STATUS: NIET GEKEURD (Daan 16 dec: akkoord nee voor alle acht; blinde test: nieuw wint nergens van de huidige live thumbnail; huidige live laten staan)

# Gumroad-thumbnails, keuring en blinde test (16 dec 2026)

Wat: acht nieuwe vierkante thumbnails in `organisatie/codex/thumbnails/` (1200 px plus proef van 120 px). Eerst vijf (Bind, Cuts, Free, Sword, Split), daarna op verzoek van de hoofdchat ook Pro, de bundel en de VRoid-figuur (Codex commit 8f019795, effen printkleur).

- Keuring: [2026-12-16-thumbnails-gumroad-keuring.md](2026-12-16-thumbnails-gumroad-keuring.md) (Daan, één keuring, geen nakeuring nodig want er is niets veranderd).
- Blinde test: sets `organisatie/blindtest/sets/gumroad-thumb-*.json`, uitslagen `organisatie/blindtest/uitslag/gumroad-thumb-*-2026-12-16-*.md`. Per set twee kandidaten van ons (NIEUW en HUIDIG LIVE), elk tegen dezelfde drie Gumroad-concurrenten, 2 rondes. Rechter: Gemini (gemini-3.5-flash); Mistral deed niet mee (HTTP 402). Geslaagd = gemiddeld plek 2 of beter van 4.
- Huidige live thumbnails: GEZIEN met curl op het profiel duinhouwer8.gumroad.com (thumbnail_url per kaart), 16 dec.
- Let op: de rechter ziet het beeld op 1024 px, niet op 120 px. Leesbaarheid op 120 px heeft alleen Daan beoordeeld.

## Uitslag per thumbnail

| Thumbnail | Blinde test NIEUW (plek, rondes) | Blinde test HUIDIG LIVE | Concurrenten | Daan (top / kopen / trots) | Uitslag |
|---|---|---|---|---|---|
| Click Bind | 1.5 (1, 2) GESLAAGD | 1.0 (1, 1) GESLAAGD | Weight Paint Tools, Adaptive Auto Skinning, Super Skin Pro | 7 / 6 / 7 | AFGEKEURD |
| Click Cuts | 2.5 (3, 2) NIET GESLAAGD | 1.0 (1, 1) GESLAAGD | CatPin, Cleave, Split 3D Print | 8 / 7 / 8 | AFGEKEURD |
| Click Joints Free | 1.5 (1, 2) GESLAAGD | 1.0 (1, 1) GESLAAGD | Cleave, CatPin, SlicerJoint Pro | 5 / 4 / 5 | AFGEKEURD |
| Cosplay Sword | 2.5 (3, 2) NIET GESLAAGD | 3.5 (4, 3) NIET GESLAAGD | Power Sword, Pumm-Ra, Sword of Achilles | 6 / 5 / 6 | AFGEKEURD |
| Split Pro | 3.0 (3, 3) NIET GESLAAGD | 2.5 (2, 3) NIET GESLAAGD | CatPin, Cleave, Split 3D Print | 6 / 5 / 6 | AFGEKEURD |
| Click Joints Pro | 1.0 (1, 1) GESLAAGD | 1.0 (1, 1) GESLAAGD | Cleave, CatPin, SlicerJoint Pro | 6 / 6 / 5 | AFGEKEURD |
| Pro + Bind bundel | 1.0 (1, 1) GESLAAGD | 1.0 (1, 1) GESLAAGD | Hard Ops/Boxcutter-bundel, Zen Bundle, CatPin | 6 / 6 / 6 | AFGEKEURD |
| Free VRoid figure | 4.0 (4, 4) NIET GESLAAGD (uit de wachtrij, 22:51) | 3.5 (3, 4) NIET GESLAAGD | Motoko, Athro-Fenrir, Evanescia (anime-figuur-STL's) | 4 / 4 / 3 | AFGEKEURD |

Samengevat: nieuw verslaat live nergens. Gelijk bij Pro en de bundel (beide 1.0), slechter bij Bind, Cuts en Free, en bij Sword, Split en de VRoid-figuur zakken nieuw en live allebei. Bij de VRoid-figuur noemt de rechter het nieuwe beeld "low-poly, messy hair geometry, hollow facial features": hetzelfde wat Daan zag. Wat de rechter steeds als reden geeft voor live: het laat het probleem of de droom zien ("Bone Heat Weighting failed", "Life-size shield. Home printer.", "Your avatar. In your hand."). De nieuwe tegels tonen alleen een naam en een onderdeel.

Wel goed: de acht vormen samen duidelijk één winkel (vaste kop, Render rechtsboven, accentkleur per product), veel rustiger dan de huidige mix. "Render" staat op alle acht. Het zijn Blender-renders van eigen onderdelen (bronnen.md), geen AI-beeld.

## Wat moet veranderen (moet-punten uit de keuring)

- **Alle acht:** pas plaatsen als NIEUW in de blinde test minstens gelijk scoort met HUIDIG LIVE en zelf GESLAAGD is. Houd de huisstijl, maar laat naast de naam ook het eindresultaat of de droom zien.
- **Click Bind (M1):** laat het binden zien, met botten of gewichtskleuren op de arm. Nu is het een figuur en geen add-on.
- **Click Cuts (M3):** maak het schild herkenbaar (meer van voren, schildvorm en rand) en laat de maat zien, bijvoorbeeld met een kleine figuur ernaast.
- **Click Joints Free (M4):** een figuurdeel met een kogelgewricht in plaats van de buis met facetten, niets afgesneden aan de rand, in lijn met Pro.
- **Cosplay Sword (M5):** het hele zwaard in beeld, eventueel met de delen een stukje uit elkaar. Nu lees je blokjes.
- **Split Pro (M6):** magneten zichtbaar maken. Op 120 px zie je de gaten nu niet.
- **Pro, bundel, VRoid-figuur (M7):** eerst het printmodel nakijken: trapjes in het haar, gaten en rafels bij de zijkant van het haar, de kraag en de strik. Kijk in de echte STL-delen of die fouten daar ook zitten. Zo ja, dan is het een productfout die eerst opgelost moet worden, daarna pas opnieuw renderen.
- **Click Joints Pro (M8):** handen en onderkant niet afsnijden, ogen zichtbaar (reliëf of tweede printkleur).
- **Bundel (M9):** laat de volgorde zien: poseren (Bind, met rig of gewichten) en dan printen (Pro).
- **Free VRoid figure (M10):** zo niet plaatsen. Een koper ziet trapjeshaar, gaatjes bij kraag en strik en geen ogen, en denkt dat het kapot is. Opnieuw maken met glad haar, ogen en een mooie houding, en naast Motoko en Evanescia leggen.

Advies: huidige live thumbnails laten staan. Niets geüpload.
