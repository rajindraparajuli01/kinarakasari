# Nepali voice in two steps, started by clone.py (each step has its own Python environment, see setup.sh).
# speak: ngo-nepali-tts-v1 (Apache 2.0, made in Nepal from 22 h of real Nepali speech) gives the Nepali accent; convert: Chatterbox VC (MIT) changes the sound to the user's own voice.
# User, 26 Dec: ZONOS3 with its Hindi setting "sounds like an Indian speaking Nepali", never use it for Nepali. The user picked this voice ("voice A") and asked for a slightly faster one.
import sys,json,re,torch
torch.set_num_threads(4); step,f,seed=sys.argv[1],json.load(open(sys.argv[2])),int(sys.argv[3]); SPEED=1.1
if step=='speak':
    import subprocess,numpy as np,soundfile as sf
    from qwen_tts.inference.qwen3_tts_model import Qwen3TTSModel
    m=Qwen3TTSModel.from_pretrained('nepalgetonline/ngo-nepali-tts-v1',device_map='cpu',dtype=torch.float32)
    for t,o in f:
        out=[]
        for s in (x.strip() for x in re.findall(r'[^।?!]+[।?!]*',t) if re.search(r'\w',x)):   # it stops after the first sentence of a longer text
            best=None
            for k in range(3):
                torch.manual_seed(seed*10+k); w,sr=m.generate_custom_voice(text=s,speaker='nepal_male',language='Auto',temperature=.7,top_p=.9); r=len(s)*sr/len(w[0])
                if best is None or abs(r-13)<abs(best[0]-13): best=(r,w[0])
                if 8<r<20: break   # letters a second: outside this it skipped words or added noise
            out+=[best[1],np.zeros(int(.12*sr))]
        sf.write(o+'.raw.wav',np.concatenate(out),sr); subprocess.run(['ffmpeg','-v','error','-y','-i',o+'.raw.wav','-af',f'atempo={SPEED}',o+'.said.wav'],check=True)
else:
    import torchaudio,parselmouth as P,numpy as np
    from parselmouth.praat import call
    def lively(f,k=1.45):   # Nepali newsreaders (Radio Nepal, Ujyaalo, 29 Dec) move their pitch 4-5 semitones, this voice only 2.8: widen the melody around its middle
        x=P.Sound(f); g=call(x,'To Manipulation',.01,75,350); t=call(g,'Extract pitch tier'); n=call(t,'Get number of points')
        if n<5: return
        q=[(call(t,'Get time from index',i),call(t,'Get value at index',i)) for i in range(1,n+1)]; m=float(np.median([v for _,v in q])); call(t,'Remove points between',0,x.duration)
        for a,v in q: call(t,'Add point',a,min(max(m*(v/m)**k,80),320))
        call([t,g],'Replace pitch tier'); call(g,'Get resynthesis (overlap-add)').save(f,'WAV')
    from chatterbox.vc import ChatterboxVC
    m=ChatterboxVC.from_pretrained('cpu'); m.set_target_voice('/home/user/voices/ref.wav')
    for t,o in f: lively(o+'.said.wav'); torch.manual_seed(seed); torchaudio.save(o+'.new.wav',m.generate(o+'.said.wav'),m.sr)
