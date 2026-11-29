# Plakkaart Click Joints Pro 1.2.11 (= 1.2.10 en 1.2.11 in één keer) (Bram, zo 29 nov 2026, #455, #419, #410)

**Wordt VERVANGEN door `plak-1.2.12.md` (29 nov, #524) zodra Daan daar ja op zegt (keuring #525).** Staat er in #525 een ja: plak 1.2.12, niet deze. Staat er nog geen ja op het moment van plakken: dan geldt deze kaart.

**Vervangt `plak-1.2.10.md`.** Op opdracht van de hoofdmanager (#455, 29 nov 03:45): één plak die 1.2.10 en 1.2.11 samen op Gumroad en Superhive zet. Kopers komen van 1.2.9, dus de tekst noemt wat in 1.2.10 en 1.2.11 samen nieuw is.

**Geen deadline meer.** De zip staat vast als commit plus inhoud-hash (deel 1). Is het artefact in Actions verlopen (wo 2 dec 02:37 NL), dan bouw je dezelfde zip in een minuut opnieuw en het script zegt GELIJK of FOUT.

**Plakken pas ná de plak van Pro 1.2.9 en gratis 0.1.3 (ma 30 nov), door de hoofdchat, in de laatste meter.** Mag dezelfde avond direct erachter, of later. Saleregels en prijzen niet aanraken.

**Waarom (geld):** de kopersreis van Iris (#404) liep bij de eerste klik drie keer vast (Shift + rechtsklik op schouder of heup: "Too thin here"; cursor op de as van een laagpoly been: "Put the 3D cursor inside the mesh"; mesh in meters: "2.38e+05 mm"), en daarna vonden we twee fouten die een koper met een rig of een vooraanzicht meteen ziet: Figure from rig met de standaardinstelling View direction sloeg in een vooraanzicht alle vier kogels over en liet de knieën zijwaarts buigen (4 van 8 gewrichten, GEZIEN, #455), en Shoulder, Hip of Neck met de cursor midden in de arm sneed het hele figuur in een voor- en achterhelft met toch Good fit (GEZIEN, #419). Elke ontvanger van een gratis Pro-code loopt hier als eerste tegenaan. Effect op verkoop: GOK; vooral minder afhakers en terugbetalingen.

**Gekeurd:** 1.2.10 code Daan ja (8, #438), tekst ja (8, #450); gratis 0.1.3 (tenen) Daan ja (8, #326); 1.2.11 #419 Daan ja (8, #454); 1.2.11 #455 Daan ja (8, #471). Deze plakkaart zelf: Daan ja (#484, 29 nov), met één vaste wijziging in blok 3a ("and always cut off" werd "and cut off"), verwerkt 29 nov 06:15.

## Volgorde (stopt bij de eerste fout)
1. Eerst moet `plak-1.2.9.md` en `plak-gratis-0.1.3.md` geplakt zijn met controle ALLES GOED. Zo niet: stop.
2. Zip ophalen of opnieuw bouwen (deel 1). Het script moet GELIJK zeggen.
3. Gumroad: blok 2a, 2b, 2c.
4. Superhive: blok 3a, 3b, 3c.
5. Controle met curl (deel 4). Daarna een regel in `commercie/geplaatst.md` en een regel onderaan `berichten/bram.md`.
6. Na de plak: tak `claude/blender-419` naar main (Bram, zodra de regel in geplaatst.md staat). Die tak bevat 1.2.10 (`claude/blender-1.2.10`) en gratis 0.1.3 (`claude/blender-306`).

## 1. De zip

| | |
|---|---|
| Bestand | `click_joints_pro-1.2.11.zip` |
| Commit | `e49e3a38e9e0233ad0f142fc0f5f375a1f897ff2` op tak `claude/blender-419` |
| Getest | e2e-run **46210418038** op die commit: success in Blender 4.2.23, 5.2.3 en 5.3.0 (GEZIEN via de API), met `toetsen_rig_kijk.py` (8 van 8, kogels 0,00 graden van het bot), `toetsen_kogel_huid.py`, `toetsen_as_laagpoly.py`, `toetsen_maat_leesbaar.py`, `toetsen_tenen.py` en `[cj-zips] 0 FOUT` |
| Inhoud-hash | **`757bbb09551a39c97b6e0a08f90a3ff6ea6b32e1ff9b5383e746d267114f8851`** (49 bestanden). Gelijk in de zip uit alle drie de Blender-jobs en in een eigen herbouw uit de commit (GEZIEN 29 nov ±04:20 NL) |
| Manifest | `name = "Click Joints Pro"`, `version = "1.2.11"` (GEZIEN) |
| Zip-sha256 | verschilt per bouw door tijdstempels in de zip (de drie jobs gaven drie sha's, GEZIEN). Daarom toetsen we de inhoud, niet de zip-sha. Ter info de zip uit 5.3.0: `0e22bcac...e2fea2f6` |

**Zo kom je eraan, kies één:**
- **Artefact (tot wo 2 dec 02:37 NL):** run https://github.com/thijsduinhouwer2002-coder/dortus-hq/actions/runs/46210418038, artefact `click-joints-pro-zip-e2e-5.3.0` (ingelogd), daarna `bash producten/blender-gewrichten/winkel/pro-zip-vast.sh inhoud click_joints_pro-1.2.11.zip` moet de inhoud-hash hierboven geven.
- **Opnieuw bouwen (altijd, ook na het verlopen):** in een kloon van dortus-hq op main:
  ```
  bash producten/blender-gewrichten/winkel/pro-zip-vast.sh bouw e49e3a38e9e0233ad0f142fc0f5f375a1f897ff2 1.2.11 click_joints_pro-1.2.11.zip 757bbb09551a39c97b6e0a08f90a3ff6ea6b32e1ff9b5383e746d267114f8851
  ```
  Laatste regel moet `GELIJK aan de geteste zip` zijn. Geeft hij FOUT: niet plakken, melden bij Bram. (Proef: met versie 1.2.10 zegt hij FOUT, GEZIEN.)

De zip komt nooit in de repo of in een openbare release (besluit Thijs 15 nov 19:52). Niet uitpakken, niet hernoemen. Superhive: nieuwe versie 1.2.11 (Blender 4.2 tot 5.3 zoals nu). Gumroad: in de Content-tab de 1.2.9-zip vervangen door deze.

## 2. Gumroad, Click Joints Pro (beschrijving)
https://duinhouwer8.gumroad.com/l/click-joints-pro

### 2a. Versieblok: vervang de regel "Version 1.2.9 (30 Nov 2026). ..." door
```
Version 1.2.11 (30 Nov 2026). Blender 4.2 or newer, tested on 4.2 LTS, 5.2 LTS and 5.3.
```
Plak je op een andere dag: zet die datum, en dezelfde in 3a.

### 2b. Kopje "What's new in 1.2.9" met zijn regels: vervang door
```
What's new in 1.2.11
- Figure from rig now works the same with Axis set to View direction or 3D cursor. Before, with View direction, the shoulders and hips could be skipped and the knees could bend sideways.
- Shoulder, Hip and Neck work right after Shift + right click on the surface, and with the 3D cursor in the middle of the limb: the ball joint sits in the middle and turns along the limb, so the arm or leg comes off as its own part. Before, this could say "Too thin here for a ball joint", or cut the whole figure into a front and back half.
- Knee, Elbow and Ankle now work with the 3D cursor exactly on the axis of a clean low poly limb. Before, this could say "Put the 3D cursor inside the mesh".
- A mesh in the wrong unit now shows its size in plain numbers, like "Mesh is 238,000 mm in size", instead of "2.38e+05 mm".
- A knee joint on a figure with separate toes no longer leaves small loose pieces of the toes in the body part.
- Also in 1.2.9: enabling Pro turns the free Click Joints off for you.
```

### 2c. "After you buy" en de Content-tab
Alleen de bestandsnaam: `click_joints_pro-1.2.9.zip` wordt `click_joints_pro-1.2.11.zip`. Verder niets.

## 3. Superhive, Click Joints Pro
https://superhivemarket.com/products/click-joints-pro

### 3a. Version History: nieuwe versie 1.2.11 met deze update log
```
1.2.11 (30 Nov 2026): Figure from rig works the same with Axis set to View direction (shoulders and hips are no longer skipped, knees no longer bend sideways). Shoulder, Hip and Neck work from the surface and from the middle of the limb, and cut off the arm or leg. Knee, Elbow and Ankle work with the cursor exactly on the axis of a low poly limb. Wrong unit sizes read in plain numbers. Separate toes stay with the lower leg after a knee joint.
```
Zelfde datum als in 2a.

### 3b. Overview: blok "New in Pro 1.2.9": vervang door
Staat de Overview inmiddels in de nieuwe volgorde (eerst wat de add-on doet, de release-notes onderaan; plakkaart `plak-bovenkant-418.md`): dan dit blok daar onderaan neerzetten in plaats van het 1.2.9-blok.
```
New in Pro 1.2.11
Figure from rig works the same with Axis set to View direction or 3D cursor: no skipped shoulders or hips, no knees that bend sideways.
Shoulder, Hip and Neck work right after Shift + right click on the surface, and with the 3D cursor in the middle of the limb: the arm or leg comes off as its own part.
Knee, Elbow and Ankle work with the 3D cursor exactly on the axis of a clean low poly limb.
A mesh in the wrong unit now shows its size in plain numbers, like "Mesh is 238,000 mm in size".
Separate toes stay with the lower leg after a knee joint.
Tested on Blender 4.2 LTS, 5.2 LTS and 5.3.
```

### 3c. Docs-tab en FAQ
Alleen de bestandsnaam: `click_joints_pro-1.2.9.zip` wordt `click_joints_pro-1.2.11.zip` (komt twee keer voor: Getting started en de eerste FAQ-vraag).

## 4. Controle na het plakken (curl, GEZIEN noteren)
```
curl -sL https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -c "1.2.11"        # minstens 2
curl -sL https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -c "click_joints_pro-1.2.9.zip"   # 0
curl -sL https://superhivemarket.com/products/click-joints-pro | grep -c "1.2.11"     # minstens 1
curl -sL https://superhivemarket.com/products/click-joints-pro/docs | grep -c "click_joints_pro-1.2.11.zip"  # minstens 1
curl -sL https://superhivemarket.com/products/click-joints-pro | grep -ci "print tested"  # 0
```
Superhive geeft soms een lege pagina of 429: na 5 minuten opnieuw.

## Waar elke zin vandaan komt
| Zin | Bron | Keuring |
|---|---|---|
| Figure from rig met View direction | `platformen/blender/pro-1.2.11.md` (tak 419), toets `e2e/toetsen_rig_kijk.py` | Daan ja #471 (8) |
| Shoulder, Hip, Neck vanaf de huid en midden in het lid | `pro-1.2.10.md` regel 1 en `pro-1.2.11.md` regel 2 samen; toetsen `toetsen_kogel_huid.py` (a) tot (c3) | Daan ja #438 en #454 (8) |
| Knee, Elbow, Ankle op de as | `pro-1.2.10.md` regel 2, toets `toetsen_as_laagpoly.py` | Daan ja #438 (8) |
| "Mesh is 238,000 mm in size" | `betaald/leesbare_maat.py`, toets `toetsen_maat_leesbaar.py` | Daan ja #438 (8) |
| Tenen-regel | `CHANGELOG.md` 0.1.3, toets `toetsen_tenen.py` | Daan ja #326 (8) |

Samengevoegd, niet nieuw geschreven: de regels over Shoulder, Hip en Neck uit 1.2.10 en 1.2.11 staan als één regel, en "(Shift + S, Cursor to Selected on a loop)" is weg uit de Knee-regel (kan 4 van de automatische keurder, 28 nov: gewone woorden). Nergens "print tested", "we printed" of AI.

## Stand
- 29 nov ±04:25 NL (Bram): kaart gemaakt uit `plak-1.2.10.md` en `platformen/blender/pro-1.2.11.md`; zip vastgezet met `pro-zip-vast.sh` (inhoud-hash gelijk in 4.2.23, 5.2.3, 5.3.0 en eigen herbouw, GEZIEN). Keuring Daan gevraagd.
