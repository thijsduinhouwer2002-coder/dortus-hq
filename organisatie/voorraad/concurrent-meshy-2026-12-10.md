# Concurrent: Meshy Agent Desktop App voegt zelf gewrichten toe? (10 dec 2026)

Gecontroleerd met curl en een zoekmachine. Label: GEZIEN (zelf gelezen op de pagina), DERDEN (andere bron, met link), GOK.

## Kort antwoord
Ja, gedeeltelijk. Meshy heeft sinds 30 nov 2026 een desktop-app (open beta, alleen Mac met Apple silicon) waarvan de AI-agent in Blender zelf code schrijft voor "gears and joints" en de print in je slicer klaarzet. Meshy's eigen handleiding over actiefiguren laat de agent gewrichten toevoegen bij schouders, ellebogen, heupen en knieën. Hoe die gewrichten precies werken (kogel, scharnier, eindstop, speling) kon ik niet zien.

## Wat ik zag
| Wat | Label | Bron |
|---|---|---|
| Aangekondigd 30 nov 2026: "Meshy Agent Desktop App", "open beta for Macs with Apple silicon, and a Windows version is coming soon". Nodig: Blender, de app en een Meshy-account. | GEZIEN | persbericht (PR Newswire) via https://www.webull.com/news/16013319329031168 |
| "For parts that need to move or fit, the agent writes code in Blender ... and builds them to the millimeter, with assembly instructions included." Voorbeeld: een pelikaan op een fiets met trapmechaniek. | GEZIEN | zelfde persbericht |
| Het persbericht noemt het probleem dat wij ook noemen: "AI-generated models ... usually come as one solid piece that cannot move". | GEZIEN | zelfde persbericht |
| "It writes code in Blender for gears and joints, then prepares the job in the user's slicer." | GEZIEN | https://thenextweb.com/news/meshy-agent-desktop-app-3d-printing-moving-parts |
| Handleiding actiefiguren: delen die bij schouders, ellebogen, heupen en knieën in elkaar klikken; stap "vraag de agent de gewrichten toe te voegen"; die stap kan alleen in de desktop-app. | DERDEN (samenvatting zoekmachine; de pagina zelf geeft 403 aan curl) | https://www.meshy.ai/tutorials/3d-printed-action-figures |
| De web-versie van de 3D Agent is sinds okt 2026 ook op het gratis plan. | GEZIEN | https://docs.meshy.ai/en/webapp/changelog en https://docs.meshy.ai/en/webapp/3d-agent |
| In de docs over 3D-printen (Make Printable, Add Base, Split, Send to Printer) staat niets over gewrichten. "Make Printable" kost 10 credits en vraagt een betaald plan; "Send to Printer" vraagt Pro of hoger. | GEZIEN | https://docs.meshy.ai/en/webapp/guides/use-cases/3d-printing, https://docs.meshy.ai/en/webapp/3d-printing-platforms/introduction |
| Meshy heeft een eigen rigging-functie (docs-pagina "Rigging"). | GEZIEN (menu in de docs) | https://docs.meshy.ai/en/webapp/3d-agent |

## Wat ik niet kon zien (GOK)
- Of de desktop-app gratis is: de agent op het web is gratis, de desktop-app vraagt een Meshy-account; of gewrichten credits of een betaald plan kosten staat nergens wat ik kon lezen. GOK: credits per stap, zoals elders bij Meshy.
- Kogel of scharnier, eindstop, speling in mm, buigcontrole: niet gezien. GOK: de agent kiest per model, zonder vaste eindstop uit een rig.
- Vanuit een rig of handmatig: niets gezien dat de app een bestaande rig leest. De agent beslist zelf waar onderdelen bewegen, op jouw vraag. GOK.
- Werkt het op een model dat niet uit Meshy komt (VRoid, eigen avatar)? Niet gezien.
- meshy.ai zelf (handleiding, prijzen, agent-desktop) geeft 403 aan curl; met Chrome (hoofdchat) zijn die pagina's wel te lezen.

## Wat het betekent voor ons
- Bij makers die al Meshy gebruiken is "AI-modellen printen als één stijf beeld" niet meer alleen ons verhaal: Meshy zegt het zelf en biedt een eigen weg (Mac, beta).
- Waar wij nog verschillen (moet nog getoetst worden naast hun echte uitkomst): wij lezen een bestaande rig en zetten scharnieren die stoppen waar de rig stopt, met een buigcontrole in graden en een fit-teststrip voor de speling van jouw printer; werkt op Windows en voor elk gerigd model (VRoid, VRChat, eigen werk), niet alleen Meshy.
- Voorstel: in mails aan Meshy-makers niet meer leunen op "stiff statue" als enige haak; noem de rig en de knie die stopt. Hoofdchat: één keer met Chrome de handleiding lezen en een echt resultaat van de agent bekijken voor we onze winkeltekst over AI-3D aanpassen.
