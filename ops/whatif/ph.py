# Poly Haven (CC0) download: python3 ph.py <asset> [2k]   -> ph/<asset>_{diff,nor,rough,disp}.jpg or ph/<asset>.hdr
import json,sys,subprocess
a=sys.argv[1]; k=sys.argv[2] if len(sys.argv)>2 else '2k'
g=lambda u,*o:subprocess.run(['curl','-sLf','-m','60',u,*o],capture_output=True,check=True).stdout
d=json.loads(g('https://api.polyhaven.com/files/'+a))
if 'hdri' in d: g(d['hdri'][k]['hdr']['url'],'-o',f'ph/{a}.hdr')
else:
    for n,q in (('diff','Diffuse'),('nor','nor_gl'),('rough','Rough'),('disp','Displacement')):
        if q in d: g(d[q][k]['jpg']['url'],'-o',f'ph/{a}_{n}.jpg')
print('ok',a)
