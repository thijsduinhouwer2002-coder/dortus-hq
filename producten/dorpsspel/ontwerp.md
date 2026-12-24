# Gloop en de gestolen hoeden (werktitel), proefje
Gekozen door Thijs op 24 dec 2026: monster met gestolen hoeden, schuin van boven.

**Stand 24 dec:** het bouwen ligt stil, Thijs wil eerst samen een script en plan. De code hier is een halve tweede versie: nieuwe stijl (`32-lijst.js`, `lettertype/`), klussen, nachten, brug, bos en kaart. Die is nog niet getest en `test/spel.js` hoort nog bij versie 1. De tabel hieronder beschrijft ook versie 1.

**Kern:** het dorp kijkt alleen naar hoeden. Draag je de muts van de bakker, dan ben je de bakker. Zonder hoed ben je het monster en rent bijna iedereen weg.
**Vraag van het proefje:** wil je na drie dagen nog een keer, maar dan anders? Zo niet, dan stoppen we of verandert de kern.

| Onderdeel | Regel |
|---|---|
| Stelen | F, van achteren of opzij. Van voren word je betrapt. 's Nachts een inbraak per nacht |
| Eigenaar | zoekt zijn hoed, jaagt als hij jou ermee ziet, pakt hem terug |
| Werk per hoed | brood bakken, wet ophangen, repareren, kool oogsten, vissen |
| Hoed weggeven | wie een andere hoed krijgt, denkt dat hij die persoon is |
| Onthouden | elke bewoner houdt bij wat jij goed en slecht deed, en apart wat "de bakker" enzovoort deed |
| Geheimen | vijf, elk met een eigen voorwaarde (`src/35-verhaal.js`) |
| Dagen | 1 gewoon, 2 marktdag, 3 regen en om 20:00 de vergadering |
| Eindes | eerlijk, waarheid, baas, sloop. Eerlijk en waarheid lopen goed of slecht af |

Maken: `python3 build.py uit.html`. Testen: `node test/spel.js uit.html [map]`.
Bestanden: 00 basis, 10 tekeningen, 20 dorp, 30 wezens en hoeden, 35 tekst, 40 spel.
Nog niet: opslaan, controller, telefoon, geluid door een mens beluisterd, vreemden laten spelen.
