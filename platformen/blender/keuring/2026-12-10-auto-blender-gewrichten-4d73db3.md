# Keuring blender-gewrichten plakkaart 1.2.21, 10-12-2026, automatische keurder
Wat ik keurde: commit 4d73db3f8, bestand producten/blender-gewrichten/winkel/plak-1.2.21.md (alleen tekst gelezen)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging doet wat de commit zegt: de BOOTH-zin van 1.2.19 houdt zijn eigen versienummer, de rest van de regel gaat naar 1.2.21. | Feit | Hoog | Het diff zelf. Niet te zien is of het BOOTH-blok elders in het bestand dit ook zo toepast. |
| 2 | De Gumroad-zin zegt nu "Elbows, ankles and the plain Place hinge button keep the hinge axis they had". Dat botst met de eerste regel van hetzelfde blok: bij een gebogen lid krijgt Place hinge met View direction nu een as uit de mesh. Het is een kleine overdrijving. | Vermoeden | Midden | Weerleggen: de bedoeling is alleen dat de knie-aanpassing niet voor deze knoppen geldt. Bevestigen: de tabelrij zegt ook "houden de oude as", zonder uitzondering voor het gebogen lid van 1.2.20. |
| 3 | De tabelrij verwijst nu naar "regels in de e2e-stappen Figuurpresets en Rigify-metarig" in plaats van "eigen stappen in de e2e". Of die stappen zo heten, kan ik uit de tekst niet halen. | Vermoeden | Laag | De workflow of `e2e/toetsen_knie_achter.py` openen en kijken welke stappen die toets aanroepen. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Alleen een plakkaart is gewijzigd. Geen tests aangepast, geen code, geen bestand rond de 400 regels erbij. | Feit | Hoog | Tests niet aanpassen om te slagen; bestandsgrootte |
| 2 | Geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | Hoog | Geen persoonsgegevens |
| 3 | De cijfers in de tabel (37 tot 53 procent, mm3) staan bij "Lokaal Blender 4.2.23" met logs en commit. Ze hebben geen eigen label GEZIEN, DERDEN of GOK. Dat was al zo voor deze wijziging. | Feit | Midden | Cijfers met GEZIEN/DERDEN/GOK |
| 4 | De rij "Keuring code 1.2.21" noemt een keuring met "nee" en een reparatie in 685b7854. Er staat geen aparte keuring met "ja" op die reparatie, alleen groene toetsen. Dat was al zo voor deze wijziging. | Vermoeden | Midden | Keuring door aparte keurder voor live zetten |
| 5 | architectuur.md is in deze commit niet bijgewerkt. Het gaat alleen om een plakkaart, dus dat hoeft niet. | Feit | Hoog | architectuur.md bijgewerkt |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | De klanttekst is korter en preciezer dan eerst. "Keep the hinge axis they had" leest iets stijver dan "work as before". Zonder de winkelpagina kan ik niet zien hoe het leest. | Eventueel: "Elbows, ankles and the plain Place hinge button are not affected by this change." | Klein |

## Deel C: is het goed genoeg?
Er is geen beeld of omslag gewijzigd, dus de blinde test is niet nodig. Ik kan de winkelpagina niet zien en heb geen concurrentvoorbeeld naast deze tekst gelegd. Daarom geef ik geen cijfers: een cijfer zou een gok zijn. De wijziging is een kleine tekstcorrectie en maakt niets slechter. De winkelpagina blijft bij live zetten een keuring door Daan of een agent nodig hebben.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- De zin over elleboog, enkel en Place hinge herschrijven, zodat hij niet botst met het gebogen-lidgeval van 1.2.20 (Deel A, punt 2).
- Controleren dat de genoemde e2e-stappen echt zo heten (Deel A, punt 3).
- Voor live zetten een keuring met "ja" op de gerepareerde code 685b7854 vastleggen (Deel B, punt 4).

---
Automatische keurder, model `claude-sonnet-5-5`, 20990 tokens in, 3382 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
