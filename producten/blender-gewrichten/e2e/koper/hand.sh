#!/bin/bash
S=${SET:-oud}; U=/tmp/cj/hand/$S/$1; mkdir -p $U; export HOME=/tmp/cj/home/h$S-$1; unset XDG_CONFIG_HOME XDG_DATA_HOME XDG_CACHE_HOME; export BLENDER_USER_RESOURCES=$HOME/bl; rm -rf $HOME; mkdir -p $HOME/bl; export ZIP=${ZIP:-/tmp/cj/pro-1.2.30.zip}
timeout 2400 ${BL:-/tmp/cf/dl/blender-5.3.1-linux-x64/blender} -b --factory-startup --python /tmp/cj/hand.py -- $2 $U $3 > $U/log 2>&1; echo "$1 exit $?"; grep -E "^HAND|Traceback" $U/log; rm -rf $HOME
