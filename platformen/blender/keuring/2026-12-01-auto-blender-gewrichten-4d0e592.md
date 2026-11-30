# Keuring blender-gewrichten gratis 0.1.4 (plakkaart, controlescript, KAART), 01-12-2026 00:50 NL, automatische keurder
Wat ik keurde: commit 4d0e592 (2655401..4d0e592): KAART.md, winkel/plak-gratis-0.1.4.md, winkel/controle-gratis-0.1.4.sh. De twee zips heb ik niet gezien.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging is een releasepakket (zips, plakkaart, controle) voor gratis 0.1.4 met #593, #639 en #660. Plakkaart, KAART en commitbericht zeggen hetzelfde over tak, e2e (46535926626) en versies. | Feit (uit de tekst) | hoog | Niets nodig. |
| 2 | Of de zips echt `version = "0.1.4"` hebben en of de sha256 (`5b62ea57...`, `5ba27e93...`) klopt, kan ik niet nagaan. De zips zijn niet meegestuurd. | Vermoeden | midden | `sha256sum` van beide zips en `unzip -p ... blender_manifest.toml`. `e2e/toets_zips.py` en `toets_direct_zip.py` dekken dit volgens de kaart. |
| 3 | De Pro-regel in de gratis extensions-zip is bewust weggelaten (#689, regels 6.1 en 6.3). De Pro-knoppen zitten alleen in de direct-zip, die niet naar extensions.blender.org gaat. Dat past bij het ontwerp. | Feit (uit de tekst) | hoog | Controle van de zip-inhoud op Pro-woorden (toets_zips). |
| 4 | De plakkaart zegt "Nog niet plakken" tot Daan heeft gekeurd (#713) en noemt de eerdere keuringen (#646, #673, #709). Wat daarin staat kan ik niet zien. | Vermoeden | midden | Die keuringsbestanden lezen. |
| 5 | De releasenotes (±600 tekens) staan onder de grens van 1024 en zijn vanuit de gebruiker geschreven. De 0.1.4-kop ontbreekt nog in het getoonde begin van CHANGELOG.md (daar staat 0.1.2 bovenaan). De plakkaart zegt dat dit na het plakken gebeurt. | Feit | midden | CHANGELOG.md op tak `claude/blender-014` bekijken. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen bestand boven ±400 regels (script 77, plakkaart 66). Geen sleutels of wachtwoorden. De openbare winkel-URL's en accountnamen zijn geen geheimen. | Feit | hoog | Bestandsgrootte, geen geheimen |
| 2 | Cijfers hebben een label. Voorbeelden: "±500 downloads" (GEZIEN), "±41 plekken hoger" (GOK), sha256 (GEZIEN). | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 3 | De claim over 6.1 en 6.3 is bij de bron gedaan (curl, "Last updated: 10 August 2026"), met bron en datum. | Feit (zoals beschreven) | midden | Citaat bij #689 naast de ToS leggen. |
| 4 | `architectuur.md` zit niet in deze wijziging. De plakkaart zegt dat het op de tak is bijgewerkt. | Vermoeden | midden | `git diff main..claude/blender-014 -- architectuur.md` |
| 5 | De raw-links in deel 1 wijzen naar `main`. Het commitbericht noemt de tak `claude/blender-014`. De links werken pas als dit commit op main staat. | Vermoeden | laag | Raw-link met curl openen. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De vraag om een beoordeling komt nu al na de eerste Good fit, zonder export. Dat is voor de gebruiker onopvallender dan een popup, en met het kruisje is het eenmalig. De opzet is rustig. Of het in beeld stoort, kan ik uit tekst niet zien. | Schermafbeelding van het paneel onderaan laten zien aan Daan. | klein |
| 2 | Het controlescript noemt per regel GOED, FOUT of WACHT en eindigt op ALLES GOED. Dat leest prettig voor wie moet plakken. | Niets nodig. | klein |

### Is het goed genoeg?
Deze wijziging bevat geen beeld, video of winkeltekst die een klant als eerste ziet, dus er is geen blinde test. Ik geef geen cijfers, want ik zie geen beeld of spel. Het oordeel over speelplezier en beeld blijft bij Daan (#713).

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- De zips zelf ontbreken in mijn zicht. Controleer de sha256 en het versienummer bij het plakken. Het script doet dat voor de direct-zip op dortus.com, maar niet voor de extensions-zip.
- `controle-gratis-0.1.4.sh`: het commentaar bij punt 1 zegt "direct-zip 0.1.3" en bij punt 4 "0.1.3 zichtbaar", terwijl de code 0.1.4 controleert. Pas het commentaar aan.
- Punt 4b van het script geeft FOUT als de tagline na goedkeuring geen "articulated" bevat. De plakkaart noemt een tagline-wijziging (#585) niet bij 0.1.4. Vermoeden: staat die niet in het manifest van 0.1.4, dan komt er een onterechte FOUT. Controleer de tagline in het manifest.
- Punt 5 van het script vergelijkt de sleeplink met de API. Voeg eventueel een controle toe dat de gedownloade extensions-zip de sha `5b62ea57...` heeft.
- Vermoeden: de ToS van extensions.blender.org kan regels hebben over het vragen om reviews. De plakkaart onderzocht alleen 6.1 en 6.3. Leg 'ask for a review' voor het indienen nog naast de ToS.
- Daan keurt nog op beeld en speelplezier (#713) voor er geplakt wordt, zoals de plakkaart zelf al zegt.

---
Automatische keurder, model `claude-sonnet-5-5`, 26799 tokens in, 5349 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
