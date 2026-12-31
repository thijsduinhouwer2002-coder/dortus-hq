"""Meting per bron en per knop (conversie; 10 dec 2026, uitgebreid 11 dec).

Per utm_source: bezoek op dortus.com (Amami, bezoeken met die utm_source) en betaalde verkopen op Gumroad
(Gumroad /v2/sales: vers uit de API als GUMROAD_ACCESS_TOKEN er is, anders uit organisatie/meten/verkopen.csv
die scorebord.py schrijft). Per knop op dortus.com: kliks (Amami-events), en koop-gumroad-pro en -studio samen ook per plek.
Plus Superhive-verkopen uit organisatie/meten/verkopen-superhive.csv (met de hand).
Schrijft meters/bronnen.md en meters/bronnen.csv (datum, bron, maat, waarde, label), en meters/nieuwe-paginas.md.

Draait in de workflow Scorebord (06:41 UTC, na scorebord.py) en in de workflow Bronnen (19:50 UTC, alleen dit
script), met dezelfde leessleutels. Lokaal: python3 meters/bronnen.py --droog (schrijft niets; zonder sleutels
staat bezoek op onbekend en komen verkopen uit verkopen.csv). Alleen GEZIEN-cijfers; wat niet te meten is staat
er als "niet meetbaar". Nooit gegevens van kopers: alleen datum, bedrag en utm_source.
"""
import csv
import datetime as dt
import os
import re
import sys
import urllib.request

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HIER)
sys.path.insert(0, os.path.join(REPO, "organisatie", "controle"))
import scorebord_amami as amami  # noqa: E402

import echt  # noqa: E402
import nieuwe_paginas  # noqa: E402
import proef_hulppagina  # noqa: E402

START = dt.date(2026, 12, 10)  # eerste bronnen live op 10 dec; nulmeting die avond
try:
    from zoneinfo import ZoneInfo
    TZ = ZoneInfo("Europe/Amsterdam")
except Exception:  # noqa: BLE001  (Windows zonder tzdata; december = UTC+1)
    TZ = dt.timezone(dt.timedelta(hours=1))

# bron: (waar de link staat, waar hij landt). Landt: "dortus" (Amami telt bezoek), "gumroad" (alleen verkopen
# tellen), "elders" (extensions.blender.org, itch, Superhive: wij zien bezoek noch verkoop per bron).
BRONNEN = {
    "gumroad-free-gif": ("Gumroad gratis, onder de GIF (10 dec)", "gumroad"),
    "itch-free-gif": ("itch gratis, onder de GIF (10 dec)", "gumroad"),
    "docs-gif": ("dortus.com docs, onder de film (10 dec)", "gumroad"),
    "dortus-already-free": ("dortus.com/click-joints, regel voor wie de gratis al heeft (10 dec)", "gumroad"),
    "dortus-free-kit-top": ("dortus.com/avatar/free-kit, Pro-stap (10 dec)", "gumroad"),
    "social-gif": ("TikTok en YouTube Shorts, staande film (10 dec)", "dortus"),
    "outreach-mail": ("reply-first mails", "gumroad"),
    "reddit-blender-film": ("r/blender, film gratis tegen Pro (10 dec)", "dortus"),
    "itch-devlog": ("itch-devlogs gratis Click Joints (10 en 11 dec)", "gumroad"),
    "pro-demo": ("antwoord op een Pro demo-mail (11 dec)", "gumroad"),
    "superhive-pro-demo": ("Superhive Pro, Pro demo-alinea (11 dec)", "dortus"),
    "gumroad-download": ("Gumroad gratis: bon en Content-pagina (11 dec)", "gumroad"),
    "itch-download": ("itch gratis: download-tekst, als die plek er is (11 dec)", "gumroad"),
    "koper-review": ("reviewvraag aan kopers, link naar Gumroad Pro (11 dec)", "gumroad"),
    "gumroad-twijfel": ("Gumroad Pro, twijfelblok, link naar de gratis versie (11 dec)", "elders"),
    "superhive-twijfel": ("Superhive Pro, twijfelblok, link naar de gratis versie (11 dec)", "elders"),
    "itch-twijfel": ("itch Pro, twijfelblok, link naar de gratis versie (11 dec)", "elders"),
    "gumroad-docs": ("Gumroad Pro, link naar de docs (11 dec)", "dortus"),
    "superhive-docs": ("Superhive Pro, link naar de docs (11 dec)", "dortus"),
    "itch-docs": ("itch Pro, link naar de docs (11 dec)", "dortus"),
    "press-kit": ("dortus.com/click-joints/press, links naar Gumroad (11 dec)", "gumroad"),
    "gids-ai3d": ("dortus.com gids Meshy of Tripo, Pro- en gratis-knop (11 dec)", "gumroad"),
    "gids-mixamo": ("dortus.com gids Mixamo, Pro- en gratis-knop en bron (11 dec)", "gumroad"),
    # PRO-2112-L: Pro-kaart op /avatar/gids/vrchat-avatar-figure/ (live sinds 7 dec); valt niet onder dortus-gids-
    "dortus-vrchat-figure": ("dortus.com gids VRChat-figuur, Pro-kaart (7 dec)", "gumroad"),
    # vraag aan gratis gebruikers, dortus.com/click-joints/feedback/ (14 dec); de pagina zelf heeft geen Pro-link
    "docs-feedback": ("dortus.com docs, regel naar de vraag aan gratis gebruikers (14 dec)", "dortus"),
    "free-kit-feedback": ("dortus.com/avatar/free-kit, regel naar de vraag (14 dec)", "dortus"),
    "kit-readme-feedback": ("README van de gratis printkit, regel naar de vraag (14 dec)", "dortus"),
    "gumroad-free-feedback": ("Gumroad gratis: Content-pagina, regel naar de vraag (plaatsrij 14 dec)", "dortus"),
    "itch-free-feedback": ("itch gratis: download-tekst, regel naar de vraag (plaatsrij 14 dec)", "dortus"),
    # Japanse teksten bij lange video's en nieuwe plekken, 25 dec
    "yt-demo-pro-ja": ("YouTube Yte--ysR1ZI, Japanse beschrijving (25 dec)", "dortus"),
    "yt-touch-ja": ("YouTube UtrFjU8r1aY, Japanse beschrijving, naar /touch/ (25 dec)", "dortus"),
    "yt-touch-ja-avatar": ("YouTube UtrFjU8r1aY, Japanse beschrijving, naar /ja/avatar/ (25 dec)", "dortus"),
    "yt-rig-figuur-ja": ("YouTube 4-3l3MZZWPc, Japanse beschrijving (25 dec)", "dortus"),
    "yt-cuts-helm-ja": ("YouTube J8pO7x3YKdE, Japanse beschrijving (25 dec)", "dortus"),
    "yt-cuts-helm-ja-gids": ("YouTube J8pO7x3YKdE, Japanse beschrijving, naar de cosplaygids (25 dec)", "dortus"),
    "yt-hinge-ja": ("YouTube m3sNvDOJYQ0, Japanse beschrijving (25 dec)", "dortus"),
    "zenn-boolean": ("Zenn-artikel over Blender-booleans (25 dec)", "dortus"),
    "vtuber-nook": ("VTuber Nook, gewrichtencheck (25 dec)", "dortus"),
    "dortus-gids-compare": ("dortus.com vergelijkingsgids (25 dec)", "dortus"),
    "yt-knip-besch": ("YouTube _jYrQXgm4qU, beschrijving, naar /click-cuts/ (25 dec)", "dortus"),
    "yt-knip-reactie": ("YouTube _jYrQXgm4qU, vaste reactie, naar /click-cuts/gids/split-model-3d-print-blender/ (25 dec)", "dortus"),
    "yt-demo-pro-besch": ("YouTube Yte--ysR1ZI, beschrijving, naar /avatar/ (25 dec)", "dortus"),
    "yt-demo-pro-reactie": ("YouTube Yte--ysR1ZI, vaste reactie, naar /click-joints/joint-check/ (25 dec)", "dortus"),
    "yt-demo-pro-reactie-ja": ("YouTube Yte--ysR1ZI, vaste reactie, Japanse regel, naar /ja/click-joints/joint-check/ (25 dec)", "dortus"),
    "yt-rig-figuur-besch": ("YouTube 4-3l3MZZWPc, beschrijving, naar /click-joints/gids/articulated-figure-3d-print-blender/ (25 dec)", "dortus"),
    "yt-rig-figuur-reactie": ("YouTube 4-3l3MZZWPc, vaste reactie, naar /click-joints/ (25 dec)", "dortus"),
    "yt-rig-figuur-reactie-ja": ("YouTube 4-3l3MZZWPc, vaste reactie, Japanse regel, naar /ja/avatar/ (25 dec)", "dortus"),
    "yt-hinge-besch": ("YouTube m3sNvDOJYQ0, beschrijving, naar /click-joints/gids/hinge-joint-3d-print-blender/ (25 dec)", "dortus"),
    "yt-hinge-reactie": ("YouTube m3sNvDOJYQ0, vaste reactie, naar /click-joints/try/ (25 dec)", "dortus"),
    "yt-hinge-reactie-ja": ("YouTube m3sNvDOJYQ0, vaste reactie, Japanse regel, naar /ja/click-joints/vroid/ (25 dec)", "dortus"),
    "yt-articulated-besch": ("YouTube mpR4AGRZDs8, beschrijving, naar /click-joints/gids/make-model-poseable-3d-print/ (25 dec)", "dortus"),
    "yt-articulated-reactie": ("YouTube mpR4AGRZDs8, vaste reactie, naar /click-joints/free/ (25 dec)", "dortus"),
    "yt-zoek-hinge-besch": ("YouTube 22MkDDqF-9M, beschrijving, naar /click-joints/gids/hinge-joint-3d-print-blender/ (25 dec)", "dortus"),
    "yt-zoek-hinge-reactie": ("YouTube 22MkDDqF-9M, vaste reactie, naar /click-joints/gids/make-model-poseable-3d-print/ (25 dec)", "dortus"),
    "yt-touch-besch": ("YouTube UtrFjU8r1aY, beschrijving, naar /touch/ (25 dec)", "dortus"),
    "yt-touch-reactie": ("YouTube UtrFjU8r1aY, vaste reactie, naar /touch/help/ (25 dec)", "dortus"),
    "yt-touch-reactie-ja": ("YouTube UtrFjU8r1aY, vaste reactie, Japanse regel, naar /touch/ (25 dec)", "dortus"),
    "yt-cuts-helm-besch": ("YouTube J8pO7x3YKdE, beschrijving, naar /click-cuts/ (25 dec)", "dortus"),
    "yt-cuts-helm-reactie": ("YouTube J8pO7x3YKdE, vaste reactie, naar /click-cuts/gids/cosplay-prop-3d-print-blender/ (25 dec)", "dortus"),
    "madewithvrm": ("Made with VRM, gewrichtencheck, project 158 (25 dec)", "dortus"),
    "steam-vroid": ("Steam-gids bij VRoid Studio, link onderaan (25 dec)", "dortus"),
    "vrchat-forum": ("VRChat-forum, Tools, gewrichtencheck (25 dec)", "dortus"),
    "yt-vrm-stl-besch": ("YouTube, film VRM naar STL, besch (25 dec)", "dortus"),
    "yt-vrm-stl-besch-ja": ("YouTube, film VRM naar STL, besch-ja (25 dec)", "dortus"),
    "yt-vrm-stl-check": ("YouTube, film VRM naar STL, check (25 dec)", "dortus"),
    "yt-vrm-stl-check-ja": ("YouTube, film VRM naar STL, check-ja (25 dec)", "dortus"),
    "yt-vrm-stl-reactie": ("YouTube, film VRM naar STL, reactie (25 dec)", "dortus"),
    "yt-vrm-stl-reactie-ja": ("YouTube, film VRM naar STL, reactie-ja (25 dec)", "dortus"),
    "booth-touch": ("BOOTH, gratis Click Together (25 dec)", "dortus"),
    "booth-touch-avatar": ("BOOTH, gratis Click Together naar BOOTH Pro (25 dec)", "booth"),
    "gumroad-touch": ("Gumroad, gratis Click Together (dec)", "dortus"),
    "gumroad-touch-help": ("Gumroad, gratis Click Together, hulppagina", "dortus"),
    "gumroad-touch-pro": ("Gumroad, gratis Click Together naar Pro", "gumroad"),
    "gumroad-touch-free": ("Gumroad, gratis Click Together naar Click Joints Free", "elders"),
    "itch-touch": ("itch, gratis Click Together", "dortus"),
    "itch-touch-help": ("itch, gratis Click Together, hulppagina", "dortus"),
    "itch-touch-free": ("itch, gratis Click Together naar Click Joints Free", "elders"),
    "itch-touch-pro": ("itch, gratis Click Together naar Pro", "elders"),
    "booth-winkel": ("BOOTH, winkelpagina, veld website", "dortus"),
    "yt-short-vrm-1": ("YouTube Short, VRM naar STL, deel 1 (dec)", "dortus"),
    "yt-short-vrm-2": ("YouTube Short, VRM naar STL, deel 2 (dec)", "dortus"),
    "yt-short-vrm-3": ("YouTube Short, VRM naar STL, deel 3 (dec)", "dortus"),
    "yt-short-touch-1": ("YouTube Short, twee karakters, handen (dec)", "dortus"),
    "cgbox": ("CGbox, tip Click Together (28 dec)", "dortus"),
    "modelinghappy": ("MODELING HAPPY, tip (dec)", "dortus"),
    "freesoft100": ("Freesoft 100, inzending Click Together (dec)", "dortus"),
    "addonradar-touch": ("Addon Radar, Click Together (dec)", "dortus"),
    "vtubernook-touch": ("VTuber Nook, Click Together (jan)", "dortus"),
    "cgdive-touch": ("CGDive Add-on Directory, Click Together (jan)", "dortus"),
    "bn-touch": ("BlenderNation, Click Together (jan)", "dortus"),
    "cgpress-touch": ("CGPress, Click Together (jan)", "dortus"),
    "yt-touch-gids": ("YouTube, handenvideo naar de gids (dec)", "dortus"),
    "yt-touch-gids-ja": ("YouTube, handenvideo naar de gids, Japans (dec)", "dortus"),
    "x-touch-clip": ("X, korte clip Click Together (jan)", "dortus"),
    "x-touch-reactie": ("X, reactie onder de clip Click Together (jan)", "dortus"),
    "extensions-feedback": ("Blender Extensions beschrijving, regel naar de vraag (plaatsrij 14 dec)", "dortus"),
    # live op itch en BOOTH (curl 21 dec 21:02-21:06 NL), stonden nog niet in de meter (v3-v4-2112.md)
    "itch": ("gedeeld: itch gratis Click Joints (docs #from-rig) en itch STL splitter (tools/split, Gumroad Split Pro)", "dortus"),
    "itch-docs-gids": ("itch Pro, link naar de docs (#first-figure)", "dortus"),
    "itch-free": ("itch gratis, Pro-alinea naar Gumroad Pro (21 dec)", "gumroad"),
    "itchio": ("gedeeld: itch Click Joints Pro (Studio-link, gratis kit) en itch Click Cuts (dortus.com/ja/click-cuts, BOOTH)", "gumroad"),
    "itch-pro-free": ("itch Pro, link naar de gratis versie op itch", "elders"),
    "itch-pro-vergelijk": ("itch Pro, vergelijking, link naar de gratis versie op itch", "elders"),
    # nieuwe winkelteksten, winkelset 22 dec (teksten in ontwerp/winkelset/teksten/); tellen zodra ze geplaatst zijn
    "superhive-pro-docs": ("Superhive Pro, nieuwe tekst, links naar de docs (winkelset 22 dec)", "dortus"),
    "itch-pro-docs": ("itch Pro, nieuwe tekst, links naar de docs (winkelset 22 dec)", "dortus"),
    "itch-pro": ("itch Pro, nieuwe tekst, Studio-link naar Gumroad (winkelset 22 dec)", "gumroad"),
    "gumroad-free-docs": ("Gumroad gratis, nieuwe tekst, link naar de docs (winkelset 22 dec)", "dortus"),
    "gumroad-profiel": ("Gumroad-profiel, links naar gratis, Pro en de gratis kit (winkelset 22 dec)", "gumroad"),
    "gumroad-vroid": ("Gumroad Pro, stap 1, link naar de VRoid-gids (winkelset 22 dec)", "dortus"),
    "gumroad-pro-docs": ("Gumroad Pro, Beginner guide, link naar de docs", "dortus"),
    "gumroad-quickstart": ("Gumroad Pro, installeren, link naar de docs", "dortus"),
    "gumroad-pro": ("Gumroad Pro, link naar de gratis VRoid-kit op Gumroad", "gumroad"),
    "gumroad-pro-free": ("Gumroad Pro, link naar de gratis versie op Gumroad", "gumroad"),
    "gumroad-free": ("Gumroad gratis, Pro-alinea naar Gumroad Pro", "gumroad"),
    "gumroad-bundel-bind": ("Gumroad-bundel, link naar Click Bind", "gumroad"),
    "gumroad-bundel-pro": ("Gumroad-bundel, link naar Gumroad Pro", "gumroad"),
    "gumroad-bundel-docs": ("Gumroad-bundel, link naar de docs (winkelset 22 dec)", "dortus"),
    "booth-ja-pro": ("BOOTH Pro (JA), links naar dortus.com/ja, Gumroad Pro en BOOTH gratis", "dortus"),
    "booth": ("gedeeld: zoekproef poppen op BOOTH Pro naar dortus.com/ja/click-joints/docs (22 dec) en Studio-link naar Gumroad", "dortus"),
    "booth-free-cj": ("BOOTH gratis (JA), links naar Gumroad Pro en BOOTH Pro", "gumroad"),
    # kerstpost op itch (devlog, 24 dec), landt op dortus.com/click-joints (n4-kerstposts.md)
    "itch-devlog-xmas": ("itch-devlog kerst, link naar dortus.com/click-joints (24 dec)", "dortus"),
    "yt-community-2212": ("YouTube-communitybericht, kanaallink naar Gumroad Pro (22 dec)", "gumroad"),
    "dortus-kerst-home": ("Kortingsregel op voorpagina van dortus.com, rechtstreeks naar Gumroad (22 dec)", "gumroad"),
    "dortus-kerst-cj": ("Kortingsregel op /click-joints/ van dortus.com, rechtstreeks naar Gumroad (22 dec)", "gumroad"),
    "dortus-kerst-avatar": ("Kortingsregel op /avatar/ van dortus.com, rechtstreeks naar Gumroad (22 dec)", "gumroad"),
    "dortus-kerst-docs": ("Kortingsregel op docs van dortus.com, rechtstreeks naar Gumroad (22 dec)", "gumroad"),
    "vtresources": ("VTResources, VTuber-lijst, link gratis versie (22 dec)", "gumroad"),
    "printer-tools": ("printer.tools, link gratis versie (22 dec)", "gumroad"),
    "yt-kanaal": ("YouTube-kanaallink, rechtstreeks naar Gumroad Pro (22 dec)", "gumroad"),
    "ja-gids-bone-heat": ("Hulppagina Bone Heat Weighting, Japans, naar Click Bind op BOOTH (23 dec)", "booth"),
    "dortus-kerst-gids": ("Kortingsregel op 19 Engelse paginas van dortus.com, naar Gumroad (23 dec)", "gumroad"),
    "dortus-kerst-taal": ("Kortingsregel op vertaalde paginas van dortus.com, naar Gumroad (23 dec)", "gumroad"),
    "dortus-gratis-hulp": ("Hulppagina voor de gratis Click Joints, naar Pro op Gumroad (23 dec)", "gumroad"),
    "gids-bone-heat": ("Hulppagina Bone Heat Weighting, Engels, naar Click Bind op Gumroad (23 dec)", "gumroad"),
    "yt-knie-2312": ("YouTube Short Knie, link naar dortus.com/yt (23 dec)", "dortus"),
    "youtube-bone-heat": ("YouTube, lange film Bone Heat, link naar de gids (25 dec 15:00)", "dortus"),
    "youtube-bone-heat-bind": ("YouTube, lange film Bone Heat, link naar Click Bind (25 dec 15:00)", "dortus"),
    "yt-lang-figuur": ("YouTube, lange film eigen actiefiguur, robot (eind dec)", "dortus"),
    "dortus-cj-yours": ("Click Joints-pagina: koopknop onder Will it work on your character (23 dec)", "dortus"),
    "yt-lang-vroid": ("YouTube, lange VRoid-film zonder stem (24 dec 13:30)", "dortus"),
    "dortus-cj-try": ("dortus.com/click-joints/try, proefpagina met robot, Pro- en Studio-knop (24 dec)", "gumroad"),
    "dortus-kerst-try": ("Kortingsregel op /click-joints/try/ van dortus.com, rechtstreeks naar Gumroad (24 dec)", "gumroad"),
    # D92 24 dec: vervolgkliks vanaf de gewrichtencheck; utm-door.js geeft een interne link niet door aan Gumroad
    "joint-check": ("dortus.com/click-joints/joint-check, links naar /click-joints/ en /click-joints/free/ (24 dec)", "dortus"),
    # D82, tellen zodra d82-site.patch geplaatst is
    "dortus-avatar": ("dortus.com/avatar, koopknoppen Pro (D82, zodra geplaatst)", "gumroad"),
    "dortus-kit-knop": ("dortus.com/avatar/free-kit, knop Make one of your own avatar (D82, zodra geplaatst)", "gumroad"),
    # D78, YouTube Shorts, landen op dortus.com/yt
    "yt-hips-kat-piloot": ("YouTube Short kat, link naar dortus.com/yt (gepland 28 dec)", "dortus"),
    "yt-face-tekenpop": ("YouTube Short tekenpop, link naar dortus.com/yt (gepland 13 jan)", "dortus"),
    "yt-cut-robot": ("YouTube Short robot nieuw, link naar dortus.com/yt (gepland 16 jan)", "dortus"),
    "yt-fab-robot": ("YouTube Short Robot, hero or henchman (24 dec 20:00)", "dortus"),
    "yt-schaal-2412": ("YouTube Short Schaal, link naar dortus.com/yt (24 dec)", "dortus"),
    "yt-arm-2612": ("YouTube Short Arm, link naar dortus.com/yt (26 dec)", "dortus"),
    "yt-schaal-ja": ("YouTube Short Schaal in het Japans, link naar dortus.com/ja/avatar (27 dec)", "dortus"),
    "yt-winkel-2512": ("YouTube Short met de robotlus, link naar dortus.com/click-joints (25 dec)", "dortus"),
    "lijst-printer-tools": ("aanmelding op printer.tools, link naar dortus.com (dec 2026)", "dortus"),
    "lijst-vtresources": ("aanmelding op vtresources.carrd.co, link naar dortus.com (dec 2026)", "dortus"),
    "o2212-b2": ("BOOTH-antwoord aan maker B2, link naar de docs (22 dec)", "dortus"),
    "free-addon-feedback": ("direct-zip van de gratis add-on, knop naar de vraag (plaatsrij 14 dec)", "dortus"),
}
# voorvoegsels: elke utm_source die zo begint telt als eigen bron, ook als hij hierboven niet staat
VOORVOEGSELS = {"dortus-gids-": ("gidsen op dortus.com, Pro- en gratis-knop (11 dec)", "gumroad"),
                "o2212-": ("outreach 22 dec 2026, eigen link per maker (v1-outreach-2212.md)", "gumroad"),
                "winkel-": ("outreach nieuwe winkel, eigen link per maker (22 tot 24 dec, n3-2212-1345.md)", "gumroad"),
                "pers-": ("nieuwstips aan de pers (11 dec)", "dortus")}
# knoppen op dortus.com (data-umami-event); "winkel" = klik naar een winkel of download
KNOPPEN = {
    "koop-gumroad-pro": ("Koop Pro op Gumroad", True), "koop-gumroad-studio": ("Koop Studio op Gumroad", True),
    "koop-superhive-pro": ("Pro op Superhive", True), "gratis-extensions": ("Gratis versie op Blender Extensions", True),
    "naar-extensions": ("Naar Blender Extensions", True), "gratis-zip": ("Gratis zip downloaden", True),
    "twijfel-gratis": ("Twijfelblok: naar de gratis versie (11 dec)", False),
    "twijfel-demo": ("Twijfelblok: naar de Pro demo (11 dec)", False),
    "results-demo": ("Real results: naar de Pro demo (11 dec)", False),
    "gids-demo": ("Gids: naar de Pro demo (11 dec)", False),
    "naar-resultaten": ("Click Joints-pagina: See the parts Pro made (23 dec)", False),
    "hulp-pro-rig": ("Hulppagina gratis: See what Pro does with a rig (23 dec)", False),
    "hulp-naar-pro": ("Hulppagina gratis: See what Pro does differently (23 dec)", False),
    "hulp-begin": ("Hulppagina gratis: I just installed it (24 dec)", False),
    "hulp-vast": ("Hulppagina gratis: I'm stuck (24 dec)", False),
    "hulp-verder": ("Hulppagina gratis: My first joint worked (24 dec)", False),
    "docs-naar-gids": ("Docs: eerste scherm naar de 4 stappen (11 dec)", False),
    # proefpagina dortus.com/click-joints/try/ (24 dec); stopgrens in rollen-2112/keuring-proefpagina-2412.md, deel 4
    "naar-proef": ("Click Joints-pagina: Try it here, onder de film (24 dec)", False),
    "proef-start": ("Proefpagina: robot aangeraakt en laden begonnen (een keer per bezoek)", False),
    "proef-gewricht": ("Proefpagina: gewricht geplaatst met een tik (elk gewricht een keer per bezoek)", False),
    "proef-alles": ("Proefpagina: Add all 9 joints", False),
    "proef-fout": ("Proefpagina: robot laden mislukt", False),
    "naar-click-joints": ("Naar de Click Joints-pagina (voorpagina, Click Bind en proefpagina samen)", False),
    # D92 24 dec: nieuwe gratis pagina's; per pagina staan ze in meters/nieuwe-paginas.md
    "naar-gewrichtencheck": ("Naar de gewrichtencheck (VRoid-gids en proefpagina samen)", False),
    "gewrichten-check-klaar": ("Gewrichtencheck: eigen figuur nagekeken", False),
    "naar-bone-heat-check": ("Naar de Bone Heat-check (gids en Click Bind-hulp samen)", False),
    "bone-heat-check-klaar": ("Bone Heat-check: eigen bestand nagekeken", False),
    "bone-heat-check-proef": ("Bone Heat-check: ons voorbeeld bekeken", False),
    "naar-bind-help": ("Click Bind-pagina: naar de hulppagina", False),
    "naar-gids-bone-heat": ("Click Bind-hulp: naar de gids Bone Heat", False),
    "bind-help-mail": ("Click Bind-hulp: mail aan ons", False),
    "naar-tools-maze-puzzle-box": ("Tools: naar het doolhofdoosje", False),
    "mazepuzzlebox-klaar": ("Doolhofdoosje: eerste doosje gemaakt (gaat vanzelf bij openen, dus geen gebruik)", False),
    "mazepuzzlebox-melding": ("Doolhofdoosje: foutmelding getoond", False),
    "mazepuzzlebox-download": ("Doolhofdoosje: STL gedownload", False),
    "naar-tools": ("Naar het overzicht van de tools", False),
    "naar-tools-hinge-box": ("Naar tool hinge box", False),
    "naar-tools-fit": ("Naar tool fit", False),
    "naar-gratis": ("Naar de gratis Click Joints (alle pagina's samen)", False),
    "naar-click-bind": ("Naar de Click Bind-pagina (alle pagina's samen)", False),
    # 28 dec: eigen pagina's voor Click Flex en Click Grip
    "naar-click-flex": ("Naar de Click Flex-pagina (voorpagina en Click Grip samen)", False),
    "naar-click-grip": ("Naar de Click Grip-pagina (voorpagina en Click Flex samen)", False),
    "koop-gumroad-flex": ("Koop Click Flex op Gumroad", True),
    "koop-gumroad-grip": ("Koop Click Grip op Gumroad", True),
    "film-start": ("Film gestart op de Click Flex- of Click Grip-pagina", False),
    "naar-docs": ("Naar de docs (alle pagina's samen)", False),
    "mail-link": ("Link naar jezelf mailen (telefoon)", False),
    "naar-werkt-het": ("Naar de testuitslagen (D82, zodra geplaatst)", False),
    "pro-demo-mail": ("Mail voor een Pro demo (11 dec)", False),
    "demo-na-check": ("Mail voor een Pro demo na de gewrichtencheck (24 dec)", False),
    "demo-na-melding": ("Mail voor een Pro demo bij een foutmelding in de docs (24 dec)", False),
    "print-foto-mail": ("Mail met een printfoto (11 dec)", False),
    "beoordeel-extensions": ("Beoordeel op Extensions", False),
    # antwoorden op dortus.com/click-joints/feedback/ (14 dec), elke klik op een antwoord telt één keer
    "naar-feedback": ("Link naar de vraag aan gratis gebruikers (14 dec)", False),
    "feedback-geprint": ("Vraag gratis: ik heb geprint", False),
    "feedback-vast-blender": ("Vraag gratis: vastgelopen in Blender", False),
    "feedback-twijfel-model": ("Vraag gratis: weet niet of het op mijn model werkt", False),
    "feedback-geen-printer": ("Vraag gratis: nog geen printer", False),
    "feedback-gratis-genoeg": ("Vraag gratis: de gratis versie is genoeg", False),
    "feedback-anders": ("Vraag gratis: iets anders", False),
    "feedback-tekst": ("Vraag gratis: tekst verstuurd (tekst zelf alleen in Amami, niet in de repo)", False),
}
PLEKKEN = {"docs-gif": "docs-gif", "already-free": "dortus-already-free", "onder-download": "dortus-free-kit-top", "yours": "dortus-cj-yours", "demo": "dortus-cj-try"}
CSV = os.path.join(HIER, "bronnen.csv")
MD = os.path.join(HIER, "bronnen.md")
VERKOPEN = os.path.join(REPO, "organisatie", "meten", "verkopen.csv")
SUPERHIVE = os.path.join(REPO, "organisatie", "meten", "verkopen-superhive.csv")
UA = "dortus-meter/1.0"


FILM = "film-"
FILM_KOOP = ("koop-gumroad-click-cuts",)


def soort(b):
    if b in BRONNEN:
        return BRONNEN[b]
    if b.startswith(FILM):
        return (f"kort adres dortus.com/{b[len(FILM):]} in een filmpje", "dortus")
    for v, w in VOORVOEGSELS.items():
        if b.startswith(v):
            return w
    return ("andere bron (niet door ons gezet of ouder)", "dortus")


def dagen():
    d, eind = START, dt.datetime.now(TZ).date()
    while d <= eind:
        yield d
        d += dt.timedelta(days=1)


def site_id():
    req = urllib.request.Request("https://dortus.com/", headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            html = r.read().decode("utf-8", "replace")
    except Exception:  # noqa: BLE001
        return None
    m = re.search(r'data-website-id="([0-9a-f-]{36})"', html)
    return m.group(1) if m else None


def lijst(r):
    return r.get("data", []) if isinstance(r, dict) else r


def amami_dagen(rijen, noten, oud=()):
    """Per dag (Amami bewaart 7 dagen): bezoek per utm_source, kliks per knop, koop-gumroad-pro per plek.
    oud = sleutels die al in bronnen.csv staan."""
    sleutel = os.environ.get("AMAMI_API_KEY", "").strip()
    if not sleutel:
        noten.append("Bezoek en kliks: onbekend, geen AMAMI_API_KEY (alleen in de workflows Scorebord en Bronnen).")
        return False
    site = site_id()
    if not site:
        noten.append("Bezoek en kliks: onbekend, website-id niet gevonden op dortus.com.")
        return False
    nu = dt.datetime.now(TZ)
    for dag in dagen():
        if dag < nu.date() - dt.timedelta(days=amami.AMAMI_DAGEN):
            continue
        begin = dt.datetime.combine(dag, dt.time(0), TZ)
        eind = min(begin + dt.timedelta(days=1), nu)
        bereik = {"startAt": int(begin.timestamp() * 1000), "endAt": int(eind.timestamp() * 1000) - 1}
        d = dag.isoformat()
        q = lijst(amami.amami_get(f"/websites/{site}/metrics", dict(bereik, type="query", limit=500), sleutel))
        if isinstance(q, list):
            tel = {b: 0 for b, (_, land) in BRONNEN.items() if land == "dortus"}
            for x in q:
                if isinstance(x, dict):
                    b = (amami.utm_uit_query(x.get("x") or "") or "").strip().lower()
                    if b and b != "(geen)":
                        tel[b] = tel.get(b, 0) + int(amami.getal_uit(x.get("y")) or 0)
            for b, n in tel.items():
                rijen[(d, b, "bezoek dortus.com")] = (n, "GEZIEN, Amami (bezoeken met deze utm_source)")
        else:
            noten.append(f"Bezoek {d}: Amami niet leesbaar.")
        e = lijst(amami.amami_get(f"/websites/{site}/metrics", dict(bereik, type="event", limit=200), sleutel))
        if isinstance(e, list):
            tel = {k: 0 for k in KNOPPEN}
            for x in e:
                if isinstance(x, dict) and x.get("x"):
                    tel[str(x["x"])] = tel.get(str(x["x"]), 0) + int(amami.getal_uit(x.get("y")) or 0)
            for k, n in tel.items():
                rijen[(d, "knop:" + k, "kliks")] = (n, "GEZIEN, Amami event")
            nieuwe_paginas.meet_dag(rijen, noten, d, tel, oud, nu.date(), lambda ev: lijst(amami.amami_get(
                f"/websites/{site}/event-data/values", dict(bereik, eventName=ev, event=ev, propertyName="pagina"), sleutel)))
        else:
            noten.append(f"Kliks per knop {d}: Amami niet leesbaar.")
        # Meter 21 dec (meetgat 8): Pro en Studio samen per plek; de bron (utm_source) is voor beide links gelijk
        plek, gelezen = {}, []
        for ev in amami.KOOP_EVENTS:
            p = lijst(amami.amami_get(f"/websites/{site}/event-data/values",
                                      dict(bereik, eventName=ev, event=ev, propertyName="plek"), sleutel))
            if isinstance(p, list):
                gelezen.append(ev)
                for w, n in amami.plek_rijen(p):
                    plek[w] = plek.get(w, 0) + n
        if gelezen:
            for w, b in PLEKKEN.items():
                rijen[(d, b, "kliks naar Gumroad")] = (plek.get(w, 0), f"GEZIEN, Amami event {' en '.join(gelezen)}, plek {w}")
        # Meter 31 dec: kliks naar de winkel per filmpje. utm-door.js zet de bron op de koopknop (eigenschap "bron").
        for ev in FILM_KOOP:
            p = lijst(amami.amami_get(f"/websites/{site}/event-data/values",
                                      dict(bereik, eventName=ev, event=ev, propertyName="bron"), sleutel))
            if isinstance(p, list):
                for b in [k[1] for k in rijen if k[0] == d and k[1].startswith(FILM) and k[2] == "bezoek dortus.com"]:
                    rijen[(d, b, "kliks naar winkel")] = (0, f"GEZIEN, Amami event {ev}, bron {b}")
                for b, n in amami.plek_rijen(p):
                    b = str(b).strip().lower()
                    if b.startswith(FILM):
                        rijen[(d, b, "kliks naar winkel")] = (n, f"GEZIEN, Amami event {ev}, bron {b}")
    return True


def film_regels(alles):
    """Tabel per filmpje: korte adressen van commercie/filmpjes/filmlink.py (utm_source=film-<woord>)."""
    films = sorted({k[1] for k in alles if k[1].startswith(FILM)})
    gumroad = any(k[2] == "verkopen Gumroad" for k in alles)  # niets gelezen: onbekend, geen 0
    nul = 0 if gumroad else None
    r = ["", "## Per filmpje (kort adres, sinds 31 dec 2026)", "",
         "| Adres | Bezoek | Kliks naar Gumroad | Verkopen | Omzet USD |", "|---|---|---|---|---|"]
    for b in films:
        r.append(f"| dortus.com/{b[len(FILM):]} | {cel(som(alles, b, 'bezoek dortus.com'))} | "
                 f"{cel(som(alles, b, 'kliks naar winkel'))} | {cel(som(alles, b, 'verkopen Gumroad') or nul)} | "
                 f"{cel(som(alles, b, 'omzet Gumroad USD') or nul, True)} |")
    if not films:
        r.append("| nog geen bezoek | 0 | 0 | 0 | 0.00 |")
    return r + ["", "dortus.com/cuts is het algemene adres (profiel, reacties, en de knop \"Send to my computer\"). "
                "Wie de link van telefoon naar computer stuurt, telt twee keer als bezoek."]


def gumroad_rijen(noten):
    try:
        import scorebord_bronnen as sb
        vers = sb.gumroad_verkopen(noten) if os.environ.get("GUMROAD_ACCESS_TOKEN", "").strip() else None
    except Exception as e:  # noqa: BLE001
        noten.append(f"Gumroad vers lezen lukte niet ({type(e).__name__}); verkopen.csv gebruikt.")
        vers = None
    if vers:  # een lege lijst kan niet kloppen (er zijn verkopen): dan verkopen.csv
        return vers, "Gumroad /v2/sales (vers)"
    if not os.path.exists(VERKOPEN):
        noten.append("Verkopen Gumroad: onbekend, geen sleutel en geen organisatie/meten/verkopen.csv.")
        return None, ""
    with open(VERKOPEN, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f)), "Gumroad /v2/sales via verkopen.csv (scorebord.py)"


def gumroad_dagen(rijen, noten):
    alle, bron = gumroad_rijen(noten)
    if alle is None:
        return
    for dag in dagen():
        d = dag.isoformat()
        tel = {b: [0, 0.0] for b, (_, land) in BRONNEN.items() if land != "elders"}  # utm gaat via utm-door.js mee naar Gumroad
        tel.update({k[1]: [0, 0.0] for k in rijen if k[2] == "bezoek dortus.com" and soort(k[1])[1] != "elders"})
        for r in alle:
            b = (r.get("utm_source") or "").strip().lower()
            b = {"digitalproduction-com": "digitalproduction.com"}.get(b, b)  # Gumroad maakt van de punt een streepje
            if r.get("datum") != d or not b or r.get("terug") == "ja":
                continue
            try:
                bedrag = float(r.get("bedrag") or 0)
            except ValueError:
                bedrag = 0.0
            if bedrag > 0:
                t = tel.setdefault(b, [0, 0.0])
                t[0], t[1] = t[0] + 1, t[1] + bedrag
                if r.get("licentie"):  # PRO-2112-I: verkochte Pro-licentie als eigen maat onder dezelfde bron
                    k = (d, b, f"verkopen Gumroad licentie {r['licentie']}")
                    rijen[k] = ((rijen.get(k) or (0,))[0] + 1, f"GEZIEN, {bron}, betaald, niet terugbetaald, variants")
        for b, (n, som) in tel.items():
            rijen[(d, b, "verkopen Gumroad")] = (n, f"GEZIEN, {bron}, betaald, niet terugbetaald")
            rijen[(d, b, "omzet Gumroad USD")] = (round(som, 2), f"GEZIEN, {bron}, bruto")


def superhive_dagen(rijen, noten):
    if not os.path.exists(SUPERHIVE):
        noten.append("Superhive: onbekend, verkopen-superhive.csv ontbreekt.")
        return
    with open(SUPERHIVE, encoding="utf-8", newline="") as f:
        alle = list(csv.DictReader(f))
    for dag in dagen():
        d = dag.isoformat()
        z = [r for r in alle if r.get("datum") == d]
        som = 0.0
        for r in z:
            try:
                som += float(r.get("opbrengst_usd") or 0)
            except ValueError:
                pass
        rijen[(d, "superhive", "verkopen Superhive")] = (len(z), "GEZIEN, verkoopmeldingen (verkopen-superhive.csv, met de hand)")
        rijen[(d, "superhive", "opbrengst Superhive USD")] = (round(som, 2), "GEZIEN, idem, na kosten van Superhive")


def lees_oud():
    oud = {}
    if os.path.exists(CSV):
        with open(CSV, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                oud[(r["datum"], r["bron"], r["maat"])] = (r["waarde"], r["label"])
    return oud


def getal(w):
    try:
        f = float(w)
        return int(f) if f == int(f) else f
    except (TypeError, ValueError):
        return 0


def som(alles, b, m, dag=None):
    ws = [alles[k][0] for k in alles if k[1] == b and k[2] == m and (dag is None or k[0] == dag)]
    return None if not ws else sum(getal(w) for w in ws)


def cel(v, usd=False):
    return "onbekend" if v is None else (f"{v:.2f}" if usd else str(v))


def maak_md(alles, noten, gemeten):
    vandaag = dt.datetime.now(TZ).date().isoformat()
    bronnen = sorted({k[1] for k in alles if not k[1].startswith("knop:") and k[1] != "superhive"} | set(BRONNEN),
                     key=lambda b: (list(BRONNEN).index(b) if b in BRONNEN else 999, b))
    r = ["# Meting per bron en per knop (sinds 10 dec 2026)", "",
         f"Gemeten {gemeten} (Amsterdamse tijd) met `meters/bronnen.py` (workflows Scorebord 06:41 UTC en Bronnen 19:50 UTC). "
         "Alleen GEZIEN-cijfers; per cijfer staat de bron in `meters/bronnen.csv`. Bezoek telt alleen waar de link op dortus.com landt "
         "(Amami); verkopen tellen op Gumroad per utm_source (Gumroad /v2/sales). Waar een link op Blender Extensions, itch of Superhive "
         "landt, zien wij bezoek noch verkoop per bron: daar staat \"niet meetbaar\". Amami bewaart 7 dagen; oudere dagen blijven uit de csv.", *echt.blok(echt.lees(echt.ECHT)), "",
         f"## Per bron (utm_source): sinds 10 dec, en vandaag ({vandaag})", "",
         "| Bron | Waar de link staat | Bezoek dortus.com | Verkopen Gumroad | Omzet USD | Vandaag bezoek | Vandaag verkopen |",
         "|---|---|---|---|---|---|---|"]
    for b in bronnen:
        waar, land = soort(b)
        if land == "elders":
            r.append(f"| {b} | {waar} | niet meetbaar | niet meetbaar | niet meetbaar | niet meetbaar | niet meetbaar |")
            continue
        bz, vk, om = som(alles, b, "bezoek dortus.com"), som(alles, b, "verkopen Gumroad"), som(alles, b, "omzet Gumroad USD")
        bzv, vkv = som(alles, b, "bezoek dortus.com", vandaag), som(alles, b, "verkopen Gumroad", vandaag)
        if bzv is None and bz is not None and any(k[0] == vandaag and k[2] == "bezoek dortus.com" for k in alles):
            bzv = 0  # Amami vandaag gelezen, deze bron niet gezien
        if land == "gumroad" and bz is None:
            bz = bzv = "n.v.t."
        r.append(f"| {b} | {waar} | {cel(bz) if not isinstance(bz, str) else bz} | {cel(vk)} | {cel(om, True)} | "
                 f"{cel(bzv) if not isinstance(bzv, str) else bzv} | {cel(vkv)} |")
    sv, so = som(alles, "superhive", "verkopen Superhive"), som(alles, "superhive", "opbrengst Superhive USD")
    r.append(f"| Superhive (alle bronnen) | superhivemarket.com, met de hand | n.v.t. | {cel(sv)} (Superhive) | "
             f"{cel(so, True)} (na kosten) | n.v.t. | {cel(som(alles, 'superhive', 'verkopen Superhive', vandaag))} |")
    r += ["", f"## Per knop op dortus.com: kliks sinds 10 dec, en vandaag ({vandaag})", "",
          "| Knop (event) | Wat | Naar een winkel | Kliks | Vandaag |", "|---|---|---|---|---|"]
    for k, (wat, winkel) in KNOPPEN.items():
        r.append(f"| {k} | {wat} | {'ja' if winkel else 'nee'} | {cel(som(alles, 'knop:' + k, 'kliks'))} | "
                 f"{cel(som(alles, 'knop:' + k, 'kliks', vandaag))} |")
    extra = sorted({k[1][5:] for k in alles if k[1].startswith("knop:")} - set(KNOPPEN))
    gelezen = som(alles, "knop:koop-gumroad-pro", "kliks", vandaag) is not None  # Amami vandaag gelezen: ontbrekend = 0
    for k in extra:
        v = som(alles, 'knop:' + k, 'kliks', vandaag)
        r.append(f"| {k} | ander event | ? | {cel(som(alles, 'knop:' + k, 'kliks'))} | {cel(0 if v is None and gelezen else v)} |")
    r += ["", "Kliks op koop-gumroad-pro en koop-gumroad-studio samen per plek (oude bronnen van 10 dec; Studio telt mee sinds 21 dec, was tot dan 0):", "", "| Plek | Bron | Kliks |", "|---|---|---|"]
    for w, b in PLEKKEN.items():
        r.append(f"| {w} | {b} | {cel(som(alles, b, 'kliks naar Gumroad'))} |")
    r += film_regels(alles)
    r += proef_hulppagina.regels(alles)
    r += ["", "## Per dag", "", "| Dag | Bron of knop | Maat | Waarde |", "|---|---|---|---|"]
    for d in sorted({k[0] for k in alles}):
        for k in sorted(k for k in alles if k[0] == d and getal(alles[k][0])):
            r.append(f"| {d} | {k[1]} | {k[2]} | {alles[k][0]} |")
    r += ["", "Nullen per dag staan alleen in de csv. Een dag die nog loopt, telt tot het meetmoment."]
    if noten:
        r += ["", "## Noten", ""] + [f"- {n}" for n in noten]
    return "\n".join(r) + "\n"


def main():
    droog = "--droog" in sys.argv
    nieuw, noten = {}, []
    alles = lees_oud()
    amami_dagen(nieuw, noten, alles)
    gumroad_dagen(nieuw, noten)
    superhive_dagen(nieuw, noten)
    if any("(vers)" in label for _, label in nieuw.values()):
        # De volledige lijst is vers gelezen: wat er nu niet meer in staat, is verschoven naar een andere dag of terugbetaald.
        alles.update({k: ("0", label) for k, (w, label) in alles.items()
                      if k not in nieuw and getal(w) and k[2].startswith(("verkopen Gumroad", "omzet Gumroad"))})
    alles.update({k: (str(v[0]), v[1]) for k, v in nieuw.items()})
    gemeten = dt.datetime.now(TZ).strftime("%Y-%m-%d %H:%M")
    md = maak_md(alles, noten, gemeten)
    if droog:
        sys.stdout.buffer.write(md.encode("utf-8"))
        return
    with open(CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["datum", "bron", "maat", "waarde", "label"])
        for k in sorted(alles):
            w.writerow([*k, *alles[k]])
    with open(MD, "w", encoding="utf-8", newline="\n") as f:
        f.write(md)
    nieuwe_paginas.schrijf(alles)
    print(f"bronnen: {len(nieuw)} metingen, {len(noten)} noten")


if __name__ == "__main__":
    main()
