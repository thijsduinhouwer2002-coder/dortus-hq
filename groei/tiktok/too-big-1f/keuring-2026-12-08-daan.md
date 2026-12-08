# Nakeuring TikTok "Too big for your printer? Part 1" zesde versie (#1151, na nee Lotte #1142), di 8 dec 2026, Daan
Wat ik keurde: `groei/tiktok/too-big-1f/` (film-stil.mp4, eerste-beeld.png, BRON.md), commit 4ecf034.
Akkoord: **nee, 7**

Bekeken (GEZIEN): eerste beeld op volle maat, 13 beelden uit de film (elke 1,5 s), beeld op 3 s en 13 s op halve maat. Film 18,97 s, 1080x1920, stil.

## Lottes Moet-punten
| # | Punt Lotte | Nu | Opgelost? |
|---|---|---|---|
| 1 | Blinde test GESLAAGD | Run 47966792233 (01:56 UTC) eindigde groen, maar er staat geen uitslagbestand voor `groei-tiktok-too-big-1f` in `organisatie/blindtest/uitslag/` (ook 1e niet). Waarschijnlijk weer het Gemini-quotum (GOK). | **nee** |
| 2 | Eerste beeld: helm groter en scherper, Part 1 niet over het bewijs, onderste 20% vrij | Helm groot en midden, Part 1 en vraag erboven, onderste 20% leeg. Wel nog duidelijk traptreden van de voxels (horizontale streepjes over de hele helm): oogt als een ruwe scan. | ja, met kanttekening |
| 3 | Geen onleesbare inzoom op een pengat | Inzoom is weg. | ja |

## Nieuw gezien (deel C, als kijker)
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 1 | In het delenbeeld (11 tot 16 s) snijdt de donkere tekstbalk de bovenkant van het rode en groene deel af. Tekst dekt de delen dus wel. | Feit (beeld 13 s) | hoog |
| 2 | Tekst zegt "6 parts", je ziet er 4 groot plus één blauw spikkeltje. Delen 5 en 6 zijn snippers (12 KB en 11 KB in de lijst van de tool). Een printer ziet: de tool maakt snippers. | Feit | hoog |
| 3 | Tekst zegt "Pin holes where they fit, 4 pins in the zip", maar geen pengat en geen pen is te zien. Belofte zonder beeld. | Feit | hoog |
| 4 | Schermopname is nu goed leesbaar op telefoonmaat; eindbeeld met dortus.com/tools/split helder. | Feit | hoog |
| 5 | Cijfers kloppen met de tool: 253 x 275 x 320 mm, A1 256 mm, 6 delen, 4 pennen (GEZIEN in beeld). | Feit | hoog |

## Deel C: goed genoeg?
| Vraag | Cijfer | Waarom, vergeleken met |
|---|---|---|
| Op het niveau van de beste? | 7 | Opbouw en tekst nu sterk. Maar het delenbeeld, de kern van het bewijs, is rommelig: afgesneden door de balk, 2 van de 6 delen onzichtbaar, geen pen te zien. Cleave en SnapSplit (blindtest-set) tonen strakke delen met zichtbare verbindingen. |
| Zou ik stoppen met scrollen? | 7 | Eerste beeld wel duidelijk, wel ruwe helm. |
| Trots? | 7 | |

## Moet
1. Blinde test met uitslag GESLAAGD (zonder uitslag altijd nee, regel).
2. Delenbeeld: tekstbalk mag geen deel raken (delen lager of kleiner).
3. Laat zien wat de tekst belooft: minstens één pengat of pen zichtbaar, of haal die woorden uit dat beeld. En kies een opstelling waarin 6 delen ook als 6 te zien zijn, of zeg het eerlijk ("4 big parts, 2 small"). Een printer of model zonder snippers mag ook.

## Kan
1. Helm gladder (fijnere voxels of meer gladstrijken op alleen het eerste beeld), de traptreden ogen goedkoop.

## Let op
Dit was de nakeuring (Lotte de eerste). Volgens de regel geen derde ronde: de hoofdchat beslist of er een zevende versie komt.
