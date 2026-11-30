# Plakkaart gratis Click Joints 0.1.3 (Bram, 28 nov 2026, issue #306)

**Plakken op ma 30 nov, door de hoofdchat, na de plak van Pro 1.2.9.** Vervangt de plakkaart van 0.1.2 (`platformen/blender/indienen.md`, kop "Update 0.1.2"): 0.1.2 staat in geen winkel behalve Printables (direct-zip, 27 nov), 0.1.3 heeft alles van 0.1.2 plus de tenenfix. Niet allebei uploaden.

**Waarom (geld):** de gratis versie is de weg naar Pro. Overal staat nu nog **0.1.1** (GEZIEN, curl 28 nov 02:15 NL: extensions.blender.org noemt alleen 0.1.1, `dortus.com/click-joints/click-joints-free.zip` heeft `version = "0.1.1"`). Op Printables staat de direct-zip 0.1.2 (`commercie/geplaatst.md`, 27 nov). In 0.1.1 en 0.1.2 houdt een knie op een figuur met losse tenen (zoals Blender's Human Base Meshes) kleine teenstukjes in het lijf; wie zo'n STL print, krijgt losse tenen en denkt dat de add-on stuk is. 0.1.3 lost dat op en brengt de meldknop en de reviewregel van 0.1.2 voor het eerst naar de gebruikers. Effect op verkoop: GOK, klein; vooral minder afhakers en slechte eerste indruk.

**Gekeurd:** code en toets Daan ja (8, #326). Automatische keurder ja op f893c68 (`platformen/blender/keuring/2026-11-28-auto-blender-gewrichten-f893c68.md`). E2e **46081457885** op f893c68 (tak `claude/blender-306`) groen in Blender 4.2.23, 5.2.3 en 5.3.0, met de stap "Extensie-zip valideren (zoals extensions.blender.org)" en de tenen-toets (GEZIEN via de API, 28 nov 02:12 NL). **Tagline nieuw (30 nov, #585):** "Articulated, poseable 3D print figures: ball joints, bend range" (63 tekens, zonder punt). Het zoekvak in Blender zoekt alleen in naam en tagline (DERDEN: `pkg_info_check_exclude_filter_ex` in https://github.com/blender/blender/blob/main/scripts/addons_core/bl_pkg/bl_extension_ops.py); op de API-lijst van 30 nov 04:11 (1407 add-ons, GEZIEN) zijn we dan 1e van 1 op "articulated" en "poseable" (nu 0 treffers), en gelijk op "ball joint" (1/1), "joint" (2/2), "3d print" (2/9) en "figure" (1/2). Code gelijk aan f893c68; zips opnieuw gebouwd uit 6084c38 (tak `claude/blender-306`), e2e 46345598353 (stap "Extensie-zip valideren" groen in 4.2.23, 5.2.3 en 5.3.0, GEZIEN). Nakeuring Daan: #604. De releasenotes hieronder zijn de gekeurde zinnen uit `CHANGELOG.md` (0.1.2, Daan #127; 0.1.3, Daan #326), samengevoegd omdat de gebruikers van 0.1.1 komen.

## Volgorde (stopt bij de eerste fout)
1. Zips ophalen (deel 1) en de sha256 narekenen.
2. extensions.blender.org: deel 2 (extensions-zip, zonder Pro-knoppen).
3. Superhive Lite: deel 3, eerste blok (ook de extensions-zip, als nieuwe versie 0.1.3).
4. dortus.com, Gumroad gratis en Printables: deel 3, de andere blokken (direct-zip, met de Pro-knoppen).
5. Controle: `bash producten/blender-gewrichten/winkel/controle-gratis-0.1.3.sh` moet eindigen op `ALLES GOED`. De regel voor extensions.blender.org blijft `WACHT` tot een moderator 0.1.3 goedkeurt (dagen); dat is geen fout.
5b. Zodra extensions.blender.org 0.1.3 toont: deel 4 (sleeplink wisselen), daarna de controle nog een keer.
6. Regel in `commercie/geplaatst.md` en een regel onderaan `berichten/bram.md` (of een reactie in #306).

## 1. De zips (allebei op main, raw-link werkt zonder inloggen)

| | Extensions-zip | Direct-zip |
|---|---|---|
| Bestand | `producten/blender-gewrichten/uitgave/click_joints-0.1.3.zip` | `producten/blender-gewrichten/uitgave/click_joints_direct-0.1.3.zip` |
| Raw | https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/producten/blender-gewrichten/uitgave/click_joints-0.1.3.zip | https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/producten/blender-gewrichten/uitgave/click_joints_direct-0.1.3.zip |
| Grootte | 49.853 bytes (GEZIEN) | 51.273 bytes (GEZIEN) |
| sha256 | `aabffabf55e22a43768ab805cbc1f88ca81334a05fd9b148d7616b2a9999e8bb` (GEZIEN) | `c312fc75bd9aff261dcf403922f183dab409328fe1e510cae970c56ac40974ac` (GEZIEN) |
| Waar naartoe | extensions.blender.org en Superhive Lite | dortus.com, Gumroad gratis, Printables |
| Pro-knoppen | geen (regels 6.1 en 6.3 van Blender) | drie op slot plus "Upgrade to Pro" |

Gebouwd met `e2e/maak_zip.sh` (gratis en direct) uit commit 6084c38 (f893c68 plus de nieuwe tagline), dezelfde bron als de e2e van 6084c38. Nagekeken (GEZIEN): `version = "0.1.3"` in beide; `toets_zips.py` 0 FOUT (gratis zip gelijk aan de gekeurde sha-lijst, noemt Pro nergens); `toets_direct_zip.py` 0 FOUT (direct-zip is de gratis zip plus `direct.py`). Niet uitpakken, niet hernoemen.

## 2. extensions.blender.org (extensions-zip)
1. https://extensions.blender.org/add-ons/click-joints/manage/ , tabblad versies, **Upload new version**, kies `click_joints-0.1.3.zip`. Inloggen doet Thijs.
2. Releasenotes plakken (Engels, 711 tekens, onder de grens van 1024):
```
Fixed
- A knee joint on a figure with separate toes (for example Blender's Human Base Meshes) no longer leaves small loose pieces of the toes in the body part. The whole foot stays with the lower leg.
- On some figures, a knee joint could leave the sole of the foot as a loose piece. The foot now stays with the leg.

Added
- "Report a problem" at the bottom of the Click Joints tab opens a bug report on GitHub with your Click Joints, Blender and system versions already filled in. Nothing is sent until you submit it yourself.
- After a Good fit and an export, one small line at the bottom of the panel links to the reviews on Blender Extensions. Click the link or the X and it does not ask again. No popups.
```
3. Versturen. Een update gaat opnieuw langs de moderatoren; 0.1.1 blijft tot dan live.
4. Vraagt het formulier om iets anders dan zip en notes (voorwaarden, nieuwe toestemmingen): stoppen en melden in #306. Het manifest vraagt dezelfde toestemming als 0.1.1 ("Export the joint parts as STL or 3MF files"); tag Sculpt is nieuw sinds 0.1.1 (uit 0.1.2, Daan #127), de tagline is nieuw in 0.1.3 (#585).

## 3. De andere plekken
- **Let op (28 nov 21:15, #417):** Lite vervalt; als `plak-superhive-free.md` eerst geplakt is, sla dit blok over (de variant Free heeft dan al de direct-zip 0.1.3).
- **Superhive, licentie Lite van Click Joints Pro** (https://superhivemarket.com/products/click-joints-pro): krijgt de **extensions-zip** `click_joints-0.1.3.zip`, niet de direct-zip. De Lite-zin belooft dezelfde code als extensions.blender.org; de direct-zip heeft drie knoppen op slot en "Upgrade to Pro", en wie $3 betaalde hoort dat niet te zien (Daan M1, #340). Nu staat Lite ook op de extensions-zip 0.1.1 (`commercie/geplaatst.md`, 24 nov). Superhive werkt met versies, zoals bij Pro: bij Lite een **nieuwe versie 0.1.3** aanmaken met deze zip en de releasenotes uit deel 2 als changelog, niet alleen het bestand wisselen. In de Lite-tekst alleen het versienummer aanpassen: "Lite is the same code as the free Click Joints 0.1.1 on extensions.blender.org" wordt "Lite is the same code as the free Click Joints 0.1.3 on extensions.blender.org" (GEZIEN, curl 28 nov 02:25 NL: zo staat de zin er nu). De Pro-zip 1.2.9 en de andere teksten niet aanraken.

De direct-zip `click_joints_direct-0.1.3.zip` gaat naar:
- **dortus.com:** in repo `dortus` het bestand `click-joints/click-joints-free.zip` vervangen door `click_joints_direct-0.1.3.zip` (zelfde naam houden: `click-joints-free.zip`).
- **Gumroad gratis** (https://duinhouwer8.gumroad.com/l/click-joints-free): Content-tab, oude zip vervangen. Kopers niet mailen ("Skip for now"; een mail is een bericht onder de naam van Thijs).
- **Printables** (https://www.printables.com/model/1931596-click-joints-free-blender-add-on-for-ball-joints-i): bij Other files `click_joints_direct-0.1.2.zip` vervangen door `click_joints_direct-0.1.3.zip`.

## 4. Sleeplink wisselen (pas als extensions.blender.org 0.1.3 toont; #380)
De README van `click-joints` en dortus.com/click-joints hebben een regel "drag this link into Blender" met de link van 0.1.1. Blender zoekt een gesleepte link op in de lijst van de **nieuwste** versie; zodra 0.1.3 live is, geeft de link van 0.1.1 bij de gebruiker "not found in the remote repository" (GEZIEN in Blender 4.2.23 en 5.3.0 met de link van 0.1.0 terwijl 0.1.1 live is; toets `e2e/toets_sleeplink.py`). Dus dezelfde dag wisselen:
- Nieuwe link: neem hem van de knop "Drag and Drop into Blender" op https://extensions.blender.org/add-ons/click-joints/ . Verwacht (zelfde sha256 als onze zip, het platform verandert de zip niet; bij 0.1.1 klopte dat, GEZIEN): `https://extensions.blender.org/download/sha256:aabffabf55e22a43768ab805cbc1f88ca81334a05fd9b148d7616b2a9999e8bb/add-on-click-joints-v0.1.3.zip?repository=%2Fapi%2Fv1%2Fextensions%2F&blender_version_min=4.2.0`
- README `click-joints`: de link in de regel onder "Free on the Blender Extensions platform" vervangen (bron `producten/blender-gewrichten/repo-click-joints/README.md`).
- dortus.com: in `click-joints/index.html` de href met `data-umami-event="gratis-sleeplink"` vervangen (in HTML `&amp;` in plaats van `&`).
- Controle regel 5 moet voor beide `GOED ... v0.1.3.zip` geven. Dit geldt bij **elke** volgende gratis versie opnieuw.

## Na het plakken (Bram)
Tak `claude/blender-306` naar main (hoofdmanager 28 nov: na de plak van 1.2.9), kop in `CHANGELOG.md` naar "## 0.1.3 (2026-11-30)", `click-joints-uitgave.yml` naar VERSIE 0.1.3 met deze zip en sha256. De tenenfix in Pro komt in 1.2.10.
