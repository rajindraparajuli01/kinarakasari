# Fetch photos per category for a Gilded day. usage: python3 fetch.py dayNN 'cat=query|query2' ...
# Saves /home/user/gilded_out/dayNN/footage/<cat>_<i>.jpg and appends credits.txt with the final names.
import sys,os,subprocess,glob,shutil
H=os.path.dirname(os.path.abspath(__file__)); day=sys.argv[1]; F=f'/home/user/gilded_out/{day}/footage'; os.makedirs(F,exist_ok=True)
for arg in sys.argv[2:]:
    cat,qs=arg.split('=',1)
    if glob.glob(f'{F}/{cat}_*.jpg'): print('have',cat); continue
    for q in qs.split('|'):
        t=f'{F}/_tmp_{cat}'; shutil.rmtree(t,ignore_errors=True)
        subprocess.run(['python3',f'{H}/../wm.py',t,q,'2'])
        cr=open(f'{t}/credits.txt').read().splitlines() if os.path.exists(f'{t}/credits.txt') else []
        for i,l in enumerate(cr):
            fn,rest=l.split(':',1); shutil.move(f'{t}/{fn}',f'{F}/{cat}_{i}.jpg')
            open(f'{F}/credits.txt','a').write(f'{cat}_{i}.jpg:{rest}\n')
        shutil.rmtree(t,ignore_errors=True)
        if cr: print('got',cat,len(cr)); break
    else: print('none',cat)
