# Plakkaart: Gumroad Click Cuts in één keer bij (prijs klopt, 1.1.15, één 3MF voor je slicer) (#875)

**Gat (Productbouwer, vr 4 dec ±21:45 NL), in het kort:**
1. Wie op Gumroad koopt, krijgt een oudere Click Cuts dan op itch.io. Het bestand op Gumroad is 90.114 bytes (GEZIEN, paginadata 4 dec 21:29). De gekeurde 1.1.15-zip is 98.067 bytes (GEZIEN, zelf gebouwd met `cuts-zip-vast.sh`: GELIJK aan de geteste zip). itch.io heeft sinds vandaag 10:48 wel 1.1.15 (`commercie/geplaatst.md`). dortus.com/click-cuts/ zegt `click_cuts-1.1.13` (GEZIEN, curl). Deel 6 (1.1.15) is sinds 1 dec gekeurd (Daan ja 8 #756), maar nooit geplakt.
2. Daardoor staat ons sterkste nieuwe punt niet op de pagina: één 3MF met alle stukken al op de bedden van je printer. Cleave, nummer 2 op Gumroad-zoeken, verkoopt dat ("3MF per plaat", `concurrentie.md`). Het gekeurde beeld "Ready for your slicer" (Daan ja 8 #836) wacht juist op 1.1.15.
3. De eerste zin zegt "Intro price: $19 through December 14.", maar erboven staat $19 doorgestreept en $12 met een aftelklok (CUTS12, eindigt 2026-12-06T22:59Z) (GEZIEN). De koper ziet dus twee prijzen.
Het grootste gat is bereik: op "split 3d print" staan we nergens op Gumroad-zoeken (GEZIEN). Dat ligt bij de Verspreider, Vindbaar en de Regisseur. Van wat bij ons ligt, kost dit de kopers die al komen het meest (GOK). Alles staat klaar en gekeurd, behalve stap 1 en 3 hieronder (keuring #875).

**Volgorde, alles in één bewerking van het product Click Cuts op Gumroad, vandaag** (de korting loopt tot zondag):

## 1. Description, eerste regel (vet). Vervangt "Intro price: $19 through December 14."

> **Intro price: $12 until Sunday, December 6. From Monday it is $19.**

Bron: CUTS12 $7 eraf, `expires_at 2026-12-06T22:59:00Z` = zo 6 dec 23:59 NL (GEZIEN, paginadata). "Daarna weer $19 t/m 14 dec" staat in `organisatie/besluiten.md` (3 dec 20:05). Geen uur in de zin: Gumroad toont de aftelklok al in de tijd van de koper.

**Summary, begin.** Vervangt "Intro price $19 through December 14.":

> Intro price $12 until Sunday, December 6, then $19.

## 2. Zip en tab Content naar 1.1.15
Doe **deel 6a en 6b** van `winkel/plak-laatste-meter.md` (zip bouwen met `cuts-zip-vast.sh`, oude zip eruit, What's new 1.1.15 tot 1.1.1). Gekeurd: Daan #750 en #756.

## 3. Description, de regel Export. Vervangt "**Export** all parts and pins as STL or 3MF in millimeters. Wrong unit is caught at once, with Convert to mm."

> **Export** one 3MF file with every part and pin plate already laid out on the bed of your printer, more beds side by side when they do not all fit, so you drag one file into your slicer. Or one STL or 3MF per part. Always in millimeters; a wrong unit is caught at once, with Convert to mm.

Bron per stukje:
- Eén 3MF met elk stuk en elke pennenplaat op het bed, en een volgend bed ernaast: `CHANGELOG.md` 1.1.15 ("one file with every part and pin plate laid out on the bed of your printer ... a next bed starts beside the first"). Groen in 4.2.23 en 5.3.0 in e2e 46657621228 (GEZIEN, `KAART.md`).
- Eén bestand per stuk kan nog: `CHANGELOG.md` 1.1.15 ("Switch off One file, laid out on beds"). Het beeld zegt hetzelfde: "One file per part still works too".
- Millimeters en Convert to mm: de huidige live zin, ongewijzigd.
- Wat er niet staat, en ook niet moet komen: dat elk bed in de slicer al een eigen plaat is. De changelog zegt het omgekeerde: "move them to a plate of their own".

## 4. Beeld achteraan
`ontwerp/cuts-galerij/beelden/bed-1920x1080.jpg` ("Ready for your slicer") achteraan in de covers. Blinde test GESLAAGD, Daan ja 8 #836. Het beeld zegt "New in 1.1.15", dus pas na stap 2.

## 5. dortus.com/click-cuts/
**Deel 6c** van `winkel/plak-laatste-meter.md` (tak `claude/click-cuts-hulp-1.1.15` in de repo dortus samenvoegen).

**Niet aanpassen:** de prijzen Standard $19 en Supporter $29, CUTS12, de titel. Kopers niet mailen (gaat onder de naam van Thijs). itch.io klopt al.

## Controle na het plakken (curl, geen browser)
```
P=$(curl -sL https://duinhouwer8.gumroad.com/l/click-cuts)
echo "$P" | grep -c 'Intro price: \$12 until Sunday'     # 1 of meer
echo "$P" | grep -c '\$19 through December 14'          # 0
echo "$P" | grep -c 'drag one file into your slicer'    # 1 of meer
echo "$P" | grep -o 'total_size&quot;:[0-9]*' | head -1 # 98067 (niet 90114)
bash producten/blender-splitser/winkel/controle-laatste-meter.sh 6
```

## Ma 7 dec, na 00:00 NL (samen met #824)
Zet de prijsregels terug op de tekst uit `winkel/introprijs.md`. Description: **"Intro price: $19 through December 14."** Summary: "Intro price $19 through December 14.". Op di 15 dec gaan ze weg, zoals daar staat.

## Voorstel voor Thijs (gaat over geld: hij beslist, niet plakken zonder zijn ja)
Gumroad toont bij Click Cuts geen regel over terugbetalen (`refund_policy` leeg, GEZIEN). We hebben 0 beoordelingen; CatPin heeft er 89 en Split 3D Print 24 (GEZIEN, Gumroad-zoeken). Voorstel: een regel "If Click Cuts cannot split your model, ask for a refund within 30 days." Het kan hooguit de prijs van een verkoop per terugbetaling kosten (GOK: zelden). Zegt Thijs ja, dan schrijf ik de zin met bron voor Description en FAQ.
