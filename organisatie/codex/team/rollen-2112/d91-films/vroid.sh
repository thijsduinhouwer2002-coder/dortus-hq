#!/bin/bash
# Lange VRoid-film: vervangt van 4:40.63 tot 4:46.83 het gratis Pro-aanbod per mail door de zin over lange jas en broek.
#   DRADEN=2 bash vroid.sh maak               hele film zonder geluid, .srt en controleblad, in dortus-uitgaven/winkelset-2212/d91-films/
#   bash vroid.sh proef C:/pad/map            alleen het nieuwe stuk met de stukken ernaast
#   VOLUME=0.3 bash vroid.sh muziek C:/pad/nummer.mp3    kopie met muziek eronder, beeld blijft letterlijk gelijk
# Overschrijft niets; bestaat de uitvoer al, dan stopt het. Afgebroken? Gewoon opnieuw.
set -eu
export PYTHONUTF8=1 DRADEN=${DRADEN:-2}
exec python "$(cd "$(dirname "$0")" && pwd -W)/d91_films.py" vroid "$@"
