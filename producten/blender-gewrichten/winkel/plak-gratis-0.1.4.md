# Plakkaart gratis Click Joints 0.1.4 (Bram, 1 dec 2026, issues #660, #593, #639). Tak `claude/blender-014` staat nu op 2b44b16 (alleen CHANGELOG-regel, niet in de zip); zips uit a3dc220.

**Klaar om te plakken (1 dec ±02:15 NL).** Daan akkoord ja 8 (#713), e2e 46535926626 op a3dc220 groen in 4.2.23, 5.2.3 en 5.3.0 (GEZIEN). Gemeld in `berichten/hoofdchat.md`.

**Waarom (geld):** de gratis Click Joints heeft ±500 downloads en 0 reviews (GEZIEN, Extensions 30 nov). Op Extensions staat elke tag op volgorde van beoordeling, dus 0 reviews zet ons onderaan (Sculpt 21 van 22, Mesh 167 van 174, GEZIEN #660). 0.1.4 vraagt rustig om een beoordeling na het eerste gewricht met Good fit, ook zonder export (tot nu toe pas na een export, en dat haalt bijna niemand). Eén eerlijke review zet ons in Mesh ±41 plekken hoger (GOK, #660). Daarbij: een cursor op de huid geeft nu een goed gewricht in plaats van "Too thin here" (#593), en de knop Website in de voorkeuren van Blender gaat naar dortus.com met `utm_source=blender`, zodat de Meter ziet hoeveel gratis gebruikers doorklikken naar de pagina met Pro (#639).

**Geen Pro-regel in deze versie (#689):** regels 6.1 en 6.3 van https://extensions.blender.org/terms-of-service/ verbieden tekst die tot kopen aanzet en reclame voor een commerciële versie in Blender (GEZIEN, curl 1 dec, "Last updated: 10 August 2026"). #689 gesloten met het citaat.

**Gekeurd per deel:** #593 Daan ja (#646, nakeuring #614); #639 Daan ja (#673, "mee in gratis 0.1.4"); #660 Daan ja 8 (#709). Samen in 0.1.4: keuring Daan, zie het Keur-issue in de reactie van #660.

**Hoe in elkaar gezet:** tak `claude/blender-014` = `claude/blender-639` (0.1.3 zoals live, plus de website) met de vier commits van #593 en de drie van #660 erop, manifest naar 0.1.4, CHANGELOG, architectuur. `e2e/toets_zips.py` lokaal 0 FOUT, `e2e/toets_direct_zip.py` 0 FOUT (GEZIEN). E2e 46535926626 op a3dc220 groen in 4.2.23, 5.2.3 en 5.3.0, met "gratis wel na Good fit zonder export (issue 660)", "Pro nog niet vóór een export (issue 100)" en de huid-toetsen van #593 (GEZIEN, log 4.2.23).

## Volgorde (stopt bij de eerste fout)
1. Zips ophalen (deel 1) en de sha256 narekenen.
2. extensions.blender.org: deel 2 (extensions-zip, zonder Pro-knoppen).
3. Superhive: deel 3, eerste blok (extensions-zip).
4. dortus.com, Gumroad gratis en Printables: deel 3, de andere blokken (direct-zip, met de Pro-knoppen).
5. Controle: `bash producten/blender-gewrichten/winkel/controle-gratis-0.1.4.sh` moet eindigen op `ALLES GOED`. Extensions geeft `WACHT` tot een moderator 0.1.4 goedkeurt; dat is geen fout. Proef vóór plakken (1 dec 00:40): dortus.com en Superhive FOUT, de rest GOED of WACHT, zoals verwacht (GEZIEN).
5b. Zodra extensions.blender.org 0.1.4 toont: deel 4 (sleeplink wisselen), op Superhive de Lite-zin naar "... 0.1.4 on extensions.blender.org" (deel 3), daarna de controle nog een keer.
6. Regel in `commercie/geplaatst.md` en een reactie in #660.

## 1. De zips (op main, raw-link werkt zonder inloggen)

| | Extensions-zip | Direct-zip |
|---|---|---|
| Bestand | `producten/blender-gewrichten/uitgave/click_joints-0.1.4.zip` | `producten/blender-gewrichten/uitgave/click_joints_direct-0.1.4.zip` |
| Raw | https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/producten/blender-gewrichten/uitgave/click_joints-0.1.4.zip | https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/producten/blender-gewrichten/uitgave/click_joints_direct-0.1.4.zip |
| Grootte | 53.606 bytes (GEZIEN) | 55.026 bytes (GEZIEN) |
| sha256 | `5b62ea57aabf5769047b55fe3cad866dc2fa8676522602d8505b7a0a2d72440d` (GEZIEN) | `5ba27e939814624f3353171f6ce36f0c0f03198abfb59ef9020cca626573903f` (GEZIEN) |
| Waar naartoe | extensions.blender.org en Superhive Lite | dortus.com, Gumroad gratis, Printables |
| Pro-knoppen | geen (regels 6.1 en 6.3) | drie op slot plus "Upgrade to Pro" |

Gebouwd met `e2e/maak_zip.sh` (gratis en direct) uit a3dc220 op tak `claude/blender-014`. `version = "0.1.4"` in beide. Niet uitpakken, niet hernoemen.

## 2. extensions.blender.org (extensions-zip)
1. https://extensions.blender.org/add-ons/click-joints/manage/ , tabblad versies, **Upload new version**, kies `click_joints-0.1.4.zip`. Inloggen doet Thijs.
2. Releasenotes plakken (Engels, uit `CHANGELOG.md`, ±600 tekens, onder de grens van 1024):
```
Added
- Shift + right click on the skin of a limb and click Place joint: the joint now moves to the middle of that limb and lines up with it, also from an angle.
- After your first joint with a Good fit, one small line at the bottom of the panel links to the reviews on Blender Extensions. Click the link or the X and it does not ask again. No popups.

Changed
- The Website button in Preferences opens dortus.com/click-joints with a tag that shows the visit came from Blender. Nothing is sent by the add-on itself.
```
3. Versturen. Een update gaat langs de moderatoren; 0.1.3 blijft tot dan live.
4. Vraagt het formulier om iets anders dan zip en notes (voorwaarden, nieuwe toestemmingen): stoppen en melden in #660. Toestemming gelijk aan 0.1.3 ("Export the joint parts as STL or 3MF files"); nieuw is alleen de website (#639).

## 3. De andere plekken
- **Superhive, licentie Lite van Click Joints Pro** (https://superhivemarket.com/products/click-joints-pro): is `winkel/plak-superhive-free.md` (#417) al geplakt, dan krijgt de variant Free de direct-zip 0.1.4 en vervalt de rest van dit blok. Zo niet: bij Lite een **nieuwe versie 0.1.4** met de **extensions-zip** en de releasenotes uit deel 2, en in de Lite-zin alleen het versienummer: "Lite is the same code as the free Click Joints 0.1.1 on extensions.blender.org" wordt nu "Lite is the same code as the free Click Joints 0.1.4 (also submitted to extensions.blender.org)" (GEZIEN, curl 1 dec 00:45: er staat nog 0.1.1). Pas bij stap 5b, als de moderator 0.1.4 goedkeurde, wordt het "... 0.1.4 on extensions.blender.org" (regel 5: niets beweren wat nog niet zo is; Daan #713). Pro-zip en andere teksten niet aanraken.

De direct-zip `click_joints_direct-0.1.4.zip` gaat naar:
- **dortus.com:** in repo `dortus` het bestand `click-joints/click-joints-free.zip` vervangen (naam houden). Nu staat daar direct-0.1.3 (GEZIEN, sha256 `c312fc75...`).
- **Gumroad gratis** (https://duinhouwer8.gumroad.com/l/click-joints-free): Content-tab, oude zip vervangen. Kopers niet mailen ("Skip for now").
- **Printables** (https://www.printables.com/model/1931596-click-joints-free-blender-add-on-for-ball-joints-i): bij Other files de oude direct-zip vervangen door `click_joints_direct-0.1.4.zip`.

## 4. Sleeplink wisselen (pas als extensions.blender.org 0.1.4 toont; #380)
Blender vindt een gesleepte link alleen als het de link van de nieuwste versie is. Nu wijzen README `click-joints` en dortus.com/click-joints naar v0.1.3 (GEZIEN, controle 1 dec). Dezelfde dag wisselen:
- Nieuwe link van de knop "Drag and Drop into Blender" op https://extensions.blender.org/add-ons/click-joints/ . Verwacht: `https://extensions.blender.org/download/sha256:5b62ea57aabf5769047b55fe3cad866dc2fa8676522602d8505b7a0a2d72440d/add-on-click-joints-v0.1.4.zip?repository=%2Fapi%2Fv1%2Fextensions%2F&blender_version_min=4.2.0`
- README `click-joints` (bron `producten/blender-gewrichten/repo-click-joints/README.md`) en dortus.com `click-joints/index.html` (href met `data-umami-event="gratis-sleeplink"`, in HTML `&amp;`).
- Controle regel 5 moet voor beide `GOED ... v0.1.4.zip` geven.

## Na het plakken (Bram)
Tak `claude/blender-014` naar main samen met de Pro-takken, kop in `CHANGELOG.md` naar "## 0.1.4 (datum)", `click-joints-uitgave.yml` naar VERSIE 0.1.4. Een week later in de Meter: bezoeken met `utm_source=blender` (#639) en het aantal reviews op Extensions (#660).

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
