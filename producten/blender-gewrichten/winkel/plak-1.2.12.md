# Plakkaart Click Joints Pro 1.2.12 (= 1.2.10, 1.2.11 en 1.2.12 in één keer) (Bram, zo 29 nov 2026, #524)

**Vervangt `plak-1.2.11.md`.** Zelfde opbouw en zelfde blokken; er komen twee regels bij (deel 2b en 3a) en het bestand en de versie heten 1.2.12. Kopers komen van 1.2.9, dus de tekst noemt wat in 1.2.10, 1.2.11 en 1.2.12 samen nieuw is.

**Plakken pas ná de plak van Pro 1.2.9 en gratis 0.1.3 (ma 30 nov), door de hoofdchat, in de laatste meter.** Mag dezelfde avond direct erachter, of later. Daarna pas de bovenkant (`plak-bovenkant-418.md`, Daan K2 in #517: samen met of na 1.2.10). Saleregels en prijzen niet aanraken.

**Waarom (geld):** 1.2.11 had nog twee fouten die een koper meteen ziet, allebei gemeld vanuit het werk aan filmpjes en beelden: na Knee of Elbow op een figuur zonder rig draaide de schuif Bend het hele lijf om de knie in plaats van het onderbeen (#493, melding Regisseur), en Elbow met de as langs het lijf (arm buigt omhoog) haalde op de Knight het hoofd weg en zei toch "Hinge placed" (deel A 213 x 57 x 202 mm in plaats van 250 hoog, #505, melding Beeldmaker, GEZIEN). Elke ontvanger van een gratis Pro-code loopt daar tegenaan. Eén plak in plaats van twee kost de hoofdchat niets extra. Daarbij blijft alles van 1.2.11 erin (Figure from rig met View direction, Shoulder, Hip en Neck vanaf de huid, enz.). Effect op verkoop: GOK; vooral minder afhakers en terugbetalingen, en de film "Click the knee" op een kale sculpt (Daan K1, #517) kan pas als dit live staat.

**Gekeurd:** alles van `plak-1.2.11.md` (Daan ja #484 en de keuringen die daar staan); 1.2.12 code #493 Daan ja (8, #494), #505 Daan nee (7, #506) en na de WARNING ja (8, #508). Deze plakkaart: Daan ja (8, #525, 29 nov ±13:10 NL).

## Volgorde (stopt bij de eerste fout)
1. Eerst moet `plak-1.2.9.md` en `plak-gratis-0.1.3.md` geplakt zijn met controle ALLES GOED. Zo niet: stop.
2. Zip ophalen of opnieuw bouwen (deel 1). Het script moet GELIJK zeggen.
3. Gumroad: blok 2a, 2b, 2c.
4. Superhive: blok 3a, 3b, 3c.
5. Controle met curl (deel 4). Daarna een regel in `commercie/geplaatst.md` en een regel onderaan `berichten/bram.md`.
6. Dan pas de bovenkant van #418 (`plak-bovenkant-418.md`).
7. Na de plak: tak `claude/blender-419` naar main (Bram, zodra de regel in geplaatst.md staat). Die tak bevat 1.2.10 (`claude/blender-1.2.10`) en gratis 0.1.3 (`claude/blender-306`).

## 1. De zip

| | |
|---|---|
| Bestand | `click_joints_pro-1.2.12.zip` |
| Commit | `06d47adf` op tak `claude/blender-419` (de tip `e5646e23` verandert alleen de note in `platformen/`, de zip is gelijk, GEZIEN) |
| Getest | e2e-run **46240987322** op 06d47ad: success in Blender 4.2.23, 5.2.3 en 5.3.0 (GEZIEN via de API). In alle drie `[cj-betaald] klaar: 0 FOUT` (met `toetsen_knie_eind.py` en `toetsen_elleboog_lijf.py`), `[cj-rigkijk]`, `[cj-armen]`, `[cj-rigify]`, `[cj-direct-zip]` 0 FOUT (GEZIEN, logs). De tenen-toets liep in 4.2.23 en 5.3.0 met 0 FOUT; in 5.2.3 sloeg hij over omdat Human Base Meshes niet te downloaden was (GEZIEN, log "OVERGESLAGEN"); in 5.2.3 was hij groen in run 46081457885 en de code van de tenen is sindsdien niet veranderd |
| Inhoud-hash | **`aafdab907e868d31e50c6949cba66711eb9588bef504969a5f38b3dbe765b795`** (50 bestanden). Gelijk in de zip uit alle drie de Blender-jobs van 46240987322 en in een eigen herbouw uit 06d47ad en uit e5646e2 (GEZIEN 29 nov ±12:30 NL) |
| Manifest | `name = "Click Joints Pro"`, `version = "1.2.12"` (GEZIEN) |
| Zip-sha256 | verschilt per bouw door tijdstempels; daarom toetsen we de inhoud |

**Zo kom je eraan, kies één:**
- **Artefact (tot wo 2 dec 09:32 NL):** run https://github.com/thijsduinhouwer2002-coder/dortus-hq/actions/runs/46240987322, artefact `click-joints-pro-zip-e2e-5.3.0` (ingelogd), daarna `bash producten/blender-gewrichten/winkel/pro-zip-vast.sh inhoud click_joints_pro-1.2.12.zip` moet de inhoud-hash hierboven geven.
- **Opnieuw bouwen (altijd, ook na het verlopen):** in een kloon van dortus-hq op main:
  ```
  bash producten/blender-gewrichten/winkel/pro-zip-vast.sh bouw 06d47adf 1.2.12 click_joints_pro-1.2.12.zip aafdab907e868d31e50c6949cba66711eb9588bef504969a5f38b3dbe765b795
  ```
  Laatste regel moet `GELIJK aan de geteste zip` zijn. Geeft hij FOUT: niet plakken, melden bij Bram.

De zip komt nooit in de repo of in een openbare release (besluit Thijs 15 nov 19:52). Niet uitpakken, niet hernoemen. Superhive: nieuwe versie 1.2.12 (Blender 4.2 tot 5.3 zoals nu). Gumroad: in de Content-tab de 1.2.9-zip vervangen door deze.

## 2. Gumroad, Click Joints Pro (beschrijving)
https://duinhouwer8.gumroad.com/l/click-joints-pro

### 2a. Versieblok: vervang de regel "Version 1.2.9 (30 Nov 2026). ..." door
```
Version 1.2.12 (30 Nov 2026). Blender 4.2 or newer, tested on 4.2 LTS, 5.2 LTS and 5.3.
```
Plak je op een andere dag: zet die datum, en dezelfde in 3a.

### 2b. Kopje "What's new in 1.2.9" met zijn regels: vervang door
```
What's new in 1.2.12
- Knee, Elbow and Ankle on a figure: the lower leg, forearm or foot is now the part that moves with the Bend slider. Before, the slider could turn the whole body around the knee.
- A hinge whose axis runs along the body (for example an elbow that bends up) no longer removes part of the figure far from the joint, such as the head. If a part far from the joint still changes, the panel tells you with a warning instead of only "Hinge placed".
- Figure from rig now works the same with Axis set to View direction or 3D cursor. Before, with View direction, the shoulders and hips could be skipped and the knees could bend sideways.
- Shoulder, Hip and Neck work right after Shift + right click on the surface, and with the 3D cursor in the middle of the limb: the ball joint sits in the middle and turns along the limb, so the arm or leg comes off as its own part. Before, this could say "Too thin here for a ball joint", or cut the whole figure into a front and back half.
- Knee, Elbow and Ankle now work with the 3D cursor exactly on the axis of a clean low poly limb. Before, this could say "Put the 3D cursor inside the mesh".
- A mesh in the wrong unit now shows its size in plain numbers, like "Mesh is 238,000 mm in size", instead of "2.38e+05 mm".
- A knee joint on a figure with separate toes no longer leaves small loose pieces of the toes in the body part.
- Also in 1.2.9: enabling Pro turns the free Click Joints off for you.
```

### 2c. "After you buy" en de Content-tab
Alleen de bestandsnaam: `click_joints_pro-1.2.9.zip` wordt `click_joints_pro-1.2.12.zip`. Verder niets.

## 3. Superhive, Click Joints Pro
https://superhivemarket.com/products/click-joints-pro

### 3a. Version History: nieuwe versie 1.2.12 met deze update log
```
1.2.12 (30 Nov 2026): The Bend slider moves the lower leg, forearm or foot, not the body. A hinge with its axis along the body no longer removes the head or other parts far from the joint; if something still changes, you get a warning. Figure from rig works the same with Axis set to View direction. Shoulder, Hip and Neck work from the surface and from the middle of the limb, and cut off the arm or leg. Knee, Elbow and Ankle work with the cursor exactly on the axis of a low poly limb. Wrong unit sizes read in plain numbers. Separate toes stay with the lower leg after a knee joint.
```
Zelfde datum als in 2a.

### 3b. Overview: blok "New in Pro 1.2.9": vervang door
Staat de Overview inmiddels in de nieuwe volgorde (eerst wat de add-on doet, de release-notes onderaan; plakkaart `plak-bovenkant-418.md`): dan dit blok daar onderaan neerzetten in plaats van het 1.2.9-blok.
```
New in Pro 1.2.12
The Bend slider moves the lower leg, forearm or foot after Knee, Elbow or Ankle, not the whole body.
An elbow that bends up no longer removes the head or other parts far from the joint; if something still changes, the panel warns you.
Figure from rig works the same with Axis set to View direction or 3D cursor: no skipped shoulders or hips, no knees that bend sideways.
Shoulder, Hip and Neck work right after Shift + right click on the surface, and with the 3D cursor in the middle of the limb: the arm or leg comes off as its own part.
Knee, Elbow and Ankle work with the 3D cursor exactly on the axis of a clean low poly limb.
A mesh in the wrong unit now shows its size in plain numbers, like "Mesh is 238,000 mm in size".
Separate toes stay with the lower leg after a knee joint.
Tested on Blender 4.2 LTS, 5.2 LTS and 5.3.
```

### 3c. Docs-tab en FAQ
Alleen de bestandsnaam: `click_joints_pro-1.2.9.zip` wordt `click_joints_pro-1.2.12.zip` (komt twee keer voor: Getting started en de eerste FAQ-vraag).

## 4. Controle na het plakken (curl, GEZIEN noteren; telt voorkomens, niet regels)
```
curl -sL -A "Mozilla/5.0" https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -o "1\.2\.12" | wc -l        # minstens 2
curl -sL -A "Mozilla/5.0" https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -o "click_joints_pro-1\.2\.9\.zip" | wc -l   # 0
curl -sL -A "Mozilla/5.0" https://superhivemarket.com/products/click-joints-pro | grep -o "1\.2\.12" | wc -l     # minstens 1
curl -sL -A "Mozilla/5.0" https://superhivemarket.com/products/click-joints-pro/docs | grep -o "click_joints_pro-1\.2\.12\.zip" | wc -l  # minstens 1
curl -sL -A "Mozilla/5.0" https://superhivemarket.com/products/click-joints-pro | grep -oi "print tested" | wc -l  # 0
```
Superhive geeft soms een lege pagina of 429: na 5 minuten opnieuw.

## Waar elke zin vandaan komt
| Zin | Bron | Keuring |
|---|---|---|
| Bend-schuif draait het eind van het lid | `platformen/blender/pro-1.2.12.md` regel 1 (tak 419), toets `e2e/toetsen_knie_eind.py` (zonder fix 2 FOUT, met fix 0 FOUT) | code Daan ja #494 (8) |
| Niets ver van het gewricht weg, anders een warning | `pro-1.2.12.md` regel 2, `betaald/verlies.py`, toets `toetsen_elleboog_lijf.py` (oud 202,4 mm, nieuw 250,0 mm) | code Daan ja #508 (8) |
| Figure from rig met View direction | `pro-1.2.11.md`, toets `toetsen_rig_kijk.py` | Daan ja #471 (8) |
| Shoulder, Hip, Neck vanaf de huid en midden in het lid | `pro-1.2.10.md` en `pro-1.2.11.md`; toetsen `toetsen_kogel_huid.py` | Daan ja #438 en #454 (8) |
| Knee, Elbow, Ankle op de as | `pro-1.2.10.md`, toets `toetsen_as_laagpoly.py` | Daan ja #438 (8) |
| "Mesh is 238,000 mm in size" | `betaald/leesbare_maat.py`, toets `toetsen_maat_leesbaar.py` | Daan ja #438 (8) |
| Tenen-regel | `CHANGELOG.md` 0.1.3, toets `toetsen_tenen.py` | Daan ja #326 (8) |

De vijf oude regels zijn letterlijk die uit `plak-1.2.11.md` (Daan ja #484). De twee nieuwe regels komen uit de note 1.2.12; "always" is weggelaten bij de Bend-regel (zelfde reden als Daans vaste wijziging in #484: niet meer beloven dan de toets laat zien) en "The joint itself bends the same way as before" is weg (zegt een koper niets). De warning-zin belooft niet dat er nooit iets weg gaat (eerlijk, regel 5; zie #506). Nergens "print tested", "we printed" of AI.

## Stand
- 29 nov ±12:35 NL (Bram): kaart gemaakt uit `plak-1.2.11.md` en `platformen/blender/pro-1.2.12.md` (tak 419); zip vastgezet, inhoud-hash gelijk in 4.2.23, 5.2.3, 5.3.0 en twee eigen herbouwen (GEZIEN). Keuring Daan gevraagd (#525).
- 29 nov ±13:10 NL: Daan ja (8, #525), ook op de warning-zin. `plak-1.2.11.md` is vervallen.
- 29 nov ±20:30 NL (Bram): zip opnieuw gebouwd uit 06d47adf, GELIJK aan de geteste zip (GEZIEN). Op die zip met Blender 5.3.0 de proef van #549 gedraaid (Mixamo-FBX van de robot, scène in meters, nep-vooraanzicht, Axis op View direction): 9 gewrichten, kogels in nek, beide schouders en beide heupen (GEZIEN, `proeven/proef_549_fbx.py` modus `fbx_m_kijk`). De fout die de Regisseur op main zag zit dus niet in 1.2.12; de regel "Figure from rig now works the same with Axis set to View direction" in 2b dekt hem. Klaar om te plakken gemeld in `berichten/hoofdchat.md` en #317.
