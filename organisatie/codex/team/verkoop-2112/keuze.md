# PRO-2112-C keuzehulp: controles (21 dec 2026)

Bestand: `organisatie/codex/team/verkoop-2112/keuze.html`. Los intern voorbeeld, Engels, één zelfstandig HTML-bestand, inline stijl, geen scripts. Niet geplaatst, niets live gezet.

## Links (curl -sI, 21 dec)

| Knop | URL | HTTP | Voorselectie Gumroad | Herkomst |
|---|---|---|---|---|
| Free | https://extensions.blender.org/add-ons/click-joints/?utm_source=dortus-free-kit | 200 | n.v.t. | live op dortus.com/avatar/free-kit/ (naar-gratis) |
| Docs Place | https://dortus.com/click-joints/docs/#place | 200 | n.v.t. | eigen site, anker `place` bestaat in de live docs; geen utm (intern) |
| Pro Personal $19 | https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=dortus-free-kit&utm_medium=free-kit&utm_campaign=gratis-kit-d&option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D | 200 | Personal (optie-id 1mHrvgaPRTHFGYM4QWZSCA== = "Personal" in de live productdata) | uit kit-opties.patch (regel 18); live free-kit heeft dezelfde link nog zonder option |
| Docs Figure from rig | https://dortus.com/click-joints/docs/#from-rig | 200 | n.v.t. | eigen site, anker `from-rig` bestaat; geen utm |
| Studio $49 | https://duinhouwer8.gumroad.com/l/click-joints-pro?option=Lzd8uGgbNKd3Wcu8rV1RBQ%3D%3D&utm_source=dortus-free-kit&utm_medium=free-kit&utm_campaign=gratis-kit-d&utm_content=studio | 200 | Studio (optie-id Lzd8uGgbNKd3Wcu8rV1RBQ== = "Studio (commercial licence, up to 5 people)") | live op dortus.com/avatar/free-kit/ (koop-gumroad-studio) en in kit-studio.patch |

Voorselectie nagekeken met dezelfde regel als `toets_licentiekeuze.py` (optie-id tegen `props.product.options` van de live Gumroad-pagina). Live opties: Personal (+0), Studio (+3000 cent), Supporter (quantity_left 0, niet te kiezen).

Let op meting: de Personal- en Studio-link hebben dezelfde utm als de free-kit-pagina. Komt deze keuzehulp ooit naar buiten, dan eerst een eigen `utm_content` (bijvoorbeeld `keuzehulp-personal`, `keuzehulp-studio`) geven; dat is nu bewust niet gedaan omdat de opdracht alleen bestaande links toestaat.

## Beweringen en bron-zin

| Bewering in keuze.html | Bron-zin (live, 21 dec) |
|---|---|
| Free places ball and pin joints one at a time, with the bend range in degrees | free-kit: "Click Joints for Blender places ball and pin joints one at a time, with the bend range in degrees." docs: "Free places one joint at a time." |
| You put the 3D cursor on a joint and place it yourself | docs: "Put the 3D cursor on a joint and click the body part." en "Each button places a hinge at the 3D cursor" |
| This is what made the kit you downloaded | free-kit: "the hinges with end stops and Figure from rig (the whole figure in one click) that made this kit" |
| Figure from rig reads the skeleton and places the main joints with one button; ball joints shoulders and neck, hips ball or hinge, hinges with end stop elbows and knees | docs: "Click Joints Pro reads it and places the main joints for you" en "Reads the rig and places a joint on each main bone: ball joints at the shoulders and neck, at the hips a ball joint or a hinge that swings the leg forward when no ball fits, hinges with an end stop at the elbows and knees." |
| A joint that doesn't fit is skipped, Pro tells you which one and why, you place that one by hand | free-kit: "every avatar is different: a joint that doesn't fit is skipped, and Pro tells you why"; docs: "(it tells you which ones to place by hand)" en "Joints it cannot place are listed in the message after Skipped: with the reason." |
| VRoid, Mixamo or VRChat avatar | click-joints: "cuts your VRoid, VRChat or Mixamo character into parts" |
| No Blender experience needed | click-joints: "No Blender experience needed." (CLAUDE.md staat het toe) |
| For your own figures and prints | free-kit: "for your own figures and prints." |
| 14-day money back guarantee on Gumroad | click-joints: "$19 once, 14-day money back guarantee on Gumroad." |
| Studio: same download, commercial licence, sell figures, prints and STLs, also on commission | free-kit: "the same download with a commercial licence: sell the figures, prints and STLs you make, also on commission." |
| Up to 5 people | docs vergelijking: "People Anyone 1 Up to 5"; Gumroad-optienaam "Studio (commercial licence, up to 5 people)" |
| Studio covers our add-on, not your avatar | click-joints: "Studio covers our add-on, not your avatar." |
| Upgrade later for the difference ($30) | docs: "we send you a code to upgrade to Studio for the difference ($30)." click-joints: "Personal to Studio later: $30" |
| Pay once, no subscription. All Pro 1.x updates on Gumroad | click-joints: "Pay once, no subscription. All Pro 1.x updates and a 14-day money back guarantee on Gumroad." |

Bewust weggelaten: aantal geplaatste gewrichten (geen "9 of 9" als belofte), "foutloos", "we printed it", "it clicks". Gratis wordt niet als "mag niet verkopen" neergezet: de docs zeggen bij gratis "GPL code; if you sell, we'd be glad if you chose Studio", daarom spreekt situatie 3 alleen over wat Studio geeft.

`python3 organisatie/controle/check.py` op keuze.html: OK.

## PRO-2112-F: eigen utm_content per link (21 dec)
Voorwaarde uit PRO-2112-C-keuring.md verwerkt: iedere link in keuze.html heeft een eigen utm_content, zodat kliks via de keuzehulp los te tellen zijn van de free-kit-pagina. Bestemming, utm_source, utm_medium, utm_campaign en Gumroad-optie zijn per link ongewijzigd; alleen utm_content is toegevoegd of (Studio) vervangen. Tekst niet veranderd (diff zonder href: gelijk).

| Link | Oud | Nieuw | curl -sI | Optie (live productdata, regel toets_licentiekeuze.py) |
|---|---|---|---|---|
| Free | extensions.blender.org/add-ons/click-joints/?utm_source=dortus-free-kit | idem plus &utm_content=keuze-free | 200 | n.v.t. |
| Place (docs) | dortus.com/click-joints/docs/#place | dortus.com/click-joints/docs/?utm_source=dortus-free-kit&utm_medium=free-kit&utm_campaign=gratis-kit-d&utm_content=keuze-place#place | 200 | n.v.t. |
| Personal | .../l/click-joints-pro?utm_source=dortus-free-kit&utm_medium=free-kit&utm_campaign=gratis-kit-d&option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D | idem plus &utm_content=keuze-personal | 200 | Personal |
| Figure from rig (docs) | dortus.com/click-joints/docs/#from-rig | dortus.com/click-joints/docs/?utm_source=dortus-free-kit&utm_medium=free-kit&utm_campaign=gratis-kit-d&utm_content=keuze-fromrig#from-rig | 200 | n.v.t. |
| Studio | .../l/click-joints-pro?option=Lzd8uGgbNKd3Wcu8rV1RBQ%3D%3D&utm_source=dortus-free-kit&utm_medium=free-kit&utm_campaign=gratis-kit-d&utm_content=studio | idem met utm_content=keuze-studio | 200 | Studio (commercial licence, up to 5 people) |

Controle: per link parse_qs van oud en nieuw vergeleken zonder utm_content: gelijk voor alle vijf. Optie-id opgezocht in props.product.options van de live Gumroad-pagina (curl). De twee docs-links hadden geen utm. Op aanwijzing van de hoofdchat (utm_content zonder utm_source valt in analytics onder direct) hebben ze nu dezelfde utm_source, utm_medium en utm_campaign als Personal en Studio, plus hun eigen utm_content; het anker staat achteraan. Nakeuring nodig voor gebruik buiten de repo.
