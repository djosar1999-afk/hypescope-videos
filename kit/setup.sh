#!/bin/bash
# Installs the speech engine and voice (sherpa-onnx is pinned: newer versions refuse this voice)
cd "$(dirname "$0")" && mkdir -p dl && cd dl
pip install --break-system-packages -q "sherpa-onnx==1.12.26" soundfile cairocffi numpy
U=https://github.com/k2-fsa/sherpa-onnx/releases/download
[ -d kokoro-en-v0_19 ] || (curl -sSL $U/tts-models/kokoro-en-v0_19.tar.bz2 | tar xj)
[ -d sherpa-onnx-whisper-base.en ] || (curl -sSL $U/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | tar xj)
