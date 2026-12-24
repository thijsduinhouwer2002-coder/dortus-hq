# V23 · itch-devlog gratis Click Joints, do 24 dec 16:00 NL · CONCEPT, niets geplaatst
Vervangt post 1 uit `n4-kerstposts.md`. Plek: https://thijs-dortus.itch.io/click-joints, Devlog, type Update.

## Titel (51 tekens)
Bend our robot, then check your own VRoid character

## Tekst (HTML, via de bronweergave van de itch-editor)
<<<
<p>Hi,</p>
<p>Two free things to play with over Christmas. Both run in your browser, no Blender needed.</p>
<p><strong><a href="https://dortus.com/click-joints/try/?utm_source=itch-devlog-xmas&utm_medium=social">Bend our robot</a></strong><br>Tap a knee or elbow and drag. Then take the whole robot apart and look at the joints inside.</p>
<p><strong><a href="https://dortus.com/click-joints/joint-check/?utm_source=itch-devlog-xmas&utm_medium=social">Check your own VRoid character</a></strong><br>Drop in your .vrm and see which joints Click Joints Pro would likely place. The file stays on your computer. It's an estimate, and not every character gets every joint. Clothes matter most: a short skirt usually works better than a long coat.</p>
<p>Is your character wearing trousers? Open the legs a little in Blender before you run Pro. One of our test characters went from 3 to 7 of the 9 joints that way. <a href="https://dortus.com/click-joints/vroid/?utm_source=itch-devlog-xmas&utm_medium=social#legs">Here are the steps</a>.</p>
<p>The free version on this page places ball joints and pins one at a time. Pro reads your character's rig, tries up to nine joints in one click, and adds hinges for the knees and elbows. Check every joint before you print, even if you see no warning.</p>
<p><a href="https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=itch-devlog-xmas&utm_medium=social">Click Joints Pro</a> is 30% off on Gumroad, Personal and Studio. No code needed. The sale ends December 26.</p>
<p>What did the check say about your character? Tell me in the comments.</p>
<p>Dortus</p>
>>>

## Beeld (boven de tekst, na "Hi,")
`C:/Users/thijs/Projects/dortus-hq/organisatie/codex/team/rollen-2112/d73-proefpagina/try/og.jpg` (1200x630, byte voor byte gelijk aan de live og.jpg, zelf bekeken: robot met gebogen knie en elleboog).
Alt: `3D render of a toy robot with a bent knee and elbow. The joints are gold.` Bijschrift: `3D render, not a photo of a print.`

## Wat nu waar is (curl 24 dec, 13:36 tot 13:40 NL)
- GEZIEN Gumroad: XMAS30, 30%, geldig op Personal en Studio, staat vanzelf op de pagina zonder code in de link. Eind 2026-12-27T05:59Z = 27 dec 06:59 NL = 26 dec 21:59 in Californië. Daarom "ends December 26".
- GEZIEN dortus.com/click-joints/: "Pro Personal and Studio · 30% off on Gumroad · Dec 22–26", met links naar de robot en de check. Superhive niet gekeken en niet genoemd.
- GEZIEN alle vier de links 200. 3 naar 7 van 9 staat op /vroid/#legs: een figuur, Pro 1.2.30, Blender 5.3, 30 cm.
- De Pro-link gaat rechtstreeks naar Gumroad, zodat een verkoop de bron houdt. `itch-devlog-xmas` staat al in `meters/bronnen.py` (telt bezoek op dortus.com en verkopen op Gumroad).
- Om 15:55 nog een keer: `curl -sL https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -c XMAS30` moet minstens 1 geven.

## Eigen keuring: JA, 8 (geen aparte keurder)
- Goed: opent met iets wat je meteen kunt doen, Pro pas in alinea 5, geen bedrag, geen printclaim, eerlijk over kleding en gemiste gewrichten. Overlapt niet met de devlogs van 10 en 11 dec (nieuwe versie met korting; stuur je figuur op).
- Zwakker: drie links voor Pro is veel. Moet het korter, haal dan de broekalinea weg. Het robotbeeld is kaal paars, maar wel precies wat je na de klik ziet.
- Los hiervan: devlog 0.1.9 zegt nog "25% off until December 17 with code FREE2PRO" en komt direct onder deze post te staan. Vervangtekst staat klaar in `m62-itch-2312.md` punt 3.
