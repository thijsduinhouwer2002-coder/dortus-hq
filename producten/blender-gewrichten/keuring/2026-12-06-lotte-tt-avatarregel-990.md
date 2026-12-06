# Keuring regel voor VRoid-kijkers op dortus.com/tt (#990), zo 6 dec 2026, Lotte
Wat ik keurde: voorgestelde regel in issue #990, ingevoegd in een kopie van de live pagina https://dortus.com/tt/ (curl 17:25), bekeken op 390 en 1280 px met de echte styles.css en lettertypes.
Akkoord: nee voor de tekst zoals voorgesteld; ja voor de versie onder "Moet" (precies die tekst en marge, geen nieuwe keuring nodig).

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen/weerleggen |
|---|---|---|---|---|
| 1 | Beide doelen bestaan: /avatar/ en /avatar/free-kit/ geven 200 (curl) | feit | hoog | curl |
| 2 | Alle Gumroad-knoppen op /avatar/ dragen utm_medium=avatar (menu, hero, onder, kit $29); de kit-pagina linkt naar Gumroad met utm_medium=avatar. Een verkoop na deze regel telt dus voor de geldmaat; utm_source=tiktok zie je alleen in de sitetelling, niet in Gumroad | feit | hoog | grep op curl-uitvoer |
| 3 | Gratis kit mag nu (besluit zo 6 dec 13:4x, kitpagina gekeurd #989) | feit | hoog | besluiten.md r112 |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | "Got a VRoid or VRChat avatar?" belooft iets voor elke VRChat-avatar. Getest is alleen op VRoid-avatars (proef vroid-avatarsample-d.md). De avatar-pagina zelf zegt het netjes: "Made in VRoid Studio, also the one you wear in VRChat". Veel VRChat-avatars (BOOTH-bases) zijn geen VRoid | feit | hoog | beloof nooit meer dan getest |
| 2 | Geen AI, geen print- of klikclaim, geen persoonsgegevens | feit | hoog | |

## Deel C: kijken (390 en 1280 px)
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Zonder eigen marge plakt de regel direct tegen de knoppen (0 px op 390 en 1280), leest als rommel onder de knoppen | margin-top: 1rem op de regel | klein |
| 2 | Op 390 past hij in 3 regels boven het beeld, zichtbaar zonder scrollen; geen horizontale scroll (scrollWidth 390 en 1280) | | |
| 3 | "of a VRoid sample figure" zonder (CC0) is vaag; de avatar-pagina zegt "Free print kit of a VRoid sample figure (CC0, 10 parts, 9 joints)" | zelfde woorden | klein |

| Vraag | Cijfer | Waarom |
|---|---|---|
| Top, niveau beste? | 7 (met fix 8) | Een duidelijke zijdeur voor de doelgroep zoals bij Gumroad-landingen met een tweede pad; nu te breed beloofd en zonder lucht |
| Zelf klikken? | 8 | Ja, als VRoid-kijker van TikTok is dit precies de weg |
| Thijs trots? | 7 (met fix 8) | |

## Moet (dan akkoord, zonder nieuwe keuring)
Plaats precies dit onder `<div class="btns ...">`:
```
<p class="lede enter enter-3" style="margin-top: 1rem">Made your avatar in VRoid Studio, also the one you wear in VRChat? <a href="/avatar/?utm_source=tiktok&amp;utm_medium=avatar&amp;utm_campaign=tt-landing">See what Pro does with your avatar</a>, or <a href="/avatar/free-kit/?utm_source=tiktok&amp;utm_medium=avatar&amp;utm_campaign=tt-landing">download the free print kit</a> of a VRoid sample figure (CC0).</p>
```
Na plaatsen: curl https://dortus.com/tt/ en kijk dat deze regel er letterlijk staat.

## Kan
- De bovenste koopknop op /tt/ telt utm_medium=landing; voor kijkers van de VRoid-video zou een eigen TikTok-link naar /avatar/ (utm_campaign per video) het meten scherper maken.
