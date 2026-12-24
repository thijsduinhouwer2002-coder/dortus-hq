# Keuring D96 · teksten bij gratis Click Joints 0.1.15 · do 24 dec 2026
Wat ik keurde: `d94-teksten.patch` en deel 3 van `d94-uitgave-29dec-2412.md`.
**Uitslag: JA, 8, met de vervangteksten in `d96-teksten.patch`.** D94 zoals het er stond: 7 (feiten goed, volgorde en woorden niet overal). **Pas alleen `d96-teksten.patch` toe, niet ook `d94-teksten.patch`:** die wordt vervangen. Nieuws: BlenderNation ja, CGPress ja, 3DPrint.com nee.

## Deel A: klopt het?
| # | Bevinding | Bewijs |
|---|---|---|
| 1 | Toets 8 van 8 klopt: vier schermproeven elk 59 van 59, vier Exploded-proeven zonder fout, 4.2.23 en 5.3.0 | GEZIEN, uitslagen in `click-joints-0.1.15-toets/2412-054339`; schermbeeld 5.3 bekeken: tweede knie gesneden met Exploded view aan |
| 2 | Tweede gewricht lukt met Exploded view aan en met Bend 15: 0,00 en 0,08 mm ernaast | GEZIEN, zelfde uitslagen |
| 3 | Grens: cursor zetten en daarna pas Exploded view uitzetten wordt nog steeds geweigerd. De tekst moet dus zeggen dat je de cursor zet waar je het gewricht ziet. Doet hij | GEZIEN |
| 4 | Negen stappen, drie STL's, voorbeeldfiguur, tips en "zelfde vorm, passing en export" kloppen | code van c, `van-0114-naar-0115.patch` |
| 5 | Met de nieuwe teksten: `ALLES GOED: 43 toetsen` zonder Blender, op een kopie. Release notes 789 tekens (grens 1024). Geen zip of sha geraakt | GEZIEN |

## Deel B: regels
Release notes en de zin voor Blender Extensions noemen geen Pro, prijs of winkel. Het oude Pro-blok is daar op 22 dec al weg (`geplaatst.md` r1001). Nergens een klantuitslag, gratis proefbelofte of printclaim. T4 noemt Pro wel: alleen voor onze winkels en de GitHub-release, nooit op Extensions.

## Deel C: wat ik veranderde (staat in de patch)
- **CHANGELOG en release notes:** begint nu met wat de gebruiker zag, niet met "The second joint: with the parts ...". "Leave both on" klopte niet, want Bend is een schuif. Nieuw: Place joint often refused your second joint with "Too close" or "Too thin", even on a good spot. This happened while the parts were shown apart (Exploded view, on by default) or bent (Bend). You no longer have to reset either one: click the part to cut, set the 3D cursor where you see the joint, and click Place joint.
- **T4:** het herstel staat nu voor de uitleg, want T4 is voor wie de add-on al heeft. Nieuw: Was your second joint refused, even on a good spot? That often happened while the parts were shown apart (Exploded view) or bent. It is fixed: set the 3D cursor where you see the joint, and the cut goes there. Daarna "New here? Open ..." met de negen stappen.
- **BlenderNation:** herhaling van "nine steps" en "with the parts" eruit, zin over tips weg, het herstel spreekt de lezer aan die vastliep.
- **CGPress:** korter, een zin over het herstel.

**Met de hand in Chrome (niet in de patch):**
- **Blender Extensions, pas na goedkeuring.** "Before the next joint, turn off Exploded view and click the part you want to cut." wordt: `For the next joint, click the part you want to cut, set the 3D cursor on the new spot and click Place joint again.`
- **Gumroad gratis, samen met de zip.** "Turn off Exploded view, click the part you want to cut, and pick the next spot." (GEZIEN live) wordt: `Click the part you want to cut, set the 3D cursor on the next spot and click Place joint again.` "Next joint?" ervoor blijft staan.
- itch: geen oude zin over Exploded view gevonden, niets te doen.

## Is het nieuws de moeite waard voor de ontvanger?
| Plek | Oordeel | Waarom |
|---|---|---|
| BlenderNation | **JA, 8** | Gratis, en hun lezers zagen op 9 dec versie 0.1.4 (GEZIEN). Wie toen vastliep, heeft er nu iets aan. 1 link |
| CGPress | **JA, 8, kleine kans** | Kort en gratis, past bij hun berichten over tools. Onze tip van 4 dec staat niet in hun berichtenlijst van december (GEZIEN). Een keer sturen, geen herinnering |
| 3DPrint.com | **NEE, 4** | Vakblad voor de industrie; een uitleg van negen stappen en een herstel zijn alleen voor ons nieuws. Het formulier heeft ook geen tekstveld, alleen onderwerp en bestand (GEZIEN), dus D33 klopte daar niet |

**Voor de hoofdchat:** vraag Thijs om een ja op twee nieuwsberichten, niet drie. In het draaiboek van D94 geldt bij rij 1 `d96-teksten.patch`, en bij rij 8 en 13 de zinnen hierboven.
**Niet gecontroleerd:** de live tekst op Blender Extensions (vragen wij niet op), BOOTH, BlendKit, Superhive en stap 0b van het draaiboek.
