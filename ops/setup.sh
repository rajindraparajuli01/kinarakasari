#!/bin/sh
# one-time setup on a fresh container
pip install -q piper-tts
mkdir -p /home/user/voices && cd /home/user/voices
for p in en/en_US/ryan/high/en_US-ryan-high ne/ne_NP/chitwan/medium/ne_NP-chitwan-medium; do
  for e in onnx onnx.json; do [ -f $(basename $p).$e ] || curl -sL -o $(basename $p).$e "https://huggingface.co/rhasspy/piper-voices/resolve/main/$p.$e"; done
done
# the user's cloned voice (video/clone.py). voices/me.pth is private and NOT in the repo: ask the user for a voice sample, then
#   /home/user/vcenv/bin/python video/clone.py --learn <speech.wav>
cd /home/user && uv venv -q --python 3.10 vcenv
uv pip install -q --python vcenv/bin/python torch torchaudio --index-url https://download.pytorch.org/whl/cpu
uv pip install -q --python vcenv/bin/python "numpy<2" librosa soundfile inflect unidecode eng_to_ipa pypinyin cn2an jieba wavmark omegaconf rich tabulate pandas matplotlib ptflops resampy celluloid
uv pip install -q --python vcenv/bin/python --no-deps resemble-enhance
[ -d ov ] || git clone -q --depth 1 https://github.com/myshell-ai/OpenVoice.git ov
R=voices/enh/enhancer_stage2; mkdir -p voices/ov $R/ds/G/default
for f in config.json checkpoint.pth; do [ -f voices/ov/$f ] || curl -sL -o voices/ov/$f https://huggingface.co/myshell-ai/OpenVoiceV2/resolve/main/converter/$f; done
for f in hparams.yaml ds/G/latest ds/G/default/mp_rank_00_model_states.pt; do [ -f $R/$f ] || curl -sL -o $R/$f https://huggingface.co/ResembleAI/resemble-enhance/resolve/main/enhancer_stage2/$f; done
