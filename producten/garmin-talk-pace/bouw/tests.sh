#!/bin/bash
. bouw/basis.sh
monkeyc -f monkey.jungle -d "$1" -o /tmp/test.prg -y /tmp/key.der -t -l 2 || exit 1
monkeydo /tmp/test.prg "$1" -t | tee /tmp/r.txt
tail -1 /tmp/r.txt | grep -q ^PASSED
