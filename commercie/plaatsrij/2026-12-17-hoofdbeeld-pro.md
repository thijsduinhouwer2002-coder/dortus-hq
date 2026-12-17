# Kaart: nieuw hoofdbeeld Click Joints Pro (do 17 dec 2026)

Opdracht hoofdchat: hoofdbeeld op het niveau van Cleave, in één tel "je eigen personage als beweegbaar figuur". Niet geplaatst; plaatsen doet de hoofdchat.

## Bestanden (`commercie/plaatsrij/hoofdbeeld-pro/`)
| Bestand | Voor |
|---|---|
| `hoofdbeeld-pro-1280x720.jpg` | Gumroad en Superhive (Superhive snijdt naar 2:1; kop en figuren blijven binnen 1280x640) |
| `hoofdbeeld-pro-ja-620x620.jpg` | BOOTH, Japanse kop 「あなたのアバターを可動フィギュアに」 |
| `thumb-pro-1200x1200.jpg` | kaart van Pro op het Gumroad-profiel (proef op 120 px: `proef-thumb-120.png`) |
| `contactblad-cleave.jpg`, `contactblad-01-avatar.jpg` | ons naast het live og:image van Cleave en naast het oude Codex-beeld `organisatie/codex/droombeelden/01-avatar.jpg` |
| `render_hoofd.py`, `maak_hoofd.py`, `contactblad.py` | bron: Blender-render en tekst |

## Wat het is (eerlijk)
- GEZIEN: de figuren zijn de echte STL-delen uit de gratis kits die met Click Joints Pro zijn gemaakt: CC0 VRoid AvatarSample D (10 delen, `printkit-d-30cm`), F en G (9 delen). Vormen onbewerkt; alleen verplaatst (7 mm uit elkaar bij elk gewricht) en gedraaid om de gewrichtsmiddens.
- GEZIEN: poses binnen de grenzen uit de kit-README's (schouder ±20, elleboog en knie 0 tot 135, heup 0 tot 60). F is de gecontroleerde zwaai uit `organisatie/codex/droombeelden/controle-f` (elleboog 86 en 85, heup 29, knie 93). D: ellebogen 105 en 100, linkerheup 50, knie 95. G: ellebogen 95, rechterheup 40, knie 60 en 70. Botsingstoets in het script: alleen buurdelen raken elkaar bij het gewricht, geen andere delen snijden.
- Knight en Barbarian zijn niet gebruikt: Pro 1.2.30 gaf op Knight 0 gewrichten (`dortus-lokaal/week-1218/werk/knight/bouw.json`), Barbarian heeft nog geen uitvoer. Dus drie VRoid-avatars.
- Kleuren per deel zijn ter illustratie (filamentkleuren), staat in beeld. Label "Render" rechtsboven, onderregel "Blender render of Click Joints Pro output on free VRoid sample avatars (CC0)". Geen claim over printen of klikken.
- Tafereel naar `commercie/filmpjes/recept/RECEPT.md`: mat PLA met printlagen, houten bureau en HDRI (Poly Haven CC0), groene snijmat, donkere vitrine met dezelfde delen in grijs, Cycles OptiX 128 samples.
- Hergebruikt van Codex: de pose van F en de gewrichtsgrenzen; scène en kleuren zijn nieuw (dichter bij Cleave: kleur per deel, snijmat, vitrine).

Opnieuw maken: `dortus-lokaal/hoofdbeeld-pro/run.sh <log> both 100 128` (wacht op het Blender-slot), dan `python maak_hoofd.py <rendermap> .`

## Keuring en blinde test
- Keuring: zie `hoofdbeeld-pro/keuring.md` (aparte keurder, rol Daan, naast Cleave).
- Blinde test: sets `organisatie/blindtest/sets/hoofdbeeld-pro-2026-12-17-breed.json` (tegen Cleave, CatPin, SlicerJoint Pro) en `-thumb.json` (tegen huidige live thumbnail en dezelfde drie). Uitslag komt in `organisatie/blindtest/uitslag/`.

## Uitslag keuring (17 dec, aparte keurder, `hoofdbeeld-pro/keuring.md`)
- Oordeel NEE voor alle vier. Naast Cleave: Cleave is mooier en verkoopt waarschijnlijk sneller (GOK keurder): een fijne sculpt tegen onze grove VRoid-STL's met vlakjes en kegelvormige mouwen ("ijshoorntje-handen"). Onze kop is voor VRoid-kopers wel sterker; naast ons huidige live beeld ongeveer gelijk.
- Na de keuring hersteld (zelf gezien, niet nagekeurd): voeten in beeld in beide vierkanten, kop vrij van hand en hoofd, voetregel op 1280 stopt voor de laars, Japanse ondertitel weg.
- Blijft open: de afwerking van de figuur zelf (vlakjes, mouwen). Dat zit in de STL, niet in de render; eerlijk oplossen kan alleen in het product (gladdere kleding bij Make watertight) of met een gedetailleerder CC0-model door Pro. Plus de blinde test (sets staan klaar).
- Dus: niet plaatsen tot de blinde test geslaagd is. Volgens de harde eis van Thijs is het nu een nee.
