# Keuring affiliate-mail D1 (Joseph Willis), 8 dec 2026, Lotte
Wat ik keurde: commercie/outreach/affiliate-knipper-2026-12-08-d.md (#1202). Eerste keuring.
Akkoord: nee (één moet-punt, klein)

## Deel A: klopt het?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Video bestaat: oEmbed van YouTube geeft titel "Top 5 Ways to Add Magnets to Your 3D Prints!", maker Joseph Willis, @madebyjgwillis | feit (DERDEN, https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=GQszYeUeMe4&format=json) | hoog | |
| 2 | Weergaven (97.168) en 58K abonnees niet door mij gezien: YouTube geeft curl een captcha | niet gecontroleerd | | staat niet in de mail, dus geen blokkade |
| 3 | Knipper live (curl, GEZIEN): STL, 3MF, OBJ, speling, pengaten aan beide kanten, pennen als eigen STL, "nothing is uploaded". Klopt met de mail | feit | hoog | |
| 4 | Split Pro live (curl, GEZIEN): $19, "Holes for disc magnets", "two per cut where they fit", "biggest flat face", "print two small parts first". Klopt met de mail | feit | hoog | |
| 5 | **Onderwerp belooft te veel:** "a free splitter that places the magnet holes on every cut". De gratis knipper maakt pengaten; magneetgaten zijn Split Pro ($19). De mail zegt dat zelf ("The paid upgrade ... does the magnet part"), dus onderwerp en tekst spreken elkaar tegen en het voelt als lokken | feit | hoog | |
| 6 | jgwillis.com ("Get in Touch", StreamSolid) en streamsolid.com kon ik niet lezen: Vercel-controle (403). Dat het adres openbaar en zakelijk is en dat StreamSolid een webapp voor printbare onderdelen is, heb ik dus NIET gezien | niet gecontroleerd | | hoofdchat kijkt voor versturen op jgwillis.com |
| 7 | 30% op de affiliatepagina niet zichtbaar met curl (pagina bouwt zich met script op); in A, B en C wel zo gebruikt | niet gecontroleerd | midden | |
| 8 | Niet eerder gemaild: grep op Willis en jgwillis in de hele repo: alleen de afvallijst bundel-2026-11-30-codes.md en dit bestand; niet in commercie/geplaatst.md (GEZIEN). Gmail mag ik niet lezen | feit | hoog | hoofdchat checkt verzonden mail |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen adres in de repo, [CODE] als plekhouder | feit | hoog | persoonsgegevens |
| 2 | Eigen utm_source=mail-jgwillis op de knipperlink | feit | hoog | meten |
| 3 | Geen bewering dat wij printten of dat het klikt; "print two small parts first and check that a magnet fits" is eerlijk; vraagt om te melden dat het gratis was | feit | hoog | eerlijk |
| 4 | Onderwerp (A5) belooft meer dan het gratis product doet | feit | hoog | eerlijk |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Echt persoonlijk? | 8 | Noemt zijn eigen video met link, zijn eigen webtool, en legt uit waarom juist Split Pro (magneten) bij hem past. Geen sjabloon |
| Zou hij reageren? | 7 | Past redelijk: zijn video gaat over magneten, maar zijn werk is vooral praktische prints en printerkasten, minder grote modellen die in delen moeten. Het onderwerp ondermijnt het vertrouwen bij de eerste blik |
| Zou Thijs trots zijn? | 7 | Na de onderwerpfix 8 |

Oordeel over de keuze: in november terecht afgevallen voor figuren (Click Joints); voor Split Pro is de magneetvideo een echte haak. Akkoord met hem als ontvanger.

## Moet
1. Onderwerp: geen magneetgaten aan "free" koppelen. Bijvoorbeeld: `Your magnets video, and a splitter that puts magnet holes on every cut` of `Your magnets video: magnet holes on every cut of a split model`.

## Voor de hoofdchat, bij versturen
- Op jgwillis.com zelf nakijken dat het adres in "Get in Touch" staat en zakelijk is, en dat StreamSolid daar als webtool staat. Klopt dat niet: zin over StreamSolid schrappen.
- In de verzonden mail zoeken op zijn naam voor versturen.

## Kan
- "is still one of the clearest videos on the topic" is een compliment zonder inhoud. Sterker: noem één ding uit de video (welke manier hij het beste vond) als de Verspreider dat kan zien.
