#!/bin/sh
# one-time setup on a fresh container
pip install -q piper-tts
mkdir -p /home/user/voices && cd /home/user/voices
for p in en/en_US/ryan/high/en_US-ryan-high ne/ne_NP/google/medium/ne_NP-google-medium; do
  for e in onnx onnx.json; do [ -f $(basename $p).$e ] || curl -sL -o $(basename $p).$e "https://huggingface.co/rhasspy/piper-voices/resolve/main/$p.$e"; done
done
