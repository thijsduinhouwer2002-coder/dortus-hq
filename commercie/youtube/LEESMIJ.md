# YouTube: video's plaatsen en cijfers lezen via onze eigen koppeling

Opdracht Thijs, 29 dec 2026. Gratis. Alleen voor het kanaal @Dortusapps. Plaatsen doet alleen Dortus, na keuring en ja van Thijs op de video.

```
python3 commercie/youtube/yt.py proef                              # werkt de koppeling, en is het het goede kanaal?
python3 commercie/youtube/yt.py upload video.mp4 gegevens.json     # geeft het video-id terug
python3 commercie/youtube/yt.py lijst                              # laatste 50, ook prive en gepland, met tijd
python3 commercie/youtube/yt.py status <video-id>
python3 commercie/youtube/yt.py miniatuur <video-id> beeld.jpg     # alleen jpg, hooguit 2 MB
python3 commercie/youtube/yt.py cijfers                            # laatste 28 dagen
python3 commercie/youtube/yt.py beschrijvingen                     # tekst en weergaven van alle openbare video's
```

`gegevens.json`:
```json
{"titel": "...", "beschrijving": "...", "tags": ["blender"], "computerstem_of_bewerkt": true,
 "stand": "gepland", "tijd": "2027-01-04T17:00:00+01:00"}
```
- `stand`: `prive`, `gepland` (met `tijd`) of `openbaar`. Verplicht, zodat niets per ongeluk online gaat.
- `computerstem_of_bewerkt`: het vinkje Altered content. Verplicht: `true` bij een computerstem.
- Een titel die al bij de laatste 50 video's staat, wordt geweigerd. `"zelfde_titel_mag": true` zet dat uit.
- De titel en tekst staan even in een openbare opdracht, de video zelf niet. Antwoorden staan versleuteld in de openbare tak `youtube-antwoorden`: alleen de chat die vroeg, kan ze lezen.
- Zegt hij MISLUKT na het sturen van de video? Kijk eerst in YouTube Studio, anders staat hij er dubbel op.
- Tijd of titel achteraf wijzigen, of verwijderen, kan niet via de koppeling (bewust weinig rechten). Dat gaat in YouTube Studio.

## Afspraken
- Getest op 29 dec 2026 met het echte kanaal: proef, prive uploaden, status, miniatuur en cijfers. Gepland plaatsen is alleen met een nagemaakte Google getest: kijk bij de eerste echte video met `lijst` of de tijd klopt, en daarna of hij echt online kwam.
- Een video gaat via een route: deze koppeling, Buffer of Metricool. Nooit twee. Draai `lijst` voor je iets inplant en kijk ook in Buffer en Metricool.
- Het dashboard ziet deze video's niet vanzelf in "Gepland". Zet op het kaartje `videos/<id>`: `stand: "gepland"`, `dag` en `yt`.

## Hoe het werkt
Een chat ziet nooit een sleutel. `yt.py` zet een tijdelijke tak `claude/youtube-opdracht-*` (een tag pushen mag niet vanuit een chat), `.github/workflows/youtube.yml` vraagt met de sleutels een uploadadres aan Google en geeft dat versleuteld terug. De chat stuurt de video daarna zelf naar Google.

Sleutels, als GitHub-secret, alleen door Thijs in te voeren: `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN`.
Toestemmingen: `youtube.upload`, `youtube.readonly`, `yt-analytics.readonly`.

Toets zonder Google: `python3 commercie/youtube/toets.py`
