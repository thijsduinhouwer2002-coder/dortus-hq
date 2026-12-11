# Trechterpagina's droom eerst, met één link naar Pro (12 dec)

STATUS: GEPLAATST 11 dec avond (hoofdchat): Gumroad yttrsb en uelwya, BOOTH 9318023 en 9296940. Was: GEKEURD (Daan, 11 dec 20:20)

Masterplan stap 1, laatste stuk. Per pagina: opent hij met de droom, en staat er één duidelijke link naar Pro met een eigen utm_source? Bekeken met curl op 11 dec ±21:00 (Gumroad uit de paginadata, BOOTH uit items/<id>.json, beelden bekeken).

## Stand per pagina
| Pagina | Opent met de droom? | Link naar Pro met eigen utm? | Wat moet |
|---|---|---|---|
| Gumroad kitdienst `yttrsb` ("No Blender? Your VRoid avatar as a poseable print") | Beelden ja ("No Blender? We make the kit."). Tekst opent met een lange Japanse alinea, daarna Engels "You made an avatar in VRoid Studio, but you don't use Blender..." | **Nee**: alleen een link naar de gratis kit | droomregel bovenaan, Japans naar onderen, Pro-link erbij |
| Gumroad gratis kit `uelwya` (= free-vroid-figure) | Beeld ja ("Free print kit: a poseable figure"). Tekst opent met feiten ("A free, poseable figure of AvatarSample_D... 30 cm, 10 parts, 9 joints") | Ja: utm_source=gumroad-free (Personal en Studio) | alleen een droomregel bovenaan |
| BOOTH gratis kit 9318023 | Tekst ongeveer ("...3Dプリントできる可動フィギュアにした無料データです"); beeld 1 is Engels ("Free print kit") | Ja: BOOTH Pro 9296907 en Gumroad met utm_source=booth-free | droomregel bovenaan; KAN: Japans beeld 1 |
| BOOTH gratis Click Joints 9296940 | **Nee**: beeld 1 robot "Ball joints in one click", tekst "曲げたい場所をクリックするだけ" | Link naar BOOTH Pro 9296907, zonder utm | nieuw beeld 1, droomregel, Pro-link met utm |
| Printables 1944474 (gratis kit) | Ja, samenvatting en eerste alinea zijn sinds 11 dec de droom (geplaatst.md 11 dec 08:59) | Ja: utm_source=printables-kit | niets |
| Thangs 1677781 (gratis kit) | Ja, "An anime figure on your desk that you can pose." (plaktekst 2026-12-10-printplatforms.md, geplaatst 11 dec 15:52) | Ja, eigen utm per plaktekst | niets |
| MakerWorld | niet geplaatst (regels eisen 3 echte printfoto's) | n.v.t. | niets |

Printables en Thangs geven met curl alleen de Cloudflare-pagina ("Just a moment..."); daar heb ik de geplaatste plaktekst en geplaatst.md gebruikt, niet de live pagina. Hun beelden zijn de kit-d-renders met "Rendered in Blender, not a photo of a print".

## Wat waar komt (de hoofdchat plaatst)

**1. Gumroad kitdienst `yttrsb`**
- Bovenaan de beschrijving, als eerste regel (vet): `Your VRoid avatar as a figure you can pose, without opening Blender.`
- Daarna de bestaande Engelse tekst vanaf "You made an avatar in VRoid Studio...".
- Onderaan, na "Want to try first? ...": `Have Blender and want to do it yourself? Click Joints Pro makes the joints from your avatar's rig in one click: https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=gumroad-kitdienst&utm_medium=kit-service&utm_campaign=pro-link`
- De Japanse alinea naar het eind, onder een kopje `日本語`.
- Beelden: blijven.

**2. Gumroad gratis kit `uelwya`**
- Eerste regel (vet), vóór "A free, poseable figure...": `An anime figure on your desk that you can pose.` (zelfde zin als op Thangs en Cults3D, daar al gekeurd)
- Pro-links: blijven (gumroad-free).

**3. BOOTH gratis kit 9318023**
- Eerste regel van de beschrijving: `机に飾って、好きなポーズに動かせるアニメフィギュア。`
- Pro-links: blijven.
- KAN (later): Japans beeld 1.

**4. BOOTH gratis Click Joints 9296940**
- Beeld 1: `marketing/wachtrij/2026-12-12-gratis-vierkant-ja-1200x1200.jpg` (render, label レンダー; tekst: あなたのアバターを、その手に。 / Click Joints 無料 / 無料：関節を1か所ずつ / Pro：全身をワンクリック). Het huidige robotbeeld naar plek 2 of weg. Blinde test en Daan: zie Keuring.
- Eerste regels van de beschrijving: `あなたのアバターを、ポーズが取れるフィギュアに。無料版は関節を1か所ずつ、リグのあるアバターならPro版が全身の関節をワンクリックで入れます。` daarna de bestaande tekst vanaf "曲げたい場所をクリックするだけ。".
- Pro-link: de bestaande link naar 9296907 krijgt `?utm_source=booth-free-cj` (GOK of BOOTH deze utm laat zien; de Gumroad-link hieronder meet wel). Daarnaast één Gumroad-link, met uitleg ervoor: `海外カード・ドル払いの方：Gumroad（$19） https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=booth-free-cj&utm_medium=free-addon&utm_campaign=pro-link`.

## Keuring
Blinde test beeld 9296940 (Gemini, 2 rondes, 3 BOOTH-concurrenten; uitslag organisatie/blindtest/uitslag/click-joints-gratis-booth-droom-hoofdbeeld-2026-12-11-2006.md): droom 1,0 GESLAAGD, huidig robot 2,0.
Daan: yttrsb 8 akkoord; uelwya 8 akkoord; beeld 9296940 nieuw 8, huidig 5, akkoord; BOOTH 9318023 eerst 7 (zin niet natuurlijk), na nakeuring 8 akkoord; BOOTH 9296940 tekst eerst 7 (dubbel 曲げたい場所, Gumroad-link zonder uitleg), na nakeuring 8 akkoord. Teksten op de kaart zijn de gekeurde versies.
KAN: yttrsb 9 noemen en één utm-bron op de pagina; Japans beeld 1 voor 9318023; op het nieuwe beeld staat geen 3Dプリント en de gewrichten zijn op 300 px klein.
