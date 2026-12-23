# Keuring M56, perskit, wo 23 dec 2026 (aparte keurder)
**Uitslag: GOEDGEKEURD MET VERBETERINGEN.** Gebruik `keuring-m56.patch`, niet die van M56. Past op de nieuwste HEAD `63cd2e7` (M55 staat daar al in), nagekeken op een verse kopie.

Plaatsen: `git -c core.autocrlf=false apply keuring-m56.patch`, daarna `git add click-joints/press sitemap.xml`. Let op: er zijn vijf **nieuwe** beelden in `click-joints/press/`; zonder `git add` blijven die achter en is de pagina stuk.

## Wat ik veranderde
| Punt | M56 | Nu |
|---|---|---|
| Click Bind, testuitslag | "raised arm and bent knee followed the rig" | alleen de arm; bij de knie op 80 graden de grens erbij (zin uit keuring M55) |
| Click Bind, grenzen | "a shoe still tore" | dij plat boven de knie, schoen uitgerekt, en het rapport vangt niet elke knik |
| Click Bind, 50 woorden | "reports what still needs work" (te veel beloofd) | "shows which vertices still have no weight", met knieën en schoenen genoemd; precies 50 woorden |
| Vijf beelden | oude stijl of kaal: sleep-de-buiging, gratis naast Pro, grijze pop, VRoid in vlakke kleuren, drie T-poses | vijf uit de nieuwe reeks, overgenomen van onze live Gumroad-pagina's |
| Btw-zin | "Prices exclude tax", ook voor BOOTH | alleen dollarprijzen; voor BOOTH is dat niet nagekeken |
| Zip | 1,1 MB | 1,4 MB, tien beelden en `captions.txt` |

## Nagekeken en goed (GEZIEN)
- **Prijzen en versies, met curl:** Pro $19, Studio $49, Click Bind $14.99, bundel $27, BOOTH ¥3,000 en ¥1,500, Pro 1.2.30, Click Bind 0.2.3, teruggave 14 en 30 dagen. BOOTH stuurt voor Studio naar Gumroad.
- **Testcijfers:** 9, 8 en 7 joints, de twee ellebogen, 135, 130 en 20 graden, 0,5 mm en 25,152 staan zo in onze docs of winkels.
- **Beelden:** alle tien bekeken. Negen dragen "3D render" in beeld en onderschrift, een zegt "Stills from a Blender recording". Geen namen, paden of EXIF in de zip.
- **Browser, 1280 en 375 px:** niets steekt uit, geen kapot beeld, geen foutmelding. Alle vijf kopieerknoppen aangeklikt: het klembord bevat exact de tekst.
- **Kerstprijs:** om 06:58:30 NL op 27 dec staat er $13.30, vanaf 06:59 NL $19 zonder kerstregel. Ook een open tab springt om.
- **Gratis Pro voor een review:** blijft, vraagt geen gunstige review. Niets over hoe wij iets maken en ook niet het tegendeel.
- HTML sluit, interne links en ankers bestaan, alles LF.

## Niet nagekeken
- **1,309 downloads en 0.1.14:** regel 19, niet zelf opgevraagd. Ons scorebord gaf vanochtend 1.308 en versie 0.1.14; 1.309 komt van twee andere rollen.
- **Superhive:** niet opgevraagd, M56 kreeg 403. Er staat geen prijs bij.
- **Digital Production:** niet geopend, hun robots.txt sluit onze agents uit. Titel en datum stonden al live.
- Persoonsgegevens met `check.py`: draait niet op deze sitekopie. Zelf gelezen: alleen het gewone contactadres.

## Voor de hoofdchat
- De oude persbeelden blijven op de server, zodat links van anderen werken.
- `ja/avatar/free-kit` noemt Studio "$49, ongeveer ¥7,800, op Gumroad". Dat is een omrekening, geen BOOTH-prijs; mag blijven.

## Correctiemail aan MoguLive (klopt: hun artikel noemt Studio 7,800円, zoals onze oude perskit)
Adres staat bij Thijs. Onderwerp: Click Joints Pro: Studio price correction

> Thank you for your article about Click Joints Pro. Our press kit was wrong about one price: Studio is not sold on BOOTH. It costs $49 on Gumroad, not ¥7,800. Personal is ¥3,000 on BOOTH. Could you correct the Studio price? Sorry for the mistake.
>
> Thijs, Dortus
