# Keuring plakkaarten BlenderNation, BOOTH, CGTrader en FlippedNormals, 02-12-2026, automatische keurder
Wat ik keurde: commit b12bd99eb (vier plakkaarten onder producten/blender-gewrichten/winkel/, status "wacht op Daan")
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De productzinnen in de plakteksten (Pro: rig-knop, eindstop, Fit test strip, botnamen; gratis: kogel en kom, bereik, ring) komen woordelijk uit teksten die Daan al goedkeurde (#765, #769, #772). De gratis BlenderNation-variant noemt Pro nergens, zoals Daan bij #589 eiste. | Feit (uit de bronnentabellen en de tekst) | hoog | Een diff tegen plak-itchio.md en plak-blendkit*.md. |
| 2 | De kaarten claimen versie 0.1.3 en 0.1.4 (gratis) en 1.2.12 (Pro). De meegestuurde CHANGELOG-kop toont als nieuwste uitgave 0.1.2 plus "Next", zonder 0.1.3 en 0.1.4. Ook zegt de kaart dat "Report a problem" pas in 0.1.3 kwam, terwijl de CHANGELOG het onder 0.1.2 zet. | Vermoeden (het CHANGELOG-fragment kan ouder zijn dan de kaart) | midden | `curl` op extensions.blender.org/add-ons/click-joints/ met versie 0.1.4. De kaart eist die controle zelf al vóór het versturen. |
| 3 | Voor Pro 1.2.12 zie ik in de meegestuurde ontwerp.md geen akkoord van Daan. Het nieuwste akkoord daar is voor 1.2.8. | Vermoeden (het bestand is afgekapt) | laag | Een akkoordregel voor 1.2.9 tot 1.2.12 in ontwerp.md of in de keuringen. |
| 4 | De FlippedNormals-kaart zegt eerlijk dat "niet vastgesteld" is hoe je in Discover komt, en maakt van de eigen winkel een korte mail. Die mail gaat pas na een ja van Thijs. | Feit | hoog | Niet nodig. |
| 5 | Het Superhive-adres `superhivemarket.com/products/click-joints-pro` in de FlippedNormals-mail staat nergens als gezien. Alleen de prijs op Superhive is gezien. | Vermoeden | midden | `curl` op die link. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Alle cijfers dragen GEZIEN, DERDEN of GOK. De rekensommen kloppen: 55% van $19 is $10,45, ¥3.000 min ¥168 min ¥45 is ¥2.787, en $19 is ongeveer ¥3.066. | Feit (nagerekend) | hoog | Cijfers met GEZIEN, DERDEN of GOK |
| 2 | Nieuwe zinnen en nieuwe voorwaarden zijn apart gemarkeerd voor Daan of Thijs: de Japanse "wij antwoorden in het Engels", de hulpzin via CGTrader, de GPL-vraag bij CGTrader, de mail aan FlippedNormals en de ¥25-vraag aan Bart. Geen enkele staat als al goedgekeurd. | Feit | hoog | Regel 4 (voorleggen) |
| 3 | De tekstblokken hebben nergens "print tested", "printed" of "AI". Het enige "テスト済み" gaat over Blender-versies, en elke kaart heeft hier een controlepunt voor. | Feit | hoog | Regel 5 |
| 4 | Het e-mailadres van Thijs en zijn accountnamen staan in plak-blendernation.md, plak-booth.md en plak-flippednormals.md. Het zijn zakelijke contactgegevens voor de winkelpagina's. | Feit | hoog | Geen persoonsgegevens (alleen gemeld, niet overgeschreven) |
| 5 | Alle vier de bestanden zijn korter dan 400 regels (het langste is ±208). Er zijn geen tests aangepast en architectuur.md hoeft niet mee. | Feit | hoog | Bestandsgrootte, tests |
| 6 | De kaart corrigeert onderzoek/overal/0-advies.md en onderzoek/overal-platformen.md (de open markt van FlippedNormals is gesloten). Die twee bestanden zijn in dit commit niet aangepast, dus de verouderde claim staat daar nog. | Feit | midden | Eén waarheid in de repo |

## Deel C: zou een gebruiker het leuk en fijn vinden? (alles wat je kunt zien of spelen)
Ik zie alleen tekst, geen beelden.
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | De Japanse BOOTH-teksten zijn niet door een moedertaalspreker gelezen. Dat is het grootste kwaliteitsrisico, want slecht Japans of een afwijzing ("要修正") schaadt het eerste beeld dat Japanse kopers krijgen. | Laat een tweede model terugvertalen en vergelijken met de Engelse bron. De kaart noemt dit zelf al. | klein |
| 2 | De CGTrader-beschrijving is ±400 woorden. CGTrader zegt zelf dat 50 tot 100 woorden gemiddeld 3 keer zoveel verkoopt. De titel heeft 8 woorden tegen 4 tot 6 aangeraden. | Zet bovenaan een korte alinea van ±60 woorden en laat de rest eronder staan. | klein |
| 3 | De gratis BOOTH-tekst vraagt om eerst de Fit test strip te printen. Voor een lezer is niet duidelijk of die strip bij de gratis versie hoort of bij Pro. | Zeg in één bijzin dat de strip een apart bestand op dortus.com is (als dat zo is). | klein |
| 4 | De BOOTH-tekst bevat als terugval een Gumroad-link naar Pro. Of BOOTH links naar andere winkels toestaat, is niet nagekeken. | Controleer de BOOTH-richtlijnen, of laat de link weg zolang de eigen BOOTH-Pro-pagina nog niet bestaat. | klein |
| 5 | Het BlenderNation-beeld is een eigen opvulling (1456x672 met bijgevuld achtergrondkleur). De kaart ziet zelf al een zichtbare overgang rechts. BlenderNation wil liever beelden zonder tekst, en dit beeld heeft tekst. | Laat Daan dit beeld eerst beoordelen. Het is nog niet blind getest als nieuwe bijsnede. | midden |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeken (link naar het beste voorbeeld van een concurrent) |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen cijfer | Ik zie geen beelden. De kaarten verwijzen naar eerder GESLAAGDE blinde tests, maar die uitslagen heb ik niet gezien (vermoeden). |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen cijfer | Alleen tekst te beoordelen. De teksten zijn helder en eerlijk over beperkingen, zoals 200 mm en de Engelse interface. |
| Zou Thijs er trots op zijn? | geen cijfer | Niet te beoordelen zonder beeld. De kaarten staan terecht op "wacht op Daan". |

Het is geen werk dat nu uitgebracht wordt: het zijn plakkaarten die nog door Daan gekeurd worden. Daarom geen cijfers en geen blokkade. Beelden en speelplezier blijven aan Daan en Iris.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Controleer vóór het versturen met `curl` of 0.1.4 live staat (de kaart eist dit zelf) en pas de CHANGELOG-claims aan als 0.1.3 en 0.1.4 anders blijken.
- Controleer of er een akkoord van Daan is voor Pro 1.2.9 tot 1.2.12 (deel A 3).
- Controleer het Superhive-adres met `curl` (deel A 5).
- Laat het BlenderNation-beeld door Daan beoordelen (deel C 5). Met tekst erin en een zichtbare overgang is het geen schoon beeld. Zonder GESLAAGD-uitslag wordt het niet gebruikt.
- Maak de BOOTH-beelden eerst blind-test klaar tegen BOOTH-buren, zoals de kaart vraagt, of laat Daan zeggen dat de Blendkit-uitslag volstaat.
- Laat de Japanse tekst terugvertalen (deel C 1).
- Zet een korte inleiding bovenaan de CGTrader-beschrijving.
- Pas onderzoek/overal/0-advies.md en onderzoek/overal-platformen.md aan met de FlippedNormals-correctie.
- Thijs beslist de GPL-tekst bij CGTrader, de ¥25-vraag en de FlippedNormals-mail.

---
Automatische keurder, model `claude-sonnet-5-5`, 48088 tokens in, 8828 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
