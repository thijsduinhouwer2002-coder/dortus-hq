STATUS: GEKEURD (keuring-2026-12-12-gratis-tegen-pro-winkels.md: nee op één punt, "measured" weg en de toevoeging alleen achter Pro; verwerkt, za 12 dec 2026)

# Gratis tegen Pro in de winkels: plakkaarten (hoofdchat 12 dec)

**Waarom (geld):** wie twijfelt tussen gratis en Pro ziet in één regel wat Pro scheelt: geen 50 klikken, één knop. Bron van de zin: `2026-12-12-gratis-tegen-pro-tijd.md` (gekeurd; meting GEZIEN, klikken en minuten GOK).
**Meting:** de zin zelf heeft geen link. Op de gratis pagina's staat hij vóór de bestaande link met `utm_source=itch-free-gif` en `gumroad-free-gif` (die blijven); kliks daarop voor en na plaatsen vergelijken. Op de Pro-pagina's: verkopen per winkel.

**Eén toevoeging aan de gekeurde zin:** "(all 9 joints on the VRoid sample avatar)". Zonder die woorden leest "one button for all of them" als een belofte voor elk model, terwijl dezelfde Pro-pagina's zeggen dat het per model verschilt (bij één koper alleen de twee ellebogen). Zo blijft de zin waar.

Alle pagina's gelezen met curl, za 12 dec 2026 rond 12:25, HTTP 200. Verder niets op de pagina's aanraken.

## De zin
EN (alle Engelse winkels):
```
Free: one joint at a time, about 50 clicks for a full figure. Pro: one button for all of them (all 9 joints on the VRoid sample avatar).
```

## 1. Superhive, Click Joints Pro (superhivemarket.com/products/click-joints-pro), beschrijving
Plek: nieuwe alinea **direct onder de kop "Free, Pro or Studio?"**, boven de alinea die begint met "Free ($0, on Blender Extensions): ball and pin joints, one at a time...". Plak de EN-zin hierboven.

## 2. itch, Click Joints Pro (thijs-dortus.itch.io/click-joints-pro), beschrijving
Plek: nieuwe alinea **direct onder de kop "Free, Pro or Studio?"**, boven de alinea die begint met "Free ($0, here on itch.io): ball and pin joints, one at a time...". Plak de EN-zin hierboven.

## 3. Gumroad, Click Joints Pro (duinhouwer8.gumroad.com/l/click-joints-pro), beschrijving
Plek: nieuwe alinea **direct onder de kop "Free, Pro or Studio?"** (na "Gumroad's 14-day money back guarantee applies."), boven de alinea die begint met "Free ($0, on Blender Extensions)...". Plak de EN-zin hierboven.

## 4. itch, Click Joints gratis (thijs-dortus.itch.io/click-joints), beschrijving
Plek: **onder de kop "Want a whole figure that moves?"**, in de eerste alinea daar. Die begint nu met:
"See the difference: free places one joint at a time; Pro does your whole rigged figure in one click (Mixamo, VRoid, Rigify and more)."
Vervang **alleen die tekst**, vóór de link "Click Joints Pro, $19". De link zelf (utm_source=itch-free-gif) blijft staan. Nieuwe tekst vóór de link:
```
See the difference. Free: one joint at a time, about 50 clicks for a full figure. Pro: one button for all of them (all 9 joints on the VRoid sample avatar).
```
Waarom vervangen en niet erbij: de oude zin zegt hetzelfde zonder getal; twee keer na elkaar leest als herhaling. De namen van de rigs staan in de alinea eronder ("it reads common rigs (Mixamo, VRoid, Rigify, Auto-Rig Pro and more)").

## 5. Gumroad, Click Joints gratis (duinhouwer8.gumroad.com/l/click-joints-free), beschrijving
Deze pagina heeft geen koppen. Plek: de alinea **direct onder het bewegende beeld (gif)**, boven "Not sure Pro works on your character?". Die begint nu met dezelfde zin als op itch. Vervang alleen de tekst vóór de link "Click Joints Pro, $19" (utm_source=gumroad-free-gif blijft) door:
```
See the difference. Free: one joint at a time, about 50 clicks for a full figure. Pro: one button for all of them (all 9 joints on the VRoid sample avatar). Pro reads Mixamo, VRoid, Rigify and more.
```
De laatste zin blijft hier staan omdat op deze pagina de rignamen verder nergens staan (keuring Kan 1).

## 6. BOOTH, Click Joints Pro 9296907 (manage.booth.pm/items/9296907/edit), beschrijving, Japans
Ruimte: de beschrijving is nu 5942 van 6000 tekens (GEZIEN, curl op `booth.pm/ja/items/9296907.json`, python len).
Plek: eerste regel **direct onder de kop "■ 無料版・Pro・Studio のちがい"**, boven de regel die begint met "・無料版（¥0）：". Plak:
```
無料版は関節を1か所ずつ（全身でクリック約50回）、Proはボタンひとつで9か所すべて（VRoidサンプル）。
```
55 tekens plus een regeleinde: daarna 5998 van 6000. Weigert BOOTH (andere telling), laat dan "（VRoidサンプル）" weg (44 tekens).
Terugvertaling: "The free version places joints one at a time (about 50 clicks for the whole body); Pro places all 9 with one button (VRoid sample)."
Na opslaan: curl op `booth.pm/ja/items/9296907.json`, het woord 約50回 moet in `description` staan.

## Wat niet in de zin staat, met opzet
- Niet "Pro is faster": Pro rekent langer (222 s tegen 56 s, GEZIEN). Het verschil zit in klikken en mensentijd.
- Geen minuten (20 tot 30) in de korte regel: dat is een GOK, niet met een mens gemeten.
- Geen v1.3, niet "geprint" of "klikt", geen korting.

## Na plaatsen
Per pagina curl en zoeken op "50 clicks" of "約50回"; op de gratis pagina's nakijken dat de links met itch-free-gif en gumroad-free-gif er nog staan.
