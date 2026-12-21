# Keuring PRO-2112-B, 21 dec 2026, keurder (Claude, los van de maker)
Wat ik keurde: organisatie/codex/team/verkoop-2112/itch.md (nieuwe Engelse alinea voor https://thijs-dortus.itch.io/click-joints)
Bronnen, zelf met curl gelezen op 21 dec 2026: de live itch-pagina (200) en https://dortus.com/click-joints/docs/?utm_source=itch&utm_medium=store-page&utm_campaign=free-to-pro (200, 0 redirects).
Akkoord: nee

## Deel A: de zes toetsvragen

| # | Vraag | Oordeel | Bewijs |
|---|---|---|---|
| 1 | Klopt elke bewering met de docs, niets ongetest beloofd? | NEE | Bijna alles klopt letterlijk met `#from-rig`: kogel bij schouders en nek, kogel of scharnier bij heupen, scharnier met eindstop bij elleboog en knie, eindstop uit de rig, anders 135°, Skipped met reden, Mixamo/VRChat FBX, Rigify, MMD, CATS, Unity humanoid. Geen negen gewrichten, geen foutloos, geen "we printed", geen "it clicks", geen AI. **Maar de zin "The free version above does the same joints one click at a time." is onwaar.** De vergelijkingstabel in de docs zegt: "Ball and pin joints, one at a time ... Free: Yes" en "Hinges with an end stop at elbows and knees: Free: No", en ook "Body part buttons for models without a rig: Free: No". De gratis versie maakt dus niet dezelfde gewrichten; de scharnieren met eindstop bij elleboog en knie zijn alleen Pro. Een koper die de gratis versie probeert om dat te testen, vindt geen scharnier en voelt zich misleid. |
| 2 | Staat de eerlijke beperking erin? | JA | "Pro does not force a joint that does not fit: when it cannot place one, it skips it and tells you which joint and why, so you can place that one by hand." Klopt met docs ("Joints it cannot place are listed in the message after Skipped: with the reason"). |
| 3 | Droom eerst, gewone woorden, leesbaar zonder Blender-ervaring? | JA, met kanttekening | Opent met "Picture your own character standing on your desk, posed the way you like." Daarna wel een lange technische zin (ball joints, hinge, end stop, 135°) en een rij rig-namen (CATS, Unity humanoid, MMD) die een beginner niets zeggen. "No Blender experience needed" staat er, mag volgens CLAUDE.md. |
| 4 | Link: 200, anker, utm, geen dubbele oproep? | JA | curl gaf 200, 0 redirects. `id="from-rig"` komt precies 1 keer voor in de live docs. utm_source=itch, utm_medium=store-page, utm_campaign=free-to-pro; `free-to-pro` komt nu 0 keer voor op de itch-pagina, dus apart meetbaar. De link gaat naar de gids, niet naar Gumroad; de twee koopknoppen (`itch-free-gif` en `itch-free`) blijven de enige koopoproepen. |
| 5 | Invoegplek met letterlijke oude tekst eenduidig? | JA | "Want your whole character as a poseable figure?" staat precies 1 keer in de live HTML, tussen "Not sure Pro works on your character? ..." (1 keer) en "Click Joints Pro: duinhouwer8.gumroad.com/l/click-joints-pro" (1 keer). De oude tekst in itch.md komt overeen met wat live staat. |
| 6 | Vervangen in plaats van toevoegen terecht? | JA | De oude alinea zegt hetzelfde (Figure from rig, rigs, hinges die stoppen waar de rig stopt). Beide laten staan geeft twee Pro-uitleggen achter elkaar onder één kop. |

## Deel B: regels

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | "same joints" in de gratis versie is onwaar volgens de eigen vergelijkingstabel | feit | hoog | Eerlijk, regel 5: beloof niet meer dan waar is |
| 2 | Geen persoonsgegevens toegevoegd; het mailadres op de pagina staat er al en wordt niet aangeraakt | feit | hoog | regel 2 |
| 3 | Geen AI, geen printclaim, geen klikclaim, geen aantal gewrichten | feit | hoog | regel 5 |
| 4 | Onderbouwing in itch.md zegt dat Auto-Rig Pro niet in de docs staat. Dat klopt niet: de samenvatting "What Pro adds" noemt Auto-Rig Pro, Unreal, Character Creator, Biped en Daz. Weglaten is niet fout, maar de reden in het werkbestand is onjuist | feit | hoog | nauwkeurige bron |

## Deel C: cijfers

| Vraag | Cijfer | Waarom |
|---|---|---|
| Duidelijkheid | 7 | Droomzin sterk, daarna één zin van ruim 50 woorden vol vaktermen en een rij rig-namen. |
| Eerlijkheid | 5 | Eén onware zin over de gratis versie, op de plek waar een gratis gebruiker het direct kan nagaan. Verder netjes. |
| Verkoopkracht | 7 | Goede droom en eerlijke beperking, maar de echte reden om te upgraden (scharnieren met eindstop en alles in één klik) wordt juist weggepraat door "the free version does the same joints". Pagina opent al met "Your own avatar as a figure on your desk", dus de droomzin herhaalt de opening. |

## Moet (blokkeert akkoord)
1. Vervang "The free version above does the same joints one click at a time." door een ware zin, bijvoorbeeld: "The free version above places ball and pin joints one at a time; the hinges with an end stop are Pro." Dat is meteen een sterkere reden om te upgraden.

## Mag (later of bij de herschrijving)
1. Splits de lange gewrichtenzin in twee kortere zinnen.
2. Rig-namen inkorten tot wat de koper kent: "VRoid, VRChat, Mixamo and Rigify characters"; de rest staat in de gids achter de link.
3. Overweeg "Pro works best in Blender 4.5 or newer" (docs), omdat de pagina Blender 4.2 noemt voor de gratis versie.
4. Corrigeer in itch.md de reden voor het weglaten van Auto-Rig Pro.
5. Droomzin iets anders dan de openingszin van de pagina, zodat het geen herhaling is.

## Eindoordeel
NIET AKKOORD. Na moet-punt 1 alleen die zin nakeuren; de rest (link, anker, invoegplek, vervangen) is in orde.

## Nakeuring, 21 dec 2026, zelfde keurder (alleen moet-punt 1)
| Toets | Oordeel | Bewijs |
|---|---|---|
| Nieuwe zin klopt met de live vergelijkingstabel | JA | Zin in itch.md: "The free version above places ball and pin joints one at a time; the hinges with an end stop are Pro." Live docs (curl, 200): "Ball and pin joints, one at a time ... Yes Yes Yes" en "Hinges with an end stop at elbows and knees No Yes Yes". |
| Zin staat in alinea en HTML-blok | JA | 2 treffers in itch.md (regel 29 en 34). |
| Oude zin nergens meer | JA | "does the same joints" komt 0 keer voor in itch.md. |

De mag-punten uit de eerste keuring blijven mag; ze blokkeren niet.

Eindoordeel nakeuring: AKKOORD.

## Keuring wijziging A2, 21 dec 2026, zelfde keurder
Wat ik keurde: itch.md r29 (alinea), r34 (HTML-blok) en de bronnentabel, tegen claimlijst A1 tot A3 en claimlijst-keuring.md.

| Toets | Oordeel | Bewijs |
|---|---|---|
| A2: geen belofte meer dat Pro elk overgeslagen gewricht meldt | JA | "it skips it and tells you which joint and why" is weg uit alinea en HTML. Nieuwe zin "Results vary by model: check every joint before you print." belooft geen melding. Dat past bij de bevinding dat een niet herkend bot nooit onder Skipped komt (claimlijst A2, claimlijst-keuring r9, GEZIEN in betaald/rig.py). |
| A1/A3: geen "every main joint" of "whole figure" meer | JA | Nu "places the joints in one click", gelijk aan de gekeurde hero-zin (claimlijst A1, toegestaan). Geen 9 of 9. |
| Alinea en HTML-blok gelijk | JA | Tekst van r29 en r34 na omzetten van link en entities letterlijk gelijk (script-vergelijking: True). |
| Oude zinnen nergens meer in de plaatstekst | JA | "tells you", "every main joint" en "skips it" komen alleen nog voor in de bronnentabel als "was ...", niet in alinea of HTML. "does the same joints" 0 keer. |
| Bronnentabel | JA | Rijen voor A1 en A2 verwijzen naar de claimlijst en de hero-keuring; de reden voor het weglaten van Auto-Rig Pro is nu juist (staat in "What Pro adds", niet in #from-rig). |
| Nog verkopend | JA, iets minder | Droom, één klik, scharnieren met eindstop als Pro-reden en de link naar de gids staan er nog. De eerlijke beperking is nu korter en minder geruststellend dan "so you can place that one by hand", maar wel waar. |

Cijfers: duidelijkheid 7, eerlijkheid 9, verkoopkracht 7.

Moet: geen.

Mag:
1. claimlijst-keuring mag 2 vraagt één slotzin overal. De free-kit-versie is "Results vary by model: some joints may be skipped, so check every joint, even if you see no warning." Die gelijk trekken maakt de pagina's eenduidig; de huidige korte zin is niet onwaar.
2. "Figure from rig: it reads the rig and places the joints in one click: ball joints ..." heeft twee dubbele punten en zegt "one button" en "one click" in één zin. Bijvoorbeeld "... with one button, Figure from rig. It reads the rig and places the joints: ball joints ...".
3. Na de beperking mag een korte geruststelling terug die wel waar is: een gewricht dat ontbreekt, plaats je zelf met de knoppen per lichaamsdeel (docs: "Shoulder, Elbow, Hip, Knee, Ankle, Neck ... Works without a rig", Pro).

Eindoordeel wijziging A2: AKKOORD.
