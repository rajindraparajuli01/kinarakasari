# channel banner on YouTube: python3 banner.py kina|gilded <2560x1440 jpg> [description file] [keywords]
import sys,json,yt
ch,f=sys.argv[1:3]; u=yt.resumable(ch,f'{yt.G}/upload/youtube/v3/channelBanners/insert?uploadType=resumable',{},f,'image/jpeg'); assert u.get('url'),u
c=yt.data(yt.proxy(ch,'GET',f'{yt.G}/youtube/v3/channels?part=brandingSettings&mine=true'))['items'][0]; b=c['brandingSettings']; b['image']={'bannerExternalUrl':u['url']}
if len(sys.argv)>3: b['channel']['description']=open(sys.argv[3]).read().strip()
if len(sys.argv)>4: b['channel']['keywords']=sys.argv[4]
r=yt.data(yt.proxy(ch,'PUT',f'{yt.G}/youtube/v3/channels?part=brandingSettings',{'id':c['id'],'brandingSettings':b})); print((r.get('brandingSettings') or r).get('image') or r)
