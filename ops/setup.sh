#!/bin/sh
# one-time setup on a fresh container
pip install -q opencv-python-headless onnxruntime
mkdir -p /home/user/voices && cd /home/user/voices
[ -f depth.onnx ] || curl -sL -o depth.onnx https://huggingface.co/onnx-community/depth-anything-v2-small/resolve/main/onnx/model.onnx   # Apache 2.0, makes photos move like a camera shot
# the user's cloned voice (video/clone.py). voices/ref.wav (30 s of their clean speech, mono 44.1 kHz) is private and NOT in the repo: ask the user for a voice sample
cd /home/user && uv venv -q -p 3.12 zvenv
uv pip install -q -p zvenv/bin/python torch torchaudio --index-url https://download.pytorch.org/whl/cpu
uv pip install -q -p zvenv/bin/python "git+https://github.com/huggingface/transformers" accelerate soundfile zyphra-textnorm librosa faster-whisper
