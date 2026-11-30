# Keuring kopersreis Pro na plak 30 nov (#698), 01-12-2026, automatische keurder
Wat ik keurde: commit c3a1a6068 (ba9e7fc..c3a1a60): `kopersreis-na-plak-30nov.md`, `kassa.js`, `reis.js`; de tien schermfoto's heb ik niet gezien
Akkoord: ja

## Deel A: doet het wat beloofd is?
(Opdracht: Iris #698, kopersreis van Short naar kassa langs Gumroad en Superhive, op telefoon en laptop. De issuetekst zelf zag ik niet.)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Het verslag dekt telefoon en laptop, Gumroad en Superhive, tot de knop of winkelwagen, zonder iets te kopen. Het noemt vier drempels met een issue erbij. | Feit (uit de tekst) | hoog | n.v.t. |
| 2 | De rekensommen kloppen: $19 min 25% is $14,25 (korting $4,75), $12 min 35% is $7,80, $3 min 35% is $1,95. | Feit | hoog | n.v.t. |
| 3 | Stap 6 en stap 5 op laptop verwijzen naar `tel-sh-kassa.jpg`, maar die staat niet in de commit. `kassa.js` maakt wel `tel-sh-kassa.jpg` en `lap-sh-kassa.jpg`, maar die zijn niet meegecommit. | Feit (bestandslijst) | hoog | Die twee foto's toevoegen. |
| 4 | `tel-kaal-kassa.jpg` (de kassa van de kale link) komt niet uit `kassa.js`, want dat script gebruikt de CYBER25-link. Een laptopfoto van de kale kassa ontbreekt. | Feit | midden | Het script of de handmatige stap erbij zetten. |
| 5 | Drempel 1 (Shorts linken kaal, $19, geen code) staat als feit. De Short zelf is niet geopend; de tekst komt uit de wachtrij en dat de live tekst gelijk is, is GOK. | Vermoeden | midden | Beschrijving van de live Short, via de hoofdchat of YouTube Studio. |
| 6 | De wachtrijbestanden heten `2026-12-15-...` en `2026-12-14-...`, terwijl de Shorts "vandaag" en "woensdag" plaatsen. Dat past niet bij elkaar. | Vermoeden | laag | Controleren of de bestanden hernoemd zijn en of de Shorts echt vandaag 12:00 live gaan. |
| 7 | Het verslag zegt dat de gratis versie 0.1.3 is. De meegeleverde CHANGELOG heeft als nieuwste 0.1.2. | Vermoeden | midden | Versie op extensions.blender.org of in het manifest. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er zijn geen tests aangepast en geen productcode gewijzigd. Alle bestanden zijn ruim onder 400 regels, en `architectuur.md` hoeft niet bij. | Feit | hoog | tests, 400 regels, architectuur |
| 2 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in. De Gumroad-link met optie-id en winkelnaam is de openbare koperslink. | Feit | hoog | geen persoonsgegevens |
| 3 | Het verslag gebruikt GEZIEN en GOK netjes en is eerlijk over de Short die niet openging. De bewering over ND en Blendkit (ieder kanaal een eigen utm naar één pagina) heeft geen DERDEN-label en geen link. | Feit | hoog | cijfers met GEZIEN/DERDEN/GOK |
| 4 | Het werk gebruikt curl en Playwright, geen WebFetch. | Feit | hoog | keuren: geen WebFetch |
| 5 | De tijden kloppen niet met elkaar: het verslag loopt tot 01:15 en noemt een curl van 00:50, terwijl de keuring van 00:48 is. | Vermoeden | laag | tijdsaanduiding |

## Deel C: zou een gebruiker het leuk en fijn vinden?
(Er is voor mij geen eigen beeld of spel te zien. Dit gaat over wat het verslag voor de koper blootlegt.)
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Een koper uit een Short ziet $19 en moet zelf een code overtypen. Dat is een tik extra op de laatste saledag. | De Shorts linken naar dortus.com/yt, of naar de Gumroad-link met CYBER25 en utm. | klein |
| 2 | De film staat op beide winkels pas na 1,3 tot 2,3 schermen. | De heldenfilm als eerste dia in de Superhive-galerij. | klein |
| 3 | Gumroad zegt twee dingen over de gratis versie: "zet hem eerst uit" en "Pro zet hem zelf uit". | Een van de twee zinnen weghalen. | klein |
| 4 | Superhive toont nog Lite 0.1.1 voor $1,95 en "Update log 1.2.8". | Tekst naar 1.2.12 en Lite goed zetten (#680). | klein |

## Deel C: is het goed genoeg?
Niet van toepassing. De wijziging bevat geen beeld, spel of winkeltekst die een klant te zien krijgt, dus geen cijfers en geen blinde test. De winkelpagina's zelf keurt dit werk niet goed: #680 blijft terecht open.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Voeg `tel-sh-kassa.jpg` en `lap-sh-kassa.jpg` toe, zodat "GEZIEN" in stap 5 en 6 te controleren is.
2. Leg vast hoe `tel-kaal-kassa.jpg` is gemaakt, en maak ook een laptopfoto van de kale kassa.
3. Maak drempel 1 sterker met een live check van de Short-beschrijving, of schrijf hem als vermoeden. Dit is tijdkritisch: de sale loopt tot vannacht 23:59.
4. Controleer de datum in de wachtrijbestandsnamen (14 en 15 dec tegenover vandaag en woensdag).
5. Controleer dat de gratis versie echt 0.1.3 is, want de CHANGELOG toont 0.1.2 als nieuwste.
6. Zet een DERDEN-label of link bij de bewering over ND en Blendkit.
7. Laat `reis.js` de foto's in de map schrijven, niet in de werkmap.

---
Automatische keurder, model `claude-sonnet-5-5`, 24011 tokens in, 6090 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
