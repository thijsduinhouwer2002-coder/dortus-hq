# Keuring plak-avatar-pagina (blender-gewrichten), 04-12-2026, automatische keurder
Wat ik keurde: commit 184f3552e, bestand `producten/blender-gewrichten/winkel/plak-avatar-pagina.md` (alleen tekst, een concept)
Akkoord: ja

Dit akkoord geldt alleen voor het bewaren van het concept. Live zetten kan pas na Daan ja, een GESLAAGD hoofdbeeld en een nieuwe keuring van de echte pagina.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De functiezinnen (één knop, scharnier dat stopt waar de rig stopt, bereik in graden, overslaan met reden, proefstrip) zijn naar eigen zeggen uit de live Gumroad-tekst overgenomen. | Vermoeden | midden | Een curl van de Gumroad-pagina naast deze zinnen. |
| 2 | "Ball joints at the shoulders and neck" staat niet in de aangehaalde Gumroad-zinnen. De bronregel zegt dat dit alleen uit de proef komt, en die proef is niet meegestuurd. | Vermoeden | laag | `proeven/vroid-avatarsample-d.md`: staat daar dat schouders en nek kogelgewrichten zijn? |
| 3 | "7 joints, 8 watertight parts, 30 cm, hips skipped" klopt rekenkundig met "7 van 9 gewrichten" (zeven sneden in een boom geven acht delen). | Feit (rekensom), bron niet gezien | midden | De proef en de uitvoer van Pro. |
| 4 | De proef draaide op Pro 1.2.12. De akkoorden die ik in het ontwerp zie, gaan tot 1.2.8, en de rest is afgekapt. | Vermoeden | laag | Een keuring of akkoord voor 1.2.12 in `platformen/blender/keuring/`. |
| 5 | De importstappen noemen de VRM Add-on for Blender en de glTF-importer met "Bone Dir = Temperance". Dat zijn derden, en er staat geen bron of label bij. | Vermoeden | laag | De documentatie van beide importers, en een echte import met deze instelling. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Het bestand heet duidelijk CONCEPT en zegt niet live te zetten voor Daan ja en een GESLAAGD hoofdbeeld. | Feit | hoog | Keuring door Daan, blinde test |
| 2 | Er staan geen persoonsgegevens of sleutels in. De links dragen meetlabels (`utm_*`). | Feit | hoog | Geen persoonsgegevens |
| 3 | De cijfers (7, 8, 30 cm) hebben in de pagina zelf geen GEZIEN/DERDEN/GOK. De kop noemt de proef wel als GEZIEN. | Feit | midden | Cijfers met GEZIEN/DERDEN/GOK |
| 4 | De tekst noemt het hoofdbeeld een CC0-avatar en een echte Pro-uitkomst, dus geen AI-beeld. De licentie van AvatarSample_D kan ik uit de tekst niet nagaan. | Vermoeden | midden | Geen AI-beeld op Steam, licentie |
| 5 | Er is geen code of test veranderd, dus `architectuur.md` hoeft niet mee. Het bestand is ver onder de 400 regels. | Feit | hoog | Bestandsgrootte, architectuur.md |
| 6 | Onderaan staat een los stuk instructietekst over curl en WebFetch. Dat hoort niet in een plakkaart. | Feit | hoog | Nette bestanden |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Het deel "What we tested (honest)" is sterk, ook omdat het vertelt wat er verloren ging (rok, heupen). | Behouden. | klein |
| 2 | Stap 1 heeft vakjargon ("Bone Dir", "Temperance") voor mensen die alleen hun avatar willen printen. | Eén regel met het gewenste resultaat ervoor, of een korte video of schermafbeelding van de importinstelling. | klein |
| 3 | Een geprinte foto ontbreekt. Een echte print door een mens is nog niet bewezen, en juist dat soort foto's delen deze doelgroepen. | Een foto van een echte print, of de pagina pas live zetten als die er is. | groot |
| 4 | In de tekst staat geen prijs, en de knop zegt alleen "Get Click Joints Pro". | De prijs bij de knop noemen, als de Gumroad-pagina dat ook doet. | klein |

## Deel C: is het goed genoeg?
Er is nog geen beeld en geen echte pagina, dus ik geef geen cijfers. De tekst alleen is geen bewijs dat het er top uitziet.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te beoordelen | Het hoofdbeeld moet nog gemaakt worden en door de blinde test (nog geen uitslag). |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te beoordelen | Geen beeld en geen pagina om te zien. |
| Zou Thijs er trots op zijn? | niet te beoordelen | Dat kan pas bij de echte pagina. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen, voor het bewaren van het concept.

**Kan, maar eerst oplossen voor live (niet nog eens vergeten):**
1. Controleer "ball joints at the shoulders and neck" tegen de proef (A2).
2. Controleer de importstappen en de namen van de importers bij derden (A5).
3. Controleer of de proef met Pro 1.2.12 bij een gekeurde versie hoort (A4).
4. Zet GEZIEN/DERDEN/GOK bij de cijfers in de tekst (B3).
5. Haal de losse curl-regel onderaan weg (B6).
6. Controleer de licentie van AvatarSample_D voor gebruik in een winkelbeeld (B4).

**Voor live is nog nodig:**
- Daan ja.
- Een GESLAAGD hoofdbeeld in de blinde test.
- Een echte print als foto (aanbevolen, C3).
- Een nieuwe keuring van de pagina met cijfers in deel C.

---
Automatische keurder, model `claude-sonnet-5-5`, 19416 tokens in, 5139 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
