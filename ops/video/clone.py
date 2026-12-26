# Turns stock narration into the user's own cloned voice, in place. Run with /home/user/vcenv/bin/python (see setup.sh): clone.py <a.wav> ...
# Two steps: OpenVoice v2 tone conversion to voices/me.pth, then Resemble-Enhance to 44.1 kHz (user: the plain clone is too low quality, never skip it).
# voices/me.pth is the user's voiceprint: never commit it (public repo). Rebuild it with: clone.py --learn <speech.wav> ...
import sys,os
from unittest.mock import MagicMock
from pathlib import Path
for m in ('deepspeed','deepspeed.accelerator','deepspeed.runtime','deepspeed.runtime.engine','deepspeed.runtime.utils'): sys.modules[m]=MagicMock()   # only needed for training
sys.path.insert(0,'/home/user/ov')
import torch,torchaudio,soundfile as sf,numpy as np
torch.set_num_threads(int(os.environ.get('THREADS','4')))
from openvoice.api import ToneColorConverter
V='/home/user/voices/'; cv=ToneColorConverter(V+'ov/config.json',device='cpu'); cv.load_ckpt(V+'ov/checkpoint.pth')
a=sys.argv[1:]
if a[0]=='--learn': torch.save(cv.extract_se(a[1:]),V+'me.pth'); sys.exit()
from resemble_enhance.enhancer.inference import enhance
me=torch.load(V+'me.pth'); src=cv.extract_se(a)
for f in a:
    n=sf.info(f).duration; y=cv.convert(f,src,me,tau=0.3)
    w,sr=enhance(torch.from_numpy(np.asarray(y)).float(),cv.hps.data.sampling_rate,'cpu',nfe=32,solver='midpoint',lambd=0.1,tau=0.5,run_dir=Path(V+'enh/enhancer_stage2'))
    w=w.numpy()[:int(n*sr)]; assert abs(w).max()>.01,f+' came out silent'
    sf.write(f,w*(10**(-1/20)/abs(w).max()),sr,subtype='PCM_16'); print('cloned',f,round(n,1),flush=True)
