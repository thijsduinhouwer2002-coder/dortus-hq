# M37 kerstregel op 8 vertaalde pagina's · wo 23 dec 2026, 07:52 NL
Patch: `m37-kerst-talen-2312.patch`, past op site-HEAD d25dcd6 (8 pagina's en `sale-2212.js`). Nog niet gekeurd, niet geplaatst.

| Pagina | Zin | Nederlands |
|---|---|---|
| /click-joints/de/ | Weihnachtsaktion: Click Joints Pro gibt es auf Gumroad bis zum 26. Dezember 30 % günstiger. | Kerstactie: Click Joints Pro is op Gumroad tot en met 26 december 30% goedkoper. |
| /click-joints/es/ | Oferta de Navidad: Click Joints Pro con un 30 % de descuento en Gumroad hasta el 26 de diciembre. | Kerstaanbieding: Click Joints Pro met 30% korting op Gumroad tot en met 26 december. |
| /click-joints/fr/ | Offre de Noël : Click Joints Pro à -30 % sur Gumroad jusqu'au 26 décembre. | Kerstaanbieding: Click Joints Pro met 30% korting op Gumroad tot en met 26 december. |
| /click-joints/id/ | Promo Natal: diskon 30% untuk Click Joints Pro di Gumroad sampai 26 Desember. | Kerstactie: 30% korting op Click Joints Pro op Gumroad tot en met 26 december. |
| /click-joints/pt/ | Promoção de Natal: Click Joints Pro com 30% de desconto na Gumroad até 26 de dezembro. | Kerstactie: Click Joints Pro met 30% korting op Gumroad tot en met 26 december. |
| /ko/avatar/ | 크리스마스 할인: 12월 26일까지 Gumroad에서 Click Joints Pro를 30% 할인합니다. | Kerstkorting: tot en met 26 december 30% korting op Click Joints Pro op Gumroad. |
| /zh-hans/avatar/ | 圣诞特惠：Click Joints Pro 在 Gumroad 享 7 折优惠，截至 12 月 26 日。 | Kerstaanbieding: Click Joints Pro voor 70% van de prijs op Gumroad, tot en met 26 december. |
| /zh-hant/avatar/ | 聖誕特惠：Click Joints Pro 在 Gumroad 享 7 折優惠，至 12 月 26 日止。 | Zelfde zin, traditioneel Chinees. ("7 折" is de gewone manier om 30% korting te zeggen.) |

## Ook aangepast
- **`sale-2212.js`**: het oude script kende "19 $", "US$ 19", "19달러" en "19 美元" niet en zette een Engelse regel onder de prijskaarten. Nu per taal goed: 13,30 $ (de, fr), US$13,30 (id), US$ 13,30 (pt), US$13.30 (es), 13.30달러, 13.30 美元. Studio wordt 34,30.
- **"Gewone prijs" erbij** in de zin naast de knop, anders spreekt $19 de knop met $13,30 tegen: Regulärer Preis, Precio normal, Prix normal, Harga normal, Preço normal, 정가, 定价, 定價. Dit blijft ook na 27 dec waar.
- Links: `utm_source=dortus-kerst-taal`, `utm_medium` per pagina (click-joints-de tot en met zh-hant-avatar), `utm_campaign=xmas30`, Umami-plek `xmas-30`.

## Getest in eigen kopie (headless Edge, klok nagebootst)
| Moment | Uitslag, alle 8 pagina's |
|---|---|
| Tijdens de actie | 1 regel, alle Pro-knoppen 13,30, Studio 34,30, niets breder dan het telefoonscherm |
| Einddatum terwijl de pagina open staat | regel weg, prijzen terug, gelijk aan na afloop |
| Na de einddatum | geen regel, 19 en 49 |
| Zonder JavaScript | regel zichtbaar, knop houdt 19 (Gumroad trekt de korting zelf af) |
| Engelse pagina's | 6 vergeleken met het oude script: precies gelijk |

Beeld bekeken: Duits en traditioneel Chinees op computer, Frans op telefoon; Koreaans en vereenvoudigd Chinees op telefoon in de versie ervoor (daar niet meer veranderd). De eerste versie viel op computerbreedte over de regel eronder; opgelost door de kerstregel binnen de bestaande regel te zetten.

## Weten
- **Japans: niets gedaan.** Alle Japanse pagina's verwijzen naar BOOTH. Wel verkoopt `/ja/click-joints/merch/` Studio alleen via Gumroad ($49): daar zou de korting wel gelden. Keuze voor de hoofdchat.
- Zonder JavaScript blijft de regel na 27 dec staan tot hij uit de code is. Neem deze commit mee in het opruimen van 27 dec 07:00.
- In de veelgestelde vragen blijft 19 en 49 staan, net als op de Engelse pagina's.
- `meters/bronnen.py` kent `dortus-kerst-taal` nog niet; toevoegen bij de andere `dortus-kerst-`regels.
- Vertalingen zijn niet door een moedertaalspreker nagelezen.
