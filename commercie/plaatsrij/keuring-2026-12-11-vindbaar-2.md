# Keuring vindbaar 2 Click Joints, vr 11 dec 2026, aparte keurder (agent)
Wat ik keurde: `commercie/vindbaar/posities-2026-12-11.md` en `commercie/plaatsrij/2026-12-11-vindbaar-2.md` (werkboom, niet gecommit).
Bronnen: zoekers uit `meters/zoekplek.py` (vr 11 dec rond 08:30 NL, GEZIEN), curl op https://thijs-dortus.itch.io/click-joints-pro , https://superhivemarket.com/products/click-joints-pro , https://booth.pm/ja/items/9296907.json , https://gumroad.com/help/article/79-gumroad-discover , en de keuring van 10 dec (`keuring-2026-12-10-vindbaar-winkels.md`).
Akkoord: **ja**

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Plekken nagemeten, gelijk aan de tabel: itch "vroid figure" Pro 1 van 54, "poseable figure blender" Pro 1 van 12, "ball joint blender" gratis 1 en Pro 2, "vrchat avatar 3d print" niet (54). Superhive "vroid figure" Pro 1 van 47, "poseable figure blender" Pro 4 van 4, "vrchat avatar 3d print" niet (21), "vrchat" niet (47), "vrchat avatar" niet (46), "mixamo" niet (48), "mixamo 3d print" Pro 38 (kaart: 39). BOOTH "VRChat avatar 3D print" Pro 26 van 60, "poseable figure blender" niet (8), "ball joint Blender" gratis 2, Pro 3 van 5, "VRoid figure" kit 42, Pro 43 van 47 (kaart: Pro 42, kit 43, kleine schuif). extensions "vroid figure" 0, "ball joint blender" gratis 1 van 1. | feit | hoog | |
| A2 | Live teksten kloppen. itch titel `Click Joints Pro: Turn VRoid and VRChat Characters into 3D Print Action Figures with Ball Joints (Blender Add-on)` en korte tekst (og:description) `Your own VRoid, VRChat or Mixamo character as a poseable action figure, with ball joints and hinges to 3D print` (111). Tags 10: geen "avatar". "avatar" staat alleen in de beschrijving. Superhive titel met VRChat en Mixamo, tags `vrchat-avatar` en `mixamo` live. BOOTH: "poseable" 0 keer, 「Blender addon」 en 「球体関節」 in de beschrijving. | feit | hoog | |
| A3 | De aanname achter voorstel 1 klopt: itch zoekt niet in de beschrijving ("AvatarSample" staat er wel in, geeft ons niet), wel in titel, korte tekst en tags ("vroid hinges" en "vrchat hinges" Pro 1, "hinges" staat alleen in de korte tekst). "avatar" in de korte tekst zetten is dus de juiste hefboom (tags zitten vol, 10 van 10). | feit | hoog | nameten na plaatsen |
| A4 | De aanname achter voorstel 3 klopt: BOOTH zoekt in de beschrijving. "CATS Unity Humanoid" (alleen in de beschrijving) vindt Pro, net als "Fit test strip", "Make figurine" en "Rig in Joints out". Op "poseable figure blender" zijn er maar 8 uitslagen, dus met de Engelse regel staan we vrijwel zeker op pagina 1 (de plek zelf blijft GOK). | feit, plek vermoeden | hoog | nameten na plaatsen |
| A5 | Superhive-conclusie is als GOK gemerkt en eerlijk. Extra bewijs: ook op pagina 3 en 4 van "vrchat" en "mixamo" staat Pro niet (curl GEZIEN), terwijl de titel beide woorden heeft. Andere uitleg die de kaart niet noemt: Superhive rangschikt bij veel uitslagen misschien op verkoop of populariteit, niet op titel. Met ±95 uitslagen en Pro nergens is achterlopende index wel de beste gok. | feit, oorzaak vermoeden | midden | meting zo 13 dec (staat op de kaart) |
| A6 | Gumroad Discover: de drempel van $100 saldo uit echte verkopen staat letterlijk op de DERDEN-link (curl GEZIEN). | feit | hoog | |
| A7 | extensions: "figure" staat in de eerste zin van de gekeurde kaart van 10 dec (`articulated, poseable figure`), de redenering over "alle woorden" klopt met 0 uitslagen op "vroid figure". | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Lengtes (python): itch nieuw 119 van 120, oud 111, BOOTH Engelse regel 149. Zoals op de kaart. | feit | hoog | winkelregels |
| B2 | Geen "in 3 clicks" bij Mixamo of VRChat. Geen heupkogel bij VRoid (alleen "ball joints and hinges", geen plek per gewricht). De Engelse BOOTH-regel belooft niets wat de Japanse regels erboven niet al zeggen; de schaalregel voor Mixamo/VRChat-FBX staat er direct onder in het Japans. "No Blender experience needed" mag (Thijs). | feit | hoog | keuring 10 dec moet 1 tot 3 |
| B3 | Geen v1.3-functies, geen nepcijfers, niet gezegd dat wij printten of dat het klikt, geen AI in titels, geen gedachtestreepjes, plekcijfers met GEZIEN/GOK, Discover met DERDEN-link. `check.py` op beide bestanden: OK. | feit | hoog | harde regels 2, 5, 8 |
| B4 | Methoderegel in `posities-2026-12-11.md` klopt niet: "Superhive tot 4 pagina's van 24". `zoek_superhive` leest 2 pagina's (top 48); de n in de tabel (47, 46, 48) past daar ook bij. Intern bestand, geen klanttekst. | feit | hoog | eerlijk meten |

## Deel C: zou een koper het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | itch korte tekst: "Your VRoid or VRChat avatar as a poseable action figure" spreekt de VRChat-gebruiker in zijn eigen woord aan; goed. Het staartje "also for Mixamo characters" is zakelijk, maar nodig om Mixamo in de korte tekst te houden. | prima zo | |
| C2 | BOOTH Engelse regel is een functiezin, geen droom. De Japanse opening begint wel met de droom (自分のキャラクターが、好きなポーズで机の上に). | bijv. `English: your VRoid or VRChat avatar, standing on your desk in any pose, as a poseable 3D print figure with ball joints and hinges. A Blender addon; no Blender experience needed.` (nog lengte en "poseable" houden) | klein |
| C3 | Superhive twee dagen niets doen is de goede keuze: alle tekst staat live, nog een wijziging maakt de meting alleen troebel. Gumroad niets voorstellen is eerlijk. | | |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Top, op het niveau van de beste in de winkel? | 8 | Pose to Print (https://superhivemarket.com/products/pose-to-print) opent met de wens in één zin; de itch-tekst doet dat nu ook, in het woord van de koper ("avatar"). |
| Zou ik het kopen of bekijken op basis hiervan? | 8 | Als VRChat-gebruiker die "vrchat avatar 3d print" typt, vind ik het straks en lees ik meteen dat het over mijn avatar gaat. |
| Zou Thijs er trots op zijn? | 8 | Kleine, gemeten wijzigingen met terugval en nameting, geen papier. |

## Moet (blokkeert) / Kan (mag later)
**Moet:** geen.

**Kan**
- B4: in `posities-2026-12-11.md` "Superhive tot 4 pagina's van 24" vervangen door "Superhive tot 2 pagina's van 24 (48)".
- A5: bij de Superhive-GOK ook de andere uitleg noemen (rangschikking op verkoop bij veel uitslagen), en "dus" weghalen; het blijft een gok.
- C2: de Engelse BOOTH-regel met de droom openen ("standing on your desk in any pose").
- BOOTH "VRoid figure" (43 van 47): kit en Pro wisselen per meting van plek; de ♡-gok van 10 dec blijft ongetoetst. Niet nu.
