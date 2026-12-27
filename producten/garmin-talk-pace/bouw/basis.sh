#!/bin/bash
# Gedeeld door de bouwstraat: wegwerpsleutel, scherm en simulator klaarzetten.
openssl genrsa -out /tmp/key.pem 4096 2>/dev/null
openssl pkcs8 -topk8 -inform PEM -outform DER -in /tmp/key.pem -out /tmp/key.der -nocrypt
export DISPLAY=:1
Xvfb :1 -screen 0 1280x1024x24 >/dev/null 2>&1 &
sleep 2
simulator >/tmp/sim.log 2>&1 &
sleep 7
