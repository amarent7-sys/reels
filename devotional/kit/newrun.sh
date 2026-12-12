#!/bin/bash
# usage: bash devotional/kit/newrun.sh <folder-name> [landscape]   (run from the repo root)
# Creates devotional/<folder-name> ready to build: kit scripts, images + fonts links, Kokoro models.
set -e
D=devotional/$1; mkdir -p $D
cp devotional/kit/*.py $D/
ln -sfn ../images $D/images
mkdir -p $D/fonts && cp legal/kit/fonts-hi/*.ttf $D/fonts/
pip install -q --break-system-packages kokoro-onnx soundfile 2>&1 | tail -1
M=${KOKORO_DIR:-/home/user/models}; mkdir -p $M
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -f $M/kokoro-v1.0.onnx ] || curl -sL -o $M/kokoro-v1.0.onnx $B/kokoro-v1.0.onnx
[ -f $M/voices-v1.0.bin ] || curl -sL -o $M/voices-v1.0.bin $B/voices-v1.0.bin
ls -la $M | tail -2; echo "ready: $D (write scripts.py + scenes.py, then see RUNBOOK.md)"
