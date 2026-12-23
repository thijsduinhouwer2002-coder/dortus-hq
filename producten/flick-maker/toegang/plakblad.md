# Plakblad: de producten in Gumroad · CONCEPT, niets aangemaakt
Voor de hoofdchat, in Chrome, ingelogd bij Gumroad. Alles tussen [haken] beslist Thijs. Teksten eerst laten keuren. Knopnamen komen uit Gumroads uitleg en broncode (23 dec), op het scherm kan een naam iets anders zijn.

## Eerst van Thijs
- Naam van het programma: [NAAM]
- Personal [$..], Seller [$..], los ontwerp [$.. of nog niet]. Voorstel uit `verdienmodel.md`: 29 en 79. Los ontwerp niet onder 5, zie de kosten in `LEESMIJ.md`.
- 14 dagen geld terug, zonder voorwaarden: [ja / nee]. In `verdienmodel.md` staat het strenger.

## Waarom aparte producten en geen versies
Een versie hernoemen of verwijderen zou de controle stukmaken. Met aparte producten telt alleen het product-ID, en dat verandert niet. Ook niet als bundel verkopen: dan krijgt de koper per product een eigen code.

## 1. Personal
1. Products, New product, soort Digital product. Naam: `[NAAM] Personal`. Prijs: [$..], in USD.
2. Beschrijving plakken:
> **Type a name. Print a rose that pops out of its vase.**
> Design on the page for free, then unlock every download with the code in your receipt. Pay once, no subscription.
>
> **You get**
> - Every toy in [NAAM] that is live today, with your own names and words
> - STL files, ready for your slicer
> - A small print-fit test, so you can match the size to your own printer
>
> **You need** a 3D printer and a slicer. This is a tool that makes files, not a printed toy.
>
> **Personal license:** print for yourself and as gifts. Selling prints needs the Seller license.
>
> **Try before you buy:** the print-fit test and a sample rose are free at [LINK naar de pagina, met eigen utm].
>
> **Money back:** not happy? Ask within 14 days and you get a full refund.
3. Settings: zet "Specify a refund policy for this product" aan en kies **14-day money back guarantee**. Let op: Gumroad stelt zelf 30 dagen voor. Kleine letters:
> Reply to your Gumroad receipt within 14 days of buying and we refund you in full. Your code stops working after a refund.
4. Tabblad Content, tekst plakken:
> **Your code is below.** Copy it, open [LINK naar de pagina], press "I have a code" and paste it. Your browser remembers it. New phone or computer? Paste the same code there.
> Questions? Reply to your receipt, a real person reads it.
5. Zelfde tabblad: Insert, **License key**. "Number of seats" uit laten. In dat blok staat het **product ID**: kopieer het.
6. Save. Nog niet publiceren.

## 2. Seller
Zelfde stappen, naam `[NAAM] Seller`, prijs [$..]. In de beschrijving komt dit in plaats van de regel over Personal:
> **Seller license:** sell the prints you make, as many as you like, for one person or one shop. You also get the name list: paste up to 200 names and download them all in one zip.
> You can't sell or share the files or your code. You are the seller, so product safety, taxes and marketplace rules are yours to follow.

Noem geen winkels zoals Etsy: of hun regels dit toestaan, weten we niet.

## 3. Los ontwerp (alleen als Thijs ja zegt)
1. Zelfde stappen, naam `[NAAM] Single design`, prijs [$..]. Beschrijving:
> One design, the way you made it on the page. You can download it again in another size or fit. Print it for yourself and as a gift.
> Please start on the page, so your design is saved with the order: [LINK naar de pagina]
2. Checkout, Form, Custom fields, **Add custom field**: soort Text, naam precies `Design code`, Required aan, Products alleen dit product, "Collect separately for each product" aan.
3. Zet dit product bij de uitzonderingen van de koopkrachtkorting (Settings, "Products to exclude"). Anders blijft er bijna niets over.

## 4. Invullen
In `instellingen.js`: van elk product `id`, `link` (de gewone productlink, zonder iets erachter) en `prijs` (zoals `$29`). Dan `aan: true`. Draai `node toets.js --echt`. Alles moet goed blijven. Het product-ID mag openbaar zijn, een access token nooit.

## 5. Testen, kost niets
**Nooit met een eigen kaart kopen**, daar kan Gumroad het account voor dichtzetten. Ingelogd als verkoper is kopen gratis en vraagt hij geen kaart. Dat kan ook voor het publiceren.
1. Koop Personal vanaf de knop in het programma. Code plakken: komt "Personal license active"?
2. Pagina sluiten en openen: nog steeds open? Telefoon: werkt dezelfde code daar ook?
3. Seller: gaat de lijst namen open?
4. Los ontwerp: staat `ROSE-...` al in het veld op de afrekenpagina? Gaat daarna alleen dat ontwerp open?
5. Komt "Gumroad does not know this code" terwijl de code goed is? Dan staat meestal het verkeerde product-ID in `instellingen.js`; Gumroad geeft daarvoor dezelfde melding.
6. Publiceren, na de keuring.
7. Uitgelogd een keer kopen met een kortingscode van 100% (hooguit 1 keer te gebruiken). Dit is de weg van een echte koper, en deze aankoop staat wel in Sales; een testaankoop niet. Zet daar de code uit en plak hem opnieuw: komt "This code no longer works"? Een echte terugbetaling kun je zo niet proberen, die zien we pas bij de eerste klant.

## 6. Daarna
- **Overstappen naar Seller, het verschil betalen:** Checkout, Discounts: code met [verschil] korting op Seller, met "Limit to existing customers" en Personal onder "Must have purchased". De koper moet wel ingelogd zijn bij Gumroad met hetzelfde mailadres. Lukt dat iemand niet: Seller laten kopen en Personal helemaal terugbetalen. De Personal-code stopt dan, Seller werkt.
- **Geld terug:** Sales, koper opzoeken, volledig terugbetalen. De code stopt binnen een dag vanzelf. Bij een deel terug blijft hij werken.
- **Code kwijt:** https://gumroad.com/license-key-lookup stuurt de bon opnieuw.
- **Los ontwerp zonder of met een verkeerde ontwerpcode** (iemand heeft het veld veranderd): geld terug en opnieuw laten kopen vanaf de pagina.
- **Een gratis code voor een tester:** kortingscode van 100%, hooguit 1 keer te gebruiken. Dat geeft een gewone code die je weer kunt uitzetten.
