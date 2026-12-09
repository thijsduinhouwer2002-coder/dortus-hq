# Keuring blender-gewrichten (Click Joints Pro 1.2.20, volgende kandidaat bij overlap), 09-12-2026 02:36 NL, automatische keurder
Wat ik keurde: commits 8a96aa6..8968b8b (8968b8b24), bestanden `architectuur.md`, `betaald/scharnier.py` en `betaald/scharnier_buig.py`, alleen als tekst gelezen
Akkoord: ja

## Deel A: doet het wat beloofd is?
(Opdracht: de CI-fout van 8a96aa6 op 4.2.23 Linux herstellen. Na de Exact-snede gaf de beweegproef "overlap before they move" bij de MakeHuman-elleboog. Het scharnier moet dan de volgende kandidaat proberen.)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `_probeer` geeft nu alle geslaagde kandidaten in vaste volgorde (punt gewoon, punt gespiegeld, midden gewoon, midden gespiegeld). `opnieuw(..., overslaan=n)` neemt de n-de. De eerste kandidaat blijft dezelfde als vroeger. | Feit (uit de diff) | Hoog | Alleen tekst gelezen, geen run. |
| 2 | Bij een overlap in `scharnier.py` wordt `OVERSLAAN[0]` met 1 verhoogd en `execute` opnieuw aangeroepen, hooguit 4 kandidaten (`KANDIDATEN_MAX` = 4). `finally` zet de teller terug. Zonder volgende kandidaat blijft de overlap-melding met TIP en het mesh onveranderd. | Feit (uit de diff) | Hoog | Een run waarin de teller 0, 1, 2, 3 doorloopt. |
| 3 | Of dit de rode `toetsen_mens_buig` op 4.2.23 Linux groen maakt, staat nergens in de wijziging. De commit noemt alleen de reden. Of een latere kandidaat na de Exact-snede wel zonder overlap blijft, is onbekend. | Vermoeden | Midden | De CI-run van 8968b8b: `toetsen_mens_buig` groen op 4.2.23 Linux, 5.2.3 en 5.3.0, met het aantal geprobeerde kandidaten in het log. |
| 4 | Op 5.3.0, 5.2.3 en op Windows 4.2.23 was de eerste kandidaat al goed. Dat pad is gelijk gebleven, want `overslaan=0` pakt de eerste. | Vermoeden (uit de code) | Midden | Dezelfde CI-run: de uitslagen van de bestaande scharniertoetsen mogen niet veranderen. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen toets is aangepast om te slagen. `toetsen_mens_buig` en `toetsen_place_buig` zijn niet aangeraakt. | Feit (bestandenlijst) | Hoog | Tests niet aanpassen om te slagen |
| 2 | Er is geen nieuwe toets voor het terugvallen op de volgende kandidaat. Alleen de bestaande, eerder rode toets dekt het. | Feit | Hoog | Een reparatie hoort een toets te hebben, hier ligt dat zwak |
| 3 | `architectuur.md` is bijgewerkt met de CI-oorzaak en de nieuwe volgorde van kandidaten. De zin "Na keuring zijn alleen de teksten veranderd; de toetsen zijn daarna niet opnieuw gedraaid" staat er nog en slaat niet op deze wijziging. De uitkomst van de nieuwe aanpak staat er niet bij. | Feit | Hoog | architectuur.md bijwerken |
| 4 | In de recursietak ruimt `ruim_op(hulp)` het hulpobject op. Of ook het tijdelijke mesh `me` van de eerste poging wordt verwijderd, is niet te zien. In de nieuwe weigertak gebeurt dat wel (`bpy.data.meshes.remove(me)`). | Vermoeden | Laag | Een toets die het aantal `bpy.data.meshes` voor en na een gedwongen overlap vergelijkt |
| 5 | Er komen geen persoonsgegevens, sleutels of wachtwoorden in de wijziging voor. De regelgrens van ±400 regels is niet te controleren: de lengte van `scharnier.py` staat niet in de diff. | Feit / vermoeden | Midden | Regelaantal van `scharnier.py` |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Er is niets te zien of te spelen in deze wijziging, dus ik beoordeel het niet. Voor de koper telt dat de elleboog van een gebogen lid nu hopelijk wel wordt geplaatst in plaats van geweigerd. | Zodra de CI groen is: de plaatsing op een gebogen elleboog opnemen als schermafbeelding voor Daan en Iris | klein |

## Deel C: is het goed genoeg?
Niet van toepassing: geen beeld, video, winkeltekst of site gewijzigd, dus geen cijfers en geen blinde test.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Kijk eerst naar de CI van 8968b8b. Is `toetsen_mens_buig` op 4.2.23 Linux nog rood, dan geldt dit akkoord niet en niet uitbrengen.
- Voeg een toets toe voor het terugvallen op de volgende kandidaat. Bijvoorbeeld een geval waarin kandidaat 1 overlapt en kandidaat 2 slaagt, en een geval met overlap bij alle kandidaten die de melding met TIP geeft.
- Controleer dat `me` bij elke herstart wordt opgeruimd (deel B, punt 4), zodat er geen losse meshes achterblijven.
- Een globale teller (`OVERSLAAN`) met recursie in `execute` is fragiel. Een parameter of eigenschap op de operator zou netter zijn.
- Haal in `architectuur.md` de verouderde zin over de toetsen weg, of zet erbij of de nieuwe aanpak in Linux 4.2.23 is gemeten.

---
Automatische keurder, model `claude-sonnet-5-5`, 25591 tokens in, 5193 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
