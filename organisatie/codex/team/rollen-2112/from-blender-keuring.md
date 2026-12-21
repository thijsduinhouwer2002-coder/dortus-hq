# Keuring from-blender-kop op dortus.com/click-joints/, ma 21 dec, keurder (los van rol 2)
Wat ik keurde: `from-blender.patch` en `from-blender.md` (map rollen-2112), tegen verse curl https://dortus.com/click-joints/ (200, 31841 bytes) en https://dortus.com/click-joints/docs/ (200, 60319 bytes). Afspraak: `spar-uur-1330.md`.
Akkoord: ja

| # | Vraag | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | "adds the joints ... in one click" klopt met docs #from-rig, zonder volledige plaatsing te beloven | JA | Docs r488 e.v.: "Top of the panel, only when the selected mesh has a rig", "Reads the rig and places a joint on each main bone", "Joints it cannot place are listed in the message after Skipped: with the reason." Eén knop, rig nodig: "your rigged figure" dekt dat. "the joints" los zou als "alle" gelezen kunnen worden, maar de regel direct eronder ("some joints may be skipped") haalt die belofte weg. De oude kop "Pro does the whole figure" beloofde meer; de nieuwe is eerlijker. |
| 2 | Beperking gelijk aan free-kit en eerlijk | JA | Live https://dortus.com/avatar/free-kit/: "Results vary by model: some joints may be skipped, so check every joint, even if you see no warning." Nieuw: zelfde begin, eindigt op "check every joint before you print". Kern gelijk; free-kit is één bijzin strenger (zie mag 1). |
| 3 | Droom en verkoopkracht voor iemand van de gratis versie | DEELS | Het ene echte voordeel (één klik in plaats van elk gewricht zelf) staat in de kop, dat spreekt een gratis gebruiker direct aan. Maar het beeld van het eindresultaat (een poseerbaar figuur) staat niet meer in de kop, en "You have the free Click Joints" (herkenning) is weg; de alinea "Coming from the free version" vangt dat deels op. De video eronder levert de droom. Geen blokkade. |
| 4 | Knoppen, prijs, video, meetattributen ongewijzigd | JA | Diff van de verse kopie na toepassen: alleen r92 vervangen en r93 erbij. Knoppen (Gumroad $19, Superhive), video `pro-rig-loop.mp4`, "$19 once" en alle utm/data-umami (plek blender-landing) ongewijzigd. |
| 5 | apply --check en -R --check, ook met superhive-banner.patch | JA | Lege map buiten repo, `git -c core.autocrlf=false apply`: `--check` exit 0; na toepassen `-R --check` exit 0. Daarna banner erbij: `--check` exit 0. Beide terug (-R banner, -R from-blender): `cmp` gelijk aan de bron. Omgekeerde volgorde (banner eerst, dan from-blender): `--check` exit 0. Samen geeft het precies de 2 + 3 verwachte wijzigingen. |
| 6 | Taal en regels | JA | Kort Engels, geen gedachtestreepjes, geen "we printed", "it clicks" of AI. |

## Cijfers
| | Cijfer | Waarom |
|---|---|---|
| Duidelijkheid | 8 | Wat Pro doet en wat de grens is, staat in twee korte regels. |
| Eerlijkheid | 9 | Haalt een te grote belofte weg, beperking direct zichtbaar, klopt met de docs. |
| Verkoopkracht | 7 | Eén klik is een sterk argument voor een gratis gebruiker; het droombeeld van een poseerbaar figuur mist in de kop. |

## Moet
Geen.

## Mag
1. Zelfde slot als de free-kit: "... so check every joint before you print, even if you see no warning." Dan staat er overal één zin, en hij dekt een gewricht dat zonder melding misgaat.
2. Meer droom in de kop zonder meer te beloven, bv. "Turn your rigged figure into a poseable one: Pro adds the joints in one click." Alleen na een eigen keuring.
3. Meten: ingang `?from-blender` en plek `blender-landing` apart volgen voor en na de livegang (datum in geplaatst.md), anders is het effect niet te zien.

## Eindoordeel
AKKOORD.
