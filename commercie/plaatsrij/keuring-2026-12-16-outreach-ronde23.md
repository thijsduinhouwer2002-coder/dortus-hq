# Keuring outreach ronde 23 (6 mails, Japan, Korea, Taiwan, Australië, Nieuw-Zeeland), 14 dec 2026, aparte keurder
Wat ik keurde: `commercie/plaatsrij/2026-12-16-outreach-ronde23.md` (onverstuurd) en de adressenlijst bij Thijs (`dortus-uitgaven/outreach/2026-12-16-ronde23-adressen.md`, niet in de repo).
Akkoord: nee (2 moet-punten met feiten en planning, 3 moet-punten in het Koreaans; na die vervangingen is het akkoord, er is geen nakeuring van de hele kaart nodig, alleen van deze punten)

Gecontroleerd met curl op 14 dec: Steam appdetails (en, tchinese, koreana) en Steam-nieuws van 2630980, 1678650, 2524200, 3230380, 3437190; YouTube-video WyipOf6zng4 en /@chronoit/about; theguardiangame.com/news; playboxknight.com; marianagamestudio.wixsite.com/yareta; owl-studio.org. `grep -ril` op 26 namen, handles, studio's, spellen, uitgevers en domeinen in `commercie/` en `dortus-uitgaven/outreach/`, en op de hele `dortus-hq` en `dortus-uitgaven`: nul treffers buiten ronde 23. `python3 organisatie/controle/check.py`: OK.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | **Mail 6 noemt de verkeerde releasedatum.** De mail zegt 「在 12 月 8 日正式上市」. De eigen Steam-post van Snowyowl (17:55 UTC op 8 dec = 01:55 op 9 dec in Taiwan) zegt letterlijk: "Always with you is officially out on Steam today (December 9)!", en de post van 11 nov: "Set off with three cats on December 9!". Steam appdetails toont "8 Dec" omdat Steam in UTC rekent. Voor een Taiwanese studio is het 9 december. Ook de kaart zegt "uit op 8 dec". | feit | hoog | Steam-nieuws appid 3437190, items van 8 dec en 11 nov |
| A2 | **Mail 6 noemt de heldin "Mia", de Chinese Steam-tekst noemt haar 米亞** ("幫助米亞找到媽媽的下落", tchinese detailed_description). In een Chinese mail aan een Taiwanese studio hoort hun eigen Chinese naam. | feit | hoog | appdetails 3437190 l=tchinese |
| A3 | Zes landen kloppen: NZ (info@metia.co.nz, spel over Aotearoa), Australië (adres Fullarton SA 5063 en ABN op playboxknight.com, tijdzone Australia/Adelaide), Japan, Korea (Inven Global, DERDEN), Taiwan (Mariana: "our tiny three-person indie team from Taiwan", eigen Steam-post 11 aug), Taiwan (Snowyowl: contact@snowyowl.com.tw op owl-studio.org; mede-uitgevers Antelus Games en Kunyu Games, dus Taiwan als land van de makers blijft deels DERDEN). | feit | hoog (Snowyowl midden) | owl-studio.org, Steam publishers |
| A4 | Voorrang (eigen personage, printen of merch): alleen Metia verkoopt al iets fysieks (gedrukte roman, GEZIEN op theguardiangame.com/news, 4 September 2026). Niemand van de zes print of verkoopt figuren. Alle zes hebben wel een eigen personage met twee armen en twee benen. De kaart zegt dat eerlijk en legt uit waarom (eerdere Japanse printmakers stonden al in eerdere rondes). Aanvaardbaar, wel zwakker dan rondes 14 tot 17. | feit | hoog | |
| A5 | Niemand dubbel: grep op chronoit, クロノIT, しゃりな, killa, killa4office, black tangerine, TOEI GAMES, yareta, 阿雷塔, mariana, box knight, boxknight, playboxknight, we made a thing, wemadeathing, guardian maia, theguardiangame, metia, always with you, 與貓同行, snowyowl, owl-studio, Myth of Empires, Kunyu, Antelus: nul treffers buiten ronde 23. | feit | hoog | |
| A6 | Geen 18+: required_age 0 bij alle vijf spellen. Descriptors: Metia 2 en 5 (combat), Box Knight 2 en 5 ("partial cartoon nudity", cartoon), KILLA 5 ("Suicide, Blood and Cruel Description"), YARETA en Always With You geen. Geen id 3 of 4. YouTube-kanaal: IT en AI. | feit | hoog | appdetails |
| A7 | Adressen (staan bij Thijs) staan openbaar bij de maker en zijn zakelijk: mail 1, 2, 4 en 6 in Steam support_info van hun app (GEZIEN); mail 3 in de kanaalbeschrijving en onder de video ("お問い合わせはこちら", GEZIEN); mail 5 op marianagamestudio.wixsite.com/yareta (GEZIEN). De Gmail-adressen zijn de officiële supportadressen van de studio of het kanaal, geen persoonlijke. | feit | hoog | |
| A8 | Feiten per mail kloppen verder: Guardian Maia-post "Guardian Maia Printed Novel Out Now" met datum 4 September 2026; Box Knight uit 25 aug, post 20 nov "Hello Busan, hello Shanghai!" (G-STAR en WePlay in die week, dus "in November" klopt); KILLA-post 16 nov "KILLA is coming to G-STAR 2026", Koreaanse tekst "스승님의 유언에 따라", Engelse "beautiful and cruel as a doll"; YARETA-post 11 aug "Excellence Award Gold Award", 天之繩 en 世界圖書館的一名調查員 staan in de tchinese tekst, "Investigator Eta" op hun site; YouTube WyipOf6zng4 uploadDate 2026-12-04, beschrijving "チャンネルの2人（しゃりなとレンカ）を、立ち絵から3Dモデルにして動かしました", met "自動リギングで骨を入れて" (dus een rig, past bij Pro). | feit | hoog | curl, zie boven |
| A9 | Inhoud volgens de opdracht in alle zes: één vraag, Pro leest de rig en zet kogelgewrichten en scharnieren, twee armen en twee benen, vanaf ongeveer 25 cm, gratis Studio (vijf studio's) of gratis Pro (クロノIT, verkoopt niets), printfoto zonder verplichting. Geen link, prijs, v1.3, concurrent of affiliate. Nergens "wij printten" of "klikt". | feit | hoog | |
| A10 | クロノIT-video is gesponsord door Tripo en het model is met Tripo gemaakt. De mail noemt dat niet en noemt geen AI: goed (regel 5). Een sponsorkanaal kan met een tarievenlijst antwoorden; dat is een risico voor de hoofdchat, geen fout in de mail. | vermoeden | midden | antwoord van het kanaal |
| A11 | Mail 5 haakt aan op een post van 11 aug, vier maanden oud. Daarna stond YARETA op TGS (17 tot 21 sep, staat in dezelfde post). Klopt, maar minder vers dan de rest. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | **Telling do 17 dec komt boven 20.** De kaart telt zelf 15 al gepland (ronde 9: 5, ronde 18: 5, ronde 8-herinneringen: 4, Jim 17:00: 1; nagekeken in de kaarten van ronde 9 en 18) en zegt "Met deze 6 wordt het 21". De kaart laat het toch aan een voorwaarde over ("Komt de dag boven 20"). Zoals de kaart nu staat, gaat de dag over de grens. | feit | hoog | hooguit 20 mails per dag (CLAUDE.md regel 4) |
| B2 | Verzendtijden: 00:20, 00:40, 01:20, 01:40, 02:00, 02:42 NL; onderling minstens 20 minuten, en 02:00 tot 02:22 (ronde 9) 22 minuten, 02:22 tot 02:42 20 minuten, 02:42 tot 03:05 (ronde 18) 23 minuten. Klopt. | feit | hoog | 20 minuten ertussen |
| B3 | Lokale tijd Adelaide klopt niet op de kaart: 00:40 CET = 23:40 UTC, ACDT is UTC+10:30, dus **10:10**, niet 11:10. Valt nog steeds in de ochtend. | feit | hoog | tijd juist noteren |
| B4 | Nieuw-Zeeland om 12:20 NZDT is middag, niet "rond 10 tot 11 uur" zoals de opdracht vraagt. De kaart legt het uit (01:00 vrijhouden). Kan beter: zie Kan 1, lost ook B1 op. | feit | hoog | opdracht hoofdchat |
| B5 | Geen persoonsgegevens in de kaart: adressen staan apart bij Thijs; check.py OK. Cijfers met GEZIEN, DERDEN of GOK. | feit | hoog | regel 2 en 5 |
| B6 | Japanse mail 3 is woord voor woord het gekeurde sjabloon van rondes 14 tot 17 en 21 (alleen de openingsregels zijn nieuw). Engelse mails 1 en 2 volgen ronde 21, maar de ondertekening is "Thijs (Dortus)" in plaats van het gekeurde "Thijs, Dortus (dortus.com)". | feit | hoog | gelijke vorm |

## Deel C: zou de ontvanger het fijn vinden? (natuurlijkheid van de taal)

### Japans, mail 3 (moedertaaloordeel)
Beleefd en natuurlijk genoeg voor een eerste mail; het sjabloon is al twee keer gekeurd. Het citaat klopt met de videobeschrijving. Stroeve plekken (allemaal Kan, ook in het gekeurde sjabloon):
| Zin nu | Betere zin | Waarom |
|---|---|---|
| 次は、その3Dモデルを3Dプリントして、手に取れるフィギュアにしてみたいと思われますか？ | 次は、その3Dモデルを3Dプリントして、手に取れるフィギュアにしてみたいとお考えでしょうか？ | 「思われますか」 leest half als passief; 「お考えでしょうか」 is het gangbare zakelijke keigo |
| 球体関節とヒンジを入れてくれるので | 球体関節とヒンジを自動で配置するので | 「入れてくれる」 is spreektaal en klinkt alsof een ander het doet |
| 印刷した写真を見せていただけるとうれしいです | プリントしたフィギュアの写真を見せていただけるとうれしいです | 「印刷した写真」 kan "een afgedrukte foto" betekenen |
| 義務は一切ありません。 | もちろん、ご負担に感じられる必要はまったくありません。 | 「義務は一切ありません」 klinkt juridisch |

### Koreaans, mail 4 (moedertaaloordeel)
Grammaticaal juist en beleefd (합니다-stijl). Termen juist: 구체관절, 힌지, 리그, 피규어. Citaat trouw: "인형처럼 아름답고 잔혹한 세계" is een juiste vertaling van de Engelse tekst, "스승님의 유언" staat in de Koreaanse tekst. Drie zinnen klinken duidelijk vertaald en vallen een Koreaanse lezer als eerste op (onderwerpregel, afmeting, foto): die staan bij Moet.
| Zin nu | Betere zin | Moet of kan |
|---|---|---|
| Onderwerp: 발할라를 포즈를 바꿀 수 있는 피규어로? | 발할라를 가동 피규어로 만들어 보시면 어떨까요? | Moet (dubbel 를, voelt als vertaalmachine; 가동 피규어 is de gangbare term) |
| 팔과 다리가 두 개씩인 캐릭터용이고, 높이 25cm 정도부터를 추천합니다. | 팔다리가 각각 두 개인 캐릭터에 맞춰져 있고, 높이 약 25cm 이상을 권장합니다. | Moet (「정도부터를 추천」 is onnatuurlijk) |
| 마음에 드시면 출력한 사진을 보여 주시면 기쁘겠습니다. 의무는 전혀 없습니다. | 마음에 드신다면 출력한 피규어 사진을 한 장 보여 주시면 정말 기쁘겠습니다. 물론 부담 갖지 않으셔도 됩니다. | Moet (「출력한 사진」 = een uitgeprinte foto; 「의무는 전혀 없습니다」 klinkt als een contract) |
| Black Tangerine 팀께 | Black Tangerine 팀 여러분께 | Kan |
| KILLA가 G-STAR 2026에 나간다는 소식을 봤습니다. | KILLA가 G-STAR 2026에 참가한다는 소식을 봤습니다. | Kan (「나간다」 is spreektaal) |
| 스승님의 유언을 따라가는 발할라의 이야기가 인상 깊었습니다. | 스승님의 유언에 따라 범인을 쫓는 발할라의 이야기가 인상 깊었습니다. | Kan (dichter bij hun eigen tekst 「유언에 따라」) |
| 구체관절과 힌지를 넣어 주기 때문에 | 구체관절과 힌지를 자동으로 배치하기 때문에 | Kan |
| 관심이 있으시면 답장 주세요. | 관심이 있으시면 회신 부탁드립니다. | Kan (iets beleefder) |

### Chinees traditioneel, mail 5 en 6 (moedertaaloordeel, Taiwan)
Natuurlijk en vriendelijk, gangbaar Taiwanees (您好 met 你們, 公仔, 球形關節, 鉸鏈, 骨架, 3D 列印, 公分: alle termen juist voor Taiwan). Citaten trouw: 世界圖書館的調查員 en 天之繩 staan in de tchinese tekst; 小女孩與三隻貓咪一同踏上尋找媽媽的旅程 staat er ook. Fouten in mail 6 zijn feitelijk (A1, A2), niet taalkundig.
| Zin nu | Betere zin | Moet of kan |
|---|---|---|
| (mail 6) 恭喜《與貓同行》在 12 月 8 日正式上市！小女孩 Mia 和三隻貓咪… | 恭喜《與貓同行》在 12 月 9 日正式上線！小女孩米亞和三隻貓咪… | Moet (A1, A2) |
| (mail 6) 你們有沒有想過把 Mia 做成… / onderwerp 把 Mia 做成可動公仔？ | 你們有沒有想過把米亞做成… / onderwerp 把米亞做成可動公仔？ | Moet (A2) |
| 我在做一個 Blender 外掛「Click Joints」。 | 我開發了一款 Blender 附加元件「Click Joints」。 | Kan (外掛 betekent bij Taiwanese gamestudio's ook "cheatprogramma"; 附加元件 is de term in de Blender-interface zh-TW; 「我在做一個」 klinkt als een hobby) |
| 幫你放上球形關節和鉸鏈 | 自動配置球形關節和鉸鏈 | Kan |
| 適合兩隻手、兩隻腳的角色 | 適用於有雙手雙腳（兩隻手臂、兩條腿）的角色 | Kan (腳 is voet, 腿 is been) |
| 在 8 月 11 日的 Steam 公告看到 | 在 8 月 11 日的 Steam 公告中看到 | Kan |
| 如果有興趣，請直接回信。 | 如果有興趣，歡迎直接回覆這封信。 | Kan |
| 但完全沒有任何義務。 | 但完全不用有壓力。 | Kan (「義務」 klinkt juridisch) |

### Engels, mail 1 en 2
Natuurlijk, kort, persoonlijk, één vraag. "A hero with a cardboard box for a head is made to stand on a desk" en "Maia already has a book" zijn sterke, eigen openingen. Geen opmerkingen behalve de ondertekening (B6).

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Op het niveau van de beste gekeurde mails (ronde 21 Fabraz, Chibig)? | 7 | Engels en Japans 8; Chinees 8 na de datum; Koreaans 6 door drie vertaalde zinnen; mail 6 noemt de verkeerde dag van hun eigen lancering, dat valt een studio direct op |
| Zou ik als ontvanger antwoorden? | 7 | Metia, Box Knight en KILLA: ja, de opening gaat over hun eigen nieuws. YARETA: de prijs is vier maanden oud. クロノIT: kans op een sponsorvoorstel in plaats van een proef |
| Zou Thijs er trots op zijn? | 7 | Na de vijf moet-punten 8: feiten, adressen en dubbelcheck zijn zorgvuldig gedaan |

## Moet (blokkeert akkoord)
1. **Mail 6, releasedatum en naam (A1, A2).** Vervang de zin door: `恭喜《與貓同行》在 12 月 9 日正式上線！小女孩米亞和三隻貓咪一起去找媽媽的旅程，看了 Steam 公告就覺得很溫馨。` Vervang in de vraag `把 Mia 做成` door `把米亞做成`, en het onderwerp door `把米亞做成可動公仔？`. Zet op de kaart bij "Werk": "uit op 9 dec 2026 in Taiwan (eigen Steam-post: "officially out on Steam today (December 9)"; Steam-UTC toont 8 Dec)".
2. **Telling do 17 dec (B1).** Maak het vast in plaats van een voorwaarde: `Mail 6 (Snowyowl) gaat op vr 18 dec 02:42 NL (Taiwan 09:42). Do 17 dec: 15 + 5 = 20.` (Vr 18 dec 02:42 botst niet: ronde 18 op vr 18 begint om 17:00, ronde 9 mail 6 tot 10 laat de hoofdchat in Gmail Ingepland zien.) Andere goede oplossing: Kan 1.
3. **Mail 4, onderwerp:** `발할라를 가동 피규어로 만들어 보시면 어떨까요?`
4. **Mail 4, afmeting:** vervang `팔과 다리가 두 개씩인 캐릭터용이고, 높이 25cm 정도부터를 추천합니다.` door `팔다리가 각각 두 개인 캐릭터에 맞춰져 있고, 높이 약 25cm 이상을 권장합니다.`
5. **Mail 4, foto:** vervang `마음에 드시면 출력한 사진을 보여 주시면 기쁘겠습니다. 의무는 전혀 없습니다.` door `마음에 드신다면 출력한 피규어 사진을 한 장 보여 주시면 정말 기쁘겠습니다. 물론 부담 갖지 않으셔도 됩니다.`

## Kan (mag later)
1. Metia (NZ) op wo 16 dec 22:20 NL zetten (NZDT do 10:20, precies "10 tot 11 uur" uit de opdracht). Dan staat do 17 dec op 20 en kan Snowyowl wél op do 17 dec 02:42 blijven. Wel eerst wo 16 dec natellen.
2. Kaart: Adelaide-tijd bij mail 2 is 10:10 ACDT, niet 11:10 (B3).
3. Ondertekening Engels gelijk aan ronde 21: `Thijs, Dortus (dortus.com)` (B6).
4. Koreaanse kan-zinnen en Chinese kan-zinnen uit de tabellen hierboven, vooral `Blender 附加元件` in plaats van `外掛` in mail 5 en 6.
5. Japans: de vier kan-zinnen uit de tabel; doe ze dan in het sjabloon voor alle volgende Japanse rondes, niet alleen hier.
6. Mail 5: kan ook openen met TGS in september ("在 9 月的 Tokyo Game Show 展出") als dat met een post te staven is; nu is 11 aug de enige bron, dat mag.
7. クロノIT: de hoofdchat moet weten dat het een sponsorkanaal is (video 4 dec is gesponsord door Tripo). Komt er een tarievenlijst terug, dan geen geld (regel 1), alleen het gratis Pro-aanbod.

## Nakeuring (alleen moet 1 tot 5), aparte keurder
Akkoord: ja
- Moet 1: gedaan. Mail 6 heeft 「12 月 9 日正式上線」 en 米亞 in de openingszin, de vraag en het onderwerp 「把米亞做成可動公仔？」. "Mia" staat alleen nog in de notities op de kaart, niet in de mailtekst. Bij "Werk" staat nu: uit op 9 dec in Taiwan, met de bron.
- Moet 2: gedaan. Mail 6 staat vast op vr 18 dec 02:42 NL (Taiwan 09:42), de telling voor do 17 is 15 + 5 = 20, met Metia op wo 16 22:20 als terugval na het natellen.
- Moet 3, 4 en 5: het onderwerp, de afmetingszin en de fotozin in mail 4 staan er letterlijk in.
- Kan-punten verwerkt: 附加元件 in mail 5 en 6, Adelaide 10:10. De ondertekening "Thijs (Dortus)" blijft staan; dat was een kan-punt, en het blokkeert niets.
