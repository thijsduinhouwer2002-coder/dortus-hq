# Keuring van een reeks winkelbeelden (N5, 22 dec 2026)

Vraag: hoort dit bij één winkel? Eerst meet het script, daarna kijkt een mens. **Beide moeten goed zijn.** Een 10 van het script zegt niets over mooi.
```
python -B -I keur_reeks.py MAP --stijl --blad BLAD.jpg
```
Zet de hele reeks (jpg, png, gif, webp) in één map, met de tegel erbij. `--stijl` toetst ook de maten uit `winkelset-stijlgids.md`. BLAD.jpg toont alles naast elkaar, afwijkers met een rode rand. Uitgang 0 = goed, 1 = afgekeurd, 2 = te weinig beelden.

## Wat het meet
| Meting | Grens | Telt voor de uitslag |
|---|---|---|
| Kleurtint van de achtergrond (warm, koel, rood, groen) | minstens 80% binnen 8 van de familie | ja |
| Licht van de achtergrond | minstens 80% binnen 30 | ja |
| Plaats en maat van de grootste tekst | minstens 60% gelijk | alleen met `--stijl` |
| Stijlgids: achtergrond 15 tot 40 en onderling hooguit 8, figuur 120 tot 190, goud te zien, kop links op 5% | elk beeld | alleen met `--stijl` |
| Lezen op 390 en 120 breed, hoe groot het figuur is, of het wegvalt | per beeld gemeld als KLEIN | nee, bekijken |

## IJking (`toets_reeks.py`, uitslag in `uitslag.txt`)
| Reeks | Tint | Licht | Tekst | Uitslag |
|---|---|---|---|---|
| Cleave, 27 beelden | 100% | 96% | 67% | familie |
| Onze Gumroad-pagina van nu, 8 verschillende beelden | 50% | 88% | 38% | mengelmoes |
| Onze acht tegels van 17 dec, niet gebruikt bij het instellen | 100% | 100% | 50% | familie |

- **De kleurtint maakt het verschil.** Trek 400 keer 8 beelden uit Cleave: elke keer eenvormiger dan wij.
- **Licht maakt geen verschil** (96 tegen 88%) en **de grootte van het figuur ook niet**: bij Cleave loopt die van 3 tot 100%. Daarop mag je dus geen familie beoordelen.
- Tekst is zwak bewijs: Cleave zelf haalt maar 67%, vooral door het vaste label linksonder.
- De grenzen zijn na het kijken naar deze twee pagina's gekozen. Voor een andere winkel zijn ze een GOK.

## Wat het niet ziet
- Lichtrichting, materiaal, soort figuur, lelijke randen, of twee beelden echt dezelfde kamer hebben. De tegels van 17 dec zijn volgens het script één familie, maar mengen foto-achtig, vlak en hoekig.
- Letters met gloed of omlijning worden soms gemist (het logo van Cleave). Bewegend beeld: alleen begin en midden.

## Tien vragen voor het oog
Leg de reeks naast Cleave op gelijke grootte. Laat iemand kijken die niets heeft gemaakt. Bij elk "nee" het beeldnummer noteren.

1. **Zie ik binnen één seconde een gewricht?** Toon elk beeld één seconde op 390 breed en vraag wat er te zien was.
2. **Wil ik dit figuur op mijn bureau?** Eerlijk ja of nee, zonder uitleg.
3. **Belooft elk beeld alleen wat Pro echt doet?** Niet: geprint, klikt vast, blijft staan, werkt met elk model, kleur in de STL.
4. Is dit overal dezelfde kamer, met hetzelfde licht van dezelfde kant?
5. Snap ik zonder tekst wat ik koop?
6. Heeft elk beeld één onderwerp en één vraag die het beantwoordt?
7. Is het figuur gaaf: geen rafels, gaten, zwevende delen of delen door elkaar?
8. Zou ik op 120 breed tussen twintig andere tegels op deze klikken?
9. Staat er overal eerlijk "3D render", en is elk ander woord nodig?
10. Als ik één beeld weghaal, mis ik dan iets? Zo nee, weg ermee.

**Goedkeuren:** script goed, vraag 1, 2 en 3 overal ja, en hooguit één "nee" bij de rest. Vraag 3 is een harde stop. Bij twijfel over vraag 2 beslist Thijs.
