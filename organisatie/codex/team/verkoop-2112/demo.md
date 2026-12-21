# PRO-2112-G: Pro-demo-antwoord met licentiekeuze (interne variant)

Rol 1 Verkoper, 21 dec 2026, 12:55 NL. Alleen intern. Niets verstuurd, `commercie/pro-demo/antwoord-sjabloon.md` en `maak.py` niet gewijzigd. Keuring volgt apart (`PRO-2112-G-keuring.md`).

## Waarom

`maak.py` regel 38 zet in elk demo-antwoord één link zonder optie:
`https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=pro-demo&utm_medium=mail`.
Volgens de selectieregel van Gumroad (zelfde regel als `organisatie/codex/samenwerking/groei/toets_licentiekeuze.py`) is daarmee geen optie gekozen: de koper landt zonder licentiekeuze. Studio staat alleen als tekst ("on the same page"), zonder eigen link en zonder eigen meting.

## Oude tekst (alleen het blok dat verandert)

```
If you want to do this yourself: Click Joints Pro is $19, one payment: {PRO_LINK}
Selling printed figures? The Studio licence ($49) is on the same page. If Pro does not work for you, you get your money back within 14 days.
```

De rest van het sjabloon (aanhef, wat Pro plaatste en oversloeg, "on screen only", model blijft van jou, ondertekening) blijft letterlijk gelijk.

## Nieuwe variant (zelfde plek, vervangt alleen die twee regels)

```
If you want to do this yourself, pick the licence that fits. Both are one payment:
- Just for you (your own prints, gifts, your own avatar): Pro Personal, $19: {PRO_PERSONAL_LINK}
- Selling printed figures or kits: Studio, $49, commercial licence for up to 5 people: {PRO_STUDIO_LINK}
If Pro does not work for you, you get your money back within 14 days.
```

Keuzes in de tekst:
- De koper kiest op gebruik, niet op functies: beide opties geven dezelfde add-on, Studio voegt alleen de commerciële licentie toe.
- "up to 5 people" komt letterlijk uit de optienaam op Gumroad ("Studio (commercial licence, up to 5 people)").
- Geen nieuwe belofte: geen "it clicks", geen "we printed", niets over v1.3. Geld terug binnen 14 dagen stond al in het gekeurde sjabloon (GEZIEN op Gumroad, Superhive en itch volgens het sjabloon).

## De twee links

| Plek | Link | curl | Optie volgens Gumroad-regel |
|---|---|---|---|
| `{PRO_PERSONAL_LINK}` | `https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=pro-demo&utm_medium=mail&option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_content=demo-personal` | 200 | Personal |
| `{PRO_STUDIO_LINK}` | `https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=pro-demo&utm_medium=mail&option=Lzd8uGgbNKd3Wcu8rV1RBQ%3D%3D&utm_content=demo-studio` | 200 | Studio (commercial licence, up to 5 people) |
| huidige `PRO_LINK` (ter vergelijking) | `...click-joints-pro?utm_source=pro-demo&utm_medium=mail` | 200 | geen (None) |

Optie-id's zijn dezelfde als in `keuze.html` regel 40 en 48. Bron `pro-demo` en medium `mail` gelijk aan de huidige `PRO_LINK`; `utm_content` is per optie uniek (`demo-personal`, `demo-studio`) en botst niet met de `keuze-*`-waarden van de gratis kit.

## Live productdata (GEZIEN 21 dec 2026, 11:55 UTC, curl op de Gumroad-pagina, `data-page` uitgelezen)

- `native_type`: digital, basisprijs `price_cents` 1900, valuta usd.
- Personal, id `1mHrvgaPRTHFGYM4QWZSCA==`, prijsverschil 0, dus $19. Voorraad onbeperkt.
- Studio (commercial licence, up to 5 people), id `Lzd8uGgbNKd3Wcu8rV1RBQ==`, prijsverschil 3000, dus $49. Voorraad onbeperkt.
- Supporter, id `bQN5KRcn2IehQGfNCA1fJA==`, prijsverschil 500, `quantity_left` 0 (uitverkocht). Niet gebruikt.

Selectie getoetst met dezelfde functie als `keuze()` in `toets_licentiekeuze.py` (optie-id of variantnaam, en `quantity_left` niet 0). Kortingen of actiecodes niet bekeken: de prijs in de tekst is de prijs zonder code.

## Fictieve test

FICTIEF: verzonnen aanvraag, geen echte persoon, geen echt model. Alleen om te zien hoe het ingevulde antwoord leest.

- Naam: "Mira" (verzonnen)
- Avatar: "Pocket Ranger", een verzonnen VRoid-figuur
- Ingevuld zoals `maak.py` het zou doen, met verzonnen uitslag: Blender 4.2, 180 mm, vier gewrichten geplaatst, niets overgeslagen, Make watertight veranderde niets. De eigen noot is weggehaald.

```
Subject: Re: Pro demo

Hi Mira,

Thanks for sending your model. We ran Click Joints Pro on it the way our guide shows: Check mesh, Make watertight, then Figure from rig, in Blender 4.2, with the figure scaled to 180 mm tall (want another size? Just tell us). Three renders are attached:
1. your model as it came in
2. the parts Pro made, with the joint areas in orange
3. the same parts from the side

In pictures 2 and 3 the parts stand a little apart, the way Pro shows them in Blender, so you can see each joint. When you export, every part keeps its real place.

What Pro placed (4):
- Left shoulder: ball, (verzonnen bereik)
- Right shoulder: ball, (verzonnen bereik)
- Left hip: ball, (verzonnen bereik)
- Right hip: ball, (verzonnen bereik)

What it skipped, in Pro's own words:
- Nothing was skipped.

What Make watertight changed or left out:
- (verzonnen: niets)

To be clear: this is on screen only. We have not printed your figure, so how the joints feel depends on your printer; Pro has a small fit test to try your printer's clearance first.

If you want to do this yourself, pick the licence that fits. Both are one payment:
- Just for you (your own prints, gifts, your own avatar): Pro Personal, $19: https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=pro-demo&utm_medium=mail&option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_content=demo-personal
- Selling printed figures or kits: Studio, $49, commercial licence for up to 5 people: https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=pro-demo&utm_medium=mail&option=Lzd8uGgbNKd3Wcu8rV1RBQ%3D%3D&utm_content=demo-studio
If Pro does not work for you, you get your money back within 14 days.

Your model stays yours: we only used it for this demo and delete our working copy after this mail.

Thijs, Dortus
```

Uitkomst test: de keuze staat direct onder de uitleg, elke regel noemt gebruik, prijs en link, en beide links openen Gumroad met de juiste optie voorgeselecteerd. Nadeel: twee lange links in platte tekst; in een HTML-mail kunnen ze achter de woorden "Pro Personal" en "Studio" staan.

## Wat nodig is om dit echt te gebruiken (niet gedaan)

- In `maak.py`: `PRO_LINK` vervangen door twee constanten en de twee plekhouders vullen. Generator bewust niet aangeraakt.
- In `meters/bronnen.py` nagaan of `utm_content` per bron gelezen wordt, anders telt alleen `pro-demo`.
- Aparte keuring van deze tekst voor hij in het sjabloon komt (tekst onder de naam van Thijs).
