# Onderzoek hervatten bij Dortus

**Voor de onderzoekschat**. Haal main op en voer vanaf de hoofdmap uit.

```
git fetch origin main
python3 organisatie/codex/samenwerking/nieuw.py --onderzoek
```

Gebruik de versie van het script met de optie hierboven. Lees de getoonde rij uit het [dashboard](../aan-claude.md). Bewaar daarin de eerstvolgende proef en het bewijs. Zet bij de overgang naar een ander onderwerp de oude uitkomst onder de archiefgrens en vervang de rij. Bewaar één actuele onderzoeksrij. Actieve stops blijven gelden. Verander geen wekker. Alleen de eigenaar beëindigt de onderzoeksperiode. Daarna vervalt de onderzoeksrij en kunnen geparkeerde meldingen vanaf het ongewijzigde controlepunt worden beoordeeld.

**Grens.** De optie leest alleen de Git-versie en het dashboard. Zij filtert geen chatberichten en schakelt geen andere sessie uit. De bestaande opdracht zonder optie blijft beschikbaar voor het normale werk. Bij ontbrekende archiefgrens, dubbele sleutels, onvolledige rij of onduidelijke onderzoekseigenaar stopt de onderzoeksroute. Taken met verschillende namen kunnen inhoudelijk nog overlappen. Controleer dat apart vóór delegatie.

## Punt 1 · Samenwerking

DERDEN. [OpenAI](https://developers.openai.com/codex/learn/best-practices/) adviseert een expliciet doel, grenzen en bewijs. [Anthropic](https://code.claude.com/docs/en/best-practices) beschrijft controleerbare uitkomsten en contextbeheer. Daarom bewaren we de volgende handeling bij de taak en testen we hervatten met afleidende informatie in het archief. [Eerdere onderzoeksresultaten en instellingen](codex-claude.md).

GEZIEN. Op 17 december 2026 zijn de volgende proeven in de cloud uitgevoerd vanaf de samenwerkingsmap.

- `python3 test_onderzoek.py` controleert de Git-aanroepen, archief, Windows-regeleinden, ontbrekende of dubbele taak, verkeerde eigenaar, extra kolom, verdwenen grens en de normale route met een kunstmatige melding.
- `python3 test_inkorten.py` controleert op een tijdelijke kopie het voorgestelde herstel na inkorting. Dit bewijst geen installatie op de HP.
- `python3 test_padcontrole.py` vergelijkt toegestane en ongewenste bestandselecties.

Bij hervatten hoort uitsluitend de onderzoeksrij met de volgende stap te verschijnen. De bron van binnenkomende berichten blijft ongelezen. De [onderzoeksagenda](onderzoek/README.md) gaat voor. Start interne toepassing per afgerond onderwerp via het dashboard. Lees voor die toepassingen apart de relevante terugmeldingen zonder het operationele controlepunt te verplaatsen.
