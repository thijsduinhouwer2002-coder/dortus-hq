# Keuring blender-gewrichten, heupen op VRoid (keuringsbestand #885), 04-12-2026, automatische keurder
Wat ik keurde: commit e6aeb50bb (alleen `keuring/885/keuring.md` en `heup-360mm-daan.png`; het beeld kreeg ik niet te zien, de code van tak `heup-scharnier` 928170c zit niet in deze wijziging)
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Het keuringsbestand zegt bovenaan "Akkoord: ja" en onderaan één "moet". Volgens het formulier is het akkoord dan nee. | feit (uit de tekst) | hoog | Alleen een nieuwe versie zonder open moet, of "Akkoord: nee". |
| 2 | De moet (proeftabel zegt 300 mm: 8, de run geeft 7) is in deze wijziging niet opgelost. De tabel staat op de tak en niet in deze commits. | feit | hoog | Een commit die `proeven/vroid-avatarsample-d.md` aanpast. |
| 3 | De cijfers (9 van 9 op 360 mm, 7 op 300 mm, 7 op 330 mm) komen uit een run die ik niet kan zien. Ik neem ze over uit de tekst. | vermoeden | midden | Het logboek of de uitvoer van `proeven/vroid/proef_vroid.py` voor 330 en 300 mm. |
| 4 | Het ontwerp (voor zover afgedrukt) noemt de heup op VRoid niet als belofte. Er is ook geen akkoord voor 1.2.15 gevonden. Ik kan dus niet toetsen tegen een opdracht. | vermoeden | laag | Een regel over heupen in `ontwerp.md` of in het bericht met de opdracht. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De vergelijking "Cleave, Split 3D Print en JointLab lezen geen rig" heeft geen label GEZIEN, DERDEN of GOK en geen bron. | feit | hoog | Cijfers en claims met label. |
| 2 | De winkeltekst wordt volgens de keuring uit de proeftabel geschreven, en die tabel klopt niet (8 in plaats van 7). | feit | hoog | Niets beloven boven wat getest is. |
| 3 | Het keuringsbestand staat onder `producten/.../keuring/885/` en niet op het vaste pad uit de skill. Of de opdracht dat pad vroeg, weet ik niet. | vermoeden | laag | Formulier: het pad dat de opdracht noemt. |
| 4 | Geen persoonsgegevens, sleutels of wachtwoorden gezien in de tekst. | feit | hoog | Geen persoonsgegevens. |
| 5 | Of tests zijn aangepast en of `architectuur.md` is bijgewerkt kan ik niet zien, want de codewijziging zit niet in deze commits. | vermoeden | laag | Diff van tak 928170c tegen main. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Ik kan het beeld niet zien. Ik neem alleen over dat de keuring "mechanisch, vier scharnierknokkels onder het jasje" schrijft. Dat is een vermoeden. | Het beeld naast een concurrent leggen, zoals de skill vraagt. | klein |
| 2 | De heup is op VRoid een scharnier alleen naar voren (0 tot 60 graden). De Gumroad-tekst belooft algemeen een kogelgewricht bij de heupen. De koper kan teleurgesteld zijn. | De tekst aanpassen naar "heup: scharnier naar voren op VRoid". | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken (link naar het beste voorbeeld van een concurrent) |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te geven | Het beeld is niet meegestuurd. De 8 van de keuring heeft geen link naar een voorbeeld van een concurrent. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te geven | Alleen tekst. De keuring noemt 8, zonder vergelijking. |
| Zou Thijs er trots op zijn? | niet te geven | Dat hangt af van het beeld en de proef die ik niet zie. |

Zonder zichtbaar bewijs en vergelijking kan ik geen cijfer van 8 of hoger bevestigen.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Zet het akkoord van het keuringsbestand gelijk aan de moet: nu staat er "ja" terwijl er een moet open is. Dat wordt "nee" tot de moet weg is.
2. Pas de proeftabel `proeven/vroid-avatarsample-d.md` aan (300 mm: 7, beide heupen overgeslagen), en zet dat in een commit die ik kan nakijken. Zolang dat niet gebeurt, mag er geen winkelregel uit worden geschreven.

**Kan**
1. Zet bij de claim over Cleave, Split 3D Print en JointLab een label (DERDEN of GOK) en een bron.
2. Voeg bij de cijfers in deel C een link naar het beste voorbeeld van een concurrent toe.
3. Laat de scharnierroute ook proberen bij de reden "only a tiny ball fits" (zoals de keuring al voorstelt).
4. Pas de releasenote en de Gumroad-tekst aan: de heup op VRoid is een scharnier naar voren, geen kogel.

---
Automatische keurder, model `claude-sonnet-5-5`, 20215 tokens in, 4028 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
