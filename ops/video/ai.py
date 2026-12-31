# AI video clips, free and without a daily limit: LTX-Video 2B distilled (Lightricks, open weights) on this computer's processor.
# usage: /home/user/ltx/venv/bin/python ai.py jobs.json tall|wide     jobs = [["out.mp4","prompt",seconds], ...]   (one load for all; never together with a voice job: ~11 GB)
# Good at: landscapes, weather, objects, crowds from far, vehicles, light. Bad at: faces, hands, letters, flags. LOOK at every clip.
# Rules: real footage first; no real people, no news event shown as if filmed, no victims, nothing sexual. No stamp on screen (user, 31 Dec).
import sys,json,torch,os,time,gc
from diffusers import LTXConditionPipeline,LTXVideoTransformer3DModel,AutoencoderKLLTXVideo
import imageio
from transformers import T5EncoderModel,AutoTokenizer
torch.set_num_threads(4); D='/home/user/ltx/'; R='Lightricks/LTX-Video-0.9.5'; B=torch.bfloat16
jobs=json.load(open(sys.argv[1])); W,H=(480,832) if sys.argv[2]=='tall' else (832,480); T0=time.time(); log=lambda *a:print(round(time.time()-T0),*a,flush=True)
jobs=[j for j in jobs if not os.path.exists(j[0])]
tok=AutoTokenizer.from_pretrained(R,subfolder='tokenizer'); te=T5EncoderModel.from_pretrained('city96/t5-v1_1-xxl-encoder-gguf',gguf_file='t5-v1_1-xxl-encoder-Q4_K_M.gguf',dtype=B)   # stays packed (3 GB); float32 needs 19 GB
p=LTXConditionPipeline.from_pretrained(R,text_encoder=te,tokenizer=tok,transformer=None,vae=None); log('text model')
E=[]
with torch.no_grad():
    for o,t,s in jobs:
        i=tok(t,padding='max_length',max_length=256,truncation=True,return_tensors='pt'); E.append((te(i.input_ids,attention_mask=i.attention_mask)[0].to(B),i.attention_mask))
sch=p.scheduler; del p,te; gc.collect()
f=D+'ltxv-2b-0.9.8-distilled.safetensors'
p=LTXConditionPipeline(scheduler=sch,text_encoder=None,tokenizer=tok,transformer=LTXVideoTransformer3DModel.from_single_file(f,config=R,subfolder='transformer',torch_dtype=B),vae=AutoencoderKLLTXVideo.from_single_file(f,config=R,subfolder='vae',torch_dtype=B)); p.vae.enable_tiling(); log('video model')
for (o,t,s),(e,m) in zip(jobs,E):
    v=p(prompt_embeds=e,prompt_attention_mask=m,width=W,height=H,num_frames=int(s*24/8)*8+1,frame_rate=24,timesteps=[1000,993,987,981,975,909,725,0.03][:7]+[421],guidance_scale=1.0,decode_timestep=.05,decode_noise_scale=.025,image_cond_noise_scale=0,generator=torch.Generator().manual_seed(7),callback_on_step_end=lambda a,n,ts,k:(log('step',n),k)[1]).frames[0]
    imageio.mimwrite(o,[__import__('numpy').array(x) for x in v],fps=24,quality=9,macro_block_size=8); log('DONE',o)
