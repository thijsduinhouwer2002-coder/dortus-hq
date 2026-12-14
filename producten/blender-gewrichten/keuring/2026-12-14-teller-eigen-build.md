# Keuring teller en feedbackknop in de eigen build plus eigen zip eerst op dortus.com, 14 dec 2026, aparte keurder (Claude)
Wat ik keurde: werkmap dortus-hq (niet gecommit): `e2e/direct/direct.py`, `e2e/test_direct.py`, `e2e/toets_direct_zip.py`, `architectuur.md` (regel "Eigen build 0.1.11 met teller"); de zip `click_joints_direct.zip` (sha256 b8e4a3f8...91b8, gelijk aan `dortus-site/click-joints/click-joints-free.zip`); de extensions-zip `ext-0.1.11.zip` (sha256 6213fb5b...2047); schermbeelden w1-teller-paneel.png en w2-feedback-paneel.png; werkmap dortus-site (`click-joints/index.html`, `docs/index.html`, `gids/index.html`, `press/index.html`).
Akkoord: ja

## Deel A: doet het wat beloofd is?
(getoetst tegen de opdracht van Thijs 14 dec en B3 in `gratis-tegen-pro-2026-12-14.md`)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Teller werkt: na gewricht 1 en 2 geen regel, na het derde "3 joints placed by hand." met twee regels uitleg boven Get Pro, en Get Pro gaat dan naar `utm_content=teller` (zonder teller `utm_content=panel`). Zelf gedraaid: `test_direct.py` op Blender 5.3.0, eigen BLENDER_USER_RESOURCES, KLAAR 0 FOUT. | Feit | hoog | Log van mijn eigen run; 4.2.23 niet zelf gedraaid (bouwer meldt 0 FOUT). |
| A2 | Feedbackknop "Did you get a print?" / "Tell us (opens browser)" verschijnt pas na de eerste export (`cj_laatste_export`), onder Get Pro, met `utm_source=free-addon-feedback&utm_medium=addon`. Pagina geeft 200 (curl), bron staat in `meters/bronnen.py` en `meters/LEESMIJ.md`. | Feit | hoog | Test plus curl. |
| A3 | Niets van dit alles zit in de extensions-zip: `toets_direct_zip.py` zelf gedraaid, 0 FOUT (ook de nieuwe stap "extensions-zip zonder teller en feedbackknop"). sha256 van ext-0.1.11.zip is 6213fb5b...2047, dezelfde als in de sleeplink van extensions.blender.org (curl: 302 naar het bestand). Regels 6.1 en 6.3 blijven gerespecteerd. | Feit | hoog | sha256sum en toets. |
| A4 | Eigen zip = gratis 0.1.11 plus direct.py, zelfde `id = "click_joints"` en `version = "0.1.11"` als de extensions-zip; de zip in dortus-site is byte voor byte dezelfde. | Feit | hoog | Manifest gelezen met Python zipfile. |
| A5 | Paneeltekst is niet onwaar, maar zegt "places the joints in one click" waar de opdracht en UITLEG zeggen "places the joints it can" (Figure from rig slaat soms delen over of lijmt een heup, en werkt alleen met een rig). Gelijk aan wat de al gekeurde site zegt ("puts the joints in at the shoulders..."), dus geen nieuwe belofte. | Feit (tekst), oordeel vermoeden | midden | Een zin met "it can" of "most joints" naast de meting VRoid 9 van 9, Shino 7 van 9. |
| A6 | Site: op /click-joints/ hero eerst "Download Click Joints free (zip)", dan "Also on Blender Extensions"; Install begint met de zip (versie 0.1.11) en de juiste weg (Get Extensions, pijl rechtsboven, Install from Disk), daarna Extensions met de nieuwe sleeplink 0.1.11 en "That version updates itself in Blender". Docs-menu, docs-installatiestap, gids-menu en gids-tekst idem. Elk zip-link heeft Amami `gratis-zip` met eigen `plek` en `versie`. | Feit | hoog | git diff dortus-site. |
| A7 | De zeven gidsartikelen onder `gids/*/` (ball joint, hinge, mixamo, ai-3d, articulated, poseable, print-in-place) hebben nog Extensions als primaire "Free download" en als tweede knop. B3 zegt "op al onze eigen pagina's"; de opdracht noemt alleen "gids". Juist daar komt het zoekverkeer binnen. | Feit | hoog | grep in dortus-site. |
| A8 | Onder de hero staat nog de statuslink "Free on Blender Extensions" (r. 149). Klein, maar het is een derde Extensions-knop vlak onder de nieuwe volgorde. | Feit | hoog | index.html r. 149. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Tests niet afgezwakt: er zijn alleen stappen bij gekomen (test_direct.py +92, toets_direct_zip.py +8, beide strenger). | Feit | hoog | tests niet aanpassen |
| B2 | Bestanden onder 400 regels: direct.py 121, test_direct.py 181, toets_direct_zip.py 61. | Feit | hoog | ±400 regels |
| B3 | `architectuur.md` bijgewerkt met de teller, de feedbackknop, de toetsen en de sha van de extensions-zip. | Feit | hoog | architectuur bijgewerkt |
| B4 | `check.py`: "Controle openbare repo: OK". Geen persoonsgegevens in de diff. | Feit | hoog | regel 2 |
| B5 | Geen prijs in Blender (toets), alleen links die de gebruiker zelf opent, de feedbackknop zegt "(opens browser)". | Feit | hoog | regel 4.4 plaatsrij, eerlijk |
| B6 | Pro-tekst alleen in de eigen build, nooit op extensions.blender.org. | Feit | hoog | 3.10, 6.1, 6.2, 6.3 |
| B7 | In de werkmap van dortus-hq staan ook wijzigingen van anderen (naden.py, toetsen_dun.py, scorebord.yml, daemon.stopped). Die horen niet bij deze opdracht. | Feit | hoog | commit met paden (alleen eigen paden committen) |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | "Pro's Figure from rig reads your rig" leest voor een beginner als krom Engels: "Figure from rig" is een knopnaam zonder aanhalingstekens. En wie een Meshy- of Tripo-model zonder rig heeft, weet niet of dit voor hem geldt. | Bijvoorbeeld "Pro reads your character's rig" / "and places the joints it can in one click." (past in dezelfde breedte; zelf kijken op de standaardbreedte van de zijbalk). | klein |
| C2 | Na de export staan onderaan vier knoppen naar buiten onder elkaar (Get Pro, Tell us, Rate Click Joints, Report a problem), plus de drie slotknoppen erboven. Op w2 is het net te volgen omdat elk een eigen kopregel heeft, maar het voelt vol. | Een `separator()` tussen Get Pro en de feedbackvraag, zodat Pro en "vertel ons" niet als één blok lezen. | klein |
| C3 | "Did you get a print?" verschijnt direct na de export, terwijl printen uren duurt. Het blijft wel in het bestand staan, dus bij heropenen klopt het. | Kan zo; eventueel "Printed it? Tell us how it went". | klein |
| C4 | De menuknop "Free download" op docs en gids start meteen een download, zonder uitleg in de buurt. | Kan zo (docs heeft de installatiestap); eventueel menuknop naar `#install`. | klein |
| C5 | Safari op de Mac pakt zips standaard uit; dan heeft de gebruiker een map en geen zip voor Install from Disk. | Halve zin in Install: "Safari unpacks it: zip the folder again or use another browser" (eerst nagaan of dat echt gebeurt). | klein |
| C6 | Eigen build krijgt geen updates in Blender; de site zegt dat eerlijk ("That version updates itself in Blender"). Goed. | Niets. | |

## Deel C: is het goed genoeg?
Geen hoofdbeeld of winkelpagina-beeld, dus geen blinde test nodig. Vergeleken met de upsell in de gratis TrailPrint3D (ons eigen voorbeeld, Afkijker 21 nov): daar één knop naar de betaalde versie; hier komt de knop pas met een reden op het moment dat het handwerk zwaar wordt.
| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Echte Blender-stijl, info-icoon, nette uitlijning (w1, w2). Iets vol onderaan na export (C2). |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | De teller komt op het goede moment en noemt het getal van de gebruiker zelf; de site zet de eigen zip nu duidelijk eerst. |
| Zou Thijs er trots op zijn? | 8 | Klein werk, goed getest, regels van Extensions netjes buiten de deur gehouden. |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
1. A7: de zeven gidsartikelen onder `gids/*/` ook de eigen zip als eerste knop geven, Extensions als tweede (hoge voorrang, daar komt het zoekverkeer).
2. A5 en C1: paneeltekst iets preciezer en leesbaarder, bijvoorbeeld "Pro reads your character's rig" / "and places the joints it can in one click."
3. C2: een separator tussen Get Pro en "Did you get a print?".
4. A8: de statuslink "Free on Blender Extensions" onder de hero weg of naar de zip.
5. C5: Safari-zin bij Install, na een controle.
6. B7: alleen de eigen paden committen (`git commit -- <paden>`).

## Na de keuring verwerkt door de bouwer (14 dec)
- Kan 2: paneeltekst nu "3 joints placed by hand." / "Pro reads your character's rig" / "and places the joints it can" / "in one click." (tekst van de keurder, met "it can").
- Kan 3: scheidingslijn tussen Get Pro en "Did you get a print?".
- Kan 1: de vijf gidsartikelen met een "Free download"-knop naar Extensions wijzen nu naar de eigen zip (event `gratis-zip`, plek `gids-menu`).
- Opnieuw: toets_direct_zip 0 FOUT, test_direct 0 FOUT op 4.2.23 en 5.3.0, schermbeeld bekeken. Nieuwe sha256 van de eigen zip: fd2c2a9c5fe9d8df4e64c42efd6417875e31706bcacee78e52b674395c94f900.
