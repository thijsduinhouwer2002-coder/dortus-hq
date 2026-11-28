# Keuring blender-gewrichten Pro 1.2.10 (issue 411 en 412), 28-11-2026, automatische keurder
Wat ik keurde: commit 6e3d66afe (e044b44..6e3d66a), zes bestanden onder producten/blender-gewrichten/
Akkoord: ja

## Deel A: doet het wat beloofd is?
Getoetst tegen het commitbericht (Bram #411 #412). Een opdracht voor deze twee issues stond niet in de aangeleverde tekst, alleen het algemene ontwerp.

| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | #411: `straal_tot_huid` probeert na een misser vier keer opnieuw, met de straal 0,2 en 0,7 graden naar beide kanten om de lidas gedraaid. Een straal die precies door een ribbe gaat, wordt zo niet meer gemist. | Feit (uit de code) dat de nieuwe poging er is. Vermoeden dat dit Iris' melding oplost. | midden | Een groene e2e-run waarin `toetsen_as_laagpoly` slaagt, en dezelfde test rood op e044b44. Geen van beide stond in de aangeleverde tekst. |
| 2 | De test speelt het geval van Iris na: been met 48 zijden, cursor op de as, op z = -100 en z = -97,3, plus een punt naast de as. Hij eist dat er een scharnier komt (`Hinge placed`). | Feit dat de test dit eist. Vermoeden dat hij vóór de fix faalde. | midden | De log van een run op de vorige commit. |
| 3 | #412: `leesbaar_mm` geeft "238,000 mm (about 238 m)", "80.0 mm", "0.08 mm" en "less than 0.01 mm". Ik heb de zes testgevallen met de hand nagerekend en ze kloppen met de code. | Feit | hoog | De run van `toetsen_schaal` weerlegt dit alleen bij een afwijking. |
| 4 | De nieuwe tekst wordt gebruikt in het rode vak van het paneel en in beide meldingen van Convert to mm. Andere plekken met `:.4g` buiten de getoonde bestanden heb ik niet kunnen nakijken. | Vermoeden | laag | Zoeken naar `.4g` in `click_joints/`. |
| 5 | Als ook de vier nieuwe stralen missen, geeft `straal_tot_huid` nog steeds None, dus de melding "Put the 3D cursor inside the mesh" blijft bij een echt buiten gelegen cursor. Dat is bedoeld. | Feit | hoog | Geen: een test met de cursor buiten het been zou het vastleggen. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er zijn alleen tests toegevoegd, bestaande tests zijn niet aangepast of versoepeld. | Feit | hoog | Tests niet aangepast om te slagen |
| 2 | `architectuur.md` is niet bijgewerkt. De nieuwe functie `schaal.leesbaar_mm` en de bijdraai in `scharnier_vorm` staan er niet in. | Feit | hoog | architectuur.md bijgewerkt |
| 3 | Het commitbericht noemt Pro 1.2.10, maar `blender_manifest.toml` en de changelog staan niet in de wijziging. De versie is dus niet opgehoogd, of dat gebeurt elders. | Feit dat ze ontbreken, vermoeden over de reden. | midden | Versie en changelog (eigen werkwijze) |
| 4 | De bestandsgrootte van `scharnier_vorm.py`, `paneel.py` en `schaal.py` is niet te zien in een diff. Ze groeien maar weinig (10 tot 15 regels). | Vermoeden | laag | Bestanden onder ±400 regels |
| 5 | Het getal "0,07 mm bij 0,2 graden op 21 mm straal" in de commentaar klopt (21 × tan 0,2° ≈ 0,073). Het is een eigen berekening zonder GEZIEN of GOK erbij. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 6 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. Alleen de voornaam Iris staat in commentaar als bron van de melding. | Feit | hoog | Geen persoonsgegevens |
| 7 | `paneel.py` en `schaal.py` zijn gedeelde code. De gratis build krijgt dus ook de nieuwe maattekst, maar de gratis changelog noemt dat niet. | Feit | midden | Changelog per versie |

## Deel C: zou een gebruiker het leuk en fijn vinden?

| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | "Mesh is 238,000 mm (about 238 m)" is duidelijk. De melding "Expected 5 to 500 mm: is the unit right?" blijft erboven staan en past er goed bij. Of het er zo in het paneel uitziet, kan ik niet zien. | Een schermafbeelding van het paneel met een figuur van 238 m laten maken en door Daan laten bekijken. | klein |
| 2 | Wie de cursor precies op de as zet, kreeg een melding die niet klopte. Dat is een echte frustratie voor een koper. De fix is onzichtbaar, wat hier goed is. | Als zelfs na vier pogingen niets raakt: noem in de melding wat er mis is (cursor buiten het lid) en niet alleen "inside the mesh". | klein |

## Deel C: is het goed genoeg?
Er staat geen beeld, video, winkeltekst of speelervaring in deze wijziging die een klant als eerste ziet. De blinde test geldt dus niet. Cijfers geef ik niet, want ik kan niets zien of spelen en wil ze niet verzinnen. Daan of Iris beoordelen het paneel met de nieuwe tekst bij de volgende speelronde.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zet `schaal.leesbaar_mm` en de bijdraai in `scharnier_vorm.straal_tot_huid` in `architectuur.md`.
- Voeg versie 1.2.10 en een regel in de changelog toe, en controleer of `blender_manifest.toml` is opgehoogd. Noem in de gratis changelog dat de maatmelding nu leesbaar is.
- Vermeld bij uitbrengen de e2e-run die groen is. Zonder dat staat de fix voor #411 hier alleen als vermoeden (zekerheid midden).
- Voeg een test toe voor een cursor die echt buiten het been ligt, zodat de melding dan blijft. Het derde testpunt ligt 0,5 mm naast de as, niet 0,3 zoals de commentaar zegt.
- Zoek in `click_joints/` naar andere `:.4g`-maten die nog wetenschappelijke notatie kunnen tonen.

---
Automatische keurder, model `claude-sonnet-5-5`, 22525 tokens in, 5665 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
