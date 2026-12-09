# Keuring plakkaart Studio $49 en "droom eerst", 09-12-2026 22:45 NL, automatische keurder
Wat ik keurde: commit 46a25d0e5 (alleen `keuring/2026-12-09-studio-droom.md` is als tekst meegestuurd; `winkel/plak-studio-droom.md` was te groot en heb ik niet gezien)
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De commit belooft een plakkaart met Studio $49 en "droom eerst"-teksten. Die kaart zelf kon ik niet lezen, dus ik kan niet zelf bevestigen dat de teksten kloppen. | vermoeden | hoog | De volledige tekst van `plak-studio-droom.md` |
| 2 | De keuring zegt dat de vijf moet-punten (licentieregels, Personal-varianten, BOOTH-zin, controle-grep) zijn opgelost, met regelnummers. Zonder het bestand kan ik die niet nalopen. | vermoeden | midden | De regels 43, 46, 79, 165, 271, 332 en de Japanse regels 269 en 272 |
| 3 | De keuring onderbouwt de feiten met live pagina's (Gumroad, Superhive, itch, BOOTH) en hulpartikelen. Dat is plausibel, maar ik kan de aanhalingen niet herhalen. | vermoeden | midden | Dezelfde `curl`-controles opnieuw |
| 4 | Prijs en tekst zijn volgens de commit nog niet bij Thijs goedgekeurd ("prijs en tekst bij Thijs"). Een akkoord van de keurder mag dus niet gelezen worden als vrijgave. | feit | hoog | Een ja van Thijs op $49 en de tekst |
| 5 | Het ontwerp noemt nog $12 voor de betaalde versie. De nieuwe prijzen ($19 Pro, $49 Studio) staan daar in het getoonde deel niet in. | vermoeden | midden | Het afgekapte deel van `ontwerp.md` |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De keuring begint met "Akkoord: nee" en eindigt met "Akkoord: ja" in de nakeuring. De kop zegt dus iets anders dan de eindstand. | feit | hoog | Formulier: de eerste regels geven het oordeel |
| 2 | "Wat ik keurde" zegt "werkboom, nog niet gecommit". Er staat geen commit of hash, dus niet te herleiden welke versie het akkoord kreeg. | feit | hoog | Formulier: commit, bestand of link |
| 3 | De cijfers in deel C zijn 8, 7 en 7. Bij de nakeuring zijn ze niet opnieuw gegeven, en toch staat er "Akkoord: ja". | feit | hoog | Elk cijfer onder 8 = Akkoord: nee |
| 4 | In de keuring staat een zakelijk e-mailadres. Verder geen sleutels of wachtwoorden. | feit | midden | Persoonsgegevens (bestand: de keuring) |
| 5 | De keuring zegt geen print-beweringen en geen AI in titels te hebben gevonden en dat `check.py` OK gaf. Ik kan dat niet nalopen. | vermoeden | midden | Controle openbare repo, cijfers met GEZIEN/DERDEN/GOK |
| 6 | De plakkaart is ±330 regels (de keuring noemt regel 332). Dat is ruim onder 400, maar nauwelijks nog. | vermoeden | laag | Bestanden onder ±400 regels |

## Deel C: zou een gebruiker het leuk en fijn vinden?
(Alleen via de beschrijving in de keuring; ik zag de tekst zelf niet.)
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | De keuring zegt dat "Free, Pro or Studio?" als lange tekst staat en dat de Free-alinea even groot is als die van Pro. Dat trekt op een Pro-pagina naar gratis. | Drie korte lijstjes, Free in één regel | klein |
| 2 | Stap 2 zegt niet hoe je een avatar op 30 cm krijgt. Convert to mm geeft 160 mm, geen 300 mm. | Eén zin: rig selecteren, S, factor typen | klein |
| 3 | Figure from rig staat volgens de keuring drie keer uitgelegd. | Eén blok weg | klein |
| 4 | De Studio-koper ziet niet meteen wat hij mag. | Eén regel met voorbeeld (Etsy, opdrachten) direct onder de Studio-zin | klein |

## Deel C: is het goed genoeg?
Geen beeld als hoofdbeeld, dus geen blinde test nodig. Ik zag de tekst niet zelf; de cijfers hieronder zijn die van de keuring, bijgesteld waar ik ze niet kan toetsen.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken (link naar het beste voorbeeld van een concurrent) |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 (van de keuring, niet zelf getoetst) | De keuring vergeleek met https://superhivemarket.com/products/auto-rig-pro. Ik kan dat niet naast de tekst leggen. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 (van de keuring, niet herzien) | De keuring twijfelde over Studio door de licentietekst. Of die nu klopt, heb ik niet gezien. |
| Zou Thijs er trots op zijn? | 7 (van de keuring, niet herzien) | Dezelfde reden. Na de herstelde licentiepunten kan het hoger zijn, maar dat is niet vastgelegd. |

Twee cijfers onder 8 zonder nieuwe score: Akkoord is nee.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. De keuring staat op "Akkoord: ja" na de nakeuring, terwijl de cijfers 7 en 7 onder 8 liggen en niet opnieuw zijn gegeven. Geef na de herstelde licentiepunten nieuwe cijfers (alle drie 8 of hoger) of laat het akkoord op nee.
2. De kop van de keuring zegt "Akkoord: nee" en de nakeuring "ja". Zet de eindstand bovenaan, zodat niet twee uitslagen in één bestand staan.
3. "Wat ik keurde" noemt geen commit of hash ("werkboom, nog niet gecommit"). Zet 46a25d0e5 of de hash van `plak-studio-droom.md` erbij, zodat duidelijk is welke tekst akkoord kreeg.

**Kan**
- Nakeuring: de oude kan-punten (stap 2 hoe je 30 cm maakt, Superhive "After you buy" tegenstrijdig, "12 months of updates" alleen op Superhive, voorzichtiger zin over heupen en knieën, platform en VRM-versie vastleggen) blijven staan.
- Free-regel: "the same GPL code" kan gelezen worden als "dezelfde code als Pro". Schrijf "the free Click Joints, under the GPL".
- Zet de avatarmakerszin ook in de Engelse Studio-regel, zodat de bron en de Japanse tekst gelijk zijn.
- Controleer of `ontwerp.md` de nieuwe prijzen noemt in plaats van $12.
- Prijs en tekst moeten nog door Thijs. Pas daarna mag er iets worden geplakt of live gezet.

---
Automatische keurder, model `claude-sonnet-5-5`, 25491 tokens in, 4582 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
