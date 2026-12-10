# Keuring Jinxxy/ArtStation-kaart en docs 1.2.21 (blender-gewrichten), 10-12-2026, automatische keurder
Wat ik keurde: commit d5a60ef0b: het keuringsbestand `2026-12-10-jinxxy-artstation-docs.md` (volledig gelezen) en `winkel/plak-jinxxy-artstation.md` (niet meegestuurd, te groot: alleen wat de keuring erover zegt)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De commit doet wat het bericht zegt: een keuring en een plakkaart voor Jinxxy en ArtStation. De keuring is gestructureerd en onderbouwd met GEZIEN-bronnen, curl-uitslagen en codeverwijzingen. | Feit | Hoog | n.v.t. |
| 2 | De twee moet-punten (terugval van de knie, het 4.2-voorbehoud) zijn concreet en logisch uit de aangehaalde regels. De code zelf zit niet in deze wijziging, dus ik kan niet nagaan of die regels kloppen. | Vermoeden | Midden | `figuur.py` r. 157 en `scharnier.py` r. 378 openen |
| 3 | De nakeuring zegt dat alle moet-punten in de plakkaart zijn opgelost (4.2-zin op r. 57, AI-regel op r. 59). Ik zag de plakkaart niet. | Vermoeden | Midden | Grep op "Best in Blender 4.5 and newer" en "AI-assisted" in `plak-jinxxy-artstation.md` |
| 4 | De docs-wijzigingen (site-repo, tak `click-joints-docs-1221` op 2712817) zitten niet in deze commit. "Docs gekeurd" betekent dus dat een andere tak akkoord heeft. | Feit | Hoog | Controleren of die tak naar main is voordat de plakkaart live gaat |
| 5 | De plakkaart noemt $49 (Studio) en $30 verschil. In het zichtbare deel van de opdracht staan $12 en $9, en een nieuwer prijsbesluit zie ik niet. | Vermoeden | Laag | Prijsbesluit in `organisatie/besluiten.md` of nieuwer ontwerpdeel |
| 6 | Bovenaan de keuring staat nog "Akkoord A: nee" en "Akkoord B: nee". De nakeuring onderaan zegt twee keer "ja", dus de kop spreekt het eindoordeel tegen. | Feit | Hoog | Kop van het bestand lezen |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er zijn geen tests of testbestanden gewijzigd. | Feit | Hoog | Tests niet aanpassen om te slagen |
| 2 | De keuring is 98 regels. De plakkaart is 24828 tekens, het aantal regels zie ik niet; waarschijnlijk onder ±400. | Vermoeden | Midden | Bestanden onder ±400 regels |
| 3 | Er is alleen documentatie gewijzigd en geen code, dus `architectuur.md` hoeft niet bij. | Feit | Hoog | architectuur.md bijgewerkt |
| 4 | In de keuring staat een zakelijk e-mailadres (regel R4) en een voornaam in een verwijzing naar een issue. Volgens de keuring staat het adres ook op de kaart. Ik herhaal ze hier niet. | Feit | Hoog | Geen persoonsgegevens |
| 5 | Bij winkelbeweringen staat GEZIEN, DERDEN of GOK. De ArtStation-pagina kon niet gelezen worden (403) en de keuring omzeilt de botcontrole niet. Dat is eerlijk. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 6 | Volgens de keuring staat er geen "print tested" in de tekst, zijn de beelden renders en staat de AI-melding in de beschrijving en in het meldveld. Dat is alleen op haar woord, ik kon het niet nalezen. | Vermoeden | Midden | Geen AI-beeld of -geluid; claims alleen als gezien |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | De winkeltekst zelf zag ik niet. De keuring noemt hem duidelijk, met een eerlijk testblok. Ik kan dat niet bevestigen. | Na plaatsen de live pagina in een browser bekijken | klein |
| 2 | In de docs beginnen twee zinnen na elkaar met "On our test figure". | Samenvoegen of de tweede korter maken | klein |
| 3 | Een koper die om de upgrade van $30 vraagt, krijgt nu geen vaste werkwijze (open vraag 2). | Werkwijze vastleggen vóór de eerste aanvraag | klein |

## Deel C: is het goed genoeg?
Er is geen nieuw beeld, dus de blinde test geldt niet. Ik kon de winkeltekst niet lezen en geef daarom zelf geen cijfers. De cijfers 8, 8 en 8 komen van de andere keurder en zijn door mij niet gecontroleerd.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken (link naar het beste voorbeeld van een concurrent) |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet gegeven (andere keurder: 8) | Tekst niet gezien. De keuring vergelijkt met FingerRig en Auto-Rig Pro, zonder link. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet gegeven (andere keurder: 8) | Zie hierboven. |
| Zou Thijs er trots op zijn? | niet gegeven (andere keurder: 8) | Zie hierboven. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zet de kop van het keuringsbestand gelijk aan de nakeuring ("Akkoord A: ja", "Akkoord B: ja"), zodat wie alleen de eerste regels leest niet "nee" ziet.
- Controleer vóór live zetten met grep dat de 4.2-zin en de AI-regel echt in `plak-jinxxy-artstation.md` staan en dat de docs-tak naar main is. Dat zag ik niet.
- Leg het prijsbesluit ($49 Studio, $30 verschil) vast of verwijs ernaar, want de zichtbare opdracht noemt nog $12 en $9.
- Leg de werkwijze voor de upgrade van $30 vast (open vraag 2).
- Voeg de twee "On our test figure"-zinnen in de docs samen.

---
Automatische keurder, model `claude-sonnet-5-5`, 25622 tokens in, 6849 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
