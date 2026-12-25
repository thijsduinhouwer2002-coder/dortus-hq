// als alles klaarstaat: de vaste tekst op de bladzijde in de gekozen taal, en de knop om te wisselen
D.vertaalblad();
{ const b = document.createElement('button'), ander = D.TAAL === 'nl' ? 'en' : 'nl'; b.id = 'taalknop'; b.textContent = D.TALEN[ander].naam; b.onclick = () => D.zettaal(ander); document.getElementById('beginrij').append(b); }
