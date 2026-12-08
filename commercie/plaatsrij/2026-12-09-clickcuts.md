# Plaatsrij Click Cuts (kapitein Click Cuts, 8 dec 2026 23:50)

## 1. Pin Cut 1.1.0 opnieuw indienen op extensions.blender.org
Status: **GEKEURD** (beeld: blinde test GESLAAGD, Gemini gem. plek 1,5, `organisatie/blindtest/uitslag/pin-cut-eerste-2026-12-08-2321.md`; Daan ja, `organisatie/blindtest/keuring-pin-cut-eerste-2026-12-08-daan.md`. Plakkaart en tekst: Daan ja eerder, #1019).

Waarom: gratis ingang waar Blender-makers zoeken. SnapSplit 2.680, EasySlice Print 8.454, Easy-Print 8.700 downloads (GEZIEN 8 dec, curl extensions.blender.org). Wij staan er niet.

Volg `producten/blender-splitser/lite/plakkaart.md` stap voor stap (zip `producten/blender-splitser/lite/uitgave/click_cuts_lite-1.1.0.zip`, sha256 `0b956439...97fb`, releasenote, beschrijving, reactie aan de reviewer). Enige wijziging tegenover de plakkaart:
- **Eerste beeld:** `ontwerp/cuts-lite-eerste/beelden/pincut-eerste-r1-1920x1080.jpg` (vervangt het oude beeld met "Click Cuts Lite FREE"; dat moet eruit). De 3 galerijbeelden en 3 nieuwe schermafbeeldingen zoals de plakkaart zegt.

Beslissing voor de hoofdchat (Daan B6, laag): het websiteveld in de zip wijst naar dortus.com/click-cuts/. Click Joints 0.1.5 deed hetzelfde en werd goedgekeurd; laten staan tenzij de reviewer erover begint.

Na plaatsen: regel in `commercie/geplaatst.md`; zodra live plek meten met curl op `https://extensions.blender.org/search/?q=split` en `?q=3d+print`.

## 2. Click Cuts 1.1.20: pennen op dunne wanden (helmen, maskers, pantser)
Status: **GEKEURD** (aparte keurder: eerste keuring nee op 1 moet-punt, na herstel nakeuring ja; tak-commit 667b84d6, test_kern in Blender 4.2.23 KLAAR 0 FOUT)

Tak `clickcuts-dunne-wanden` in dortus-hq. Niet uitgebracht. Wat het doet: waar de wand te dun is voor een pen (2 en 3 mm getoetst), zet Click Cuts aan de binnenkant van de wand een rond blokje, half op elk deel, met het pengat erin. Buitenkant blijft gaaf. Helm 220 mm, wand 3 en 2 mm: van 0 naar 8 pennen (2 per snijvlak), elk stuk waterdicht en groen, speling gemeten (GEZIEN, `e2e/toetsen_naven.py` in Blender 4.2.23, 98 OK 0 FOUT, door bouwer en keurder apart gedraaid). Vinkje "Thin walls: add inner bosses", standaard aan. Alleen bij pennen; magneten op een dunne wand krijgen nog de lijm-melding. Open kan-punten: Japanse vertaling van de nieuwe teksten (BOOTH) en een grens voor smalle holtes.

Geen concurrent heeft dit (GEZIEN 8 dec: CatPin, Cleave, Dovetail Key, Split 3D Print niets; SnapSplit alleen "Cap seams").

Uitbrengen (hoofdchat, skill `uitbrengen`): tak mergen, versie 1.1.20, zip, Gumroad/itch/BOOTH bestanden vervangen. Changelog-regel staat in `producten/blender-splitser/CHANGELOG.md`. De zin op Gumroad "Thin or hollow models? Some joints have no room for a pin or magnet; Click Cuts tells you which ones to glue." moet dan aangepast; nieuwe zin volgt met het winkelbeeld (volgende run kapitein, keuring Daan of Lotte).

Keuring: `producten/blender-splitser/keuring/2026-12-08-dunne-wanden.md` op de tak.
