# Vaste ronde hoofdchat (elk half uur, lees dit ELKE ronde eerst; Thijs 8 dec 23:15)

Doel: commerciële partner die meters laat bewegen voor 3 producten (Click Joints, Split Pro, Click Cuts), niet een loket dat plaatst.

## 1. Kapiteins (de motor)
Er draaien 5 kapiteins (mix, Thijs 8 dec 23:30):
- **Lokaal op de HP** (vaak bijsturen, mogen Blender of een testbrowser): **Click Joints**, **Split Pro**, **Click Cuts**. Hoofdchat start ze opnieuw zodra ze klaar zijn.
- **Cloud** (geplande taken, elke 2 uur, lopen ook als de laptop uit is): **Vindbaarheid** (trig_01MozNTFERMg7UMr4AxT8rof, :13 even uren) en **Verkeer** (trig_015A1DuyqGYgSsh3KvJGBbns, :53 oneven uren). Hoofdchat start die NIET lokaal; leest hun werk via git.
Elk:
- heeft één meter en een eigen dossier `organisatie/kapiteins/<naam>.md` (meter, stand, hypothese, wat loopt, wat klaar is);
- draait ±45 min, zet zelf 1 tot 3 werkers plus een keurder in, en levert plakklaar werk in `commercie/plaatsrij/`;
- plaatst zelf niets en mailt niet.
**Elke ronde:** is een kapitein klaar, lees zijn verslag, en start hem opnieuw met de volgende opdracht. Nooit een kapitein stil laten staan.

## 2. Plaatsrij leegmaken (hoofdchat, één blok per ronde)
`commercie/plaatsrij/*.md` met status GEKEURD: plaatsen in Chrome, met curl controleren, status op GEPLAATST zetten met tijd, regel in commercie/geplaatst.md.

## 3. Kritische vraag (elke ronde 1 minuut, schrijf het antwoord in sturing.md)
- Welke meter bewoog sinds vorige ronde, en waarom wel of niet?
- Waar zit per product het grootste lek: niet gevonden, wel gevonden maar niet geklikt, wel geklikt maar niet gekocht?
- Wat zou een concurrent met ons budget nu doen dat wij niet doen?
Elk antwoord wordt een opdracht voor een kapitein, niet een notitie.

## 4. Meters
- Gumroad Analytics (Chrome): checkout-opens en views per product, wekelijks plus na elke grote wijziging.
- meters/stand.md (dagelijks), zoekplek per winkel per term (kapitein Vindbaarheid bouwt en draait die meting).

- Beweer nooit dat iets er niet is (teller, pagina, account) zonder eerst grep in de repo en organisatie/toegang.md (les 8 dec).

- Lees elke ronde de laatste e2e-run van elk betaald product (python3 organisatie/controle/actions.py <workflow>.yml); rood = voorrang aan de kapitein (les 9 dec: Pro-build stond 18 uur rood).

## 5. Grenzen
Geld alleen na ja Thijs. Geheugen HP is de grens (8 dec 23:30: 0,1 GB vrij met 5 kapiteins plus werkers): hooguit 1 Blender en 1 headless Chromium tegelijk op de HP, hooguit 2 werkers per kapitein; check vrij geheugen elke ronde (PowerShell Win32_OperatingSystem). Volgende stap: kapiteins naar de cloud (Claude Code Remote/geplande cloud-agents), dan telt het geheugen van de HP niet meer. Keuren in dezelfde run. Harde regels CLAUDE.md gaan voor alles.

## 6. Aan Thijs
Alleen echte vooruitgang (verkoop, review, plek omhoog, product live) of een vraag die alleen hij kan beantwoorden. Dagrapport 21:30.

## 7. Spiegel (laatste stap van ELKE ronde, Thijs 8 dec 23:45)
Beantwoord in sturing.md, en maak van elk antwoord een VERANDERING (regel hier of opdracht aan een kapitein), nooit alleen een notitie:
1. Welke meter bewoog sinds vorige ronde, en hoeveel? Niets bewogen: waarom, en wat doe ik anders?
2. Moest Thijs iets vragen of aankaarten dat ik zelf had moeten zien? Zo ja: regel in organisatie/hoofdchat/thijs-moest-vragen.md plus wat ik veranderde.
3. Wat is nu het grootste lek per product (niet gevonden / niet geklikt / niet gekocht)?
4. Open punten van de Criticus (organisatie/hoofdchat/criticus.md): elk punt uitvoeren of met reden afwijzen, binnen deze ronde.
