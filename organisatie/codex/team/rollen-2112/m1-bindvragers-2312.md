# M1: wie loopt openbaar vast op Automatic Weights? Wo 23 dec 2026, 06:00 tot 06:21 NL
**Uitslag: 8 vragen, alle 8 YouTube-reacties onder riglessen (GEZIEN met curl, 06:10 tot 06:14). CONCEPT: niets geplaatst, eerst laten keuren.**

**Zo plaatsen (regels uit `v4-vragers-2212.md`):** als antwoord onder de vraag zelf, account @Dortusapps, zonder link, hooguit 2 per dag samen met de Click Joints-antwoorden, nooit twee keer dezelfde tekst. Begin met 1 en 3. De paren 1+2 en 3+6 staan onder dezelfde video: niet op dezelfde dag.
**Eerst kijken:** bij 3, 5, 6, 7 en 8 staan al reacties. Die heb ik niet kunnen lezen. Is de vraag daar opgelost, sla hem over.

| # | Vraag (kort) en datum | Reacties | Waarom |
|---|---|---|---|
| 1 | [Automatic weights werkt niet op eigen model uit Tripo AI, "how can I make it work?"](https://www.youtube.com/watch?v=jIwrswJEFBQ&lc=UgyzzrXTcbllW-r05yV4AaABAg), ±19 dec | 0 | Past het best: AI-model, vers, niemand antwoordde |
| 2 | ["it keeps saying bone heat weighting: failed to find solution"](https://www.youtube.com/watch?v=jIwrswJEFBQ&lc=UgxVpaZB2M3-OgnpG6B4AaABAg), ±2 dec | 0 | Precies onze foutmelding |
| 3 | [Engel voor een spel, "failed to find solution for one or more bones"](https://www.youtube.com/watch?v=Ldki5txSn5U&lc=Ugz70RdJ2yp8neIrg4J4AaABAg), ±20 dec | 2 | Precies onze foutmelding, vers |
| 4 | [Automatic weights gedaan, alleen het bot in de romp doet iets](https://www.youtube.com/watch?v=m-Obo_nC3SM&lc=Ugxr87e0FZeyWs-dst54AaABAg), ±22 dec | 0 | Verst, vraagt om hulp |
| 5 | [Gedownload model, riggen lukt niet, kan dat wel?](https://www.youtube.com/watch?v=2nlMZx0vp6E&lc=Ugy8wZc_iW3UdDB-2Vt4AaABAg), "1 month ago" (30 tot 59 dagen) | 1 | Oorzaak niet zeker |
| 6 | ["Only the feet didn't parent successfully"](https://www.youtube.com/watch?v=Ldki5txSn5U&lc=UgybrGgH7Ha1pR8DcOd4AaABAg), ±9 dec | 2 | Een deel zonder gewicht |
| 7 | ["when I press automatic weights nothing happens"](https://www.youtube.com/watch?v=KgAdfoa32IA&lc=UgzCLlIq3_9v2ESRTCJ4AaABAg), ±12 dec | 1 | Boos op Blender, drie lessen geprobeerd |
| 8 | [Low-poly astronaut: rig beweegt, mesh niet](https://www.youtube.com/watch?v=4pmCVaGMmdA&lc=UgzywArNR6p3phH7HW94AaABAg), ±18 dec | 1 | Kan ook een vergeten koppeling zijn |

## Antwoorden (Engels, concept)
1. `AI models are often many loose pieces, and one piece that no bone can reach can make automatic weights fail for the whole mesh. Free fix: Edit Mode, select all, P > By Loose Parts. Then select all parts, the armature last, and Ctrl+P > With Automatic Weights. Too many pieces? I make this add-on, Click Bind (paid), for that case.`
2. `Often it's one loose bit no bone can reach, like an eye or a button. On a copy: Edit Mode, select all, M > By Distance, bind again. Still failing? P > By Loose Parts, then bind the parts one by one, so you see which one fails. I make this add-on, Click Bind (paid), for when that gets out of hand.`
3. `Bones fitting inside isn't always enough: each separate piece also needs a bone it can reach. On an angel I'd suspect the halo or loose feathers. Select those in Edit Mode, P > Selection, then bind the body alone. If the body binds now, you found the culprit. I make this add-on, Click Bind (paid), for bodies that still fail.`
4. `See what those bones got: select the mesh, open Weight Paint and click an arm bone's vertex group. All blue means no weight. Then check that Deform is on for that bone, merge doubles (Edit Mode, M > By Distance) and bind again. Still blue? I make this add-on, Click Bind (paid), for meshes where automatic weights leaves bones empty.`
5. `Yes, it can work. Downloads sometimes carry leftovers from an old rig, so on a copy: remove the old Armature modifier and old vertex groups, then Edit Mode, select all, M > By Distance, and bind again. Many separate parts? Split them with P > By Loose Parts first. I make this add-on, Click Bind (paid), for models that still refuse.`
6. `Those vertices probably got no weight. By hand: in Edit Mode select one foot, pick the foot bone's vertex group, set Weight to 1 and click Assign. No such group? Add one with the bone's exact name, and check that Deform is on for the bone. I make this add-on, Click Bind (paid), which lists bones without weight.`
7. `Two things to check. Select the mesh first and the armature last, then Ctrl+P, and test in Pose Mode. If Blender shows "Bone Heat Weighting: failed", your steps were fine and the mesh is the problem: split it with P > By Loose Parts and bind again. I make this add-on, Click Bind (paid), for that second case.`
8. `Does the mesh have an Armature modifier pointing at your rig? If not, select mesh, then rig, Ctrl+P > With Automatic Weights. If it does, the weights may be empty. Helmet and backpack are often loose pieces: split them off with P > Selection and bind the suit alone. I make this add-on, Click Bind (paid), for suits that still fail.`

## Klopt de gratis oplossing?
- **Bron:** Blender-code `meshlaplacian.cc` (main, 23 dec, GEZIEN): bij het eerste bot dat niet lukt stopt de berekening, en alle botten daarna krijgen niets. Dat een los stuk zonder bereikbaar bot dit kan veroorzaken, is onze lezing van die code. Splitsen haalt dat stuk eruit.
- **Niet in Blender nagedaan** (mag deze ronde niet). Laat de keurder of hoofdchat "P > By Loose Parts, opnieuw binden" een keer proberen voor nummer 1 geplaatst wordt.
- Click Bind bestaat voor deze fout en meldt botten zonder gewicht (LEESMIJ, winkeltekst). Nergens beloofd dat het altijd lukt. Prijs $14.99 GEZIEN.

## Waar ik keek
- **YouTube:** 68 zoekopdrachten, 615 video's, van 151 de nieuwste reacties gelezen. Daarna kwam een controlepagina (captcha) en ben ik gestopt. Niet gelezen: de meeste kleinere video's die precies over deze foutmelding gaan (zoals SgrkBvMoa0M, LtH0mgfL_ZM, X2f_JoUA0ec). Beste volgende plek, later en in kleine porties.
- **Forums vanaf 23 okt:** Roblox, Godot, VRChat, Unreal, Babylon, three.js, PlayCanvas, Bambu: geen passende vraag. GitHub: alleen eigen klussenlijsten van projecten. Weigerden of gaven geen leesbaar antwoord: Unity, CG Cookie, Second Life, GameMaker, Blender Devtalk.
- **Concurrentie in de titels:** WeightMend, SkinKit, SkinReady en Adaptive Auto Skinning maken sinds kort filmpjes over dezelfde fout.
