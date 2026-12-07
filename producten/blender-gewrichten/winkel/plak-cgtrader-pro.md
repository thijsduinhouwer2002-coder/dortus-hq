# Plakkaart CGTrader: concept Click Joints Pro van 1.2.12 naar 1.2.16 (Productbouwer, ma 7 dec 2026, issue #1010)

**Alleen Thijs:** publiceren kan pas als hij de Hyperwallet-controle afmaakt (https://cgtrader.payouts.hyperwallet.com, mail "Issue verifying taxpayer information" van 4 dec 13:46, `commercie/geplaatst.md` r. 267).

**Voor:** hoofdchat, na keuring door Daan. Het concept staat al op CGTrader (vr 4 dec 13:55, `commercie/geplaatst.md` r. 265, plakkaart `plak-cgtrader.md`, Daan ja #778), maar met zip 1.2.12, zonder VRoid-heupen en zonder avatarbeeld. Live op Gumroad staat 1.2.16 (GEZIEN curl ma 7 dec 11:22). Wie op CGTrader koopt, moet dezelfde versie krijgen, en de avatar-lijn is de zet van deze week (bord).
**Waarom (geld):** zodra Thijs de controle afmaakt, kan de hoofdchat meteen publiceren zonder eerst te repareren. Verwachting eerste maand: 0 tot 2 verkopen (GOK, zelfde als `plak-cgtrader.md`).

Alles wat niet hieronder staat (rubriek Scripts / Plugins > Modelling, $19, Royalty free No AI, Subscriptions en Enterprise uit, AI generated content aan, 18 tags, titel zonder leestekens) blijft zoals in het concept. Regels van CGTrader: `plak-cgtrader.md`. Geen links naar buiten, dus ook geen `utm_source=cgtrader`.

## 1. Bestand
Oude `click_joints_pro-1.2.12.zip` eruit, `click_joints_pro-1.2.16.zip` erin. Bouwen in een kloon van dortus-hq (`plak-1.2.16.md`, zelfde zip als op Gumroad):
```
bash producten/blender-gewrichten/winkel/pro-zip-vast.sh bouw 8facd57bed775545fcc33d0f462e9b89a1777775 1.2.16 click_joints_pro-1.2.16.zip e7340872d57c9d5aef5972dd214d54f8258ab17334359dd7858280c099bf0565
```
Laatste regel moet `GELIJK aan de geteste zip` zijn (52 bestanden; GEZIEN ma 7 dec 11:25, zelf gebouwd). Niet uitpakken, niet hernoemen.

## 2. Beelden (nu 5, worden 6)
Download door `https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/` voor het pad te zetten. Volgorde:
1. `ontwerp/pro-hoofdbeeld-held/beelden/held-knie-r4-gumroad-1920x1080.jpg` (blijft eerste; GESLAAGD, staat al in het concept)
2. **nieuw:** `ontwerp/pro-avatar-geposeerd/beelden/geposeerd-1920x1080.jpg` ("Your avatar, in a real pose.", blinde test GESLAAGD `organisatie/blindtest/uitslag/click-joints-pro-avatar-geposeerd-2026-12-04-2354.md`, Daan ja #894, live als cover op Gumroad en op Superhive)
3. tot 6: de vier overige beelden van het concept, volgorde gelijk (klik, bereik, strip-v2, blendkit-vierkant).
Waarom het held-beeld eerst blijft: CGTrader-kopers zijn meest makers van 3D-modellen, niet VRoid-gebruikers (GOK); het avatarbeeld op plek 2 laat de avatar-lijn zien zonder de thumbnail te veranderen die al gekeurd is.

## 3. Description: drie wijzigingen in het concept
**a. Bovenaan**, direct onder de vette kop `**Rigged? One button. Just an STL? Click the knee.**` en de alinea "Click Joints Pro turns your character ...", deze alinea erbij (letterlijk uit Gumroad 1.2.16 "What's new", ingekort):
```
**New: VRoid avatars.** Figure from rig now gives VRoid avatars working hips, and each leg is always its own part. Tested on four VRoid avatars at 300 mm in Blender 5.2: every leg is its own part, and one avatar went from 6 to 8 joints.
```
**b. Onder "Good to know"**, de regel met Blender-versies vervangen door de live Gumroad-regels:
```
- Best in Blender 4.5 and newer. In Blender 4.2 it works, but some joints may need to be placed by hand (the list tells you which).
- Tested in Blender 4.2, 5.2 and 5.3 on a MakeHuman figure, a Rigify metarig and three more test figures. Print the Fit test strip first: every printer is different.
```
**c. Laatste regel:** `Version 1.2.12. Made by Dortus.` wordt `Version 1.2.16. Made by Dortus.`

## Bron per zin (live Gumroad https://duinhouwer8.gumroad.com/l/click-joints-pro , curl ma 7 dec 11:22, GEZIEN)
| Zin | Bron |
|---|---|
| "Figure from rig now gives VRoid avatars working hips" | What's new in 1.2.15, eerste zin (letterlijk) |
| "and each leg is always its own part" | What's new in 1.2.16: "VRoid avatars: each leg is now always its own part." (samengevoegd, **voor Daan**) |
| "Tested on four VRoid avatars at 300 mm in Blender 5.2: every leg is its own part, and one avatar went from 6 to 8 joints." | What's new in 1.2.16, derde regel (letterlijk) |
| "**New: VRoid avatars.**" | kop, nieuw, **voor Daan** |
| Good to know, twee regels | Gumroad "Good to know", regel 3 en 4 (letterlijk) |
| Weggelaten | de links naar Extensions, de kit en de gratis printset (links naar buiten), de supportregel met GitHub en e-mail (in het concept staat al "Send a message through CGTrader") |

## Controle (hoofdchat)
1. Zip zegt GELIJK, versie 1.2.16 in het concept.
2. In de tekst geen link, geen e-mail; nergens "print tested", "printed"; geen AI.
3. Opslaan als concept; publiceren pas na Hyperwallet (Thijs).

## Na plaatsen
Regel onderaan `commercie/geplaatst.md`. Bij publiceren: link erbij en meten in "My Sales".

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
