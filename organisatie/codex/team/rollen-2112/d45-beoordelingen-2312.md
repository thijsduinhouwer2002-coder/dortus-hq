# D45 · Eerlijk naar de eerste vijf beoordelingen · wo 23 dec 2026, 23:25 NL · concept, niets geplaatst
**Uitslag:** alle vijf Gumroad-kopers van Pro zijn al persoonlijk gevraagd (8 t/m 17 dec, `geplaatst.md`). Nog eens vragen doen we niet. De mails aan codehouders stonden gepland voor 17 t/m 20 dec, maar of ze weg zijn vind ik niet in het logboek: eerst in Verzonden kijken, niets dubbel sturen. Nieuwe beoordelingen moeten komen van **nieuwe kopers op Gumroad** en van **gebruikers van de gratis versie**. Verwacht t/m 31 jan: 0 tot 2 over Click Joints (GOK). Vijf haal je zo waarschijnlijk pas na maanden.
**Stand (GEZIEN, curl):** Gumroad Pro, Free en Click Bind elk 0; Printables 1939601 één (5 sterren). Extensions 0 (M33, 23 dec), Superhive 0 (D31). Tel Printables apart: die gaat over de Dummy 13-delen.
GEZIEN = zelf gelezen, CODE = openbare broncode van Gumroad, DERDEN = ander, GOK = schatting. Drie zoekvragen.

## 1. Wat elke winkel zelf doet
| Winkel | Vraagt zelf | Wat wij kunnen instellen |
|---|---|---|
| Gumroad | Eén mail, 5 dagen na aankoop, ook bij gratis ([hulp 222](https://gumroad.com/help/article/222-product-ratings-on-gumroad)). Sterrenvak op de downloadpagina ([CODE](https://github.com/antiwork/gumroad/blob/main/app/javascript/components/DownloadPage/Layout.tsx)) | Schakelaar staat AAN (12 dec). **Nieuw: vak "Personal message", 500 tekens**, boven de knop in die mail, voor al onze producten ([CODE](https://github.com/antiwork/gumroad/blob/main/app/javascript/pages/Settings/Main/Show.tsx)). In ons account nog niet gezien |
| Superhive | Niets over gevonden; hulpsite geeft 403 | Zin op de Documentation-tab. In Pro zit al een knop na de export. Kopers niet aanschrijven |
| Extensions | Niets over gevonden | Zin in de beschrijving (T5). Knop zit al in de gratis versie |
| itch.io | Geen vraagmail gevonden; sterren zien wij onder [Interact](https://itch.io/docs/creators/interact) | De pagina vraagt het al. Mailen kan pas na een verkoop op die pagina |
| Printables | Herinnering bestond in 2021 (DERDEN, forum); nu onbekend | Zin in de beschrijving (T6), nu niet live (GEZIEN, API) |
| BOOTH | Geen beoordelingen | Niets |

**Regels van Gumroad:** mails en Workflows mogen pas na $100 na kosten **en** een uitbetaling ([169](https://gumroad.com/help/article/169-how-to-send-an-update), [131](https://gumroad.com/help/article/131-using-workflows-to-send-automated-updates)). Saldo was $97,24 op 16 dec; betaling via PayPal telt niet mee. **Dus op 29 dec geen mail.** Vraagt Gumroad na opslaan "Would you like to notify your customers?": wegklikken. Vragen om een beoordeling mag, verzonnen of beloonde zonder melding niet ([voorwaarden](https://gumroad.com/terms), xiv). Beoordelen kan tot een jaar na aankoop. Een ster telt mee, maar alleen een beoordeling met tekst of video staat leesbaar op de pagina (CODE).

## 2. Teksten
**T1. Gumroad > Settings > Review reminders > Personal message** (323 tekens):
> Hi, Thijs from Dortus here. Did it work for you, or not? An honest review, good or bad, tells the next maker what to expect. A star counts, one sentence helps even more. If you got a paid product with a free code, please say so in your review. Stuck? Email thijs@dortus.com and I'll help, whether you leave a review or not.

**T2. Gumroad Pro, Content-tab** (wat de koper na aankoop ziet), onder de Quick Start:
> **Tried it on your own character?** Please leave an honest review in the box on this page. Good or bad, it tells the next buyer what to expect. A star counts, one sentence helps even more.
> **Stuck?** Email a screenshot to thijs@dortus.com and I'll look at it.

**T3. Gumroad Pro, Receipt, Custom message** (hooguit 500). Bewust geen beoordelingsvraag: de koper heeft dan nog niets geprobeerd. Wel de vraag van D29. Eerst kijken wat er nu staat:
> Hi, Thijs here. Thank you for getting Click Joints Pro. The Quick Start is on your download page. Stuck? Email a screenshot to thijs@dortus.com and I'll look at it. One question: where did you first see Click Joints? Blender's Get Extensions, YouTube, a news site, a store search, or somewhere else? One word is enough.

**T4. Update gratis versie, di 29 dec.** Plek: Gumroad Free (Content-tab, boven de zip), itch Free en de GitHub-release, nadat 0.1.15 daar staat. De release notes op Extensions blijven zoals gekeurd.
> **Click Joints 0.1.15 is out.** Open "First steps: two knees" at the top of the panel: nine steps from a new Blender file to three STL files, with the sample character.
> Tried them? [Leave an honest review on Blender Extensions](https://extensions.blender.org/add-ons/click-joints/reviews/new/), good or bad. You need a free Blender ID.
> Something stopped you? [Tell us in one click](https://dortus.com/click-joints/feedback/?utm_source=update-0115&utm_medium=winkel).

Als mail pas zodra Gumroad het toestaat, alleen aan kopers van Free, onderwerp `Click Joints 0.1.15: two moving knees in nine steps`.
**T5. Extensions, beschrijving: al GOEDGEKEURD** (C1 in `keuring-m41m31m33-2312.md`), niet in geplaatst.md. Eigen alinea na "The panel tells you why, for example ...":
> Already used Click Joints? [Leave an honest review](https://extensions.blender.org/add-ons/click-joints/reviews/new/). Good or bad, your review helps the next maker, and we read every one.

**T6. Printables 1939601, na "Assembly": al GOEDGEKEURD** (C2, zelfde bestand). Niet op 1957720, daar staat een gratis code.
> Printed them? Please rate this model and tell us in a comment which grip you used (0.15, 0.20 or 0.25) and which filament. An honest rating, good or bad, helps the next Dummy 13 owner choose.

**T7. Gumroad Free.** Oud: `Happy with the free version?` Nieuw: `Tried the free version?` En `An honest rating here on Gumroad` wordt `An honest rating here on Gumroad, good or bad,`. Nu vragen we alleen tevreden mensen. Zelfde fout op dortus.com/click-joints/ (twee keer "Happy with") en in de knop van de gratis add-on (pas bij 0.1.16).
**T8. Superhive Pro, Documentation-tab, onderaan:** `Tried it on your own character? An honest review here, good or bad, helps the next buyer decide.`

## 3. Hulppagina en foto's insturen
**Patch:** `d45-hulppagina-2312.patch` op /click-joints/free/, past op de live pagina, ook na de patch van D49. Niet in een browser bekeken. Twee zinnen in plaats van de oude "Did it work?":
> Did it work, or not? [An honest review on Blender Extensions] tells the next maker what to expect, good or bad. You need a free Blender ID.
> Want to show your figure? [Email a photo of your print or a screenshot from Blender]. We only show it if you say yes in that email, with the name you choose. Changed your mind? Email us and we take it down.

De knop opent een mail "My figure" met invulregels: foto of schermbeeld, gratis of Pro, eigen figuur of recht om het te tonen, ja/nee voor dortus.com, ja/nee voor winkels en socials, naam, wat werkte en wat niet, ja/nee voor citeren.
- **Na ontvangst:** beeld en mail buiten de repo bij Thijs. Ontbreekt een ja, één keer vragen: `Thanks for sending this! May I show it on dortus.com, and with which name? If not, no problem.` Geen antwoord is nee.
- **Bijschrift:** `Printed by [name]. Made with the free Click Joints.` of `Blender screenshot by [name]. Not a printed figure.` Een citaat uit een mail is geen winkelbeoordeling; nooit zelf in een winkel zetten.
- **Let op, voor Thijs:** /click-joints/prints/ geeft elke maand een gratis Studio voor een foto (zijn ja van 13 dec). Dat botst met "geen gratis Studio". De tekst noemt die prijs niet en vraagt in dezelfde alinea nooit om een beoordeling. Advies: stoppen per 1 januari; de spelregels staan dat toe vanaf een nieuwe maand.

## 4. Volgorde en meten
1. **Nu, voor middernacht, of anders zo 27 dec:** T5 en T6 (gekeurd). 24 t/m 26 dec niets.
2. **Zo 27 dec, na keuring:** T1, T2, T3, T7, T8. **Di 29 dec:** T4 en de patch, na de uitgave en na het ja van Thijs daarop.
3. **Doorlopend:** eerste antwoord afgerond met iemand die nog nooit gevraagd is: C3 uit `keuring-m41m31m33-2312.md`, één keer, ook als het tegenviel.
4. **Tellen op 13 en 31 jan** per winkel. 31 jan nog 0 op Gumroad bij 5 of meer nieuwe kopers: T1 en T2 herschrijven. Geen extra mails.
**Zekerheid:** regels van Gumroad 95%, vak "Personal message" ook in ons account 85%, vijf voor 31 jan 3%.
