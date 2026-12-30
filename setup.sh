#!/bin/bash
# one-time setup in a fresh environment (run from the repo root)
set -e
pip install --root-user-action ignore -q --break-system-packages kokoro-onnx soundfile skia-python scipy numpy
mkdir -p models build
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s models/kokoro.onnx ] || curl -sfL -o models/kokoro.onnx $B/kokoro-v1.0.onnx
[ -s models/voices.bin ] || curl -sfL -o models/voices.bin $B/voices-v1.0.bin
