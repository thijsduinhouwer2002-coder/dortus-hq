#!/bin/bash
# Contactblad: 1 beeld per seconde uit de mp4. Gebruik: bash blad.sh <mp4> <uit.jpg>
ffmpeg -v error -y -i "$1" -vf "fps=1,scale=216:384,tile=8x4" -frames:v 1 "$2"
