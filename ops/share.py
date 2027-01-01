# Shares every Keys of Gravity Short that is already public on Kina's Facebook, TikTok and Instagram (never on Kina's YouTube). usage: python3 share.py   (run it right after 17:00, 20:00, 23:00 and 01:00 UTC)
# needs gilded/<day>/<name>_kina.json {"cap","c","xc"} next to <name>.json, blend/<name>.mp4 and blend/<name>_cover.jpg; done ones are kept in state/shared_sims.json
import glob,json,os,subprocess,sys,yt
os.chdir(os.path.dirname(os.path.abspath(__file__))); SF='state/shared_sims.json'; done=json.load(open(SF)) if os.path.exists(SF) else []
for k in sorted(glob.glob('gilded/*/*_kina.json')):
    n=os.path.basename(k)[:-10]; day=os.path.dirname(k); m=json.load(open(f'{day}/{n}.json')); K=json.load(open(k))
    if n in done: continue
    v=next((u['id'] for u in map(json.loads,open(f'{day}/uploads.txt')) if u['publishAt']==m['publishAt']),None) if os.path.exists(f'{day}/uploads.txt') else None
    i=yt.data(yt.proxy('kina','GET',f'{yt.G}/youtube/v3/videos?part=status&id={v}')).get('items') if v else None
    if not i or i[0]['status']['privacyStatus']!='public': print(n,'not public yet'); continue
    P=f'posts/sims/{n}'; os.makedirs('posts/sims',exist_ok=True)
    for a in ('.mp4','_cover.jpg'): os.path.exists(P+a) or os.symlink(f'/home/user/blend/{n}{a}',P+a)
    open(P+'_cap.txt','w').write(K['cap']); json.dump({'title':m['title'],'description':'','noyt':True,'tt_ai':False},open(P+'_yt.json','w'))
    subprocess.run([sys.executable,'reel.py',P,K['c'],K['xc']]); st=json.load(open(P+'_pub.json')) if os.path.exists(P+'_pub.json') else {}
    if all(st.get(x) for x in ('facebook','tiktok','instagram')): done.append(n); json.dump(done,open(SF,'w'))
    else: print('NOT COMPLETE, run again:',n,st)
