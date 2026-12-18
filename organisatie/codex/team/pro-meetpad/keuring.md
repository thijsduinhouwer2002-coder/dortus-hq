# Keuring pro-meetpad, 2026-12-18, keurder-pro-meetpad
Wat ik keurde: organisatie/codex/team/pro-meetpad/meetpad.py, fictief/events.csv, fictief/orders.csv, testlog.md; naast utm-door.js en de vier live knoppen op dortus.com/avatar/vroid-figure/ (curl, 18 dec)
Akkoord: nee

Zelf gedraaid: `PYTHONIOENCODING=utf-8 python3 meetpad.py` geeft 30 van 30 goed, uitslag 0, zelfde telling als de testlog. Daarnaast zelf losse gevallen door order_plek en order_status gehaald (zonder bestanden te wijzigen).

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De vier live knoppen kloppen met PLEK_NAAR_CAMPAGNE: menu, hero, onder met gelijke campagne, ways met campagne ways-pro, allemaal bron dortus-vroid-figure, medium landing, event koop-gumroad-pro, pagina vroid-figure. | Feit (curl) | hoog | curl van de pagina, gedaan |
| A2 | Volgorde in order_plek is fout voor een bezoeker die zelf utm_source=dortus-vroid-figure&utm_medium=landing&utm_campaign=hero meebrengt (gedeelde of gekopieerde link) en dan op menu klikt. utm-door.js zet dan utm_content=dortus-vroid-figure-landing-menu en zet de meegebrachte waarden terug. order_plek kijkt eerst naar bron plus medium en geeft "hero", terwijl utm_content "menu" zegt. Dat is een stille verkeerde toewijzing, geen onbekend. | Feit (zelf gedraaid: uitkomst hero) | hoog | utm_content eerst controleren, of bij bron en content die elkaar tegenspreken ONBEKEND geven; toets toevoegen |
| A3 | Bezoeker met alleen utm_source=dortus-vroid-figure (zonder medium en campagne): wordt goed opgevangen via utm_content (zelf gedraaid: ways). | Feit | hoog | geen toets in de set; kan erbij |
| A4 | De "onbekend"-bak in klik en behouden_pro mengt twee dingen: "VRoid-pagina, plek onbekend" (e07, e10, o11, o14) en "pagina of bron onbekend, misschien niet VRoid" (e08, o10, o13). Ze staan in dezelfde VRoid-telling. Wie de tabel optelt, rekent 4 kliks en 4 orders zonder pagina toe aan VRoid (totaal 8 kliks, 10 orders). Dat botst met de belofte "pagina en plek uit elkaar" en "niet toewijzen", en met de docstring bij e08 ("niet aan VRoid toewijzen"). | Feit (code en uitkomst) | hoog | een aparte bak "pagina of bron onbekend" naast "vroid, plek onbekend", en toets 27 en 28 daarop |
| A5 | Ontbrekend bedrag (`bedrag_cent` leeg) wordt "gratis" door `int(... or 0)`. Dat is een gok: onbekend wordt gratis. Telt niet als verkoop, maar valt verkeerd in de uitsplitsing. Een tekstwaarde geeft een ValueError en stopt het script. | Feit (zelf gedraaid) | hoog | leeg of onleesbaar bedrag naar ONBEKEND, met toets |
| A6 | Gedeeltelijke korting (bedrag 950 met code) telt als behouden betaalde Pro. Dat lijkt me juist, maar het geval staat niet in de set. Gratis wordt alleen herkend aan bedrag 0, niet aan de code; ook goed, maar niet getoetst naast de korting. | Feit (zelf gedraaid) | hoog | toets met gedeeltelijke korting |
| A7 | Hoofdletters (Dortus-VRoid-Figure, Hero, "Ja") worden niet gelijkgemaakt en vallen naar onbekend. Veilig (geen gok), maar niet getoetst en kan echte verkopen onnodig onbekend maken als Gumroad of Umami de schrijfwijze verandert. | Feit voor de code, vermoeden over Gumroad | midden | een echte Gumroad-export bekijken; toets hoofdletters |
| A8 | Studio-order (product studio) telt niet als Pro, getoetst. De live Pro-link gaat naar click-joints-pro met `option=`: als Studio een variant van hetzelfde Gumroad-product is, moet de echte koppeling uit de variant komen, niet uit de productnaam. Het script zegt niet hoe "product" uit een echte order komt. | Vermoeden | midden | Gumroad-product en varianten nakijken |
| A9 | Andere pagina met dezelfde knopnaam (e06, o06), dubbele order (o07), conflict bij zelfde id, gratis code (o08), refund (o09), lege refundstatus (o15), ontbrekende bron (o10): allemaal apart getoetst en correct. Klik en order staan in aparte tellingen. | Feit | hoog | gedaan |
| A10 | Bron die met "dortus-" begint zonder utm_content wordt None (niet VRoid). Klopt zolang utm-door.js altijd utm_content zet; dat gebeurt omdat de VRoid-links er geen hebben. | Feit (utm-door.js gelezen) | midden | blijft gelden zolang de VRoid-links geen eigen utm_content krijgen |
| A11 | Toets 9 toetst alleen de constante tegen zichzelf (tautologie); het echte bewijs voor ways naar ways-pro zit in toets 7 en 10. | Feit | hoog | geen |
| A12 | Correctie in de testlog is eerlijk: met de code zoals hij is, zijn o10, o11, o13 en o14 behouden en onbekend (o15 valt eruit door lege refundstatus), dus 4 is juist; de toetsen 11, 23, 24, 25 leggen elk geval los vast. Dat de code tussen de twee runs niet veranderde, kan ik niet nagaan: de map is nog niet gecommit. | Feit (telling), niet na te gaan (geschiedenis) | hoog / laag | git-geschiedenis bestaat niet |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Alleen de verwachting in toets 28 is aangepast, en die verwachting was aantoonbaar fout geteld. Geen toets afgezwakt. | Feit (telling nagerekend) | hoog | tests niet aanpassen om te slagen |
| B2 | meetpad.py 184 regels, csv's 11 en 17, testlog 44. | Feit | hoog | bestanden onder ~400 regels |
| B3 | Geen mailadressen, namen of winkel-URL's in de map; codes en bronnen zijn fictief (FICTIEFGRATIS, fictief-post). | Feit (grep) | hoog | geen persoonsgegevens |
| B4 | Leest alleen fictief/; geen meters/ of meten/ geopend of beschreven; git status meters/ schoon. | Feit | hoog | geen productiegegevens, niets in meters/ |

## Moet (blokkeert akkoord)
1. A2: order_plek moet utm_content voorrang geven (of bij tegenspraak ONBEKEND geven). Nu wijst hij een verkoop stil aan de verkeerde plek toe als een bezoeker zelf de VRoid-bron meebrengt. Toets erbij.
2. A4: splits "pagina of bron onbekend" (e08, o10, o13) af van "VRoid, plek onbekend" (e07, e10, o11, o14), zodat de VRoid-telling geen kliks en orders zonder pagina bevat. Toets 27 en 28 daarop aanpassen, met een eerlijke regel in de testlog.
3. A5: leeg of onleesbaar bedrag wordt ONBEKEND, niet gratis, en laat het script niet vallen. Toets erbij.

## Kan (mag later)
- A6: toets voor gedeeltelijke korting (blijft behouden betaald).
- A7: toets voor hoofdletters; eventueel bron, medium, campagne en terug kleinschrijven.
- A8: vastleggen hoe "product" uit een echte Gumroad-order komt (variant via option).
- A11: toets 9 weglaten of vervangen door een toets op een echte link.
- A12: de map committen zodat een volgende keurder de geschiedenis kan zien.

## Nakeuring
Zelf gedraaid: `PYTHONIOENCODING=utf-8 python3 meetpad.py` geeft 36 van 36, uitslag 0, meetpad.py nu 206 regels. Lastige gevallen los door order_plek, order_status, klik_plek en tel gehaald.

| Punt | Opgelost | Wat ik zag |
|---|---|---|
| A2 utm_content voorrang | ja | utm_content wordt nu eerst gelezen. Meegebrachte bron dortus-vroid-figure/landing/hero met content ...-menu geeft menu (o16, zelf nagedaan). Zonder content valt hij terug op de campagne (hero). Content van een andere eigen pagina geeft None (o21), vreemde content geeft pagina-onbekend (o20). |
| A4 aparte bak pagina-onbekend | ja | Nieuwe waarde pagina-onbekend voor klik zonder pagina (e08), order zonder bron (o10), externe bron zonder knopspoor (o13), hoofdletters (o19), vreemde content (o20). "onbekend" betekent alleen nog VRoid-pagina, plek onbekend. Telling: kliks 2 en 1 apart, orders 2 en 4 apart. |
| A5 bedrag leeg of onleesbaar | ja | Leeg, spatie, "abc" en "19.00" geven nu onbekend, geen gratis en geen crash (o17). 0 blijft gratis. |

Testlog: de nieuwe verwachtingen (toets 15, 23, 24, 33 tot 35) volgen de gevraagde splitsing. De tweede getalcorrectie (onder 1 naar 2 door o18, knop onder via utm_content) klopt met de data; geen toets versoepeld.

Kan (niet blokkerend): een negatief bedrag geeft nu "gratis", beter onbekend of terug. De sleutel niet_geteld_vroid telt ook orders met pagina-onbekend mee; naam of uitsplitsing kan scherper.

Akkoord na nakeuring: ja
