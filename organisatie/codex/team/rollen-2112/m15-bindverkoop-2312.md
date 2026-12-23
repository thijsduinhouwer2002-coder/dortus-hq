# M15 · Waarom verkoopt Adaptive Auto Skinning en Click Bind niet? · wo 23 dec 2026
**Uitslag: niet de markt maar één product is bewezen.** Adaptive Auto Skinning (AAS) verkocht 1.300+ in ruim 5 maanden, zo'n 8 per dag. De nieuwkomers met onze belofte niet: SkinKit 10+ in 2 maanden, WeightMend en SkinReady tonen geen verkoop. Click Bind haalt AAS niet in. Eerlijke verwachting: 2 tot 5 per maand zodra het op Superhive staat (GOK).
Verkoop, prijs en leeftijd: [Addon Radar](https://addonradar.com/addon/adaptive-auto-skinning/), DERDEN. Weergaven, pagina's en onze cijfers: GEZIEN 23 dec. Superhive weigert curl (M14): kopersreacties en winkelpagina's daar **niet gekeken**. Niets van een ander zelf gedraaid.

| | AAS | Voxel Heat | SkinKit | WeightMend | SkinReady | **Click Bind** |
|---|---|---|---|---|---|---|
| Verkocht | 1.300+ | 13.300+ | 10+ | niet getoond | niet getoond | **0** |
| Te koop sinds | 14 juli | ±9 jaar | ±2 mnd | ±3 mnd | 29 nov | **16 dec** |
| Prijs | $35, nu $29,75 (laagst $22,75) | $30, studio tot $900 | $19 | $15 | $20 | **$14,99** |
| Proef vooraf | geen; figuren draaien in de browser, 30 dagen geld terug | niet gezien | niet gezien | niet gezien | gratis Lite, 66 downloads | **geen; 30 dagen geld terug** |
| Belofte | "skins a whole Blender character in one click, clothes included" | lost de foutmelding op | lichaam, kleding, haar en spullen in één klik | "Automatic Skin Weights That Don't Fail" | AI, scans en losse delen | **"Your character finally moves with its bones."** |
| Eerste beeld | film 89 s: Spartaan, "BLENDER" tegen "1 CLICK"; 5.435 weergaven | film 65 s, 945 | film 24 s, 129 | film 52 s, 70 | film 41 s, 145 | **stilstaand: arm wel of niet omhoog, geen film** |
| Snelheid (eigen opgave) | 0,53 s gemiddeld | 1,9 s (meting van AAS) | ±10 s | niet gezien | 25 tot 31 s | **7,6 tot 8,5 s (VRoid, v0.2.3)** |
| Heeft meer dan wij | videokaart, gezicht (alleen Auto-Rig Pro), Mirror, alleen selectie, kleurenbeeld per bot | presets Rigify en Auto-Rig Pro | VRoid én Rigify én MakeHuman getest | vult alleen lege punten | testhoudingen, controle voor Unity, Unreal, Godot | losse delen blijven heel, houdingscontrole |
| Systeem | Win, Mac, Linux | niet gezien | niet gezien | Win, Mac, Linux | Win, Mac, Linux | noemen wij niet |

**Klachten.** AAS: 5,0 uit 26, klachten van kopers niet gevonden. De maker heeft wel een lange pagina over een [mislukte installatie](https://jessyleite.dev/posts/autoskin-core-wheel-not-installed/) (ook virusscanner) en noemt [dunne stof en andere gezichten](https://jessyleite.dev/posts/autoskin-faq/) als grens. Voxel Heat: ziet metaal niet als stijf (2017, zie M7).

## De drie oorzaken
1. **Niemand ziet ons; zij waren er binnen vier weken.** Lancering 14 juli, daarna InspirationTuts [8 aug](https://www.youtube.com/watch?v=Zb2O0jdlqek) (15.224) en [9 aug](https://www.youtube.com/watch?v=9h0R2046FCM) (123.368), askNK [30 aug](https://www.youtube.com/watch?v=Fomf4aB4WKY) (23.793), [80.lv 23 sep](https://80.lv/articles/try-this-one-click-automatic-skinning-add-on-for-blender). Het zit nu ook als keuze ín Auto-Rig Pro (72.900+ verkocht). Dat dit de verkoop gaf is aannemelijk, niet gemeten. Wij: 7 dagen oud, bij de laatste gelogde stand nog Pending op Superhive, en heel Gumroad had 67 bezoeken van 17 t/m 21 dec. Bezoek aan Click Bind zelf: onbekend. Nul verkopen zegt dus nog weinig over de pagina.
2. **Zij bewijzen "beter", wij alleen "niet kapot".** AAS mat [202 figuren](https://jessyleite.dev/posts/automatic-skinning-benchmark-comparison-1-4-4/) tegen het werk van de maker: 84,0% gelijk, Voxel Heat 75,2% (eigen meting). Wij tonen drie VRoids. Het gratis [Surface Heat](https://github.com/meshonline/Surface-Heat-Diffuse-Skinning) bond in die test alle 202. Tegen dat gratis hulpmiddel hebben wij nooit gemeten.
3. **Ons resultaat scheurt op ons eigen doelfiguur.** De pagina zegt "The shoe still tore". Waarschijnlijke oorzaak gevonden: bij VRoid D, E en F hangt het slechtste schoenpunt voor 41, 65 en 67% aan het bot `Position` (`proef/breedte/v023/*.json`). Dat bot ligt op de vloer onder Root > Global. `hulp.py` slaat alleen een vloerbot zónder ouder over, dus alleen Root.
**Prijs is het niet:** wij zijn de goedkoopste, en WeightMend van $15 toont ook geen verkoop.

## Drie acties (verwachte verkoop: c, dan b, dan a)
**(a) Vandaag, dortus.com/click-bind/ (concept, eerst keuren).** Vervang onder de kop de zin "Click Bind binds your character to the rig it already has, so you can pose it." door:
> Select the body, clothes and hair together. One click binds them to the rig you already have, so you can pose your character. Nothing extra to install: no separate downloads, no compiled files.

Onder de koopknop: `Bought it and your character binds badly? Send the file to thijs@dortus.com and we'll take a look.` (belofte van werk: hoofdchat beslist). Daarna de eerste film: 15 s, zelfde VRoid, arm blijft staan, één klik, arm gaat mee.
**(b) Product, 1 dag, hooguit 2: v0.2.4 "schoen heel".** Sla de hele keten vloerbotten over (Root, Global, Position), stop bij het eerste bot dat van de vloer komt.
**Proef:** `breedte.sh` op alle 20 figuren, beide imports. Slaagt als (1) `Position` en `Global` 0 gewicht hebben op D, E, F; (2) de grootste afwijking daar onder 5% komt (nu 7,0, 10,0 en 11,7%); (3) geen schoen zichtbaar scheurt bij 80 graden knie; (4) geen ander figuur meer dan 0,5 punt slechter wordt; (5) alle oude proeven slagen in 4.2 en 5.3. Pas dan mag "The shoe still tore" weg.
**Meteen erna, zelfde 20 figuren: Surface Heat (gratis).** Winnen wij niet op minstens 12 van de 20, dan geen bouwtijd meer in Click Bind.
**(c) Dezelfde kopers, zonder mail.** Eerst de Superhive-status in Chrome en live met 0.2.4 (pakket M14): daar kopen ze. Dan het gratis formulier van [Addon Radar](https://addonradar.com/submit/), zonder account; Click Bind staat er niet (404), Click Cuts en Pro wel. Concept:
> Name: Click Bind. Link: https://dortus.com/click-bind/?utm_source=addonradar&utm_medium=listing&utm_campaign=click-bind. What it does: Binds a character to the rig it already has when Blender's Automatic Weights fail. Tested on VRoid, KayKit and Mixamo-skeleton characters. Results vary by model. Blender 4.2+, $14.99, GPL.

**Stopregel:** 14 dagen na live op Superhive minder dan 5 verkopen (zelfde maat als besluit 16 dec): laten staan, niets meer bouwen.
