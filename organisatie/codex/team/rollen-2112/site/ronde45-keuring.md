# Keuring site: nakeuring home v2, ronde 4 en ronde 5, ma 21 dec 2026 14:33 NL, Lotte (keurder)
Getoetst tegen `../claimlijst.md` (A1 tot A6, C1, C5), docs en `site/LEESMIJ.md` blokken Ronde 4 en Ronde 5.

## Techniek (alle twaalf patches, verse curl 14:32 NL in een lege map)
- `git -c core.autocrlf=false apply --check` ok voor alle twaalf; na toepassen `-R --check` ok voor alle twaalf.
- Voorpagina live CRLF, na de patch nog steeds CRLF. Alle elf gidsen en merch LF.
- JSON-LD na de patch: alle blokken parsen; elk FAQ-antwoord in de JSON-LD staat letterlijk in de zichtbare tekst (0 verschillen op alle twaalf).
- Verboden zinnen na de patch (grep: "tells you", "says why", "says which", "told which", "with the reason", "whole figure", "every joint from", "every elbow and knee", "all the main", "can still place", "any pose"): wat overblijft is geen claim over overslaan: articulated r122 "The list in the panel tells you for every joint where its number came from" (bron van het bereik, klopt met docs #from-rig), hinge-joint r123 "or tells you the spot is too tight" (melding bij plaatsen van één scharnier), print-in-place r94 en r106 "whole figure" (over printen, niet over Pro). Wel een treffer: ai-3d-model r111 "You can add it by hand", zie daar.

## 1. Nakeuring home.patch v2
| # | Punt | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | Moet uit home-docs-keuring opgelost | JA | r198: "Pro skips a joint it cannot fit; you can try that one by hand, at a spot you pick. Results vary by model." Letterlijk de toegestane zin uit claimlijst A6 |
| 2 | Mag r124 | JA | "Figure from rig: joints from your rig in one click", gelijk aan /click-joints/ r228 (A1); de eindstops staan in de regel eronder |
| 3 | r102 | JA | ongewijzigd sinds de eerste keuring, A1 |
| 4 | CRLF, apply, JSON-LD | JA | zie Techniek |

Cijfers: duidelijkheid 8, eerlijkheid 9, verkoopkracht 8. Eindoordeel: **AKKOORD**

## 2. Ronde 4 (negen patches)
Gemeenschappelijk: "a hinge at every elbow and knee" wordt "hinges at the elbows and knees" (claims-scan B); "the list tells you why" en "the list in Pro says why" worden de A2-slotzin (letterlijk toegestaan). De meetuitslag "9 of 9 joints" blijft bij AvatarSample_D (A3) en "both hips were skipped" bij de Mixamo-testfiguur.

| Patch | Oordeel | Duid./Eerl./Verk. | Opmerking |
|---|---|---|---|
| avatar-gids-mmd-model-3d-print | **AKKOORD** | 8/9/8 | A1, A2 letterlijk |
| avatar-gids-vrchat-avatar-3d-print | **AKKOORD** | 8/9/8 | idem |
| avatar-gids-vrm-to-stl | **AKKOORD** | 8/9/8 | idem |
| avatar-gids-vroid-vrm-to-3d-print | **AKKOORD** | 8/9/8 | alleen de twee skipzinnen |
| avatar-gids-vtuber-model-3d-print | **AKKOORD** | 8/9/8 | plus "Knees and elbows can still work; check every joint before you print." Klopt ("can still work" is mogelijkheid, geen belofte) |
| click-joints-gids-ai-3d-model-poseable | **NIET AKKOORD** | 7/7/8 | moet 1 hieronder |
| click-joints-gids-mixamo-character-3d-print | **AKKOORD** | 8/9/8 | "A joint missing? ... to try it by hand, at a spot you pick." volgt A6 netjes; "skips the hips." zonder meldbelofte |
| click-joints-gids-print-in-place-joints | **AKKOORD** | 8/9/8 | "puts hinges at the elbows and knees" (claims-scan B), A2-slotzin |
| click-joints-merch | **AKKOORD** | 8/9/8 | "some joints can be skipped, so check every joint before you print." Past bij de demo-zin erna |

Moet (ai-3d-model-poseable, r111):
1. Na de nieuwe slotzin staat nog "You can add it by hand: put the 3D cursor on the joint and click a preset ...". Twee fouten: "it" verwijst nu naar niets (voorheen "a joint that does not fit"), en "You can add it by hand" belooft dat het met de hand lukt. Dat is claimlijst A6 (met de hand gelden dezelfde controles, afstand.py r147 tot 149). Voorstel, zoals in de Mixamo-gids: "A joint missing? Put the 3D cursor on the joint and click a preset (Shoulder, Hip, Neck, Elbow, Knee or Ankle) to try it by hand, at a spot you pick."

Mag (ronde 4):
1. ai-3d-model r140 en mixamo r195: "and Pro skips it." / "skips the hips." eindigen nu kaal. Mag zo; eventueel "so check the list" erachter.

## 3. Ronde 5 (twee patches)
| Patch | Regel | JA/NEE | Bewijs |
|---|---|---|---|
| hinge-joint-3d-print-blender | h3 "Your rigged figure at once" (id more blijft) | JA | claims-scan B |
| idem | "places the joints in one go: ... Results vary by model." | JA | A1 toegestaan; de eindstopzin erna blijft kloppen (docs #from-rig) |
| articulated-figure-3d-print-blender | og:title en h1 "...: the joints from your rig" | JA | beide gewijzigd, gelijk aan elkaar; "every joint from" 0 keer |
| idem | r142 meldbelofte weg, meetvoorbeeld blijft, A2-slotzin erachter | JA | A2 letterlijk; het voorbeeld (Mixamo, beide heupen, "too close to another joint, keep 50 mm apart") klopt met docs #resultaten |

| Patch | Oordeel | Duid./Eerl./Verk. |
|---|---|---|
| click-joints-gids-hinge-joint-3d-print-blender | **AKKOORD** | 8/9/8 |
| click-joints-gids-articulated-figure-3d-print-blender | **AKKOORD** | 8/9/7 |

Mag (ronde 5):
1. articulated r142: de zin begint met "too thin" en het voorbeeld is "too close": twee verschillende redenen in één zin. Mag later: "...then that joint is skipped instead of made weak. Results vary by model: ..." en het Mixamo-voorbeeld los erachter.
2. h1 "the joints from your rig" is zwakker dan "every joint"; de droom kan terug in de ondertitel ("your rigged character as a poseable figure"), niet in een belofte over aantallen.

## Samen
AKKOORD: home v2, acht van de negen uit ronde 4, beide uit ronde 5. NIET AKKOORD: click-joints-gids-ai-3d-model-poseable (alleen moet 1; nakeuring op die zin plus apply --check).

## Nakeuring ai-3d-model, ma 21 dec 2026 14:38 NL, Lotte
Gekeurd: click-joints-gids-ai-3d-model-poseable.patch v2, tegen een verse curl (14:37 NL).

| # | Punt | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | Moet 1 opgelost | JA | r111: "A joint missing? Put the 3D cursor on the joint and click a preset (Shoulder, Hip, Neck, Elbow, Knee or Ankle) to try it by hand, at a spot you pick." "it" verwijst nu naar "a joint missing"; "try ... at a spot you pick" is de toegestane A6-vorm, gelijk aan de Mixamo-gids |
| 2 | Verboden zinnen | JA, 0 | grep na toepassen: geen "add it by hand", "says why", "tells you" |
| 3 | apply --check, -R --check | JA | beide ok |
| 4 | JSON-LD | JA | parst |

Cijfers: duidelijkheid 8, eerlijkheid 9, verkoopkracht 8.

## Eindoordeel nakeuring ai-3d-model: AKKOORD
