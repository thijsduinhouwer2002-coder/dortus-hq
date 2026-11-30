# Keuring nakeuring voorpagina dortus.com (#694), 30-11-2026, automatische keurder
Wat ik keurde: commit b0a44eb9d, bestand `producten/blender-gewrichten/keuring/2026-11-30-voorpagina-641-daan.md` (alleen tekst toegevoegd)
Akkoord: ja

Ik zie alleen de tekst van de nakeuring, niet de pagina, de schermbeelden of de dortus-commit b571bf7. Wat Daan "GEZIEN" noemt, kan ik niet nalopen. Ik toets of de nakeuring zelf klopt en volledig is.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De nakeuring behandelt precies de twee moet-punten uit de vorige ronde (M1 en M2) en zegt dat het bij "alleen M1 en M2" blijft. | Feit | Hoog | Het bovenste deel van het bestand (niet meegestuurd) met M1 en M2 erin. |
| 2 | M1 is opgelost: `grep -c '\bAI\b' index.html` geeft 0. Het FAQ-antwoord staat er nog. | Vermoeden (ik kan de pagina niet lezen) | Midden | Zelf dezelfde grep op dortus commit b571bf7, en een blik op het FAQ-antwoord. |
| 3 | M2 is opgelost: de reclameplaat staat nog één keer op de pagina en de kaart toont een echte Blender-schermfoto (1600x900) van Figure from rig. | Vermoeden | Midden | Beeldbestand `/click-joints/pro-rig.jpg` met Read bekijken en tellen hoe vaak de plaat voorkomt. |
| 4 | De Click Joints-kaart noemt "9 joints, 2 rig, 2 mirror, 5 preset" en graden bij elk gewricht. Dat past bij wat Pro belooft (Figure from rig, scharnierbereik). | Feit (tegen het ontwerp) | Midden | De schermfoto zelf. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen code, geen tests en geen architectuur aangeraakt. Alleen een keuringsbestand. | Feit | Hoog | Tests niet aangepast, `architectuur.md` bijwerken. Niet van toepassing. |
| 2 | Geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | Hoog | Geen persoonsgegevens. |
| 3 | Bewijs is bij de bron genoemd (grep-uitkomst, afmeting, bestandsmap) en met GEZIEN gemerkt. | Feit | Hoog | GEZIEN, DERDEN of GOK bij cijfers. |
| 4 | "Hats zegt 'A small game.'" Of die spelerstekst als CONCEPT gemerkt staat, kan ik hier niet zien. | Vermoeden | Laag | Regel over spelerstekst van Hats. De pagina of de Hats-bron nakijken. |
| 5 | De bestandsnaam zegt 641 en de kop zegt #694. Dat zijn waarschijnlijk twee verschillende issues, maar het is niet uitgelegd. | Vermoeden | Midden | De issuelijst. Alleen een naamgevingskwestie. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Daan merkt zelf op dat de schermfoto in de kaart klein en grijs is naast de kleurige Click Cuts-plaat. | Uitsnede rond figuur en paneel, zonder grijze randen, zodat de graden leesbaar worden. | Klein |
| 2 | Verwijdering van "AI", "coding tools" en "written with" uit de tekst. Als daar een eerlijke uitleg over hoe het gemaakt is stond, is die nu weg. | Kijken of de pagina elders nog duidelijk zegt wat de add-on doet en wie hem maakte. | Klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 (cijfer van Daan, door mij niet na te kijken) | Daan vergeleek eerder in dit bestand met Cleave op Superhive. In deze nakeuring staat geen nieuwe vergelijking, alleen "bovenste scherm onveranderd goed". |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 (Daan) | Zonder beeld kan ik dit niet zelf toetsen. |
| Zou Thijs er trots op zijn? | 8 (Daan) | Idem. |

Geen enkel cijfer ligt onder 8. De schermfoto in een kaart is geen hoofdbeeld, dus de blinde test is niet verplicht. Dat oordeel is redelijk, maar het blijft een keuze van Daan.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. De schermfoto in de kaart bijsnijden zodat de graden leesbaar zijn (Daans eigen kan-punt).
2. Een nieuwe cijferlijn met een korte vergelijking bij de nakeuring zetten, naast "bovenste scherm onveranderd goed".
3. Nakijken of "A small game." als CONCEPT gemerkt moet staan.
4. Uitleggen waarom bestandsnaam (641) en kop (#694) verschillen.
5. Kijken of het weghalen van "AI" en "coding tools" uit de FAQ niets weghaalt wat de pagina eerlijk moet zeggen.
6. Het akkoord rust op wat Daan zag. Voor het samenvoegen van PR dortus #133 blijft een mens of agent met beeld nodig om de grep en de schermbeelden na te kijken.

---
Automatische keurder, model `claude-sonnet-5-5`, 18565 tokens in, 3721 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
