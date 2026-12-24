# Van gratis naar Pro: nachtproef 23 dec 2026

**Status: concept, niets live.** Gemeten in Blender 5.3.0 zonder venster (en de nieuwe toets ook in 4.2.0). Muis en echt schermbeeld zijn niet bekeken, er is niets geprint.

## Waar een nieuwe gebruiker vastliep (GEZIEN)
| Plek | Bewijs | Nu |
|---|---|---|
| Na import is het skelet gekozen, knoppen grijs zonder uitleg | masc_vroid en MoonGirl | tip in het paneel |
| Figuur blijft klein, niemand zegt dat groter beter is | een VRoid-avatar op 160 mm: tweede knie geweigerd; op 280 mm: beide Good fit | tip met de juiste Unit Scale |
| Model van losse stukken heet "watertight" | onze robot, 100 stukken: 16 van 16 plekken geweigerd; na samenvoegen 9 van 9 geprobeerde plekken goed | hoort bij PR 1276 (`in_elkaar`, Make watertight); hier weer weggehaald na keuring D84 |
| Na een geweigerde snede stond er nog "Good fit" | alle vier de avatars | "Last try: nothing was cut." |
| Kopie heette "_gesloten" (Nederlands) | ook in de STL-naam | "_watertight" (ook bij Make watertight in Pro, want die code is gedeeld; Figure from rig houdt de oude naam) |

## Volgorde
1. **0.1.15 gaat gewoon door zoals gekeurd.** Dit is 0.1.16. Daarna eerst PR 1276, dan deze.
2. `site-install.patch` hoort in de map van dortus.com: één alinea onder de downloadknoppen op `/click-joints/`. Na 0.1.15 past hij niet meer (keuring E15): dan opnieuw maken, en pas plaatsen na de proef op `/free/`.
3. README voor de GitHub-repo click-joints staat in `../repo-click-joints/README.md`.

## Meten
`naar-gratis-install`, `install-naar-yours`, `web-github-readme-yours` en `web-github-readme-free` staan in `meters/bronnen.py`. De lopende meting op `/click-joints/free/` (60 bezoeken of 20 januari) blijft gelijk: die pagina is niet aangeraakt. Noteer wel de plaatsdag, want er komt bezoek bij.

## Bewust niet gedaan
- Geen knop in Blender naar een handleiding op dortus.com: daar staat Pro, en dat kan onder regel 6.1 vallen.
- Make watertight dat faalt bij grote gaten, en een cursor naast het model: dat is rekenwerk, voor de thread die figuren test.
