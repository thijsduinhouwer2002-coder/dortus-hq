#!/bin/bash
# De simulator crasht als een test de microfoon start en er geen geluidsapparaat is. Daarom een stille nepmicrofoon.
apt-get update -qq >/dev/null && apt-get install -y -qq pulseaudio pulseaudio-utils gstreamer1.0-pulseaudio gstreamer1.0-plugins-good >/dev/null 2>&1
pulseaudio --start --exit-idle-time=-1 --system=false 2>&1 | tail -2
pactl load-module module-null-sink sink_name=mond && pactl set-default-sink mond && pactl set-default-source mond.monitor
. bouw/basis.sh
monkeyc -f monkey.jungle -d "$1" -o /tmp/test.prg -y /tmp/key.der -t -l 2 || exit 1
monkeydo /tmp/test.prg "$1" -t | tee /tmp/r.txt
tail -1 /tmp/r.txt | grep -q ^PASSED
