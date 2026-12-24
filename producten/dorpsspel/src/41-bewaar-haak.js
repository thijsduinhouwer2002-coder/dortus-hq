// Vroeg beschikbaar, zodat elk bestand bij het laden al kan zeggen wat bewaard moet worden. De rest staat in 62-bewaren.js.
D.bewaar = { lijst: { erbij: {}, mag: new Set(), terug: new Set() },
  erbij(naam, geef, zet) { this.lijst.erbij[naam] = { geef, zet }; },
  mag(...l) { l.forEach(q => { this.lijst.mag.add(q); this.lijst.terug.delete(q); }); }, terug(...l) { l.forEach(q => { this.lijst.terug.add(q); this.lijst.mag.delete(q); }); } };
