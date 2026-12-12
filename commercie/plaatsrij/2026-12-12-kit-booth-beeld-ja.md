# Japans beeld 1 voor de gratis printkit op BOOTH (9318023), 12 dec

STATUS: GEPLAATST 12 dec door hoofdchat (beeld 1 en kleurzin, curl GEZIEN: hoofdbeeld 4bd3250d). Was: GEKEURD (blinde test v2 GESLAAGD Gemini 1,0; Daan akkoord bij geslaagde test)

Open KAN-punt uit de trechters: op https://dortus.booth.pm/items/9318023 staat als beeld 1 het Engelse "Free print kit". Nieuw: een Japans droombeeld in de stijl van het gekeurde gratis-vierkant-ja (9296940) en de Pro-beelden (9296907). Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

## Bestand
`marketing/wachtrij/2026-12-12-kit-vierkant-ja-1200x1200.jpg` (1200x1200). Tekst: 机に飾って、好きなポーズに。 / 無料・CC0 STL / 可動フィギュア / 10パーツ・関節9か所・30cm / Click Joints Proで作成. Label レンダー linksonder.

Eerlijk: Blender-render (Click Joints Pro, Figure from rig, 9 gewrichten) van dezelfde CC0-avatar AvatarSample_D als de kit. Het haar is in deze render donkerblauw, in het oude beeld wit; de STL zelf heeft geen kleur.

## Plaatsen (hoofdchat)
1. BOOTH, item 9318023, bewerken: het nieuwe beeld uploaden en als eerste zetten. Het Engelse beeld mag als tweede blijven, of weg (keuze hoofdchat).
2. In de itemtekst, onder de eerste alinea, één regel (Daan, KAN 2): 「画像は色付きのレンダーです。STLデータに色は付いていません（単色で印刷されます）。」
3. Controle: `curl -sL -A 'Mozilla/5.0' https://dortus.booth.pm/items/9318023 | grep -o 'i/9318023/[a-z0-9-]*_base_resized' | head -1` moet een nieuwe id geven, niet 38298976-....

## Keuring
Daan 11 dec (eigen keurder): nieuw 8/8/8, huidig 5/8/5. Enige MOET: blinde test moet slagen. KAN 1 (kop 机に飾って) en KAN 3 (Click Joints Proで作成 op het beeld) verwerkt in versie 2; KAN 2 (regel over kleur in de itemtekst) staat bij Plaatsen.
Blinde test v2 (organisatie/blindtest/uitslag/click-joints-kit-booth-droom-hoofdbeeld-2026-12-11-2105.md): GESLAAGD, Gemini gemiddeld 1,0 (2 rondes plek 1); huidig 1,5. Mistral 402, deed niet mee.
KAN open: Gemini vraagt in elke ronde om een foto van een echte print en noemt 30 cm groot voor een bureau. Een echte printfoto kan alleen van Thijs of een koper komen.
