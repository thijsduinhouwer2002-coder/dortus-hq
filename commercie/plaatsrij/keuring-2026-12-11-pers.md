# Keuring perskit Click Joints en kaart nieuwstips, vr 11 dec 2026, aparte keurder (agent)
Wat ik keurde: site-worktree `scratchpad/site-pers` (nieuw `click-joints/press/index.html`, 6 beelden, zip; diff `sitemap.xml` en footer `click-joints/index.html`), schermbeelden `pers-frames/press-desk.png` en `press-smal.png`, en `commercie/plaatsrij/2026-12-11-pers.md`.
Akkoord: nee (4 moet-punten, alle vier klein om op te lossen)

Gecontroleerd met curl op 11 dec: extensions.blender.org (0.1.9, 886 downloads, gepubliceerd 8 nov, GPL, Make watertight, 8 richtingen, STL/3MF), Gumroad Pro ($19, Studio $49, 1.2.21, tot 5 personen, Mixamo/CATS/Unity, magneetvoet, teststrip 0.10 tot 0.30 mm, getest op AvatarSample_D, MakeHuman, Rigify-metarig), Superhive en itch ($19 en $49), BOOTH (¥3,000 en ¥7,800), Digital Production-artikel (200). Routes: CG Channel (Cloudflare-adres ontsleuteld: news@cgchannel.com, klopt), KAI-YOU (press@kai-you.net, klopt), Mogura (Google-formulier met keuze タレコミ, geen captcha gezien), 3D Printing Industry (info@, klopt), 3Dnatives (contact@ staat op de Duitse contactpagina), VTuber NewsDrop (tips-pagina gelezen). All3DP geeft 403 op curl: editors@ niet zelf gezien. Lokale server: pagina, film, poster, css, js, zip allemaal 200. Zip bevat de 6 beelden. `check.py` op kaart en pagina: OK.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Alle onderdelen van de opdracht zijn er: één alinea, feitenlijst, 6 beelden plus zip, film, contact thijs@dortus.com, link Digital Production met de notitie dat hun prijzen van november zijn. Sitemap en footer-link kloppen (diff 2 regels). | feit | hoog | |
| 2 | Feiten in de tabel kloppen met de winkels (zie boven). | feit (GEZIEN curl) | hoog | |
| 3 | **Heupen op VRoid.** Pagina-alinea en tips 1, 5, 7 en 8 zeggen dat Pro op een VRoid/VRChat-avatar "ball joints at shoulders, hips and neck" zet. De Gumroad-changelog 1.2.15 zegt: VRoid-heupen worden een scharnier dat het been naar voren zwaait, 0 tot 60 graden, niet naar achter of opzij; 1.2.16: past er geen heupgewricht, dan een vlakke naad "glue this joint". Het eigen beeld 3 op de perskit laat het ook zien: "Left hip · Hinge · 0–60°". De pagina spreekt zichzelf dus tegen, en de tips aan VTuber/VRoid-lezers beloven meer dan er gebeurt. | feit | hoog | Gumroad-tekst 1.2.15/1.2.16 en beeld click-joints-pro-bend-ranges-1920.jpg |
| 4 | **Beeld 4 (hinge) zegt "Hinges that click and stop at 115°".** Dat is precies de kop die in november bewust overal is weggehaald (`trechter-2026-11-20.md` moet 2: "Nergens meer 'click hinge' of 'Hinges that click'"; `trechter-KEURING-C.md` regel 57: pro.jpg wordt nergens meer gebruikt). Het beeld staat ook in de zip. De voetregel zegt bovendien "Pro on Gumroad · Blender 4.2 to 5.2" (verouderd: getest tot 5.3, ook op andere winkels). | feit | hoog | grep "Hinges that click" in commercie/ |
| 5 | Tip 4, onderwerpregel "print-in-place joints": onjuist. Click Joints maakt losse delen die je in elkaar zet. **Besluit: weghalen**, de voorgestelde regel "Software news: Blender add-on designs printable joints with measured clearance" gebruiken. | feit | hoog | |
| 6 | Tip 5, "オランダで": **besluit: mag blijven.** Het land is geen persoonsgegeven in de zin van regel 2 (adres, telefoon, bank, mail van personen). Het maakt de opening natuurlijk en verklaart waarom de mail uit het buitenland komt. | oordeel | midden | |
| 7 | VTuber NewsDrop: hun tipspagina zegt dat losse makers taggen op X; mail is voor groepen en bureaus ("if you are under an official representation"). De tip zegt zelf "We are not an agency" en mailt toch. Dat is tegen de route die ze noemen, en ze melden zelf eind december geen antwoord. | feit (GEZIEN curl) | hoog | vtubernewsdrop.com/tips/ |
| 8 | All3DP editors@all3dp.com kon ik niet zelf zien (403). De schrijver zegt het van de contactpagina. | vermoeden | midden | contactpagina in een browser door de hoofdchat |
| 9 | Plekken: 8 op de kaart, maar CGWORLD alleen met telefoonnummer van Thijs en VTuber NewsDrop valt af (punt 7). Zeker blijven er 6. | feit | hoog | |
| 10 | Japans leest natuurlijk en beleefd (御中, 情報提供として失礼いたします, リリース情報のご提供です, ストッパー付きのヒンジ, 肩・股関節・首). KAI-YOU noemt terecht alleen "肩や首のボールジョイント", geen heup. Geen fouten gezien. | feit | midden (geen moedertaalspreker) | Japanse lezer |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Beeld 4 "Hinges that click": beweert dat het klikt. | feit | hoog | regel 5 (nooit beweren dat het klikt) |
| 2 | Heup als kogel op VRoid: belooft meer dan getest. | feit | hoog | regel 5 (beloof niet meer dan getest) |
| 3 | Geen "we printed", geen "not print tested", geen v1.3-functies, AI alleen als soort model van de klant (Meshy/Tripo), geen AI in titels. "how well a joint clicks depends on the printer" beweert niet dat het klikt: mag. "All images are Blender renders and screenshots, not photos of prints": goed. | feit | hoog | regel 5 |
| 4 | Geen persoonsgegevens; telefoon CGWORLD "staat bij Thijs". check.py OK. | feit | hoog | regel 2 |
| 5 | Formulieren met captcha overgeslagen (3DPrint.com, CGPress), geen betaalde vermelding, geen geld. | feit | hoog | opdracht, regel 1 |
| 6 | Cijfers met GEZIEN/DERDEN/GOK in de kaart: ja. Elke link heeft eigen utm_source=pers-<plek>. | feit | hoog | meten |
| 7 | Herkomst van de robot in beeld 2: niet nagegaan; waarschijnlijk een CC0-figuur uit de studio (LEESMIJ studio), het beeld is een bestaand winkelbeeld. | vermoeden | laag | regel 5 (geen AI-beelden) |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Bovenaan de pagina staat alleen tekst; een redacteur ziet pas na een scherm scrollen een beeld. | Het mannequin-beeld of de film rechts naast of direct onder de alinea. | klein |
| 2 | De filmposter is een close-up van een arm met groene ring: zegt weinig zonder af te spelen. | Poster = het mannequin in de trap-pose (beeld 1). | klein |
| 3 | "High resolution" is 1600x900 tot 1920x1080, mannequin 43 KB. Voor web prima, voor druk (CGWORLD maandblad) mager. | Als ze bestaan: 2560 of 3840 breed renders van de mannequin. | midden |
| 4 | Op smal scherm loopt de tekst rechts weg; volgens de opdracht een fout van headless Edge (ook bij docs). Niet zelf in een echte telefoon gezien. | Even met de mobiele weergave van een echte browser kijken voor live. | klein |
| 5 | Beeld 3 noemt "Click Joints Pro 1.2.16" en "VRoid rigs carry no bend limits": eerlijk als schermbeeld, maar oud versienummer naast 1.2.21. | Mag blijven; later vervangen. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 8 | Rustig, duidelijk, feitentabel en download-alles zoals een goede perskit (vergelijkbaar met presskit()-pagina's van indie-makers). Min: geen beeld boven de vouw. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Als redacteur heb ik alles in één pagina: wat, prijs, waar, beelden, film, contact. |
| Zou Thijs er trots op zijn? | 7 | Niet zolang beeld 4 "click" zegt en de heup-belofte de eigen schermafbeelding tegenspreekt. Na moet 1 en 2: 8. |

## Moet (blokkeert akkoord)
1. **Beeld 4 (click-joints-pro-hinge-1600.jpg) weg** van de pagina en uit de zip, of vervangen door een hinge-beeld zonder "click" in de kop. Tekst "download all six" dan aanpassen (vijf, of een ander zesde beeld).
2. **Heupen op VRoid eerlijk maken** in de pagina-alinea en in tips 1, 5, 7 en 8. Bijvoorbeeld: "hinges with an end stop at elbows and knees, ball joints at shoulders and neck" (heup weglaten), of "...and at the hips (on VRoid avatars a hinge that swings the leg forward)". Japans: "肩と首にボールジョイント" of "股関節（VRoidでは前に振るヒンジ）".
3. **Tip 4: "print-in-place" uit de onderwerpregel**; de voorgestelde regel gebruiken.
4. **VTuber NewsDrop niet mailen.** Hun route voor losse makers is een tag op X; dat valt onder Roep/hoofdchat, of de plek gaat naar "nu niet". Daarmee zijn er 6 zekere plekken plus CGWORLD (alleen met telefoon van Thijs): vul aan tot 8 met een plek die een open route heeft, of de hoofdchat besluit bewust met minder te gaan.

## Kan (mag later)
- Beeld of film boven de vouw; filmposter = mannequin in pose.
- Grotere renders (2560+) voor druk.
- All3DP-adres door de hoofdchat in een browser laten zien voor versturen.
- Beeld 3 later vervangen door een schermbeeld van 1.2.21.
- Na de moet-punten: alleen die punten nakeuren (één nakeuring).

## Nakeuring (alleen de 4 moet-punten), vr 11 dec 2026, dezelfde keurder
Akkoord: ja

| # | Moet | Uitslag | Bewijs |
|---|---|---|---|
| 1 | Hinge-beeld met "click" | opgelost | click-joints-pro-hinge-1600.jpg staat niet meer in de map, de pagina of de zip. De zip heeft 6 beelden; het nieuwe click-joints-arm-joint-1920.jpg (stilstaand beeld uit de film, met Read bekeken: houten arm met groene ring, geen tekst) geeft 200 op de lokale server. "clicks" staat alleen nog in "how well a joint clicks depends on the printer": mag. |
| 2 | Heupen op VRoid | opgelost | De pagina-alinea en tips 1, 4, 5, 7 en 8 zeggen nu "ball joints at shoulders and neck and a joint at each hip" / 肩と首にボールジョイント、股関節にも関節. Dat klopt voor zowel een kogel (Mixamo, Rigify) als het scharnier op VRoid. De alt-tekst van figure-from-rig noemt alleen nog kogels in de schouders. KAI-YOU noemt de heup niet. |
| 3 | print-in-place in tip 4 | opgelost | Onderwerp is nu "Software news: Blender add-on designs printable joints with measured clearance". |
| 4 | VTuber NewsDrop | opgelost | Staat bij "nu niet", met de reden. Nieuwe plek 7 is AWN (editor@awn.com), 8 plekken. Tip AWN gelezen: droom eerst, geen v1.3, geen klik-belofte, eigen utm_source=pers-awn. |

check.py op de kaart: OK. Kan-punten film boven de feiten en mannequin als poster: gedaan.

Kan (niet blokkerend): awn.com/contact geeft mij 403 op curl, dus editor@awn.com heb ik niet zelf gezien (net als All3DP). De hoofdchat kijkt beide adressen voor het versturen na in de browser.

### Aanvulling nakeuring: gelijkgetrokken met site-commit fb1e844
Akkoord blijft: ja.
- De alinea noemt VRChat niet meer los. In de feitenrij Pro staat nu "VRChat avatars when they use CATS or Unity humanoid bone names", gelijk aan dortus.com/click-joints live (curl 11 dec). Klopt.
- Nieuwe feitenrij "Fit test strip": gratis STL. Live heeft `id="fit-test"` en `/click-joints/fit-test-strip.stl` (curl). De link `/click-joints/#fit-test` op de perskit werkt dus. Klopt.
- Tip 1 noemt VRChat niet meer. Tips 5 en 6 zeggen VRoidアバター（VRChatで使っているものも）: dat is een VRoid-avatar, die getest is (AvatarSample_D), dus mag. Kan: zet een VRChat-avatar die naar CATS- of Unity-namen is omgezet niet als "getest" in een volgende tekst, tenzij hij echt getest is.
- check.py op de kaart: OK.
