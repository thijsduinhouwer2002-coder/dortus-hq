# Claims-scan Click Joints Pro (rol 2 Kooproute, 21 dec 14:09)

Vraag: welke zinnen op dortus.com beloven meer dan de docs? Maatstaf is https://dortus.com/click-joints/docs/#from-rig: "Reads the rig and places a joint on each main bone" en "Joints it cannot place are listed in the message after Skipped: with the reason." Daarnaast de gemeten uitslag (docs #resultaten): VRoid 9 van 9, Mixamo-testfiguur 7 van 9 (beide heupen overgeslagen). Dus: Pro doet één klik, maar niet gegarandeerd elk gewricht.

Werkwijze: grep op dortus-site (39 pagina's die naar click-joints-pro of koop-gumroad-pro linken) op whole figure, every joint, all joints, one click, one button, nine joints en vertalingen. Regelnummers gelden voor de stand van dortus-site op 21 dec 14:00 (na f3d73f8, from-blender live). Zinnen die al een beperking noemen ("Results vary", "A skipped joint tells you why", "9 of 9 joints" als meetuitslag bij een render) staan hier niet.

Lijn voor de voorstellen (zelfde als de from-blender-kop): de droom blijft (één klik, je eigen figuur), "whole figure" en "every" gaan eruit, waar ruimte is komt "Results vary by model".

## A. Dicht bij de koopknop (eerst doen)

| URL, regel | Letterlijk | Waarom te veel | Voorstel |
|---|---|---|---|
| /click-joints/ r115 (hero, direct boven de koopknoppen) | "Pro does the whole figure in one click." | Belooft het hele figuur; docs zeggen elk hoofdbot, met overslaan. Mixamo-test 7 van 9. | "Pro reads your character's rig and places the joints in one click. Results vary by model." **(patch klaar: claims-hero.patch)** |
| /click-joints/ r228 (Pro-kolom prijstabel) | "Figure from rig: the whole figure in one click" | Zelfde belofte, als eigenschap van wat je koopt. | "Figure from rig: joints from your rig in one click" |
| /click-joints/ r207 (kop prijstabel) | "Pro does the whole figure from its rig." | Idem, zonder klik. | "Pro places the joints from its rig." |
| / (home) r124 (Pro-kolom prijstabel) | "Figure from rig: the whole figure in one click, end stops from your rig" | Idem. | "Figure from rig: joints from your rig in one click, end stops from your rig" |
| / (home) r102 | "Pro does the whole figure from its rig." | Idem. | "Pro places the joints from its rig." |
| /click-joints/docs/ r156 (vergelijking, met koopknop) | "Pro does your whole rigged figure in one click (Mixamo, VRoid, Rigify and more)" | Spreekt de eigen docs tegen (Skipped:). | "Pro places the joints on your rigged figure in one click (Mixamo, VRoid, Rigify and more)" |
| /click-joints/docs/ r205 | "Do it all in one click with Click Joints Pro, $19" | "all" zonder beperking. | "Place the joints from your rig in one click with Click Joints Pro, $19" |
| /click-joints/docs/ r583 (tabel) | "Figure from rig: the whole figure in one click" | Idem. | "Figure from rig: joints from your rig in one click" |
| /click-joints/vroid/ r193 | "Pro ($19) does your whole VRoid character from its skeleton in one click." | Idem; VRoid-test was wel 9 van 9, maar één avatar. | "Pro ($19) places the joints from your VRoid skeleton in one click." |
| /tools/joint/ r156 | "Click Joints Pro for Blender does a whole figure in one click: hips, knees, shoulders and elbows" | Noemt heupen vast; juist de heupen werden bij Mixamo overgeslagen. | "Click Joints Pro for Blender places joints from your rig in one click, at the hips, knees, shoulders and elbows where they fit" |
| /yt/ r41 en /tt/ r35 (landingspagina's van filmpjes) | "press one button, and Click Joints Pro cuts it into printable parts with a joint at every shoulder, elbow, hip, knee and neck." | "every" plus vaste lijst als belofte. Let op: yt/index.html heeft ongecommitte wijzigingen van een ander, niet aanraken tot die binnen zijn. | "press one button, and Click Joints Pro cuts it into printable parts with joints at the shoulders, elbows, hips, knees and neck where they fit." |

## B. Gidsen en pers (minder verkeer, wel vindbaar)

| URL, regel | Letterlijk | Waarom te veel | Voorstel |
|---|---|---|---|
| /click-joints/ r159 (bijschrift beeld) | "Pro in Blender 5.3: nine joints from one button." | Leest als vast aantal. Klopt voor dit figuur. | "Pro in Blender 5.3: nine joints on this figure, from one button." |
| /click-joints/gids/hinge-joint-3d-print-blender/ r139 tot 140 | "A whole figure at once" / "Figure from rig ... places every joint in one go" | "every" zonder skip. | Kop "Your rigged figure at once"; "places the joints in one go. Results vary by model." |
| /click-joints/gids/print-in-place-joints/ r137 | "one button reads your armature and puts a hinge at every elbow and knee" | "every". | "one button reads your armature and puts hinges at the elbows and knees" |
| /click-joints/gids/articulated-figure-3d-print-blender/ r69 (h1) | "every joint from your rig" | Kop belooft elk gewricht. | "the joints from your rig" |
| /click-joints/docs/ r176 | "Every main joint is placed at once" | Zonder de skip-zin die r491 wel heeft. | "Every main joint it can fit is placed at once" |
| /avatar/vroid-figure/ r88 en r229 (FAQ, ook in JSON-LD) | "places all the main joints in one click" | "all". | "places the main joints in one click. Results vary by model." |
| /click-joints/press/ r64 tot 65, r107, r129 | "turns the whole figure into printable parts in one click" / "the whole figure in one click" / "Pro: the whole figure." | Pers neemt dit letterlijk over. press/index.html heeft ongecommitte wijzigingen van een ander. | "turns it into printable parts in one click" / "joints from the rig in one click" / "Pro: joints from the rig." |

Niet te veel, laten staan: /click-joints/vroid/ r82 en r204 en /click-joints/gids/mixamo-character-3d-print/ r86 en r224 ("places the main joints in one click"; daar staat de 7 van 9 vlakbij). Home r161 en /click-joints/ r101 ("every joint gets a type and a bend range") beschrijven wat er in het filmpje gebeurt.

## C. Vertalingen (zelfde belofte, meeste in meta description en og:description, dus ook in Google)

| URL, regels | Letterlijk | Voorstel |
|---|---|---|
| /click-joints/de/ r9, 24, 46, 67, 112, 133 | "Pro baut die ganze Figur mit einem Klick" | "Pro setzt die Gelenke aus deinem Rig mit einem Klick" |
| /click-joints/es/ r9, 24, 46, 67, 112, 133 | "Pro hace la figura entera con un clic" | "Pro coloca las articulaciones desde tu esqueleto con un clic" |
| /click-joints/fr/ r9, 24, 46, 67, 133 | "Pro fait la figurine entière en un clic" | "Pro place les articulations depuis ton squelette en un clic" |
| /click-joints/pt/ r9, 24, 46, 67, 133 | "o Pro faz o boneco inteiro com um clique" | "o Pro coloca as juntas a partir do rig com um clique" |
| /click-joints/id/ r9, 24, 46, 67, 133 | "Pro membuat figure utuh dengan satu klik" | "Pro memasang sendi dari rig dengan satu klik" |
| /zh-hans/avatar/ r105, /zh-hant/avatar/ r105 | "一键完成整个角色" / "一鍵完成整個角色" | "一键放好骨架上的关节" / "一鍵放好骨架上的關節" |
| /ko/avatar/ r106 | "캐릭터 전체를 한 번의 클릭" | "스켈레톤에서 관절을 한 번의 클릭으로" |

Vertalingen laten nakijken door iemand die de taal leest; de voorstellen zijn een richting.

## Patch (versie 2, na keuring claims-hero-keuring.md, 21 dec 14:15)
`organisatie/codex/team/rollen-2112/claims-hero.patch`, alleen /click-joints/, drie regels:

| Regel | Oud | Nieuw |
|---|---|---|
| r115 hero-lead (boven de koopknoppen) | "Pro does the whole figure in one click." | "Pro reads your character's rig and places the joints in one click. Results vary by model." |
| r207 kop prijstabel | "Pro does the whole figure from its rig." | "Pro places the joints from its rig." |
| r228 Pro-kolom prijstabel | "Figure from rig: the whole figure in one click" | "Figure from rig: joints from your rig in one click" |

"No Blender experience needed." blijft. Versie 1 ("tells you which joint it skipped and why") is vervallen: de keurder vond dat een bot dat Pro niet herkent nooit in de Skipped-melding komt (Cat Pilot zonder schouder en zonder melding). Pas als het product die botten ook noemt, mag die zin terug. Daarom ook in tabel A hierboven: lees "tells you which joint it skipped" niet als voorstel, gebruik "Results vary by model".

Na de patch staat "whole figure" niet meer op /click-joints/ (grep: 0).

Controles (GEZIEN, 21 dec 14:15): verse curl van https://dortus.com/click-joints/ byte voor byte gelijk aan dortus-site/click-joints/index.html, dat bestand zonder ongecommitte wijziging. `git -c core.autocrlf=false apply --check` ok, `-R --check` na toepassen ok. Met superhive-banner.patch in beide volgordes toepasbaar, en terug naar exact de bron.
