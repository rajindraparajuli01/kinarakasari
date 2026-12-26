# Speaks lines in the user's own cloned voice with ZONOS3-Mini (Apache 2.0, runs locally). usage: /home/user/zvenv/bin/python clone.py en|ne <items.json>   items = [[text, out.wav], ...]
# voices/ref.wav is 30 s of the user's own clean speech: private, never commit it (public repo). To relearn the voice, replace that file.
# Measured 26 Dec: a speech recogniser understood 82% of the Nepali (the old piper+OpenVoice chain: 41-67%), same likeness to the user. Each line is checked that way here and spoken again if it is unclear.
import sys,os,re,json,difflib,torch,librosa
torch.set_num_threads(int(os.environ.get('THREADS','4')))
from transformers import AutoProcessor,Zonos3MiniForConditionalGeneration as M
from faster_whisper import WhisperModel
L=sys.argv[1]; ID='Zyphra/ZONOS3-Mini'; REF='/home/user/voices/ref.wav'
p=AutoProcessor.from_pretrained(ID); m=M.from_pretrained(ID).eval(); W=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=torch.get_num_threads())
c=lambda s:re.sub(r'[^\w\u0900-\u097f]','',s.lower())
def clear(f,t): return difflib.SequenceMatcher(None,c(t),c(' '.join(s.text for s in W.transcribe(librosa.load(f,sr=16000)[0],language=L)[0])),autojunk=False).ratio()
for t,f in json.load(open(sys.argv[2])):
    best=0; ok=f+'.part'   # the finished name is given only to a line that passed, because mkvideo.py trusts every file it finds
    for seed in (1,2,3):
        torch.manual_seed(seed)
        # Nepali is not an official language of the model: Hindi with Nepali spelling works, so the numbers must be written as words
        i=p.apply_chat_template([{'role':'user','content':[{'type':'audio','path':REF},{'type':'text','text':t}]}],tokenize=True,return_dict=True,processor_kwargs={'language':'hi','text_normalization':False} if L=='ne' else {'language':'en'})
        with torch.no_grad(): o=m.generate(**i,return_dict_in_generate=True)
        g=f'{f}.{seed}.wav'; p.save_audio(p.decode(o.audio_sequences,o.sequences),g); s=clear(g,t)
        if s>best: best=s; os.replace(g,ok)
        else: os.remove(g)
        if best>=(.68 if L=='ne' else .85): break
    if best<.4:
        if best: os.remove(ok)
        raise SystemExit(f'unclear voice ({best:.2f}): {t}')
    os.replace(ok,f); print('spoke',round(best,2),t[:50],flush=True)
