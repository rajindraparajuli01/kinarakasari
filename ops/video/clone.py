# Speaks lines in the user's own cloned voice, locally. English: ZONOS3-Mini (Apache 2.0). Nepali: clone_ne.py. usage: /home/user/zvenv/bin/python clone.py en|ne <items.json>   items = [[text, out.wav], ...]
# voices/ref.wav is 30 s of the user's own clean speech: private, never commit it (public repo). To relearn the voice, replace that file.
# Each line is checked with a speech recogniser and spoken again if it is unclear.
import sys,os,re,json,difflib,subprocess,torch,librosa
torch.set_num_threads(int(os.environ.get('THREADS','4')))
from faster_whisper import WhisperModel
L=sys.argv[1]; ID='Zyphra/ZONOS3-Mini'; REF='/home/user/voices/ref.wav'
load=lambda: WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=torch.get_num_threads())
c=lambda s:re.sub(r'[^\w\u0900-\u097f]','',s.lower())
def clear(f,t): return difflib.SequenceMatcher(None,c(t),c(' '.join(s.text for s in W.transcribe(librosa.load(f,sr=16000)[0],language=L)[0])),autojunk=False).ratio()
todo=[[t,f] for t,f in json.load(open(sys.argv[2])) if not os.path.exists(f)]   # finished lines are kept, so a restart costs nothing
if not todo: sys.exit()
if L=='ne':
    best={}
    for seed in (1,2,3):
        q=sys.argv[2]+'.q'; json.dump(todo,open(q,'w'))
        for env,step in (('nvenv','speak'),('cvenv','convert')): subprocess.run([f'/home/user/{env}/bin/python',os.path.dirname(os.path.abspath(__file__))+'/clone_ne.py',step,q,str(seed)],check=True)
        W=load()
        for t,f in todo:
            s=clear(f+'.new.wav',t)
            if s>best.get(f,0): best[f]=s; os.replace(f+'.new.wav',f+'.part')
            for x in ('.raw.wav','.said.wav','.new.wav'): os.path.exists(f+x) and os.remove(f+x)
        del W   # frees the memory for the voice models
        bad=[[t,f] for t,f in todo if best.get(f,0)<(.55 if seed<3 else .4)]
        for t,f in todo:
            if [t,f] not in bad: os.replace(f+'.part',f); print('spoke',round(best[f],2),t[:50],flush=True)
        todo=bad
        if not todo: break
    if todo: raise SystemExit(f'unclear voice: {todo}')
    sys.exit()
from transformers import AutoProcessor,Zonos3MiniForConditionalGeneration as M
W=load(); p=AutoProcessor.from_pretrained(ID); m=M.from_pretrained(ID).eval()
for t,f in todo:
    best=0; ok=f+'.part'   # the finished name is given only to a line that passed, because mkvideo.py trusts every file it finds
    for seed in (1,2,3):
        torch.manual_seed(seed)
        i=p.apply_chat_template([{'role':'user','content':[{'type':'audio','path':REF},{'type':'text','text':t}]}],tokenize=True,return_dict=True,processor_kwargs={'language':'en'})
        with torch.no_grad(): o=m.generate(**i,return_dict_in_generate=True)
        g=f'{f}.{seed}.wav'; p.save_audio(p.decode(o.audio_sequences,o.sequences),g); s=clear(g,t)
        if s>best: best=s; os.replace(g,ok)
        else: os.remove(g)
        if best>=.85: break
    if best<.4:
        if best: os.remove(ok)
        raise SystemExit(f'unclear voice ({best:.2f}): {t}')
    os.replace(ok,f); print('spoke',round(best,2),t[:50],flush=True)
