#!/bin/bash
# Pakt Print Doctor in als extensie-zip: /tmp/print_doctor.zip (daarna: blender --command extension validate).
set -e
cd "$(dirname "$0")/print_doctor"
rm -f /tmp/print_doctor.zip
zip -q -r /tmp/print_doctor.zip . -x "__pycache__/*" "*.pyc"
echo "/tmp/print_doctor.zip"
