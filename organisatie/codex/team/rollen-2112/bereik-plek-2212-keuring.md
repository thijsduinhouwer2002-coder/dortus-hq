Akkoord: nee

# Keuring bereik-plek (vrm.dev ShowCase), di 22 dec 2026, aparte keurder
Wat ik keurde: `organisatie/codex/team/rollen-2112/bereik-plek-2212.md` (stand 03:19 NL).
Eén moet-punt, klein. Neemt de maker de drie vervangzinnen onder Moet letterlijk over, dan is mijn oordeel **ja** en is alleen een tekstvergelijking nodig. De keuze voor de plek is goed.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | **Welkom klopt.** De regelpagina zegt "issues または pull request してください" en noemt titel, url, description, preview, flags, platforms, updated. Geen verbod op betaald. Aanvraag 517 (One_Shutter, nu ¥100 op BOOTH) staat in `users.ts`. Ook NICE CAMERA, Basejump, ISD Pose Alive, VRM2SL, Vue VRM en VTubeMe staan erin | feit | hoog | gezien via curl en GitHub-API |
| A2 | **Traag klopt.** Laatste wijziging van `users.ts` 24 jul 2026, daarvoor 12 dec en 1 sep 2025. Afgehandelde aanvragen wachtten 21 tot 182 dagen (519: 21, 517: 50, 537: 75, 523: 99, 534: 182). Er staan er 14 open (10 issues, 4 PR's), waarvan 3 een bestaande vermelding of andere lijst betreffen. De beheerder werkte op 19 okt nog in de repo, zonder aanvragen te doen | feit | hoog | GitHub-API |
| A3 | **Keuze is verstandig tegenover "geen plek".** De lijst staat vol met gewone BOOTH-producten, wij staan er niet in, het kost één keer plakken en er is geen account nodig. De maker zegt eerlijk dat het deze week niets oplevert | oordeel | hoog | bezoek per `utm_source=vrm-dev` |
| A4 | **Het ts-blok past.** `F.ImporterExporter`, `P.Windows`, `P.macOS`, `P.Linux` bestaan, velden kloppen met `user.d.ts`, de lijst toont de vlag als "プラグイン" / "Plugin", net als bij de Blender-add-on voor VRM. `updated` met datum zet ons bovenaan bij plaatsing | feit | hoog | vergeleken met `users.ts`, `tags.ts` |
| A5 | **macOS is niet getest.** Het blok zegt `P.macOS`. Onze tests draaien op Linux (e2e) en Windows (4.2.23 en 5.3.0). Eigen logboek: "GOK voor Windows en macOS" (`plak-studio-droom.md` regel 349) en keuring 9 dec B9. Bij VRM 1.0 is de maker wel eerlijk, hier niet. De twee landingspagina's noemen geen macOS | feit dat er geen test in de repo te vinden is | midden tot hoog | een testlog van macOS |
| A6 | Overige productzinnen kloppen met dortus.com/avatar, /ja/avatar en de docs: rig lezen, hinges en ball joints, .vrm naar .glb, STL en 3MF, "Results vary by model", gratis versie één gewricht tegelijk | feit | hoog | curl 22 dec |
| A7 | Links 200, beide beelden 200 en image/jpeg. `vrm-dev` komt vanzelf in de meter: `bronnen.py` telt ook onbekende bronnen | feit | hoog | code gelezen |
| A8 | **Citaat BOOTH Festival is ingekort op een belangrijk punt.** De hele regel begint met "BOOTHで3Dモデルを中心にした" (vooral 3D-modellen). Een add-on is geen 3D-model, dus "onze beste kans" is onzekerder dan er staat. De 10% is hooguit, met een grens van 1.000 yen per persoon | feit | hoog | booth.pm/announcements/891 |
| A9 | Andere kandidaten kloppen: Daz-verbod letterlijk, Discord 4.284 leden en 1.547 online, itch-draden 6 en 36 keer bekeken, MoguLive 14 dec | feit | hoog | curl |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | `claimzinnen.json`: 0 treffers in de plaktekst. Geen gedachtestreepjes. Niets over zelf printen of klikken. Geen persoonsgegevens | feit | hoog | 2, 5, 8 |
| B2 | "macOS" zonder test: zie A5 | feit | midden tot hoog | 5: beloof niet meer dan getest is |
| B3 | Leestijd "tussen 03:07 en 03:45" kan niet: het bestand is van 03:19 | feit | hoog | tijden exact |
| B4 | Geen dubbel werk: vrm.dev staat niet in `geplaatst.md`, niet in `users.ts` | feit | hoog | opdracht |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit? | 8 | Beeld naast [VRM Body Modifier](https://vrm-body-modifier.vercel.app/) en [NICE CAMERA](https://nicecamera.kidsplates.jp/en/) uit dezelfde lijst gelegd: het onze zegt als enige meteen wat je krijgt, en "Render" staat erin. NICE CAMERA is vrolijker en trekt meer met een gezicht in kleur |
| Zou ik het zelf bekijken? | 8 | De aanvraag is vollediger dan 517 en 581 en even goed als [588](https://github.com/vrm-c/vrm.dev/issues/588). De beheerder kan het blok zo overnemen |
| Zou Thijs er trots op zijn? | 8 | Eerlijk over betaald, VRM-invoer en 1.0. Met macOS erbij rechtgezet klopt het helemaal |

**Japans:** correct, natuurlijk en beleefd, gelijk aan het Engels. Eén zin kan zachter (Kan 1).

**Blinde test:** niet nodig. Dit is het bestaande deelbeeld van de live pagina's (akkoord 12 dec), geen nieuw hoofdbeeld van een winkelpagina.

## Moet (blokkeert akkoord)
1. **macOS niet beloven zonder test.** Drie vervangingen:
   - In het ts-blok, `"platforms": P.Windows | P.macOS | P.Linux,` wordt:
     `"platforms": P.Windows | P.Linux,`
   - Nieuwe regel onder de regel die begint met "- テストには VRoid":
     ``- 動作確認は Windows と Linux の Blender で行いました。macOS ではまだ確認していないため、`P.macOS` は付けていません。/ Checked in Blender on Windows and Linux. I have not checked macOS yet, so I left out `P.macOS`.``
   - In de Nederlandse samenvatting, "VRM 1.0 nog niet apart nagekeken." wordt:
     `VRM 1.0 nog niet apart nagekeken. Gecontroleerd op Windows en Linux, nog niet op macOS.`

   Vindt de maker een echt testlog van macOS, dan mag `P.macOS` blijven en vervalt dit punt.

## Kan (mag later)
1. Japans, beleefder tegen de beheerder: "別の分類のほうがよければ、変更していただいてかまいません。" wordt "別の分類のほうが適切でしたら、ご変更いただけますと幸いです。"
2. Importregel vollediger, zoals op de pagina. Japans: "Blender 標準の glTF インポーターで開きます（Bone Dir は「Temperance」）。" Engels: "open it with Blender's glTF importer (Bone Dir: Temperance)."
3. BOOTH Festival, regel in de tabel: "BOOTHで3Dモデルを中心にしたVRChatに関連するアイテムを頒布されている方であれば、どなたでも出展可能です". En onderaan: "Komt er een editie 2027, vraag dan eerst aan BOOTH of een Blender-add-on mag: de regel spreekt van vooral 3D-modellen." "10% terug" wordt "hooguit 10% terug, tot 1.000 yen per persoon".
4. Leestijd: "tussen 03:07 en 03:45 NL" wordt "tussen 03:07 en 03:19 NL".
5. itch.io vinkt bij Pro ook macOS aan (`geplaatst.md`, 8 dec). Zelfde vraag, buiten deze opdracht.
