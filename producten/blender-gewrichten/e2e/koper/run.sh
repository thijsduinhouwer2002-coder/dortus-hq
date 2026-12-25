#!/bin/bash
# run.sh naam model hoogte [extra]; env ZIP, BL, SET
S=${SET:-oud}; U=/tmp/cj/uit/$S/$1; mkdir -p $U; export HOME=/tmp/cj/home/$S-$1; unset XDG_CONFIG_HOME XDG_DATA_HOME XDG_CACHE_HOME; export BLENDER_USER_RESOURCES=$HOME/bl; rm -rf $HOME; mkdir -p $HOME/bl
export ZIP=${ZIP:-/tmp/cj/pro-1.2.30.zip}; B=${BL:-/tmp/cf/dl/blender-5.3.1-linux-x64/blender}
timeout ${TO:-2400} $B -b --factory-startup --python-exit-code 3 --python /tmp/cj/reis.py -- $2 $U $3 $4 > $U/log 2>&1; echo "$1 exit $?" ; grep ^REIS $U/log; rm -rf $HOME
