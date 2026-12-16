# Keuring licentieregel avatars (Click Joints Pro), wo 16 dec 2026 19:46, Lotte
Wat ik keurde: `commercie/plaatsrij/2026-12-16-licentieregel-avatars.md` (Gumroad EN, Superhive EN, BOOTH JA, diff dortus.com/click-joints)
Akkoord: ja

## Deel A: doet het wat beloofd is?
(getoetst tegen de opdracht: 1 tot 3 zinnen per taal, vriendelijk, de vier punten, geen juridisch advies)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Q = 許可します klopt voor alle drie. Kikyo: tabel en tekst "Q. 有体物（グッズ）への利用 / 許可します" (kikyo.txt r. 324-325); Shinano r. 339-340; Milltina r. 338-339. R staat bij alle drie op 権利者に個別に問い合わせて下さい, wat de tekst ook niet beweert. | Feit (pdftotext van de licentie-PDF's in de scratchpad, DERDEN) | hoog | Nieuwe versie van de PDF bij de maker |
| 2 | Verkopen van prints mag echt: A en B zeggen 営利・非営利の目的問わず利用を許可します, en Q zegt 許可します zonder voorwaarde. "allow it there" (printen en de prints verkopen) klopt dus. Kikyo en Shinano vragen bij commercieel gebruik vriendelijk om een bericht op X (geen voorwaarde). | Feit | hoog | |
| 3 | Makers: 権利者 ぽんでろ bij Kikyo en Shinano, ドロス bij Milltina (tekst r. 71 "権利者：ドロス", "作者:DOLOS(ドロス)"). BOOTH-winkels: ポンデロニウム研究所 (subdomein ponderogen) en DOLOS art (GEZIEN in de BOOTH-JSON). "DOLOS" klopt letterlijk. "Ponderogen" is de X-naam en het winkeladres, niet de naam die de maker zelf gebruikt (ぽんでろ = Pondero). Niet fout, wel net naast. | Feit | hoog | |
| 4 | De zin die vervangen wordt staat er echt, met curl 16 dec: Gumroad "The code is GPL-3.0-or-later. You still need the right to print and sell the character itself."; Superhive blok "Licence" met dezelfde zin tussen de Studio-zin en "Have Personal and want to sell?"; BOOTH "・キャラクター自体をプリント・販売する権利は別に必要です。購入したアバターは、その利用規約を確認してください。" onder 利用規約｜License｜이용약관. | Feit | hoog | |
| 5 | Diff: `git apply --check -v` op dortus-site 6d74276 slaagt ("Checking patch click-joints/index.html..." exit 0). `id="avatar-licence"` bestaat nog niet (0 keer), dus het anker is uniek. Site niet aangepast. | Feit | hoog | |
| 6 | Alle vier de punten van de opdracht zitten erin: licentie beslist, VN3 punt Q, Studio dekt alleen de add-on, drie voorbeelden met makersnaam. Geen belofte van juridisch advies; "checked 16 Dec 2026" maakt eerlijk dat het een momentopname is. EN is 3 zinnen, JA 3 punten. | Feit | hoog | |
| 7 | De tekst zegt "sell the prints", niet "sell the files". Goed zo: M en N (herverdelen, ook aangepast) staan bij alle drie op 許可しません, dus STL's van Kikyo verkopen mag niet. Een Studio-koper die "sell what you make" leest kan dat wel denken. | Feit (licentie), vermoeden (lezer) | midden | Vraag van een koper over STL's verkopen |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen persoonsgegevens: geen mailadressen in het bestand (het mailadres van de maker uit de PDF is niet overgenomen), alleen X-namen en winkellinks. `check.py` op het bestand: "Controle openbare repo: OK". | Feit | hoog | 2 |
| 2 | Bronnen met DERDEN en link, datum erbij. Niets beweerd over printen of klikken. | Feit | hoog | 5 |
| 3 | Geen AI in de tekst, geen beloftes over v1.3. | Feit | hoog | 5 |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De opening "Check this before you print an avatar you bought" helpt en schrikt niet af; de oude zin "You still need the right" klonk als een waarschuwing, de nieuwe als een tip met een concreet antwoord. Duidelijk beter dan wat er staat. | | |
| 2 | EN zin 2 is lang (puntkomma, "for example", haakjes) en "allow it there" is wat vaag. | "...look at item Q, グッズ (merchandise). Kikyo and Shinano by Pondero and Milltina by DOLOS allow both there (checked 16 Dec 2026)." | klein |
| 3 | JA: natuurlijk en beleefd Japans, past op BOOTH. さん bij ぽんでろ en ドロス is gewoon en vriendelijk in de VRChat-wereld. "見てください" kan net iets netter, en "プリント" kan ook papier zijn (VN3 punt A noemt 印刷). | "VN3ライセンスの場合は「Q. 有体物（グッズ）への利用」をご確認ください。" en eerste punt "3Dプリント". | klein |

## Deel C: is het goed genoeg?
Geen hoofdbeeld, dus geen blinde test nodig. Vergeleken met hoe avatarmakers zelf hun regels uitleggen (Rexouium op https://rezilloryker.gumroad.com/l/MYutV , Awtter op https://shadethebat.gumroad.com/l/awtter : lange, strenge lijsten) en het VN3-overzicht: dit is korter, vriendelijker en geeft een concreet antwoord.
| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Kort, concreet, eerlijk gedateerd; zin 2 in het Engels is wat vol. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Als Kikyo-, Shinano- of Milltina-bezitter haalt dit precies mijn twijfel weg. |
| Zou Thijs er trots op zijn? | 8 | Behulpzaam en eerlijk, Studio-grens helder. |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later, of meteen bij plaatsen)
1. Makersnaam: "Ponderogen" vervangen door "Pondero" (ぽんでろ, zo noemt de maker zichzelf in de licentie; ponderogen is de X-naam). Ook in de diff.
2. EN zin 2 korter, voorstel: "For a Japanese VN3 licence, look at item Q, グッズ (merchandise). Kikyo and Shinano by Pondero and Milltina by DOLOS allow both there (checked 16 Dec 2026)."
3. Bestanden niet: eventueel toevoegen "Selling the files is a different question; most avatar licences forbid it." (JA: "データ自体の販売・配布は、多くの利用規約で禁止されています。"). Helpt Studio-kopers.
4. JA: "VN3ライセンスの場合は「Q. 有体物（グッズ）への利用」をご確認ください。" en in het eerste punt "3Dプリント" in plaats van "プリント".
5. Kikyo en Shinano: de maker vraagt bij commercieel gebruik om een bericht op X. Kan in de JA-regel: "（商用利用の際は、ぽんでろさんがXでの連絡をお願いしています）".
