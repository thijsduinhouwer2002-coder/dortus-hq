# Keuring Quick Start vertalingen (es, pt, de, fr, id), 2026-12-21, aparte keurder (taal en claims)
Wat ik keurde: organisatie/codex/team/rollen-2112/site/click-joints-vertalingen-qs.patch (regel 87 van click-joints/<taal>/index.html in dortus-site), toegepast in worktree v7wt
Akkoord: nee

Reden: twee termen wijken af van de rest van de pagina (pt en id). Na die twee vervangzinnen is het akkoord ja; es, de en fr zijn goed zoals ze zijn.

## Terugvertalingen (letterlijk naar het Engels)
| Taal | Nieuwe zin (kern) | Letterlijke terugvertaling | Oordeel |
|---|---|---|---|
| es (tú) | Antes de imprimir la figura entera, imprime una articulación de tu propio modelo y comprueba cómo encaja: cada impresora es distinta. Con Pro también puedes pulsar *Fit test: ball* (un botón de Pro, no está en la versión gratis) para hacer una tira de prueba. | Before printing the whole figure, print a joint from your own model and check how it fits: every printer is different. With Pro you can also press Fit test: ball (a Pro button, it is not in the free version) to make a test strip. | Goed. "la figura entera" en "articulación" staan zo elders op de pagina. |
| pt (você) | Antes de imprimir a figura inteira, imprima uma articulação do seu próprio modelo e veja como ela encaixa: cada impressora é diferente. Com o Pro, você também pode clicar em *Fit test: ball* (um botão do Pro, não está na versão grátis) para fazer uma tira de teste. | Before printing the whole figure, print a joint from your own model and see how it fits: every printer is different. With Pro, you can also click Fit test: ball (a Pro button, it is not in the free version) to make a test strip. | Betekenis goed, term fout: de pagina zegt 14 keer "boneco" ("o boneco inteiro com um clique") en nergens "figura". |
| de (du) | Bevor du die ganze Figur druckst, druck ein Gelenk aus deinem eigenen Modell und prüf, wie es passt: Jeder Drucker ist anders. Mit Pro kannst du außerdem auf *Fit test: ball* klicken (ein Pro-Knopf, nicht in der Gratisversion) und einen Teststreifen machen. | Before you print the whole figure, print a joint from your own model and check how it fits: every printer is different. With Pro you can also click Fit test: ball (a Pro button, not in the free version) and make a test strip. | Goed. "die ganze Figur", "Gelenk", "Knopf" staan zo op de pagina. |
| fr (vous) | Avant d'imprimer la figurine entière, imprimez une articulation de votre propre modèle et vérifiez comment elle s'emboîte : chaque imprimante est différente. Avec Pro, vous pouvez aussi cliquer sur *Fit test: ball* (un bouton Pro, absent de la version gratuite) pour créer une bande de test. | Before printing the whole figurine, print a joint from your own model and check how it fits together: every printer is different. With Pro, you can also click Fit test: ball (a Pro button, absent from the free version) to create a test strip. | Goed. "la figurine entière" en "articulation" staan zo op de pagina; spatie voor de dubbele punt volgt de pagina. |
| id (kamu) | Sebelum print seluruh figur, print dulu satu sendi dari modelmu sendiri dan cek pasnya: tiap printer beda-beda. Dengan Pro, kamu juga bisa klik *Fit test: ball* (tombol Pro, tidak ada di versi gratis) untuk membuat strip tes. | Before printing the whole figure, first print one joint from your own model and check its fit: every printer is different. With Pro, you can also click Fit test: ball (a Pro button, not in the free version) to make a test strip. | Betekenis goed, term fout: de pagina schrijft 31 keer "figure" (o.a. "figure utuh dengan satu klik") en nergens "figur". |

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | In alle 5 talen is "druk eerst de teststrip" vervangen door: eerst één gewricht uit je eigen model, daarna met Pro de knop Fit test: ball. Betekenis gelijk aan de Engelse bron (https://dortus.com/click-joints/, stap "Test your printer"). De Engelse vervolgstappen (Export STL, Clearance, collectie verbergen) zijn ingekort tot "een teststrip maken"; dat belooft niets extra. | feit | hoog | terugvertalingen hierboven |
| A2 | origin/main (b0de28e) is byte voor byte gelijk aan live voor es, pt, de, fr en id (curl tegen git show, cmp). | feit | hoog | cmp-uitslag "live==main" voor alle 5 |
| A3 | `git -c core.autocrlf=false apply --check` op een schone kopie van origin/main: geslaagd. | feit | hoog | uitslag "APPLY OK" |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen gratis strip meer aangeraden; Fit test overal uitdrukkelijk Pro ("un botón de Pro", "ein Pro-Knopf", "tombol Pro" enz.). | feit | hoog | claimlijst B3 |
| B2 | Geen "klikt", "houdt een pose", "wij printten", "snap". "klicken/cliquer/klik" gaat over een knop aanklikken, net als "click" in de Engelse bron; "encaja/encaixa/s'emboîte/passt/pasnya" betekent past, geen klik-belofte. | feit | hoog | claimlijst C3, CLAUDE.md regel 5 |
| B3 | Aanspreekvorm klopt per taal met de pagina: es tú, pt você, de du, fr vous, id kamu. | feit | hoog | opdracht |
| B4 | pt "a figura inteira" en id "seluruh figur" wijken af van de vaste term op hun pagina. | feit | hoog | opdracht: termen gelijk aan elders op de pagina |

## Deel C (kort)
| Vraag | Cijfer | Waarom |
|---|---|---|
| Leest het natuurlijk, als de rest van de pagina? | 8 (na de twee moet-punten) | Zinnen lopen goed in alle 5 talen; alleen pt en id gebruiken een ander woord voor figuur dan de pagina. |
| Zou een koper het begrijpen zonder Engels? | 8 | Eerst één gewricht testen is helder; Pro-knop is duidelijk als Pro gemerkt. |
| Zou Thijs er trots op zijn? | 8 | Eerlijk, geen gratis strip meer, geen beloftes. |

## Moet (blokkeert akkoord)
1. pt, regel 87: vervang "Antes de imprimir a figura inteira," door "Antes de imprimir o boneco inteiro,". Volledige zin: "Antes de imprimir o boneco inteiro, imprima uma articulação do seu próprio modelo e veja como ela encaixa: cada impressora é diferente."
2. id, regel 87: vervang "Sebelum print seluruh figur," door "Sebelum print figure utuh,". Volledige zin: "Sebelum print figure utuh, print dulu satu sendi dari modelmu sendiri dan cek pasnya: tiap printer beda-beda."

## Kan (mag later)
1. de: "Gratisversion" komt verder niet op de pagina voor; de pagina noemt het plan "Gratis". Mag blijven; "Gratis-Version" leest iets makkelijker.
2. es: "pulsar" is goed, maar de pagina zegt elders "un clic en"; "hacer clic en Fit test: ball" sluit iets beter aan. Mag blijven.
3. Alle talen: de Engelse bron noemt ook "How" met een link naar docs/#fittest; de vertalingen hebben die link niet. Niet nodig voor deze patch.

## Nakeuring
Akkoord: ja

- Moet 1 (pt) letterlijk verwerkt: "Antes de imprimir o boneco inteiro, imprima uma articulação do seu próprio modelo e veja como ela encaixa: cada impressora é diferente." Terugvertaling: "Before printing the whole figure, print a joint from your own model and see how it fits: every printer is different." "ela" slaat op "articulação" en klopt dus nog. "o boneco inteiro" staat zo ook elders op de pagina.
- Moet 2 (id) letterlijk verwerkt: "Sebelum print figure utuh, print dulu satu sendi dari modelmu sendiri dan cek pasnya: tiap printer beda-beda." Terugvertaling: "Before printing the whole figure, first print one joint from your own model and check its fit: every printer is different." "figure utuh" staat zo ook elders op de pagina.
- De patch bevat de oude woorden ("figura inteira", "seluruh figur") niet meer. Hij is gelijk aan de diff van worktree v7wt.
- Opnieuw gecontroleerd op origin/main b0de28e: gelijk aan live voor es, pt, de, fr en id (curl en cmp). `git -c core.autocrlf=false apply --check` op een schone kopie slaagt.
- De Kan-punten blijven open en blokkeren niets.
