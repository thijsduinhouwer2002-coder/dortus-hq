# Keuring taalpagina Click Joints pt-BR, 14 dec 2026 15:51, keurder (agent, niet de bouwer, leest Braziliaans Portugees)
Wat ik keurde: `dortus-site/click-joints/pt/index.html` (lokaal, nog niet live), naast de Engelse bron `click-joints/index.html`. Gelezen met Read en curl, schermafbeelding desktop 1280 breed met headless Edge bekeken. Mobiel 390 breed: Edge headless knipt rechts af, maar de Engelse pagina laat hetzelfde zien, dus dat komt door de screenshotmethode en niet door de pagina.
Akkoord: nee (twee kleine tekstfouten over de scharnieren, daarna ja)

## Deel A: klinkt het Braziliaans en natuurlijk?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Over het geheel natuurlijk Braziliaans, geen Portugal-vormen: "você", "baixar", "aperte N", "pular para o conteúdo", "mande uma foto pra gente", "tela", "arquivo". Geen vertaalgeur in de lead. Spelling en grammatica foutloos. | Feit | hoog | |
| A2 | "US$ 19" is de juiste Braziliaanse notatie (met spatie). "pagamento único" en "uma vez" kloppen. | Feit | hoog | |
| A3 | "dobradiças com trava" (stap 2 en Pro-kaart): "trava" betekent slot/vergrendeling. Een Braziliaanse maker leest: het scharnier klikt vast. De bron zegt "end stop" (aanslag). Zie B1. | Feit | hoog | |
| A4 | Kop "um boneco que você pode segurar e posar": "posar" is in BR vooral zelf poseren (voor een foto). Begrijpelijk, maar "colocar em pose" of "fazer pose" is gewoner. | Vermoeden | midden | Een BR-maker laten lezen |
| A5 | Zoekwoorden: "boneco articulado" en "impressão 3D" staan in title, description en lead. "action figure" (veelgebruikt in BR) staat nergens. | Feit | hoog | Search Console na livegang |
| A6 | Kleine dingen: "Imprima antes a tira" (BR zegt eerder "Imprima primeiro"); "Motivo que o Pro dá" (gewoner: "O Pro explica o motivo"); ankers `#pasos` en `#precio` zijn Spaans en verschijnen in de adresbalk. | Feit | midden | |

## Deel B: eerlijk en volgens de regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | "dobradiças com trava" suggereert een vergrendeling of vastklikken. Bron: "Hinges with an end stop" / "Hinges with end stops". | Feit | hoog | Nooit beweren dat het klikt; geen functies die de bron niet noemt |
| B2 | Stap 2: "juntas esféricas nos ombros, pescoço e quadris". De bron zegt alleen "joints at the shoulders, neck and hips", en de eigen 9 van 9-onderschrift (bron en pt) zegt: dobradiças bij de heupen, kogels bij nek en schouders. De pagina spreekt zichzelf tegen. | Feit | hoog | Beloof niet meer dan getest is |
| B3 | Cijfers gelijk aan bron: 9 de 9, 7 de 9, beide heupen overgeslagen, 30 cm, 135 graden in de video-tekst, US$ 19 / US$ 49, 14 dagen, Studio tot 5 personen, Pro 1.2.25. | Feit | hoog | |
| B4 | Geen claim dat wij printten: "São renders no Blender, não impressões" en de FAQ zegt het eerlijk. Geen "klikt"/"encaixa com clique". "Verde é encaixe bom" = "good fit", oké. | Feit | hoog | |
| B5 | Munt: FAQ zegt alleen dollar en Gumroad, geen claim over betalen in reais. Goed. | Feit | hoog | |
| B6 | Geen gedachtestreepjes (grep op en-dash en em-dash: 0). Enige mailadres thijs@dortus.com. | Feit | hoog | |
| B7 | Links: alle Gumroad-knoppen en gratis-links met `utm_source=dortus-pt`; Pro- en Studio-optie-id gelijk aan bron. Fit test strip-link zonder utm (bestand op eigen site, mag). | Feit | hoog | |
| B8 | hreflang: en, de, es, fr, id, pt-BR, x-default, canonical naar /pt/. Taalmenu onderaan gelijk. (Japans /ja/avatar/ staat niet in de lijst, is ook een ander product.) | Feit | hoog | |
| B9 | Meshy/Tripo "precisam de um rig antes (por exemplo, no Mixamo)": niet op de Engelse pagina, wel in de bron-gids `gids/ai-3d-model-poseable` ("export it with a rig ... Mixamo skeleton"). Klopt. | Feit | hoog | |
| B10 | Echte demo-video (`media/demo-pro.mp4`, bestaat) met eerlijk onderschrift "tempo de processamento foi cortado" en "o add-on é em inglês". | Feit | hoog | |

## Deel C: zou een Braziliaanse VRoid/VTuber- of 3D-printmaker kopen?
| Wie | Cijfer | Waarom |
|---|---|---|
| VRoid/VTuber-maker | 8 | Droom staat bovenaan in eigen woorden ("na sua mesa"), echte video met een VRoid-avatar, "Não precisa saber Blender". |
| 3D-printmaker | 8 | Eerlijk over renders, folgtest, mm, STL per deel. "trava" zou bij hem eerst vragen oproepen (B1). |
| Beeld | 8 | Desktop schoon, prijzen goed leesbaar, knoppen duidelijk, video bovenaan. |

## Moet (blokkeert akkoord)
1. Stap 2. Oud: `dobradiças com trava nos cotovelos e joelhos, juntas esféricas nos ombros, pescoço e quadris.` Nieuw: `dobradiças com limite de dobra nos cotovelos e joelhos, juntas nos ombros, pescoço e quadris.`
2. Pro-kaart. Oud: `<li>Dobradiças com trava</li>` Nieuw: `<li>Dobradiças com limite de dobra</li>`

## Kan
1. Kop: `segurar e posar.` wordt `pegar na mão e colocar em pose.` (ook alt/og volgen niet; alleen h1).
2. "action figure" toevoegen aan title/description, bijv. title `Click Joints: seu personagem como action figure articulado para impressão 3D (Blender)`.
3. `Imprima antes a tira de teste de folga` wordt `Imprima primeiro a tira de teste de folga`.
4. `Motivo que o Pro dá:` wordt `O Pro explica:`.
5. Ankers `#pasos` / `#precio` naar `#passos` / `#preco` (ook in nav en knoppen).
6. Lead `prontas para imprimir em 3D e montar` wordt `para você imprimir em 3D e montar` (belooft iets minder).
