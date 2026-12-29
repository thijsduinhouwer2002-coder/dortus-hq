#!/bin/bash
# usage: gui.sh blend step outdir
export UIT=$3; n=${4:-77}
Xvfb :$n -screen 0 1080x1920x24 >/dev/null 2>&1 & X=$!
sleep 1; DISPLAY=:$n LIBGL_ALWAYS_SOFTWARE=1 /tmp/w/bl/blender-5.3.1-linux-x64/blender --factory-startup --gpu-backend opengl --enable-event-simulate -p 0 0 1080 1920 $1 -P /tmp/w/scr/gui.py -- $2
kill $X
