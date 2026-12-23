# Keuring M16 actie 2: kortingsregel op 19 pagina's · wo 23 dec 2026, 07:28 NL
**GOEDGEKEURD, mits vervanging 1 en 2 eerst zijn toegepast.** Vervanging 3 is sterk aangeraden. Alleen actie 2 is gekeurd, actie 1 en 3 niet.

## Verplicht
**1. `click-joints/free/index.html`.** Nu staat er $13.30 op de knop en vlak daaronder "$19 once". Dat spreekt elkaar tegen.
- Oud: `$19 once, for your own figures. 14-day money back guarantee on Gumroad.`
- Nieuw: `Regular price $19 once, for your own figures. 14-day money back guarantee on Gumroad.`

**2. `click-joints/merch/index.html`.** De pagina, de knop en de link verkopen Studio, de regel noemt alleen Pro.
- Oud: `Christmas sale: Click Joints Pro is 30% off on Gumroad through December 26.`
- Nieuw: `Christmas sale: Click Joints Studio is 30% off on Gumroad through December 26.`

## Sterk aangeraden
**3. `sale-2212.js`: de regel zelf ook laten verdwijnen.** Nu springt alleen de prijs op 27 dec 06:59 NL terug. De regel blijft staan tot iemand hem weghaalt.
- Oud: `  if (Date.now() >= end || !document.querySelector('.sale-xmas')) return;`
- Nieuw:
```
  const hideSale = () => document.querySelectorAll('.sale-xmas').forEach(el => el.remove());
  if (Date.now() >= end) return hideSale();
  if (!document.querySelector('.sale-xmas')) return;
```
- En onder `    notes.forEach(note => note.remove());` deze regel erbij: `    hideSale();`

Dit werkt ook op de 4 pagina's die het script al laden. Getest met einddatum voorbij, tijdens het bekijken en in de toekomst: alle drie goed.

## Nagekeken (GEZIEN)
| Punt | Uitslag |
|---|---|
| Patch op site-HEAD 15daa19 | past, 19 bestanden, 38 regels erbij, niets weg |
| Live Gumroad | XMAS30, 30%, automatisch, tot 2026-12-27T05:59Z (06:59 NL), geldt voor Personal en Studio: $13.30 en $34.30 |
| Bewoording | gelijk aan `/yt/` en aan "through December 26" op Gumroad; de andere vier zeggen "Dec 22–26", zelfde betekenis |
| Dubbel | 1 regel en 1 script per pagina |
| Links en utm | juiste optie (merch: Studio), eigen utm_medium per pagina, 200 |
| Taal | alle 19 pagina's zijn Engels |
| Zonder JavaScript | regel zichtbaar, knop houdt $19: klopt, de korting gaat er bij Gumroad af |
| Verkeerde pagina's | geen; alle 19 verkopen Click Joints Pro of Studio |
| Beeld | bekeken op computerbreedte: merch, vroid-figure, free, hinge-gids. Goed leesbaar. Niet op telefoonbreedte |
| Prijs in de browser | 6 pagina's nagelopen, de andere 13 alleen in de code |

## Weten
- **27 dec 07:00 blijft handwerk.** `git revert` haalt alleen deze 19 pagina's terug. De 5 oudere pagina's moeten apart, vooral `/yt/`: die laadt het script niet en heeft "30% off" ook in de knop. Zet je vervanging 3 in dezelfde commit, dan haalt de revert die ook weg: ruim dus eerst of tegelijk de 5 oudere op.
- **Meten:** in Umami heten de nieuwe kliks anders dan de bestaande op dezelfde pagina (`free` naast `gratis-hulp`, `hinge-joint-3d-print-blender` naast `gids-hinge`). Filter op plek `xmas-30`.
- Elders in de tekst blijft "$19" of "$49" staan (tt, vroid-figure, merch, free-kit). Dat is de gewone prijs, geen blokkade.
- Niet in deze patch: de vertaalde pagina's (de, es, fr, id, pt, ja, ko, zh) tonen de korting nog niet.

Kant-en-klare patch met vervanging 1, 2 en 3, in plaats van de oude, past op HEAD: `C:/Users/thijs/AppData/Local/Temp/claude/s/124162530576/scratchpad/keur-m16/m16-gekeurd.patch`
