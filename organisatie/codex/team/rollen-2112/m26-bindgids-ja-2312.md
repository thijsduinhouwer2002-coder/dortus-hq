# M26: Japanse hulppagina Bone Heat (23 dec 2026)

STATUS: gebouwd, NIET geplaatst. De tekst is van keuring M5, met twee aangepaste stappen: die en de paginadelen hieronder moeten nog gekeurd.
**Adres:** https://dortus.com/ja/click-bind/gids/bone-heat-weighting-failed/
**Bestanden:** `m26-bindgids-ja-2312/index.html` en `m26-bindgids-ja-2312/m26-bindgids-ja.patch` (past op site-HEAD 15daa19).

## Eerst of tegelijk plaatsen
De Engelse pagina (M20) gaf 404 op 23 dec. Onze hreflang wijst er al naar. In de Engelse `<head>` moet dit staan:
```html
<link rel="alternate" hreflang="en" href="https://dortus.com/click-bind/gids/bone-heat-weighting-failed/" />
<link rel="alternate" hreflang="ja" href="https://dortus.com/ja/click-bind/gids/bone-heat-weighting-failed/" />
<link rel="alternate" hreflang="x-default" href="https://dortus.com/click-bind/gids/bone-heat-weighting-failed/" />
```
De oude patch van M3 past niet meer op HEAD (sitemap.xml); M20 moet een nieuwe maken.

## Afwijkingen van de gekeurde tekst, door de proef in 5.3.0 en 4.2.23
| Stap | Proef (GEZIEN) | Wijziging |
|---|---|---|
| 3 normalen | fout bleef bij model A en B; bij C ging de afwijking van 80,6% naar 0,2% | twee zinnen erbij: lost deze fout in onze test niet op, herstelt wel scheve gewichten |
| 4 delen splitsen | A en B: alle delen los gebonden, geen fout meer, ook goed na Ctrl+J | erbij: splitsen kan de fout al oplossen, daarna terug met Ctrl+J |
| 4 voorbeeld "目" | model D met losse ogen gaf geen fout | "目" weggehaald, knopen en kleding blijven |

Stap 1 klopt voor open naden (B), niet voor losse plaatjes (A). De tekst belooft dat ook niet, dus ongewijzigd. Stap 2 (孤立を削除) zat niet in de proef: ongewijzigd, niet bewezen.

## Nieuw en nog niet gekeurd
- Paginabeschrijving, menu, bovenregel, knop, bijschriften, alt-teksten en voettekst.
- Tekening bij stap 4: doorsnede van een arm met knoop, voor en na het splitsen.
- Bestaand beeld `/click-bind/media/hero-960.jpg` bij Click Bind (Engelse woorden in beeld, Japans bijschrift).
- Eén zin met link op `/ja/click-joints/docs/` (blok meldingen) en `/ja/click-joints/vroid/` (onder de vragen).
- Sitemapregel met datum 2026-12-23; op de plaatsdag aanpassen.

## Meetlink
BOOTH 9410457 met `utm_source=ja-gids-bone-heat`, medium `gids`, campagne `click-bind`, content `tekst` of `knop`.

## Getest op eigen kopie
HTML sluit, geen dubbele id's, JSON klopt, alle eigen links en ankers bestaan op de drie pagina's, sitemap is geldig. BOOTH en de bronpagina geven 200, prijs ¥1.500 GEZIEN. Alle andere gekeurde zinnen staan er letterlijk in.
Niet gedaan: in een browser bekeken (breed en telefoon, vooral de tekening) en gelezen door een Japanner.
