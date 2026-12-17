#!/bin/bash
# Eén Blender tegelijk: wacht tot het slot vrij is, pak het na 20 s, draai één commando met harde stop, geef vrij.
# Gebruik: bash slot.sh <seconden> <commando...>
SLOT=C:/Users/thijs/dortus-lokaal/blender-slot
MAX=$1; shift
while true; do
  while [ -d $SLOT ]; do sleep 2; done
  sleep 20
  mkdir $SLOT 2>/dev/null && break
done
trap 'rmdir $SLOT 2>/dev/null' EXIT
echo "slot $(date -u +%H:%M:%S)"
timeout $MAX "$@"
echo "klaar $? $(date -u +%H:%M:%S)"
