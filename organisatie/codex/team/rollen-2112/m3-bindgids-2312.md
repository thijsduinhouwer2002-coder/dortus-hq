# M3: hulppagina "Bone Heat Weighting: failed to find solution" (23 dec)

STATUS: klaar als concept, nog NIET gekeurd en NIET geplaatst. Er stond nog geen gids over deze fout op dortus.com; alleen `/click-bind/` en een zin op de startpagina noemen hem.

**Adres:** https://dortus.com/click-bind/gids/bone-heat-weighting-failed/
**Bestanden:** `m3-bindgids-2312/index.html` (de pagina) en `m3-bindgids-2312/m3-bindgids.patch` (alles samen, past op de site zoals die nu live staat, `git apply --check` goed).

## Wat de patch doet
| Bestand | Wijziging |
|---|---|
| `click-bind/gids/bone-heat-weighting-failed/index.html` | nieuwe pagina, opmaak van de gidsen, HowTo- en FAQ-gegevens |
| `click-bind/index.html` | nieuwe vraag "Can I fix the error for free?" met link |
| `click-joints/gids/index.html` | regel onderaan de gidsenlijst |
| `click-joints/gids/ai-3d-model-poseable/index.html` | regel bij "No rig yet?" |
| `llms.txt` | kopje Rigging in Blender met gids en Click Bind |
| `sitemap.xml` | `<url><loc>https://dortus.com/click-bind/gids/bone-heat-weighting-failed/</loc><lastmod>2026-12-23</lastmod></url>` (datum op de plaatsdag zetten) |

## Waarom deze pagina kans maakt
- De bekendste vraag op Blender Stack Exchange heeft 320.195 keer bekeken (DERDEN, https://blender.stackexchange.com/questions/15964, 23 dec). Het gaat over alle jaren samen, geen maandcijfer.
- De antwoorden daar zijn losse tips. Wij geven een volgorde plus de reden, uit Blenders eigen broncode en foutmelding 45493 (open op 23 dec, GEZIEN).
- Eigen punt: "schaal toepassen" helpt volgens de broncode (4.5 en main) niet vanzelf, want Blender rekent al met de maat in de scene. Echt groter maken kan wel helpen (melding 84609).

## Nagekeken
- Menu's en knoppen tegen de handleiding 4.5, 5.0 en 5.3; namen in Transfer Mesh Data ook tegen de broncode.
- HTML sluit goed, alle eigen links en ankers bestaan, JSON klopt, lokale kopie geeft overal 200. De twee links naar projects.blender.org geven 403 op curl voor de gewone pagina (de API gaf wel antwoord): eenmaal in de browser aanklikken.
- Meetlink: `utm_source=gids-bone-heat`, medium `gids`, campagne `click-bind`.

## Niet gedaan
- De gratis stappen zijn niet in Blender uitgevoerd; dat staat ook eerlijk op de pagina. De beginmaat 0.01 m voor de voxels is een GOK op basis van 10,8 mm in Click Bind bij een VRoid-figuur.
- De pagina is niet met eigen ogen bekeken (geen Chrome voor agents). Keurder: bekijk hem breed en op telefoonmaat, vooral de tekening met drie plaatjes.
- Let op: `/click-bind/` mikt met zijn titel op dezelfde zoekzin. Laat die nu staan; kijk na een paar weken in Search Console welke van de twee Google toont.
