# Keuring blender-gewrichten (f60b186..ddb9c69), 24-12-2026, automatische keurder
Wat ik keurde: commit ddb9c691d (alleen de diff als tekst, niets gedraaid of gezien)
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De commit belooft "alleen het gratis deel", maar wijzigt zeven bestanden in `betaald/` en draait daar fixes van 23 en 24 dec terug. Voorbeelden: `bot_lengte`, `driekwart` en `voor_uit_voetbot` uit rig.py, de kraagfix in `een_lid_diep.py`, de `echt=True`-fix in `heup_lijm.py` en `deel_met`, de schaalfix in `beeldje.py`, de vaste volgorde in `dun.py` en `los_stuk` in `figuur.py`. | Feit (diff) | hoog | Een diff van alleen gratis bestanden, of een bewuste reden per teruggedraaide fix. |
| 2 | Waarschijnlijke oorzaak: de commit is gemaakt op een oudere stand van `betaald/`. Dat is een vermoeden. | Vermoeden | midden | `git log` op `betaald/` voor deze commit, en of de oudere stand overeenkomt met de teruggedraaide regels. |
| 3 | Pro zet `los_stuk.LATER` niet meer aan en `kogel_fout` noemt `eigen.tail` weer direct. Op rigs met schaal 100 (Quaternius) en bij het vervolg van Figure from rig kan Pro dus weer fout gaan. Het "Good fit" bij een los stuk, dat de commit juist wil oplossen, blijft zo in Pro open. | Vermoeden | midden | `toetsen_pro_verschoven`, `toetsen_rig_*` en de goblin- en vos-proef in e2e voor Pro. |
| 4 | Gratis kant lijkt goed: `kwijt` houdt het kader per stuk ook boven 200 stukken, de pen krijgt een eigen test, en de maat in het paneel wordt onthouden. | Vermoeden (code gelezen) | midden | Groene toetsen_fouten in 4.2, 5.2 en 5.3, met de 220 knoopjes en "pen naast een ander been". |
| 5 | De Exploded-view-fix (`NAAR_ECHT`, `invoke`, `in_beeld`) loopt alleen via de knop. Scripts roepen `execute` aan met `in_beeld` uit, dus de toetsen in deze diff raken dit pad niet. De commit noemt "toetsen voor paneel", maar `toetsen_paneel.py` staat niet in de wijziging. | Feit (diff), gevolg vermoeden | midden | Een toets die `INVOKE_DEFAULT` gebruikt op een verschoven deel B. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `e2e/toetsen_beeldje_schaal.py` is verwijderd, terwijl de bijbehorende fix in `beeldje.py` is teruggedraaid. De toets die dit zou vangen is dus weg. | Feit | hoog | Tests niet aanpassen of weghalen om te slagen. |
| 2 | architectuur.md beschrijft dat figuurknoppen van Pro zelf nakijken via `LATER`. Dat klopt niet meer met `figuur.py`. De regel dat een nieuwe weigering in de lijst `verder` van rig.py hoort, is voor `weiger` niet gecontroleerd (rig.py en redenen.py staan niet in de gratis wijziging voor dit punt). | Feit voor de eerste zin, vermoeden voor de tweede | midden | architectuur.md bijgewerkt. |
| 3 | `NAAR_ECHT`, `naar_echt`, `recht` en `invoke` zijn nieuw in `gewricht.py` maar staan niet in architectuur.md. De 3MF-renderstand per Blender-versie ook niet. | Feit | hoog | architectuur.md bijgewerkt. |
| 4 | Nieuwe opmerkingen met GEZIEN (vis 4.2.0 "1 tot 4 s naar 12 tot 20 s", "vis 81 procent, GEZIEN 24 dec") staan zonder run of log. Dit botst met de eerder gemeten factor 26 tot 27 in ontwerp.md. | Vermoeden | laag | Cijfers met GEZIEN/DERDEN/GOK: een run-id erbij. |
| 5 | Geen persoonsgegevens, sleutels of wachtwoorden gezien in de diff. | Feit | hoog | Geen persoonsgegevens. |
| 6 | Bestandsgrootte (±400 regels) is uit de diff niet te bepalen. `gewricht.py`, `rig.py` en architectuur.md zijn waarschijnlijk te groot, maar dat was al zo. | Vermoeden | laag | Bestanden onder ±400 regels (`wc -l`). |

## Deel C: zou een gebruiker het leuk en fijn vinden? (alles wat je kunt zien of spelen)
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Het tweede gewricht met Exploded view (de standaard) lijkt nu op de plek te komen waar je klikt. Dat is een duidelijke verbetering, maar alleen uit de tekst afgeleid (vermoeden). | Een schermafbeelding van het resultaat in de checks. | klein |
| 2 | De exportfout noemt nu wat je moet doen ("pick another Folder, then export again"). De open-rand-melding zegt minder precies wat er mis is ("open or broken edges"). | Bij de open-rand-melding het aantal en de reden laten staan. | klein |
| 3 | Bij een weigering krijgt de gebruiker een reden, geen stil "Good fit". Dat voelt eerlijk, als de zinnen in Pro ook kloppen. | Controleer `redenen.py` voor alle nieuwe weigeringen. | klein |

## Deel C: is het goed genoeg?
Alleen tekst gezien, geen beeld en geen blinde test. Er is geen uitslag GESLAAGD en niets te vergelijken met een concurrent. Daarom geef ik geen cijfers. Zonder cijfers kan het akkoord niet ja zijn.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te beoordelen | geen beeld of spel gezien |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te beoordelen | idem |
| Zou Thijs er trots op zijn? | niet te beoordelen | idem. Zonder beeld of speelproef van Iris of Daan blijft dit open. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Zet de zeven bestanden in `betaald/` terug op de stand van voor deze commit (of onderbouw per teruggedraaide fix waarom die weg moet). De commit zegt "alleen het gratis deel" en moet dat ook zijn (A1, A2, A3).
2. Zet `e2e/toetsen_beeldje_schaal.py` terug en laat hem groen draaien, samen met de fix in `beeldje.py` (B1).

**Kan**
- Een toets met `INVOKE_DEFAULT` voor `in_beeld` en een verschoven deel B, plus de beloofde paneeltoets (A5).
- architectuur.md bijwerken voor `NAAR_ECHT`, de 3MF-renderstand en `LATER` (B2, B3). Controleer de lijst `verder` in rig.py voor `weiger`.
- Bij nieuwe GEZIEN-cijfers het run-id noemen (B4).
- Open-rand-melding weer informatiever maken (C2).
- Daan of Iris een blik laten werpen op het beeld voor Exploded view.

---
Automatische keurder, model `claude-sonnet-5-5`, 53271 tokens in, 7530 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
