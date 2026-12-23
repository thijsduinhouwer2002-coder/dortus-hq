# Dress My Avatar (proef)

Vraag: kan kleding van een ander lijf in een gewone browser op je eigen avatar, zonder server? Uitslagen staan in `../printprogramma/VAN-PROJECT.md`.

| Map | Wat | Afspraak in `src/model.ts` |
|---|---|---|
| `src/load` | VRM 0 en 1, GLB en FBX inlezen, botten herkennen; ook de pagina en de lijst met modellen | `Figure` |
| `src/package` | een .unitypackage openen: prefabs, FBX, plaatjes en stoffen (lilToon, Poiyomi) | `readPackage` |
| `src/fit` | kleding op een ander lijf passen | `Fit` |
| `src/measure` | acht houdingen, doorsteken, rek en tijd meten | `Measure` |
| `src/save` | opslaan als VRM met werkend gezicht, haar en materialen | `Save` |

Regels: elk deel werkt alleen in zijn eigen map. `src/model.ts` verandert alleen na overleg. Wie `measure` maakt, helpt niet bij `fit` en kijkt daar niet in.
De grenzen staan vast: 12 van 15 combinaties, onder 60 seconden, in acht houdingen minder dan 1 procent van de lijfpunten door de stof.
