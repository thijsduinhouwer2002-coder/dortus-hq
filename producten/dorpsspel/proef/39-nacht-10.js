// Alleen in de gratis proef (python3 build.py uit.html proef): lege plekken voor de teksten van de latere dagen, die er dan niet in zitten.
for (const k of ['n3', 'n4', 'n5', 'n6', 'n7', 'n8', 'n9', 'n10']) for (const t of ['GESPREK', 'DOEL', 'BOEK', 'LOS']) { D[t][k] ||= {}; D[t][k + '_EN'] ||= {}; }
