# Keuring twijfelblok "Will it work on my character?", 11 dec 2026 (09:55), aparte keurder-agent
Wat ik keurde: commercie/plaatsrij/2026-12-11-twijfelblok.md, het blok `#will-it-work` in de lokale site-clone (scratchpad/site/click-joints/index.html, regel 252 tot 264), schermbeelden twijfel.png en twijfel-smal.png.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Doel gehaald: wie twijfelt krijgt twee duidelijke keuzes, gratis testen (#install) of gratis Pro-demo (#pro-demo), elk met een eigen Umami-event (`twijfel-gratis`, `twijfel-demo`). Kader staat in `#pro` onder de lede, boven de schermafbeelding, zoals beschreven. | feit | hoog | |
| A2 | "De sterkste reden om te twijfelen" is aannemelijk, maar de tabel telt dezelfde persoon meerdere keren. Everret is de itch-reactie (curl 11 dec: "Everret 3 days ago ... no matter where I put the cursor ... Too thin here for a ball joint"), de Mixamo-koper van de 0.1.9-mail (`2026-12-10-everret-019.md`, "Hi Everret") en de MakeHuman-koper (`commercie/geplaatst.md` 11 dec 08:0x: "Everret (Pro-koper) stuurde ... een MakeHuman-mens"). Of de Mixamo-koper van 8 dec (`2026-12-08-mixamo-klant.md`) ook Everret is, kan ik uit de repo niet zien. Het gaat dus om 2 tot 3 mensen, niet 4. De conclusie blijft staan (alle vragen gingen over het eigen model), maar het bewijs is dun: GOK met een kleine steekproef, geen GEZIEN-patroon. Staat alleen in de werknotitie, niet in klanttekst. | feit | hoog | Naam van de koper van 8 dec (staat bij Thijs). |
| A3 | 870 gratis downloads (GEZIEN, `meters/stand.md` regel 10 en 90). "5 betaalde Pro-verkopen": stand.md toont Gumroad 3 en Superhive 2, dus 5. Klopt. | feit | hoog | |
| A4 | 9 van 9 (VRoid AvatarSample_D) en 7 (Mixamo, heupen overgeslagen) op 30 cm: klopt met `sjabloon-pro-demo.md` werkwijze stap 2 en `keuring-sjabloon-pro-demo.md` A6 (feit, hoog). | feit | hoog | |
| A5 | "because the hips sat too close together at 30 cm": de bron zegt "heupen overgeslagen ('too close to another joint')" (sjabloon; code `betaald/figuur.py` regel 176: "too close to another joint, keep N mm apart"). Dat de andere joint de andere heup is, staat nergens. Kleine kans dat het de knie of romp was. | vermoeden | midden | joints.txt van de Mixamo-run uit de demostraat. |
| A6 | "Too thin here" zit in de gratis versie: `click_joints/maat.py` regel 27 (niet onder `betaald/`), docs regel 478. Groene, gele of rode ring: site sectie features regel 154 ("green is a good fit, yellow is tight, red is too thin"). Klopt. | feit | hoog | |
| A7 | "A green or yellow ring means the arm is thick enough": geel is volgens de docs (regel 306) "Tight: wall between 0.8 and 1.5 mm. It is cut, but the wall is thin. Try a thicker spot." Het paneel zegt bij geel dus zelf "try a thicker spot", het blok zegt "thick enough". Geen leugen (er wordt gesneden), maar een koper die geel ziet en het paneel leest krijgt twee boodschappen. | feit | hoog | |
| A8 | "Too thin here usually means the figure is too small": past bij de docs ("a wrong unit is the most common cause", regel 206) en bij de Mixamo-schaalfout (`2026-12-08-mixamo-klant.md`, fout 1). "Pro works best from about 20 cm" = paginaregel "about 200 mm or taller" (regel 271). Klopt. | feit | hoog | |
| A9 | Gumroad 14-day money back: curl 11 dec op duinhouwer8.gumroad.com/l/click-joints-pro, `refund_policy` title "14-day money back guarantee", updated 2026-12-07. Alleen op Gumroad genoemd; Superhive- en itch-tekst laten de regel weg; site zegt "Buying on Gumroad? Gumroad's ...". Klopt. | feit | hoog | |
| A10 | Gumroad Pro 0 beoordelingen: curl, `ratings":{"count":0`. Klopt. | feit | hoog | |
| A11 | Links: #install en #pro-demo bestaan op de pagina (regel 182 en 288). curl -L: extensions.blender.org/add-ons/click-joints/?utm_source=gumroad-twijfel 200, ...superhive-twijfel 200, thijs-dortus.itch.io/click-joints?utm_source=itch-twijfel 200. Elke winkel een eigen utm_source. | feit | hoog | |
| A12 | Botnamenlijst (Rigify, Mixamo, Auto-Rig Pro, Unreal, Character Creator, VRoid, Biped, Daz) is gelijk aan de bestaande paginaregel 265. | feit | hoog | |
| A13 | Bekend risico dat het blok niet noemt (hoeft ook niet): MakeHuman-mesh gaf in Pro 1.2.21 zonder Make watertight 0 gewrichten met een Mixamo-rig (`berichten/hoofdchat.md` regel 77). Het blok belooft niets voor elk model en zegt "what it placed and what it skipped", dus eerlijk. Wel een reden om de demo-optie hoog te houden. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Niets over zelf printen of "it clicks/snaps", geen "not print tested". | feit | hoog | 5 |
| B2 | Geen v1.3-functies; alleen wat Pro 1.2.21 en gratis 0.1.9 nu doen. | feit | hoog | plan, 5 |
| B3 | Geen AI in titels; geen AI genoemd. | feit | hoog | 5 |
| B4 | "places the joints and hinges for you" staat er letterlijk (site punt 2 en winkeltekst punt 2). | feit | hoog | opdracht |
| B5 | Geld terug alleen waar de winkel het zelf biedt (Gumroad). | feit | hoog | 5 |
| B6 | Cijfers in de werknotitie met GEZIEN; zie A2 voor de te stevige "elke vraag"-tabel. | feit | hoog | 5 |
| B7 | `python organisatie/controle/check.py`: "Controle openbare repo: OK". thijs@dortus.com staat al openbaar op de pagina (#pro-demo), geen persoonsgegevens van kopers (Everret alleen als voornaam die al in de repo staat). | feit | hoog | 2 |
| B8 | Gewone woorden, geen gedachtestreepjes in de klanttekst. | feit | hoog | 8 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Duidelijk, kort, drie stappen, eerlijke toon ("what it skipped"). Schermbeeld breed: rustig kader, goed leesbaar. Smal beeld (rechts afgekapt door headless Edge, bekend) loopt netjes door. | | |
| C2 | Weinig droom: het blok is puur praktisch. Voor een twijfelblok mag dat, maar één zin als "See your own character as a poseable figure before you pay" in punt 3 zou het verlangen erbij halen. | Droomzin in punt 3 | klein |
| C3 | Het blok staat tussen de lede en het eerste Pro-beeld; wie scrolt ziet eerst een tekstkader en pas daarna wat Pro maakt. Overweeg het kader onder de schermafbeelding (of na de functielijst) als de klikmeting na een week laag is. | A/B op plek | klein |
| C4 | Punt 3 en de sectie #pro-demo vlak eronder zeggen grotendeels hetzelfde; geen probleem, de link springt erheen. | | |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Net kader in de huisstijl; vergelijkbaar met de "Will it work for me?"-blokken bij Auto-Rig Pro op Superhive (compatibiliteitslijst), hier zelfs met een gratis test en demo. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Ik zou de gratis versie of de demo proberen: lage drempel, eerlijke getallen (9 van 9, 7). |
| Zou Thijs er trots op zijn? | 8 | Eerlijk en concreet; met een droomzin (C2) zou het hoger zijn. |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later, liefst nu meenemen omdat het klein is)
1. A7: geel eerlijker: "Green means a good fit; yellow fits, with a thin wall." (en "Green or yellow means the arm is thick enough" in de winkeltekst op dezelfde manier).
2. A5: "because the hips sat too close to other joints at 30 cm" in plaats van "too close together", tenzij joints.txt laat zien dat het de andere heup was.
3. A2: in de werknotitie de tabel eerlijk maken (Everret staat er twee of drie keer in; het zijn 2 tot 3 mensen) en de conclusie als GOK met kleine steekproef markeren.
4. C2: één droomzin in punt 3.
5. C3: na een week de events `twijfel-gratis` en `twijfel-demo` naast `koop-gumroad-pro` leggen; bij weinig kliks de plek testen.

## Nakeuring Mixamo-zin (11 dec, aparte keurder-agent)
Wat ik keurde: de nieuwe zin in punt 3, in de kaart (regel 33) en in de site-clone (index.html regel 260, branch twijfelblok-mixamo): "Results differ per model: on the VRoid sample avatar Pro placed 9 of 9 joints, on a standard Mixamo figure 7 (the hips sat too close to other joints at 30 cm), and on one buyer's own Mixamo model only the two elbows. That is why we show you yours first."
Akkoord: ja

| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| N1 | "only the two elbows": `organisatie/voorraad/bevindingen-mixamo-2026-12-10.md` punt 1, Pro 1.2.21 (de huidige versie), Blender 5.2.5, 0,3 m, Make watertight, Figure from rig: paneel "2 joints" (beide ellebogen), linkerheup en linkerknie overgeslagen; punt 10 bevestigt "5.2.5: beide ellebogen". In Blender 4.2.23 gaf hetzelfde model rechterelleboog en rechterknie, ook 2. De zin klopt en zegt eerder te weinig dan te veel. | feit | hoog |
| N2 | "too close to other joints" lost mijn kan-punt 2 op (bron: "too close to another joint"). | feit | hoog |
| N3 | 9 van 9 en 7 ongewijzigd en onderbouwd (sjabloon-pro-demo.md). "standard Mixamo figure" onderscheidt de demostraat-test eerlijk van het kopermodel. | feit | hoog |
| N4 | Geen persoonsgegevens: "one buyer" zonder naam. check.py-regels niet geraakt. | feit | hoog |
| N5 | "That is why we show you yours first" maakt van de slechte uitslag een reden voor de demo: eerlijk en verkopend tegelijk. Geen belofte over een uitslag. | feit | hoog |

Kan: de zin is lang voor een smal scherm; eventueel "Results differ per model:" als eigen regel of de drie uitslagen als korte opsomming. Niet blokkerend.
