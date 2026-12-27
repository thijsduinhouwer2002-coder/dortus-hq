#!/bin/bash
# Speelt een echte opname van tellende mensen af als microfoon en kijkt of de app het einde goed hoort.
D=$1
apt-get update -qq >/dev/null && apt-get install -y -qq pulseaudio pulseaudio-utils gstreamer1.0-pulseaudio gstreamer1.0-plugins-good >/dev/null 2>&1
pulseaudio --start --exit-idle-time=-1 --system=false 2>&1 | tail -2
pactl load-module module-null-sink sink_name=mond && pactl set-default-sink mond && pactl set-default-source mond.monitor
cp -r . /tmp/bouw && cd /tmp/bouw
sed -i 's/const LUISTERPROEF = false;/const LUISTERPROEF = true;/' source/Bouw.mc
. bouw/basis.sh
monkeyc -f monkey.jungle -d "$D" -o /tmp/app.prg -y /tmp/key.der -l 1 || exit 1
for w in /wav/*.wav; do
  echo "WAV $w"
  stdbuf -oL monkeydo /tmp/app.prg "$D" >/tmp/do.log 2>&1 &
  M=$!
  for i in $(seq 1 100); do grep -q "LUISTER start" /tmp/do.log && break; sleep 0.2; done
  paplay "$w" & sleep 1; pactl list source-outputs | grep -E 'Sample Spec|application.name' ; sleep 18
  cat /tmp/do.log; kill $M 2>/dev/null; sleep 2
done
tail -5 /tmp/sim.log
