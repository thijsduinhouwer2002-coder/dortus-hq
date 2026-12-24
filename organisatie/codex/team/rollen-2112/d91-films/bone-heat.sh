#!/bin/bash
# Bone Heat-film: vervangt van 5:39.20 tot 5:46.00 de oude telling van 20 figuren door de meting met 98 figuren.
#   DRADEN=2 bash bone-heat.sh maak               hele film zonder geluid, .srt en controleblad, in dortus-uitgaven/winkelset-2212/d91-films/
#   bash bone-heat.sh proef C:/pad/map            alleen het nieuwe stuk met de stukken ernaast
#   VOLUME=0.3 bash bone-heat.sh muziek C:/pad/nummer.mp3    kopie met muziek eronder, beeld blijft letterlijk gelijk
# Overschrijft niets; bestaat de uitvoer al, dan stopt het. Afgebroken? Gewoon opnieuw.
set -eu
export PYTHONUTF8=1 DRADEN=${DRADEN:-2}
exec python "$(cd "$(dirname "$0")" && pwd -W)/d91_films.py" bone "$@"
