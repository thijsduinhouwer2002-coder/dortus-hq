# M31, 23 dec 2026: licentie van de VRoid-voorbeeldfiguren

**Uitslag:** "CC0" hoeft niet weg. Onze D, E, F en G zijn de oude alfa-figuren; drie bronnen van derden noemen die CC0. M23 zag het goed, maar het botst niet: de regels in het bestand staan hetzelfde toe. Niet zeker: de eigen pagina van VRoid gaf 403, dus niemand van ons zag de bevestiging bij de maker zelf. Ik ben geen jurist.

## Bewijs
- **In het bestand (GEZIEN, Python):** D, E, F, G: maker "VRoidプロジェクト", licentienaam `Other`, link met `corporate_commercial_use=allow`, `modification=allow`, `redistribution=allow`, `credit=unnecessary`. Onze lokale D, E, F, G zijn byte voor byte gelijk aan die van OpenGameArt. D heet binnenin 千駄ヶ谷渋 (Sendagaya Shibu).
- **OpenGameArt (DERDEN):** "explicitly released by VRoid under CC0". https://opengameart.org/content/vroid-studio-cc0-models. Ook: A, B en C hebben strengere regels, en de D tot G van nu zijn andere modellen.
- **vrm-samples (DERDEN):** citeert de VRoid-hulp ("Copyright is waived") met schermafdruk van D, E, F, G onder CC0. https://github.com/madjin/vrm-samples. Let op: de D op die afdruk is de donkere variant (wit haar), niet onze D.
- **BOOTH 3094418 (DERDEN):** noemt juist onze D (千駄ヶ谷渋) CC0, met de VRoid-hulp als bron. https://booth.pm/en/items/3094418
- **Niet gezien (403, niet omzeild):** vroid.pixiv.help en de licentietekst op hub.vroid.com. Van de link las ik alleen de instellingen.

## Per figuur
| Figuur | Winkelbeeld en film | Bewerkte STL gratis weggeven | Naam noemen |
|---|---|---|---|
| D, E, F, G (alfa, OpenGameArt) | ja | ja | hoeft niet, bron noemen we wel |
| Base, HairSample, D_Darkness (in het bestand staat zelf `CC0`), Shino, Fumiriya | ja | ja | hoeft niet |
| A, B, C en de D tot Z uit VRoid Studio van nu | niet gebruiken voor de regels gelezen zijn | nee, zelfde reden | onbekend; nooit "CC0" noemen |
| Seed-san (alleen in de meting van M27) | ja | ja | **verplicht:** `Seed-san by VirtualCast, Inc., VRM Public License 1.0` |

## Plekken
**Aanpassen (geen fout in rechten; bron of "oude alfa" ontbreekt, zodat een lezer de D van nu voor CC0 houdt).** Site: patch `m31-licentie-2312.patch`, 4 bestanden, past op d25dcd6 (`git apply --check`). OGA = link naar de OpenGameArt-pagina hierboven.
| Plek | Vervangzin, letterlijk |
|---|---|
| click-bind/index.html, onderaan | `Images: AvatarSample_D by VRoid Project, a sample avatar from an early VRoid Studio alpha, listed as CC0 on OpenGameArt.` (OGA; CesiumMan-zin blijft) |
| click-joints/docs, resultaten | `AvatarSample_D by VRoid Project, a sample avatar from an early VRoid Studio alpha, listed as CC0 on OpenGameArt.` (OGA) |
| click-joints/creators, onderaan | `The avatar in the images is a sample avatar from an early VRoid Studio alpha, listed as CC0 on OpenGameArt.` (OGA) |
| gids ai-3d-model-poseable | `The free VRoid sample avatar AvatarSample_D (CC0, from an early VRoid Studio alpha)` |
| Click Bind op Gumroad (live GEZIEN), `gumroad-bind-klaar.html`, itch-concept M11, `winkel-gratis.md`, `uitbrengen.md`, `bind-to-rig/winkel/tekst/` gumroad en superhive | `Pictures: AvatarSample_D by VRoid Project, a sample avatar from an early VRoid Studio alpha, listed as CC0 on OpenGameArt.` (OGA) |
| Click Bind op BOOTH 9410457 (live GEZIEN), `bind-to-rig/winkel/tekst/booth.md` | `・画像のモデル：AvatarSample_D（VRoid Project、初期のVRoid Studioアルファ版、OpenGameArtでCC0として公開）` (CesiumMan-deel blijft) |
| Bijschrift bindfilm M23, Short-tekst M10 | `Model: VRoid AvatarSample_D (early alpha, CC0 via OpenGameArt).` |
| `2026-12-12-droomvideo-vrchat.md` regel 19 (intern, **fout**: "Bron: VRoid Hub") | `Bron: OpenGameArt, VRoid Studio CC0 models (oude alfa).` |

**Klopt, laten staan:** /avatar/free-kit/ (en, ja); de korte "(CC0)" op de andere pagina's: index, tt, llms.txt, avatar (en, ja, ko, zh), de avatar-gidsen, vroid-figure, click-joints vroid en merch, articulated-gids, bone-heat-gids (en, ja). Ook goed: README's van kit D en G (`gratis_readme.py`, `vrij_readme.py`), README van repo-click-joints, `printgids.md`, Gumroad en BOOTH gratis figuur (live GEZIEN), de VRoid-teksten bij de Shorts van week-1218, sjabloon S1 en plaatscontrole (met bron). Printables, Thangs en Cults3D: alleen onze plaktekst gelezen, die klopt. MakeHuman, eigen arm en KayKit: andere figuren, niet nagekeken. Oude plaatsrij-, outreach- en keuringsstukken: wel gezocht op CC0, niet stuk voor stuk beoordeeld.

## Voor de hoofdchat
1. Eén keer in Chrome openen (stond al open in het besluit van 6 dec): https://vroid.pixiv.help/hc/ja/articles/360012381793 en https://vroid.pixiv.help/hc/en-us/articles/4402614652569. Staat D daar onder CC0, dan is dit klaar.
2. Staat daar iets anders, dan "CC0" overal vervangen door: `VRoid sample avatar by VRoid Project. Its file allows commercial use, changes and redistribution, no credit needed.` De CC0-keuze bij Printables, Thangs en Cults3D moet dan ook anders.
3. Teksten hierboven zijn concept: eerst apart laten keuren (Japans ook).
