# Keuring Click Joints gratis 0.1.15, 29-12-2026, automatische keurder
Wat ik keurde: commit 372553a95 (f792c29..9204bba): `CHANGELOG.md` en `uitgave/click_joints-0.1.15.zip` (de zip kreeg ik niet te zien)
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging bevat alleen de changelog en de zip. Er is geen broncode, test of manifest te zien, dus ik kan niet nagaan of de beloofde fix (tweede gewricht in Exploded view of Bend) en het nieuwe paneel "First steps: two knees" in de zip zitten. | Feit | Hoog | Een groene e2e-run op de bron van deze zip, met een toets die twee gewrichten achter elkaar plaatst bij Exploded view aan en bij Bend. |
| 2 | De changelog belooft "nine steps ... three STL files" met het voorbeeldfiguur. Of die negen stappen kloppen met het echte paneel is uit de tekst niet te halen. | Vermoeden | Laag | Een schermafbeelding van het geopende paneel en een e2e-run die de stappen afloopt tot drie STL-bestanden. |
| 3 | De regel "The shape of the joints, the fit and the export are the same as in 0.1.14" staat er als zekerheid. Er is geen bewijs, terwijl de fix juist het gedrag van een tweede gewricht verandert. | Vermoeden | Midden | Een vergelijking van de meetwaarden (speling, wand, passing) tussen 0.1.14 en 0.1.15 op dezelfde figuren. |
| 4 | De changelog noemt de betaalde versie niet. Dat past bij de regel dat de gratis versie niet naar Pro verwijst. | Feit | Hoog | Een controle van de zip zelf op Pro-verwijzingen (zie moet 1). |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Bij de zip staan geen sha256 en geen run-id, en niet welke Blender-versies hij haalde (4.2, 5.2, 5.3). Voor eerdere uitgaven stond dat er wel. | Feit | Hoog | Bewijs bij een uitgave: e2e-run en sha256 van de zip. |
| 2 | De zip is een binair bestand en niet meegestuurd. Ik kan dus niet nagaan of de betaalde modules ontbreken, of er geen Pro-link in zit (extensions-voorwaarden 6.1 en 6.3), of de manifestversie 0.1.15 is. | Feit | Hoog | Gratis build zonder betaalde code of Pro-verwijzing, `toets_zips`. |
| 3 | De changelog heeft 4 regels en naar schatting ruim onder 1024 tekens voor de sectie. Dat past in de limiet voor de release notes. | Vermoeden | Midden | Changelog: max 5 regels en 1024 tekens per versie. Een telling door de workflow `click-joints-uitgave.yml` zou het bevestigen. |
| 4 | Het nieuwe paneel "First steps" staat niet in `architectuur.md`. Dat bestand zat niet in deze wijziging en het zichtbare deel noemt het ook niet. | Vermoeden | Laag | `architectuur.md` bijgewerkt. |
| 5 | In de zichtbare tekst staan geen persoonsgegevens, sleutels of wachtwoorden. De zip kon ik niet inzien. | Feit | Midden | Geen persoonsgegevens. |
| 6 | Er is geen akkoord van Daan of Iris voor 0.1.15 zichtbaar. Dat is wel nodig voor een nieuw stuk paneel dat de gebruiker ziet. | Vermoeden | Midden | Uiterlijk keurt Daan, `Akkoord: ja` in `ontwerp.md`. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Een stappenlijst met het voorbeeldfiguur helpt nieuwe gebruikers om snel een eerste resultaat te krijgen. Dat is een goede aanpak. Of het in het paneel ook leest als iets fijns, kon ik niet zien. | Het paneel bekijken in Blender: let op leesbaarheid en lengte van negen stappen. | Klein |
| 2 | De tips noemen de startkubus die het figuur verbergt. Dat is een valkuil die nieuwe gebruikers echt raken. Beter is om het probleem te voorkomen dan er een tip bij te zetten. | De add-on verbergt of verwijdert de startkubus zelf bij "Load sample character". | Klein |
| 3 | Wie het eerste gewricht plaatst, krijgt nog steeds het Exploded-view-gedrag aan als standaard. De fix lost de weigering op, maar de gebruiker moet de cursor nog zelf zetten. | Na het plaatsen de cursor automatisch op het volgende gewricht laten staan, of een duidelijke regel in het paneel. | Midden |
| 4 | Het fixpunt in de changelog is lang: drie zinnen. Een gebruiker leest dat op de winkelpagina vluchtig. | Inkorten tot één zin en de handelingen naar de tips verplaatsen. | Klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken (link naar het beste voorbeeld van een concurrent) |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | Geen cijfer | Ik kreeg geen beeld, geen schermafbeelding en geen werkende zip te zien, dus ik kan het niet naast Cleave of Cut Flex leggen. Er is geen blinde-testuitslag, want het gaat niet om een hoofdbeeld. |
| Zou ik het zelf kopen of bekijken op basis van dit? | Geen cijfer | Alleen een changelogtekst is niet genoeg. |
| Zou Thijs er trots op zijn? | Geen cijfer | Niet te beoordelen uit tekst. Een schermafbeelding van het paneel met "First steps" zou helpen. |

Zonder cijfers van 8 of hoger kan ik hier geen akkoord geven.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
- Lever bewijs voor de zip: run-id van een groene e2e (4.2, 5.2, 5.3), sha256 van `click_joints-0.1.15.zip`, en de bron waaruit hij is gebouwd. Nu is de zip niet te controleren, en dit gaat naar extensions.blender.org.
- Toon uit de test of uit het log dat de gratis zip geen betaalde modules en geen Pro-link bevat, en dat het manifest 0.1.15 zegt (`toets_zips`).
- Laat Daan of Iris het nieuwe paneel "First steps: two knees" bekijken (schermafbeelding van gesloten en geopend) voordat het live gaat.

**Kan**
- Verkort de Fixed-regel in de changelog tot één zin.
- Werk `architectuur.md` bij met het paneel "First steps" en de tips, als dat nog niet is gedaan.
- Overweeg de startkubus automatisch weg te halen in plaats van er een tip over te geven.
- Onderbouw of verwijder "the fit ... are the same as in 0.1.14" met een vergelijking van meetwaarden.

---
Automatische keurder, model `claude-sonnet-5-5`, 19373 tokens in, 5895 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
