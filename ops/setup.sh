#!/bin/sh
# one-time setup on a fresh container
pip install -q pillow opencv-python-headless onnxruntime
# HyperFrames draws captions and graphics (video/mkvideo.py starts it from ~/.claude/skills)
if [ ! -f ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs ]; then
  (cd ~ && npx -y "hyperframes@>=0.10.33" skills update hyperframes)
  mkdir -p ~/.claude/skills; [ -e ~/.claude/skills/hyperframes ] || ln -s ~/.agents/skills/hyperframes ~/.claude/skills/hyperframes
fi
mkdir -p /home/user/voices && cd /home/user/voices
[ -f depth.onnx ] || curl -sL -o depth.onnx https://huggingface.co/onnx-community/depth-anything-v2-small/resolve/main/onnx/model.onnx   # Apache 2.0, makes photos move like a camera shot
# the user's cloned voice (video/clone.py). voices/ref.wav (30 s of their clean speech, mono 44.1 kHz) is private and NOT in the repo: the user has a backup copy, ask for it
cd /home/user && uv venv -q -p 3.12 zvenv
uv pip install -q -p zvenv/bin/python torch torchaudio --index-url https://download.pytorch.org/whl/cpu
uv pip install -q -p zvenv/bin/python "git+https://github.com/huggingface/transformers" accelerate soundfile zyphra-textnorm librosa faster-whisper
# Nepali voice (video/clone_ne.py): the two tools need different library versions
uv venv -q -p 3.12 nvenv && uv pip install -q -p nvenv/bin/python torch torchaudio --index-url https://download.pytorch.org/whl/cpu && uv pip install -q -p nvenv/bin/python qwen-tts soundfile
uv venv -q -p 3.11 cvenv && uv pip install -q -p cvenv/bin/python torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cpu && uv pip install -q -p cvenv/bin/python chatterbox-tts praat-parselmouth "setuptools<81"
[ -f voices/ref.wav ] || echo 'STILL MISSING: /home/user/voices/ref.wav (ask the user for the backup of the voice sample)'
# free AI video clips (video/ai.py): LTX-Video 2B, 9 GB of files
mkdir -p ltx && cd ltx && B=https://huggingface.co && for u in oxide-lab/LTX-Video-0.9.8-2B-distilled/resolve/main/ltxv-2b-0.9.8-distilled.safetensors; do curl -sLf -C - -O $B/$u; done
uv venv -q --python 3.12 venv && uv pip install -q -p venv/bin/python torch --index-url https://download.pytorch.org/whl/cpu && uv pip install -q -p venv/bin/python diffusers transformers accelerate gguf sentencepiece protobuf imageio imageio-ffmpeg ftfy
