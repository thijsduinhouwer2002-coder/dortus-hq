# Keuring blender-gewrichten proef VRoid (a486540..b692762), 04-12-2026 17:05 NL, automatische keurder
Wat ik keurde: commit b69276256, bestand producten/blender-gewrichten/proeven/vroid-avatarsample-d.md
Akkoord: ja

## Deel A: doet het wat beloofd is?
Dit is alleen een proefnotitie, geen productcode. Ik toets hem aan zichzelf en aan de winkelbelofte in ontwerp.md.
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De tellingen kloppen intern: bij D en E 7 gewrichten plus 2 heupen is 9, bij Base_Female 5 plus 2 schouders plus 2 heupen is 9. "7 van 9 op 2 van 3" volgt hieruit. | Feit (uit de tekst) | Hoog | Het testlog of de run met de uitkomst per avatar. |
| 2 | De conclusie "het ligt aan waar het heupbot zit" past bij D en Base_Female (zelfde melding, bot dicht bij de huid). Bij E staat een andere reden: benen raken elkaar of dij is kort. | Vermoeden | Midden | Een proef op een avatar met de benen uit elkaar of een heup met de kogel handmatig geplaatst. |
| 3 | "Niet alleen de rok": dat steunt op één avatar zonder kleding (Base_Female). Over E zegt de tekst niet of hij een rok heeft. | Vermoeden | Midden | Een aantekening of E een rok heeft. |
| 4 | De winkelzin noemt "full-figure setup". Als de heupen op alle drie de avatars falen, is dat op echte VRoid-figuren niet volledig. | Vermoeden | Midden | Een controle of de winkeltekst de heupen belooft. Zo ja, aanpassen of de heupen verbeteren. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen test aangepast en geen code gewijzigd, alleen een notitie van ongeveer 9 regels erbij. | Feit | Hoog | Tests niet aanpassen om te slagen; bestanden onder ±400 regels |
| 2 | architectuur.md hoeft niet mee, want er is geen gedrag veranderd. | Feit | Hoog | architectuur.md bijgewerkt |
| 3 | De kop zegt "GEZIEN", maar er staat geen run-id of logverwijzing bij. Zo is niet na te gaan wat is gezien. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 4 | Geen persoonsgegevens, sleutels of wachtwoorden gevonden. De avatars staan als CC0 genoemd. | Feit | Hoog | Geen persoonsgegevens |
| 5 | De kop zegt "±17:10" terwijl de commit om 17:05 NL kwam. Kleine tijdsonduidelijkheid. | Feit | Laag | Netheid |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Er is niets om te zien of te spelen. Dit zijn vermoedens uit de tekst.
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een koper met een VRoid-avatar mist de heupen op alle drie. Dat is een veelgevraagd gewricht en in een demofilm valt het meteen op. | Een apart heupgeval (kleinere kogel, of de plek zelf kiezen en dan toelaten). Of de film eerlijk laten zeggen dat heupen handwerk zijn. | midden |
| 2 | De melding "only a tiny ball fits here (the bone sits near the skin)" legt niet uit wat de gebruiker kan doen. | Eén zin met de oplossing erbij, bijvoorbeeld "move the cursor outward" of "try a smaller size by hand". | klein |

## Deel C: is het goed genoeg?
Niet van toepassing. De wijziging is een interne notitie, geen beeld, video, winkeltekst, spel of site die een klant ziet. Daarom geen cijfers en geen blinde test nodig.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zet bij "GEZIEN" de run of het logbestand waar de uitkomst per avatar in staat.
- Maak van "het ligt aan het heupbot" een vermoeden, of toets het. Bij E staat een andere reden.
- Noteer of AvatarSample_E een rok heeft, voor de claim "niet alleen de rok".
- Controleer dat de winkelzin "full-figure setup" geen heupen belooft zolang ze op VRoid falen.
- Zet een bruikbare tip in de heupmelding.

---
Automatische keurder, model `claude-sonnet-5-5`, 18799 tokens in, 2750 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
